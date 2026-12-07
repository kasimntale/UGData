"""Regenerate catalog and signatures offline with python -m maintainer.documentation."""

import argparse
import inspect
import re
from dataclasses import fields, is_dataclass
from pathlib import Path

import ugdata as ug
from ugdata import errors, snapshots

ROOT = Path(__file__).resolve().parents[1]


def catalog():
    lines = [
        "# Dataset catalog",
        "",
        "Generated from the installed reviewed production metadata. Regenerate with "
        "`python -m maintainer.documentation`. Verify with `--check`.",
        "",
        "29 datasets comprise 27 statistical tables and two spatial layers. Statistical "
        "sources contain 14,352 rows, 13,934 populated values and 418 preserved nulls. "
        "The spatial layers contain five features.",
        "",
        "| Dataset | Publisher | Category | Unit or features |",
        "| --- | --- | --- | --- |",
    ]
    records = ug.list_datasets()
    for record in records:
        count = f"{record.spatial.feature_count} features" if record.spatial else record.unit
        lines.append(
            f"| [{record.id}](#{record.id.replace('.', '')}) | {record.publisher} | "
            f"{record.category} | {count} |"
        )
    for r in records:
        lines.extend(["", f"## {r.id}", "", f"**{r.title}**", "", r.description, ""])
        values = {
            "Publisher": r.publisher,
            "Original providers": ", ".join(r.snapshot.providers),
            "Category": r.category,
            "Measurement unit": r.unit or "Polygon geometry",
            "Geographic level": r.geographic_level,
            "Geographic reference period": r.geographic_reference_period or "Unknown",
            "Source years": r.source_years or "Not applicable",
            "Populated years": r.coverage or "Not applicable",
            "Source rows": r.source_rows if r.source_rows is not None else "Not applicable",
            "Populated observations": r.populated_observations
            if r.spatial is None
            else "Not applicable",
            "Missing observations": r.missing_observations
            if r.spatial is None
            else "Not applicable",
            "Version": r.version,
            "SHA-256": r.retrieval.sha256,
            "License": r.license,
            "Retrieval date": r.snapshot.retrieved_at.isoformat(),
            "Publisher update date": r.snapshot.upstream_updated or "Unknown",
            "Attribution": r.snapshot.attribution,
            "Methodology": r.methodology or r.observation_basis or "See source methodology",
            "Limitations": r.limitations or "See publisher documentation",
        }
        if r.spatial:
            s = r.spatial
            values.update(
                {
                    "Feature count": s.feature_count,
                    "Geometry types": ", ".join(s.geometry_types),
                    "CRS": s.crs,
                    "Geographic representation year": s.vintage,
                    "Boundary source": s.geometry_source,
                    "Coverage warning": s.coverage_note,
                    "Geographic identity limitations": "Provider identifiers are cartographic "
                    "feature IDs. No approved production statistical crosswalk exists.",
                }
            )
        lines += ["| Field | Reviewed value |", "| --- | --- |"]
        for key, value in values.items():
            value = str(value).replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {key} | {value} |")
        lines.extend(
            [
                "",
                f"[Source]({r.source_url}) · [Terms]({r.snapshot.terms_url}) · "
                f"[License evidence]({r.license_evidence})",
                "",
                "### Schema",
                "",
                "| Column | Logical type |",
                "| --- | --- |",
                *(f"| `{f.name}` | `{f.data_type}` |" for f in r.schema),
            ]
        )
    return "\n".join(lines) + "\n"


def signature(obj):
    value = inspect.signature(obj)
    params = [
        p.replace(default="<installed catalog>") if isinstance(p.default, ug.DatasetRegistry) else p
        for p in value.parameters.values()
    ]
    # Implementation modules vary between pandas/Python versions; public names do not.
    return (
        str(value.replace(parameters=params))
        .replace("pandas.core.frame.DataFrame", "pandas.DataFrame")
        .replace("pathlib._local.Path", "pathlib.Path")
    )


def api():
    lines = [
        "# Public API reference",
        "",
        "Generated offline from callable signatures and docstrings. "
        "`'<installed catalog>'` denotes the package's default DatasetRegistry instance. "
        "Some existing functions have unannotated parameters. Their runtime contracts "
        "are described below and in the linked guides.",
        "",
        "IDs and versions are exact strings. Paths accept strings or pathlib.Path. "
        "Registry and adapter overrides are trusted extension points. "
        "DataFrame attributes contain provenance and remain mutable pandas objects.",
        "",
        "## Parameter and return contracts",
        "",
        "| Family | Parameters, returns and errors |",
        "| --- | --- |",
        "| Discovery | Dataset IDs, query and optional category/publisher strings. "
        "Returns immutable metadata tuples, a metadata record, or version strings. "
        "Unknown ID/version raises DatasetNotFoundError. |",
        "| Loading | Optional integer year or inclusive start/end years. UBOS filters "
        "are text area_type, area, parent and sex. Spatial filters are exact feature_id, "
        "area and admin_level strings. Returns Path, DataFrame or GeoDataFrame. "
        "Unsupported or ambiguous selections raise ValueError. Missing GIS raises ImportError. |",
        "| Validation | Returns QualityReport or SpatialReport with to_dict(), findings "
        "and ok. Invalid source bytes yield failure findings. OfflineError and SourceError "
        "remain exceptions for absent evidence. |",
        "| Comparison | combine accepts an iterable of IDs, inner/outer how and annual "
        "bounds. Returns a DataFrame with per-indicator columns, units and releases. "
        "Incompatible definitions or duplicate keys raise ValueError. |",
        "| Aggregation | aggregate_projections requires one area_type and sex. "
        "Returns annual population totals with a documented formula. "
        "Mixed levels or demographic categories raise ValueError. |",
        "| Updates/cache | check_updates returns UpdateStatus offline. update and "
        "recover_cache return verified Paths. cache_report returns a nested dict. "
        "remove_cached returns bool and requires explicit shared-object permission. |",
        "| Spatial | GeoDataFrame inputs require a known CRS and valid polygon geometry. "
        "area_km2 returns a Series of ellipsoidal km². distance_km accepts longitude/latitude "
        "coordinates in degrees and returns straight-line geodesic km. transform_crs returns "
        "a transformed GeoDataFrame. representative_points returns a GeoSeries. "
        "locate_point returns matching rows. "
        "Invalid geometry, coordinates or CRS raises ValueError. |",
        "| Join/density | join_geo requires an explicit compatible GeoCrosswalk and one "
        "statistical year. GeoJoinError exposes a report. Strict failures retain the "
        "unmatched report. population_density returns a GeoDataFrame using population / "
        "area_km2. No real catalog pair is currently approved. |",
        "| Export/snapshots | export returns (data_path, metadata_path). backup returns "
        "an archive Path. restore returns a tuple of verified object Paths. Existing export "
        "names raise FileExistsError, partial publication raises PartialExportError. "
        "Unapproved distribution raises PermissionError. |",
        "",
        "[Selection and comparison](analysis.md) · [Spatial contracts](geospatial.md) · "
        "[Storage](cache.md) · [Updates](updates.md) · [Export](exports.md) · "
        "[Archives](snapshots.md)",
        "",
    ]
    objects = {
        f"ugdata.{name}": getattr(ug, name)
        for name in ug.__all__
        if not name.startswith("_") and callable(getattr(ug, name))
    }
    objects.update({f"ugdata.snapshots.{n}": getattr(snapshots, n) for n in ("backup", "restore")})
    objects.update(
        {
            f"ugdata.errors.{n}": o
            for n, o in vars(errors).items()
            if inspect.isclass(o) and o.__module__ == errors.__name__
        }
    )
    for name, obj in sorted(objects.items()):
        try:
            sig = signature(obj)
        except (ValueError, TypeError):
            sig = "(*args)"
        lines += [
            "",
            f"## {name}",
            "",
            "```python",
            name + sig,
            "```",
            "",
            inspect.getdoc(obj) or "See the family contract above.",
        ]
        if is_dataclass(obj):
            lines += ["", "Fields include " + ", ".join(f"`{f.name}`" for f in fields(obj)) + "."]
        if inspect.isclass(obj):
            for method, value in vars(obj).items():
                if not method.startswith("_") and callable(value):
                    lines += [
                        "",
                        f"`{method}{signature(value)}`",
                        "",
                        inspect.getdoc(value) or "See class contract.",
                    ]
    lines += [
        "",
        "## Recovering from exceptions",
        "",
        "[Troubleshooting by error](troubleshooting.md) gives recovery steps for "
        "source, cache, checksum, format, join and export failures. "
        "UGDataError is the base for library errors. GeoJoinError is a ValueError "
        "with a report. PartialExportError is an OSError with published and failed Paths.",
    ]
    return "\n".join(lines) + "\n"


def generate(*, check=False):
    for name, value in (("catalog.md", catalog()), ("api.md", api())):
        path = ROOT / "docs" / name
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != value:
                raise ValueError(f"Regenerate docs/{name} using python -m maintainer.documentation")
        else:
            path.write_text(value, encoding="utf-8")


def verify():
    generate(check=True)
    for path in (ROOT / "docs").glob("*.md"):
        content = path.read_text(encoding="utf-8")
        for code in re.findall(r"```python\n(.*?)```", content, re.S):
            # Generated signatures describe contracts, rather than executable statements.
            if path.name != "api.md":
                compile(code, str(path), "exec")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    generate(check=options.check)
    if options.check:
        verify()
