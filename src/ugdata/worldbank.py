"""World Bank Indicators API pagination and population schema version 1."""

import io
import math
import re
from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager
from pathlib import Path
from typing import BinaryIO

import pandas as pd

from .errors import DataFormatError, SourceError
from .https import HTTPSAdapter
from .json_input import read_json
from .metadata import DatasetMetadata, Retrieval


def _page(value: object, number: int) -> tuple[dict, list]:
    if not isinstance(value, list) or len(value) != 2:
        raise DataFormatError("Expected a World Bank metadata/observations pair")
    meta, rows = value
    if not isinstance(meta, dict) or not isinstance(rows, list):
        raise DataFormatError("Malformed World Bank page")
    for key in ("page", "pages", "total", "per_page"):
        if type(meta.get(key)) is not int or meta[key] < 1:
            raise DataFormatError(f"Invalid pagination field {key}")
    total, size = meta["total"], meta["per_page"]
    if (
        meta["page"] != number
        or meta["pages"] != (total + size - 1) // size
        or number > meta["pages"]
        or len(rows) != min(size, total - (number - 1) * size)
    ):
        raise DataFormatError("Inconsistent pagination or observation count")
    return meta, rows


def _decode(raw: bytes) -> object:
    return read_json(raw)


def _consistent(meta: dict, first: dict) -> None:
    if any(
        meta.get(k) != first.get(k)
        for k in ("pages", "per_page", "total", "lastupdated", "sourceid")
    ):
        raise DataFormatError("Source metadata changed between pages")


class WorldBankAdapter:
    """Preserve a single response verbatim or frame multiple unmodified JSON pages."""

    def __init__(self, transport: HTTPSAdapter) -> None:
        self.transport = transport

    def open(self, retrieval: Retrieval) -> AbstractContextManager[BinaryIO]:
        return self.fetch(retrieval.locator)

    @contextmanager
    def fetch(self, url: str) -> Iterator[BinaryIO]:
        """Collect live pages without assigning an expected digest."""
        with self.transport.fetch(url) as response:
            raw = response.read()
        first, _ = _page(_decode(raw), 1)
        if first["pages"] > 100:
            raise SourceError("World Bank page limit exceeded")
        pages = [raw]
        size = len(raw)
        for number in range(2, first["pages"] + 1):
            separator = "&" if "?" in url else "?"
            with self.transport.fetch(f"{url}{separator}page={number}") as response:
                raw = response.read()
            size += len(raw) + 3
            if size > self.transport.max_bytes:
                raise SourceError("World Bank snapshot exceeds size limit")
            meta, _ = _page(_decode(raw), number)
            _consistent(meta, first)
            pages.append(raw)
        artifact = pages[0] if len(pages) == 1 else b"[" + b",".join(pages) + b"]"
        with io.BytesIO(artifact) as stream:
            yield stream


def parse_population(path: Path, record: DatasetMetadata) -> pd.DataFrame:
    """Validate and normalize all source rows, preserving integers and explicit nulls."""
    return parse_population_bytes(path.read_bytes(), record)


def parse_population_bytes(raw: bytes, record: DatasetMetadata) -> pd.DataFrame:
    """Attach a release after checking the same bytes used by the raw-schema audit."""
    frame = parse_series(raw, record.indicator or "SP.POP.TOTL", record.value_rule)
    if (
        record.snapshot
        and record.snapshot.upstream_updated
        and frame.attrs["source_metadata"].get("lastupdated")
        != str(record.snapshot.upstream_updated)
    ):
        raise DataFormatError("Upstream update date differs from the manifest")
    frame.attrs["dataset"] = record
    return frame


def parse_series(raw: bytes, indicator: str, rule: str) -> pd.DataFrame:
    """Validate a complete Uganda WDI series using its reviewed numeric domain."""
    value = _decode(raw)
    if not isinstance(value, list) or not value:
        raise DataFormatError("Expected at least one response page")
    pages = [value] if isinstance(value[0], dict) else value
    first, _ = _page(pages[0], 1)
    if len(pages) != first["pages"] or first.get("sourceid") != "2":
        raise DataFormatError("Incomplete snapshot or unexpected WDI source")
    if rule not in {"count", "share", "positive", "signed"}:
        raise DataFormatError("Unknown numeric domain")
    observations = []
    years = set()
    for number, page in enumerate(pages, 1):
        meta, rows = _page(page, number)
        _consistent(meta, first)
        for row in rows:
            try:
                code, name = row["countryiso3code"], row["country"]["value"]
                if (
                    code != "UGA"
                    or row["country"]["id"] != "UG"
                    or name != "Uganda"
                    or row["indicator"]["id"] != indicator
                ):
                    raise DataFormatError("Unexpected country or indicator")
                if not isinstance(row["date"], str) or not re.fullmatch(
                    r"[1-9][0-9]{3}", row["date"]
                ):
                    raise DataFormatError("Invalid annual date")
                year, population = int(row["date"]), row["value"]
                if rule != "count" and population is not None:
                    if type(population) not in (int, float) or not math.isfinite(population):
                        raise DataFormatError("Expected a finite numeric observation")
                    if type(population) is int and int(float(population)) != population:
                        raise DataFormatError(
                            "Source integer is not exactly representable as Float64"
                        )
                    if rule in {"share", "positive"} and population < 0:
                        raise DataFormatError("Unexpected negative observation")
                    if rule == "share" and population > 100:
                        raise DataFormatError("Share exceeds 100 percent")
                if (
                    rule == "count"
                    and population is not None
                    and (type(population) is not int or not 0 <= population < 2**63)
                ):
                    raise DataFormatError("Population must be a non-negative Int64 or null")
            except OverflowError as exc:
                raise DataFormatError("Observation exceeds floating-point range") from exc
            except (KeyError, TypeError) as exc:
                raise DataFormatError("Incomplete population observation") from exc
            if year in years:
                raise DataFormatError(f"Duplicate observation for {year}")
            years.add(year)
            observations.append((code, name, year, population))
    # Object dtype keeps large integers exact even when another observation is missing.
    column = "population" if rule == "count" else "value"
    frame = pd.DataFrame(
        observations, columns=["country_code", "country_name", "year", column], dtype=object
    ).astype(
        {
            "country_code": "string",
            "country_name": "string",
            "year": "int64",
            column: "Int64" if rule == "count" else "Float64",
        }
    )
    frame = frame.sort_values("year", ignore_index=True)
    frame.attrs.update(source_metadata=first, indicator=indicator)
    return frame
