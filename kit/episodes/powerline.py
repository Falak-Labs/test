"""Episode 177 - the power line (STYLE v4, look 3).  A bird can sit on a wire with thousands of volts and be fine: current only flows across
a voltage difference, like water down a slope, and both feet share one wire.  A big bird can touch two wires, and then its body joins two
voltages, so utilities space the wires far apart, sized for an eagle; a bird touching a wire and a part of the pole joined to the ground
joins two voltages too, so where there is no room crews cover the wire and its holder; birds perch anywhere, so perch guards nudge them
to safer spots as a second choice; the gap is at least 60 inches across and 40 inches up (the researched entry in kit/series/LINEUP.md).
Made-up bird, wires and pole: no person near a line, no utility, place or species name, no numbers of harmed birds, and never "feels
nothing": a power line is never something for a person to touch.

Sets: wire (hook: a bird on a wire with gold charges running past and "thousands of volts"; break1: a warning sign and a "?"; fix1: a slope
with water drops on the left, the bird on a flat wire on the right, both feet on one wire; reveal: the bird is fine, a warning sign for
people; closer: a tower with a bird on its wire), two (break2: an eagle touches two wires, a bolt runs through it; fix2: the wires move far
apart and the wing cannot reach), pole (break3: a bird on a grounded crossarm touches the wire; fix3: a yellow cover over the wire and its
holder), perch (break4: birds on a crossarm next to the wires; fix4: guards, and the birds hop to a lower perch bar), mouse (cta: a computer
mouse teaser), stat (the three wires seen from the end with 60 in across and 40 in up), tag (the bird in a tiny cape).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WIRE_COL = "#CBD5E1"


# ---------------------------------------------------------------------------------------------- small pictures
def sagw(x, y0, sag, x0=30.0, x1=1050.0):
    """The height of a wire hanging from x0 to x1 (y0 at both ends, y0 + sag in the middle)."""
    u = (x - x0) / (x1 - x0)
    return y0 + sag * 4.0 * u * (1.0 - u)


def wire_pts(x0, x1, fy, n=30):
    return [(x0 + (x1 - x0) * i / n, fy(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]


def draw_wire_line(c, pts, a=1.0, w=9.0, col=WIRE_COL):
    if a <= 0.01 or len(pts) < 2:
        return
    p = path_of(pts)
    c.drawPath(p, P("#0B1220", 0.6 * a, stroke=w + 5))
    c.drawPath(p, P(col, a, stroke=w))


def wire_dot(c, x, y, r=17.0, a=1.0, col=WIRE_COL, hot=0.0):
    """A wire seen end on (a round cut), (x, y) = its middle."""
    if a <= 0.01 or r <= 0.5:
        return
    c.drawCircle(x, y, r + 4, P("#0B1220", 0.7 * a))
    c.drawCircle(x, y, r, P(mix(col, GOLD, clamp(hot)), a))
    c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.35, P("#FFFFFF", 0.55 * a))


def insulator(c, x, y, h=150.0, a=1.0, n=3):
    """A ceramic insulator standing on a bar, (x, y) = the middle of its foot, h tall with the cap that holds the wire on top."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - 12, y - h, 24, h, 6), P("#94A3B8", a))
    step = (h - 60.0) / max(1, n - 1)
    for i in range(n):
        yy = y - 14 - i * step
        wd = 76 - i * 8
        c.drawRRect(rr(x - wd / 2, yy - 20, wd, 20, 10), lin_paint(0, yy - 20, 0, yy, ["#F1F5F9", "#94A3B8"], None, a))
        c.drawRRect(rr(x - wd / 2, yy - 20, wd, 20, 10), P("#0B1220", 0.75 * a, stroke=3))
    c.drawRRect(rr(x - 22, y - h - 8, 44, 14, 6), P("#475569", a))
    c.drawRRect(rr(x - 22, y - h - 8, 44, 14, 6), P("#0B1220", 0.75 * a, stroke=3))


def pole_body(c, x, y0, y1, w=46.0, a=1.0):
    """A wooden pole from y0 (top) to y1 (bottom), x = its middle."""
    if a <= 0.01:
        return
    c.drawRect(R(x - w / 2, y0, w, y1 - y0), lin_paint(x - w / 2, 0, x + w / 2, 0, ["#B45309", "#92400E", "#78350F"], [0.0, 0.5, 1.0], a))
    for yy in range(int(y0) + 34, int(y1), 70):
        c.drawLine(x - w / 2 + 6, yy, x + w / 2 - 6, yy + 8, P("#451A03", 0.45 * a, stroke=3))
    c.drawRect(R(x - w / 2, y0, w, y1 - y0), P("#0B1220", 0.7 * a, stroke=4))


def crossarm(c, x0, x1, y, a=1.0, h=28.0):
    if a <= 0.01:
        return
    c.drawRRect(rr(x0, y, x1 - x0, h, 6), lin_paint(0, y, 0, y + h, ["#B45309", "#78350F"], None, a))
    c.drawRRect(rr(x0, y, x1 - x0, h, 6), P("#0B1220", 0.75 * a, stroke=4))


def ground_symbol(c, x, y, a=1.0, hot=0.0):
    """The earth symbol (a bar, then two shorter ones), (x, y) = the top bar; a short lead comes down to it from above."""
    if a <= 0.01:
        return
    cc = mix("#94A3B8", GOLD, clamp(hot))
    c.drawLine(x, y - 40, x, y, P(cc, a, stroke=8))
    for i, hw in enumerate((40, 27, 14)):
        c.drawLine(x - hw, y + 13 * i, x + hw, y + 13 * i, P(cc, a, stroke=8))


def cover_tube(c, x0, x1, y, a=1.0, h=30.0):
    """The yellow cover that slips over a wire."""
    if a <= 0.01 or x1 - x0 < 6:
        return
    c.drawRRect(rr(x0 - 3, y - h / 2 - 3, x1 - x0 + 6, h + 6, h / 2 + 3), P("#0B1220", 0.7 * a))
    c.drawRRect(rr(x0, y - h / 2, x1 - x0, h, h / 2), lin_paint(0, y - h / 2, 0, y + h / 2, ["#FDE68A", "#F59E0B", "#B45309"], [0.0, 0.5, 1.0], a))


def hazard_sign(c, x, y, s=1.0, a=1.0, t=0.0):
    """A yellow warning triangle with a bolt, (x, y) = its middle, about 170 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    s = s * (1.0 + 0.04 * math.sin(t * 6.0))
    pts = [(x, y - 78 * s), (x + 88 * s, y + 66 * s), (x - 88 * s, y + 66 * s)]
    poly(c, pts, "#0B0B0B", a, stroke=16 * s)
    poly(c, pts, "#FACC15", a)
    bolt(c, x, y + 14 * s, 0.78 * s, "#0B0B0B", a)


def zap_line(c, pts, t, a=1.0, seed=0, w=8.0, col="#FDE047"):
    """A flickering jagged bolt of current along the polyline pts (drawn again, jagged, 16 times a second)."""
    if a <= 0.01 or len(pts) < 2:
        return
    rng = random.Random(seed * 1000 + int(t * 16))
    jag = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        ln = math.hypot(x1 - x0, y1 - y0) or 1.0
        n = max(2, int(ln / 28))
        nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln
        for i in range(1, n):
            u = i / n
            off = rng.uniform(-11, 11)
            jag.append((x0 + (x1 - x0) * u + nx * off, y0 + (y1 - y0) * u + ny * off))
        jag.append((x1, y1))
    p = path_of(jag)
    c.drawPath(p, P("#0B0B0B", 0.55 * a, stroke=w + 7))
    c.drawPath(p, P(col, a, stroke=w))
    c.drawPath(p, P("#FFFFFF", 0.9 * a, stroke=w * 0.35))
    add_glow(c, jag[0][0], jag[0][1], 40, col, 0.5 * a)
    add_glow(c, jag[-1][0], jag[-1][1], 40, col, 0.5 * a)


def bird_icon(c, x, y, s=1.0, a=1.0, t=0.0, kind="small", wing=None, cape=0.0, mood="calm", flip=1.0, shock=0.0, reach=None):
    """A cartoon bird seen from the side, (x, y) = where its feet stand, about 135 tall at s = 1 (flip = -1 faces left).
    kind "small" = a light blue songbird, "eagle" = a brown bird with a white head and a hooked yellow beak.
    wing = None folds the wing; wing = (wx, wy) stretches it toward that point (its own pixels before s, relative to the feet); the tip stops
    `reach` pixels from the shoulder, so a far target is not reached.  cape 0..1 = a tiny red cape; mood calm | worry | happy;
    shock 0..1 = a yellow glow and a jitter (current passing)."""
    if a <= 0.01 or s <= 0.01:
        return
    eag = kind == "eagle"
    if reach is None:
        reach = 112.0
    body_c, belly_c, wing_c = ("#7C4A21", "#A16207", "#5B3716") if eag else ("#7DD3FC", "#E0F2FE", "#38BDF8")
    head_c = "#F8FAFC" if eag else "#7DD3FC"
    tail_c = "#F1F5F9" if eag else "#38BDF8"
    beak_c = "#FACC15" if eag else "#FB923C"
    leg_c = "#FACC15" if eag else "#FB923C"
    ink = "#0B1220"
    jx = jy = 0.0
    if shock > 0.01:
        rng = random.Random(int(t * 24))
        jx, jy = rng.uniform(-3, 3) * shock, rng.uniform(-2, 2) * shock
    c.save()
    c.translate(x + jx, y + jy)
    c.scale(flip * s, s)
    if shock > 0.01:
        add_glow(c, 0, -62, 120, "#FDE047", 0.55 * shock * a)
    for lx in (-12, 14):                                                                      # legs and toes
        c.drawLine(lx, -30, lx, -2, P(leg_c, a, stroke=6))
        c.drawLine(lx - 8, 0, lx + 9, 0, P(leg_c, a, stroke=6))
    tail = [(-36, -66), (-108, -88), (-104, -62), (-100, -40), (-34, -48)]
    poly(c, tail, ink, 0.85 * a, stroke=7)
    poly(c, tail, tail_c, a)
    c.drawOval(R(-56, -102, 112, 78), lin_paint(0, -102, 0, -24, [mix(body_c, "#FFFFFF", 0.2), body_c], None, a))
    c.drawOval(R(-30, -78, 84, 46), P(belly_c, 0.9 * a))
    c.drawOval(R(-56, -102, 112, 78), P(ink, 0.85 * a, stroke=4))
    if cape > 0.01:                                                                           # a tiny red cape over the back
        c.save()
        c.translate(30, -90)
        c.scale(cape, cape)
        c.translate(-30, 90)
        cp = skia.Path()
        cp.moveTo(34, -94)
        cp.quadTo(-22, -118 + 7 * math.sin(t * 8), -96 + 7 * math.sin(t * 6), -84 + 9 * math.sin(t * 7))
        cp.quadTo(-44, -54 + 5 * math.sin(t * 9), 22, -70)
        cp.close()
        c.drawPath(cp, P("#EF4444", a))
        c.drawPath(cp, P("#7F1D1D", 0.9 * a, stroke=4))
        c.drawCircle(34, -88, 7, P("#FACC15", a))
        c.restore()
    if wing is None:                                                                           # the folded wing
        c.save()
        c.translate(-8, -66)
        c.rotate(-12)
        c.drawOval(R(-42, -22, 84, 44), P(wing_c, a))
        c.drawOval(R(-42, -22, 84, 44), P(ink, 0.85 * a, stroke=4))
        for fx in (-18, 2, 22):
            c.drawLine(fx, -4, fx + 16, 6, P(ink, 0.35 * a, stroke=3))
        c.restore()
    else:                                                                                      # the wing stretched toward a point
        sx, sy = -2.0, -74.0
        dx, dy = wing[0] - sx, wing[1] - sy
        ln = math.hypot(dx, dy) or 1.0
        ux, uy = dx / ln, dy / ln
        ll = min(ln, reach)
        tx, ty = sx + ux * ll, sy + uy * ll
        nx, ny = -uy, ux
        fw = 12.0 if eag else 10.0
        ang0 = math.atan2(uy, ux)
        feathers = []
        for i_, da in enumerate((-0.34, -0.12, 0.10, 0.32)):
            fl = ll * (0.80, 1.0, 1.0, 0.84)[i_]
            feathers.append((sx + math.cos(ang0 + da) * fl, sy + math.sin(ang0 + da) * fl, i_))
        for fx_, fy_, i_ in feathers:
            c.drawLine(sx, sy, fx_, fy_, P(ink, 0.9 * a, stroke=2 * fw + 6))
        for fx_, fy_, i_ in feathers:
            c.drawLine(sx, sy, fx_, fy_, P(mix(wing_c, "#FFFFFF", 0.10 * i_), a, stroke=2 * fw))
        c.drawCircle(sx, sy, fw * 1.7, P(ink, 0.9 * a))
        c.drawCircle(sx, sy, fw * 1.45, P(wing_c, a))
    c.drawCircle(46, -108, 28, P(head_c, a))
    c.drawCircle(46, -108, 28, P(ink, 0.85 * a, stroke=4))
    bk = [(66, -120), (100, -108), (92, -96), (80, -99), (66, -96)] if eag else [(66, -116), (94, -106), (66, -98)]
    poly(c, bk, ink, 0.85 * a, stroke=6)
    poly(c, bk, beak_c, a)
    if mood == "happy":
        c.drawArc(R(43, -126, 22, 20), 200, 140, False, P(ink, a, stroke=5))
    else:
        c.drawCircle(54, -114, 8.5, P("#FFFFFF", a))
        c.drawCircle(56, -114, 4.6, P(ink, a))
        c.drawCircle(57.5, -116, 1.6, P("#FFFFFF", 0.9 * a))
        if mood == "worry":
            c.drawLine(42, -132, 66, -124, P(ink, a, stroke=4))
        elif eag:
            c.drawLine(44, -128, 66, -123, P(ink, a, stroke=4))
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class PowerLine(Room5, Mix, EpisodeV2):
    BUILD_NO = 177
    LOOK = 3
    FIRST_SET = "wire"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "POWER LINE", "ar_sa": "خط كهرباء"}
    EMPH = {"en": ["BIRD", "WIRE", "VOLTS", "HURT", "FINE", "DIFFERENCE", "SLOPE", "FEET", "BIG", "TWO", "BODY", "EAGLE", "FAR", "GROUND",
                   "COVER", "HOLDER", "PERCH", "RISKY", "GUARDS", "NUDGE", "SAFER", "SECOND", "FOLLOW", "MOUSE", "LINE", "SIXTY", "FORTY",
                   "CONGRATS", "BRAVE", "YOURSELF", "NEVER"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["طير", "الطير", "سلك", "السلك", "الفولت", "يضر", "بخير", "بفرق", "فرق", "موية", "منحدر",
                                                    "رجلين", "الكبير", "سلكين", "جسمه", "فولتين", "نسر", "مسافة", "بالأرض", "يغطون", "العازل",
                                                    "والعازل", "تقعد", "الخطرة", "واقيات", "تدفعها", "أسلم", "ثاني", "تابعنا", "ماوس", "خط",
                                                    "ستين", "أربعين", "مبروك", "ومبروك", "بنفسك", "شجاع", "أبدا", "أبدًا"]]}
    KEYS = {"ar_sa": {
        ("hook", "BIRD"): "طير", ("hook", "WIRE"): "سلك", ("hook", "VOLTS"): "فولت",
        ("break1", "HURT"): "يضر", ("break1", "PERSON"): "انسان", ("break1", "WHY"): "ليش", ("break1", "FINE"): "يتأذى",
        ("fix1", "DIFFERENCE"): "فرق", ("fix1", "WATER"): "موية", ("fix1", "SLOPE"): "منحدر", ("fix1", "FEET"): "رجلين",
        ("fix1", "WIRE"): "سلك", ("fix1", "NOTHING"): "فما",
        ("break2", "BIG"): "كبير", ("break2", "TWO"): "سلكين", ("break2", "BODY"): "جسمه", ("break2", "VOLTAGES"): "فولتين",
        ("break2", "CURRENT"): "التيار",
        ("fix2", "WIRES"): "الاسلاك", ("fix2", "FAR"): "مسافة", ("fix2", "EAGLE"): "نسر",
        ("break3", "TOUCHING"): "لمس", ("break3", "WIRE"): "سلك", ("break3", "GROUND"): "الارض", ("break3", "VOLTAGES"): "فولتين",
        ("fix3", "ROOM"): "مجال", ("fix3", "COVER"): "يغط", ("fix3", "WIRE"): "السلك", ("fix3", "HOLDER"): "العازل",
        ("fix3", "TOUCH"): "يلمس",
        ("break4", "PERCH"): "تقعد", ("break4", "ANYWHERE"): "مكان", ("break4", "RISKY"): "خطر",
        ("fix4", "GUARDS"): "واقيات", ("fix4", "NUDGE"): "تدفع", ("fix4", "SAFER"): "اسلم", ("fix4", "SECOND"): "ثاني",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "MOUSE"): "ماوس",
        ("reveal", "FINE"): "بخير", ("reveal", "DIFFERENCE"): "فرق", ("reveal", "LINE"): "خط", ("reveal", "TOUCH"): "يلمس",
        ("stat", "GAP"): "الاسلاك", ("stat", "SIXTY"): "ستين", ("stat", "FORTY"): "اربعين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BIRD"): "الطير", ("tag", "IDEA"): "يدري", ("tag", "BRAVE"): "شجاع"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a computer mouse"),
                   "stat": [("60", "INCHES ACROSS"), ("40", "INCHES UP")],
                   "L": {"name": "POWER LINE", "hookc": "A BIRD ON A LIVE WIRE", "hurtc": "THAT MUCH PUSH COULD HURT",
                         "whyc": "SO WHY IS THE BIRD FINE?", "diffc": "CURRENT NEEDS A DIFFERENCE", "feetc": "BOTH FEET, ONE WIRE",
                         "bigc": "A BIG BIRD TOUCHES TWO WIRES", "voltc": "ITS BODY JOINS TWO VOLTAGES", "spacec": "SPACE THE WIRES FAR APART",
                         "eaglec": "SIZED FOR AN EAGLE", "grndc": "A WIRE AND A GROUNDED PART", "joinc": "THE BIRD JOINS TWO VOLTAGES",
                         "coverc": "COVER THE WIRE AND ITS HOLDER", "safec": "NOW IT CANNOT TOUCH THEM", "perchc": "BIRDS PERCH ANYWHERE",
                         "riskc": "EVEN IN RISKY SPOTS", "guardc": "PERCH GUARDS NUDGE BIRDS AWAY", "seconc": "A SAFER SPOT, A SECOND CHOICE",
                         "rv1": "A BIRD IS FINE: NO DIFFERENCE", "rv2": "NEVER FOR A PERSON TO TOUCH", "tag1": "THE BIRD HAS NO IDEA",
                         "tag2": "HOW BRAVE IT LOOKS",
                         "u_volts": "THOUSANDS OF VOLTS", "u_hurt": "COULD HURT", "u_high": "HIGH", "u_low": "LOW", "u_same": "SAME VOLTAGE",
                         "u_far": "FAR APART", "u_ground": "GROUNDED", "u_noroom": "NO ROOM", "u_live": "LIVE WIRE", "u_second": "SECOND CHOICE",
                         "u_danger": "DANGER", "u_next": "NEXT", "u_60": "60 IN", "u_40": "40 IN", "u_covered": "COVERED"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: ماوس الكمبيوتر"),
                      "stat": [("60", "إنش بالعرض"), ("40", "إنش للأعلى")],
                      "L": {"name": "خط كهرباء", "hookc": "طير على سلك كهرباء", "hurtc": "هذا الفولت يضر الإنسان",
                            "whyc": "ليش الطير بخير؟", "diffc": "التيار يحتاج فرق", "feetc": "رجلين على سلك واحد",
                            "bigc": "طير كبير يلمس سلكين", "voltc": "جسمه يربط بين فولتين", "spacec": "تبعيد الأسلاك عن بعض",
                            "eaglec": "بمسافة تكفي نسر", "grndc": "سلك وجزء موصول بالأرض", "joinc": "الطير يربط بين فولتين",
                            "coverc": "تغطية السلك والعازل", "safec": "الحين ما يقدر يلمسهم", "perchc": "الطيور تقعد في أي مكان",
                            "riskc": "حتى الأماكن الخطرة", "guardc": "الواقيات تبعد الطير", "seconc": "مكان أسلم، وخيار ثاني",
                            "rv1": "الطير بخير: ما فيه فرق", "rv2": "ما يلمسه إنسان أبدًا", "tag1": "الطير ما يدري",
                            "tag2": "كم يبان شجاع",
                            "u_volts": "آلاف الفولت", "u_hurt": "ممكن يضر", "u_high": "عالي", "u_low": "واطي", "u_same": "نفس الفولت",
                            "u_far": "مسافة كبيرة", "u_ground": "موصول بالأرض", "u_noroom": "ما فيه مجال", "u_live": "سلك فيه كهرباء",
                            "u_second": "خيار ثاني", "u_danger": "خطر", "u_next": "الجاي", "u_60": "60 إنش", "u_40": "40 إنش",
                            "u_covered": "مغطّى"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "bird1": ("hook", "BIRD", 0.2), "volts1": ("hook", "VOLTS", 0.8),
            "hurt2": ("break1", "HURT", 0.25), "why2": ("break1", "WHY", 0.62),
            "diff3": ("fix1", "DIFFERENCE", 0.15), "water3": ("fix1", "WATER", 0.35), "slope3": ("fix1", "SLOPE", 0.5),
            "feet3": ("fix1", "FEET", 0.68), "wire3": ("fix1", "WIRE", 0.78), "nothing3": ("fix1", "NOTHING", 0.88),
            "big4": ("break2", "BIG", 0.15), "two4": ("break2", "TWO", 0.35), "body4": ("break2", "BODY", 0.6),
            "volt4": ("break2", "VOLTAGES", 0.78), "cur4": ("break2", "CURRENT", 0.92),
            "wires5": ("fix2", "WIRES", 0.3), "far5": ("fix2", "FAR", 0.5), "eagle5": ("fix2", "EAGLE", 0.85),
            "touch6": ("break3", "TOUCHING", 0.2), "wire6": ("break3", "WIRE", 0.38), "ground6": ("break3", "GROUND", 0.7),
            "volt6": ("break3", "VOLTAGES", 0.88),
            "room7": ("fix3", "ROOM", 0.15), "cover7": ("fix3", "COVER", 0.35), "wire7": ("fix3", "WIRE", 0.55),
            "holder7": ("fix3", "HOLDER", 0.7), "touch7": ("fix3", "TOUCH", 0.88),
            "perch8": ("break4", "PERCH", 0.2), "any8": ("break4", "ANYWHERE", 0.5), "risky8": ("break4", "RISKY", 0.85),
            "guards9": ("fix4", "GUARDS", 0.2), "nudge9": ("fix4", "NUDGE", 0.4), "safer9": ("fix4", "SAFER", 0.65),
            "second9": ("fix4", "SECOND", 0.88),
            "follow": ("cta", "FOLLOW", 0.1), "mouse10": ("cta", "MOUSE", 0.92),
            "fine11": ("reveal", "FINE", 0.12), "diff11": ("reveal", "DIFFERENCE", 0.35), "line11": ("reveal", "LINE", 0.62),
            "touch11": ("reveal", "TOUCH", 0.9),
            "gap12": ("stat", "GAP", 0.1), "sixty12": ("stat", "SIXTY", 0.5), "forty12": ("stat", "FORTY", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "bird14": ("tag", "BIRD", 0.1), "idea14": ("tag", "IDEA", 0.45), "brave14": ("tag", "BRAVE", 0.85)}
        self.anchors(spec)
        chain(T, ["bird1", "volts1"], 0.5)
        chain(T, ["hurt2", "why2"], 0.6)
        chain(T, ["diff3", "water3", "slope3", "feet3", "wire3", "nothing3"], 0.4)
        chain(T, ["big4", "two4", "body4", "volt4", "cur4"], 0.4)
        chain(T, ["wires5", "far5", "eagle5"], 0.6)
        chain(T, ["touch6", "wire6", "ground6", "volt6"], 0.5)
        chain(T, ["room7", "cover7", "wire7", "holder7", "touch7"], 0.4)
        chain(T, ["perch8", "any8", "risky8"], 0.5)
        chain(T, ["guards9", "nudge9", "safer9", "second9"], 0.5)
        chain(T, ["fine11", "diff11", "line11", "touch11"], 0.5)
        chain(T, ["gap12", "sixty12", "forty12"], 0.6)
        chain(T, ["bird14", "idea14", "brave14"], 0.6)
        T["fix1end"] = min(T["nothing3"] + 1.1, s("break2") - 0.5)
        T["fix2end"] = min(T["eagle5"] + 1.4, s("break3") - 0.5)
        T["fix3end"] = min(T["touch7"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["second9"] + 1.2, s("cta") - 0.5)
        T["s1"] = max(T["sixty12"], s("stat") + 0.9)
        T["s2"] = max(T["forty12"], T["s1"] + 1.8)
        for lab, ph, d in (("break2", "two", 1), ("break3", "pole", -1), ("break4", "perch", 1), ("cta", "mouse", -1), ("reveal", "wire", 1),
                           ("stat", "stat", -1), ("closer", "wire", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["why2"], T["fix1end"]), (T["volt4"], T["fix2end"]), (T["volt6"], T["fix3end"]), (T["risky8"], T["fix4end"])]
        self.shakes = [(T["why2"] - 0.1, 0.25, 3), (T["fix1end"], 0.3, 4), (T["body4"], 0.4, 6), (T["fix2end"], 0.3, 4),
                       (T["volt6"], 0.4, 6), (T["fix3end"], 0.3, 4), (T["risky8"], 0.3, 5), (T["fix4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: wire (hook, break1, fix1, reveal, closer)
    def draw_wire(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "fix1", "reveal", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("hook", "reveal", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        fy = lambda x: sagw(x, 930.0, 26.0)
        if ph in ("hook", "break1"):
            pts = wire_pts(30, 1050, fy)
            draw_wire_line(c, pts, a)
            beads(c, pts, t, n=14, speed=0.22, r=8, col=GOLD, a=a)
            kb = e_back(prog(t, T["bird1"] - 0.1, T["bird1"] + 0.4)) if ph == "hook" else 1.0
            bird_icon(c, 540, fy(540), 1.55 * clamp(kb), clamp(kb * 1.5) * a, t)
            kv = e_back(prog(t, T["volts1"] - 0.1, T["volts1"] + 0.4)) * (1 - prog(t, s("break1") - 0.05, s("break1") + 0.35))
            if kv > 0.01:
                bolt(c, 170, 800, 1.1 * clamp(kv), GOLD, clamp(kv * 1.5))
                bolt(c, 910, 800, 1.1 * clamp(kv), GOLD, clamp(kv * 1.5))
                self.say(c, "u_volts", 540, 690, 42, GOLD, a=clamp(kv * 1.5))
            if ph == "break1":
                kh = e_back(prog(t, T["hurt2"] - 0.1, T["hurt2"] + 0.4))
                if kh > 0.01:
                    hazard_sign(c, 210, 770, 1.0 * clamp(kh), clamp(kh * 1.5), t)
                    self.say(c, "u_hurt", 210, 900, 32, "#E2E8F0", a=clamp(kh * 1.5))
                self.q(c, t, T["why2"], 810, 760, 150)
        elif ph == "fix1":
            kfix = e_io(prog(t, s("fix1") - 0.1, s("fix1") + 0.6))
            yr = lambda x: lerp(fy(x), 1000.0, kfix)
            left = wire_pts(30, 520, fy)
            right = wire_pts(520, 1050, yr)
            hl = prog(t, T["wire3"] - 0.1, T["wire3"] + 0.3)
            draw_wire_line(c, left, 1.0 - kfix)
            draw_wire_line(c, right, 1.0, col=mix(WIRE_COL, GOLD, 0.45 * hl))
            beads(c, left, t, n=7, speed=0.22, r=8, col=GOLD, on=1.0 - kfix)
            beads(c, right, t, n=7, speed=0.22, r=8, col=GOLD)
            bx = lerp(540.0, 800.0, kfix)
            by = yr(bx)
            kd = e_back(prog(t, T["diff3"] - 0.1, T["diff3"] + 0.4))
            if kd > 0.01:                                                                      # the slope with water drops
                ra = clamp(kd * 1.5)
                p0, p1 = (110, 790), (470, 1030)
                c.drawLine(p0[0], p0[1], p1[0], p1[1], P("#0B1220", 0.7 * ra, stroke=24))
                c.drawLine(p0[0], p0[1], p1[0], p1[1], P(WIRE_COL, ra, stroke=15))
                self.say(c, "u_high", 150, 760, 32, GOLD, a=ra)
                self.say(c, "u_low", 470, 1090, 32, CYAN, a=ra)
                kw = clamp(prog(t, T["water3"] - 0.1, T["water3"] + 0.3))
                for i in range(5):
                    u = (t * 0.28 + i / 5.0) % 1.0
                    dx = lerp(p0[0] + 30, p1[0] - 30, u) + 12
                    dy = lerp(p0[1] + 30, p1[1] - 30, u) - 18
                    env = min(prog(u, 0.0, 0.08), 1 - prog(u, 0.92, 1.0))
                    drop(c, dx, dy, 15, CYAN, a=kw * env * ra)
                ks = prog(t, T["slope3"] - 0.1, T["slope3"] + 0.5)
                arrow_path(c, [(170, 760), (390, 907)], ks, GOLD, 0.9 * ra, w=7, head=22)
            bird_icon(c, bx, by, 1.4, 1.0, t)
            kf_ = e_back(prog(t, T["feet3"] - 0.1, T["feet3"] + 0.4))
            if kf_ > 0.01:
                for fx in (-17.0, 19.6):
                    add_glow(c, bx + fx, by, 30, GOLD, 0.6 * clamp(kf_))
                    c.drawCircle(bx + fx, by, 9 * clamp(kf_), P(GOLD, clamp(kf_ * 1.5)))
            ke = e_back(prog(t, T["wire3"] - 0.1, T["wire3"] + 0.4))
            if ke > 0.01:
                text(c, "=", bx, by + 100, 84 * clamp(ke), GOLD, "Poppins-Black", a=clamp(ke * 1.5), stroke_color="#0B0B0B", stroke_w=8)
                self.say(c, "u_same", bx, by + 150, 32, "#E2E8F0", a=clamp(ke * 1.5))
            kn = e_back(prog(t, T["nothing3"] - 0.1, T["nothing3"] + 0.4))
            check_mark(c, bx + 140, by - 190, clamp(kn), 1.0, size=30, lw=12)
        elif ph == "reveal":
            pts = wire_pts(30, 1050, fy)
            draw_wire_line(c, pts, a)
            beads(c, pts, t, n=12, speed=0.2, r=8, col=GOLD, a=a)
            bx = 330.0
            bird_icon(c, bx, fy(bx), 1.45 * clamp(k), a, t, mood="happy" if t > T["fine11"] else "calm")
            kf_ = e_back(prog(t, T["fine11"] - 0.1, T["fine11"] + 0.4))
            check_mark(c, bx, 730, clamp(kf_), 1.0, size=38, lw=14)
            kd = e_back(prog(t, T["diff11"] - 0.1, T["diff11"] + 0.4))
            if kd > 0.01:
                text(c, "=", bx, fy(bx) + 100, 84 * clamp(kd), GOLD, "Poppins-Black", a=clamp(kd * 1.5), stroke_color="#0B0B0B", stroke_w=8)
                self.say(c, "u_same", bx, fy(bx) + 150, 32, "#E2E8F0", a=clamp(kd * 1.5))
            kl = e_back(prog(t, T["line11"] - 0.1, T["line11"] + 0.4))
            if kl > 0.01:
                hazard_sign(c, 800, 770, 1.5 * clamp(kl), clamp(kl * 1.5), t)
                self.say(c, "u_danger", 800, 925, 36, GOLD, a=clamp(kl * 1.5))
        else:                                                                                  # closer: a tower with a bird on its wire
            S_ = 1.05
            pylon_icon(c, 540, 1160, S_ * k, a)
            ax = 540 + 150 * S_
            ay = 1160 - 300 * S_ + 30 * S_
            u_ = 0.5
            bxx = ax + 340 * S_ * u_
            byy = ay + (16 * u_ + 34 * 4 * u_ * (1 - u_)) * S_
            kb = e_back(prog(t, s("closer") + 0.15, s("closer") + 0.6))
            bird_icon(c, bxx, byy, 1.0 * clamp(kb), clamp(kb * 1.5) * a, t, mood="happy")
            for dx, dy, ss_, ph_ in ((-420, -330, 1.0, 0.0), (400, -350, 0.8, 1.7), (-380, 40, 0.7, 3.1), (420, 20, 0.9, 2.2)):
                star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_wire(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("hurtc", s("break1") + 0.1, ORG, 46), ("whyc", T["why2"] - 0.3, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["why2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["why2"] + 0.1, 1.0)
        elif ph == "fix1":
            self.seq([("diffc", s("fix1") + 0.1, CYAN, 46), ("feetc", T["feet3"] - 0.3, GOOD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["line11"] - 0.4, WARN, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: two (an eagle on two wires)
    def draw_two(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        y_low = 1020.0
        gap = lerp(250.0, 410.0, e_io(prog(t, T["wires5"] - 0.1, T["wires5"] + 0.9))) if ph == "fix2" else 250.0
        y_up = y_low - gap
        lw_ = wire_pts(40, 1040, lambda x: y_low)
        uw_ = wire_pts(40, 1040, lambda x: y_up)
        draw_wire_line(c, lw_, a, w=10, col=mix(WIRE_COL, CYAN, 0.5))
        draw_wire_line(c, uw_, a, w=10, col=mix(WIRE_COL, PINK, 0.5))
        beads(c, lw_, t, n=10, speed=0.18, r=8, col=CYAN, a=a)
        beads(c, uw_, t, n=10, speed=0.18, r=8, col=PINK, a=a)
        kv = e_back(prog(t, T["two4"] - 0.1, T["two4"] + 0.4)) if ph == "break2" else 1.0
        if kv > 0.01:
            text(c, "V1", 975, y_low - 24, 40, CYAN, "Poppins-Black", a=clamp(kv * 1.5), stroke_color="#0B0B0B", stroke_w=7)
            text(c, "V2", 975, y_up - 24, 40, PINK, "Poppins-Black", a=clamp(kv * 1.5), stroke_color="#0B0B0B", stroke_w=7)
        xe, s_e = 430.0, 1.5
        kb = e_back(prog(t, T["big4"] - 0.1, T["big4"] + 0.45)) if ph == "break2" else 1.0
        wk = e_out(prog(t, T["two4"] - 0.1, T["two4"] + 0.5)) if ph == "break2" else 1.0
        zap = prog(t, T["body4"] - 0.05, T["body4"] + 0.25) * (1 - prog(t, s("fix2") - 0.2, s("fix2") - 0.05)) if ph == "break2" else 0.0
        wt = (36.0 / s_e, (y_up - y_low) / s_e)
        wing = None if wk < 0.02 else (lerp(14.0, wt[0], wk), lerp(-40.0, wt[1], wk))
        happy = ph == "fix2" and t > T["eagle5"]
        mood = "worry" if zap > 0.3 else ("happy" if happy else "calm")
        bird_icon(c, xe, y_low, s_e * clamp(kb), clamp(kb * 1.5) * a, t, kind="eagle", wing=wing, mood=mood, shock=zap)
        if ph == "break2" and wk > 0.9:
            add_glow(c, xe + 36, y_up, 50, GOLD, 0.45 * clamp(wk))
        if zap > 0.01:
            pz = [(xe + 36, y_up), (xe + 20, y_up + 70), (xe - 3, y_low - 111), (xe, y_low - 93), (xe + 21, y_low - 20)]
            zap_line(c, pz, t, zap * a, seed=2)
            kc = prog(t, T["cur4"] - 0.1, T["cur4"] + 0.3)
            beads(c, pz, t, n=5, speed=0.9, r=7, col="#FFFFFF", a=a, on=kc, glow=0.6)
        if ph == "fix2":
            kf_ = e_back(prog(t, T["far5"] - 0.1, T["far5"] + 0.4))
            if kf_ > 0.01:
                xm, ym = 860.0, (y_up + y_low) / 2.0
                arrow(c, xm, ym, xm, y_up + 18, GOLD, 0.95 * clamp(kf_), w=6, head=20)
                arrow(c, xm, ym, xm, y_low - 18, GOLD, 0.95 * clamp(kf_), w=6, head=20)
                self.say(c, "u_far", 700, ym + 12, 36, GOLD, a=clamp(kf_ * 1.5))
            ke = e_back(prog(t, T["eagle5"] - 0.1, T["eagle5"] + 0.4))
            check_mark(c, 660, 860, clamp(ke), 1.0, size=34, lw=13)
        self._end(c)

    def ui_two(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("bigc", s("break2") + 0.1, CYAN, 44), ("voltc", T["body4"] - 0.3, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["volt4"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["volt4"], 1.0)
        else:
            self.seq([("spacec", s("fix2") + 0.1, CYAN, 46), ("eaglec", T["eagle5"] - 0.3, GOOD, 46)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: pole (a bird on a grounded crossarm; the covers)
    def draw_pole(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        px, wy_, yc = 475.0, 642.0, 846.0
        pole_body(c, px, yc + 28, 1210, 46, a)
        crossarm(c, 150, 800, yc, a)
        hot = prog(t, T["ground6"] - 0.05, T["ground6"] + 0.4) if ph == "break3" else 0.0
        c.drawLine(px, yc + 30, px, 1082, P("#0B1220", 0.6 * a, stroke=15))
        c.drawLine(px, yc + 30, px, 1082, P(mix("#94A3B8", GOLD, hot), a, stroke=9))
        ground_symbol(c, px, 1122, a, hot)
        if ph == "break3":
            self.say(c, "u_ground", px + 215, 1140, 34, GOLD, a=clamp(hot * 1.5))
        wire = wire_pts(50, 1050, lambda x: wy_)
        draw_wire_line(c, wire, a, w=10)
        beads(c, wire, t, n=12, speed=0.2, r=8, col=GOLD, a=a)
        insulator(c, 700, yc, 190, a, 3)
        if ph == "break3":
            kl = e_back(prog(t, T["wire6"] - 0.1, T["wire6"] + 0.4))
            if kl > 0.01:
                bolt(c, 880, 700, 0.8 * clamp(kl), GOLD, clamp(kl * 1.5))
                self.say(c, "u_live", 880, 775, 32, GOLD, a=clamp(kl * 1.5))
        bx, s_b = 370.0, 1.25
        wk = e_out(prog(t, (T["touch6"] if ph == "break3" else T["touch7"]) - 0.1, (T["touch6"] if ph == "break3" else T["touch7"]) + 0.5))
        zap = prog(t, T["volt6"] - 0.05, T["volt6"] + 0.3) * (1 - prog(t, s("fix3") - 0.2, s("fix3") - 0.05)) if ph == "break3" else 0.0
        wt = ((400.0 - bx) / s_b, (wy_ - yc) / s_b)
        wing = None if wk < 0.02 else (lerp(14.0, wt[0], wk), lerp(-40.0, wt[1], wk))
        happy = ph == "fix3" and wk > 0.9
        mood = "worry" if zap > 0.3 else ("happy" if happy else "calm")
        bird_icon(c, bx, yc, s_b * clamp(k), a, t, wing=wing, mood=mood, shock=zap)
        if ph == "break3" and wk > 0.9:
            add_glow(c, 400, wy_, 46, GOLD, 0.45 * clamp(wk))
        if zap > 0.01:
            pz = [(400, wy_), (388, 700), (370, 765), (388, 846), (430, 858), (px, 872), (px, 1085)]
            zap_line(c, pz, t, zap * a, seed=3)
            beads(c, pz, t, n=6, speed=0.8, r=7, col="#FFFFFF", a=a, glow=0.6)
        if ph == "fix3":
            kr = e_back(prog(t, T["room7"] - 0.1, T["room7"] + 0.4)) * (1 - prog(t, T["holder7"] - 0.3, T["holder7"]))
            if kr > 0.01:
                ra = clamp(kr * 1.5)
                arrow(c, 585, 668, 585, 715, GOLD, 0.95 * ra, w=6, head=18)
                arrow(c, 585, 820, 585, 775, GOLD, 0.95 * ra, w=6, head=18)
                self.say(c, "u_noroom", 585, 757, 30, "#E2E8F0", a=ra)
            kc = e_out(prog(t, T["cover7"] - 0.1, T["cover7"] + 0.8))
            cover_tube(c, lerp(1045.0, 290.0, kc), 1045.0, wy_, a)
            kh = e_back(prog(t, T["holder7"] - 0.1, T["holder7"] + 0.4))
            if kh > 0.01:
                c.save()
                c.translate(700, 770)
                c.scale(clamp(kh), clamp(kh))
                c.drawRRect(rr(-66, -128, 132, 128, 40), lin_paint(0, -128, 0, 0, ["#FDE68A", "#F59E0B", "#B45309"], [0.0, 0.5, 1.0], clamp(kh * 1.5)))
                c.drawRRect(rr(-66, -128, 132, 128, 40), P("#0B1220", 0.7 * clamp(kh * 1.5), stroke=4))
                c.restore()
                self.say(c, "u_covered", 880, 775, 32, GOLD, a=clamp(kh * 1.5))
            kk = e_back(prog(t, T["touch7"] + 0.1, T["touch7"] + 0.5))
            check_mark(c, 470, 730, clamp(kk), 1.0, size=32, lw=12)
        self._end(c)

    def ui_pole(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("grndc", s("break3") + 0.1, CYAN, 44), ("joinc", T["volt6"] - 0.3, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["volt6"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["volt6"], 1.0)
        else:
            self.seq([("coverc", s("fix3") + 0.1, CYAN, 44), ("safec", T["touch7"] - 0.3, GOOD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: perch (birds on a crossarm, guards, a lower perch bar)
    def draw_perch(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        yc, px = 930.0, 540.0
        pole_body(c, px, yc + 28, 1210, 46, a)
        crossarm(c, 130, 950, yc, a)
        for xi in (250, 540, 830):
            insulator(c, xi, yc, 130, a, 2)
            wire_dot(c, xi, 780, 17, a)
        # the lower perch bar (fix4)
        kbar = e_back(prog(t, T["nudge9"] - 0.35, T["nudge9"] + 0.15)) if ph == "fix4" else 0.0
        safe = prog(t, T["safer9"] - 0.1, T["safer9"] + 0.4) if ph == "fix4" else 0.0
        if kbar > 0.01:
            bw = 420.0 * clamp(kbar)
            c.drawRRect(rr(px - bw / 2, 1060, bw, 18, 9), P("#0B1220", 0.7 * a))
            c.drawRRect(rr(px - bw / 2 + 2, 1062, max(1.0, bw - 4), 14, 7), P(mix(WIRE_COL, GL, safe), a))
            if safe > 0.01:
                add_glow(c, px, 1068, 260, GL, 0.18 * safe)
        # birds: C on the middle wire, A and B on the crossarm next to the wires
        kc_ = e_back(prog(t, T["perch8"] - 0.1, T["perch8"] + 0.4)) if ph == "break4" else 1.0
        bird_icon(c, px, 763, 0.9 * clamp(kc_), clamp(kc_ * 1.5) * a, t)
        ka_ = e_back(prog(t, T["any8"] - 0.1, T["any8"] + 0.4)) if ph == "break4" else 1.0
        kb_ = e_back(prog(t, T["any8"] + 0.1, T["any8"] + 0.6)) if ph == "break4" else 1.0
        rk = prog(t, T["risky8"] - 0.1, T["risky8"] + 0.4) if ph == "break4" else 0.0
        wt = (70.0, -150.0)
        wing = None if rk < 0.02 else (lerp(14.0, wt[0], e_out(rk)), lerp(-40.0, wt[1], e_out(rk)))
        pulse = 0.5 + 0.5 * math.sin(t * 9.0)
        if ph == "break4":
            for xb_, kk_, fl_ in ((320.0, ka_, -1.0), (760.0, kb_, 1.0)):
                bird_icon(c, xb_, yc, clamp(kk_), clamp(kk_ * 1.5) * a, t, wing=wing, flip=fl_, mood="worry" if rk > 0.3 else "calm",
                          shock=0.0)
                if rk > 0.01:
                    c.drawCircle(xb_, 870, 96, P(WARN, (0.55 + 0.35 * pulse) * clamp(rk), stroke=6))
            if rk > 0.7:
                for wx_ in (250.0, 830.0):
                    star4(c, wx_, 780, (0.7 + 0.5 * pulse) * clamp(rk), 0.95, col="#FDE047")
        else:
            # fix4: guards pop on the risky spots, then the birds hop to the lower bar
            kg = e_back(prog(t, T["guards9"] - 0.1, T["guards9"] + 0.4))
            t_hop = max(T["nudge9"] - 0.1, T["guards9"] + 0.45)
            hop = e_io(prog(t, t_hop, t_hop + 0.85))
            for xb_, xt_, fl0 in ((320.0, 420.0, -1.0), (760.0, 660.0, 1.0)):
                if kg > 0.01:
                    wdg = [(xb_ - 52 * clamp(kg), yc), (xb_, yc - 48 * clamp(kg)), (xb_ + 52 * clamp(kg), yc)]
                    poly(c, wdg, "#0B0B0B", clamp(kg * 1.5) * a, stroke=10)
                    poly(c, wdg, "#F59E0B", clamp(kg * 1.5) * a)
                xx = lerp(xb_, xt_, hop)
                yy = lerp(yc, 1060.0, hop) - 100.0 * 4.0 * hop * (1.0 - hop)
                fl_ = fl0 if hop < 0.5 else -fl0
                bird_icon(c, xx, yy, 1.0, a, t, flip=fl_, mood="happy" if (hop > 0.99 and safe > 0.5) else "calm")
            if safe > 0.01:
                for xt_ in (420.0, 660.0):
                    check_mark(c, xt_, 890, clamp(e_back(safe)), 1.0, size=26, lw=11)
            ks = e_back(prog(t, T["second9"] - 0.1, T["second9"] + 0.4))
            if ks > 0.01:
                c.drawRRect(rr(px - 170, 1098, 340, 58, 29), P("#0B1220", 0.85 * clamp(ks * 1.5)))
                c.drawRRect(rr(px - 170, 1098, 340, 58, 29), P(GOLD, 0.8 * clamp(ks * 1.5), stroke=3))
                self.say(c, "u_second", px, 1139, 32, GOLD, a=clamp(ks * 1.5))
        self._end(c)

    def ui_perch(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("perchc", s("break4") + 0.1, CYAN, 44), ("riskc", T["risky8"] - 0.3, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["risky8"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["risky8"], 1.0)
        else:
            self.seq([("guardc", s("fix4") + 0.1, CYAN, 42), ("seconc", T["safer9"] - 0.3, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: mouse (a computer mouse is next)
    def draw_mouse(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("cta",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["mouse10"] - 0.1, T["mouse10"] + 0.35)
        click = clamp(1.0 - abs(t - (T["mouse10"] + 0.25)) / 0.25) if t > T["mouse10"] - 0.1 else 0.0
        mouse_icon(c, 540, 965, 1.0 * k, a, click=click, t=t)
        for i in range(3):
            u = prog(t, T["mouse10"] - 0.1 + 0.28 * i, T["mouse10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(540, 900, lerp(120, 440, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1165, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (the wires seen from the end: 60 in across, 40 in up)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        mx = (lambda x: W - x) if self.rtl else (lambda x: x)
        for i, (x_, y_, col) in enumerate(((360.0, 810.0, CYAN), (720.0, 810.0, PINK), (360.0, 1050.0, GOLD))):
            kk = e_back(prog(t, T["gap12"] - 0.1 + 0.18 * i, T["gap12"] + 0.3 + 0.18 * i))
            wire_dot(c, mx(x_), y_, 30 * clamp(kk), a * clamp(kk * 1.5), col)
        p1 = e_out(prog(t, T["s1"], T["s1"] + 0.7))
        if p1 > 0.01:
            arrow(c, mx(540), 810, mx(lerp(540, 400, p1)), 810, GOLD, 0.95 * a, w=7, head=22)
            arrow(c, mx(540), 810, mx(lerp(540, 680, p1)), 810, GOLD, 0.95 * a, w=7, head=22)
            self.say(c, "u_60", mx(540), 755, 54, GOLD, a=clamp(p1 * 1.5))
        p2 = e_out(prog(t, T["s2"], T["s2"] + 0.7))
        if p2 > 0.01:
            arrow(c, mx(360), 930, mx(360), lerp(930, 850, p2), GOLD, 0.95 * a, w=7, head=22)
            arrow(c, mx(360), 930, mx(360), lerp(930, 1010, p2), GOLD, 0.95 * a, w=7, head=22)
            self.say(c, "u_40", mx(500), 945, 54, GOLD, a=clamp(p2 * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: tag (the bird in a tiny cape)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        pts = wire_pts(30, 1050, lambda x: sagw(x, 965.0, 14.0))
        draw_wire_line(c, pts, a)
        kb = prog(t, T["brave14"] - 0.1, T["brave14"] + 0.4)
        bird_icon(c, 540, sagw(540, 965.0, 14.0), 2.0 * clamp(k), a, t, cape=clamp(e_back(kb)), mood="happy" if kb > 0.5 else "calm")
        ki = e_back(prog(t, T["idea14"] - 0.1, T["idea14"] + 0.4)) * (1 - prog(t, T["brave14"] - 0.25, T["brave14"] + 0.05))
        if ki > 0.01:
            ia = clamp(ki * 1.5)
            for cx_, cy_, r_ in ((690, 800, 12), (655, 835, 8)):
                c.drawCircle(cx_, cy_, r_ * clamp(ki), P("#E2E8F0", ia))
            cloud_blob(c, 810, 660, 1.1 * clamp(ki), "#E2E8F0", ia, t)
            text(c, "?", 810, 700, 96 * clamp(ki), "#475569", "Poppins-Black", a=ia)
        if kb > 0.01:
            for dx, dy, ss_ in ((-300, -300, 1.0), (280, -330, 0.8), (-230, -120, 0.7), (300, -140, 0.9)):
                star4(c, 540 + dx, 940 + dy, ss_ * clamp(kb) * (0.8 + 0.2 * math.sin(t * 5 + dx)), 0.9)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["idea14"] - 0.3, CYAN, 42)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["bird1"], sfx.pop(5), -6), (T["volts1"], sfx.sizzle(0.6, 6), -8),
              (T["volts1"] + 0.05, sfx.pop(7), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["hurt2"], sfx.pop(25), -6), (T["why2"], sfx.pop(26), -6),
               (T["why2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["diff3"], sfx.pop(31), -6), (T["water3"], sfx.pop(32), -6),
               (T["slope3"], sfx.whoosh(0.5, True, 33), -12), (T["feet3"], sfx.pop(34), -6), (T["wire3"], sfx.click(35), -6),
               (T["nothing3"], sfx.pop(36), -6), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["big4"], sfx.pop(41), -6), (T["two4"], sfx.pop(42), -6),
               (T["body4"], sfx.buzz(0.5), -8), (T["body4"] + 0.05, sfx.sizzle(0.8, 43), -8), (T["volt4"], sfx.womp(), -10),
               (T["volt4"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 46), -6), (T["wires5"], sfx.whoosh(0.7, True, 47), -8), (T["far5"], sfx.pop(48), -6),
               (T["eagle5"], sfx.pop(49), -6), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["touch6"], sfx.pop(55), -6), (T["wire6"], sfx.pop(56), -6),
               (T["ground6"], sfx.click(57), -6), (T["volt6"], sfx.buzz(0.5), -8), (T["volt6"] + 0.05, sfx.sizzle(0.8, 58), -8),
               (T["volt6"] + 0.2, sfx.womp(), -10), (T["volt6"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 59), -6), (T["room7"], sfx.pop(60), -6), (T["cover7"], sfx.whoosh(0.7, False, 61), -8),
               (T["holder7"], sfx.pop(62), -6), (T["touch7"], sfx.tap(63), -6), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 65), -6), (T["perch8"], sfx.pop(66), -6), (T["any8"], sfx.pop(67), -6),
               (T["any8"] + 0.2, sfx.pop(68), -6), (T["risky8"], sfx.womp(), -10), (T["risky8"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 69), -6), (T["guards9"], sfx.pop(70), -6), (T["nudge9"], sfx.whoosh(0.5, True, 71), -8),
               (T["nudge9"] + 0.7, sfx.tap(72), -6), (T["safer9"], sfx.pop(73), -6), (T["second9"], sfx.pop(74), -6),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["mouse10"], sfx.click(94), -6),
               (T["mouse10"] + 0.1, sfx.sparkle(0.8, 8, 95), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 96), -6), (T["fine11"], sfx.pop(97), -6), (T["diff11"], sfx.pop(98), -6),
               (T["line11"], sfx.pop(99), -6), (T["line11"] + 0.1, sfx.alarm(2, 700.0), -14)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(103), -2), (T["cong2"], sfx.sparkle(1.4, 18, 104), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 105), -6), (T["idea14"], sfx.pop(106), -6), (T["brave14"], sfx.sparkle(0.9, 8, 107), -6),
               (T["brave14"] + 0.1, sfx.ding(), -8)]
        return ev


NAME = "powerline"
EPISODE = PowerLine
