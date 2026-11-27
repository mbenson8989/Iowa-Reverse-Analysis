"""Write master county CSVs (99 counties, largest population first), top-ten lists,
combined master and statewide summary, from the pass 1 frames (verified equal to pass 2)."""
import json, os
import pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
frames = pd.read_pickle('/tmp/ia_rev_frames.pkl')
res = json.load(open(os.path.join(R, 'verification', 'pass1.json')))['results']
ORDER = list(res)
allrows = []; summ = []; top_all = []
for n, key in enumerate(ORDER, 1):
    df = frames[key]; r = res[key]
    dn, rn = r['D_cand'], r['R_cand']
    out = pd.DataFrame({
        'Pop rank': df.pop_rank, 'County': df.county, 'Congressional district': df.cd,
        'Population (Census V2025)': df.population, 'Ballots cast (SOS ENR)': df.ballots,
        'Dem registered, active+inactive (SOS Nov 1 2026)': df.demreg, 'Total registered (SOS Nov 1 2026)': df.totreg,
        'Dem registration share D %': df.D.round(6),
        f'{dn} (D) votes': df.Dv, f'{rn} (R) votes': df.Rv, 'All votes in race': df.allv,
        'Dem share of ballots S %': df.S.round(6), 'Gap G = S - D, pts': df.G.round(6),
        'Iowa line expected gap m(D/100)+b, pts': df.line.round(6), 'Residual from Iowa line, pts': df.resid.round(6),
        'Iowa offset b, pts': df.offset, 'Residual + offset, pts (before zeroing)': df.full.round(6),
        'Zeroed (negative)': df.zeroed.map({True: 'Yes', False: 'No'}), 'Removal, pts': df.removal_pts.round(6),
        'Removal votes (exact)': df.removal_exact.round(6), 'Removal votes (rounded)': df.removal,
        'Removal from offset, votes': df.from_offset.round(6), 'Removal from county residual, votes': df.from_resid.round(6),
        'Dem votes, injection off': df.Dv_off, 'Rep votes, injection off': df.Rv_off,
        'Dem % of race (actual)': df.Dpct.round(6), 'Rep % of race (actual)': df.Rpct.round(6),
        'Dem % of race, injection off': df.Dpct_off.round(6), 'Rep % of race, injection off': df.Rpct_off.round(6),
        'County winner (actual)': df.win, 'County winner, injection off': df.win_off,
        'Flips D to R': df.flip.map({True: 'Yes', False: 'No'})})
    out.to_csv(os.path.join(R, 'master', f'IA_{key}_full_reversal_master_99_counties.csv'), index=False)
    t = df.nlargest(10, 'removal').reset_index(drop=True)
    top = pd.DataFrame({'Rank': range(1, 11), 'County': t.county, 'Population': t.population, 'Ballots cast': t.ballots,
                        f'{dn} (D) votes': t.Dv, f'{rn} (R) votes': t.Rv, 'Removal, pts': t.removal_pts.round(2),
                        'Removal votes (injected, hypothesis)': t.removal, f'{dn} votes, injection off': t.Dv_off,
                        f'{rn} votes, injection off': t.Rv_off, 'County winner, injection off': t.win_off})
    top.to_csv(os.path.join(R, 'master', f'IA_{key}_top10_removals.csv'), index=False)
    for _, x in top.iterrows(): top_all.append(dict(Race=r['label'], Rank=x.Rank, County=x.County, Removal_votes=x['Removal votes (injected, hypothesis)']))
    c = out.copy(); c.insert(0, 'Race', r['label'])
    c = c.rename(columns={f'{dn} (D) votes': 'Dem candidate votes', f'{rn} (R) votes': 'Rep candidate votes'})
    c.insert(1, 'Dem candidate', dn); c.insert(2, 'Rep candidate', rn); allrows.append(c)
    summ.append({'Race': r['label'], 'Dem candidate': dn, 'Rep candidate': rn, 'Multiplier m': r['m'], 'Offset b': r['b'],
                 'R2': round(r['r2'], 4), 'Dem votes': r['D'], 'Rep votes': r['R'], 'All votes': r['all'],
                 'Margin (D-R), unofficial': r['margin'], 'Votes removed (sum of 99 counties)': r['removal'],
                 'Removal from offset, votes': round(r['removal_from_offset']), 'Removal from county residuals, votes': round(r['removal_from_resid']),
                 'Offset share of removal %': round(100 * r['removal_from_offset'] / r['removal'], 1),
                 'Counties zeroed': r['zeroed'], 'Dem votes, injection off': r['D_off'], 'Rep votes, injection off': r['R_off'],
                 'Margin, injection off (moved D to R)': r['margin_off'], 'Margin, removed only (not given to R)': r['margin_removed_only'],
                 'Winner actual': r['winner'], 'Winner, injection off': r['winner_off'], 'Winner, removed only': r['winner_removed_only'],
                 'Flips': 'Yes' if r['winner'] != r['winner_off'] else 'No', 'Counties flipped D to R': r['counties_flipped']})
pd.concat(allrows).to_csv(os.path.join(R, 'master', 'IA_all_races_full_reversal_master.csv'), index=False)
pd.DataFrame(summ).to_csv(os.path.join(R, 'master', 'IA_statewide_summary_by_race.csv'), index=False)
pd.DataFrame(top_all).to_csv(os.path.join(R, 'master', 'IA_top10_all_races.csv'), index=False)
print(pd.DataFrame(summ).T.to_string())
