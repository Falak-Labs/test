"""Loop a background track to a given length with 3 s crossfades (44.1 kHz stereo wav out).

  python3 tools/loop_bed.py in.(wav|mp3) out.wav --seconds 660
"""
import argparse, subprocess, tempfile, os
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--seconds", type=float, required=True)
a = ap.parse_args()
with tempfile.TemporaryDirectory() as td:
    w = os.path.join(td, "in.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.src, "-ar", "44100", "-ac", "2", w], check=True)
    b, sr = sf.read(w, always_2d=True)
xf = int(3 * sr); r = np.linspace(0, 1, xf)[:, None]
out = b.copy()
while len(out) < a.seconds * sr:
    out = np.concatenate([out[:-xf], out[-xf:] * (1 - r) + b[:xf] * r, b[xf:]])
sf.write(a.out, out[: int(a.seconds * sr)], sr, subtype="PCM_16")
print(f"{len(out[: int(a.seconds * sr)]) / sr:.0f} s -> {a.out}")
