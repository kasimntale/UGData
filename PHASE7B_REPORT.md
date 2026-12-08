# Phase 7B: authorized TestPyPI publication

Verification date: 8 December 2026. **TestPyPI publication and Phase 7B acceptance
are complete.** Both approved distributions are available at
[UGData 0.1.0 on TestPyPI](https://test.pypi.org/project/ugdata/0.1.0/).
Production PyPI remains an explicit approval boundary; no production publisher
was registered and no production upload was attempted.

## Authorization and reviewed identity

The owner authorized TestPyPI publication of the exact reviewed UGData 0.1.0
artifacts, with the existing safeguards retained. Production PyPI publication
and production Trusted Publisher registration are outside this authorization.
No production-index write has been made.

- Repository: [kasimntale/UGData](https://github.com/kasimntale/UGData).
- Reviewed source: `4a558fb3aad796ac1880943bd9c3a883a47f8a3b`.
- Workflow dispatch ref: `main`, then at
  `88997e76c42862c7eb6db3c11f046725118c8642`. Its only change from the
  reviewed source is the Phase 7 report. The build explicitly checks out the
  reviewed source and uses that commit's timestamp.
- Version in project and distribution metadata: `0.1.0`.

| Distribution | Bytes | Approved and locally verified SHA-256 |
| --- | ---: | --- |
| `ugdata-0.1.0-py3-none-any.whl` | 79,042 | `28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2` |
| `ugdata-0.1.0.tar.gz` | 202,560 | `c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046` |

## Account-owner verification and safeguards

The owner confirmed successful TestPyPI login as `kcm256`, verified email,
enabled two-factor authentication, and successful registration of this pending
GitHub Trusted Publisher:

| Field | Confirmed value |
| --- | --- |
| Project | `ugdata` |
| GitHub owner | `kasimntale` |
| Repository | `UGData` |
| Workflow filename | `publish-package.yml` |
| Environment | `testpypi` |

This is explicit account-owner verification; the agent did not access the
owner's authenticated TestPyPI settings or request private credentials.

Authenticated GitHub reads verified both existing package environments retain
the required `kasimntale` reviewer and custom deployment policy admitting only
`main`. Existing self-review and administrator-bypass capabilities were not
changed; no bypass was used. The workflow and its pinned actions are unchanged.
Only the publish job has OIDC token-write permission. No permanent package-index
API token was created. Successful OIDC publication establishes that the registered
TestPyPI publisher accepted this workflow identity. The production action remains
conditional on target=pypi.

## Workflow execution

[Publication run 48003325892](https://github.com/kasimntale/UGData/actions/runs/48003325892)
was dispatched with exactly:

```text
target=testpypi
publish=true
approval=publish-testpypi-0.1.0
source_sha=4a558fb3aad796ac1880943bd9c3a883a47f8a3b
wheel_sha256=28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2
sdist_sha256=c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046
```

The build job succeeded on hosted Ubuntu 26.04.1 / CPython 3.12.16. Its logs
were read: 181 tests passed and four skipped; public WDI recovery, offline row
counts, package dependency checking, strict MkDocs, site checks, strict Twine,
repeated builds and both approved hash comparisons passed. Timestamp normalization
used `1796653449`. Exactly two distributions were staged in the seven-day Actions
artifact `16142581765` (280,143 compressed bytes).

GitHub first held the publish job for the required environment review. The owner
approved only `testpypi` through GitHub, and the API records `kasimntale` as its
approving reviewer. The approval gate was not bypassed. The publish job then
succeeded; its logs were read and show uploads to `https://test.pypi.org/legacy/`
with digital publish attestations. The production PyPI step was **skipped**.

TestPyPI's public version JSON reported exactly two unyanked files:

| File | Upload time (UTC) | Published digest |
| --- | --- | --- |
| Wheel | 2026-12-08 06:41:45.229952 | Approved wheel SHA-256 above |
| Source distribution | 2026-12-08 06:41:46.485622 | Approved sdist SHA-256 above |

Each file was downloaded independently through TestPyPI's Simple API with
`--require-hashes`, `--no-deps` and `--no-cache-dir`. Downloaded hashes matched
the approved values; downloaded bytes also matched the retained reviewed files
byte for byte. No rebuild with a different digest, replacement upload, skipped
upload error or altered source SHA was accepted. The attestations identify the
workflow execution; the explicit source checkout and reproducible digest checks
establish the reviewed package content. No independent cryptographic attestation
consumer verification is claimed here.

## Source, data and licensing integrity

Local inspection verified all runtime package members against the exact source
commit, including both catalog manifests and the trusted release pin. The sdist's
runtime files, documentation, project metadata, README and license also matched
that commit. The wheel contains 30 regular files; the sdist contains 133.
Neither contains UBOS or geographic raw datasets, private caches/archives,
raw statistical files or native GIS binaries. The catalog metadata is included.

The public GitHub API reports the WDI release immutable and asset `845550762`
present with 526,360 bytes and SHA-256
`1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`.
The hosted publication build recovered all 26 WDI releases and loaded 1,716
source rows offline. Independent installed-package recovery results follow below.

MIT applies to the software; WDI metadata and companion notices retain CC BY 4.0,
World Bank Dataset Terms and original-provider credits including ITU. UBOS and
geographic data retain their separate distribution limits. No dataset pin or
runtime source file has changed.

Anonymous downloads of both companion assets matched their immutable GitHub
digests and the exact reviewed local copies:

| Asset | Numeric ID | SHA-256 |
| --- | ---: | --- |
| `NOTICE.md` | 845555323 | `4ac7ecec4ccde28fcc4a0278d26bfc9f107770fcda98134c42502ec293be6be4` |
| `RELEASE.json` | 845555625 | `26e12737570277541c404765c162ba2e0153b8759c7ce1417aa4ef0152fb6aa7` |

The public notice has 26 individual release sections, all reviewed payload hashes,
World Bank terms/CC BY links and ITU attribution. Package MIT licensing was checked
in distribution metadata and the installed license file. These checks preserve
the existing rights review; they do not grant additional redistribution rights.

## Installation and post-publication acceptance

Three new Windows CPython 3.12.13 virtual environments disabled system site
packages. Each was verified to contain no UGData before the package download.
Dependencies were resolved explicitly from `https://pypi.org/simple/`, with pip
configuration isolated and environment overrides removed. UGData was selected
only from `https://test.pypi.org/simple/`, with dependencies disabled and the
individually approved file hash required. The downloaded local artifact was then
installed using `--no-index --no-deps --no-build-isolation`. No mixed
`--extra-index-url` resolver or fallback to a production UGData package was used.

| Environment | Published input | Dependency check | Installed version | Discovery |
| --- | --- | --- | --- | ---: |
| Base | Approved wheel | Passed | 0.1.0 | 29 |
| Optional GIS | Same wheel with `[geo]` | Passed | 0.1.0 | 29 |
| Source installation | Approved sdist | Passed | 0.1.0 | 29 |

All three imported UGData from their own site-packages under isolated Python
execution, not the checkout or an editable installation. Base import did not
eagerly import geopandas, shapely, pyproj or pyogrio, including in the GIS
environment. The source-install environment obtained setuptools 84.2.1 and wheel
separately from production PyPI before its offline package build.

Runtime dependency versions were pandas 3.1.2, NumPy 2.5.5, python-dateutil 4.0.0
and tzdata 2026.6. GIS added GeoPandas 1.2.1, Shapely 2.2.0, PyProj 3.8.0,
Pyogrio 0.13.0, packaging 26.4 and certifi 2026.11.20. Full environment inventories,
including test/build tools, are retained in the local freeze receipts. The runtime
versions match the existing Phase 7 Python dependency audit; that earlier audit
was not re-labelled as a fresh advisory scan. Native libraries reported GDAL
3.12.4, PROJ 9.8.1 and GEOS 3.14.1. Existing native advisory-review limits remain.

### Actual anonymous public recovery and offline loading

Each of the three installed packages recovered into a separate initially absent
cache, with a separate empty retained-snapshot location. Requests were audited;
the only hosts were `api.github.com` and `release-assets.githubusercontent.com`,
with one numeric-asset request per environment and zero Authorization/Cookie
headers. No account was required and no upstream dataset reacquisition was used.
Every recovered object's SHA-256 matched its installed reviewed pin.

| Installed package | WDI releases | Source rows | Populated values | Preserved nulls |
| --- | ---: | ---: | ---: | ---: |
| Base wheel | 26 | 1,716 | 1,298 | 418 |
| GIS wheel | 26 | 1,716 | 1,298 | 418 |
| Source installation | 26 | 1,716 | 1,298 | 418 |

All releases then loaded with `offline=True` while both socket connection entry
points were patched to reject connections. The request count did not increase.
Each frame retained the exact installed dataset provenance; individual source
row counts and missing-observation counts matched the reviewed records. This
Phase 7B check uses process-level connection rejection, not a new kernel network
namespace or physical network disconnection.

### Representative functionality and geographic safeguards

All three environments restored the existing private statistical backup locally
and verified all 27 statistical releases: 14,352 source rows, 13,934 populated
observations, 418 source nulls and 2,804,714 original payload bytes. All 27 quality
reports passed in each environment. No private backup or restricted data was
uploaded or incorporated into a distribution.

The installed packages combined population, GDP and inflation for 2000–2025
(26 rows), retained units and release provenance, checked rural/urban percentage
complements (maximum residual `5.684341886080802e-14` percentage points), filtered
Kampala's female projection for 2030 (one row), and safely aggregated city Total
projections for 2030–2035 (six rows).

GIS acceptance restored the existing private geographic backup locally, loaded
all five original features from both 2017 layers, validated geometry and source
checksums, checked representative points, point lookup and feature selection,
and exported a selected feature with provenance. The actual national and regional
statistical joins were rejected: zero approved matches, with the existing
168-row crosswalk assessment retained. A separately identified synthetic
1,000-row join/density example succeeded in 0.0448 seconds. This does not admit
a real population-density map. The existing surface-comparison warnings remained
visible; neither surface was treated as official land area.

The full regression suite executed against the installed GIS wheel: **218 passed,
two skipped in 20.53 seconds**. Skips were the account's Windows symlink privilege
and the POSIX-only exclusive rename case. Cache/archive/checksum defenses,
safe exports, projection safeguards and spatial joins were exercised without
disabling or weakening a check. The hosted base suite separately passed 181 tests
with four skips as recorded above.

An independent installed-package check matched all runtime files and both catalog
manifests against the downloaded reviewed wheel. Four real WDI distribution
exports (population, GDP, internet usage and mobile subscriptions) ran offline in
temporary local storage. Each sidecar bound the exported bytes to their checksum,
row count, original release/checksum, retrieval date, provider credit and terms;
both telecommunications sources retained ITU attribution. Temporary exports were
removed and never uploaded.

### Project description and documentation

The public TestPyPI JSON description exactly matched the approved wheel metadata
and README. Repository, Issues and Documentation URLs retained the reviewed
destinations. All 14 checked documentation URLs (homepage plus the 13 distinct
guide links in the README) returned HTTP 200 and HTML content.

The automated browser received a TestPyPI/Fastly human CAPTCHA. Its screenshot
and blocker receipt were retained; no challenge bypass or automated CAPTCHA
solution was attempted. The owner subsequently inspected the live project in
their own browser and confirmed the `ugdata 0.1.0` title, correctly rendered
description/headings/Python code blocks/links, working Documentation homepage,
Installation and Catalog, and no observed broken layout or links. This rendered
page acceptance is owner-verified; it is not claimed as an automated visual pass.

The owner explicitly accepted the historical README wording about pending uploads
to preserve the approved artifact hashes. Production PyPI is still unpublished.

## Failures, corrections and remaining boundaries

Initial local wheel reads and GitHub credential-helper access were restricted by
the sandbox; permission-controlled execution succeeded without changing release
bytes or GitHub settings. Initial dependency installation attempts failed with
WinError 10013 because the sandbox denied sockets. Their logs were retained;
dependency setup succeeded with the required network permission in the same
otherwise-empty environments. The unsuccessful and successful attempts are both
retained. These were local execution restrictions, not suppressed package test
failures. There was no product fix or release artifact rebuild in Phase 7B.

The exact approved README still says package uploads are pending and gives
checkout installation instructions. That historical wording is recorded
as an accepted description limitation. The rendered-page CAPTCHA was resolved
through the owner's manual inspection, without changing the approved artifacts.

The existing geographic limits remain: third-party 2017 polygons, absent current
district/city boundaries, no approved real statistical-to-spatial crosswalk,
unresolved surface comparison and APAA administrative classification. Synthetic
examples do not establish a real population-density map.

No Phase 7B publication or requested acceptance blocker remains. Final
authenticated reads verified both package environments are byte-for-byte
unchanged from their pre-dispatch API snapshots. Production PyPI's public UGData
JSON endpoint still returned HTTP 404 after TestPyPI acceptance. No production
publisher registration was performed; account-private settings were not inspected.

Only standard hosted runners and the existing workflow's seven-day distribution
artifact were used. No paid service, purchased runner, subscription or budget
change was requested. The prior owner-confirmed USD 0.00 spending cap remains;
this is not a new inspection of the account-wide invoice or billing dashboard.
Local receipts, scripts, environment inventories, test XML, recovery inventories,
logs and the CAPTCHA screenshot are retained under ignored `.work/phase7b/` and
are excluded from distribution artifacts.

The report was checked against the actual API receipts, downloaded bytes and
execution logs. Self-review distinguished owner confirmations from automated
evidence, reviewed source SHA from workflow HEAD, public WDI recovery from local
private-backup acceptance, and passing checks from accepted geographic/native
audit limitations. No production code, workflow, version or dataset pin changed.

**Stop here.** Production PyPI publisher registration and publication need a later
separate explicit authorization and their own protected-environment approval.
Do not interpret the successful TestPyPI run or this report as production approval.
