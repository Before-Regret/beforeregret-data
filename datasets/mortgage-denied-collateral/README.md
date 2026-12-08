# Home-purchase mortgage denials citing collateral by county and state

From the Before Regret study **Denied Because of the House**: https://www.beforeregret.com/research/mortgage-denied-collateral/

How often a 2025 home-purchase mortgage was denied with the property itself (collateral) as a reason, by county and state.

## Data at a glance (from the study page)

- **Unit of analysis:** County and state (first-lien, owner-occupied, single-unit applications)
- **Geography key:** Five-digit county FIPS; state abbreviation
- **Period:** Applications decided in 2025
- **Source data:** FFIEC, Home Mortgage Disclosure Act data, 2025 nationwide loan/application records
- **Method:** Every 2025 HMDA home-purchase record with action taken originated, approved but not accepted, or denied, counted by denial reason (up to four per denial); shares use denials that gave reasons, excluding partially exempt code 1111.
- **Files:** mortgage-denied-collateral-by-county.csv · mortgage-denied-collateral-by-state.csv · mortgage-denied-collateral-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/mortgage-denied-collateral-by-county.csv` | 3,216 rows | 280,399 bytes | `02f1e17e939145b6` |
| `data/mortgage-denied-collateral-by-state.csv` | 54 rows | 5,119 bytes | `db7067b2cbc626f6` |
| `data/mortgage-denied-collateral-figures.json` | JSON | 74,169 bytes | `d1130b880fd6af57` |

## Data dates recorded in the JSON files

- `mortgage-denied-collateral-figures.json` → `generated`: 2026-12-01
- `mortgage-denied-collateral-figures.json` → `fetchedAt`: 2026-12-01T06:16:52.703Z

## Sources

- FFIEC, Home Mortgage Disclosure Act data, 2025 nationwide loan/application records

Period covered (from the dataset record): 2025

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `mortgage-denied-collateral-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `county_fips` | code (keep leading zeros) | 01001 | 0 |
| `county` | text | Autauga County, Alabama | 0 |
| `applications` | integer | 976 | 0 |
| `denied` | integer | 171 | 0 |
| `denied_with_reasons` | integer | 170 | 0 |
| `collateral_denials` | integer | 17 | 0 |
| `collateral_first_reason` | integer | 13 | 0 |
| `denial_rate` | decimal | 0.1752 | 0 |
| `collateral_share_of_denials_with_reasons` | decimal | 0.1000 | 45 |
| `collateral_denials_per_1000_applications` | decimal | 17.42 | 0 |
| `dti_mentions` | integer | 58 | 0 |
| `employment_mentions` | integer | 18 | 0 |
| `credit_history_mentions` | integer | 93 | 0 |
| `cash_mentions` | integer | 53 | 0 |
| `unverifiable_mentions` | integer | 14 | 0 |
| `incomplete_mentions` | integer | 7 | 0 |
| `mortgage_insurance_mentions` | integer | 0 | 0 |
| `other_mentions` | integer | 30 | 0 |

#### `mortgage-denied-collateral-by-state.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `state` | text | AK | 0 |
| `state_name` | text | Alaska | 0 |
| `applications` | integer | 6922 | 0 |
| `denied` | integer | 390 | 0 |
| `denied_with_reasons` | integer | 387 | 0 |
| `collateral_denials` | integer | 68 | 0 |
| `collateral_first_reason` | integer | 63 | 0 |
| `denial_rate` | decimal | 0.0563 | 0 |
| `collateral_share_of_denials_with_reasons` | decimal | 0.1757 | 0 |
| `collateral_denials_per_1000_applications` | decimal | 9.82 | 0 |
| `dti_mentions` | integer | 135 | 0 |
| `employment_mentions` | integer | 23 | 0 |
| `credit_history_mentions` | integer | 63 | 0 |
| `cash_mentions` | integer | 36 | 0 |
| `unverifiable_mentions` | integer | 32 | 0 |
| `incomplete_mentions` | integer | 53 | 0 |
| `mortgage_insurance_mentions` | integer | 1 | 0 |
| `other_mentions` | integer | 48 | 0 |


## Cite

> Cite this Before Regret, “Denied Because of the House: home-purchase mortgages denied for collateral, 2025 HMDA.” 25 November 2026. Analysis of the FFIEC 2025 nationwide HMDA loan/application records, pulled 2026-12-01, for 4,358,716 decided home-purchase applications. https://www.beforeregret.com/research/mortgage-denied-collateral/ Data: every county (CSV) · every state (CSV) · figures (JSON). Questions and corrections: hello@beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.
