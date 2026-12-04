"""Episode 150 - how shampoo gets the oil out of your hair (oil and water do not mix; a shampoo molecule has two ends - a head
that loves water and a tail that loves oil; the oil-loving tails grab the oil and the molecules close into tiny balls, oil inside
and the water-loving heads outside; the rinse carries the balls away; the foam does not clean, it only helps spread the shampoo;
hair is a little acidic, about 5 on a scale where plain water is 7, and shampoo is made that way too - the researched entry in
higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up bottle, no brand, no faces.

Sets: hair (hook: water pours on a strand and the oil stays), mix (break1: oil and water in a glass do not mix), mol (fix1: the
two-ended molecule; reveal: its tail grabs oil and its head grabs water), grab (break2: how do they pull the oil off?; fix2: the
molecules close into a ball and lift it off), rinse (break3: the balls are still in your hair; fix3: the rinse carries them
away), foam (break4: is the foam what cleans?; fix4: not the cleaning, it spreads the shampoo), ph (stat: a 0 to 14 scale),
bottle (cta; closer for the cover; tag: rinse, not just lather).
"""
from v2_base import *  # noqa: F401,F403

OIL = "#FFC53D"
OIL2 = "#F59E0B"
WATER = "#38BDF8"
BG = ["#0B1030", "#141C48", "#0B1030"]


# ---------------------------------------------------------------------------------------------- small things
def cub(p0, p1, p2, p3, u):
    w = 1 - u
    return (w ** 3 * p0[0] + 3 * w * w * u * p1[0] + 3 * w * u * u * p2[0] + u ** 3 * p3[0],
            w ** 3 * p0[1] + 3 * w * w * u * p1[1] + 3 * w * u * u * p2[1] + u ** 3 * p3[1])


def oil_blob(c, x, y, r, a=1.0):
    if a <= 0.01 or r <= 0.5:
        return
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.35, r * 1.5, ["#FFF1B8", OIL, OIL2], [0.0, 0.5, 1.0], a))
    c.drawCircle(x - r * 0.32, y - r * 0.38, r * 0.18, P("#FFFFFF", 0.7 * a))


def water_drop(c, x, y, s=1.0, a=1.0):
    if a <= 0.01:
        return
    p = skia.Path()
    p.moveTo(x, y - 28 * s)
    p.cubicTo(x + 20 * s, y - 4 * s, x + 24 * s, y + 20 * s, x, y + 22 * s)
    p.cubicTo(x - 24 * s, y + 20 * s, x - 20 * s, y - 4 * s, x, y - 28 * s)
    c.drawPath(p, lin_paint(0, y - 28 * s, 0, y + 22 * s, [("#BAE6FD", a), (WATER, a), ("#0284C7", a)]))
    c.drawCircle(x - 7 * s, y + 2 * s, 4 * s, P("#FFFFFF", 0.7 * a))


def mol(c, x, y, ang, s=1.0, a=1.0, t=0.0, glow_h=0.0, glow_t=0.0):
    """A shampoo molecule: a round water-loving head (blue) and a wavy oil-loving tail (amber) running out along ang degrees."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    path = skia.Path()
    path.moveTo(0, 0)
    for i in range(1, 13):
        u = i / 12.0
        path.lineTo(u * 78, math.sin(u * 9 + t * 7) * 7 * u)
    c.drawPath(path, P(OIL2, a, stroke=9))
    c.drawPath(path, P("#FFE08A", 0.8 * a, stroke=3.5))
    if glow_t > 0:
        add_glow(c, 60, 0, 44, OIL, 0.8 * glow_t * a)
    c.drawCircle(0, 0, 19, rad_paint(-6, -7, 26, ["#E0F7FF", WATER, "#0284C7"], [0.0, 0.5, 1.0], a))
    if glow_h > 0:
        add_glow(c, 0, 0, 46, WATER, 0.85 * glow_h * a)
    c.restore()


def strand(c, pts, w=60, a=1.0):
    """A thick strand of hair along a cubic path."""
    p = skia.Path()
    p.moveTo(*pts[0])
    p.cubicTo(*pts[1], *pts[2], *pts[3])
    c.drawPath(p, P("#2B170F", a, stroke=w))
    c.drawPath(p, P("#6B4332", a, stroke=w * 0.8))
    c.save()
    c.translate(-w * 0.12, -w * 0.18)
    c.drawPath(p, P("#C08A68", 0.5 * a, stroke=w * 0.2))
    c.restore()


def bubble(c, x, y, r, a=1.0):
    if a <= 0.01 or r <= 0.5:
        return
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.3, [("#FFFFFF", 0.95), ("#DCEBFF", 0.8), ("#9DB4FF", 0.55)],
                                    [0.0, 0.6, 1.0], a))
    c.drawCircle(x, y, r, P("#FFFFFF", 0.7 * a, stroke=2.5))
    c.drawCircle(x - r * 0.35, y - r * 0.38, r * 0.17, P("#FFFFFF", 0.95 * a))


def bottle(c, x, y, s=1.0, a=1.0, tint="#38BDF8"):
    """A made-up shampoo bottle (no brand, no words): body, shoulders, a pump, a label with a drop."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.Path()
    body.moveTo(-110, 190)
    body.lineTo(-110, -40)
    body.quadTo(-110, -120, -50, -140)
    body.lineTo(50, -140)
    body.quadTo(110, -120, 110, -40)
    body.lineTo(110, 190)
    body.quadTo(110, 220, 80, 220)
    body.lineTo(-80, 220)
    body.quadTo(-110, 220, -110, 190)
    body.close()
    c.drawPath(body, P("#000000", 0.32 * a, blur=18))
    c.drawPath(body, lin_paint(-110, 0, 110, 0, [shade(tint, -0.2), tint, shade(tint, 0.35), tint, shade(tint, -0.3)],
                               [0.0, 0.25, 0.45, 0.75, 1.0], a))
    c.drawRRect(rr(-64, -196, 128, 62, 18), P("#E2E8F0", a))
    c.drawRRect(rr(-14, -292, 28, 104, 10), P("#CBD5E1", a))
    c.drawRRect(rr(-14, -316, 124, 38, 16), P("#E2E8F0", a))
    c.drawRRect(rr(-84, -22, 168, 156, 24), P("#FFFFFF", 0.92 * a))
    water_drop(c, 0, 36, 1.7, a)
    c.drawRRect(rr(-52, 92, 104, 10, 5), P("#94A3B8", 0.8 * a))
    c.drawRRect(rr(-34, 110, 68, 8, 4), P("#94A3B8", 0.6 * a))
    c.restore()


def clock(c, x, y, r, hours, a=1.0):
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, P("#0B1220", 0.85 * a))
    c.drawCircle(x, y, r, P("#E2E8F0", 0.9 * a, stroke=5))
    for k in range(12):
        an = math.radians(k * 30 - 90)
        c.drawLine(x + math.cos(an) * r * 0.82, y + math.sin(an) * r * 0.82, x + math.cos(an) * r * 0.94, y + math.sin(an) * r * 0.94,
                   P("#E2E8F0", 0.8 * a, stroke=3))
    for turns, ln, wd in ((hours, 0.55, 6), (hours * 12, 0.8, 4)):
        an = math.radians(turns * 30 - 90)
        c.drawLine(x, y, x + math.cos(an) * r * ln, y + math.sin(an) * r * ln, P(HILITE, a, stroke=wd))
    c.drawCircle(x, y, 7, P(HILITE, a))


def micelle(c, x, y, r, t, a=1.0, heads=0.0, n=12):
    """An oil ball ringed by molecules: tails inside in the oil, water-loving heads outside."""
    if a <= 0.01:
        return
    oil_blob(c, x, y, r, a)
    for i in range(n):
        th = i * 2 * math.pi / n + 0.2
        hx, hy = x + math.cos(th) * (r + 56 * r / 100.0), y + math.sin(th) * (r + 56 * r / 100.0)
        mol(c, hx, hy, math.degrees(th) + 180, r / 100.0 * 0.95, a, t + i, glow_h=heads)


CYAN = "#7DD3FC"
GOLD = "#FBBF24"
RED = "#FF4D4F"
GREEN = "#34D399"

STRAND = [(-80, 930), (300, 880), (780, 980), (1160, 930)]                  # the hair: a gentle S across the picture
HAIR_OIL = [(0.20, 40), (0.36, 52), (0.52, 46), (0.68, 56), (0.84, 38)]     # oil on the hair: (u along the strand, radius)
HAIR_DROPS = [(158, 0.00), (360, 0.31), (566, 0.62), (771, 0.17), (971, 0.48), (260, 0.40), (460, 0.07), (670, 0.74),
              (870, 0.23)]
STRAND_R = [(-80, 1040), (300, 900), (760, 1060), (1160, 860)]              # the hair in the rinse picture
BALL_U = [0.22, 0.50, 0.78]
IDLE_MOLS = [(-168, 380, 20), (-142, 330, 75), (-50, 330, 140), (-24, 390, -150), (8, 360, 200), (36, 330, 30),
             (66, 300, 250), (106, 300, 100), (140, 340, 10), (170, 390, 60), (-110, 400, 160), (-70, 410, -40)]
_rng = random.Random(11)
MIX_BLOBS = [(_rng.uniform(380, 700), _rng.uniform(840, 1090), 372 + 336 * i / 15.0 + _rng.uniform(-8, 8),
              754 + _rng.uniform(-8, 8), _rng.uniform(11, 24)) for i in range(16)]       # (start xy, final xy, radius)


def _foam():
    rng = random.Random(7)
    out = []
    for _ in range(46):
        th = rng.uniform(0.05, math.pi - 0.05)
        rho = math.sqrt(rng.random())
        r = rng.uniform(30, 66) * (1.0 - 0.38 * rho)
        out.append((540 + 330 * rho * math.cos(th), 936 - 280 * rho * math.sin(th) - r * 0.2, r))
    rank = sorted(range(len(out)), key=lambda i: -out[i][1])
    pop = [0] * len(out)
    for k, i in enumerate(rank):
        pop[i] = k
    return [(x, y, r, pop[i]) for i, (x, y, r) in enumerate(out)]


FOAM = sorted(_foam(), key=lambda b: b[1])                                   # back (high) bubbles first


def strand_xy(pts, u):
    return cub(pts[0], pts[1], pts[2], pts[3], u)


def strand_y(pts, x):
    """y of the hair at screen x (straight pieces between 60 samples)."""
    prev = strand_xy(pts, 0.0)
    for i in range(1, 61):
        cur = strand_xy(pts, i / 60.0)
        if cur[0] >= x:
            return prev[1] + (cur[1] - prev[1]) * clamp((x - prev[0]) / (cur[0] - prev[0] + 1e-9))
        prev = cur
    return prev[1]


def hair_surface(x):
    """Top of the hair, or of an oil blob that sits on it, at x."""
    best = strand_y(STRAND, x) - 33
    for u, r in HAIR_OIL:
        bx, by = strand_xy(STRAND, u)
        dx = abs(x - bx)
        if dx < r:
            best = min(best, by - 20 - math.sqrt(r * r - dx * dx))
    return best


def ring(c, x, y, r0, r1, k, col, a=1.0, w=6):
    """A ring that grows from r0 to r1 while it fades (k 0..1)."""
    if k <= 0.0 or k >= 1.0:
        return
    c.drawCircle(x, y, lerp(r0, r1, e_out(k)), P(col, a * (1 - k), stroke=w))


def star4(c, x, y, s=1.0, a=1.0, col="#FFFFFF"):
    """A four-point sparkle."""
    if a <= 0.01 or s <= 0.01:
        return
    p = skia.Path()
    p.moveTo(x, y - 30 * s)
    p.quadTo(x + 4 * s, y - 4 * s, x + 30 * s, y)
    p.quadTo(x + 4 * s, y + 4 * s, x, y + 30 * s)
    p.quadTo(x - 4 * s, y + 4 * s, x - 30 * s, y)
    p.quadTo(x - 4 * s, y - 4 * s, x, y - 30 * s)
    c.drawPath(p, P(col, a))
    add_glow(c, x, y, 38 * s, col, 0.5 * a)


def beaker_path(inset=0.0):
    p = skia.Path()
    p.moveTo(300 + inset * 0.2, 560)
    p.lineTo(340 + inset, 1104)
    p.quadTo(342 + inset, 1132 - inset, 372 + inset, 1132 - inset)
    p.lineTo(708 - inset, 1132 - inset)
    p.quadTo(738 - inset, 1132 - inset, 740 - inset, 1104)
    p.lineTo(780 - inset * 0.2, 560)
    return p


def beaker(c, t, layer=1.0, blobs=()):
    """A glass of water. layer: how much of the oil sits on top as one layer; blobs: oil drops [(x, y, r, a)]."""
    body = beaker_path(10)
    body.close()
    c.drawPath(body, P("#FFFFFF", 0.07))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    wy = 800
    wave = skia.Path()
    wave.moveTo(280, wy)
    for i in range(1, 25):
        wave.lineTo(280 + i * 22, wy + math.sin(t * 2.4 + i * 0.7) * 3)
    wave.lineTo(800, 1150)
    wave.lineTo(280, 1150)
    wave.close()
    c.drawPath(wave, lin_paint(0, wy, 0, 1130, [("#7DD3FC", 0.85), ("#0EA5E9", 0.9), ("#0369A1", 0.95)]))
    if layer > 0.01:
        c.drawRect(R(280, 722, 520, wy - 722 + 2), lin_paint(0, 722, 0, wy, [("#FFE08A", 0.95 * layer), ("#F59E0B", 0.95 * layer)]))
        c.drawRect(R(280, 722, 520, 5), P("#FFFFFF", 0.5 * layer))
    for x, y, r, a in blobs:
        oil_blob(c, x, y, r, a)
    c.restore()
    c.drawPath(beaker_path(0), P("#FFFFFF", 0.6, stroke=8))
    c.drawRect(R(334, 600, 12, 440), lin_paint(0, 600, 0, 1040, [("#FFFFFF", 0.0), ("#FFFFFF", 0.35), ("#FFFFFF", 0.0)]))


def gather(c, x, y, r, kk, t, a=1.0, heads=0.0):
    """Twelve molecules around an oil ball: kk(i) = 0 drifting about, 1 closed around the ball (tails in, heads out)."""
    n = len(IDLE_MOLS)
    s = r / 100.0 * 0.95
    for i, (ang, rad, rot) in enumerate(IDLE_MOLS):
        k = e_io(clamp(kk(i)))
        ix = x + math.cos(math.radians(ang)) * rad + math.sin(t * 1.3 + i) * 10
        iy = y + math.sin(math.radians(ang)) * rad * 0.62 + math.cos(t * 1.1 + i * 1.7) * 8
        th = i * 2 * math.pi / n + 0.2
        d = r * 1.56
        tgt = math.degrees(th) + 180
        da = (tgt - rot + 180) % 360 - 180
        mol(c, lerp(ix, x + math.cos(th) * d, k), lerp(iy, y + math.sin(th) * d, k), rot + da * k, s, a, t + i, glow_h=heads)


def pin(c, x, tip_y, above=True, kind="water", k=1.0):
    """A marker on the pH bar: a round icon on a pointer whose tip touches the bar (above or below it)."""
    if k <= 0.01:
        return
    d = -1 if above else 1
    cy = tip_y + 86 * d
    c.save()
    c.translate(x, tip_y)
    c.scale(k, k)
    c.translate(-x, -tip_y)
    tri = skia.Path()
    tri.moveTo(x - 24, cy - 34 * d)
    tri.lineTo(x + 24, cy - 34 * d)
    tri.lineTo(x, tip_y)
    tri.close()
    c.drawPath(tri, P("#E2E8F0", 0.95))
    c.drawCircle(x, cy, 50, P("#0B1220", 0.94))
    c.drawCircle(x, cy, 50, P("#E2E8F0", 0.95, stroke=5))
    if kind == "water":
        water_drop(c, x, cy + 2, 1.3)
    elif kind == "hair":
        strand(c, [(x - 28, cy + 12), (x - 12, cy - 24), (x + 12, cy + 24), (x + 28, cy - 12)], 15)
    else:
        bottle(c, x, cy + 7, 0.15)
    c.restore()


def ph_bar(c, x0, x1, y, h, a=1.0):
    cols = ["#EF4444", "#F97316", "#FACC15", "#22C55E", "#14B8A6", "#3B82F6", "#7C3AED"]
    pos = [0.0, 0.21, 0.36, 0.5, 0.64, 0.79, 1.0]
    c.drawRRect(rr(x0, y + 8, x1 - x0, h, h / 2), P("#000000", 0.35 * a, blur=14))
    c.drawRRect(rr(x0, y, x1 - x0, h, h / 2), lin_paint(x0, 0, x1, 0, cols, pos, a))
    c.drawRRect(rr(x0 + 2, y + 2, x1 - x0 - 4, h * 0.38, h * 0.19), P("#FFFFFF", 0.22 * a))


def foam_icon(c, x, y, s=1.0, a=1.0):
    for dx, dy, r in ((-26, 12, 30), (22, 14, 26), (-2, -22, 24)):
        bubble(c, x + dx * s, y + dy * s, r * s, a)


def clean_icon(c, x, y, s=1.0, a=1.0, t=0.0):
    strand(c, [(x - 90 * s, y + 30 * s), (x - 40 * s, y - 40 * s), (x + 40 * s, y + 40 * s), (x + 90 * s, y - 30 * s)], 34 * s, a)
    for dx, dy, ss, ph in ((-60, -46, 0.8, 0.0), (10, -66, 1.0, 1.7), (64, -30, 0.7, 3.1)):
        star4(c, x + dx * s, y + dy * s, ss * s * (0.8 + 0.2 * math.sin(t * 5 + ph)), a)


class Shampoo(EpisodeV2):
    BUILD_NO = 150
    LOOK = 3
    FIRST_SET = "hair"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "SHAMPOO", "ar_sa": "شامبو"}
    EMPH = {"en": ["RINSE", "HOUR", "STAYS", "MIX", "MOLECULES", "ENDS", "WATER", "OIL", "ENOUGH", "GRAB", "BALLS", "INSIDE",
                   "OUTSIDE", "STILL", "CARRIES", "FOAM", "SURPRISE", "NOT", "SPREAD", "FOLLOW", "CONGRATS", "YOURSELF",
                   "FIVE", "SEVEN", "LATHER", "BOTTLE"],
            "ar_sa": ["اشطف", "ساعة", "ويبقى", "يختلطون", "جزيئات", "طرفين", "الموية", "الدهن", "يكفي", "يمسكه", "كرات",
                      "جواها", "برا", "لسا", "يشيل", "رغوة", "المفاجأة", "توزع", "تابعنا", "مبروك", "بنفسك", "خمسة", "سبعة",
                      "العلبة", "يمسك"]}
    KEYS = {"ar_sa": {
        ("hook", "RINSE"): "اشطف", ("hook", "HOUR"): "ساعة", ("hook", "STAYS"): "ويبقى",
        ("break1", "MIX"): "يختلطون", ("break1", "HOW"): "كيف", ("break1", "OUT"): "يطلعه",
        ("fix1", "MOLECULES"): "جزيئات", ("fix1", "ENDS"): "طرفين", ("fix1", "WATER"): "الموية", ("fix1", "OIL"): "الدهن",
        ("break2", "ENOUGH"): "يكفي", ("break2", "PULL"): "يشيلون", ("break2", "HAIR"): "شعرك",
        ("fix2", "GRAB"): "يمسكه", ("fix2", "BALLS"): "كرات", ("fix2", "INSIDE"): "جواها", ("fix2", "OUTSIDE"): "برا",
        ("break3", "STILL"): "لسا", ("break3", "LEAVE"): "تروح",
        ("fix3", "OUTSIDE"): "برا", ("fix3", "RINSE"): "شطف", ("fix3", "CARRIES"): "يشيل", ("fix3", "OIL"): "الدهن",
        ("break4", "FOAM"): "رغوة", ("break4", "CLEANS"): "تنظف",
        ("fix4", "SURPRISE"): "المفاجأة", ("fix4", "NOT"): "مو", ("fix4", "SPREAD"): "توزع",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BICYCLE"): "جنزير",
        ("reveal", "OIL"): "الدهن", ("reveal", "GRABS"): "يمسك", ("reveal", "WATER"): "الموية",
        ("stat", "FIVE"): "خمسة", ("stat", "SEVEN"): "سبعة", ("stat", "TOO"): "مثله",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BOTTLE"): "العلبة", ("tag", "RINSE"): "اشطف", ("tag", "LATHER"): "رغوة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: bicycle chain"),
                   "stat": [("5", "HAIR"), ("7", "PLAIN WATER"), ("5", "SHAMPOO, TOO")],
                   "L": {"name": "SHAMPOO", "rinse": "RINSE WITH PLAIN WATER", "hour": "FOR AN HOUR", "stays": "THE OIL STAYS",
                         "nomix": "OIL AND WATER DO NOT MIX", "how": "HOW DOES SHAMPOO GET THE OIL OUT?",
                         "oil": "OIL", "water": "WATER", "mols": "SHAMPOO MOLECULES", "twoends": "TWO ENDS",
                         "lw": "LOVES WATER", "lo": "LOVES OIL", "notenough": "TWO ENDS ARE NOT ENOUGH",
                         "pull": "HOW DO THEY PULL THE OIL OFF?", "grab": "THE OIL-LOVING ENDS GRAB THE OIL",
                         "ball": "TINY BALLS", "inside": "OIL INSIDE", "outside": "WATER-LOVING ENDS OUTSIDE",
                         "still": "THE BALLS ARE STILL IN YOUR HAIR", "leave": "HOW DO THEY LEAVE?",
                         "outlove": "THE OUTSIDE LOVES WATER", "carry": "THE RINSE CARRIES THEM AWAY",
                         "clean": "OIL AND ALL", "foamq": "IS THE FOAM WHAT CLEANS?", "lots": "LOTS OF FOAM",
                         "surprise": "THE SURPRISE", "notclean": "FOAM IS NOT THE CLEANING",
                         "spreadsh": "IT HELPS SPREAD THE SHAMPOO", "grabs": "ONE END GRABS OIL",
                         "grabw": "THE OTHER GRABS WATER", "tagrinse": "RINSE", "taglather": "LATHER",
                         "tagwhy": "THE BOTTLE SAYS", "hair": "HAIR", "plain": "PLAIN WATER", "shamp": "SHAMPOO",
                         "acid": "ACID", "base": "BASE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: جنزير الدراجة"),
                      "stat": [("5", "الشعر"), ("7", "الموية العادية"), ("5", "الشامبو كذلك")],
                      "L": {"name": "شامبو", "rinse": "اشطف بموية عادية", "hour": "ساعة كاملة", "stays": "الدهن يبقى",
                            "nomix": "الدهن والموية ما يختلطون", "how": "كيف يطلعه الشامبو؟", "oil": "دهن", "water": "موية",
                            "mols": "جزيئات الشامبو", "twoends": "طرفين", "lw": "يحب الموية", "lo": "يحب الدهن",
                            "notenough": "الطرفين ما يكفي", "pull": "كيف يشيلون الدهن؟", "grab": "طرف الدهن يمسك الدهن",
                            "ball": "كرات صغيرة", "inside": "الدهن جواها", "outside": "طرف الموية برا",
                            "still": "الكرات لسا في شعرك", "leave": "كيف تروح؟", "outlove": "الطرف اللي برا يحب الموية",
                            "carry": "الشطف يشيل الكرات", "clean": "مع الدهن", "foamq": "هل الرغوة هي اللي تنظف؟",
                            "lots": "رغوة كثيرة", "surprise": "المفاجأة", "notclean": "الرغوة مو التنظيف",
                            "spreadsh": "تساعد توزع الشامبو", "grabs": "طرف يمسك الدهن", "grabw": "والثاني يمسك الموية",
                            "tagrinse": "اشطف", "taglather": "رغوة", "tagwhy": "العلبة تقول", "hair": "الشعر",
                            "plain": "الموية", "shamp": "الشامبو", "acid": "حمضي", "base": "قاعدي"}}}
    CAMS = {"hook": ((540, 960, 1.0), (540, 952, 1.04)), "break1": ((540, 960, 1.0), (540, 954, 1.03)),
            "fix1": ((540, 960, 1.0), (540, 955, 1.03)), "break2": ((540, 960, 1.0), (540, 955, 1.03)),
            "fix2": ((540, 960, 1.0), (540, 955, 1.03)), "break3": ((540, 960, 1.0), (540, 955, 1.03)),
            "fix3": ((540, 960, 1.0), (540, 955, 1.03)), "break4": ((540, 960, 1.0), (540, 955, 1.03)),
            "fix4": ((540, 960, 1.0), (540, 955, 1.03)), "cta": ((540, 960, 1.0), (540, 955, 1.02)),
            "reveal": ((540, 960, 1.0), (540, 955, 1.03)), "stat": ((540, 960, 1.0), (540, 955, 1.02)),
            "closer": ((540, 960, 1.0), (540, 950, 1.05)), "tag": ((540, 960, 1.0), (540, 952, 1.03))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "rinse": ("hook", "RINSE", 0.05), "hour": ("hook", "HOUR", 0.6), "stays": ("hook", "STAYS", 0.9),
            "mix": ("break1", "MIX", 0.4), "how1": ("break1", "HOW", 0.7), "out": ("break1", "OUT", 0.95),
            "molecules": ("fix1", "MOLECULES", 0.2), "ends": ("fix1", "ENDS", 0.4), "water": ("fix1", "WATER", 0.65),
            "oil": ("fix1", "OIL", 0.9),
            "enough": ("break2", "ENOUGH", 0.4), "pull": ("break2", "PULL", 0.75), "hair2": ("break2", "HAIR", 0.95),
            "grab": ("fix2", "GRAB", 0.2), "balls": ("fix2", "BALLS", 0.45), "inside": ("fix2", "INSIDE", 0.7),
            "outside": ("fix2", "OUTSIDE", 0.92),
            "still": ("break3", "STILL", 0.4), "leave": ("break3", "LEAVE", 0.9),
            "outside3": ("fix3", "OUTSIDE", 0.2), "rinse3": ("fix3", "RINSE", 0.5), "carries": ("fix3", "CARRIES", 0.65),
            "oil3": ("fix3", "OIL", 0.9),
            "foam": ("break4", "FOAM", 0.3), "cleans": ("break4", "CLEANS", 0.9),
            "surprise": ("fix4", "SURPRISE", 0.15), "not": ("fix4", "NOT", 0.45), "spread": ("fix4", "SPREAD", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "bicycle": ("cta", "BICYCLE", 0.8),
            "oil5": ("reveal", "OIL", 0.2), "grabs": ("reveal", "GRABS", 0.5), "water5": ("reveal", "WATER", 0.95),
            "s1": ("stat", "FIVE", 0.4), "s2": ("stat", "SEVEN", 0.65), "s3": ("stat", "TOO", 0.95),
            "cong2": ("closer", "CONGRATS", 0.16),
            "bottle": ("tag", "BOTTLE", 0.3), "rinset": ("tag", "RINSE", 0.6), "lather": ("tag", "LATHER", 0.9)})
        T["hour"] = max(T["hour"], T["rinse"] + 0.8)
        T["stays"] = max(T["stays"], T["hour"] + 0.8)
        T["how1"] = max(T["how1"], s("break1") + 0.9)
        T["water"] = max(T["water"], T["ends"] + 0.6)
        T["oil"] = max(T["oil"], T["water"] + 0.6)
        T["fix1end"] = min(T["oil"] + 0.5, s("break2") - 0.5)
        T["pull1"] = max(T["pull"], s("break2") + 0.9)
        T["balls"] = max(T["balls"], T["grab"] + 0.8)
        T["inside"] = max(T["inside"], T["balls"] + 0.6)
        T["outside"] = max(T["outside"], T["inside"] + 0.6)
        T["fix2end"] = min(T["outside"] + 0.5, s("break3") - 0.5)
        T["leave1"] = max(T["leave"], s("break3") + 0.8)
        T["rinse3"] = max(T["rinse3"], T["outside3"] + 0.6)
        T["oil3"] = max(T["oil3"], T["rinse3"] + 1.0)
        T["fix3end"] = min(T["oil3"] + 0.6, s("break4") - 0.5)
        T["clean1"] = max(T["cleans"], s("break4") + 0.9)
        T["not"] = max(T["not"], T["surprise"] + 0.6)
        T["spread"] = max(T["spread"], T["not"] + 0.8)
        T["fix4end"] = min(T["spread"] + 0.6, e("fix4") - 0.2)
        T["grabs"] = max(T["grabs"], s("reveal") + 0.4)
        T["water5"] = max(T["water5"], T["grabs"] + 0.9)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        self.cut(s("break1") - 0.12, "mix", 1)
        self.cut(s("fix1") - 0.12, "mol", -1)
        self.cut(s("break2") - 0.12, "grab", 1)
        self.cut(s("break3") - 0.12, "rinse", -1)
        self.cut(s("break4") - 0.12, "foam", 1)
        self.cut(s("cta") - 0.12, "bottle", -1)
        self.cut(s("reveal") - 0.12, "mol", 1)
        self.cut(s("stat") - 0.12, "ph", -1)
        self.cut(s("closer") - 0.12, "bottle", 1)
        self.spans = [(T["how1"], T["fix1end"]), (T["pull1"], T["fix2end"]), (T["leave1"], T["fix3end"]),
                      (T["clean1"], T["fix4end"])]
        self.shakes = [(T["stays"], 0.3, 5), (T["how1"] - 0.1, 0.3, 5), (T["balls"], 0.3, 5), (T["oil3"], 0.3, 5),
                       (T["surprise"], 0.35, 6), (T["s1"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1B2036", "#070B1F"])

    def cam_for(self, ph, t):
        c0, c1 = self.CAMS[ph]
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    def bg(self, c, t, stars=0.5):
        vrect(c, 0, 0, W, 1260, BG, [0.0, 0.5, 1.0])
        v2.stars(c, W, H, t, stars, dx=-t * 5)

    def foot(self, c, col="#05070F"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", col]))

    def say(self, c, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        s_ = self.L.get(key, key)
        if self.rtl:
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    def q(self, c, t, t0, x, y, size=170):
        k = prog(t, t0 - 0.2, t0 + 0.2)
        text(c, "?", x, y - 12 * math.sin(t * 4), size, HILITE, "Poppins-Black", a=k, stroke_color="#0B0B0B", stroke_w=12)

    def sc(self, tw, x, y):
        """World point -> screen point at world time tw."""
        return self.to_screen(self.cam_for(self.phase(tw), tw), x, y)

    # ------------------------------------------------------------------ set: hair (hook)
    def draw_hair(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("hook", t))
        strand(c, STRAND, 66)
        drip = prog(t, T["rinse"] + 0.4, T["rinse"] + 0.9)
        for k in range(6):                                                  # the water runs off the hair
            x = 110 + 170 * k
            cyc = (t * 0.9 + k * 0.37) % 1.0
            water_drop(c, x, strand_y(STRAND, x) + 34 + cyc * cyc * 190, 0.5, drip * (1 - cyc ** 3))
        pulse = bump(t, T["stays"], T["stays"] + 0.9)
        for i, (u, r) in enumerate(HAIR_OIL):                               # the oil does not
            bx, by = strand_xy(STRAND, u)
            oil_blob(c, bx, by - 20, r * (1.0 + 0.04 * math.sin(t * 2.2 + i * 1.7)))
            add_glow(c, bx, by - 20, r * 2.3, OIL, 0.6 * pulse)
            ring(c, bx, by - 20, r, r + 70, prog(t, T["stays"], T["stays"] + 0.8), OIL, 0.8)
        for i, (x, ph) in enumerate(HAIR_DROPS):                            # the rinse
            on = prog(t, T["rinse"] + 0.05 * i, T["rinse"] + 0.3 + 0.05 * i) if i < 5 else prog(t, T["hour"] - 0.1, T["hour"] + 0.3)
            if on <= 0:
                continue
            hit = hair_surface(x)
            u = ((t - ph) / 0.85) % 1.0
            if u < 0.9:
                water_drop(c, x, lerp(430, hit - 18, (u / 0.9) ** 2), 0.8, on)
            else:
                sp = (u - 0.9) / 0.1
                for sgn in (-1, 1):
                    c.drawCircle(x + sgn * 46 * sp, hit - 8 - 30 * math.sin(sp * math.pi), 7 * (1 - sp), P(WATER, 0.9 * on))
        clock(c, 900, 540, 78, prog(t, T["hour"] - 0.1, T["stays"] + 0.2), prog(t, T["hour"] - 0.3, T["hour"] + 0.1))
        c.restore()
        self.foot(c)

    def ui_hair(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "rinse", T["rinse"] - 0.2, T["hour"] - 0.25, accent=CYAN, size=44)
        self.chip(540, 330, "hour", T["hour"] - 0.25, T["stays"] - 0.25, accent=GOLD, size=52)
        self.chip(540, 330, "stays", T["stays"] - 0.25, s("break1") - 0.1, accent=WARN, size=50)

    # ------------------------------------------------------------------ set: mix (break1)
    def draw_mix(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("break1", t))
        shk = bump(t, T["mix"] - 0.5, T["mix"] + 0.3)
        lay_out = prog(t, T["mix"] - 0.55, T["mix"] - 0.25)                 # shaken: the oil layer breaks into drops
        lay_back = prog(t, T["mix"] + 1.3, T["mix"] + 1.9)                  # and the drops rise and join up again
        layer = (1 - lay_out) + lay_out * lay_back
        k = e_io(prog(t, T["mix"] - 0.1, T["mix"] + 1.5))
        ba = lay_out * (1 - lay_back)
        blobs = []
        for i, (sx, sy, fx_, fy, r) in enumerate(MIX_BLOBS):
            blobs.append((lerp(sx, fx_, k) + math.sin(t * 3 + i) * 5 * (1 - k), lerp(sy, fy, k) + math.cos(t * 2.6 + i) * 5 * (1 - k),
                          r * (1 + 0.3 * k), ba))
        c.save()
        c.translate(540, 1130)
        c.rotate(5.0 * math.sin((t - T["mix"]) * 24) * shk)
        c.translate(-540, -1130)
        beaker(c, t, layer, blobs)
        c.restore()
        p = prog(t, T["out"] - 0.4, T["out"] + 0.3)                         # an arrow: get the oil out
        if p > 0.01:
            path = skia.Path()
            path.moveTo(740, 745)
            path.cubicTo(810, 745, 840, 690, 815, 606)
            seg = skia.Path()
            m = skia.PathMeasure(path, False)
            m.getSegment(0, m.getLength() * p, seg, True)
            c.drawPath(seg, P("#FFFFFF", 0.9, stroke=7))
            if p > 0.98:
                ah = skia.Path()
                ah.moveTo(815, 556)
                ah.lineTo(786, 612)
                ah.lineTo(844, 612)
                ah.close()
                c.drawPath(ah, P("#FFFFFF", 0.95))
        self.q(c, t, T["how1"], 925, 800, 150)
        c.restore()
        self.foot(c)

    def ui_mix(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "nomix", s("break1") + 0.1, T["how1"] - 0.3, accent=CYAN, size=40)
        self.chip(540, 330, "how", T["how1"] - 0.3, s("fix1") - 0.1, accent=WARN, size=36)
        cam = self.cam_for("break1", tw)
        ax, ay = self.to_screen(cam, 330, 756)
        self.label(ax, ay, 170, ay - 100, "oil", s("break1") + 0.3, T["how1"] - 0.1, accent=OIL, size=34)
        bx, by = self.to_screen(cam, 340, 980)
        self.label(bx, by, 170, by + 80, "water", s("break1") + 0.6, T["how1"] - 0.1, accent=WATER, size=34)
        self.badge("alert", T["how1"], s("fix1") - 0.2, x=950, y=520)
        self.red(T["how1"], 1.0)

    # ------------------------------------------------------------------ set: mol (fix1, reveal)
    def draw_mol(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        ms, hx, hy = 4.4, 410, 800
        tx, ty = hx + 78 * ms, hy
        if ph == "fix1":
            k = e_back(prog(t, s("fix1") + 0.05, s("fix1") + 0.5))
            gw = bump(t, T["water"] - 0.05, T["water"] + 1.3)
            go = bump(t, T["oil"] - 0.05, T["oil"] + 1.3)
            if k > 0.01:
                c.save()
                c.translate(540, hy)
                c.scale(k, k)
                c.translate(-540, -hy)
                mol(c, hx, hy, 0, ms, 1.0, t * 0.8, glow_h=gw, glow_t=go)
                c.restore()
            ring(c, hx, hy, 84, 160, prog(t, T["ends"] - 0.1, T["ends"] + 0.8), HILITE, 0.9, 8)
            ring(c, tx, ty, 40, 130, prog(t, T["ends"] + 0.15, T["ends"] + 1.0), HILITE, 0.9, 8)
            for j, (sy_, ang) in enumerate(((-190, 215), (0, 180), (190, 145))):      # water comes to the head
                kk = e_in(prog(t, T["water"] - 0.6 + 0.08 * j, T["water"] + 0.05 + 0.08 * j))
                dx_, dy_ = hx + math.cos(math.radians(ang)) * 124, hy + math.sin(math.radians(ang)) * 124
                water_drop(c, lerp(70, dx_, kk), lerp(hy + sy_, dy_, kk), 1.3, prog(t, T["water"] - 0.85 + 0.08 * j, T["water"] - 0.65 + 0.08 * j))
            for j, (ox, oy, r) in enumerate(((tx + 44, ty - 48, 34), (tx + 54, ty + 40, 26))):    # oil comes to the tail
                kk = e_in(prog(t, T["oil"] - 0.6 + 0.1 * j, T["oil"] + 0.05 + 0.1 * j))
                oil_blob(c, lerp(1010, ox, kk), lerp(oy + (260 if j == 0 else -260), oy, kk), r, prog(t, T["oil"] - 0.85 + 0.1 * j, T["oil"] - 0.65 + 0.1 * j))
        else:
            gw = bump(t, T["water5"] + 0.2, T["water5"] + 1.5)
            go = bump(t, T["grabs"] + 0.25, T["grabs"] + 1.4)
            mol(c, hx, hy, 0, ms, 1.0, t * 0.8, glow_h=gw, glow_t=go)
            k0 = e_back(prog(t, T["oil5"] - 0.1, T["oil5"] + 0.35))
            kg = e_in(prog(t, T["grabs"] - 0.1, T["grabs"] + 0.5))
            if k0 > 0.01:
                oil_blob(c, lerp(930, tx + 48, kg), lerp(640, ty - 6, kg), 54 * k0)
            kw0 = e_back(prog(t, T["grabs"] + 0.3, T["grabs"] + 0.7))
            kw = e_in(prog(t, T["water5"] - 0.1, T["water5"] + 0.5))
            if kw0 > 0.01:
                water_drop(c, lerp(140, hx - 124, kw), lerp(640, hy - 8, kw), 2.0 * kw0)
        c.restore()
        self.foot(c)

    def ui_mol(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 330, "mols", s("fix1") + 0.1, T["ends"] - 0.2, accent=CYAN, size=46)
            self.chip(540, 330, "twoends", T["ends"] - 0.2, s("break2") - 0.12, accent=HILITE, size=56)
            ax, ay = self.sc(tw, 410, 722)
            self.label(ax, ay, ax - 60, ay - 128, "lw", T["water"] - 0.5, s("break2") - 0.2, accent=WATER, size=34)
            bx, by = self.sc(tw, 690, 836)
            self.label(bx, by, bx - 10, by + 130, "lo", T["oil"] - 0.9, s("break2") - 0.2, accent=OIL, size=34)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "mols", s("reveal") + 0.1, T["grabs"] - 0.2, accent=CYAN, size=46)
            self.chip(540, 330, "grabs", T["grabs"] - 0.2, T["water5"] - 0.2, accent=OIL, size=46)
            self.chip(540, 330, "grabw", T["water5"] - 0.2, s("stat") - 0.1, accent=WATER, size=46)

    # ------------------------------------------------------------------ set: grab (break2, fix2)
    def draw_grab(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        r = 105
        strand(c, STRAND, 66)
        lift = e_io(prog(t, T["inside"] + 0.1, T["inside"] + 1.2)) * 150 if ph == "fix2" else 0.0
        bx, by = 540, 838 - lift
        if ph == "fix2":
            kk = lambda i: prog(t, T["grab"] + 0.05 * i, T["grab"] + 0.05 * i + 0.9)                  # noqa: E731
            shell = prog(t, T["balls"], T["balls"] + 0.5)
            heads = bump(t, T["outside"] - 0.1, T["outside"] + 1.4)
            glow = bump(t, T["inside"] - 0.1, T["inside"] + 1.0)
        else:
            kk = lambda i: 0.0                                                                       # noqa: E731
            shell, heads, glow = 0.0, 0.0, 0.0
        oil_blob(c, bx, by, r)
        add_glow(c, bx, by, r * 1.8, OIL, 0.7 * glow)
        if shell > 0:
            c.drawCircle(bx, by, r * 1.56, P(WATER, 0.07 * shell))
            c.drawCircle(bx, by, r * 1.56, P(WATER, 0.4 * shell, stroke=5))
        gather(c, bx, by, r, kk, t, 1.0, heads)
        if ph == "fix2":
            for j, (dx, dy, sz, ph_) in enumerate(((-130, -36, 1.0, 0.0), (10, -60, 0.8, 1.3), (140, -30, 1.1, 2.4))):
                kq = prog(t, T["inside"] + 0.9 + 0.12 * j, T["inside"] + 1.2 + 0.12 * j)
                star4(c, 540 + dx, 930 + dy, sz * (0.8 + 0.2 * math.sin(t * 5 + ph_)), kq * (1 - prog(t, T["outside"] + 1.5, T["outside"] + 2.2)))
        else:
            self.q(c, t, T["pull1"], 540, 600)
        c.restore()
        self.foot(c)

    def ui_grab(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 330, "notenough", s("break2") + 0.1, T["pull1"] - 0.3, accent=WARN, size=44)
            self.chip(540, 330, "pull", T["pull1"] - 0.3, s("fix2") - 0.1, accent=WARN, size=38)
            self.badge("alert", T["pull1"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["pull1"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "grab", s("fix2") + 0.1, T["balls"] - 0.2, accent=OIL, size=38)
            self.chip(540, 330, "ball", T["balls"] - 0.2, T["inside"] - 0.2, accent=CYAN, size=56)
            self.chip(540, 330, "inside", T["inside"] - 0.2, T["outside"] - 0.2, accent=OIL, size=56)
            self.chip(540, 330, "outside", T["outside"] - 0.2, s("break3") - 0.12, accent=WATER, size=44)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: rinse (break3, fix3)
    def draw_rinse(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        strand(c, STRAND_R, 66)
        r = 64
        if ph == "fix3":
            heads = bump(t, T["outside3"] - 0.1, T["outside3"] + 1.6)
            flow = prog(t, T["rinse3"] - 0.1, T["rinse3"] + 0.4) * (1 - prog(t, T["oil3"] + 1.4, T["oil3"] + 2.2))
            t_c0 = T["rinse3"] + 0.3
            glow = bump(t, T["oil3"] - 0.3, T["oil3"] + 1.0)
        else:
            heads, flow, t_c0, glow = 0.0, 0.0, 1e9, 0.0
        for i, u in enumerate(BALL_U):
            bx, by = strand_xy(STRAND_R, u)
            by -= 86
            kc = e_in(prog(t, t_c0 + 0.1 * i, t_c0 + 0.1 * i + 1.5))
            wig = 3.0 * math.sin(t * 9 + i) * bump(t, T["leave1"] - 0.2, T["leave1"] + 0.7) if ph == "break3" else 0.0
            add_glow(c, bx + 760 * kc, by + 330 * kc, r * 1.9, OIL, 0.45 * glow)
            micelle(c, bx + 760 * kc + wig, by + 330 * kc, r, t + i * 0.7, 1.0, heads, n=11)
        if flow > 0.01:                                                      # the rinse: streaks running down across the picture
            for i in range(26):
                sp = (t * 900 + i * 173) % 1500
                x1, y1 = -300 + sp * 0.96, 330 + (i * 89) % 430 + sp * 0.43
                c.drawLine(x1, y1, x1 + 110, y1 + 50, P(WATER, 0.62 * flow, stroke=8))
                c.drawLine(x1 + 6, y1 + 2, x1 + 76, y1 + 34, P("#FFFFFF", 0.45 * flow, stroke=2.5))
        if ph == "fix3":
            for j, (u, sz) in enumerate(((0.18, 1.0), (0.4, 0.8), (0.62, 1.1), (0.82, 0.9))):
                px, py = strand_xy(STRAND_R, u)
                kq = prog(t, T["oil3"] + 0.7 + 0.12 * j, T["oil3"] + 1.0 + 0.12 * j)
                star4(c, px, py - 46, sz * (0.8 + 0.2 * math.sin(t * 5 + j)), kq)
        else:
            self.q(c, t, T["leave1"], 860, 720, 150)
        c.restore()
        self.foot(c)

    def ui_rinse(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "still", s("break3") + 0.1, T["leave1"] - 0.3, accent=WARN, size=36)
            self.chip(540, 330, "leave", T["leave1"] - 0.3, s("fix3") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["leave1"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["leave1"], 1.0)
        elif ph == "fix3":
            self.chip(540, 330, "outlove", s("fix3") + 0.1, T["rinse3"] - 0.2, accent=WATER, size=40)
            self.chip(540, 330, "carry", T["rinse3"] - 0.2, T["oil3"] - 0.2, accent=CYAN, size=42)
            self.chip(540, 330, "clean", T["oil3"] - 0.2, s("break4") - 0.12, accent=OIL, size=56)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: foam (break4, fix4)
    def draw_foam(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        strand(c, STRAND, 66)
        sp = e_io(prog(t, T["spread"] - 0.1, T["spread"] + 1.3)) if ph == "fix4" else 0.0
        if sp > 0.01:                                                        # the shampoo coats the hair as the foam spreads
            c.save()
            c.clipRect(R(540 - 620 * sp, 700, 1240 * sp, 500))
            path = skia.Path()
            path.moveTo(*STRAND[0])
            path.cubicTo(*STRAND[1], *STRAND[2], *STRAND[3])
            c.drawPath(path, P("#BAE6FD", 0.55, stroke=74))
            c.drawPath(path, P("#FFFFFF", 0.4, stroke=10))
            c.restore()
        t0 = s("break4") + 0.1
        for i, (x, y, r, rk) in enumerate(FOAM):
            k = e_back(prog(t, t0 + 0.034 * rk, t0 + 0.034 * rk + 0.3))
            if k <= 0.01:
                continue
            bx = 540 + (x - 540) * lerp(1.0, 2.7, sp)
            bx = clamp(bx, 50, 1030)
            by = 936 - (936 - y) * lerp(1.0, 0.3, sp) - 8 * math.sin(t * 1.7 + i) * (1 - sp)
            bubble(c, bx, by, r * k * lerp(1.0, 0.8, sp))
        if ph == "break4":
            self.q(c, t, T["clean1"], 800, 700, 150)
        else:
            qa = bump(t, T["surprise"] - 0.1, T["not"] - 0.05)
            if qa > 0.01:
                text(c, "!", 540, 640 - 8 * math.sin(t * 20) * qa, 230 * qa, HILITE, "Poppins-Black", a=clamp(qa * 2),
                     stroke_color="#0B0B0B", stroke_w=12)
            kn = e_back(prog(t, T["not"] - 0.1, T["not"] + 0.35))
            if kn > 0.01:                                                    # foam is not the same as clean
                c.save()
                c.translate(500, 600)
                c.scale(kn, kn)
                foam_icon(c, -240, 0, 1.3)
                clean_icon(c, 225, 8, 1.1, 1.0, t)
                c.drawRRect(rr(-52, -34, 104, 15, 7), P(WARN, 0.97))
                c.drawRRect(rr(-52, 8, 104, 15, 7), P(WARN, 0.97))
                c.drawLine(-30, 44, 30, -62, P(WARN, 0.97, stroke=15))
                c.restore()
        c.restore()
        self.foot(c)

    def ui_foam(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "lots", s("break4") + 0.1, T["clean1"] - 0.3, accent=CYAN, size=54)
            self.chip(540, 330, "foamq", T["clean1"] - 0.3, s("fix4") - 0.1, accent=WARN, size=42)
            self.badge("alert", T["clean1"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["clean1"], 1.0)
        elif ph == "fix4":
            self.chip(540, 330, "surprise", s("fix4") + 0.1, T["not"] - 0.2, accent=HILITE, size=56)
            self.chip(540, 330, "notclean", T["not"] - 0.2, T["spread"] - 0.2, accent=WARN, size=42)
            self.chip(540, 330, "spreadsh", T["spread"] - 0.2, s("cta") - 0.12, accent=CYAN, size=42)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: ph (stat)
    def draw_ph(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.35
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        x0, x1, by_, bh = 90, 990, 900, 56
        px = lambda v: x0 + (x1 - x0) * v / 14.0                              # noqa: E731
        ph_bar(c, x0, x1, by_, bh)
        for v in (0, 7, 14):
            text(c, str(v), px(v), by_ + bh + 58, 40, "#E2E8F0", "Poppins-Bold", a=0.9)
        self.say(c, "acid", 190, by_ - 40, 40, "#FCA5A5")
        self.say(c, "base", 890, by_ - 40, 40, "#C4B5FD")
        k1 = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.35))
        k2 = e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.35))
        k3 = e_back(prog(t, T["s3"] - 0.1, T["s3"] + 0.35))
        for kx, v in ((k1, 5), (k2, 7), (k3, 5)):
            if kx > 0.01:
                add_glow(c, px(v), by_ + bh / 2, 60, "#FFFFFF", 0.35 * kx)
        pin(c, px(5), by_, True, "hair", k1)
        pin(c, px(7), by_, True, "water", k2)
        pin(c, px(5), by_ + bh, False, "bottle", k3)
        if k3 > 0.01:
            kl = prog(t, T["s3"] + 0.1, T["s3"] + 0.6)
            c.drawLine(px(5), by_ + 8, px(5), by_ + 8 + (bh - 16) * kl, P("#FFFFFF", 0.95, stroke=6))
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: bottle (cta, closer, tag)
    def draw_bottle(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("cta", "closer", "tag"):
            ph = "closer"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for(ph, t))
        for i in range(22):                                                  # bubbles drifting up behind
            x = 80 + (i * 197) % 920 + 26 * math.sin(t * 0.8 + i)
            y = 1330 - (t * (36 + (i % 5) * 14) + i * 131) % 1000
            bubble(c, x, y, 12 + (i * 7) % 28, 0.5)
        if ph == "tag":
            kx = e_io(prog(t, s("tag") + 0.1, s("tag") + 0.8))
            bx, sz = lerp(540, 290, kx), lerp(1.2, 1.0, kx)
        else:
            bx, sz = 540, 1.2
        by = 860 + 8 * math.sin(t * 1.6)
        add_glow(c, bx, by, 380, WATER, 0.22)
        bottle(c, bx, by, sz)
        nx, ny = bx + 112 * sz, by - 297 * sz                                # foam from the pump
        for i in range(14):
            u = (t * 0.5 + i / 14.0) % 1.0
            bubble(c, nx + 14 + 96 * u + 8 * math.sin(i * 2 + t * 2), ny - 14 - 104 * u * (1.15 - 0.5 * u), (10 + 6 * (i % 3)) * (0.5 + u),
                   (1 - u ** 3) * 0.95)
        if ph == "closer":
            for j, (dx, dy, ss, ph_) in enumerate(((-250, -230, 1.0, 0.0), (240, -150, 0.8, 1.7), (-210, 90, 0.7, 3.1), (260, 150, 0.9, 4.4))):
                star4(c, bx + dx, by + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        if ph == "tag":
            for key, cy_, col, t0 in (("tagrinse", 740, GOOD, T["rinset"]), ("taglather", 970, WARN, T["lather"])):
                k = e_back(prog(t, t0 - 0.25, t0 + 0.2))
                if k <= 0.01:
                    continue
                c.save()
                c.translate(735, cy_)
                c.scale(k, k)
                v2.glass(c, -240, -85, 480, 170, r=34)
                c.drawCircle(-182, 0, 46, P(col, 0.95))
                if col == GOOD:
                    ck = skia.Path()
                    ck.moveTo(-204, 2)
                    ck.lineTo(-188, 20)
                    ck.lineTo(-158, -18)
                    c.drawPath(ck, P("#0B1220", 1.0, stroke=11))
                else:
                    c.drawLine(-200, -18, -164, 18, P("#0B1220", 1.0, stroke=11))
                    c.drawLine(-200, 18, -164, -18, P("#0B1220", 1.0, stroke=11))
                self.say(c, key, 36, 28, 76, "#F8FAFC")
                ks = prog(t, t0 + 0.1, t0 + 0.5) if col == WARN else 0.0
                if ks > 0:
                    c.drawLine(-120, 6, -120 + 340 * ks, 6, P(WARN, 0.97, stroke=11))
                c.restore()
        c.restore()
        self.foot(c)

    def ui_bottle(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)
        elif ph == "tag":
            self.chip(540, 330, "tagwhy", s("tag") + 0.1, T["rinset"] - 0.1, accent=CYAN, size=50)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hiss(1.6, 3), -22), (T["rinse"], sfx.pop(20), -8), (T["hour"], sfx.riser(0.8, 21), -14),
              (T["stays"], sfx.thunk(22), -6), (T["stays"] + 0.2, sfx.womp(), -12)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6)]
        ev += [(T["mix"] - 0.45 + 0.12 * j, sfx.click(25 + j), -9) for j in range(4)]
        ev += [(T["how1"], sfx.womp(), -10), (T["how1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["molecules"], sfx.pop(31), -5),
               (T["ends"], sfx.tick(), -8), (T["water"], sfx.sparkle(0.6, 6, 32), -10), (T["oil"], sfx.sparkle(0.6, 6, 33), -10),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 34), -6), (T["pull1"], sfx.womp(), -10),
               (T["pull1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["grab"], sfx.riser(0.9, 41), -12),
               (T["balls"], sfx.pop(42), -4), (T["inside"], sfx.whoosh(0.6, True, 43), -10),
               (T["outside"], sfx.sparkle(0.7, 9, 44), -10), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["leave1"], sfx.womp(), -10),
               (T["leave1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 51), -6), (T["outside3"], sfx.sparkle(0.6, 6, 52), -10),
               (T["rinse3"], sfx.hiss(1.4, 53), -10), (T["rinse3"] + 0.3, sfx.whoosh(1.0, True, 54), -10),
               (T["oil3"], sfx.pop(55), -4), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 56), -6)]
        ev += [(s("break4") + 0.1 + 0.034 * k, sfx.pop(60 + k % 7), -16) for k in range(0, 46, 5)]
        ev += [(T["clean1"], sfx.womp(), -10), (T["clean1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 57), -6), (T["surprise"], sfx.pop(70), -4),
               (T["not"], sfx.buzz(0.3), -12), (T["not"] + 0.05, sfx.pop(71), -5), (T["spread"], sfx.whoosh(0.9, True, 72), -10),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["oil5"], sfx.pop(95), -6), (T["grabs"], sfx.pop(96), -4),
               (T["grabs"] + 0.02, sfx.sparkle(0.6, 6, 97), -10), (T["water5"], sfx.pop(98), -4),
               (T["water5"] + 0.02, sfx.sparkle(0.6, 6, 99), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3),
               (T["s3"], sfx.pop(200), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["rinset"], sfx.ding(), -8), (T["lather"], sfx.womp(), -8)]
        return ev


NAME = "shampoo"
EPISODE = Shampoo
