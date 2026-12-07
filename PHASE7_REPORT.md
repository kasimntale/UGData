# Phase 7 release preparation and public distribution report

## 1. Executive summary

UGData 0.1.0 has completed the authorized public repository, data and documentation stage.
The repository and approved WDI-only archive are public; Private Vulnerability
Reporting is enabled. Anonymous recovery verified all 26 WDI releases and 1,716
rows. Package-index publication remains **NO-GO pending separate approval** and
account-owner Trusted Publisher setup. All 29 dataset records retain their pins.
Final public-stage verification and distribution hashes are recorded in the final
appendix; earlier sections describe the preceding local/private preparation.

Pages and package workflows are now active but manual-only. Package publishing
defaults to false and requires explicit source and artifact-digest inputs plus
protected-environment approval. No TestPyPI or PyPI upload has been authorized.

## 2. Completed work (initial local/private preparation)

Reproduced the Phase 6 baseline, compared production modules and reviewed metadata
against checkpoint 1c00c8ecc2bc1e10d25c3f6a326fdd84938567b8, reviewed Git-visible
source and reachable history, prepared the WDI-only archive and notices, expanded
cross-platform workflow coverage, configured the confirmed documentation subpath,
prepared the 0.1.0 metadata transition and built local release distributions.

Ntale Kasim supplied the public author and lead maintainer identity. The connected
GitHub account was verified as kasimntale. Its repository kasimntale/UGData exists
as a private repository with administrative access. The API reported Pages inactive.
The local origin now points to that confirmed repository. Its default branch is
main. Existing local checkpoints retain their legitimate technical authorship.
The public software metadata and citation credit Ntale Kasim. No personal email
was inferred from account information.

## 3. Files changed

Phase 7 changes include pyproject.toml, LICENSE, CITATION.cff, README.md, CHANGELOG.md,
SECURITY.md, CODE_OF_CONDUCT.md, mkdocs.yml, the site stylesheet, licensing and
release-checklist guides, docs/public-release.md and this report. Normal CI,
documentation and upstream-check workflows were reviewed, and an explicit live
workflow was added. Three inactive templates prepare package publishing, WDI draft
asset staging and Pages deployment.

Maintainer additions cover WDI archive preparation/public verification, publication
gating, history scanning, workflow parsing and isolated installation checks. Three
synthetic regression cases test the publication gate. Production runtime modules,
dataset pins and checked-in quality inventories remain unchanged. Earlier Phase 6
documentation was still uncommitted at the start of this phase and is included
in the reviewed source commit recorded below.

## 4. Dataset integrity verification

During initial preparation, the production-source and manifest diff against the
Phase 5 checkpoint was empty. The authorized public stage adds only the actual
reviewed GitHub asset pin to releases.py; dataset manifests remain unchanged.
The inventory remains 26 WDI indicators, one UBOS projections table and two 2017
spatial layers. Statistical sources retain 14,352 rows, 13,934 populated values and
418 preserved nulls. Spatial sources retain five original features.

Current source-specific WDI metadata was requested for each of the 26 indicators.
License type, license URL, original provider and rights-note fields matched the
reviewed records in all 26 cases, with zero acquisition errors. The fresh checks
did not replace the historical acquisition dates, dataset versions or checksums.
The World Bank's general dataset terms retain additional conditions and
third-party provisions alongside CC BY 4.0. The notices carry the reviewed
indicator-specific evidence and ITU attribution. Final publication still requires
the owner's redistribution approval. [World Bank Dataset Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets)

The UBOS and geographic releases remain direct-source/private-backup only under
UGData's distribution policy. No real statistical-to-spatial crosswalk was admitted.
The unresolved surface comparison and APAA classification remain documented.

## 5. Cross-platform test results

The baseline Windows suites reproduced Phase 6 with 209 GIS tests passing and two
skips in 16.28 seconds, and 171 base tests passing with five skips in 17.18 seconds.
The baseline strict site build passed and its checker verified 2,187 local links.

The first live run passed 28 checks and timed out on health.under_five_mortality
after bounded retries. The isolated retry passed in 14.43 seconds. These are
separate execution results. No source checksum was altered to resolve the timeout.

Final local test and installation results are recorded in the verification appendix.
Those initial local receipts cover Windows and Ubuntu WSL on the development host.
Subsequent authorized hosted execution adds native macOS, Windows and Ubuntu
runtime evidence as recorded below.
Python 3.14 GIS execution was also checked in the existing documentation environment.
Dependency resolution across other declared targets is distinct from execution.

## 6. Hosted CI status

The prepared matrix tests CPython 3.10 through 3.15 on Windows, Ubuntu and macOS for
base and GIS installations. Packaging/clean-install jobs cover the three OS runners,
and a separate job verifies generated documentation, strict site output and workflows.
Live publisher checks use an explicit manual workflow. Ordinary checks use synthetic
fixtures and require no private snapshots or credentials.

No hosted workflow had run during the initial local preparation. The subsequently
authorized hosted execution and its actual results are recorded below. External
actions are pinned to full commit IDs. Checkout
credential persistence is disabled. Publishing templates use protected environments,
explicit manual acknowledgements and narrowly scoped job permissions. Their approval
inputs complement required environment review and release-branch restrictions.

An existing GIS installation step contained a YAML-ambiguous trailing colon. It was
changed to a folded scalar. Duplicate-key rejection and workflow validation now run
in documentation CI. Offline zizmor analysis reviews the normal workflows and the
publication templates separately. A passing static check cannot establish hosted
runtime behavior.

Clean-install acceptance also exposed a maintainer verifier defect. Its version
wildcard matched retained 0.1.0.dev distributions when inspecting 0.1.0. Exact
version matching now selects the final wheel and sdist while preserving the older
files. A synthetic regression retains development artifacts beside the final pair.
The initial acceptance failed at this inspection step after successful restoration
and data checks. Final acceptance was rerun against rebuilt artifacts.

## 7. Historical recovery

The local WDI archive is 526,360 bytes with SHA-256
`1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`.
It contains exactly 26 reviewed WDI releases and 385,660 original source bytes,
plus authenticated manifests. Its companion NOTICE.md carries attribution and
terms links. RELEASE.json records preparation and leaves numeric asset identity
unassigned. The ZIP digest matches the independently prepared earlier WDI archive.

Local restoration verified the exact release set, manifests and objects. All 1,716
WDI source rows loaded with ordinary network connections disabled. UBOS and
geographic raw data are excluded from this release directory.

**Actual public recovery is unverified.** No WDI asset was uploaded or published,
and the trusted public asset list remains empty. A simulated transport establishes
only local behavior. After authorization, record the real numeric identity, verify
the public transfer with the locally reviewed digest, repeat offline recovery, then
review the catalog pin and rebuild. The current package publication gate rejects
an empty asset inventory, development versions and any non-WDI membership.

## 8. Security and licensing audit

The initial scan covered 130 current Git-visible files and 185 reachable historical
blobs. It found zero configured token, private-key, absolute-user-path or prohibited
raw-data filename patterns. The expanded final scan and distribution inspection
results are recorded below. Scans do not establish absence of every possible secret
or of unreachable objects. Private caches and snapshots are intentionally ignored
and excluded from package members.

The workflow analyzer initially reported persisted checkout credentials. All relevant
checkouts now set persist-credentials false. Templates are not active workflows.
Source downloads retain HTTPS, allowlists, size bounds, exact checksums and reviewed
manifest authentication. No security protection was disabled to resolve a failure.

The package template also requires maintainer.release_data verify-reviewed after
the offline gate. That explicit command exercises normal download entry points
against the installed public pins in fresh cache/retention storage, then checks all
WDI rows offline. At that local-only stage, execution remained blocked because
there were no public pins; the final appendix records the completed public check.
Live integration fixtures now explicitly select the WDI publisher adapter so that
future release assets cannot make a publisher check appear to test upstream data.

Current NVD version queries returned seven matches for GDAL 3.12.4 and zero for the
queried GEOS 3.14.1 and PROJ 9.8.1 product/version names. The seven GDAL IDs match
the prior review. The affected HDF4/HDF-EOS and netCDF reader drivers were absent
from the inspected Windows and WSL wheels. This does not audit every transitive
native component or a differently built wheel. Python dependency scanning is
reported separately from native-library review. [Native audit evidence and limitations](docs/native-audit.md)

## 9. Packages

The local target version is 0.1.0. Pyproject metadata names Ntale Kasim as author and
maintainer and uses the confirmed intended repository/documentation URLs. MIT
software licensing and third-party dataset rights remain distinct. CFF metadata
passed schema 1.2.0 validation. No DOI, affiliation, public contact email or release
date was fabricated.

PyPI and TestPyPI project JSON endpoints returned HTTP 404 for ugdata. User-profile
URLs returned HTTP 200. Those responses do not authenticate account ownership or
guarantee name registration eligibility. Confirm actual account logins, two-factor
protection and pending trusted publishers before any registration/upload.
The package publishing template uses OIDC and separate testpypi/pypi environments.
[PyPI trusted publishing](https://docs.pypi.org/trusted-publishers/)

The artifact appendix records hashes and sizes. These are staged local artifacts.
Adding a real WDI asset pin will change the final package hashes and requires a new
build, installation verification and explicit artifact approval.

## 10. Documentation deployment status

The site targets https://kasimntale.github.io/UGData/ and the verified repository's
main branch for edit links. The bundled theme is retained. External syntax-highlighting
requests were removed by disabling the theme's optional CDN integration. Normal
code blocks remain available. Wrapping rules correct mobile catalog overflow without
changing the catalog values.

Browser checks use a temporary loopback server and a fresh headless Edge profile
with external requests blocked. They cover desktop/mobile layouts, keyboard focus,
desktop search and result navigation, mobile menus, catalog/API width, image alt
attributes and the configured 404 subpath. This is a basic accessibility check,
not a full screen-reader or WCAG certification. README guide links now use absolute
intended site URLs so the eventual PyPI description can resolve them.

The site had not been deployed at that local-only stage and its template remained
inactive. The final appendix records the subsequently authorized Pages deployment.

## 11. Initial blocker register (superseded by the final appendix)

- Enable and verify GitHub Private Vulnerability Reporting in the approved public
  repository configuration.
- Confirm authenticated PyPI/TestPyPI ownership, registration eligibility, two-factor
  protection and exact trusted-publisher configuration.
- The corrected-source hosted matrix passed; older macOS targets, Intel Macs and
  real private-archive restoration on a second research machine remain unverified.
  Public visibility still requires separate approval.
- Approve the WDI-only release asset, verify actual public recovery, review its real
  trusted pin and rebuild the final package.
- Approve and verify documentation deployment and the final package uploads.

## 12. Initial authorization boundary (historical)

The user has authorized a reviewed source commit/push to kasimntale/UGData and
execution of the prepared hosted checks while the repository remains private.
A public visibility change requires separate explicit authorization.

Subsequent approvals cover the WDI-only archive and notices identified by the digest
above, its immutable data-release publication and real asset pin, Pages deployment,
TestPyPI registration/upload and PyPI registration/upload. These approvals are
separate from local preparation. UBOS and geographic mirroring remain excluded.

## 13. Release and rollback instructions

Follow docs/public-release.md and docs/release-checklist.md in order. Pages and
package workflows are now active, manual-only and protected by environment review.
Package uploads remain disabled by default and require separate authorization.
The WDI staging template remains inactive: the exact reviewed archive was published
through the authorized maintainer route instead of reacquiring mutable upstream bytes.

Use a distinct approved data-release tag before the final software tag. Publishing
the data asset must precede the final catalog pin and software release commit.
After rebuilding with that pin, normal installed-wheel download/load entry points
must pass from empty working and retained stores, followed by offline recovery.

On failure, stop the remaining stages, retain logs and reviewed artifacts, and
correct the configuration or trusted pin through review. Preserve historical
digests and actual asset identities. Do not clobber immutable assets or substitute
new checksums for unexpected responses. A defective published package may require
yanking and a corrective version. Revoke an exposed credential before undertaking
history remediation. TestPyPI and PyPI versions cannot be overwritten as a repair.

## 14. Initial recommendation (historical)

Proceed to user review of the prepared source, workflows, local artifacts and WDI
notices. Keep public package publication blocked until actual hosted and public
recovery evidence exists and the identity/contact/account gates are satisfied.
At that initial stage, no public release, dataset upload, package registration or
Pages activation had occurred.
The subsequently authorized private source pushes and hosted test workflows are
recorded below; they do not authorize public distribution.

### Account-confirmation follow-up

The user subsequently confirmed creation of the individual PyPI account `kasim256`
and TestPyPI account `kcm256`, reconfirmed the GitHub repository and selected GitHub
Actions Trusted Publishing. These replace the earlier intended index usernames;
the GitHub owner remains `kasimntale`. The account statements are user-confirmed,
not independently authenticated account sessions or verified package ownership.

The release operations guide now records the exact pending-publisher form values:
project `ugdata`, owner `kasimntale`, repository `UGData`, workflow filename
`publish-package.yml`, and environment `pypi` or `testpypi` respectively. The
workflow remains an inactive template. No remote publisher registration or other
external write was performed. Pending publishers do not reserve a package name.

At that point the conduct contact remained pending. Repository visibility, package uploads and
other publication steps remain subject to explicit approval. GitHub plan limits
for private environments and required reviewers must be checked before claiming
deployment protections are active. This follow-up changes documentation only;
the artifact hashes below identify the earlier staged build, not a rebuild
containing these guide updates. Final release rebuilding remains required.

Follow-up verification passed: strict MkDocs build (8.04 seconds), 38 HTML pages
and 2,286 internal links/resources, and parsing of 11 workflow/template/issue YAML
files with duplicate-key rejection. Whitespace checks passed; production modules
and reviewed quality inventories still have no diff against the Phase 5 checkpoint.
The offline and live suites were not repeated for this documentation-only change.

### Authorized private repository and hosted CI stage

The user supplied conduct contact kasimntale2@gmail.com and commit identity
Ntale Kasim <183420232+kasimntale@users.noreply.github.com>. Git user.name,
user.email and user.useConfigOnly were set locally for this repository. Existing
commit authors and history were retained. The repository was rechecked as private
with no remote branches before the first source push. No force push is authorized.

Approval covers source commits/pushes and hosted CI only. Package uploads, dataset
uploads, Pages, publisher registration and repository visibility changes remain
excluded. The conduct policy and current release guides now carry the confirmed
contact and account details.

The CI matrix has bounded job times, matrix parallelism and cancellation of
superseded runs. A single documentation/lint/format preflight gates the platform
matrix, avoiding repeated lint runs and unnecessary matrix work after a preflight
failure. Report-only pushes do not start a duplicate matrix. The prepared matrix
still covers base/GIS on all three OS families and Python 3.10 through 3.15, plus
three packaging jobs. Manual upstream checks remain separate.

The available Git credential authenticated as kasimntale, but both current billing
usage endpoints and the legacy Actions endpoint returned HTTP 404. The plan was
not exposed. Those responses cannot establish zero usage or a spending cap.
Confirmation of included capacity and blocked paid overages was requested before
starting the matrix. No billing settings were changed.

The initial source commit intentionally carries `[skip ci]` while that billing
confirmation is pending. The authorized private push can therefore preserve the
reviewed source without automatically starting the 40-job workflow. The matrix
can then be dispatched explicitly through its prepared manual trigger.

The final pre-push rights check examined all 26 WDI indicator records and found
zero changes and zero errors. All 29 catalog records retained licenses and
attribution, the original pins and 14,352/13,934/418 statistical counts. Notebook
outputs remained cleared. Five targeted documentation/publication/archive tests
passed in 0.99 seconds. Their initial sandboxed attempt failed during temporary
directory setup; the authorized unsandboxed rerun passed without a source change.
The local inventory helper was corrected to include the older wdi-population-v1
adapter as well as wdi-series-v1, then confirmed the 26 WDI releases and 1,716 rows.

#### Private push receipt and hosted CI status

- Source commit: [df36fc77c0128790b9a30951bc0f883ac33f715a](https://github.com/kasimntale/UGData/commit/df36fc77c0128790b9a30951bc0f883ac33f715a).
- Parent: Phase 5 checkpoint 1c00c8ecc2bc1e10d25c3f6a326fdd84938567b8.
- Author and committer: Ntale Kasim with the approved GitHub no-reply address.
- Push: succeeded without force; remote refs/heads/main was independently checked
  against the complete source SHA. The original checkpoint ancestry is intact.
- Repository metadata still reports private. No visibility setting was changed.
- Final committed-history scan: 143 current files and 260 reachable historical
  blobs, zero configured findings in either set.
- Current strict site build: passed in 5.35 seconds; 38 HTML pages and 2,286 internal
  links/resources verified. Lint, formatting, generated references and workflow
  parsing passed before the source commit.
- [Prepared cross-platform CI](https://github.com/kasimntale/UGData/actions/workflows/ci.yml).
- Hosted Windows, Ubuntu and macOS: **not executed yet**. GitHub returned zero push
  workflow runs for the source SHA, consistent with the intentional skip marker.
  There is no actual hosted run URL or hosted test result to report yet.

The remaining immediate dependency is confirmation of included Actions capacity
and a stop-usage spending cap, since the available API credential cannot read those
settings. CI execution itself is already authorized; this is missing billing
information, not a request to reauthorize the source push or tests. No paid budget,
account plan or runner class was changed. Publishing workflows remain inactive;
no packages, datasets, Pages or Trusted Publisher registrations were published.

#### USD 0.00 cap and native macOS priority

The user explicitly capped additional spending at **USD 0.00**. Only included
Actions capacity and standard GitHub-hosted runners are allowed. No subscription
upgrade, purchased capacity or paid overage is authorized. Jobs must not start
until paid overages are verified as blocked; an allowance estimate is insufficient.

The fresh billing recheck again authenticated as kasimntale, but the current usage,
usage-summary and legacy Actions billing endpoints each returned HTTP 404. The
plan was not exposed. These responses do not verify a spending control or remaining
included capacity. Manual confirmation of an active stop-usage control and the
remaining included allowance was requested from the user. No workflow was dispatched.
The repository metadata still reported private, and the report commit had no
push-triggered workflow runs.

The base, GIS and packaging matrices now list macos-latest first, followed by
ubuntu-latest and windows-latest. All are standard runner labels. The Linux
documentation/lint preflight still gates the matrix to avoid unnecessary work.
Listing macOS first requests earlier matrix creation; actual runner scheduling
depends on GitHub capacity and is not guaranteed. The duplicate workflow-check
step was removed. Timeouts, bounded parallelism, superseded-run cancellation and
report-only push exclusion remain in place. After the spending control is verified,
run the matrix once and rerun only failed jobs for transient failures where appropriate.

Local verification of these changes: 11 workflow/template/issue YAML files parsed
with duplicate-key rejection. Production modules, dataset pins and quality
inventories still have no diff against the Phase 5 checkpoint. No offline or live
runtime test result is attributed to this workflow-ordering change.

Status during the earlier billing hold, before the user's manual confirmation:

| Hosted platform | Actual status | Result/run URL |
| --- | --- | --- |
| Native macOS | Not started; billing verification pending | None |
| Ubuntu | Not started; billing verification pending | None |
| Windows | Not started; billing verification pending | None |

[Cross-platform workflow](https://github.com/kasimntale/UGData/actions/workflows/ci.yml)
and [manual live workflow](https://github.com/kasimntale/UGData/actions/workflows/live.yml)
are prepared. There are no hosted failures, fixes or successful test counts to
report before execution. Publication remains NO-GO: hosted runtime evidence,
actual public WDI recovery, security/publisher setup and separate publication
approvals are still outstanding. No billing setting or repository visibility was
changed. This configuration/report update is committed with a CI skip marker.

### Hosted execution after manual spending-limit confirmation

The user confirmed a configured GitHub Actions spending limit of USD 0.00 and
explicitly instructed execution using included capacity only. This is manual user
confirmation, not independent API verification: billing endpoints remain inaccessible.
No subscription, spending control, paid runner or purchased capacity was changed.
If GitHub reports allowance exhaustion, stop rather than retrying or raising limits.

The first actual run is [47813616856](https://github.com/kasimntale/UGData/actions/runs/47813616856),
manually dispatched on source commit 112edc78afd4df160850094da0e609fb85f9e3c6.
It completed all 40 jobs: **28 succeeded and 12 failed**. All three packaging jobs
and the strict documentation/lint preflight succeeded. All 12 failures were the
generated API consistency check on Python 3.10 and 3.13, in base and GIS jobs on
each OS. Their logs were inspected individually; no other test failed. Each failing
base job reported 175 passed, four skipped and one failed; each failing GIS job
reported 213 passed, one skipped and one failed. No allowance-exhaustion error was
observed. Actual remaining allowance and invoiced usage cannot be read through
the available billing credential.

Two documentation-rendering defects were reproduced locally:

- pandas 2 identifies DataFrame under pandas.core.frame, while newer pandas exposes
  the public pandas namespace. The same return contract produced different text.
- Python 3.13 identifies Path under pathlib._local, while other tested interpreters
  expose the public pathlib namespace. Direct, union and nested Path annotations
  therefore caused reference drift.

maintainer/documentation.py now renders those two known aliases using their public
names. Runtime signatures, parameter checking, production modules, reviewed
metadata and original data remain unchanged. Four parametrized regression cases
exercise both implementation and public namespaces; the new cases failed before
the fixes. All five documentation tests then passed on isolated Windows Python
3.10.20 and 3.13.1 environments. Complete base suites passed on both: **179 passed,
five skipped**, in 19.63 and 19.05 seconds respectively. Ruff lint/format passed
for 119 Python files. Strict MkDocs passed in 3.29 seconds; 38 pages and 2,286 local
links/resources were checked.

A new source commit/run is necessary to verify the corrected generator. Re-running
the old failed jobs would check out the old source and repeat the deterministic
failure. No old jobs were retried speculatively. Subsequent transient failures
should use failed-job reruns; report-only commits retain CI skip markers.

#### Corrected-source hosted result

Fix commit: [e8d7be1f003a82a872c63b2a9c8c210ed8deb590](https://github.com/kasimntale/UGData/commit/e8d7be1f003a82a872c63b2a9c8c210ed8deb590).
The push-triggered [run 47816168644](https://github.com/kasimntale/UGData/actions/runs/47816168644)
completed **40 successful jobs, zero failed jobs**. All 40 job logs were inspected,
not just the first page of API results. Each of the 18 base jobs passed **180 tests
with four skips**. Each of the 18 GIS jobs passed **218 tests with one skip**.
The three platform packaging jobs built wheel/sdist, checked metadata and verified
clean base installation; the documentation/lint/format preflight also passed.

The base skips are the two optional-GIS modules, one optional-GIS export test and
one platform-specific filesystem test. GIS jobs retain one platform-specific skip:
Windows sharing semantics are tested on Windows, and POSIX exclusive rename on
Linux/macOS. Hosted Windows could create symbolic links; the local account's
additional symlink skip therefore does not appear in these hosted counts.

| Target | Windows Server 2025 x64 | Ubuntu 26.04.1 x86-64 | Native macOS 26.7.2 arm64 |
| --- | --- | --- | --- |
| Python 3.10 | 3.10.11 | 3.10.22 | 3.10.11 |
| Python 3.11 | 3.11.9 | 3.11.18 | 3.11.9 |
| Python 3.12 | 3.12.10 | 3.12.16 | 3.12.10 |
| Python 3.13 | 3.13.17 | 3.13.18 | 3.13.17 |
| Python 3.14 | 3.14.10 | 3.14.10 | 3.14.10 |
| Python 3.15 | 3.15.2 | 3.15.2 | 3.15.2 |

These are actual runner/interpreter observations, distinct from the earlier
wheel-resolution checks and local WSL runs. They do not verify older macOS targets,
Intel Macs, every Linux distribution or real private archives on another research
computer. The ordinary hosted tests use synthetic offline fixtures without private
archives, publisher data downloads or credentials. Dependency installation remains
network-dependent; the offline suite's data operations do not require publishers.

The Python 3.10 GIS jobs emit four upstream PyProj/NumPy scalar-conversion
deprecation warnings in the coordinate-operation test. Its results passed on all
three OS runners. No warning filter or statistical/geometric conversion was added
to hide them. This compatibility warning remains documented rather than presented
as a failing data-integrity check.

The README and current installation, GIS, limitations, roadmap and release-audit
guides now reflect the hosted evidence. Manual documentation and live workflows
receive ten-minute limits before their remaining checks. Their source/report push
uses a skip marker to avoid repeating the successful 40-job matrix. Public asset
recovery and publication gates remain unresolved. Earlier staged artifact hashes
identify their earlier builds; rebuilding after the real asset pin and final
release metadata is still mandatory.

#### Separate hosted documentation and live checks

The accurate platform guides and bounded manual workflows were committed as
[00f4b0fa0be93c901685c4f592750c21bf46b8e9](https://github.com/kasimntale/UGData/commit/00f4b0fa0be93c901685c4f592750c21bf46b8e9).
Its skip marker avoided another full matrix. Two single-job Ubuntu checks then ran
once against that commit:

| Check | Actual result | Run |
| --- | --- | --- |
| Updated documentation | Passed; strict build 0.45 s, 38 pages, 2,288 internal links/resources, 11 YAML files parsed, dependency check clean | [47818638872](https://github.com/kasimntale/UGData/actions/runs/47818638872) |
| Explicit direct-publisher integration | 29 passed in 143.17 s; dependency check clean | [47818614713](https://github.com/kasimntale/UGData/actions/runs/47818614713) |

The live run covers the 26 WDI, one UBOS and two historical geographic records.
Its WDI fixture explicitly selects the publisher adapter; a local cache or future
public asset cannot substitute for that source check. Publisher retrieval was
performed on hosted Ubuntu only, distinct from the three-OS offline matrix.
No dataset artifact was uploaded or mirrored; source downloads remained ephemeral
within the private test runner. No retry workflow or failed-job rerun was necessary
after the focused documentation fix.

The successful 40-job run's started/completed timestamps sum to 24.88 elapsed job
minutes: 418 seconds on Ubuntu, 791 on Windows and 284 on macOS. These are execution
durations, not an invoice, account balance or billing-rounding calculation. The
approved additional spend remains USD 0.00 under the user's manually confirmed
control. No allowance-exhaustion error was observed, no spending setting was
changed, and no paid capacity or subscription upgrade was requested.

Final stage status: the authorized private CI work is complete. The first failed
run remains recorded, its two confirmed generator defects are fixed, and current
matrix/documentation/live checks passed. Production modules, both dataset-pin
inventories and quality inventories retain an empty diff against the Phase 5
checkpoint. All 29 records and original statistical/spatial observations remain
pinned. The repository was rechecked as private after execution.

Public release remains **NO-GO** until separately authorized visibility/distribution,
the actual WDI public asset and trusted pin, independent empty-cache public recovery,
security reporting and publisher setup, final artifact rebuilding/review, and
documentation/package publication approval. Older macOS targets, Intel Macs,
second-machine private archive restoration and incomplete native-library advisory
coverage remain disclosed limitations. No public deployment or publication has
been performed.

## Initial local verification appendix (historical artifacts)

### Staged artifacts

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| ugdata-0.1.0-py3-none-any.whl | 78,206 | `37c345e4207eb3d3dc38f11c52cb2b5eb42b8792d180b33a2092533e3d37a204` |
| ugdata-0.1.0.tar.gz | 199,171 | `f0172a19ac61d6fe106c9d1a60682ca3cb9c525562ad0f187c1485f651bc0664` |

Two sequential builds using setuptools 84.2.1 and SOURCE_DATE_EPOCH=1796623158
produced byte-identical files. Python sources, README, license, citation and project
configuration inside the sdist were compared with the working tree. They matched.
The normalizer preserves member contents while setting tar/gzip timestamps. These
hashes identify local review artifacts and will change after the real asset pin.

### Completed test runs

| Environment/check | Actual result |
| --- | --- |
| Windows CPython 3.12.10 base offline suite | 175 passed, 5 skipped, 18.94 s |
| Windows CPython 3.12.10 GIS offline suite | 213 passed, 2 skipped, 25.73 s |
| Windows CPython 3.14.6 GIS offline suite | 213 passed, 2 skipped, 59.00 s |
| Ubuntu WSL CPython 3.12.3 base offline suite | 176 passed, 4 skipped, 54.28 s |
| Ubuntu WSL CPython 3.12.3 GIS offline suite | 214 passed, 1 skipped, 118.44 s |
| Final explicit publisher integration | 29 passed, 32.26 s |
| CFF 1.2.0 schema | Passed |
| Dependency wheel resolution | 18 successful Python/OS targets |
| Strict documentation build | Passed, 38 HTML pages |
| Local site links/resources | 2,283 verified |
| Browser | Passed at 1366×900 and 390×844 |

Windows GIS skips cover account permission for symlink creation and POSIX exclusive
rename. Base suites additionally skip GIS-only cases. Ubuntu WSL skips Windows
sharing semantics. The macOS dependency target used arm64 with a deployment target
of 14.0 configured. Resolution is not runtime execution. No native macOS or hosted
result is inferred from it.

The three cleared notebooks executed with network connections disabled in their
kernels. All six tutorial workflows, including optional plots, executed using the
verified local cache. Stored notebook outputs and execution counts remain cleared.
The Jupyter local transport warning remains a documented test-environment limitation.

The initial archive helper expected a shorthand license name. It was corrected to
the existing catalog's full license descriptor without changing any dataset record.
Early browser automation used input filling without the theme's keyup event and an
ambiguous mobile button selector. The final checks use actual keyboard events and
the labelled navigation button. The mobile catalog overflow and optional external
highlighter were actual site issues and were corrected before final browser acceptance.

### Installation, recovery and security receipts

Clean Windows CPython 3.12.13 environments installed the final source distribution
without GIS dependencies and the final wheel with GIS dependencies. Dependency
consistency checks passed. The base environment contained five runtime packages;
the GIS environment contained eleven. Importing UGData did not eagerly import GIS
libraries. Twine strict metadata checks passed for both distributions.

The base acceptance run restored the genuine Phase 3 archive in 0.429 seconds,
loaded all 27 statistical datasets in 3.728 seconds and completed quality audits in
2.582 seconds. It exercised comparison, filtering and safe aggregation; peak process
memory was 97.4 MiB. GIS acceptance restored the genuine Phase 4 spatial archive,
retained five features and exercised geometric utilities. Real statistical joins
remained blocked with 168 unmatched records and zero approved crosswalk links.
The synthetic join took 0.0633 seconds; peak process memory was 159.2 MiB. These
are acceptance-run measurements, not repeatable performance benchmark claims.

A separate temporary private archive round trip restored all 29 objects. Its size
was 6,332,753 bytes. Offline loading verified 14,352 statistical rows, 13,934
populated values, 418 nulls and five spatial features. The temporary archive was
removed after verification. It is distinct from the WDI-only publication candidate.
The clean 0.1.0 local release simulation retrieved that WDI candidate in one mocked
transport request and loaded all 1,716 WDI rows offline. No public recovery is
implied by either test.

Final Ruff linting and formatting passed for 119 Python files. The final source
scan covered 143 current Git-visible files and 185 reachable historical blobs,
with zero configured findings. Distribution inspection checked 132 source-archive
members and 30 wheel members without finding private archives, dataset artifacts,
credential patterns or absolute local user paths. This is bounded pattern-based
inspection, not proof that every conceivable disclosure is absent.

Zizmor 1.33.1 offline analysis returned zero findings across four active workflows
and three explicitly supplied inactive publication templates. Pip-audit 2.10.1
returned no known vulnerabilities for the ten third-party runtime distributions
in the clean GIS environment. UGData itself was skipped because 0.1.0 is unpublished.
The explicit environment path was used despite the audit tool's interpreter warning.
These results do not cover every development dependency or bundled native library.

Both inspected Windows and WSL GIS environments reported GDAL 3.12.4, GEOS 3.14.1
and PROJ 9.8.1, including the GDAL wheel's own PROJ. GeoPackage was available;
HDF4, HDF4Image and netCDF drivers were absent. The current NVD query and remaining
native-library limitations are described above. Checks were performed on
2026-12-07. A WSL systemd user-session startup warning did not prevent the recorded
test runs from completing successfully.

An earlier sandboxed scanner/workflow recheck could not start through the development
.venv. The initial diagnosis of a missing system interpreter was incorrect: an
authorized unsandboxed version check subsequently returned Python 3.12.10. The
launch failure was restricted access to that interpreter. The scanner/workflow
checks had passed through isolated release/documentation environments. No virtual
environment rebuild is required merely because of that sandbox error. Python
3.13 local diagnosis likewise required authorized access to its system interpreter.

## Final public distribution stage — 7 December 2026

This appendix supersedes the historical visibility, recovery, publication-template
and artifact status above. The user explicitly authorized public source exposure,
the identified WDI archive and Pages deployment, while retaining a USD 0.00
additional-spending cap and a separate package-index approval boundary.

### Public identity, repository and security checks

The public source is [kasimntale/UGData](https://github.com/kasimntale/UGData).
GitHub recognizes its MIT software license. Its description and topics identify
reviewed Uganda data, Python, provenance and reproducibility; its homepage points
to the verified documentation site. The community profile reports 100% and exposes
the conduct, contribution and security files. Ntale Kasim remains the public author
and lead maintainer; conduct reporting uses the supplied kasimntale2@gmail.com.
The project is independent of the government, UBOS and the World Bank.

[Private Vulnerability Reporting](https://github.com/kasimntale/UGData/security/advisories/new)
was enabled and its API state verified as enabled. No test vulnerability report
was submitted. Immutable releases were also enabled and verified before publication.

Before exposure, the current-file/reachable-history scan covered 143 files and
276 historical blobs with zero configured findings; 82 existing private CI job
logs were separately scanned, also without configured findings. A subsequent
review of the publication changes covered 146 files and the same 276 blobs.
The final source scan covers 147 files and 297 reachable blobs, with zero findings.
These are bounded token/key/path/prohibited-artifact checks, supported by review,
not proof that every possible secret or legal issue is absent. Forty successful
final matrix logs were inspected, with no configured token, key or private laptop
path findings; two initially unavailable log downloads succeeded on retry.

Zizmor 1.33.1 returned zero findings for the seven active workflows and three
explicitly supplied release templates. YAML validation parsed 14 workflow,
template and issue-form files with duplicate-key rejection. Ruff lint and
formatting passed for 120 Python files. Pip-audit 2.10.1 found no known Python
vulnerabilities in the final clean GIS runtime: ten third-party distributions,
with unpublished UGData skipped. The audit explicitly targeted that environment;
the tool's warning about a different active interpreter did not change its target.

This does not certify native GIS libraries vulnerability-free. The final Windows
installation reports GDAL 3.12.4, GEOS 3.14.1 and PROJ 9.8.1. The native advisory
assessment and absent affected HDF4/netCDF drivers remain documented in
docs/native-audit.md. No security protection was disabled to complete verification.

### Authorized WDI release and actual public recovery

All 26 fresh World Bank rights-metadata comparisons matched the reviewed license,
provider and rights-note fields, with zero errors or changes. Distribution relies
on the exact World Bank WDI series' CC BY 4.0 labels, dataset additional terms,
original-provider attribution and applicable downstream acknowledgement. The
internet/mobile releases retain explicit ITU credits. Direct ITU DataHub products
have different terms; this publication neither redistributes those products nor
claims that all ITU data carry the WDI license. No separate private ITU agreement
or unrestricted legal guarantee is asserted.
[World Bank dataset terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets)
and [public licenses](https://datacatalog.worldbank.org/public-licenses) remain
part of the reviewed evidence.

| Published item | Actual identity or result |
| --- | --- |
| Immutable data release | [data-wdi-2026-12-07](https://github.com/kasimntale/UGData/releases/tag/data-wdi-2026-12-07) |
| Release ID | `472291037` |
| ZIP asset ID | `845550762` |
| Trusted download API | `https://api.github.com/repos/kasimntale/UGData/releases/assets/845550762` |
| ZIP bytes | 526,360 |
| ZIP SHA-256 | `1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75` |
| [NOTICE.md](https://github.com/kasimntale/UGData/releases/download/data-wdi-2026-12-07/NOTICE.md) | Asset `845555323`; 18,188 bytes |
| [RELEASE.json](https://github.com/kasimntale/UGData/releases/download/data-wdi-2026-12-07/RELEASE.json) | Asset `845555625`; 2,442 bytes |

The [published ZIP](https://github.com/kasimntale/UGData/releases/download/data-wdi-2026-12-07/ugdata-wdi-reviewed.zip)
is the exact approved archive: 26 reviewed payloads and the authenticated archive
manifest, without UBOS or geographic objects. Additional attribution text accompanies
it without altering the approved ZIP. Only these three data-release assets were
uploaded. The release is non-draft and immutable; it is not a software-package
publication. Its target commit is the preserved 6cf731c checkpoint.

The real numeric API URL, digest and exact 26 dataset/version pairs are pinned in
releases.py. No checksum from an untrusted remote manifest was promoted. The
standard installed-wheel download path was tested from empty working and retained
stores. Its request audit recorded only api.github.com and
release-assets.githubusercontent.com, with zero Authorization or Cookie headers.
It recovered all 26 releases: 1,716 rows, 1,298 populated values and 418 nulls.
All loads then succeeded with socket connections rejected and offline=True.

The same public recovery passed on three hosted operating systems in
[run 47833024690](https://github.com/kasimntale/UGData/actions/runs/47833024690).
This is actual public retrieval, distinct from the retained local simulation.
After final-wheel installation, a WSL process ran inside a Linux network namespace
without external connectivity. Its real connection probe failed with ENETUNREACH;
all 26 releases and 1,716 rows loaded from the freshly recovered cache with no
network requests. The host's global network adapter was not disabled: isolation
applied to the verification process, avoiding disruption of other applications.

### Frozen catalog, statistical integrity and geographic limits

Both reviewed catalog JSON files and both quality inventories remain byte-identical
to the Phase 5 checkpoint. The catalog still has 29 records: 27 statistical releases
and two spatial releases. Genuine offline restoration and an all-29 private archive
round trip verified 14,352 statistical rows, 13,934 populated observations, 418
source nulls and five original spatial features. That temporary private archive
was 6,332,753 bytes and was removed by the test. It was never uploaded.

Filtering, comparison, safe projection aggregation, cache recovery, archive
authentication and provenance checks passed. Unrestricted pandas operations can
still bypass the documented safeguards. No observations, versions, units, nulls
or geographic coordinates were changed to satisfy tests.

The two third-party layers still represent 2017; current district/city polygons
are absent. There are zero approved real statistical-to-spatial links. Real joins
and population densities remained blocked with 168 unmatched statistical areas;
the 1,000-row join/density example used explicitly synthetic data only. The
209,005.97 km² versus 241,512.37 km² surface difference remains unexplained, and
neither establishes official land area. APAA's 9,456 separately reported residents
and unresolved legal administrative classification remain explicit. UBOS and
geographic releases remain direct-source/private-backup only under UGData policy.

### Hosted execution and final regression results

[Public-stage matrix 47832857174](https://github.com/kasimntale/UGData/actions/runs/47832857174)
finished with 40 successful jobs: 18 base, 18 GIS, three packaging/clean-install
jobs and one documentation/lint job. It tested source commit
`56cd7f395930b8fbceb1577e8945b63c629fc84c` on standard Windows, Ubuntu and native
ARM64 macOS runners, with CPython 3.10 through 3.15. Each base job passed 180
tests with four skips; each GIS job passed 218 with one skip. The three Python
3.10 GIS jobs emitted the previously documented four PyProj/NumPy deprecation
warnings; their coordinate tests passed without suppressing the warnings.

The first attempt completed 37 jobs successfully and cancelled three macOS GIS
jobs (3.12, 3.13 and 3.15) before runner assignment. Their step lists were empty,
runner IDs were zero and no execution logs existed. The underlying cancellation
cause was not established. The failed/cancelled-job retry completed those three.
The other 37 successful executions retained timestamps preceding the retry;
the latest-attempt listing contains the combined 40 successful results.
No separate redundant full-matrix dispatch was made.

The final source commit, `4a558fb3aad796ac1880943bd9c3a883a47f8a3b`, changes only
the maintainer archive normalizer, its regression test and contributor instructions
relative to that matrix commit. Runtime modules and dataset pins are identical.
[Final build-only rehearsal 47841565581](https://github.com/kasimntale/UGData/actions/runs/47841565581)
tested this exact source on hosted Ubuntu CPython 3.12.16: 181 base tests passed,
four skipped, actual public recovery passed, strict documentation passed, and
repeated distributions matched. Both the distribution-artifact upload step and
package publishing job were skipped; the run's artifact listing is empty.

The final complete local GIS suite passed **218 tests, two skips, in 30.06 seconds**
on Windows CPython 3.14.6. The extra local skip concerns the account's symlink
privilege; hosted runners exercised that case. The new owner-normalization
regression also passed independently on Windows and in the hosted base run.
The initial sandboxed targeted test could not access pytest's existing temporary
directory; authorized execution passed. An initial new-test Ruff closure warning
was corrected before committing. No failed final required check was ignored.

The separate live publisher result remains **29 passed in 143.17 seconds** on
hosted Ubuntu in [run 47818614713](https://github.com/kasimntale/UGData/actions/runs/47818614713),
source 00f4b0fa0be93c901685c4f592750c21bf46b8e9. Those adapter modules and reviewed
payloads were unchanged; live endpoints were not queried redundantly after the
asset-pin/build-only changes. This is an earlier actual run, not a claimed new
live run against the final commit. Native macOS is now runtime-tested; older
macOS releases, Intel Macs and every possible OS distribution remain unverified.

### Reproducible final artifacts and clean installation

An independent build exposed a genuine source-archive reproducibility defect:
tar members retained the builder's uid/gid and account names. A native Linux
checkout produced the same wheel as hosted Linux, but its source archive differed
because of those fields. The minimal fix clears those ownership fields and their
PAX equivalents while retaining member contents and existing timestamp normalization.
A synthetic regression verifies identical archives from different build accounts.
Windows-mounted file permissions also affected exploratory builds; release builds
therefore use clean native Linux checkouts with Git's ordinary file permissions.
No general archive extraction or complex new packaging format was introduced.

Two native WSL builds and the independent hosted Ubuntu repeated builds now agree
byte for byte, using setuptools 84.2.1, build 1.6.1 and
SOURCE_DATE_EPOCH=1796653449, the final source commit timestamp.

| Final distribution | Bytes | SHA-256 |
| --- | ---: | --- |
| `ugdata-0.1.0-py3-none-any.whl` | 79,042 | `28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2` |
| `ugdata-0.1.0.tar.gz` | 202,560 | `c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046` |

These supersede every historical review-artifact hash above. The final files are
retained locally under dist/. Future publication must select the exact full
source commit above and these hashes; a later report-only commit must not silently
change the release build timestamp. Reproducibility was demonstrated on these
specified Linux environments, not every arbitrary toolchain or filesystem.

Twine strict checks passed. Clean Windows CPython 3.12.13 environments installed
the exact wheel, its geo extra and the source distribution. Base/source installs
contained five runtime packages; GIS contained eleven. Dependency checks passed
in all three. Base imports did not eagerly load GIS. Distribution inspection
checked 133 source files and 30 wheel members without finding credentials, local
checkout paths, private archives, raw datasets or restricted binaries.

Both clean base installations restored the genuine Phase 3 archive, loaded all
27 statistical datasets, completed quality reports and exercised comparison,
filtering and aggregation. The wheel run measured 0.921 seconds to restore,
5.522 seconds for cold recovery/loading, 1.929 seconds for quality reports and
101.5 MiB peak working set. Source-install equivalents were 0.880, 5.456 and
1.908 seconds, with 102.2 MiB peak. GIS acceptance restored the Phase 4 archive,
retained five features, validated geometries and exercised exports and geometric
utilities, peaking at 159.5 MiB. Its synthetic 1,000-row join took 0.0401 seconds.
These are actual single-run acceptance measurements, not repeatable benchmark claims.
The final wheel was also installed and dependency-checked in Ubuntu WSL before
the kernel-isolated offline test. No second physical research machine was used.

Some local setup attempts failed because Ubuntu lacked ensurepip, an install
stalled on Windows-mounted storage, and WSL cleared a temporary environment.
Existing pip bootstrapped an isolated environment in persistent Linux temporary
storage; native Linux source checkouts completed the independent builds. No system
GIS packages, security bypass or paid tool was required.

### Documentation, tutorials and notebooks

The live site is [https://kasimntale.github.io/UGData/](https://kasimntale.github.io/UGData/).
The first deployment passed in
[run 47832983963](https://github.com/kasimntale/UGData/actions/runs/47832983963).
The corrected contributor instructions were deployed from the final source in
[run 47841628129](https://github.com/kasimntale/UGData/actions/runs/47841628129),
with successful build and protected deployment jobs. Only the already authorized
github-pages environment was approved; package environments were not released.

Strict MkDocs verification passed for 38 HTML pages and 2,289 internal links and
resources. Anonymous HTTP checks returned 200 for all 37 ordinary HTML pages and
the search index. Fresh headless Edge contexts at 1366×900 and 390×844 verified
desktop search, mobile navigation, keyboard focus, no missing image alt attributes,
no horizontal overflow on the inspected pages, and the custom missing-page 404.
No JavaScript page errors occurred. Installation instructions correctly distinguish
public source availability from the still-unpublished PyPI package. These are
accessibility basics, not a formal comprehensive accessibility certification.

All six tutorial workflows and optional plots executed using verified local
snapshots. The historical-geography notebook passed first. A subsequent kernel
startup exceeded its 60-second default; only the two remaining notebooks were
retried with 180 seconds for startup, and both passed. Stored notebook outputs and
execution counts remain cleared. Windows selector-thread and local Jupyter TCP
transport warnings remain recorded limitations; no public notebook server was started.

### Cost controls, source history and publication boundary

The user manually confirmed a USD 0.00 Actions spending limit after billing APIs
proved inaccessible. No subscription, paid runner, budget setting or purchased
capacity was changed. The public-stage runs use only standard hosted runners.
GitHub currently documents standard runners in public repositories and Pages
compute as free; this does not constitute access to the owner's invoice or billing
dashboard. Build-only rehearsals uploaded no distribution artifacts. Pages used
its required short-lived site artifacts. The repository's artifact inventory held
only two github-pages objects, totaling 2,116,924 bytes, both expiring on 8 December.
This is a repository storage measurement, not an account-wide billing statement.
[GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

Legitimate earlier checkpoints remain intact. New repository-local commits use
Ntale Kasim and the supplied GitHub no-reply address. The public data pin and
protected workflows were committed as 56cd7f395930b8fbceb1577e8945b63c629fc84c;
the final build correction is 4a558fb3aad796ac1880943bd9c3a883a47f8a3b.
This report is a subsequent documentation-only update. No force push or history
rewrite was used. Relevant changed files are releases.py, three active publication/
verification workflows, their reference templates, the README/security/license/
release guides, contributor instructions, release_build.py and its regression test.
No catalog record was added or changed.

Official PyPI and TestPyPI JSON endpoints both returned 404 for ugdata on this
date. That establishes no public listing, not registration eligibility or name
reservation. The supplied account identities remain user-confirmed; authenticated
account ownership, verified email/2FA and pending-publisher registration still
require the account owner. No publisher was registered by this work.

| Trusted Publisher field | TestPyPI | PyPI |
| --- | --- | --- |
| Account | `kcm256` | `kasim256` |
| Project | `ugdata` | `ugdata` |
| GitHub owner | `kasimntale` | `kasimntale` |
| Repository | `UGData` | `UGData` |
| Workflow filename | `publish-package.yml` | `publish-package.yml` |
| Environment | `testpypi` | `pypi` |

The active workflow is manual-only with publish=false by default. Its protected
testpypi and pypi environments require owner review and restrict deployments to
main; self-review is possible for this individual-maintainer repository and is
not independent two-person approval. Only the publishing job has OIDC token-write
permission. An upload also requires the full reviewed source SHA, both approved
distribution digests and the target-specific approval string. A hash mismatch or
failed test/build gate stops before upload.

**Next explicit approval boundary:** authorize pending-publisher registration and
the TestPyPI upload of the exact reviewed 0.1.0 artifacts after account-owner
verification. Use target=testpypi, publish=true and
approval=publish-testpypi-0.1.0 only after that approval, together with the source
SHA and hashes above. Verify isolated TestPyPI base/GIS installation and public
recovery afterward. Production PyPI registration/upload requires a later separate
approval, target=pypi and approval=publish-pypi-0.1.0. No package has been uploaded
to either index, and no package-index ownership is claimed.

Recommendation: **GO for review of the prepared TestPyPI stage; NO-GO for any
package upload until the owner/account and explicit approval gates are satisfied.**
No confirmed material security, licensing or data-integrity defect remains open
from this work. Geographic gaps, wider OS coverage, physical-machine archive
testing and incomplete native-library advisory coverage remain disclosed limits.

If retrieval fails, stop downstream publication and retain exact evidence. Never
replace the approved ZIP or accept changed bytes by editing a checksum. An
immutable asset cannot be repaired in place; use a reviewed corrected software
pin and a new release if required. For package defects, pause production, inspect
the TestPyPI result, and use a corrective version or yanking where appropriate:
published index versions cannot be overwritten. Revoke any exposed credential
before incident remediation. Preserve the trusted wheel and historical snapshots.
No UBOS/geographic mirroring or new data acquisition is authorized by this release.
