# FEMA homeowner aid and FEMA-recorded damage by county and disaster

From the Before Regret study **What FEMA Pays Homeowners**: https://www.beforeregret.com/research/fema-aid-gap/

What FEMA approved for homeowners after major disasters, against the damage its inspectors recorded, by county and by disaster.

## Data at a glance (from the study page)

- **Unit of analysis:** County; disaster by state
- **Geography key:** State and county as reported to FEMA (no FIPS column); FEMA disaster number
- **Period:** Major disasters declared 2002 to 2026
- **Source data:** FEMA OpenFEMA, Individuals and Households Program - Housing Assistance Program Data - Owners, v2; FEMA OpenFEMA, Disaster Declarations Summaries, v2
- **Method:** Every row of OpenFEMA Housing Assistance Program Data (Owners) v2 joined to Disaster Declarations Summaries by disaster number, summed by county, disaster and incident type; approved-amount bins not used because they disagree with dollar totals.
- **Files:** fema-aid-gap-by-county.csv · fema-aid-gap-by-disaster.csv · fema-aid-gap-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/fema-aid-gap-by-county.csv` | 2,952 rows | 295,014 bytes | `5694095938a69d12` |
| `data/fema-aid-gap-by-disaster.csv` | 676 rows | 100,764 bytes | `9e049ad8f7305312` |
| `data/fema-aid-gap-figures.json` | JSON | 79,773 bytes | `1582a15490ef2e62` |

## Data dates recorded in the JSON files

- `fema-aid-gap-figures.json` → `generated`: 2026-11-25
- `fema-aid-gap-figures.json` → `fetchedAt`: 2026-11-25T04:46:28.144Z

## Sources

- FEMA OpenFEMA, Individuals and Households Program - Housing Assistance Program Data - Owners, v2
- FEMA OpenFEMA, Disaster Declarations Summaries, v2

Period covered (from the dataset record): 2002-11-05/2026-10-27

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `fema-aid-gap-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `state` | text | AK | 0 |
| `county_as_reported_to_fema` | text | Alaska Gateway Regional Educational Attendance Area | 0 |
| `disasters` | integer | 2 | 0 |
| `homeowner_registrations` | integer | 51 | 0 |
| `inspected` | integer | 42 | 0 |
| `inspected_with_damage` | integer | 40 | 0 |
| `inspected_no_damage` | integer | 2 | 0 |
| `damage_over_30000` | integer | 20 | 0 |
| `approved_for_ihp` | integer | 38 | 0 |
| `approval_share` | decimal | 0.7451 | 0 |
| `ihp_approved_usd` | decimal | 751699.77 | 0 |
| `repair_replace_usd` | decimal | 401079.83 | 0 |
| `rental_usd` | decimal | 32640.29 | 0 |
| `other_needs_usd` | decimal | 100253.77 | 0 |
| `fema_recorded_damage_usd` | decimal | 3160013.82 | 0 |
| `max_grants` | integer | 17 | 0 |

#### `fema-aid-gap-by-disaster.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `disaster_number` | integer | 1439 | 0 |
| `state` | text | TX | 0 |
| `declaration_date` | text | 2002-11-05 | 0 |
| `incident_type` | text | Severe Storm | 0 |
| `declaration_title` | text | Severe Storms, Tornadoes and Flooding | 0 |
| `homeowner_registrations` | integer | 18065 | 0 |
| `inspected` | integer | 16228 | 0 |
| `inspected_with_damage` | integer | 14870 | 0 |
| `inspected_no_damage` | integer | 1358 | 0 |
| `damage_over_30000` | integer | 26 | 0 |
| `approved_for_ihp` | integer | 13710 | 0 |
| `approval_share` | decimal | 0.7589 | 0 |
| `ihp_approved_usd` | decimal | 38112195.02 | 0 |
| `repair_replace_usd` | decimal | 21453108.49 | 0 |
| `rental_usd` | decimal | 6674177.23 | 0 |
| `other_needs_usd` | decimal | 9967850.92 | 0 |
| `fema_recorded_damage_usd` | decimal | 43195345.95 | 0 |
| `max_grants` | integer | 3 | 0 |


## Cite

> Cite this Before Regret, “What FEMA Pays Homeowners: FEMA homeowner aid against FEMA-recorded damage, 2002–2026.” 25 November 2026. Analysis of FEMA OpenFEMA Housing Assistance Program Data (Owners) v2, refreshed 2026-11-25, for 627 major disasters and 2,952 counties. https://www.beforeregret.com/research/fema-aid-gap/ Data: every county (CSV) · every disaster by state (CSV) · figures (JSON). Questions and corrections: hello@beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
