"""Benchmark an installed UGData geo wheel offline against private, verified backups."""

import argparse
import json
import os
import platform
import runpy
import subprocess
import sys
from contextlib import contextmanager
from importlib.metadata import distribution
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter


def footprint():
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name

    def packages(extra):
        seen = set()
        pending = ["ugdata"]
        while pending:
            name = canonicalize_name(pending.pop())
            if name in seen:
                continue
            seen.add(name)
            for dependency in distribution(name).requires or ():
                spec = Requirement(dependency)
                if not spec.marker or spec.marker.evaluate(
                    {"extra": extra if name == "ugdata" else ""}
                ):
                    pending.append(spec.name)
        return seen

    def size(names):
        total = 0
        for name in names:
            package = distribution(name)
            for member in package.files or ():
                path = package.locate_file(member)
                if path.is_file() and path.suffix != ".pyc":
                    total += path.stat().st_size
        return total

    base = packages("")
    additions = packages("geo") - base
    return {
        "ugdata_bytes": size(["ugdata"]),
        "base_with_runtime_dependencies_bytes": size(base),
        "geo_increment_bytes": size(additions),
        "geo_increment_distributions": {
            name: distribution(name).version for name in sorted(additions)
        },
    }


def iteration(args, root):
    times = {}

    @contextmanager
    def timed(label):
        start = perf_counter()
        yield
        times[label] = perf_counter() - start

    with timed("import"):
        import ugdata as ug
    if not Path(ug.__file__).resolve().is_relative_to(Path(sys.prefix).resolve()):
        raise RuntimeError("Run using an installed wheel, outside an editable checkout")
    with timed("discovery"):
        records = ug.list_datasets()
    layers = [r for r in records if r.spatial is not None]
    statistical = [r for r in records if r.spatial is None]
    if (len(statistical), len(layers)) != (27, 2):
        raise ValueError("Benchmark inputs require the Phase 4/5 registry")
    from ugdata.snapshots import backup, restore

    peak = runpy.run_path(str(Path(__file__).with_name("verify_install.py")))["peak_mib"]
    retained = root / "retained"
    restore(args.statistical_backup, target_dir=retained)
    restore(args.spatial_backup, target_dir=retained)
    os.environ["UGDATA_SNAPSHOT_DIR"] = str(retained)
    options = {"cache_dir": root / "cache", "offline": True}
    for label in ("cold", "warm"):
        with timed(f"statistical_load_{label}"):
            rows = sum(len(ug.load(r.id, r.version, **options)) for r in statistical)
        if rows != 14352:
            raise ValueError("Unexpected statistical row count")
    with timed("statistical_audit"):
        reports = [ug.validate(r.id, r.version, **options) for r in statistical]
    if not all(r.ok for r in reports) or sum(r.missing for r in reports) != 418:
        raise ValueError("Statistical release audit failed")
    base_peak = peak()
    frames = {}
    for label in ("cold", "warm"):
        for record in layers:
            with timed(f"{record.id}_load_{label}"):
                frame = ug.load_geo(record.id, record.version, **options)
            frames[record.id] = frame
    for record in layers:
        with timed(f"{record.id}_audit"):
            report = ug.validate_geo_frame(frames[record.id], record)
        if not report.ok:
            raise ValueError(f"Geometry audit failed for {record.id}")

    example = Path(__file__).resolve().parents[1] / "examples" / "synthetic_choropleth.py"
    boundary, population, crosswalk = runpy.run_path(str(example))["synthetic_pair"](1000)
    with timed("synthetic_join_1000"):
        joined = ug.join_geo(boundary, population, crosswalk=crosswalk)
    if len(joined) != 1000 or joined.attrs["join_report"]["matched"] != 1000:
        raise ValueError("Synthetic join must match all 1,000 rows")
    series = ug.load("population.national", **options)
    sizes = {}
    for label, output, name in (
        ("statistical_csv", series, "population.csv"),
        ("regional_geojson", frames["geography.regions"], "regions.geojson"),
        ("regional_gpkg", frames["geography.regions"], "regions.gpkg"),
    ):
        with timed(f"export_{label}"):
            data, notice = ug.export(output, root / name)
        sizes[f"export_{label}_bytes_including_notice"] = (
            data.stat().st_size + notice.stat().st_size
        )
    with timed("backup_29"):
        archive = backup(root / "private.zip", source_dir=retained)
    with timed("restore_29"):
        restored = restore(archive, target_dir=root / "isolated-restore")
    if len(restored) != 29:
        raise ValueError("Incomplete private archive recovery")
    return {
        "seconds": times,
        "memory_mib": {"statistical_peak": base_peak, "full_process_peak": peak()},
        "bytes": {**sizes, **footprint(), "archive_bytes": archive.stat().st_size},
        "environment": {
            "platform": platform.platform(),
            "python": platform.python_version(),
            "ugdata": ug.__version__,
            "pandas": distribution("pandas").version,
        },
    }


def summarize(samples):
    return {
        key: {"median": median(values), "min": min(values), "max": max(values)}
        for key in samples[0]
        if (values := [sample[key] for sample in samples])
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--statistical-backup", type=Path, required=True)
    parser.add_argument("--spatial-backup", type=Path, required=True)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        with TemporaryDirectory() as directory:
            print(json.dumps(iteration(args, Path(directory))))
        return
    if not sys.flags.isolated or args.iterations < 2:
        parser.error("Use the installed wheel interpreter with -I and at least two iterations")
    command = [
        sys.executable,
        "-I",
        str(Path(__file__).resolve()),
        "--worker",
        "--statistical-backup",
        str(args.statistical_backup.resolve()),
        "--spatial-backup",
        str(args.spatial_backup.resolve()),
    ]
    runs = []
    for _ in range(args.iterations):
        run = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True)
        runs.append(json.loads(run.stdout))
    result = {
        "environment": runs[0]["environment"],
        "iterations": len(runs),
        "source": "Offline from pinned local backups, fresh interpreter and cache per iteration",
        "seconds": summarize([run["seconds"] for run in runs]),
        "memory_mib": summarize([run["memory_mib"] for run in runs]),
        "storage": runs[0]["bytes"],
        "runs": runs,
    }
    encoded = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
