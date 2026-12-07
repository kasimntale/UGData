# Public API reference

Generated offline from callable signatures and docstrings. `'<installed catalog>'` denotes the package's default DatasetRegistry instance. Some existing functions have unannotated parameters. Their runtime contracts are described below and in the linked guides.

IDs and versions are exact strings. Paths accept strings or pathlib.Path. Registry and adapter overrides are trusted extension points. DataFrame attributes contain provenance and remain mutable pandas objects.

## Parameter and return contracts

| Family | Parameters, returns and errors |
| --- | --- |
| Discovery | Dataset IDs, query and optional category/publisher strings. Returns immutable metadata tuples, a metadata record, or version strings. Unknown ID/version raises DatasetNotFoundError. |
| Loading | Optional integer year or inclusive start/end years. UBOS filters are text area_type, area, parent and sex. Spatial filters are exact feature_id, area and admin_level strings. Returns Path, DataFrame or GeoDataFrame. Unsupported or ambiguous selections raise ValueError. Missing GIS raises ImportError. |
| Validation | Returns QualityReport or SpatialReport with to_dict(), findings and ok. Invalid source bytes yield failure findings. OfflineError and SourceError remain exceptions for absent evidence. |
| Comparison | combine accepts an iterable of IDs, inner/outer how and annual bounds. Returns a DataFrame with per-indicator columns, units and releases. Incompatible definitions or duplicate keys raise ValueError. |
| Aggregation | aggregate_projections requires one area_type and sex. Returns annual population totals with a documented formula. Mixed levels or demographic categories raise ValueError. |
| Updates/cache | check_updates returns UpdateStatus offline. update and recover_cache return verified Paths. cache_report returns a nested dict. remove_cached returns bool and requires explicit shared-object permission. |
| Spatial | GeoDataFrame inputs require a known CRS and valid polygon geometry. area_km2 returns a Series of ellipsoidal km². distance_km accepts longitude/latitude coordinates in degrees and returns straight-line geodesic km. transform_crs returns a transformed GeoDataFrame. representative_points returns a GeoSeries. locate_point returns matching rows. Invalid geometry, coordinates or CRS raises ValueError. |
| Join/density | join_geo requires an explicit compatible GeoCrosswalk and one statistical year. GeoJoinError exposes a report. Strict failures retain the unmatched report. population_density returns a GeoDataFrame using population / area_km2. No real catalog pair is currently approved. |
| Export/snapshots | export returns (data_path, metadata_path). backup returns an archive Path. restore returns a tuple of verified object Paths. Existing export names raise FileExistsError, partial publication raises PartialExportError. Unapproved distribution raises PermissionError. |

[Selection and comparison](analysis.md) · [Spatial contracts](geospatial.md) · [Storage](cache.md) · [Updates](updates.md) · [Export](exports.md) · [Archives](snapshots.md)


## ugdata.DatasetMetadata

```python
ugdata.DatasetMetadata(id: str, title: str, description: str, publisher: str, source_url: str, publication_date: datetime.date | None, version: str, license: str, schema: tuple[ugdata.metadata.Field, ...], retrieval: ugdata.metadata.Retrieval, snapshot: ugdata.metadata.Snapshot | None = None, format: str | None = None, indicator: str = '', unit: str = '', value_rule: str = 'count', tags: tuple[str, ...] = (), geographic_level: str = '', coverage: tuple[int, int] | None = None, license_evidence: str = '', limitations: str = '', methodology_url: str = '', transformations: tuple[str, ...] = (), publisher_title: str = '', publisher_unit: str = '', standardized_unit: str = '', observation_basis: str | None = None, temporal_frequency: str = '', temporal_reference: str = '', geographic_reference_period: str | None = None, source_years: tuple[int, int] | None = None, source_rows: int | None = None, populated_observations: int | None = None, missing_observations: int | None = None, methodology: str | None = None, source_fields: tuple[str, ...] = (), source_row_unit: str | None = None, spatial: ugdata.metadata.SpatialMetadata | None = None) -> None
```

Publisher provenance, rights statement, schema, and retrieval instructions.

Fields include `id`, `title`, `description`, `publisher`, `source_url`, `publication_date`, `version`, `license`, `schema`, `retrieval`, `snapshot`, `format`, `indicator`, `unit`, `value_rule`, `tags`, `geographic_level`, `coverage`, `license_evidence`, `limitations`, `methodology_url`, `transformations`, `publisher_title`, `publisher_unit`, `standardized_unit`, `observation_basis`, `temporal_frequency`, `temporal_reference`, `geographic_reference_period`, `source_years`, `source_rows`, `populated_observations`, `missing_observations`, `methodology`, `source_fields`, `source_row_unit`, `spatial`.

## ugdata.DatasetRegistry

```python
ugdata.DatasetRegistry(datasets: collections.abc.Iterable[ugdata.metadata.DatasetMetadata] = ()) -> None
```

Index one active release per identifier. Results are ordered by identifier.

`register(self, dataset: ugdata.metadata.DatasetMetadata) -> None`

Add a record, rejecting duplicate identifiers.

`register_version(self, dataset: ugdata.metadata.DatasetMetadata, *, make_default: bool = False) -> None`

Retain an additional version, optionally selecting it for unversioned lookups.

`versions(self, dataset_id: str) -> tuple[str, ...]`

List available versions for the given identifier.

`list_datasets(self, *, category: str | None = None, publisher: str | None = None) -> tuple[ugdata.metadata.DatasetMetadata, ...]`

Return an immutable snapshot of the catalog.

`search(self, query: str) -> tuple[ugdata.metadata.DatasetMetadata, ...]`

Match a case-insensitive substring in ID, title, description or publisher.

`info(self, dataset_id: str, version: str | None = None) -> ugdata.metadata.DatasetMetadata`

Return the record for an exact, case-sensitive identifier.

## ugdata.Field

```python
ugdata.Field(name: str, data_type: str) -> None
```

One named column with its publisher-defined logical type.

Fields include `name`, `data_type`.

## ugdata.GeoCrosswalk

```python
ugdata.GeoCrosswalk(boundary_release: tuple[str, str, str], statistical_release: tuple[str, str, str], boundary_level: str, statistical_level: str, reference_period: str, evidence: str, links: tuple[tuple[tuple[str, ...], str], ...]) -> None
```

Explicit statistical keys to boundary IDs for one dated pair of source artifacts.

Fields include `boundary_release`, `statistical_release`, `boundary_level`, `statistical_level`, `reference_period`, `evidence`, `links`.

## ugdata.GeoJoinError

```python
ugdata.GeoJoinError(message: str, report: dict)
```

Alignment failed. The report records unmatched and ambiguous identifiers.

## ugdata.HTTPSAdapter

```python
ugdata.HTTPSAdapter(hosts: tuple[str, ...], *, timeout: float = 20, max_bytes: int = 8388608, attempts: int = 3) -> None
```

Allow-listed HTTPS retrieval with bounded replay of interrupted GET requests.

`open(self, retrieval: ugdata.metadata.Retrieval) -> contextlib.AbstractContextManager[typing.BinaryIO]`

Open a verified-TLS response body for the requested locator.

`fetch(self, url: str) -> collections.abc.Iterator[typing.BinaryIO]`

Download in chunks. Retry transport failures before exposing any bytes.

## ugdata.LocalFileAdapter

```python
ugdata.LocalFileAdapter()
```

Read an explicitly selected local artifact by absolute path.

`open(self, retrieval: ugdata.metadata.Retrieval) -> <class 'BinaryIO'>`

Open the local file for binary reading.

## ugdata.PartialExportError

```python
ugdata.PartialExportError(published: pathlib.Path, failed: pathlib.Path)
```

The first complete file was published, but its companion could not be installed.

## ugdata.QualityReport

```python
ugdata.QualityReport(dataset_id: str, version: str, sha256: str, rows: int | None, populated: int | None, missing: int | None, source_years: tuple[int, int] | None, populated_years: tuple[int, int] | None, findings: tuple[ugdata.quality.Finding, ...]) -> None
```

QualityReport(dataset_id: str, version: str, sha256: str, rows: int | None, populated: int | None, missing: int | None, source_years: tuple[int, int] | None, populated_years: tuple[int, int] | None, findings: tuple[ugdata.quality.Finding, ...])

Fields include `dataset_id`, `version`, `sha256`, `rows`, `populated`, `missing`, `source_years`, `populated_years`, `findings`.

`to_dict(self) -> dict`

Return a JSON-serializable report including the overall validity flag.

## ugdata.Retrieval

```python
ugdata.Retrieval(adapter: str, locator: str, sha256: str) -> None
```

Adapter name, adapter-specific locator, and expected artifact digest.

Fields include `adapter`, `locator`, `sha256`.

## ugdata.SourceAdapter

```python
ugdata.SourceAdapter(*args, **kwargs)
```

Supply a readable binary stream and close it when the context exits.

`open(self, retrieval: ugdata.metadata.Retrieval) -> contextlib.AbstractContextManager[typing.BinaryIO]`

Open the artifact identified by the retrieval metadata.

## ugdata.SpatialMetadata

```python
ugdata.SpatialMetadata(crs: str, geometry_types: tuple[str, ...], admin_level: str, vintage: str, bbox: tuple[float, float, float, float], feature_count: int, id_field: str, name_field: str, parent_field: str | None, geometry_source: str, redistribution: str, coverage_note: str | None = None) -> None
```

Release-specific provider geometry contract. Bounding boxes use x/y order.

Fields include `crs`, `geometry_types`, `admin_level`, `vintage`, `bbox`, `feature_count`, `id_field`, `name_field`, `parent_field`, `geometry_source`, `redistribution`, `coverage_note`.

## ugdata.SpatialReport

```python
ugdata.SpatialReport(dataset_id: 'str', version: 'str', sha256: 'str', feature_count: 'int | None', bbox: 'tuple[float, float, float, float] | None', findings: 'tuple[Finding, ...]') -> None
```

Counts refer to the complete release. Overlap counts refer to feature pairs.

Fields include `dataset_id`, `version`, `sha256`, `feature_count`, `bbox`, `findings`.

`to_dict(self) -> 'dict'`

See class contract.

## ugdata.UpdateStatus

```python
ugdata.UpdateStatus(dataset_id: str, default_version: str, reviewed_versions: tuple[str, ...], cached_versions: tuple[str, ...], current_version: str | None, different_default: bool | None, retrieved_at: datetime.datetime | None, upstream_updated: datetime.date | None) -> None
```

UpdateStatus(dataset_id: str, default_version: str, reviewed_versions: tuple[str, ...], cached_versions: tuple[str, ...], current_version: str | None, different_default: bool | None, retrieved_at: datetime.datetime | None, upstream_updated: datetime.date | None)

Fields include `dataset_id`, `default_version`, `reviewed_versions`, `cached_versions`, `current_version`, `different_default`, `retrieved_at`, `upstream_updated`.

## ugdata.aggregate_projections

```python
ugdata.aggregate_projections(*, area_type: str, sex: str, version: str | None = None, start_year: int | None = None, end_year: int | None = None, cache_dir: pathlib.Path | str | None = None, offline: bool = False, registry: ugdata.registry.DatasetRegistry | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None) -> pandas.DataFrame
```

Sum projected persons within one published level and sex, separately for each year.

## ugdata.area_km2

```python
ugdata.area_km2(frame: 'gpd.GeoDataFrame') -> 'pd.Series'
```

WGS84 ellipsoidal area by feature for local polygons with extents under 180 degrees.

## ugdata.cache_report

```python
ugdata.cache_report(*, cache_dir: pathlib.Path | str | None = None, source_dir: pathlib.Path | str | None = None, registry: ugdata.registry.DatasetRegistry | None = None, verify: bool = True) -> dict
```

Inspect the disposable cache and retained store, optionally hashing registered files.

## ugdata.check_updates

```python
ugdata.check_updates(dataset_id: str, current_version: str | None = None, *, registry: ugdata.registry.DatasetRegistry | None = None, cache_dir: str | pathlib.Path | None = None) -> ugdata.updates.UpdateStatus
```

Compare a version to the installed default and verify cache hits entirely offline.

## ugdata.combine

```python
ugdata.combine(dataset_ids: collections.abc.Sequence[str], *, start_year: int | None = None, end_year: int | None = None, how: str = 'inner', versions: collections.abc.Mapping[str, str] | None = None, registry: ugdata.registry.DatasetRegistry | None = None, cache_dir: pathlib.Path | str | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None, offline: bool = False) -> pandas.DataFrame
```

Join national indicators by country_code and year, preserving source nulls.

## ugdata.distance_km

```python
ugdata.distance_km(lon1: 'float', lat1: 'float', lon2: 'float', lat2: 'float') -> 'float'
```

Distance along a WGS84 geodesic between longitude/latitude pairs, in kilometres.

## ugdata.download

```python
ugdata.download(dataset_id: str, version: str | None = None, *, registry: ugdata.registry.DatasetRegistry = '<installed catalog>', cache_dir: pathlib.Path | str | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None, offline: bool = False) -> pathlib.Path
```

Return a path to verified raw bytes. Named adapters may extend or override local.

## ugdata.errors.CacheError

```python
ugdata.errors.CacheError(*args)
```

A cache filesystem operation failed.

## ugdata.errors.ChecksumError

```python
ugdata.errors.ChecksumError(*args)
```

Retrieved or cached bytes differ from the registered SHA-256 digest.

## ugdata.errors.DataFormatError

```python
ugdata.errors.DataFormatError(*args)
```

The source artifact violates the registered dataset format.

## ugdata.errors.DatasetNotFoundError

```python
ugdata.errors.DatasetNotFoundError(*args)
```

The requested identifier is absent from the registry.

## ugdata.errors.DuplicateDatasetError

```python
ugdata.errors.DuplicateDatasetError(*args)
```

A registry already contains this identifier.

## ugdata.errors.MetadataError

```python
ugdata.errors.MetadataError(*args)
```

A dataset record is incomplete or inconsistent.

## ugdata.errors.OfflineError

```python
ugdata.errors.OfflineError(*args)
```

Requested artifact is absent from the local cache in offline mode.

## ugdata.errors.SourceError

```python
ugdata.errors.SourceError(*args)
```

The requested adapter is unavailable or retrieval failed.

## ugdata.errors.UGDataError

```python
ugdata.errors.UGDataError(*args)
```

Base class for library errors.

## ugdata.export

```python
ugdata.export(frame, path, *, distribution=False, csv_formula_policy='reject') -> tuple[pathlib.Path, pathlib.Path]
```

Write new files only. Distribution mode permits reviewed WDI data with notices.

## ugdata.info

```python
ugdata.info(dataset_id: str, version: str | None = None, *, registry: ugdata.registry.DatasetRegistry = '<installed catalog>') -> ugdata.metadata.DatasetMetadata
```

Look up one release by identifier.

## ugdata.join_geo

```python
ugdata.join_geo(boundaries, population, *, strict=True, crosswalk: ugdata.spatial_join.GeoCrosswalk | None = None)
```

Align one year, one population category and one geographic level. Keep all rows.

## ugdata.list_datasets

```python
ugdata.list_datasets(*, category: str | None = None, publisher: str | None = None, registry: ugdata.registry.DatasetRegistry = '<installed catalog>') -> tuple[ugdata.metadata.DatasetMetadata, ...]
```

List registered releases in identifier order.

## ugdata.load

```python
ugdata.load(dataset_id: str, version: str | None = None, *, registry: ugdata.registry.DatasetRegistry = '<installed catalog>', cache_dir: pathlib.Path | str | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None, offline: bool = False, year: int | None = None, start_year: int | None = None, end_year: int | None = None, area_type: str | None = None, area: str | None = None, parent: str | None = None, sex: str | None = None) -> pandas.DataFrame
```

Load a pinned release, optionally selecting inclusive years and UBOS labels.

## ugdata.load_geo

```python
ugdata.load_geo(dataset_id: str, version: str | None = None, *, feature_id: str | None = None, area: str | None = None, admin_level: str | None = None, registry: ugdata.registry.DatasetRegistry = '<installed catalog>', cache_dir: pathlib.Path | str | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None, offline: bool = False)
```

Load pinned polygons and select an exact provider identifier or unambiguous name.

## ugdata.locate_point

```python
ugdata.locate_point(frame: 'gpd.GeoDataFrame', longitude: 'float', latitude: 'float') -> 'gpd.GeoDataFrame'
```

Return every polygon covering a WGS84 point, including shared edges.

## ugdata.population_density

```python
ugdata.population_density(joined)
```

Compute persons per square kilometre of geodesic polygon area on matched rows.

## ugdata.quality_report

```python
ugdata.quality_report(dataset_id: str, version: str | None = None, *, registry: ugdata.registry.DatasetRegistry | None = None, cache_dir: pathlib.Path | str | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None, offline: bool = False) -> 'QualityReport | SpatialReport'
```

Audit the full pinned release. Spatial releases return a SpatialReport.

## ugdata.recover_cache

```python
ugdata.recover_cache(dataset_id: str, version: str | None = None, *, cache_dir: pathlib.Path | str | None = None, source_dir: pathlib.Path | str | None = None, registry: ugdata.registry.DatasetRegistry | None = None) -> pathlib.Path
```

Explicitly restore missing or corrupt working bytes from a verified private copy.

## ugdata.remove_cached

```python
ugdata.remove_cached(dataset_id: str, version: str | None = None, *, cache_dir: pathlib.Path | str | None = None, registry: ugdata.registry.DatasetRegistry | None = None, include_shared: bool = False) -> bool
```

Remove only the selected working-cache object; return False if already absent.

## ugdata.representative_points

```python
ugdata.representative_points(frame: 'gpd.GeoDataFrame') -> 'gpd.GeoSeries'
```

Return on-surface label points in the input CRS.

## ugdata.search

```python
ugdata.search(query: str, *, registry: ugdata.registry.DatasetRegistry = '<installed catalog>') -> tuple[ugdata.metadata.DatasetMetadata, ...]
```

Search release metadata. A blank query returns the full catalog.

## ugdata.snapshots.backup

```python
ugdata.snapshots.backup(path: pathlib.Path | str, *, dataset_ids: collections.abc.Sequence[str] | None = None, source_dir: pathlib.Path | str | None = None, registry: ugdata.registry.DatasetRegistry | None = None) -> pathlib.Path
```

Save all reviewed versions of selected IDs from a retained directory or cache.

## ugdata.snapshots.restore

```python
ugdata.snapshots.restore(path: pathlib.Path | str, *, target_dir: pathlib.Path | str | None = None, registry: ugdata.registry.DatasetRegistry | None = None, expected_releases: frozenset[tuple[str, str]] | None = None) -> tuple[pathlib.Path, ...]
```

Verify an entire archive against the installed registry before installing objects.

## ugdata.transform_crs

```python
ugdata.transform_crs(frame: 'gpd.GeoDataFrame', target_crs) -> 'gpd.GeoDataFrame'
```

Return a reprojected copy retaining the original release metadata.

## ugdata.update

```python
ugdata.update(dataset_id: str, version: str | None = None, *, registry: ugdata.registry.DatasetRegistry | None = None, cache_dir: pathlib.Path | str | None = None, offline: bool = False, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None) -> pathlib.Path
```

Install the specified reviewed release or catalog default, retaining all other digests.

## ugdata.validate

```python
ugdata.validate(dataset_id: str, version: str | None = None, *, registry: ugdata.registry.DatasetRegistry | None = None, cache_dir: pathlib.Path | str | None = None, adapters: collections.abc.Mapping[str, ugdata.adapters.SourceAdapter] | None = None, offline: bool = False) -> 'QualityReport | SpatialReport'
```

Audit the full pinned release. Spatial releases return a SpatialReport.

## ugdata.validate_geo_frame

```python
ugdata.validate_geo_frame(frame: 'gpd.GeoDataFrame', record: 'DatasetMetadata') -> 'SpatialReport'
```

Audit geometry, release coverage, keys and within-layer topology without repairs.

## ugdata.versions

```python
ugdata.versions(dataset_id: str, *, registry: ugdata.registry.DatasetRegistry = '<installed catalog>') -> tuple[str, ...]
```

List reviewed versions.

## Recovering from exceptions

[Troubleshooting by error](troubleshooting.md) gives recovery steps for source, cache, checksum, format, join and export failures. UGDataError is the base for library errors. GeoJoinError is a ValueError with a report. PartialExportError is an OSError with published and failed Paths.
