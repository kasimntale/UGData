# Preparing the initial public release

Version 0.1.0 is staged locally and remains subject to release approval. Ntale Kasim
is the supplied public author and lead maintainer. The intended repository is
[kasimntale/UGData](https://github.com/kasimntale/UGData), currently verified as
private. The documentation configuration targets
[GitHub Pages](https://kasimntale.github.io/UGData/). These links establish the intended
locations. Public availability is verified separately after approved deployment.

## Local verification

Run offline tests, generated-reference checks, strict MkDocs and the local site
checker. Execute tutorials/notebooks from a verified cache. Build twice with the
reviewed SOURCE_DATE_EPOCH using maintainer.release_build, compare both distributions
and install them in isolated base/GIS environments. Inspect source and wheel members
before proposing publication.

The frozen production modules and all 29 records are compared against checkpoint
1c00c8ecc2bc1e10d25c3f6a326fdd84938567b8. History scanning covers Git-visible files
and reachable blobs. The scan has finite pattern coverage and needs manual review.
Existing Codex commits identify local technical checkpoints. Public software credit
uses Ntale Kasim. New commits use the repository-local identity Ntale Kasim with
the confirmed no-reply address `183420232+kasimntale@users.noreply.github.com`.

## WDI recovery asset

Prepare an attributed local archive using
`python -m maintainer.release_data prepare --source-dir PATH --output OUTPUT`.
The command selects only the 26 reviewed WDI records, authenticates the archive,
restores it and checks 1,716 rows with ordinary network connections disabled.
The output directory also contains NOTICE.md and RELEASE.json. Raw UBOS and
geographic artifacts are excluded. RELEASE.json records local preparation and
cannot authorize a remote manifest or supply a trust anchor.

After explicit release-asset authorization, create the approved immutable data
release and upload the locally reviewed archive and notices. If using the inactive
WDI workflow template, an existing approved tag and the locally calculated ZIP
digest are required. It can reproduce matching bytes from reviewed publisher
endpoints and stages a draft. A changed publisher response stops the job. If
historical bytes are no longer served, use the already verified local archive
through the separately approved maintainer upload operation.

Publishing the draft requires its own approval. Capture the actual numeric asset
identity from GitHub, then run `python -m maintainer.release_data verify-public`
with its real API URL and locally reviewed SHA-256. This command authenticates the
entire archive, exact membership and original objects, then verifies offline loads
in fresh temporary storage. It performs network access only when explicitly
invoked. The public client catalog pin is a separate code review and package rebuild.
Simulation results cannot complete this gate. [Distribution policy](snapshots.md)

After the trusted pin is installed, `python -m maintainer.release_data verify-reviewed`
tests normal download entry points in empty cache and retention directories and
then checks every WDI row offline. The package publishing template requires this
actual public recovery check before it can upload distributions.

## Trusted Publisher settings

Ntale Kasim confirmed individual accounts `kasim256` on PyPI and `kcm256` on
TestPyPI. Account creation is user-confirmed; authenticated publisher registration,
2FA and package ownership after first publication have not been independently
verified. The target package remains `ugdata` on each index.

Sign in to the corresponding account, open its Publishing page and select the
GitHub Actions pending-publisher form if the project does not exist yet:

- [PyPI account Publishing](https://pypi.org/manage/account/publishing/)
- [TestPyPI account Publishing](https://test.pypi.org/manage/account/publishing/)

| Form field | PyPI | TestPyPI |
| --- | --- | --- |
| Account to sign in with | `kasim256` | `kcm256` |
| PyPI project name | `ugdata` | `ugdata` |
| Owner | `kasimntale` | `kasimntale` |
| Repository name | `UGData` | `UGData` |
| Workflow name | `publish-package.yml` | `publish-package.yml` |
| Environment name | `pypi` | `testpypi` |

Enter the workflow filename only, without a directory or the workflow's display
title. After separately approved activation its exact path must be
`.github/workflows/publish-package.yml`. The local template currently lives at
`.github/release-templates/publish-package.yml` and cannot run there. The GitHub
owner field refers to the repository owner, not the index login.

A pending publisher does not reserve the package name or create a package. Its
first successful upload creates the project and converts the pending publisher.
If `ugdata` already exists under the confirmed account, configure the same fields
under that project's Publishing settings instead. Do not attempt an upload to
establish ownership without release approval.
[PyPI pending-publisher documentation](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)

The publishing job already requests `id-token: write` and selects the exact
environment from its `target` input. TestPyPI uses
`https://test.pypi.org/legacy/`; PyPI uses the action's default endpoint. No index
username, password or long-lived API token belongs in the workflow. Register each
index separately and retain 2FA and account recovery controls.
[PyPI OIDC workflow documentation](https://docs.pypi.org/trusted-publishers/using-a-publisher/)

## Workflow activation

The three templates in .github/release-templates are inactive. Before copying them
into workflows, approve the operation and configure protected environments
`wdi-release`, `github-pages`, `testpypi` and `pypi` with required reviewers and the
approved release branch. The package template uses OIDC trusted publishing, separate
build/publish jobs and commit-pinned external actions. Register the exact owner,
repository, workflow filename and environment with each package index. Enable 2FA
on the owning accounts and confirm their actual login identities. The package
publication gate fails while the installed catalog has no approved WDI asset pins.
[PyPI trusted publishing](https://docs.pypi.org/trusted-publishers/)

Check the repository plan before claiming protection is enabled. GitHub Free
supports environments in public repositories; private-repository environments
require an eligible paid plan. Required reviewers have additional plan/visibility
restrictions. Keep the repository private and the publishing workflow inactive
until an approved configuration can enforce the reviewed release controls. Do not
make the repository public or remove the environment binding to work around this.
[GitHub environment availability](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)

GitHub Pages requires its publishing source and protected deployment environment
to be configured after approval. Its template only builds and deploys the static
site. The local configuration preserves the confirmed /UGData/ subpath and the
bundled theme. [Pages workflow requirements](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## Outstanding approvals and rollback

The conduct contact is [kasimntale2@gmail.com](mailto:kasimntale2@gmail.com).
The user authorized a history-preserving push to the private repository and hosted
CI execution. Public visibility, packages, dataset assets, Pages and publisher
registration remain outside that approval. Enable and verify
GitHub Private Vulnerability Reporting after the authorized repository/publicity
steps. Public profile or project HTTP responses cannot verify PyPI/TestPyPI account
ownership or guarantee name registration eligibility.

Approve source push/visibility and hosted CI first. Review actual Windows, Ubuntu
and native macOS results. Authorize the WDI-only asset next and verify real public
recovery. Approve Pages deployment, TestPyPI registration/upload and PyPI
registration/upload separately after their prerequisites pass. A final package
rebuilt after the real asset pin will have new hashes and requires review.

If retrieval or release verification fails, pause the remaining operations. Preserve
reviewed bytes, existing asset IDs, hashes and release metadata. Correct access or
configuration using a reviewed change. Do not replace historical source pins to
match unexpected content. A published defective package may need yanking and a
new corrective release. An exposed credential requires revocation and incident
response before history remediation. Preserve legitimate attribution when deciding
whether to retain checkpoint history or publish a reviewed clean export.
