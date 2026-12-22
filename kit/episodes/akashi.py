"""Episode 116 - the Akashi Kaikyo Bridge, Japan, the bridge an earthquake made longer (the January 1995 quake moved
its two towers, the only parts standing, so the main span grew by about a metre to 1,991 m; towers about 283 m with
20 tuned mass dampers each; two main cables over a metre thick, 36,830 wires each, enough wire to circle the Earth
about 7.5 times; the deck grows up to 2 m in a day; opened April 1998; Wikipedia, PBS Building Big, Britannica).  v2.

Sets: strait (hook: two bare towers alone in the sea as the quake ripples the water and shoves them apart, a tape
between them reads 1,991 m; break1: "start over?"; fix1: a quake meter, built for bigger ones; cta; stat; closer: the
finished bridge lit at night, for the cover), tower (break2: one tower in a typhoon beside an Eiffel Tower outline;
fix2: the tower cut open, twenty pendulums swinging against the sway), cable (break3: the long span pulling on its
cables; fix3: a cable cut through, a person beside it for size, its wires counted), heat (break4: summer sun on the
steel; fix4: the joint at the tower opening and closing), deck (reveal: the plan changed from 1,990 to 1,991 m and the
deck hung piece by piece), tag (a kid on tiptoe under the top shelf).
Everything is drawn in screen space; captions sit at y 1330, so the pictures stay above y 1240.
"""
from v2_base import *  # noqa: F401,F403

TWR = ("#DCE3EA", "#AEB9C6", "#7D8A9A")              # tower grey: light, mid, dark
SEA_Y = 900
TX0, TX1, MID = 250, 830, 540
TOP_Y = 330
DECK_Y = 770
SAG_Y = 735                                           # the cable's lowest point
KIDSKIN = ("#E8B48A", "#C68E62")


def cable_y(x, tx0=TX0, tx1=TX1):
    """The main cable: a parabola between the tower tops, and straight backstays to the edges."""
    if x < tx0:
        return lerp(TOP_Y + 8, DECK_Y - 30, (tx0 - x) / max(1, tx0 + 60))
    if x > tx1:
        return lerp(TOP_Y + 8, DECK_Y - 30, (x - tx1) / max(1, W + 60 - tx1))
    m = (tx0 + tx1) / 2
    u = (x - m) / ((tx1 - tx0) / 2)
    return SAG_Y - (SAG_Y - TOP_Y - 8) * u * u


def sky(c, night=0.0, day=0.0):
    dusk = ["#1C2A55", "#3D4D8C", "#B9677A", "#F2A65A"]
    ngt = ["#03060F", "#07102A", "#0E1A3E", "#172452"]
    noon = ["#3C8DD8", "#62A8E6", "#9CCBF2", "#CFE6F7"]
    cols = [mix(mix(a, b, night), d, day) for a, b, d in zip(dusk, ngt, noon)]
    vrect(c, 0, 0, W, SEA_Y, cols, [0.0, 0.45, 0.8, 1.0])
    if night > 0:
        v2.stars(c, W, H, 0.0, 0.8 * night, n=160)


def hills(c, night=0.0, day=0.0):
    """Awaji Island on the right, the Kobe shore with its lights on the left, far behind the bridge."""
    col = mix(mix("#3A3770", "#111433", night), "#5B7FA6", day)
    p = skia.Path()
    p.moveTo(560, SEA_Y)
    for i in range(12):
        x = 560 + i * 50
        p.lineTo(x, SEA_Y - 60 - 50 * math.sin(i * 0.5) - (i * 4))
    p.lineTo(W, SEA_Y - 70)
    p.lineTo(W, SEA_Y)
    p.close()
    c.drawPath(p, P(col))
    q = skia.Path()
    q.moveTo(0, SEA_Y - 90)
    for i in range(8):
        q.lineTo(i * 50, SEA_Y - 90 + 12 * math.sin(i))
    q.lineTo(400, SEA_Y)
    q.lineTo(0, SEA_Y)
    q.close()
    c.drawPath(q, P(mix(col, "#000000", 0.2)))
    if night > 0:
        rng = random.Random(6)
        for _ in range(60):
            add_glow(c, rng.uniform(0, 380), rng.uniform(SEA_Y - 80, SEA_Y - 6), rng.uniform(3, 7),
                     rng.choice(["#FFD98A", "#FFE9C9", "#9AD7FF"]), 0.8 * night)


def sea(c, t, night=0.0, day=0.0, ripple=0.0, rip_xs=()):
    top = mix(mix("#2C4677", "#0A1530", night), "#2F6FA8", day)
    bot = mix(mix("#14244A", "#040A18", night), "#174A7A", day)
    c.drawRect(R(0, SEA_Y, W, 1250 - SEA_Y), lin_paint(0, SEA_Y, 0, 1250, [top, bot]))
    for k in range(36):
        xx = (k * 61 + t * 30 * (1 if k % 2 else -0.7)) % (W + 80) - 40
        yy = SEA_Y + 16 + (k % 9) * 36
        c.drawLine(xx, yy, xx + 30 + (k % 3) * 14, yy, P(mix("#F6B07A", "#9DB7FF", max(night, day)), 0.25, stroke=3))
    if ripple > 0:
        for x in rip_xs:
            for j in range(4):
                r = ((t * 220 + j * 70) % 280) + 40
                c.drawOval(R(x - r, SEA_Y + 10 - r * 0.18, 2 * r, r * 0.36), P("#DCE6FF", 0.55 * ripple * (1 - r / 320), stroke=4))
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#081022", "#04060C"]))


def tower(c, x, night=0.0, top=TOP_Y, sway=0.0, cut=0.0, t=0.0, pend=0.0, s=1.0, heat=0.0):
    """One steel tower on its round caisson. sway: px the top leans; cut 0..1 opens a window into the top with the
    pendulum dampers (pend = their swing angle in degrees)."""
    base = SEA_Y - 6
    c.drawOval(R(x - 70 * s, base - 14, 140 * s, 30), P(mix("#8A8F99", "#3A3F4A", night)))
    c.drawRect(R(x - 66 * s, base - 4, 132 * s, 26), P(mix("#6E747E", "#2A2E36", night)))
    col = [mix(k, "#3A4458", night * 0.6) for k in TWR]
    col = [mix(k, "#F59E0B", heat * 0.35) for k in col]
    for side in (-1, 1):
        p = skia.Path()
        xb = x + side * 26 * s
        xt = x + side * 18 * s + sway
        p.moveTo(xb - 9 * s, base)
        p.lineTo(xb + 9 * s, base)
        p.lineTo(xt + 7 * s, top)
        p.lineTo(xt - 7 * s, top)
        p.close()
        c.drawPath(p, lin_paint(xb - 9, 0, xb + 9, 0, [col[0], col[1], col[2]]))
    for j in range(5):                                  # cross beams
        u = j / 4.0
        y = lerp(top + 14, base - 70, u)
        xs = sway * (1 - (y - top) / (base - top))
        c.drawRect(R(x - 24 * s + xs, y, 48 * s, 12), P(col[1]))
    c.drawRect(R(x - 26 * s + sway, top - 18, 52 * s, 22), P(col[0]))
    if night > 0:
        beacon(c, x + sway, top - 26, t, r=7)
    if cut > 0:                                         # a window into the top: the pendulum dampers
        wx, wy, ww, wh = x - 150, top + 20, 300, 260
        c.drawRRect(rr(wx, wy, ww, wh, 20), P("#0B1220", 0.92 * cut))
        c.drawRRect(rr(wx, wy, ww, wh, 20), P("#7DD3FC", cut, stroke=6))
        for i in range(5):
            for j in range(4):
                px = wx + 40 + i * 55
                py = wy + 30 + j * 58
                ang = pend
                bx = px + math.sin(math.radians(ang)) * 36
                by = py + math.cos(math.radians(ang)) * 36
                c.drawLine(px, py, bx, by, P("#CBD5E1", cut, stroke=3))
                c.drawCircle(bx, by, 11, P(HILITE, cut))


def deck_girder(c, x0, x1, night=0.0, heat=0.0, a=1.0):
    if x1 - x0 < 2 or a <= 0:
        return
    col = mix(mix("#C7D0DA", "#3A4458", night * 0.6), "#F59E0B", heat * 0.4)
    c.drawRect(R(x0, DECK_Y - 30, x1 - x0, 32), P(col, a))
    n = max(1, int((x1 - x0) / 26))
    for k in range(n):
        xa = x0 + (x1 - x0) * k / n
        xb = x0 + (x1 - x0) * (k + 1) / n
        ya, yb = (DECK_Y - 2, DECK_Y - 28) if k % 2 == 0 else (DECK_Y - 28, DECK_Y - 2)
        c.drawLine(xa, ya, xb, yb, P(mix(col, "#000000", 0.35), a, stroke=3))
    c.drawRect(R(x0, DECK_Y - 34, x1 - x0, 6), P(mix(col, "#FFFFFF", 0.2), a))


def bridge(c, t, night=0.0, lit=0.0, cables=1.0, deck=1.0, segs=None, apart=0.0, sway=0.0, heat=0.0, strain=0.0,
           day=0.0):
    """The bridge in side view. cables / deck 0..1 fade them in; segs: deck pieces hung so far (0..1 from the towers
    out to the middle); apart: px each tower is pushed out; strain: red glow on the cables."""
    tx0, tx1 = TX0 - apart, TX1 + apart
    if cables > 0:
        pts = [(x, cable_y(x, tx0, tx1)) for x in range(-60, W + 70, 10)]
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        ccol = mix(mix("#E2E8F0", "#94A3B8", night * 0.5), WARN, strain * 0.6)
        c.drawPath(p, P(ccol, cables, stroke=9))
        if deck > 0 or segs is not None:
            k = segs if segs is not None else 1.0
            for x in range(int(tx0) + 22, int(tx1) - 10, 22):
                d = min(x - tx0, tx1 - x) / ((tx1 - tx0) / 2)
                if d <= k * 1.02:
                    c.drawLine(x, cable_y(x, tx0, tx1), x, DECK_Y - 30, P(ccol, 0.6 * cables, stroke=2))
        if lit > 0:                                     # the necklace of lights along the cables
            for i, (x, y) in enumerate(pts):
                if i % 2 == 0:
                    hue = ["#FDE68A", "#93C5FD", "#F9A8D4", "#86EFAC"][(i // 6 + int(t * 2)) % 4]
                    add_glow(c, x, y, 10, hue, 0.9 * lit)
        if strain > 0:
            add_glow(c, MID, SAG_Y, 300, WARN, 0.25 * strain)
    if segs is not None:
        k = clamp(segs)
        half = (tx1 - tx0) / 2
        deck_girder(c, -40, tx0, night, heat)
        deck_girder(c, tx1, W + 40, night, heat)
        deck_girder(c, tx0, tx0 + half * k, night, heat)
        deck_girder(c, tx1 - half * k, tx1, night, heat)
    elif deck > 0:
        deck_girder(c, -40, W + 40, night, heat, deck)
    tower(c, tx0, night, sway=sway, t=t, heat=heat)
    tower(c, tx1, night, sway=sway, t=t, heat=heat)
    if lit > 0:
        for x in range(-40, W + 40, 30):
            add_glow(c, x, DECK_Y - 30, 8, "#FFE9B0", 0.7 * lit)
        for xx in (tx0, tx1):
            add_glow(c, xx, TOP_Y + 60, 120, "#BFDBFE", 0.25 * lit)


def eiffel(c, x, base, h, a=1.0, col="#94A3B8"):
    """A simple outline of the Eiffel Tower for size."""
    if a <= 0:
        return
    p = skia.Path()
    p.moveTo(x - h * 0.22, base)
    p.quadTo(x - h * 0.08, base - h * 0.45, x - h * 0.02, base - h)
    p.lineTo(x + h * 0.02, base - h)
    p.quadTo(x + h * 0.08, base - h * 0.45, x + h * 0.22, base)
    p.lineTo(x + h * 0.12, base)
    p.quadTo(x, base - h * 0.2, x - h * 0.12, base)
    p.close()
    c.drawPath(p, P(col, a))
    c.drawRect(R(x - h * 0.13, base - h * 0.3, h * 0.26, 8), P(col, a))
    c.drawRect(R(x - h * 0.07, base - h * 0.58, h * 0.14, 6), P(col, a))


def wind(c, t, a=1.0, ys=(360, 520, 680, 840)):
    for i, y in enumerate(ys):
        u = (t * 0.9 + i * 0.29) % 1.0
        x = -140 + u * (W + 300)
        k = a * math.sin(u * math.pi)
        c.drawLine(x - 170, y, x, y, P("#E0F2FE", 0.8 * k, stroke=7))
        c.drawLine(x, y, x - 26, y - 18, P("#E0F2FE", 0.8 * k, stroke=7))
        c.drawLine(x, y, x - 26, y + 18, P("#E0F2FE", 0.8 * k, stroke=7))


def sun(c, x, y, r, a=1.0):
    add_glow(c, x, y, r * 3, "#FFD27A", 0.6 * a)
    c.drawCircle(x, y, r, P("#FFE08A", a))


class Akashi(EpisodeV2):
    BUILD_NO = 116
    FIRST_SET = "strait"
    CLEAR = "#04060C"
    STAT_Y = 1075
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "AKASHI KAIKYO BRIDGE", "ar_sa": "جسر أكاشي كايكيو"}
    EMPH = {"en": ["EARTHQUAKE", "METER", "LONGER", "DONE", "QUAKE", "TOWERS", "APART", "START", "BIGGER", "TYPHOON", "EIFFEL",
                   "TWENTY", "SWINGING", "SWAY", "STRONG", "CABLES", "THICK", "THIRTY", "WIRES", "SUN", "GROW", "STRETCHES",
                   "TWO", "DAY", "FOLLOW", "GLASS", "NOPE", "HUNG", "KILOMETERS", "EARTH", "SEVEN", "NINETEEN",
                   "CONGRATS", "YOURSELF", "GREW", "SHELF"],
            "ar_sa": ["زلزال", "متر", "يخلص", "برجينه", "بعّدهم", "يهدّونهم", "مبنيين", "أقوى", "الأعاصير", "إيفل",
                      "عشرين", "ثقل", "عكس", "كيابل", "أعرض", "وثلاثين", "سلك", "شمس", "تمدّد", "يتمدد", "مترين", "يوم",
                      "متابعة", "زجاج", "معلّق", "طوّلوا", "كيلين", "الأرض", "سبع", "وانفتح", "مبروك", "بيدك", "للرف"]}
    KEYS = {"ar_sa": {
        ("hook", "EARTHQUAKE"): "زلزال", ("hook", "METER"): "متر", ("hook", "DONE"): "يخلص",
        ("break1", "QUAKE"): "زلزال", ("break1", "TOWERS"): "برجينه", ("break1", "APART"): "بعّدهم",
        ("break1", "START"): "يهدّونهم",
        ("fix1", "BUILT"): "مبنيين", ("fix1", "BIGGER"): "أقوى",
        ("break2", "TYPHOON"): "الأعاصير", ("break2", "EIFFEL"): "إيفل",
        ("fix2", "HIDES"): "مخبّي", ("fix2", "TWENTY"): "عشرين", ("fix2", "SWAY"): "عكس",
        ("break3", "SPAN"): "بهالطول", ("break3", "CABLES"): "كيابل",
        ("fix3", "METER"): "متر", ("fix3", "THIRTY"): "وثلاثين", ("fix3", "WIRES"): "سلك",
        ("break4", "SUN"): "شمس", ("break4", "GROW"): "تمدّد",
        ("fix4", "STRETCHES"): "يتمدد", ("fix4", "TWO"): "مترين", ("fix4", "DAY"): "يوم",
        ("cta", "FOLLOW"): "متابعة", ("cta", "GLASS"): "زجاج",
        ("reveal", "ANSWER"): "الجواب", ("reveal", "ROAD"): "الطريق", ("reveal", "HUNG"): "معلّق",
        ("reveal", "LONGER"): "طوّلوا",
        ("stat", "NEARLY"): "كيلين", ("stat", "EARTH"): "الأرض", ("stat", "NINETEEN"): "وانفتح",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "GREW"): "طوّله", ("tag", "REACH"): "توصل", ("tag", "SHELF"): "للرف"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: glass on melted metal"),
                   "stat": [("~2 KM", "BETWEEN TOWERS"), ("7x", "AROUND THE EARTH"), ("1998", "OPENED")],
                   "L": {"meter": "1 METER LONGER!", "apart": "THE QUAKE SHOVED THEM APART", "start": "START OVER?",
                         "bigger": "BUILT FOR BIGGER QUAKES", "typhoon": "TYPHOON WINDS!", "eiffel": "ALMOST EIFFEL TOWER TALL",
                         "weights": "20 SWINGING WEIGHTS", "cables": "IT NEEDS STRONG CABLES", "thick": "OVER 1 M THICK",
                         "wires": "~37,000 WIRES", "grow": "THE SUN STRETCHES STEEL", "stretch": "UP TO 2 M A DAY",
                         "hung": "THE ROAD WASN'T HUNG YET", "longer": "SO: 1 METER LONGER", "name": "AKASHI KAIKYO BRIDGE",
                         "grew": "+1 M IN ONE QUAKE", "shelf": "THE TOP SHELF..."}},
            "ar_sa": {"follow": ("تابعني", "الجاي: زجاج على معدن ذايب"),
                      "stat": [("2", "كيلو بين البرجين"), ("7", "لفّات حول الأرض"), ("1998", "سنة الافتتاح")],
                      "L": {"meter": "أطول بمتر!", "apart": "الزلزال بعّدهم", "start": "يهدّونهم؟",
                            "bigger": "مبنيين لزلازل أقوى", "typhoon": "رياح أعاصير!", "eiffel": "قريب طول برج إيفل",
                            "weights": "عشرين ثقل يتمرجح", "cables": "يبي كيابل قوية", "thick": "أعرض من متر",
                            "wires": "سبعة وثلاثين ألف سلك", "grow": "الشمس تمدّد الحديد", "stretch": "يتمدد لين مترين",
                            "hung": "الطريق ما تعلّق للحين", "longer": "فطوّلوه متر", "name": "جسر أكاشي كايكيو",
                            "grew": "طال متر بزلزال", "shelf": "الرف اللي فوق..."}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "quake0": ("hook", "EARTHQUAKE", 0.25), "meter0": ("hook", "METER", 0.6), "done0": ("hook", "DONE", 0.9),
            "quake": ("break1", "QUAKE", 0.1), "towers": ("break1", "TOWERS", 0.4), "apart": ("break1", "APART", 0.6),
            "start": ("break1", "START", 0.9),
            "built": ("fix1", "BUILT", 0.3), "bigger": ("fix1", "BIGGER", 0.7),
            "typhoon": ("break2", "TYPHOON", 0.2), "eiffel": ("break2", "EIFFEL", 0.8),
            "hides": ("fix2", "HIDES", 0.2), "twenty": ("fix2", "TWENTY", 0.4), "sway": ("fix2", "SWAY", 0.9),
            "span": ("break3", "SPAN", 0.3), "cables": ("break3", "CABLES", 0.85),
            "meter3": ("fix3", "METER", 0.3), "thirty": ("fix3", "THIRTY", 0.6), "wires": ("fix3", "WIRES", 0.9),
            "sun": ("break4", "SUN", 0.25), "grow": ("break4", "GROW", 0.9),
            "stretches": ("fix4", "STRETCHES", 0.3), "two": ("fix4", "TWO", 0.6), "day": ("fix4", "DAY", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "glass": ("cta", "GLASS", 0.6),
            "answer": ("reveal", "ANSWER", 0.05), "road": ("reveal", "ROAD", 0.3), "hung": ("reveal", "HUNG", 0.45),
            "longer": ("reveal", "LONGER", 0.9),
            "s1": ("stat", "NEARLY", 0.05), "s2": ("stat", "EARTH", 0.4), "s3": ("stat", "NINETEEN", 0.75),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_grew": ("tag", "GREW", 0.1), "t_reach": ("tag", "REACH", 0.6), "t_shelf": ("tag", "SHELF", 0.9)})
        T["apart1"] = max(T["apart"], s("break1") + 0.3)
        T["big1"] = max(T["bigger"], T["built"] + 0.4)
        T["eif1"] = max(T["eiffel"], T["typhoon"] + 0.4)
        T["sway1"] = max(T["sway"], T["twenty"] + 0.5)
        T["cab1"] = max(T["cables"], T["span"] + 0.4)
        T["wire1"] = max(T["wires"], T["thirty"] + 0.4)
        T["grow1"] = max(T["grow"], T["sun"] + 0.4)
        T["day1"] = max(T["day"], T["two"] + 0.4)
        self.cut(s("break2") - 0.12, "tower", 1)
        self.cut(s("break3") - 0.12, "cable", -1)
        self.cut(s("break4") - 0.12, "heat", 1)
        self.cut(s("cta") - 0.12, "strait", -1)
        self.cut(s("reveal") - 0.12, "deck", 1)
        self.cut(s("stat") - 0.12, "strait", -1)
        self.cut(s("tag") - 0.2, "tag", 1)
        self.spans = [(T["apart1"], T["big1"]), (T["eif1"], T["sway1"]), (T["cab1"], T["wire1"]), (T["grow1"], T["day1"])]
        self.shakes = [(T["quake0"], 1.2, 9), (T["quake"], 1.0, 8), (T["apart1"], 0.4, 6), (T["eif1"], 0.4, 6),
                       (T["cab1"], 0.3, 5), (T["grow1"], 0.3, 4), (T["longer"], 0.3, 5), (s("closer") + 0.2, 0.35, 6),
                       (T["t_shelf"], 0.3, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#081022", "#1A2448"])

    # ------------------------------------------------------------------ set: strait (hook, break1, fix1, cta, stat, closer)
    def draw_strait(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph in ("hook", "break1", "fix1"):
            sky(c, 0.0)
            hills(c)
            rip = prog(t, T["quake0"] - 0.2, T["quake0"]) * (1 - prog(t, T["meter0"] + 0.8, T["meter0"] + 1.6))
            rip = max(rip, prog(t, T["quake"] - 0.2, T["quake"]) * (1 - prog(t, T["apart1"] + 0.6, T["apart1"] + 1.4)))
            ap = 9 * e_out(prog(t, T["quake0"], T["meter0"] + 0.3)) + 9 * e_out(prog(t, T["quake"], T["apart1"]))
            sea(c, t, ripple=rip, rip_xs=(TX0 - ap, TX1 + ap))
            if ph == "hook":                            # a ghost of the bridge to come
                bridge(c, t, cables=0.18, deck=0.18, apart=ap)
            tower(c, TX0 - ap, t=t)
            tower(c, TX1 + ap, t=t)
            m = prog(t, T["meter0"] - 0.4, T["meter0"])
            if ph == "break1":
                m = 1.0
            if m > 0 and ph != "fix1":                  # the tape between the towers
                y = 560
                c.drawLine(TX0 - ap, y, TX1 + ap, y, P(HILITE, m, stroke=5))
                for xx in (TX0 - ap, TX1 + ap):
                    c.drawLine(xx, y - 18, xx, y + 18, P(HILITE, m, stroke=5))
                val = ("1,991" if ap > 8 else "1,990") + ("" if self.rtl else " M")
                c.drawRRect(rr(MID - 130, y - 40, 260, 80, 20), P("#0B1220", 0.9 * m))
                text(c, val, MID, y + 16, 46, HILITE, "Poppins-Black", a=m)
            if ph == "fix1":                            # the quake meter: built for bigger ones
                k = prog(t, s("fix1"), T["built"] + 0.3)
                x0, y0, w, h = 300, 420, 480, 70
                c.drawRRect(rr(x0 - 20, y0 - 60, w + 40, 230, 24), P("#0B1220", 0.9 * k))
                c.drawRRect(rr(x0, y0, w, h, 16), P("#1F2937", k))
                lvl = 0.62 * e_out(prog(t, T["built"] - 0.2, T["built"] + 0.6))
                c.drawRRect(rr(x0, y0, w * lvl, h, 16), P(GOOD, k))
                dm = 0.86
                c.drawLine(x0 + w * dm, y0 - 30, x0 + w * dm, y0 + h + 30, P(HILITE, k * prog(t, T["bigger"] - 0.4, T["bigger"]), stroke=8))
                text(c, "1995", x0 + w * lvl, y0 + h + 70, 34, "#E5E7EB", "Poppins-Bold", a=k)
        else:
            night = 1.0 if ph == "closer" else (0.0 if ph == "cta" else 0.25)
            sky(c, night)
            hills(c, night)
            sea(c, t, night)
            bridge(c, t, night=night, lit=night)

    def ui_strait(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 200 + 90, "meter", T["meter0"] - 0.2, s("break1") + 0.1, accent=HILITE, size=58)
        elif ph == "break1":
            self.chip(540, 290, "apart", T["towers"] - 0.2, T["start"] - 0.2, accent=WARN, size=50)
            self.chip(540, 290, "start", T["start"] - 0.2, s("fix1") - 0.1, accent=HILITE, size=60)
            self.badge("alert", T["apart1"], s("fix1") - 0.2, x=160, y=470)
            self.red(T["apart1"], 1.4)
        elif ph == "fix1":
            self.chip(540, 290, "bigger", T["built"] - 0.2, s("break2") - 0.15, accent=GOOD, size=54)
            self.badge("check", T["big1"], s("break2") - 0.15, x=160, y=470)
        elif ph == "closer":
            self.chip(540, 290, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=50)

    # ------------------------------------------------------------------ set: tower (break2, fix2)
    def draw_tower(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        storm = 1.0
        vrect(c, 0, 0, W, SEA_Y, ["#0A1124", "#1A2648", "#2B3A66"], [0.0, 0.6, 1.0])
        sea(c, t, night=0.7)
        if ph == "break2":
            k = prog(t, T["typhoon"] - 0.3, T["eif1"])
            sway = math.sin(t * 3.2) * 28 * k
            eiffel(c, 230, SEA_Y - 6, 600, a=prog(t, T["eiffel"] - 0.5, T["eiffel"]), col="#64748B")
            tower(c, 680, night=0.4, top=290, sway=sway, t=t, s=1.6)
            wind(c, t, a=k * storm)
        else:
            k = prog(t, s("fix2"), T["hides"] + 0.3)
            damp = 1 - 0.7 * e_out(prog(t, T["twenty"], T["sway1"] + 0.3))
            sw = math.sin(t * 3.2)
            tower(c, 680, night=0.4, top=290, sway=sw * 28 * damp, t=t, s=1.6, cut=k, pend=-sw * 30)
            wind(c, t, a=0.8)

    def ui_tower(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 200 + 90, "typhoon", T["typhoon"] - 0.2, T["eiffel"] - 0.4, accent=WARN, size=60)
            self.chip(540, 200 + 90, "eiffel", T["eiffel"] - 0.4, s("fix2") - 0.15, accent=HILITE, size=50)
            self.badge("alert", T["eif1"], s("fix2") - 0.2, x=160, y=470)
            self.red(T["eif1"], 1.4)
        else:
            self.chip(540, 200 + 90, "weights", T["hides"] - 0.2, s("break3") - 0.15, accent=GOOD, size=56)
            self.badge("check", T["sway1"], s("break3") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: cable (break3, fix3)
    def draw_cable(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "break3":
            sky(c, 0.3)
            hills(c, 0.3)
            sea(c, t, 0.3)
            st = prog(t, T["span"], T["cab1"] + 0.3)
            bridge(c, t, night=0.3, strain=st)
            for x in (TX0 + 60, MID, TX1 - 60):             # the weight of the road, pulling down
                y = DECK_Y + 20 + 30 * st
                c.drawLine(x, DECK_Y + 6, x, y + 40, P(WARN, st, stroke=7))
                c.drawLine(x, y + 40, x - 16, y + 20, P(WARN, st, stroke=7))
                c.drawLine(x, y + 40, x + 16, y + 20, P(WARN, st, stroke=7))
        else:
            vrect(c, 0, 0, W, 1250, ["#0B1220", "#16223A"])
            k = e_out(prog(t, s("fix3") - 0.1, T["meter3"] + 0.2))
            cx, cy, r = 400, 640, 210 * k
            if r > 4:
                c.drawCircle(cx, cy, r + 10, P("#475569"))
                c.drawCircle(cx, cy, r, P("#1E293B"))
                n = prog(t, T["thirty"] - 0.4, T["wire1"])
                c.save()
                cp = skia.Path()
                cp.addCircle(cx, cy, r)
                c.clipPath(cp, skia.ClipOp.kIntersect, True)
                step = 15
                rows = int(2 * r / (step * 0.866)) + 2
                for j in range(rows):
                    yy = cy - r + j * step * 0.866
                    off = (j % 2) * step / 2
                    xx = cx - r + off
                    while xx < cx + r:
                        d = math.hypot(xx - cx, yy - cy) / max(1, r)
                        if d < 1.0 and (1 - d) <= n + 0.02:
                            c.drawCircle(xx, yy, step * 0.44, P(mix("#E2E8F0", "#94A3B8", d)))
                        xx += step
                c.restore()
            c.drawRect(R(0, 1000, W, 250), P("#0F172A"))
            person(c, 850, 1000, 640, "#2563EB", t, pose="look", face=-1, hat="hard", skin=KIDSKIN[0])
            if k > 0.05:
                x = cx + 250
                c.drawLine(x, cy - 210 * k, x, cy + 210 * k, P(HILITE, k, stroke=5))
                c.drawLine(x - 16, cy - 210 * k, x + 16, cy - 210 * k, P(HILITE, k, stroke=5))
                c.drawLine(x - 16, cy + 210 * k, x + 16, cy + 210 * k, P(HILITE, k, stroke=5))
            c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#081022", "#04060C"]))

    def ui_cable(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 290, "cables", T["span"] - 0.2, s("fix3") - 0.15, accent=WARN, size=56)
            self.badge("alert", T["cab1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["cab1"], 1.4)
        else:
            self.chip(540, 290, "thick", T["meter3"] - 0.3, T["thirty"] - 0.3, accent="#CBD5E1", size=58)
            self.chip(540, 290, "wires", T["thirty"] - 0.3, s("break4") - 0.15, accent=GOOD, size=58)
            self.badge("check", T["wire1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: heat (break4, fix4)
    def draw_heat(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        sky(c, 0.0, day=1.0)
        sun(c, 870, 450, 70)
        hills(c, 0.0, day=1.0)
        sea(c, t, 0.0, day=1.0)
        if ph == "break4":
            h = prog(t, T["sun"] - 0.2, T["grow1"] + 0.3)
            bridge(c, t, heat=h, day=1.0)
            for j in range(3):                                  # heat shimmer over the deck
                yy = DECK_Y - 70 - j * 26
                c.drawLine(100, yy + math.sin(t * 6 + j) * 6, 980, yy - math.sin(t * 6 + j) * 6, P("#FDBA74", 0.35 * h, stroke=4))
            for d in (-1, 1):
                x = MID + d * 200
                c.drawLine(x, DECK_Y + 40, x + d * 120 * h, DECK_Y + 40, P(WARN, h, stroke=8))
                c.drawLine(x + d * 120 * h, DECK_Y + 40, x + d * (120 * h - 22), DECK_Y + 24, P(WARN, h, stroke=8))
                c.drawLine(x + d * 120 * h, DECK_Y + 40, x + d * (120 * h - 22), DECK_Y + 56, P(WARN, h, stroke=8))
        else:
            bridge(c, t, heat=0.5, day=1.0)
            k = prog(t, s("fix4") - 0.1, T["stretches"])
            cx, cy, r = 540, 560, 215 * k
            if r > 4:                                           # a lens on the joint at the tower: it opens and closes
                c.save()
                cp = skia.Path()
                cp.addCircle(cx, cy, r)
                c.clipPath(cp, skia.ClipOp.kIntersect, True)
                c.drawRect(R(cx - r, cy - r, 2 * r, 2 * r), P("#1E293B"))
                g = 40 + 34 * math.sin(t * 2.4)
                c.drawRect(R(cx - 300, cy - 30, 300 - g / 2, 60), P("#CBD5E1"))
                c.drawRect(R(cx + g / 2, cy - 30, 300, 60), P("#CBD5E1"))
                for j in range(6):
                    c.drawRect(R(cx - g / 2 - 40, cy - 26 + j * 10, 40 + g * 0.8, 5), P("#94A3B8"))
                c.restore()
                c.drawCircle(cx, cy, r, P("#7DD3FC", k, stroke=8))

    def ui_heat(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 290, "grow", T["sun"] - 0.2, s("fix4") - 0.15, accent=WARN, size=54)
            self.badge("alert", T["grow1"], s("fix4") - 0.2, x=160, y=470)
            self.red(T["grow1"], 1.2)
        else:
            self.chip(540, 290, "stretch", T["stretches"] - 0.2, s("cta") - 0.15, accent=GOOD, size=56)
            self.badge("check", T["day1"], s("cta") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: deck (reveal)
    def draw_deck(self, c, t):
        T, s = self.T, self.tl.s
        sky(c, 0.15)
        hills(c, 0.15)
        sea(c, t, 0.15)
        segs = e_io(prog(t, T["hung"], T["longer"] + 1.0))
        bridge(c, t, night=0.15, segs=segs, apart=9)
        k = prog(t, s("reveal"), T["road"])                     # the plan card: 1,990 -> 1,991
        if k > 0:
            c.drawRRect(rr(290, 980, 500, 200, 24), P("#0B1220", 0.92 * k))
            c.drawRRect(rr(290, 980, 500, 200, 24), P("#7DD3FC", k, stroke=5))
            text(c, "1,990" + ("" if self.rtl else " M"), 540, 1060, 54, "#94A3B8", "Poppins-Black", a=k)
            x = prog(t, T["longer"] - 0.5, T["longer"])
            if x > 0:
                c.drawLine(380, 1046, 380 + 320 * x, 1046, P(WARN, 1, stroke=8))
                text(c, "1,991" + ("" if self.rtl else " M"), 540, 1148, 58, GOOD, "Poppins-Black", a=x)

    def ui_deck(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 290, "hung", T["road"] - 0.2, T["longer"] - 0.3, accent=HILITE, size=52)
        self.chip(540, 290, "longer", T["longer"] - 0.3, s("stat") - 0.15, accent=GOOD, size=58)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        vrect(c, 0, 0, W, 1250, ["#3B3355", "#4C4468"])
        c.drawRect(R(0, 1060, W, 190), P("#6B4F3A"))
        c.drawRect(R(560, 380, 420, 26), P("#8B5A2B"))                     # the top shelf
        c.drawRRect(rr(700, 260, 110, 120, 18), P("#BFDBFE", 0.9))         # a jar of cookies on it
        for j in range(3):
            c.drawCircle(735 + j * 22, 330, 14, P("#D69E5A"))
        lift = abs(math.sin(t * 5)) * 18 * prog(t, T["t_reach"] - 0.5, T["t_reach"])
        person(c, 690, 1060 - lift, 360, "#F97316", t, pose="cheer", face=1, skin=KIDSKIN[1], hair="#141414")
        g = prog(t, T["t_shelf"] - 0.3, T["t_shelf"])
        if g > 0:
            dashed(c, 690, 640, 690, 420, HILITE, 4, 16, 10, t * 40, g)
        k = prog(t, s("tag"), T["t_grew"] + 0.3)
        if k > 0:                                                         # the little bridge on a poster
            c.drawRRect(rr(90, 300, 360, 220, 16), P("#0B1220", 0.9 * k))
            c.save()
            c.translate(90, 300)
            c.scale(1 / 3, 1 / 3)
            c.translate(0, -420)
            bridge(c, t, cables=k, deck=k)
            c.restore()

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 200 + 90, "grew", T["t_grew"] - 0.2, T["t_reach"] - 0.2, accent=HILITE, size=56)
        self.chip(540, 200 + 90, "shelf", T["t_reach"] - 0.2, self.duration + 1, accent=WARN, size=60)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.whoosh(0.6, False, 61), -14), (0.05, sfx.hum(3.0, 60.0), -20), (T["quake0"], rumble(2.4, 62), -4),
              (T["meter0"], sfx.tick(), -6), (T["meter0"] + 0.2, sfx.ding(), -8)]
        ev += [(T["quake"], rumble(2.0, 63), -6), (T["apart1"], sfx.thud(0.5, 64), -6), (T["apart1"] + 0.3, sfx.alarm(3, 820.0), -14)]
        ev += [(T["built"], sfx.whirr(0.8, 150.0, 300.0, 65), -14), (T["big1"], sfx.ding(), -8), (T["big1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 66), -6), (T["typhoon"], sfx.hiss(1.4, 67), -10),
               (T["eif1"], sfx.creak(1.0, 68), -8), (T["eif1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["twenty"], sfx.clank(600.0, 0.5, 69), -12), (T["sway1"], sfx.ding(), -8), (T["sway1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 70), -6), (T["cab1"], sfx.creak(1.0, 71), -8),
               (T["cab1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["meter3"], sfx.pop(72), -6), (T["thirty"], sfx.sparkle(1.0, 14, 73), -8), (T["wire1"], sfx.ding(), -8),
               (T["wire1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 74), -6), (T["sun"], sfx.sizzle(0.8, 75), -12),
               (T["grow1"], sfx.creak(0.8, 76), -8), (T["grow1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["stretches"], sfx.whoosh(0.8, True, 77), -12), (T["day1"], sfx.ding(), -8), (T["day1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["hung"], sfx.clank(420.0, 0.5, 95), -10),
               (T["longer"], sfx.snap(96), -6), (T["longer"] + 0.15, sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_reach"], sfx.tap(105), -8), (T["t_shelf"], sfx.womp(), -8)]
        return ev


NAME = "akashi"
EPISODE = Akashi
