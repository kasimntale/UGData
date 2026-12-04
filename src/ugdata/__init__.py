"""Discover dataset releases and load verified artifacts."""

from collections.abc import Mapping
from importlib.metadata import version
from pathlib import Path

import pandas as pd

from .adapters import LocalFileAdapter, SourceAdapter
from .cache import default_cache_dir, materialize, snapshot_dir
from .catalog import build_catalog
from .errors import ChecksumError, DataFormatError, SourceError
from .https import HTTPSAdapter
from .metadata import DatasetMetadata, Field, Retrieval
from .registry import DatasetRegistry
from .ubos import parse_projections
from .worldbank import WorldBankAdapter, parse_population

__all__ = [
    "DatasetMetadata",
    "DatasetRegistry",
    "Field",
    "LocalFileAdapter",
    "HTTPSAdapter",
    "Retrieval",
    "SourceAdapter",
    "__version__",
    "download",
    "info",
    "list_datasets",
    "load",
    "search",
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
    https = HTTPSAdapter(("api.worldbank.org", "www.ubos.org"))
    sources: dict[str, SourceAdapter] = {
        "local": LocalFileAdapter(),
        "https": https,
        "wdi": WorldBankAdapter(https),
    }
    if adapters is not None:
        sources.update(adapters)
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    retained = snapshot_dir() / record.retrieval.sha256
    if record.snapshot and not (root / retained.name).exists() and retained.is_file():
        local = Retrieval("local", str(retained.resolve()), retained.name)
        return materialize(local, {"local": LocalFileAdapter()}, root)
    try:
        return materialize(record.retrieval, sources, root, offline=offline)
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
) -> pd.DataFrame:
    """Return a validated tabular snapshot sorted by year."""
    record = registry.info(dataset_id, version)
    if record.format not in {"wdi-population-v1", "wdi-series-v1", "ubos-projections-v1"}:
        raise DataFormatError("Unsupported table format. Use download() for the raw artifact.")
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
        return frame
    return parse_population(path, record)
