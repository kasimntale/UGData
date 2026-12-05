# Using the reviewed observations

For polygon measurement, explicit geographic joins, missing population in density calculations and a runnable synthetic map, see the [geospatial guide](geospatial.md).

## Select a place and period

```python
import ugdata as ug

population = ug.load("population.national", start_year=2000, end_year=2025)
cities = ug.load("population.projections", area_type="city", year=2030, sex="female")
print(cities[["area", "parent", "population"]])
kampala = ug.load(
    "population.projections",
    area_type="city",
    area="Kampala Capital City",
    parent="Uganda",
    year=2030,
    sex="female",
)
print(kampala.attrs["dataset"].retrieval.sha256)
```

All tabular releases accept inclusive integer year bounds or one exact year. An out-of-coverage year returns an empty frame with the same columns and provenance. WDI series cover Uganda nationally. The projections accept `area_type`, `area`, `parent` and `sex`. Compare full labels case-insensitively. The returned strings retain publisher spellings. Use both type and parent to resolve a repeated place name. An unknown geography raises an error even if the year selection would return no rows.

Filtering follows validation of the entire pinned artifact. `attrs["dataset"]` describes the **full release**, including its counts, coverage, license and digest. WDI pagination in `source_metadata` also describes the full artifact. `attrs["filters"]` records the requested subset. Use `len(frame)` or `frame.iloc[:, -1].count()` to count returned rows or populated values. A verified cache hit works offline. Pandas operations and file formats can discard attributes. Save the dataset ID, version, checksum, units and selection alongside exported results.

## Compare published years

```python
ids = ["population.national", "economy.gdp", "economy.inflation"]
pins = {dataset: ug.info(dataset).version for dataset in ids}
table = ug.combine(ids, versions=pins, how="outer", start_year=1990, end_year=2025)
print(table[["year", "economy.gdp", "economy.inflation"]].head())
print(table.attrs["datasets"]["economy.gdp"].snapshot.attribution)
```

Each indicator keeps its own column and units. The two join keys are `country_code` and `year`. The default inner join includes keys present in every selected release, including keys carrying a source null. An outer join includes the union of keys. In an outer result a null can represent either a source null or an absent key. Load the individual releases to distinguish those cases. Neither join imputes values. Duplicate keys, incompatible levels and different year conventions raise errors. School-year enrolment can be compared with other school-year enrolment. Annual GDP, annual inflation and a midyear population estimate may be aligned by WDI observation year. Their within-year measurement windows and units remain indicator-specific.

## Summarise projections

```python
city_totals = ug.aggregate_projections(
    area_type="city", sex="Total", start_year=2030, end_year=2035
)
print(city_totals)
```

This gives the sum for the selected set of cities in each year. District-only sums describe districts and exclude cities. Each total already includes both sexes. Unrestricted operations such as `ug.load("population.projections").population.sum()` bypass the safeguards and add overlapping observations across sex, geography and years. See the [UBOS geography review](ubos.md) for the verified reconciliation relationships and reference periods.
