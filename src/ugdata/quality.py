"""Read-only audits of a complete, versioned release."""

import csv
import io
import json
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from .spatial import SpatialReport

import pandas as pd

from .adapters import SourceAdapter
from .cache import read_release_bytes
from .errors import ChecksumError, DataFormatError
from .metadata import DatasetMetadata
from .registry import DatasetRegistry
from .ubos import parse_projections
from .worldbank import parse_population_bytes

Severity = Literal["failure", "warning", "info"]


@dataclass(frozen=True)
class Finding:
    code: str
    severity: Severity
    count: int
    message: str


@dataclass(frozen=True)
class QualityReport:
    dataset_id: str
    version: str
    sha256: str
    rows: int | None
    populated: int | None
    missing: int | None
    source_years: tuple[int, int] | None
    populated_years: tuple[int, int] | None
    findings: tuple[Finding, ...]

    @property
    def ok(self) -> bool:
        return all(f.severity != "failure" for f in self.findings)

    def to_dict(self) -> dict:
        """Return a JSON-serializable report including the overall validity flag."""
        return {**asdict(self), "ok": self.ok}


def _bounds(years: pd.Series) -> tuple[int, int] | None:
    return (int(years.min()), int(years.max())) if not years.empty else None


def _projection_findings(frame, record, add):
    sexes = {"Male", "Female", "Total"}
    levels = {"district", "city", "subregion"}
    add("sex", "failure", (~frame.sex.isin(sexes)).sum(), "Unknown sex category.")
    add("area_type", "failure", (~frame.area_type.isin(levels)).sum(), "Unknown geographic level.")
    geo = frame[["area_type", "area", "parent"]].drop_duplicates()
    regions = geo.loc[geo.area_type == "subregion", "area"]
    root = geo.parent.eq("Uganda")
    capital = geo.area_type.eq("city") & geo.area.eq("Kampala Capital City")
    add(
        "geographic_parent",
        "failure",
        (
            (root != (geo.area_type.eq("subregion") | capital))
            | (~root & ~geo.parent.isin(regions))
        ).sum(),
        "Subregions and Kampala Capital City have parent Uganda. Other parents are subregions.",
    )
    if record.source_years:
        periods = record.source_years[1] - record.source_years[0] + 1
        counts = frame.groupby(["area_type", "area", "parent", "sex"]).year.nunique()
        add(
            "area_temporal_coverage",
            "failure",
            (counts != periods).sum(),
            "Area/sex series lacks the complete annual projection horizon.",
        )
    groups = frame.pivot(
        index=["area_type", "area", "parent", "year"], columns="sex", values="population"
    ).reindex(columns=["Total", "Male", "Female"])
    # Python integers preserve exact sums even if a candidate exceeds Int64 during addition.
    components = groups.astype(object)
    wrong = components.isna().any(axis=1) | components.Total.ne(components.Male + components.Female)
    add(
        "sex_reconciliation",
        "failure",
        wrong.sum(),
        "Total differs from Male plus Female or a component is absent.",
    )
    add("sex_groups_checked", "info", len(groups), "Area/year sex totals checked.")
    children = frame[frame.parent.isin(regions)].copy()
    children["population"] = children.population.astype(object)
    sums = children.groupby(["parent", "year", "sex"]).population.sum()
    totals = frame[frame.area_type.eq("subregion")].set_index(["area", "year", "sex"]).population
    sums.index.names = totals.index.names
    # Reindex on the union so a missing parent observation cannot disappear from the check.
    sums, totals = sums.align(totals, join="outer")
    add(
        "subregion_reconciliation",
        "failure",
        (sums.isna() | totals.isna() | sums.ne(totals)).sum(),
        "Subregion differs from the sum of its named district and city children.",
    )
    add("subregion_groups_checked", "info", len(totals), "Subregion/year/sex totals checked.")


def audit_frame(record: DatasetMetadata, frame: pd.DataFrame) -> QualityReport:
    """Check a complete normalized frame against its release. Does not mutate the frame."""
    findings = []
    rows, missing, populated = len(frame), None, None
    source_years, populated_years = None, None

    def add(code, severity, count, message):
        if count:
            findings.append(Finding(code, severity, int(count), message))

    def result():
        return QualityReport(
            record.id,
            record.version,
            record.retrieval.sha256,
            rows,
            populated,
            missing,
            source_years,
            populated_years,
            tuple(findings),
        )

    fields = [f.name for f in record.schema]
    if list(frame.columns) != fields:
        add("schema", "failure", 1, f"Expected ordered columns {fields!r}.")
        return result()
    for field in record.schema:
        actual = str(frame[field.name].dtype)
        add(
            "dtype",
            "failure",
            actual != field.data_type,
            f"{field.name} has dtype {actual}; expected {field.data_type}.",
        )
    if findings:
        return result()
    projection = record.format == "ubos-projections-v1"
    value_col = "population" if "population" in fields else "value"
    values = frame[value_col]
    keys = (
        ["area_type", "area", "parent", "year", "sex"] if projection else ["country_code", "year"]
    )
    null_keys = frame[keys].isna().any(axis=1)
    dup = frame.duplicated(keys, keep=False)
    add("missing_key", "failure", null_keys.sum(), "An observation key contains a null.")
    add("duplicate", "failure", dup.sum(), "Rows share the same observation key.")
    missing = int(values.isna().sum())
    populated = rows - missing
    add("missing_values", "info", missing, "Publisher nulls retained.")
    add(
        "release_counts",
        "failure",
        record.source_rows is not None
        and (rows, populated, missing)
        != (record.source_rows, record.populated_observations, record.missing_observations),
        "Counts differ from the pinned manifest.",
    )
    source_years = _bounds(frame.year.dropna())
    populated_years = _bounds(frame.loc[values.notna(), "year"].dropna())
    add("year", "failure", (~frame.year.between(1000, 9999)).sum(), "Invalid annual year.")
    if record.source_years:
        first, last = record.source_years
        add(
            "year_outside_release",
            "failure",
            (~frame.year.between(first, last)).sum(),
            "Year outside the reviewed source range.",
        )
        add(
            "missing_source_years",
            "failure",
            len(set(range(first, last + 1)) - set(frame.year)),
            "Expected annual rows are absent.",
        )
    add(
        "populated_coverage",
        "failure",
        record.coverage is not None and populated_years != record.coverage,
        "First or last populated year differs from the manifest.",
    )
    if populated_years and not projection:
        gap = values.isna() & frame.year.between(*populated_years)
        add(
            "internal_gaps",
            "warning",
            gap.sum(),
            "Null years inside populated coverage limit continuous comparisons.",
        )
    finite = ~values.isin([float("inf"), float("-inf")])
    add("nonfinite", "failure", (~finite).sum(), "Infinite observation.")
    if record.value_rule != "signed":
        add(
            "negative",
            "failure",
            values.lt(0).sum(),
            "Negative value outside this measure's domain.",
        )
    if record.value_rule == "share":
        add(
            "share_bound",
            "failure",
            values.gt(100).sum(),
            "Population or land share exceeds 100 percent.",
        )
    if record.indicator in {"SP.DYN.IMRT.IN", "SH.DYN.MORT"}:
        add(
            "mortality_bound",
            "failure",
            values.gt(1000).sum(),
            "Mortality exceeds 1,000 per 1,000 live births.",
        )
    if record.indicator == "NV.AGR.TOTL.ZS":
        add(
            "value_added_share",
            "warning",
            ((values < 0) | (values > 100)).sum(),
            "Sector value added outside the usual range of zero to 100 percent of GDP.",
        )
    if projection:
        if not (dup.any() or null_keys.any()):
            _projection_findings(frame, record, add)
    else:
        add(
            "geography",
            "failure",
            (~(frame.country_code.eq("UGA") & frame.country_name.eq("Uganda")).fillna(False)).sum(),
            "Expected UGA and Uganda.",
        )
    return result()


def _source_findings(raw: bytes, record: DatasetMetadata) -> tuple[Finding, ...]:
    if record.format == "ubos-projections-v1":
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
        rows = list(reader)
        field_errors = int(
            bool(record.source_fields) and tuple(reader.fieldnames) != record.source_fields
        )
    else:
        envelope = json.loads(raw)
        pages = [envelope] if isinstance(envelope[0], dict) else envelope
        rows = [row for _, data in pages for row in data]
        expected = set(record.source_fields)
        field_errors = sum(set(row) != expected for row in rows) if expected else 0
    unit_errors = sum(row.get("unit") != record.source_row_unit for row in rows)
    findings = []
    if field_errors:
        findings.append(
            Finding(
                "source_schema", "failure", field_errors, "Source fields differ from the manifest."
            )
        )
    if record.source_row_unit is not None and unit_errors:
        findings.append(
            Finding(
                "source_unit",
                "failure",
                unit_errors,
                "Source unit field differs from its reviewed value.",
            )
        )
    return tuple(findings)


def quality_report(
    dataset_id: str,
    version: str | None = None,
    *,
    registry: DatasetRegistry | None = None,
    cache_dir: Path | str | None = None,
    adapters: Mapping[str, SourceAdapter] | None = None,
    offline: bool = False,
) -> "QualityReport | SpatialReport":
    """Audit the full pinned release. Spatial releases return a SpatialReport."""
    from dataclasses import replace

    from . import download, info

    options = {} if registry is None else {"registry": registry}
    record = info(dataset_id, version, **options)
    try:
        path = download(
            dataset_id,
            record.version,
            cache_dir=cache_dir,
            adapters=adapters,
            offline=offline,
            **options,
        )
        raw = read_release_bytes(path, record.retrieval)
        if record.spatial is not None:
            from .spatial import audit_geo_bytes

            return audit_geo_bytes(raw, record)[1]
        if record.format == "ubos-projections-v1":
            frame = parse_projections(raw)
        elif record.format in {"wdi-population-v1", "wdi-series-v1"}:
            frame = parse_population_bytes(raw, record)
        else:
            raise DataFormatError(f"Unsupported table format {record.format!r}")
        report = audit_frame(record, frame)
        return replace(report, findings=report.findings + _source_findings(raw, record))
    except (DataFormatError, ChecksumError) as exc:
        finding = Finding(
            "artifact_integrity" if isinstance(exc, ChecksumError) else "source_format",
            "failure",
            1,
            str(exc),
        )
        if record.spatial is not None:
            from .spatial import SpatialReport

            return SpatialReport(
                record.id, record.version, record.retrieval.sha256, None, None, (finding,)
            )
        return QualityReport(
            record.id,
            record.version,
            record.retrieval.sha256,
            None,
            None,
            None,
            None,
            None,
            (finding,),
        )


validate = quality_report
