# Release audit for 0.1.0.dev5

The audit started from the local Phase 4 checkpoint `8c461a27d6ca512a7aa0e44aa009083c6895abe6`. It followed records from acquisition through approval, transport, storage, parsing, analysis and export. The 29 production pins are frozen. Severity reflects the effect on a researcher's published result, trust in retained data or ability to recover a release.

| Priority | Confirmed evidence | Disposition and verification |
| --- | --- | --- |
| Release blocker | A fresh user can lose access to a historical WDI release when a mutable publisher response changes. | Implemented and simulated a WDI-only pinned GitHub asset client. An actual authorized immutable release and clean public retrieval are still required for a historical-availability promise. |
| High | The maintainer candidate path could place previously unreviewed bytes in private retention. | Only an exact previously reviewed object with clear rights checks can replenish retention during acquisition. New and revised WDI and UBOS fixtures stay staged. |
| High | Hashing a path and later reopening it allowed a replacement between verification and parsing. | The table, spatial and quality paths authenticate the same bounded byte buffer passed to the parser. A replacement between steps fails integrity validation. |
| High | WDI integer-to-float conversion could silently round an integer, and an extreme JSON exponent could silently become zero or infinity. | Unrepresentable integers, overflow and nonzero underflow are rejected. Tests check the exact-integer boundary and distinguish genuine zero and null. |
| High | CSV string fields and headings could invoke spreadsheet formula interpretation on opening an export. | Default rejection, explicit literal-preservation option and recorded policy. Tests cover string and numeric values, quoting and line boundaries. |
| High | A validated join could later consume a modified invalid polygon, unsuitable source year or missing match status in density calculation. | Revalidate the current geometry, registered statistical period, integer year and complete match status. Preserve provenance of both measurements. The approved real crosswalk inventory remains empty. |
| Medium | Store operations followed unexpected filesystem object types and could race with concurrent publication. Cache inspection and recovery required manual file operations. | Regular-file validation, bounds on actual bytes, exclusive publication, winner verification, shared-digest checks and explicit repair from trusted private retention. Test separate processes, storage errors and long Unicode paths. |
| Medium | Export depended on hard links and a failed pair publication could obscure the remaining output. Some column names collided with spatial driver fields. | Exclusive native alternatives, immutable completed-file publication, explicit partial result, correct tabular class detection and noncolliding GeoPackage columns. Test competing writers and second-file failure. |
| Medium | Geographic release metadata could disagree with its schema, administrative level or vintage. An asset pin could contain malformed release identities. | Validate these contracts before use. Manifest regression tests exercise missing fields, conflicting vintages and malformed pairs. |
| Medium | Public-facing source restrictions and archive membership needed independent verification for a public asset. | Separate provider host lists, restricted CDN redirect, full-archive digest and exact membership under installed catalog authority. The private restore path still checks full records and objects. |

## Module and tooling review

| Files in the installed package | Contracts reviewed |
| --- | --- |
| `__init__`, `errors`, `catalog`, `registry`, `metadata` | Public calls and exceptions, typed marker, stable IDs, nested source records, default/explicit versions, declared fields and geographic definitions. The internal catalog is built once. A caller modifying its own registry must coordinate concurrent mutations. |
| `adapters`, `https`, `releases`, `updates` | Explicit local adapters, TLS and redirect handling, retry/body bounds, archive allowlist, error reporting and reviewed-version isolation. Caller-supplied adapters and registries are a trusted extension point. |
| `cache`, `publication`, `snapshots` | Digest keys, regular files, independent retained store, temp cleanup and crash boundaries, archive-size checks, trusted metadata comparison, multi-object retries. Directory ancestors and other processes with write access to the user's store are under the owner's control. |
| `worldbank`, `json_input`, `ubos`, `quality` | Pagination, exact counts, finite and nullable values, source IDs, CSV headers and encoding, numeric domains, geographic and demographic reconciliation. |
| `selection`, `comparison`, `geography` | Inclusive years, ambiguous area names, one-to-one comparisons, strict single-sex/single-level aggregation and stable geographic membership. Ordinary pandas operations and user edits can bypass safeguards. |
| `spatial`, `spatial_join`, `exports` | Optional imports, input complexity and permitted CRS references, geodesic measurements, zero approved crosswalk links, safe joins, provenance, CSV interpretation and publication of two files. |

Maintainer review covered acquisition, source comparisons, UBOS discovery, the digest-pinned census workbook reader, per-release reporting, benchmark execution, both installation verifiers, package configuration and both workflows. Coverage complements manual review of trust boundaries. A full Python process or a hostile administrator controlling the install or storage directory is outside the filesystem integrity model. [Statistical and maintainer audit](statistical-audit.md) · [Cache guarantees](cache.md) · [Export behavior](exports.md)

## Security tools and residual risk

Ruff's security rules reported 32 review sites in runtime code and maintainer tools. Two URL requests are restricted by validated HTTPS hosts and paths. Two XML calls read named members only after verification of the complete reviewed workbook on the same file handle. The 27 assertions belong to maintainer acceptance checks and run with assertions enabled. The benchmark subprocess uses the running interpreter, a fixed local script, argument vectors and no shell. The ordinary parser tests use synthetic local inputs. Live checks only request registered source data.

Native inspection identified seven GDAL version-range advisory matches. The affected reader drivers were absent in both inspected installations. Wheel selection, added plugins and changes to bundled libraries require rechecking. Dependency advisories and binary inspection cover different layers. [Native versions, advisories and sources](native-audit.md)

## Release decision checklist

| Class | Decision |
| --- | --- |
| Public historical WDI recovery verified in Phase 7 | The attributed immutable WDI-only archive is published as asset 845550762, with the reviewed SHA-256 and exact membership pinned. Anonymous empty-cache recovery and 26-release offline loading passed. Package-index publication remains separately gated. |
| Platform matrix verified in Phase 7 | Hosted Windows, Ubuntu and native Apple Silicon macOS base/GIS jobs passed on Python 3.10–3.15, along with packaging and strict documentation. See the Phase 7 report for exact versions, skips and corrected generator defects. Older macOS targets and Intel Macs remain unverified. |
| Acceptable beta limits with disclosure | Direct-source dependence for UBOS and the two geographic releases, compatible trusted wheels for archived records, shared filesystem and two-file export limits, partial native dependency inventory. |
| Deferred | Independent signed catalog distribution, UBOS district/census crosswalk, official land-area denominator, real choropleths and densities. |
| Requires separate authorization | Source visibility, the reviewed WDI data release and Pages were authorized in Phase 7. Package-index publisher registration and TestPyPI/PyPI uploads remain separately gated. UBOS and geographic raw-data mirroring remain excluded. |
