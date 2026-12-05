"""Full-release quality decisions for synthetic, verified WDI bytes."""

import hashlib
import json
from dataclasses import replace

import pandas as pd
import pytest

import ugdata as ug
from ugdata.quality import audit_frame


def prepare(
    tmp_path, values, *, indicator="education.primary_enrolment", unit="", schema_change=False
):
    template = ug.info(indicator)
    rows = [
        dict(
            countryiso3code="UGA",
            country={"id": "UG", "value": "Uganda"},
            indicator={"id": template.indicator},
            date=str(2000 + i),
            value=v,
            decimal=0,
            obs_status="",
            unit=unit,
        )
        for i, v in enumerate(values)
    ]
    if schema_change:
        rows[0]["extra"] = True
    raw = json.dumps(
        [dict(page=1, pages=1, total=len(rows), per_page=100, sourceid="2"), rows]
    ).encode()
    path = tmp_path / "quality.json"
    path.write_bytes(raw)
    valid_years = [2000 + i for i, v in enumerate(values) if v is not None]
    record = replace(
        template,
        id="test.quality",
        snapshot=replace(template.snapshot, upstream_updated=None),
        source_rows=len(rows),
        populated_observations=len(valid_years),
        missing_observations=len(rows) - len(valid_years),
        source_years=(2000, 1999 + len(rows)),
        coverage=(min(valid_years), max(valid_years)),
        retrieval=ug.Retrieval("local", str(path), hashlib.sha256(raw).hexdigest()),
    )
    return record, {"registry": ug.DatasetRegistry([record]), "cache_dir": tmp_path / "cache"}


def test_gross_enrolment_explicit_gaps_and_serializable_report(tmp_path):
    r, opts = prepare(tmp_path, [None, 115, None, 90])
    report = ug.validate(r.id, **opts)
    assert report.ok and report.rows == 4 and report.missing == 2
    assert report.source_years == (2000, 2003) and report.populated_years == (2001, 2003)
    assert {(f.code, f.severity, f.count) for f in report.findings} == {
        ("missing_values", "info", 2),
        ("internal_gaps", "warning", 1),
    }
    assert json.loads(json.dumps(report.to_dict()))["sha256"] == r.retrieval.sha256
    assert report == ug.quality_report(r.id, offline=True, **opts)
    assert ug.load(r.id, **opts).value.tolist() == [pd.NA, 115, pd.NA, 90]


@pytest.mark.parametrize(
    ("options", "code"),
    [
        ({"unit": "unexpected"}, "source_unit"),
        ({"schema_change": True}, "source_schema"),
        ({"indicator": "health.infant_mortality"}, "mortality_bound"),
    ],
)
def test_release_specific_failures(tmp_path, options, code):
    record, opts = prepare(tmp_path, [1001], **options)
    report = ug.validate(record.id, **opts)
    assert not report.ok and code in {f.code for f in report.findings}


def test_quality_checks_duplicate_keys_and_normalized_dtype(tmp_path):
    record, opts = prepare(tmp_path, [1, 2])
    frame = ug.load(record.id, **opts)
    frame.loc[1, "year"] = frame.year.iat[0]
    report = audit_frame(record, frame)
    assert not report.ok and {"duplicate", "missing_source_years"} <= {
        f.code for f in report.findings
    }
    frame["year"] = frame.year.astype("string")
    assert audit_frame(record, frame).findings[0].code == "dtype"
