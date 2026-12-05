"""Summarise a single reviewed UBOS projection release."""

from collections.abc import Mapping
from pathlib import Path

import pandas as pd

from .adapters import SourceAdapter
from .errors import DataFormatError
from .registry import DatasetRegistry
from .selection import check_filters, select_rows


def aggregate_projections(
    *,
    area_type: str,
    sex: str,
    version: str | None = None,
    start_year: int | None = None,
    end_year: int | None = None,
    cache_dir: Path | str | None = None,
    offline: bool = False,
    registry: DatasetRegistry | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
) -> pd.DataFrame:
    """Sum projected persons within one published level and sex, separately for each year."""
    from . import _catalog, load

    registry = _catalog if registry is None else registry
    record = registry.info("population.projections", version)
    if record.format != "ubos-projections-v1":
        raise ValueError("Aggregation requires a UBOS projections release")
    if not isinstance(area_type, str) or area_type.strip().lower() not in {
        "district",
        "city",
        "subregion",
    }:
        raise ValueError("Select one area_type: district, city or subregion")
    if not isinstance(sex, str) or sex.strip().title() not in {"Total", "Male", "Female"}:
        raise ValueError("Select one sex: Total, Male or Female")
    area_type, sex = area_type.strip().lower(), sex.strip().title()
    years = {k: v for k, v in (("start_year", start_year), ("end_year", end_year)) if v is not None}
    check_filters(years, projections=True)
    frame = load(
        record.id,
        record.version,
        area_type=area_type,
        sex=sex,
        cache_dir=cache_dir,
        offline=offline,
        registry=registry,
        adapters=adapters,
    )
    identities = ["area_type", "area", "parent"]
    area_count = len(frame[identities].drop_duplicates())
    annual = frame.groupby("year", sort=True)
    first, last = record.source_years or (int(frame.year.min()), int(frame.year.max()))
    if (
        frame.duplicated([*identities, "year"]).any()
        or not annual.size().eq(area_count).all()
        or set(annual.groups) != set(range(first, last + 1))
    ):
        raise DataFormatError(
            "A consistent set of geographic areas is required in each source year"
        )
    # Use Python integer arithmetic so the sum cannot wrap at the pandas int64 limit.
    result = annual.population.agg(lambda values: sum(int(value) for value in values)).reset_index()
    result.insert(1, "area_type", area_type)
    result.insert(2, "sex", sex)
    result = select_rows(result, years)
    result.attrs.update(
        dataset=record,
        unit="persons",
        area_count=area_count,
        filters=dict(area_type=area_type, sex=sex, **years),
        formula="Sum of population over distinct (area_type, area, parent) within year and sex",
    )
    return result
