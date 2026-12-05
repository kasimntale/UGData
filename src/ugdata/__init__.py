"""Discover dataset releases and load verified artifacts."""

from collections.abc import Mapping
from importlib.metadata import version
from pathlib import Path

import pandas as pd

from .adapters import LocalFileAdapter, SourceAdapter
from .cache import default_cache_dir, materialize, snapshot_dir
from .catalog import build_catalog
from .comparison import combine
from .errors import ChecksumError, DataFormatError, OfflineError, SourceError
from .geography import aggregate_projections
from .https import DEFAULT_MAX_BYTES, HTTPSAdapter
from .metadata import DatasetMetadata, Field, Retrieval
from .quality import QualityReport, quality_report, validate
from .registry import DatasetRegistry
from .selection import check_filters, select_rows
from .ubos import parse_projections
from .worldbank import WorldBankAdapter, parse_population

__all__ = [
    "DatasetMetadata",
    "DatasetRegistry",
    "Field",
    "LocalFileAdapter",
    "HTTPSAdapter",
    "QualityReport",
    "Retrieval",
    "SourceAdapter",
    "__version__",
    "aggregate_projections",
    "combine",
    "download",
    "info",
    "list_datasets",
    "load",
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
    publisher_source = record.retrieval.adapter in {"wdi", "https"}
    overridden = adapters is not None and record.retrieval.adapter in adapters
    limit = DEFAULT_MAX_BYTES if publisher_source and not overridden else None
    try:
        try:
            return materialize(record.retrieval, {}, root, offline=True, max_bytes=limit)
        except OfflineError:
            if record.snapshot and retained.is_file():
                local = Retrieval("local", str(retained.resolve()), retained.name)
                return materialize(local, {"local": LocalFileAdapter()}, root, max_bytes=limit)
            if offline:
                raise
        sources: dict[str, SourceAdapter] = {"local": LocalFileAdapter(), **(adapters or {})}
        if publisher_source and not overridden:
            https = HTTPSAdapter(("api.worldbank.org", "www.ubos.org"))
            sources[record.retrieval.adapter] = (
                WorldBankAdapter(https) if record.retrieval.adapter == "wdi" else https
            )
        return materialize(record.retrieval, sources, root, max_bytes=limit)
    except (SourceError, ChecksumError) as exc:
        if not record.snapshot:
            raise
        message = (
            f"{record.id}@{record.version}: {exc}. Restore a verified backup named "
            f"{retained.name} into {retained.parent}, or set UGDATA_SNAPSHOT_DIR. "
            "Select an empty cache_dir if the existing cache entry is corrupt."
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
    if record.format == "ubos-projections-v1":
        frame = parse_projections(path.read_bytes())
        frame.attrs["dataset"] = record
        frame.attrs["indicator"] = record.indicator
    else:
        frame = parse_population(path, record)
    frame.attrs["unit"] = record.unit
    frame.attrs["standardized_unit"] = record.standardized_unit or record.unit
    return select_rows(frame, filters)
