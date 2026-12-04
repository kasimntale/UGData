# UGData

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

gdp = ug.load("economy.gdp")
population = ug.load("population.national")
comparison = (
    gdp[["year", "value"]]
    .rename(columns={"value": "gdp_current_usd"})
    .merge(population[["year", "population"]], on="year", validate="one_to_one")
)
print(comparison.tail())

projections = ug.load("population.projections")
print(projections.query("area_type == 'city' and sex == 'Total'").head())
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
