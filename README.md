# UGData

UGData provides a Python catalog of Ugandan data. The first reviewed dataset, `population.national`, contains annual World Bank World Development Indicators (WDI) estimates for Uganda. Discovery works offline. Loading a snapshot for the first time requires an internet connection or a restored cache.

## Install

From this checkout, use Python 3.10 or newer in a virtual environment.

```sh
python -m pip install -e .
```

Pandas is a core dependency because the standard `load()` interface returns a DataFrame. For development, install `python -m pip install -e ".[dev]"`.

## Discover and load

```python
import ugdata as ug

ug.list_datasets()
ug.search("population")
record = ug.info("population.national")

df = ug.load("population.national")
print(df.head())

raw_path = ug.download(record.id, version=record.version)
offline_df = ug.load(record.id, version=record.version, offline=True)
```

Discovery returns metadata records in identifier order. Search matches a case-insensitive substring in the ID, title, description or publisher. A blank query returns the catalog. Use `download()` for the verified raw file formerly returned by the Phase 0 `load()`.

## Population schema and attribution

The table has one row per reported year, sorted oldest first. Columns are `country_code` (ISO alpha-3 string), `country_name` (string), `year` (integer) and `population` (nullable integer, persons). Missing values remain missing. WDI describes annual midyear resident population estimates. UBOS census enumerations measure population at census reference dates. The parser records the snapshot and source response header in `df.attrs`.

**Data credit.** The World Bank: World Development Indicators, Population, total: UN Population Division, national statistical offices, Eurostat and UN Statistics Division. These are the sources listed for the global indicator. Country-year provider assignments are unavailable in the response. UGData selects Uganda, renames fields, preserves nulls and sorts by year. When sharing the table, retain attribution, link the license and World Bank terms, and describe transformations. The [indicator](https://data.worldbank.org/indicator/SP.POP.TOTL) carries [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) subject to the [World Bank dataset terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets). The [MIT license](LICENSE) covers UGData code.

## Snapshots and offline access

The default version in this checkout is `2026-12-03.e08eca29`. Its manifest pins the exact API response by SHA-256. WDI can revise historical values or response metadata. If the response changes, download raises `ChecksumError`. For reproducibility pin a version, retain its manifest and back up the file returned by `download()` under its digest filename. Restore the file into a chosen cache directory and pass `cache_dir=...` and `offline=True` to verify and use it. Release archives contain code and provenance only. A fresh installation may need a retained copy after upstream changes.

Cache selection follows explicit `cache_dir`, then `UGDATA_CACHE_DIR`, then the user cache directory. A cache hit always verifies bytes. Offline misses raise `OfflineError`; unknown IDs or versions raise `DatasetNotFoundError`. Exceptions live in `ugdata.errors`.

See the [snapshot record and architecture](docs/architecture.md), [roadmap](docs/roadmap.md), [contribution guide](CONTRIBUTING.md), [security policy](SECURITY.md) and [changelog](CHANGELOG.md).
