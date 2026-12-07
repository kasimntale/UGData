"""Discover dataset releases and load verified artifacts."""

from collections.abc import Mapping
from importlib.metadata import version
from pathlib import Path

import pandas as pd

from .adapters import LocalFileAdapter, SourceAdapter
from .cache import (
    cache_report,
    default_cache_dir,
    has_object,
    materialize,
    read_release_bytes,
    recover_cache,
    remove_cached,
    snapshot_dir,
)
from .catalog import build_catalog
from .comparison import combine
from .errors import ChecksumError, DataFormatError, OfflineError, SourceError
from .exports import PartialExportError, export
from .geography import aggregate_projections
from .https import DEFAULT_MAX_BYTES, HTTPSAdapter
from .metadata import DatasetMetadata, Field, Retrieval, SpatialMetadata
from .quality import QualityReport, quality_report, validate
from .registry import DatasetRegistry
from .releases import install_asset, public_asset
from .selection import check_filters, select_rows
from .spatial import (
    SpatialReport,
    area_km2,
    distance_km,
    locate_point,
    representative_points,
    transform_crs,
    validate_geo_frame,
)
from .spatial_join import GeoCrosswalk, GeoJoinError, join_geo, population_density
from .ubos import parse_projections
from .updates import UpdateStatus, check_updates, update
from .worldbank import WorldBankAdapter, parse_population_bytes

__all__ = [
    "DatasetMetadata",
    "DatasetRegistry",
    "Field",
    "LocalFileAdapter",
    "HTTPSAdapter",
    "QualityReport",
    "PartialExportError",
    "Retrieval",
    "SourceAdapter",
    "UpdateStatus",
    "cache_report",
    "check_updates",
    "recover_cache",
    "remove_cached",
    "update",
    "SpatialMetadata",
    "SpatialReport",
    "__version__",
    "aggregate_projections",
    "area_km2",
    "distance_km",
    "export",
    "GeoCrosswalk",
    "GeoJoinError",
    "join_geo",
    "locate_point",
    "population_density",
    "representative_points",
    "transform_crs",
    "validate_geo_frame",
    "combine",
    "download",
    "info",
    "list_datasets",
    "load",
    "load_geo",
    "quality_report",
    "search",
    "validate",
    "versions",
]
__version__ = version("ugdata")
_catalog = build_catalog()


def list_datasets(
    *,
    category: str | None = None,
    publisher: str | None = None,
    registry: DatasetRegistry = _catalog,
) -> tuple[DatasetMetadata, ...]:
    """List registered releases in identifier order."""
    return registry.list_datasets(category=category, publisher=publisher)


def search(query: str, *, registry: DatasetRegistry = _catalog) -> tuple[DatasetMetadata, ...]:
    """Search release metadata. A blank query returns the full catalog."""
    return registry.search(query)


def info(
    dataset_id: str, version: str | None = None, *, registry: DatasetRegistry = _catalog
) -> DatasetMetadata:
    """Look up one release by identifier."""
    return registry.info(dataset_id, version)


def versions(dataset_id: str, *, registry: DatasetRegistry = _catalog) -> tuple[str, ...]:
    """List reviewed versions."""
    return registry.versions(dataset_id)


def download(
    dataset_id: str,
    version: str | None = None,
    *,
    registry: DatasetRegistry = _catalog,
    cache_dir: Path | str | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
    offline: bool = False,
) -> Path:
    """Return a path to verified raw bytes. Named adapters may extend or override local."""
    record = registry.info(dataset_id, version)
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    retained = snapshot_dir() / record.retrieval.sha256
    publisher_source = record.retrieval.adapter in {"wdi", "https", "boundary-https"}
    overridden = adapters is not None and record.retrieval.adapter in adapters
    limit = DEFAULT_MAX_BYTES if publisher_source else None
    try:
        try:
            return materialize(record.retrieval, {}, root, offline=True, max_bytes=limit)
        except OfflineError:
            if record.snapshot and has_object(retained):
                local = Retrieval("local", str(retained.absolute()), retained.name)
                return materialize(local, {"local": LocalFileAdapter()}, root, max_bytes=limit)
            if offline:
                raise
        asset = public_asset(record)
        if asset is not None and not overridden:
            return install_asset(asset, record, registry, root)
        sources: dict[str, SourceAdapter] = {"local": LocalFileAdapter(), **(adapters or {})}
        if publisher_source and not overridden:
            hosts = (
                ("www.geoboundaries.org",)
                if record.retrieval.adapter == "boundary-https"
                else (
                    ("api.worldbank.org",)
                    if record.retrieval.adapter == "wdi"
                    else ("www.ubos.org",)
                )
            )
            https = HTTPSAdapter(hosts)
            sources[record.retrieval.adapter] = (
                WorldBankAdapter(https) if record.retrieval.adapter == "wdi" else https
            )
        return materialize(record.retrieval, sources, root, max_bytes=limit)
    except (SourceError, ChecksumError) as exc:
        if not record.snapshot:
            raise
        message = (
            f"{record.id}@{record.version}: {exc}. For offline recovery, restore a compatible "
            f"snapshot archive or place its verified object {retained.name} in {retained.parent} "
            "(UGDATA_SNAPSHOT_DIR). Use recover_cache() for a damaged working copy."
        )
        raise type(exc)(message) from exc


def load(
    dataset_id: str,
    version: str | None = None,
    *,
    registry: DatasetRegistry = _catalog,
    cache_dir: Path | str | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
    offline: bool = False,
    year: int | None = None,
    start_year: int | None = None,
    end_year: int | None = None,
    area_type: str | None = None,
    area: str | None = None,
    parent: str | None = None,
    sex: str | None = None,
) -> pd.DataFrame:
    """Load a pinned release, optionally selecting inclusive years and UBOS labels."""
    record = registry.info(dataset_id, version)
    if record.spatial is not None:
        raise DataFormatError("Use load_geo() for spatial datasets, or download() for raw bytes")
    if record.format not in {"wdi-population-v1", "wdi-series-v1", "ubos-projections-v1"}:
        raise DataFormatError("Unsupported table format. Use download() for the raw artifact.")
    filters = dict(
        year=year,
        start_year=start_year,
        end_year=end_year,
        area_type=area_type,
        area=area,
        parent=parent,
        sex=sex,
    )
    filters = {key: value for key, value in filters.items() if value is not None}
    check_filters(filters, projections=record.format == "ubos-projections-v1")
    path = download(
        dataset_id,
        record.version,
        registry=registry,
        cache_dir=cache_dir,
        adapters=adapters,
        offline=offline,
    )
    raw = read_release_bytes(path, record.retrieval)
    if record.format == "ubos-projections-v1":
        frame = parse_projections(raw)
        frame.attrs["dataset"] = record
        frame.attrs["indicator"] = record.indicator
    else:
        frame = parse_population_bytes(raw, record)
    frame.attrs["unit"] = record.unit
    frame.attrs["standardized_unit"] = record.standardized_unit or record.unit
    return select_rows(frame, filters)


def load_geo(
    dataset_id: str,
    version: str | None = None,
    *,
    feature_id: str | None = None,
    area: str | None = None,
    admin_level: str | None = None,
    registry: DatasetRegistry = _catalog,
    cache_dir: Path | str | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
    offline: bool = False,
):
    """Load pinned polygons and select an exact provider identifier or unambiguous name."""
    from .spatial import parse_geo

    record = registry.info(dataset_id, version)
    spatial = record.spatial
    if spatial is None:
        raise ValueError(f"{record.id} is tabular. Use load().")
    filters = {
        k: v
        for k, v in dict(feature_id=feature_id, area=area, admin_level=admin_level).items()
        if v is not None
    }
    if any(not isinstance(v, str) or not v.strip() for v in filters.values()):
        raise ValueError("Spatial filters require non-empty strings")
    if admin_level is not None and admin_level != spatial.admin_level:
        raise ValueError(f"Release level is {spatial.admin_level!r}")
    try:
        import geopandas  # noqa: F401
    except ImportError as exc:
        raise ImportError(
            'Install the spatial dependencies with pip install "ugdata[geo]"'
        ) from exc
    path = download(
        dataset_id,
        record.version,
        registry=registry,
        cache_dir=cache_dir,
        adapters=adapters,
        offline=offline,
    )
    frame = parse_geo(read_release_bytes(path, record.retrieval), record)
    if feature_id is not None:
        frame = frame.loc[frame[spatial.id_field].eq(feature_id)]
        if frame.empty:
            raise ValueError(f"Unknown provider identifier {feature_id!r}")
    if area is not None:
        frame = frame.loc[frame[spatial.name_field].str.casefold().eq(area.strip().casefold())]
        if len(frame) != 1:
            raise ValueError(f"Unknown or ambiguous area {area!r}. Select by feature_id.")
    frame = frame.reset_index(drop=True)
    frame.attrs.update(dataset=record, filters=filters)
    return frame
