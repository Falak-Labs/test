# Build 222: "Why don't toothpaste stripes mix? #4" (question series, Dec 21 2026 midday run). Run with ../../decoded.py.
# Facts: the white paste, the blue gel and the red gel are mixed in separate tanks, pumped into one filling nozzle with
# separate lanes; the paste is thick and sticky so the colours barely flow into each other; the tube is filled and sealed.
# ANCHORS are word indexes of the script's sentence starts (see the aligned words.json).
ANCHORS = {'en': [0, 13, 17, 35, 46, 61, 72, 92, 111, 124, 133],
           'ar': [0, 14, 18, 29, 37, 52, 60, 74, 86, 96, 103]}
EVENTS = {'en': dict(squeeze='squeeze,', seal='sealed'), 'ar': dict(squeeze='تضغط', seal='ويتقفل')}
LABELS = {
 'en': dict(hook='WHY NO MIX?', make="HOW IT'S MADE", mix='1  MIX', pump='2  PUMP', lanes='3 LANES', side='SIDE BY SIDE',
            thick='THICK!', seal='4  SEAL', squeeze='SQUEEZE!', part='PART #5 TOMORROW', q='SNOW GLOBE?'),
 'ar': dict(hook='ليش ما تختلط؟', make='كيف ينصنع', mix='1  خلط', pump='2  مضخة', lanes='3  خطوط', side='جنب بعض',
            thick='ثقيل!', seal='4  قفل', squeeze='اضغط!', part='الجزء 5 بكرا', q='ليش تثلج؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
WHITE = (246, 246, 240); BLUE = (70, 130, 230); RED = (230, 60, 70); TUBE = (206, 210, 222)

def sfx(a):
    a.put(0.1, ding(0.08)); a.put(SC[1] + 0.2, tick(0.3)); a.put(SC[2] + 0.2, tick(0.3)); a.put(SC[3] + 0.2, tick(0.3))
    a.put(EVT['squeeze'], thud(0.4)); a.put(EVT['seal'], thud(0.3)); a.put(SC[8] + 0.6, ding(0.08)); a.put(SC[10], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def stripes(t, x0, x1, y, k, w=44):
    """Three lanes side by side (white, blue, red), growing from x0 to x1 with k in 0..1."""
    for i, c in enumerate((WHITE, BLUE, RED)):
        yy = y + i * w
        t.rr(x0, yy, x0 + (x1 - x0) * k, yy + w - 6, 14, c, 5)

def tank(t, x, y0, y1, col, w=190):
    t.rr(x, y0, x + w, y1, 40, TUBE, 6)
    t.rr(x + 14, y0 + 150, x + w - 14, y1 - 14, 26, col, 4)

def sc0(t, u, D):                    # hook: the stripes already coming out of a squeezed tube
    t.rr(120, 1040, 380, 1440, 44, TUBE, 6)
    t.rr(200, 960, 300, 1050, 14, TUBE, 6)
    stripes(t, 300, 780, 1150, ease(u / 1.2), 46)
    lab(t, 440, 720, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):                    # how it's made: three separate tanks
    lab(t, 440, 700, L['make'], u / 0.6, (255, 214, 60), 90)
    for i, c in enumerate((WHITE, BLUE, RED)):
        tank(t, 130 + i * 240, 920, 1420, c)

def sc2(t, u, D):                    # mixed, one tank at a time
    lab(t, 440, 700, L['mix'], u / 0.6, (255, 214, 60), 96)
    t.rr(300, 1000, 620, 1420, 40, (150, 160, 190), 6)
    gear(t, 460, 1190, 150, u * 3.0, (190, 200, 220), 12)
    t.rr(322, 1280, 598, 1400, 26, BLUE, 4)

def sc3(t, u, D):                    # each tank has its own pump
    lab(t, 440, 700, L['pump'], u / 0.6, (255, 214, 60), 96)
    for i, c in enumerate((WHITE, BLUE, RED)):
        x = 150 + i * 250
        t.rr(x, 1100, x + 150, 1300, 16, c, 5)
        pist = 40 * math.sin(u * 4 + i)
        t.rr(x + 60, 980 + pist, x + 90, 1100, 8, (120, 125, 140), 4)
        arrow(t, x + 75, 1330, x + 75, 1420, (255, 255, 255), 10)

def sc4(t, u, D):                    # one nozzle with three lanes
    lab(t, 440, 700, L['lanes'], u / 0.6, (255, 214, 60), 110)
    t.poly([(300, 880), (620, 880), (540, 1020), (380, 1020)], (200, 205, 215), 6)
    k = ease(u / 1.2)
    for i, c in enumerate((WHITE, BLUE, RED)):
        x = 360 + i * 60
        t.rr(x, 1020, x + 34, 1020 + 360 * k, 10, c, 4)

def sc5(t, u, D):                    # side by side, not mixed
    lab(t, 440, 700, L['side'], u / 0.6, (255, 214, 60), 100)
    k = ease(u / 1.0)
    for i, c in enumerate((WHITE, BLUE, RED)):
        x = 170 + i * 200
        t.rr(x, 1000, x + 180, 1000 + 400 * k, 16, c, 5)

def sc6(t, u, D):                    # thick and sticky, they barely flow
    lab(t, 440, 700, L['thick'], u / 0.6, (255, 120, 90), 110)
    t.ell(330, 1200, 150, 100, WHITE, 6)
    t.ell(560, 1200, 150, 100, BLUE, 6)
    t.line([(440, 1100), (440, 1300)], (255, 255, 255, 180), 4)

def sc7(t, u, D):                    # filled from the bottom, sealed at the top
    lab(t, 440, 700, L['seal'], u / 0.6, (255, 214, 60), 96)
    t.rr(170, 1000, 710, 1420, 40, TUBE, 6)
    for q in range(6):
        x = 220 + q * 80
        t.line([(x, 1010), (x, 1410)], (150, 155, 170), 6)
    t.rr(260, 1200, 620, 1240, 10, (250, 250, 250), 4)

def sc8(t, u, D):                    # squeeze: the three lanes come out together on the brush
    tr = EVT['squeeze'] - SC[8]
    lab(t, 440, 700, L['squeeze'], u / 0.6, (255, 90, 100), 110)
    t.rr(120, 1040, 420, 1440, 44, TUBE, 6)
    p = ease(max(0, u - tr * 0.5) / 1.5)
    stripes(t, 420, 420 + 300 * p, 1180, 1.0, 40)
    t.rr(700, 1130, 830, 1200, 22, (70, 150, 220), 5)
    t.rr(820, 1140, 900, 1190, 14, (230, 230, 235), 5)

def sc9(t, u, D):                    # part five: the snow globe is next
    lab(t, 440, 700, L['part'], u / 0.6, (255, 214, 60), 74)
    t.ell(460, 1200, 160, 160, (200, 230, 255), 6)
    for q in range(12):
        r = random.Random(q)
        t.ell(340 + r.random() * 240, 1080 + r.random() * 240, 5, 5, (255, 255, 255), 0, False)
    lab(t, 440, 1470, L['q'], (u - 0.6) / 0.6, (255, 255, 255), 74)

def sc10(t, u, D):
    follow_card(t, u)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 0]
