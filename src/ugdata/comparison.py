"""Align pinned national WDI indicators on their published annual keys."""

from collections.abc import Mapping, Sequence
from pathlib import Path

import pandas as pd

from .adapters import SourceAdapter
from .metadata import DatasetMetadata
from .registry import DatasetRegistry


def combine(
    dataset_ids: Sequence[str],
    *,
    start_year: int | None = None,
    end_year: int | None = None,
    how: str = "inner",
    versions: Mapping[str, str] | None = None,
    registry: DatasetRegistry | None = None,
    cache_dir: Path | str | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
    offline: bool = False,
) -> pd.DataFrame:
    """Join national indicators by country_code and year, preserving source nulls."""
    from . import _catalog, load

    if isinstance(dataset_ids, str) or not isinstance(dataset_ids, Sequence):
        raise TypeError("dataset_ids must be a sequence of dataset identifiers")
    ids = tuple(dataset_ids)
    if len(ids) < 2 or len(set(ids)) != len(ids):
        raise ValueError("Select at least two distinct indicators")
    if how not in {"inner", "outer"}:
        raise ValueError("how must be 'inner' or 'outer'")
    versions = {} if versions is None else versions
    if set(versions).difference(ids):
        raise ValueError("versions contains an unselected dataset")
    registry = _catalog if registry is None else registry
    records = [registry.info(key, versions.get(key)) for key in ids]
    for record in records:
        if record.format not in {"wdi-series-v1", "wdi-population-v1"} or (
            record.geographic_level != "national"
            or record.temporal_frequency != "annual"
            or not record.temporal_reference
        ):
            raise ValueError(
                f"{record.id} requires national WDI geography and annual time metadata"
            )
    if len({(r.temporal_reference, r.geographic_reference_period) for r in records}) != 1:
        raise ValueError("Incompatible geographic reference periods or annual time definitions")
    keys = ["country_code", "year"]
    if set(keys).intersection(ids):
        raise ValueError("An indicator name conflicts with a join column")
    frames = []
    sources: dict[str, DatasetMetadata] = {}
    for record in records:
        frame = load(
            record.id,
            record.version,
            registry=registry,
            start_year=start_year,
            end_year=end_year,
            cache_dir=cache_dir,
            adapters=adapters,
            offline=offline,
        )
        if frame[keys].isna().any().any() or frame.duplicated(keys).any():
            raise ValueError(f"Missing or duplicate comparison key in {record.id}")
        value = record.schema[-1].name
        column = frame[keys + [value]].rename(columns={value: record.id})
        column.attrs.clear()
        frames.append(column)
        sources[record.id] = record
    result = frames[0]
    for column in frames[1:]:
        result = result.merge(column, on=keys, how=how, validate="one_to_one", sort=True)
    result.attrs.update(
        datasets=sources,
        units={r.id: r.standardized_unit or r.unit for r in records},
        join_keys=tuple(keys),
        how=how,
        start_year=start_year,
        end_year=end_year,
    )
    return result
