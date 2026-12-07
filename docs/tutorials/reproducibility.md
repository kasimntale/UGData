# Reproducible research

Record the reviewed version and checksum, export with notices and restore privately.

## Requirements

Install the local UGData build. Prepare the required reviewed datasets in a cache using downloads or private snapshot restoration. Run from the checkout so examples is importable.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ugdata as ug
from examples.research_tutorials import reproducibility

# Use a directory populated by verified download or snapshot restoration.
cache = Path("prepared-cache")
options = dict(cache_dir=cache, offline=True)
with TemporaryDirectory() as output:
    frame = reproducibility(options, Path(output))
```

## Interpretation

Keep the compatible trusted wheel with the archive. Exported data and its JSON sidecar are two files. Keep both and verify the exported digest. A private backup does not authorize public mirroring of every dataset.

Inspect `ug.info('population.national')` for the reviewed methodology, version, original providers, retrieval timestamp and attribution. Results are printed by the executed workflow. The documentation stores no invented values.

[Reviewed dataset and citation](../catalog.md#populationnational) · [Licensing](../licensing.md) · [Reproduction](../offline.md)
