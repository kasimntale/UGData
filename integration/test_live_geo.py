"""Retrieve the two original spatial artifacts independently from the publisher."""

import hashlib
import json

import pytest

import ugdata as ug


@pytest.mark.live
@pytest.mark.parametrize("record", ug.list_datasets(category="geography"), ids=lambda r: r.id)
def test_pinned_geo(record, tmp_path, monkeypatch):
    pytest.importorskip("geopandas")
    from shapely.geometry import shape

    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(tmp_path / "empty"))
    raw = ug.download(record.id, record.version, cache_dir=tmp_path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == record.retrieval.sha256
    frame = ug.load_geo(record.id, record.version, offline=True, cache_dir=tmp_path)
    original = json.loads(raw)["features"]
    assert len(frame) == len(original) == record.spatial.feature_count
    for (_, row), feature in zip(frame.iterrows(), original, strict=True):
        assert row.geometry.equals_exact(shape(feature["geometry"]), 0)
        assert all(row[k] == v for k, v in feature["properties"].items())
    assert ug.validate(record.id, offline=True, cache_dir=tmp_path).ok
