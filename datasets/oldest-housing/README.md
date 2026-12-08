# Housing units built before 1940, by US county

From the Before Regret study **Before 1940**: https://www.beforeregret.com/research/oldest-housing/

The share of each county’s housing built before 1940, with margins of error and median year built.

## Data at a glance (from the study page)

- **Unit of analysis:** County (50 states and DC)
- **Geography key:** Five-digit county FIPS (geoid)
- **Period:** ACS 5-year estimates, 2020 to 2024
- **Source data:** U.S. Census Bureau, American Community Survey 5-year 2020-2024, table B25034
- **Method:** Share of housing units built in 1939 or earlier and before 1960, and median year built, from ACS 5-year table B25034, with margins of error kept and unreliable estimates flagged.
- **Files:** oldest-housing-by-county.csv · oldest-housing-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/oldest-housing-by-county.csv` | 3,144 rows | 351,913 bytes | `640b1b60718ba367` |
| `data/oldest-housing-figures.json` | JSON | 23,671 bytes | `89166ad0f54c8cd8` |

## Data dates recorded in the JSON files

- `oldest-housing-figures.json` → `vintage`: 2020-2024
- `oldest-housing-figures.json` → `fetchedAt`: 2026-10-09T15:27:09.683Z
- `oldest-housing-figures.json` → `generated`: 2026-10-09

## Sources

- U.S. Census Bureau, American Community Survey 5-year 2020-2024, table B25034

Period covered (from the dataset record): 2020/2024

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `oldest-housing-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `geoid` | code (keep leading zeros) | 01001 | 0 |
| `county` | text | Autauga County | 0 |
| `state` | text | Alabama | 0 |
| `housing_units` | integer | 25039 | 0 |
| `built_1939_or_earlier` | integer | 636 | 0 |
| `built_1939_or_earlier_moe` | integer | 172 | 0 |
| `share_built_before_1940` | decimal | 0.0254 | 0 |
| `share_built_before_1960` | decimal | 0.0742 | 0 |
| `moe_over_half_of_estimate` | text | no | 0 |
| `median_year_built` | integer | 1994 | 4 |
| `median_year_built_moe` | integer | 2 | 4 |
| `median_in_1939_or_earlier_bracket` | text | no | 0 |
| `built_1940to_1949` | integer | 335 | 0 |
| `built_1950to_1959` | integer | 888 | 0 |
| `built_1960to_1969` | integer | 2200 | 0 |
| `built_1970to_1979` | integer | 4444 | 0 |
| `built_1980to_1989` | integer | 2489 | 0 |
| `built_1990to_1999` | integer | 4302 | 0 |
| `built_2000to_2009` | integer | 5462 | 0 |
| `built_2010to_2019` | integer | 3724 | 0 |
| `built_2020or_later` | integer | 559 | 0 |


## Cite

> Cite this Before Regret, “Before 1940: where America’s oldest housing is, by county.” 9 October 2026. Analysis of U.S. Census Bureau American Community Survey 5-year estimates, 2020-2024, tables B25034 and B25035, for 3,144 counties. https://www.beforeregret.com/research/oldest-housing/ Data: every county (CSV) · figures (JSON). Questions and corrections: hello@beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.
