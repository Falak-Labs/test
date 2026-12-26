# Build "The tiny hole in your pen cap can save a life #3" (Hidden feature test, the 15-second video, decoded engine, Dec 26 2026).
# Facts (checked Dec 26): the hole lets air pass if someone swallows or breathes in the cap (Snopes, quoting BIC's vented caps);
# the international standard ISO 11540 for pen caps children may swallow dates from 1993 (Britain had BS 7272 from 1990).
# The video says "almost every pen cap": the standard lets a cap have no hole if it is too big to be swallowed.
AUTO_FOLLOW = True
NEXT = {'en': 'HIDDEN FEATURE 4 NEXT', 'ar': 'ميزة مخفية 4 بكرا'}
ANCHORS = {'en': [0, 11, 24, 32],
           'ar': [0, 8, 14, 21]}
EVENTS = {'en': dict(chew='chew', air='air', yr='1993'),
          'ar': dict(chew='يعَضّونه', air='الهوا', yr='ألف')}
LABELS = {
 'en': dict(q='HIDDEN JOB?', chew='CHOKING RISK', air='AIR GETS THROUGH', std='SAFETY RULE'),
 'ar': dict(q='وظيفة مخفية؟', chew='خطر الاختناق', air='الهوا يمرّ', std='شرط أمان'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); RED = (230, 70, 70); CAR = (120, 200, 255)
CAP = (50, 60, 120); DARK = (60, 64, 76); CREAM = (250, 250, 240)

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, ding(0.1)); a.put(EVT['chew'], thud(0.2)); a.put(EVT['air'], tick(0.2)); a.put(EVT['yr'], ding(0.1))
    a.put(SC[-2], ding(0.08))
def cap(t, cx, top, bot, w=120, col=CAP, hole=True, ring=0):
    t.rr(cx - w / 2, top, cx + w / 2, bot, 40, col, 6)
    if hole:
        t.ell(cx, top + 70, 22, 22, DARK, 3)
        if ring: t.ell(cx, top + 70, 22 + ring, 22 + ring, YEL, 0, False)
def sc0(t, u, D):                    # hook: a pen cap, the hole already ringed and pulsing in frame 1
    lab(t, 440, 420, L['q'], u / 0.6, YEL, 120)
    cap(t, 440, 880, 1320, 160, CAP, True, 0)
    r = 28 + 10 * abs(math.sin(u * 6))
    t.ell(440, 950, r, r, YEL, 0, False)
    t.ell(440, 950, 22, 22, DARK, 3)
    for k in range(3):
        x = 300 + (u * 300 + k * 90) % 300
        arrow(t, x, 950, x + 60, 950, CAR, 10)
def sc1(t, u, D):                    # a child chews the cap; the cap slides toward the throat
    lab(t, 440, 420, L['chew'], u / 0.6, RED, 104)
    kid(t, 300, 1440, (250, 200, 80), s=0.66)
    cap(t, 300 + min(1.0, u) * 60, 920 - min(1.0, u) * 80, 1080 - min(1.0, u) * 80, 90, CAP, False)
    t.rr(360, 880, 560, 1300, 60, (230, 180, 170), 5)
def sc2(t, u, D):                    # the hole keeps the air moving: blue arrows pass through it
    lab(t, 440, 420, L['air'], u / 0.6, CAR, 104)
    t.rr(330, 860, 550, 1320, 60, (240, 240, 245), 6)
    cap(t, 440, 1000, 1160, 150, CAP, True, 0)
    for k in range(3):
        x = 150 + (u * 280 + k * 120) % 280
        arrow(t, x, 1080 + k * 40, x + 180, 1080 + k * 40, CAR, 14)
def sc3(t, u, D):                    # the rule since 1993: a big year on a rule sheet, then back to the cap
    lab(t, 440, 420, L['std'], u / 0.6, YEL, 104)
    t.rr(260, 860, 620, 1400, 24, CREAM, 6)
    t.text(440, 1080, '1993', 150, DARK, font=BIG)
    t.line([(320, 1260), (560, 1260)], DARK + (255,), 10)
    t.line([(320, 1320), (500, 1320)], DARK + (255,), 10)

SCENES = [sc0, sc1, sc2, sc3]
MATI = [0, 2, 1, 3]
