"""Episode 166 - the green wave (traffic lights timed so a car driving at the right speed meets one green after another: the
lights run on one shared clock; each green starts later by distance / speed, e.g. 400 m at 50 km/h = 28.8 s, about 29 s; cars
travel in a group (a platoon) and a short green lets only a few through, so engineers draw a time-distance diagram and look for the
widest green band, about half the cycle in a good plan; bikes are slower than cars, so a street in Copenhagen times its lights
for bikes at 20 km/h and has a green wave about 2.5 km long - the researched entry in kit/series/LINEUP.md).  v2 look, look-3 finish.
Made-up people and cars, no brands.

Sets: street (hook: a car drives along four lights that turn green one by one; break1: a car stops at one red light and three lights
ahead wait with a "?"; cta: lights green + a sonar ping; closer: cruising on a green wave), clock (fix1: one clock wired to four
lights that switch together; reveal: the same clock, each green starts as a car arrives), delay (break2: two lights go red together
and the car reaches the second one on red; fix2: the delay formula 29 s = 400 m / 50 km/h), band (break3: a platoon at a short
green, three cars through; fix3: time-distance diagram with the widest green band and a half-green cycle), bike (break4: a car
wave runs past and a slow bike meets red; fix4: lights timed for a bike, a Danish flag and a 20 sign), stat (a row of lights with a
wave), tag (a car stops at a green light, a queue honks).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark
from spamfilter import tdraw, twidth  # noqa: F401
from bik.v2set import skyline_night

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
RL, AL, GL = "#EF4444", "#FBBF24", "#34D399"
PANEL = (50, 560, 980, 640)
GY = 1090            # the curb: the poles stand here
LANE = 1162          # the car lane


# ---------------------------------------------------------------------------------------------- icons
def signal(c, x, y, s=1.0, g=0.0, r=0.0, am=0.0, a=1.0):
    """A traffic light on a pole, (x, y) = foot of the pole; 64 wide and about 340 tall at s = 1. g / r / am 0..1 = lamp lit."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-30, -12, 60, 12, 5), P("#334155", a))
    c.drawRRect(rr(-8, -170, 16, 162, 4), P("#64748B", a))
    c.drawRRect(rr(-32, -340, 64, 176, 16), lin_paint(-32, 0, 32, 0, ["#1E293B", "#0F172A"], None, a))
    c.drawRRect(rr(-32, -340, 64, 176, 16), P("#94A3B8", 0.85 * a, stroke=4))
    for ly, col, lit in ((-300, RL, r), (-244, AL, am), (-188, GL, g)):
        c.drawCircle(0, ly, 20, P("#1F2937", a))
        k = clamp(lit)
        if k > 0.01:
            c.drawCircle(0, ly, 20, P(col, a * k))
            add_glow(c, 0, ly, 70 * k, col, 0.6 * a * k)
            c.drawCircle(-6, ly - 6, 5, P("#FFFFFF", 0.5 * a * k))
    c.restore()


def car(c, x, y, s=1.0, col="#38BDF8", a=1.0, face=1, brake=0.0, rot=0.0):
    """A small car seen from the side, (x, y) = on the road under the middle; 200 wide and 86 tall at s = 1; the front is to the right."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    c.drawRRect(rr(-96, -3, 192, 10, 5), P("#000000", 0.3 * a, blur=6))
    cab = skia.Path()
    cab.moveTo(-56, -50)
    cab.lineTo(-34, -86)
    cab.lineTo(34, -86)
    cab.lineTo(64, -50)
    cab.close()
    c.drawPath(cab, lin_paint(0, -86, 0, -50, [shade(col, 0.1), shade(col, -0.2)], None, a))
    w1, w2 = skia.Path(), skia.Path()
    w1.moveTo(-46, -54)
    w1.lineTo(-31, -80)
    w1.lineTo(-3, -80)
    w1.lineTo(-3, -54)
    w1.close()
    w2.moveTo(5, -54)
    w2.lineTo(5, -80)
    w2.lineTo(31, -80)
    w2.lineTo(53, -54)
    w2.close()
    for pth in (w1, w2):
        c.drawPath(pth, P("#BAE6FD", 0.92 * a))
    c.drawRRect(rr(-100, -52, 200, 40, 14), lin_paint(0, -52, 0, -12, [shade(col, 0.2), col, shade(col, -0.25)], None, a))
    c.drawRRect(rr(-100, -52, 200, 40, 14), P("#0B1030", 0.35 * a, stroke=3))
    c.drawRRect(rr(86, -44, 14, 12, 4), P("#FEF3C7", a))
    c.drawRRect(rr(-102, -44, 12, 12, 4), P(mix("#7F1D1D", "#FF3B3B", clamp(brake)), a))
    if brake > 0.01:
        add_glow(c, -100, -38, 46 * brake, "#FF3B3B", 0.7 * a * brake)
    for wx in (-58, 58):
        c.drawCircle(wx, -16, 20, P("#0B0F1A", a))
        c.drawCircle(wx, -16, 11, P("#94A3B8", a))
        for k in range(3):
            an = rot + k * math.pi / 3
            c.drawLine(wx - math.cos(an) * 10, -16 - math.sin(an) * 10, wx + math.cos(an) * 10, -16 + math.sin(an) * 10, P("#475569", a, stroke=3))
    c.restore()


def bike(c, x, y, s=1.0, a=1.0, face=1, rot=0.0, col=PINK, shirt=GOLD):
    """A bike with a rider, (x, y) = ground under the middle; about 150 wide and 180 tall at s = 1; the front is to the right."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    c.drawRRect(rr(-70, -3, 140, 8, 4), P("#000000", 0.28 * a, blur=6))
    for wx in (-52, 52):
        c.drawCircle(wx, -34, 32, P("#E2E8F0", a, stroke=6))
        for k in range(3):
            an = rot + k * math.pi / 3
            c.drawLine(wx - math.cos(an) * 28, -34 - math.sin(an) * 28, wx + math.cos(an) * 28, -34 + math.sin(an) * 28,
                       P("#94A3B8", 0.8 * a, stroke=2))
    fr = P(col, a, stroke=7)
    for x0, y0, x1, y1 in ((-52, -34, -8, -34), (-8, -34, 34, -80), (-52, -34, -22, -82), (-22, -82, 34, -80), (-8, -34, -22, -82),
                           (34, -80, 52, -34), (34, -80, 30, -96), (30, -96, 46, -96)):
        c.drawLine(x0, y0, x1, y1, fr)
    px, py = -8 + 16 * math.cos(rot * 2), -34 + 16 * math.sin(rot * 2)
    c.drawLine(-22, -88, px, py, P("#1F2538", a, stroke=12))
    c.drawLine(-22, -92, 14, -130, P(shirt, a, stroke=22))
    c.drawLine(14, -130, 36, -98, P("#E8B48A", a, stroke=9))
    c.drawCircle(22, -152, 16, P("#E8B48A", a))
    c.drawArc(R(6, -170, 32, 32), 180, 180, True, P("#EF4444", a))
    c.restore()


def road(c, y=GY, x0=50, x1=1030, h=96, a=1.0):
    c.drawRect(R(x0, y, x1 - x0, h), lin_paint(0, y, 0, y + h, ["#2E374E", "#1B2133"], None, a))
    c.drawRect(R(x0, y - 6, x1 - x0, 8), P("#64748B", a))
    for i in range(int((x1 - x0) / 90)):
        c.drawRect(R(x0 + 24 + i * 90, y + h * 0.5 - 3, 46, 6), P("#E2E8F0", 0.4 * a))


def clock(c, x, y, r, ang=0.0, a=1.0, k=1.0):
    """A round wall clock with one red sweeping hand; ang = turns."""
    if a <= 0.01 or k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawCircle(0, 10, r, P("#000000", 0.3 * a, blur=12))
    c.drawCircle(0, 0, r, P("#F1F5F9", a))
    c.drawCircle(0, 0, r, P("#475569", a, stroke=10))
    for i in range(12):
        an = math.radians(i * 30 - 90)
        big = i % 3 == 0
        c.drawLine(math.cos(an) * r * (0.76 if big else 0.84), math.sin(an) * r * (0.76 if big else 0.84),
                   math.cos(an) * r * 0.92, math.sin(an) * r * 0.92, P("#1E293B", a, stroke=7 if big else 3))
    an = math.radians(-60)
    c.drawLine(0, 0, math.cos(an) * r * 0.5, math.sin(an) * r * 0.5, P("#1E293B", a, stroke=8))
    an = math.radians(ang * 360 - 90)
    c.drawLine(0, 0, math.cos(an) * r * 0.78, math.sin(an) * r * 0.78, P("#EF4444", a, stroke=6))
    c.drawCircle(0, 0, 9, P("#1E293B", a))
    c.restore()


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=6, head=18):
    ang = math.atan2(y1 - y0, x1 - x0)
    c.drawLine(x0, y0, x1 - math.cos(ang) * head * 0.6, y1 - math.sin(ang) * head * 0.6, P(col, a, stroke=w))
    poly(c, [(x1, y1), (x1 - math.cos(ang - 0.45) * head, y1 - math.sin(ang - 0.45) * head),
             (x1 - math.cos(ang + 0.45) * head, y1 - math.sin(ang + 0.45) * head)], col, a)


def cartpos(t, start, accel=800.0, vmax=520.0):
    """Distance covered since a start at `start`: constant acceleration up to vmax, then constant speed."""
    u = t - start
    if u <= 0:
        return 0.0
    t1 = vmax / accel
    if u < t1:
        return 0.5 * accel * u * u
    return 0.5 * accel * t1 * t1 + vmax * (u - t1)


# ---------------------------------------------------------------------------------------------- the episode
class GreenWave(Mix, EpisodeV2):
    BUILD_NO = 166
    LOOK = 3
    FIRST_SET = "street"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "GREEN WAVE", "ar_sa": "موجة خضراء"}
    EMPH = {"en": ["GREEN", "WAVE", "CLOCK", "STEP", "RED", "LATER", "DISTANCE", "SPEED", "TWENTY-NINE", "FIFTY", "GROUP", "SHORT",
                   "WIDEST", "HALF", "BIKES", "COPENHAGEN", "TWENTY", "FOLLOW", "CONGRATS", "YOURSELF", "SONAR"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["خضراء", "تخضر", "ساعة", "حمراء", "يتأخر", "المسافة", "السرعة", "خمسين", "عشرين",
                                                    "مجموعة", "القصير", "أعرض", "الدراجات", "كوبنهاغن", "تابعنا", "مبروك", "بنفسك",
                                                    "السونار", "موجة", "أخضر"]]}
    KEYS = {"ar_sa": {
        ("hook", "DRIVE"): "سوق", ("hook", "SPEED"): "السرعة", ("hook", "EVERY"): "كل", ("hook", "GREEN"): "خضراء",
        ("break1", "LIGHT"): "الإشارة", ("break1", "STOPS"): "توقفك", ("break1", "HOW"): "كيف", ("break1", "GREEN"): "تخضر",
        ("break1", "ANOTHER"): "ورا",
        ("fix1", "ENGINEERS"): "المهندسين", ("fix1", "LIGHTS"): "الإشارات", ("fix1", "CLOCK"): "ساعة", ("fix1", "STEP"): "بعض",
        ("break2", "CAR"): "السيارة", ("break2", "TIME"): "وقت", ("break2", "REACH"): "توصل", ("break2", "RED"): "حمراء",
        ("fix2", "LATER"): "يتأخر", ("fix2", "DELAY"): "بقدر", ("fix2", "DISTANCE"): "المسافة", ("fix2", "SPEED"): "السرعة",
        ("fix2", "FIFTY"): "بخمسين", ("fix2", "HUNDRED"): "أربعمية", ("fix2", "TWENTY"): "عشرين",
        ("break3", "CARS"): "السيارات", ("break3", "GROUP"): "مجموعة", ("break3", "SHORT"): "القصير", ("break3", "FEW"): "كم",
        ("fix3", "DRAW"): "يرسم", ("fix3", "TIME"): "الوقت", ("fix3", "DISTANCE"): "المسافة", ("fix3", "WIDEST"): "أعرض",
        ("fix3", "GOOD"): "تقريب", ("fix3", "HALF"): "نص",
        ("break4", "BIKES"): "الدراجات", ("break4", "SLOWER"): "أبطأ", ("break4", "WAVE"): "السيارات", ("break4", "STOPS"): "فتوقف",
        ("fix4", "STREET"): "شارع", ("fix4", "COPENHAGEN"): "كوبنهاغن", ("fix4", "LIGHTS"): "إشاراته", ("fix4", "BIKES"): "دراجات",
        ("fix4", "TWENTY"): "عشرين",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SONAR"): "سونار",
        ("reveal", "LIGHTS"): "الإشارات", ("reveal", "CLOCK"): "ساعة", ("reveal", "GREEN"): "أخضر", ("reveal", "ARRIVE"): "توصل",
        ("stat", "TWENTY"): "عشرين", ("stat", "TWO"): "كيلومترين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "STOPS"): "يوقف", ("tag", "GREEN"): "الأخضر"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: sonar"),
                   "stat": [("29 s", "THE GAP BETWEEN GREENS"), ("2.5 km", "COPENHAGEN'S BIKE WAVE")],
                   "L": {"name": "GREEN WAVE", "spot": "DRIVE AT THE RIGHT SPEED", "wave": "EVERY LIGHT TURNS GREEN",
                         "onec": "ONE LIGHT ALONE STOPS YOU", "howc": "HOW DO THEY TURN GREEN IN A ROW?",
                         "clockc": "ALL THE LIGHTS ON ONE CLOCK", "stepc": "SO THEY STAY IN STEP",
                         "needc": "THE CAR NEEDS TIME TO GET THERE", "redc": "IT CAN ARRIVE ON RED",
                         "latec": "EACH GREEN STARTS LATER", "delc": "DELAY = DISTANCE / SPEED",
                         "groupc": "CARS TRAVEL IN A GROUP", "shortc": "A SHORT GREEN LETS A FEW THROUGH",
                         "drawc": "DRAW TIME AGAINST DISTANCE", "bandc": "FIND THE WIDEST GREEN BAND", "halfc": "A GOOD ONE: HALF THE CYCLE",
                         "bikec": "BIKES ARE SLOWER THAN CARS", "stopc": "A CAR WAVE STOPS THEM AT EVERY LIGHT",
                         "cphc": "ONE STREET IN COPENHAGEN", "bikewc": "LIGHTS TIMED FOR BIKES",
                         "rv1": "THE LIGHTS SHARE ONE CLOCK", "rv2": "EACH GREEN STARTS AS THE CARS ARRIVE",
                         "tag1": "THE ONE THING IT CANNOT FIX", "tag2": "A CAR THAT STOPS AT GREEN",
                         "tdelay": "DELAY", "tdist": "DISTANCE", "tspeed": "SPEED", "u_m": "m", "u_kmh": "km/h", "u_s": "s",
                         "timek": "TIME", "cyclel": "ONE CYCLE", "halfl": "HALF", "same": "SAME CLOCK", "fewl": "A FEW",
                         "cph": "COPENHAGEN"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: السونار"),
                      "stat": [("29", "ثانية: الفرق بين الأخضرين"), ("2.5", "كيلومتر: موجة شارع الدراجات")],
                      "L": {"name": "موجة خضراء", "spot": "سوق بالسرعة الصح", "wave": "كل إشارة تصير خضراء",
                            "onec": "إشارة وحدة توقفك", "howc": "كيف تخضرّ واحدة ورا واحدة؟",
                            "clockc": "كل الإشارات على ساعة وحدة", "stepc": "عشان تمشي مع بعض",
                            "needc": "السيارة تحتاج وقت توصل", "redc": "ممكن توصل والإشارة حمراء",
                            "latec": "كل أخضر يتأخر", "delc": "التأخير = المسافة على السرعة",
                            "groupc": "السيارات تمشي مجموعة", "shortc": "الأخضر القصير يمرّر كم سيارة",
                            "drawc": "ارسم الوقت مقابل المسافة", "bandc": "دوّر على أعرض شريط أخضر", "halfc": "الجيد: نص الدورة",
                            "bikec": "الدراجات أبطأ من السيارات", "stopc": "وموجة السيارات توقفها عند كل إشارة",
                            "cphc": "شارع في كوبنهاغن", "bikewc": "إشارات مضبوطة للدراجات",
                            "rv1": "الإشارات على ساعة وحدة", "rv2": "كل أخضر يبدأ لما توصل السيارات",
                            "tag1": "الشي اللي ما تصلحه", "tag2": "سيارة توقف عند الأخضر",
                            "tdelay": "التأخير", "tdist": "المسافة", "tspeed": "السرعة", "u_m": "متر", "u_kmh": "كم/ساعة", "u_s": "ثانية",
                            "timek": "الوقت", "cyclel": "دورة وحدة", "halfl": "النص", "same": "نفس الساعة", "fewl": "كم سيارة",
                            "cph": "كوبنهاغن"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "drive": ("hook", "DRIVE", 0.1), "speed1": ("hook", "SPEED", 0.45), "every": ("hook", "EVERY", 0.7), "green0": ("hook", "GREEN", 0.9),
            "light1": ("break1", "LIGHT", 0.1), "stops": ("break1", "STOPS", 0.35), "how": ("break1", "HOW", 0.55),
            "green1": ("break1", "GREEN", 0.75), "another": ("break1", "ANOTHER", 0.92),
            "engineers": ("fix1", "ENGINEERS", 0.15), "lights2": ("fix1", "LIGHTS", 0.4), "clock": ("fix1", "CLOCK", 0.65),
            "step": ("fix1", "STEP", 0.9),
            "car": ("break2", "CAR", 0.12), "time": ("break2", "TIME", 0.35), "reach": ("break2", "REACH", 0.55), "red": ("break2", "RED", 0.92),
            "later": ("fix2", "LATER", 0.12), "delay": ("fix2", "DELAY", 0.25), "distance": ("fix2", "DISTANCE", 0.4),
            "speed2": ("fix2", "SPEED", 0.5), "fifty": ("fix2", "FIFTY", 0.62), "hundred": ("fix2", "HUNDRED", 0.76),
            "twenty": ("fix2", "TWENTY", 0.9),
            "cars": ("break3", "CARS", 0.15), "group": ("break3", "GROUP", 0.4), "short": ("break3", "SHORT", 0.6), "few": ("break3", "FEW", 0.9),
            "draw": ("fix3", "DRAW", 0.1), "time3": ("fix3", "TIME", 0.22), "dist3": ("fix3", "DISTANCE", 0.4),
            "widest": ("fix3", "WIDEST", 0.6), "good": ("fix3", "GOOD", 0.75), "half": ("fix3", "HALF", 0.92),
            "bikes": ("break4", "BIKES", 0.15), "slower": ("break4", "SLOWER", 0.35), "wave4": ("break4", "WAVE", 0.65),
            "stops4": ("break4", "STOPS", 0.85),
            "street": ("fix4", "STREET", 0.2), "cph": ("fix4", "COPENHAGEN", 0.4), "lights4": ("fix4", "LIGHTS", 0.6),
            "bikes4": ("fix4", "BIKES", 0.75), "twenty4": ("fix4", "TWENTY", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "sonar": ("cta", "SONAR", 0.9),
            "lights5": ("reveal", "LIGHTS", 0.12), "clock5": ("reveal", "CLOCK", 0.35), "green5": ("reveal", "GREEN", 0.6),
            "arrive5": ("reveal", "ARRIVE", 0.9),
            "n29": ("stat", "TWENTY", 0.2), "n25": ("stat", "TWO", 0.75),
            "cong2": ("closer", "CONGRATS", 0.16),
            "stops6": ("tag", "STOPS", 0.55), "green6": ("tag", "GREEN", 0.8)})
        T["g2"] = T["green1"] + 0.5
        T["g3"] = max(T["another"], T["g2"] + 0.45)
        chain(T, ["draw", "time3", "dist3"], 0.45)
        chain(T, ["widest", "good", "half"], 0.6)
        T["fix1end"] = min(T["step"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(T["twenty"] + 1.0, s("break3") - 0.5)
        T["fix3end"] = min(T["half"] + 1.0, s("break4") - 0.5)
        T["fix4end"] = min(T["twenty4"] + 1.0, e("fix4") - 0.2)
        T["s1"] = max(T["n29"], s("stat") + 1.0)
        T["s2"] = max(T["n25"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "street", 1), ("fix1", "clock", -1), ("break2", "delay", 1), ("break3", "band", -1),
                           ("break4", "bike", 1), ("cta", "street", -1), ("reveal", "clock", 1), ("stat", "stat", -1),
                           ("closer", "street", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["another"], T["fix1end"]), (T["red"], T["fix2end"]), (T["few"], T["fix3end"]), (T["stops4"], T["fix4end"])]
        self.shakes = [(T["another"] - 0.1, 0.3, 5), (T["step"], 0.3, 4), (T["red"] - 0.1, 0.3, 5), (T["twenty"], 0.3, 4),
                       (T["few"] - 0.1, 0.3, 5), (T["half"], 0.3, 4), (T["stops4"] - 0.1, 0.3, 5), (T["twenty4"], 0.3, 4),
                       (T["arrive5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["green6"], 0.3, 5),
                       (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ pieces shared by sets
    LXS = (280, 500, 720, 940)       # the four lights of the street set

    def _back(self, c, t, sky=True, road_y=GY, road_h=96):
        """The glass panel (the picture lives inside it): a night skyline and the road."""
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if sky:
            skyline_night(c, 50, 1030, road_y, seed=11, hmin=110, hmax=300, cols=("#1A1F45", "#202754", "#15193A"), lit=0.3, t=t)
        road(c, road_y, 50, 1030, road_h)
        c.restore()

    def _ping(self, c, x, y, t, t0, col=GL, r0=24, r1=90):
        u = prog(t, t0, t0 + 0.6)
        if 0.0 < u < 1.0:
            c.drawCircle(x, y, lerp(r0, r1, e_out(u)), P(col, 0.7 * (1 - u), stroke=6))

    @staticmethod
    def _sync(t, t0, per=1.8):
        """(green, red, amber) of lights that all switch together, from t0 on; red before."""
        if t < t0:
            return 0.0, 1.0, 0.0
        u = ((t - t0) % per) / per
        if u < 0.5:
            return 1.0, 0.0, 0.0
        if u < 0.6:
            return 0.0, 0.0, 1.0
        return 0.0, 1.0, 0.0

    # ------------------------------------------------------------------ set: street (hook, break1, cta, closer)
    def draw_street(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._back(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "hook":
            tc0 = s("hook") + 0.1
            v = 330.0
            kp = e_back(prog(t, tc0 - 0.15, tc0 + 0.35))
            for i, lx in enumerate(self.LXS):
                arr = tc0 + (lx - 40) / v
                g = prog(t, arr - 0.55, arr - 0.42)
                k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.3 + 0.07 * i))
                signal(c, lx, GY, 0.95 * k, g=g, r=1 - g, a=min(1.0, k * 1.5))
                self._ping(c, lx, GY - 0.95 * 188, t, arr - 0.55)
            carx = 40 + v * (t - tc0)
            car(c, carx, LANE, 0.9 * kp, a=min(1.0, kp * 1.5), rot=carx * 0.07)
        elif ph == "break1":
            tb = s("break1") + 0.05
            xs, ss = (520, 700, 850, 970), (1.05, 0.8, 0.62, 0.5)
            tg = (None, T["green1"] - 0.05, T["g2"], T["g3"])
            for i in range(4):
                k = e_back(prog(t, tb - 0.1 + 0.07 * i, tb + 0.4 + 0.07 * i))
                gi = prog(t, tg[i], tg[i] + 0.15) if tg[i] is not None else 0.0
                signal(c, xs[i], GY, ss[i] * k, g=gi, r=1 - gi, a=min(1.0, k * 1.5))
                if tg[i] is not None:
                    self._ping(c, xs[i], GY - ss[i] * 188, t, tg[i], r0=20, r1=70)
            u = prog(t, tb, T["stops"] + 0.2)
            carx = lerp(-60, 330, e_out(u))
            car(c, carx, LANE, 0.9 * e_back(prog(t, tb - 0.1, tb + 0.3)), brake=clamp((u - 0.5) * 4), rot=carx * 0.07)
            self.q(c, t, T["how"], 800, 760, 160)
        elif ph == "cta":
            for lx in self.LXS:
                signal(c, lx, GY, 0.95, g=1.0, r=0.0)
            carx = 100 + 300 * ((t - s("cta")) % 3.3)
            car(c, carx, LANE, 0.9, rot=carx * 0.07)
            for i in range(3):                                             # a sonar ping from the car: a teaser for the next build
                u = prog(t, T["sonar"] - 0.1 + 0.28 * i, T["sonar"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(carx + 40, LANE - 40, lerp(30, 260, e_out(u)), P(CYAN, 0.8 * (1 - u), stroke=6))
        else:                                                              # closer: cruising on a green wave
            for lx in self.LXS:
                signal(c, lx, GY, 0.95, g=1.0, r=0.0)
            pth = skia.Path()
            pth.moveTo(60, 700)
            for xx in range(60, 1031, 20):
                pth.lineTo(xx, 700 + 30 * math.sin((xx - t * 240) / 80.0))
            c.drawPath(pth, P(GL, 0.35, stroke=26, blur=10))
            c.drawPath(pth, P(GL, 0.95, stroke=10))
            carx = 100 + 300 * ((t - s("closer")) % 3.3)
            car(c, carx, LANE, 0.9, rot=carx * 0.07)
            for dx, dy, ss_, ph_ in ((-420, -120, 1.0, 0.0), (400, -150, 0.8, 1.7), (-380, 160, 0.7, 3.1), (430, 150, 0.9, 2.2)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_street(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 48), ("wave", T["every"], GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("onec", s("break1") + 0.1, CYAN, 46), ("howc", T["how"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["another"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["another"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: clock (fix1, reveal)
    CXS = (300, 470, 640, 810)

    def _wires(self, c, t, k):
        """Wires from the clock (540, 860) to the head of each light; light pulses run along them."""
        if k <= 0.01:
            return
        hy = 1130 - 0.62 * 340
        for i, x in enumerate(self.CXS):
            pth = skia.Path()
            pth.moveTo(540, 856)
            pth.lineTo(540, 892)
            pth.lineTo(x, 892)
            pth.lineTo(x, hy)
            c.drawPath(pth, P("#64748B", 0.9 * clamp(k), stroke=7))
            dsh = P(CYAN, 0.95 * clamp(k), stroke=4)
            dsh.setPathEffect(skia.DashPathEffect.Make([12, 14], -t * 50))
            c.drawPath(pth, dsh)

    def draw_clock(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._back(c, t, sky=False, road_y=1130, road_h=70)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "fix1":
            ke = e_back(prog(t, T["engineers"] - 0.1, T["engineers"] + 0.4))
            if ke > 0.02:
                engineer(c, 130, 1128, 150 * ke, SHIRTS[1], t, "point", face=1)
                engineer(c, 960, 1128, 150 * ke, SHIRTS[0], t, "look", face=-1)
            g, r_, am = self._sync(t, T["step"])
            for i, x in enumerate(self.CXS):
                k = e_back(prog(t, T["lights2"] - 0.1 + 0.08 * i, T["lights2"] + 0.4 + 0.08 * i))
                signal(c, x, 1130, 0.62 * k, g=g, r=r_, am=am, a=min(1.0, k * 1.5))
                if g > 0.5 and t >= T["step"]:
                    self._ping(c, x, 1130 - 0.62 * 188, t, T["step"] + 1.8 * int((t - T["step"]) / 1.8), r0=14, r1=50)
            kc = e_back(prog(t, T["clock"] - 0.1, T["clock"] + 0.4))
            self._wires(c, t, prog(t, T["clock"] + 0.1, T["clock"] + 0.6))
            clock(c, 540, 750, 104, ang=(t * 0.45) % 1.0, a=min(1.0, kc * 1.5), k=kc)
            ks = e_back(prog(t, T["step"] - 0.15, T["step"] + 0.4))
            if ks > 0.01:
                self.say(c, "same", 540, 618, 34 * ks, GOLD, a=clamp(ks))
        else:
            tcar = T["green5"] - 0.81
            for i, x in enumerate(self.CXS):
                k = e_back(prog(t, T["lights5"] - 0.1 + 0.08 * i, T["lights5"] + 0.4 + 0.08 * i))
                tgi = T["green5"] - 0.35 + 0.5 * i
                gi = prog(t, tgi, tgi + 0.12) * (1 - prog(t, tgi + 1.1, tgi + 1.25))
                signal(c, x, 1130, 0.62 * k, g=gi, r=1 - gi, a=min(1.0, k * 1.5))
                self._ping(c, x, 1130 - 0.62 * 188, t, tgi, r0=14, r1=50)
            kc = e_back(prog(t, T["clock5"] - 0.1, T["clock5"] + 0.4))
            self._wires(c, t, prog(t, T["clock5"] + 0.1, T["clock5"] + 0.6))
            clock(c, 540, 750, 104, ang=(t * 0.45) % 1.0, a=min(1.0, kc * 1.5), k=kc)
            carx = 40 + 340 * (t - tcar)
            kp = e_back(prog(t, tcar, tcar + 0.3))
            if -120 < carx < 1150:
                car(c, carx, 1176, 0.5 * kp, a=min(1.0, kp * 1.5), rot=carx * 0.1)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_clock(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("clockc", s("fix1") + 0.1, CYAN, 46), ("stepc", T["step"] - 0.3, GOLD, 48)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46), ("rv2", T["green5"] - 0.25, GOLD, 42)], s("stat") - 0.1)
            self.badge("check", T["arrive5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: delay (break2, fix2)
    def draw_delay(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._back(c, t, sky=(ph == "break2"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "break2":
            tb = s("break2") + 0.05
            xs = (330, 800)
            r2 = T["red"] - 0.8
            a_ = prog(t, r2, r2 + 0.12)                                  # both lights turn red at the same moment
            for i, x in enumerate(xs):
                k = e_back(prog(t, tb - 0.1 + 0.1 * i, tb + 0.4 + 0.1 * i))
                signal(c, x, GY, 0.85 * k, g=1 - a_, r=a_, a=min(1.0, k * 1.5))
            kc = e_back(prog(t, T["time"] - 0.1, T["time"] + 0.4))
            if kc > 0.01:                                                 # one clock over both lights
                clock(c, 565, 700, 44, ang=(t * 0.45) % 1.0, a=min(1.0, kc * 1.5), k=kc)
                for x in xs:
                    dsh = P(CYAN, 0.8 * clamp(kc), stroke=4)
                    dsh.setPathEffect(skia.DashPathEffect.Make([10, 10], -t * 40))
                    c.drawLine(565, 744, x, 1090 - 0.85 * 340 - 4, dsh)
            u = prog(t, tb + 0.15, T["red"] + 0.3)
            carx = lerp(60, 650, u)
            kp = e_back(prog(t, tb - 0.1, tb + 0.3))
            car(c, carx, LANE, 0.8 * kp, a=min(1.0, kp * 1.5), brake=prog(t, T["red"] - 0.5, T["red"] - 0.2), rot=carx * 0.08)
        else:
            tb = s("fix2") + 0.05
            xs = (300, 800)
            ka = e_back(prog(t, tb - 0.1, tb + 0.4))
            tg1 = T["later"] - 0.2
            tg2 = T["twenty"] + 0.1
            g1, g2 = prog(t, tg1, tg1 + 0.15), prog(t, tg2, tg2 + 0.15)
            signal(c, xs[0], GY, 0.62 * ka, g=g1, r=1 - g1, a=min(1.0, ka * 1.5))
            signal(c, xs[1], GY, 0.62 * ka, g=g2, r=1 - g2, a=min(1.0, ka * 1.5))
            self._ping(c, xs[0], GY - 0.62 * 188, t, tg1, r0=18, r1=60)
            self._ping(c, xs[1], GY - 0.62 * 188, t, tg2, r0=18, r1=60)
            # a dimension line between the two lights
            kd = e_io(prog(t, T["distance"] - 0.1, T["distance"] + 0.6))
            if kd > 0.01:
                xe = lerp(xs[0], xs[1], kd)
                c.drawLine(xs[0], 850, xe, 850, P(GOLD, 0.95, stroke=6))
                for xx in (xs[0], xe):
                    c.drawLine(xx, 836, xx, 864, P(GOLD, 0.95, stroke=6))
                kk = e_back(prog(t, T["hundred"] - 0.1, T["hundred"] + 0.35))
                if kk > 0.01:
                    text(c, "400", 540 - 30, 826, 40 * kk, GOLD, "Poppins-Black", a=clamp(kk))
                    self.say(c, "u_m", 540 + 38, 826, 28 * kk, GOLD, a=clamp(kk))
            # the car drives from one light to the next
            tcs = T["fifty"] - 0.2
            u = prog(t, tcs, tg2 + 0.25)
            carx = lerp(250, 690, u)
            kp = e_back(prog(t, tcs - 0.1, tcs + 0.3))
            car(c, carx, LANE, 0.7 * kp, a=min(1.0, kp * 1.5), rot=carx * 0.09)
            ksp = e_back(prog(t, T["fifty"] - 0.1, T["fifty"] + 0.35))
            if ksp > 0.01:                                                # a speed sign: 50
                sx, sy = 140, 1020
                c.drawLine(sx, sy + 40, sx, 1090, P("#64748B", clamp(ksp), stroke=6))
                c.drawCircle(sx, sy, 46 * ksp, P("#F8FAFC", 1.0))
                c.drawCircle(sx, sy, 46 * ksp, P(RL, 1.0, stroke=9))
                text(c, "50", sx, sy + 15 * ksp, 40 * ksp, "#0B0B0B", "Poppins-Black", a=clamp(ksp))
            # the formula: delay = distance / speed, each tile first as a word, then as its number
            order = (T["delay"], T["distance"], T["speed2"])
            nums = (T["twenty"], T["hundred"], T["fifty"])
            words = ("tdelay", "tdist", "tspeed")
            vals, units, cols = ("29", "400", "50"), ("u_s", "u_m", "u_kmh"), (GL, GOLD, CYAN)
            txs = (190, 540, 890)
            if self.rtl:
                txs = (890, 540, 190)
            for i in range(3):
                k = e_back(prog(t, order[i] - 0.1, order[i] + 0.35))
                if k <= 0.01:
                    continue
                cx, cy = txs[i], 700
                c.save()
                c.translate(cx, cy)
                c.scale(k, k)
                glass(c, -120, -55, 240, 110, r=22)
                c.drawRRect(rr(-120, -55, 240, 110, 22), P(cols[i], 0.9, stroke=4))
                kn = e_back(prog(t, nums[i] - 0.05, nums[i] + 0.3))
                wa = 1 - prog(t, nums[i] - 0.05, nums[i] + 0.15)
                if wa > 0.01:
                    self.say(c, words[i], 0, 14, 36, cols[i], a=wa)
                if kn > 0.01:
                    text(c, vals[i], 0, 14 * kn, 58 * kn, "#F8FAFC", "Poppins-Black", a=clamp(kn))
                    self.say(c, units[i], 0, 44, 26, cols[i], a=clamp(kn))
                c.restore()
            ko = e_back(prog(t, T["distance"] - 0.1, T["distance"] + 0.35))
            if ko > 0.01:                                                 # "="  between the first and the second tile
                ox = 365 if not self.rtl else 715
                for dy in (-9, 9):
                    c.drawLine(ox - 20 * ko, 700 + dy, ox + 20 * ko, 700 + dy, P("#F8FAFC", clamp(ko), stroke=8))
            kv = e_back(prog(t, T["speed2"] - 0.1, T["speed2"] + 0.35))
            if kv > 0.01:                                                 # the divide sign
                ox = 715 if not self.rtl else 365
                c.drawLine(ox - 20 * kv, 700, ox + 20 * kv, 700, P("#F8FAFC", clamp(kv), stroke=8))
                for dy in (-22, 22):
                    c.drawCircle(ox, 700 + dy, 7 * kv, P("#F8FAFC", clamp(kv)))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_delay(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("needc", s("break2") + 0.1, CYAN, 46), ("redc", T["red"] - 0.15, WARN, 46)], s("fix2") - 0.1)
            self.badge("alert", T["red"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["red"], 1.0)
        else:
            self.seq([("latec", s("fix2") + 0.1, CYAN, 50), ("delc", T["delay"] - 0.1, GOLD, 40)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: band (break3, fix3)
    def draw_band(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._back(c, t, sky=(ph == "break3"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "break3":
            tb = s("break3") + 0.05
            gs, ge = T["short"], T["short"] + 1.5
            gl = prog(t, gs, gs + 0.12) * (1 - prog(t, ge, ge + 0.12))
            k = e_back(prog(t, tb - 0.1, tb + 0.4))
            signal(c, 660, GY, 1.0 * k, g=gl, r=1 - gl, a=min(1.0, k * 1.5))
            self._ping(c, 660, GY - 188, t, gs)
            if gl > 0.01 or t > gs:                                       # the green timer: short
                c.drawRRect(rr(720, 800, 120, 20, 10), P("#0F172A", 0.9))
                c.drawRRect(rr(720, 800, 120, 20, 10), P("#CBD5E1", 0.8, stroke=3))
                c.drawRRect(rr(723, 803, 114 * clamp(1 - prog(t, gs, ge)), 14, 7), P(GL, 0.95))
            starts = (gs, gs + 0.35, gs + 0.7, None, None)
            passed = 0
            for i in range(5):
                x0 = 550 - 100 * i
                kc = e_back(prog(t, T["group"] - 0.1 + 0.08 * i, T["group"] + 0.35 + 0.08 * i))
                if kc <= 0.01:
                    continue
                st = starts[i]
                d = cartpos(t, st) if st is not None else 0.0
                moving = st is not None and t > st
                cx = x0 + d
                col = ("#38BDF8", "#F472B6", "#A78BFA", "#FB923C", "#34D399")[i]
                car(c, cx, LANE, 0.5 * kc, col=col, a=min(1.0, kc * 1.5), brake=0.0 if moving else 1.0, rot=cx * 0.12)
                if st is not None and cx > 640:                           # counts one, two, three as cars pass the light
                    tp = st + (640 - x0) / 520.0 + 0.1
                    kk = e_back(prog(t, tp, tp + 0.3)) * (1 - prog(t, tp + 1.3, tp + 1.6))
                    if kk > 0.01:
                        cxn = 660 + 80 * (i - 1)
                        c.drawCircle(cxn, 700, 28 * kk, P(GL, 0.95))
                        text(c, str(i + 1), cxn, 700 + 12 * kk, 34 * kk, "#0B0B0B", "Poppins-Black", a=clamp(kk))
        else:
            tb = s("fix3") + 0.05
            ka = e_back(prog(t, tb - 0.1, tb + 0.4))
            kx = prog(t, T["draw"] - 0.1, T["draw"] + 0.6)
            ax, ay, bx = 150, 985, 990
            if kx > 0.01:                                                  # the axes
                arrow(c, ax, ay, ax, lerp(ay, 600, e_out(kx)), "#CBD5E1", 0.95, w=6)
                arrow(c, ax, ay, lerp(ax, bx, e_out(kx)), ay, "#CBD5E1", 0.95, w=6)
            kt = e_back(prog(t, T["time3"] - 0.1, T["time3"] + 0.35))
            if kt > 0.01:
                self.say(c, "timek", 900, 1030, 30 * kt, CYAN, a=clamp(kt))
            kdd = e_back(prog(t, T["dist3"] - 0.1, T["dist3"] + 0.35))
            if kdd > 0.01:
                self.say(c, "tdist", 330, 604, 30 * kdd, GOLD, a=clamp(kdd))
            # four lights: rows of green and red, each one starting later than the one below
            lc, gw = 360.0, 180.0
            for i in range(4):
                yy = 930 - 95 * i
                kr = e_back(prog(t, T["draw"] + 0.25 + 0.12 * i, T["draw"] + 0.7 + 0.12 * i))
                if kr <= 0.01:
                    continue
                c.drawRRect(rr(190, yy - 22, 780, 44, 10), P(RL, 0.75 * clamp(kr)))
                gs_ = 215 + 78 * i
                for n in (-1, 0, 1, 2):
                    x0 = gs_ + n * lc
                    xa, xb = max(190, x0), min(970, x0 + gw)
                    if xb > xa:
                        c.drawRRect(rr(xa, yy - 22, xb - xa, 44, 10), P(GL, 0.95 * clamp(kr)))
                signal(c, 112, yy + 36, 0.17 * kr, g=0.0, r=1.0)
            kb = e_io(prog(t, T["widest"] - 0.1, T["widest"] + 1.0))
            if kb > 0.01:                                                  # the widest band through the greens
                c.save()
                c.clipRect(R(0, lerp(985, 590, kb), W, 500))
                band = [(215, 952), (395, 952), (629, 623), (449, 623)]
                poly(c, band, GL, 0.30)
                poly(c, band, "#FFFFFF", 0.95, stroke=5)
                c.restore()
                u = prog(t, T["widest"] + 0.4, T["good"] + 0.4)
                if 0 < u < 1.0:
                    px, py = lerp(305, 539, u), lerp(952, 623, u)
                    add_glow(c, px, py, 46, GOLD, 0.8)
                    c.drawCircle(px, py, 15, P(GOLD, 1.0))
            kh = e_back(prog(t, T["good"] - 0.1, T["good"] + 0.4))
            if kh > 0.01:                                                  # one cycle: half green, half red
                bx0, bw = 330, 420
                c.drawRRect(rr(bx0, 1072, bw * kh, 40, 10), P(RL, 0.8))
                c.drawRRect(rr(bx0, 1072, bw / 2 * kh, 40, 10), P(GL, 0.95))
                c.drawRRect(rr(bx0, 1072, bw * kh, 40, 10), P("#F8FAFC", 0.9, stroke=3))
                kk = e_back(prog(t, T["half"] - 0.1, T["half"] + 0.35))
                self.say(c, "cyclel", bx0 + bw / 2, 1062, 26 * kh, "#CBD5E1", a=clamp(kh))
                if kk > 0.01:
                    self.say(c, "halfl", bx0 + bw / 4, 1148, 34 * kk, GL, a=clamp(kk))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_band(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("groupc", s("break3") + 0.1, CYAN, 48), ("shortc", T["short"] - 0.25, WARN, 42)], s("fix3") - 0.1)
            self.badge("alert", T["few"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["few"], 1.0)
        else:
            self.seq([("drawc", s("fix3") + 0.1, CYAN, 46), ("bandc", T["widest"] - 0.25, GOLD, 44), ("halfc", T["good"] - 0.1, GOOD, 44)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: bike (break4, fix4)
    BXS = (300, 600, 900)

    def draw_bike(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._back(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "break4":
            tb = s("break4") + 0.05
            ta = T["wave4"] + 0.2
            carx = 300 + 667 * (t - ta)
            for i, x in enumerate(self.BXS):
                k = e_back(prog(t, tb - 0.1 + 0.08 * i, tb + 0.4 + 0.08 * i))
                g = prog(carx, x - 360, x - 330) * (1 - prog(carx, x + 90, x + 120))
                signal(c, x, GY, 0.78 * k, g=g, r=1 - g, a=min(1.0, k * 1.5))
            if -250 < carx < 1250:
                car(c, carx, LANE, 0.8, rot=carx * 0.1)
            kb = e_back(prog(t, T["bikes"] - 0.2, T["bikes"] + 0.3))
            bx = lerp(90, 215, e_out(prog(t, tb + 0.3, T["stops4"])))
            bike(c, bx, LANE + 6, 0.8 * kb, a=min(1.0, kb * 1.5), rot=bx * 0.12)
            if t > T["stops4"] - 0.1:
                kk = e_back(prog(t, T["stops4"] - 0.1, T["stops4"] + 0.3))
                xmark(c, bx + 10, 1010, clamp(kk), 1.0, size=26, lw=10)
        else:
            tb = s("fix4") + 0.05
            bx = 90 + 150 * (t - tb)
            for i, x in enumerate(self.BXS):
                k = e_back(prog(t, tb - 0.1 + 0.08 * i, tb + 0.4 + 0.08 * i))
                g = prog(bx, x - 230, x - 200) * (1 - prog(bx, x + 100, x + 130))
                signal(c, x, GY, 0.78 * k, g=g, r=1 - g, a=min(1.0, k * 1.5))
                if g > 0.0:
                    self._ping(c, x, GY - 0.78 * 188, t, tb + (x - 230 - 90) / 150.0, r0=18, r1=64)
            kb = e_back(prog(t, tb - 0.1, tb + 0.35))
            if bx < 1150:
                bike(c, bx, LANE + 6, 0.8 * kb, a=min(1.0, kb * 1.5), rot=bx * 0.12)
            kf = e_back(prog(t, T["cph"] - 0.1, T["cph"] + 0.4))
            if kf > 0.01:                                                  # the flag of Denmark on a pole
                fx0, fy0 = 120, 640
                c.drawLine(fx0, fy0 - 10, fx0, fy0 + 150, P("#CBD5E1", clamp(kf), stroke=6))
                c.save()
                c.translate(fx0 + 4, fy0)
                c.scale(kf, kf)
                c.drawRRect(rr(0, 0, 130, 92, 6), P("#C8102E", 1.0))
                c.drawRect(R(38, 0, 18, 92), P("#FFFFFF", 1.0))
                c.drawRect(R(0, 37, 130, 18), P("#FFFFFF", 1.0))
                c.restore()
                self.say(c, "cph", fx0 + 70, fy0 - 18, 30 * kf, "#E2E8F0", a=clamp(kf))
            ks = e_back(prog(t, T["twenty4"] - 0.1, T["twenty4"] + 0.35))
            if ks > 0.01:                                                  # a sign: 20
                sx, sy = 900, 700
                c.drawCircle(sx, sy, 62 * ks, P("#F8FAFC", 1.0))
                c.drawCircle(sx, sy, 62 * ks, P(RL, 1.0, stroke=11))
                text(c, "20", sx, sy + 17 * ks, 52 * ks, "#0B0B0B", "Poppins-Black", a=clamp(ks))
                self.say(c, "u_kmh", sx, sy + 100, 28 * ks, "#E2E8F0", a=clamp(ks))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_bike(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("bikec", s("break4") + 0.1, CYAN, 46), ("stopc", T["wave4"] - 0.2, WARN, 40)], s("fix4") - 0.1)
            self.badge("alert", T["stops4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["stops4"], 1.0)
        else:
            self.seq([("cphc", s("fix4") + 0.1, CYAN, 48), ("bikewc", T["lights4"] - 0.2, GOLD, 44)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        road(c, 1050, 50, 1030, 96)
        k0 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        pos = (t - s("stat")) * 2.4
        for i in range(7):
            x = 150 + 130 * i
            ph_ = (pos - i) % 9.0
            g = 1.0 if ph_ < 3.2 else 0.0
            signal(c, x, 1050, 0.5 * k0, g=g, r=1 - g, a=min(1.0, k0 * 1.5))
        carx = 70 + 130 * (pos % 8.5)
        car(c, carx, 1128, 0.5 * k0, a=min(1.0, k0 * 1.5), rot=carx * 0.1)
        kb = e_back(prog(t, T["s2"] - 0.2, T["s2"] + 0.4))
        if kb > 0.01:
            bxx = 90 + 130 * ((pos * 0.5) % 8.0)
            bike(c, bxx, 1134, 0.46 * kb, a=clamp(kb * 1.5), rot=bxx * 0.15)
        kk = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        if kk > 0.01:                                                      # a bracket between the first two lights
            c.drawLine(150, 770, 150 + 130 * kk, 770, P(GOLD, 0.95, stroke=6))
            for xx in (150, 150 + 130 * kk):
                c.drawLine(xx, 756, xx, 784, P(GOLD, 0.95, stroke=6))
            text(c, "29", 215, 740, 34 * kk, GOLD, "Poppins-Black", a=clamp(kk))
            self.say(c, "u_s", 262, 740, 24 * kk, GOLD, a=clamp(kk))
        c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        self._back(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        gg = prog(t, T["green6"] - 0.5, T["green6"] - 0.35)
        signal(c, 800, GY, 1.05 * k, g=gg, r=1 - gg, a=min(1.0, k * 1.5))
        self._ping(c, 800, GY - 1.05 * 188, t, T["green6"] - 0.5, r0=24, r1=100)
        u = prog(t, s("tag") + 0.1, T["stops6"] + 0.1)
        x1 = lerp(-80, 560, e_out(u))
        car(c, x1, LANE, 0.95 * k, brake=clamp((u - 0.6) * 4), rot=x1 * 0.07)
        for i, (xb, col) in enumerate(((330, "#F472B6"), (110, "#A78BFA"))):
            ub = prog(t, T["stops6"] - 0.1 + 0.25 * i, T["stops6"] + 0.9 + 0.25 * i)
            xx = lerp(-300, xb, e_out(ub))
            car(c, xx, LANE, 0.95 * k, col=col, brake=clamp((ub - 0.6) * 4), rot=xx * 0.07)
            kh = e_back(prog(t, T["stops6"] + 0.9 + 0.25 * i, T["stops6"] + 1.3 + 0.25 * i))
            if kh > 0.01:                                                  # the queue honks
                hx = xx + 60
                text(c, "!", hx, 1000 + 8 * math.sin(t * 20 + i), 70 * kh, RL, "Poppins-Black", a=clamp(kh), stroke_color="#0B0B0B", stroke_w=8)
                for r_ in (36, 60):
                    c.drawArc(R(hx + 30 - r_, 1040 - r_, 2 * r_, 2 * r_), -40, 80, False, P("#FDE68A", 0.8 * clamp(kh), stroke=5))
        kb = e_back(prog(t, T["stops6"] + 0.15, T["stops6"] + 0.5))
        if kb > 0.01:                                                      # "..." over the car that sits at the green light
            c.save()
            c.translate(x1 + 30, 960)
            c.scale(kb, kb)
            c.drawRRect(rr(-70, -34, 140, 68, 30), P("#F1F5F9", 0.96))
            for dx in (-34, 0, 34):
                c.drawCircle(dx, 0, 8, P("#334155", 1.0))
            c.restore()
        c.restore()
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["stops6"] - 0.3, GOOD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6)]
        ev += [(T["every"] - 0.3 + 0.55 * i, sfx.pop(5 + i), -8) for i in range(4)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["stops"], sfx.thunk(25), -6), (T["how"], sfx.womp(), -10),
               (T["green1"], sfx.pop(26), -8), (T["g2"], sfx.pop(27), -8), (T["g3"], sfx.pop(28), -8),
               (T["another"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["engineers"], sfx.pop(31), -6), (T["lights2"], sfx.pop(32), -6),
               (T["clock"], sfx.pop(33), -6), (T["clock"] + 0.2, sfx.hiss(0.6, 34), -14), (T["step"], sfx.pop(35), -4),
               (T["step"] + 0.1, sfx.sparkle(0.7, 8, 36), -10), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["car"], sfx.pop(41), -6), (T["time"], sfx.pop(42), -6),
               (T["red"] - 0.8, sfx.thunk(43), -6), (T["red"], sfx.womp(), -10), (T["red"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["later"], sfx.pop(46), -6), (T["delay"], sfx.pop(47), -6),
               (T["distance"], sfx.pop(48), -6), (T["speed2"], sfx.pop(49), -6), (T["fifty"], sfx.pop(50), -6),
               (T["hundred"], sfx.pop(51), -6), (T["twenty"], sfx.pop(52), -4), (T["twenty"] + 0.1, sfx.sparkle(0.7, 8, 53), -10),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["group"], sfx.pop(55), -6), (T["short"], sfx.pop(56), -6)]
        ev += [(T["short"] + 0.35 * i + 0.4, sfx.tick(), -8) for i in range(3)]
        ev += [(T["few"], sfx.thunk(57), -6), (T["few"] + 0.05, sfx.womp(), -10), (T["few"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 58), -6), (T["draw"], sfx.pop(59), -6), (T["time3"], sfx.pop(60), -6),
               (T["dist3"], sfx.pop(61), -6), (T["widest"], sfx.whoosh(0.6, False, 62), -10), (T["good"], sfx.pop(63), -6),
               (T["half"], sfx.pop(64), -4), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 65), -6), (T["bikes"], sfx.pop(66), -6), (T["wave4"] + 0.2, sfx.whoosh(0.7, False, 67), -8),
               (T["stops4"], sfx.thunk(68), -4), (T["stops4"] + 0.05, sfx.womp(), -10), (T["stops4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 69), -6), (T["street"], sfx.pop(70), -6), (T["cph"], sfx.pop(71), -6),
               (T["lights4"], sfx.pop(72), -6), (T["bikes4"], sfx.tick(), -8), (T["twenty4"], sfx.pop(73), -4),
               (T["twenty4"] + 0.1, sfx.sparkle(0.8, 8, 74), -10), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["sonar"], sfx.beep(1100.0, 0.12), -8),
               (T["sonar"] + 0.28, sfx.beep(1100.0, 0.12), -10)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["lights5"], sfx.pop(96), -6), (T["clock5"], sfx.pop(97), -6),
               (T["green5"], sfx.pop(98), -6), (T["arrive5"], sfx.pop(99), -4), (T["arrive5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(s("stat") + 0.3 + 0.12 * i, sfx.tick(), -16) for i in range(7)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["stops6"], sfx.thunk(105), -4), (T["green6"], sfx.pop(106), -6),
               (T["stops6"] + 1.0, sfx.buzz(0.3), -10), (T["stops6"] + 1.3, sfx.buzz(0.3), -10), (T["green6"] + 0.3, sfx.womp(), -10)]
        return ev


NAME = "greenwave"
EPISODE = GreenWave
