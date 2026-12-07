"""Scan Git-visible files and reachable history without printing sensitive matches."""

import json
import re
import subprocess
from pathlib import Path

PATTERNS = {
    "token": re.compile(
        rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[0-9A-Z]{16})"
    ),
    "private_key": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "absolute_user_path": re.compile(rb"[A-Za-z]:[\\/]+Users[\\/]+[A-Za-z0-9_.-]+[\\/]+"),
}
DATA_SUFFIXES = {
    ".zip",
    ".whl",
    ".xlsx",
    ".xls",
    ".gpkg",
    ".geojson",
    ".shp",
    ".pbf",
    ".pdf",
    ".csv",
    ".parquet",
    ".feather",
    ".jsonl",
    ".tar",
}


def findings(name, raw):
    results = {key: len(pattern.findall(raw)) for key, pattern in PATTERNS.items()}
    if Path(name).suffix.lower() in DATA_SUFFIXES:
        results["binary_or_data_filename"] = 1
    return {key: count for key, count in results.items() if count}


def main():
    paths = (
        subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
        )
        .decode()
        .split("\0")
    )
    current = {}
    for name in sorted(set(paths) - {""}):
        path = Path(name)
        if path.is_file() and (result := findings(name, path.read_bytes())):
            current[name] = result
    entries = (
        subprocess.check_output(["git", "rev-list", "--objects", "--all"]).decode().splitlines()
    )
    history = {}
    blobs = 0
    for entry in entries:
        digest, _, name = entry.partition(" ")
        if not name:
            continue
        kind = subprocess.check_output(["git", "cat-file", "-t", digest]).strip()
        if kind != b"blob":
            continue
        raw = subprocess.check_output(["git", "cat-file", "blob", digest])
        blobs += 1
        if result := findings(name, raw):
            history[digest] = {"path": name, "findings": result}
    report = {
        "current_file_count": len(set(paths) - {""}),
        "historical_blob_count": blobs,
        "current_findings": current,
        "historical_findings": history,
        "limitations": (
            "Pattern scan of Git-visible files and reachable blobs. "
            "No secret values are printed. Manual classification remains required."
        ),
    }
    target = Path(".work/phase7-history-audit.json")
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("Scanned", report["current_file_count"], "current files and", blobs, "historical blobs")
    print("Files flagged", len(current), "historical blobs flagged", len(history))


if __name__ == "__main__":
    main()
