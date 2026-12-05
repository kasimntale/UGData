"""Discover the advertised aggregate CSV and prepare its review manifest."""

import hashlib
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urljoin

import pandas as pd

from ugdata.https import HTTPSAdapter
from ugdata.ubos import ENDPOINT, REPORT, TERMS, parse_projections


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.urls.add(urljoin("https://www.ubos.org/", dict(attrs).get("href") or ""))


def projections_capture() -> tuple[dict, bytes]:
    transport = HTTPSAdapter(("www.ubos.org",))
    with transport.fetch("https://www.ubos.org/") as f:
        links = Links()
        links.feed(f.read().decode())
    if ENDPOINT not in links.urls:
        raise ValueError("Projections CSV no longer listed on official homepage")
    with transport.fetch(TERMS) as f:
        html = f.read().decode()
    start = html.find("This website belongs to Uganda Bureau of Statistics")
    end = html.find("The picture material", start)
    if start < 0 or end < start:
        raise ValueError("UBOS usage terms changed structure; inspect before retaining")
    rights = hashlib.sha256(html[start:end].encode()).hexdigest()
    with transport.fetch(ENDPOINT) as f:
        raw = f.read()
    retrieved = datetime.now(timezone.utc)
    frame = parse_projections(raw)
    # Independently compare original CSV keys and values with the parsed table.
    import io

    original = pd.read_csv(io.BytesIO(raw), dtype=str)
    expected = sorted(
        (r.area_type, r.area, r.parent, int(r.period[:4]), r.dim, int(r.value))
        for r in original.itertuples()
    )
    if expected != list(frame.itertuples(index=False, name=None)):
        raise ValueError("Parsed table differs from published CSV")
    sha = hashlib.sha256(raw).hexdigest()
    return dict(
        id="population.projections",
        code="population_projection",
        rule="count",
        title="Midyear population projections by area and sex",
        description=(
            "UBOS midyear projections for districts, cities and subregions "
            "on the 2024 census baseline."
        ),
        providers="Uganda Bureau of Statistics",
        unit="persons",
        license="UBOS usage and reproduction guidelines",
        license_url=TERMS,
        notes=(
            "Credit Uganda Bureau of Statistics, link to the source in context, and identify "
            "processing. Commercial onward supply of a full publication requires written "
            "permission."
        ),
        limitations=(
            "Projections. Totals overlap with sex components and subregions overlap "
            "with districts. Use one geographic level and sex dimension at a time. "
            "Source names are not administrative codes."
        ),
        evidence=TERMS,
        endpoint=ENDPOINT,
        tags=["population", "projections", "district", "city", "subregion"],
        retrieved_at=retrieved.isoformat(),
        updated=None,
        version=f"{retrieved.date()}.{sha[:8]}",
        sha256=sha,
        coverage=[int(frame.year.min()), int(frame.year.max())],
        returned=[int(frame.year.min()), int(frame.year.max())],
        source_row_unit="persons",
        rows=len(frame),
        usable=len(frame),
        missing=0,
        bytes=len(raw),
        source_fields=list(original.columns),
        schema_version="1",
        rights_hash=rights,
        methodology_url=REPORT,
    ), raw
