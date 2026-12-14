"""Episode 199 - anti-lock brakes, ABS (STYLE v4, look 3).  Stomp on the brakes on a wet road and the pedal shakes: that is on purpose.
A locked wheel slides and cannot steer; a sensor at each wheel counts how fast it turns and a computer watches all four; when one wheel
slows much faster than the car, a valve in its brake line lets pressure go and the wheel spins up again; a pump pushes the pressure back;
some systems do this about fifteen times a second, which is the shaking in the pedal.  No driving advice, no brand, a made-up car.

Sources (checked Dec 14 2026): Wikipedia "Anti-lock braking system" (prevents the wheels from locking, so the driver keeps more control;
the ECU monitors the rotational speed of each wheel; reduces the pressure to that brake; "Some anti-lock systems can apply or release
braking pressure 15 times per second"; the driver feels a pulsing in the pedal); HowStuffWorks "How Anti-Lock Brakes Work" (speed sensors,
pump, valves, controller; "Some ABS systems can cycle up to 15 times per second"; the pulsing "comes from the rapid opening and closing of
the valves"; a skidding wheel has less traction, keeping wheels turning lets you steer while you stop).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from carbattery import car_side
from differential import car_top
from shampoo import star4

BRK = "#F97316"


def road(c, a, t=0.0, wet=1.0, speed=1.0):
    """A wet road band across the panel with moving lane dashes."""
    c.drawRect(R(50, 960, 980, 240), lin_paint(0, 960, 0, 1200, ["#334155", "#1E293B"], None, a))
    off = (t * 420 * speed) % 200
    for i in range(7):
        x = 50 - off + 200 * i
        c.drawRect(R(x, 1066, 110, 12), P("#E2E8F0", 0.7 * a))
    if wet > 0.02:
        for i in range(6):
            x = 120 + ((i * 173 - t * 260 * speed) % 900)
            c.drawOval(R(x, 1000 + 30 * (i % 3), 120, 16), P("#7DD3FC", 0.35 * wet * a))


def pedal(c, x, y, s, a, press=0.0, shake=0.0, t=0.0, shoe=1.0):
    """A brake pedal from the side with a shoe on it; (x, y) = the pivot at the top."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    jit = 6 * shake * math.sin(t * 95)
    c.translate(x + jit, y)
    c.scale(s, s)
    c.rotate(10 + 14 * press + 3 * shake * math.sin(t * 95))
    c.drawRRect(rr(-14, 0, 28, 240, 12), P("#64748B", a))
    c.drawRRect(rr(-80, 230, 140, 52, 14), P("#1F2937", a))
    for i in range(4):
        c.drawLine(-66 + 34 * i, 240, -66 + 34 * i, 272, P("#475569", a, stroke=6))
    c.drawCircle(0, 0, 22, P("#94A3B8", a))
    if shoe > 0.02:
        sh = skia.Path()
        sh.moveTo(-150, 200)
        sh.quadTo(-60, 170, 40, 206)
        sh.quadTo(90, 222, 80, 236)
        sh.lineTo(-170, 236)
        sh.close()
        c.save()
        c.translate(0, -8)
        c.drawPath(sh, P("#B91C1C", a * shoe))
        c.drawRect(R(-172, 230, 256, 18), P("#F8FAFC", a * shoe))
        c.drawRRect(rr(-210, 120, 90, 110, 30), P("#1D4ED8", a * shoe))
        c.restore()
    c.restore()
    if shake > 0.05:
        for k in (-1, 1):
            for j in range(3):
                xx = x + k * (130 + 22 * j) * s
                c.drawLine(xx, y + 200 * s, xx + 10 * k, y + 250 * s, P(GOLD, 0.8 * shake * a, stroke=6))


def wheel(c, x, y, r, a, ang=0.0, teeth=True, sensor=0.0, hot=0.0, locked=0.0):
    """A wheel from the side with a toothed ring and an optional sensor head; ang in degrees."""
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, P("#111827", a))
    c.drawCircle(x, y, r, P("#374151", a, stroke=10))
    c.drawCircle(x, y, r * 0.62, P("#9CA3AF", a))
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    for i in range(5):
        c.rotate(72)
        c.drawRRect(rr(-9, -r * 0.6, 18, r * 0.42, 8), P("#4B5563", a))
    if teeth:
        n = 24
        for i in range(n):
            an = 2 * math.pi * i / n
            c.drawRect(R(r * 0.36 * math.cos(an) - 5, r * 0.36 * math.sin(an) - 5, 10, 10), P("#F59E0B", a))
    c.drawCircle(0, 0, r * 0.14, P("#E5E7EB", a))
    c.restore()
    if locked > 0.02:
        c.drawCircle(x, y, r + 14, P(RL, 0.8 * locked * a, stroke=8))
    if sensor > 0.02:
        sx, sy = x + r * 0.36 + 34, y - r * 0.36 - 34
        c.drawRRect(rr(sx - 18, sy - 40, 36, 60, 8), P("#22D3EE", a * sensor))
        c.drawLine(sx, sy - 40, sx + 60, sy - 140, P("#22D3EE", 0.9 * a * sensor, stroke=6))
        if hot > 0.02:
            add_glow(c, sx, sy, 50, "#22D3EE", 0.6 * hot * a * sensor)


def ecu(c, x, y, a, lights=(1, 1, 1, 1), alert=-1, k=1.0, t=0.0):
    """The brake computer: a box with four wheel lights; alert = index of a red one."""
    if a <= 0.01 or k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawRRect(rr(-130, -80, 260, 160, 20), P("#0F172A", a))
    c.drawRRect(rr(-130, -80, 260, 160, 20), P(CYAN, 0.9 * a, stroke=5))
    for i in range(4):
        xx = -84 + 56 * i
        col = RL if i == alert else GL
        on = lights[i]
        if i == alert:
            on = 0.5 + 0.5 * math.sin(t * 14)
        c.drawCircle(xx, -10, 18, P(col, a * (0.25 + 0.75 * on)))
    for i in range(6):
        c.drawLine(-110 + 44 * i, 80, -110 + 44 * i, 104, P("#94A3B8", a, stroke=6))
    c.drawLine(-90, 46, 90, 46, P("#334155", a, stroke=8))
    c.restore()


def gauge(c, x, y, r, v, a, col=BRK):
    """A pressure gauge, v 0..1."""
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, P("#F8FAFC", a))
    c.drawCircle(x, y, r, P("#334155", a, stroke=6))
    for i in range(7):
        an = math.radians(150 + 240 * i / 6.0)
        c.drawLine(x + 0.72 * r * math.cos(an), y + 0.72 * r * math.sin(an), x + 0.88 * r * math.cos(an), y + 0.88 * r * math.sin(an),
                   P("#334155", a, stroke=4))
    an = math.radians(150 + 240 * clamp(v))
    c.drawLine(x, y, x + 0.75 * r * math.cos(an), y + 0.75 * r * math.sin(an), P(col, a, stroke=8))
    c.drawCircle(x, y, 10, P("#0F172A", a))


def brake_line(c, a, fill=1.0, valve=0.0, pump=0.0, t=0.0, kv=1.0, kp=1.0):
    """Diagram: master pipe from the left -> valve -> wheel on the right; a pump loop under it."""
    y = 820
    c.drawLine(110, y, 760, y, P("#475569", a, stroke=30))
    c.drawLine(110, y, 110 + 650 * clamp(fill), y, P(BRK, a, stroke=18))
    if kv > 0.02:
        c.save()
        c.translate(440, y)
        c.scale(kv, kv)
        c.drawRRect(rr(-60, -70, 120, 140, 18), P("#1E293B", a))
        c.drawRRect(rr(-60, -70, 120, 140, 18), P(GOLD, a, stroke=6))
        gate = -40 * valve
        c.drawRect(R(-12, -50 + gate, 24, 100), P(GOLD, a))
        c.restore()
        if valve > 0.05:
            for i in range(3):
                ph = (t * 2.2 + i / 3.0) % 1.0
                c.drawCircle(440, y + 80 + 120 * ph, 12, P(BRK, a * valve * (1 - ph)))
    if kp > 0.02:
        c.drawLine(440, y + 80, 440, 1080, P("#475569", 0.8 * a * kp, stroke=16))
        c.drawLine(440, 1080, 250, 1080, P("#475569", 0.8 * a * kp, stroke=16))
        c.drawLine(250, 1080, 250, y + 20, P("#475569", 0.8 * a * kp, stroke=16))
        c.save()
        c.translate(250, 1000)
        c.scale(kp, kp)
        c.drawCircle(0, 0, 64, P("#0F172A", a))
        c.drawCircle(0, 0, 64, P(GL, a, stroke=6))
        c.rotate(t * 720 * pump)
        for i in range(3):
            c.rotate(120)
            c.drawRRect(rr(-8, -52, 16, 46, 6), P(GL, a))
        c.restore()
        if pump > 0.05:
            for i in range(3):
                ph = (t * 2.0 + i / 3.0) % 1.0
                c.drawCircle(250, 960 - 110 * ph, 11, P(BRK, a * pump * (1 - ph)))


class ABS(Build4):
    BUILD_NO = 199
    SEED = 1990
    TITLE = {"en": "ANTI-LOCK BRAKES", "ar_sa": "فرامل ضد الانغلاق"}
    COVER_T = ("closer", 0.55)
    ANCH = {"hook": ["STOMP", "WET", "SHAKES"], "break1": ["BROKEN", "PURPOSE"],
            "fix1": ["PURPOSE", "LOCKED", "HOCKEY", "STEER"], "break2": ["SEE", "WHEELS", "LOCK"],
            "fix2": ["SENSOR", "TURNS", "COMPUTER", "FOUR"], "break3": ["SLOWS", "LOCK"],
            "fix3": ["VALVE", "PRESSURE", "SPINS"], "break4": ["LESS", "STOP"],
            "fix4": ["PUMP", "BACK", "AGAIN", "FIFTEEN"], "cta": ["TAG", "KEYS"],
            "reveal": ["PEDAL", "VALVES", "WORKING"], "stat": ["STEERING", "TURNING"],
            "tag": ["SCARED", "HUMAN"]}
    KEYS = {"ar_sa": {
        ("hook", "STOMP"): "دست", ("hook", "WET"): "مبلول", ("hook", "SHAKES"): "ترجف",
        ("break1", "BROKEN"): "خربانه", ("break1", "PURPOSE"): "قصد",
        ("fix1", "PURPOSE"): "قصد", ("fix1", "LOCKED"): "يقفل", ("fix1", "HOCKEY"): "يتزحلق", ("fix1", "STEER"): "يلف",
        ("break2", "SEE"): "تشوف", ("break2", "WHEELS"): "الكفرات", ("break2", "LOCK"): "بيقفل",
        ("fix2", "SENSOR"): "حساس", ("fix2", "TURNS"): "لفته", ("fix2", "COMPUTER"): "الكمبيوتر", ("fix2", "FOUR"): "الاربعه",
        ("break3", "SLOWS"): "فجاه", ("break3", "LOCK"): "بيقفل",
        ("fix3", "VALVE"): "صمام", ("fix3", "PRESSURE"): "ضغط", ("fix3", "SPINS"): "يرجع",
        ("break4", "LESS"): "اقل", ("break4", "STOP"): "توقف",
        ("fix4", "PUMP"): "مضخه", ("fix4", "BACK"): "ترجع", ("fix4", "AGAIN"): "ثانيه", ("fix4", "FIFTEEN"): "خمستعش",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "TAG"): "القطعه", ("cta", "KEYS"): "مفاتيحك",
        ("reveal", "PEDAL"): "الدواسه", ("reveal", "VALVES"): "الصمامات", ("reveal", "WORKING"): "شغال",
        ("stat", "STEERING"): "تلف", ("stat", "TURNING"): "الكفرات",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SCARED"): "خايفه", ("tag", "HUMAN"): "انسان"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 2)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 2)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 3)], "reveal": [("rv1", None), ("rv2", 2)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["STOMP", "BRAKES", "WET", "SHAKES", "BROKEN", "PURPOSE", "LOCKED", "HOCKEY", "STEER", "WHEELS", "LOCK",
                   "SENSOR", "COMPUTER", "FOUR", "SLOWS", "VALVE", "PRESSURE", "SPINS", "LESS", "STOP", "PUMP", "FIFTEEN",
                   "FOLLOW", "TAG", "KEYS", "PEDAL", "VALVES", "WORKING", "STEERING", "CONGRATS", "YOURSELF", "SCARED", "HUMAN"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["فرامل", "مبلول", "ترجف", "خربانة", "قصد", "يقفل", "يتزحلق", "الكفرات",
                                                    "حساس", "الكمبيوتر", "فجأة", "صمام", "ضغط", "أقل", "مضخة", "خمستعش",
                                                    "تابعنا", "مفاتيحك", "الصمامات", "شغال", "ومبروك", "بنفسك", "خايفة",
                                                    "إنسان"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the tiny tag that finds your lost keys"),
                   "stat": [("15×", "A SECOND, IN SOME SYSTEMS"), ("STEER", "WHILE YOU STOP")],
                   "L": {"name": "ANTI-LOCK BRAKES", "hookc": "WHY DOES THE PEDAL SHAKE?", "c_b1": "BROKEN, OR ON PURPOSE?",
                         "c_f1": "A LOCKED WHEEL SLIDES", "c_f1b": "SLIDING = NO STEERING",
                         "c_b2": "IT CAN'T SEE THE WHEELS", "c_f2": "A SENSOR ON EACH WHEEL", "c_f2b": "A COMPUTER WATCHES ALL 4",
                         "c_b3": "ONE WHEEL SLOWS TOO FAST", "c_f3": "A VALVE LETS PRESSURE GO", "c_f3b": "THE WHEEL SPINS AGAIN",
                         "c_b4": "LESS BRAKING", "c_f4": "A PUMP PUSHES IT BACK", "c_f4b": "UP TO 15 TIMES A SECOND",
                         "rv1": "VALVES OPEN AND CLOSE", "rv2": "SHAKING = WORKING",
                         "tag1": "THE PEDAL IS NOT SCARED", "tag2": "FASTER THAN ANY HUMAN", "u_sens": "SENSOR",
                         "u_valve": "VALVE", "u_pump": "PUMP", "u_lock": "LOCKED", "u_slide": "SLIDING"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: القطعة اللي تلقى مفاتيحك"),
                      "stat": [("15×", "بالثانية في بعض الأنظمة"), ("تلف", "وأنت توقف")],
                      "L": {"name": "فرامل ضد الانغلاق", "hookc": "ليش الدواسة ترجف؟", "c_b1": "خربانة ولا عن قصد؟",
                            "c_f1": "الكفر المقفول يتزحلق", "c_f1b": "يتزحلق = ما يلف",
                            "c_b2": "ما تشوف الكفرات", "c_f2": "حساس في كل كفر", "c_f2b": "كمبيوتر يراقب الأربعة",
                            "c_b3": "كفر بطأ فجأة", "c_f3": "صمام يفك الضغط", "c_f3b": "الكفر يرجع يلف",
                            "c_b4": "فرملة أقل", "c_f4": "مضخة ترجع الضغط", "c_f4b": "لحد 15 مرة بالثانية",
                            "rv1": "صمامات تفتح وتسكر", "rv2": "الرجفة = شغال",
                            "tag1": "الدواسة مو خايفة", "tag2": "أسرع من أي إنسان", "u_sens": "حساس",
                            "u_valve": "صمام", "u_pump": "مضخة", "u_lock": "مقفول", "u_slide": "يتزحلق"}}}

    def _bgr(self, c, a):
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            self._bgr(c, a)
            ks = self.kk(t, "hook", 2)
            road(c, a, t=t, wet=max(self.kk(t, "hook", 1), 0.4), speed=1.0 - 0.6 * self.kk(t, "hook", 0))
            car_side(c, 280, 1000, 1.15, a)
            pedal(c, 860, 640, 1.0, a, press=self.kk(t, "hook", 0), shake=ks, t=t)
        elif ph == "closer":
            self._bgr(c, a)
            road(c, a, t=t, wet=1.0, speed=0.3)
            car_side(c, 300, 1000, 1.2, a, lights=0.6)
            pedal(c, 790, 640, 1.0, a, press=1.0, shake=0.7, t=t)
            for dx, dy, ss_, p_ in ((-380, -230, 0.9, 0.0), (390, -250, 0.8, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            self._bgr(c, a)
            kv = self.kk(t, "reveal", 1)
            pedal(c, 330, 640, 0.9, a, press=1.0, shake=max(self.kk(t, "reveal", 0), kv), t=t)
            v = 0.5 + 0.5 * math.sin(t * 30)
            c.save()
            c.translate(700, 820)
            c.scale(0.9, 0.9)
            c.translate(-440, -820)
            brake_line(c, a, fill=1.0, valve=kv * v, pump=kv, t=t, kv=max(kv, 0.4), kp=max(kv, 0.4))
            c.restore()
            self.tick_at(c, 900, 640, 44, self.kk(t, "reveal", 2), a)
        elif ph == "break1":
            self._bgr(c, a)
            road(c, a, t=t, wet=1.0, speed=0.2)
            car_side(c, 380, 1000, 1.2, a)
            kb = self.kk(t, "break1", 0)
            if kb > 0.02:
                for i in range(3):
                    ph_ = (t * 0.7 + i / 3.0) % 1.0
                    c.drawCircle(300 + 40 * i, 820 - 120 * ph_, 26 + 30 * ph_, P("#94A3B8", 0.5 * kb * (1 - ph_) * a))
            if self.kk(t, "break1", 1) > 0.02:
                self.q(c, t, self.at("break1", 1), 800, 760, 130)
        elif ph == "fix1":
            self._bgr(c, a)
            c.drawRect(R(50, 560, 980, 640), P("#475569", 0.35 * a))
            kl = self.kk(t, "fix1", 1)
            ks = self.kk(t, "fix1", 2)
            slide = self.u(t, "fix1", 1, 3)
            car_top(c, 560 + 120 * slide, 920 - 120 * slide, 0.62, a, rot=8 * slide, skid=ks, t=t, lock=kl)
            # the wanted turn: an arrow that the car does not follow
            kst = self.kk(t, "fix1", 3)
            if kst > 0.02:
                arrow(c, 560, 780, 330, 640, GL, a * kst, w=8, head=22)
                self.xmark_at(c, 330, 640, 40, kst, a)
            self.pill(c, "u_slide", 820, 1120, RL, ks, a, w=200)
        elif ph == "break2":
            self._bgr(c, a)
            ecu(c, 540, 700, a, lights=(0.2, 0.2, 0.2, 0.2), k=max(self.kk(t, "break2", 0), 0.3))
            kw = self.kk(t, "break2", 1)
            for i, x in enumerate((200, 420, 660, 880)):
                wheel(c, x, 1000, 95, a * max(kw, 0.3), ang=t * 300)
            if self.kk(t, "break2", 2) > 0.02:
                self.q(c, t, self.at("break2", 2), 540, 860, 110)
        elif ph == "fix2":
            self._bgr(c, a)
            ksn = self.kk(t, "fix2", 0)
            kc = self.kk(t, "fix2", 2)
            k4 = self.kk(t, "fix2", 3)
            wheel(c, 330, 950, 190, a, ang=t * 260, sensor=ksn, hot=0.5 + 0.5 * math.sin(t * 16))
            self.pill(c, "u_sens", 330, 1170, CYAN, ksn, a, w=180)
            ecu(c, 790, 760, a, lights=(k4, k4, k4, k4) if k4 > 0.02 else (kc, 0, 0, 0), k=kc, t=t)
            if kc > 0.02:
                c.drawLine(480, 730, 660, 760, P("#22D3EE", 0.8 * a * kc, stroke=6))
            if self.kk(t, "fix2", 1) > 0.02:
                text(c, "RPM", 330, 700, 50, CYAN, "Poppins-Black", a=a * self.kk(t, "fix2", 1))
        elif ph == "break3":
            self._bgr(c, a)
            ecu(c, 540, 680, a, lights=(1, 1, 1, 1), alert=2 if self.kk(t, "break3", 0) > 0.5 else -1, t=t)
            kslow = self.u(t, "break3", 0, 1)
            for i, x in enumerate((200, 420, 660, 880)):
                ang = t * 300 if i != 2 else t * 300 * (1 - kslow) + 300 * self.at("break3", 0) * kslow
                wheel(c, x, 1000, 95, a, ang=ang, locked=self.kk(t, "break3", 1) if i == 2 else 0.0)
            self.pill(c, "u_lock", 660, 1160, RL, self.kk(t, "break3", 1), a, w=180)
        elif ph == "fix3":
            self._bgr(c, a)
            kv = self.kk(t, "fix3", 0)
            kp = self.kk(t, "fix3", 1)
            brake_line(c, a, fill=1.0, valve=kp, pump=0.0, t=t, kv=max(kv, 0.05), kp=0.0)
            self.pill(c, "u_valve", 440, 680, GOLD, kv, a, w=170)
            ksp = self.kk(t, "fix3", 2)
            wheel(c, 860, 820, 130, a, ang=t * 340 * ksp, locked=1.0 - ksp)
            gauge(c, 650, 1040, 80, 1.0 - 0.6 * kp, a)
        elif ph == "break4":
            self._bgr(c, a)
            road(c, a, t=t, wet=1.0, speed=0.8)
            car_side(c, 420, 1000, 1.1, a)
            gauge(c, 840, 760, 100, 0.4 - 0.2 * self.kk(t, "break4", 0), a)
            if self.kk(t, "break4", 1) > 0.02:
                ko = self.kk(t, "break4", 1)
                pts = [(260 + 110 * math.cos(math.radians(22.5 + 45 * i)), 740 + 110 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
                poly(c, pts, RL, a * ko)
                c.drawRect(R(190, 725, 140, 30), P("#FFFFFF", a * ko))
        elif ph == "fix4":
            self._bgr(c, a)
            kpm = self.kk(t, "fix4", 0)
            kag = self.kk(t, "fix4", 2)
            cyc = 0.5 + 0.5 * math.sin(t * 22) if kag > 0.5 else self.kk(t, "fix4", 1) * 0.0
            brake_line(c, a, fill=1.0, valve=cyc, pump=kpm, t=t, kv=1.0, kp=max(kpm, 0.05))
            self.pill(c, "u_pump", 250, 1150, GL, kpm, a, w=170)
            gauge(c, 860, 1020, 90, 0.4 + 0.5 * self.kk(t, "fix4", 1) * (1 - 0.6 * cyc), a)
            k15 = self.kk(t, "fix4", 3)
            if k15 > 0.02:
                text(c, "15×", 860, 700, 90, GOLD, "Poppins-Black", a=a * k15)
        elif ph == "cta":
            self._bgr(c, a)
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            from doorcloser import key_icon
            c.save()
            c.translate(540, 880)
            c.scale(k, k)
            c.drawRRect(rr(-90, -90, 180, 180, 40), P("#F8FAFC", a))
            c.drawCircle(0, 0, 40, P("#CBD5E1", a))
            c.drawCircle(-50, -50, 14, P("#0F172A", a))
            c.restore()
            key_icon(c, 640, 1030, 1.2 * self.kk(t, "cta", 1), a, rot=20)
        elif ph == "stat":
            self._bgr(c, a)
            car_top(c, 540, 860, 0.55, a * max(self.kk(t, "stat", 0), 0.4), rot=-12 * self.kk(t, "stat", 0))
            if self.kk(t, "stat", 0) > 0.02:
                arrow(c, 600, 640, 420, 600, GL, a * self.kk(t, "stat", 0), w=8, head=22)
        elif ph == "tag":
            self._bgr(c, a)
            ks = self.kk(t, "tag", 0)
            pedal(c, 330, 650, 1.0, a, press=1.0, shake=0.8, t=t, shoe=0.0)
            if ks > 0.02:
                for dx in (-30, 30):
                    c.drawCircle(330 + dx, 760, 16, P("#F8FAFC", a * ks))
                    c.drawCircle(330 + dx, 762, 7, P("#0F172A", a * ks))
                c.drawLine(300, 800, 360, 800, P("#F8FAFC", a * ks, stroke=6))
            kh = self.kk(t, "tag", 1)
            if kh > 0.02:
                foot = 0.5 + 0.5 * math.sin(t * 5)
                pedal(c, 780, 650, 1.0, a * kh, press=foot, shake=0.0, t=t)
                text(c, "1×", 780, 1120, 64, "#94A3B8", "Poppins-Black", a=a * kh)
                text(c, "15×", 330, 1120, 64, GOLD, "Poppins-Black", a=a * kh)


NAME = "abs"
EPISODE = ABS
