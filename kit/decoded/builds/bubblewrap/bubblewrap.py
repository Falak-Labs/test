# Build: "Bubble wrap was supposed to be wallpaper" (the Dec 19 2026 pilot Ahmad approved). Run with ../../decoded.py.
ANCHORS = {'en': ['Bubble', 'In', 'They', 'So', "Here's", 'The', 'Then', "It's", 'Its', 'And', 'Follow'],
           'ar': ['تدري', 'في', 'حسبوا', 'جربوه', 'طيب', 'الطبقة', 'بعدين', 'تبرد', 'وفرصته', 'والفقع', 'تابعنا']}
EVENTS = {'en': dict(wall='wallpaper.', nobody='Nobody', flop='flopped', vac='vacuum', press='pressed', comp='computer', pop='popping?'),
          'ar': dict(wall='جدران.', nobody='محد', flop='فشل', vac='وشفاط', press='تنضغط', comp='كمبيوتر', pop='والفقع')}
MERGE = {'ar': [('ألف', 4, '1957،'), ('ألف', 3, '1960،'), ('آي', 3, 'IBM')]}  # in spoken order
LABELS = {
 'en': dict(pop='POP!', wall='WALLPAPER?!', y57='1957', flop='FLOP!', flop2='FLOP #2', s1='1  MELT', s2='2  SUCK', s3='3  SEAL', s4='4  ROLL',
            y60='1960', safe='SHIPPED SAFE', never='NOT THE PLAN', beads='BEADS', green='GREENHOUSE', sale='FOR SALE', hook='WALLPAPER?!'),
 'ar': dict(pop='بووب!', wall='ورق جدران؟!', y57='1957', flop='فشل!', flop2='فشل مرة ثانية', s1='1  ذوبان', s2='2  شفط', s3='3  إغلاق', s4='4  لف',
            y60='1960', safe='وصل سليم', never='مو من الخطة', beads='حبيبات', green='بيت زراعي', sale='للبيع', hook='ورق جدران؟!'),
}

def sfx(a):
    for tp in (0.6, 1.5, 2.3, 3.0): a.put(tp, popsnd(0.35))
    for k in range(14): a.put(SC[9] + 0.3 + k * 0.28, popsnd(0.3))
    for key in ('nobody', 'flop'): a.put(EVT[key], thud(0.6))
    a.put(SC[8] + 2.4 + 0.45, thud(0.5)); a.put(SC[8] + 3.1, ding(0.1))
    a.put(EVT['wall'], ding(0.12)); a.put(SC[1], ding(0.08)); a.put(SC[8], ding(0.1))
    a.put(SC[4], hum(SC[8] - SC[4]))

def bubble(t: T, cx, cy, r, popped=0.0, alpha=150):
    if popped >= 1:
        t.d.ellipse(sc([cx - r, cy - r * .35, cx + r, cy + r * .35]), fill=(170, 215, 240, 120), outline=(90, 140, 180, 200), width=2 * S)
        return
    rr = r * (1 - 0.5 * popped)
    t.d.ellipse(sc([cx - rr, cy - rr, cx + rr, cy + rr]), fill=(185, 228, 250, alpha), outline=(70, 130, 175, 230), width=3 * S)
    t.d.ellipse(sc([cx - rr * .55, cy - rr * .6, cx - rr * .1, cy - rr * .2]), fill=(255, 255, 255, 210))
    t.d.ellipse(sc([cx + rr * .25, cy + rr * .3, cx + rr * .5, cy + rr * .5]), fill=(255, 255, 255, 110))

def sheet(t: T, x0, y0, cols, rows, r, gap, popped=None, tilt=0.0, alpha=150):
    w = cols * gap; h = rows * gap
    pts = [(x0, y0), (x0 + w, y0 + tilt), (x0 + w, y0 + h + tilt), (x0, y0 + h)]
    t.d.polygon([(x * S, y * S) for x, y in pts], fill=(200, 235, 252, 110))
    t.d.line([(x * S, y * S) for x, y in pts + [pts[0]]], fill=(80, 140, 185, 255), width=4 * S)
    for j in range(rows):
        for i in range(cols):
            cx = x0 + gap * (i + .5); cy = y0 + gap * (j + .5) + tilt * (i + .5) / cols
            bubble(t, cx, cy, r, (popped or {}).get((i, j), 0), alpha)


# ---------------------------------------------------------------- scenes: each draws on T(img) for local time u (s) in scene of length D
def sc0(t, u, D):          # hook: sheet + finger pops, then "wallpaper?!"
    tw = EVT['wall'] - SC[0]
    popped = {}
    pops = [(2, 2, 0.6), (3, 1, 1.5), (1, 3, 2.3), (4, 3, 3.0)]
    for i, j, tp in pops: popped[(i, j)] = max(0, min(1, (u - tp) / 0.12))
    yy = 900 + 8 * math.sin(u * 2)
    sheet(t, 120, yy, 6, 5, 44, 105, popped, tilt=-30)
    # finger
    nxt = [p for p in pops if p[2] + 0.12 > u - 0.35]
    tp = nxt[0] if nxt else pops[-1]
    fx = 120 + 105 * (tp[0] + .5); fy = yy + 105 * (tp[1] + .5) - 30 * (tp[0] + .5) / 6
    k = (u - (tp[2] - 0.5)) / 0.5
    lift = 160 * (1 - ease(k)) if k < 1 else 160 * ease((u - tp[2] - .12) / .3)
    fx2, fy2 = fx + 40, fy - 60 - lift
    hand(t, fx2, fy2)
    for i, j, tp2 in pops:
        cx = 120 + 105 * (i + .5); cy = yy + 105 * (j + .5) - 30 * (i + .5) / 6
        burst(t, cx, cy, (u - tp2) / 0.35)
    if u > pops[0][2]: label(t, 420, 680, L['pop'], (u - pops[0][2]) / 1.2, (255, 230, 80), 120, rot=8)
    if u > tw: label(t, 500, 810, L['wall'], (u - tw) / 1.0, (255, 120, 170), 100, rot=-5)

def wallpaper_panel(t, x0, y0, x1, y1):
    t.rr(x0, y0, x1, y1, 8, (250, 228, 200), 6, False)
    for yy in range(int(y0) + 34, int(y1) - 20, 62):
        off = 31 if ((yy - y0) // 62) % 2 else 0
        for xx in range(int(x0) + 34 + off, int(x1) - 20, 62): bubble(t, xx, yy, 22, alpha=170)

def sc1(t, u, D):          # 1957: two engineers, two curtains sealed together
    label(t, 500, 680, L['y57'], u / 1.0, (255, 214, 60), 150)
    sway = 10 * math.sin(u * 2.2)
    yL, yR = 1010 + sway, 1010 - sway
    # curtains held between them
    k = ease((u - 2.0) / 2.5)
    for n, (c, off) in enumerate([((250, 160, 190, 200), -18 * (1 - k)), ((160, 210, 250, 200), 18 * (1 - k))]):
        pts = [(250, yL - 60 + off), (690, yR - 60 + off), (690, yR + 260 + off), (250, yL + 260 + off)]
        t.d.polygon([(x * S, y * S) for x, y in pts], fill=c)
        t.d.line([(x * S, y * S) for x, y in pts + [pts[0]]], fill=OUT + (255,), width=4 * S)
        for r in range(6): t.d.ellipse(sc([270 + r * 80 - 12, yL - 72 + off + r * (yR - yL) / 6, 270 + r * 80 + 12, yL - 48 + off + r * (yR - yL) / 6]), outline=OUT, width=3 * S)
    nb = int(k * 12)
    for q in range(nb):
        i, j = q % 4, q // 4
        bubble(t, 330 + i * 100, (yL + yR) / 2 + 20 + j * 80, 30)
    person(t, 150, 1520, 1.0, (70, 150, 220), (60, 40, 30), armR=(250, yL + 100), glasses=True)
    person(t, 760, 1520, 1.0, (240, 140, 60), (40, 30, 30), (200, 150, 110), armL=(690, yR + 100))

def sc2(t, u, D):          # bumpy wallpaper, nobody bought it
    wallpaper_panel(t, 150, 880, 720, 1360)
    # sofa
    t.rr(170, 1240, 700, 1400, 30, (230, 90, 80), 6); t.rr(150, 1200, 230, 1420, 24, (210, 70, 65), 6); t.rr(640, 1200, 720, 1420, 24, (210, 70, 65), 6)
    sw = math.sin(u * 3) * 10
    t.line([(430, 880), (430 + sw, 930)], OUT, 4)
    t.rr(340 + sw, 930, 520 + sw, 1010, 12, (255, 240, 150), 5)
    t.text(430 + sw, 972, L['sale'], 40, (40, 40, 40, 255), 0)
    label(t, 520, 720, L['hook'], u / 1.0, (255, 120, 170), 96)
    stamp(t, 450, 1130, L['flop'], (u - (EVT['nobody'] - SC[2])) / 1.2)

def greenhouse(t, cx, by, u):
    x0, x1, y1, y0 = cx - 280, cx + 280, by, by - 330
    t.rr(x0, y0, x1, y1, 6, (215, 240, 250), 6, False)
    t.poly([(x0 - 20, y0), (cx, y0 - 170), (x1 + 20, y0)], (200, 235, 250), 6)
    for xx in range(int(x0) + 40, int(x1), 70):
        for yy in range(int(y0) + 35, int(y1) - 20, 70): bubble(t, xx, yy, 24, alpha=120)
    for k in range(5): t.line([(x0 + k * 140, y0), (x0 + k * 140, y1)], OUT, 4)
    for k in range(4):
        px = x0 + 70 + k * 140
        t.ell(px, y1 - 40, 30, 46 + 6 * math.sin(u * 3 + k), (90, 180, 90), 4)

def sc3(t, u, D):          # greenhouse insulation, flopped too
    # sun
    t.ell(800, 690, 70, 70, (255, 210, 70), 5)
    greenhouse(t, 440, 1400, u)
    label(t, 440, 680, L['green'], u / 1.0, (130, 230, 120), 96)
    stamp(t, 440, 1180, L['flop2'], (u - (EVT['flop'] - SC[3])) / 1.2, rot=-10)

def sc4(t, u, D):          # beads melt into a thin hot film
    label(t, 450, 680, L['s1'], u / 0.8, (255, 214, 60), 100)
    # hopper
    t.poly([(220, 860), (680, 860), (500, 1080), (400, 1080)], (240, 130, 60), 6)
    t.rr(390, 1075, 510, 1130, 8, (150, 150, 165), 5)
    rnd = random.Random(7)
    for k in range(40):
        bx = 260 + rnd.random() * 380; by0 = 810 + rnd.random() * 40
        t.ell(bx, by0 + 8 * math.sin(u * 4 + k), 14, 14, (250, 250, 250), 3, False)
    # heater box with glow
    glow = 0.5 + 0.5 * math.sin(u * 6)
    t.rr(270, 1130, 630, 1300, 20, (200, 60, 60), 6)
    for k in range(3): t.line([(330 + k * 120, 1170), (360 + k * 120, 1200), (330 + k * 120, 1230), (360 + k * 120, 1260)], (255, 200 + int(50 * glow), 80), 8)
    # film extruding down
    ext = min(1, u / 1.8)
    fy1 = 1300 + 260 * ext
    t.d.rectangle(sc([340, 1300, 560, fy1]), fill=(255, 200, 160, 200))
    t.d.rectangle(sc([340, 1300, 560, fy1]), outline=OUT + (255,), width=4 * S)
    for k in range(4):
        wy = 1310 + ((u * 120 + k * 60) % 240)
        if wy < fy1: t.line([(350, wy), (550, wy)], (255, 240, 220, 160), 4)
    # heat squiggles
    for k in range(3):
        x = 380 + k * 70; y = 1360 - ((u * 60 + k * 30) % 90)
        t.line([(x, y), (x + 10, y - 20), (x, y - 40)], (255, 120, 80, 200), 5)
    label(t, 680, 980, L['beads'], (u - 1.0) / 0.8, (255, 255, 255), 54)

def drum(t, cx, cy, R, ang, wrap, cups):
    t.ell(cx, cy, R, R, (160, 165, 185), 7)
    t.ell(cx, cy, R * .3, R * .3, (110, 115, 135), 5)
    n = 16
    for k in range(n):
        a = ang + k / n * 2 * math.pi
        hx, hy = cx + math.cos(a) * R * .8, cy + math.sin(a) * R * .8
        t.d.ellipse(sc([hx - 16, hy - 16, hx + 16, hy + 16]), fill=(60, 60, 80), outline=OUT, width=3 * S)
    # film wraps over the right half (angles from -90 to 90 deg), growing with wrap
    a0 = -math.pi / 2; a1 = a0 + math.pi * wrap
    if wrap > 0:
        t.d.arc(sc([cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10]), math.degrees(a0), math.degrees(a1), fill=(160, 215, 250, 230), width=26 * S)
        for k in range(n):
            a = (ang + k / n * 2 * math.pi) % (2 * math.pi)
            aa = a if a < math.pi * 1.5 else a - 2 * math.pi
            if a0 <= aa <= a1:
                hx, hy = cx + math.cos(a) * R * .8, cy + math.sin(a) * R * .8
                if cups: bubble(t, hx, hy, 18 * cups, alpha=200)

def sc5(t, u, D):          # film wraps around a drum with holes; vacuum sucks it into cups
    label(t, 450, 680, L['s2'], u / 0.8, (120, 220, 255), 100)
    tv = EVT['vac'] - SC[5]
    cx, cy, R = 440, 1160, 250
    drum(t, cx, cy, R, u * 0.6, min(1, u / 1.6), ease((u - tv) / 1.5))
    # film coming in from top-left
    t.line([(100, 860), (cx, cy - R - 10)], (160, 215, 250, 230), 26)
    # vacuum hose and air arrows
    t.thick([(cx, cy), (cx - 60, cy + 120), (cx - 230, 1530)], (120, 120, 140), 46)
    if u > tv:
        for k in range(6):
            a = k / 6 * 2 * math.pi + u
            rr = R * (0.75 - ((u * 0.8 + k * .17) % 1) * 0.45)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            t.line([(x, y), (x - math.cos(a) * 30, y - math.sin(a) * 30)], (255, 255, 255, 220), 7)

def sc6(t, u, D):          # second flat sheet pressed on top, sealing the air
    label(t, 450, 680, L['s3'], u / 0.8, (140, 240, 150), 100)
    sp = 140   # px/s conveyor to the left
    # rollers
    t.ell(560, 1010, 90, 90, (160, 165, 185), 6); t.ell(560, 1010, 26, 26, (110, 115, 135), 4)
    t.ell(560, 1310, 90, 90, (160, 165, 185), 6); t.ell(560, 1310, 26, 26, (110, 115, 135), 4)
    a = u * 3
    for r0 in (1010, 1310):
        t.line([(560, r0), (560 + 70 * math.cos(a), r0 + 70 * math.sin(a))], OUT, 6)
    # flat sheet from top right over the roller
    t.line([(760, 860), (640, 960), (560, 1100), (90, 1100)], (190, 230, 252, 220), 16)
    # cup sheet underneath going left
    t.line([(760, 1215), (90, 1215)], (160, 215, 250, 230), 12)
    tp = EVT['press'] - SC[6]
    for k in range(-1, 9):
        x = 760 - ((u * sp + k * 90) % 900)
        if x < 90: continue
        sealed = x < 560
        if sealed: bubble(t, x, 1150, 48, alpha=210)
        else: t.d.chord(sc([x - 34, 1180, x + 34, 1250]), 0, 180, fill=(160, 215, 250, 200), outline=OUT, width=3 * S)
    if u > tp: burst(t, 560, 1160, ((u - tp) % 0.9) / 0.9, (255, 255, 255), 8, 40, 110)

def roll(t, cx, cy, R, ang):
    t.ell(cx, cy, R, R, (175, 220, 245), 7, False)
    for k in range(1, int(R / 22)):
        t.d.ellipse(sc([cx - R + k * 22, cy - R + k * 22, cx + R - k * 22, cy + R - k * 22]), outline=(110, 160, 200, 200), width=3 * S)
    t.ell(cx, cy, 40, 40, (230, 180, 120), 5)
    for k in range(10):
        a = ang + k * .63
        bubble(t, cx + math.cos(a) * (R - 16), cy + math.sin(a) * (R - 16), 12, alpha=200)

def sc7(t, u, D):          # cooled and wound onto giant rolls
    label(t, 450, 680, L['s4'], u / 0.8, (255, 170, 90), 100)
    R = 120 + 180 * ease(u / D)
    cx, cy = 470, 1460 - R
    t.line([(100, 1460), (cx, 1460)], (175, 220, 245, 230), 14)
    roll(t, cx, cy, R, u * 2)
    person(t, 760, 1500, 0.62, (250, 200, 60), (50, 30, 25), smile=1)
    # cooling fan breeze lines
    for k in range(3):
        x = 150 + ((u * 200 + k * 120) % 300); t.line([(x, 980 + k * 40), (x + 60, 980 + k * 40)], (255, 255, 255, 180), 6)

def computer(t, cx, by, u, wrap, crate):
    x0, x1, y0 = cx - 200, cx + 200, by - 520
    t.rr(x0, y0, x1, by, 14, (190, 195, 205), 6)
    for k, ry in enumerate((y0 + 110, y0 + 110)):
        rx = cx - 85 + k * 170
        t.ell(rx, ry, 62, 62, (70, 75, 90), 5)
        for q in range(3):
            a = u * (3 + k) + q * 2.1
            t.line([(rx, ry), (rx + math.cos(a) * 50, ry + math.sin(a) * 50)], (200, 200, 210), 6)
    for q in range(8):
        on = (int(u * 6) + q * 3) % 5 < 2
        t.ell(x0 + 60 + q * 40, y0 + 230, 11, 11, (255, 90, 80) if on else (90, 40, 40), 3, False)
    t.rr(x0 + 40, y0 + 290, x1 - 40, by - 40, 8, (165, 170, 182), 4, False)
    if wrap > 0:
        hh = (by - y0 + 40) * wrap
        t.d.rectangle(sc([x0 - 20, y0 - 20, x1 + 20, y0 - 20 + hh]), fill=(200, 235, 252, 60), outline=(80, 140, 185, 255), width=4 * S)
        for yy in range(int(y0), int(y0 - 20 + hh) - 20, 56):
            for xx in range(int(x0), int(x1) + 10, 56): bubble(t, xx + 10, yy + 10, 20, alpha=70)
    if crate > 0:
        cy0 = lerp(-700, 0, ease(crate))
        for k in range(6):
            t.rr(x0 - 50, by - 580 + cy0 + k * 100, x1 + 50, by - 490 + cy0 + k * 100, 4, (214, 160, 100), 5, False)
        t.line([(x0 - 50, by - 580 + cy0), (x1 + 50, by + cy0 + 20)], (180, 125, 70), 14)

def sc8(t, u, D):          # 1960: shipped a new computer wrapped in bubble wrap
    label(t, 450, 680, L['y60'], u / 0.8, (255, 214, 60), 150)
    tc = EVT['comp'] - SC[8]
    computer(t, 450, 1450, u, ease((u - 0.6) / 1.2), ease((u - 2.4) / 0.5))
    if u > 3.1: label(t, 450, 840, L['safe'] + (' ✓' if LANG == 'en' else ''), (u - 3.1) / 0.8, (130, 230, 120), 76)

def sc9(t, u, D):          # popping was never the plan
    popped = {}
    times = [0.3 + k * 0.28 for k in range(14)]
    rnd = random.Random(3); cells = [(i, j) for i in range(6) for j in range(5)]; rnd.shuffle(cells)
    for k, tp in enumerate(times): popped[cells[k]] = max(0, min(1, (u - tp) / 0.1))
    sheet(t, 120, 880, 6, 5, 44, 105, popped, tilt=0)
    for k, tp in enumerate(times):
        i, j = cells[k]; burst(t, 120 + 105 * (i + .5), 880 + 105 * (j + .5), (u - tp) / 0.35)
    cur = [k for k, tp in enumerate(times) if tp - 0.25 < u < tp + 0.1]
    if cur:
        i, j = cells[cur[0]]; fx, fy = 120 + 105 * (i + .5) + 30, 880 + 105 * (j + .5) - 50
        hand(t, fx, fy, (240, 140, 60))
    label(t, 450, 720, L['never'], (u - 1.2) / 1.0, (255, 120, 170), 88, rot=-4)

def sc10(t, u, D):            # follow ending
    follow_card(t, u, lambda t, u: roll(t, 440, 1180, 250, u * 1.5))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 1, 3, 0, 2, 0, 1, 3, 2, 1, 0]