# Changelog

## 0.1.0.dev2 (unreleased)

- Expanded to 26 national WDI series and one official UBOS projections table.
- Added category and publisher filters, searchable units and tags, version discovery, and
  recovery from a private digest-addressed archive into a fresh offline cache.
- Added schema-aware numeric and CSV validation and a source-checkout acquisition command
  with per-release evidence, quality statistics and candidate update comparisons.
- Documented dataset-specific rights, source geography, coverage and deferred census tables.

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
