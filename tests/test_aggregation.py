"""Geographic and demographic aggregation of synthetic projection releases."""

import csv
from dataclasses import replace
from hashlib import sha256

import pytest

import ugdata as ug
from ugdata.errors import DataFormatError
from ugdata.ubos import COLUMNS, REPORT


def registry(tmp_path, *, incomplete=False):
    path = tmp_path / "synthetic.csv"
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(COLUMNS)
        areas = [
            ("district", "Twin", "North", 3),
            ("city", "Twin", "North", 4),
            ("subregion", "North", "Uganda", 7),
            ("district", "Other", "North", 0),
        ]
        for year in (2030, 2031):
            for level, area, parent, component in areas:
                if incomplete and year == 2031 and area == "Other":
                    continue
                for sex, value in (
                    ("Total", 2 * component),
                    ("Female", component),
                    ("Male", component),
                ):
                    writer.writerow(
                        (
                            "population_projection",
                            "Synthetic",
                            area,
                            level,
                            parent,
                            f"{year}-06-30",
                            sex,
                            value,
                            "persons",
                            REPORT,
                        )
                    )
    pinned = replace(
        ug.info("population.projections"),
        source_years=(2030, 2031),
        retrieval=ug.Retrieval("local", str(path), sha256(path.read_bytes()).hexdigest()),
    )
    return ug.DatasetRegistry([pinned])


def test_single_sex_single_geography_single_release(tmp_path):
    records = registry(tmp_path)
    opts = dict(registry=records, cache_dir=tmp_path / "cache", start_year=2031)
    cities = ug.aggregate_projections(area_type="city", sex="total", **opts)
    assert cities.population.tolist() == [8]
    districts = ug.aggregate_projections(area_type="district", sex="Female", offline=True, **opts)
    assert districts.population.tolist() == [3]
    assert districts.attrs["area_count"] == 2
    assert districts.attrs["dataset"] == records.info("population.projections")
    assert districts.attrs["filters"] == dict(area_type="district", sex="Female", start_year=2031)


@pytest.mark.parametrize(
    ("level", "category"),
    [
        (["district", "subregion"], "Total"),
        ("district", ["Female", "Total"]),
        ("all", "Total"),
        ("district", None),
    ],
)
def test_mixed_selections_rejected(tmp_path, level, category):
    with pytest.raises(ValueError):
        ug.aggregate_projections(area_type=level, sex=category, registry=registry(tmp_path))


def test_reject_incomplete_annual_geography(tmp_path):
    with pytest.raises(DataFormatError, match="consistent set"):
        ug.aggregate_projections(
            area_type="district", sex="Total", registry=registry(tmp_path, incomplete=True)
        )


def test_reject_census_schema(tmp_path):
    projections = registry(tmp_path).info("population.projections")
    census = replace(projections, format="census-counts")
    with pytest.raises(ValueError, match="projections release"):
        ug.aggregate_projections(
            area_type="city", sex="Female", registry=ug.DatasetRegistry([census])
        )
