# Build 226: "Why does a Slinky walk down the stairs? #8" (question series, decoded cartoon engine, Dec 22 2026 midday run).
# EN 42.4 s, AR 43.9 s before the speed-up. Facts: Richard James, a navy engineer, 1943, a spring fell off a shelf and walked.
ANCHORS = {'en': [0, 8, 17, 37, 55, 62, 72, 82, 90, 105, 116],
           'ar': [0, 5, 10, 25, 36, 40, 48, 55, 62, 74, 82]}
EVENTS = {'en': dict(fall='fell', wire='coiled', crimp='crimped', walk='simple:'), 'ar': dict(fall='وقع', wire='ينلف', crimp='تنضغط', walk='والمشي')}
LABELS = {
 'en': dict(hook='WHY STAIRS?', toy='NOT A TOY!', y1943='1943', fall='IT WALKED!', make="HOW IT'S MADE",
            wire='1  COIL WIRE', crimp='2  CRIMP', tight='3  PRESS', walk='DOWN THE STAIRS!', part='PART #9 TOMORROW', q='WHY POPSICLE?'),
 'ar': dict(hook='ليش ينزل؟', toy='مو لعبة!', y1943='1943', fall='مشى!', make='كيف تنصنع',
            wire='1  لفّ السلك', crimp='2  اضغط', tight='3  شدّ', walk='ينزل الدرج!', part='الجزء 9 بكرا', q='ليش البوبسيكل؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
PAPER = (240, 200, 90); METAL = (190, 200, 220); DARK = (120, 130, 150); ICE = (200, 235, 250); STICK = (226, 178, 110)

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['fall'], thud(0.35)); a.put(EVT['wire'], tick(0.3)); a.put(EVT['crimp'], tick(0.3))
    a.put(EVT['walk'], tick(0.25)); a.put(SC[8] + 0.4, thud(0.2)); a.put(SC[9] + 0.5, ding(0.08)); a.put(SC[10], ding(0.1))
def spring(t, cx, cy, n, w=40, h=18, col=METAL):
    for i in range(n): t.ell(cx, cy + i * 22, w, h, col, 4)

def sc0(t, u, D):                    # hook: a coiled spring, already bouncing
    spring(t, 460, 1020, 9, 120, 40)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):
    lab(t, 440, 700, L['toy'], u / 0.6, (255, 120, 90), 100)
    spring(t, 460, 1200, 7, 110, 36)

def sc2(t, u, D):                    # 1943, the navy
    lab(t, 440, 700, L['y1943'], u / 0.6, (255, 214, 60), 110)
    calendar(t, 460, 1050, '1943', min(1, u / 0.8))
    t.rr(240, 1400, 680, 1480, 18, DARK, 5)

def sc3(t, u, D):                    # a spring falls off the shelf and walks
    lab(t, 440, 700, L['fall'], u / 0.6, (255, 120, 90), 96)
    t.rr(120, 1000, 380, 1030, 12, DARK, 5)
    spring(t, 420, 1040 + 240 * ease(min(1, u / 1.0)), 4, 60, 22)

def sc4(t, u, D):
    lab(t, 440, 700, L['make'], u / 0.6, (255, 214, 60), 96)
    spring(t, 460, 1200, 5, 90, 28)

def sc5(t, u, D):                    # flat wire coiled round and round
    lab(t, 440, 700, L['wire'], u / 0.6, (255, 214, 60), 96)
    t.line([(160, 1240), (760, 1240)], METAL, 12)
    for i in range(int(8 * min(1, u / 1.4))): t.ell(220 + i * 65, 1240, 30, 60, METAL, 5, False)

def sc6(t, u, D):                    # both ends crimped
    lab(t, 440, 700, L['crimp'], u / 0.6, (255, 214, 60), 96)
    spring(t, 460, 1200, 5, 100, 30)
    t.rr(340, 1140, 380, 1260, 8, DARK, 4); t.rr(540, 1140, 580, 1260, 8, DARK, 4)

def sc7(t, u, D):                    # pressed into a tight spring
    lab(t, 440, 700, L['tight'], u / 0.6, (255, 214, 60), 96)
    spring(t, 460, 1160, 7, 100, 24)

def sc8(t, u, D):                    # each loop falls onto the step below
    lab(t, 440, 700, L['walk'], u / 0.6, (255, 214, 60), 96)
    for i in range(4): t.rr(160 + i * 150, 1380 - i * 90, 300 + i * 150, 1420 - i * 90, 6, DARK, 4)
    spring(t, 240 + 150 * min(3, int(u * 2.5)), 1100, 3, 60, 18)

def sc9(t, u, D):                    # part nine teaser
    lab(t, 440, 700, L['part'], u / 0.6, (255, 214, 60), 80)
    t.rr(220, 1120, 680, 1280, 40, (240, 210, 240), 6)
    lab(t, 440, 1470, L['q'], (u - 0.6) / 0.6, (255, 255, 255), 74)

def sc10(t, u, D):
    follow_card(t, u)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 0]
