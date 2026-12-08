# Phase 7D: official UGData 0.1.0 release finalization

Verification date: 8 December 2026. **UGData 0.1.0 release finalization is
complete.** Production PyPI, the exact-source immutable GitHub software release,
merged reports/documentation and the corrected public documentation are verified.
The completion report is delivered as the final report-only PR follow-up.

## Authorization and scope

The owner explicitly authorized review/merge of PR #1, publication of the reviewed
Phase 7C report, final documentation commit/PR/merge, the exact-source version
tag, official GitHub software release and protected Pages deployment. No package
version, production functionality, dataset or AI integration was added.
No permanent API credential, paid service, runner upgrade or budget change was
created. Existing account authentication was reused without printing credentials.

## Published URLs and release identity

| Resource | URL or identity |
| --- | --- |
| Production package | https://pypi.org/project/ugdata/0.1.0/ |
| Production version metadata | https://pypi.org/pypi/ugdata/0.1.0/json |
| Repository | https://github.com/kasimntale/UGData |
| Software release | https://github.com/kasimntale/UGData/releases/tag/v0.1.0 |
| Documentation | https://kasimntale.github.io/UGData/ |
| Installation | https://kasimntale.github.io/UGData/installation.html |
| Catalog | https://kasimntale.github.io/UGData/catalog.html |
| API reference | https://kasimntale.github.io/UGData/api.html |
| Separate WDI data release | https://github.com/kasimntale/UGData/releases/tag/data-wdi-2026-12-07 |
| Software version | `0.1.0` |
| Git tag | `v0.1.0` |
| Exact source commit | `4a558fb3aad796ac1880943bd9c3a883a47f8a3b` |
| Annotated tag object | `65cdb6532e8b5430c369d69c5bec06bdcfcb7674` |
| GitHub software release ID | `473385356` |

The tag was absent locally and remotely before creation. Its local peeled target
was checked before publishing, and GitHub's tag/reference API independently
confirmed that target afterward. The tag does not point to a later documentation
commit. No existing tag was overwritten and no force push was used. Earlier
legitimate source/checkpoint authors and history remain intact.

## Approved distributions and software release

| File | Bytes | SHA-256 | GitHub software asset ID |
| --- | ---: | --- | ---: |
| `ugdata-0.1.0-py3-none-any.whl` | 79,042 | `28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2` | 849344630 |
| `ugdata-0.1.0.tar.gz` | 202,560 | `c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046` | 849344935 |

Before finalization, both production files were downloaded again and matched
their approved hashes and the Phase 7C production downloads byte for byte. The
existing attestation receipts reported `OK` for both cryptographic verifications.
The Phase 7C report and actual installation, regression and recovery receipts
were reviewed; their successful results were not inferred from package metadata.

The software release was created as a draft against the verified tag. Only the
two approved production files were attached, with digest checks before and after
upload. The release was then published as **UGData v0.1.0**, stable/latest and
immutable. Anonymous numeric-asset downloads independently matched both approved
files after publication. Release notes in `RELEASE_v0.1.0.md` cover installation,
the catalog, statistical/optional GIS capabilities, recovery, platforms, rights,
provenance, limits and checksums.

The existing WDI release remains separately immutable. Its ZIP asset ID is
`845550762`, 526,360 bytes, with SHA-256
`1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`.
No UBOS data, geographic raw data, private snapshots or credentials were attached.
The software release has exactly the two reviewed package assets.

A final ordinary public pip dry run, outside the checkout with isolated pip
configuration and no cached downloads, selected UGData 0.1.0 from production
PyPI with the approved wheel digest. It did not change installed packages or
publish another version. The initial sandboxed `git ls-remote` verification
could not connect; the permission-controlled retry succeeded and confirmed the
remote tag's exact peeled source target. No artifact or ref was changed to
resolve that local network restriction.

## Pull request review and merges

[PR #1](https://github.com/kasimntale/UGData/pull/1) contained only
`PHASE7B_REPORT.md`, 284 added lines, at head
`3757744819aba6c3ad535924921f5896fe9eb379`. Review, inline-comment and issue-comment
lists were empty; its skipped-CI documentation commit had no check runs. The
complete report was reviewed, marked ready and squash-merged normally. Merge
commit: `7d3cebf0b69d055e3adc53c575e2761fe4a1c720`.

[PR #2](https://github.com/kasimntale/UGData/pull/2) publishes the unchanged
reviewed Phase 7C report, final release notes, README, CHANGELOG and eight guide
pages. Its head is `6c70dd6c4038e83dd08df2e641cea67464dc112d`; the complete
12-file diff is Markdown only (563 additions, 40 deletions). It excludes all
runtime modules, package metadata, workflows, raw data and local evidence.
The report-only main update was integrated with a normal local merge; no rebase
or force push rewrote legitimate history. Both branch and PR workflows finished
successfully with 40 jobs each. Final review/comment lists remained empty and
GitHub reported the PR clean/mergeable. It was squash-merged with its expected
head checked; merge commit: `34d3cb0a4e734cd7dd7183f5c135cb1d66da4860`.

## Documentation content and validation

README and installation documentation now give public commands `pip install
ugdata` and `pip install "ugdata[geo]"`, with platform-specific virtual-environment
examples. Production PyPI, documentation, catalog, repository and software-release
links use the actual public destinations. PyPI version and GitHub CI badges use
their live public SVG endpoints; both returned HTTP 200 and the PyPI badge showed
0.1.0. No download counts, endorsements, adoption numbers or popularity claims
were invented. Licensing, recovery checksums, source nulls and geographic limits
remain explicit.

The approved PyPI package's historical pending-publication description is
unchanged. Repository/site documentation changes are separate from the immutable
0.1.0 distributions. Earlier phase reports remain chronological records, including
the approval boundaries that applied when they were written.

Local strict MkDocs build passed in 11.35 seconds. Generated catalog/API consistency
and the site checker passed: 38 HTML pages and 2,289 internal links/resources.
The production-installed GIS regression suite passed **218 tests, two platform
skips, in 15.10 seconds**. Skips concern Windows symlink privileges and the
POSIX-only exclusive-rename case. Configured secret/path/data-pattern checks and
whitespace checks passed for all 12 documentation files. No failing test or
release gate was suppressed.

Hosted branch and PR runs are
[48013504559](https://github.com/kasimntale/UGData/actions/runs/48013504559) and
[48013557456](https://github.com/kasimntale/UGData/actions/runs/48013557456).
Both runs passed all 40 jobs: 18 base, 18 GIS, three packaging/clean-install and
one documentation/lint job, spanning Windows, Ubuntu and native Apple Silicon
macOS with Python 3.10–3.15. Representative build/runtime logs were read and
retained, including Windows base, macOS GIS, Ubuntu packaging and documentation.
The inspected hosted macOS GIS job passed 219 tests with one skip; local 218/two
skips reflect the additional account-specific Windows symlink restriction.

## GitHub Pages deployment

The existing `pages.yml` workflow was dispatched with
`approval=publish-documentation` from merged documentation commit
`34d3cb0a4e734cd7dd7183f5c135cb1d66da4860`:
[run 48014422469](https://github.com/kasimntale/UGData/actions/runs/48014422469).
The build passed generated catalog/API checks, parsing of 14 workflow/template/
issue YAML files with duplicate-key rejection, strict MkDocs and all 38 pages/
2,289 internal links/resources. Its logs were read. The one-day Pages artifact
is `16147051590`, 1,060,533 compressed bytes.

The owner approved the existing `github-pages` environment gate
(`29857980164`, required reviewer `kasimntale`, main-only deployment policy).
The approvals API records that owner review. Both build and deploy jobs succeeded;
deployment logs reported success at 07:57:48 UTC and the public Pages URL above.
No environment bypass was used. Anonymous HTTP checks passed all 37 ordinary
HTML pages plus the search index; production and TestPyPI JSON endpoints also
returned HTTP 200.

The first full live browser pass detected a real mobile layout defect on
`public-release.html`: its new checksum table forced a 647px document at a 390px
viewport. Desktop pages and the mobile installation/catalog/API checks had passed.
The failure and screenshot/DOM evidence were retained rather than suppressing
the assertion. The theme applied `overflow-wrap: break-word` to inline code,
overriding the cell's `anywhere` rule and retaining the digest's minimum width.
A one-property experiment proved that explicit `td code { overflow-wrap:
anywhere; }` restored a 390px document without changing checksum text.

[PR #3](https://github.com/kasimntale/UGData/pull/3) isolated that one CSS-property
fix plus a changelog entry (three additions, one deletion). The rebuilt site
passed strict MkDocs in 11.62 seconds, 38-page/2,289-link checks and actual
loopback browser assertions on the checksum page, catalog, API and installation
guide at both 390px and 1366px. Both hosted runs passed all 40 jobs:
[branch 48016286811](https://github.com/kasimntale/UGData/actions/runs/48016286811)
and [PR 48016360618](https://github.com/kasimntale/UGData/actions/runs/48016360618).
Review/comment lists were empty. The full two-file diff was reviewed and merged
normally at `df1501b2b4eac5cfc411fe71da4b6365e3aa41f5`, with expected PR head
`efa8266b4570a63974199c9036f8ecfdc051c6d6` checked. No package source, dataset
pin, tag or distribution changed.

The corrective Pages run is
[48017324617](https://github.com/kasimntale/UGData/actions/runs/48017324617),
building exact merged commit `df1501b2b4eac5cfc411fe71da4b6365e3aa41f5` with the
same authorization input and unchanged environment protections. Its build passed
all existing checks and uploaded one-day artifact `16149090338` (1,060,626 bytes).
The owner completed a separate review for this new deployment; the approvals API
records `kasimntale` approving `github-pages`. Both jobs succeeded. Deployment
logs reported success at **08:14:20 UTC** for the exact corrected documentation
commit, and the unchanged live no-overflow assertions subsequently passed.

Live browser checks passed at 1366×900 and 390×844: actual production availability
and installation commands, catalog and API access, desktop search/result
navigation, mobile menu, keyboard focus, missing-image-alt check, no horizontal
overflow and the custom missing-page 404. Both checksum texts were asserted
exactly and the mobile checksum-table screenshot was inspected. No JavaScript
page errors occurred. All 37 ordinary HTML pages and the search index returned
HTTP 200 again after the corrected deployment. These checks are accessibility
basics, not a comprehensive screen-reader or WCAG certification.

An optional screenshot attempt initially selected the theme's hidden keyboard-
shortcut table via `table.last` and timed out. That capture-helper failure was
retained separately; its selector was corrected to the visible semantic table
with the SHA-256 header. Layout assertions were not weakened. This harness fix
required no site, package or release change. There are no remaining failed
required checks.

## Data integrity and security protections

All production source modules, both catalog manifests, the WDI pin and
pyproject metadata remain byte-identical to the exact release source. A current
production-installed inventory still reports 29 dataset/version/digest tuples.
No pin or raw observation was changed by finalization.

Phase 7C actual production acceptance covers base/GIS/source installations,
29-dataset discovery, anonymous 26-release WDI recovery, all 1,716 offline WDI
rows/1,298 populated/418 nulls, private restoration of all 27 statistical releases
(14,352 rows/13,934 populated) and five geographic features. Provenance, notices,
safe projections and blocked unsupported real joins passed. These receipts remain
available with the Phase 7C report; Phase 7D adds the regression/public-identity
checks above rather than relabelling earlier full recovery as a new run.

Initial authenticated reads verified required `kasimntale` review and main-only
deployment policies on `pypi`, `testpypi` and `github-pages`, Private Vulnerability
Reporting enabled, and immutable releases enabled. The repository's main branch
was already unprotected with no rulesets; this absence was not represented as an
active branch-protection rule. No existing protection was added, removed or
weakened. Final authenticated snapshots after the corrected deployment matched
the initial environment, branch/ruleset, private-reporting and immutable-release
settings exactly. Existing self-review/administrator-bypass capabilities were
retained; neither was used to bypass an owner gate.

## Remaining limitations and costs

The two geographic layers represent 2017. Current district/city boundaries and
real population-density joins remain unsupported. The surface discrepancy and
APAA administrative classification remain unresolved; neither polygon surface
establishes official land area. pandas/GeoPandas operations can bypass safeguards.
UBOS/geographic mirroring remains outside approval. Native-library review covers
the inspected builds and drivers, not every transitive component or platform;
known GDAL reader advisories and absent affected readers remain documented.
Older macOS targets, Intel Macs and a second physical research-machine restore
remain unverified. No new dataset, package version or AI work was started.

Only standard runners in the public repository and required short-lived workflow
artifacts were used. No paid service, larger runner, purchased capacity or billing
change was requested. The owner-confirmed USD 0.00 additional-spending cap remains.
GitHub documents standard public-repository and Pages runners as free; account-wide
invoice visibility is not claimed. [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

## Recommended maintenance and community adoption

- Triage reproducible issues and documentation corrections; ask for package/data
  versions, checksums and a minimal example without private data. Keep a small
  public list of beginner-friendly documentation/example tasks.
- Retain the security policy and private vulnerability route, periodically review
  current Python/native advisories, and recheck actual native drivers whenever
  dependencies change. Use a distinct corrective version for changed package
  content. [GitHub security-policy guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/add-security-policy)
- Review proposed source/data updates separately, preserve historical pins and
  notices, repeat empty-cache/offline/private-restore acceptance, and never promote
  mutable upstream bytes by silently replacing checksums.
- Introduce UGData through reproducible population/economic tutorials, release
  links and attribution examples. Invite feedback from Ugandan research, teaching
  and civic-data communities only through owner-approved outreach; do not imply
  institutional endorsement or fabricate uptake metrics.
- Keep scope focused on the existing catalog. Seek real administrative evidence
  and redistribution clearance before considering geographic crosswalks or new
  mirrors. Consider separately reviewed required-CI branch protections as future
  governance work; do not change policies during this frozen release.

These are recommendations, not new schedules, outreach, features or spending
commitments. No external messages or recurring automations were created.

## Completion assessment

The exact-source tag and immutable GitHub software release are public, production
files retain both approved hashes, all 29 pins and runtime source are unchanged,
PRs #1/#2/#3 are merged, both protected Pages deployments succeeded after owner
approval, and the corrected live site passed all requested checks. No restricted
raw data was published. The Phase 7C report and final release notes are public
through PR #2. Existing protections remain active as originally configured.

This report-only final follow-up contains no production code, styling, dataset,
workflow or deployed-page change. It uses a reviewed documentation PR and an
explicit `[skip ci]` commit to avoid repeating already successful full matrices
for a root report. No required branch status check exists to bypass; normal
workflow definitions and protected deployment/publication gates are unchanged.
Report facts were reconciled with actual API receipts, downloaded bytes, test
logs/XML, public HTTP/browser results and before/after configuration snapshots.
Configured secret/path/data-pattern and whitespace checks passed.

Detailed local evidence remains under ignored `.work/phase7d/`; earlier clean
install/recovery environments and receipts remain identified under Phase 7C.
The original failed mobile check, narrow diagnosis, correction and capture-helper
failure are preserved alongside successful final checks. This report does not
erase accepted geographic/native/coverage limitations or earlier phase history.

The initial completion report was published and merged through
[PR #4](https://github.com/kasimntale/UGData/pull/4), commit
`7c3b584414963729dad86906e3938895d35bf95a`. Final text verification exposed a
PowerShell default-decoding issue: the report itself matched when read explicitly
as UTF-8, while three separators and one version-range dash in the generated
release-note prose needed normalization. Only those characters were corrected
in `RELEASE_v0.1.0.md` and the GitHub release body, with another documentation-only
PR. Immutable-release title/notes edits are allowed separately from the locked
tag and assets; before/after assertions confirmed the exact source and both
approved asset hashes unchanged. No site or package redeployment was needed for
that prose-only correction. [Immutable release protections](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)

**Stop at the completed UGData 0.1.0 release boundary.** No new package version,
dataset pin, production functionality, AI integration, paid infrastructure or
unapproved outreach follows from this finalization.
