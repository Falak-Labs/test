# Build 224: "Why do chocolate chips keep their shape? #6" (question series, Dec 21 2026 midday run). Run with ../../decoded.py.
# Facts: in 1938 Ruth Wakefield ran the Toll House Inn in Massachusetts; she chopped a chocolate bar into the dough and the
# story says she expected it to melt; the chunks kept their shape; the recipe went to Nestle for a lifetime supply of
# chocolate (the story says so). Making: cream butter and sugar, add eggs and flour, fold in the chopped chocolate, scoop, bake.
ANCHORS = {'en': [0, 18, 29, 47, 58, 64, 78, 91, 109, 126, 137],
           'ar': [0, 14, 24, 35, 43, 46, 57, 69, 78, 89, 99]}
EVENTS = {'en': dict(chop='chopped', melt='melt.'), 'ar': dict(chop='قصّت', melt='ذاب')}
LABELS = {
 'en': dict(hook='WHY CHIPS?', y1938='1938', chop='CHOP IT IN!', melt="DIDN'T MELT!", make="HOW IT'S MADE",
            cream='1  CREAM', fold='2  FOLD IN', bake='3  BAKE', nestle='NESTLE!', part='PART #7 TOMORROW', q='GIFT WRAP?'),
 'ar': dict(hook='ليش ما تذوب؟', y1938='1938', chop='قصّيها!', melt='ما ذابت!', make='كيف تنصنع',
            cream='1  خفق', fold='2  قلب', bake='3  خبز', nestle='نستله!', part='الجزء 7 بكرا', q='ورق الهدايا؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
DOUGH = (226, 178, 110); CHOC = (100, 56, 34); BAR = (110, 64, 40)

def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['chop'], thud(0.35)); a.put(EVT['melt'], tick(0.35)); a.put(SC[5] + 0.2, ding(0.06))
    a.put(SC[7] + 0.3, thud(0.25)); a.put(SC[8] + 0.6, ding(0.08)); a.put(SC[10], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def chips(t, cx, cy, spread, n=12, seed=2, size=26):
    rnd = random.Random(seed)
    for q in range(n):
        t.ell(cx + (rnd.random() * 2 - 1) * spread, cy + (rnd.random() * 2 - 1) * spread * 0.6, size, size * 0.8, CHOC, 4)

def dough(t, cx, cy, w, h):
    t.ell(cx, cy, w, h, DOUGH, 6)

def sc0(t, u, D):                    # hook: a cookie with the chunks already in it
    dough(t, 460, 1200, 300, 230)
    chips(t, 460, 1200, 220, 14, 2, 26)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):                    # 1938: Toll House Inn
    lab(t, 440, 700, L['y1938'], u / 0.6, (255, 214, 60), 110)
    house(t, 460, 1480, 380, (250, 225, 190), (200, 80, 70))
    calendar(t, 460, 1050, '1938', min(1, u / 0.8))

def sc2(t, u, D):                    # chopping a chocolate bar
    lab(t, 440, 700, L['chop'], u / 0.6, (255, 214, 60), 96)
    t.rr(260, 1100, 640, 1320, 22, BAR, 6)
    for q in range(1, 6): t.line([(260 + q * 76, 1110), (260 + q * 76, 1310)], (160, 100, 70), 4)
    blade(t, 450, 880, 1100, ease(min(1, u / 1.0)), 60)

def sc3(t, u, D):                    # it didn't melt: the chunks kept their shape
    lab(t, 440, 700, L['melt'], u / 0.6, (255, 120, 90), 96)
    dough(t, 460, 1200, 300, 230)
    chips(t, 460, 1200, 220, 14, 2, 26)
    if u > 0.8: stamp(t, 460, 1500, 'OK!', (u - 0.8) / 0.6, (230, 60, 60), -6)

def sc4(t, u, D):                    # how it's made
    lab(t, 440, 700, L['make'], u / 0.6, (255, 214, 60), 96)
    t.ell(460, 1230, 300, 150, (240, 240, 235), 6)
    t.ell(460, 1190, 250, 110, (250, 225, 160), 4, False)

def sc5(t, u, D):                    # creamed in a mixer
    lab(t, 440, 700, L['cream'], u / 0.6, (255, 214, 60), 96)
    gear(t, 460, 1200, 170, u * 3.0, (190, 200, 220), 12)
    t.rr(380, 1330, 540, 1420, 20, (150, 160, 190), 5)

def sc6(t, u, D):                    # chocolate folded through the dough
    lab(t, 440, 700, L['fold'], u / 0.6, (255, 214, 60), 96)
    dough(t, 460, 1200, 320, 240)
    chips(t, 460, 1200, 240, 16, 7, 24)

def sc7(t, u, D):                    # scooped into balls, baked until golden
    lab(t, 440, 700, L['bake'], u / 0.6, (255, 214, 60), 96)
    for i in range(3):
        dough(t, 220 + i * 240, 1260, 105, 90)
    chips(t, 220, 1260, 60, 4, 1, 14)
    for i in range(3): t.ell(220 + i * 240, 1260, 40 * ease(u / 1.4), 30 * ease(u / 1.4), (210, 140, 70), 0, False)

def sc8(t, u, D):                    # the story: the recipe went to Nestle
    lab(t, 440, 700, L['nestle'], u / 0.6, (255, 214, 60), 110)
    money(t, 460, 1220, 'LIFETIME', min(1, u / 0.8), (120, 200, 110))

def sc9(t, u, D):                    # part seven: gift wrap rolls
    lab(t, 440, 700, L['part'], u / 0.6, (255, 214, 60), 80)
    t.rr(220, 1120, 680, 1280, 40, (240, 210, 240), 6)
    t.ell(220, 1200, 40, 80, (200, 150, 220), 5)
    lab(t, 440, 1470, L['q'], (u - 0.6) / 0.6, (255, 255, 255), 74)

def sc10(t, u, D):
    follow_card(t, u)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 0]
