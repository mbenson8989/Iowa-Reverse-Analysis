"""Pass 2 (independent recomputation) of the Iowa 2026* full reversal.
Plain Python, csv module, exact fractions. No pandas/numpy.
Different parser from pass 1: county rows are found with a regex (name = leading
non-digit text), candidate columns and party come from the SOS summary.json
(CH/P lists), and each race is located by its contest title in summary.json.
Every race's county sums are checked against the SOS statewide summary totals.
"""
import csv, json, os, re
from fractions import Fraction as F

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, 'sources'); ENR = os.path.join(SRC, 'enr2026_v387428')
TITLES = {'senate': 'United States Senator', 'governor': 'Governor and Lt. Governor',
          'secretary_of_state': 'Secretary of State', 'auditor': 'Auditor of State',
          'treasurer': 'Treasurer of State', 'agriculture': 'Secretary of Agriculture',
          'attorney_general': 'Attorney General'}

summary = {c['C']: c for c in json.load(open(os.path.join(ENR, 'json_en_summary.json')))}
text = open(os.path.join(ENR, 'detailtxt', 'detail.txt'), newline='').read().replace('\r\n', '\n').replace('\r', '\n')
lines = text.split('\n')
ROW = re.compile(r"^([A-Za-z][A-Za-z.' ]*?):?\s+((?:\d+\s*)+)$")

def rows_after(idx):
    out = {}
    for l in lines[idx:]:
        m = ROW.match(l.rstrip())
        if not m:
            if out: break
            continue
        out[m.group(1).strip()] = [int(t) for t in m.group(2).split()]
    return out

# ballots: first table, columns Registered, Ballots, (turnout % is not digits-only -> parse separately)
ballots = {}
start = next(i for i, l in enumerate(lines) if 'Ballots Cast' in l)
for l in lines[start + 1:]:
    m = re.match(r"^([A-Za-z][A-Za-z.' ]*?):?\s+(\d+)\s+(\d+)\s+\d+\.\d+%\s*$", l.rstrip())
    if not m: break
    ballots[m.group(1).strip()] = int(m.group(3))
btotal = ballots.pop('Total')
assert len(ballots) == 99 and sum(ballots.values()) == btotal

def race(key):
    title = TITLES[key]; s = summary[title]
    ch, party, V = s['CH'], s['P'], s['V']
    di, ri = party.index('DEM'), party.index('REP')
    assert party.count('DEM') == 1 and party.count('REP') == 1
    hi = next(i for i, l in enumerate(lines) if l.strip().startswith(title + ' ('))
    rows = rows_after(hi + 2)
    tot = rows.pop('Totals')
    n = len(ch)
    def cand(vals, k): return vals[1 + 3 * k + 2]
    for c, v in rows.items():
        assert len(v) in (1 + 3 * n, 2 + 3 * n), (key, c)
    out = {c: dict(D=cand(v, di), R=cand(v, ri), A=sum(cand(v, k) for k in range(n))) for c, v in rows.items()}
    assert set(out) == set(ballots), key
    assert sum(o['D'] for o in out.values()) == V[di] == cand(tot, di)
    assert sum(o['R'] for o in out.values()) == V[ri] == cand(tot, ri)
    assert sum(o['A'] for o in out.values()) == sum(V)
    return out, ch[di], ch[ri], dict(D=V[di], R=V[ri], A=sum(V))

# registration (Nov 1, 2026) via csv
dem, tot = {}, {}
with open(os.path.join(SRC, 'state_of_iowa_monthly_voter_registration_totals_by_county_1013_rows.csv')) as fh:
    for r in csv.DictReader(fh):
        if r['report_date'] != '2026-11-01': continue
        n = lambda k: int(r[k]) if r[k].strip() else 0
        dem[r['county']] = n('dem_active') + n('dem_inactive'); tot[r['county']] = n('grand_total')
assert set(dem) == set(ballots)
pop = {}
with open(os.path.join(SRC, 'co-est2025-alldata_iowa.csv'), encoding='latin-1') as fh:
    for r in csv.DictReader(fh):
        if r['STATE'] == '19' and r['COUNTY'] != '000':
            pop[r['CTYNAME'][:-len(' County')]] = int(r['POPESTIMATE2025'])
assert set(pop) == set(ballots)
order = sorted(ballots, key=lambda c: -pop[c])

def half_up(q):
    return int((q * 2 + 1) // 2) if q >= 0 else -int((-q * 2 + 1) // 2)
def r4(q): return F(half_up(q * 10000), 10000)

D = {c: F(100 * dem[c], tot[c]) for c in ballots}
out = {}
for key in TITLES:
    v, dn, rn, st = race(key)
    S = {c: F(100 * v[c]['D'], ballots[c]) for c in ballots}
    G = {c: S[c] - D[c] for c in ballots}
    xs = [D[c] / 100 for c in ballots]; ys = [G[c] for c in ballots]; N = len(xs)
    mx, my = sum(xs) / N, sum(ys) / N
    m_ex = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    b_ex = my - m_ex * mx
    m, b = r4(m_ex), r4(b_ex)
    cty = {}
    for c in order:
        line = m * D[c] / 100 + b
        resid = G[c] - line
        full = resid + b
        pts = full if full > 0 else F(0)
        exact = pts / 100 * ballots[c]
        rem = half_up(exact)
        cty[c] = dict(pop_rank=order.index(c) + 1, ballots=ballots[c], demreg=dem[c], totreg=tot[c],
                      Dv=v[c]['D'], Rv=v[c]['R'], allv=v[c]['A'], S=S[c], G=G[c], line=line, resid=resid,
                      full=full, removal_pts=pts, removal_exact=exact, removal=rem,
                      Dv_off=v[c]['D'] - rem, Rv_off=v[c]['R'] + rem,
                      win_off='D' if v[c]['D'] - rem > v[c]['R'] + rem else ('R' if v[c]['R'] + rem > v[c]['D'] - rem else 'Tie'))
    REM = sum(x['removal'] for x in cty.values())
    out[key] = dict(m=m, b=b, m_exact=float(m_ex), b_exact=float(b_ex), D_cand=dn, R_cand=rn,
                    D=st['D'], R=st['R'], all=st['A'], removal=REM, margin=st['D'] - st['R'],
                    margin_off=st['D'] - st['R'] - 2 * REM, D_off=st['D'] - REM, R_off=st['R'] + REM,
                    zeroed=sum(1 for x in cty.values() if x['full'] < 0), counties=cty)

def ser(o):
    if isinstance(o, F): return float(o)
    raise TypeError
json.dump(out, open(os.path.join(R, 'verification', 'pass2.json'), 'w'), indent=1, default=ser)
for k, r in out.items():
    print(f"{k:18s} m={float(r['m']):9.4f} b={float(r['b']):8.4f} removal={r['removal']:,} margin={r['margin']:+,} off={r['margin_off']:+,} zeroed={r['zeroed']}")
