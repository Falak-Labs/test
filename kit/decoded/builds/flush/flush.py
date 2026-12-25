# Build "What if the whole city flushes the toilet at the same second? #4" (What-if series, decoded cartoon engine, Dec 25 2026).
# Facts (our own reasoning from the public sources the series uses): a flush draws water from the supply and every tank refills,
# so the pressure in the mains drops. Water towers push water up the buildings by height, so the top floors lose pressure first.
# Sewers and treatment plants are sized for the morning and evening peaks (Live Science, NBC, HowStuffWorks on simultaneous flushes).
# The video says the weak top-floor shower and the pressure drop, not a flood.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 5 NEXT', 'ar': 'الجزء 5 بكرا'}
ANCHORS = {'en': [0, 12, 30, 56, 70, 83, 94, 105],
           'ar': [0, 12, 24, 41, 51, 59, 66, 72]}
EVENTS = {'en': dict(tank='tank', towers='towers', sewer='sewer', full='full', twist='twist:', cold='cold', would='Would'),
          'ar': dict(tank='خزّان', towers='الأسطح', sewer='مواسير', full='بأقصى', twist='المفاجأة؟', cold='الخطر', would='تجرّب؟')}
LABELS = {
 'en': dict(all='ALL AT ONCE?', tank='TANKS REFILL!', press='PRESSURE DROP!', sewer='PIPES FILL!', full='FULL POWER!',
            twist='BUILT FOR IT!', cold='COLD SHOWER!', would='WOULD YOU?'),
 'ar': dict(all='كلهم مرّة؟', tank='تتعبّى!', press='الضغط ينزل!', sewer='تمتلي!', full='بأقصى قوّة!',
            twist='مصمّم لهذا!', cold='دش بارد!', would='تجرّب؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70, 255); CAR = (120, 200, 255); WATER = (90, 170, 255)
DARK = (60, 64, 76)
MATS = [0, 1]                               # 0 = neighbours' windows lit, 1 = blackout
LAB_Y = 420

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    # The label above the captions is pinned to the finished picture (engine: slabel), inside the phone safe area.
    # cx, cy, rot and maxw are not used any more: a label drawn at LAB_Y rode the camera above y 220.
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, thud(0.3)); a.put(EVT['tank'], tick(0.2)); a.put(EVT['towers'], tick(0.2))
    a.put(EVT['sewer'], thud(0.2)); a.put(EVT['full'], tick(0.2)); a.put(EVT['twist'], ding(0.1))
    a.put(EVT['cold'], thud(0.25)); a.put(EVT['would'], ding(0.08))
    a.put(SC[-2], ding(0.08))

def make_bg(kind):
    # night city street, the same drawn sky as the Christmas-lights build (its own make_bg)
    img = Image.new('RGBA', (W * S, H * S), (20, 24, 60, 255)); t = T(img); d = t.d
    for y in range(0, 1560, 6): d.rectangle(sc([0, y, W, y + 6]), fill=mix((14, 18, 52), (70, 52, 120), y / 1560))
    r = random.Random(11)
    for _ in range(70):
        x, y = r.uniform(0, W), r.uniform(150, 1000); s = r.choice([2, 2, 3])
        d.ellipse(sc([x - s, y - s, x + s, y + s]), fill=(255, 255, 240, r.randint(120, 255)))
    for cx, w_, h_, c in [(60, 240, 420, (44, 40, 80)), (960, 280, 380, (48, 44, 88)), (-60, 200, 300, (36, 34, 70))]:
        x0, x1 = cx - w_ / 2, cx + w_ / 2; by = 1500
        t.rr(x0, by - h_, x1, by, 4, c, 5, False)
        for wy in (by - h_ * .85, by - h_ * .6, by - h_ * .35):
            for wx in (x0 + w_ * .2, x0 + w_ * .6):
                win = (255, 210, 110) if kind == 0 else (30, 30, 50)
                t.rr(wx, wy, wx + w_ * .2, wy + 60, 4, win, 4, False)
    d.rectangle(sc([0, 1500, W, H]), fill=(222, 232, 250))
    d.line(sc([0, 1500, W, 1500]), fill=OUT, width=5 * S)
    t.rr(-20, 1640, 1100, 1700, 6, (90, 96, 120), 0, False)
    for k in range(8): d.rectangle(sc([k * 160, 1666, k * 160 + 80, 1674]), fill=(240, 220, 120))
    return img

def tower_block(t, cx, by, w, h, kind):
    # a tall block with lit windows, the danger in frame 1
    t.rr(cx - w / 2, by - h, cx + w / 2, by, 16, (70, 80, 120), 6)
    for row in range(int(h // 110)):
        for col in range(2):
            wx = cx - w / 2 + 40 + col * (w / 2 - 20)
            wy = by - h + 40 + row * 110
            t.rr(wx, wy, wx + 90, wy + 60, 6, (255, 210, 110) if kind == 0 else (30, 30, 50), 4)

def sc0(t, u, D):                    # hook: a whole city, every bathroom window lit, water starts to move
    lab(t, 440, LAB_Y, L['all'], u / 0.6, YEL, 104)
    tower_block(t, 440, 1500, 520, 900, 0)
    for k in range(6):
        y = 620 + (u * 400 + k * 120) % 300
        t.ell(300 + k * 60, y, 10, 14, WATER, 2)
def sc1(t, u, D):                    # every tank refills at once: small houses, the water rings
    lab(t, 440, LAB_Y, L['tank'], u / 0.6, YEL, 100)
    for k in range(4):
        x = 150 + k * 200
        house(t, x, 1440, 180, wall=(250, 225, 190), roof=(200, 80, 70), u=u)
        t.ell(x, 1260, 40 + (u * 60) % 60, 14 + (u * 10) % 10, WATER, 4)
def sc2(t, u, D):                    # the pressure drops: the water tower cannot push it up
    lab(t, 440, LAB_Y, L['press'], u / 0.6, YEL, 100)
    t.rr(240, 1100, 640, 1180, 10, STEEL, 6)
    t.rr(300, 900, 580, 1100, 30, (200, 205, 215), 6)
    t.line([(330, 1180), (250, 1440)], STEEL, 14); t.line([(550, 1180), (630, 1440)], STEEL, 14)
    arrow(t, 720, 960, 720, 1180, RED, 18)
def sc3(t, u, D):                    # the sewer pipe fills fast
    lab(t, 440, LAB_Y, L['sewer'], u / 0.6, YEL, 110)
    t.rr(60, 1180, 1020, 1340, 60, (110, 116, 130), 6)
    t.rr(80, 1200, 80 + 920 * min(1.0, u * 0.9), 1320, 50, WATER, 0, False)
def sc4(t, u, D):                    # the pumping station works at full power
    lab(t, 440, LAB_Y, L['full'], u / 0.6, YEL, 104)
    machine(t, 200, 1000, 680, 1440, (110, 116, 150), u, lights=4, gauge=True)
def sc5(t, u, D):                    # the system is built for the peak hours
    lab(t, 440, LAB_Y, L['twist'], u / 0.6, YEL, 100)
    t.ell(440, 1080, 230, 230, (250, 250, 245), 8)
    t.line([(440, 1080), (440, 900)], DARK + (255,), 12)
    t.line([(440, 1080), (560, 1080)], DARK + (255,), 12)
    t.line([(300, 1080), (330 + 40 * u, 1150)], (120, 200, 110, 255), 18)
def sc6(t, u, D):                    # the real trouble: the top floor shower goes cold
    lab(t, 440, LAB_Y, L['cold'], u / 0.6, (120, 200, 255), 104)
    t.rr(240, 760, 640, 1100, 30, (70, 80, 120), 6)
    t.rr(340, 860, 540, 1000, 10, (30, 30, 50), 4)
    kid(t, 440, 1440, (250, 200, 80), s=0.66)
    for k in range(5):
        y = 1010 + (u * 300 + k * 90) % 320
        t.ell(440 - 60 + k * 30, y, 9, 13, WATER, 2)
def sc7(t, u, D):                    # payoff: would you still try it? back to the city of frame 1
    lab(t, 440, LAB_Y, L['would'], u / 0.6, YEL, 104)
    tower_block(t, 440, 1500, 520, 900, 0)
    kid(t, 460, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 0, 0, 0, 0, 0, 1, 0]
