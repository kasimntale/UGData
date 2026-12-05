"""Synthetic geometry and release-paired statistical alignment."""

import hashlib
import json
from dataclasses import replace

import pandas as pd
import pytest

import ugdata as ug
from ugdata.errors import DataFormatError
from ugdata.spatial import parse_geo

gpd = pytest.importorskip("geopandas")
from shapely.geometry import GeometryCollection, Polygon, box, mapping  # noqa: E402


@pytest.fixture
def release(tmp_path):
    features = []
    for i in range(2):
        features.append(
            dict(
                type="Feature",
                properties=dict(code=str(i), label="Shared"),
                geometry=mapping(box(i, 0, i + 1, 1)),
            )
        )
    raw = json.dumps(dict(type="FeatureCollection", features=features)).encode()
    path = tmp_path / "source.json"
    path.write_bytes(raw)
    template = ug.info("geography.regions")
    metadata = replace(
        template.spatial,
        id_field="code",
        name_field="label",
        admin_level="district",
        feature_count=2,
        bbox=(0, 0, 2, 1),
        vintage="2017",
    )
    record = replace(
        template,
        id="synthetic.boundaries",
        spatial=metadata,
        geographic_level="district",
        schema=(
            ug.Field("code", "string"),
            ug.Field("label", "string"),
            ug.Field("geometry", "geometry"),
        ),
        retrieval=ug.Retrieval("local", str(path), hashlib.sha256(raw).hexdigest()),
    )
    return record, raw


def test_loading(release, tmp_path, monkeypatch):
    record, raw = release
    opts = dict(registry=ug.DatasetRegistry([record]), cache_dir=tmp_path / "cache")
    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(tmp_path / "empty"))
    frame = ug.load_geo(record.id, record.version, admin_level="district", feature_id="0", **opts)
    assert list(frame.code) == ["0"] and frame.attrs["filters"]["feature_id"] == "0"
    assert frame.attrs["dataset"] == record
    assert ug.download(record.id, offline=True, **opts).read_bytes() == raw
    assert ug.quality_report(record.id, offline=True, **opts).ok
    for args in (
        dict(area="shared"),
        dict(area="absent"),
        dict(feature_id="other"),
        dict(admin_level="city"),
    ):
        with pytest.raises(ValueError):
            ug.load_geo(record.id, offline=True, **args, **opts)
    with pytest.raises(TypeError):
        ug.load_geo(record.id, year=2017, **opts)


@pytest.mark.parametrize(
    "case",
    [
        "unclosed",
        "coordinates",
        "linked_crs",
        "declared_crs",
        "geometry_collection",
        "absent",
        "schema",
        "count",
        "bbox",
    ],
)
def test_malformed(release, case):
    record, raw = release
    data = json.loads(raw)
    first = data["features"][0]
    if case == "unclosed":
        first["geometry"]["coordinates"][0].pop()
    elif case == "coordinates":
        first["geometry"]["coordinates"][0][1] = [2, 1000]
    elif case in ("linked_crs", "declared_crs"):
        data["crs"] = dict(
            type="link" if case == "linked_crs" else "name", properties=dict(name="EPSG:3857")
        )
    elif case == "geometry_collection":
        first["geometry"] = mapping(GeometryCollection())
    elif case == "absent":
        first["geometry"] = None
    elif case == "schema":
        first["properties"]["extra"] = "unexpected"
    elif case == "count":
        data["features"].pop()
    else:
        data["bbox"] = [0, 0, 20, 10]
    with pytest.raises(DataFormatError):
        parse_geo(json.dumps(data).encode(), record)


@pytest.mark.parametrize(
    "case",
    [
        "crs",
        "empty_geometry",
        "invalid_geometry",
        "geometry_type",
        "duplicate_id",
        "duplicate_geometry",
        "overlap",
    ],
)
def test_geometry_findings(release, case):
    record, raw = release
    frame = parse_geo(raw, record)
    if case == "crs":
        frame = frame.set_crs("EPSG:3857", allow_override=True)
    elif case == "duplicate_id":
        frame.loc[1, "code"] = "0"
    else:
        frame.at[1, "geometry"] = {
            "empty_geometry": None,
            "geometry_type": GeometryCollection(),
            "invalid_geometry": Polygon([(0, 0), (1, 1), (1, 0), (0, 1), (0, 0)]),
            "overlap": box(0.5, 0, 2, 1),
            "duplicate_geometry": frame.geometry.iloc[0],
        }[case]
        if case == "geometry_type":
            from shapely.geometry import Point

            frame.at[1, "geometry"] = Point(1, 1)
    report = ug.validate_geo_frame(frame, record)
    assert not report.ok and case in {f.code for f in report.findings}


def test_coordinate_operations(release):
    record, raw = release
    frame = parse_geo(raw, record)
    assert ug.validate_geo_frame(frame, record).ok
    assert list(ug.locate_point(frame, 1, 0.5).code) == ["0", "1"]
    assert ug.locate_point(frame, 5, 0.5).empty
    assert frame.geometry.covers(ug.representative_points(frame)).all()
    transformed = ug.transform_crs(frame, 3857)
    assert transformed.crs.to_epsg() == 3857 and frame.crs.to_string() == "OGC:CRS84"
    assert list(ug.area_km2(frame)) == pytest.approx(list(ug.area_km2(transformed)))
    assert ug.distance_km(0, 0, 1, 0) == pytest.approx(111.31949, rel=1e-6)
    with pytest.raises(ValueError):
        ug.distance_km(0, 91, 0, 0)
    shell = box(0, 0, 1, 1)
    hole = box(0.2, 0.2, 0.4, 0.4)
    shapes = gpd.GeoDataFrame(
        geometry=[shell, hole, Polygon(shell.exterior, [hole.exterior])], crs=4326
    )
    areas = ug.area_km2(shapes)
    assert areas[0] - areas[1] == pytest.approx(areas[2])
    assert ug.locate_point(shapes.iloc[[2]], 0.3, 0.3).empty


@pytest.fixture
def pair(release):
    record, raw = release
    frame = parse_geo(raw, record)
    stats = replace(
        ug.info("population.projections"),
        id="synthetic.projections",
        geographic_reference_period="2017",
    )
    table = pd.DataFrame(
        dict(
            area_type=["district"] * 2,
            parent=["P"] * 2,
            area=["A", "B"],
            year=[2025] * 2,
            sex=["Total"] * 2,
            population=pd.array([100, None], dtype="Int64"),
        )
    )
    table.attrs["dataset"] = stats

    def identity(r):
        return r.id, r.version, r.retrieval.sha256

    crosswalk = ug.GeoCrosswalk(
        identity(record),
        identity(stats),
        "district",
        "district",
        "2017",
        "Synthetic fixture definitions",
        ((("district", "P", "A"), "0"), (("district", "P", "B"), "1")),
    )
    return frame, table, crosswalk


def test_join_and_density(pair):
    frame, table, crosswalk = pair
    joined = ug.join_geo(frame, table, crosswalk=crosswalk)
    assert joined.attrs["join_report"]["matched"] == 2
    assert set(joined.attrs["datasets"]) == {"synthetic.boundaries", "synthetic.projections"}
    result = ug.population_density(joined)
    assert result.population_density[0] == pytest.approx(100 / ug.area_km2(frame)[0])
    assert pd.isna(result.population_density[1])
    assert result.attrs["units"]["population_density"] == "persons/km²"


def test_catalog_release_requires_reviewed_crosswalk(pair):
    frame, table, crosswalk = pair
    real = ug.info("population.projections")
    table.attrs["dataset"] = real
    other = replace(crosswalk, statistical_release=(real.id, real.version, real.retrieval.sha256))
    with pytest.raises(ug.GeoJoinError, match="reviewed crosswalk"):
        ug.join_geo(frame, table, crosswalk=other)


def test_mixed_population_slices_rejected(pair):
    frame, table, crosswalk = pair
    for field, other in (("year", 2031), ("sex", "Female"), ("area_type", "subregion")):
        mixed = table.copy()
        mixed.loc[1, field] = other
        with pytest.raises(ValueError):
            ug.join_geo(frame, mixed, crosswalk=crosswalk)


def test_geographic_parser_size_limit(release):
    record, _ = release
    with pytest.raises(DataFormatError, match="8 MiB"):
        parse_geo(bytes(8 * 1024**2 + 1), record)


def test_unmatched(pair):
    frame, table, crosswalk = pair
    partial = replace(crosswalk, links=crosswalk.links[:1])
    with pytest.raises(ug.GeoJoinError) as exc:
        ug.join_geo(frame, table, crosswalk=partial)
    assert exc.value.report["unmatched_statistics"] == [("district", "P", "B")]
    outer = ug.join_geo(frame, table, crosswalk=partial, strict=False)
    assert set(outer.join_status) == {"matched", "statistics_only", "boundary_only"}
    with pytest.raises(ValueError):
        ug.population_density(outer)


@pytest.mark.parametrize(
    "field,value", [("reference_period", "2024"), ("boundary_level", "region"), ("evidence", "")]
)
def test_incompatible(pair, field, value):
    frame, table, crosswalk = pair
    with pytest.raises(ug.GeoJoinError):
        ug.join_geo(frame, table, crosswalk=replace(crosswalk, **{field: value}))


def test_ambiguous(pair):
    frame, table, crosswalk = pair
    table.loc[1, "area"] = "A"
    with pytest.raises(ug.GeoJoinError) as exc:
        ug.join_geo(frame, table, crosswalk=crosswalk, strict=False)
    assert exc.value.report["ambiguous_statistics"] == [("district", "P", "A")]


@pytest.mark.parametrize("extension", [".csv", ".geojson", ".gpkg"])
def test_export_provenance(pair, tmp_path, extension):
    frame, table, _ = pair
    output = table if extension == ".csv" else ug.transform_crs(frame, 3857)
    path, sidecar = ug.export(output, tmp_path / ("data" + extension))
    metadata = json.loads(sidecar.read_bytes())
    assert metadata["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert metadata["sources"][0]["sha256"] == output.attrs["dataset"].retrieval.sha256
    if extension != ".csv":
        saved = gpd.read_file(path)
        assert len(saved) == 2 and saved.crs is not None
        assert metadata["transformations"]
    with pytest.raises(FileExistsError):
        ug.export(output, path)
    with pytest.raises(PermissionError):
        ug.export(output, tmp_path / ("public" + extension), distribution=True)
