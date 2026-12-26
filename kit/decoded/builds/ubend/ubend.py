# Build "Why is the pipe under your sink bent like a U? #14" (Why series, decoded cartoon engine, Dec 26 2026).
# Facts: a U-bend (P-trap) keeps a little water in its bend after each use; that water is an air seal that stops sewer gas
# from passing from the drain pipes back into the building (Wikipedia, "P-trap"; a plumbing guide on the water seal).
# If the water dries out, the trap no longer seals and the smell comes up. Built for the playbook's "Why = the object" shape:
# no year, no person and no city in the first 12 seconds.
AUTO_FOLLOW = True
NEXT = {'en': 'PART 15 NEXT', 'ar': 'الجزء 15 بكرا'}
ANCHORS = {'en': [0, 11, 22, 32, 50, 67, 82, 100],
           'ar': [0, 9, 19, 29, 40, 49, 57, 68]}
EVENTS = {'en': dict(leaks='leaks', water='water', seal='seal', gas='gas', dry='dries', crazy='crazy', guess='guessed'),
          'ar': dict(leaks='التسريب', water='موية', seal='ختم', gas='غاز', dry='نشفت', crazy='والمفاجأة', guess='تتوقع')}
LABELS = {
 'en': dict(q='U BEND?', guess='LEAKS?', water='WATER IN IT', gas='SEWER GAS!', seal='AIR SEAL!', dry='DRIES OUT!',
            crazy='NO MOVING PARTS!', would='GUESSED?'),
 'ar': dict(q='ليش؟', guess='تسريب؟', water='موية واقفة', gas='غاز!', seal='ختم هوا!', dry='نشفت!',
            crazy='بدون حركة!', would='توقّعت؟'),
}
from safe import tick
exec(open(os.path.join(HERE, 'props.py')).read())
YEL = (255, 214, 60); STEEL = (150, 155, 170); RED = (230, 70, 70); CAR = (120, 200, 255)
WATER = (90, 170, 255); DARK = (60, 64, 76); GREY = (170, 170, 180)
LAB_Y = 420

def lab(t, cx, cy, txt, k, col=YEL, size=90, rot=0, maxw=740):
    # pinned to the finished picture inside the phone safe area (engine: slabel); see the playbook, rule 7
    slabel(t, txt, k, col, size * 1.2)
def sfx(a):
    a.put(0.1, thud(0.3)); a.put(EVT['water'], tick(0.2)); a.put(EVT['seal'], ding(0.1))
    a.put(EVT['gas'], tick(0.2)); a.put(EVT['dry'], thud(0.25)); a.put(EVT['crazy'], ding(0.1))
    a.put(EVT['guess'], tick(0.2)); a.put(SC[-2], ding(0.08))
def pipe_u(t, water_top=None):
    pts = [(300, 880), (300, 1240), (580, 1240), (580, 880)]
    t.thick(pts, STEEL, 58)
    if water_top is not None:
        t.rr(322, water_top, 558, 1222, 30, WATER, 0, False)
def sc0(t, u, D):                    # hook: a dry U-bend in frame 1, a drop falls into it
    lab(t, 440, LAB_Y, L['q'], u / 0.6, YEL, 120)
    pipe_u(t)
    t.ell(440, 700 + (u * 500) % 420, 12, 18, WATER, 2)
def sc1(t, u, D):                    # the wrong guess: "it just catches leaks", crossed out
    lab(t, 440, LAB_Y, L['guess'], u / 0.6, CAR, 104)
    pipe_u(t)
    t.ell(440, 1010, 26, 34, WATER, 3)
    t.line([(380, 960), (500, 1080)], RED, 18); t.line([(500, 960), (380, 1080)], RED, 18)
def sc2(t, u, D):                    # the water sits in the bend
    lab(t, 440, LAB_Y, L['water'], u / 0.6, YEL, 104)
    pipe_u(t, water_top=1120 - 8 * min(1.0, u))
def sc3(t, u, D):                    # the sewer gas wants to climb the drain
    lab(t, 440, LAB_Y, L['gas'], u / 0.6, YEL, 104)
    pipe_u(t, water_top=1120)
    for k in range(4):
        y = 1180 - (u * 300 + k * 90) % 300
        t.ell(160 + k * 30, y, 26, 20, GREY, 0, False)
    arrow(t, 300, 1040, 300, 820, RED, 16)
def sc4(t, u, D):                    # the water blocks it: an air seal
    lab(t, 440, LAB_Y, L['seal'], u / 0.6, YEL, 104)
    pipe_u(t, water_top=1120)
    burst(t, 440, 1180, u, YEL, 10, 40, 110)
def sc5(t, u, D):                    # the water dries out, the smell comes up into the kitchen
    lab(t, 440, LAB_Y, L['dry'], u / 0.6, RED, 104)
    pipe_u(t, water_top=1120 + 90 * min(1.0, u))
    arrow(t, 440, 1020, 440, 760, RED, 18)
def sc6(t, u, D):                    # the crazy part: no moving parts, the whole sewer stays out
    lab(t, 440, LAB_Y, L['crazy'], u / 0.6, YEL, 100)
    pipe_u(t, water_top=1120)
    gear(t, 440, 1060, 200, u * 0.4, GREY, 12)
    t.line([(330, 950), (550, 1170)], RED, 24); t.line([(550, 950), (330, 1170)], RED, 24)
def sc7(t, u, D):                    # payoff: would you have guessed it? back to the bend of frame 1
    lab(t, 440, LAB_Y, L['would'], u / 0.6, YEL, 104)
    pipe_u(t, water_top=1120)
    kid(t, 460, 1440, (250, 200, 80), s=0.66)

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7]
MATI = [0, 2, 1, 3, 0, 2, 1, 3]
