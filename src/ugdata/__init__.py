"""Discover dataset releases and load verified artifacts."""

from collections.abc import Mapping
from importlib.metadata import version
from pathlib import Path

from .adapters import LocalFileAdapter, SourceAdapter
from .cache import default_cache_dir, materialize
from .metadata import DatasetMetadata, Field, Retrieval
from .registry import DatasetRegistry

__all__ = [
    "DatasetMetadata",
    "DatasetRegistry",
    "Field",
    "LocalFileAdapter",
    "Retrieval",
    "SourceAdapter",
    "__version__",
    "info",
    "list_datasets",
    "load",
    "search",
]
__version__ = version("ugdata")
_catalog = DatasetRegistry()


def list_datasets(*, registry: DatasetRegistry = _catalog) -> tuple[DatasetMetadata, ...]:
    """List registered releases in identifier order."""
    return registry.list_datasets()


def search(query: str, *, registry: DatasetRegistry = _catalog) -> tuple[DatasetMetadata, ...]:
    """Search release metadata. A blank query returns the full catalog."""
    return registry.search(query)


def info(dataset_id: str, *, registry: DatasetRegistry = _catalog) -> DatasetMetadata:
    """Look up one release by identifier."""
    return registry.info(dataset_id)


def load(
    dataset_id: str,
    *,
    registry: DatasetRegistry = _catalog,
    cache_dir: Path | str | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
) -> Path:
    """Return a path to verified raw bytes. Named adapters may extend or override local."""
    record = registry.info(dataset_id)
    sources: dict[str, SourceAdapter] = {"local": LocalFileAdapter()}
    if adapters is not None:
        sources.update(adapters)
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    return materialize(record.retrieval, sources, root)
