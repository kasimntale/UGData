# Digital transformation

Compare internet use, electricity access and mobile subscriptions.

## Requirements

Install the local UGData build. Prepare the required reviewed datasets in a cache using downloads or private snapshot restoration. Run from the checkout so examples is importable.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ugdata as ug
from examples.research_tutorials import digital

# Use a directory populated by verified download or snapshot restoration.
cache = Path("prepared-cache")
options = dict(cache_dir=cache, offline=True)
frame = digital(options)
print(frame.head())
```

## Interpretation

Subscriptions per 100 people can exceed 100. Internet and electricity access are shares with distinct populations and methodology. Preserve original providers, including ITU for telecommunications.

Inspect `ug.info('technology.internet_usage')` for the reviewed methodology, version, original providers, retrieval timestamp and attribution. Results are printed by the executed workflow. The documentation stores no invented values.

[Reviewed dataset and citation](../catalog.md#technologyinternet_usage) · [Licensing](../licensing.md) · [Reproduction](../offline.md)

Additional series citations use [electricity access](../catalog.md#infrastructureelectricity_access) and [mobile subscriptions](../catalog.md#technologymobile_subscriptions).
