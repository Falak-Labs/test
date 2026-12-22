import sys, json, numpy as np
from race_sim import simulate
res = []
rng = np.random.default_rng(int(sys.argv[1]))
for k in range(int(sys.argv[2])):
    gap = float(rng.uniform(30, 42)); spin = float(rng.uniform(0.5, 1.1)); sd = int(rng.integers(0, 10000))
    va = [float(rng.uniform(-300, 300)), float(rng.uniform(-200, 0))]
    fr, ev, esc = simulate(gap, va, spin, seed=sd)
    if esc: res.append(dict(gap=gap, spin=spin, seed=sd, v0=va, esc=esc, left=[f['left'] for f in fr[::30]]))
json.dump(res, open(f'/tmp/race_{sys.argv[1]}.json', 'w'))
print(len(res), sorted(round(r['esc'], 1) for r in res))
