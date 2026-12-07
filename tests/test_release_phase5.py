"""Simulated public WDI asset, immutable reviewed updates and offline cache contracts."""

import hashlib
import io
import json
from dataclasses import replace
from datetime import date

import pytest

import ugdata as ug
from ugdata import releases
from ugdata.errors import (
    ChecksumError,
    DataFormatError,
    DatasetNotFoundError,
    MetadataError,
    OfflineError,
    SourceError,
)
from ugdata.snapshots import backup


class MemorySource:
    def __init__(self, data):
        self.data = data
        self.requests = 0

    def open(self, retrieval):
        self.requests += 1
        return io.BytesIO(self.data)


def fixture_release(version, value, root):
    indicator = {"id": "FIXTURE.VALUE", "value": "Synthetic test value"}
    body = json.dumps(
        [
            {
                "page": 1,
                "pages": 1,
                "per_page": 100,
                "total": 1,
                "sourceid": "2",
                "lastupdated": "2001-01-01",
            },
            [
                {
                    "indicator": indicator,
                    "country": {"id": "UG", "value": "Uganda"},
                    "countryiso3code": "UGA",
                    "date": "2000",
                    "value": value,
                }
            ],
        ]
    ).encode()
    digest = hashlib.sha256(body).hexdigest()
    (root / digest).write_bytes(body)
    template = ug.info("economy.inflation")
    return replace(
        template,
        id="fixture.wdi",
        version=version,
        indicator=indicator["id"],
        snapshot=replace(
            template.snapshot,
            upstream_updated=date(2001, 1, 1),
            providers=("Synthetic provider",),
            attribution="Test fixture",
        ),
        retrieval=ug.Retrieval("wdi", "https://example.invalid/fixture", digest),
    )


@pytest.fixture
def public_release(tmp_path, monkeypatch):
    source = tmp_path / "fixture-objects"
    source.mkdir()
    old = fixture_release("first", 12.5, source)
    new = fixture_release("second", 13.25, source)
    registry = ug.DatasetRegistry([old])
    registry.register_version(new, make_default=True)
    bundle = backup(tmp_path / "fixture.zip", source_dir=source, registry=registry)
    adapter = MemorySource(bundle.read_bytes())
    # This URL is fixture metadata only. The transport reads bytes from MemorySource.
    asset = releases.ReleaseAsset(
        "https://api.github.com/repos/example/fixture/releases/assets/123",
        hashlib.sha256(adapter.data).hexdigest(),
        ((old.id, old.version), (new.id, new.version)),
    )
    monkeypatch.setattr(releases, "REVIEWED_ASSETS", (asset,))
    monkeypatch.setattr("ugdata.https.HTTPSAdapter.github_release_asset", lambda **kwargs: adapter)
    return old, new, registry, adapter, asset


def test_reviewed_release_workflow(public_release, tmp_path):
    old, new, registry, adapter, _ = public_release
    opts = dict(registry=registry, cache_dir=tmp_path / "user-cache")
    status = ug.check_updates(old.id, old.version, **opts)
    assert status.default_version == new.version and status.different_default
    assert status.reviewed_versions == ("first", "second") and not status.cached_versions
    assert adapter.requests == 0
    with pytest.raises(OfflineError):
        ug.update(old.id, offline=True, **opts)
    assert adapter.requests == 0
    assert ug.update(old.id, old.version, **opts).name == old.retrieval.sha256
    assert ug.load(old.id, old.version, offline=True, **opts).value.tolist() == [12.5]
    assert ug.load(new.id, offline=True, **opts).value.tolist() == [13.25]
    assert ug.update(new.id, **opts).name == new.retrieval.sha256
    assert ug.check_updates(new.id, new.version, **opts).cached_versions == ("first", "second")
    assert adapter.requests == 1
    with pytest.raises(DatasetNotFoundError):
        ug.update(new.id, "never-reviewed", **opts)
    assert adapter.requests == 1


def test_untrusted_archive_rejected_before_cache_publication(public_release, tmp_path):
    old, _, registry, adapter, _ = public_release
    adapter.data += b"changed"
    target = tmp_path / "fresh"
    with pytest.raises(ChecksumError):
        ug.download(old.id, registry=registry, cache_dir=target)
    assert not list(target.glob("*"))


def test_failed_asset_does_not_silently_accept_live_source(public_release, tmp_path, monkeypatch):
    old, _, registry, _, _ = public_release

    def unavailable(self, retrieval):
        raise SourceError("asset unavailable")

    monkeypatch.setattr(MemorySource, "open", unavailable)
    with pytest.raises(SourceError, match="asset unavailable"):
        ug.download(old.id, registry=registry, cache_dir=tmp_path / "fresh")


def test_manifest_requires_all_version_keys_even_for_identical_bytes(
    public_release, tmp_path, monkeypatch
):
    old, new, registry, _, asset = public_release
    alias = replace(old, version="third")
    registry.register_version(alias)
    missing = replace(asset, releases=(*asset.releases, (alias.id, alias.version)))
    monkeypatch.setattr(releases, "REVIEWED_ASSETS", (missing,))
    with pytest.raises(DataFormatError):
        ug.download(new.id, registry=registry, cache_dir=tmp_path / "fresh")


def test_private_sources_cannot_enter_public_asset(public_release, tmp_path):
    _, _, registry, adapter, asset = public_release
    private = ug.info("population.projections")
    registry.register(private)
    pin = replace(asset, releases=((private.id, private.version),))
    with pytest.raises(MetadataError, match="WDI"):
        releases.install_asset(pin, private, registry, tmp_path)
    assert adapter.requests == 0


@pytest.mark.parametrize(
    "url",
    [
        "http://example.invalid/fixture",
        "https://api.github.com/latest",
        "https://api.github.com/repos/foo/../releases/assets/1",
    ],
)
def test_asset_url_requires_scoped_numeric_id(public_release, url):
    with pytest.raises(MetadataError):
        replace(public_release[-1], url=url)


@pytest.mark.parametrize("keys", [[], (("only-id",),), (("id", ""),), (["id", "v"],)])
def test_asset_rejects_malformed_release_identities(public_release, keys):
    with pytest.raises(MetadataError):
        replace(public_release[-1], releases=keys)


def test_spatial_release_metadata_must_identify_the_reviewed_schema():
    record = ug.info("geography.regions")
    for changes in [
        {"spatial": None},
        {"spatial": replace(record.spatial, parent_field="missing_parent")},
        {"geographic_reference_period": "unrelated vintage"},
        {"geographic_level": "unrelated level"},
    ]:
        with pytest.raises(MetadataError):
            replace(record, **changes)


def test_changed_publisher_preserves_reviewed_version(public_release, tmp_path, monkeypatch):
    old, new, registry, _, _ = public_release
    monkeypatch.setattr(releases, "REVIEWED_ASSETS", ())
    folder = tmp_path / "user-cache"
    data = (tmp_path / "fixture-objects" / old.retrieval.sha256).read_bytes()
    source = MemorySource(data)
    opts = dict(cache_dir=folder, registry=registry, adapters={"wdi": source})
    ug.download(old.id, old.version, **opts)
    with pytest.raises(ChecksumError):
        ug.update(new.id, **opts)
    assert (folder / old.retrieval.sha256).read_bytes() == data
    assert not (folder / new.retrieval.sha256).exists()
    assert ug.check_updates(old.id, registry=registry, cache_dir=folder).cached_versions == (
        "first",
    )


def test_load_audits_actual_parser_bytes(public_release, tmp_path, monkeypatch):
    old, new, registry, _, _ = public_release
    # Simulate a local replacement after download has returned its verified path.
    changed = tmp_path / "fixture-objects" / new.retrieval.sha256
    monkeypatch.setattr(ug, "download", lambda *args, **kwargs: changed)
    with pytest.raises(ChecksumError, match="Parser input"):
        ug.load(old.id, old.version, registry=registry, offline=True)
    report = ug.validate(old.id, old.version, registry=registry, offline=True)
    assert not report.ok and report.findings[0].code == "artifact_integrity"
