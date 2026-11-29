"""Pick lines out of a recorded take and make a new, shorter take from them (for a short cut from a long video).

  python3 tools/cut_lines.py take.wav take.json "1-3,43-45,69,72" out.wav out.json [--pad 0.35]

Each line is cut in the quietest moment of the pause before and after it, the picked lines are put in the given order
with --pad seconds of silence between them, and the json keeps vo_take's line format (text, start, end, words), so
assemble.py and the episode builders work on the result as on any take. "picked" lists the original line numbers.
"""
import argparse, json
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("wav"); ap.add_argument("json"); ap.add_argument("lines"); ap.add_argument("out_wav"); ap.add_argument("out_json")
ap.add_argument("--pad", type=float, default=0.35)
a = ap.parse_args()

y, SR = sf.read(a.wav)
if y.ndim > 1:
    y = y.mean(1)
meta = json.load(open(a.json, encoding="utf-8"))
L = meta["lines"]
pick = []
for part in a.lines.split(","):
    part = part.strip()
    if not part:
        continue
    lo, _, hi = part.partition("-")
    pick += list(range(int(lo), int(hi or lo) + 1))
assert all(1 <= n <= len(L) for n in pick), f"line numbers must be 1..{len(L)}"


def quiet_cut(e, s):
    lo, hi = max(0.0, min(e, s) - 0.15), min(len(y) / SR, max(e, s) + 0.10)
    seg = y[int(lo * SR):int(hi * SR)]
    win, hop = int(0.03 * SR), int(0.005 * SR)
    best = min(range(0, max(1, len(seg) - win), hop), key=lambda k: float(np.sum(seg[k:k + win] ** 2)))
    return lo + (best + win / 2) / SR


def bounds(n):          # n is 1-based
    i = n - 1
    s = max(0.0, L[i]["start"] - 0.08) if i == 0 else quiet_cut(L[i - 1]["end"], L[i]["start"])
    e = min(len(y) / SR, L[i]["end"] + 0.35) if i == len(L) - 1 else quiet_cut(L[i]["end"], L[i + 1]["start"])
    return s, e


out, lines, t = [], [], 0.0
fade = int(0.006 * SR)
i = 0
while i < len(pick):
    j = i                                   # keep runs of neighbouring lines in one piece: their own pauses stay natural
    while j + 1 < len(pick) and pick[j + 1] == pick[j] + 1:
        j += 1
    s, _ = bounds(pick[i]); _, e = bounds(pick[j])
    seg = y[int(s * SR):int(e * SR)].copy()
    seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    for n in pick[i:j + 1]:
        src = L[n - 1]
        sh = t - s
        lines.append({"text": src["text"], "start": round(src["start"] + sh, 3), "end": round(src["end"] + sh, 3),
                      "words": [{**w, "start": round(w["start"] + sh, 3), "end": round(w["end"] + sh, 3)} for w in src["words"]]})
    out.append(seg); t += len(seg) / SR
    if j + 1 < len(pick):
        out.append(np.zeros(int(a.pad * SR))); t += a.pad
    i = j + 1
yy = np.concatenate(out)
sf.write(a.out_wav, yy, SR, subtype="PCM_16")
m = {k: meta[k] for k in ("voice", "model", "format", "settings") if k in meta}
m.update(text="\n".join(l["text"] for l in lines), duration=round(len(yy) / SR, 3), lines=lines, picked=pick)
json.dump(m, open(a.out_json, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(lines)} lines, {len(yy) / SR:.1f} s -> {a.out_wav}")
