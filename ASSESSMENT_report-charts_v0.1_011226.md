# Report charts: chart-type assessment (layout D v0.1)

**Date:** 01.12.2026 · **Status:** Recommendation, for Jeff's review · **Skeleton:** `report-skeleton_v0.1_011226.html` (built by `build_skeleton.py` from `overview-data_v0.1_271126.json` and `file-manifest.csv`)

Each chart was checked for three things: whether it is easy to read, what simple switch shows another side of the data, and whether 3D adds anything. Per Jeff (01.12.2026), the charts after the hero need only simple switches, with 3D only where it adds value.

| Ch | Layout D v0.1 | Recommendation | Switches | 3D | Why |
|---|---|---|---|---|---|
| Hero | Mosaic of 179 squares | Hero 01 v0.4 (chart-lab 01) | as agreed in chart-lab 01 | Core | Tracked in `01-hero-outcome/OPEN-POINTS_hero-01.md` |
| 01 | 3-stage Sankey: area → family → fix status | 2-stage flow → fix status | Split by API group / review area / product; Flow or 100% bars | No | The middle column caused ~60 crossing bands; family is covered by 02 |
| 02 | Treemap: 17 problem types in 5 families | Ranked bars split by severity, running share, top 3 marked | Problem types (17) / families (5) | No | Treemap areas are hard to compare and labels were cut off |
| 03 | Marimekko: area × severity share | Stacked columns | Split by API group / area / product; Count or Share; Flat or 3D | Optional | Marimekko needs explaining; small areas were unreadable |
| 04 | Mirrored bars CC vs D&O + difference squares | Kept; squares now marked by review area | Family / problem type | No | Already the clearest product comparison |
| 05 | Horizontal waterfall 186 → 124 | Kept | – | No | Reads as a sentence |
| 06 | Progress bar showing only "closed" | 100% bar with every outcome | – | No | The old bar hid what the remainder is made of |
| 07 | Table only | Severity bars: counted today vs pending (AS STATED), plus the table | – | No | Shows the coming Blocking ratings without adding unreconciled numbers to the 179 |

## Points for Jeff

| # | Question |
|---|---|
| RC-1 | Accept each recommendation (or keep the D chart) |
| RC-2 | Chapter 01: default to Flow or to 100% bars? |
| RC-3 | Chapter 03: is the optional 3D column view wanted, or should Flat be the only view? |
| RC-4 | Report theme: light page with the dark hero (as in the skeleton), or dark throughout (OP-H3)? |
| RC-5 | Chapter 07 counts the pending reports AS STATED (70 findings: 4 Blocking, 19 High, 30 Medium, 17 Low). These are shown beside the 179, never added to them: 6 of R13 are already in W3, and R11 has not been checked against ABS pass 2 |
