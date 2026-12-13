"""Episode 197 - the automatic door (STYLE v4, look 3).  A box above a shop door sends out radio waves (like a bat sends sounds) and
listens for the echo; walls echo too, so it reacts only to a CHANGE in the echo (someone walking); someone who stands still stops
changing the echo, so a second eye (active infrared) watches the doorway and keeps the door open; very slow walkers can be missed,
so many doors also keep a mat that feels weight (the first sliding automatic doors of 1954 opened with a mat).  A made-up shop,
no brand, no company, no person named, nothing about cameras or watching people.

Sources (checked Dec 13 2026): Wikipedia "Automatic door" ("A person can be detected by microwave pulses, infrared sensors, or
pressure-sensing pads."); ScienceABC "How do automatic sliding doors work" (a 10.5 GHz microwave beam from the header detects motion
only, a person standing still or walking very slowly may not be detected; active infrared watches changes in the reflected pattern;
control mats keep the doors from closing on someone; Heron of Alexandria's fire-driven temple doors in the first century AD;
mat-activated sliding doors patented in 1954).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from doorcloser import walker, flame
from shampoo import star4
from shelflabel import waves
from autofocus import cat, bat
from escalator import grandma

DX = 540          # door middle
TOP, FLOOR = 650.0, 1160.0


def shop_front(c, a, t, open_=0.0, glow=0.0, lit=1.0):
    """A shop front with a sliding glass door, its sensor box on top."""
    c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
    c.drawRect(R(50, FLOOR, 980, 40), P("#475569", a))
    c.drawRect(R(170, TOP - 20, 740, FLOOR - TOP + 20), P("#334155", a))
    c.drawRect(R(210, TOP + 20, 660, FLOOR - TOP - 20), lin_paint(0, TOP, 0, FLOOR, ["#FDE68A", "#FBBF24"], None, 0.55 * a * lit))
    for sg in (-1, 1):
        dx = DX + sg * (165 + 300 * clamp(open_))
        c.save()
        c.clipRect(R(190, TOP, 700, FLOOR - TOP))
        c.drawRect(R(dx - 160, TOP + 20, 320, FLOOR - TOP - 20), P("#BAE6FD", 0.45 * a))
        c.drawRect(R(dx - 160, TOP + 20, 320, FLOOR - TOP - 20), P("#E2E8F0", a, stroke=8))
        c.drawLine(dx - 120, TOP + 80, dx - 60, TOP + 20 + 140, P("#FFFFFF", 0.4 * a, stroke=6))
        c.restore()
    sensor_box(c, DX, TOP - 46, 1.0, a, glow=glow)


def sensor_box(c, x, y, s, a, glow=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.02:
        add_glow(c, 0, 10, 90, CYAN, 0.5 * a * glow)
    c.drawRRect(rr(-80, -26, 160, 52, 14), P("#0F172A", a))
    c.drawRRect(rr(-80, -26, 160, 52, 14), P("#94A3B8", a, stroke=4))
    c.drawCircle(-36, 6, 9, P(CYAN if glow > 0.3 else "#334155", a))
    c.drawCircle(36, 6, 9, P(RL if glow > 0.6 else "#334155", a))
    c.restore()


def cone(c, a, col=CYAN, k=1.0, t=0.0):
    """The radio beam: rings spreading down and out from the box."""
    if a * k <= 0.01:
        return
    waves(c, DX, TOP - 30, t, a * k, col=col, n=4, r0=40, gap=90, ang0=50, sweep=80)


def ir_curtain(c, a, k, t=0.0):
    if k <= 0.02:
        return
    for i in range(9):
        x = DX - 240 + 60 * i
        c.drawLine(DX, TOP - 20, x, FLOOR - 6, P("#F472B6", 0.25 * a * k, stroke=5))
        c.drawCircle(x, FLOOR - 6, 9 + 3 * math.sin(t * 6 + i), P("#F472B6", 0.6 * a * k))


def mat(c, a, k, press=0.0):
    if k <= 0.02:
        return
    c.drawRRect(rr(DX - 260, FLOOR - 14, 520 * k, 26, 10), P(mix("#475569", GOLD, press), a))
    c.drawRRect(rr(DX - 260, FLOOR - 14, 520 * k, 26, 10), P("#0B1220", 0.7 * a, stroke=3))


def echo_dot(c, x, y, a, k, col=GOLD, t=0.0):
    if k <= 0.02:
        return
    r = 26 + 10 * math.sin(t * 7)
    c.drawCircle(x, y, r * k, P(col, 0.85 * a))


class AutoDoor(Build4):
    BUILD_NO = 197
    SEED = 1970
    TITLE = {"en": "AUTOMATIC DOOR", "ar_sa": "الباب الأوتوماتيك"}
    COVER_T = ("closer", 0.55)
    ANCH = {"hook": ["DOOR", "OPEN", "REACH"], "break1": ["KNOW", "COMING"],
            "fix1": ["BOX", "RADIO", "BAT", "ECHO"], "break2": ["WALLS", "DAY"],
            "fix2": ["CHANGE", "NEVER", "WALKING", "OPENS"], "break3": ["STOP", "CHANGING", "FORGETS"],
            "fix3": ["SECOND", "INVISIBLE", "STANDS"], "break4": ["MISS", "SLOW", "CANE"],
            "fix4": ["MAT", "WEIGHT", "FIRST"], "cta": ["THERMOMETER", "FEVER"],
            "reveal": ["ECHO", "SECOND", "GUARDS"], "stat": ["THOUSAND", "ALEXANDRIA", "FIRE"],
            "tag": ["CAT", "IGNORES", "WAVING"]}
    KEYS = {"ar_sa": {
        ("hook", "DOOR"): "باب", ("hook", "OPEN"): "ينفتح", ("hook", "REACH"): "توصله",
        ("break1", "KNOW"): "يعرف", ("break1", "COMING"): "جاي",
        ("fix1", "BOX"): "الصندوق", ("fix1", "RADIO"): "راديو", ("fix1", "BAT"): "الخفاش", ("fix1", "ECHO"): "الصدي",
        ("break2", "WALLS"): "الجدران", ("break2", "DAY"): "اليوم",
        ("fix2", "CHANGE"): "التغيير", ("fix2", "NEVER"): "ثابت", ("fix2", "WALKING"): "يمشي", ("fix2", "OPENS"): "يفتح",
        ("break3", "STOP"): "وقفت", ("break3", "CHANGING"): "يثبت", ("break3", "FORGETS"): "ينساك",
        ("fix3", "SECOND"): "عين", ("fix3", "INVISIBLE"): "نشوفه", ("fix3", "STANDS"): "واقف",
        ("break4", "MISS"): "تنتبه", ("break4", "SLOW"): "بطيء", ("break4", "CANE"): "عصاها",
        ("fix4", "MAT"): "دعاسه", ("fix4", "WEIGHT"): "بوزنك", ("fix4", "FIRST"): "اول",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "THERMOMETER"): "ميزان", ("cta", "FEVER"): "السخونه",
        ("reveal", "ECHO"): "صداك", ("reveal", "SECOND"): "العين", ("reveal", "GUARDS"): "تحرس",
        ("stat", "THOUSAND"): "الفين", ("stat", "ALEXANDRIA"): "الاسكندريه", ("stat", "FIRE"): "النار",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "CAT"): "للقطوه", ("tag", "IGNORES"): "ويطنشك", ("tag", "WAVING"): "تاشر"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 2)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 2)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 1)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["DOOR", "OPEN", "REACH", "KNOW", "COMING", "BOX", "RADIO", "BAT", "ECHO", "WALLS", "CHANGE", "WALKING",
                   "STOP", "FORGETS", "SECOND", "EYE", "INVISIBLE", "STANDS", "MISS", "SLOW", "CANE", "MAT", "WEIGHT", "1954",
                   "FOLLOW", "THERMOMETER", "FEVER", "THOUSAND", "ALEXANDRIA", "FIRE", "CONGRATS", "YOURSELF", "CAT", "WAVING"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["باب", "ينفتح", "الصندوق", "راديو", "الخفاش", "الصدى", "الجدران",
                                                    "التغيير", "يمشي", "ينساك", "عين", "واقف", "بطيء", "عصاها", "دعاسة",
                                                    "بوزنك", "تابعنا", "ميزان", "الإسكندرية", "النار", "ومبروك", "بنفسك",
                                                    "للقطوة"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the thermometer that never touches you"),
                   "stat": [("2,000 YEARS", "AGO: DOORS OPENED BY FIRE"), ("1954", "FIRST SLIDING DOOR THAT OPENED ALONE")],
                   "L": {"name": "AUTOMATIC DOOR", "hookc": "IT OPENS BEFORE YOU ARRIVE", "c_b1": "HOW DOES IT KNOW?",
                         "c_f1": "A RADIO BOX ABOVE THE DOOR", "c_f1b": "IT LISTENS FOR THE ECHO",
                         "c_b2": "WALLS ECHO TOO", "c_f2": "IT WATCHES FOR A CHANGE", "c_f2b": "WALKING = THE ECHO CHANGES",
                         "c_b3": "STAND STILL = FORGOTTEN", "c_f3": "A SECOND, INVISIBLE EYE", "c_f3b": "OPEN WHILE YOU STAND THERE",
                         "c_b4": "TOO SLOW TO NOTICE", "c_f4": "A MAT THAT FEELS WEIGHT", "c_f4b": "THE 1954 DOORS USED ONE",
                         "rv1": "YOUR ECHO CHANGES", "rv2": "A SECOND EYE CHECKS",
                         "tag1": "A CAT WALKS PAST: OPEN", "tag2": "YOU STAND AND WAVE: NOTHING", "u_echo": "ECHO",
                         "u_same": "SAME ECHO", "u_change": "CHANGED", "u_ir": "INFRARED", "u_mat": "MAT", "u_kg": "WEIGHT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: ميزان الحرارة اللي ما يلمسك"),
                      "stat": [("2000 سنة", "أبواب تنفتح بحرارة النار"), ("1954", "أول باب سحب ينفتح لحاله")],
                      "L": {"name": "الباب الأوتوماتيك", "hookc": "ينفتح قبل ما توصل", "c_b1": "كيف يعرف؟",
                            "c_f1": "صندوق راديو فوق الباب", "c_f1b": "يسمع الصدى",
                            "c_b2": "الجدران لها صدى", "c_f2": "يدور التغيير", "c_f2b": "تمشي = الصدى يتغير",
                            "c_b3": "وقفت = نساك", "c_f3": "عين ثانية ما تنشاف", "c_f3b": "مفتوح طول ما أنت واقف",
                            "c_b4": "بطيء مرة؟", "c_f4": "دعاسة تحس بالوزن", "c_f4b": "أبواب 1954 كانت كذا",
                            "rv1": "صداك يتغير", "rv2": "والعين الثانية تتأكد",
                            "tag1": "قطوة تمر: ينفتح", "tag2": "أنت تأشر: ولا شي", "u_echo": "صدى",
                            "u_same": "نفس الصدى", "u_change": "تغير", "u_ir": "أشعة", "u_mat": "دعاسة", "u_kg": "وزن"}}}

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            wk = self.u(t, "hook", 0, 2, 0.8)
            shop_front(c, a, t, open_=self.u(t, "hook", 1, 2, 0.5), glow=self.kk(t, "hook", 1))
            walker(c, 960 - 330 * wk, FLOOR, 1.15, a, t=t, walk=1.0 - 0.6 * wk, face=-1, shirt="#F472B6")
        elif ph == "closer":
            shop_front(c, a, t, open_=0.75 + 0.1 * math.sin(t * 2), glow=1.0)
            cone(c, a, t=t)
            ir_curtain(c, a, 0.7, t)
            walker(c, DX, FLOOR, 1.15, a, t=t, walk=0.6, face=-1, shirt="#F472B6")
            for dx, dy, ss_, p_ in ((-400, -230, 0.9, 0.0), (400, -220, 0.8, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            shop_front(c, a, t, open_=0.8, glow=1.0)
            cone(c, a, k=self.kk(t, "reveal", 0), t=t)
            ir_curtain(c, a, self.kk(t, "reveal", 1), t)
            walker(c, DX - 60, FLOOR, 1.15, a, t=t, walk=0.5, face=-1, shirt="#F472B6")
            self.pill(c, "u_change", 830, 760, GL, self.kk(t, "reveal", 0), a, w=200)
        elif ph == "break1":
            shop_front(c, a, t, open_=0.0)
            walker(c, 900, FLOOR, 1.15, a, t=t, walk=0.6, face=-1, shirt="#F472B6")
            if self.kk(t, "break1", 0) > 0.02:
                self.q(c, t, self.at("break1", 0), DX, TOP - 120 + 60, 120)
        elif ph == "fix1":
            shop_front(c, a, t, open_=0.0, glow=self.kk(t, "fix1", 0))
            cone(c, a, k=self.kk(t, "fix1", 1), t=t)
            bat(c, 220, 760, 0.9 * self.kk(t, "fix1", 2), a, t=t)
            ke = self.kk(t, "fix1", 3)
            walker(c, 850, FLOOR, 1.15, a, t=t, walk=0.0, face=-1, shirt="#F472B6")
            if ke > 0.02:
                arrow(c, 800, 900, 620, 640, GOLD, a * ke, w=7, head=20)
                self.pill(c, "u_echo", 860, 760, GOLD, ke, a, w=160)
        elif ph == "break2":
            shop_front(c, a, t, open_=0.0, glow=0.6)
            cone(c, a, t=t)
            kw = self.kk(t, "break2", 0)
            for x in (230, 850):
                echo_dot(c, x, 900, a, kw, col=WARN, t=t)
                arrow(c, x, 880, DX + (x - DX) * 0.2, TOP, WARN, a * kw * 0.8, w=5, head=16)
            if self.kk(t, "break2", 1) > 0.02:
                self.q(c, t, self.at("break2", 1), DX, 960, 120)
        elif ph == "fix2":
            wk = self.u(t, "fix2", 2, 3, 0.8)
            shop_front(c, a, t, open_=self.kk(t, "fix2", 3), glow=1.0)
            cone(c, a, t=t)
            kn = self.kk(t, "fix2", 1)
            self.pill(c, "u_same", 230, 780, "#94A3B8", kn, a, w=220)
            walker(c, 960 - 300 * wk, FLOOR, 1.15, a, t=t, walk=self.kk(t, "fix2", 2), face=-1, shirt="#F472B6")
            self.pill(c, "u_change", 860, 780, GL, self.kk(t, "fix2", 2), a, w=200)
        elif ph == "break3":
            shop_front(c, a, t, open_=1.0 - 0.6 * self.kk(t, "break3", 2), glow=0.3)
            walker(c, DX, FLOOR, 1.15, a, t=t, walk=0.0, face=-1, shirt="#F472B6", shock=self.kk(t, "break3", 2))
            if self.kk(t, "break3", 1) > 0.02:
                self.pill(c, "u_same", 840, 780, WARN, self.kk(t, "break3", 1), a, w=220)
        elif ph == "fix3":
            shop_front(c, a, t, open_=0.85, glow=1.0)
            ir_curtain(c, a, self.kk(t, "fix3", 1), t)
            walker(c, DX, FLOOR, 1.15, a, t=t, walk=0.0, face=-1, shirt="#F472B6")
            self.pill(c, "u_ir", 860, 780, PINK, self.kk(t, "fix3", 0), a, w=200)
            self.tick_at(c, 230, 800, 44, self.kk(t, "fix3", 2), a)
        elif ph == "break4":
            shop_front(c, a, t, open_=0.0, glow=0.2)
            gw = self.u(t, "break4", 0, 2, 1.0)
            grandma(c, 900 - 140 * gw, FLOOR, 340, t, a=a)
            if self.kk(t, "break4", 0) > 0.02:
                self.q(c, t, self.at("break4", 0), DX, 820, 110)
        elif ph == "fix4":
            press = self.kk(t, "fix4", 1)
            shop_front(c, a, t, open_=press, glow=press)
            mat(c, a, self.kk(t, "fix4", 0), press=press)
            grandma(c, DX + 160, FLOOR - 6, 340, t, a=a)
            self.pill(c, "u_kg", 230, 800, GOLD, press, a, w=170)
            if self.kk(t, "fix4", 2) > 0.02:
                text(c, "1954", 230, 920, 70, "#F8FAFC", "Poppins-Black", a=a * self.kk(t, "fix4", 2))
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            c.save()
            c.translate(540, 900)
            c.scale(k, k)
            c.rotate(-15)
            c.drawRRect(rr(-70, -150, 140, 230, 40), P("#E2E8F0", a))
            c.drawRRect(rr(-55, -130, 110, 70, 12), P("#0F172A", a))
            text(c, "37.0", 0, -82, 44, GL, "Poppins-Black", a=a)
            c.drawRRect(rr(-35, 60, 70, 180, 24), P("#CBD5E1", a))
            c.restore()
        elif ph == "stat":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            kf = self.kk(t, "stat", 2)
            c.drawRect(R(380, 760, 320, 380), P("#B45309", a))
            c.drawRect(R(380, 760, 320, 380), P("#78350F", a, stroke=8))
            c.drawLine(540, 760, 540, 1140, P("#78350F", a, stroke=6))
            if kf > 0.02:
                flame(c, 540, 1180, 0.9 * kf, a, t=t)
        elif ph == "tag":
            ko = self.kk(t, "tag", 0)
            shop_front(c, a, t, open_=ko * (1.0 - self.kk(t, "tag", 1)), glow=ko)
            cat(c, 380 + 220 * self.u(t, "tag", 0, 0, 1.0), FLOOR, 0.6, a, face=1, t=t)
            kw = self.kk(t, "tag", 2)
            walker(c, 880, FLOOR, 1.15, a, t=t, walk=0.0, face=-1, shirt="#F472B6", shock=kw * (0.5 + 0.5 * math.sin(t * 8)))


NAME = "autodoor"
EPISODE = AutoDoor
