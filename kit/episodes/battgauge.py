"""Episode 193 - the battery percentage (STYLE v4, look 3).  A phone shows 40 percent, but no fuel level sits inside a battery:
a small fuel-gauge chip estimates it.  Fix 1: read the voltage (a full cell pushes harder); break 2: the voltage sags under load and
bounces back at rest; fix 2: count the charge going in and out like a bank balance (coulomb counting); break 3: a count needs a
starting point and an old battery holds less; fix 3: every full charge teaches the chip the real size again (full charge capacity,
which also shows the battery's health); break 4: heat wears it faster; fix 4: the chip keeps a record and a laptop report shows the
design size next to today's full size.  A made-up phone and laptop, no brand.

Sources (checked Dec 12 2026): Analog Devices, "Battery Fuel Gauges: Accurately Measuring Charge Level" (voltage moves with load,
temperature and relaxation; coulomb counting integrates the current through a small sense resistor; the gauge keeps learning the
capacity; hot cells age faster); Battery University BU-602 ("a rough approximation", the starting point of the count); arXiv
1604.05689 (FCC falls with age; "55% of all devices ... lost some of their FCC").
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, phone_batt, CYAN, GOLD, PINK, GL, RL, ORG
from doorcloser import walker
from shampoo import star4


def cell(c, x, y, s, a, level=1.0, col=None, size=1.0, ghost=0.0):
    """An upright battery cell, (x, y) = its middle; 200 x 360 at s = 1 (size < 1 draws a smaller outline inside the old one)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if ghost > 0.02:
        c.drawRRect(rr(-100, -180, 200, 360, 30), P("#94A3B8", 0.5 * a * ghost, stroke=5))
    w, h = 200 * size, 360 * size
    top = 180 - h
    c.drawRRect(rr(-w / 2, top, w, h, 30), P("#0F172A", a))
    c.drawRect(R(-35 * size, top - 26 * size, 70 * size, 26 * size), P("#CBD5E1", a))
    lv = clamp(level)
    if lv > 0.01:
        fc = col or (GL if lv > 0.3 else RL)
        c.drawRRect(rr(-w / 2 + 16, 180 - 16 - (h - 32) * lv, w - 32, (h - 32) * lv, 18), P(fc, a))
    c.drawRRect(rr(-w / 2, top, w, h, 30), P("#E2E8F0", a, stroke=8))
    c.restore()


def chip(c, x, y, s, a, glow=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.02:
        add_glow(c, 0, 0, 150, CYAN, 0.6 * a * glow)
    for i in range(4):
        for sg in (-1, 1):
            c.drawRect(R(-48 + 28 * i, sg * 62 - (8 if sg < 0 else 0) - 6, 12, 20), P("#CBD5E1", a))
    c.drawRRect(rr(-66, -56, 132, 112, 14), P("#111827", a))
    c.drawRRect(rr(-66, -56, 132, 112, 14), P("#64748B", a, stroke=4))
    c.drawCircle(-40, -30, 7, P("#475569", a))
    c.restore()


def needle(c, x, y, r, frac, a, label_col="#E2E8F0"):
    """A half-round meter, frac 0..1 from left to right."""
    if a <= 0.01:
        return
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), 180, 180, False, P("#E2E8F0", a, stroke=8))
    for i in range(6):
        an = math.pi + math.pi * i / 5.0
        c.drawLine(x + 0.82 * r * math.cos(an), y + 0.82 * r * math.sin(an), x + r * math.cos(an), y + r * math.sin(an),
                   P(label_col, a, stroke=5))
    an = math.pi + math.pi * clamp(frac)
    c.drawLine(x, y, x + 0.85 * r * math.cos(an), y + 0.85 * r * math.sin(an), P(RL, a, stroke=9))
    c.drawCircle(x, y, 14, P("#E2E8F0", a))


def laptop(c, x, y, s, a, k1=1.0, k2=1.0):
    """A laptop from the front, (x, y) = middle of the screen; the screen shows two bars: the size it had and the size it has now."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-300, -200, 600, 380, 24), P("#1F2937", a))
    c.drawRRect(rr(-276, -176, 552, 332, 12), lin_paint(0, -176, 0, 156, ["#0F172A", "#1E293B"], None, a))
    pth = skia.Path()
    pth.moveTo(-360, 210)
    pth.lineTo(360, 210)
    pth.lineTo(320, 180)
    pth.lineTo(-320, 180)
    pth.close()
    c.drawPath(pth, P("#94A3B8", a))
    c.drawRRect(rr(-220, -150, 200, 26, 10), P("#64748B", a))
    for i, (frac, col, k) in enumerate(((1.0, CYAN, k1), (0.8, GOLD, k2))):
        c.drawRRect(rr(-220, -90 + 140 * i - 30, 440, 60, 14), P("#334155", a, stroke=4))
        if k > 0.02:
            yy = -90 + 140 * i
            c.drawRRect(rr(-220, yy - 30, 440 * frac * k, 60, 14), P(col, a))
    c.restore()


def phone_face(c, x, y, s, a, sweat=0.0):
    """A worried face on the phone screen (for the tag)."""
    c.drawCircle(x - 34 * s, y - 10 * s, 12 * s, P("#F8FAFC", a))
    c.drawCircle(x + 34 * s, y - 10 * s, 12 * s, P("#F8FAFC", a))
    c.drawArc(R(x - 40 * s, y + 20 * s, 80 * s, 50 * s), 200, 140, False, P("#F8FAFC", a, stroke=7))
    if sweat > 0.02:
        c.drawCircle(x + 70 * s, y - 40 * s + 20 * s * sweat, 12 * s, P(CYAN, a * sweat))


class BattGauge(Build4):
    BUILD_NO = 193
    SEED = 1930
    TITLE = {"en": "BATTERY GAUGE", "ar_sa": "مقياس البطارية"}
    ANCH = {"hook": ["FORTY", "FUEL", "BATTERY"], "break1": ["PHONE", "CHARGE", "LEFT"],
            "fix1": ["CHIP", "GAUGE", "VOLTAGE", "FULL", "EMPTY"], "break2": ["SAGS", "GAME", "BOUNCES", "STOP"],
            "fix2": ["COUNTS", "GOING", "OUT", "BALANCE"], "break3": ["STARTING", "OLD", "LESS", "NEW"],
            "fix3": ["FULL", "TEACHES", "SIZE", "HEALTH"], "break4": ["HEAT", "FASTER", "SHRINKING"],
            "fix4": ["RECORD", "LAPTOP", "HAD", "NOW"], "cta": ["PRICE", "ITSELF"],
            "reveal": ["GUESS", "VOLTAGE", "COUNTS", "LEARNING"], "stat": ["STUDY", "HALF", "LOST"],
            "tag": ["ONE", "BEGS", "MINUTES"]}
    KEYS = {"ar_sa": {
        ("hook", "FORTY"): "ربعين", ("hook", "FUEL"): "بنزين", ("hook", "BATTERY"): "البطاريه",
        ("break1", "PHONE"): "الجوال", ("break1", "CHARGE"): "بطاريته", ("break1", "LEFT"): "باقي",
        ("fix1", "CHIP"): "شريحه", ("fix1", "GAUGE"): "تقرا", ("fix1", "VOLTAGE"): "الجهد", ("fix1", "FULL"): "المليانه",
        ("fix1", "EMPTY"): "الفاضيه",
        ("break2", "SAGS"): "ينزل", ("break2", "GAME"): "تلعب", ("break2", "BOUNCES"): "يرتفع", ("break2", "STOP"): "توقف",
        ("fix2", "COUNTS"): "تعد", ("fix2", "GOING"): "تدخل", ("fix2", "OUT"): "وتطلع", ("fix2", "BALANCE"): "رصيد",
        ("break3", "STARTING"): "بدايه", ("break3", "OLD"): "القديمه", ("break3", "LESS"): "اقل", ("break3", "NEW"): "الجديده",
        ("fix3", "FULL"): "كامله", ("fix3", "TEACHES"): "تعلم", ("fix3", "SIZE"): "حجم", ("fix3", "HEALTH"): "صحتها",
        ("break4", "HEAT"): "الحراره", ("break4", "FASTER"): "سرع", ("break4", "SHRINKING"): "ينقص",
        ("fix4", "RECORD"): "سجل", ("fix4", "LAPTOP"): "اللابتوب", ("fix4", "HAD"): "القديم", ("fix4", "NOW"): "اليوم",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "PRICE"): "السعر", ("cta", "ITSELF"): "لحالها",
        ("reveal", "GUESS"): "تخمين", ("reveal", "VOLTAGE"): "الجهد", ("reveal", "COUNTS"): "ويعد", ("reveal", "LEARNING"): "ويتعلم",
        ("stat", "STUDY"): "دراسه", ("stat", "HALF"): "نصها", ("stat", "LOST"): "خسرت",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ONE"): "واحد", ("tag", "BEGS"): "تقوله", ("tag", "MINUTES"): "دقيقتين"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 3)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 3)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 1)], "reveal": [("rv1", None), ("rv2", 1)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["FORTY", "FUEL", "BATTERY", "PHONE", "CHARGE", "CHIP", "GAUGE", "VOLTAGE", "FULL", "EMPTY", "SAGS", "GAME",
                   "BOUNCES", "COUNTS", "BALANCE", "STARTING", "OLD", "LESS", "TEACHES", "SIZE", "HEALTH", "HEAT", "SHRINKING",
                   "RECORD", "LAPTOP", "FOLLOW", "PRICE", "GUESS", "HALF", "LOST", "CONGRATS", "YOURSELF", "BEGS", "MINUTES"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["أربعين", "بنزين", "البطارية", "الجوال", "شريحة", "الجهد", "المليانة",
                                                    "الفاضية", "ينزل", "يرتفع", "تعد", "رصيد", "بداية", "القديمة", "حجم",
                                                    "صحتها", "الحرارة", "ينقص", "سجل", "اللابتوب", "تابعنا", "السعر",
                                                    "تخمين", "نصها", "خسرت", "ومبروك", "بنفسك", "دقيقتين"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the price tag that changes by itself"),
                   "stat": [("OVER HALF", "OF PHONES HAD LOST SOME CHARGE"), ("55%", "OF DEVICES IN ONE STUDY")],
                   "L": {"name": "BATTERY GAUGE", "hookc": "NO FUEL LEVEL INSIDE", "c_b1": "HOW DOES IT KNOW?",
                         "c_f1": "A FUEL GAUGE CHIP READS THE VOLTAGE", "c_f1b": "FULL PUSHES HARDER",
                         "c_b2": "THE VOLTAGE JUMPS AROUND", "c_f2": "IT COUNTS CHARGE IN AND OUT", "c_f2b": "LIKE A BANK BALANCE",
                         "c_b3": "OLD BATTERIES HOLD LESS", "c_f3": "EACH FULL CHARGE TEACHES IT", "c_f3b": "THE REAL SIZE = HEALTH",
                         "c_b4": "HEAT SHRINKS IT FASTER", "c_f4": "IT KEEPS A RECORD", "c_f4b": "THEN VS NOW",
                         "rv1": "A CAREFUL GUESS", "rv2": "VOLTAGE + COUNT + SIZE", "tag1": "ONE PERCENT LEFT",
                         "tag2": "JUST TWO MORE MINUTES", "u_40": "40%", "u_v": "VOLTAGE", "u_full": "FULL", "u_empty": "EMPTY",
                         "u_game": "GAME", "u_rest": "REST", "u_in": "IN", "u_out": "OUT", "u_old": "OLD", "u_new": "NEW",
                         "u_size": "REAL SIZE", "u_heat": "HEAT", "u_had": "THEN", "u_now": "NOW", "u_q": "2 MORE MINUTES?",
                         "u_1": "1%"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: بطاقة السعر اللي تتغير لحالها"),
                      "stat": [("أكثر من النص", "من الجوالات خسرت شي من شحنتها"), ("55%", "من الأجهزة في دراسة وحدة")],
                      "L": {"name": "مقياس البطارية", "hookc": "ما فيه مؤشر بنزين", "c_b1": "كيف يعرف؟",
                            "c_f1": "شريحة صغيرة تقرا الجهد", "c_f1b": "المليانة تدفع أقوى",
                            "c_b2": "الجهد يتنطط", "c_f2": "تعد الشحنة اللي تدخل وتطلع", "c_f2b": "زي رصيد البنك",
                            "c_b3": "القديمة تشيل أقل", "c_f3": "كل شحنة كاملة تعلمها", "c_f3b": "الحجم الحقيقي = الصحة",
                            "c_b4": "الحرارة تنقص الحجم", "c_f4": "تحفظ سجل", "c_f4b": "زمان واليوم",
                            "rv1": "تخمين ذكي", "rv2": "جهد + عد + حجم", "tag1": "واحد بالمية",
                            "tag2": "بس دقيقتين بعد!", "u_40": "40%", "u_v": "الجهد", "u_full": "مليانة", "u_empty": "فاضية",
                            "u_game": "لعبة", "u_rest": "راحة", "u_in": "تدخل", "u_out": "تطلع", "u_old": "قديمة",
                            "u_new": "جديدة", "u_size": "الحجم الحقيقي", "u_heat": "حرارة", "u_had": "زمان", "u_now": "اليوم",
                            "u_q": "دقيقتين بعد؟", "u_1": "1%"}}}

    def dark(self, c, a, top="#1E293B", bot="#0F172A"):
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, [top, bot], None, a))

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            self.dark(c, a, "#1E1B4B")
            k = clamp(e_back(prog(t, 0.0, 0.6)))
            phone_batt(c, 360, 860, 1.15 * max(k, 0.01), a, level=0.4, t=t)
            kf = self.kk(t, "hook", 1)
            if kf > 0.02:
                needle(c, 790, 900, 130, 0.4 + 0.15 * math.sin(t * 3), a * kf)
                text(c, "F", 900, 870, 40, "#E2E8F0", "Poppins-Black", a=a * kf)
                text(c, "E", 680, 870, 40, "#E2E8F0", "Poppins-Black", a=a * kf)
                self.xmark_at(c, 790, 780, 60, self.kk(t, "hook", 2), a)
        elif ph == "closer":
            self.dark(c, a, "#1E1B4B")
            phone_batt(c, 540, 860, 1.25, a, level=1.0, t=t)
            chip(c, 850, 1000, 0.7, a, glow=0.6 + 0.4 * math.sin(t * 3) ** 2)
            for dx, dy, ss_, p_ in ((-330, -230, 1.0, 0.0), (330, -240, 0.8, 1.7)):
                star4(c, 540 + dx, 880 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            self.dark(c, a)
            phone_batt(c, 540, 830, 1.05, a, level=0.62, t=t)
            for i, (key, x, y, col) in enumerate((("u_v", 230, 700, CYAN), ("u_in", 850, 700, GOLD), ("u_size", 540, 1110, GL))):
                self.pill(c, key, x, y, col, self.kk(t, "reveal", i + 1), a, w=180)
        elif ph == "break1":
            self.dark(c, a)
            phone_batt(c, 540, 860, 1.1, a, level=0.4, t=t)
            for i, (x, y) in enumerate(((230, 720), (850, 760), (800, 1060))):
                kq = self.kk(t, "break1", i)
                if kq > 0.02:
                    self.q(c, t, self.at("break1", i), x, y, 110)
        elif ph == "fix1":
            self.dark(c, a)
            kc = self.kk(t, "fix1", 0)
            cell(c, 300, 880, 0.95, a, level=1.0)
            chip(c, 300, 620 + 0 * kc, 0.0001 + 0.55 * kc, a, glow=kc)
            c.drawLine(300, 660, 300, 690, P("#CBD5E1", a * kc, stroke=6))
            fr = lerp(0.15, 0.9, self.u(t, "fix1", 2, 3, 0.3)) - 0.7 * self.u(t, "fix1", 4, 4, 0.5)
            needle(c, 760, 900, 170, fr, a * self.kk(t, "fix1", 2))
            self.pill(c, "u_v", 760, 970, CYAN, self.kk(t, "fix1", 2), a, w=200)
            self.pill(c, "u_full", 640, 680, GL, self.kk(t, "fix1", 3), a, w=150)
            self.pill(c, "u_empty", 900, 680, RL, self.kk(t, "fix1", 4), a, w=150)
        elif ph == "break2":
            self.dark(c, a)
            x0, x1, yb = 130, 950, 760
            c.drawLine(x0, 1060, x1, 1060, P("#475569", a, stroke=4))
            c.drawLine(x0, 640, x0, 1060, P("#475569", a, stroke=4))
            prog_ = clamp(self.bt(t, "break2") * 1.15)
            pth = skia.Path()
            n = 80
            for i in range(int(n * prog_) + 1):
                u = i / float(n)
                dip = 220 * math.exp(-((u - 0.45) / 0.12) ** 2) * (1 if u < 0.6 else 1)
                y = yb + dip + 10 * math.sin(u * 40) * (0.3 < u < 0.6)
                x = lerp(x0, x1, u)
                if i == 0:
                    pth.moveTo(x, y)
                else:
                    pth.lineTo(x, y)
            c.drawPath(pth, P(CYAN, a, stroke=8))
            self.pill(c, "u_game", 500, 1110, RL, self.kk(t, "break2", 1), a, w=150)
            self.pill(c, "u_rest", 830, 680, GL, self.kk(t, "break2", 2), a, w=150)
            self.xmark_at(c, 230, 660, 40, self.kk(t, "break2", 3), a)
        elif ph == "fix2":
            self.dark(c, a)
            cell(c, 540, 900, 0.95, a, level=0.55, col=GL)
            kin, kout = self.kk(t, "fix2", 1), self.kk(t, "fix2", 2)
            for i in range(6):
                ph_ = (t * 0.9 + i / 6.0) % 1.0
                if kin > 0.02:
                    c.drawCircle(lerp(170, 420, ph_), 800, 16, P(GOLD, a * kin * (1 - abs(ph_ - 0.5))))
                if kout > 0.02:
                    c.drawCircle(lerp(660, 910, ph_), 1000, 16, P(ORG, a * kout * (1 - abs(ph_ - 0.5))))
            arrow(c, 160, 760, 420, 760, GOLD, a * kin, w=8, head=22)
            arrow(c, 660, 1040, 920, 1040, ORG, a * kout, w=8, head=22)
            self.pill(c, "u_in", 260, 690, GOLD, kin, a, w=120)
            self.pill(c, "u_out", 820, 1110, ORG, kout, a, w=130)
            kb = self.kk(t, "fix2", 3)
            if kb > 0.02:
                c.drawRRect(rr(700, 640, 260, 110, 18), P("#0B1220", a * kb))
                c.drawRRect(rr(700, 640, 260, 110, 18), P(GL, a * kb, stroke=4))
                val = 55 + int(8 * math.sin(t * 2))
                text(c, f"{val}%", 830, 715, 56, GL, "Poppins-Black", a=a * kb)
        elif ph == "break3":
            self.dark(c, a)
            ko, kn = self.kk(t, "break3", 1), self.kk(t, "break3", 3)
            cell(c, 330, 900, 0.9, a * max(ko, 0.35), level=0.8, size=0.78 + 0.22 * (1 - self.kk(t, "break3", 2)), ghost=1.0)
            cell(c, 750, 900, 0.9, a * max(kn, 0.35), level=0.8)
            self.pill(c, "u_old", 330, 1130, "#CBD5E1", ko, a, w=150)
            self.pill(c, "u_new", 750, 1130, GL, kn, a, w=150)
            kq = self.kk(t, "break3", 0)
            if kq > 0.02:
                self.q(c, t, self.at("break3", 0), 540, 680, 110)
        elif ph == "fix3":
            self.dark(c, a)
            fill = self.u(t, "fix3", 0, 1, 0.8)
            cell(c, 400, 890, 1.0, a, level=0.1 + 0.9 * fill, size=0.86, ghost=1.0)
            chip(c, 400, 640, 0.45, a, glow=self.kk(t, "fix3", 1))
            ks = self.kk(t, "fix3", 2)
            if ks > 0.02:
                c.drawLine(560, 735, 560, 1070, P(GOLD, a * ks, stroke=6))
                c.drawLine(540, 735, 580, 735, P(GOLD, a * ks, stroke=6))
                c.drawLine(540, 1070, 580, 1070, P(GOLD, a * ks, stroke=6))
            self.pill(c, "u_size", 780, 900, GOLD, ks, a, w=230)
            kh = self.kk(t, "fix3", 3)
            if kh > 0.02:
                hx, hy, hs = 800, 700, 60 * kh * (1 + 0.06 * math.sin(t * 6))
                pth = skia.Path()
                pth.moveTo(hx, hy + hs)
                pth.cubicTo(hx - 2 * hs, hy - 0.2 * hs, hx - 0.7 * hs, hy - 1.4 * hs, hx, hy - 0.5 * hs)
                pth.cubicTo(hx + 0.7 * hs, hy - 1.4 * hs, hx + 2 * hs, hy - 0.2 * hs, hx, hy + hs)
                c.drawPath(pth, P(PINK, a))
        elif ph == "break4":
            self.dark(c, a, "#3B1D1D", "#1C1012")
            kh = self.kk(t, "break4", 0)
            if kh > 0.02:
                add_glow(c, 230, 700, 200, ORG, 0.7 * a * kh)
                c.drawCircle(230, 700, 80 * kh, P(GOLD, a))
                for i in range(10):
                    an = i * math.pi / 5 + t * 0.6
                    c.drawLine(230 + 100 * math.cos(an), 700 + 100 * math.sin(an), 230 + 135 * math.cos(an),
                               700 + 135 * math.sin(an), P(GOLD, a * kh, stroke=8))
            sh = self.u(t, "break4", 1, 2, 0.8)
            cell(c, 640, 920, 0.95, a, level=0.85, size=1.0 - 0.25 * sh, ghost=1.0, col=GL)
            self.pill(c, "u_heat", 230, 880, ORG, kh, a, w=150)
            for j in range(3):
                kj = clamp(sh * 3 - j)
                if kj > 0.02:
                    arrow(c, 860, 760 + 120 * j, 800, 760 + 120 * j, RL, a * kj, w=8, head=20)
        elif ph == "fix4":
            self.dark(c, a)
            kl = self.kk(t, "fix4", 1)
            laptop(c, 540, 860, 0.0001 + 1.2 * kl, a, k1=self.kk(t, "fix4", 2), k2=self.kk(t, "fix4", 3))
            self.pill(c, "u_had", 220, 760, CYAN, self.kk(t, "fix4", 2), a, w=130)
            self.pill(c, "u_now", 220, 930, GOLD, self.kk(t, "fix4", 3), a, w=130)
            kr = self.kk(t, "fix4", 0)
            if kr > 0.02 and kl < 0.5:
                chip(c, 540, 860, 0.9 * kr, a, glow=1.0)
        elif ph == "cta":
            self.dark(c, a, "#1E1B4B")
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            flip = self.kk(t, "cta", 0)
            c.drawRect(R(120, 1000, 840, 30), P("#94A3B8", a))
            for i in range(3):
                x = 260 + 280 * i
                c.drawRRect(rr(x - 110, 880, 220, 120, 14), P("#E5E7EB", a * k))
                c.drawRRect(rr(x - 110, 880, 220, 120, 14), P("#334155", a * k, stroke=5))
                old_, new_ = ("4.99", "3.49") if i == 1 else (("2.50", "1.99") if i == 0 else ("7.25", "6.80"))
                text(c, old_ if flip < 0.5 else new_, x, 962, 58, "#111827", "Poppins-Black", a=a * k)
        elif ph == "stat":
            self.dark(c, a)
            kh = self.kk(t, "stat", 1)
            for i in range(10):
                x = 160 + 190 * (i % 5)
                y = 820 + 220 * (i // 5)
                phone_batt(c, x, y, 0.42, a, level=0.8, t=t)
                if i < 6 and kh > 0.02:
                    c.drawCircle(x + 60, y - 80, 26 * clamp(kh * 3 - i * 0.4), P(RL, a))
        elif ph == "tag":
            self.dark(c, a, "#1E1B4B")
            phone_batt(c, 640, 860, 1.05, a, level=0.01, t=t, pct="1")
            phone_face(c, 640, 680, 1.0, a, sweat=self.kk(t, "tag", 1))
            walker(c, 230, 1110, 1.1, a, t=t, face=1, shirt="#F472B6")
            kb = self.kk(t, "tag", 2)
            if kb > 0.02:
                c.drawRRect(rr(680, 600, 330, 90, 40), P("#F8FAFC", a * kb))
                self.say(c, "u_q", 845, 660, 40, "#0B1220", a=a * kb)


NAME = "battgauge"
EPISODE = BattGauge
