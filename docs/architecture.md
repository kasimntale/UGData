# Catalog, transport and snapshot contract

## Release selection

`DatasetRegistry` accepts one default record per ID and indexes snapshots by (ID, version). `register_version()` adds another immutable record. Selecting it as default requires `make_default=True`. Duplicate versions are rejected. Complete registrations before sharing a registry between threads. The module-level catalog ships one reviewed manifest. All public functions accept isolated registries.

## Retained population snapshot

| Manifest field | Value |
| --- | --- |
| ID / version / schema | `population.national` / `2026-12-03.e08eca29` / `1` |
| Provider | The World Bank, World Development Indicators (API source 2) |
| Country and indicator | UGA (UG), SP.POP.TOTL |
| Retrieved (UTC) | 2026-12-03 10:24:14.051070 |
| WDI upstream update | 2026-11-11, from the response header |
| Indicator publication date | Unknown |
| Artifact | 12,953 bytes, one original JSON response |
| SHA-256 | `e08eca293bd4d7653b3dbef74744affb6b9f84e78fe3569a019a1e4913434f16` |
| Coverage | 66 unique years, 1960–2025 inclusive, no missing values in this snapshot |

The request selects one country, one indicator and 100 rows per page. The adapter reads pagination counts, checks the response length on each page and requires stable source, update date and totals across pages. A single-page artifact preserves the exact HTTP body. Multiple pages form a JSON array containing the original page bodies in order, joined by ASCII commas with no extra whitespace. The SHA-256 always covers the complete artifact. [Source endpoint](https://api.worldbank.org/v2/country/UGA/indicator/SP.POP.TOTL?format=json&per_page=100) · [API documentation](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation)

## Interpretation and rights

World Bank WDI reports midyear population estimates for all residents. These annual estimates can incorporate census and demographic inputs and can change between vintages. The global metadata lists UN Population Division (World Population Prospects), national statistical offices (databases and publications), Eurostat (demographic statistics) and UN Statistics Division (Population and Vital Statistics Report). The response supplies no per-year provider attribution. [Indicator methods and sources](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.POP.TOTL)

The indicator page identifies CC BY 4.0. World Bank terms require attribution to the Bank and data providers, passing on acknowledgment requirements and avoiding implied endorsement. The terms provide for mediation and arbitration and identify possible third-party exceptions in dataset metadata. Refer users to the terms when sharing data. Keep the original attribution, identify any modifications and link the license. The package supplies the reviewed manifest and downloads directly from the Bank. [Indicator licensing](https://data.worldbank.org/indicator/SP.POP.TOTL) · [World Bank terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License](https://creativecommons.org/licenses/by/4.0/)

## Retrieval and parsing

1. `download()` resolves a manifest and verifies any existing digest-named cache file. An offline miss raises before creating a cache or opening a source.
2. On a miss the adapter opens a local file or performs HTTPS GETs to allow-listed hosts. It rejects redirects, credentials in URLs, unexpected ports and traversal paths. Default OS/Python TLS verification applies. The 20-second socket timeout covers connection and individual reads. The transport spools chunks, limits size to 8 MiB and retries transient failures up to three total attempts. A valid Retry-After extends backoff. Delays above 30 seconds terminate the request. The WDI adapter also bounds total snapshot size and page count.
3. The Phase 0 cache copies the stream into a temporary file, verifies SHA-256, then renames it into place. Concurrent misses may fetch twice. Failed verification cannot publish the new bytes. A corrupt cache hit raises and leaves the file for inspection. A verified backup can be restored under the same digest filename.
4. `load()` uses the same verified path, validates the WDI source, country, indicator, counts, years, integer ranges and uniqueness, and constructs the table documented in the README. Raw fields remain available via `download()`. The manifest and response header travel with the in-memory frame in `attrs`.
5. Cache locations are per user by default (LocalAppData on Windows, Library/Caches on macOS, XDG cache on Linux). Cache files persist until removed. Access assumes a user-controlled directory.

## Historical retention

An API query identifies mutable content. Keep old manifests, software versions and verified cache backups. For a new vintage, retrieve into staging, record the UTC timestamp and upstream update, compare all observations, review rights, compute the digest and add a separate version. Never update a digest in place. A future independently hosted archive would require an authorized publisher, retained attribution and license notices, access consistent with provider terms and content-addressed objects. This phase creates no public archive.
