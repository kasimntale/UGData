# Dataset catalog

Generated from the installed reviewed production metadata. Regenerate with `python -m maintainer.documentation`. Verify with `--check`.

29 datasets comprise 27 statistical tables and two spatial layers. Statistical sources contain 14,352 rows, 13,934 populated values and 418 preserved nulls. The spatial layers contain five features.

| Dataset | Publisher | Category | Unit or features |
| --- | --- | --- | --- |
| [agriculture.cereal_yield](#agriculturecereal_yield) | The World Bank | agriculture | kg per hectare |
| [agriculture.land](#agricultureland) | The World Bank | agriculture | % (share) of land area |
| [economy.agriculture_share](#economyagriculture_share) | The World Bank | economy | % |
| [economy.gdp](#economygdp) | The World Bank | economy | current US$ |
| [economy.gdp_growth](#economygdp_growth) | The World Bank | economy | % |
| [economy.gdp_per_capita](#economygdp_per_capita) | The World Bank | economy | current US$ |
| [economy.inflation](#economyinflation) | The World Bank | economy | % |
| [economy.unemployment](#economyunemployment) | The World Bank | economy | % of total labor force |
| [education.expenditure](#educationexpenditure) | The World Bank | education | % of GDP |
| [education.literacy](#educationliteracy) | The World Bank | education | % of people ages 15 and above |
| [education.primary_enrolment](#educationprimary_enrolment) | The World Bank | education | % of population in the 5-year age group immediately following preprimary education |
| [education.secondary_enrolment](#educationsecondary_enrolment) | The World Bank | education | % of population in the 5-year age group immediately following primary education |
| [geography.national](#geographynational) | geoBoundaries | geography | 1 features |
| [geography.regions](#geographyregions) | geoBoundaries | geography | 4 features |
| [health.expenditure](#healthexpenditure) | The World Bank | health | Percentage |
| [health.infant_mortality](#healthinfant_mortality) | The World Bank | health | Per 1000 live births |
| [health.life_expectancy](#healthlife_expectancy) | The World Bank | health | Years |
| [health.under_five_mortality](#healthunder_five_mortality) | The World Bank | health | Per 1000 live births |
| [infrastructure.drinking_water](#infrastructuredrinking_water) | The World Bank | infrastructure | % of population |
| [infrastructure.electricity_access](#infrastructureelectricity_access) | The World Bank | infrastructure | % (share) of population |
| [population.female](#populationfemale) | The World Bank | population | Percentage |
| [population.fertility](#populationfertility) | The World Bank | population | Births per woman |
| [population.growth](#populationgrowth) | The World Bank | population | Percentage |
| [population.national](#populationnational) | The World Bank | population | persons |
| [population.projections](#populationprojections) | Uganda Bureau of Statistics | population | persons |
| [population.rural](#populationrural) | The World Bank | population | Percentage |
| [population.urban](#populationurban) | The World Bank | population | Percentage |
| [technology.internet_usage](#technologyinternet_usage) | The World Bank | technology | % of population |
| [technology.mobile_subscriptions](#technologymobile_subscriptions) | The World Bank | technology | number of subscriptions*100/population |

## agriculture.cereal_yield

**Cereal yield (kg per hectare)**

Cereal yield, measured as kilograms per hectare of harvested land, includes wheat, rice, maize, barley, oats, rye, millet, sorghum, buckwheat, and mixed grains. Production data on cereals relate to crops harvested for dry grain only. Cereal crops harvested for hay or harvested green for food, feed, or silage and those used for grazing are excluded. The FAO allocates production data to the calendar year in which the bulk of the harvest took place. Most of a crop harvested near the end of a year will be used in the following year.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | FAO electronic files and web site, Food and Agriculture Organization of the United Nations (FAO), uri: https://www.fao.org/faostat/en/#data/QCL, publisher: Food and Agriculture Organization of the United Nations (FAO) |
| Category | agriculture |
| Measurement unit | kg per hectare |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1961, 2024) |
| Source rows | 66 |
| Populated observations | 64 |
| Missing observations | 2 |
| Version | 2026-12-03.cb13a546 |
| SHA-256 | cb13a546511e22d20af46fcdb3eb0741f90fb9bf6fbd41562c679b3588a256e0 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:51:42.221331+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Cereal yield (kg per hectare): FAO electronic files and web site, Food and Agriculture Organization of the United Nations (FAO), uri: https://www.fao.org/faostat/en/#data/QCL, publisher: Food and Agriculture Organization of the United Nations (FAO) |
| Methodology | Methodology: A cereal is a grass cultivated for the edible components of their grain, composed of the endosperm, germ, and bran. Cereal yield is measured as kilograms per hectare of harvested land. Cereal grains are grown in greater quantities and provide more food energy worldwide than any other type of crop; cereal crops therefore can also be called staple crops Cereals production includes wheat, rice, maize, barley, oats, rye, millet, sorghum, buckwheat, and mixed grains. Production data on cereals relate to crops harvested for dry grain only. Cereal crops harvested for hay or harvested green for food, feed, or silage and those used for grazing are excluded. |
| Limitations | Cereals production data relate to crops harvested for dry grain only. Cereal crops harvested for hay or harvested green for food, feed, or silage and those used for grazing are excluded. The FAO allocates production data to the calendar year in which the bulk of the harvest took place. Most of a crop harvested near the end of a year will be used in the following year.                The data are collected by the Food and Agriculture Organization of the United Nations (FAO) through annual questionnaires. The FAO tries to impose standard definitions and reporting methods, but complete consistency across countries and over time is not possible. Thus, data on agricultural land in different climates may not be comparable. For example, permanent pastures are quite different in nature and intensity in African countries and dry Middle Eastern countries.                Data on cereal yield may be affected by a variety of reporting and timing differences. Millet and sorghum, which are grown as feed for livestock and poultry in Europe and North America, are used as food in Africa, Asia, and countries of the former Soviet Union. So some cereal crops are excluded from the data for some countries and included elsewhere, depending on their use.                The data collected from official national sources through the questionnaire are supplemented with information from official secondary data sources. The secondary sources cover official country data from websites of national ministries, national publications and related country data reported by various international organizations. The world and regional aggregate series do not include data from countries that no longer exist. |

[Source](https://data.worldbank.org/indicator/AG.YLD.CREL.KG) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/AG.YLD.CREL.KG/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## agriculture.land

**Agricultural land (% of land area)**

Agricultural land refers to the share of land area that is arable, under permanent crops, and under permanent pastures. Arable land includes land defined by the FAO as land under temporary crops (double-cropped areas are counted once), temporary meadows for mowing or for pasture, land under market or kitchen gardens, and land temporarily fallow. Land abandoned as a result of shifting cultivation is excluded. Land under permanent crops is land cultivated with crops that occupy the land for long periods and need not be replanted after each harvest, such as cocoa, coffee, and rubber. This category includes land under flowering shrubs, fruit trees, nut trees, and vines, but excludes land under trees grown for wood or timber. Permanent pasture is land used for five or more years for forage, including natural and cultivated crops.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | FAO electronic files and web site, Food and Agriculture Organization of the United Nations (FAO), publisher: Food and Agriculture Organization of the United Nations (FAO) |
| Category | agriculture |
| Measurement unit | % (share) of land area |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1961, 2024) |
| Source rows | 66 |
| Populated observations | 64 |
| Missing observations | 2 |
| Version | 2026-12-03.3297541d |
| SHA-256 | 3297541dffcda7322e6a1067472d06ed3318a034edffae961ac978ea90e6210c |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:51:29.876860+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Agricultural land (% of land area): FAO electronic files and web site, Food and Agriculture Organization of the United Nations (FAO), publisher: Food and Agriculture Organization of the United Nations (FAO) |
| Methodology | Methodology: Agriculture is still a major sector in many economies, and agricultural activities provide developing countries with food and revenue. But agricultural activities also can degrade natural resources. Poor farming practices can cause soil erosion and loss of soil fertility. Efforts to increase productivity by using chemical fertilizers, pesticides, and intensive irrigation have environmental costs and health impacts. Excessive use of chemical fertilizers can alter the chemistry of soil. Pesticide poisoning is common in developing countries. And salinization of irrigated land diminishes soil fertility. Thus, inappropriate use of inputs for agricultural production has far-reaching effects. Agricultural land is also sometimes classified as irrigated and non-irrigated land. In arid and semi-arid countries agriculture is often confined to irrigated land, with very little farming possible in non-irrigated areas. Land abandoned as a result of shifting cultivation is excluded from Arable land. Data on agricultural land are valuable for conducting studies on a various perspectives concerning agricultural production, food security and for deriving cropping intensity among others uses. Agricultural land indicator, along with land-use indicators, can also elucidate the environmental sustainability of countries' agricultural practices. Total land area does not include inland water bodies such as major rivers and lakes. Variations from year to year may be due to updated or revised data rather than to change in area. |
| Limitations | The data are collected by the Food and Agriculture Organization of the United Nations (FAO) from official national sources through annual questionnaires and are supplemented with information from official secondary data sources. The secondary sources cover official country data from websites of national ministries, national publications and related country data reported by various international organizations.. The FAO tries to impose standard definitions and reporting methods, but complete consistency across countries and over time is not possible. Thus, data on agricultural land in different climates may not be comparable. For example, permanent pastures are quite different in nature and intensity in African countries and dry Middle Eastern countries. Data on agricultural employment, in particular, should be used with caution. In many countries much agricultural employment is informal and unrecorded, including substantial work performed by women and children. To address some of these concerns, this indicator is heavily footnoted in the database in sources, definition, and coverage. Areas of former states are included in the successor states. |

[Source](https://data.worldbank.org/indicator/AG.LND.AGRI.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/AG.LND.AGRI.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## economy.agriculture_share

**Agriculture, forestry, and fishing, value added (% of GDP)**

Agriculture, forestry, and fishing corresponds to ISIC (Rev. 4) divisions 01-03 and includes the exploitation of vegetal and animal natural resources, comprising the activities of growing of crops, raising and breeding of animals, harvesting of timber and other plants, animals or animal products from a farm or their natural habitats.Value added is the contribution to the economy by a producer or an industry or an institutional sector, which is estimated by the total value of output produced and deducting the total value of intermediate consumption of goods and services used to produce that output. This indicator is expressed as a percentage of Gross Domestic Product (GDP) which is the total income earned through the production of goods and services in an economic territory during an accounting period. Note: For VAB countries, gross value added at factor cost is used as the denominator.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Country official statistics, National Statistical Organizations and/or Central Banks, National Accounts data files, Organisation for Economic Co-operation and Development (OECD), Staff estimates, World Bank (WB) |
| Category | economy |
| Measurement unit | % |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.eedf4311 |
| SHA-256 | eedf43113f6ceb43176a7f0dd1415ba5830fc1fa1a15650e66efa75f3ad4d591 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:51.706645+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Agriculture, forestry, and fishing, value added (% of GDP): Country official statistics, National Statistical Organizations and/or Central Banks; National Accounts data files, Organisation for Economic Co-operation and Development (OECD); Staff estimates, World Bank (WB) |
| Methodology | Methodology: National accounts are compiled in accordance with international standards: System of National Accounts, 2008 or 1993 versions. Specific information on how countries compile their national accounts can be found on the IMF website: https://dsbb.imf.org/ Statistical concept(s): The conceptual elements of the SNA (System of National Accounts) measure what takes place in the economy, between which agents, and for what purpose. At the heart of the SNA is the production of goods and services. These may be used for consumption in the period to which the accounts relate or may be accumulated for use in a later period. In simple terms, the amount of value added generated by production represents GDP. The income corresponding to GDP is distributed to the various agents or groups of agents as income and it is the process of distributing and redistributing income that allows one agent to consume the goods and services produced by another agent or to acquire goods and services for later consumption. The way in which the SNA captures this pattern of economic flows is to identify the activities concerned by recognizing the institutional units in the economy and by specifying the structure of accounts capturing the transactions relevant to one stage or another of the process by which goods and services are produced and ultimately consumed. |
| Limitations | Among the difficulties faced by compilers of national accounts is the extent of unreported economic activity in the informal or secondary economy. In developing countries a large share of agricultural output is either not exchanged (because it is consumed within the household) or not exchanged for money. Agricultural production often must be estimated indirectly, using a combination of methods involving estimates of inputs, yields, and area under cultivation. This approach sometimes leads to crude approximations that can differ from the true values over time and across crops for reasons other than climate conditions or farming techniques. Similarly, agricultural inputs that cannot easily be allocated to specific outputs are frequently "netted out" using equally crude and ad hoc approximations. Note: Data for OECD countries are based on ISIC, revision 4. |

[Source](https://data.worldbank.org/indicator/NV.AGR.TOTL.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/NV.AGR.TOTL.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## economy.gdp

**GDP (current US$)**

Gross domestic product is the total income earned through the production of goods and services in an economic territory during an accounting period. It can be measured in three different ways: using either the expenditure approach, the income approach, or the production approach. This indicator is expressed in current prices, meaning no adjustment has been made to account for price changes over time. This indicator is expressed in United States dollars.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Country official statistics, National Statistical Organizations and/or Central Banks, National Accounts data files, Organisation for Economic Co-operation and Development (OECD), Staff estimates, World Bank (WB) |
| Category | economy |
| Measurement unit | current US$ |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.5b41f5ff |
| SHA-256 | 5b41f5ffb3b8de2a147c18f1038158a6652c91dea345f323b5f0afd8570e4c41 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:38.271288+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: GDP (current US$): Country official statistics, National Statistical Organizations and/or Central Banks; National Accounts data files, Organisation for Economic Co-operation and Development (OECD); Staff estimates, World Bank (WB) |
| Methodology | Methodology: National accounts are compiled in accordance with international standards: System of National Accounts, 2008 or 1993 versions. Specific information on how countries compile their national accounts can be found on the IMF website: https://dsbb.imf.org/ Statistical concept(s): The conceptual elements of the SNA (System of National Accounts) measure what takes place in the economy, between which agents, and for what purpose. At the heart of the SNA is the production of goods and services. These may be used for consumption in the period to which the accounts relate or may be accumulated for use in a later period. In simple terms, the amount of value added generated by production represents GDP. The income corresponding to GDP is distributed to the various agents or groups of agents as income and it is the process of distributing and redistributing income that allows one agent to consume the goods and services produced by another agent or to acquire goods and services for later consumption. The way in which the SNA captures this pattern of economic flows is to identify the activities concerned by recognizing the institutional units in the economy and by specifying the structure of accounts capturing the transactions relevant to one stage or another of the process by which goods and services are produced and ultimately consumed. |
| Limitations | Gross domestic product (GDP), though widely tracked, may not always be the most relevant summary of aggregated economic performance for all economies, especially when production occurs at the expense of consuming capital stock.          While GDP estimates based on the production approach are generally more reliable than estimates compiled from the income or expenditure side, different countries use different definitions, methods, and reporting standards. World Bank staff review the quality of national accounts data and sometimes make adjustments to improve consistency with international guidelines. Nevertheless, significant discrepancies remain between international standards and actual practice. Many statistical offices, especially those in developing countries, face severe limitations in the resources, time, training, and budgets required to produce reliable and comprehensive series of national accounts statistics.          Among the difficulties faced by compilers of national accounts is the extent of unreported economic activity in the informal or secondary economy. In developing countries a large share of agricultural output is either not exchanged (because it is consumed within the household) or not exchanged for money. |

[Source](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/NY.GDP.MKTP.CD/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## economy.gdp_growth

**GDP (annual % growth)**

Gross domestic product is the total income earned through the production of goods and services in an economic territory during an accounting period. It can be measured in three different ways: using either the expenditure approach, the income approach, or the production approach. This indicator denotes the percentage change over each previous year of the constant price (base year 2015) series in United States dollars.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Country official statistics, National Statistical Organizations and/or Central Banks, National Accounts data files, Organisation for Economic Co-operation and Development (OECD), Staff estimates, World Bank (WB) |
| Category | economy |
| Measurement unit | % |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1983, 2025) |
| Source rows | 66 |
| Populated observations | 43 |
| Missing observations | 23 |
| Version | 2026-12-03.0de3adef |
| SHA-256 | 0de3adef1f7fa00a67a56ab9bc5f7ce874d6c073163ddd8449a71e2852fe8785 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:43.006469+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: GDP (annual % growth): Country official statistics, National Statistical Organizations and/or Central Banks; National Accounts data files, Organisation for Economic Co-operation and Development (OECD); Staff estimates, World Bank (WB) |
| Methodology | Methodology: National accounts are compiled in accordance with international standards: System of National Accounts, 2008 or 1993 versions. Specific information on how countries compile their national accounts can be found on the IMF website: https://dsbb.imf.org/ Statistical concept(s): The conceptual elements of the SNA (System of National Accounts) measure what takes place in the economy, between which agents, and for what purpose. At the heart of the SNA is the production of goods and services. These may be used for consumption in the period to which the accounts relate or may be accumulated for use in a later period. In simple terms, the amount of value added generated by production represents GDP. The income corresponding to GDP is distributed to the various agents or groups of agents as income and it is the process of distributing and redistributing income that allows one agent to consume the goods and services produced by another agent or to acquire goods and services for later consumption. The way in which the SNA captures this pattern of economic flows is to identify the activities concerned by recognizing the institutional units in the economy and by specifying the structure of accounts capturing the transactions relevant to one stage or another of the process by which goods and services are produced and ultimately consumed. |
| Limitations | Each industry's contribution to growth in the economy's output is measured by growth in the industry's value added. In principle, value added in constant prices can be estimated by measuring the quantity of goods and services produced in a period, valuing them at an agreed set of base year prices, and subtracting the cost of intermediate inputs, also in constant prices. This double-deflation method requires detailed information on the structure of prices of inputs and outputs.          In many industries, however, value added is extrapolated from the base year using single volume indexes of outputs or, less commonly, inputs. Particularly in the services industries, including most of government, value added in constant prices is often imputed from labor inputs, such as real wages or number of employees. In the absence of well defined measures of output, measuring the growth of services remains difficult.          Moreover, technical progress can lead to improvements in production processes and in the quality of goods and services that, if not properly accounted for, can distort measures of value added and thus of growth. When inputs are used to estimate output, as for nonmarket services, unmeasured technical progress leads to underestimates of the volume of output. Similarly, unmeasured improvements in quality lead to underestimates of the value of output and value added. The result can be underestimates of growth and productivity improvement and overestimates of inflation.          Informal economic activities pose a particular measurement problem, especially in developing countries, where much economic activity is unrecorded. A complete picture of the economy requires estimating household outputs produced for home use, sales in informal markets, barter exchanges, and illicit or deliberately unreported activities. The consistency and completeness of such estimates depend on the skill and methods of the compiling statisticians.          Rebasing of national accounts can alter the measured growth rate of an economy and lead to breaks in series that affect the consistency of data over time. When countries rebase their national accounts, they update the weights assigned to various components to better reflect current patterns of production or uses of output. The new base year should represent normal operation of the economy - it should be a year without major shocks or distortions. Some developing countries have not rebased their national accounts for many years. Using an old base year can be misleading because implicit price and volume weights become progressively less relevant and useful.          To obtain comparable series of constant price data for computing aggregates, the World Bank rescales GDP and value added by industrial origin to a common reference year. Because rescaling changes the implicit weights used in forming regional and income group aggregates, aggregate growth rates are not comparable with those from earlier editions with different base years. Rescaling may result in a discrepancy between the rescaled GDP and the sum of the rescaled components. To avoid distortions in the growth rates, the discrepancy is left unallocated. As a result, the weighted average of the growth rates of the components generally does not equal the GDP growth rate. |

[Source](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/NY.GDP.MKTP.KD.ZG/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## economy.gdp_per_capita

**GDP per capita (current US$)**

Gross domestic product is the total income earned through the production of goods and services in an economic territory during an accounting period. It can be measured in three different ways: using either the expenditure approach, the income approach, or the production approach. The core indicator has been divided by the general population to achieve a per capita estimate.This indicator is expressed in current prices, meaning no adjustment has been made to account for price changes over time. This indicator is expressed in United States dollars.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Country official statistics, National Statistical Organizations and/or Central Banks, National Accounts data files, Organisation for Economic Co-operation and Development (OECD), Staff estimates, World Bank (WB) |
| Category | economy |
| Measurement unit | current US$ |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.064f71ac |
| SHA-256 | 064f71ac093be03c85137a0e05736b3c7060ea3a2eab6a37b2dd874aff78240f |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:39.257497+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: GDP per capita (current US$): Country official statistics, National Statistical Organizations and/or Central Banks; National Accounts data files, Organisation for Economic Co-operation and Development (OECD); Staff estimates, World Bank (WB) |
| Methodology | Methodology: National accounts are compiled in accordance with international standards: System of National Accounts, 2008 or 1993 versions. Specific information on how countries compile their national accounts can be found on the IMF website: https://dsbb.imf.org/ Per capita estimates are divided by the total population. Statistical concept(s): The conceptual elements of the SNA (System of National Accounts) measure what takes place in the economy, between which agents, and for what purpose. At the heart of the SNA is the production of goods and services. These may be used for consumption in the period to which the accounts relate or may be accumulated for use in a later period. In simple terms, the amount of value added generated by production represents GDP. The income corresponding to GDP is distributed to the various agents or groups of agents as income and it is the process of distributing and redistributing income that allows one agent to consume the goods and services produced by another agent or to acquire goods and services for later consumption. The way in which the SNA captures this pattern of economic flows is to identify the activities concerned by recognizing the institutional units in the economy and by specifying the structure of accounts capturing the transactions relevant to one stage or another of the process by which goods and services are produced and ultimately consumed. |
| Limitations | Historical values may be revised by WDI. |

[Source](https://data.worldbank.org/indicator/NY.GDP.PCAP.CD) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/NY.GDP.PCAP.CD/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## economy.inflation

**Inflation, consumer prices (annual % growth)**

Inflation as measured by the consumer price index reflects the annual percentage change in the cost to the average consumer of acquiring a basket of goods and services that may be fixed or changed at specified intervals, such as yearly.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | International Financial Statistics database, International Monetary Fund (IMF) |
| Category | economy |
| Measurement unit | % |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1994, 2025) |
| Source rows | 66 |
| Populated observations | 32 |
| Missing observations | 34 |
| Version | 2026-12-03.cdc2b666 |
| SHA-256 | cdc2b66652d8e9b57e24ea39b34cd54ecdad3c03f9fa0cbf8d79bea026471172 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:46.589248+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Inflation, consumer prices (annual % growth): International Financial Statistics database, International Monetary Fund (IMF) |
| Methodology | Methodology: Consumer Prices Indices are compiled in accordance with international standards: Consumer Price Index Manual, 2020 or 2004 version. Specific information on how countries compile their CPI statistics can be found on the IMF website: https://dsbb.imf.org/ Statistical concept(s): The conceptual basis of a consumer price index series is to measure the rate at which prices of consumption goods and services are changing from one period to another. |
| Limitations | Historical values may be revised by WDI. |

[Source](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/FP.CPI.TOTL.ZG/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## economy.unemployment

**Unemployment, total (% of total labor force) (modeled ILO estimate)**

Unemployment refers to the share of the labor force that is without work but available for and seeking employment.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | ILO Modelled Estimates database (ILOEST), International Labour Organization (ILO), uri: https://ilostat.ilo.org/data/bulk/, publisher: ILOSTAT, type: external database, date accessed: January 17, 2026 |
| Category | economy |
| Measurement unit | % of total labor force |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1991, 2025) |
| Source rows | 66 |
| Populated observations | 35 |
| Missing observations | 31 |
| Version | 2026-12-03.10278afc |
| SHA-256 | 10278afc4df55b7464694a04030f9a2110d636429496c274b86e695f1d9080e5 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:48.563686+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Unemployment, total (% of total labor force) (modeled ILO estimate): ILO Modelled Estimates database (ILOEST), International Labour Organization (ILO), uri: https://ilostat.ilo.org/data/bulk/, publisher: ILOSTAT, type: external database, date accessed: January 17, 2026 |
| Methodology | Methodology: The unemployment rate is calculated by expressing the number of unemployed persons as a percentage of the total number of persons in the labor force. The labor force (formerly known as the economically active population) is the sum of the number of persons employed and the number of persons unemployed. The series is part of the "ILO modeled estimates database," including nationally reported observations and imputed data for countries with missing data, primarily to capture regional and global trends with consistent country coverage. Country-reported microdata is based mainly on nationally representative labor force surveys, with other sources (e.g., household surveys and population censuses) considering differences in the data source, the scope of coverage, methodology, and other country-specific factors. Country analysis requires caution where limited nationally reported data are available. A series of models are also applied to impute missing observations and make projections. However, imputed observations are not based on national data, are subject to high uncertainty, and should not be used for country comparisons or rankings. For more information: https://ilostat.ilo.org/resources/concepts-and-definitions/ilo-modelled-estimates/ Statistical concept(s): The unemployed comprise all persons of working age who were: a) without work during the reference period, i.e. were not in paid employment or self-employment; b) currently available for work, i.e. were available for paid employment or self-employment during the reference period; and c) seeking work, i.e. had taken specific steps in a specified recent period to seek paid employment or self-employment. Future starters, that is, persons who did not look for work but have a future labor market stake (made arrangements for a future job start) are also counted as unemployed, as are participants in skills training or retraining schemes within employment promotion programs, who on that basis, were “not in employment”, not “currently available” and did not “seek employment” because they had a job offer to start within a short subsequent period generally not greater than three months. The unemployed also include persons “not in employment” who carried out activities to migrate abroad in order to work for pay or profit but who were still waiting for the opportunity to leave. Employment comprises all persons of working age who during a specified brief period, such as one week or one day, were in the following categories: a) paid employment (whether at work or with a job but not at work); or b) self-employment (whether at work or with an enterprise but not at work). The working-age population is the population above the legal working age, but for statistical purposes it comprises all persons above a specified minimum age threshold for which an inquiry on economic activity is made. To promote international comparability, the working-age population is often defined as all persons aged 15 and older, but this may vary from country to country based on national laws and practices (some countries also apply an upper age limit). |
| Limitations | While the unemployment rate may be considered the most informative labour market indicator, reflecting the general performance of the labour market and the economy as a whole, it should not be interpreted as a measure of economic hardship or of well-being. When based on the internationally-recommended standards, the unemployment rate simply reflects the proportion of the labour force that does not have a job but is available and actively looking for work. It says nothing about the economic resources of unemployed workers or their family members. Its use should, therefore, be limited to serving as a measurement of the utilization of labour and an indication of the failure to find work. Other measures, including income-related indicators, would be needed to evaluate economic hardship. An additional criticism of the aggregate unemployment measure is that it masks information on the composition of the jobless population and therefore misses out on the particularities of the education level, ethnic origin, socio-economic background, work experience, etc. of the unemployed. Moreover, the unemployment rate says nothing about the type of unemployment – whether it is cyclical and short-term or structural and long-term – which is a critical issue for policy makers in the development of their policy responses, especially given that structural unemployment cannot be addressed by boosting market demand only. National estimates are also available in the WDI database. Caution should be used when comparing ILO estimates with national estimates. |

[Source](https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SL.UEM.TOTL.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## education.expenditure

**Government expenditure on education, total (% of GDP)**

General government expenditure on education (current, capital, and transfers) is expressed as a percentage of GDP. It includes expenditure funded by transfers from international sources to government. General government usually refers to local, regional and central governments.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), date accessed: 2026-03-19, date published: 2026-02 |
| Category | education |
| Measurement unit | % of GDP |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1971, 2022) |
| Source rows | 66 |
| Populated observations | 25 |
| Missing observations | 41 |
| Version | 2026-12-03.490b5978 |
| SHA-256 | 490b59787da03ab81dcd998cfafec16c9d12282d03d8bc95b2530842969637fc |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:49:02.777638+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Government expenditure on education, total (% of GDP): Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), date accessed: 2026-03-19, date published: 2026-02 |
| Methodology | Methodology: Government expenditure on education, total (% of GDP) is calculated by dividing total government expenditure for all levels of education by the GDP, and multiplying by 100. Aggregate data are based on World Bank estimates. Information pertaining to educational expenditures is sourced from national governments, which provide the data in response to the annual survey conducted by the UNESCO Institute for Statistics (UIS) or through the joint UNESCO-OECD-Eurostat (UOE) data collection initiative. The responses to the questionnaire regarding educational spending are typically derived from the annual financial statements issued by either the Ministry of Finance or the Ministry of Education, or from the national accounts maintained by the National Statistical Office. Additionally, data concerning GDP and overall government expenditure are accessible via the IMF’s World Economic Outlook database, which is updated annually. Statistical concept(s): Generally, elevated levels of the indicator suggest that a government places a high priority on educational policy. Values ranging from 4% to 6% are indicative of a country achieving the benchmark set forth by the Education 2030 Framework for Action (https://unesdoc.unesco.org/ark:/48223/pf0000245656). Educational expenditure encompasses spending on fundamental educational goods and services, including teaching personnel, school infrastructure, textbooks, and instructional materials, as well as on ancillary educational goods and services such as support services, general administration, and other related activities. Funding for education may originate from public sources, encompassing all government ministries and agencies that finance or support educational programs within the country, as well as from international and private sources, such as household contributions. |
| Limitations | Data may refer to spending by the ministry of education only (excluding spending on educational activities by other ministries). |

[Source](https://data.worldbank.org/indicator/SE.XPD.TOTL.GD.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SE.XPD.TOTL.GD.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## education.literacy

**Literacy rate, adult total (% of people ages 15 and above)**

Adult literacy rate is the percentage of people ages 15 and above who can both read and write with understanding a short simple statement about their everyday life.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Excel (bulk file), date accessed: 2026-03-19, date published: 2026-02 |
| Category | education |
| Measurement unit | % of people ages 15 and above |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1991, 2024) |
| Source rows | 66 |
| Populated observations | 10 |
| Missing observations | 56 |
| Version | 2026-12-03.b1d86d43 |
| SHA-256 | b1d86d4319ff7f3e82a0793c28ca1fc8b41421ca512c927882c72a954f7ed185 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:52.849065+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Literacy rate, adult total (% of people ages 15 and above): Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Excel (bulk file), date accessed: 2026-03-19, date published: 2026-02 |
| Methodology | Methodology: The indicator is calculated by the number of literate adults divided by the total number of adults, excluding adults with unknown literacy status. Data on literacy are compiled by the UNESCO Institute for Statistics based on national censuses and household surveys and, for countries without recent literacy data, using the Global Age-Specific Literacy Projection Model (GALP). For detailed information, see www.uis.unesco.org. Statistical concept(s): Literacy statistics for most countries cover the population ages 15 and older, but some include younger ages or are confined to age ranges that tend to inflate literacy rates. The youth literacy rate for ages 15-24 reflects recent progress in education. It measures the accumulated outcomes of primary education over the previous 10 years or so by indicating the proportion of the population who have passed through the primary education system and acquired basic literacy and numeracy skills. Generally, literacy also encompasses numeracy, the ability to make simple arithmetic calculations. |
| Limitations | In practice, literacy is difficult to measure. Estimating literacy rates requires census or survey measurements under controlled conditions. Many countries report the number of literate people from self-reported data. Some use educational attainment data as a proxy but apply different lengths of school attendance or levels of completion. And there is a trend among recent national and international surveys toward using a direct reading test of literacy skills. Because definitions and methods of data collection differ across countries, data should be used cautiously. |

[Source](https://data.worldbank.org/indicator/SE.ADT.LITR.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SE.ADT.LITR.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## education.primary_enrolment

**School enrollment, primary (% gross)**

Gross enrollment ratio is the ratio of total enrollment, regardless of age, to the population of the age group that officially corresponds to the level of education shown. Primary education provides children with basic reading, writing, and mathematics skills along with an elementary understanding of such subjects as history, geography, natural science, social science, art, and music.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Bulk file (csv), date accessed: 2026-03-19, date published: 2026-02 |
| Category | education |
| Measurement unit | % of population in the 5-year age group immediately following preprimary education |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1970, 2017) |
| Source rows | 66 |
| Populated observations | 47 |
| Missing observations | 19 |
| Version | 2026-12-03.9a67035a |
| SHA-256 | 9a67035a3f96e1c4ed961685f847815faa1dda339d9118d3fb0a13fc96500427 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:59.556984+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: School enrollment, primary (% gross): Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Bulk file (csv), date accessed: 2026-03-19, date published: 2026-02 |
| Methodology | Methodology: Gross enrollment ratio for primary school is calculated by dividing the number of students enrolled in primary education regardless of age by the population of the age group which officially corresponds to primary education, and multiplying by 100. Data on education are collected by the UNESCO Institute for Statistics from official responses to its annual education survey. All the data are mapped to the International Standard Classification of Education (ISCED) to ensure the comparability of education programs at the international level. The current version was formally adopted by UNESCO Member States in 2011. Population data are drawn from the United Nations Population Division. Using a single source for population data standardizes definitions, estimations, and interpolation methods, ensuring a consistent methodology across countries and minimizing potential enumeration problems in national censuses. The reference years reflect the school year for which the data are presented. In some countries the school year spans two calendar years (for example, from September 2010 to June 2011); in these cases the reference year refers to the year in which the school year ended (2011 in the example). Statistical concept(s): Gross enrollment ratios indicate the capacity of each level of the education system, but a high ratio may reflect a substantial number of overage children enrolled in each grade because of repetition or late entry rather than a successful education system. |
| Limitations | Enrollment indicators are based on annual school surveys, but do not necessarily reflect actual attendance or dropout rates during the year. Also, the length of education differs across countries and can influence enrollment rates, although the International Standard Classification of Education (ISCED) tries to minimize the difference. For example, a shorter duration for primary education tends to increase the rate; a longer one to decrease it (in part because older children are more at risk of dropping out). Moreover, age at enrollment may be inaccurately estimated or misstated, especially in communities where registration of births is not strictly enforced. |

[Source](https://data.worldbank.org/indicator/SE.PRM.ENRR) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SE.PRM.ENRR/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## education.secondary_enrolment

**School enrollment, secondary (% gross)**

Gross enrollment ratio is the ratio of total enrollment, regardless of age, to the population of the age group that officially corresponds to the level of education shown. Secondary education completes the provision of basic education that began at the primary level, and aims at laying the foundations for lifelong learning and human development, by offering more subject- or skill-oriented instruction using more specialized teachers.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Bulk file (csv), date accessed: 2026-03-19, date published: 2026-02 |
| Category | education |
| Measurement unit | % of population in the 5-year age group immediately following primary education |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1970, 2007) |
| Source rows | 66 |
| Populated observations | 26 |
| Missing observations | 40 |
| Version | 2026-12-03.e0db3cfe |
| SHA-256 | e0db3cfe4aae6881188711b937e38e14f168b03e1842414743a524a18562a8c6 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:49:01.402342+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: School enrollment, secondary (% gross): Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Bulk file (csv), date accessed: 2026-03-19, date published: 2026-02 |
| Methodology | Methodology: Gross enrollment ratio for secondary school is calculated by dividing the number of students enrolled in secondary education regardless of age by the population of the age group which officially corresponds to secondary education, and multiplying by 100. Data on education are collected by the UNESCO Institute for Statistics from official responses to its annual education survey. All the data are mapped to the International Standard Classification of Education (ISCED) to ensure the comparability of education programs at the international level. The current version was formally adopted by UNESCO Member States in 2011. Population data are drawn from the United Nations Population Division. Using a single source for population data standardizes definitions, estimations, and interpolation methods, ensuring a consistent methodology across countries and minimizing potential enumeration problems in national censuses. The reference years reflect the school year for which the data are presented. In some countries the school year spans two calendar years (for example, from September 2010 to June 2011); in these cases the reference year refers to the year in which the school year ended (2011 in the example). Statistical concept(s): Gross enrollment ratios indicate the capacity of each level of the education system, but a high ratio may reflect a substantial number of overage children enrolled in each grade because of repetition or late entry rather than a successful education system. |
| Limitations | Enrollment indicators are based on annual school surveys, but do not necessarily reflect actual attendance or dropout rates during the year. Also, the length of education differs across countries and can influence enrollment rates, although the International Standard Classification of Education (ISCED) tries to minimize the difference. For example, a shorter duration for primary education tends to increase the rate; a longer one to decrease it (in part because older children are more at risk of dropping out). Moreover, age at enrollment may be inaccurately estimated or misstated, especially in communities where registration of births is not strictly enforced. |

[Source](https://data.worldbank.org/indicator/SE.SEC.ENRR) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SE.SEC.ENRR/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## geography.national

**Uganda national boundaries (geoBoundaries 2017)**

Full-resolution gbOpen ADM0 polygons for Uganda, assembled from OpenStreetMap via Wambacher.

| Field | Reviewed value |
| --- | --- |
| Publisher | geoBoundaries |
| Original providers | OpenStreetMap contributors, Wambacher, geoBoundaries |
| Category | geography |
| Measurement unit | Polygon geometry |
| Geographic level | national |
| Geographic reference period | 2017 |
| Source years | Not applicable |
| Populated years | Not applicable |
| Source rows | Not applicable |
| Populated observations | Not applicable |
| Missing observations | Not applicable |
| Version | 2026-12-05.94553b65 |
| SHA-256 | 94553b6593e1235246b75bf4a72c214a1413aac11fd8c986e5f3fc54942fd9f3 |
| License | Open Data Commons Open Database License 1.0 |
| Retrieval date | 2026-12-05T05:48:17.686748+00:00 |
| Publisher update date | Unknown |
| Attribution | © OpenStreetMap contributors (https://www.openstreetmap.org/copyright), Wambacher, geoBoundaries (https://www.geoboundaries.org/); ODbL 1.0. |
| Methodology | See source methodology |
| Limitations | Historical third-party cartography. Coverage may differ from other national outlines, including inland waters. Provider feature IDs are release-specific. No legal boundary or UBOS unit correspondence established. |
| Feature count | 1 |
| Geometry types | MultiPolygon |
| CRS | OGC:CRS84 |
| Geographic representation year | 2017 |
| Boundary source | OpenStreetMap, Wambacher |
| Coverage warning | The 2017 national polygon covers 209,005.97 km². The independently inspected 2020 OCHA COD-AB national polygon covers 241,512.37 km² by the same geodesic method. The sources do not establish the cause of the difference. |
| Geographic identity limitations | Provider identifiers are cartographic feature IDs. No approved production statistical crosswalk exists. |

[Source](https://www.geoboundaries.org/api/current/gbOpen/UGA/ADM0/) · [Terms](https://opendatacommons.org/licenses/odbl/1-0/) · [License evidence](https://opendatacommons.org/licenses/odbl/1-0/)

### Schema

| Column | Logical type |
| --- | --- |
| `shapeName` | `string` |
| `shapeISO` | `string` |
| `shapeID` | `string` |
| `shapeGroup` | `string` |
| `shapeType` | `string` |
| `geometry` | `geometry` |

## geography.regions

**Uganda region boundaries (geoBoundaries 2017)**

Full-resolution gbOpen ADM1 polygons for Uganda, assembled from OpenStreetMap via Wambacher.

| Field | Reviewed value |
| --- | --- |
| Publisher | geoBoundaries |
| Original providers | OpenStreetMap contributors, Wambacher, geoBoundaries |
| Category | geography |
| Measurement unit | Polygon geometry |
| Geographic level | region |
| Geographic reference period | 2017 |
| Source years | Not applicable |
| Populated years | Not applicable |
| Source rows | Not applicable |
| Populated observations | Not applicable |
| Missing observations | Not applicable |
| Version | 2026-12-05.fb52293d |
| SHA-256 | fb52293d9cd0b09d61c142fdc7466510008daf92b5ed525e116e8d6e35fb5145 |
| License | Open Data Commons Open Database License 1.0 |
| Retrieval date | 2026-12-05T05:48:20.122491+00:00 |
| Publisher update date | Unknown |
| Attribution | © OpenStreetMap contributors (https://www.openstreetmap.org/copyright), Wambacher, geoBoundaries (https://www.geoboundaries.org/); ODbL 1.0. |
| Methodology | See source methodology |
| Limitations | Historical third-party cartography. Coverage may differ from other national outlines, including inland waters. Provider feature IDs are release-specific. No legal boundary or UBOS unit correspondence established. |
| Feature count | 4 |
| Geometry types | Polygon, MultiPolygon |
| CRS | OGC:CRS84 |
| Geographic representation year | 2017 |
| Boundary source | OpenStreetMap, Wambacher |
| Coverage warning | The four 2017 regions jointly cover the geoBoundaries national outline. That outline has materially different coverage from the 2020 OCHA COD-AB national polygon. |
| Geographic identity limitations | Provider identifiers are cartographic feature IDs. No approved production statistical crosswalk exists. |

[Source](https://www.geoboundaries.org/api/current/gbOpen/UGA/ADM1/) · [Terms](https://opendatacommons.org/licenses/odbl/1-0/) · [License evidence](https://opendatacommons.org/licenses/odbl/1-0/)

### Schema

| Column | Logical type |
| --- | --- |
| `shapeName` | `string` |
| `shapeISO` | `string` |
| `shapeID` | `string` |
| `shapeGroup` | `string` |
| `shapeType` | `string` |
| `geometry` | `geometry` |

## health.expenditure

**Current health expenditure (% of GDP)**

Level of current health expenditure expressed as a percentage of GDP.  Estimates of current health expenditures include healthcare goods and services consumed during each year. This indicator does not include capital health expenditures such as buildings, machinery, IT and stocks of vaccines for emergency or outbreaks.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | Global Health Expenditure Database, updated December 12th, 2025, World Health Organization (WHO), uri: https://apps.who.int/nha/database |
| Category | health |
| Measurement unit | Percentage |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (2000, 2023) |
| Source rows | 66 |
| Populated observations | 24 |
| Missing observations | 42 |
| Version | 2026-12-03.8e861885 |
| SHA-256 | 8e861885fe40d8a333ae94b99aacb9ae4e9a3fa1978b0851e65daa9385b73910 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:49:26.345849+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Current health expenditure (% of GDP): Global Health Expenditure Database, updated December 12th, 2025, World Health Organization (WHO), uri: https://apps.who.int/nha/database |
| Methodology | Methodology: The Health SHA 2011 tracks all health spending in a given country over a defined period of time regardless of the entity or institution that financed and managed that spending. It generates consistent and comprehensive data on health spending in a country, which in turn can contribute to evidence-based policy-making. Statistical concept(s): The health expenditure estimates have been prepared by the World Health Organization under the framework of the System of Health Accounts 2011 (SHA 2011). |
| Limitations | Historical values may be revised by WDI. |

[Source](https://data.worldbank.org/indicator/SH.XPD.CHEX.GD.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SH.XPD.CHEX.GD.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## health.infant_mortality

**Mortality rate, infant (per 1,000 live births)**

Infant mortality rate is the number of infants dying before reaching one year of age, per 1,000 live births in a given year.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | UN Inter-agency Group for Child Mortality Estimation, UN Children's Fund (UNICEF), uri: www.childmortality.org, World Health Organization (WHO), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, World Bank (WB), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, United Nations (UN), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, publisher: UN Population Division |
| Category | health |
| Measurement unit | Per 1000 live births |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2024) |
| Source rows | 66 |
| Populated observations | 65 |
| Missing observations | 1 |
| Version | 2026-12-03.a3ef1fc0 |
| SHA-256 | a3ef1fc001b9f11fd61dc663be269ed4ec8088875f84bf211b2e459696f309d4 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:49:10.280374+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Mortality rate, infant (per 1,000 live births): UN Inter-agency Group for Child Mortality Estimation, UN Children's Fund (UNICEF), uri: www.childmortality.org; World Health Organization (WHO), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation; World Bank (WB), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation; United Nations (UN), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, publisher: UN Population Division |
| Methodology | Methodology: Estimates of neonatal, infant, and child mortality tend to vary by source and method for a given time and place. Years for available estimates also vary by country, making comparisons across countries and over time difficult. To make neonatal, infant, and child mortality estimates comparable and to ensure consistency across estimates by different agencies, the United Nations Inter-agency Group for Child Mortality Estimation (UN IGME), which comprises the United Nations Children's Fund (UNICEF), the World Health Organization (WHO), the World Bank, the United Nations Population Division, and other universities and research institutes, developed and adopted a statistical method that uses all available information to reconcile differences. The method uses statistical models to obtain a best estimate trend line by fitting a country-specific regression model of mortality rates against their reference dates. Statistical concept(s): The main sources of mortality data are vital registration systems and direct or indirect estimates based on sample surveys or censuses. A "complete" vital registration system - covering at least 90 percent of vital events in the population - is the best source of age-specific mortality data. |
| Limitations | Complete vital registration systems are fairly uncommon in developing countries. Thus estimates must be obtained from sample surveys or derived by applying indirect estimation techniques to registration, census, or survey data. Survey data are subject to recall error, and surveys estimating infant/child deaths require large samples because households in which a birth has occurred during a given year cannot ordinarily be preselected for sampling. Indirect estimates rely on model life tables that may be inappropriate for the population concerned. Extrapolations based on outdated surveys may not be reliable for monitoring changes in health status or for comparative analytical work. Given that data on the incidence and prevalence of diseases are frequently unavailable, mortality rates are often used to identify vulnerable populations. Moreover, they are among the indicators most frequently used to compare socioeconomic development across countries. Under-five mortality rates are higher for boys than for girls in countries in which parental gender preferences are insignificant. Under-five mortality captures the effect of gender discrimination better than infant mortality does, as malnutrition and medical interventions have more significant impacts to this age group. Where female under-five mortality is higher, girls are likely to have less access to resources than boys.  Aggregate data for LIC, UMC, LMC, HIC are computed based on the groupings for the World Bank fiscal year in which the data was released by the UN Inter-agency Group for Child Mortality Estimation. |

[Source](https://data.worldbank.org/indicator/SP.DYN.IMRT.IN) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.DYN.IMRT.IN/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## health.life_expectancy

**Life expectancy at birth, total (years)**

Life expectancy at birth indicates the number of years a newborn infant would live if prevailing patterns of mortality at the time of its birth were to stay the same throughout its life.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Population Prospects, United Nations (UN), uri: UN Population Division, Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), note: Derived from male and female life expectancy at birth from sources such as statistical databases and publications from national statistical offices., Demographic Statistics, Eurostat (ESTAT), note: Derived from male and female life expectancy at birth from sources such as Eurostat: Demographic Statistics. |
| Category | health |
| Measurement unit | Years |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2024) |
| Source rows | 66 |
| Populated observations | 65 |
| Missing observations | 1 |
| Version | 2026-12-03.6efd92c0 |
| SHA-256 | 6efd92c066f1a1274aa52f534b5631437087fffcbfd5b1a40f5850d186383074 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:49:06.129088+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Life expectancy at birth, total (years): World Population Prospects, United Nations (UN), uri: UN Population Division; Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), note: Derived from male and female life expectancy at birth from sources such as statistical databases and publications from national statistical offices.; Demographic Statistics, Eurostat (ESTAT), note: Derived from male and female life expectancy at birth from sources such as Eurostat: Demographic Statistics. |
| Methodology | Methodology: Life expectancy at birth is derived from life tables and is based on sex- and age-specific death rates, or derived from male and female life expectancy at birth. Statistical concept(s): Life expectancy at birth used here is the average number of years a newborn is expected to live if mortality patterns at the time of its birth remain constant in the future. It reflects the overall mortality level of a population, and summarizes the mortality pattern that prevails across all age groups in a given year. It is calculated in a period life table which provides a snapshot of a population's mortality pattern at a given time. It therefore does not reflect the mortality pattern that a person actually experiences during his/her life, which can be calculated in a cohort life table. High mortality in young age groups significantly lowers the life expectancy at birth. But if a person survives his/her childhood of high mortality, he/she may live much longer. For example, in a population with a life expectancy at birth of 50, there may be few people dying at age 50. The life expectancy at birth may be low due to the high childhood mortality so that once a person survives his/her childhood, he/she may live much longer than 50 years. |
| Limitations | Annual data series from United Nations Population Division's World Population Prospects are interpolated data from 5-year period data. Therefore they may not reflect real events as much as observed data. |

[Source](https://data.worldbank.org/indicator/SP.DYN.LE00.IN) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.DYN.LE00.IN/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## health.under_five_mortality

**Mortality rate, under-5 (per 1,000 live births)**

Under-five mortality rate is the probability per 1,000 that a newborn baby will die before reaching age five, if subject to age-specific mortality rates of the specified year.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | UN Inter-agency Group for Child Mortality Estimation, UN Children's Fund (UNICEF), uri: www.childmortality.org, publisher: UNICEF, WHO, World Bank, United Nations Population Division, World Health Organization (WHO), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, World Bank (WB), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, United Nations (UN), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, publisher: UN Population Division |
| Category | health |
| Measurement unit | Per 1000 live births |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2024) |
| Source rows | 66 |
| Populated observations | 65 |
| Missing observations | 1 |
| Version | 2026-12-03.61415e0a |
| SHA-256 | 61415e0ac9c8aaf4d81dc34affbb2e7baf16c9a36a6d328fd552782628678d24 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:49:15.816601+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Mortality rate, under-5 (per 1,000 live births): UN Inter-agency Group for Child Mortality Estimation, UN Children's Fund (UNICEF), uri: www.childmortality.org, publisher: UNICEF, WHO, World Bank, United Nations Population Division; World Health Organization (WHO), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation; World Bank (WB), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation; United Nations (UN), uri: www.childmortality.org, note: UN Inter-agency Group for Child Mortality Estimation, publisher: UN Population Division |
| Methodology | Methodology: Estimates of neonatal, infant, and child mortality tend to vary by source and method for a given time and place. Years for available estimates also vary by country, making comparisons across countries and over time difficult. To make neonatal, infant, and child mortality estimates comparable and to ensure consistency across estimates by different agencies, the United Nations Inter-agency Group for Child Mortality Estimation (UN IGME), which comprises the United Nations Children's Fund (UNICEF), the World Health Organization (WHO), the World Bank, the United Nations Population Division, and other universities and research institutes, developed and adopted a statistical method that uses all available information to reconcile differences. The method uses statistical models to obtain a best estimate trend line by fitting a country-specific regression model of mortality rates against their reference dates. Statistical concept(s): The main sources of mortality data are vital registration systems and direct or indirect estimates based on sample surveys or censuses. A "complete" vital registration system - covering at least 90 percent of vital events in the population - is the best source of age-specific mortality data. |
| Limitations | Complete vital registration systems are fairly uncommon in developing countries. Thus estimates must be obtained from sample surveys or derived by applying indirect estimation techniques to registration, census, or survey data. Survey data are subject to recall error, and surveys estimating infant/child deaths require large samples because households in which a birth has occurred during a given year cannot ordinarily be preselected for sampling. Indirect estimates rely on model life tables that may be inappropriate for the population concerned. Extrapolations based on outdated surveys may not be reliable for monitoring changes in health status or for comparative analytical work. Given that data on the incidence and prevalence of diseases are frequently unavailable, mortality rates are often used to identify vulnerable populations. Moreover, they are among the indicators most frequently used to compare socioeconomic development across countries. Under-five mortality rates are higher for boys than for girls in countries in which parental gender preferences are insignificant. Under-five mortality captures the effect of gender discrimination better than infant mortality does, as malnutrition and medical interventions have more significant impacts to this age group. Where female under-five mortality is higher, girls are likely to have less access to resources than boys.  Aggregate data for LIC, UMC, LMC, HIC are computed based on the groupings for the World Bank fiscal year in which the data was released by the UN Inter-agency Group for Child Mortality Estimation.  This is the Sustainable Development Goal indicator 3.2.1[https://unstats.un.org/sdgs/metadata/]. |

[Source](https://data.worldbank.org/indicator/SH.DYN.MORT) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SH.DYN.MORT/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## infrastructure.drinking_water

**People using at least basic drinking water services (% of population)**

The percentage of people using at least basic water services.  This indicator encompasses both people using basic water services as well as those using safely managed water services.  Basic drinking water services is defined as drinking water from an improved source, provided collection time is not more than 30 minutes for a round trip.  Improved water sources include piped water, boreholes or tubewells, protected dug wells, protected springs, and packaged or delivered water.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | WHO/UNICEF Joint Monitoring Programme (JMP) for Water Supply, Sanitation and Hygiene, World Health Organization (WHO), uri: washdata.org, publisher: WHO/UNICEF Joint Monitoring Programme (JMP) for Water Supply, Sanitation and Hygiene (washdata.org), date accessed: 2025-09-30, date published: 2025-08-25, UN Children's Fund (UNICEF), uri: washdata.org, note: WHO/UNICEF Joint Monitoring Programme (JMP) for Water Supply, Sanitation and Hygiene |
| Category | infrastructure |
| Measurement unit | % of population |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (2000, 2024) |
| Source rows | 66 |
| Populated observations | 25 |
| Missing observations | 41 |
| Version | 2026-12-03.9b520d4a |
| SHA-256 | 9b520d4a59e4426243456114894f48f149cabb45761aa4717aa2caa3dc0907bf |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:50:48.886944+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: People using at least basic drinking water services (% of population): WHO/UNICEF Joint Monitoring Programme (JMP) for Water Supply, Sanitation and Hygiene, World Health Organization (WHO), uri: washdata.org, publisher: WHO/UNICEF Joint Monitoring Programme (JMP) for Water Supply, Sanitation and Hygiene (washdata.org), date accessed: 2025-09-30, date published: 2025-08-25; UN Children's Fund (UNICEF), uri: washdata.org, note: WHO/UNICEF Joint Monitoring Programme (JMP) for Water Supply, Sanitation and Hygiene |
| Methodology | Methodology: The data sources for drinking water services are household surveys such as Demographic and Health Surveys (DHS) and Multiple Indicator Cluster Surveys (MICS), administrative data, census, and other datasets such as compilations by international or regional initiatives (e.g., IB-NET) or studies conducted by research institutions. Based on these national datasets, JMP estimates the proportion of the people accessing different levels of services by using linear regression. You can find the details of estimates including the rules on interpolation, extrapolation and extension in the JMP’s methodology report (https://washdata.org/reports/jmp-2017-methodology). Statistical concept(s): The JMP classifies the water service levels into five tiers, ranging from the most to the least favorable: safely managed, basic, limited, unimproved, and surface water (Reference: https://washdata.org/monitoring/drinking-water). This indicator encompasses both people using basic water services as well as those using safely managed water services. |
| Limitations | National, regional and income group estimates are made when data are available for at least 50 percent of the population. |

[Source](https://data.worldbank.org/indicator/SH.H2O.BASW.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SH.H2O.BASW.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## infrastructure.electricity_access

**Access to electricity (% of population)**

Access to electricity is the percentage of population with access to electricity. Electrification data are collected from industry, national surveys and international sources.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | SDG 7.1.1 Electrification Dataset, World Bank (WB), uri: https://trackingsdg7.esmap.org/downloads, note: Data is downloaded from ESMAP website. Data is released when a new Tracking SDG7 report is released., publisher: World Bank (WB), date accessed: 2024-05-16, date published: 2023 |
| Category | infrastructure |
| Measurement unit | % (share) of population |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1991, 2024) |
| Source rows | 66 |
| Populated observations | 32 |
| Missing observations | 34 |
| Version | 2026-12-03.2a925217 |
| SHA-256 | 2a9252172e531b9b89978ac9e0f83d6a4904253b309c8532e6fff11389f8df01 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:52:24.759481+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Access to electricity (% of population): SDG 7.1.1 Electrification Dataset, World Bank (WB), uri: https://trackingsdg7.esmap.org/downloads, note: Data is downloaded from ESMAP website. Data is released when a new Tracking SDG7 report is released., publisher: World Bank (WB), date accessed: 2024-05-16, date published: 2023 |
| Methodology | Methodology: The World Bank’s Global Electrification Database (GED) compiles nationally representative household survey data, and occasionally census data, from sources going back as far as 1990. The database also incorporates data from the Socio-Economic Database for Latin America and the Caribbean (SEDLAC), Middle East and North Africa Poverty Database (MNAPOV) and the Europe and Central Asia Poverty Database (ECAPOV), which are based on similar surveys. At the time of this analysis, the GED contained 1,375 surveys for 149 countries in 1990-2021. |
| Limitations | Historical values may be revised by WDI. |

[Source](https://data.worldbank.org/indicator/EG.ELC.ACCS.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/EG.ELC.ACCS.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## population.female

**Population, female (% of total population)**

Female population is the percentage of the population that is female. Population is based on the de facto definition of population, which counts all residents regardless of legal status or citizenship.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Population Prospects, United Nations (UN), publisher: UN Population Division, Staff estimates, World Bank (WB), note: World Bank staff estimates based on age/sex distributions of United Nations Population Division's World Population Prospects: 2022 Revision |
| Category | population |
| Measurement unit | Percentage |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.b65a68de |
| SHA-256 | b65a68dec08c8ce2c5648b4034c5fdba7f20b48abf4d3b1835dc99a3a9fb82aa |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:31.945449+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Population, female (% of total population): World Population Prospects, United Nations (UN), publisher: UN Population Division; Staff estimates, World Bank (WB), note: World Bank staff estimates based on age/sex distributions of United Nations Population Division's World Population Prospects: 2022 Revision |
| Methodology | Methodology: Estimates are calculated using the World Bank's total population and age/sex distributions of the population in United Nations Population Division's World Population Prospects. Statistical concept(s): Estimates of population by age and/or sex describe the size of the population in the category. Population estimates are dependent on the demographic components of change that are fertility, mortality and migration. As the size of population continues to change throughout the time even within a year, a reference time in the year that the estimate refers to is needed, such as mid-year, end-year or beginning of year. The values shown are midyear estimates. |
| Limitations | Historical values may be revised by WDI. |

[Source](https://data.worldbank.org/indicator/SP.POP.TOTL.FE.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.POP.TOTL.FE.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## population.fertility

**Fertility rate, total (births per woman)**

Total fertility rate represents the number of children that would be born to a woman if she were to live to the end of her childbearing years and bear children in accordance with age-specific fertility rates of the specified year.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Population Prospects, United Nations (UN), publisher: UN Population Division, Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), Demographic Statistics, Eurostat (ESTAT) |
| Category | population |
| Measurement unit | Births per woman |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2024) |
| Source rows | 66 |
| Populated observations | 65 |
| Missing observations | 1 |
| Version | 2026-12-03.7ace6f00 |
| SHA-256 | 7ace6f0056fceeaa6ab358c5be580ab0aa74b13516818cf1d9fa2c97cf6b0b36 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:37.445869+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Fertility rate, total (births per woman): World Population Prospects, United Nations (UN), publisher: UN Population Division; Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs); Demographic Statistics, Eurostat (ESTAT) |
| Methodology | Methodology: Total fertility rate is the sum of the age-specific fertility rates (multiplied by five, if the age-specific fertility rates are for 5-year age groups). Statistical concept(s): Total fertility rates are based on data on registered live births from vital registration systems or, in the absence of such systems, from censuses or sample surveys. The estimated rates are generally considered reliable measures of fertility in the recent past. Where no empirical information on age-specific fertility rates is available, a model is used to estimate the share of births to adolescents. For countries without reliable vital registration systems fertility rates are generally based on extrapolations from trends observed in censuses or surveys from earlier years. |
| Limitations | Annual data series from United Nations Population Division's World Population Prospects are interpolated data from 5-year period data. Therefore they may not reflect real events as much as observed data. Relevance to gender indicator: it can indicate the status of women within households and a woman’s decision about the number and spacing of children. |

[Source](https://data.worldbank.org/indicator/SP.DYN.TFRT.IN) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.DYN.TFRT.IN/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## population.growth

**Population growth (annual %)**

Annual population growth rate for year t is the exponential rate of growth of midyear population from year t-1 to t, expressed as a percentage. Population is based on the de facto definition of population, which counts all residents regardless of legal status or citizenship.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Population Prospects, United Nations (UN), note: Derived from total population, publisher: UN Population Division, Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), note: Derived from total population, Demographic Statistics, Eurostat (ESTAT), note: Derived from total population, Population and Vital Statistics Report (various years), United Nations (UN), note: Derived from total population, publisher: UN Statistical Division |
| Category | population |
| Measurement unit | Percentage |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1961, 2025) |
| Source rows | 66 |
| Populated observations | 65 |
| Missing observations | 1 |
| Version | 2026-12-03.4d1719f6 |
| SHA-256 | 4d1719f614d16d38fcd47e296c6c5fab4fcf5f6283c128f410a9a5915ff508c1 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:16.157221+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Population growth (annual %): World Population Prospects, United Nations (UN), note: Derived from total population, publisher: UN Population Division; Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), note: Derived from total population; Demographic Statistics, Eurostat (ESTAT), note: Derived from total population; Population and Vital Statistics Report (various years), United Nations (UN), note: Derived from total population, publisher: UN Statistical Division |
| Methodology | Methodology: The growth rate is computed using the exponential growth formula: r = ln(pn/p0)/n, where r is the exponential rate of growth, ln() is the natural logarithm, pn is the end period population, p0 is the beginning period population, and n is the number of years in between. Note that this is not the geometric growth rate used to compute compound growth over discrete periods. For information on total population from which the growth rates are calculated, see total population (SP.POP.TOTL). Statistical concept(s): Total population growth rates are calculated on the assumption that rate of growth is constant between two points in time. |
| Limitations | Historical values may be revised by WDI. |

[Source](https://data.worldbank.org/indicator/SP.POP.GROW) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.POP.GROW/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## population.national

**Uganda annual total population**

Total population is based on the de facto definition of population, which counts all residents regardless of legal status or citizenship. The values shown are midyear estimates.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Population Prospects, United Nations (UN), uri: https://population.un.org/wpp/, publisher: UN Population Division, Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), uri: https://unstats.un.org/home/nso_sites/, publisher: National Statistical Offices, Eurostat: Demographic Statistics, Eurostat (ESTAT), uri: https://ec.europa.eu/eurostat/data/database?node_code=earn_ses_monthly, publisher: Eurostat, Population and Vital Statistics Report (various years), United Nations (UN), uri: https://unstats.un.org, publisher: UN Statistics Division |
| Category | population |
| Measurement unit | persons |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.e08eca29 |
| SHA-256 | e08eca293bd4d7653b3dbef74744affb6b9f84e78fe3569a019a1e4913434f16 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:24:14.051070+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Population, total: World Population Prospects, United Nations (UN), uri: https://population.un.org/wpp/, publisher: UN Population Division; Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), uri: https://unstats.un.org/home/nso_sites/, publisher: National Statistical Offices; Eurostat: Demographic Statistics, Eurostat (ESTAT), uri: https://ec.europa.eu/eurostat/data/database?node_code=earn_ses_monthly, publisher: Eurostat; Population and Vital Statistics Report (various years), United Nations (UN), uri: https://unstats.un.org, publisher: UN Statistics Division |
| Methodology | Methodology: Population estimates are usually based on national population censuses, and estimates of fertility, mortality and migration. Errors and undercounting in census occur even in high-income countries. In developing countries errors may be substantial because of limits in the transport, communications, and other resources required to conduct and analyze a full census. The quality and reliability of official demographic data are also affected by public trust in the government, government commitment to full and accurate enumeration, confidentiality and protection against misuse of census data, and census agencies' independence from political influence. Moreover, comparability of population indicators is limited by differences in the concepts, definitions, collection procedures, and estimation methods used by national statistical agencies and other organizations that collect the data. The currentness of a census and the availability of complementary data from surveys or registration systems are objective ways to judge demographic data quality. Some European countries' registration systems offer complete information on population in the absence of a census. The United Nations Statistics Division monitors the completeness of vital registration systems. Some developing countries have made progress over the last 60 years, but others still have deficiencies in civil registration systems. International migration is the only other factor besides birth and death rates that directly determines a country's population change. Estimating migration is difficult. At any time many people are located outside their home country as tourists, workers, or refugees or for other reasons. Standards for the duration and purpose of international moves that qualify as migration vary, and estimates require information on flows into and out of countries that is difficult to collect. One of the major data sources of this indicator is UN Population Division's World Population Prospects, which use the cohort component method to produce population estimates and projections. Population projections, starting from a base year are projected forward using assumptions of mortality, fertility, and migration by age and sex through 2050, based on the UN Population Division's World Population Prospects database medium variant. Statistical concept(s): Estimates of total population describe the size of total population. Population estimates are dependent on the demographic components of change that are fertility, mortality and migration. As the size of population continues to change throughout the time even within a year, a reference time in the year that the estimate refers to is needed, such as mid-year, end-year or beginning of year. The values shown are midyear estimates. |
| Limitations | Current population estimates for developing countries that lack (i) reliable recent census data, and (ii) pre- and post-census estimates for countries with census data, are provided by the United Nations Population Division and other agencies.     The cohort component method - a standard method for estimating and projecting population - requires fertility, mortality, and net migration data, often collected from sample surveys, which can be small or limited in coverage. Population estimates are from demographic modeling and so are susceptible to biases and errors from shortcomings in both the model and the data.    Because future trends cannot be known with certainty, population projections have a wide range of uncertainty. Relevance to gender indicator: disaggregating the population composition by gender will help a country in projecting its demand for social services on a gender basis. |

[Source](https://data.worldbank.org/indicator/SP.POP.TOTL) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.POP.TOTL/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `population` | `Int64` |

## population.projections

**Midyear population projections by area and sex**

UBOS midyear projections for districts, cities and subregions on the 2024 census baseline.

| Field | Reviewed value |
| --- | --- |
| Publisher | Uganda Bureau of Statistics |
| Original providers | Uganda Bureau of Statistics |
| Category | population |
| Measurement unit | persons |
| Geographic level | district, city, subregion |
| Geographic reference period | Area labels and parents in UBOS Population Projections 2025–2050 (2024 census baseline); legal boundary vintage unspecified |
| Source years | (2025, 2050) |
| Populated years | (2025, 2050) |
| Source rows | 12636 |
| Populated observations | 12636 |
| Missing observations | 0 |
| Version | 2026-12-03.9b116b92 |
| SHA-256 | 9b116b92f622090bddfc97a41c65db7cf6aba8fabf305e240387af230599c4eb |
| License | UBOS usage and reproduction guidelines |
| Retrieval date | 2026-12-03T14:10:55.962554+00:00 |
| Publisher update date | Unknown |
| Attribution | Uganda Bureau of Statistics: Midyear population projections by area and sex: Uganda Bureau of Statistics |
| Methodology | UBOS Volume I, Table 5. Midyear district and city projections from the NPHC 2024 baseline. The CSV also publishes subregion aggregates. |
| Limitations | Projections. Totals overlap with sex components and subregions overlap with districts. Use one geographic level and sex dimension at a time. Source names are not administrative codes. Credit Uganda Bureau of Statistics, link to the source in context, and identify processing. Commercial onward supply of a full publication requires written permission. |

[Source](https://www.ubos.org/) · [Terms](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/) · [License evidence](https://www.ubos.org/about-us/guidelines-on-usage-and-reproduction-of-data/)

### Schema

| Column | Logical type |
| --- | --- |
| `area_type` | `string` |
| `area` | `string` |
| `parent` | `string` |
| `year` | `int64` |
| `sex` | `string` |
| `population` | `int64` |

## population.rural

**Rural population (% of total population)**

Rural population refers to people living in rural areas as defined by national statistical offices. It is calculated as the difference between total population and urban population.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Urbanization Prospects, United Nations (UN), uri: https://population.un.org/wup/, note: World Bank staff estimates based on the United Nations Population Division's World Urbanization Prospects, National definitions, publisher: UN Population Division, Staff estimates, World Bank (WB), note: World Bank staff estimates based on the United Nations Population Division's World Urbanization Prospects, National definitions |
| Category | population |
| Measurement unit | Percentage |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.c481111e |
| SHA-256 | c481111e4762385a53a37c66ca5ab2b5f7450356407a73673712d7ac258a6df1 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:22.519892+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Rural population (% of total population): World Urbanization Prospects, United Nations (UN), uri: https://population.un.org/wup/, note: World Bank staff estimates based on the United Nations Population Division's World Urbanization Prospects, National definitions, publisher: UN Population Division; Staff estimates, World Bank (WB), note: World Bank staff estimates based on the United Nations Population Division's World Urbanization Prospects, National definitions |
| Methodology | Methodology: Percentages rural are calculated as the difference between 100 and the proportion of urban population in percentage. Statistical concept(s): Rural population is calculated as the difference between the total population and the urban population. Rural population is approximated as the midyear nonurban population. While a practical means of identifying the rural population, it is not a precise measure. |
| Limitations | Aggregation of urban and rural population may not add up to total population because of different country coverage.  Estimates of the world's urban population would change significantly if China, India, and a few other populous nations were to change their definition of urban centers.  Because the estimates of city and metropolitan area are based on national definitions of what constitutes a city or metropolitan area, cross-country comparisons should be made with caution. To estimate urban populations, UN ratios of urban to total population were applied to the World Bank's estimates of total population. |

[Source](https://data.worldbank.org/indicator/SP.RUR.TOTL.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.RUR.TOTL.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## population.urban

**Urban population (% of total population)**

Urban population refers to people living in urban areas as defined by national statistical offices. The data are collected and smoothed by United Nations Population Division.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Urbanization Prospects, United Nations (UN), uri: https://population.un.org/wup/, note: United Nations Population Division's World Urbanization Prospects, National definitions, publisher: UN Population Division |
| Category | population |
| Measurement unit | Percentage |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2025) |
| Source rows | 66 |
| Populated observations | 66 |
| Missing observations | 0 |
| Version | 2026-12-03.e1f42ec5 |
| SHA-256 | e1f42ec533071745b938983ca89b1518ff35f2b47af4b15f86908da9cd23573c |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:48:17.515641+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Urban population (% of total population): World Urbanization Prospects, United Nations (UN), uri: https://population.un.org/wup/, note: United Nations Population Division's World Urbanization Prospects, National definitions, publisher: UN Population Division |
| Methodology | Methodology: Percentages urban are the numbers of persons residing in an area defined as ''urban'' per 100 total population. Statistical concept(s): Urban population refers to people living in urban areas as defined by national statistical offices. Particular caution should be used in interpreting the figures for percentage urban for different countries. Countries differ in the way they classify population as "urban" or "rural." The population of a city or metropolitan area depends on the boundaries chosen. |
| Limitations | Aggregation of urban and rural population may not add up to total population because of different country coverage.  Most countries use an urban classification related to the size or characteristics of settlements. Some define urban areas based on the presence of certain infrastructure and services. And other countries designate urban areas based on administrative arrangements. Because of national differences in the characteristics that distinguish urban from rural areas, the distinction between urban and rural population is not amenable to a single definition that would be applicable to all countries.  Estimates of the world's urban population would change significantly if China, India, and a few other populous nations were to change their definition of urban centers.  Because the estimates of city and metropolitan area are based on national definitions of what constitutes a city or metropolitan area, cross-country comparisons should be made with caution. |

[Source](https://data.worldbank.org/indicator/SP.URB.TOTL.IN.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/SP.URB.TOTL.IN.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## technology.internet_usage

**Individuals using the Internet (% of population)**

Internet users are individuals who have used the Internet (from any location) in the last 3 months. The Internet can be used via a computer, mobile phone, personal digital assistant, games machine, digital TV etc.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Telecommunication/ICT Indicators Database, International Telecommunication Union (ITU), uri: https://datahub.itu.int/ |
| Category | technology |
| Measurement unit | % of population |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1990, 2024) |
| Source rows | 66 |
| Populated observations | 31 |
| Missing observations | 35 |
| Version | 2026-12-03.2fe19c0e |
| SHA-256 | 2fe19c0e1abb852ee99398541ad65090bcfc9b5e750bae80aa88159002924058 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:50:29.310947+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Individuals using the Internet (% of population): World Telecommunication/ICT Indicators Database, International Telecommunication Union (ITU), uri: https://datahub.itu.int/ |
| Methodology | Methodology: The Internet is a world-wide public computer network. It provides access to a number of communication services including the World Wide Web and carries email, news, entertainment and data files, irrespective of the device used (not assumed to be only via a computer - it may also be by mobile phone, PDA, games machine, digital TV etc.). Access can be via a fixed or mobile network. For additional/latest information on sources and country notes, please also refer to: https://www.itu.int/en/ITU-D/Statistics/Pages/stat/default.aspx Statistical concept(s): The number of in-scope individuals using the Internet is calculated by aggregating the weighted responses. The proportion of individuals using the Internet is expressed as a percentage and is calculated by dividing the total number of in-scope individuals using the Internet by the total number of in-scope individuals, and then multiplying the result by 100. |
| Limitations | Operators have traditionally been the main source of telecommunications data, so information on subscriptions has been widely available for most countries. This gives a general idea of access, but a more precise measure is the penetration rate - the share of households with access to telecommunications. During the past few years more information on information and communication technology use has become available from household and business surveys. Also important are data on actual use of telecommunications services. Ideally, statistics on telecommunications (and other information and communications technologies) should be compiled for all three measures: subscriptions, access, and use. The quality of data varies among reporting countries as a result of differences in regulations covering data provision and availability.  Discrepancies may also arise in cases where the end of a fiscal year differs from that used by ITU, which is the end of December of every year. A number of countries have fiscal years that end in March or June of every year. Please cite the International Telecommunication Union for third-party use of these data. |

[Source](https://data.worldbank.org/indicator/IT.NET.USER.ZS) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/IT.NET.USER.ZS/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |

## technology.mobile_subscriptions

**Mobile cellular subscriptions (per 100 people)**

Mobile cellular telephone subscriptions are subscriptions to a public mobile telephone service that provide access to the PSTN using cellular technology. The indicator includes (and is split into) the number of postpaid subscriptions, and the number of active prepaid accounts (i.e. that have been used during the last three months). The indicator applies to all mobile cellular subscriptions that offer voice communications. It excludes subscriptions via data cards or USB modems, subscriptions to public mobile data services, private trunked mobile radio, telepoint, radio paging and telemetry services.

| Field | Reviewed value |
| --- | --- |
| Publisher | The World Bank |
| Original providers | World Telecommunication/ICT Indicators Database, International Telecommunication Union (ITU) |
| Category | technology |
| Measurement unit | number of subscriptions*100/population |
| Geographic level | national |
| Geographic reference period | Unknown |
| Source years | (1960, 2025) |
| Populated years | (1960, 2024) |
| Source rows | 66 |
| Populated observations | 53 |
| Missing observations | 13 |
| Version | 2026-12-03.d3776952 |
| SHA-256 | d377695248a7301f75ef44495a69caa09b5f94cc22cd3dfd384d73d48f4f4d15 |
| License | CC BY-4.0 with World Bank Dataset Terms |
| Retrieval date | 2026-12-03T10:51:22.762145+00:00 |
| Publisher update date | 2026-11-11 |
| Attribution | The World Bank: Mobile cellular subscriptions (per 100 people): World Telecommunication/ICT Indicators Database, International Telecommunication Union (ITU) |
| Methodology | Methodology: Refers to the subscriptions to a public mobile telephone service and provides access to Public Switched Telephone Network (PSTN) using cellular technology, including number of pre-paid SIM cards active during the past three months. This includes both analogue and digital cellular systems (IMT-2000 (Third Generation, 3G) and 4G subscriptions, but excludes mobile broadband subscriptions via data cards or USB modems. Subscriptions to public mobile data services, private trunked mobile radio, telepoint or radio paging, and telemetry services should also be excluded. This should include all mobile cellular subscriptions that offer voice communications. Data on mobile cellular subscribers are derived using administrative data that countries (usually the regulatory telecommunication authority or the Ministry in charge of telecommunications) regularly, and at least annually, collect from telecommunications operators. Data for this indicator are readily available for approximately 90 percent of countries, either through ITU's World Telecommunication Indicators questionnaires or from official information available on the Ministry or Regulator's website. For the rest, information can be aggregated through operators' data (mainly through annual reports) and complemented by market research reports. Mobile cellular subscriptions (per 100 people) indicator is derived by all mobile subscriptions divided by the country's population and multiplied by 100. For additional/latest information on sources and country notes, please also refer to: https://www.itu.int/en/ITU-D/Statistics/Pages/stat/default.aspx Statistical concept(s): Data can be collected from all licensed mobile-cellular operators in the country, and then aggregated at the country level. If retail mobile-cellular services are also provided by nonfacilities-based operators (i.e., mobile virtual network operators), care should be taken to avoid double counting. One difficulty that may arise is that operators may have different definitions of ‘active’ and therefore may not be able to provide the data according to the recommended definition (i.e., used in the last three months). This indicator can be divided by the population and multiplied by 100 to obtain mobile cellular subscriptions per 100 people. |
| Limitations | Operators have traditionally been the main source of telecommunications data, so information on subscriptions has been widely available for most countries. This gives a general idea of access, but a more precise measure is the penetration rate - the share of households with access to telecommunications. During the past few years more information on information and communication technology use has become available from household and business surveys. Also important are data on actual use of telecommunications services. Ideally, statistics on telecommunications (and other information and communications technologies) should be compiled for all three measures: subscriptions, access, and use. The quality of data varies among reporting countries as a result of differences in regulations covering data provision and availability.  Discrepancies between global and national figures may arise when countries use a different definition than the one used by ITU. For example, some countries do not include the number of ISDN channels when calculating the number of fixed telephone lines. Discrepancies may also arise in cases where the end of a fiscal year differs from that used by ITU, which is the end of December of every year. A number of countries have fiscal years that end in March or June of every year. Data are usually not adjusted but discrepancies in the definition, reference year or the break in comparability in between years are noted in a data note. For this reason, data are not always strictly comparable. Missing values are estimated by ITU.  Mobile subscriptions include both analogue and digital cellular systems (IMT-2000 (Third Generation, 3G) and 4G subscriptions, but excludes mobile broadband subscriptions via data cards or USB modems. Subscriptions to public mobile data services, private trunked mobile radio, telepoint or radio paging, and telemetry services are also excluded, but all mobile cellular subscriptions that offer voice communications are included. Both postpaid and prepaid subscriptions are included. Please cite the International Telecommunication Union for third-party use of these data. |

[Source](https://data.worldbank.org/indicator/IT.CEL.SETS.P2) · [Terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) · [License evidence](https://api.worldbank.org/v2/sources/2/series/IT.CEL.SETS.P2/metadata?format=json)

### Schema

| Column | Logical type |
| --- | --- |
| `country_code` | `string` |
| `country_name` | `string` |
| `year` | `int64` |
| `value` | `Float64` |
