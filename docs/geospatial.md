# Working with Uganda's historical boundary polygons

Install the geospatial extra from this checkout with `python -m pip install ".[geo]"`. A wheel accepts the same `[geo]` extra. GeoPandas supplies GeoDataFrames, Shapely checks topology, PyProj handles CRS and geodesics, and Pyogrio writes GeoPackages. Matplotlib is optional for plotting. Base installations can discover spatial releases, inspect their manifests, download bytes and restore backups.

## Inspect and select a release

Wheel-only dependency resolution succeeded for CPython 3.10–3.15 on Windows x64 and Linux x86-64 (manylinux 2.28 target). Apple Silicon resolution succeeded for 3.10–3.12 on the resolver default deployment target. Python 3.13–3.15 required the separately checked macOS 14 target to resolve PyProj wheels.

Phase 7 executed base/GIS jobs on standard hosted Windows, Ubuntu and native Apple
Silicon macOS runners for Python 3.10–3.15. All 40 matrix/documentation/package jobs
passed after a documentation-generator compatibility fix. See the
[actual versions and skips](https://github.com/kasimntale/UGData/blob/main/PHASE7_REPORT.md).
Local Windows and WSL runtime checks remain separate evidence. Earlier macOS 14
resolution does not establish runtime compatibility on that older OS; Intel Macs
are also unverified. Install from wheels with `--only-binary=:all:` to avoid source builds.

```python
import ugdata as ug

national = ug.load_geo("geography.national")
regions = ug.load_geo("geography.regions")
print(regions[["shapeName", "shapeID"]])
print(regions.crs, regions.total_bounds)
print(ug.info("geography.regions").spatial)
west = ug.load_geo("geography.regions", area="Western Region", admin_level="region")
again = ug.load_geo("geography.regions", feature_id=west.shapeID.iat[0], offline=True)
print(again.attrs["dataset"].snapshot.attribution)
```

These are 2017 OpenStreetMap-derived polygons published by geoBoundaries. Both inputs use WGS84 longitude, latitude in degrees (OGC:CRS84). The four regions share edges. The national outline and regional union describe essentially the same mapped surface. Different sources include materially different national surfaces. A point outside this layer can still lie within Uganda. District, city, county, subcounty and parish boundaries remain outside the catalog. The projection dataset can list a city by name without a city geometry. [Sources and coverage](boundary-sources.md)

`shapeID` identifies a feature within the pinned release. Pair it with dataset ID, version and SHA-256 for reuse. `shapeGroup` records the source country group. Neither field establishes a legal administrative code or historical continuity. Source names may repeat. A name filter is exact after case folding and trimming the input. Multiple matches raise an exception. `feature_id` uses exact source identifiers. A conflicting level or unknown filter also raises. Filtering follows full-source validation and records the selections in `attrs["filters"]`.

## Measure and locate

```python
print(ug.area_km2(regions))
print(ug.distance_km(32.58, 0.31, 32.46, 0.05))  # Illustrative lon/lat endpoints
print(ug.locate_point(regions, longitude=32.58, latitude=0.31)[["shapeName"]])
labels = ug.representative_points(regions)
display_layer = ug.transform_crs(regions, "EPSG:3857")
print(labels.crs, display_layer.crs)
```

Distance follows the shortest WGS84 ellipsoidal geodesic between the supplied points. Road routes, travel times and walking accessibility require additional data. Area uses the WGS84 geodesic polygon integral, sums multipart polygons, subtracts holes and reports square kilometres. This works across the equator and across Uganda's UTM zone boundary. It measures the supplied polygon surface. Official land area, lake inclusion, positional accuracy and legally surveyed extents require separate evidence. These area routines accept local polygons spanning less than 180 degrees. EPSG:3857 is suitable for map display and distorts areas. Label points lie on the source geometry. A point query returns every polygon covering the point, including both neighbors on a common edge, or an empty result outside the mapped surface.

```python
import matplotlib.pyplot as plt

ax = regions.plot(column="shapeName", legend=True, edgecolor="black")
ax.set_title("Uganda · mapped regions, 2017")
ax.set_axis_off()
plt.show()
```

## Validate, join and calculate density

`ug.validate(id)` returns a spatial report with dataset ID, version, digest, feature count, bounds, findings and an overall `ok` flag. Call `ug.validate_geo_frame(frame, record)` to audit a full in-memory layer against its source manifest. Filtered layers differ from full-release counts and bounds by design. Checks cover CRS, finite coordinates, polygon/ring structure, identifiers, empty and invalid geometries, duplicate features, interior overlap and release extent. Shared edges, disjoint islands and holes are valid. Checks against an independent map describe coverage differences. UGData retains the original source geometry. [Recorded audits](spatial-quality.json)

`ug.join_geo(boundaries, statistics)` accepts one source year and a compatible geographic level and reference period. Projections also require a single sex category. Both inputs retain their original columns. A crosswalk must identify both releases and checksums, name the levels, document the boundary vintage, cite the evidence and specify one-to-one links. National series use the one-element country-code tuple. Projection keys use `(area_type, parent, area)`. Catalog pairs require a reviewed correspondence. Private custom releases can supply an explicit `ug.GeoCrosswalk`.

All real boundary/statistical pairs in this release lack sufficient evidence. A real call raises `ug.GeoJoinError`. Inspect `error.report` for the input identifiers, duplicates and match count. With an eligible crosswalk, strict mode requires every input row to match. `strict=False` keeps every row with `join_status` equal to `matched`, `boundary_only` or `statistics_only`. Ambiguity always raises. UGData does not apportion populations across boundaries.

The executable examples/synthetic_choropleth.py in the source checkout constructs its polygons, releases, persons and crosswalk together. Run it with Matplotlib installed. The example prints and plots `population_density = population / area_km2` in persons per square kilometre. The helper requires a fully matched population result, preserves missing population, and carries releases, filters, units and method. Census counts and projections retain their distinct provenance. [Research tutorials](tutorials.md)

## Export or work offline

```python
from pathlib import Path
from ugdata.snapshots import backup, restore

cache = Path("research-cache")
ids = ["geography.national", "geography.regions"]
for dataset_id in ids:
    ug.download(dataset_id, cache_dir=cache)
bundle = backup("boundaries-private.zip", dataset_ids=ids, source_dir=cache)
restore(bundle, target_dir="restored-objects")
regions = ug.load_geo(ids[1], cache_dir="restored-objects", offline=True)
data_file, metadata_file = ug.export(regions, "exports/regions-2017.geojson")
```

Use new filenames for exports. CSV writes tabular values with blank nulls and loses pandas dtype information. GeoJSON writes longitude/latitude WGS84 coordinates. GeoPackage retains the output CRS in one layer named `observations`. Keep the digest-bound provenance sidecar with the exported file. A destination must support exclusive publication through a native no-replace rename or hard link. An interruption can leave a sidecar awaiting its data file. Direct pandas and GIS writes may omit metadata. Record your own changes to DataFrames or their attributes. Distribution mode currently admits reviewed WDI sources only. Onward use of boundaries carries ODbL obligations. [Export and recovery](exports.md) · [Distribution policy](snapshots.md)
