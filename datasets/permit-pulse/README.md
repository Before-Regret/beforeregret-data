# US residential building permits by county, single-family and multifamily

From the Before Regret study **Fewer houses, more apartments**: https://www.beforeregret.com/research/permit-pulse/

Permitted new housing units by county, houses against apartments, year to date against the year before.

## Data at a glance (from the study page)

- **Unit of analysis:** County
- **Geography key:** Five-digit county FIPS
- **Period:** Rebuilt monthly; check the date on the page
- **Source data:** U.S. Census Bureau, Building Permits Survey, county files
- **Method:** Year-to-date permitted housing units by structure size from the Census Building Permits Survey county files, compared with the same months a year earlier, rebuilt monthly.
- **Files:** permit-pulse-by-county.csv · permit-pulse-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/permit-pulse-by-county.csv` | 692 rows | 52,076 bytes | `141cb391685e990a` |
| `data/permit-pulse-figures.json` | JSON | 265,717 bytes | `28b73c58ba7d292f` |

Charts from the study page, as published: `charts/permit-pulse-exhibit-1.png`, `charts/permit-pulse-exhibit-1.svg`.

## Data dates recorded in the JSON files

- `permit-pulse-figures.json` → `generatedAt`: 2026-12-03T06:29:48.774Z

## Sources

- U.S. Census Bureau, Building Permits Survey, county files

Period covered (from the dataset record): 2025-01-01/2026-10-31

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `permit-pulse-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `fips` | code (keep leading zeros) | 06037 | 0 |
| `county` | text | Los Angeles County | 0 |
| `state` | code (keep leading zeros) | 06 | 0 |
| `units_prior` | integer | 17437 | 0 |
| `units_current` | integer | 25676 | 0 |
| `units_change_pct` | decimal | 47.3 | 0 |
| `sf_prior` | integer | 8364 | 0 |
| `sf_current` | integer | 8212 | 0 |
| `sf_change_pct` | decimal | -1.8 | 0 |
| `mf_prior` | integer | 9073 | 0 |
| `mf_current` | integer | 17464 | 0 |
| `mf_change_pct` | decimal | 92.5 | 134 |
| `reported_share_pct` | decimal | 91.6 | 0 |
| `headline_misleading` | true/false | true | 0 |


## Cite

> Use this The chart above, as a file you can put in a story: PNG · SVG. The county table, all 692 rows: CSV · JSON. Credit line: “analysis of US Census Bureau Building Permits Survey data by Before Regret”, linking to this page. Cite as: Before Regret, “Permit Pulse: US residential building permits by county,” data through October 2026, https://www.beforeregret.com/research/permit-pulse/ Free to reuse with attribution under CC BY 4.0. Every figure on this page is computed by Before Regret from the Census Bureau files named below. Nothing is restated from another publisher, and the derived table is published so the arithmetic can be checked. Source files: co2610y.txt and co2510y.txt, US Census Bureau, Building Permits Survey.

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.
