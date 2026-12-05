"""Measure the installed geo wheel and reproduce the private geographic alignment assessment."""

import argparse
import json
import os
import runpy
import sys
from importlib.metadata import distribution
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

import pandas as pd

import ugdata as ug
from ugdata.snapshots import backup, restore


def dist_bytes(name):
    pkg = distribution(name)
    return sum(
        pkg.locate_file(f).stat().st_size
        for f in pkg.files or ()
        if f.suffix != ".pyc" and pkg.locate_file(f).is_file()
    )


def assessment(layers, opts, output):
    projections = ug.load("population.projections", year=2025, sex="Total", **opts)
    national = ug.load("population.national", year=2017, **opts)
    rows = []

    def add(source, name, key, level, parent, period, reason):
        rows.append(
            dict(
                dataset=source.id,
                version=source.version,
                sha256=source.retrieval.sha256,
                source_identifier=key,
                original_name=name,
                level=level,
                parent=parent,
                statistical_identifier="",
                boundary_vintage=source.spatial.vintage if source.spatial else "",
                statistical_reference_period=period,
                method="Review of release definitions and identifiers",
                status="unmatched",
                reason=reason,
                evidence=source.source_url,
            )
        )

    for frame in layers.values():
        for row in frame.itertuples():
            m = frame.attrs["dataset"]
            add(
                m,
                row.shapeName,
                row.shapeID,
                m.spatial.admin_level,
                "",
                "",
                "No release-paired statistical correspondence established",
            )
    for row in projections.itertuples():
        add(
            projections.attrs["dataset"],
            row.area,
            "",
            row.area_type,
            row.parent,
            "2025–2050 midyear",
            "2017 files lack this level. Published key is (type,parent,name).",
        )
    add(
        national.attrs["dataset"],
        national.country_name.iat[0],
        national.country_code.iat[0],
        "national",
        "",
        "2017 midyear",
        "WDI country code identifies Uganda; outline vintage unsupported",
    )
    pd.DataFrame(rows).to_csv(output / "crosswalk-assessment.csv", index=False)
    assert len(rows) == 168
    for frame, table in [
        (layers["geography.national"], national),
        (layers["geography.regions"], projections.loc[projections.area_type == "subregion"]),
    ]:
        try:
            ug.join_geo(frame, table)
        except ug.GeoJoinError as exc:
            assert exc.report["matched"] == 0
        else:
            raise AssertionError("Unexpected admitted statistical crosswalk")
    return len(rows)


def verify(args):
    import pyogrio
    import pyproj
    import shapely

    assert Path(ug.__file__).is_relative_to(sys.prefix), "Use an installed wheel"
    args.output.mkdir(parents=True, exist_ok=True)
    records = ug.list_datasets(category="geography")
    results = dict(
        ugdata=ug.__version__,
        python=sys.version,
        platform=sys.platform,
        installed_bytes={
            k: dist_bytes(k) for k in ("ugdata", "geopandas", "pyogrio", "shapely", "pyproj")
        },
        libraries=dict(
            GDAL=pyogrio.__gdal_version_string__,
            PROJ=pyproj.proj_version_str,
            GEOS=shapely.geos_version_string,
        ),
        layers={},
    )
    with TemporaryDirectory() as directory:
        root = Path(directory)
        combined = root / "restored"
        start = perf_counter()
        archive = args.spatial_backup
        if archive is None:
            archive = backup(
                root / "geo.zip", source_dir=args.objects, dataset_ids=[r.id for r in records]
            )
        assert len(restore(archive, target_dir=combined)) == 2
        results.update(archive_bytes=archive.stat().st_size, archive_seconds=perf_counter() - start)
        restore(args.statistical_backup, target_dir=combined)
        os.environ["UGDATA_SNAPSHOT_DIR"] = str(combined)
        opts = dict(cache_dir=root / "empty-cache", offline=True)
        layers = {}
        for r in records:
            start = perf_counter()
            frame = ug.load_geo(r.id, **opts)
            load = perf_counter() - start
            start = perf_counter()
            report = ug.validate_geo_frame(frame, r)
            assert report.ok
            audit = perf_counter() - start
            layers[r.id] = frame
            points = ug.representative_points(frame)
            assert frame.geometry.covers(points).all()
            assert len(ug.locate_point(frame, points.x.iat[0], points.y.iat[0])) >= 1
            item = ug.load_geo(r.id, feature_id=frame.shapeID.iat[0], **opts)
            assert len(item) == 1
            path, sidecar = ug.export(item, root / (r.id + ".geojson"))
            assert path.exists() and sidecar.exists()
            results["layers"][r.id] = dict(
                report=report.to_dict(),
                bytes=(combined / r.retrieval.sha256).stat().st_size,
                load_seconds=load,
                validation_seconds=audit,
                area_km2=list(ug.area_km2(frame)),
                features=list(frame.shapeName),
            )
        national = layers["geography.national"].geometry.iloc[0]
        regions = shapely.union_all(layers["geography.regions"].geometry)
        results["symmetric_difference_deg2"] = national.symmetric_difference(regions).area
        results["assessment_rows"] = assessment(layers, opts, args.output)
        example = Path(__file__).resolve().parents[1] / "examples" / "synthetic_choropleth.py"
        synthetic = runpy.run_path(str(example))["synthetic_pair"]
        frame, table, crosswalk = synthetic(1000)
        start = perf_counter()
        joined = ug.join_geo(frame, table, crosswalk=crosswalk)
        results["synthetic_1000_join_seconds"] = perf_counter() - start
        assert (ug.population_density(joined).population_density > 0).all()
        results["peak_mib"] = runpy.run_path(str(Path(__file__).with_name("verify_install.py")))[
            "peak_mib"
        ]()
    (args.output / "measurements.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--objects", type=Path)
    group.add_argument("--spatial-backup", type=Path)
    parser.add_argument("--statistical-backup", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    verify(parser.parse_args())
