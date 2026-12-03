"""Reviewed snapshot manifests. Distribution contains metadata only."""

from datetime import date, datetime

from .metadata import DatasetMetadata, Field, Retrieval, Snapshot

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
