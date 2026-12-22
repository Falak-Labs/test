"""Build-It drawn pilot v2: 'RED vs BLUE - first ball to escape wins', a physics race drawn entirely in code."""
import math, colorsys, subprocess, wave, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from race_sim import simulate

W, H, FPS, SR = 1080, 1920, 30, 44100
FD = '/home/user/draw/fonts/'
def F(n, s): return ImageFont.truetype(FD + n, s)
F_T = F('Poppins-Black.ttf', 96); F_B = F('Poppins-Black.ttf', 84); F_M = F('Poppins-Black.ttf', 58); F_S = F('Poppins-Bold.ttf', 38); F_N = F('Poppins-Black.ttf', 110)

win, lose = json.load(open('/home/user/draw/race_pick.json'))
fw, ew, escw = simulate(win['gap'], win['v0'], win['spin'], seed=win['seed'])
fl, el, _ = simulate(lose['gap'], lose['v0'], lose['spin'], seed=lose['seed'], max_t=escw + 0.2)
# sides: RED on top (loses), BLUE at bottom (wins)
S = [dict(name='RED', col=(255, 70, 70), hue=(0.98, 1.14), cy=640, fr=fl, ev=el),
     dict(name='BLUE', col=(70, 150, 255), hue=(0.44, 0.62), cy=1400, fr=fw, ev=ew)]
END = escw + 4.6
N = int(END * FPS)
def fr_at(s, i): return s['fr'][min(i, len(s['fr']) - 1)]

# lead changes (by rings left), from the frames
lead_ev = []; last = 0
for i in range(min(len(fw), len(fl))):
    d = fr_at(S[0], i)['left'] - fr_at(S[1], i)['left']
    sg = 0 if d == 0 else (1 if d < 0 else -1)  # 1 = red ahead (fewer rings left)
    if sg and sg != last:
        if last: lead_ev.append((i / FPS, 'RED' if sg == 1 else 'BLUE'))
        last = sg

lead_ev = [(t, w) for (t, w) in lead_ev if 3.3 < t < escw - 0.3]
# ---------- audio ----------
def hz(n): return 440.0 * 2 ** ((n - 69) / 12)
tune = [59, 61, 62, 64, 66, 62, 66, 66, 65, 61, 65, 65, 64, 60, 64, 64, 59, 61, 62, 64, 66, 62, 66, 71, 69, 66, 62, 66, 69, 69, 69, 69]
audio = np.zeros(int((END + 1) * SR))
def put(t, s):
    a = int(t * SR); audio[a:a + len(s)] += s[:max(0, len(audio) - a)]
def pluck(f, L=0.32, amp=0.45, bright=1.0):
    n = int(L * SR); t = np.arange(n) / SR
    return amp * (np.sin(2 * np.pi * f * t) + 0.4 * bright * np.sin(4 * np.pi * f * t) + 0.15 * bright * np.sin(6 * np.pi * f * t)) * np.exp(-t * 9)
rng = np.random.default_rng(2)
def shatter(k):
    n = int(0.45 * SR); t = np.arange(n) / SR
    return 0.4 * rng.standard_normal(n) * np.exp(-t * 11) + 0.35 * np.sin(2 * np.pi * hz(71 + k) * t) * np.exp(-t * 5)
allb = sorted([(t, si) for si, s in enumerate(S) for (t, k, _) in s['ev'] if k == 'bounce' and t < escw])
for j, (t, si) in enumerate(allb):
    put(t, pluck(hz(tune[j % len(tune)] + (12 if si == 0 else 0)), bright=1.0 if si == 0 else 0.6))
for si, s in enumerate(S):
    for k, (t, kind, _) in enumerate([e for e in s['ev'] if e[1] == 'break' and e[0] < escw]):
        put(t, shatter(k))
# pulse that speeds up
t = 0.0
while t < escw:
    n = int(0.12 * SR); tt = np.arange(n) / SR
    put(t, 0.5 * np.sin(2 * np.pi * (55 * np.exp(-tt * 8) + 40) * tt) * np.exp(-tt * 18))
    t += 0.6 - 0.3 * (t / escw)
for (t, _) in lead_ev:
    n = int(0.6 * SR); tt = np.arange(n) / SR
    put(t, 0.25 * rng.standard_normal(n) * np.sin(np.pi * tt / 0.6) ** 2)
chord = sum(pluck(hz(m + 12), 2.2, 0.35) for m in [59, 62, 66, 71]) + sum(pluck(hz(m + 24), 2.2, 0.2) for m in [59, 66])
put(escw, chord)
n = int(2.5 * SR); tt = np.arange(n) / SR
put(escw + 0.05, 0.12 * rng.standard_normal(n) * np.exp(-tt * 1.2))
audio = audio / np.abs(audio).max() * 0.89
with wave.open('/home/user/draw/ball2.wav', 'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((audio * 32767).astype(np.int16).tobytes())

# ---------- drawing ----------
def ctext(d, y, txt, font, fill, stroke=6, x=None):
    w = d.textlength(txt, font=font)
    d.text(((W - w) / 2 if x is None else x, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
def rcol(s, i, nr=10):
    h0, h1 = s['hue']; h = (h0 + (h1 - h0) * i / (nr - 1)) % 1
    return tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, 0.85, 1.0))
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-i', '/home/user/draw/ball2.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                         '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', '/home/user/draw/pilot_buildit_race.mp4'], stdin=subprocess.PIPE)
parts = []
prev_alive = [[True] * 10, [True] * 10]
for fi in range(N):
    t = fi / FPS
    im = Image.new('RGB', (W, H), (8, 8, 14)); d = ImageDraw.Draw(im)
    for si, s in enumerate(S):
        f = fr_at(s, fi); cx, cy = W // 2, s['cy']
        if si == 1 and t >= escw: f = fr_at(s, min(fi, len(s['fr']) - 1))
        for i, (r, rot, gp, alive) in enumerate(f['rings']):
            if alive:
                d.arc((cx - r, cy - r, cx + r, cy + r), math.degrees(rot + gp), math.degrees(rot) + 360, fill=rcol(s, i), width=10)
            elif prev_alive[si][i]:
                for j in range(50):
                    ang = rot + gp + (2 * math.pi - gp) * j / 50; sp = 5 + j % 5
                    parts.append([cx + r * math.cos(ang), cy + r * math.sin(ang), math.cos(ang) * sp, math.sin(ang) * sp, 1.0, rcol(s, i)])
            prev_alive[si][i] = alive
        for j, q in enumerate(f['trail']):
            a = (j + 1) / len(f['trail']); rr = 14 * (0.5 + 0.5 * a)
            c = tuple(int(x * a) for x in s['col'])
            d.ellipse((cx + q[0] - rr, cy + q[1] - rr, cx + q[0] + rr, cy + q[1] + rr), fill=c)
        p = f['p']
        d.ellipse((cx + p[0] - 15, cy + p[1] - 15, cx + p[0] + 15, cy + p[1] + 15), fill=(255, 255, 255), outline=s['col'], width=4)
        # side label + rings left
        y0 = s['cy'] - 330
        d.text((36, y0), s['name'], font=F_M, fill=s['col'], stroke_width=4, stroke_fill=(0, 0, 0))
        d.text((36, y0 + 70), str(f['left']), font=F_N, fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
        d.text((36, y0 + 200), 'rings left', font=F_S, fill=(170, 170, 190))
    for pt in parts:
        pt[0] += pt[2]; pt[1] += pt[3]; pt[3] += 0.45; pt[4] -= 0.033
        if pt[4] > 0:
            c = tuple(int(x * pt[4]) for x in pt[5]); d.rectangle((pt[0] - 4, pt[1] - 4, pt[0] + 4, pt[1] + 4), fill=c)
    parts = [pt for pt in parts if pt[4] > 0]
    # title
    wr = d.textlength('RED ', font=F_T); wv = d.textlength('vs ', font=F_T); wb = d.textlength('BLUE', font=F_T)
    x = (W - wr - wv - wb) / 2
    for txt, col, ww in [('RED ', (255, 70, 70), wr), ('vs ', (255, 255, 255), wv), ('BLUE', (70, 150, 255), wb)]:
        d.text((x, 40), txt, font=F_T, fill=col, stroke_width=6, stroke_fill=(0, 0, 0)); x += ww
    if t < 3.2:
        ctext(d, 990, 'PICK ONE NOW', F_M, (255, 214, 0))
    else:
        ctext(d, 170, 'first ball to escape wins', F_S, (190, 190, 205), 0)
    for (lt, who) in lead_ev:
        if lt <= t < lt + 1.4 and t < escw:
            ctext(d, 990, f'{who} TAKES THE LEAD!', F_M, (70, 150, 255) if who == 'BLUE' else (255, 70, 70))
    lw = fr_at(S[1], fi)['left'] if t < escw else 0
    if t < escw and (lw == 1 or fr_at(S[0], fi)['left'] == 1) and not any(lt <= t < lt + 1.4 for lt, _ in lead_ev):
        if int(t * 4) % 2 == 0: ctext(d, 990, 'LAST RING!', F_M, (255, 214, 0))
    if t >= escw:
        ov = Image.new('RGB', (W, H), (0, 0, 0)); im = Image.blend(im, ov, min(0.6, (t - escw) * 1.2)); d = ImageDraw.Draw(im)
        sc = min(1.0, (t - escw) * 4)
        fb = F('Poppins-Black.ttf', int(60 + 70 * sc))
        ctext(d, 780, 'BLUE WINS!', fb, (70, 150, 255), 8)
        if t > escw + 0.8:
            ctext(d, 980, 'RED was 1 ring away...', F_S, (255, 120, 120), 0)
            ctext(d, 1080, 'Comment your color', F_M, (255, 255, 255))
            ctext(d, 1160, 'for round 2', F_M, (255, 214, 0))
    ctext(d, 1850, '@congratsengineer', F_S, (120, 120, 140), 0)
    proc.stdin.write(im.tobytes())
proc.stdin.close(); proc.wait()
print('done', END, 'lead changes', lead_ev, 'red left at end', fr_at(S[0], int(escw * FPS))['left'])
