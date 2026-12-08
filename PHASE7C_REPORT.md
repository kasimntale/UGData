# Phase 7C: authorized production PyPI release

Verification date: 8 December 2026. The exact reviewed UGData 0.1.0 wheel and
source distribution were published successfully to production PyPI. **All
requested Phase 7C publication and post-publication acceptance checks passed.**
Additional GitHub release, tag, merge and Pages operations remain at the owner's
final review boundary and have not been performed.

## 1. Production authorization and account verification

The owner explicitly authorized production publication of the exact 0.1.0
artifacts and confirmed production PyPI account `kasim256`, verified email,
enabled two-factor authentication and registration of the following publisher:

| Field | Owner-confirmed value |
| --- | --- |
| Project | `ugdata` |
| GitHub owner | `kasimntale` |
| Repository | `UGData` |
| Workflow | `publish-package.yml` |
| GitHub environment | `pypi` |

This is account-owner verification, not agent access to private PyPI account
settings. No password, recovery code or private credential was requested. The
successful OIDC upload subsequently confirmed acceptance of this publisher
identity. No permanent package-index API token was created.

## 2. Source, TestPyPI and pre-publication verification

The reviewed source remains
`4a558fb3aad796ac1880943bd9c3a883a47f8a3b`. Runtime files, both dataset manifests,
the WDI asset pin and package metadata matched the approved source before
dispatch. There are still 29 datasets; no runtime source, version or data pin
was changed. Later local documentation proposals are described separately below.

The TestPyPI run
[48003325892](https://github.com/kasimntale/UGData/actions/runs/48003325892)
remained successful, and its public version JSON listed exactly the two approved,
unyanked files. The Phase 7 and 7B reports, release checklist, public-release guide
and active workflow were read. Current public production JSON returned 404 before
dispatch. That showed no visible project conflict, not reserved-name eligibility.
The owner's registered publisher and subsequent successful first upload supplied
the authoritative registration result.

[Draft PR #1](https://github.com/kasimntale/UGData/pull/1) was reviewed through
its metadata and file list: draft, open, unmerged, exactly one added file,
`PHASE7B_REPORT.md` (284 lines), at head
`3757744819aba6c3ad535924921f5896fe9eb379`. It contains no unrelated change and
was not merged or otherwise modified.

The immutable WDI data release remained public, with asset `845550762`,
526,360 bytes and SHA-256
`1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`.
Actual public recovery passed again inside the production workflow.

## 3. Publication workflow receipt

[Production run 48009470093](https://github.com/kasimntale/UGData/actions/runs/48009470093)
was dispatched on `main` at `88997e76c42862c7eb6db3c11f046725118c8642` with:

```text
target=pypi
publish=true
approval=publish-pypi-0.1.0
source_sha=4a558fb3aad796ac1880943bd9c3a883a47f8a3b
wheel_sha256=28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2
sdist_sha256=c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046
```

The workflow explicitly checked out the approved source rather than building the
later report commit. Its main-branch ancestry and approval gates passed. On hosted
Ubuntu with CPython 3.12.16, 181 base tests passed and four skipped. Actual WDI
recovery/offline counts, pip check, strict MkDocs, 38 HTML pages/2,289 internal
links and resources, strict Twine and two matching builds all passed. The source
archive timestamp remained `1796653449`; both build hashes matched approval.

The staged Actions artifact was `16145395168`, 280,143 compressed bytes, with
the existing seven-day retention. Build and publish job logs were read and retained.
The publish job succeeded, uploaded to `https://upload.pypi.org/legacy/`, and
generated digital attestations. The TestPyPI step in this run was skipped.

## 4. Protected-environment approval evidence

Authenticated GitHub reads verified `pypi` environment ID `29858015140`, required
reviewer `kasimntale`, and a custom branch policy admitting only `main`. The
`testpypi` environment also retained its protection. Existing self-review and
administrator-bypass capabilities were not changed or used as a bypass.

The publish job waited for review. The owner then approved `pypi` through GitHub
and confirmed that action in this session. The run's approvals API records an
`approved` review by `kasimntale` for `pypi`; no other environment was approved
by this work. OIDC token-write permission remained limited to the publishing job.
No workflow, protection, secret or publisher setting was weakened or changed.

## 5. Production availability and exact artifacts

- [Production project](https://pypi.org/project/ugdata/0.1.0/).
- [Official version JSON](https://pypi.org/pypi/ugdata/0.1.0/json).
- [Wheel](https://files.pythonhosted.org/packages/17/ba/11c2421a2c52ee0d3ab430d1da53731a5aafc75c11f8289e4cab56945eb0/ugdata-0.1.0-py3-none-any.whl).
- [Source distribution](https://files.pythonhosted.org/packages/b9/0f/2f91dc8a534be916adbd3b65f6cb97317b006794f02a3483c7d93b85a596/ugdata-0.1.0.tar.gz).

| File | Bytes | Production SHA-256 |
| --- | ---: | --- |
| `ugdata-0.1.0-py3-none-any.whl` | 79,042 | `28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2` |
| `ugdata-0.1.0.tar.gz` | 202,560 | `c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046` |

Upload timestamps were 2026-12-08 07:20:43.327053 UTC for the wheel and
07:20:44.408658 UTC for the sdist. Official JSON listed exactly these two
unyanked files, version `0.1.0`, author `Ntale Kasim`, MIT license expression,
and the reviewed Repository, Documentation and Issues URLs.

Both production files were downloaded independently, their full hashes verified,
and their bytes compared with both the approved retained files and the actual
TestPyPI downloads. All comparisons matched. No alternate digest, replacement
upload or altered build was accepted.

Both production provenance objects were retrieved through PyPI's Integrity API.
`pypi-attestations` 0.0.32 cryptographically verified both distributions against
repository `https://github.com/kasimntale/UGData`, reporting `OK` for each. The
publisher attestation identifies the workflow execution; the explicit checkout
and reproducible approved hashes establish the package's reviewed source content.
Do not conflate the workflow's later `main` SHA with the package source SHA.

## 6. Fresh public installation

Three fresh Windows CPython 3.12.13 virtual environments were created outside
the source checkout in system temporary storage, with system site packages
disabled and no existing UGData. Commands also ran from outside the checkout.
The environment-root receipt is retained privately under `.work/phase7c/`.

The base and GIS installations used ordinary unpinned project selection,
`python -m pip install ugdata` and `python -m pip install "ugdata[geo]"`, with an
explicit production `--index-url`, no cached downloads, and isolated pip
configuration. The source case used `--no-binary ugdata`, allowing the normal
isolated source build. This differs deliberately from the split-index TestPyPI
test: production supplied the package and dependencies from its single index.

Install receipts selected UGData 0.1.0 from `files.pythonhosted.org` with the
approved wheel/sdist hash; all selected dependency URLs also used that host.
All three installs and pip consistency checks passed:

| Fresh environment | Production input | Version | Datasets | Dependency check |
| --- | --- | --- | ---: | --- |
| Base | Wheel through ordinary `ugdata` install | 0.1.0 | 29 | Passed |
| GIS | Wheel through ordinary `ugdata[geo]` install | 0.1.0 | 29 | Passed |
| Source | Published sdist, normal isolated build | 0.1.0 | 29 | Passed |

All imports came from the environment's own site-packages under isolated Python
execution. Base import did not eagerly import geopandas, shapely, pyproj or
pyogrio in any of the three environments. The base environment also verified
those four packages were entirely absent.

Actual runtime selections were pandas 3.1.2, NumPy 2.5.5, python-dateutil 4.0.0
and tzdata 2026.6; GIS added GeoPandas 1.2.1, Shapely 2.2.0, PyProj 3.8.0,
Pyogrio 0.13.0, packaging 26.4 and certifi 2026.11.20. Test tooling was installed
separately after the ordinary GIS installation and runtime audit inventory.
Installation reports, freeze inventories and discovery receipts are retained.

## 7. Installed regression suite

The full suite executed against the production-installed GIS package:
**218 passed, two skipped in 22.56 seconds**, with zero failures/errors. The
skips concern the account's Windows symbolic-link privilege and the POSIX-only
exclusive-rename case. Installed acceptance helpers independently asserted that
UGData was loaded from the fresh environment, not the checkout. Regression
coverage included cache/archive authentication, HTTPS/checksum failures, safe
exports, projection restrictions and spatial joins. The separate production
workflow base suite passed 181 tests with four skips as recorded above. No
failing test was ignored, reclassified, or rerun to conceal a product failure.

## 8. Anonymous WDI recovery

All three production-installed packages recovered into separate initially absent
caches and empty retained-snapshot locations outside the checkout. Each recovered
object's SHA-256 matched its installed reviewed pin. Request audits recorded only
`api.github.com` and `release-assets.githubusercontent.com`, exactly one numeric
asset request per environment, and zero Authorization or Cookie headers. No
GitHub account/token or mutable upstream dataset reacquisition was used.

| Installation | WDI releases | Source rows | Populated | Nulls |
| --- | ---: | ---: | ---: | ---: |
| Base | 26 | 1,716 | 1,298 | 418 |
| GIS | 26 | 1,716 | 1,298 | 418 |
| Source | 26 | 1,716 | 1,298 | 418 |

## 9. Offline verification and representative functionality

After actual recovery, all 26 WDI frames loaded with `offline=True` while both
socket connection entry points rejected connections. No additional request was
made. Exact frame provenance, per-release source rows and missing counts matched
the installed metadata, totaling 1,716 rows, 1,298 populated observations and 418
preserved nulls in each environment. This is process-level connection rejection,
not a new physical disconnection or kernel network-namespace claim.

Each installation restored the existing private statistical archive locally and
verified all 27 statistical datasets, 14,352 source rows, 13,934 populated
observations, 418 nulls and 2,804,714 original source bytes. All 27 quality reports
passed in each environment. Actual filtering/comparison checks returned 26 annual
population/GDP/inflation rows for 2000–2025, retained provenance/units, and checked
rural-plus-urban shares with maximum residual
`5.684341886080802e-14` percentage points. Kampala female projections for 2030
returned one row; safe city Total aggregation for 2030–2035 returned six rows.

GIS acceptance restored both private geographic releases and verified all five
original features: one national outline and four regions. Source checksums,
geometry validation, representative points, point lookup, feature filtering,
geodesic area and local export/provenance checks passed. The national outline
measured 209,005.96630710494 square kilometres; the existing coverage-comparison
warnings remained visible and this was not asserted to be official land area.
Actual national/regional statistical joins remained blocked, with zero approved
matches in the 168-row assessment. A separately identified synthetic 1,000-row
join/density example passed in 0.1402 seconds; it does not establish a real
population-density map. Private archives and temporary raw exports stayed local.

## 10. Data integrity and licensing

The published files are byte-identical to the approved distributions inspected in
Phase 7B: 30 wheel files and 133 source files, with neither UBOS nor geographic
raw datasets, private archives/caches or bundled native GIS binaries. Metadata
and trusted data pins remain included. MIT licenses the software; it does not
replace WDI CC BY 4.0/World Bank Dataset Terms or UBOS/geographic conditions.
Installed runtime files, both catalog manifests and the installed software
license matched the independently downloaded approved wheel. Four real WDI
distribution exports (population, GDP, internet usage, mobile subscriptions) ran
offline in temporary local storage. Sidecars preserved original release/version,
source checksum, export checksum/rows, acquisition date, provider credit and terms;
both telecommunications sources retained ITU attribution. Temporary exports were
removed and never uploaded.

Both public companion assets were downloaded anonymously and matched the exact
reviewed local copies and immutable GitHub digests. `NOTICE.md` asset `845555323`
has SHA-256 `4ac7ecec4ccde28fcc4a0278d26bfc9f107770fcda98134c42502ec293be6be4`;
`RELEASE.json` asset `845555625` has SHA-256
`26e12737570277541c404765c162ba2e0153b8759c7ce1417aa4ef0152fb6aa7`.
All 26 notice sections, reviewed payload hashes, CC BY/World Bank terms links and
ITU credits were present. No new dataset redistribution rights are claimed.

## 11. Current security findings

Fresh OSV queries and pip-audit 2.10.1 found zero known advisories for all ten
exact reviewed runtime dependency versions before dispatch. The pip-audit
advisory-only invocation warned that fully hashed requirement inputs are preferred;
no package installation or dependency resolution was performed by that query.
The exact runtime selections from all three fresh production install reports were
then independently audited: ten distinct packages, zero known advisories.

Current NVD version queries returned the same seven known GDAL 3.12.4 matches:
CVE-2026-8084, CVE-2026-8086, CVE-2026-8087, CVE-2026-8088, CVE-2026-8212,
CVE-2026-8213 and CVE-2026-49014. GEOS 3.14.1 and PROJ 9.8.1 returned no matches
under the queried product names. The pre-publication Windows wheel recheck
confirmed GPKG registered and HDF4/HDF4Image/netCDF readers absent. UGData parses
bounded verified JSON directly and selects GPKG explicitly for that export.
These are existing scoped native findings, not seven newly ignored defects.

No new material finding was identified for the reviewed configuration. Advisory
queries are limited by disclosure/indexing, and native coverage excludes other
wheel-provided/system libraries, extra driver plugins and different builds.
The fresh production GIS environment independently reported GDAL 3.12.4, PROJ
9.8.1 and GEOS 3.14.1 and again confirmed GPKG present with HDF4/HDF4Image/netCDF
absent. These checks do not establish universal absence of vulnerabilities.

## 12. Description and documentation verification

Production PyPI presented a human CAPTCHA to the automated browser. The blocker
receipt and screenshot were retained; no bypass or automated CAPTCHA solution was
attempted. The owner inspected the actual production page and confirmed the title,
description, headings, Python code blocks and project links render normally, with
working Repository, Documentation homepage, Installation and Catalog links, and
no observed broken layout or links. This is owner-verified visual acceptance.

The owner acknowledged and accepted the historical pending-publication wording
in the immutable approved README. The package will not be overwritten to change
that wording. Official production JSON description bytes matched the approved
wheel metadata and the README at the exact source commit, independently of local
documentation proposals. All 14 checked live documentation URLs (homepage plus
13 distinct README guide links) returned HTTP 200 with HTML content.

The local proposed documentation built under strict MkDocs in 46.15 seconds;
the site checker passed 38 HTML pages and 2,289 internal links/resources. These
are local preview results, not a Pages deployment. The live site retains its
prior content until a separately authorized merge/deployment is completed.

## 13. Failures and corrective actions

No publication error or hash mismatch occurred. The production CAPTCHA was
handled through the requested owner inspection. A probe of the old `.venv`
interpreter found its former Python executable missing; it was not used for
publication or acceptance. Working isolated interpreters created the fresh
outside-checkout environments. No product code or pin was changed as a fix.
The first final read-only GitHub state check failed with a WinError 10060
connection timeout. Its failure receipt was retained; only that read-only check
was retried, and passed. No publication retry, artifact replacement or product
test rerun was used to address the timeout. Pip-audit's unhashed-input warning
is disclosed above. No final required check remains failed.

## 14. Remaining known limitations

The catalog remains frozen at 29 datasets. The geographic layers are third-party
2017 polygons; current district/city boundaries and real population-density maps
remain unsupported. The 209,005.97 versus 241,512.37 square-kilometre surface
comparison and APAA's separate 9,456 residents/administrative classification
remain unresolved. Ordinary pandas/GeoPandas operations can bypass safeguards.
Older macOS targets, Intel Macs, a second physical research-machine restore and
comprehensive native-library advisory coverage remain outside this acceptance.

## 15. Proposed software release and documentation updates

`RELEASE_v0.1.0_DRAFT.md` contains the locally prepared software-release settings,
notes, exact hashes and an ordered authorization proposal. Proposed tag `v0.1.0`
must refer to `4a558fb3aad796ac1880943bd9c3a883a47f8a3b`, not a later report/docs
commit. It is separate from the existing immutable WDI data release.

Local proposed edits update README, CHANGELOG and eight documentation pages for
production availability, public installation, unchanged dataset rights and the
immutable-package distinction. They do not change production modules or pins,
rebuild distributions, or authorize reusing 0.1.0 for changed package content.
The proposal passed strict MkDocs and the existing site checker. Proposed files
are intentionally local and uncommitted, awaiting review; no edits were pushed
into report-only PR #1. A subsequent documentation change should use a separate
review branch/PR and preserve the approved software tag's source identity.

No new commit/push, PR merge, version tag, GitHub software release, release-asset
upload or documentation deployment was performed. These operations require the
owner's separate authorization after reviewing the report and local proposals.
Only standard hosted runners and the workflow's existing short-lived artifacts
were used. No paid infrastructure, subscription or budget change was requested;
the existing owner-confirmed USD 0.00 spending cap remains.

## 16. Final production release assessment

**Production 0.1.0 publication and requested acceptance are complete.** Exact
artifact/download identities, OIDC/owner approval, both cryptographic attestations,
ordinary outside-checkout installs, installed regression/data/provenance checks,
current scoped dependency review and documentation checks passed. No material
new security, licensing, data-integrity or publication issue was identified.
Accepted historical-description and geographic/native-coverage limits remain.

Final authenticated environment snapshots matched the pre-dispatch snapshots
exactly. Public GitHub reads confirmed `main` still at the dispatch SHA, PR #1
still draft/unmerged, the WDI data release still immutable, and both the proposed
`v0.1.0` tag and software release absent. Original distribution hashes and
production source/workflow/pins remain unchanged. Detailed receipts and logs are
retained under ignored `.work/phase7c/`; outside-checkout environments/caches are
identified by its private environment-root receipt. No private evidence or raw
dataset was added to public artifacts.

Structured self-review reconciled this report against actual install/download
receipts, test XML, advisory responses, approval/log evidence and final state.
It distinguished signed workflow identity from approved source, owner visual
acceptance from automated CAPTCHA blocking, and public WDI recovery from local
private-backup tests. Whitespace and configured secret/path/data-pattern checks
were applied to the report, release proposal and documentation changes.

**Stop at final owner review.** Proposed next operations are: authorize the
report-only PR #1 merge; review/authorize a separate documentation proposal
commit/push/PR and merge; authorize tag `v0.1.0` at the exact approved source and
the separate GitHub software release/optional exact attachments; authorize the
manual Pages deployment of the reviewed documentation, with its existing owner
review gate. No approval for those operations is inferred from PyPI publication.
