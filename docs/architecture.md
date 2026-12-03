# Phase 0 architecture

## Catalog boundary

The module-level discovery functions use a private, initially empty registry. An application can build an isolated `DatasetRegistry(records)` and supply it via `registry=`. Duplicate identifiers raise `DuplicateDatasetError`. Registration is a setup operation. Finish registration before sharing a registry between threads.

Each immutable `DatasetMetadata` describes one active release with a stable identifier, publisher, canonical source page, publication date, version and rights statement. Its ordered schema contains named fields and logical types. `Retrieval` describes one raw artifact using an adapter name, locator and expected SHA-256. The source page establishes provenance while the locator tells the adapter where to read the bytes. Metadata validation checks structure. Maintainers verify provenance and terms during catalog review.

## Retrieval path

1. `load()` resolves the dataset ID before touching the filesystem.
2. The cache selects a filename derived exclusively from the validated digest. Identical bytes can be reused across releases.
3. On a hit, the loader hashes the cached file and raises `ChecksumError` on mismatch. The file remains available for investigation.
4. On a miss, the loader selects a named adapter. The built-in `local` adapter opens an absolute path. To add a source, implement `open(retrieval)` returning a context-managed binary stream and pass `adapters={"name": adapter}` to `load()`.
5. The cache streams bytes into a unique temporary file in the target directory, hashes them and closes the streams. A successful match permits atomic replacement at the digest path. Concurrent misses may repeat retrieval. Ordinary failures clean up the temporary file. A terminated process can leave a temporary file.
6. The caller receives a `pathlib.Path` to the original bytes. Parsing and schema enforcement belong to a future format layer.

## Failures and boundaries

All domain errors derive from `ugdata.errors.UGDataError`. Discovery distinguishes a missing ID from a duplicate registration. Retrieval failures expose `SourceError`, cache I/O failures expose `CacheError`, and digest mismatches expose its subtype `ChecksumError`. Wrapped I/O exceptions retain their cause.

The standard library supplies metadata types, binary I/O, SHA-256 and path handling. Phase 0 has no network adapter, background service, database or automatic cache eviction. Explicit `cache_dir` takes precedence over `UGDATA_CACHE_DIR` and the platform default.
