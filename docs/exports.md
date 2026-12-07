# Exporting local results

`ug.export(frame, path)` writes the result and a UTF-8 JSON provenance sidecar. It returns both paths. Use CSV for a statistical DataFrame, GeoJSON for longitude/latitude features, or GeoPackage for a spatial layer in its current CRS. GeoPackage uses a layer named `observations`. All three writers omit the pandas index. Keep identifiers that you need as ordinary columns.

```python
import json
from hashlib import sha256
from pathlib import Path

import ugdata as ug

frame = ug.load("population.national", start_year=2000, end_year=2020)
data, notice = ug.export(frame, Path("research") / "uganda-population-2000-2020.csv")
metadata = json.loads(notice.read_text(encoding="utf-8"))
assert sha256(data.read_bytes()).hexdigest() == metadata["sha256"]
assert metadata["sources"][0]["sha256"] == frame.attrs["dataset"].retrieval.sha256
```

The first digest covers the exported bytes. Each source digest identifies the corresponding pinned publisher artifact. The notice records the contributing releases, provider attribution, terms links, units, source limitations, row count, output CRS and applicable analysis details. These include year and geographic filters, aggregation formula and number of areas, join keys and mode, crosswalk evidence, unmatched reports and transformation history. UGData accepts NumPy integer year filters and writes them as JSON integers. Arbitrary pandas edits may discard or retain stale attributes. The sidecar records the provenance available to UGData at export time.

## CSV for spreadsheet and programmatic use

The default `csv_formula_policy="reject"` checks string cells and column headers for formula-like prefixes, including common full-width variants. A failed check writes neither output. Numeric negative observations retain their numeric values. Embedded commas, quotation marks, carriage returns and newlines are escaped using CSV quoting and CRLF record separators. CSV readers may infer types, missing values or dates differently. Use the release schema when reading for analysis.

For a faithful export of an intentional text value beginning with a spreadsheet formula character, select `csv_formula_policy="preserve"` explicitly and read it with a CSV parser. Its literal value is preserved and the choice is recorded in the notice. Opening it in a spreadsheet can evaluate that text. Spreadsheet import settings, locales and later editing can change interpretation. [OWASP CSV guidance](https://community.owasp.org/attacks/CSV_Injection)

## File publication and recovery

Choose a new filename in a directory under your control. UGData fully stages the data and notice on the destination filesystem before publishing either. It installs the complete notice first and the complete data second. A reader should require both names and verify the data digest. Each name is installed exclusively. A pre-existing data file or sidecar causes a refusal. Concurrent UGData exporters at the same name compete for the notice first and only one can publish the pair.

Windows uses its no-overwrite rename operation. POSIX normally uses a hard link. On Linux and macOS, a filesystem that rejects hard links can use the operating system's exclusive rename when supported. Unsupported primitives, cross-device moves and permission errors surface to the caller. Network-share behavior depends on the server and filesystem.

An interruption between the two operations can leave an orphan notice. If the data installation raises a filesystem error in the running process, `ugdata.exports.PartialExportError` names the successfully published notice in `published` and the intended data path in `failed`. The original OS error is available as `__cause__`. Inspect both paths and checksums before deciding whether to remove a file. A retry with a fresh basename avoids touching unrelated files. Power loss and process termination can prevent an exception from reaching the caller. The two names have no shared atomic commit or power-loss durability guarantee.

## Distribution

`distribution=True` permits only catalog-reviewed WDI sources and writes attribution notices. A normal local export can include UBOS or historical geoBoundaries data. Retain notices, consult each dataset's terms before any onward supply and review any columns you added independently. Export runs entirely locally. [Source and distribution terms](snapshots.md) · [Geographic use and licensing](geospatial.md)
