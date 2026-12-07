# Statistical reliability audit

An independent comparison used the 27 retained statistical artifacts. Each SHA-256 matched its manifest. For WDI, the comparison indexed original JSON values by year. For UBOS, it read original CSV values as integers keyed by area type, source label, parent, year and sex. It compared the complete key sets, each measured value, each missing value and both release counts to the loaded tables. All 14,352 source observations matched, including 13,934 populated values and 418 nulls. Running the quality API independently on every file also passed.

## Findings and changes

| Finding | Consequence | Correction and evidence |
| --- | --- | --- |
| WDI numeric series could silently round an integer during conversion to the registered Float64 dtype. | A future source integer could differ from the value returned to a researcher. | Reject a non-representable integer with a format error. A generated integer just above the exact range exercises the failure, exact neighbouring values and nullable-integer population handling. |
| A JSON exponent could turn a nonzero source number into zero, or overflow to infinity. | Once decoded, a quality bound or a downstream analysis could accept a false zero. | The shared reader rejects floating-point overflow and underflow-to-zero while retaining genuine zero. It still returns binary floats for representable decimal-range values. |
| Candidate-only acquisition entered the retained archive before release review. | An unregistered artifact, including a changed UBOS response, could be retained despite a candidate-only review. | Changed and new content stays in the acquisition staging directory. Replenishment into retention requires an exact prior reviewed digest and no flagged rights change. The regressions exercise first acquisition, reviewed recovery and revised WDI data, and new UBOS data. |

The acquisition tool now verifies a resumed capture's identity and numeric rule. Publisher metadata with repeated logical field IDs is rejected as ambiguous. The WDI quality audit passes the same byte buffer to the normalized and source-schema checks. The changes leave the frozen statistical release manifests and source files intact.

## Review coverage

| Area | Contracts inspected | Verification |
| --- | --- | --- |
| Registry and metadata | Unique identifiers and versions, explicit default, manifest schema/type fields, counts, provenance and source periods | Catalog, metadata and version-selection tests, digest and count comparison across every statistical pin |
| WDI collection and JSON | Pagination metadata, country, indicator, update stamp, year, duplicate keys, finite domains and nullable dtypes | Population, acquisition, Phase 5 numeric fidelity and release-quality tests |
| UBOS projections | Strict columns, source and unit, 30 June dates, full compound keys and three sex categories | Original CSV comparison, synthetic aggregate/parse tests and all 4,212 area/year sex-component checks |
| Temporal and geographic quality | Source versus populated bounds, per-series overlaps, annual completeness and subregion reconciliation | 1,248 subregion/year/sex comparisons, 82 within-range null years across seven indicators. Nulls stay in place. |
| Filtering and combination | Inclusive year selection, explicit area type/parent, case folding, matching temporal definitions and one-to-one joins, units and provenance | Analysis tests cover ambiguity, unsupported filters, repeated keys, inner/outer joins and attribute preservation |
| Aggregation | Single release, single sex and level, stable annual area membership and integer summation | Aggregate tests include absent areas and incompatible schemas |
| Maintainer evidence | Review manifest, source/rights comparators, candidate staging, snapshot retention, workbook row hierarchy | Synthetic candidate/retention regressions. Census tool hashes the whole workbook before reading its fixed sheets/styles. The census crosswalk remains a research output. |

All public statistics remain pinned to reviewed sources. These checks can detect violations of source identity, representation and documented relationships. They cannot validate the truth of an internally consistent publisher estimate or establish a new administrative boundary correspondence. [Per-release results](quality-reports.json) · [Quality definitions](quality.md) · [UBOS reconciliation](ubos.md)

## Reproducing local measurements

From the checkout, run the installed geo wheel's interpreter in isolated mode using both private backups.

```shell
python -I maintainer/benchmarks.py --statistical-backup /path/to/statistics.zip --spatial-backup /path/to/boundaries.zip --iterations 3 --output measurements.json
```

Each iteration starts a new interpreter, restores both trusted inputs into a private temporary directory, and uses an empty UGData cache. Cold and warm measurements include fresh parsing on every load. The OS page cache is uncontrolled. The statistical audit covers all 27 releases. The geometry audit covers both real layers. The timed join uses 1,000 generated polygons and 1,000 generated statistical rows with an explicit synthetic crosswalk. Production releases still lack an approved correspondence.

The harness times a 66-row CSV export and four-feature GeoJSON and GeoPackage exports, each with its provenance sidecar. It times whole-catalog backup and restore independently, using a new restore directory. It records median, minimum and maximum elapsed seconds, process high-water memory after the statistical stages and after the combined workflow, and installed bytes from distribution file lists excluding bytecode. Optional footprint is the active geo dependency closure minus the base closure for that platform. All inputs are local. CPU scheduling, virus scanning, filesystem cache and other workloads can affect repeated timings.
