# Phase 5 release hardening review

**Assessment on 6 December 2026.** UGData 0.1.0.dev5 is suitable for local beta review. Public recovery of historical WDI data remains the main release blocker. A real archive must receive authorization, be published with attribution, be pinned in a trusted catalog and pass a fresh-install retrieval check. Existing users with authenticated private backups can reproduce all 29 releases offline. The catalog, original values and geometry coordinates remain pinned. [Release checklist and audit](docs/release-audit.md)

## Baseline and checkpoint

The Phase 4 baseline passed 153 GIS-enabled offline tests on Windows in 92.15 seconds. Ubuntu under WSL passed 152 in 92.49 seconds with one Windows-only skip. Baseline Ruff lint and format checks passed for 58 files. These reproduce the earlier totals with different wall-clock times. The prior report's Windows live results and earlier package measurements were treated as historical evidence and checked separately for this review.

Local checkpoint `8c461a27d6ca512a7aa0e44aa009083c6895abe6` records Phase 4 using the existing repository checkpoint identity, `Codex <codex@localhost>`. The checkout had no configured remote. The subsequent changes and this report comprise the local Phase 5 working tree.

## Independent audit and fixes

The review traced every installed module, the two packaged catalogs, source acquisition, private retention, both workflows and packaging. Three failures mattered directly to reproducibility. Candidate acquisition could retain changed bytes before approval. A verified pathname could be reopened after replacement, separating the checksum from the parser input. An unrepresentable WDI integer could round silently into a different observation. The changes stage new candidates separately, bind parser input to the reviewed digest and reject silent numeric loss. Original observations were compared against decoded source values after the fixes. [Per-module evidence and severity](docs/release-audit.md) · [Statistical audit](docs/statistical-audit.md)

Other fixes cover unsafe filesystem entries, concurrent cache publication, export failures and formula interpretation, incomplete match status, invalid geographic metadata and a mismatch between projected table years and release coverage. Synthetic tests exercise storage failures, multiple processes, concurrent exporters, invalid archives, malformed metadata, optional dependency absence and source revisions. The registry trusts explicitly supplied adapters and custom records. The public catalog trusts package-installed metadata. Security guarantees assume user-controlled installation and storage directories.

## Fresh installations, updates and public APIs

| Task | Interface and behavior |
| --- | --- |
| Discover and inspect | `list_datasets`, `search`, `info` and `versions` work offline. Each release records its own source, terms, acquisition date, publisher update date where supplied, version and digest. |
| Select and install data | `download`, `load` and `load_geo` accept an explicit version. `check_updates(id, current_version=...)` reports installed-catalog choices and verified working-cache hits. `update(id, version=...)` materializes a reviewed version alongside older digests. |
| Manage local copies | `cache_report` inventories working and retained storage. `recover_cache` repairs a selected working copy using verified private retention. `remove_cached` requests explicit deletion, with an additional opt-in for shared digests. Interrupted writes can leave staging files for manual inspection. |
| Analyze data | `validate`, `quality_report`, `combine`, `aggregate_projections`, spatial measurements, `join_geo` and `population_density` retain their release-specific contracts. |
| Export and back up | `export` supports CSV, GeoJSON and GeoPackage with digest-bound sidecars. `snapshots.backup` and `snapshots.restore` produce and authenticate bounded format-1 archives. |

On a cache miss, the loader tries private retention. Offline mode ends there. Online WDI requests use a preassigned public archive when present. Download size is bounded at 64 MiB for archives and 8 MiB for publisher objects. The GitHub transport accepts the numeric asset API endpoint with at most one validated redirect to the designated HTTPS CDN. It verifies the whole archive, release membership, full manifests and per-object digests before installation. The packaged asset list is empty. In this release all 29 IDs therefore depend on their direct source or locally retained bytes on first use. [Update and availability policy](docs/updates.md) · [GitHub asset API](https://docs.github.com/en/rest/releases/assets#get-a-release-asset)

A private simulation restored the actual 26 WDI pins from the old statistical backup, produced an attributed 526,360-byte WDI-only format-1 file and served it to the installed public client through a local transport. Starting with empty working and retained directories, one simulated retrieval installed all 26 releases. All 1,716 WDI rows subsequently loaded offline. No network connection was permitted during the simulation. Synthetic tests separately exercise unavailable assets, changed bytes, missing version identities sharing a digest, changed upstream responses, isolation of older releases and refusal of private sources. The maintainer upstream check is explicit. New catalog versions are delivered through trusted software releases. Independent catalog signing and remote discovery are deferred. [Snapshot policy](docs/snapshots.md)

## Statistical and geographic integrity

The two release catalogs and both checked-in quality inventories match the Phase 4 checkpoint. All 27 statistical sources match their original checksums and retain 14,352 rows, 13,934 populated values and 418 nulls. UBOS contributes 12,636 rows and WDI contributes 1,716. The complete source comparison checked each original observation and key, separate null patterns, and all published sex-component and subregional relationships. The installed package reproduced a 26-year three-indicator comparison, one selected Kampala female projection and six single-category annual aggregates. Mixing area levels or sex categories is rejected by the safeguarded API. Unrestricted pandas operations remain the researcher's responsibility. [Statistical evidence](docs/statistical-audit.md)

The 2017 historical spatial releases retain one national and four regional features with their original coordinates and coverage warnings. Their source files contain 1,612,421 and 1,765,473 bytes respectively. The recovered national polygon measures 209,005.97 km² by the WGS84 ellipsoidal method. The previously inspected 2020 COD-AB comparison measures 241,512.37 km². The coverage difference remains unexplained. Neither measurement establishes official land area. The real alignment assessment records 168 unmatched records and zero approved links. Both attempted real joins failed as required. A synthetic 1,000-feature one-to-one join and density calculation succeeded. APAA's 9,456 separately reported residents and unresolved legal administrative status remain documented. [Geographic research](docs/boundary-sources.md) · [UBOS hierarchy](docs/ubos.md)

## Archive and export portability

Clean Windows installs restored the actual 2,948,670-byte Phase 3 statistical archive and 3,384,242-byte Phase 4 geographic archive. Clean working directories were populated offline. Unknown archive versions, changed licenses, invalid paths, missing objects and corrupted data fail validation. A historical record absent from a future software catalog requires its original trusted wheel or a separately authenticated compatible catalog. An archive cannot enroll its own manifests.

Windows publishes completed files by exclusive rename. POSIX uses hard links and can fall back to an exclusive native rename on Linux or macOS. Unit tests exercise concurrent writers, existing destinations, unavailable primitives and a failure after sidecar publication. A surviving complete sidecar is reported through `PartialExportError`. Two separate filesystem names can become visible at different times. CSV defaults to rejecting formula-like strings and headers. An explicit preservation mode retains literal text for programmatic consumers. Real attribution, units, filters, CRS, methods and file digests accompany the supported exports. UBOS and the two ODbL geographic releases remain direct-source/private-backup only under UGData's distribution policy. [Export semantics](docs/exports.md) · [Provider-specific rights](docs/snapshots.md)

## Security and release engineering

On December 6, pip-audit 2.10.1 checked the clean Windows GIS environment via its explicit site-packages path. The JSON inventory contained ten third-party runtime distributions covering the base and GIS dependency sets, with zero known Python-package vulnerabilities. The local unpublished UGData distribution was skipped. The tool emitted an interpreter-selection warning. Its returned distribution names and versions were checked against the installed environment. Ruff's security review classified two allowlisted HTTPS requests, two pinned-workbook XML reads, one benchmark subprocess and 27 maintainer acceptance assertions. The package inspection scanned release members for private objects, local checkout paths, credential patterns and unwanted binaries. These checks have finite coverage.

The GIS wheels expose GDAL 3.12.4, GEOS 3.14.1 and PROJ 9.8.1. NVD returned seven version-range matches for GDAL. The HDF4, HDF4Image and netCDF readers implicated by those advisories were absent from the inspected Windows and Linux builds. UGData opens verified GeoJSON with its bounded parser and uses the explicit local GPKG writer. The GEOS and PROJ product queries returned zero matches. Other bundled native components and different wheel builds still require review. [Advisories, versions, dates and driver evidence](docs/native-audit.md)

A separate pip-audit scan of the installed Ubuntu WSL site-packages directory included 15 third-party packages, covering the Linux runtime, pip and pytest tooling. It reported zero known advisories and skipped the unpublished project itself. These Python results use the PyPI advisory service. [Windows audit inventory](.work/phase5-pip-audit.json) · [WSL audit inventory](.work/phase5-linux-pip-audit.json)

The CI matrix separates base and optional GIS jobs, creates an isolated virtual environment per job and uses read-only repository permissions and commit-pinned external actions. The explicit GIS import step fails on a broken optional install. Required checks propagate failure. Upstream comparison has a separate manual workflow. The wheel-only dependency resolution passed all 18 targets across CPython 3.10–3.15 on Windows x64, manylinux 2.28 x86-64 and macOS 14 arm64. Runtime checks in this review used CPython 3.12.10 on Windows and 3.12.3 on Ubuntu WSL. Native macOS, a second physical machine and hosted execution remain outstanding.

The package declares Python 3.10+, pandas as its only direct core dependency, separate development and GIS extras, the MIT software license, a typed-package marker and the existing group author. The repository has no reviewed public project URL or individual maintainer contact to package. The official PyPI JSON endpoint returned HTTP 404 on December 6, 2026. A missing listing leaves registration eligibility unresolved. [PyPI project metadata](https://pypi.org/pypi/ugdata/json) · [PyPI naming documentation](https://docs.pypi.org/)

## Executed tests and coverage

| Final offline suite | Passed | Skipped | Pytest time |
| --- | ---: | ---: | ---: |
| Windows, base | 170 | 5 | 48.27 s |
| Windows, GIS with branch coverage | 208 | 2 | 47.34 s |
| Ubuntu WSL, base wheel | 171 | 4 | 35.44 s |
| Ubuntu WSL, GIS wheel | 209 | 1 | 62.06 s |

The two Windows GIS skips cover creation of symbolic links without the required account privilege and POSIX exclusive rename. WSL ran those tests and skipped Windows sharing semantics. Base installations additionally skipped two GIS modules and the GeoPackage-only case. Fixtures redirect the archive and working cache to per-test temporary directories and block ordinary network connections. No private artifacts or credentials are required by the offline suite.

Separate live suites passed all 29 checks on Windows in 73.48 s and all 29 on Ubuntu WSL in 51.98 s, with empty caches and private stores. These compare publisher rows or feature coordinates with a subsequent offline load. Live times include networking, source validation and parsing. All performance timings below exclude network transfers.

Coverage.py measured 1,679 of 1,883 executable runtime statements (89.17%) and 527 of 672 branch destinations (78.42%), or **86.34% combined**. The scope is the installed-library source exercised by the Windows offline suite. It excludes maintainer scripts, child interpreter execution, WSL and live tests. Lower measured areas include POSIX publication, statistical finding generation and partial geographic joins. WSL separately executed the exclusive-rename fallback and symlink tests. Native Darwin behavior, unusual filesystem faults and some validation failure paths remain unmeasured. Deterministic boundary and fault fixtures were used for the confirmed defects.

An early base-only run failed at collection because a GIS test imported a fixture from a skipped module. Moving the dependency check before the fixture import fixed collection. An early synthetic public-release test used inconsistent publisher update dates. Correcting the fixture made it exercise the production date check. The frozen release records needed no correction. Standard Ruff lint and formatting checks passed. The release-catalog and quality-report diff against the checkpoint is empty.

An initial generic macOS wheel target did not resolve PyProj on some newer Python versions. The successful macOS checks explicitly target arm64 macOS 14 minimum. Older macOS deployment targets remain unverified. WSL printed a systemd user-session startup warning during one installation. The installer, subsequent dependency checks and both Python test processes completed successfully. Advisory and benchmark verification used independent installed package inventories.

## Build, installation and archive inspection

| Artifact from the final local build | Size | Files | SHA-256 |
| --- | ---: | ---: | --- |
| Python 3 wheel | 78,880 bytes | 30 | `865e5ef9ca8e731acf673138b126fc91e6697ff5da07b73bd2431e039421543f` |
| Source distribution | 149,944 bytes | 87 | `f73ee326d89db1a0811d3e81769c1e6134dbcd01bddc4ef61dad7ed655363944` |

Both builds ran with `SOURCE_DATE_EPOCH=1796494585`. The repeat wheel matched byte for byte. The repeat source archive digest was `83082f61f34d19cbd50775f327ed7fc8b66abfc5e16c23278e92a1a4ddf661fe`. The ordered member list, payload digests, modes, ownership fields and link targets matched. The gzip header timestamp and 16 tar member timestamps differed. Retain and checksum a particular source archive when byte-identical transfer matters.

A clean Windows base environment installed from the source distribution and passed dependency checks. It discovered 29 datasets with no GeoPandas, Shapely, PyProj or Pyogrio installed. A separate clean GIS environment installed from the wheel, passed its dependency check, validated both real layers, recovered both archives and exported with provenance. Both installed Linux wheel environments also passed `pip check`. Archive inspection found the reviewed manifests, typing marker and license. Package checks excluded restricted raw artifacts, caches, private backups, binaries, checkout paths and supported credential signatures. Source-only documentation and maintainer tools are included in the sdist. Public project URLs and links suitable for the rendered PyPI description still depend on an authorized public project location. [Local distribution artifacts](dist/)

## Repeatable performance measurements

Measurements used an Intel Core i5-5300U laptop with 8,458,973,184 bytes of physical RAM. Each release was measured in three fresh interpreter processes per platform. Timed loads used the original verified artifacts in an isolated retained directory. Cold means an empty UGData working cache. Warm loads still check digests and parse the source. OS page caches, background work and antivirus scheduling were uncontrolled. The WSL interpreter and installed packages were on the Windows-mounted workspace. This matters particularly for cold imports. The measurements characterize this host and workload.

Values are median (minimum–maximum) in seconds unless marked otherwise. The final column gives the median of the three comparable dev4 runs on Windows and WSL respectively. [Benchmark harness](maintainer/benchmarks.py) · [Windows measurements](.work/phase5-windows-bench.json) · [Ubuntu WSL measurements](.work/phase5-linux-bench.json)

| Operation | Windows dev5 | Ubuntu WSL dev5 | Dev4 Windows / WSL |
| --- | ---: | ---: | ---: |
| Import UGData | 2.075 (1.922–3.455) | 11.722 (7.599–12.945) | 2.368 / 32.556 |
| Discover 29 datasets (µs) | 34.9 (31.5–63.9) | 30.9 (28.8–60.3) | 48.0 / 58.6 |
| Load 27 statistical releases, empty working cache | 3.143 (2.891–3.788) | 2.064 (1.625–2.978) | 2.804 / 0.523 |
| Load 27 statistical releases, populated cache | 1.197 (1.052–1.270) | 0.538 (0.517–0.730) | 0.907 / 0.365 |
| Audit 27 statistical releases | 3.432 (3.096–3.918) | 1.402 (1.357–3.151) | 3.330 / 1.110 |
| National polygon, cold | 1.867 (1.308–2.178) | 2.128 (2.120–2.715) | 2.594 / 3.359 |
| Regional polygons, cold | 1.635 (1.170–1.754) | 0.706 (0.538–0.715) | 1.335 / 0.357 |
| National polygon, warm | 0.754 (0.712–1.114) | 0.257 (0.252–0.324) | 0.649 / 0.262 |
| Regional polygons, warm | 1.157 (0.823–1.482) | 0.448 (0.438–0.536) | 1.093 / 0.389 |
| Validate loaded national geometry | 0.080 (0.077–0.103) | 0.026 (0.024–0.027) | 0.064 / 0.023 |
| Validate loaded regional geometries | 0.182 (0.131–0.290) | 0.068 (0.066–0.078) | 0.151 / 0.067 |
| Join 1,000 synthetic features | 0.082 (0.072–0.142) | 0.047 (0.045–0.073) | 0.115 / 0.042 |
| Export CSV and sidecar | 0.045 (0.029–0.091) | 0.026 (0.026–0.027) | 0.029 / 0.027 |
| Export regional GeoJSON and sidecar | 0.370 (0.288–0.578) | 0.234 (0.220–0.266) | 0.595 / 0.235 |
| Export regional GeoPackage and sidecar | 0.803 (0.409–5.751) | 1.148 (1.115–1.457) | 0.741 / 4.958 |
| Back up all releases | 0.154 (0.139–0.191) | 0.083 (0.075–0.095) | 0.134 / 0.075 |
| Restore all releases | 0.617 (0.377–0.787) | 0.088 (0.082–0.109) | 1.163 / 0.076 |
| Peak through statistical stages (MiB) | 98.0 (97.8–98.1) | 103.1 (102.9–109.8) | 97.8 / 102.9 |
| Peak through full workflow (MiB) | 119.9 (119.2–120.1) | 141.6 (141.1–142.3) | 119.8 / 141.3 |

The dev5 installed UGData files occupied **266,358 bytes** on Windows and **267,378 bytes** on WSL. The base dependency closures, including UGData, occupied 82,219,659 and 97,539,434 bytes. Adding GIS required a further 105,863,465 bytes on Windows and 151,183,273 bytes on WSL. These are logical distribution-file sizes excluding bytecode. The private 29-release archive occupied 6,332,753 bytes. Peak process memory for the separate Windows GIS acceptance workflow, which also constructed densities and an unmatched-record assessment, reached 158.4 MiB.

Cold statistical loading increased most on WSL. The cache now synchronizes each staged object before publication. A separate five-run test writing 27 synthetic files totaling 2,804,714 bytes on the WSL temp volume measured 0.844 s median with per-file synchronization (0.776–1.406 s) and 0.023 s with flush only (0.017–0.049 s). A seven-run Windows comparison on the actual statistical bytes measured 0.026 s median for the authenticated parser read and 0.010 s for a plain read. These isolate two costs. The remaining end-to-end variation cannot be attributed to a single change with these samples. Both integrity checks remain enabled. The original Phase 4 single-run Windows acceptance measured 2.574 s for cold statistical recovery and 3.009 s for all 27 quality reports. Its GIS process peaked at 153.9 MiB. [Phase 4 measurements](PHASE4_REPORT.md)

A separate Windows transport timing fetched one normal response per provider, with one attempt, no statistical parsing or GIS imports, and subsequent SHA-256 verification. The WDI population release transferred 12,953 bytes in 1.261 s, UBOS projections 2,419,054 bytes in 5.344 s, and the national boundary 1,612,421 bytes in 3.568 s. These are individual observations of DNS/TLS, server response, transfer and local buffering. They do not predict future publisher latency.

## Review decision and next phase

The audit has closed the identified high-severity integrity defects for the reviewed configurations. A first public beta promising reproducible historical WDI downloads still depends on one external deliverable and its independent verification. The recommended next step is an authorized release rehearsal using the attributed WDI archive, its numeric asset identity and reviewed digest, a clean installation, a network-failure test, and native macOS and hosted CI runs. A public repository location and working documentation links should be confirmed before publishing package metadata. Retain a compatible wheel and backup for each historical release.

UBOS and geographic asset publication require separate rights decisions. District geometries, official administrative IDs, APAA classification, statistical crosswalks, real density maps and independent catalog distribution remain deferred. The local Phase 5 review concludes here. The Git checkpoint, built packages, private archives and simulations stayed local.
