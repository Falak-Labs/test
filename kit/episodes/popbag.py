"""Episode 192 - the microwave popcorn bag (STYLE v4, look 3).  A flat paper bag goes into the microwave and puffs up like a balloon:
each kernel is a tiny pressure pot (a hard shell sealing a little water); microwaves heat unevenly, so a kernel in a cold spot never pops;
so the paper hides a thin metal film (a susceptor) that soaks up microwaves and gets hot like a pan; a hot patch only helps the kernels
touching it, so the bag goes in folded with the kernels and oil packed flat on it; the steam bursts the shell and blows the bag up.
Popped corn scorches above about 150 C.  A plain bag, no brand, no company, no person, nothing about eating the bag.

Sources (checked Dec 11 2026): Wikipedia "Microwave popcorn" (a susceptor, usually a metalized film laminated onto the paper, "absorbs
microwaves and concentrates heat"; "The bag is typically partially folded when it is placed in a microwave"; it inflates from steam;
scorching when "popped kernels are heated above 300 F (150 C)").  Build 123 (popcorn.py) covers why a kernel pops.
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, popbag, micro_box, phone_batt, CYAN, GOLD, PINK, GL, RL
from popcorn import kernel, popped
from doorcloser import walker
from shampoo import star4


def kitchen(c, a, counter_y=1100.0):
    c.drawRect(R(50, 560, 980, counter_y - 560), lin_paint(0, 560, 0, counter_y, ["#3B2F2A", "#1C1512"], None, a))
    for i in range(6):
        c.drawLine(50, 600 + 90 * i, 1030, 600 + 90 * i, P("#4A3B33", 0.4 * a, stroke=3))
    c.drawRect(R(50, counter_y, 980, 1200 - counter_y), lin_paint(0, counter_y, 0, 1200, ["#A8A29E", "#57534E"], None, a))


def oven_with_bag(c, x, y, s, a, t, puff=0.0, pops=0.0, on=1.0):
    micro_box(c, x, y, s, a, on=on, t=t, door_a=0.35)
    bx = x - 60 * s
    popbag(c, bx, y + 40 * s - 40 * s * puff, 0.75 * s, a, puff=puff, t=t)
    if pops > 0.02:
        for i in range(6):
            ph = (t * 1.7 + i * 0.37) % 1.0
            px = bx - 130 * s + 52 * s * i
            py = y - 60 * s - 50 * s * ph
            popped(c, px, py, 16 * s, rot=i, a=a * pops * (1 - ph), seed=i)


def wave(c, x0, y0, x1, y1, t, a, col="#A78BFA", amp=12.0):
    n = 40
    pth = skia.Path()
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    for i in range(n + 1):
        u = i / float(n)
        off = amp * math.sin(u * L / 30.0 - t * 10)
        px = x0 + (x1 - x0) * u - off * math.sin(ang)
        py = y0 + (y1 - y0) * u + off * math.cos(ang)
        if i == 0:
            pth.moveTo(px, py)
        else:
            pth.lineTo(px, py)
    c.drawPath(pth, P(col, a, stroke=5))


class PopBag(Build4):
    BUILD_NO = 192
    SEED = 1920
    TITLE = {"en": "POPCORN BAG", "ar_sa": "كيس الفشار"}
    ANCH = {"hook": ["FLAT", "MICROWAVE", "BALLOON"], "break1": ["PAPER", "PAN", "STOVE"], "fix1": ["KERNEL", "PRESSURE", "SHELL", "WATER"],
            "break2": ["UNEVENLY", "COLD", "NEVER"], "fix2": ["METAL", "SUSCEPTOR", "SOAKS", "HOT"], "break3": ["PATCH", "TOUCHING"],
            "fix3": ["FOLDED", "OIL", "FLAT"], "break4": ["STEAM", "NOWHERE"], "fix4": ["BURSTS", "PUFFS", "BAG"],
            "cta": ["BATTERY", "PHONE"], "reveal": ["PAN", "FILM", "KERNELS"], "stat": ["LONG", "BURNS", "DEGREES"],
            "tag": ["MICROWAVE", "COUNTING", "POPS"]}
    KEYS = {"ar_sa": {
        ("hook", "FLAT"): "مسطح", ("hook", "MICROWAVE"): "المايكرويف", ("hook", "BALLOON"): "البالونه",
        ("break1", "PAPER"): "ورق", ("break1", "PAN"): "مقلاه", ("break1", "STOVE"): "نار",
        ("fix1", "KERNEL"): "ذره", ("fix1", "PRESSURE"): "ضغط", ("fix1", "SHELL"): "قشره", ("fix1", "WATER"): "مويه",
        ("break2", "UNEVENLY"): "بالتساوي", ("break2", "COLD"): "بارد", ("break2", "NEVER"): "تفقع",
        ("fix2", "METAL"): "معدن", ("fix2", "SUSCEPTOR"): "رقيقه", ("fix2", "SOAKS"): "تشرب", ("fix2", "HOT"): "تحمي",
        ("break3", "PATCH"): "الحاره", ("break3", "TOUCHING"): "لامستها",
        ("fix3", "FOLDED"): "مطوي", ("fix3", "OIL"): "والزيت", ("fix3", "FLAT"): "ينرصون",
        ("break4", "STEAM"): "البخار", ("break4", "NOWHERE"): "طريق",
        ("fix4", "BURSTS"): "تنفجر", ("fix4", "PUFFS"): "ينتفخ", ("fix4", "BAG"): "الكيس",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BATTERY"): "البطاريه", ("cta", "PHONE"): "جوالك",
        ("reveal", "PAN"): "مقلاه", ("reveal", "FILM"): "الطبقه", ("reveal", "KERNELS"): "والحبوب",
        ("stat", "LONG"): "طولت", ("stat", "BURNS"): "يحترق", ("stat", "DEGREES"): "درجه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "MICROWAVE"): "المايكرويف", ("tag", "COUNTING"): "يعد", ("tag", "POPS"): "الفقعات"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 2)], "break3": [("c_b3", None)], "fix3": [("c_f3", None)], "break4": [("c_b4", None)],
           "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 1)], "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["FLAT", "PAPER", "MICROWAVE", "BALLOON", "PAN", "STOVE", "KERNEL", "PRESSURE", "SHELL", "WATER", "UNEVENLY", "COLD",
                   "NEVER", "METAL", "FILM", "SUSCEPTOR", "HOT", "PATCH", "TOUCHING", "FOLDED", "OIL", "STEAM", "BURSTS", "PUFFS",
                   "FOLLOW", "BATTERY", "BURNS", "CELSIUS", "CONGRATS", "YOURSELF", "COUNTING", "POPS"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["مسطح", "المايكرويف", "البالونة", "مقلاة", "نار", "ذرة", "ضغط", "قشرة", "موية",
                                                    "بارد", "معدن", "رقيقة", "وتحمى", "الحارة", "مطوي", "والزيت", "البخار",
                                                    "تنفجر", "ينتفخ", "تابعنا", "البطارية", "يحترق", "درجة", "ومبروك", "بنفسك",
                                                    "الفقعات"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the battery percentage on your phone"),
                   "stat": [("150°C", "POPPED CORN BURNS"), ("1 FILM", "DOES THE COOKING")],
                   "L": {"name": "POPCORN BAG", "hookc": "A FLAT BAG BECOMES A BALLOON", "c_b1": "NO PAN, NO STOVE?",
                         "c_f1": "EACH KERNEL IS A TINY PRESSURE POT", "c_b2": "A COLD SPOT NEVER POPS",
                         "c_f2": "A THIN METAL FILM IN THE PAPER", "c_f2b": "IT GETS HOT LIKE A PAN", "c_b3": "IT ONLY HEATS WHAT TOUCHES IT",
                         "c_f3": "FOLDED: KERNELS AND OIL ON THE HOT PATCH", "c_b4": "THE STEAM HAS NOWHERE TO GO",
                         "c_f4": "THE SHELL BURSTS", "c_f4b": "THE STEAM BLOWS THE BAG UP", "rv1": "A TINY PAN INSIDE THE PAPER",
                         "rv2": "THE FILM HEATS THE OIL", "tag1": "EVERYONE AT THE MICROWAVE", "tag2": "COUNTING THE GAPS",
                         "u_shell": "SHELL", "u_water": "WATER", "u_hot": "HOT", "u_cold": "COLD", "u_film": "METAL FILM",
                         "u_oil": "OIL", "u_kern": "KERNELS", "u_steam": "STEAM", "u_pan": "PAN", "u_stove": "STOVE",
                         "u_150": "150°C", "u_1": "1", "u_2": "2", "u_3": "3"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: نسبة البطارية في جوالك"),
                      "stat": [("١٥٠ درجة", "الفشار يحترق"), ("طبقة وحدة", "هي اللي تطبخ")],
                      "L": {"name": "كيس الفشار", "hookc": "كيس مسطح يصير بالونة", "c_b1": "بدون مقلاة ولا نار؟",
                            "c_f1": "كل حبة قدر ضغط صغير", "c_b2": "المكان البارد ما يفقع",
                            "c_f2": "طبقة معدن رقيقة في الورق", "c_f2b": "تحمى زي المقلاة", "c_b3": "تسخن بس اللي لامسها",
                            "c_f3": "مطوي: الحبوب والزيت على الطبقة", "c_b4": "البخار ما له طريق",
                            "c_f4": "القشرة تنفجر", "c_f4b": "البخار ينفخ الكيس", "rv1": "مقلاة صغيرة داخل الورق",
                            "rv2": "الطبقة تسخن الزيت", "tag1": "الكل عند المايكرويف", "tag2": "يعد الوقت بين الفقعات",
                            "u_shell": "قشرة", "u_water": "موية", "u_hot": "حار", "u_cold": "بارد", "u_film": "طبقة معدن",
                            "u_oil": "زيت", "u_kern": "حبوب", "u_steam": "بخار", "u_pan": "مقلاة", "u_stove": "نار",
                            "u_150": "١٥٠ درجة", "u_1": "١", "u_2": "٢", "u_3": "٣"}}}

    def pic(self, c, t, ph, a):
        T, s = self.T, self.tl.s
        if ph in ("hook", "closer"):
            kitchen(c, a)
            if ph == "hook":
                puff = self.u(t, "hook", 1, 2, 0.8)
                k = clamp(e_back(prog(t, 0.0, 0.6)))
                oven_with_bag(c, 540, 860, 1.5 * k, a, t, puff=puff, pops=0.0)
            else:
                oven_with_bag(c, 540, 860, 1.5, a, t, puff=1.0, pops=1.0)
                for dx, dy, ss_, p_ in ((-420, -250, 1.0, 0.0), (420, -260, 0.8, 1.7)):
                    star4(c, 540 + dx, 880 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            kitchen(c, a)
            popbag(c, 540, 880, 1.9, a, puff=0.15, film=1.0, glow=0.6 + 0.4 * math.sin(t * 3) ** 2, kernels=1.0, t=t)
            self.pill(c, "u_film", 540, 680, "#FDBA74", self.kk(t, "reveal", 1), a, w=240)
            self.pill(c, "u_oil", 260, 1080, "#FDE68A", self.kk(t, "reveal", 1), a, w=150)
            self.pill(c, "u_kern", 820, 1080, "#FDE68A", self.kk(t, "reveal", 2), a, w=170)
        elif ph == "break1":
            kitchen(c, a)
            c.drawOval(R(340, 960, 400, 110), P("#F8FAFC", a))
            c.drawOval(R(340, 960, 400, 110), P("#94A3B8", a, stroke=4))
            for i in range(9):
                kernel(c, 420 + 30 * i, 1000 + 8 * math.sin(i * 1.7), 14, rot=i * 0.5, a=a)
            kp = self.kk(t, "break1", 1)
            if kp > 0.02:
                c.drawOval(R(150, 690, 200, 90), P("#1F2937", a * kp))
                c.drawLine(330, 735, 430, 720, P("#1F2937", a * kp, stroke=16))
                self.xmark_at(c, 250, 735, 50, kp, a)
            ks = self.kk(t, "break1", 2)
            if ks > 0.02:
                fl = skia.Path()
                fl.moveTo(830, 800)
                fl.cubicTo(760, 760, 800, 690, 830, 640)
                fl.cubicTo(860, 690, 900, 760, 830, 800)
                c.drawPath(fl, P("#FB923C", a * ks))
                self.xmark_at(c, 830, 730, 50, ks, a)
            if ks > 0.02:
                self.q(c, t, self.at("break1", 2), 540, 860, 130)
        elif ph == "fix1":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            k = clamp(e_back(prog(t, s("fix1"), s("fix1") + 0.5)))
            kernel(c, 540, 860, 190 * max(k, 0.01), a=a, cut=self.kk(t, "fix1", 1), water=self.kk(t, "fix1", 3), thick=self.kk(t, "fix1", 2))
            self.pill(c, "u_shell", 260, 700, "#FDE68A", self.kk(t, "fix1", 2), a, w=160)
            self.pill(c, "u_water", 820, 1060, CYAN, self.kk(t, "fix1", 3), a, w=160)
        elif ph == "break2":
            c.drawRect(R(50, 560, 980, 640), P("#111827", a))
            for (x, y, r, col) in ((300, 760, 170, "#EF4444"), (780, 1010, 180, "#EF4444"), (760, 720, 150, "#3B82F6"), (300, 1040, 150, "#3B82F6")):
                c.drawCircle(x, y, r, rad_paint(x, y, r, [(col, 0.75), (col, 0.0)], [0.0, 1.0], a=a))
            wave(c, 60, 640, 1020, 640, t, 0.6 * a)
            wave(c, 60, 1160, 1020, 1160, t, 0.6 * a)
            for i, (x, y) in enumerate(((300, 760), (780, 1010))):
                popped(c, x, y, 40, rot=i, a=a, seed=i)
            kc = self.kk(t, "break2", 1)
            kernel(c, 760, 720, 36, a=a)
            kernel(c, 300, 1040, 36, a=a)
            self.pill(c, "u_cold", 760, 640, CYAN, kc, a, w=150)
            self.xmark_at(c, 840, 760, 36, self.kk(t, "break2", 2), a)
        elif ph == "fix2":
            kitchen(c, a)
            km = self.kk(t, "fix2", 0)
            gl = self.u(t, "fix2", 2, 3, 0.8)
            popbag(c, 540, 900, 1.9, a, puff=0.0, film=km, glow=gl, t=t)
            if self.kk(t, "fix2", 2) > 0.02:
                for i in range(4):
                    wave(c, 120 + 260 * i, 620, 400 + 60 * i, 860, t + i, a * self.kk(t, "fix2", 2))
            self.pill(c, "u_film", 540, 1100, "#FDBA74", self.kk(t, "fix2", 1), a, w=240)
            self.pill(c, "u_hot", 860, 700, ORG, self.kk(t, "fix2", 3), a, w=130)
        elif ph == "break3":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            c.drawRRect(rr(330, 820, 420, 120, 18), P("#FB923C", a))
            add_glow(c, 540, 880, 260, "#FB923C", 0.5 * a)
            kt = self.kk(t, "break3", 1)
            for i in range(4):
                kernel(c, 390 + 100 * i, 800, 30, a=a, swell=kt)
            for i, (x, y) in enumerate(((160, 660), (900, 650), (170, 1110), (880, 1120), (540, 1130))):
                kernel(c, x, y, 30, rot=i, a=a)
                c.drawCircle(x, y, 52, P(CYAN, 0.6 * a * kt, stroke=4))
            self.pill(c, "u_hot", 540, 1010, ORG, self.kk(t, "break3", 0), a, w=130)
        elif ph == "fix3":
            kitchen(c, a)
            kf = self.u(t, "fix3", 0, 2, 0.6)
            popbag(c, 540, 880, 1.9, a, puff=0.0, film=1.0, glow=0.8, kernels=self.kk(t, "fix3", 1), t=t)
            if kf < 0.98:
                for sg in (-1, 1):
                    arrow(c, 540 + sg * 420, 760, 540 + sg * (420 - 200 * (1 - kf)), 760, GOLD, a * (1 - kf), w=8, head=22)
            self.pill(c, "u_oil", 260, 1080, "#FDE68A", self.kk(t, "fix3", 1), a, w=140)
            self.pill(c, "u_kern", 820, 1080, "#FDE68A", self.kk(t, "fix3", 2), a, w=170)
        elif ph == "break4":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            st = self.u(t, "break4", 0, 1, 0.8)
            kernel(c, 540, 860, 190, a=a, cut=1.0, steam=max(st, 0.2), swell=st, thick=1.0, t=t)
            self.pill(c, "u_steam", 840, 680, "#E2E8F0", self.kk(t, "break4", 0), a, w=160)
            if self.kk(t, "break4", 1) > 0.02:
                self.q(c, t, self.at("break4", 1), 860, 1080, 120)
        elif ph == "fix4":
            kitchen(c, a)
            kb = self.kk(t, "fix4", 0, 0.3)
            if kb < 0.9:
                kernel(c, 330, 860, 120, a=a * (1 - kb), crack=1.0, swell=1.0, cut=0.0)
            if kb > 0.02:
                popped(c, 330, 840, 170 * self.kk(t, "fix4", 1), a=a * kb, seed=3)
                for j in range(6):
                    an = j * 1.05
                    c.drawLine(330 + 120 * math.cos(an), 840 + 120 * math.sin(an), 330 + 190 * kb * math.cos(an),
                               840 + 190 * kb * math.sin(an), P(GOLD, a * kb * (1 - self.kk(t, "fix4", 2)), stroke=6))
            puff = self.u(t, "fix4", 1, 2, 0.8)
            popbag(c, 780, 900, 0.9, a, puff=puff, t=t)
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E1B4B", "#0F172A"], None, a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            lv = 0.95 - 0.5 * clamp(prog(t, s("cta") + 0.5, self.tl.e("cta")))
            phone_batt(c, 540, 880, 1.2 * max(k, 0.01), a, level=lv, t=t)
        elif ph == "stat":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            ch = self.u(t, "stat", 0, 1, 1.0)
            for i in range(7):
                x = 180 + 110 * i
                popped(c, x, 1020 + 20 * math.sin(i), 46, rot=i, a=a, seed=i)
                if ch > 0.02:
                    c.drawCircle(x, 1020 + 20 * math.sin(i), 46, P("#1F1A17", 0.75 * a * ch * (0.4 + 0.6 * ((i * 37) % 10) / 10.0)))
            c.drawRRect(rr(880, 620, 60, 360, 30), P("#F8FAFC", a))
            c.drawRRect(rr(880, 620, 60, 360, 30), P(INK9, a, stroke=4))
            lvl = 0.3 + 0.6 * ch
            c.drawRRect(rr(896, 960 - 320 * lvl, 28, 320 * lvl + 10, 14), P(RL, a))
            c.drawCircle(910, 990, 44, P(RL, a))
            self.pill(c, "u_150", 740, 700, RL, self.kk(t, "stat", 2), a, w=180)
        elif ph == "tag":
            kitchen(c, a)
            oven_with_bag(c, 620, 860, 1.05, a, t, puff=1.0, pops=1.0)
            walker(c, 180, 1100, 1.15, a, t=t, face=1, shirt="#F472B6")
            kc = self.kk(t, "tag", 1)
            for i, key in enumerate(("u_1", "u_2", "u_3")):
                ki = clamp(kc * 3 - i)
                if ki > 0.02:
                    self.say(c, key, 300 + 70 * i, 680 - 20 * i, 64, GOLD, a=a * ki)


NAME = "popbag"
EPISODE = PopBag
