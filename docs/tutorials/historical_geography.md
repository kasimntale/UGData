# Historical geographic analysis

Inspect 2017 regions, measure ellipsoidal area and locate an example coordinate.

## Requirements

Install the local UGData build. Include the geo extra. Prepare the required reviewed datasets in a cache using downloads or private snapshot restoration. Run from the checkout so examples is importable.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ugdata as ug
from examples.research_tutorials import historical_geography

# Use a directory populated by verified download or snapshot restoration.
cache = Path("prepared-cache")
options = dict(cache_dir=cache, offline=True)
frame = historical_geography(options)
print(frame.head())
```

With matplotlib installed, `frame.boundary.plot()` draws the historical region outlines.

## Interpretation

Coordinates in this example identify demonstration points. The 2017 third-party polygons are approximate. Polygon surface is not official land area. The 209,005.97 versus 241,512.37 km² national comparison is unresolved. Geodesic distance measures a straight path, with no travel-time interpretation.

Inspect `ug.info('geography.regions')` for the reviewed methodology, version, original providers, retrieval timestamp and attribution. Results are printed by the executed workflow. The documentation stores no invented values.

[Reviewed dataset and citation](../catalog.md#geographyregions) · [Licensing](../licensing.md) · [Reproduction](../offline.md)
