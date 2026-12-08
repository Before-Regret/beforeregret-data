# Flood claims, flood insurance take-up and FEMA homeowner aid for the counties in FEMA declaration DR-4956-FL

From the Before Regret study **The flood-zone line in Florida’s newest disaster counties**: https://www.beforeregret.com/research/florida-flood-declaration/

For each county in Florida's November 2026 flood declaration: the share of past flood claims outside the mapped high-risk zone, flood insurance take-up inside it, and past FEMA aid to homeowners.

## Data at a glance (from the study page)

- **Unit of analysis:** County (seven Florida counties)
- **Geography key:** County name, state FL
- **Period:** NFIP claims 1970s to June 2026; take-up as of August 2026; FEMA aid for disasters declared 2002 to October 2026
- **Source data:** FEMA OpenFEMA, Disaster Declarations Summaries, v2; FEMA OpenFEMA, FIMA NFIP Redacted Claims; FEMA OpenFEMA, NFIP Residential Penetration Rates; FEMA OpenFEMA, Individuals and Households Program - Housing Assistance Program Data - Owners, v2
- **Method:** The seven counties in FEMA declaration DR-4956-FL (read from Disaster Declarations Summaries) looked up in three earlier Before Regret analyses: NFIP claims by rated flood zone, NFIP residential penetration rates, and FEMA Housing Assistance for owners; compared with Florida statewide.
- **Files:** florida-flood-declaration-by-county.csv · florida-flood-declaration-figures.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/florida-flood-declaration-by-county.csv` | 7 rows | 896 bytes | `a3db70e1ee963db6` |
| `data/florida-flood-declaration-figures.json` | JSON | 5,912 bytes | `322a63962ff72a43` |

## Data dates recorded in the JSON files

- `florida-flood-declaration-figures.json` → `generated`: 2026-12-03

## Sources

- FEMA OpenFEMA, Disaster Declarations Summaries, v2
- FEMA OpenFEMA, FIMA NFIP Redacted Claims
- FEMA OpenFEMA, NFIP Residential Penetration Rates
- FEMA OpenFEMA, Individuals and Households Program - Housing Assistance Program Data - Owners, v2

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `florida-flood-declaration-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `county` | text | Brevard | 0 |
| `state` | text | FL | 0 |
| `household_aid_declared_dr4956` | true/false | true | 0 |
| `classifiable_nfip_claims` | integer | 5667 | 0 |
| `pct_claims_outside_mapped_zone` | decimal | 61 | 0 |
| `paid_on_out_of_zone_claims_usd` | integer | 39854838 | 0 |
| `florida_rank_out_of_zone_share` | integer | 1 | 2 |
| `nfip_takeup_inside_mapped_zone_pct` | decimal | 53.3 | 0 |
| `nfip_policies_inside_zone` | integer | 7915 | 0 |
| `homes_inside_mapped_zone` | integer | 14839 | 0 |
| `fema_owner_registrations_since_2002` | integer | 131796 | 0 |
| `fema_owner_approved` | integer | 48340 | 0 |
| `fema_owner_aid_usd` | integer | 85860696 | 0 |
| `fema_aid_per_approved_usd` | integer | 1776 | 0 |


## Cite

> Embed the county lookupFree to use, no tracking, no attribution required beyond the credit line it carries. <iframe src="https://www.beforeregret.com/research/florida-flood-declaration/embed/" width="100%" height="420" style="border:1px solid #e5e0d8" title="Flood claims outside the flood zone, DR-4956-FL counties" loading="lazy"></iframe> It posts its own height to the parent page as beforeRegretEmbedHeight.

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
