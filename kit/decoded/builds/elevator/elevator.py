# Build "What if an elevator cable snaps while you are inside? #2" (What-if series, decoded cartoon engine, Dec 23 2026).
# Facts: lift cars hang on several steel ropes, each built to hold the full car on its own; a speed governor
# watches the car and pulls the safety gear, which is spring-pressed metal wedges that bite the guide rails in the shaft.
# Sources: HowStuffWorks, Elevator World (secondary rope brakes), TK Elevator classroom on emergency brakes.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 3 NEXT', 'ar': 'الجزء 3 بكرا'}
ANCHORS = {'en': [0, 10, 28, 56, 75, 98, 110, 130],
           'ar': [0, 8, 22, 42, 53, 67, 75, 88]}
EVENTS = {'en': dict(snap='snaps', bite='bites', spring='springs'),
          'ar': dict(snap='انقطع', bite='وتعضّ', spring='بزنبركات')}
LABELS = {
 'en': dict(snap='SNAP?!', daily='EVERY DAY', ropes='SEVERAL ROPES', speed='SPEED CHECK!', brake='BRAKE BITES!',
            stop='STOPPED!', springs='SPRINGS!', ride='RIDE AGAIN?'),
 'ar': dict(snap='انقطع؟!', daily='كل يوم', ropes='حبال كثيرة', speed='المحافظ!', brake='الفرامل!',
            stop='وقفت!', springs='زنبركات!', ride='تركبه؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
CAR = (120, 170, 230); CAR_D = (60, 100, 170); ROPE = (90, 95, 110); RAIL = (170, 180, 200); WEDGE = (235, 150, 60)

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['snap'], thud(0.3)); a.put(EVT['bite'], tick(0.3))
    a.put(EVT['spring'], tick(0.25)); a.put(SC[-2], ding(0.08))
def shaft(t, cx=440):
    t.rr(cx - 170, 900, cx + 170, 1440, 16, (222, 226, 236), 6)
    for x in (cx - 120, cx + 120): t.rr(x - 8, 900, x + 8, 1440, 4, RAIL, 4)
def car(t, cx, cy, w=240, h=250):
    t.rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, CAR, 6)
    t.rr(cx - w / 2 + 30, cy - h / 2 + 30, cx + w / 2 - 30, cy - h / 2 + 110, 10, (210, 235, 255), 4)
def ropes(t, cx, cy, n=4, snap=False):
    for k in range(n):
        x = cx - 60 + k * 40
        if snap and k == 1:
            t.line([(x, 900), (x + 4, cy - 40)], ROPE + (255,), 10)
        else:
            t.line([(x, 900), (x, cy - 125)], ROPE + (255,), 10)
def wedge(t, x, y, d):
    t.poly([(x, y), (x + d * 70, y + 26), (x, y + 52)], WEDGE, 5)

def sc0(t, u, D):                    # hook: a car in the shaft, one rope snapping
    shaft(t); ropes(t, 440, 1120, 4, snap=True); car(t, 440, 1120)
    lab(t, 440, 700, L['snap'], u / 0.6, (255, 214, 60), 110)
def sc1(t, u, D):                    # every day: tall buildings, cars going up and down
    lab(t, 440, 700, L['daily'], u / 0.6, (255, 214, 60), 100)
    for i, h in enumerate([420, 560, 360]):
        t.rr(150 + i * 230, 1440 - h, 330 + i * 230, 1440, 12, (150, 190, 230), 5)
    car(t, 440, 1180 - 90 * u, 200, 220)
def sc2(t, u, D):                    # step one: several ropes, each holds the car
    lab(t, 440, 700, L['ropes'], u / 0.6, (255, 214, 60), 96)
    shaft(t); ropes(t, 440, 1120, 4); car(t, 440, 1120)
def sc3(t, u, D):                    # step two: the speed governor
    lab(t, 440, 700, L['speed'], u / 0.6, (255, 214, 60), 100)
    shaft(t); car(t, 440, 1180)
    t.ell(700, 1000, 110, 110, (200, 205, 215), 6)
    t.ell(700, 1000, 28, 28, (120, 130, 150), 4)
    t.line([(700, 1000), (700 + 80 * math.cos(u * 8), 1000 + 80 * math.sin(u * 8))], (230, 70, 70, 255), 10)
def sc4(t, u, D):                    # step three: wedges bite the rails
    lab(t, 440, 700, L['brake'], u / 0.6, (120, 200, 255), 96)
    shaft(t); car(t, 440, 1180)
    wedge(t, 260, 1140, 1); wedge(t, 620, 1140, -1)
    if u > 0.6: burst(t, 440, 1150, (u - 0.6) / 0.6, (255, 230, 80), 10, 30, 90)
def sc5(t, u, D):                    # step four: the car stops in the shaft
    lab(t, 440, 700, L['stop'], u / 0.6, (255, 214, 60), 110)
    shaft(t); car(t, 440, 1180); wedge(t, 260, 1140, 1); wedge(t, 620, 1140, -1)
def sc6(t, u, D):                    # the twist: springs do the work
    lab(t, 440, 700, L['springs'], u / 0.6, (255, 214, 60), 100)
    pts = [(300 + k * 30, 1300 + (30 if k % 2 else -30)) for k in range(9)]
    t.line([(300, 1300)] + pts[1:] + [(580, 1300)], (120, 130, 150, 255), 12)
    t.rr(260, 1340, 620, 1400, 14, (110, 120, 140), 5)
def sc7(t, u, D):                    # payoff: would you ride again? loop back to the question
    lab(t, 440, 700, L['ride'], u / 0.6, (255, 214, 60), 104)
    kid(t, 460, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
