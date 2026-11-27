"""Pass 1 (pipeline) of the Iowa 2026* full reversal.
pandas + numpy. Parses the Iowa SOS ENR detail.txt by fixed-width name field and
whitespace tokens; candidate party from a hard-coded name map (checked against the
SOS summary.json in pass 2, not here).
Injection (removal) per county = residual from the race's own Iowa line + Iowa offset
  = G - (m*D/100 + b) + b,  G = S - D,  S = Dem votes / ballots cast * 100,
  D = Dem registered / all registered * 100 (active + inactive, SOS Nov 1, 2026).
Negative removals are set to 0. Votes = removal/100 * ballots cast, rounded half-up.
"""
import csv, json, os, re
import numpy as np, pandas as pd

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, 'sources'); ENR = os.path.join(SRC, 'enr2026_v387428')
RACES = [  # key, ENR contest title, label, D candidate, R candidate
    ('senate', 'United States Senator', 'U.S. Senate', 'Josh Turek', 'Ashley Hinson'),
    ('governor', 'Governor and Lt. Governor', 'Governor', 'Rob Sand', 'Zach Lahn'),
    ('secretary_of_state', 'Secretary of State', 'Secretary of State', 'Ryan Peterman', 'Paul D. Pate'),
    ('auditor', 'Auditor of State', 'Auditor of State', 'Taylor Wettach', 'Chris Cournoyer'),
    ('treasurer', 'Treasurer of State', 'Treasurer of State', 'John Norwood', 'Roby Smith'),
    ('agriculture', 'Secretary of Agriculture', 'Secretary of Agriculture', 'Chris Jones', 'Mike Naig'),
    ('attorney_general', 'Attorney General', 'Attorney General', 'Nate Willems', 'Brenna Bird'),
]

L = open(os.path.join(ENR, 'detailtxt', 'detail.txt')).read().replace('\r', '').split('\n')
# ballots cast table
i0 = next(k for k, l in enumerate(L) if l.startswith('County') and 'Ballots Cast' in l)
ballots = {}
for l in L[i0 + 1:]:
    m = re.match(r"^(.+?)\s{2,}(\d+)\s+(\d+)\s+([\d.]+)%", l)
    if not m: break
    ballots[m.group(1).strip().rstrip(':')] = int(m.group(3))
B_TOTAL = ballots.pop('Total')
COUNTIES = sorted(ballots); assert len(COUNTIES) == 99 and sum(ballots.values()) == B_TOTAL

def race_block(title, dname, rname):
    j = next(k for k, l in enumerate(L) if l.strip() == title + ' ( 1)')
    hdr = L[j + 1]
    # candidate names are separated by 2+ spaces in the header line
    names = [n for n in re.split(r'\s{2,}', hdr.strip()) if n]
    di = next(k for k, n in enumerate(names) if n.startswith(dname))
    ri = next(k for k, n in enumerate(names) if n.startswith(rname))
    out = {}
    for l in L[j + 3:]:
        name = l[:30].strip().rstrip(':'); v = [int(x) for x in l[30:].split()]
        cand_tot = [v[1 + 3 * k + 2] for k in range(len(names))]
        assert all(v[1 + 3 * k] + v[2 + 3 * k] == v[3 + 3 * k] for k in range(len(names)))
        rec = dict(D=cand_tot[di], R=cand_tot[ri], all=sum(cand_tot), reg=v[0])
        if len(v) == 1 + 3 * len(names) + 1: assert v[-1] == rec['all']
        if name == 'Totals':
            return out, rec, names
        out[name] = rec

# registration Nov 1 2026, population
reg = pd.read_csv(os.path.join(SRC, 'state_of_iowa_monthly_voter_registration_totals_by_county_1013_rows.csv'))
def regyear(date):
    x = reg[reg.report_date == date].set_index('county').fillna(0)
    return pd.DataFrame({'demreg': (x.dem_active + x.dem_inactive).astype(int), 'totreg': x.grand_total.astype(int)})
reg26 = regyear('2026-11-01')
pop = pd.read_csv(os.path.join(SRC, 'co-est2025-alldata_iowa.csv'), encoding='latin-1')
pop = pop[(pop.STATE == 19) & (pop.COUNTY > 0)]
pop = pop.assign(c=pop.CTYNAME.str.replace(' County', '', regex=False)).set_index('c').POPESTIMATE2025
cd = json.load(open(os.path.join(SRC, 'county_to_cd.json')))
assert set(reg26.index) == set(COUNTIES) == set(pop.index) == set(cd)

base = pd.DataFrame({'county': COUNTIES})
base['population'] = base.county.map(pop).astype(int)
base['cd'] = base.county.map(cd).astype(int)
base['ballots'] = base.county.map(ballots)
base['demreg'] = base.county.map(reg26.demreg); base['totreg'] = base.county.map(reg26.totreg)
base['D'] = 100 * base.demreg / base.totreg
base = base.sort_values('population', ascending=False).reset_index(drop=True)
base['pop_rank'] = np.arange(1, 100)

def r4(x): return float(np.floor(x * 10000 + 0.5) / 10000) if x >= 0 else -float(np.floor(-x * 10000 + 0.5) / 10000)
def half_up(x): return int(np.floor(x + 0.5))

results = {}; frames = {}
for key, title, label, dn, rn in RACES:
    cty, tot, names = race_block(title, dn, rn)
    assert set(cty) == set(COUNTIES)
    df = base.copy()
    df['Dv'] = df.county.map(lambda c: cty[c]['D']); df['Rv'] = df.county.map(lambda c: cty[c]['R'])
    df['allv'] = df.county.map(lambda c: cty[c]['all'])
    assert df.Dv.sum() == tot['D'] and df.Rv.sum() == tot['R'] and df.allv.sum() == tot['all']
    df['S'] = 100 * df.Dv / df.ballots
    df['G'] = df.S - df.D
    x = (df.D / 100).values; y = df.G.values
    m_raw, b_raw = np.polyfit(x, y, 1)
    m, b = r4(m_raw), r4(b_raw)
    yhat = m * x + b
    r2 = 1 - ((y - yhat) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    df['line'] = m * df.D / 100 + b
    df['resid'] = df.G - df.line
    df['offset'] = b
    df['full'] = df.resid + b
    df['zeroed'] = df.full < 0
    df['removal_pts'] = df.full.clip(lower=0)
    df['removal_exact'] = df.removal_pts / 100 * df.ballots
    df['removal'] = df.removal_exact.map(half_up)
    assert (df.removal <= df.Dv).all()
    df['from_offset'] = np.where(df.zeroed, 0.0, b / 100 * df.ballots)
    df['from_resid'] = np.where(df.zeroed, 0.0, df.resid / 100 * df.ballots)
    df['Dv_off'] = df.Dv - df.removal; df['Rv_off'] = df.Rv + df.removal
    df['Dpct'] = 100 * df.Dv / df.allv; df['Rpct'] = 100 * df.Rv / df.allv
    df['Dpct_off'] = 100 * df.Dv_off / df.allv; df['Rpct_off'] = 100 * df.Rv_off / df.allv
    df['win'] = np.where(df.Dv > df.Rv, 'D', np.where(df.Rv > df.Dv, 'R', 'Tie'))
    df['win_off'] = np.where(df.Dv_off > df.Rv_off, 'D', np.where(df.Rv_off > df.Dv_off, 'R', 'Tie'))
    df['flip'] = (df.win == 'D') & (df.win_off != 'D')
    frames[key] = df
    REM = int(df.removal.sum())
    D_, R_, A_ = int(df.Dv.sum()), int(df.Rv.sum()), int(df.allv.sum())
    results[key] = dict(label=label, title=title, D_cand=names[[n.startswith(dn) for n in names].index(True)],
        R_cand=names[[n.startswith(rn) for n in names].index(True)],
        m=m, b=b, m_raw=float(m_raw), b_raw=float(b_raw), r2=float(r2),
        D=D_, R=R_, all=A_, ballots=int(df.ballots.sum()), removal=REM,
        removal_from_offset=float(df.from_offset.sum()), removal_from_resid=float(df.from_resid.sum()),
        zeroed=int(df.zeroed.sum()), zeroed_counties=df.county[df.zeroed].tolist(),
        margin=D_ - R_, D_off=D_ - REM, R_off=R_ + REM, margin_off=D_ - R_ - 2 * REM,
        margin_removed_only=D_ - REM - R_,
        Dpct=100 * D_ / A_, Rpct=100 * R_ / A_, Dpct_off=100 * (D_ - REM) / A_, Rpct_off=100 * (R_ + REM) / A_,
        winner='D' if D_ > R_ else 'R', winner_off='D' if D_ - REM > R_ + REM else 'R',
        winner_removed_only='D' if D_ - REM > R_ else 'R',
        counties_flipped=int(df.flip.sum()),
        top10=df.nlargest(10, 'removal')[['county', 'removal']].values.tolist())

json.dump(dict(results=results, counties={k: v[['county', 'pop_rank', 'ballots', 'demreg', 'totreg', 'Dv', 'Rv', 'allv', 'S', 'G', 'line', 'resid', 'full', 'removal_pts', 'removal_exact', 'removal', 'Dv_off', 'Rv_off', 'win_off']].to_dict('records') for k, v in frames.items()}),
          open(os.path.join(R, 'verification', 'pass1.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
pd.to_pickle(frames, '/tmp/ia_rev_frames.pkl')
for k, r in results.items():
    print(f"{k:18s} m={r['m']:9.4f} b={r['b']:8.4f} r2={r['r2']:.3f} D={r['D']:,} R={r['R']:,} margin={r['margin']:+,} removal={r['removal']:,} off-margin={r['margin_off']:+,} zeroed={r['zeroed']} win={r['winner']}->{r['winner_off']} offset%={100*r['removal_from_offset']/r['removal']:.1f}")
