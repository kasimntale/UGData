"""Illustrate a release-paired join using entirely synthetic districts and populations."""

from datetime import date

import geopandas as gpd
import pandas as pd
from shapely.geometry import box

import ugdata as ug


def synthetic_pair(count=2):
    common = dict(
        publisher="Synthetic example",
        description="Invented solely for this example",
        version="example-1",
        publication_date=date(2017, 1, 1),
        source_url="https://example.invalid/definitions",
        license="Example data",
        geographic_level="district",
        geographic_reference_period="2017",
    )
    boundary = ug.DatasetMetadata(
        id="example.polygons",
        title="Synthetic grid",
        **common,
        schema=(
            ug.Field("code", "string"),
            ug.Field("label", "string"),
            ug.Field("geometry", "geometry"),
        ),
        retrieval=ug.Retrieval("local", "synthetic-polygons", "0" * 64),
        format="geojson-v1",
        spatial=ug.SpatialMetadata(
            "OGC:CRS84",
            ("Polygon",),
            "district",
            "2017",
            (0, 0, 1, 1),
            count,
            "code",
            "label",
            None,
            "Synthetic example",
            "example-only",
        ),
    )
    statistics = ug.DatasetMetadata(
        id="example.projections",
        title="Synthetic persons",
        **common,
        schema=tuple(ug.Field(k, "string") for k in ("area_type", "area", "parent", "sex"))
        + (ug.Field("year", "int64"), ug.Field("population", "Int64")),
        retrieval=ug.Retrieval("local", "synthetic-statistics", "1" * 64),
        format="ubos-projections-v1",
        unit="persons",
    )
    codes = [f"example-{i}" for i in range(count)]
    names = [f"Synthetic district {i}" for i in range(count)]
    boundaries = gpd.GeoDataFrame(
        dict(code=codes, label=names),
        geometry=[box(i / count, 0, (i + 1) / count, 1) for i in range(count)],
        crs="OGC:CRS84",
    )
    boundaries.attrs["dataset"] = boundary
    population = pd.DataFrame(
        dict(
            area_type="district",
            area=names,
            parent="Example",
            sex="Total",
            year=2017,
            population=pd.array(range(100, 100 + count), dtype="Int64"),
        )
    )
    population.attrs["dataset"] = statistics

    def release(record):
        return record.id, record.version, record.retrieval.sha256

    crosswalk = ug.GeoCrosswalk(
        release(boundary),
        release(statistics),
        "district",
        "district",
        "2017",
        "Each synthetic row was constructed from the same numbered strip",
        tuple(
            (("district", "Example", name), code) for name, code in zip(names, codes, strict=True)
        ),
    )
    return boundaries, population, crosswalk


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    boundaries, population, crosswalk = synthetic_pair()
    joined = ug.join_geo(boundaries, population, crosswalk=crosswalk)
    density = ug.population_density(joined)
    print(density[["label", "population", "area_km2", "population_density"]])
    density.plot(column="population_density", legend=True).set_title("Synthetic persons per km²")
    plt.show()
