# UBOS aggregate source review

## Phase 3 workbook crosswalk and quality report

The private row crosswalk covers all 13,521 data rows of Table1, including its closing national row. Regenerate both the CSV and the JSON quality report with the following command from the checkout. The tool verifies the full workbook checksum before interpreting its styles.

```shell
python -m maintainer.census_workbook .work/NPHC-2024-Subcounty-Profiles-Excel-Tables.xlsx
```

The outputs are `.work/census-geography/table1-crosswalk.csv` and `.work/census-geography/table1-quality.json`. Each internal identifier consists of the digest, sheet and row number. Each parent is the containing group in the worksheet, and the official code field is blank throughout. Labels retain their printed spelling. The census reference night was 9 May 2024. A later workbook, changed style layout or new boundary vintage requires a new mapping. [UBOS census reference](https://www.ubos.org/census-2024/)

| Table1 style group | Rows | Sum of total population |
| --- | ---: | ---: |
| National | 1 | 45,905,417 |
| District or city style, including APAA | 147 | 45,905,417 |
| County style | 312 | 45,895,961 |
| Subcounty style | 2,207 | 45,895,961 |
| Parish style | 10,854 | 45,895,961 |

Every Table1 row reconciles male plus female to total. Every parent reconciles with its direct children except row 13,526, APAA. Its 5,108 male and 4,348 female residents are included once in the national total. The National row follows APAA immediately, with no intervening children. This accounts for the entire difference at each lower level. UBOS describes Apaa as a disputed Amuru–Adjumani area and explicitly excludes it from both district tables in the Acholi profile. The workbook supports a separately reported enumeration area in the ordinary sense of an area counted separately. Its formatting establishes neither a legal district nor an official enumeration-area code. The national report separately describes institutional and other special enumeration contexts. [UBOS fieldwork account, p. 8](https://www.ubos.org/wp-content/uploads/2024/06/National-Population-and-Housing-Census-2024-Dissemination-of-Preliminary-Results.pdf#page=8) · [Amuru population table and footnote](https://www.ubos.org/wp-content/uploads/publications/Acholi-Sub-Region-Census-2024-Profile.pdf#page=107)

UBOS describes four broad regions, Central, Eastern, Northern and Western. The final census analysis uses 17 subregion groupings. The projections CSV instead publishes 16 subregion aggregate labels and lists Kampala Capital City directly under Uganda. Its 1,248 subregion/year/sex totals reconcile to the district and city children sharing each printed parent. Summing these 16 subregions alone excludes Kampala. [UBOS statistical glossary](https://www.ubos.org/glossary/?a=r) · [Final census report, §1.4.1.2](https://www.ubos.org/wp-content/uploads/publications/National-Population-and-Housing-Census-2024-Final-Report-Volume-1-Main.pdf#page=32)

The census profile groups subcounties, divisions and town councils at one reporting tier, and parishes and wards at the next. Table1 uses these shared styles for urban and rural rows. For example, ABIM TOWN COUNCIL is a subcounty-style row and AGWATA WARD beneath it is parish-style. A municipal division needs a version-matched classification and parent before attaching a legal unit type. The profile counts 312 counties, 2,191 subcounty-level units and 10,717 parishes/wards. The workbook has 16 more subcounty-style rows and 137 more parish-style rows. Their population subtotals reconcile, but row counts alone cannot identify the administrative or statistical reason for these differences. [Madi census profile, Table 1.1](https://statistics.ubos.org/nphc/reports/Madi-Sub-Region-Census-2024-Report.pdf#page=10)

The same profile records 112 districts and one city in 2014, and 135 districts and 11 cities in 2024. No stable identity, split fraction or historical boundary correspondence follows from a matching name. Outstanding evidence includes an official release-matched code list, the treatment of the additional styled rows, effective dates for boundaries, any lower-level allocation for APAA, and permission for the intended form of onward supply. Census statistics remain deferred.

## Boundary alignment

Phase 4 examined the 2017 geoBoundaries regional and national outlines and the 2020 humanitarian COD-AB. Neither provides a release-paired mapping for the 2024 census workbook or the projections. The OCHA/HDX source credits UBOS with WHO support, but its humanitarian identifiers and 2020 unit definitions require a dated correspondence. Published four-region geometry cannot stand in for the 16 projection subregions or place APAA. [Boundary source register](boundary-sources.md)

## Admitted projections

The UBOS homepage advertises a public CSV of population projections by district. The file includes the source report URL and gives each observation an area, type, parent, midyear date, sex dimension, value and unit. The projection dashboard identifies Volume I, July 2025, Table 5 (pages 74–118) and the 2024 census baseline. The CSV itself supplies no dated release stamp. The manifest records its retrieval timestamp and leaves that update date unknown. [Public CSV](https://www.ubos.org/?ubos_data=population-districts&format=csv) · [Projection methodology and source table](https://statistics.ubos.org/nphc/projections)

The verified CSV contains 135 districts, 11 cities and 16 subregions, with 26 midyear periods from 2025 to 2050. Each area/year has a male, female and total projection. All 4,212 component sums reconcile. Sex totals and overlapping geographies must be selected before aggregation. Publication rights are specific to UBOS. Attribution must link to the figures in context and disclose further processing. Commercial onward distribution of full publications requires written permission. UGData facilitates direct download and private local recovery. [Usage guidelines](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/) · [Copyright policy](https://www.ubos.org/about-us/copyright-disclaimer-and-privacy-policy/)

## Deferred census and administrative tables

The National Population and Housing Census has a reference night of May 9, 2024. The official census page gives December 31, 2024 as the upload date for the main final report. The homepage census key-figures CSV contains 40 national rows. District and subcounty values require another artifact. [Census reference period](https://www.ubos.org/census-2024/) · [Official releases](https://www.ubos.org/nphc-2024-census-page/) · [Portal index](https://www.ubos.org/data-portals-2/)

I inspected the public aggregate subcounty workbook (9,356,925 bytes, SHA-256 `609d74158d2aeace11c2ca64df6ae882fd7482886f2184494628cf1e32f6b202`) and retrieved the projection report (31,637,638 bytes, SHA-256 `22ff6977994c135abbd6183cd5e308c4055751c168e90d1ef0c01682fa9c7a01`). Workbook Table1 places district, county, subcounty and parish names in one styled column with male, female and total counts. Names can repeat across levels. The 147 district-styled rows include APAA. Their sum matches the national total; lower-level formatted rows sum to 9,456 fewer people. A style code supplies no official administrative identifier or boundary definition. The workbook contents page also distinguishes total population (Table1) from household population (Table2). [Official workbook and report listings](https://statistics.ubos.org/nphc/report?cat=resources)

Defer the district/city count table, standalone administrative identifiers and subcounty counts until a version-matched official crosswalk or table specification establishes the geographic levels, special-area treatment and boundaries. The national report describes special areas alongside districts and cities. The reviewed files do not establish a workbook-specific publication date. Keep original source spellings and unresolved areas intact. No census microdata was accessed. [National final report](https://www.ubos.org/wp-content/uploads/publications/National-Population-and-Housing-Census-2024-Final-Report-Volume-1-Main.pdf)
