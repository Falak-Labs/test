# Build 223: "Why does a snow globe snow? #5" (question series, Dec 21 2026 midday run). Run with ../../decoded.py.
# Facts: Erwin Perzy, a Vienna surgical-tool mechanic, tried to make a hospital lamp brighter in 1900 with a water-filled
# glass ball; the white flakes he dropped in looked like falling snow (Smithsonian). Making: a glass globe is blown, a
# tiny village is glued to the base, water and flakes poured in, the globe sealed, shaken.
ANCHORS = {'en': [0, 10, 28, 39, 53, 63, 69, 83, 96, 111, 121],
           'ar': [0, 7, 25, 32, 43, 49, 53, 61, 67, 80, 89]}
EVENTS = {'en': dict(drop='dropped', shake='shake'), 'ar': dict(drop='رمى', shake='تهزها')}
LABELS = {
 'en': dict(hook='WHY SNOW?', y1900='VIENNA 1900', lamp='HOSPITAL LAMP', water='WATER = LIGHT?', flakes='FLAKES!',
            liked='NEW IDEA!', make="HOW IT'S MADE", glass='BLOW GLASS', village='TINY VILLAGE', seal='SEAL IT',
            shake='SHAKE!', part='PART #6 TOMORROW', q='CHOCOLATE CHIPS?'),
 'ar': dict(hook='ليش الثلج؟', y1900='فيينا 1900', lamp='لمبة عمليات', water='الماي يركّز', flakes='ندف!',
            liked='فكرة جديدة!', make='كيف ينصنع', glass='ننفخ الزجاج', village='قرية صغيرة', seal='نقفلها',
            shake='هزّها!', part='الجزء 6 بكرا', q='ليش قطع الشوكولاتة؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
GLASS = (190, 225, 250); WATER = (110, 175, 240)

def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['drop'], tick(0.3)); a.put(SC[3] + 0.2, ding(0.06))
    a.put(SC[7] + 0.4, thud(0.3)); a.put(EVT['shake'], noise(0.4, 0.2, 20)); a.put(SC[10], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def globe(t, cx=460, cy=1170, r=230, water=0.0):
    t.ell(cx, cy, r, r, GLASS, 6)
    if water > 0:
        t.ell(cx, cy + r * (1 - water) * 0.6, r * 0.85, r * 0.85 * water + 4, WATER, 0, False)
    t.rr(cx - 120, cy + r - 20, cx + 120, cy + r + 60, 14, (170, 120, 80), 6)

def flakes(t, cx, cy, r, u, n=18, speed=120, seed=3):
    rnd = random.Random(seed)
    for q in range(n):
        x = cx + (rnd.random() * 2 - 1) * r * 0.8
        y = cy - r * 0.8 + ((rnd.random() * r * 1.6 + u * speed) % (r * 1.6))
        t.ell(x, y, 7, 7, (255, 255, 255), 0, False)

def sc0(t, u, D):                    # hook: the snow already falling in a globe
    globe(t)
    flakes(t, 460, 1170, 230, u, 24, 160, 1)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):                    # Vienna 1900: a lamp in a hospital room
    lab(t, 440, 700, L['y1900'], u / 0.6, (255, 214, 60), 96)
    person(t, 300, 1520, 0.8, shirt=(250, 250, 250), armR=(420, 1120))
    t.line([(420, 1120), (520, 980)], (90, 95, 110), 10)
    t.ell(560, 960, 90, 60, (255, 240, 170), 6)
    burst(t, 560, 960, min(1, u / 1.2), (255, 230, 80), 10, 80, 150)

def sc2(t, u, D):                    # filled with water to focus the light
    lab(t, 440, 700, L['water'], u / 0.6, (120, 200, 255), 90)
    globe(t, water=min(1.0, u / 1.5) * 0.8)

def sc3(t, u, D):                    # dropped in tiny flakes, they look like snow
    lab(t, 440, 700, L['flakes'], u / 0.6, (255, 214, 60), 110)
    globe(t, water=0.8)
    flakes(t, 460, 1170, 230, u, 30, 220, 5)

def sc4(t, u, D):                    # he liked the look
    lab(t, 440, 700, L['liked'], u / 0.6, (255, 214, 60), 100)
    globe(t, water=0.8)
    flakes(t, 460, 1170, 230, u, 24, 60, 9)
    sparkle(t, 700, 960, u, (255, 240, 120), 1.2)

def sc5(t, u, D):                    # how it's made: the glass is blown
    lab(t, 440, 700, L['make'], u / 0.6, (255, 214, 60), 96)
    k = ease(u / 1.4)
    t.ell(460, 1150, 60 + 170 * k, 60 + 170 * k, GLASS, 6)
    t.line([(460, 1420), (460, 1500)], (150, 150, 160), 12)

def sc6(t, u, D):                    # a tiny village glued to the base
    lab(t, 440, 700, L['village'], u / 0.6, (255, 214, 60), 96)
    t.rr(200, 1380, 720, 1450, 20, (170, 120, 80), 6)
    house(t, 330, 1380, 170)
    house(t, 560, 1380, 130)

def sc7(t, u, D):                    # water and flakes in, then sealed
    lab(t, 440, 700, L['seal'], u / 0.6, (255, 214, 60), 100)
    globe(t, water=0.8)
    flakes(t, 460, 1170, 230, 0, 30, 0, 5)
    t.rr(380, 900, 540, 960, 18, (170, 120, 80), 6)

def sc8(t, u, D):                    # shake it, the flakes drift down
    lab(t, 440, 700, L['shake'], u / 0.6, (255, 90, 100), 110)
    globe(t, water=0.8)
    flakes(t, 460, 1170, 230, u, 30, 90, 5)

def sc9(t, u, D):                    # part six: chocolate chips
    lab(t, 440, 700, L['part'], u / 0.6, (255, 214, 60), 84)
    for q in range(10):
        r = random.Random(q)
        t.ell(300 + r.random() * 300, 1100 + r.random() * 280, 26, 20, (120, 70, 40), 4)
    lab(t, 440, 1470, L['q'], (u - 0.6) / 0.6, (255, 255, 255), 74)

def sc10(t, u, D):
    follow_card(t, u)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 0]
