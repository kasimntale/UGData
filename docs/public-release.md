# Public distribution and package publishing

UGData source is public at [kasimntale/UGData](https://github.com/kasimntale/UGData).
Ntale Kasim is the author and lead maintainer. Version 0.1.0 is published on
[production PyPI](https://pypi.org/project/ugdata/0.1.0/) and
[TestPyPI](https://test.pypi.org/project/ugdata/0.1.0/). The configured documentation URL is
[kasimntale.github.io/UGData](https://kasimntale.github.io/UGData/). Actual deployment
and acceptance results are recorded in the Phase 7 and Phase 7C reports.

## Reviewed public WDI archive

The [immutable data release](https://github.com/kasimntale/UGData/releases/tag/data-wdi-2026-12-07)
contains exactly 26 WDI releases and 1,716 source rows, with 418 original nulls.
The ZIP is 526,360 bytes. Its numeric asset ID is **845550762**, and its SHA-256 is
`1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`.
The trusted client URL is
`https://api.github.com/repos/kasimntale/UGData/releases/assets/845550762`.

NOTICE.md retains World Bank and original-provider attribution, including ITU,
license/terms links and downstream obligations. RELEASE.json records exact
membership and the ZIP identity. Neither remote metadata nor a mutable tag is a
trust anchor: the installed catalog supplies the reviewed digest and identities.
UBOS and geographic raw data are excluded. [Rights review](licensing.md)

An independent anonymous transfer authenticated the real published bytes and all
reviewed manifests. Normal downloads from an empty cache restored all 26 objects;
offline loads retained 1,716 rows, 1,298 populated values and 418 nulls. Original
dataset versions, payload checksums and acquisition dates remain unchanged.
No GitHub account or token is required for this public archive.

Run `python -m maintainer.release_data verify-reviewed` from the source checkout
to exercise installed trusted pins in temporary empty cache/retention storage,
then check all WDI rows offline. The separate manual `public-recovery.yml`
workflow performs this check on standard macOS, Ubuntu and Windows runners.
Ordinary regression CI remains independent of real data downloads.

## Trusted Publisher settings

The account owner confirmed verified email, two-factor authentication and the
exact publishers below for `kasim256` on PyPI and `kcm256` on TestPyPI. The
authorized 0.1.0 publications succeeded through these protected OIDC workflows.
Future registrations, uploads and changed versions need their own authorization.

- [PyPI account Publishing](https://pypi.org/manage/account/publishing/)
- [TestPyPI account Publishing](https://test.pypi.org/manage/account/publishing/)

| Form field | PyPI | TestPyPI |
| --- | --- | --- |
| Account login | `kasim256` | `kcm256` |
| Project name | `ugdata` | `ugdata` |
| Owner | `kasimntale` | `kasimntale` |
| Repository | `UGData` | `UGData` |
| Workflow name | `publish-package.yml` | `publish-package.yml` |
| Environment | `pypi` | `testpypi` |

Enter only the workflow filename. Its active path is
`.github/workflows/publish-package.yml`. The owner field identifies the GitHub
repository owner, not the index account. A pending publisher neither creates a
project nor reserves its name. First successful upload creates the project.
Registration and upload require the applicable approval.
[PyPI pending publishers](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)

## Manual workflows and approval boundary

`pages.yml` deploys the static site only when explicitly dispatched with
`approval=publish-documentation`. Its `github-pages` environment requires owner
review and is restricted to main. No package-index action is part of Pages.

`publish-package.yml` defaults to **build only**. Supply the full reviewed
`source_sha`, `target=testpypi` and `approval=build-0.1.0`, with `publish=false`.
All release/data/test/documentation gates still run. Two normalized builds must
agree byte for byte. A build-only run uploads neither distribution artifacts
nor packages and skips the publishing job.

Only after separate upload approval may a run use `publish=true` and
`approval=publish-testpypi-0.1.0` or `approval=publish-pypi-0.1.0`, matching the
selected target. It must also supply the individually approved
`wheel_sha256` and `sdist_sha256`. A mismatch stops before upload.
The explicit source commit must be a main-branch ancestor, so later report-only
commits cannot silently change the approved source or archive timestamp.

The `testpypi` and `pypi` GitHub environments require owner review and main-branch
deployment policies. The sole maintainer can review their own run; this is not
independent two-person approval. OIDC `id-token: write` belongs only to the
publishing job, after environment review. Index usernames, passwords and long-lived
API tokens are unnecessary in workflows. TestPyPI uses
`https://test.pypi.org/legacy/`; production uses the action's PyPI default.
[OIDC requirements](https://docs.pypi.org/trusted-publishers/using-a-publisher/)

## Verification, contacts and rollback

Production publication succeeded in
[run 48009470093](https://github.com/kasimntale/UGData/actions/runs/48009470093),
after owner approval of `pypi`. Both index files match the approved source
`4a558fb3aad796ac1880943bd9c3a883a47f8a3b` and the exact approved digests:

| File | SHA-256 |
| --- | --- |
| `ugdata-0.1.0-py3-none-any.whl` | `28f09bf2b6ec5fbf0840d6e7706e6ce08d13b6092e60ac35274bc0875f9f03c2` |
| `ugdata-0.1.0.tar.gz` | `c6e9fef486dccb922f25d9357353245b28a40e3ed966a794ef6a459924f21046` |

These immutable packages retain historical README publication wording. Updated
repository/site documentation is separate and must not be uploaded as changed
0.1.0 package content. The published
[`v0.1.0` software release](https://github.com/kasimntale/UGData/releases/tag/v0.1.0)
and its tag use the source commit above, independently of later documentation
merges. The GitHub release attaches only the exact approved wheel and sdist and
is separate from the immutable WDI data release. Documentation deployments use
the protected manual Pages workflow. Future releases and deployments still need
the applicable owner authorization and environment review.

The Phase 7 report records exact source commits, hosted environments, distribution
hashes and remaining approvals. Preserve compatible trusted wheels with historical
archives. The data catalog remains frozen at 29 records.
New commits use Ntale Kasim and the confirmed GitHub no-reply address; legitimate
earlier checkpoint authors remain intact.

Report conduct concerns to [kasimntale2@gmail.com](mailto:kasimntale2@gmail.com).
[Private Vulnerability Reporting](https://github.com/kasimntale/UGData/security/advisories/new)
is enabled. Avoid disclosing security problems or restricted data in public issues.

If retrieval or verification fails, stop publication and preserve logs, asset IDs,
reviewed bytes and digests. Never change a checksum to accept unexpected content.
Published immutable assets cannot be edited as a repair. Correct a mistaken pin
through reviewed software, with a new release if the package was already uploaded.
TestPyPI and PyPI versions cannot be overwritten; a defective public package may
require yanking and a corrective version. Revoke exposed credentials before
history remediation. Keep the additional spending cap at USD 0.00.
