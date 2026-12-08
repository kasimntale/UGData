# Known limitations

- WDI endpoints can revise historical responses. Recover the reviewed bytes from the pinned immutable public WDI archive; preserve its digest and release membership. Public mirroring of UBOS and geographic raw data remains outside approval.
- The spatial catalog represents 2017. Current district and city polygons are absent. These are third-party cartographic releases with provider feature IDs.
- There are zero approved production statistical-to-spatial links. Real population-density mapping remains unsupported.
- The 2017 outline measures 209,005.97 km². The 2020 COD-AB comparison measures 241,512.37 km² by the same ellipsoidal method. The cause remains unresolved. Neither establishes official land area.
- APAA has 9,456 separately reported census residents with unresolved administrative classification.
- UBOS projections and census counts use different definitions and reporting hierarchies. Names need area type and parent.
- Geodesic distance is a straight-line measurement. Road and walking accessibility require route evidence.
- pandas and GeoPandas can bypass safeguards and discard or retain stale attributes.
- Hosted Windows, Ubuntu and native Apple Silicon macOS base/GIS checks passed.
  Older macOS deployment targets, Intel Macs and real private-archive restoration
  on a second physical research computer remain unverified. Hosted synthetic
  archive tests are distinct from the separately completed anonymous recovery
  of all 26 WDI releases. Production PyPI artifacts retain their approved
  historical pending-publication README wording; repository/site updates are separate.

[Boundary evidence](boundary-sources.md) · [UBOS](ubos.md) · [Release audit](release-audit.md)
