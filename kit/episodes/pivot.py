"""Episode 190 - the center pivot (STYLE v4, look 3).  From space the Saudi desert is covered in perfect green circles: water is pumped
up from deep under the desert (trapped since the last Ice Age); carrying it by hand would take forever, so one long pipe on wheeled towers
carries sprinklers; a pipe driving in a straight line runs off the field, so one end is pinned to the well and the pipe swings round it
like a clock hand, which is why every field is a circle; the outer tower travels much farther, so the outside wheels set the pace and each
inner tower moves only when its joint starts to bend.  A circle about a kilometre wide, one turn can take most of a day; the old water does
not refill.  Made-up pictures only: no farm, company, person or brand.

Sources (checked Dec 11 2026): Wikipedia "Center-pivot irrigation" (wheeled towers; "The outside set of wheels sets the pace for the
rotation"; angle sensors keep the segments aligned; 14 to 21 hours for one rotation of a 400 m system; about 50 ha); NASA SVS "Pivot
Irrigation in Saudi Arabia" (fields about one kilometer across; fossil water "trapped during the last Ice Age"; a few centimeters of rain a
year; about 50 years of economical pumping).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, mixer_truck, CYAN, GOLD, PINK, GL, RL, SAND
from doorcloser import walker
from shampoo import star4

CX, CY_ = 540.0, 880.0


def sand_bg(c, a=1.0, t=0.0):
    c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, list(SAND), None, a))
    for i in range(7):
        y = 600 + 90 * i
        pth = skia.Path()
        pth.moveTo(40, y)
        for k in range(1, 9):
            pth.quadTo(40 + 125 * k - 62, y + 18 * math.sin(i + k), 40 + 125 * k, y)
        c.drawPath(pth, P("#B9874E", 0.25 * a, stroke=4))


def field(c, x, y, r, a=1.0, ang=0.0, sweep=1.0, towers=4, spray=0.0, t=0.0, coin=0.0):
    """A green field seen from above with its turning pipe: sweep 0..1 = how much of the circle is green yet (from ang back)."""
    if a <= 0.01 or r <= 1:
        return
    if sweep >= 0.999:
        c.drawCircle(x, y, r, P("#22C55E", 0.95 * a))
        for k in range(1, 4):
            c.drawCircle(x, y, r * k / 4.0, P("#15803D", 0.35 * a, stroke=3))
    elif sweep > 0.002:
        pth = skia.Path()
        pth.moveTo(x, y)
        pth.arcTo(R(x - r, y - r, 2 * r, 2 * r), math.degrees(ang) - 360 * sweep, 360 * sweep, False)
        pth.close()
        c.drawPath(pth, P("#22C55E", 0.95 * a))
    c.drawCircle(x, y, r, P("#14532D", 0.8 * a, stroke=max(2.0, r * 0.025)))
    if coin > 0.01:
        c.drawCircle(x, y, r * 0.86, P("#BBF7D0", 0.6 * a * coin, stroke=max(3.0, r * 0.05)))
        c.drawCircle(x - r * 0.35, y - r * 0.35, r * 0.16, P("#FFFFFF", 0.35 * a * coin))
    ex, ey = x + r * math.cos(ang), y + r * math.sin(ang)
    c.drawLine(x, y, ex, ey, P("#F1F5F9", a, stroke=max(3.0, r * 0.045)))
    for i in range(1, towers + 1):
        u = i / float(towers)
        tx_, ty_ = x + r * u * math.cos(ang), y + r * u * math.sin(ang)
        c.drawCircle(tx_, ty_, max(3.0, r * 0.04), P("#475569", a))
        if spray > 0.01:
            c.drawCircle(tx_, ty_, r * 0.09, P("#7DD3FC", 0.35 * a * spray))
    c.drawCircle(x, y, max(4.0, r * 0.06), P("#F8FAFC", a))


def tower_side(c, x, y, h, a=1.0, wheel=0.0, glow=0.0):
    """A wheeled A-frame tower seen from the side, (x, y) = the ground between its wheels, h tall."""
    c.drawLine(x - 0.32 * h, y - 22, x, y - h, P("#94A3B8", a, stroke=9))
    c.drawLine(x + 0.32 * h, y - 22, x, y - h, P("#94A3B8", a, stroke=9))
    c.drawLine(x - 0.2 * h, y - 0.45 * h, x + 0.2 * h, y - 0.45 * h, P("#64748B", a, stroke=6))
    for wx in (x - 0.32 * h, x + 0.32 * h):
        c.drawCircle(wx, y - 22, 22, P("#0B0F1A", a))
        c.drawCircle(wx, y - 22, 9, P(mix("#94A3B8", GL, glow), a))
        c.drawLine(wx, y - 22, wx + 18 * math.cos(wheel), y - 22 + 18 * math.sin(wheel), P("#CBD5E1", a, stroke=3))


def pipe_side(c, x0, x1, y, a=1.0, t=0.0, spray=1.0, ground=1080.0):
    c.drawLine(x0, y, x1, y, P("#E2E8F0", a, stroke=14))
    n = int((x1 - x0) / 60)
    for i in range(n):
        xx = x0 + 30 + 60 * i
        c.drawLine(xx, y + 6, xx + 30, y + 40, P("#94A3B8", 0.8 * a, stroke=4))
        c.drawLine(xx + 30, y + 40, xx + 60, y + 6, P("#94A3B8", 0.8 * a, stroke=4))
        if spray > 0.01:
            for j in range(3):
                fy = y + 50 + ((t * 300 + 37 * i + 90 * j) % (ground - y - 60))
                c.drawCircle(xx + 30 + 8 * math.sin(i + j), fy, 5, P("#7DD3FC", 0.8 * a * spray))


def well_section(c, a, t, rise=1.0, level=1.0, pump=1.0, surface=760.0):
    """The desert cut open: sand layers, an old-water layer at the bottom, a well pipe and a pump at the top."""
    c.drawRect(R(50, 560, 980, surface - 560), lin_paint(0, 560, 0, surface, ["#60A5FA", "#BFDBFE"], None, a))
    c.drawRect(R(50, surface, 980, 1200 - surface), lin_paint(0, surface, 0, 1200, ["#D6A766", "#8A5A2B"], None, a))
    for i in range(4):
        c.drawLine(50, surface + 60 + 70 * i, 1030, surface + 60 + 70 * i + 10 * math.sin(i), P("#6B4423", 0.35 * a, stroke=4))
    top = 1200 - 150 * clamp(level)
    c.drawRect(R(50, top, 980, 1200 - top), lin_paint(0, top, 0, 1200, ["#2563EB", "#1E3A8A"], None, 0.9 * a))
    for i in range(10):
        bx = 90 + 95 * i
        by = top + 30 + ((t * 30 + 23 * i) % max(10.0, 1200 - top - 40))
        c.drawCircle(bx, by, 6, P("#BFDBFE", 0.6 * a))
    c.drawRect(R(520, surface - 10, 40, 1200 - surface), P("#475569", a))
    wy = lerp(1190.0, surface, clamp(rise))
    c.drawRect(R(528, wy, 24, 1190 - wy), P("#60A5FA", a))
    c.drawRRect(rr(470, surface - 90, 140, 90, 14), lin_paint(0, surface - 90, 0, surface, ["#F97316", "#C2410C"], None, a * pump))
    c.drawRRect(rr(470, surface - 90, 140, 90, 14), P(INK9, 0.8 * a * pump, stroke=4))
    if rise >= 0.98:
        for j in range(8):
            u = ((t * 1.3 + j / 8.0) % 1.0)
            c.drawCircle(610 + 260 * u, surface - 70 - 120 * u + 160 * u * u, 7, P("#7DD3FC", 0.9 * a * (1 - u)))
    return top


class Pivot(Build4):
    BUILD_NO = 190
    SEED = 1900
    STAT_XS = ((300, 780), (780, 300))
    TITLE = {"en": "CENTER PIVOT", "ar_sa": "الرشاش المحوري"}
    ANCH = {"hook": ["SPACE", "DESERT", "GREEN", "CIRCLES"], "break1": ["GROW", "SAND", "RAINS"], "fix1": ["PUMP", "DEEP", "ICE"],
            "break2": ["CARRYING", "HAND", "FOREVER"], "fix2": ["PIPE", "TOWERS", "SPRINKLERS"], "break3": ["STRAIGHT", "RUNS"],
            "fix3": ["PIN", "SWING", "CLOCK", "CIRCLE"], "break4": ["OUTER", "FARTHER", "SNAP"], "fix4": ["OUTSIDE", "PACE", "JOINT"],
            "cta": ["CONCRETE", "TURNING"], "reveal": ["PIVOT", "KILOMETER", "DAY"], "stat": ["CATCH", "REFILL", "FOREVER"],
            "tag": ["DESERT", "GREEN", "COINS"]}
    KEYS = {"ar_sa": {
        ("hook", "SPACE"): "فضاء", ("hook", "DESERT"): "صحرا", ("hook", "GREEN"): "دواير", ("hook", "CIRCLES"): "خضرا",
        ("break1", "GROW"): "تزرع", ("break1", "SAND"): "رمل", ("break1", "RAINS"): "مطر",
        ("fix1", "PUMP"): "فنطلع", ("fix1", "DEEP"): "تحت", ("fix1", "ICE"): "الجليدي",
        ("break2", "CARRYING"): "توزيع", ("break2", "HAND"): "باليد", ("break2", "FOREVER"): "طويل",
        ("fix2", "PIPE"): "ماسوره", ("fix2", "TOWERS"): "ابراج", ("fix2", "SPRINKLERS"): "رشاشات",
        ("break3", "STRAIGHT"): "مستقيم", ("break3", "RUNS"): "بتطلع",
        ("fix3", "PIN"): "فنثبت", ("fix3", "SWING"): "وتدور", ("fix3", "CLOCK"): "الساعه", ("fix3", "CIRCLE"): "دايره",
        ("break4", "OUTER"): "برا", ("break4", "FARTHER"): "ابعد", ("break4", "SNAP"): "وتنكسر",
        ("fix4", "OUTSIDE"): "فالعجلات", ("fix4", "PACE"): "السرعه", ("fix4", "JOINT"): "مفصله",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CONCRETE"): "الخرسانه", ("cta", "TURNING"): "تدور",
        ("reveal", "PIVOT"): "المحوري", ("reveal", "KILOMETER"): "كيلو", ("reveal", "DAY"): "اليوم",
        ("stat", "CATCH"): "القديمه", ("stat", "REFILL"): "تتعوض", ("stat", "FOREVER"): "تدوم",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "DESERT"): "الصحرا", ("tag", "GREEN"): "نثر", ("tag", "COINS"): "فلوس"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 2)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 3)], "break4": [("c_b4", None)],
           "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 2)], "tag": [("tag1", None), ("tag2", 2)]}
    EMPH = {"en": ["SPACE", "SAUDI", "DESERT", "GREEN", "CIRCLES", "SAND", "RAINS", "PUMP", "DEEP", "ICE", "HAND", "FOREVER", "PIPE",
                   "TOWERS", "SPRINKLERS", "STRAIGHT", "PIN", "SWING", "CLOCK", "CIRCLE", "OUTER", "FARTHER", "SNAP", "OUTSIDE",
                   "PACE", "JOINT", "FOLLOW", "CONCRETE", "PIVOT", "KILOMETER", "DAY", "REFILL", "CONGRATS", "YOURSELF", "COINS"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الفضاء", "صحرا", "دواير", "خضرا", "رمل", "مطر", "الموية", "الجليدي", "باليد",
                                                    "ماسورة", "أبراج", "رشاشات", "مستقيم", "فنثبت", "الساعة", "دايرة", "برا",
                                                    "وتنكسر", "فالعجلات", "السرعة", "مفصله", "تابعنا", "الخرسانة", "المحوري",
                                                    "كيلو", "اليوم", "تتعوض", "ومبروك", "بنفسك", "فلوس"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a concrete truck that never stops turning"),
                   "stat": [("~1 KM", "WIDE CIRCLE"), ("OLD WATER", "NO REFILL")],
                   "L": {"name": "CENTER PIVOT", "hookc": "GREEN CIRCLES IN THE DESERT", "c_b1": "SAND AND ALMOST NO RAIN",
                         "c_f1": "PUMP WATER UP FROM DEEP DOWN", "c_f1b": "WATER FROM THE ICE AGE", "c_b2": "BY HAND? IT TAKES FOREVER",
                         "c_f2": "ONE LONG PIPE ON WHEELED TOWERS", "c_b3": "A STRAIGHT PIPE RUNS OFF THE FIELD",
                         "c_f3": "PIN ONE END, SWING AROUND", "c_f3b": "SO EVERY FIELD IS A CIRCLE", "c_b4": "THE OUTER TOWER GOES FARTHER",
                         "c_f4": "THE OUTSIDE WHEELS SET THE PACE", "c_f4b": "A TOWER MOVES WHEN ITS JOINT BENDS",
                         "rv1": "A CIRCLE ABOUT 1 KM WIDE", "rv2": "ONE TURN: MOST OF A DAY", "tag1": "GREEN COINS", "tag2": "DROPPED ON THE SAND",
                         "u_well": "WELL", "u_ice": "ICE AGE WATER", "u_rain": "NO RAIN", "u_out": "OUTER", "u_in": "INNER",
                         "u_pace": "SETS THE PACE", "u_wait": "WAITS", "u_km": "~1 KM", "u_day": "1 TURN ≈ 1 DAY", "u_pin": "PINNED",
                         "u_far": "FAR", "u_near": "NEAR"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: شاحنة الخرسانة اللي ما توقف"),
                      "stat": [("كيلو", "عرض الدايرة"), ("موية قديمة", "ما تتعوض")],
                      "L": {"name": "الرشاش المحوري", "hookc": "دواير خضرا في الصحرا", "c_b1": "رمل وما فيه مطر",
                            "c_f1": "نطلع الموية من تحت", "c_f1b": "موية من العصر الجليدي", "c_b2": "باليد؟ ياخذ وقت طويل",
                            "c_f2": "ماسورة طويلة على أبراج بعجلات", "c_b3": "الخط المستقيم يطلع من المزرعة",
                            "c_f3": "ثبّت طرف ودوّرها", "c_f3b": "عشان كذا المزرعة دايرة", "c_b4": "البرج اللي برا يمشي أبعد",
                            "c_f4": "العجلات اللي برا تحدد السرعة", "c_f4b": "البرج يتحرك لما المفصل ينثني",
                            "rv1": "دايرة عرضها تقريبا كيلو", "rv2": "اللفة: أغلب اليوم", "tag1": "فلوس خضرا", "tag2": "على الرمل",
                            "u_well": "البير", "u_ice": "موية قديمة", "u_rain": "ما فيه مطر", "u_out": "برا", "u_in": "جوا",
                            "u_pace": "تحدد السرعة", "u_wait": "ينتظر", "u_km": "كيلو تقريبا", "u_day": "لفة = يوم تقريبا",
                            "u_pin": "ثابت", "u_far": "أبعد", "u_near": "أقرب"}}}

    FIELDS = ((300, 760, 150, 0.0), (720, 720, 175, 1.3), (480, 1040, 140, 2.4), (870, 1060, 120, 3.1), (150, 1110, 90, 4.0))

    def pic(self, c, t, ph, a):
        T, s = self.T, self.tl.s
        if ph in ("hook", "closer", "tag"):
            sand_bg(c, a, t)
            for i, (x, y, r, p0) in enumerate(self.FIELDS):
                if ph == "hook":
                    k = clamp(self.kk(t, "hook", min(3, 1 + i // 2), 0.6) * 1.0)
                    if i == 0:
                        k = max(k, clamp(e_back(prog(t, 0.0, 0.6))))
                else:
                    k = 1.0
                coin = self.kk(t, "tag", 2, 0.6) if ph == "tag" else 0.0
                field(c, x, y, r * k, a, ang=t * 0.5 + p0, spray=0.6, t=t, coin=coin)
            if ph == "tag":
                for i, (x, y, r, p0) in enumerate(self.FIELDS):
                    star4(c, x - 0.4 * r, y - 0.5 * r, 0.6 + 0.3 * math.sin(t * 5 + i), 0.9 * a * self.kk(t, "tag", 2, 0.6))
            elif ph == "closer":
                for dx, dy, ss_, p_ in ((-420, -250, 1.0, 0.0), (420, -260, 0.8, 1.7), (-430, 180, 0.7, 3.1)):
                    star4(c, 540 + dx, 880 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            sand_bg(c, a, t)
            field(c, CX, 850, 250, a, ang=t * 0.6, towers=5, spray=0.8, t=t)
            kd = self.kk(t, "reveal", 1)
            if kd > 0.02:
                c.drawLine(290, 1140, 290 + 500 * kd, 1140, P(GOLD, a, stroke=6))
                c.drawLine(290, 1120, 290, 1160, P(GOLD, a, stroke=6))
                c.drawLine(790, 1120, 790, 1160, P(GOLD, a * kd, stroke=6))
                self.pill(c, "u_km", 540, 1140, GOLD, kd, a, w=200)
            kc = self.kk(t, "reveal", 2)
            if kc > 0.02:
                c.drawCircle(900, 660, 60 * kc, P("#F8FAFC", a))
                c.drawCircle(900, 660, 60 * kc, P(INK9, a, stroke=5))
                an = t * 2.0
                c.drawLine(900, 660, 900 + 44 * kc * math.cos(an), 660 + 44 * kc * math.sin(an), P(INK9, a, stroke=6))
        elif ph == "break1":
            sand_bg(c, a, t)
            c.drawCircle(880, 680, 70, P("#FDE047", a))
            add_glow(c, 880, 680, 180, "#FDE047", 0.5 * a)
            kc = self.kk(t, "break1", 2)
            cx_, cy0 = 330, 690
            for dx, r in ((-60, 50), (0, 66), (60, 50)):
                c.drawCircle(cx_ + dx, cy0, r * max(kc, 0.01), P("#E2E8F0", a))
            if kc > 0.02:
                for j in range(4):
                    c.drawLine(cx_ - 60 + 40 * j, cy0 + 60, cx_ - 70 + 40 * j, cy0 + 100, P("#60A5FA", a * kc, stroke=5))
                self.xmark_at(c, cx_ + 110, cy0 + 70, 40, kc, a)
            ks = self.kk(t, "break1", 0)
            sx, sy = 540, 1100
            c.drawLine(sx, sy, sx, sy - 200 * ks, P("#A16207", a, stroke=14))
            for sg in (-1, 1):
                c.drawLine(sx, sy - 130 * ks, sx + sg * 110 * ks, sy - 60 * ks, P("#A16207", a, stroke=12))
                c.drawLine(sx, sy - 190 * ks, sx + sg * 80 * ks, sy - 150 * ks, P("#A16207", a, stroke=10))
            if self.kk(t, "break1", 2) > 0.02:
                self.q(c, t, self.at("break1", 2), 760, 980, 130)
        elif ph == "fix1":
            rise = self.u(t, "fix1", 0, 1, 0.8)
            well_section(c, a, t, rise=rise, level=1.0, pump=max(self.kk(t, "fix1", 0), 0.01))
            self.pill(c, "u_well", 540, 620, CYAN, self.kk(t, "fix1", 0), a, w=150)
            self.pill(c, "u_ice", 300, 1120, CYAN, self.kk(t, "fix1", 2), a, w=260)
        elif ph == "break2":
            sand_bg(c, a, t)
            c.drawRRect(rr(110, 640, 860, 500, 20), P("#A16207", 0.25 * a))
            c.drawRRect(rr(110, 640, 860, 500, 20), P("#7C2D12", 0.6 * a, stroke=5))
            wx = 160 + 40 * self.bt(t, "break2")
            walker(c, wx, 1100, 0.65, a, t=t, walk=1.0)
            c.drawRect(R(wx + 30, 1000, 34, 34), P("#60A5FA", a))
            c.drawRect(R(wx + 30, 1000, 34, 34), P(INK9, a, stroke=3))
            kf = self.kk(t, "break2", 2)
            if kf > 0.02 or True:
                c.drawCircle(860, 720, 62, P("#F8FAFC", a))
                c.drawCircle(860, 720, 62, P(INK9, a, stroke=5))
                an = t * (2.0 + 14.0 * kf)
                c.drawLine(860, 720, 860 + 46 * math.cos(an), 720 + 46 * math.sin(an), P(INK9, a, stroke=6))
                c.drawLine(860, 720, 860 + 30 * math.cos(an / 12), 720 + 30 * math.sin(an / 12), P(RL, a, stroke=7))
        elif ph == "fix2":
            sand_bg(c, a, t)
            k1 = self.kk(t, "fix2", 0)
            k2 = self.kk(t, "fix2", 1)
            k3 = self.kk(t, "fix2", 2)
            x1 = 120 + 860 * k1
            if k1 > 0.02:
                pipe_side(c, 120, x1, 760, a, t, spray=k3, ground=1080)
            for i, tx_ in enumerate((260, 480, 700, 920)):
                kt = clamp(k2 * 1.6 - 0.2 * i)
                if kt > 0.02 and tx_ < x1 + 20:
                    c.save()
                    c.translate(tx_, 1080)
                    c.scale(1.0, kt)
                    tower_side(c, 0, 0, 320, a, wheel=t * 2)
                    c.restore()
            if k3 > 0.02:
                for i in range(14):
                    gx = 100 + 64 * i
                    c.drawLine(gx, 1080, gx, 1080 - 40 * k3, P("#22C55E", a, stroke=6))
        elif ph == "break3":
            sand_bg(c, a, t)
            c.drawRRect(rr(170, 640, 740, 460, 16), P("#7C2D12", 0.6 * a, stroke=5))
            u = self.u(t, "break3", 0, 1, 0.9)
            y = lerp(660.0, 1170.0, u)
            c.drawRect(R(170, 640, 740, clamp(y - 640, 0, 460)), P("#22C55E", 0.7 * a))
            c.drawLine(150, y, 930, y, P("#F1F5F9", a, stroke=10))
            for i in range(5):
                c.drawCircle(170 + 185 * i, y, 10, P("#475569", a))
            if y > 1100:
                self.xmark_at(c, 540, y - 70, 46, self.kk(t, "break3", 1), a)
        elif ph == "fix3":
            sand_bg(c, a, t)
            u = self.u(t, "fix3", 1, 3, 0.8)
            ang = -math.pi / 2 + 2 * math.pi * u
            field(c, CX, CY_, 280, a, ang=ang, sweep=u, towers=4, spray=1.0, t=t)
            self.pill(c, "u_pin", CX, CY_ + 70, GOLD, self.kk(t, "fix3", 0), a, w=170)
            kc = self.kk(t, "fix3", 2)
            if kc > 0.02:
                c.drawCircle(940, 650, 50 * kc, P("#F8FAFC", a))
                c.drawCircle(940, 650, 50 * kc, P(INK9, a, stroke=4))
                c.drawLine(940, 650, 940 + 38 * kc * math.cos(ang), 650 + 38 * kc * math.sin(ang), P(INK9, a, stroke=6))
            kf = self.kk(t, "fix3", 3)
            if kf > 0.02:
                c.drawCircle(CX, CY_, 280, P(GOLD, a * kf, stroke=8))
        elif ph == "break4":
            sand_bg(c, a, t)
            ang = -0.4 + 0.25 * self.bt(t, "break4")
            k0 = self.kk(t, "break4", 0)
            c.drawCircle(CX, CY_, 300, P(GOLD, 0.8 * a * k0, stroke=5))
            c.drawCircle(CX, CY_, 90, P(CYAN, 0.8 * a * k0, stroke=5))
            bend = 0.35 * self.kk(t, "break4", 2, 0.6)
            pts = [(CX, CY_)]
            for i in range(1, 5):
                r_ = 75 * i
                an = ang - bend * (i - 1) / 3.0 * (1 if i < 4 else 0.6)
                pts.append((CX + r_ * math.cos(an), CY_ + r_ * math.sin(an)))
            for p0, p1 in zip(pts, pts[1:]):
                c.drawLine(p0[0], p0[1], p1[0], p1[1], P("#F1F5F9", a, stroke=16))
            for p_ in pts[1:]:
                c.drawCircle(p_[0], p_[1], 12, P("#475569", a))
            self.pill(c, "u_far", pts[-1][0] + 60, pts[-1][1] - 70, GOLD, self.kk(t, "break4", 1), a, w=150)
            self.pill(c, "u_near", CX - 60, CY_ - 130, CYAN, self.kk(t, "break4", 1), a, w=150)
            ks = self.kk(t, "break4", 2)
            if ks > 0.02:
                mx, my = pts[2]
                for j in range(5):
                    an = j * 1.25
                    c.drawLine(mx, my, mx + 40 * ks * math.cos(an), my + 40 * ks * math.sin(an), P(RL, a, stroke=6))
        elif ph == "fix4":
            sand_bg(c, a, t)
            tt = t - s("fix4")
            base = -0.6 + 0.12 * tt
            angs = [base + 0.06 * (4 - i) * ((tt * 0.9 + 0.3 * i) % 1.0) for i in range(1, 5)]
            angs[-1] = base + 0.12
            pts = [(CX, CY_)]
            for i in range(4):
                r_ = 95 * (i + 1)
                pts.append((CX + r_ * math.cos(angs[i]), CY_ + r_ * math.sin(angs[i])))
            for p0, p1 in zip(pts, pts[1:]):
                c.drawLine(p0[0], p0[1], p1[0], p1[1], P("#F1F5F9", a, stroke=16))
            kj = self.kk(t, "fix4", 2)
            for i, p_ in enumerate(pts[1:]):
                moving = i == 3 or ((tt * 0.9 + 0.3 * (i + 1)) % 1.0) > 0.8
                c.drawCircle(p_[0], p_[1], 14, P(GL if moving and kj > 0.1 else "#475569", a))
            ko = self.kk(t, "fix4", 0)
            if ko > 0.02:
                add_glow(c, pts[-1][0], pts[-1][1], 70 * ko, GOLD, 0.7 * a)
            self.pill(c, "u_pace", pts[-1][0], pts[-1][1] - 80, GOLD, self.kk(t, "fix4", 1), a, w=240)
            self.pill(c, "u_wait", CX - 40, CY_ + 110, CYAN, kj, a, w=160)
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#7DD3FC", "#E0F2FE"], None, a))
            c.drawRect(R(50, 1060, 980, 140), P("#334155", a))
            for i in range(8):
                xx = 50 + ((i * 140 - (t * 200) % 140) % 1000)
                c.drawRect(R(xx, 1120, 70, 10), P("#F8FAFC", 0.8 * a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            mixer_truck(c, 560, 1080, 1.5 * max(k, 0.01), a, drum=t * 3.0, wheel=t * 8.0, t=t)
        elif ph == "stat":
            lvl = 1.0 - 0.75 * self.u(t, "stat", 0, 2, 0.8)
            well_section(c, a, t, rise=1.0, level=lvl, surface=800)
            kd = self.kk(t, "stat", 1)
            if kd > 0.02:
                arrow(c, 860, 960, 860, 1100, RL, a * kd, w=8, head=24)
                self.xmark_at(c, 860, 900, 36, kd, a)


NAME = "pivot"
EPISODE = Pivot
