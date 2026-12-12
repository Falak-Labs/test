"""Episode 195 - the hot-road mirage (STYLE v4, look 3).  A shiny puddle waits on the hot road ahead and slides away as you drive
closer: the sun heats the road and the road heats a thin layer of air; light bends between cool and hot air, so a ray aimed at the
road curves back up into your eye; it started in the sky, so the blue patch is a bent picture of the sky; the hot air rises and
mixes, so the picture ripples like water.  It is real light (a camera films it), often upside down, and moves away like a rainbow.
A made-up road and car, no faces, no temperatures.

Sources (checked Dec 12 2026): Wikipedia "Mirage" ("the variation between the hot air at the surface of the road and the denser
cool air above it" causes "a gradient in the refractive index of the air"; "Light from the sky at a shallow angle to the road is
refracted by the index gradient"; "The image is usually upside-down."; "The illusion moves into the distance as the observer
approaches the miraged object"; a real optical phenomenon that can be captured on camera); Harvard Science Demonstrations "Hot Road
Mirage"; HyperPhysics "Atmospheric Refraction".
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG, SAND
from carbattery import car_side
from doorcloser import walker
from shampoo import star4

HZ = 800.0     # horizon in the road views


def sky_ground(c, a, hz=HZ, heat=1.0):
    c.drawRect(R(50, 560, 980, hz - 560), lin_paint(0, 560, 0, hz, ["#38BDF8", "#BAE6FD"], None, a))
    c.drawRect(R(50, hz, 980, 1200 - hz), lin_paint(0, hz, 0, 1200, list(SAND), None, a))


def sun(c, x, y, r, a, t=0.0):
    add_glow(c, x, y, r * 2.4, "#FDE68A", 0.7 * a)
    c.drawCircle(x, y, r, P("#FDE047", a))
    for i in range(10):
        an = i * math.pi / 5 + t * 0.4
        c.drawLine(x + 1.25 * r * math.cos(an), y + 1.25 * r * math.sin(an), x + 1.6 * r * math.cos(an), y + 1.6 * r * math.sin(an),
                   P("#FDE047", a, stroke=8))


def road(c, a, hz=HZ):
    pth = skia.Path()
    pth.moveTo(520, hz)
    pth.lineTo(560, hz)
    pth.lineTo(1000, 1200)
    pth.lineTo(80, 1200)
    pth.close()
    c.drawPath(pth, P("#3F3F46", a))
    for i in range(6):
        u0, u1 = (i / 6.0) ** 1.6, ((i + 0.5) / 6.0) ** 1.6
        y0, y1 = hz + (1200 - hz) * u0, hz + (1200 - hz) * u1
        w0, w1 = 4 + 14 * u0, 4 + 14 * u1
        pth = skia.Path()
        pth.moveTo(540 - w0 / 2, y0)
        pth.lineTo(540 + w0 / 2, y0)
        pth.lineTo(540 + w1 / 2, y1)
        pth.lineTo(540 - w1 / 2, y1)
        pth.close()
        c.drawPath(pth, P("#FDE68A", a))


def puddle(c, x, y, w, h, a, t, flip_sky=1.0):
    """The shining 'water': a patch of sky color that ripples."""
    if a <= 0.01:
        return
    c.save()
    c.clipRRect(rr(x - w / 2, y - h / 2, w, h, h / 2), doAntiAlias=True)
    c.drawRect(R(x - w / 2, y - h / 2, w, h), lin_paint(0, y - h / 2, 0, y + h / 2, ["#BAE6FD", "#38BDF8"], None, a))
    for i in range(4):
        yy = y - h / 2 + h * (i + 0.5) / 4 + 3 * math.sin(t * 7 + i)
        c.drawLine(x - w / 2, yy, x + w / 2, yy, P("#F0F9FF", 0.6 * a, stroke=3))
    c.restore()


def side_view(c, a, ground=1080.0, hot=0.0, t=0.0):
    """Side cut: sky above, the road as a dark strip, the hot layer glowing above it."""
    c.drawRect(R(50, 560, 980, ground - 560), lin_paint(0, 560, 0, ground, ["#38BDF8", "#E0F2FE"], None, a))
    c.drawRect(R(50, ground, 980, 1200 - ground), P("#3F3F46", a))
    if hot > 0.02:
        for i in range(5):
            c.drawRect(R(50, ground - 18 * (i + 1), 980, 18), P(ORG, a * hot * 0.12 * (5 - i)))
        for j in range(8):
            ph = (t * 0.8 + j / 8.0) % 1.0
            x = 100 + 120 * j
            c.drawLine(x, ground - 10 - 70 * ph, x + 10 * math.sin(t * 5 + j), ground - 40 - 70 * ph, P("#FFFFFF", a * hot * (1 - ph), stroke=4))


def eye(c, x, y, s, a):
    c.drawOval(R(x - 60 * s, y - 34 * s, 120 * s, 68 * s), P("#F8FAFC", a))
    c.drawOval(R(x - 60 * s, y - 34 * s, 120 * s, 68 * s), P("#0B1220", a, stroke=5))
    c.drawCircle(x - 18 * s, y, 22 * s, P("#1E3A8A", a))
    c.drawCircle(x - 18 * s, y, 10 * s, P("#0B1220", a))


def ray_path(x0, y0, x1, y1, ground, depth=60.0):
    """A bent ray from the sky at (x0, y0) down toward the road, bottoming out just above the ground, then up to the eye at (x1, y1)."""
    pth = skia.Path()
    pth.moveTo(x0, y0)
    bx = lerp(x0, x1, 0.62)
    by = ground - depth
    pth.cubicTo(lerp(x0, bx, 0.6), lerp(y0, by, 0.9), bx - 120, by, bx, by)
    pth.cubicTo(bx + 120, by, lerp(bx, x1, 0.5), lerp(by, y1, 0.6), x1, y1)
    return pth


class Mirage(Build4):
    BUILD_NO = 195
    SEED = 1950
    TITLE = {"en": "MIRAGE", "ar_sa": "السراب"}
    ANCH = {"hook": ["PUDDLE", "ROAD", "SLIDES"], "break1": ["DRY", "WET", "HOT"], "fix1": ["SUN", "ROAD", "LAYER"],
            "break2": ["LIGHT", "STRAIGHT", "CHANGE"], "fix2": ["BENDS", "COOL", "RAY", "CURVES"],
            "break3": ["RAY", "EYE", "STARTED"], "fix3": ["SKY", "BLUE", "PICTURE"], "break4": ["SHIMMER", "WOBBLE", "WATER"],
            "fix4": ["RISING", "MIXING", "RIPPLES"], "cta": ["BARCODE", "SCANS"], "reveal": ["REAL", "SKY", "CAMERA"],
            "stat": ["UPSIDE", "AWAY", "RAINBOW"], "tag": ["PUDDLE", "DRINK", "REACH"]}
    KEYS = {"ar_sa": {
        ("hook", "PUDDLE"): "مويه", ("hook", "ROAD"): "الشارع", ("hook", "SLIDES"): "وتبعد",
        ("break1", "DRY"): "الناشف", ("break1", "WET"): "مبلول", ("break1", "HOT"): "حار",
        ("fix1", "SUN"): "فالشمس", ("fix1", "ROAD"): "الشارع", ("fix1", "LAYER"): "طبقه",
        ("break2", "LIGHT"): "الضوء", ("break2", "STRAIGHT"): "مستقيم", ("break2", "CHANGE"): "يغير",
        ("fix2", "BENDS"): "ينحني", ("fix2", "COOL"): "البارد", ("fix2", "RAY"): "والشعاع", ("fix2", "CURVES"): "يرجع",
        ("break3", "RAY"): "الشعاع", ("break3", "EYE"): "لعينك", ("break3", "STARTED"): "مكان",
        ("fix3", "SKY"): "السما", ("fix3", "BLUE"): "الزرقا", ("fix3", "PICTURE"): "صوره",
        ("break4", "SHIMMER"): "تتموج", ("break4", "WOBBLE"): "وتهتز", ("break4", "WATER"): "المويه",
        ("fix4", "RISING"): "يطلع", ("fix4", "MIXING"): "ويختلط", ("fix4", "RIPPLES"): "تتموج",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BARCODE"): "الباركود", ("cta", "SCANS"): "يقراه",
        ("reveal", "REAL"): "حقيقي", ("reveal", "SKY"): "السما", ("reveal", "CAMERA"): "والكاميرا",
        ("stat", "UPSIDE"): "مقلوب", ("stat", "AWAY"): "ويبعد", ("stat", "RAINBOW"): "قزح",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PUDDLE"): "مويه", ("tag", "DRINK"): "الشربه", ("tag", "REACH"): "توصلها"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 2)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 3)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 2)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 2)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["SHINY", "PUDDLE", "SLIDES", "DRY", "WET", "HOT", "SUN", "LAYER", "AIR", "LIGHT", "STRAIGHT", "BENDS", "COOL",
                   "RAY", "CURVES", "EYE", "SKY", "BLUE", "PICTURE", "SHIMMER", "WOBBLE", "WATER", "RISING", "RIPPLES",
                   "FOLLOW", "BARCODE", "REAL", "CAMERA", "UPSIDE", "RAINBOW", "CONGRATS", "YOURSELF", "DRINK", "NEVER"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["موية", "تلمع", "وتبعد", "الناشف", "مبلول", "فالشمس", "طبقة", "الضوء",
                                                    "مستقيم", "ينحني", "البارد", "يرجع", "لعينك", "السما", "الزرقا",
                                                    "تتموج", "ويختلط", "تابعنا", "الباركود", "حقيقي", "والكاميرا", "مقلوب",
                                                    "قزح", "ومبروك", "بنفسك", "الشربة"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the barcode the shop scans"),
                   "stat": [("UPSIDE DOWN", "THE PICTURE IS OFTEN FLIPPED"), ("LIKE A RAINBOW", "IT MOVES AWAY AS YOU COME")],
                   "L": {"name": "MIRAGE", "hookc": "WATER THAT RUNS AWAY", "c_b1": "A DRY ROAD LOOKS WET?",
                         "c_f1": "THE SUN HEATS THE ROAD", "c_f1b": "A THIN LAYER OF HOT AIR",
                         "c_b2": "LIGHT GOES STRAIGHT...", "c_f2": "LIGHT BENDS IN HOT AIR", "c_f2b": "THE RAY CURVES BACK UP",
                         "c_b3": "WHERE DID THE RAY START?", "c_f3": "IN THE SKY", "c_f3b": "A BENT PICTURE OF THE SKY",
                         "c_b4": "WHY DOES IT SHIMMER?", "c_f4": "THE HOT AIR KEEPS MIXING", "c_f4b": "THE PICTURE RIPPLES",
                         "rv1": "REAL LIGHT FROM THE SKY", "rv2": "A CAMERA CAN FILM IT", "tag1": "THE ONE DRINK",
                         "tag2": "YOU CAN NEVER REACH", "u_hot": "HOT AIR", "u_cool": "COOL AIR", "u_sky": "SKY",
                         "u_eye": "YOUR EYE", "u_road": "HOT ROAD", "u_q": "?"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الباركود اللي يقراه الكاشير"),
                      "stat": [("مقلوب", "الصورة غالبا مقلوبة"), ("زي قوس قزح", "يبعد كل ما تقرب")],
                      "L": {"name": "السراب", "hookc": "موية تهرب منك", "c_b1": "شارع ناشف يبان مبلول؟",
                            "c_f1": "الشمس تسخن الشارع", "c_f1b": "طبقة هوا حار رقيقة",
                            "c_b2": "الضوء يمشي مستقيم...", "c_f2": "الضوء ينحني في الهوا الحار", "c_f2b": "الشعاع يرجع يطلع",
                            "c_b3": "من وين جا الشعاع؟", "c_f3": "من السما", "c_f3b": "صورة للسما منحنية",
                            "c_b4": "ليش تتموج؟", "c_f4": "الهوا الحار يختلط", "c_f4b": "الصورة تتموج",
                            "rv1": "ضوء حقيقي من السما", "rv2": "الكاميرا تقدر تصوره", "tag1": "الشربة الوحيدة",
                            "tag2": "اللي عمرك ما توصلها", "u_hot": "هوا حار", "u_cool": "هوا بارد", "u_sky": "السما",
                            "u_eye": "عينك", "u_road": "شارع حار", "u_q": "؟"}}}

    def road_scene(self, c, t, a, drive=0.0, pud=1.0, car=True):
        sky_ground(c, a)
        sun(c, 880, 650, 50, a, t)
        road(c, a)
        y = 900 - 40 * drive
        puddle(c, 540, y, 260 * (1 - 0.4 * drive), 40, a * pud, t)
        if car:
            car_side(c, 540, 1150, 1.05, a, t=t)

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            k = clamp(e_back(prog(t, 0.0, 0.6)))
            self.road_scene(c, t, a * max(k, 0.3), drive=self.u(t, "hook", 1, 2, 1.0), pud=self.kk(t, "hook", 0) * 0.9 + 0.1)
        elif ph == "closer":
            self.road_scene(c, t, a, drive=0.3)
            for dx, dy, ss_, p_ in ((-380, -200, 0.9, 0.0), (300, -150, 0.7, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            self.road_scene(c, t, a, drive=0.2, car=False)
            kc = self.kk(t, "reveal", 2)
            if kc > 0.02:
                c.drawRRect(rr(300, 960, 300, 190, 24), P("#111827", a * kc))
                c.drawCircle(450, 1055, 62, P("#334155", a * kc))
                c.drawCircle(450, 1055, 40, P("#38BDF8", a * kc))
                c.drawRRect(rr(330, 935, 90, 30, 8), P("#111827", a * kc))
                c.drawCircle(560, 990, 10, P(RL, a * kc * (0.5 + 0.5 * math.sin(t * 6))))
        elif ph == "break1":
            self.road_scene(c, t, a, drive=0.0, car=False)
            for i, (x, y) in enumerate(((250, 700), (760, 980))):
                if self.kk(t, "break1", i + 1) > 0.02:
                    self.q(c, t, self.at("break1", i + 1), x, y, 110)
        elif ph == "fix1":
            side_view(c, a, hot=self.u(t, "fix1", 1, 2, 0.8), t=t)
            ks = self.kk(t, "fix1", 0)
            sun(c, 860, 680, 60 * max(ks, 0.01), a, t)
            for i in range(3):
                arrow(c, 820 - 120 * i, 740, 760 - 160 * i, 1040, GOLD, a * ks, w=6, head=18)
            self.pill(c, "u_road", 300, 1140, "#E2E8F0", self.kk(t, "fix1", 1), a, w=190)
            self.pill(c, "u_hot", 300, 980, ORG, self.kk(t, "fix1", 2), a, w=170)
        elif ph == "break2":
            side_view(c, a, hot=1.0, t=t)
            kl = self.u(t, "break2", 0, 1, 0.6)
            c.drawLine(150, 650, lerp(150, 950, kl), lerp(650, 900, kl), P("#FDE047", a, stroke=10))
            eye(c, 960, 905, 1.0, a * self.kk(t, "break2", 1))
            if self.kk(t, "break2", 2) > 0.02:
                self.q(c, t, self.at("break2", 2), 540, 1000, 100)
        elif ph == "fix2":
            side_view(c, a, hot=1.0, t=t)
            self.pill(c, "u_cool", 260, 660, CYAN, self.kk(t, "fix2", 1), a, w=180)
            self.pill(c, "u_hot", 260, 1010, ORG, self.kk(t, "fix2", 1), a, w=170)
            kr = self.u(t, "fix2", 2, 3, 0.9)
            if kr > 0.02:
                pth = ray_path(120, 640, 940, 900, 1080)
                meas = skia.PathMeasure(pth, False)
                L = meas.getLength()
                seg = skia.Path()
                meas.getSegment(0, L * kr, seg, True)
                c.drawPath(seg, P("#FDE047", a, stroke=10))
            eye(c, 960, 900, 1.0, a * self.kk(t, "fix2", 3))
        elif ph == "break3":
            side_view(c, a, hot=1.0, t=t)
            pth = ray_path(120, 640, 940, 900, 1080)
            meas = skia.PathMeasure(pth, False)
            L = meas.getLength()
            seg = skia.Path()
            meas.getSegment(L * 0.45, L, seg, True)
            c.drawPath(seg, P("#FDE047", a, stroke=10))
            eye(c, 960, 900, 1.0, a)
            self.pill(c, "u_eye", 900, 780, "#E2E8F0", self.kk(t, "break3", 1), a, w=180)
            if self.kk(t, "break3", 2) > 0.02:
                self.q(c, t, self.at("break3", 2), 260, 720, 120)
        elif ph == "fix3":
            side_view(c, a, hot=1.0, t=t)
            for i in range(3):
                cloud_blob(c, 200 + 120 * i, 660 + 15 * i, 0.7, "#FFFFFF", a)
            pth = ray_path(160, 680, 940, 900, 1080)
            c.drawPath(pth, P("#FDE047", a, stroke=10))
            eye(c, 960, 900, 1.0, a)
            self.pill(c, "u_sky", 330, 780, CYAN, self.kk(t, "fix3", 0), a, w=140)
            kb = self.kk(t, "fix3", 1)
            if kb > 0.02:
                c.drawOval(R(470, 1035, 240, 36), P("#38BDF8", a * kb))
                add_glow(c, 590, 1050, 140, "#7DD3FC", 0.5 * a * kb)
        elif ph == "break4":
            self.road_scene(c, t, a, drive=0.0, car=False)
            kw = self.kk(t, "break4", 0)
            if kw > 0.02:
                for i in range(5):
                    yy = 880 + 9 * i
                    c.drawLine(420, yy + 6 * math.sin(t * 9 + i), 660, yy + 6 * math.sin(t * 9 + i + 1), P("#F0F9FF", 0.7 * a * kw, stroke=4))
            if self.kk(t, "break4", 2) > 0.02:
                self.q(c, t, self.at("break4", 2), 820, 980, 100)
        elif ph == "fix4":
            side_view(c, a, hot=1.0, t=t)
            kr = self.kk(t, "fix4", 0)
            for j in range(6):
                ph_ = (t * 0.7 + j / 6.0) % 1.0
                x = 150 + 150 * j + 30 * math.sin(t * 3 + j)
                y = 1070 - 380 * ph_
                c.drawCircle(x, y, 26 + 20 * ph_, P(ORG, 0.8 * a * kr * (1 - ph_)))
                arrow(c, x, y + 40, x, y - 10, "#FFFFFF", 0.8 * a * kr * (1 - ph_), w=5, head=14)
            kp = self.kk(t, "fix4", 2)
            if kp > 0.02:
                puddle(c, 590, 1050, 280, 46, a * kp, t)
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E1B4B", "#0F172A"], None, a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            c.drawRRect(rr(330, 760, 420, 240, 20), P("#F8FAFC", a * k))
            for i in range(26):
                w = 6 if i % 3 else 12
                c.drawRect(R(360 + 14 * i, 790, w, 160), P("#111827", a * k))
            kb = self.kk(t, "cta", 1)
            if kb > 0.02:
                yy = 790 + 160 * ((t * 1.4) % 1.0)
                c.drawLine(320, yy, 760, yy, P(RL, a * kb, stroke=6))
        elif ph == "stat":
            sky_ground(c, a)
            road(c, a)
            ku = self.kk(t, "stat", 0)
            if ku > 0.02:
                c.save()
                c.translate(540, 905)
                c.scale(1.0, -1.0 * ku)
                cloud_blob(c, 0, 0, 0.6, "#E0F2FE", a)
                c.restore()
            ka = self.u(t, "stat", 1, 2, 1.0)
            puddle(c, 540, 900 - 40 * ka, 260 - 100 * ka, 36, a, t)
            kr = self.kk(t, "stat", 2)
            if kr > 0.02:
                for i, col in enumerate(["#EF4444", "#F59E0B", "#FDE047", "#22C55E", "#3B82F6", "#8B5CF6"]):
                    r = 330 - 14 * i
                    c.drawArc(R(540 - r, 800 - r, 2 * r, 2 * r), 180, 180, False, P(col, 0.8 * a * kr, stroke=14))
        elif ph == "tag":
            self.road_scene(c, t, a, drive=0.5, car=False)
            walker(c, 300, 1180, 1.1, a, t=t, walk=0.5 + 0.5 * math.sin(t * 6), face=1, shirt="#F472B6")
            kd = self.kk(t, "tag", 1)
            if kd > 0.02:
                c.drawRRect(rr(150, 900, 60, 90, 10), P("#BAE6FD", a * kd))
                c.drawRRect(rr(150, 900, 60, 90, 10), P("#0B1220", a * kd, stroke=4))


NAME = "mirage"
EPISODE = Mirage
