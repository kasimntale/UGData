Release source: [`4a558fb3aad796ac1880943bd9c3a883a47f8a3b`](https://github.com/kasimntale/UGData/commit/4a558fb3aad796ac1880943bd9c3a883a47f8a3b).

UGData 0.1.0 is the first public stable version of UGData. It provides a Python interface to 29 reviewed Ugandan datasets, with
versioned metadata, checksums, attribution, statistical analysis, optional GIS
operations and reproducible offline recovery. Author and lead maintainer:
Ntale Kasim. The software is independent and is not an official product of UBOS,
the World Bank or the Government of Uganda.

## Installation

Use Python 3.10 or newer in a virtual environment:

```shell
python -m pip install ugdata
python -m pip install "ugdata[geo]"
```

[PyPI 0.1.0](https://pypi.org/project/ugdata/0.1.0/) Â·
[Documentation](https://kasimntale.github.io/UGData/) Â·
[Installation](https://kasimntale.github.io/UGData/installation.html) Â·
[Catalog](https://kasimntale.github.io/UGData/catalog.html)

## Statistical analysis and optional geography

Discover records and versions, retain source nulls, filter by year/geography,
compare compatible national indicators, and aggregate projections within a
single geographic level and demographic category. Exports carry checksum-bound
provenance. Optional GIS supports historical polygon loading and validation,
CRS conversion, geodesic measurements, feature selection and local exports.
Unsupported real statistical-to-spatial joins remain blocked.

[GitHub repository](https://github.com/kasimntale/UGData) ·
[API reference](https://kasimntale.github.io/UGData/api.html)

## Data and reproducibility

The catalog contains 27 statistical tables with 14,352 source rows, 13,934
populated values and 418 preserved nulls, and five features in two 2017 layers.
Empty-cache anonymous recovery of all 26 WDI releases uses the separately
published immutable WDI data archive. Its numeric asset ID is `845550762` and
SHA-256 is `1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`.
The WDI records retain 1,716 rows, 1,298 populated observations and 418 nulls.
UBOS projections and geographic data require their publisher or a compatible
private backup; they are not included as raw data in the distributions.

## Verification and limits

The release workflow requires explicit source/artifact approval, repeated
matching builds, tests, actual WDI recovery, strict documentation checks and
account-owner environment review before OIDC publication. Production installation,
data acceptance, current security checks and both cryptographic attestations
passed. Each production installation discovers all 29 datasets and recovers all
26 WDI releases anonymously. The installed GIS suite passed 218 tests, with two
platform skips. Exact results and limits are recorded in the [Phase 7C report](https://github.com/kasimntale/UGData/blob/main/PHASE7C_REPORT.md).
The earlier cross-platform matrix covers
Windows, Ubuntu and native Apple Silicon macOS on Python 3.10â€“3.15.

The polygons represent 2017. Current district/city boundaries and real
population-density mapping remain unsupported. The surface discrepancy and
APAA administrative classification remain unresolved. Preserve provenance and
source definitions; ordinary pandas/GeoPandas operations can bypass safeguards.
The native advisory assessment has the component/build limits documented in
the [native audit](https://kasimntale.github.io/UGData/native-audit.html).

MIT licenses the software. WDI data carry CC BY 4.0, World Bank Dataset Terms
and original-provider attribution, including ITU. UBOS and geographic rights
remain separate. No new redistribution permission is conferred.

## Exact release files

| File | SHA-256 |
| --- | --- |
| `ugdata-0.1.0-py3-none-any.whl` | `28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2` |
| `ugdata-0.1.0.tar.gz` | `c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046` |

The immutable distributions preserve the previously approved README, including
historical pending-publication wording. Later repository/site documentation
updates do not replace those artifacts. Changed package content requires a
distinct future version; do not overwrite or republish altered 0.1.0 files.
