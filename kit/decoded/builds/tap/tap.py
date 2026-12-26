# Build "What if you never turn off a tap? #5" (What-if series, decoded cartoon engine, Dec 26 2026).
# Facts: a running kitchen tap pours out about 9 litres a minute (CCW, "9 litres per minute is used with a running tap");
# NSW's water utility gives 16 litres a minute for a running tap, so the video uses only the lower figure. 9 L x 60 = 540 L
# an hour (three 180-litre baths), 9 x 1,440 = 12,960 L a day ("more than twelve thousand"), and 9 x 10,080 = 90,720 L a week
# ("more than ninety thousand"). The water was treated and pumped to the house first, and the bill is paid for every litre.
# The bath size (about 180 litres) is a round figure, said as "about".
AUTO_FOLLOW = True
NEXT = {'en': 'PART 6 NEXT', 'ar': 'الجزء 6 بكرا'}
# scene 7 (wash, count, turn it off) and scene 8 (the question) are two scenes since the redraw of Dec 26 2026
ANCHORS = {'en': [0, 8, 29, 42, 59, 90, 105, 123, 139],
           'ar': [0, 13, 19, 29, 39, 56, 72, 81, 89]}
EVENTS = {'en': dict(min1='minute', lit='litres', hour='hour.', day='day.', week='week.', bill='bill', twenty='twenty', off='off.'),
          'ar': dict(min1='الدقيقة', lit='لترات', hour='ساعة', day='يوم', week='أسبوع', bill='فاتورتها', twenty='لعشرين', off='أقفل')}
LABELS = {
 'en': dict(q='FOREVER?', min1='ONE MINUTE', lit='9 LITRES!', hour='ONE HOUR!', day='ONE DAY!', week='ONE WEEK!',
            bill='THE BILL!', tip='TURN IT OFF!', would='WOULD YOU?', unit='LITRES'),
 'ar': dict(q='ما تسكّرها؟', min1='دقيقة وحدة', lit='تسع لترات!', hour='ساعة!', day='يوم كامل!', week='أسبوع!',
            bill='الفاتورة!', tip='سكّرها!', would='تتركها؟', unit='لتر'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); RED = (230, 70, 70); CAR = (120, 200, 255); GREEN = (110, 220, 140)
WATER = (90, 170, 255); DARK = (60, 64, 76); CHROME = (200, 205, 215); WHITE = (246, 246, 250); CREAM = (250, 250, 240)
SKIN = (236, 180, 140); SLEEVE = (250, 200, 80)

# ITS OWN PLACE (playbook, "WHAT IF OPENS IN ITS OWN PLACE"): the bathroom at home, and the street outside the house.
# No workshop in any scene. The growth lead redrew the pictures on Dec 26 2026: the first build of this video stood on
# the workshop bench with a small tap. The voice and its words are unchanged.
# THE LOOP: the last picture is the first one (a hand lifts the lever, the water runs, the counter shows 0).
MATS = [0, 1, 2, 3]                         # bathroom by day, bathroom in the evening, the street at dusk, the bill (red)
TILE = [((178, 224, 228), (146, 198, 210)), ((152, 170, 228), (118, 138, 204)), None, ((240, 150, 124), (214, 104, 90))]
def make_bg(kind):
    if kind == 2:                           # outside the house at dusk
        img = Image.new('RGBA', (W * S, H * S), (40, 44, 96, 255)); t = T(img); d = t.d
        for y in range(0, 1300, 6): d.rectangle(sc([0, y, W, y + 6]), fill=mix((34, 40, 96), (240, 156, 124), (y / 1300) ** 2))
        r = random.Random(7)
        for _ in range(46):
            x, y = r.uniform(0, W), r.uniform(120, 760); q = r.choice([2, 3])
            d.ellipse(sc([x - q, y - q, x + q, y + q]), fill=(255, 255, 240, r.randint(110, 230)))
        for cx, w_, h_ in [(40, 230, 300), (960, 250, 270)]:
            t.rr(cx - w_ / 2, 1300 - h_, cx + w_ / 2, 1300, 6, (74, 70, 124), 5, False)
            t.poly([(cx - w_ / 2 - 20, 1300 - h_), (cx, 1300 - h_ - 100), (cx + w_ / 2 + 20, 1300 - h_)], (96, 66, 108), 5)
        d.rectangle(sc([0, 1300, W, H]), fill=(84, 92, 120))
        d.line(sc([0, 1300, W, 1300]), fill=OUT, width=5 * S)
        for k in range(7): d.rectangle(sc([k * 180 + 20, 1560, k * 180 + 110, 1570]), fill=(240, 220, 120))
        return img
    a, b = TILE[kind]                       # the bathroom: tiled wall, towel, counter, cabinet
    img = Image.new('RGBA', (W * S, H * S), a + (255,)); t = T(img); d = t.d
    for y in range(0, 1340, 6): d.rectangle(sc([0, y, W, y + 6]), fill=mix(a, b, y / 1340))
    g = lt(a, .5) + (255,)
    for y in range(60, 1340, 128): d.line(sc([0, y, W, y]), fill=g, width=4 * S)
    for x in range(-30, W, 128): d.line(sc([x, 0, x, 1340]), fill=g, width=4 * S)
    t.rr(850, 470, 1070, 492, 8, CHROME, 4, False); t.rr(880, 486, 1040, 760, 16, (250, 200, 90), 5)
    t.rr(-20, 1335, 1100, 1404, 8, CREAM, 6)
    d.rectangle(sc([0, 1400, W, H]), fill=dk(b, .8) + (255,))
    for x in (50, 560): t.rr(x, 1446, x + 470, 1910, 16, lt(dk(b, .8), .18), 5)
    for x in (476, 604): t.ell(x, 1680, 16, 16, WHITE, 4, False)
    return img

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['min1'], tick(0.2)); a.put(EVT['lit'], tick(0.25))
    a.put(EVT['hour'], thud(0.2)); a.put(EVT['day'], thud(0.25)); a.put(EVT['week'], thud(0.3))
    a.put(EVT['bill'], tick(0.2)); a.put(EVT['twenty'], ding(0.1)); a.put(EVT['off'], tick(0.3)); a.put(SC[8] + 0.4, ding(0.08))

def knob(op):
    a = 0.95 * op
    return 694 + 92 * math.cos(a), 1000 - 92 * math.sin(a)
def faucet(t, op=1.0):
    # a tall tap behind the bowl: column on the right, the spout bends over to the middle; the lever lifts as it opens
    pts = [(670, 1330), (670, 800)] + [(570 + 100 * math.cos(a), 800 - 100 * math.sin(a)) for a in [k * math.pi / 10 for k in range(11)]] + [(470, 852)]
    t.line(pts, OUT, 58); t.line(pts, CHROME, 46)
    t.line([(656, 1300), (656, 820)], lt(CHROME, .6) + (255,), 8)
    t.rr(440, 838, 500, 868, 8, dk(CHROME, .85), 5)
    ex, ey = knob(op)
    t.thick([(690, 1000), (ex, ey)], CHROME, 22); t.ell(ex, ey, 20, 20, RED, 4)
def bowl(t, lvl=1.0):
    t.rr(190, 1195, 750, 1340, 66, WHITE, 6)
    t.ell(470, 1208, 262, 32, (212, 220, 232), 5, False)
    if lvl > 0: t.ell(470, 1213, 226 * lvl, 21 * lvl, WATER, 0, False)
def stream(t, u, op=1.0):
    if op <= 0.02: return
    wd = 14 + 54 * op
    t.rr(470 - wd / 2 - 4, 862, 470 + wd / 2 + 4, 1222, wd / 2, OUT, 0, False)
    t.rr(470 - wd / 2, 862, 470 + wd / 2, 1222, wd / 2, WATER, 0, False)
    for k in range(4):
        y = 880 + (u * 760 + k * 95) % 300
        t.rr(470 - wd * .22, y, 470 - wd * .04, y + 46, 5, lt(WATER, .55), 0, False)
    for k in range(6):                      # the splash in the bowl
        ph = (u * 2.2 + k / 6) % 1; a = -0.5 - 2.1 * k / 5
        x = 470 + math.cos(a) * (40 + 150 * ph) * op; y = 1214 + math.sin(a) * 70 * op * math.sin(ph * math.pi)
        t.ell(x, y, 11 * (1 - ph * .5), 13 * (1 - ph * .5), lt(WATER, .25), 2, False)
def phand(t, op, away=0.0):
    # the hand on the lever (for scale: this is a close-up); away 0..1 slides it out to the lower right
    if away >= 1: return
    ex, ey = knob(op)
    hand(t, ex + 12 + 440 * away, ey + 14 + 560 * away, SLEEVE)
def wash(t, u):
    # two hands rub under the stream; the arms come in from the left
    w = 16 * math.sin(u * 11)
    for dy, ph in ((0, 1), (58, -1)):
        hx, hy = 400 + w * ph, 1030 + dy
        t.rr(-40, hy - 34, hx - 70, hy + 34, 20, SLEEVE, 5)
        t.rr(hx - 86, hy - 40, hx - 56, hy + 40, 10, WHITE, 4, False)
        t.rr(hx - 60, hy - 36, hx + 70, hy + 36, 34, SKIN, 5)
        for k in (-1, 0, 1): t.line([(hx + 30, hy + k * 17), (hx + 62, hy + k * 17)], dk(SKIN, .8) + (255,), 4)
        t.ell(hx - 8, hy - 36, 24, 15, SKIN, 4, False)
    for k in range(6):                      # soap
        ph = (u * .9 + k / 6) % 1
        t.ell(330 + 30 * k + 14 * math.sin(k * 2.1), 990 - 80 * ph, 14 - 7 * ph, 14 - 7 * ph, (255, 255, 255, int(235 * (1 - ph))), 3, False)
def tub(t, cx, y0, f):
    # a bathtub from the side, cut open: f = how full
    t.rr(cx - 170, y0 + 8, cx + 170, y0 + 128, 58, WHITE, 6)
    if f > 0:
        h = 96 * f
        t.rr(cx - 150, y0 + 116 - h, cx + 150, y0 + 116, min(46, h / 2 + 4), WATER, 0, False)
    t.rr(cx - 188, y0, cx + 188, y0 + 22, 11, WHITE, 5)
    for fx in (cx - 120, cx + 120): t.rr(fx - 14, y0 + 124, fx + 14, y0 + 152, 6, CHROME, 4, False)
def counter(t, n, hot=False):
    # the litre counter of the house: what has gone down the drain so far
    t.rr(130, 640, 400, 806, 24, (34, 38, 56), 6)
    t.text(265, 684, L['unit'], 36, (235, 238, 245, 255), 3)
    txt = f'{int(n):,}'
    size = 96 if len(txt) <= 3 else 78 if len(txt) <= 5 else 66
    t.text(265, 760, txt, size, ((255, 120, 110) if hot else (150, 255, 180)) + (255,), 4, font=F_EN)
def clock(t, turn):
    # one turn of the red hand = one minute
    cx, cy, r = 265, 990, 92
    t.ell(cx, cy, r, r, WHITE, 6)
    for k in range(12):
        a = k * math.pi / 6
        t.line([(cx + math.cos(a) * (r - 22), cy + math.sin(a) * (r - 22)), (cx + math.cos(a) * (r - 10), cy + math.sin(a) * (r - 10))], OUT + (255,), 6)
    a = turn * 2 * math.pi - math.pi / 2
    t.d.pieslice(sc([cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26]), -90, -90 + 360 * min(1.0, turn), fill=lt(WATER, .45) + (255,))
    t.line([(cx, cy), (cx + math.cos(a) * (r - 26), cy + math.sin(a) * (r - 26))], RED + (255,), 10)
    t.ell(cx, cy, 10, 10, OUT, 0, False)
def roll(a, b, u, D, part=0.75):
    return a + (b - a) * ease(min(1.0, max(0.0, u) / max(0.1, D * part)))

def sc0(t, u, D):                    # hook: a hand opens the tap all the way and leaves; the litre counter starts
    lab(t, 440, 420, L['q'], u / 0.6, YEL, 120)
    op = 0.62 + 0.38 * ease(min(1.0, u / 0.35))
    faucet(t, op); bowl(t); stream(t, u, op)
    counter(t, roll(0, 4, u, D, 1.0)); clock(t, 0.45 * min(1.0, u / D))
    phand(t, op, ease(max(0.0, min(1.0, (u - 0.6) / 0.55))))
def sc1(t, u, D):                    # the first minute: nothing seems to happen, the water just runs away
    lab(t, 440, 420, L['min1'], u / 0.6, YEL, 104)
    faucet(t, 1.0); bowl(t); stream(t, u, 1.0)
    counter(t, roll(4, 9, u, D, 0.9)); clock(t, 0.45 + 0.55 * min(1.0, u / (D * 0.9)))
def sc2(t, u, D):                    # more than nine litres every minute: nine one-litre bottles fill one after another
    lab(t, 440, 420, L['lit'], u / 0.6, CAR, 104)
    for k in range(9):
        cx, top = 270 + (k % 3) * 200, 640 + (k // 3) * 215
        f = max(0.0, min(1.0, u / max(0.1, D * 0.8) * 9 - k))
        t.rr(cx - 58, top + 34, cx + 58, top + 190, 24, (226, 240, 250), 5)
        if f > 0: t.rr(cx - 50, top + 182 - 136 * f, cx + 50, top + 182, 16, WATER, 0, False)
        t.rr(cx - 24, top + 4, cx + 24, top + 44, 8, (226, 240, 250), 5); t.rr(cx - 28, top - 12, cx + 28, top + 12, 6, (60, 110, 220), 4)
def sc3(t, u, D):                    # one hour: about 540 litres, three bathtubs fill, one after another
    lab(t, 440, 420, L['hour'], u / 0.6, YEL, 104)
    for k in range(3):
        f = max(0.0, min(1.0, u / max(0.1, D * 0.8) * 3 - k))
        tub(t, 590, 1190 - k * 172, f)
        if 0 < f < 1:
            for q in range(3):
                ph = (u * 2 + q / 3) % 1
                t.ell(500 + q * 90, 1190 - k * 172 - 14 - 46 * math.sin(ph * math.pi), 8, 11, lt(WATER, .2), 2, False)
    counter(t, roll(9, 540, u, D)); clock(t, min(1.0, u / max(0.1, D * 0.8)))
def sc4(t, u, D):                    # one whole day: 12,960 litres leave the house and go straight down the drain
    lab(t, 440, 420, L['day'], u / 0.6, YEL, 104)
    house(t, 470, 1300, 440, u=u)
    t.rr(676, 1176, 770, 1214, 8, CHROME, 5)                       # the waste pipe
    t.rr(738, 1210, 766, 1332, 8, WATER, 0, False)
    for k in range(3):
        y = 1214 + (u * 240 + k * 38) % 104
        t.ell(752, y, 8, 11, lt(WATER, .5), 0, False)
    t.rr(660, 1318, 846, 1364, 12, DARK, 5)                        # the street drain
    for x in range(682, 836, 24): t.line([(x, 1329), (x, 1353)], (20, 22, 30, 255), 8)
    counter(t, roll(540, 12960, u, D))
def sc5(t, u, D):                    # one week: seven days, 90,720 litres
    lab(t, 440, 420, L['week'], u / 0.6, YEL, 104)
    calendar(t, 600, 960, '7', 1.0)
    for k in range(7):
        x = 150 + k * 92; on = u / max(0.1, D * 0.8) * 7 > k
        t.rr(x, 1180, x + 78, 1270, 12, WATER if on else (226, 232, 240), 5)
        if on: t.ell(x + 39, 1228, 13, 17, WHITE, 3, False)
    counter(t, roll(12960, 90720, u, D), hot=True)
def sc6(t, u, D):                    # the crazy part: the bill for water nobody drank
    lab(t, 440, 420, L['bill'], u / 0.6, RED, 104)
    t.rr(450, 820, 760, 1290, 20, CREAM, 6)
    t.ell(605, 890, 24, 30, WATER, 4, False)
    for k, y in enumerate((960, 1010, 1060)): t.line([(490, y), (720 - 40 * (k % 2), y)], DARK + (255,), 9)
    t.rr(480, 1130, 730, 1250, 16, RED, 5)
    t.text(605, 1196, '$$$', 76, (255, 255, 255, 255), 5, font=F_EN)
    for k in range(3):
        ph = (u * 0.5 + k / 3) % 1
        money(t, 265, 900 + ph * 380, '$', 1)
    counter(t, 90720, hot=True)
def sc7(t, u, D):                    # the tip: wash, count to twenty, turn it off
    lab(t, 440, 420, L['tip'], u / 0.6, GREEN, 104)
    toff, t20 = EVT['off'] - SC[7], EVT['twenty'] - SC[7]
    op = 1.0 if u < toff else max(0.0, 1.0 - (u - toff) / 0.3)
    faucet(t, op); bowl(t, 1.0 if op > 0 else 0.6); stream(t, u, op)
    wash(t, u)
    if u >= t20:
        k = ease(min(1.0, (u - t20) / 0.25))
        t.text(265, 900, '20', int(150 * (0.6 + 0.4 * k)), YEL + (255,), 10, font=F_EN)
    phand(t, op, 1 - ease(max(0.0, min(1.0, (u - (toff - 0.45)) / 0.4))))
def sc8(t, u, D):                    # the question: the same hand lifts the lever again. This is the first picture: the loop
    lab(t, 440, 420, L['would'], u / 0.6, YEL, 104)
    ton = 0.4
    op = 0.0 if u < ton else 0.62 * min(1.0, (u - ton) / max(0.3, D - ton - 0.05))
    faucet(t, op); bowl(t, 0.6 + 0.4 * min(1.0, op * 3)); stream(t, u, op)
    if u < ton: counter(t, 90720, hot=True)
    else: counter(t, 0)
    clock(t, 0.0)
    phand(t, op, 0.0)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8]
MATI = [0, 0, 0, 1, 2, 1, 3, 0, 0]
