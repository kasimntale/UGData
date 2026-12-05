# UGData Phase 4 review

## Outcome

Version **0.1.0.dev4** adds two historical spatial releases to the 27 statistical datasets. A researcher can retrieve the original Uganda-specific polygons, verify and filter them offline, inspect coverage, measure areas and distances, and export a map layer with a provenance sidecar. The two releases support historical cartography. No reviewed production crosswalk supports a census or projections choropleth.

## Baseline and checkpoint

The local Phase 3 checkpoint on `master` is `cbf4c3d9c9e3bd3c8e0074d50c3a0643dbb13ce9`, authored using the repository's existing Codex identity (`codex@localhost`). The Windows baseline ran 118 offline tests in 7.20 s. Ruff lint and formatting passed for 47 files. Regenerating the 27 statistical quality reports from the private objects reproduced the committed file byte for byte (SHA-256 `5f6c3956990614bd98e4f61a348af53e88c06957e16215e79d1fa2a3f81314e6`). The statistical manifests and quality catalog have no diff from the checkpoint.

The baseline inventory contains 26 WDI indicators and one UBOS projection table, 14,352 rows, 13,934 populated observations, 418 source nulls and 2,804,714 raw bytes. Phase 4 adds five polygon features across the two releases. Features are counted separately from statistical observations. The Phase 3 report records earlier Windows and WSL execution. This report distinguishes those historical results from the new runs below.

## Admitted spatial releases

| ID and version | Geographic representation | Original bytes | SHA-256 |
| --- | --- | ---: | --- |
| geography.national @ 2026-12-05.94553b65 | One Uganda MultiPolygon | 1,612,421 | `94553b6593e1235246b75bf4a72c214a1413aac11fd8c986e5f3fc54942fd9f3` |
| geography.regions @ 2026-12-05.fb52293d | Four regional Polygon/MultiPolygon features | 1,765,473 | `fb52293d9cd0b09d61c142fdc7466510008daf92b5ed525e116e8d6e35fb5145` |

The data represent **2017**. geoBoundaries records a January 2023 source-data update and a 2 November 2026 build. UGData retrieved both on 5 December 2026. The original GeoJSON declares CRS84, with longitude then latitude in degrees. Extent is approximately 29.573433° E to 35.000308° E and 1.482318° S to 4.234077° N. The sources credit OpenStreetMap via Wambacher. The catalog preserves release-specific shapeID, shapeName, shapeISO, shapeGroup and shapeType. These are third-party cartographic releases. A legal administrative identifier, village code or current population reporting unit cannot be inferred from the provider ID. [Release manifests](src/ugdata/spatial-reviewed.json) · [ADM0 source](https://www.geoboundaries.org/api/current/gbOpen/UGA/ADM0/) · [ADM1 source](https://www.geoboundaries.org/api/current/gbOpen/UGA/ADM1/)

## Candidate sources and rights

The strongest official-lineage candidate was the Uganda COD-AB from UBOS with WHO support, contributed through OCHA ROSEA and published through OCHA/HDX. Its polygon vintage is June **2020**. The humanitarian validity date is 24 August 2020, and 21 September 2026 is a review date. The public metadata, XLSX and 37,365,937-byte Uganda GeoJSON archive were acquired for private inspection. The latter has digest `5d2cc90a25954dd1d085ef6707782df34f0c5a77d63f7ab7c96a2eec31b7a0d1`. The regional file has four features, and the national and regional layers declare CRS84 and supply P-codes. The district member alone is 16,841,131 uncompressed bytes. The larger layers, ambiguous lower-level labels and absent 2024 statistical correspondence need a separately reviewed ingestion contract. HDX declares CC BY-IGO for this release. [HDX resource metadata](https://data.humdata.org/api/3/action/package_show?id=cod-ab-uga)

The 151 features in geoBoundaries ADM2 represent 2006 counties traced from a Wikimedia map. They do not justify a current district dataset. The government PEARL and KCCA portals describe authoritative responsibilities, but a specific authorized versioned source with the required schema remains outstanding. An ArcGIS service lists five tiers but leaves its item credit and license fields empty. The World Bank's global institutional boundaries and Geofabrik's mixed Uganda OSM extract have different scope, size and processing requirements. The source register gives coverage, format, issuer, dates, identifier evidence, rights and unresolved questions for each candidate. [Boundary source register](docs/boundary-sources.md)

For the two admitted spatial releases, credit OpenStreetMap contributors, Wambacher and geoBoundaries. Their ODbL 1.0 terms allow conditional redistribution with obligations that depend on public use, including attribution and potentially share-alike and access to an adapted database. UGData uses direct publisher acquisition and private backup for these polygons. The proposed public release asset remains limited to the individually approved WDI snapshots and their notices. UBOS acquisition/processing and permission for full onward supply remain separate. MIT governs the software. [Distribution policy](docs/snapshots.md) · [OSM attribution](https://www.openstreetmap.org/copyright) · [ODbL terms](https://opendatacommons.org/licenses/odbl/1-0/)

## Geometry and coverage audit

All five original features have unique IDs and valid, nonempty polygonal geometry. The national MultiPolygon has 43,155 vertices. Counts for Northern, Eastern, Central and Western Region are respectively 13,135, 11,832, 15,766 and 24,629. None of the six regional pairs has an area intersection. The regional union and national polygon differ by roughly 2.7 × 10⁻¹² square degrees in a coordinate-space topology diagnostic. No coordinates were changed. Both runtime reports preserve one statistical coverage warning. [Machine-readable spatial audits](docs/spatial-quality.json)

The 2017 national polygon measures **209,005.97 km²**. The 2020 COD-AB national polygon measures **241,512.37 km²** by the same WGS84 ellipsoidal method. The areas present in only one outline are approximately 32,700.39 km² for COD-AB and 193.98 km² for geoBoundaries. Agreement between the two admitted layers therefore provides an internal consistency check only. The reviewed sources do not explain the geographic differences or establish an official land-area denominator. [Independent source comparison](docs/boundary-sources.md)

## Crosswalk and statistical integration

The private machine-readable assessment enumerates **168 unmatched source entries**. These are the five spatial features, 135 projection districts, 11 projection cities, 16 projection subregions and one WDI national population geography. It contains zero approved links and zero automatic ambiguous matches. Identity comparison stops at level and dated source definitions. It does not generate fuzzy candidates or claim there are no ambiguous names. The report retains original projection labels and parents, source identifiers where available, dates, checksums, method, status, reason and evidence URL. Country code UGA identifies the country, but does not establish which polygon surface its population estimate covers. Real join attempts for the national series and the published subregions were rejected. [Assessment generator](maintainer/verify_geo.py)

The independent private census crosswalk has 13,521 styled rows. APAA contributes 9,456 separately reported census residents, with no lower-level rows in Table1. Its legal status, official code and any assignment to Amuru or Adjumani remain unresolved. The census analysis uses 17 subregions while the projection tables publish 16 and list Kampala separately. Differences between styled row counts and published administrative counts remain open. Census datasets, district/city boundaries and real district densities remain deferred. [Census evidence and reconciliation](docs/ubos.md)

## Public interfaces and statistical safeguards

| Interface | Contract |
| --- | --- |
| `list_datasets`, `search`, `info`, `versions`, `download` | Same registry, pinned releases and verified cache for both data types. Existing statistical loading, combination and aggregation continue to work. |
| `load_geo` | Returns a GeoDataFrame after full-release validation. Filters by exact provider ID, unambiguous source name and verified level. Keeps release and filters in attrs. |
| `validate`, `quality_report`, `validate_geo_frame` | Structured spatial findings, original extent, counts, versions and hashes. Shared edges and islands are valid. Unexpected interior overlap, missing/invalid geometry and duplicate features fail validation. |
| `transform_crs`, `area_km2`, `distance_km`, `representative_points`, `locate_point` | Explicit reprojection, ellipsoidal polygon area, straight-line geodesic distance, on-surface labels and all covering features at a point. |
| `join_geo`, `GeoCrosswalk`, `GeoJoinError` | One-to-one release-paired correspondence, single year, level and compatible geographic periods. Projections require one sex. Strict failures expose unmatched or ambiguous identifiers. Eligible partial outer joins keep every feature and observation. |
| `population_density` | On a completely matched persons layer, divide population by geodesic polygon km². Holes subtract, multipart surfaces add, and source nulls propagate. |
| `export` | CSV for tables, WGS84 GeoJSON or GeoPackage for spatial results, plus a digest-bound sidecar with source versions, credits, vintage, CRS, selection and transformations. Public-distribution export is WDI-only. |

GeoPandas, Shapely, PyProj and Pyogrio are in the optional geo extra. Raster libraries and a plotting backend are unnecessary for core operations. Ordinary pandas/GeoPandas edits and file writes can bypass UGData's checks and provenance handling. The executable choropleth example uses explicitly synthetic geographic and statistical releases. The real examples load and plot the four regions without assigning population. [Guide](docs/geospatial.md) · [Synthetic join and density example](examples/synthetic_choropleth.py)

## Recovery, security and historical identity

The format-1 archive still enforces 64 MiB per archive, 8 MiB per object, 2 MiB per manifest, 512 objects and a 128 KiB central directory. Both admitted spatial files fit. The importer verifies exact object names, lengths, hashes and full release manifests against the trusted local catalog before installation. A modified spatial vintage is rejected. Dev4 omits the optional spatial field when authenticating historical tabular records, preserving the genuine dev3 archive. Older manifests absent from the installed catalog still require the matching trusted wheel. Private archives and raw provider files are excluded from distribution. [Snapshot guide](docs/snapshots.md)

Runtime downloads remain size-limited HTTPS requests to reviewed hosts with bounded retries and timeouts. Redirects are rejected. Spatial loaders parse vetted local bytes and have no remote GDAL or external CRS-reference path. They reject linked CRS declarations, malformed rings, excessive file size and unexpected schema. Exports stage locally, use exclusive publication and refuse to overwrite. The separate research inspection followed HDX's public storage redirect after checking its HTTPS hostname. It did not expand the runtime allowlist.

A Windows concurrency test failed when a cache reader opened a digest-named object during another writer's rename. Synthetic contention reproduced the transient access denial. Verification now retries opening the object briefly on Windows, preserves permanent errors, and validates the winning object's checksum. All 400 follow-up contention rounds passed. Ruff's optional security rules flagged one existing urllib request (S310). Manual inspection confirmed HTTPS scheme, host, port, credential, fragment and path checks immediately before that request and explicit redirect rejection. The regular lint suite passed. The installed GEO environment's ten PyPI dependencies had zero reported advisories in pip-audit. The unpublished UGData distribution was skipped by the advisory service. This check does not independently audit bundled native GDAL, GEOS or PROJ code.

## Packaging and distribution inspection

Both distributions were built from the checkout with PEP 517 build isolation. The wheel contains 27 files and occupies 70,260 bytes (SHA-256 `30254e7b43b108edd54f94c00aa5c8fe29f37e41ffc5f9f6569a8a23d1d829ba`). The sdist contains 72 regular files and occupies 120,259 bytes (SHA-256 `4ef56360ef360efb729a4a5c46ee5e23fcd838c3cc6118cc9592cf97b141ee35`). Archive inspection checked member paths, forbidden artifact types, the two reviewed catalogs, checkout-specific paths and credential patterns. The inspection passed. The wheel includes Python code, typed-package markers, reviewed manifests and licensing metadata. It contains zero raw spatial or statistical datasets.

Separate Windows interpreters installed the standard wheel and its geo extra from wheels. Dependency consistency checks passed for the five base distributions and eleven geo distributions. With all four GIS imports unavailable, the base wheel discovered 29 releases and loaded the 66-row pinned national population series. With GIS installed, importing UGData and discovering releases still left all four GIS modules unloaded. The existing local development environment's editable metadata was also refreshed from dev3 to dev4.

Wheel-only resolution covered CPython 3.10 through 3.15 on Windows x64 and Linux x86-64 (manylinux 2.28). Apple Silicon resolved 3.10–3.12 at the resolver's default macOS deployment target. At that target 3.13–3.15 had no matching PyProj wheel. All three resolved with macOS 14 as the target. These are dependency resolutions. Native macOS and hosted execution remain unverified. Offline CI retains the existing OS/Python matrix and adds a separate 3.12 GIS job for Windows, Ubuntu and macOS. Neither job needs private files or credentials.

## Windows execution and measurements

On Windows with CPython 3.12.10, the final offline GIS suite passed **153 tests in 15.59 s**. The base suite passed **123 tests in 13.07 s**, with one GIS module skipped. The separate live suite passed **29 tests**, comprising all 27 statistical releases and both geoBoundaries releases. An earlier full live run took 52.91 s and the post-cache-fix run took 388.81 s. These include remote I/O and depend on publisher and host conditions. Ruff's final no-cache checks passed lint and verified formatting for 58 files.

The benchmark host was an Intel Core i5-5300U at 2.30 GHz with 8,458,973,184 bytes of physical RAM. These are single-run wall-clock and peak process measurements on the development laptop. They include other host activity. The geospatial wheel environment installed GeoPandas 1.2.1, Shapely 2.2.0, PyProj 3.8.0 and Pyogrio 0.13.0, with GDAL 3.12.4, GEOS 3.14.1 and PROJ 9.8.1. On Windows the UGData installation occupied 239,570 distribution-file bytes excluding bytecode. The six additional distributions for GIS, including certifi and packaging, occupied **105,863,465 bytes (101.0 MiB)** by the same file accounting.

| Operation on the installed Windows wheel | Measurement |
| --- | ---: |
| National cold private recovery, parsing and validation | 1.890 s |
| Four-region cold private recovery, parsing and validation | 1.047 s |
| Standalone national / regional geometry audit | 0.062 / 0.286 s |
| Spatial archive backup plus isolated restore | 0.780 s, 3,384,242 archive bytes |
| One-to-one synthetic join, 1,000 features and 1,000 statistical rows | 0.183 s |
| Peak process working set including density, exports and private assessment | 153.9 MiB |
| Original dev3 archive restore | 0.561 s, 2,948,670 archive bytes |
| Cold statistical recovery and loading of all 27 releases | 2.574 s |
| All 27 warm statistical quality reports | 3.009 s |
| Peak working set of the base acceptance process | 97.5 MiB |

The installed base acceptance verified original artifact digests, all row/populated totals, inclusive filters, comparison keys and single-level aggregation. The GIS acceptance measured positive synthetic densities, preserved nulls in regression fixtures, checked on-surface points and exported real filtered features. Both plots rendered using a non-interactive Matplotlib backend. A separate local test exported the attributed WDI comparison and restored a WDI-only archive with 26 objects. All raw snapshots and machine-specific benchmark outputs remain private. [Windows measurements](.work/phase4-windows/measurements.json) · [Private unmatched-record assessment](.work/phase4-windows/crosswalk-assessment.csv)

## Ubuntu WSL execution and recovery

A separate Linux base installation used only local wheels, confirmed GeoPandas was absent and passed the dependency consistency check. Its offline suite passed **122 tests in 13.21 s**. The two skips were the GIS module and the Windows-only sharing test. This base wheel restored the genuine Phase 3 archive in 0.143 s, recovered and loaded all 27 statistical releases in 0.579 s, and audited all 27 in 1.340 s. Peak resident memory was 102.3 MiB. The base environment used a project-local directory after a temporary interpreter path proved unavailable.

The Linux wheel ran under Ubuntu WSL and CPython 3.12.3 on the same physical laptop. The geo-enabled offline suite passed **152 tests in 107.56 s** and skipped the Windows sharing-mode test. Independent live integration against both geographic endpoints passed **2 tests in 26.66 s**. The 27 live statistical checks in this phase ran on Windows. Linux `pip check` reported no broken GIS requirements.

Linux restored the Windows-generated spatial archive, authenticated the original dev3 statistical backup into the same isolated store, and recovered the five original geometries and both real statistical join attempts offline. The two platforms obtained the same feature identifiers, counts, warnings and polygon areas to the reported precision. The final direct Linux verification command exited successfully. An earlier temporary shell wrapper returned an error after printing its measurements, so its exit status was excluded from acceptance.

| Operation on the installed Ubuntu WSL geo wheel | Measurement |
| --- | ---: |
| National / regional cold loading and validation | 0.387 / 0.491 s |
| Standalone national / regional geometry audit | 0.031 / 0.080 s |
| Restore Windows spatial archive | 0.132 s |
| One-to-one synthetic join of 1,000 features | 0.038 s |
| Peak process resident memory | 170.1 MiB |
| Installed UGData distribution files excluding bytecode | 239,555 bytes |

The macOS wheel-resolution checks did not execute GIS code. A second physical computer and hosted runners were unavailable for execution. Cross-platform evidence here is Windows and Ubuntu WSL on one host. [Linux measurements](.work/phase4-linux/measurements.json)

## Review boundary and recommended next work

1. Seek a UBOS-supported boundary vintage, code list, city treatment and source-specific crosswalk for the census and projection release. Obtain evidence for APAA separately. Carry unresolved records forward explicitly.
2. Before admitting COD-AB districts, review a bounded Uganda-only derivation or other single-file source, independently evaluate feature topology and coverage, and retain the licensing and processing history. Resolve the national coverage difference before choosing a population-area denominator.
3. Execute the prepared native macOS and hosted matrix when authorized. Validate restoration on a second physical machine and recheck upstream availability and native-library advisories before any public release decision.

Phase 4 remains in local review. The project has a local Phase 3 checkpoint and a Phase 4 working tree. The WDI-only asset remains a proposed distribution route. No release asset, dataset upload, remote push, PyPI publication or hosted service activation occurred.
