# Phase 6 documentation and release preparation

This phase prepares UGData 0.1.0.dev6 for external developer review. The catalog and runtime feature set remain frozen. Public distribution still requires the identity, authorization, asset and platform steps in the release checklist. The version remains a development release while those first-release requirements are unresolved.

## Baseline and checkpoint

The Phase 5 Windows GIS baseline passed 208 tests with two documented skips in 65.60 seconds. Ruff lint passed and formatting checked 74 files. The local checkpoint is `1c00c8ecc2bc1e10d25c3f6a326fdd84938567b8`, authored with the existing `Codex <codex@localhost>` repository checkpoint identity. It contains the Phase 5 implementation and report. Phase 6 changes are subsequent working-tree changes.

## Documentation website

MkDocs supplies local search, responsive navigation, semantic headings and a static site. The bundled free theme uses system typography, restrained teal navigation, readable tables and visible focus outlines. Material 9.8.2 was evaluated in the isolated documentation environment. Its installed notice announces support ending May 5, 2027. The final docs extra requires MkDocs alone and avoids adding the evaluated theme to project dependencies. Documentation tools remain separate from pandas and the optional GIS extra.

The site includes home, onboarding, installation, quickstart, generated catalog, statistical and geographic analysis, quality, updates, cache, offline recovery, snapshots, exports, API reference, six tutorials, licensing/citation, limitations, troubleshooting, FAQ, contribution, security, changelog and release preparation pages. Existing architecture, UBOS and boundary research guides are reused. Root community documents are rendered through a small hook, preserving one source of truth.

The site builds locally under site/ and has no assigned domain, deployed URL or repository URL. It uses relative page links. Before GitHub Pages deployment, configure the actual site_url and repository subpath and recheck the generated 404 links. No deployment job is present. A manual read-only workflow builds the site and checks local output links.

## Generated catalog and public API

`python -m maintainer.documentation` regenerates docs/catalog.md and docs/api.md directly from the reviewed records and imported public callables. `--check` fails on drift. A new offline regression test invokes the consistency and fenced Python syntax checks. The strict build invokes the same generator check before rendering.

The catalog covers all 29 IDs, including units, original providers, source/populated periods, counts, version, digest, schema, retrieval/update dates, attribution, methodology, source/license evidence and limitations. Unknown metadata stays explicit. Spatial records add feature counts, CRS, geometry types, vintage, provider identity limitations and coverage warnings. Statistical rows, populated observations, source nulls and spatial features are counted separately.

The API reference enumerates every callable exported in ugdata.__all__, the two snapshot functions and all library exceptions in ugdata.errors. It includes actual signatures, existing annotations, defaults, class fields, public class methods, docstrings and family-specific parameter/return/error contracts. The installed default registry is represented by a documented placeholder instead of a machine-specific object address. Functions with unannotated parameters are identified explicitly. Internal parser and publication helpers remain outside the supported reference.

## README and developer experience

The rewritten README introduces the research problem, intended users, development status, local installation, discovery, table comparisons, optional geography, offline recovery, versioning and attribution. It links detailed instructions without inventing badges, public availability or publisher endorsement. Windows onboarding uses an explicit virtual-environment interpreter and requires no activation-policy changes. macOS/Linux commands use a local venv. PyPI commands are marked as dependent on approved publication.

Source documentation distinguishes installed catalog discovery, explicit version selection, materialization of reviewed data, maintainer upstream checks, software upgrades and historical recovery. Troubleshooting covers missing dependencies, platform wheels, source failures, changed responses, corrupt caches, filesystem errors, ambiguous names, unsupported combinations, joins, partial exports and CSV formula protection.

## Tutorials and notebooks

examples/research_tutorials.py implements six workflows with genuine pinned data. They cover population trends, GDP/inflation/modelled unemployment, digital indicators, single-category UBOS projections, historical geometry measurements and reproducible private recovery/export. Plotting is optional. Computed results are printed at execution time. The source data and output observations are excluded from distribution.

The five base workflows executed successfully in the Python 3.12 base environment without GIS. The historical workflow executed with the existing GIS extra. All workflows with population and boundary plots executed in the isolated documentation environment using Python 3.14.6, Matplotlib and GIS dependencies. Their output includes the retained 209,005.97 km² surface warning, a central-region point lookup, representative points and explicit CRS transformation. No real statistical/spatial population join was introduced.

Three cleared notebooks cover population, economic/digital indicators and historical geography. nbclient executed all three from the verified local cache, with ordinary network connections disabled inside each kernel. The stored notebooks retain no outputs, execution counts, private paths or credentials. Execution reports three, five and three content cells respectively. The Jupyter runtime emitted a local TCP transport encryption warning. No remote notebook server was launched. Notebook execution remains a separate explicit step and is excluded from routine site builds.

## Licensing, geography and community preparation

The licensing guide distinguishes MIT code, WDI CC BY 4.0 plus additional terms, ITU credits, UBOS reproduction conditions and ODbL-derived boundaries. Local backup, local export, public mirroring and commercial onward supply retain their reviewed distinctions. The WDI-only asset policy excludes UBOS and geographic mirroring pending separate decisions.

Limitations preserve 2017 geometry vintage, zero approved real crosswalk links, absence of current districts/cities, unsupported real population density, APAA's unresolved classification and separately reported 9,456 census residents. The 209,005.97 versus 241,512.37 km² surface difference remains unresolved. Neither area establishes official land area. Geodesic coordinate distance has no travel-accessibility interpretation.

Added CODE_OF_CONDUCT.md, four issue forms and a pull-request template. CONTRIBUTING.md explains environments, offline/live checks, adapters, source evidence, schema and rights review, generated docs and notebooks. SECURITY.md retains its explicit unresolved public contact. No personal identity or reporting channel was invented. CITATION.cff uses only the verified collective author, software title, development version, description and MIT license. Individual authorship, maintainer contacts and public project location remain publication requirements.

## Verification and release preparation

The final local verification results and artifact digests are recorded below after installation acceptance. Phase 5 and Phase 6 manifests are compared byte-for-byte. The original statistical and spatial private archives remain the recovery inputs. Documentation builds need neither archive.

An early strict build exposed three checkout-relative source links which could not resolve on the site. Those references now use site pages and explicit checkout filenames. A link-checker correction interprets root-relative 404 resources from the site root. Initial notebook formatting and tutorial dataset-name/signature mistakes were corrected before successful execution. An initial build ran while Material was still installing and failed theme discovery. The final theme uses MkDocs' bundled implementation.

The first distribution inspection correctly stopped when the new checker source contained a literal private-key header as its detection pattern. It was detector text. Splitting the pattern in source preserves its runtime check and avoids embedding a complete credential-like marker in the distribution. Acceptance was rerun after rebuilding. An invocation during build-backend installation also emitted a transient distutils import warning. Subsequent checks use the completed environment.

## Automated execution results

| Check | Actual result |
| --- | --- |
| Windows base offline suite, Python 3.12.10 | 171 passed, 5 skipped, 23.79 s |
| Windows GIS offline suite, Python 3.12.10 | 209 passed, 2 skipped, 74.15 s |
| Ubuntu WSL final dev6 GIS wheel, Python 3.12.3 | 210 passed, 1 skipped, 25.69 s |
| Windows live suite | 29 passed, 73.24 s |
| Strict MkDocs build | Passed, 37 HTML pages |
| Local output link/resource verification | 2,187 links and resources passed |
| CFF validation | Passed schema 1.2.0 using cffconvert |
| Generated catalog/API consistency and Python fences | Passed offline |
| Six tutorials and optional plots | Passed against restored reviewed artifacts |
| Three notebooks | Executed offline, stored outputs remain cleared |

The Windows GIS skips cover unavailable account permission to create symlinks and POSIX exclusive rename. WSL skips Windows sharing semantics. Base runs additionally skip GIS-only modules/cases. The source/generated documentation test adds one case to the Phase 5 suite. Private snapshots were used only in explicit tutorial and acceptance runs. No private artifact is required by ordinary tests, catalog generation or site builds. Native macOS and hosted workflows remain unexecuted. The WSL run printed the same user-session startup warning seen in earlier phases, then completed its Python suite successfully.

The earlier WSL checkout regression run took 77.98 seconds using the existing frozen runtime. The final wheel was then explicitly installed into that environment, passed pip check and reran the full suite successfully. Final site generation took 3.80 seconds. All 29 dataset IDs were independently found in its local search index.

The 29 reviewed dataset records, both JSON quality inventories and production source modules match the Phase 5 checkpoint. The installed statistical acceptance checks all 14,352 rows, 13,934 populated observations and 418 nulls, and exercises filtering, comparison and safe aggregation. Geographic acceptance restores all five original features, preserves coverage warnings and rejects unsupported real joins.

## Final package and recovery acceptance

| Artifact | Size | SHA-256 |
| --- | ---: | --- |
| ugdata-0.1.0.dev6-py3-none-any.whl | 78,144 bytes | `13635badbc9a744cb2d7e8cea8a042c0ebf05dc2d300f030a46b5c344c784693` |
| ugdata-0.1.0.dev6.tar.gz | 191,760 bytes | `245cd096e1ee701d71cd52631eb36a3775b9c17aec18418f91f988e016b0c22a` |

Two sequential builds with setuptools 84.2.1 and SOURCE_DATE_EPOCH=1796572800 produced identical wheel and source-distribution digests. The earlier non-identical sdist came from gzip and generated tar member timestamps. The small maintainer/release_build.py wrapper now invokes the ordinary backend without isolation in a prepared build environment, then rewrites only the local tar/gzip timestamps with standard-library streaming APIs. It performs no general archive extraction and preserves member contents. The source distribution contains 123 regular files, including documentation, styles, notebooks, citation and community documents. The wheel contains 30 files and carries the reviewed manifests and typed marker. No raw datasets are bundled.

Clean Windows environments using Python 3.12.13 installed the final source distribution and the GIS wheel separately. Both passed dependency consistency checks. The base environment confirmed GIS modules were absent. The base acceptance restored the genuine Phase 3 archive offline, loaded and audited all 27 statistical releases, verified their raw digests, filtering, comparisons and safe aggregation, then inspected both distributions. It reported 97.4 MiB peak process memory. GIS acceptance restored the original Phase 4 archive and all five geometries, checked current provenance and warnings, exercised synthetic density and rejected unsupported real joins. It reported 154.8 MiB peak process memory. These are acceptance observations on the development host.

The installed base package also passed the local WDI release-client rehearsal. One simulated request imported the real 26 reviewed WDI releases from a 526,360-byte attributed archive and all 1,716 WDI rows loaded offline. The simulation disabled ordinary network connections and used a deliberately synthetic transport identity. It establishes local retrieval behavior. An actual published numeric asset and independent public retrieval remain outstanding.

The final site builds without Material, and its generated HTML contains no detected checkout paths or supported credential patterns. Internal links, anchors, navigation and local assets passed. External source URLs were carried from reviewed records and were not comprehensively crawled during the site build. Automated link and code checks do not establish a full browser/screen-reader accessibility audit. Native macOS and hosted CI remain pending.

The release checklist records all 16 requested publication steps, including authorized code publication, hosted/native verification, rights review, WDI-only archive creation/digest, real numeric asset identity, trusted pin, package rebuild, empty-cache public recovery, historical offline checks, documentation publication and approved PyPI registration/publication. Failure remediation preserves reviewed bytes, pauses publication and requires a reviewed pin correction. Public identity, maintainer contacts, author confirmation, authorized assets, native macOS and hosted execution remain outstanding.

Recommended Phase 7 order follows that checklist. Phase 6 ends at local review. The prepared workflows, website and package artifacts have remained local.
