# Build 217: "Post-it notes started as a failed glue" (decoded style, Dec 19 2026 midday run). Run with ../../decoded.py.
# Facts: Spencer Silver (3M) made a weak, re-stickable adhesive of microspheres in 1968 while aiming for a strong one;
# Art Fry, a 3M colleague, wanted a bookmark for his church choir hymnal (1974); launched as Post-it Notes in 1980;
# the canary yellow came from the yellow scrap paper the lab next door had.
# ANCHORS are word indexes (first words: Post-it, In, It, Then, He, Here's, The, The, Blades, And, Follow).
ANCHORS = {'en': [0, 7, 29, 54, 79, 101, 120, 143, 162, 176, 190],
           'ar': [0, 8, 24, 39, 56, 71, 86, 102, 118, 128, 140]}
EVENTS = {'en': dict(failed='failed', barely='barely', stayed='stayed', yellow='yellow'),
          'ar': dict(failed='فاشل', barely='يالله', stayed='ثبتت', yellow='أصفر؟')}
LABELS = {
 'en': dict(failed='FAILED GLUE', y68='1968', strong='SUPER GLUE?', barely='BARELY STICKS', stick='STICK', peel='PEEL', again='STICK AGAIN',
            fry='ART FRY', stays='IT STAYS!', s1='1  GLUE STRIPE', balls='TINY STICKY BALLS', s2='2  STACK', s3='3  CUT', why='WHY YELLOW?', scrap='SCRAP PAPER!'),
 'ar': dict(failed='غرا فاشل', y68='1968', strong='غرا قوي؟', barely='يالله يلزق', stick='يلزق', peel='ينشال', again='يرجع يلزق',
            fry='آرت', stays='ثبتت!', s1='1  خط غرا', balls='كرات صغيرة لزقة', s2='2  رص', s3='3  قص', why='ليش أصفر؟', scrap='ورق زايد!'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 222, 70); PINK = (255, 150, 190); BLUE = (120, 200, 255)

def sfx(a):
    a.put(EVT['failed'], thud(0.6)); a.put(EVT['barely'], thud(0.5)); a.put(EVT['stayed'], ding(0.12)); a.put(EVT['yellow'], ding(0.1))
    for k in range(8): a.put(SC[8] + 0.6 + k * 0.55, thud(0.22))

def note(t, cx, cy, s, col=YEL, peel=0.0, rot=0.0, lines=True):
    h = s / 2
    pts = [(-h, -h), (h, -h), (h, h - peel * s * .6), (h - peel * s * .6, h), (-h, h)]
    c, sn = math.cos(rot), math.sin(rot)
    P = [(cx + x * c - y * sn, cy + x * sn + y * c) for x, y in pts]
    t.poly(P, col, 5)
    t.poly([P[0], P[1], (P[1][0] + (P[2][0] - P[1][0]) * .18, P[1][1] + (P[2][1] - P[1][1]) * .18),
            (P[0][0] + (P[4][0] - P[0][0]) * .18, P[0][1] + (P[4][1] - P[0][1]) * .18)], dk(col, .9), 0)
    if peel > 0:
        t.poly([P[2], P[3], (P[2][0] - peel * s * .5, P[2][1] - peel * s * .1)], lt(col, .4), 4)
    if lines:
        for k in range(3):
            y = -h + s * (.38 + k * .17)
            t.line([(cx + (-h + s * .12) * c - y * sn, cy + (-h + s * .12) * sn + y * c), (cx + (h - s * .15) * c - y * sn, cy + (h - s * .15) * sn + y * c)], (150, 120, 40, 200), 5)

def sc0(t, u, D):                      # hook: a note on the board, corner flapping; "failed glue"
    tf = EVT['failed'] - SC[0]
    note(t, 380, 1160, 420, YEL, 0.25 + 0.15 * math.sin(u * 4), rot=-0.06)
    note(t, 600, 1000, 170, PINK, 0, rot=0.12); note(t, 170, 980, 150, BLUE, 0, rot=-0.15)
    stamp(t, 380, 760, L['failed'], (u - tf) / 1.0, rot=-6)

def flask(t, cx, by, col, u):
    t.poly([(cx - 30, by - 200), (cx + 30, by - 200), (cx + 30, by - 130), (cx + 100, by), (cx - 100, by), (cx - 30, by - 130)], (225, 240, 250), 5)
    t.poly([(cx - 62, by - 70), (cx + 62, by - 70), (cx + 100, by - 4), (cx - 100, by - 4)], col, 4)
    for k in range(3):
        ph = (u * .9 + k / 3) % 1
        t.ell(cx - 30 + k * 30, by - 80 - ph * 160, 10 * (1 - ph) + 3, 10 * (1 - ph) + 3, lt(col, .4), 3, False)

def sc1(t, u, D):                      # 1968: a chemist tries for super strong glue, gets a weak one
    label(t, 400, 690, L['y68'], u / 0.8, (255, 214, 60), 130)
    tb = EVT['barely'] - SC[1]
    person(t, 200, 1500, 0.95, (250, 250, 250), (90, 60, 40), armR=(360, 1230), glasses=True)
    flask(t, 470, 1300, (140, 220, 150), u)
    if u < tb: label(t, 450, 880, L['strong'], (u - 1.5) / 0.8, (255, 255, 255), 66)
    else: stamp(t, 420, 880, L['barely'], (u - tb) / 1.0, rot=-6)

def sc2(t, u, D):                      # stick, peel, stick again ... nobody knew what for
    t.rr(150, 900, 630, 1340, 10, (205, 170, 120), 6)
    ph = (u % 2.4) / 2.4
    lift = math.sin(min(1, max(0, (ph - .3) / .4)) * math.pi) * 1.0
    note(t, 390, 1120 - 120 * lift, 260, YEL, 0.6 * lift, rot=-0.3 * lift)
    words = [L['stick'], L['peel'], L['again']]
    w = words[0] if ph < .35 else (words[1] if ph < .6 else words[2])
    label(t, 390, 760, w, 1, (255, 214, 60), 90)
    if u > D * .55:
        for q in range(3): label(t, 200 + q * 190, 1450, '?', (u - D * .55 - q * .2) / .5, (255, 255, 255), 110)

def book(t, cx, cy, s=1.0, open_=1.0):
    t.poly([(cx, cy - 140 * s), (cx - 260 * s, cy - 170 * s), (cx - 260 * s, cy + 140 * s), (cx, cy + 170 * s)], (250, 245, 235), 5)
    t.poly([(cx, cy - 140 * s), (cx + 260 * s, cy - 170 * s), (cx + 260 * s, cy + 140 * s), (cx, cy + 170 * s)], (250, 245, 235), 5)
    for k in range(5):
        y = cy - 100 * s + k * 50 * s
        t.line([(cx - 220 * s, y - 10 * s), (cx - 30 * s, y)], (160, 150, 140), 4); t.line([(cx + 30 * s, y), (cx + 220 * s, y - 10 * s)], (160, 150, 140), 4)

def sc3(t, u, D):                      # Art Fry in the choir: paper bookmarks keep falling out
    label(t, 400, 690, L['fry'], u / 0.8, (120, 220, 255), 110)
    book(t, 390, 1080, 0.9)
    for q in range(3):
        ph = ((u - q * .5) * .5) % 1
        if u > q * .5:
            x = 300 + q * 90 + 40 * math.sin(ph * 6); y = 1000 + ph * 480
            t.rr(x - 22, y - 70, x + 22, y + 70, 4, (250, 250, 250), 4, False)
    for q in range(4):
        ph = (u * .4 + q / 4) % 1
        x = 140 + q * 140; y = 900 - ph * 120
        t.ell(x, y, 16, 12, (255, 255, 255, int(255 * (1 - ph))), 0, False); t.line([(x + 14, y), (x + 14, y - 50)], (255, 255, 255, int(255 * (1 - ph))), 5)

def sc4(t, u, D):                      # weak glue on the bookmark: it stays and peels off clean
    ts = EVT['stayed'] - SC[4]
    book(t, 390, 1120, 0.9)
    k = ease(u / 1.4)
    note(t, 470, lerp(860, 1010, k), 150, YEL, 0, rot=0.1, lines=False)
    if u > ts:
        label(t, 400, 760, L['stays'], (u - ts) / 0.8, (130, 230, 120), 110)
        sparkle(t, 580, 950, u)

def roll(t, cx, cy, r, ang, col=(250, 250, 245)):
    t.ell(cx, cy, r, r, col, 6)
    for k in range(1, 5): t.d.ellipse(sc([cx - r + k * r / 5, cy - r + k * r / 5, cx + r - k * r / 5, cy + r - k * r / 5]), outline=(200, 200, 190), width=3 * S)
    t.ell(cx, cy, r * .2, r * .2, (180, 150, 110), 4, False)
    t.line([(cx, cy), (cx + math.cos(ang) * r * .2, cy + math.sin(ang) * r * .2)], OUT, 4)

def sc5(t, u, D):                      # a giant paper roll gets a thin glue stripe along one edge
    label(t, 400, 690, L['s1'], u / 0.8, (255, 214, 60), 96)
    roll(t, 190, 1000, 120, u * 2)
    t.poly([(190, 1120), (660, 1120), (660, 1330), (250, 1330)], (250, 250, 245), 5)
    sx = 660 - ((u * 120) % 1)
    k = min(1, u / 2.5)
    t.line([(250, 1150), (250 + 410 * k, 1150)], (255, 200, 80, 230), 16)
    nx = 250 + 410 * k
    t.rr(nx - 30, 960, nx + 30, 1100, 10, (230, 120, 60), 5); t.poly([(nx - 20, 1100), (nx + 20, 1100), (nx, 1135)], (230, 120, 60), 4)

def sc6(t, u, D):                      # microscope: tiny sticky balls, only a few touch the page
    t.ell(400, 1120, 270, 270, (235, 245, 250), 8, False)
    t.line([(160, 1260), (640, 1260)], (120, 90, 60), 10)
    rnd = random.Random(5)
    for q in range(9):
        r = 18 + rnd.random() * 26; x = 190 + q * 52; y = 1000 + rnd.random() * 30
        touch = q in (1, 4, 7)
        yy = 1250 - r if touch else y + 120 * ease(u / 2) * 0.5
        t.ell(x, min(yy, 1250 - r), r, r, (255, 200, 80) if touch else (255, 230, 160), 4)
        if touch and u > 1.5: sparkle(t, x, 1250, u + q, (255, 255, 255), 0.5)
    t.d.ellipse(sc([130, 850, 670, 1390]), outline=OUT, width=12 * S)
    t.rr(560, 1330, 620, 1520, 14, (90, 95, 110), 5)
    label(t, 400, 720, L['balls'], (u - 0.3) / 0.8, (255, 214, 60), 72)

def sc7(t, u, D):                      # sheets stacked into a thick block, stripes lined up
    label(t, 400, 690, L['s2'], u / 0.8, (120, 220, 255), 100)
    n = int(min(12, u * 4))
    for q in range(n):
        y = 1450 - q * 40
        t.rr(170, y - 36, 610, y, 4, YEL, 4)
        t.line([(176, y - 18), (250, y - 18)], (230, 160, 30), 12)
    if n < 12:
        k = (u * 4) % 1
        y = lerp(880, 1450 - n * 40, k)
        t.rr(170, y - 36, 610, y, 4, YEL, 4)

def sc8(t, u, D):                      # blades slice the block into little squares, pads wrapped
    label(t, 400, 690, L['s3'], u / 0.8, (255, 120, 170), 100)
    cut = int(min(4, max(0, (u - 0.6) / 0.55)))
    for q in range(4):
        x0 = 170 + q * 115 + (14 * q if q < cut else 0)
        t.rr(x0, 1120, x0 + 105, 1440, 6, YEL, 5)
        for z in range(8): t.line([(x0 + 4, 1140 + z * 36), (x0 + 101, 1140 + z * 36)], (220, 180, 50), 3)
    bx = 170 + max(1, min(4, cut + 1)) * 115
    blade(t, min(bx, 640), 900, 1110, ((u - 0.6) % 0.55) / 0.55 if 0.6 < u < 3.0 else 0)
    if u > 3.2: box(t, 400, 1560, 300, 100, (120, 190, 240), 0.5)

def sc9(t, u, D):                      # why yellow? the lab next door only had yellow scrap paper
    t.rr(150, 860, 470, 1460, 12, (200, 150, 100), 6)
    t.ell(430, 1180, 14, 14, (240, 200, 80), 4, False)
    t.rr(200, 900, 420, 1000, 8, (170, 220, 250), 5)
    for q in range(6):
        note(t, 520 + (q % 2) * 40, 1440 - q * 50, 180, YEL, 0, rot=(q % 3 - 1) * 0.12, lines=False)
    ty = EVT['yellow'] - SC[9]
    label(t, 400, 720, L['why'], u / 0.8, (255, 214, 60), 96)
    if u > ty + 1.2: label(t, 400, 830, L['scrap'], (u - ty - 1.2) / 0.8, (255, 255, 255), 72)

def sc10(t, u, D):
    follow_card(t, u, lambda t, u: (note(t, 330, 1250, 300, PINK, 0, rot=-0.1), note(t, 420, 1200, 320, YEL, 0.2 + 0.1 * math.sin(u * 3), rot=0.06)))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [2, 0, 3, 1, 0, 2, 3, 1, 0, 2, 0]
