"""Prepare a local WDI-only archive or verify an explicitly approved public asset."""

import argparse
import hashlib
import json
import os
import socket
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import ugdata as ug
from ugdata.releases import ReleaseAsset, install_asset
from ugdata.snapshots import backup, restore


def records():
    result = [r for r in ug.list_datasets() if r.retrieval.adapter == "wdi"]
    if len(result) != 26 or any(
        r.license != "CC BY-4.0 with World Bank Dataset Terms" for r in result
    ):
        raise ValueError("Expected the 26 individually reviewed WDI licenses")
    return result


def verify_offline(root, selected):
    with patch.object(socket, "create_connection", side_effect=RuntimeError("Network disabled")):
        frames = [ug.load(r.id, r.version, cache_dir=root, offline=True) for r in selected]
    if sum(map(len, frames)) != 1716:
        raise ValueError("Expected 1,716 original WDI source rows")
    for r, frame in zip(selected, frames, strict=True):
        if frame.attrs["dataset"] != r:
            raise ValueError("Release provenance differs")
    print("Verified 26 releases and 1,716 rows with network connections disabled")


def prepare(source, output):
    selected = records()
    output.mkdir(parents=True, exist_ok=True)
    archive = backup(
        output / "ugdata-wdi-reviewed.zip", source_dir=source, dataset_ids=[r.id for r in selected]
    )
    with TemporaryDirectory() as temp:
        restore(
            archive,
            target_dir=temp,
            expected_releases=frozenset((r.id, r.version) for r in selected),
        )
        verify_offline(Path(temp), selected)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    notice = [
        "# Reviewed World Development Indicators snapshots",
        "",
        "Original source observations are preserved. UGData normalizes field names only "
        "when loading. Raw archive objects retain original response bytes.",
        "",
        "CC BY 4.0 applies with World Bank Dataset Terms and each indicator's "
        "recorded original-provider conditions. Credit the listed providers, including "
        "ITU for telecommunications. No endorsement is implied.",
        "",
        "https://www.worldbank.org/ext/en/legal/terms-conditions/datasets",
        "",
        "https://creativecommons.org/licenses/by/4.0/",
        "",
    ]
    for r in selected:
        notice.extend(
            [
                f"## {r.id}@{r.version}",
                "",
                r.snapshot.attribution,
                "",
                f"Source {r.source_url}",
                f"License evidence {r.license_evidence}",
                f"SHA-256 {r.retrieval.sha256}",
                "",
            ]
        )
    (output / "NOTICE.md").write_text("\n".join(notice), encoding="utf-8")
    manifest = {
        "archive": archive.name,
        "sha256": digest,
        "bytes": archive.stat().st_size,
        "releases": [(r.id, r.version) for r in selected],
        "publication": "local preparation only",
        "numeric_asset_identity": None,
    }
    (output / "RELEASE.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(archive.name, archive.stat().st_size, digest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    local = commands.add_parser("prepare")
    local.add_argument("--source-dir", type=Path, required=True)
    local.add_argument("--output", type=Path, required=True)
    public = commands.add_parser("verify-public")
    public.add_argument("--url", required=True, help="Actual numeric GitHub asset API URL")
    public.add_argument("--sha256", required=True, help="Locally reviewed archive digest")
    commands.add_parser(
        "verify-reviewed", help="Exercise actual installed public pins in fresh storage"
    )
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.source_dir, args.output)
    elif args.command == "verify-reviewed":
        from .release_gate import main as publication_gate

        publication_gate()
        selected = records()
        with TemporaryDirectory() as temp:
            root = Path(temp)
            with patch.dict(os.environ, UGDATA_SNAPSHOT_DIR=str(root / "empty-retained")):
                for record in selected:
                    ug.download(record.id, record.version, cache_dir=root / "cache")
                verify_offline(root / "cache", selected)
    else:
        selected = records()
        pin = ReleaseAsset(args.url, args.sha256, tuple((r.id, r.version) for r in selected))
        with TemporaryDirectory() as temp:
            install_asset(pin, selected[0], ug._catalog, Path(temp))
            verify_offline(Path(temp), selected)
        print(
            "Public transfer and exact reviewed archive verified. "
            "Catalog pin remains a code review."
        )


if __name__ == "__main__":
    main()
