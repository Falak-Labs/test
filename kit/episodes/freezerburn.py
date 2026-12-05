"""Episode 154 - freezer burn (a frozen steak loses its ice without melting: ice can turn straight into vapor, called
sublimation; the dry grey patches are the result; a loose wrap lets air reach the food so the vapor escapes and turns to frost
inside the bag; wrap tight and push the air out, a vacuum sealer or a straw does it; every time the freezer door opens the
freezer warms and cools, which speeds it up; keep it at 0 F (minus 18 C) or colder so the ice stays solid; no wrap stops it
forever: eat frozen food within two to four months and write the date on the bag; food safety pages say freezer-burned food is
still safe, just dry - the researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up steak, bag, freezer and
pizza, no brand, no faces.

Sets: steak (hook: a frozen steak loses its frost crystals as vapor; break1: dry grey patches grow, why?; cta; reveal: the ice
turns straight into vapor, still safe, just dry; closer), sub (fix1: an ice cube skips the puddle and turns straight into a vapor
cloud), bag (break2: a loose bag, vapor escapes and turns to frost on the inside; fix2: the bag is wrapped tight, the air pushed
out, a vacuum sealer and a straw), temp (break3: the door opens, the temperature line spikes; fix3: the line settles at the
zero line), cal (break4: a year of month tiles go by and the grey spreads; fix4: the first four months turn green, a date is
written on the bag), stat (0 F and 2-4 months: a thermometer and a calendar), pizza (tag: the pizza at the back of the freezer).
"""
from v2_base import *  # noqa: F401,F403
from shampoo import cub, star4, ring  # noqa: F401  (small drawing helpers shared with the shampoo scene)

ICE_L, ICE_M, ICE_D = "#E8F8FF", "#BDE9FF", "#5CC0F0"
MEAT, MEAT_D, MEAT_L, FAT = "#C93C4A", "#8A2230", "#E8666C", "#F7E4D8"
GREY, GREY_D, GREY_L = "#8F8A83", "#6B665F", "#BDB7AD"
CYAN, GOLD, RED, GREEN = "#7DD3FC", "#FBBF24", "#FF4D4F", "#34D399"
BG = ["#0B1030", "#141C48", "#0B1030"]


# ---------------------------------------------------------------------------------------------- small things
def smooth_path(pts, closed=True):
    """A smooth closed curve through the points (Catmull-Rom turned into cubic pieces)."""
    n = len(pts)
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        p.cubicTo(p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0,
                  p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0, p2[0], p2[1])
    if closed:
        p.close()
    return p


def snowflake(c, x, y, r, a=1.0, rot=0.0):
    """A six-armed ice crystal."""
    if a <= 0.02 or r < 2.0:
        return
    p = P("#F2FBFF", a, stroke=max(1.8, r * 0.17))
    for k in range(3):
        an = math.radians(rot + k * 60)
        dx, dy = math.cos(an) * r, math.sin(an) * r
        c.drawLine(x - dx, y - dy, x + dx, y + dy, p)
        for sg in (-1, 1):
            bx, by = x + dx * 0.5 * sg, y + dy * 0.5 * sg
            for off in (-40, 40):
                a2 = an + math.radians(off) + (math.pi if sg < 0 else 0.0)
                c.drawLine(bx, by, bx + math.cos(a2) * r * 0.36, by + math.sin(a2) * r * 0.36, p)
    if r > 9:
        add_glow(c, x, y, r * 1.5, "#9ADBFF", 0.28 * a)


def wisp(c, x, y, t, seed, a=1.0, h=100.0):
    """Vapor rising from a point: three soft puffs that grow and fade."""
    if a <= 0.02:
        return
    u0 = (t * 0.5 + seed * 0.37) % 1.0
    for k in range(3):
        u = (u0 + k / 3.0) % 1.0
        c.drawCircle(x + 12 * math.sin(u * 5 + seed + k), y - u * h, 5 + 19 * u, P("#DDF4FF", a * 0.5 * (1 - u) ** 1.4))


STEAK_PTS = [(-248, -14), (-232, -92), (-168, -138), (-58, -148), (58, -136), (162, -146), (236, -96), (256, -6), (238, 84),
             (168, 142), (58, 152), (-52, 138), (-150, 150), (-232, 98)]
MARBLE = [(-230, -60, -40, -100, 18), (-200, 20, 40, -20, -22), (-120, 100, 160, 50, 14), (60, -120, 230, -40, -16),
          (-60, 40, 190, 110, 20), (-240, 70, -90, 20, -12)]
PATCHES = [(-120, -40, 80, 58, 1), (80, 20, 96, 66, 2), (-10, 84, 72, 46, 3), (160, -66, 58, 44, 4), (-172, 72, 52, 40, 5)]
_r = random.Random(5)
FROST = []
while len(FROST) < 30:
    _px, _py = _r.uniform(-220, 220), _r.uniform(-120, 124)
    if (_px / 230.0) ** 2 + (_py / 128.0) ** 2 < 1.0:
        FROST.append((_px, _py, _r.uniform(8, 17), _r.uniform(0, 60), _r.random()))   # x, y, radius, turn, vanish rank


def patch(c, px, py, rx, ry, g, seed, a=1.0):
    """A dry grey patch that grows with g (0..1): a pale dried rim, a leathery speckle."""
    if g <= 0.01:
        return
    rng = random.Random(seed * 13)
    pts = []
    for i in range(9):
        th = i * 2 * math.pi / 9
        k = (0.82 + 0.3 * rng.random()) * g
        pts.append((px + math.cos(th) * rx * k, py + math.sin(th) * ry * k))
    path = smooth_path(pts)
    c.drawPath(path, P(GREY, 0.95 * a))
    c.drawPath(path, P(GREY_L, 0.55 * a, stroke=7))
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    for _ in range(16):
        c.drawCircle(px + rng.uniform(-rx, rx) * g, py + rng.uniform(-ry, ry) * g, rng.uniform(2, 5) * g + 0.5, P(GREY_D, 0.55 * a))
    for _ in range(7):
        sx, sy = px + rng.uniform(-rx * 0.8, rx * 0.8) * g, py + rng.uniform(-ry * 0.8, ry * 0.8) * g
        c.drawLine(sx, sy, sx + rng.uniform(8, 20) * g, sy + rng.uniform(-6, 6) * g, P(GREY_L, 0.4 * a, stroke=3))
    c.restore()


def steak(c, x, y, s, t, frost=1.0, grey=(), rot=-5.0, a=1.0, wisps=0.0, wh=100.0):
    """A made-up steak: grey = growth of the five patches, frost = share of the ice crystals left, wisps = vapor off them."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawOval(R(-250, 126, 500, 54), P("#000000", 0.38 * a, blur=18))
    body = smooth_path(STEAK_PTS)
    c.drawPath(body, rad_paint(-90, -70, 430, [MEAT_L, MEAT, MEAT_D], [0.0, 0.5, 1.0], a))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    for x0, y0, x1, y1, bend in MARBLE:
        m = skia.Path()
        m.moveTo(x0, y0)
        m.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + bend, x1, y1)
        c.drawPath(m, P("#F7C9C4", 0.34 * a, stroke=7))
    for g, (px, py, rx, ry, sd) in zip(grey, PATCHES):
        patch(c, px, py, rx, ry, g, sd, a)
    c.drawOval(R(-215, -132, 290, 72), P("#FFFFFF", 0.10 * a))
    c.restore()
    c.drawPath(body, P(FAT, a, stroke=18))
    c.drawPath(body, P("#E9B9AA", 0.85 * a, stroke=5))
    for i, (fx_, fy_, fr, fro, rank) in enumerate(FROST):
        k = clamp((frost * 1.3 - rank * 0.9) * 3.0)
        if k <= 0.02:
            continue
        snowflake(c, fx_, fy_, fr * (0.55 + 0.45 * k), a * k, fro + math.sin(t * 0.7 + i) * 6)
        if wisps > 0.02 and i % 2 == 0:
            wisp(c, fx_, fy_ - 6, t, i, a * k * wisps, wh)
    c.restore()


def ice_cube(c, x, y, s=1.0, a=1.0, t=0.0):
    if a <= 0.01 or s <= 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-95, 84, 190, 26, 13), P("#000000", 0.30 * a, blur=14))
    c.drawRRect(rr(-95, -95, 190, 190, 34), lin_paint(-95, -95, 95, 95, [(ICE_L, 0.95), (ICE_M, 0.88), (ICE_D, 0.92)], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-95, -95, 190, 190, 34), P("#FFFFFF", 0.8 * a, stroke=5))
    c.drawRRect(rr(-70, -72, 70, 18, 9), P("#FFFFFF", 0.65 * a))
    c.drawLine(-40, 14, 22, 72, P("#FFFFFF", 0.35 * a, stroke=4))
    snowflake(c, 24, -4, 32, 0.9 * a, t * 10)
    c.restore()


def vapor_cloud(c, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.01 or s <= 0.02:
        return
    add_glow(c, x, y, 210 * s, "#BFE9FF", 0.25 * a)
    for i, (dx, dy, r) in enumerate(((-90, 20, 70), (-20, -30, 90), (70, 10, 78), (150, 40, 56), (-150, 50, 50), (20, 60, 66))):
        px = x + (dx + 6 * math.sin(t * 1.2 + i)) * s
        py = y + (dy + 5 * math.cos(t * 1.0 + i * 1.7)) * s
        c.drawCircle(px, py, r * s, rad_paint(px - r * s * 0.3, py - r * s * 0.3, r * s * 1.4,
                                              [("#FFFFFF", 0.95), ("#D6EEFF", 0.85), ("#9DCBF2", 0.55)], [0.0, 0.6, 1.0], a))


def puddle(c, x, y, s=1.0, a=1.0):
    """A dashed ghost of a puddle: the one ice never makes."""
    pts = [(-150, 0), (-100, -26), (0, -34), (110, -24), (160, 6), (100, 30), (0, 36), (-110, 28)]
    path = smooth_path([(x + px * s, y + py * s) for px, py in pts])
    c.drawPath(path, P("#38BDF8", 0.14 * a))
    p = P(CYAN, 0.8 * a, stroke=5)
    p.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
    c.drawPath(path, p)


def cross(c, x, y, k=1.0, a=1.0, size=44):
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for col, w in (("#0B0B0B", 27), (WARN, 17)):
        c.drawLine(-size, -size, size, size, P(col, a, stroke=w))
        c.drawLine(-size, size, size, -size, P(col, a, stroke=w))
    c.restore()


BAG_LOOSE = [(-330, -250), (-60, -262), (60, -262), (330, -250), (352, -100), (340, 60), (300, 200), (120, 236), (-120, 236),
             (-300, 200), (-340, 60), (-352, -100)]
BAG_TIGHT = [(-262, -196), (-60, -204), (60, -204), (262, -196), (278, -70), (262, 70), (236, 160), (110, 178), (-110, 178),
             (-236, 160), (-262, 70), (-278, -70)]
AIR_DOTS = [(-290, -130), (-300, -20), (-310, 90), (-250, 170), (-90, 205), (90, 205), (255, 170), (310, 90), (300, -20),
            (290, -130), (-220, -215), (230, -215)]


def bag_pts(k):
    return [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(BAG_LOOSE, BAG_TIGHT)]


def bag(c, k, a=1.0):
    """A clear freezer bag: k = 0 loose and baggy, 1 wrapped tight; a zipper at the top."""
    path = smooth_path(bag_pts(k))
    c.drawPath(path, P("#BFE6FF", 0.10 * a))
    c.drawPath(path, P("#DDF2FF", 0.78 * a, stroke=5))
    zy = lerp(-228, -176, k)
    c.drawLine(-190, zy, 190, zy, P("#DDF2FF", 0.9 * a, stroke=6))
    c.drawLine(-190, zy + 13, 190, zy + 13, P("#8FC3E8", 0.7 * a, stroke=3))
    c.drawRRect(rr(150, zy - 16, 34, 30, 8), P(CYAN, a))
    hl = skia.Path()
    hl.moveTo(lerp(-330, -258, k), lerp(-150, -110, k))
    hl.quadTo(lerp(-345, -272, k), lerp(-60, -30, k), lerp(-330, -262, k), lerp(40, 60, k))
    c.drawPath(hl, P("#FFFFFF", 0.5 * a, stroke=7))


def sealer_icon(c, x, y, s=1.0, t=0.0, a=1.0):
    """A made-up vacuum sealer: a box with a bag slid into it and a blue light."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-78, -4, 156, 56, 14), P("#3A4468", a))
    c.drawRRect(rr(-78, -34, 156, 36, 14), P("#4B5880", a))
    c.drawRRect(rr(-70, -26, 100, 10, 5), P("#FFFFFF", 0.18 * a))
    c.drawCircle(52, 24, 6, P(CYAN, a))
    add_glow(c, 52, 24, 30, CYAN, 0.7 * a * (0.6 + 0.4 * math.sin(t * 6)))
    bag_ = skia.Path()
    bag_.moveTo(80, -14)
    bag_.lineTo(130, -26)
    bag_.lineTo(130, 40)
    bag_.lineTo(80, 36)
    c.drawPath(bag_, P("#DDF2FF", 0.18 * a))
    c.drawPath(bag_, P("#DDF2FF", 0.85 * a, stroke=4))
    c.restore()


def straw_icon(c, x, y, s=1.0, t=0.0, a=1.0):
    """A bag corner with a straw in it and air bubbles going up the straw."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pouch = rr(-70, -40, 120, 100, 18)
    c.drawRRect(pouch, P("#DDF2FF", 0.16 * a))
    c.drawRRect(pouch, P("#DDF2FF", 0.85 * a, stroke=4))
    c.drawRRect(rr(-48, -4, 76, 44, 12), P(MEAT, 0.9 * a))
    p = P("#FFFFFF", a, stroke=13)
    c.drawLine(10, -10, 80, -76, p)
    dash = P(RED, a, stroke=13)
    dash.setPathEffect(skia.DashPathEffect.Make([11, 11], 0))
    c.drawLine(10, -10, 80, -76, dash)
    for i in range(3):
        u = (t * 0.9 + i / 3.0) % 1.0
        c.drawCircle(lerp(10, 80, u), lerp(-10, -76, u), 4.5, P("#E6F6FF", a * (1 - u * 0.4)))
    c.restore()


def freezer_door(c, x, y, k, a=1.0):
    """A little freezer front: k = 0 door shut, 1 door open (hinged on the right) with a warm light inside."""
    th = math.radians(62 * k)
    c.drawRRect(rr(x - 80, y - 116, 160, 232, 18), P("#9FB4D6", a))
    cav = rr(x - 66, y - 102, 132, 204, 12)
    c.drawRRect(cav, P("#101A33", a))
    if k > 0.02:
        add_glow(c, x - 10, y, 120, "#FFE9A8", 0.55 * k * a)
        for yy in (y - 40, y + 20):
            c.drawLine(x - 62, yy, x + 30, yy, P("#5B6C94", 0.7 * a * k, stroke=4))
    wd = 146 * math.cos(th)
    sc = 1 + 0.16 * math.sin(th)
    hx = x + 74
    pts = [(hx, y - 106), (hx - wd, y - 106 * sc), (hx - wd, y + 106 * sc), (hx, y + 106)]
    poly(c, pts, "#F1F6FF", a)
    poly(c, pts, "#7B8DB3", a, stroke=4)
    c.drawRRect(rr(hx - wd + 10, y - 26, 10, 54, 5), P("#5B6C94", a))
    c.drawRRect(rr(x - 80, y - 116, 160, 232, 18), P("#FFFFFF", 0.8 * a, stroke=4))


def pizza(c, x, y, r, t, dry=0.0, frost=1.0, a=1.0):
    """A made-up pizza under a film: pepperoni and basil on the cheese, grey patches and frost."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(r / 230.0, r / 230.0)
    c.drawOval(R(-230, 176, 460, 56), P("#000000", 0.38 * a, blur=18))
    c.drawCircle(0, 0, 230, rad_paint(-60, -60, 320, ["#E7B166", "#D1893F", "#A9622A"], [0.0, 0.6, 1.0], a))
    c.drawCircle(0, 0, 196, rad_paint(-40, -40, 270, ["#FBDB6A", "#F4C23F", "#E4A82C"], [0.0, 0.6, 1.0], a))
    for px, py, pr in ((-80, -100, 38), (60, -122, 36), (130, -20, 40), (-132, 8, 40), (-8, -8, 42), (92, 104, 38), (-92, 112, 36),
                       (-40, 150, 30)):
        c.drawCircle(px, py, pr, rad_paint(px - 8, py - 10, pr * 1.4, ["#C4403A", "#9C2B2B", "#7D1F22"], [0.0, 0.6, 1.0], a))
        c.drawCircle(px - pr * 0.3, py - pr * 0.35, pr * 0.14, P("#FFFFFF", 0.35 * a))
    for px, py, an in ((30, -50, 20), (-60, 60, -30), (110, 60, 50), (-110, -70, 10), (30, 120, -50)):
        c.save()
        c.translate(px, py)
        c.rotate(an)
        c.drawOval(R(-18, -9, 36, 18), P("#3F9F4F", 0.95 * a))
        c.restore()
    for i, (px, py, rx, ry, sd) in enumerate(((-70, -30, 90, 62, 11), (80, 40, 100, 70, 12), (-20, 110, 80, 50, 13))):
        patch(c, px, py, rx, ry, clamp(dry * 1.5 - i * 0.3), sd, a)
    c.drawCircle(0, 0, 236, P("#FFFFFF", 0.07 * a))
    c.drawCircle(0, 0, 236, P("#FFFFFF", 0.45 * a, stroke=4))
    for i, (fx_, fy_, fr, fro, rank) in enumerate(FROST):
        k = clamp((frost * 1.3 - rank * 0.9) * 3.0)
        if k > 0.02:
            snowflake(c, fx_ * 1.55, fy_ * 1.45, fr * 1.2 * (0.55 + 0.45 * k), a * k, fro)
    c.restore()


def marker(c, x, y, a=1.0, ang=-38):
    """A felt-tip pen with its tip at (x, y)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawRRect(rr(-9, -150, 18, 128, 8), P("#2B6CB0", a))
    c.drawRRect(rr(-9, -150, 18, 34, 8), P("#1E3A5F", a))
    poly(c, [(-9, -24), (9, -24), (3, 0), (-3, 0)], "#F8FAFC", a)
    c.drawLine(0, -4, 0, 0, P("#1E3A5F", a, stroke=5))
    c.restore()


def thermo(c, x, y0, y1, level, a=1.0, mark=0.5):
    """A thermometer: tube from y0 (top) to y1, a bulb under it; level 0..1 is the liquid, mark = height of the zero line."""
    if a <= 0.01:
        return
    w = 58
    c.drawRRect(rr(x - w / 2, y0, w, y1 - y0, w / 2), P("#FFFFFF", 0.10 * a))
    c.drawCircle(x, y1 + 30, 56, P("#FFFFFF", 0.10 * a))
    c.drawRRect(rr(x - w / 2, y0, w, y1 - y0, w / 2), P("#E2E8F0", 0.85 * a, stroke=5))
    c.drawCircle(x, y1 + 30, 56, P("#E2E8F0", 0.85 * a, stroke=5))
    ly = lerp(y1, y0 + 20, clamp(level))
    c.drawCircle(x, y1 + 30, 44, rad_paint(x - 12, y1 + 16, 70, ["#E0F7FF", "#38BDF8", "#0284C7"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(x - 15, ly, 30, y1 + 30 - ly, 15), lin_paint(x - 15, 0, x + 15, 0, ["#0284C7", "#7DD3FC", "#0284C7"], None, a))
    c.drawRRect(rr(x - 15, ly, 30, 12, 6), P("#E0F7FF", 0.7 * a))
    for i in range(5):
        yy = lerp(y0 + 30, y1 - 30, i / 4.0)
        big = abs(i / 4.0 - mark) < 0.01
        c.drawLine(x + w / 2 + 8, yy, x + w / 2 + (44 if big else 28), yy, P(GREEN if big else "#E2E8F0", 0.95 * a, stroke=6 if big else 4))


# ---------------------------------------------------------------------------------------------- the episode
class FreezerBurn(EpisodeV2):
    BUILD_NO = 154
    LOOK = 3
    FIRST_SET = "steak"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "FREEZER BURN", "ar_sa": "حرق الفريزر"}
    EMPH = {"en": ["FROZEN", "ICE", "MELTING", "GREY", "PATCHES", "VAPOR", "SUBLIMATION", "LOOSE", "AIR", "FROST", "TIGHT", "STRAW",
                   "DOOR", "ZERO", "EIGHTEEN", "SOLID", "FOREVER", "TWO", "FOUR", "DATE", "FOLLOW", "CONGRATS", "YOURSELF", "SAFE",
                   "DRY", "PIZZA", "WINTER"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["المجمدة", "ثلج", "يذوب", "رمادية", "بقع", "بخار", "موية", "مقفول", "الهوا", "كويس",
                                                    "القشة", "الباب", "ثمانية", "صلب", "للأبد", "شهرين", "أربعة", "التاريخ", "تابعنا",
                                                    "مبروك", "بنفسك", "صالح", "ناشف", "البيتزا", "الشتا"]]}
    KEYS = {"ar_sa": {
        ("hook", "FROZEN"): "المجمدة", ("hook", "LOSE"): "يختفي", ("hook", "ICE"): "ثلج", ("hook", "MELTING"): "يذوب",
        ("break1", "DRY"): "ناشفة", ("break1", "GREY"): "رمادية", ("break1", "PATCHES"): "بقع", ("break1", "WHY"): "ليش",
        ("fix1", "ICE"): "الثلج", ("fix1", "SKIP"): "يتحول", ("fix1", "PUDDLE"): "موية", ("fix1", "VAPOR"): "بخار",
        ("fix1", "SUBLIMATION"): "طول",
        ("break2", "LOOSE"): "مقفول", ("break2", "WORSE"): "أكثر", ("break2", "AIR"): "الهوا", ("break2", "ESCAPES"): "يهرب",
        ("break2", "FROST"): "البخار",
        ("fix2", "TIGHT"): "كويس", ("fix2", "AIR"): "الهوا", ("fix2", "OUT"): "وطلع", ("fix2", "VACUUM"): "وطلع",
        ("fix2", "STRAW"): "القشة",
        ("break3", "OPENS"): "انفتح", ("break3", "WARMS"): "يسخن", ("break3", "COOLS"): "يبرد", ("break3", "SPEEDS"): "يسرع",
        ("fix3", "ZERO"): "ثمانية", ("fix3", "FAHRENHEIT"): "عشر", ("fix3", "EIGHTEEN"): "تحت", ("fix3", "COLDER"): "أبرد",
        ("fix3", "SOLID"): "صلب",
        ("break4", "FOREVER"): "للأبد", ("break4", "FORGOTTEN"): "نسيته", ("break4", "YEAR"): "سنة",
        ("fix4", "EAT"): "فكل", ("fix4", "TWO"): "شهرين", ("fix4", "FOUR"): "أربعة", ("fix4", "MONTHS"): "شهور",
        ("fix4", "WRITE"): "واكتب", ("fix4", "DATE"): "التاريخ", ("fix4", "BAG"): "الكيس",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "PLASMA"): "البلازما",
        ("reveal", "FROZEN"): "المجمد", ("reveal", "DRIES"): "ينشف", ("reveal", "ICE"): "ثلجه", ("reveal", "VAPOR"): "لبخار",
        ("reveal", "SAFETY"): "والخبراء", ("reveal", "STILL"): "لسا", ("reveal", "DRY"): "ناشف",
        ("stat", "REMEMBER"): "رقمين", ("stat", "ZERO"): "ثمانية", ("stat", "TWO"): "شهرين", ("stat", "FOUR"): "أربعة",
        ("stat", "MONTHS"): "شهور",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PIZZA"): "والبيتزا", ("tag", "BACK"): "ورا", ("tag", "DRYING"): "تنشف", ("tag", "WINTER"): "الشتا"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: plasma ball"),
                   "stat": [("0°F", "FREEZER"), ("2–4", "MONTHS")],
                   "L": {"name": "FREEZER BURN", "frozen": "FROZEN STEAK", "lose": "LOSES ITS ICE", "nomelt": "WITHOUT EVER MELTING",
                         "dry": "DRY, GREY PATCHES", "why": "WHY DOES FROZEN FOOD DO THAT?", "patch": "DRY PATCH",
                         "c_ice": "ICE SKIPS THE PUDDLE", "c_vap": "STRAIGHT TO VAPOR", "subl": "SUBLIMATION", "ice": "ICE",
                         "nopud": "NO PUDDLE", "vapor": "VAPOR", "loose": "A LOOSE WRAP", "airgap": "AIR GETS IN",
                         "frostbag": "FROST INSIDE THE BAG", "worse": "IT GETS WORSE", "tight": "WRAP IT TIGHT",
                         "airout": "PUSH THE AIR OUT", "sealer": "VACUUM SEALER", "straw": "OR A STRAW",
                         "dooropen": "THE DOOR OPENS", "warmcool": "WARMS, THEN COOLS", "faster": "IT SPEEDS UP",
                         "keep": "KEEP IT COLD", "zerochip": "0°F = −18°C", "solid": "THE ICE STAYS SOLID",
                         "forever": "NO WRAP STOPS IT FOREVER", "year": "FORGOTTEN FOR A YEAR?", "eat": "EAT WITHIN 2 TO 4 MONTHS",
                         "date": "WRITE THE DATE ON THE BAG", "rv1": "ICE TURNS STRAIGHT TO VAPOR", "safe": "STILL SAFE",
                         "justdry": "JUST DRY", "pizza": "THE PIZZA AT THE BACK", "drying": "DRYING FOR MONTHS",
                         "winter": "SINCE LAST WINTER", "ref": "0°F", "tk0": "20", "tk1": "0", "tk2": "−20",
                         "freezer": "FREEZER", "calendar": "CALENDAR",
                         "m1": "JAN", "m2": "FEB", "m3": "MAR", "m4": "APR", "m5": "MAY", "m6": "JUN", "m7": "JUL", "m8": "AUG",
                         "m9": "SEP", "m10": "OCT", "m11": "NOV", "m12": "DEC"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كرة البلازما"),
                      "stat": [("-18°", "الفريزر"), ("2–4", "شهور")],
                      "L": {"name": "حرق الفريزر", "frozen": "لحمة مجمدة", "lose": "يفقد ثلجه", "nomelt": "بدون ما يذوب أبدًا",
                            "dry": "بقع ناشفة رمادية", "why": "ليش يصير كذا للأكل المجمد؟", "patch": "بقعة ناشفة",
                            "c_ice": "الثلج يتحول", "c_vap": "لبخار على طول", "subl": "بدون موية", "ice": "ثلج",
                            "nopud": "بدون موية", "vapor": "بخار", "loose": "تغليف مو مقفول", "airgap": "الهوا يدخل",
                            "frostbag": "جليد داخل الكيس", "worse": "يصير أسوأ", "tight": "غلّفه كويس",
                            "airout": "طلّع الهوا", "sealer": "جهاز تفريغ الهوا", "straw": "أو قشة",
                            "dooropen": "الباب ينفتح", "warmcool": "يسخن وبعدين يبرد", "faster": "يسرّع الحرق",
                            "keep": "خلّه بارد", "zerochip": "ثمانية عشر تحت الصفر", "solid": "الثلج يبقى صلب",
                            "forever": "ولا تغليف يوقفه للأبد", "year": "منسي سنة كاملة؟",
                            "eat": "كل خلال شهرين إلى أربعة شهور", "date": "اكتب التاريخ على الكيس",
                            "rv1": "الثلج يتحول لبخار على طول", "safe": "لسا صالح", "justdry": "بس ناشف",
                            "pizza": "البيتزا اللي ورا", "drying": "تنشف من شهور", "winter": "من الشتا اللي فات",
                            "ref": "-18°C", "tk0": "0", "tk1": "-18", "tk2": "-30", "freezer": "الفريزر", "calendar": "التقويم",
                            "m1": "يناير", "m2": "فبراير", "m3": "مارس", "m4": "أبريل", "m5": "مايو", "m6": "يونيو",
                            "m7": "يوليو", "m8": "أغسطس", "m9": "سبتمبر", "m10": "أكتوبر", "m11": "نوفمبر", "m12": "ديسمبر"}}}
    _C = ((540, 960, 1.0), (540, 955, 1.03))
    CAMS = {"hook": ((540, 960, 1.0), (540, 952, 1.04)), "break1": ((540, 960, 1.26), (540, 954, 1.36)), "fix1": _C,
            "break2": _C, "fix2": _C, "break3": _C, "fix3": _C, "break4": _C, "fix4": _C,
            "cta": ((540, 960, 1.0), (540, 955, 1.02)), "reveal": ((540, 960, 1.0), (540, 955, 1.03)),
            "stat": ((540, 960, 1.0), (540, 955, 1.02)), "closer": ((540, 960, 1.0), (540, 950, 1.05)),
            "tag": ((540, 960, 1.0), (540, 952, 1.03))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "frozen": ("hook", "FROZEN", 0.12), "lose": ("hook", "LOSE", 0.45), "ice": ("hook", "ICE", 0.62),
            "melting": ("hook", "MELTING", 0.88),
            "dry": ("break1", "DRY", 0.25), "grey": ("break1", "GREY", 0.4), "patches": ("break1", "PATCHES", 0.55),
            "why": ("break1", "WHY", 0.72),
            "ice1": ("fix1", "ICE", 0.12), "skip": ("fix1", "SKIP", 0.25), "puddle": ("fix1", "PUDDLE", 0.4),
            "vapor": ("fix1", "VAPOR", 0.62), "subl": ("fix1", "SUBLIMATION", 0.85),
            "loose": ("break2", "LOOSE", 0.2), "worse": ("break2", "WORSE", 0.35), "air": ("break2", "AIR", 0.5),
            "escapes": ("break2", "ESCAPES", 0.72), "frost": ("break2", "FROST", 0.88),
            "tight": ("fix2", "TIGHT", 0.2), "air2": ("fix2", "AIR", 0.45), "out": ("fix2", "OUT", 0.55),
            "vacuum": ("fix2", "VACUUM", 0.7), "straw": ("fix2", "STRAW", 0.92),
            "opens": ("break3", "OPENS", 0.35), "warms": ("break3", "WARMS", 0.55), "cools": ("break3", "COOLS", 0.72),
            "speeds": ("break3", "SPEEDS", 0.9),
            "zero": ("fix3", "ZERO", 0.15), "eighteen": ("fix3", "EIGHTEEN", 0.5), "colder": ("fix3", "COLDER", 0.7),
            "solid": ("fix3", "SOLID", 0.92),
            "forever": ("break4", "FOREVER", 0.45), "forgotten": ("break4", "FORGOTTEN", 0.7), "year": ("break4", "YEAR", 0.92),
            "eat": ("fix4", "EAT", 0.1), "two": ("fix4", "TWO", 0.33), "four": ("fix4", "FOUR", 0.5), "months": ("fix4", "MONTHS", 0.6),
            "write": ("fix4", "WRITE", 0.75), "date": ("fix4", "DATE", 0.85), "bag4": ("fix4", "BAG", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "plasma": ("cta", "PLASMA", 0.8),
            "frozen5": ("reveal", "FROZEN", 0.05), "dries": ("reveal", "DRIES", 0.2), "ice5": ("reveal", "ICE", 0.28),
            "vapor5": ("reveal", "VAPOR", 0.42), "safety": ("reveal", "SAFETY", 0.58), "still": ("reveal", "STILL", 0.73),
            "dry5": ("reveal", "DRY", 0.92),
            "remember": ("stat", "REMEMBER", 0.1), "s1": ("stat", "ZERO", 0.3), "fourm": ("stat", "FOUR", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "pizza": ("tag", "PIZZA", 0.15), "back": ("tag", "BACK", 0.4), "drying": ("tag", "DRYING", 0.7),
            "winter": ("tag", "WINTER", 0.92)})
        T["s2"] = self.w("stat", "TWO", 0.62, 0 if self.rtl else 1)   # English: the second "two" ("two to four months")
        T["lose"] = max(T["lose"], s("hook") + 0.5)
        T["melting"] = max(T["melting"], T["lose"] + 0.9)
        T["patches"] = max(T["patches"], T["dry"] + 0.5)
        T["why"] = max(T["why"], s("break1") + 1.0)
        T["skip"] = max(T["skip"], s("fix1") + 0.5)
        T["vapor"] = max(T["vapor"], s("fix1") + 0.9)
        T["subl"] = max(T["subl"], s("fix1") + 1.3)
        T["fix1end"] = min(max(T["subl"], T["puddle"]) + 0.9, s("break2") - 0.5)
        T["escapes"] = max(T["escapes"], s("break2") + 1.0)
        T["frost"] = max(T["frost"], T["escapes"] + 0.4)
        T["worse"] = max(T["worse"], s("break2") + 1.0)
        T["fix2end"] = min(T["straw"] + 1.2, s("break3") - 0.5)
        T["vacuum"] = max(T["vacuum"], T["out"] + 0.5)
        T["straw"] = max(T["straw"], T["vacuum"] + 1.0)
        T["warms"] = max(T["warms"], T["opens"] + 0.5)
        T["cools"] = max(T["cools"], T["warms"] + 0.5)
        T["speeds"] = max(T["speeds"], s("break3") + 1.0, T["cools"] + 0.4)
        T["solid"] = max(T["solid"], T["zero"] + 1.2)
        T["fix3end"] = min(T["solid"] + 0.8, s("break4") - 0.5)
        T["year"] = max(T["year"], s("break4") + 1.8)
        T["two"] = max(T["two"], T["eat"] + 0.3)
        T["four"] = max(T["four"], T["two"] + 0.4)
        T["write"] = max(T["write"], T["four"] + 0.8)
        T["bag4"] = max(T["bag4"], T["write"] + 0.9)
        T["fix4end"] = min(T["bag4"] + 0.7, e("fix4") - 0.2)
        T["vapor5"] = max(T["vapor5"], T["ice5"] + 0.4)
        T["still"] = max(T["still"], T["safety"] + 0.3)
        T["dry5"] = max(T["dry5"], T["still"] + 0.6)
        T["s2"] = max(T["s2"], T["s1"] + 0.6)
        T["fourm"] = max(T["fourm"], T["s2"] + 0.4)
        T["drying"] = max(T["drying"], T["pizza"] + 0.8)
        T["winter"] = max(T["winter"], T["drying"] + 0.6)
        # the temperature in the freezer: three door openings, then it settles at the zero line
        a0 = T["opens"] - 0.15
        a1 = max(T["cools"] + 0.8, a0 + 1.7)
        self.spikes = [(a0, a1, 1.0), (a1 - 0.1, a1 + 1.6, 0.85), (a1 + 1.5, a1 + 3.1, 0.7)]
        self.cut(s("break1") - 0.12, "steak", 1)
        self.cut(s("fix1") - 0.12, "sub", -1)
        self.cut(s("break2") - 0.12, "bag", 1)
        self.cut(s("break3") - 0.12, "temp", -1)
        self.cut(s("break4") - 0.12, "cal", 1)
        self.cut(s("cta") - 0.12, "steak", -1)
        self.cut(s("reveal") - 0.12, "steak", 1)
        self.cut(s("stat") - 0.12, "stat", -1)
        self.cut(s("closer") - 0.12, "steak", 1)
        self.cut(s("tag") - 0.12, "pizza", -1)
        self.spans = [(T["why"], T["fix1end"]), (T["worse"], T["fix2end"]), (T["speeds"], T["fix3end"]), (T["year"], T["fix4end"])]
        self.shakes = [(T["melting"], 0.3, 5), (T["why"] - 0.1, 0.3, 5), (T["subl"], 0.3, 4), (T["worse"] - 0.1, 0.3, 5),
                       (T["tight"], 0.3, 4), (T["speeds"] - 0.1, 0.3, 5), (T["solid"], 0.3, 4), (T["year"] - 0.1, 0.3, 5),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    def temp_v(self, tt):
        """The freezer's warmth at world time tt: 0 on the zero line, 1 after a door opening."""
        v = 0.0
        for a_, b_, h in self.spikes:
            v = max(v, h * bump(tt, a_, b_))
        return v * (1.0 - e_io(prog(tt, self.T["zero"] - 0.1, self.T["zero"] + 0.8)))

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1", "break1"):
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
        if self.rtl and arabic.is_ar(s_):
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    def q(self, c, t, t0, x, y, size=170):
        k = prog(t, t0 - 0.2, t0 + 0.2)
        text(c, "?", x, y - 12 * math.sin(t * 4), size, HILITE, "Poppins-Black", a=k, stroke_color="#0B0B0B", stroke_w=12)

    def sc(self, tw, x, y):
        return self.to_screen(self.cam_for(self.phase(tw), tw), x, y)

    def chipf(self, key, t0, t1, accent=None, size=48, x=540, y=330):
        s_ = self.L.get(key, key)
        tw = arabic.width_ar(s_, size * 1.08, "Tajawal-Black") if arabic.is_ar(s_) else text_width(s_, size, "Poppins-Black")
        if tw + 52 > 960:
            size *= (960 - 52) / tw
        self.chip(x, y, key, t0, t1, accent=accent, size=size)

    def seq(self, items, t_end):
        """items: [(key, time, accent, size)]: chips that follow each other in time order, each until the next one starts."""
        its = sorted(items, key=lambda it: it[1])
        for i in range(1, len(its)):                                   # every chip stays up at least 0.8 s
            if its[i][1] < its[i - 1][1] + 0.8:
                its[i] = (its[i][0], its[i - 1][1] + 0.8, its[i][2], its[i][3])
        for i, (key, t0, acc, size) in enumerate(its):
            t1 = its[i + 1][1] - 0.2 if i + 1 < len(its) else t_end
            self.chipf(key, t0 - (0.2 if i else 0.0), max(t1, t0 + 0.6), acc, size)

    def lab(self, ax, ay, lx, ly, key, t0, t1, accent=ACCENT, size=34):
        s_ = self.L.get(key, key)
        tw = arabic.width_ar(s_, size * 1.08, "Tajawal-Bold") if arabic.is_ar(s_) else text_width(s_, size, "Poppins-Bold")
        w = tw + 62
        self.label(ax, ay, clamp(lx, 30 + w / 2, 1050 - w / 2), ly, key, t0, t1, accent=accent, size=size)

    def ui_common(self, c, t, tw):
        """Two stat cards over their pictures (the base draws three); mirrored for Arabic."""
        T, tl = self.T, self.tl
        bt = 1 - prog(t, tl.s("closer") - 0.1, tl.s("closer") + 0.3)
        xs = (780, 300) if self.rtl else (300, 780)
        for (big, small), x, key, col in zip(self.tx["stat"], xs, ("s1", "s2"), self.STAT_COLORS):
            if key in T:
                v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        if "cong2" in T:
            fx.confetti(c, W, H, t, T["cong2"], 2.6)
        pz = prog(t, T["pause"], T["pause"] + 0.25) * (1 - prog(t, tl.s("cta") + 0.55, tl.s("cta") + 0.85))
        v2.pause_overlay(c, W, H, pz)
        if "follow" in T:
            pill = prog(t, T["follow"] - 0.15, T["follow"] + 0.2) * (1 - prog(t, tl.e("cta") + 0.1, tl.e("cta") + 0.4))
            v2.follow_pill(c, W, self.tx["follow"][0], self.tx["follow"][1], pill, rtl=self.rtl)

    # ------------------------------------------------------------------ set: steak (hook, break1, cta, reveal, closer)
    def draw_steak(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "reveal", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        X, Y = 540, 880
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4))
            lo = e_io(prog(t, T["lose"] - 0.3, T["melting"] + 0.6))
            steak(c, X, Y, 1.25 * k, t, frost=lerp(1.0, 0.3, lo), wisps=0.25 + 0.75 * prog(t, T["lose"] - 0.3, T["lose"] + 0.5))
            kp = prog(t, T["melting"] - 0.2, T["melting"] + 0.3)
            puddle(c, X, 1140, 1.4, kp)
            cross(c, X, 1136, e_back(prog(t, T["melting"] + 0.1, T["melting"] + 0.5)))
        elif ph == "break1":
            gs = [e_out(prog(t, tt, tt + 0.9)) for tt in (T["dry"], T["grey"], T["patches"], T["patches"] + 0.5, T["patches"] + 0.9)]
            steak(c, X, Y, 1.12, t, frost=0.35, grey=gs, wisps=0.5)
            self.q(c, t, T["why"], 262, 690, 150)
        elif ph == "cta":
            steak(c, X, 900, 1.0, t, frost=0.2, grey=[1.0] * 5, wisps=0.6)
        elif ph == "reveal":
            fr = lerp(0.9, 0.15, e_io(prog(t, T["ice5"] - 0.2, T["vapor5"] + 0.8)))
            steak(c, X, 890, 1.18, t, frost=fr, grey=[1.0] * 5, wisps=0.15 + 0.85 * prog(t, T["ice5"] - 0.1, T["vapor5"] + 0.3), wh=130)
            for j, (dx, dy, sz, ph_) in enumerate(((-250, -250, 1.0, 0.0), (250, -190, 0.8, 1.7))):
                star4(c, X + dx, 890 + dy, sz * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.0 if t < T["still"] else 0.9)
        else:
            steak(c, X, 890, 1.15, t, frost=0.4, grey=[1.0] * 5, wisps=0.5)
            for j, (dx, dy, ss, ph_) in enumerate(((-300, -230, 1.0, 0.0), (300, -170, 0.8, 1.7), (-260, 170, 0.7, 3.1), (290, 190, 0.9, 4.4))):
                star4(c, X + dx, 890 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_steak(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("frozen", s("hook") + 0.1, CYAN, 52), ("lose", T["lose"], GOLD, 54), ("nomelt", T["melting"], WARN, 50)],
                     s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("dry", s("break1") + 0.1, WARN, 48), ("why", T["why"], WARN, 42)], s("fix1") - 0.1)
            ax, ay = self.sc(tw, 631, 894)
            self.lab(ax, ay, ax - 60, ay - 330, "patch", T["patches"], T["why"] - 0.1, accent=GREY_L, size=34)
            self.badge("alert", T["why"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["why"], 1.0)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("safe", T["still"], GOOD, 58), ("justdry", T["dry5"], GOLD, 58)],
                     s("stat") - 0.1)
            self.badge("check", T["still"] + 0.2, s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: sub (fix1)
    def draw_sub(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        k0 = e_back(prog(t, s("fix1"), s("fix1") + 0.45))
        shrink = 1 - 0.42 * e_io(prog(t, T["skip"], T["vapor"] + 1.0))
        ice_cube(c, 190, 925, 1.3 * k0 * shrink, 1.0, t)
        self.say(c, "ice", 190, 1138, 44, CYAN, a=k0)
        kp = prog(t, s("fix1") + 0.3, s("fix1") + 0.8)
        puddle(c, 540, 1010, 1.0, kp)
        self.say(c, "nopud", 540, 1138, 40, "#93C5FD", a=kp)
        cross(c, 540, 1004, e_back(prog(t, T["puddle"] - 0.05, T["puddle"] + 0.3)), size=40)
        p0, p1, p2, p3 = (275, 850), (360, 560), (720, 520), (805, 750)
        pr = e_io(prog(t, T["skip"] - 0.1, T["skip"] + 1.1))
        if pr > 0.01:
            path = skia.Path()
            path.moveTo(*p0)
            path.cubicTo(*p1, *p2, *p3)
            seg = skia.Path()
            skia.PathMeasure(path, False).getSegment(0, skia.PathMeasure(path, False).getLength() * pr, seg, True)
            c.drawPath(seg, P("#000000", 0.35, stroke=15))
            c.drawPath(seg, P("#FFFFFF", 0.92, stroke=9))
            if pr > 0.97:
                ah = skia.Path()
                ah.moveTo(p3[0] + 14, p3[1] + 34)
                ah.lineTo(p3[0] - 34, p3[1] - 6)
                ah.lineTo(p3[0] + 38, p3[1] - 16)
                ah.close()
                c.drawPath(ah, P("#FFFFFF", 0.95))
        for i in range(14):
            u = ((t * 0.55 + i / 14.0) % 1.0) * pr
            px, py = cub(p0, p1, p2, p3, u)
            c.drawCircle(px, py - 4, 6 + 4 * math.sin(i * 2.1), P("#E6F7FF", 0.9 * (1 - 0.5 * u)))
        kc = e_back(prog(t, T["vapor"] - 0.1, T["vapor"] + 0.5))
        vapor_cloud(c, 800, 870, 0.95 * kc, t, kc)
        self.say(c, "vapor", 830, 1138, 44, "#BFE9FF", a=kc)
        c.restore()
        self.foot(c)

    def ui_sub(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("c_ice", s("fix1") + 0.1, CYAN, 46), ("c_vap", T["vapor"], CYAN, 50), ("subl", T["subl"], HILITE, 60)],
                 s("break2") - 0.1)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: bag (break2, fix2)
    def draw_bag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 740), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "fix2":
            kt = e_io(prog(t, T["tight"] - 0.1, T["tight"] + 1.0))
            esc, gs, fr = 0.0, [0.7, 0.7, 0.7, 0.0, 0.0], 0.8
        else:
            kt = 0.0
            esc = prog(t, T["escapes"] - 0.2, T["escapes"] + 0.5)
            gs = [0.7 * e_out(prog(t, T["frost"] + 0.5 * i, T["frost"] + 0.5 * i + 1.2)) for i in range(3)] + [0.0, 0.0]
            fr = lerp(1.0, 0.55, e_io(prog(t, T["escapes"], T["frost"] + 1.5)))
        c.save()
        if ph == "fix2":
            sl = e_io(prog(t, T["vacuum"] - 0.5, T["vacuum"] + 0.2))
            c.translate(540, lerp(880, 790, sl))
            c.scale(lerp(1.1, 0.95, sl), lerp(1.1, 0.95, sl))
        else:
            c.translate(540, 800)
            c.scale(0.95, 0.95)
        bag(c, kt)
        steak(c, 0, 20, 0.86, t, frost=fr, grey=gs, wisps=esc, wh=120)
        gap = 1 - kt
        for i, (ax_, ay_) in enumerate(AIR_DOTS):                     # the air in the bag
            if ph == "fix2":
                u = e_in(prog(t, T["air2"] + 0.06 * i, T["out"] + 0.9 + 0.06 * i))
                bx0, by0 = ax_ * lerp(1.0, 0.72, kt), ay_ * lerp(1.0, 0.7, kt)
                px, py = lerp(bx0, 150, u), lerp(by0, -176, u)
                al = 0.8 * (1 - prog(t, T["out"] + 0.7 + 0.06 * i, T["out"] + 1.1 + 0.06 * i)) * (1 - 0.0 * u)
            else:
                px, py, al = ax_ + 8 * math.sin(t * 1.3 + i), ay_ + 6 * math.cos(t * 1.1 + i * 1.7), 0.8
            c.drawCircle(px, py, 11, P("#BFE6FF", 0.5 * al * (gap if ph == "break2" else 1.0)))
            c.drawCircle(px, py, 11, P("#E6F6FF", 0.6 * al * (gap if ph == "break2" else 1.0), stroke=2.5))
        if ph == "break2":                                            # the vapor that escapes turns to frost on the bag
            pts = bag_pts(0.0)
            for j, idx in enumerate((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0)):
                fa = prog(t, T["frost"] + 0.1 * j - 0.1, T["frost"] + 0.1 * j + 0.4)
                bx_, by_ = pts[idx]
                snowflake(c, bx_ * 0.93, by_ * 0.9, 13 + 3 * (j % 3), fa * 0.95, j * 17)
        c.restore()
        if ph == "break2":
            self.q(c, t, T["worse"], 948, 800, 120)
        if ph == "fix2":
            ks = e_back(prog(t, T["vacuum"] - 0.2, T["vacuum"] + 0.3))
            kw = e_back(prog(t, T["straw"] - 0.2, T["straw"] + 0.3))
            for cx_, k_, key in (((810, ks, "sealer"), (270, kw, "straw")) if self.rtl else ((270, ks, "sealer"), (810, kw, "straw"))):
                if k_ > 0.01:
                    c.save()
                    c.translate(cx_, 1140)
                    c.scale(k_, k_)
                    v2.glass(c, -220, -96, 440, 192, r=30)
                    if key == "sealer":
                        sealer_icon(c, 0, -26, 1.0, t)
                    else:
                        straw_icon(c, 0, -14, 1.0, t)
                    self.say(c, key, 0, 70, 36, "#F8FAFC")
                    c.restore()
        c.restore()
        self.foot(c)

    def ui_bag(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("loose", s("break2") + 0.1, WARN, 50), ("airgap", T["air"], CYAN, 50), ("worse", T["worse"], WARN, 52)],
                     s("fix2") - 0.1)
            ax, ay = 540 - 300 * 0.95, 800 + 90 * 0.95
            self.lab(ax, ay, ax + 30, ay + 270, "airgap", T["air"], T["worse"] - 0.1, accent=CYAN, size=32)
            bx, by = 540 + 255 * 0.95 * 0.93, 800 - 262 * 0.95 * 0.9
            self.lab(bx, by, bx - 10, by - 150, "frostbag", T["frost"] + 0.3, s("fix2") - 0.2, accent=ICE_D, size=32)
            self.badge("alert", T["worse"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["worse"], 1.0)
        else:
            self.seq([("tight", s("fix2") + 0.1, GOOD, 54), ("airout", T["out"], CYAN, 54)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: temp (break3, fix3)
    def draw_temp(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        v2.glass(c, 50, 490, 980, 450, r=34)
        v_now = self.temp_v(t)
        dk = e_io(clamp(v_now / 0.55))
        freezer_door(c, 168, 715, dk)
        if v_now > 0.05:
            c.drawRect(R(300, 520, 700, 380), P(WARN, 0.10 * v_now))
        x0, x1, yref, ytop = 310, 990, 860, 620
        ta, tb = s("break3") + 0.2, e("fix3") - 0.5
        ref = P(GREEN, 0.85, stroke=4)
        ref.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        c.drawLine(x0 - 12, yref, x1 + 8, yref, ref)
        kz = prog(t, T["zero"] - 0.1, T["zero"] + 0.4)
        text(c, self.L["ref"], x1 - 4, yref - 16, 38, GREEN, "Poppins-Black", align="right", a=0.35 + 0.65 * kz)
        c.drawLine(x0 - 12, 900, x1 + 8, 900, P("#E2E8F0", 0.35, stroke=3))
        if t > ta:
            tt_end = min(t, tb)
            path = skia.Path()
            n = 110
            for i in range(n + 1):
                tt = lerp(ta, tt_end, i / float(n))
                px, py = lerp(x0, x1, (tt - ta) / (tb - ta)), yref - self.temp_v(tt) * (yref - ytop)
                path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
            cp = lin_paint(0, ytop - 20, 0, yref + 10, [WARN, "#FFB05C", CYAN], [0.0, 0.45, 1.0])
            cp.setStyle(skia.Paint.kStroke_Style)
            cp.setStrokeWidth(10)
            cp.setStrokeCap(skia.Paint.kRound_Cap)
            cp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(path, cp)
            hx = lerp(x0, x1, (tt_end - ta) / (tb - ta))
            hy = yref - self.temp_v(tt_end) * (yref - ytop)
            add_glow(c, hx, hy, 46, "#FFFFFF", 0.7)
            c.drawCircle(hx, hy, 11, P("#FFFFFF"))
        fr = lerp(1.0, 0.6, e_io(prog(t, T["opens"], T["speeds"] + 1.0)))
        steak(c, 540, 1090, 0.6, t, frost=fr, wisps=0.12 + 0.88 * v_now, wh=60 + 110 * v_now)
        if ph == "fix3":
            for j, (dx, dy, ss, ph_) in enumerate(((-250, -50, 0.8, 0.0), (250, -30, 0.9, 1.9))):
                star4(c, 540 + dx, 1090 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), prog(t, T["solid"], T["solid"] + 0.3))
        c.restore()
        self.foot(c)

    def ui_temp(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("dooropen", s("break3") + 0.1, WARN, 52), ("warmcool", T["warms"], WARN, 50), ("faster", T["speeds"], WARN, 54)],
                     s("fix3") - 0.1)
            ax, ay = self.sc(tw, 168, 715)
            self.lab(ax, ay, ax + 150, ay - 215, "dooropen", T["opens"], T["warms"] + 0.4, accent=WARN, size=30)
            self.badge("alert", T["speeds"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["speeds"], 1.0)
        else:
            self.seq([("keep", s("fix3") + 0.1, CYAN, 54), ("zerochip", T["zero"], GREEN, 52), ("solid", T["solid"], GOOD, 54)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: cal (break4, fix4)
    def month_tile(self, c, col, row, i, ps=0.0, gd=0.0, dm=0.0, k=1.0):
        x0, y0, w, h, g = 109, 780, 205, 118, 14
        cx = x0 + ((3 - col) if self.rtl else col) * (w + g) + w / 2
        cy = y0 + row * (h + g) + h / 2
        c.save()
        c.translate(cx, cy)
        c.scale(k, k)
        base = mix(mix("#0B1220", "#3B4A66", ps), "#0F5132", gd)
        c.drawRRect(rr(-w / 2, -h / 2, w, h, 20), P(base, 0.92 * (1 - 0.5 * dm)))
        c.drawRRect(rr(-w / 2, -h / 2, w, h, 20), P(mix("#FFFFFF", GREEN, gd), 0.3 + 0.55 * gd, stroke=4))
        self.say(c, "m%d" % (i + 1), 0, 16, 44, "#F8FAFC", a=1 - 0.55 * dm)
        if ps > 0.02 and gd < 0.5:
            snowflake(c, w / 2 - 34, -h / 2 + 34, 17 * ps, ps * 0.9, 0)
        if gd > 0.02:
            ck = skia.Path()
            ck.moveTo(w / 2 - 54, -h / 2 + 34)
            ck.lineTo(w / 2 - 40, -h / 2 + 48)
            ck.lineTo(w / 2 - 16, -h / 2 + 20)
            c.drawPath(ck, P(GREEN, gd, stroke=8))
        c.restore()

    def draw_cal(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        t0 = s("break4") + 0.3
        t1 = max(T["year"] - 0.2, t0 + 2.4)
        for i in range(12):
            row, col = divmod(i, 4)
            if ph == "break4":
                ps = e_io(prog(t, lerp(t0, t1, i / 12.0), lerp(t0, t1, i / 12.0) + 0.35))
                self.month_tile(c, col, row, i, ps=ps)
            else:
                good_t = T["two"] if i < 2 else T["four"]
                gd = e_back(prog(t, good_t - 0.1, good_t + 0.3)) if i < 4 else 0.0
                dm = prog(t, T["months"] + 0.2, T["months"] + 0.8) if i >= 4 else 0.0
                self.month_tile(c, col, row, i, ps=0.0 if i < 4 else 1.0, gd=clamp(gd), dm=dm)
        if ph == "break4":
            prog_all = prog(t, t0, t1)
            gs = [clamp(prog_all * 1.6 - 0.18 * i) * 0.9 for i in range(5)]
            steak(c, 540, 620, 0.62, t, frost=lerp(0.9, 0.2, prog_all), grey=gs, wisps=0.4, wh=70)
            self.q(c, t, T["year"], 910, 640, 150)
        else:
            kb = e_back(prog(t, s("fix4") + 0.1, s("fix4") + 0.6))
            c.save()
            c.translate(540, 610)
            c.scale(0.7 * kb, 0.7 * kb)
            bag(c, 1.0)
            steak(c, 0, 14, 0.86, t, frost=0.8, grey=[0.0] * 5)
            lk = e_back(prog(t, T["write"] - 0.2, T["write"] + 0.3))
            if lk > 0.01:                                             # a label on the bag, the date written on it
                c.save()
                c.translate(150, 120)
                c.rotate(-6)
                c.scale(lk, lk)
                c.drawRRect(rr(-96, -42, 192, 84, 10), P("#F8FAFC", 0.97))
                c.drawRRect(rr(-96, -42, 192, 84, 10), P("#94A3B8", 0.9, stroke=3))
                wp = skia.Path()
                wp.moveTo(-70, 10)
                for j in range(1, 14):
                    wp.lineTo(-70 + j * 10.5, 10 + (-16 if j % 2 else 12) * (1 if j < 8 else 0.6))
                wk = prog(t, T["write"] + 0.1, T["bag4"] + 0.2)
                seg = skia.Path()
                pm = skia.PathMeasure(wp, False)
                pm.getSegment(0, pm.getLength() * wk, seg, True)
                c.drawPath(seg, P("#1E3A5F", 0.95, stroke=6))
                c.restore()
            c.restore()
            if lk > 0.01:
                wk = prog(t, T["write"] + 0.1, T["bag4"] + 0.2)
                mx, my = 540 + (150 - 70 + 136 * wk) * 0.7 * kb, 610 + (120 + 8) * 0.7 * kb
                marker(c, mx, my, a=clamp(lk) * (1 - prog(t, T["bag4"] + 0.3, T["bag4"] + 0.6)))
        c.restore()
        self.foot(c)

    def ui_cal(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("forever", s("break4") + 0.1, WARN, 46), ("year", T["year"] - 0.4, WARN, 52)], s("fix4") - 0.1)
            self.badge("alert", T["year"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["year"], 1.0)
        else:
            self.seq([("eat", s("fix4") + 0.1, GOOD, 46), ("date", T["write"], CYAN, 46)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        m = -1 if self.rtl else 1
        tx = 540 - 240 * m                                              # the thermometer (under the first card)
        cx0 = 540 + 240 * m                                              # the calendar (under the second card)
        k1 = prog(t, s("stat") + 0.1, s("stat") + 0.5)
        lvl = lerp(0.9, 0.5, e_io(prog(t, T["s1"] - 0.2, T["s1"] + 0.9)))
        thermo(c, tx, 650, 1040, lvl, k1, mark=0.5)
        add_glow(c, tx + 80, lerp(1040, 670, 0.5), 70, GREEN, 0.5 * prog(t, T["s1"], T["s1"] + 0.5))
        for i, yy in enumerate((680, 845, 1010)):
            big = i == 1
            text(c, self.L["tk%d" % i], tx + 66 * 1.0 + (52 if big else 38) * 1.0, yy + (12 if big else 10), 40 if big else 30,
                 GREEN if big else "#E2E8F0", "Poppins-Black" if big else "Poppins-Bold", align="left", a=k1)
        for j, (dx, dy, ss, ph_) in enumerate(((-90, -20, 0.8, 0.0), (-70, 60, 0.6, 1.9))):
            snowflake(c, tx + dx, 1100 + dy, 26 * ss, k1 * 0.9, ph_ * 20)
        tw_, th_, g = 108, 80, 9
        k2 = prog(t, s("stat") + 0.25, s("stat") + 0.65)
        for i in range(12):
            row, col = divmod(i, 4)
            cc = (3 - col) if self.rtl else col
            xx = cx0 - (4 * tw_ + 3 * g) / 2 + cc * (tw_ + g)
            yy = 760 + row * (th_ + g)
            on = i < 4
            go = e_back(prog(t, T["s2"] if i < 2 else T["fourm"], (T["s2"] if i < 2 else T["fourm"]) + 0.35)) if on else 0.0
            col_ = mix("#0B1220", "#0F5132", clamp(go)) if on else "#0B1220"
            c.drawRRect(rr(xx, yy, tw_, th_, 14), P(col_, 0.9 * k2))
            c.drawRRect(rr(xx, yy, tw_, th_, 14), P(mix("#FFFFFF", GREEN, clamp(go)), (0.3 + 0.55 * clamp(go)) * k2, stroke=3))
            text(c, str(i + 1), xx + tw_ / 2, yy + th_ / 2 + 12, 34, "#F8FAFC", "Poppins-Bold", a=k2 * (1.0 if on else 0.55))
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: pizza (tag)
    def draw_pizza(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") + 0.0, s("tag") + 0.45))
        c.drawRRect(rr(90, 560, 900, 640, 44), lin_paint(0, 560, 0, 1200, ["#182545", "#0C1530"]))      # the freezer drawer
        c.drawRRect(rr(90, 560, 900, 640, 44), P("#9FB4D6", 0.6, stroke=6))
        for i in range(7):                                                                              # frost on the rim
            snowflake(c, 140 + i * 133, 590 + (i % 2) * 14, 17, 0.8, i * 11)
        dry = e_io(prog(t, T["drying"] - 0.2, T["drying"] + 1.6))
        pizza(c, 540, 860, 215 * k, t, dry=dry, frost=1.0)
        for i in range(4):
            wisp(c, 420 + i * 80, 700, t, i + 3, 0.5 * prog(t, T["drying"] - 0.2, T["drying"] + 0.6), 110)
        kw = e_back(prog(t, T["winter"] - 0.2, T["winter"] + 0.3))
        if kw > 0.01:
            c.save()
            c.translate(770, 1090)
            c.rotate(-4)
            c.scale(kw, kw)
            v2.glass(c, -250, -66, 500, 132, r=30)
            snowflake(c, -190, 0, 36, 1.0, 10)
            self.say(c, "winter", 30, 14, 34, "#F8FAFC")
            c.restore()
        c.restore()
        self.foot(c)

    def ui_pizza(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("pizza", s("tag") + 0.1, CYAN, 50), ("drying", T["drying"], WARN, 52)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hiss(1.4, 3), -22), (T["lose"], sfx.sparkle(0.8, 8, 4), -10), (T["lose"] + 0.2, sfx.hiss(1.2, 5), -16),
              (T["melting"], sfx.thunk(6), -8), (T["melting"] + 0.15, sfx.buzz(0.3), -12)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6)]
        ev += [(T["dry"], sfx.pop(25), -8), (T["grey"], sfx.pop(26), -8), (T["patches"], sfx.pop(27), -8),
               (T["why"], sfx.womp(), -10), (T["why"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["skip"], sfx.riser(0.9, 31), -12),
               (T["puddle"], sfx.buzz(0.3), -12), (T["vapor"], sfx.sparkle(0.7, 8, 32), -10), (T["vapor"] + 0.05, sfx.pop(33), -5),
               (T["subl"], sfx.pop(34), -3), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 35), -6), (T["escapes"], sfx.hiss(1.2, 36), -14),
               (T["frost"], sfx.sparkle(1.0, 10, 37), -12), (T["worse"], sfx.womp(), -10), (T["worse"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["tight"], sfx.whoosh(0.8, False, 41), -9),
               (T["out"], sfx.hiss(1.0, 42), -12), (T["vacuum"], sfx.pop(43), -5), (T["vacuum"] + 0.05, sfx.whirr(0.8, 150.0, 260.0, 44), -16),
               (T["straw"], sfx.pop(45), -5), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["opens"], sfx.creak(0.7, 51), -10),
               (T["warms"], sfx.riser(0.8, 52), -14), (T["cools"], sfx.whoosh(0.7, False, 53), -12),
               (T["speeds"], sfx.womp(), -10), (T["speeds"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["zero"], sfx.click(55), -6), (T["zero"] + 0.1, sfx.power_down(1.0, 56), -14),
               (T["eighteen"], sfx.tick(), -8), (T["solid"], sfx.sparkle(0.7, 8, 57), -9), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 58), -6)]
        ev += [(s("break4") + 0.3 + 0.2 * k, sfx.tick(), -16) for k in range(12)]
        ev += [(T["year"], sfx.womp(), -10), (T["year"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 60), -6), (T["two"], sfx.pop(61), -5), (T["four"], sfx.pop(62), -5),
               (T["write"], sfx.sizzle(0.5, 63), -16), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["ice5"], sfx.sparkle(0.7, 8, 95), -10),
               (T["vapor5"], sfx.hiss(1.0, 96), -14), (T["still"], sfx.ding(), -8), (T["dry5"], sfx.pop(97), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["pizza"], sfx.pop(105), -5), (T["drying"], sfx.hiss(1.0, 106), -14),
               (T["winter"], sfx.womp(), -8)]
        return ev


NAME = "freezerburn"
EPISODE = FreezerBurn
