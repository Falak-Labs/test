"""Find a race for race.py: simulate many random balls with one rule set, pick a winner that escapes in the window,
runners-up 1 (and 1-2) rings away at that moment, with the most lead changes.
usage: python3 race_find.py rule.json out_pick.json [n_sims] [seed]
rule.json: {"balls": 2|3, "nr": 10, "r0": 90, "dr": 28, "gap": [30, 42] or "shrink": [start, end] (gap degrees per ring,
inner to outer), "spin": [0.5, 1.1], "win": [46, 52]}"""
import sys, json, math
import numpy as np
from multiprocessing import Pool
from race_sim import simulate, FPS

R = json.load(open(sys.argv[1]))
N = int(sys.argv[3]) if len(sys.argv) > 3 else 160
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 1

def gaps_for(rng):
    if 'shrink' in R:
        a, b = R['shrink']; j = float(rng.uniform(-2, 2))
        return None, [a + j + (b - a) * i / (R['nr'] - 1) for i in range(R['nr'])]
    return float(rng.uniform(*R['gap'])), None

def one(k):
    rng = np.random.default_rng(SEED * 100000 + k)
    gap, gaps = gaps_for(rng)
    spin = float(rng.uniform(*R.get('spin', [0.5, 1.1]))); sd = int(rng.integers(0, 10000))
    v0 = [float(rng.uniform(-300, 300)), float(rng.uniform(-200, 0))]
    fr, ev, esc = simulate(gap if gap is not None else 0, v0, spin, nr=R['nr'], r0=R['r0'], dr=R['dr'], seed=sd, gaps=gaps, max_t=R['win'][1] + 8)
    return dict(gap=gap, gaps=gaps, spin=spin, seed=sd, v0=v0, esc=esc, left=[f['left'] for f in fr])

def leads(series, upto):
    last = None; n = 0
    for i in range(upto):
        vals = [s[min(i, len(s) - 1)] for s in series]; m = min(vals)
        if vals.count(m) == 1:
            w = vals.index(m)
            if last is not None and w != last: n += 1
            last = w
    return n

if __name__ == '__main__':
    with Pool(4) as p: res = p.map(one, range(N))
    lo, hi = R['win']
    wins = [r for r in res if r['esc'] and lo <= r['esc'] <= hi]
    print(len(res), 'sims;', len(wins), 'possible winners; escapes:', sorted(round(r['esc'], 1) for r in res if r['esc'])[:40])
    best = None
    for w in wins:
        i = int(w['esc'] * FPS) - 1
        at = lambda r: r['left'][min(i, len(r['left']) - 1)]
        ones = [r for r in res if r is not w and at(r) == 1 and (not r['esc'] or r['esc'] > w['esc'] + 0.5)]
        if R['balls'] == 2:
            for l in ones:
                n = leads([w['left'], l['left']], i)
                if best is None or n > best[0]: best = (n, [w, l])
        else:
            twos = [r for r in res if r is not w and at(r) in (1, 2) and (not r['esc'] or r['esc'] > w['esc'] + 0.5)]
            for l in ones:
                for m in twos:
                    if m is l: continue
                    n = leads([w['left'], l['left'], m['left']], i)
                    if best is None or n > best[0]: best = (n, [w, l, m])
    if not best: sys.exit('no race found: widen the rule or run more sims')
    print('lead changes', best[0], 'winner esc', round(best[1][0]['esc'], 2))
    json.dump([{k: v for k, v in r.items() if k != 'left'} | {'left': r['left'][::30]} for r in best[1]], open(sys.argv[2], 'w'))
