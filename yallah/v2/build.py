#!/usr/bin/env python3
"""Yallah Say, new style (v2): the sound track and the timeline of one Short.

usage: python3 build.py <page_dir> <out_dir> [--dry]
  <page_dir>/script.js says what is said (gen.py). The takes are looked for under darija/voice/:
  the host's own lines in v2<dialect><lesson>/, her lines every lesson uses in v2<dialect>common/, the English
  friend's lines in v2en<lesson>/.   --dry: a missing take becomes a soft tone (to look at the picture first).
writes <out_dir>/final.wav (48 kHz, -14 LUFS) and <page_dir>/tl.js: for every beat its start and end, the time of
every word (ElevenLabs' own character timings), the mouth level of every frame and, for the hard word said slowly,
the time of each part."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slow import slow_parts

SR, FPS = 48000, 30
HOP, H10 = SR // FPS, SR // 100
PAGE, OUT = sys.argv[1:3]
DRY = "--dry" in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VROOT = os.environ.get("YS_VOICE") or os.path.join(ROOT, "darija", "voice")
os.makedirs(OUT, exist_ok=True)
S = json.loads(open(f"{PAGE}/script.js", encoding="utf-8").read()[len("window.SCRIPT="):].rstrip().rstrip(";"))
B, LOC, LID = S["beats"], S["theme"], S["id"]


def folder(b):
    return (f"v2{LOC}common" if b.get("common") else f"v2{LOC}{LID}") if b["sp"] == "Y" else f"v2en{LID}"


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def rms10(y):
    n = len(y) // H10
    return np.sqrt((y[:n * H10].reshape(n, H10) ** 2).mean(1) + 1e-12)


def active(y):
    r = rms10(y)
    return r > max(10 ** (-46 / 20), r.max() * 10 ** (-28 / 20))


def words_of(t):
    out, cur, s0, e0 = [], "", None, None
    for ch, s, e in zip(t["chars"], t["starts"], t["ends"]):
        if ch.isspace():
            if cur:
                out.append([cur, s0, e0])
            cur, s0 = "", None
            continue
        if not cur:
            s0 = s
        cur += ch
        e0 = e
    if cur:
        out.append([cur, s0, e0])
    return out


MISSING = []


def take(b):
    p = os.path.join(VROOT, folder(b), b["id"])
    if os.path.exists(p + ".mp3") and os.path.exists(p + ".json"):
        return decode(p + ".mp3"), json.load(open(p + ".json", encoding="utf-8"))
    if not DRY:
        sys.exit(f"missing take {p}.mp3")
    MISSING.append(folder(b) + "/" + b["id"])
    txt = b.get("say") or b.get("en") or "x" * 6
    d = 0.4 + 0.065 * len(txt)
    t = np.arange(int(d * SR)) / SR
    y = (0.03 * np.sin(2 * np.pi * (220 if b["sp"] == "Y" else 330) * t) * np.minimum(1, np.minimum(t, d - t) / 0.05)).astype(np.float32)
    n = len(txt)
    return y, {"chars": list(txt), "starts": [0.05 + (d - 0.1) * k / n for k in range(n)], "ends": [0.05 + (d - 0.1) * (k + 1) / n for k in range(n)]}


def cut(y, words):
    """The take trimmed to its speech and levelled. Word times move with it."""
    idx = np.flatnonzero(active(y))
    a, b = max(0, idx[0] * H10 - int(0.03 * SR)), min(len(y), (idx[-1] + 1) * H10 + int(0.08 * SR))
    seg = y[a:b].copy()
    shift = a / SR
    r = rms10(seg)
    lvl = 20 * np.log10(np.sqrt((r[active(seg)] ** 2).mean()) + 1e-9)
    seg *= min(3.2, max(0.4, 10 ** ((-20.0 - lvl) / 20)))
    k = int(0.006 * SR)
    seg[:k] *= np.linspace(0, 1, k)
    seg[-k:] *= np.linspace(1, 0, k)
    dur = len(seg) / SR
    return seg, [[w, min(dur, max(0.0, s - shift)), min(dur, max(0.0, e - shift))] for w, s, e in words]


CLIPS = {}


def clip_of(b):
    key = (folder(b), b["id"])
    if key not in CLIPS:
        y, t = take(b)
        CLIPS[key] = cut(y, words_of(t))
    return CLIPS[key]


def spread(y, words):
    """Fallback word times when the character timings do not match the words: by letter count over the speech."""
    act = active(y)
    ca = np.cumsum(act) * 0.01
    wt = [max(2, len(re.sub(r"[^\w]", "", w))) for w in words]
    acc, out = 0, []
    for w in wt:
        out.append(round(min(int(np.searchsorted(ca, acc / sum(wt) * ca[-1] + 0.005)), len(act) - 1) * 0.01, 2))
        acc += w
    return out, out[1:] + [round(len(y) / SR, 2)]


def parts_of(y, n):
    """The hard word said slowly ("Shuh... ger."): the n stretches of sound between its longest pauses, in seconds."""
    e = rms10(y)
    on = e > 0.05 * e.max()
    runs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]:
                j += 1
            runs.append([i, j]); i = j
        else:
            i += 1
    if len(runs) > n:
        g = [runs[k + 1][0] - runs[k][1] for k in range(len(runs) - 1)]
        cuts = sorted(sorted(range(len(g)), key=lambda k: -g[k])[:n - 1])
        bounds, start = [], 0
        for c in cuts + [len(runs) - 1]:
            bounds.append([runs[start][0], runs[c][1]]); start = c + 1
        runs = bounds
    return [[round(a * 0.01, 2), round(b * 0.01, 2)] for a, b in runs]


snap = lambda t: float(np.ceil(t * FPS - 1e-6) / FPS)
beats, place, fx, notes, SLOW = [], [], [], [], np.zeros(SR, dtype=np.float32)
prev_end, prev_scene = 0.0, None
for i, b in enumerate(B):
    sil = b.get("sil")
    if sil == "auto":       # the viewer's turn: a little longer than the model said it
        n_ref = len(SLOW) if b["of"] == "slow" else len(clip_of(next(x for x in B if x.get("id") == b["of"] and x["sp"] == "E"))[0])
        sil = float(np.clip(n_ref / SR * 1.2 + 0.55, 1.9, 4.2))
    slow = None
    if sil:
        y, ws = np.zeros(int(sil * SR), dtype=np.float32), []
    elif b.get("slow"):     # the hard word, part by part, made from the take of the whole word
        y, slow, cuts = slow_parts(clip_of(b)[0], b["parts"], cut_times=b.get("cuts"))
        ws, SLOW = [], y
        notes.append(f"slow word: cut at {cuts} s, parts {slow}")
    else:
        y, ws = clip_of(b)
    lead = 0.3 if (prev_scene is not None and b.get("scene") != prev_scene) else 0.0
    start = snap(prev_end + b.get("pre", 0.3) + lead) if i else b.get("pre", 0.2)
    end = start + len(y) / SR
    if not sil:
        place.append((start, y))
    shown = (b.get("en") if b["sp"] == "E" else b.get("ar")) if not sil and not slow else None
    want = shown.split(" ") if shown else []
    if want and len(ws) == len(want):
        w, e = [round(x[1], 3) for x in ws], [round(x[2], 3) for x in ws]
    elif want:
        w, e = spread(y, want)
        notes.append(f"{b['id']}: word times estimated ({len(ws)} timed words for {len(want)})")
    else:
        w, e = [], []
    nfr = int(np.ceil(len(y) / HOP))
    yp = np.pad(y, (0, nfr * HOP - len(y)))
    env = np.sqrt((yp.reshape(nfr, HOP) ** 2).mean(1))
    if not sil:
        env = np.minimum(1.0, env / (np.percentile(env, 92) + 1e-9)) ** 0.7
        for k in range(1, nfr):
            env[k] = max(env[k], env[k - 1] * 0.5)
        env[env < 0.09] = 0
    rec = {"a": round(start, 3), "b": round(end, 3), "w": w, "e": e, "env": "".join(str(int(round(v * 9))) for v in env)}
    if slow:
        rec["parts"] = slow
    beats.append(rec)
    f = b.get("fx")
    if f == "ding":
        fx.append(["ding", round(end + 0.06, 3)])
    elif f == "tada0":
        fx.append(["tada", round(start - 0.12, 3)])
    elif f == "whoosh":
        fx.append(["whoosh", round(start - 0.34, 3)])
    elif f == "jingle":
        fx.append(["jingle", round(start - 0.3, 3)])
    elif f == "ticks":
        t0 = start + 0.25
        while t0 < end - 0.3:
            fx.append(["tick", round(t0, 3)]); t0 += 0.6
    prev_end, prev_scene = end + b.get("post", 0.0), b.get("scene")
dur = snap(prev_end + 0.15)
nf = int(round(dur * FPS))

mix = np.zeros(int(dur * SR) + SR, dtype=np.float32)
for st, y in place:
    i0 = int(round(st * SR))
    mix[i0:i0 + len(y)] += y
tt = lambda d: np.arange(int(d * SR)) / SR


def bell(parts, d, amp, tau):
    t = tt(d)
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / (tau * k)) for f, a, k in parts) * np.minimum(1, t / 0.004)
    return (amp * y / np.abs(y).max()).astype(np.float32)


def run(notes_hz, step, amp, tau, d=0.9):
    y = np.zeros(int((d + step * len(notes_hz)) * SR), dtype=np.float32)
    for k, f in enumerate(notes_hz):
        c = bell([(f, 1, 1), (2 * f, .35, .6), (3 * f, .12, .4)], d, amp, tau)
        i0 = int(step * k * SR)
        y[i0:i0 + len(c)] += c
    return y


def sfx(name):
    if name == "ding":
        return bell([(1318.5, 1, 1), (1975.5, .5, .8), (2637, .25, .6)], 0.6, 0.07, 0.12)
    if name == "tick":
        t = tt(0.07)
        return (0.035 * np.sin(2 * np.pi * 1500 * t) * np.exp(-t / 0.012)).astype(np.float32)
    if name == "jingle":
        return run([783.99, 1046.5, 1318.5, 1568.0], 0.1, 0.06, 0.16, 0.7)
    if name == "whoosh":
        t = tt(0.42)
        n = np.random.default_rng(7).standard_normal(len(t))
        y, a = np.zeros(len(t)), 0.0
        for k in range(len(t)):
            a += (0.02 + 0.25 * (k / len(t))) * (n[k] - a)
            y[k] = a
        y *= np.sin(np.pi * t / 0.42) ** 2
        return (0.04 * y / np.abs(y).max()).astype(np.float32)
    return run([523.25, 659.25, 783.99, 1046.5], 0.085, 0.075, 0.22)          # tada


for name, t0 in fx:
    y = sfx(name)
    i0 = int(max(0, t0) * SR)
    mix[i0:i0 + len(y)] += y[:len(mix) - i0]
mix = mix[:int(round(dur * SR))]
meter = pyln.Meter(SR)
mix *= 10 ** ((-14.0 - meter.integrated_loudness(mix)) / 20)
sf.write(f"{OUT}/mix.wav", np.stack([mix, mix], 1), SR, subtype="PCM_16")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/mix.wav", "-af", "alimiter=limit=0.891:attack=2:release=40:level=false", "-ar", str(SR),
                "-c:a", "pcm_s16le", f"{OUT}/final.tmp.wav"], check=True)
yy, _ = sf.read(f"{OUT}/final.tmp.wav")
g = 10 ** ((-14.0 - meter.integrated_loudness(yy)) / 20)
yy = np.clip(yy * min(g, 0.891 / np.abs(yy).max()), -1, 1)
sf.write(f"{OUT}/final.wav", yy, SR, subtype="PCM_16")
os.remove(f"{OUT}/mix.wav"); os.remove(f"{OUT}/final.tmp.wav")

J = lambda o: json.dumps(o, separators=(",", ":"))
lines = ['window.TL={"dur":%s,"nf":%d,' % (round(dur, 4), nf), '"fx":' + J(fx) + ",", '"beats":['] + \
        [J(o) + ("," if i < len(beats) - 1 else "") for i, o in enumerate(beats)] + ["]};"]
open(f"{PAGE}/tl.js", "w").write("\n".join(lines) + "\n")
first = lambda m: next((round(t["a"], 1) for b, t in zip(B, beats) if b["mode"] == m), None)
print("duration %d:%05.2f (%d frames) | %d beats | %.1f LUFS, peak %.3f" % (dur // 60, dur % 60, nf, len(beats), meter.integrated_loudness(yy), np.abs(yy).max()))
print("first sentence", first("say"), "| hard word", first("wintro"), "| listen", first("listen"), "| quiz", first("q"), "| end", first("cta"))
if MISSING:
    print("DRY RUN, missing takes:", len(MISSING), " ".join(MISSING[:6]))
for n in notes:
    print("note:", n)
