"""Explicit discovery and installation of releases reviewed by the installed catalog."""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

from .adapters import SourceAdapter
from .cache import default_cache_dir, materialize
from .errors import OfflineError
from .https import DEFAULT_MAX_BYTES
from .registry import DatasetRegistry


@dataclass(frozen=True)
class UpdateStatus:
    dataset_id: str
    default_version: str
    reviewed_versions: tuple[str, ...]
    cached_versions: tuple[str, ...]
    current_version: str | None
    different_default: bool | None
    retrieved_at: datetime | None
    upstream_updated: date | None


def check_updates(
    dataset_id: str,
    current_version: str | None = None,
    *,
    registry: DatasetRegistry | None = None,
    cache_dir: str | Path | None = None,
) -> UpdateStatus:
    """Compare a version to the installed default and verify cache hits entirely offline."""
    from . import _catalog

    registry = _catalog if registry is None else registry
    record = registry.info(dataset_id)
    if current_version is not None:
        registry.info(dataset_id, current_version)
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    reviewed = registry.versions(dataset_id)
    cached = []
    for version in reviewed:
        member = registry.info(dataset_id, version)
        limit = (
            DEFAULT_MAX_BYTES
            if member.retrieval.adapter in {"wdi", "https", "boundary-https"}
            else None
        )
        try:
            materialize(member.retrieval, {}, root, offline=True, max_bytes=limit)
        except OfflineError:
            continue
        cached.append(version)
    return UpdateStatus(
        record.id,
        record.version,
        reviewed,
        tuple(cached),
        current_version,
        None if current_version is None else current_version != record.version,
        record.snapshot.retrieved_at if record.snapshot else None,
        record.snapshot.upstream_updated if record.snapshot else None,
    )


def update(
    dataset_id: str,
    version: str | None = None,
    *,
    registry: DatasetRegistry | None = None,
    cache_dir: Path | str | None = None,
    offline: bool = False,
    adapters: Mapping[str, SourceAdapter] | None = None,
) -> Path:
    """Install the specified reviewed release or catalog default, retaining all other digests."""
    from . import _catalog, download

    return download(
        dataset_id,
        version,
        registry=_catalog if registry is None else registry,
        cache_dir=cache_dir,
        offline=offline,
        adapters=adapters,
    )
