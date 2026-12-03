"""Discover dataset releases and load verified artifacts."""

from collections.abc import Mapping
from importlib.metadata import version
from pathlib import Path

import pandas as pd

from .adapters import LocalFileAdapter, SourceAdapter
from .cache import default_cache_dir, materialize
from .catalog import POPULATION
from .errors import DataFormatError
from .https import HTTPSAdapter
from .metadata import DatasetMetadata, Field, Retrieval
from .registry import DatasetRegistry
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
]
__version__ = version("ugdata")
_catalog = DatasetRegistry([POPULATION])


def list_datasets(*, registry: DatasetRegistry = _catalog) -> tuple[DatasetMetadata, ...]:
    """List registered releases in identifier order."""
    return registry.list_datasets()


def search(query: str, *, registry: DatasetRegistry = _catalog) -> tuple[DatasetMetadata, ...]:
    """Search release metadata. A blank query returns the full catalog."""
    return registry.search(query)


def info(dataset_id: str, *, registry: DatasetRegistry = _catalog) -> DatasetMetadata:
    """Look up one release by identifier."""
    return registry.info(dataset_id)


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
    https = HTTPSAdapter(("api.worldbank.org",))
    sources: dict[str, SourceAdapter] = {
        "local": LocalFileAdapter(),
        "https": https,
        "wdi": WorldBankAdapter(https),
    }
    if adapters is not None:
        sources.update(adapters)
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    return materialize(record.retrieval, sources, root, offline=offline)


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
    if record.format != "wdi-population-v1":
        raise DataFormatError("Unsupported table format. Use download() for the raw artifact.")
    path = download(
        dataset_id,
        record.version,
        registry=registry,
        cache_dir=cache_dir,
        adapters=adapters,
        offline=offline,
    )
    return parse_population(path, record)
