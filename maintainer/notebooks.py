"""Execute cleared notebooks offline using a prepared verified cache."""

import argparse
import os
from pathlib import Path


def main():
    import nbformat
    from nbclient import NotebookClient

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True)
    args = parser.parse_args()
    os.environ["UGDATA_CACHE_DIR"] = str(args.cache_dir.resolve())
    for path in sorted(Path("notebooks").glob("*.ipynb")):
        book = nbformat.read(path, as_version=4)
        guard = nbformat.v4.new_code_cell(
            "import socket\n"
            "def reject(*args, **kwargs):\n    raise AssertionError('Network in notebook')\n"
            "socket.create_connection = reject"
        )
        book.cells.insert(0, guard)
        NotebookClient(
            book,
            timeout=180,
            kernel_name="python3",
            resources={"metadata": {"path": str(Path.cwd())}},
        ).execute()
        print(path.name, "executed", len(book.cells) - 1, "cells")


if __name__ == "__main__":
    main()
