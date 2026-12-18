# Build 212, Bridge Test #1: "Which one breaks the bridge?" (HUB NOTE J style 1).
# A Pratt truss at dusk. Car, elephant, fire truck and a 49 t bulldozer cross and it holds; then 74 soldiers
# marching IN STEP (about 5 t) make it swing harder and harder until it falls: Broughton Suspension Bridge,
# England, 12 April 1831 (74 men of the 60th Rifles, nobody killed; the army has told troops to break step on bridges since).
# Run: python3 ep212_bridge.py  ->  /home/user/draw/ep212-bridge-en.mp4 and -ar.mp4
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from safe import *
OUTD = '/home/user/draw'; os.makedirs(OUTD, exist_ok=True)
random.seed(12); np.random.seed(12)
X0, X1, DY = 110, 900, 845; SPAN = X1 - X0; NB = 8; STEP = SPAN / NB; TOPH = 150
bot = [(X0 + i * STEP, DY) for i in range(NB + 1)]
top = [(X0 + i * STEP, DY - TOPH) for i in range(1, NB)]          # Pratt: top nodes above inner bottom nodes
nodes = bot + top
def T(i): return NB + i                                           # top node index for bottom i (1..NB-1)
mem = [(i, i + 1) for i in range(NB)] + [(T(i), T(i + 1)) for i in range(1, NB - 1)]
mem += [(i, T(i)) for i in range(1, NB)]                           # verticals
mem += [(0, T(1)), (NB, T(NB - 1))]                                # end posts
mem += [(T(i), i + 1) for i in range(1, NB // 2)] + [(T(i), i - 1) for i in range(NB // 2 + 1, NB)]  # diagonals
# loads: key, tons, length, height, colour, kind
VEH = [('car', 1.5, 110, 46, (70, 200, 255), 'car'), ('elephant', 6, 150, 110, (150, 150, 160), 'elephant'),
       ('fire', 20, 230, 100, (230, 40, 40), 'fire'), ('dozer', 49, 210, 95, (250, 190, 20), 'dozer'),
       ('soldiers', 5, 300, 70, (60, 110, 60), 'soldiers')]
CAP = 60.0
INTRO, CROSS = 3.4, 5.0
starts = [INTRO + k * CROSS for k in range(4)]
S_START = INTRO + 4 * CROSS + 0.3          # soldiers come in
S_MID = S_START + 2.6                       # they reach the middle and stop there, marching on the spot
BREAK_T = S_MID + 4.6
END_T = BREAK_T + 3.0
DUR = END_T + 5.0
STEP_HZ = 2.0
def veh_x(k, t):
    if k < 4: return lerp(-280, W + 280, (t - starts[k]) / CROSS)
    return lerp(-320, 505, ease((t - S_START) / 2.6)) if t < S_MID else 505
def load_at(t):
    if t >= S_START: return 4, veh_x(4, t)
    for k in range(4):
        if starts[k] <= t < starts[k] + CROSS: return k, veh_x(k, t)
    return None, None
def swing(t):            # resonance amplitude (px) while the soldiers march in step on the middle
    if t < S_START + 1.2: return 0.0
    return 3 + 40 * ((t - S_START - 1.2) / (BREAK_T - S_START - 1.2)) ** 2
def state(t):
    k, x = load_at(t); s = np.zeros(len(mem)); sag = 0.0
    if k is not None and X0 - 160 < x < X1 + 160:
        Wt = VEH[k][1]
        u = max(0, min(1, (x - X0) / SPAN)); pf = math.sin(math.pi * u)
        sag = Wt / CAP * 34 * pf
        for j, (a, b) in enumerate(mem):
            xm = (nodes[a][0] + nodes[b][0]) / 2
            s[j] = Wt / CAP * (0.45 * pf + 0.6 * math.exp(-((xm - x) / 150) ** 2))
    if k == 4:
        A = swing(t); osc = A * math.sin(2 * math.pi * STEP_HZ * t)
        sag += osc
        for j, (a, b) in enumerate(mem):
            xm = (nodes[a][0] + nodes[b][0]) / 2
            s[j] += (A / 43) * (0.55 + 0.45 * abs(math.sin(2 * math.pi * STEP_HZ * t))) * math.exp(-((xm - 505) / 330) ** 2)
    return k, x, s, sag
def node_pos(i, sag):
    x, y = nodes[i]; return (x, y + sag * math.sin(math.pi * (x - X0) / SPAN))
def scol(v):
    return mix((60, 220, 110), (255, 220, 60), v / 0.6) if v < 0.6 else mix((255, 220, 60), (255, 40, 40), (v - 0.6) / 0.4)
# ---------- static background: dusk, canyon, river ----------
bg = Image.new('RGB', (W, H)); bd = ImageDraw.Draw(bg)
for y in range(H):
    bd.line([(0, y), (W, y)], fill=mix((60, 40, 110), (255, 150, 90), y / 1000) if y < 1000 else (0, 0, 0))
bd.ellipse([660, 560, 860, 760], fill=(255, 210, 120))
bd.polygon([(0, 900), (180, 760), (380, 860), (600, 740), (820, 850), (1080, 780), (1080, 1300), (0, 1300)], fill=(110, 70, 120))
for y in range(DY, H): bd.line([(0, y), (W, y)], fill=mix((120, 70, 50), (60, 35, 30), (y - DY) / 600))
for y in range(1620, H): bd.line([(0, y), (W, y)], fill=mix((40, 110, 180), (20, 50, 100), (y - 1620) / 300))
cliffL = [(0, DY), (X0, DY), (X0 - 10, 1220), (X0 + 40, 1400), (X0 + 10, 1640), (0, 1640)]
cliffR = [(W, DY), (X1, DY), (X1 + 15, 1260), (X1 - 40, 1460), (X1 - 5, 1640), (W, 1640)]
for P in (cliffL, cliffR):
    bd.polygon(P, fill=(160, 95, 60)); bd.line(P[:2], fill=(80, 150, 60), width=16)
def draw_load(d, kind, x, yb, L, Hh, col, t, sc=1.0, tilt=0.0):
    def R(px, py):
        px *= sc; py *= sc; ca, sa = math.cos(tilt), math.sin(tilt)
        return (x + px * ca - py * sa, yb + px * sa + py * ca)
    def poly(pts, fill): d.polygon([R(*p) for p in pts], fill=fill, outline=(20, 20, 20))
    def disc(px, py, r, fill): c = R(px, py); r *= sc; d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=fill, outline=(20, 20, 20))
    def wheel(px, r): disc(px, -r, r, (25, 25, 25)); disc(px, -r, r * .4, (170, 170, 170))
    h = L / 2
    if kind == 'car':
        poly([(-h, -12), (h, -12), (h, -34), (h * .4, -36), (h * .15, -Hh - 8), (-h * .55, -Hh - 8), (-h * .8, -36), (-h, -34)], col)
        poly([(h * .1, -38), (-h * .5, -38), (-h * .45, -Hh - 2), (h * .05, -Hh - 2)], (200, 235, 255)); wheel(-h * .6, 14); wheel(h * .6, 14)
    elif kind == 'elephant':
        sw = math.sin(t * 6)
        for i, px in enumerate((-h * .55, -h * .25, h * .2, h * .5)):
            off = 8 * sw * (1 if i % 2 else -1)
            poly([(px - 13 + off, 0), (px + 13 + off, 0), (px + 13, -50), (px - 13, -50)], col)
        d.ellipse([R(-h * .8, -Hh)[0], R(-h * .8, -Hh)[1], R(h * .65, -40)[0], R(h * .65, -40)[1]], fill=col, outline=(20, 20, 20))
        disc(h * .75, -Hh + 15, 32, col)
        poly([(h * .95, -Hh + 20), (h * 1.05, -Hh + 30), (h * 1.0, -20), (h * .92, -22), (h * .9, -Hh + 35)], col)
        poly([(h * .55, -Hh), (h * .7, -Hh - 5), (h * .7, -Hh + 45), (h * .5, -Hh + 40)], (125, 125, 135))
        disc(h * .82, -Hh + 8, 5, (20, 20, 20))
    elif kind == 'fire':
        poly([(-h, -16), (h * .55, -16), (h * .55, -Hh + 20), (-h, -Hh + 20)], col)
        poly([(h * .58, -16), (h, -16), (h, -62), (h * .88, -Hh), (h * .58, -Hh)], col)
        poly([(h * .68, -58), (h * .93, -58), (h * .86, -Hh + 6), (h * .68, -Hh + 6)], (200, 235, 255))
        d.line([R(-h * .9, -Hh + 12), R(h * .5, -Hh + 2)], fill=(220, 220, 220), width=int(10 * sc))
        for i in range(8): p = -h * .85 + i * h * 1.3 / 8; d.line([R(p, -Hh + 4), R(p, -Hh + 18)], fill=(220, 220, 220), width=int(4 * sc))
        if int(t * 4) % 2: disc(h * .7, -Hh - 6, 8, (60, 140, 255))
        else: disc(h * .7, -Hh - 6, 8, (255, 60, 60))
        for px in (-h * .7, -h * .45, h * .75): wheel(px, 19)
    elif kind == 'dozer':
        poly([(-h * .8, -8), (h * .55, -8), (h * .65, -24), (h * .55, -40), (-h * .8, -40), (-h * .9, -24)], (50, 50, 50))
        for i in range(7): disc(-h * .75 + i * h * 1.3 / 6, -24, 9, (90, 90, 90))
        poly([(-h * .7, -40), (h * .5, -40), (h * .5, -70), (-h * .7, -70)], col)
        poly([(-h * .55, -70), (-h * .05, -70), (-h * .05, -Hh), (-h * .55, -Hh)], col)
        poly([(-h * .48, -74), (-h * .12, -74), (-h * .12, -Hh + 6), (-h * .48, -Hh + 6)], (200, 235, 255))
        poly([(h * .82, -4), (h, -4), (h * .95, -72), (h * .8, -72)], (200, 160, 20)); d.line([R(h * .5, -50), R(h * .82, -38)], fill=(40, 40, 40), width=int(8 * sc))
        poly([(-h, -46), (-h * .8, -46), (-h * .8, -30), (-h, -16)], (70, 70, 70))
    elif kind == 'soldiers':
        n = 12; ph = math.sin(2 * math.pi * STEP_HZ * t / 2 * 2)
        for i in range(n):
            px = -h + 10 + i * (L - 20) / (n - 1); st = 9 * ph
            d.line([R(px, -30), R(px - st, 0)], fill=(30, 50, 30), width=int(7 * sc)); d.line([R(px, -30), R(px + st, 0)], fill=(30, 50, 30), width=int(7 * sc))
            poly([(px - 9, -30), (px + 9, -30), (px + 8, -58), (px - 8, -58)], col)
            disc(px, -64, 7, (240, 200, 160)); poly([(px - 9, -68), (px + 9, -68), (px + 6, -Hh), (px - 6, -Hh)], (25, 25, 25))
# ---------- sound ----------
audio = Audio(DUR)
bed(audio, S_START, bpm=120, root=43, amp=0.08, chords=((0, 3, 7), (0, 3, 8), (-2, 2, 5), (-4, 0, 3)))
audio.put(0.05, whoosh(0.7, .5))
for k in range(4):
    L = CROSS; t = tt(L); f0 = [80, 0, 52, 36][k]
    if k == 1:
        for i in range(10): audio.put(starts[k] + .3 + i * .45, thud(0.7))
        tr = tt(0.9); f = 600 + 400 * np.sin(np.pi * tr / .9)
        audio.put(starts[k] + 2.2, (0.35 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * tr / .9)).astype(np.float32) * .5)
    else:
        eng = (0.25 * np.sign(np.sin(2 * np.pi * f0 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * np.sin(np.pi * t / L)).astype(np.float32)
        audio.put(starts[k], np.convolve(eng, np.ones(40) / 40, 'same').astype(np.float32), [0.6, 0, 0.9, 1.2][k])
    audio.put(starts[k] - 0.1, tick(0.4))
    if k == 2:
        ts = tt(L); audio.put(starts[k], (0.08 * np.sin(2 * np.pi * (700 + 250 * np.sign(np.sin(2 * np.pi * 1.6 * ts))) * ts) * np.sin(np.pi * ts / L)).astype(np.float32))
audio.put(starts[3] + CROSS * .45, creak(0.8, 0.25)); audio.put(starts[3] + CROSS * .55, creak(0.6, 0.2))
audio.put(S_START - .1, tick(0.5))
n_steps = int((BREAK_T - S_START) * STEP_HZ)
for i in range(n_steps):                                                     # LEFT, RIGHT, in step
    ts = S_START + i / STEP_HZ; g = 0.5 + 0.5 * i / n_steps
    audio.put(ts, thud(0.8 * g)); audio.put(ts, noise(0.05, 0.25 * g, 40, 2))
for i in range(6): audio.put(S_MID + .3 + i * .7, creak(0.6, 0.12 + 0.05 * i))
audio.put(BREAK_T, noise(0.3, 1.0, 20, 2)); audio.put(BREAK_T + .05, boom(2.0, 1.0))
for i in range(8): audio.put(BREAK_T + .2 + i * .17, noise(0.2, 0.5, 18, 4), random.uniform(.4, 1))
audio.put(BREAK_T + 1.4, noise(1.6, 0.6, 2, 60))
audio.put(END_T, ding(0.5))
WAV = f'{OUTD}/ep212-bridge.wav'; audio.save(WAV)
# ---------- text ----------
TX = {
 'en': dict(title='BRIDGE TEST #1', q='WHICH ONE BREAKS IT?', cta='Guess before it breaks!', cta2='Comment 1-5',
            names=['CAR', 'ELEPHANT', 'FIRE TRUCK', 'BULLDOZER', '74 SOLDIERS'], ton='{} t', stress='BRIDGE STRESS',
            held='IT HELD!', held2='49 tons... and it held!', light='only 5 tons...', step='but marching IN STEP',
            coll='COLLAPSED!', coll2='by 74 marching soldiers', e1='Did you guess', e2='the SOLDIERS?',
            e3='Every step pushed at the', e4='bridge\'s own rhythm (resonance)', e5='Real story: England, 1831.', e6='Soldiers still break step',
            e7='on bridges today.', follow='Follow for Bridge Test #2', handle='@congratsengineer'),
 'ar': dict(title='اختبار الجسر رقم 1', q='مين بيكسر الجسر؟', cta='خمّن قبل لا ينكسر!', cta2='اكتب رقم من 1 لـ 5',
            names=['سيارة', 'فيل', 'سيارة إطفاء', 'جرافة', '74 جندي'], ton='{} طن', stress='ضغط الجسر',
            held='صمد!', held2='49 طن... وما انكسر!', light='بس 5 طن...', step='لكن ماشيين على نفس الخطوة',
            coll='انهار!', coll2='بسبب 74 جندي ماشيين', e1='خمّنت', e2='الجنود؟',
            e3='كل خطوة دفعت الجسر', e4='على نفس إيقاعه (الرنين)', e5='قصة حقيقية: إنجلترا 1831.', e6='وللحين الجنود يكسرون الخطوة',
            e7='لما يمشون على الجسور.', follow='تابعنا لاختبار الجسر رقم 2', handle='@kef.tenbeni'),
}
def tons(v): return f'{v:g}'
def render(lang):
    L = TX[lang]; tx = Txt(lang); out = f'{OUTD}/ep212-bridge-{lang}.mp4'
    pr = writer(out, WAV); pieces = None; fall = None
    for fi in range(int(DUR * FPS)):
        t = fi / FPS; im = bg.copy(); d = ImageDraw.Draw(im); shake = 0
        k, x, s, sag = state(min(t, BREAK_T))
        if t >= BREAK_T:
            if pieces is None:
                rnd = random.Random(5); pieces = []
                for j, (a, b) in enumerate(mem):
                    pa, pb = node_pos(a, sag), node_pos(b, sag); mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
                    pieces.append(dict(c=[mx, my], hv=[(pa[0] - pb[0]) / 2, (pa[1] - pb[1]) / 2], v=[rnd.uniform(-60, 60) + (mx - 505) * .15, rnd.uniform(-80, 10)],
                                       w=rnd.uniform(-2.5, 2.5), delay=abs(mx - 505) / 400 * 0.35 + rnd.uniform(0, .12)))
            dt = t - BREAK_T
            for p in pieces:
                q = max(0, dt - p['delay'])
                cx = p['c'][0] + p['v'][0] * q; cy = p['c'][1] + p['v'][1] * q + 0.5 * 2200 * q * q
                ang = p['w'] * q; ca, sa = math.cos(ang), math.sin(ang); hx, hy = p['hv']
                a = (cx + hx * ca - hy * sa, cy + hx * sa + hy * ca); b = (cx - hx * ca + hy * sa, cy - hx * sa - hy * ca)
                if cy < 1690: d.line([a, b], fill=(255, 40, 40) if dt < 0.5 else (140, 60, 50), width=14)
            fy = DY + 0.5 * 2200 * dt * dt
            if fy < 1700: draw_load(d, 'soldiers', 505, fy, 300, 70, VEH[4][4], t, tilt=dt * 1.5)
            if dt > 0.7:
                st = dt - .7
                for i in range(26):
                    ang = math.pi * (0.1 + 0.8 * i / 25); r = 30 + 800 * st * (0.6 + 0.4 * math.sin(i * 7))
                    px = 505 + math.cos(ang) * r * 0.45; py = 1610 - math.sin(ang) * r * 1.0 + 0.5 * 2500 * st * st
                    if py < 1630 and st < 1.4: d.ellipse([px - 13, py - 13, px + 13, py + 13], fill=(220, 240, 255))
            shake = max(0, 16 * (1 - dt / 1.5))
        else:
            for j, (a, b) in enumerate(mem):
                pa, pb = node_pos(a, sag), node_pos(b, sag)
                d.line([pa, pb], fill=(25, 25, 30), width=22); d.line([pa, pb], fill=scol(min(1.0, s[j])), width=13)
            for i in range(len(nodes)):
                p = node_pos(i, sag); d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=(35, 35, 40))
            if k is not None:
                u = (x - X0) / SPAN; yb = DY + (sag * math.sin(math.pi * max(0, min(1, u))) if 0 <= u <= 1 else 0) - 6
                V = VEH[k]; draw_load(d, V[5], x, yb, V[2], V[3], V[4], t, sc=1.3 if k < 4 else 1.0)
                lab = f"{L['names'][k]}  {L['ton'].format(('~' if k == 4 and lang == 'en' else '') + tons(V[1]))}"
                if 120 < x < 960 or k == 4: tx(d, (yb - V[3] * 1.3 - 72) if k < 4 else DY - TOPH - 75, lab, 48, (255, 255, 255), 6, x=min(max(x, 330), 700))
        # HUD
        if t < INTRO:
            tx(d, 300, L['title'], 92, (255, 255, 255), 9)
            tx(d, 410, L['q'], 70, (255, 220, 60), 8)
            for i, V in enumerate(VEH):
                pop = ease((t - 0.2 - i * 0.2) / 0.25)
                if pop <= 0: continue
                cx = 170 + i * 160
                draw_load(d, V[5], cx, 590, V[2], V[3], V[4], t, sc=(0.55 if i < 4 else 0.42) * pop)
                tx(d, 600, str(i + 1), 56, (255, 255, 255), 7, x=cx)
            tx(d, 1000, L['cta'], 64, (255, 255, 255), 7); tx(d, 1080, L['cta2'], 58, (255, 220, 60), 6)
        elif t < BREAK_T:
            mx = float(s.max()) if s.size else 0
            tx(d, 300, L['stress'], 64, (255, 255, 255), 7)
            bx0, bx1 = 130, 880; d.rounded_rectangle([bx0, 395, bx1, 455], 30, fill=(25, 25, 30))
            fill = min(1, mx); d.rounded_rectangle([bx0 + 6, 401, bx0 + 6 + (bx1 - bx0 - 12) * max(.06, fill), 449], 25, fill=scol(fill))
            pct = 99 if (mx >= 0.99 and t < BREAK_T - .3) else int(round(min(mx, 1.0) * 100))
            tx(d, 465, f'{pct}%', 84, scol(fill), 8)
            if k == 3 and x > X1 - 40: tx(d, 960, L['held'], 80, (120, 255, 140), 8)
            elif k is None and t > starts[3] + CROSS - .3: tx(d, 960, L['held2'], 58, (120, 255, 140), 6)
            if k == 4 and t > S_MID - .8:
                tx(d, 960, L['light'], 60, (255, 255, 255), 6)
                if t > S_MID + .4: tx(d, 1040, L['step'], 56, (255, 220, 60), 6)
            tx(d, 1200, L['cta'], 54, (255, 255, 255), 6); tx(d, 1270, L['cta2'], 50, (255, 220, 60), 5)
        elif t < END_T:
            tx(d, 330, L['coll'], 110, (255, 60, 60), 11)
            tx(d, 480, L['coll2'], 62, (255, 255, 255), 7)
        else:
            e = ease((t - END_T) / .3)
            im = Image.blend(im, Image.new('RGB', (W, H), (15, 15, 30)), 0.8 * e); d = ImageDraw.Draw(im)
            tx(d, 330, L['e1'], 92, (255, 255, 255), 8)
            tx(d, 450, L['e2'], 104, (255, 220, 60), 9)
            tx(d, 620, L['e3'], 52, (255, 255, 255), 5)
            tx(d, 690, L['e4'], 52, (255, 255, 255), 5)
            tx(d, 900, L['e5'], 48, (120, 220, 255), 5)
            tx(d, 965, L['e6'], 48, (255, 255, 255), 5)
            tx(d, 1030, L['e7'], 48, (255, 255, 255), 5)
            if t > DUR - 3.2: tx(d, 1180, L['follow'], 54, (255, 220, 60), 6)
        tx(d, 1385, L['handle'], 36, (255, 255, 255), 4, bold=False)
        if shake: im = im.transform(im.size, Image.AFFINE, (1, 0, random.uniform(-shake, shake), 0, 1, random.uniform(-shake, shake)))
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait(); print('done', out, round(DUR, 1))
for lang in (sys.argv[1:] or ['en', 'ar']): render(lang)
