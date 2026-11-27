# Iowa 2026: Full Reversal Analysis

> **\*All 2026 figures are UNOFFICIAL.** Iowa Secretary of State (SOS) election-results site, election 127077, version 387428 (downloaded Nov 27, 2026, 11:04 AM CT; county counts identical to version 387276). All 99 counties show a certified county canvass on the SOS site, but the state canvass has not been completed, so numbers can still change. Registration: SOS monthly voter registration totals by county, Nov 1, 2026 (active + inactive). **Treating the removed votes as injected votes is the analyst's hypothesis.** The arithmetic measures a pattern. It cannot test cause, and nothing here is proof of wrongdoing.

This analysis reverses all seven 2026 Iowa statewide races, county by county, across all 99 counties, using Iowa's own locked equation (**S = 33.49 × (D/100) + 16.14**, Governor) and a line fitted the same way for each other race. Every figure was checked by two independent passes over all 99 counties: 12,551 checks, 0 mismatches.

## Start here

1. [Full Reversal Analysis](docs/Full-Reversal-Analysis.md): statewide before and after, which races flip, the lines and offsets, the top ten counties
2. [Methodology: What the Analyst Did](docs/Methodology-What-the-Analyst-Did.md): every step, with a worked Polk County example
3. [Historical Pattern and Saturation Hypothesis](docs/Historical-Pattern-and-Saturation-Hypothesis.md): the same equation on 2018 and 2022, and the CD3-style saturation theory tested on Iowa
4. [Written report](IA_full_reversal_summary_report.md)

## All 99 counties, by race

| Race | Votes removed by the injection equation | Result with the injection removed | County page | Data |
|---|---|---|---|---|
| U.S. Senate | 153,467 | **Flips D → R** (R +249,597) | [99 counties](docs/Full-Reversal-Senate-Counties.md) | [CSV](master/IA_senate_full_reversal_master_99_counties.csv) · [Top 10](master/IA_senate_top10_removals.csv) |
| Governor | 225,074 | **Flips D → R** (R +298,603) | [99 counties](docs/Full-Reversal-Governor-Counties.md) | [CSV](master/IA_governor_full_reversal_master_99_counties.csv) · [Top 10](master/IA_governor_top10_removals.csv) |
| Secretary of State | 99,977 | R already won; margin widens (R +284,608) | [99 counties](docs/Full-Reversal-Secretary-of-State-Counties.md) | [CSV](master/IA_secretary_of_state_full_reversal_master_99_counties.csv) · [Top 10](master/IA_secretary_of_state_top10_removals.csv) |
| Auditor of State | 122,417 | **Flips D → R** (R +236,965) | [99 counties](docs/Full-Reversal-Auditor-of-State-Counties.md) | [CSV](master/IA_auditor_full_reversal_master_99_counties.csv) · [Top 10](master/IA_auditor_top10_removals.csv) |
| Treasurer of State | 126,248 | R already won; margin widens (R +260,318) | [99 counties](docs/Full-Reversal-Treasurer-of-State-Counties.md) | [CSV](master/IA_treasurer_full_reversal_master_99_counties.csv) · [Top 10](master/IA_treasurer_top10_removals.csv) |
| Secretary of Agriculture | 73,422 | R already won; margin widens (R +218,211) | [99 counties](docs/Full-Reversal-Secretary-of-Agriculture-Counties.md) | [CSV](master/IA_agriculture_full_reversal_master_99_counties.csv) · [Top 10](master/IA_agriculture_top10_removals.csv) |
| Attorney General | 138,502 | **Flips D → R** (R +251,917) | [99 counties](docs/Full-Reversal-Attorney-General-Counties.md) | [CSV](master/IA_attorney_general_full_reversal_master_99_counties.csv) · [Top 10](master/IA_attorney_general_top10_removals.csv) |

Each race is measured separately. They are the same voters, so the races are not added together. Combined master: [IA_all_races_full_reversal_master.csv](master/IA_all_races_full_reversal_master.csv).

## Graphics

![Votes removed by race](graphics/8_IA_total_votes_removed_by_race.png)

![U.S. Senate](graphics/1_IA_senate_injection_removed.png)

![Governor](graphics/2_IA_governor_injection_removed.png)

![Secretary of State](graphics/3_IA_secretary_of_state_injection_removed.png)

![Auditor of State](graphics/4_IA_auditor_injection_removed.png)

![Treasurer of State](graphics/5_IA_treasurer_injection_removed.png)

![Secretary of Agriculture](graphics/6_IA_agriculture_injection_removed.png)

![Attorney General](graphics/7_IA_attorney_general_injection_removed.png)

![Governor top ten counties](graphics/9_IA_governor_top10_counties.png)

## Read before presenting

- **Most of each flip comes from Iowa's offset, not the county-by-county gaps.** The offset is 83.8–99.1% of the votes removed in each race, because it is taken off every county.
- **The offset changes a lot from cycle to cycle** (Governor: +10.45 in 2018, −0.95 in 2022, +16.14\* in 2026). See the [historical page](docs/Historical-Pattern-and-Saturation-Hypothesis.md).
- **Cast vote records may not be available.** The Iowa SOS says a cast vote record "is not generated in the course of conducting an election" in Iowa, so ballot-level testing may be blocked.

## Verification

Two independent passes recomputed every county for every race: pass 1 (pandas/numpy, fixed-width parser, hard-coded candidate names) and pass 2 (plain Python with exact fractions, regex parser, party taken from the SOS summary file, county sums checked against the SOS statewide totals). **693 county-race pairs (99 counties × 7 races), 12,551 checks, 0 mismatches.** The historical and saturation tables were checked the same way: 47 checks, 0 mismatches.

*2026 figures are unofficial. Sources: Iowa Secretary of State; U.S. Census Bureau Vintage 2025 population estimates.*
