# Acquisition, snapshots and recovery

## Four separate objects

| Object | Identity and lifetime |
| --- | --- |
| Live source | An official HTTPS query or CSV link. Successive requests can return different bytes. |
| Candidate | A local acquisition with a timestamp, publisher evidence, validated observations, actual digest and quality report. The observed digest fingerprints this acquisition. TLS and source review establish the provenance evidence available to UGData. |
| Reviewed version | A manifest binding a dataset ID and version to one full SHA-256 and a versioned table schema. Numeric coverage, units, definitions and provider attribution are specific to that release. |
| Local bytes | A disposable working cache and an independently backed-up, private digest-addressed archive. Either can hold the original bytes. |

The source checkout contains acquisition scripts. The installed wheel reads only reviewed manifests. Appending an approved version retains historical records. The last reviewed entry per ID becomes the default. `versions(id)` enumerates choices and `info(id, version)` returns provenance. Original Phase 1 population version selection and integer semantics are preserved.

## Load path

Resolve the selected manifest, verify the working cache, then try private retention. Offline misses raise before network access. For online misses use a catalog-assigned public WDI asset when available, otherwise use the release's publisher-specific HTTPS adapter. Publisher responses are limited to 8 MiB, with bounded retries and socket timeouts. A WDI snapshot has a 100-page and 8 MiB total limit. Multiple original pages are framed in an array. Single-page snapshots and CSV snapshots preserve the source bytes. Stage, flush, verify and publish exclusively. Concurrent misses may retrieve twice. The parser hashes the exact buffer it consumes. A corrupt working object raises for inspection and explicit recovery. [Update policy](updates.md) · [Storage guarantees](cache.md)

Read the selected format only after integrity verification. WDI validation checks source 2, country UG/UGA, indicator, annual dates, pagination, unique keys and numeric domain. Fractional and negative growth rates are preserved. Gross enrolment and subscriptions can exceed 100. Shares constrained by definition have separate bounds. UBOS CSV validation checks exact headers, the underlying report, unit, area types, June 30 dates, unique area/year/sex keys, integer range and component totals. The source supplies geographic labels. There is no administrative-code crosswalk.

## Retention decision

The load API verifies and parses the full source before applying a selection. Filters act on the release schema. Comparison uses an explicit one-to-one merge on the annual national country/year keys and retains a manifest per indicator. The quality API uses the same pinned retrieval path. The projections aggregation accepts a single release, geographic level and demographic category. [Research workflow and examples](analysis.md)

Local archives have no hosting or credential requirement and permit private historical recovery. Copy the archive and reviewed manifests to a second user-controlled location. Restore the archive via `UGDATA_SNAPSHOT_DIR`, select an empty cache and call `load(id, version, offline=True)`. A digest collision or reused version with different bytes must be rejected during review. Raw artifacts are excluded from Git, wheels and source distributions.

Small WDI objects could fit in wheels, but bundling would redistribute provider data with every code release. Downloadable immutable release assets could decouple code and data, with attribution and terms attached to each asset. Both require explicit publication authorization and renewed indicator-specific review. Official external links are useful fallback sources only while their bytes match. UBOS applies separate commercial reproduction conditions. No public mirror exists for these snapshots.

## Spatial releases

The same registry stores optional frozen spatial metadata and consults a separate reviewed boundary manifest. Hash verification precedes geometry parsing. A source-specific HTTPS adapter restricts boundary downloads to the reviewed host. GIS imports occur at operation time. The polygon parser reads local bounded GeoJSON, uses its reviewed properties and named CRS, and validates the complete layer before any filter. Pyogrio writes local GeoPackages. The loader never opens remote datasets through GDAL. Original geometry stays in the content-addressed cache.

Geographic joins use evidence connecting the exact release pair and checksum on both sides. The generic join retains unmatched features or observations on partial eligible crosswalks. Projection measures and source geography remain attached. A fully matched persons measure is required for density. [Geospatial API](geospatial.md)

## Update checks

The maintainer tool fetches live data separately, validates each complete table against its source observations, records the observed SHA-256 and writes a candidate and difference report. Stable series codes bind WDI identity. Some publisher display labels differ between metadata and the observations endpoint. Both labels are captured. A matching digest allows a byte-identical comparison even in a fresh environment. When the upstream bytes differ and a prior backup is absent, observation-level comparison is reported as unavailable.

A metadata change can matter even if every value is unchanged. Reports compare provider, license, rights notes, units, schema and upstream update date. For UBOS they also compare the usage-guidelines section fingerprint. Reviewers must read the current source terms and evaluate changes that automated checks cannot interpret. See [review instructions](../CONTRIBUTING.md).
