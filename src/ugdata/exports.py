"""Local file exports accompanied by a checksum-bound provenance sidecar."""

import hashlib
import json
from dataclasses import asdict
from numbers import Integral
from pathlib import Path
from tempfile import TemporaryDirectory

from pandas.api.types import is_numeric_dtype

from .metadata import DatasetMetadata
from .publication import publish_new


class PartialExportError(OSError):
    """The first complete file was published, but its companion could not be installed."""

    def __init__(self, published: Path, failed: Path):
        self.published = published
        self.failed = failed
        super().__init__(f"Partial export. Published {published}. Could not publish {failed}.")


def _formula_like(value):
    text = str(value)
    stripped = text.lstrip().lstrip("\ufeff").lstrip()
    return text.startswith(("\t", "\r", "\n")) or stripped.startswith(
        ("=", "+", "-", "@", "＝", "＋", "－", "＠")
    )


def _check_csv(frame, policy):
    if policy not in ("reject", "preserve"):
        raise ValueError("csv_formula_policy must be 'reject' or 'preserve'")
    if policy == "preserve":
        return
    for name, column in frame.items():
        if _formula_like(name) or (
            not is_numeric_dtype(column)
            and any(_formula_like(value) for value in column if isinstance(value, str))
        ):
            raise ValueError(
                "CSV contains spreadsheet formula-like text. Use csv_formula_policy='preserve' "
                "to retain literal source text for a CSV reader."
            )


def _metadata_scalar(value):
    # NumPy integer years are supported filter inputs and must round-trip as JSON numbers.
    if isinstance(value, Integral):
        return int(value)
    raise TypeError(f"Cannot serialize provenance of type {type(value).__name__}")


def export(frame, path, *, distribution=False, csv_formula_policy="reject") -> tuple[Path, Path]:
    """Write new files only. Distribution mode permits reviewed WDI data with notices."""
    from . import _catalog

    if type(distribution) is not bool:
        raise ValueError("distribution must be a boolean")
    path = Path(path)
    sidecar = path.with_name(path.name + ".metadata.json")
    if path.exists() or sidecar.exists():
        raise FileExistsError("Choose a new filename for the data and its provenance sidecar")
    records = frame.attrs.get("datasets", {"source": frame.attrs.get("dataset")})
    if (
        not isinstance(records, dict)
        or not records
        or not all(isinstance(r, DatasetMetadata) for r in records.values())
    ):
        raise ValueError("Export requires UGData release provenance")
    sources = []
    for record in records.values():
        if distribution and (
            record.format not in {"wdi-population-v1", "wdi-series-v1"}
            or _catalog.info(record.id, record.version) != record
        ):
            raise PermissionError("Distribution export requires a reviewed WDI-only source set")
        if record.snapshot is None:
            raise ValueError("Source attribution is unavailable")
        sources.append(
            dict(
                id=record.id,
                version=record.version,
                sha256=record.retrieval.sha256,
                publisher=record.publisher,
                source_url=record.source_url,
                providers=record.snapshot.providers,
                license=record.license,
                attribution=record.snapshot.attribution,
                terms_url=record.snapshot.terms_url,
                retrieved_at=record.snapshot.retrieved_at.isoformat(),
                license_evidence=record.license_evidence,
                indicator=record.indicator,
                limitations=record.limitations,
                unit=record.standardized_unit or record.unit,
                vintage=record.geographic_reference_period,
                transformations=record.transformations,
                spatial=asdict(record.spatial) if record.spatial else None,
            )
        )
    suffix = path.suffix.lower()
    if not frame.columns.is_unique or not all(isinstance(name, str) for name in frame.columns):
        raise ValueError("Export requires unique text column names")
    # pandas resolves a column named 'crs' as frame.crs even on ordinary tables.
    spatial = hasattr(type(frame), "geometry") and hasattr(type(frame), "crs")
    geometry = frame.crs if spatial else None
    if spatial and geometry is None:
        raise ValueError("Spatial export requires a known CRS")
    if (geometry is None and suffix != ".csv") or (
        geometry is not None and suffix not in {".geojson", ".gpkg"}
    ):
        raise ValueError("Use CSV for tables or GeoJSON/GeoPackage for spatial results")
    transformations = list(frame.attrs.get("transformations", ()))
    output = frame
    if suffix == ".csv":
        _check_csv(frame, csv_formula_policy)
    elif csv_formula_policy != "reject":
        raise ValueError("csv_formula_policy applies to CSV exports")
    if suffix == ".geojson":
        output = frame.to_crs("OGC:CRS84")
        transformations.append("Export as WGS84 longitude/latitude GeoJSON")
    path.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=path.parent) as staging:
        data = Path(staging) / ("observations" + suffix)
        if suffix == ".csv":
            # Quote embedded CR as well as LF on every operating system.
            output.to_csv(data, index=False, lineterminator="\r\n")
        elif suffix == ".geojson":
            data.write_text(output.to_json(drop_id=True, to_wgs84=True), encoding="utf-8")
        else:
            names = {name.casefold() for name in output.columns}
            if len(names) != len(output.columns):
                raise ValueError("GeoPackage requires case-insensitively unique column names")
            # SQLite's primary key and geometry columns must not consume a source attribute.
            fid, geom = "fid", "geom"
            while fid in names:
                fid += "_"
            while geom in names:
                geom += "_"
            output.to_file(
                data,
                driver="GPKG",
                layer="observations",
                engine="pyogrio",
                index=False,
                layer_options={"FID": fid, "GEOMETRY_NAME": geom},
            )
        digest = hashlib.sha256()
        with data.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
        metadata = dict(
            sources=sources,
            sha256=digest.hexdigest(),
            rows=len(output),
            crs=str(output.crs) if geometry is not None else None,
            transformations=transformations,
            distribution=distribution,
        )
        if suffix == ".csv":
            metadata["csv_formula_policy"] = csv_formula_policy
        for key in (
            "filters",
            "units",
            "how",
            "join_keys",
            "start_year",
            "end_year",
            "crosswalk",
            "join_report",
            "formula",
            "area_count",
            "indicator",
            "source_metadata",
            "unit",
            "standardized_unit",
        ):
            if key in frame.attrs:
                metadata[key] = frame.attrs[key]
        notice = Path(staging) / "provenance.json"
        notice.write_text(
            json.dumps(
                metadata, indent=2, ensure_ascii=False, allow_nan=False, default=_metadata_scalar
            )
            + "\n",
            encoding="utf-8",
        )
        publish_new(notice, sidecar)
        try:
            publish_new(data, path)
        except OSError as exc:
            # The caller can inspect the completed notice without racing an unlink/replacement.
            raise PartialExportError(sidecar, path) from exc
    return path, sidecar
