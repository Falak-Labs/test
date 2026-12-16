import math, numpy as np
FPS = 30
def simulate(gap_deg, v0, spin, nr=10, r0=90, dr=28, g=700.0, vmin=430.0, br=14, max_t=70.0, seed=0, gaps=None):
    # gaps: optional list of gap degrees per ring (inner first), e.g. shrinking gaps; overrides gap_deg
    rng = np.random.default_rng(seed)
    rings = [dict(r=r0 + i * dr, gap=math.radians(gaps[i] if gaps else gap_deg), rot=rng.random() * 6.28, w=spin * (0.85 + 0.1 * i) * (1 if i % 2 == 0 else -1), alive=True) for i in range(nr)]
    p = np.array([0.0, -20.0]); v = np.array(v0, float)
    events = []; frames = []; steps = 10; dt = 1 / FPS / steps; t = 0.0; trail = []; esc = None
    while t < max_t:
        for _ in range(steps):
            v[1] += g * dt; p += v * dt
            for r in rings: r['rot'] += r['w'] * dt
            inner = next((r for r in rings if r['alive']), None)
            if inner is not None:
                d = math.hypot(p[0], p[1])
                if d + br >= inner['r']:
                    ang = math.atan2(p[1], p[0]); rel = (ang - inner['rot']) % (2 * math.pi)
                    if rel < inner['gap'] and d + br < inner['r'] + 24:
                        inner['alive'] = False; events.append((t, 'break', rings.index(inner)))
                    else:
                        n = p / d; vn = v @ n
                        if vn > 0:
                            v = v - 2 * vn * n; sp = math.hypot(v[0], v[1]); v = v / sp * max(sp, vmin)
                            events.append((t, 'bounce', rings.index(inner)))
                        p = n * (inner['r'] - br - 0.5)
            elif esc is None: esc = t
            t += dt
        trail.append(p.copy()); trail = trail[-12:]
        frames.append(dict(p=p.copy(), trail=[q.copy() for q in trail], rings=[(r['r'], r['rot'], r['gap'], r['alive']) for r in rings], t=t,
                           left=sum(r['alive'] for r in rings)))
        if esc is not None and t > esc + 0.5: break
    return frames, events, esc
