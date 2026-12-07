"""Numeric fidelity and review-to-retention boundaries for generated observations."""

import hashlib
import json

import pytest

from maintainer import acquire, review
from ugdata.errors import DataFormatError
from ugdata.json_input import read_json
from ugdata.worldbank import parse_series


def series(value):
    row = {
        "countryiso3code": "UGA",
        "country": {"id": "UG", "value": "Uganda"},
        "indicator": {"id": "TEST", "value": "Synthetic"},
        "date": "2001",
        "value": value,
    }
    meta = dict(page=1, pages=1, total=1, per_page=10, sourceid="2", lastupdated="2002-01-01")
    return json.dumps([meta, [row]]).encode()


def test_integer_precision_follows_registered_value_dtype():
    large = 2**53 + 1
    with pytest.raises(DataFormatError, match="exactly representable"):
        parse_series(series(large), "TEST", "signed")
    assert int(parse_series(series(large), "TEST", "count").population.iat[0]) == large
    assert int(parse_series(series(large + 1), "TEST", "signed").value.iat[0]) == large + 1


@pytest.mark.parametrize("token", [b"1e1000", b"-1e-1000"])
def test_json_numeric_range_violations(token):
    with pytest.raises(DataFormatError, match="range"):
        read_json(token)
    assert read_json(b"-0.00e-551") == 0


def test_staging_promotes_only_bytes_previously_reviewed(tmp_path, monkeypatch):
    retained = tmp_path / "retained"
    monkeypatch.setattr(review, "snapshot_dir", lambda: retained)
    folder = tmp_path / "test.float"
    folder.mkdir()
    capture = dict(
        id="test.float",
        code="TEST",
        rule="signed",
        retrieved_at="2002-01-01T00:00:00+00:00",
        endpoint="https://example.invalid/data",
        evidence="https://example.invalid/meta",
        fields=dict(
            IndicatorName="Synthetic",
            Longdefinition="Imaginary",
            Source="Fixture",
            Unitofmeasure="unit",
            License_Type="CC BY-4.0",
            License_URL="https://example.invalid/terms",
            Dataset="WB_WDI",
            Periodicity="Annual",
        ),
    )

    def stage(value):
        raw = series(value)
        digest = hashlib.sha256(raw).hexdigest()
        (folder / digest).write_bytes(raw)
        (folder / "capture.json").write_text(
            json.dumps(dict(capture, body=digest)), encoding="utf-8"
        )
        return digest

    old = stage(2)
    first, _ = review.validate(folder, {})
    assert not (retained / old).exists()
    reviewed = {first["id"]: first}
    review.validate(folder, reviewed)
    assert (retained / old).read_bytes() == series(2)
    revised = stage(3)
    _, changes = review.validate(folder, reviewed)
    assert changes["observations"]["revised"] == {"2001": [2, 3]}
    assert not (retained / revised).exists()


def test_projection_candidate_remains_in_staging(tmp_path, monkeypatch):
    raw = b"synthetic validated candidate"
    digest = hashlib.sha256(raw).hexdigest()
    candidate = {"id": acquire.PROJECTIONS, "sha256": digest}
    monkeypatch.setattr(acquire, "projections_capture", lambda: (candidate, raw))
    retained = tmp_path / "private"
    monkeypatch.setattr(acquire, "snapshot_dir", lambda: retained)
    stage = tmp_path / "staged"
    acquire.check_projections(stage, None)
    assert (stage / digest).read_bytes() == raw
    assert not retained.exists()
