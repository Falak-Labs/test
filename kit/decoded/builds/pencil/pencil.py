# Long-only story (Dec 19 2026 midday run): "There is no lead in a pencil". Run with ../../decoded.py ... --story.
# Facts: a large graphite deposit found in Borrowdale (Cumbria, northern England) in the 1500s was called "black lead"
# (plumbago); shepherds marked sheep with it; the mine was guarded; graphite is carbon; Nicolas-Jacques Conte mixed graphite
# powder with clay in 1795 (the modern lead); rods are baked, glued between grooved slats, cut, shaped (hexagonal), painted;
# more clay = harder/lighter (H), more graphite = softer/darker (B); one pencil can draw a line of roughly 35 miles (~56 km).
# ANCHORS are word indexes (first words: There, Hundreds, Shepherds, It, Here's, The, Two, Machines, They're, More, Follow).
ANCHORS = {'en': [0, 10, 37, 53, 79, 95, 111, 130, 149, 161, 186],
           'ar': [0, 8, 27, 40, 62, 74, 84, 96, 108, 116, 136]}
EVENTS = {'en': dict(no='no', guards='guards', km='fifty'),
          'ar': dict(no='ما', guards='حراس', km='خمسين')}
LABELS = {
 'en': dict(lead='LEAD?', nolead='NO LEAD!', black='"BLACK LEAD"', guard='GUARDED!', y95='1795', gc='GRAPHITE + CLAY', s1='1  GRIND + MIX',
            s2='2  PRESS + BAKE', s3='3  SANDWICH', s4='4  CUT + SHAPE', s5='5  PAINT + ERASER', km='50 KM LINE!', hard='HARD', soft='SOFT'),
 'ar': dict(lead='رصاص؟', nolead='ما فيه رصاص!', black='"الرصاص الأسود"', guard='عليه حراس!', y95='1795', gc='جرافيت + طين', s1='1  طحن وخلط',
            s2='2  كبس وفرن', s3='3  ساندويتش', s4='4  قص وتشكيل', s5='5  صبغ ومساحة', km='خط 50 كيلو!', hard='أقسى', soft='أنعم'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (250, 200, 50); WOOD = (240, 200, 150); GRAPH = (70, 70, 80)

def sfx(a):
    a.put(EVT['no'], thud(0.6)); a.put(EVT['guards'], thud(0.4)); a.put(EVT['km'], ding(0.12))
    for k in range(5): a.put(SC[7] + 0.5 + k * 0.7, thud(0.25))

def pencil(t, x0, y0, x1, y1, w=60, col=YEL, eraser=True):
    a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
    L_ = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L_, (y1 - y0) / L_
    tip = 0.16 * L_; bx, by = x1 - ux * tip, y1 - uy * tip
    t.poly([(x0 + nx, y0 + ny), (bx + nx, by + ny), (bx - nx, by - ny), (x0 - nx, y0 - ny)], col, 5)
    t.line([(x0, y0), (bx, by)], dk(col, .85), 6)
    t.poly([(bx + nx, by + ny), (x1, y1), (bx - nx, by - ny)], WOOD, 5)
    gx, gy = x1 - ux * tip * .35, y1 - uy * tip * .35
    t.poly([(gx + nx * .35, gy + ny * .35), (x1, y1), (gx - nx * .35, gy - ny * .35)], GRAPH, 3)
    if eraser:
        ex, ey = x0 - ux * w * .5, y0 - uy * w * .5
        t.poly([(x0 + nx, y0 + ny), (ex + nx, ey + ny), (ex - nx, ey - ny), (x0 - nx, y0 - ny)], (190, 195, 205), 4)
        fx, fy = ex - ux * w * .8, ey - uy * w * .8
        t.poly([(ex + nx, ey + ny), (fx + nx, fy + ny), (fx - nx, fy - ny), (ex - nx, ey - ny)], (240, 130, 150), 4)

def sc0(t, u, D):                      # hook: no lead in a pencil
    tn = EVT['no'] - SC[0]
    pencil(t, 160, 1440, 620, 920, 90)
    label(t, 400, 740, L['lead'], u / 0.6, (200, 200, 210), 110)
    if u > tn + 0.3: label(t, 400, 1180, L['nolead'], (u - tn - 0.3) / 1.0, (235, 60, 60), 84, rot=-8)

def hills(t):
    t.ell(220, 1500, 330, 240, (110, 180, 100), 5); t.ell(600, 1520, 300, 200, (90, 160, 90), 5)

def sc1(t, u, D):                      # a lump of shiny black rock in the hills of northern England
    hills(t)
    t.poly([(250, 1320), (310, 1200), (430, 1180), (520, 1260), (500, 1340)], (45, 45, 55), 6)
    sparkle(t, 360, 1230, u, (230, 230, 255), 0.8); sparkle(t, 460, 1270, u + 1, (230, 230, 255), 0.6)
    label(t, 400, 740, L['black'], (u - 2.5) / 0.8, (200, 200, 220), 86)

def sheep(t, cx, by, mark=False, u=0):
    for lx in (-40, -10, 25, 50): t.rr(cx + lx - 8, by - 50, cx + lx + 8, by, 4, (60, 60, 70), 3, False)
    for q in range(5): t.ell(cx - 50 + q * 25, by - 85 + 10 * (q % 2), 40, 36, (250, 250, 245), 4, False)
    t.ell(cx - 80, by - 95, 26, 30, (60, 60, 70), 4)
    if mark: t.line([(cx - 20, by - 110), (cx + 30, by - 70)], (30, 30, 40), 14)

def sc2(t, u, D):                      # shepherds mark sheep; guards watch the mine
    hills(t)
    for q in range(3): sheep(t, 170 + q * 200, 1350 + (q % 2) * 40, mark=u > 0.6 + q * .5)
    tg = EVT['guards'] - SC[2]
    if u > tg:
        t.d.chord(sc([440, 940, 660, 1160]), 180, 360, fill=(30, 30, 35), outline=OUT, width=6 * S)
        person(t, 400, 1220, 0.5, (190, 60, 60), (40, 30, 30))
        label(t, 400, 760, L['guard'], (u - tg) / 0.8, (255, 120, 120), 96)

def sc3(t, u, D):                      # it was graphite (carbon); 1795: graphite + clay
    for r in range(4):
        for c in range(4):
            x = 170 + c * 110 + (55 if r % 2 else 0); y = 940 + r * 95
            pts = [(x + math.cos(a) * 50, y + math.sin(a) * 50) for a in [k * math.pi / 3 + math.pi / 6 for k in range(6)]]
            t.poly(pts, (110, 110, 125), 4)
    label(t, 400, 740, 'C', u / 0.6, (200, 200, 220), 110)
    if u > D * .5:
        k = (u - D * .5) / 0.8
        label(t, 400, 740, L['y95'], k, (255, 214, 60), 130)
        t.ell(250, 1400, 90, 60, GRAPH, 5); t.ell(550, 1400, 90, 60, (200, 120, 80), 5)
        label(t, 400, 1530, L['gc'], k, (255, 255, 255), 64)

def sc4(t, u, D):                      # graphite + clay ground with water into a paste
    label(t, 400, 690, L['s1'], u / 0.8, (255, 214, 60), 92)
    t.d.chord(sc([140, 1000, 660, 1440]), 0, 180, fill=(190, 195, 210), outline=OUT, width=6 * S)
    k = min(1, u / 3)
    t.d.chord(sc([180, 1080, 620, 1400]), 0, 180, fill=mix((150, 150, 155), GRAPH, k))
    for q in range(2):
        aa = u * 4 + q * math.pi
        t.line([(400 - math.cos(aa) * 160, 1290), (400 + math.cos(aa) * 160, 1290)], (120, 120, 140), 14)
    t.line([(400, 900), (400, 1290)], (120, 120, 140), 16)
    if u < 2.5:
        y = 900 + ((u * 400) % 300)
        t.ell(250, y, 18, 26, (120, 190, 250), 3)

def sc5(t, u, D):                      # pressed into thin rods and baked hard
    label(t, 400, 690, L['s2'], u / 0.8, (255, 140, 90), 88)
    machine(t, 90, 900, 300, 1180, (150, 155, 175), u, gauge=False)
    n = min(6, int(u * 2.5))
    for q in range(n): t.rr(300, 1000 + q * 26, 640, 1014 + q * 26, 6, GRAPH, 3)
    t.rr(170, 1250, 630, 1520, 20, (120, 120, 135), 6)
    glow = 0.5 + 0.5 * math.sin(u * 5)
    t.rr(210, 1300, 590, 1460, 12, mix((200, 60, 30), (255, 170, 60), glow), 4)
    for q in range(5): t.rr(240, 1330 + q * 25, 560, 1342 + q * 25, 5, GRAPH, 2)

def slat(t, x0, y0, x1, y1, grooves=6, rods=0):
    t.rr(x0, y0, x1, y1, 6, WOOD, 5)
    gw = (x1 - x0) / grooves
    for q in range(grooves):
        cx = x0 + gw * (q + .5)
        t.ell(cx, y0 + 4, gw * .22, 12, (200, 160, 110), 0, False)
        if q < rods: t.ell(cx, y0, gw * .2, 14, GRAPH, 3, False)

def sc6(t, u, D):                      # grooved slats; rods go in; glue; sandwich shut
    label(t, 400, 690, L['s3'], u / 0.8, (130, 230, 120), 96)
    slat(t, 150, 1260, 650, 1360, 6, rods=min(6, int(u * 2)))
    k = ease((u - 3.2) / 0.8)
    if k > 0:
        y = lerp(880, 1160, k)
        t.rr(150, y, 650, y + 100, 6, WOOD, 5)
    if 2.4 < u < 3.4:
        for q in range(6): t.line([(190 + q * 83, 1250), (230 + q * 83, 1250)], (255, 250, 200), 8)

def hexpencil(t, cx, cy, r, col):
    pts = [(cx + math.cos(a) * r, cy + math.sin(a) * r) for a in [k * math.pi / 3 for k in range(6)]]
    t.poly(pts, col, 5); t.ell(cx, cy, r * .35, r * .35, WOOD, 3, False); t.ell(cx, cy, r * .18, r * .18, GRAPH, 0, False)

def sc7(t, u, D):                      # cut into pencils and shaped with six sides
    label(t, 400, 690, L['s4'], u / 0.8, (120, 220, 255), 88)
    t.rr(150, 1000, 650, 1180, 6, WOOD, 5)
    cut = min(5, int(u * 1.4))
    for q in range(cut): t.line([(150 + (q + 1) * 83, 1000), (150 + (q + 1) * 83, 1180)], dk(WOOD, .6), 6)
    blade(t, min(630, 150 + (cut + 1) * 83), 870, 990, (u * 1.4) % 1)
    for q in range(3): hexpencil(t, 220 + q * 180, 1380, 70, YEL if u > 2 else WOOD)

def sc8(t, u, D):                      # painted, stamped, a metal ring holds the eraser
    label(t, 400, 690, L['s5'], u / 0.8, (255, 120, 170), 80)
    k = ease(u / 1.5)
    pencil(t, 150, 1200, 650, 1200, 90, mix(WOOD, YEL, k), eraser=u > 2.0)
    if u > 1.3: t.text(380, 1205, 'HB', 40, (40, 40, 40, 255), 0, font=F_EN)

def sc9(t, u, D):                      # more clay = harder/lighter; more graphite = softer/darker; 50 km line
    tk = EVT['km'] - SC[9]
    if u < tk - 0.3:
        for q, (nm, c) in enumerate([('2H', (180, 180, 185)), ('HB', (120, 120, 125)), ('2B', (50, 50, 55))]):
            y = 1000 + q * 160
            t.line([(170, y), (560, y)], c, 26)
            t.text(620, y + 4, nm, 50, (255, 255, 255, 255), 6, font=F_EN)
        label(t, 260, 860, L['hard'], (u - .5) / .6, (200, 200, 210), 60); label(t, 260, 1520, L['soft'], (u - 2) / .6, (90, 90, 100), 60)
    else:
        k = ease((u - tk) / 2.5)
        pts = [(100 + 560 * (q / 40), 1200 + 180 * math.sin(q / 3 + u * .5)) for q in range(int(40 * k) + 2)]
        t.line(pts, GRAPH, 14)
        pencil(t, pts[-1][0] - 50, pts[-1][1] - 200, pts[-1][0], pts[-1][1], 50)
        label(t, 400, 760, L['km'], (u - tk) / 0.8, (255, 214, 60), 100)

def sc10(t, u, D):
    follow_card(t, u, lambda t, u: pencil(t, 160, 1400, 620, 1050, 80))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [1, 0, 2, 3, 0, 1, 2, 3, 0, 1, 0]
