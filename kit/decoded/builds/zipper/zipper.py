# Long-only story (Dec 19 2026 midday run): "The zipper was first called a clasp locker". Run with ../../decoded.py ... --story.
# Facts: Whitcomb L. Judson showed his "clasp locker" (a hook-and-eye shoe fastener) at the 1893 Chicago World's Fair; it
# came apart easily and sold poorly; Gideon Sundback's 1913 "hookless fastener" used interlocking scoops (teeth); B.F. Goodrich
# put it on rubber galoshes in 1923 and named them "Zippers" for the sound; each tooth has a bump (top) and a hole (bottom);
# the Y-shaped slider presses teeth together or wedges them apart; top and bottom stops keep the slider on.
# ANCHORS are word indexes (first words: The, In, It, Then, It, Here's, Each, The, Move, Little, Follow).
ANCHORS = {'en': [0, 15, 34, 47, 69, 92, 112, 124, 149, 159, 180],
           'ar': [0, 15, 27, 35, 49, 67, 82, 90, 111, 117, 130]}
EVENTS = {'en': dict(pop='popping', held='held.', zip='Zippers,'),
          'ar': dict(pop='ينفك', held='يثبت.', zip='زيبر،')}
LABELS = {
 'en': dict(hook='CLASP LOCKER', y93='1893', fair="WORLD'S FAIR", flop='FLOP!', y13='1913', holds='IT HOLDS!', zip='ZIP!', name='ZIPPER',
            s1='1  STAMP TEETH', bump='BUMP', hole='HOLE', s2='2  SLIDER', open_='OPEN!', stops='STOPS', bill='BILLIONS A YEAR'),
 'ar': dict(hook='قفل المشبك', y93='1893', fair='معرض شيكاغو', flop='فشل!', y13='1913', holds='صار يثبت!', zip='زيب!', name='زيبر',
            s1='1  كبس الأسنان', bump='نتوء', hole='فتحة', s2='2  السحّابة', open_='انفتح!', stops='قطع الطرف', bill='مليارات كل سنة'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
TAPE = (70, 120, 200); TOOTH = (215, 220, 230)

def sfx(a):
    a.put(EVT['pop'], thud(0.5)); a.put(EVT['held'], ding(0.12)); a.put(EVT['zip'], noise(0.4, 0.3, 4, 3))
    for k in range(6): a.put(SC[5] + 0.5 + k * 0.6, thud(0.3))
    a.put(SC[7] + 0.5, noise(1.5, 0.12, 1, 3)); a.put(SC[8] + 0.3, noise(1.0, 0.12, 1, 3))

def zipper(t, cx, y0, y1, ys, tooth=TOOTH, tape=TAPE, w=70, spread=0.3, slider=True):
    """Vertical zipper from y0 (top) to y1; teeth below the slider y ys are closed, above it they open in a V."""
    pts_l, pts_r = [], []
    for y in range(int(y0), int(y1) + 1, 20):
        off = max(0, ys - y) * spread
        pts_l.append((cx - 18 - off, y)); pts_r.append((cx + 18 + off, y))
    for side, pts in ((-1, pts_l), (1, pts_r)):
        outer = [(x + side * w, y) for x, y in pts]
        t.poly(pts + outer[::-1], tape, 5)
    for i, y in enumerate(range(int(y0), int(y1) + 1, 20)):
        off = max(0, ys - y) * spread
        if i % 2 == 0: t.rr(cx - 34 - off, y - 8, cx + 8 - off, y + 8, 4, tooth, 3, False)
        else: t.rr(cx - 8 + off, y - 8, cx + 34 + off, y + 8, 4, tooth, 3, False)
    if slider:
        t.poly([(cx - 50, ys - 40), (cx + 50, ys - 40), (cx + 34, ys + 40), (cx - 34, ys + 40)], (190, 195, 210), 5)
        t.rr(cx - 14, ys + 30, cx + 14, ys + 120, 8, (170, 175, 190), 4)

def sc0(t, u, D):                      # hook: a zipper that keeps popping open
    ys = 1000 + 400 * (0.5 + 0.5 * math.sin(u * 2.2))
    zipper(t, 400, 880, 1500, ys)
    label(t, 400, 740, L['hook'], (u - 0.6) / 0.8, (255, 214, 60), 96, rot=-3)

def boot(t, cx, by, col=(140, 90, 60), s=1.0):
    t.poly([(cx - 70 * s, by - 300 * s), (cx + 50 * s, by - 300 * s), (cx + 60 * s, by - 90 * s), (cx + 200 * s, by - 60 * s), (cx + 200 * s, by), (cx - 70 * s, by)], col, 6)
    t.rr(cx - 80 * s, by - 20 * s, cx + 210 * s, by + 10 * s, 8, dk(col, .6), 4, False)

def sc1(t, u, D):                      # 1893 Chicago World's Fair: a hook fastener for shoes
    label(t, 400, 690, L['y93'], u / 0.8, (255, 214, 60), 130)
    t.rr(130, 880, 670, 960, 10, (230, 70, 70), 6)
    for q in range(6): t.rr(130 + q * 90, 960, 175 + q * 90, 1010, 6, (255, 255, 255) if q % 2 else (230, 70, 70), 3, False)
    label(t, 400, 922, L['fair'], 1, (255, 255, 255), 44)
    t.rr(170, 1300, 630, 1500, 10, (200, 150, 100), 6)
    boot(t, 340, 1300, s=0.9)
    for q in range(5): t.ell(300, 1050 + q * 45, 10, 10, (230, 230, 240), 3, False)

def sc2(t, u, D):                      # it kept popping open; almost nobody bought it
    tp = EVT['pop'] - SC[2]
    boot(t, 330, 1450, s=1.2)
    for q in range(5):
        k = ease((u - tp - q * 0.1) / 0.5) if u > tp else 0
        x = 290 + k * (120 + q * 30) * (1 if q % 2 else -1); y = 1150 + q * 45 - k * 200
        t.line([(x, y), (x + 20, y - 10), (x + 26, y + 6)], (230, 230, 240), 7)
    if u > tp: burst(t, 300, 1200, (u - tp) / 0.5)
    stamp(t, 400, 800, L['flop'], (u - tp - 1.0) / 1.0, rot=-8)

def sc3(t, u, D):                      # 1913: small teeth that lock into each other, and it held
    label(t, 400, 690, L['y13'], u / 0.8, (255, 214, 60), 130)
    ys = lerp(1500, 900, ease(u / 3))
    zipper(t, 400, 880, 1500, ys)
    th = EVT['held'] - SC[3]
    if u > th: label(t, 400, 830, L['holds'], (u - th) / 0.8, (130, 230, 120), 84)

def sc4(t, u, D):                      # a rubber company puts it on boots: "Zippers", after the sound
    tz = EVT['zip'] - SC[4]
    boot(t, 300, 1450, (50, 60, 70), 1.2)
    zipper(t, 300, 1110, 1380, lerp(1380, 1110, ease((u - tz + 0.4) / 0.5)), w=26, spread=0.25)
    if u > tz:
        label(t, 520, 1080, L['zip'], (u - tz) / 0.5, (255, 255, 255), 90, rot=10)
        label(t, 400, 760, L['name'], (u - tz - 0.5) / 0.8, (255, 214, 60), 110)

def sc5(t, u, D):                      # a machine stamps tiny metal teeth and clamps them on the tape
    label(t, 400, 690, L['s1'], u / 0.8, (255, 214, 60), 90)
    t.rr(100, 1250, 680, 1330, 8, TAPE, 5)
    k = (u * 1.6) % 1; n = int(u * 1.6)
    sh = k * 60 if k > .5 else 0
    for q in range(10):
        x = 400 - (q + 1) * 60 + sh
        if x > 110: t.rr(x - 20, 1230, x + 20, 1270, 5, TOOTH, 3)
    press(t, 400, 980, 1230, k, 120)
    if 0.4 < k < 0.6: burst(t, 400, 1240, (k - .4) / .2, (255, 255, 255), 8, 40, 110)

def sc6(t, u, D):                      # each tooth: a bump on top, a little hole underneath
    t.rr(220, 1000, 580, 1300, 40, TOOTH, 8)
    t.ell(400, 1060, 70, 40, lt(TOOTH, .3), 6)
    t.d.ellipse(sc([330, 1210, 470, 1290]), fill=(90, 95, 110), outline=OUT, width=5 * S)
    label(t, 400, 900, L['bump'], (u - 0.8) / 0.6, (255, 214, 60), 80)
    if u > 2.0:
        arrow(t, 600, 1420, 480, 1280, (255, 214, 60))
        label(t, 400, 1480, L['hole'], (u - 2.0) / 0.6, (120, 220, 255), 80)

def sc7(t, u, D):                      # the Y-shaped slider squeezes the teeth together as it goes up
    label(t, 400, 690, L['s2'], u / 0.8, (120, 220, 255), 96)
    ys = lerp(1500, 920, ease((u - 0.3) / max(1, D - 1)))
    zipper(t, 400, 900, 1500, ys)
    arrow(t, 560, 1300, 560, 1000, (255, 214, 60), 10)

def sc8(t, u, D):                      # move it down: the wedge pries them apart
    ys = lerp(920, 1450, ease(u / max(1, D - 0.3)))
    zipper(t, 400, 900, 1500, ys)
    arrow(t, 560, 1000, 560, 1300, (255, 120, 120), 10)
    label(t, 400, 760, L['open_'], (u - 0.8) / 0.6, (255, 120, 120), 100)

def sc9(t, u, D):                      # stops on both ends; billions a year
    zipper(t, 400, 900, 1450, 880, slider=False)
    for y in (900, 1460):
        k = ease((u - (0.3 if y == 900 else 0.9)) / 0.4)
        if k > 0: t.rr(372, y - 14 * k, 428, y + 14 * k, 4, (230, 170, 60), 4)
    label(t, 400, 1560, L['stops'], (u - 1.2) / 0.6, (230, 170, 60), 60)
    if u > 2.2:
        for q in range(12):
            rnd = random.Random(q); x = 120 + rnd.random() * 540; y = 880 - ((u - 2.2) * 200 + rnd.random() * 600) % 700 + 600
            t.rr(x - 10, y - 30, x + 10, y + 30, 4, (190, 195, 210), 3)
        label(t, 400, 760, L['bill'], (u - 2.2) / 0.8, (255, 214, 60), 74)

def sc10(t, u, D):
    follow_card(t, u, lambda t, u: zipper(t, 400, 1000, 1500, 1000 + 500 * (0.5 + 0.5 * math.sin(u * 2))))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [2, 1, 0, 3, 2, 0, 1, 3, 2, 0, 0]
