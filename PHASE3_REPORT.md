# UGData Phase 3 review

## Baseline and checkpoint

Phase 2 entered review as a dirty working tree on `master` with Phase 1 at HEAD. Local checkpoint `d503abee058078a77a65da0c1ca6c5cdf0bad1ac` records the Phase 2 source, tests, acquisition tools, manifests and documentation. Git had no configured user identity. Codex recorded the checkpoint as `Codex <codex@localhost>`, the same agent identity used for the Phase 1 checkpoint, with a commit-scoped override. The private retained directory contained 27 objects totalling 2,804,714 bytes.

The Windows baseline passed 73 offline tests in 46.66 seconds and all 27 live tests in 148.42 seconds. Ruff passed lint and formatting for all 30 Python files. A fresh Phase 2 wheel recovery reproduced 14,352 rows and 13,934 non-null measurements. The earlier report's dataset, null and test counts matched. The baseline had no portable index with dataset terms, and some detailed counts and units available in the source manifests were absent from the public metadata model.

## Architecture and public API

The existing registry, digest-addressed cache, publisher adapters and pandas loaders remain the normal entry points. `load` now accepts inclusive year filters and exact UBOS place, level, parent and sex labels. Source metadata and digest identify the full release. The returned frame records its selection. Cached retrieval and local archive recovery skip HTTPS transport construction.

`combine` aligns independently pinned WDI national series by country code and published year with one-to-one merge validation. It preserves nulls, standardised units and a release record for every value column. Inner and outer joins operate on source keys. School-year enrolment and ordinary WDI reporting years have distinct year conventions. `validate` and `quality_report` return a structured full-release result. [Working examples](docs/analysis.md) · [Quality API](docs/quality.md)

## Inventory and quality findings

The catalog contains 26 World Bank national indicators and one UBOS projections table. The WDI snapshots have 1,716 annual rows, 1,298 populated values and 418 explicit nulls. The projections have 12,636 populated rows. The combined inventory has 14,352 rows, 13,934 populated and 418 missing. Each release has an individual audit, including its version, SHA-256, coverage, counts and findings. [Per-release JSON results](docs/quality-reports.json) · [Indicator catalog and licensing evidence](docs/catalog.md)

GDP and GDP per capita use current US dollars. GDP growth uses constant prices. Gross enrolment can exceed 100 percent. Unemployment is the modelled ILO series. The updated manifests preserve publisher labels alongside standardised descriptions, missing data, source providers and methodological limitations. Sector value added as a percentage of GDP now receives a statistical warning for an unusual value outside 0–100. WDI defines its numerator as output less intermediate consumption. [World Bank indicator definition](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NV.AGR.TOTL.ZS)

## Census geography and safe aggregation

In Table1 of the pinned subcounty workbook, APAA is a standalone district-styled row with 5,108 male and 4,348 female residents and no lower-level detail. Its 9,456 residents account for the lower-level shortfall. UBOS documents enumeration in the disputed Amuru–Adjumani area and states that the two district tables exclude Apaa. The row establishes how this workbook reports Apaa. Its legal jurisdiction and an official row-to-code correspondence remain unresolved. [UBOS census presentation, page 8](https://www.ubos.org/wp-content/uploads/2024/06/National-Population-and-Housing-Census-2024-Dissemination-of-Preliminary-Results.pdf#page=8) · [Acholi census profile, Table 1](https://www.ubos.org/wp-content/uploads/publications/Acholi-Sub-Region-Census-2024-Profile.pdf#page=107)

The projections release contains 135 districts, 11 cities, and 16 subregions over 26 annual midyear dates. `aggregate_projections` requires one geographic level and one sex category from one release. The city and district totals describe the selected level only. Arbitrary pandas operations can still double-count observations. The census workbook stays deferred. [Geographic evidence, crosswalk and unresolved boundaries](docs/ubos.md)

## Recovery, rights and distribution

Format-1 private backups bind every included release to its digest, metadata, terms and attribution. Import checks the installed registry and all objects before installing any restored object. A local versioned archive is sufficient for reproducible offline loading after an upstream revision. [Backup, restore, limits and distribution options](docs/snapshots.md)

For an initial public distribution after authorisation, use a versioned WDI-only release asset with its digest and per-indicator attribution. All 26 WDI objects together occupy 385,660 raw bytes. Attribute original providers, including ITU for the telecommunications indicators. UBOS accounts for 2,419,054 raw bytes. It stays direct-source/private-recovery only under the UGData distribution policy. Obtain written clearance from UBOS for the proposed full mirror and commercial onward supply where applicable. The MIT software license grants no publisher data rights. [World Bank dataset terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [UBOS usage guidelines](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/)

## Verification and next review

All 27 checksums, versions, artifact sizes and observation counts match the Phase 2 checkpoint. The per-release audit found zero validation failures. Seven series have a combined 82 null years inside their populated extents, documented individually in the quality guide. The projections passed 4,212 sex-component checks and 1,248 subregion/year/sex checks.

The private workbook crosswalk covers 13,521 geographic rows including National. The associated machine-readable report compares all parent/child totals. Table1 has 312 county-style, 2,207 subcounty-style and 10,854 parish-style rows. Each level below district style sums to 45,895,961. Only APAA has a nonzero parent residual. The crosswalk keeps official codes blank and uses workbook-specific row identifiers. Its output and the input workbook are excluded from the distribution. [Research procedure and output paths](docs/ubos.md)

### Security and integrity

Publisher retrieval uses HTTPS, explicit hosts, verified TLS, refused redirects, finite request timeouts and bounded retries. Source parsing rejects duplicate JSON keys and nonstandard numeric constants. URL checks reject control characters. The local-copy and rehash paths enforce the built-in publisher size limit. Custom adapters preserve their existing extension contract. Verified writes use temporary files and atomic installation. Repeated and concurrent cache requests and corrupt cached files have regression coverage.

The ZIP reader accepts a versioned manifest and digest-named regular files only. It checks compressed/declared sizes, directory bounds and entry count, rejects duplicates and unsafe paths, and streams SHA-256 validation of all staged objects before installation. A repeated import verifies existing files. Synthetic tests exercise corruption, malformed manifests and archive paths. The retained directory and the installed release registry are trusted local inputs. [Snapshot format and trust assumptions](docs/snapshots.md)

The initial dependency audit flagged six distinct advisory IDs for the development environment's pip 25.0.1. Upgrading the workspace and clean wheel environments to pip 26.3 addressed those findings. A final pip-audit found zero known vulnerabilities across 14 indexed distributions. It skipped unpublished UGData itself. A filename and credential-pattern scan found no matching private keys, standard cloud or GitHub token patterns or private data paths in the intended source inventory.

### Windows execution and packages

Windows Python 3.12.10 passed **118 offline tests** in 8.89 seconds. This includes the 73 baseline tests. Ruff passed lint and formatting, and pip reported consistent installed requirements. The final live suite passed **27 of 27** in 51.47 seconds, using empty archives and fresh working caches. One intermediate run passed 22 and failed five WDI requests. A complete fresh retry passed in 15.49 seconds, and the subsequent dev3 run reproduced all pinned bytes. The intermediate failure's underlying network cause was not established.

Both distributions were built locally with isolated setuptools 84.2.1. The wheel is 56,875 bytes (SHA-256 `1181b0d962cd7c3e2ec00321878cfd00cd23c8233b89c1db7f9d6cc9e07ab540`). The source distribution is 92,413 bytes (SHA-256 `7c3497d744f75aca94553ceb88d4f8d614b5222be123d1ae0bfc7285c12047e9`).

The GitHub Actions configuration covers Python 3.10–3.15 on Windows, Ubuntu and macOS. Across these 18 targets, local binary-only `uv pip compile` resolved the runtime and development dependencies, including pandas 2.3.3 on Python 3.10 and pandas 3.1.2 on Python 3.15. Hosted execution remains pending. The ordinary tests isolate the cache and retained directory and reject outbound standard-library socket connections.

### Installed-wheel recovery and resource use

The Windows verifier imported dev3 from the clean venv's site-packages with Python isolated mode. Backup and restoration of all 27 objects took 2.285 seconds. The private format-1 transfer file was 2,948,670 bytes. Rehashing, recovery into a fresh working cache, and parsing every release took 2.366 seconds. Generating all 27 quality reports from that cache took 2.008 seconds. The complete Python process peaked at **97.3 MiB working set**. These are single local observations. A Phase 2 cold run in this session took 102.31 seconds under different machine load. The dev3 path avoids constructing HTTPS handlers on cache hits or local archive recovery. Machine load and filesystem caching preclude attributing the entire timing difference to that change.

The verifier reproduced 14,352 rows, including all 418 nulls. The 2000–2025 comparison returned 26 years, the 2030 female Kampala Capital City selection returned one observation and the 2030–2035 city aggregate returned six annual rows. Across all 66 WDI years, the maximum absolute deviation of urban plus rural population shares from 100 was 5.68 × 10⁻¹⁴ percentage points. The installed environments passed dependency consistency checks.

The wheel contained 23 files and the source distribution contained 60 files. Archive inspection matched package code, manifests, docs and tests in their respective archives to the checkout. Both archives excluded the private snapshots, full geographic crosswalk, raw source data and credentials. An independent clean wheel installation in Ubuntu 24.04.4 LTS under WSL, Python 3.12.3, passed **118 offline tests** in 3.43 seconds. WSL and Windows ran on the same physical laptop. Native macOS, other interpreter versions and a second physical computer remain untested.

The Ubuntu wheel imported the **same Windows-generated ZIP** into a fresh Linux temporary directory. Restore took 0.241 seconds, cold verification and loading took 1.218 seconds, and all 27 cached quality reports took 2.272 seconds. The verifier reproduced the same rows, nulls, comparison, selection and aggregation results. Peak process memory was 101.9 MiB. To repeat the transfer, run the installed Windows interpreter with `-I maintainer/verify_install.py --save-backup .work/phase3-private-transfer.zip`, then use the installed destination interpreter with `-I maintainer/verify_install.py --from-backup .work/phase3-private-transfer.zip` from the checkout.

The next phase should verify recovery on a second physical computer, obtain authorised hosted CI results, and request a version-matched UBOS geographic specification. Public data distribution needs a separate approval. If an approved WDI asset is published later, attach all notices and files to a draft, preserve the release digest, and enable release immutability before publication. Phase 3 changes remain in the local working tree for review. [GitHub release management](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
