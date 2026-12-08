# High-hazard-potential dams by county, with condition ratings

From the Before Regret study **High-Hazard Dams by County**: https://www.beforeregret.com/research/high-hazard-dams/

Every county with a high-hazard-potential dam, with the inventory’s condition ratings and emergency-plan status.

## Data at a glance (from the study page)

- **Unit of analysis:** County
- **Geography key:** County name and state (no FIPS column)
- **Period:** National Inventory of Dams, updated 28 August 2026
- **Source data:** US Army Corps of Engineers, National Inventory of Dams
- **Method:** Counts of dams with High hazard potential classification in the US Army Corps of Engineers National Inventory of Dams, by county, with condition assessment (Poor or Unsatisfactory) and emergency action plan status (explicit No).
- **Files:** high-hazard-dams-by-county.csv · dams-high-hazard.json
- **Licence:** CC BY 4.0, free to reuse with credit to Before Regret

## Files

| File | Size | Bytes | SHA-256 (first 16) |
|---|---|---|---|
| `data/high-hazard-dams-by-county.csv` | 2,274 rows | 48,805 bytes | `c855f485b539052b` |
| `data/dams-high-hazard.json` | JSON | 65,465 bytes | `151ceac6b8abb12c` |

Charts from the study page, as published: `charts/high-hazard-dams-exhibit-1.png`, `charts/high-hazard-dams-exhibit-1.svg`, `charts/high-hazard-dams-exhibit-2.png`, `charts/high-hazard-dams-exhibit-2.svg`.

## Before you quote the files (from the study page)

The full county table, 2,274 rows, one per US county with at least one dam classified high hazard potential. The same numbers as the lookup above.

If you total the county file it comes to 16,931 high-hazard dams, not the 17,049 quoted above, and that difference is in the records rather than in the arithmetic: 37 of them are not placed in one of the 50 states, and a further 81 carry no county. Every national figure on this page counts all 17,049. The 636 dams rated poor or unsatisfactory with no emergency action plan appear as 635 in the county file for the same reason.


## Data dates recorded in the JSON files

- `dams-high-hazard.json` → `generatedAt`: 2026-09-01T15:50:43.559Z
- `dams-high-hazard.json` → `nidUpdated`: 2026-08-28

## Sources

- US Army Corps of Engineers, National Inventory of Dams

Period covered (from the dataset record): 2025-01-01/2025-12-31

## Columns

Types and blank counts are computed from the files. For what each column measures, see the study page and its methods section.

#### `high-hazard-dams-by-county.csv`

| Column | Type | First value | Blank cells |
|---|---|---|---|
| `county` | text | Doña Ana | 0 |
| `state` | text | NM | 0 |
| `high_hazard_dams` | integer | 41 | 0 |
| `condition_poor_or_unsatisfactory` | integer | 38 | 0 |
| `no_emergency_action_plan_on_file` | integer | 32 | 0 |
| `both_poor_condition_and_no_plan` | integer | 30 | 0 |
| `condition_not_rated` | integer | 0 | 0 |


## Cite

> Before Regret (2026). High-Hazard Dams by County: condition assessments and emergency action plan status as recorded in the National Inventory of Dams. https://www.beforeregret.com/research/high-hazard-dams/

Licence: CC BY 4.0. Free to reuse with credit to Before Regret.
