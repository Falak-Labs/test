# Build 219: "Why is a candy cane shaped like a hook? #1" (HUB NOTE L question series, Dec 20 2026 midday run).
# Facts: hard candy is boiled to the hard-crack stage (about 150 C, far above boiling water); pulling works air in and
# turns it white; a red strip is twisted on; the rope is cut into sticks; the hooks were bent by hand for decades and many
# broke, until the 1950s Keller Machine (Gregory Keller, a Catholic priest, brother-in-law of Bob McCormack of Bob's
# Candies) bent them automatically; the hook lets you hang it on a Christmas tree. The 1670 choirmaster story is a legend
# (Smithsonian: origins unknown), so it is left out. Sources: en.wikipedia.org/wiki/Keller_Machine,
# en.wikipedia.org/wiki/Candy_cane, smithsonianmag.com (we-dont-know-the-origins-of-the-candy-cane).
# ANCHORS are word indexes: Why / Every / Then / So / A / Then / But / So / In / And / Part.
ANCHORS = {'en': [0, 16, 30, 44, 51, 63, 72, 86, 90, 106, 120],
           'ar': [0, 11, 22, 34, 38, 46, 52, 63, 66, 78, 85]}
EVENTS = {'en': dict(snap='snapped'), 'ar': dict(snap='ينكسر')}
LABELS = {
 'en': dict(part='PART #1', q='WHY THE HOOK?', s1='1  BOIL', hot='150°C', s2='2  PULL', white='WHITE!', red='RED?', s3='3  TWIST',
            s4='4  CUT', hand='BY HAND', snap='SNAP!', who='WHO FIXED IT?', y50='1950s', mach='KELLER MACHINE', tree='FOR THE TREE!',
            next='PART #2 NEXT', follow='FOLLOW'),
 'ar': dict(part='الجزء 1', q='ليش الخطاف؟', s1='1  غلي', hot='150°C', s2='2  سحب', white='أبيض!', red='والأحمر؟', s3='3  برم',
            s4='4  قص', hand='باليد', snap='طق!', who='مين حلها؟', y50='الخمسينات', mach='مكينة كيلر', tree='للشجرة!',
            next='الجزء 2 بعدها', follow='تابعنا'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
RED = (225, 45, 55); CANDY = (252, 250, 246); AMBER = (232, 168, 70)

def sfx(a):
    a.put(0.1, ding(0.1)); a.put(EVT['snap'], thud(0.6)); a.put(EVT['snap'] + 0.02, noise(0.15, 0.3, 30))
    a.put(SC[2] + 0.3, ding(0.06)); a.put(SC[8] + 0.6, thud(0.3)); a.put(SC[9] + 0.3, ding(0.1)); a.put(SC[10], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=560):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def cane_path(L, R, bend=1.0, n=40):
    """Local points from the foot (0, 0) up the shaft and over the hook; bend 0 = straight stick."""
    pts = [(0, -L * q / 12) for q in range(13)]
    a1 = math.pi * bend
    for q in range(1, n + 1):
        a = a1 * q / n
        pts.append((-R + R * math.cos(a), -L - R * math.sin(a)) if bend > 0.01 else (0, -L - R * math.pi * q / n))
    if bend <= 0.01: pts = pts[:13] + [(0, -L - R * math.pi * q / n) for q in range(1, n + 1)]
    return pts

def cane(t, pts, x, y, ang=0.0, w=34, phase=0.0, stripes=True, body=CANDY):
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]
    t.line(P, OUT, w + 10)
    for p in (P[0], P[-1]): t.ell(p[0], p[1], (w + 10) / 2, (w + 10) / 2, OUT, 0, False)
    t.line(P, body, w)
    for p in (P[0], P[-1]): t.ell(p[0], p[1], w / 2, w / 2, body, 0, False)
    if stripes:
        acc = phase
        for i in range(1, len(P)):
            (x0, y0), (x1, y1) = P[i - 1], P[i]
            seg = math.hypot(x1 - x0, y1 - y0); acc += seg
            if int(acc / 26) % 2 == 0: t.line([(x0, y0), (x1, y1)], RED, w * 0.62)
    return P

def hook_tip(L, R): return (-2 * R, -L)

def sc0(t, u, D):                      # hook: a cane already swinging on a pine branch from frame 1
    t.thick([(60, 905), (760, 880)], (40, 120, 70), 30)
    for q in range(9): t.poly([(90 + q * 75, 890), (130 + q * 75, 950), (160 + q * 75, 885)], (50, 150, 80), 4)
    L, R = 380, 62
    pts = cane_path(L, R)
    top = (-R, -L - R)                    # hook top hangs on the branch
    ang = 0.42 * math.sin(u * 2.6 + 0.9) * math.exp(-u * 0.12)
    # rotate around the hook top so the cane swings like a pendulum
    piv = (440, 900)
    ca, sa = math.cos(ang), math.sin(ang)
    rp = [((px - top[0]) * ca - (py - top[1]) * sa + piv[0], (px - top[0]) * sa + (py - top[1]) * ca + piv[1]) for px, py in pts]
    cane(t, [(px - piv[0], py - piv[1]) for px, py in rp], piv[0], piv[1], 0, 40, u * 40)
    lab(t, 250, 690, L_['part'], (u - 0.1) / 0.6, (255, 255, 255), 58, -4)
    lab(t, 440, 800, L_['q'], u / 0.5, (255, 214, 60), 96, 3)
    if u > 2.6:
        for q in range(3): lab(t, 210 + q * 230, 1350, '?', (u - 2.6 - q * .2) / .5, (255, 120, 140), 110, (q - 1) * 14)

def pot(t, cx, by, u, liq):
    t.rr(cx - 210, by - 260, cx + 210, by, 40, (150, 155, 175), 7)
    t.ell(cx, by - 260, 210, 46, dk((150, 155, 175), .6), 6, False)
    t.ell(cx, by - 258, 190, 36, liq, 0, False)
    for q in range(7):
        ph = (u * 1.4 + q / 7) % 1
        t.ell(cx - 160 + q * 52, by - 262 - ph * 14, 14 * (1 - ph) + 4, 10 * (1 - ph) + 3, lt(liq, .4), 3, False)
    t.rr(cx - 280, by - 210, cx - 210, by - 180, 10, (80, 80, 95), 5); t.rr(cx + 210, by - 210, cx + 280, by - 180, 10, (80, 80, 95), 5)
    for q in range(5):                     # flames
        fx = cx - 160 + q * 80; h = 50 + 18 * math.sin(u * 12 + q)
        t.poly([(fx - 26, by + 60), (fx, by + 60 - h), (fx + 26, by + 60)], (255, 140, 40), 3)
        t.poly([(fx - 12, by + 60), (fx, by + 60 - h * .55), (fx + 12, by + 60)], (255, 220, 80), 0)
    t.rr(cx - 250, by + 55, cx + 250, by + 85, 10, (60, 60, 70), 5)

def thermo(t, x, y0, y1, k):
    t.rr(x - 26, y0, x + 26, y1, 26, (250, 250, 245), 6)
    t.ell(x, y1, 42, 42, RED, 6)
    t.rr(x - 11, lerp(y1 - 20, y0 + 26, k), x + 11, y1, 10, RED, 0, False)

def sc1(t, u, D):                      # boiling sugar, hotter than boiling water
    pot(t, 340, 1300, u, AMBER)
    k = ease(min(1, u / max(1, D - 1)))
    thermo(t, 620, 940, 1240, k)
    lab(t, 400, 700, L_['s1'], u / 0.6, (255, 214, 60), 92)
    lab(t, 470, 860, L_['hot'], (u - 1.6) / 0.6, (255, 120, 90), 100, -4)

def sc2(t, u, D):                      # pulled on a hook again and again, it turns white
    t.rr(390, 860, 470, 900, 10, (120, 125, 140), 5)
    t.line([(430, 900), (430, 960), (400, 990), (380, 960)], (120, 125, 140), 14)
    k = ease(min(1, u / max(1, D - 0.8)))
    col = mix(AMBER, CANDY, k)
    pull = 0.5 + 0.5 * math.sin(u * 4)
    hx, hy = lerp(300, 180, pull), lerp(1250, 1330, pull)
    t.thick([(395, 975), (lerp(380, 300, pull), 1100), (hx, hy)], col, lerp(70, 54, pull))
    t.thick([(405, 975), (lerp(450, 420, pull), 1120), (hx + 30, hy + 10)], col, lerp(70, 54, pull))
    t.ell(hx + 10, hy + 20, 38, 38, (236, 180, 140), 5)
    t.thick([(hx + 20, hy + 40), (hx + 120, hy + 160)], (70, 150, 220), 64)
    for q in range(10):
        r = random.Random(q)
        if r.random() < k: t.ell(330 + r.random() * 150, 1000 + r.random() * 230, 7, 7, (255, 255, 255, 220), 2, False)
    lab(t, 400, 700, L_['s2'], u / 0.6, (255, 214, 60), 92)
    if k > 0.85: lab(t, 560, 1380, L_['white'], (k - .85) / .15, (255, 255, 255), 80, 6)

def rope(t, x0, x1, y, w, phase, red_k=1.0):
    t.line([(x0, y), (x1, y)], OUT, w + 10)
    t.line([(x0, y), (x1, y)], CANDY, w)
    if red_k > 0:
        n = int((x1 - x0) / 56) + 2
        for q in range(n):
            x = x0 + ((q * 56 + phase) % (x1 - x0 + 56)) - 28
            if x0 + 6 < x < x1 - 30: t.line([(x, y + w * .42), (x + 26, y - w * .42)], RED + (int(255 * red_k),), w * .34)

def sc3(t, u, D):                      # so where does the red come from?
    rope(t, 110, 680, 1180 + 14 * math.sin(u * 3), 70, 0, 0)
    lab(t, 420, 760, L_['red'], u / 0.5, (255, 90, 100), 120, -3)
    sx = lerp(820, 400, ease(u / 1.2))
    t.rr(sx - 150, 1290, sx + 150, 1340, 10, RED, 5)

def sc4(t, u, D):                      # a thin red strip is twisted on
    lab(t, 400, 700, L_['s3'], u / 0.6, (255, 214, 60), 92)
    k = ease(min(1, u / 1.4))
    rope(t, 110, 680, 1150, 84, u * 120, k)
    for side in (100, 690):               # turning handles
        a = u * 6
        t.ell(side, 1150, 46, 46, (150, 155, 175), 5)
        t.line([(side, 1150), (side + math.cos(a) * 40, 1150 + math.sin(a) * 40)], OUT, 8)
    arrow(t, 300, 1300, 480, 1300, (255, 255, 255), 10)

def sc5(t, u, D):                      # the long rope is cut into straight sticks
    lab(t, 400, 700, L_['s4'], u / 0.6, (255, 214, 60), 92)
    belt(t, 90, 660, 1210, u, 140)
    rope(t, 90, 380, 1180, 46, u * 140, 1)
    period = 0.75; k = (u % period) / period
    blade(t, 400, 1000, 1170, k * 1.6)
    n = min(5, int(u / period))
    for q in range(n):
        x = 430 + ((u - q * period) * 140) % 240
        rope(t, x, x + 110, 1180, 46, 0, 1)
    for q in range(n): cane(t, [(0, 0), (0, -150)], 160 + q * 26, 1500, 1.35, 26, q * 10)

def sc6(t, u, D):                      # bent by hand for decades, lots of them snapped
    ts = EVT['snap'] - SC[6]
    lab(t, 400, 700, L_['hand'], u / 0.6, (255, 214, 60), 96)
    bend = min(1.0, ease(u / max(0.5, ts - 0.2)))
    L, R = 300, 60
    if u < ts:
        cane(t, cane_path(L, R, bend), 380, 1420, 0, 40, 0)
        tip = cane_path(L, R, bend)[-1]
        t.ell(380 + tip[0], 1420 + tip[1], 46, 46, (236, 180, 140), 5)
        t.ell(410, 1300, 50, 50, (236, 180, 140), 5)
    else:
        k = u - ts
        cane(t, [(0, 0), (0, -L * .85)], 380, 1420, 0, 40, 0)
        P = cane_path(L * .3, R, 0.9)
        cane(t, P, 380 + 260 * k, 1420 - L * .7 - 300 * k + 500 * k * k, k * 6, 40, 0)
        burst(t, 380, 1420 - L * .85, min(1, k / .5), (255, 230, 80))
        stamp(t, 470, 1060, L_['snap'], k / 1.0, (230, 60, 60), -8)
    for q in range(3):                    # pile of broken ones
        cane(t, [(0, 0), (0, -110)], 150 + q * 40, 1500, 1.4 + q * .2, 26, q * 13)

def sc7(t, u, D):                      # so who fixed it?
    for q in range(6):
        r = random.Random(q)
        cane(t, [(0, 0), (0, -120 - r.random() * 60)], 160 + q * 85, 1420 - r.random() * 40, 1.2 + r.random() * .8, 28, q * 9)
    lab(t, 420, 780, L_['who'], u / 0.5, (255, 214, 60), 92, -3)
    lightbulb(t, 420, 1100, (u - 0.4) / 0.6)

def sc8(t, u, D):                      # 1950s: the Keller machine bends them without breaking
    lab(t, 260, 690, L_['y50'], u / 0.6, (255, 255, 255), 80, -5)
    lab(t, 420, 820, L_['mach'], (u - 0.8) / 0.6, (255, 214, 60), 84)
    machine(t, 250, 930, 560, 1260, (90, 170, 220), u)
    gear(t, 340, 1150, 60, u * 2); gear(t, 450, 1160, 46, -u * 2.6, (230, 180, 80))
    belt(t, 90, 660, 1330, u, 110)
    for q in range(6):
        x = 90 + ((q * 120 + u * 110) % 600)
        bend = 0 if x < 300 else min(1, (x - 300) / 160)
        if 90 < x < 650: cane(t, cane_path(70, 22, bend, 14), x, 1325, 0, 18, q * 7)

def tree(t, cx, by, u):
    t.rr(cx - 30, by - 60, cx + 30, by, 8, (130, 90, 60), 5)
    for q, (w, y) in enumerate([(280, by - 60), (230, by - 220), (170, by - 370)]):
        t.poly([(cx - w, y), (cx, y - 250), (cx + w, y)], (50, 150, 80), 6)
    sparkle(t, cx, by - 640, u, (255, 220, 60), 1.6)

def sc9(t, u, D):                      # the hook is for hanging it on a Christmas tree
    tree(t, 400, 1450, u)
    spots = [(300, 1340), (500, 1320), (360, 1160), (470, 1010), (330, 1010), (420, 870)]
    for q, (x, y) in enumerate(spots):
        k = ease((u - 0.3 - q * 0.25) / 0.4)
        if k <= 0: continue
        sw = 0.18 * math.sin(u * 3 + q)
        P = cane_path(80, 20, 1, 12)
        cane(t, P, x + 40 * math.sin(sw), y - 60 * (1 - k) + 110, sw, 18, q * 8)
    lab(t, 420, 700, L_['tree'], (u - 0.2) / 0.6, (255, 214, 60), 92, 3)

def soda(t, cx, by, h=230, w=130, col=(220, 60, 60)):
    t.rr(cx - w / 2, by - h, cx + w / 2, by, 18, col, 6)
    t.rr(cx - w / 2 + 10, by - h - 16, cx + w / 2 - 10, by - h + 8, 8, (200, 205, 215), 5)
    t.d.arc(sc([cx - w / 2 + 10, by - 26, cx + w / 2 - 10, by + 26]), 180, 360, fill=OUT, width=5 * S)

def sc10(t, u, D):                     # next part + follow
    lab(t, 440, 680, L_['next'], u / 0.5, (255, 255, 255), 74)
    soda(t, 440, 1030, 190, 110)
    lab(t, 440, 930, '?', (u - 0.3) / 0.5, (255, 214, 60), 110)
    lab(t, 440, 1210, L_['follow'], (u - 0.6) / 0.5, (255, 214, 60), 120)
    lab(t, 440, 1330, HANDLE, (u - 0.9) / 0.5, (255, 255, 255), 54)

L_ = LABELS[LANG]
SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [3, 0, 1, 2, 3, 0, 1, 2, 0, 3, 1]
