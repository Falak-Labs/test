"""Episode 136 - why the stripes in a toothpaste tube do not mix (toothpaste is thick, a thick paste does not swirl, so the
colors stay put; squeezing only pushes it along - even ketchup and mayonnaise in one squeezed bag do not fully mix; at the
factory a tube is filled with the colors side by side, like slices of pizza; in the 1950s the color sat around a little pipe
in the neck: white paste ran up the pipe and the squeeze pushed color in through holes; a patent was filed in 1955, and a
tube cut open today has one chamber).  v2 look, look-3 finish.  A made-up tube, no brand marks, no faces.

Sets: tube (hook, break1: a striped tube and a lens on the line where red meets white), thick (fix1: thin liquid mixes, thick
paste stays put), squeeze (break2: squeezing should stir; fix2: it only pushes it along, a bag of ketchup and mayo), factory
(break3: how do the colors get in; fix3: filled side by side, pizza slices), pipe (break4: the 1950s; fix4, cta: the cutaway
of the neck), done (reveal, closer: the finished tube and a brush), patent (stat: 1955 and one chamber), bath (tag: the
family argument about squeezing).
"""
from v2_base import *  # noqa: F401,F403

GOLD = "#FDE047"
CYAN = "#38BDF8"
RED = "#F43F5E"
BLUE = "#38BDF8"
WHITE = "#F4F7FB"
METAL = ("#E2E8F0", "#94A3B8", "#475569")
LANES = ((0.27, WHITE), (0.11, RED), (0.24, WHITE), (0.11, BLUE), (0.27, WHITE))
SHELF = 1190                      # the shelf the tube stands on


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


def circle_path(x, y, r):
    p = skia.Path()
    p.addCircle(x, y, r)
    return p


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=14.0):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - math.cos(ang) * w * 1.7, y1 - math.sin(ang) * w * 1.7
    c.drawLine(x0, y0, hx, hy, P(col, a, stroke=w))
    nx, ny = -math.sin(ang), math.cos(ang)
    c.drawPath(path_of([(x1, y1), (hx + nx * w * 1.5, hy + ny * w * 1.5), (hx - nx * w * 1.5, hy - ny * w * 1.5)]), P(col, a))


def tube_outline(cx, by, h, w, sq=0.0):
    """Outline of a toothpaste tube standing on its cap: crimped end at by, the neck at the top.  sq pinches the middle."""
    ytop, yneck = by - h * 0.80, by - h * 0.94
    hw, n = w / 2.0, 18
    left, right = [], []
    for i in range(n + 1):
        u = i / n
        pin = sq * 0.22 * w * math.sin(math.pi * u)
        y = lerp(by, ytop, u)
        left.append((cx - hw + pin, y))
        right.append((cx + hw - pin, y))
    for i in range(1, 9):
        u = i / 8.0
        y = lerp(ytop, yneck, u)
        hk = lerp(hw, w * 0.15, smooth(u))
        left.append((cx - hk, y))
        right.append((cx + hk, y))
    return left + right[::-1], yneck


def tube(c, cx, by, h=640, w=250, a=1.0, sq=0.0, fill=1.0, lanes=True, crimp=True):
    """A made-up tube, cap up; the paste shows through the wall.  fill = how much of the tube from the neck down holds paste."""
    if a <= 0:
        return
    pts, yneck = tube_outline(cx, by, h, w, sq)
    path = path_of(pts)
    c.drawPath(path, P("#000000", 0.35 * a, blur=18))
    c.save()
    c.clipPath(path, doAntiAlias=True)
    c.drawRect(R(cx - w / 2 - 10, yneck, w + 20, by - yneck), P("#0B1830", a))
    if lanes and fill > 0:
        y1 = yneck + (by - yneck) * fill
        x = cx - w / 2
        for fr, col in LANES:
            c.drawRect(R(x, yneck, w * fr + 1, y1 - yneck), P(col, a))
            x += w * fr
    c.drawRect(R(cx - w / 2 - 4, yneck, 30, by - yneck), P("#000000", 0.32 * a, blur=10))
    c.drawRect(R(cx + w / 2 - 26, yneck, 30, by - yneck), P("#000000", 0.32 * a, blur=10))
    c.drawRect(R(cx - w * 0.30, yneck, 14, by - yneck), P("#FFFFFF", 0.30 * a, blur=5))
    c.restore()
    c.drawPath(path, P("#FFFFFF", 0.85 * a, stroke=4))
    if crimp:                                                  # the flattened, ribbed end of a tube
        c.drawRRect(rr(cx - w / 2, by - 54, w, 54, 6), lin_paint(0, by - 54, 0, by, ["#F3F4F6", "#9CA3AF"], a=a))
        c.drawRRect(rr(cx - w / 2, by - 54, w, 54, 6), P("#FFFFFF", 0.8 * a, stroke=3))
        for k in range(5):
            yy = by - 44 + k * 9
            c.drawLine(cx - w / 2 + 8, yy, cx + w / 2 - 8, yy, P("#6B7280", 0.55 * a, stroke=2.5))
    cw = w * 0.36 + 30
    c.drawRRect(rr(cx - cw / 2, yneck - 84, cw, 88, 14), lin_paint(cx - cw / 2, 0, cx + cw / 2, 0, ["#9CA3AF", "#F3F4F6", "#9CA3AF"], a=a))
    c.drawRRect(rr(cx - cw / 2, yneck - 84, cw, 88, 14), P("#FFFFFF", 0.7 * a, stroke=3))
    for k in range(6):
        c.drawLine(cx - cw / 2 + 12 + k * (cw - 24) / 5.0, yneck - 74, cx - cw / 2 + 12 + k * (cw - 24) / 5.0, yneck - 10, P("#6B7280", 0.45 * a, stroke=2))


def ribbon(c, x0, y0, ang, length, width=64.0, a=1.0, cols=(WHITE, RED, BLUE)):
    """A striped ribbon of paste from (x0, y0) in the direction ang (degrees, 0 = right, -90 = up)."""
    if length <= 1 or a <= 0:
        return
    rad = math.radians(ang)
    dx, dy = math.cos(rad), math.sin(rad)
    nx, ny = -dy, dx
    x1, y1 = x0 + dx * length, y0 + dy * length
    c.drawLine(x0, y0, x1, y1, P("#000000", 0.28 * a, stroke=width + 10, blur=7))
    c.drawLine(x0, y0, x1, y1, P(cols[0], a, stroke=width))
    for off, col in ((-0.25, cols[1]), (0.25, cols[2])):
        ox, oy = nx * width * off, ny * width * off
        c.drawLine(x0 + ox, y0 + oy, x1 + ox, y1 + oy, P(col, a, stroke=width * 0.22))
    c.drawLine(x0 - nx * width * 0.38, y0 - ny * width * 0.38, x1 - nx * width * 0.38, y1 - ny * width * 0.38,
               P("#FFFFFF", 0.5 * a, stroke=width * 0.07))


def lens(c, lx, ly, r, t, amp=1.0, a=1.0):
    """A magnifier over the line where red meets white: the two pastes touch, with no wall between them."""
    if a <= 0:
        return
    c.drawCircle(lx, ly, r + 6, P("#000000", 0.35 * a, blur=16))
    c.save()
    c.clipPath(circle_path(lx, ly, r), doAntiAlias=True)
    c.drawRect(R(lx - r, ly - r, 2 * r, 2 * r), P(WHITE, a))
    edge = [(lx + 5 * amp * math.sin(y * 0.045 + t * 2.2), y) for y in range(int(ly - r - 6), int(ly + r + 8), 8)]
    c.drawPath(path_of(edge + [(lx + r + 20, ly + r + 8), (lx + r + 20, ly - r - 6)]), P(RED, a))
    rng = random.Random(4)
    for _ in range(26):
        x, y = lx + rng.uniform(-r, r), ly + rng.uniform(-r, r)
        c.drawCircle(x, y, rng.uniform(3, 7), P("#0B1830", 0.10 * a))
    c.drawLine(lx - 10, ly - r, lx - 10, ly + r, P("#FFFFFF", 0.3 * a, stroke=10, blur=7))
    c.restore()
    c.drawCircle(lx, ly, r, P("#FFFFFF", 0.95 * a, stroke=9))
    hx, hy = lx + r * 0.72, ly + r * 0.72
    c.drawLine(hx, hy, hx + r * 0.55, hy + r * 0.55, P("#FFFFFF", 0.95 * a, stroke=22))
    c.drawLine(hx, hy, hx + r * 0.55, hy + r * 0.55, P("#475569", 0.9 * a, stroke=12))


def brush(c, x, y, a=1.0, sc=1.0):
    """A plain toothbrush lying on the shelf, bristles up, drawn with its handle end at (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    c.drawRRect(rr(-340, -26, 340, 34, 14), lin_paint(0, -26, 0, 8, ["#7DD3FC", "#0284C7"], a=a))
    c.drawRRect(rr(-440, -40, 130, 52, 20), lin_paint(0, -40, 0, 12, ["#E2E8F0", "#94A3B8"], a=a))
    for k in range(13):
        bx = -420 + k * 9.5
        c.drawLine(bx, -38, bx - 1, -76, P("#FFFFFF", 0.95 * a, stroke=5))
    c.restore()


class Toothpaste(EpisodeV2):
    BUILD_NO = 136
    LOOK = 3
    FIRST_SET = "tube"
    CLEAR = "#06122A"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "STRIPED TOOTHPASTE", "ar_sa": "معجون بخطوط"}
    EMPH = {"en": ["STRIPED", "COLORS", "APART", "TOUCH", "MIX", "THICK", "KETCHUP", "SWIRL", "STIR", "SQUEEZING", "PUSHES",
                   "SIDE", "PIZZA", "1950S", "TRICK", "PIPE", "HOLES", "FOLLOW", "PLUG", "WALL", "PATENT", "1955", "CHAMBER",
                   "CONGRATS", "YOURSELF", "MIDDLE", "ARGUMENT"],
            "ar_sa": ["الخطوط", "الالوان", "يفصل", "يختلط", "سميك", "الكاتشب", "يتخلط", "يخلطه", "العصر", "يدفعه", "جنب",
                      "البيتزا", "الخمسينات", "حيله", "ماسوره", "فتحات", "تابعنا", "فيشه", "جدار", "براءه", "حجره", "مبروك",
                      "بنفسك", "النص", "مشكله"]}
    KEYS = {"ar_sa": {
        ("hook", "TUBE"): "انبوب", ("hook", "KEEPS"): "يفصل", ("hook", "COLORS"): "الالوان",
        ("break1", "TOUCH"): "لاصقين", ("break1", "WHY"): "ليش", ("break1", "MIX"): "يختلط",
        ("fix1", "THICK"): "سميك", ("fix1", "KETCHUP"): "الكاتشب", ("fix1", "SWIRL"): "يتخلط", ("fix1", "STAY"): "تبقى",
        ("break2", "SQUEEZING"): "العصر", ("break2", "STIR"): "يخلطه", ("break2", "WHY"): "ليش",
        ("fix2", "PUSHES"): "يدفعه", ("fix2", "KETCHUP"): "كاتشب", ("fix2", "MAYONNAISE"): "مايونيز", ("fix2", "BAG"): "كيس",
        ("fix2", "MIX"): "يتخلط",
        ("break3", "HOW"): "كيف", ("break3", "COLORS"): "الالوان", ("break3", "SIDE"): "جنب",
        ("fix3", "FACTORY"): "المصنع", ("fix3", "FILLED"): "يعبون", ("fix3", "SIDE"): "جنب", ("fix3", "PIZZA"): "البيتزا",
        ("break4", "STRIPES"): "الخطوط", ("break4", "1950"): "الخمسينات", ("break4", "TRICK"): "حيله", ("break4", "WHAT"): "وش",
        ("fix4", "COLOR"): "اللون", ("fix4", "PIPE"): "ماسوره", ("fix4", "WHITE"): "الابيض", ("fix4", "SQUEEZE"): "العصر",
        ("fix4", "HOLES"): "فتحات",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "THICK"): "السميك", ("reveal", "SWIRL"): "يتخلط", ("reveal", "STRIPES"): "الخطوط", ("reveal", "WALL"): "جدار",
        ("stat", "PATENT"): "براءه", ("stat", "1955"): "سبعين", ("stat", "CUT"): "قطعته", ("stat", "CHAMBER"): "حجره",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SQUEEZING"): "يعصره", ("tag", "MIDDLE"): "النص", ("tag", "ARGUMENT"): "مشكله"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a plug with one long pin"),
                   "stat": [],
                   "stat2": [("1955", "PATENT FILED"), ("1", "CHAMBER INSIDE TODAY")],
                   "L": {"hook1": "A STRIPED TOOTHPASTE TUBE", "hook2": "NOTHING KEEPS THE COLORS APART",
                         "nowall": "NO WALL BETWEEN THEM", "touch": "THEY TOUCH ALL THE WAY DOWN",
                         "why1": "SO WHY DON'T THEY MIX?",
                         "thick": "TOOTHPASTE IS THICK", "ketchup": "A BIT LIKE KETCHUP", "swirl": "THICK PASTE DOES NOT SWIRL",
                         "stay": "SO THE COLORS STAY PUT", "thin": "THIN LIQUID: MIXES", "thickl": "THICK PASTE: STAYS PUT",
                         "squeeze": "SQUEEZING SHOULD STIR IT UP", "why2": "SO WHY DOESN'T IT?",
                         "pushes": "SQUEEZING ONLY PUSHES IT ALONG", "bagchip": "KETCHUP + MAYO IN ONE BAG",
                         "nomix": "THEY DO NOT FULLY MIX", "ketchupl": "KETCHUP", "mayol": "MAYO",
                         "colors3": "HOW DO THE COLORS GET IN?", "side3": "SIDE BY SIDE?", "factory": "AT THE FACTORY",
                         "filled": "FILLED SIDE BY SIDE", "pizza": "LIKE SLICES OF PIZZA", "cutl": "A CUT ACROSS THE TUBE",
                         "trick": "STRIPES BEGAN IN THE 1950S", "whatt": "WHAT WAS THE TRICK?",
                         "colorchip": "THE COLOR SAT AROUND A PIPE", "whitechip": "WHITE PASTE RAN UP THE PIPE",
                         "holeschip": "THE SQUEEZE PUSHED COLOR IN", "lab_color": "COLOR PASTE", "lab_pipe": "LITTLE PIPE",
                         "lab_white": "WHITE PASTE", "lab_holes": "HOLES",
                         "r1": "THICK PASTE DOES NOT SWIRL", "r2": "STRIPES STAY APART: NO WALL", "name": "STRIPED TOOTHPASTE",
                         "patent": "A PATENT, FILED IN 1955", "chamber": "TODAY: ONE CHAMBER INSIDE",
                         "lab_old": "1955 PATENT", "lab_now": "ONE CHAMBER",
                         "mid": "SQUEEZED FROM THE MIDDLE", "arg": "A FAMILY ARGUMENT", "endb": "FROM THE END!",
                         "midb": "FROM THE MIDDLE!"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: فيشة فيها رجل طويلة"),
                      "stat": [],
                      "stat2": [("1955", "تسجيل براءة الاختراع"), ("1", "حجرة وحدة اليوم")],
                      "L": {"hook1": "أنبوب معجون بخطوط", "hook2": "ما شي يفصل بين الألوان",
                            "nowall": "ما فيه جدار بينها", "touch": "لاصقين لآخر الأنبوب",
                            "why1": "طيب، ليش ما يختلطون؟",
                            "thick": "المعجون سميك", "ketchup": "شوي مثل الكاتشب", "swirl": "والسميك ما يتخلط",
                            "stay": "فالألوان تبقى مكانها", "thin": "سائل خفيف: يتخلط", "thickl": "معجون سميك: يبقى مكانه",
                            "squeeze": "العصر المفروض يخلطه", "why2": "طيب، ليش ما يخلطه؟",
                            "pushes": "العصر بس يدفعه لقدام", "bagchip": "كاتشب ومايونيز في كيس",
                            "nomix": "ما يتخلطون كويس", "ketchupl": "كاتشب", "mayol": "مايونيز",
                            "colors3": "كيف دخلت الألوان؟", "side3": "جنب بعض؟", "factory": "في المصنع",
                            "filled": "يعبّون جنب بعض", "pizza": "مثل شرايح البيتزا", "cutl": "قطع عرض الأنبوب",
                            "trick": "الخطوط بدت في الخمسينات", "whatt": "وش كانت الحيلة؟",
                            "colorchip": "اللون كان حول ماسورة", "whitechip": "الأبيض يمر في الماسورة",
                            "holeschip": "والعصر يدفع اللون", "lab_color": "معجون اللون", "lab_pipe": "ماسورة صغيرة",
                            "lab_white": "المعجون الأبيض", "lab_holes": "فتحات",
                            "r1": "السميك ما يتخلط", "r2": "الخطوط منفصلة: بدون جدار", "name": "معجون بخطوط",
                            "patent": "براءة اختراع سنة 1955", "chamber": "اليوم: حجرة وحدة",
                            "lab_old": "براءة 1955", "lab_now": "حجرة وحدة",
                            "mid": "يعصرونه من النص", "arg": "مشكلة في البيت", "endb": "من الطرف!", "midb": "من النص!"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "tube": ("hook", "TUBE", 0.55), "keeps": ("hook", "KEEPS", 0.7), "colors": ("hook", "COLORS", 0.85),
            "touch": ("break1", "TOUCH", 0.25), "why1": ("break1", "WHY", 0.6), "mix1": ("break1", "MIX", 0.9),
            "thick": ("fix1", "THICK", 0.1), "ketchup": ("fix1", "KETCHUP", 0.35), "swirl": ("fix1", "SWIRL", 0.65),
            "stay": ("fix1", "STAY", 0.85),
            "squeezing": ("break2", "SQUEEZING", 0.1), "stir": ("break2", "STIR", 0.45), "why2": ("break2", "WHY", 0.8),
            "pushes": ("fix2", "PUSHES", 0.15), "ketchup2": ("fix2", "KETCHUP", 0.4), "mayo": ("fix2", "MAYONNAISE", 0.55),
            "bag": ("fix2", "BAG", 0.75), "mix2": ("fix2", "MIX", 0.95),
            "how3": ("break3", "HOW", 0.2), "colors3": ("break3", "COLORS", 0.5), "side3": ("break3", "SIDE", 0.8),
            "factory": ("fix3", "FACTORY", 0.15), "filled": ("fix3", "FILLED", 0.4), "side3b": ("fix3", "SIDE", 0.6),
            "pizza": ("fix3", "PIZZA", 0.9),
            "stripes4": ("break4", "STRIPES", 0.1), "y1950": ("break4", "1950", 0.4), "trick": ("break4", "TRICK", 0.7),
            "what": ("break4", "WHAT", 0.9),
            "color4": ("fix4", "COLOR", 0.1), "pipe": ("fix4", "PIPE", 0.3), "white4": ("fix4", "WHITE", 0.5),
            "squeeze4": ("fix4", "SQUEEZE", 0.72), "holes": ("fix4", "HOLES", 0.95),
            "follow": ("cta", "FOLLOW", 0.1),
            "thick5": ("reveal", "THICK", 0.1), "swirl5": ("reveal", "SWIRL", 0.3), "stripes5": ("reveal", "STRIPES", 0.55),
            "wall": ("reveal", "WALL", 0.9),
            "patent": ("stat", "PATENT", 0.15), "y1955": ("stat", "1955", 0.4), "cut": ("stat", "CUT", 0.6),
            "chamber": ("stat", "CHAMBER", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "squeezing6": ("tag", "SQUEEZING", 0.1), "middle": ("tag", "MIDDLE", 0.5), "arg": ("tag", "ARGUMENT", 0.9)})
        for a_, b_, d_ in (("keeps", "tube", 0.4), ("colors", "keeps", 0.4), ("why1", "touch", 0.5), ("mix1", "why1", 0.4),
                           ("ketchup", "thick", 0.5), ("swirl", "ketchup", 0.6), ("stay", "swirl", 0.5),
                           ("stir", "squeezing", 0.5), ("why2", "stir", 0.5),
                           ("ketchup2", "pushes", 0.6), ("mayo", "ketchup2", 0.4), ("bag", "mayo", 0.4), ("mix2", "bag", 0.5),
                           ("colors3", "how3", 0.4), ("side3", "colors3", 0.4),
                           ("filled", "factory", 0.5), ("side3b", "filled", 0.5), ("pizza", "side3b", 0.5),
                           ("y1950", "stripes4", 0.5), ("trick", "y1950", 0.5), ("what", "trick", 0.4),
                           ("pipe", "color4", 0.5), ("white4", "pipe", 0.5), ("squeeze4", "white4", 0.5), ("holes", "squeeze4", 0.5),
                           ("swirl5", "thick5", 0.4), ("stripes5", "swirl5", 0.4), ("wall", "stripes5", 0.5),
                           ("y1955", "patent", 0.5), ("cut", "y1955", 0.5), ("chamber", "cut", 0.5),
                           ("middle", "squeezing6", 0.5), ("arg", "middle", 0.5)):
            T[a_] = max(T[a_], T[b_] + d_)
        self.cut(s("fix1") - 0.12, "thick", 1)
        self.cut(s("break2") - 0.12, "squeeze", -1)
        self.cut(s("break3") - 0.12, "factory", 1)
        self.cut(s("break4") - 0.12, "pipe", -1)
        self.cut(s("reveal") - 0.12, "done", 1)
        self.cut(s("stat") - 0.12, "patent", -1)
        self.cut(s("closer") - 0.12, "done", 1)
        self.cut(s("tag") - 0.2, "bath", -1)
        self.spans = [(T["why1"], T["stay"]), (T["why2"], T["mix2"]), (T["side3"], T["pizza"]), (T["trick"], T["holes"])]
        self.shakes = [(T["why1"], 0.3, 5), (T["why2"], 0.3, 5), (T["what"], 0.3, 5), (s("closer") + 0.2, 0.3, 5)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0A2142", "#06122A"])

    # ------------------------------------------------------------------ shared pieces
    def bath(self, c, t, shelf=True):
        vrect(c, 0, 0, W, H, ["#081A33", "#103A5C", "#1B5C80"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, SHELF, P("#9FD8FF", 0.06, stroke=2))
        for gy in range(280, SHELF + 1, 135):
            c.drawLine(0, gy, W, gy, P("#9FD8FF", 0.06, stroke=2))
        add_glow(c, 540, 760, 650, "#7CC8FF", 0.12)
        if shelf:
            c.drawRect(R(0, SHELF, W, 62), lin_paint(0, SHELF, 0, SHELF + 62, ["#E6EEF8", "#8EA2BE"]))
            c.drawRect(R(0, SHELF + 62, W, H - SHELF - 62), lin_paint(0, SHELF + 62, 0, SHELF + 360, ["#0A1426", "#03060E"]))
            c.drawLine(0, SHELF, W, SHELF, P("#FFFFFF", 0.8, stroke=3))

    def flow_chevrons(self, c, cx, y0, y1, t, a=0.55, col="#0B1830", n=4, size=24):
        """Little arrows that slide up a tube: the paste is being pushed along."""
        span = y1 - y0
        for k in range(n):
            y = y1 - ((t * 170 + k * span / n) % span)
            c.drawPath(path_of([(cx - size, y + 14), (cx, y - 12), (cx + size, y + 14)], close=False), P(col, a, stroke=8))

    # ------------------------------------------------------------------ set: tube (hook, break1)
    def draw_tube(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.bath(c, t)
        tx = 360
        k = e_back(prog(t, 0.05, 0.75))
        c.save()
        c.translate(tx, SHELF)
        c.scale(k, k)
        c.translate(-tx, -SHELF)
        tube(c, tx, SHELF, 660, 250)
        c.restore()
        lx, ly, r = 760, 820, 190
        ax, ay = tx - 125 + 250 * 0.27, 900
        lk = e_back(prog(t, T["tube"] - 0.2, T["tube"] + 0.45))
        if lk > 0:
            kk = min(lk, 1.0)
            c.drawCircle(ax, ay, 20 * kk, P(GOLD, 0.95, stroke=5))
            for sg in (-1, 1):
                c.drawLine(ax + 18, ay + sg * 12, lx - r * 0.9, ly + sg * r * 0.45, P("#FFFFFF", 0.55 * kk, stroke=3))
            c.save()
            c.translate(lx, ly)
            c.scale(lk, lk)
            c.translate(-lx, -ly)
            lens(c, lx, ly, r, t, 1.0 if ph == "break1" else 0.4)
            c.restore()
        if ph == "break1":
            qk = e_back(prog(t, T["why1"] - 0.1, T["why1"] + 0.3))
            if qk > 0:
                text(c, "?", 580, 640 + 8 * math.sin(t * 4), 150 * qk, GOLD, "Poppins-Black")

    def ui_tube(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hook1", s("hook"), T["keeps"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "hook2", T["keeps"] - 0.1, s("break1") - 0.12, accent=GOLD, size=38)
            self.label(720, 1008, 650, 1110, "nowall", T["colors"] - 0.1, s("break1") - 0.12, GOLD, 34)
            self.badge("check", T["colors"] + 0.5, s("break1") - 0.15, x=950, y=560)
        else:
            self.chip(540, 340, "touch", s("break1") + 0.05, T["why1"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "why1", T["why1"] - 0.1, s("fix1") - 0.12, accent=GOLD, size=44)
            self.red(T["why1"])
            self.badge("alert", T["why1"] + 0.2, s("fix1") - 0.2, x=950, y=560)

    # ------------------------------------------------------------------ set: thick (fix1)
    def tub(self, c, x, y, w, h, thick, mixk, t, q):
        """A clear tub holding a blue half and a red half, and a stick stirring it.  A thick paste keeps its halves; a thin
        liquid blends into one color."""
        box_ = rr(x, y, w, h, 34)
        c.drawRRect(box_, P("#000000", 0.35, blur=16))
        c.save()
        c.clipRRect(box_, doAntiAlias=True)
        n = 14
        for i in range(n):
            u = (i + 0.5) / n
            base = 0.0 if u < 0.5 else 1.0
            m = lerp(base, 0.5, mixk)
            if not thick:
                m += 0.10 * math.sin(i * 1.7 + t * 3.0) * mixk * (1 - mixk) * 4
            c.drawRect(R(x + w * i / n, y, w / n + 1, h), P(mix(BLUE, RED, m)))
        cx, cy = x + w / 2, y + h * 0.60
        ang = q * 5.5
        if q > 0:
            if thick:
                for kk in range(1, 16):
                    qq = q - kk * 0.035
                    if qq > 0:
                        c.drawCircle(cx + 64 * math.cos(qq * 5.5), cy + 46 * math.sin(qq * 5.5), 11, P("#06122A", 0.30 * (1 - kk / 16.0)))
            else:
                for kk in range(3):
                    c.drawArc(R(cx - 110 + kk * 24, cy - 80 + kk * 18, 220 - kk * 48, 160 - kk * 36), math.degrees(ang) + kk * 120, 110,
                              False, P("#FFFFFF", 0.35 * clamp(q * 2), stroke=9))
        c.drawRect(R(x, y, w, 70), lin_paint(0, y, 0, y + 70, [("#FFFFFF"), ("#FFFFFF")], a=0.08))
        c.restore()
        c.drawRRect(box_, P("#FFFFFF", 0.9, stroke=5))
        if q > 0:
            sx, sy = cx + 64 * math.cos(ang), cy + 46 * math.sin(ang)
            c.drawLine(sx + 90, y - 150, sx, sy, P("#000000", 0.3, stroke=26, blur=6))
            c.drawLine(sx + 90, y - 150, sx, sy, P("#D9A55B", 1.0, stroke=18))
            c.drawLine(sx + 90, y - 150, sx, sy, P("#FFFFFF", 0.35, stroke=5))

    def draw_thick(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.25
        self.bath(c, t)
        q = max(0.0, t - (T["thick"] + 0.2))
        mk = smooth(prog(t, T["thick"] + 0.3, T["swirl"] + 0.8))
        kk = e_back(prog(t, s("fix1") - 0.05, s("fix1") + 0.5))
        for x, thick, mixk in ((100, False, mk), (580, True, 0.0)):
            c.save()
            c.translate(x + 200, 980)
            c.scale(kk, kk)
            c.translate(-(x + 200), -980)
            self.tub(c, x, 790, 400, 380, thick, mixk, t, q)
            c.restore()

    def ui_thick(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "thick", s("fix1") + 0.05, T["ketchup"] - 0.1, accent=GOLD, size=44)
        self.chip(540, 340, "ketchup", T["ketchup"] - 0.1, T["swirl"] - 0.1, accent=RED, size=44)
        self.chip(540, 340, "swirl", T["swirl"] - 0.1, T["stay"] - 0.1, accent=GOLD, size=40)
        self.chip(540, 340, "stay", T["stay"] - 0.1, s("break2") - 0.12, accent=GOOD, size=44)
        self.label(300, 810, 300, 700, "thin", T["swirl"] - 0.3, s("break2") - 0.12, CYAN, 32)
        self.label(780, 810, 780, 700, "thickl", T["swirl"] - 0.3, s("break2") - 0.12, GOOD, 32)
        self.badge("check", T["stay"] + 0.4, s("break2") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: squeeze (break2, fix2)
    def pouch(self, c, cx, by, w, h, sq, a=1.0):
        top = by - h
        inset = sq * 28
        body = rr(cx - w / 2 + inset, top, w - 2 * inset, h, 46)
        c.drawRRect(body, P("#000000", 0.35 * a, blur=16))
        c.save()
        c.clipRRect(body, doAntiAlias=True)
        c.drawRect(R(cx - w / 2, top, w / 2, h), P("#EF4444", a))
        c.drawRect(R(cx, top, w / 2, h), P("#FFF3C4", a))
        c.drawRect(R(cx - w / 2, top, w, 60), P("#FFFFFF", 0.10 * a))
        c.drawRect(R(cx - w * 0.30, top, 14, h), P("#FFFFFF", 0.32 * a, blur=5))
        c.restore()
        c.drawRRect(body, P("#FFFFFF", 0.9 * a, stroke=5))
        c.drawRRect(rr(cx - 34, top - 46, 68, 56, 10), lin_paint(cx - 34, 0, cx + 34, 0, ["#9CA3AF", "#F3F4F6", "#9CA3AF"], a=a))
        return cx, top - 46

    def draw_squeeze(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.35, 0.25
        self.bath(c, t)
        tx, th, tw_ = 330, 600, 240
        t0 = T["squeezing"] if ph == "break2" else T["pushes"]
        on = smooth(prog(t, t0 - 0.1, t0 + 0.3))
        sq = on * 0.5 * (1 + math.sin(2 * math.pi * (t - t0) / 1.5 - math.pi / 2)) if on > 0 else 0.0
        k = e_back(prog(t, s("break2") - 0.05, s("break2") + 0.5))
        c.save()
        c.translate(tx, SHELF)
        c.scale(k, k)
        c.translate(-tx, -SHELF)
        tube(c, tx, SHELF, th, tw_, 1.0, sq)
        yneck = SHELF - th * 0.94
        if ph == "fix2":
            self.flow_chevrons(c, tx, yneck + 40, SHELF - 40, t)
        c.restore()
        if ph == "fix2":
            ribbon(c, tx, yneck - 84, -55, 140 * smooth(prog(t, T["pushes"] - 0.1, T["pushes"] + 1.4)), 56)
        for sg in (-1, 1):                                                         # the squeezing arrows
            ax = tx + sg * (tw_ / 2 + 120 - 70 * sq)
            arrow(c, ax, 880, ax - sg * 70, 880, GOLD, 0.95 * on, 16)
        if ph == "break2":
            qk = e_back(prog(t, T["why2"] - 0.1, T["why2"] + 0.3))
            sp = e_back(prog(t, T["stir"] - 0.2, T["stir"] + 0.4))
            if sp > 0:                                                              # the stirring we expected
                dash = skia.DashPathEffect.Make([16, 14], t * 40)
                for rr_ in (60, 100, 140):
                    pnt = P("#FFFFFF", 0.7 * min(sp, 1.0), stroke=7)
                    pnt.setPathEffect(dash)
                    c.drawArc(R(790 - rr_, 860 - rr_, 2 * rr_, 2 * rr_), -40 + rr_, 280, False, pnt)
                if qk > 0:
                    for sg in (-1, 1):
                        c.drawLine(790 - 60, 860 - sg * 60, 790 + 60, 860 + sg * 60, P(WARN, 0.95 * min(qk, 1.0), stroke=14))
            if qk > 0:
                text(c, "?", 790, 640 + 8 * math.sin(t * 4), 150 * qk, GOLD, "Poppins-Black")
        else:
            bk = e_back(prog(t, T["ketchup2"] - 0.3, T["ketchup2"] + 0.4))
            if bk > 0:
                bx, by_ = 790, SHELF
                bsq = 0.5 * (1 + math.sin(2 * math.pi * (t - T["bag"]) / 1.5 - math.pi / 2)) * smooth(prog(t, T["bag"] - 0.1, T["bag"] + 0.3))
                c.save()
                c.translate(bx, by_)
                c.scale(bk, bk)
                c.translate(-bx, -by_)
                nx_, ny_ = self.pouch(c, bx, by_ - 4, 250, 440, bsq)
                c.restore()
                ribbon(c, nx_, ny_ - 10, -60, 170 * smooth(prog(t, T["bag"] - 0.1, T["bag"] + 1.4)), 44,
                       cols=("#FFF3C4", "#EF4444", "#FFF3C4"))
                for sg in (-1, 1):
                    ax = bx + sg * (125 + 90 - 60 * bsq)
                    arrow(c, ax, 960, ax - sg * 60, 960, GOLD, 0.95 * smooth(prog(t, T["bag"] - 0.1, T["bag"] + 0.3)), 14)

    def ui_squeeze(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 340, "squeeze", s("break2") + 0.05, T["why2"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "why2", T["why2"] - 0.1, s("fix2") - 0.12, accent=GOLD, size=44)
            self.red(T["why2"])
            self.badge("alert", T["why2"] + 0.2, s("fix2") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "pushes", s("fix2") + 0.05, T["ketchup2"] - 0.1, accent=GOLD, size=36)
            self.chip(540, 340, "bagchip", T["ketchup2"] - 0.1, T["bag"] + 0.2, accent=RED, size=38)
            self.chip(540, 340, "nomix", T["bag"] + 0.2, s("break3") - 0.12, accent=GOOD, size=42)
            self.label(730, 1000, 680, 1110, "ketchupl", T["ketchup2"] - 0.1, T["mayo"] + 0.6, RED, 30)
            self.label(850, 1000, 880, 1110, "mayol", T["mayo"] - 0.1, T["bag"] + 0.2, GOLD, 30)
            self.badge("check", T["mix2"] + 0.3, s("break3") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: factory (break3, fix3)
    def draw_factory(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.bath(c, t)
        tx = 270
        fill = 0.0 if ph == "break3" else smooth(prog(t, T["filled"] - 0.1, T["pizza"] - 0.1))
        kk = e_back(prog(t, s("break3") - 0.05, s("break3") + 0.5))
        c.save()
        c.translate(tx, 840)
        c.scale(kk, kk)
        c.translate(-tx, -840)
        c.save()
        c.translate(0, 1680)                                   # upside down: the open end up, the cap on the shelf
        c.scale(1, -1)
        tube(c, tx, 1160, 600, 240, a=0.65 if ph == "break3" else 1.0, sq=0.0, fill=fill, lanes=True, crimp=False)
        c.restore()
        c.restore()
        if ph == "break3":
            for i, col in enumerate((WHITE, RED, BLUE)):
                bx = 700 + 110 * math.cos(t * 1.6 + i * 2.1)
                by = 800 + 90 * math.sin(t * 1.9 + i * 2.1)
                c.drawCircle(bx, by, 58, P("#000000", 0.3, blur=10))
                c.drawCircle(bx, by, 58, P(col, 0.97))
                c.drawCircle(bx - 18, by - 20, 13, P("#FFFFFF", 0.6))
            dashed(c, 600, 720, tx + 150, 560, GOLD, 5, 16, 12, t * 30, 0.9)
            qk = e_back(prog(t, T["colors3"] - 0.1, T["colors3"] + 0.3))
            if qk > 0:
                text(c, "?", 560, 640 + 8 * math.sin(t * 4), 150 * qk, GOLD, "Poppins-Black")
            return
        nk = e_back(prog(t, s("fix3") - 0.05, s("fix3") + 0.5))
        ny = 410 + 40 * (1 - min(nk, 1.0))
        c.drawRRect(rr(tx - 120, ny, 240, 70, 14), lin_paint(0, ny, 0, ny + 70, [METAL[0], METAL[2]]))
        c.drawRRect(rr(tx - 120, ny, 240, 70, 14), P("#FFFFFF", 0.7, stroke=3))
        level = 1084 - fill * (1084 - 520)
        sa = prog(t, T["filled"] - 0.3, T["filled"] + 0.2)
        for k_, col in enumerate((WHITE, RED, WHITE, BLUE, WHITE)):
            x = tx - 96 + k_ * 48
            c.drawRRect(rr(x - 9, ny + 66, 18, 34, 4), P(METAL[1]))
            if sa > 0:
                c.drawLine(x, ny + 100, x, max(ny + 100, level), P(col, 0.9 * sa, stroke=12))
        px, py, pr = 790, 840, 190
        t0p = T["side3b"] - 0.2
        order = (WHITE, RED, WHITE, BLUE, WHITE, RED, WHITE, BLUE)
        p0 = prog(t, t0p, t0p + 0.3)
        if p0 > 0:
            dashed(c, tx + 125, 840, px - pr - 12, 840, GOLD, 4, 14, 10, t * 30, 0.8 * min(1.0, p0 * 2))
        for i, col in enumerate(order):
            p = e_back(prog(t, t0p + 0.16 * i, t0p + 0.16 * i + 0.35))
            if p > 0:
                rad = pr * min(p, 1.06)
                c.drawArc(R(px - rad, py - rad, 2 * rad, 2 * rad), -90 + 45 * i, 46, True, P(col))
        if p0 > 0:
            c.drawCircle(px, py, pr, P("#FFFFFF", 0.9 * min(1.0, p0 * 2), stroke=7))

    def ui_factory(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 340, "colors3", s("break3") + 0.05, T["side3"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "side3", T["side3"] - 0.1, s("fix3") - 0.12, accent=GOLD, size=44)
            self.red(T["how3"])
            self.badge("alert", T["how3"] + 0.2, s("fix3") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "factory", s("fix3") + 0.05, T["filled"] - 0.1, accent=CYAN, size=44)
            self.chip(540, 340, "filled", T["filled"] - 0.1, T["pizza"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "pizza", T["pizza"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.label(790, 1030, 790, 1130, "cutl", T["side3b"] - 0.1, s("break4") - 0.12, GOLD, 30)
            self.badge("check", T["pizza"] + 0.6, s("break4") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: pipe (break4, fix4, cta)
    def cutaway(self, c, t, cx):
        """The neck of an old striped tube, cut open: the pipe, the ring of color paste, the holes."""
        T, s = self.T, self.tl.s
        pts = [(cx - 262, 1210), (cx - 262, 960), (cx - 236, 900), (cx - 120, 800), (cx - 78, 750), (cx - 78, 640),
               (cx + 78, 640), (cx + 78, 750), (cx + 120, 800), (cx + 236, 900), (cx + 262, 960), (cx + 262, 1210)]
        path = path_of(pts)
        c.drawPath(path, P("#000000", 0.4, blur=20))
        on_col = prog(t, T["color4"] - 0.1, T["color4"] + 0.3)
        on_pipe = prog(t, T["pipe"] - 0.1, T["pipe"] + 0.3)
        on_white = prog(t, T["white4"] - 0.1, T["white4"] + 0.3)
        on_sq = prog(t, T["squeeze4"] - 0.1, T["squeeze4"] + 0.3)
        on_hole = prog(t, T["holes"] - 0.1, T["holes"] + 0.3)
        c.save()
        c.clipPath(path, doAntiAlias=True)
        c.drawRect(R(cx - 270, 600, 540, 620), P(WHITE))
        c.drawRect(R(cx - 270, 600, 270, 232), P(RED))
        c.drawRect(R(cx, 600, 270, 232), P(BLUE))
        c.drawLine(cx - 200, 832, cx + 200, 832, P("#1E293B", 1.0, stroke=10, cap="butt"))
        c.drawRect(R(cx - 270, 1000, 40, 220), P("#000000", 0.20, blur=14))
        c.drawRect(R(cx + 230, 1000, 40, 220), P("#000000", 0.20, blur=14))
        c.drawRect(R(cx - 22, 590, 44, 440), P("#C7D8EE"))                          # inside the pipe
        for sg in (-1, 1):                                                          # the pipe's two walls and the holes
            wx = cx - 34 if sg < 0 else cx + 22
            c.drawRect(R(wx, 590, 12, 440), P("#475569"))
            c.drawRect(R(wx + (0 if sg < 0 else 0), 590, 3, 440), P("#94A3B8"))
            c.drawRect(R(wx, 702, 12, 46), P(RED if sg < 0 else BLUE))
        c.drawRRect(rr(cx - 42, 1020, 84, 22, 8), P("#475569"))                     # the open lower end of the pipe
        c.drawRect(R(cx - 22, 1018, 44, 8), P("#C7D8EE"))
        if on_white > 0:
            self.flow_chevrons(c, cx, 610, 1000, t, a=0.5 * on_white, col="#1E293B", n=4, size=14)
        if on_sq > 0:
            for k in range(4):
                u = ((t * 1.3 + k * 0.25) % 1.0)
                for sg in (-1, 1):
                    xx = cx + sg * lerp(56, 6, u)
                    c.drawCircle(xx, 726, 9 * (1 - 0.3 * u), P(RED if sg < 0 else BLUE, 0.95 * on_sq))
        if on_col > 0:
            add_glow(c, cx, 740, 150, GOLD, 0.35 * on_col * (0.6 + 0.4 * math.sin(t * 5)))
        if on_white > 0:
            add_glow(c, cx, 1060, 190, "#FFFFFF", 0.25 * on_white * (0.6 + 0.4 * math.sin(t * 5)))
        c.restore()
        c.drawPath(path, P("#FFFFFF", 0.9, stroke=6))
        if on_pipe > 0:
            c.drawRRect(rr(cx - 40, 584, 80, 462, 14), P(GOLD, 0.9 * on_pipe * (0.6 + 0.4 * math.sin(t * 5)), stroke=5))
        if on_hole > 0:
            for sg in (-1, 1):
                c.drawCircle(cx + sg * 28, 726, 32, P(GOLD, 0.95 * on_hole, stroke=6))
        c.drawRRect(rr(cx - 108, 560, 216, 84, 16), lin_paint(cx - 108, 0, cx + 108, 0, ["#9CA3AF", "#F3F4F6", "#9CA3AF"]))
        c.drawRRect(rr(cx - 108, 560, 216, 84, 16), P("#FFFFFF", 0.7, stroke=3))
        c.drawRRect(rr(cx - 20, 556, 40, 14, 6), P("#0B1830"))
        sq = on_sq * 0.5 * (1 + math.sin(2 * math.pi * (t - T["squeeze4"]) / 1.4 - math.pi / 2))
        for sg in (-1, 1):
            ax = cx + sg * (262 + 130 - 64 * sq)
            arrow(c, ax, 1090, ax - sg * 80, 1090, GOLD, 0.95 * on_sq, 16)
        ribbon(c, cx, 560, -90, 120 * smooth(prog(t, T["squeeze4"] + 0.3, T["holes"] + 0.6)), 36)

    def draw_pipe(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.35, 0.25
        if ph == "break4":
            vrect(c, 0, 0, W, H, ["#24160A", "#4A2E14", "#6B4521"], [0.0, 0.6, 1.0])
            for side in (0, 1):
                x = 18 if side == 0 else W - 78
                c.drawRect(R(x, 0, 60, H), P("#120A04", 0.75))
                for yy in range(20, H, 70):
                    c.drawRRect(rr(x + 14, yy, 32, 40, 8), P("#6B4521", 0.9))
            add_glow(c, 540, 760, 600, "#FDBA74", 0.14)
            k = e_back(prog(t, s("break4") - 0.05, s("break4") + 0.5))
            pts, yneck = tube_outline(270, SHELF, 560, 210)
            c.save()
            c.translate(270, SHELF)
            c.scale(k, k)
            c.translate(-270, -SHELF)
            c.drawPath(path_of(pts), P("#000000", 0.4, blur=16))
            c.drawPath(path_of(pts), lin_paint(165, 0, 375, 0, ["#7C4A1E", "#E7B877", "#7C4A1E"]))
            c.drawPath(path_of(pts), P("#FCD9A0", 0.8, stroke=4))
            c.drawRRect(rr(270 - 40, yneck - 66, 80, 70, 10), P("#FCD9A0"))
            c.restore()
            yk = e_back(prog(t, T["y1950"] - 0.1, T["y1950"] + 0.4))
            if yk > 0:
                text(c, "1950s", 690, 800, 150 * yk, "#FCD9A0", "Poppins-Black")
            qk = e_back(prog(t, T["what"] - 0.1, T["what"] + 0.3))
            if qk > 0:
                text(c, "?", 690, 1060 + 8 * math.sin(t * 4), 220 * qk, GOLD, "Poppins-Black")
            return
        vrect(c, 0, 0, W, H, ["#06122A", "#0A2A4D", "#0F3C66"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, 1262, P("#6EA8FF", 0.06, stroke=2))
        for gy in range(280, 1263, 135):
            c.drawLine(0, gy, W, gy, P("#6EA8FF", 0.06, stroke=2))
        k = e_back(prog(t, s("fix4") - 0.05, s("fix4") + 0.5))
        c.save()
        c.translate(540, 900)
        c.scale(k, k)
        c.translate(-540, -900)
        self.cutaway(c, t, 540)
        c.restore()

    def ui_pipe(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 340, "trick", s("break4") + 0.05, T["what"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "whatt", T["what"] - 0.1, s("fix4") - 0.12, accent=GOLD, size=44)
            self.red(T["what"])
            self.badge("alert", T["what"] + 0.2, s("fix4") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "colorchip", s("fix4") + 0.05, T["white4"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "whitechip", T["white4"] - 0.1, T["squeeze4"] - 0.1, accent=CYAN, size=38)
            self.chip(540, 340, "holeschip", T["squeeze4"] - 0.1, s("cta") - 0.12, accent=GOOD, size=38)
            self.label(500, 760, 215, 700, "lab_color", T["color4"] - 0.1, T["pipe"] + 0.3, GOLD, 30)
            self.label(580, 660, 865, 640, "lab_pipe", T["pipe"] - 0.1, T["white4"] + 0.3, GOLD, 30)
            self.label(540, 1060, 215, 1000, "lab_white", T["white4"] - 0.1, T["squeeze4"] + 0.3, CYAN, 30)
            self.label(580, 726, 865, 800, "lab_holes", T["holes"] - 0.1, s("cta") - 0.12, GOLD, 30)
            self.badge("check", T["holes"] + 0.5, s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: done (reveal, closer)
    def draw_done(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.45, 0.3
        self.bath(c, t)
        lab = "reveal" if ph == "reveal" else "closer"
        k = e_back(prog(t, s(lab) - 0.05, s(lab) + 0.5))
        tx = 330
        if ph == "closer":
            add_glow(c, tx, 800, 420, GOOD, 0.14)
        c.save()
        c.translate(tx, SHELF)
        c.scale(k, k)
        c.translate(-tx, -SHELF)
        tube(c, tx, SHELF, 580, 240)
        yneck = SHELF - 580 * 0.94
        ribbon(c, tx, yneck - 84, -62, 60, 52)
        c.restore()
        lk = e_back(prog(t, s(lab) + 0.1, s(lab) + 0.6))
        if lk > 0:
            c.save()
            c.translate(770, 760)
            c.scale(lk, lk)
            c.translate(-770, -760)
            lens(c, 770, 760, 170, t, 0.5)
            c.restore()
        bk = e_back(prog(t, s(lab) + 0.2, s(lab) + 0.7))
        if bk > 0:
            c.save()
            c.translate(800, SHELF)
            c.scale(bk, bk)
            c.translate(-800, -SHELF)
            brush(c, 1030, SHELF - 4)
            ribbon(c, 612, SHELF - 94, 0, 108, 30)
            c.restore()

    def ui_done(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 340, "r1", s("reveal") + 0.05, T["stripes5"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "r2", T["stripes5"] - 0.1, s("stat") - 0.12, accent=GOOD, size=38)
            self.label(770, 940, 700, 1040, "nowall", T["wall"] - 0.4, s("stat") - 0.12, GOLD, 32)
            self.badge("check", T["wall"] + 0.3, s("stat") - 0.15, x=950, y=520)
        else:
            self.chip(540, 420, "name", s("closer") + 0.2, self.duration + 1, accent=GOLD, size=56)

    # ------------------------------------------------------------------ set: patent (stat)
    def draw_patent(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.2
        vrect(c, 0, 0, W, H, ["#06122A", "#0B2A4D", "#0F3C66"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, 1262, P("#6EA8FF", 0.06, stroke=2))
        for gy in range(280, 1263, 135):
            c.drawLine(0, gy, W, gy, P("#6EA8FF", 0.06, stroke=2))
        k1 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.55))
        c.save()
        c.translate(290, 960)
        c.rotate(-4)
        c.scale(k1, k1)
        c.drawRRect(rr(-180, -240, 360, 480, 14), P("#000000", 0.35, blur=16))
        c.drawRRect(rr(-180, -240, 360, 480, 14), P("#F8F1DD"))
        for i in range(7):
            c.drawLine(-140, -190 + i * 22, -140 + (260 if i % 3 else 170), -190 + i * 22, P("#9CA3AF", 0.8, stroke=7))
        pts, yneck = tube_outline(0, 170, 250, 100)                       # the pipe-in-the-neck drawing
        c.drawPath(path_of(pts), P("#334155", 0.9, stroke=4))
        c.drawLine(0, yneck, 0, yneck + 110, P("#334155", 0.9, stroke=5))
        c.drawRRect(rr(-24, yneck - 30, 48, 32, 5), P("#334155", 0.9, stroke=4))
        sk = e_back(prog(t, T["y1955"] - 0.1, T["y1955"] + 0.4))
        if sk > 0:
            c.save()
            c.translate(95, -170)
            c.rotate(-14)
            c.scale(sk, sk)
            c.drawCircle(0, 0, 66, P("#DC2626", 0.9, stroke=7))
            text(c, "1955", 0, 17, 46, "#DC2626", "Poppins-Black")
            c.restore()
        c.restore()
        k2 = e_back(prog(t, T["cut"] - 0.2, T["cut"] + 0.4))
        if k2 > 0:
            c.save()
            c.translate(780, SHELF)
            c.scale(k2, k2)
            c.translate(-780, -SHELF)
            tube(c, 780, SHELF - 10, 430, 200)
            c.restore()
            dk = prog(t, T["cut"] - 0.2, T["cut"] + 0.5)
            dashed(c, 780, 1180 - 400 * dk, 780, 1180, GOLD, 5, 14, 10, t * 30, 0.9)
        ck = e_back(prog(t, T["chamber"] - 0.1, T["chamber"] + 0.4))
        if ck > 0:
            c.save()
            c.translate(780, 930)
            c.scale(ck, ck)
            c.drawCircle(0, 0, 70, P("#06122A", 0.88))
            c.drawCircle(0, 0, 70, P(GOLD, 1.0, stroke=8))
            text(c, "1", 0, 36, 100, GOLD, "Poppins-Black")
            c.restore()

    def ui_patent(self, c, t, tw):
        T, s = self.T, self.tl.s
        bt = 1 - prog(t, s("closer") - 0.1, s("closer") + 0.3)
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("y1955", "chamber"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        self.chip(540, 640, "patent", T["patent"] - 0.1, T["cut"] - 0.1, accent=GOLD, size=40)
        self.chip(540, 640, "chamber", T["cut"] - 0.1, s("closer") - 0.12, accent=GOOD, size=40)
        self.badge("check", T["chamber"] + 0.4, s("closer") - 0.2, x=950, y=780)

    # ------------------------------------------------------------------ set: bath (tag)
    def toothbrush(self, c, x0, y0, x1, y1, col, a=1.0):
        c.drawLine(x0, y0, x1, y1, P("#000000", 0.3 * a, stroke=26, blur=6))
        c.drawLine(x0, y0, x1, y1, P(col, a, stroke=20))
        ang = math.atan2(y1 - y0, x1 - x0)
        hx, hy = x1 - math.cos(ang) * 70, y1 - math.sin(ang) * 70
        c.drawLine(hx, hy, x1, y1, P("#E5E7EB", a, stroke=34))
        nx, ny = -math.sin(ang), math.cos(ang)
        for k in range(8):
            u = k / 7.0
            bx, by = lerp(hx, x1, u), lerp(hy, y1, u)
            c.drawLine(bx + nx * 16, by + ny * 16, bx + nx * 36, by + ny * 36, P("#FFFFFF", a, stroke=5))

    def draw_bath(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.2
        self.bath(c, t)
        k = e_back(prog(t, s("tag") - 0.05, s("tag") + 0.5))
        tx = 540
        c.save()
        c.translate(tx, SHELF)
        c.scale(k, k)
        c.translate(-tx, -SHELF)
        sq = smooth(prog(t, T["squeezing6"] - 0.1, T["squeezing6"] + 0.5))
        tube(c, tx, SHELF, 600, 240, 1.0, 0.85 * sq)
        c.restore()
        for cxp, sg, col in ((150, 1, "#F59E0B"), (930, -1, "#10B981")):
            wob = 5 * math.sin(t * 7 + sg) * smooth(prog(t, T["middle"], T["middle"] + 0.4))
            self.toothbrush(c, cxp, 1060, cxp + sg * (80 + wob), 760, col, k)
            c.drawRRect(rr(cxp - 70, 1040, 140, 150, 22), lin_paint(0, 1040, 0, 1190, ["#E0F2FE", "#7DD3FC"], a=0.95 * min(k, 1.0)))
            c.drawRRect(rr(cxp - 70, 1040, 140, 150, 22), P("#FFFFFF", 0.9 * min(k, 1.0), stroke=4))

    def ui_bath(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "mid", T["squeezing6"] - 0.1, T["arg"] - 0.1, accent=GOLD, size=42)
        self.chip(540, 340, "arg", T["arg"] - 0.1, self.duration + 1, accent=WARN, size=44)
        self.chip(215, 640, "endb", T["middle"] - 0.1, self.duration + 1, accent="#F59E0B", size=30)
        self.chip(865, 640, "midb", T["middle"] + 0.15, self.duration + 1, accent="#10B981", size=30)
        self.badge("alert", T["arg"] + 0.1, self.duration + 1, x=950, y=520)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.whoosh(0.8, True, 220), -8), (T["tube"], sfx.pop(221), -6),
              (T["colors"], sfx.chime(), -8)]
        ev += [(T["why1"], sfx.pop(222), -4), (T["why1"] + 0.05, sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 223), -6), (T["thick"], sfx.pop(224), -4),
               (T["ketchup"], sfx.pop(225), -6), (T["swirl"], sfx.whoosh(0.7, True, 226), -10), (T["stay"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 227), -6), (T["squeezing"], sfx.thunk(228), -6),
               (T["why2"], sfx.womp(), -8)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.35, False, 229), -8), (T["pushes"], sfx.hiss(0.6, 230), -10),
               (T["ketchup2"], sfx.pop(231), -6), (T["bag"], sfx.hiss(0.6, 232), -10), (T["mix2"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 233), -6), (T["how3"], sfx.pop(234), -4),
               (T["side3"], sfx.womp(), -8)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, True, 235), -6), (T["factory"], sfx.clank(300.0, 0.6, 236), -8),
               (T["filled"], sfx.whirr(1.4, 150.0, 190.0, 237), -14)]
        ev += [(T["side3b"] - 0.2 + 0.16 * i, sfx.tick(), -10) for i in range(8)]
        ev += [(T["pizza"] + 0.5, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 238), -6), (T["y1950"], sfx.pop(239), -4), (T["what"], sfx.womp(), -8)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.35, False, 240), -8), (T["color4"], sfx.pop(241), -4), (T["pipe"], sfx.click(242), -6),
               (T["white4"], sfx.pop(243), -6), (T["squeeze4"], sfx.hiss(0.7, 244), -10), (T["holes"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["thick5"], sfx.pop(95), -6),
               (T["stripes5"], sfx.pop(96), -6), (T["wall"] + 0.2, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["y1955"], sfx.pop(103), -4), (T["chamber"], sfx.pop(104), -3),
               (T["chamber"] + 0.4, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(109), -2), (T["cong2"], sfx.sparkle(1.4, 18, 111), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 245), -6), (T["squeezing6"], sfx.thunk(246), -6),
               (T["middle"], sfx.pop(247), -6), (T["arg"], sfx.buzz(0.4), -8)]
        return ev


NAME = "toothpaste"
EPISODE = Toothpaste
