#!/usr/bin/env python3
"""Yallah Say "Spin the wheel, answer in English in 3 seconds": one Short drawn in code (no pictures, no AI video).

usage: python3 yallah/wheel.py <lesson> <ma|pa> <out_dir> [--dry] [--sheet]

Ahmad's new plan of Dec 15 2026 (pilot pilots/drawn/wheel.py). 3 rounds: the wheel spins and lands on a place, the
teacher asks in the dialect what to say there, 3-2-1, then the English answer with an English voice. End card asks
"how many did you get out of 3?". About 40 s.

The lesson file (yallah/lessons/<lesson>.json, "kind": "wheel") holds 8 places per dialect and 3 rounds:
  {"kind": "wheel", "rounds": [{"a": "Can I have the bill, please?", "ma": {"seg": 0, "q": ["line 1", "line 2"]}, "pa": {...}}, x3],
   "ma": {"segs": [8 places], "header": "...", "hook": "...", "end": ["...", "..."], "title": "...", "text": "..."}, "pa": {...}}
Voices (recorded by "Darija lesson voice" from the scripts yallah/lines.py writes):
  darija/voice/<ma|pa><lesson>/q1..q3.mp3   the teacher's question of each round
  darija/voice/en<lesson>/a1..a3.mp3        the English answers, shared by both dialects
--dry draws with soft tones instead of voices; --sheet stops after sheet.jpg (frames to look at).
Writes <out_dir>/yallah-say-<loc>-ep<lesson>.mp4 and prints one line: WHEEL {"duration": .., "frames": ..}."""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont, features

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(args) != 3 or args[1] not in ("ma", "pa"):
    sys.exit(__doc__)
LESSON, LOC, OUT = args[0], args[1], os.path.abspath(args[2])
DRY, SHEET = "--dry" in sys.argv, "--sheet" in sys.argv
if not features.check("raqm"):
    sys.exit("Pillow has no raqm: Arabic would be drawn unjoined (install libraqm0)")
os.makedirs(OUT, exist_ok=True)
LJ = json.load(open(os.path.join(HERE, "lessons", LESSON + ".json"), encoding="utf-8"))
assert LJ.get("kind") == "wheel", "not a wheel lesson"
D = LJ[LOC]
ROUNDS = [dict(seg=r[LOC]["seg"], q=r[LOC]["q"], a=r["a"]) for r in LJ["rounds"]]
SEGS = D["segs"]
assert len(ROUNDS) == 3 and len(SEGS) == 8, "3 rounds and 8 places"

W, H, FPS, SR = 1080, 1920, 30, 44100
FD = os.path.join(HERE, "kit", "fonts")
def F(n, s): return ImageFont.truetype(os.path.join(FD, n), s, layout_engine=ImageFont.Layout.RAQM)
fA = F("Tajawal-ExtraBold.ttf", 70); fAs = F("Tajawal-ExtraBold.ttf", 66); fHk = F("Tajawal-ExtraBold.ttf", 96); fSeg = F("Tajawal-ExtraBold.ttf", 50)
fEnd = F("Tajawal-ExtraBold.ttf", 96); fE = F("Poppins-Black.ttf", 62); fE2 = F("Poppins-Black.ttf", 48); fCnt = F("Poppins-Black.ttf", 200); fB = F("Poppins-Black.ttf", 64)
BGC = {"ma": ((10, 52, 56), (22, 80, 84)), "pa": ((16, 56, 36), (30, 84, 54))}[LOC]


def take(folder, tid):
    """A voice take as mono floats at SR, with the silence at both ends cut off."""
    p = os.path.join(ROOT, "darija", "voice", folder, tid + ".mp3")
    if not os.path.exists(p):
        sys.exit(f"missing voice take {folder}/{tid}.mp3")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).astype(float)
    loud = np.where(np.abs(y) > 0.02)[0]
    if not len(loud):
        sys.exit(f"voice take {folder}/{tid}.mp3 is silent")
    a, b = max(0, loud[0] - int(0.03 * SR)), min(len(y), loud[-1] + int(0.08 * SR))
    return y[a:b] / max(1e-6, np.abs(y[a:b]).max()) * 0.5


def tone(f, L, amp, dec):
    tt = np.arange(int(L * SR)) / SR
    return amp * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec)


if DRY:
    Q = [tone(330, 3.3, 0.3, 0.3) for _ in range(3)]
    A = [tone(440, 2.0, 0.3, 0.3) for _ in range(3)]
else:
    Q = [take(LOC + LESSON, f"q{k + 1}") for k in range(3)]
    A = [take("en" + LESSON, f"a{k + 1}") for k in range(3)]
for k in range(3):
    if len(Q[k]) / SR > 6.0 or len(A[k]) / SR > 4.5:
        sys.exit(f"round {k + 1}: a take is too long (question {len(Q[k]) / SR:.1f} s, answer {len(A[k]) / SR:.1f} s)")

# timing of each round: spin 3 s, ding, question, 3-2-1, answer
SPIN, QT = 3.0, 3.2
T = []
s0 = 0.0
for k in range(3):
    lq, la = len(Q[k]) / SR, len(A[k]) / SR
    cd = max(6.6, QT + lq + 0.5); rev = cd + 3.0; end = max(rev + 2.6, rev + 0.25 + la + 1.1)
    T.append(dict(s0=s0, cd=cd, rev=rev, len=end)); s0 += end
END0 = s0; TOTAL = END0 + 3.6
N = int(round(TOTAL * FPS)); TOTAL = N / FPS
CX, CY, R = W // 2, 760, 400
n = 8; sa = 2 * math.pi / n


def final_rot(i): return -math.pi / 2 - (i + 0.5) * sa
rots = []; prev = 0.0
for r in ROUNDS:
    f = final_rot(r["seg"])
    while f < prev + 4 * 2 * math.pi:
        f += 2 * math.pi
    rots.append((prev, f)); prev = f


def where(t):
    k = 0
    while k < 2 and t >= T[k + 1]["s0"]:
        k += 1
    return k, t - T[k]["s0"]


def rot_at(t):
    k, lt = where(min(t, END0 - 1e-6)); a0, a1 = rots[k]
    if lt >= SPIN:
        return a1
    u = lt / SPIN
    return a0 + (a1 - a0) * (1 - (1 - u) ** 3)


# ---------- sound ----------
audio = np.zeros(int((TOTAL + 1) * SR))
def put(t, s, g=1.0):
    a = int(t * SR); s = s[:max(0, len(audio) - a)]; audio[a:a + len(s)] += g * s
tick = tone(2200, 0.03, 0.35, 120) + tone(1100, 0.03, 0.2, 120)
ding = tone(1568, 0.8, 0.4, 4) + tone(2093, 0.8, 0.25, 5) + tone(2637, 0.8, 0.15, 6)
beep = tone(880, 0.18, 0.45, 10)
win = sum(tone(f, 0.9, 0.25, 4) for f in [523.3, 659.3, 784.0, 1046.5])
last = None
for fi in range(int(END0 * FPS)):
    t = fi / FPS; c = math.floor((rot_at(t) + math.pi / 2) / sa)
    if last is not None and c != last:
        put(t, tick)
    last = c
voice_t = []
for k in range(3):
    s0 = T[k]["s0"]
    put(s0 + SPIN, ding)
    put(s0 + QT, Q[k], 1.8); voice_t.append((s0 + QT, s0 + QT + len(Q[k]) / SR))
    for j in range(3):
        put(s0 + T[k]["cd"] + j, beep)
    put(s0 + T[k]["rev"], win); put(s0 + T[k]["rev"] + 0.25, A[k], 1.8)
    voice_t.append((s0 + T[k]["rev"] + 0.25, s0 + T[k]["rev"] + 0.25 + len(A[k]) / SR))
bpm = 112; beat = 60 / bpm; prog = [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]]
t = 0.0; i = 0
while t < TOTAL - 1:
    chord = prog[(i // 8) % 4]; m = chord[i % 4] + (12 if i % 8 >= 4 else 0)
    f = 440 * 2 ** ((m - 69) / 12); g = 0.04 if any(a - 0.2 <= t <= b + 0.2 for a, b in voice_t) else 0.12
    put(t, tone(f, 0.4, g, 7) + tone(f * 2, 0.4, g * 0.3, 9)); t += beat / 2; i += 1
put(END0, sum(tone(f, 1.5, 0.2, 2.5) for f in [523.3, 659.3, 784.0]))
audio = audio[:int(TOTAL * SR)]
audio = audio / np.abs(audio).max() * 0.89
WAV = os.path.join(OUT, "wheel.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", WAV], input=audio.astype(np.float32).tobytes(), check=True)

# ---------- picture ----------
def ctext(d, y, txt, font, fill, stroke=0, sf=(0, 0, 0)):
    w = d.textlength(txt, font=font); d.text(((W - w) / 2, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)


bg = Image.new("RGB", (W, H), BGC[0]); bd = ImageDraw.Draw(bg)
for yy in range(-60, H + 120, 150):
    for xx in range(-60, W + 120, 150):
        ox = xx + (75 if (yy // 150) % 2 else 0)
        pts = [(ox + (46 if k % 2 == 0 else 22) * math.cos(k * math.pi / 8), yy + (46 if k % 2 == 0 else 22) * math.sin(k * math.pi / 8)) for k in range(16)]
        bd.polygon(pts, outline=BGC[1], width=3)
COLS = [(231, 76, 60), (52, 152, 219), (241, 196, 15), (46, 204, 113), (155, 89, 182), (230, 126, 34), (26, 188, 156), (236, 64, 122)]
WS = 2 * R + 40
face = Image.new("RGBA", (WS * 2, WS * 2), (0, 0, 0, 0)); fd = ImageDraw.Draw(face); c2 = WS
for i in range(n):
    fd.pieslice((c2 - 2 * R, c2 - 2 * R, c2 + 2 * R, c2 + 2 * R), math.degrees(i * sa), math.degrees((i + 1) * sa), fill=COLS[i], outline=(255, 255, 255), width=8)
fd.ellipse((c2 - 2 * R, c2 - 2 * R, c2 + 2 * R, c2 + 2 * R), outline=(255, 255, 255), width=20)
face = face.resize((WS, WS), Image.LANCZOS)


def answer_lines(a):
    """The English answer in one line, smaller if needed, or in two lines split near the middle."""
    dd = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    for fs in (fE, fE2):
        if dd.textlength(a, font=fs) <= W - 160:
            return fs, [a]
    words = a.split(); best = None
    for i in range(1, len(words)):
        l1, l2 = " ".join(words[:i]), " ".join(words[i:])
        wmax = max(dd.textlength(l1, font=fE2), dd.textlength(l2, font=fE2))
        if best is None or wmax < best[0]:
            best = (wmax, [l1, l2])
    assert best and best[0] <= W - 160, f"answer too long for two lines: {a}"
    return fE2, best[1]


def frame(t):
    im = bg.copy(); d = ImageDraw.Draw(im)
    if t < END0:
        k, lt = where(t); r = ROUNDS[k]; tk = T[k]
        rot = rot_at(t)
        wf = face.rotate(-math.degrees(rot), resample=Image.BICUBIC)
        im.paste(wf, (CX - WS // 2, CY - WS // 2), wf); d = ImageDraw.Draw(im)
        for si in range(n):
            a = rot + (si + 0.5) * sa; lx = CX + 0.64 * R * math.cos(a); ly = CY + 0.64 * R * math.sin(a)
            w = d.textlength(SEGS[si], font=fSeg)
            d.text((lx - w / 2, ly - 34), SEGS[si], font=fSeg, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
        d.ellipse((CX - 60, CY - 60, CX + 60, CY + 60), fill=(255, 255, 255), outline=BGC[0], width=8)
        d.polygon([(CX - 46, CY - R - 70), (CX + 46, CY - R - 70), (CX, CY - R + 20)], fill=(255, 214, 0), outline=(0, 0, 0), width=4)
        if SPIN <= lt < SPIN + 1.2 and int(lt * 6) % 2 == 0:
            d.arc((CX - R - 6, CY - R - 6, CX + R + 6, CY + R + 6), -90 - 22.5, -90 + 22.5, fill=(255, 255, 255), width=18)
        if t < SPIN:
            ctext(d, 40, D["header"], fAs, (255, 255, 255), 5)
            ctext(d, 1300, D["hook"], fHk, (255, 214, 0), 7)
            if D.get("cta"):
                ctext(d, 1440, D["cta"], fAs, (255, 255, 255), 5)
        else:
            ctext(d, 110, f"{k + 1}/3", fB, (255, 214, 0), 5)
        if lt >= QT - 0.1:
            y0 = 1240
            d.rounded_rectangle((60, y0, W - 60, y0 + 230), 40, fill=(255, 255, 255))
            for j, line in enumerate(r["q"][:2]):
                ctext(d, y0 + 30 + j * 92 + (46 if len(r["q"]) == 1 else 0), line, fA, (20, 40, 44))
        if tk["cd"] <= lt < tk["rev"]:
            num = 3 - int(lt - tk["cd"]); fr = (lt - tk["cd"]) % 1; rr = 120
            d.ellipse((CX - rr, 1520, CX + rr, 1520 + 2 * rr), fill=BGC[0], outline=(255, 214, 0), width=10)
            d.arc((CX - rr, 1520, CX + rr, 1520 + 2 * rr), -90, -90 + 360 * (1 - fr), fill=(231, 76, 60), width=14)
            w = d.textlength(str(num), font=fCnt); d.text((CX - w / 2, 1520 + rr - 125), str(num), font=fCnt, fill=(255, 255, 255))
        if lt >= tk["rev"]:
            sc = min(1.0, (lt - tk["rev"]) * 6); y0 = 1520; h = int(200 * sc)
            d.rounded_rectangle((50, y0 + 100 - h // 2, W - 50, y0 + 100 + h // 2), 40, fill=(46, 204, 113), outline=(255, 255, 255), width=6)
            if sc >= 1:
                fs, lines = answer_lines(r["a"])
                for j, line in enumerate(lines):
                    ctext(d, y0 + 100 - fs.size * 0.7 + (j - (len(lines) - 1) / 2) * fs.size * 1.15, line, fs, (255, 255, 255), 4, (20, 90, 50))
    else:
        ctext(d, 700, D["end"][0], fEnd, (255, 255, 255), 6)
        ctext(d, 840, D["end"][1], fEnd, (255, 214, 0), 6)
        ctext(d, 1060, "YALLAH SAY" + (f"  #{LJ['no']}" if LJ.get("no") else ""), fB, (255, 255, 255), 5)
        if D.get("follow"):
            ctext(d, 1200, D["follow"], fAs, (255, 214, 0), 5)
    return im


# every text must fit the frame
probe_d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
for r in ROUNDS:
    for line in r["q"]:
        assert probe_d.textlength(line, font=fA) <= W - 160, f"question line too wide: {line}"
    answer_lines(r["a"])
for line in D["end"] + [D["hook"]]:
    assert probe_d.textlength(line, font=fEnd) <= W - 40, f"too wide: {line}"
for line in [D["header"], D.get("cta", ""), D.get("follow", "")]:
    assert probe_d.textlength(line, font=fAs) <= W - 40, f"too wide: {line}"

times = []
for k in range(3):
    s0, tk = T[k]["s0"], T[k]
    times += [s0 + 1.5, s0 + QT + 0.8, s0 + tk["cd"] + 0.4, s0 + tk["rev"] + 0.8]
times.append(END0 + 1.5)
ims = [frame(x) for x in times]
cols, cw = 8, 270; ch = round(cw * H / W); rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw + (cols + 1) * 6, rows * ch + (rows + 1) * 6), (20, 20, 24))
for i, im in enumerate(ims):
    sheet.paste(im.resize((cw, ch), Image.LANCZOS), (6 + (i % cols) * (cw + 6), 6 + (i // cols) * (ch + 6)))
sheet.save(os.path.join(OUT, "sheet.jpg"), quality=86)
if SHEET:
    print("WHEEL " + json.dumps({"duration": round(TOTAL, 3), "frames": N, "sheet": True}))
    sys.exit(0)

NAME = f"yallah-say-{LOC}-ep{LESSON}{'-dry' if DRY else ''}.mp4"
part = os.path.join(OUT, NAME.replace(".mp4", ".part.mp4"))
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-i", WAV, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", part], stdin=subprocess.PIPE)
for fi in range(N):
    proc.stdin.write(frame(fi / FPS).tobytes())
proc.stdin.close()
if proc.wait() != 0:
    sys.exit("ffmpeg failed")
os.replace(part, os.path.join(OUT, NAME))
print("WHEEL " + json.dumps({"duration": round(TOTAL, 3), "frames": N, "file": NAME}))
