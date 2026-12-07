# Data licensing and citation

MIT licenses UGData software. Dataset records carry their own providers, license evidence and attribution.

| Material | Reviewed treatment |
| --- | --- |
| WDI indicators | CC BY 4.0 with World Bank Dataset Terms and indicator-specific provider credits. Retain ITU credit for internet usage and mobile subscriptions. |
| UBOS projections | Direct acquisition and private retention. Cite UBOS, identify processing and preserve context. Obtain clearance covering proposed full-data public mirroring and commercial onward supply. |
| Historical geography | OpenStreetMap-derived ODbL via Wambacher and geoBoundaries. Review attribution, share-alike and database-access obligations for intended onward use. |

The intended public archive contains WDI only. UBOS and geographic mirroring remain outside UGData's approval. Local exports preserve available notices and require review of the intended downstream use. [Individual evidence](catalog.md) · [Rights and distribution](snapshots.md)

## Cite software and source

CITATION.cff credits Ntale Kasim using the author's supplied public name and GitHub
profile. The intended repository is kasimntale/UGData. The intended documentation
location is configured for its GitHub Pages subpath. The confirmed conduct contact
is [kasimntale2@gmail.com](mailto:kasimntale2@gmail.com). Enabled private security
reporting and verified publisher configuration/package ownership remain publication
requirements. No DOI, ORCID or affiliation has been assigned.

```python
import ugdata as ug

r = ug.info("technology.internet_usage")
print(r.title, r.version, r.retrieval.sha256)
print(r.snapshot.attribution, r.snapshot.retrieved_at.isoformat())
print(r.source_url, r.snapshot.terms_url)
```

A research citation should name original providers, indicator, reference years, reviewed version, checksum and retrieval timestamp. Describe transformations and filters. Cite UGData separately as software.
