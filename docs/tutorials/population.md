# Uganda population trends

Load 2000–2025 estimates and inspect their historical trend.

## Requirements

Install the local UGData build. Prepare the required reviewed datasets in a cache using downloads or private snapshot restoration. Run from the checkout so examples is importable.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ugdata as ug
from examples.research_tutorials import population

# Use a directory populated by verified download or snapshot restoration.
cache = Path("prepared-cache")
options = dict(cache_dir=cache, offline=True)
frame = population(options)
print(frame.head())
```

For an optional plot install matplotlib, then run `frame.plot(x='year', y='population', ylabel='Estimated persons')`.

## Interpretation

These are World Bank midyear estimates. Revisions and methodology changes can affect comparisons. The population column is nullable integer persons.

Inspect `ug.info('population.national')` for the reviewed methodology, version, original providers, retrieval timestamp and attribution. Results are printed by the executed workflow. The documentation stores no invented values.

[Reviewed dataset and citation](../catalog.md#populationnational) · [Licensing](../licensing.md) · [Reproduction](../offline.md)
