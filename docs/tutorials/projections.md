# Population projections

Select verified district and city labels, then aggregate city totals safely.

## Requirements

Install the local UGData build. Prepare the required reviewed datasets in a cache using downloads or private snapshot restoration. Run from the checkout so examples is importable.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ugdata as ug
from examples.research_tutorials import projections

# Use a directory populated by verified download or snapshot restoration.
cache = Path("prepared-cache")
options = dict(cache_dir=cache, offline=True)
frame = projections(options)
print(frame.head())
```

## Interpretation

These are midyear projections for 2025–2050. Choose one sex category and one geographic level. Districts and cities overlap with subregional categories. The source names are compound keys with area type and parent.

Inspect `ug.info('population.projections')` for the reviewed methodology, version, original providers, retrieval timestamp and attribution. Results are printed by the executed workflow. The documentation stores no invented values.

[Reviewed dataset and citation](../catalog.md#populationprojections) · [Licensing](../licensing.md) · [Reproduction](../offline.md)
