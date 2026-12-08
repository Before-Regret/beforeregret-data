# NFIP flood claims paid outside mapped high-risk flood zones, by county

From the Before Regret study **Outside the Zone**: https://www.beforeregret.com/research/outside-the-zone/

How many National Flood Insurance Program claims, and how many dollars, were paid on buildings rated outside the high-risk flood zone, by county.

## Data at a glance (from the study page)

- **Unit of analysis:** County (counties with at least 25 classifiable claims)
- **Geography key:** County name and state (no FIPS column)
- **Period:** Claims from the 1970s to 2026
- **Source data:** FEMA OpenFEMA, FimaNfipClaims; FEMA OpenFEMA, NfipResidentialPenetrationRates
- **Method:** Every FEMA NFIP claim classified by the flood zone its policy was rated in (A and V zones inside the Special Flood Hazard Area; B, C and X outside); zone D and missing zones reported separately and excluded from shares.
- **Files:** outside-the-zone-by-county.csv · flood-outside-zone.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/outside-the-zone-by-county.csv` | 1,921 rows | 60,196 bytes | `38ba3591289627c9` |
| `data/flood-outside-zone.json` | JSON | 78,178 bytes | `a15bddf2657eb4df` |

Charts from the study page, as published: `charts/outside-the-zone-exhibit-1.png`, `charts/outside-the-zone-exhibit-1.svg`, `charts/outside-the-zone-exhibit-2.png`, `charts/outside-the-zone-exhibit-2.svg`.

## Before you quote the files (from the study page)

The full county table, 1,921 rows, one per US county with a classifiable claims history. The same numbers as the lookup above.

Three things to know before you quote the file. The county rows total 2,487,348 classifiable claims rather than the 2,578,413 counted nationally, because not every claim on record carries a county that can be matched; the national and state figures on this page are not built up from the county table. The take-up column is blank for 166 counties rather than zero — blank means no rate is published for that county, including the 39 where the computed rate exceeded 100%, which the source attributes to structure-count errors, and reading a blank as a zero would invert what it means.

And six names appear twice, because they are genuinely two places: Baltimore MD, St. Louis MO, and Fairfax, Richmond, Franklin and Roanoke in Virginia each exist as both an independent city and a separate county. The two rows are different jurisdictions with different claims histories. The file does not say which is which, so if you are writing about one of those six, check the count against the source before you publish rather than picking a row.


## Data dates recorded in the JSON files

- `flood-outside-zone.json` → `generatedAt`: 2026-09-01T07:26:13.471Z
- `flood-outside-zone.json` → `claimsThrough`: 2026-06-01
- `flood-outside-zone.json` → `penetrationAsOf`: 2026-11-18

## Sources

- FEMA OpenFEMA, FimaNfipClaims
- FEMA OpenFEMA, NfipResidentialPenetrationRates

Period covered (from the dataset record): 1978-01-01/2026-06-01

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `outside-the-zone-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `county` | text | Doniphan | 0 |
| `state` | text | KS | 0 |
| `classifiable_claims` | integer | 95 | 0 |
| `pct_of_claims_paid_outside_mapped_zone` | decimal | 100 | 0 |
| `paid_on_out_of_zone_claims_usd` | integer | 852506 | 0 |
| `takeup_rate_inside_mapped_zone_pct` | decimal | 2.7 | 166 |


## Cite

> Before Regret (2026). Outside the Zone: how much of America’s flood insurance is paid outside the flood zone. https://www.beforeregret.com/research/outside-the-zone/

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.

## Notices

This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
