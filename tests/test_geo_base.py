"""Spatial discovery, acquisition and optional dependencies work in the base install."""

import hashlib
import json
import subprocess
import sys
from dataclasses import replace
from zipfile import ZipFile

import pytest

import ugdata as ug
from ugdata.errors import DataFormatError
from ugdata.snapshots import backup, restore


def test_import_and_discovery_are_lazy():
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            "import sys, ugdata; ugdata.info('geography.national'); "
            "assert {'geopandas','shapely','pyproj','pyogrio'}.isdisjoint(sys.modules)",
        ],
        check=True,
    )


def test_spatial_discovery():
    national, regions = ug.list_datasets(category="geography")
    assert (national.id, regions.id) == ("geography.national", "geography.regions")
    assert national.spatial.feature_count == 1 and regions.spatial.feature_count == 4
    assert regions.version in ug.versions(regions.id)
    assert len([r for r in ug.list_datasets() if r.spatial is None]) == 27
    assert regions in ug.search("boundary")
    with pytest.raises(DataFormatError, match="load_geo"):
        ug.load(regions.id)
    with pytest.raises(ValueError, match="tabular"):
        ug.load_geo("population.national")


def test_optional_error(monkeypatch):
    monkeypatch.setitem(sys.modules, "geopandas", None)
    with pytest.raises(ImportError, match=r"ugdata\[geo\]"):
        ug.load_geo("geography.national", offline=True)


def test_spatial_archive_authenticates_geography(tmp_path, monkeypatch):
    payload = b"Synthetic fixture for raw file recovery"
    digest = hashlib.sha256(payload).hexdigest()
    release = replace(
        ug.info("geography.national"),
        id="synthetic.boundary",
        retrieval=ug.Retrieval("local", str(tmp_path / "source"), digest),
    )
    registry = ug.DatasetRegistry([release])
    (tmp_path / digest).write_bytes(payload)
    bundle = backup(tmp_path / "private.zip", registry=registry, source_dir=tmp_path)
    target = tmp_path / "restored"
    restore(bundle, registry=registry, target_dir=target)
    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(target))
    assert (
        ug.download(
            release.id, registry=registry, offline=True, cache_dir=tmp_path / "cache"
        ).read_bytes()
        == payload
    )
    with ZipFile(bundle) as original, ZipFile(tmp_path / "changed.zip", "w") as changed:
        manifest = json.loads(original.read("manifest.json"))
        manifest["releases"][0]["spatial"]["vintage"] = "unverified"
        changed.writestr("manifest.json", json.dumps(manifest))
        changed.writestr("objects/" + digest, payload)
    with pytest.raises(DataFormatError):
        restore(tmp_path / "changed.zip", registry=registry, target_dir=tmp_path / "rejected")
