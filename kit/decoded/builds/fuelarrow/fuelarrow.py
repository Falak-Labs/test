# Build "The tiny arrow on your fuel gauge points to your gas cap ⛽ Hidden feature #1" (test slot B, decoded engine, Dec 24 2026).
# Facts (the lead's model, checked Dec 24 in two places): the small triangle next to the fuel gauge points to the side of
# the car where the fuel door is. Jim Moylan, a Ford interior designer, asked for it in April 1986 after he filled up on
# the wrong side in the rain; Ford put it on its 1989 models. Almost every new car has one.
AUTO_FOLLOW = True
NEXT = {'en': 'HIDDEN FEATURE 2 NEXT', 'ar': 'ميزة مخفية 2 بكرا'}
ANCHORS = {'en': [0, 8, 17, 23, 30, 46, 51, 58],
           'ar': [0, 6, 11, 16, 24, 41, 51, 58]}
EVENTS = {'en': dict(fuel='fuel', soaked='soaked', ford='Ford', look='look'),
          'ar': dict(fuel='موجود', soaked='وتبلّل', ford='فورد', look='طالع')}
LABELS = {
 'en': dict(here='HERE!', left='LEFT!', right='RIGHT!', wrong='WRONG SIDE', year='1986', arrow='ARROW!',
            every='EVERY CAR', look='LOOK HERE'),
 'ar': dict(here='هنا!', left='يسار!', right='يمين!', wrong='الجهة الغلط', year='1986', arrow='سَهْم!',
            every='كل سيارة', look='طالع هنا'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70, 255); CAR = (120, 200, 255); DARK = (60, 64, 76)
LAB_Y = 420

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['ford'], tick(0.25)); a.put(EVT['soaked'], thud(0.2))
    a.put(EVT['look'], ding(0.1)); a.put(SC[-2], ding(0.08))
def gauge(t, cx, cy, d, shake=0.0):
    # the dashboard gauge, with the small yellow triangle that points to the fuel door side (d = -1 left, +1 right)
    t.rr(cx - 230, cy - 170, cx + 230, cy + 170, 40, DARK, 6)
    t.ell(cx, cy, 130, 130, (245, 245, 240), 6)
    t.ell(cx, cy, 18, 18, (120, 130, 150), 4)
    a = -2.0 + 0.2 * math.sin(shake)
    t.line([(cx, cy), (cx + math.cos(a) * 100, cy + math.sin(a) * 100)], RED, 10)
    tip = cx + d * 175
    t.poly([(tip, cy + 10), (tip - d * 60, cy - 26), (tip - d * 60, cy + 46)], YEL, 5)
def car(t, cx, cy, lit=None):
    # top view of a car: lit = 'L' or 'R' lights the fuel door on that side
    t.rr(cx - 100, cy - 200, cx + 100, cy + 200, 70, CAR, 6)
    t.rr(cx - 70, cy - 150, cx + 70, cy - 70, 30, (210, 235, 255), 4)
    t.rr(cx - 110, cy - 30, cx - 86, cy + 50, 6, YEL if lit == 'L' else (150, 150, 160), 4)
    t.rr(cx + 86, cy - 30, cx + 110, cy + 50, 6, YEL if lit == 'R' else (150, 150, 160), 4)

def sc0(t, u, D):                    # the answer is already in frame 1: the arrow, pointing to the cap side
    lab(t, 440, LAB_Y, L['here'], u / 0.6, YEL, 110)
    gauge(t, 440, 800, -1, u * 6)
    car(t, 440, 1250, 'L')
    if u > 0.2: burst(t, 440 - 175, 810, (u - 0.2) / 0.8, YEL, 8, 30, 70)
def sc1(t, u, D):                    # arrow left: the fuel door on the left lights up
    lab(t, 440, LAB_Y, L['left'], u / 0.6, YEL, 110)
    gauge(t, 440, 800, -1, u * 6)
    car(t, 440, 1250, 'L')
def sc2(t, u, D):                    # arrow right: the door on the right
    lab(t, 440, LAB_Y, L['right'], u / 0.6, YEL, 110)
    gauge(t, 440, 800, 1, u * 6)
    car(t, 440, 1250, 'R')
def sc3(t, u, D):                    # the wrong side: the hose does not reach
    lab(t, 440, LAB_Y, L['wrong'], u / 0.6, YEL, 96)
    car(t, 300, 1250, 'L')
    t.rr(600, 1000, 760, 1400, 20, (200, 60, 60), 8)
    t.line([(600, 1150), (400 + 60 * u, 1150)], (60, 60, 70, 255), 10)
    if u > 0.5:
        t.line([(560, 1080), (700, 1260)], RED, 22); t.line([(700, 1080), (560, 1260)], RED, 22)
def sc4(t, u, D):                    # 1986, rain, a man at the wrong pump
    lab(t, 440, LAB_Y, L['year'], u / 0.6, YEL, 130)
    for i in range(14):
        x = 120 + i * 55; y = 900 + (u * 500 + i * 70) % 520
        t.line([(x, y), (x - 20, y + 60)], (170, 210, 255, 255), 6)
    kid(t, 440, 1440, (250, 200, 80), s=0.66)
    t.ell(640, 1080, 14, 14, CAR, 3)
def sc5(t, u, D):                    # he asked for an arrow: it is drawn on the car, pointing to the door
    lab(t, 440, LAB_Y, L['arrow'], u / 0.6, YEL, 110)
    car(t, 440, 1250, 'L')
    if u > 0.3:
        arrow(t, 640, 1000, 380, 1180, YEL, 16)
def sc6(t, u, D):                    # today almost every new car has one
    lab(t, 440, LAB_Y, L['every'], u / 0.6, YEL, 100)
    for i in range(4):
        x = 150 + i * 190
        t.rr(x - 60, 1000, x + 60, 1400, 30, CAR, 6)
        t.poly([(x - 60, 1200 + 0), (x - 96, 1180), (x - 96, 1220)], YEL, 5)
def sc7(t, u, D):                    # look here first: back to the gauge of frame 1
    lab(t, 440, LAB_Y, L['look'], u / 0.6, YEL, 104)
    gauge(t, 440, 900, -1, u * 6)
    t.poly([(440 - 230, 1220), (440 - 120, 1160), (440 - 120, 1200)], YEL, 5)
    burst(t, 440 - 175, 910, u, YEL, 8, 30, 70)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
