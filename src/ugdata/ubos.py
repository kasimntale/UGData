"""Read the official UBOS district projections CSV in its published dimensions."""

import csv
import io
import re
from datetime import date

import pandas as pd

from .errors import DataFormatError

ENDPOINT = "https://www.ubos.org/?ubos_data=population-districts&format=csv"
REPORT = "https://www.ubos.org/wp-content/uploads/publications/Population-Projections-2025_2050.pdf"
TERMS = "https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/"
COLUMNS = (
    "indicator",
    "indicator_label",
    "area",
    "area_type",
    "parent",
    "period",
    "dim",
    "value",
    "unit",
    "source_url",
)


def parse_projections(raw: bytes) -> pd.DataFrame:
    """Validate the complete long table of midyear projections by area and sex."""
    try:
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise DataFormatError("Unexpected UBOS CSV schema")
        records = []
        seen = set()
        for row in reader:
            if set(row) != set(COLUMNS) or not all(row.values()):
                raise DataFormatError("Incomplete UBOS row")
            if (
                row["indicator"] != "population_projection"
                or row["unit"] != "persons"
                or row["area_type"] not in {"district", "city", "subregion"}
                or row["source_url"] != REPORT
                or row["dim"] not in {"Total", "Male", "Female"}
            ):
                raise DataFormatError("Unexpected UBOS measure, geography or source")
            period = date.fromisoformat(row["period"])
            if (period.month, period.day) != (6, 30) or not re.fullmatch(r"[0-9]+", row["value"]):
                raise DataFormatError("Invalid midyear date or projected persons")
            key = (row["area_type"], row["area"], row["parent"], period.year, row["dim"])
            value = int(row["value"])
            if key in seen or value >= 2**63:
                raise DataFormatError("Duplicate observation or out-of-range projection")
            seen.add(key)
            records.append((*key, value))
    except (UnicodeError, csv.Error, ValueError) as exc:
        if isinstance(exc, DataFormatError):
            raise
        raise DataFormatError("Malformed UBOS CSV") from exc
    if not records:
        raise DataFormatError("Empty projections")
    keys = ["area_type", "area", "parent", "year", "sex"]
    frame = pd.DataFrame(records, columns=keys + ["population"])
    groups = frame.pivot(index=keys[:-1], columns="sex", values="population")
    if (
        set(groups) != {"Total", "Male", "Female"}
        or groups.isna().any().any()
        or not (groups.Total == groups.Male + groups.Female).all()
    ):
        raise DataFormatError("Incomplete or inconsistent sex totals")
    return frame.sort_values(keys, ignore_index=True).astype(
        {k: "string" for k in ("area_type", "area", "parent", "sex")}
    )
