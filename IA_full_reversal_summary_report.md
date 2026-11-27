# Iowa 2026 Full Reversal: Written Report

> **\*All 2026 figures are UNOFFICIAL.** Iowa Secretary of State (SOS) election-results site, election 127077, version 387428 (downloaded Nov 27, 2026, 11:04 AM CT; county counts identical to version 387276). All 99 counties show a certified county canvass on the SOS site, but the state canvass has not been completed, so numbers can still change. Registration: SOS monthly voter registration totals by county, Nov 1, 2026 (active + inactive). **Treating the removed votes as injected votes is the analyst's hypothesis.** The arithmetic measures a pattern. It cannot test cause, and nothing here is proof of wrongdoing.

## Summary

The analyst applied the full reversal (each county's residual from Iowa's line **plus** Iowa's offset, converted to votes, summed across all 99 counties, and removed from the Democratic candidate) to all seven 2026 Iowa statewide races. Under this equation **4 races flip from Democratic to Republican** (U.S. Senate, Governor, Auditor of State, Attorney General); the other three were already Republican wins and their margins widen.

**Iowa's constant.** Governor (the locked Iowa equation): **S = 33.49 × (D/100) + 16.14** (4 decimals: m = 33.4902, b = 16.1401; R² = 0.313; n = 99). Re-derived from the raw SOS files in two independent passes. Iowa's offset is **16.14 points** for the Governor race; each other race's offset is listed below.

## Race by race

- **U.S. Senate** (Josh Turek vs Ashley Hinson): actual D +57,337\*; 153,467 votes removed; injection off R +249,597. **Flips D → R.** Line: G = 33.6537(D/100) + 10.3022.
- **Governor** (Rob Sand and Dave Muhlbauer vs Zach Lahn and Derek Wulf): actual D +151,545\*; 225,074 votes removed; injection off R +298,603. **Flips D → R.** Line: G = 33.4902(D/100) + 16.1401.
- **Secretary of State** (Ryan Peterman vs Paul D. Pate): actual R +84,654\*; 99,977 votes removed; injection off R +284,608. No flip (R already won). Line: G = 31.8662(D/100) + 6.7733.
- **Auditor of State** (Taylor Wettach vs Chris Cournoyer): actual D +7,869\*; 122,417 votes removed; injection off R +236,965. **Flips D → R.** Line: G = 36.4519(D/100) + 8.5341.
- **Treasurer of State** (John Norwood vs Roby Smith): actual R +7,822\*; 126,248 votes removed; injection off R +260,318. No flip (R already won). Line: G = 32.7653(D/100) + 8.8380.
- **Secretary of Agriculture** (Chris Jones vs Mike Naig): actual R +71,367\*; 73,422 votes removed; injection off R +218,211. No flip (R already won). Line: G = 39.5086(D/100) + 4.5730.
- **Attorney General** (Nate Willems vs Brenna Bird): actual D +25,087\*; 138,502 votes removed; injection off R +251,917. **Flips D → R.** Line: G = 36.0490(D/100) + 9.4773.

| Race | Democrat (D) | Republican (R) | Actual margin* | Votes removed (99 counties) | Margin, injection off | Result |
|---|---|---|---|---|---|---|
| [U.S. Senate](docs/Full-Reversal-Senate-Counties.md) | Josh Turek | Ashley Hinson | D +57,337 (+4.21 pts) | 153,467 | R +249,597 (-18.31 pts) | **Flips D → R** (swing 306,934) |
| [Governor](docs/Full-Reversal-Governor-Counties.md) | Rob Sand and Dave Muhlbauer | Zach Lahn and Derek Wulf | D +151,545 (+11.07 pts) | 225,074 | R +298,603 (-21.81 pts) | **Flips D → R** (swing 450,148) |
| [Secretary of State](docs/Full-Reversal-Secretary-of-State-Counties.md) | Ryan Peterman | Paul D. Pate | R +84,654 (-6.31 pts) | 99,977 | R +284,608 (-21.21 pts) | R already won; R margin widens |
| [Auditor of State](docs/Full-Reversal-Auditor-of-State-Counties.md) | Taylor Wettach | Chris Cournoyer | D +7,869 (+0.59 pts) | 122,417 | R +236,965 (-17.81 pts) | **Flips D → R** (swing 244,834) |
| [Treasurer of State](docs/Full-Reversal-Treasurer-of-State-Counties.md) | John Norwood | Roby Smith | R +7,822 (-0.59 pts) | 126,248 | R +260,318 (-19.65 pts) | R already won; R margin widens |
| [Secretary of Agriculture](docs/Full-Reversal-Secretary-of-Agriculture-Counties.md) | Chris Jones | Mike Naig | R +71,367 (-5.35 pts) | 73,422 | R +218,211 (-16.35 pts) | R already won; R margin widens |
| [Attorney General](docs/Full-Reversal-Attorney-General-Counties.md) | Nate Willems | Brenna Bird | D +25,087 (+1.87 pts) | 138,502 | R +251,917 (-18.76 pts) | **Flips D → R** (swing 277,004) |

## Lines and offsets

| Race | Multiplier m | Offset b | R² | Removal from offset | Removal from county residuals | Offset share | Counties zeroed |
|---|---|---|---|---|---|---|---|
| U.S. Senate | 33.6537 | 10.3022 | 0.362 | 142,429 | 11,038 | 92.8% | 0 (none) |
| Governor | 33.4902 | 16.1401 | 0.313 | 223,139 | 1,940 | 99.1% | 0 (none) |
| Secretary of State | 31.8662 | 6.7733 | 0.340 | 93,365 | 6,614 | 93.4% | 1 (Palo Alto) |
| Auditor of State | 36.4519 | 8.5341 | 0.385 | 117,636 | 4,781 | 96.1% | 1 (Palo Alto) |
| Treasurer of State | 32.7653 | 8.8380 | 0.365 | 121,825 | 4,421 | 96.5% | 1 (Palo Alto) |
| Secretary of Agriculture | 39.5086 | 4.5730 | 0.382 | 61,542 | 11,878 | 83.8% | 8 (Jackson, Kossuth, Chickasaw, Keokuk, Palo Alto, Decatur, Pocahontas, Audubon) |
| Attorney General | 36.0490 | 9.4773 | 0.350 | 130,637 | 7,864 | 94.3% | 1 (Palo Alto) |

## Top ten counties (votes removed, hypothesis)

| Rank | U.S. Senate | Governor | Secretary of State | Auditor of State | Treasurer of State | Secretary of Agriculture | Attorney General |
|---|---|---|---|---|---|---|---|
| 1 | Polk 21,095 | Polk 32,277 | Polk 9,461 | Polk 13,658 | Polk 13,703 | Linn 7,173 | Polk 17,930 |
| 2 | Linn 14,024 | Linn 19,301 | Scott 9,097 | Linn 12,323 | Linn 12,092 | Scott 6,957 | Linn 13,700 |
| 3 | Scott 9,821 | Scott 12,660 | Linn 7,628 | Scott 7,761 | Scott 8,123 | Dallas 5,867 | Scott 9,058 |
| 4 | Dallas 9,472 | Dallas 12,473 | Johnson 6,474 | Dallas 7,434 | Dallas 7,818 | Polk 5,101 | Dallas 8,358 |
| 5 | Johnson 8,935 | Johnson 11,667 | Dallas 6,472 | Johnson 6,598 | Johnson 7,258 | Johnson 4,521 | Johnson 7,150 |
| 6 | Story 7,815 | Story 9,837 | Story 5,685 | Story 6,412 | Story 6,610 | Story 4,453 | Story 6,755 |
| 7 | Black Hawk 5,377 | Black Hawk 8,233 | Pottawattamie 3,826 | Black Hawk 4,441 | Black Hawk 4,502 | Pottawattamie 3,174 | Black Hawk 4,538 |
| 8 | Pottawattamie 4,732 | Pottawattamie 5,199 | Black Hawk 3,227 | Pottawattamie 3,484 | Pottawattamie 3,819 | Woodbury 2,155 | Pottawattamie 3,787 |
| 9 | Woodbury 3,768 | Warren 5,125 | Woodbury 3,017 | Woodbury 2,991 | Woodbury 3,255 | Black Hawk 2,008 | Woodbury 3,055 |
| 10 | Warren 3,313 | Woodbury 5,044 | Clinton 2,110 | Warren 2,526 | Warren 2,703 | Cerro Gordo 1,640 | Warren 2,908 |
| **Top-ten total** | **88,352** (57.6%) | **121,816** (54.1%) | **56,997** (57.0%) | **67,628** (55.2%) | **69,883** (55.4%) | **43,049** (58.6%) | **77,239** (55.8%) |
| Statewide | 153,467 | 225,074 | 99,977 | 122,417 | 126,248 | 73,422 | 138,502 |

## Method in brief

County-level measurement (S, D, G for each county), one least-squares line per race through all 99 counties, residual + offset per county (negatives zeroed), converted to votes on ballots cast, summed, and moved from the Democrat to the Republican. Full steps: [Methodology](docs/Methodology-What-the-Analyst-Did.md).

## Historical pattern and saturation (hypotheses)

The same equation fitted to 2018 and 2022 shows a level above registration in every cycle (full-reversal removal 176,616 in 2018, 30,023 in 2022, 225,074\* in 2026), with an unstable offset (+10.45, -0.95, +16.14\*) and a line that steepened every cycle. The CD3-style saturation theory was checked on Iowa: the *expansion* pattern (growth shifting toward low-registration and CD4 counties) has some support; the *ran-out-of-votes* part is not supported by the 2022 data. Details: [Historical Pattern and Saturation Hypothesis](docs/Historical-Pattern-and-Saturation-Hypothesis.md).

## Limits

- 2026 data are unofficial until the state canvass is complete.
- Most of each removal is the offset, which is taken off every county.
- The equation cannot separate no-party and crossover voters from anything else.
- Cast vote record access may be blocked: the Iowa SOS says a CVR "is not generated in the course of conducting an election."

## Verification

Two independent passes recomputed every county for every race: pass 1 (pandas/numpy, fixed-width parser, hard-coded candidate names) and pass 2 (plain Python with exact fractions, regex parser, party taken from the SOS summary file, county sums checked against the SOS statewide totals). **693 county-race pairs (99 counties × 7 races), 12,551 checks, 0 mismatches.** The historical and saturation tables were checked the same way: 47 checks, 0 mismatches.

## Files

- Master tables (99 counties, largest population first): `master/IA_<race>_full_reversal_master_99_counties.csv`; combined `master/IA_all_races_full_reversal_master.csv`; statewide `master/IA_statewide_summary_by_race.csv`; top tens `master/IA_<race>_top10_removals.csv`, `master/IA_top10_all_races.csv`
- Graphics: `graphics/`
- Code: `scripts/` (pass1.py, pass2.py, compare.py, historical.py, historical_pass2.py, export_csv.py, graphics.py, build_docs.py)
- Sources: `sources/`
