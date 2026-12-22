"""Put a different background under an already assembled voice (assemble.py's voice.wav), same ducking and master.

  python3 tools/remix_bed.py voice.wav bed.wav mix.wav [--bed-under 15.5] [--duck 5]
"""
import argparse, json, os, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln

ap = argparse.ArgumentParser()
ap.add_argument("voice"); ap.add_argument("bed"); ap.add_argument("out")
ap.add_argument("--bed-under", type=float, default=15.5); ap.add_argument("--duck", type=float, default=5.0)
a = ap.parse_args()
v, SR = sf.read(a.voice)
if v.ndim > 1:
    v = v.mean(1)
b, bsr = sf.read(a.bed, always_2d=True)
assert bsr == SR
while len(b) < len(v):                      # loop a short bed with a 3 s crossfade
    xf = int(3 * SR); r = np.linspace(0, 1, xf)[:, None]
    b = np.concatenate([b[:-xf], b[-xf:] * (1 - r) + b[:xf] * r, b[xf:]])
b = b[: len(v)]
meter = pyln.Meter(SR)
b = pyln.normalize.loudness(b, meter.integrated_loudness(b), -16.0 - a.bed_under)
act = (np.abs(v) > 10 ** (-38 / 20)).astype(float)
blk = int(0.01 * SR)
blocks = act[: len(act) // blk * blk].reshape(-1, blk).max(1)
gb, g = np.zeros(len(blocks)), 0.0
for i, x in enumerate(blocks):
    g = g + (x - g) * (0.12 if x > g else 0.016)
    gb[i] = g
gain_db = -a.duck * np.repeat(gb, blk)
gain_db = np.concatenate([gain_db, np.full(len(v) - len(gain_db), gain_db[-1] if len(gain_db) else 0)])
b = b * (10 ** (gain_db / 20))[:, None]
fo = min(len(b), int(3.0 * SR))
b[-fo:] *= (np.linspace(1, 0, fo) ** 1.6)[:, None]
mix = np.stack([v, v], 1) + b
with tempfile.TemporaryDirectory() as td:
    raw = os.path.join(td, "raw.wav")
    sf.write(raw, mix.astype(np.float32), SR, subtype="FLOAT")
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    js = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:linear=true:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", str(SR), a.out], check=True)
print("mix ->", a.out)
