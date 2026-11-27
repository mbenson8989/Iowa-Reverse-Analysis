"""Build the README, written report, docs/ pages and wiki pages from verified outputs."""
import json, os, shutil
import pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = json.load(open(os.path.join(R, 'verification', 'pass1.json')))['results']
cmp_ = json.load(open(os.path.join(R, 'verification', 'compare_summary.json')))
hcmp = json.load(open(os.path.join(R, 'verification', 'historical_compare.json')))
H = pd.read_csv(os.path.join(R, 'data', 'IA_historical_governor_same_equation.csv'))
SAT = pd.read_csv(os.path.join(R, 'data', 'IA_saturation_check_governor.csv'))
hp1 = json.load(open(os.path.join(R, 'verification', 'historical_pass1.json')))['corr']
frames = pd.read_pickle('/tmp/ia_rev_frames.pkl')
SLUG = {'senate': 'Senate', 'governor': 'Governor', 'secretary_of_state': 'Secretary-of-State', 'auditor': 'Auditor-of-State',
        'treasurer': 'Treasurer-of-State', 'agriculture': 'Secretary-of-Agriculture', 'attorney_general': 'Attorney-General'}
N = lambda x: f'{int(round(x)):,}'
S = lambda x: f'{x:+,}'.replace('+', '+').replace('-', '−')
ALL = cmp_['ALL']

BANNER = ("> **\\*All 2026 figures are UNOFFICIAL.** Iowa Secretary of State (SOS) election-results site, election 127077, "
          "version 387428 (downloaded Nov 27, 2026, 11:04 AM CT; county counts identical to version 387276). All 99 counties show a "
          "certified county canvass on the SOS site, but the state canvass has not been completed, so numbers can still change. "
          "Registration: SOS monthly voter registration totals by county, Nov 1, 2026 (active + inactive). "
          "**Treating the removed votes as injected votes is the analyst's hypothesis.** The arithmetic measures a pattern. "
          "It cannot test cause, and nothing here is proof of wrongdoing.")

def L(mode, page, anchor=''):
    a = f'#{anchor}' if anchor else ''
    if mode == 'wiki': return f'{page}{a}'
    if page == 'Home': return f'../README.md{a}'
    return f'{page}.md{a}'
def data(mode, path):  # link to a repo file
    return f'https://github.com/mbenson8989/Iowa-Reverse-Analysis/blob/main/{path}' if mode == 'wiki' else f'../{path}'

def race_table(mode):
    rows = ['| Race | Democrat (D) | Republican (R) | Actual margin* | Votes removed (99 counties) | Margin, injection off | Result |', '|---|---|---|---|---|---|---|']
    for k, r in res.items():
        flip = f"**Flips D → R** (swing {N(2 * r['removal'])})" if r['winner'] != r['winner_off'] else 'R already won; R margin widens'
        rows.append(f"| [{r['label']}]({L(mode, 'Full-Reversal-' + SLUG[k] + '-Counties')}) | {r['D_cand']} | {r['R_cand']} | "
                    f"{'D' if r['margin'] > 0 else 'R'} +{N(abs(r['margin']))} ({r['Dpct'] - r['Rpct']:+.2f} pts) | {N(r['removal'])} | "
                    f"R +{N(-r['margin_off'])} ({r['Dpct_off'] - r['Rpct_off']:+.2f} pts) | {flip} |")
    return '\n'.join(rows)

def line_table():
    rows = ['| Race | Multiplier m | Offset b | R² | Removal from offset | Removal from county residuals | Offset share | Counties zeroed |', '|---|---|---|---|---|---|---|---|']
    for k, r in res.items():
        z = ', '.join(r['zeroed_counties']) if r['zeroed_counties'] else 'none'
        rows.append(f"| {r['label']} | {r['m']:.4f} | {r['b']:.4f} | {r['r2']:.3f} | {N(r['removal_from_offset'])} | {N(r['removal_from_resid'])} | "
                    f"{100 * r['removal_from_offset'] / r['removal']:.1f}% | {r['zeroed']} ({z}) |")
    return '\n'.join(rows)

def top10_table():
    hdr = '| Rank | ' + ' | '.join(r['label'] for r in res.values()) + ' |'
    rows = [hdr, '|---' * (len(res) + 1) + '|']
    for i in range(10):
        rows.append(f'| {i + 1} | ' + ' | '.join(f"{r['top10'][i][0]} {N(r['top10'][i][1])}" for r in res.values()) + ' |')
    rows.append('| **Top-ten total** | ' + ' | '.join(f"**{N(sum(x[1] for x in r['top10']))}** ({100 * sum(x[1] for x in r['top10']) / r['removal']:.1f}%)" for r in res.values()) + ' |')
    rows.append('| Statewide | ' + ' | '.join(N(r['removal']) for r in res.values()) + ' |')
    return '\n'.join(rows)

def verif_text():
    return (f"Two independent passes recomputed every county for every race: pass 1 (pandas/numpy, fixed-width parser, hard-coded candidate names) "
            f"and pass 2 (plain Python with exact fractions, regex parser, party taken from the SOS summary file, county sums checked against the SOS statewide totals). "
            f"**{ALL['county_race_pairs']} county-race pairs (99 counties × {ALL['races']} races), {N(ALL['checks'])} checks, {ALL['mismatches']} mismatches.** "
            f"The historical and saturation tables were checked the same way: {hcmp['checks']} checks, {hcmp['mismatches']} mismatches.")

g = res['governor']; pk = frames['governor'].set_index('county').loc['Polk']

def methodology(mode):
    return f"""# Methodology: What the Analyst Did

{BANNER}

Plain steps. Anyone with the SOS files and a spreadsheet can redo this. All source files are in [sources/]({data(mode, 'sources')}); the code is in [scripts/]({data(mode, 'scripts')}).

**Terms.** *Registration share (D)* = Democratic registered voters ÷ all registered voters × 100. *Vote share (S)* = Democratic votes ÷ total ballots cast × 100. *Gap (G)* = S − D. *Fitted line* = the straight line that best runs through all 99 counties on a chart of G against D/100. *Multiplier (m)* = the line's slope. *Offset (b)* = the line's constant; Iowa's own offset. *Residual* = how far one county sits above (+) or below (−) the line. *Full reversal* = residual + offset. *Zeroed* = a county whose full reversal comes out negative, set to 0.

**(a) County-level measurement.** For each of Iowa's 99 counties the analyst took, from the Iowa SOS: total ballots cast and the Democratic and Republican candidates' votes in each statewide race (SOS results site, election 127077, detail report), and Democratic and total registration on Nov 1, 2026 (active + inactive). D = Democratic registered ÷ all registered × 100. S = Democratic votes ÷ ballots cast × 100. G = S − D. One denominator, total ballots cast, for every race and every county.

**(b) Fit Iowa's line, one race at a time.** Plot all 99 counties: G on the vertical axis, D/100 on the horizontal. Fit one straight line, **G = m × (D/100) + b**, by ordinary least squares, every county counted once. Iowa data only; no other state's constants. For the Governor race this reproduces Iowa's locked equation from the earlier reverse-factoring run: **S = 33.49 × (D/100) + 16.14** (4 decimals: 33.4902 and 16.1401; R² = {g['r2']:.3f}). In the locked equation S stands for the surplus, which is the same quantity as G here. Every other race gets its own line and offset (see [Full Reversal Analysis]({L(mode, 'Full-Reversal-Analysis', 'iowa-lines-by-race')}).

**(c) Residual.** For each county: residual = G − (m × D/100 + b). Above the line is positive.

**(d) Residual plus offset.** Removal (pts) = residual + b, county by county. That takes out the county's distance above the line *and* Iowa's own offset, the same way the Kansas, Texas and Nebraska reversals did it. A negative result is set to 0. Points become votes: removal votes = removal ÷ 100 × ballots cast, rounded to the nearest whole vote. (Algebraically, residual + b = G − m × D/100, so the offset is removed from every county, including counties that sit exactly on the line.)

**(e) Summation.** Add the 99 county removal votes for each race's statewide total.

**(f) Removal.** Subtract each county's removal from the Democratic candidate and give it to the Republican, then recount the county and statewide winners. The race total does not change. A second version takes the votes away without giving them to anyone (the "removed only" column); the winner is the same in every race.

**(g) Every statewide race, run on its own.** U.S. Senate, Governor, Secretary of State, Auditor of State, Treasurer of State, Secretary of Agriculture and Attorney General. Each race has its own line, its own offset and its own total. The races are never added together, because the same ballots are in every race.

**(h) Double-verification rule: two clean passes or nothing ships.** {verif_text()} Nothing was published until both passes matched.

**(i) 2026 is unofficial.** Every 2026 number carries a \\*. When the state canvass is complete, this is re-run.

## Worked example: Polk County, Governor 2026\\*

| Step | Value |
|---|---|
| Sand votes ÷ ballots cast | {N(pk.Dv)} ÷ {N(pk.ballots)} |
| S | {pk.S:.2f}\\* |
| Democratic registered ÷ all registered | {N(pk.demreg)} ÷ {N(pk.totreg)} |
| D | {pk.D:.2f} |
| G = S − D | +{pk.G:.2f}\\* |
| Line value = 33.4902 × ({pk.D:.2f}/100) + 16.1401 | {pk.line:.2f} |
| Residual = G − line | {pk.resid:.2f}\\* |
| Full reversal = residual + 16.1401 | **{pk.full:.2f} pts** |
| Removal votes = {pk.full:.4f} ÷ 100 × {N(pk.ballots)} | **{N(pk.removal)}** |
| Sand → injection off; Lahn → injection off | {N(pk.Dv)} → {N(pk.Dv_off)}; {N(pk.Rv)} → {N(pk.Rv_off)} |

Polk sits slightly below the Governor line, so almost all of its removal is the offset. Polk still goes to Sand with the injection removed. Do this for all 99 counties and add them up, and the Governor total is **{N(g['removal'])}** votes.

## What this does and does not show

It shows where, and by how much, each county's Democratic share of ballots sits above what Iowa's own registration line predicts. It does not show why. No-party voters (about a third of Iowa's registered voters) and Republicans who cross over also vote for Democratic candidates, and this equation cannot separate them from anything else. Calling the removed votes "injected" is the hypothesis being tested. Testing it would need ballot-level records, and in Iowa those may not be available: the Iowa SOS "Election Security in Iowa" page (Myth vs. Fact #16) says "In Iowa, a Cast Vote Record is not generated in the course of conducting an election," and that voted ballots can be opened only for recounts, election contests or post-election audits. Cast vote record (CVR) access may therefore be blocked.

---
[Home]({L(mode, 'Home')}) · [Full Reversal Analysis]({L(mode, 'Full-Reversal-Analysis')}) · [Historical Pattern and Saturation Hypothesis]({L(mode, 'Historical-Pattern-and-Saturation-Hypothesis')})
"""

def analysis(mode):
    gfx = lambda f: f'https://github.com/mbenson8989/Iowa-Reverse-Analysis/blob/main/graphics/{f}?raw=true' if mode == 'wiki' else f'../graphics/{f}'
    flips = [r for r in res.values() if r['winner'] != r['winner_off']]
    return f"""# Full Reversal Analysis: Iowa 2026\\*

{BANNER}

## Statewide, before and after

{race_table(mode)}

Margins are Democratic votes minus Republican votes; points are shares of all votes in the race. "Injection off" moves each county's removal from the Democrat to the Republican. **{len(flips)} of 7 races flip:** {', '.join(r['label'] for r in flips)}. The other three were already won by the Republican; their Republican margins widen. In the "removed only" version, where the votes are taken away and not given to anyone, the Republican also wins all seven races ([statewide summary CSV]({data(mode, 'master/IA_statewide_summary_by_race.csv')})).

![Votes removed by race]({gfx('8_IA_total_votes_removed_by_race.png')})

## Iowa lines by race

The Governor line is Iowa's locked equation (**S = 33.49 × (D/100) + 16.14**). Each other race is fitted the same way on its own 99 counties.

{line_table()}

### Where the offset fits in

Because the full reversal is residual + offset, the offset is taken off every county, including counties sitting exactly on the line. In Iowa the offset is {min(100 * r['removal_from_offset'] / r['removal'] for r in res.values()):.1f}–{max(100 * r['removal_from_offset'] / r['removal'] for r in res.values()):.1f}% of the votes removed in each race (99.1% for Governor). **Most of every flip comes from the statewide offset, not from county-by-county distance above the line.**

## Top ten counties: how much each injected (hypothesis)

Votes removed by the injection equation, largest ten counties by removal in each race.

{top10_table()}

The top ten are mostly the largest counties, because removal votes scale with ballots cast. Per-race lists: [master/]({data(mode, 'master')}) (`IA_<race>_top10_removals.csv`).

![Governor top ten]({gfx('9_IA_governor_top10_counties.png')})

## One graphic per race

""" + '\n\n'.join(f"![{r['label']}]({gfx(f'{i}_IA_{k}_injection_removed.png')})" for i, (k, r) in enumerate(res.items(), 1)) + f"""

## All 99 counties

""" + '\n'.join(f"- [{r['label']}: 99 counties]({L(mode, 'Full-Reversal-' + SLUG[k] + '-Counties')}) · [CSV]({data(mode, f'master/IA_{k}_full_reversal_master_99_counties.csv')})" for k, r in res.items()) + f"""
- [Combined master, all races]({data(mode, 'master/IA_all_races_full_reversal_master.csv')})

## Data notes

- Ballots cast is the SOS "Ballots Cast" figure for each county. Every race's county votes sum exactly to the SOS statewide totals.
- Registration is active + inactive on Nov 1, 2026. Dallas is the only county where the number of registered Democrats rose from 2022 to 2026.
- Palo Alto is zeroed in five races (it sits far below the line); the Secretary of Agriculture race zeroes eight counties.

## Verification

{verif_text()} Logs: [verification/]({data(mode, 'verification')}).

---
[Home]({L(mode, 'Home')}) · [Methodology]({L(mode, 'Methodology-What-the-Analyst-Did')}) · [Historical Pattern and Saturation Hypothesis]({L(mode, 'Historical-Pattern-and-Saturation-Hypothesis')})
"""

h = {r.cycle: r for r in H.itertuples()}
def q(grp, col): return SAT.set_index('group').loc[grp, col]
def history(mode):
    rows = ['| Cycle | Race (Dem candidate) | m | b (offset) | R² | County mean G | Counties with G > 0 | Statewide pooled G | Full-reversal removal (own line) | Removal using the 2026 line | Actual margin | Margin, injection off |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    names = {2018: 'Governor (Hubbell)', 2022: 'Governor (DeJear)', 2026: 'Governor (Sand)\\*'}
    for c, x in h.items():
        st = '\\*' if c == 2026 else ''
        rows.append(f"| {c}{st} | {names[c]} | {x.m:.2f} | {x.b:.2f} | {x.r2:.3f} | {x.county_mean_G:+.2f} | {x.counties_G_pos} of 99 | {x.pooled_G:+.2f} | {N(x.removal_own_line)} | {N(x.removal_with_2026_line)} | {'D' if x.margin > 0 else 'R'} +{N(abs(x.margin))} | R +{N(-x.margin_off)} |")
    sat = ['| Group | Counties | Dem reg. share 2022 | Dem votes 2022 → 2026\\* | Change | Dem registration change | Dem votes per registered Democrat, 2022 → 2026\\* | Mean ΔG 2018→2022 | Mean ΔG 2022→2026\\* | Share of statewide removal, 2022 → 2026\\* | Share of 2026 ballots |', '|---|---|---|---|---|---|---|---|---|---|---|']
    for x in SAT.itertuples():
        sat.append(f"| {x.group} | {int(x.counties)} | {x.dem_reg_share_2022:.2f}% | {N(x.dem_votes_2022)} → {N(x.dem_votes_2026)} | +{x.dem_vote_change_pct:.1f}% | {x.dem_reg_change_pct:.1f}% | {x.dem_votes_per_dem_registrant_2022:.2f} → {x.dem_votes_per_dem_registrant_2026:.2f} | {x.mean_dG_2018_2022:+.2f} | {x.mean_dG_2022_2026:+.2f} | {x.share_of_state_removal_2022:.1f}% → {x.share_of_state_removal_2026:.1f}% | {x.share_of_state_ballots_2026:.1f}% |")
    return f"""# Historical Pattern and Saturation Hypothesis

{BANNER}

> **Everything on this page is a HYPOTHESIS or an OBSERVATION, not a proven fact.** Ballot-level records would be needed to test any of it, and Iowa's SOS says a cast vote record "is not generated in the course of conducting an election" in Iowa, so CVR access may be blocked.

## 1. The same equation on prior cycles: OBSERVATION

Same equation, same ballots denominator, refit on each cycle's own 99 counties (Governor race; 2018 and 2022 are official SOS canvass and turnout reports; registration is the SOS Nov 1 figure for each year). Iowa had no governor race in 2020 or 2024, and those cycles are not included here.

{chr(10).join(rows)}

**Observations (not conclusions).**
- **The level was above registration in all three cycles.** Statewide pooled G was positive every time (+{h[2022].pooled_G:.2f} to +{h[2026].pooled_G:.2f}\\*), and the same full reversal would have removed {N(h[2018].removal_own_line)} votes in 2018 and {N(h[2022].removal_own_line)} in 2022. On that measure the pattern did not start in 2026.
- **The offset is not stable.** b was +{h[2018].b:.2f} in 2018, {h[2022].b:.2f} in 2022 and +{h[2026].b:.2f}\\* in 2026. With a negative offset in 2022, {int(H.set_index('cycle').loc[2022, 'zeroed'])} of 99 counties were zeroed and the removal was small.
- **The line steepened every cycle.** The multiplier went from {h[2018].m:.2f} (2018) to {h[2022].m:.2f} (2022) to {h[2026].m:.2f}\\* (2026), and R² rose from {h[2018].r2:.3f} to {h[2026].r2:.3f}\\*.
- **Applying the 2026 line to earlier years** removes only {N(h[2018].removal_with_2026_line)} (2018) and {N(h[2022].removal_with_2026_line)} (2022) votes.
- **Democratic votes exceeding registered Democrats:** {hp1['counties_dem_votes_exceed_dem_registrants_2018']} counties in 2018, {hp1['counties_dem_votes_exceed_dem_registrants_2022']} in 2022, {hp1['counties_dem_votes_exceed_dem_registrants_2026']} of 99 in 2026\\*.
- **Ordinary explanations also fit a level above registration.** No-party registrants (about a third of Iowa voters) and Republican crossover vote for Democratic candidates every cycle, and candidate strength and turnout vary from cycle to cycle (Reynolds won by 36,289 votes in 2018 and by 226,248 in 2022). This arithmetic cannot tell those apart from added ballots.

**Hypothesis (labeled as such):** the same equation fits every cycle, so the pattern may predate 2026 and the 2018 and 2022 "baselines" may not be clean either. The county data cannot test this.

## 2. CD3-style saturation theory, applied to Iowa: HYPOTHESIS

**The theory (from the Nebraska analysis).** In the counties that were the Democratic baseline, Democrats "ran out of votes," so the surplus expanded into other counties, especially low-registration Republican counties.

**How the analyst checked it in Iowa.** Counties were split into four equal groups by 2022 Democratic registration share (Q4 = the highest, the Democratic baseline) and by congressional district (county-level assignment, 2022–2031 map). Governor race; the 2022 and 2026\\* columns use each year's own fitted line.

{chr(10).join(sat)}

**What the data shows.**
- **Consistent with expansion:** Democratic votes grew fastest where Democratic registration was lowest (+{q('Q1 lowest Dem reg', 'dem_vote_change_pct'):.1f}% in Q1 vs +{q('Q4 highest Dem reg (baseline)', 'dem_vote_change_pct'):.1f}% in the baseline Q4; correlation between 2022 registration share and Democratic vote growth {hp1['corr_R2022_vs_dem_vote_change_pct']:.2f}). The baseline group's share of the statewide removal fell from {q('Q4 highest Dem reg (baseline)', 'share_of_state_removal_2022'):.1f}% (2022) to {q('Q4 highest Dem reg (baseline)', 'share_of_state_removal_2026'):.1f}%\\* (2026) and Q1–Q3 all rose. CD4, the most Republican district (northwest Iowa, 36 counties), went from {q('CD4', 'share_of_state_removal_2022'):.1f}% to {q('CD4', 'share_of_state_removal_2026'):.1f}%\\* of the removal, and nine of the ten largest Democratic vote increases (Osceola, Crawford, Sioux, Buena Vista, Plymouth, O'Brien, Sac, Lyon, Carroll) are CD4 counties.
- **Not consistent with "ran out":** in 2022 the baseline counties were not exhausted. They had about {q('Q4 highest Dem reg (baseline)', 'dem_votes_per_dem_registrant_2022'):.2f} Democratic votes per registered Democrat, the same range as every other group ({SAT.dem_votes_per_dem_registrant_2022.min():.2f}–{SAT.dem_votes_per_dem_registrant_2022.max():.2f}), and no county had more Democratic votes than registered Democrats. Measured in points of share (ΔG), the 2022→2026\\* rise was about the same in every group ({SAT.mean_dG_2022_2026.min():+.2f} to {SAT.mean_dG_2022_2026.max():+.2f}), not concentrated in low-registration counties; the correlation between 2022 registration share and ΔG is {hp1['corr_R2022_vs_dG_2022_2026']:+.2f}.
- **Faster percentage growth in small Democratic bases is also what ordinary swings look like,** because the same share gain is a bigger percentage on a smaller starting number.

**Assessment.** The *expansion* half of the theory has some support in Iowa's county data (removal and vote growth shifted toward low-registration and CD4 counties). The *saturation* half ("ran out of votes in baseline counties") is not supported by the 2022 numbers. Whether anything was added at all is the untested hypothesis; it would need ballot-level records.

Data: [IA_historical_governor_same_equation.csv]({data(mode, 'data/IA_historical_governor_same_equation.csv')}) · [IA_saturation_check_governor.csv]({data(mode, 'data/IA_saturation_check_governor.csv')})

---
[Home]({L(mode, 'Home')}) · [Full Reversal Analysis]({L(mode, 'Full-Reversal-Analysis')}) · [Methodology]({L(mode, 'Methodology-What-the-Analyst-Did')})
"""

def county_page(mode, k):
    r = res[k]; df = frames[k]; dn = r['D_cand'].split(' and ')[0].split()[-1]; rn = r['R_cand'].split(' and ')[0].split()[-1]
    rows = [f'| # | County | Ballots | D % | {dn} | {rn} | S % | G | Line | Residual | Removal pts | Removal votes | {dn}, off | {rn}, off | Winner off |', '|' + '---|' * 15]
    for x in df.itertuples():
        rows.append(f"| {x.pop_rank} | {x.county} | {x.ballots:,} | {x.D:.2f} | {x.Dv:,} | {x.Rv:,} | {x.S:.2f} | {x.G:+.2f} | {x.line:.2f} | {x.resid:+.2f} | {x.removal_pts:.2f}{' (zeroed)' if x.zeroed else ''} | {x.removal:,} | {x.Dv_off:,} | {x.Rv_off:,} | {x.win_off}{' (flip)' if x.flip else ''} |")
    rows.append(f"| | **Iowa** | **{r['ballots']:,}** | | **{r['D']:,}** | **{r['R']:,}** | | | | | | **{r['removal']:,}** | **{r['D_off']:,}** | **{r['R_off']:,}** | **{r['winner_off']}** |")
    return f"""# Full Reversal: {r['label']}, 99 Counties\\*

{BANNER}

{r['D_cand']} (D) vs {r['R_cand']} (R). Iowa line for this race: **G = {r['m']:.4f} × (D/100) + {r['b']:.4f}** (R² = {r['r2']:.3f}). Removal = residual + offset, zeroed if negative; votes = removal ÷ 100 × ballots cast. Counties are listed largest population to smallest (Census Vintage 2025). {r['counties_flipped']} counties flip from D to R with the injection removed.

{chr(10).join(rows)}

Full precision: [CSV]({data(mode, f'master/IA_{k}_full_reversal_master_99_counties.csv')}).

---
[Home]({L(mode, 'Home')}) · [Full Reversal Analysis]({L(mode, 'Full-Reversal-Analysis')}) · [Methodology]({L(mode, 'Methodology-What-the-Analyst-Did')})
"""

def home(mode):
    gfx = lambda f: f'https://github.com/mbenson8989/Iowa-Reverse-Analysis/blob/main/graphics/{f}?raw=true' if mode == 'wiki' else f'graphics/{f}'
    lk = (lambda p: p) if mode == 'wiki' else (lambda p: f'docs/{p}.md')
    dl = (lambda p: f'https://github.com/mbenson8989/Iowa-Reverse-Analysis/blob/main/{p}') if mode == 'wiki' else (lambda p: p)
    tbl = ['| Race | Votes removed by the injection equation | Result with the injection removed | County page | Data |', '|---|---|---|---|---|']
    for k, r in res.items():
        tbl.append(f"| {r['label']} | {N(r['removal'])} | {'**Flips D → R**' if r['winner'] != r['winner_off'] else 'R already won; margin widens'} (R +{N(-r['margin_off'])}) | [99 counties]({lk('Full-Reversal-' + SLUG[k] + '-Counties')}) | [CSV]({dl(f'master/IA_{k}_full_reversal_master_99_counties.csv')}) · [Top 10]({dl(f'master/IA_{k}_top10_removals.csv')}) |")
    return f"""# Iowa 2026: Full Reversal Analysis

{BANNER}

This analysis reverses all seven 2026 Iowa statewide races, county by county, across all 99 counties, using Iowa's own locked equation (**S = 33.49 × (D/100) + 16.14**, Governor) and a line fitted the same way for each other race. Every figure was checked by two independent passes over all 99 counties: {N(ALL['checks'])} checks, {ALL['mismatches']} mismatches.

## Start here

1. [Full Reversal Analysis]({lk('Full-Reversal-Analysis')}): statewide before and after, which races flip, the lines and offsets, the top ten counties
2. [Methodology: What the Analyst Did]({lk('Methodology-What-the-Analyst-Did')}): every step, with a worked Polk County example
3. [Historical Pattern and Saturation Hypothesis]({lk('Historical-Pattern-and-Saturation-Hypothesis')}): the same equation on 2018 and 2022, and the CD3-style saturation theory tested on Iowa
4. [Written report]({dl('IA_full_reversal_summary_report.md')})

## All 99 counties, by race

{chr(10).join(tbl)}

Each race is measured separately. They are the same voters, so the races are not added together. Combined master: [IA_all_races_full_reversal_master.csv]({dl('master/IA_all_races_full_reversal_master.csv')}).

## Graphics

![Votes removed by race]({gfx('8_IA_total_votes_removed_by_race.png')})

""" + '\n\n'.join(f"![{r['label']}]({gfx(f'{i}_IA_{k}_injection_removed.png')})" for i, (k, r) in enumerate(res.items(), 1)) + f"""

![Governor top ten counties]({gfx('9_IA_governor_top10_counties.png')})

## Read before presenting

- **Most of each flip comes from Iowa's offset, not the county-by-county gaps.** The offset is {min(100 * r['removal_from_offset'] / r['removal'] for r in res.values()):.1f}–{max(100 * r['removal_from_offset'] / r['removal'] for r in res.values()):.1f}% of the votes removed in each race, because it is taken off every county.
- **The offset changes a lot from cycle to cycle** (Governor: +10.45 in 2018, −0.95 in 2022, +16.14\\* in 2026). See the [historical page]({lk('Historical-Pattern-and-Saturation-Hypothesis')}).
- **Cast vote records may not be available.** The Iowa SOS says a cast vote record "is not generated in the course of conducting an election" in Iowa, so ballot-level testing may be blocked.

## Verification

{verif_text()}

*2026 figures are unofficial. Sources: Iowa Secretary of State; U.S. Census Bureau Vintage 2025 population estimates.*
"""

def report():
    flips = [r for r in res.values() if r['winner'] != r['winner_off']]
    lines = [f"- **{r['label']}** ({r['D_cand']} vs {r['R_cand']}): actual {'D' if r['margin'] > 0 else 'R'} +{N(abs(r['margin']))}\\*; {N(r['removal'])} votes removed; injection off R +{N(-r['margin_off'])}. {'**Flips D → R** (net swing ' + N(2 * r['removal']) + ' votes; ' + N(r['removal'] - (r['margin'] // 2 + 1) + 1) + ' more than needed to flip... see note)' if False else ('**Flips D → R.**' if r in flips else 'No flip (R already won).')} Line: G = {r['m']:.4f}(D/100) + {r['b']:.4f}." for r in res.values()]
    return f"""# Iowa 2026 Full Reversal: Written Report

{BANNER}

## Summary

The analyst applied the full reversal (each county's residual from Iowa's line **plus** Iowa's offset, converted to votes, summed across all 99 counties, and removed from the Democratic candidate) to all seven 2026 Iowa statewide races. Under this equation **{len(flips)} races flip from Democratic to Republican** ({', '.join(r['label'] for r in flips)}); the other three were already Republican wins and their margins widen.

**Iowa's constant.** Governor (the locked Iowa equation): **S = 33.49 × (D/100) + 16.14** (4 decimals: m = 33.4902, b = 16.1401; R² = {g['r2']:.3f}; n = 99). Re-derived from the raw SOS files in two independent passes. Iowa's offset is **16.14 points** for the Governor race; each other race's offset is listed below.

## Race by race

{chr(10).join(lines)}

{race_table('repo').replace('](Full-Reversal-', '](docs/Full-Reversal-')}

## Lines and offsets

{line_table()}

## Top ten counties (votes removed, hypothesis)

{top10_table()}

## Method in brief

County-level measurement (S, D, G for each county), one least-squares line per race through all 99 counties, residual + offset per county (negatives zeroed), converted to votes on ballots cast, summed, and moved from the Democrat to the Republican. Full steps: [Methodology](docs/Methodology-What-the-Analyst-Did.md).

## Historical pattern and saturation (hypotheses)

The same equation fitted to 2018 and 2022 shows a level above registration in every cycle (full-reversal removal {N(h[2018].removal_own_line)} in 2018, {N(h[2022].removal_own_line)} in 2022, {N(h[2026].removal_own_line)}\\* in 2026), with an unstable offset (+{h[2018].b:.2f}, {h[2022].b:.2f}, +{h[2026].b:.2f}\\*) and a line that steepened every cycle. The CD3-style saturation theory was checked on Iowa: the *expansion* pattern (growth shifting toward low-registration and CD4 counties) has some support; the *ran-out-of-votes* part is not supported by the 2022 data. Details: [Historical Pattern and Saturation Hypothesis](docs/Historical-Pattern-and-Saturation-Hypothesis.md).

## Limits

- 2026 data are unofficial until the state canvass is complete.
- Most of each removal is the offset, which is taken off every county.
- The equation cannot separate no-party and crossover voters from anything else.
- Cast vote record access may be blocked: the Iowa SOS says a CVR "is not generated in the course of conducting an election."

## Verification

{verif_text()}

## Files

- Master tables (99 counties, largest population first): `master/IA_<race>_full_reversal_master_99_counties.csv`; combined `master/IA_all_races_full_reversal_master.csv`; statewide `master/IA_statewide_summary_by_race.csv`; top tens `master/IA_<race>_top10_removals.csv`, `master/IA_top10_all_races.csv`
- Graphics: `graphics/`
- Code: `scripts/` (pass1.py, pass2.py, compare.py, historical.py, historical_pass2.py, export_csv.py, graphics.py, build_docs.py)
- Sources: `sources/`
"""

open(os.path.join(R, 'README.md'), 'w').write(home('repo'))
open(os.path.join(R, 'IA_full_reversal_summary_report.md'), 'w').write(report())
W = os.path.join(R, 'wiki_pages'); os.makedirs(W, exist_ok=True)
for mode, base in (('repo', os.path.join(R, 'docs')), ('wiki', W)):
    open(os.path.join(base, 'Full-Reversal-Analysis.md'), 'w').write(analysis(mode))
    open(os.path.join(base, 'Methodology-What-the-Analyst-Did.md'), 'w').write(methodology(mode))
    open(os.path.join(base, 'Historical-Pattern-and-Saturation-Hypothesis.md'), 'w').write(history(mode))
    for k in res: open(os.path.join(base, f'Full-Reversal-{SLUG[k]}-Counties.md'), 'w').write(county_page(mode, k))
open(os.path.join(W, 'Home.md'), 'w').write(home('wiki'))
open(os.path.join(W, '_Sidebar.md'), 'w').write('**Iowa 2026 Full Reversal\\***\n\n- [Home](Home)\n- [Full Reversal Analysis](Full-Reversal-Analysis)\n- [Methodology: What the Analyst Did](Methodology-What-the-Analyst-Did)\n- [Historical Pattern and Saturation Hypothesis](Historical-Pattern-and-Saturation-Hypothesis)\n\n**99 counties by race**\n\n' + '\n'.join(f"- [{r['label']}](Full-Reversal-{SLUG[k]}-Counties)" for k, r in res.items()) + '\n\n\\*2026 unofficial. A hypothesis to examine.\n')
print('ok')
