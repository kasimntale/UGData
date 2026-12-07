"""Opt-in comparison of the real upstream snapshot and offline DataFrame."""

import json
from pathlib import Path

import pandas as pd
import pytest

import ugdata as ug


@pytest.mark.live
def test_live_population(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, publisher_adapters
) -> None:
    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(tmp_path / "empty-archive"))
    record = ug.info("population.national")
    raw = ug.download(record.id, record.version, cache_dir=tmp_path, adapters=publisher_adapters)
    meta, rows = json.loads(raw.read_bytes())
    frame = ug.load(record.id, record.version, cache_dir=tmp_path, offline=True)
    assert len(frame) == meta["total"] == len(rows)
    expected = sorted(
        (int(row["date"]), row["countryiso3code"], row["country"]["value"], row["value"])
        for row in rows
    )
    actual = [
        (r.year, r.country_code, r.country_name, None if pd.isna(r.population) else r.population)
        for r in frame.itertuples()
    ]
    assert actual == expected
    assert frame.attrs["source_metadata"] == meta
