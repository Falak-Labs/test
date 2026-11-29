"""Cut the hadith lines of recorded takes into small clips for the vowel check (workflow "Islamic hadith check").

  python3 tools/vowel_set.py spec.json out_dir

spec.json: [{"id": "long01_L094", "wav": "work/long01/take.wav", "json": "work/long01/take.json", "line": 94,
             "ref": "أَتُرَوْنَ هَذِهِ طَارِحَةً وَلَدَهَا فِي النَّارِ", "note": "Bukhari 5999"}, ...]
  ref  = what the voice must say, with every vowel mark (only the words that carry marks are compared).
  A clip of a whole file (a patch take): leave "json" and "line" out.
Writes out_dir/clips/<id>.wav (16 kHz mono) and out_dir/refs.json. The clip is cut in the quietest point of the pause
before and after the line, the same way tools/readback.py cuts.
"""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

spec = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
os.makedirs(f"{out}/clips", exist_ok=True)
cache = {}


def load(p):
    if p not in cache:
        y, sr = sf.read(p)
        cache[p] = (y.mean(1) if y.ndim > 1 else y, sr)
    return cache[p]


def quiet_cut(y, sr, e, s_):
    lo, hi = max(0.0, min(e, s_) - 0.15), min(len(y) / sr, max(e, s_) + 0.10)
    seg = y[int(lo * sr):int(hi * sr)]
    win, hop = int(0.03 * sr), int(0.005 * sr)
    best = min(range(0, max(1, len(seg) - win), hop), key=lambda k: float(np.sum(seg[k:k + win] ** 2)))
    return lo + (best + win / 2) / sr


refs = []
for c in spec:
    y, sr = load(c["wav"])
    if c.get("json"):
        L = json.load(open(c["json"], encoding="utf-8"))
        L = L["lines"] if isinstance(L, dict) else L
        n = c["line"]; l = L[n - 1]
        s = max(0.0, l["start"] - 0.3) if n == 1 else quiet_cut(y, sr, L[n - 2]["end"], l["start"])
        e = min(len(y) / sr, l["end"] + 0.4) if n == len(L) else quiet_cut(y, sr, l["end"], L[n]["start"])
        seg = y[int(s * sr):int(e * sr)]
        said = l["text"]
    else:
        seg, said = y, c.get("said", "")
    seg = resample_poly(seg, 16000, sr) if sr != 16000 else seg
    pad = np.zeros(int(0.2 * 16000))
    seg = np.concatenate([pad, seg, pad]).astype(np.float32)
    peak = float(np.max(np.abs(seg))) or 1.0
    sf.write(f"{out}/clips/{c['id']}.wav", seg * min(1.0, 0.9 / peak) if peak > 0.9 else seg, 16000, subtype="PCM_16")
    refs.append({"id": c["id"], "ref": c["ref"], "said": said, "note": c.get("note", ""), "seconds": round(len(seg) / 16000, 2),
                 "control": bool(c.get("control"))})
json.dump(refs, open(f"{out}/refs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(refs)} clips, {sum(r['seconds'] for r in refs):.0f} s -> {out}")
