# Build 220: "Why is the bottom of a soda can curved in? #2" (HUB NOTE L question series, Dec 20 2026 midday run).
# Facts: a two-piece can starts as a flat aluminium disc (blank), is pressed into a shallow cup, then drawn and ironed
# through rings that thin and stretch the wall to about 0.1 mm (about a sheet of paper); a sealed soda can holds up to
# about 90 psi on a warm day, roughly three times a car tire (30-35 psi); the domed bottom works like an arch, resists the
# pressure without bulging, so the can stands flat and needs less metal. Sources: csmonitor.com "The surprising science
# behind the aluminum soda can" (2015), hackaday.com "You betta recognize the aluminum beverage can" (2015).
# ANCHORS (word indexes): Why / So / Every / A / Then / But / Inside / A / So / An / Part.
ANCHORS = {'en': [0, 17, 21, 30, 38, 57, 67, 87, 98, 108, 122],
           'ar': [0, 11, 14, 20, 25, 36, 42, 54, 62, 70, 79]}
LABELS = {
 'en': dict(part='PART #2', q='WHY CURVED IN?', dome='WHY A DOME?', s1='1  DISC', s2='2  CUP', s3='3  STRETCH', paper='THIN AS PAPER',
            fizz='HOLD THE FIZZ?', x3='3x A CAR TIRE', wob='WOBBLE!', arch='ARCH!', bridge='LIKE A BRIDGE', metal='LESS METAL',
            next='PART #3 NEXT', follow='FOLLOW'),
 'ar': dict(part='الجزء 2', q='ليش داخل لجوا؟', dome='ليش القبة؟', s1='1  قرص', s2='2  كوب', s3='3  مط', paper='رقيقة مثل الورقة',
            fizz='كيف تتحمل الغاز؟', x3='3 أضعاف الكفر', wob='تتمايل!', arch='قوس!', bridge='مثل الجسر', metal='معدن أقل',
            next='الجزء 3 بعدها', follow='تابعنا'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
L_ = LABELS[LANG]
ALU = (200, 206, 218); CANC = (220, 60, 60); SODA = (150, 70, 40)

def sfx(a):
    a.put(0.1, whoosh(0.5, 0.12)); a.put(SC[3] + 0.5, thud(0.5)); a.put(SC[6] + 0.3, noise(0.8, 0.12, 4, 2))
    a.put(SC[8] + 0.9, thud(0.6)); a.put(SC[8] + 1.0, ding(0.1)); a.put(SC[9] + 0.3, ding(0.08)); a.put(SC[10], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=560):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def can_cut(t, cx, cy, h, w, dome, ang=0.0, liquid=True, u=0.0, wall=12, col=CANC):
    """Cut-away can centred at (cx, cy): two walls, a top, and a bottom that arches in (dome > 0) or bulges out (< 0)."""
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda x, y: (cx + x * ca - y * sa, cy + x * sa + y * ca)
    by = h / 2; D = 46 * dome
    bot = [(-w / 2 + w * q / 20, by - D * (1 - (2 * (-w / 2 + w * q / 20) / w) ** 2)) for q in range(21)]
    if liquid:
        poly = [(-w / 2, -h / 2 + 40)] + [(w / 2, -h / 2 + 40)] + bot[::-1]
        t.poly([R(*p) for p in poly], SODA + (235,), 0)
        for q in range(8):
            r = random.Random(q); ph = (u * 0.6 + r.random()) % 1
            x = -w / 2 + 20 + r.random() * (w - 40); y = lerp(by - 30, -h / 2 + 50, ph)
            p = R(x, y); t.ell(p[0], p[1], 7, 7, (255, 230, 200, 200), 2, False)
    t.line([R(-w / 2, -h / 2 + 10), R(-w / 2, by)], OUT, wall + 8); t.line([R(w / 2, -h / 2 + 10), R(w / 2, by)], OUT, wall + 8)
    t.line([R(-w / 2, -h / 2 + 10), R(-w / 2, by)], col, wall); t.line([R(w / 2, -h / 2 + 10), R(w / 2, by)], col, wall)
    t.line([R(*p) for p in bot], OUT, wall + 8); t.line([R(*p) for p in bot], ALU, wall)
    t.line([R(-w / 2 - 6, -h / 2), R(w / 2 + 6, -h / 2)], OUT, wall + 10); t.line([R(-w / 2 - 6, -h / 2), R(w / 2 + 6, -h / 2)], ALU, wall + 2)

def sc0(t, u, D):                      # hook: a can drops in from frame 1, lands and rocks on its arched bottom
    k = min(1, u / 0.7)
    y = lerp(700, 1130, k * k)
    if u > 0.7: y = 1130 - 60 * abs(math.sin((u - 0.7) * 6)) * math.exp(-(u - 0.7) * 3)
    rock = 0.12 * math.sin(u * 5) * math.exp(-u * 0.5)
    t.rr(120, 1340, 680, 1360, 6, (232, 178, 112), 5)
    can_cut(t, 400, y, 380, 230, 1, rock, True, u)
    lab(t, 250, 690, L_['part'], (u - 0.1) / 0.6, (255, 255, 255), 58, -4)
    lab(t, 440, 800, L_['q'], u / 0.5, (255, 214, 60), 92, 3)
    if u > 2.6:                         # "a flat bottom would be easier"
        kk = ease((u - 2.6) / 0.6)
        t.line([(285, 1320), (515, 1320)], (255, 255, 255, int(230 * kk)), 10)
        lab(t, 620, 1250, '?', (u - 2.8) / 0.5, (255, 255, 255), 100, 10)

def sc1(t, u, D):                      # so why the dome?
    can_cut(t, 400, 1120, 420, 260, 1 + 0.15 * math.sin(u * 5), 0, True, u)
    for q in range(3): sparkle(t, 300 + q * 100, 1300 - 40 * (q % 2), u + q, (255, 240, 120), 0.8)
    lab(t, 420, 760, L_['dome'], u / 0.5, (255, 214, 60), 96, -3)

def disc(t, cx, cy, r, squash=0.35, col=ALU):
    t.ell(cx, cy + 10, r, r * squash, dk(col, .7), 5, False); t.ell(cx, cy, r, r * squash, col, 5)

def sc2(t, u, D):                      # a flat disc of aluminium
    lab(t, 400, 700, L_['s1'], u / 0.6, (255, 214, 60), 92)
    belt(t, 90, 660, 1260, u, 120)
    x = lerp(120, 400, ease(min(1, u / 1.4)))
    disc(t, x, 1230, 130, 0.3)
    for q in range(3): sparkle(t, x - 60 + q * 60, 1180, u + q, (255, 255, 255), 0.6)

def cup(t, cx, by, h, w=230, col=ALU):
    t.rr(cx - w / 2, by - h, cx + w / 2, by, 16, col, 6)
    t.ell(cx, by - h, w / 2, 26, dk(col, .75), 5, False)

def sc3(t, u, D):                      # a press punches it into a short cup
    lab(t, 400, 700, L_['s2'], u / 0.6, (255, 214, 60), 92)
    t.rr(220, 1260, 580, 1300, 8, (110, 115, 130), 5)
    k = min(1, u / 1.0)
    y = press(t, 400, 1000, 1180, k, 200)
    if u < 0.5: disc(t, 400, 1240, 150, 0.28)
    else: cup(t, 400, 1260, 90)
    if 0.45 < u < 1.1: burst(t, 400, 1230, (u - 0.45) / 0.6)

def sc4(t, u, D):                      # rings stretch the walls up, thin as paper
    lab(t, 400, 690, L_['s3'], u / 0.6, (255, 214, 60), 92)
    k = ease(min(1, u / 2.4))
    h = lerp(90, 380, k); w = lerp(230, 190, k)
    cup(t, 400, 1360, h, w)
    for q in range(3):                  # ironing rings the cup is pushed through
        yy = 1360 - 60 - q * 110
        t.ell(400, yy, w / 2 + 30, 22, (0, 0, 0, 0), 0, False)
        t.d.ellipse(sc([400 - w / 2 - 34, yy - 24, 400 + w / 2 + 34, yy + 24]), outline=OUT, width=12 * S)
        t.d.ellipse(sc([400 - w / 2 - 30, yy - 20, 400 + w / 2 + 30, yy + 20]), outline=(230, 140, 60), width=7 * S)
    arrow(t, 600, 1300, 600, 1060, (255, 255, 255), 10)
    if u > 2.6: lab(t, 420, 830, L_['paper'], (u - 2.6) / 0.6, (255, 255, 255), 70, 3)

def sc5(t, u, D):                      # walls that thin: how do they hold the fizz?
    can_cut(t, 400, 1140, 420, 240, 0.0, 0.03 * math.sin(u * 9), True, u * 3, 6)
    lab(t, 420, 760, L_['fizz'], u / 0.5, (255, 214, 60), 88, -3)

def tire(t, cx, cy, r):
    t.ell(cx, cy, r, r, (60, 60, 70), 6); t.ell(cx, cy, r * .55, r * .55, (190, 195, 205), 5)
    for q in range(6):
        a = q * math.pi / 3
        t.line([(cx + math.cos(a) * r * .2, cy + math.sin(a) * r * .2), (cx + math.cos(a) * r * .5, cy + math.sin(a) * r * .5)], (120, 125, 140), 6)

def sc6(t, u, D):                      # the gas pushes up to three times a car tire
    can_cut(t, 300, 1130, 380, 220, 1, 0, True, u * 2)
    for q, a in enumerate([0, math.pi / 2, math.pi, -math.pi / 2, math.pi / 4, 3 * math.pi / 4]):
        L = 70 + 20 * math.sin(u * 6 + q)
        arrow(t, 300 + math.cos(a) * 50, 1130 + math.sin(a) * 80, 300 + math.cos(a) * (50 + L), 1130 + math.sin(a) * (80 + L), (255, 230, 80), 9)
    tire(t, 560, 1250, 95)
    lab(t, 420, 760, L_['x3'], (u - 0.8) / 0.6, (255, 120, 90), 90)

def sc7(t, u, D):                      # a flat bottom would bulge out and the can would wobble
    k = ease(min(1, u / 1.2))
    rock = 0.16 * math.sin(u * 7) * k
    t.rr(120, 1380, 680, 1400, 6, (232, 178, 112), 5)
    can_cut(t, 400 + 100 * rock, 1160, 400, 240, -1.1 * k, rock, True, u * 2)
    if u > 1.2: lab(t, 420, 770, L_['wob'], (u - 1.2) / 0.5, (255, 90, 100), 110, 6 * math.sin(u * 7))

def sc8(t, u, D):                      # the press pushes the bottom inward into an arch
    k = ease(min(1, max(0, (u - 0.6) / 0.5)))
    can_cut(t, 400, 1080, 400, 240, lerp(-0.4, 1.2, k), 0, False, u)
    yy = lerp(1400, 1250 - 46 * 1.2, k)
    t.rr(340, yy, 460, yy + 160, 30, (150, 155, 175), 6)
    t.rr(385, yy + 150, 415, yy + 260, 6, (110, 115, 130), 4, False)
    if u > 1.0: lab(t, 420, 770, L_['arch'], (u - 1.0) / 0.5, (255, 214, 60), 120, -4)

def sc9(t, u, D):                      # an arch spreads the push like a bridge, and saves metal
    pts = [(120 + 560 * q / 30, 1250 - 230 * math.sin(math.pi * q / 30)) for q in range(31)]
    t.d.rectangle(sc([90, 1300, 710, 1400]), fill=(90, 160, 220))
    t.line(pts, OUT, 70); t.line(pts, (220, 190, 150), 60)
    t.rr(90, 990, 710, 1030, 6, (200, 170, 130), 5)
    for q in range(5):
        x = 180 + q * 110
        y0 = 1030; y1 = 1250 - 230 * math.sin(math.pi * (x - 120) / 560)
        if y1 > y0 + 20: t.line([(x, y0), (x, y1)], (200, 170, 130), 12)
    car = lerp(60, 560, (u * 0.25) % 1)
    t.rr(car, 940, car + 140, 992, 14, (230, 80, 70), 5); t.ell(car + 30, 994, 16, 16, OUT, 0, False); t.ell(car + 110, 994, 16, 16, OUT, 0, False)
    k = ease(min(1, u / 1.0))
    for q in (6, 12, 18, 24):
        x, y = pts[q]; nx = x - 400; arrow(t, x, y, x + 0.25 * nx * k, y + 70 * k, (255, 230, 80), 8)
    lab(t, 420, 740, L_['bridge'], u / 0.5, (255, 214, 60), 90)
    if EVT_m and u > EVT_m - SC[9]: lab(t, 420, 860, L_['metal'], (u - (EVT_m - SC[9])) / 0.5, (130, 230, 120), 80, 3)

def chip(t, cx, cy, s=1.0, ang=0.0, col=(250, 200, 90)):
    pts = []
    for q in range(40):
        a = q / 40 * 2 * math.pi
        x = math.cos(a) * 110 * s; y = math.sin(a) * 60 * s + math.cos(2 * a) * 22 * s
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
    t.poly(pts, col, 6)
    t.d.arc(sc([cx - 80 * s, cy - 40 * s, cx + 80 * s, cy + 50 * s]), 200, 340, fill=dk(col, .8), width=int(5 * S))

def sc10(t, u, D):                     # next part + follow
    lab(t, 440, 680, L_['next'], u / 0.5, (255, 255, 255), 74)
    chip(t, 440, 960, 0.9, 0.1 * math.sin(u * 3))
    lab(t, 440, 950, '?', (u - 0.3) / 0.5, (255, 255, 255), 100)
    lab(t, 440, 1180, L_['follow'], (u - 0.6) / 0.5, (255, 214, 60), 120)
    lab(t, 440, 1300, HANDLE, (u - 0.9) / 0.5, (255, 255, 255), 54)

EVT_m = None
_mw = {'en': 'saves', 'ar': 'يوفر'}[LANG]
for _i, _w in enumerate(WORDS):
    if _w.replace('ّ', '').startswith(_mw): EVT_m = ST[_i]
SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [2, 0, 1, 3, 0, 2, 1, 3, 0, 2, 1]
