"""Verify a built base wheel in a fresh environment without private datasets."""

import os
import subprocess
import venv
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    from importlib.metadata import version

    wheel = Path("dist") / f"ugdata-{version('ugdata')}-py3-none-any.whl"
    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        venv.EnvBuilder(with_pip=True).create(root)
        executable = root / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        subprocess.run([str(executable), "-m", "pip", "install", str(wheel)], check=True)
        subprocess.run([str(executable), "-m", "pip", "check"], check=True)
        code = (
            "import sys, ugdata; "
            "assert len(ugdata.list_datasets()) == 29; "
            "assert not any(name in sys.modules for name in "
            '("geopandas", "shapely", "pyproj", "pyogrio")); '
            'print(ugdata.__version__, "base wheel accepted")'
        )
        subprocess.run([str(executable), "-I", "-c", code], check=True)


if __name__ == "__main__":
    main()
