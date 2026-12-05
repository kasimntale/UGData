"""Local file exports accompanied by a checksum-bound provenance sidecar."""

import hashlib
import json
import os
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from .metadata import DatasetMetadata


def export(frame, path, *, distribution=False) -> tuple[Path, Path]:
    """Write new files only. Distribution mode permits reviewed WDI data with notices."""
    from . import _catalog

    if type(distribution) is not bool:
        raise ValueError("distribution must be a boolean")
    path = Path(path)
    sidecar = path.with_name(path.name + ".metadata.json")
    if path.exists() or sidecar.exists():
        raise FileExistsError("Choose a new filename for the data and its provenance sidecar")
    records = frame.attrs.get("datasets") or {"source": frame.attrs.get("dataset")}
    if not isinstance(records, dict) or not all(
        isinstance(r, DatasetMetadata) for r in records.values()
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
                unit=record.standardized_unit or record.unit,
                vintage=record.geographic_reference_period,
                transformations=record.transformations,
                spatial=asdict(record.spatial) if record.spatial else None,
            )
        )
    suffix = path.suffix.lower()
    geometry = getattr(frame, "crs", None)
    if hasattr(frame, "active_geometry_name") and geometry is None:
        raise ValueError("Spatial export requires a known CRS")
    if (geometry is None and suffix != ".csv") or (
        geometry is not None and suffix not in {".geojson", ".gpkg"}
    ):
        raise ValueError("Use CSV for tables or GeoJSON/GeoPackage for spatial results")
    transformations = list(frame.attrs.get("transformations", ()))
    output = frame
    if suffix == ".geojson":
        output = frame.to_crs("OGC:CRS84")
        transformations.append("Export as WGS84 longitude/latitude GeoJSON")
    path.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=path.parent) as staging:
        data = Path(staging) / ("observations" + suffix)
        if suffix == ".csv":
            output.to_csv(data, index=False)
        elif suffix == ".geojson":
            data.write_text(output.to_json(drop_id=True, to_wgs84=True), encoding="utf-8")
        else:
            output.to_file(data, driver="GPKG", layer="observations", engine="pyogrio", index=False)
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
        ):
            if key in frame.attrs:
                metadata[key] = frame.attrs[key]
        notice = Path(staging) / "provenance.json"
        notice.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
            encoding="utf-8",
        )
        # Exclusive links publish complete files and refuse concurrent replacement.
        os.link(notice, sidecar)
        try:
            os.link(data, path)
        except OSError:
            sidecar.unlink()
            raise
    return path, sidecar
