# Build "What is the tab under your car mirror for? Hidden feature #4" (15-second video, decoded engine, Dec 27 2026).
# Lines and facts: growth/playbook/hidden-feature-4-mirror.md (the glass is a wedge, the front reflects about 4%).
AUTO_FOLLOW = True
NEXT = {'en': 'HIDDEN FEATURE 5 NEXT', 'ar': 'ميزة مخفية 5 بكرا'}
_S = [0] + [i + 1 for i, w in enumerate(WORDS[:-1]) if w[-1] in '.?!؟']
ANCHORS = {LANG: [_S[k] for k in (0, 1, 2, 3, 4)]}
EVENTS = {}
LABELS = {'en': dict(q='WHAT IS IT FOR?', flip='FLIP IT!', wedge='A WEDGE', four='ONLY 4%', send='NIGHT DRIVING'),
          'ar': dict(q='وش فايدتها؟', flip='حرّكها!', wedge='زجاج مايل', four='4% بس', send='سواقة الليل')}
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); RED = (230, 70, 70); BLUE = (120, 200, 255); WHITE = (246, 246, 250)
BODY = (58, 60, 76); GLASS = (170, 222, 245); SILVER = (232, 236, 245)
def lab(t, k, p, col=YEL): slabel(t, L[k], p, col, 120)
def sfx(a):
    a.put(0.1, ding(0.1)); a.put(SC[1] + 0.45, popsnd(0.5)); a.put(SC[3] + 0.3, ding(0.1))
MATS = [0, 1]
def make_bg(kind):
    img = Image.new('RGBA', (W * S, H * S), (18, 22, 48, 255)); t = T(img); d = t.d
    for y in range(0, H, 6): d.rectangle(sc([0, y, W, y + 6]), fill=mix((14, 18, 44), (40, 44, 82), y / H))
    r = random.Random(4)
    for _ in range(50):
        x, y = r.uniform(0, W), r.uniform(100, 900); q = r.choice([2, 3])
        d.ellipse(sc([x - q, y - q, x + q, y + q]), fill=(255, 255, 240, r.randint(90, 200)))
    if kind == 0:                                   # from the driver's seat: windscreen frame, dashboard
        t.poly([(-20, 1420), (200, 1340), (760, 1330), (1100, 1430), (1100, 1940), (-20, 1940)], (34, 36, 52), 8)
        t.poly([(-20, -20), (150, -20), (-20, 900)], (34, 36, 52), 8)
    return img
def view(t, u, dim):
    # what stands in the mirror: the road behind with a car's two headlights
    x0, y0, x1, y1 = 135, 900, 705, 1140
    t.rr(x0, y0, x1, y1, 80, (60, 68, 66) if dim > .5 else (34, 42, 74), 6, False)
    d = t.d
    d.polygon(sc([360, 990, 480, 990, 640, 1132, 200, 1132]), fill=(46, 50, 64, 255))
    for x in (335, 505):
        if dim < .99:
            for i in range(10):
                a = i * math.pi / 5 + math.sin(u * 3) * .08
                ln = (125 + 30 * math.sin(u * 8 + i)) * (1 - dim)
                t.line([(x, 1035), (x + math.cos(a) * ln, 1035 + math.sin(a) * ln * .7)], (255, 232, 120, 255), 12 * (1 - dim) + 1)
        r = 46 - 30 * dim
        t.ell(x, 1035, r, r * .85, (255, 250, 200) if dim < .5 else (196, 190, 140), 0, False)
def mirror(t, u, dim=0.0, flip=0.0, ring=True):
    t.thick([(420, 760), (420, 890)], BODY, 46); t.rr(350, 720, 490, 780, 24, BODY, 6)
    t.rr(105, 872, 735, 1172, 110, BODY, 8)
    view(t, u, dim)
    ty = 1168 + 26 * flip
    t.rr(362, ty, 478, ty + 62, 20, (112, 116, 140), 6)
    if ring:
        g = 10 + 14 * abs(math.sin(u * 6))
        t.d.ellipse(sc([420 - 100 - g, ty + 31 - 58 - g, 420 + 100 + g, ty + 31 + 58 + g]), outline=YEL, width=14 * S)
def sc0(t, u, D):
    lab(t, 'q', u / 0.6 + 0.4); mirror(t, u)
def sc1(t, u, D):                    # a hand flips the tab, the glare dies
    lab(t, 'flip', u / 0.6)
    k = ease(min(1, max(0, u - 0.45) / 0.35))
    mirror(t, u, dim=k, flip=k, ring=k < .5)
    hand(t, 440, 1225 + 30 * k + 260 * (1 - ease(min(1, u / 0.4))), (250, 200, 80))
def diagram(t, u, weak):
    # the mirror from the side: a wedge of glass, thick at the top, silver on its back (left), front facing right
    t.poly([(150, 700), (310, 700), (235, 1330), (175, 1330)], GLASS, 7)
    t.line([(150, 700), (175, 1330)], OUT + (255,), 30); t.line([(150, 700), (175, 1330)], SILVER + (255,), 18)
    def beam(a, b, col, w, k):
        if k <= 0: return
        e = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        t.line([a, e], OUT + (255,), w + 10); t.line([a, e], col + (255,), w)
    k = ease(min(1, u / 0.5)); k2 = ease(min(1, max(0, u - 0.5) / 0.5))
    hit = (275, 1000)
    beam((760, 1210), hit, (255, 222, 80), 40, k)            # light from the car behind
    beam(hit, (165, 1010), (255, 222, 80), 34, k2)           # through the glass to the silver
    beam((165, 1010), (690, 700), (255, 222, 80), 40, ease(min(1, max(0, u - 1.0) / 0.5)))   # strong: up to the roof
    if weak:
        beam(hit, (610, 1000), (255, 248, 200), 9, ease(min(1, u / 0.6)))
        t.ell(660, 1000, 70, 44, WHITE, 6); t.ell(645, 1000, 28, 34, (70, 110, 200), 4, False); t.ell(638, 1000, 13, 16, OUT, 0, False)
    car_y = 1240
    t.rr(650, car_y, 790, car_y + 66, 20, RED, 6); t.rr(680, car_y - 40, 760, car_y + 8, 18, RED, 5)
    for x in (680, 760): t.ell(x, car_y + 70, 20, 20, (40, 40, 48), 4, False)
def sc2(t, u, D):
    lab(t, 'wedge', u / 0.6, BLUE); diagram(t, u, False)
def sc3(t, u, D):
    lab(t, 'four', u / 0.6); diagram(t, u + 2.0, False)
    k = ease(min(1, u / 0.6))
    hit = (275, 1000); e = (hit[0] + (590 - hit[0]) * k, 1000)
    t.line([hit, e], OUT + (255,), 22); t.line([hit, e], (255, 248, 200, 255), 10)
    g = 10 * abs(math.sin(u * 6))
    t.d.ellipse(sc([660 - 100 - g, 1000 - 74 - g, 660 + 100 + g, 1000 + 74 + g]), outline=YEL, width=12 * S)
    t.ell(660, 1000, 70, 44, WHITE, 6); t.ell(645, 1000, 28, 34, (70, 110, 200), 4, False); t.ell(638, 1000, 13, 16, OUT, 0, False)
def sc4(t, u, D):                    # the first picture again (the loop)
    lab(t, 'q', u / 0.6 + 0.4); mirror(t, u)
SCENES = [sc0, sc1, sc2, sc3, sc4]
MATI = [0, 0, 1, 1, 0]
