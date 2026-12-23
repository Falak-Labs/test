# Build "Why did cans wait forty-eight years for an opener? #11" (question series, decoded cartoon engine, Dec 23 2026).
# Facts: Peter Durand patented the tin-plated iron can in 1810 (no opener came with it); Ezra Warner patented the
# first can opener, a cutting wheel that rolls round the lid, in 1858. Sources: Smithsonian, Google Arts & Culture.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 12 NEXT', 'ar': 'الجزء 12 بكرا'}
ANCHORS = {'en': [0, 9, 18, 36, 46, 75],
           'ar': [0, 10, 15, 26, 38, 61]}
EVENTS = {'en': dict(hit='hammer', wheel='cuts'),
          'ar': dict(hit='بالمطرقة', wheel='عجلة')}
LABELS = {
 'en': dict(hook='WHY SO LATE?', first='CAN FIRST!', year='1810', hammer='HAMMER!', year2='1858', wheel='WHEEL!',
            payoff='THE OPENER!'),
 'ar': dict(hook='ليش متأخرة؟', first='العلبة أول!', year='1810', hammer='مطرقة!', year2='1858', wheel='عجلة!',
            payoff='الفتّاحة!'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
TIN = (176, 186, 204); TIN_D = (120, 130, 150); RED = (230, 70, 70)

def lab(t, cx, cy, txt, k, col=(255, 214, 60), size=90, rot=0, maxw=740):
    w = t.d.textlength(txt, font=F(BIG, size * S)) / S
    if w > maxw: size = int(size * maxw / w)
    label(t, cx, cy, txt, k, col, size, rot)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['hit'], thud(0.3)); a.put(EVT['wheel'], tick(0.25))
    a.put(SC[-2], ding(0.08))
def can(t, cx, by, w=280, h=360, lid=True):
    x0, x1 = cx - w / 2, cx + w / 2
    t.rr(x0, by - h, x1, by, 22, TIN, 6)
    t.rr(x0 + 10, by - h + 30, x1 - 10, by - h + 90, 10, TIN_D, 4)
    if lid: t.ell(cx, by - h, w / 2, 26, (200, 205, 215), 5)
def wheel(t, cx, cy, r, ang):
    t.ell(cx, cy, r, r, (200, 205, 215), 6)
    for k in range(4):
        a = ang + k * math.pi / 2
        t.line([(cx, cy), (cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8)], TIN_D + (255,), 8)

def sc0(t, u, D):                    # hook: a closed can, a big question
    can(t, 460, 1400)
    lab(t, 440, 700, L['hook'], u / 0.6, (255, 214, 60), 104)
def sc1(t, u, D):                    # the can came first
    lab(t, 440, 700, L['first'], u / 0.6, (255, 214, 60), 100)
    can(t, 460, 1400)
def sc2(t, u, D):                    # 1810: the tin can is patented
    lab(t, 440, 700, L['year'], u / 0.6, (255, 214, 60), 110)
    can(t, 460, 1400, lid=False)
def sc3(t, u, D):                    # no opener: a hammer and a chisel
    lab(t, 440, 700, L['hammer'], u / 0.6, (255, 214, 60), 100)
    can(t, 420, 1420, 280, 300)
    t.thick([(660, 1040 + 40 * math.sin(u * 9)), (560, 1250)], (150, 110, 70), 40)
    if u > 0.5: stamp(t, 430, 1000, 'BANG!', (u - 0.5) / 0.6, (230, 50, 60), -10)
def sc4(t, u, D):                    # 1858: the cutting wheel
    lab(t, 440, 700, L['year2'], u / 0.6, (255, 214, 60), 110)
    lab(t, 440, 840, L['wheel'], u / 0.8, (120, 200, 255), 92)
    can(t, 420, 1420, 300, 320)
    wheel(t, 600, 1080, 90, u * 4)
def sc5(t, u, D):                    # the payoff: the opener cuts the lid, loop back to the question
    lab(t, 440, 700, L['payoff'], u / 0.6, (255, 214, 60), 104)
    can(t, 420, 1420, 300, 320)
    wheel(t, 420, 1100, 110, u * 5)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5]
MATI = [1, 0, 2, 3, 0, 2]
