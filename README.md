# Before Regret open data

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24966825.svg)](https://doi.org/10.5281/zenodo.24966825)

**Free, ready-to-cite US datasets on flood insurance, disaster aid, dams, housing age, building permits and
mortgage denials, by county, state and ZIP code.** 13 datasets in CSV and JSON, built from public data
published by FEMA, the U.S. Census Bureau, NOAA, the US Army Corps of Engineers and the FFIEC, and
released under CC BY 4.0.

Each dataset is the data behind a published Before Regret study at
[beforeregret.com/research](https://www.beforeregret.com/research/), so every file comes with the study
that explains it, its method notes, its sources and a citation.

## What's inside

| Dataset | What it measures | Geography | Period | Built from |
|---|---|---|---|---|
| [`outside-the-zone`](datasets/outside-the-zone/) | NFIP flood claims paid outside mapped high-risk flood zones | County | 1978 to June 2026 | FEMA NFIP claims; NFIP take-up rates |
| [`risk-without-cover`](datasets/risk-without-cover/) | Flood insurance take-up rates set against flood risk | County | Snapshot of 18 Nov 2026 | FEMA NFIP take-up rates; FEMA National Risk Index |
| [`florida-flood-premiums`](datasets/florida-flood-premiums/) | What Florida single-family owners pay for NFIP flood insurance against FEMA's full-risk premium | ZIP code and county | Policies as of 1 Sep 2026 | FEMA NFIP policies |
| [`florida-flood-declaration`](datasets/florida-flood-declaration/) | Flood claims, flood insurance take-up and FEMA homeowner aid in the seven counties of disaster DR-4956-FL | County | See dataset README | FEMA OpenFEMA (4 tables) |
| [`fema-aid-gap`](datasets/fema-aid-gap/) | FEMA homeowner aid against FEMA-recorded damage | County; disaster by state | Nov 2002 to Oct 2026 | FEMA Individuals and Households Program; disaster declarations |
| [`raise-or-remove`](datasets/raise-or-remove/) | FEMA-funded buyouts (acquisition) and elevations of single-family homes | State and ZIP code | 1996 to Sep 2025 | FEMA Hazard Mitigation Assistance |
| [`risk-without-price`](datasets/risk-without-price/) | Homeowners insurance cost against natural hazard risk | State and county | 2020 to 2024 | Census ACS; FEMA National Risk Index |
| [`storm-and-premium`](datasets/storm-and-premium/) | Storm frequency, housing age and reported insurance cost | 100 most populous counties | 2015 to 2024 | NOAA Storm Events; Census ACS |
| [`high-hazard-dams`](datasets/high-hazard-dams/) | High-hazard-potential dams and their condition ratings | County | 2025 | US Army Corps of Engineers, National Inventory of Dams |
| [`oldest-housing`](datasets/oldest-housing/) | Homes built before 1940 | County (50 states and DC) | ACS 2020 to 2024 | Census ACS table B25034 |
| [`built-to-code`](datasets/built-to-code/) | Which building code new homes were permitted under | County and permit office | 2025 | Census Building Permits Survey; FEMA BCAT |
| [`permit-pulse`](datasets/permit-pulse/) | New residential building permits, single-family and multifamily | County | Jan 2025 to Oct 2026 | Census Building Permits Survey |
| [`mortgage-denied-collateral`](datasets/mortgage-denied-collateral/) | Home-purchase mortgage denials that cite the property (collateral) | County and state | 2025 | FFIEC HMDA |

Full list with the study titles: [`datasets/INDEX.md`](datasets/INDEX.md).

## Why use it

- **Ready to analyse.** Tidy CSV files, plus a JSON file for each dataset. Each dataset README lists
  every CSV column with its type, a first value and its blank count, and flags code columns (FIPS, ZIP)
  that must keep their leading zeros.
- **Checkable.** Every data file is a byte-for-byte copy of the file on the study page, with a SHA-256
  checksum, so you can confirm you have the published version.
- **Documented.** Each README repeats the study page's own data card, sources and citation, and links to
  the study, where the method is explained in full.
- **Free to reuse.** CC BY 4.0: use it in papers, reports, journalism or products, including
  commercially, with credit to Before Regret.

## Who it's for

Researchers, students, journalists, planners, insurers' and lenders' analysts, and anyone who needs
county or ZIP-level US housing and hazard figures without assembling them from the federal sources.

## Layout

Every file here was downloaded from the live site by
[`tools/build_from_live.py`](tools/build_from_live.py). Where this repository and a study page ever
disagree, the study page is the reference.

```
datasets/<name>/README.md   what the data is, from the study page, plus a column summary
datasets/<name>/data/       the CSV and JSON files, byte-for-byte as published on the site
datasets/<name>/charts/     the study's charts as PNG and SVG, where the page publishes them
tools/build_from_live.py    rebuilds datasets/ from the live site (Python 3 standard library)
```

Each dataset README lists a SHA-256 for every data file, so a copy can be checked against the
version on the site.

## Licence

The data, charts and documentation are released under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Reuse them freely, including
commercially, with credit to Before Regret and a link to the study page where you can.

The underlying public sources (FEMA, the U.S. Census Bureau, NOAA, the U.S. Army Corps of Engineers,
the FFIEC) are not endorsed by, and do not endorse, these analyses.

## How to cite

Cite the study page you used; each dataset README carries the study's own citation. To cite the
collection itself:

> Before Regret (2026). *Before Regret Open Data: US County and ZIP-Code Datasets on Flood Insurance,
> FEMA Disaster Aid, Dams, Housing Age, Building Permits and Mortgage Denials* (Version v2026.12.08)
> [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24966826

DOI for this version: [10.5281/zenodo.24966826](https://doi.org/10.5281/zenodo.24966826).
DOI for all versions, which always points to the latest:
[10.5281/zenodo.24966825](https://doi.org/10.5281/zenodo.24966825). See also [`CITATION.cff`](CITATION.cff).

## Notices

Datasets built from FEMA's OpenFEMA API:

> This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by
> FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these
> data after the data have been retrieved from the Agency's website(s).

Datasets built with the Census Bureau Data API:

> This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.

Each dataset README says which of these applies to it.

## Corrections

Found an error? Email hello@beforeregret.com. Corrections are made on the study page first, and
this repository is then rebuilt from it.
