"""Build-It drawn race, any rule set: 2 or 3 balls, each in spinning rings, first ball to escape wins.
Generalised from ball2.py (the ep202 pilot). One config file makes the English AND the Arabic video (same race, same audio).
usage: python3 race.py build.json
build.json keys:
  out     "/home/user/draw/ep206-race"  -> writes <out>-en.mp4 and <out>-ar.mp4
  race    2                              race number shown on screen (#1 = the ep202 pilot)
  pick    path of race_find.py's output (winner first)
  rule    the rule file given to race_find.py (nr, r0, dr ...)
  sides   top to bottom: [{"en": "RED", "ar": "الأحمر", "col": [255,70,70], "hue": [0.98,1.14]}, ...]
  win     index in sides of the winning ball; "second": index of the ball that ends 1 ring away
  rule_text {"en": "12 rings each", "ar": "..."}   short line under the title
  tune    MIDI notes, one per bounce (public-domain melody);  chord: MIDI notes of the win chord
"""
import math, colorsys, subprocess, wave, json, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from race_sim import simulate

C = json.load(open(sys.argv[1]))
R = json.load(open(C['rule'])); P = json.load(open(C['pick']))
W, H, FPS, SR = 1080, 1920, 30, 44100
FD = '/home/user/draw/fonts/'
def F(n, s): return ImageFont.truetype(FD + n, s)
NB = len(C['sides'])
YEL = (255, 214, 0)

# ---------- simulate: winner first, then the others ----------
order = [C['win']] + [i for i in range(NB) if i != C['win'] and i == C['second']] + [i for i in range(NB) if i not in (C['win'], C['second'])]
def run(p, max_t):
    return simulate(p['gap'] or 0, p['v0'], p['spin'], nr=R['nr'], r0=R['r0'], dr=R['dr'], seed=p['seed'], gaps=p.get('gaps'), max_t=max_t)
fw, ew, escw = run(P[0], R['win'][1] + 8)
S = [dict(C['sides'][i]) for i in range(NB)]
for k, si in enumerate(order):
    fr, ev, _ = (fw, ew, escw) if k == 0 else run(P[k], escw + 0.2)
    S[si].update(fr=fr, ev=ev, col=tuple(S[si]['col']))
CY = [640, 1400] if NB == 2 else [520, 1040, 1560]
BANNER_Y = 990 if NB == 2 else 168
for s, cy in zip(S, CY): s['cy'] = cy
END = escw + 4.6
N = int(END * FPS)
def fr_at(s, i): return s['fr'][min(i, len(s['fr']) - 1)]

# lead changes: a single ball with the fewest rings left
lead_ev = []; last = None
for i in range(int(escw * FPS)):
    vals = [fr_at(s, i)['left'] for s in S]; m = min(vals)
    if vals.count(m) == 1:
        w = vals.index(m)
        if last is not None and w != last: lead_ev.append((i / FPS, w))
        last = w
lead_ev = [(t, w) for (t, w) in lead_ev if 3.3 < t < escw - 0.3]

# ---------- audio ----------
def hz(n): return 440.0 * 2 ** ((n - 69) / 12)
tune = C['tune']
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
OCT = [12, 0, -12][:NB] if NB == 3 else [12, 0]
allb = sorted([(t, si) for si, s in enumerate(S) for (t, k, _) in s['ev'] if k == 'bounce' and t < escw])
for j, (t, si) in enumerate(allb):
    put(t, pluck(hz(tune[j % len(tune)] + OCT[si]), bright=1.0 if OCT[si] > 0 else 0.6))
for s in S:
    for k, (t, kind, _) in enumerate([e for e in s['ev'] if e[1] == 'break' and e[0] < escw]):
        put(t, shatter(k))
t = 0.0
while t < escw:  # pulse that speeds up
    n = int(0.12 * SR); tt = np.arange(n) / SR
    put(t, 0.5 * np.sin(2 * np.pi * (55 * np.exp(-tt * 8) + 40) * tt) * np.exp(-tt * 18))
    t += 0.6 - 0.3 * (t / escw)
for (t, _) in lead_ev:
    n = int(0.6 * SR); tt = np.arange(n) / SR
    put(t, 0.25 * rng.standard_normal(n) * np.sin(np.pi * tt / 0.6) ** 2)
put(escw, sum(pluck(hz(m + 12), 2.2, 0.35) for m in C['chord']) + sum(pluck(hz(m + 24), 2.2, 0.2) for m in C['chord'][::2]))
n = int(2.5 * SR); tt = np.arange(n) / SR
put(escw + 0.05, 0.12 * rng.standard_normal(n) * np.exp(-tt * 1.2))
audio = audio / np.abs(audio).max() * 0.89
raw, wav = C['out'] + '_raw.wav', C['out'] + '.wav'
with wave.open(raw, 'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((audio * 32767).astype(np.int16).tobytes())
# one-pass loudnorm lands about 2 dB under its target on these plucks: -12 gives about -14 LUFS
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-12:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false', '-ar', str(SR), wav], check=True)

# ---------- drawing ----------
TXT = {
    'en': dict(font='Poppins-Black.ttf', small='Poppins-Bold.ttf', vs='vs', race=f"RACE #{C['race']}",
               pick='Pick {} in the comments', lead='{} TAKES THE LEAD!', last='LAST RING!', wins='{} WINS!',
               away='{} was 1 ring away...', away2='{} and {} were 1 ring away...', comment='Comment your color', comment2='for the next race',
               follow=f"Follow for Race #{C['race'] + 1}", left='rings left', handle='@congratsengineer', sub='first ball out wins'),
    'ar': dict(font='Tajawal-ExtraBold.ttf', small='Tajawal-Bold.ttf', vs='ضد', race=f"السباق رقم {C['race']}",
               pick='اختار {} في التعليقات', lead='{} تقدّم!', last='آخر حلقة!', wins='{} فاز!',
               away='{} كان باقي له حلقة وحدة...', away2='{} و{} كان باقي لهم حلقة وحدة...', comment='اكتب لونك', comment2='للسباق الجاي',
               follow=f"تابعنا عشان السباق رقم {C['race'] + 1}", left='حلقات باقية', handle='@kef.tenbeni', sub='أول كرة تطلع تفوز'),
}
def rcol(s, i, nr):
    h0, h1 = s['hue']; h = (h0 + (h1 - h0) * i / (nr - 1)) % 1
    return tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, 0.85, 1.0))
def fit(name, txt, size, maxw):
    f = F(name, size)
    while ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(txt, font=f) > maxw and size > 20:
        size -= 4; f = F(name, size)
    return f

def render(lang):
    L = TXT[lang]; ar = lang == 'ar'
    fT, fM, fS, fN = F(L['font'], 96), F(L['font'], 58), F(L['small'], 38), F(L['font'], 110 if NB == 2 else 84)
    names = [s[lang] for s in S]
    pick_or = (' أو ' if ar else ' or ').join([', '.join(names[:-1]), names[-1]]) if NB == 3 else (' أو ' if ar else ' or ').join(names)
    pick_txt = L['pick'].format(pick_or)
    # title pieces, drawn in reading order (right to left in Arabic)
    pieces = []
    for i, s in enumerate(S):
        if i: pieces.append((f" {L['vs']} ", (255, 255, 255)))
        pieces.append((s[lang], s['col']))
    title = ''.join(p for p, _ in pieces)
    fTi = fit(L['font'], title, 96, 1000)
    def ctext(d, y, txt, font, fill, stroke=6, maxw=1010):
        if d.textlength(txt, font=font) > maxw: font = fit(font.path.split('/')[-1], txt, font.size, maxw)
        w = d.textlength(txt, font=font)
        d.text(((W - w) / 2, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    out = f"{C['out']}-{lang}.mp4"
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                             '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    parts = []; prev = [[True] * R['nr'] for _ in S]
    win, sec = S[C['win']], S[C['second']]
    for fi in range(N):
        t = fi / FPS
        im = Image.new('RGB', (W, H), (8, 8, 14)); d = ImageDraw.Draw(im)
        for si, s in enumerate(S):
            f = fr_at(s, fi); cx, cy = W // 2, s['cy']
            for i, (r, rot, gp, alive) in enumerate(f['rings']):
                if alive:
                    d.arc((cx - r, cy - r, cx + r, cy + r), math.degrees(rot + gp), math.degrees(rot) + 360, fill=rcol(s, i, R['nr']), width=10 if NB == 2 else 8)
                elif prev[si][i]:
                    for j in range(50):
                        ang = rot + gp + (2 * math.pi - gp) * j / 50; sp = 5 + j % 5
                        parts.append([cx + r * math.cos(ang), cy + r * math.sin(ang), math.cos(ang) * sp, math.sin(ang) * sp, 1.0, rcol(s, i, R['nr'])])
                prev[si][i] = alive
            for j, q in enumerate(f['trail']):
                a = (j + 1) / len(f['trail']); rr = 14 * (0.5 + 0.5 * a)
                d.ellipse((cx + q[0] - rr, cy + q[1] - rr, cx + q[0] + rr, cy + q[1] + rr), fill=tuple(int(x * a) for x in s['col']))
            p = f['p']
            d.ellipse((cx + p[0] - 15, cy + p[1] - 15, cx + p[0] + 15, cy + p[1] + 15), fill=(255, 255, 255), outline=s['col'], width=4)
            rout = R['r0'] + (R['nr'] - 1) * R['dr']
            y0 = cy - rout + (20 if NB == 2 else 6)
            lx = lambda w: 36  # left in both languages: on the right the Arabic label touches the outer ring
            for txt, fnt, fill, dy, sw in [(s[lang], fM, s['col'], 0, 4), (str(f['left']), fN, (255, 255, 255), 70, 5), (L['left'], F(L['small'], 30) if ar else fS, (170, 170, 190), 70 + fN.size + 14, 0)]:
                d.text((lx(d.textlength(txt, font=fnt)), y0 + dy), txt, font=fnt, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0))
        for pt in parts:
            pt[0] += pt[2]; pt[1] += pt[3]; pt[3] += 0.45; pt[4] -= 0.033
            if pt[4] > 0:
                c = tuple(int(x * pt[4]) for x in pt[5]); d.rectangle((pt[0] - 4, pt[1] - 4, pt[0] + 4, pt[1] + 4), fill=c)
        parts = [pt for pt in parts if pt[4] > 0]
        # title in colored pieces
        ws = [d.textlength(p, font=fTi) for p, _ in pieces]
        x = (W + sum(ws)) / 2 if ar else (W - sum(ws)) / 2
        for (p, col), w in zip(pieces, ws):
            if ar: x -= w
            d.text((x, 34), p, font=fTi, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
            if not ar: x += w
        banner = None
        if t < 3.4:
            banner = (pick_txt, YEL)
        for (lt, who) in lead_ev:
            if lt <= t < lt + 1.4 and t < escw: banner = (L['lead'].format(S[who][lang]), S[who]['col'])
        if banner is None and t < escw and any(fr_at(s, fi)['left'] == 1 for s in S) and int(t * 4) % 2 == 0:
            banner = (L['last'], YEL)
        sub_y = 34 + fTi.size + 22
        if not (NB == 3 and banner):
            ctext(d, sub_y, f"{L['race']}  ·  {C['rule_text'][lang]}  ·  {L['sub']}", fS, (190, 190, 205), 0)
        if banner and t < escw:
            ctext(d, BANNER_Y if NB == 2 else sub_y - 6, banner[0], fM, banner[1])
        if t >= escw:
            im = Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), min(0.62, (t - escw) * 1.2)); d = ImageDraw.Draw(im)
            sc = min(1.0, (t - escw) * 4)
            ctext(d, 760, L['wins'].format(win[lang]), F(L['font'], int(60 + 70 * sc)), win['col'], 8)
            if t > escw + 0.8:
                ones = [x for x in S if x is not win and fr_at(x, int(escw * FPS) - 1)['left'] == 1]
                away = L['away2'].format(ones[0][lang], ones[1][lang]) if len(ones) == 2 else L['away'].format(sec[lang])
                ctext(d, 960, away, F(L['small'], 44), tuple(min(255, c + 50) for c in sec['col']), 0)
                ctext(d, 1060, L['comment'], fM, (255, 255, 255))
                ctext(d, 1140, L['comment2'], fM, YEL)
            if t > END - 3.0:
                ctext(d, 1330, L['follow'], fM, (255, 255, 255))
        ctext(d, 1850, L['handle'], fS, (120, 120, 140), 0)
        proc.stdin.write(im.tobytes())
    proc.stdin.close(); proc.wait()
    return out

if __name__ == '__main__':
    langs = sys.argv[2].split(',') if len(sys.argv) > 2 else ['en', 'ar']
    for lg in langs: print('wrote', render(lg))
    print('escape', round(escw, 2), 'end', round(END, 2), 'lead changes', [(round(t, 1), S[w]['en']) for t, w in lead_ev],
          'rings left at the escape', [fr_at(s, int(escw * FPS) - 1)['left'] for s in S])
