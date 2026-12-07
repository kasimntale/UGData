"""Synthetic archives exercise cross-machine identity and bounded, verified import."""

import json
import stat
from dataclasses import replace
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import pytest

from ugdata import DatasetRegistry, LocalFileAdapter
from ugdata.cache import materialize
from ugdata.errors import ChecksumError, DataFormatError, OfflineError, SourceError
from ugdata.json_input import read_json
from ugdata.snapshots import backup, restore


@pytest.fixture
def bundle(synthetic, tmp_path):
    registry = DatasetRegistry([synthetic])
    registry.register_version(replace(synthetic, version="synthetic-v2"))
    objects = tmp_path / "objects"
    objects.mkdir()
    digest = synthetic.retrieval.sha256
    (objects / digest).write_bytes(Path(synthetic.retrieval.locator).read_bytes())
    archive = backup(tmp_path / "private.zip", source_dir=objects, registry=registry)
    return archive, objects, registry, digest


def test_roundtrip_versions_and_repeated_restore(bundle, tmp_path):
    archive, objects, registry, digest = bundle
    target = tmp_path / "restored"
    another = backup(tmp_path / "another.zip", source_dir=objects, registry=registry)
    assert another.read_bytes() == archive.read_bytes()
    with ZipFile(archive) as z:
        assert set(z.namelist()) == {"manifest.json", "objects/" + digest}
        manifests = json.loads(z.read("manifest.json"))["releases"]
        assert len(manifests) == 2
        assert manifests[0]["license"] == "Synthetic test statement only"
        assert manifests[0]["retrieval"]["locator"] is None
    for _ in range(2):
        assert restore(archive, target_dir=target, registry=registry) == (target / digest,)
    assert (objects / digest).read_bytes() == (target / digest).read_bytes()


def test_backup_source_failure_preserves_previous_bundle(bundle):
    archive, objects, registry, digest = bundle
    previous = archive.read_bytes()
    (objects / digest).write_bytes(b"changed")
    with pytest.raises(ChecksumError):
        backup(archive, source_dir=objects, registry=registry)
    (objects / digest).unlink()
    with pytest.raises(OfflineError):
        backup(archive, source_dir=objects, registry=registry)
    assert archive.read_bytes() == previous


@pytest.mark.parametrize(
    "change",
    [
        "bad-path",
        "backslash",
        "drive",
        "duplicate",
        "missing",
        "digest",
        "symlink",
        "changed-license",
        "unsupported-format",
        "large",
        "compression",
        "truncated",
    ],
)
def test_archive_rejection(bundle, tmp_path, monkeypatch, change):
    archive, _, registry, digest = bundle
    rewritten = tmp_path / "invalid.zip"
    target = tmp_path / "restored"
    name = "objects/" + digest
    with ZipFile(archive) as original, ZipFile(rewritten, "w") as out:
        index = json.loads(original.read("manifest.json"))
        if change == "changed-license":
            index["releases"][0]["license"] = "unreviewed"
        if change == "unsupported-format":
            index["archive_format"] = 2
        out.writestr("manifest.json", json.dumps(index))
        data = original.read(name)
        if change in {"bad-path", "backslash", "drive"}:
            name = {"bad-path": "../escape", "backslash": r"objects\escape", "drive": "C:/escape"}[
                change
            ]
        if change == "symlink":
            link = ZipInfo(name)
            link.external_attr = (stat.S_IFLNK | 0o777) << 16
            out.writestr(link, data)
        elif change == "compression":
            out.writestr(name, data, compress_type=ZIP_DEFLATED)
        elif change == "duplicate":
            out.writestr(name, data)
            with pytest.warns(UserWarning, match="Duplicate"):
                out.writestr(name, data)
        elif change != "missing":
            out.writestr(name, b"corrupt" if change == "digest" else data)
    if change == "large":
        monkeypatch.setattr("ugdata.snapshots._MAX_ARCHIVE", 8)
    if change == "truncated":
        rewritten.write_bytes(rewritten.read_bytes()[:-1])
    with pytest.raises((DataFormatError, ChecksumError)):
        restore(rewritten, target_dir=target, registry=registry)
    assert not (target / digest).exists()
    assert not (tmp_path / "escape").exists()


def test_invalid_existing_object_survives_import(bundle):
    archive, objects, registry, digest = bundle
    (objects / digest).write_bytes(b"preserve for inspection")
    with pytest.raises(ChecksumError):
        restore(archive, target_dir=objects, registry=registry)
    assert (objects / digest).read_bytes() == b"preserve for inspection"


def test_bounded_local_copy(synthetic, tmp_path):
    target = tmp_path / "target"
    with pytest.raises(SourceError, match="size limit"):
        materialize(synthetic.retrieval, {"local": LocalFileAdapter()}, target, max_bytes=1)
    assert list(target.iterdir()) == []
    materialize(synthetic.retrieval, {"local": LocalFileAdapter()}, target)
    with pytest.raises(ChecksumError, match="size limit"):
        materialize(synthetic.retrieval, {}, target, max_bytes=1)


@pytest.mark.parametrize("data", [b'{"a":1,"a":2}', b"[NaN]", b"[Infinity]"])
def test_strict_json(data):
    with pytest.raises(DataFormatError):
        read_json(data)
