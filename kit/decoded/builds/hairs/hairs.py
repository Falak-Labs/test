# Build "Why do new tyres have tiny rubber hairs? #15" (Why series, car line C1, decoded engine, Dec 27 2026).
# Facts (checked Dec 27, jalopnik.com/1806094 and motor1.com/features/805426): the hairs are vent spews, rubber pushed
# into the mould's tiny air vents while the tyre is cured; no job on the road; worn off the tread quickly, can stay on the
# sidewall; not a proof of age. Age = the four digits of the date code (week, year) on the sidewall.
AUTO_FOLLOW = True
NEXT = {'en': 'WHY #16 NEXT', 'ar': 'ليش #16 بكرا'}
_S = [0] + [i + 1 for i, w in enumerate(WORDS[:-1]) if w[-1] in '.?!؟']
ANCHORS = {LANG: [_S[k] for k in ({'en': [0, 1, 3, 4, 5, 6, 7, 9], 'ar': [0, 1, 3, 4, 5, 6, 7, 9]}[LANG])]}
EVENTS = {}
LABELS = {'en': dict(q='WHY THE HAIRS?', no='FOR GRIP? NO!', hot='HOT MOULD', air='TRAPPED AIR', hair='A HAIR IS BORN',
                     wear='SIDES KEEP THEM', age='REAL AGE', why="THAT'S WHY!", week='WEEK', year='YEAR'),
          'ar': dict(q='ليش الشعر؟', no='للثبات؟ لا!', hot='قالب حار', air='هوا محبوس', hair='تكوّنت شعرة',
                     wear='على الجنب يبقى', age='العمر الحقيقي', why='عشان كذا!', week='الأسبوع', year='السنة')}
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); RED = (230, 70, 70); BLUE = (120, 200, 255); WHITE = (246, 246, 250)
RUB = (48, 48, 58); RUB2 = (86, 86, 100); STEEL = (168, 176, 196); HOT = (240, 120, 60)
def lab(t, k, col=YEL): slabel(t, L[k[0]], k[1], col, 120)
def sfx(a):
    a.put(0.1, ding(0.1)); a.put(SC[2], thud(0.3)); a.put(SC[4] + 1.0, popsnd(0.4)); a.put(SC[6] + 0.3, ding(0.1))
def hairs(t, cx, cy, r, ang, n=46, ln=34, k=1.0):
    for i in range(n):
        a = ang + i * 2 * math.pi / n
        l = ln * (0.75 + 0.25 * math.sin(i * 7.3)) * k
        if l < 2: continue
        p0 = (cx + math.cos(a) * r, cy + math.sin(a) * r); p1 = (cx + math.cos(a + .03) * (r + l), cy + math.sin(a + .03) * (r + l))
        t.line([p0, p1], OUT + (255,), 11); t.line([p0, p1], RUB2 + (255,), 5)
def wheel(t, cx, cy, r, ang):
    t.ell(cx, cy, r, r, RUB, 7)
    t.ell(cx, cy, r * .78, r * .78, (62, 62, 74), 4, False)
    t.ell(cx, cy, r * .55, r * .55, STEEL, 6)
    for k in range(5):
        a = ang + k * 2 * math.pi / 5
        t.thick([(cx, cy), (cx + math.cos(a) * r * .45, cy + math.sin(a) * r * .45)], (120, 126, 146), r * .09)
    t.ell(cx, cy, r * .12, r * .12, WHITE, 5)
def hero(t, u):
    ang = u * 0.7
    wheel(t, 420, 1130, 245, ang); hairs(t, 420, 1130, 245, ang)
    # one hair, magnified in a pulsing ring
    g = 10 + 10 * abs(math.sin(u * 6))
    t.ell(600, 820, 108 + g, 108 + g, YEL, 0, False); t.ell(600, 820, 100, 100, (200, 225, 245), 6, False)
    t.rr(545, 850, 655, 896, 12, RUB, 5)
    w = 10 * math.sin(u * 5)
    t.thick([(600, 854), (606, 805), (600 + w, 750)], RUB2, 18)
    t.line([(595, 928), (530, 960)], YEL + (255,), 10)
def sc0(t, u, D):
    lab(t, ('q', u / 0.6 + 0.4)); hero(t, u)
def sc1(t, u, D):                    # the wrong guess, crossed out
    lab(t, ('no', u / 0.6), RED)
    t.rr(0, 1375, W, 1420, 6, (90, 96, 112), 5)
    wheel(t, 420, 1130, 245, u * 4); hairs(t, 420, 1130, 245, u * 4)
    k = ease(min(1, max(0, u - 0.7) / 0.35))
    if k > 0:
        t.line([(220, 900), (220 + 420 * k, 900 + 440 * k)], OUT + (255,), 56); t.line([(220, 900), (220 + 420 * k, 900 + 440 * k)], RED + (255,), 34)
        t.line([(640, 900), (640 - 420 * k, 900 + 440 * k)], OUT + (255,), 56); t.line([(640, 900), (640 - 420 * k, 900 + 440 * k)], RED + (255,), 34)
def sc2(t, u, D):                    # the soft tyre pressed into a hot mould
    lab(t, ('hot', u / 0.6), HOT)
    k = ease(min(1, u / max(.1, D * .6)))
    wheel(t, 430, 1110, 200, 0.3)
    for side in (-1, 1):
        x = 430 + side * (215 + 200 * (1 - k))
        pts = [(x + side * 100, 850), (x + side * 100, 1370), (x, 1370)] + [(430 + side * (200 * math.cos(a) + 200 * (1 - k)), 1110 + 205 * math.sin(a)) for a in [math.pi * .42 - i * math.pi * .84 / 12 for i in range(13)]] + [(x, 850)]
        t.poly(pts, STEEL, 7)
        for j in range(3): t.rr(x + side * 40 - 16, 920 + j * 150, x + side * 40 + 16, 1000 + j * 150, 12, HOT, 3, False)
    if k >= 1:
        for j in range(3): steam(t, 300 + j * 130, 860, u + j * .3)
def cut(t, u, rise, lift=0.0):
    # cut through the mould wall: metal on top with one small vent, soft rubber below
    top = 640 - lift
    t.rr(90, top, 390, top + 400, 24, STEEL, 7); t.rr(490, top, 790, top + 400, 24, STEEL, 7)
    t.d.rectangle(sc([390, top, 490, top + 400]), fill=(28, 30, 44, 255))
    ry = 1150 - 110 * min(1, rise * 3)
    t.rr(90, ry, 790, 1400, 30, RUB, 7)
    h = max(0, rise - 0.33) / 0.67
    if h > 0:
        t.rr(400, ry - 380 * h, 480, ry + 40, 36, RUB, 6, False)
        t.d.rectangle(sc([404, ry - 6, 476, ry + 44]), fill=RUB + (255,))
    return ry
def sc3(t, u, D):                    # air trapped between rubber and metal; tiny holes
    lab(t, ('air', u / 0.6), BLUE)
    rise = 0.18 * min(1, u / D)
    ry = cut(t, u, rise)
    for i in range(7):
        x = 140 + i * 105; y = ry - 40 + 8 * math.sin(u * 7 + i)
        if 370 < x < 500: continue
        t.ell(x, y, 30, 26, (190, 230, 255), 4, False)
    g = 10 * abs(math.sin(u * 6))
    t.d.ellipse(sc([440 - 80 - g, 780 - 80 - g, 440 + 80 + g, 780 + 80 + g]), outline=YEL, width=14 * S)
def sc4(t, u, D):                    # air out, rubber follows, hardens into a hair
    lab(t, ('hair', u / 0.6))
    rise = 0.33 + 0.67 * ease(min(1, u / max(.1, D * .6)))
    lift = 190 * ease(min(1, max(0, u - D * .7) / 0.5))
    ry = cut(t, u, rise, lift)
    if rise < 0.98:
        for i in range(5):
            ph = (u * 1.3 + i / 5) % 1
            t.ell(440 + 14 * math.sin(i * 2), ry - 380 * (rise - .33) / .67 - 40 - 300 * ph, 22 - 8 * ph, 22 - 8 * ph, (190, 230, 255), 3, False)
def sc5(t, u, D):                    # the tread loses them, the sidewall keeps them
    lab(t, ('wear', u / 0.6))
    for i in range(12):
        x = (i * 110 - u * 520) % 1200 - 100
        t.rr(x, 1385, x + 60, 1400, 6, WHITE, 0, False)
    ang = u * 5
    wheel(t, 420, 1130, 245, ang)
    k = max(0, 1 - u / max(.1, D * .4))
    hairs(t, 420, 1130, 245, ang, k=k)
    if k <= 0:
        t.d.ellipse(sc([420 - 190, 1130 - 190, 420 + 190, 1130 + 190]), outline=YEL, width=12 * S)
        hairs(t, 420, 1130, 162, ang, n=20, ln=30)
def sc6(t, u, D):                    # the date code
    lab(t, ('age', u / 0.6), BLUE)
    t.ell(440, 1660, 700, 700, RUB, 8, False); t.ell(440, 1660, 420, 420, STEEL, 7, False)
    k = ease(min(1, u / 0.4))
    t.rr(230, 990, 650, 1150, 80, (80, 80, 96), 6)
    t.text(350, 1070, '35', int(100 * (0.6 + 0.4 * k)), WHITE + (255,), 6, font=F_EN)
    t.text(530, 1070, '26', int(100 * (0.6 + 0.4 * k)), WHITE + (255,), 6, font=F_EN)
    for j, (x, key, col) in enumerate(((300, 'week', YEL), (580, 'year', BLUE))):
        if u > D * (.45 + .2 * j):
            t.line([(x + (50 if j == 0 else -50), 1010), (x, 900)], col + (255,), 10)
            t.rr(x - 125, 790, x + 125, 900, 24, col, 6)
            t.text(x, 848, L[key], 56, (44, 34, 52, 255), 0)
def sc7(t, u, D):                    # that is why: the first picture again
    lab(t, ('why', u / 0.6)); hero(t, u)
SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 0, 3, 2, 2, 0, 1, 0]
