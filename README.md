# UGData

Version 0.1.0.dev5 includes a historical national outline and four regional polygons for Uganda. Install `python -m pip install ".[geo]"` from this checkout, then use `ug.load_geo("geography.regions")`. The 2017 outlines have materially different coverage from the 2020 humanitarian boundary. A population-density map requires a verified geographic correspondence. [Geospatial guide and examples](docs/geospatial.md)

UGData provides reproducible access to public Ugandan aggregate statistics. The catalog includes 26 national World Development Indicators (WDI) and one Uganda Bureau of Statistics (UBOS) population projections table. Discover releases offline, download their verified source bytes or load typed pandas DataFrames.

## Install and explore

From this checkout, use Python 3.10 or newer in a virtual environment and run `python -m pip install -e .`. Pandas is the core table dependency. For development install `python -m pip install -e ".[dev]"`.

```python
import ugdata as ug

records = ug.list_datasets()
economy = ug.list_datasets(category="economy", publisher="The World Bank")
matches = ug.search("fertility")
meta = ug.info("economy.gdp")
print(meta.unit, meta.coverage, meta.snapshot.attribution, meta.license_evidence)

comparison = ug.combine(
    ["population.national", "economy.gdp", "economy.inflation"],
    start_year=2000,
    end_year=2025,
)
print(comparison.tail())
print(comparison.attrs["units"])

city = ug.load(
    "population.projections", area_type="city", area="Kampala Capital City", year=2030, sex="female"
)
print(city[["area", "year", "sex", "population"]])
print(ug.quality_report("education.literacy").to_dict())
```

For a historical trend plot, install the optional plotting backend with `python -m pip install matplotlib`, then run:

```python
import matplotlib.pyplot as plt
import ugdata as ug

ug.load("economy.gdp_per_capita").plot(x="year", y="value", ylabel="Current US$ per person")
plt.show()
```

## Versions, storage and offline use

```python
import ugdata as ug

dataset = "population.national"
print(ug.versions(dataset))
print(ug.check_updates(dataset))
release = ug.info(dataset).version
path = ug.download(dataset, version=release)
frame = ug.load(dataset, version=release, offline=True)
print(path, frame.attrs["dataset"].snapshot.retrieved_at)
```

UGData checks SHA-256 on every cache hit and before writing an artifact obtained from a local archive or publisher. Choose the working cache via `cache_dir=`, `UGDATA_CACHE_DIR`, or the platform default. The independent private archive defaults to `~/.ugdata/snapshots`. Set `UGDATA_SNAPSHOT_DIR` to a restored backup directory containing files named by their full digest. An offline load can populate a fresh working cache from that archive. Ordinary downloads populate the working cache. Back up the digest-named bytes before clearing it if a maintainer archive is unavailable.

The package ships reviewed manifests. Public sources may revise the response behind a URL. Once changed, a historical release requires its original bytes. `ChecksumError` signals changed or damaged bytes, `OfflineError` a missing offline object and `DatasetNotFoundError` an unknown version. See [snapshot recovery](docs/architecture.md).

## Interpreting and crediting the data

Identifiers use a subject followed by a measure, for example `economy.gdp_per_capita`. WDI tables use `country_code`, `country_name`, `year` and nullable `value`. The original population API retains its nullable integer `population` column. Missing values and years retain their source meaning. UBOS supplies named geographic areas and sex-disaggregated projections. Districts, cities and subregions overlap with higher-level totals. The 2024 census enumeration, WDI midyear estimates and UBOS midyear projections are different measures.

Each WDI series has indicator-specific CC BY 4.0 evidence, subject to World Bank dataset terms. Cite the World Bank, indicator and listed providers, including ITU for the two telecommunications measures. Identify transformations. UBOS has its own reproduction conditions. Cite UBOS, link to the figures in context and identify processing. Its terms require written permission for commercial onward supply of full publications. The MIT license covers the code. [Catalog and individual evidence](docs/catalog.md) · [World Bank terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [UBOS usage guidelines](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/)

See the [architecture](docs/architecture.md), [contributor workflow](CONTRIBUTING.md), [source research](docs/ubos.md), [roadmap](docs/roadmap.md), [security policy](SECURITY.md) and [changelog](CHANGELOG.md).

For inclusive filters, comparison keys, release provenance and aggregate formulas, see the [research examples](docs/analysis.md). The [quality guide](docs/quality.md) describes the findings returned by `validate` and `quality_report`.

On a fresh installation the 29 releases currently depend on exact bytes at their source URLs or a compatible local backup. The WDI public archive client is implemented and tested locally. A public asset still requires authorization, publication and a trusted catalog pin. For local recovery, use `ug.cache_report()` to inspect both stores and `ug.recover_cache(dataset)` to restore a damaged working copy. [Update policy](docs/updates.md) · [Cache management](docs/cache.md) · [Portable backup and rights](docs/snapshots.md) · [Export and provenance](docs/exports.md)
