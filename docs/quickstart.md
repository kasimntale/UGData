# Quickstart

Discovery reads reviewed local metadata without a network request.

```python
import ugdata as ug

print([r.id for r in ug.list_datasets()])
print([r.id for r in ug.search("population")])
record = ug.info("population.national")
print(record.unit, record.version, record.snapshot.providers)
print(record.retrieval.sha256)
```

A first load needs exact source bytes or verified local recovery material.

```python
population = ug.load(record.id, start_year=2000, end_year=2025)
print(population[["year", "population"]].tail())
comparison = ug.combine(["economy.gdp", "economy.inflation"], how="outer", start_year=2000)
print(comparison.attrs["units"])
print(comparison.isna().sum())
cached = ug.load(record.id, version=record.version, offline=True)
print(ug.check_updates(record.id, current_version=record.version))
```

Population columns are country_code, country_name, year and nullable integer population in persons. Other WDI series use nullable value in their own reviewed units. Filtering retains the full release record and adds selection attributes. Keep source nulls. Export to a fresh filename and retain both outputs.

```python
from pathlib import Path

data, notice = ug.export(population, Path("results") / "population.csv")
print(data, notice)
```

[Offline recovery](offline.md) · [API contracts](api.md) · [Tutorials](tutorials.md)
