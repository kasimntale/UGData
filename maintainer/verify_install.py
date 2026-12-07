"""Run with the clean wheel interpreter and -I, from the source checkout."""

import argparse
import ctypes
import json
import os
import re
import sys
import tarfile
import time
import zipfile
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

import ugdata as ug
from ugdata.snapshots import backup, restore


def peak_mib():
    if sys.platform != "win32":
        import resource

        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return peak / (2**20 if sys.platform == "darwin" else 1024)

    class Counters(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("faults", ctypes.c_ulong)] + [
            (key, ctypes.c_size_t)
            for key in (
                "peak",
                "current",
                "paged_peak",
                "paged",
                "pool_peak",
                "pool",
                "pagefile",
                "pagefile_peak",
            )
        ]

    counters = Counters()
    counters.cb = ctypes.sizeof(counters)
    if not ctypes.windll.psapi.GetProcessMemoryInfo(
        ctypes.c_void_p(-1), ctypes.byref(counters), counters.cb
    ):
        raise OSError("Unable to measure process working set")
    return counters.peak / 2**20


def inspect_packages():
    def inspect_content(name, content):
        checkout = str(Path.cwd().resolve())
        for spelling in {checkout, checkout.replace("\\", "/"), checkout.replace("/", "\\")}:
            assert spelling.encode() not in content, f"Local checkout path in {name}"
        assert not re.search(
            rb"(?:ghp_[A-Za-z0-9]{36}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)",
            content,
        ), f"Potential credential in {name}"

    for extension in ("tar.gz", "whl"):
        pattern = (
            f"ugdata-{ug.__version__}-*.whl"
            if extension == "whl"
            else f"ugdata-{ug.__version__}.tar.gz"
        )
        (path,) = Path("dist").glob(pattern)
        if extension == "whl":
            with zipfile.ZipFile(path) as wheel:
                names = wheel.namelist()
                for name in names:
                    inspect_content(name, wheel.read(name))
        else:
            with tarfile.open(path) as sdist:
                names = [m.name for m in sdist if m.isfile()]
                for name in names:
                    with sdist.extractfile(name) as member:
                        inspect_content(name, member.read())
        for name in names:
            parts = set(Path(name).parts)
            assert not parts.intersection({".git", ".work", ".venv", ".aws", "__pycache__"})
            assert not any(p.startswith(".env") for p in parts)
            assert not name.endswith(
                (
                    ".xlsx",
                    ".pdf",
                    ".pyc",
                    ".key",
                    ".pem",
                    ".zip",
                    ".geojson",
                    ".gpkg",
                    ".shp",
                    ".pbf",
                    ".dll",
                    ".so",
                )
            )
            assert not any(len(p) == 64 and all(c in "0123456789abcdef" for c in p) for p in parts)
        assert any(name.endswith("ugdata/reviewed.json") for name in names)
        assert any(name.endswith("ugdata/spatial-reviewed.json") for name in names)
        print(path.name, path.stat().st_size, "bytes", len(names), "files")


def verify(save_backup=None, from_backup=None):
    assert Path(ug.__file__).is_relative_to(sys.prefix), "Run using a clean wheel installation"
    records = [r for r in ug.list_datasets() if r.spatial is None]
    print(ug.__version__, sys.version, ug.__file__)
    with TemporaryDirectory() as directory:
        root = Path(directory)
        bundle = from_backup or save_backup or root / "private.zip"
        start = time.perf_counter()
        if from_backup is None:
            backup(bundle, dataset_ids=[r.id for r in records])
        restore(bundle, target_dir=root / "restored")
        print(
            "restore seconds" if from_backup else "backup + restore seconds",
            round(time.perf_counter() - start, 3),
            "archive bytes",
            bundle.stat().st_size,
        )
        os.environ["UGDATA_SNAPSHOT_DIR"] = str(root / "restored")
        opts = {"cache_dir": root / "fresh-cache", "offline": True}
        rows = populated = size = 0
        start = time.perf_counter()
        for record in records:
            path = ug.download(record.id, record.version, **opts)
            assert sha256(path.read_bytes()).hexdigest() == record.retrieval.sha256
            frame = ug.load(record.id, record.version, **opts)
            rows += len(frame)
            populated += int(frame.iloc[:, -1].count())
            size += path.stat().st_size
        print("cold recovery and load seconds", round(time.perf_counter() - start, 3))
        assert (len(records), rows, populated, size) == (27, 14352, 13934, 2804714)
        start = time.perf_counter()
        for record in records:
            report = ug.validate(record.id, record.version, **opts)
            assert report.ok, json.dumps(report.to_dict())
        print("27 cached quality reports seconds", round(time.perf_counter() - start, 3))
        ids = ["population.national", "economy.gdp", "economy.inflation"]
        table = ug.combine(ids, how="outer", start_year=2000, end_year=2025, **opts)
        assert table.year.tolist() == list(range(2000, 2026))
        assert list(table.attrs["datasets"]) == ids
        shares = ug.combine(["population.rural", "population.urban"], **opts)
        residual = (shares["population.rural"] + shares["population.urban"] - 100).abs()
        assert residual.count() == 66 and residual.max() < 1e-8
        print("urban + rural maximum deviation from 100 (percentage points)", residual.max())
        place = ug.load(
            "population.projections",
            area_type="city",
            area="Kampala Capital City",
            parent="Uganda",
            year=2030,
            sex="female",
            **opts,
        )
        assert len(place) == 1 and place.sex.iat[0] == "Female"
        annual = ug.aggregate_projections(
            area_type="city", sex="Total", start_year=2030, end_year=2035, **opts
        )
        assert len(annual) == 6
        print("comparison, filtered, aggregated rows", len(table), len(place), len(annual))
    inspect_packages()
    print("peak working set MiB", round(peak_mib(), 1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument(
        "--save-backup", type=Path, help="retain private archive for a transfer test"
    )
    options.add_argument("--from-backup", type=Path, help="test an existing private archive")
    verify(**vars(parser.parse_args()))
