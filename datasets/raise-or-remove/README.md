# FEMA-funded acquisition and elevation decisions on single-family homes, by state and ZIP code

From the Before Regret study **Raise or remove**: https://www.beforeregret.com/research/raise-or-remove/

Where FEMA-funded flood mitigation demolished single-family homes and where it raised them instead.

## Data at a glance (from the study page)

- **Unit of analysis:** State and ZIP code
- **Geography key:** State; five-digit ZIP code
- **Period:** Grant fiscal years 1996 to 2025
- **Source data:** FEMA OpenFEMA, Hazard Mitigation Assistance Mitigated Properties
- **Method:** Single-family records in FEMA’s Hazard Mitigation Assistance Mitigated Properties file where the action was acquisition and demolition or elevation, counted by state, ZIP code and grant fiscal year.
- **Files:** raise-or-remove-states.csv · raise-or-remove-zips.csv · raise-or-remove-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/raise-or-remove-states.csv` | 25 rows | 764 bytes | `cbde28ef49f0511a` |
| `data/raise-or-remove-zips.csv` | 1,461 rows | 60,079 bytes | `e720c6d9b1a295b0` |
| `data/raise-or-remove-figures.json` | JSON | 6,601 bytes | `faf307f514e36993` |

## Data dates recorded in the JSON files

- `raise-or-remove-figures.json` → `generated`: 2026-09-08

## Sources

- FEMA OpenFEMA, Hazard Mitigation Assistance Mitigated Properties

Period covered (from the dataset record): 1996-01-01/2025-09-30

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `raise-or-remove-states.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `state` | text | Louisiana | 0 |
| `decisions` | integer | 4342 | 0 |
| `demolished` | integer | 981 | 0 |
| `raised` | integer | 3361 | 0 |
| `demolished_share` | decimal | 0.2259 | 0 |

#### `raise-or-remove-zips.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `zip` | code (keep leading zeros) | 77040 | 0 |
| `state` | text | Texas | 0 |
| `county` | text | Harris | 76 |
| `decisions` | integer | 279 | 0 |
| `demolished` | integer | 268 | 0 |
| `raised` | integer | 11 | 0 |
| `first_fy` | integer | 2001 | 0 |
| `last_fy` | integer | 2019 | 0 |


## Cite

> Cite this Before Regret, “Raise or remove: what the United States actually does with a flooded house.” Analysis of 32,779 FEMA-funded single-family acquisition and elevation decisions, fiscal 1996–2025. Data: state table (CSV) · ZIP table (CSV) · figures (JSON). Questions and corrections: hello@beforeregret.com

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
