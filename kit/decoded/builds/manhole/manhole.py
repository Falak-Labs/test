# Build "Why is a manhole cover round? #12" (Why series, decoded cartoon engine, Dec 24 2026).
# Facts: a circle is the same width in every direction, so a round cover can never fall through its own round hole.
# A square cover can fall in if it is inserted diagonally (Mental Floss, citing Larry Scheckel, "Ask A Science Teacher").
# Covers weigh about 200-300 lb (Live Science, Untapped Cities), so a crew tilts one and rolls it.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 13 NEXT', 'ar': 'الجزء 13 بكرا'}
ANCHORS = {'en': [0, 6, 14, 27, 41, 57, 73, 84],
           'ar': [0, 4, 10, 18, 26, 36, 45, 50]}
EVENTS = {'en': dict(drop='drops', same='same', never='never', heavy='hundred', roll='roll', guess='guessed'),
          'ar': dict(drop='ينزل', same='عرضها', never='يقدر', heavy='يزن', roll='ويدحرجونه', guess='تتوقع')}
EVENTS_ = None
LABELS = {
 'en': dict(q='ROUND?', square='SQUARE?', drop='FALLS IN!', same='SAME WIDTH', never='NEVER!', heavy='200-300 LB!',
            roll='ROLL IT!', guess='GUESSED?'),
 'ar': dict(q='ليش؟', square='مربّع؟', drop='ينزل!', same='نفس العرض', never='ما يدخل!', heavy='ثقيل!',
            roll='يدحرجونه!', guess='تتوقع؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); HOLE = (30, 30, 36); RED = (230, 70, 70, 255); ORG = (235, 150, 60, 255)

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['drop'], thud(0.3)); a.put(EVT['same'], tick(0.25))
    a.put(EVT['heavy'], thud(0.2)); a.put(EVT['roll'], tick(0.2)); a.put(SC[-2], ding(0.08))
def sq_pts(cx, cy, s, ang):
    # corners of a square of half-side s turned by ang
    R = s * 1.41421
    return [(cx + R * math.cos(ang + math.pi / 4 + k * math.pi / 2), cy + R * math.sin(ang + math.pi / 4 + k * math.pi / 2)) for k in range(4)]
def hole_round(t, cx, cy, r=215):
    t.ell(cx, cy, r, r, HOLE, 6)
def hole_square(t, cx, cy, s=200):
    t.rr(cx - s, cy - s, cx + s, cy + s, 14, HOLE, 6)
def lid_round(t, cx, cy, r=195, ang=0.0):
    t.ell(cx, cy, r, r, STEEL, 6)
    t.ell(cx, cy, r - 40, r - 40, (120, 125, 140), 4)
    t.line([(cx, cy), (cx + (r - 30) * math.cos(ang), cy + (r - 30) * math.sin(ang))], ORG, 14)
def lid_square(t, cx, cy, s=200, ang=0.0):
    t.poly(sq_pts(cx, cy, s, ang), STEEL, 6)

def sc0(t, u, D):                    # hook: a round lid over a round hole, turned to show it never changes
    lab(t, 440, 700, L['q'], u / 0.6, YEL, 110)
    hole_round(t, 440, 1000); lid_round(t, 440, 1000, ang=u * 6.0)
def sc1(t, u, D):                    # the wrong guess: a square lid, crossed out
    lab(t, 440, 700, L['square'], u / 0.6, YEL, 104)
    hole_square(t, 440, 1000); lid_square(t, 440, 1000)
    if u > 0.45:
        t.line([(300, 860), (580, 1140)], RED, 22); t.line([(580, 860), (300, 1140)], RED, 22)
def sc2(t, u, D):                    # the lid turned on its diagonal drops in
    lab(t, 440, 700, L['drop'], u / 0.6, YEL, 100)
    hole_square(t, 440, 1000)
    k = min(1.0, u / 0.35); fall = max(0.0, (u - 0.35) / 0.65) * 520
    if fall < 330: lid_square(t, 440, 1000 + fall, ang=k * math.pi / 4)
    if u > 0.55: burst(t, 440, 1180, (u - 0.55) / 0.45, YEL, 10, 30, 90)
def sc3(t, u, D):                    # the real reason: a circle is the same width in every direction
    lab(t, 440, 700, L['same'], u / 0.6, YEL, 96)
    t.ell(440, 1000, 200, 200, STEEL, 6)
    a = u * math.pi / 2
    t.line([(440 - 200 * math.cos(a), 1000 - 200 * math.sin(a)), (440 + 200 * math.cos(a), 1000 + 200 * math.sin(a))], YEL + (255,), 12)
def sc4(t, u, D):                    # a round lid never slips through its own round hole
    lab(t, 440, 700, L['never'], u / 0.6, (120, 200, 255), 100)
    hole_round(t, 440, 1000); lid_round(t, 440, 1000, ang=2.0 + u * 3.0)
    t.line([(440, 1290), (440, 1420)], RED, 20)
    t.poly([(440, 1300), (410, 1350), (470, 1350)], RED, 5)
def sc5(t, u, D):                    # the crazy part: it is heavy
    lab(t, 440, 700, L['heavy'], u / 0.6, YEL, 100)
    t.rr(330, 1010, 550, 1230, 22, (90, 95, 110), 8)
    t.line([(360, 1010), (520, 1230)], (120, 125, 140, 255), 6)
    t.ell(440, 1250, 120, 26, (60, 64, 76), 4)
def sc6(t, u, D):                    # workers tilt it and roll it along the street
    lab(t, 440, 700, L['roll'], u / 0.6, YEL, 100)
    t.rr(60, 1300, 940, 1440, 16, (70, 74, 84), 6)
    x = 300 + 300 * u
    t.ell(x, 1200, 150, 150, STEEL, 6)
    t.ell(x, 1200, 95, 95, (120, 125, 140), 4)
    kid(t, 150, 1300, (120, 200, 255), s=0.66)
def sc7(t, u, D):                    # payoff: would you have guessed it? loop back to the round lid
    lab(t, 440, 700, L['guess'], u / 0.6, YEL, 104)
    hole_round(t, 440, 1000); lid_round(t, 440, 1000, ang=u * 4.0)
    kid(t, 460, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
