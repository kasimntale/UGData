"""Validate staged observations, retain verified bytes and compare with the reviewed catalog."""

import hashlib
import json
from datetime import date, datetime
from pathlib import Path

import pandas as pd

from ugdata.adapters import LocalFileAdapter
from ugdata.cache import materialize, snapshot_dir
from ugdata.errors import DataFormatError
from ugdata.metadata import Retrieval
from ugdata.worldbank import parse_series


def raw_rows(data: bytes) -> list[dict]:
    envelope = json.loads(data)
    pages = [envelope] if isinstance(envelope[0], dict) else envelope
    return [row for _, rows in pages for row in rows]


def observation_diff(old: dict, new: dict) -> dict:
    return {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "revised": {
            year: [old[year], new[year]]
            for year in sorted(old.keys() & new.keys())
            if old[year] != new[year]
        },
    }


def inspect_capture(capture: dict, raw: bytes) -> dict:
    """Check identity, units, rights metadata and every normalized observation."""
    fields = capture["fields"]
    code = capture["code"]
    frame = parse_series(raw, code, capture["rule"])
    rows = raw_rows(raw)
    original = {int(row["date"]): row["value"] for row in rows}
    normalized = {
        int(year): None if pd.isna(v) else v
        for year, v in zip(frame.year, frame.iloc[:, -1], strict=True)
    }
    if normalized != original:
        raise DataFormatError("Parsed observations differ from original values")
    usable = [y for y, v in original.items() if v is not None]
    if not usable:
        raise DataFormatError("No usable Uganda observations")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != capture["body"]:
        raise DataFormatError("Staged bytes changed since acquisition")
    required = (
        "IndicatorName",
        "Longdefinition",
        "Source",
        "Unitofmeasure",
        "License_Type",
        "License_URL",
    )
    if not all(isinstance(fields.get(k), str) and fields[k].strip() for k in required):
        raise DataFormatError("Incomplete source, rights or measurement metadata")
    if fields["Periodicity"] != "Annual" or fields["Dataset"] != "WB_WDI":
        raise DataFormatError("Unexpected source or periodicity")
    updated = str(date.fromisoformat(frame.attrs["source_metadata"]["lastupdated"]))
    retrieved = datetime.fromisoformat(capture["retrieved_at"])
    if retrieved.utcoffset() is None:
        raise DataFormatError("Retrieval time missing timezone")
    labels = {row["indicator"]["value"] for row in rows}
    if len(labels) != 1 or not all(isinstance(label, str) and label.strip() for label in labels):
        raise DataFormatError("Inconsistent source series labels")
    (response_label,) = labels
    fields_seen = set(rows[0])
    if any(set(row) != fields_seen for row in rows):
        raise DataFormatError("Inconsistent source row schemas")
    row_unit = rows[0].get("unit")
    if any(row.get("unit") != row_unit for row in rows):
        raise DataFormatError("Inconsistent source row units")
    method = fields.get("Statisticalconceptandmethodology", fields["Longdefinition"])
    return dict(
        id=capture["id"],
        code=code,
        rule=capture["rule"],
        title=fields["IndicatorName"],
        response_label=response_label,
        description=fields["Longdefinition"],
        providers=fields["Source"],
        unit=fields["Unitofmeasure"],
        license=fields["License_Type"],
        license_url=fields["License_URL"],
        notes=fields.get("Othernotes", ""),
        limitations=fields.get("Limitationsandexceptions", ""),
        evidence=capture["evidence"],
        endpoint=capture["endpoint"],
        tags=fields.get("Topic", "").split(": "),
        retrieved_at=capture["retrieved_at"],
        updated=updated,
        version=f"{retrieved.date()}.{digest[:8]}",
        sha256=digest,
        coverage=[min(usable), max(usable)],
        returned=[min(original), max(original)],
        rows=len(rows),
        usable=len(usable),
        missing=len(rows) - len(usable),
        bytes=len(raw),
        source_fields=sorted(fields_seen),
        source_row_unit=row_unit,
        methodology=" ".join(method.split()),
        schema_version="1",
        methodology_sha256=hashlib.sha256(method.encode()).hexdigest(),
    )


def compare(candidate: dict, prior: dict | None, old_raw: bytes | None, new_raw: bytes) -> dict:
    if prior is None:
        return {"status": "new candidate"}

    def values(raw):
        if candidate["id"] == "population.projections":
            from ugdata.ubos import parse_projections

            return {
                json.dumps(key[:-1]): key[-1]
                for key in parse_projections(raw).itertuples(index=False, name=None)
            }
        return {r["date"]: r["value"] for r in raw_rows(raw)}

    result = {
        "status": "compared",
        "previous_sha256": prior["sha256"],
        "new_sha256": candidate["sha256"],
        "previous_update": prior["updated"],
        "new_update": candidate["updated"],
        "schema_changes": {
            k: [prior.get(k), candidate.get(k)]
            for k in (
                "rule",
                "unit",
                "source_fields",
                "source_row_unit",
                "schema_version",
                "title",
                "response_label",
                "methodology_sha256",
            )
            if prior.get(k) != candidate.get(k)
        },
        "potential_rights_changes": {
            k: [prior.get(k), candidate.get(k)]
            for k in ("license", "license_url", "providers", "notes", "rights_hash")
            if prior.get(k) != candidate.get(k)
        },
    }
    if old_raw is None and prior["sha256"] == candidate["sha256"]:
        old_raw = new_raw
    if old_raw is None:
        result["observations"] = "Prior artifact unavailable; restore it to compare years"
    elif hashlib.sha256(old_raw).hexdigest() != prior["sha256"]:
        raise DataFormatError("Prior archive object failed verification")
    else:
        result["observations"] = observation_diff(values(old_raw), values(new_raw))
    return result


def validate(folder: Path, reviewed: dict) -> tuple[dict, dict]:
    capture = json.loads((folder / "capture.json").read_bytes())
    digest = capture["body"]
    retrieval = Retrieval("local", str((folder / digest).resolve()), digest)
    staged = Path(retrieval.locator)
    raw = staged.read_bytes()
    candidate = inspect_capture(capture, raw)
    # Recovery can replenish reviewed bytes. Candidate-only bytes stay in staging.
    prior = reviewed.get(candidate["id"])
    if prior:
        old = snapshot_dir() / prior["sha256"]
        old_raw = old.read_bytes() if old.is_file() else None
    else:
        old_raw = None
    changes = compare(candidate, prior, old_raw, raw)
    if candidate["license"] != "CC BY-4.0" or changes.get("potential_rights_changes"):
        changes["rights_review_required"] = True
    elif prior and prior["sha256"] == candidate["sha256"]:
        materialize(retrieval, {"local": LocalFileAdapter()}, snapshot_dir())
    return candidate, changes
