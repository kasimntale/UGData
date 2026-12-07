# Portable snapshots and distribution

## Private backup and recovery

Install the same UGData wheel on both systems. Keep a copy of that wheel with the backup. A new package may update release metadata. The importer compares each archived release manifest with the installed catalog, including the schema, provider attribution and licensing fields.

```python
from pathlib import Path
from ugdata.snapshots import backup, restore

# On the source computer, with a complete private snapshot directory
archive = backup(Path("private-backups") / "ugdata-dev4.zip")

# On the destination computer, after copying the archive privately
objects = restore(Path("private-backups") / "ugdata-dev4.zip")
print(len(objects))

import ugdata as ug

frame = ug.load("population.national", offline=True)
```

Both operations default to `UGDATA_SNAPSHOT_DIR`, or `~/.ugdata/snapshots` if unset. Backup reads only files named by reviewed digests and makes no network requests. It includes every registered version of each selected ID. Use `dataset_ids=["economy.gdp"]` for a subset and `source_dir=...` to back up verified files from another directory, including a populated working cache. A missing object aborts backup and identifies its digest. A successful backup atomically replaces the requested ZIP file.

`restore(path, target_dir=...)` stages and validates every object before installing any of them. To load from that destination, point `UGDATA_SNAPSHOT_DIR` there or pass the directory as `cache_dir`. Existing verified objects are reusable. If an existing file is corrupt, retain it for inspection and restore into a clean directory. Interrupted installation can leave a subset of complete verified objects. Running restore again completes the set. A private archive may include UBOS data. Keep it under the control of the authorized user.

## Archive format 1

The uncompressed ZIP contains `manifest.json` with integer `archive_format` and a list of release records, plus one `objects/<sha256>` regular file per distinct digest. Several reviewed releases may point to the same object. Full licenses as identified by publisher, terms URLs, citations, provenance, transformations, schemas, versions and checksums travel with the records. These are licensing notices and links. Consult the referenced terms for the legal text. Machine-specific local input paths are omitted. Times are serialized as ISO 8601.

The importer only opens the exact member names derived from trusted registry digests. It implements no general-purpose extraction. It rejects duplicate entries, unrecognized names or versions, revised metadata, encrypted or compressed entries, links, duplicate JSON fields, truncated data and digest mismatches. Format limits are 64 MiB per archive, 8 MiB per object, 2 MiB for the manifest, 512 objects and a 128 KiB central directory. Split large inventories into separate backups by ID.

## Restoring spatial and historical releases

Dev5 retains format 1 and authenticates the original dev3 statistical archive and dev4 geographic archive against installed release records. The public WDI path additionally authenticates the whole ZIP digest and compares its exact set of dataset/version pairs with the asset pin before importing anything. Keep a trusted compatible wheel with any archive whose records may later leave the installed catalog. Restoring an archive does not add records to the registry. [Public recovery and updates](updates.md)

Both geospatial sources fit within format 1 as individual GeoJSON files. Use `backup(path, dataset_ids=["geography.national", "geography.regions"], source_dir=cache)` after downloading both releases there. Restore into an empty user-controlled directory and pass that directory as `cache_dir` with `offline=True`. The Phase 4 catalog can authenticate the original Phase 3 statistical manifests. Newly available spatial fields are omitted when serializing older tabular records. Any historical release whose reviewed manifest is absent still needs the corresponding trusted catalog or wheel. [Worked example](geospatial.md)

The 8 MiB object ceiling remains in force. The larger HDX archive is a research input with multiple members. Introducing its layers would require a reviewed acquisition and derivation contract. Geometry bundles and shapefile sidecars are outside the current loading format.

## Dataset rights

| Reviewed releases | Distribution treatment | Conditions |
| --- | --- | --- |
| All 26 individually listed WDI indicators | Eligible for an attributed snapshot release under their recorded CC BY 4.0 indicator license and World Bank Dataset Terms | Carry the specific indicator's source, original provider(s), attribution, license/terms links, release digest and record of processing. For both `technology.internet_usage` and `technology.mobile_subscriptions`, explicitly cite the International Telecommunication Union. Recheck indicator-specific third-party exceptions when reviewing each new release. |
| `population.projections` | Direct UBOS acquisition and private backup for this release | Cite UBOS, link to the figures in context, and identify processing. UBOS requires written permission for commercial onward supply of full publication or newsletter contents. Obtain explicit clearance covering the proposed full CSV mirror, intended audience and onward commercial use before including this artifact in a public UGData archive. |
| `geography.national` and `geography.regions` | Direct geoBoundaries download and private recovery in UGData | ODbL permits conditional redistribution. Credit OpenStreetMap contributors, Wambacher and geoBoundaries. Review attribution, accompanying license, share-alike and database-access obligations for the proposed public use. Both are outside the approved WDI asset. |
| Deferred census workbook and other GIS candidates | Outside the reviewed catalog | Review permitted use and geographic evidence before any release. |

The MIT license covers UGData software. The catalog links each WDI series to its own licensing evidence. World Bank terms contain specific attribution and third-party provisions. [Dataset catalog](catalog.md) · [World Bank Dataset Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [UBOS reproduction guidelines](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/) · [UBOS copyright policy](https://www.ubos.org/about-us/copyright-disclaimer-and-privacy-policy/)

## Initial distribution decision

| Option | Size, maintenance and researcher experience |
| --- | --- |
| GitHub release asset | After explicit authorization, publish one WDI-only format-1 archive alongside matching release metadata and its checksum. The 26 raw WDI objects occupy 385,660 bytes. Users download one file once, restore against their installed registry, then work offline. Preserve earlier assets and digest pins as releases accumulate. GitHub documents a limit of under 2 GiB per asset. [Release assets](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) |
| Small objects in the wheel | WDI would add up to 385,660 uncompressed data bytes plus notices to every installation and every software release. Convenient for offline installs, but ties corrections and rights review to package publication. |
| Dedicated versioned data repository | Useful when data releases outnumber software releases or need independent maintainers. Requires another repository and a version catalog, and Git history retains removed binary versions. |
| Authorized immutable publisher file | Prefer a version-specific official URL when the publisher commits to retention. Pin the digest and preserve attribution. The two registered source types currently expose mutable responses. |
| Live publisher retrieval | Lightweight initial install, requires publisher availability and exact pinned bytes. A changed response is a candidate for a newly reviewed version. To reproduce a historical release after revision, recover a verified local or authorized archived copy. |

The [WDI-only immutable release](https://github.com/kasimntale/UGData/releases/tag/data-wdi-2026-12-07)
is now the registered public recovery route. Its ZIP is 526,360 bytes, with SHA-256
`1bf00ede24fe960392eceecfe47d7a95ffc4dcdaca78492804a38d4776803c75`
and numeric asset identity 845550762. Choose the individually reviewed WDI IDs
explicitly when calling `backup`. The UBOS raw object is 2,419,054 bytes and follows
the direct-source policy above. Spatial acquisition uses a separate allow-listed
geoBoundaries snapshot endpoint. Its content-addressed URL and verified digest
support private retention. No UBOS or geographic raw data is in the public archive.
