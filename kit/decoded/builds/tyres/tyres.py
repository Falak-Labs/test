# Build "Why are car tyres black? #13" (Why series, decoded cartoon engine, Dec 25 2026).
# Facts: natural rubber from the tree is milky white. Factories mix in carbon black (a fine black powder), which makes the
# rubber much tougher and protects it from sunlight (UV), so the tyre wears down far more slowly (Motor1, ANSI, Mental Floss).
# The "many times faster" claim is said as a general comparison, not a measured number.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 14 NEXT', 'ar': 'الجزء 14 بكرا'}
ANCHORS = {'en': [0, 5, 13, 23, 43, 56, 68, 78],
           'ar': [0, 4, 13, 22, 33, 42, 50, 56]}
EVENTS = {'en': dict(white='white', carbon='carbon', tough='tougher', sun='sun', faster='faster', strength='strength'),
          'ar': dict(white='أبيض', carbon='الكَرْبون', tough='يلتصق', sun='الشَّمس', faster='أسرع', strength='السَّواد')}
LABELS = {
 'en': dict(q='BLACK?', white='WHITE?!', carbon='CARBON', tough='TOUGHER!', sun='SUN!', faster='WEARS FAST!',
            strength='STRENGTH!', guess='GUESSED?'),
 'ar': dict(q='ليش؟', white='أبيض؟!', carbon='كربون', tough='أقوى!', sun='الشمس!', faster='يتآكل!',
            strength='القوّة!', guess='توقّعت؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70, 255); CAR = (120, 200, 255)
RUBBER = (44, 44, 52); WHITE = (246, 246, 240); DARK = (60, 64, 76)
LAB_Y = 420

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    # The label above the captions is pinned to the finished picture (engine: slabel), inside the phone safe area.
    # cx, cy, rot and maxw are not used any more: a label drawn at LAB_Y rode the camera above y 220.
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['white'], tick(0.2)); a.put(EVT['carbon'], thud(0.2))
    a.put(EVT['tough'], thud(0.2)); a.put(EVT['faster'], tick(0.25)); a.put(EVT['strength'], ding(0.1))
    a.put(SC[-2], ding(0.08))
def tyre(t, cx, cy, r, col, ang=0.0):
    t.ell(cx, cy, r, r, col, 6)
    t.ell(cx, cy, r * 0.55, r * 0.55, STEEL, 5)
    for k in range(5):
        a = ang + k * math.pi * 2 / 5
        t.line([(cx, cy), (cx + math.cos(a) * r * 0.5, cy + math.sin(a) * r * 0.5)], (110, 115, 130, 255), 10)
def make_bg_tyre():
    return None

def sc0(t, u, D):                    # hook: a black tyre turns in frame 1, the question
    lab(t, 440, LAB_Y, L['q'], u / 0.6, YEL, 120)
    tyre(t, 440, 1080, 260, RUBBER, u * 5)
def sc1(t, u, D):                    # the wrong guess: a white tyre, from the tree
    lab(t, 440, LAB_Y, L['white'], u / 0.6, (120, 200, 255), 104)
    tyre(t, 440, 1080, 260, WHITE, u * 2)
    t.line([(300, 1080), (580, 1080)], (200, 200, 210, 255), 6)
def sc2(t, u, D):                    # the factory adds carbon black
    lab(t, 440, LAB_Y, L['carbon'], u / 0.6, YEL, 110)
    t.rr(330, 760, 550, 900, 14, STEEL, 6)
    for k in range(18):
        x = 360 + (k * 37 + u * 300) % 200; y = 900 + (k * 53) % 260
        if y < 1160: t.ell(x, y, 9, 9, RUBBER, 2)
    tyre(t, 440, 1320, 150, WHITE, 0.4)
def sc3(t, u, D):                    # tougher: the black powder sticks to the rubber
    lab(t, 440, LAB_Y, L['tough'], u / 0.6, YEL, 110)
    tyre(t, 440, 1080, 260, RUBBER, 1.0)
    for k in range(10):
        a = k * math.pi * 2 / 10
        t.ell(440 + math.cos(a) * 250, 1080 + math.sin(a) * 250, 14, 14, (60, 60, 66), 3)
def sc4(t, u, D):                    # the sun would crack it; the black soaks up the rays
    lab(t, 440, LAB_Y, L['sun'], u / 0.6, YEL, 110)
    t.ell(150, 830, 90, 90, YEL, 6)
    for k in range(8):
        a = k * math.pi / 4
        t.line([(150 + math.cos(a) * 120, 830 + math.sin(a) * 120), (150 + math.cos(a) * 170, 830 + math.sin(a) * 170)], YEL, 12)
    tyre(t, 500, 1100, 240, RUBBER, 0.5)
    if u > 0.5:
        t.line([(420, 960), (470, 1040), (430, 1080), (500, 1160)], RED, 10)
def sc5(t, u, D):                    # the crazy part: a white one wears out faster
    lab(t, 440, LAB_Y, L['faster'], u / 0.6, YEL, 100)
    t.rr(90, 1000, 790, 1440, 24, (90, 96, 120), 6)
    chart_down(t, 160, 1040, 720, 1400, u, (230, 60, 60))
    tyre(t, 440, 1000, 120, WHITE, u * 3)
def sc6(t, u, D):                    # so the black is not paint, it is the strength
    lab(t, 440, LAB_Y, L['strength'], u / 0.6, YEL, 100)
    tyre(t, 440, 1080, 260, RUBBER, u * 3)
    if u > 0.2: burst(t, 440, 1080, (u - 0.2) / 0.8, YEL, 10, 200, 340)
def sc7(t, u, D):                    # payoff: would you have guessed it? back to the black tyre
    lab(t, 440, LAB_Y, L['guess'], u / 0.6, YEL, 104)
    tyre(t, 440, 1080, 260, RUBBER, u * 4)
    kid(t, 460, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
