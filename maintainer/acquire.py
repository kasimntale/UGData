"""Acquire public aggregate data and write candidate-only review reports."""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

from ugdata.adapters import LocalFileAdapter
from ugdata.cache import materialize, snapshot_dir
from ugdata.https import HTTPSAdapter
from ugdata.json_input import read_json
from ugdata.metadata import Retrieval
from ugdata.worldbank import WorldBankAdapter

from .review import compare, validate
from .ubos import projections_capture

ROOT = Path(__file__).resolve().parent
WORK = Path(".work/acquisition")
API = "https://api.worldbank.org/v2"
PROJECTIONS = "population.projections"


def atomic(path: Path, contents: bytes) -> None:
    """Replace a staging file only after a complete write."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write(contents)
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def capture(dataset_id: str, code: str, rule: str, resume: bool) -> None:
    """Discover the source-specific metadata and stage all pages of the Uganda series."""
    target = WORK / dataset_id
    if resume and (target / "capture.json").exists():
        previous = read_json((target / "capture.json").read_bytes())
        if (previous.get("id"), previous.get("code"), previous.get("rule")) == (
            dataset_id,
            code,
            rule,
        ):
            return
    transport = HTTPSAdapter(("api.worldbank.org",))
    evidence = f"{API}/sources/2/series/{code}/metadata?format=json"
    with transport.fetch(evidence) as f:
        response = read_json(f.read())
    (source,) = response["source"]
    (concept,) = source["concept"]
    (series,) = concept["variable"]
    if (source["id"], concept["id"], series["id"]) != ("2", "Series", code):
        raise ValueError("Unexpected series metadata")
    fields = {x["id"]: x["value"] for x in series["metatype"]}
    if len(fields) != len(series["metatype"]):
        raise ValueError("Ambiguous duplicate series metadata identifiers")
    endpoint = f"{API}/country/UGA/indicator/{code}?format=json&per_page=100"
    with WorldBankAdapter(transport).fetch(endpoint) as stream:
        raw = stream.read()
    fingerprint = hashlib.sha256(raw).hexdigest()
    atomic(target / fingerprint, raw)
    captured = dict(
        id=dataset_id,
        code=code,
        rule=rule,
        endpoint=endpoint,
        evidence=evidence,
        fields=fields,
        body=fingerprint,
        retrieved_at=datetime.now(timezone.utc).isoformat(),
    )
    atomic(target / "capture.json", json.dumps(captured).encode())


def check_projections(target: Path, prior: dict | None) -> tuple[dict, dict]:
    candidate, raw = projections_capture()
    digest = candidate["sha256"]
    old = snapshot_dir() / prior["sha256"] if prior else None
    changes = compare(candidate, prior, old.read_bytes() if old and old.exists() else None, raw)
    staged = target / digest
    atomic(staged, raw)
    if prior and prior["sha256"] == digest and not changes.get("potential_rights_changes"):
        materialize(
            Retrieval("local", str(staged.resolve()), digest),
            {"local": LocalFileAdapter()},
            snapshot_dir(),
        )
    return candidate, changes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume", action="store_true", help="reuse completed WDI captures")
    parser.add_argument("--id", help="limit to one dataset")
    parser.add_argument(
        "--check", action="store_true", help="refresh and compare registered series"
    )
    args = parser.parse_args()
    if args.check and args.resume:
        parser.error("--check requires fresh retrieval")
    catalog = ROOT.parent / "src" / "ugdata" / "reviewed.json"
    reviewed = {r["id"]: r for r in json.loads(catalog.read_bytes())}
    if args.check:
        specs = {key: (r["code"], r["rule"]) for key, r in reviewed.items()}
    else:
        specs = {}
        for line in (ROOT / "candidates.tsv").read_text().splitlines():
            dataset_id, code, rule = line.split("\t")
            specs[dataset_id] = code, rule
        specs[PROJECTIONS] = ("population_projection", "count")
    if args.id:
        if args.id not in specs:
            parser.error("No matching dataset")
        specs = {args.id: specs[args.id]}
    failures = {}
    for dataset_id, (code, rule) in specs.items():
        target = WORK / dataset_id
        prior = reviewed.get(dataset_id)
        try:
            if dataset_id == PROJECTIONS:
                candidate, changes = check_projections(target, prior)
            else:
                capture(dataset_id, code, rule, args.resume)
                candidate, changes = validate(target, reviewed)
            if prior and candidate["sha256"] == prior["sha256"]:
                candidate["version"] = prior["version"]
            atomic(target / "candidate.json", json.dumps(candidate, indent=2).encode())
            atomic(target / "report.json", json.dumps(changes, indent=2).encode())
            print(dataset_id, candidate["usable"], "validated", flush=True)
        except Exception as exc:
            failures[dataset_id] = str(exc)
            (target / "candidate.json").unlink(missing_ok=True)
            atomic(
                target / "report.json",
                json.dumps(
                    {
                        "status": "failed",
                        "error": str(exc),
                        "previous_sha256": prior["sha256"] if prior else None,
                        "previous_update": prior["updated"] if prior else None,
                    }
                ).encode(),
            )
            print(dataset_id, str(exc), flush=True)
    atomic(WORK / "failures.json", json.dumps(failures, indent=2).encode())
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
