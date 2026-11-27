# Full Reversal Analysis: Iowa 2026\*

> **\*All 2026 figures are UNOFFICIAL.** Iowa Secretary of State (SOS) election-results site, election 127077, version 387428 (downloaded Nov 27, 2026, 11:04 AM CT; county counts identical to version 387276). All 99 counties show a certified county canvass on the SOS site, but the state canvass has not been completed, so numbers can still change. Registration: SOS monthly voter registration totals by county, Nov 1, 2026 (active + inactive). **Treating the removed votes as injected votes is the analyst's hypothesis.** The arithmetic measures a pattern. It cannot test cause, and nothing here is proof of wrongdoing.

## Statewide, before and after

| Race | Democrat (D) | Republican (R) | Actual margin* | Votes removed (99 counties) | Margin, injection off | Result |
|---|---|---|---|---|---|---|
| [U.S. Senate](Full-Reversal-Senate-Counties.md) | Josh Turek | Ashley Hinson | D +57,337 (+4.21 pts) | 153,467 | R +249,597 (-18.31 pts) | **Flips D → R** (swing 306,934) |
| [Governor](Full-Reversal-Governor-Counties.md) | Rob Sand and Dave Muhlbauer | Zach Lahn and Derek Wulf | D +151,545 (+11.07 pts) | 225,074 | R +298,603 (-21.81 pts) | **Flips D → R** (swing 450,148) |
| [Secretary of State](Full-Reversal-Secretary-of-State-Counties.md) | Ryan Peterman | Paul D. Pate | R +84,654 (-6.31 pts) | 99,977 | R +284,608 (-21.21 pts) | R already won; R margin widens |
| [Auditor of State](Full-Reversal-Auditor-of-State-Counties.md) | Taylor Wettach | Chris Cournoyer | D +7,869 (+0.59 pts) | 122,417 | R +236,965 (-17.81 pts) | **Flips D → R** (swing 244,834) |
| [Treasurer of State](Full-Reversal-Treasurer-of-State-Counties.md) | John Norwood | Roby Smith | R +7,822 (-0.59 pts) | 126,248 | R +260,318 (-19.65 pts) | R already won; R margin widens |
| [Secretary of Agriculture](Full-Reversal-Secretary-of-Agriculture-Counties.md) | Chris Jones | Mike Naig | R +71,367 (-5.35 pts) | 73,422 | R +218,211 (-16.35 pts) | R already won; R margin widens |
| [Attorney General](Full-Reversal-Attorney-General-Counties.md) | Nate Willems | Brenna Bird | D +25,087 (+1.87 pts) | 138,502 | R +251,917 (-18.76 pts) | **Flips D → R** (swing 277,004) |

Margins are Democratic votes minus Republican votes; points are shares of all votes in the race. "Injection off" moves each county's removal from the Democrat to the Republican. **4 of 7 races flip:** U.S. Senate, Governor, Auditor of State, Attorney General. The other three were already won by the Republican; their Republican margins widen. In the "removed only" version, where the votes are taken away and not given to anyone, the Republican also wins all seven races ([statewide summary CSV](../master/IA_statewide_summary_by_race.csv)).

![Votes removed by race](../graphics/8_IA_total_votes_removed_by_race.png)

## Iowa lines by race

The Governor line is Iowa's locked equation (**S = 33.49 × (D/100) + 16.14**). Each other race is fitted the same way on its own 99 counties.

| Race | Multiplier m | Offset b | R² | Removal from offset | Removal from county residuals | Offset share | Counties zeroed |
|---|---|---|---|---|---|---|---|
| U.S. Senate | 33.6537 | 10.3022 | 0.362 | 142,429 | 11,038 | 92.8% | 0 (none) |
| Governor | 33.4902 | 16.1401 | 0.313 | 223,139 | 1,940 | 99.1% | 0 (none) |
| Secretary of State | 31.8662 | 6.7733 | 0.340 | 93,365 | 6,614 | 93.4% | 1 (Palo Alto) |
| Auditor of State | 36.4519 | 8.5341 | 0.385 | 117,636 | 4,781 | 96.1% | 1 (Palo Alto) |
| Treasurer of State | 32.7653 | 8.8380 | 0.365 | 121,825 | 4,421 | 96.5% | 1 (Palo Alto) |
| Secretary of Agriculture | 39.5086 | 4.5730 | 0.382 | 61,542 | 11,878 | 83.8% | 8 (Jackson, Kossuth, Chickasaw, Keokuk, Palo Alto, Decatur, Pocahontas, Audubon) |
| Attorney General | 36.0490 | 9.4773 | 0.350 | 130,637 | 7,864 | 94.3% | 1 (Palo Alto) |

### Where the offset fits in

Because the full reversal is residual + offset, the offset is taken off every county, including counties sitting exactly on the line. In Iowa the offset is 83.8–99.1% of the votes removed in each race (99.1% for Governor). **Most of every flip comes from the statewide offset, not from county-by-county distance above the line.**

## Top ten counties: how much each injected (hypothesis)

Votes removed by the injection equation, largest ten counties by removal in each race.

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

The top ten are mostly the largest counties, because removal votes scale with ballots cast. Per-race lists: [master/](../master) (`IA_<race>_top10_removals.csv`).

![Governor top ten](../graphics/9_IA_governor_top10_counties.png)

## One graphic per race

![U.S. Senate](../graphics/1_IA_senate_injection_removed.png)

![Governor](../graphics/2_IA_governor_injection_removed.png)

![Secretary of State](../graphics/3_IA_secretary_of_state_injection_removed.png)

![Auditor of State](../graphics/4_IA_auditor_injection_removed.png)

![Treasurer of State](../graphics/5_IA_treasurer_injection_removed.png)

![Secretary of Agriculture](../graphics/6_IA_agriculture_injection_removed.png)

![Attorney General](../graphics/7_IA_attorney_general_injection_removed.png)

## All 99 counties

- [U.S. Senate: 99 counties](Full-Reversal-Senate-Counties.md) · [CSV](../master/IA_senate_full_reversal_master_99_counties.csv)
- [Governor: 99 counties](Full-Reversal-Governor-Counties.md) · [CSV](../master/IA_governor_full_reversal_master_99_counties.csv)
- [Secretary of State: 99 counties](Full-Reversal-Secretary-of-State-Counties.md) · [CSV](../master/IA_secretary_of_state_full_reversal_master_99_counties.csv)
- [Auditor of State: 99 counties](Full-Reversal-Auditor-of-State-Counties.md) · [CSV](../master/IA_auditor_full_reversal_master_99_counties.csv)
- [Treasurer of State: 99 counties](Full-Reversal-Treasurer-of-State-Counties.md) · [CSV](../master/IA_treasurer_full_reversal_master_99_counties.csv)
- [Secretary of Agriculture: 99 counties](Full-Reversal-Secretary-of-Agriculture-Counties.md) · [CSV](../master/IA_agriculture_full_reversal_master_99_counties.csv)
- [Attorney General: 99 counties](Full-Reversal-Attorney-General-Counties.md) · [CSV](../master/IA_attorney_general_full_reversal_master_99_counties.csv)
- [Combined master, all races](../master/IA_all_races_full_reversal_master.csv)

## Data notes

- Ballots cast is the SOS "Ballots Cast" figure for each county. Every race's county votes sum exactly to the SOS statewide totals.
- Registration is active + inactive on Nov 1, 2026. Dallas is the only county where the number of registered Democrats rose from 2022 to 2026.
- Palo Alto is zeroed in five races (it sits far below the line); the Secretary of Agriculture race zeroes eight counties.

## Verification

Two independent passes recomputed every county for every race: pass 1 (pandas/numpy, fixed-width parser, hard-coded candidate names) and pass 2 (plain Python with exact fractions, regex parser, party taken from the SOS summary file, county sums checked against the SOS statewide totals). **693 county-race pairs (99 counties × 7 races), 12,551 checks, 0 mismatches.** The historical and saturation tables were checked the same way: 47 checks, 0 mismatches. Logs: [verification/](../verification).

---
[Home](../README.md) · [Methodology](Methodology-What-the-Analyst-Did.md) · [Historical Pattern and Saturation Hypothesis](Historical-Pattern-and-Saturation-Hypothesis.md)
