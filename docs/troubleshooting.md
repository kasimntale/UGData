# Troubleshooting

| Symptom | Recovery |
| --- | --- |
| Python or pip missing | Verify the interpreter and use its explicit path with -m pip. Follow installation.md. |
| Missing GIS libraries | Install the local build with geo in the same environment as the importing interpreter. |
| Unsupported Python or wheel | Use a supported interpreter and compatible wheel. Python 3.12 has runtime evidence. Record OS, CPU and version. |
| SourceError, timeout or outage | Retry later or recover verified historical bytes from private retention. |
| Changed response or ChecksumError | Preserve the pinned record. Restore exact bytes or install a separately reviewed version. |
| Missing historical/offline object | Find the compatible backup and trusted wheel, restore to a clean directory and select offline=True. |
| Corrupted working cache | Inspect cache_report(), preserve evidence, then recover_cache(id, version) from verified retention. |
| Read-only storage, disk full or permission failure | Choose a writable user-controlled cache_dir and check disk space and filesystem restrictions. |
| DatasetNotFoundError | Inspect list_datasets() and versions(id). New reviewed catalogs arrive through trusted software releases. |
| Ambiguous area | Use a provider feature_id or UBOS area_type, parent and area together. |
| Unsupported filter or comparison | Consult release schema and time/geographic definitions. Duplicate join keys require correction. |
| GeoJoinError | Inspect its report and establish compatible crosswalk evidence. No real production pair is approved. |
| PartialExportError | Inspect published and failed paths. Verify the notice and digest. Retry with a fresh basename after reviewing existing files. |
| CSV formula rejection | Review text cells and headings. Explicit csv_formula_policy='preserve' keeps literal strings for a CSV parser and records that choice. |

Report package, Python and OS versions, dataset ID/version, traceback and a small synthetic reproduction. Omit credentials, restricted data and private archives. Maintainer reporting contact remains a publication checklist item. [Installation](installation.md) · [Cache](cache.md) · [Exports](exports.md)
