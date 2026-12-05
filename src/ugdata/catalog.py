"""Reviewed snapshot manifests. Distribution contains metadata only."""

import json
from datetime import date, datetime
from importlib.resources import files

from .metadata import DatasetMetadata, Field, Retrieval, Snapshot, SpatialMetadata
from .registry import DatasetRegistry

ENDPOINT = "https://api.worldbank.org/v2/country/UGA/indicator/SP.POP.TOTL?format=json&per_page=100"
PROVIDERS = (
    "UN Population Division",
    "National Statistical Offices",
    "Eurostat",
    "UN Statistics Division",
)
POPULATION = DatasetMetadata(
    id="population.national",
    title="Uganda annual total population",
    description="World Development Indicators midyear estimates of the resident population.",
    publisher="The World Bank",
    source_url="https://data.worldbank.org/indicator/SP.POP.TOTL",
    publication_date=None,
    version="2026-12-03.e08eca29",
    license="CC BY 4.0 with World Bank Dataset Terms",
    schema=(
        Field("country_code", "string"),
        Field("country_name", "string"),
        Field("year", "int64"),
        Field("population", "Int64"),
    ),
    retrieval=Retrieval(
        "wdi", ENDPOINT, "e08eca293bd4d7653b3dbef74744affb6b9f84e78fe3569a019a1e4913434f16"
    ),
    snapshot=Snapshot(
        datetime.fromisoformat("2026-12-03T10:24:14.051070+00:00"),
        date(2026, 11, 11),
        "1",
        PROVIDERS,
        "The World Bank: World Development Indicators, Population, total: " + ", ".join(PROVIDERS),
        "https://www.worldbank.org/ext/en/legal/terms-conditions/datasets",
    ),
    format="wdi-population-v1",
)


def build_catalog() -> DatasetRegistry:
    """Load only reviewed release metadata, preserving the Phase 1 population snapshot."""
    registry = DatasetRegistry()
    records = json.loads(files("ugdata").joinpath("reviewed.json").read_bytes())
    if not any(
        r["id"] == POPULATION.id
        and r["version"] == POPULATION.version
        and r["sha256"] == POPULATION.retrieval.sha256
        for r in records
    ):
        registry.register(POPULATION)
    for r in records:
        projections = r["id"] == "population.projections"
        population = r["id"] == POPULATION.id
        publisher = "Uganda Bureau of Statistics" if projections else "The World Bank"
        terms = r["license_url"] if projections else POPULATION.snapshot.terms_url
        source_url = (
            "https://www.ubos.org/"
            if projections
            else "https://data.worldbank.org/indicator/" + r["code"]
        )
        schema = (
            (
                Field("area_type", "string"),
                Field("area", "string"),
                Field("parent", "string"),
                Field("year", "int64"),
                Field("sex", "string"),
                Field("population", "int64"),
            )
            if projections
            else POPULATION.schema[:3]
            + (POPULATION.schema[-1] if population else Field("value", "Float64"),)
        )
        snapshot = Snapshot(
            datetime.fromisoformat(r["retrieved_at"]),
            date.fromisoformat(r["updated"]) if r["updated"] else None,
            r["schema_version"],
            tuple(r["providers"].split(";\n")),
            f"{publisher}: {r['title']}: {r['providers']}",
            terms,
        )
        if population and r["version"] == POPULATION.version:
            if r["sha256"] != POPULATION.retrieval.sha256:
                raise ValueError("Existing population version has another digest")
            snapshot = Snapshot(
                POPULATION.snapshot.retrieved_at,
                snapshot.upstream_updated,
                snapshot.schema_version,
                snapshot.providers,
                snapshot.attribution,
                terms,
            )
        record = DatasetMetadata(
            id=r["id"],
            title=POPULATION.title if population else r["title"],
            description=r["description"],
            publisher=publisher,
            source_url=source_url,
            publication_date=None,
            version=r["version"],
            license=r["license"]
            if projections
            else r["license"] + " with World Bank Dataset Terms",
            schema=schema,
            retrieval=Retrieval("https" if projections else "wdi", r["endpoint"], r["sha256"]),
            snapshot=snapshot,
            format="ubos-projections-v1"
            if projections
            else ("wdi-population-v1" if population else "wdi-series-v1"),
            indicator=r["code"],
            publisher_title=r["title"],
            publisher_unit=r["unit"],
            standardized_unit=r["standardized_unit"],
            temporal_frequency="annual",
            temporal_reference=r["temporal_reference"],
            geographic_reference_period=r["geographic_reference_period"],
            observation_basis=r["observation_basis"],
            source_years=tuple(r["returned"]),
            source_rows=r["rows"],
            populated_observations=r["usable"],
            missing_observations=r["missing"],
            methodology=r["methodology"],
            source_fields=tuple(r["source_fields"]),
            source_row_unit=r["source_row_unit"],
            unit="persons" if population else r["unit"],
            value_rule=r["rule"],
            tags=tuple(r["tags"]),
            geographic_level="district, city, subregion" if projections else "national",
            coverage=tuple(r["coverage"]),
            license_evidence=r["evidence"],
            limitations=" ".join(filter(None, [r["limitations"], r["notes"]]))
            or "Historical values may be revised by WDI.",
            methodology_url=r.get("methodology_url", r["evidence"]),
            transformations=(
                "Select Uganda",
                "Rename fields",
                "Sort by year",
                "Preserve missing values",
            )
            if not projections
            else (
                "Preserve published geography and sex labels",
                "Extract midyear year",
                "Sort by geography, year and sex",
            ),
        )
        registry.register_version(record, make_default=True)
    for r in json.loads(files("ugdata").joinpath("spatial-reviewed.json").read_bytes()):
        geometry = dict(r["spatial"])
        geometry["geometry_types"] = tuple(geometry["geometry_types"])
        geometry["bbox"] = tuple(geometry["bbox"])
        spatial = SpatialMetadata(**geometry)
        registry.register_version(
            DatasetMetadata(
                id=r["id"],
                title=r["title"],
                description=r["description"],
                publisher=r["publisher"],
                source_url=r["source_url"],
                publication_date=date.fromisoformat(r["published"]) if r.get("published") else None,
                version=r["version"],
                license=r["license"],
                format="geojson-v1",
                retrieval=Retrieval("boundary-https", r["endpoint"], r["sha256"]),
                snapshot=Snapshot(
                    datetime.fromisoformat(r["retrieved_at"]),
                    None,
                    "1",
                    tuple(r["providers"]),
                    r["attribution"],
                    r["terms_url"],
                ),
                schema=tuple(Field(p, "string") for p in r["properties"])
                + (Field("geometry", "geometry"),),
                spatial=spatial,
                geographic_level=spatial.admin_level,
                geographic_reference_period=spatial.vintage,
                limitations=r["limitations"],
                license_evidence=r["terms_url"],
                tags=("boundary", "geography", spatial.admin_level),
            ),
            make_default=True,
        )
    return registry
