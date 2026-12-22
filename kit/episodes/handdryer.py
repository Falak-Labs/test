"""Episode 201 - the jet (high-speed) hand dryer (STYLE v4, look 3).  The old warm-air dryer waits for the water to evaporate, which is slow;
the fast kind does not wait: a thin, very fast blade of air leaves a narrow slit and pushes the water off the skin like a squeegee; two
sensors watch the slot, the lower one starts it when hands go in and the upper one stops it.  One maker gives about 382 km/h.  No brand, no
product shape copied, no hygiene or germ claims, no noise numbers, made-up hands.

Sources (checked Dec 14 2026): Wikipedia "Dyson Airblade" ("a thin layer of unheated air ... as a squeegee", "rather than using heat to
evaporate the water"; the maker claims about 10 seconds; a conventional warm-air dryer took about 47 s in a comparison); Mitsubishi
Electric Canada "How it works" ("382 kilometer-per-hour "jet blasts"", "as little as nine to eleven seconds", the lower sensor starts the
dryer when both hands go in, the upper sensor stops the air flow when they come out).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from carbattery import car_side
from shampoo import star4

WATER = "#7DD3FC"
AIRC = "#E0F2FE"


def hand_v(c, x, y, s, a, wet=0.0, t=0.0, flip=False):
    """An open hand pointing DOWN, palm to the viewer; (x, y) = the wrist; about 150 wide and 260 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    skin = "#E8B48A"
    c.drawRRect(rr(-55, -140, 110, 150, 30), P("#60A5FA", a))
    c.drawRRect(rr(-70, 0, 140, 130, 50), P(skin, a))
    for i, (dx, ln) in enumerate(((-48, 100), (-16, 120), (16, 116), (48, 96))):
        c.drawRRect(rr(dx - 14, 90, 28, ln, 14), P(skin, a))
    c.drawRRect(rr(60, 20, 26, 80, 13), P(skin, a))
    if wet > 0.02:
        for i in range(7):
            xx = -55 + 18 * i
            yy = 60 + 40 * ((i * 37) % 4)
            c.drawCircle(xx, yy, 9, P(WATER, 0.9 * wet * a))
    c.restore()


def jet_dryer(c, x, y, s, a, slot_glow=0.0, sens_lo=0.0, sens_hi=0.0, cut=False):
    """A wall-mounted jet dryer from the front: a tall box with an open slot on top; (x, y) = the middle of the slot opening."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-210, -60, 420, 420, 50), lin_paint(0, -60, 0, 360, ["#E2E8F0", "#94A3B8"], None, a))
    c.drawRRect(rr(-210, -60, 420, 420, 50), P("#475569", a, stroke=5))
    c.drawRRect(rr(-160, -30, 320, 240, 30), P("#1E293B", a))
    if slot_glow > 0.02:
        for yy in (-10, 190):
            c.drawLine(-150, yy, 150, yy, P(AIRC, a * slot_glow, stroke=8))
            add_glow(c, 0, yy, 160, CYAN, 0.35 * a * slot_glow)
    for yy, k in ((150, sens_lo), (10, sens_hi)):
        c.drawCircle(-140, yy, 12, P(GL if k > 0.5 else "#475569", a))
        if k > 0.02:
            add_glow(c, -140, yy, 40, GL, 0.6 * a * k)
    c.restore()


def old_dryer(c, x, y, s, a, t=0.0, blow=1.0):
    """A classic warm-air wall dryer with a nozzle pointing down; (x, y) = the nozzle tip."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-150, -240, 300, 200, 40), P("#F1F5F9", a))
    c.drawRRect(rr(-150, -240, 300, 200, 40), P("#64748B", a, stroke=5))
    c.drawRRect(rr(-40, -50, 80, 50, 12), P("#CBD5E1", a))
    c.drawCircle(80, -150, 20, P("#94A3B8", a))
    c.restore()
    if blow > 0.02:
        for i in range(4):
            ph = (t * 0.9 + i / 4.0) % 1.0
            yy = y + 20 + 200 * ph * s
            c.drawLine(x - 40 * s - 30 * ph, yy, x + 40 * s + 30 * ph, yy, P("#FCA5A5", 0.6 * blow * a * (1 - ph), stroke=6))


def sheet(c, x0, y0, x1, y1, a, t=0.0):
    """A thin flying sheet of water with drops."""
    if a <= 0.01:
        return
    pth = skia.Path()
    pth.moveTo(x0, y0)
    pth.quadTo((x0 + x1) / 2, y0 - 40 + 10 * math.sin(t * 8), x1, y1)
    c.drawPath(pth, P(WATER, 0.8 * a, stroke=10))
    for i in range(6):
        ph = (t * 1.5 + i / 6.0) % 1.0
        c.drawCircle(lerp(x0, x1, ph) + 10 * math.sin(i), lerp(y0, y1, ph) + 30 * ph, 10 * (1 - 0.5 * ph), P(WATER, a * (1 - ph)))


def blade(c, x0, x1, y, a, t=0.0, k=1.0):
    """A thin blade of fast air across."""
    if a <= 0.01 or k <= 0.01:
        return
    c.drawLine(x0, y, lerp(x0, x1, k), y, P(AIRC, a, stroke=6))
    for i in range(5):
        ph = (t * 4 + i / 5.0) % 1.0
        xx = lerp(x0, x1, ph)
        c.drawLine(xx, y - 14, xx + 50, y - 14, P(CYAN, 0.5 * a * k, stroke=3))
        c.drawLine(xx + 20, y + 14, xx + 70, y + 14, P(CYAN, 0.5 * a * k, stroke=3))


def wiper(c, x, y, a, ang=0.0):
    """A window wiper on a glass pane with water; (x, y) = the pivot at the bottom."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - 300, y - 330, 600, 330, 20), P("#BAE6FD", 0.25 * a))
    c.drawRRect(rr(x - 300, y - 330, 600, 330, 20), P("#E0F2FE", 0.7 * a, stroke=4))
    for i in range(10):
        xx = x - 260 + 55 * i
        yy = y - 280 + 60 * ((i * 7) % 4)
        an = math.atan2(xx - x, -(yy - y))
        if math.degrees(an) > ang:
            c.drawCircle(xx, yy, 12, P(WATER, 0.9 * a))
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawRRect(rr(-8, -300, 16, 300, 8), P("#111827", a))
    c.drawRRect(rr(-14, -300, 28, 230, 8), P("#1F2937", a))
    c.restore()


class HandDryer(Build4):
    BUILD_NO = 201
    SEED = 2010
    TITLE = {"en": "JET HAND DRYER", "ar_sa": "نشافة يدين نفاثة"}
    COVER_T = ("closer", 0.55)
    ANCH = {"hook": ["WET", "SLOT", "SHEET"], "break1": ["TEN", "AGES"],
            "fix1": ["WARM", "WAITS", "DROP", "SLOW"], "break2": ["WAIT", "WHERE"],
            "fix2": ["PUSHES", "BLADE", "PENCIL", "WIPER"], "break3": ["PRESS", "SOFT", "PUSH"],
            "fix3": ["NARROW", "RACE", "HITS"], "break4": ["WASTE", "NOBODY"],
            "fix4": ["SENSORS", "LOWER", "UPPER"], "cta": ["STOVE", "COOL"],
            "reveal": ["FAST", "WIPES", "AIR"], "stat": ["MAKER", "KILOMETERS"],
            "tag": ["WIPES", "JEANS"]}
    KEYS = {"ar_sa": {
        ("hook", "WET"): "المبلوله", ("hook", "SLOT"): "بالفتحه", ("hook", "SHEET"): "الورقه",
        ("break1", "TEN"): "عشر", ("break1", "AGES"): "دهر",
        ("fix1", "WARM"): "دافي", ("fix1", "WAITS"): "تنتظر", ("fix1", "DROP"): "نقطه", ("fix1", "SLOW"): "بطي",
        ("break2", "WAIT"): "تختفي", ("break2", "WHERE"): "وين",
        ("fix2", "PUSHES"): "تدفها", ("fix2", "BLADE"): "شفره", ("fix2", "PENCIL"): "القلم", ("fix2", "WIPER"): "مساحه",
        ("break3", "PRESS"): "تضغط", ("break3", "SOFT"): "خفيف", ("break3", "PUSH"): "يدف",
        ("fix3", "NARROW"): "ضيقه", ("fix3", "RACE"): "سباق", ("fix3", "HITS"): "يضرب",
        ("break4", "WASTE"): "كهربا", ("break4", "NOBODY"): "احد",
        ("fix4", "SENSORS"): "حساسين", ("fix4", "LOWER"): "التحتاني", ("fix4", "UPPER"): "الفوقاني",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "STOVE"): "الطباخ", ("cta", "COOL"): "بارد",
        ("reveal", "FAST"): "بسرعه", ("reveal", "WIPES"): "تمسحها", ("reveal", "AIR"): "بالهوا",
        ("stat", "MAKER"): "شركه", ("stat", "KILOMETERS"): "كيلو",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "WIPES"): "يمسح", ("tag", "JEANS"): "بنطلونه"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 3)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 2)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 1)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["WET", "SLOT", "SHEET", "TEN", "AGES", "WARM", "WAITS", "DROP", "SLOW", "WHERE", "PUSHES", "BLADE", "PENCIL",
                   "WIPER", "PRESS", "SOFT", "NARROW", "RACE", "SQUEEGEE", "WASTE", "NOBODY", "SENSORS", "LOWER", "UPPER",
                   "FOLLOW", "STOVE", "COOL", "FAST", "WIPES", "AIR", "KILOMETERS", "CONGRATS", "YOURSELF", "JEANS"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["المبلولة", "الورقة", "عشر", "دهر", "دافي", "بطيء", "تدفها", "شفرة",
                                                    "القلم", "مساحة", "خفيف", "ضيقة", "سباق", "كهربا", "حساسين",
                                                    "التحتاني", "الفوقاني", "تابعنا", "الطباخ", "تمسحها", "كيلو",
                                                    "ومبروك", "بنفسك", "بنطلونه"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the stove that boils water but stays cool"),
                   "stat": [("382 km/h", "ONE MAKER'S AIR BLASTS"), ("~10 s", "TO DRY")],
                   "L": {"name": "JET HAND DRYER", "hookc": "THE WATER FLIES OFF", "c_b1": "10 SECONDS, NOT AGES",
                         "c_f1": "OLD ONE: WARM AIR", "c_f1b": "WAITS FOR WATER TO DRY",
                         "c_b2": "WHERE DOES THE WATER GO?", "c_f2": "IT PUSHES IT OFF", "c_f2b": "LIKE A WINDOW WIPER",
                         "c_b3": "AIR IS SOFT", "c_f3": "A NARROW SLIT", "c_f3b": "FAST AIR HITS HARD",
                         "c_b4": "NO WASTED POWER", "c_f4": "TWO SENSORS", "c_f4b": "LOWER STARTS, UPPER STOPS",
                         "rv1": "IT DOESN'T DRY YOUR HANDS", "rv2": "IT WIPES THEM WITH AIR",
                         "tag1": "10 SECONDS OF JET AIR", "tag2": "THEN: JEANS", "u_lo": "START", "u_hi": "STOP",
                         "u_slit": "SLIT", "u_old": "WARM AIR", "u_new": "AIR BLADE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الطباخ اللي يغلي وهو بارد"),
                      "stat": [("382 كم/س", "هوا شركة وحدة"), ("10 ث", "عشان تنشف")],
                      "L": {"name": "نشافة يدين نفاثة", "hookc": "الموية تطير", "c_b1": "عشر ثواني مو دهر",
                            "c_f1": "القديمة: هوا دافي", "c_f1b": "تنتظر الموية تتبخر",
                            "c_b2": "وين تروح الموية؟", "c_f2": "تدفها", "c_f2b": "مثل مساحة الزجاج",
                            "c_b3": "الهوا خفيف", "c_f3": "فتحة ضيقة", "c_f3b": "الهوا السريع يضرب",
                            "c_b4": "لا تضيع كهربا", "c_f4": "حساسين", "c_f4b": "التحتاني يشغل والفوقاني يطفي",
                            "rv1": "ما تنشف يدينك", "rv2": "تمسحها بالهوا",
                            "tag1": "عشر ثواني هوا", "tag2": "وبعدين: البنطلون", "u_lo": "تشغيل", "u_hi": "إطفاء",
                            "u_slit": "فتحة", "u_old": "هوا دافي", "u_new": "شفرة هوا"}}}

    def _bgr(self, c, a):
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
        for i in range(8):
            c.drawLine(50, 600 + 80 * i, 1030, 600 + 80 * i, P("#334155", 0.25 * a, stroke=2))

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            self._bgr(c, a)
            kin = self.u(t, "hook", 0, 1)
            jet_dryer(c, 540, 820, 1.0, a, slot_glow=self.kk(t, "hook", 2))
            hand_v(c, 480, 620 + 140 * kin, 0.75, a, wet=1.0 - 0.9 * self.kk(t, "hook", 2), t=t)
            hand_v(c, 600, 620 + 140 * kin, 0.75, a, wet=1.0 - 0.9 * self.kk(t, "hook", 2), t=t, flip=True)
            ks = self.kk(t, "hook", 2)
            if ks > 0.02:
                sheet(c, 700, 860, 960, 760, a * ks, t=t)
                sheet(c, 380, 860, 120, 760, a * ks, t=t + 0.3)
        elif ph == "closer":
            self._bgr(c, a)
            jet_dryer(c, 540, 820, 1.0, a, slot_glow=1.0, sens_lo=1.0)
            hand_v(c, 480, 740, 0.75, a, t=t)
            hand_v(c, 600, 740, 0.75, a, t=t, flip=True)
            sheet(c, 700, 860, 960, 760, a, t=t)
            sheet(c, 380, 860, 120, 760, a, t=t + 0.3)
            for dx, dy, ss_, p_ in ((-400, -240, 0.9, 0.0), (400, -250, 0.8, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            self._bgr(c, a)
            hand_v(c, 540, 740, 1.2, a, wet=1.0 - self.u(t, "reveal", 1, 2), t=t)
            kb = self.kk(t, "reveal", 1)
            yy = lerp(860, 1080, (t * 0.8) % 1.0)
            blade(c, 300, 780, yy, a * kb, t=t, k=kb)
            if kb > 0.02:
                sheet(c, 780, yy, 980, yy - 80, a * kb, t=t)
            self.xmark_at(c, 860, 660, 36, self.kk(t, "reveal", 0) * (1 - kb), a)
        elif ph == "break1":
            self._bgr(c, a)
            k10 = self.kk(t, "break1", 0)
            jet_dryer(c, 300, 780, 0.6, a)
            text(c, "10 s", 300, 1120, 64, GL, "Poppins-Black", a=a * k10)
            ka = self.kk(t, "break1", 1)
            old_dryer(c, 780, 860, 0.8, a * max(ka, 0.4), t=t, blow=ka)
            if ka > 0.02:
                text(c, "...", 780, 1120, 90, WARN, "Poppins-Black", a=a * ka)
        elif ph == "fix1":
            self._bgr(c, a)
            old_dryer(c, 540, 840, 0.9, a, t=t, blow=max(self.kk(t, "fix1", 0), 0.3))
            self.pill(c, "u_old", 850, 700, "#FCA5A5", self.kk(t, "fix1", 0), a, w=200)
            hand_v(c, 540, 900, 0.8, a, wet=1.0 - 0.3 * self.u(t, "fix1", 1, 3), t=t)
            kd = self.kk(t, "fix1", 2)
            if kd > 0.02:
                for i in range(3):
                    ph_ = (t * 0.25 + i / 3.0) % 1.0
                    c.drawCircle(470 + 70 * i, 1000 - 200 * ph_, 10, P(WATER, a * kd * (1 - ph_)))
            ksl = self.kk(t, "fix1", 3)
            if ksl > 0.02:
                c.save()
                c.translate(880, 900)
                c.scale(ksl, ksl)
                c.drawCircle(0, 0, 70, P("#F8FAFC", a))
                c.drawCircle(0, 0, 70, P("#334155", a, stroke=6))
                c.drawLine(0, 0, 0, -50, P("#334155", a, stroke=6))
                c.drawLine(0, 0, 40 * math.cos(t), 40 * math.sin(t), P(RL, a, stroke=6))
                c.restore()
        elif ph == "break2":
            self._bgr(c, a)
            hand_v(c, 540, 720, 1.0, a, wet=1.0, t=t)
            if self.kk(t, "break2", 1) > 0.02:
                self.q(c, t, self.at("break2", 1), 820, 820, 120)
        elif ph == "fix2":
            self._bgr(c, a)
            kp = self.kk(t, "fix2", 0)
            hand_v(c, 330, 720, 1.0, a, wet=1.0 - kp * self.u(t, "fix2", 0, 1), t=t)
            yy = lerp(800, 1000, (t * 0.7) % 1.0)
            blade(c, 140, 520, yy, a * self.kk(t, "fix2", 1), t=t, k=self.kk(t, "fix2", 1))
            kpn = self.kk(t, "fix2", 2)
            if kpn > 0.02:
                c.drawLine(140, 1140, 520, 1140, P("#475569", a * kpn, stroke=3))
                self.pill(c, "u_new", 330, 1080, CYAN, kpn, a, w=200)
            kw = self.kk(t, "fix2", 3)
            if kw > 0.02:
                c.save()
                c.translate(780, 940)
                c.scale(0.55 * kw, 0.55 * kw)
                wiper(c, 0, 0, a, ang=-60 + 120 * ((t * 0.5) % 1.0))
                c.restore()
        elif ph == "break3":
            self._bgr(c, a)
            c.save()
            c.translate(330, 980)
            c.scale(0.6, 0.6)
            wiper(c, 0, 0, a, ang=20)
            c.restore()
            kpr = self.kk(t, "break3", 0)
            if kpr > 0.02:
                arrow(c, 330, 700, 330, 800, RL, a * kpr, w=8, head=22)
            ksf = self.kk(t, "break3", 1)
            if ksf > 0.02:
                for i in range(4):
                    ph_ = (t * 0.4 + i / 4.0) % 1.0
                    c.drawCircle(700 + 260 * ph_, 800 + 40 * math.sin(t * 2 + i), 40, P("#E2E8F0", 0.4 * ksf * a * (1 - ph_)))
            if self.kk(t, "break3", 2) > 0.02:
                self.q(c, t, self.at("break3", 2), 780, 1050, 110)
        elif ph == "fix3":
            self._bgr(c, a)
            kn = self.kk(t, "fix3", 0)
            # cut through the slit: wide chamber -> narrow slit -> fast blade
            c.drawRRect(rr(120, 700, 300, 260, 30), P("#334155", a))
            poly(c, [(420, 700), (600, 810), (600, 850), (420, 960)], "#334155", a)
            self.pill(c, "u_slit", 600, 1000, GOLD, kn, a, w=150)
            for i in range(4):
                ph_ = (t * 0.6 + i / 4.0) % 1.0
                c.drawCircle(160 + 240 * ph_, 760 + 50 * i, 10, P(CYAN, 0.7 * a))
            blade(c, 600, 1000, 830, a * max(kn, 0.2), t=t, k=max(kn, 0.2))
            kr = self.kk(t, "fix3", 1)
            car_side(c, 800, 1150, 0.7 * kr, a * kr)
            if kr > 0.02:
                for i in range(3):
                    c.drawLine(620 - 40 * i, 1080 + 20 * i, 680 - 40 * i, 1080 + 20 * i, P("#F8FAFC", 0.6 * a * kr, stroke=5))
            kh = self.kk(t, "fix3", 2)
            if kh > 0.02:
                add_glow(c, 1000, 830, 80, CYAN, 0.6 * a * kh)
        elif ph == "break4":
            self._bgr(c, a)
            jet_dryer(c, 540, 760, 0.9, a, slot_glow=0.6 + 0.4 * math.sin(t * 8))
            kw = self.kk(t, "break4", 0)
            if kw > 0.02:
                c.save()
                c.translate(860, 680)
                c.scale(kw, kw)
                poly(c, [(10, -60), (-30, 10), (0, 10), (-10, 60), (30, -10), (0, -10)], GOLD, a)
                c.restore()
            if self.kk(t, "break4", 1) > 0.02:
                self.xmark_at(c, 540, 1130, 40, self.kk(t, "break4", 1), a)
        elif ph == "fix4":
            self._bgr(c, a)
            klo, khi = self.kk(t, "fix4", 1), self.kk(t, "fix4", 2)
            kin = clamp(self.u(t, "fix4", 0, 1) - self.u(t, "fix4", 2, 2))
            jet_dryer(c, 540, 760, 1.0, a, slot_glow=klo * (1 - khi), sens_lo=klo * (1 - khi), sens_hi=khi, cut=True)
            hand_v(c, 540, 560 + 220 * kin, 0.75, a, t=t)
            self.pill(c, "u_lo", 210, 910, GL, klo, a, w=150)
            self.pill(c, "u_hi", 210, 770, RL, khi, a, w=150)
        elif ph == "cta":
            self._bgr(c, a)
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            c.save()
            c.translate(540, 920)
            c.scale(k, k)
            c.drawRRect(rr(-260, -40, 520, 60, 16), P("#0B0F19", a))
            c.drawRRect(rr(-130, -150, 260, 120, 30), P("#94A3B8", a))
            c.drawRect(R(-160, -170, 320, 24), P("#64748B", a))
            c.restore()
            kb = self.kk(t, "cta", 0)
            for i in range(3):
                ph_ = (t * 0.8 + i / 3.0) % 1.0
                c.drawCircle(480 + 60 * i, 760 - 100 * ph_, 14, P("#E2E8F0", 0.6 * kb * a * (1 - ph_)))
        elif ph == "stat":
            self._bgr(c, a)
            km = self.kk(t, "stat", 0)
            blade(c, 160, 920, 860, a * max(km, 0.3), t=t, k=max(km, 0.3))
            car_side(c, 540 + 300 * math.sin(t * 2.0) * 0, 1100, 0.8, a * self.kk(t, "stat", 1))
        elif ph == "tag":
            self._bgr(c, a)
            # simple legs in jeans, hands wiping on them
            c.drawRRect(rr(380, 760, 140, 440, 40), P("#1D4ED8", a))
            c.drawRRect(rr(560, 760, 140, 440, 40), P("#1D4ED8", a))
            c.drawRect(R(380, 740, 320, 60), P("#1E3A8A", a))
            kw = self.kk(t, "tag", 1)
            off = 40 * math.sin(t * 9) * kw
            hand_v(c, 330, 700 + off, 0.7, a, t=t)
            hand_v(c, 750, 700 - off, 0.7, a, t=t, flip=True)
            if kw > 0.02:
                c.drawOval(R(390, 900, 110, 50), P("#1E3A8A", 0.9 * a * kw))
                c.drawOval(R(580, 900, 110, 50), P("#1E3A8A", 0.9 * a * kw))
            jet_dryer(c, 900, 640, 0.35, a * self.kk(t, "tag", 0), slot_glow=1.0)


NAME = "handdryer"
EPISODE = HandDryer
