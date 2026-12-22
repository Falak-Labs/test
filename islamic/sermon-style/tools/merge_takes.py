"""Join several voice takes of one script (parts a, b, c ...) into one take, in order.

  python3 tools/merge_takes.py out.wav out.json a.wav a.json b.wav b.json [c.wav c.json ...] [--gap 1.2]

Line and word times of the later parts are shifted; the result works with assemble.py, cut_lines.py and readback.py.
"""
import argparse, json
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("out_wav"); ap.add_argument("out_json"); ap.add_argument("parts", nargs="+"); ap.add_argument("--gap", type=float, default=1.2)
a = ap.parse_args()
assert len(a.parts) % 2 == 0
audio, lines, t, sr0, meta0 = [], [], 0.0, None, None
for wav, js in zip(a.parts[0::2], a.parts[1::2]):
    y, sr = sf.read(wav)
    if y.ndim > 1:
        y = y.mean(1)
    sr0 = sr0 or sr
    assert sr == sr0
    m = json.load(open(js, encoding="utf-8"))
    meta0 = meta0 or m
    for l in m["lines"]:
        lines.append({"text": l["text"], "start": round(l["start"] + t, 3), "end": round(l["end"] + t, 3),
                      "words": [{**w, "start": round(w["start"] + t, 3), "end": round(w["end"] + t, 3)} for w in l["words"]]})
    audio += [y, np.zeros(int(a.gap * sr))]
    t += len(y) / sr + a.gap
yy = np.concatenate(audio[:-1])
sf.write(a.out_wav, yy, sr0, subtype="PCM_16")
out = {k: meta0[k] for k in ("voice", "model", "format", "settings") if k in meta0}
out.update(text="\n".join(l["text"] for l in lines), duration=round(len(yy) / sr0, 3), lines=lines)
json.dump(out, open(a.out_json, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(lines)} lines, {len(yy) / sr0:.1f} s -> {a.out_wav}")
