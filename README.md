# Texas Data Center Water Tracker

What is publicly known, and what is still missing, about water use at data centers in Texas.

Big data centers run computers day and night, and those computers get hot. Many are cooled with water, and some of that water evaporates. In some places it can come from the same sources a town uses for homes. I wanted to know how much water each data center uses, where it comes from, and whether the companies publish plans for the future. This project collects what the public sources say and shows where the gaps are.

Snapshot date: 2026-12-22.

## What I found

- 16 sites are tracked. Only 6 have any water amount. 10 have none.
- Of the 6 amounts, 4 are checked against a primary document (Google's 2025 environmental report). One is a range with no named source. One is "more than 300 million gallons" from a single news article.
- Because the amounts are different kinds of numbers, the project does not rank sites by water use and does not add them into a state total.
- Google is the only company that reports both water taken in and water used up. Across its four Texas sites it withdrew 333.6 million gallons in 2025 and consumed 271.0 million gallons (81.2 percent).
- 12 of the 13 counties that hold a tracked site have some area in drought this week (US Drought Monitor, week of 2026-12-15). A county average does not say where a site gets its water.

Details and every number's source are in `phase2_findings.md` and the table on the web page.

## How to read the data

- Every value has a source link and a date checked.
- A blank means no source was found. It does not mean zero.
- **verified** means every filled key value (county, and the water amount if there is one) comes from a primary source I opened: a government record or the company's own page or report. **unverified** means at least one rests on a news article, a directory page or a second-hand source. Only 5 of 16 rows are verified.
- Water taken in (withdrawal), water sent back (discharge) and water used up (consumption) are different. Consumption is withdrawal minus discharge.
- Permitted or planned water is not actual use.
- The map places sites by county. The data holds no site coordinates, and I did not make any up.

## Files

| File | What it is |
|---|---|
| `index.html` | The web page (table, charts, map). Needs the `charts` folder next to it. |
| `data_centers.csv` | The 16 sites, with sources, dates, status and gaps |
| `drought_by_county.csv` | Latest-week drought for the 13 counties |
| `drought_weekly_long.csv` | 12 weeks of drought for each county |
| `leads_to_check.csv` | 59 more possible sites, mostly unchecked |
| `state_tax_list.csv` | State list of data centers that applied for a tax break (registrations only, no water data) |
| `phase2_analysis.ipynb` | The analysis in pandas |
| `phase2_findings.md` | Written summary of the analysis |
| `make_charts.py` | Makes the five charts in `charts/` |
| `build_page.py` | Builds `index.html` from the CSV files |
| `texas_counties.geojson` | Texas county outlines used for the map |

## Run it yourself

```
pip install pandas matplotlib
python make_charts.py
python build_page.py
```

Then open `index.html`. The notebook needs `jupyter`.

## Sources

- Google 2026 Environmental Report, page 97 (2025 data)
- US Drought Monitor county statistics, https://droughtmonitor.unl.edu (retrieved 2026-12-22)
- County outlines: plotly/datasets `geojson-counties-fips.json` (US Census based)
- Texas Department of Licensing and Regulation building records, company pages and news articles for the individual rows. The link and date for each are in `data_centers.csv`.

## Limits

This is a hand-collected snapshot, not a complete list of Texas data centers. Figures can change after the dates shown. Most leads are unchecked. Google's Pflugerville row is unverified because its county and its link to Google rest on weaker sources.

Built by Charitha Ande, MS Data Science, University of North Texas.
