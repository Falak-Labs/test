# Build "What if your tyres had no grooves? #6" (What-if series, decoded engine, Dec 27 2026).
# Facts: new tyres can disperse up to 30 litres of water a second at 80 km/h, less as they wear; aquaplaning = a wedge of
# water lifts the tyre, no steering or braking (continental-tires.com/za/en/tyre-knowledge/aquaplaning; the 30 litres also in
# lifestyleandtech.co.za 2025-07-07). Slick tyres put more rubber on a dry road and are changed when it rains
# (motor1.com/features/806642, en.wikipedia.org/wiki/Racing_slick). The speeds of the steps are an illustration.
AUTO_FOLLOW = True
NEXT = {'en': 'WHAT IF #7 NEXT', 'ar': 'وش يصير لو #7 بكرا'}
_S = [0] + [i + 1 for i, w in enumerate(WORDS[:-1]) if w[-1] in '.?!؟']
ANCHORS = {LANG: [_S[k] for k in ({'en': [0, 1, 2, 3, 4, 6, 7, 8, 9, 10], 'ar': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]}[LANG])]}
EVENTS = {}
LABELS = {'en': dict(q='NO GROOVES?', a='LIGHT RAIN', b='A WEDGE!', c='HALF FLOATING', d='30 LITRES A SECOND', e='IT FLOATS!', f='NO BRAKES!', g='DRY = MORE GRIP', h='RACING SLICKS', i='WOULD YOU?'),
          'ar': dict(q='بدون نقشة؟', a='مطر خفيف', b='الموية تتكوّم!', c='نصه طافي', d='30 لتر بالثانية', e='طفى!', f='ما فيه فرامل!', g='ناشف = يمسك أحسن', h='سيارات السباق', i='تسوق عليها؟')}
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); RED = (230, 70, 70); BLUE = (120, 200, 255); WHITE = (246, 246, 250)
RUB = (46, 46, 56); STEEL = (170, 178, 198); WATER = (80, 160, 255); PAINT = (214, 64, 72)
GY = 1370                                    # the road
MATS = [0, 1, 2, 3]
def make_bg(kind):
    day = kind == 3
    img = Image.new('RGBA', (W * S, H * S), (20, 26, 52, 255)); t = T(img); d = t.d
    top, bot = [((26, 34, 70), (60, 74, 120)), ((14, 18, 40), (40, 50, 86)), ((10, 14, 34), (30, 44, 80)), ((110, 180, 240), (210, 234, 250))][kind]
    for y in range(0, GY, 6): d.rectangle(sc([0, y, W, y + 6]), fill=mix(top, bot, y / GY))
    if day:
        t.ell(160, 620, 80, 80, YEL, 0, False)
        t.rr(-20, 760, 1100, 900, 8, (150, 156, 176), 6)        # a grandstand
        r = random.Random(3)
        for _ in range(160):
            x, y = r.uniform(0, W), r.uniform(778, 884)
            d.ellipse(sc([x - 8, y - 8, x + 8, y + 8]), fill=r.choice([(230, 70, 70), (255, 214, 60), (80, 140, 230), (250, 250, 250)]) + (255,))
    else:
        for x in (60, 1010):
            t.rr(x - 10, 560, x + 10, GY, 4, (70, 76, 100), 4, False); t.ell(x, 550, 40, 24, (255, 226, 140), 4, False)
            d.polygon(sc([x - 30, 570, x + 30, 570, x + 150, GY, x - 150, GY]), fill=(255, 226, 140, 38))
    d.rectangle(sc([0, GY, W, H]), fill=(96, 98, 108, 255) if day else (30, 34, 52, 255))
    d.line(sc([0, GY, W, GY]), fill=OUT, width=7 * S)
    if day:
        for x in range(0, W, 90): d.rectangle(sc([x, GY + 4, x + 45, GY + 26]), fill=(230, 70, 70, 255))
    else:
        r = random.Random(9)
        for _ in range(40):
            x, y = r.uniform(0, W), r.uniform(GY + 20, H)
            d.line(sc([x, y, x + r.uniform(30, 110), y]), fill=(150, 170, 220, 120), width=4 * S)
    return img
def lab(t, k, p, col=YEL): slabel(t, L[k], p, col, 120)
def sfx(a):
    a.put(0.1, thud(0.3))
    for k in (1, 2, 3, 4): a.put(SC[k] + 0.1, tick(0.25))
    a.put(SC[5] + 0.2, whoosh(0.8, 0.3)); a.put(SC[6] + 1.2, thud(0.3))
from safe import tick
def rain(t, u, n):
    r = random.Random(5)
    for i in range(n):
        x = r.uniform(-100, W); y = (r.uniform(0, GY) + u * 1500) % (GY - 40)
        t.line([(x + y * .12, y), (x + y * .12 + 8, y + 46)], (160, 200, 255, 150), 4)
def counter(t, n):
    t.rr(100, 640, 360, 806, 24, (34, 38, 56), 6)
    t.text(230, 706, str(int(n)), 92, (150, 255, 180, 255) if n < 60 else (255, 130, 110, 255), 4, font=F_EN)
    t.text(230, 772, 'km/h', 36, (235, 238, 245, 255), 3, font=F_EN)
def tyre(t, cx, cy, r, ang, grooves=False):
    t.ell(cx, cy, r, r, RUB, 7)
    if grooves:
        for i in range(22):
            a = ang + i * 2 * math.pi / 22
            t.line([(cx + math.cos(a) * (r - 46), cy + math.sin(a) * (r - 46)), (cx + math.cos(a + .1) * (r + 2), cy + math.sin(a + .1) * (r + 2))], (150, 200, 255, 255), 14)
    t.ell(cx, cy, r * .6, r * .6, STEEL, 6)
    for k in range(5):
        a = ang + k * 2 * math.pi / 5
        t.thick([(cx, cy), (cx + math.cos(a) * r * .48, cy + math.sin(a) * r * .48)], (118, 124, 146), r * .1)
    t.ell(cx, cy, r * .13, r * .13, WHITE, 5)
    t.d.arc(sc([cx - r * .86, cy - r * .86, cx + r * .86, cy + r * .86]), 200, 260, fill=(150, 154, 170), width=8 * S)
def arch(t, cx, cy, r):
    pts = [(cx + math.cos(a) * (r + 40), cy + math.sin(a) * (r + 40)) for a in [math.pi + i * math.pi / 16 for i in range(17)]]
    out = [(cx + math.cos(a) * (r + 110), cy + math.sin(a) * (r + 110)) for a in [2 * math.pi - i * math.pi / 16 for i in range(17)]]
    t.poly(pts + out, PAINT, 7)
def water(t, u, depth):
    if depth <= 0: return
    pts = [(-20, GY + 30)] + [(x, GY - depth + 7 * math.sin(x * .03 - u * 12)) for x in range(-20, 1121, 30)] + [(1110, GY + 30)]
    t.d.polygon([(x * S, y * S) for x, y in pts], fill=WATER + (255,))
    t.line(pts[1:-1], (200, 232, 255, 255), 6)
def spray(t, u, x, y, k, side=1):
    for i in range(12):
        ph = (u * 2.4 + i / 12) % 1
        a = .25 + 1.0 * ((i * 5) % 12) / 12
        px = x + side * math.cos(a) * 240 * ph * k; py = y - math.sin(a) * 190 * ph * k + 150 * ph * ph
        t.ell(px, py, 16 * (1 - ph * .6), 16 * (1 - ph * .6), (170, 214, 255), 3, False)
def wedge(t, u, x, h, back=0.0):
    # the wedge of water in front of the wheel (it rolls to the right); back = how far it reaches under the tyre
    t.poly([(x - back, GY - 6), (x + 20, GY - h), (x + 120, GY - h * .45), (x + 220, GY - 6)], (110, 190, 255), 6)
def rig(t, u, lift, r=240, cx=410, ang=None, grooves=False, wob=0.0):
    cy = GY - r - lift + wob * math.sin(u * 9)
    arch(t, cx, cy, r); tyre(t, cx, cy, r, u * 6 if ang is None else ang, grooves)
    return cy
def hook(t, u):
    k = ease(min(1, u / 0.35))
    rain(t, u, 60)
    water(t, u, 16 + 40 * k)
    rig(t, u, 16 + 44 * k)
    wedge(t, u, 520, 40 + 150 * k)
    spray(t, u, 640, GY - 90, k)
def sc0(t, u, D):
    lab(t, 'q', u / 0.6 + 0.4); hook(t, u)
def sc1(t, u, D):                    # 30: the water still slips out at the sides
    lab(t, 'a', u / 0.6, BLUE); rain(t, u, 30); water(t, u, 22)
    rig(t, u, 0); counter(t, 30)
    spray(t, u, 300, GY - 30, .8, -1); spray(t, u, 520, GY - 30, .8, 1)
def sc2(t, u, D):                    # 50: a wedge builds in front
    lab(t, 'b', u / 0.6, BLUE); rain(t, u, 90); water(t, u, 42)
    rig(t, u, 10); counter(t, 50)
    wedge(t, u, 540, 60 + 130 * ease(min(1, u / max(.1, D * .7))), 40)
    spray(t, u, 650, GY - 100, .8)
def sc3(t, u, D):                    # 65: the front half rides on water
    lab(t, 'c', u / 0.6); rain(t, u, 90); water(t, u, 64)
    k = ease(min(1, u / max(.1, D * .7)))
    rig(t, u, 34 + 16 * k); counter(t, 65)
    wedge(t, u, 540, 180, 60 + 130 * k); spray(t, u, 660, GY - 110, 1)
def sc4(t, u, D):                    # 80: the grooved tyre pumps the water away
    lab(t, 'd', u / 0.6, BLUE); rain(t, u, 100); water(t, u, 52)
    rig(t, u, 0, grooves=True); counter(t, 80)
    spray(t, u, 280, GY - 40, 1.25, -1); spray(t, u, 540, GY - 40, 1.25, 1)
def sc5(t, u, D):                    # the smooth one floats
    lab(t, 'e', u / 0.6, RED); rain(t, u, 100); water(t, u, 90)
    rig(t, u, 110 * ease(min(1, u / .5)), wob=12); counter(t, 80)
def sc6(t, u, D):                    # turn, brake: nothing
    lab(t, 'f', u / 0.6, RED); rain(t, u, 100); water(t, u, 90)
    rig(t, u, 110, ang=1.0 if u > D * .5 else u * 6, wob=12); counter(t, 80)
    wob = 0.7 * math.sin(u * 5)
    wx, wy = 560, 700
    t.d.ellipse(sc([wx - 105, wy - 105, wx + 105, wy + 105]), outline=OUT, width=40 * S)
    t.d.ellipse(sc([wx - 101, wy - 101, wx + 101, wy + 101]), outline=(200, 206, 222), width=28 * S)
    for a in (wob, wob + math.pi, wob + math.pi / 2):
        t.thick([(wx, wy), (wx + math.cos(a) * 88, wy + math.sin(a) * 88)], (200, 206, 222), 18)
    t.ell(wx, wy, 30, 30, RED, 5)
def patch(t, x0, x1):
    t.rr(x0, GY - 12, x1, GY + 26, 14, (110, 230, 140), 6)
def sc7(t, u, D):                    # dry road: more rubber on the ground
    lab(t, 'g', u / 0.6, (110, 220, 140))
    rig(t, u, 0)
    k = ease(min(1, u / .5))
    patch(t, 410 - 40 - 110 * k, 410 + 40 + 110 * k)
    for x in (300, 410, 520): arrow(t, x, GY + 150, x, GY + 46, (110, 230, 140, 255), 18)
def sc8(t, u, D):                    # racing cars; then the rain comes
    lab(t, 'h', u / 0.6)
    for i in range(10):
        x = (i * 160 - u * 900) % 1500 - 200
        t.line([(x, 960 + (i % 3) * 60), (x + 110, 960 + (i % 3) * 60)], (255, 255, 255, 200), 8)
    t.poly([(90, 1270), (120, 1170), (240, 1180), (330, 1110), (460, 1120), (540, 1200), (760, 1270), (760, 1300), (90, 1300)], PAINT, 7)
    t.rr(60, 1070, 160, 1110, 8, PAINT, 6); t.line([(110, 1110), (130, 1180)], OUT + (255,), 16)
    t.ell(390, 1115, 40, 40, YEL, 5)
    tyre(t, 210, GY - 100, 100, u * 12); tyre(t, 610, GY - 90, 90, u * 12)
    if u > D * .55: rain(t, u, int(110 * min(1, (u - D * .55) / .4)))
def sc9(t, u, D):                    # the first picture again (the loop)
    lab(t, 'i', u / 0.6 + 0.4); hook(t, u)
SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9]
MATI = [0, 0, 1, 2, 1, 2, 2, 3, 3, 0]
