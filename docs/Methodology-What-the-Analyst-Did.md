# Methodology: What the Analyst Did

> **\*All 2026 figures are UNOFFICIAL.** Iowa Secretary of State (SOS) election-results site, election 127077, version 387428 (downloaded Nov 27, 2026, 11:04 AM CT; county counts identical to version 387276). All 99 counties show a certified county canvass on the SOS site, but the state canvass has not been completed, so numbers can still change. Registration: SOS monthly voter registration totals by county, Nov 1, 2026 (active + inactive). **Treating the removed votes as injected votes is the analyst's hypothesis.** The arithmetic measures a pattern. It cannot test cause, and nothing here is proof of wrongdoing.

Plain steps. Anyone with the SOS files and a spreadsheet can redo this. All source files are in [sources/](../sources); the code is in [scripts/](../scripts).

**Terms.** *Registration share (D)* = Democratic registered voters ÷ all registered voters × 100. *Vote share (S)* = Democratic votes ÷ total ballots cast × 100. *Gap (G)* = S − D. *Fitted line* = the straight line that best runs through all 99 counties on a chart of G against D/100. *Multiplier (m)* = the line's slope. *Offset (b)* = the line's constant; Iowa's own offset. *Residual* = how far one county sits above (+) or below (−) the line. *Full reversal* = residual + offset. *Zeroed* = a county whose full reversal comes out negative, set to 0.

**(a) County-level measurement.** For each of Iowa's 99 counties the analyst took, from the Iowa SOS: total ballots cast and the Democratic and Republican candidates' votes in each statewide race (SOS results site, election 127077, detail report), and Democratic and total registration on Nov 1, 2026 (active + inactive). D = Democratic registered ÷ all registered × 100. S = Democratic votes ÷ ballots cast × 100. G = S − D. One denominator, total ballots cast, for every race and every county.

**(b) Fit Iowa's line, one race at a time.** Plot all 99 counties: G on the vertical axis, D/100 on the horizontal. Fit one straight line, **G = m × (D/100) + b**, by ordinary least squares, every county counted once. Iowa data only; no other state's constants. For the Governor race this reproduces Iowa's locked equation from the earlier reverse-factoring run: **S = 33.49 × (D/100) + 16.14** (4 decimals: 33.4902 and 16.1401; R² = 0.313). In the locked equation S stands for the surplus, which is the same quantity as G here. Every other race gets its own line and offset (see [Full Reversal Analysis](Full-Reversal-Analysis.md#iowa-lines-by-race).

**(c) Residual.** For each county: residual = G − (m × D/100 + b). Above the line is positive.

**(d) Residual plus offset.** Removal (pts) = residual + b, county by county. That takes out the county's distance above the line *and* Iowa's own offset, the same way the Kansas, Texas and Nebraska reversals did it. A negative result is set to 0. Points become votes: removal votes = removal ÷ 100 × ballots cast, rounded to the nearest whole vote. (Algebraically, residual + b = G − m × D/100, so the offset is removed from every county, including counties that sit exactly on the line.)

**(e) Summation.** Add the 99 county removal votes for each race's statewide total.

**(f) Removal.** Subtract each county's removal from the Democratic candidate and give it to the Republican, then recount the county and statewide winners. The race total does not change. A second version takes the votes away without giving them to anyone (the "removed only" column); the winner is the same in every race.

**(g) Every statewide race, run on its own.** U.S. Senate, Governor, Secretary of State, Auditor of State, Treasurer of State, Secretary of Agriculture and Attorney General. Each race has its own line, its own offset and its own total. The races are never added together, because the same ballots are in every race.

**(h) Double-verification rule: two clean passes or nothing ships.** Two independent passes recomputed every county for every race: pass 1 (pandas/numpy, fixed-width parser, hard-coded candidate names) and pass 2 (plain Python with exact fractions, regex parser, party taken from the SOS summary file, county sums checked against the SOS statewide totals). **693 county-race pairs (99 counties × 7 races), 12,551 checks, 0 mismatches.** The historical and saturation tables were checked the same way: 47 checks, 0 mismatches. Nothing was published until both passes matched.

**(i) 2026 is unofficial.** Every 2026 number carries a \*. When the state canvass is complete, this is re-run.

## Worked example: Polk County, Governor 2026\*

| Step | Value |
|---|---|
| Sand votes ÷ ballots cast | 148,009 ÷ 224,418 |
| S | 65.95\* |
| Democratic registered ÷ all registered | 130,118 ÷ 336,814 |
| D | 38.63 |
| G = S − D | +27.32\* |
| Line value = 33.4902 × (38.63/100) + 16.1401 | 29.08 |
| Residual = G − line | -1.76\* |
| Full reversal = residual + 16.1401 | **14.38 pts** |
| Removal votes = 14.3824 ÷ 100 × 224,418 | **32,277** |
| Sand → injection off; Lahn → injection off | 148,009 → 115,732; 72,341 → 104,618 |

Polk sits slightly below the Governor line, so almost all of its removal is the offset. Polk still goes to Sand with the injection removed. Do this for all 99 counties and add them up, and the Governor total is **225,074** votes.

## What this does and does not show

It shows where, and by how much, each county's Democratic share of ballots sits above what Iowa's own registration line predicts. It does not show why. No-party voters (about a third of Iowa's registered voters) and Republicans who cross over also vote for Democratic candidates, and this equation cannot separate them from anything else. Calling the removed votes "injected" is the hypothesis being tested. Testing it would need ballot-level records, and in Iowa those may not be available: the Iowa SOS "Election Security in Iowa" page (Myth vs. Fact #16) says "In Iowa, a Cast Vote Record is not generated in the course of conducting an election," and that voted ballots can be opened only for recounts, election contests or post-election audits. Cast vote record (CVR) access may therefore be blocked.

---
[Home](../README.md) · [Full Reversal Analysis](Full-Reversal-Analysis.md) · [Historical Pattern and Saturation Hypothesis](Historical-Pattern-and-Saturation-Hypothesis.md)
