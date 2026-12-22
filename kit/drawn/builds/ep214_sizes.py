# Build 214, How Big? #1 (HUB NOTE J style 3): zoom-out height comparison, tallest machines.
# Heights checked on the web Dec 18 2026: person 1.8 m; Bigfoot 5 monster truck 4.72 m (3.05 m / 10 ft tires);
# Airbus A380 24.1 m (Airbus facts & figures); Space Shuttle launch stack 56 m (ESA; ~27,870 km/h in orbit);
# Starship V3 full stack 124 m (May 2026, tallest rocket ever); High Roller, Las Vegas 167.6 m (1,120 riders);
# Ain Dubai 250 m (world's largest observation wheel).
# Run: python3 ep214_sizes.py  ->  /home/user/draw/ep214-sizes-en.mp4 and -ar.mp4
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from safe import *
OUTD = '/home/user/draw'; os.makedirs(OUTD, exist_ok=True)
random.seed(14); np.random.seed(14)
GY, SX = 1380, 420          # ground line, screen x of the camera centre (left of the TikTok buttons)
FIT = 560
def person(P, t):
    P.poly([(-.18, 0), (-.05, 0), (-.05, .85), (.05, .85), (.05, 0), (.18, 0), (.14, .9), (.22, 1.5), (-.22, 1.5), (-.14, .9)], (80, 200, 255))
    P.circle(0, 1.66, .14, (255, 210, 170))
def bigfoot(P, t):
    P.poly([(-3.4, 2.7), (3.4, 2.7), (3.4, 3.6), (-3.4, 3.6)], (40, 90, 200))
    P.poly([(-1.4, 3.6), (1.2, 3.6), (0.8, 4.72), (-1.2, 4.72)], (40, 90, 200)); P.poly([(-1.0, 3.7), (0.6, 3.7), (0.4, 4.5), (-0.9, 4.5)], (190, 225, 255))
    P.poly([(-2.6, 2.0), (2.6, 2.0), (2.6, 2.7), (-2.6, 2.7)], (60, 60, 60))
    for x in (-2.3, 2.3):
        P.circle(x, 1.52, 1.52, (25, 25, 25)); P.circle(x, 1.52, .6, (200, 200, 200))
        for k in range(10): a = 2 * math.pi * k / 10 - t * 2; P.circle(x + 1.35 * math.cos(a), 1.52 + 1.35 * math.sin(a), .14, (70, 70, 70))
def a380(P, t):
    P.poly([(-30, 3.5), (30, 3.5), (36, 6.5), (33, 11.5), (-24, 12.2), (-36, 9.5)], (245, 245, 250))
    P.poly([(-36, 9.5), (-31, 9.5), (-25, 24.1), (-29, 24.1)], (240, 245, 250)); P.poly([(-30, 18), (-28, 24.1), (-26.5, 24.1)], (30, 80, 170))
    P.poly([(-5, 6), (12, 6), (2, 4.5), (-8, 4.5)], (200, 205, 215))
    for x in (-2, 6): P.poly([(x - 2.2, 3.2), (x + 2.2, 3.2), (x + 2.2, 5.2), (x - 2.2, 5.2)], (150, 155, 170))
    for y in (8.0, 10.4):
        for i in range(22): x = -20 + i * 2.2; P.poly([(x, y), (x + .9, y), (x + .9, y + .8), (x, y + .8)], (60, 90, 140))
    P.poly([(31, 9.5), (34, 9.5), (33.5, 10.6), (30.5, 10.6)], (40, 40, 60))
    for x in (-6, 24): P.line([(x, 3.5), (x, 1.2)], (80, 80, 80), .5); P.circle(x, 1.1, 1.1, (30, 30, 30))
def shuttle(P, t):
    for sx in (-6.4, 6.4):
        P.poly([(sx - 1.85, 0), (sx + 1.85, 0), (sx + 1.85, 41), (sx, 45.5), (sx - 1.85, 41)], (245, 245, 245)); P.poly([(sx - 1.85, 0), (sx + 1.85, 0), (sx + 2.3, -.1), (sx - 2.3, -.1)], (60, 60, 60))
    P.poly([(-4.2, 6), (4.2, 6), (4.2, 50), (2, 54.5), (0, 56), (-2, 54.5), (-4.2, 50)], (215, 110, 40))
    P.poly([(-12, 6), (12, 6), (3, 15), (2.4, 37), (0, 39), (-2.4, 37), (-3, 15)], (250, 250, 250))
    P.poly([(-12, 6), (12, 6), (9, 8), (-9, 8)], (40, 40, 40)); P.poly([(-1.6, 33), (1.6, 33), (1.2, 36), (-1.2, 36)], (40, 40, 50))
def starship(P, t):
    P.poly([(-4.5, 0), (4.5, 0), (4.5, 71), (-4.5, 71)], (190, 195, 205)); P.poly([(-4.5, 71), (4.5, 71), (4.5, 74), (-4.5, 74)], (70, 70, 80))
    P.poly([(-4.5, 74), (4.5, 74), (4.5, 112), (3.0, 119), (0, 124), (-3.0, 119), (-4.5, 112)], (225, 228, 235))
    P.poly([(-4.5, 112), (-4.5, 75), (-1.5, 75), (-1.5, 116)], (30, 30, 35))
    for y in (66, 0): P.poly([(-6.5, y + 2), (-4.5, y + 2), (-4.5, y + 5), (-6.5, y + 5)], (90, 90, 100)); P.poly([(4.5, y + 2), (6.5, y + 2), (6.5, y + 5), (4.5, y + 5)], (90, 90, 100))
    P.poly([(-7.5, 76), (-4.5, 78), (-4.5, 86), (-7.5, 82)], (60, 60, 70)); P.poly([(7.5, 76), (4.5, 78), (4.5, 86), (7.5, 82)], (60, 60, 70))
    P.poly([(-5.5, 113), (-4.5, 113), (-3.5, 118), (-4.6, 118)], (60, 60, 70)); P.poly([(5.5, 113), (4.5, 113), (3.5, 118), (4.6, 118)], (60, 60, 70))
def wheel(P, t, top, R, ncab, col, legw, spin):
    hy = top - R
    for sx in (-1, 1): P.line([(sx * legw, 0), (0, hy)], (230, 230, 235), 3.2 if R > 100 else 2.6)
    P.ring(0, hy, R, (240, 240, 245), 2.0); P.ring(0, hy, R * .93, (200, 200, 210), 1.0)
    for k in range(ncab // 2):
        a = spin * t + 2 * math.pi * k / (ncab // 2); P.line([(0, hy), (R * math.cos(a), hy + R * math.sin(a))], (180, 180, 190), .6)
    for k in range(ncab):
        a = spin * t + 2 * math.pi * k / ncab; P.circle(R * math.cos(a), hy + R * math.sin(a), R * .055, col)
    P.circle(0, hy, R * .06, (120, 120, 130))
def highroller(P, t): wheel(P, t, 167.6, 79.25, 28, (255, 80, 120), 45, .25)
def aindubai(P, t): wheel(P, t, 250, 120, 48, (255, 200, 60), 70, .18)
# name key, height m, world x centre, drawn width m, draw
OBJ = [(0, 1.8, 0, .6, person), (1, 4.72, 7, 7, bigfoot), (2, 24.1, 55, 73, a380), (3, 56, 108, 24, shuttle),
       (4, 124, 130, 15, starship), (5, 167.6, 220, 160, highroller), (6, 250, 430, 245, aindubai)]
ST, TR = 3.5, 0.9
cams = [(ox, min(FIT / h, FIT / w)) for _, h, ox, w, f in OBJ]
ALL_X0, ALL_X1 = -1, 553
cams.append(((ALL_X0 + ALL_X1) / 2, 610 / (ALL_X1 - ALL_X0)))
NSTG = len(OBJ); INTRO = 0.0
T_ALL = NSTG * ST; DUR = T_ALL + 4.0 + 3.6
def cam(t):
    i = int(t // ST)
    if i >= NSTG: i0, i1, u = NSTG - 1, NSTG, ease((t - T_ALL) / 1.4)
    else:
        lt = t - i * ST
        if i == 0 or lt >= TR: return cams[i]
        i0, i1, u = i - 1, i, ease(lt / TR)
    (x0, s0), (x1, s1) = cams[i0], cams[i1]
    return (lerp(x0, x1, u), math.exp(lerp(math.log(s0), math.log(s1), u)))
class Pen:
    def __init__(s, d, ox, cx, sc): s.d, s.ox, s.cx, s.sc = d, ox, cx, sc
    def P(s, x, y): return (SX + (s.ox + x - s.cx) * s.sc, GY - y * s.sc)
    def poly(s, pts, col): s.d.polygon([s.P(*p) for p in pts], fill=col, outline=(20, 20, 30))
    def circle(s, x, y, r, col):
        c = s.P(x, y); R = max(1, r * s.sc); s.d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], fill=col, outline=(20, 20, 30))
    def ring(s, x, y, r, col, wm):
        c = s.P(x, y); R = r * s.sc; s.d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], outline=col, width=max(2, int(wm * s.sc)))
    def line(s, pts, col, wm): s.d.line([s.P(*p) for p in pts], fill=col, width=max(2, int(wm * s.sc)))
audio = Audio(DUR)
bed(audio, DUR - 2, bpm=108, root=43, amp=0.07, chords=((0, 4, 7), (-5, -1, 2), (-3, 0, 4), (-7, -3, 0)))
audio.put(0.05, whoosh(0.7, .5))
for i in range(NSTG):
    if i: audio.put(i * ST - .2, whoosh(1.0, .5 + .05 * i))
    audio.put(i * ST + TR, boom(0.7, 0.35 + 0.06 * i)); audio.put(i * ST + TR, tone(196 * 2 ** (i * 2 / 12), .6, .25, 5))
audio.put(T_ALL - .2, whoosh(1.6, .7)); audio.put(T_ALL + 1.4, ding(.5)); audio.put(T_ALL + 4.0, ding(.5))
WAV = f'{OUTD}/ep214-sizes.wav'; audio.save(WAV)
TX = {
 'en': dict(t1='HOW BIG? #1', t2='the tallest machines', cta='Guess how tall each one is!', m='{} m',
            names=['A PERSON', 'BIGFOOT 5', 'AIRBUS A380', 'SPACE SHUTTLE', 'STARSHIP', 'HIGH ROLLER', 'AIN DUBAI'],
            facts=['this is you', 'its tires are 3 m tall', 'tail as tall as an 8-storey building', 'flew at about 28,000 km/h',
                   'the tallest rocket ever built', '1,120 riders at once', "the world's biggest observation wheel"],
            all='ALL TOGETHER', p1='the person', p2='is still here', e1='Which one', e2='shocked you?', e3='Comment it below',
            follow='Follow for How Big? #2', handle='@congratsengineer'),
 'ar': dict(t1='كم حجمها؟ رقم 1', t2='أطول الآلات بالعالم', cta='خمّن طول كل وحدة!', m='{} متر',
            names=['إنسان', 'بيغ فوت 5', 'إيرباص A380', 'مكوك الفضاء', 'ستارشيب', 'هاي رولر', 'عين دبي'],
            facts=['هذا أنت', 'كفراته طولها 3 متر', 'ذيلها بطول عمارة 8 طوابق', 'كان يطير 28 ألف كم بالساعة تقريبًا',
                   'أطول صاروخ انبنى بالتاريخ', 'يشيل 1,120 راكب مرة وحدة', 'أكبر عجلة مراقبة بالعالم'],
            all='كلهم مع بعض', p1='الإنسان', p2='لسّا هنا', e1='مين فيهم', e2='صدمك أكثر؟', e3='اكتبه في التعليقات',
            follow='تابعنا عشان كم حجمها؟ رقم 2', handle='@kef.tenbeni'),
}
def render(lang):
    L = TX[lang]; tx = Txt(lang); out = f'{OUTD}/ep214-sizes-{lang}.mp4'; pr = writer(out, WAV)
    for fi in range(int(DUR * FPS)):
        t = fi / FPS; cx, sc = cam(min(t, T_ALL + 1.4))
        z = max(0, min(1, (math.log(300) - math.log(sc)) / (math.log(300) - math.log(1.1))))
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
        top = mix((255, 170, 120), (25, 20, 70), z ** 1.3); botc = mix((255, 225, 190), (120, 110, 200), z)
        for y in range(0, GY, 4): d.rectangle([0, y, W, y + 4], fill=mix(top, botc, y / GY))
        d.rectangle([0, GY, W, H], fill=(70, 60, 55)); d.rectangle([0, GY, W, GY + 12], fill=(90, 170, 80))
        stage = min(int(t // ST), NSTG)
        for i, (key, h, ox, w, f) in enumerate(OBJ):
            if i > stage: continue
            x0 = SX + (ox - w / 2 - cx) * sc; x1 = SX + (ox + w / 2 - cx) * sc
            if x1 < -50 or x0 > W + 50: continue
            f(Pen(d, ox, cx, sc), t)
        if t < T_ALL:
            key, h, ox, w, f = OBJ[stage]; lt = t - stage * ST
            if stage == 0 and t < 2.3:
                tx(d, 300, L['t1'], 110, (255, 255, 255), 10)
                tx(d, 440, L['t2'], 68, (255, 230, 90), 8)
                tx(d, 560, L['cta'], 54, (255, 255, 255), 6)
            elif lt >= TR or stage == 0:
                e = ease((lt - TR) / .25) if stage else 1
                tx(d, 300, L['names'][stage], 80, (255, 255, 255), 8)
                tx(d, 410, L['m'].format(f'{h:g}'), int(140 * (.6 + .4 * e)), (255, 230, 90), 10)
                tx(d, 585, L['facts'][stage], 54, (255, 255, 255), 6)
                xl = SX - (w / 2) * sc - 45; yt = GY - h * sc
                if xl > 110 and yt > 660:
                    d.line([(xl, GY), (xl, yt)], fill=(255, 230, 90), width=6)
                    for yy in (GY, yt): d.line([(xl - 20, yy), (xl + 20, yy)], fill=(255, 230, 90), width=6)
        elif t < T_ALL + 4.0:
            tx(d, 300, L['all'], 100, (255, 255, 255), 9)
            if t > T_ALL + 1.4:
                px = SX + (0 - cx) * sc
                tx(d, GY - 330, L['p1'], 54, (255, 230, 90), 6, x=px + 150)
                tx(d, GY - 260, L['p2'], 54, (255, 230, 90), 6, x=px + 150)
                d.line([(px + 40, GY - 185), (px + 6, GY - 25)], fill=(255, 230, 90), width=8)
                d.polygon([(px - 8, GY - 55), (px + 24, GY - 50), (px + 3, GY - 12)], fill=(255, 230, 90))
        else:
            im = Image.blend(im, Image.new('RGB', (W, H), (15, 15, 35)), 0.8 * ease((t - T_ALL - 4.0) / .3)); d = ImageDraw.Draw(im)
            tx(d, 480, L['e1'], 110, (255, 255, 255), 0)
            tx(d, 620, L['e2'], 110, (255, 230, 90), 0)
            tx(d, 830, L['e3'], 62, (220, 235, 255), 0)
            if t > DUR - 3.2: tx(d, 1000, L['follow'], 60, (255, 230, 90), 0)
        tx(d, 1400, L['handle'], 34, (255, 255, 255), 4, bold=False)
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait(); print('done', out, round(DUR, 1))
for lang in (sys.argv[1:] or ['en', 'ar']): render(lang)
