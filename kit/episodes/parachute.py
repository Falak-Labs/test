"""Episode 133 - the hole in the top of a parachute (a round canopy has a vent on purpose: trapped air that can only spill out
one edge, then the other, swings the jumper; a hole lets a steady stream out of the middle and the swinging dies down; too big
a hole lets the jumper fall faster, so the real one is about half a meter across on cloth over ten meters wide; it also takes
the edge off the first rush of air; the landing is like jumping off a wall as high as a door, six or seven meters a second;
Leonardo drew a pyramid parachute over 500 years ago and in 2000 a man floated down in a copy, then landed under a modern
one).  v2 look, look-3 finish.  A made-up canopy and a faceless jumper, no brand marks.

Sets: sky (hook: the canopy and its hole; break1: the cloth fills with air, why cut a hole?; reveal; closer), swing (fix1: no
hole, the air spills out one edge then the other and the canopy swings; the hole opens, a stream leaves the top, it settles),
size (break2: a big hole, the jumper falls fast; fix2: the hole shrinks, half a meter against ten meters), open (break3: the
canopy snaps open and a jolt meter spikes; fix3: the hole lets air out and the meter stays low), land (break4: the landing;
fix4, cta: the same impact as a jump off a door-high wall), history (stat: Leonardo's sheet, a balloon, a copy, a modern canopy),
bucket (tag: a bucket with a hole against a canopy with one).
"""
from v2_base import *  # noqa: F401,F403
from tappay import cross  # noqa: E402

ELEC = "#FDE047"
HOT = "#FB923C"
SKYB = "#7DD3FC"
AIRC = "#CFEFFF"
SKIN = "#E8B48A"
ORGT = ("#FDBA74", "#F97316", "#B45309")
CRMT = ("#FFFBEB", "#FDE68A", "#D97706")
YG = 1235          # the ground line in the landing views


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


def rotp(x, y, px, py, deg):
    r = math.radians(deg)
    dx, dy = x - px, y - py
    return px + dx * math.cos(r) - dy * math.sin(r), py + dx * math.sin(r) + dy * math.cos(r)


def chevrons(c, x, y0, y1, t, n, col, a, size=15.0, speed=0.9, up=True):
    """Little arrow heads that travel from y0 to y1 (up: pointing up)."""
    for i in range(n):
        u = (t * speed + i / n) % 1.0
        y = lerp(y0, y1, u)
        al = a * math.sin(math.pi * u)
        d = -1 if up else 1
        c.drawPath(path_of([(x, y + d * size), (x - size, y - d * size * 0.6), (x + size, y - d * size * 0.6)]), P(col, al))


# ---------------------------------------------------------------------------------------------- the parachute and its jumper
def jumper(c, x, y, s=1.0, a=1.0, squash=0.0):
    """A faceless jumper hanging from the harness point (x, y); s = 1 is about 125 px tall."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * (1 + 0.25 * squash), s * (1 - 0.3 * squash))
    for sg in (-1, 1):
        c.drawLine(sg * 9, 8, sg * 24, -16, P("#E2E8F0", a, stroke=3))
    c.drawRRect(rr(-17, 4, 34, 58, 14), lin_paint(0, 4, 0, 62, ["#60A5FA", "#2563EB", "#1E3A8A"], a=a))
    c.drawRRect(rr(-17, 4, 34, 58, 14), P("#FFFFFF", 0.4 * a, stroke=2))
    c.drawCircle(0, -6, 15, P("#F59E0B", a))
    c.drawCircle(0, -6, 15, P("#FFFFFF", 0.45 * a, stroke=2))
    for sg in (-1, 1):
        c.drawRRect(rr(sg * 9 - 7, 56, 14, 52, 7), P("#1E293B", a))
        c.drawRRect(rr(sg * 9 - 9, 100, 18, 12, 6), P("#0F172A", a))
    c.restore()


def chute(c, x, sy, w, hole=0.0, fill=1.0, ang=0.0, a=1.0, glow=0.0, t=0.0, L=0.62, js=1.0, n=8, ringcol=ELEC, who=True, squash=0.0):
    """A round parachute seen from a little above with its jumper below.  (x, sy) = the middle of the skirt, w = the skirt's
    width, hole = the vent's width as a share of w, fill 0..1 = how far the dome has opened, ang = swing about the apex (deg)."""
    if a <= 0:
        return
    wf = w * (0.22 + 0.78 * fill)
    h = 0.62 * w * (0.25 + 0.75 * fill)
    rx, ry = wf / 2, wf * 0.1
    ay = sy - h
    c.save()
    if ang:
        c.translate(x, ay)
        c.rotate(ang)
        c.translate(-x, -ay)
    hx, hy = x, sy + L * w
    pts = [(x + rx * math.cos(math.pi * k / n), sy + ry * math.sin(math.pi * k / n)) for k in range(n + 1)]
    back = [(x + rx * math.cos(math.pi * (k + 0.5) / n), sy - ry * math.sin(math.pi * (k + 0.5) / n)) for k in range(n)]
    for bx, by in back:
        c.drawLine(bx, by, hx, hy, P("#E2E8F0", 0.3 * a, stroke=2))

    def ctrl(p):
        dx = p[0] - x
        return (x + dx * 0.78, ay + h * 0.02), (x + dx * 1.1, sy - h * 0.38 + (p[1] - sy) * 0.2)

    for k in range(n):
        p0, p1 = pts[k], pts[k + 1]
        c0a, c0b = ctrl(p0)
        c1a, c1b = ctrl(p1)
        pp = skia.Path()
        pp.moveTo(x, ay)
        pp.cubicTo(c0a[0], c0a[1], c0b[0], c0b[1], p0[0], p0[1])
        for j in range(1, 4):
            th = math.pi * (k + j / 4.0) / n
            pp.lineTo(x + rx * math.cos(th), sy + ry * math.sin(th))
        pp.lineTo(p1[0], p1[1])
        pp.cubicTo(c1b[0], c1b[1], c1a[0], c1a[1], x, ay)
        pp.close()
        cols = ORGT if k % 2 == 0 else CRMT
        c.drawPath(pp, lin_paint(0, ay, 0, sy + ry, [cols[0], cols[1], cols[2]], a=a))
        c.drawPath(pp, P("#7C2D12", 0.35 * a, stroke=2))
    sil = skia.Path()
    sil.moveTo(*pts[0])
    c0a, c0b = ctrl(pts[0])
    sil.cubicTo(c0b[0], c0b[1], c0a[0], c0a[1], x, ay)
    c1a, c1b = ctrl(pts[n])
    sil.cubicTo(c1a[0], c1a[1], c1b[0], c1b[1], pts[n][0], pts[n][1])
    for j in range(1, 13):
        th = math.pi * (1 - j / 12.0)
        sil.lineTo(x + rx * math.cos(th), sy + ry * math.sin(th))
    sil.close()
    c.drawPath(sil, lin_paint(x - rx, 0, x + rx, 0, [("#000000", 0.30 * a), ("#000000", 0.0), ("#FFFFFF", 0.0), ("#000000", 0.34 * a)],
                              [0.0, 0.35, 0.65, 1.0]))
    rim = skia.Path()
    rim.moveTo(pts[0][0], pts[0][1])
    for j in range(1, 25):
        th = math.pi * j / 24.0
        rim.lineTo(x + rx * math.cos(th), sy + ry * math.sin(th))
    c.drawPath(rim, P("#7C2D12", 0.7 * a, stroke=5))
    c.drawPath(rim, P("#FFFFFF", 0.35 * a, stroke=2))
    if hole > 0.004:                                                                  # the vent at the very top
        hr = max(3.0, hole * wf / 2)
        hy2 = hr * 0.4
        cy = ay + hy2 * 0.35
        if glow > 0:
            add_glow(c, x, cy, hr * 2.6 + 20, ringcol, 0.55 * glow * a)
        c.drawOval(R(x - hr, cy - hy2, 2 * hr, 2 * hy2), P("#150B2B", 0.96 * a))
        c.drawOval(R(x - hr, cy - hy2, 2 * hr, 2 * hy2), P("#FFFFFF", 0.9 * a, stroke=3))
        if glow > 0:
            c.drawOval(R(x - hr * 1.25, cy - hy2 * 1.4, hr * 2.5, hy2 * 2.8), P(ringcol, 0.95 * glow * a, stroke=5))
    for px_, py_ in pts:
        c.drawLine(px_, py_, hx, hy, P("#F1F5F9", 0.85 * a, stroke=2.5))
    if who:
        jumper(c, hx, hy, 0.95 * js, a, squash)
    c.restore()


def meter(c, x, y0, y1, val, col, a=1.0, ghost=0.0):
    """A tall bar meter: x = center, from y1 (bottom) up to y0 (top); val 0..1; ghost = a faint mark of an earlier value."""
    if a <= 0:
        return
    c.drawRRect(rr(x - 34, y0, 68, y1 - y0, 30), P("#0B1230", 0.8 * a))
    c.drawRRect(rr(x - 34, y0, 68, y1 - y0, 30), P("#FFFFFF", 0.5 * a, stroke=3))
    hh = (y1 - y0 - 16) * clamp(val)
    if hh > 6:
        c.drawRRect(rr(x - 24, y1 - 8 - hh, 48, hh, 20), lin_paint(0, y1 - 8 - hh, 0, y1 - 8, [col, "#FFFFFF"], [0.0, 1.6], a=a))
    if ghost > 0:
        gy = y1 - 8 - (y1 - y0 - 16) * ghost
        c.drawLine(x - 46, gy, x + 46, gy, P(WARN, 0.9 * a, stroke=5))


class Parachute(EpisodeV2):
    BUILD_NO = 133
    LOOK = 3
    FIRST_SET = "sky"
    CLEAR = "#0A1A3C"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "PARACHUTE", "ar_sa": "الباراشوت"}
    EMPH = {"en": ["HOLE", "TOP", "PURPOSE", "AIR", "SWINGS", "STEADY", "FASTER", "SMALL", "HARD", "JOLT", "SOFTER", "LAND", "DOOR",
                   "FOLLOW", "FOUNTAIN", "LEONARDO", "PYRAMID", "CONGRATS", "YOURSELF", "BUCKET", "NOBODY"],
            "ar_sa": ["فتحة", "فوق", "مقصودة", "الهواء", "فيتمايل", "فيثبت", "أسرع", "صغيرة", "بقوة", "الضربة", "أخف", "الباب",
                      "تابعنا", "نافورة", "ليوناردو", "هرمي", "مبروك", "بنفسك", "دلو", "ثابت", "والفتحة", "الفتحة"]}
    KEYS = {"ar_sa": {
        ("hook", "PARACHUTE"): "باراشوت", ("hook", "HOLE"): "فتحة", ("hook", "TOP"): "فوق", ("hook", "PURPOSE"): "مقصودة",
        ("break1", "CATCHES"): "يمسك", ("break1", "AIR"): "الهواء", ("break1", "WHY"): "ليش", ("break1", "CUT"): "نسوي",
        ("break1", "HOLE"): "فتحة",
        ("fix1", "TRAPPED"): "المحبوس", ("fix1", "SPILLS"): "يطلع", ("fix1", "EDGE"): "طرف", ("fix1", "OTHER"): "الثاني",
        ("fix1", "SWINGS"): "فيتمايل", ("fix1", "HOLE"): "والفتحة", ("fix1", "TOP"): "فوق", ("fix1", "STEADY"): "فيثبت",
        ("break2", "HOLE"): "الفتحة", ("break2", "OUT"): "تطلع", ("break2", "FALL"): "ينزل", ("break2", "FASTER"): "أسرع",
        ("fix2", "BIG"): "كبرت", ("fix2", "SMALL"): "صغيرة", ("fix2", "HALF"): "نص", ("fix2", "METER"): "متر",
        ("fix2", "CLOTH"): "قماش", ("fix2", "TEN"): "عشرة", ("fix2", "WIDE"): "عرضه",
        ("break3", "RUSH"): "الهواء", ("break3", "HITS"): "يضرب", ("break3", "HARD"): "بقوة", ("break3", "SOFTENS"): "يخفف",
        ("fix3", "HOLE"): "الفتحة", ("fix3", "AIR"): "شوي", ("fix3", "OUT"): "تطلع", ("fix3", "JOLT"): "الضربة",
        ("fix3", "SOFTER"): "أخف",
        ("break4", "LAND"): "تنزل", ("break4", "HARD"): "كيف",
        ("fix4", "SIX"): "ستة", ("fix4", "SEVEN"): "سبعة", ("fix4", "SECOND"): "الثانية", ("fix4", "JUMPING"): "القفز",
        ("fix4", "WALL"): "سور", ("fix4", "DOOR"): "الباب",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "FOUNTAIN"): "نافورة",
        ("reveal", "WIDE"): "واسع", ("reveal", "CLOTH"): "قماش", ("reveal", "AIR"): "الهواء", ("reveal", "SMALL"): "صغيرة",
        ("reveal", "HOLE"): "فتحة", ("reveal", "STEADY"): "ثابت",
        ("stat", "LEONARDO"): "ليوناردو", ("stat", "PYRAMID"): "هرمي", ("stat", "500"): "خمس", ("stat", "YEARS"): "سنة",
        ("stat", "2000"): "ألفين", ("stat", "FLOATED"): "نزل", ("stat", "COPY"): "بنسخة", ("stat", "LANDED"): "كمل",
        ("stat", "MODERN"): "حديث",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "NOBODY"): "احد", ("tag", "BUCKET"): "دلو", ("tag", "HOLE"): "مخرم", ("tag", "BUT"): "بس", ("tag", "THIS"): "هذا"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a dancing fountain"),
                   "stat": [],
                   "stat2": [("500+", "YEARS AGO: LEONARDO DREW IT"), ("2000", "A COPY FLOATED DOWN FROM A BALLOON")],
                   "L": {"hole": "A HOLE IN THE TOP", "purpose": "AND IT IS ON PURPOSE", "vent": "THE HOLE",
                         "catch": "A PARACHUTE CATCHES AIR", "why": "SO WHY CUT A HOLE IN IT?",
                         "nohole": "NO HOLE: THE AIR SPILLS OUT ONE EDGE", "other": "THEN THE OTHER: IT SWINGS",
                         "stream": "A HOLE: A STEADY STREAM OUT THE TOP", "steady": "SO IT STAYS STEADY",
                         "faster": "WON'T THE JUMPER FALL FASTER?", "big": "TOO BIG: FALLS FASTER",
                         "small": "SO THE HOLE STAYS SMALL", "hole50": "HOLE: HALF A METER", "cloth10": "CLOTH: OVER 10 METERS WIDE",
                         "rush": "THE FIRST RUSH OF AIR HITS HARD", "soft": "WHAT SOFTENS THAT JOLT?", "jolt": "JOLT",
                         "softer": "SOME AIR ESCAPES: A SOFTER JOLT", "before": "NO HOLE",
                         "land": "BUT YOU STILL HAVE TO LAND", "howhard": "HOW HARD IS THE LANDING?",
                         "speed": "6-7 METERS A SECOND", "wall": "LIKE JUMPING OFF A DOOR-HIGH WALL",
                         "r1": "WIDE CLOTH CATCHES AIR", "r2": "SMALL HOLE: STEADY",
                         "name": "PARACHUTE", "leo": "LEONARDO'S PYRAMID", "copy": "A COPY, FROM A BALLOON",
                         "modern": "THEN A MODERN PARACHUTE",
                         "nobody": "NOBODY WANTS A BUCKET WITH A HOLE", "butthis": "BUT YOU WANT THIS ONE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: نافورة ترقص"),
                      "stat": [],
                      "stat2": [("500+", "سنة: رسمه ليوناردو"), ("2000", "نسخة منه نزلت من منطاد")],
                      "L": {"hole": "فتحة في الأعلى", "purpose": "ومقصودة", "vent": "الفتحة",
                            "catch": "الباراشوت يمسك الهواء", "why": "ليش نسوي فيه فتحة؟",
                            "nohole": "بدون فتحة: الهواء يطلع من طرف", "other": "وبعدين من الثاني: يتمايل",
                            "stream": "فتحة: الهواء يطلع من فوق", "steady": "فيثبت",
                            "faster": "ما راح ينزل أسرع؟", "big": "كبيرة: ينزل أسرع",
                            "small": "عشان كذا الفتحة صغيرة", "hole50": "الفتحة: نص متر", "cloth10": "القماش: أكثر من عشرة أمتار",
                            "rush": "أول ما ينفتح الهواء يضرب بقوة", "soft": "وش يخفف الضربة؟", "jolt": "الضربة",
                            "softer": "الفتحة تطلّع شوي: الضربة أخف", "before": "بدون فتحة",
                            "land": "بس لازم تنزل على الأرض", "howhard": "كيف تكون النزلة؟",
                            "speed": "6-7 أمتار في الثانية", "wall": "مثل القفز من سور بطول الباب",
                            "r1": "قماش واسع يمسك الهواء", "r2": "فتحة صغيرة: ثابت",
                            "name": "الباراشوت", "leo": "هرم ليوناردو", "copy": "نسخة منه، من منطاد",
                            "modern": "وبعدين باراشوت حديث",
                            "nobody": "ما أحد يشتري دلو مخرّم", "butthis": "بس هذا تشتريه"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "para": ("hook", "PARACHUTE", 0.1), "hole": ("hook", "HOLE", 0.45), "top": ("hook", "TOP", 0.6),
            "purpose": ("hook", "PURPOSE", 0.9),
            "catches": ("break1", "CATCHES", 0.2), "air": ("break1", "AIR", 0.35), "why": ("break1", "WHY", 0.6),
            "cut": ("break1", "CUT", 0.75), "hole1": ("break1", "HOLE", 0.85),
            "trapped": ("fix1", "TRAPPED", 0.05), "spills": ("fix1", "SPILLS", 0.15), "edge": ("fix1", "EDGE", 0.25),
            "other": ("fix1", "OTHER", 0.4), "swings": ("fix1", "SWINGS", 0.5), "hole2": ("fix1", "HOLE", 0.58),
            "top2": ("fix1", "TOP", 0.75), "steady": ("fix1", "STEADY", 0.92),
            "hole3": ("break2", "HOLE", 0.15), "out": ("break2", "OUT", 0.35), "fall": ("break2", "FALL", 0.75),
            "faster": ("break2", "FASTER", 0.92),
            "big": ("fix2", "BIG", 0.2), "small": ("fix2", "SMALL", 0.4), "half": ("fix2", "HALF", 0.55),
            "meter": ("fix2", "METER", 0.62), "cloth": ("fix2", "CLOTH", 0.75), "ten": ("fix2", "TEN", 0.85),
            "wide": ("fix2", "WIDE", 0.95),
            "rush": ("break3", "RUSH", 0.25), "hits": ("break3", "HITS", 0.45), "hard3": ("break3", "HARD", 0.58),
            "softens": ("break3", "SOFTENS", 0.85),
            "hole4": ("fix3", "HOLE", 0.15), "air2": ("fix3", "AIR", 0.35), "out2": ("fix3", "OUT", 0.45),
            "jolt": ("fix3", "JOLT", 0.75), "softer": ("fix3", "SOFTER", 0.92),
            "land": ("break4", "LAND", 0.35), "hard4": ("break4", "HARD", 0.8),
            "six": ("fix4", "SIX", 0.25), "seven": ("fix4", "SEVEN", 0.35), "second": ("fix4", "SECOND", 0.5),
            "jumping": ("fix4", "JUMPING", 0.7), "wall": ("fix4", "WALL", 0.82), "door": ("fix4", "DOOR", 0.97),
            "follow": ("cta", "FOLLOW", 0.1), "fountain": ("cta", "FOUNTAIN", 0.85),
            "wide2": ("reveal", "WIDE", 0.1), "cloth2": ("reveal", "CLOTH", 0.2), "air3": ("reveal", "AIR", 0.45),
            "small2": ("reveal", "SMALL", 0.65), "hole5": ("reveal", "HOLE", 0.75), "steady2": ("reveal", "STEADY", 0.93),
            "leo": ("stat", "LEONARDO", 0.05), "pyr": ("stat", "PYRAMID", 0.15), "n500": ("stat", "500", 0.3),
            "years": ("stat", "YEARS", 0.35), "y2000": ("stat", "2000", 0.45), "floated": ("stat", "FLOATED", 0.58),
            "copy": ("stat", "COPY", 0.7), "landed": ("stat", "LANDED", 0.82), "modern": ("stat", "MODERN", 0.93),
            "cong2": ("closer", "CONGRATS", 0.16),
            "nobody": ("tag", "NOBODY", 0.1), "bucket": ("tag", "BUCKET", 0.3), "hole6": ("tag", "HOLE", 0.45),
            "but": ("tag", "BUT", 0.6), "this": ("tag", "THIS", 0.9)})
        T["top"] = max(T["top"], T["hole"] + 0.35)
        T["purpose"] = max(T["purpose"], T["top"] + 0.4)
        T["air"] = max(T["air"], T["catches"] + 0.4)
        T["why"] = max(T["why"], T["air"] + 0.5)
        T["edge"] = max(T["edge"], T["spills"] + 0.4)
        T["other"] = max(T["other"], T["edge"] + 0.5)
        T["swings"] = max(T["swings"], T["other"] + 0.4)
        T["hole2"] = max(T["hole2"], T["swings"] + 0.6)
        T["top2"] = max(T["top2"], T["hole2"] + 0.4)
        T["steady"] = max(T["steady"], T["top2"] + 0.5)
        T["out"] = max(T["out"], T["hole3"] + 0.4)
        T["fall"] = max(T["fall"], T["out"] + 0.4)
        T["faster"] = max(T["faster"], T["fall"] + 0.4)
        T["small"] = max(T["small"], T["big"] + 0.6)
        T["half"] = max(T["half"], T["small"] + 0.5)
        T["cloth"] = max(T["cloth"], T["half"] + 0.9)
        T["ten"] = max(T["ten"], T["cloth"] + 0.3)
        T["hits"] = max(T["hits"], T["rush"] + 0.4)
        T["hard3"] = max(T["hard3"], T["hits"] + 0.4)
        T["softens"] = max(T["softens"], T["hard3"] + 0.6)
        T["out2"] = max(T["out2"], T["hole4"] + 0.4)
        T["jolt"] = max(T["jolt"], T["out2"] + 0.4)
        T["softer"] = max(T["softer"], T["jolt"] + 0.4)
        T["hard4"] = max(T["hard4"], T["land"] + 0.5)
        T["seven"] = max(T["seven"], T["six"] + 0.3)
        T["second"] = max(T["second"], T["seven"] + 0.4)
        T["jumping"] = max(T["jumping"], T["second"] + 0.5)
        T["wall"] = max(T["wall"], T["jumping"] + 0.4)
        T["door"] = max(T["door"], T["wall"] + 0.4)
        T["cloth2"] = max(T["cloth2"], T["wide2"] + 0.3)
        T["air3"] = max(T["air3"], T["cloth2"] + 0.4)
        T["small2"] = max(T["small2"], T["air3"] + 0.4)
        T["hole5"] = max(T["hole5"], T["small2"] + 0.3)
        T["steady2"] = max(T["steady2"], T["hole5"] + 0.4)
        T["pyr"] = max(T["pyr"], T["leo"] + 0.5)
        T["n500"] = max(T["n500"], T["pyr"] + 0.5)
        T["y2000"] = max(T["y2000"], T["n500"] + 0.9)
        T["floated"] = max(T["floated"], T["y2000"] + 0.5)
        T["copy"] = max(T["copy"], T["floated"] + 0.4)
        T["landed"] = max(T["landed"], T["copy"] + 0.5)
        T["modern"] = max(T["modern"], T["landed"] + 0.4)
        T["bucket"] = max(T["bucket"], T["nobody"] + 0.4)
        T["hole6"] = max(T["hole6"], T["bucket"] + 0.4)
        T["but"] = max(T["but"], T["hole6"] + 0.5)
        T["this"] = max(T["this"], T["but"] + 0.5)
        # the landing: both jumpers touch the ground together, at the moment the door-high wall is named
        T["touch"] = T["wall"] + 0.5
        self.cut(s("fix1") - 0.12, "swing", 1)
        self.cut(s("break2") - 0.12, "size", -1)
        self.cut(s("break3") - 0.12, "open", 1)
        self.cut(s("break4") - 0.12, "land", -1)
        self.cut(s("reveal") - 0.12, "sky", 1)
        self.cut(s("stat") - 0.12, "history", -1)
        self.cut(s("closer") - 0.12, "sky", 1)
        self.cut(s("tag") - 0.2, "bucket", -1)
        self.spans = [(T["why"], T["steady"]), (T["faster"], T["small"]), (T["hard3"], T["softer"]), (T["hard4"], T["door"])]
        self.shakes = [(T["swings"] + 0.1, 0.25, 4), (T["faster"], 0.3, 5), (T["hits"], 0.4, 9), (T["touch"], 0.3, 6),
                       (s("closer") + 0.2, 0.3, 5)]
        # how far the sky has scrolled by (the integral of the fall speed), for the size set
        keys = [(0.0, 0.25), (T["hole3"], 0.25), (T["faster"] + 0.2, 1.6), (T["small"] - 0.2, 1.6), (T["small"] + 0.9, 0.3),
                (self.duration + 5, 0.3)]
        self._speed_keys = keys
        self._off, acc, dt = [], 0.0, 0.05
        for i in range(int((self.duration + 4) / dt) + 2):
            self._off.append(acc)
            acc += self.fall_speed(i * dt) * dt

    def fall_speed(self, t):
        k = self._speed_keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, v0), (t1, v1) in zip(k, k[1:]):
            if t < t1:
                return lerp(v0, v1, e_io(prog(t, t0, t1)))
        return k[-1][1]

    def fall_off(self, t):
        i = clamp(t / 0.05, 0, len(self._off) - 1.001)
        j = int(i)
        return lerp(self._off[j], self._off[j + 1], i - j)

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0F2A63", "#0A1A3C"])

    # ------------------------------------------------------------------ shared pieces
    def floor(self, c, top="#10224A"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def sky_bg(self, c, t, cols=("#123A86", "#3A82D6", "#A9D8FF"), off=0.0, fast=0.0):
        vrect(c, 0, 0, W, 1260, list(cols), [0.0, 0.6, 1.0])
        add_glow(c, 540, 760, 700, "#FFFFFF", 0.10)
        for i, (px, py, sc) in enumerate(((170, 520, 1.0), (880, 700, 0.8), (520, 1010, 1.2), (930, 1120, 0.7), (130, 900, 0.9),
                                          (700, 560, 0.6))):
            yy = 420 + (py - 420 - off * (150 + 60 * i)) % 840
            v2.cloud(c, (px + t * (6 + i)) % (W + 500) - 250, yy, sc, body="#FFFFFF", rim="#D6ECFF", a=0.55)
        if fast > 0.5:
            for i in range(16):
                x = (i * 181 + 40) % 1000 + 40
                y = 400 + ((i * 263 - off * 700 * (1 + (i % 3) * 0.3)) % 820)
                c.drawLine(x, y, x, y + 30 + 70 * min(fast, 2.0), P("#FFFFFF", 0.35 * min(1.0, fast - 0.4), stroke=3))

    def stream_up(self, c, x, y, t, a, spread=1.0, n=3):
        for i in range(n):
            u = (t * 1.5 + i / n) % 1.0
            for dx in (-1, 0, 1):
                c.drawCircle(x + dx * 16 * spread * (0.4 + u), y - 12 - 190 * u, 6 * (1 - 0.4 * u), P(AIRC, 0.9 * a * (1 - u)))

    # ------------------------------------------------------------------ set: sky (hook, break1, reveal, closer)
    def draw_sky(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.45, 0.3
        self.sky_bg(c, t)
        CX, SY, WW = 540, 800, 470
        if ph == "hook":
            k = e_back(prog(t, 0.35, 1.05))
            chute(c, CX, SY + 30 * (1 - k) + 6 * math.sin(t * 1.5), WW * (0.78 + 0.22 * k), hole=0.17, a=min(1.0, k * 2),
                  glow=bump(t, T["hole"] - 0.2, T["purpose"] + 1.2), t=t, ang=2.2 * math.sin(t * 1.2))
        elif ph == "break1":
            fl = e_io(prog(t, T["catches"] - 0.2, T["air"] + 0.6))
            chute(c, CX, SY, WW, hole=0.13, fill=0.72 + 0.28 * fl, t=t)
            ak = prog(t, T["catches"] - 0.1, T["catches"] + 0.3)
            for i in range(5):
                chevrons(c, CX - 190 + i * 95, SY + 380, SY + 60, t + i * 0.13, 2, SKYB, 0.85 * ak, 17, 0.8)
            qk = e_back(prog(t, T["why"] - 0.1, T["why"] + 0.3))
            if qk > 0:
                text(c, "?", CX, SY - 0.62 * WW - 50 + 8 * math.sin(t * 4), 130 * qk, ELEC, "Poppins-Black")
        elif ph == "reveal":
            k = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.5))
            ak = prog(t, T["air3"] - 0.1, T["air3"] + 0.3)
            chute(c, CX, SY, WW * (0.85 + 0.15 * k), hole=0.1, t=t, glow=bump(t, T["hole5"] - 0.1, T["hole5"] + 1.2),
                  ang=1.2 * math.sin(t * 1.3) * (1 - prog(t, T["steady2"] - 0.3, T["steady2"] + 0.5)))
            for i in range(5):
                chevrons(c, CX - 190 + i * 95, SY + 380, SY + 60, t + i * 0.13, 2, SKYB, 0.8 * ak, 17, 0.8)
            self.stream_up(c, CX, SY - 0.62 * WW * 0.96 + 10, t, prog(t, T["small2"], T["small2"] + 0.4))
        else:                                                                    # closer: the finished parachute
            k = e_back(prog(t, s("closer") - 0.1, s("closer") + 0.5))
            chute(c, CX, SY, WW * (0.9 + 0.1 * k), hole=0.1, t=t, ang=1.5 * math.sin(t * 1.3), glow=0.5 + 0.3 * math.sin(t * 3))
            add_glow(c, CX, SY - 120, 380, GOOD, 0.14)
        self.floor(c)

    def ui_sky(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hole", T["hole"] - 0.1, T["purpose"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "purpose", T["purpose"] - 0.1, s("break1") - 0.12, accent=GOOD, size=44)
            self.label(540, 512, 850, 512, "vent", T["hole"] - 0.05, s("break1") - 0.12, ELEC, 36)
            self.badge("check", T["purpose"] + 0.3, s("break1") - 0.15, x=930, y=620)
        elif ph == "break1":
            self.chip(540, 340, "catch", s("break1") + 0.1, T["why"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "why", T["why"] - 0.1, s("fix1") - 0.12, accent=ELEC, size=44)
        elif ph == "reveal":
            self.chip(540, 340, "r1", T["wide2"] - 0.1, T["small2"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "r2", T["small2"] - 0.1, s("stat") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["steady2"] + 0.3, s("stat") - 0.15, x=930, y=620)
        else:
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=ELEC, size=56)

    # ------------------------------------------------------------------ set: swing (fix1)
    def draw_swing(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.4, 0.25
        self.sky_bg(c, t, cols=("#0E2F72", "#2B6BC4", "#8EC8F5"))
        CX, SY, WW = 540, 800, 470
        om = 3.1
        ramp = e_out(prog(t, T["trapped"] - 0.2, T["spills"] + 0.3))
        settle = 1 - e_io(prog(t, T["hole2"] - 0.05, T["steady"] + 0.2))
        amp = 17.0 * ramp * settle
        sv = math.sin(om * (t - T["trapped"]))
        hole = 0.13 * e_back(prog(t, T["hole2"] - 0.15, T["hole2"] + 0.45))
        ang = amp * sv
        ay = SY - 0.62 * WW
        chute(c, CX, SY, WW, hole=hole, ang=ang, t=t, glow=bump(t, T["hole2"] - 0.1, T["steady"] + 0.4))
        if t < T["hole2"] + 0.1 and ramp > 0.05:                                 # the air spills out one edge, then the other
            for sg, al in ((-1, max(0.0, sv)), (1, max(0.0, -sv))):
                ex, ey = rotp(CX + sg * WW / 2, SY + 10, CX, ay, ang)
                arrow(c, ex, ey, ex + sg * 120, ey + 60, SKYB, min(1.0, al * 1.6) * ramp, 12)
        k2 = prog(t, T["top2"] - 0.2, T["top2"] + 0.3)
        if k2 > 0:
            self.stream_up(c, CX, ay + 6, t, k2, 1.4, 4)
        self.floor(c)

    def ui_swing(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "nohole", T["trapped"] - 0.1, T["other"] - 0.1, accent=WARN, size=40)
        self.chip(540, 340, "other", T["other"] - 0.1, T["hole2"] - 0.1, accent=WARN, size=40)
        self.chip(540, 340, "stream", T["hole2"] - 0.1, T["steady"] - 0.1, accent=SKYB, size=40)
        self.chip(540, 340, "steady", T["steady"] - 0.1, s("break2") - 0.12, accent=GOOD, size=44)
        self.red(T["swings"])
        self.badge("alert", T["swings"], T["hole2"], x=930, y=620)
        self.badge("check", T["steady"] + 0.2, s("break2") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: size (break2, fix2)
    def draw_size(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.4, 0.25
        sp = self.fall_speed(t)
        self.sky_bg(c, t, cols=("#0F2D6B", "#2F73C9", "#9BD0FA"), off=self.fall_off(t), fast=sp)
        CX, SY, WW = 540, 800, 470
        if ph == "break2":
            hole = 0.13 + 0.30 * e_io(prog(t, T["hole3"] - 0.1, T["out"] + 0.5))
        else:
            hole = 0.43 - 0.30 * e_io(prog(t, T["small"] - 0.1, T["small"] + 0.7))
        ay = SY - 0.62 * WW * 0.97
        chute(c, CX + 5 * math.sin(t * 9) * min(1.0, sp - 0.3), SY, WW, hole=hole, fill=0.94, t=t)
        al = prog(t, T["hole3"] - 0.1, T["hole3"] + 0.4) * (1 - prog(t, T["small"] + 0.3, T["small"] + 0.9)) * clamp(hole / 0.3)
        if al > 0:
            self.stream_up(c, CX, ay + 6, t, al, 2.4, 4)
        if sp > 0.5:                                                             # speed lines past the jumper
            for i in range(6):
                x = 200 + i * 130
                c.drawLine(x, 1000, x, 1000 + 90 * sp, P("#FFFFFF", 0.3 * min(1.0, sp - 0.4), stroke=3))
        if ph == "fix2":
            k1 = prog(t, T["half"] - 0.1, T["half"] + 0.4)
            if k1 > 0:                                                           # the hole's width, small bracket
                hr = hole * WW * 0.94 / 2
                c.drawLine(CX - hr, ay - 30, CX + hr, ay - 30, P(ELEC, k1, stroke=5))
                for sg in (-1, 1):
                    c.drawLine(CX + sg * hr, ay - 42, CX + sg * hr, ay - 18, P(ELEC, k1, stroke=5))
            k2 = prog(t, T["cloth"] - 0.1, T["cloth"] + 0.4)
            if k2 > 0:                                                           # the cloth's width, big bracket
                half = WW * 0.94 / 2
                c.drawLine(CX - half, SY + 70, CX - half + 2 * half * k2, SY + 70, P(SKYB, k2, stroke=5))
                for sg in (-1, 1):
                    c.drawLine(CX + sg * half, SY + 54, CX + sg * half, SY + 86, P(SKYB, k2, stroke=5))
        self.floor(c)

    def ui_size(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.red(T["faster"])
            self.chip(540, 340, "big", T["hole3"] - 0.1, T["fall"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "faster", T["fall"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["faster"], s("fix2") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "big", T["big"] - 0.1, T["small"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "small", T["small"] - 0.1, T["half"] - 0.1, accent=GOOD, size=44)
            self.chip(540, 340, "hole50", T["half"] - 0.1, T["cloth"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "cloth10", T["cloth"] - 0.1, s("break3") - 0.12, accent=SKYB, size=44)
            self.badge("check", T["ten"] + 0.3, s("break3") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: open (break3, fix3)
    def draw_open(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.4, 0.25
        self.sky_bg(c, t, cols=("#0B2358", "#2563B8", "#86C2F0"), off=t * 1.4, fast=1.0)
        CX, SY, WW = 600, 780, 430
        t0 = T["hits"] - 0.1 if ph == "break3" else T["hole4"] - 0.05
        op = e_out(prog(t, t0, t0 + 0.5))                                         # the canopy snaps open
        fill = 0.06 + 0.94 * op
        jolt = bump(t, t0 + 0.3, t0 + 1.1)
        hole = 0.0 if ph == "break3" else 0.12 * prog(t, T["hole4"] - 0.2, T["hole4"] + 0.3)
        chute(c, CX, SY + 40 * jolt, WW, hole=hole, fill=fill, t=t, js=1.0, ang=0.0, glow=0.0)
        if ph == "break3":
            ar = prog(t, T["rush"] - 0.1, T["rush"] + 0.3) * (1 - prog(t, T["hard3"] + 0.4, T["hard3"] + 0.9))
            for i in range(5):
                chevrons(c, CX - 160 + i * 80, SY + 350, SY + 20, t + i * 0.1, 2, SKYB, 0.9 * ar, 17, 1.6)
            v2.shock_ring(c, CX, SY + 140, t, T["hits"], dur=0.6, r1=420, col="#FFFFFF", width=22, squash=0.6)
            val = 0.92 * e_out(prog(t, T["hits"] - 0.05, T["hits"] + 0.35)) * (1 - 0.15 * prog(t, T["hard3"], T["hard3"] + 0.8))
            meter(c, 130, 520, 1160, val, WARN)
        else:
            ak = prog(t, T["air2"] - 0.1, T["air2"] + 0.3)
            self.stream_up(c, CX, SY - 0.62 * WW * (0.25 + 0.75 * fill) * 0.97 + 8, t, ak * op, 1.6, 4)
            val = 0.42 * e_out(prog(t, T["hole4"] - 0.05, T["hole4"] + 0.45))
            meter(c, 130, 520, 1160, val, GOOD, ghost=0.92)
        self.floor(c)

    def ui_open(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.red(T["hits"])
            self.chip(540, 340, "rush", T["rush"] - 0.1, T["softens"] - 0.1, accent=WARN, size=42)
            self.chip(540, 340, "soft", T["softens"] - 0.1, s("fix3") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["hits"], s("fix3") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "softer", T["hole4"] - 0.1, s("break4") - 0.12, accent=GOOD, size=42)
            self.badge("check", T["softer"] + 0.2, s("break4") - 0.15, x=930, y=620)
        self.chip(130, 1215, "jolt", 0.0, self.duration + 1, accent=WARN if ph == "break3" else GOOD, size=32)

    # ------------------------------------------------------------------ set: land (break4, fix4, cta)
    def draw_land(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        vrect(c, 0, 0, W, 1260, ["#12306E", "#2F70C8", "#B9DFFF"], [0.0, 0.6, 1.0])
        add_glow(c, 540, 800, 650, "#FFFFFF", 0.10)
        c.drawRect(R(0, YG, W, 60), lin_paint(0, YG, 0, YG + 60, ["#3FA34D", "#276B34"]))
        for i, (px, py, sc) in enumerate(((180, 520, 0.9), (860, 640, 0.8), (520, 900, 1.0))):
            v2.cloud(c, (px + t * (5 + i)) % (W + 500) - 250, py, sc, body="#FFFFFF", rim="#D6ECFF", a=0.5)
        if ph == "break4":
            tl_ = T["hard4"] + 0.5                                               # touchdown
            fy = YG - max(0.0, tl_ - t) * 403.0
            sq = bump(t, tl_ - 0.05, tl_ + 0.4)
            chute(c, 540, fy - 319, 360, hole=0.1, t=t, fill=1.0 - 0.15 * sq, js=0.9, squash=sq * 0.6)
            if t > tl_ - 0.05:
                for i in range(6):
                    kk = prog(t, tl_, tl_ + 0.7)
                    c.drawCircle(540 + (i - 2.5) * 55 * (0.4 + kk), YG - 10 - 30 * kk, 14 + 12 * kk, P("#D9C7A0", 0.5 * (1 - kk)))
        else:
            tt = T["touch"]
            self.land_scene(c, t, tt)
        c.drawRect(R(0, YG + 60, W, 30), P("#1B3A22"))
        self.floor(c, "#173020")

    def land_scene(self, c, t, tt):
        """Left: a jumper on a wall as high as a door; right: a parachute jumper; both touch the ground at tt."""
        T = self.T
        wh = 125.0                                                               # the wall (and the door) in pixels
        bx0, bx1 = 140, 300
        c.drawRect(R(bx0, YG - wh, bx1 - bx0, wh), lin_paint(0, YG - wh, 0, YG, ["#C9B79C", "#8B7A63"]))
        c.drawRect(R(bx0, YG - wh, bx1 - bx0, 12), P("#E7D9BF"))
        for i in range(3):
            c.drawLine(bx0, YG - wh + 55 + i * 50, bx1, YG - wh + 55 + i * 50, P("#6F604E", 0.5, stroke=3))
        dk = prog(t, T["wall"] - 0.1, T["wall"] + 0.4)                           # the door, as high as the wall
        if dk > 0:
            c.drawRRect(rr(330, YG - wh * dk, 100, wh * dk, 6), lin_paint(0, YG - wh, 0, YG, ["#7C4A21", "#4A2A12"]))
            c.drawRRect(rr(330, YG - wh * dk, 100, wh * dk, 6), P("#FFFFFF", 0.4, stroke=3))
            c.drawCircle(412, YG - wh * 0.45 * dk, 6, P(ELEC, dk))
        # the man on the wall jumps when the wall is named; he lands at tt
        t1 = tt - 0.62
        fall = clamp((t - t1) / 0.62)
        yy = (YG - wh) + wh * (fall ** 2) if t >= t1 else YG - wh
        sq = bump(t, tt - 0.04, tt + 0.35)
        x = 220 + 30 * e_out(clamp((t - t1) / 0.4))
        c.save()
        c.translate(x, yy)
        c.scale(0.95 * (1 + 0.25 * sq), 0.95 * (1 - 0.3 * sq))
        c.drawRRect(rr(-17, -118, 34, 56, 14), lin_paint(0, -118, 0, -62, ["#FBBF24", "#D97706"]))
        c.drawCircle(0, -132, 15, P("#F59E0B"))
        for sg in (-1, 1):
            c.drawRRect(rr(sg * 9 - 7, -66, 14, 66, 7), P("#1E293B"))
        c.restore()
        # the parachute jumper: a steady fall of about 7 m/s; the last stretch before touchdown matches the man's fall
        v = 2 * wh / 0.62
        fy = YG - max(0.0, (tt - t)) * v
        a = prog(t, tt - 1.7, tt - 1.4)
        if a > 0:
            sqc = bump(t, tt - 0.04, tt + 0.35)
            chute(c, 770, fy - 295, 330, hole=0.1, t=t, js=0.85, a=a, fill=1.0 - 0.12 * sqc, squash=sqc * 0.6)
        if t > tt:
            kk = prog(t, tt, tt + 0.7)
            for xx in (220 + 30, 770):
                for i in range(5):
                    c.drawCircle(xx + (i - 2) * 45 * (0.4 + kk), YG - 8 - 26 * kk, 12 + 10 * kk, P("#D9C7A0", 0.5 * (1 - kk)))
            v2.shock_ring(c, 500, YG, t, tt, dur=0.5, r1=520, col="#FFFFFF", width=18, squash=0.18)

    def ui_land(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 340, "land", s("break4") + 0.1, T["hard4"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "howhard", T["hard4"] - 0.1, s("fix4") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["hard4"], s("fix4") - 0.2, x=930, y=620)
        elif ph == "fix4":
            self.chip(540, 340, "speed", T["six"] - 0.1, T["jumping"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "wall", T["jumping"] - 0.1, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["door"] + 0.3, s("cta") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: history (stat)
    def draw_history(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        k2 = e_io(prog(t, T["y2000"] - 0.5, T["y2000"] + 0.1))                   # the sheet leaves, the sky takes over
        self.sky_bg(c, t, cols=("#0D2557", "#2459B0", "#7DB9EE"))
        if k2 < 1.0:
            c.save()
            c.translate(540 - 1100 * k2, 900)
            c.rotate(-3 + 6 * k2)
            sk = e_back(prog(t, s("stat") - 0.05, s("stat") + 0.45))
            c.scale(sk, sk)
            c.drawRRect(rr(-330, -310, 660, 620, 18), lin_paint(0, -310, 0, 310, ["#F3E3B8", "#E1C98E", "#C9A862"]))
            c.drawRRect(rr(-330, -310, 660, 620, 18), P("#7A5A22", 0.8, stroke=5))
            ink = "#4A3410"
            ik = e_out(prog(t, T["leo"] + 0.2, T["pyr"] + 0.7))
            # the sketch: a pyramid of cloth, four cords, a little man
            c.drawPath(path_of([(0, -230), (-150, -20), (150, -20)]), P(ink, 0.9 * ik, stroke=6))
            c.drawLine(0, -230, 0, -20, P(ink, 0.5 * ik, stroke=3))
            c.drawLine(-150, -20, 0, -230, P(ink, 0.9 * ik, stroke=3))
            for sx in (-150, -50, 50, 150):
                c.drawLine(sx, -20, sx * 0.16, 120, P(ink, 0.8 * ik, stroke=3))
            c.drawCircle(0, 135, 14, P(ink, 0.9 * ik, stroke=4))
            c.drawLine(0, 149, 0, 215, P(ink, 0.9 * ik, stroke=4))
            c.drawLine(0, 215, -22, 262, P(ink, 0.9 * ik, stroke=4))
            c.drawLine(0, 215, 22, 262, P(ink, 0.9 * ik, stroke=4))
            c.drawLine(-70, 170, 70, 170, P(ink, 0.9 * ik, stroke=4))
            c.restore()
        if k2 > 0:
            # a balloon high on the right; a copy of the pyramid floats down beside it, a modern canopy opens at the end
            bx, by = 870, 720
            c.drawCircle(bx, by, 100, lin_paint(bx - 100, by, bx + 100, by, ["#FDBA74", "#F97316", "#B45309"], a=k2))
            c.drawRRect(rr(bx - 26, by + 140, 52, 36, 8), P("#7C4A21", k2))
            c.drawLine(bx - 60, by + 90, bx - 20, by + 140, P("#E2E8F0", k2, stroke=2))
            c.drawLine(bx + 60, by + 90, bx + 20, by + 140, P("#E2E8F0", k2, stroke=2))
            u = e_io(prog(t, T["floated"] - 0.2, T["landed"] + 0.6))
            px_, py_ = lerp(620, 520, u), lerp(740, 880, u)
            mk = e_out(prog(t, T["landed"] - 0.1, T["landed"] + 0.5))              # the modern canopy takes over
            drop = e_in(prog(t, T["modern"] - 0.2, T["modern"] + 0.8))
            ax_, ay_ = px_, py_ + 20 + 400 * drop
            if drop < 1:
                c.save()
                c.translate(ax_, ay_)
                c.rotate(25 * drop)
                pa = (1 - drop) * k2
                c.drawPath(path_of([(0, -190), (-130, -10), (130, -10)]), lin_paint(0, -190, 0, -10, ["#FEF3C7", "#F59E0B", "#B45309"], a=pa))
                c.drawPath(path_of([(0, -190), (-130, -10), (130, -10)]), P("#FFFFFF", 0.7 * pa, stroke=3))
                for sx in (-130, -43, 43, 130):
                    c.drawLine(sx, -10, 0, 130 * (1 - mk * 0.0), P("#E2E8F0", 0.8 * pa, stroke=2))
                c.restore()
            if mk < 0.01:
                jumper(c, px_, py_ + 150, 0.7, k2)
            else:
                chute(c, px_, py_ - 5, 250, hole=0.12, fill=mk, a=k2, js=0.7, t=t)
        self.floor(c, "#0D2557")

    def ui_history(self, c, t, tw):
        T, s = self.T, self.tl.s
        bt = 1 - prog(t, s("closer") - 0.1, s("closer") + 0.3)
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("n500", "y2000"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        self.chip(540, 1235, "leo", T["leo"] - 0.1, T["y2000"] - 0.3, accent=ELEC, size=40)
        self.chip(540, 1235, "copy", T["floated"] - 0.1, T["landed"] - 0.1, accent=SKYB, size=40)
        self.chip(540, 1235, "modern", T["landed"] - 0.1, s("closer") - 0.12, accent=GOOD, size=40)
        self.badge("check", T["modern"] + 0.3, s("closer") - 0.2, x=930, y=760)

    # ------------------------------------------------------------------ set: bucket (tag)
    def draw_bucket(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.2
        self.sky_bg(c, t, cols=("#10265C", "#25589F", "#6FAEE0"))
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        bx, by = 290, 960
        c.save()
        c.translate(bx, by)
        c.scale(k, k)
        c.drawPath(path_of([(-120, -150), (120, -150), (95, 130), (-95, 130)]), lin_paint(-120, 0, 120, 0, ["#E2E8F0", "#94A3B8", "#475569"]))
        c.drawPath(path_of([(-120, -150), (120, -150), (95, 130), (-95, 130)]), P("#FFFFFF", 0.5, stroke=4))
        c.drawOval(R(-124, -170, 248, 40), P("#CBD5E1"))
        c.drawOval(R(-108, -164, 216, 28), P("#1E293B"))
        c.drawArc(R(-100, -230, 200, 150), 200, 140, False, P("#94A3B8", stroke=8))
        hk = e_back(prog(t, T["hole6"] - 0.15, T["hole6"] + 0.3))
        c.drawCircle(-50, 70, 17 * hk, P("#0B1220"))
        c.drawCircle(-50, 70, 17 * hk, P("#FFFFFF", 0.6, stroke=3))
        if hk > 0.5:                                                             # water runs out of the hole
            for i in range(5):
                u = (t * 1.1 + i / 5.0) % 1.0
                c.drawCircle(-50 - 10 * u, 90 + 170 * u * u, 8 * (1 - 0.4 * u), P(SKYB, 0.9 * (1 - u * 0.5)))
        c.restore()
        nk = prog(t, T["nobody"] + 0.1, T["nobody"] + 0.5)
        if nk > 0:
            cross(c, 290, 1000, 190, nk, 0.9)
        ck = e_back(prog(t, T["but"] - 0.1, T["but"] + 0.45))
        if ck > 0.01:
            chute(c, 770, 840, 330 * ck, hole=0.12, t=t, js=0.85, ang=1.5 * math.sin(t * 1.4), glow=0.5 * ck,
                  a=min(1.0, ck * 1.5))
            v2.badge(c, 900, 640, prog(t, T["this"] - 0.1, T["this"] + 0.3), "check", t, 1.1)
        self.floor(c)

    def ui_bucket(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "nobody", T["nobody"] - 0.1, T["but"] - 0.1, accent=WARN, size=42)
        self.chip(540, 340, "butthis", T["but"] - 0.1, self.duration + 1, accent=GOOD, size=44)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.pop(110), -6), (T["hole"], sfx.chime(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 113), -6), (T["catches"], sfx.whoosh(0.5, True, 114), -10),
               (T["why"], sfx.pop(115), -4)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 117), -6), (T["spills"], sfx.hiss(0.7, 118), -10),
               (T["other"], sfx.hiss(0.7, 119), -10), (T["swings"], sfx.creak(0.8, 120), -8),
               (T["hole2"], sfx.pop(121), -4), (T["top2"], sfx.hiss(1.0, 122), -12), (T["steady"], sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 123), -6), (T["hole3"], sfx.pop(124), -6),
               (T["out"], sfx.hiss(1.2, 125), -8), (T["faster"], sfx.whoosh(0.6, True, 126), -6),
               (T["faster"] + 0.1, sfx.womp(), -8)]
        ev += [(s("fix2") - 0.0, sfx.whoosh(0.35, False, 127), -8), (T["small"], sfx.pop(128), -4),
               (T["half"], sfx.click(129), -6), (T["cloth"], sfx.click(130), -6), (T["ten"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 131), -6), (T["hits"], sfx.thud(0.5, 132), -2),
               (T["hits"] + 0.05, sfx.clank(160.0, 0.8, 133), -6), (T["hard3"], sfx.womp(), -8)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 134), -6), (T["hole4"] - 0.05, sfx.thud(0.3, 135), -8),
               (T["out2"], sfx.hiss(1.0, 136), -8), (T["softer"] + 0.1, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 137), -6), (T["hard4"] + 0.5, sfx.thud(0.35, 138), -4)]
        ev += [(s("fix4") - 0.0, sfx.whoosh(0.35, True, 139), -8), (T["six"], sfx.pop(140), -6),
               (T["jumping"], sfx.whoosh(0.4, True, 141), -6), (T["touch"], sfx.thud(0.4, 142), -2),
               (T["touch"] + 0.02, sfx.thud(0.3, 143), -6), (T["door"] + 0.3, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["air3"], sfx.hiss(0.8, 95), -10),
               (T["hole5"], sfx.pop(96), -6), (T["steady2"] + 0.2, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["leo"], sfx.pop(103), -4),
               (T["n500"], sfx.pop(104), -3), (T["y2000"] - 0.3, sfx.whoosh(0.5, True, 105), -8), (T["y2000"], sfx.pop(106), -3),
               (T["floated"], sfx.hiss(1.2, 107), -14), (T["landed"], sfx.pop(108), -6), (T["modern"] + 0.2, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(109), -2), (T["cong2"], sfx.sparkle(1.4, 18, 111), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 144), -6), (T["nobody"], sfx.pop(145), -6),
               (T["hole6"], sfx.pop(146), -4), (T["hole6"] + 0.1, sfx.hiss(1.2, 147), -14), (T["but"], sfx.chime(), -8)]
        return ev


NAME = "parachute"
EPISODE = Parachute
