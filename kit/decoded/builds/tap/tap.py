# Build "What if you never turn off a tap? #5" (What-if series, decoded cartoon engine, Dec 26 2026).
# Facts: a running kitchen tap pours out about 9 litres a minute (CCW, "9 litres per minute is used with a running tap");
# NSW's water utility gives 16 litres a minute for a running tap, so the video uses only the lower figure. 9 L x 60 = 540 L
# an hour (three 180-litre baths), 9 x 1,440 = 12,960 L a day ("more than twelve thousand"), and 9 x 10,080 = 90,720 L a week
# ("more than ninety thousand"). The water was treated and pumped to the house first, and the bill is paid for every litre.
# The bath size (about 180 litres) is a round figure, said as "about".
AUTO_FOLLOW = True
NEXT = {'en': 'PART 6 NEXT', 'ar': 'الجزء 6 بكرا'}
ANCHORS = {'en': [0, 8, 29, 42, 59, 90, 105, 139],
           'ar': [0, 13, 19, 29, 39, 56, 72, 89]}
EVENTS = {'en': dict(min1='minute', lit='litres', hour='hour.', day='day.', week='week.', bill='bill', twenty='twenty'),
          'ar': dict(min1='الدقيقة', lit='لترات', hour='ساعة', day='يوم', week='أسبوع', bill='فاتورتها', twenty='لعشرين')}
LABELS = {
 'en': dict(q='FOREVER?', min1='ONE MINUTE', lit='9 LITRES!', hour='ONE HOUR!', day='ONE DAY!', week='ONE WEEK!',
            bill='THE BILL!', would='WOULD YOU?'),
 'ar': dict(q='ما تسكّرها؟', min1='دقيقة وحدة', lit='تسع لترات!', hour='ساعة!', day='يوم كامل!', week='أسبوع!',
            bill='الفاتورة!', would='تتركها؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70); CAR = (120, 200, 255)
WATER = (90, 170, 255); DARK = (60, 64, 76); CHROME = (200, 205, 215)

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, ding(0.08)); a.put(EVT['min1'], tick(0.2)); a.put(EVT['lit'], tick(0.25))
    a.put(EVT['hour'], thud(0.2)); a.put(EVT['day'], thud(0.25)); a.put(EVT['week'], thud(0.3))
    a.put(EVT['bill'], tick(0.2)); a.put(EVT['twenty'], ding(0.1)); a.put(SC[-2], ding(0.08))
def faucet(t):
    t.rr(410, 640, 470, 760, 14, CHROME, 6)
    t.rr(360, 740, 520, 800, 26, CHROME, 6)
def stream(t, u, n=6):
    for k in range(n):
        y = 820 + (u * 400 + k * 90) % 360
        t.ell(440, y, 12, 18, WATER, 2)
def sc0(t, u, D):                    # hook: the tap runs in frame 1, the question
    lab(t, 440, 420, L['q'], u / 0.6, YEL, 120)
    faucet(t); stream(t, u)
    t.rr(160, 1200, 720, 1340, 40, STEEL, 6)
def sc1(t, u, D):                    # the first minute: one drop, nothing seems to happen
    lab(t, 440, 420, L['min1'], u / 0.6, YEL, 104)
    faucet(t); stream(t, u, 2)
    t.rr(300, 1200, 580, 1340, 40, STEEL, 6)
    t.ell(440, 1190 - (u * 80) % 80, 12, 16, WATER, 2)
def sc2(t, u, D):                    # more than nine litres every minute: a bucket fills
    lab(t, 440, 420, L['lit'], u / 0.6, CAR, 104)
    t.rr(330, 1040, 550, 1320, 30, STEEL, 6)
    t.rr(344, 1306 - 240 * min(1.0, u), 536, 1306, 20, WATER, 0, False)
    stream(t, u, 3)
def sc3(t, u, D):                    # one hour: three bathtubs
    lab(t, 440, 420, L['hour'], u / 0.6, YEL, 104)
    for k, x in enumerate([200, 440, 680]):
        t.rr(x - 110, 1080, x + 110, 1340, 40, (235, 235, 240), 6)
        t.rr(x - 92, 1322 - 200 * min(1.0, u), x + 92, 1322, 30, WATER, 0, False)
def sc4(t, u, D):                    # one whole day: a house, the water goes straight down the drain
    lab(t, 440, 420, L['day'], u / 0.6, YEL, 104)
    house(t, 440, 1440, 420, u=u)
    burst(t, 440, 1180, u, CAR, 10, 40, 110)
def sc5(t, u, D):                    # one week: the calendar fills
    lab(t, 440, 420, L['week'], u / 0.6, YEL, 104)
    calendar(t, 440, 1140, 'WEEK', min(1.0, u * 1.3))
def sc6(t, u, D):                    # the crazy part: the bill
    lab(t, 440, 420, L['bill'], u / 0.6, RED, 104)
    money(t, 440, 1140, '$', min(1.0, u))
def sc7(t, u, D):                    # payoff: the tap again, a child counting to twenty
    lab(t, 440, 420, L['would'], u / 0.6, YEL, 104)
    faucet(t); stream(t, u, 4)
    kid(t, 460, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
