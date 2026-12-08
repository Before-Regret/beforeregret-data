# NFIP flood insurance premiums against FEMA full-risk premiums, Florida single-family homes, by ZIP code and county

From the Before Regret study **Florida flood insurance: what owners pay now, and FEMA’s full-risk price**: https://www.beforeregret.com/research/florida-flood-premiums/

For each Florida ZIP code and county: what single-family homes pay for NFIP flood insurance now, FEMA's full-risk premium for the same policies, and how many are still below it.

## Data at a glance (from the study page)

- **Unit of analysis:** ZIP code and county (single-family NFIP policies)
- **Geography key:** 5-digit ZIP code; county name, state FL
- **Period:** Policies in force on 1 September 2026
- **Source data:** FEMA OpenFEMA, NFIP Policies, v3
- **Method:** Every Florida record in OpenFEMA NFIP Policies v3 in force on 1 September 2026, filtered to single-family homes insuring one unit with a recorded full-risk premium; medians and shares by ZIP code, county, foundation, rated zone, build era and CRS class; years to full risk are the fewest 18% yearly increases (42 U.S.C. 4015(e)) that close the gap.
- **Files:** florida-flood-premiums-by-zip.csv · florida-flood-premiums.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/florida-flood-premiums-by-zip.csv` | 836 rows | 58,574 bytes | `c52fd8708fb9dac0` |
| `data/florida-flood-premiums.json` | JSON | 476,918 bytes | `80616dbcf33105e6` |

## Data dates recorded in the JSON files

- `florida-flood-premiums.json` → `generated`: 2026-11-27
- `florida-flood-premiums.json` → `snapshot`: 2026-09-01

## Sources

- FEMA OpenFEMA, NFIP Policies, v3

Period covered (from the dataset record): 2026-09-01

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `florida-flood-premiums-by-zip.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `zip` | integer | 32003 | 0 |
| `county` | text | Clay County | 0 |
| `policies` | integer | 1270 | 0 |
| `medianPolicyCost` | integer | 1084 | 0 |
| `medianPremium` | integer | 858 | 0 |
| `medianFullRisk` | integer | 939 | 0 |
| `shareBelowFullRisk` | decimal | 46.3 | 0 |
| `medianGapBelow` | integer | 291 | 1 |
| `medianYearsToFullAt18` | integer | 2 | 1 |
| `shareTenPlusYears` | decimal | 0.2 | 0 |
| `shareHighRiskZone` | decimal | 23.5 | 0 |
| `shareLenderRequired` | decimal | 6.2 | 0 |
| `medianBuildingCoverage` | integer | 250000 | 0 |


## Cite

> Cite thisBefore Regret, “Florida flood insurance: what owners pay now, and FEMA’s full-risk price,” 27 November 2026, https://www.beforeregret.com/research/florida-flood-premiums/. Free to reuse under CC BY 4.0 with a link back. ZIP table: CSV, all figures: JSON.

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).

This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.
