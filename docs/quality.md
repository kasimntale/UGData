# Release quality reports

```python
import ugdata as ug

report = ug.validate("education.literacy", offline=True)
print(report.ok, report.rows, report.missing, report.populated_years)
for finding in report.findings:
    print(finding.severity, finding.code, finding.count, finding.message)
```

`quality_report` and `validate` are equivalent. Both accept an optional version and the ordinary registry, cache, adapter and offline options. They inspect the complete verified source artifact. `QualityReport.to_dict()` gives a JSON-compatible record containing the dataset ID, version, expected SHA-256, row/populated/missing counts, returned and populated year extents, findings and `ok`. Invalid checksums or unparsable sources produce failures with unknown counts. A missing offline artifact raises `OfflineError`. A source transport error remains an exception so callers can distinguish unavailable evidence from an invalid observation.

| Severity | Interpretation |
| --- | --- |
| failure | A release violates its integrity, schema, domain, coverage or reconciliation contract. `ok` is false. |
| warning | A statistical feature warrants attention, such as a gap between populated years. The source values are retained. |
| info | Describes the data, for example the number of preserved publisher nulls or reconciled groups. |

The checks cover raw fields and units, normalised column order and dtypes, source and indicator identifiers, country codes, geography/parent and sex categories, duplicate keys, year ranges and completeness, numeric domains, reconciliation and consistency with release counts. WDI observation rows carry an empty unit field in these pinned releases. Series metadata supplies the unit of measure. Consult `publisher_unit`, `standardized_unit` and the definition together. The original unit and transformation history travel with the dataset record.

Each WDI source returns a row for every year from 1960 to 2025. Source years include years carrying nulls. Populated extents run from the first to the last non-null measurement and can enclose gaps. A null never implies zero. Gross enrolment ratios and subscriptions per hundred may exceed 100. Population shares have bounds, and mortality probabilities per thousand have their own limit. Signed growth and inflation retain negative observations. The audit reads the source without filling, rounding or interpolating it.

## Phase 3 audit

All 27 pinned releases passed. Of 14,352 rows, 13,934 are populated and 418 carry source nulls. Seven indicators had 82 internal null years in total. The remaining nulls occur outside the populated extents. The following warnings describe the data available for longitudinal analysis.

| Dataset | Null years within populated extent |
| --- | ---: |
| education.expenditure | 27 |
| education.literacy | 24 |
| education.primary_enrolment | 1 |
| education.secondary_enrolment | 12 |
| infrastructure.electricity_access | 2 |
| technology.internet_usage | 4 |
| technology.mobile_subscriptions | 12 |

All 4,212 UBOS area/year sex totals reconcile. All 1,248 subregion/year/sex totals reconcile to their named district and city components. The per-release JSON includes the full checksum, source and populated extents, and individual counts for every dataset, including releases without findings. Regenerate it from the local snapshots with `python -m maintainer.quality`. [Full audit](quality-reports.json) · [Dataset definitions and rights](catalog.md)
