"""One-to-one alignment through evidence for a particular pair of releases."""

from collections import Counter
from dataclasses import asdict, dataclass

import pandas as pd

from .metadata import DatasetMetadata
from .spatial import _require_polygons

Release = tuple[str, str, str]
AreaKey = tuple[str, ...]


@dataclass(frozen=True)
class GeoCrosswalk:
    """Explicit statistical keys to boundary IDs for one dated pair of source artifacts."""

    boundary_release: Release
    statistical_release: Release
    boundary_level: str
    statistical_level: str
    reference_period: str
    evidence: str
    links: tuple[tuple[AreaKey, str], ...]


class GeoJoinError(ValueError):
    """Alignment failed. The report records unmatched and ambiguous identifiers."""

    def __init__(self, message: str, report: dict):
        super().__init__(message)
        self.report = report


# Release pairs enter this list only when a source establishes their correspondence.
_REVIEWED: tuple[GeoCrosswalk, ...] = ()


def _release(record: DatasetMetadata) -> Release:
    return record.id, record.version, record.retrieval.sha256


def join_geo(boundaries, population, *, strict=True, crosswalk: GeoCrosswalk | None = None):
    """Align one year, one population category and one geographic level. Keep all rows."""
    from . import _catalog

    boundary = boundaries.attrs.get("dataset")
    statistics = population.attrs.get("dataset")
    if not isinstance(boundary, DatasetMetadata) or not getattr(boundary, "spatial", None):
        raise ValueError("Boundaries require spatial release metadata from load_geo")
    if not isinstance(statistics, DatasetMetadata):
        raise ValueError("Statistics require release metadata from load")
    measure = statistics.schema[-1].name
    if (
        type(strict) is not bool
        or not boundaries.columns.is_unique
        or not population.columns.is_unique
        or boundaries.empty
        or population.empty
    ):
        raise ValueError("Select nonempty tables with unique columns and a boolean strict option")
    spec = boundary.spatial
    _require_polygons(boundaries)
    if boundaries.geometry.name != "geometry":
        raise ValueError("Boundaries require an active geometry column and known CRS")
    reserved = {"_ug_match", "_ug_status", "join_status"}
    if reserved.intersection(boundaries.columns) or (reserved | {"geometry"}).intersection(
        population.columns
    ):
        raise ValueError("Input columns conflict with spatial join fields")
    if (
        not {"year", measure}.issubset(population)
        or population.year.isna().any()
        or not pd.api.types.is_integer_dtype(population.year)
        or pd.api.types.is_bool_dtype(population.year)
        or (population.year.nunique() != 1)
    ):
        raise ValueError("Select a single source year and its registered measure")
    first, last = statistics.source_years or (1, 9999)
    if not first <= int(population.year.iloc[0]) <= last:
        raise ValueError("Selected year is outside the statistical release")
    if statistics.format == "ubos-projections-v1":
        keys = ["area_type", "parent", "area"]
        if not {*keys, "sex"}.issubset(population) or (
            population.sex.nunique(dropna=False) != 1
            or population.sex.iloc[0] not in {"Total", "Female", "Male"}
            or population.area_type.nunique(dropna=False) != 1
        ):
            raise ValueError("Select one projection area_type and one sex category")
        level = population.area_type.iloc[0]
    elif statistics.format in {"wdi-population-v1", "wdi-series-v1"}:
        keys = ["country_code"]
        level = "national"
    else:
        raise ValueError("Unsupported population source format")
    if spec.id_field not in boundaries or not set(keys).issubset(population):
        raise ValueError("Expected publisher identifier columns are missing")
    ids = list(boundaries[spec.id_field])
    labels = list(population[keys].itertuples(index=False, name=None))
    if not all(isinstance(x, str) and x.strip() for x in ids) or not all(
        isinstance(x, str) and x.strip() for key in labels for x in key
    ):
        raise ValueError("Missing or malformed geographic identifier")
    report = {
        "unmatched_boundaries": list(ids),
        "unmatched_statistics": list(labels),
        "ambiguous_boundaries": [key for key, n in Counter(ids).items() if n > 1],
        "ambiguous_statistics": [key for key, n in Counter(labels).items() if n > 1],
        "matched": 0,
    }
    if report["ambiguous_boundaries"] or report["ambiguous_statistics"]:
        raise GeoJoinError("Duplicate identifiers would make the alignment ambiguous", report)
    pair = (_release(boundary), _release(statistics))
    approved = next(
        (item for item in _REVIEWED if (item.boundary_release, item.statistical_release) == pair),
        None,
    )
    if crosswalk is None:
        crosswalk = approved
    catalog_ids = {r.id for r in _catalog.list_datasets()}
    if crosswalk is None or (
        (boundary.id in catalog_ids or statistics.id in catalog_ids) and crosswalk != approved
    ):
        raise GeoJoinError("No reviewed crosswalk for these catalog releases", report)
    if not isinstance(crosswalk, GeoCrosswalk) or pair != (
        crosswalk.boundary_release,
        crosswalk.statistical_release,
    ):
        raise GeoJoinError("Crosswalk requires the exact release pair and checksums", report)
    if (
        not isinstance(crosswalk.evidence, str)
        or not crosswalk.evidence.strip()
        or level != crosswalk.statistical_level
        or spec.admin_level != crosswalk.boundary_level
        or spec.admin_level != level
        or not crosswalk.reference_period
        or spec.vintage != crosswalk.reference_period
        or statistics.geographic_reference_period != crosswalk.reference_period
    ):
        raise GeoJoinError("Incompatible crosswalk geography, vintage or evidence", report)
    mapping = {}
    targets = set()
    for key, target in crosswalk.links:
        if (
            not isinstance(key, tuple)
            or len(key) != len(keys)
            or not all(isinstance(x, str) and x.strip() for x in (*key, target))
        ):
            raise GeoJoinError("Invalid crosswalk identifier", report)
        if key in mapping:
            report["ambiguous_statistics"].append(key)
        if target in targets:
            report["ambiguous_boundaries"].append(target)
        mapping[key] = target
        targets.add(target)
    if report["ambiguous_boundaries"] or report["ambiguous_statistics"]:
        raise GeoJoinError("Crosswalk must be one-to-one", report)
    positions = {key: index for index, key in enumerate(ids)}
    matched = {mapping[key] for key in labels if mapping.get(key) in positions}
    report.update(
        matched=len(matched),
        unmatched_boundaries=[key for key in ids if key not in matched],
        unmatched_statistics=[key for key in labels if mapping.get(key) not in positions],
    )
    if strict and (report["unmatched_boundaries"] or report["unmatched_statistics"]):
        raise GeoJoinError("Crosswalk leaves unmatched rows; inspect error.report", report)
    # A separate negative key per unmatched observation prevents pandas from matching nulls.
    left = boundaries.assign(_ug_match=range(len(ids)))
    right = population.assign(
        _ug_match=[positions.get(mapping.get(key), -1 - index) for index, key in enumerate(labels)]
    )
    overlaps = set(left.columns).intersection(right.columns) - {"_ug_match"}
    if any(key + "_boundary" in left or key + "_boundary" in right for key in overlaps):
        raise ValueError("Boundary columns conflict with statistical output names")
    joined = left.merge(
        right,
        on="_ug_match",
        how="outer",
        validate="one_to_one",
        indicator="_ug_status",
        suffixes=("_boundary", ""),
        sort=False,
    ).drop(columns="_ug_match")
    joined["join_status"] = (
        joined.pop("_ug_status")
        .map({"both": "matched", "left_only": "boundary_only", "right_only": "statistics_only"})
        .astype("string")
    )
    joined.attrs = {
        "datasets": {boundary.id: boundary, statistics.id: statistics},
        "filters": {
            boundary.id: boundaries.attrs.get("filters", {}),
            statistics.id: population.attrs.get("filters", {}),
        },
        "crosswalk": asdict(crosswalk),
        "join_report": report,
        "transformations": (
            *boundaries.attrs.get("transformations", ()),
            *population.attrs.get("transformations", ()),
            "One-to-one outer join through version-paired geographic crosswalk",
        ),
        "units": {measure: statistics.standardized_unit or statistics.unit},
    }
    return joined


def population_density(joined):
    """Compute persons per square kilometre of geodesic polygon area on matched rows."""
    from .spatial import area_km2

    if (
        "crosswalk" not in joined.attrs
        or "join_report" not in joined.attrs
        or (
            "join_status" not in joined
            or joined.empty
            or joined.join_status.isna().any()
            or not joined.join_status.eq("matched").all()
        )
    ):
        raise ValueError("Population density requires a completely matched join_geo result")
    if {"area_km2", "population_density"}.intersection(joined.columns):
        raise ValueError("Density calculation would overwrite an existing column")
    if "population" not in joined:
        raise ValueError("Density requires a population measure")
    values = joined.population
    if (
        joined.attrs.get("units", {}).get("population") != "persons"
        or not pd.api.types.is_integer_dtype(values)
        or (values.dropna() < 0).any()
    ):
        raise ValueError("Population must be nonnegative integer persons or missing")
    area = area_km2(joined)
    result = joined.assign(area_km2=area, population_density=values / area)
    result.attrs.update(
        units={**joined.attrs["units"], "area_km2": "km²", "population_density": "persons/km²"},
        transformations=(
            *joined.attrs["transformations"],
            "WGS84 ellipsoidal polygon area in km², subtracting interior holes",
            "population_density = population / area_km2",
        ),
        formula="population_density = population / area_km2",
    )
    return result
