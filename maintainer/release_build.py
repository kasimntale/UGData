"""Build local distributions with one declared archive timestamp."""

import argparse
import gzip
import os
import subprocess
import sys
import tarfile
from pathlib import Path
from tempfile import NamedTemporaryFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outdir", type=Path, default=Path("dist"))
    parser.add_argument("--version", required=True, help="Exact version in pyproject.toml")
    args = parser.parse_args()
    try:
        epoch = int(os.environ["SOURCE_DATE_EPOCH"])
    except (KeyError, ValueError) as exc:
        raise ValueError("Set SOURCE_DATE_EPOCH to the reviewed checkpoint Unix timestamp") from exc
    if not 0 <= epoch <= 0xFFFFFFFF:
        raise ValueError("SOURCE_DATE_EPOCH must fit a gzip timestamp")
    subprocess.run(
        [sys.executable, "-m", "build", "--no-isolation", "--outdir", str(args.outdir)], check=True
    )
    archive = args.outdir / f"ugdata-{args.version}.tar.gz"
    if archive.parent.resolve() != args.outdir.resolve():
        raise ValueError("Expected a simple package version")
    # Only rewrite the locally built tar stream. No general archive extraction occurs.
    temporary = None
    try:
        with NamedTemporaryFile(dir=args.outdir, suffix=".tmp", delete=False) as target:
            temporary = Path(target.name)
            with tarfile.open(archive, "r:gz") as source:
                with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=epoch) as zipped:
                    with tarfile.open(
                        fileobj=zipped, mode="w|", format=tarfile.PAX_FORMAT
                    ) as output:
                        for member in source:
                            member.mtime = epoch
                            member.pax_headers.pop("mtime", None)
                            # Host account IDs are not part of the source release.
                            member.uid = member.gid = 0
                            member.uname = member.gname = ""
                            for field in ("uid", "gid", "uname", "gname"):
                                member.pax_headers.pop(field, None)
                            if member.isfile():
                                with source.extractfile(member) as content:
                                    output.addfile(member, content)
                            else:
                                output.addfile(member)
        os.replace(temporary, archive)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print("Normalized source archive timestamp", epoch)


if __name__ == "__main__":
    main()
