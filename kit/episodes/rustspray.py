"""Episode 160 - rust-fighting spray (a company set out to make a rust fighter for planes and rockets; rust needs water, so a
liquid that chases water away stops it; the mix was hard to get right and the fortieth try worked; a tin of liquid is awkward at
home, so it went into a spray can and reached store shelves in 1958; the recipe is a trade secret, but a 2009 lab test of a can
found light oils and mineral oil, the oil in baby oil; a thin oil spreads over the metal and pushes the water aside, hence "water
displacement" - the researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up can, no brand, no faces.

Sets: can (hook: a can and a rocket; break1: steel, water beads, rust; cta; closer), plate (fix1: planes and rockets, a bead on
steel and an oil film that pushes it off; reveal: the oil film sweeps three beads aside), tries (break2: vials that failed; fix2:
a grid of forty tries, the last one works), tin (break3: a messy tin and brush; fix3: the can, then a shelf), safe (break4: a
locked safe; fix4: a lab card with the two oils and a baby-oil bottle), stat (forty tally marks, a shelf), tag (a failed plan and
the number forty).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri, drop_icon  # noqa: F401

STEELC, RUSTC, RUSTD = "#9AA7BA", "#C2570C", "#7C2D12"
WATERC, OILC, CANC = "#7DD3FC", "#FBBF24", "#0E8F83"
CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"


def chain(T, names, gap=0.5):
    for a_, b_ in zip(names, names[1:]):
        T[b_] = max(T[b_], T[a_] + gap)


# ---------------------------------------------------------------------------------------------- small icons
def check_mark(c, x, y, k=1.0, a=1.0, size=18, lw=9):
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    pts = [(-size, 0), (-size * 0.3, size * 0.7), (size, -size * 0.7)]
    poly(c, pts, "#0B0B0B", a, stroke=lw + 5, close=False)
    poly(c, pts, GOOD, a, stroke=lw, close=False)
    c.restore()


def slab(c, x0, x1, ytop, h=110, a=1.0):
    """A steel slab seen from the side: its top face is at ytop."""
    vrect(c, x0, ytop, x1 - x0, h, ["#B6C2D3", "#8895A9", "#566175"], [0.0, 0.25, 1.0], r=10, a=a)
    c.drawRect(R(x0 + 8, ytop + 4, x1 - x0 - 16, 3), P("#FFFFFF", 0.45 * a))
    for i in range(6):
        yy = ytop + 26 + i * 13
        c.drawLine(x0 + 24 + (i * 53) % 90, yy, x1 - 30 - (i * 71) % 120, yy, P("#FFFFFF", 0.07 * a, stroke=2))


def rust_patch(c, cx, ytop, r, k, a=1.0):
    if k <= 0.01:
        return
    w = r * k
    p = skia.Path()
    p.moveTo(cx - w, ytop + 3)
    n = 8
    for i in range(n + 1):
        u = i / n
        hh = (7 + 6 * math.sin(i * 2.1 + cx * 0.05)) * k * math.sin(math.pi * u) ** 0.5
        p.lineTo(cx - w + 2 * w * u, ytop - hh)
    p.lineTo(cx + w, ytop + 3)
    p.close()
    c.drawPath(p, P(RUSTC, a))
    c.drawRRect(rr(cx - w * 0.9, ytop + 1, 1.8 * w, 12 * k + 2, 6), P(RUSTD, 0.8 * a))


def bead(c, cx, ytop, w, h, a=1.0):
    """A water bead sitting on a surface at ytop."""
    if a <= 0.01 or w < 4 or h < 2:
        return
    p = skia.Path()
    p.moveTo(cx - w / 2, ytop)
    p.cubicTo(cx - w / 2, ytop - h * 1.33, cx + w / 2, ytop - h * 1.33, cx + w / 2, ytop)
    p.close()
    c.drawPath(p, lin_paint(cx, ytop - h, cx, ytop, ["#E0F7FF", "#7DD3FC", "#38BDF8"], [0.0, 0.5, 1.0], 0.92 * a))
    c.drawPath(p, P("#FFFFFF", 0.6 * a, stroke=2.5))
    c.drawOval(R(cx - w * 0.28, ytop - h * 0.82, w * 0.22, h * 0.2), P("#FFFFFF", 0.7 * a))


def oil_film(c, x0, x1, ytop, t, a=1.0):
    if x1 - x0 < 4:
        return
    c.drawRRect(rr(x0, ytop - 10, x1 - x0, 11, 5), lin_paint(x0, 0, x1, 0, [OILC, "#FDE68A", OILC], None, 0.95 * a))
    sh = (t * 140) % max(x1 - x0 - 50, 1)
    c.drawRRect(rr(x0 + sh, ytop - 8, 46, 3, 2), P("#FFFFFF", 0.7 * a))


def can_nozzle(x, y, s, flip=False):
    """Where the mist leaves a can whose bottom centre is (x, y)."""
    return (x + (22 * s if flip else -22 * s), y - 361 * s)


def spray_can(c, x, y, s=1.0, a=1.0, press=0.0, flip=False):
    """A made-up spray can (teal, cream band, no brand), bottom centre at (x, y), about 372 * s tall; the nozzle faces left."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    c.drawOval(R(-74, -11, 148, 24), P("#000000", 0.28 * a, blur=6))
    cyl(c, -62, -270, 124, 270, CANC, r=20, a=a)
    cyl(c, -62, -214, 124, 104, "#FDE68A", a=a)
    drop_icon(c, 0, -162, 0.62, a)
    c.drawRect(R(-62, -218, 124, 5), P("#B45309", 0.8 * a))
    c.drawRect(R(-62, -113, 124, 5), P("#B45309", 0.8 * a))
    cyl(c, -44, -316, 88, 58, "#CBD5E1", r=14, a=a)
    cyl(c, -26, -356, 52, 46, "#1E293B", r=10, a=a)
    c.drawRRect(rr(-30, -372 + press * 7, 46, 22, 8), P("#EF4444", a))
    c.drawCircle(-26, -361 + press * 7, 4, P("#1E293B", a))
    c.restore()


def mist(c, x, y, ang, length, spread, t, k, col="#E0F2FE", n=30, seed=1):
    """A spray cloud leaving (x, y) along ang (degrees, 0 = right, 90 = down)."""
    if k <= 0.01:
        return
    rng = random.Random(seed)
    for i in range(n):
        u = (t * 1.5 + rng.random()) % 1.0
        an = math.radians(ang + rng.uniform(-spread, spread) / 2)
        d = u * length * (0.55 + rng.random() * 0.5)
        r = 5 + 20 * u * rng.uniform(0.6, 1.2)
        c.drawCircle(x + math.cos(an) * d, y + math.sin(an) * d, r, P(col, 0.5 * (1 - u) * k))


def rocket(c, x, y, s=1.0, a=1.0, tilt=0.0, flame=0.0, t=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    if flame > 0.01:
        fl = flame * (1 + 0.12 * math.sin(t * 31))
        add_glow(c, 0, 190, 120 * fl, "#FDBA74", 0.6)
        poly(c, [(-24, 112), (24, 112), (0, 112 + 120 * fl)], "#F97316", 0.95 * a)
        poly(c, [(-12, 112), (12, 112), (0, 112 + 70 * fl)], "#FEF08A", 0.95 * a)
    poly(c, [(-34, 50), (-78, 122), (-34, 106)], "#EF4444", a)
    poly(c, [(34, 50), (78, 122), (34, 106)], "#EF4444", a)
    body = skia.Path()
    body.moveTo(0, -150)
    body.cubicTo(54, -96, 46, 40, 34, 114)
    body.lineTo(-34, 114)
    body.cubicTo(-46, 40, -54, -96, 0, -150)
    c.drawPath(body, lin_paint(-46, 0, 46, 0, ["#CBD5E1", "#F8FAFC", "#94A3B8"], [0.0, 0.4, 1.0], a))
    c.drawCircle(0, -28, 19, P("#0B1030", a))
    c.drawCircle(0, -28, 14, P("#38BDF8", a))
    c.drawCircle(-5, -33, 4, P("#FFFFFF", 0.8 * a))
    c.restore()


def plane(c, x, y, s=1.0, a=1.0, rot=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    pts = [(0, -110), (16, -36), (112, 28), (112, 46), (16, 20), (12, 84), (44, 108), (44, 122), (0, 112), (-44, 122), (-44, 108),
           (-12, 84), (-16, 20), (-112, 46), (-112, 28), (-16, -36)]
    poly(c, pts, "#0B1030", a * 0.5, stroke=14)
    poly(c, pts, "#E2E8F0", a)
    poly(c, [(0, -110), (16, -36), (0, 20), (-16, -36)], "#F8FAFC", a)
    c.restore()


def tin(c, x, y, s=1.0, a=1.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-116, -12, 232, 26), P("#000000", 0.28 * a, blur=6))
    cyl(c, -100, -170, 200, 170, "#94A3B8", r=10, a=a)
    cyl(c, -100, -122, 200, 66, "#FDE68A", a=a)
    c.drawOval(R(-100, -192, 200, 44), P("#CBD5E1", a))
    c.drawOval(R(-86, -184, 172, 30), P("#B45309", a))
    c.drawOval(R(-62, -181, 62, 9), P("#FFFFFF", 0.3 * a))
    c.restore()


def brush(c, x, y, ang, s=1.0, a=1.0):
    """A paint brush whose bristle tip is at (x, y), the handle rising at angle ang (degrees from straight up)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-9, -150, 18, 130, 8), P("#D97706", a))
    c.drawRect(R(-15, -48, 30, 26), P("#CBD5E1", a))
    poly(c, [(-15, -22), (15, -22), (10, 0), (-10, 0)], "#B45309", a)
    c.restore()


def shelf(c, x0, x1, y, a=1.0):
    c.drawRRect(rr(x0, y, x1 - x0, 26, 6), lin_paint(0, y, 0, y + 26, ["#C08A5B", "#8A5A36"], None, a))
    c.drawRect(R(x0, y + 26, x1 - x0, 10), P("#5B3A22", 0.55 * a))


def padlock(c, x, y, s=1.0, a=1.0, shut=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sh = skia.Path()
    sh.moveTo(-24, -28)
    sh.lineTo(-24, -54 - (1 - shut) * 16)
    sh.cubicTo(-24, -92 - (1 - shut) * 16, 24, -92 - (1 - shut) * 16, 24, -54 - (1 - shut) * 16)
    sh.lineTo(24, -28 - (1 - shut) * 16)
    c.drawPath(sh, P("#0B0B0B", 0.6 * a, stroke=17))
    c.drawPath(sh, P("#CBD5E1", a, stroke=11))
    c.drawRRect(rr(-42, -30, 84, 66, 14), lin_paint(0, -30, 0, 36, ["#FDE68A", "#F59E0B", "#B45309"], [0.0, 0.5, 1.0], a))
    c.drawCircle(0, -2, 9, P("#3B2208", a))
    c.drawRRect(rr(-3.5, 2, 7, 18, 3), P("#3B2208", a))
    c.restore()


def vial(c, x, y, k=1.0, col="#FBBF24", a=1.0, fill=0.62, h=210, w=78):
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawRRect(rr(-w / 2, -h, w, h, w / 2.2), P("#BFE9FF", 0.18 * a))
    c.save()
    c.clipRRect(rr(-w / 2 + 5, -h + 5, w - 10, h - 10, w / 2.4))
    c.drawRect(R(-w / 2, -h * fill, w, h * fill), P(col, 0.88 * a))
    c.drawRect(R(-w / 2, -h * fill, w, 6), P("#FFFFFF", 0.3 * a))
    c.restore()
    c.drawRRect(rr(-w / 2, -h, w, h, w / 2.2), P("#FFFFFF", 0.5 * a, stroke=3))
    c.drawRRect(rr(-w / 2 - 6, -h - 8, w + 12, 14, 6), P("#E2E8F0", 0.85 * a))
    c.drawRRect(rr(-w / 2 + 12, -h + 26, 7, h * 0.55, 3), P("#FFFFFF", 0.35 * a))
    c.restore()


def baby_bottle(c, x, y, s=1.0, a=1.0):
    """A made-up baby-oil bottle: pink body, white cap, a drop on the front."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-70, -9, 140, 20), P("#000000", 0.28 * a, blur=6))
    cyl(c, -56, -250, 112, 250, "#F9A8D4", r=26, a=a)
    cyl(c, -34, -300, 68, 60, "#F8FAFC", r=12, a=a)
    cyl(c, -14, -330, 28, 36, "#F8FAFC", r=8, a=a)
    c.drawRRect(rr(-46, -190, 92, 104, 14), P("#FFFFFF", 0.9 * a))
    drop_icon(c, 0, -142, 0.62, a)
    c.restore()


def tally(c, x, y, n, a=1.0, col="#E2E8F0"):
    """One group of up to five tally marks, left edge x, baseline y."""
    for i in range(min(n, 4)):
        c.drawLine(x + i * 20, y - 66, x + i * 20, y, P(col, a, stroke=8))
    if n >= 5:
        c.drawLine(x - 14, y - 12, x + 78, y - 54, P(col, a, stroke=8))


def cloud_puff(c, x, y, s=1.0, a=1.0, t=0.0):
    """A pink cotton-candy cloud (the next build)."""
    if a <= 0.01 or s <= 0.01:
        return
    for dx, dy, r, col in ((-46, 10, 46, "#F9A8D4"), (0, -20, 58, "#FBCFE8"), (50, 8, 48, "#F9A8D4"), (-8, 30, 44, "#F472B6"),
                           (28, -34, 36, "#FDF2F8")):
        c.drawCircle(x + (dx + 3 * math.sin(t * 2 + dx)) * s, y + dy * s, r * s, P(col, 0.92 * a))
    c.drawRRect(rr(x - 10 * s, y + 52 * s, 20 * s, 96 * s, 6 * s), P("#E5C07B", a))


# ---------------------------------------------------------------------------------------------- the episode
class RustSpray(Mix, EpisodeV2):
    BUILD_NO = 160
    LOOK = 3
    FIRST_SET = "can"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "RUST SPRAY", "ar_sa": "بخاخ الصدأ"}
    EMPH = {"en": ["SPRAY", "ROCKET", "WATER", "STEEL", "RUST", "PUSH", "PUSHES", "FORTIETH", "SECRET", "MINERAL", "BABY", "THIN",
                   "DISPLACEMENT", "FORTY", "CONGRATS", "YOURSELF", "FOLLOW", "SHELVES", "TRIES", "FAILS"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["بخاخ", "صاروخ", "الموية", "الحديد", "صدأ", "يطرد", "الأربعين", "سر", "معدني", "الأطفال",
                                                    "رفيع", "إزاحة", "أربعين", "مبروك", "بنفسك", "تابعنا", "الرفوف", "فشلت", "خلطة"]]}
    KEYS = {"ar_sa": {
        ("hook", "SPRAY"): "بخاخ", ("hook", "GARAGE"): "الكراج", ("hook", "ROCKET"): "صاروخ",
        ("break1", "WATER"): "الموية", ("break1", "STEEL"): "الحديد", ("break1", "RUST"): "صدأ", ("break1", "HOW"): "كيف",
        ("break1", "PUSH"): "يطرد",
        ("fix1", "PLANES"): "الطيارات", ("fix1", "ROCKETS"): "الصواريخ", ("fix1", "NEEDS"): "وبدون", ("fix1", "WATER"): "موية",
        ("fix1", "STOPS"): "يجي",
        ("break2", "MIX"): "خلطة", ("break2", "PUSHES"): "تطرد", ("break2", "HARD"): "صعب",
        ("fix2", "KEPT"): "ظلوا", ("fix2", "TESTING"): "يجربون", ("fix2", "FORTIETH"): "الأربعين", ("fix2", "WORKED"): "نجحت",
        ("break3", "TIN"): "صفيح", ("break3", "AWKWARD"): "صعب",
        ("fix3", "SPRAY"): "بخاخ", ("fix3", "SHELVES"): "بسهولة",
        ("break4", "RECIPE"): "الوصفة", ("break4", "SECRET"): "سر", ("break4", "NOBODY"): "احد", ("break4", "INSIDE"): "فيها",
        ("fix4", "LAB"): "مختبر", ("fix4", "LIGHT"): "خفيفة", ("fix4", "MINERAL"): "معدني", ("fix4", "BABY"): "الأطفال",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "COTTON"): "غزل",
        ("reveal", "THIN"): "رفيع", ("reveal", "SPREADS"): "ينتشر", ("reveal", "PUSHES"): "يزيح", ("reveal", "DISPLACEMENT"): "إزاحة",
        ("reveal", "FORTIETH"): "الأربعين",
        ("stat", "FORTY"): "أربعين", ("stat", "1958"): "سنة",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "FAILS"): "فشلت", ("tag", "REMEMBER"): "تذكر", ("tag", "FORTY"): "أربعين"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: cotton candy"),
                   "stat": [("40", "TRIES TO GET THE MIX RIGHT"), ("1958", "ON STORE SHELVES")],
                   "L": {"name": "RUST-FIGHTING SPRAY", "spray": "A RUST-FIGHTING SPRAY", "rocketc": "MADE TO PROTECT A ROCKET",
                         "wsc": "WATER ON STEEL MEANS RUST", "howc": "HOW CAN A SPRAY PUSH WATER OFF?",
                         "planesc": "A RUST FIGHTER FOR PLANES AND ROCKETS", "needc": "RUST NEEDS WATER",
                         "chasec": "A LIQUID THAT CHASES WATER AWAY", "norust": "NO WATER, NO RUST",
                         "mixc": "A MIX THAT PUSHES WATER OFF STEEL", "hardc": "HARD TO GET RIGHT",
                         "keepc": "THE TEAM KEPT TESTING", "tryl": "TRY", "worked": "THE 40TH TRY WORKED",
                         "tinc": "A TIN OF LIQUID", "awkc": "AWKWARD TO USE AT HOME",
                         "spraycan": "SO THEY PUT IT IN A SPRAY CAN", "shelfc": "ON STORE SHELVES IN 1958",
                         "recipec": "THE RECIPE IS A TRADE SECRET", "nobodyc": "NOBODY OUTSIDE KNOWS WHAT IS IN IT",
                         "labc": "2009: A LAB TESTED A CAN", "oilsc": "LIGHT OILS + MINERAL OIL", "babyc": "THE OIL IN BABY OIL",
                         "lightl": "LIGHT OILS", "minl": "MINERAL OIL", "babyl": "BABY OIL",
                         "rv1": "A THIN OIL SPREADS AND PUSHES WATER ASIDE", "rv2": "WATER DISPLACEMENT", "rv3": "THE 40TH TRY",
                         "oill": "THIN OIL", "waterl": "WATER PUSHED ASIDE",
                         "tag1": "NEXT TIME YOUR PLAN FAILS", "tag2": "THIS SPRAY NEEDED 40 TRIES", "plan": "MY PLAN",
                         "failed": "FAILED", "triesl": "TRIES"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: غزل البنات"),
                      "stat": [("40", "محاولة لضبط الخلطة"), ("1958", "وصلت الرفوف")],
                      "L": {"name": "بخاخ يحارب الصدأ", "spray": "بخاخ يحارب الصدأ", "rocketc": "انصنع عشان يحمي صاروخ",
                            "wsc": "موية + حديد = صدأ", "howc": "كيف بخاخ يطرد الموية؟",
                            "planesc": "سائل يحارب الصدأ للطيارات والصواريخ", "needc": "الصدأ يبي موية",
                            "chasec": "سائل يطرد الموية", "norust": "بدون موية، ما في صدأ",
                            "mixc": "خلطة تطرد الموية عن الحديد", "hardc": "صعب تضبطها",
                            "keepc": "ظلوا يجربون", "tryl": "المحاولة", "worked": "نجحت المحاولة الأربعين",
                            "tinc": "سائل في علبة صفيح", "awkc": "صعب استخدامه في البيت",
                            "spraycan": "حطوه في بخاخ", "shelfc": "أي أحد يستخدمه بسهولة",
                            "recipec": "الوصفة سر تجاري", "nobodyc": "ما أحد برا الشركة يعرف وش فيها",
                            "labc": "مختبر فحص علبة", "oilsc": "زيوت خفيفة + زيت معدني", "babyc": "نفس زيت الأطفال",
                            "lightl": "زيوت خفيفة", "minl": "زيت معدني", "babyl": "زيت أطفال",
                            "rv1": "زيت رفيع ينتشر ويزيح الموية", "rv2": "إزاحة الموية", "rv3": "المحاولة الأربعين",
                            "oill": "زيت رفيع", "waterl": "الموية انزاحت",
                            "tag1": "ولو فشلت خطتك", "tag2": "هذا البخاخ احتاج أربعين محاولة", "plan": "خطتي",
                            "failed": "فشلت", "triesl": "محاولة"}}}
    CAMS = {"break1": ((540, 960, 1.0), (540, 955, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "spray": ("hook", "SPRAY", 0.15), "garage": ("hook", "GARAGE", 0.4), "rocket": ("hook", "ROCKET", 0.95),
            "water1": ("break1", "WATER", 0.15), "steel": ("break1", "STEEL", 0.3), "rust": ("break1", "RUST", 0.45),
            "how": ("break1", "HOW", 0.6), "push": ("break1", "PUSH", 0.82),
            "planes": ("fix1", "PLANES", 0.25), "rockets": ("fix1", "ROCKETS", 0.35), "needs": ("fix1", "NEEDS", 0.55),
            "water2": ("fix1", "WATER", 0.62), "stops": ("fix1", "STOPS", 0.95),
            "mix": ("break2", "MIX", 0.2), "pushes2": ("break2", "PUSHES", 0.4), "hard": ("break2", "HARD", 0.7),
            "kept": ("fix2", "KEPT", 0.2), "testing": ("fix2", "TESTING", 0.35), "fortieth": ("fix2", "FORTIETH", 0.8),
            "worked": ("fix2", "WORKED", 0.95),
            "tin": ("break3", "TIN", 0.35), "awk": ("break3", "AWKWARD", 0.8),
            "sprayc": ("fix3", "SPRAY", 0.4), "shelves": ("fix3", "SHELVES", 0.9),
            "recipe": ("break4", "RECIPE", 0.2), "secret": ("break4", "SECRET", 0.4), "nobody": ("break4", "NOBODY", 0.6),
            "inside": ("break4", "INSIDE", 0.95),
            "lab": ("fix4", "LAB", 0.3), "light": ("fix4", "LIGHT", 0.55), "mineral": ("fix4", "MINERAL", 0.7),
            "baby": ("fix4", "BABY", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "cotton": ("cta", "COTTON", 0.85),
            "thin": ("reveal", "THIN", 0.15), "spreads": ("reveal", "SPREADS", 0.35), "pushes": ("reveal", "PUSHES", 0.55),
            "disp": ("reveal", "DISPLACEMENT", 0.82), "fort2": ("reveal", "FORTIETH", 0.95),
            "forty": ("stat", "FORTY", 0.1), "y1958": ("stat", "1958", 0.7),
            "cong2": ("closer", "CONGRATS", 0.16),
            "fails": ("tag", "FAILS", 0.3), "remember": ("tag", "REMEMBER", 0.55), "forty2": ("tag", "FORTY", 0.9)})
        chain(T, ["spray", "garage", "rocket"], 0.6)
        chain(T, ["water1", "steel", "rust", "how", "push"], 0.5)
        chain(T, ["planes", "rockets", "needs", "water2"], 0.5)
        T["slabin"] = T["rockets"] + 0.45
        T["oil0"] = T["needs"] + 0.9
        T["oil1"] = T["oil0"] + clamp(s("break2") - 0.6 - T["oil0"], 1.0, 2.0)
        T["stops"] = min(max(T["stops"], T["oil1"] - 0.1), s("break2") - 0.6)
        T["fix1end"] = min(T["stops"] + 1.0, s("break2") - 0.5)
        chain(T, ["mix", "pushes2", "hard"], 0.6)
        T["fortieth"] = max(T["fortieth"], s("fix2") + 2.0)
        T["worked"] = max(T["worked"], T["fortieth"] + 0.4)
        T["fix2end"] = min(T["worked"] + 1.0, s("break3") - 0.5)
        T["count0"] = s("fix2") + 0.25
        chain(T, ["tin", "awk"], 0.9)
        chain(T, ["sprayc", "shelves"], 1.0)
        T["fix3end"] = min(T["shelves"] + 1.0, s("break4") - 0.5)
        chain(T, ["recipe", "secret", "nobody", "inside"], 0.6)
        chain(T, ["lab", "light", "mineral", "baby"], 0.6)
        T["fix4end"] = min(T["baby"] + 0.9, e("fix4") - 0.2)
        chain(T, ["thin", "spreads", "pushes", "disp", "fort2"], 0.7)
        T["fort2"] = max(T["fort2"], T["disp"] + 0.9)
        T["s1"] = max(T["forty"], s("stat") + 0.4)
        T["s2"] = max(T["y1958"], T["s1"] + 1.6)
        chain(T, ["fails", "remember", "forty2"], 0.7)
        for lab, ph, d in (("break1", "can", 1), ("fix1", "plate", -1), ("break2", "tries", 1), ("break3", "tin", -1),
                           ("break4", "safe", 1), ("cta", "can", -1), ("reveal", "plate", 1), ("stat", "stat", -1),
                           ("closer", "can", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["hard"], T["fix2end"]), (T["awk"], T["fix3end"]), (T["nobody"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["stops"], 0.3, 4), (T["hard"] - 0.1, 0.3, 5), (T["worked"], 0.3, 6),
                       (T["awk"] - 0.1, 0.3, 5), (T["shelves"], 0.3, 4), (T["nobody"] - 0.1, 0.3, 5), (T["baby"], 0.3, 4),
                       (T["disp"], 0.3, 4), (T["s1"], 0.25, 4), (T["forty2"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: can (hook, break1, cta, closer)
    def draw_can(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break1":
            ytop = 900
            slab(c, 90, 990, ytop)
            for i, x in enumerate((420, 620, 820)):
                kb = e_back(prog(t, T["water1"] + 0.15 * i - 0.1, T["water1"] + 0.15 * i + 0.4))
                kr = e_out(prog(t, T["rust"] + 0.2 * i, T["rust"] + 0.2 * i + 1.6))
                rust_patch(c, x, ytop, 80, kr)
                bead(c, x, ytop, 130 * kb, 64 * kb, min(1.0, kb * 1.5))
            kc = e_back(prog(t, T["how"] - 0.1, T["how"] + 0.4))
            spray_can(c, 220, ytop, 0.62 * kc, min(1.0, kc * 1.5), flip=True)
            self.q(c, t, T["how"], 540, 640, 170)
        else:
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
            if ph == "hook":
                cx, by, sc_ = 390, 1110, 1.3
            elif ph == "cta":
                cx, by, sc_ = 420, 1100, 1.2
            else:
                cx, by, sc_ = 540, 1090, 1.45
            fl = 6 * math.sin(t * 1.3)
            if ph == "hook":
                add_glow(c, 790, 700, 330, "#6D5BD0", 0.35)
                rk = e_back(prog(t, s("hook") + 0.1, s("hook") + 0.7))
                rocket(c, 790, 700 + 10 * math.sin(t * 1.5), 1.0 * rk, min(1.0, rk * 1.5), 16, 1.0, t)
                kd = prog(t, T["rocket"] - 0.7, T["rocket"] - 0.1)
                if kd > 0.01:
                    dsh = P(CYAN, 0.7 * kd, stroke=7)
                    dsh.setPathEffect(skia.DashPathEffect.Make([16, 12], t * 40))
                    c.drawCircle(790, 700, 215, dsh)
                    add_glow(c, 790, 700, 240, CYAN, 0.18 * kd)
                shelf(c, 80, 700, 1110)
                nz = can_nozzle(cx, by + fl, sc_, flip=True)
                mist(c, nz[0], nz[1], -28, 360, 26, t, prog(t, T["spray"], T["spray"] + 0.3) * (1 - prog(t, T["rocket"], T["rocket"] + 0.5)))
            elif ph == "cta":
                shelf(c, 80, 760, 1100)
                pk = e_back(prog(t, T["cotton"] - 0.2, T["cotton"] + 0.4))
                cloud_puff(c, 820, 800 + 8 * math.sin(t * 1.7), 1.25 * pk, min(1.0, pk * 1.4), t)
                star4(c, 940, 680, 0.9 * pk, 0.9)
            else:
                for dx, dy, ss, ph_ in ((-330, -330, 1.0, 0.0), (330, -360, 0.8, 1.7), (-300, 120, 0.7, 3.1), (320, 60, 0.9, 2.2)):
                    star4(c, 540 + dx, 700 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
                nz = can_nozzle(cx, by + fl, sc_, flip=True)
                mist(c, nz[0], nz[1], -90, 300, 150, t, prog(t, s("closer") + 0.1, s("closer") + 0.5), n=36, seed=3)
            spray_can(c, cx, by + fl, sc_ * k, min(1.0, k * 1.5), flip=True)
        c.restore()
        self.foot(c)

    def ui_can(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spray", s("hook") + 0.1, CYAN, 50), ("rocketc", T["garage"], GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("wsc", s("break1") + 0.1, CYAN, 46), ("howc", T["how"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: plate (fix1, reveal)
    def draw_plate(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        ytop = 1000
        if ph == "fix1":
            kp = e_back(prog(t, T["planes"] - 0.15, T["planes"] + 0.4))
            kr = e_back(prog(t, T["rockets"] - 0.15, T["rockets"] + 0.4))
            plane(c, 300, 690 + 6 * math.sin(t * 1.4), 0.9 * kp, min(1.0, kp * 1.5), -12)
            rocket(c, 790, 680 + 6 * math.sin(t * 1.6 + 1), 0.62 * kr, min(1.0, kr * 1.5), 10, 0.8, t)
            for x_, kk in ((300, kp), (790, kr)):
                if kk > 0.2:
                    star4(c, x_ + 120, 580, 0.8 * kk, 0.9)
            slab(c, 90, 990, ytop)
            kb = e_back(prog(t, T["slabin"] - 0.1, T["slabin"] + 0.4))
            xf = lerp(90, 990, e_io(prog(t, T["oil0"], T["oil1"])))
            bx = max(470, xf + 100) if xf > 91 else 470
            exit_a = 1 - prog(bx, 960, 1060)
            rg = e_out(prog(t, T["needs"] - 0.2, T["needs"] + 0.9))
            rust_patch(c, 470, ytop, 130, rg)
            bead(c, bx, ytop, 190 * kb, 92 * kb, min(1.0, kb * 1.5) * exit_a)
            oil_film(c, 90, xf, ytop, t)
        else:
            slab(c, 90, 990, ytop)
            xf = lerp(90, 990, e_io(prog(t, T["spreads"], T["spreads"] + 2.6)))
            kc = e_back(prog(t, s("reveal") - 0.1, s("reveal") + 0.4))
            spray_can(c, 150, 700, 0.62 * kc, min(1.0, kc * 1.5), flip=True)
            nz = can_nozzle(150, 700, 0.62, flip=True)
            mist(c, nz[0], nz[1], 58, 520, 30, t, prog(t, T["thin"] - 0.2, T["thin"] + 0.3) * (1 - prog(t, T["pushes"] + 1.2, T["pushes"] + 1.8)),
                 n=34, seed=5)
            for i, x in enumerate((330, 570, 810)):
                kb = e_back(prog(t, s("reveal") + 0.1 * i, s("reveal") + 0.5 + 0.1 * i))
                bx = max(x, xf + 80) if xf > 91 else x
                exit_a = 1 - prog(bx, 960, 1060)
                bead(c, bx, ytop, 140 * kb, 70 * kb, min(1.0, kb * 1.5) * exit_a)
            oil_film(c, 90, xf, ytop, t)
        c.restore()
        self.foot(c)

    def ui_plate(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("planesc", s("fix1") + 0.1, CYAN, 42), ("needc", T["needs"], WARN, 50), ("chasec", T["oil0"], GOLD, 44),
                      ("norust", T["stops"], GOOD, 52)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, GOLD, 40), ("rv2", T["disp"], CYAN, 50), ("rv3", T["fort2"], PINK, 50)], s("stat") - 0.1)
            ax, ay = self.sc(tw, 300, 988)
            self.lab(ax, ay, ax + 60, ay + 150, "oill", T["spreads"] + 0.4, T["disp"], accent=OILC, size=32)
            bx, by = self.sc(tw, 900, 960)
            self.lab(bx, by, bx - 80, by - 190, "waterl", T["pushes"] + 0.6, T["disp"], accent=WATERC, size=32)
            self.badge("check", T["fort2"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: tries (break2, fix2)
    def draw_tries(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break2":
            cols = ["#FBBF24", "#7DD3FC", "#F9A8D4", "#86EFAC", "#C4B5FD"]
            for i, x in enumerate((190, 365, 540, 715, 890)):
                kv = e_back(prog(t, s("break2") + 0.05 + 0.1 * i, s("break2") + 0.5 + 0.1 * i))
                vial(c, x, 1010, kv, cols[i], min(1.0, kv * 1.5), fill=0.5 + 0.08 * (i % 3))
                tx = T["mix"] + 0.45 * i
                xmark(c, x, 880, e_back(prog(t, tx, tx + 0.35)), size=26, lw=11)
            c.drawLine(120, 1032, 960, 1032, P("#94A3B8", 0.7, stroke=8))
        else:
            n_now = 1 + int(39 * clamp(prog(t, T["count0"], T["fortieth"] - 0.1)))
            done = t >= T["fortieth"]
            if done:
                n_now = 40
            for idx in range(40):
                col_, row_ = idx % 8, idx // 8
                x0, y0 = 140 + 100 * col_, 700 + 84 * row_
                kc = e_back(prog(t, s("fix2") + 0.02 * idx, s("fix2") + 0.3 + 0.02 * idx))
                if kc <= 0.01:
                    continue
                num = idx + 1
                c.save()
                c.translate(x0 + 44, y0 + 34)
                c.scale(kc, kc)
                tried = num < n_now
                cur = num == n_now and not done
                win = num == 40 and done
                fillc = "#14532D" if win else ("#3B1520" if tried else "#1E293B")
                c.drawRRect(rr(-44, -34, 88, 68, 12), P(fillc, 0.92))
                c.drawRRect(rr(-44, -34, 88, 68, 12), P(GOOD if win else (HILITE if cur else "#FFFFFF"), 0.9 if (win or cur) else 0.18, stroke=3))
                if win:
                    add_glow(c, 0, 0, 90, GOOD, 0.6 * (0.7 + 0.3 * math.sin(t * 6)))
                    check_mark(c, 0, 0, 1.0, 1.0, size=20, lw=10)
                else:
                    text(c, str(num), 0, 11, 30, "#CBD5E1" if not tried else "#7C8499", "Poppins-Bold")
                    if tried:
                        c.drawLine(-18, -14, 18, 14, P(WARN, 0.85, stroke=6))
                        c.drawLine(-18, 14, 18, -14, P(WARN, 0.85, stroke=6))
                c.restore()
            self.say(c, "tryl", 540, 590, 36, "#94A3B8", a=prog(t, s("fix2") + 0.1, s("fix2") + 0.4))
            text(c, str(n_now), 540, 676, 84, GOOD if done else HILITE, "Poppins-Black", a=prog(t, s("fix2") + 0.1, s("fix2") + 0.4),
                 stroke_color="#0B0B0B", stroke_w=10)
        c.restore()
        self.foot(c)

    def ui_tries(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("mixc", s("break2") + 0.1, CYAN, 44), ("hardc", T["hard"], WARN, 50)], s("fix2") - 0.1)
            self.badge("alert", T["hard"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["hard"], 1.0)
        else:
            self.seq([("keepc", s("fix2") + 0.1, CYAN, 50), ("worked", T["fortieth"], GOOD, 50)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: tin (break3, fix3)
    def draw_tin(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        gy = 1120
        c.drawRect(R(60, gy, 960, 12), P("#1E2A4A", 0.9))
        if ph == "break3":
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.45))
            kd = prog(t, T["tin"], T["tin"] + 1.4)
            tin(c, 400, gy, 1.45 * k, min(1.0, k * 1.5))
            bx, by = 640 - 40 * math.sin(t * 2.2) * kd, 700 + 18 * math.sin(t * 2.2) * kd
            brush(c, bx, by, 22, 1.5 * k, min(1.0, k * 1.5))
            pud = e_out(kd)
            c.drawOval(R(700 - 170 * pud, gy - 18, 340 * pud, 30), P("#B45309", 0.85))
            c.drawOval(R(700 - 90 * pud, gy - 14, 120 * pud, 9), P("#FDE68A", 0.35))
            for j in range(3):
                u = (t * 0.9 + j / 3) % 1.0
                if kd > 0.1:
                    yy = by + 10 + u * (gy - by - 10)
                    c.drawCircle(bx + 4, yy, 11 * (1 - 0.3 * u), P("#B45309", 0.9 * kd))
        else:
            ka = prog(t, T["sprayc"] - 0.4, T["sprayc"] + 0.2)
            kt = 1 - e_in(ka)
            if kt > 0.01:
                tin(c, lerp(130, 400, kt), gy, 1.45 * kt, kt)
            kc = e_back(prog(t, T["sprayc"] - 0.1, T["sprayc"] + 0.5))
            ks = e_io(prog(t, T["shelves"] - 0.6, T["shelves"] + 0.4))
            shelf(c, 90, 990, 1130 + 0, a=ks)
            if ks < 0.99:
                cx_ = lerp(540, 250, ks)
                sc_ = lerp(1.35, 0.8, ks)
                spray_can(c, cx_, lerp(gy - 10, 1130, ks), sc_ * kc, min(1.0, kc * 1.5), flip=True)
                nz = can_nozzle(cx_, gy - 10, sc_, flip=True)
                mist(c, nz[0], nz[1], -25, 300, 60, t, kc * (1 - ks) * prog(t, T["sprayc"], T["sprayc"] + 0.3))
            if ks > 0.01:
                for i, x in enumerate((250, 420, 590, 760)):
                    kk = e_back(prog(t, T["shelves"] - 0.5 + 0.12 * i, T["shelves"] - 0.1 + 0.12 * i))
                    spray_can(c, x, 1130, 0.8 * kk, min(1.0, kk * 1.5), flip=True)
                if not self.rtl:
                    ksn = e_back(prog(t, T["shelves"] - 0.1, T["shelves"] + 0.4))
                    if ksn > 0.01:
                        c.save()
                        c.translate(800, 700)
                        c.scale(ksn, ksn)
                        c.drawLine(-90, -80, -70, -10, P("#94A3B8", 0.9, stroke=5))
                        c.drawLine(90, -80, 70, -10, P("#94A3B8", 0.9, stroke=5))
                        c.drawRRect(rr(-150, -10, 300, 150, 18), lin_paint(0, -10, 0, 140, ["#FDE68A", "#F59E0B"], None, 1.0))
                        c.drawRRect(rr(-150, -10, 300, 150, 18), P("#7C4A03", 0.9, stroke=4))
                        text(c, "1958", 0, 98, 84, "#3B2208", "Poppins-Black")
                        c.restore()
        c.restore()
        self.foot(c)

    def ui_tin(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("tinc", s("break3") + 0.1, CYAN, 50), ("awkc", T["awk"], WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["awk"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["awk"], 1.0)
        else:
            self.seq([("spraycan", s("fix3") + 0.1, CYAN, 44), ("shelfc", T["shelves"], GOLD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: safe (break4, fix4)
    def draw_safe(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break4":
            k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.45))
            cx, cy = 540, 880
            kp = e_io(prog(t, T["recipe"] - 0.2, T["recipe"] + 0.5)) * (1 - e_io(prog(t, T["secret"] - 0.1, T["secret"] + 0.5)))
            if kp > 0.01:
                py = cy - 170 - 150 * kp
                c.save()
                c.translate(cx, py)
                c.rotate(-5)
                c.drawRRect(rr(-110, -90, 220, 220, 10), P("#FEF3C7", 0.95))
                for i in range(5):
                    c.drawRRect(rr(-84, -62 + i * 34, 168 - (i % 2) * 40, 12, 6), P("#92400E", 0.55))
                c.restore()
            c.save()
            c.translate(cx, cy)
            c.scale(k, k)
            c.drawOval(R(-250, 170, 500, 40), P("#000000", 0.35, blur=10))
            vrect(c, -200, -170, 400, 340, ["#5B6B8C", "#3B4660", "#2A3350"], [0.0, 0.4, 1.0], r=30)
            c.drawRRect(rr(-200, -170, 400, 340, 30), P("#CBD5E1", 0.6, stroke=5))
            c.drawRRect(rr(-166, -136, 332, 272, 20), P("#0B1030", 0.35, stroke=4))
            c.drawCircle(0, -10, 78, P("#1E293B", 1.0))
            c.drawCircle(0, -10, 78, P("#CBD5E1", 0.9, stroke=6))
            for i in range(12):
                an = math.radians(i * 30 + t * 20 * (1 - prog(t, T["secret"], T["secret"] + 0.6)))
                c.drawLine(math.cos(an) * 56, -10 + math.sin(an) * 56, math.cos(an) * 70, -10 + math.sin(an) * 70, P("#E2E8F0", 0.9, stroke=4))
            c.drawRRect(rr(-8, -40, 16, 60, 8), P("#F59E0B", 1.0))
            c.restore()
            kl = e_back(prog(t, T["secret"] - 0.1, T["secret"] + 0.5))
            padlock(c, cx + 150, cy + 130, 1.5 * kl, min(1.0, kl * 1.5), shut=clamp(prog(t, T["secret"], T["secret"] + 0.3)))
            kq = prog(t, T["nobody"] - 0.2, T["nobody"] + 0.4)
            if kq > 0.01:
                for i, (dx, dy) in enumerate(((-300, -60), (310, -110), (-260, 210), (300, 190))):
                    text(c, "?", cx + dx, cy + dy + 10 * math.sin(t * 3 + i * 1.7), 110, HILITE, "Poppins-Black", a=kq * 0.9,
                         stroke_color="#0B0B0B", stroke_w=9)
        else:
            gy = 1090
            c.drawRect(R(60, gy, 960, 12), P("#1E2A4A", 0.9))
            kc = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.45))
            spray_can(c, 170, gy, 0.74 * kc, min(1.0, kc * 1.5), flip=True)
            kb = e_back(prog(t, T["lab"] - 0.2, T["lab"] + 0.4))
            if kb > 0.01:
                c.drawLine(250, 900, 330, 900, P(CYAN, 0.9 * kb, stroke=6))
                poly(c, [(330, 880), (362, 900), (330, 920)], CYAN, 0.9 * kb)
                vial(c, 470, gy, kb, "#FBBF24", min(1.0, kb * 1.5), fill=0.6, h=250, w=120)
                for i in range(5):
                    u = (t * 0.7 + i * 0.21) % 1.0
                    c.drawCircle(470 + 22 * math.sin(i * 2.2 + t * 2), gy - 20 - u * 140, 6 + 3 * (1 - u), P("#FEF3C7", 0.6 * (1 - u) * kb))
            gx, gyc, gw, gh = 600, 640, 420, 270
            kcard = e_out(prog(t, T["light"] - 0.4, T["light"] + 0.1))
            if kcard > 0.01:
                glass(c, gx, gyc, gw, gh, r=22, a=kcard)
                for i, (key, tt) in enumerate((("lightl", T["light"]), ("minl", T["mineral"]))):
                    kr = e_back(prog(t, tt - 0.05, tt + 0.35))
                    yy = gyc + 76 + i * 118
                    drop_icon(c, gx + 62, yy, 0.62 * kr, min(1.0, kr * 1.5))
                    if kr > 0.02:
                        self.say(c, key, gx + 118 if not self.rtl else gx + gw - 118, yy + 14, 38, "#F8FAFC",
                                 align="left" if not self.rtl else "right", a=kr)
            kbb = e_back(prog(t, T["baby"] - 0.4, T["baby"] + 0.3))
            baby_bottle(c, 810, gy, 0.72 * kbb, min(1.0, kbb * 1.5))
            if kbb > 0.3:
                self.say(c, "babyl", 810, gy + 56, 30, "#FBCFE8", a=clamp(kbb))
                dl = P("#F9A8D4", 0.8 * clamp(kbb), stroke=5)
                dl.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                c.drawLine(gx + gw / 2 + 60, gyc + gh + 4, 810, gy - 250 * 0.72 - 40, dl)
        c.restore()
        self.foot(c)

    def ui_safe(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("recipec", s("break4") + 0.1, GOLD, 46), ("nobodyc", T["nobody"], WARN, 40)], s("fix4") - 0.1)
            self.badge("alert", T["nobody"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["nobody"], 1.0)
        else:
            self.seq([("labc", s("fix4") + 0.1, CYAN, 46), ("oilsc", T["light"], GOLD, 44), ("babyc", T["baby"], PINK, 50)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        for g in range(8):
            gx, gy = 150 + (g % 4) * 215, 730 + (g // 4) * 125
            u = prog(t, T["s1"] + 0.12 * g, T["s1"] + 0.12 * g + 0.5)
            n = int(round(5 * u))
            tally(c, gx, gy, n, 1.0, col="#E2E8F0" if g < 7 else GOOD)
        ks = e_io(prog(t, T["s2"] - 0.4, T["s2"] + 0.3))
        if ks > 0.01:
            shelf(c, 110, 970, 1210, a=ks)
            for i, x in enumerate((260, 430, 600, 770)):
                kk = e_back(prog(t, T["s2"] - 0.3 + 0.1 * i, T["s2"] + 0.2 + 0.1 * i))
                spray_can(c, x, 1210, 0.45 * kk, min(1.0, kk * 1.5), flip=True)
            kt = e_back(prog(t, T["s2"], T["s2"] + 0.4))
            if kt > 0.01:
                c.save()
                c.translate(540, 960)
                c.scale(kt, kt)
                c.drawRRect(rr(-130, -50, 260, 90, 16), lin_paint(0, -50, 0, 40, ["#FDE68A", "#F59E0B"], None, 1.0))
                c.drawRRect(rr(-130, -50, 260, 90, 16), P("#7C4A03", 0.9, stroke=4))
                text(c, "1958", 0, 22, 66, "#3B2208", "Poppins-Black")
                c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        c.save()
        c.translate(300, 820)
        c.rotate(-4)
        c.scale(k, k)
        c.drawRRect(rr(-190, -190, 380, 400, 14), P("#000000", 0.35, blur=12))
        c.drawRRect(rr(-190, -200, 380, 400, 14), P("#F8FAFC", 1.0))
        for i in range(4):
            c.drawRRect(rr(-150, -100 + i * 52, 300 - (i % 2) * 70, 16, 8), P("#94A3B8", 0.7))
        self.say(c, "plan", 0, -140, 44, "#1E293B")
        kf = e_back(prog(t, T["fails"] - 0.1, T["fails"] + 0.35))
        if kf > 0.01:
            c.save()
            c.translate(20, 60)
            c.rotate(-14)
            c.scale(kf, kf)
            c.drawRRect(rr(-150, -50, 300, 100, 14), P(WARN, 0.18))
            c.drawRRect(rr(-150, -50, 300, 100, 14), P(WARN, 0.95, stroke=9))
            self.say(c, "failed", 0, 18, 56, WARN)
            c.restore()
        c.restore()
        kcan = e_back(prog(t, T["remember"] - 0.1, T["remember"] + 0.45))
        spray_can(c, 800, 1060, 0.95 * kcan, min(1.0, kcan * 1.5), flip=True)
        kn = e_back(prog(t, T["forty2"] - 0.15, T["forty2"] + 0.4))
        if kn > 0.01:
            add_glow(c, 800, 620, 200 * kn, GOLD, 0.35)
            text(c, "40", 800, 660 * 1.0, 170 * kn, GOLD, "Poppins-Black", a=min(1.0, kn * 1.5), stroke_color="#0B0B0B", stroke_w=14)
            self.say(c, "triesl", 800, 730, 40, "#F8FAFC", a=clamp(kn))
            check_mark(c, 950, 540, kn, 1.0, size=26, lw=12)
            star4(c, 640, 560, 0.9 * kn, 0.9)
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 52), ("tag2", T["remember"], CYAN, 46)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["spray"], sfx.hiss(0.7, 5), -14),
              (T["rocket"], sfx.riser(0.7, 6), -12), (T["rocket"] + 0.2, sfx.sparkle(0.9, 10, 7), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["water1"], sfx.pop(25), -6), (T["steel"], sfx.pop(26), -6),
               (T["rust"], sfx.creak(0.8, 27), -14), (T["how"], sfx.womp(), -10), (T["how"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["planes"], sfx.pop(31), -6), (T["rockets"], sfx.pop(32), -6),
               (T["needs"], sfx.pop(33), -6), (T["oil0"], sfx.whoosh(0.8, False, 34), -10), (T["oil1"] - 0.3, sfx.sparkle(0.8, 8, 35), -10),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 37), -6)]
        ev += [(T["mix"] + 0.45 * i, sfx.snap(40 + i), -8) for i in range(5)]
        ev += [(T["hard"], sfx.womp(), -10), (T["hard"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6)]
        ev += [(T["count0"] + 0.25 * i, sfx.tick(), -16) for i in range(int((T["fortieth"] - T["count0"]) / 0.25))]
        ev += [(T["fortieth"], sfx.pop(46), -2), (T["fortieth"] + 0.05, sfx.thunk(47), -10), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["tin"], sfx.thunk(51), -8), (T["tin"] + 0.6, sfx.hiss(0.6, 52), -16),
               (T["awk"], sfx.womp(), -10), (T["awk"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["sprayc"], sfx.hiss(0.8, 55), -10), (T["sprayc"] + 0.1, sfx.pop(56), -5),
               (T["shelves"], sfx.sparkle(0.8, 8, 57), -10), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["recipe"], sfx.pop(61), -6), (T["secret"], sfx.lock_click(62), -4),
               (T["nobody"], sfx.womp(), -10), (T["nobody"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["lab"], sfx.pop(65), -6), (T["light"], sfx.pop(66), -6),
               (T["mineral"], sfx.pop(67), -6), (T["baby"], sfx.sparkle(0.8, 8, 68), -9), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["cotton"], sfx.sparkle(0.8, 8, 94), -9)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["thin"], sfx.hiss(0.9, 96), -12),
               (T["spreads"], sfx.whoosh(0.8, False, 97), -10), (T["disp"], sfx.pop(98), -5), (T["fort2"], sfx.pop(99), -5),
               (T["fort2"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3)]
        ev += [(T["s1"] + 0.12 * g, sfx.tick(), -12) for g in range(8)]
        ev += [(T["s2"], sfx.pop(201), -3), (T["s2"] + 0.1, sfx.sparkle(0.8, 8, 202), -10)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["fails"], sfx.thunk(105), -6), (T["remember"], sfx.pop(106), -6),
               (T["forty2"], sfx.pop(107), -1), (T["forty2"] + 0.05, sfx.sparkle(0.9, 12, 108), -8), (T["forty2"] + 0.2, sfx.ding(), -8)]
        return ev


NAME = "rustspray"
EPISODE = RustSpray
