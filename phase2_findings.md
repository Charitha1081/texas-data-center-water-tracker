# Phase 2 findings (2026-12-22)

Made from the CSV snapshots of the tracker sheet (sheet revision 27) by `phase2_analysis.ipynb`. Every number here is printed by that notebook. Source links and dates for each cell are in the sheet. Nothing is estimated.

## What is known and what is missing (16 sites)
- Counties: 16 of 16 filled, but 11 sites are marked unverified. Five (Google Midlothian, Google Red Oak, QTS Fort Worth, Galaxy Helios, Riot Rockdale) are verified.
- Water use amount: 6 of 16 sites have one. 10 have none (QTS, Meta Fort Worth, Meta El Paso, Nexus Hubbard, Matador, Galaxy Helios, Abilene, Riot Rockdale, IREN Childress, Duos Lubbock).
- Only the 4 Google amounts are checked against a primary document (Google's 2025 environmental report, p. 97). Core Scientific's figure is a range with no named source. Bitdeer's is "more than 300 million gallons" from one Texas Tribune article (2026-09-14).
- Cooling type: 10 of 16 filled, all from company statements. Water source: 9 of 16. Site size (MW): 8 of 16, and the numbers mean different things (planned maximum, one building, grid capacity), so they are not comparable.
- Permitted or planned water (not actual use): 3 sites (Meta El Paso, Nexus, Matador), all second-hand through Public Citizen.

## Withdrawn vs consumed (Google only)
- Four Google sites together withdrew 333.6 million gallons in 2025 and consumed 271.0 million gallons, so about 81.2 percent was consumed and 62.6 million went back.
- Midlothian (263.6 withdrawn, 220.2 consumed, 83.5 percent) and Red Oak (67.0 and 50.4, 75.2 percent) are 99.1 percent of the four-site withdrawal. Wilmer (2.6 and 0.3) and Pflugerville (0.4 and 0.1) are small.
- This is Google's own report. No other site gives both numbers, so no other site can be compared this way. The Wilmer and Pflugerville rows are unverified (county and site tie, see the sheet notes).

## Drought in each site's county (US Drought Monitor, week 2026-12-15 to 2026-12-21)
- All 16 sites matched a county. 13 counties are covered.
- 12 of the 13 counties have at least some area in moderate drought or worse. Only El Paso County (Meta El Paso) has none.
- Counties with some area in severe drought (D2) or worse: Dallas 98.3 percent (Google Wilmer), Ellis 42.4 percent (Google Midlothian, Red Oak), Tarrant 26.8 (QTS, Meta Fort Worth), Milam 14.0 (Bitdeer, Riot), Denton 3.2 (Core Scientific), Childress 0.9 (IREN). Dallas and Ellis also have a little extreme drought (D3: 2.87 and 6.76 percent).
- The two sites with the biggest reported withdrawal (Google Midlothian and Red Oak) are both in Ellis County, which has 42.4 percent of its area in D2 or worse. That is a county average. It does not say where the water for those sites comes from.
- Over 12 weeks (from the week of 2026-09-29), the share of area in moderate drought or worse fell in 10 of the 13 counties: by more than 37 points in 7 of them (for example Lubbock from 100 to 16.8 percent), by 18.9 in El Paso, and barely in Tarrant (98.2 now) and Dickens (99.8 now). Ellis, Dallas and Milam stayed at 100 percent.

## Lead list and State tax list
- Leads: 59 rows. Statuses as typed in the sheet: Under construction 27, Announced 13, Proposed 10, Operating 4, Operational 4, Withdrawn 1. "Operating" and "Operational" mean the same, so 8 are operating once merged. Only 4 of the 59 leads have any water statement, and 8 have a builder check note.
- State tax list: 205 rows (71 qualifying, 134 large), 201 different names. Registrations only. No county, no water.

## Limits
- Drought numbers are one county average for one week. They say nothing about how much water a site draws, or how much its city or aquifer has left.
- The water amounts are different kinds (a 2025 withdrawal, a range, a "more than" news figure), so they are not ranked and not added into a state total. The ERCOT report (2026-12-10) gives anonymized state totals only and was not used for any site.
- Six rows hold an amount; ten hold nothing. A blank means no source was found, not zero.

## Still not done
- Charts and a map (Phase 3).
- Google Pflugerville's county and its tie to Google are not verified.
- Most leads are unverified.
