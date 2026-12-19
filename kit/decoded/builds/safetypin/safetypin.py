# Long-only story (Dec 19 2026 midday run): "The safety pin was invented to pay a 15 dollar debt". Run with ../../decoded.py ... --story.
# Facts: Walter Hunt, New York mechanic, owed a draftsman $15; twisting a brass wire for about three hours he made a pin with a
# coiled spring and a clasp that covers the point; patented April 10, 1849 and sold the rights for $400 to W. R. Grace and
# Company, which made millions; Hunt also built an early lockstitch sewing machine (1830s) that he never patented.
# Making: steel wire cut and pointed, coiled in the middle (the spring), a stamped head (clasp) clamped on, bent shut.
# ANCHORS are word indexes (first words: The, In, So, He, He, Here's, A, Another, The, And, Follow).
ANCHORS = {'en': [0, 17, 36, 57, 81, 102, 122, 139, 153, 171, 188],
           'ar': [0, 15, 28, 40, 59, 73, 87, 97, 107, 118, 130]}
EVENTS = {'en': dict(no='No', sold='sold', fortune='fortune.'),
          'ar': dict(no='خلاص،', sold='باع', fortune='ثروة.')}
LABELS = {
 'en': dict(hrs='3 HOURS', debt='$15 DEBT', y49='1849', iou='I OWE $15', ouch='OUCH!', safe='SAFE!', patent='PATENT', s1='1  CUT + SHARPEN',
            s2='2  COIL = SPRING', s3='3  STAMP THE HEAD', s4='4  BEND + LOCK', nop='NEVER PATENTED', fortune='$$$'),
 'ar': dict(hrs='3 ساعات', debt='دين 15$', y49='1849', iou='علي 15$', ouch='آي!', safe='آمن!', patent='براءة اختراع', s1='1  قص وبري',
            s2='2  لفة = زنبرك', s3='3  كبس الراس', s4='4  ثني وقفل', nop='ما سجلها!', fortune='$$$'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
STEEL = (200, 205, 215); BRASS = (230, 190, 90)

def sfx(a):
    a.put(EVT['no'], ding(0.12)); a.put(EVT['sold'], ding(0.1)); a.put(EVT['fortune'], tone(880, .5, .12, 5))
    for k in range(6): a.put(SC[7] + 0.5 + k * 0.6, thud(0.3))
    a.put(SC[8] + 1.2, thud(0.45))

def spin(t, cx, cy, s=1.0, open_k=0.0, col=STEEL, head=True, coil=True):
    """Safety pin lying horizontal: coil on the left, head (clasp) on the right."""
    L_ = 420 * s; x0 = cx - L_ / 2; x1 = cx + L_ / 2
    t.line([(x0, cy), (x1 - 20 * s, cy)], OUT, 18 * s); t.line([(x0, cy), (x1 - 20 * s, cy)], col, 10 * s)
    ang = -0.08 - 0.5 * open_k
    tx, ty = x0 + math.cos(ang) * (L_ - 30 * s), cy - 50 * s + math.sin(ang) * (L_ - 30 * s)
    t.line([(x0, cy - 50 * s), (tx, ty)], OUT, 18 * s); t.line([(x0, cy - 50 * s), (tx, ty)], col, 10 * s)
    t.poly([(tx, ty - 6 * s), (tx + 26 * s, ty), (tx, ty + 6 * s)], col, 3)
    if coil:
        t.d.ellipse(sc([x0 - 50 * s, cy - 60 * s, x0 + 10 * s, cy + 10 * s]), outline=OUT, width=int(18 * s * S))
        t.d.ellipse(sc([x0 - 50 * s, cy - 60 * s, x0 + 10 * s, cy + 10 * s]), outline=col, width=int(10 * s * S))
    if head:
        t.poly([(x1 - 60 * s, cy + 18 * s), (x1 + 10 * s, cy + 18 * s), (x1 + 10 * s, cy - 70 * s), (x1 - 60 * s, cy - 70 * s), (x1 - 60 * s, cy - 40 * s), (x1 - 20 * s, cy - 40 * s), (x1 - 20 * s, cy - 10 * s), (x1 - 60 * s, cy - 10 * s)], col, 5)

def clock(t, cx, cy, r, u):
    t.ell(cx, cy, r, r, (250, 250, 245), 6, False)
    for q in range(12):
        a = q * math.pi / 6; t.line([(cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8), (cx + math.cos(a) * r * .92, cy + math.sin(a) * r * .92)], OUT, 4)
    t.line([(cx, cy), (cx + math.cos(u * 3 - 1.57) * r * .75, cy + math.sin(u * 3 - 1.57) * r * .75)], OUT, 7)
    t.line([(cx, cy), (cx + math.cos(u * .25 - 1.57) * r * .5, cy + math.sin(u * .25 - 1.57) * r * .5)], (230, 60, 60), 9)

def sc0(t, u, D):                      # hook: invented in about three hours to pay a $15 debt
    spin(t, 360, 1360, 1.1, 0.15 + 0.15 * math.sin(u * 3))
    clock(t, 220, 1020, 110, u)
    label(t, 220, 1180, L['hrs'], (u - 1.0) / 0.6, (255, 214, 60), 60)
    money(t, 500, 1020, '$15', (u - 3.0) / 0.5)
    label(t, 400, 740, L['debt'], (u - 4.0) / 0.8, (255, 120, 120), 100, rot=-3)

def note_iou(t, cx, cy, txt, k):
    if k <= 0: return
    t.rr(cx - 170, cy - 110, cx + 170, cy + 110, 8, (250, 245, 225), 6)
    t.text(cx, cy, txt, 56, (40, 40, 60, 255), 0)

def sc1(t, u, D):                      # 1849: Walter Hunt owes a friend $15, no cash
    label(t, 400, 690, L['y49'], u / 0.8, (255, 214, 60), 130)
    person(t, 200, 1520, 0.95, (90, 120, 80), (60, 40, 30), armR=(330, 1260))
    note_iou(t, 470, 1150, L['iou'], (u - 1.5))
    if u > 3.5:
        for q in range(2): t.ell(520 + q * 60, 1400, 28, 12, (120, 110, 100), 4, False)

def sc2(t, u, D):                      # at his desk, twisting and bending a wire
    t.rr(100, 1240, 680, 1300, 8, (170, 110, 70), 6)
    t.rr(130, 1300, 170, 1520, 6, (150, 95, 60), 5); t.rr(610, 1300, 650, 1520, 6, (150, 95, 60), 5)
    n = 8; pts = []
    for q in range(n * 4):
        a = q / (n * 4) * 2 * math.pi * 3
        r = 50 + 30 * math.sin(u * 1.5 + q * .3)
        pts.append((400 + math.cos(a) * r * (1 + q * .03), 1080 + math.sin(a) * r * .6 + q * 2))
    t.line(pts[:int(len(pts) * min(1, u / 3)) + 2], BRASS, 9)
    hand(t, 470, 1100, (90, 120, 80))

def sc3(t, u, D):                      # a coil for a spring, a clasp to cover the point: no more stabbed fingers
    tn = EVT['no'] - SC[3]
    spin(t, 370, 1250, 1.15, 0 if u > tn else 0.6 * (1 - ease(u / 2)), BRASS, head=u > 1.6, coil=u > 0.6)
    if u < tn:
        t.thick([(560, 900), (540, 1080)], (236, 180, 140), 40)
        if u > 1.0: label(t, 400, 760, L['ouch'], (u - 1.0) / 0.5, (255, 120, 120), 100, rot=-6)
    else: label(t, 400, 760, L['safe'], (u - tn) / 0.6, (130, 230, 120), 110)

def sc4(t, u, D):                      # patent, sold for $400; the buyer made a fortune
    ts = EVT['sold'] - SC[4]; tf = EVT['fortune'] - SC[4]
    t.rr(150, 900, 420, 1260, 8, (250, 245, 225), 6)
    t.text(285, 960, L['patent'], 36, (40, 40, 60, 255), 0)
    for q in range(5): t.line([(180, 1020 + q * 40), (390, 1020 + q * 40)], (170, 160, 150), 4)
    spin(t, 285, 1200, 0.45, 0)
    money(t, 540, 1080, '$400', (u - ts) / 0.5)
    if u > tf:
        for q in range(3): t.ell(220 + q * 150, 1420, 80, 70, (190, 150, 90), 5); 
        for q in range(3): t.text(220 + q * 150, 1430, '$', 64, (90, 70, 30, 255), 0, font=F_EN)
        label(t, 400, 760, L['fortune'], (u - tf) / 0.6, (130, 230, 120), 110)

def sc5(t, u, D):                      # steel wire cut into pieces, one end sharpened to a point
    label(t, 400, 690, L['s1'], u / 0.8, (255, 214, 60), 72)
    t.line([(80, 1100), (450, 1100)], OUT, 18); t.line([(80, 1100), (450, 1100)], STEEL, 10)
    blade(t, 460, 950, 1090, (u * 1.2) % 1)
    t.ell(520, 1350, 120, 120, (170, 160, 150), 6); t.line([(520, 1350), (520 + 100 * math.cos(u * 12), 1350 + 100 * math.sin(u * 12))], dk((170, 160, 150), .7), 6)
    t.line([(150, 1300), (390, 1300)], OUT, 18); t.line([(150, 1300), (390, 1300)], STEEL, 10)
    t.poly([(390, 1294), (414, 1300), (390, 1306)], STEEL, 3)
    for q in range(6):
        ph = (u * 2 + q / 6) % 1
        t.line([(400, 1290), (400 - 150 * ph, 1290 - 120 * ph + 160 * ph * ph)], (255, 200, 80), 5)

def sc6(t, u, D):                      # a machine wraps the middle into a tight coil: the spring
    label(t, 400, 690, L['s2'], u / 0.8, (120, 220, 255), 76)
    t.ell(400, 1200, 50, 50, (150, 155, 170), 5)
    turns = min(3, u * 1.2)
    pts = []
    for q in range(int(turns * 40) + 1):
        a = q / 40 * 2 * math.pi
        pts.append((400 + math.cos(a) * (70 + q * .4), 1200 + math.sin(a) * (70 + q * .4)))
    t.line([(130, 1130)] + pts, OUT, 18); t.line([(130, 1130)] + pts, STEEL, 10)
    if turns >= 3:
        t.line([pts[-1], (660, 1260)], OUT, 18); t.line([pts[-1], (660, 1260)], STEEL, 10)
    gear(t, 400, 1200, 40, u * 4)

def sc7(t, u, D):                      # a press stamps a little metal head and clamps it on
    label(t, 400, 690, L['s3'], u / 0.8, (255, 120, 170), 68)
    k = (u * 1.4) % 1
    spin(t, 360, 1280, 1.0, 0.3, head=u > 1.2)
    press(t, 520, 960, 1190, k, 120)

def sc8(t, u, D):                      # bent shut: the point tucks inside the head; the spring holds it
    label(t, 400, 690, L['s4'], u / 0.8, (130, 230, 120), 90)
    spin(t, 370, 1250, 1.15, 0.7 * (1 - ease((u - 0.5) / 1.0)))
    if u > 1.6: sparkle(t, 600, 1180, u)

def sewing(t, cx, by, u):
    t.rr(cx - 230, by - 60, cx + 230, by, 10, (60, 120, 110), 6)
    t.rr(cx - 200, by - 260, cx - 120, by - 60, 16, (60, 120, 110), 6)
    t.rr(cx - 200, by - 300, cx + 190, by - 220, 30, (60, 120, 110), 6)
    t.rr(cx + 130, by - 230, cx + 180, by - 120, 10, (60, 120, 110), 6)
    y = by - 120 + 30 * math.sin(u * 12)
    t.line([(cx + 155, by - 120), (cx + 155, y + 40)], STEEL, 6)
    t.ell(cx - 160, by - 260, 40, 40, (200, 180, 90), 5)

def sc9(t, u, D):                      # he also built a sewing machine, never patented
    sewing(t, 400, 1420, u)
    label(t, 400, 760, L['nop'], (u - 2.0) / 0.8, (255, 120, 120), 84, rot=-4)

def sc10(t, u, D):
    follow_card(t, u, lambda t, u: spin(t, 370, 1300, 1.15, 0.2 + 0.2 * math.sin(u * 2)))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [3, 0, 1, 2, 0, 3, 1, 2, 0, 1, 0]
