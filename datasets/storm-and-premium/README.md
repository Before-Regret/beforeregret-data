# Storm frequency, housing age and reported insurance cost across 100 US counties

From the Before Regret study **More recorded storms than almost anywhere. Insurance costs that don’t follow.**: https://www.beforeregret.com/research/allegheny-storm-premium/

From the Before Regret study **Built together, due together**: https://www.beforeregret.com/research/north-texas-roof-age/

Severe weather reports and what mortgaged households pay to insure their homes, for the 100 most populous US counties.

## Data at a glance (from the study page)

- **Unit of analysis:** County (100 most populous)
- **Geography key:** Five-digit county FIPS (geoid)
- **Period:** Storm events 2015 to 2024
- **Source data:** NOAA, Storm Events Database; U.S. Census Bureau, American Community Survey
- **Method:** County-tagged NOAA Storm Events Database entries for 2015 to 2024, set against the share of mortgaged households in ACS insurance cost bands, for the 100 most populous counties.
- **Files:** storm-and-premium-counties.csv · storm-and-premium-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

The same files support both studies above; each page describes the part it uses.

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/storm-and-premium-counties.csv` | 100 rows | 11,490 bytes | `a60de0eda60f1a1f` |
| `data/storm-and-premium-figures.json` | JSON | 130,190 bytes | `efc9aaf4b3802f79` |
| `data/storm-and-premium-yearbuilt.json` | JSON | 29,926 bytes | `d799e363c9ba195d` |

## Data dates recorded in the JSON files

- `storm-and-premium-figures.json` → `generated`: 2026-12-01

## Sources

- NOAA, Storm Events Database
- U.S. Census Bureau, American Community Survey
- U.S. Census Bureau, American Community Survey 5-year, year structure built

Period covered (from the dataset record): 2015-01-01/2024-12-31

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `storm-and-premium-counties.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `geoid` | code (keep leading zeros) | 01073 | 0 |
| `county` | text | JEFFERSON | 0 |
| `state` | text | AL | 0 |
| `population` | integer | 673766 | 0 |
| `landSqMi` | decimal | 1111.540000 | 0 |
| `housingUnits` | integer | 310789 | 0 |
| `pctPre1950` | decimal | 0.155450 | 0 |
| `pctPre1980` | decimal | 0.589792 | 0 |
| `radonZone` | integer | 2 | 0 |
| `stormEvents` | integer | 305 | 0 |
| `eventsPerSqMi` | decimal | 0.274394 | 0 |
| `hail` | integer | 46 | 0 |
| `tornado` | integer | 14 | 0 |
| `flood` | integer | 50 | 0 |
| `thunderstormWind` | integer | 158 | 0 |
| `mortgagedHouseholds` | integer | 103337 | 0 |
| `pctUnder1000` | decimal | 0.327917 | 0 |
| `pctOver3000` | decimal | 0.082236 | 0 |


## Cite

> Cite this Before Regret, “Recorded storm frequency and reported home-insurance costs in Allegheny County.” Analysis of NOAA Storm Events, ACS B25141 and EPA radon zones across 100 US counties. Full county dataset: CSV · JSON. Questions and corrections: hello@beforeregret.com
> Cite this Before Regret, “Built together, due together: synchronised housing construction and hail exposure in North Texas.” 6 September 2026. https://www.beforeregret.com/research/north-texas-roof-age/ Data source: US Census Bureau ACS year-built estimates; NOAA Storm Events Database. Analysis of Census ACS year-built estimates and NOAA Storm Events across 100 US counties. Full county dataset: CSV · JSON · housing by decade. Questions and corrections: hello@beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.
