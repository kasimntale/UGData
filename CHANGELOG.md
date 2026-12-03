# Changelog

## 0.1.0.dev1 (unreleased)

- Added `population.national`, a pinned WDI snapshot with recorded provenance and attribution.
- Moved raw retrieval to `download()`. The public `load()` now returns a pandas DataFrame.
- Added bounded HTTPS retrieval, pagination, explicit version selection and verified offline access.
- Added synthetic transport and parser tests and a separately invoked live row comparison.

## 0.1.0.dev0 (unreleased)

- Established the Python 3.10+ package and its empty production catalog.
- Added release metadata, registry discovery and binary source adapters.
- Added local file retrieval and a SHA-256-verified filesystem cache.
- Added synthetic offline tests, Ruff checks and cross-platform CI configuration.
