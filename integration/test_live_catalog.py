"""Independent live download of each additional reviewed snapshot, with an empty archive."""

import csv
import json

import pandas as pd
import pytest

import ugdata as ug


@pytest.mark.live
@pytest.mark.parametrize(
    "record",
    [r for r in ug.list_datasets() if r.id != "population.national" and r.spatial is None],
    ids=lambda r: r.id,
)
def test_live_snapshot(record, tmp_path, monkeypatch, publisher_adapters):
    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(tmp_path / "empty-archive"))
    path = ug.download(record.id, record.version, cache_dir=tmp_path, adapters=publisher_adapters)
    frame = ug.load(record.id, record.version, cache_dir=tmp_path, offline=True)
    assert list(frame.columns) == [f.name for f in record.schema]
    if record.format == "ubos-projections-v1":
        with path.open(encoding="utf-8-sig", newline="") as f:
            original = sorted(
                (
                    r["area_type"],
                    r["area"],
                    r["parent"],
                    int(r["period"][:4]),
                    r["dim"],
                    int(r["value"]),
                )
                for r in csv.DictReader(f)
            )
        assert original == list(frame.itertuples(index=False, name=None))
    else:
        data = json.loads(path.read_bytes())
        pages = [data] if isinstance(data[0], dict) else data
        original = sorted(
            (int(r["date"]), r["countryiso3code"], r["country"]["value"], r["value"])
            for _, rows in pages
            for r in rows
        )
        assert original == [
            (r.year, r.country_code, r.country_name, None if pd.isna(r.value) else r.value)
            for r in frame.itertuples()
        ]
