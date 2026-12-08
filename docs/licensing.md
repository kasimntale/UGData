# Data licensing and citation

MIT licenses UGData software. Dataset records carry their own providers, license evidence and attribution.

| Material | Reviewed treatment |
| --- | --- |
| WDI indicators | CC BY 4.0 with World Bank Dataset Terms and indicator-specific provider credits. Retain ITU credit for internet usage and mobile subscriptions. |
| UBOS projections | Direct acquisition and private retention. Cite UBOS, identify processing and preserve context. Obtain clearance covering proposed full-data public mirroring and commercial onward supply. |
| Historical geography | OpenStreetMap-derived ODbL via Wambacher and geoBoundaries. Review attribution, share-alike and database-access obligations for intended onward use. |

The published archive contains the 26 reviewed World Bank WDI releases only. UBOS
and geographic mirroring remain outside UGData's approval. Local exports preserve
notices and require review of the intended downstream use.
[Individual evidence](catalog.md) · [Rights and distribution](snapshots.md)

## Exact-source licensing review

The 2026-12-07 review rechecked all 26 World Bank indicator metadata records:
license labels, license URLs, original providers and additional notes were unchanged.
The archive relies on those explicit WDI CC BY 4.0 labels together with the
[World Bank Dataset Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets),
including downstream attribution obligations. Original observations and provider
credits remain intact; the accompanying NOTICE.md identifies processing and terms.

For [internet usage](https://api.worldbank.org/v2/sources/2/series/IT.NET.USER.ZS/metadata?format=json)
and [mobile subscriptions](https://api.worldbank.org/v2/sources/2/series/IT.CEL.SETS.P2/metadata?format=json),
the exact World Bank WDI metadata labels CC BY 4.0 and requires ITU credit. That
credit is included. This is not a claim about every ITU product: independent
[ITU DataHub downloads](https://datahub.itu.int/about/) have different terms.
Use the license for the exact distribution obtained; UGData does not confer rights
to other provider products or replace the original terms with its MIT license.

## Cite software and source

CITATION.cff credits Ntale Kasim using the author's supplied public name and GitHub
profile. The intended repository is kasimntale/UGData. The intended documentation
location is configured for its GitHub Pages subpath. The confirmed conduct contact
is [kasimntale2@gmail.com](mailto:kasimntale2@gmail.com). Private Vulnerability Reporting
is enabled. UGData 0.1.0 is published on production PyPI after account-owner
verification and protected OIDC approval. Package publication does not extend
dataset rights. No DOI, ORCID or affiliation has been assigned.

```python
import ugdata as ug

r = ug.info("technology.internet_usage")
print(r.title, r.version, r.retrieval.sha256)
print(r.snapshot.attribution, r.snapshot.retrieved_at.isoformat())
print(r.source_url, r.snapshot.terms_url)
```

A research citation should name original providers, indicator, reference years, reviewed version, checksum and retrieval timestamp. Describe transformations and filters. Cite UGData separately as software.
