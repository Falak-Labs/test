"""Episode 132 - the manhole cover (why covers are round: a round lid is the same width in every direction, so it cannot be
turned and dropped through its own hole, while a square one drops in along the hole's diagonal; a cast-iron lid weighs as
much as a grown man, so a worker rolls it on its edge like a wheel; it sits on a seat ring in the road frame that carries
the load of trucks; raised ribs on top give shoes and tyres a grip on wet iron; most covers are about 60 cm across and some
weigh more than 100 kg).  v2 look, look-3 finish.  A made-up truck and street, no brand marks, no real people.

Sets: top (hook: a round lid on a round hole tilts and spins, its ends always poke over the ledge; break1: a square lid turns,
tips edge-on along the diagonal and drops in; fix1: the square's long diagonal against a rotating diameter; closer, for the
cover), roll (break2: a balance scale, lid against a man, a worker cannot lift it; fix2: the lid tips up and rolls like a
wheel), cut (break3: a thin lid under a truck cracks and jumps out; fix3: the lid thickens, a seat ring takes the load, the
truck passes; reveal: a truck, a lid rolling behind it; tag: a truck and the clunk), grip (break4: a wet smooth lid, a shoe
and a tyre slide; fix4: raised ribs, the water runs away, they hold; cta), tape (stat: a 60 cm tape, a scale reading 100+).
"""
from v2_base import *  # noqa: F401,F403
from tappay import cross  # noqa: E402

IRON = ("#DCE4F0", "#8793A6", "#3A4558")
STEELC = ("#C4D0E2", "#7C8AA2", "#3A465C")
ASP = ("#2D3547", "#1C2231", "#10141F")
ELEC = "#FDE047"
HOT = "#FB923C"
SKYB = "#7DD3FC"
SKIN = "#E8B48A"
YG = 1235          # the ground line in the side views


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


# ---------------------------------------------------------------------------------------------- lids and holes (top-down)
def tread(c, r, a=1.0):
    """Raised criss-cross lines over a square of half-size r around the origin."""
    off = -int(r * 1.45)
    while off <= int(r * 1.45):
        for sg in (1, -1):
            c.drawLine(-r * 1.5, -sg * r * 1.5 + off, r * 1.5, sg * r * 1.5 + off, P("#0F1626", 0.34 * a, stroke=7))
            c.drawLine(-r * 1.5 + 3, -sg * r * 1.5 + off - 3, r * 1.5 + 3, sg * r * 1.5 + off - 3, P("#FFFFFF", 0.3 * a, stroke=2))
        off += 52


def lid_face(c, r, a=1.0, glow=0.0, rot=0.0):
    c.drawCircle(0, 0, r, rad_paint(-r * 0.1, -r * 0.14, r * 1.8, ["#B8C3D6", IRON[1], "#5B677C"], [0.0, 0.6, 1.0], a))   # flat plate, not a ball
    c.save()
    p = skia.Path()
    p.addCircle(0, 0, r)
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.rotate(rot)
    tread(c, r, a)
    c.restore()
    c.drawCircle(0, 0, r * 0.86, P("#0F1626", 0.35 * a, stroke=4))
    c.drawCircle(0, 0, r, P("#FFFFFF", 0.5 * a, stroke=4))
    if glow > 0:
        c.drawCircle(0, 0, r, P(GOOD, 0.9 * glow * a, stroke=10))


def round_lid(c, x, y, r, tilt=0.0, rot=0.0, a=1.0, thick=26.0, glow=0.0, spin=0.0):
    """A round lid seen from above; tilt 0 = flat, 90 = edge-on (a thin bar along the direction rot)."""
    if a <= 0:
        return
    cs = max(math.cos(math.radians(tilt)), 0.04)
    sn = math.sin(math.radians(tilt))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if sn > 0.02:
        c.save()
        c.translate(0, thick * sn)
        c.scale(1, cs)
        c.drawCircle(0, 0, r, P(IRON[2], a))
        c.restore()
    c.scale(1, cs)
    lid_face(c, r, a, glow, spin)
    c.restore()


def square_lid(c, x, y, side, tilt=0.0, rot=0.0, a=1.0, thick=26.0):
    if a <= 0:
        return
    cs = max(math.cos(math.radians(tilt)), 0.04)
    sn = math.sin(math.radians(tilt))
    h = side / 2
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if sn > 0.02:
        c.save()
        c.translate(0, thick * sn)
        c.scale(1, cs)
        c.drawRRect(rr(-h, -h, side, side, 16), P(IRON[2], a))
        c.restore()
    c.scale(1, cs)
    c.drawRRect(rr(-h, -h, side, side, 16), lin_paint(-h, -h, h, h, [IRON[0], IRON[1], IRON[2]], [0.0, 0.55, 1.0], a))
    c.save()
    c.clipRRect(rr(-h, -h, side, side, 16), skia.ClipOp.kIntersect, True)
    tread(c, h, a)
    c.restore()
    c.drawRRect(rr(-h + 20, -h + 20, side - 40, side - 40, 10), P("#0F1626", 0.35 * a, stroke=4))
    c.drawRRect(rr(-h, -h, side, side, 16), P("#FFFFFF", 0.5 * a, stroke=4))
    c.restore()


def round_hole(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r + 36, lin_paint(x - r - 36, y - r - 36, x + r + 36, y + r + 36, [STEELC[0], STEELC[1], STEELC[2]], a=a))
    c.drawCircle(x, y, r + 36, P("#FFFFFF", 0.35 * a, stroke=3))
    c.drawCircle(x, y, r, rad_paint(x, y, r, [("#000000", a), ("#0A1224", a)], [0.0, 1.0]))
    c.drawCircle(x, y, r, P("#000000", 0.6 * a, stroke=6))


def square_hole(c, x, y, side, a=1.0):
    h = side / 2 + 36
    c.drawRRect(rr(x - h, y - h, 2 * h, 2 * h, 20), lin_paint(x - h, y - h, x + h, y + h, [STEELC[0], STEELC[1], STEELC[2]], a=a))
    c.drawRRect(rr(x - h, y - h, 2 * h, 2 * h, 20), P("#FFFFFF", 0.35 * a, stroke=3))
    c.drawRect(R(x - side / 2, y - side / 2, side, side), rad_paint(x, y, side * 0.7, [("#000000", a), ("#0A1224", a)], [0.0, 1.0]))
    c.drawRect(R(x - side / 2, y - side / 2, side, side), P("#000000", 0.6 * a, stroke=6))


def slab(c, x0, x1, ytop, thick, a=1.0, sag=0.0, crack=0.0, shine=True, col=IRON):
    """A lid seen from the side (a slab), top surface at ytop; sag bends the middle down by that many pixels."""
    xc, hw = (x0 + x1) / 2, (x1 - x0) / 2
    top, bot = [], []
    n = 16
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        dy = sag * (1 - ((x - xc) / hw) ** 2)
        top.append((x, ytop + dy))
        bot.append((x, ytop + thick + dy))
    pts = top + bot[::-1]
    c.drawPath(path_of(pts), lin_paint(0, ytop, 0, ytop + thick + sag, [col[0], col[1], col[2]], a=a))
    c.drawPath(path_of(pts), P("#FFFFFF", 0.45 * a, stroke=3))
    if shine:
        c.drawLine(x0 + 18, ytop + 5 + sag * 0.2, x1 - 18, ytop + 5 + sag * 0.2, P("#FFFFFF", 0.35 * a, stroke=2))
    if crack > 0:
        zz = [(xc - 6, ytop + sag), (xc + 14, ytop + thick * 0.35 + sag), (xc - 10, ytop + thick * 0.65 + sag), (xc + 6, ytop + thick + sag)]
        k = max(2, int(1 + crack * (len(zz) - 1)))
        c.drawPath(path_of(zz[:k], close=False), P("#0B1220", a, stroke=6))
        c.drawPath(path_of(zz[:k], close=False), P(WARN, 0.9 * a, stroke=2.5))


def truck(c, x, y, a=1.0, rot=0.0):
    """A made-up truck facing right, x = middle, y = the road surface."""
    c.save()
    c.translate(x, y)
    c.drawRRect(rr(-300, -300, 420, 230, 14), lin_paint(0, -300, 0, -70, ["#F1F5F9", "#CBD5E1", "#94A3B8"], a=a))
    c.drawRRect(rr(-300, -300, 420, 230, 14), P("#FFFFFF", 0.5 * a, stroke=3))
    for i in range(3):
        c.drawLine(-250 + i * 130, -280, -250 + i * 130, -90, P("#64748B", 0.35 * a, stroke=3))
    c.drawRRect(rr(120, -232, 188, 162, 28), lin_paint(0, -232, 0, -70, ["#FDBA74", "#F97316", "#C2410C"], a=a))
    c.drawRRect(rr(120, -232, 188, 162, 28), P("#FFFFFF", 0.4 * a, stroke=3))
    c.drawRRect(rr(196, -208, 92, 74, 16), lin_paint(0, -208, 0, -134, ["#E0F2FE", "#7DD3FC"], a=a))
    c.drawRRect(rr(-310, -78, 628, 30, 8), P("#1E293B", a))
    c.drawCircle(300, -90, 12, P("#FDE047", a))
    for wx in (-210, -110, 200):
        c.save()
        c.translate(wx, -62)
        c.rotate(rot + wx)
        c.drawCircle(0, 0, 62, P("#0B0E16", a))
        c.drawCircle(0, 0, 62, P("#3B4458", a, stroke=7))
        c.drawCircle(0, 0, 28, P("#94A3B8", a))
        for k in range(5):
            th = math.radians(k * 72)
            c.drawLine(0, 0, 26 * math.cos(th), 26 * math.sin(th), P("#334155", a, stroke=5))
        c.restore()
    c.restore()


def tire(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, P("#0B0E16", a))
    c.drawCircle(x, y, r, P("#3B4458", a, stroke=r * 0.1))
    c.drawCircle(x, y, r * 0.55, P("#94A3B8", a))
    c.drawCircle(x, y, r * 0.55, P("#64748B", a, stroke=r * 0.07))
    for k in range(5):
        th = math.radians(k * 72 + 20)
        c.drawLine(x, y, x + r * 0.5 * math.cos(th), y + r * 0.5 * math.sin(th), P("#334155", a, stroke=r * 0.06))
    c.drawCircle(x, y, r * 0.1, P("#0B0E16", a))


def shoe(c, x, y, s, rot=0.0, a=1.0):
    """A boot seen from the side facing right, sole bottom middle at (x, y)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    body = path_of([(-150, -20), (-150, -230), (-60, -250), (-20, -170), (60, -120), (170, -90), (190, -20)])
    c.drawPath(body, lin_paint(0, -250, 0, -20, ["#FDBA74", "#EA7A1C", "#9A4A0C"], a=a))
    c.drawPath(body, P("#FFFFFF", 0.4 * a, stroke=4))
    c.drawRRect(rr(-160, -30, 360, 32, 14), P("#1E293B", a))
    for i in range(4):
        c.drawLine(-100 + i * 80, -26, -84 + i * 80, -26, P("#64748B", a, stroke=4))
    c.restore()


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=18.0):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - math.cos(ang) * w * 1.7, y1 - math.sin(ang) * w * 1.7
    c.drawLine(x0, y0, hx, hy, P(col, a, stroke=w))
    nx, ny = -math.sin(ang), math.cos(ang)
    c.drawPath(path_of([(x1, y1), (hx + nx * w * 1.5, hy + ny * w * 1.5), (hx - nx * w * 1.5, hy - ny * w * 1.5)]), P(col, a))


def balance(c, x, y, beta, t, lid_a=1.0, man_a=1.0, a=1.0):
    """A balance scale: post at (x, y..y+470), the beam pivots at (x, y); a lid in the left pan, a man in the right one."""
    c.drawRRect(rr(x - 110, y + 450, 220, 36, 12), lin_paint(0, y + 450, 0, y + 486, [STEELC[1], STEELC[2]], a=a))
    c.drawRRect(rr(x - 18, y, 36, 470, 8), lin_paint(x - 18, 0, x + 18, 0, [STEELC[1], STEELC[0], STEELC[2]], [0.0, 0.4, 1.0], a))
    c.save()
    c.translate(x, y)
    c.rotate(beta)
    c.drawRRect(rr(-330, -12, 660, 24, 12), lin_paint(0, -12, 0, 12, [STEELC[0], STEELC[2]], a=a))
    c.restore()
    c.drawCircle(x, y, 26, P("#E2E8F0", a))
    ends = []
    for sg in (-1, 1):
        ex = x + sg * 330 * math.cos(math.radians(beta))
        ey = y + sg * 330 * math.sin(math.radians(beta))
        c.drawLine(ex, ey, ex - 70, ey + 170, P("#CBD5E1", a, stroke=4))
        c.drawLine(ex, ey, ex + 70, ey + 170, P("#CBD5E1", a, stroke=4))
        c.drawRRect(rr(ex - 110, ey + 168, 220, 26, 12), lin_paint(0, ey + 168, 0, ey + 194, [STEELC[0], STEELC[2]], a=a))
        ends.append((ex, ey + 168))
    (lx, ly), (rx, ry) = ends
    slab(c, lx - 100, lx + 100, ly - 44, 44, a=lid_a * a, col=("#AEBBD0", "#66748A", "#2A3342"))
    person(c, rx, ry, 270, "#3B82F6", t, pose="stand", face=-1, hat="none", a=man_a * a)


class Manhole(EpisodeV2):
    BUILD_NO = 132
    LOOK = 3
    FIRST_SET = "top"
    CLEAR = "#070B16"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "MANHOLE COVER", "ar_sa": "غطاء المنهول"}
    EMPH = {"en": ["ROUND", "NEVER", "FALL", "SQUARE", "DIAGONAL", "CIRCLE", "SAME", "WIDTH", "IRON", "WEIGH", "MAN", "WORKER",
                   "ROLLS", "WHEEL", "STRAIGHT", "TRUCKS", "CRACKING", "JUMPING", "THICK", "RING", "CARRIES", "WET",
                   "SLIPPERY", "RAISED", "GRIP", "WATER", "FOLLOW", "PARACHUTE", "SIXTY", "HUNDRED", "CONGRATS", "YOURSELF",
                   "CLUNKS"],
            "ar_sa": ["المدور", "عمره", "يسقط", "المربع", "قطره", "الدائرة", "والدائرة", "عرضها", "الحديد", "يوزن", "شخص", "عامل",
                      "يدحرجه", "العجلة", "والشاحنات", "ينكسر", "يطلع", "سميك", "حلقة", "تشيل", "يتبلل", "يزلق", "بارزة",
                      "تمسكها", "الموية", "تابعنا", "باراشوت", "ستين", "مية", "مبروك", "بنفسك", "صوت"]}
    KEYS = {"ar_sa": {
        ("hook", "ROUND"): "غطاء", ("hook", "NEVER"): "عمره", ("hook", "FALL"): "يسقط", ("hook", "HOLE"): "فتحته",
        ("break1", "SQUARE"): "المربع", ("break1", "CAN"): "يسقط", ("break1", "WHY"): "ليش", ("break1", "CIRCLE"): "الدائرة",
        ("break1", "SAFE"): "منة",
        ("fix1", "SQUARE"): "المربع", ("fix1", "DROPS"): "ينزل", ("fix1", "DIAGONAL"): "قطره", ("fix1", "CIRCLE"): "والدائرة",
        ("fix1", "SAME"): "واحد", ("fix1", "WAY"): "جهة", ("fix1", "NEVER"): "تنزل",
        ("break2", "IRON"): "الحديد", ("break2", "WEIGH"): "يوزن", ("break2", "MAN"): "شخص", ("break2", "WORKER"): "عامل",
        ("break2", "MOVE"): "يحركه",
        ("fix2", "ROLLS"): "يدحرجه", ("fix2", "EDGE"): "حافته", ("fix2", "WHEEL"): "العجلة", ("fix2", "CIRCLE"): "الدائرة",
        ("fix2", "STRAIGHT"): "تتدحرج",
        ("break3", "TRUCKS"): "والشاحنات", ("break3", "DAY"): "اليوم", ("break3", "CRACKING"): "ينكسر", ("break3", "JUMPING"): "يطلع",
        ("fix3", "THICK"): "سميك", ("fix3", "RING"): "حلقة", ("fix3", "CARRIES"): "تشيل", ("fix3", "WEIGHT"): "الوزن",
        ("fix3", "STAYS"): "يثبت",
        ("break4", "WET"): "يتبلل", ("break4", "SLIPPERY"): "يزلق", ("break4", "SHOES"): "حذية", ("break4", "TIRES"): "طارات",
        ("fix4", "RAISED"): "بارزة", ("fix4", "GRIP"): "تمسكها", ("fix4", "WATER"): "الموية", ("fix4", "RUNS"): "تمشي",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "PARACHUTE"): "باراشوت",
        ("reveal", "HEAVY"): "ثقيل", ("reveal", "RING"): "حلقة", ("reveal", "TRUCKS"): "الشاحنات", ("reveal", "ROLLS"): "ويتدحرج",
        ("reveal", "WHEEL"): "العجلة", ("reveal", "FALLS"): "يسقط",
        ("stat", "SIXTY"): "ستين", ("stat", "CENTIMETERS"): "سنتيمتر", ("stat", "HUNDRED"): "مية", ("stat", "KILOS"): "كيلو",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "NEVER"): "أبد", ("tag", "CLUNKS"): "صوت", ("tag", "TRUCK"): "شاحنة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a parachute"),
                   "stat": [],
                   "stat2": [("60", "CM WIDE: MOST COVERS"), ("100+", "KG: SOME WEIGH MORE")],
                   "L": {"round": "ROUND LID, ROUND HOLE", "never": "IT CAN NEVER FALL IN",
                         "sq": "A SQUARE ONE CAN FALL IN", "why": "SO WHY IS A CIRCLE SAFE?",
                         "diag": "SQUARE: THE LONG DIAGONAL", "same": "CIRCLE: SAME WIDTH EVERY WAY",
                         "never2": "SO IT NEVER CAN",
                         "iron": "AN IRON LID", "weigh": "AS HEAVY AS A GROWN MAN", "move": "HOW CAN ONE WORKER MOVE IT?",
                         "rolls": "ROLL IT ON ITS EDGE", "wheel": "A CIRCLE ROLLS STRAIGHT",
                         "trucks": "TRUCKS DRIVE OVER IT ALL DAY", "crack": "WHAT STOPS IT CRACKING?",
                         "thick": "THICK CAST IRON", "ring": "ON A RING THAT CARRIES THE WEIGHT", "stays": "SO IT STAYS PUT",
                         "wet": "WET IRON IS SLIPPERY", "slip": "WHAT GRIPS SHOES AND TIRES?",
                         "raised": "RAISED LINES ON TOP", "water": "THE WATER RUNS AWAY BETWEEN THEM",
                         "r1": "HEAVY AND ROUND, ON A RING", "r2": "CARRIES TRUCKS, ROLLS LIKE A WHEEL",
                         "name": "MANHOLE COVER", "clunk": "IT STILL CLUNKS", "nofall": "BUT IT NEVER FALLS IN"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: باراشوت"),
                      "stat": [],
                      "stat2": [("60", "سنتيمتر: عرض أغلب الأغطية"), ("100+", "كيلو: وبعضها أثقل")],
                      "L": {"round": "غطاء مدور، فتحة مدورة", "never": "عمره ما يسقط",
                            "sq": "المربع يسقط", "why": "ليش الدائرة آمنة؟",
                            "diag": "المربع: القطر الطويل", "same": "الدائرة: عرضها واحد كل جهة",
                            "never2": "فما تنزل أبداً",
                            "iron": "غطاء حديد", "weigh": "يوزن مثل شخص بالغ", "move": "كيف يحركه عامل؟",
                            "rolls": "يدحرجه على حافته", "wheel": "الدائرة تتدحرج بسهولة",
                            "trucks": "الشاحنات تمر عليه طول اليوم", "crack": "وش يمنعه ينكسر؟",
                            "thick": "حديد سميك", "ring": "على حلقة تشيل الوزن", "stays": "عشان كذا يثبت",
                            "wet": "الحديد المبلول يزلق", "slip": "وش يمسك الأحذية والإطارات؟",
                            "raised": "خطوط بارزة على السطح", "water": "الموية تمشي بين الخطوط",
                            "r1": "ثقيل ومدور على حلقة", "r2": "يتحمل الشاحنات ويتدحرج",
                            "name": "غطاء المنهول", "clunk": "بس يسوي صوت", "nofall": "وما يسقط أبداً"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "round": ("hook", "ROUND", 0.2), "never": ("hook", "NEVER", 0.6), "fall": ("hook", "FALL", 0.75),
            "hole": ("hook", "HOLE", 0.95),
            "square": ("break1", "SQUARE", 0.2), "can": ("break1", "CAN", 0.4), "why": ("break1", "WHY", 0.62),
            "circle": ("break1", "CIRCLE", 0.82), "safe": ("break1", "SAFE", 0.95),
            "square2": ("fix1", "SQUARE", 0.1), "drops": ("fix1", "DROPS", 0.2), "diag": ("fix1", "DIAGONAL", 0.42),
            "circle2": ("fix1", "CIRCLE", 0.55), "same": ("fix1", "SAME", 0.65), "way": ("fix1", "WAY", 0.82),
            "never2": ("fix1", "NEVER", 0.93),
            "iron": ("break2", "IRON", 0.1), "weigh": ("break2", "WEIGH", 0.3), "man": ("break2", "MAN", 0.5),
            "w1": ("break2", "WORKER", 0.7), "w2": ("break2", "MOVE", 0.9),
            "rolls": ("fix2", "ROLLS", 0.2), "edge": ("fix2", "EDGE", 0.4), "wheel": ("fix2", "WHEEL", 0.6),
            "circle3": ("fix2", "CIRCLE", 0.75), "straight": ("fix2", "STRAIGHT", 0.92),
            "trucks": ("break3", "TRUCKS", 0.1), "day": ("break3", "DAY", 0.4), "crack": ("break3", "CRACKING", 0.75),
            "jump": ("break3", "JUMPING", 0.92),
            "thick": ("fix3", "THICK", 0.2), "ring": ("fix3", "RING", 0.6), "carries": ("fix3", "CARRIES", 0.72),
            "weight": ("fix3", "WEIGHT", 0.82), "stays": ("fix3", "STAYS", 0.95),
            "wet": ("break4", "WET", 0.1), "slip": ("break4", "SLIPPERY", 0.35), "shoes": ("break4", "SHOES", 0.65),
            "tires": ("break4", "TIRES", 0.75),
            "raised": ("fix4", "RAISED", 0.1), "grip": ("fix4", "GRIP", 0.4), "water": ("fix4", "WATER", 0.62),
            "runs": ("fix4", "RUNS", 0.72),
            "follow": ("cta", "FOLLOW", 0.1), "para": ("cta", "PARACHUTE", 0.85),
            "heavy5": ("reveal", "HEAVY", 0.1), "ring5": ("reveal", "RING", 0.4), "trucks5": ("reveal", "TRUCKS", 0.65),
            "rolls5": ("reveal", "ROLLS", 0.78), "wheel5": ("reveal", "WHEEL", 0.85), "falls": ("reveal", "FALLS", 0.93),
            "sixty": ("stat", "SIXTY", 0.3), "cm": ("stat", "CENTIMETERS", 0.4), "hundred": ("stat", "HUNDRED", 0.85),
            "kilos": ("stat", "KILOS", 0.95),
            "cong2": ("closer", "CONGRATS", 0.16),
            "never3": ("tag", "NEVER", 0.15), "clunk": ("tag", "CLUNKS", 0.62), "truck": ("tag", "TRUCK", 0.85)})
        T["fall"] = max(T["fall"], T["never"] + 0.5)
        T["hole"] = max(T["hole"], T["fall"] + 0.4)
        T["can"] = max(T["can"], s("break1") + 1.15)
        T["why"] = max(T["why"], T["can"] + 0.5)
        T["circle"] = max(T["circle"], T["why"] + 0.3)
        T["diag"] = max(T["diag"], T["square2"] + 0.5)
        T["circle2"] = max(T["circle2"], T["diag"] + 0.9)
        T["same"] = max(T["same"], T["circle2"] + 0.3)
        T["never2"] = max(T["never2"], T["same"] + 0.8)
        T["weigh"] = max(T["weigh"], T["iron"] + 0.5)
        T["man"] = max(T["man"], T["weigh"] + 0.5)
        T["wk0"] = min(T["w1"], T["w2"])                         # the worker walks in, then strains
        T["wk1"] = max(max(T["w1"], T["w2"]), T["wk0"] + 0.6)
        T["scale_out"] = max(T["man"] + 0.45, min(T["man"] + 0.9, T["wk0"] - 0.2))
        T["edge"] = max(T["edge"], T["rolls"] + 0.4)
        T["wheel"] = max(T["wheel"], T["edge"] + 0.4)
        T["straight"] = max(T["straight"], T["wheel"] + 0.5)
        T["jump"] = max(T["jump"], T["crack"] + 0.45)
        T["ring"] = max(T["ring"], T["thick"] + 0.5)
        T["carries"] = max(T["carries"], T["ring"] + 0.4)
        T["weight"] = max(T["weight"], T["carries"] + 0.3)
        T["stays"] = max(T["stays"], T["weight"] + 0.4)
        T["slip"] = max(T["slip"], T["wet"] + 0.4)
        T["tires"] = max(T["tires"], T["slip"] + 0.5)
        T["grip"] = max(T["grip"], T["raised"] + 0.5)
        T["water"] = max(T["water"], T["grip"] + 0.3)
        T["runs"] = max(T["runs"], T["water"] + 0.3)
        T["ring5"] = max(T["ring5"], T["heavy5"] + 0.4)
        T["trucks5"] = max(T["trucks5"], T["ring5"] + 0.4)
        T["rolls5"] = max(T["rolls5"], T["trucks5"] + 0.4)
        T["falls"] = max(T["falls"], T["rolls5"] + 0.6)
        T["cm"] = max(T["cm"], T["sixty"] + 0.4)
        T["hundred"] = max(T["hundred"], T["cm"] + 0.5)
        T["kilos"] = max(T["kilos"], T["hundred"] + 0.3)
        T["clunk"] = max(T["clunk"], T["never3"] + 0.8)
        T["truck"] = max(T["truck"], T["clunk"] + 0.3)
        # the truck: a wheel hits the lid three times (front, then the two rear wheels); speed in pixels per second
        self.V = 380.0
        tf3 = T["crack"] - 0.8
        v3 = min(520.0, max(240.0, 760.0 / max(0.5, tf3 - (T["trucks"] - 0.1))))
        # key -> (time the front wheel hits the lid, truck speed in px/s); the rear wheels follow 310 and 410 px later
        self.hits = {"break3": (tf3, v3), "fix3": (T["weight"] - 0.3, self.V), "reveal": (T["trucks5"] - 0.1, 520.0),
                     "tag": (T["truck"], self.V)}
        self.cut(s("break2") - 0.12, "roll", 1)
        self.cut(s("break3") - 0.12, "cut", -1)
        self.cut(s("break4") - 0.12, "grip", 1)
        self.cut(s("reveal") - 0.12, "cut", -1)
        self.cut(s("stat") - 0.12, "tape", 1)
        self.cut(s("closer") - 0.12, "top", -1)
        self.cut(s("tag") - 0.2, "cut", 1)
        self.spans = [(T["can"], T["never2"]), (T["wk1"], T["straight"]), (T["crack"], T["stays"]), (T["wet"], T["runs"])]
        self.shakes = [(T["can"] + 0.6, 0.35, 8), (T["wk1"], 0.3, 5), (T["crack"] + 0.1, 0.3, 6), (T["jump"], 0.35, 8),
                       (T["slip"], 0.3, 5), (s("closer") + 0.2, 0.3, 5)]
        self.shakes += [(tt + 0.1, 0.25, 5) for tt in self.wheel_times("tag")]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#121C36", "#070B16"])

    # ------------------------------------------------------------------ shared pieces
    def floor(self, c, top="#1B2740"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def backdrop(self, c, t, cols, glow=("#4C6FFF", 0.3), gxy=(540, 650)):
        vrect(c, 0, 0, W, 1260, cols, [0.0, 0.6, 1.0])
        add_glow(c, gxy[0], gxy[1], 620, glow[0], glow[1])
        for i in range(13):
            for j in range(15):
                x = (i * 96 + t * 6) % (W + 96) - 48
                c.drawCircle(x, 60 + j * 84, 2.5, P("#FFFFFF", 0.07))

    def wheel_times(self, key):
        """When the front wheel and the two rear wheels hit the lid for that truck pass."""
        tf, v = self.hits[key]
        return [tf, tf + 310.0 / v, tf + 410.0 / v]

    def dip(self, t, key, stiff=1.0):
        """How far the wheels press on the lid (0..1) at time t."""
        d = 0.0
        for tw_ in self.wheel_times(key):
            d += max(0.0, 1 - abs(t - tw_) / 0.3) ** 1.5
        return min(1.0, d) * stiff

    def truck_pos(self, t, key):
        """x of the truck's middle: its front wheel is over the lid centre (x = 540) when t = the hit time."""
        tf, v = self.hits[key]
        return 340.0 + v * (t - tf)

    # ------------------------------------------------------------------ set: top (hook, break1, fix1, closer)
    def draw_top(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.backdrop(c, t, ["#10172B", "#1C2744", "#2B3A63"], glow=("#6C8BFF", 0.22), gxy=(540, 880))
        for yy in range(420, 1250, 130):                                         # lane lines on the road
            c.drawRRect(rr(96, yy, 14, 70, 6), P("#FFFFFF", 0.25))
            c.drawRRect(rr(970, yy, 14, 70, 6), P("#FFFFFF", 0.25))
        CX, CY = 540, 880
        if ph == "hook":
            round_hole(c, CX, CY, 170)
            ent = e_back(prog(t, 0.5, 1.0))
            u0, u1 = T["never"] - 0.1, T["hole"] + 0.7
            tilt = 80 * e_io(prog(t, u0, u0 + 0.8)) * (1 - e_io(prog(t, T["hole"] + 0.1, T["hole"] + 0.7)))
            rot = 20 + 150 * e_io(prog(t, u0, u1))
            dipv = 0.05 * bump(t, T["fall"] - 0.1, T["fall"] + 0.5)
            r = 190 * (0.6 + 0.4 * ent) * (1 - dipv)
            round_lid(c, CX, CY, r, tilt=tilt, rot=rot, a=min(1.0, ent * 2), spin=rot, glow=bump(t, T["hole"] - 0.05, T["hole"] + 1.0) * 0.8)
            if tilt > 20:                                                        # the ends poke over the ledge
                kk = clamp((tilt - 20) / 40.0)
                for sg in (-1, 1):
                    ex, ey = CX + sg * 190 * math.cos(math.radians(rot)), CY + sg * 190 * math.sin(math.radians(rot))
                    add_glow(c, ex, ey, 70, WARN, 0.8 * kk)
                    c.drawCircle(ex, ey, 14, P(WARN, kk))
                    c.drawCircle(ex, ey, 14, P("#FFFFFF", kk, stroke=4))
        elif ph == "break1":
            square_hole(c, CX, CY, 300)
            u_sw = e_back(prog(t, s("break1") - 0.05, s("break1") + 0.35))
            r0 = max(s("break1") + 0.15, T["can"] - 1.15)
            rot = 45 * e_io(prog(t, r0, r0 + 0.55))
            tilt = 87 * e_io(prog(t, r0 + 0.55, r0 + 1.1))
            fall = e_in(prog(t, r0 + 1.1, r0 + 1.55))
            if fall < 1.0:
                c.save()
                if fall > 0:                                                     # it drops into the hole: smaller, darker
                    p = path_of([(CX - 150, CY - 150), (CX + 150, CY - 150), (CX + 150, CY + 150), (CX - 150, CY + 150)])
                    c.clipPath(p, skia.ClipOp.kIntersect, True)
                sc_ = 1 - 0.5 * fall
                c.translate(CX, CY)
                c.scale(sc_ * u_sw, sc_ * u_sw)
                c.translate(-CX, -CY)
                square_lid(c, CX, CY, 360, tilt=tilt, rot=rot, a=1 - 0.8 * fall)
                c.restore()
            if tilt > 30 and fall < 0.1:                                         # the long diagonal of the hole
                c.drawLine(CX - 160, CY - 160, CX + 160, CY + 160, P(ELEC, 0.7 * prog(tilt, 30, 80), stroke=5))
            if fall >= 1.0:
                v2.shock_ring(c, CX, CY, t, r0 + 1.5, dur=0.7, r1=300, col="#FFFFFF", width=26, squash=1.0)
        elif ph == "fix1":
            ks = 0.8
            k1 = e_back(prog(t, T["square2"] - 0.1, T["square2"] + 0.35))
            k2 = e_back(prog(t, T["circle2"] - 0.1, T["circle2"] + 0.35))
            c.save()                                                             # left: the square and its diagonal
            c.translate(265, 920)
            c.scale(ks * k1, ks * k1)
            square_hole(c, 0, 0, 300)
            dg = e_out(prog(t, T["diag"] - 0.1, T["diag"] + 0.6))
            if dg > 0:
                c.drawLine(-150, -150, -150 + 300 * dg, -150 + 300 * dg, P(ELEC, 0.95, stroke=9))
                add_glow(c, -150 + 300 * dg, -150 + 300 * dg, 60, ELEC, 0.7)
            ins = e_io(prog(t, T["diag"] + 0.5, T["diag"] + 1.1))
            if ins > 0:                                                          # the lid on its edge fits along it
                c.save()
                c.rotate(45)
                c.translate(-260 * (1 - ins), 0)
                c.drawRRect(rr(-180, -11, 360, 22, 10), lin_paint(0, -11, 0, 11, [IRON[0], IRON[2]]))
                c.drawRRect(rr(-180, -11, 360, 22, 10), P(GOOD, 0.9 * ins, stroke=5))
                c.restore()
            c.restore()
            c.save()                                                             # right: the circle, same width every way
            c.translate(800, 920)
            c.scale(ks * k2, ks * k2)
            round_hole(c, 0, 0, 170)
            ang = (t - T["circle2"]) * 70
            sc3 = prog(t, T["circle2"] + 0.2, T["same"])
            for sg in (-1, 1):
                ex, ey = sg * 190 * math.cos(math.radians(ang)), sg * 190 * math.sin(math.radians(ang))
                add_glow(c, ex, ey, 70, WARN, 0.7 * sc3)
            c.save()
            c.rotate(ang)
            c.drawRRect(rr(-190, -11, 380, 22, 10), lin_paint(0, -11, 0, 11, [IRON[0], IRON[2]]))
            c.drawRRect(rr(-190, -11, 380, 22, 10), P(SKYB, 0.9, stroke=5))
            c.drawCircle(-190, 0, 15, P(WARN, sc3))
            c.drawCircle(190, 0, 15, P(WARN, sc3))
            c.restore()
            c.restore()
            nk = prog(t, T["never2"] - 0.1, T["never2"] + 0.5)
            if nk > 0:
                cross(c, 800, 920, 150, nk, 0.9)
        else:                                                                    # closer: the finished lid
            round_hole(c, CX, CY, 170)
            k = e_back(prog(t, s("closer") - 0.1, s("closer") + 0.5))
            round_lid(c, CX, CY, 190 * (0.9 + 0.1 * k), a=1.0, glow=0.6 + 0.3 * math.sin(t * 3))
            add_glow(c, CX, CY, 330, GOOD, 0.14)
        self.floor(c, "#2B3A63")

    def ui_top(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "round", T["round"] - 0.1, T["never"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "never", T["never"] - 0.1, s("break1") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["hole"] + 0.3, s("break1") - 0.15, x=930, y=620)
        elif ph == "break1":
            self.red(T["can"] + 0.6)
            self.chip(540, 340, "sq", s("break1") + 0.1, T["why"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "why", T["why"] - 0.1, s("fix1") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["can"] + 0.6, s("fix1") - 0.2, x=930, y=620)
        elif ph == "fix1":
            self.chip(540, 340, "diag", T["square2"] - 0.1, T["circle2"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "same", T["circle2"] - 0.1, T["never2"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "never2", T["never2"] - 0.1, s("break2") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["never2"] + 0.3, s("break2") - 0.15, x=930, y=620)
        else:
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=ELEC, size=56)

    # ------------------------------------------------------------------ set: roll (break2, fix2)
    def draw_roll(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.backdrop(c, t, ["#0F1B33", "#1B2E57", "#2B4580"], glow=("#60A5FA", 0.22), gxy=(540, 820))
        r, th = 150.0, 44.0
        if ph == "break2":
            lid_k = e_back(prog(t, T["iron"] - 0.2, T["iron"] + 0.3))
            so = e_in(prog(t, T["scale_out"], T["scale_out"] + 0.5))
            sk = e_back(prog(t, T["weigh"] - 0.3, T["weigh"] + 0.3))
            strain = prog(t, T["wk1"], T["wk1"] + 0.3)
            jx = 3.0 * math.sin(t * 50) * strain
            if lid_k > 0.02 and (sk < 0.05 or so > 0.6):
                slab(c, 390 + jx * 0.4, 690 + jx * 0.4, YG - th, th, a=min(1.0, lid_k))
            if sk > 0.02 and so < 1.0:
                c.save()
                c.translate(0, 700 * so)
                c.translate(540, 760)
                c.scale(sk, sk)
                c.translate(-540, -760)
                beta = -14 * (1 - e_out(prog(t, T["man"] + 0.05, T["man"] + 0.8)))
                balance(c, 540, 700, beta, t, lid_a=1.0, man_a=e_back(prog(t, T["man"] - 0.3, T["man"] + 0.15)))
                c.restore()
            wk = e_out(prog(t, T["wk0"] - 0.2, T["wk0"] + 0.5))
            if wk > 0:
                person(c, lerp(1300, 830, wk) + jx, YG, 420, "#F59E0B", t, pose="duck" if strain > 0.5 else "walk",
                       face=-1, hat="hard", band=True)
                if strain > 0.5:
                    for i in range(3):
                        u = ((t - T["wk1"]) * 1.4 + i * 0.33) % 1.0
                        c.drawCircle(810 + i * 16, YG - 290 - 70 * u, 6, P("#9AD7FF", 1 - u))
                    ak = e_out(prog(t, T["wk1"], T["wk1"] + 0.4))
                    arrow(c, 540, YG - 90, 540, YG - 90 - 170 * ak, WARN, ak, 18)
        else:                                                                    # fix2: tip it up and roll it
            ph1 = e_io(prog(t, T["rolls"] - 0.1, T["rolls"] + 0.7))
            phi = 90.0 * ph1
            xs = 450.0
            rl = e_io(prog(t, T["edge"], T["straight"] + 0.8))
            x = xs + 420 * rl
            sn, cs_ = math.sin(math.radians(phi)), math.cos(math.radians(phi))
            if phi < 12:
                slab(c, x - r, x + r, YG - th, th)
            elif phi < 89.5:
                cyc = YG - (r * sn + th * 0.5 * cs_)
                c.save()
                c.translate(x, cyc + th * cs_ * 0.8)
                c.scale(1, sn)
                c.drawCircle(0, 0, r, P(IRON[2]))
                c.restore()
                c.save()
                c.translate(x, cyc)
                c.scale(1, sn)
                lid_face(c, r, 1.0, 0.0, 0.0)
                c.restore()
            else:
                c.save()
                c.translate(x, YG - r)
                lid_face(c, r, 1.0, 0.0, (x - xs) / r * 57.3)
                c.restore()
            if 0.02 < rl < 0.98:
                for i in range(4):
                    u = (t * 2.4 + i * 0.25) % 1.0
                    c.drawLine(x - r - 30 - 90 * u, YG - 60 - i * 55, x - r - 80 - 90 * u, YG - 60 - i * 55, P("#FFFFFF", 0.45 * (1 - u), stroke=5))
            wx = (x - r - 190) if ph1 > 0.5 else (xs - r - 210)
            person(c, wx, YG, 420, "#F59E0B", t, pose="walk" if 0.02 < rl < 0.98 else "carry", face=1, hat="hard", band=True)
            sl = prog(t, T["straight"] - 0.3, T["straight"] + 0.4)
            if sl > 0:                                                           # the centre of a circle moves in a straight line
                c.drawLine(xs, YG - r, xs + (x - xs + 150) * sl, YG - r, P(GOOD, 0.8 * sl, stroke=5))
                c.drawCircle(xs, YG - r, 9, P(GOOD, sl))
        self.floor(c, "#2B4580")

    def ui_roll(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.red(T["wk1"])
            self.chip(540, 340, "iron", T["iron"] - 0.1, T["weigh"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "weigh", T["weigh"] - 0.1, T["wk0"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "move", T["wk0"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["wk1"], s("fix2") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "rolls", T["rolls"] - 0.1, T["wheel"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "wheel", T["wheel"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["straight"] + 0.3, s("break3") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: cut (break3, fix3, reveal, tag)
    def draw_cut(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        self.backdrop(c, t, ["#0E1530", "#1A2650", "#2A3E78"], glow=("#6C8BFF", 0.2), gxy=(540, 640))
        RY = 760
        for bx in range(-40, W, 150):                                            # a far row of buildings
            bh = 120 + (bx * 7 % 5) * 40
            c.drawRect(R(bx, RY - bh, 120, bh), P("#0C1228", 0.8))
        c.drawRect(R(0, RY, W, 60), lin_paint(0, RY, 0, RY + 60, [ASP[0], ASP[1]]))                        # road
        c.drawRect(R(0, RY + 60, W, 440), lin_paint(0, RY + 60, 0, RY + 500, ["#4A3D36", "#2C241F", "#1A1512"]))      # ground
        for i in range(60):
            c.drawCircle((i * 197) % W, RY + 80 + (i * 61) % 400, 3 + i % 4, P("#000000", 0.18))
        c.drawRect(R(404, RY + 22, 272, 480), lin_paint(404, 0, 676, 0, ["#05070D", "#0C1220", "#05070D"]))   # the shaft
        for i in range(6):
            c.drawLine(470, RY + 90 + i * 70, 610, RY + 90 + i * 70, P("#64748B", 0.6, stroke=6))
        thick = 22.0
        ring = 0.0
        lid_dy, lid_rot, crack, sag = 0.0, 0.0, 0.0, 0.0
        ring_glow = 0.0
        if ph == "break3":
            self.draw_ledge(c, RY + 22, 0.0)
            d = self.dip(t, "break3", 1.0)
            sag = 14 * d + 12 * prog(t, T["crack"], T["crack"] + 0.4)
            crack = prog(t, T["crack"] - 0.05, T["crack"] + 0.3)
            ju = prog(t, T["jump"], T["jump"] + 0.7)
            lid_dy = -170 * math.sin(math.pi * ju) if 0 < ju < 1 else 0.0
            lid_rot = 40 * e_out(ju)
            lid_dx = 330 * e_out(ju)
            tx = self.truck_pos(t, "break3")
            self.draw_lid_side(c, RY, thick, lid_dy, lid_rot, crack, sag, lid_dx)
            truck(c, tx, RY, rot=tx / 62.0)
            if lid_dy < -20:
                add_glow(c, 540, RY - 30, 200, WARN, 0.5)
        elif ph == "fix3":
            kk = e_back(prog(t, T["thick"] - 0.1, T["thick"] + 0.45))
            thick = 22 + 54 * min(1.0, kk)
            ring = e_back(prog(t, T["ring"] - 0.1, T["ring"] + 0.4))
            self.draw_ledge(c, RY + 22 + (thick - 22) , ring)
            tx = self.truck_pos(t, "fix3")
            d = self.dip(t, "fix3", 0.15)
            ring_glow = bump(t, T["ring"] - 0.1, T["ring"] + 1.0)
            self.draw_lid_side(c, RY, thick, 0.0, 0.0, 0.0, 1.5 * d)
            if ph == "fix3" and prog(t, T["carries"] - 0.1, T["carries"] + 0.2) > 0:       # the load goes down through the ring
                for sx in (378, 702):
                    for k in range(4):
                        u = (t * 1.4 + k * 0.25) % 1.0
                        yy = lerp(RY - 20, RY + thick + 160, u)
                        c.drawPath(path_of([(sx, yy + 24), (sx - 18, yy), (sx + 18, yy)]), P(ELEC, 0.9 * (1 - u * 0.6) * clamp(prog(t, T["carries"], T["carries"] + 0.3))))
            truck(c, tx, RY, rot=tx / 62.0)
            if ring_glow > 0:
                for sx in (378, 702):
                    add_glow(c, sx, RY + thick + 40, 110, SKYB, 0.3 * ring_glow)
            if prog(t, T["stays"], T["stays"] + 0.3) > 0:
                add_glow(c, 540, RY - 20, 240, GOOD, 0.35 * prog(t, T["stays"], T["stays"] + 0.3))
        else:                                                                    # reveal, tag: the finished lid
            thick = 76.0
            self.draw_ledge(c, RY + 22 + 54, 1.0)
            self.draw_lid_side(c, RY, thick, 0.0, 0.0, 0.0, 0.0)
            if ph == "reveal":
                tx = self.truck_pos(t, "reveal")
                truck(c, tx, RY, rot=tx / 62.0)
                u = prog(t, T["rolls5"] - 0.1, T["rolls5"] + 2.6)
                if 0 < u < 1:
                    lx = lerp(-100, 1200, u)
                    c.save()
                    c.translate(lx, RY - 84)
                    lid_face(c, 84, 1.0, 0.0, lx / 84.0 * 57.3)
                    c.restore()
                nf = prog(t, T["falls"] - 0.1, T["falls"] + 0.5)
                if nf > 0:
                    add_glow(c, 540, RY - 20, 260, GOOD, 0.4 * nf)
            else:
                tx = self.truck_pos(t, "tag")
                ok = prog(t, T["never3"] - 0.1, T["never3"] + 0.4)
                add_glow(c, 540, RY - 20, 260, GOOD, 0.3 * ok * (1 - prog(t, T["clunk"] - 0.3, T["clunk"])))
                truck(c, tx, RY, rot=tx / 62.0)
                for tw_ in self.wheel_times("tag"):                             # the clunk: sound rings over the lid
                    u = prog(t, tw_, tw_ + 0.6)
                    if 0 < u < 1:
                        c.drawArc(R(540 - 40 - 200 * u, RY - 40 - 200 * u, 80 + 400 * u, 80 + 400 * u), 200, 140, False, P(HOT, 0.85 * (1 - u), stroke=9))
        self.floor(c, "#2A3E78")

    def draw_ledge(self, c, ytop, ring):
        """The two seats the lid rests on. ring 0 = small concrete ledges, 1 = a steel ring in the road frame."""
        for sx in (352, 676):
            c.drawRRect(rr(sx, ytop, 52, 40 + 70 * ring, 8), lin_paint(sx, 0, sx + 52, 0, [(STEELC[1] if ring > 0.05 else "#7B6F66"), (STEELC[0] if ring > 0.05 else "#9A8D83"), (STEELC[2] if ring > 0.05 else "#4A413A")]))
            if ring > 0.05:
                c.drawRRect(rr(sx, ytop, 52, 40 + 70 * ring, 8), P("#FFFFFF", 0.45 * min(1.0, ring), stroke=3))

    def draw_lid_side(self, c, RY, thick, dy, rot, crack, sag, dx=0.0):
        c.save()
        c.translate(540 + dx, RY + dy)
        c.rotate(rot)
        c.translate(-540, -RY)
        slab(c, 392, 688, RY, thick, sag=sag, crack=crack)
        c.restore()

    def ui_cut(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.red(T["crack"] + 0.1)
            self.chip(540, 340, "trucks", T["trucks"] - 0.1, T["crack"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "crack", T["crack"] - 0.1, s("fix3") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["crack"] + 0.1, s("fix3") - 0.2, x=930, y=1060)
        elif ph == "fix3":
            self.chip(540, 340, "thick", T["thick"] - 0.1, T["ring"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "ring", T["ring"] - 0.1, T["stays"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "stays", T["stays"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["stays"] + 0.3, s("break4") - 0.15, x=930, y=1060)
        elif ph == "reveal":
            self.chip(540, 340, "r1", T["heavy5"] - 0.1, T["trucks5"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "r2", T["trucks5"] - 0.1, s("stat") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["falls"] + 0.3, s("stat") - 0.15, x=930, y=1060)
        else:
            self.chip(540, 340, "nofall", T["never3"] - 0.1, T["clunk"] - 0.1, accent=GOOD, size=44)
            self.chip(540, 340, "clunk", T["clunk"] - 0.1, self.duration + 1, accent=WARN, size=44)
            self.badge("check", T["never3"] + 0.3, T["clunk"] - 0.2, x=930, y=1060)
            self.badge("alert", self.hits["tag"][0] + 0.05, self.duration + 1, x=930, y=1060)

    # ------------------------------------------------------------------ set: grip (break4, fix4, cta)
    def draw_grip(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.2
        self.backdrop(c, t, ["#0B1220", "#16233D", "#243759"], glow=("#60A5FA", 0.18), gxy=(540, 700))
        SY = 1040
        if ph == "break4":
            wet = prog(t, T["wet"] - 0.1, T["wet"] + 0.5)
            ridge = 0.0
            raining = wet > 0
        else:
            ridge = e_back(prog(t, T["raised"] - 0.1, T["raised"] + 0.6))
            wet = 1.0 - e_io(prog(t, T["water"] + 0.3, T["runs"] + 1.2))
            raining = t < T["runs"] + 0.4
        c.drawRRect(rr(60, SY, 960, 120, 24), lin_paint(0, SY, 0, SY + 120, [IRON[1], IRON[2], "#1A2130"]))
        c.drawRRect(rr(60, SY, 960, 120, 24), P("#FFFFFF", 0.35, stroke=3))
        nr = 11
        for i in range(nr):                                                      # the raised lines
            rx = 120 + i * 82
            k = clamp(ridge * 1.5 - i * 0.04)
            if k > 0:
                hgt = 34 * k
                c.drawRRect(rr(rx - 26, SY - hgt, 52, hgt + 6, 8), lin_paint(0, SY - hgt, 0, SY, ["#B7C3D6", "#6B7890"]))
                c.drawRRect(rr(rx - 26, SY - hgt, 52, hgt + 6, 8), P("#FFFFFF", 0.35, stroke=2))
        if wet > 0:                                                              # the water on top
            c.drawRRect(rr(60, SY - 22 * wet, 960, 24 * wet, 12), P("#7DD3FC", 0.4 * wet))
            c.drawLine(110, SY - 20 * wet, 960, SY - 20 * wet, P("#FFFFFF", 0.5 * wet, stroke=3))
        if ph != "break4" and ridge > 0.3 and t > T["water"] - 0.2:               # drops run away between the lines
            for i in range(nr - 1):
                gx = 120 + i * 82 + 41
                u = ((t - T["water"]) * 0.9 + i * 0.13) % 1.0
                c.drawCircle(gx + 60 * u, SY - 8 + 40 * u * u, 7 * (1 - u * 0.5),
                             P("#9AD7FF", 0.9 * (1 - u) * clamp(prog(t, T["water"] - 0.2, T["water"] + 0.2))))
        if raining:
            for i in range(60):
                x = (i * 97 + t * 160) % (W + 100) - 50
                y = (t * 1100 + i * 131) % 650 + 380
                c.drawLine(x, y, x - 12, y + 40, P("#BFE6FF", 0.5 * (wet if ph == "break4" else 1.0), stroke=3))
        if ph == "break4":                                                       # the shoe and the tyre slide
            ss = e_out(prog(t, T["slip"] - 0.2, T["slip"] + 0.7))
            shoe(c, 250 + 220 * ss, SY - 2, 0.95, rot=-16 * bump(t, T["slip"] - 0.2, T["slip"] + 0.9) + 6 * ss)
            ts = e_out(prog(t, T["tires"] - 0.1, T["tires"] + 0.8))
            tire(c, 790 + 100 * ts, SY - 112, 112)
            if 0 < ts < 1:
                for i in range(4):
                    c.drawCircle(790 + 100 * ts - 110 - i * 18, SY - 30 - i * 8, 18 + i * 6, P("#FFFFFF", 0.3 * (1 - ts)))
            if 0 < ss < 1:
                c.drawLine(250 + 220 * ss - 150, SY - 20, 250 + 220 * ss - 250, SY - 20, P("#FFFFFF", 0.5 * (1 - ss), stroke=5))
        else:
            shoe(c, 340, SY - 2 - 34 * min(ridge, 1.0), 0.95, rot=0.0)
            tire(c, 760, SY - 112 - 34 * min(ridge, 1.0), 112)
            if prog(t, T["grip"] - 0.1, T["grip"] + 0.4) > 0:
                for gx in (340, 760):
                    add_glow(c, gx, SY - 20, 130, GOOD, 0.45 * bump(t, T["grip"] - 0.1, T["grip"] + 1.2))
        self.floor(c, "#243759")

    def ui_grip(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.red(T["slip"])
            self.chip(540, 340, "wet", T["wet"] - 0.1, T["slip"] + 0.4, accent=SKYB, size=44)
            self.chip(540, 340, "slip", T["slip"] + 0.4, s("fix4") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["slip"], s("fix4") - 0.2, x=930, y=620)
        elif ph == "fix4":
            self.chip(540, 340, "raised", T["raised"] - 0.1, T["water"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "water", T["water"] - 0.1, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["runs"] + 0.3, s("cta") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: tape (stat)
    def draw_tape(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.25
        self.backdrop(c, t, ["#0B1430", "#14295C", "#1C3B7A"], glow=("#38BDF8", 0.22), gxy=(540, 900))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        fl = e_io(prog(t, T["hundred"] - 0.7, T["hundred"] - 0.05))            # the lid flips onto the scale
        CY = lerp(930, 1085, fl)
        if fl < 0.995:
            ry = 190 * (1 - fl)
            c.save()
            c.translate(540, CY)
            c.scale(1, max(1 - fl, 0.05))
            lid_face(c, 190 * k, 1.0, 0.0, 0.0)
            c.restore()
            if fl > 0.02:
                c.save()
                c.translate(0, 0)
                c.restore()
        else:
            slab(c, 350, 730, 1044, 46)
        tp = e_out(prog(t, T["sixty"] - 0.7, T["sixty"] - 0.05)) * (1 - prog(t, T["hundred"] - 0.8, T["hundred"] - 0.5))
        if tp > 0.01:                                                            # the tape measure, 350 px = the lid's width
            x1 = 350 + 380 * tp
            c.drawRRect(rr(300, 910, x1 - 300 + 10, 40, 8), lin_paint(0, 910, 0, 950, ["#FDE68A", "#FACC15", "#CA8A04"]))
            for i in range(0, 20):
                xx = 350 + i * 20
                if xx <= x1:
                    c.drawLine(xx, 910, xx, 910 + (26 if i % 5 == 0 else 14), P("#1F2937", 0.9, stroke=3))
            c.drawRRect(rr(270, 896, 70, 68, 14), lin_paint(0, 896, 0, 964, ["#FDBA74", "#EA580C"]))
            c.drawCircle(x1 + 8, 930, 14, P("#EF4444"))
        sk = e_back(prog(t, T["hundred"] - 0.8, T["hundred"] - 0.3))
        if sk > 0.02:
            c.save()
            c.translate(540, 1170)
            c.scale(sk, sk)
            c.translate(-540, -1170)
            c.drawRRect(rr(220, 1090, 640, 150, 30), lin_paint(0, 1090, 0, 1240, ["#E2E8F0", "#94A3B8", "#475569"]))
            c.drawRRect(rr(220, 1090, 640, 150, 30), P("#FFFFFF", 0.5, stroke=4))
            c.drawRRect(rr(330, 1150, 420, 70, 14), P("#07101F"))
            val = 100.0 * e_out(prog(t, T["hundred"] - 0.1, T["kilos"] + 0.2))
            lab = ("%d+" % int(round(val))) if val >= 99.5 else "%d" % int(round(val))
            text(c, lab, 540, 1204, 56, GOOD if val >= 99.5 else SKYB, "Poppins-Black")
            c.restore()
        self.floor(c, "#1C3B7A")

    def ui_tape(self, c, t, tw):
        T, s = self.T, self.tl.s
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("sixty", "hundred"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3), col)
        self.badge("check", T["kilos"] + 0.3, s("closer") - 0.2, x=930, y=760)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.pop(110), -6), (T["never"], sfx.whoosh(0.5, True, 111), -10),
              (T["fall"], sfx.thud(0.3, 112), -6), (T["hole"], sfx.chime(), -8)]
        r0 = max(s("break1") + 0.15, T["can"] - 1.15)
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 113), -6), (r0, sfx.whoosh(0.4, True, 114), -10),
               (r0 + 1.1, sfx.whoosh(0.3, False, 115), -8), (r0 + 1.5, sfx.clank(180.0, 0.9, 116), -2),
               (r0 + 1.55, sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 117), -6), (T["square2"], sfx.pop(118), -6),
               (T["diag"], sfx.snap(119), -8), (T["diag"] + 1.0, sfx.lock_click(120), -6),
               (T["circle2"], sfx.pop(121), -6), (T["never2"], sfx.buzz(0.25), -12), (T["never2"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 122), -6), (T["iron"], sfx.thud(0.4, 123), -3),
               (T["weigh"], sfx.pop(124), -6), (T["man"], sfx.pop(125), -6), (T["man"] + 0.7, sfx.chime(), -10),
               (T["wk1"], sfx.creak(0.8, 126), -6), (T["wk1"] + 0.3, sfx.womp(), -8)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 127), -6), (T["rolls"], sfx.thud(0.3, 128), -4),
               (T["edge"], sfx.whirr(1.8, 90.0, 140.0, 129), -16), (T["straight"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 130), -6)]
        for i, tw_ in enumerate(self.wheel_times("break3")):
            ev.append((tw_, sfx.thud(0.35, 131 + i), -4))
        ev += [(T["crack"], sfx.snap(135), -2), (T["crack"] + 0.05, sfx.womp(), -8), (T["jump"], sfx.clank(300.0, 0.6, 136), -4)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 137), -6), (T["thick"], sfx.thud(0.5, 138), -2),
               (T["ring"], sfx.clank(260.0, 0.6, 139), -6), (T["carries"], sfx.charge_up(0.6), -12)]
        for i, tw_ in enumerate(self.wheel_times("fix3")):
            ev.append((tw_, sfx.thud(0.25, 140 + i), -10))
        ev += [(T["stays"], sfx.ding(), -8), (T["stays"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 144), -6), (T["wet"], sfx.hiss(1.2, 145), -14),
               (T["slip"], sfx.whoosh(0.4, True, 146), -4), (T["slip"] + 0.3, sfx.womp(), -8),
               (T["tires"], sfx.hiss(0.6, 147), -6)]
        ev += [(s("fix4") - 0.0, sfx.whoosh(0.35, True, 148), -8), (T["raised"], sfx.pop(149), -6),
               (T["grip"], sfx.lock_click(150), -4), (T["water"], sfx.sparkle(0.8, 8, 151), -12),
               (T["runs"] + 0.3, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["heavy5"], sfx.thud(0.3, 95), -6),
               (T["ring5"], sfx.clank(260.0, 0.5, 96), -8)]
        for i, tw_ in enumerate(self.wheel_times("reveal")):
            ev.append((tw_, sfx.thud(0.25, 97 + i), -10))
        ev += [(T["rolls5"], sfx.whirr(2.0, 90.0, 140.0, 101), -16), (T["falls"] + 0.2, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["sixty"] - 0.5, sfx.whoosh(0.4, True, 103), -10),
               (T["sixty"], sfx.pop(104), -3), (T["hundred"] - 0.4, sfx.thud(0.4, 105), -4), (T["hundred"], sfx.pop(106), -3),
               (T["kilos"] + 0.2, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(107), -2), (T["cong2"], sfx.sparkle(1.4, 18, 108), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 109), -6), (T["never3"], sfx.chime(), -8)]
        for i, tw_ in enumerate(self.wheel_times("tag")):
            ev.append((tw_, sfx.clank(200.0, 0.7, 152 + i), -3))
        return ev


NAME = "manhole"
EPISODE = Manhole
