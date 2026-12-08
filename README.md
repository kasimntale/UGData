# UGData

[![PyPI version](https://img.shields.io/pypi/v/ugdata.svg)](https://pypi.org/project/ugdata/)
[![Package checks](https://github.com/kasimntale/UGData/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/kasimntale/UGData/actions/workflows/ci.yml)

UGData provides reviewed Ugandan statistics and historical boundaries through Python.
It helps researchers, analysts and developers retain source definitions, missing
values, versions and attribution while working with ordinary pandas tables.

Version [0.1.0 is available on PyPI](https://pypi.org/project/ugdata/0.1.0/).
Source code, documentation and the reviewed WDI snapshot archive are public.
[Documentation](https://kasimntale.github.io/UGData/) ·
[Dataset catalog](https://kasimntale.github.io/UGData/catalog.html) ·
[GitHub repository](https://github.com/kasimntale/UGData) ·
[Software release](https://github.com/kasimntale/UGData/releases/tag/v0.1.0)

Lead author and maintainer Ntale Kasim maintains UGData independently. Its 29 datasets include 27 statistical
tables with 14,352 source rows, 13,934 populated values and 418 preserved nulls,
plus five features in two historical geographic layers. UGData is not officially
affiliated with the Ugandan government, UBOS or the World Bank. Publisher credits
identify original data sources.

## Install

Use Python 3.10+ and a virtual environment. Install from production PyPI:

```shell
pip install ugdata
pip install "ugdata[geo]"
```

The second command adds optional GIS dependencies. The base package requires
pandas and does not require GIS. [Platform-specific installation](https://kasimntale.github.io/UGData/installation.html)

The published 0.1.0 wheel and source distribution retain their approved bytes,
including historical pending-publication wording. Repository documentation can
be updated separately; it does not replace those immutable package artifacts.

## Start with metadata

```python
import ugdata as ug

print([r.id for r in ug.search("population")])
r = ug.info("population.national")
print(r.unit, r.version, r.retrieval.sha256)
population = ug.load(r.id, start_year=2000, end_year=2025)
print(population.tail())
economy = ug.combine(["economy.gdp", "economy.inflation"], how="outer", start_year=2000)
print(economy.attrs["units"])
```

Categories cover population, economy, education, health, agriculture, technology,
infrastructure and historical geography. Capabilities include source quality checks,
inclusive filtering, compatible comparisons, safeguarded projection aggregation,
verified cache recovery and exports with provenance. [Catalog](https://kasimntale.github.io/UGData/catalog.html)
· [Quickstart](https://kasimntale.github.io/UGData/quickstart.html) · [Tutorials](https://kasimntale.github.io/UGData/tutorials.html)

## Historical geography

```python
regions = ug.load_geo("geography.regions")
print(regions.crs)
print(ug.area_km2(regions))
```

The optional GIS stack loads third-party 2017 polygons. Current district/city polygons
and real population-density maps remain unsupported. Polygon surfaces establish no
official land-area denominator. [Geospatial guide](https://kasimntale.github.io/UGData/geospatial.html)

## Reproduce an analysis

Explicit versions and SHA-256 checks bind observations to reviewed releases.
`ug.load(r.id, version=r.version, offline=True)` loads verified local bytes. New
installations recover the 26 reviewed WDI releases from an attributed,
[immutable GitHub archive](https://github.com/kasimntale/UGData/releases/tag/data-wdi-2026-12-07),
verified against the installed asset identity and digest. UBOS and geographic raw
data use their publisher endpoints or a compatible private backup. check_updates inspects installed reviewed choices.
update materializes a selected reviewed version. [Versions](https://kasimntale.github.io/UGData/updates.html)
· [Offline recovery](https://kasimntale.github.io/UGData/offline.html) · [Exports](https://kasimntale.github.io/UGData/exports.html)

Source estimates, gross enrolment, modelled unemployment and projections retain
their distinct definitions and nulls. Cite original providers alongside UGData.
MIT licenses the software. World Bank terms and CC BY 4.0, UBOS reproduction
conditions and ODbL geographic terms apply to their respective data.
[Licensing and citation](https://kasimntale.github.io/UGData/licensing.html)

Hosted base/GIS tests now pass on Windows, Ubuntu and native Apple Silicon macOS
for Python 3.10–3.15. Exact runtimes, skips and remaining release gates are recorded
in the [Phase 7 report](https://github.com/kasimntale/UGData/blob/main/PHASE7_REPORT.md).
Local Windows and Ubuntu WSL verification also remains available. Contributors can install `".[dev,docs]"`, run
`python -m pytest` and build the site with `python -m mkdocs build --strict`.
See [contributing](https://kasimntale.github.io/UGData/contributing.html), [security](https://kasimntale.github.io/UGData/security.html),
[limitations](https://kasimntale.github.io/UGData/limitations.html) and the [changelog](https://kasimntale.github.io/UGData/changelog.html).
