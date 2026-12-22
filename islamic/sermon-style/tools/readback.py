"""Whisper read-back, line by line: what the recorded voice is heard to say, next to what it should say.

  python3 tools/readback.py take.wav take.json [--lines 8,9] [--min-cer 0.0] [--whisper /home/claude/models/sherpa-onnx-whisper-turbo]
  python3 tools/readback.py patch.wav                      (a whole file, no reference text)

Prints one row per line: the character error rate (vowel marks, hamza forms and punctuation ignored), the expected text
and the heard text. Whisper is only a guide: it can mishear a correct word, but a line it reads back exactly is right.
"""
import argparse, json, re, sys, unicodedata
import numpy as np, soundfile as sf, sherpa_onnx

ap = argparse.ArgumentParser()
ap.add_argument("wav"); ap.add_argument("json", nargs="?")
ap.add_argument("--lines", default=""); ap.add_argument("--min-cer", type=float, default=0.0)
ap.add_argument("--whisper", default="/home/claude/models/sherpa-onnx-whisper-turbo")
a = ap.parse_args()
TAG = re.compile(r"\[[^\]]*\]")


def norm(s):
    s = unicodedata.normalize("NFKD", TAG.sub("", s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[إأآا]", "ا", s).replace("ة", "ه").replace("ى", "ي")
    return re.sub(r"\s+", " ", re.sub(r"[^ء-ي ]", " ", s)).strip()


def cer(ref, hyp):
    r, h = norm(ref).replace(" ", ""), norm(hyp).replace(" ", "")
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))


w = a.whisper
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{w}/turbo-encoder.int8.onnx", decoder=f"{w}/turbo-decoder.int8.onnx",
                                                 tokens=f"{w}/turbo-tokens.txt", language="ar", task="transcribe", num_threads=2)
y, sr = sf.read(a.wav)
if y.ndim > 1:
    y = y.mean(1)


def hear(seg):
    seg = np.concatenate([np.zeros(int(0.25 * sr)), seg, np.zeros(int(0.25 * sr))]).astype(np.float32)
    st = rec.create_stream(); st.accept_waveform(sr, seg); rec.decode_stream(st)
    return st.result.text.strip()


if not a.json:
    print(hear(y)); sys.exit()
L = json.load(open(a.json, encoding="utf-8"))["lines"]
want = [int(x) for x in a.lines.split(",") if x.strip()] or range(1, len(L) + 1)
bad = 0
def quiet_cut(e, s_):
    lo, hi = max(0.0, min(e, s_) - 0.15), min(len(y) / sr, max(e, s_) + 0.10)
    seg = y[int(lo * sr):int(hi * sr)]
    win, hop = int(0.03 * sr), int(0.005 * sr)
    best = min(range(0, max(1, len(seg) - win), hop), key=lambda k: float(np.sum(seg[k:k + win] ** 2)))
    return lo + (best + win / 2) / sr


for n in want:
    l = L[n - 1]
    s = max(0.0, l["start"] - 0.3) if n == 1 else quiet_cut(L[n - 2]["end"], l["start"])
    e = min(len(y) / sr, l["end"] + 0.4) if n == len(L) else quiet_cut(l["end"], L[n]["start"])
    h = hear(y[int(s * sr):int(e * sr)])
    c = cer(l["text"], h)
    if c >= a.min_cer:
        bad += c > 0
        print(f"{n:3d} {c:5.2f} | {TAG.sub('', l['text']).strip()}\n          | {h}")
print(f"{bad} line(s) not read back exactly" if not a.lines else "")
