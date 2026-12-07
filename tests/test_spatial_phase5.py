"""Geometric source metadata and validated analysis inputs."""

import json

import pandas as pd
import pytest

import ugdata as ug
from ugdata.errors import DataFormatError
from ugdata.spatial import parse_geo

pytest.importorskip("geopandas")
from .test_spatial import pair, release  # noqa: E402, F401


@pytest.mark.parametrize("value", [None, ["synthetic"], True, {"id": "value"}])
def test_feature_ids_have_geojson_scalar_types(release, value):  # noqa: F811
    record, raw = release
    collection = json.loads(raw)
    collection["features"][0]["id"] = value
    with pytest.raises(DataFormatError, match="feature id"):
        parse_geo(json.dumps(collection).encode(), record)


def test_area_retains_pinned_source_and_transform(pair):  # noqa: F811
    frame, _, _ = pair
    projected = ug.transform_crs(frame, "EPSG:3857")
    result = ug.area_km2(projected)
    assert result.attrs["dataset"] == frame.attrs["dataset"]
    assert result.attrs["unit"] == "km²"
    assert result.attrs["transformations"][:-1] == projected.attrs["transformations"]


def test_join_validates_current_geometry_and_year(pair):  # noqa: F811
    frame, stats, crosswalk = pair
    damaged = frame.copy()
    damaged.at[0, "geometry"] = None
    with pytest.raises(ValueError, match="polygons"):
        ug.join_geo(damaged, stats, crosswalk=crosswalk)
    for year in (True, "2025", 2000):
        with pytest.raises(ValueError, match="year"):
            ug.join_geo(frame, stats.assign(year=year), crosswalk=crosswalk)


def test_density_rejects_unknown_status(pair):  # noqa: F811
    frame, stats, crosswalk = pair
    joined = ug.join_geo(frame, stats, crosswalk=crosswalk)
    joined.loc[0, "join_status"] = pd.NA
    with pytest.raises(ValueError, match="matched"):
        ug.population_density(joined)
