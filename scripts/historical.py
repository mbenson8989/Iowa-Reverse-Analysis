"""Historical pattern + saturation check (pass 1 style: pandas/numpy).
Governor 2018 and 2022 (official SOS canvass + turnout reports, Nov 1 registration),
same equation refit on each cycle, and the 2026* Governor line for comparison.
"""
import csv, json, os, re
import numpy as np, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = os.path.join(R, 'sources')
NUM = re.compile(r'^[\d,]+$')
frames = pd.read_pickle('/tmp/ia_rev_frames.pkl'); g26 = frames['governor'].set_index('county')
COUNTIES = sorted(g26.index)

def canvass(path, ncols):
    rows = {}; cur = None; pend = None
    for line in open(path):
        toks = line.split()
        if not toks: continue
        n = 0
        while n < len(toks) and NUM.match(toks[-1 - n]): n += 1
        lab = ' '.join(toks[:len(toks) - n]).replace('Election', '').replace('Day', '').strip()
        if n == ncols:
            vals = [int(t.replace(',', '')) for t in toks[-ncols:]]
            if lab == 'Absentee': rows[cur]['abs'] = vals
            elif lab == 'Total':
                if cur in rows and 'tot' not in rows[cur]: rows[cur]['tot'] = vals
            elif lab in COUNTIES or lab == 'TOTAL': cur = lab; rows[cur] = {'ed': vals}
            elif lab == '': pend = vals
        elif n == 0 and lab in COUNTIES:
            cur = lab; rows[cur] = {'ed': pend}; pend = None
    for c in COUNTIES:
        r = rows[c]; assert [a + b for a, b in zip(r['ed'], r['abs'])] == r['tot'], c
    return {c: rows[c]['tot'] for c in COUNTIES}

def turnout(path):
    t = {}
    for line in open(path):
        m = re.match(r"^\s*([A-Z][A-Za-z' ]+?)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)%", line)
        if m and m.group(1).strip() in COUNTIES + ['Total']:
            t[m.group(1).strip()] = int(m.group(4).replace(',', ''))
    return t

reg = pd.read_csv(os.path.join(SRC, 'state_of_iowa_monthly_voter_registration_totals_by_county_1013_rows.csv'))
def regyear(date):
    x = reg[reg.report_date == date].set_index('county').fillna(0)
    return (x.dem_active + x.dem_inactive).astype(int), x.grand_total.astype(int)

cyc = {}
for y, ncol, cand in (('2018', 8, 'Hubbell (D) vs Reynolds (R)'), ('2022', 7, 'DeJear (D) vs Reynolds (R)')):
    g = canvass(os.path.join(SRC, f'gov{y[2:]}.txt'), ncol); b = turnout(os.path.join(SRC, f'ia{y}_turnout.txt'))
    dr, tr = regyear(f'{y}-11-01')
    df = pd.DataFrame({'county': COUNTIES})
    df['Dv'] = df.county.map(lambda c: g[c][1]); df['Rv'] = df.county.map(lambda c: g[c][0])
    df['ballots'] = df.county.map(b); df['demreg'] = df.county.map(dr); df['totreg'] = df.county.map(tr)
    assert df.ballots.sum() == b['Total']
    cyc[y] = df
cyc['2026'] = g26.reset_index()[['county', 'Dv', 'Rv', 'ballots', 'demreg', 'totreg']]

def r4(x): return float(np.sign(x) * np.floor(abs(x) * 10000 + 0.5) / 10000)
L26 = (frames['governor'].line.iloc[0] - 0, )
m26 = json.load(open(os.path.join(R, 'verification', 'pass1.json')))['results']['governor']
hist = []; per = {}
for y, df in cyc.items():
    df = df.copy()
    df['D'] = 100 * df.demreg / df.totreg; df['S'] = 100 * df.Dv / df.ballots; df['G'] = df.S - df.D
    m_raw, b_raw = np.polyfit(df.D / 100, df.G, 1); m, b = r4(m_raw), r4(b_raw)
    yhat = m * df.D / 100 + b
    r2 = 1 - ((df.G - yhat) ** 2).sum() / ((df.G - df.G.mean()) ** 2).sum()
    rem_pts = (df.G - m * df.D / 100).clip(lower=0)
    rem = np.floor(rem_pts / 100 * df.ballots + 0.5).astype(int)
    rem26line = np.floor((df.G - m26['m'] * df.D / 100).clip(lower=0) / 100 * df.ballots + 0.5).astype(int)
    df['removal'] = rem; per[y] = df
    D_, R_, B_ = int(df.Dv.sum()), int(df.Rv.sum()), int(df.ballots.sum())
    hist.append(dict(cycle=y, m=m, b=b, r2=round(float(r2), 4), county_mean_G=round(float(df.G.mean()), 2),
                     counties_G_pos=int((df.G > 0).sum()),
                     pooled_G=round(100 * D_ / B_ - 100 * int(df.demreg.sum()) / int(df.totreg.sum()), 2),
                     zeroed=int(((df.G - m * df.D / 100) < 0).sum()),
                     removal_own_line=int(rem.sum()), removal_with_2026_line=int(rem26line.sum()),
                     D=D_, R=R_, margin=D_ - R_, margin_off=D_ - R_ - 2 * int(rem.sum()), ballots=B_))
H = pd.DataFrame(hist); H.to_csv(os.path.join(R, 'data', 'IA_historical_governor_same_equation.csv'), index=False)
print(H.to_string())

# ---- saturation check: quartiles of 2022 Dem registration share, and congressional district
cd = json.load(open(os.path.join(SRC, 'county_to_cd.json')))
s = pd.DataFrame({'county': COUNTIES})
for y in ('2018', '2022', '2026'):
    d = per[y].set_index('county')
    s[f'Dv{y}'] = s.county.map(d.Dv); s[f'demreg{y}'] = s.county.map(d.demreg); s[f'ballots{y}'] = s.county.map(d.ballots)
    s[f'G{y}'] = s.county.map(d.G); s[f'rem{y}'] = s.county.map(d.removal); s[f'R{y}'] = s.county.map(d.D)
s['cd'] = s.county.map(cd)
s['q22'] = pd.qcut(s.R2022.rank(method='first'), 4, labels=['Q1 lowest Dem reg', 'Q2', 'Q3', 'Q4 highest Dem reg (baseline)'])
def agg(g):
    return pd.Series(dict(counties=len(g),
        dem_reg_share_2022=round(100 * g.demreg2022.sum() / g.county.map(per['2022'].set_index('county').totreg).sum(), 2),
        dem_votes_2022=int(g.Dv2022.sum()), dem_votes_2026=int(g.Dv2026.sum()),
        dem_vote_change_pct=round(100 * (g.Dv2026.sum() / g.Dv2022.sum() - 1), 1),
        dem_reg_change_pct=round(100 * (g.demreg2026.sum() / g.demreg2022.sum() - 1), 1),
        dem_votes_per_dem_registrant_2022=round(g.Dv2022.sum() / g.demreg2022.sum(), 3),
        dem_votes_per_dem_registrant_2026=round(g.Dv2026.sum() / g.demreg2026.sum(), 3),
        mean_dG_2018_2022=round(float((g.G2022 - g.G2018).mean()), 2),
        mean_dG_2022_2026=round(float((g.G2026 - g.G2022).mean()), 2),
        share_of_state_removal_2022=round(100 * g.rem2022.sum() / s.rem2022.sum(), 1),
        share_of_state_removal_2026=round(100 * g.rem2026.sum() / s.rem2026.sum(), 1),
        share_of_state_ballots_2026=round(100 * g.ballots2026.sum() / s.ballots2026.sum(), 1)))
Q = s.groupby('q22', observed=True).apply(agg).reset_index().rename(columns={'q22': 'group'})
C = s.groupby('cd').apply(agg).reset_index().rename(columns={'cd': 'group'}); C['group'] = 'CD' + C.group.astype(str)
SAT = pd.concat([Q, C]); SAT.to_csv(os.path.join(R, 'data', 'IA_saturation_check_governor.csv'), index=False)
print(SAT.to_string())
corr = dict(
    corr_R2022_vs_dem_vote_change_pct=float(np.corrcoef(s.R2022, 100 * (s.Dv2026 / s.Dv2022 - 1))[0, 1]),
    corr_R2022_vs_dG_2022_2026=float(np.corrcoef(s.R2022, s.G2026 - s.G2022)[0, 1]),
    corr_R2018_vs_dG_2018_2022=float(np.corrcoef(s.R2018, s.G2022 - s.G2018)[0, 1]),
    counties_dem_votes_exceed_dem_registrants_2022=int((s.Dv2022 > s.demreg2022).sum()),
    counties_dem_votes_exceed_dem_registrants_2026=int((s.Dv2026 > s.demreg2026).sum()),
    counties_dem_votes_exceed_dem_registrants_2018=int((s.Dv2018 > s.demreg2018).sum()))
print(corr)
json.dump(dict(history=hist, saturation=json.loads(SAT.to_json(orient='records')), corr=corr),
          open(os.path.join(R, 'verification', 'historical_pass1.json'), 'w'), indent=1)
s.to_pickle('/tmp/ia_sat.pkl')
