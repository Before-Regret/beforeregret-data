# Before Regret open data

County, state and ZIP-code datasets behind the research studies published at
[beforeregret.com/research](https://www.beforeregret.com/research/): flood insurance claims and
take-up, FEMA homeowner aid, high-hazard dams, housing age, residential building permits, the
building codes new homes are permitted under, mortgage denials that cite the property, and Florida
flood insurance premiums.

Every file here is a copy of a file the study page publishes, downloaded from the live site by
[`tools/build_from_live.py`](tools/build_from_live.py). Each dataset's README repeats the study
page's own "Data at a glance" card, its notes on reading the files, its sources and its citation,
and adds a column summary computed from the files. Where this repository and a study page ever
disagree, the study page is the reference.

**Start here:** [`datasets/INDEX.md`](datasets/INDEX.md) lists the 13 datasets and the 14 studies they
support.

## Layout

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

Cite the study page you used. Each dataset README carries the study's own citation. For the
collection as a whole, see [`CITATION.cff`](CITATION.cff).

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
