# Build 221: "Why are these chips shaped like a saddle? #3" (HUB NOTE L question series, Dec 20 2026 midday run).
# Facts: stacked tube chips are made from a dough of dried potato flakes, rolled into a sheet and cut into ovals, then
# fried inside curved moulds so each one comes out as a saddle, a hyperbolic paraboloid; the shape nests, so the chips
# stack in a tube instead of a bag full of air. Fredric Baur designed the tube (patent filed 1966) and part of his ashes
# were buried in one in 2008 (EN only). AR twist instead: the same saddle shape is used for some stadium roofs (strong and
# light, e.g. Calgary's Saddledome). No brand is drawn or named. Sources: en.wikipedia.org/wiki/Fred_Baur,
# interestingengineering.com (geometry of pringles, hyperbolic paraboloid), en.wikipedia.org/wiki/Scotiabank_Saddledome.
# ANCHORS (word indexes): Why / Not / They / The / But / Each / Mathematicians / Now / And / Part.
ANCHORS = {'en': [0, 11, 20, 30, 43, 56, 70, 76, 98, 121],
           'ar': [0, 9, 15, 22, 30, 39, 49, 55, 70, 81]}
LABELS = {
 'en': dict(part='PART #3', q='WHY A SADDLE?', no='NOT SLICES!', s1='1  FLAKES', dough='DOUGH', s2='2  ROLL + CUT', how='HOW TO CURVE?',
            s3='3  FRY IN A MOULD', h1='HYPERBOLIC', h2='PARABOLOID', stack='THEY STACK!', air='AIR', baur='FREDRIC BAUR',
            buried='BURIED IN ONE', next='PART #4 NEXT', follow='FOLLOW'),
 'ar': dict(part='الجزء 3', q='ليش شكل سرج؟', no='مو شرايح!', s1='1  رقايق', dough='عجينة', s2='2  فرد وقص', how='كيف ينحني؟',
            s3='3  قلي في قالب', h1='اسم صعب!', h2='', stack='تنرص!', air='هوا', baur='سقف ملعب',
            buried='قوي وخفيف', next='الجزء 4 بعدها', follow='تابعنا'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
L_ = LABELS[LANG]
CHIP = (250, 200, 90); DOUGHC = (245, 225, 170); POT = (200, 150, 80)

def sfx(a):
    a.put(0.1, whoosh(0.5, 0.12)); a.put(SC[1] + 0.5, thud(0.5)); a.put(SC[4] + 1.2, noise(0.3, 0.25, 20)); a.put(SC[5] + 0.3, noise(2.5, 0.05, 2, 2))
    a.put(SC[6] + 0.2, ding(0.1)); a.put(SC[7] + 0.5, ding(0.06)); a.put(SC[7] + 1.1, ding(0.06)); a.put(SC[9], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=560):
    if not txt: return
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def saddle(t, cx, cy, s=1.0, phi=0.0, curve=1.0, col=CHIP, tilt=0.0):
    pts = []
    for q in range(48):
        a = q / 48 * 2 * math.pi
        x = math.cos(a) * 120 * s; y = math.sin(a) * 52 * s - math.cos(2 * (a - phi)) * 34 * s * curve
        pts.append((cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt)))
    t.poly(pts, col, 6)
    if curve > 0.2:
        t.d.arc(sc([cx - 85 * s, cy - 30 * s, cx + 85 * s, cy + 40 * s]), 200, 340, fill=dk(col, .8), width=int(5 * S))
    for q in range(5):
        r = random.Random(q); t.ell(cx - 70 * s + r.random() * 140 * s, cy - 15 * s + r.random() * 30 * s, 4 * s, 3 * s, dk(col, .75), 0, False)

def sc0(t, u, D):                      # hook: a saddle chip spinning in the air from frame 1
    saddle(t, 400, 1130 + 30 * math.sin(u * 2.2), 1.6, u * 1.8, 1, CHIP, 0.15 * math.sin(u * 1.3))
    lab(t, 250, 690, L_['part'], (u - 0.1) / 0.6, (255, 255, 255), 58, -4)
    lab(t, 440, 800, L_['q'], u / 0.5, (255, 214, 60), 94, 3)
    if u > 2.4:
        for q in range(3): lab(t, 210 + q * 230, 1380, '?', (u - 2.4 - q * .2) / .5, (255, 160, 200), 100, (q - 1) * 14)

def potato(t, cx, cy, s=1.0):
    t.ell(cx, cy, 120 * s, 80 * s, (200, 150, 90), 6)
    for q in range(4):
        r = random.Random(q + 3); t.ell(cx - 70 * s + r.random() * 140 * s, cy - 40 * s + r.random() * 70 * s, 6 * s, 4 * s, (140, 100, 60), 0, False)

def sc1(t, u, D):                      # they don't start as potato slices
    potato(t, 300, 1160, 1.1)
    for q in range(4):
        x = 480 + q * 40; y = 1060 + q * 70 + 20 * math.sin(u * 4 + q)
        t.ell(x, y, 70, 46, (245, 220, 150), 5)
    stamp(t, 400, 1140, 'X', (u - 0.5) / 1.0, (230, 50, 60), 0)
    lab(t, 420, 770, L_['no'], (u - 0.4) / 0.5, (255, 90, 100), 100, -4)

def bowl(t, cx, by, w=420, h=200, col=(90, 170, 220)):
    t.d.chord(sc([cx - w / 2, by - 2 * h, cx + w / 2, by]), 0, 180, fill=col, outline=OUT, width=6 * S)
    t.ell(cx, by - h, w / 2, 30, dk(col, .75), 6, False)

def sc2(t, u, D):                      # dried potato flakes mixed into a dough
    lab(t, 400, 700, L_['s1'], u / 0.6, (255, 214, 60), 92)
    bowl(t, 400, 1380)
    k = ease(min(1, u / max(1.0, D - 1.0)))
    t.ell(400, 1180, 190 * (0.4 + 0.6 * k), 26 * (0.4 + 0.6 * k), DOUGHC, 4, False)
    for q in range(14):
        r = random.Random(q); ph = (u * 0.9 + r.random()) % 1
        if ph < 1 - k * 0.6:
            x = 260 + r.random() * 280; y = lerp(880, 1170, ph)
            t.poly([(x - 10, y), (x, y - 8), (x + 12, y + 2), (x, y + 9)], (245, 230, 180), 3)
    a = u * 5
    t.thick([(400 + math.cos(a) * 80, 1170 + math.sin(a) * 14), (520 + math.cos(a) * 40, 960)], (200, 160, 110), 16)
    if k > 0.6: lab(t, 600, 1340, L_['dough'], (k - .6) / .3, (255, 255, 255), 64, 6)

def sc3(t, u, D):                      # rolled into one thin sheet, ovals cut out
    lab(t, 400, 700, L_['s2'], u / 0.6, (255, 214, 60), 88)
    belt(t, 90, 660, 1280, u, 100)
    t.rr(90, 1240, 660, 1270, 8, DOUGHC, 4)
    rx = 250
    t.ell(rx, 1170, 60, 60, (210, 170, 120), 6); t.rr(rx - 8, 1160, rx + 8, 1180, 4, (150, 110, 70), 0, False)
    t.line([(rx, 1170), (rx + 0.01, 1170 - 60 * math.cos(u * 6))], (150, 110, 70), 6)
    k = (u % 0.9) / 0.9
    y = press(t, 500, 1060, 1230, k, 140)
    t.d.ellipse(sc([440, y - 12, 560, y + 12]), outline=OUT, width=5 * S)
    n = int(u / 0.9)
    for q in range(min(n, 3)):
        x = 520 + ((u - q * 0.9) * 100) % 150
        if x < 660: t.ell(x, 1254, 42, 12, CHIP, 4, False)

def sc4(t, u, D):                      # flat ovals would break in a stack: how do they curve?
    crack = u > 1.0
    for q in range(6):
        y = 1360 - q * 34; sh = (math.sin(u * 8 + q) * 6) if crack else 0
        t.ell(400 + sh, y, 130, 24, CHIP, 5, False)
        if crack and q % 2 == 0: t.line([(360 + sh, y - 10), (380 + sh, y + 4), (400 + sh, y - 6), (420 + sh, y + 8)], OUT, 4)
    if crack: burst(t, 400, 1250, min(1, (u - 1.0) / 0.5), (255, 230, 80))
    lab(t, 420, 770, L_['how'], (u - 0.2) / 0.5, (255, 214, 60), 92, -3)

def sc5(t, u, D):                      # fried inside a curved mould, comes out as a saddle
    lab(t, 400, 700, L_['s3'], u / 0.6, (255, 214, 60), 82)
    t.rr(120, 1160, 680, 1360, 24, (240, 160, 50), 6)
    for q in range(10):
        r = random.Random(q); ph = (u * 1.5 + r.random()) % 1
        t.ell(150 + r.random() * 500, 1350 - ph * 180, 8, 8, (255, 220, 120, 220), 2, False)
    for q in range(4):
        x = 90 + ((q * 170 + u * 90) % 680)
        y = 1200 if 160 < x < 640 else 1110
        cur = min(1, max(0, (x - 160) / 300))
        t.rr(x - 90, y - 10, x + 90, y + 30, 14, (150, 155, 175), 5)
        saddle(t, x, y - 20, 0.7, 0.5, cur, mix(DOUGHC, CHIP, cur))

def sc6(t, u, D):                      # mathematicians call it a hyperbolic paraboloid
    k = ease(min(1, u / 1.0)); phi = u * 0.8
    for q in range(-4, 5):                # wireframe saddle grid
        a = []; b = []
        for p in range(-4, 5):
            for (x, y, lst) in ((q, p, a), (p, q, b)):
                X = (x - y) * 38; Y = (x + y) * 18
                Z = (x * x - y * y) * 6 * k * math.cos(phi * 0.3)
                lst.append((400 + X, 1150 + Y - Z))
        t.line(a, (120, 220, 255), 5); t.line(b, (255, 214, 60), 5)
    lab(t, 420, 730, L_['h1'], u / 0.5, (255, 214, 60), 88)
    lab(t, 420, 850, L_['h2'], (u - 0.5) / 0.5, (255, 255, 255), 80)

def tube(t, cx, by, h, w=150, col=(220, 60, 60)):
    t.rr(cx - w / 2, by - h, cx + w / 2, by, 20, col, 6)
    t.ell(cx, by - h, w / 2, 20, (200, 205, 215), 5, False)

def sc7(t, u, D):                      # they nest, so they stack in a tube instead of a bag of air
    n = int(min(8, u * 3))
    for q in range(n): saddle(t, 270, 1370 - q * 28, 0.75, 0.0, 1)
    if u * 3 < 8:
        y = lerp(950, 1370 - n * 28, (u * 3) % 1); saddle(t, 270, y, 0.75, 0.0, 1)
    t.d.rounded_rectangle(sc([175, 1110, 365, 1410]), 20 * S, outline=OUT, width=7 * S)
    t.d.rounded_rectangle(sc([179, 1114, 361, 1406]), 18 * S, outline=(220, 60, 60), width=4 * S)
    bx = 560
    t.poly([(bx - 90, 1400), (bx - 110, 1120), (bx - 70, 1090), (bx + 70, 1090), (bx + 110, 1120), (bx + 90, 1400)], (90, 170, 220), 6)
    lab(t, bx, 1250, L_['air'], (u - 1.5) / 0.5, (255, 255, 255), 58)
    lab(t, 420, 760, L_['stack'], (u - 0.3) / 0.5, (255, 214, 60), 96, 3)

def sc8(t, u, D):                      # EN: the tube's designer, buried in one; AR: saddle-roof stadium
    if LANG == 'en':
        tube(t, 400, 1380, 380, 200)
        for q in range(3): saddle(t, 400, 1050 - q * 30, 0.8, 0.0, 1)
        lab(t, 420, 740, L_['baur'], u / 0.5, (255, 255, 255), 84)
        if u > 2.0: lab(t, 420, 860, L_['buried'], (u - 2.0) / 0.6, (255, 214, 60), 70, -3)
    else:
        t.rr(130, 1250, 670, 1380, 12, (190, 195, 210), 6)
        for q in range(6): t.rr(150 + q * 90, 1270, 200 + q * 90, 1360, 6, (120, 160, 220), 3, False)
        k = ease(min(1, u / 1.2))
        pts_t = [(130 + 540 * q / 20, 1150 - 70 * k * math.sin(math.pi * q / 20) + 0) for q in range(21)]
        pts_b = [(670 - 540 * q / 20, 1250 - 40 * k * math.sin(math.pi * q / 20)) for q in range(21)]
        t.poly(pts_t + pts_b, (240, 240, 245), 6)
        lab(t, 420, 740, L_['baur'], u / 0.5, (255, 214, 60), 92)
        if u > 2.2: lab(t, 420, 860, L_['buried'], (u - 2.2) / 0.6, (255, 255, 255), 74, 3)

def paste(t, cx, cy, u):
    t.poly([(cx - 200, cy - 60), (cx + 120, cy - 70), (cx + 120, cy + 70), (cx - 200, cy + 60)], (240, 240, 245), 6)
    t.rr(cx + 120, cy - 34, cx + 190, cy + 34, 8, (90, 170, 220), 5)
    for q, c in enumerate([(230, 60, 60), (255, 255, 255), (60, 150, 230)]):
        y = cy - 20 + q * 20
        t.line([(cx + 190, y), (cx + 260 + 10 * math.sin(u * 3 + q), y)], c, 14)

def sc9(t, u, D):                      # next part + follow
    lab(t, 440, 680, L_['next'], u / 0.5, (255, 255, 255), 74)
    paste(t, 380, 960, u)
    lab(t, 440, 1180, L_['follow'], (u - 0.6) / 0.5, (255, 214, 60), 120)
    lab(t, 440, 1300, HANDLE, (u - 0.9) / 0.5, (255, 255, 255), 54)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9]
MATI = [1, 3, 0, 2, 1, 3, 2, 0, 1, 3]
