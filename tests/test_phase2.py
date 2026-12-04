"""Synthetic collection, schema, retention, and change-report regressions."""

import hashlib
import io
import json
from dataclasses import replace
from datetime import datetime, timezone

import pandas as pd
import pytest

import ugdata as ug
from maintainer.review import compare, inspect_capture, observation_diff
from ugdata.errors import ChecksumError, DataFormatError, MetadataError, OfflineError
from ugdata.metadata import Snapshot
from ugdata.ubos import COLUMNS, REPORT, parse_projections
from ugdata.worldbank import parse_series


def synthetic_body(values):
    rows = [
        {
            "indicator": {"id": "TEST.SERIES", "value": "Synthetic"},
            "country": {"id": "UG", "value": "Uganda"},
            "countryiso3code": "UGA",
            "date": str(2000 + i),
            "value": v,
        }
        for i, v in enumerate(values)
    ]
    return json.dumps(
        [
            {
                "page": 1,
                "pages": 1,
                "per_page": 100,
                "total": len(rows),
                "sourceid": "2",
                "lastupdated": "2000-01-01",
            },
            rows,
        ]
    ).encode()


@pytest.mark.parametrize(
    "rule,values",
    [
        ("signed", [-2.5, None]),
        ("positive", [131.5, None]),
        ("share", [0.125, 100]),
        ("count", [3, None]),
    ],
)
def test_numeric_domains(rule, values):
    frame = parse_series(synthetic_body(values), "TEST.SERIES", rule)
    assert frame.iloc[0, -1] == values[0]
    if values[-1] is None:
        assert pd.isna(frame.iloc[-1, -1])


@pytest.mark.parametrize(
    "rule,value",
    [
        ("share", 100.1),
        ("positive", -0.01),
        ("count", 2.5),
        ("signed", float("inf")),
        ("signed", True),
    ],
)
def test_invalid_domain(rule, value):
    with pytest.raises(DataFormatError):
        parse_series(synthetic_body([value]), "TEST.SERIES", rule)


def test_filter_and_version_discovery(synthetic):
    registry = ug.DatasetRegistry([replace(synthetic, id="economy.synthetic", tags=("invented",))])
    assert ug.list_datasets(
        category="economy", publisher=synthetic.publisher, registry=registry
    ) == ug.search("invented", registry=registry)
    assert not ug.list_datasets(category="health", registry=registry)
    assert ug.versions("economy.synthetic", registry=registry) == (synthetic.version,)
    with pytest.raises(MetadataError):
        replace(synthetic, coverage=(2002, 2001))


def test_retention_recovery(synthetic, tmp_path, monkeypatch):
    archive = tmp_path / "retained"
    archive.mkdir()
    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(archive))
    record = replace(
        synthetic,
        snapshot=Snapshot(
            datetime.now(timezone.utc),
            None,
            "1",
            ("Synthetic",),
            "Synthetic",
            "https://synthetic.invalid/terms",
        ),
    )
    cache = tmp_path / "new"
    registry = ug.DatasetRegistry([record])
    opts = {"offline": True, "registry": registry, "cache_dir": cache}
    with pytest.raises(OfflineError, match="UGDATA_SNAPSHOT_DIR"):
        ug.download(record.id, **opts)
    retained = archive / record.retrieval.sha256
    retained.write_bytes(b"synthetic corruption")
    with pytest.raises(ChecksumError):
        ug.download(record.id, **opts)
    assert not list(cache.iterdir())
    from pathlib import Path

    retained.write_bytes(Path(record.retrieval.locator).read_bytes())
    assert ug.download(record.id, record.version, **opts).read_bytes() == retained.read_bytes()


def test_acquisition_and_diff():
    raw = synthetic_body([1.5, None])
    capture = {
        "id": "test.float",
        "code": "TEST.SERIES",
        "rule": "signed",
        "body": hashlib.sha256(raw).hexdigest(),
        "retrieved_at": "2000-01-01T00:00:00+00:00",
        "evidence": "https://synthetic.invalid/terms",
        "endpoint": "https://synthetic.invalid/data",
        "fields": dict(
            IndicatorName="Synthetic",
            Longdefinition="Synthetic series",
            Source="Synthetic provider",
            Unitofmeasure="ratio",
            License_Type="CC BY-4.0",
            License_URL="https://synthetic.invalid/terms",
            Dataset="WB_WDI",
            Periodicity="Annual",
        ),
    }
    prior = inspect_capture(capture, raw)
    assert (prior["usable"], prior["missing"]) == (1, 1)
    new = synthetic_body([2, None, 3])
    candidate = inspect_capture(dict(capture, body=hashlib.sha256(new).hexdigest()), new)
    candidate["license"] = "Synthetic changed terms"
    d = compare(candidate, prior, raw, new)
    assert d["observations"] == {"added": ["2002"], "removed": [], "revised": {"2000": [1.5, 2]}}
    assert d["potential_rights_changes"]["license"] == ["CC BY-4.0", "Synthetic changed terms"]
    assert observation_diff({"x": 1}, {})["removed"] == ["x"]
    with pytest.raises(DataFormatError, match="changed"):
        inspect_capture(capture, new)
    with pytest.raises(DataFormatError, match="No usable"):
        inspect_capture(capture, synthetic_body([None]))


def synthetic_csv(total=3):
    import csv

    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(COLUMNS)
    for sex, value in [("Male", 1), ("Female", 2), ("Total", total)]:
        writer.writerow(
            (
                "population_projection",
                "Synthetic",
                "Synthetic area",
                "district",
                "Synthetic parent",
                "2025-06-30",
                sex,
                value,
                "persons",
                REPORT,
            )
        )
    return out.getvalue().encode()


def test_valid_csv():
    frame = parse_projections(synthetic_csv())
    assert list(frame.population) == [2, 1, 3]
    assert set(frame.area) == {"Synthetic area"}


@pytest.mark.parametrize(
    "raw",
    [
        synthetic_csv(4),
        synthetic_csv().replace(b"district", b"village"),
        synthetic_csv().replace(b"2025-06-30", b"2025-01-01"),
        synthetic_csv().replace(b"Total,3", b"Female,3"),
        b"malformed",
    ],
)
def test_invalid_csv(raw):
    with pytest.raises(DataFormatError):
        parse_projections(raw)


def test_failed_acquisition_clears_obsolete_candidate(tmp_path, monkeypatch):
    import sys

    from maintainer import acquire

    dataset = "economy.gdp"
    staged = tmp_path / dataset
    staged.mkdir()
    (staged / "candidate.json").write_text("{}")

    def interrupted(*args):
        raise TimeoutError("synthetic timeout")

    monkeypatch.setattr(acquire, "WORK", tmp_path)
    monkeypatch.setattr(acquire, "capture", interrupted)
    monkeypatch.setattr(sys, "argv", ["acquire", "--id", dataset])
    assert acquire.main() == 1
    assert not (staged / "candidate.json").exists()
    report = json.loads((staged / "report.json").read_bytes())
    assert report["status"] == "failed" and report["error"] == "synthetic timeout"
