"""Episode 140 - why the crew dims the cabin lights before a night take-off (eyes need about 20 to 30 minutes to see best in
the dark - Scientific American; in a rare night emergency the passengers' eyes already have a head start; exit signs and
floor lights are made to glow and show best in a dim cabin - AFAR, pilot Patrick Smith; the lights go low only for take-off
and landing, when a fast exit could be needed).  v2 look, look-3 finish.  A side-view cabin cut-away, cartoon passengers,
no airline, no real people, nothing about an accident.

Sets: cabin (hook: the crew dims it; break1: why dim it; break2: you are just sitting; fix2: a rare night exit, the eyes
already have a head start; break3: hard to see in; fix3: exit signs and floor lights glow; cta; closer: the dimmed cabin for
the cover; tag in a close camera: the neighbor's bright phone), eyes (fix1: a big eye steps from bright light into the dark
and sees nothing at first; reveal: two runners, the dim cabin's eye starts ahead; stat: a 20-30 minute timer), flight (break4:
why not dim all flight; fix4: a plane on its arc, dim only at take-off and landing).
"""
from v2_base import *  # noqa: F401,F403

SEATS = (-500, -200, 100, 400, 700)                         # x of each seat back (the world is the screen at zoom 1)
FLOOR = 1135
DOOR_X, DOOR_W = 905, 150
SHIRTS3 = ("#FB7185", "#34D399", "#FBBF24")
AMBER = "#FFB86B"
BASE_DIM = 0.66


# ---------------------------------------------------------------------------------------------- the cabin
def cabin_wall(c):
    """Everything in the cabin that gets dimmed: ceiling, overhead bins, wall, window frames, floor, door."""
    vrect(c, -900, -700, 3000, 1080, ["#8E9AB5", "#A5B0C8"])
    box(c, -900, 372, 3000, 168, "#B9C3D8", r=0)                               # one long row of overhead bins
    for bx in range(-860, 1800, 330):
        c.drawRect(R(bx, 380, 3, 150), P("#6B7690", 0.55))
        c.drawRRect(rr(bx + 140, 505, 60, 10, 5), P("#7C879F", 0.8))
    c.drawRect(R(-900, 530, 3000, 12), P("#000000", 0.18))
    vrect(c, -900, 540, 3000, FLOOR - 540, ["#C3CDE0", "#A3AFC8"])
    for sx in SEATS:
        c.drawRRect(rr(sx - 56, 606, 150, 196, 66), P("#8793AE"))
    vrect(c, -900, FLOOR, 3000, 900, ["#59606F", "#262B37"])
    c.drawRect(R(-900, FLOOR, 3000, 6), P("#FFFFFF", 0.22))
    box(c, DOOR_X, 600, DOOR_W, FLOOR - 600, "#CDD4E2", r=26)                  # the exit door
    c.drawRRect(rr(DOOR_X + 38, 650, 74, 110, 34), P("#1E2748"))
    c.drawRRect(rr(DOOR_X + 122, 860, 12, 90, 6), P("#DC2626"))


def seat(c, sx):
    box(c, sx - 100, 830, 150, FLOOR - 830, "#3B5BA9", r=52)
    box(c, sx - 80, 790, 110, 100, "#5575C4", r=40)
    box(c, sx - 60, 1040, 270, 70, "#2F4A8F", r=26)


def cabin_glow(c, t, dim, glow, door=0.0):
    """Light sources, drawn after the dimming: windows, ceiling strip, floor lights, exit sign, the open door."""
    lv = 1 - dim / BASE_DIM                                                    # 1 = full light, 0 = dimmed
    for sx in SEATS:                                                           # the night outside the little windows
        x, y, w, h = sx - 40, 618, 130, 170
        c.save()
        c.clipRRect(rr(x, y, w, h, 60), skia.ClipOp.kIntersect, True)
        vrect(c, x, y, w, h, ["#0B1030", "#262063", "#5A3A78"])
        c.drawRect(R(x, y + h - 26, w, 26), P("#C2761F", 0.22))
        for k in range(9):                                                     # far-off airport lights sliding past
            lx = x + w - ((t * 70 + k * 17 + sx * 0.3) % (w + 20))
            c.drawCircle(lx, y + h - 13 - (k % 3) * 4, 2.6, P("#FFE2A8", 0.9))
        c.restore()
    c.drawRect(R(-900, 342, 3000, 12), P(mix(AMBER, "#FFFFFF", lv), 0.35 + 0.55 * lv))
    for gx in range(-800, 1800, 300):
        add_glow(c, gx, 350, 140 + 90 * lv, mix(AMBER, "#FFFFFF", lv), 0.1 + 0.12 * lv)
    if door > 0:                                                               # the door open: bright hall light
        vrect(c, DOOR_X, 600, DOOR_W * door, FLOOR - 600, ["#FFF6D6", "#FFD98A"])
        add_glow(c, DOOR_X + DOOR_W / 2, 880, 330, "#FFE9B8", 0.6 * door)
    sg = 0.25 + 0.75 * glow                                                    # the exit sign and the floor lights
    ex, ey = DOOR_X + DOOR_W / 2, 560
    add_glow(c, ex, ey, 140 + 150 * glow, "#34D399", 0.55 * sg * (0.4 + 0.6 * dim / BASE_DIM))
    c.drawRRect(rr(ex - 62, ey - 28, 124, 56, 10), P("#0B3D2A"))
    c.drawRRect(rr(ex - 62, ey - 28, 124, 56, 10), P("#34D399", sg, stroke=4))
    text(c, "EXIT", ex, ey + 13, 38, "#D1FAE5", "Poppins-Black", a=sg)
    for fx in range(-850, 1700, 90):
        c.drawRRect(rr(fx, FLOOR + 14, 44, 9, 4), P("#FFE9A8", (0.12 + 0.88 * glow) * (0.35 + 0.65 * dim / BASE_DIM)))
        if glow > 0.5:
            add_glow(c, fx + 22, FLOOR + 18, 26, "#FFE9A8", 0.35 * (glow - 0.5) * 2)


# ---------------------------------------------------------------------------------------------- the eye and the plane
def big_eye(c, x, y, s, pupil, a=1.0):
    """A big eye; pupil 0..1 opens the pupil (dark makes it wide)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-170, 0)
    p.quadTo(0, -150, 170, 0)
    p.quadTo(0, 150, -170, 0)
    p.close()
    c.drawPath(p, P("#F8FAFC", a))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawCircle(0, 0, 80, rad_paint(0, 0, 80, ["#7DD3FC", "#2563EB", "#1E3A8A"], [0.0, 0.7, 1.0], a=a))
    c.drawCircle(0, 0, 16 + 44 * pupil, P("#050816", a))
    c.drawCircle(-24, -28, 12, P("#FFFFFF", 0.9 * a))
    c.restore()
    c.drawPath(p, P("#94A3B8", a, stroke=7))
    c.restore()


def plane_side(c, x, y, ang, s, lights, a=1.0):
    """A jet from the side, nose to the right; lights 0 = dim amber windows, 1 = bright cabin."""
    if a <= 0:
        return
    c.save()
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    tail = skia.Path()
    tail.moveTo(-110, -10)
    tail.lineTo(-150, -86)
    tail.lineTo(-96, -86)
    tail.lineTo(-52, -14)
    tail.close()
    c.drawPath(tail, P("#CBD5E1"))
    wing = skia.Path()
    wing.moveTo(-30, 8)
    wing.lineTo(-90, 74)
    wing.lineTo(-52, 74)
    wing.lineTo(40, 8)
    wing.close()
    c.drawPath(wing, P("#94A3B8"))
    c.drawRRect(rr(-140, -30, 290, 60, 30), lin_paint(0, -30, 0, 30, ["#FFFFFF", "#E2E8F0", "#CBD5E1"]))
    c.drawRRect(rr(108, -22, 34, 16, 8), P("#0B1220"))
    for k in range(9):
        wx = -104 + k * 20
        col = mix("#C2761F", "#FFF3C4", lights)
        c.drawCircle(wx, -6, 5.5, P(col))
        if lights > 0.1:
            add_glow(c, wx, -6, 16, "#FFF3C4", 0.5 * lights)
    if a < 1:
        c.restore()
    c.restore()


def arc_point(u):
    """The flight path from take-off (left) over the cruise to landing (right): (x, y, angle) at fraction u."""
    def cub(p0, p1, p2, p3, v):
        w = 1 - v
        x = w ** 3 * p0[0] + 3 * w * w * v * p1[0] + 3 * w * v * v * p2[0] + v ** 3 * p3[0]
        y = w ** 3 * p0[1] + 3 * w * w * v * p1[1] + 3 * w * v * v * p2[1] + v ** 3 * p3[1]
        dx = 3 * w * w * (p1[0] - p0[0]) + 6 * w * v * (p2[0] - p1[0]) + 3 * v * v * (p3[0] - p2[0])
        dy = 3 * w * w * (p1[1] - p0[1]) + 6 * w * v * (p2[1] - p1[1]) + 3 * v * v * (p3[1] - p2[1])
        return x, y, math.degrees(math.atan2(dy, dx))
    if u < 0.5:
        return cub((90, 1060), (310, 1060), (330, 660), (540, 660), clamp(u * 2))
    return cub((540, 660), (750, 660), (770, 1060), (990, 1060), clamp(u * 2 - 1))


class CabinLights(EpisodeV2):
    BUILD_NO = 140
    LOOK = 3
    FIRST_SET = "cabin"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "DIMMED CABIN", "ar_sa": "كابينة خافتة"}
    EMPH = {"en": ["NIGHT", "DARKER", "BRIGHT", "DIM", "EYES", "SLOW", "NOTHING", "SITTING", "RARELY", "HEAD", "EXIT",
                   "GLOW", "BEST", "FLIGHT", "LEAVE", "LOW", "FOLLOW", "WHITE", "TWENTY", "THIRTY", "EARLY", "CONGRATS",
                   "YOURSELF", "PHONE"],
            "ar_sa": ["الليل", "يخفتون", "القوي", "يخفتونه", "عيونك", "تتأخر", "جالس", "نادرة", "بداية", "المخرج", "تنور",
                      "أوضح", "الرحلة", "الجو", "تخفت", "تابعنا", "البيضاء", "عشرين", "ثلاثين", "بدري", "مبروك", "بنفسك",
                      "جوال"]}
    KEYS = {"ar_sa": {
        ("hook", "NIGHT"): "الليل", ("hook", "DARKER"): "يخفتون", ("hook", "PURPOSE"): "قصد",
        ("break1", "BRIGHT"): "القوي", ("break1", "DIM"): "يخفتونه", ("break1", "MOVES"): "الإقلاع",
        ("fix1", "EYES"): "عيونك", ("fix1", "SLOW"): "تتأخر", ("fix1", "STEP"): "طلعت", ("fix1", "DARK"): "لظلام",
        ("fix1", "NOTHING"): "تشوف",
        ("break2", "SITTING"): "جالس", ("break2", "NEED"): "تحتاج",
        ("fix2", "RARELY"): "نادرة", ("fix2", "EMPTIED"): "يطلعون", ("fix2", "LIGHTS"): "الخافتة", ("fix2", "HEAD"): "بداية",
        ("break3", "HARD"): "أصعب", ("break3", "FIND"): "تلقى", ("break3", "EXIT"): "المخرج",
        ("fix3", "SIGNS"): "علامات", ("fix3", "GLOW"): "تنور", ("fix3", "BEST"): "أوضح", ("fix3", "DIM"): "الخافت",
        ("break4", "WHY"): "ليش", ("break4", "DIM"): "خافتة", ("break4", "FLIGHT"): "الرحلة",
        ("fix4", "LEAVE"): "يطلع", ("fix4", "AIR"): "الجو", ("fix4", "LOW"): "تخفت", ("fix4", "TAKE"): "الإقلاع",
        ("fix4", "LANDING"): "الهبوط",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "WHITE"): "البيضاء",
        ("reveal", "DIM"): "الخافتة", ("reveal", "EYES"): "عيونك", ("reveal", "HEAD"): "بداية",
        ("stat", "TWENTY"): "عشرين", ("stat", "THIRTY"): "ثلاثين", ("stat", "EARLY"): "بدري",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BRIGHT"): "المضيئة", ("tag", "NEIGHBOR"): "جارك", ("tag", "PHONE"): "جوال"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: white lines in the sky"),
                   "stat": [("20", "MINUTES"), ("30", "MINUTES"), ("0:00", "THE CLOCK STARTS EARLY")],
                   "L": {"dark": "DARKER, ON PURPOSE", "why": "WHY DIM IT?", "slow": "EYES ARE SLOW TO ADJUST",
                         "nothing": "YOU SEE NOTHING AT FIRST", "sitting": "YOU ARE JUST SITTING",
                         "need": "WHY WOULD EYES NEED IT?", "rare": "RARELY: EMPTY IT FAST", "head": "A HEAD START",
                         "hard": "HARD TO SEE IN", "exit": "HOW DO YOU FIND THE EXIT?", "signs": "SIGNS AND FLOOR LIGHTS GLOW",
                         "best": "THEY SHOW BEST WHEN DIM", "allflight": "DIM ALL FLIGHT?", "noleave": "NO ONE LEAVES IN THE AIR",
                         "lowonly": "DIM: TAKE-OFF AND LANDING", "takeoff": "TAKE-OFF", "cruise": "CRUISE",
                         "landing": "LANDING", "bright": "BRIGHT CABIN", "dimc": "DIM CABIN", "headstart": "HEAD START",
                         "name": "DIMMED CABIN", "phone": "THE ONLY BRIGHT SCREEN", "neighbor": "YOUR NEIGHBOR'S PHONE",
                         "d20": "20", "d30": "30"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: خطوط الطيارة البيضاء"),
                      "stat": [("20", "دقيقة"), ("30", "دقيقة"), ("0:00", "الساعة تبدأ بدري")],
                      "L": {"dark": "تخفت عن قصد", "why": "ليش يخفتونها؟", "slow": "عيونك بطيئة التعود",
                            "nothing": "ما تشوف شي في البداية", "sitting": "انت جالس بس", "need": "ليش تحتاج عيونك؟",
                            "rare": "في حالة نادرة: إخلاء سريع", "head": "بداية مبكرة", "hard": "صعب تشوف",
                            "exit": "كيف تلقى المخرج؟", "signs": "العلامات والأضواء تنور", "best": "تبان أوضح في الخافت",
                            "allflight": "خافتة طول الرحلة؟", "noleave": "ما أحد يطلع في الجو",
                            "lowonly": "خافتة: إقلاع وهبوط", "takeoff": "الإقلاع", "cruise": "التحليق", "landing": "الهبوط",
                            "bright": "كابينة مضيئة", "dimc": "كابينة خافتة", "headstart": "بداية مبكرة",
                            "name": "كابينة خافتة", "phone": "الشاشة المضيئة الوحيدة", "neighbor": "جوال جارك",
                            "d20": "20", "d30": "30"}}}
    # camera = (x, y, zoom); the picture is centred at screen y 750 (HUD above, captions below), so y = focus + 210 / zoom
    CAMS = {"hook": ((540, 1010, 1.0), (540, 996, 1.07)), "break1": ((560, 887, 1.12), (540, 859, 1.24)),
            "break2": ((400, 940, 1.5), (420, 935, 1.56)), "fix2": ((540, 1030, 1.0), (640, 1007, 1.12)),
            "break3": ((480, 1025, 1.2), (500, 1017, 1.26)), "fix3": ((820, 1012, 1.3), (840, 1002, 1.38)),
            "cta": ((540, 1010, 1.0), (540, 1002, 1.04)), "closer": ((540, 1030, 1.0), (560, 1018, 1.06)),
            "tag": ((440, 1047, 1.8), (450, 1043, 1.86))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "night": ("hook", "NIGHT", 0.2), "darker": ("hook", "DARKER", 0.7), "purpose": ("hook", "PURPOSE", 0.95),
            "bright": ("break1", "BRIGHT", 0.05), "dim": ("break1", "DIM", 0.6), "moves": ("break1", "MOVES", 0.95),
            "eyes1": ("fix1", "EYES", 0.1), "slow": ("fix1", "SLOW", 0.3), "step": ("fix1", "STEP", 0.45),
            "dark": ("fix1", "DARK", 0.7), "nothing": ("fix1", "NOTHING", 0.85),
            "sitting": ("break2", "SITTING", 0.35), "need": ("break2", "NEED", 0.85),
            "rarely": ("fix2", "RARELY", 0.05), "emptied": ("fix2", "EMPTIED", 0.3), "lights": ("fix2", "LIGHTS", 0.55),
            "head": ("fix2", "HEAD", 0.85),
            "hard": ("break3", "HARD", 0.35), "find": ("break3", "FIND", 0.7), "exit": ("break3", "EXIT", 0.9),
            "signs": ("fix3", "SIGNS", 0.1), "glow": ("fix3", "GLOW", 0.45), "best": ("fix3", "BEST", 0.7),
            "dim3": ("fix3", "DIM", 0.9),
            "why4": ("break4", "WHY", 0.1), "dim4": ("break4", "DIM", 0.5), "flight": ("break4", "FLIGHT", 0.9),
            "leave": ("fix4", "LEAVE", 0.2), "air": ("fix4", "AIR", 0.4), "low": ("fix4", "LOW", 0.55),
            "takeoff": ("fix4", "TAKE", 0.75), "landing": ("fix4", "LANDING", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "white": ("cta", "WHITE", 0.75),
            "dim5": ("reveal", "DIM", 0.25), "eyes5": ("reveal", "EYES", 0.55), "head5": ("reveal", "HEAD", 0.85),
            "s1": ("stat", "TWENTY", 0.15), "s2": ("stat", "THIRTY", 0.35), "s3": ("stat", "EARLY", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_bright": ("tag", "BRIGHT", 0.3), "t_neighbor": ("tag", "NEIGHBOR", 0.65), "t_phone": ("tag", "PHONE", 0.92)})
        T["why1"] = max(T["dim"], s("break1") + 0.5)
        T["nothing1"] = max(T["nothing"], T["step"] + 0.8)
        T["need1"] = max(T["need"], s("break2") + 0.9)
        T["head1"] = max(T["head"], T["emptied"] + 1.2)
        T["exit1"] = max(T["exit"], s("break3") + 0.9)
        T["best1"] = max(T["best"], T["glow"] + 0.6)
        T["flight1"] = max(T["flight"], s("break4") + 0.8)
        T["landing1"] = max(T["landing"], T["takeoff"] + 0.5)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        self.cut(s("fix1") - 0.12, "eyes", 1)
        self.cut(s("break2") - 0.12, "cabin", -1)
        self.cut(s("break3") - 0.12, "cabin", 1)
        self.cut(s("break4") - 0.12, "flight", -1)
        self.cut(s("cta") - 0.12, "cabin", 1)
        self.cut(s("reveal") - 0.12, "eyes", -1)
        self.cut(s("closer") - 0.12, "cabin", 1)
        self.cut(s("tag") - 0.2, "cabin", -1)
        self.spans = [(T["why1"], T["nothing1"]), (T["need1"], T["head1"]), (T["exit1"], T["best1"]),
                      (T["flight1"], T["landing1"])]
        self.shakes = [(T["darker"] - 0.1, 0.3, 5), (T["nothing1"], 0.3, 5), (T["head1"], 0.3, 5), (T["best1"], 0.3, 5),
                       (T["landing1"], 0.3, 6), (T["head5"], 0.3, 5), (s("closer") + 0.2, 0.35, 6), (T["t_phone"], 0.3, 5)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1B2036", "#070B1F"])

    def cam_for(self, ph, t):
        c0, c1 = self.CAMS[ph]
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    # ------------------------------------------------------------------ set: cabin
    def draw_cabin(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.25, 0.3
        if ph not in self.CAMS:                                   # a beat of another set: show the wide cabin
            ph = "hook"
        dim = BASE_DIM * e_io(prog(t, T["darker"] - 0.1, T["darker"] + 1.1))
        glow = prog(t, T["signs"] - 0.1, T["signs"] + 0.5)
        door = e_io(prog(t, T["emptied"] - 0.2, T["emptied"] + 0.5)) if ph == "fix2" else 0.0
        self.view(c, self.cam_for(ph, t))
        cabin_wall(c)
        for sx in SEATS:
            seat(c, sx)
        for i, sx in enumerate(SEATS):
            pk = 0.0
            if ph == "fix2" and sx > 0:                           # the three on the right stand up and file out, calmly
                delay = (4 - i) * 0.32
                pk = e_io(prog(t, T["emptied"] + 0.1 + delay, T["emptied"] + 1.9 + delay))
            fade = 1 - prog(pk, 0.9, 1.0)
            if pk <= 0.0:
                person(c, sx + 8, 1126, 300, SHIRTS3[i % 3], t, pose="sit", face=1, hair="#1F1A17")
            elif fade > 0:
                person(c, lerp(sx + 8, DOOR_X + 75, pk), FLOOR + 12, 300, SHIRTS3[i % 3], t, pose="walk" if pk < 0.98 else "stand",
                       face=1, hair="#1F1A17", a=fade)
        c.drawRect(R(-900, -700, 3000, 2800), P("#060A22", dim))
        cabin_glow(c, t, dim, glow, door)
        if ph in ("break2", "break3"):                            # a question over the middle passenger
            q = prog(t, s(ph) + 0.3, s(ph) + 0.7)
            text(c, "?", 410, 690 - 14 * math.sin(t * 4), 170, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=12)
        if ph == "tag":                                           # the neighbor's phone: the only bright thing
            k = prog(t, T["t_bright"] - 0.4, T["t_bright"])
            c.drawRRect(rr(452, 950, 70, 118, 12), P("#E8F4FF", k))
            c.drawRRect(rr(459, 958, 56, 98, 8), P("#8CC8FF", k))
            add_glow(c, 480, 960, 420, "#BFE3FF", 0.85 * k)
        c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#1B2036", "#05070F"]))

    def ui_cabin(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "dark", T["darker"] - 0.2, s("break1") + 0.1, accent=HILITE, size=54)
        elif ph == "break1":
            self.chip(540, 330, "why", T["dim"] - 0.4, s("fix1") - 0.1, accent=HILITE, size=58)
            self.badge("alert", T["why1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["why1"], 1.0)
        elif ph == "break2":
            self.chip(540, 330, "sitting", T["sitting"] - 0.4, T["need"] - 0.3, accent="#94A3B8", size=52)
            self.chip(540, 330, "need", T["need"] - 0.3, s("fix2") - 0.1, accent=WARN, size=50)
            self.badge("alert", T["need1"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["need1"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "rare", T["rarely"] - 0.1, T["head"] - 0.3, accent=AMBER, size=48)
            self.chip(540, 330, "head", T["head"] - 0.3, s("break3") - 0.12, accent=GOOD, size=56)
            self.badge("check", T["head1"], s("break3") - 0.15, x=950, y=520)
        elif ph == "break3":
            self.chip(540, 330, "hard", T["hard"] - 0.4, T["find"] - 0.3, accent="#94A3B8", size=54)
            self.chip(540, 330, "exit", T["find"] - 0.3, s("fix3") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["exit1"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["exit1"], 1.0)
        elif ph == "fix3":
            self.chip(540, 330, "signs", T["signs"] - 0.1, T["best"] - 0.3, accent="#34D399", size=44)
            self.chip(540, 330, "best", T["best"] - 0.3, s("break4") - 0.12, accent=GOOD, size=50)
            self.badge("check", T["best1"], s("break4") - 0.15, x=950, y=520)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)
        elif ph == "tag":
            self.chip(540, 330, "phone", T["t_bright"] - 0.3, T["t_neighbor"] - 0.3, accent="#8CC8FF", size=50)
            self.chip(540, 330, "neighbor", T["t_neighbor"] - 0.3, self.duration + 1, accent=HILITE, size=50)

    # ------------------------------------------------------------------ set: eyes (fix1, reveal, stat)
    def draw_eyes(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 400), 0.25, 0.3
        if ph == "fix1":
            night = e_io(prog(t, T["step"] - 0.1, T["step"] + 0.3))
            vrect(c, 0, 0, W, 1260, [mix("#E6F2FF", "#04060F", night), mix("#BBD7F5", "#0A1030", night)])
            if night < 1:
                add_glow(c, 880, 330, 400, "#FFF3C4", 0.85 * (1 - night))
            adapt = e_out(prog(t, T["dark"] + 0.2, e("fix1") + 1.0)) * night
            big_eye(c, 540, 600, 1.55, lerp(0.06, 1.0, adapt))
            sa = clamp(adapt) ** 1.2
            col = "#8FA8E8"
            c.drawRRect(rr(110, 890, 190, 250, 18), P(col, 0.9 * sa, stroke=8))                 # a window
            c.drawLine(205, 890, 205, 1140, P(col, 0.7 * sa, stroke=6))
            c.drawLine(110, 1015, 300, 1015, P(col, 0.7 * sa, stroke=6))
            c.drawRRect(rr(470, 1020, 150, 26, 10), P(col, 0.9 * sa))                           # a chair
            c.drawRRect(rr(470, 890, 26, 150, 10), P(col, 0.9 * sa))
            c.drawRect(R(486, 1046, 14, 94), P(col, 0.9 * sa))
            c.drawRect(R(596, 1046, 14, 94), P(col, 0.9 * sa))
            c.drawLine(880, 1140, 880, 960, P(col, 0.9 * sa, stroke=10))                        # a lamp
            lamp = skia.Path()
            lamp.moveTo(820, 960)
            lamp.lineTo(940, 960)
            lamp.lineTo(912, 900)
            lamp.lineTo(848, 900)
            lamp.close()
            c.drawPath(lamp, P(col, 0.9 * sa))
        elif ph == "reveal":
            vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
            run = e_io(prog(t, s("reveal") + 0.2, e("reveal") + 1.4))
            pk = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.4))
            for y_, x0_, col in ((800, 150, "#FFD43B"), (1010, 430, "#7DD3FC")):
                c.save()
                c.translate(0, 60 * (1 - pk))
                c.drawRRect(rr(60, y_ - 62, 960, 124, 62), P("#0B1220", 0.88))
                c.drawRRect(rr(60, y_ - 62, 960, 124, 62), P(col, 0.6, stroke=4))
                c.drawLine(960, y_ - 40, 960, y_ + 40, P("#FFFFFF", 0.8, stroke=5))              # the finish
                flag = skia.Path()
                flag.moveTo(960, y_ - 40)
                flag.lineTo(1000, y_ - 26)
                flag.lineTo(960, y_ - 12)
                flag.close()
                c.drawPath(flag, P("#34D399", 0.9))
                big_eye(c, x0_ + run * 330, y_, 0.28, 0.2 + 0.8 * clamp((x0_ + run * 330 - 150) / 800))
                c.restore()
            hs = prog(t, T["head5"] - 0.3, T["head5"] + 0.2)
            if hs > 0:                                                                          # the head start
                c.drawLine(150, 905, 430, 905, P(HILITE, 0.9 * hs, stroke=6))
                c.drawLine(430, 905, 405, 888, P(HILITE, 0.9 * hs, stroke=6))
                c.drawLine(430, 905, 405, 922, P(HILITE, 0.9 * hs, stroke=6))
        else:                                                                                   # stat: the timer
            vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
            cx_, cy_, r_ = 540, 930, 230
            k = (2 / 3) * e_io(prog(t, T["s1"] - 0.2, T["s1"] + 0.8)) + (1 / 3) * e_io(prog(t, T["s2"] - 0.2, T["s2"] + 0.8))
            c.drawCircle(cx_, cy_, r_, P("#0B1220", 0.7))
            oval = R(cx_ - r_, cy_ - r_, 2 * r_, 2 * r_)
            c.drawArc(oval, -90, 360, False, P("#243056", 1, stroke=36))
            if k > 0.002:
                c.drawArc(oval, -90, 360 * k, False, P(ACCENT, 1, stroke=36))
                an = math.radians(-90 + 360 * k)
                add_glow(c, cx_ + math.cos(an) * r_, cy_ + math.sin(an) * r_, 70, ACCENT, 0.7)
            for frac, key in ((2 / 3, "d20"), (1.0, "d30")):
                an = math.radians(-90 + 360 * frac)
                text(c, self.L[key], cx_ + math.cos(an) * (r_ + 66), cy_ + math.sin(an) * (r_ + 66) + 15, 44, "#CBD5E1", "Poppins-Black")
            big_eye(c, cx_, cy_, 0.62, k)
            st = prog(t, T["s3"] - 0.1, T["s3"] + 0.3)
            add_glow(c, cx_, cy_ - r_, 100, HILITE, 0.7 * st * (0.6 + 0.4 * math.sin(t * 8)))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", "#05070F"]))

    def ui_eyes(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 330, "slow", T["eyes1"] - 0.1, T["dark"] - 0.4, accent="#7DD3FC", size=46)
            self.chip(540, 330, "nothing", T["dark"] - 0.4, s("break2") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["nothing1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(280, 700, "bright", s("reveal") + 0.3, s("stat") - 0.1, accent="#FFD43B", size=32)
            self.chip(280, 910, "dimc", s("reveal") + 0.4, s("stat") - 0.1, accent="#7DD3FC", size=32)
            self.chip(540, 330, "headstart", T["head5"] - 0.3, s("stat") - 0.1, accent=GOOD, size=58)

    # ------------------------------------------------------------------ set: flight (break4, fix4)
    def draw_flight(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#050918", "#141C52", "#3B2F78"], [0.0, 0.6, 1.0])
        v2.stars(c, W, H, t, 0.9, dx=-t * 20)
        v2.moon(c, 880, 470, 52)
        vrect(c, 0, 1090, W, 170, ["#0E1226", "#05070F"])
        for k in range(14):
            add_glow(c, 40 + k * 76, 1112, 14, "#FFD98A", 0.7)
        pts = [arc_point(i / 60) for i in range(61)]
        for i in range(60):                                                # the flight path, dashed
            if i % 2 == 0:
                c.drawLine(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], P("#FFFFFF", 0.3, stroke=5))
        fx = ph == "fix4"
        tk = prog(t, T["takeoff"] - 0.3, T["takeoff"] + 0.2) if fx else 0.0
        ld = prog(t, T["landing"] - 0.3, T["landing"] + 0.2) if fx else 0.0
        for i in range(0, 12):                                             # the two dim ends of the path glow amber
            if tk > 0:
                c.drawLine(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], P(AMBER, 0.95 * tk, stroke=9))
            if ld > 0:
                c.drawLine(pts[48 + i][0], pts[48 + i][1], pts[49 + i][0], pts[49 + i][1], P(AMBER, 0.95 * ld, stroke=9))
        u = 0.4 + 0.2 * e_io(prog(t, s(ph), e(ph)))
        x, y, ang = arc_point(u)
        lights = e_io(prog(t, T["air"] - 0.3, T["air"] + 0.4)) if fx else 0.0
        plane_side(c, x, y - 6 * math.sin(t * 2.2), ang * 0.6, 1.05, lights)
        if tk > 0:
            gx, gy, ga = arc_point(0.07)
            plane_side(c, gx, gy - 24, ga, 0.62, 0.0, a=tk)
        if ld > 0:
            gx, gy, ga = arc_point(0.93)
            plane_side(c, gx, gy - 24, ga, 0.62, 0.0, a=ld)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0E1226", "#05070F"]))

    def ui_flight(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "allflight", T["why4"] - 0.2, s("fix4") - 0.1, accent=WARN, size=56)
            self.badge("alert", T["flight1"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["flight1"], 1.0)
        else:
            self.chip(540, 330, "noleave", T["leave"] - 0.2, T["low"] - 0.2, accent="#94A3B8", size=48)
            self.chip(540, 330, "lowonly", T["low"] - 0.2, s("cta") - 0.12, accent=GOOD, size=48)
            self.chip(200, 940, "takeoff", T["takeoff"] - 0.2, s("cta") - 0.12, accent=AMBER, size=34)
            self.chip(880, 940, "landing", T["landing"] - 0.2, s("cta") - 0.12, accent=AMBER, size=34)
            self.chip(540, 560, "cruise", T["air"] - 0.2, s("cta") - 0.12, accent="#FFF3C4", size=34)
            self.badge("check", T["landing1"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 80.0), -20), (T["night"], sfx.tick(), -8), (T["darker"], sfx.click(61), -4),
              (T["darker"] + 0.05, sfx.power_down(1.3, 62), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["why1"], sfx.womp(), -10),
               (T["why1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["step"], sfx.click(65), -4),
               (T["step"] + 0.1, sfx.power_down(1.0, 66), -10), (T["nothing1"], sfx.ding(), -8),
               (T["nothing1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 67), -6), (T["need1"], sfx.womp(), -10),
               (T["need1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["emptied"], sfx.click(68), -6), (T["emptied"] + 0.1, sfx.whoosh(0.7, True, 69), -10),
               (T["head1"], sfx.ding(), -8), (T["head1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 70), -6), (T["exit1"], sfx.womp(), -10),
               (T["exit1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["signs"], sfx.beep(1500.0, 0.08), -10), (T["glow"], sfx.sparkle(0.8, 9, 71), -10),
               (T["best1"], sfx.ding(), -8), (T["best1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 72), -6), (T["flight1"], sfx.womp(), -10),
               (T["flight1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["air"], sfx.whoosh(0.8, True, 73), -10), (T["takeoff"], sfx.pop(74), -6), (T["landing"], sfx.pop(75), -6),
               (T["landing1"], sfx.ding(), -8), (T["landing1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["head5"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4),
               (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_bright"], sfx.beep(1700.0, 0.09), -8),
               (T["t_phone"], sfx.womp(), -8)]
        return ev


NAME = "cabinlights"
EPISODE = CabinLights
