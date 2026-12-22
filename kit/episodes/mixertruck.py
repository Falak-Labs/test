"""Episode 191 - the concrete mixer truck (STYLE v4, look 3).  A concrete truck drives across town with its drum spinning the whole way:
the moment water meets cement a clock starts and the mix begins to set; a full drum that sits still would turn into one giant stone, so
the drum keeps turning and stirring the mix so it stays soft; there is no door, so a spiral blade inside works like a giant screw: one
way it pushes the load deeper in, the other way it pushes the concrete out down the chute.  The most common truck carries about 10 cubic
yards (7.6 cubic metres); the buyer and the maker agree on a time limit.  Cartoon trucks only, no maker, brand, person or place.

Sources (checked Dec 11 2026): Wikipedia "Concrete mixer" ("maintains the material's liquid state through agitation, or turning of the
drum"; a spiral blade; turning the other way "forces the concrete out of the drum"; "The most common truck capacity is 10 cubic yards
(7.6 m3)").  The time limit: LINEUP 191 care note (NRMCA's guide says the standard dropped its fixed limit: say "a time limit the buyer
and the maker agree").
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, mixer_truck, popbag, micro_box, CYAN, GOLD, PINK, GL, RL
from shampoo import star4

ORANGE = "#F97316"


def street(c, a, t, speed=1.0, y=1080.0):
    c.drawRect(R(50, 560, 980, y - 560), lin_paint(0, 560, 0, y, ["#7DD3FC", "#E0F2FE"], None, a))
    for i, (bx, bw, bh, col) in enumerate(((60, 140, 260, "#94A3B8"), (220, 110, 340, "#CBD5E1"), (350, 160, 220, "#A5B4FC"),
                                           (540, 120, 300, "#94A3B8"), (690, 150, 250, "#CBD5E1"), (860, 160, 330, "#A5B4FC"))):
        xx = 50 + ((bx - t * 40 * speed) % 1000)
        c.drawRect(R(xx, y - bh, bw, bh), P(col, 0.85 * a))
        for j in range(int(bh / 60)):
            c.drawRect(R(xx + 20, y - bh + 20 + 60 * j, bw - 40, 26), P("#F8FAFC", 0.35 * a))
    c.drawRect(R(50, y, 980, 1200 - y), P("#334155", a))
    for i in range(8):
        xx = 50 + ((i * 140 - (t * 260 * speed) % 140) % 1000)
        c.drawRect(R(xx, y + 50, 70, 10), P("#F8FAFC", 0.8 * a))


def drum_cut(c, x, y, s=1.0, a=1.0, rot=0.0, fill=0.62, stone=0.0, wave=0.0, spiral=1.0, t=0.0, push=0.0):
    """The drum cut open (a tilted egg), (x, y) = its middle, 660 wide at s = 1.  rot slides the spiral blade; stone 0..1 hardens the
    mix; wave 0..1 sloshes its top; push -1..1 draws the arrows of where the blade moves the load (+1 = deeper in, to the right)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-8)
    pth = skia.Path()
    pth.addOval(R(-330, -170, 660, 340))
    c.drawPath(pth, P("#000000", 0.3 * a, blur=10))
    c.drawPath(pth, lin_paint(0, -170, 0, 170, ["#1E293B", "#0F172A"], None, a))
    c.save()
    c.clipPath(pth, doAntiAlias=True)
    top = 170 - 340 * fill
    mp = skia.Path()
    mp.moveTo(-340, 180)
    mp.lineTo(-340, top)
    for i in range(0, 69):
        xx = -340 + 10 * i
        mp.lineTo(xx, top + wave * 18 * math.sin(xx / 60.0 + t * 5.0))
    mp.lineTo(340, 180)
    mp.close()
    col = mix("#9CA3AF", "#4B5563", clamp(stone))
    c.drawPath(mp, P(col, a))
    if stone > 0.02:
        for j in range(6):
            bx, by = -240 + 95 * j, top + 60 + 30 * math.sin(j * 2.1)
            c.drawCircle(bx, by, 26 * stone, P("#374151", a))
        for j in range(4):
            x0 = -200 + 130 * j
            c.drawLine(x0, top + 20, x0 + 40, top + 90, P("#111827", a * stone, stroke=5))
            c.drawLine(x0 + 40, top + 90, x0 + 10, top + 140, P("#111827", a * stone, stroke=5))
    if spiral > 0.02:
        ph = (rot / (2 * math.pi)) % 1.0
        for i in range(-2, 10):
            xx = -360 + (i + ph) * 85
            bl = skia.Path()
            bl.moveTo(xx, -175)
            bl.cubicTo(xx + 40, -60, xx - 20, 60, xx + 25, 175)
            c.drawPath(bl, P(ORANGE, 0.9 * a * spiral, stroke=14))
    c.restore()
    c.drawPath(pth, P("#E2E8F0", a, stroke=10))
    c.drawRRect(rr(-372, -40, 46, 80, 12), P("#64748B", a))
    if abs(push) > 0.02:
        sg = 1 if push > 0 else -1
        for j in range(3):
            xx = -150 + 150 * j + sg * 30 * ((t * 2.0) % 1.0)
            arrow(c, xx - sg * 50, -110, xx + sg * 50, -110, GOLD, a * abs(push), w=9, head=26)
    c.restore()


def washer(c, x, y, s=1.0, a=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-150, -190, 300, 380, 24), lin_paint(0, -190, 0, 190, ["#F8FAFC", "#CBD5E1"], None, a))
    c.drawRRect(rr(-150, -190, 300, 380, 24), P(INK9, 0.8 * a, stroke=5))
    c.drawRect(R(-150, -150, 300, 6), P("#94A3B8", a))
    c.drawCircle(80, -168, 10, P(GL, a))
    c.drawCircle(0, 30, 110, P("#475569", a))
    c.drawCircle(0, 30, 92, P("#0EA5E9", 0.6 * a))
    for i, col in enumerate(("#F472B6", "#FBBF24", "#34D399")):
        an = t * 6 + i * 2.1
        c.drawCircle(50 * math.cos(an), 30 + 50 * math.sin(an), 24, P(col, a))
    c.drawCircle(0, 30, 110, P("#E2E8F0", a, stroke=8))
    c.restore()


def clock_icon(c, x, y, r, a, ang):
    c.drawCircle(x, y, r, P("#F8FAFC", a))
    c.drawCircle(x, y, r, P(INK9, a, stroke=5))
    c.drawLine(x, y, x + 0.75 * r * math.cos(ang), y + 0.75 * r * math.sin(ang), P(RL, a, stroke=6))
    c.drawLine(x, y, x, y - 0.5 * r, P(INK9, a, stroke=6))


class MixerTruck(Build4):
    BUILD_NO = 191
    SEED = 1910
    STAT_XS = ((300, 780), (780, 300))
    TITLE = {"en": "CONCRETE TRUCK", "ar_sa": "شاحنة الخرسانة"}
    ANCH = {"hook": ["CONCRETE", "DRUM", "SPINNING"], "break1": ["STOP", "FUEL"], "fix1": ["WATER", "CEMENT", "CLOCK", "HARD"],
            "break2": ["STILL", "STONE"], "fix2": ["TURNING", "STIRRING", "SOFT"], "break3": ["HEAVY", "DOOR"],
            "fix3": ["SPIRAL", "SCREW", "DEEPER"], "break4": ["TRUCK", "BUILDING"], "fix4": ["OTHER", "SPIRAL", "CHUTE"],
            "cta": ["POPCORN", "COOKS"], "reveal": ["COMMON", "TEN", "EIGHT"], "stat": ["BUYER", "TIME", "CLOCK"],
            "tag": ["TRUCK", "WASHING", "STOP"]}
    KEYS = {"ar_sa": {
        ("hook", "CONCRETE"): "الخرسانه", ("hook", "DRUM"): "برميلها", ("hook", "SPINNING"): "يدور",
        ("break1", "STOP"): "توقف", ("break1", "FUEL"): "الديزل",
        ("fix1", "WATER"): "مويه", ("fix1", "CEMENT"): "اسمنت", ("fix1", "CLOCK"): "العد", ("fix1", "HARD"): "تقسي",
        ("break2", "STILL"): "وقف", ("break2", "STONE"): "صخره",
        ("fix2", "TURNING"): "يدور", ("fix2", "STIRRING"): "الخلطه", ("fix2", "SOFT"): "لينه",
        ("break3", "HEAVY"): "ثقيل", ("break3", "DOOR"): "باب",
        ("fix3", "SPIRAL"): "حلزونيه", ("fix3", "SCREW"): "البرغي", ("fix3", "DEEPER"): "لجوا",
        ("break4", "TRUCK"): "الشاحنه", ("break4", "BUILDING"): "للعماره",
        ("fix4", "OTHER"): "الثانيه", ("fix4", "SPIRAL"): "الحلزون", ("fix4", "CHUTE"): "لبرا",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "POPCORN"): "الفشار", ("cta", "COOKS"): "يطبخ",
        ("reveal", "COMMON"): "اشهر", ("reveal", "TEN"): "ثمانيه", ("reveal", "EIGHT"): "مكعب",
        ("stat", "BUYER"): "وقت", ("stat", "TIME"): "المشتري", ("stat", "CLOCK"): "العد",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "TRUCK"): "الشاحنه", ("tag", "WASHING"): "غساله", ("tag", "STOP"): "توقف"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 2)], "break4": [("c_b4", None)],
           "fix4": [("c_f4", None)], "reveal": [("rv1", None)], "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["CONCRETE", "DRUM", "SPINNING", "STOP", "FUEL", "WATER", "CEMENT", "CLOCK", "HARD", "STONE", "TURNING", "STIRRING",
                   "SOFT", "RUNNY", "HEAVY", "DOOR", "SPIRAL", "SCREW", "DEEPER", "OTHER", "CHUTE", "FOLLOW", "POPCORN", "TEN",
                   "EIGHT", "TIME", "CONGRATS", "YOURSELF", "WASHING"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الخرسانة", "برميلها", "يدور", "توقف", "الديزل", "الموية", "الإسمنت", "العد",
                                                    "تقسى", "صخرة", "لينة", "ثقيل", "باب", "حلزونية", "البرغي", "لجوا", "الثانية",
                                                    "لبرا", "تابعنا", "الفشار", "ثمانية", "وقت", "ومبروك", "بنفسك", "غسالة"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a popcorn bag that cooks itself"),
                   "stat": [("~8 M³", "ONE BIG LOAD"), ("TIME LIMIT", "AGREED")],
                   "L": {"name": "CONCRETE MIXER TRUCK", "hookc": "WHY IS THE DRUM ALWAYS SPINNING?", "c_b1": "WHY NOT STOP AND SAVE FUEL?",
                         "c_f1": "WATER + CEMENT = A CLOCK STARTS", "c_f1b": "THE MIX BEGINS TO SET", "c_b2": "STILL = ONE GIANT STONE",
                         "c_f2": "KEEP TURNING, KEEP IT SOFT", "c_b3": "NO DOOR AT THE BOTTOM", "c_f3": "A SPIRAL BLADE INSIDE",
                         "c_f3b": "ONE WAY: DEEPER IN", "c_b4": "NOW HOW DOES IT COME OUT?", "c_f4": "THE OTHER WAY: OUT THE CHUTE",
                         "rv1": "THE MOST COMMON TRUCK: 10 CUBIC YARDS", "tag1": "A WASHING MACHINE", "tag2": "NOBODY TOLD TO STOP",
                         "u_fuel": "FUEL", "u_water": "WATER", "u_cement": "CEMENT", "u_stone": "STONE", "u_soft": "SOFT",
                         "u_in": "DEEPER IN", "u_out": "OUT", "u_chute": "CHUTE", "u_drum": "DRUM", "u_spiral": "SPIRAL BLADE",
                         "u_m3": "~8 M³", "u_q": "?"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كيس الفشار اللي يطبخ نفسه"),
                      "stat": [("٨ م³", "حمل كبير"), ("وقت محدد", "يتفقون عليه")],
                      "L": {"name": "شاحنة خلط الخرسانة", "hookc": "ليش البرميل دايم يدور؟", "c_b1": "ليش ما توقفه وتوفر الديزل؟",
                            "c_f1": "موية وإسمنت: يبدا العد", "c_f1b": "الخلطة تبدا تقسى", "c_b2": "لو وقف: صخرة وحدة",
                            "c_f2": "يدور عشان تبقى لينة", "c_b3": "ما له باب من تحت", "c_f3": "ريشة حلزونية جوا",
                            "c_f3b": "لجهة: يدفها لجوا", "c_b4": "طيب، كيف تطلع؟", "c_f4": "للجهة الثانية: تطلع لبرا",
                            "rv1": "أشهر شاحنة: ثمانية متر مكعب", "tag1": "غسالة", "tag2": "محد قال لها توقف",
                            "u_fuel": "ديزل", "u_water": "موية", "u_cement": "إسمنت", "u_stone": "صخرة", "u_soft": "لينة",
                            "u_in": "لجوا", "u_out": "لبرا", "u_chute": "المزلقة", "u_drum": "البرميل", "u_spiral": "ريشة حلزونية",
                            "u_m3": "٨ م³", "u_q": "؟"}}}

    def pic(self, c, t, ph, a):
        T, s = self.T, self.tl.s
        if ph in ("hook", "closer"):
            street(c, a, t, 1.0)
            k = 1.0 if ph == "closer" else clamp(e_back(prog(t, 0.0, 0.6)))
            mixer_truck(c, 560, 1086, 1.55 * k, a, drum=t * 3.0, wheel=t * 8.0, t=t)
            if ph == "hook":
                kd = self.kk(t, "hook", 2, 0.6)
                if kd > 0.02:
                    an = t * 4
                    c.drawArc(R(300, 680, 260, 200), math.degrees(an), 260, False, P(GOLD, a * kd, stroke=8))
            else:
                for dx, dy, ss_, p_ in ((-420, -250, 1.0, 0.0), (420, -260, 0.8, 1.7)):
                    star4(c, 540 + dx, 880 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            street(c, a, t, 0.0)
            mixer_truck(c, 560, 1086, 1.55, a, drum=t * 3.0, wheel=0.0, t=t)
            self.pill(c, "u_drum", 470, 640, CYAN, self.kk(t, "reveal", 0), a, w=180)
            self.pill(c, "u_m3", 760, 700, GOLD, self.kk(t, "reveal", 2), a, w=200)
        elif ph == "break1":
            street(c, a, t, 0.0)
            mixer_truck(c, 560, 1086, 1.55, a, drum=0.0, wheel=0.0, t=t)
            kf = self.kk(t, "break1", 1)
            if kf > 0.02:
                c.drawArc(R(820, 620, 160, 160), 180, 180, False, P("#F8FAFC", a * kf, stroke=14))
                an = math.radians(200 + 120 * (0.5 + 0.5 * math.sin(t * 2)))
                c.drawLine(900, 700, 900 + 60 * math.cos(an), 700 + 60 * math.sin(an), P(RL, a * kf, stroke=6))
                self.pill(c, "u_fuel", 900, 750, GOLD, kf, a, w=150)
                self.q(c, t, self.at("break1", 1), 200, 720, 130)
        elif ph == "fix1":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            hard = self.kk(t, "fix1", 3, 0.8)
            col = mix("#9CA3AF", "#4B5563", hard)
            pth = skia.Path()
            pth.moveTo(200, 1140)
            pth.quadTo(540, 760, 880, 1140)
            pth.close()
            c.drawPath(pth, P(col, a))
            self.pill(c, "u_cement", 540, 1090, "#E2E8F0", self.kk(t, "fix1", 1), a, w=180)
            kw = self.u(t, "fix1", 0, 1, 0.2)
            if kw < 0.98:
                dy = lerp(620.0, 900.0, kw)
                c.drawCircle(540, dy, 40, P("#60A5FA", a))
                pp = skia.Path()
                pp.moveTo(500, dy - 6)
                pp.lineTo(540, dy - 80)
                pp.lineTo(580, dy - 6)
                c.drawPath(pp, P("#60A5FA", a))
            self.pill(c, "u_water", 300, 660, CYAN, self.kk(t, "fix1", 0), a, w=170)
            kc = self.kk(t, "fix1", 2)
            if kc > 0.02:
                clock_icon(c, 860, 700, 70 * kc, a, -math.pi / 2 + (t - self.at("fix1", 2)) * 2.5)
            if hard > 0.02:
                for j in range(3):
                    x0 = 420 + 90 * j
                    c.drawLine(x0, 980, x0 + 30, 1050, P("#111827", a * hard, stroke=5))
        elif ph == "break2":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            st = self.u(t, "break2", 0, 1, 0.8)
            drum_cut(c, 540, 880, 1.25, a, rot=0.0, stone=st, t=t)
            self.pill(c, "u_stone", 540, 1130, "#9CA3AF", self.kk(t, "break2", 1), a, w=180)
        elif ph == "fix2":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            k = self.kk(t, "fix2", 0)
            drum_cut(c, 540, 880, 1.25, a, rot=t * 4.0 * k, wave=k, t=t)
            if k > 0.02:
                c.drawArc(R(240, 640, 600, 480), math.degrees(t * 3), 100, False, P(GOLD, a * k, stroke=10))
                c.drawArc(R(240, 640, 600, 480), math.degrees(t * 3) + 180, 100, False, P(GOLD, a * k, stroke=10))
            self.pill(c, "u_soft", 540, 1130, GL, self.kk(t, "fix2", 2), a, w=170)
        elif ph == "break3":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            drum_cut(c, 540, 860, 1.25, a, rot=t * 2, spiral=0.0, t=t)
            kd = self.kk(t, "break3", 1)
            if kd > 0.02:
                arrow(c, 540, 1000, 540, 1120, GOLD, a * kd, w=8, head=24)
                self.xmark_at(c, 540, 1130, 40, kd, a)
                self.q(c, t, self.at("break3", 1), 880, 700, 130)
        elif ph == "fix3":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            ks = self.kk(t, "fix3", 0)
            kd = self.kk(t, "fix3", 2)
            drum_cut(c, 540, 880, 1.25, a, rot=t * 4.0, spiral=ks, push=kd, t=t)
            self.pill(c, "u_spiral", 540, 640, "#FDBA74", self.kk(t, "fix3", 1), a, w=240)
            self.pill(c, "u_in", 820, 1130, GOLD, kd, a, w=200)
        elif ph in ("break4", "fix4"):
            street(c, a, t, 0.0)
            c.drawRect(R(70, 620, 260, 460), P("#64748B", 0.9 * a))
            for j in range(4):
                c.drawRect(R(90, 640 + 110 * j, 220, 12), P("#334155", a))
            c.drawRect(R(70, 620, 18, 460), P("#334155", a))
            c.drawRect(R(312, 620, 18, 460), P("#334155", a))
            fl = self.u(t, "fix4", 1, 2, 1.2) if ph == "fix4" else 0.0
            c.drawRect(R(130, 1000, 200, 80), P("#78350F", a))
            c.drawRect(R(140, 1080 - 70 * fl, 180, 70 * fl), P("#9CA3AF", a))
            if ph == "break4":
                k = clamp(e_out(prog(t, s("break4"), self.at("break4", 1) + 0.3)))
                mixer_truck(c, lerp(1300.0, 640.0, k), 1086, 1.15, a, drum=t * 3.0, wheel=t * 8.0 * (1 - k), t=t)
                if self.kk(t, "break4", 1) > 0.02:
                    self.q(c, t, self.at("break4", 1), 560, 700, 130)
            else:
                ko = self.kk(t, "fix4", 0)
                mixer_truck(c, 640, 1086, 1.15, a, drum=-t * 3.0 * ko, wheel=0.0, chute=self.kk(t, "fix4", 2), flow=fl, t=t)
                if ko > 0.02:
                    c.drawArc(R(470, 720, 260, 140), math.degrees(-t * 3), -120, False, P(GOLD, a * ko, stroke=9))
                self.pill(c, "u_out", 420, 760, GOLD, self.kk(t, "fix4", 2), a, w=150)
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#3B2F2A", "#1C1512"], None, a))
            c.drawRect(R(50, 1080, 980, 120), P("#78716C", a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            micro_box(c, 540, 900, 1.3 * max(k, 0.01), a, on=1.0, t=t)
            puff = clamp(prog(t, s("cta") + 0.6, self.tl.e("cta")))
            c.save()
            c.translate(540 - 1.3 * 60, 900)
            c.scale(1.3 * max(k, 0.01), 1.3 * max(k, 0.01))
            popbag(c, 0, 30, 0.7, a, puff=puff, t=t)
            c.restore()
        elif ph == "stat":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            drum_cut(c, 470, 900, 0.95, a, rot=t * 3.0, wave=0.6, t=t)
            kc = self.kk(t, "stat", 2)
            clock_icon(c, 900, 720, 80, a * max(kc, 0.4), -math.pi / 2 + t * 1.5)
        elif ph == "tag":
            street(c, a, t, 0.0)
            mixer_truck(c, 700, 1086, 1.0, a, drum=t * 4.0, t=t)
            kw = self.kk(t, "tag", 1)
            if kw > 0.02:
                washer(c, 230, 900, 0.95 * kw, a, t=t)


NAME = "mixertruck"
EPISODE = MixerTruck
