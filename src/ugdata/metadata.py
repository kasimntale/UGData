"""Immutable descriptions of a single dataset release and its artifact."""

import re
from dataclasses import dataclass
from datetime import date, datetime
from urllib.parse import urlsplit

from .errors import MetadataError


def _require_text(**values: str) -> None:
    for field, value in values.items():
        if not isinstance(value, str) or not value.strip():
            raise MetadataError(f"{field} must be non-empty text")


@dataclass(frozen=True)
class Field:
    """One named column with its publisher-defined logical type."""

    name: str
    data_type: str

    def __post_init__(self) -> None:
        _require_text(name=self.name, data_type=self.data_type)


@dataclass(frozen=True)
class Retrieval:
    """Adapter name, adapter-specific locator, and expected artifact digest."""

    adapter: str
    locator: str
    sha256: str

    def __post_init__(self) -> None:
        _require_text(adapter=self.adapter, locator=self.locator, sha256=self.sha256)
        if not re.fullmatch(r"[0-9a-f]{64}", self.sha256):
            raise MetadataError("sha256 must be 64 lowercase hexadecimal characters")


@dataclass(frozen=True)
class Snapshot:
    """Evidence associated with one independently acquired artifact."""

    retrieved_at: datetime
    upstream_updated: date | None
    schema_version: str
    providers: tuple[str, ...]
    attribution: str
    terms_url: str

    def __post_init__(self) -> None:
        if not isinstance(self.retrieved_at, datetime) or self.retrieved_at.utcoffset() is None:
            raise MetadataError("retrieved_at requires a timezone-aware timestamp")
        _require_text(
            schema_version=self.schema_version,
            attribution=self.attribution,
            terms_url=self.terms_url,
        )


@dataclass(frozen=True)
class SpatialMetadata:
    """Release-specific provider geometry contract. Bounding boxes use x/y order."""

    crs: str
    geometry_types: tuple[str, ...]
    admin_level: str
    vintage: str
    bbox: tuple[float, float, float, float]
    feature_count: int
    id_field: str
    name_field: str
    parent_field: str | None
    geometry_source: str
    redistribution: str
    coverage_note: str | None = None

    def __post_init__(self):
        _require_text(
            crs=self.crs,
            admin_level=self.admin_level,
            vintage=self.vintage,
            id_field=self.id_field,
            name_field=self.name_field,
            geometry_source=self.geometry_source,
            redistribution=self.redistribution,
        )
        if type(self.feature_count) is not int or self.feature_count < 1:
            raise MetadataError("Spatial feature_count must be a positive integer")
        if not self.geometry_types or set(self.geometry_types) - {"Polygon", "MultiPolygon"}:
            raise MetadataError("Expected polygonal geometry types")
        if len(self.bbox) != 4 or not all(type(n) in (int, float) for n in self.bbox):
            raise MetadataError("Expected a four-coordinate spatial bounding box")
        west, south, east, north = self.bbox
        if not (-180 <= west < east <= 180 and -90 <= south < north <= 90):
            raise MetadataError("Invalid geographic bounding box")


@dataclass(frozen=True)
class DatasetMetadata:
    """Publisher provenance, rights statement, schema, and retrieval instructions."""

    id: str
    title: str
    description: str
    publisher: str
    source_url: str
    publication_date: date | None
    version: str
    license: str
    schema: tuple[Field, ...]
    retrieval: Retrieval
    snapshot: Snapshot | None = None
    format: str | None = None
    indicator: str = ""
    unit: str = ""
    value_rule: str = "count"
    tags: tuple[str, ...] = ()
    geographic_level: str = ""
    coverage: tuple[int, int] | None = None
    license_evidence: str = ""
    limitations: str = ""
    methodology_url: str = ""
    transformations: tuple[str, ...] = ()
    publisher_title: str = ""
    publisher_unit: str = ""
    standardized_unit: str = ""
    observation_basis: str | None = None
    temporal_frequency: str = ""
    temporal_reference: str = ""
    geographic_reference_period: str | None = None
    source_years: tuple[int, int] | None = None
    source_rows: int | None = None
    populated_observations: int | None = None
    missing_observations: int | None = None
    methodology: str | None = None
    source_fields: tuple[str, ...] = ()
    source_row_unit: str | None = None
    spatial: SpatialMetadata | None = None

    @property
    def category(self) -> str:
        """Subject prefix of the catalog identifier."""
        return self.id.partition(".")[0]

    def __post_init__(self) -> None:
        _require_text(
            id=self.id,
            title=self.title,
            description=self.description,
            publisher=self.publisher,
            source_url=self.source_url,
            version=self.version,
            license=self.license,
        )
        if self.value_rule not in {"count", "signed", "share", "positive"}:
            raise MetadataError("Unknown numeric validation rule")
        if self.coverage is not None and (
            len(self.coverage) != 2
            or not all(type(y) is int for y in self.coverage)
            or self.coverage[0] > self.coverage[1]
        ):
            raise MetadataError("Invalid temporal coverage")
        if self.format == "wdi-series-v1":
            _require_text(
                indicator=self.indicator, unit=self.unit, license_evidence=self.license_evidence
            )
        counts = (self.source_rows, self.populated_observations, self.missing_observations)
        if any(count is not None for count in counts) and (
            not all(type(count) is int and count >= 0 for count in counts)
            or self.source_rows != self.populated_observations + self.missing_observations
        ):
            raise MetadataError("Inconsistent source observation counts")
        if self.source_years is not None:
            first, last = self.source_years
            if type(first) is not int or type(last) is not int or not 1000 <= first <= last <= 9999:
                raise MetadataError("Invalid source year bounds")
        if not re.fullmatch(r"[a-z0-9]+(?:[-_.][a-z0-9]+)*", self.id):
            raise MetadataError(f"Invalid dataset identifier: {self.id!r}")
        try:
            url = urlsplit(self.source_url)
            valid_url = url.scheme in {"https", "http"} and bool(url.hostname)
        except ValueError as exc:
            raise MetadataError("Malformed source URL") from exc
        if not valid_url:
            raise MetadataError("source_url must be an absolute HTTP(S) URL")
        if self.publication_date is None and not isinstance(self.snapshot, Snapshot):
            raise MetadataError("Records without a publication date require snapshot provenance")
        if self.publication_date is not None and not isinstance(self.publication_date, date):
            raise MetadataError("publication_date must be a date")
        if not isinstance(self.retrieval, Retrieval):
            raise MetadataError("retrieval must be a Retrieval record")
        if (
            not isinstance(self.schema, tuple)
            or not self.schema
            or not all(isinstance(field, Field) for field in self.schema)
        ):
            raise MetadataError("schema must be a non-empty tuple of Field records")
        if len({field.name for field in self.schema}) != len(self.schema):
            raise MetadataError("schema field names must be unique")
        if self.format == "geojson-v1":
            if not isinstance(self.spatial, SpatialMetadata):
                raise MetadataError("A GeoJSON release requires reviewed spatial metadata")
            fields = {field.name: field.data_type for field in self.schema}
            identifiers = [self.spatial.id_field, self.spatial.name_field]
            if self.spatial.parent_field is not None:
                identifiers.append(self.spatial.parent_field)
            if fields.get("geometry") != "geometry" or any(
                key not in fields or key == "geometry" for key in identifiers
            ):
                raise MetadataError("Spatial fields must agree with the release schema")
            if (self.geographic_level and self.geographic_level != self.spatial.admin_level) or (
                self.geographic_reference_period is not None
                and self.geographic_reference_period != self.spatial.vintage
            ):
                raise MetadataError("Conflicting geographic level or boundary vintage")
