"""Episode 159 - aerogel (frozen smoke: a real solid that is almost all empty space; drying crushes a gel like jelly, so in 1931
Samuel Kistler turned the liquid to gas with no surface and nothing pulled the gel flat; it is as fragile as glass, so it goes
where nothing pushes it, like insulation, because heat struggles to cross so much air; comet dust flies six times as fast as a
rifle bullet and a hard plate would wreck it, so a comet-dust probe held out frozen smoke and slowed each grain gently; a grain
hides in the hazy block, so they look for the carrot-shaped track it leaves, and one probe brought home over ten thousand grains;
up to 99.8 percent air, a thousand times lighter than glass).  v2 look, look-3 finish.  A made-up block, probe, hands: no brand,
no faces.

Sets: block (hook: a hazy block and a lens on its mostly empty net; break1: a wet gel dries and is crushed; cta; reveal: the
liquid leaves as gas and the net stays; closer: the block over a flame, a flower on top), chamber (fix1: the liquid becomes gas with
no surface), heat (break2: a finger cracks the block; fix2: flame below, flower above), comet (break3: a grain 6x a bullet wrecks
a hard plate; fix3: grains slow down in the probe's frozen-smoke tiles), track (break4: a grain hides in the haze; fix4: the
carrot-shaped tracks), stat (500 dots, one of them solid; a seesaw), carry (tag: hands carry a tray with almost nothing).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from plasmaball import finger, flower, xmark  # noqa: F401  (small drawing helpers shared with the plasma ball scene)
from shampoo import star4  # noqa: F401

GOLD, GREEN, CYAN, BLUE, VIO, PINK, ORANGE, REDG = "#FBBF24", "#34D399", "#7DD3FC", "#60A5FA", "#A78BFA", "#F472B6", "#FB923C", "#FF4D5E"
SKIN, SKIN_D, SKIN_L = "#F7CFA6", "#D9A070", "#FFE6CC"


# ---------------------------------------------------------------------------------------------- parts
def haze_block(c, x, y, w=360, h=300, a=1.0, t=0.0, gel=0.0, glow=0.5, dx=70, dy=48, crack=0.0, seed=1):
    """A block of frozen smoke (centre of its front face at (x, y)): hazy blue front, top and side, soft light, drifting specks.
    gel 0..1 = a wetter, bluer jelly; crack 0..1 = cracks growing from the right edge."""
    if a <= 0.01 or w < 8 or h < 8:
        return
    x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    add_glow(c, x + dx / 2, y - dy / 2, max(w, h) * 0.85, "#7DD3FC", glow * 0.45 * a)
    cf = ("#D8EEFF", "#9CCBFF", "#6FA8F0") if gel < 0.5 else ("#9ED0FF", "#4F8FEA", "#2F63C9")
    poly(c, [(x1, y0), (x1 + dx, y0 - dy), (x1 + dx, y1 - dy), (x1, y1)], "#5E93E0", 0.62 * a)
    poly(c, [(x0, y0), (x1, y0), (x1 + dx, y0 - dy), (x0 + dx, y0 - dy)], "#E6F4FF", 0.82 * a)
    c.drawRRect(rr(x0, y0, w, h, 24), lin_paint(x0, y0, x1, y1, [(cf[0], 0.82 * a), (cf[1], 0.66 * a), (cf[2], 0.62 * a)], [0.0, 0.55, 1.0]))
    rng = random.Random(seed)
    for i in range(16):
        fx_, fy_ = rng.random(), rng.random()
        px = x0 + w * (0.08 + 0.84 * ((fx_ + 0.04 * math.sin(t * 0.8 + i)) % 1.0))
        py = y0 + h * (0.1 + 0.8 * ((fy_ + t * 0.015 * (1 + i % 3)) % 1.0))
        rad = 8 + 18 * rng.random()
        c.drawCircle(px, py, rad, P("#FFFFFF", 0.17 * a, blur=rad * 0.8))
    c.drawRRect(rr(x0, y0, w, h, 24), P("#FFFFFF", 0.7 * a, stroke=3.5))
    c.drawLine(x0 + 8, y0 + 6, x1 - 8, y0 + 6, P("#FFFFFF", 0.55 * a, stroke=4))
    if crack > 0.02:
        for k in range(3):
            path = skia.Path()
            px, py = x1 - 6, y - 30 + 34 * k
            path.moveTo(px, py)
            for j in range(1, 6):
                u = min(1.0, crack * 1.2 - 0.12 * j)
                if u <= 0:
                    break
                px = x1 - 6 - u * 62 * j
                py += math.sin(j * 2.1 + k * 1.3) * 30
                path.lineTo(px, py)
            c.drawPath(path, P("#0B1030", 0.55 * a, stroke=9))
            c.drawPath(path, P("#FFFFFF", 0.95 * a, stroke=4))


def net(c, x0, y0, w, h, cols, rows, a=1.0, col="#FFFFFF", squash=0.0, t=0.0, wire=3.0, nodes=True):
    """A lattice of thin strands (the gel's solid net).  squash 0..1 presses it flat toward the bottom."""
    if a <= 0.01:
        return
    pts = {}
    for j in range(rows + 1):
        for i in range(cols + 1):
            jx = 0.32 * math.sin(i * 12.9898 + j * 78.233) + 0.1 * math.sin(t * 1.3 + i + j)
            jy = 0.32 * math.sin(i * 39.346 + j * 11.135) + 0.1 * math.cos(t * 1.1 + i * 2 + j)
            px = x0 + (i + jx * (0 < i < cols)) * w / cols
            py = y0 + (j + jy * (0 < j < rows)) * h / rows
            py = y0 + h - (y0 + h - py) * (1 - 0.82 * squash)
            pts[(i, j)] = (px, py)
    path = skia.Path()
    for j in range(rows + 1):
        for i in range(cols + 1):
            if i < cols:
                path.moveTo(*pts[(i, j)])
                path.lineTo(*pts[(i + 1, j)])
            if j < rows:
                path.moveTo(*pts[(i, j)])
                path.lineTo(*pts[(i, j + 1)])
            if i < cols and j < rows and (i + j) % 2 == 0:
                path.moveTo(*pts[(i, j)])
                path.lineTo(*pts[(i + 1, j + 1)])
    c.drawPath(path, P(col, 0.25 * a, stroke=wire * 3.2, blur=4))
    c.drawPath(path, P(col, 0.9 * a, stroke=wire))
    if nodes:
        for (i, j), (px, py) in pts.items():
            c.drawCircle(px, py, wire * 1.4, P("#FFFFFF", a))


def drop(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(0, -30)
    p.cubicTo(20, -4, 26, 8, 26, 18)
    p.cubicTo(26, 34, 14, 40, 0, 40)
    p.cubicTo(-14, 40, -26, 34, -26, 18)
    p.cubicTo(-26, 8, -20, -4, 0, -30)
    c.drawPath(p, rad_paint(-6, 8, 46, ["#E0F7FF", "#38BDF8", "#0284C7"], [0.0, 0.5, 1.0], a))
    c.drawPath(p, P("#FFFFFF", 0.7 * a, stroke=2.5))
    c.restore()


def thermometer(c, x, y, level, a=1.0):
    c.drawRRect(rr(x - 14, y - 100, 28, 170, 14), P("#E2E8F0", 0.92 * a))
    c.drawRRect(rr(x - 14, y - 100, 28, 170, 14), P("#94A3B8", 0.9 * a, stroke=3))
    c.drawCircle(x, y + 76, 26, P("#E2E8F0", 0.95 * a))
    c.drawCircle(x, y + 76, 20, P(REDG, a))
    hh = 20 + 140 * clamp(level)
    c.drawRRect(rr(x - 7, y + 64 - hh, 14, hh + 4, 7), P(REDG, a))


def gauge_icon(c, x, y, level, a=1.0):
    c.drawCircle(x, y, 62, P("#E2E8F0", 0.95 * a))
    c.drawCircle(x, y, 62, P("#94A3B8", 0.9 * a, stroke=4))
    for k in range(7):
        an = math.radians(-210 + k * 40)
        c.drawLine(x + math.cos(an) * 46, y + math.sin(an) * 46, x + math.cos(an) * 56, y + math.sin(an) * 56, P("#475569", a, stroke=3.5))
    an = math.radians(-210 + 240 * clamp(level))
    c.drawLine(x, y, x + math.cos(an) * 44, y + math.sin(an) * 44, P(REDG, a, stroke=6))
    c.drawCircle(x, y, 8, P("#1E293B", a))


def grain(c, x, y, r=9.0, a=1.0, trail=0.0, ang=0.0):
    """A dust grain with a streak behind it (ang = direction of flight in degrees, 0 = to the right)."""
    if a <= 0.01:
        return
    if trail > 1:
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        c.drawLine(x - ca * trail, y - sa * trail, x, y, P("#FFFFFF", 0.35 * a, stroke=r * 1.6, blur=5))
        c.drawLine(x - ca * trail, y - sa * trail, x, y, P("#FFFFFF", 0.9 * a, stroke=r * 0.5))
    add_glow(c, x, y, r * 4, "#FFE9B0", 0.7 * a)
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.6, ["#FFF1CC", "#B7791F", "#5B3A12"], [0.0, 0.5, 1.0], a))


def carrot(c, x, y, ang, ln, wid, a=1.0, col=ORANGE):
    """A carrot-shaped track: wide where the grain went in at (x, y), narrowing to the grain at its tip."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    nx, ny = -sa, ca
    tipx, tipy = x + ca * ln, y + sa * ln
    pts = [(x + nx * wid, y + ny * wid), (x + ca * ln * 0.45 + nx * wid * 0.62, y + sa * ln * 0.45 + ny * wid * 0.62), (tipx, tipy),
           (x + ca * ln * 0.45 - nx * wid * 0.62, y + sa * ln * 0.45 - ny * wid * 0.62), (x - nx * wid, y - ny * wid)]
    poly(c, pts, col, 0.22 * a, blur=8)
    poly(c, pts, col, 0.75 * a)
    poly(c, pts, "#FFF1CC", 0.6 * a, stroke=2.5)
    c.drawCircle(tipx, tipy, wid * 0.32 + 2, P("#3B240C", a))
    c.drawCircle(tipx, tipy, wid * 0.32 + 2, P("#FFE9B0", 0.9 * a, stroke=2))


# ---------------------------------------------------------------------------------------------- the episode
class Aerogel(Mix, EpisodeV2):
    BUILD_NO = 159
    LOOK = 3
    FIRST_SET = "block"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "AEROGEL", "ar_sa": "إيروجل"}
    EMPH = {"en": ["FROZEN", "SOLID", "EMPTY", "DRYING", "CRUSHES", "KISTLER", "GAS", "SURFACE", "FRAGILE", "GLASS", "INSULATION",
                   "HEAT", "COMET", "SIX", "PLATE", "PROBE", "GENTLY", "TINY", "CARROTSHAPED", "TRACK", "THOUSAND", "AEROGEL", "AIR",
                   "NINETYNINE", "LIGHTER", "CONGRATS", "YOURSELF", "NOTHING", "CAREFULLY", "FOLLOW"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الدخان", "المتجمد", "صلب", "فراغ", "ينكمش", "ينشف", "كيستلر", "غاز", "سطح", "هش",
                                                    "الزجاج", "العزل", "الحرارة", "المذنب", "ست", "لوح", "مسبار", "حبة", "الجزرة", "أثرها",
                                                    "آلاف", "الإيروجل", "تسعة", "وأخف", "بألف", "مبروك", "بنفسك", "فاضي", "بحذر", "تابعنا"]]}
    KEYS = {"ar_sa": {
        ("hook", "FROZEN"): "الدخان", ("hook", "SOLID"): "صلب", ("hook", "ALMOST"): "أغلبه", ("hook", "EMPTY"): "فراغ",
        ("break1", "DRYING"): "ينكمش", ("break1", "CRUSHES"): "ينشف", ("break1", "HOW"): "كيف", ("break1", "SPACE"): "الفراغ",
        ("fix1", "1931"): "تسعين", ("fix1", "KISTLER"): "كيستلر", ("fix1", "LIQUID"): "السائل", ("fix1", "GAS"): "غاز",
        ("fix1", "SURFACE"): "سطح", ("fix1", "PULLED"): "يشد", ("fix1", "FLAT"): "الجل",
        ("break2", "FRAGILE"): "هش", ("break2", "GLASS"): "الزجاج", ("break2", "WHERE"): "وين", ("break2", "BREAKS"): "ينكسر",
        ("fix2", "NOTHING"): "يضغط", ("fix2", "PUSHES"): "عليه", ("fix2", "INSULATION"): "العزل", ("fix2", "HEAT"): "الحرارة",
        ("fix2", "CROSS"): "تعدّيه", ("fix2", "AIR"): "الهوا",
        ("break3", "COMET"): "المذنب", ("break3", "DUST"): "غبار", ("break3", "SIX"): "ست", ("break3", "BULLET"): "الرصاصة",
        ("break3", "PLATE"): "لوح", ("break3", "WRECK"): "يكسّره",
        ("fix3", "PROBE"): "مسبار", ("fix3", "FROZEN"): "متجمد", ("fix3", "SLOWED"): "يبطّئ", ("fix3", "GRAIN"): "حبة",
        ("fix3", "HARM"): "يضرها",
        ("break4", "TINY"): "الصغيرة", ("break4", "HIDES"): "تختفي", ("break4", "HAZY"): "الضبابي", ("break4", "FIND"): "تلقاها",
        ("fix4", "LOOK"): "يدورون", ("fix4", "CARROT"): "الجزرة", ("fix4", "TRACK"): "أثرها", ("fix4", "PROBE"): "مسبار",
        ("fix4", "TEN"): "عشرة", ("fix4", "THOUSAND"): "آلاف",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "KEEP"): "تحافظ", ("reveal", "LIQUID"): "السائل", ("reveal", "LEAVE"): "يطلع", ("reveal", "GAS"): "غاز",
        ("reveal", "PULLS"): "يشد", ("reveal", "AEROGEL"): "الإيروجل",
        ("stat", "NINETYNINE"): "تسعة", ("stat", "AIR"): "هوا", ("stat", "THOUSAND"): "بألف", ("stat", "LIGHTER"): "وأخف",
        ("stat", "GLASS"): "الزجاج",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SCIENTIST"): "عالم", ("tag", "CARRYING"): "يشيل", ("tag", "NOTHING"): "فاضي", ("tag", "CAREFULLY"): "بحذر"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: rust-fighting spray"),
                   "stat": [("99.8%", "AIR"), ("1,000×", "LIGHTER THAN GLASS")],
                   "L": {"name": "AEROGEL", "frozenc": "FROZEN SMOKE", "solidc": "A REAL SOLID", "emptyc": "ALMOST ALL EMPTY SPACE",
                         "netl": "SOLID NET", "airl": "EMPTY SPACE", "jellyc": "DRYING CRUSHES A GEL", "howc": "HOW DO YOU KEEP THE SPACE?",
                         "kistc": "1931: SAMUEL KISTLER", "gasc": "LIQUID TO GAS, NO SURFACE", "flatc": "NOTHING PULLS THE GEL FLAT",
                         "surfl": "SURFACE", "netw": "GEL NET", "gasl": "GAS", "fragc": "AS FRAGILE AS GLASS",
                         "wherec": "WHERE DO YOU USE SOMETHING THAT BREAKS?", "nopushc": "WHERE NOTHING PUSHES IT", "insc": "LIKE INSULATION",
                         "heatc": "HEAT STRUGGLES TO CROSS", "flamel": "HEAT", "flowerl": "STAYS COOL", "cometc": "COMET DUST: 6X A BULLET",
                         "platec": "A HARD PLATE WOULD WRECK IT", "bulletl": "RIFLE BULLET", "dustl": "COMET DUST", "platel": "HARD PLATE",
                         "probec": "A COMET-DUST PROBE", "holdc": "HELD OUT FROZEN SMOKE", "slowc": "IT SLOWS EACH GRAIN GENTLY",
                         "tinyc": "A TINY GRAIN HIDES INSIDE", "findc": "HOW DO YOU FIND IT?", "trackc": "LOOK FOR THE CARROT-SHAPED TRACK",
                         "tenc": "OVER 10,000 GRAINS HOME", "trackl": "TRACK", "grainl": "GRAIN", "rv1": "LET THE LIQUID LEAVE AS GAS",
                         "rv2": "NOTHING PULLS THE NET FLAT", "rv3": "AEROGEL = AIR JELLY", "sci": "A SCIENTIST SOMEWHERE",
                         "carryc": "CARRIES ALMOST NOTHING", "carefulc": "VERY CAREFULLY", "dots": "500 DOTS: 499 AIR, 1 SOLID",
                         "glassl": "GLASS", "aerol": "AEROGEL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: بخاخ يحارب الصدأ"),
                      "stat": [("99.8%", "هوا"), ("1,000×", "أخف من الزجاج")],
                      "L": {"name": "إيروجل", "frozenc": "الدخان المتجمد", "solidc": "جسم صلب حقيقي", "emptyc": "أغلبه فراغ",
                            "netl": "شبكة صلبة", "airl": "فراغ", "jellyc": "التجفيف يكسر الجل", "howc": "كيف تحافظ على الفراغ؟",
                            "kistc": "1931: كيستلر", "gasc": "السائل لغاز بدون سطح", "flatc": "ما يشد شي الجل",
                            "surfl": "سطح", "netw": "شبكة الجل", "gasl": "غاز", "fragc": "هش مثل الزجاج",
                            "wherec": "وين تستخدم شي ينكسر؟", "nopushc": "مكان ما يضغط عليه شي", "insc": "مثل العزل",
                            "heatc": "الحرارة تصعب تعدّيه", "flamel": "حرارة", "flowerl": "يبقى بارد", "cometc": "أسرع من الرصاصة 6 مرات",
                            "platec": "لوح صلب يكسّره", "bulletl": "رصاصة", "dustl": "غبار المذنب", "platel": "لوح صلب",
                            "probec": "مسبار غبار المذنب", "holdc": "فتح لوح دخان متجمد", "slowc": "يبطّئ كل حبة بلطف",
                            "tinyc": "حبة صغيرة تختفي جوا", "findc": "كيف تلقاها؟", "trackc": "دوّر على أثر الجزرة",
                            "tenc": "أكثر من 10,000 حبة", "trackl": "الأثر", "grainl": "حبة", "rv1": "السائل يطلع غاز",
                            "rv2": "ما يشد شي الشبكة", "rv3": "إيروجل = جل هوا", "sci": "عالم في مكان ما",
                            "carryc": "يشيل شي شبه فاضي", "carefulc": "بحذر شديد", "dots": "500 نقطة: 499 هوا و1 صلبة",
                            "glassl": "زجاج", "aerol": "إيروجل"}}}
    CAMS = {"break1": ((540, 960, 1.02), (540, 955, 1.07))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "frozen": ("hook", "FROZEN", 0.05), "solid": ("hook", "SOLID", 0.4), "almost": ("hook", "ALMOST", 0.7), "empty": ("hook", "EMPTY", 0.9),
            "dry": ("break1", "DRYING", 0.15), "crush": ("break1", "CRUSHES", 0.3), "how": ("break1", "HOW", 0.75), "space": ("break1", "SPACE", 0.9),
            "year": ("fix1", "1931", 0.1), "kist": ("fix1", "KISTLER", 0.3), "liquid": ("fix1", "LIQUID", 0.45), "gas": ("fix1", "GAS", 0.55),
            "surface": ("fix1", "SURFACE", 0.7), "pulled": ("fix1", "PULLED", 0.85), "flat": ("fix1", "FLAT", 0.95),
            "fragile": ("break2", "FRAGILE", 0.15), "glass2": ("break2", "GLASS", 0.35), "where": ("break2", "WHERE", 0.6), "breaks": ("break2", "BREAKS", 0.9),
            "nothing": ("fix2", "NOTHING", 0.2), "pushes": ("fix2", "PUSHES", 0.35), "insul": ("fix2", "INSULATION", 0.5), "heat": ("fix2", "HEAT", 0.7),
            "cross": ("fix2", "CROSS", 0.85), "air2": ("fix2", "AIR", 0.95),
            "comet": ("break3", "COMET", 0.15), "dust": ("break3", "DUST", 0.25), "six": ("break3", "SIX", 0.45), "bullet": ("break3", "BULLET", 0.65),
            "plate": ("break3", "PLATE", 0.82), "wreck": ("break3", "WRECK", 0.92),
            "probe": ("fix3", "PROBE", 0.1), "frozen3": ("fix3", "FROZEN", 0.4), "slowed": ("fix3", "SLOWED", 0.6), "grain3": ("fix3", "GRAIN", 0.75),
            "harm": ("fix3", "HARM", 0.95),
            "tiny": ("break4", "TINY", 0.15), "hides": ("break4", "HIDES", 0.4), "hazy": ("break4", "HAZY", 0.6), "find": ("break4", "FIND", 0.92),
            "look": ("fix4", "LOOK", 0.1), "carrot": ("fix4", "CARROT", 0.25), "track": ("fix4", "TRACK", 0.4), "probe4": ("fix4", "PROBE", 0.65),
            "ten": ("fix4", "TEN", 0.85), "thousand": ("fix4", "THOUSAND", 0.9),
            "follow": ("cta", "FOLLOW", 0.1),
            "keep": ("reveal", "KEEP", 0.05), "liquid5": ("reveal", "LIQUID", 0.2), "leave": ("reveal", "LEAVE", 0.35), "gas5": ("reveal", "GAS", 0.5),
            "pulls": ("reveal", "PULLS", 0.65), "aero": ("reveal", "AEROGEL", 0.85),
            "s1": ("stat", "NINETYNINE", 0.15), "air6": ("stat", "AIR", 0.5), "s2": ("stat", "THOUSAND", 0.7), "lighter": ("stat", "LIGHTER", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "sci": ("tag", "SCIENTIST", 0.2), "carry": ("tag", "CARRYING", 0.45), "nothing6": ("tag", "NOTHING", 0.7), "careful": ("tag", "CAREFULLY", 0.95)})
        T["crush"] = max(T["crush"], T["dry"] + 0.5)
        T["how"] = max(T["how"], T["crush"] + 0.9, s("break1") + 2.4)
        T["kist"] = max(T["kist"], T["year"] + 0.6)
        T["gas"] = max(T["gas"], T["kist"] + 0.5)
        T["surface"] = max(T["surface"], T["gas"] + 0.6)
        T["pulled"] = max(T["pulled"], T["surface"] + 0.9)
        T["fix1end"] = min(T["flat"] + 1.0, s("break2") - 0.5) if T["flat"] > T["pulled"] else min(T["pulled"] + 1.2, s("break2") - 0.5)
        T["glass2"] = max(T["glass2"], T["fragile"] + 0.5)
        T["where"] = max(T["where"], T["glass2"] + 0.6, s("break2") + 2.4)
        T["pushes"] = max(T["pushes"], T["nothing"] + 0.4)
        T["insul"] = max(T["insul"], T["pushes"] + 0.5)
        T["heat"] = max(T["heat"], T["insul"] + 0.7)
        T["cross"] = max(T["cross"], T["heat"] + 0.6)
        T["fix2end"] = min(T["cross"] + 1.4, s("break3") - 0.5)
        T["dust"] = max(T["dust"], T["comet"] + 0.3)
        T["six"] = max(T["six"], T["dust"] + 0.6)
        T["plate"] = max(T["plate"], T["six"] + 1.2, s("break3") + 3.0)
        T["wreck"] = max(T["wreck"], T["plate"] + 0.5)
        T["frozen3"] = max(T["frozen3"], T["probe"] + 0.6)
        T["slowed"] = max(T["slowed"], T["frozen3"] + 0.7)
        T["harm"] = max(T["harm"], T["slowed"] + 1.2, s("fix3") + 3.8)
        T["fix3end"] = min(T["harm"] + 1.0, s("break4") - 0.5)
        T["hides"] = max(T["hides"], T["tiny"] + 0.6)
        T["hazy"] = max(T["hazy"], T["hides"] + 0.6)
        T["find"] = max(T["find"], T["hazy"] + 0.9, s("break4") + 2.8)
        T["carrot"] = max(T["carrot"], T["look"] + 0.6)
        T["track"] = max(T["track"], T["carrot"] + 0.5)
        T["thousand"] = max(T["thousand"], T["track"] + 1.4, s("fix4") + 4.2)
        T["fix4end"] = min(T["thousand"] + 0.9, e("fix4") - 0.2)
        T["liquid5"] = max(T["liquid5"], T["keep"] + 0.5)
        T["gas5"] = max(T["gas5"], T["liquid5"] + 0.8)
        T["pulls"] = max(T["pulls"], T["gas5"] + 0.8)
        T["aero"] = max(T["aero"], T["pulls"] + 1.2)
        T["s1"] = max(T["s1"], s("stat") + 0.5)
        T["s2"] = max(T["s2"], T["s1"] + 1.2)
        T["carry"] = max(T["carry"], T["sci"] + 0.6)
        T["careful"] = max(T["careful"], T["carry"] + 1.0)
        for lab, ph, d in (("break1", "block", 1), ("fix1", "chamber", -1), ("break2", "heat", 1), ("break3", "comet", -1),
                           ("break4", "track", 1), ("cta", "block", -1), ("reveal", "block", 1), ("stat", "stat", -1),
                           ("closer", "block", 1), ("tag", "carry", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["where"], T["fix2end"]), (T["wreck"], T["fix3end"]), (T["find"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["surface"], 0.3, 4), (T["where"] - 0.1, 0.3, 5), (T["cross"], 0.3, 4),
                       (T["plate"], 0.4, 7), (T["slowed"], 0.3, 4), (T["find"] - 0.1, 0.3, 5), (T["thousand"], 0.3, 4),
                       (T["s1"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: block (hook, break1, cta, reveal, closer)
    def draw_block(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "reveal", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
        c.save()
        c.translate(540, 800)
        c.scale(k, k)
        c.translate(-540, -800)
        if ph == "hook":
            haze_block(c, 500, 800, 400, 320, a=min(1.0, k * 1.5), t=t, glow=0.6)
            lk = e_back(prog(t, T["solid"] - 0.3, T["solid"] + 0.3))
            lens(c, 610, 850, 190 * lk, t, a=clamp(lk * 1.5), holes=prog(t, T["almost"] - 0.1, T["almost"] + 0.5))
        elif ph == "break1":
            u = e_io(prog(t, T["dry"] - 0.2, T["crush"] + 0.5))                       # the wet gel dries ...
            sq = e_io(prog(t, T["crush"], T["crush"] + 0.9))                          # ... and sinks under its own weight
            hh, ww = lerp(320, 100, sq), lerp(400, 480, sq)
            haze_block(c, 505, 960 - hh / 2, ww, hh, t=t, gel=1 - u, glow=0.55 * (1 - sq), dx=lerp(70, 44, sq), dy=lerp(48, 20, sq), seed=3)
            c.drawRRect(rr(110, 960, 860, 24, 12), P("#475A8C", 0.9))
            dk = prog(t, T["dry"] - 0.1, T["dry"] + 0.4) * (1 - prog(t, T["crush"] + 0.2, T["crush"] + 0.8))
            for i in range(6):
                y_ = 690 + ((t * 170 + i * 97) % 250)
                drop(c, 340 + 66 * i + 10 * math.sin(i * 2.3), y_, 0.45, dk * (1 - (y_ - 690) / 330.0))
            pk = prog(t, T["crush"] - 0.15, T["crush"] + 0.25) * (1 - prog(t, T["crush"] + 0.9, T["crush"] + 1.3))
            for ax_ in (400, 610):
                arrow(c, ax_, 560 + 40 * sq, ax_, 690 + 80 * sq, ORANGE, pk, 16)
            self.q(c, t, T["how"], 800, 620, 150)
        elif ph == "cta":
            fy = 800 + 10 * math.sin(t * 2.2)
            haze_block(c, 500, fy, 400, 320, t=t, glow=0.7 + 0.2 * math.sin(t * 3))
            for dx, dy, ss, ph_ in ((-390, -300, 1.0, 0.0), (400, -330, 0.8, 1.7), (-360, 300, 0.7, 3.1), (390, 320, 0.9, 2.2)):
                star4(c, 540 + dx, 800 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        elif ph == "reveal":
            nx0, ny0, nw, nh = 240, 600, 600, 400
            ka = e_back(prog(t, s("reveal") + 0.05, s("reveal") + 0.5))
            ap = e_io(prog(t, T["aero"] - 0.2, T["aero"] + 0.6))
            na = min(1.0, ka * 1.5) * (1 - ap)
            lq = 1 - e_io(prog(t, T["leave"] - 0.1, T["leave"] + 1.2))
            if na > 0.01:
                v2.glass(c, nx0 - 36, ny0 - 36, nw + 72, nh + 72, r=34, a=na)
                c.drawRRect(rr(nx0 - 20, ny0 - 20, nw + 40, nh + 40, 24), P("#38BDF8", 0.30 * lq * na))
                cols, rows = 6, 4
                for j in range(rows):
                    for i in range(cols):
                        cx_, cy_ = nx0 + (i + 0.5) * nw / cols, ny0 + (j + 0.5) * nh / rows
                        drop(c, cx_, cy_ - 6, 0.5 * (0.5 + 0.5 * lq), na * lq)
                        gp = prog(t, T["leave"] + 0.07 * (i + j), T["leave"] + 0.07 * (i + j) + 1.5)
                        if 0 < gp < 1:
                            c.drawCircle(cx_ + 10 * math.sin(gp * 6 + i), cy_ - 190 * gp, 18 + 34 * gp,
                                         P("#DCEBFF", 0.55 * math.sin(math.pi * gp) * na, blur=14))
                net(c, nx0, ny0, nw, nh, cols, rows, a=na, wire=3.6, t=t)
                pa = prog(t, T["pulls"] - 0.1, T["pulls"] + 0.3) * (1 - prog(t, T["pulls"] + 1.1, T["pulls"] + 1.5))
                for ax_ in (nx0 + 90, nx0 + 300, nx0 + 510):
                    arrow(c, ax_, ny0 - 6, ax_, ny0 + 100, CYAN, pa * na, 14)
                xmark(c, 540, ny0 + 50, e_back(prog(t, T["pulls"] + 0.1, T["pulls"] + 0.4)) * (1 - prog(t, T["pulls"] + 1.1, T["pulls"] + 1.5)),
                      na, size=56, lw=13)
            if ap > 0.01:
                haze_block(c, 500, 800, 400, 320, a=ap, t=t, glow=0.7)
        else:
            v2.flame(c, 505, 1004, 64, 170, t, 0.9, 5, 270)
            haze_block(c, 505, 770, 400, 300, t=t, glow=0.95)
            v2.flame(c, 505, 1004, 50, 90, t, 0.7, 7, 270)
            burner(c, 505, 1004)
            flower(c, 540, 600, 54, 1.0, rot=t * 14)
            for dx, dy, ss, ph_ in ((-390, -230, 1.0, 0.0), (400, -260, 0.8, 1.7), (-360, 230, 0.7, 3.1), (400, 250, 0.9, 2.2)):
                star4(c, 540 + dx, 770 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_block(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("frozenc", s("hook") + 0.1, CYAN, 50), ("solidc", T["solid"] - 0.1, GOLD, 50), ("emptyc", T["almost"] - 0.1, VIO, 44)],
                     s("break1") - 0.1)
            ax, ay = self.sc(tw, 552, 744)
            self.lab(ax, ay, ax - 250, ay - 120, "netl", T["solid"] + 0.4, T["almost"] + 0.6, accent=WARN, size=32)
            bx, by = self.sc(tw, 647, 888)
            self.lab(bx, by, bx + 150, by + 200, "airl", T["almost"] + 0.3, s("break1") - 0.2, accent=CYAN, size=32)
        elif ph == "break1":
            self.seq([("jellyc", s("break1") + 0.1, WARN, 48), ("howc", T["how"] - 0.4, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, VIO, 46), ("rv2", T["pulls"] - 0.3, GOLD, 44), ("rv3", T["aero"], CYAN, 48)], s("stat") - 0.1)
            self.badge("check", T["aero"] + 0.2, s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: chamber (fix1)
    def draw_chamber(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 820), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        k0 = e_back(prog(t, s("fix1") - 0.12, s("fix1") + 0.35))
        a0 = min(1.0, k0 * 1.5)
        px, py, pw, ph_ = 210, 650, 660, 480
        ymid = py + ph_ / 2.0
        c.save()
        c.translate(540, ymid)
        c.scale(k0, k0)
        c.translate(-540, -ymid)
        v2.glass(c, px, py, pw, ph_, r=40, a=a0)
        c.drawRRect(rr(px + 14, py + 14, pw - 28, ph_ - 28, 30), lin_paint(0, py, 0, py + ph_, ["#16224F", "#0E1636"], None, 0.9 * a0))
        liq = 1 - e_io(prog(t, T["gas"] - 0.1, T["gas"] + 1.4))
        ys = py + 74
        c.drawRRect(rr(px + 22, ys, pw - 44, ph_ - 96, 22),
                    lin_paint(0, ys, 0, py + ph_, [("#38BDF8", 0.5 * liq * a0), ("#0369A1", 0.62 * liq * a0)], None))
        sl = a0 * (1 - prog(t, T["gas"] - 0.1, T["gas"] + 0.5))
        if sl > 0.02:
            wp = skia.Path()
            for i in range(21):
                xx, yy = px + 22 + i * (pw - 44) / 20.0, ys + 5 * math.sin(i * 0.9 + t * 3)
                wp.moveTo(xx, yy) if i == 0 else wp.lineTo(xx, yy)
            c.drawPath(wp, P("#FFFFFF", 0.9 * sl, stroke=6))
            for ax_ in (px + 150, px + 330, px + 510):
                arrow(c, ax_, ys + 14, ax_, ys + 96, "#FFFFFF", sl * 0.9, 9)
        net(c, px + 60, py + 110, pw - 120, ph_ - 190, 7, 4, a=a0, wire=3.4, t=t)
        gz = e_io(prog(t, T["gas"], T["gas"] + 1.2))
        if gz > 0.01:
            rng = random.Random(7)
            for i in range(11):
                fx_, fy_ = rng.random(), rng.random()
                gx = px + 60 + (pw - 120) * (0.05 + 0.9 * fx_)
                gy = py + 90 + (ph_ - 160) * (0.1 + 0.8 * ((fy_ - t * 0.04 * (1 + i % 3)) % 1.0))
                rad = 26 + 24 * rng.random()
                c.drawCircle(gx, gy, rad, P("#E6F0FF", 0.24 * gz * a0, blur=rad * 0.9))
        xs_ = e_back(prog(t, T["surface"], T["surface"] + 0.35))
        if xs_ > 0.01:
            dashed(c, px + 22, ys, px + pw - 22, ys, "#FFFFFF", 4, 14, 10, 0.0, 0.5 * xs_)
            xmark(c, 540, ys + 2, xs_, 1.0, size=44, lw=11)
        c.restore()
        heat = e_io(prog(t, T["kist"] - 0.2, T["gas"]))
        thermometer(c, 112, 890, heat, a0)
        gauge_icon(c, 968, 890, heat, a0)
        c.restore()
        self.foot(c)

    def ui_chamber(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("kistc", s("fix1") + 0.1, GOLD, 48), ("gasc", T["gas"] - 0.3, CYAN, 46), ("flatc", T["pulled"] - 0.3, GREEN, 46)], s("break2") - 0.1)
        ax, ay = self.sc(tw, 800, 724)
        self.lab(ax, ay, ax - 20, ay - 100, "surfl", T["liquid"], T["gas"] + 0.2, accent=CYAN, size=32)
        bx, by = self.sc(tw, 420, 880)
        self.lab(bx, by, bx - 130, by + 280, "netw", T["kist"] + 0.2, T["pulled"] - 0.2, accent=WARN, size=32)
        gx, gy = self.sc(tw, 640, 820)
        self.lab(gx, gy, gx + 130, gy + 340, "gasl", T["gas"] + 0.5, T["flat"] + 0.4, accent=GREEN, size=32)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: heat (break2, fix2)
    def draw_heat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s(ph) - 0.12, s(ph) + 0.35)) if ph == "break2" else 1.0
        c.save()
        c.translate(540, 820)
        c.scale(k0, k0)
        c.translate(-540, -820)
        if ph == "break2":
            push = e_io(prog(t, T["fragile"] - 0.5, T["fragile"] + 0.2))
            cr = e_io(prog(t, T["fragile"] + 0.1, T["glass2"] + 0.8))
            br = e_io(prog(t, T["breaks"] - 0.1, T["breaks"] + 0.5))
            back = e_io(prog(t, T["breaks"] + 0.2, T["breaks"] + 0.7))
            split_block(c, 500, 840, br, t, crack=cr)
            finger(c, lerp(1250, 752, push) + 330 * back, 840, 0.0, 0.62, clamp(k0 * 1.5), t=t)
            goblet(c, 150, 700, e_back(prog(t, T["glass2"] - 0.1, T["glass2"] + 0.4)), crack=cr)
            self.q(c, t, T["where"], 860, 640, 150)
        else:
            hz = e_back(prog(t, s("fix2") + 0.05, s("fix2") + 0.5))
            fl = e_io(prog(t, T["heat"] - 0.7, T["heat"] - 0.1))
            haze_block(c, 500, 800, 400, 300, a=min(1.0, hz * 1.5), t=t, glow=0.5, seed=5)
            npush = prog(t, T["nothing"] - 0.1, T["nothing"] + 0.3) * (1 - prog(t, T["insul"] - 0.2, T["insul"] + 0.2))
            for sx_, ex_ in ((130, 270), (950, 810)):
                arrow(c, sx_, 800, ex_, 800, "#FFFFFF", 0.9 * npush, 16)
                xmark(c, (sx_ + ex_) / 2.0, 800, e_back(npush), 1.0, size=40, lw=11)
            if fl > 0.01:
                v2.flame(c, 505, 1010, 90, 150, t, fl, 3, 270)
                burner(c, 505, 1010, fl)
                for i in range(4):
                    u = (t * 0.8 + i * 0.25) % 1.0
                    x_, y_ = 410 + 66 * i, 985 - 60 * u
                    cc = P(ORANGE, 0.9 * (1 - u) * fl, stroke=7)
                    c.drawLine(x_ - 18, y_ + 10, x_, y_ - 8, cc)
                    c.drawLine(x_, y_ - 8, x_ + 18, y_ + 10, cc)
                fk = e_back(prog(t, T["heat"], T["heat"] + 0.4))
                flower(c, 535, 612, 50 * fk, 1.0, rot=t * 10)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_heat(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("fragc", s("break2") + 0.1, WARN, 48), ("wherec", T["where"] - 0.4, WARN, 40)], s("fix2") - 0.1)
            self.badge("alert", T["breaks"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["breaks"], 1.0)
        else:
            self.seq([("nopushc", s("fix2") + 0.1, CYAN, 46), ("insc", T["insul"] - 0.2, GOLD, 48), ("heatc", T["heat"] - 0.2, GREEN, 46)],
                     s("break3") - 0.1)
            ax, ay = self.sc(tw, 505, 1000)
            self.lab(ax, ay, ax - 250, ay + 150, "flamel", T["heat"] - 0.2, T["air2"] + 0.4, accent=ORANGE, size=32)
            bx, by = self.sc(tw, 535, 612)
            self.lab(bx, by, bx + 270, by - 70, "flowerl", T["cross"], T["air2"] + 0.6, accent=PINK, size=32)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: comet (break3, fix3)
    def draw_comet(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 820), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s(ph) - 0.12, s(ph) + 0.35)) if ph == "break3" else 1.0
        px, py, pw, ph_ = 90, 640, 900, 540
        ymid = py + ph_ / 2.0
        c.save()
        c.translate(540, ymid)
        c.scale(k0, k0)
        c.translate(-540, -ymid)
        v2.glass(c, px, py, pw, ph_, r=34)
        c.drawRRect(rr(px + 16, py + 16, pw - 32, ph_ - 32, 24), lin_paint(0, py, 0, py + ph_, ["#14204A", "#0A1230"], None, 0.95))
        if ph == "break3":
            t0 = s("break3") + 0.45
            ya, yb_ = 800, 940                                      # two lanes: the bullet above, the comet grain below
            for y_ in (ya, yb_):
                dashed(c, 140, y_, 830, y_, "#FFFFFF", 3, 12, 12, -t * 30, 0.25)
            self.say(c, "bulletl", 330, ya - 34, 30, "#E2E8F0")
            self.say(c, "dustl", 330, yb_ - 34, 30, "#E2E8F0")
            hit = T["plate"] + 0.1
            pa = e_back(prog(t, T["plate"] - 0.5, T["plate"] - 0.1))
            plate_slab(c, 880, 700, 80, 440, dmg=prog(t, hit, hit + 0.5), shat=e_io(prog(t, T["wreck"] - 0.1, T["wreck"] + 0.7)), a=pa, hit_y=yb_)
            bk = e_back(prog(t, t0, t0 + 0.3))
            bx = 150 + 167.0 * max(0.0, t - t0)
            bullet_icon(c, bx, ya, 1.0, clamp(bk * 1.5) * (1 - prog(bx, 730, 790)))
            if t0 <= t <= hit + 0.02:                               # the grain makes a flight every 1.5 s, the last one ends at the plate
                n = math.floor((t - (hit - 0.65)) / 1.5)
                u = (t - (hit - 0.65 + 1.5 * n)) / 0.65
                if 0.0 <= u <= 1.0:
                    grain(c, 150 + 690 * u, yb_, 9, clamp(bk * 1.5), trail=170, ang=0)
            sp = prog(t, hit, hit + 0.7)
            if 0 < sp < 1:
                for i in range(9):
                    an = math.radians(180 + (i - 4) * 17)
                    r0, r1 = 20 + 90 * sp, 50 + 150 * sp
                    c.drawLine(840 + math.cos(an) * r0, yb_ + math.sin(an) * r0, 840 + math.cos(an) * r1, yb_ + math.sin(an) * r1,
                               P("#FFE9B0", 1 - sp, stroke=5))
        else:
            hold = e_back(prog(t, s("fix3") + 0.05, s("fix3") + 0.55))
            ha = clamp(hold * 1.5)
            sx0, sy0, sw, sh = 200, 720, 700, 280
            c.drawRRect(rr(534, 996, 32, 84, 8), P("#94A3B8", ha))
            probe_body(c, 550, 1108, hold)
            c.drawRRect(rr(sx0, sy0, sw, sh, 26), lin_paint(sx0, sy0, sx0 + sw, sy0 + sh,
                                                                 [("#D8EEFF", 0.5 * ha), ("#9CCBFF", 0.4 * ha), ("#6FA8F0", 0.4 * ha)], [0.0, 0.55, 1.0]))
            rng = random.Random(9)
            for i in range(10):
                rad = 14 + 22 * rng.random()
                c.drawCircle(sx0 + sw * (0.1 + 0.8 * rng.random()), sy0 + sh * (0.12 + 0.76 * rng.random()), rad, P("#FFFFFF", 0.14 * ha, blur=rad * 0.8))
            c.drawRRect(rr(sx0, sy0, sw, sh, 26), P("#FFFFFF", 0.8 * ha, stroke=4))
            for i, (gy, depth) in enumerate(((790, 250.0), (860, 340.0), (930, 430.0))):
                u = (t - (T["slowed"] - 0.8 + 0.55 * i)) / 1.15
                if u <= 0:
                    continue
                u = min(u, 1.0)
                if u < 0.08:
                    gx, speed = 100 + (sx0 - 100) * (u / 0.08), 1.0
                else:
                    v = (u - 0.08) / 0.92
                    gx, speed = sx0 + depth * (1 - (1 - v) ** 2.4), (1 - v) ** 1.5
                if gx > sx0 + 4:
                    carrot(c, sx0, gy, 0.0, gx - sx0, 15, a=0.9)
                grain(c, gx, gy, 9, 1.0, trail=160 * speed, ang=0)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_comet(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("cometc", s("break3") + 0.1, ORANGE, 46), ("platec", T["plate"] - 0.3, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["wreck"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["wreck"], 1.0)
        else:
            self.seq([("probec", s("fix3") + 0.1, CYAN, 46), ("holdc", T["frozen3"] - 0.2, GOLD, 46), ("slowc", T["slowed"] - 0.2, GREEN, 46)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: track (break4, fix4)
    def draw_track(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 820), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s(ph) - 0.12, s(ph) + 0.35)) if ph == "break4" else 1.0
        bx, by, bw, bh = 520, 860, 600, 400
        c.save()
        c.translate(540, by)
        c.scale(k0, k0)
        c.translate(-540, -by)
        haze_block(c, bx, by, bw, bh, a=min(1.0, k0 * 1.5), t=t, glow=0.7, dx=70, dy=48, seed=4)
        if ph == "break4":
            gx, gy = 560, 850
            gk = e_back(prog(t, T["tiny"] - 0.1, T["tiny"] + 0.35))
            hide = e_io(prog(t, T["hides"] - 0.1, T["hides"] + 0.8))
            grain(c, gx, gy, 10, gk * (1 - 0.93 * hide))
            c.drawCircle(gx, gy, 34 + 6 * math.sin(t * 5), P(CYAN, 0.8 * gk * (1 - hide), stroke=4))
            if hide > 0.01:
                c.drawCircle(gx, gy, 100, P("#E6F4FF", 0.55 * hide, blur=40))
            lk = e_back(prog(t, T["hazy"] - 0.2, T["hazy"] + 0.3))
            if lk > 0.01:
                lens(c, 430 + 220 * (0.5 + 0.5 * math.sin((t - T["hazy"]) * 1.5)), 880, 120 * lk, t, a=clamp(lk * 1.5))
            self.q(c, t, T["find"], 860, 620, 150)
        else:
            ck = e_io(prog(t, T["carrot"] - 0.1, T["carrot"] + 0.8))
            many = prog(t, T["thousand"] - 0.3, T["thousand"] + 1.2)
            rng = random.Random(11)
            for i in range(26):
                yy, ln, an, w_ = 690 + 340 * rng.random(), 90 + 230 * rng.random(), rng.uniform(-10, 10), 10 + 8 * rng.random()
                kk = e_back(clamp(many * 1.6 - 0.9 * (i / 26.0)))
                if kk > 0.01 and abs(yy - 862) > 50:
                    carrot(c, 222, yy, an, ln * kk, w_, a=clamp(kk * 1.5), col=ORANGE)
            carrot(c, 222, 862, -2, 338 * ck, 38, a=clamp(ck * 2), col=GOLD)
            grain(c, 222 + 338 * ck, 862 - 12 * ck, 10, clamp(ck * 2))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_track(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("tinyc", s("break4") + 0.1, CYAN, 46), ("findc", T["find"] - 0.3, WARN, 48)], s("fix4") - 0.1)
            self.badge("alert", T["find"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["find"], 1.0)
        else:
            self.seq([("trackc", s("fix4") + 0.1, GOLD, 42), ("tenc", T["ten"] - 0.2, GREEN, 48)], s("cta") - 0.12)
            ax, ay = self.sc(tw, 262, 860)
            self.lab(ax, ay, ax + 40, ay - 190, "trackl", T["track"], T["ten"] - 0.2, accent=GOLD, size=32)
            bx, by = self.sc(tw, 560, 850)
            self.lab(bx, by, bx + 100, by + 190, "grainl", T["track"] + 0.3, T["ten"] - 0.2, accent=ORANGE, size=32)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (99.8 percent air, a thousand times lighter)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k1 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        px, py, pw, ph_ = 90, 640, 900, 540
        ymid = py + ph_ / 2.0
        c.save()
        c.translate(540, ymid)
        c.scale(k1, k1)
        c.translate(-540, -ymid)
        v2.glass(c, px, py, pw, ph_, r=34)
        c.drawRRect(rr(px + 16, py + 16, pw - 32, ph_ - 32, 24), lin_paint(0, py, 0, py + ph_, ["#16224F", "#0B1030"], None, 0.95))
        # 500 dots: 499 are air, one is solid
        da = e_io(prog(t, T["s1"] - 0.2, T["s1"] + 1.3))
        cols, rows = 50, 10
        x0, y0, dxs, dys = px + 60, py + 60, (pw - 120) / (cols - 1.0), 18.0
        for j in range(rows):
            for i in range(cols):
                if (i, j) == (33, 4):
                    continue
                u = clamp(da * 2.4 - 1.4 * (i / float(cols)))
                if u > 0.01:
                    c.drawCircle(x0 + i * dxs, y0 + j * dys, 4.4 * u, P("#7DD3FC", 0.6 * u))
        gk = e_back(prog(t, T["air6"], T["air6"] + 0.4))
        if gk > 0.01:
            gx, gy = x0 + 33 * dxs, y0 + 4 * dys
            add_glow(c, gx, gy, 46 * gk, GOLD, 0.8)
            c.drawCircle(gx, gy, 10 * gk, P(GOLD))
            c.drawCircle(gx, gy, 10 * gk, P("#FFFFFF", 0.9, stroke=2.5))
        # a seesaw: glass goes down, aerogel goes up
        sa2 = e_back(prog(t, T["s2"] - 0.5, T["s2"] - 0.1))
        if sa2 > 0.01:
            ta = e_io(prog(t, T["s2"] - 0.1, T["s2"] + 1.0))
            poly(c, [(500, 1172), (580, 1172), (540, 1104)], "#94A3B8", clamp(sa2))
            c.save()
            c.translate(540, 1096)
            c.rotate(-9.0 * ta)
            al = clamp(sa2)
            c.drawRRect(rr(-330, -10, 660, 20, 10), lin_paint(-330, 0, 330, 0, ["#CBD5E1", "#94A3B8"], None, al))
            c.drawRRect(rr(-300, -112, 112, 102, 12), lin_paint(-300, -112, -188, -10, [("#A5F3FC", 0.85 * al), ("#0E7490", 0.9 * al)], None))
            c.drawRRect(rr(-300, -112, 112, 102, 12), P("#FFFFFF", 0.8 * al, stroke=3))
            haze_block(c, 244, -61, 112, 102, a=al, t=t, glow=0.4, dx=26, dy=18)
            c.restore()
        c.restore()
        c.restore()
        self.foot(c)

    def ui_stat(self, c, t, tw):
        T, s = self.T, self.tl.s
        # no chips here: the two stat cards sit where the chips go
        ax, ay = self.sc(tw, 675, 772)
        self.lab(ax, ay, 540, ay + 150, "dots", T["air6"] + 0.1, T["s2"] - 0.25, accent=GOLD, size=30)
        gx, gy = self.sc(tw, 290, 1074)
        self.lab(gx, gy, gx + 10, gy - 120, "glassl", T["s2"] + 0.4, s("closer") - 0.1, accent=CYAN, size=32)
        hx, hy = self.sc(tw, 772, 998)
        self.lab(hx, hy, hx - 10, hy - 110, "aerol", T["s2"] + 0.5, s("closer") - 0.1, accent=VIO, size=32)

    # ------------------------------------------------------------------ set: carry (tag)
    def draw_carry(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        c.save()
        c.translate(540, 920)
        c.scale(k, k)
        c.translate(-540, -920)
        wob = prog(t, T["carry"], T["carry"] + 0.5)
        c.save()
        c.translate(2.2 * math.sin(t * 17) * wob, 1.6 * math.sin(t * 13) * wob)
        for sx_ in (-1, 1):                                       # two arms in lab-coat sleeves, a hand under each end of the tray
            xs0, xh = (-70, 160) if sx_ < 0 else (900, 720)
            c.drawRRect(rr(xh, 948, 210, 86, 43), lin_paint(0, 948, 0, 1034, [SKIN_L, SKIN, SKIN_D], [0.0, 0.45, 1.0], 1.0))
            c.drawRRect(rr(xs0, 934, 250, 120, 36), P("#E8EEF8"))
            c.drawRRect(rr(xs0, 934, 250, 120, 36), P("#94A3B8", 0.8, stroke=3))
        c.drawRRect(rr(160, 930, 760, 34, 14), lin_paint(0, 930, 0, 964, ["#CBD5E1", "#64748B"], None, 1.0))
        c.drawRRect(rr(160, 930, 760, 34, 14), P("#FFFFFF", 0.6, stroke=3))
        haze_block(c, 520, 868, 150, 110, t=t, glow=0.7, dx=34, dy=24, seed=6)
        c.restore()
        kc = prog(t, T["careful"] - 0.2, T["careful"] + 0.3)
        for i in range(3):
            y_ = 1010 + 70 * ((t * 0.7 + i * 0.33) % 1.0)
            drop(c, 120 + 420 * i + 160 * (i == 2), y_, 0.4, kc * (1 - (y_ - 1010) / 100.0))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_carry(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("sci", s("tag") + 0.1, VIO, 48), ("carryc", T["carry"], PINK, 48), ("carefulc", T["careful"] - 0.2, GOLD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(1.6, 110.0), -24), (0.1, sfx.sparkle(0.8, 8, 3), -10), (T["solid"], sfx.pop(5), -6), (T["almost"], sfx.beep(1700.0, 0.09), -14)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["crush"], sfx.womp(), -10), (T["how"], sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["kist"], sfx.pop(31), -6), (T["gas"], sfx.riser(0.8, 32), -12),
               (T["surface"], sfx.pop(33), -6), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 36), -6), (T["fragile"], sfx.tick(), -10), (T["breaks"], sfx.snap(37), -4),
               (T["breaks"] + 0.05, sfx.womp(), -10), (T["breaks"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["heat"] - 0.5, sfx.hum(1.2, 90.0), -18), (T["cross"], sfx.pop(41), -5),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["six"], sfx.riser(0.6, 51), -12), (T["plate"] + 0.1, sfx.snap(52), -4),
               (T["wreck"], sfx.womp(), -10), (T["wreck"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["slowed"], sfx.pop(55), -6), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["tiny"], sfx.beep(1700.0, 0.09), -12), (T["hides"], sfx.womp(), -10),
               (T["find"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["carrot"], sfx.pop(65), -6), (T["thousand"], sfx.sparkle(1.0, 12, 66), -8),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["leave"], sfx.sparkle(0.9, 10, 95), -8), (T["aero"], sfx.pop(96), -5)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -5),
               (T["s2"] + 0.5, sfx.sparkle(0.8, 8, 200), -9)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["carry"], sfx.tick(), -10), (T["careful"], sfx.tick(), -10)]
        return ev


# ---------------------------------------------------------------------------------------------- more parts
def arrow(c, x0, y0, x1, y1, col="#FFFFFF", a=1.0, w=10.0):
    """A straight arrow from (x0, y0) to (x1, y1) with a solid head."""
    if a <= 0.01:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    ca, sa = math.cos(ang), math.sin(ang)
    hl, hw = 2.2 * w, 1.5 * w
    c.drawLine(x0, y0, x1 - ca * hl * 0.5, y1 - sa * hl * 0.5, P("#0B1030", 0.35 * a, stroke=w + 5))
    c.drawLine(x0, y0, x1 - ca * hl * 0.5, y1 - sa * hl * 0.5, P(col, a, stroke=w))
    poly(c, [(x1, y1), (x1 - ca * hl - sa * hw, y1 - sa * hl + ca * hw), (x1 - ca * hl + sa * hw, y1 - sa * hl - ca * hw)], col, a)


def burner(c, x, y, a=1.0):
    """A small gas burner: the nozzle top is at y."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - 38, y, 76, 30, 8), lin_paint(x - 38, 0, x + 38, 0, ["#64748B", "#CBD5E1", "#64748B"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(x - 92, y + 26, 184, 22, 10), lin_paint(x - 92, 0, x + 92, 0, ["#475569", "#94A3B8", "#475569"], [0.0, 0.5, 1.0], a))


def lens(c, x, y, r, t, a=1.0, holes=0.0):
    """A magnifier whose glass shows the block's net up close: thin strands around mostly empty cells."""
    if a <= 0.01 or r < 10:
        return
    c.save()
    c.translate(x, y)
    c.rotate(45)
    c.drawRRect(rr(r * 0.9, -r * 0.13, r * 0.9, r * 0.26, r * 0.13), lin_paint(0, -r * 0.13, 0, r * 0.13, ["#CBD5E1", "#64748B"], None, a))
    c.restore()
    path = skia.Path()
    path.addCircle(x, y, r)
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    c.drawRect(R(x - r, y - r, 2 * r, 2 * r), lin_paint(x, y - r, x, y + r, [("#0B1A44", 0.96 * a), ("#13306B", 0.96 * a)], None))
    net(c, x - r * 0.95, y - r * 0.95, r * 1.9, r * 1.9, 4, 4, a=a, wire=3.2, t=t)
    if holes > 0.01:
        for i in range(4):
            for j in range(4):
                add_glow(c, x - r * 0.95 + (i + 0.5) * r * 1.9 / 4, y - r * 0.95 + (j + 0.5) * r * 1.9 / 4, r * 0.26, CYAN,
                         holes * a * (0.30 + 0.14 * math.sin(t * 3 + i + j)))
    c.restore()
    c.drawCircle(x, y, r, P("#E2E8F0", a, stroke=r * 0.1))
    c.drawCircle(x, y, r, P("#FFFFFF", 0.35 * a, stroke=2))


def split_block(c, x, y, sp, t, w=400, h=320, crack=0.0, glow=0.6):
    """The block, or (sp > 0) its two halves along a jagged line, sliding apart."""
    if sp < 0.01:
        haze_block(c, x, y, w, h, t=t, glow=glow, crack=crack, seed=2)
        return
    zig = [(x + 30, y - h / 2 - 90), (x + 6, y - h * 0.22), (x + 50, y - 20), (x - 4, y + h * 0.2), (x + 24, y + h / 2 + 30)]
    for side in (-1, 1):
        path = skia.Path()
        path.moveTo(x + side * 700, zig[0][1])
        for p_ in zig:
            path.lineTo(*p_)
        path.lineTo(x + side * 700, zig[-1][1])
        path.close()
        c.save()
        c.translate(x + side * 40 * sp, y + (22 if side > 0 else 6) * sp)
        c.rotate(side * 6 * sp)
        c.translate(-x, -y)
        c.clipPath(path, skia.ClipOp.kIntersect, True)
        haze_block(c, x, y, w, h, t=t, glow=glow * (1 - 0.5 * sp), crack=crack, seed=2)
        c.restore()
    c.drawPath(_zigpath(zig), P("#FFFFFF", 0.9 * (1 - sp), stroke=5))


def _zigpath(pts):
    path = skia.Path()
    path.moveTo(*pts[0])
    for p_ in pts[1:]:
        path.lineTo(*p_)
    return path


def goblet(c, x, y, k=1.0, crack=0.0):
    """A glass goblet (centre x, top y)."""
    if k <= 0.01:
        return
    a = clamp(k * 1.5)
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    bowl = skia.Path()
    bowl.moveTo(-64, 0)
    bowl.cubicTo(-70, 90, -40, 140, 0, 144)
    bowl.cubicTo(40, 140, 70, 90, 64, 0)
    bowl.close()
    c.drawPath(bowl, lin_paint(-64, 0, 64, 150, [("#E0F2FE", 0.55 * a), ("#7DD3FC", 0.35 * a)], None))
    c.drawPath(bowl, P("#FFFFFF", 0.9 * a, stroke=4))
    c.drawRect(R(-6, 140, 12, 70), P("#BAE6FD", 0.85 * a))
    c.drawRRect(rr(-48, 206, 96, 14, 7), P("#BAE6FD", 0.9 * a))
    c.drawLine(-38, 18, -32, 84, P("#FFFFFF", 0.7 * a, stroke=5))
    if crack > 0.02:
        pts = [(40, 0), (24, 36), (46, 66), (16, 100), (30, 132)]
        n = max(2, int(round(len(pts) * min(1.0, crack))))
        path = _zigpath(pts[:n])
        c.drawPath(path, P("#0B1030", 0.55 * a, stroke=9))
        c.drawPath(path, P("#FFFFFF", 0.95 * a, stroke=4))
    c.restore()


def bullet_icon(c, x, y, s=1.0, a=1.0):
    """A rifle bullet pointing right (centre about x)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-46, -13, 62, 26, 7), lin_paint(0, -13, 0, 13, ["#F5D78E", "#C08A2B", "#8A5A12"], None, a))
    tip = skia.Path()
    tip.moveTo(14, -13)
    tip.cubicTo(36, -13, 52, -6, 60, 0)
    tip.cubicTo(52, 6, 36, 13, 14, 13)
    tip.close()
    c.drawPath(tip, lin_paint(0, -13, 0, 13, ["#E5E7EB", "#9CA3AF", "#6B7280"], None, a))
    c.drawLine(-40, -6, 10, -6, P("#FFFFFF", 0.5 * a, stroke=3))
    c.restore()


def plate_slab(c, cx, top, w, h, dmg=0.0, shat=0.0, a=1.0, hit_y=None):
    """A hard metal plate (centre x, top y).  dmg 0..1 = cracks from the hit on its left face; shat 0..1 = it breaks into four pieces."""
    if a <= 0.01:
        return
    hit_y = top + h * 0.5 if hit_y is None else hit_y
    x0, x1, y1 = cx - w / 2, cx + w / 2, top + h
    A, B, C_, D = (x0, top), (x1, top), (x1, y1), (x0, y1)
    Tp, Rr, Bt, L, O = (cx, top), (x1, hit_y), (cx, y1), (x0, hit_y), (cx, hit_y)
    pieces = (([A, Tp, O, L], (-1, -1)), ([Tp, B, Rr, O], (1, -1)), ([O, Rr, C_, Bt], (1, 1)), ([L, O, Bt, D], (-1, 1)))
    for pts, (dx, dy) in pieces:
        c.save()
        c.translate(dx * 34 * shat, dy * 70 * shat)
        path = _zigpath(pts)
        path.close()
        c.drawPath(path, lin_paint(x0, 0, x1, 0, [("#C3CEE4", a), ("#7A89AB", a), ("#4A5678", a)], [0.0, 0.5, 1.0]))
        c.drawPath(path, P("#FFFFFF", 0.65 * a, stroke=3))
        c.restore()
    if dmg > 0.02 and shat < 0.95:
        c.drawCircle(x0, hit_y, 24 * dmg, P("#1B2440", 0.85 * dmg * a))
        for k_, (ex, ey) in enumerate(((cx + 10, top + 30), (x1, hit_y - 90), (cx - 8, y1 - 24), (x1 - 4, hit_y + 100))):
            pts = [(x0, hit_y), ((x0 + ex) / 2 + 8 * (-1) ** k_, (hit_y + ey) / 2), (ex, ey)]
            n = max(2, int(round(3 * min(1.0, dmg * 1.4))))
            c.drawPath(_zigpath(pts[:n]), P("#0B1030", 0.8 * (1 - shat) * a, stroke=6))
            c.drawPath(_zigpath(pts[:n]), P("#FFFFFF", 0.9 * (1 - shat) * a, stroke=2.5))


def probe_body(c, x, y, k=1.0):
    """A made-up comet-dust probe: a box with two solar wings."""
    if k <= 0.01:
        return
    a = clamp(k * 1.5)
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for sx_ in (-1, 1):
        x0 = 98 if sx_ > 0 else -248
        c.drawRRect(rr(x0, -17, 150, 34, 6), lin_paint(x0, 0, x0 + 150, 0, ["#2B4FA8", "#3D6BDB", "#2B4FA8"], None, a))
        for g in range(1, 5):
            c.drawLine(x0 + g * 30, -17, x0 + g * 30, 17, P("#BFD4FF", 0.6 * a, stroke=2))
    c.drawRRect(rr(-98, -36, 196, 72, 18), lin_paint(0, -36, 0, 36, ["#F1F5F9", "#CBD5E1", "#94A3B8"], None, a))
    c.drawRRect(rr(-98, -36, 196, 72, 18), P("#FFFFFF", 0.7 * a, stroke=3))
    c.drawCircle(-50, 0, 12, P("#38BDF8", a))
    c.drawCircle(-50, 0, 12, P("#FFFFFF", 0.8 * a, stroke=2))
    c.restore()


NAME = "aerogel"
EPISODE = Aerogel
