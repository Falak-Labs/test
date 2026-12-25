# Build "The top lace hole on your running shoes locks your heel in place ⁠👟 Hidden feature #2" (test slot B, decoded engine, Dec 25 2026).
# Facts: many running shoes have an extra top eyelet; a loop through it (the "heel lock", or "runner's loop") holds the heel in the
# back of the shoe and is a common fix for heel slip and blisters (Road Runner Sports, Nike and ASICS lacing guides).
# It is a lacing trick, not a feature every shoe was designed for, so the video says "runners call it" and does not promise a cure.
AUTO_FOLLOW = True
NEXT = {'en': 'HIDDEN FEATURE 3 NEXT', 'ar': 'ميزة مخفية 3 بكرا'}
ANCHORS = {'en': [0, 13, 18, 31, 38, 46, 52, 64],
           'ar': [0, 8, 12, 19, 23, 27, 31, 43]}
EVENTS = {'en': dict(loop='loop.', stop='stops', heel='lock,', blist='blisters', send='Send'),
          'ar': dict(loop='عروة.', stop='ويرجع،', heel='يسمّونها', blist='تنتفخ', send='ارسلها')}
LABELS = {
 'en': dict(top='TOP HOLE!', lace='LACE IT', loop='LOOP!', stay='NO SLIP!', name='HEEL LOCK', blist='NO BLISTERS',
            tryit='TRY IT!', send='SEND IT!'),
 'ar': dict(top='الفتحة!', lace='اربط', loop='عروة!', stay='ما يطلع!', name='رباط الكعب', blist='ما تنتفخ',
            tryit='جرّب!', send='ارسلها!'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70, 255); CAR = (120, 200, 255); DARK = (60, 64, 76)
ORANGE = (235, 120, 70); WHITE = (250, 250, 245)
LAB_Y = 420

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    # The label above the captions is pinned to the finished picture (engine: slabel), inside the phone safe area.
    # cx, cy, rot and maxw are not used any more: a label drawn at LAB_Y rode the camera above y 220.
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['loop'], ding(0.1)); a.put(EVT['stop'], tick(0.2))
    a.put(EVT['heel'], thud(0.2)); a.put(EVT['blist'], tick(0.2)); a.put(EVT['send'], ding(0.1))
    a.put(SC[-2], ding(0.08))
EYE = [(-180, -40), (-90, -40), (0, -40), (90, -40), (180, -100)]     # the top eyelet is the last one (the heel-lock hole)
def shoe(t, cx, cy, lit=False, loop=False):
    t.rr(cx - 300, cy - 120, cx + 300, cy + 120, 120, ORANGE, 6)
    t.rr(cx - 300, cy + 60, cx + 300, cy + 150, 40, WHITE, 5)
    for k, (dx, dy) in enumerate(EYE):
        t.ell(cx + dx, cy + dy, 16, 16, WHITE, 4)
    if lit:
        dx, dy = EYE[-1]
        t.ell(cx + dx, cy + dy, 40, 40, YEL, 8)
    if loop:
        t.line([(cx + 180, cy - 100), (cx + 60, cy - 180), (cx - 40, cy - 60)], YEL, 12)
        t.line([(cx - 180, cy - 40), (cx - 40, cy - 60)], YEL, 12)

def sc0(t, u, D):                    # result in frame 1: the top hole, lit, the heel slipping
    lab(t, 440, LAB_Y, L['top'], u / 0.6, YEL, 110)
    shoe(t, 440, 1000, lit=True)
    if u > 0.2: burst(t, 440 + 180, 900, (u - 0.2) / 0.8, YEL, 8, 30, 70)
def sc1(t, u, D):                    # lace it normally
    lab(t, 440, LAB_Y, L['lace'], u / 0.6, YEL, 110)
    shoe(t, 440, 1000)
    t.line([(260, 960 + u * 20), (620, 960 + u * 20)], RED, 8)
def sc2(t, u, D):                    # pass the strings through the top hole, make a loop
    lab(t, 440, LAB_Y, L['loop'], u / 0.6, YEL, 110)
    shoe(t, 440, 1000, lit=True, loop=u > 0.3)
def sc3(t, u, D):                    # the heel stays put
    lab(t, 440, LAB_Y, L['stay'], u / 0.6, YEL, 110)
    shoe(t, 440, 1000, lit=True, loop=True)
    t.poly([(440 - 300, 1200), (440 - 380, 1160), (440 - 380, 1240)], YEL, 5)
def sc4(t, u, D):                    # runners call it the heel lock
    lab(t, 440, LAB_Y, L['name'], u / 0.6, YEL, 100)
    shoe(t, 440, 1000, lit=True, loop=True)
def sc5(t, u, D):                    # no blisters on long runs
    lab(t, 440, LAB_Y, L['blist'], u / 0.6, (120, 200, 255), 96)
    t.ell(440, 1260, 180, 150, (250, 220, 220), 6)
    t.line([(340, 1200), (540, 1320)], RED, 18); t.line([(540, 1200), (340, 1320)], RED, 18)
def sc6(t, u, D):                    # next time your heel slips, try it
    lab(t, 440, LAB_Y, L['tryit'], u / 0.6, YEL, 110)
    shoe(t, 440, 1040, lit=True, loop=True)
    kid(t, 150, 1440, (120, 200, 255), s=0.6)
def sc7(t, u, D):                    # send it: back to the shoe of frame 1
    lab(t, 440, LAB_Y, L['send'], u / 0.6, YEL, 110)
    shoe(t, 440, 1000, lit=True, loop=True)
    burst(t, 440 + 180, 900, u, YEL, 8, 30, 70)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
