"""Read unambiguous JSON from source data and portable manifests."""

import json

from .errors import DataFormatError


def _unique_fields(pairs: list[tuple[str, object]]) -> dict:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise DataFormatError("Duplicate JSON field")
    return fields


def _invalid_constant(value: str) -> None:
    raise DataFormatError(f"Invalid JSON constant {value}")


def read_json(data: bytes) -> object:
    try:
        return json.loads(data, object_pairs_hook=_unique_fields, parse_constant=_invalid_constant)
    except DataFormatError:
        raise
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise DataFormatError("Invalid JSON input") from exc
