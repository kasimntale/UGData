# Choosing and recovering a dataset release

`ug.versions(id)` lists reviewed versions in registration order. `ug.info(id, version)` identifies their SHA-256 digest, source, units, license and attribution. The default comes from the installed catalog. Version identifiers are opaque. Record the dataset version and digest with your analysis.

```python
import ugdata as ug

dataset = "population.national"
release = ug.info(dataset)
status = ug.check_updates(dataset, current_version=release.version)
print(status.reviewed_versions, status.cached_versions, status.different_default)
print(status.retrieved_at, status.upstream_updated)
ug.update(dataset, version=release.version)
frame = ug.load(dataset, version=release.version, offline=True)
```

`check_updates` hashes known working-cache objects and reads the installed catalog offline. A corrupt hit raises an integrity error. Dates refer to acquisition of the default reviewed artifact and the publisher's recorded update date, which can be unknown. Inspect a particular historical release through `info`. Updates install another reviewed digest alongside existing versions. Software installation and changes to the default happen separately. Dataset discovery, package import and cache inspection initiate no background requests.

| Fresh-install source | Current availability |
| --- | --- |
| 26 WDI releases | Pinned public GitHub asset 845550762, verified against its reviewed digest and exact release membership. No account or token is required. Explicit publisher-adapter overrides remain available for source checks. |
| UBOS projections | Direct UBOS retrieval or a privately retained verified copy. Permission for a public full-data mirror remains outstanding. |
| Two 2017 geoBoundaries releases | Direct version-specific source URLs or private recovery. Availability depends on the host retaining the files. |

A cache miss tries private retention before network access. Offline mode stops there. A configured WDI asset is fetched by immutable asset identity, then verified against its catalog-pinned digest, exact release membership and each reviewed manifest and payload. A missing or damaged configured asset raises an error. With no assigned asset, the loader tries the reviewed publisher route and verifies the raw bytes. When the publisher revises the response, restore a compatible backup or install a separately reviewed release. A checksum of newly observed bytes only identifies the candidate. [Cache](cache.md) · [Archive compatibility and rights](snapshots.md)

The source-checkout command `python -m maintainer.acquire --check` explicitly fetches upstream statistics for review. Changed captures stay in candidate staging. A maintainer compares source observations, schema, dates, geography, units and rights, retains the approved artifact and registers a distinct version. Historical data and defaults never change in response to an unattended network check.

The installed software is the catalog trust anchor. Independently distributed catalogs would need authenticated releases, version selection, rollback policy and a retained history of trusted metadata. The initial release uses new trusted wheels to deliver reviewed catalog additions. Keep the corresponding wheel with historical archives. 

For an authorized public WDI release, select only individually cleared ID/version pairs, produce a format-1 archive with notices and verify it locally. Preserve the release on an immutable GitHub release, then review its numeric API asset URL, full archive SHA-256 and exact membership in the next trusted wheel. The client accepts one validated GitHub asset CDN redirect. A mutable tag, network-supplied digest or remote manifest cannot establish trust. [GitHub release asset API](https://docs.github.com/en/rest/releases/assets#get-a-release-asset) · [Immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)
