# Homeowners insurance cost against natural hazard risk, by state and county

From the Before Regret study **Risk Without Price**: https://www.beforeregret.com/research/risk-without-price/

What mortgaged homeowners report paying to insure their homes, set against FEMA-modelled hazard loss, for every county.

## Data at a glance (from the study page)

- **Unit of analysis:** County, summarised by state in the CSV
- **Geography key:** State abbreviation
- **Period:** ACS 5-year estimates, 2024 release
- **Source data:** U.S. Census Bureau, American Community Survey 5-year 2024, table B25141; FEMA National Risk Index, county table
- **Method:** County median annual insurance cost interpolated from ACS 5-year 2024 table B25141 cost bands, compared with FEMA National Risk Index expected annual building loss per dollar of building exposure for nine perils: wildfire, hurricane wind, tornado, hail, severe wind, lightning, winter weather, ice storm and volcanic activity.
- **Files:** risk-without-price-by-state.csv · risk-without-price-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/risk-without-price-by-state.csv` | 51 rows | 930 bytes | `b55d388f260a4d85` |
| `data/risk-without-price-figures.json` | JSON | 52,024 bytes | `213feeb1d394f3a1` |

Charts from the study page, as published: `charts/risk-without-price-exhibit-1.png`, `charts/risk-without-price-exhibit-1.svg`, `charts/risk-without-price-exhibit-2.png`, `charts/risk-without-price-exhibit-2.svg`, `charts/risk-without-price-exhibit-3.png`, `charts/risk-without-price-exhibit-3.svg`, `charts/risk-without-price-exhibit-4.png`, `charts/risk-without-price-exhibit-4.svg`, `charts/risk-without-price-exhibit-5.png`, `charts/risk-without-price-exhibit-5.svg`.

## Before you quote the files (from the study page)

Every figure on this page, and the state table behind the charts: 51 rows with the county count, median premium and modelled risk index for each.

The download is by state. The figure for any one of the 3,094 counties is in the lookup above. The state file and the JSON together contain every number quoted on this page.


## Sources

- U.S. Census Bureau, American Community Survey 5-year 2024, table B25141
- FEMA National Risk Index, county table

Period covered (from the dataset record): 2020-01-01/2024-12-31

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `risk-without-price-by-state.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `state` | text | FL | 0 |
| `counties_analysed` | integer | 67 | 0 |
| `median_annual_premium_usd` | integer | 2221 | 0 |
| `modelled_risk_index` | decimal | 1.172 | 0 |


## Cite

> Before Regret, “Risk Without Price: state of residence explains more than twice as much of American homeowners insurance premiums as hazard risk does.” Analysis of ACS 5-year 2024 tables B25141 and B25077 and the FEMA National Risk Index, covering 3,094 U.S. counties and 51,064,567 mortgaged households. beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.
