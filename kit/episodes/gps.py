"""Episode 126 - how your phone knows where you are, GPS (about 31 satellites about 20,000 km up each broadcast the exact
time from atomic clocks and where they are; a receiver only listens, it sends nothing; the signal travels at the speed
of light, so its delay gives a distance, about 300 m for every millionth of a second; one distance puts you on a
circle, more satellites cross at one point; the phone's own clock is a cheap quartz one, so a fourth satellite solves
for the clock error; orbiting clocks run about 38 millionths of a second a day fast (relativity), and uncorrected the
position would drift about 10 km a day; GPS.gov, Britannica, Ohio State's Richard Pogge via plus.maths.org,
HowStuffWorks).  v2 look, look-3 finish. A plain phone, no app or brand, hands only.

Sets: street (hook: a phone's map with a blue dot, the picture rises to clocks on satellites sending time down; break1:
nothing goes up, "how?"; cta; closer, for the cover), orbit (fix1: the Earth with about thirty satellites, each with an
atomic clock), measure (break2: a tape measure flops long before space; fix2: a time signal leaves at 12:00:00.000 and
arrives late, late = far, a far satellite later than a near one), map (break3: one distance is a circle of maybe-yous;
fix3: three circles cross at one spot; break4: the cheap clock grows every circle, they miss by 300 m; fix4: a fourth
satellite and the clock is fixed; reveal: four delays, four circles, one spot: you), clocks (stat: the clock up there
runs fast, the dot drifts ten km a day unfixed), corner (tag: someone spinning on a street corner to find the way).
"""
from v2_base import *  # noqa: F401,F403
from phone import phone, satellite, earth, mini_clock  # noqa: E402

DOT = "#3B82F6"
SIG = "#FDE047"
CIRC = ("#22D3EE", "#F472B6", "#A3E635", "#FB923C")
SKIN = ("#E8B48A", "#C68E62", "#F3CBA5")
P0 = (540, 800)                                    # where you are on the map set
SATS = ((170, 430), (930, 470), (250, 1170), (900, 1130))


def blue_dot(c, x, y, t, s=1.0, a=1.0):
    if a <= 0:
        return
    u = (t * 0.9) % 1.0
    c.drawCircle(x, y, (24 + 60 * u) * s, P(DOT, 0.5 * (1 - u) * a))
    c.drawCircle(x, y, 26 * s, P("#FFFFFF", a))
    c.drawCircle(x, y, 18 * s, P(DOT, a))


def clock_face(c, x, y, r, t, rate=1.0, a=1.0, col="#F8FAFC", ring=SIG):
    """A round clock face with a sweeping second hand (rate = how fast it runs)."""
    if a <= 0:
        return
    c.drawCircle(x, y, r, P(col, a))
    c.drawCircle(x, y, r, P(ring, a, stroke=max(3, r * 0.1)))
    for k in range(12):
        an = k / 12 * math.tau
        c.drawLine(x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78, x + math.cos(an) * r * 0.9,
                   y + math.sin(an) * r * 0.9, P("#334155", a, stroke=max(2, r * 0.04)))
    an = t * rate * math.tau / 2
    c.drawLine(x, y, x + math.sin(an) * r * 0.8, y - math.cos(an) * r * 0.8, P(WARN, a, stroke=max(2, r * 0.05)))
    c.drawLine(x, y, x + math.sin(an / 60) * r * 0.55, y - math.cos(an / 60) * r * 0.55, P("#0F172A", a, stroke=max(3, r * 0.08)))
    c.drawCircle(x, y, r * 0.07, P("#0F172A", a))


def city_map(c, t, a=1.0):
    """A top-down city: blocks, streets, a park and a river (the whole content area)."""
    c.drawRect(R(0, 0, W, 1260), P("#1F2A37", a))
    for i in range(-1, 9):
        for j in range(-1, 12):
            x, y = 40 + i * 130, 230 + j * 105
            c.drawRRect(rr(x + 12, y + 12, 106, 81, 10), P("#2D3B4E" if (i + j) % 4 else "#344559", a))
    c.drawRRect(rr(312, 572, 236, 186, 20), P("#2F5D3A", a))                      # a park
    rv = skia.Path()
    rv.moveTo(-20, 1060)
    rv.cubicTo(300, 980, 600, 1180, 1100, 1020)
    c.drawPath(rv, P("#1E4E79", a, stroke=56))
    av = skia.Path()
    av.moveTo(-20, 300)
    av.lineTo(1100, 1200)
    c.drawPath(av, P("#475569", a, stroke=14))


def hand_phone(c, x, y, h, t, inner=None, glow=0.0):
    """A hand holding a phone upright (screen towards us), phone centre (x, y), height h."""
    w = h * 0.48
    c.drawRRect(rr(x - w * 0.62, y + h * 0.22, w * 1.24, h * 0.5, w * 0.4), P(SKIN[1]))          # palm
    phone(c, x, y, h, t, content="map", inner=inner, glow=glow)
    c.drawRRect(rr(x - w * 0.62, y + h * 0.3, w * 0.3, h * 0.36, w * 0.15), P(SKIN[0]))           # fingers wrap
    c.drawRRect(rr(x + w * 0.38, y + h * 0.12, w * 0.26, h * 0.3, w * 0.13), P(SKIN[0]))          # thumb


class GPS(EpisodeV2):
    BUILD_NO = 126
    LOOK = 3
    FIRST_SET = "street"
    CLEAR = "#060A18"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "GPS", "ar_sa": "الجي بي إس"}
    EMPH = {"en": ["PHONE", "LISTENING", "CLOCKS", "SPACE", "NEVER", "WHERE", "THIRTY", "SATELLITES", "EXACT", "ATOMIC",
                   "DISTANCES", "TAPE", "LATE", "LIGHT", "FAR", "PLACE", "CIRCLE", "CROSS", "CHEAP", "MILLIONTH",
                   "300", "FOURTH", "FIX", "FOLLOW", "GOLF", "DIMPLES", "DELAY", "FOUR", "YOU", "EINSTEIN", "DRIFT",
                   "TEN", "CONGRATS", "GPS", "YOURSELF", "SPIN", "WALK"],
            "ar_sa": ["جوالك", "يسمع", "ساعات", "الفضاء", "يرسل", "وين", "ثلاثين", "قمر", "بالضبط", "مسافات", "متر",
                      "تأخرت", "إشارة", "بعيد", "دايرة", "تتقاطع", "رخيصة", "مليون", "مية", "رابع", "يصلّح", "تابعنا",
                      "الجولف", "تأخير", "وأربع", "عندك", "أسرع", "عشرة", "مبروك", "بنفسك", "تلف", "الطريق"]}
    KEYS = {"ar_sa": {
        ("hook", "PHONE"): "جوالك", ("hook", "LISTENING"): "يسمع", ("hook", "CLOCKS"): "ساعات", ("hook", "SPACE"): "الفضاء",
        ("break1", "NEVER"): "يرسل", ("break1", "SENDS"): "شي", ("break1", "HOW"): "كيف", ("break1", "WHERE"): "وين",
        ("fix1", "THIRTY"): "ثلاثين", ("fix1", "SATELLITES"): "قمر", ("fix1", "EXACT"): "الوقت", ("fix1", "ATOMIC"): "بالضبط",
        ("break2", "DISTANCES"): "مسافات", ("break2", "TAPE"): "متر",
        ("fix2", "LATE"): "تاخرت", ("fix2", "SIGNAL"): "اشاره", ("fix2", "LIGHT"): "التاخير", ("fix2", "FAR"): "بعيد",
        ("break3", "PLACE"): "تكفي", ("break3", "ANYWHERE"): "مكان", ("break3", "CIRCLE"): "دايره",
        ("fix3", "MORE"): "اكثر", ("fix3", "CROSS"): "تتقاطع",
        ("break4", "CHEAP"): "رخيصه", ("break4", "MILLIONTH"): "مليون", ("break4", "300"): "مية",
        ("fix4", "FOURTH"): "رابع", ("fix4", "FIX"): "يصلح",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "GOLF"): "الجولف",
        ("reveal", "TIMES"): "يحسب", ("reveal", "DELAY"): "تاخير", ("reveal", "FOUR"): "واربع", ("reveal", "YOU"): "عندك",
        ("stat", "CLOCKS"): "الساعات", ("stat", "EINSTEIN"): "اسرع", ("stat", "DRIFT"): "عشره",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SATELLITES"): "الاقمار", ("tag", "SPIN"): "تلف", ("tag", "WALK"): "الطريق"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a golf ball, dimples and all"),
                   "stat": [("4", "SATELLITES FOR ONE SPOT"), ("+", "CLOCKS UP THERE RUN FAST"), ("10 km", "A DAY OF DRIFT, UNFIXED")],
                   "L": {"clocks": "CLOCKS IN SPACE", "listen": "IT ONLY LISTENS", "never": "IT SENDS NOTHING",
                         "how": "SO HOW DOES IT KNOW?", "thirty": "ABOUT 30 SATELLITES", "atomic": "AN ATOMIC CLOCK EACH",
                         "time": "SENDING THE EXACT TIME", "tape": "NO TAPE MEASURE TO SPACE", "sent": "SENT 12:00:00.000",
                         "got": "ARRIVED 12:00:00.067", "late": "LATE = FAR", "near": "NEAR", "far": "FAR",
                         "circle": "YOU COULD BE ANYWHERE ON IT", "cross": "WHERE THEY CROSS: YOU",
                         "cheap": "A CHEAP CLOCK", "miss": "OFF BY 300 m", "fourth": "A FOURTH SATELLITE",
                         "fixed": "CLOCK FIXED", "you": "YOU", "fast": "UP THERE: A LITTLE FAST",
                         "ground": "DOWN HERE", "drift": "10 km A DAY", "name": "GPS", "which": "WHICH WAY?",
                         "einstein": "AS EINSTEIN SAID"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كورة الجولف"),
                      "stat": [("4", "أقمار لنقطة وحدة"), ("+", "الساعات فوق أسرع"), ("10", "كيلو باليوم بدون تصليح")],
                      "L": {"clocks": "ساعات في الفضاء", "listen": "يسمع بس", "never": "ما يرسل شي",
                            "how": "كيف يعرف وين أنت؟", "thirty": "حوالي ثلاثين قمر", "atomic": "ساعة دقيقة جدًا",
                            "time": "يرسل الوقت بالضبط", "tape": "ما فيه متر للفضاء", "sent": "طلعت 12:00:00.000",
                            "got": "وصلت 12:00:00.067", "late": "تأخير = بعيد", "near": "قريب", "far": "بعيد",
                            "circle": "ممكن تكون أي مكان عليها", "cross": "وين تتقاطع: هناك أنت",
                            "cheap": "ساعة رخيصة", "miss": "غلطة 300 متر", "fourth": "قمر رابع",
                            "fixed": "الساعة تصلّحت", "you": "أنت", "fast": "فوق: أسرع شوي",
                            "ground": "تحت", "drift": "10 كيلو باليوم", "name": "الجي بي إس", "which": "وين أروح؟",
                            "einstein": "مثل ما قال آينشتاين"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "phone": ("hook", "PHONE", 0.1), "listening": ("hook", "LISTENING", 0.4), "clocks": ("hook", "CLOCKS", 0.7),
            "space": ("hook", "SPACE", 0.9),
            "never": ("break1", "NEVER", 0.1), "sends": ("break1", "SENDS", 0.25), "how": ("break1", "HOW", 0.6),
            "where": ("break1", "WHERE", 0.85),
            "thirty": ("fix1", "THIRTY", 0.1), "sats": ("fix1", "SATELLITES", 0.2), "exact": ("fix1", "EXACT", 0.6),
            "atomic": ("fix1", "ATOMIC", 0.85),
            "distances": ("break2", "DISTANCES", 0.3), "tape": ("break2", "TAPE", 0.8),
            "late": ("fix2", "LATE", 0.2), "signal": ("fix2", "SIGNAL", 0.35), "light": ("fix2", "LIGHT", 0.6),
            "far": ("fix2", "FAR", 0.95),
            "place": ("break3", "PLACE", 0.2), "anywhere": ("break3", "ANYWHERE", 0.6), "circle": ("break3", "CIRCLE", 0.9),
            "more": ("fix3", "MORE", 0.3), "cross": ("fix3", "CROSS", 0.7),
            "cheap": ("break4", "CHEAP", 0.25), "millionth": ("break4", "MILLIONTH", 0.5), "m300": ("break4", "300", 0.85),
            "fourth": ("fix4", "FOURTH", 0.3), "fix": ("fix4", "FIX", 0.7),
            "follow": ("cta", "FOLLOW", 0.1), "golf": ("cta", "GOLF", 0.7),
            "times": ("reveal", "TIMES", 0.1), "delay": ("reveal", "DELAY", 0.3), "four": ("reveal", "FOUR", 0.6),
            "you": ("reveal", "YOU", 0.95),
            "s1": ("stat", "CLOCKS", 0.1), "s2": ("stat", "EINSTEIN", 0.4), "s3": ("stat", "DRIFT", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "sats2": ("tag", "SATELLITES", 0.1), "spin": ("tag", "SPIN", 0.6), "walk": ("tag", "WALK", 0.95)})
        T["space1"] = max(T["space"], T["clocks"] + 0.3)
        T["where1"] = max(T["where"], T["how"] + 0.3)
        T["atomic1"] = max(T["atomic"], T["exact"] + 0.3)
        T["tape1"] = max(T["tape"], T["distances"] + 0.5)
        T["far1"] = max(T["far"], T["light"] + 0.4)
        T["circle1"] = max(T["circle"], T["anywhere"] + 0.3)
        T["cross1"] = max(T["cross"], T["more"] + 0.5)
        T["m3001"] = max(T["m300"], T["millionth"] + 0.4)
        T["fix1"] = max(T["fix"], T["fourth"] + 0.5)
        T["you1"] = max(T["you"], T["four"] + 0.4)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["spin1"] = max(T["spin"], T["sats2"] + 0.5)
        self.cut(s("fix1") - 0.12, "orbit", 1)
        self.cut(s("break2") - 0.12, "measure", -1)
        self.cut(s("break3") - 0.12, "map", 1)
        self.cut(s("cta") - 0.12, "street", -1)
        self.cut(s("reveal") - 0.12, "map", 1)
        self.cut(s("stat") - 0.12, "clocks", -1)
        self.cut(s("closer") - 0.12, "street", 1)
        self.cut(s("tag") - 0.2, "corner", -1)
        self.spans = [(T["where1"], T["atomic1"]), (T["tape1"], T["far1"]), (T["circle1"], T["cross1"]),
                      (T["m3001"], T["fix1"])]
        self.shakes = [(T["space1"], 0.3, 5), (T["where1"], 0.3, 5), (T["atomic1"], 0.25, 4), (T["tape1"], 0.3, 6),
                       (T["far1"], 0.25, 4), (T["circle1"], 0.3, 5), (T["cross1"], 0.3, 5), (T["m3001"], 0.35, 6),
                       (T["fix1"], 0.3, 5), (T["you1"], 0.35, 6), (s("closer") + 0.2, 0.3, 5), (T["spin1"], 0.3, 5)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1430", "#060A18"])

    def floor(self, c, top="#0B1430"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def night(self, c, t):
        vrect(c, 0, 0, W, 1260, ["#02040F", "#0B1430", "#24306B"], [0.0, 0.55, 1.0])
        v2.stars(c, W, 1100, t, 0.9)

    # ------------------------------------------------------------------ set: street (hook, break1, cta, closer)
    def draw_street(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        warm = 1.0 if ph == "closer" else 0.0
        self.post.light, self.post.rays, self.post.dust = (540, 280), 0.45, 0.2
        self.night(c, t)
        skyline_night(c, -40, W + 40, base_y=1180, seed=5, hmin=160, hmax=420, t=t)
        sats = ((190, 380, -20), (540, 300, 10), (890, 390, 25))
        hx, hy, hh = 540, 940, 560
        z = lerp(2.1, 1.0, e_io(prog(t, T["listening"] - 0.2, T["clocks"] + 0.3))) if ph == "hook" else 1.0
        c.save()
        c.translate(hx, hy - 60)
        c.scale(z, z)
        c.translate(-hx, -(hy - 60))
        for i, (x, y, ang) in enumerate(sats):                                # satellites with clocks
            satellite(c, x, y, 0.9, ang + 8 * math.sin(t * 0.7 + i), glow=0.3)
            clock_face(c, x + 70, y - 50, 32, t + i * 0.3)
        sk = prog(t, T["clocks"] - 0.3, T["clocks"] + 0.2) if ph == "hook" else 1.0
        for i, (x, y, ang) in enumerate(sats):                                # time signals coming down
            for j in range(3):
                u = (t * 0.7 + j / 3 + i * 0.13) % 1.0
                px_, py_ = lerp(x, hx, u), lerp(y + 40, hy - hh * 0.3, u)
                c.drawCircle(px_, py_, 10 + 6 * (1 - u), P(SIG, 0.85 * sk * (1 - 0.5 * u)))
            dashed(c, x, y + 40, hx, hy - hh * 0.3, SIG, 3, 14, 12, -t * 40, 0.35 * sk)
        hand_phone(c, hx, hy, hh, t, inner=lambda c_, sx, sy, sw, sh: blue_dot(c_, sx + sw * 0.5, sy + sh * 0.45, t, 0.9),
                   glow=0.4 * warm)
        c.restore()
        if ph == "break1":
            nk = prog(t, T["never"] - 0.2, T["sends"] + 0.2)                 # nothing goes up
            if nk > 0:
                ax = hx + 300
                c.drawLine(ax, hy - 200, ax, hy - 420, P("#F8FAFC", nk, stroke=10))
                arrow = skia.Path()
                arrow.moveTo(ax - 36, hy - 400)
                arrow.lineTo(ax, hy - 460)
                arrow.lineTo(ax + 36, hy - 400)
                c.drawPath(arrow, P("#F8FAFC", nk, stroke=10))
                xk = prog(t, T["sends"], T["sends"] + 0.3)
                c.drawLine(ax - 60, hy - 400, ax + 60, hy - 280, P(WARN, xk, stroke=14))
                c.drawLine(ax + 60, hy - 400, ax - 60, hy - 280, P(WARN, xk, stroke=14))
        self.floor(c, "#24306B")

    def ui_street(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 470, "clocks", T["clocks"] - 0.1, s("break1") + 0.1, accent=SIG, size=48)
        elif ph == "break1":
            self.chip(540, 470, "never", T["never"] - 0.1, T["where1"] - 0.2, accent=WARN, size=44)
            self.chip(540, 470, "how", T["where1"] - 0.2, s("fix1") - 0.12, accent=DOT, size=48)
            self.badge("alert", T["where1"], s("fix1") - 0.2, x=920, y=600)
        elif ph == "closer":
            self.chip(540, 470, "name", s("closer") + 0.2, self.duration + 1, accent=SIG, size=56)

    # ------------------------------------------------------------------ set: orbit (fix1)
    def draw_orbit(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (880, 300), 0.4, 0.2
        vrect(c, 0, 0, W, 1260, ["#02040F", "#050A1F", "#0B1430"], [0.0, 0.6, 1.0])
        v2.stars(c, W, 1260, t, 1.0)
        ex, ey, er = 540, 800, 230
        earth(c, ex, ey, er, spin=t * 0.05)
        nk = prog(t, T["thirty"] - 0.3, T["sats"] + 0.4)
        n = int(30 * nk)
        for i in range(30):                                                    # six orbit planes, five each
            pl, k = i % 6, i // 6
            tilt = math.radians(-60 + pl * 24)
            ang = t * 0.25 + k / 5 * math.tau + pl * 0.7
            rx, ry = 420, 140
            x0, y0 = math.cos(ang) * rx, math.sin(ang) * ry
            x = ex + x0 * math.cos(tilt) - y0 * math.sin(tilt)
            y = ey + x0 * math.sin(tilt) + y0 * math.cos(tilt)
            behind = math.sin(ang) < 0 and math.hypot(x - ex, y - ey) < er
            if i < n and not behind:
                satellite(c, x, y, 0.32, math.degrees(ang))
                u = (t * 1.0 + i * 0.37) % 1.0
                c.drawCircle(x, y, 14 + 30 * u, P(SIG, 0.5 * (1 - u) * prog(t, T["exact"] - 0.2, T["exact"] + 0.2)))
        ak = prog(t, T["atomic1"] - 0.3, T["atomic1"] + 0.2)
        if ak > 0:                                                             # one up close: its atomic clock
            c.drawCircle(820, 560, 150 * ak, P("#0F172A", 0.85))
            c.drawCircle(820, 560, 150 * ak, P(SIG, ak, stroke=5))
            satellite(c, 790, 600, 1.3 * ak, 12)
            clock_face(c, 880, 500, 46 * ak, t, a=ak)
        self.floor(c)

    def ui_orbit(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "thirty", T["thirty"] - 0.1, T["exact"] - 0.1, accent=SIG, size=46)
        self.chip(540, 300, "time", T["exact"] - 0.1, T["atomic1"] - 0.2, accent=SIG, size=44)
        self.chip(540, 300, "atomic", T["atomic1"] - 0.2, s("break2") - 0.12, accent=GOOD, size=44)
        self.badge("check", T["atomic1"] + 0.2, s("break2") - 0.15, x=200, y=1120)

    # ------------------------------------------------------------------ set: measure (break2, fix2)
    def draw_measure(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.4, 0.25
        self.night(c, t)
        c.drawRect(R(0, 1120, W, 140), P("#1E293B"))                           # the ground
        if ph == "break2":
            satellite(c, 760, 330, 0.9, 15, glow=0.3)
            u = e_out(prog(t, s("break2") + 0.1, T["tape1"] - 0.3))           # a tape measure reaching up, then flopping
            flop = e_in(prog(t, T["tape1"] - 0.3, T["tape1"] + 0.4))
            c.drawRRect(rr(300, 1040, 140, 110, 24), P("#FACC15"))
            c.drawCircle(370, 1095, 30, P("#1F2937"))
            length = 600 * u
            ang = math.radians(-90 + 120 * flop)
            x1, y1 = 400 + math.cos(ang) * length, 1050 + math.sin(ang) * length
            c.drawLine(400, 1050, x1, y1, P("#FDE68A", 1, stroke=22))
            for k in range(int(length / 40)):
                q = k * 40 / max(1, length)
                c.drawLine(lerp(400, x1, q) - 10, lerp(1050, y1, q), lerp(400, x1, q) + 10, lerp(1050, y1, q),
                           P("#1F2937", 1, stroke=3))
        else:
            ph_x, ph_y = 540, 1060
            phone(c, ph_x, ph_y, 240, t, content="map")
            sats = ((300, 520, 0.0), (820, 330, 0.25))                         # a near and a far satellite
            for i, (x, y, extra) in enumerate(sats):
                satellite(c, x, y, 0.8, 10, glow=0.2)
                t0 = T["signal"] - 0.1
                u = clamp((t - t0) / (0.9 + extra * 2.4))
                if t > t0:
                    px_, py_ = lerp(x, ph_x, u), lerp(y + 40, ph_y - 120, u)
                    c.drawLine(x, y + 40, px_, py_, P(SIG, 0.5, stroke=4))
                    if u < 1:
                        c.drawCircle(px_, py_, 16, P(SIG))
                        add_glow(c, px_, py_, 40, SIG, 0.6)
                    else:
                        add_glow(c, ph_x, ph_y - 120, 60, SIG, 0.5 * (1 - prog(t, t0 + 1.0 + extra * 2.4, t0 + 2.0 + extra * 2.4)))
            self.ui["near"] = (300, 470)
            self.ui["far"] = (820, 280)
        self.floor(c, "#1E293B")

    def ui_measure(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 300, "tape", T["tape1"] - 0.3, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["tape1"], s("fix2") - 0.2, x=920, y=1060)
            self.red(T["tape1"], 1.0)
        else:
            self.chip(270, 640, "sent", T["late"] - 0.1, s("break3") - 0.12, accent=SIG, size=26)
            self.chip(780, 880, "got", T["signal"] + 1.0, s("break3") - 0.12, accent=DOT, size=26)
            nx, ny = self.ui.get("near", (300, 470))
            fx_, fy_ = self.ui.get("far", (820, 280))
            self.chip(nx, ny - 70, "near", T["light"] - 0.2, s("break3") - 0.12, accent=GOOD, size=30)
            self.chip(fx_ - 200, fy_, "far", T["light"], s("break3") - 0.12, accent="#FB923C", size=30)
            self.chip(540, 1180, "late", T["far1"] - 0.2, s("break3") - 0.12, accent=HILITE, size=46)
            self.badge("check", T["far1"], s("break3") - 0.15, x=920, y=1060)

    # ------------------------------------------------------------------ set: map (break3, fix3, break4, fix4, reveal)
    def circles(self, c, t, ks, err=0.0, a=1.0, fixed=False):
        """Distance circles from the satellites' ground points; err grows every one (the cheap clock)."""
        for i, k in enumerate(ks):
            if k <= 0:
                continue
            sx, sy = SATS[i]
            r = math.hypot(P0[0] - sx, P0[1] - sy) + err
            pth = skia.Path()
            pth.addArc(R(sx - r, sy - r, 2 * r, 2 * r), -90, 360 * e_io(clamp(k)))
            c.drawPath(pth, P(CIRC[i], 0.85 * a, stroke=7))
            satellite(c, sx, sy, 0.55, 10 + i * 20, glow=0.4 * k)

    def draw_map(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.35, 0.15
        city_map(c, t)
        c.drawRect(R(0, 0, W, 1260), P("#000000", 0.25))
        px, py = P0
        if ph == "break3":
            k1 = prog(t, s("break3"), T["place"] + 0.4)
            self.circles(c, t, [k1])
            qk = prog(t, T["anywhere"] - 0.2, T["circle1"])
            if qk > 0:                                                     # maybe here, maybe there
                sx, sy = SATS[0]
                r = math.hypot(px - sx, py - sy)
                for j in range(7):
                    an = math.radians(-20 + j * 16 + 6 * math.sin(t * 2 + j))
                    x, y = sx + math.cos(an) * r, sy + math.sin(an) * r
                    if 60 < x < 1020 and 300 < y < 1220:
                        text(c, "?", x, y + 22, 64, CIRC[0], "Poppins-Black", a=qk)
        elif ph == "fix3":
            k2 = prog(t, s("fix3"), T["more"] + 0.3)
            k3 = prog(t, T["more"], T["cross1"] - 0.2)
            self.circles(c, t, [1.0, k2, k3])
            ck = prog(t, T["cross1"] - 0.2, T["cross1"] + 0.3)
            if ck > 0:
                add_glow(c, px, py, 120, HILITE, 0.8 * ck)
                blue_dot(c, px, py, t, 1.2, a=ck)
        elif ph == "break4":
            ek = e_io(prog(t, T["cheap"], T["m3001"]))
            self.circles(c, t, [1.0, 1.0, 1.0], err=90 * ek)
            if ek > 0:                                                     # they miss: a gap where you were
                c.drawCircle(px, py, 70 * ek, P(WARN, ek, stroke=6))
            wk = prog(t, T["cheap"] - 0.3, T["cheap"] + 0.2)
            if wk > 0:                                                     # a cheap watch
                c.drawRRect(rr(780, 330, 60, 240, 20), P("#64748B", wk))
                clock_face(c, 810, 450, 70 * wk, t, rate=1.3, a=wk, col="#FEF3C7", ring=WARN)
        elif ph == "fix4":
            k4 = prog(t, s("fix4"), T["fourth"] + 0.3)
            fk = e_io(prog(t, T["fourth"] + 0.2, T["fix1"]))
            self.circles(c, t, [1.0, 1.0, 1.0, k4], err=90 * (1 - fk))
            clock_face(c, 810, 450, 70, t, a=1.0, col="#ECFDF5", ring=mix(WARN, GOOD, fk))
            if fk > 0.9:
                blue_dot(c, px, py, t, 1.2)
        else:                                                              # reveal: four delays, four circles, you
            ks = [prog(t, T["delay"] - 0.3 + i * 0.25, T["delay"] + 0.2 + i * 0.25) for i in range(4)]
            for i, (sx, sy) in enumerate(SATS):                           # signals down the lines
                if ks[i] > 0:
                    for j in range(2):
                        u = (t * 0.8 + j / 2 + i * 0.2) % 1.0
                        c.drawCircle(lerp(sx, px, u), lerp(sy, py, u), 9, P(SIG, 0.8 * ks[i]))
            self.circles(c, t, ks)
            yk = prog(t, T["you1"] - 0.2, T["you1"] + 0.3)
            blue_dot(c, px, py, t, 1.0 + 0.4 * yk, a=max(yk, 0.3))
            if yk > 0:
                add_glow(c, px, py, 160, DOT, 0.7 * yk)
        self.floor(c, "#1F2A37")

    def ui_map(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        px, py = P0
        if ph == "break3":
            self.chip(540, 300, "circle", T["anywhere"] - 0.2, s("fix3") - 0.12, accent=CIRC[0], size=40)
            self.badge("alert", T["circle1"], s("fix3") - 0.2, x=920, y=1160)
        elif ph == "fix3":
            self.chip(540, 300, "cross", T["cross1"] - 0.2, s("break4") - 0.12, accent=HILITE, size=44)
            self.badge("check", T["cross1"] + 0.2, s("break4") - 0.15, x=920, y=1160)
        elif ph == "break4":
            self.chip(540, 300, "cheap", T["cheap"] - 0.1, T["m3001"] - 0.2, accent=WARN, size=46)
            self.label(px + 50, py, 760, 980, "miss", T["m3001"] - 0.2, s("fix4") - 0.12, accent=WARN, size=38)
            self.badge("alert", T["m3001"], s("fix4") - 0.2, x=920, y=1160)
            self.red(T["m3001"], 1.0)
        elif ph == "fix4":
            self.chip(540, 300, "fourth", T["fourth"] - 0.2, T["fix1"] - 0.1, accent=CIRC[3], size=46)
            self.chip(540, 300, "fixed", T["fix1"] - 0.1, s("cta") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["fix1"], s("cta") - 0.15, x=920, y=1160)
        else:
            self.label(px, py, 760, 980, "you", T["you1"] - 0.2, s("stat") - 0.1, accent=DOT, size=48)

    # ------------------------------------------------------------------ set: clocks (stat)
    def draw_clocks(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.4, 0.2
        self.night(c, t)
        earth(c, 540, 1500, 700, spin=t * 0.02)
        satellite(c, 780, 680, 1.0, 12, glow=0.4)
        fk = prog(t, T["s1"] - 0.3, T["s1"] + 0.2)
        clock_face(c, 780, 860, 80, t, rate=1.0 + 0.12 * fk, a=1.0, ring=WARN)          # up there: a little fast
        clock_face(c, 300, 1000, 80, t, rate=1.0, a=1.0, ring=GOOD)                     # down here
        dk = prog(t, T["s3"] - 0.3, T["s3"] + 1.2)
        if dk > 0:                                                                       # the dot drifts away
            c.drawRRect(rr(140, 640, 320, 200, 20), P("#1F2A37"))
            for j in range(4):
                c.drawLine(160, 680 + j * 40, 440, 680 + j * 40, P("#475569", 1, stroke=4))
            x = lerp(200, 400, dk)
            c.drawLine(200, 740, x, 740, P(WARN, 1, stroke=5))
            blue_dot(c, x, 740, t, 0.8)
        self.ui["up"] = (780, 860)
        self.ui["down"] = (300, 1000)
        self.floor(c, "#24306B")

    def ui_clocks(self, c, t, tw):
        T, s = self.T, self.tl.s
        ux, uy = self.ui.get("up", (780, 860))
        dx, dy = self.ui.get("down", (300, 1000))
        self.chip(ux, uy + 120, "fast", T["s1"], s("closer") - 0.1, accent=WARN, size=30)
        self.chip(dx, dy + 120, "ground", T["s1"], s("closer") - 0.1, accent=GOOD, size=30)
        self.chip(540, 1190, "einstein", T["s2"] - 0.1, s("closer") - 0.1, accent=SIG, size=36)
        self.chip(300, 600, "drift", T["s3"], s("closer") - 0.1, accent=WARN, size=32)

    # ------------------------------------------------------------------ set: corner (tag)
    def draw_corner(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (820, 360), 0.45, 0.25
        self.night(c, t)
        skyline_night(c, -40, W + 40, base_y=1100, seed=9, hmin=300, hmax=700, t=t)
        c.drawRect(R(0, 1100, W, 160), P("#334155"))
        c.drawLine(0, 1100, W, 1100, P("#94A3B8", 1, stroke=6))
        c.drawLine(820, 1100, 820, 600, P("#64748B", 1, stroke=12))                     # a street sign pole
        c.drawRRect(rr(820, 600, 200, 50, 8), P("#16A34A"))
        c.drawRRect(rr(640, 670, 180, 50, 8), P("#16A34A"))
        for k in range(3):                                                               # tiny satellites above
            satellite(c, 200 + k * 300, 330 + (k % 2) * 60, 0.45, 15 * k)
        sk = prog(t, T["spin1"] - 0.3, T["spin1"]) if t < T["spin1"] + 2.4 else 1.0
        face = 1 if int((t - s("tag")) * 3 * max(sk, 0.0001)) % 2 == 0 or sk <= 0 else -1
        person(c, 470, 1120, 380, "#2563EB", t, pose="look", face=face, skin=SKIN[0], hair="#2B2118")
        if sk > 0:                                                                       # circling arrows
            for j in range(2):
                an = t * 4 + j * math.pi
                c.drawArc(R(300, 980, 340, 120), math.degrees(an), 120, False, P(SIG, sk, stroke=8))
        self.floor(c, "#334155")

    def ui_corner(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 470, "which", T["spin1"] - 0.2, self.duration + 1, accent=SIG, size=52)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (T["listening"], sfx.whoosh(0.6, True, 61), -10),
              (T["clocks"], sfx.tick(), -8), (T["clocks"] + 0.5, sfx.tick(), -8), (T["space1"], sfx.ding(), -8)]
        ev += [(T["sends"], sfx.buzz(0.3), -10), (T["where1"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, True, 62), -6), (T["sats"], sfx.sparkle(0.8, 10, 63), -12),
               (T["atomic1"], sfx.ding(), -8), (T["atomic1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, False, 64), -6), (s("break2") + 0.2, sfx.whirr(1.2, 200.0, 320.0, 65), -14),
               (T["tape1"], sfx.creak(0.6, 66), -8), (T["tape1"] + 0.3, sfx.thud(0.4, 67), -8)]
        ev += [(T["signal"], sfx.beep(1800.0, 0.08), -12), (T["signal"] + 0.9, sfx.beep(1800.0, 0.08), -12),
               (T["signal"] + 1.5, sfx.beep(1400.0, 0.08), -12), (T["far1"], sfx.ding(), -8), (T["far1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 68), -6), (T["circle1"], sfx.womp(), -8)]
        ev += [(T["more"], sfx.pop(69), -6), (T["cross1"], sfx.ding(), -6), (T["cross1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["cheap"], sfx.tick(), -8), (T["m3001"], sfx.alarm(2, 800.0), -14)]
        ev += [(T["fourth"], sfx.pop(70), -6), (T["fix1"], sfx.ding(), -6), (T["fix1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["delay"], sfx.beep(1600.0, 0.06), -12),
               (T["four"], sfx.beep(1900.0, 0.06), -12), (T["you1"], sfx.ding(), -6), (T["you1"] + 0.2, sfx.sparkle(1.0, 12, 95), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["spin1"], sfx.whoosh(0.5, True, 105), -8),
               (T["walk"], sfx.womp(), -10)]
        return ev


NAME = "gps"
EPISODE = GPS
