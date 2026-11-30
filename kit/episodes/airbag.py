"""Episode 120 - the car airbag, faster than a blink (a microscopic accelerometer etched on a silicon chip feels the
crash; the control unit fires only for a crash harder than running into a brick wall at about 10-15 mph, about bike
speed; compressed air was too slow, so a small charge burns and makes a burst of gas, mostly nitrogen; vent holes let
the gas out so the bag is already going soft when the head meets it; sensing to full bag about 30 ms (Scientific
American), the whole deployment about 50 ms against a blink of about 200 ms (Clemson CVEL); NHTSA: frontal airbags
saved 50,457 lives in the United States from 1987 to 2017; USC Illumin, ChemMatters 2018).  v2 look, look-3 finish.
Crash-test dummies and test rigs only, no real crash, no maker named.

Sets: lab (hook: a crash-test dummy at the wheel, the bag bursts out and fills while a big eye is still closing;
closer: the dummy safe in the full bag, for the cover), chip (fix1: a tiny weight on springs inside a chip swings
forward when the car stops hard, and the dummy leans the same way), road (break2: a pothole jolts the car, a bag that
fired then would hit the driver; fix2: a computer's meter: pothole low, crash over the line, like a wall at bike
speed), inflate (break3: a pump far too slow, a clock; fix3: a pellet burns in a flash and gas fills the bag), bounce
(break4: a hard bag throws the head back; fix4: holes let gas out and the head sinks in softly), timeline (reveal: the
airbag's bar is a quarter of a blink's; stat), tag (a beach float blown up by mouth all afternoon).
"""
from v2_base import *  # noqa: F401,F403

DUMMY = ("#F2C94C", "#D9A93A", "#A87C1F")
BAG = ("#F8FAFC", "#E2E8F0", "#CBD5E1")
SEAT = ("#3B4252", "#2E3440")
CARBODY = ("#E5484D", "#B42318")


def target(c, x, y, r, a=1.0):
    """The black and yellow quarter target painted on a crash-test dummy's head."""
    c.drawCircle(x, y, r, P("#111827", a))
    p = skia.Path()
    p.moveTo(x, y)
    p.arcTo(R(x - r, y - r, 2 * r, 2 * r), 0, 90, False)
    p.close()
    c.drawPath(p, P("#FACC15", a))
    p = skia.Path()
    p.moveTo(x, y)
    p.arcTo(R(x - r, y - r, 2 * r, 2 * r), 180, 90, False)
    p.close()
    c.drawPath(p, P("#FACC15", a))


def dummy(c, x, y, s, lean=0.0, head=0.0, a=1.0):
    """A crash-test dummy seated, facing right; (x, y) = the hip; lean 0..1 throws the body forward, head -1..1 tips
    the head back (-) or forward (+)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-40, -10, 200, 54, 26), P(DUMMY[1], a))                 # thighs
    c.drawRRect(rr(130, 20, 46, 160, 22), P(DUMMY[1], a))                  # shins
    c.drawRRect(rr(120, 170, 90, 34, 14), P("#1F2937", a))                 # shoes
    c.save()
    c.rotate(28 * lean)
    c.drawRRect(rr(-55, -250, 110, 260, 44), P(DUMMY[0], a))               # torso
    c.drawRect(R(-55, -120, 110, 12), P("#111827", 0.8 * a))
    c.drawRRect(rr(-20, -230, 150, 40, 20), P(DUMMY[2], a))                # arm reaching to the wheel
    c.drawCircle(0, -290, 16, P("#111827", a))                             # neck
    c.save()
    c.translate(0, -300)
    c.rotate(-22 * head)
    c.drawCircle(10, -60, 62, P(DUMMY[0], a))                              # head
    target(c, -6, -64, 24, a)
    c.drawRect(R(46, -70, 22, 6), P("#111827", 0.7 * a))
    c.restore()
    c.restore()
    c.restore()


def car_interior(c, t, shake=0.0):
    """The front of a car cut open from the side: windshield, dashboard, steering column; returns the wheel hub."""
    vrect(c, 0, 0, W, 1260, ["#16213E", "#1F2B4D", "#141B2E"], [0.0, 0.5, 1.0])
    for k in range(9):                                       # the test hall's lights
        add_glow(c, 80 + k * 120, 120, 30, "#FFF1C9", 0.5)
    c.save()
    c.translate(math.sin(t * 60) * shake * 6, math.cos(t * 50) * shake * 4)
    body = skia.Path()                                       # the car's shell
    body.moveTo(60, 1120)
    body.lineTo(60, 760)
    body.cubicTo(120, 560, 260, 470, 420, 450)
    body.lineTo(700, 440)
    body.cubicTo(820, 470, 900, 600, 1010, 680)
    body.lineTo(1060, 700)
    body.lineTo(1060, 1120)
    body.close()
    c.drawPath(body, P("#0F172A", 0.6))
    c.drawPath(body, P(CARBODY[0], 1, stroke=18))
    ws = skia.Path()                                         # windshield
    ws.moveTo(700, 446)
    ws.cubicTo(800, 470, 880, 590, 980, 670)
    c.drawPath(ws, P("#93C5FD", 0.8, stroke=12))
    c.drawRRect(rr(760, 700, 300, 120, 30), P(SEAT[0]))     # dashboard
    c.drawRect(R(820, 820, 60, 300), P(SEAT[1]))
    c.drawRRect(rr(150, 600, 140, 420, 50), P(SEAT[0]))     # seat back
    c.drawRRect(rr(150, 960, 340, 90, 30), P(SEAT[0]))      # seat
    col = skia.Path()                                        # steering column and wheel
    col.moveTo(840, 780)
    col.lineTo(690, 700)
    c.drawPath(col, P("#475569", 1, stroke=30))
    c.save()
    c.translate(680, 690)
    c.rotate(-62)
    c.drawOval(R(-110, -26, 220, 52), P("#111827", 1, stroke=18))
    c.drawCircle(0, 0, 34, P("#334155"))
    c.restore()
    c.restore()
    return 680, 690


def bag(c, hub, k, soft=0.0, hard=0.0, holes=0.0, t=0.0, a=1.0, tint=None):
    """The airbag growing out of the wheel hub toward the driver: k 0..1 how full, soft 0..1 sags, hard 0..1 a tight
    ball, holes 0..1 shows vents puffing."""
    if k <= 0.01:
        return
    hx, hy = hub
    w_ = 330 * e_out(k) * (1 - 0.18 * soft)
    h_ = 300 * e_out(k) * (1 - 0.1 * soft)
    cx, cy = hx - w_ * 0.42, hy - 40 * k
    wob = math.sin(t * 20) * 6 * (1 - k) * k
    rect_ = R(cx - w_ / 2 + wob, cy - h_ / 2, w_, h_)
    c.drawOval(rect_, P("#000000", 0.25 * a, blur=16))
    c.drawOval(rect_, rad_paint(cx - w_ * 0.2, cy - h_ * 0.25, max(w_, h_) * 0.75,
                                [tint or BAG[0], BAG[1], BAG[2]], [0.0, 0.6, 1.0], a=a))
    inner = R(cx - w_ * 0.36 + wob, cy - h_ * 0.36, w_ * 0.72, h_ * 0.72)
    c.drawOval(inner, P(BAG[2], 0.55 * a, stroke=3))
    c.drawOval(R(cx - w_ * 0.3 + wob, cy - h_ * 0.38, w_ * 0.32, h_ * 0.2), P("#FFFFFF", 0.5 * a, blur=10))
    if hard > 0:
        c.drawOval(rect_, P("#94A3B8", 0.8 * hard * a, stroke=6))
    if soft > 0:
        for j in range(4):                                   # folds as it sags
            yy = cy - h_ * 0.3 + j * h_ * 0.2
            c.drawLine(cx - w_ * 0.35, yy, cx + w_ * 0.25, yy + 10, P(BAG[2], 0.7 * soft * a, stroke=4))
    if holes > 0:
        for side in (-1, 1):
            vx, vy = cx + w_ * 0.18, cy + side * h_ * 0.42
            c.drawCircle(vx, vy, 13, P("#475569", holes * a))
            for q in range(6):
                u = (t * 2.2 + q / 6) % 1.0
                c.drawCircle(vx + u * 60, vy + side * u * 90, 10 + 26 * u, P("#E2E8F0", 0.55 * holes * (1 - u) * a))
    return cx, cy


def eye(c, x, y, s, closed, a=1.0):
    """A big eye; closed 0..1 lowers the eyelid."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-120, 0)
    p.quadTo(0, -110, 120, 0)
    p.quadTo(0, 110, -120, 0)
    p.close()
    c.drawPath(p, P("#F8FAFC", a))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawCircle(0, 0, 46, P("#2563EB", a))
    c.drawCircle(0, 0, 22, P("#0B1120", a))
    c.drawCircle(-12, -14, 9, P("#FFFFFF", a))
    lid = closed * 120
    c.drawRect(R(-130, -120, 260, lid + 10), P(DUMMY[1], a))
    c.drawLine(-130, -110 + lid + 10, 130, -110 + lid + 10, P("#7C5A12", a, stroke=6))
    c.restore()
    c.drawPath(p, P("#7C5A12", a, stroke=6))
    c.restore()


def road_car(c, x, y, s, bump=0.0, t=0.0):
    c.save()
    c.translate(x, y - bump * 40)
    c.rotate(-6 * bump)
    c.scale(s, s)
    c.drawRRect(rr(-190, -90, 380, 90, 34), P(CARBODY[0]))
    c.drawRRect(rr(-110, -160, 220, 80, 30), P(CARBODY[1]))
    c.drawRRect(rr(-95, -150, 90, 56, 10), P("#93C5FD"))
    c.drawRRect(rr(5, -150, 90, 56, 10), P("#93C5FD"))
    for wx in (-115, 115):
        c.drawCircle(wx, 0, 44, P("#111827"))
        c.drawCircle(wx, 0, 18, P("#9CA3AF"))
        ang = t * 12
        c.drawLine(wx, 0, wx + math.cos(ang) * 16, math.sin(ang) * 16, P("#4B5563", 1, stroke=4))
    c.restore()


class Airbag(EpisodeV2):
    BUILD_NO = 120
    LOOK = 3
    FIRST_SET = "lab"
    CLEAR = "#0B1120"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "AIRBAG", "ar_sa": "الوسادة الهوائية"}
    EMPH = {"en": ["AIRBAG", "FILLS", "BLINK", "READY", "FAST", "WEIGHT", "CHIP", "MOVING", "POTHOLES", "NOTHING",
                   "COMPUTER", "REAL", "WALL", "BIKE", "PUMPING", "SLOW", "PELLET", "FLASH", "GAS", "NITROGEN", "BALL",
                   "BOUNCE", "HOLES", "SOFT", "FOLLOW", "OFFSIDE", "TWENTIETH", "QUARTER", "AMERICA", "FIFTY",
                   "LIVES", "CONGRATS", "YOURSELF", "FLOAT", "AFTERNOON"],
            "ar_sa": ["الوسادة", "تنتفخ", "رمشة", "جاهزة", "بالسرعة", "قطعة", "شريحة", "تندفع", "الحفرة", "كمبيوتر",
                      "الحقيقي", "والمضخة", "بطيئة", "حبة", "لحظة", "غاز", "الكورة", "يرتد", "فتحات", "طرية",
                      "تابعنا", "التسلل", "ربع", "أمريكا", "خمسين", "مبروك", "بنفسك", "عوّامة", "ساعة"]}
    KEYS = {"ar_sa": {
        ("hook", "AIRBAG"): "الوساده", ("hook", "FILLS"): "تنتفخ", ("hook", "BLINK"): "رمشه",
        ("break1", "READY"): "جاهزه", ("break1", "FAST"): "السرعه",
        ("fix1", "WEIGHT"): "قطعه", ("fix1", "CHIP"): "شريحه", ("fix1", "MOVING"): "تندفع",
        ("break2", "POTHOLES"): "الحفره", ("break2", "NOTHING"): "وقتها",
        ("fix2", "COMPUTER"): "كمبيوتر", ("fix2", "REAL"): "الحقيقي",
        ("break3", "PUMPING"): "والمضخه", ("break3", "SLOW"): "بطييه",
        ("fix3", "PELLET"): "حبه", ("fix3", "FLASH"): "لحظه", ("fix3", "GAS"): "غاز",
        ("break4", "BALL"): "الكوره", ("break4", "BOUNCE"): "يرتد",
        ("fix4", "HOLES"): "فتحات", ("fix4", "SOFT"): "طريه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "OFFSIDE"): "التسلل",
        ("reveal", "HOW"): "كيف", ("reveal", "FEELING"): "يصير", ("reveal", "QUARTER"): "ربع",
        ("stat", "AMERICA"): "امريكا", ("stat", "FIFTY"): "خمسين", ("stat", "THIRTY"): "شخص",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BLINK"): "رمشه", ("tag", "FLOAT"): "عوامه", ("tag", "AFTERNOON"): "ساعه"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the World Cup's offside robot"),
                   "stat": [("USA", "FRONT AIRBAGS"), ("50,000+", "LIVES SAVED"), ("30", "YEARS")],
                   "L": {"fills": "FULL BEFORE YOU BLINK", "ready": "HOW IS IT READY THAT FAST?", "weight": "A TINY WEIGHT",
                         "chip": "ON A CHIP", "moving": "IT KEEPS MOVING, LIKE YOU", "pothole": "A POTHOLE: NO!",
                         "computer": "ONLY A REAL CRASH", "wall": "A WALL AT BIKE SPEED", "slow": "A PUMP: TOO SLOW",
                         "pellet": "A PELLET BURNS", "gas": "A BURST OF GAS", "ball": "TOO HARD: IT BOUNCES",
                         "holes": "HOLES LET GAS OUT", "soft": "SOFT WHEN YOU REACH IT", "blink": "A BLINK",
                         "airbag": "AN AIRBAG", "quarter": "A QUARTER OF A BLINK", "name": "AIRBAG",
                         "float": "A BEACH FLOAT...", "afternoon": "...ALL AFTERNOON", "fire": "FIRE!", "nofire": "NO",
                         "ms0": "0", "ms50": "1/20 s", "ms200": "1/5 s"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: روبوت التسلل"),
                      "stat": [("1/20", "ثانية وتنتفخ"), ("50,000+", "شخص نجوا"), ("1/4", "رمشة عين")],
                      "L": {"fills": "تنتفخ قبل ما ترمش", "ready": "كيف تجهز بالسرعة هذي؟", "weight": "قطعة صغيرة",
                            "chip": "في شريحة", "moving": "تندفع مثلك", "pothole": "حفرة: لا!",
                            "computer": "الحادث الحقيقي وبس", "wall": "صدمة قوية", "slow": "المضخة بطيئة",
                            "pellet": "حبة تحترق", "gas": "غاز ينفخ الوسادة", "ball": "قاسية: يرتد الراس",
                            "holes": "فتحات يطلع منها الغاز", "soft": "طرية لما توصلها", "blink": "رمشة العين",
                            "airbag": "الوسادة", "quarter": "ربع رمشة", "name": "الوسادة الهوائية",
                            "float": "عوامة البحر...", "afternoon": "...نُص ساعة", "fire": "انطلق!", "nofire": "لا",
                            "ms0": "0", "ms50": "1/20", "ms200": "1/5"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "airbag": ("hook", "AIRBAG", 0.15), "fills": ("hook", "FILLS", 0.45), "blink": ("hook", "BLINK", 0.9),
            "ready": ("break1", "READY", 0.6), "fast": ("break1", "FAST", 0.9),
            "weight": ("fix1", "WEIGHT", 0.1), "chip": ("fix1", "CHIP", 0.3), "moving": ("fix1", "MOVING", 0.8),
            "pothole": ("break2", "POTHOLES", 0.1), "nothing": ("break2", "NOTHING", 0.9),
            "computer": ("fix2", "COMPUTER", 0.2), "real": ("fix2", "REAL", 0.6),
            "pumping": ("break3", "PUMPING", 0.2), "slow": ("break3", "SLOW", 0.8),
            "pellet": ("fix3", "PELLET", 0.2), "flash": ("fix3", "FLASH", 0.45), "gas": ("fix3", "GAS", 0.6),
            "ball": ("break4", "BALL", 0.5), "bounce": ("break4", "BOUNCE", 0.8),
            "holes": ("fix4", "HOLES", 0.25), "soft": ("fix4", "SOFT", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "offside": ("cta", "OFFSIDE", 0.9),
            "how": ("reveal", "HOW", 0.05), "feel": ("reveal", "FEELING", 0.4), "quarter": ("reveal", "QUARTER", 0.85),
            "s1": ("stat", "AMERICA", 0.1), "s2": ("stat", "FIFTY", 0.5), "s3": ("stat", "THIRTY", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_blink": ("tag", "BLINK", 0.2), "t_float": ("tag", "FLOAT", 0.6), "t_aft": ("tag", "AFTERNOON", 0.9)})
        T["ready1"] = max(T["ready"], s("break1") + 0.3)
        T["moving1"] = max(T["moving"], T["weight"] + 0.6)
        T["noth1"] = max(T["nothing"], T["pothole"] + 0.5)
        T["real1"] = max(T["real"], T["computer"] + 0.5)
        T["slow1"] = max(T["slow"], T["pumping"] + 0.4)
        T["gas1"] = max(T["gas"], T["flash"] + 0.3)
        T["bounce1"] = max(T["bounce"], T["ball"] + 0.3)
        T["soft1"] = max(T["soft"], T["holes"] + 0.5)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        self.cut(s("fix1") - 0.12, "chip", 1)
        self.cut(s("break2") - 0.12, "road", -1)
        self.cut(s("break3") - 0.12, "inflate", 1)
        self.cut(s("break4") - 0.12, "bounce", -1)
        self.cut(s("cta") - 0.12, "lab", 1)
        self.cut(s("reveal") - 0.12, "timeline", -1)
        self.cut(s("closer") - 0.12, "lab", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["ready1"], T["moving1"]), (T["noth1"], T["real1"]), (T["slow1"], T["gas1"]), (T["bounce1"], T["soft1"])]
        self.shakes = [(T["fills"] - 0.3, 0.45, 12), (T["moving1"] - 0.4, 0.3, 6), (T["pothole"], 0.35, 8),
                       (T["real1"], 0.3, 6), (T["flash"], 0.4, 10), (T["bounce1"], 0.35, 8), (T["soft1"], 0.25, 4),
                       (T["quarter"], 0.3, 5), (s("closer") + 0.2, 0.35, 6), (T["t_aft"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1F2B4D", "#0B1120"])

    # ------------------------------------------------------------------ set: lab (hook, break1, cta, closer)
    def draw_lab(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 120), 0.35, 0.35
        if ph in ("hook", "break1"):
            fire = T["fills"] - 0.35
            k = prog(t, fire, fire + 0.9)
            hub = car_interior(c, t, shake=prog(t, fire - 0.2, fire) * (1 - prog(t, fire + 0.4, fire + 0.9)))
            dummy(c, 250, 960, 1.0, lean=0.35 * prog(t, fire - 0.2, fire + 0.4) * (1 - 0.6 * k), head=0.4 * k)
            bag(c, hub, k, t=t)
            if t >= fire - 0.05 and t < fire + 0.25:
                add_glow(c, hub[0], hub[1], 260, "#FFFFFF", 0.7 * (1 - prog(t, fire, fire + 0.25)))
            closed = prog(t, T["fills"], T["blink"] + 1.2)         # the blink, in slow motion: still closing
            eye(c, 840, 300, 0.75, 0.85 * closed, a=prog(t, 0.0, 0.3))
            if ph == "break1":
                c.drawRect(R(0, 0, W, 1260), P("#0B1120", 0.35 * prog(t, s("break1"), s("break1") + 0.5)))
                tmr = 0.03
            else:
                tmr = 0.03 * clamp(prog(t, fire, fire + 0.9))
            c.drawRRect(rr(60, 230, 300, 90, 20), P("#0F172A", 0.85))
            text(c, f"{tmr:.3f} s", 210, 292, 54, "#FDE68A", "Poppins-Black")
            self.ui["hub"] = hub
        elif ph == "cta":
            hub = car_interior(c, t)
            dummy(c, 250, 960, 1.0)
            eye(c, 840, 300, 0.75, 0.0)
        else:                                                   # closer: safe in the full bag, warm light
            self.post.light, self.post.rays, self.post.dust = (900, 300), 0.5, 0.4
            hub = car_interior(c, t)
            add_glow(c, 900, 300, 380, "#FFD9A0", 0.35)
            dummy(c, 250, 960, 1.0, lean=0.25, head=0.15)
            bag(c, hub, 1.0, soft=0.25, t=t, tint="#FFFFFF")
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#141B2E", "#05070F"]))

    def ui_lab(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 430, "fills", T["fills"] + 0.2, s("break1") + 0.2, accent=HILITE, size=50)
        elif ph == "break1":
            self.chip(540, 430, "ready", T["ready"] - 0.5, s("fix1") - 0.1, accent=HILITE, size=44)
            self.badge("alert", T["ready1"], s("fix1") - 0.2, x=950, y=560)
        elif ph == "closer":
            self.chip(540, 430, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: chip (fix1)
    def draw_chip(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.25
        vrect(c, 0, 0, W, 1260, ["#0F1F2E", "#123247", "#0B1A26"], [0.0, 0.5, 1.0])
        k = e_back(prog(t, T["weight"] - 0.3, T["chip"] + 0.2))
        stop = prog(t, T["moving"] - 0.7, T["moving1"])
        swing = 90 * e_out(stop) * (1 - prog(t, T["moving1"] + 0.6, T["moving1"] + 1.4))
        cx, cy = 540, 700
        # the chip: a dark package with legs, cut open to show the tiny weight on springs
        c.drawRRect(rr(cx - 330, cy - 260, 660, 520, 30), P("#1F2937"))
        for j in range(8):
            for side in (-1, 1):
                c.drawRect(R(cx - 300 + j * 80, cy + side * 260 + (0 if side > 0 else -40), 30, 40), P("#CBD5E1"))
        c.drawRRect(rr(cx - 280, cy - 210, 560, 420, 20), P("#334155"))
        c.drawRRect(rr(cx - 260, cy - 190, 520, 380, 16), P("#0F172A"))
        wx = cx + swing
        for side in (-1, 1):                                    # springs (zigzags) from the frame to the weight
            x0, x1 = (cx - 250, wx - 90) if side < 0 else (wx + 90, cx + 250)
            pth = skia.Path()
            pth.moveTo(x0, cy)
            n = 10
            for i in range(1, n + 1):
                xx = lerp(x0, x1, i / n)
                pth.lineTo(xx, cy + (30 if i % 2 else -30) * (1 if i < n else 0))
            c.drawPath(pth, P("#94A3B8", k, stroke=6))
        c.drawRRect(rr(wx - 90, cy - 90, 180, 180, 16), lin_paint(wx - 90, cy - 90, wx + 90, cy + 90, ["#E2E8F0", "#94A3B8"], a=k))
        for j in range(5):                                      # comb fingers that measure the move
            c.drawRect(R(wx - 70 + j * 32, cy + 90, 10, 60), P("#94A3B8", k))
            c.drawRect(R(cx - 86 + j * 32, cy + 150, 10, 40), P("#FDE68A", k))
        if stop > 0:                                            # the car stops: a red arrow backwards
            c.drawLine(cx + 260, 380, cx - 200, 380, P(WARN, stop, stroke=14))
            c.drawLine(cx - 200, 380, cx - 160, 350, P(WARN, stop, stroke=14))
            c.drawLine(cx - 200, 380, cx - 160, 410, P(WARN, stop, stroke=14))
            c.save()                                            # the dummy leans forward too
            c.translate(170, 1180)
            c.scale(0.42, 0.42)
            dummy(c, 0, 0, 1.0, lean=0.9 * e_out(stop) * (1 - prog(t, T["moving1"] + 0.6, T["moving1"] + 1.4)))
            c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1A26", "#05070F"]))
        self.ui["w"] = (wx, cy)

    def ui_chip(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "weight", T["weight"] - 0.2, T["chip"] - 0.1, accent="#E2E8F0", size=52)
        self.chip(540, 300, "chip", T["chip"] - 0.1, T["moving"] - 0.5, accent="#FDE68A", size=52)
        self.chip(540, 300, "moving", T["moving"] - 0.5, s("break2") - 0.12, accent=GOOD, size=48)
        self.badge("check", T["moving1"], s("break2") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: road (break2, fix2)
    def draw_road(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (880, 220), 0.35, 0.2
        vrect(c, 0, 0, W, 900, ["#4A78C2", "#9CC3E8", "#F2D3A5"], [0.0, 0.7, 1.0])
        add_glow(c, 880, 220, 180, "#FFE9B0", 0.6)
        c.drawRect(R(0, 900, W, 360), P("#3B3F48"))
        for j in range(8):
            x = (j * 160 - t * 300) % (W + 160) - 80
            c.drawRect(R(x, 1080, 80, 12), P("#F5E6B8", 0.8))
        if ph == "break2":
            px = (700 - t * 300) % (W + 400) - 200 if t < T["pothole"] else lerp(700, 560, prog(t, T["pothole"] - 0.4, T["pothole"]))
            c.drawOval(R(560 - 70, 1000, 140, 36), P("#1A1C22"))       # the pothole
            bump = math.exp(-((t - T["pothole"]) * 5) ** 2)
            road_car(c, 560, 1000, 1.0, bump=bump, t=t)
            ghost = prog(t, T["noth1"] - 0.6, T["noth1"])
            if ghost > 0:                                       # a bag that fired here would hit for nothing
                c.save()
                c.translate(560, 1000 - 220)
                c.drawOval(R(-120 * ghost, -80 * ghost, 240 * ghost, 160 * ghost), P("#F8FAFC", 0.5 * ghost))
                c.drawLine(-90, -90, 90, 90, P(WARN, ghost, stroke=16))
                c.drawLine(90, -90, -90, 90, P(WARN, ghost, stroke=16))
                c.restore()
        else:                                                   # the computer's meter: pothole low, crash over the line
            road_car(c, 360, 1060, 0.7, t=t)
            c.drawRRect(rr(560, 520, 420, 520, 30), P("#0F172A", 0.92))
            c.drawRRect(rr(560, 520, 420, 520, 30), P("#334155", 1, stroke=6))
            base_y, top_y = 990, 590
            line_y = lerp(base_y, top_y, 0.62)
            c.drawLine(590, line_y, 950, line_y, P(WARN, 1, stroke=6))
            for j, (lab_, val, t0) in enumerate((("pothole", 0.25, T["computer"] - 0.4), ("wall", 0.9, T["real"] - 0.2))):
                k = e_out(prog(t, t0, t0 + 0.5))
                x = 660 + j * 180
                hgt = (base_y - top_y) * val * k
                col = GOOD if val < 0.62 else WARN
                c.drawRect(R(x - 50, base_y - hgt, 100, hgt), P(col, 0.95))
            fired = prog(t, T["real1"], T["real1"] + 0.3)
            if fired > 0:
                c.drawOval(R(800, 560, 120 * fired, 80 * fired), P("#F8FAFC", 0.9 * fired))
            # a bike rides into a wall: the strength that counts as a crash
            bk = prog(t, T["real"] - 0.6, T["real"])
            if bk > 0:
                bx = lerp(-60, 150, bk)
                c.drawRect(R(190, 760, 26, 160), P("#9CA3AF"))
                c.drawCircle(bx - 30, 900, 22, P("#111827", 1, stroke=6))
                c.drawCircle(bx + 30, 900, 22, P("#111827", 1, stroke=6))
                c.drawLine(bx - 30, 900, bx + 30, 900, P("#2563EB", 1, stroke=6))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#3B3F48", "#05070F"]))

    def ui_road(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 300, "pothole", T["pothole"] - 0.1, s("fix2") - 0.12, accent=WARN, size=56)
            self.badge("alert", T["noth1"], s("fix2") - 0.2, x=160, y=470)
            self.red(T["noth1"], 1.0)
        else:
            self.chip(540, 300, "computer", T["computer"] - 0.2, T["real"] - 0.1, accent="#93C5FD", size=50)
            self.chip(540, 300, "wall", T["real"] - 0.1, s("break3") - 0.12, accent=GOOD, size=50)
            self.badge("check", T["real1"], s("break3") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: inflate (break3, fix3)
    def draw_inflate(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#1E1B2E", "#2A2540", "#1A1726"], [0.0, 0.5, 1.0])
        if ph == "break3":                                      # a pump, far too slow, and a clock
            k = prog(t, s("break3"), self.tl.e("break3"))
            c.drawRect(R(220, 700, 60, 360), P("#64748B"))
            hy = 640 + 60 * (0.5 + 0.5 * math.sin(t * 3))
            c.drawRect(R(170, hy, 160, 30), P("#94A3B8"))
            c.drawRect(R(240, hy, 20, 700 - hy), P("#CBD5E1"))
            hose = skia.Path()
            hose.moveTo(250, 1060)
            hose.cubicTo(380, 1160, 500, 980, 600, 860)
            c.drawPath(hose, P("#334155", 1, stroke=14))
            c.drawOval(R(600, 760, 80 + 40 * k, 60 + 30 * k), P(BAG[1]))
            cx_, cy_ = 790, 520
            c.drawCircle(cx_, cy_, 110, P("#F8FAFC"))
            c.drawCircle(cx_, cy_, 110, P("#334155", 1, stroke=8))
            ang = -math.pi / 2 + t * 4
            c.drawLine(cx_, cy_, cx_ + math.cos(ang) * 86, cy_ + math.sin(ang) * 86, P(WARN, 1, stroke=8))
            c.drawLine(cx_, cy_, cx_ + math.cos(ang / 12) * 56, cy_ + math.sin(ang / 12) * 56, P("#111827", 1, stroke=10))
        else:                                                   # the inflator: a pellet burns, gas floods the bag
            fl = prog(t, T["flash"] - 0.15, T["flash"] + 0.1)
            gas = e_out(prog(t, T["flash"], T["gas1"] + 0.3))
            cx, cy = 540, 980
            c.drawRRect(rr(cx - 170, cy - 90, 340, 180, 40), P("#64748B"))
            c.drawRRect(rr(cx - 150, cy - 70, 300, 140, 30), P("#1F2937"))
            for j in range(6):                                  # pellets
                k_ = clamp(1 - fl * 2 + j * 0.1)
                c.drawCircle(cx - 100 + j * 40, cy, 16 * max(0.2, k_), P("#F59E0B", 0.9))
            if fl > 0:
                add_glow(c, cx, cy, 260, "#FFB25E", 0.9 * fl * (1 - prog(t, T["flash"] + 0.1, T["flash"] + 0.6)))
            # the bag fills above, the gas drawn as N2 pairs rushing in
            c.save()
            c.translate(cx, cy - 330)
            w_, h_ = 520 * gas + 40, 420 * gas + 30
            c.drawOval(R(-w_ / 2, -h_ / 2, w_, h_), rad_paint(-w_ * 0.2, -h_ * 0.25, max(w_, h_) * 0.7, [BAG[0], BAG[1], BAG[2]]))
            rng = random.Random(4)
            for i in range(int(40 * gas)):
                x = rng.uniform(-w_ * 0.38, w_ * 0.38)
                y = rng.uniform(-h_ * 0.35, h_ * 0.35) + math.sin(t * 6 + i) * 6
                c.drawCircle(x - 7, y, 8, P("#3B82F6", 0.8))
                c.drawCircle(x + 7, y, 8, P("#3B82F6", 0.8))
            c.restore()
            for j in range(10):                                 # the rush from the canister
                u = (t * 3 + j / 10) % 1.0
                c.drawLine(cx - 60 + j * 12, cy - 90 - u * 160, cx - 60 + j * 12, cy - 120 - u * 160, P("#93C5FD", 0.7 * gas, stroke=6))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#1A1726", "#05070F"]))

    def ui_inflate(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 300, "slow", T["pumping"] - 0.2, s("fix3") - 0.12, accent=WARN, size=56)
            self.badge("alert", T["slow1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["slow1"], 1.0)
        else:
            self.chip(540, 300, "pellet", T["pellet"] - 0.2, T["gas"] - 0.25, accent="#F59E0B", size=56)
            self.chip(540, 300, "gas", T["gas"] - 0.25, s("break4") - 0.12, accent=GOOD, size=56)
            self.badge("check", T["gas1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: bounce (break4, fix4)
    def draw_bounce(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 140), 0.3, 0.3
        hub = car_interior(c, t)
        if ph == "break4":
            hit = T["bounce1"] - 0.3
            fw = e_in(prog(t, hit - 0.6, hit))
            back = e_out(prog(t, hit, hit + 0.5)) * (1 - prog(t, hit + 0.9, hit + 1.8))
            dummy(c, 250, 960, 1.0, lean=0.55 * fw - 0.25 * back, head=-1.0 * back)
            bag(c, hub, 1.0, hard=1.0, t=t, tint="#E2E8F0")
            if back > 0:
                for j in range(3):
                    c.drawLine(420 - j * 30, 380 + j * 40, 300 - j * 30, 360 + j * 40, P(WARN, back, stroke=10))
        else:
            fw = e_io(prog(t, T["holes"], T["soft1"] + 0.3))
            dummy(c, 250, 960, 1.0, lean=0.5 * fw, head=0.25 * fw)
            hv = prog(t, T["holes"] - 0.3, T["holes"] + 0.2)
            bag(c, hub, 1.0, soft=0.7 * fw, holes=hv, t=t)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#141B2E", "#05070F"]))

    def ui_bounce(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 300, "ball", T["ball"] - 0.3, s("fix4") - 0.12, accent=WARN, size=52)
            self.badge("alert", T["bounce1"], s("fix4") - 0.2, x=920, y=470)
            self.red(T["bounce1"], 1.0)
        else:
            self.chip(540, 300, "holes", T["holes"] - 0.2, T["soft"] - 0.3, accent="#93C5FD", size=50)
            self.chip(540, 300, "soft", T["soft"] - 0.3, s("cta") - 0.12, accent=GOOD, size=50)
            self.badge("check", T["soft1"], s("cta") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: timeline (reveal, stat)
    def draw_timeline(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.25, 0.25
        vrect(c, 0, 0, W, 1260, ["#101828", "#1D2A44", "#101828"], [0.0, 0.5, 1.0])
        x0, x1, y_ = 120, 960, 760
        k_stat = prog(t, s("stat") - 0.1, s("stat") + 0.4)
        c.save()
        c.translate(0, 150 * e_io(k_stat))
        c.drawLine(x0, y_ + 160, x1, y_ + 160, P("#64748B", 1, stroke=6))
        for j, key in enumerate(("ms0", "ms50", "ms200")):
            x = (x0, x0 + (x1 - x0) * 0.25, x1)[j]
            c.drawLine(x, y_ + 145, x, y_ + 175, P("#94A3B8", 1, stroke=5))
            text(c, self.L[key], x, y_ + 230, 40, "#CBD5E1", "Poppins-Bold")
        kb = e_out(prog(t, T["feel"] - 0.3, T["feel"] + 0.6))         # the airbag: sense, fire, fill
        segs = [(0.0, 0.08, "#93C5FD"), (0.08, 0.12, "#F59E0B"), (0.12, 0.25, "#F8FAFC")]
        for a0, a1, col in segs:
            ln = clamp((kb * 0.25 - a0) / (a1 - a0))
            if ln > 0:
                c.drawRRect(rr(x0 + (x1 - x0) * a0, y_ - 40, (x1 - x0) * (a1 - a0) * ln, 80, 18), P(col))
        kl = e_out(prog(t, s("reveal"), T["feel"] + 0.2))           # the blink, four times longer
        c.drawRRect(rr(x0, y_ - 240, (x1 - x0) * kl, 80, 18), P(DUMMY[0], 0.95))
        eye(c, x0 + (x1 - x0) * kl - 10, y_ - 330, 0.45, clamp(kl))
        q = prog(t, T["quarter"] - 0.3, T["quarter"] + 0.3)
        if q > 0:
            for j in range(1, 4):
                xx = x0 + (x1 - x0) * j * 0.25
                dashed(c, xx, y_ - 260, xx, y_ - 180, "#FFFFFF", w=4, dash=10, gap=8, a=q)
            add_glow(c, x0 + (x1 - x0) * 0.125, y_, 160, HILITE, 0.4 * q)
        c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#101828", "#05070F"]))

    def ui_timeline(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(270, 470, "blink", s("reveal") + 0.1, s("stat") - 0.1, accent=DUMMY[0], size=40)
            self.chip(270, 640, "airbag", T["feel"] - 0.1, s("stat") - 0.1, accent="#F8FAFC", size=40)
            self.chip(540, 300, "quarter", T["quarter"] - 0.2, s("stat") - 0.1, accent=HILITE, size=54)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (800, 420), 0.45, 0.25
        aft = prog(t, T["t_float"], T["t_aft"] + 0.6)
        vrect(c, 0, 0, W, 760, [mix("#5AA9E6", "#3A2D6B", aft), mix("#BFE3F2", "#F08A5D", aft)])
        sun_y = lerp(260, 640, aft)
        add_glow(c, 800, sun_y, 200, "#FFD27A", 0.6)
        c.drawCircle(800, sun_y, 50, P("#FFE9A8"))
        c.drawRect(R(0, 700, W, 140), lin_paint(0, 700, 0, 840, ["#2E9CB8", "#1D7C99"]))
        c.drawRect(R(0, 820, W, 440), lin_paint(0, 820, 0, 1260, ["#F1D9A6", "#D9B97C"]))
        fl = clamp(0.1 + 0.9 * aft ** 1.6)                      # the float, puffed up slowly
        c.save()
        c.translate(640, 1000)
        c.scale(0.4 + 0.6 * fl, 0.25 + 0.75 * fl)
        c.drawOval(R(-220, -70, 440, 140), P("#F472B6"))
        c.drawOval(R(-130, -30, 260, 60), P("#D9B97C"))
        c.drawOval(R(-220, -70, 440, 140), P("#FFFFFF", 0.35, stroke=12))
        c.restore()
        red = clamp(aft * 1.2)
        person(c, 330, 1130, 300, "#0EA5E9", t, pose="stand", face=1, skin=mix("#E8B48A", "#E5484D", 0.6 * red), hair="#1F1A17")
        c.drawLine(395, 900, 560, 990, P("#94A3B8", 1, stroke=8))      # the float's valve to the mouth
        for j in range(3):                                      # puffs of breath
            u = (t * 1.5 + j / 3) % 1.0
            c.drawCircle(400 + u * 150, 905 + u * 80, 10 + 8 * u, P("#FFFFFF", 0.5 * (1 - u)))
        bl = prog(t, T["t_blink"] - 0.3, T["t_blink"] + 0.1) * (1 - prog(t, T["t_float"] - 0.4, T["t_float"]))
        if bl > 0:                                              # the airbag in a blink, top right
            c.drawOval(R(760, 340, 220 * bl, 160 * bl), P("#F8FAFC", bl))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#D9B97C", "#0C0A06"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 300, "float", T["t_float"] - 0.3, T["t_aft"] - 0.2, accent="#F472B6", size=54)
        self.chip(540, 300, "afternoon", T["t_aft"] - 0.2, self.duration + 1, accent=WARN, size=54)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        fire = T["fills"] - 0.35
        ev = [(0.05, sfx.hum(2.6, 90.0), -18), (T["airbag"], sfx.tick(), -8), (fire - 0.15, sfx.thud(0.5, 61), -2),
              (fire, boom(0.9, 62), -4), (fire + 0.05, sfx.whoosh(0.5, True, 63), -6), (T["blink"], sfx.ding(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["ready1"], sfx.tick(), -6)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 65), -6), (T["weight"], sfx.click(66), -6),
               (T["moving1"] - 0.5, sfx.thud(0.4, 67), -6), (T["moving1"], sfx.ding(), -8), (T["moving1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 68), -6), (T["pothole"], sfx.thunk(69), -4),
               (T["noth1"], sfx.womp(), -10), (T["noth1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["computer"], sfx.beep(1500.0, 0.08), -10), (T["real1"], sfx.pop(70), -4), (T["real1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 71), -6), (T["pumping"], sfx.hiss(1.4, 72), -14),
               (T["slow1"], sfx.tick(), -6), (T["slow1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["flash"] - 0.15, boom(0.8, 73), -6), (T["flash"], sfx.whoosh(0.5, True, 74), -6),
               (T["gas1"], sfx.ding(), -8), (T["gas1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 75), -6), (T["bounce1"] - 0.3, sfx.thunk(76), -4),
               (T["bounce1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["holes"], sfx.hiss(1.0, 77), -12), (T["soft1"], sfx.ding(), -8), (T["soft1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["feel"], sfx.whoosh(0.4, True, 95), -10),
               (T["quarter"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_blink"], sfx.pop(105), -6),
               (T["t_float"], sfx.hiss(1.2, 106), -14), (T["t_aft"], sfx.womp(), -8)]
        return ev


NAME = "airbag"
EPISODE = Airbag
