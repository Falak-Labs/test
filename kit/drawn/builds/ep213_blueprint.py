# Build 213, Guess the Machine #1 (HUB NOTE J style 2): a machine drawn line by line as a blueprint, 5-second countdown,
# reveal + one fact. Machines: steam locomotive (first ran 21 Feb 1804, Penydarren, Wales: Trevithick), tower crane
# (climbs itself one ~6 m mast section at a time), submarine (Drebbel's, about 1620, rowed with oars under the Thames).
# Run: python3 ep213_blueprint.py  ->  /home/user/draw/ep213-blueprint-en.mp4 and -ar.mp4
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from safe import *
OUTD = '/home/user/draw'; os.makedirs(OUTD, exist_ok=True)
random.seed(13); np.random.seed(13)
def circ(cx, cy, r, n=48, a0=0): return [(cx + r * math.cos(a0 + 2 * math.pi * i / n), cy + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n + 1)]
def ell(cx, cy, rx, ry, n=64, a0=0): return [(cx + rx * math.cos(a0 + 2 * math.pi * i / n), cy + ry * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n + 1)]
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
TRAIN = [rect(300, 450, 760, 650), [(680, 450), (680, 330), (730, 330), (730, 450)], [(662, 330), (748, 330)],
         [(475, 450)] + [(520 + 45 * math.cos(math.pi + math.pi * i / 16), 450 + 45 * math.sin(math.pi + math.pi * i / 16)) for i in range(17)],
         [(120, 650), (120, 330), (320, 330), (320, 650)], [(95, 330), (345, 330)], rect(160, 380, 260, 470),
         [(760, 650), (870, 775), (760, 775)], circ(190, 740, 60), circ(390, 705, 95), circ(600, 705, 95), circ(785, 745, 30),
         [(390, 705), (600, 705)], [(30, 800), (970, 800)], circ(705, 280, 28), circ(745, 225, 38), circ(805, 165, 48)]
lat = [(340, 200)]
for i, y in enumerate(range(240, 901, 55)): lat.append((430 if i % 2 == 0 else 340, y))
CRANE = [[(700, 560), (700, 600), (688, 620), (700, 638), (716, 626)], [(700, 205), (700, 560)], rect(680, 185, 720, 205),
         [(400, 180), (960, 180)], [(400, 112), (960, 172)],
         [(400, 180), (450, 117), (500, 180), (550, 122), (600, 180), (650, 128), (700, 180), (750, 133), (800, 180), (850, 139), (900, 180), (960, 172)],
         [(150, 180), (400, 180)], [(150, 150), (340, 150)], rect(160, 180, 260, 270), rect(410, 190, 470, 250),
         [(330, 180), (380, 40), (430, 180)], [(380, 40), (150, 150)], [(380, 40), (960, 172)],
         [(340, 180), (340, 900)], [(430, 180), (430, 900)], lat, rect(250, 900, 520, 950)]
SUB = [circ(118, 500, 14), [(118, 500), (80, 430)], [(118, 500), (80, 570)], [(560, 300), (560, 210), (615, 210), (615, 232)],
       [(165, 500), (125, 420), (215, 455)], [(165, 500), (125, 580), (215, 545)],
       [(480, 420), (500, 300), (640, 300), (665, 420)], [(455, 355), (690, 355)], ell(520, 505, 375, 95, a0=math.pi),
       [(300, 412), (345, 412)], [(800, 470), (830, 470)], [(860, 520), (880, 505)]]
INTRO, DRAW, GAP, REV = 2.6, 5.0, 0.6, 2.7
RL = DRAW + GAP + REV
DUR = INTRO + 3 * RL + 4.0
NAVY = (14, 60, 120); GRID = (40, 90, 160); GRID2 = (26, 74, 140)
bg = Image.new('RGB', (W, H), NAVY); bd = ImageDraw.Draw(bg)
for x in range(0, W, 30): bd.line([(x, 0), (x, H)], fill=GRID2, width=1)
for y in range(0, H, 30): bd.line([(0, y), (W, y)], fill=GRID2, width=1)
for x in range(0, W, 150): bd.line([(x, 0), (x, H)], fill=GRID, width=2)
for y in range(0, H, 150): bd.line([(0, y), (W, y)], fill=GRID, width=2)
bd.rectangle([60, 250, 940, 1470], outline=(210, 230, 255), width=3)
def M(p): return (115 + p[0] * 0.6, 650 + p[1] * 0.6)
def plen(P): return sum(math.dist(P[i], P[i + 1]) for i in range(len(P) - 1))
def draw_partial(d, strokes, frac, col, width):
    tot = sum(plen(P) for P in strokes); left = tot * frac; tip = None
    for P in strokes:
        L = plen(P)
        if left <= 0: break
        if left >= L: d.line([M(p) for p in P], fill=col, width=width, joint='curve'); left -= L; tip = M(P[-1]); continue
        pts = [M(P[0])]
        for i in range(len(P) - 1):
            seg = math.dist(P[i], P[i + 1])
            if left >= seg: pts.append(M(P[i + 1])); left -= seg
            else:
                u = left / seg; pts.append(M((P[i][0] + (P[i + 1][0] - P[i][0]) * u, P[i][1] + (P[i + 1][1] - P[i][1]) * u))); left = 0; break
        d.line(pts, fill=col, width=width, joint='curve'); tip = pts[-1]; break
    return tip
audio = Audio(DUR)
bed(audio, DUR - 1, bpm=96, root=41, amp=0.07, chords=((0, 4, 7), (-3, 0, 4), (-5, -1, 2), (-7, -3, 0)))
audio.put(0.05, whoosh(0.6, .5))
for r in range(3):
    t0 = INTRO + r * RL
    audio.put(t0, whoosh(0.5, .4))
    for k in range(int(DRAW * 6)): audio.put(t0 + k / 6 + random.uniform(0, .05), noise(0.14, 0.18, 12, 2))
    for s_ in range(5): audio.put(t0 + s_, tick(0.5 if s_ < 3 else 0.75))
    audio.put(t0 + DRAW + GAP, ding(0.6)); audio.put(t0 + DRAW + GAP, boom(0.5, 0.35))
audio.put(INTRO + 3 * RL, ding(0.5))
WAV = f'{OUTD}/ep213-blueprint.wav'; audio.save(WAV)
TX = {
 'en': dict(t1='GUESS THE', t2='MACHINE #1', t3='from its blueprint', t4='3 rounds · 5 seconds each', cta=('Guess before', 'the timer ends!'),
            lv=['EASY', 'MEDIUM', 'HARD'], rnd='ROUND {} · {}', q='What is it?', cta2='Say it before 0!', its="IT'S A",
            names=['STEAM TRAIN', 'TOWER CRANE', 'SUBMARINE'],
            facts=[('The first one ran in 1804,', 'in Wales'), ('It builds itself taller,', 'about 6 m at a time'), ('The first one (1620) was', 'rowed with oars!')],
            e1='How many did', e2='you get?', e3='0 · 1 · 2 · 3', e4='Comment your score', follow=('Follow for', 'Guess the Machine #2'),
            handle='@congratsengineer'),
 'ar': dict(t1='خمّن', t2='الآلة رقم 1', t3='من المخطط حقها', t4='3 جولات · 5 ثواني لكل جولة', cta=('خمّن قبل', 'لا يخلص الوقت!'),
            lv=['سهلة', 'متوسطة', 'صعبة'], rnd='الجولة {} · {}', q='إيش هي؟', cta2='قولها قبل الصفر!', its='طلعت',
            names=['قطار بخاري', 'رافعة برجية', 'غواصة'],
            facts=[('أول واحد مشى سنة 1804', 'في ويلز'), ('تطوّل نفسها بنفسها', 'حوالي 6 متر كل مرة'), ('أول وحدة (1620)', 'كانت تمشي بالمجاديف!')],
            e1='كم وحدة', e2='عرفت؟', e3='0 · 1 · 2 · 3', e4='اكتب نتيجتك في التعليقات', follow=('تابعنا عشان', 'خمّن الآلة رقم 2'),
            handle='@kef.tenbeni'),
}
ROUNDS = [TRAIN, CRANE, SUB]
def render(lang):
    L = TX[lang]; tx = Txt(lang); out = f'{OUTD}/ep213-blueprint-{lang}.mp4'; pr = writer(out, WAV)
    for fi in range(int(DUR * FPS)):
        t = fi / FPS; im = bg.copy(); d = ImageDraw.Draw(im)
        if t < INTRO:
            e = ease(t / .4)
            tx(d, 330, L['t1'], 110, (255, 255, 255), 0)
            tx(d, 470, L['t2'], int(150 * (0.7 + .3 * e)), (255, 214, 60), 0)
            tx(d, 680, L['t3'], 62, (220, 235, 255), 0)
            tx(d, 760, L['t4'], 52, (220, 235, 255), 0)
            tx(d, 960, L['cta'][0], 70, (255, 255, 255), 0); tx(d, 1050, L['cta'][1], 70, (255, 214, 60), 0)
        elif t < INTRO + 3 * RL:
            r = int((t - INTRO) // RL); lt = t - INTRO - r * RL; S = ROUNDS[r]
            lc = [(120, 230, 140), (255, 200, 60), (255, 90, 90)][r]
            d.rounded_rectangle([96, 300, 620, 395], 24, fill=(10, 40, 85), outline=lc, width=5)
            tx(d, 322 if lang == 'ar' else 312, L['rnd'].format(r + 1, L['lv'][r]), 54, lc, 0, x=358, maxw=490)
            if lt < DRAW + GAP:
                frac = min(1, lt / DRAW) ** 0.9
                tip = draw_partial(d, S, frac, (235, 245, 255), 8)
                if tip and lt < DRAW: d.ellipse([tip[0] - 13, tip[1] - 13, tip[0] + 13, tip[1] + 13], fill=(255, 214, 60))
                sec = max(0, 5 - int(lt)) if lt < DRAW else 0
                cx, cy, R = 790, 350, 70
                d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(10, 40, 85), outline=(220, 235, 255), width=5)
                d.arc([cx - R + 10, cy - R + 10, cx + R - 10, cy + R - 10], -90, -90 + 360 * (1 - min(1, lt / DRAW)), fill=(255, 214, 60) if sec > 2 else (255, 80, 80), width=13)
                f = F('Poppins-Black.ttf', 88); s_ = str(sec) if lt < DRAW else '!'
                d.text((cx - d.textlength(s_, font=f) / 2, cy - 62), s_, font=f, fill=(255, 255, 255))
                tx(d, 450, L['q'], 92, (255, 255, 255), 0)
                tx(d, 1300, L['cta2'], 56, (255, 214, 60), 0)
            else:
                rt = lt - DRAW - GAP; e = ease(rt / .25)
                draw_partial(d, S, 1, (255, 214, 60), 10)
                tx(d, 425, L['its'], 64, (220, 235, 255), 0)
                tx(d, 505, L['names'][r], int(108 * (0.6 + .4 * e)), (255, 214, 60), 8, sfill=(10, 40, 85))
                a, b = L['facts'][r]
                tx(d, 1238, a, 52, (255, 255, 255), 0); tx(d, 1302, b, 52, (255, 255, 255), 0)
        else:
            tx(d, 420, L['e1'], 110, (255, 255, 255), 0)
            tx(d, 560, L['e2'], 110, (255, 255, 255), 0)
            tx(d, 740, L['e3'], 110, (255, 214, 60), 0)
            tx(d, 960, L['e4'], 60, (220, 235, 255), 0)
            if t > DUR - 3.2: tx(d, 1080, L['follow'][0], 60, (255, 214, 60), 0); tx(d, 1155, L['follow'][1], 60, (255, 214, 60), 0)
        tx(d, 1385, L['handle'], 34, (220, 235, 255), 0, bold=False)
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait(); print('done', out, round(DUR, 1))
for lang in (sys.argv[1:] or ['en', 'ar']): render(lang)
