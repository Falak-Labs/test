# Build "Why does a paper bag have a flat bottom? #10" (question series, decoded cartoon engine, Dec 23 2026 midday run).
# Facts: Margaret Knight, a factory worker, built the machine that folds the flat bottom of a paper bag (patent 1871).
# Early paper bags had a pointed, envelope-style bottom and tipped over. Sources: Smithsonian, Lemelson-MIT, MoMA.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 11 NEXT', 'ar': 'الجزء 11 بكرا'}
ANCHORS = {'en': [0, 9, 17, 35, 61, 78],
           'ar': [0, 6, 17, 33, 48, 59]}
EVENTS = {'en': dict(fold='folds', tip='tipped', stand='stand'),
          'ar': dict(fold='تطوي', tip='فتطيح', stand='يوقف')}
LABELS = {
 'en': dict(hook='WHY FLAT?', guess='JUST LOOKS?', nope='NOPE!', tip='TIPS OVER!', year='1871', machine='MACHINE!',
            stands='STANDS UP!', crazy='SAME FOLD!'),
 'ar': dict(hook='ليش قاع؟', guess='للشكل؟', nope='لا!', tip='تطيح!', year='1871', machine='آلة!',
            stands='يوقف!', crazy='نفس الطيّة!'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
PAPER = (240, 200, 90); PAPER2 = (222, 176, 110); DARK = (120, 130, 150); METAL = (190, 200, 220)

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['fold'], thud(0.25)); a.put(EVT['tip'], tick(0.3))
    a.put(EVT['stand'], ding(0.1)); a.put(SC[-2], ding(0.08))
def bag(t, cx, by, w=280, h=360, pointed=False):
    # a paper bag: the old pointed bottom (tips over) or the flat bottom Knight's machine folds
    x0, x1 = cx - w / 2, cx + w / 2
    if pointed:
        t.poly([(x0, by - h), (x1, by - h), (x1, by - 90), (cx, by), (x0, by - 90)], PAPER, 6)
        t.poly([(x0, by - h), (x1, by - h), (x1, by - h + 40), (x0, by - h + 40)], PAPER2, 0)
    else:
        t.rr(x0, by - h, x1, by, 10, PAPER, 6)
        t.rr(x0, by - h, x1, by - h + 40, 6, PAPER2, 0)

def sc0(t, u, D):                    # hook: a pointed bag already tipping over, groceries rolling out
    bag(t, 430, 1380, 300, 380, pointed=True)
    for i in range(3): t.ell(640 + i * 60 + 20 * u, 1380 - 40 * i, 34, 34, (230, 90, 70), 4)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):                    # the wrong guess: "just for looks", crossed out
    bag(t, 460, 1400, 300, 380)
    lab(t, 440, 700, L['guess'], u / 0.6, (255, 214, 60), 100)
    if u > 0.8: stamp(t, 460, 1120, L['nope'], (u - 0.8) / 0.6, (230, 50, 60), -8)

def sc2(t, u, D):                    # the pointed bottom: it tips over
    lab(t, 440, 700, L['tip'], u / 0.6, (120, 200, 255), 96)
    bag(t, 430 + 40 * ease(min(1, u / 1.2)), 1400, 300, 380, pointed=True)

def sc3(t, u, D):                    # 1871: Margaret Knight's machine folds the bottom flat
    lab(t, 440, 700, L['machine'], u / 0.6, (255, 214, 60), 96)
    lab(t, 440, 840, L['year'], u / 0.8, (255, 214, 60), 90)
    t.rr(200, 1080, 700, 1440, 30, METAL, 6)
    t.rr(330, 1180, 570, 1260, 14, (80, 90, 120), 5)
    press(t, 450, 1260, 1380, min(1, u / 1.4), 150)

def sc4(t, u, D):                    # the bag now stands up on its own
    lab(t, 440, 700, L['stands'], u / 0.6, (255, 214, 60), 100)
    bag(t, 460, 1420, 300, 380)

def sc5(t, u, D):                    # the payoff: the same fold is in the grocery bag, loop back to the question
    lab(t, 440, 700, L['crazy'], u / 0.6, (255, 214, 60), 100)
    bag(t, 460, 1420, 300, 380)
    kid(t, 640, 1440, (250, 200, 80), s=0.62)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5]
MATI = [0, 2, 1, 3, 0, 2]
