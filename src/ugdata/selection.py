"""Inclusive year and exact publisher-label selection on validated source tables."""

from numbers import Integral

import pandas as pd


def check_filters(filters: dict, *, projections: bool) -> None:
    for key, value in filters.items():
        if key in {"year", "start_year", "end_year"}:
            if isinstance(value, bool) or not isinstance(value, Integral) or not 1 <= value <= 9999:
                raise ValueError(f"{key} must be an integer year between 1 and 9999")
        elif not projections:
            raise ValueError(f"{key} is supported only for UBOS projections")
        elif not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key} must be a nonempty publisher label")
    if "year" in filters and {"start_year", "end_year"} & filters.keys():
        raise ValueError("Use year or a start_year/end_year range")
    if filters.get("start_year", 1) > filters.get("end_year", 9999):
        raise ValueError("start_year exceeds end_year")


def select_rows(frame: pd.DataFrame, filters: dict) -> pd.DataFrame:
    if not filters:
        return frame
    selected = frame
    for key in ("area_type", "parent", "area", "sex"):
        if key not in filters:
            continue
        labels = selected[key].drop_duplicates()
        matches = labels[labels.str.casefold() == filters[key].strip().casefold()]
        if len(matches) != 1:
            reason = "Unknown" if matches.empty else "Ambiguous"
            raise ValueError(f"{reason} {key} {filters[key]!r} within the selected geography")
        selected = selected.loc[selected[key] == matches.iloc[0]]
    if "area" in filters and len(selected[["area_type", "parent", "area"]].drop_duplicates()) != 1:
        raise ValueError("Ambiguous area name. Specify area_type and parent.")
    start = filters.get("year", filters.get("start_year", 1))
    end = filters.get("year", filters.get("end_year", 9999))
    result = selected.loc[selected.year.between(start, end)].reset_index(drop=True)
    result.attrs.update(frame.attrs, filters=filters.copy())
    return result
