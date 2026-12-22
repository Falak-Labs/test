# Build 216: "Play-Doh was made to clean wallpaper" (decoded style, Dec 19 2026 midday run). Run with ../../decoded.py.
# Facts: Kutol Products (Cincinnati soap maker) sold a wallpaper cleaner dough for coal-soot walls; gas heat and washable vinyl
# wallpaper killed sales after WWII; nursery teacher Kay Zufall used it with her class and suggested the toy and the name;
# Play-Doh launched 1956; recipe secret but mostly flour, water, salt; Hasbro trademarked the scent in 2018.
ANCHORS = {'en': ['Play-Doh', 'Back', 'A', 'Then', 'The', 'The', "Here's", 'Colour', 'A', 'Each', 'And', 'Follow'],
           'ar': ['تدري', 'زمان', 'شركة', 'بعدين', 'الشركة', 'الأطفال', 'طيب', 'ينحط', 'مكينة', 'كل', 'والريحة', 'تابعنا']}
EVENTS = {'en': dict(wall='wallpaper.', crash='crashed.', name='Play-Doh.', snap='lid'),
          'ar': dict(wall='ينظف', crash='طاحت.', name='بلاي', snap='وينقفل')}
LABELS = {
 'en': dict(toy='A TOY?', wall='WALLPAPER CLEANER!', y30='1930s', soot='SOOT', clean='CLEAN!', crash='SALES CRASH', gas='GAS HEAT',
            kay='KAY ZUFALL', name='PLAY-DOH', s1='1  MIX', s2='2  COLOUR', s3='3  SQUEEZE + CUT', s4='4  TUB', secret='SECRET RECIPE',
            flour='FLOUR', water='WATER', salt='SALT', y18='2018', tm='SMELL ™'),
 'ar': dict(toy='لعبة؟', wall='منظف جدران!', y30='زمان', soot='سخام', clean='نظيف!', crash='المبيعات طاحت', gas='تدفئة بالغاز',
            kay='المعلمة كاي', name='بلاي دو', s1='1  خلط', s2='2  لون', s3='3  عصر وقص', s4='4  علبة', secret='خلطة سرية',
            flour='طحين', water='موية', salt='ملح', y18='ريحة مسجلة', tm='™'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
DOUGH = [(70, 150, 230), (240, 80, 80), (250, 210, 60), (90, 200, 110)]

def sfx(a):
    a.put(EVT['wall'], ding(0.12)); a.put(EVT['crash'], thud(0.6)); a.put(EVT['name'], ding(0.12)); a.put(EVT['snap'], thud(0.45))
    for k in range(6): a.put(SC[8] + 0.8 + k * 0.7, thud(0.25))

def blob(t, cx, cy, r, col, squash=0.0, wob=0.0):
    rx = r * (1 + 0.35 * squash) + wob; ry = r * (1 - 0.35 * squash) - wob
    t.ell(cx, cy, rx, ry, col, 6)

def wallpaper(t, x0, y0, x1, y1, dirt, cleaned_to=None):
    t.rr(x0, y0, x1, y1, 6, (245, 225, 190), 6, False)
    for yy in range(int(y0) + 40, int(y1) - 20, 80):
        for xx in range(int(x0) + 40, int(x1) - 20, 80): t.ell(xx, yy, 14, 14, (230, 160, 160), 0, False)
    if dirt > 0:
        t.d.rectangle(sc([x0 + 3, y0 + 3, x1 - 3, y1 - 3]), fill=(95, 85, 90, int(150 * dirt)))
    if cleaned_to is not None:
        cx0, cx1 = cleaned_to
        t.d.rectangle(sc([x0 + 3, cx0, x1 - 3, cx1]), fill=(245, 225, 190, 255))
        for yy in range(int(y0) + 40, int(y1) - 20, 80):
            if cx0 < yy < cx1:
                for xx in range(int(x0) + 40, int(x1) - 20, 80): t.ell(xx, yy, 14, 14, (230, 160, 160), 0, False)

def sc0(t, u, D):                      # hook: a dough ball, "a toy?" ... no: wallpaper cleaner
    tw = EVT['wall'] - SC[0]
    wallpaper(t, 110, 860, 650, 1460, 0.55 * min(1, u / 1.0), (860, 860 + 600 * ease((u - tw) / 1.6)) if u > tw else None)
    sq = 0.5 + 0.5 * math.sin(u * 5)
    if u < tw: blob(t, 380, 1160, 150, DOUGH[0], sq * .5)
    else:
        yy = 860 + 600 * ease((u - tw) / 1.6)
        blob(t, 380, yy, 100, (150, 150, 155), 0.2)
    if u < tw: label(t, 380, 700, L['toy'], u / 0.8, (120, 220, 255), 110)
    else: label(t, 400, 730, L['wall'], (u - tw) / 1.0, (255, 214, 60), 70, rot=-3)

def sc1(t, u, D):                      # coal heating, soot on walls
    label(t, 400, 690, L['y30'], u / 0.8, (255, 214, 60), 130)
    house(t, 380, 1440, 360, smoke=1.0, u=u)
    for k in range(8):
        ph = (u * .3 + k / 8) % 1
        t.ell(150 + k * 60, 950 + ph * 400, 10, 10, (40, 40, 45), 0, False)
    label(t, 560, 1460, L['soot'], (u - 1.5) / 0.8, (200, 200, 210), 70)

def sc2(t, u, D):                      # dough rolled over a sooty wall leaves a clean stripe
    k = ease(u / max(1, D - 0.5))
    wallpaper(t, 110, 860, 650, 1460, 0.9, (860, 860 + 600 * k))
    x = 380 + 40 * math.sin(u * 6)
    blob(t, x, 860 + 600 * k, 90, (110, 105, 110), 0.3)
    hand(t, x - 20, 860 + 600 * k - 40, (70, 150, 220))
    if u > D * .5: label(t, 380, 720, L['clean'], (u - D * .5) / 0.8, (130, 230, 120), 110)

def sc3(t, u, D):                      # gas heat + washable wallpaper, sales crash
    tc = EVT['crash'] - SC[3]
    t.rr(130, 900, 330, 1180, 20, (200, 205, 215), 6)
    for q in range(3):
        fx = 180 + q * 50; fl = 1 + 0.15 * math.sin(u * 9 + q)
        t.poly([(fx - 18, 1130), (fx, 1130 - 70 * fl), (fx + 18, 1130)], (90, 160, 255), 4)
    label(t, 230, 850, L['gas'], u / 0.8, (120, 200, 255), 58)
    chart_down(t, 360, 900, 660, 1300, ease((u - 0.5) / max(0.5, tc - 0.5)))
    stamp(t, 400, 1380, L['crash'], (u - tc) / 1.0, rot=-8)

def sc4(t, u, D):                      # nursery teacher tries it with her class
    for sx in (-1, 1): t.rr(210 + sx * 58 - 22, 1500 - 0.95 * 520, 210 + sx * 58 + 22, 1500 - 0.95 * 400, 18, (120, 70, 40), 4, False)
    person(t, 210, 1500, 0.95, (230, 110, 160), (120, 70, 40), armR=(330, 1240))
    t.rr(300, 1250, 640, 1290, 8, (230, 170, 110), 5)
    for q, c in enumerate([(240, 150, 60), (90, 170, 230), (130, 200, 90)]):
        kid(t, 360 + q * 110, 1520, c, s=0.42)
    blob(t, 470, 1225, 40, DOUGH[0], 0.3 + 0.2 * math.sin(u * 4))
    label(t, 400, 720, L['kay'], (u - 0.3) / 0.8, (255, 160, 200), 96)

def shape(t, kind, cx, cy, s, col):
    if kind == 0:
        pts = [(cx + math.cos(-math.pi / 2 + k * math.pi / 5) * (s if k % 2 == 0 else s * .45), cy + math.sin(-math.pi / 2 + k * math.pi / 5) * (s if k % 2 == 0 else s * .45)) for k in range(10)]
        t.poly(pts, col, 6)
    elif kind == 1:
        t.ell(cx - s * .45, cy - s * .2, s * .5, s * .5, col, 6, False); t.ell(cx + s * .45, cy - s * .2, s * .5, s * .5, col, 6, False)
        t.poly([(cx - s * .92, cy - s * .05), (cx + s * .92, cy - s * .05), (cx, cy + s * .9)], col, 0)
    else:
        t.thick([(cx - s, cy), (cx - s * .5, cy - s * .4), (cx, cy), (cx + s * .5, cy + s * .4), (cx + s, cy)], col, s * .35)

def sc5(t, u, D):                      # kids make shapes; she names it Play-Doh
    tn = EVT['name'] - SC[5]
    for q in range(3):
        k = ease((u - q * 0.6) / 0.6)
        if k > 0: shape(t, q, 190 + q * 200, 1200 + 20 * math.sin(u * 3 + q), 90 * k, DOUGH[(q + 1) % 4])
    t.rr(170, 1340, 640, 1380, 8, (230, 170, 110), 5)
    if u > tn:
        k = ease((u - tn) / 0.6)
        t.rr(230, 880, 590, 1080, 30, (255, 214, 60), 7)
        t.text(410, 985, L['name'], int(80 * k) + 1, (230, 50, 60, 255), 8)
    else: label(t, 400, 760, '?', u / 0.6, (255, 255, 255), 140)

def bowl(t, cx, cy, u, col=(250, 235, 200), fill=0.6):
    t.d.chord(sc([cx - 260, cy - 200, cx + 260, cy + 240]), 0, 180, fill=(190, 195, 210), outline=OUT, width=6 * S)
    t.d.chord(sc([cx - 220, cy - 120 + 80 * (1 - fill), cx + 220, cy + 190]), 0, 180, fill=col)
    a = u * 4
    t.line([(cx, cy - 300), (cx, cy + 40)], (120, 120, 140), 16)
    for q in range(2):
        aa = a + q * math.pi
        t.line([(cx - math.cos(aa) * 150, cy + 60), (cx + math.cos(aa) * 150, cy + 60)], (120, 120, 140), 14)

def sc6(t, u, D):                      # secret recipe: flour, water, salt into a giant mixer
    label(t, 400, 690, L['s1'], u / 0.8, (255, 214, 60), 100)
    bowl(t, 380, 1220, u, fill=min(1, 0.2 + u / D))
    items = [(L['flour'], (250, 250, 245)), (L['water'], (120, 190, 250)), (L['salt'], (235, 235, 240))]
    for q, (nm, c) in enumerate(items):
        tq = 1.0 + q * 1.3
        if u > tq:
            k = ease((u - tq) / 0.8)
            x = 180 + q * 200; y = lerp(880, 1120, k)
            if k < 1: t.ell(x, y, 40, 40, c, 5)
            label(t, x, 860, nm, (u - tq) / 0.6, c, 50)
    if u > 0.3: label(t, 400, 1500, L['secret'], (u - 0.3) / 0.8, (255, 160, 200), 56)

def sc7(t, u, D):                      # colour drops in, rollers knead it smooth
    label(t, 400, 690, L['s2'], u / 0.8, (255, 120, 170), 100)
    k = ease(u / 2.0)
    col = mix((250, 235, 200), DOUGH[0], k)
    blob(t, 380, 1200, 170, col, 0.25 + 0.2 * math.sin(u * 4), 6 * math.sin(u * 7))
    if u < 2.2:
        dy = 880 + ((u * 300) % 300)
        t.ell(380, dy, 22, 30, DOUGH[0], 4)
    for q, x in enumerate((180, 580)):
        t.ell(x, 1200, 60, 60, (170, 175, 190), 5); t.line([(x, 1200), (x + 45 * math.cos(u * 5 + q), 1200 + 45 * math.sin(u * 5 + q))], OUT, 6)

def sc8(t, u, D):                      # extruded into ropes, blades cut equal pieces
    label(t, 400, 690, L['s3'], u / 0.8, (120, 220, 255), 84)
    machine(t, 90, 900, 320, 1200, (240, 140, 60), u, gauge=False)
    belt(t, 300, 660, 1250, u, 90)
    ext = (u * 90) % 70
    t.rr(320, 1150, 660, 1240, 30, DOUGH[0], 5)
    for q in range(6):
        x = 360 + q * 70 - ext
        if x > 330: t.line([(x, 1155), (x, 1235)], dk(DOUGH[0], .7), 4)
    blade(t, 450, 960, 1150, ((u - 0.8) % 0.7) / 0.7 if u > 0.8 else 0)

def tub(t, cx, by, col, lid=0.0, piece=True, s=1.0):
    t.rr(cx - 70 * s, by - 120 * s, cx + 70 * s, by, 14 * s, (250, 250, 245), 5)
    t.rr(cx - 70 * s, by - 120 * s, cx + 70 * s, by - 80 * s, 10 * s, col, 5)
    if lid > 0:
        ly = lerp(by - 260 * s, by - 130 * s, ease(lid))
        t.rr(cx - 78 * s, ly - 30 * s, cx + 78 * s, ly + 10 * s, 10 * s, col, 5)
    elif piece: t.ell(cx, by - 130 * s, 55 * s, 28 * s, col, 4)

def sc9(t, u, D):                      # pieces drop into tubs, lids snap on
    label(t, 400, 690, L['s4'], u / 0.8, (130, 230, 120), 100)
    belt(t, 90, 660, 1400, u, 60)
    ts = EVT['snap'] - SC[9]
    for q in range(4):
        x = 170 + q * 150
        tub(t, x, 1400, DOUGH[q], s=1.0, lid=(u - ts - q * 0.25) / 0.35 if u > ts + q * .25 else 0)
        if u < ts: t.ell(x, lerp(900, 1250, ease((u - q * .3) / .8)), 50, 30, DOUGH[q], 4)

def sc10(t, u, D):                     # the famous smell got a trademark
    tub(t, 380, 1480, DOUGH[0], piece=True, s=2.2)
    for q in range(4):
        ph = (u * .6 + q / 4) % 1
        x = 270 + q * 75; y = 1150 - ph * 220
        t.line([(x, y), (x + 25, y - 35), (x, y - 70), (x + 25, y - 105)], (255, 170, 210, int(255 * (1 - ph))), 12)
    label(t, 400, 720, L['y18'], u / 0.8, (255, 214, 60), 120)
    stamp(t, 400, 900, L['tm'], (u - 1.2) / 1.0, (230, 50, 60), rot=-8)

def sc11(t, u, D):
    follow_card(t, u, lambda t, u: tub(t, 400, 1480, DOUGH[int(u * 1.5) % 4], piece=True, s=2.2))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11]
MATI = [0, 3, 1, 2, 0, 1, 3, 2, 0, 1, 3, 0]
