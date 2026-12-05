"""Regenerate the review report from local pinned bytes, without contacting publishers."""

import argparse
import json
from pathlib import Path

from ugdata import list_datasets
from ugdata.quality import quality_report

from .acquire import atomic


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("docs/quality-reports.json"))
    parser.add_argument("--cache-dir", type=Path, default=Path(".work/quality-cache"))
    args = parser.parse_args()
    reports = [
        quality_report(r.id, r.version, offline=True, cache_dir=args.cache_dir).to_dict()
        for r in list_datasets()
        if r.spatial is None
    ]
    atomic(args.output, (json.dumps(reports, indent=2, allow_nan=False) + "\n").encode())
    return int(any(not r["ok"] for r in reports))


if __name__ == "__main__":
    raise SystemExit(main())
