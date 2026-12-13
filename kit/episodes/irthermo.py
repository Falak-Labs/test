"""Episode 198 - the forehead (infrared) thermometer (STYLE v4, look 3).  Everything warm gives off light we cannot see (infrared),
more when warmer; a lens gathers that faint light onto a tiny detector and a chip turns it into degrees; shiny things give off less
than dull things at the same heat (a mirror looks cold), so the thermometer is set for skin, which glows almost like a dull dark
surface; held too far it reads a big circle, so forehead ones are held close.  No medical advice, no brand, made-up faces.

Sources (checked Dec 13 2026): Wikipedia "Infrared thermometer" ("a lens to focus the infrared thermal radiation on to a detector";
"Most surfaces have high emissivity (over 0.9 for most biological surfaces)"; "reflective surfaces have lower emissivity than
non-reflective surfaces"; "Simpler instruments may have a measurement error of about ± 2 °C (3.6 °F)"; "infrared thermometers have
been used to check arriving travelers for fever"); ThermoWorks "An introduction to infrared thermometry" (distance-to-target ratio:
a 12:1 unit reads a 1-inch circle from 12 inches away).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from doorcloser import walker
from shampoo import star4
from b9util import face_puff

HOT = "#FB923C"


def gun(c, x, y, s, a, temp="37.0", col=GL, rot=0.0, beam=0.0):
    """A hand-held forehead thermometer pointing LEFT; (x, y) = the front of its nose."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(0, -60, 260, 120, 50), P("#F1F5F9", a))
    c.drawRRect(rr(0, -60, 260, 120, 50), P("#64748B", a, stroke=5))
    c.drawRRect(rr(150, 30, 80, 190, 30), P("#E2E8F0", a))
    c.drawRRect(rr(150, 30, 80, 190, 30), P("#64748B", a, stroke=5))
    c.drawRRect(rr(110, 46, 30, 54, 10), P("#38BDF8", a))
    c.drawCircle(0, 0, 34, P("#1E293B", a))
    c.drawCircle(0, 0, 20, P("#7DD3FC", a))
    c.drawRRect(rr(70, -42, 160, 64, 12), P("#0F172A", a))
    if temp:
        text(c, temp, 150, 4, 44, col, "Poppins-Black", a=a)
    c.restore()


def head(c, x, y, r, a, t=0.0, glow=0.0, ill=0.0):
    if glow > 0.02:
        for i in range(3):
            ph = (t * 0.8 + i / 3.0) % 1.0
            rr_ = r * (1.05 + 0.6 * ph)
            c.drawCircle(x, y, rr_, P(HOT, a * glow * (1 - ph) * 0.8, stroke=8))
    face_puff(c, x, y, r, 0.0, a, t=t, col="#E8B48A")


def glow_rings(c, x, y, r0, a, k, t, col=HOT, n=3):
    if k <= 0.02:
        return
    for i in range(n):
        ph = (t * 0.8 + i / float(n)) % 1.0
        c.drawCircle(x, y, r0 * (1 + 0.8 * ph), P(col, a * k * (1 - ph), stroke=7))


def lens_cut(c, x, y, h, a):
    pth = skia.Path()
    pth.moveTo(x, y - h / 2)
    pth.quadTo(x + 60, y, x, y + h / 2)
    pth.quadTo(x - 60, y, x, y - h / 2)
    c.drawPath(pth, P("#BAE6FD", 0.8 * a))
    c.drawPath(pth, P("#E0F2FE", a, stroke=4))


def detector(c, x, y, a, glow=0.0):
    if glow > 0.02:
        add_glow(c, x, y, 70, HOT, 0.7 * a * glow)
    c.drawRRect(rr(x - 26, y - 40, 52, 80, 8), P("#334155", a))
    c.drawRRect(rr(x - 16, y - 24, 32, 48, 6), P(mix("#64748B", HOT, glow), a))


def block(c, x, y, w, h, a, shiny=False, t=0.0):
    if shiny:
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), lin_paint(x - w / 2, y - h / 2, x + w / 2, y + h / 2, ["#F8FAFC", "#94A3B8", "#E2E8F0"], None, a))
        for k in range(3):
            xx = x - w / 2 + 40 + 50 * k
            c.drawLine(xx, y - h / 2 + 20, xx + 60, y - h / 2 + 100, P("#FFFFFF", 0.7 * a, stroke=10))
    else:
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), P("#3F3F46", a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), P("#0B1220", 0.7 * a, stroke=4))


def tea(c, x, y, s, a, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(3):
        ph = (t * 0.6 + k / 3.0) % 1.0
        xx = -30 + 30 * k + 10 * math.sin(t * 3 + k)
        c.drawLine(xx, -130 - 80 * ph, xx + 8, -150 - 80 * ph, P("#E2E8F0", 0.6 * a * (1 - ph), stroke=8))
    pth = skia.Path()
    pth.moveTo(-70, -110)
    pth.lineTo(70, -110)
    pth.lineTo(50, 0)
    pth.lineTo(-50, 0)
    pth.close()
    c.drawPath(pth, P("#FDE68A", 0.35 * a))
    c.drawRect(R(-62, -80, 124, 76), P("#B45309", 0.9 * a))
    c.drawPath(pth, P("#F8FAFC", a, stroke=5))
    c.drawOval(R(-100, -6, 200, 24), P("#E2E8F0", a))
    c.restore()


class IRThermo(Build4):
    BUILD_NO = 198
    SEED = 1980
    TITLE = {"en": "INFRARED THERMOMETER", "ar_sa": "ميزان الحرارة بالأشعة"}
    COVER_T = ("closer", 0.55)
    ANCH = {"hook": ["FEVER", "FOREHEAD", "TOUCHES"], "break1": ["HEAT", "NEVER"],
            "fix1": ["WARM", "LIGHT", "INFRARED", "MORE"], "break2": ["FAINT", "EVERYWHERE", "CATCH"],
            "fix2": ["LENS", "DETECTOR", "MAGNIFYING", "DEGREES"], "break3": ["SHINY", "DULL", "MIRROR", "COLD"],
            "fix3": ["SKIN", "GLOWS", "DARK"], "break4": ["FAR", "CIRCLE", "WALL"],
            "fix4": ["FARTHER", "BIGGER", "CLOSE"], "cta": ["BRAKES", "SHAKE"],
            "reveal": ["SKIN", "INVISIBLE", "LENS"], "stat": ["TWO", "AIRPORTS", "TRAVELERS"],
            "tag": ["TEA", "FEVER"]}
    KEYS = {"ar_sa": {
        ("hook", "FEVER"): "ميزان", ("hook", "FOREHEAD"): "الجبهه", ("hook", "TOUCHES"): "يلمسك",
        ("break1", "HEAT"): "بحراره", ("break1", "NEVER"): "لمسه",
        ("fix1", "WARM"): "دافي", ("fix1", "LIGHT"): "ضوء", ("fix1", "INFRARED"): "الحمرا", ("fix1", "MORE"): "اكثر",
        ("break2", "FAINT"): "ضعيف", ("break2", "EVERYWHERE"): "منتشر", ("break2", "CATCH"): "تمسكه",
        ("fix2", "LENS"): "عدسه", ("fix2", "DETECTOR"): "حساس", ("fix2", "MAGNIFYING"): "المكبر", ("fix2", "DEGREES"): "لدرجات",
        ("break3", "SHINY"): "اللامع", ("break3", "DULL"): "المطفي", ("break3", "MIRROR"): "المرايه", ("break3", "COLD"): "بارده",
        ("fix3", "SKIN"): "الجلد", ("fix3", "GLOWS"): "الاشعه", ("fix3", "DARK"): "غامق",
        ("break4", "FAR"): "بعدته", ("break4", "CIRCLE"): "دايره", ("break4", "WALL"): "الجدار",
        ("fix4", "FARTHER"): "بعدته", ("fix4", "BIGGER"): "تكبر", ("fix4", "CLOSE"): "تقرب",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BRAKES"): "الفرامل", ("cta", "SHAKE"): "ترجف",
        ("reveal", "SKIN"): "جلدك", ("reveal", "INVISIBLE"): "نشوفه", ("reveal", "LENS"): "العدسه",
        ("stat", "TWO"): "درجتين", ("stat", "AIRPORTS"): "المطارات", ("stat", "TRAVELERS"): "المسافرين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "TEA"): "الشاهي", ("tag", "FEVER"): "سخونه"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 3)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 1)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 2)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["FEVER", "FOREHEAD", "TOUCHES", "HEAT", "WARM", "LIGHT", "INFRARED", "FAINT", "CATCH", "LENS", "DETECTOR",
                   "MAGNIFYING", "DEGREES", "SHINY", "DULL", "MIRROR", "COLD", "SKIN", "GLOWS", "FAR", "CIRCLE", "WALL",
                   "DISTANCE", "CLOSE", "FOLLOW", "BRAKES", "SHAKE", "INVISIBLE", "TWO", "AIRPORTS", "CONGRATS", "YOURSELF",
                   "TEA", "FEVER"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["ميزان", "الجبهة", "يلمسك", "دافي", "ضوء", "الحمرا", "ضعيف", "عدسة",
                                                    "حساس", "المكبر", "اللامع", "المطفي", "المراية", "باردة", "الجلد",
                                                    "دايرة", "الجدار", "تقرب", "تابعنا", "الفرامل", "المطارات", "ومبروك",
                                                    "بنفسك", "الشاهي", "سخونة"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the brakes that shake when you stop hard"),
                   "stat": [("±2 °C", "SIMPLE ONES CAN BE OFF BY"), ("AIRPORTS", "USED THEM TO CHECK TRAVELERS")],
                   "L": {"name": "INFRARED THERMOMETER", "hookc": "IT NEVER TOUCHES YOU", "c_b1": "HOW DOES IT FEEL HEAT?",
                         "c_f1": "WARM THINGS GLOW INFRARED", "c_f1b": "WARMER = MORE GLOW",
                         "c_b2": "THE GLOW IS FAINT", "c_f2": "A LENS GATHERS IT", "c_f2b": "A CHIP MAKES DEGREES",
                         "c_b3": "SHINY LOOKS COLD", "c_f3": "SET FOR SKIN", "c_f3b": "SKIN GLOWS LIKE A DULL SURFACE",
                         "c_b4": "TOO FAR = BIG CIRCLE", "c_f4": "FARTHER = BIGGER CIRCLE", "c_f4b": "HOLD IT CLOSE",
                         "rv1": "YOUR SKIN GLOWS", "rv2": "A LENS CATCHES THE GLOW",
                         "tag1": "POINT IT AT YOUR TEA", "tag2": "THE TEA HAS A FEVER", "u_ir": "INFRARED",
                         "u_lens": "LENS", "u_det": "DETECTOR", "u_shiny": "SHINY", "u_dull": "DULL", "u_skin": "SKIN",
                         "u_wall": "WALL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الفرامل اللي ترجف لما توقف بقوة"),
                      "stat": [("±2", "درجة ممكن تغلط البسيطة"), ("المطارات", "فحصت فيها المسافرين")],
                      "L": {"name": "ميزان الحرارة بالأشعة", "hookc": "ما يلمسك أبدا", "c_b1": "كيف يحس بالحرارة؟",
                            "c_f1": "الشي الدافي يطلع أشعة", "c_f1b": "أحر = أشعة أكثر",
                            "c_b2": "الأشعة ضعيفة", "c_f2": "عدسة تجمعها", "c_f2b": "الشريحة تطلع الدرجة",
                            "c_b3": "اللامع يبان بارد", "c_f3": "مضبوط على الجلد", "c_f3b": "الجلد زي سطح مطفي",
                            "c_b4": "بعيد = دايرة كبيرة", "c_f4": "كل ما بعدت تكبر", "c_f4b": "قربه من الجبهة",
                            "rv1": "جلدك يطلع أشعة", "rv2": "والعدسة تجمعها",
                            "tag1": "وجهه على الشاهي", "tag2": "الشاهي عنده سخونة", "u_ir": "أشعة",
                            "u_lens": "عدسة", "u_det": "حساس", "u_shiny": "لامع", "u_dull": "مطفي", "u_skin": "جلد",
                            "u_wall": "جدار"}}}

    def _bgr(self, c, a):
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            self._bgr(c, a)
            k = clamp(e_back(prog(t, 0.0, 0.6)))
            head(c, 330, 860, 170 * k, a, t=t, glow=self.kk(t, "hook", 1))
            gun(c, 610, 820, 1.15, a * k, temp="37.0" if self.kk(t, "hook", 1) > 0.5 else "--.-")
        elif ph == "closer":
            self._bgr(c, a)
            head(c, 320, 860, 175, a, t=t, glow=1.0)
            for i in range(4):
                xx = 500 + 30 * i
                c.drawLine(500, 860, 590, 820, P(HOT, 0.25 * a, stroke=8))
            gun(c, 590, 820, 1.2, a, temp="37.0")
            for dx, dy, ss_, p_ in ((-400, -230, 0.9, 0.0), (400, -220, 0.8, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            self._bgr(c, a)
            head(c, 300, 860, 160, a, t=t, glow=self.kk(t, "reveal", 0))
            kl = self.kk(t, "reveal", 2)
            for dy in (-60, 0, 60):
                c.drawLine(470, 860 + dy, 640, 860 + dy * 0.5, P(HOT, 0.6 * a * self.kk(t, "reveal", 1), stroke=6))
                c.drawLine(640, 860 + dy * 0.5, 800, 860, P(HOT, 0.6 * a * kl, stroke=6))
            lens_cut(c, 640, 860, 220 * max(kl, 0.3), a)
            detector(c, 830, 860, a, glow=kl)
        elif ph == "break1":
            self._bgr(c, a)
            head(c, 300, 860, 150, a, t=t)
            gun(c, 620, 830, 1.0, a, temp="--.-")
            c.drawLine(470, 860, 610, 840, P("#F8FAFC", 0.6 * a, stroke=4))
            if self.kk(t, "break1", 1) > 0.02:
                self.q(c, t, self.at("break1", 1), 540, 1080, 120)
        elif ph == "fix1":
            self._bgr(c, a)
            kw = self.kk(t, "fix1", 0)
            km = self.kk(t, "fix1", 3)
            cols = ["#60A5FA", "#FBBF24", "#EF4444"]
            for i, (x, col) in enumerate(zip((230, 540, 850), cols)):
                c.drawRRect(rr(x - 90, 800, 180, 180, 30), P(col, a * max(kw, 0.4)))
                glow_rings(c, x, 890, 100, a, self.kk(t, "fix1", 1) * (0.25 + 0.75 * km * i / 2.0 if km > 0.02 else 0.4), t,
                           col=HOT, n=2 + i)
            self.pill(c, "u_ir", 540, 1100, HOT, self.kk(t, "fix1", 2), a, w=220)
        elif ph == "break2":
            self._bgr(c, a)
            head(c, 300, 880, 150, a, t=t, glow=0.35)
            ke = self.kk(t, "break2", 1)
            for i in range(10):
                an = i * math.pi / 5 + t * 0.3
                c.drawLine(300 + 170 * math.cos(an), 880 + 170 * math.sin(an), 300 + (170 + 120 * ke) * math.cos(an),
                           880 + (170 + 120 * ke) * math.sin(an), P(HOT, 0.4 * a * ke, stroke=5))
            gun(c, 700, 860, 0.9, a, temp="--.-")
            if self.kk(t, "break2", 2) > 0.02:
                self.q(c, t, self.at("break2", 2), 800, 740, 110)
        elif ph == "fix2":
            self._bgr(c, a)
            kl, kd = self.kk(t, "fix2", 0), self.kk(t, "fix2", 1)
            head(c, 200, 880, 120, a, t=t, glow=0.6)
            for dy in (-120, -60, 0, 60, 120):
                c.drawLine(330, 880 + dy, 520, 880 + dy, P(HOT, 0.55 * a * kl, stroke=5))
                c.drawLine(520, 880 + dy, 760, 880, P(HOT, 0.55 * a * kd, stroke=5))
            lens_cut(c, 520, 880, 300 * max(kl, 0.05), a * max(kl, 0.05))
            detector(c, 780, 880, a * max(kd, 0.05), glow=kd)
            self.pill(c, "u_lens", 520, 680, CYAN, kl, a, w=160)
            self.pill(c, "u_det", 780, 1060, HOT, kd, a, w=200)
            kdeg = self.kk(t, "fix2", 3)
            if kdeg > 0.02:
                text(c, "36.8°", 900, 760, 60, GL, "Poppins-Black", a=a * kdeg)
        elif ph == "break3":
            self._bgr(c, a)
            ks, kdl = self.kk(t, "break3", 0), self.kk(t, "break3", 1)
            block(c, 300, 860, 300, 280, a * max(ks, 0.05), shiny=True)
            block(c, 780, 860, 300, 280, a * max(kdl, 0.05), shiny=False)
            glow_rings(c, 780, 860, 150, a, kdl, t, n=3)
            glow_rings(c, 300, 860, 150, a, ks * 0.3, t, n=1)
            self.pill(c, "u_shiny", 300, 1080, "#CBD5E1", ks, a, w=170)
            self.pill(c, "u_dull", 780, 1080, "#A1A1AA", kdl, a, w=170)
            kc = self.kk(t, "break3", 3)
            if kc > 0.02:
                text(c, "18°?", 300, 700, 56, CYAN, "Poppins-Black", a=a * kc)
                text(c, "40°", 780, 700, 56, HOT, "Poppins-Black", a=a * kc)
        elif ph == "fix3":
            self._bgr(c, a)
            head(c, 330, 880, 170, a, t=t, glow=self.kk(t, "fix3", 1))
            gun(c, 610, 840, 1.0, a, temp="37.0" if self.kk(t, "fix3", 1) > 0.5 else "--.-")
            self.pill(c, "u_skin", 330, 1110, GL, self.kk(t, "fix3", 0), a, w=170)
            self.tick_at(c, 900, 1080, 40, self.kk(t, "fix3", 2), a)
        elif ph == "break4":
            self._bgr(c, a)
            c.drawRect(R(60, 600, 210, 580), P("#475569", a))
            self.pill(c, "u_wall", 165, 1120, "#94A3B8", self.kk(t, "break4", 2), a, w=160)
            head(c, 380, 870, 110, a, t=t)
            kf = self.kk(t, "break4", 0)
            gx = 600 + 140 * kf
            gun(c, gx, 870, 0.75, a, temp="31.2" if self.kk(t, "break4", 1) > 0.5 else "--.-", col=WARN)
            kc = self.kk(t, "break4", 1)
            if kc > 0.02:
                r = 230 * kc
                pth = skia.Path()
                pth.moveTo(gx, 870)
                pth.lineTo(300, 870 - r)
                pth.lineTo(300, 870 + r)
                pth.close()
                c.drawPath(pth, P(WARN, 0.18 * a))
                c.drawOval(R(300 - 40, 870 - r, 80, 2 * r), P(WARN, 0.9 * a, stroke=6))
        elif ph == "fix4":
            self._bgr(c, a)
            head(c, 330, 870, 150, a, t=t, glow=0.5)
            kc = self.kk(t, "fix4", 2)
            gx = 740 - 200 * kc
            gun(c, gx, 870, 0.85, a, temp="37.0" if kc > 0.5 else "31.2", col=GL if kc > 0.5 else WARN)
            r = lerp(200, 60, kc)
            c.drawOval(R(420 - 30, 870 - r, 60, 2 * r), P(GL if kc > 0.5 else WARN, 0.9 * a, stroke=6))
            kd = self.kk(t, "fix4", 0)
            if kd > 0.02:
                arrow(c, 480, 1100, 860, 1100, GOLD, a * kd, w=6, head=18)
        elif ph == "cta":
            self._bgr(c, a)
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            c.save()
            c.translate(540 + 6 * math.sin(t * 40) * self.kk(t, "cta", 1), 900)
            c.scale(k, k)
            c.drawCircle(0, 0, 170, P("#1F2937", a))
            c.drawCircle(0, 0, 120, P("#9CA3AF", a))
            c.drawCircle(0, 0, 40, P("#374151", a))
            c.drawRRect(rr(80, -90, 70, 180, 20), P(RL, a))
            c.restore()
        elif ph == "stat":
            self._bgr(c, a)
            ka = self.kk(t, "stat", 1)
            gun(c, 470, 820, 1.0, a * max(self.kk(t, "stat", 0), 0.3), temp="36.5")
            text(c, "±2°", 800, 700, 64, GOLD, "Poppins-Black", a=a * self.kk(t, "stat", 0))
            for i in range(3):
                walker(c, 260 + 280 * i, 1180, 0.75, a * ka, t=t + i, walk=0.6, face=1, shirt=["#60A5FA", "#F472B6", "#34D399"][i])
        elif ph == "tag":
            self._bgr(c, a)
            tea(c, 330, 1060, 1.6, a, t=t)
            ks = self.kk(t, "tag", 1)
            gun(c, 560, 880, 1.0, a, temp="68.0" if ks > 0.5 else "--.-", col=RL if ks > 0.5 else GL, rot=-12)
            if ks > 0.02:
                self.xmark_at(c, 330, 700, 46, ks, a)


NAME = "irthermo"
EPISODE = IRThermo
