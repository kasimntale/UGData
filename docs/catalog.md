# Dataset catalog and validation results

## Spatial releases reviewed 5 December 2026

| ID | Source geography | Features | Raw bytes | Pinned version |
| --- | --- | ---: | ---: | --- |
| geography.national | gbOpen Uganda ADM0, 2017 | 1 | 1,612,421 | 2026-12-05.94553b65 |
| geography.regions | gbOpen Uganda ADM1, 2017 | 4 | 1,765,473 | 2026-12-05.fb52293d |

Original GeoJSON, polygon coordinates in OGC:CRS84, OpenStreetMap via Wambacher and geoBoundaries. Each release carries ODbL terms. The two layers share a historical coverage limitation. The following 27 statistical datasets retain their pinned releases and observations. [Spatial manifests](../src/ugdata/spatial-reviewed.json) · [Coverage and sources](boundary-sources.md) · [Spatial audits](spatial-quality.json)

The Phase 3 audit covers the same 27 pinned releases. Use `ug.info(id)` for original providers, measurement basis, year coverage, row counts, terms and attribution. Use `ug.validate(id, offline=True)` to check a locally available release. [Quality checks and release results](quality.md) · [Filtering, comparison and aggregation](analysis.md)

Reviewed locally on December 3, 2026. All 14,352 rows were checked against the respective source artifacts. There are 13,934 populated observations and 418 retained nulls. Exact snapshot versions, byte sizes, source metadata, checksums and per-series quality totals are in the [reviewed manifests](../src/ugdata/reviewed.json).

## World Development Indicators

Publisher for all rows below: The World Bank. Geography: Uganda, national. Each artifact contains 66 annual rows, 1960 through 2025. Coverage below gives first and last nonmissing year; intermediate years may be missing. Each metadata link identifies the specific series, its original providers, definition, unit and CC BY 4.0 license field. World Bank terms also apply. The observed response label and the metadata title are preserved separately, including for GDP growth and inflation. [World Bank dataset terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets)

| Dataset ID | Measure | Nonmissing years | Populated | Null | Bytes | License evidence |
|---|---|---|---:|---:|---:|---|
| `agriculture.cereal_yield` | Cereal yield (kg per hectare) | 1961-2024 | 64 | 2 | 13,793 | [CC BY 4.0 / AG.YLD.CREL.KG](https://api.worldbank.org/v2/sources/2/series/AG.YLD.CREL.KG/metadata?format=json) |
| `agriculture.land` | Agricultural land (% of land area) | 1961-2024 | 64 | 2 | 14,778 | [CC BY 4.0 / AG.LND.AGRI.ZS](https://api.worldbank.org/v2/sources/2/series/AG.LND.AGRI.ZS/metadata?format=json) |
| `economy.agriculture_share` | Agriculture, forestry, and fishing, value added (% of GDP) | 1960-2025 | 66 | 0 | 16,387 | [CC BY 4.0 / NV.AGR.TOTL.ZS](https://api.worldbank.org/v2/sources/2/series/NV.AGR.TOTL.ZS/metadata?format=json) |
| `economy.gdp` | GDP (current US$) | 1960-2025 | 66 | 0 | 13,654 | [CC BY 4.0 / NY.GDP.MKTP.CD](https://api.worldbank.org/v2/sources/2/series/NY.GDP.MKTP.CD/metadata?format=json) |
| `economy.gdp_growth` | GDP (annual % growth) | 1983-2025 | 43 | 23 | 13,875 | [CC BY 4.0 / NY.GDP.MKTP.KD.ZG](https://api.worldbank.org/v2/sources/2/series/NY.GDP.MKTP.KD.ZG/metadata?format=json) |
| `economy.gdp_per_capita` | GDP per capita (current US$) | 1960-2025 | 66 | 0 | 14,405 | [CC BY 4.0 / NY.GDP.PCAP.CD](https://api.worldbank.org/v2/sources/2/series/NY.GDP.PCAP.CD/metadata?format=json) |
| `economy.inflation` | Inflation, consumer prices (annual % growth) | 1994-2025 | 32 | 34 | 14,602 | [CC BY 4.0 / FP.CPI.TOTL.ZG](https://api.worldbank.org/v2/sources/2/series/FP.CPI.TOTL.ZG/metadata?format=json) |
| `economy.unemployment` | Unemployment, total (% of total labor force) (modeled ILO estimate) | 1991-2025 | 35 | 31 | 16,220 | [CC BY 4.0 / SL.UEM.TOTL.ZS](https://api.worldbank.org/v2/sources/2/series/SL.UEM.TOTL.ZS/metadata?format=json) |
| `education.expenditure` | Government expenditure on education, total (% of GDP) | 1971-2022 | 25 | 41 | 15,765 | [CC BY 4.0 / SE.XPD.TOTL.GD.ZS](https://api.worldbank.org/v2/sources/2/series/SE.XPD.TOTL.GD.ZS/metadata?format=json) |
| `education.literacy` | Literacy rate, adult total (% of people ages 15 and above) | 1991-2024 | 10 | 56 | 15,721 | [CC BY 4.0 / SE.ADT.LITR.ZS](https://api.worldbank.org/v2/sources/2/series/SE.ADT.LITR.ZS/metadata?format=json) |
| `education.primary_enrolment` | School enrollment, primary (% gross) | 1970-2017 | 47 | 19 | 14,508 | [CC BY 4.0 / SE.PRM.ENRR](https://api.worldbank.org/v2/sources/2/series/SE.PRM.ENRR/metadata?format=json) |
| `education.secondary_enrolment` | School enrollment, secondary (% gross) | 1970-2007 | 26 | 40 | 14,393 | [CC BY 4.0 / SE.SEC.ENRR](https://api.worldbank.org/v2/sources/2/series/SE.SEC.ENRR/metadata?format=json) |
| `health.expenditure` | Current health expenditure (% of GDP) | 2000-2023 | 24 | 42 | 14,553 | [CC BY 4.0 / SH.XPD.CHEX.GD.ZS](https://api.worldbank.org/v2/sources/2/series/SH.XPD.CHEX.GD.ZS/metadata?format=json) |
| `health.infant_mortality` | Mortality rate, infant (per 1,000 live births) | 1960-2024 | 65 | 1 | 14,838 | [CC BY 4.0 / SP.DYN.IMRT.IN](https://api.worldbank.org/v2/sources/2/series/SP.DYN.IMRT.IN/metadata?format=json) |
| `health.life_expectancy` | Life expectancy at birth, total (years) | 1960-2024 | 65 | 1 | 14,473 | [CC BY 4.0 / SP.DYN.LE00.IN](https://api.worldbank.org/v2/sources/2/series/SP.DYN.LE00.IN/metadata?format=json) |
| `health.under_five_mortality` | Mortality rate, under-5 (per 1,000 live births) | 1960-2024 | 65 | 1 | 14,708 | [CC BY 4.0 / SH.DYN.MORT](https://api.worldbank.org/v2/sources/2/series/SH.DYN.MORT/metadata?format=json) |
| `infrastructure.drinking_water` | People using at least basic drinking water services (% of population) | 2000-2024 | 25 | 41 | 16,625 | [CC BY 4.0 / SH.H2O.BASW.ZS](https://api.worldbank.org/v2/sources/2/series/SH.H2O.BASW.ZS/metadata?format=json) |
| `infrastructure.electricity_access` | Access to electricity (% of population) | 1991-2024 | 32 | 34 | 14,398 | [CC BY 4.0 / EG.ELC.ACCS.ZS](https://api.worldbank.org/v2/sources/2/series/EG.ELC.ACCS.ZS/metadata?format=json) |
| `population.female` | Population, female (% of total population) | 1960-2025 | 66 | 0 | 15,529 | [CC BY 4.0 / SP.POP.TOTL.FE.ZS](https://api.worldbank.org/v2/sources/2/series/SP.POP.TOTL.FE.ZS/metadata?format=json) |
| `population.fertility` | Fertility rate, total (births per woman) | 1960-2024 | 65 | 1 | 14,475 | [CC BY 4.0 / SP.DYN.TFRT.IN](https://api.worldbank.org/v2/sources/2/series/SP.DYN.TFRT.IN/metadata?format=json) |
| `population.growth` | Population growth (annual %) | 1961-2025 | 65 | 1 | 14,197 | [CC BY 4.0 / SP.POP.GROW](https://api.worldbank.org/v2/sources/2/series/SP.POP.GROW/metadata?format=json) |
| `population.national` | Total population (persons) | 1960-2025 | 66 | 0 | 12,953 | [CC BY 4.0 / SP.POP.TOTL](https://api.worldbank.org/v2/sources/2/series/SP.POP.TOTL/metadata?format=json) |
| `population.rural` | Rural population (% of total population) | 1960-2025 | 66 | 0 | 15,203 | [CC BY 4.0 / SP.RUR.TOTL.ZS](https://api.worldbank.org/v2/sources/2/series/SP.RUR.TOTL.ZS/metadata?format=json) |
| `population.urban` | Urban population (% of total population) | 1960-2025 | 66 | 0 | 15,399 | [CC BY 4.0 / SP.URB.TOTL.IN.ZS](https://api.worldbank.org/v2/sources/2/series/SP.URB.TOTL.IN.ZS/metadata?format=json) |
| `technology.internet_usage` | Individuals using the Internet (% of population) | 1990-2024 | 31 | 35 | 15,134 | [CC BY 4.0 / IT.NET.USER.ZS](https://api.worldbank.org/v2/sources/2/series/IT.NET.USER.ZS/metadata?format=json) |
| `technology.mobile_subscriptions` | Mobile cellular subscriptions (per 100 people) | 1960-2024 | 53 | 13 | 15,074 | [CC BY 4.0 / IT.CEL.SETS.P2](https://api.worldbank.org/v2/sources/2/series/IT.CEL.SETS.P2/metadata?format=json) |

The four fields are ISO alpha-3 country code, publisher country name, observation year and the measured value in the indicated units. Total population uses nullable integer persons; other WDI measures use nullable floating-point values. Gross enrolment is a ratio and can exceed 100%. GDP per capita is current US dollars per person. Differences in periods of availability can materially affect comparisons. The table preserves all source nulls and omits interpolation.

## Uganda Bureau of Statistics

| Dataset ID | Coverage | Populated | Null | Bytes | Evidence |
|---|---|---:|---:|---:|---|
| `population.projections` | Annual midyear, 2025-2050 | 12,636 | 0 | 2,419,054 | [Official CSV](https://www.ubos.org/?ubos_data=population-districts&format=csv) / [UBOS terms](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/) |

The six columns are the published area type, area name, published parent name, midyear observation year, sex dimension (Male, Female or Total), and projected population in persons. The key uses the first five fields. The national census baseline is 2024. All 4,212 area/year groups reconcile across sex. See the [source and boundary review](ubos.md) before combining projections with census counts.
