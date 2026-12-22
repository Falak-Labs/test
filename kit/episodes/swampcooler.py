"""Episode 172 - the swamp cooler (STYLE v4, look 3).  Hot air blown through a wet pad comes out colder, because water that dries into
the air takes heat with it (like wet skin in a breeze); a small puddle touches too little air, so a fan pulls the hot air through a
wet pad that spreads the water over a huge surface; the pad dries out, so a small pump lifts water from a tray to keep it wet; the
cooled air carries the water with it and a room that fills up stops the drying, so a window cracked open gives the wet air a way out;
it uses far less electricity than an air conditioner (no figure: the lineup says none has a test behind it) but does little on a humid day; the name may come from the
smell of algae in early units (the researched entry in kit/series/LINEUP.md).  Made-up room and parts, no brands.

Sets: stage (hook: the cutaway cooler with hot air in and cold air out; break1: an air conditioner eating power, a glass of water and a
"?"; cta: a car battery teaser; closer: the finished cooler), evap (fix1 and reveal: water drying off wet skin takes the heat away,
then a pond that smells of algae), pad (break2: a puddle that touches little air; fix2: the fan and the wet pad), pump (break3: the
pad dries out; fix3: the pump and the tray), room (break4: the room fills with wet air; fix4: a window cracked open), stat (a bar for
the electricity, a thermometer that will not fall on a humid day), tag (a desert, the cooler working and a swamp crossed out).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WATER = "#38BDF8"
SX, SC = 540, 1.25           # where the cooler stands (the middle) and how big it is drawn
AIR_Y = (800, 880, 960)      # the three lines of air through the cooler


# ---------------------------------------------------------------------------------------------- icons
def cooler_cut(c, x, y, s=1.0, a=1.0, t=0.0, pad=1.0, fan=1.0, pump=0.0, water=1.0):
    """A swamp cooler in cutaway, (x, y) = the middle of its bottom edge, 420 wide and 330 tall at s = 1: a wet pad on the left, a fan on the
    right, a tray of water with a small pump at the bottom and a pipe that goes up and over the pad.
    pad 0..1 = how wet the pad is, fan = its speed (0 = stopped), pump 0..1 = running, water 0..1 = how full the tray is."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-210, -330, 420, 330, 20), lin_paint(0, -330, 0, 0, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-210, -330, 420, 330, 20), P("#94A3B8", 0.8 * a, stroke=3))
    c.drawRRect(rr(-192, -312, 384, 252, 12), P("#0B1020", 0.92 * a))
    # the pad
    c.drawRRect(rr(-186, -306, 70, 240, 6), P(mix("#CDB892", "#5AB4E8", clamp(pad)), a))
    for i in range(1, 5):
        c.drawLine(-186 + i * 14, -302, -186 + i * 14, -70, P("#FFFFFF", 0.28 * a, stroke=2))
    for j in range(1, 8):
        c.drawLine(-182, -306 + j * 30, -120, -306 + j * 30, P("#FFFFFF", 0.22 * a, stroke=2))
    if pad > 0.05:
        for i in range(5):                                                   # water running down the pad
            u = (t * 0.45 + i * 0.21) % 1.0
            c.drawCircle(-176 + i * 14, -300 + 230 * u, 4.5, P("#E0F2FE", 0.85 * clamp(pad) * a * (1 - 0.4 * u)))
    if pad < 0.45:                                                           # a dry pad cracks
        for cx_, cy_ in ((-170, -250), (-148, -170), (-165, -110)):
            c.drawPath(path_of([(cx_, cy_), (cx_ + 14, cy_ + 12), (cx_ + 6, cy_ + 26), (cx_ + 22, cy_ + 40)]),
                       P("#3B2410", 0.9 * (0.45 - pad) * 2.2 * a, stroke=3))
    # the fan
    c.save()
    c.translate(70, -186)
    c.drawCircle(0, 0, 90, P("#94A3B8", 0.9 * a, stroke=5))
    c.rotate((t * 420 * fan) % 360)
    bl = skia.Path()
    bl.moveTo(0, 0)
    bl.cubicTo(22, -32, 80, -48, 83, -6)
    bl.cubicTo(64, 12, 20, 20, 0, 0)
    for k in range(4):
        c.save()
        c.rotate(k * 90)
        c.drawPath(bl, P("#CBD5E1", a))
        c.restore()
    c.drawCircle(0, 0, 12, P("#475569", a))
    c.restore()
    # the tray, the pump and the pipe
    c.drawRRect(rr(-192, -62, 384, 52, 8), P("#0F172A", 0.9 * a))
    wh = 44 * clamp(water)
    if wh > 1:
        c.drawRRect(rr(-188, -14 - wh, 376, wh, 6), P(WATER, 0.75 * a))
        c.drawLine(-186, -14 - wh, 186, -14 - wh, P("#E0F2FE", 0.6 * a, stroke=2.5))
    c.drawRRect(rr(-112, -56, 52, 36, 8), P("#475569", a))
    c.drawCircle(-86, -38, 8, P("#FACC15" if pump > 0.5 else "#64748B", a))
    pipe = [(-86, -56), (-86, -304), (-150, -304)]
    c.drawPath(path_of(pipe), P("#0B0B0B", 0.55 * a, stroke=14))
    c.drawPath(path_of(pipe), P("#CBD5E1", a, stroke=9))
    if pump > 0.05:
        beads(c, pipe, t, n=6, speed=0.9, r=6, col=WATER, a=a, on=pump, glow=0.4)
        for i in range(3):
            u = (t * 0.9 + i / 3.0) % 1.0
            c.drawCircle(-150, -298 + 220 * u, 5, P("#E0F2FE", 0.9 * pump * a * (1 - u)))
    c.restore()


def ac_unit(c, x, y, s=1.0, a=1.0, t=0.0, power=0.0):
    """A wall air conditioner (a long box with louvres), (x, y) = its middle; 320 wide at s = 1; bolts fly off it when power > 0."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-160, -65, 320, 130, 20), lin_paint(0, -65, 0, 65, ["#F1F5F9", "#94A3B8"], None, a))
    c.drawRRect(rr(-160, -65, 320, 130, 20), P("#475569", 0.8 * a, stroke=3))
    for i in range(4):
        c.drawRRect(rr(-130, -34 + i * 18, 260, 8, 4), P("#475569", 0.8 * a))
    c.drawCircle(130, -44, 6, P("#34D399", a))
    for i in range(3):
        u = (t * 0.9 + i / 3.0) % 1.0
        bolt(c, -80 + i * 80 + 12 * math.sin(t * 6 + i), -70 - 120 * u, 0.8 + 0.3 * math.sin(t * 5 + i), a=a * power * min(1.0, 3 * (1 - u)))
    c.restore()


def glass_water(c, x, y, s=1.0, a=1.0, t=0.0):
    """A glass of water, (x, y) = the middle of its bottom edge; 100 wide and 150 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    poly(c, [(-50, -150), (50, -150), (38, 0), (-38, 0)], "#E0F2FE", 0.18 * a)
    poly(c, [(-45, -100), (45, -100), (38, 0), (-38, 0)], WATER, 0.8 * a)
    c.drawLine(-45, -100, 45, -100, P("#E0F2FE", 0.9 * a, stroke=3))
    poly(c, [(-50, -150), (50, -150), (38, 0), (-38, 0)], "#E0F2FE", 0.9 * a, stroke=4)
    drop(c, 0, -50 + 4 * math.sin(t * 3), 14, "#E0F2FE", 0.9 * a)
    c.restore()


def puddle(c, x, y, rx, a=1.0, t=0.0):
    c.drawOval(R(x - rx, y - rx * 0.16, 2 * rx, rx * 0.32), P(WATER, 0.8 * a))
    c.drawOval(R(x - rx * 0.7, y - rx * 0.1, rx * 1.2, rx * 0.1), P("#E0F2FE", 0.5 * a))
    u = (t * 0.6) % 1.0
    c.drawOval(R(x - rx * (0.2 + 0.6 * u), y - rx * 0.09 * (0.2 + 0.6 * u), 2 * rx * (0.2 + 0.6 * u), rx * 0.18 * (0.2 + 0.6 * u)),
               P("#E0F2FE", 0.7 * (1 - u) * a, stroke=2.5))


def cactus(c, x, y, s=1.0, a=1.0):
    if a <= 0.01:
        return
    c.drawRRect(rr(x - 18 * s, y - 150 * s, 36 * s, 150 * s, 18 * s), P("#4D7C0F", a))
    c.drawRRect(rr(x - 60 * s, y - 110 * s, 30 * s, 70 * s, 15 * s), P("#4D7C0F", a))
    c.drawRRect(rr(x - 60 * s, y - 62 * s, 50 * s, 24 * s, 12 * s), P("#4D7C0F", a))
    c.drawRRect(rr(x + 30 * s, y - 130 * s, 30 * s, 70 * s, 15 * s), P("#4D7C0F", a))
    c.drawRRect(rr(x + 10 * s, y - 82 * s, 50 * s, 24 * s, 12 * s), P("#4D7C0F", a))
    c.drawLine(x - 6 * s, y - 140 * s, x - 6 * s, y - 10 * s, P("#A3E635", 0.5 * a, stroke=3 * s))


# ---------------------------------------------------------------------------------------------- the episode
class SwampCooler(Room5, Mix, EpisodeV2):
    BUILD_NO = 172
    LOOK = 3
    FIRST_SET = "stage"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "SWAMP COOLER", "ar_sa": "مكيّف صحراوي"}
    EMPH = {"en": ["HOT", "WET", "COLDER", "POWER", "WATER", "DRIES", "HEAT", "SKIN", "PUDDLE", "FAN", "HUGE", "STOPS", "PUMP", "TRAY",
                   "CARRIES", "FILLS", "WINDOW", "SWAMP", "ELECTRICITY", "HUMID", "NOTHING", "FOLLOW", "CONGRATS", "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الحار", "مبلولة", "ابرد", "كهرباء", "الموية", "تنشف", "حرارته", "الجلد", "بركة", "مروحة",
                                                    "واسع", "يوقف", "مضخة", "حوض", "ومعه", "امتلت", "شباك", "المستنقع", "رطب", "تابعنا",
                                                    "مبروك", "بنفسك"]]}
    KEYS = {"ar_sa": {
        ("hook", "HOT"): "الحار", ("hook", "WET"): "مبلولة", ("hook", "COLDER"): "ابرد",
        ("break1", "CONDITIONERS"): "المكيف", ("break1", "POWER"): "كهرباء", ("break1", "WATER"): "الموية", ("break1", "ROOM"): "غرفة",
        ("fix1", "WATER"): "الموية", ("fix1", "DRIES"): "تنشف", ("fix1", "HEAT"): "حرارته", ("fix1", "SKIN"): "الجلد",
        ("break2", "PUDDLE"): "بركة", ("break2", "LITTLE"): "شوي", ("break2", "BARELY"): "يتغير",
        ("fix2", "FAN"): "مروحة", ("fix2", "HOT"): "الحار", ("fix2", "WET"): "مبلولة", ("fix2", "HUGE"): "واسع",
        ("break3", "DRIES"): "تنشف", ("break3", "STOPS"): "يوقف",
        ("fix3", "PUMP"): "مضخة", ("fix3", "LIFTS"): "ترفع", ("fix3", "TRAY"): "حوض", ("fix3", "WET"): "مبلولة",
        ("break4", "CARRIES"): "ومعه", ("break4", "FILLS"): "امتلت", ("break4", "DRY"): "تنشف",
        ("fix4", "CRACK"): "تفتح", ("fix4", "WINDOW"): "شباك", ("fix4", "WAY"): "طريق",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BATTERY"): "بطارية",
        ("reveal", "WATER"): "الموية", ("reveal", "HEAT"): "حرارته", ("reveal", "DRIES"): "تنشف", ("reveal", "SWAMP"): "المستنقع",
        ("stat", "ELECTRICITY"): "كهرباء", ("stat", "HUMID"): "رطب",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "WORKS"): "يشتغل", ("tag", "NOTHING"): "اي"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a car battery"),
                   "stat": [("FAR LESS", "ELECTRICITY THAN AN AIR CONDITIONER"), ("HUMID", "DAY: THE COOLING NEARLY STOPS")],
                   "L": {"name": "SWAMP COOLER", "hookc": "HOT AIR IN, COLDER AIR OUT", "padc": "THROUGH A WET PAD",
                         "acc": "AIR CONDITIONERS USE A LOT OF POWER", "whyc": "HOW CAN WATER COOL A ROOM?",
                         "evc1": "DRYING WATER TAKES HEAT WITH IT", "evc2": "LIKE WET SKIN IN A BREEZE",
                         "pudc": "A PUDDLE TOUCHES LITTLE AIR", "barec": "THE AIR BARELY CHANGES",
                         "fanc": "A FAN PULLS AIR THROUGH A WET PAD", "hugec": "A HUGE WET SURFACE",
                         "dryc": "THE PAD DRIES OUT", "stopc": "THE COOLING STOPS",
                         "pumpc": "A PUMP LIFTS WATER FROM A TRAY", "keepc": "THE PAD STAYS WET",
                         "carc": "COOLED AIR CARRIES WATER", "fillc": "A FULL ROOM STOPS THE DRYING",
                         "winc": "CRACK A WINDOW OPEN", "wayc": "THE WET AIR HAS A WAY OUT",
                         "rv1": "DRYING WATER TAKES THE HEAT", "rv2": "SWAMP COOLER: THE ALGAE SMELL?",
                         "tag1": "WORKS BEST WHERE NOTHING IS SWAMPY",
                         "u_hot": "HOT", "u_cool": "COOLER", "u_ac": "AIR CONDITIONER", "u_fan": "FAN", "u_pad": "WET PAD", "u_pump": "PUMP",
                         "u_tray": "TRAY", "u_heat": "HEAT", "u_skin": "WET SKIN", "u_hum": "HUMIDITY", "u_win": "WINDOW", "u_bar1": "AIR CON",
                         "u_bar2": "SWAMP COOLER", "u_humid": "HUMID DAY", "u_swamp": "SWAMP", "u_dry": "DRY"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: بطارية سيارة"),
                      "stat": [("أقل بكثير", "كهرباء من المكيّف العادي"), ("رطب", "يوم رطب والتبريد يضعف")],
                      "L": {"name": "مكيّف صحراوي", "hookc": "هوا حار يدخل وبارد يطلع", "padc": "من قطعة مبلولة",
                            "acc": "المكيّف العادي يصرف كهرباء كثير", "whyc": "كيف الموية تبرّد غرفة؟",
                            "evc1": "الموية لما تنشف تاخذ الحرارة", "evc2": "مثل الجلد المبلول مع الهوا",
                            "pudc": "البركة تلمس شوي من الهوا", "barec": "والهوا ما يتغيّر",
                            "fanc": "مروحة تسحب الهوا من قطعة مبلولة", "hugec": "سطح مبلول واسع",
                            "dryc": "القطعة تنشف", "stopc": "والتبريد يوقف",
                            "pumpc": "مضخة ترفع الموية من الحوض", "keepc": "والقطعة تظل مبلولة",
                            "carc": "الهوا البارد يطلع ومعه موية", "fillc": "والغرفة لما تمتلي ما تنشف موية",
                            "winc": "افتح شباك شوي", "wayc": "والهوا الرطب يلقى طريق",
                            "rv1": "الموية لما تنشف تاخذ الحرارة", "rv2": "بالإنجليزي: مكيّف المستنقع",
                            "tag1": "أحسن شي في مكان ما فيه مستنقع",
                            "u_hot": "حار", "u_cool": "أبرد", "u_ac": "مكيّف عادي", "u_fan": "مروحة", "u_pad": "قطعة مبلولة", "u_pump": "مضخة",
                            "u_tray": "حوض", "u_heat": "حرارة", "u_skin": "جلد مبلول", "u_hum": "الرطوبة", "u_win": "شباك", "u_bar1": "مكيّف عادي",
                            "u_bar2": "مكيّف صحراوي", "u_humid": "يوم رطب", "u_swamp": "مستنقع", "u_dry": "جاف"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "hot0": ("hook", "HOT", 0.1), "wet0": ("hook", "WET", 0.5), "cold0": ("hook", "COLDER", 0.85),
            "ac1": ("break1", "CONDITIONERS", 0.12), "pow1": ("break1", "POWER", 0.35), "wat1": ("break1", "WATER", 0.65),
            "room1": ("break1", "ROOM", 0.92),
            "wat2": ("fix1", "WATER", 0.1), "dry2": ("fix1", "DRIES", 0.25), "heat2": ("fix1", "HEAT", 0.45), "skin2": ("fix1", "SKIN", 0.8),
            "pud3": ("break2", "PUDDLE", 0.2), "lit3": ("break2", "LITTLE", 0.5), "bar3": ("break2", "BARELY", 0.85),
            "fan4": ("fix2", "FAN", 0.1), "hot4": ("fix2", "HOT", 0.3), "pad4": ("fix2", "WET", 0.55), "huge4": ("fix2", "HUGE", 0.85),
            "dries5": ("break3", "DRIES", 0.4), "stops5": ("break3", "STOPS", 0.9),
            "pump6": ("fix3", "PUMP", 0.2), "lifts6": ("fix3", "LIFTS", 0.4), "tray6": ("fix3", "TRAY", 0.65), "wet6": ("fix3", "WET", 0.9),
            "car7": ("break4", "CARRIES", 0.2), "fills7": ("break4", "FILLS", 0.6), "dry7": ("break4", "DRY", 0.9),
            "crack8": ("fix4", "CRACK", 0.2), "win8": ("fix4", "WINDOW", 0.45), "way8": ("fix4", "WAY", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "batt": ("cta", "BATTERY", 0.9),
            "wat9": ("reveal", "WATER", 0.05), "heat9": ("reveal", "HEAT", 0.3), "dry9": ("reveal", "DRIES", 0.5), "swamp9": ("reveal", "SWAMP", 0.7),
            "s1": ("stat", "ELECTRICITY", 0.25), "s2": ("stat", "HUMID", 0.7),
            "cong2": ("closer", "CONGRATS", 0.16),
            "works14": ("tag", "WORKS", 0.35), "none14": ("tag", "NOTHING", 0.65)}
        self.anchors(spec)
        chain(T, ["ac1", "pow1", "wat1", "room1"], 0.4)
        chain(T, ["wat2", "dry2", "heat2", "skin2"], 0.4)
        chain(T, ["pud3", "lit3", "bar3"], 0.4)
        chain(T, ["fan4", "hot4", "pad4", "huge4"], 0.4)
        chain(T, ["dries5", "stops5"], 0.6)
        chain(T, ["pump6", "lifts6", "tray6", "wet6"], 0.4)
        chain(T, ["car7", "fills7", "dry7"], 0.5)
        chain(T, ["crack8", "win8", "way8"], 0.4)
        chain(T, ["wat9", "heat9", "dry9", "swamp9"], 0.4)
        chain(T, ["works14", "none14"], 0.5)
        T["breeze2"] = max(T["skin2"] + 0.3, T["heat2"] + 0.5)
        T["fix1end"] = min(T["skin2"] + 1.4, s("break2") - 0.5)
        T["fix2end"] = min(T["huge4"] + 1.3, s("break3") - 0.5)
        T["fix3end"] = min(T["wet6"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["way8"] + 1.2, e("fix4") - 0.2)
        T["s1"] = max(T["s1"], s("stat") + 0.9)
        T["s2"] = max(T["s2"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "stage", 1), ("fix1", "evap", -1), ("break2", "pad", 1), ("break3", "pump", -1), ("break4", "room", 1),
                           ("cta", "stage", -1), ("reveal", "evap", 1), ("stat", "stat", -1), ("closer", "stage", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["room1"], T["fix1end"]), (T["bar3"], T["fix2end"]), (T["stops5"], T["fix3end"]), (T["dry7"], T["fix4end"])]
        self.shakes = [(T["room1"] - 0.1, 0.3, 5), (T["skin2"], 0.3, 4), (T["bar3"] - 0.1, 0.3, 5), (T["huge4"], 0.3, 4),
                       (T["stops5"] - 0.1, 0.3, 5), (T["wet6"], 0.3, 4), (T["dry7"] - 0.1, 0.3, 5), (T["way8"], 0.3, 4),
                       (T["swamp9"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["none14"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ pieces shared by sets
    def _thermos(self, c, t, k_hot, k_cool, a=1.0):
        thermo(c, 100, 1150, 150, k_hot, a=a)
        thermo(c, 980, 1150, 150, k_cool, a=a)
        self.say(c, "u_hot", 100, 960, 24, ORG, a=a)
        self.say(c, "u_cool", 980, 960, 24, CYAN, a=a)

    def _air(self, c, t, t_in, t_out, x=SX, sc=SC, colder=True):
        """Hot air arrows into the cooler from the left (from t_in) and cooler air arrows out on the right (from t_out)."""
        xl, xr = x - 210 * sc - 8, x + 210 * sc + 8
        kin, kout = prog(t, t_in, t_in + 0.5), prog(t, t_out, t_out + 0.5)
        for i, yy in enumerate(AIR_Y):
            arrow_path(c, [(150, yy), (xl, yy)], kin, ORG, 0.95, w=8, head=22, dash=(26, 16), t=t + i * 0.2)
            arrow_path(c, [(xr, yy), (930, yy)], kout, CYAN if colder else ORG, 0.95, w=8, head=22, dash=(26, 16), t=t + i * 0.2)
            if kout > 0.5 and colder:
                u = (t * 0.35 + i * 0.31) % 1.0
                snowflake(c, lerp(xr + 20, 900, u), yy - 28 + 10 * math.sin(t * 3 + i), 15, a=0.9 * min(1.0, 3 * (1 - u)) * kout, rot=t * 50)

    # ------------------------------------------------------------------ set: stage (hook, break1, cta, closer)
    def draw_stage(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "cta", "closer"))
        self._room(c, t)
        self._clip(c)
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.1, s("hook") + 0.4))
            cooler_cut(c, SX, CY - 4, SC * k, a=clamp(k * 1.5), t=t, pad=1.0, fan=1.0, pump=1.0, water=0.9)
            self._air(c, t, T["hot0"], T["wet0"] + 0.2)
            kc = e_out(prog(t, T["wet0"] + 0.2, T["cold0"] + 0.9))
            self._thermos(c, t, 0.9, lerp(0.9, 0.3, kc), a=clamp(k))
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4))
            ac_unit(c, 300, 850, 1.0 * k, a=clamp(k * 1.5), t=t, power=prog(t, T["pow1"] - 0.2, T["pow1"] + 0.3))
            kg = e_back(prog(t, T["wat1"] - 0.1, T["wat1"] + 0.4))
            glass_water(c, 790, 960, 1.5 * kg, a=clamp(kg * 1.5), t=t)
            self.q(c, t, T["room1"], 540, 900, 190)
        elif ph == "cta":
            k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
            battery_icon(c, 540, CY - 4, 1.4 * k, a=clamp(k * 1.5), t=t, glow=0.6, bub=0.5)
            for i in range(3):                                              # a ping from the battery: a teaser for the next build
                u = prog(t, T["batt"] - 0.1 + 0.28 * i, T["batt"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 880, lerp(80, 360, e_out(u)), P(GOLD, 0.8 * (1 - u), stroke=6))
        else:                                                               # closer: the finished cooler at work
            cooler_cut(c, SX, CY - 4, 1.3, a=1.0, t=t, pad=1.0, fan=1.0, pump=1.0, water=0.9)
            self._air(c, t, s("closer"), s("closer") + 0.2, sc=1.3)
            for dx, dy, ss_, ph_ in ((-420, -120, 1.0, 0.0), (400, -150, 0.8, 1.7), (-380, 160, 0.7, 3.1), (430, 150, 0.9, 2.2)):
                star4(c, 540 + dx, 760 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_stage(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, CYAN, 46), ("padc", T["wet0"] - 0.25, GOLD, 48)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("acc", s("break1") + 0.1, ORG, 44), ("whyc", T["wat1"] - 0.2, WARN, 48)], s("fix1") - 0.1)
            self.badge("alert", T["room1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["room1"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: evap (fix1, reveal)
    def _evap(self, c, t, tw0, td0, th0, tb0, a=1.0):
        """Water drying off a wet slab of skin takes heat with it: drops on the slab, vapour with red heat dots rising, a falling thermometer."""
        kw = e_back(prog(t, tw0 - 0.1, tw0 + 0.4))
        sl = clamp(kw)
        c.drawRRect(rr(130, 1000, 520, 90, 22), lin_paint(0, 1000, 0, 1090, ["#F0C29C", "#D39A6B"], None, a * sl))
        c.drawRRect(rr(130, 992, 520, 22, 11), P(WATER, 0.55 * a * sl))
        for i in range(6):
            c.drawCircle(170 + i * 88, 1004, 9 * clamp(kw), P("#E0F2FE", 0.9 * a * sl))
        self.say(c, "u_skin", 390, 1150, 26, "#F0C29C", a=a * sl)
        kv = prog(t, td0, td0 + 0.5)
        hk = prog(t, th0, th0 + 0.4)
        if kv > 0.01:
            for i in range(7):                                              # vapour that carries the heat away
                u = (t * 0.42 + i / 7.0) % 1.0
                x = 170 + i * 74 + 14 * math.sin(t * 2 + i)
                y = 980 - 330 * u
                al = a * kv * min(prog(u, 0.0, 0.12), 1 - prog(u, 0.75, 1.0))
                c.drawCircle(x, y, 20, P("#BAE6FD", 0.45 * al))
                c.drawCircle(x, y, 20, P("#E0F2FE", 0.8 * al, stroke=2.5))
                c.drawCircle(x, y, 9, P("#EF4444", al * hk))
                add_glow(c, x, y, 22, "#EF4444", 0.5 * al * hk)
        kb = prog(t, tb0, tb0 + 0.6)
        if kb > 0.01:
            for i, yy in enumerate((760, 830, 900)):                        # the breeze
                wave(c, 100 + 40 * i, 650, yy, 10, 70, ph=-t * 6 - i, col="#CBD5E1", a=0.55 * kb * a, w=5)
        kt = e_out(prog(t, th0, th0 + 1.8))
        thermo(c, 830, 1100, 330, lerp(0.85, 0.3, kt), a=sl * a)
        self.say(c, "u_heat", 830, 1160, 24, "#FCA5A5", a=sl * a * clamp(hk * 2))
        if kt > 0.4:
            snowflake(c, 830, 690, 26 * prog(kt, 0.4, 0.9), a=a * 0.9, rot=t * 40)

    def _pond(self, c, t, k):
        a = clamp(k)
        c.drawOval(R(110, 985, 580, 120), P("#3F6212", a))
        c.drawOval(R(140, 995, 520, 92), P("#65A30D", 0.9 * a))
        for i in range(7):                                                  # algae
            c.drawOval(R(190 + i * 66, 1020 + 8 * math.sin(i * 2.1), 50, 22), P("#BEF264", 0.75 * a))
        for rx_, rh in ((150, 190), (200, 130), (600, 170), (650, 120)):    # reeds with brown tops
            c.drawLine(rx_, 1040, rx_ + 8, 1040 - rh, P("#4D7C0F", a, stroke=7))
            c.drawRRect(rr(rx_ + 1, 1040 - rh - 38, 14, 46, 7), P("#7C2D12", a))
        for i in range(4):                                                  # the smell
            pts = [(300 + i * 70 + 16 * math.sin(t * 3 + i + j * 0.9), 960 - j * 26) for j in range(9)]
            c.drawPath(path_of(pts), P("#A3E635", 0.7 * a * (0.6 + 0.4 * math.sin(t * 2 + i)), stroke=7))
        self.say(c, "u_swamp", 400, 1160, 28, "#BEF264", a=a)

    def draw_evap(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix1", "reveal"))
        self._room(c, t, floor=False, wall=("#1E3A5F", "#142643"))
        self._clip(c)
        if ph == "fix1":
            self._evap(c, t, T["wat2"], T["dry2"], T["heat2"], T["breeze2"])
        else:
            ks = prog(t, T["swamp9"] - 0.15, T["swamp9"] + 0.5)
            self._evap(c, t, T["wat9"], T["heat9"], T["heat9"], T["wat9"] + 0.3, a=1 - ks)
            if ks > 0.01:
                self._pond(c, t, ks)
        self._end(c)

    def ui_evap(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("evc1", s("fix1") + 0.1, CYAN, 44), ("evc2", T["skin2"] - 0.25, GOLD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["swamp9"] - 0.25, GOLD, 44)], s("stat") - 0.1)
            self.badge("check", T["swamp9"] + 1.0, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: pad (break2, fix2)
    def draw_pad(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t)
        self._clip(c)
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.4))
            kp = e_back(prog(t, T["pud3"] - 0.1, T["pud3"] + 0.4))
            puddle(c, 540, CY - 18, 140 * kp, a=clamp(kp), t=t)
            kl = prog(t, T["lit3"] - 0.1, T["lit3"] + 0.5)
            for i, yy in enumerate(AIR_Y):                                   # the hot air sails over a small puddle
                cc = mix(ORG, "#FDE68A", 0.35 if i == 2 else 0.0)
                arrow_path(c, [(130, yy), (540, yy + (30 if i == 2 else 0)), (930, yy)], clamp(k * 1.4), cc, 0.95,
                           w=8, head=22, dash=(26, 16), t=t + i * 0.2)
            if kl > 0.01:                                                    # the thin layer of air the puddle touches
                c.drawOval(R(430, 975, 220, 44), P("#FDE68A", 0.55 * kl, stroke=4))
            self._thermos(c, t, 0.9, lerp(0.9, 0.84, prog(t, T["lit3"], T["bar3"] + 0.4)), a=clamp(k))
            kx = e_back(prog(t, T["bar3"] - 0.1, T["bar3"] + 0.35))
            xmark(c, 800, 880, clamp(kx), 1.0, size=44, lw=16)
        else:
            k = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.4))
            cooler_cut(c, SX, CY - 4, SC * k, a=clamp(k * 1.5), t=t, pad=prog(t, T["pad4"] - 0.5, T["pad4"] + 0.3) * 0.6 + 0.4, fan=prog(t, T["fan4"] - 0.2, T["fan4"] + 0.5),
                       pump=1.0, water=0.9)
            self._air(c, t, T["hot4"] - 0.2, T["pad4"] + 0.2)
            kc = e_out(prog(t, T["pad4"] + 0.2, T["huge4"] + 0.8))
            self._thermos(c, t, 0.9, lerp(0.9, 0.3, kc), a=clamp(k))
        self._end(c)

    def ui_pad(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("pudc", s("break2") + 0.1, CYAN, 44), ("barec", T["lit3"] - 0.1, WARN, 46)], s("fix2") - 0.1)
            self.badge("alert", T["bar3"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["bar3"], 1.0)
        else:
            self.seq([("fanc", s("fix2") + 0.1, CYAN, 42), ("hugec", T["huge4"] - 0.3, GOLD, 46)], s("break3") - 0.1)
            ax, ay = self.sc(tw, SX - 150 * SC, CY - 190 * SC)
            self.lab(ax, ay, 300, 640, "u_pad", T["pad4"] - 0.1, s("break3") - 0.2, accent=WATER, size=30)
            ax, ay = self.sc(tw, SX + 70 * SC, CY - 190 * SC)
            self.lab(ax, ay, 790, 640, "u_fan", T["fan4"], s("break3") - 0.2, accent=CYAN, size=30)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: pump (break3, fix3)
    def draw_pump(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t)
        self._clip(c)
        if ph == "break3":
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
            pad = 1.0 - prog(t, T["dries5"] - 0.2, T["dries5"] + 1.6)
            cooler_cut(c, SX, CY - 4, SC * k, a=clamp(k * 1.5), t=t, pad=pad, fan=1.0, pump=0.0, water=0.9)
            self._air(c, t, s("break3"), s("break3") + 0.1, colder=pad > 0.5)
            self._thermos(c, t, 0.9, lerp(0.3, 0.88, prog(t, T["dries5"], T["stops5"] + 0.4)), a=clamp(k))
            kx = e_back(prog(t, T["stops5"] - 0.1, T["stops5"] + 0.35))
            xmark(c, 860, 880, clamp(kx), 1.0, size=44, lw=16)
        else:
            k = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.4))
            kp = prog(t, T["pump6"] - 0.1, T["pump6"] + 0.4)
            pad = 0.0 + prog(t, T["lifts6"], T["wet6"] + 0.2)
            cooler_cut(c, SX, CY - 4, SC * k, a=clamp(k * 1.5), t=t, pad=pad, fan=1.0, pump=kp, water=lerp(0.9, 0.8, pad))
            self._air(c, t, s("fix3"), s("fix3") + 0.1, colder=pad > 0.5)
            self._thermos(c, t, 0.9, lerp(0.88, 0.3, e_out(prog(t, T["lifts6"], T["wet6"] + 0.8))), a=clamp(k))
        self._end(c)

    def ui_pump(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("dryc", s("break3") + 0.1, CYAN, 46), ("stopc", T["stops5"] - 0.25, WARN, 48)], s("fix3") - 0.1)
            self.badge("alert", T["stops5"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["stops5"], 1.0)
        else:
            self.seq([("pumpc", s("fix3") + 0.1, CYAN, 42), ("keepc", T["wet6"] - 0.3, GOOD, 46)], s("break4") - 0.1)
            ax, ay = self.sc(tw, SX - 86 * SC, CY - 38 * SC)
            self.lab(ax, ay, 300, 1165, "u_pump", T["pump6"] - 0.1, s("break4") - 0.2, accent=GOLD, size=30)
            ax, ay = self.sc(tw, SX + 120 * SC, CY - 30 * SC)
            self.lab(ax, ay, 790, 1165, "u_tray", T["tray6"] - 0.1, s("break4") - 0.2, accent=WATER, size=30)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: room (break4, fix4)
    def draw_room(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, wall=("#223454", "#17233E"))
        self._clip(c)
        fix = ph == "fix4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        # the window on the right wall: closed, then cracked open
        op = e_out(prog(t, T["win8"] - 0.1, T["win8"] + 0.6)) if fix else 0.0
        c.drawRRect(rr(850, 640, 150, 300, 8), P("#0F172A", 0.95))
        c.drawRect(R(860, 650, 130, 280), P("#7DD3FC", 0.25))
        c.drawRect(R(860, 930 - 90 * op, 130, 90 * op), P("#FDE68A", 0.4))                                # the gap: the air outside
        c.drawRect(R(860, 790 - 90 * op, 130, 140), P("#BAE6FD", 0.5))                                    # the lower pane slides up
        c.drawRRect(rr(850, 640, 150, 300, 8), P("#CBD5E1", 0.9, stroke=6))
        c.drawLine(925, 650, 925, 930, P("#CBD5E1", 0.8, stroke=4))
        self.say(c, "u_win", 925, 990, 26, "#CBD5E1", a=clamp(k))
        # the cooler stands by the left wall
        pad = 1.0 if fix else 1.0 - 0.9 * prog(t, T["fills7"], T["dry7"] + 0.5)
        if fix:
            pad = lerp(0.1, 1.0, prog(t, T["way8"] - 0.2, T["way8"] + 0.8))
        cooler_cut(c, 290, CY - 4, 0.8 * k, a=clamp(k * 1.5), t=t, pad=pad, fan=1.0, pump=1.0, water=0.9)
        # the humidity of the room
        hum = prog(t, T["car7"], T["fills7"] + 0.5) if not fix else 1.0 - 0.75 * e_out(prog(t, T["win8"] + 0.3, T["way8"] + 1.2))
        c.drawRRect(rr(480, 620, 320, 34, 17), P("#0B1020", 0.9))
        c.drawRRect(rr(484, 624, 312 * clamp(hum), 26, 13), P(mix(CYAN, "#1D4ED8", clamp(hum)), 0.95))
        c.drawRRect(rr(480, 620, 320, 34, 17), P("#94A3B8", 0.8, stroke=3))
        self.say(c, "u_hum", 640, 608, 24, "#BAE6FD", a=clamp(k))
        # wet air in the room: dots that pile up, or stream out of the window
        rng = random.Random(7)
        for i in range(40):
            bx, by = rng.uniform(470, 820), rng.uniform(680, 1050)
            al = clamp((hum * 1.15 - i / 44.0) * 4) if not fix else 1.0
            if fix:
                ex = e_in(prog(t, T["way8"] - 0.4 + 0.03 * i, T["way8"] + 0.9 + 0.03 * i))
                bx, by = lerp(bx, 930, ex), lerp(by, 800, ex)
                al = (1 - ex) * clamp((hum * 1.15 - i / 44.0) * 4 + ex)
            c.drawCircle(bx + 6 * math.sin(t * 2 + i), by + 6 * math.cos(t * 1.7 + i), 9, P("#BAE6FD", 0.55 * al))
            c.drawCircle(bx + 6 * math.sin(t * 2 + i), by + 6 * math.cos(t * 1.7 + i), 9, P("#E0F2FE", 0.8 * al, stroke=2))
        if fix:
            if prog(t, T["way8"] - 0.4, T["way8"] + 0.4) > 0.01:
                arrow_path(c, [(780, 900), (930, 830)], prog(t, T["way8"] - 0.4, T["way8"] + 0.4), CYAN, 0.9, w=9, head=24, dash=(24, 14), t=t)
            kc = e_back(prog(t, T["way8"] + 0.2, T["way8"] + 0.7))
            check_mark(c, 420, 880, clamp(kc), 1.0, size=30, lw=14)
        else:
            kx = e_back(prog(t, T["dry7"] - 0.1, T["dry7"] + 0.35))
            xmark(c, 410, 760, clamp(kx), 1.0, size=44, lw=16)
        self._end(c)

    def ui_room(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("carc", s("break4") + 0.1, CYAN, 44), ("fillc", T["fills7"] - 0.25, WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["dry7"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["dry7"], 1.0)
        else:
            self.seq([("winc", s("fix4") + 0.1, CYAN, 46), ("wayc", T["way8"] - 0.3, GOOD, 46)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat")
        x1, x2 = (300, 780) if not self.rtl else (780, 300)
        k1 = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        if k1 > 0.01:                                                       # two bars: the air conditioner and the swamp cooler
            c.drawRRect(rr(x1 - 190, 700, 380, 440, 18), P("#0B1020", 0.85 * clamp(k1)))
            h1, h2 = 300 * k1, 90 * k1
            c.drawRRect(rr(x1 - 120, 1070 - h1, 90, h1, 10), lin_paint(0, 1070 - h1, 0, 1070, ["#F87171", "#B91C1C"], None, 0.95))
            c.drawRRect(rr(x1 + 30, 1070 - h2, 90, h2, 10), lin_paint(0, 1070 - h2, 0, 1070, [CYAN, "#0369A1"], None, 0.95))
            bolt(c, x1 - 75, 1070 - h1 - 50, 0.9 * k1, a=clamp(k1))
            self.say(c, "u_bar1", x1 - 75, 1110, 22, "#FCA5A5", a=clamp(k1))
            self.say(c, "u_bar2", x1 + 75, 1110, 22, CYAN, a=clamp(k1))
        k2 = e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.4))
        if k2 > 0.01:                                                       # a humid day: a cloud, drops and a thermometer that will not fall
            c.drawRRect(rr(x2 - 190, 700, 380, 440, 18), P("#0B1020", 0.85 * clamp(k2)))
            cloud_blob(c, x2 + 20, 830, 1.1 * k2, col="#94A3B8", a=clamp(k2), t=t)
            for i in range(5):
                u = (t * 0.7 + i * 0.2) % 1.0
                drop(c, x2 - 70 + i * 50, 900 + 120 * u, 8, WATER, 0.9 * clamp(k2) * (1 - u))
            thermo(c, x2 - 120, 1080, 190, 0.8, a=clamp(k2))
            self.say(c, "u_humid", x2 + 20, 1110, 22, "#BAE6FD", a=clamp(k2))
        self._end(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "tag", light=(540, 780), stars=0.6)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#3B2A5E", "#F59E0B"], [0.0, 1.0], 0.9))
        add_glow(c, 830, 700, 260, "#FDE68A", 0.7)
        c.drawCircle(830, 700, 70, P("#FEF3C7", 1.0))
        c.drawOval(R(-100, 1000, 800, 260), P("#D9A441", 1.0))
        c.drawOval(R(380, 1040, 900, 300), P("#C58B2E", 1.0))
        cactus(c, 170, 1070, 1.1, a=clamp(k))
        kw = e_back(prog(t, T["works14"] - 0.1, T["works14"] + 0.4))
        cooler_cut(c, 500, 1090, 0.7 * kw, a=clamp(kw * 1.5), t=t, pad=1.0, fan=1.0, pump=1.0, water=0.9)
        if kw > 0.5:
            for i, yy in enumerate((910, 970)):
                arrow_path(c, [(660, yy), (790, yy)], prog(t, T["works14"] + 0.2, T["works14"] + 0.7), CYAN, 0.95, w=7, head=20, dash=(22, 14), t=t + i * 0.2)
        kn = e_back(prog(t, T["none14"] - 0.1, T["none14"] + 0.4))
        if kn > 0.01:                                                       # a swamp, crossed out
            c.save()
            c.translate(890, 1000)
            c.scale(0.55 * kn, 0.55 * kn)
            c.drawOval(R(-200, -30, 400, 90), P("#3F6212", 0.95))
            c.drawOval(R(-170, -20, 340, 64), P("#65A30D", 0.9))
            for rx_, rh in ((-150, 150), (-100, 100), (110, 130), (150, 90)):
                c.drawLine(rx_, 0, rx_ + 6, -rh, P("#4D7C0F", 1.0, stroke=8))
                c.drawRRect(rr(rx_ - 4, -rh - 36, 16, 44, 8), P("#7C2D12", 1.0))
            c.restore()
            xmark(c, 890, 960, clamp(kn), 1.0, size=70, lw=22)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["hot0"], sfx.pop(5), -10), (T["wet0"], sfx.whirr(0.9, 120.0, 240.0, 6), -12),
              (T["cold0"], sfx.chime(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["ac1"], sfx.pop(25), -6), (T["pow1"], sfx.buzz(0.3), -10),
               (T["wat1"], sfx.pop(26), -6), (T["room1"], sfx.womp(), -10), (T["room1"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["wat2"], sfx.pop(31), -6), (T["dry2"], sfx.whoosh(0.7, False, 32), -12),
               (T["heat2"], sfx.pop(33), -6), (T["skin2"], sfx.pop(34), -6), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["pud3"], sfx.pop(41), -6), (T["lit3"], sfx.pop(42), -6),
               (T["bar3"], sfx.womp(), -10), (T["bar3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["fan4"], sfx.whirr(0.8, 100.0, 260.0, 46), -10), (T["hot4"], sfx.pop(47), -6),
               (T["pad4"], sfx.pop(48), -6), (T["huge4"], sfx.pop(49), -4), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["dries5"], sfx.buzz(0.4), -10), (T["stops5"], sfx.womp(), -10),
               (T["stops5"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["pump6"], sfx.whirr(0.8, 150.0, 260.0, 55), -12), (T["lifts6"], sfx.pop(56), -6),
               (T["tray6"], sfx.pop(57), -6), (T["wet6"], sfx.sparkle(0.7, 8, 58), -10), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 59), -6), (T["car7"], sfx.pop(60), -6), (T["fills7"], sfx.pop(61), -6),
               (T["dry7"], sfx.womp(), -10), (T["dry7"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 63), -6), (T["crack8"], sfx.pop(64), -6), (T["win8"], sfx.clank(500.0, 0.5, 65), -10),
               (T["way8"], sfx.whoosh(0.8, False, 66), -10), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["batt"], sfx.pop(94), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["wat9"], sfx.pop(96), -6), (T["heat9"], sfx.pop(97), -6),
               (T["swamp9"], sfx.pop(98), -4), (T["swamp9"] + 0.2, sfx.womp(), -14)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["works14"], sfx.pop(105), -6), (T["none14"], sfx.buzz(0.3), -10),
               (T["none14"] + 0.1, sfx.pop(106), -6), (e("tag") - 0.5, sfx.bell(880.0, 1.4, 0.9), -10)]
        return ev


NAME = "swampcooler"
EPISODE = SwampCooler
