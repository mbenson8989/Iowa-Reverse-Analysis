# Historical Pattern and Saturation Hypothesis

> **\*All 2026 figures are UNOFFICIAL.** Iowa Secretary of State (SOS) election-results site, election 127077, version 387428 (downloaded Nov 27, 2026, 11:04 AM CT; county counts identical to version 387276). All 99 counties show a certified county canvass on the SOS site, but the state canvass has not been completed, so numbers can still change. Registration: SOS monthly voter registration totals by county, Nov 1, 2026 (active + inactive). **Treating the removed votes as injected votes is the analyst's hypothesis.** The arithmetic measures a pattern. It cannot test cause, and nothing here is proof of wrongdoing.

> **Everything on this page is a HYPOTHESIS or an OBSERVATION, not a proven fact.** Ballot-level records would be needed to test any of it, and Iowa's SOS says a cast vote record "is not generated in the course of conducting an election" in Iowa, so CVR access may be blocked.

## 1. The same equation on prior cycles: OBSERVATION

Same equation, same ballots denominator, refit on each cycle's own 99 counties (Governor race; 2018 and 2022 are official SOS canvass and turnout reports; registration is the SOS Nov 1 figure for each year). Iowa had no governor race in 2020 or 2024, and those cycles are not included here.

| Cycle | Race (Dem candidate) | m | b (offset) | R² | County mean G | Counties with G > 0 | Statewide pooled G | Full-reversal removal (own line) | Removal using the 2026 line | Actual margin | Margin, injection off |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2018 | Governor (Hubbell) | 9.22 | 10.45 | 0.017 | +12.78 | 98 of 99 | +16.18 | 176,616 | 80,707 | R +36,289 | R +389,521 |
| 2022 | Governor (DeJear) | 21.26 | -0.95 | 0.112 | +4.17 | 81 of 99 | +7.84 | 30,023 | 6,879 | R +226,248 | R +286,294 |
| 2026\* | Governor (Sand)\* | 33.49 | 16.14 | 0.313 | +23.22 | 99 of 99 | +26.18 | 225,074 | 225,074 | D +151,545 | R +298,603 |

**Observations (not conclusions).**
- **The level was above registration in all three cycles.** Statewide pooled G was positive every time (+7.84 to +26.18\*), and the same full reversal would have removed 176,616 votes in 2018 and 30,023 in 2022. On that measure the pattern did not start in 2026.
- **The offset is not stable.** b was +10.45 in 2018, -0.95 in 2022 and +16.14\* in 2026. With a negative offset in 2022, 58 of 99 counties were zeroed and the removal was small.
- **The line steepened every cycle.** The multiplier went from 9.22 (2018) to 21.26 (2022) to 33.49\* (2026), and R² rose from 0.017 to 0.313\*.
- **Applying the 2026 line to earlier years** removes only 80,707 (2018) and 6,879 (2022) votes.
- **Democratic votes exceeding registered Democrats:** 38 counties in 2018, 0 in 2022, 98 of 99 in 2026\*.
- **Ordinary explanations also fit a level above registration.** No-party registrants (about a third of Iowa voters) and Republican crossover vote for Democratic candidates every cycle, and candidate strength and turnout vary from cycle to cycle (Reynolds won by 36,289 votes in 2018 and by 226,248 in 2022). This arithmetic cannot tell those apart from added ballots.

**Hypothesis (labeled as such):** the same equation fits every cycle, so the pattern may predate 2026 and the 2018 and 2022 "baselines" may not be clean either. The county data cannot test this.

## 2. CD3-style saturation theory, applied to Iowa: HYPOTHESIS

**The theory (from the Nebraska analysis).** In the counties that were the Democratic baseline, Democrats "ran out of votes," so the surplus expanded into other counties, especially low-registration Republican counties.

**How the analyst checked it in Iowa.** Counties were split into four equal groups by 2022 Democratic registration share (Q4 = the highest, the Democratic baseline) and by congressional district (county-level assignment, 2022–2031 map). Governor race; the 2022 and 2026\* columns use each year's own fitted line.

| Group | Counties | Dem reg. share 2022 | Dem votes 2022 → 2026\* | Change | Dem registration change | Dem votes per registered Democrat, 2022 → 2026\* | Mean ΔG 2018→2022 | Mean ΔG 2022→2026\* | Share of statewide removal, 2022 → 2026\* | Share of 2026 ballots |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1 lowest Dem reg | 25 | 15.99% | 23,099 → 43,168 | +86.9% | -16.1% | 0.67 → 1.49 | -8.04 | +17.23 | 3.2% → 8.6% | 9.3% |
| Q2 | 25 | 21.47% | 40,363 → 69,062 | +71.1% | -15.3% | 0.72 → 1.45 | -8.31 | +19.07 | 7.0% → 12.7% | 11.7% |
| Q3 | 24 | 25.60% | 44,699 → 76,512 | +71.2% | -16.4% | 0.62 → 1.26 | -9.04 | +20.91 | 5.6% → 12.1% | 11.9% |
| Q4 highest Dem reg (baseline) | 25 | 36.55% | 374,789 → 570,828 | +52.3% | -9.1% | 0.70 → 1.17 | -9.08 | +19.06 | 84.1% → 66.6% | 67.2% |
| CD1 | 20 | 33.22% | 131,081 → 201,663 | +53.8% | -10.7% | 0.68 → 1.17 | -8.75 | +18.66 | 32.4% → 25.5% | 25.5% |
| CD2 | 22 | 32.77% | 129,631 → 199,926 | +54.2% | -12.0% | 0.70 → 1.23 | -9.38 | +19.50 | 21.4% → 26.1% | 25.6% |
| CD3 | 21 | 34.75% | 139,112 → 215,600 | +55.0% | -6.0% | 0.73 → 1.21 | -7.32 | +20.01 | 28.3% → 26.0% | 26.2% |
| CD4 | 36 | 24.73% | 83,126 → 142,381 | +71.3% | -15.4% | 0.61 → 1.25 | -8.82 | +18.43 | 17.8% → 22.4% | 22.8% |

**What the data shows.**
- **Consistent with expansion:** Democratic votes grew fastest where Democratic registration was lowest (+86.9% in Q1 vs +52.3% in the baseline Q4; correlation between 2022 registration share and Democratic vote growth -0.59). The baseline group's share of the statewide removal fell from 84.1% (2022) to 66.6%\* (2026) and Q1–Q3 all rose. CD4, the most Republican district (northwest Iowa, 36 counties), went from 17.8% to 22.4%\* of the removal, and nine of the ten largest Democratic vote increases (Osceola, Crawford, Sioux, Buena Vista, Plymouth, O'Brien, Sac, Lyon, Carroll) are CD4 counties.
- **Not consistent with "ran out":** in 2022 the baseline counties were not exhausted. They had about 0.70 Democratic votes per registered Democrat, the same range as every other group (0.61–0.73), and no county had more Democratic votes than registered Democrats. Measured in points of share (ΔG), the 2022→2026\* rise was about the same in every group (+17.23 to +20.91), not concentrated in low-registration counties; the correlation between 2022 registration share and ΔG is +0.17.
- **Faster percentage growth in small Democratic bases is also what ordinary swings look like,** because the same share gain is a bigger percentage on a smaller starting number.

**Assessment.** The *expansion* half of the theory has some support in Iowa's county data (removal and vote growth shifted toward low-registration and CD4 counties). The *saturation* half ("ran out of votes in baseline counties") is not supported by the 2022 numbers. Whether anything was added at all is the untested hypothesis; it would need ballot-level records.

Data: [IA_historical_governor_same_equation.csv](../data/IA_historical_governor_same_equation.csv) · [IA_saturation_check_governor.csv](../data/IA_saturation_check_governor.csv)

---
[Home](../README.md) · [Full Reversal Analysis](Full-Reversal-Analysis.md) · [Methodology](Methodology-What-the-Analyst-Did.md)
