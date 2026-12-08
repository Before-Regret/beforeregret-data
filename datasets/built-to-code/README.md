# New US houses by the building code of the issuing permit office

From the Before Regret study **Built to Which Code?**: https://www.beforeregret.com/research/built-to-code/

How many new houses each county permitted under hazard-resistant, current building codes, and how many under old, weakened or no codes.

## Data at a glance (from the study page)

- **Unit of analysis:** County and permit office
- **Geography key:** Five-digit county FIPS; Census six-digit permit office ID
- **Period:** Permits issued in 2025; code ratings as of 30 September 2026
- **Source data:** U.S. Census Bureau, Building Permits Survey, 2025 annual place files; FEMA Building Code Adoption Tracking (BCAT)
- **Method:** New single-family units in the 2025 Census Building Permits Survey annual place files, joined by permit office to FEMA Building Code Adoption Tracking ratings, summed to county.
- **Files:** built-to-code-by-county.csv · built-to-code-by-permit-office.csv · built-to-code-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/built-to-code-by-county.csv` | 3,030 rows | 141,919 bytes | `3d0d62b57d90d31d` |
| `data/built-to-code-by-permit-office.csv` | 20,070 rows | 2,728,833 bytes | `7aab593f1b0ab46c` |
| `data/built-to-code-figures.json` | JSON | 20,668 bytes | `7b78e431dfe07ffe` |

## Data dates recorded in the JSON files

- `built-to-code-figures.json` → `generated`: 2026-11-25
- `built-to-code-figures.json` → `fetchedAt`: 2026-11-25T04:09:54.463Z
- `built-to-code-figures.json` → `bcatDataAsOf`: 2026-09-30

## Sources

- U.S. Census Bureau, Building Permits Survey, 2025 annual place files
- FEMA Building Code Adoption Tracking (BCAT)

Period covered (from the dataset record): 2025-01-01/2025-12-31

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `built-to-code-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `county_fips` | code (keep leading zeros) | 01001 | 0 |
| `county` | text | Autauga County | 0 |
| `state` | text | AL | 0 |
| `permit_offices` | integer | 1 | 0 |
| `units_all_2025` | integer | 200 | 0 |
| `houses_1unit_2025` | integer | 200 | 0 |
| `houses_by_offices_rated_current` | integer | 200 | 0 |
| `share_houses_rated_current` | decimal | 1.0000 | 263 |
| `houses_by_offices_old_weakened_or_no_code` | integer | 0 | 0 |
| `houses_by_offices_with_no_residential_code` | integer | 0 | 0 |

#### `built-to-code-by-permit-office.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `state` | text | AL | 0 |
| `county_fips` | code (keep leading zeros) | 01001 | 0 |
| `county` | text | Autauga County | 1 |
| `permit_office` | text | Prattville | 0 |
| `bps_6digit_id` | code (keep leading zeros) | 409000 | 0 |
| `units_all_2025` | integer | 200 | 0 |
| `houses_1unit_2025` | integer | 200 | 0 |
| `units_2_to_4` | integer | 0 | 0 |
| `units_5plus` | integer | 0 | 0 |
| `months_reported` | integer | 12 | 0 |
| `fema_bcat_jurisdiction` | text | Prattville | 159 |
| `residential_code` | text | 2021 IRC | 159 |
| `building_code` | text | 2021 IBC | 159 |
| `fema_combined_rating` | integer | 2 | 159 |
| `fema_rating_label` | text | 2021 or later IBC & IRC | 159 |
| `fema_weakening_note` | text | IBC Sec. 1612 | 19,726 |
| `match_method` | text | exact | 0 |


## Cite

> Cite this Before Regret, “Built to Which Code? New US homes by the building code they were permitted under.” 25 November 2026. Analysis of U.S. Census Bureau Building Permits Survey 2025 place files and FEMA Building Code Adoption Tracking data as of September 30, 2026, for 20,070 permit offices. https://www.beforeregret.com/research/built-to-code/ Data: every county (CSV) · every permit office (CSV) · figures (JSON). Questions and corrections: hello@beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.
