# Build "What if you try to open a plane door in flight? #3" (What-if series, decoded cartoon engine, Dec 24 2026).
# Facts: most airliner doors are plug doors, a wedge-shaped plug that opens inward. At cruise the cabin is pressurized
# (about 10 psi, cabin altitude about 8,000 ft); the pressure pushes the plug outward into its frame and seals it harder
# the higher it is (AirlineRatings). A pressure difference of about 8 psi on a door of about 2.5 square metres (roughly
# 2,500 square inches) is about 20,000 lb, nearly ten tonnes (our own arithmetic, from the same figures).
AUTO_FOLLOW = True
NEXT = {'en': 'PART 4 NEXT', 'ar': 'الجزء 4 بكرا'}
ANCHORS = {'en': [0, 11, 23, 31, 43, 61, 81, 104],
           'ar': [0, 9, 17, 25, 33, 46, 54, 73]}
EVENTS = {'en': dict(opens='opens', pushes='pushes', ten='ten', tighter='tighter'),
          'ar': dict(opens='يفتح', pushes='يدفع', ten='عشرين', tighter='يقفل')}
LABELS = {
 'en': dict(hook='OPEN IT?!', inward='PULL IT?', plug='PLUG DOOR', wedge='WEDGE!', pressure='PRESSURE!',
            push='PUSHED!', tonnes='TEN TONNES!', tryit='TRY IT?'),
 'ar': dict(hook='تفتحه؟', inward='تسحبه؟', plug='سدّادة', wedge='سدّادة!', pressure='الضغط!',
            push='يضغط!', tonnes='عشرة أطنان!', tryit='تجرّب؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70, 255); CAB = (120, 200, 255)

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['opens'], thud(0.3)); a.put(EVT['pushes'], thud(0.25))
    a.put(EVT['ten'], thud(0.2)); a.put(EVT['tighter'], tick(0.25)); a.put(SC[-2], ding(0.08))
def fuselage(t, y0=860, y1=1440):
    t.rr(90, y0, 790, y1, 40, (235, 238, 245), 6)
def opening(t, cx=440, y0=960, y1=1400, w=240):
    t.rr(cx - w / 2, y0, cx + w / 2, y1, 14, (60, 64, 76), 6)
def wedge(t, cx, y0, y1, w=200, col=STEEL):
    # a wedge-shaped plug: narrow at the inside, wider where it presses on the frame
    pts = [(cx - w * 0.42, y0), (cx + w * 0.42, y0), (cx + w * 0.5, y1), (cx - w * 0.5, y1)]
    t.poly(pts, col, 6)

def sc0(t, u, D):                    # hook: a door, a hand on the handle, the question
    lab(t, 440, 420, L['hook'], u / 0.6, YEL, 110)
    fuselage(t); opening(t)
    t.ell(560, 1180, 24, 24, STEEL, 4)
    if u > 0.5: burst(t, 440, 1180, (u - 0.5) / 0.5, YEL, 8, 30, 80)
def sc1(t, u, D):                    # the door swings inward, a hand pulling
    lab(t, 440, 420, L['inward'], u / 0.6, YEL, 100)
    fuselage(t); opening(t)
    w = 240 * max(0.25, 1 - 0.6 * u)
    t.rr(440 - w / 2 + 80 * u, 960, 440 + w / 2 + 80 * u, 1400, 14, STEEL, 6)
    t.line([(560, 1150), (600, 1100)], RED, 14)
    t.poly([(600, 1100), (580, 1120), (615, 1125)], RED, 5)
def sc2(t, u, D):                    # plug doors: a wedge-shaped plug
    lab(t, 440, 420, L['plug'], u / 0.6, YEL, 100)
    fuselage(t); opening(t)
    wedge(t, 440, 1000, 1380, 240)
    t.line([(440, 1020), (440, 1360)], (200, 205, 215, 255), 4)
def sc3(t, u, D):                    # the plug sits in its opening, cut away
    lab(t, 440, 420, L['wedge'], u / 0.6, YEL, 100)
    fuselage(t); opening(t, 440, 960, 1400, 260)
    wedge(t, 440, 1000, 1360, 230, col=(200, 120, 70))
    for i in range(3):
        y = 1080 + i * 110
        t.line([(170 + u * 40, y), (300 + u * 40, y)], CAB + (255,), 8)
def sc4(t, u, D):                    # cabin air is pressurized, outside is thin
    lab(t, 440, 420, L['pressure'], u / 0.6, YEL, 100)
    t.rr(90, 900, 380, 1440, 40, (255, 240, 190), 6)
    t.rr(500, 900, 790, 1440, 40, (190, 220, 245), 6)
    for i in range(7):
        x = 150 + (i * 37 + u * 60) % 200
        t.ell(x, 980 + i * 60, 14, 14, STEEL, 3)
    for i in range(3):
        x = 560 + (i * 90 + u * 70) % 180
        t.ell(x, 1010 + i * 120, 8, 8, CAB, 2)
    t.line([(360, 1150), (440 + 60 * u, 1150)], RED, 14)
    t.poly([(440 + 60 * u, 1150), (420 + 60 * u, 1130), (420 + 60 * u, 1170)], RED, 5)
def sc5(t, u, D):                    # the difference pushes the door hard against its frame
    lab(t, 440, 420, L['push'], u / 0.6, YEL, 100)
    fuselage(t)
    t.rr(90, 900, 260, 1440, 20, (200, 205, 215), 6)
    t.rr(230, 980, 430, 1380, 16, STEEL, 6)
    for i in range(3):
        y = 1080 + i * 120
        x = 440 + 30 * math.sin(u * 12 + i)
        t.line([(520, y), (x + 60, y)], RED, 14)
        t.poly([(x + 60, y), (x + 40, y - 18), (x + 40, y + 18)], RED, 5)
def sc6(t, u, D):                    # the number: about ten tonnes
    lab(t, 440, 420, L['tonnes'], u / 0.6, YEL, 104)
    t.rr(300, 1000, 580, 1300, 26, (90, 95, 110), 8)
    t.ell(440, 1300, 150, 22, (60, 64, 76), 4)
    if u > 0.4: burst(t, 440, 1150, (u - 0.4) / 0.6, YEL, 12, 30, 120)
def sc7(t, u, D):                    # the hand cannot move it; would you still try?
    lab(t, 440, 420, L['tryit'], u / 0.6, YEL, 104)
    fuselage(t); opening(t)
    t.ell(560, 1180, 26, 26, STEEL, 4)
    t.line([(470, 1080), (680, 1280)], RED, 22); t.line([(680, 1080), (470, 1280)], RED, 22)
    kid(t, 150, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
