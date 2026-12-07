"""Local cache, archive and release-asset transport tests with synthetic bytes."""

import errno
import io
import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from unittest.mock import Mock
from urllib.request import Request

import pytest

from ugdata import DatasetRegistry, HTTPSAdapter, LocalFileAdapter
from ugdata.cache import cache_report, materialize, recover_cache, remove_cached, snapshot_dir
from ugdata.errors import CacheError, ChecksumError, DataFormatError, OfflineError, SourceError
from ugdata.snapshots import backup, restore

API_URL = "https://api.github.com/repos/example/fixture/releases/assets/123"
CDN_URL = "https://release-assets.githubusercontent.com/fixture/artifact?ticket=test"


def test_inventory_and_explicit_recovery(synthetic, tmp_path):
    registry = DatasetRegistry([synthetic])
    root = tmp_path / "working"
    retained = snapshot_dir()
    digest = synthetic.retrieval.sha256
    source = Path(synthetic.retrieval.locator).read_bytes()
    opts = {"cache_dir": root, "registry": registry}
    report = cache_report(**opts)
    assert report["cache"]["objects"][digest]["status"] == "missing" and not root.exists()
    with pytest.raises(OfflineError):
        recover_cache(synthetic.id, **opts)
    retained.mkdir()
    (retained / digest).write_bytes(source)
    recovered = recover_cache(synthetic.id, **opts)
    assert recovered.read_bytes() == source
    assert recover_cache(synthetic.id, **opts) == recovered
    recovered.write_bytes(b"damaged")
    (root / ".ugdata-stage-example").write_bytes(b"partial")
    report = cache_report(**opts)
    assert report["cache"]["objects"][digest] == {"status": "corrupt", "bytes": 7}
    assert report["retained"]["objects"][digest] == {"status": "verified", "bytes": len(source)}
    assert report["cache"]["other_entries"] == [
        {"name": ".ugdata-stage-example", "bytes": 7, "kind": "staging"}
    ]
    (retained / digest).write_bytes(b"also damaged")
    with pytest.raises(ChecksumError):
        recover_cache(synthetic.id, **opts)
    assert recovered.read_bytes() == b"damaged"
    (retained / digest).write_bytes(source)
    assert recover_cache(synthetic.id, **opts).read_bytes() == source
    assert cache_report(**opts, verify=False)["cache"]["objects"][digest]["status"] == "present"
    assert remove_cached(synthetic.id, **opts) and not remove_cached(synthetic.id, **opts)
    assert (retained / digest).read_bytes() == source
    assert (root / ".ugdata-stage-example").exists()
    with pytest.raises(CacheError, match="working cache"):
        remove_cached(synthetic.id, cache_dir=retained, registry=registry)


def test_shared_digest_retention(synthetic, tmp_path):
    registry = DatasetRegistry([synthetic])
    registry.register_version(replace(synthetic, version="also-reviewed"))
    root = tmp_path / "working"
    obj = materialize(synthetic.retrieval, {"local": LocalFileAdapter()}, root)
    opts = {"cache_dir": root, "registry": registry}
    report = cache_report(**opts)["cache"]
    assert len(report["releases"]) == 2
    assert report["registered_bytes"] == obj.stat().st_size
    with pytest.raises(CacheError, match="share"):
        remove_cached(synthetic.id, **opts)
    archive = backup(tmp_path / "shared.zip", registry=registry, source_dir=root)
    target = tmp_path / "restored"
    with pytest.raises(DataFormatError, match="membership"):
        restore(
            archive,
            target_dir=target,
            registry=registry,
            expected_releases=frozenset({(synthetic.id, synthetic.version)}),
        )
    assert not any(target.iterdir())
    assert remove_cached(synthetic.id, **opts, include_shared=True)


@pytest.mark.parametrize("fault", [errno.ENOSPC, errno.EROFS, errno.EACCES])
def test_staging_failure_preserves_cache(synthetic, tmp_path, monkeypatch, fault):
    root = tmp_path / "working"
    failure = OSError(fault, "Synthetic storage failure")
    monkeypatch.setattr("ugdata.cache.os.fsync", Mock(side_effect=failure))
    with pytest.raises(CacheError) as err:
        materialize(synthetic.retrieval, {"local": LocalFileAdapter()}, root)
    assert err.value.__cause__ is failure
    assert list(root.iterdir()) == []


def test_dangling_entry_refused(synthetic, tmp_path):
    root = tmp_path / "working"
    root.mkdir()
    obj = root / synthetic.retrieval.sha256
    try:
        obj.symlink_to(tmp_path / "absent")
    except OSError as exc:
        if os.name == "nt" and getattr(exc, "winerror", None) == 1314:
            pytest.skip("Account cannot create Windows symbolic links")
        raise
    with pytest.raises(CacheError, match="regular file"):
        materialize(synthetic.retrieval, {"local": LocalFileAdapter()}, root)
    assert obj.is_symlink()
    report = cache_report(cache_dir=root, registry=DatasetRegistry([synthetic]))
    assert report["cache"]["objects"][obj.name]["status"] == "unsafe"


def test_long_unicode_working_root(synthetic, tmp_path):
    root = tmp_path / ("é" * 80) / ("é" * 80) / ("é" * 80)
    if os.name == "nt":
        root = Path("\\\\?\\" + str(root))
    path = materialize(synthetic.retrieval, {"local": LocalFileAdapter()}, root)
    assert path.read_bytes() == Path(synthetic.retrieval.locator).read_bytes()


def test_two_independent_processes_publish_one_object(synthetic, tmp_path):
    script = """
import io, pathlib, sys, time
from ugdata.cache import materialize
from ugdata.metadata import Retrieval

base, child, peer, locator, digest = sys.argv[1:]
base = pathlib.Path(base)

class Fixture:
    def open(self, record):
        (base / child).touch()
        deadline = time.monotonic() + 30
        while not (base / peer).exists():
            if time.monotonic() >= deadline:
                raise TimeoutError("Missing synthetic writer")
            time.sleep(0.02)
        return io.BytesIO(pathlib.Path(locator).read_bytes())

materialize(Retrieval("fixture", locator, digest), {"fixture": Fixture()}, base / "objects")
"""
    processes = []
    try:
        for child, peer in [("one", "two"), ("two", "one")]:
            processes.append(
                subprocess.Popen(
                    [
                        sys.executable,
                        "-c",
                        script,
                        str(tmp_path),
                        child,
                        peer,
                        synthetic.retrieval.locator,
                        synthetic.retrieval.sha256,
                    ],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                )
            )
        for proc in processes:
            stdout, _ = proc.communicate(timeout=90)
            assert proc.returncode == 0, stdout
    finally:
        for proc in processes:
            if proc.poll() is None:
                proc.kill()
            proc.wait()
    assert [p.name for p in (tmp_path / "objects").iterdir()] == [synthetic.retrieval.sha256]


def test_asset_api_accept_and_location(monkeypatch):
    adapter = HTTPSAdapter.github_release_asset(max_bytes=8)
    response = io.BytesIO(b"demo")
    response.status = 200
    response.headers = {}
    fetch = Mock(return_value=response)
    monkeypatch.setattr(adapter._opener, "open", fetch)
    with adapter.fetch(API_URL) as body:
        assert body.read() == b"demo"
    assert fetch.call_args.args[0].get_header("Accept") == "application/octet-stream"
    origin = Request(API_URL, headers={"Authorization": "synthetic", "Cookie": "synthetic"})
    origin.timeout = 11
    intermediate = io.BytesIO(b"ignored")
    adapter._opener.error("http", origin, intermediate, 302, "Found", {"Location": CDN_URL})
    redirected = fetch.call_args.args[0]
    assert redirected.full_url == CDN_URL
    assert (
        redirected.get_header("Authorization") is None and redirected.get_header("Cookie") is None
    )
    assert intermediate.closed and fetch.call_args.kwargs["timeout"] == 11


@pytest.mark.parametrize(
    ("origin", "target"),
    [
        (CDN_URL, CDN_URL),
        (API_URL, "https://example.invalid/file"),
        (API_URL, "http://release-assets.githubusercontent.com/file"),
        (API_URL, "https://somebody@release-assets.githubusercontent.com/file"),
        (API_URL, CDN_URL + "#part"),
        (API_URL, "https://release-assets.githubusercontent.com:8080/x"),
    ],
)
def test_asset_redirect_rejection(monkeypatch, origin, target):
    adapter = HTTPSAdapter.github_release_asset(max_bytes=8)
    request = Mock()
    monkeypatch.setattr(adapter._opener, "open", request)
    with pytest.raises(SourceError):
        adapter._opener.error("http", Request(origin), io.BytesIO(), 302, "", {"Location": target})
    request.assert_not_called()


def test_asset_requires_numeric_endpoint(monkeypatch):
    adapter = HTTPSAdapter.github_release_asset(max_bytes=8)
    fetch = Mock()
    monkeypatch.setattr(adapter._opener, "open", fetch)
    with pytest.raises(SourceError, match="numeric"):
        with adapter.fetch("https://api.github.com/repos/example/fixture/releases/latest"):
            pass
    fetch.assert_not_called()
