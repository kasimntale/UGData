"""Read unambiguous JSON from source data and portable manifests."""

import json
import math

from .errors import DataFormatError


def _unique_fields(pairs: list[tuple[str, object]]) -> dict:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise DataFormatError("Duplicate JSON field")
    return fields


def _invalid_constant(value: str) -> None:
    raise DataFormatError(f"Invalid JSON constant {value}")


def _finite_float(token: str) -> float:
    value = float(token)
    if not math.isfinite(value):
        raise DataFormatError("JSON number exceeds floating-point range")
    if value == 0 and any(d in "123456789" for d in token.lower().partition("e")[0]):
        raise DataFormatError("Nonzero JSON number underflows floating-point range")
    return value


def read_json(data: bytes) -> object:
    try:
        return json.loads(
            data,
            object_pairs_hook=_unique_fields,
            parse_constant=_invalid_constant,
            parse_float=_finite_float,
        )
    except DataFormatError:
        raise
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise DataFormatError("Invalid JSON input") from exc
