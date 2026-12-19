# Rough forced alignment without a model: voiced-time clock + snapping sentence starts to pauses.
import sys, json, subprocess, numpy as np, re
SR = 16000; HOP = 160
def load(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768
def env(x):
    n = len(x) // HOP; f = x[:n * HOP].reshape(n, HOP)
    db = 10 * np.log10((f ** 2).mean(1) + 1e-10)
    k = np.ones(3) / 3; return np.convolve(db, k, 'same')
def weight(w):
    core = re.sub(r'[^\w]', '', w)
    d = sum(4 if c.isdigit() else 1 for c in core)
    return d + 2.0
def align(mp3, text, mingap=0.10):
    x = load(mp3); db = env(x); T = len(db) * HOP / SR
    thr = np.percentile(db, 95) - 32
    voiced = db > thr
    # gaps
    gaps = []; i = 0; n = len(voiced)
    while i < n:
        if not voiced[i]:
            j = i
            while j < n and not voiced[j]: j += 1
            if (j - i) * HOP / SR >= mingap: gaps.append((i * HOP / SR, j * HOP / SR))
            i = j
        else: i += 1
    first = np.argmax(voiced) * HOP / SR
    last = (n - np.argmax(voiced[::-1])) * HOP / SR
    toks = text.split(); w = np.array([weight(t) for t in toks])
    vt = np.cumsum(voiced) * HOP / SR  # voiced clock at each frame
    times = np.arange(n) * HOP / SR
    def place(i0, i1, t0, t1):
        # distribute tokens i0..i1-1 over voiced time in [t0, t1)
        a = int(t0 * SR / HOP); b = max(a + 1, int(t1 * SR / HOP))
        v0 = vt[a - 1] if a > 0 else 0; v1 = vt[min(b, n) - 1]
        cw = np.concatenate([[0], np.cumsum(w[i0:i1])]); cw = cw / cw[-1]
        out = []
        for k in range(i1 - i0):
            target = v0 + cw[k] * (v1 - v0)
            idx = a + np.searchsorted(vt[a:b], target + 1e-6)
            out.append(times[min(idx, n - 1)])
        return out
    # DP: match punctuation boundaries to pauses so that the speech rate stays even
    tf = lambda t: int(min(n - 1, max(0, t * SR / HOP)))
    gl = [(g0, g1) for g0, g1 in gaps if g0 > first + 0.05 and g1 < last - 0.05]
    cw = np.concatenate([[0], np.cumsum(w)])
    rate = (vt[tf(last)] - vt[tf(first)]) / cw[-1]
    bnd = [k + 1 for k in range(len(toks) - 1) if toks[k][-1] in '.?!؟,،:']
    skip = {k: (3.0 if toks[k - 1][-1] in '.?!؟' else 0.6) for k in bnd}
    # nodes: start (token 0 @ first), each (boundary, gap), end (len @ last)
    nodes = [(0, first, first)] + [(k, g0, g1) for k in bnd for (g0, g1) in gl] + [(len(toks), last, last)]
    nodes.sort(key=lambda z: (z[0], z[1]))
    best = [None] * len(nodes); best[0] = (0.0, -1)
    for b in range(1, len(nodes)):
        kb, g0b, g1b = nodes[b]
        for a in range(b):
            if best[a] is None: continue
            ka, g0a, g1a = nodes[a]
            if ka >= kb or g1a >= g0b: continue
            v = vt[tf(g0b)] - vt[tf(g1a)]
            exp = (cw[kb] - cw[ka]) * rate
            c = (np.log(max(v, 0.05) / exp)) ** 2 * (kb - ka) * 2
            c += sum(skip[k] for k in bnd if ka < k < kb)
            tot = best[a][0] + c
            if best[b] is None or tot < best[b][0]: best[b] = (tot, a)
    path = []; b = len(nodes) - 1
    while b >= 0: path.append(b); b = best[b][1]
    path = path[::-1]
    anchors = {nodes[p][0]: nodes[p][2] for p in path}
    anchors[len(toks)] = last; anchors[0] = first
    ks = sorted(anchors)
    st = []
    for a, b in zip(ks, ks[1:]): st += place(a, b, anchors[a], anchors[b])
    words = [[t, round(float(s), 3), 0] for t, s in zip(toks, st)]
    for i in range(len(words)): words[i][2] = round(float(words[i + 1][1] - 0.04 if i + 1 < len(words) else last), 3)
    return words
if __name__ == '__main__':
    mp3, txt, out = sys.argv[1:4]
    ws = align(mp3, open(txt).read().strip())
    json.dump(ws, open(out, 'w'), ensure_ascii=False)
    print(out, len(ws), ws[-1][2])
