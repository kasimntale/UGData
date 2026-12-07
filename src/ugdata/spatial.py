"""Read pinned local boundary data and measure polygons without altering source geometry."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from numbers import Real
from typing import TYPE_CHECKING

import pandas as pd

from .errors import DataFormatError
from .json_input import read_json
from .metadata import DatasetMetadata
from .quality import Finding

if TYPE_CHECKING:
    import geopandas as gpd


def _geo():
    try:
        import geopandas
        import pyproj
        import shapely
    except ImportError as exc:
        raise ImportError(
            "Spatial operations require the optional dependencies: pip install 'ugdata[geo]'"
        ) from exc
    return geopandas, pyproj, shapely


def _spatial(record):
    if record.spatial is None:
        raise ValueError(f"{record.id} has no boundary metadata.")
    return record.spatial


@dataclass(frozen=True)
class SpatialReport:
    """Counts refer to the complete release. Overlap counts refer to feature pairs."""

    dataset_id: str
    version: str
    sha256: str
    feature_count: int | None
    bbox: tuple[float, float, float, float] | None
    findings: tuple[Finding, ...]

    @property
    def ok(self) -> bool:
        return all(f.severity != "failure" for f in self.findings)

    def to_dict(self) -> dict:
        return {**asdict(self), "ok": self.ok}


def _same_bounds(first, second):
    return len(first) == len(second) == 4 and all(
        math.isclose(a, b, rel_tol=0, abs_tol=1e-8) for a, b in zip(first, second, strict=True)
    )


def _position(x, y):
    return (
        isinstance(x, Real)
        and not isinstance(x, bool)
        and -180 <= x <= 180
        and isinstance(y, Real)
        and not isinstance(y, bool)
        and -90 <= y <= 90
    )


def _check_polygon(polygon):
    if not isinstance(polygon, list) or not polygon:
        raise DataFormatError("A polygon requires at least one linear ring")
    for ring in polygon:
        if not isinstance(ring, list) or len(ring) < 4 or ring[0] != ring[-1]:
            raise DataFormatError(
                "Each linear ring must have at least four positions and be closed"
            )
        for point in ring:
            if not isinstance(point, list) or len(point) != 2 or not _position(*point):
                raise DataFormatError("Expected finite 2D longitude/latitude coordinates in range")


def audit_geo_bytes(raw: bytes, record: DatasetMetadata) -> tuple[gpd.GeoDataFrame, SpatialReport]:
    """Parse a WGS84 polygon FeatureCollection from local bytes and check the complete release."""
    gpd, pyproj, shapely = _geo()
    spatial = _spatial(record)
    if len(raw) > 8 * 1024 * 1024:
        raise DataFormatError("Boundary GeoJSON exceeds the 8 MiB parser limit")
    collection = read_json(raw)
    if not isinstance(collection, dict) or collection.get("type") != "FeatureCollection":
        raise DataFormatError("Expected a GeoJSON FeatureCollection")
    crs = pyproj.CRS.from_user_input(spatial.crs)
    if not crs.equals(pyproj.CRS("EPSG:4326"), ignore_axis_order=True):
        raise DataFormatError("The registered GeoJSON coordinate system must be WGS84")
    if "crs" in collection:
        declaration = collection["crs"]
        # Older exports can explicitly name the default CRS. Never resolve a linked CRS.
        names = {
            "urn:ogc:def:crs:OGC:1.3:CRS84",
            "OGC:CRS84",
            "EPSG:4326",
            "urn:ogc:def:crs:EPSG::4326",
        }
        if (
            not isinstance(declaration, dict)
            or declaration.get("type") != "name"
            or not isinstance(declaration.get("properties"), dict)
            or declaration["properties"].get("name") not in tuple(names)
        ):
            raise DataFormatError("Unsupported GeoJSON CRS declaration")
    features = collection.get("features")
    if not isinstance(features, list) or len(features) != spatial.feature_count or not features:
        raise DataFormatError("Feature list differs from the registered feature count")
    properties, geometries, ids = [], [], []
    fields = {field.name for field in record.schema if field.name != "geometry"}
    for feature in features:
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise DataFormatError("Expected a GeoJSON Feature")
        attributes, geom = feature.get("properties"), feature.get("geometry")
        if not isinstance(attributes, dict) or "geometry" in attributes:
            raise DataFormatError("Expected feature properties without a reserved geometry column")
        if set(attributes) != fields:
            raise DataFormatError("Feature attributes differ from the reviewed schema")
        if any(not isinstance(value, str) for value in attributes.values()):
            raise DataFormatError("Expected string-valued geographic properties")
        if "crs" in feature or not isinstance(geom, dict) or "crs" in geom:
            raise DataFormatError("Expected a geometry using the collection coordinate system")
        kind, coords = geom.get("type"), geom.get("coordinates")
        if kind not in ("Polygon", "MultiPolygon") or kind not in spatial.geometry_types:
            raise DataFormatError(f"Unexpected boundary geometry type {kind!r}")
        parts = [coords] if kind == "Polygon" else coords
        if not isinstance(parts, list) or not parts:
            raise DataFormatError("Missing polygon coordinates")
        for part in parts:
            _check_polygon(part)
        if "id" in feature and (
            type(feature["id"]) not in (str, int, float)
            or (type(feature["id"]) is float and not math.isfinite(feature["id"]))
        ):
            raise DataFormatError("GeoJSON feature id must be a string or finite number")
        geometries.append(shapely.geometry.shape(geom))
        properties.append(attributes)
        ids.append(feature.get("id"))
    # Avoid pandas converting nullable integer-valued attributes to imprecise float64.
    data = pd.DataFrame(properties, dtype=object)
    if any(identifier is not None for identifier in ids):
        if "geojson_id" in data:
            raise DataFormatError("GeoJSON id collides with a publisher property named geojson_id")
        data["geojson_id"] = pd.Series(ids, dtype=object)
    frame = gpd.GeoDataFrame(data, geometry=geometries, crs=crs)
    report = validate_geo_frame(frame, record)
    if "bbox" in collection and report.bbox is not None:
        bbox = collection["bbox"]
        if (
            not isinstance(bbox, list)
            or not all(type(v) in (float, int) for v in bbox)
            or not _same_bounds(bbox, report.bbox)
        ):
            raise DataFormatError("Declared GeoJSON bounding box differs from the geometry extent")
    frame.attrs["dataset"] = record
    return frame, report


def parse_geo(raw: bytes, record: DatasetMetadata) -> gpd.GeoDataFrame:
    """Return the original geometry only after full-release validation."""
    frame, report = audit_geo_bytes(raw, record)
    if not report.ok:
        raise DataFormatError(
            " ".join(f.message for f in report.findings if f.severity == "failure")
        )
    return frame


def _overlap_pairs(geometry, shapely):
    """Count polygon interiors intersecting in an area, including containment and equality."""
    values = geometry.to_numpy()
    tree = shapely.STRtree(values)
    overlaps = 0
    duplicates = 0
    for i, polygon in enumerate(values):
        candidates = tree.query(polygon)
        others = values[candidates[candidates > i]]
        overlapping = others[shapely.relate_pattern(polygon, others, "2********")]
        overlaps += len(overlapping)
        duplicates += int(shapely.equals(polygon, overlapping).sum())
    return overlaps, duplicates


def validate_geo_frame(frame: gpd.GeoDataFrame, record: DatasetMetadata) -> SpatialReport:
    """Audit geometry, release coverage, keys and within-layer topology without repairs."""
    gpd, pyproj, shapely = _geo()
    spatial = _spatial(record)
    findings = []
    bbox = None

    def add(code, count, message, severity="failure"):
        if count:
            findings.append(Finding(code, severity, int(count), message))

    def result():
        return SpatialReport(
            record.id, record.version, record.retrieval.sha256, len(frame), bbox, tuple(findings)
        )

    if spatial.coverage_note:
        add("coverage_comparison", 1, spatial.coverage_note, "warning")

    add(
        "feature_count",
        len(frame) != spatial.feature_count,
        "Feature count differs from the manifest.",
    )
    if not isinstance(frame, gpd.GeoDataFrame) or frame.active_geometry_name not in frame.columns:
        add("geometry_column", 1, "Expected an active GeoDataFrame geometry column.")
        return result()
    add(
        "crs",
        frame.crs is None or not frame.crs.equals(pyproj.CRS(spatial.crs), ignore_axis_order=True),
        "CRS missing or different from the release CRS.",
    )
    for field in (spatial.id_field, spatial.name_field, spatial.parent_field):
        if field is None:
            continue
        if field not in frame:
            add("missing_field", 1, f"Missing geographic property {field!r}.")
            continue
        acceptable = frame[field].map(lambda value: isinstance(value, str) and bool(value.strip()))
        add(
            "invalid_identifier",
            (~acceptable).sum(),
            f"Invalid or empty geographic property {field!r}.",
        )
        if acceptable.all():
            duplicated = frame[field].duplicated(keep=False).sum()
            if field == spatial.id_field:
                add("duplicate_id", duplicated, f"Source identifier {field!r} repeats.")
            elif field == spatial.name_field:
                add(
                    "repeated_name",
                    duplicated,
                    f"Repeated {field!r} labels require identifiers.",
                    "info",
                )
    geometry = frame.geometry
    empty = geometry.isna() | geometry.is_empty
    add("empty_geometry", empty.sum(), "Missing or empty geometry.")
    add(
        "geometry_type",
        (~empty & ~geometry.geom_type.isin(spatial.geometry_types)).sum(),
        "Unexpected geometry type.",
    )
    add("invalid_geometry", (~empty & ~geometry.is_valid).sum(), "Geometry fails OGC validity.")
    if not empty.all():
        extent = tuple(float(v) for v in geometry.total_bounds)
        if all(math.isfinite(v) for v in extent):
            bbox = extent
            add(
                "bbox",
                not _same_bounds(extent, spatial.bbox),
                "Coordinate extent differs from the reviewed bounds.",
            )
            if frame.crs is not None and frame.crs.is_geographic:
                add(
                    "coordinate_range",
                    not (_position(*extent[:2]) and _position(*extent[2:])),
                    "Longitude or latitude outside valid WGS84 bounds.",
                )
        else:
            add("coordinate_range", 1, "Nonfinite coordinate extent.")
    if not any(f.code in {"empty_geometry", "invalid_geometry", "geometry_type"} for f in findings):
        overlaps, duplicates = _overlap_pairs(geometry, shapely)
        add("overlap", overlaps, "Polygon interiors overlap within the administrative layer.")
        add("duplicate_geometry", duplicates, "Multiple features have identical spatial coverage.")
    return result()


def _require_polygons(frame):
    gpd, _, _ = _geo()
    if (
        not isinstance(frame, gpd.GeoDataFrame)
        or frame.active_geometry_name not in frame.columns
        or frame.crs is None
    ):
        raise ValueError("Provide a GeoDataFrame with a known CRS.")
    geometry = frame.geometry
    if not (
        geometry.geom_type.isin(["Polygon", "MultiPolygon"])
        & geometry.is_valid
        & ~geometry.is_empty
    ).all():
        raise ValueError("Measurements and lookups require valid, nonempty polygons.")


def transform_crs(frame: gpd.GeoDataFrame, target_crs) -> gpd.GeoDataFrame:
    """Return a reprojected copy retaining the original release metadata."""
    _require_polygons(frame)
    result = frame.to_crs(target_crs)
    _require_polygons(result)
    result.attrs = dict(frame.attrs)
    result.attrs["transformations"] = (
        *frame.attrs.get("transformations", ()),
        f"Transform from {frame.crs} to {result.crs}",
    )
    return result


def area_km2(frame: gpd.GeoDataFrame) -> pd.Series:
    """WGS84 ellipsoidal area by feature for local polygons with extents under 180 degrees."""
    _, pyproj, shapely = _geo()
    _require_polygons(frame)
    wgs = frame.to_crs("EPSG:4326").geometry
    geod = pyproj.Geod(ellps="WGS84")
    areas = []
    for geometry in wgs:
        west, south, east, north = geometry.bounds
        if not (_position(west, south) and _position(east, north)) or east - west >= 180:
            raise ValueError(
                "Geodesic area requires a local polygon within longitude/latitude bounds."
            )
        pieces = (geometry,) if geometry.geom_type == "Polygon" else geometry.geoms
        total = 0.0
        for polygon in pieces:
            oriented = shapely.geometry.polygon.orient(polygon, sign=1.0)
            area, _ = geod.geometry_area_perimeter(oriented)
            if not math.isfinite(area) or area <= 0:
                raise ValueError("Polygon does not have a finite positive geodesic area.")
            total += area
        areas.append(total / 1_000_000)
    result = pd.Series(areas, index=frame.index, name="area_km2", dtype="float64")
    result.attrs = dict(frame.attrs)
    result.attrs.update(
        unit="km²",
        transformations=(
            *frame.attrs.get("transformations", ()),
            "WGS84 ellipsoidal polygon area in km², subtracting interior holes",
        ),
    )
    return result


def distance_km(lon1: float, lat1: float, lon2: float, lat2: float) -> float:
    """Distance along a WGS84 geodesic between longitude/latitude pairs, in kilometres."""
    _, pyproj, _ = _geo()
    if not (_position(lon1, lat1) and _position(lon2, lat2)):
        raise ValueError("Provide finite longitude and latitude in degrees.")
    return pyproj.Geod(ellps="WGS84").inv(lon1, lat1, lon2, lat2)[2] / 1000


def representative_points(frame: gpd.GeoDataFrame) -> gpd.GeoSeries:
    """Return on-surface label points in the input CRS."""
    _require_polygons(frame)
    points = frame.geometry.representative_point()
    points.attrs = dict(frame.attrs)
    points.attrs["transformations"] = (
        *frame.attrs.get("transformations", ()),
        "Compute representative point",
    )
    return points


def locate_point(frame: gpd.GeoDataFrame, longitude: float, latitude: float) -> gpd.GeoDataFrame:
    """Return every polygon covering a WGS84 point, including shared edges."""
    gpd, _, shapely = _geo()
    _require_polygons(frame)
    if not _position(longitude, latitude):
        raise ValueError("Provide finite longitude and latitude in degrees.")
    point = (
        gpd.GeoSeries([shapely.Point(longitude, latitude)], crs="EPSG:4326")
        .to_crs(frame.crs)
        .iloc[0]
    )
    result = frame.loc[frame.geometry.covers(point)].copy()
    result.attrs = dict(frame.attrs)
    result.attrs["filters"] = {
        **frame.attrs.get("filters", {}),
        "covers_wgs84": [longitude, latitude],
    }
    return result
