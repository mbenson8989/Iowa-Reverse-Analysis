"""Plain-language graphics: one per race, statewide totals by race, top-ten counties."""
import json, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = os.path.join(R, 'graphics')
res = json.load(open(os.path.join(R, 'verification', 'pass1.json')))['results']
BG, FG, SUB, BLUE, RED, GREY, FOOT = '#0b0b0d', 'white', '#b5b5b5', '#2f7bff', '#ff3333', '#55575c', '#1c1c20'
TITLE = 'when you remove the injection equation / share injection, this is what happens'
SRC = 'Source: Iowa Secretary of State · 2026 unofficial (ENR v387428; state canvass not yet complete)'
REG = 'Measured against Iowa Democratic registration (SOS, Nov 1, 2026) · A hypothesis to examine'
SHORT = {'senate': 'U.S. Senate', 'governor': 'Governor', 'secretary_of_state': 'Secretary of State', 'auditor': 'Auditor of State',
         'treasurer': 'Treasurer of State', 'agriculture': 'Secretary of Agriculture', 'attorney_general': 'Attorney General'}
def last(n): return n.split(' and ')[0].split()[-1]
def canvas():
    f = plt.figure(figsize=(10.24, 10.24), dpi=200); f.patch.set_facecolor(BG)
    ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.add_patch(Rectangle((0, 0), 1, 0.05, color=FOOT)); ax.text(0.5, 0.025, SRC, color=SUB, ha='center', va='center', fontsize=10.5)
    return f, ax
def bar(ax, y, d, r, dn, rn):
    x0, w, h = 0.06, 0.88, 0.09; other = max(0.0, 100 - d - r)
    ax.add_patch(Rectangle((x0, y), w * d / 100, h, color=BLUE))
    ax.add_patch(Rectangle((x0 + w * d / 100, y), w * other / 100, h, color=GREY))
    ax.add_patch(Rectangle((x0 + w * (d + other) / 100, y), w * r / 100, h, color=RED))
    ax.plot([0.5, 0.5], [y - 0.01, y + h + 0.01], color='white', ls='--', lw=1.5)
    ax.text(x0 + 0.012, y + h / 2, f'{dn} {d:.2f}%', color='white', fontsize=19, weight='bold', va='center')
    ax.text(x0 + w - 0.012, y + h / 2, f'{rn} {r:.2f}%', color='white', fontsize=19, weight='bold', va='center', ha='right')
    m = d - r; wn, col = (dn, BLUE) if m > 0 else (rn, RED)
    ax.text(0.5, y - 0.035, f'{wn} wins by {abs(m):.2f} pts', color=col, fontsize=21, weight='bold', ha='center', va='center')
for i, (k, r) in enumerate(res.items(), 1):
    f, ax = canvas(); dn, rn = last(r['D_cand']), last(r['R_cand'])
    ax.text(0.5, 0.955, TITLE, color=FG, fontsize=14.5, weight='bold', ha='center', va='center')
    ax.text(0.5, 0.905, f'IOWA {SHORT[k].upper()}', color=FG, fontsize=30, weight='bold', ha='center', va='center')
    ax.text(0.5, 0.862, f"{r['D_cand']} (D)  vs  {r['R_cand']} (R)  ·  2026 unofficial", color=SUB, fontsize=13.5, weight='bold', ha='center', va='center')
    ax.text(0.06, 0.805, 'ACTUALLY WAS (UNOFFICIAL)', color=FG, fontsize=20, weight='bold', va='center')
    bar(ax, 0.68, r['Dpct'], r['Rpct'], dn, rn)
    ax.text(0.06, 0.585, 'WITH THE INJECTION REMOVED', color=FG, fontsize=20, weight='bold', va='center')
    bar(ax, 0.46, r['Dpct_off'], r['Rpct_off'], dn, rn)
    ax.text(0.5, 0.315, f"{r['removal']:,}", color=FG, fontsize=74, weight='bold', ha='center', va='center')
    ax.text(0.5, 0.225, 'votes removed by the injection equation', color=FG, fontsize=25, weight='bold', ha='center', va='center')
    ax.text(0.5, 0.165, 'Removed from the Democrat and moved to the Republican, county by county.\nThis is a hypothesis to examine, not proof.', color=FG, fontsize=14, ha='center', va='center', linespacing=1.5)
    ax.text(0.5, 0.095, f"Iowa line for this race: gap = {r['m']:.4f}(D/100) + {r['b']:.4f}  ·  {REG.split(' · ')[0]}", color=SUB, fontsize=10.5, ha='center', va='center')
    f.savefig(os.path.join(G, f'{i}_IA_{k}_injection_removed.png'), facecolor=BG); plt.close(f)
# statewide totals, one bar per race
f, ax = canvas()
ax.text(0.5, 0.95, 'IOWA 2026:', color=FG, fontsize=32, weight='bold', ha='center', va='center')
ax.text(0.5, 0.905, 'VOTES REMOVED BY THE INJECTION EQUATION', color=FG, fontsize=23, weight='bold', ha='center', va='center')
ax.text(0.5, 0.865, 'One bar per race · 2026 unofficial', color=SUB, fontsize=14, weight='bold', ha='center', va='center')
mx = max(r['removal'] for r in res.values()); y = 0.78
for k, r in res.items():
    w = 0.62 * r['removal'] / mx
    ax.add_patch(Rectangle((0.06, y - 0.028), w, 0.056, color=RED))
    ax.text(0.06, y + 0.047, SHORT[k], color='white', fontsize=15, weight='bold', va='center')
    ax.text(0.06 + w + 0.015, y, f"{r['removal']:,}", color='white', fontsize=22, weight='bold', va='center')
    y -= 0.093
ax.text(0.5, 0.11, 'Each race measured separately. Same voters, so races are not added together.', color=FG, fontsize=13.5, ha='center', va='center')
ax.text(0.5, 0.078, REG, color=SUB, fontsize=11, ha='center', va='center')
f.savefig(os.path.join(G, '8_IA_total_votes_removed_by_race.png'), facecolor=BG); plt.close(f)
# top ten counties: Governor (the locked Iowa equation) + small table for every race
t = pd.read_csv(os.path.join(R, 'master', 'IA_governor_top10_removals.csv'))
f, ax = canvas()
ax.text(0.5, 0.95, 'IOWA GOVERNOR 2026: TOP TEN COUNTIES', color=FG, fontsize=26, weight='bold', ha='center', va='center')
ax.text(0.5, 0.905, 'Votes removed by the injection equation, by county', color=FG, fontsize=18, weight='bold', ha='center', va='center')
ax.text(0.5, 0.865, 'Locked Iowa line: gap = 33.4902(D/100) + 16.1401 · 2026 unofficial', color=SUB, fontsize=13, ha='center', va='center')
mx = t['Removal votes (injected, hypothesis)'].max(); y = 0.8
for _, x in t.iterrows():
    v = x['Removal votes (injected, hypothesis)']; w = 0.42 * v / mx
    ax.add_patch(Rectangle((0.27, y - 0.026), w, 0.052, color=RED))
    ax.text(0.25, y, f"{x.Rank}. {x.County}", color='white', fontsize=17, weight='bold', va='center', ha='right')
    ax.text(0.27 + w + 0.012, y, f"{v:,}  ({x['Removal, pts']:.2f} pts)", color='white', fontsize=16, weight='bold', va='center')
    y -= 0.064
tot = int(t['Removal votes (injected, hypothesis)'].sum())
ax.text(0.5, 0.125, f"Top ten together: {tot:,} of {res['governor']['removal']:,} votes removed statewide ({100*tot/res['governor']['removal']:.1f}%)", color=FG, fontsize=14, ha='center', va='center')
ax.text(0.5, 0.085, REG, color=SUB, fontsize=11, ha='center', va='center')
f.savefig(os.path.join(G, '9_IA_governor_top10_counties.png'), facecolor=BG); plt.close(f)
print(sorted(os.listdir(G)))
