"""Public research workflows exercised against small synthetic snapshots."""

import csv
import hashlib
import io
import json
from dataclasses import replace

import pandas as pd
import pytest

import ugdata as ug
from ugdata.ubos import COLUMNS, REPORT


def release(template, dataset_id, raw, tmp_path):
    path = tmp_path / dataset_id
    path.write_bytes(raw)
    return replace(
        template,
        id=dataset_id,
        snapshot=replace(template.snapshot, upstream_updated=None),
        retrieval=ug.Retrieval("local", str(path), hashlib.sha256(raw).hexdigest()),
    )


@pytest.fixture
def series(tmp_path):
    template = ug.info("economy.gdp")
    registry = ug.DatasetRegistry()
    for key, years, values in [
        ("test.a", [2000, 2001], [None, 2.5]),
        ("test.b", [2001, 2002], [None, 4]),
    ]:
        rows = [
            dict(
                countryiso3code="UGA",
                country=dict(id="UG", value="Uganda"),
                indicator=dict(id=template.indicator),
                date=str(year),
                value=value,
            )
            for year, value in zip(years, values, strict=True)
        ]
        page = [dict(page=1, pages=1, total=2, per_page=100, sourceid="2"), rows]
        registry.register(release(template, key, json.dumps(page).encode(), tmp_path))
    return {"registry": registry, "cache_dir": tmp_path / "cache"}


def test_filter_retains_source_null_and_provenance(series):
    full = ug.load("test.a", **series)
    view = ug.load("test.a", year=2000, offline=True, **series)
    assert view.year.tolist() == [2000] and view.value.isna().all()
    assert view.attrs == dict(full.attrs, filters={"year": 2000})
    assert ug.load("test.a", end_year=1999, **series).empty


def test_cached_publisher_load_skips_transport_setup(series, monkeypatch):
    ug.download("test.a", **series)
    source = series["registry"].info("test.a")
    pinned = replace(source, retrieval=replace(source.retrieval, adapter="wdi"))

    def unexpected_transport(*args, **kwargs):
        pytest.fail("A verified cache hit constructed a network transport")

    monkeypatch.setattr(ug, "HTTPSAdapter", unexpected_transport)
    for offline in (False, True):
        frame = ug.load(
            pinned.id,
            pinned.version,
            year=2001,
            cache_dir=series["cache_dir"],
            registry=ug.DatasetRegistry([pinned]),
            offline=offline,
        )
        assert frame.value.tolist() == [2.5]


@pytest.mark.parametrize(
    "filters",
    [
        {"start_year": True},
        {"year": "2000"},
        {"year": 0},
        {"end_year": 1900, "start_year": 1901},
        {"year": 2000, "start_year": 2000},
        {"sex": "Female"},
    ],
)
def test_reject_invalid_filters(series, filters):
    with pytest.raises(ValueError):
        ug.load("test.a", offline=True, **filters, **series)


def test_geographic_filter(tmp_path):
    body = io.StringIO()
    writer = csv.writer(body)
    writer.writerow(COLUMNS)
    for level, parent in [("district", "North"), ("district", "West"), ("city", "North")]:
        for sex, value in [("Female", 1), ("Male", 2), ("Total", 3)]:
            writer.writerow(
                [
                    "population_projection",
                    "Synthetic",
                    "Twin",
                    level,
                    parent,
                    "2030-06-30",
                    sex,
                    value,
                    "persons",
                    REPORT,
                ]
            )
    record = release(
        ug.info("population.projections"), "test.geo", body.getvalue().encode(), tmp_path
    )
    opts = {"registry": ug.DatasetRegistry([record]), "cache_dir": tmp_path / "cache"}
    with pytest.raises(ValueError, match="Ambiguous"):
        ug.load(record.id, area="Twin", area_type="district", **opts)
    view = ug.load(
        record.id,
        area="Twin",
        parent="North",
        area_type="CITY",
        sex="female",
        year=2030,
        offline=True,
        **opts,
    )
    assert view.population.tolist() == [1] and view.sex.tolist() == ["Female"]
    assert view.attrs["dataset"] == record
    with pytest.raises(ValueError, match="Unknown area"):
        ug.load(record.id, area="Absent", **opts)
    with pytest.raises(TypeError, match="district"):
        ug.load(record.id, district="Twin", **opts)


def test_combine_published_keys_and_nulls(series):
    ids = ["test.a", "test.b"]
    inner = ug.combine(ids, **series)
    assert list(inner) == ["country_code", "year", *ids]
    assert inner.year.tolist() == [2001] and pd.isna(inner["test.b"].iat[0])
    outer = ug.combine(ids, how="outer", offline=True, **series)
    assert outer.year.tolist() == [2000, 2001, 2002]
    assert outer.attrs["datasets"] == {k: series["registry"].info(k) for k in ids}
    assert outer.attrs["units"]["test.a"] == series["registry"].info("test.a").standardized_unit
    assert ug.combine(ids, start_year=2001, end_year=2001, **series).equals(inner)


def test_combine_rejects_duplicate_keys(series, monkeypatch):
    load = ug.load

    def repeated(*args, **kwargs):
        frame = load(*args, **kwargs)
        return pd.concat([frame, frame], ignore_index=True)

    monkeypatch.setattr(ug, "load", repeated)
    with pytest.raises(ValueError, match="duplicate"):
        ug.combine(["test.a", "test.b"], **series)


@pytest.mark.parametrize(
    "ids",
    [
        ["economy.gdp", "population.projections"],
        ["education.primary_enrolment", "economy.gdp"],
        ["economy.gdp", "economy.gdp"],
    ],
)
def test_reject_incompatible_comparison_before_download(ids):
    with pytest.raises(ValueError):
        ug.combine(ids, offline=True)
