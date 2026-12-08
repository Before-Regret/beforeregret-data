# NFIP flood insurance take-up rates by county

From the Before Regret study **Risk Without Cover**: https://www.beforeregret.com/research/risk-without-cover/

The share of homes inside FEMA-mapped flood zones that carry National Flood Insurance Program policies, county by county.

## Data at a glance (from the study page)

- **Unit of analysis:** County
- **Geography key:** County name and state (no FIPS column)
- **Period:** Policies in force as of 18 November 2026
- **Source data:** FEMA OpenFEMA, NfipResidentialPenetrationRates; FEMA National Risk Index, county table
- **Method:** NFIP residential contracts in force inside the Special Flood Hazard Area divided by residential structures there, per county, set against FEMA National Risk Index inland and coastal flood expected annual building loss per dollar of exposure; counties with more policies than structures are dropped as denominator errors.
- **Files:** flood-takeup-by-county.csv · flood-takeup.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/flood-takeup-by-county.csv` | 2,502 rows | 69,368 bytes | `f688638b4916a2fa` |
| `data/flood-takeup.json` | JSON | 87,706 bytes | `c7f1c29f4343c7c9` |

Charts from the study page, as published: `charts/risk-without-cover-exhibit-1.png`, `charts/risk-without-cover-exhibit-1.svg`, `charts/risk-without-cover-exhibit-2.png`, `charts/risk-without-cover-exhibit-2.svg`.

## Before you quote the files (from the study page)

Flood insurance take-up for 2,502 counties: how many homes sit inside a mapped flood zone, how many NFIP policies are in force, and the resulting rate.

The take-up column counts NFIP policies only. Private flood insurance has grown and is not in this file, so true coverage is higher than these numbers by an amount the data cannot measure. Read a low figure as "NFIP coverage is low here", not as "these homes are uninsured".


## Data dates recorded in the JSON files

- `flood-takeup.json` → `asOf`: 2026-11-18

## Sources

- FEMA OpenFEMA, NfipResidentialPenetrationRates
- FEMA National Risk Index, county table

Period covered (from the dataset record): 2026-11-18

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `flood-takeup-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `county` | text | Anchorage | 0 |
| `state` | text | AK | 0 |
| `nfip_takeup_rate_inside_mapped_zone_pct` | decimal | 49.4 | 0 |
| `nfip_policies_in_force` | integer | 155 | 0 |
| `homes_inside_mapped_zone` | integer | 314 | 0 |
| `modelled_flood_risk_index` | decimal | 0 | 0 |


## Cite

> Before Regret, “Risk Without Cover: in the typical US county, fewer than one in six homes in a mapped flood zone carries flood insurance, and take-up does not track flood risk.” Analysis of FEMA OpenFEMA NfipResidentialPenetrationRates and the FEMA National Risk Index, covering 2,502 counties and 4,140,500 flood-zone homes. beforeregret.com/research/risk-without-cover/

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
