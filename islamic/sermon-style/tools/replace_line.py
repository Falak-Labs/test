"""Replace one line of a voice take with a patch take of that line (vo_take.py --lines-only), cutting only in silence.

  python3 tools/replace_line.py take.wav take.json patch.wav patch.json LINE out.wav out.json

The old line is cut out between the quietest moments of the pauses before and after it (found from the sound itself,
because the word times in the json can be up to 0.15 s off). The patch is trimmed to its speech, levelled to the old
line's loudness, faded at both ends and set in with the same pauses the old line had. Later times shift by the change
in length. Prints the levels across both joins so a leftover click or a clipped word shows up.
"""
import json, re, sys
import numpy as np, soundfile as sf

tw, tj, pw, pj, n, ow, oj = sys.argv[1:8]
n = int(n)
take = json.load(open(tj, encoding="utf-8")); patch = json.load(open(pj, encoding="utf-8"))
y, sr = sf.read(tw); p, psr = sf.read(pw)
assert sr == psr
if y.ndim > 1: y = y.mean(1)
if p.ndim > 1: p = p.mean(1)
L = take["lines"]
TAG = re.compile(r"\[[^\]]*\]")


def quiet_cut(sig, e, s):
    lo, hi = max(0.0, min(e, s) - 0.15), min(len(sig) / sr, max(e, s) + 0.10)
    seg = sig[int(lo * sr):int(hi * sr)]
    win, hop = int(0.03 * sr), int(0.005 * sr)
    best = min(range(0, max(1, len(seg) - win), hop), key=lambda k: float(np.sum(seg[k:k + win] ** 2)))
    return lo + (best + win / 2) / sr


def speech_span(sig):
    """first and last moment (s) where the 10 ms level is within 38 dB of the loud parts"""
    hop = int(0.01 * sr)
    r = np.sqrt(np.convolve(sig ** 2, np.ones(hop) / hop, mode="same") + 1e-12)
    thr = np.percentile(r, 95) * 10 ** (-38 / 20)
    idx = np.where(r > thr)[0]
    return idx[0] / sr, idx[-1] / sr


c1 = 0.0 if n == 1 else quiet_cut(y, L[n - 2]["end"], L[n - 1]["start"])
c2 = len(y) / sr if n == len(L) else quiet_cut(y, L[n - 1]["end"], L[n]["start"])
old = y[int(c1 * sr):int(c2 * sr)]
o1, o2 = speech_span(old)
pre, post = o1, len(old) / sr - o2                 # the old line's own pauses inside the cut
s1, s2 = speech_span(p)
a, b = max(0.0, s1 - 0.03), min(len(p) / sr, s2 + 0.10)
seg = p[int(a * sr):int(b * sr)].copy()
rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-9)
seg *= rms(old[int(o1 * sr):int(o2 * sr)]) / rms(seg)
f = int(0.008 * sr)
seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
lead = max(0.0, pre - 0.03); tail = max(0.0, post - 0.10)
new = np.concatenate([np.zeros(int(lead * sr)), seg, np.zeros(int(tail * sr))])
out = np.concatenate([y[:int(c1 * sr)], new, y[int(c2 * sr):]])
sf.write(ow, out, sr, subtype="PCM_16")
delta = len(new) / sr - (c2 - c1)

# words of the patch from its character timings (audio tags left out)
text = patch["text"]; chars, st, en = patch["chars"], patch["starts"], patch["ends"]
tagged = [False] * len(chars)
for m in TAG.finditer("".join(chars)):
    for k in range(m.start(), m.end()):
        tagged[k] = True
words, cur, t0, t1 = [], "", None, None
for ch, s, e, tg in zip(chars + [" "], st + [0], en + [0], tagged + [False]):
    if ch.isspace() or tg:
        if cur.strip(" .،,:؟?!«»\"'"):
            words.append({"w": cur, "start": t0, "end": t1})
        cur, t0 = "", None
    else:
        cur += ch; t0 = s if t0 is None else t0; t1 = e
off = c1 + lead - a                                 # patch time -> new take time
line = {"text": TAG.sub("", text).strip(), "words": [{"w": w["w"], "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3)} for w in words]}
line["start"], line["end"] = line["words"][0]["start"], line["words"][-1]["end"]
for l in L[n:]:
    l["start"] = round(l["start"] + delta, 3); l["end"] = round(l["end"] + delta, 3)
    for w in l["words"]:
        w["start"] = round(w["start"] + delta, 3); w["end"] = round(w["end"] + delta, 3)
L[n - 1] = line
take["lines"] = L
take["duration"] = round(len(out) / sr, 3)
take.setdefault("patched", []).append({"line": n, "seed": patch.get("seed"), "text": line["text"]})
for k in ("chars", "starts", "ends"):
    take.pop(k, None)                                # character timings no longer match the sound
json.dump(take, open(oj, "w", encoding="utf-8"), ensure_ascii=False)


def levels(t0, t1):
    return [int(round(20 * np.log10(np.sqrt(np.mean(out[int(t * sr):int((t + 0.02) * sr)] ** 2)) + 1e-6))) for t in np.arange(t0, t1, 0.02)]


print(f"line {n} replaced: {c2 - c1:.2f} s -> {len(new) / sr:.2f} s ({delta:+.2f} s); pauses kept: {pre:.2f} s before, {post:.2f} s after")
print("levels across the first join (dB, 20 ms steps):", levels(c1 - 0.2, c1 + lead + 0.25))
print("levels across the second join:", levels(c1 + len(new) / sr - tail - 0.25, c1 + len(new) / sr + 0.3))
