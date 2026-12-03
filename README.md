# UGData

UGData provides a Python interface for discovering Ugandan dataset releases, inspecting their provenance and loading verified source artifacts. Version `0.1.0.dev0` establishes the library foundation. The default catalog contains **zero datasets**. All test records are synthetic and live under `tests/`.

## Install from this checkout

Use Python 3.10 or newer in a virtual environment. From the repository root, run:

```sh
python -m pip install -e .
```

## Explore the catalog

```python
from ugdata import info, list_datasets, load, search

releases = list_datasets()  # () in Phase 0
matches = search("education")  # case-insensitive substring
for release in matches:
    print(info(release.id).publisher)
    path = load(release.id)  # pathlib.Path containing verified raw bytes
```

Discovery returns immutable metadata records sorted by ID. A blank search lists all releases. An unknown ID raises `ugdata.errors.DatasetNotFoundError`. The package reads local files through the built-in `local` adapter. Applications can supply their own `DatasetRegistry` to each function and pass named adapters to `load()`.

## Cache and integrity

Each load checks the artifact against the SHA-256 in its metadata. Use `load(..., cache_dir=...)` or set `UGDATA_CACHE_DIR` to choose a cache location. The default uses the user cache directory on Windows, macOS or Linux. Treat returned files as read-only. A checksum mismatch raises `ugdata.errors.ChecksumError`. If a cached file is damaged, remove that digest file and retry with a trusted source.

## Rights and provenance

The [MIT license](LICENSE) covers the software. Each dataset retains its publisher's terms. Catalog review requires documented rights for the proposed access and redistribution model, a verifiable release, a schema and a pinned artifact digest.

See the [architecture](docs/architecture.md), [development roadmap](docs/roadmap.md), [contribution guide](CONTRIBUTING.md), [security policy](SECURITY.md) and [changelog](CHANGELOG.md).
