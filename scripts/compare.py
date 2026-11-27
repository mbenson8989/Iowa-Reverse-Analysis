"""Compare pass 1 and pass 2 cell by cell, all 99 counties x 7 races."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p1 = json.load(open(os.path.join(R, 'verification', 'pass1.json')))
p2 = json.load(open(os.path.join(R, 'verification', 'pass2.json')))
INT = ['pop_rank', 'ballots', 'demreg', 'totreg', 'Dv', 'Rv', 'allv', 'removal', 'Dv_off', 'Rv_off']
FLT = ['S', 'G', 'line', 'resid', 'full', 'removal_pts', 'removal_exact']
STR = ['win_off']
SUMI = ['D', 'R', 'all', 'removal', 'margin', 'margin_off', 'D_off', 'R_off', 'zeroed']
SUMF = ['m', 'b']
rep = {}; total = bad = 0
for race in p2:
    a = {r['county']: r for r in p1['counties'][race]}; b = p2[race]['counties']
    n = mm = 0; ex = []
    assert set(a) == set(b) and len(a) == 99
    for c in b:
        for k in INT + STR:
            n += 1
            if a[c][k] != b[c][k]: mm += 1; ex.append((c, k, a[c][k], b[c][k]))
        for k in FLT:
            n += 1
            if abs(float(a[c][k]) - float(b[c][k])) > 1e-9: mm += 1; ex.append((c, k, a[c][k], b[c][k]))
    sn = sm = 0
    for k in SUMI:
        sn += 1
        if p1['results'][race][k] != p2[race][k]: sm += 1; ex.append(('STATE', k, p1['results'][race][k], p2[race][k]))
    for k in SUMF:
        sn += 1
        if abs(p1['results'][race][k] - p2[race][k]) > 1e-12: sm += 1; ex.append(('STATE', k, p1['results'][race][k], p2[race][k]))
    rep[race] = dict(counties=len(b), county_cells=n, county_mismatches=mm, summary_checks=sn,
                     summary_mismatches=sm, total=n + sn, mismatches=mm + sm, examples=ex[:10])
    total += n + sn; bad += mm + sm
rep['ALL'] = dict(races=len(p2), counties=99, county_race_pairs=99 * len(p2), checks=total, mismatches=bad)
json.dump(rep, open(os.path.join(R, 'verification', 'compare_summary.json'), 'w'), indent=1)
for k, v in rep.items(): print(k, {x: y for x, y in v.items() if x != 'examples'}, v.get('examples', [])[:3])
sys.exit(1 if bad else 0)
