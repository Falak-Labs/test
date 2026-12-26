# Build "The tiny hole in your pen cap can save a life #3" (Hidden feature test, the 15-second video, decoded engine, Dec 26 2026).
# Facts (checked Dec 26): the hole lets air pass if someone swallows or breathes in the cap (Snopes, quoting BIC's vented caps);
# the international standard ISO 11540 for pen caps children may swallow dates from 1993 (Britain had BS 7272 from 1990).
# The video says "almost every pen cap": the standard lets a cap have no hole if it is too big to be swallowed.
AUTO_FOLLOW = True
NEXT = {'en': 'HIDDEN FEATURE 4 NEXT', 'ar': 'ميزة مخفية 4 بكرا'}
# five scenes since the lead's redraw of Dec 26 2026: the last one ("That's why almost every pen cap has one") is the
# cap of frame 1 again, so the video loops (playbook/hidden-feature-15s-model.md, "Pictures"). The voice is unchanged.
ANCHORS = {'en': [0, 11, 24, 32, 42],
           'ar': [0, 8, 14, 21, 29]}
EVENTS = {'en': dict(chew='chew', stuck='stuck', air='air', yr='1993'),
          'ar': dict(chew='يعَضّونه', stuck='يِعْلَق', air='الهوا', yr='ألف')}
LABELS = {
 'en': dict(q='HIDDEN JOB?', chew='CHOKING RISK', air='AIR GETS THROUGH', std='SAFETY RULE', why="THAT'S WHY!"),
 'ar': dict(q='وظيفة مخفية؟', chew='خطر الاختناق', air='الهوا يمرّ', std='شرط أمان', why='عشان كذا!'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); RED = (230, 70, 70); CAR = (120, 200, 255); GREEN = (110, 220, 140)
CAP = (58, 92, 214); DARK = (60, 64, 76); CREAM = (250, 250, 240); HOLE = (22, 24, 44)
PINK = (246, 176, 176); AIRWAY = (150, 64, 84)

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, ding(0.1)); a.put(EVT['chew'], tick(0.2)); a.put(EVT['stuck'], thud(0.25)); a.put(EVT['air'], tick(0.2))
    a.put(EVT['yr'], ding(0.1)); a.put(SC[-2], ding(0.08))

def bigcap(t, cx, top, u, h=400, wt=128, wb=160):
    # the pen, standing, with its cap on, seen a little from above: the tiny hole is in the top of the cap, inside a
    # yellow ring that pulses from the first frame, and air goes down through it
    bot = top + h
    t.rr(cx - 62, bot - 30, cx + 62, 1760, 10, (232, 240, 248), 6)                               # the clear barrel
    t.rr(cx - 15, bot - 30, cx + 15, 1760, 6, (44, 64, 170), 0, False)                           # its ink tube
    t.rr(cx - 46, bot + 20, cx - 32, 1760, 6, (255, 255, 255), 0, False)
    t.rr(cx + wt / 2 + 22, top + 50, cx + wt / 2 + 54, bot - 50, 16, lt(CAP, .16), 5)            # the clip
    t.rr(cx + wt / 2 - 16, top + 44, cx + wt / 2 + 54, top + 84, 14, lt(CAP, .16), 5)
    t.poly([(cx - wt / 2, top + 30), (cx + wt / 2, top + 30), (cx + wb / 2, bot), (cx - wb / 2, bot)], CAP, 6)   # the cap
    t.poly([(cx - wt / 2 + 20, top + 80), (cx - wt / 2 + 38, top + 80), (cx - wb / 2 + 42, bot - 50), (cx - wb / 2 + 22, bot - 50)], lt(CAP, .35), 0)
    t.rr(cx - wb / 2 - 8, bot - 28, cx + wb / 2 + 8, bot + 10, 12, dk(CAP, .82), 5)
    t.ell(cx, top + 30, wt / 2, 26, lt(CAP, .3), 6, False)                                       # its top
    g = 16 + 16 * abs(math.sin(u * 6))
    t.ell(cx, top + 30, 30 + g, 12 + g * .5, YEL, 0, False)
    t.ell(cx, top + 30, 30, 12, HOLE, 4, False)                                                  # the hole
    for k in range(2):                                                                           # air goes in
        ph = (u * 1.1 + k / 2) % 1
        y = top - 250 + 180 * ph
        arrow(t, cx, y, cx, y + 70, CAR + (int(255 * min(1.0, 3 * ph, 3 * (1 - ph))),), 14)
def throat(t, x0, x1, y0, y1):
    # the throat as a plain tube, cut open (no face, nothing frightening)
    t.rr(x0, y0, x1, y1, 46, PINK, 6)
    t.rr(x0 + (x1 - x0) * .2, y0 + 6, x1 - (x1 - x0) * .2, y1 - 6, 26, AIRWAY, 0, False)
def plug(t, cx, cy, w, h, glow=0.0, slot=False):
    # the cap inside the tube
    if glow > 0: t.rr(cx - w / 2 - 16, cy - h / 2 - 16, cx + w / 2 + 16, cy + h / 2 + 16, 30, RED + (int(200 * glow),), 0, False)
    t.rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 22, CAP, 5)
    if slot: t.rr(cx - w * .13, cy - h / 2 - 4, cx + w * .13, cy + h / 2 + 4, 8, lt(CAR, .3), 0, False)

def sc0(t, u, D):                    # hook: the cap close up, the hole already ringed and pulsing in frame 1
    lab(t, 440, 420, L['q'], u / 0.6, YEL, 120)
    bigcap(t, 440, 800, u)
def sc1(t, u, D):                    # a child chews the cap; it slides into the throat and sticks
    lab(t, 440, 420, L['chew'], u / 0.6, RED, 104)
    ts = EVT['stuck'] - SC[1]
    w = 5 * math.sin(u * 14)
    kid(t, 250, 1400, (250, 200, 80), s=0.9, armR=(338, 1012 + w))
    if u < ts: t.rr(262, 984 + w, 352, 1018 + w, 14, CAP, 5)                                     # the cap at the mouth
    throat(t, 520, 730, 800, 1340)
    k = ease(max(0.0, min(1.0, (u - ts) / 0.45)))
    if u >= ts - 0.05:
        plug(t, 625, 790 + 270 * k, 122, 150, glow=(0.55 + 0.45 * math.sin(u * 10)) if k >= 1 else 0.0)
    else: arrow(t, 380, 960, 500, 900, (255, 255, 255), 12)
    if k >= 1:
        t.ell(440, 1190, 54, 54, RED, 6); t.text(440, 1196, '!', 84, (255, 255, 255, 255), 0, font=F_EN)
def sc2(t, u, D):                    # close on the tube: the air passes through the hole of the cap
    lab(t, 440, 420, L['air'], u / 0.6, CAR, 104)
    throat(t, 280, 660, 720, 1380)
    plug(t, 470, 1040, 222, 250, slot=True)
    for k in range(3):
        ph = (u * 0.9 + k / 3) % 1
        y = 760 + 520 * ph
        arrow(t, 470, y, 470, y + 84, (255, 255, 255, int(255 * min(1.0, 4 * ph, 4 * (1 - ph)))), 16)
def sc3(t, u, D):                    # a safety rule since 1993: the year, big, on a rule sheet with a tick
    lab(t, 440, 420, L['std'], u / 0.6, YEL, 104)
    t.rr(250, 800, 650, 1340, 24, CREAM, 6)
    k = ease(min(1.0, u / 0.3))
    t.text(450, 960, '1993', int(132 * (0.7 + 0.3 * k)), DARK + (255,), 0, font=F_EN)
    for q, y in enumerate((1080, 1140, 1200)): t.line([(310, y), (590 - 50 * (q % 2), y)], DARK + (255,), 10)
    t.ell(590, 1270, 54, 54, GREEN, 6)
    t.line([(564, 1272), (584, 1292), (618, 1250)], (255, 255, 255, 255), 14)
def sc4(t, u, D):                    # that's why almost every cap has one: the first picture again. The loop
    lab(t, 440, 420, L['why'], u / 0.6, YEL, 110)
    bigcap(t, 440, 800, u)

SCENES = [sc0, sc1, sc2, sc3, sc4]
MATI = [0, 2, 1, 3, 0]
