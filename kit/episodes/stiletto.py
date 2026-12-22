"""Episode 168 - the stiletto heel (all of a person's weight on a tiny patch is force over area: a 50 kg woman on one heel presses about
40 times the pressure of the air around us and more than 15 times what an elephant's foot does; pressure = weight / area, so doubling
the heel's width drops the pressure to a quarter; a thin heel needs a steel shaft inside it because wood "required a wide heel"; the thin
heel became the style of the 1950s - the researched entry in kit/series/LINEUP.md).  v2 look, look-3 finish.  Shoes and legs only, no faces
(the floor in the tag has one), no brands.

Sets: press (hook: an elephant's foot and a stiletto press a wooden floor, the heel dents it more; break1: a seesaw, the elephant
outweighs a person, so how can a tiny heel press harder; cta: a range hood teaser; closer: the shoe), area (fix1: PRESSURE = WEIGHT /
AREA and a heel tip smaller than a coin; reveal: the same weight on a tiny patch against an elephant's wide foot), wood (break2: a thin
wooden heel snaps, a wide one holds; fix2: a steel strip slides inside the thin heel), floor (break3: 50 kg on one heel, 40x the air,
the floor dents; fix3: the heel twice as wide, the pressure a quarter), style (break4: a wide heel is out, thin is wanted in the 1950s;
fix4: the designers keep the thin steel heel and it spreads around the world), stat (three bars: heel, elephant's foot, air), tag (the
floor, with a face, has never forgiven a stiletto).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import alert_tri  # noqa: F401
from rustspray import chain
from spamfilter import tdraw, twidth  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
RED, GREEN = "#FB7185", "#34D399"
PANEL = (50, 560, 980, 640)
FY = 1070            # the floor surface
SKIN = "#E3AC86"


# ---------------------------------------------------------------------------------------------- icons
def arrow(c, x0, y0, x1, y1, col, a=1.0, w=6, head=18):
    ang = math.atan2(y1 - y0, x1 - x0)
    c.drawLine(x0, y0, x1 - math.cos(ang) * head * 0.6, y1 - math.sin(ang) * head * 0.6, P(col, a, stroke=w))
    poly(c, [(x1, y1), (x1 - math.cos(ang - 0.45) * head, y1 - math.sin(ang - 0.45) * head),
             (x1 - math.cos(ang + 0.45) * head, y1 - math.sin(ang + 0.45) * head)], col, a)


def ring(c, x, y, t, t0, col=GOLD, r0=20, r1=110, dur=0.6, w=6):
    u = prog(t, t0, t0 + dur)
    if 0.0 < u < 1.0:
        c.drawCircle(x, y, lerp(r0, r1, e_out(u)), P(col, 0.8 * (1 - u), stroke=w))


def okmark(c, x, y, k, a=1.0, col=GREEN, w=14):
    if k <= 0.01:
        return
    pth = skia.Path()
    pth.moveTo(x - 34 * k, y)
    pth.lineTo(x - 8 * k, y + 26 * k)
    pth.lineTo(x + 38 * k, y - 28 * k)
    c.drawPath(pth, P(col, a, stroke=w * k))


def nomark(c, x, y, k, a=1.0, col="#EF4444", r=56, w=14):
    if k <= 0.01:
        return
    c.drawCircle(x, y, r * k, P(col, a, stroke=w * k))
    c.drawLine(x - r * 0.7 * k, y - r * 0.7 * k, x + r * 0.7 * k, y + r * 0.7 * k, P(col, a, stroke=w * k))


def heart(c, x, y, s, col=PINK, a=1.0):
    if s <= 0.01:
        return
    pth = skia.Path()
    pth.moveTo(x, y + 30 * s)
    pth.cubicTo(x - 74 * s, y - 8 * s, x - 40 * s, y - 72 * s, x, y - 30 * s)
    pth.cubicTo(x + 40 * s, y - 72 * s, x + 74 * s, y - 8 * s, x, y + 30 * s)
    pth.close()
    c.drawPath(pth, P(col, a))
    c.drawPath(pth, P("#FFFFFF", 0.5 * a, stroke=3))


def floor_slab(c, dents=(), a=1.0, y0=FY, x0=50, x1=1030, h=150):
    """A wooden floor cut through, the top at y0; dents = [(centre x, half width, depth)] pressed into the top."""
    pth = skia.Path()
    pth.moveTo(x0, y0)
    for cx, hw, d in sorted(dents):
        if d <= 0.5:
            continue
        pth.lineTo(cx - hw * 1.7, y0)
        pth.cubicTo(cx - hw * 0.9, y0, cx - hw * 0.6, y0 + d, cx, y0 + d)
        pth.cubicTo(cx + hw * 0.6, y0 + d, cx + hw * 0.9, y0, cx + hw * 1.7, y0)
    pth.lineTo(x1, y0)
    pth.lineTo(x1, y0 + h)
    pth.lineTo(x0, y0 + h)
    pth.close()
    c.drawPath(pth, lin_paint(0, y0, 0, y0 + h, ["#B07845", "#7A4B28", "#5A361B"], None, a))
    c.save()
    c.clipPath(pth, doAntiAlias=True)
    for xx in range(x0 + 60, x1, 160):
        c.drawLine(xx, y0, xx, y0 + h, P("#3B2210", 0.45 * a, stroke=3))
    for yy in (y0 + 52, y0 + 104):
        c.drawLine(x0, yy, x1, yy, P("#3B2210", 0.22 * a, stroke=2))
    c.restore()
    c.drawPath(pth, P("#2E1A0B", 0.75 * a, stroke=3))


def elephant_leg(c, x, y, s=1.0, a=1.0):
    """An elephant's front leg and foot, (x, y) = the floor under the middle of the foot; the leg goes up out of the picture."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-80, -760, 160, 710, 34), lin_paint(-80, 0, 80, 0, ["#6F7887", "#A5ADBA", "#6A7382"], None, a))
    for yy in (-330, -270, -210, -150):
        c.drawArc(R(-66, yy, 132, 34), 20, 140, False, P("#4B5563", 0.5 * a, stroke=3))
    foot = rr(-100, -66, 200, 66, 26)
    c.drawRRect(foot, lin_paint(-100, 0, 100, 0, ["#5F6877", "#9AA3B1", "#566070"], None, a))
    c.drawRRect(foot, P("#1F2937", 0.5 * a, stroke=3))
    for i in range(4):
        c.drawRRect(rr(-80 + i * 44, -30, 34, 30, 10), P("#E8E4DA", a))
    c.restore()


def elephant(c, x, y, s=1.0, a=1.0):
    """A cartoon elephant facing right, (x, y) = the ground under the body; about 330 wide and 210 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    g1, g2 = "#A3AAB8", "#6B7384"
    for lx in (-96, 56):
        c.drawRRect(rr(lx, -90, 42, 90, 12), P(g2, a))
    c.drawRRect(rr(-124, -206, 250, 140, 66), lin_paint(0, -206, 0, -66, ["#BCC3CE", g1], None, a))
    for lx in (-62, 100):
        c.drawRRect(rr(lx, -90, 44, 90, 12), P(g1, a))
    c.drawCircle(134, -156, 58, P("#B2B9C5", a))
    c.drawOval(R(74, -202, 74, 104), P("#97A0AE", a))
    c.drawOval(R(84, -190, 50, 78), P("#D6A3A8", 0.55 * a))
    trunk = skia.Path()
    trunk.moveTo(176, -132)
    trunk.cubicTo(226, -100, 222, -40, 190, -12)
    c.drawPath(trunk, P("#B2B9C5", a, stroke=34))
    c.drawCircle(156, -172, 6, P("#0F172A", a))
    tusk = skia.Path()
    tusk.moveTo(168, -112)
    tusk.cubicTo(196, -96, 204, -78, 198, -62)
    c.drawPath(tusk, P("#F8F5EC", a, stroke=9))
    c.drawLine(-124, -150, -150, -104, P(g2, a, stroke=8))
    c.restore()


def shoe(c, x, y, s=1.0, a=1.0, hw=16.0, col=RED, leg=True, steel=0.0):
    """A stiletto seen from the side, (x, y) = the tip of the heel on the floor; about 300 wide (toe to the right) and 215 tall at s = 1.
    hw = the width of the heel at its tip; leg adds the lower leg going up out of the picture; steel > 0 shows a steel strip in the heel."""
    if a <= 0.01 or s <= 0.01:
        return
    dark = "#9F1239"
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if leg:
        poly(c, [(8, -196), (60, -206), (76, -760), (-8, -760)], SKIN, a)
        poly(c, [(8, -196), (22, -198), (34, -760), (-8, -760)], "#FFFFFF", 0.1 * a)
    top = hw * 0.5 + 12
    heel = [(-top - 4, -152), (top + 10, -152), (hw * 0.5, 0), (-hw * 0.5, 0)]
    poly(c, heel, dark, a)
    if steel > 0.01:
        poly(c, [(-hw * 0.18, -146), (hw * 0.18, -146), (hw * 0.14, -4), (-hw * 0.14, -4)], "#E2E8F0", a * clamp(steel))
    pth = skia.Path()
    pth.moveTo(-28, -190)
    pth.lineTo(-24, -156)
    pth.lineTo(18, -148)
    pth.cubicTo(90, -112, 170, -50, 256, -10)
    pth.cubicTo(272, -12, 276, -26, 262, -34)
    pth.cubicTo(200, -70, 120, -118, 60, -196)
    pth.cubicTo(50, -214, 10, -214, -28, -190)
    pth.close()
    c.drawPath(pth, lin_paint(0, -214, 0, -10, [col, "#E11D48"], None, a))
    c.drawPath(pth, P("#0B1030", 0.5 * a, stroke=3))
    c.drawLine(70, -190, 252, -34, P("#FFFFFF", 0.35 * a, stroke=4))
    c.restore()


def heelcol(c, x, y0, y1, w, a=1.0, kind="wood", crack=0.0, steel=0.0, tilt=0.0):
    """A heel as a column seen from the side: top y0, tip y1, width w, centred on x.  kind wood | shoe.  crack 0..1 breaks it at 55 % of its
    height and the lower part swings out; steel 0..1 slides a steel strip down into it (the heel turns see-through)."""
    if a <= 0.01:
        return
    yc = lerp(y0, y1, 0.55)
    base = ["#C58B55", "#8A5A32"] if kind == "wood" else [RED, "#BE123C"]

    def body(ya, yb):
        c.drawRRect(rr(x - w / 2, ya, w, yb - ya, 4), lin_paint(x - w / 2, 0, x + w / 2, 0, base, None, a * (1 - 0.5 * steel)))
        c.drawRRect(rr(x - w / 2, ya, w, yb - ya, 4), P("#2B1A0C", 0.55 * a, stroke=2.5))
        if kind == "wood":
            for gx in (-0.28, 0.08, 0.3):
                c.drawLine(x + gx * w, ya + 4, x + gx * w, yb - 4, P("#5B3A1E", 0.35 * a * (1 - 0.5 * steel), stroke=2))
    c.save()
    c.translate(x, y1)
    c.rotate(tilt)
    c.translate(-x, -y1)
    body(y0, yc + 1)
    c.save()
    c.translate(x + w / 2, yc)
    c.rotate(38.0 * e_out(clamp(crack)))
    c.translate(-(x + w / 2), -yc)
    body(yc, y1)
    c.restore()
    if steel > 0.01:
        ys = lerp(y0 + 6, y1 - 6, e_out(clamp(steel)))
        sw = max(7.0, w * 0.34)
        add_glow(c, x, (y0 + ys) / 2, 70, "#BAE6FD", 0.35 * a)
        c.drawRRect(rr(x - sw / 2, y0 + 6, sw, max(6.0, ys - y0 - 6), 3), lin_paint(x - sw / 2, 0, x + sw / 2, 0, ["#F1F5F9", "#94A3B8", "#E2E8F0"], None, a))
    if crack > 0.01:
        k = clamp(crack * 3)
        zz = [(x - w / 2 - 4, yc - 2), (x - w / 4, yc + 9), (x, yc - 7), (x + w / 4, yc + 9), (x + w / 2 + 4, yc - 2)]
        for (xa, ya), (xb, yb) in zip(zz, zz[1:]):
            c.drawLine(xa, ya, xb, yb, P("#FFFFFF", 0.95 * a * k, stroke=4))
    c.restore()


def coin(c, x, y, rx, ry, a=1.0):
    """A coin lying flat, seen at a slant."""
    if a <= 0.01:
        return
    c.drawOval(R(x - rx, y - ry + 12, 2 * rx, 2 * ry), P("#B45309", a))
    c.drawOval(R(x - rx, y - ry, 2 * rx, 2 * ry), lin_paint(x - rx, y - ry, x + rx, y + ry, ["#FDE68A", "#F59E0B"], None, a))
    c.drawOval(R(x - rx * 0.8, y - ry * 0.8, 1.6 * rx, 1.6 * ry), P("#B45309", 0.5 * a, stroke=3))
    c.drawOval(R(x - rx, y - ry, 2 * rx, 2 * ry), P("#78350F", 0.7 * a, stroke=3))


def hood(c, x, y, s=1.0, a=1.0, t=0.0):
    """A range hood over a pan on a stove, (x, y) = the stove top in the middle; steam rises into the hood."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-130, -30, 260, 30, 8), P("#475569", a))
    c.drawRRect(rr(-96, -66, 192, 36, 10), P("#CBD5E1", a))
    c.drawRect(R(-96, -48, 192, 6), P("#64748B", a))
    c.drawRRect(rr(96, -58, 46, 20, 6), P("#CBD5E1", a))
    poly(c, [(-60, -360), (60, -360), (170, -250), (-170, -250)], "#E2E8F0", a)
    poly(c, [(-60, -360), (60, -360), (170, -250), (-170, -250)], "#0B1030", 0.0)
    c.drawRect(R(-26, -470, 52, 112), P("#94A3B8", a))
    c.drawRRect(rr(-180, -256, 360, 22, 8), P("#94A3B8", a))
    c.drawRect(R(-150, -234, 300, 8), P("#FDE68A", 0.9 * a))
    for i in range(3):
        u = ((t * 0.5 + i / 3.0) % 1.0)
        pth = skia.Path()
        x0 = -50 + 50 * i
        pth.moveTo(x0, -70)
        for k in range(1, 7):
            pth.lineTo(x0 + 14 * math.sin(u * 7 + k * 1.1 + i), -70 - 26 * k * (0.9 + 0.2 * u))
        c.drawPath(pth, P("#E2E8F0", 0.55 * a * (1 - 0.4 * u), stroke=7))
    c.restore()


def globe(c, x, y, r, a=1.0, spin=0.0):
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, lin_paint(x - r, y - r, x + r, y + r, ["#38BDF8", "#1D4ED8"], None, a))
    c.save()
    c.clipPath(skia.Path.Circle(x, y, r), doAntiAlias=True)
    for bx, by, bw, bh in ((-0.45, -0.2, 0.55, 0.42), (0.2, 0.15, 0.5, 0.5), (-0.1, -0.7, 0.4, 0.28), (0.55, -0.45, 0.3, 0.28)):
        ox = ((bx * r + spin * 30 + r * 1.6) % (r * 3.2)) - r * 1.6
        c.drawOval(R(x + ox, y + by * r, bw * r * 1.6, bh * r * 1.4), P("#4ADE80", 0.9 * a))
    c.restore()
    c.drawCircle(x, y, r, P("#E0F2FE", 0.8 * a, stroke=4))
    c.drawCircle(x - r * 0.35, y - r * 0.4, r * 0.55, rad_paint(x - r * 0.35, y - r * 0.4, r * 0.55, [("#FFFFFF", 0.3 * a), ("#FFFFFF", 0.0)], [0.0, 1.0]))


# ---------------------------------------------------------------------------------------------- the episode
class Stiletto(Mix, EpisodeV2):
    BUILD_NO = 168
    LOOK = 3
    FIRST_SET = "press"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "STILETTO HEEL", "ar_sa": "كعب رفيع"}
    EMPH = {"en": ["STILETTO", "PRESS", "ELEPHANT", "ELEPHANT'S", "WEIGHS", "PRESSURE", "WEIGHT", "AREA", "COIN", "WOODEN", "SNAP", "STEEL",
                   "HUGE", "FIFTY-KILO", "FORTY", "AIR", "DENT", "DOUBLE", "QUARTER", "1950S", "THIN", "SPREAD", "WORLD", "FOLLOW",
                   "FIFTEEN", "CONGRATS", "YOURSELF", "FORGIVEN"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الكعب", "الرفيع", "يضغط", "الفيل", "أثقل", "الضغط", "الوزن", "المساحة", "عملة", "الخشب",
                                                    "ينكسر", "حديد", "ضخم", "بخمسين", "أربعين", "الهواء", "ضاعفنا", "للربع", "الخمسينات",
                                                    "وانتشر", "العالم", "تابعنا", "خمسة", "مبروك", "بنفسك", "سامحت", "كعب"]]}
    KEYS = {"ar_sa": {
        ("hook", "STILETTO"): "الكعب", ("hook", "PRESS"): "يضغط", ("hook", "ELEPHANT"): "الفيل", ("hook", "FOOT"): "رجل",
        ("break1", "ELEPHANT"): "الفيل", ("break1", "WEIGHS"): "أثقل", ("break1", "HOW"): "كيف", ("break1", "TINY"): "صغير",
        ("break1", "HARDER"): "أكثر",
        ("fix1", "PRESSURE"): "الضغط", ("fix1", "WEIGHT"): "الوزن", ("fix1", "DIVIDED"): "مقسوم", ("fix1", "AREA"): "المساحة",
        ("fix1", "HEEL"): "الكعب", ("fix1", "SMALLER"): "أصغر", ("fix1", "COIN"): "عملة",
        ("break2", "THIN"): "رفيع", ("break2", "WOODEN"): "الخشب", ("break2", "SNAP"): "ينكسر", ("break2", "WIDE"): "عرض",
        ("break2", "STRONG"): "يقوى",
        ("fix2", "MAKERS"): "صانع", ("fix2", "STEEL"): "حديد", ("fix2", "STRIP"): "شريط", ("fix2", "INSIDE"): "داخل",
        ("fix2", "STRONG"): "وقوي", ("fix2", "THIN"): "رفيع",
        ("break3", "TIP"): "الطرف", ("break3", "HUGE"): "ضخم", ("break3", "FIFTY"): "بخمسين", ("break3", "WOMAN"): "امرأة",
        ("break3", "FORTY"): "أربعين", ("break3", "AIR"): "الهواء", ("break3", "FLOORS"): "الأرضية", ("break3", "DENT"): "تخرب",
        ("fix3", "WIDER"): "نوسع", ("fix3", "DOUBLE"): "ضاعف", ("fix3", "WIDTH"): "عرض", ("fix3", "DROPS"): "ينزل",
        ("fix3", "QUARTER"): "ربع",
        ("break4", "WIDE"): "العريض", ("break4", "1950S"): "الخمسينات", ("break4", "PEOPLE"): "الناس", ("break4", "THIN"): "الرفيع",
        ("fix4", "DESIGNERS"): "مصمم", ("fix4", "KEPT"): "خلوه", ("fix4", "THIN"): "رفيع", ("fix4", "STEEL"): "حديد",
        ("fix4", "SPREAD"): "انتشر", ("fix4", "WORLD"): "العالم",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "RANGE"): "شفاط", ("cta", "HOOD"): "المطبخ",
        ("reveal", "HEEL"): "الكعب", ("reveal", "TINY"): "نقطة", ("reveal", "ELEPHANT"): "الفيل", ("reveal", "SPREADS"): "يوزع",
        ("reveal", "WIDE"): "عريض",
        ("stat", "FIFTEEN"): "خمسة", ("stat", "ELEPHANT"): "الفيل", ("stat", "FORTY"): "أربعين", ("stat", "AIR"): "الهواء",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "FLOOR"): "الأرضية", ("tag", "NEVER"): "عمرها", ("tag", "FORGIVEN"): "سامحت", ("tag", "STILETTO"): "رفيع"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a range hood"),
                   "stat": [("15x", "AN ELEPHANT'S FOOT"), ("40x", "THE AIR AROUND US")],
                   "L": {"name": "STILETTO HEEL", "spot": "PRESSES HARDER THAN AN ELEPHANT",
                         "wtc": "AN ELEPHANT WEIGHS FAR MORE", "howc": "HOW CAN A TINY HEEL PRESS MORE?",
                         "prc": "PRESSURE = WEIGHT / AREA", "patchc": "YOUR WEIGHT ON A TINY PATCH",
                         "woodc": "A THIN WOODEN HEEL WOULD SNAP", "needc": "WOOD NEEDS A WIDE HEEL",
                         "steelc": "A STEEL STRIP INSIDE", "strongc": "STEEL IS STRONG: THIN IS OK",
                         "hugec": "A THIN TIP = HUGE PRESSURE", "denc": "50 KG ON ONE HEEL DENTS FLOORS",
                         "widerc": "MAKE THE HEEL WIDER", "dblc": "DOUBLE WIDTH, QUARTER PRESSURE",
                         "widc": "A WIDE HEEL IS NOT A STILETTO", "fiftc": "IN THE 1950S PEOPLE WANTED THIN",
                         "keptc": "KEEP THE THIN STEEL HEEL", "spreadc": "THE STYLE SPREAD WORLDWIDE",
                         "rv1": "YOUR WEIGHT ON A TINY PATCH", "rv2": "AN ELEPHANT SPREADS IT WIDE",
                         "tag1": "THE FLOOR HAS NEVER ONCE", "tag2": "FORGIVEN A STILETTO",
                         "tpress": "PRESSURE", "tweight": "WEIGHT", "tarea": "AREA", "tip": "TIP", "thin": "THIN", "wide": "WIDE",
                         "steel": "STEEL", "wood": "WOOD", "strong": "STRONG", "u_kg": "kg", "air": "AIR", "weight": "WEIGHT",
                         "heel": "STILETTO", "eleph": "ELEPHANT'S FOOT", "y50": "1950s", "nope": "NOPE.", "coin": "COIN",
                         "b1": "A STILETTO HEEL", "b2": "AN ELEPHANT'S FOOT", "b3": "THE AIR AROUND US", "quarter": "1/4",
                         "pressl": "PRESSURE", "patch": "TINY PATCH", "footl": "WIDE FOOT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: شفّاط المطبخ"),
                      "stat": [("15", "ضعف رجل الفيل"), ("40", "ضعف ضغط الهواء")],
                      "L": {"name": "كعب رفيع", "spot": "يضغط أكثر من الفيل",
                            "wtc": "الفيل أثقل منك بكثير", "howc": "كيف كعب صغير يضغط أكثر؟",
                            "prc": "الضغط = الوزن على المساحة", "patchc": "وزنك كله على نقطة صغيرة",
                            "woodc": "كعب رفيع من الخشب ينكسر", "needc": "الخشب يحتاج عرض",
                            "steelc": "شريط حديد داخل الكعب", "strongc": "الحديد قوي: يصير رفيع",
                            "hugec": "الطرف الصغير ضغطه ضخم", "denc": "خمسين كيلو على كعب تخرّب الأرضية",
                            "widerc": "نوسّع الكعب", "dblc": "ضعف العرض: ربع الضغط",
                            "widc": "الكعب العريض مو كعب رفيع", "fiftc": "في الخمسينات الناس يبون الرفيع",
                            "keptc": "خلّوه رفيع بالحديد", "spreadc": "وانتشر في العالم",
                            "rv1": "وزنك على نقطة صغيرة", "rv2": "والفيل يوزّعه على رجل عريضة",
                            "tag1": "الأرضية عمرها ما", "tag2": "سامحت كعب رفيع",
                            "tpress": "الضغط", "tweight": "الوزن", "tarea": "المساحة", "tip": "الطرف", "thin": "رفيع", "wide": "عريض",
                            "steel": "حديد", "wood": "خشب", "strong": "قوي", "u_kg": "كيلو", "air": "الهواء", "weight": "الوزن",
                            "heel": "الكعب الرفيع", "eleph": "رجل الفيل", "y50": "الخمسينات", "nope": "أبدًا.", "coin": "عملة",
                            "b1": "كعب رفيع", "b2": "رجل الفيل", "b3": "الهواء حولنا", "quarter": "1/4",
                            "pressl": "الضغط", "patch": "نقطة صغيرة", "footl": "رجل عريضة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "stiletto": ("hook", "STILETTO", 0.1), "press": ("hook", "PRESS", 0.45), "elephant": ("hook", "ELEPHANT", 0.72),
            "foot": ("hook", "FOOT", 0.92),
            "eleph1": ("break1", "ELEPHANT", 0.1), "weighs": ("break1", "WEIGHS", 0.3), "how": ("break1", "HOW", 0.55),
            "tiny": ("break1", "TINY", 0.72), "harder1": ("break1", "HARDER", 0.94),
            "pressure": ("fix1", "PRESSURE", 0.1), "weight": ("fix1", "WEIGHT", 0.28), "divided": ("fix1", "DIVIDED", 0.4),
            "area": ("fix1", "AREA", 0.55), "heel2": ("fix1", "HEEL", 0.68), "smaller": ("fix1", "SMALLER", 0.84), "coin": ("fix1", "COIN", 0.95),
            "thin2": ("break2", "THIN", 0.15), "wooden": ("break2", "WOODEN", 0.3), "snap": ("break2", "SNAP", 0.5),
            "wide2": ("break2", "WIDE", 0.78), "strong": ("break2", "STRONG", 0.95),
            "makers": ("fix2", "MAKERS", 0.1), "steel": ("fix2", "STEEL", 0.4), "strip": ("fix2", "STRIP", 0.55),
            "inside": ("fix2", "INSIDE", 0.7), "strong2": ("fix2", "STRONG", 0.84), "thin3": ("fix2", "THIN", 0.97),
            "tip": ("break3", "TIP", 0.1), "huge": ("break3", "HUGE", 0.22), "fifty": ("break3", "FIFTY", 0.42),
            "woman": ("break3", "WOMAN", 0.52), "forty": ("break3", "FORTY", 0.7), "air": ("break3", "AIR", 0.84),
            "floors": ("break3", "FLOORS", 0.92), "dent": ("break3", "DENT", 0.98),
            "wider": ("fix3", "WIDER", 0.2), "double": ("fix3", "DOUBLE", 0.4), "width": ("fix3", "WIDTH", 0.55),
            "drops": ("fix3", "DROPS", 0.8), "quarter": ("fix3", "QUARTER", 0.95),
            "wide4": ("break4", "WIDE", 0.1), "y1950": ("break4", "1950S", 0.7), "people": ("break4", "PEOPLE", 0.82),
            "thin4": ("break4", "THIN", 0.97),
            "designers": ("fix4", "DESIGNERS", 0.12), "kept": ("fix4", "KEPT", 0.28), "thin5": ("fix4", "THIN", 0.4),
            "steel5": ("fix4", "STEEL", 0.5), "spread": ("fix4", "SPREAD", 0.82), "world": ("fix4", "WORLD", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "range": ("cta", "RANGE", 0.82), "hood": ("cta", "HOOD", 0.95),
            "heel5": ("reveal", "HEEL", 0.08), "tiny5": ("reveal", "TINY", 0.45), "eleph5": ("reveal", "ELEPHANT", 0.65),
            "spreads": ("reveal", "SPREADS", 0.8), "wide5": ("reveal", "WIDE", 0.92),
            "n15": ("stat", "FIFTEEN", 0.3), "eleph6": ("stat", "ELEPHANT", 0.5), "n40": ("stat", "FORTY", 0.8), "air6": ("stat", "AIR", 0.95),
            "cong2": ("closer", "CONGRATS", 0.16),
            "floor6": ("tag", "FLOOR", 0.2), "never": ("tag", "NEVER", 0.4), "forgiven": ("tag", "FORGIVEN", 0.7),
            "stiletto6": ("tag", "STILETTO", 0.95)})
        chain(T, ["pressure", "weight", "divided", "area"], 0.4)
        chain(T, ["steel", "strip", "inside"], 0.4)
        T["dent0"] = min(T["floors"], T["dent"])
        T["tend4"] = max(T["wide4"], T["thin4"])
        T["fix1end"] = min(T["coin"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(max(T["strong2"], T["thin3"]) + 1.0, s("break3") - 0.5)
        T["fix3end"] = min(T["quarter"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["world"] + 1.0, e("fix4") - 0.2)
        T["s1"] = max(T["n15"], s("stat") + 1.0)
        T["s2"] = max(T["n40"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "press", 1), ("fix1", "area", -1), ("break2", "wood", 1), ("break3", "floor", -1),
                           ("break4", "style", 1), ("cta", "press", -1), ("reveal", "area", 1), ("stat", "stat", -1),
                           ("closer", "press", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["harder1"], T["fix1end"]), (T["snap"], T["fix2end"]), (T["dent0"], T["fix3end"]), (T["tend4"], T["fix4end"])]
        self.shakes = [(T["harder1"] - 0.1, 0.3, 5), (T["coin"], 0.3, 4), (T["snap"] - 0.05, 0.35, 7), (T["thin3"], 0.3, 4),
                       (T["dent0"] - 0.05, 0.35, 7), (T["quarter"], 0.3, 4), (T["tend4"] - 0.1, 0.3, 5), (T["world"], 0.3, 4),
                       (T["wide5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["stiletto6"], 0.3, 6),
                       (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ shared pieces
    def _room(self, c, t, floor=True, dents=()):
        """The glass panel with a dark room behind and (optionally) the wooden floor."""
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        vrect(c, 50, 560, 980, 640, ["#141840", "#26225E", "#3B2A6A"], [0.0, 0.55, 1.0])
        c.drawRect(R(50, FY - 14, 980, 14), P("#0B1030", 0.45))
        if floor:
            floor_slab(c, dents)
        c.restore()

    def _tile(self, c, cx, cy, w, h, col, a=1.0):
        c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 22), P("#0F172A", 0.92 * a))
        c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 22), P(col, 0.95 * a, stroke=4))

    def _hot(self, c, x, y, r, a, col="#FF3B3B"):
        if a > 0.01:
            add_glow(c, x, y, r, col, a)

    # ------------------------------------------------------------------ set: press (hook, break1, cta, closer)
    def draw_press(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "hook":
            tH, tE, tP = T["stiletto"], T["elephant"], T["press"]
            dh = 44.0 * e_out(prog(t, tP - 0.1, tP + 0.5))                     # how deep the heel dents the floor
            de = 12.0 * e_out(prog(t, tE + 0.25, tE + 0.7))                    # and the elephant's foot
            self._room(c, t, dents=((700, 14, dh), (300, 100, de)))
            c.save()
            c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
            ue = e_out(prog(t, tE - 0.3, tE + 0.25))
            ke = prog(t, tE - 0.3, tE - 0.1)
            elephant_leg(c, 300, FY + de - 520 * (1 - ue), 0.8, a=clamp(ke * 1.5))
            uh = e_out(prog(t, tH - 0.3, tH + 0.2))
            kh = prog(t, tH - 0.3, tH - 0.1)
            shoe(c, 700, FY + dh * 0.85 - 560 * (1 - uh), 0.92, a=clamp(kh * 1.5))
            self._hot(c, 700, FY + dh, 70, 0.95 * clamp(dh / 20.0))
            self._hot(c, 300, FY + de, 150, 0.32 * clamp(de / 8.0), "#FDBA74")
            ring(c, 700, FY + 6, t, tP, "#FF6B6B", 24, 130)
            ring(c, 300, FY + 6, t, tE + 0.25, "#FDBA74", 40, 160)
            kl = e_back(prog(t, tP, tP + 0.4))
            if kl > 0.01:
                self.say(c, "heel", 700, 1148, 34 * kl, "#2B1A0C", a=clamp(kl))
            kf = e_back(prog(t, T["foot"] - 0.1, T["foot"] + 0.35))
            if kf > 0.01:
                self.say(c, "eleph", 300, 1148, 34 * kf, "#2B1A0C", a=clamp(kf))
            c.restore()
        elif ph == "break1":
            self._room(c, t)
            c.save()
            c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
            ang = -10.0 * e_back(prog(t, T["weighs"] - 0.15, T["weighs"] + 0.5))
            poly(c, [(490, FY), (590, FY), (540, FY - 74)], "#64748B", 1.0)
            ke = e_back(prog(t, T["eleph1"] - 0.15, T["eleph1"] + 0.4))
            kp = e_back(prog(t, s("break1") + 0.05, s("break1") + 0.45))
            c.save()
            c.translate(540, FY - 82)
            c.rotate(ang)
            c.drawRRect(rr(-290, -12, 580, 24, 8), lin_paint(0, -12, 0, 12, ["#C58B55", "#8A5A32"], None, 1.0))
            elephant(c, -170, -12, 0.66 * ke, a=min(1.0, ke * 1.5))
            if kp > 0.03:
                person(c, 200, -12, 122 * kp, SHIRTS[1], t, "stand", face=-1, a=min(1.0, kp * 1.5))
            c.restore()
            self.say(c, "eleph", 370, FY + 50, 28 * ke, "#2B1A0C", a=clamp(ke))
            kt = e_back(prog(t, T["tiny"] - 0.1, T["tiny"] + 0.4))
            if kt > 0.01:
                add_glow(c, 560, 740, 120 * kt, GOLD, 0.25)
                shoe(c, 480, 790, 0.62 * kt, a=clamp(kt * 1.5), leg=False)
            self.q(c, t, T["how"], 800, 690, 150)
            c.restore()
        elif ph == "cta":
            self._room(c, t, dents=((300, 14, 18),))
            c.save()
            c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
            shoe(c, 300, FY + 15, 0.92)
            kh = e_back(prog(t, T["range"] - 0.15, T["range"] + 0.45))
            if kh > 0.01:
                add_glow(c, 760, 800, 180 * kh, GOLD, 0.25)
                hood(c, 760, FY - 6, 0.78 * kh, a=clamp(kh * 1.5), t=t)
            c.restore()
        else:                                                               # closer: the shoe
            self._room(c, t, dents=((540, 14, 20),))
            c.save()
            c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
            add_glow(c, 600, 880, 220, GOLD, 0.2)
            shoe(c, 470, FY + 17, 1.0 + 0.02 * math.sin(t * 3))
            for dx, dy, ss_, ph_ in ((-420, -150, 1.0, 0.0), (400, -160, 0.8, 1.7), (-380, 130, 0.7, 3.1), (430, 140, 0.9, 2.2)):
                star4(c, 540 + dx, 800 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
            c.restore()
        c.restore()
        self.foot(c)

    def ui_press(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 44)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("wtc", s("break1") + 0.1, CYAN, 44), ("howc", T["how"] - 0.1, WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["harder1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["harder1"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: area (fix1, reveal)
    def draw_area(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._room(c, t, floor=(ph == "reveal"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "fix1":
            tb = s("fix1") + 0.05
            order = (T["pressure"], T["weight"], T["area"])
            words = ("tpress", "tweight", "tarea")
            cols = (RED, GOLD, CYAN)
            txs = (190, 540, 890)
            if self.rtl:
                txs = (890, 540, 190)
            for i in range(3):
                k = e_back(prog(t, order[i] - 0.1, order[i] + 0.35))
                if k <= 0.01:
                    continue
                c.save()
                c.translate(txs[i], 690)
                c.scale(k, k)
                glass(c, -120, -50, 240, 100, r=22)
                c.drawRRect(rr(-120, -50, 240, 100, 22), P(cols[i], 0.9, stroke=4))
                self.say(c, words[i], 0, 14, 36, cols[i], a=clamp(k))
                c.restore()
            ko = e_back(prog(t, T["weight"] - 0.1, T["weight"] + 0.35))
            if ko > 0.01:                                                   # "="
                ox = 365 if not self.rtl else 715
                for dy in (-9, 9):
                    c.drawLine(ox - 20 * ko, 690 + dy, ox + 20 * ko, 690 + dy, P("#F8FAFC", clamp(ko), stroke=8))
            kv = e_back(prog(t, T["divided"] - 0.1, T["divided"] + 0.35))
            if kv > 0.01:                                                   # divided by
                ox = 715 if not self.rtl else 365
                c.drawLine(ox - 20 * kv, 690, ox + 20 * kv, 690, P("#F8FAFC", clamp(kv), stroke=8))
                for dy in (-22, 22):
                    c.drawCircle(ox, 690 + dy, 7 * kv, P("#F8FAFC", clamp(kv)))
            # the heel standing on the floor, with a coin lying beside its tip
            hx = 540
            kd = e_back(prog(t, T["heel2"] - 0.15, T["heel2"] + 0.4))
            kc = e_back(prog(t, T["coin"] - 0.2, T["coin"] + 0.4))
            cdx = lerp(300, 0, e_out(kc)) if kc < 1 else 0.0
            if kc > 0.01:
                coin(c, hx + cdx, FY - 22, 150, 36, a=clamp(kc * 1.5))
            floor_slab(c, (), a=1.0)
            if kc > 0.01:
                coin(c, hx + cdx, FY - 22, 150, 36, a=clamp(kc * 1.5))
            if kd > 0.01:
                yt = FY - 22 - 330 * (1 - e_out(kd))
                c.drawRRect(rr(hx - 62, yt - 232, 124, 34, 12), P("#9F1239", clamp(kd * 1.5)))
                heelcol(c, hx, yt - 200, yt, 22, a=clamp(kd * 1.5), kind="shoe")
                kw = clamp(prog(t, T["weight"] + 0.2, T["weight"] + 0.8))
                if kw > 0.01:
                    arrow(c, hx, 770 - 40 * (1 - kw), hx, yt - 244, GOLD, clamp(kw), w=10, head=30)
                    self.say(c, "tweight", hx + 112, 800, 30, GOLD, a=clamp(kw))
                ks = e_back(prog(t, T["smaller"] - 0.1, T["smaller"] + 0.35))
                self._hot(c, hx, yt, 40 + 30 * ks, 0.9 * clamp(kd))
                if ks > 0.01:
                    c.drawOval(R(hx - 16, yt - 6, 32, 12), P("#FF3B3B", clamp(ks), stroke=4))
                    self.say(c, "patch", hx - 190, yt - 70, 30 * ks, "#FDE2E2", a=clamp(ks))
                    arrow(c, hx - 80, yt - 50, hx - 22, yt - 8, "#FDE2E2", clamp(ks), w=4, head=14)
            kk = e_back(prog(t, T["coin"] - 0.1, T["coin"] + 0.4))
            if kk > 0.01:
                self.say(c, "coin", hx + 215, FY - 70, 30 * kk, "#FDE68A", a=clamp(kk))
        else:                                                               # reveal: a tiny patch and a wide foot, the same weight
            tb = s("reveal") + 0.05
            hx, ex_ = 300, 760
            floor_slab(c, ((hx, 12, 16 * clamp(prog(t, T["tiny5"], T["tiny5"] + 0.4))),
                           (ex_, 90, 10 * clamp(prog(t, T["eleph5"] + 0.2, T["eleph5"] + 0.6)))))
            kd = e_back(prog(t, T["heel5"] - 0.15, T["heel5"] + 0.4))
            if kd > 0.01:
                yt = FY - 330 * (1 - e_out(kd))
                c.drawRRect(rr(hx - 62, yt - 232, 124, 34, 12), P("#9F1239", clamp(kd * 1.5)))
                heelcol(c, hx, yt - 200, yt, 22, a=clamp(kd * 1.5), kind="shoe")
                arrow(c, hx, 700, hx, yt - 244, GOLD, clamp(kd), w=10, head=30)
                kt = clamp(prog(t, T["tiny5"] - 0.1, T["tiny5"] + 0.4))
                self._hot(c, hx, FY + 6, 70, 0.95 * kt)
                if kt > 0.01:
                    self.say(c, "patch", hx, 1148, 30 * kt, "#2B1A0C", a=clamp(kt))
            ke = e_back(prog(t, T["eleph5"] - 0.15, T["eleph5"] + 0.4))
            if ke > 0.01:
                ue = e_out(ke)
                elephant_leg(c, ex_, FY + 10 * clamp(prog(t, T["eleph5"] + 0.2, T["eleph5"] + 0.6)) - 420 * (1 - ue), 0.8, a=clamp(ke * 1.5))
                ksp = clamp(prog(t, T["spreads"] - 0.1, T["spreads"] + 0.5))
                self._hot(c, ex_, FY + 8, 160 * ksp, 0.3 * ksp, "#FDBA74")
                if ksp > 0.01:
                    for i in range(5):                                       # the weight spread over the wide pad
                        ax = ex_ - 72 + 36 * i
                        arrow(c, ax, 700, ax, FY - 90, GOLD, clamp(ksp), w=6, head=18)
                kw = e_back(prog(t, T["wide5"] - 0.1, T["wide5"] + 0.35))
                if kw > 0.01:
                    self.say(c, "footl", ex_, 1148, 30 * kw, "#2B1A0C", a=clamp(kw))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_area(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("prc", s("fix1") + 0.1, CYAN, 46), ("patchc", T["heel2"] - 0.2, GOLD, 44)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, GOLD, 44), ("rv2", T["eleph5"] - 0.2, GOLD, 44)], s("stat") - 0.1)

    # ------------------------------------------------------------------ set: wood (break2, fix2)
    def draw_wood(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._room(c, t, floor=False)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, FY, 980, 140), P("#3A2410", 0.85))
        c.drawRect(R(50, FY - 4, 980, 6), P("#8A5A32", 0.9))
        if ph == "break2":
            kt = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.4))
            kw = e_back(prog(t, T["wooden"] - 0.1, T["wooden"] + 0.4))
            cr = clamp(prog(t, T["snap"] - 0.05, T["snap"] + 0.3))
            hx = 380
            if kw > 0.01:
                shake = 3 * math.sin(t * 60) * clamp(prog(t, T["snap"] - 0.4, T["snap"])) * (1 - cr)
                c.save()
                c.translate(shake, 0)
                c.drawRRect(rr(hx - 80, 700, 160, 34, 12), P("#475569", clamp(kw * 1.5)))
                heelcol(c, hx, 734, FY, 30, a=clamp(kw * 1.5), kind="wood", crack=cr, tilt=0.0)
                c.restore()
                ka = clamp(prog(t, T["wooden"], T["wooden"] + 0.4))
                arrow(c, hx, 560 + 40 * (1 - ka), hx, 692, GOLD, clamp(ka) * (1 - 0.5 * cr), w=10, head=30)
                self._hot(c, hx, FY, 60 * (1 - cr), 0.8 * clamp(ka))
            kth = e_back(prog(t, T["thin2"] - 0.1, T["thin2"] + 0.35))
            if kth > 0.01:                                                    # the width of the thin heel
                for xx in (hx - 15, hx + 15):
                    c.drawLine(xx, 830, xx, 862, P(CYAN, clamp(kth), stroke=4))
                c.drawLine(hx - 15, 846, hx + 15, 846, P(CYAN, clamp(kth), stroke=4))
                self.say(c, "thin", hx - 95, 856, 30 * kth, CYAN, a=clamp(kth))
            if cr > 0.01:
                for k in range(8):
                    an = k * 0.785 + 0.3
                    r0, r1 = 20, 20 + 70 * e_out(cr)
                    c.drawLine(hx + 14 + math.cos(an) * r0, 900 + math.sin(an) * r0, hx + 14 + math.cos(an) * r1, 900 + math.sin(an) * r1,
                               P("#FDE68A", 0.9 * (1 - cr), stroke=5))
            kb = e_back(prog(t, T["wide2"] - 0.1, T["wide2"] + 0.4))
            if kb > 0.01:
                bx = 740
                c.drawRRect(rr(bx - 100, 700, 200, 34, 12), P("#475569", clamp(kb * 1.5)))
                heelcol(c, bx, 734, FY, 92, a=clamp(kb * 1.5), kind="wood")
                arrow(c, bx, 580, bx, 692, GOLD, clamp(kb), w=10, head=30)
                self.say(c, "wide", bx, 880, 34 * kb, "#FDE68A", a=clamp(kb))
                ko = e_back(prog(t, T["strong"] - 0.1, T["strong"] + 0.4))
                okmark(c, bx, 960, ko, a=clamp(ko))
        else:
            tb = s("fix2") + 0.05
            hx = 540
            km = e_back(prog(t, T["makers"] - 0.1, T["makers"] + 0.4))
            ks = clamp(prog(t, T["strip"] - 0.2, T["strip"] + 0.8))
            if km > 0.01:
                c.drawRRect(rr(hx - 90, 700, 180, 34, 12), P("#475569", clamp(km * 1.5)))
                heelcol(c, hx, 734, FY, 34, a=clamp(km * 1.5), kind="wood", steel=ks)
            kst = e_back(prog(t, T["steel"] - 0.1, T["steel"] + 0.4))
            if kst > 0.01:
                self.say(c, "steel", hx - 210, 880, 40 * kst, "#E2E8F0", a=clamp(kst))
                arrow(c, hx - 110, 880, hx - 26, 900, "#E2E8F0", clamp(kst), w=5, head=16)
                kw = e_back(prog(t, T["inside"] - 0.1, T["inside"] + 0.4))
                if kw > 0.01:
                    self.say(c, "wood", hx + 190, 880, 34 * kw, "#FDE68A", a=clamp(kw))
                    arrow(c, hx + 100, 880, hx + 24, 900, "#FDE68A", clamp(kw), w=5, head=16)
            kg = e_back(prog(t, T["strong2"] - 0.1, T["strong2"] + 0.4))
            if kg > 0.01:
                arrow(c, hx, 560 + 40 * (1 - clamp(kg)), hx, 692, GOLD, clamp(kg), w=10, head=30)
                self.say(c, "strong", hx + 150, 640, 34 * kg, GREEN, a=clamp(kg))
                self._hot(c, hx, FY, 50, 0.7 * clamp(kg), "#7DD3FC")
            kn = e_back(prog(t, T["thin3"] - 0.1, T["thin3"] + 0.35))
            if kn > 0.01:
                for xx in (hx - 17, hx + 17):
                    c.drawLine(xx, 960, xx, 992, P(CYAN, clamp(kn), stroke=4))
                c.drawLine(hx - 17, 976, hx + 17, 976, P(CYAN, clamp(kn), stroke=4))
                self.say(c, "thin", hx - 100, 986, 30 * kn, CYAN, a=clamp(kn))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_wood(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("woodc", s("break2") + 0.1, CYAN, 44), ("needc", T["wide2"] - 0.15, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["snap"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["snap"] + 0.1, 1.0)
        else:
            self.seq([("steelc", s("fix2") + 0.1, CYAN, 46), ("strongc", T["strong2"] - 0.3, GOLD, 42)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: floor (break3, fix3)
    def draw_floor(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break3":
            dd = 62.0 * e_out(prog(t, T["dent0"] - 0.1, T["dent0"] + 0.5))
            self._room(c, t, dents=((420, 20, dd),))
            c.save()
            c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
            sink = dd * 0.85
            shoe(c, 420, FY + sink, 0.95 * k, a=clamp(k * 1.5))
            kh = clamp(prog(t, T["huge"] - 0.1, T["huge"] + 0.5))
            self._hot(c, 420, FY + sink, 50 + 60 * kh, 0.5 + 0.5 * kh)
            kt = e_back(prog(t, T["tip"] - 0.1, T["tip"] + 0.35))
            if kt > 0.01:
                self.say(c, "tip", 340, FY - 40, 34 * kt, "#FDE2E2", a=clamp(kt))
                arrow(c, 372, FY - 40, 410, FY - 4, "#FDE2E2", clamp(kt), w=4, head=14)
            kf = e_back(prog(t, T["fifty"] - 0.1, T["fifty"] + 0.4))
            if kf > 0.01:
                self._tile(c, 800, 680, 250, 120, GOLD, a=clamp(kf))
                text(c, "50", 762, 705, 62 * kf, "#F8FAFC", "Poppins-Black", a=clamp(kf))
                self.say(c, "u_kg", 868, 705, 34 * kf, GOLD, a=clamp(kf))
                arrow(c, 560, 680, 470, 720, GOLD, clamp(kf), w=6, head=20)
            ka = e_back(prog(t, T["forty"] - 0.1, T["forty"] + 0.4))
            if ka > 0.01:
                self._tile(c, 800, 830, 250, 120, RED, a=clamp(ka))
                text(c, "40x", 754, 858, 56 * ka, "#F8FAFC", "Poppins-Black", a=clamp(ka))
                kb = e_back(prog(t, T["air"] - 0.1, T["air"] + 0.4))
                if kb > 0.01:
                    self.say(c, "air", 866, 856, 32 * kb, CYAN, a=clamp(kb))
            if dd > 3:
                for sx in (-1, 1):                                          # cracks around the dent
                    c.drawLine(420 + sx * 40, FY + 4, 420 + sx * (60 + 40 * clamp(dd / 60.0)), FY + 30, P("#2E1A0B", 0.8, stroke=3))
            c.restore()
        else:
            kw = e_io(prog(t, T["wider"], T["double"] + 0.6))
            hw = 16.0 * (1 + kw)
            dd = lerp(62.0, 16.0, kw)
            self._room(c, t, dents=((400, 12 + 22 * kw, dd),))
            c.save()
            c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
            k = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.4))
            shoe(c, 400, FY + dd * 0.85, 0.95 * k, a=clamp(k * 1.5), hw=hw)
            self._hot(c, 400, FY + dd * 0.85, 40 + 60 * kw, 1.0 - 0.7 * kw)
            kd = e_back(prog(t, T["width"] - 0.1, T["width"] + 0.4))
            if kd > 0.01:                                                     # the heel's width, doubled
                wpx = hw * 0.95
                c.drawLine(400 - wpx / 2, 1010, 400 + wpx / 2, 1010, P(CYAN, clamp(kd), stroke=5))
                for xx in (400 - wpx / 2, 400 + wpx / 2):
                    c.drawLine(xx, 996, xx, 1024, P(CYAN, clamp(kd), stroke=5))
                kx = e_back(prog(t, T["double"] - 0.1, T["double"] + 0.4))
                if kx > 0.01:
                    text(c, "x2", 300, 1022, 50 * kx, CYAN, "Poppins-Black", a=clamp(kx))
                    arrow(c, 338, 1008, 400 - wpx / 2 - 6, 1010, CYAN, clamp(kx), w=4, head=14)
            # a stack of four blocks: the pressure; three of them go away at "quarter"
            kg = e_back(prog(t, s("fix3") + 0.3, s("fix3") + 0.8))
            kq = e_io(prog(t, T["drops"] - 0.1, T["quarter"] + 0.2))
            if kg > 0.01:
                self.say(c, "pressl", 800, 640, 34 * kg, "#FDE2E2", a=clamp(kg))
                for i in range(4):
                    by = 1010 - 90 * (i + 1) + 8
                    ai = clamp(kg * 1.5) * (1.0 if i == 0 else 1.0 - kq)
                    col = mix(RED, GREEN, kq) if i == 0 else RED
                    if ai > 0.01:
                        c.drawRRect(rr(730, by, 140, 76, 12), P(col, ai))
                        c.drawRRect(rr(730, by, 140, 76, 12), P("#FFFFFF", 0.35 * ai, stroke=3))
                kqq = e_back(prog(t, T["quarter"] - 0.1, T["quarter"] + 0.4))
                if kqq > 0.01:
                    text(c, "1/4", 800, 1058, 50 * kqq, "#F8FAFC", "Poppins-Black", a=clamp(kqq))
            c.restore()
        c.restore()
        self.foot(c)

    def ui_floor(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("hugec", s("break3") + 0.1, CYAN, 46), ("denc", T["fifty"] - 0.2, WARN, 42)], s("fix3") - 0.1)
            self.badge("alert", T["dent0"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["dent0"] + 0.1, 1.0)
        else:
            self.seq([("widerc", s("fix3") + 0.1, CYAN, 48), ("dblc", T["double"] - 0.2, GOLD, 42)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: style (break4, fix4)
    def draw_style(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "break4":
            k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.4))
            shoe(c, 270, FY, 0.82 * k, a=clamp(k * 1.5), hw=70, col="#94A3B8", leg=False)
            shoe(c, 700, FY, 0.82 * k, a=clamp(k * 1.5), hw=14, leg=False)
            kw = e_back(prog(t, T["wide4"] - 0.1, T["wide4"] + 0.4))
            if kw > 0.01:
                nomark(c, 380, 880, kw, a=clamp(kw), r=70, w=16)
                self.say(c, "wide", 270, 1148, 32 * kw, "#2B1A0C", a=clamp(kw))
            ky = e_back(prog(t, T["y1950"] - 0.1, T["y1950"] + 0.4))
            if ky > 0.01:
                c.save()
                c.translate(540, 650)
                c.scale(ky, ky)
                c.drawRRect(rr(-130, -46, 260, 92, 18), P("#0F172A", 0.92))
                c.drawRRect(rr(-130, -46, 260, 92, 18), P(GOLD, 0.95, stroke=5))
                self.say(c, "y50", 0, 20 if not self.rtl else 16, 56 if not self.rtl else 42, GOLD, a=clamp(ky))
                c.restore()
            kh = e_back(prog(t, T["thin4"] - 0.1, T["thin4"] + 0.4))
            if kh > 0.01:
                heart(c, 860, 760 - 6 * math.sin(t * 4), 1.1 * kh, a=clamp(kh))
                self.say(c, "thin", 700, 1148, 32 * kh, "#2B1A0C", a=clamp(kh))
        else:
            kd = e_back(prog(t, T["designers"] - 0.1, T["designers"] + 0.4))
            if kd > 0.01:
                person(c, 130, FY, 150 * kd, SHIRTS[0], t, "point", face=1, a=clamp(kd * 1.5))
            kk = e_back(prog(t, T["kept"] - 0.15, T["kept"] + 0.4))
            ksl = clamp(prog(t, T["steel5"] - 0.2, T["steel5"] + 0.6))
            if kk > 0.01:
                add_glow(c, 330, 860, 160 * kk, GOLD, 0.22)
                shoe(c, 260, FY, 0.9 * kk, a=clamp(kk * 1.5), steel=ksl, leg=False)
            kt = e_back(prog(t, T["thin5"] - 0.1, T["thin5"] + 0.4))
            if kt > 0.01:
                self.say(c, "thin", 260, 1148, 34 * kt, "#1E1208", a=clamp(kt))
            kq = e_back(prog(t, T["steel5"] - 0.1, T["steel5"] + 0.4))
            if kq > 0.01:
                self.say(c, "steel", 440, 1148, 34 * kq, "#1E1208", a=clamp(kq))
            kg = e_back(prog(t, T["spread"] - 0.2, T["spread"] + 0.5))
            if kg > 0.01:
                gx, gy, gr = 770, 850, 170
                globe(c, gx, gy, gr * kg, a=clamp(kg * 1.5), spin=t)
                for i, (px, py) in enumerate(((-0.45, -0.1), (0.1, 0.3), (0.45, -0.35), (-0.15, -0.5), (0.35, 0.55))):
                    kp = e_back(prog(t, T["spread"] + 0.15 + 0.17 * i, T["spread"] + 0.5 + 0.17 * i))
                    if kp > 0.01 and (px * px + py * py) < 0.9:
                        add_glow(c, gx + px * gr, gy + py * gr, 24 * kp, RED, 0.6)
                        c.drawCircle(gx + px * gr, gy + py * gr, 9 * kp, P("#FFF1F2", 1.0))
                        c.drawCircle(gx + px * gr, gy + py * gr, 9 * kp, P("#E11D48", 1.0, stroke=3))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_style(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("widc", s("break4") + 0.1, CYAN, 44), ("fiftc", T["y1950"] - 0.2, WARN, 42)], s("fix4") - 0.1)
            self.badge("alert", T["tend4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["tend4"], 1.0)
        else:
            self.seq([("keptc", s("fix4") + 0.1, CYAN, 46), ("spreadc", T["spread"] - 0.2, GOLD, 44)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (three bars)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        sgn = -1 if self.rtl else 1
        x0 = 960 if self.rtl else 120
        al = "right" if self.rtl else "left"
        rows = ((780, "b1", RED, 720.0, s("stat") + 0.1, s("stat") + 1.0), (920, "b2", "#FDBA74", 48.0, T["n15"] - 0.2, T["n15"] + 0.4),
                (1060, "b3", CYAN, 18.0, T["n40"] - 0.2, T["n40"] + 0.3))
        for y, key, col, ln, ta, tb in rows:
            k = clamp(prog(t, ta, tb))
            ka = clamp(prog(t, ta - 0.1, ta + 0.3))
            if ka <= 0.01:
                continue
            self.say(c, key, x0, y - 54, 32, "#E2E8F0", al, a=ka)
            w = max(8.0, ln * e_out(k))
            xl = x0 if not self.rtl else x0 - w
            c.drawRRect(rr(xl, y - 28, w, 56, 10), P(col, 0.95))
            c.drawRRect(rr(xl, y - 28, w, 56, 10), P("#FFFFFF", 0.35, stroke=3))
        kk = e_back(prog(t, T["n15"] - 0.1, T["n15"] + 0.4))
        if kk > 0.01:                                                       # a bracket between the heel's bar and the elephant's bar
            bx = x0 + sgn * 700
            c.drawLine(bx, 790, bx, 910, P(GOLD, 0.9 * clamp(kk), stroke=5))
            for yy in (790, 910):
                c.drawLine(bx, yy, bx - sgn * 24, yy, P(GOLD, 0.9 * clamp(kk), stroke=5))
        c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        # three stomps; each leaves a dent
        t0 = s("tag") + 0.4
        stomps = (t0, T["forgiven"] - 0.3, T["stiletto6"] - 0.2)
        ds = [(220 + 180 * i, 14, 26.0 * e_out(prog(t, st, st + 0.3))) for i, st in enumerate(stomps)]
        self._room(c, t, dents=ds)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        cur = 0
        for i, st in enumerate(stomps):
            if t >= st - 0.4:
                cur = i
        st = stomps[cur]
        u = prog(t, st - 0.4, st)
        hx = 220 + 180 * cur
        lift = 150 * (1 - e_in(u)) if u < 1.0 else 0.0
        sink = 26 * 0.85 * e_out(prog(t, st, st + 0.3))
        shoe(c, hx, FY + sink - lift, 0.8 * k, a=clamp(k * 1.5))
        for i, st_ in enumerate(stomps):
            ring(c, 220 + 180 * i, FY + 6, t, st_, "#FFB4A8", 20, 90, 0.5)
        ke = e_back(prog(t, T["never"] - 0.2, T["never"] + 0.35))
        if ke > 0.01:                                                       # the floor looks at you, not amused
            for ex_ in (790, 900):
                c.drawOval(R(ex_ - 26, FY + 38, 52, 62 * ke), P("#F8FAFC", clamp(ke)))
                c.drawCircle(ex_ - 6, FY + 72, 11 * ke, P("#0F172A", clamp(ke)))
            c.drawLine(764, FY + 30, 818, FY + 46, P("#2E1A0B", clamp(ke), stroke=8))
            c.drawLine(926, FY + 30, 872, FY + 46, P("#2E1A0B", clamp(ke), stroke=8))
            c.drawArc(R(810, FY + 104, 80, 40), 200, 140, False, P("#2E1A0B", clamp(ke), stroke=7))
        kb = e_back(prog(t, T["forgiven"] - 0.1, T["forgiven"] + 0.4))
        if kb > 0.01:
            c.save()
            c.translate(905, FY - 150)
            c.scale(kb, kb)
            c.drawRRect(rr(-110, -44, 220, 88, 30), P("#F1F5F9", 0.96))
            poly(c, [(-20, 44), (20, 44), (0, 74)], "#F1F5F9", 0.96)
            self.say(c, "nope", 0, 16, 44, "#0F172A", a=clamp(kb))
            c.restore()
        c.restore()
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["forgiven"] - 0.3, GOOD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6)]
        ev += [(T["stiletto"] + 0.2, sfx.thunk(5), -8), (T["press"], sfx.thunk(6), -5), (T["elephant"] + 0.25, sfx.thunk(7), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["eleph1"], sfx.pop(25), -6), (T["weighs"], sfx.thunk(26), -5),
               (T["how"], sfx.womp(), -10), (T["tiny"], sfx.pop(27), -6), (T["harder1"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["pressure"], sfx.pop(31), -6), (T["weight"], sfx.pop(32), -6),
               (T["divided"], sfx.pop(33), -6), (T["area"], sfx.pop(34), -6), (T["heel2"], sfx.thunk(35), -8),
               (T["coin"], sfx.pop(36), -4), (T["coin"] + 0.1, sfx.sparkle(0.7, 8, 37), -10), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["thin2"], sfx.pop(41), -6), (T["wooden"], sfx.pop(42), -6),
               (T["snap"], sfx.thunk(43), -2), (T["snap"] + 0.02, sfx.buzz(0.12), -8), (T["snap"] + 0.15, sfx.womp(), -10),
               (T["snap"] + 0.3, sfx.alarm(3, 820.0), -12), (T["wide2"], sfx.pop(44), -6), (T["strong"], sfx.pop(45), -4)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 46), -6), (T["makers"], sfx.pop(47), -6), (T["strip"] - 0.1, sfx.whoosh(0.5, False, 48), -10),
               (T["strip"] + 0.5, sfx.click(49), -4), (T["inside"], sfx.pop(50), -6), (T["strong2"], sfx.pop(51), -4),
               (T["thin3"], sfx.pop(52), -4), (T["thin3"] + 0.1, sfx.sparkle(0.7, 8, 53), -10), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["tip"], sfx.pop(55), -6), (T["huge"], sfx.pop(56), -6),
               (T["fifty"], sfx.pop(57), -6), (T["forty"], sfx.pop(58), -6), (T["dent0"], sfx.thunk(59), -3),
               (T["dent0"] + 0.05, sfx.womp(), -10), (T["dent0"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 60), -6), (T["wider"], sfx.pop(61), -6), (T["double"], sfx.pop(62), -6),
               (T["width"], sfx.tick(), -8), (T["drops"], sfx.whoosh(0.6, False, 63), -10), (T["quarter"], sfx.pop(64), -4),
               (T["quarter"] + 0.1, sfx.sparkle(0.7, 8, 65), -10), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 66), -6), (T["wide4"], sfx.thunk(67), -6), (T["y1950"], sfx.pop(68), -6),
               (T["thin4"], sfx.pop(69), -6), (T["tend4"] + 0.1, sfx.womp(), -10), (T["tend4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 70), -6), (T["designers"], sfx.pop(71), -6), (T["kept"], sfx.pop(72), -6),
               (T["steel5"], sfx.click(73), -6), (T["spread"], sfx.whoosh(0.7, False, 74), -8)]
        ev += [(T["spread"] + 0.3 + 0.17 * i, sfx.pop(75 + i), -10) for i in range(4)]
        ev += [(T["world"], sfx.pop(80), -4), (T["world"] + 0.1, sfx.sparkle(0.8, 8, 81), -10), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["range"], sfx.pop(94), -4),
               (T["range"] + 0.1, sfx.hiss(0.6, 95), -14)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 96), -6), (T["heel5"], sfx.thunk(97), -6), (T["tiny5"], sfx.pop(98), -6),
               (T["eleph5"], sfx.thunk(99), -5), (T["spreads"], sfx.whoosh(0.5, False, 100), -10), (T["wide5"], sfx.pop(101), -4),
               (T["wide5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(103), -2), (T["cong2"], sfx.sparkle(1.4, 18, 104), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") + 0.4, sfx.thunk(105), -4), (T["never"], sfx.womp(), -10), (T["forgiven"] - 0.3, sfx.thunk(106), -4),
               (T["forgiven"] + 0.1, sfx.pop(107), -6), (T["stiletto6"] - 0.2, sfx.thunk(108), -3), (T["stiletto6"] + 0.2, sfx.buzz(0.3), -10)]
        return ev


NAME = "stiletto"
EPISODE = Stiletto
