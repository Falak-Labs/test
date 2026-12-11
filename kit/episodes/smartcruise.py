"""Episode 188 - adaptive cruise control (STYLE v4, look 3).  This car brakes by itself while nobody touches the pedal: the driver set a speed
but the car ahead is slower, so the driver picks a speed and a gap (close, medium or far); the car cannot see the car ahead, so a radar in the
front sends a radio wave and times the echo, which gives the gap and how fast it closes; when the gap shrinks the car eases off the engine and
brakes if it needs to until the gap is back; when the road clears it speeds back up to the speed the driver picked, and some even stop and go in
traffic.  Many of these radars use 77 GHz; it came to cars in the 1990s, and the driver still watches the road.
Made-up pictures only: no car maker, no brand, no logo.

Sets: front (hook: a car behind a truck brakes by itself, the pedal untouched; reveal: radar echo and the kept gap; closer: the car with its
radar glowing), dial (break1: a set speed and a slower truck; fix1: the speed and three gap buttons), radar (break2: the car cannot see;
fix2: the wave and its echo), gap (break3: the gap shrinks; fix3: the car eases off and brakes), clear (break4: the road clears, the car
crawls; fix4: it speeds back up, stop and go), teaser (cta: a hallway that stretches), stat (77 billion wiggles a second; the 1990s),
tag (the one driver who never tailgates).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from b9util import *  # noqa: F401,F403
from greenwave import car as _car
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
SKY = ("#1E2A4A", "#121A36")
RY = 1070.0                       # the road line (wheels) in every road set
MYCOL, TRUCK = "#38BDF8", "#F59E0B"


VK = 1.3                          # every vehicle is drawn this much bigger than its s says


def car(c, x, y, s=1.0, **kw):
    _car(c, x, y, s * VK, **kw)


def lorry(c, x, y, s=1.0, a=1.0, brake=0.0, rot=0.0):
    """A small box truck seen from the side, (x, y) = on the road under the middle; 300 wide at s = 1; the front is to the right."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * VK, s * VK)
    c.drawRRect(rr(-150, -3, 300, 10, 5), P("#000000", 0.3 * a, blur=6))
    c.drawRRect(rr(-150, -170, 210, 140, 10), lin_paint(0, -170, 0, -30, ["#F8FAFC", "#CBD5E1"], None, a))
    c.drawRRect(rr(-150, -170, 210, 140, 10), P(INK9, 0.8 * a, stroke=4))
    c.drawRRect(rr(66, -120, 84, 90, 14), lin_paint(0, -120, 0, -30, [shade(TRUCK, 0.15), shade(TRUCK, -0.2)], None, a))
    c.drawRRect(rr(66, -120, 84, 90, 14), P(INK9, 0.8 * a, stroke=4))
    c.drawRRect(rr(96, -110, 44, 34, 6), P("#BAE6FD", 0.92 * a))
    c.drawRRect(rr(-156, -70, 14, 16, 4), P(mix("#7F1D1D", "#FF3B3B", clamp(brake)), a))
    if brake > 0.01:
        add_glow(c, -152, -62, 60 * brake, "#FF3B3B", 0.8 * a * brake)
    for wx in (-100, -40, 110):
        c.drawCircle(wx, -18, 22, P("#0B0F1A", a))
        c.drawCircle(wx, -18, 12, P("#94A3B8", a))
        for k in range(3):
            an = rot + k * math.pi / 3
            c.drawLine(wx - math.cos(an) * 11, -18 - math.sin(an) * 11, wx + math.cos(an) * 11, -18 + math.sin(an) * 11, P("#475569", a, stroke=3))
    c.restore()


def road(c, a, t, speed=1.0, y=RY):
    off2 = (t * 60.0 * speed) % 160.0
    for i in range(9):
        bx = 40 + i * 160 - off2
        bh = 120 + 90 * ((i * 37) % 5) / 4.0
        c.drawRect(R(bx, y - 8 - bh, 120, bh), P("#24305A", 0.9 * a))
        for wy in range(int(y - bh + 10), int(y - 30), 34):
            for wx in (bx + 20, bx + 70):
                c.drawRect(R(wx, wy, 22, 14), P("#FDE68A", 0.25 * a))
    c.drawRect(R(50, y - 6, 980, 1200 - y + 6), lin_paint(0, y, 0, 1200, ["#374151", "#1F2937"], None, a))
    c.drawRect(R(50, y - 8, 980, 6), P("#64748B", a))
    off = (t * 420.0 * speed) % 200.0
    for i in range(7):
        xx = i * 200 - off + 20
        c.drawRect(R(xx, y + 54, 100, 10), P("#E5E7EB", 0.7 * a))


def gap_band(c, x0, x1, y, a=1.0, col=GOLD, tight=0.0):
    """The gap between two cars drawn as a stretchy band with end stops."""
    if a <= 0.01 or x1 - x0 < 4:
        return
    col = mix(col, RL, clamp(tight))
    n = 10
    pth = skia.Path()
    pth.moveTo(x0, y)
    for i in range(1, n + 1):
        xx = x0 + (x1 - x0) * i / n
        yy = y + (10 + 10 * tight) * (1 if i % 2 else -1) if i < n else y
        pth.lineTo(xx, yy)
    c.drawPath(pth, P(col, a, stroke=6))
    for xx in (x0, x1):
        c.drawLine(xx, y - 22, xx, y + 22, P(col, a, stroke=7))


def radar_waves(c, x, y, t, a=1.0, reach=300.0, echo=0.0, x_hit=None, col=CYAN):
    """Arcs that leave the car's nose to the right; echo 0..1 sends gold arcs back from x_hit."""
    if a <= 0.01:
        return
    for i in range(3):
        u = (t * 1.4 + i / 3.0) % 1.0
        xx = x + reach * u
        c.drawArc(R(xx - 40, y - 50, 80, 100), -45, 90, False, P(col, 0.85 * (1 - u) * a, stroke=6))
    if echo > 0.01 and x_hit is not None:
        for i in range(3):
            u = (t * 1.4 + i / 3.0 + 0.5) % 1.0
            xx = x_hit - (x_hit - x) * u
            c.drawArc(R(xx - 40, y - 50, 80, 100), 135, 90, False, P(GOLD, 0.85 * (1 - u) * echo * a, stroke=6))


def pedal(c, x, y, s=1.0, a=1.0, press=0.0, col="#9CA3AF"):
    """A brake pedal seen from the side, (x, y) = the hinge, 160 tall at s = 1; press 0..1 tips it forward."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawCircle(0, 0, 10, P("#64748B", a))
    c.rotate(-25.0 * press)
    c.drawLine(0, 0, -10, 130, P("#94A3B8", a, stroke=12))
    c.drawRRect(rr(-60, 120, 90, 34, 8), P(col, a))
    c.drawRRect(rr(-60, 120, 90, 34, 8), P(INK9, 0.8 * a, stroke=4))
    c.restore()


def speed_dial(c, x, y, r, val, a=1.0, set_val=None, col=GOLD):
    """A round speedometer (val 0..1 of full scale) with a gold mark at set_val."""
    if a <= 0.01 or r <= 1:
        return
    c.drawCircle(x, y, r, P("#0B1220", 0.92 * a))
    c.drawCircle(x, y, r, P("#64748B", 0.9 * a, stroke=6))
    c.drawArc(R(x - r + 16, y - r + 16, 2 * r - 32, 2 * r - 32), 135, 270, False, P("#334155", a, stroke=10))
    c.drawArc(R(x - r + 16, y - r + 16, 2 * r - 32, 2 * r - 32), 135, 270 * clamp(val), False, P(CYAN, a, stroke=10))
    if set_val is not None:
        an = math.radians(135 + 270 * set_val)
        c.drawCircle(x + math.cos(an) * (r - 21), y + math.sin(an) * (r - 21), 11, P(col, a))
    an = math.radians(135 + 270 * clamp(val))
    c.drawLine(x, y, x + math.cos(an) * (r - 34), y + math.sin(an) * (r - 34), P("#F8FAFC", a, stroke=7))
    c.drawCircle(x, y, 12, P("#F8FAFC", a))


class SmartCruise(Room5, Mix, EpisodeV2):
    BUILD_NO = 188
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "ADAPTIVE CRUISE CONTROL", "ar_sa": "مثبت السرعة الذكي"}
    EMPH = {"en": ["CAR", "BRAKES", "NOBODY", "PEDAL", "SPEED", "SLOWER", "DISTANCE", "GAP", "CLOSE", "MEDIUM", "FAR", "SEE", "RADAR",
                   "WAVE", "ECHO", "SHRINKING", "SLOWED", "EASES", "BACK", "CLEARS", "CRAWLING", "SPEEDS", "STOP", "TRAFFIC", "FOLLOW",
                   "DIZZY", "CONGRATS", "YOURSELF", "BILLION", "NINETIES", "WATCHES", "TAILGATES", "NEVER"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["تفرمل", "الدواسة", "سرعة", "أبطأ", "المسافة", "قريبة", "متوسطة", "بعيدة", "تشوف",
                                                    "فرادار", "موجة", "ترجع", "تقصر", "تخفف", "يفضى", "ببطء", "تسرع", "الزحمة", "تابعنا",
                                                    "يدوّخ", "ومبروك", "بنفسك", "مليار", "التسعينات", "ينتبه", "يلصق"]]}
    KEYS = {"ar_sa": {
        ("hook", "CAR"): "السياره", ("hook", "BRAKES"): "تفرمل", ("hook", "NOBODY"): "ومحد", ("hook", "PEDAL"): "الدواسه",
        ("break1", "CAR"): "السواق", ("break1", "AHEAD"): "سرعه", ("break1", "SLOWER"): "قدامه", ("break1", "KEEP"): "ابطا",
        ("break1", "DISTANCE"): "المسافه",
        ("fix1", "PICKS"): "يختار", ("fix1", "GAP"): "ومسافه", ("fix1", "CLOSE"): "قريبه", ("fix1", "MEDIUM"): "متوسطه", ("fix1", "FAR"): "بعيده",
        ("break2", "SEE"): "تشوف", ("break2", "AHEAD"): "قدامها",
        ("fix2", "RADAR"): "فرادار", ("fix2", "WAVE"): "موجه", ("fix2", "ECHO"): "ترجع", ("fix2", "GAP"): "يعرف", ("fix2", "CLOSES"): "المسافه",
        ("break3", "SHRINKING"): "تقصر", ("break3", "SLOWED"): "هدي",
        ("fix3", "EASES"): "تخفف", ("fix3", "BRAKES"): "وتفرمل", ("fix3", "BACK"): "ترجع",
        ("break4", "CLEARS"): "يفضي", ("break4", "CRAWLING"): "ببطء",
        ("fix4", "SPEEDS"): "تسرع", ("fix4", "PICKED"): "اختارها", ("fix4", "STOP"): "يوقف", ("fix4", "TRAFFIC"): "الزحمه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "TRICK"): "افلام", ("cta", "DIZZY"): "يدوخ",
        ("reveal", "ADAPTIVE"): "مثبت", ("reveal", "ECHO"): "صدي", ("reveal", "EASES"): "ويخفف", ("reveal", "SPEEDS"): "يسرع",
        ("reveal", "GAP"): "المسافه",
        ("stat", "BILLION"): "مليار", ("stat", "SECOND"): "الثانيه", ("stat", "NINETIES"): "التسعينات", ("stat", "WATCHES"): "ينتبه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ONE"): "هو", ("tag", "DRIVER"): "السواق", ("tag", "NEVER"): "عمره", ("tag", "TAILGATES"): "يلصق"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a movie trick that makes you dizzy"),
                   "stat": [("77 BILLION", "WIGGLES A SECOND"), ("1990s", "CAME TO CARS")],
                   "L": {"name": "ADAPTIVE CRUISE CONTROL", "hookc": "NOBODY TOUCHED THE BRAKE", "slowc": "THE CAR AHEAD IS SLOWER",
                         "keepc": "HOW DOES IT KEEP ITS DISTANCE?", "pickc": "PICK A SPEED AND A GAP", "seec": "IT CANNOT SEE THE CAR AHEAD",
                         "radarc": "A RADAR TIMES THE ECHO", "gapc": "ECHO = GAP + CLOSING SPEED", "shrinkc": "THE GAP IS SHRINKING",
                         "easec": "EASE OFF, BRAKE, GAP BACK", "clearc": "THE ROAD CLEARS", "crawlc": "STILL CRAWLING?",
                         "backc": "BACK UP TO THE SET SPEED", "stopc": "SOME STOP AND GO IN TRAFFIC",
                         "rv1": "IT TIMES A RADIO ECHO", "rv2": "AND KEEPS THE GAP", "tag1": "THE ONE DRIVER", "tag2": "WHO NEVER TAILGATES",
                         "u_set": "SET SPEED", "u_gap": "GAP", "u_close": "CLOSE", "u_med": "MEDIUM", "u_far": "FAR", "u_radar": "RADAR",
                         "u_wave": "WAVE", "u_echo": "ECHO", "u_brake": "BRAKE", "u_ease": "EASE OFF", "u_nofoot": "NO FOOT",
                         "u_slow": "SLOWER", "u_go": "SPEED UP", "u_stop": "STOP", "u_go2": "GO", "u_eyes": "EYES ON THE ROAD",
                         "u_tooclose": "TOO CLOSE", "u_ok": "GAP KEPT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: حركة أفلام تدوّخ"),
                      "stat": [("77 مليار", "هزة في الثانية"), ("التسعينات", "دخل السيارات")],
                      "L": {"name": "مثبت السرعة الذكي", "hookc": "محد لمس الفرامل", "slowc": "اللي قدامه أبطأ",
                            "keepc": "كيف تحافظ على المسافة؟", "pickc": "يختار سرعة ومسافة", "seec": "ما تشوف اللي قدامها",
                            "radarc": "الرادار يحسب الصدى", "gapc": "الصدى = المسافة", "shrinkc": "المسافة تقصر",
                            "easec": "تخفف وتفرمل وترجع المسافة", "clearc": "الطريق فضى", "crawlc": "لسا تمشي ببطء؟",
                            "backc": "ترجع للسرعة اللي اختارها", "stopc": "بعضها يوقف ويمشي في الزحمة",
                            "rv1": "يحسب صدى الراديو", "rv2": "ويحافظ على المسافة", "tag1": "السواق الوحيد",
                            "tag2": "اللي عمره ما يلصق",
                            "u_set": "السرعة", "u_gap": "المسافة", "u_close": "قريبة", "u_med": "متوسطة", "u_far": "بعيدة",
                            "u_radar": "رادار", "u_wave": "موجة", "u_echo": "صدى", "u_brake": "فرامل", "u_ease": "تخفف",
                            "u_nofoot": "بدون رجل", "u_slow": "أبطأ", "u_go": "تسرع", "u_stop": "توقف", "u_go2": "تمشي",
                            "u_eyes": "انتبه للطريق", "u_tooclose": "قريب مرة", "u_ok": "المسافة تمام"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "car1": ("hook", "CAR", 0.15), "brakes1": ("hook", "BRAKES", 0.3), "nobody1": ("hook", "NOBODY", 0.6), "pedal1": ("hook", "PEDAL", 0.9),
            "driver2": ("break1", "CAR", 0.08), "speed2": ("break1", "AHEAD", 0.2), "ahead2": ("break1", "SLOWER", 0.35),
            "slower2": ("break1", "KEEP", 0.6), "dist2": ("break1", "DISTANCE", 0.88),
            "picks3": ("fix1", "PICKS", 0.15), "gap3": ("fix1", "GAP", 0.45), "close3": ("fix1", "CLOSE", 0.6), "med3": ("fix1", "MEDIUM", 0.75),
            "far3": ("fix1", "FAR", 0.95),
            "see4": ("break2", "SEE", 0.55), "ahead4": ("break2", "AHEAD", 0.9),
            "radar5": ("fix2", "RADAR", 0.1), "wave5": ("fix2", "WAVE", 0.3), "echo5": ("fix2", "ECHO", 0.5), "gap5": ("fix2", "GAP", 0.75),
            "closes5": ("fix2", "CLOSES", 0.95),
            "shrink6": ("break3", "SHRINKING", 0.35), "slowed6": ("break3", "SLOWED", 0.85),
            "eases7": ("fix3", "EASES", 0.15), "brakes7": ("fix3", "BRAKES", 0.45), "back7": ("fix3", "BACK", 0.95),
            "clears8": ("break4", "CLEARS", 0.35), "crawl8": ("break4", "CRAWLING", 0.9),
            "speeds9": ("fix4", "SPEEDS", 0.1), "picked9": ("fix4", "PICKED", 0.45), "stop9": ("fix4", "STOP", 0.7), "traffic9": ("fix4", "TRAFFIC", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "trick10": ("cta", "TRICK", 0.6), "next10": ("cta", "DIZZY", 0.95),
            "acc11": ("reveal", "ADAPTIVE", 0.05), "echo11": ("reveal", "ECHO", 0.35), "eases11": ("reveal", "EASES", 0.65),
            "speeds11": ("reveal", "SPEEDS", 0.8), "gap11": ("reveal", "GAP", 0.95),
            "billion12": ("stat", "BILLION", 0.3), "second12": ("stat", "SECOND", 0.4), "nineties12": ("stat", "NINETIES", 0.7),
            "watches12": ("stat", "WATCHES", 0.9),
            "cong13": ("closer", "CONGRATS", 0.16),
            "one14": ("tag", "ONE", 0.2), "driver14": ("tag", "DRIVER", 0.35), "never14": ("tag", "NEVER", 0.8), "tail14": ("tag", "TAILGATES", 0.95)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["car1", "brakes1", "nobody1", "pedal1"], 0.4)
        chain(T, ["driver2", "speed2", "ahead2", "slower2", "dist2"], 0.3)
        chain(T, ["picks3", "gap3", "close3", "med3", "far3"], 0.3)
        chain(T, ["see4", "ahead4"], 0.4)
        chain(T, ["radar5", "wave5", "echo5", "gap5", "closes5"], 0.4)
        chain(T, ["shrink6", "slowed6"], 0.6)
        chain(T, ["eases7", "brakes7", "back7"], 0.6)
        chain(T, ["clears8", "crawl8"], 0.6)
        chain(T, ["speeds9", "picked9", "stop9", "traffic9"], 0.5)
        chain(T, ["acc11", "echo11", "eases11", "speeds11", "gap11"], 0.4)
        chain(T, ["billion12", "second12", "nineties12", "watches12"], 0.4)
        chain(T, ["one14", "driver14", "never14", "tail14"], 0.3)
        T["f1end"] = min(T["far3"] + 1.4, s("break2") - 0.5)
        T["f2end"] = min(T["closes5"] + 1.4, s("break3") - 0.5)
        T["f3end"] = min(T["back7"] + 1.4, s("break4") - 0.5)
        T["f4end"] = min(T["traffic9"] + 1.4, s("cta") - 0.5)
        T["s1"] = max(T["billion12"], s("stat") + 0.9)
        T["s2"] = max(T["nineties12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "dial", 1), ("break2", "radar", -1), ("break3", "gap", 1), ("break4", "clear", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["dist2"], T["f1end"]), (T["ahead4"], T["f2end"]), (T["slowed6"], T["f3end"]), (T["crawl8"], T["f4end"])]
        self.shakes = [(T["brakes1"], 0.3, 4), (T["dist2"], 0.25, 3), (T["f1end"], 0.3, 4), (T["ahead4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["slowed6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["crawl8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ small pieces
    def _kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def _lab(self, c, key, x, y, size, col, k, a, tx=None, ty=None, ax=None, ay=None):
        if k <= 0.02:
            return
        self.say(c, key, x, y, size, col, a=clamp(k * 1.5) * a)
        if tx is not None:
            arrow(c, ax if ax is not None else x, ay if ay is not None else y + 14, tx, ty, col, 0.9 * a * clamp(k), w=6, head=16)

    def _pill(self, c, key, x, y, col, k, a, w=260):
        if k <= 0.02:
            return
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-w / 2, -40, w, 80, 40), P(col, a))
        c.drawRRect(rr(-w / 2, -40, w, 80, 40), P("#0B1220", 0.85 * a, stroke=4))
        self.say(c, key, 0, 14, 38, "#0B1220", a=a)
        c.restore()

    def _scene(self, c, t, ph, allowed):
        ph = self._begin(c, t, ph, allowed)
        self._room(c, t, floor=False, wall=SKY)
        self._clip(c)
        return ph

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        s = self.tl.s
        ph = self._scene(c, t, self.phase(t), ("hook", "reveal", "closer"))
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        if ph == "hook":
            self._front_hook(c, t, k, a)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a):
        T, s = self.T, self.tl.s
        br = clamp(prog(t, T["brakes1"] - 0.2, T["brakes1"] + 0.2))
        road(c, a, t, speed=1.0 - 0.5 * br)
        mx = 300.0 + 120.0 * (1.0 - e_out(prog(t, T["brakes1"] - 0.3, T["brakes1"] + 0.8))) - 60
        lorry(c, 810, RY, 1.1, a, brake=0.6, rot=t * 6)
        car(c, mx, RY, 1.3, col=MYCOL, a=a, brake=br, rot=t * 9)
        kb = clamp(self._kk(t, "brakes1", 0.45))
        if kb > 0.02:
            self._lab(c, "u_brake", 190, 780, 40, RL, kb, a, tx=mx - 150, ty=RY - 60, ax=190, ay=800)
        kn = clamp(self._kk(t, "nobody1", 0.5))
        if kn > 0.02:
            c.drawRRect(rr(620, 600, 360, 260, 24), P("#0F172A", 0.8 * a * kn))
            c.drawRRect(rr(620, 600, 360, 260, 24), P(CYAN, 0.9 * a * kn, stroke=4))
            pedal(c, 800, 640, 1.0 * kn, a, press=0.6 + 0.2 * math.sin(t * 6), col=RL)
            self._lab(c, "u_nofoot", 800, 840, 32, GOLD, clamp(self._kk(t, "pedal1", 0.45)), a)

    def _front_reveal(self, c, t, k, a):
        T, s = self.T, self.tl.s
        road(c, a, t, speed=0.8)
        t0 = min(T["acc11"], s("reveal") + 0.2)
        kc_ = clamp(e_back(prog(t, t0 - 0.1, t0 + 0.5)))
        cx_, tx_ = 220.0, 800.0
        car(c, cx_, RY, 1.2 * kc_, col=MYCOL, a=a * clamp(kc_ * 1.5), rot=t * 8)
        lorry(c, tx_, RY, 1.0 * kc_, a * clamp(kc_ * 1.5), rot=t * 8)
        ke = clamp(self._kk(t, "echo11", 0.5))
        if ke > 0.02:
            radar_waves(c, cx_ + 160, RY - 70, t, a * ke, reach=tx_ - 195 - cx_ - 160, echo=ke, x_hit=tx_ - 195)
            self._lab(c, "u_echo", 520, 820, 36, GOLD, ke, a)
        kg = clamp(self._kk(t, "gap11", 0.5))
        if kg > 0.02:
            gap_band(c, cx_ + 156, tx_ - 196, 1150, a * kg)
            self._pill(c, "u_ok", 520, 700, GL, kg, a, w=300)

    def _front_closer(self, c, t, k, a):
        road(c, a, t, speed=1.0)
        car(c, 400, RY, 1.6 * clamp(k), col=MYCOL, a=a, rot=t * 9)
        radar_waves(c, 620, RY - 90, t, a, reach=380)
        for dx, dy, ss_, ph_ in ((-400, -240, 1.0, 0.0), (390, -260, 0.8, 1.7), (-390, -60, 0.7, 3.1), (400, -40, 0.9, 2.2)):
            star4(c, 540 + dx, 850 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["eases11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=52)

    # ------------------------------------------------------------------ set: dial (break1: set speed, slower truck; fix1: speed and gap)
    def draw_dial(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break1", "fix1"))
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            road(c, a, t, speed=1.0)
            ks = clamp(kk("speed2", 0.5))
            speed_dial(c, 260, 760, 130 * max(ks, 0.0), 0.7, a * clamp(ks * 1.5), set_val=0.7)
            if ks > 0.02:
                self._lab(c, "u_set", 260, 930, 32, GOLD, ks, a)
            ka = clamp(kk("ahead2", 0.5))
            close_in = e_io(prog(t, T["ahead2"], T["dist2"] + 0.4))
            mx = lerp(180.0, 420.0, close_in)
            lorry(c, 810, RY, 1.1 * max(ka, 0.001), a * clamp(ka * 1.5), brake=0.0, rot=t * 4)
            car(c, mx, RY, 1.2, col=MYCOL, a=a, rot=t * 10)
            if clamp(kk("slower2")) > 0.02:
                self._lab(c, "u_slow", 820, 820, 36, ORG, clamp(kk("slower2")), a)
            kq = clamp(kk("dist2", 0.45))
            if kq > 0.02:
                self.q(c, t, T["dist2"], 640, 760, 120)
        else:
            t0p = min(T["picks3"], s("fix1") + 0.2)
            kp = clamp(e_back(prog(t, t0p - 0.1, t0p + 0.5)))
            speed_dial(c, 270, 830, 170 * max(kp, 0.01), 0.7, a * clamp(kp * 1.5), set_val=0.7)
            if kp > 0.02:
                self._lab(c, "u_set", 270, 1060, 34, GOLD, kp, a)
            kg = clamp(kk("gap3", 0.5))
            if kg > 0.02:
                self._lab(c, "u_gap", 760, 640, 40, CYAN, kg, a)
            for i, (key, lk, gw) in enumerate((("close3", "u_close", 60), ("med3", "u_med", 120), ("far3", "u_far", 190))):
                kb = clamp(kk(key, 0.45))
                yy = 750 + 140 * i
                on = kb > 0.02
                c.drawRRect(rr(560, yy - 50, 420, 100, 22), P("#0F172A", 0.8 * a * max(kg, 0.0)))
                c.drawRRect(rr(560, yy - 50, 420, 100, 22), P(GOLD if on else "#475569", a * max(kg, 0.0), stroke=5))
                if on:
                    self.say(c, lk, 670, yy + 12, 30, "#E2E8F0", a=a * clamp(kb * 1.5))
                    c.drawRRect(rr(760, yy - 14, 34, 28, 6), P(MYCOL, a * kb))
                    gap_band(c, 796, 796 + gw * kb, yy, a * kb)
                    c.drawRRect(rr(796 + gw * kb, yy - 14, 34, 28, 6), P(TRUCK, a * kb))
        self._end(c)

    def ui_dial(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("slowc", s("break1") + 0.1, CYAN, 44), ("keepc", T["dist2"] - 0.4, WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["dist2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["dist2"] + 0.1, 1.0)
        else:
            self.seq([("pickc", s("fix1") + 0.1, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: radar (break2: it cannot see; fix2: wave and echo)
    def draw_radar(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break2", "fix2"))
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        road(c, a, t, speed=0.8)
        cx_, tx_ = 230.0, 800.0
        car(c, cx_, RY, 1.2 * clamp(k), col=MYCOL, a=a, rot=t * 8)
        if first:
            fog = clamp(kk("see4", 0.6))
            lorry(c, tx_, RY, 1.1, a * (1.0 - 0.75 * fog), rot=t * 8)
            if fog > 0.02:
                c.drawRRect(rr(560, 720, 460, 380, 40), P("#94A3B8", 0.45 * a * fog, blur=30))
            kq = clamp(kk("ahead4", 0.45))
            if kq > 0.02:
                self.q(c, t, T["ahead4"], tx_, 760, 150)
        else:
            lorry(c, tx_, RY, 1.1, a, rot=t * 8)
            kr = clamp(kk("radar5", 0.5))
            nx = cx_ + 100 * 1.2 * VK - 40
            if kr > 0.02:
                c.drawCircle(nx + 8, RY - 50, 22 * kr, P(GOLD, a, stroke=6))
                add_glow(c, nx + 8, RY - 50, 70, "#FDE68A", 0.5 * a * kr)
                self._lab(c, "u_radar", nx - 40, 860, 36, GOLD, kr, a, tx=nx + 2, ty=RY - 76, ax=nx - 30, ay=880)
            kw = clamp(kk("wave5", 0.5))
            ke = clamp(kk("echo5", 0.5))
            if kw > 0.02:
                radar_waves(c, nx + 30, RY - 66, t, a * kw, reach=tx_ - 214 - nx - 30, echo=ke, x_hit=tx_ - 214)
                self._lab(c, "u_wave", 560, 700, 36, CYAN, kw, a)
            if ke > 0.02:
                self._lab(c, "u_echo", 560, 780, 36, GOLD, ke, a)
            kg = clamp(kk("gap5", 0.5))
            if kg > 0.02:
                gap_band(c, nx + 30, tx_ - 214, 1150, a * kg)
        self._end(c)

    def ui_radar(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("seec", s("break2") + 0.1, WARN, 42)], s("fix2") - 0.1)
            self.badge("alert", T["ahead4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["ahead4"] + 0.1, 1.0)
        else:
            self.seq([("radarc", s("fix2") + 0.1, CYAN, 44), ("gapc", T["gap5"] - 0.3, GOOD, 42)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: gap (break3: the gap shrinks; fix3: ease off and brake)
    def draw_gap(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break3", "fix3"))
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        tx_ = 800.0
        if first:
            road(c, a, t, speed=0.9)
            sh = e_io(prog(t, s("break3"), T["slowed6"] + 0.3))
            cx_ = lerp(220.0, 380.0, sh)
            lorry(c, tx_, RY, 1.1, a, brake=clamp(kk("slowed6", 0.3)), rot=t * 5)
            car(c, cx_, RY, 1.25 * clamp(k), col=MYCOL, a=a, rot=t * 9)
            gap_band(c, cx_ + 162, tx_ - 214, 1150, a, tight=sh)
            ks = clamp(kk("shrink6", 0.45))
            if ks > 0.02:
                self._pill(c, "u_tooclose", 540, 700, RL, ks, a, w=300)
            ksl = clamp(kk("slowed6", 0.45))
            if ksl > 0.02:
                self._lab(c, "u_slow", tx_, 820, 36, ORG, ksl, a)
        else:
            ez = e_io(prog(t, T["eases7"] - 0.2, T["back7"] + 0.2))
            road(c, a, t, speed=0.9 - 0.3 * ez)
            br = clamp(prog(t, T["brakes7"] - 0.1, T["brakes7"] + 0.2)) * (1.0 - clamp(prog(t, T["back7"], T["back7"] + 0.5)))
            cx_ = lerp(380.0, 220.0, ez)
            lorry(c, tx_, RY, 1.1, a, brake=0.3, rot=t * 5)
            car(c, cx_, RY, 1.25, col=MYCOL, a=a, brake=br, rot=t * 7)
            gap_band(c, cx_ + 162, tx_ - 214, 1150, a, tight=1.0 - ez, col=GL)
            ke = clamp(kk("eases7", 0.45))
            if ke > 0.02:
                self._lab(c, "u_ease", 230, 700, 38, CYAN, ke, a)
            kb = clamp(kk("brakes7", 0.45))
            if kb > 0.02:
                self._lab(c, "u_brake", 230, 790, 38, RL, kb, a)
            kbk = clamp(kk("back7", 0.45))
            if kbk > 0.02:
                self._pill(c, "u_ok", 640, 700, GL, kbk, a, w=300)
        self._end(c)

    def ui_gap(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("shrinkc", s("break3") + 0.1, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["slowed6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["slowed6"] + 0.1, 1.0)
        else:
            self.seq([("easec", s("fix3") + 0.1, GOOD, 42)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: clear (break4: the road clears; fix4: back to the set speed)
    def draw_clear(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break4", "fix4"))
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            road(c, a, t, speed=0.3)
            out = e_in(prog(t, T["clears8"] - 0.3, T["clears8"] + 0.6))
            lorry(c, lerp(800.0, 860.0, out), RY - 140 * 0, 1.1, a * (1.0 - out), rot=t * 4)
            car(c, 280, RY, 1.3 * clamp(k), col=MYCOL, a=a, rot=t * 3)
            speed_dial(c, 820, 760, 110, 0.2, a * clamp(kk("crawl8", 0.5) * 1.5), set_val=0.7)
            kq = clamp(kk("crawl8", 0.45))
            if kq > 0.02:
                self.q(c, t, T["crawl8"], 560, 760, 130)
        else:
            up = e_io(prog(t, T["speeds9"] - 0.2, T["picked9"] + 0.4))
            stp = clamp(prog(t, T["stop9"] - 0.2, T["stop9"] + 0.3)) * (1.0 - clamp(prog(t, T["traffic9"] - 0.1, T["traffic9"] + 0.4)))
            road(c, a, t, speed=0.3 + 0.9 * up * (1.0 - stp))
            car(c, 280, RY, 1.3, col=MYCOL, a=a, brake=stp, rot=t * (3 + 9 * up))
            speed_dial(c, 820, 760, 110, lerp(0.2, 0.7, up) * (1.0 - 0.8 * stp), a, set_val=0.7)
            ks = clamp(kk("speeds9", 0.45))
            if ks > 0.02:
                self._lab(c, "u_go", 820, 920, 36, GL, ks, a)
            kst = clamp(kk("stop9", 0.45))
            if kst > 0.02:
                self._pill(c, "u_stop", 330, 700, RL, kst, a, w=200)
                self._pill(c, "u_go2", 560, 700, GL, clamp(kk("traffic9", 0.45)), a, w=200)
        self._end(c)

    def ui_clear(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("clearc", s("break4") + 0.1, CYAN, 44), ("crawlc", T["crawl8"] - 0.3, WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["crawl8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["crawl8"] + 0.1, 1.0)
        else:
            self.seq([("backc", s("fix4") + 0.1, GOOD, 42), ("stopc", T["stop9"] - 0.3, CYAN, 40)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: a hallway that stretches)
    def draw_teaser(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        z = 0.5 + 0.5 * math.sin((t - s("cta")) * 2.0)
        cx_, cy_ = 540.0, 880.0
        far = lerp(60.0, 160.0, z)
        c.drawRect(R(cx_ - far, cy_ - far * 1.3, 2 * far, 2.6 * far), P("#FDE68A", 0.9 * a))
        for sg in (-1, 1):
            pth = skia.Path()
            pth.moveTo(cx_ + sg * far, cy_ - far * 1.3)
            pth.lineTo(cx_ + sg * 490, 560)
            pth.lineTo(cx_ + sg * 490, 1200)
            pth.lineTo(cx_ + sg * far, cy_ + far * 1.3)
            pth.close()
            c.drawPath(pth, P("#334155" if sg < 0 else "#1E293B", a))
            for i in range(1, 5):
                u = i / 5.0
                xx = lerp(cx_ + sg * far, cx_ + sg * 490, u)
                c.drawLine(xx, lerp(cy_ - far * 1.3, 560, u), xx, lerp(cy_ + far * 1.3, 1200, u), P("#64748B", 0.6 * a, stroke=3))
        c.drawCircle(cx_, 1010, 46, P("#E8B48A", a))
        c.drawRRect(rr(cx_ - 50, 1050, 100, 150, 30), P("#60A5FA", a))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (77 billion wiggles a second; the 1990s)
    def draw_stat(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        x1, x2 = self.STAT_XS[1 if self.rtl else 0]
        k1 = clamp(e_back(prog(t, s("stat") - 0.1, s("stat") + 0.5)))
        sine_line(c, x1 - 170, 900, 340 * k1, 50, 9, a * k1, col=CYAN, lw=7.0, phase=t * 10.0)
        car(c, x1, 1120, 0.9 * k1, col=MYCOL, a=a * k1, rot=t * 6)
        k2 = clamp(e_back(prog(t, T["s2"] - 0.3, T["s2"] + 0.3)))
        if k2 > 0.02:
            c.drawRRect(rr(x2 - 160, 780, 320, 230, 24), P("#0F172A", 0.85 * a * k2))
            c.drawRRect(rr(x2 - 160, 780, 320, 230, 24), P(GOLD, 0.9 * a * k2, stroke=5))
            eyes_look(c, x2, 880, 1.2 * k2, a * k2)
            self._lab(c, "u_eyes", x2, 1080, 30, GOLD, clamp(self._kk(t, "watches12", 0.45)), a)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (the one driver who never tailgates)
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self._scene(c, t, self.phase(t), ("tag",))
        k = e_back(prog(t, s("tag") - 0.2, s("tag") + 0.3))
        a = clamp(k * 1.5)
        road(c, a, t, speed=1.0)
        lorry(c, 840, RY, 0.9, a, rot=t * 8)
        x_bad = 520.0 + 20.0 * math.sin(t * 7.0)
        car(c, x_bad, RY, 0.85, col="#A78BFA", a=a, rot=t * 8)
        if clamp(self._kk(t, "never14", 0.45)) > 0.02:
            no_sign(c, x_bad, RY - 110, 70, a * clamp(self._kk(t, "never14", 0.45)))
        car(c, 170, RY, 0.85, col=MYCOL, a=a, rot=t * 8)
        kd = clamp(self._kk(t, "driver14", 0.45))
        if kd > 0.02:
            crown(c, 180, RY - 150, 0.9 * kd, a)
            gap_band(c, 285, x_bad - 115, 1150, a * kd, col=GL)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["never14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 1881), -10), (0.1, sfx.pop(1882), -6), (T["car1"], sfx.pop(1883), -6),
              (T["brakes1"], sfx.thud(0.3), -6), (T["nobody1"], sfx.pop(1884), -6), (T["pedal1"], sfx.click(1885), -4)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 1886), -6), (T["speed2"], sfx.pop(1887), -6), (T["ahead2"], sfx.pop(1888), -6),
               (T["dist2"], sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 1889), -6), (T["picks3"], sfx.pop(1890), -6), (T["close3"], sfx.click(1891), -4),
               (T["med3"], sfx.click(1892), -4), (T["far3"], sfx.click(1893), -4), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 1894), -6), (T["see4"], sfx.pop(1895), -6), (T["ahead4"], sfx.womp(), -10)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 1896), -6), (T["radar5"], sfx.pop(1897), -6), (T["wave5"], sfx.beep(1400.0, 0.1), -10),
               (T["echo5"], sfx.beep(1100.0, 0.1), -10), (T["gap5"], sfx.pop(1898), -6), (T["f2end"], sfx.ding(), -8), (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 1899), -6), (T["shrink6"], sfx.alarm(2, 900.0), -14), (T["slowed6"], sfx.womp(), -10)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 1900), -6), (T["eases7"], sfx.pop(1901), -6), (T["brakes7"], sfx.thud(0.3), -8),
               (T["back7"], sfx.pop(1902), -6), (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 1903), -6), (T["clears8"], sfx.whoosh(0.4, False, 1904), -8), (T["crawl8"], sfx.womp(), -10)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 1905), -6), (T["speeds9"], sfx.riser(1.0, 1906), -14), (T["stop9"], sfx.click(1907), -4),
               (T["traffic9"], sfx.click(1908), -4), (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(1909), 0), (T["follow"] - 0.15, sfx.pop(1910), -4), (T["trick10"], sfx.pop(1911), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 1912), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 1913), -6), (min(T["acc11"], s("reveal") + 0.2) + 0.05, sfx.pop(1914), -6),
               (T["echo11"], sfx.beep(1100.0, 0.1), -10), (T["gap11"], sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 1915), -6), (T["s1"], sfx.pop(1916), -3), (T["s2"], sfx.pop(1917), -3),
               (T["s1"] + 0.3, sfx.riser(1.8, 1918), -14), (T["s2"] + 0.2, sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(1919), -2), (T["cong2"], sfx.sparkle(1.4, 18, 1920), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 1921), -6), (T["driver14"], sfx.pop(1922), -6), (T["never14"], sfx.pop(1923), -6),
               (T["tail14"] + 0.05, sfx.sparkle(0.9, 8, 1924), -6)]
        return ev


NAME = "smartcruise"
EPISODE = SmartCruise
