"""Episode 135 - why an airplane wing bends (a wing works like a spring: it soaks up a gust and springs back, so your seat feels
less of the bump; it must hold one and a half times the worst load it will meet, for three seconds; nobody can fly into a storm
that bad, so a real wing is bent in a giant rig until it breaks; a wing breaks only once, so a computer predicts it first - in
2006 a giant airliner's test wing broke within three percent of the target; that wing rose 7.4 meters and broke at almost one and
a half times the worst load).  v2 look, look-3 finish.  A made-up plane, no maker or airline marks, no faces.

Sets: bend (hook: a wing in a test rig bent up as high as a two-story house; break1: it snaps), flex (fix1: the wing as a spring
under a gust), limit (break2: bent too far; fix2: one and a half times the worst load for three seconds), proof (break3: a storm
nobody flies into; fix3: a real wing bent in a giant rig until it breaks), predict (break4: a wing breaks only once; fix4, cta: a
computer predicts it, 2006), flight (reveal, closer: the plane), tests (stat: 7.4 m and 1.5 x), window (tag: the wing waves).
"""
from v2_base import *  # noqa: F401,F403
from tappay import cross  # noqa: E402

GROUND = 1190                    # the floor line
WY = 1146                        # the wing's center line at its root in the rig
WX, WL = 330, 680                # root x and length of the wing in the rig (tip at x = 1010)
BEND = 310.0                     # how far the tip is raised (pixels) at the top of the test: 7.4 m
GOLD = "#FDE047"
ORG = "#FB923C"
CYAN = "#38BDF8"
STEEL = ("#CBD5E1", "#64748B", "#1E293B")


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def path_of(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=14.0):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - math.cos(ang) * w * 1.7, y1 - math.sin(ang) * w * 1.7
    c.drawLine(x0, y0, hx, hy, P(col, a, stroke=w))
    nx, ny = -math.sin(ang), math.cos(ang)
    c.drawPath(path_of([(x1, y1), (hx + nx * w * 1.5, hy + ny * w * 1.5), (hx - nx * w * 1.5, hy - ny * w * 1.5)]), P(col, a))


def wy(u, bend):
    """Height of a wing at the fraction u of its length when its tip is raised by bend (a cantilever's curve)."""
    return bend * (3 * u * u - u ** 3) / 2.0


def wing_shape(x0, y0, L, bend, u0=0.0, u1=1.0, th0=64.0, th1=14.0, n=24):
    top, bot = [], []
    for k in range(n + 1):
        u = lerp(u0, u1, k / n)
        th = lerp(th0, th1, u)
        x, ym = x0 + L * u, y0 - wy(u, bend)
        top.append((x, ym - th * 0.5))
        bot.append((x, ym + th * 0.5))
    return top, bot


def wing(c, x0, y0, L, bend, a=1.0, u0=0.0, u1=1.0, engine=True, hot=0.0, th0=64.0, th1=14.0):
    """A wing that runs to the right from its root (x0, y0); the tip is raised by bend pixels.  u0..u1 draws only a piece."""
    if a <= 0:
        return
    top, bot = wing_shape(x0, y0, L, bend, u0, u1, th0, th1)
    c.drawPath(path_of(top + bot[::-1]), P("#DCE4EF", a))
    strip = [(p[0], p[1] - (q[1] - p[1]) * 0.30) for p, q in zip(bot, top)]            # the shaded underside
    c.drawPath(path_of(bot + strip[::-1]), P("#64748B", 0.6 * a))
    if hot > 0:
        c.drawPath(path_of(top + bot[::-1]), P(WARN, 0.55 * hot * a))
    c.drawPath(path_of(top, close=False), P("#FFFFFF", a, stroke=5))
    c.drawPath(path_of(bot, close=False), P("#334155", 0.9 * a, stroke=3))
    for k in range(1, 12):                                                           # rivets along the middle
        u = lerp(u0, u1, k / 12.0)
        c.drawCircle(x0 + L * u, y0 - wy(u, bend), 2.6, P("#64748B", 0.8 * a))
    if engine and u0 <= 0.38 <= u1:
        px, py = x0 + L * 0.38, y0 - wy(0.38, bend) + lerp(th0, th1, 0.38) * 0.5
        c.drawRect(R(px - 8, py - 2, 16, 22), P("#94A3B8", a))
        c.drawCircle(px, py + 40, 34, P("#475569", a))
        c.drawCircle(px, py + 40, 34, P("#E2E8F0", a, stroke=5))
        c.drawCircle(px, py + 40, 20, P("#0F172A", a))
        for k in range(14):
            ang = k * 0.4488 + 0.2
            c.drawLine(px + 5 * math.cos(ang), py + 40 + 5 * math.sin(ang), px + 19 * math.cos(ang), py + 40 + 19 * math.sin(ang),
                       P("#64748B", 0.9 * a, stroke=2))
        c.drawCircle(px, py + 40, 5, P("#CBD5E1", a))
    if u1 >= 0.999:                                                                  # winglet
        tx, ty = top[-1]
        c.drawPath(path_of([(tx - 18, ty + 4), (tx + 6, ty + 4), (tx + 14, ty - 46), (tx - 2, ty - 40)]), P("#F8FAFC", a))
        c.drawPath(path_of([(tx - 18, ty + 4), (tx + 6, ty + 4), (tx + 14, ty - 46), (tx - 2, ty - 40)]), P("#475569", 0.8 * a, stroke=3))


def tip_of(x0, y0, L, bend, u=1.0):
    return x0 + L * u, y0 - wy(u, bend)


def plane_front(c, cx, cy, bendl, bendr, a=1.0, bob=0.0, glow=0.0):
    """A made-up airliner seen from the front; each wing's tip is raised by bendl / bendr."""
    cy += bob
    for sg, bd in ((1, bendr), (-1, bendl)):
        c.save()
        c.translate(cx, 0)
        c.scale(sg, 1)
        c.translate(-cx, 0)
        wing(c, cx + 60, cy + 56, 430, bd + 34, a, th0=46, th1=11)
        c.restore()
    if glow > 0:
        add_glow(c, cx, cy, 300, "#FFFFFF", 0.25 * glow * a)
    c.drawOval(R(cx - 78, cy - 104, 156, 214), lin_paint(cx - 78, 0, cx + 78, 0, ["#B8C7DD", "#FFFFFF", "#9FB1CC"], [0.0, 0.45, 1.0], a=a))
    c.drawOval(R(cx - 78, cy - 104, 156, 214), P("#64748B", 0.7 * a, stroke=3))
    c.drawPath(path_of([(cx - 52, cy - 70), (cx + 52, cy - 70), (cx + 40, cy - 50), (cx - 40, cy - 50)]), P("#0F172A", a))
    for k in (-1, 0, 1):
        c.drawLine(cx + k * 17, cy - 70, cx + k * 13, cy - 50, P("#94A3B8", a, stroke=3))
    c.drawCircle(cx, cy + 6, 50, P("#1E3A8A", a))                                     # a cutaway: your seat
    c.drawCircle(cx, cy + 6, 50, P("#FFFFFF", 0.9 * a, stroke=4))
    c.drawRRect(rr(cx - 22, cy - 6, 44, 56, 14), P("#F59E0B", a))
    c.drawCircle(cx, cy - 16, 13, P("#E8B48A", a))
    c.drawRRect(rr(cx - 26, cy + 24, 52, 20, 8), P("#B45309", a))
    c.drawRRect(rr(cx - 78, cy + 38, 156, 10, 5), P("#FB923C", 0.9 * a))                 # a stripe round the belly


def gauge(c, x, y, val, a=1.0, r=88):
    c.drawCircle(x, y, r + 4, P("#000000", 0.4 * a, blur=10))
    c.drawCircle(x, y, r, rad_paint(x - 20, y - 24, r * 1.45, ["#F8FAFC", "#CBD5E1", "#64748B"], a=a))
    c.drawCircle(x, y, r, P("#FFFFFF", 0.9 * a, stroke=5))
    for k, col in enumerate((GOOD, GOLD, WARN)):
        c.drawArc(R(x - r * 0.75, y - r * 0.75, r * 1.5, r * 1.5), 150 + k * 80, 78, False, P(col, 0.95 * a, stroke=13))
    ang = math.radians(150 + 240 * clamp(val))
    c.drawLine(x, y, x + r * 0.7 * math.cos(ang), y + r * 0.7 * math.sin(ang), P("#0F172A", a, stroke=7))
    c.drawCircle(x, y, 11, P("#0F172A", a))


def house(c, x, base, w, h, a=1.0):
    """A plain two-story house outline drawn behind the wing."""
    wall = h * 0.76
    c.drawRect(R(x, base - wall, w, wall), P("#2A3F72", 0.55 * a))
    c.drawPath(path_of([(x - 14, base - wall), (x + w + 14, base - wall), (x + w / 2, base - h)]), P("#3A2F5E", 0.7 * a))
    c.drawRect(R(x, base - wall, w, wall), P("#9DB4F0", 0.7 * a, stroke=3))
    for fl in range(2):
        for k in range(3):
            c.drawRect(R(x + 22 + k * (w - 44) / 3.0, base - wall + 26 + fl * wall * 0.48, (w - 44) / 3.0 - 16, 40), P("#FDE68A", 0.55 * a))
    c.drawRect(R(x + w / 2 - 18, base - 54, 36, 54), P("#0B1230", 0.7 * a))


def rig_frame(c, tipx, tipy, a=1.0, load=0.0, taut=True):
    """The giant test rig: a clamp block at the root (left), a gantry on the right with a cable to the wing tip."""
    c.drawRRect(rr(30, WY - 150, 310, GROUND - WY + 150, 16), lin_paint(0, WY - 150, 0, GROUND, STEEL, [0.0, 0.5, 1.0], a=a))
    for k in range(7):
        c.drawLine(40 + k * 44, GROUND - 4, 100 + k * 44, WY - 140, P("#0F172A", 0.22 * a, stroke=6))
    c.drawRRect(rr(30, WY - 150, 310, GROUND - WY + 150, 16), P("#FFFFFF", 0.7 * a, stroke=4))
    for bx, by in ((70, WY - 110), (300, WY - 110), (70, GROUND - 40), (300, GROUND - 40)):
        c.drawCircle(bx, by, 11, P("#0F172A", a))
        c.drawCircle(bx, by, 6, P("#94A3B8", a))
    c.drawRRect(rr(1034, 400, 46, GROUND - 400, 8), lin_paint(1034, 0, 1080, 0, ["#94A3B8", "#475569"], a=a))
    c.drawRRect(rr(850, 394, 230, 52, 10), lin_paint(0, 394, 0, 446, ["#CBD5E1", "#475569"], a=a))
    c.drawRRect(rr(850, 394, 230, 52, 10), P("#FFFFFF", 0.7 * a, stroke=3))
    c.drawRRect(rr(1000, 446, 34, 120, 10), P("#FBBF24", a))
    c.drawLine(tipx, 446, tipx, tipy, P("#E2E8F0", 0.95 * a, stroke=5 if taut else 3))
    c.drawCircle(tipx, 446, 14, P("#475569", a))
    my = lerp(446, tipy, 0.45)
    c.drawRRect(rr(tipx - 20, my - 16, 40, 32, 6), P(ORG, a))
    c.drawRRect(rr(tipx - 20, my - 16, 40, 32, 6), P("#FFFFFF", 0.8 * a, stroke=3))


class WingBend(EpisodeV2):
    BUILD_NO = 135
    LOOK = 3
    FIRST_SET = "bend"
    CLEAR = "#0A1230"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "AIRPLANE WING", "ar_sa": "جناح الطيارة"}
    EMPH = {"en": ["WING", "BENT", "SNAPPED", "SPRING", "GUST", "SPRINGS", "SAFE", "WORST", "LOAD", "STORM", "REAL", "RIG", "ONCE",
                   "COMPUTER", "PREDICTS", "2006", "TARGET", "BUMPS", "FOLLOW", "TOOTHPASTE", "ROSE", "ALMOST", "CONGRATS",
                   "YOURSELF", "WAVES", "SIGN"],
            "ar_sa": ["جناح", "ثنّوا", "انكسر", "الزنبرك", "الهزة", "ويرجع", "الآمن", "حمل", "عاصفة", "حقيقي", "جهاز", "وحدة",
                      "الكمبيوتر", "يتوقعها", "ألفين", "الهدف", "الهزات", "تابعنا", "معجون", "ارتفع", "قريب", "مبروك", "بنفسك",
                      "يلوّح", "علامة"]}
    KEYS = {"ar_sa": {
        ("hook", "ENGINEERS"): "المهندسين", ("hook", "BENT"): "ثنوا", ("hook", "WING"): "جناح", ("hook", "HIGH"): "بارتفاع",
        ("hook", "HOUSE"): "بيت",
        ("break1", "SNAPPED"): "انكسر", ("break1", "WHY"): "ليش", ("break1", "BENDS"): "ينحني",
        ("fix1", "SPRING"): "الزنبرك", ("fix1", "SOAKS"): "يمتص", ("fix1", "GUST"): "الهزة", ("fix1", "SPRINGS"): "ويرجع",
        ("fix1", "SEAT"): "مقعدك", ("fix1", "BUMP"): "بهزة",
        ("break2", "BEND"): "انحنى", ("break2", "FAR"): "زيادة", ("break2", "MUCH"): "كم", ("break2", "SAFE"): "الامن",
        ("fix2", "HOLD"): "يتحمل", ("fix2", "ONE"): "مرة", ("fix2", "HALF"): "ونص", ("fix2", "WORST"): "اكبر",
        ("fix2", "LOAD"): "حمل", ("fix2", "THREE"): "ثلاث", ("fix2", "SECONDS"): "ثواني",
        ("break3", "NOBODY"): "احد", ("break3", "FLY"): "يطير", ("break3", "STORM"): "عاصفة", ("break3", "BAD"): "قوية",
        ("break3", "HOW"): "كيف", ("break3", "PROVE"): "تثبت",
        ("fix3", "BEND"): "تثني", ("fix3", "REAL"): "حقيقي", ("fix3", "RIG"): "جهاز", ("fix3", "BREAKS"): "ينكسر",
        ("break4", "BREAK"): "ينكسر", ("break4", "ONCE"): "وحدة", ("break4", "HOW"): "كيف", ("break4", "KNOW"): "تعرف",
        ("break4", "ANSWER"): "النتيجة", ("break4", "FIRST"): "قبل",
        ("fix4", "COMPUTER"): "الكمبيوتر", ("fix4", "PREDICTS"): "يتوقعها", ("fix4", "2006"): "الفين", ("fix4", "BROKE"): "انكسر",
        ("fix4", "THREE"): "ثلاثة", ("fix4", "TARGET"): "الهدف",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "WING"): "الجناح", ("reveal", "BENDS"): "ينحني", ("reveal", "SPRING"): "الزنبرك", ("reveal", "SOAK"): "يمتص",
        ("reveal", "BUMPS"): "الهزات", ("reveal", "TESTS"): "الاختبارات", ("reveal", "SHOW"): "تثبت", ("reveal", "BREAK"): "قوته",
        ("stat", "ROSE"): "ارتفع", ("stat", "74"): "سبعة", ("stat", "METERS"): "امتار", ("stat", "BROKE"): "انكسر",
        ("stat", "ALMOST"): "قريب", ("stat", "ONE"): "مرة", ("stat", "HALF"): "ونص", ("stat", "WORST"): "اكبر",
        ("stat", "LOAD"): "حمل",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "WAVES"): "يلوح", ("tag", "BUMPY"): "تهتز", ("tag", "SIGN"): "علامة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: stripes in toothpaste"),
                   "stat": [],
                   "stat2": [("7.4 M", "THE WING ROSE"), ("1.5×", "ALMOST: THE WORST LOAD")],
                   "L": {"hook1": "ENGINEERS BENT A WING", "hook2": "AS HIGH AS A TWO-STORY HOUSE", "house": "A TWO-STORY HOUSE",
                         "snap": "THEN IT SNAPPED", "why": "WHY BUILD A WING THAT BENDS?",
                         "spring": "A WING IS A SPRING", "gust": "IT SOAKS UP A GUST", "back": "AND SPRINGS BACK",
                         "seat": "YOUR SEAT FEELS LESS OF THE BUMP", "wingmove": "WING: A BIG MOVE", "seatmove": "SEAT: A SMALL BUMP",
                         "far": "A SPRING CAN BEND TOO FAR", "safe": "HOW MUCH IS SAFE?", "hold": "A WING MUST HOLD",
                         "x15": "1.5 TIMES THE WORST LOAD", "three": "FOR THREE SECONDS", "worst": "WORST LOAD",
                         "must": "MUST HOLD", "storm": "NOBODY FLIES INTO A STORM THAT BAD", "prove": "HOW DO YOU PROVE IT?",
                         "real": "A REAL WING", "rig": "IN A GIANT RIG", "breaks": "BENT UNTIL IT BREAKS",
                         "once": "A WING BREAKS ONLY ONCE", "know": "HOW DO YOU KNOW THE ANSWER FIRST?",
                         "comp": "A COMPUTER PREDICTS IT", "y2006": "2006: A GIANT AIRLINER'S TEST WING",
                         "within": "BROKE WITHIN 3% OF THE TARGET", "pred": "PREDICTED", "real2": "THE TEST",
                         "r1": "A WING BENDS LIKE A SPRING", "r2": "TESTS SHOW IT WILL NOT BREAK", "name": "AIRPLANE WING",
                         "wave": "IT WAVES AT YOU", "sign": "A GOOD SIGN", "rose": "THE WING ROSE 7.4 METERS",
                         "almost": "ALMOST 1.5 TIMES THE WORST LOAD"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: خطوط في معجون الأسنان"),
                      "stat": [],
                      "stat2": [("7.4", "متر: ارتفع الجناح"), ("1.5×", "قريب: من أكبر حمل")],
                      "L": {"hook1": "المهندسين ثنّوا جناح", "hook2": "بارتفاع بيت من دورين", "house": "بيت من دورين",
                            "snap": "بعدين انكسر", "why": "ليش نسوي جناح ينحني؟",
                            "spring": "الجناح مثل الزنبرك", "gust": "يمتص الهزة", "back": "ويرجع",
                            "seat": "مقعدك يحس بهزة أقل", "wingmove": "الجناح: حركة كبيرة", "seatmove": "المقعد: هزة صغيرة",
                            "far": "لو انحنى زيادة؟", "safe": "كم الحد الآمن؟", "hold": "لازم يتحمل الجناح",
                            "x15": "مرة ونص من أكبر حمل", "three": "لمدة ثلاث ثواني", "worst": "أكبر حمل",
                            "must": "لازم يتحمل", "storm": "ما أحد يطير في عاصفة كذا", "prove": "كيف تثبت؟",
                            "real": "جناح حقيقي", "rig": "في جهاز ضخم", "breaks": "يتثني لحد ما ينكسر",
                            "once": "الجناح ينكسر مرة وحدة", "know": "كيف تعرف النتيجة قبل؟",
                            "comp": "الكمبيوتر يتوقعها", "y2006": "2006: جناح اختبار لطيارة ضخمة",
                            "within": "انكسر بفرق 3% عن الهدف", "pred": "المتوقع", "real2": "الاختبار",
                            "r1": "الجناح ينحني مثل الزنبرك", "r2": "الاختبارات تثبت قوته", "name": "جناح الطيارة",
                            "wave": "يلوّح لك", "sign": "علامة كويسة", "rose": "ارتفع الجناح 7.4 متر",
                            "almost": "قريب من مرة ونص من أكبر حمل"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "eng": ("hook", "ENGINEERS", 0.1), "bent": ("hook", "BENT", 0.25), "wing": ("hook", "WING", 0.5),
            "high": ("hook", "HIGH", 0.65), "house": ("hook", "HOUSE", 0.9),
            "snapped": ("break1", "SNAPPED", 0.25), "why": ("break1", "WHY", 0.5), "bends": ("break1", "BENDS", 0.9),
            "spring": ("fix1", "SPRING", 0.08), "soaks": ("fix1", "SOAKS", 0.22), "gust": ("fix1", "GUST", 0.3),
            "back": ("fix1", "SPRINGS", 0.45), "seat": ("fix1", "SEAT", 0.7), "bump": ("fix1", "BUMP", 0.95),
            "bend2": ("break2", "BEND", 0.25), "far": ("break2", "FAR", 0.5), "much": ("break2", "MUCH", 0.7),
            "safe": ("break2", "SAFE", 0.92),
            "hold": ("fix2", "HOLD", 0.2), "one": ("fix2", "ONE", 0.33), "half": ("fix2", "HALF", 0.45),
            "worst": ("fix2", "WORST", 0.6), "load": ("fix2", "LOAD", 0.7), "three": ("fix2", "THREE", 0.85),
            "seconds": ("fix2", "SECONDS", 0.95),
            "nobody": ("break3", "NOBODY", 0.15), "fly": ("break3", "FLY", 0.3), "storm": ("break3", "STORM", 0.5),
            "bad": ("break3", "BAD", 0.65), "how3": ("break3", "HOW", 0.78), "prove": ("break3", "PROVE", 0.9),
            "bend3": ("fix3", "BEND", 0.15), "real": ("fix3", "REAL", 0.3), "rig": ("fix3", "RIG", 0.55),
            "breaks": ("fix3", "BREAKS", 0.9),
            "break4": ("break4", "BREAK", 0.25), "once": ("break4", "ONCE", 0.4), "how4": ("break4", "HOW", 0.55),
            "know": ("break4", "KNOW", 0.7), "answer": ("break4", "ANSWER", 0.82), "first": ("break4", "FIRST", 0.95),
            "comp": ("fix4", "COMPUTER", 0.1), "predicts": ("fix4", "PREDICTS", 0.2), "y2006": ("fix4", "2006", 0.4),
            "broke": ("fix4", "BROKE", 0.62), "three4": ("fix4", "THREE", 0.75), "target": ("fix4", "TARGET", 0.95),
            "follow": ("cta", "FOLLOW", 0.1),
            "wing5": ("reveal", "WING", 0.1), "bends5": ("reveal", "BENDS", 0.2), "spring5": ("reveal", "SPRING", 0.4),
            "soak5": ("reveal", "SOAK", 0.55), "bumps5": ("reveal", "BUMPS", 0.65), "tests5": ("reveal", "TESTS", 0.78),
            "show5": ("reveal", "SHOW", 0.86), "break5": ("reveal", "BREAK", 0.95),
            "rose": ("stat", "ROSE", 0.1), "n74": ("stat", "74", 0.2), "meters": ("stat", "METERS", 0.3),
            "broke6": ("stat", "BROKE", 0.45), "almost": ("stat", "ALMOST", 0.55), "one6": ("stat", "ONE", 0.65),
            "half6": ("stat", "HALF", 0.75), "worst6": ("stat", "WORST", 0.85), "load6": ("stat", "LOAD", 0.93),
            "cong2": ("closer", "CONGRATS", 0.16),
            "waves": ("tag", "WAVES", 0.12), "bumpy": ("tag", "BUMPY", 0.45), "sign": ("tag", "SIGN", 0.9)})
        for a_, b_, d_ in (("bent", "eng", 0.5), ("wing", "bent", 0.4), ("high", "wing", 0.5), ("house", "high", 0.6),
                           ("why", "snapped", 0.6), ("bends", "why", 0.5), ("soaks", "spring", 0.5), ("gust", "soaks", 0.4),
                           ("back", "gust", 0.6), ("seat", "back", 0.6), ("bump", "seat", 0.6), ("far", "bend2", 0.5),
                           ("much", "far", 0.5), ("safe", "much", 0.4), ("one", "hold", 0.4), ("half", "one", 0.4),
                           ("worst", "half", 0.5), ("load", "worst", 0.4), ("three", "load", 0.6), ("seconds", "three", 0.5),
                           ("fly", "nobody", 0.4), ("storm", "fly", 0.5), ("bad", "storm", 0.4), ("how3", "bad", 0.4),
                           ("prove", "how3", 0.4), ("real", "bend3", 0.4), ("rig", "real", 0.5), ("breaks", "rig", 0.7),
                           ("once", "break4", 0.4), ("how4", "once", 0.4), ("know", "how4", 0.4), ("answer", "know", 0.4),
                           ("first", "answer", 0.4), ("predicts", "comp", 0.4), ("y2006", "predicts", 0.6),
                           ("broke", "y2006", 0.9), ("three4", "broke", 0.5), ("target", "three4", 0.6),
                           ("bends5", "wing5", 0.4), ("spring5", "bends5", 0.4), ("soak5", "spring5", 0.4),
                           ("bumps5", "soak5", 0.4), ("tests5", "bumps5", 0.5), ("show5", "tests5", 0.4), ("break5", "show5", 0.4),
                           ("n74", "rose", 0.4), ("meters", "n74", 0.5), ("broke6", "meters", 0.7), ("almost", "broke6", 0.5),
                           ("one6", "almost", 0.4), ("half6", "one6", 0.4), ("worst6", "half6", 0.5), ("load6", "worst6", 0.4),
                           ("bumpy", "waves", 0.5), ("sign", "bumpy", 0.9)):
            T[a_] = max(T[a_], T[b_] + d_)
        self.cut(s("fix1") - 0.12, "flex", 1)
        self.cut(s("break2") - 0.12, "limit", -1)
        self.cut(s("break3") - 0.12, "proof", 1)
        self.cut(s("break4") - 0.12, "predict", -1)
        self.cut(s("reveal") - 0.12, "flight", 1)
        self.cut(s("stat") - 0.12, "tests", -1)
        self.cut(s("closer") - 0.12, "flight", 1)
        self.cut(s("tag") - 0.2, "window", -1)
        self.spans = [(T["why"], T["bump"]), (T["far"], T["seconds"]), (T["storm"], T["breaks"]), (T["once"], T["target"])]
        self.shakes = [(T["snapped"], 0.5, 10), (T["gust"], 0.3, 4), (T["breaks"], 0.5, 10), (T["broke6"], 0.5, 10),
                       (s("closer") + 0.2, 0.3, 5)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#142450", "#0A1230"])

    # ------------------------------------------------------------------ shared pieces
    def hangar(self, c, t):
        vrect(c, 0, 0, W, GROUND, ["#0B1232", "#17265A", "#22346E"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 120):
            c.drawLine(gx, 300, gx, GROUND, P("#6EA8FF", 0.05, stroke=2))
        add_glow(c, 540, 700, 700, "#9DB4F0", 0.10)
        c.drawRect(R(0, GROUND, W, H - GROUND), lin_paint(0, GROUND, 0, GROUND + 360, ["#2B3558", "#04060F"]))
        c.drawLine(0, GROUND, W, GROUND, P("#8FA6E0", 0.5, stroke=3))

    def sky(self, c, t, cols=("#123A86", "#3A82D6", "#A9D8FF"), dark=0.0):
        vrect(c, 0, 0, W, H, list(cols), [0.0, 0.6, 1.0])
        add_glow(c, 540, 700, 700, "#FFFFFF", 0.10)
        for i, (px, py, sc) in enumerate(((170, 520, 1.0), (880, 700, 0.8), (520, 1000, 1.2), (930, 1120, 0.7), (130, 900, 0.9),
                                          (700, 560, 0.6))):
            v2.cloud(c, (px + t * (6 + i)) % (W + 500) - 250, py, sc, body="#FFFFFF", rim="#D6ECFF", a=0.55)

    def snap_pieces(self, c, t, t0, bend0, ub=0.55):
        """The wing breaks at ub of its length: the root part springs back, the outer part falls."""
        tau = max(0.0, t - t0)
        bs = bend0 * math.exp(-5.0 * tau) * math.cos(16.0 * tau)
        wing(c, WX, WY, WL, bs, 1.0, 0.0, ub, True)
        px, py = tip_of(WX, WY, WL, bend0, ub)
        dy = min(0.5 * 2200.0 * tau * tau, GROUND - 40 - py + 40)
        th = min(48.0, 70.0 * tau)
        c.save()
        c.translate(px + 40 * min(tau, 0.8), py + dy)
        c.rotate(th)
        c.translate(-px, -py)
        wing(c, WX, WY, WL, bend0, 1.0, ub, 1.0, True)
        c.restore()
        if tau < 0.12:
            add_glow(c, px, py, 220, "#FFFFFF", 0.9 * (1 - tau / 0.12))
        v2.shock_ring(c, px, py, t, t0, dur=0.5, r1=300, col="#FFFFFF", width=16, squash=1.0)
        v2.debris(c, px, py, t, t0, dur=1.6, n=14, speed=650, seed=3, gravity=1300)

    def plane_side(self, c, x, y, sc=1.0, ang=0.0, a=1.0):
        c.save()
        c.translate(x, y)
        c.rotate(ang)
        c.scale(sc, sc)
        c.drawPath(path_of([(-70, -4), (-130, -66), (-100, -66), (-30, -4)]), P("#CBD5E1", a))
        c.drawRRect(rr(-130, -26, 260, 52, 26), lin_paint(0, -26, 0, 26, ["#FFFFFF", "#CBD5E1"], a=a))
        c.drawPath(path_of([(-20, 8), (-80, 78), (-40, 78), (50, 8)]), P("#E2E8F0", a))
        c.drawPath(path_of([(-20, 8), (-80, 78), (-40, 78), (50, 8)]), P("#64748B", 0.7 * a, stroke=3))
        for k in range(5):
            c.drawCircle(-60 + k * 28, -6, 5, P("#1E3A8A", a))
        c.drawRRect(rr(-130, -26, 260, 52, 26), P("#64748B", 0.7 * a, stroke=3))
        c.restore()

    # ------------------------------------------------------------------ set: bend (hook, break1)
    def draw_bend(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        self.hangar(c, t)
        k = smooth(prog(t, T["bent"] - 0.1, T["bent"] + 1.8))
        bend = BEND * k
        house(c, 760, GROUND, 230, 330, a=smooth(prog(t, T["high"] - 0.2, T["house"] + 0.4)))
        if ph == "hook":
            tx, ty = tip_of(WX, WY, WL, bend)
            rig_frame(c, tx, ty)
            wing(c, WX, WY, WL, bend, 1.0)
        else:
            rig_frame(c, 1010, 600, taut=False)
            self.snap_pieces(c, t, T["snapped"], BEND)
            qk = e_back(prog(t, T["why"] - 0.1, T["why"] + 0.3))
            if qk > 0:
                text(c, "?", 560, 760 + 8 * math.sin(t * 4), 140 * qk, GOLD, "Poppins-Black")

    def ui_bend(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hook1", T["eng"] - 0.1, T["high"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "hook2", T["high"] - 0.1, s("break1") - 0.12, accent=GOLD, size=40)
            self.label(875, 860, 640, 700, "house", T["house"] - 0.1, s("break1") - 0.12, GOLD, 34)
            self.badge("check", T["house"] + 0.5, s("break1") - 0.15, x=950, y=560)
        else:
            self.chip(540, 340, "snap", s("break1") + 0.05, T["why"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "why", T["why"] - 0.1, s("fix1") - 0.12, accent=GOLD, size=40)
            self.red(T["snapped"])
            self.badge("alert", T["snapped"] + 0.2, s("fix1") - 0.2, x=950, y=560)

    # ------------------------------------------------------------------ set: flex (fix1)
    def flex_amp(self, t):
        g = self.T["gust"]
        tt = max(0.0, t - g)
        return 190.0 * math.exp(-0.9 * tt) * math.sin(5.6 * tt) * smooth(prog(t, g - 0.05, g + 0.1))

    def coil(self, c, x, y0, y1, n, col, a=1.0, w=30.0):
        pts = [(x, y0)]
        for k in range(n):
            pts.append((x + (w if k % 2 == 0 else -w), lerp(y0, y1, (k + 0.5) / n)))
        pts.append((x, y1))
        c.drawPath(path_of(pts, close=False), P("#000000", 0.35 * a, stroke=11))
        c.drawPath(path_of(pts, close=False), P(col, a, stroke=7))

    def draw_flex(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 560), 0.4, 0.25
        self.sky(c, t)
        amp = self.flex_amp(t)
        amp2 = self.flex_amp(t - 0.05)
        ak = bump(t, T["gust"] - 0.8, T["gust"] + 0.4)
        for x in (150, 330, 750, 930):
            for i in range(3):
                u = (t * 1.1 + i / 3.0 + x * 0.003) % 1.0
                y = lerp(1150, 900, u)
                c.drawPath(path_of([(x, y - 22), (x - 22, y + 10), (x + 22, y + 10)]), P("#FFFFFF", 0.85 * ak * math.sin(math.pi * u)))
        bob = -0.05 * amp
        plane_front(c, 540, 790, amp2, amp, 1.0, bob)
        sk = e_back(prog(t, T["spring"] - 0.1, T["spring"] + 0.4))
        if sk > 0:
            self.coil(c, 130, 1000 - 0.3 * amp, 1190, 8, "#FBBF24", min(1.0, sk))
            c.drawRRect(rr(80, 1190, 100, 16, 6), P("#CBD5E1", min(1.0, sk)))
            c.drawRRect(rr(80, 984 - 0.3 * amp, 100, 16, 6), P("#CBD5E1", min(1.0, sk)))

    def ui_flex(self, c, t, tw):
        T, s = self.T, self.tl.s
        amp = self.flex_amp(tw)
        self.chip(540, 340, "spring", T["spring"] - 0.1, T["soaks"] - 0.1, accent=GOLD, size=44)
        self.chip(540, 340, "gust", T["soaks"] - 0.1, T["back"] - 0.1, accent=CYAN, size=44)
        self.chip(540, 340, "back", T["back"] - 0.1, T["seat"] - 0.1, accent=GOLD, size=44)
        self.chip(540, 340, "seat", T["seat"] - 0.1, s("break2") - 0.12, accent=GOOD, size=40)
        tipx, tipy = tip_of(600, 846, 430, amp + 34)
        self.label(tipx - 8, tipy, 690, 560, "wingmove", T["gust"] + 0.2, T["back"] + 0.4, CYAN, 34)
        self.label(540, 782 - 0.05 * amp, 540, 1040, "seatmove", T["seat"] - 0.1, s("break2") - 0.12, GOOD, 34)
        self.badge("check", T["bump"] + 0.3, s("break2") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: limit (break2, fix2)
    def draw_limit(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        self.hangar(c, t)
        if ph == "break2":
            k = smooth(prog(t, T["bend2"] - 0.2, T["far"] + 1.0))
            bend = lerp(0.35, 1.42, k) * BEND
            hot = smooth(prog(t, T["far"], T["safe"]))
            tx, ty = tip_of(WX, WY, WL, bend)
            rig_frame(c, tx, ty)
            wing(c, WX, WY, WL, bend, 1.0, hot=hot)
            gauge(c, 170, 600, lerp(0.3, 0.97, k))
            qk = e_back(prog(t, T["safe"] - 0.1, T["safe"] + 0.3))
            if qk > 0:
                text(c, "?", 600, 560 + 8 * math.sin(t * 4), 140 * qk, GOLD, "Poppins-Black")
        else:
            by = 1180
            h1 = 300.0
            g2 = e_out(prog(t, T["one"] - 0.2, T["half"] + 0.5))
            g1 = e_out(prog(t, T["worst"] - 0.3, T["worst"] + 0.5))
            for x, hh, g, c1, c2 in ((230, h1, g1, "#7DD3FC", "#0284C7"), (500, h1 * 1.5, g2, "#FDE047", "#D97706")):
                if g > 0:
                    c.drawRRect(rr(x - 100, by - hh * g, 200, hh * g, 14), lin_paint(0, by - hh * g, 0, by, [c1, c2]))
                    c.drawRRect(rr(x - 100, by - hh * g, 200, hh * g, 14), P("#FFFFFF", 0.8, stroke=4))
            if g1 > 0.6:
                for xx in range(130, 610, 30):
                    c.drawLine(xx, by - h1, xx + 16, by - h1, P("#FFFFFF", 0.8, stroke=4))
                text(c, "1×", 230, by - h1 - 22, 70, "#7DD3FC", "Poppins-Black")
            if g2 > 0.8:
                text(c, "1.5×", 500, by - h1 * 1.5 - 22, 80, GOLD, "Poppins-Black")
            p = prog(t, T["three"] - 0.2, T["seconds"] + 0.7)
            sk = e_back(prog(t, T["three"] - 0.4, T["three"] + 0.2))
            if sk > 0:
                c.save()
                c.translate(850, 930)
                c.scale(sk, sk)
                c.drawCircle(0, 0, 124, P("#0B1230", 0.85))
                c.drawCircle(0, 0, 124, P("#FFFFFF", 0.6, stroke=4))
                c.drawArc(R(-104, -104, 208, 208), -90, 360 * p, False, P(GOLD, 1.0, stroke=18))
                text(c, str(min(3, int(p * 3) + 1)), 0, 40, 120, "#FFFFFF", "Poppins-Black")
                c.restore()

    def ui_limit(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 340, "far", s("break2") + 0.05, T["much"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "safe", T["much"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.red(T["far"])
            self.badge("alert", T["far"] + 0.2, s("fix2") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "hold", T["hold"] - 0.1, T["worst"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "x15", T["worst"] - 0.1, T["three"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "three", T["three"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["seconds"] + 0.5, s("break3") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: proof (break3, fix3)
    def worker(self, c, x, y, sc=1.0, a=1.0):
        """A faceless person in a hard hat, feet at (x, y), for scale."""
        c.save()
        c.translate(x, y)
        c.scale(sc, sc)
        ink = "#050814"
        c.drawRRect(rr(-15, -92, 30, 60, 12), P("#F59E0B", a))
        for sg in (-1, 1):
            c.drawRRect(rr(sg * 8 - 7, -36, 14, 36, 6), P(ink, a))
            c.drawLine(sg * 14, -84, sg * 22, -48, P("#F59E0B", a, stroke=9))
        c.drawCircle(0, -108, 14, P("#E8B48A", a))
        c.drawPath(path_of([(-17, -112), (17, -112), (12, -128), (-12, -128)]), P("#FACC15", a))
        c.restore()

    def draw_proof(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        if ph == "break3":
            vrect(c, 0, 0, W, H, ["#0E0B26", "#2A2150", "#45396E"], [0.0, 0.6, 1.0])
            for i, (px, py, sc) in enumerate(((760, 640, 1.9), (940, 820, 1.5), (600, 780, 1.6), (820, 1000, 1.4))):
                v2.cloud(c, px + 12 * math.sin(t * 0.8 + i), py, sc, body="#1B1740", rim="#6B6FA8", a=0.95, seed=i)
            for i in range(40):
                x = (i * 97 + 30) % 1100
                y = 560 + ((i * 211 + t * 900) % 700)
                c.drawLine(x, y, x - 14, y + 44, P("#A5B4FC", 0.35, stroke=3))
            fl = bump(t, T["storm"] - 0.1, T["storm"] + 0.35) + bump(t, T["bad"] - 0.05, T["bad"] + 0.3)
            if fl > 0.02:
                c.drawPath(path_of([(800, 700), (770, 830), (815, 840), (760, 1010), (850, 850), (805, 840), (840, 700)]), P("#FDE68A", min(1.0, fl)))
                add_glow(c, 800, 850, 360, "#FDE68A", 0.5 * min(1.0, fl))
            px = lerp(-120, 300, e_out(prog(t, T["nobody"] - 0.3, T["storm"] + 0.3)))
            self.plane_side(c, px, 930 + 10 * math.sin(t * 2.2), 1.1, -4 + 3 * math.sin(t * 2.2))
            nk = prog(t, T["bad"] - 0.1, T["bad"] + 0.4)
            if nk > 0:
                cross(c, 700, 880, 340, nk, 0.9)
            qk = e_back(prog(t, T["prove"] - 0.1, T["prove"] + 0.3))
            if qk > 0:
                text(c, "?", 300, 760 + 8 * math.sin(t * 4), 130 * qk, GOLD, "Poppins-Black")
        else:
            self.hangar(c, t)
            k = smooth(prog(t, T["bend3"] - 0.1, T["breaks"] - 0.25))
            bend = BEND * 1.12 * k
            if t < T["breaks"]:
                tx, ty = tip_of(WX, WY, WL, bend)
                rig_frame(c, tx, ty)
                wing(c, WX, WY, WL, bend, 1.0, hot=smooth(prog(t, T["breaks"] - 1.0, T["breaks"])))
            else:
                rig_frame(c, 1010, 600, taut=False)
                self.snap_pieces(c, t, T["breaks"], BEND * 1.12)
            self.worker(c, 250, GROUND + 4, 1.0)

    def ui_proof(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 340, "storm", s("break3") + 0.05, T["how3"] - 0.1, accent=WARN, size=38)
            self.chip(540, 340, "prove", T["how3"] - 0.1, s("fix3") - 0.12, accent=GOLD, size=44)
            self.red(T["bad"])
            self.badge("alert", T["bad"] + 0.2, s("fix3") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "real", T["bend3"] - 0.1, T["rig"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "rig", T["rig"] - 0.1, T["breaks"] - 0.1, accent=CYAN, size=44)
            self.chip(540, 340, "breaks", T["breaks"] - 0.1, s("break4") - 0.12, accent=GOOD, size=40)
            self.badge("check", T["breaks"] + 0.6, s("break4") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: predict (break4, fix4, cta)
    def monitor(self, c, cx, cy, w, h, k, t, scan):
        if k <= 0:
            return
        c.save()
        c.translate(cx, cy)
        c.scale(k, k)
        c.drawRRect(rr(-w / 2, -h / 2, w, h, 26), lin_paint(0, -h / 2, 0, h / 2, ["#CBD5E1", "#475569"]))
        c.drawRRect(rr(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 14), P("#06102B"))
        x0, x1 = -w / 2 + 70, w / 2 - 70
        lead = lambda u: lerp(-30.0, -h / 2 + 70, u)
        trail = lambda u: lerp(h / 2 - 90, -h / 2 + 96, u)
        for k_ in range(13):
            u = k_ / 12.0
            x = lerp(x0, x1, u)
            col = mix("#EF4444", "#38BDF8", u) if u < scan else "#5B6B90"
            c.drawLine(x, lead(u), x, trail(u), P(col, 0.9, stroke=3))
        for f in range(7):
            fr = f / 6.0
            pts = [(lerp(x0, x1, u / 12.0), lerp(lead(u / 12.0), trail(u / 12.0), fr)) for u in range(13)]
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                u = (xa - x0) / (x1 - x0)
                c.drawLine(xa, ya, xb, yb, P(mix("#EF4444", "#38BDF8", u) if u < scan else "#5B6B90", 0.9, stroke=3))
        if 0 < scan < 1:
            sx = lerp(x0, x1, scan)
            c.drawLine(sx, -h / 2 + 30, sx, h / 2 - 30, P("#FFFFFF", 0.9, stroke=4))
            add_glow(c, sx, 0, 90, "#FFFFFF", 0.4)
        c.restore()

    def draw_predict(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        if ph == "break4":
            self.hangar(c, t)
            rig_frame(c, 1010, 600, taut=False)
            self.snap_pieces(c, 99.0, 0.0, BEND * 1.12)
            self.worker(c, 250, GROUND + 4, 1.0)
            ok = e_back(prog(t, T["once"] - 0.1, T["once"] + 0.4))
            if ok > 0:
                c.save()
                c.translate(190, 660)
                c.scale(ok, ok)
                c.drawCircle(0, 0, 90, P("#0B1230", 0.85))
                c.drawCircle(0, 0, 90, P(GOLD, 1.0, stroke=8))
                text(c, "1", 0, 38, 120, GOLD, "Poppins-Black")
                c.restore()
            qk = e_back(prog(t, T["know"] - 0.1, T["know"] + 0.3))
            if qk > 0:
                text(c, "?", 640, 760 + 8 * math.sin(t * 4), 140 * qk, GOLD, "Poppins-Black")
        else:
            vrect(c, 0, 0, W, H, ["#06102B", "#0C1F4D", "#071536"], [0.0, 0.55, 1.0])
            for gx in range(0, W + 1, 90):
                c.drawLine(gx, 380, gx, 1262, P("#6EA8FF", 0.06, stroke=2))
            for gy in range(380, 1263, 90):
                c.drawLine(0, gy, W, gy, P("#6EA8FF", 0.06, stroke=2))
            mk = e_back(prog(t, T["comp"] - 0.2, T["comp"] + 0.4))
            scan = e_io(prog(t, T["predicts"] - 0.1, T["predicts"] + 1.2))
            self.monitor(c, 540, 640, 800, 380, mk, t, scan)
            x0, Lp = 170, 740
            pk = e_out(prog(t, T["y2006"] - 0.1, T["y2006"] + 0.9))
            tk = e_out(prog(t, T["broke"] - 0.1, T["broke"] + 0.9))
            for yy, ln, c1, c2 in ((960, pk, "#7DD3FC", "#0284C7"), (1090, 0.97 * tk, "#FDE047", "#D97706")):
                if ln > 0:
                    c.drawRRect(rr(x0, yy - 30, Lp * ln, 60, 16), lin_paint(0, yy - 30, 0, yy + 30, [c1, c2]))
                    c.drawRRect(rr(x0, yy - 30, Lp * ln, 60, 16), P("#FFFFFF", 0.8, stroke=4))
            tg = prog(t, T["target"] - 0.2, T["target"] + 0.3)
            if tg > 0:
                for yy in range(900, int(900 + 260 * tg), 30):
                    c.drawLine(x0 + Lp, yy, x0 + Lp, yy + 16, P(WARN, 0.95, stroke=5))
            bk = prog(t, T["three4"] - 0.1, T["three4"] + 0.4)
            if bk > 0:                                                              # the small gap: within 3 % of the target
                bx0, bx1 = x0 + Lp * 0.97, x0 + Lp
                c.drawRect(R(bx0, 905, bx1 - bx0, 215), P("#FFFFFF", 0.45 * bk))
                c.drawLine((bx0 + bx1) / 2, 1120, (bx0 + bx1) / 2, 1160, P("#FFFFFF", bk, stroke=4))
                text(c, "3%", (bx0 + bx1) / 2, 1222, 60, "#FFFFFF", "Poppins-Black", a=bk)

    def ui_predict(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 340, "once", s("break4") + 0.05, T["how4"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "know", T["how4"] - 0.1, s("fix4") - 0.12, accent=GOLD, size=40)
            self.red(T["once"])
            self.badge("alert", T["once"] + 0.2, s("fix4") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "comp", s("fix4") + 0.05, T["y2006"] - 0.1, accent=CYAN, size=44)
            self.chip(540, 340, "y2006", T["y2006"] - 0.1, T["broke"] - 0.1, accent=GOLD, size=36)
            self.chip(540, 340, "within", T["broke"] - 0.1, s("cta") - 0.12, accent=GOOD, size=40)
            self.chip(300, 902, "pred", T["y2006"] - 0.1, s("reveal") - 0.12, accent=CYAN, size=34)
            self.chip(300, 1032, "real2", T["broke"] - 0.1, s("reveal") - 0.12, accent=GOLD, size=34)
            self.badge("check", T["target"] + 0.3, s("cta") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: flight (reveal, closer)
    def draw_flight(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 560), 0.45, 0.3
        self.sky(c, t)
        if ph == "reveal":
            k = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.5))
            amp = 70.0 * math.sin(1.5 * t) * smooth(prog(t, T["bends5"] - 0.2, T["bends5"] + 0.6))
            glow = 0.0
        else:
            k = e_back(prog(t, s("closer") - 0.1, s("closer") + 0.5))
            amp = 80.0 * math.sin(1.7 * t)
            glow = 1.0
        a = min(1.0, k * 2)
        plane_front(c, 540, 800, 0.9 * amp, amp, a, -0.05 * amp, glow)
        if ph == "closer":
            add_glow(c, 540, 760, 420, GOOD, 0.14)

    def ui_flight(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 340, "r1", T["wing5"] - 0.1, T["tests5"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "r2", T["tests5"] - 0.1, s("stat") - 0.12, accent=GOOD, size=42)
            self.badge("check", T["break5"] + 0.3, s("stat") - 0.15, x=950, y=560)
        else:
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=GOLD, size=56)

    # ------------------------------------------------------------------ set: tests (stat)
    def draw_tests(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        self.hangar(c, t)
        k = smooth(prog(t, s("stat") + 0.1, T["n74"] + 0.3))
        bend = BEND * k
        val = lerp(0.1, 0.92, smooth(prog(t, s("stat") + 0.2, T["broke6"])))
        if t < T["broke6"]:
            tx, ty = tip_of(WX, WY, WL, bend)
            rig_frame(c, tx, ty)
            wing(c, WX, WY, WL, bend, 1.0, hot=smooth(prog(t, T["broke6"] - 1.0, T["broke6"])))
            bk = smooth(prog(t, T["rose"] - 0.1, T["n74"] + 0.2))
            if bk > 0:
                bx = 925
                c.drawLine(bx, WY, bx, WY + (ty - WY) * bk, P(GOLD, 0.95, stroke=6))
                for yy in (WY, ty):
                    c.drawLine(bx - 24, yy, bx + 24, yy, P(GOLD, 0.95 * min(1.0, bk * 3), stroke=6))
                for xx in range(bx + 30, 1000, 24):
                    c.drawLine(xx, ty, xx + 12, ty, P(GOLD, 0.6 * min(1.0, bk * 3), stroke=3))
        else:
            rig_frame(c, 1010, 600, taut=False)
            self.snap_pieces(c, t, T["broke6"], BEND)
        gauge(c, 170, 790, val)
        self.worker(c, 250, GROUND + 4, 1.0)

    def ui_tests(self, c, t, tw):
        T, s = self.T, self.tl.s
        bt = 1 - prog(t, s("closer") - 0.1, s("closer") + 0.3)
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("n74", "one6"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        self.chip(540, 620, "rose", T["rose"] - 0.1, T["broke6"] - 0.1, accent=GOLD, size=40)
        self.chip(540, 620, "almost", T["broke6"] - 0.1, s("closer") - 0.12, accent=GOOD, size=38)
        self.badge("check", T["load6"] + 0.4, s("closer") - 0.2, x=950, y=760)

    # ------------------------------------------------------------------ set: window (tag)
    def draw_window(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.3, 0.2
        vrect(c, 0, 0, W, H, ["#1A2238", "#10162B"])
        wx, wy0, ww, wh = 170, 420, 740, 800
        win = rr(wx, wy0, ww, wh, 330)
        c.save()
        c.clipRRect(win, doAntiAlias=True)
        vrect(c, wx, wy0, ww, wh, ["#1D4F9E", "#5AA4E6", "#BFE3FF"], [0.0, 0.6, 1.0])
        for i, (px, py, sc) in enumerate(((300, 640, 1.0), (760, 860, 0.9), (420, 1100, 1.1))):
            v2.cloud(c, (px - t * (30 + 8 * i)) % (ww + 500) + wx - 250, py, sc, body="#FFFFFF", rim="#D6ECFF", a=0.7, seed=i)
        k = e_back(prog(t, s("tag") - 0.05, s("tag") + 0.45))
        bend = 100.0 * math.sin(2.6 * t) * k + 30.0 * math.sin(7.0 * t) * smooth(prog(t, T["bumpy"] - 0.2, T["bumpy"] + 0.4))
        c.save()
        c.translate(W, 0)
        c.scale(-1, 1)
        wing(c, 150, 960, 780, bend, min(1.0, k * 2), th0=92, th1=20)
        c.restore()
        c.restore()
        c.drawRRect(win, P("#E5E9F2", 1.0, stroke=34))
        c.drawRRect(win, P("#8E9AB4", 0.9, stroke=6))
        c.drawRRect(rr(wx + 17, wy0 + 17, ww - 34, wh - 34, 313), P("#000000", 0.3, stroke=10))

    def ui_window(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "wave", T["waves"] - 0.1, T["sign"] - 0.1, accent=CYAN, size=44)
        self.chip(540, 340, "sign", T["sign"] - 0.1, self.duration + 1, accent=GOOD, size=44)
        self.badge("check", T["sign"] + 0.3, self.duration + 1, x=950, y=560)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.whoosh(0.8, True, 180), -8), (T["bent"], sfx.creak(1.6, 181), -8),
              (T["house"], sfx.chime(), -8)]
        ev += [(T["snapped"], sfx.snap(182), -2), (T["snapped"] + 0.05, sfx.clank(220.0, 0.9, 183), -6),
               (T["snapped"] + 0.4, sfx.thud(0.5, 184), -4), (T["why"], sfx.pop(185), -4)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 186), -6), (T["spring"], sfx.pop(187), -4),
               (T["gust"], sfx.whoosh(0.7, True, 188), -8), (T["back"], sfx.pop(189), -4), (T["seat"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 190), -6), (T["far"], sfx.creak(1.2, 191), -8),
               (T["safe"], sfx.womp(), -8)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.35, False, 192), -8), (T["hold"], sfx.click(193), -6),
               (T["one"], sfx.pop(194), -4), (T["worst"], sfx.pop(195), -6), (T["three"], sfx.tick(), -8),
               (T["three"] + 0.55, sfx.tick(), -8), (T["three"] + 1.1, sfx.tick(), -8), (T["seconds"] + 0.4, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 196), -6), (T["storm"], sfx.thud(0.8, 197), -2),
               (T["storm"] + 0.05, sfx.hiss(0.9, 198), -12), (T["bad"], sfx.thud(0.6, 199), -3), (T["prove"], sfx.pop(200), -4)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 201), -6), (T["bend3"], sfx.creak(1.8, 202), -8),
               (T["rig"], sfx.clank(300.0, 0.6, 203), -8), (T["breaks"], sfx.snap(204), -2),
               (T["breaks"] + 0.05, sfx.clank(220.0, 0.9, 205), -6), (T["breaks"] + 0.4, sfx.thud(0.5, 206), -4)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 207), -6), (T["once"], sfx.pop(208), -4), (T["know"], sfx.womp(), -8)]
        ev += [(s("fix4") - 0.0, sfx.whoosh(0.35, True, 209), -8), (T["comp"], sfx.click(210), -4),
               (T["predicts"], sfx.charge_up(0.9), -8), (T["y2006"], sfx.pop(211), -4), (T["broke"], sfx.pop(212), -4),
               (T["three4"], sfx.click(213), -6), (T["target"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["wing5"], sfx.pop(95), -6),
               (T["spring5"], sfx.pop(96), -6), (T["tests5"], sfx.click(97), -6), (T["break5"] + 0.2, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["rose"], sfx.pop(103), -4), (T["n74"], sfx.pop(104), -3),
               (T["broke6"], sfx.snap(214), -2), (T["broke6"] + 0.05, sfx.clank(220.0, 0.9, 215), -6),
               (T["broke6"] + 0.4, sfx.thud(0.5, 216), -4), (T["load6"] + 0.3, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(109), -2), (T["cong2"], sfx.sparkle(1.4, 18, 111), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 217), -6), (T["waves"], sfx.pop(218), -6),
               (T["bumpy"], sfx.whoosh(0.4, True, 219), -10), (T["sign"], sfx.chime(), -8)]
        return ev


NAME = "wingbend"
EPISODE = WingBend
