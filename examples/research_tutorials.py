"""Six research workflows using reviewed releases. Execution is explicitly offline."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import ugdata as ug
from ugdata.snapshots import backup, restore


def population(options):
    """Inspect annual World Bank population estimates, preserving source nulls."""
    frame = ug.load("population.national", start_year=2000, end_year=2025, **options)
    print(frame[["year", "population"]].tail())
    return frame


def economy(options):
    """Compare separate units without treating their magnitudes as interchangeable."""
    frame = ug.combine(
        ["economy.gdp", "economy.inflation", "economy.unemployment"],
        start_year=2000,
        end_year=2025,
        how="outer",
        **options,
    )
    print(frame.attrs["units"])
    print(frame.isna().sum())
    return frame


def digital(options):
    """Compare percent shares and mobile subscriptions per 100 people."""
    frame = ug.combine(
        [
            "technology.internet_usage",
            "infrastructure.electricity_access",
            "technology.mobile_subscriptions",
        ],
        start_year=2000,
        end_year=2025,
        how="outer",
        **options,
    )
    print(frame.attrs["units"])
    return frame


def projections(options):
    """Select one demographic category and sum a single published level."""
    city = ug.load(
        "population.projections",
        area_type="city",
        area="Kampala Capital City",
        sex="female",
        year=2030,
        **options,
    )
    districts = ug.load(
        "population.projections", area_type="district", sex="Total", year=2030, **options
    )
    # Select from verified labels rather than asserting a district code or parent.
    label = districts.area.iloc[0]
    district = ug.load(
        "population.projections",
        area_type="district",
        area=label,
        sex="Total",
        year=2030,
        **options,
    )
    annual = ug.aggregate_projections(
        area_type="city", sex="Total", start_year=2025, end_year=2030, **options
    )
    print(city, district, annual)
    return annual


def historical_geography(options):
    """Measure historical polygon surfaces and geodesic coordinate distance."""
    national = ug.load_geo("geography.national", **options)
    regions = ug.load_geo("geography.regions", **options)
    print(ug.area_km2(national))
    print(ug.area_km2(regions))
    print(ug.distance_km(32.58, 0.35, 32.00, 1.00))
    print(ug.locate_point(regions, 32.58, 0.35))
    print(ug.representative_points(regions))
    print(ug.transform_crs(regions, "EPSG:3857").crs)
    return regions


def reproducibility(options, output):
    """Keep selected versions, notices and private recovery material together."""
    record = ug.info("population.national")
    frame = ug.load(record.id, version=record.version, start_year=2000, **options)
    print(record.version, record.retrieval.sha256, record.snapshot.retrieved_at)
    output.mkdir(parents=True, exist_ok=True)
    archive = backup(
        output / "private-population.zip", dataset_ids=[record.id], source_dir=options["cache_dir"]
    )
    restore(archive, target_dir=output / "restored")
    restored = ug.load(record.id, record.version, offline=True, cache_dir=output / "restored")
    assert len(restored) >= len(frame)
    data, notice = ug.export(frame, output / "population.csv")
    print(data.name, json.loads(notice.read_text(encoding="utf-8"))["sha256"])
    return frame


def run(output, *, cache_dir=None, geo=False, plots=False):
    options = dict(offline=True, cache_dir=cache_dir)
    output.mkdir(parents=True, exist_ok=True)
    frames = {
        "population": population(options),
        "economy": economy(options),
        "digital": digital(options),
        "projections": projections(options),
    }
    frames["reproducibility"] = reproducibility(options, output)
    if geo:
        frames["geography"] = historical_geography(options)
    if plots:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        frames["population"].plot(x="year", y="population", ylabel="Estimated persons")
        plt.savefig(output / "population.png")
        plt.close()
        if geo:
            frames["geography"].boundary.plot()
            plt.savefig(output / "regions.png")
            plt.close()
    return frames


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--geo", action="store_true")
    parser.add_argument("--plots", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        run(Path(directory), **vars(args))
