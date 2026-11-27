"""Pass 2 for the historical table and saturation check: plain Python + fractions.
Reads county counts from the Iowa-Election-Analysis 99-county table (built from the same SOS
canvass, turnout and registration files by a different, separately verified program) and
2026 from this repo's pass2.json; recomputes everything and compares with pass 1."""
import csv, json, os, sys
from fractions import Fraction as F
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {r['county']: r for r in csv.DictReader(open(os.path.join(R, 'data', 'IA_99_county_governor_2018_2022_2026_inputs.csv')))}
p2 = json.load(open(os.path.join(R, 'verification', 'pass2.json')))['governor']['counties']
cdmap = json.load(open(os.path.join(R, 'sources', 'county_to_cd.json')))
for c, r in rows.items():
    assert int(r['D26']) == p2[c]['Dv'] and int(r['ballots26']) == p2[c]['ballots'] and int(r['demreg26']) == p2[c]['demreg']
def hu(q): return int((q * 2 + 1) // 2) if q >= 0 else -int((-q * 2 + 1) // 2)
def r4(q): return F(hu(q * 10000), 10000)
H = {}; REM = {}
for y in ('18', '22', '26'):
    C = sorted(rows)
    Dv = {c: int(rows[c]['D' + y]) for c in C}; Rv = {c: int(rows[c]['Rep' + y]) for c in C} if y != '18' else None
    b = {c: int(rows[c]['ballots' + y]) for c in C}; dr = {c: int(rows[c]['demreg' + y]) for c in C}; tr = {c: int(rows[c]['totreg' + y]) for c in C}
    D = {c: F(100 * dr[c], tr[c]) for c in C}; G = {c: F(100 * Dv[c], b[c]) - D[c] for c in C}
    xs = [D[c] / 100 for c in C]; ys = [G[c] for c in C]; n = len(C); mx = sum(xs) / n; my = sum(ys) / n
    m = sum((x - mx) * (yy - my) for x, yy in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); bb = my - m * mx
    m, bb = r4(m), r4(bb)
    rem = {c: hu(max(G[c] - m * D[c] / 100, F(0)) / 100 * b[c]) for c in C}
    REM[y] = rem
    sse = sum((G[c] - m * D[c] / 100 - bb) ** 2 for c in C); sst = sum((g - my) ** 2 for g in ys)
    H['20' + y] = dict(m=float(m), b=float(bb), r2=round(float(1 - sse / sst), 4), county_mean_G=round(float(my), 2),
                       counties_G_pos=sum(1 for g in ys if g > 0), removal_own_line=sum(rem.values()),
                       zeroed=sum(1 for c in C if G[c] - m * D[c] / 100 < 0), D=sum(Dv.values()), ballots=sum(b.values()))
p1 = json.load(open(os.path.join(R, 'verification', 'historical_pass1.json')))
checks = bad = 0; ex = []
for h in p1['history']:
    for k, v in H[h['cycle']].items():
        checks += 1
        if (abs(h[k] - v) > 1e-9) if isinstance(v, float) else h[k] != v: bad += 1; ex.append((h['cycle'], k, h[k], v))
# saturation: CD groups, recomputed
for g in p1['saturation']:
    if not str(g['group']).startswith('CD'): continue
    cs = [c for c in rows if 'CD%d' % cdmap[c] == g['group']]
    s = lambda k: sum(int(rows[c][k]) for c in cs)
    vals = dict(counties=len(cs), dem_votes_2022=s('D22'), dem_votes_2026=s('D26'),
                share_of_state_removal_2022=round(100 * sum(REM['22'][c] for c in cs) / sum(REM['22'].values()), 1),
                share_of_state_removal_2026=round(100 * sum(REM['26'][c] for c in cs) / sum(REM['26'].values()), 1))
    for k, v in vals.items():
        checks += 1
        if abs(g[k] - v) > 1e-9: bad += 1; ex.append((g['group'], k, g[k], v))
out = dict(checks=checks, mismatches=bad, examples=ex[:10])
json.dump(out, open(os.path.join(R, 'verification', 'historical_compare.json'), 'w'), indent=1)
print(out); sys.exit(1 if bad else 0)
