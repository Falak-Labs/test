# Build 227: "Why is a popsicle frozen on a stick? #9" (question series, decoded cartoon engine, Dec 22 2026 midday run).
# EN 37.3 s, AR 37.5 s before the speed-up. Facts: Frank Epperson, 11 years old, 1905, California; he left soda powder
# mixed with water and its stirring stick outside overnight; it froze around the stick (NPR and history.com accounts).
ANCHORS = {'en': [0, 8, 16, 39, 53, 60, 69, 75, 86, 99],
           'ar': [0, 5, 12, 32, 42, 46, 51, 54, 61, 69]}
EVENTS = {'en': dict(cold='freezing', pour='poured', stick='pushed', freeze='freezer', out='pulled'),
          'ar': dict(cold='البرد', pour='نصب', stick='ندخل', freeze='الفريزر', out='نطلعه،')}
LABELS = {
 'en': dict(hook='WHY A STICK?', kid='11 YEARS OLD!', y1905='1905', froze='IT FROZE!', make="HOW IT'S MADE",
            pour='1  POUR', stick='2  STICK', freeze='3  FREEZE', out='4  POP OUT', part='PART #10 NEXT', q='FOLLOW!'),
 'ar': dict(hook='ليش عصاية؟', kid='عمره 11 سنة!', y1905='1905', froze='تجمّد!', make='كيف تنصنع',
            pour='1  صبّ', stick='2  ادخل العصاية', freeze='3  جمّد', out='4  طلّعه', part='الجزء 10 بكرا', q='تابعنا!'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
PAPER = (240, 200, 90); METAL = (190, 200, 220); DARK = (120, 130, 150); ICE = (200, 235, 250); STICK = (226, 178, 110)

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['cold'], tick(0.3)); a.put(EVT['pour'], tick(0.3)); a.put(EVT['stick'], thud(0.25))
    a.put(EVT['freeze'], tick(0.25)); a.put(EVT['out'], ding(0.1)); a.put(SC[9], ding(0.08))
def stickpop(t, cx, cy, s=1.0, ice=False):
    t.rr(cx - 14 * s, cy - 230 * s, cx + 14 * s, cy + 80 * s, 14, STICK, 5)
    if ice: t.rr(cx - 150 * s, cy - 120 * s, cx + 150 * s, cy + 120 * s, 60, ICE, 6)

def sc0(t, u, D):                    # hook: a popsicle already half out of the ice
    stickpop(t, 460, 1100, 1.4, True)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 110)

def sc1(t, u, D):                    # eleven years old
    lab(t, 440, 700, L['kid'], u / 0.6, (255, 214, 60), 96)
    kid(t, 460, 1480, (250, 200, 80), s=0.9)

def sc2(t, u, D):                    # 1905: a cup left outside
    lab(t, 440, 700, L['y1905'], u / 0.6, (255, 214, 60), 110)
    calendar(t, 460, 1050, '1905', min(1, u / 0.8))
    t.rr(360, 1280, 560, 1440, 20, (150, 190, 230), 6)

def sc3(t, u, D):                    # froze around the stick
    lab(t, 440, 700, L['froze'], u / 0.6, (120, 200, 255), 96)
    stickpop(t, 460, 1100, 1.2, True)
    if u > 0.8: stamp(t, 460, 1470, 'BRR!', (u - 0.8) / 0.6, (60, 140, 230), -6)

def sc4(t, u, D):
    lab(t, 440, 700, L['make'], u / 0.6, (255, 214, 60), 96)
    t.rr(260, 1180, 660, 1420, 30, (240, 240, 235), 6)

def sc5(t, u, D):                    # the sweet mix poured into a mould
    lab(t, 440, 700, L['pour'], u / 0.6, (255, 214, 60), 96)
    t.rr(260, 1180, 660, 1420, 30, (240, 240, 235), 6)
    t.rr(290, 1260, 630, 1400, 22, (226, 120, 160), 4)

def sc6(t, u, D):                    # a stick is pushed in
    lab(t, 440, 700, L['stick'], u / 0.6, (255, 214, 60), 90)
    t.rr(260, 1180, 660, 1420, 30, (240, 240, 235), 6)
    t.rr(440, 1000, 480, 1400 - 100 * (1 - ease(min(1, u / 1.0))), 14, STICK, 5)

def sc7(t, u, D):                    # into the freezer
    lab(t, 440, 700, L['freeze'], u / 0.6, (255, 214, 60), 96)
    t.rr(140, 1040, 780, 1440, 40, (210, 225, 240), 6)
    t.rr(160, 1060, 760, 1420, 26, ICE, 4)

def sc8(t, u, D):                    # pulled out and slides off
    lab(t, 440, 700, L['out'], u / 0.6, (255, 214, 60), 96)
    stickpop(t, 460, 1040 + 200 * ease(min(1, u / 1.2)), 1.2, True)

def sc9(t, u, D):
    follow_card(t, u)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2]
