# Build 225: "Why does gift wrap come in long rolls? #7" (question series, decoded cartoon engine, Dec 22 2026 midday run).
# Run with ../../decoded.py. EN 44.9 s, AR 47.2 s before the speed-up. Facts: Hallmark / KCUR story of 1917 Kansas City
# (the card shop ran out of tissue paper; the owner sold envelope-lining paper instead; the story says it sold out).
ANCHORS = {'en': [0, 8, 18, 34, 52, 62, 78, 84, 101, 115, 126],
           'ar': [0, 7, 14, 26, 39, 45, 58, 67, 74, 83, 91]}
EVENTS = {'en': dict(roll='printed', cut='cut', tube='rolled'), 'ar': dict(roll='أسطوانات', cut='ينقطع', tube='أنبوب،')}
LABELS = {
 'en': dict(hook='WHY ROLLS?', never='NOT MEANT!', y1917='1917', ran='OUT OF PAPER!', sold='SOLD IT!', make="HOW IT'S MADE",
            print_='1  PRINT', cut='2  CUT', roll='3  ROLL', fast='FAST!', part='PART #8 TOMORROW', q='WHY SLINKY?'),
 'ar': dict(hook='ليش لفافات؟', never='ما كانت تُباع!', y1917='1917', ran='خلص الورق!', sold='باعها!', make='كيف تنصنع',
            print_='1  اطبع', cut='2  قطّع', roll='3  لُفّ', fast='بسرعة!', part='الجزء 8 بكرا', q='ليش السلينكي؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
PAPER = (240, 200, 90); ROLL = (200, 60, 70); TUBE = (150, 110, 70); CARD = (250, 245, 235)

def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['roll'], tick(0.3)); a.put(EVT['cut'], thud(0.3)); a.put(EVT['tube'], tick(0.3))
    a.put(SC[7] + 0.3, thud(0.25)); a.put(SC[9] + 0.5, ding(0.08)); a.put(SC[10], ding(0.1))

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)

def roll(t, cx, cy, w, h, u=1.0):
    t.rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30, PAPER, 6)
    t.ell(cx - w / 2, cy, 40, h / 2, ROLL, 5)
    if u > 0.3:
        for q in range(1, 4): t.line([(cx - w / 2 + q * w / 4, cy - h / 2 + 12), (cx - w / 2 + q * w / 4, cy + h / 2 - 12)], ROLL, 4)

def sc0(t, u, D):                    # hook: a fat roll of paper, already in motion
    roll(t, 460, 1200, 380, 300)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):                    # never meant to be sold that way
    lab(t, 440, 700, L['never'], u / 0.6, (255, 120, 90), 100)
    for i in range(3): t.rr(230 + i * 220, 1160, 400 + i * 220, 1320, 14, CARD, 5)

def sc2(t, u, D):                    # 1917, the card shop
    lab(t, 440, 700, L['y1917'], u / 0.6, (255, 214, 60), 110)
    house(t, 460, 1480, 380, (250, 225, 190), (200, 80, 70))
    calendar(t, 460, 1050, '1917', min(1, u / 0.8))

def sc3(t, u, D):                    # ran out, sold the envelope paper instead
    lab(t, 440, 700, L['ran'], u / 0.6, (255, 120, 90), 88)
    roll(t, 460, 1220, 320, 240)
    if u > 0.8: stamp(t, 460, 1480, L['sold'][:4], (u - 0.8) / 0.6, (230, 60, 60), -6)

def sc4(t, u, D):                    # how it is made
    lab(t, 440, 700, L['make'], u / 0.6, (255, 214, 60), 96)
    roll(t, 460, 1230, 340, 260)

def sc5(t, u, D):                    # plain paper through colour rollers
    lab(t, 440, 700, L['print_'], u / 0.6, (255, 214, 60), 96)
    gear(t, 300, 1200, 150, u * 3.0, (190, 200, 220), 12)
    gear(t, 620, 1200, 150, -u * 3.0, (190, 200, 220), 12)
    t.rr(120, 1330, 960 - 300, 1400, 14, PAPER, 5)

def sc6(t, u, D):                    # dried, then cut into long sheets
    lab(t, 440, 700, L['cut'], u / 0.6, (255, 214, 60), 96)
    for i in range(4):
        t.rr(200 + i * 120, 1140, 280 + i * 120, 1300, 10, CARD, 4)
    blade(t, 460, 1080, 1340, ease(min(1, u / 1.0)), 60)

def sc7(t, u, D):                    # rolled onto a tube
    lab(t, 440, 700, L['roll'], u / 0.6, (255, 214, 60), 96)
    t.rr(260, 1200, 660, 1260, 16, CARD, 5)
    t.ell(260 + 400 * ease(min(1, u / 1.2)), 1230, 90, 60, TUBE, 5)

def sc8(t, u, D):                    # the long roll is just a fast way
    lab(t, 440, 700, L['fast'], u / 0.6, (255, 214, 60), 110)
    roll(t, 460, 1220, 380, 300)

def sc9(t, u, D):                    # part eight teaser
    lab(t, 440, 700, L['part'], u / 0.6, (255, 214, 60), 80)
    t.rr(220, 1120, 680, 1280, 40, (240, 210, 240), 6)
    lab(t, 440, 1470, L['q'], (u - 0.6) / 0.6, (255, 255, 255), 74)

def sc10(t, u, D):
    follow_card(t, u)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 0]
