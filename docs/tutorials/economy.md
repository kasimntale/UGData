# Uganda economic indicators

Compare annual GDP, inflation and modelled unemployment.

## Requirements

Install the local UGData build. Prepare the required reviewed datasets in a cache using downloads or private snapshot restoration. Run from the checkout so examples is importable.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ugdata as ug
from examples.research_tutorials import economy

# Use a directory populated by verified download or snapshot restoration.
cache = Path("prepared-cache")
options = dict(cache_dir=cache, offline=True)
frame = economy(options)
print(frame.head())
```

## Interpretation

GDP is current US dollars, inflation is an annual rate, and unemployment is a modelled labour-market share. Separate units require separate axes. Preserve nulls. A time-series association does not establish causation.

Inspect `ug.info('economy.gdp')` for the reviewed methodology, version, original providers, retrieval timestamp and attribution. Results are printed by the executed workflow. The documentation stores no invented values.

[Reviewed dataset and citation](../catalog.md#economygdp) · [Licensing](../licensing.md) · [Reproduction](../offline.md)

Additional series citations use [inflation](../catalog.md#economyinflation) and [modelled unemployment](../catalog.md#economyunemployment).
