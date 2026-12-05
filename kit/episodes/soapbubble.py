"""Episode 156 - soap bubble (the skin is a thin sheet of water between two layers of soap; plain water cannot hold a bubble; where
the skin stretches the soap spreads back out, so it does not tear at once; the skin pulls inward trying to be small and a ball has
the least skin for the air inside, so every bubble is round; water slides down the skin and dries, so the top gets thinner and the
bubble lasts only seconds; sugar or glycerin, a sticky liquid, slows the draining; the colours are light bouncing off the front and
the back of the skin and the two bounces blend; three layers - soap, water, soap; just before it pops the top turns black - the
researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up bubble, wand, glass, bottle and hand, no brand, no faces.

Sets: bub (hook: the colour-swirled bubble; break1: soap and water are clear, so where do the colours come from?; cta; closer),
skin (fix1: a layer cross-section: soap, water, soap; plain water cannot hold a bubble; reveal: light bounces off the front and the
back of the skin and the two bounces blend), stretch (break2: a bubble inflates, the thin skin should tear; fix2: a strip of skin is
stretched and the soap spreads back into the thin spot), round (break3: a square wand, a round bubble; fix3: a wobbly bubble pulls
in to a ball), drain (break4: water slides down the skin, the top thins; fix4: sugar and glycerin slow it), stat (three layers, the
top turns black), pop (tag: a finger reaches and the bubble pops).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import finger, drop_icon, xmark, alert_tri  # noqa: F401  (a hand, a water drop, a cross, a warning sign)

SOAPC, WATERC, AMBER, CYAN, GOLD, GREEN = "#F9A8D4", "#7DD3FC", "#F59E0B", "#7DD3FC", "#FBBF24", "#34D399"
IRIS = ["#FF7AC8", "#7DD3FC", "#FDE68A", "#86EFAC", "#C4B5FD", "#FDBA74"]


# ---------------------------------------------------------------------------------------------- the bubble
def bubble_path(x, y, rad, wob=0.0, t=0.0):
    p = skia.Path()
    if wob <= 0.01:
        p.addCircle(x, y, rad)
        return p
    for i in range(48):
        th = i * 2 * math.pi / 48
        r = rad * (1 + wob * (0.16 * math.sin(3 * th + t * 3.0) + 0.10 * math.sin(5 * th - t * 4.0) + 0.08 * math.cos(2 * th + t * 2.0)))
        p.moveTo(x + r * math.cos(th), y + r * math.sin(th)) if i == 0 else p.lineTo(x + r * math.cos(th), y + r * math.sin(th))
    p.close()
    return p


def bubble(c, x, y, rad, t, a=1.0, thin=0.0, black=0.0, wob=0.0, drain=0.0, glow=0.0):
    """An iridescent soap bubble.  thin 0..1: the colours fade at the top; black: the top turns black; drain: water gathers at the bottom."""
    if a <= 0.01 or rad < 3:
        return
    path = bubble_path(x, y, rad, wob, t)
    if glow > 0.02:
        add_glow(c, x, y, rad * 1.35, "#BFE9FF", 0.3 * glow * a)
    c.drawPath(path, P("#BFD9FF", 0.10 * a))
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    for i, col in enumerate(IRIS):
        ang = t * (0.35 + 0.12 * i) * (1 if i % 2 else -1) + i * 1.05
        rr_ = rad * (0.62 + 0.28 * math.sin(t * 0.7 + i * 1.7))
        bx, by = x + math.cos(ang) * rr_, y + math.sin(ang) * rr_
        top = clamp((y - by) / rad * 0.9 + 0.5)
        add_glow(c, bx, by, rad * 0.5, col, a * (0.5 - 0.45 * thin * top))
    ring = skia.Paint(AntiAlias=True)
    ring.setShader(skia.GradientShader.MakeSweep(x, y, [C(col, 0.5 * a * (1 - 0.5 * thin)) for col in IRIS + [IRIS[0]]], None))
    ring.setStyle(skia.Paint.kStroke_Style)
    ring.setStrokeWidth(rad * 0.45)
    c.save()
    c.translate(x, y)
    c.rotate(t * 22)
    c.translate(-x, -y)
    c.drawCircle(x, y, rad * 0.92, ring)
    c.restore()
    if drain > 0.02:
        c.drawRect(R(x - rad, y + rad * 0.3, 2 * rad, rad * 0.8), lin_paint(0, y + rad * 0.3, 0, y + rad, [(WATERC, 0.0), (WATERC, 0.45 * drain)], None, a))
    if black > 0.01:
        hgt = rad * (0.06 + 0.62 * black)
        c.drawRect(R(x - rad, y - rad, 2 * rad, hgt), P("#05070F", 0.93 * a))
        c.drawLine(x - rad, y - rad + hgt, x + rad, y - rad + hgt, P("#F5EEFF", 0.5 * a, stroke=3))
    c.restore()
    c.drawPath(path, P("#BFD9FF", 0.22 * a, stroke=11))
    c.drawPath(path, P("#FFFFFF", 0.6 * a, stroke=4))
    hl = skia.Path()
    hl.addArc(R(x - rad * 0.86, y - rad * 0.86, rad * 1.72, rad * 1.72), 200, 55)
    c.drawPath(hl, P("#FFFFFF", 0.8 * a, stroke=10))
    hl2 = skia.Path()
    hl2.addArc(R(x - rad * 0.86, y - rad * 0.86, rad * 1.72, rad * 1.72), 20, 40)
    c.drawPath(hl2, P("#FFC2E8", 0.5 * a, stroke=8))
    c.drawRRect(rr(x - rad * 0.58, y - rad * 0.6, rad * 0.3, rad * 0.14, 7), P("#FFFFFF", 0.35 * a))


def mini_bubbles(c, t, a=1.0, seed=0):
    """A few small bubbles drifting up behind the big one."""
    for i in range(5):
        u = (t * 0.07 + i * 0.2 + seed) % 1.0
        x = 120 + ((i * 211) % 840) + 22 * math.sin(t * 0.9 + i * 2.0)
        y = 1260 - u * 900
        bubble(c, x, y, 20 + 9 * (i % 3), t + i, a * 0.8 * math.sin(u * math.pi) ** 0.5)


def pop_burst(c, x, y, rad, k, a=1.0):
    """The bubble pops: drops fly out and a ring spreads (k 0..1)."""
    if k <= 0.01 or k >= 1.0:
        return
    for i in range(22):
        an = i * 2 * math.pi / 22 + 0.3 * math.sin(i * 3.1)
        d = rad * (0.95 + 0.8 * e_out(k)) * (0.78 + 0.22 * (i % 3))
        c.drawCircle(x + math.cos(an) * d, y + math.sin(an) * d, 8 * (1 - k) + 2, P(IRIS[i % 6], 0.95 * (1 - k) * a))
    c.drawCircle(x, y, rad * (1.0 + 0.6 * e_out(k)), P("#FFFFFF", 0.7 * (1 - k) * a, stroke=6 * (1 - k) + 1))


def wand(c, x, y, s=1.0, a=1.0, square=False, film=0.0):
    """A bubble wand: a handle and a loop (round or square) with a soap film in it."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-14, 100, 28, 340, 12), lin_paint(-14, 0, 14, 0, ["#8EA0C8", "#E5EBFA", "#8EA0C8"], [0.0, 0.5, 1.0], a))
    if square:
        c.drawRRect(rr(-110, -110, 220, 220, 16), P("#BFD9FF", 0.16 * film * a))
        c.drawRRect(rr(-110, -110, 220, 220, 16), P("#CBD5F5", a, stroke=14))
    else:
        c.drawCircle(0, 0, 110, P("#BFD9FF", 0.16 * film * a))
        c.drawCircle(0, 0, 110, P("#CBD5F5", a, stroke=14))
    c.restore()


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=9):
    """A line with an arrow head at (x1, y1)."""
    if a <= 0.02:
        return
    c.drawLine(x0, y0, x1, y1, P("#000000", 0.3 * a, stroke=w + 5))
    c.drawLine(x0, y0, x1, y1, P(col, a, stroke=w))
    an = math.atan2(y1 - y0, x1 - x0)
    pts = [(x1 + math.cos(an) * 22, y1 + math.sin(an) * 22), (x1 + math.cos(an + 2.5) * 26, y1 + math.sin(an + 2.5) * 26),
           (x1 + math.cos(an - 2.5) * 26, y1 + math.sin(an - 2.5) * 26)]
    poly(c, pts, col, a)


def stopwatch(c, x, y, r, tv, a=1.0):
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, P("#0F1B3D", a))
    c.drawCircle(x, y, r, P("#C7D2FE", 0.9 * a, stroke=6))
    c.drawRRect(rr(x - 14, y - r - 20, 28, 18, 6), P("#C7D2FE", a))
    for i in range(12):
        an = math.radians(i * 30)
        c.drawLine(x + math.cos(an) * r * 0.82, y + math.sin(an) * r * 0.82, x + math.cos(an) * r * 0.94, y + math.sin(an) * r * 0.94,
                   P("#C7D2FE", 0.8 * a, stroke=3))
    an = math.radians(-90 + 360 * (tv % 1.0))
    c.drawLine(x, y, x + math.cos(an) * r * 0.7, y + math.sin(an) * r * 0.7, P(WARN, a, stroke=6))
    c.drawCircle(x, y, 7, P("#FFFFFF", a))


def sugar_icon(c, x, y, s=1.0, a=1.0):
    for dx, dy, an in ((-30, 14, -12), (14, 10, 10), (-6, -28, 4)):
        c.save()
        c.translate(x + dx * s, y + dy * s)
        c.rotate(an)
        c.drawRRect(rr(-22 * s, -22 * s, 44 * s, 44 * s, 7 * s), lin_paint(-22 * s, -22 * s, 22 * s, 22 * s, ["#FFFFFF", "#D5DEF0"], None, a))
        c.drawRRect(rr(-22 * s, -22 * s, 44 * s, 44 * s, 7 * s), P("#94A3B8", 0.8 * a, stroke=2.5))
        c.restore()


def amber_drop(c, x, y, s=1.0, a=1.0, t=0.0):
    """A sticky golden drop with a stretching string."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(0, -58, 0, -22 + 6 * math.sin(t * 2), P("#F59E0B", 0.8 * a, stroke=8))
    p = skia.Path()
    p.moveTo(0, -40)
    p.cubicTo(28, -6, 36, 12, 36, 26)
    p.cubicTo(36, 48, 20, 58, 0, 58)
    p.cubicTo(-20, 58, -36, 48, -36, 26)
    p.cubicTo(-36, 12, -28, -6, 0, -40)
    c.drawPath(p, rad_paint(-8, 8, 64, ["#FFF3C4", "#F59E0B", "#B45309"], [0.0, 0.5, 1.0], a))
    c.drawPath(p, P("#FFFFFF", 0.7 * a, stroke=3))
    c.restore()


def bottle(c, x, y, s=1.0, a=1.0, col=SOAPC):
    """A clear soap bottle with a pump."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-60, -60, 120, 190, 28), P(col, 0.20 * a))
    c.drawRRect(rr(-60, -60, 120, 190, 28), P("#DDF2FF", 0.85 * a, stroke=5))
    c.drawRRect(rr(-52, 10, 104, 112, 22), P(col, 0.28 * a))
    c.drawRRect(rr(-12, -92, 24, 36, 6), P("#C7D2FE", a))
    c.drawRRect(rr(-12, -108, 70, 18, 8), P("#C7D2FE", a))
    c.restore()


def tumbler(c, x, y, s=1.0, a=1.0):
    """A clear glass of water."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    g = skia.Path()
    g.moveTo(-62, -70)
    g.lineTo(62, -70)
    g.lineTo(48, 130)
    g.lineTo(-48, 130)
    g.close()
    c.drawPath(g, P("#BFE6FF", 0.10 * a))
    w = skia.Path()
    w.moveTo(-58, -6)
    w.lineTo(58, -6)
    w.lineTo(48, 130)
    w.lineTo(-48, 130)
    w.close()
    c.drawPath(w, P(WATERC, 0.30 * a))
    c.drawPath(g, P("#DDF2FF", 0.85 * a, stroke=5))
    c.restore()


# ---------------------------------------------------------------------------------------------- the skin
def layers(c, x0, x1, ytop, t, kw=1.0, ks=1.0, hs=58, hw=150, a=1.0):
    """The skin in cross-section: a soap layer, a water layer, a soap layer (kw: the water grows in, ks: the soap layers slide in)."""
    w = x1 - x0
    ymid = ytop + hs + hw / 2.0
    hh = hw * kw
    if kw > 0.02:
        c.drawRRect(rr(x0, ymid - hh / 2, w, hh, 10), lin_paint(0, ymid - hh / 2, 0, ymid + hh / 2, ["#A8E6FF", "#38BDF8"], None, a * clamp(kw * 2)))
        for i in range(9):
            sx = x0 + 60 + i * (w - 120) / 8.0
            c.drawLine(sx, ymid - hh * 0.2 + 12 * math.sin(i * 1.7), sx + 70, ymid - hh * 0.2 + 12 * math.sin(i * 1.7 + 1.0),
                       P("#FFFFFF", 0.35 * a * kw, stroke=4))
    for sgn in (-1, 1):
        off = (1 - ks) * 150 * sgn
        y = (ymid - hw / 2 - hs if sgn < 0 else ymid + hw / 2) + off
        if ks <= 0.02:
            continue
        c.drawRRect(rr(x0, y, w, hs, 10), lin_paint(0, y, 0, y + hs, [SOAPC, "#F472B6"] if sgn < 0 else ["#F472B6", SOAPC], None, a * clamp(ks * 2)))
        for i in range(16):
            xi = x0 + 30 + i * (w - 60) / 15.0
            hy = y + hs - 14 if sgn < 0 else y + 14
            ty = y + 10 if sgn < 0 else y + hs - 10
            c.drawLine(xi, hy, xi + 5 * math.sin(i + t * 2), ty, P("#BE185D", 0.75 * a * ks, stroke=4))
            c.drawCircle(xi, hy, 9, P("#FFE4F1", a * ks))


def soap_strip(c, x0, x1, ymid, t, stretch, flow, a=1.0, hw=120):
    """A strip of skin pulled thin in the middle; the soap (pink heads and tails) spreads back into the thin spot as flow goes 0 -> 1."""
    cxm = (x0 + x1) / 2.0
    k = stretch * (1 - e_io(flow))

    def gap(x):
        return math.exp(-(((x - cxm) / 170.0) ** 2))

    top, bot = [], []
    for i in range(41):
        x = lerp(x0, x1, i / 40.0)
        h = hw * (1 - 0.6 * k * gap(x))
        top.append((x, ymid - h / 2))
        bot.append((x, ymid + h / 2))
    poly(c, top + bot[::-1], WATERC, 0.55 * a)
    for side in (-1, 1):
        for i in range(13):
            base = x0 + (i + 0.5) * (x1 - x0) / 13.0
            sg = 0.0 if abs(base - cxm) < 2 else (1.0 if base > cxm else -1.0)
            xi = base + sg * 64 * gap(base) * k
            h = hw * (1 - 0.6 * k * gap(xi))
            yh = ymid + side * (h / 2 + 4)
            c.drawLine(xi, yh, xi, yh + side * 38, P("#BE185D", 0.85 * a, stroke=5))
            c.drawCircle(xi, yh, 10, P(SOAPC, a))
            c.drawCircle(xi, yh, 10, P("#FFFFFF", 0.7 * a, stroke=2))
    return cxm


# ---------------------------------------------------------------------------------------------- the episode
class SoapBubble(Mix, EpisodeV2):
    BUILD_NO = 156
    LOOK = 3
    FIRST_SET = "bub"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((540,), (540,))
    STAT_KEYS = ("s1",)
    STAT_W = 640
    TITLE = {"en": "SOAP BUBBLE", "ar_sa": "فقاعة صابون"}
    EMPH = {"en": ["SOAP", "SKIN", "THIN", "SWIRLS", "COLORS", "CLEAR", "WATER", "LAYERS", "PLAIN", "TEAR", "STRETCHES", "MOVES",
                   "SPREADS", "ROUND", "NOBODY", "INWARD", "SMALL", "LEAST", "SECONDS", "DRIES", "THINNER", "SUGAR", "GLYCERIN",
                   "STICKY", "LONGER", "FOLLOW", "LIGHT", "BLEND", "THREE", "BLACK", "CONGRATS", "YOURSELF", "POPS", "REACH"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["غشاء", "الصابون", "رفيع", "وتلمع", "الألوان", "شفافين", "الموية", "طبقتين",
                                                    "وحدها", "ينقطع", "يتمدد", "ينتشر", "مدوّرة", "محد", "لجوا", "صغير", "أقل", "ثواني",
                                                    "وتنشف", "فيرق", "سكر", "جلسرين", "لزج", "أطول", "تابعنا", "الضوء", "يختلطون",
                                                    "ثلاث", "يسود", "مبروك", "بنفسك", "تنفجر", "تمد"]]}
    KEYS = {"ar_sa": {
        ("hook", "THIN"): "رفيع", ("hook", "SWIRLS"): "وتلمع", ("hook", "COLORS"): "الألوان",
        ("break1", "SOAP"): "الصابون", ("break1", "WATER"): "والموية", ("break1", "CLEAR"): "شفافين", ("break1", "WHERE"): "وين",
        ("fix1", "SKIN"): "الغشاء", ("fix1", "SHEET"): "رفيعة", ("fix1", "WATER"): "موية", ("fix1", "TWO"): "طبقتين",
        ("fix1", "LAYERS"): "طبقتين", ("fix1", "SOAP"): "صابون", ("fix1", "PLAIN"): "وحدها", ("fix1", "HOLD"): "تمسك",
        ("break2", "TEAR"): "ينقطع", ("break2", "STRETCHES"): "يتمدد", ("break2", "WHY"): "ليش",
        ("fix2", "MOVES"): "فالصابون", ("fix2", "SPREADS"): "ينتشر", ("fix2", "TEAR"): "ينقطع", ("fix2", "ONCE"): "بسرعة",
        ("break3", "WHY"): "ليش", ("break3", "ROUND"): "مدور", ("break3", "NOBODY"): "محد",
        ("fix3", "PULLS"): "يشد", ("fix3", "INWARD"): "لجوا", ("fix3", "SMALL"): "صغير", ("fix3", "BALL"): "والكرة",
        ("fix3", "LEAST"): "أقل",
        ("break4", "LASTS"): "تنفجر", ("break4", "SECONDS"): "ثواني", ("break4", "WATER"): "الموية", ("break4", "SLIDES"): "تنزل",
        ("break4", "DRIES"): "وتنشف", ("break4", "THINNER"): "فيرق",
        ("fix4", "SUGAR"): "سكر", ("fix4", "GLYCERIN"): "جلسرين", ("fix4", "STICKY"): "لزج", ("fix4", "SLOWS"): "يبطّئ",
        ("fix4", "LONGER"): "أطول",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "STUD"): "كاشف",
        ("reveal", "COLORS"): "الألوان", ("reveal", "LIGHT"): "الضوء", ("reveal", "BOUNCING"): "يرتد", ("reveal", "FRONT"): "وجه",
        ("reveal", "BACK"): "وظهره", ("reveal", "TWO"): "والاثنين", ("reveal", "BLEND"): "يختلطون",
        ("stat", "THREE"): "ثلاث", ("stat", "LAYERS"): "طبقات", ("stat", "SOAP"): "صابون", ("stat", "WATER"): "وموية",
        ("stat", "POPS"): "تنفجر", ("stat", "BLACK"): "يسود",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "POPS"): "وتنفجر", ("tag", "REACH"): "تمد", ("tag", "IT"): "لها"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: stud finder"),
                   "stat": [("3", "LAYERS IN THE SKIN")],
                   "L": {"name": "SOAP BUBBLE", "bub": "A SOAP BUBBLE", "thinc": "ITS SKIN IS SO THIN", "swirlc": "IT SWIRLS WITH COLORS",
                         "clearc": "SOAP AND WATER ARE CLEAR", "wherec": "WHERE DO THE COLORS COME FROM?", "soap": "SOAP",
                         "water": "WATER", "clear": "CLEAR", "skinc": "THE SKIN", "sheetc": "A THIN SHEET OF WATER",
                         "twoc": "BETWEEN TWO LAYERS OF SOAP", "plainc": "PLAIN WATER CANNOT HOLD A BUBBLE", "plainl": "PLAIN WATER",
                         "tearc": "A SKIN THAT THIN SHOULD TEAR", "stretchc": "THE MOMENT IT STRETCHES", "whyc": "WHY DOES IT HOLD?",
                         "movec": "THE SOAP MOVES", "spreadc": "IT SPREADS BACK OUT", "notearc": "SO IT DOES NOT TEAR AT ONCE",
                         "thinspot": "THIN SPOT", "roundc": "WHY IS EVERY BUBBLE ROUND?", "nobodyc": "NOBODY SHAPES IT",
                         "square": "NOT A SQUARE", "pullc": "THE SKIN PULLS INWARD", "smallc": "TRYING TO BE SMALL",
                         "ballc": "A BALL HAS THE LEAST SKIN", "more": "MORE SKIN", "least": "LEAST SKIN",
                         "secc": "LASTS ONLY SECONDS", "slidec": "WATER SLIDES DOWN THE SKIN", "thinnerc": "THE TOP GETS THINNER",
                         "secs": "SECONDS", "addc": "MAKERS ADD SUGAR OR GLYCERIN", "stickyc": "A STICKY LIQUID",
                         "slowc": "IT SLOWS THE DRAINING", "longerc": "BUBBLES LAST LONGER", "sugar": "SUGAR", "glycerin": "GLYCERIN",
                         "rv1": "LIGHT BOUNCES OFF THE FRONT AND BACK", "rv2": "THE TWO BOUNCES BLEND", "front": "FRONT", "back": "BACK",
                         "blackl": "JUST BEFORE IT POPS", "tag1": "AND IT POPS", "tag2": "THE MOMENT YOU REACH FOR IT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كاشف الخشب"),
                      "stat": [("3", "طبقات في الغشاء")],
                      "L": {"name": "فقاعة صابون", "bub": "فقاعة صابون", "thinc": "غشاؤها رفيع جدًا", "swirlc": "الألوان تلمع فيها",
                            "clearc": "الصابون والموية شفافين", "wherec": "من وين تجي الألوان؟", "soap": "صابون", "water": "موية",
                            "clear": "شفاف", "skinc": "الغشاء", "sheetc": "موية رفيعة", "twoc": "بين طبقتين صابون",
                            "plainc": "الموية وحدها ما تمسك فقاعة", "plainl": "موية بس", "tearc": "غشاء رفيع كذا لازم ينقطع",
                            "stretchc": "أول ما يتمدد", "whyc": "ليش ما ينقطع؟", "movec": "الصابون يتحرك", "spreadc": "ينتشر مكان التمدد",
                            "notearc": "فما ينقطع بسرعة", "thinspot": "مكان رقيق", "roundc": "ليش كل فقاعة مدوّرة؟",
                            "nobodyc": "محد يشكّلها", "square": "مو مربعة", "pullc": "الغشاء يشد نفسه لجوا", "smallc": "يبي يصير صغير",
                            "ballc": "الكرة أقل غشاء", "more": "غشاء أكثر", "least": "غشاء أقل", "secc": "تعيش ثواني بس",
                            "slidec": "الموية تنزل على الغشاء", "thinnerc": "أعلاها يرق", "secs": "ثواني",
                            "addc": "يحطون سكر أو جلسرين", "stickyc": "سائل لزج", "slowc": "يبطّئ النزول",
                            "longerc": "الفقاعة تعيش أطول", "sugar": "سكر", "glycerin": "جلسرين",
                            "rv1": "الضوء يرتد من وجه الغشاء وظهره", "rv2": "والاثنين يختلطون", "front": "الوجه", "back": "الظهر",
                            "blackl": "قبل ما تنفجر", "tag1": "وتنفجر", "tag2": "أول ما تمد يدك لها"}}}
    CAMS = {"break1": ((540, 960, 1.0), (540, 955, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "thin": ("hook", "THIN", 0.3), "swirls": ("hook", "SWIRLS", 0.6), "colors": ("hook", "COLORS", 0.9),
            "soap1": ("break1", "SOAP", 0.2), "water1": ("break1", "WATER", 0.35), "clear": ("break1", "CLEAR", 0.55),
            "where": ("break1", "WHERE", 0.75),
            "skin": ("fix1", "SKIN", 0.1), "sheet": ("fix1", "SHEET", 0.2), "waterf": ("fix1", "WATER", 0.3),
            "two": ("fix1", "TWO", 0.4), "layers": ("fix1", "LAYERS", 0.45), "soapf": ("fix1", "SOAP", 0.55),
            "plain": ("fix1", "PLAIN", 0.75), "hold": ("fix1", "HOLD", 0.92),
            "tear": ("break2", "TEAR", 0.4), "stretches": ("break2", "STRETCHES", 0.6), "why": ("break2", "WHY", 0.8),
            "moves": ("fix2", "MOVES", 0.1), "spreads": ("fix2", "SPREADS", 0.5), "tear2": ("fix2", "TEAR", 0.8),
            "once": ("fix2", "ONCE", 0.95),
            "why3": ("break3", "WHY", 0.1), "round": ("break3", "ROUND", 0.4), "nobody": ("break3", "NOBODY", 0.7),
            "pulls": ("fix3", "PULLS", 0.15), "inward": ("fix3", "INWARD", 0.3), "small": ("fix3", "SMALL", 0.5),
            "ball": ("fix3", "BALL", 0.6), "least": ("fix3", "LEAST", 0.8),
            "lasts": ("break4", "LASTS", 0.2), "seconds": ("break4", "SECONDS", 0.3), "waterd": ("break4", "WATER", 0.4),
            "slides": ("break4", "SLIDES", 0.5), "dries": ("break4", "DRIES", 0.65), "thinner": ("break4", "THINNER", 0.92),
            "sugar": ("fix4", "SUGAR", 0.2), "glyc": ("fix4", "GLYCERIN", 0.35), "sticky": ("fix4", "STICKY", 0.5),
            "slows": ("fix4", "SLOWS", 0.65), "longer": ("fix4", "LONGER", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "stud": ("cta", "STUD", 0.85),
            "colors5": ("reveal", "COLORS", 0.1), "light": ("reveal", "LIGHT", 0.25), "bounce": ("reveal", "BOUNCING", 0.35),
            "front": ("reveal", "FRONT", 0.5), "back": ("reveal", "BACK", 0.62), "two5": ("reveal", "TWO", 0.75),
            "blend": ("reveal", "BLEND", 0.92),
            "three": ("stat", "THREE", 0.1), "layers5": ("stat", "LAYERS", 0.2), "soapA": ("stat", "SOAP", 0.35),
            "waterS": ("stat", "WATER", 0.5), "pops5": ("stat", "POPS", 0.75), "black": ("stat", "BLACK", 0.92),
            "cong2": ("closer", "CONGRATS", 0.16),
            "pops": ("tag", "POPS", 0.15), "reach": ("tag", "REACH", 0.6)})
        T["soapB"] = self.w("stat", "SOAP", 0.45, 0 if self.rtl else 1)
        T["it2"] = self.w("tag", "IT", 0.95, 0 if self.rtl else 1)
        T["s1"] = max(T["three"], s("stat") + 0.4)
        T["soapA"] = max(T["soapA"], T["layers5"] + 0.4)
        T["waterS"] = max(T["waterS"], T["soapA"] + 0.5)
        T["soapB"] = max(T["soapB"], T["waterS"] + 0.5)
        T["black"] = max(T["black"], T["pops5"] + 0.4)
        T["swirls"] = max(T["swirls"], T["thin"] + 0.9)
        T["where"] = max(T["where"], T["clear"] + 0.9)
        T["water1"] = max(T["water1"], T["soap1"] + 0.5)
        T["sheet"] = max(T["sheet"], s("fix1") + 0.9)
        T["waterf"] = max(T["waterf"], T["sheet"] + 0.3)
        T["layers"] = max(T["layers"], T["waterf"] + 0.7)
        T["soapf"] = max(T["soapf"], T["layers"] + 0.3)
        T["plain"] = max(T["plain"], T["soapf"] + 0.8)
        T["hold"] = max(T["hold"], T["plain"] + 0.9)
        T["fix1end"] = min(T["hold"] + 1.0, s("break2") - 0.5)
        T["stretches"] = max(T["stretches"], T["tear"] + 0.8)
        T["why"] = max(T["why"], T["stretches"] + 0.8)
        T["spreads"] = max(T["spreads"], s("fix2") + 1.2)
        T["tear2"] = max(T["tear2"], T["spreads"] + 0.8)
        T["once"] = max(T["once"], T["tear2"] + 0.5)
        T["fix2end"] = min(T["once"] + 1.0, s("break3") - 0.5)
        T["round"] = max(T["round"], s("break3") + 0.9)
        T["nobody"] = max(T["nobody"], T["round"] + 0.9)
        T["inward"] = max(T["inward"], T["pulls"] + 0.4)
        T["small"] = max(T["small"], T["inward"] + 0.5)
        T["ball"] = max(T["ball"], T["small"] + 0.6)
        T["least"] = max(T["least"], T["ball"] + 0.7)
        T["fix3end"] = min(T["least"] + 1.0, s("break4") - 0.5)
        T["seconds"] = max(T["seconds"], s("break4") + 0.8)
        T["slides"] = max(T["slides"], T["seconds"] + 0.7)
        T["dries"] = max(T["dries"], T["slides"] + 0.6)
        T["thinner"] = max(T["thinner"], T["dries"] + 0.7)
        T["glyc"] = max(T["glyc"], T["sugar"] + 0.7)
        T["sticky"] = max(T["sticky"], T["glyc"] + 0.4)
        T["slows"] = max(T["slows"], T["sticky"] + 0.8)
        T["longer"] = max(T["longer"], T["slows"] + 0.8)
        T["fix4end"] = min(T["longer"] + 0.9, e("fix4") - 0.2)
        T["front"] = max(T["front"], T["bounce"] + 0.4)
        T["back"] = max(T["back"], T["front"] + 0.7)
        T["blend"] = max(T["blend"], T["back"] + 0.9)
        T["reach"] = max(T["reach"], s("tag") + 0.9)
        T["it2"] = max(T["it2"], T["reach"] + 0.8)
        for lab, ph, d in (("break1", "bub", 1), ("fix1", "skin", -1), ("break2", "stretch", 1), ("break3", "round", -1),
                           ("break4", "drain", 1), ("cta", "bub", -1), ("reveal", "skin", 1), ("stat", "stat", -1),
                           ("closer", "bub", 1), ("tag", "pop", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["where"], T["fix1end"]), (T["why"], T["fix2end"]), (T["nobody"], T["fix3end"]), (T["thinner"], T["fix4end"])]
        self.shakes = [(T["where"] - 0.1, 0.3, 5), (T["hold"], 0.3, 4), (T["why"] - 0.1, 0.3, 5), (T["spreads"], 0.3, 4),
                       (T["nobody"] - 0.1, 0.3, 5), (T["least"], 0.3, 4), (T["thinner"] - 0.1, 0.3, 5), (T["longer"], 0.3, 4),
                       (T["blend"], 0.3, 4), (T["s1"], 0.25, 4), (T["it2"], 0.3, 6), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: bub (hook, break1, cta, closer)
    def draw_bub(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break1":
            k1 = e_io(prog(t, s("break1") - 0.1, s("break1") + 0.6))
            bx, by, br = 540, lerp(800, 640, k1), lerp(250, 170, k1)
            bubble(c, bx, by, br, t, 1.0, glow=0.6)
            self.q(c, t, T["where"], 215, 620, 150)
            ks, kw = e_back(prog(t, T["soap1"] - 0.1, T["soap1"] + 0.35)), e_back(prog(t, T["water1"] - 0.1, T["water1"] + 0.35))
            for x_, k_, key in (((810, ks, "soap"), (270, kw, "water")) if self.rtl else ((270, ks, "soap"), (810, kw, "water"))):
                if k_ <= 0.01:
                    continue
                c.save()
                c.translate(x_, 1010)
                c.scale(k_, k_)
                if key == "soap":
                    bottle(c, 0, -10, 1.0)
                else:
                    tumbler(c, 0, -10, 1.0)
                c.restore()
                cl = prog(t, T["clear"], T["clear"] + 0.4)
                self.say(c, key, x_, 1180, 38, "#F8FAFC", a=k_)
                if cl > 0.02:
                    self.say(c, "clear", x_, 1225, 30, "#7DD3FC", a=cl)
        else:
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
            fl = 8 * math.sin(t * 1.1)
            mini_bubbles(c, t, 1.0 if ph != "hook" else prog(t, s("hook") + 0.5, s("hook") + 1.0))
            bubble(c, 540, 800 + fl, 250 * k, t, min(1.0, k * 1.5), glow=0.7)
            if ph == "closer":
                for dx, dy, ss, ph_ in ((-330, -230, 1.0, 0.0), (330, -250, 0.8, 1.7), (-300, 250, 0.7, 3.1)):
                    star4(c, 540 + dx, 800 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_bub(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("bub", s("hook") + 0.1, CYAN, 50), ("thinc", T["thin"], GOLD, 50), ("swirlc", T["swirls"], "#F472B6", 50)],
                     s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("clearc", s("break1") + 0.1, CYAN, 46), ("wherec", T["where"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["where"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["where"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: skin (fix1, reveal)
    def draw_skin(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        x0, x1, ytop = 90, 990, 640
        if ph == "fix1":
            zb = e_io(prog(t, T["sheet"] - 0.75, T["sheet"] + 0.05))
            if zb < 0.99:
                kb_ = e_back(prog(t, s("fix1") - 0.12, s("fix1") + 0.35))
                bubble(c, 540, 800, 200 * kb_, t, (1 - zb) * min(1.0, kb_ * 1.5), thin=0.3, glow=0.5)
                zr = skia.Path()
                zr.addCircle(540 + 200 * 0.72, 800 - 200 * 0.72, 48 * (1 + 0.5 * zb) * kb_)
                dz = P(GOLD, 0.95 * (1 - zb), stroke=6)
                dz.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
                c.drawPath(zr, dz)
            kw = e_out(prog(t, T["sheet"] - 0.4, T["sheet"] + 0.5))
            ks = e_out(prog(t, T["layers"] - 0.2, T["soapf"] + 0.5))
            layers(c, x0, x1, ytop, t, kw=kw, ks=ks)
            ymid = ytop + 58 + 75
            self.say(c, "water", 540, ymid + 14, 46, "#06324F", a=prog(t, T["waterf"] - 0.05, T["waterf"] + 0.25))
            for yy in (ytop + 40, ytop + 58 + 150 + 40):
                self.say(c, "soap", 540, yy, 32, "#4A0E2B", a=ks)
            kp = e_back(prog(t, T["plain"] - 0.1, T["plain"] + 0.4)) * (1 - prog(t, T["hold"] + 0.15, T["hold"] + 0.4))
            if kp > 0.01:
                bd = skia.Path()
                bd.addCircle(540, 1085, 95 * kp)
                c.drawPath(bd, P(WATERC, 0.22))
                dp = P(WATERC, 0.9, stroke=6)
                dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                c.drawPath(bd, dp)
                self.say(c, "plainl", 540, 1085 + 150, 34, "#BFE9FF", a=kp)
            pop_burst(c, 540, 1085, 95, prog(t, T["hold"] + 0.1, T["hold"] + 0.9))
            xmark(c, 540, 1085, e_back(prog(t, T["hold"] + 0.15, T["hold"] + 0.5)), size=52, lw=14)
        else:
            lk = e_io(prog(t, s("reveal") - 0.1, s("reveal") + 0.5))
            layers(c, x0, x1, ytop, t, kw=lk, ks=lk)
            self.say(c, "water", 540, ytop + 58 + 89, 46, "#06324F", a=lk)
            for yy in (ytop + 40, ytop + 58 + 150 + 40):
                self.say(c, "soap", 540, yy, 32, "#4A0E2B", a=lk)
            ys, yb = ytop, ytop + 266
            lx, ly = 140, 470
            add_glow(c, lx, ly, 90, "#FFF3C4", 0.9 * lk)
            c.drawCircle(lx, ly, 26, P("#FFFFFF", lk))
            p1, p2, p3 = (400, ys), (470, yb), (540, ys)
            kl = e_io(prog(t, T["light"], T["light"] + 0.6))
            kf = e_io(prog(t, T["front"] - 0.1, T["front"] + 0.5))
            kb = e_io(prog(t, T["back"] - 0.1, T["back"] + 0.6))
            kt = e_io(prog(t, T["two5"] - 0.1, T["two5"] + 0.6))

            def seg(pa, pb, k, col, w=8):
                if k <= 0.01:
                    return
                q = (lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k))
                c.drawLine(pa[0], pa[1], q[0], q[1], P("#000000", 0.3, stroke=w + 5))
                c.drawLine(pa[0], pa[1], q[0], q[1], P(col, 0.95, stroke=w))

            seg((lx, ly), p1, kl, "#FFFFFF")
            seg(p1, (700, ly + 40), kf, "#FDBA74")
            seg(p1, p2, kb, "#FFFFFF", 6)
            seg(p2, p3, kb, "#FFFFFF", 6)
            seg(p3, (800, ly + 40), clamp(kb * 1.0) * kt if kt > 0 else 0.0, "#93C5FD")
            c.drawCircle(p1[0], p1[1], 11 * kl, P("#FDBA74", kl))
            c.drawCircle(p2[0], p2[1], 11 * kb, P("#93C5FD", kb))
            kk = e_back(prog(t, T["blend"] - 0.2, T["blend"] + 0.4))
            if kk > 0.01:
                c.save()
                c.translate(880, ly + 60)
                c.scale(kk, kk)
                add_glow(c, 0, 0, 120, "#F5EEFF", 0.5)
                for i, col in enumerate(IRIS):
                    an = t * 1.3 + i * 1.05
                    add_glow(c, math.cos(an) * 24, math.sin(an) * 24, 44, col, 0.85)
                c.drawCircle(0, 0, 60, P("#FFFFFF", 0.8, stroke=5))
                c.restore()
        c.restore()
        self.foot(c)

    def ui_skin(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("skinc", s("fix1") + 0.1, CYAN, 54), ("sheetc", T["sheet"], "#38BDF8", 48), ("twoc", T["two"], "#F472B6", 46),
                      ("plainc", T["plain"], WARN, 40)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, GOLD, 42), ("rv2", T["blend"] - 0.2, "#F472B6", 48)], s("stat") - 0.1)
            ax, ay = self.sc(tw, 400, 640)
            self.lab(ax, ay, ax - 80, ay - 110, "front", T["front"], T["blend"], accent="#FDBA74", size=32)
            bx, by = self.sc(tw, 470, 906)
            self.lab(bx, by, bx - 150, by + 90, "back", T["back"], T["blend"], accent="#93C5FD", size=32)
            self.badge("check", T["blend"] + 0.8, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stretch (break2, fix2)
    def draw_stretch(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break2":
            k0 = e_back(prog(t, s("break2") - 0.12, s("break2") + 0.3))
            grow = e_io(prog(t, T["tear"] - 0.6, T["stretches"] + 0.6))
            rad = lerp(130, 250, grow) * k0
            bubble(c, 540, 800, rad, t, min(1.0, k0 * 1.5), thin=grow * 0.9, glow=0.5)
            for i in range(4):
                an = math.radians(-45 + i * 90)
                arrow(c, 540 + (rad + 14) * math.cos(an), 800 + (rad + 14) * math.sin(an), 540 + (rad + 14 + 62 * grow) * math.cos(an),
                      800 + (rad + 14 + 62 * grow) * math.sin(an), GOLD, grow * 0.95)
            kc = e_back(prog(t, T["stretches"] - 0.1, T["stretches"] + 0.4))
            if kc > 0.01:
                ax_, ay_ = 540 + rad * 0.62, 800 - rad * 0.62
                p = skia.Path()
                p.moveTo(ax_ + 30, ay_ - 30)
                for j, (dx, dy) in enumerate(((-34, 22), (-14, 18), (-40, 30), (-18, 26))):
                    ax_ += dx * kc
                    ay_ += dy * kc
                    p.lineTo(ax_ + 30, ay_ - 30)
                dp = P(WARN, 0.95 * clamp(kc), stroke=8)
                dp.setPathEffect(skia.DashPathEffect.Make([14, 9], 0))
                c.drawPath(p, dp)
            self.q(c, t, T["why"], 200, 640, 150)
        else:
            fade = prog(t, s("fix2") - 0.1, s("fix2") + 0.4)
            if fade < 0.99:
                bubble(c, 540, 800, 250, t, 1 - fade, thin=0.9)
            ks_ = e_back(fade)
            flow = e_io(prog(t, T["spreads"], T["spreads"] + 1.6))
            c.save()
            c.translate(540, 800)
            c.scale(ks_, ks_)
            c.translate(-540, -800)
            soap_strip(c, 90, 990, 800, t, 1.0, flow, a=clamp(fade * 2))
            pull = 1 - flow
            arrow(c, 250, 650, 150, 650, GOLD, pull * 0.95)
            arrow(c, 830, 650, 930, 650, GOLD, pull * 0.95)
            ell = skia.Path()
            ell.addOval(R(350, 705, 380, 190))
            dp = P(WARN, 0.9 * pull, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
            c.drawPath(ell, dp)
            self.say(c, "thinspot", 540, 985, 36, "#FCA5A5", a=pull * prog(t, s("fix2") + 0.3, s("fix2") + 0.7))
            kf = bump(t, T["spreads"] - 0.1, T["spreads"] + 1.9) if flow < 1.0 else 0.0
            arrow(c, 330, 945, 450, 945, SOAPC, clamp(kf * 1.4))
            arrow(c, 750, 945, 630, 945, SOAPC, clamp(kf * 1.4))
            c.restore()
        c.restore()
        self.foot(c)

    def ui_stretch(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("tearc", s("break2") + 0.1, WARN, 44), ("stretchc", T["stretches"], GOLD, 48), ("whyc", T["why"], WARN, 50)],
                     s("fix2") - 0.1)
            self.badge("alert", T["why"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["why"], 1.0)
        else:
            self.seq([("movec", s("fix2") + 0.1, SOAPC, 52), ("spreadc", T["spreads"], CYAN, 50), ("notearc", T["tear2"], GOOD, 44)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: round (break3, fix3)
    def draw_round(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 740), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break3":
            k0 = e_back(prog(t, s("break3") - 0.12, s("break3") + 0.4))
            wand(c, 540, 1010, 1.0, min(1.0, k0 * 2), square=True, film=0.0)
            bubble(c, 540, 690 - 6 * math.sin(t * 1.2), 190 * k0, t, min(1.0, k0 * 1.5), glow=0.6)
            kq = prog(t, T["round"] - 0.1, T["round"] + 0.5)
            sq = skia.Path()
            sq.addRect(R(540 - 190, 690 - 190, 380, 380))
            dp = P(WARN, 0.85 * kq, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
            c.drawPath(sq, dp)
            for i, (dx, dy) in enumerate(((-190, -190), (190, -190), (190, 190), (-190, 190))):
                xmark(c, 540 + dx, 690 + dy, e_back(prog(t, T["nobody"] + 0.1 * i, T["nobody"] + 0.1 * i + 0.3)), size=14, lw=6)
            self.say(c, "square", 540, 470, 34, "#FCA5A5", a=kq)
            self.q(c, t, T["why3"], 200, 640, 150)
        else:
            cx, cy, rad = 540, 800, 220
            wob = 1 - e_io(prog(t, T["pulls"] + 0.2, T["small"] + 0.4))
            kp = prog(t, T["pulls"] - 0.1, T["pulls"] + 0.4) * (1 - prog(t, T["ball"] + 0.4, T["ball"] + 0.9))
            bubble(c, cx, cy, rad, t, 1.0, wob=wob, glow=0.6)
            for i in range(8):
                an = math.radians(i * 45 + 22.5)
                arrow(c, cx + (rad + 100) * math.cos(an), cy + (rad + 100) * math.sin(an), cx + (rad + 28) * math.cos(an),
                      cy + (rad + 28) * math.sin(an), GOLD, kp * 0.95)
            kb = prog(t, T["least"] - 0.1, T["least"] + 0.5)
            if kb > 0.01:
                sq = skia.Path()
                sq.addRect(R(cx - 195, cy - 195, 390, 390))
                dp = P(WARN, 0.85 * kb, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                c.drawPath(sq, dp)
                self.say(c, "more", 760, 548, 32, "#FCA5A5", a=kb)
                self.say(c, "least", 540, 1085, 36, GREEN, a=kb)
                c.drawCircle(cx, cy, rad + 5, P(GREEN, 0.8 * kb, stroke=6))
        c.restore()
        self.foot(c)

    def ui_round(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("roundc", s("break3") + 0.1, WARN, 46), ("nobodyc", T["nobody"], WARN, 52)], s("fix3") - 0.1)
            self.badge("alert", T["nobody"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["nobody"], 1.0)
        else:
            self.seq([("pullc", s("fix3") + 0.1, GOLD, 48), ("smallc", T["small"], CYAN, 50), ("ballc", T["ball"], GOOD, 46)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: drain (break4, fix4)
    def draw_drain(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 740), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        cx, cy, rad = 540, 760, 230
        if ph == "break4":
            k0 = e_back(prog(t, s("break4") - 0.12, s("break4") + 0.3))
            dr = e_io(prog(t, T["slides"], T["thinner"] + 0.8))
            th = e_io(prog(t, T["dries"], T["thinner"] + 0.8))
            speed, nd, t0 = 0.45, 7, T["slides"]
            tv = (t - s("break4")) * 0.9
        else:
            k0 = 1.0
            dr = lerp(1.0, 0.45, e_io(prog(t, T["slows"], T["slows"] + 1.2)))
            th = lerp(0.9, 0.3, e_io(prog(t, T["slows"], T["slows"] + 1.2)))
            speed, nd, t0 = 0.12, 4, s("fix4")
            tv = (s("fix4") - s("break4")) * 0.9 + (t - s("fix4")) * 0.12
        bubble(c, cx, cy, rad * k0, t, min(1.0, k0 * 1.5), thin=th * 0.9, drain=dr, glow=0.5)
        if t > t0 and k0 > 0.9:
            for i in range(nd):
                u = ((t - t0) * speed + i / float(nd)) % 1.0
                side = 1 if i % 2 else -1
                an = math.radians(-90 + side * 175 * u)
                px, py = cx + 0.9 * rad * math.cos(an), cy + 0.9 * rad * math.sin(an)
                al = math.sin(u * math.pi) ** 0.5
                c.drawCircle(px, py, 11, P("#BFE9FF", 0.9 * al))
                c.drawCircle(px - 3, py - 3, 3.5, P("#FFFFFF", al))
        ks = e_back(prog(t, T["seconds"] - 0.1, T["seconds"] + 0.3)) if ph == "break4" else 1.0
        if ks > 0.01:
            c.save()
            c.translate(150, 620)
            c.scale(ks, ks)
            stopwatch(c, 0, 0, 70, tv)
            c.restore()
            self.say(c, "secs", 150, 750, 30, "#C7D2FE", a=clamp(ks))
        if ph == "fix4":
            ka = e_back(prog(t, T["sugar"] - 0.2, T["sugar"] + 0.3))
            kg = e_back(prog(t, T["glyc"] - 0.2, T["glyc"] + 0.3))
            for cx_, k_, key in (((810, ka, "sugar"), (270, kg, "glycerin")) if self.rtl else ((270, ka, "sugar"), (810, kg, "glycerin"))):
                if k_ <= 0.01:
                    continue
                c.save()
                c.translate(cx_, 1135)
                c.scale(k_, k_)
                v2.glass(c, -220, -96, 440, 192, r=30)
                if key == "sugar":
                    sugar_icon(c, 0, -20, 1.0)
                else:
                    amber_drop(c, 0, -14, 0.7, 1.0, t)
                self.say(c, key, 0, 70, 34, "#F8FAFC")
                c.restore()
        c.restore()
        self.foot(c)

    def ui_drain(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("secc", s("break4") + 0.1, WARN, 50), ("slidec", T["slides"], CYAN, 44), ("thinnerc", T["thinner"], WARN, 48)],
                     s("fix4") - 0.1)
            self.badge("alert", T["thinner"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["thinner"], 1.0)
        else:
            self.seq([("addc", s("fix4") + 0.1, GOLD, 44), ("stickyc", T["sticky"], AMBER, 50), ("slowc", T["slows"], CYAN, 48),
                      ("longerc", T["longer"], GOOD, 50)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k1 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        ytop, hs, hw = 640, 50, 120
        layers(c, 90, 990, ytop, t, kw=clamp(k1), ks=clamp(k1), hs=hs, hw=hw)
        for key, yy, tt, col, sz in (("soap", ytop + 36, T["soapA"], "#4A0E2B", 30), ("water", ytop + hs + hw / 2 + 14, T["waterS"], "#06324F", 44),
                                     ("soap", ytop + hs * 2 + hw - 14, T["soapB"], "#4A0E2B", 30)):
            self.say(c, key, 540, yy, sz, col, a=prog(t, tt - 0.05, tt + 0.25))
        kb = e_back(prog(t, s("stat") + 0.2, s("stat") + 0.7))
        bk = e_io(prog(t, T["black"] - 0.3, T["black"] + 0.6))
        bubble(c, 540, 1062, 120 * kb, t, clamp(kb), black=bk, glow=0.5)
        self.say(c, "blackl", 540, 1235, 36, "#C4B5FD", a=prog(t, T["pops5"] - 0.1, T["pops5"] + 0.3))
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: pop (tag)
    def draw_pop(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        cx, cy, rad = 430, 800, 225
        tp = T["it2"]
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        reach = e_io(prog(t, T["reach"] - 0.2, tp))
        alive = 1 - prog(t, tp, tp + 0.05)
        bob = 8 * math.sin(t * 1.3)
        if alive > 0.01:
            mini_bubbles(c, t, 0.9 * alive)
            bubble(c, cx, cy + bob, rad * k, t, min(1.0, k * 1.5) * alive, glow=0.7)
        pop_burst(c, cx, cy + bob, rad, prog(t, tp, tp + 0.9))
        finger(c, cx + rad + 4 + (1 - reach) * 560, cy + 8, 0.0, 1.0, 1.0, 0.0, t, glow=prog(t, tp - 0.05, tp + 0.2) * (1 - prog(t, tp + 0.4, tp + 0.9)))
        if t > tp:
            add_glow(c, cx + rad * 0.9, cy, 140 * (1 - prog(t, tp, tp + 0.6)), "#FFFFFF", 0.7 * (1 - prog(t, tp, tp + 0.6)))
        c.restore()
        self.foot(c)

    def ui_pop(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 58), ("tag2", T["reach"], CYAN, 46)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["thin"], sfx.riser(0.7, 5), -14),
              (T["swirls"], sfx.sparkle(0.9, 10, 6), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["soap1"], sfx.pop(25), -6), (T["water1"], sfx.pop(26), -6),
               (T["where"], sfx.womp(), -10), (T["where"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["waterf"], sfx.pop(31), -6), (T["layers"], sfx.pop(32), -6),
               (T["soapf"], sfx.pop(33), -6), (T["plain"], sfx.pop(34), -8), (T["hold"], sfx.pop(35), -2), (T["hold"] + 0.05, sfx.thunk(36), -10),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 37), -6), (T["tear"], sfx.riser(1.0, 38), -12),
               (T["stretches"], sfx.snap(39), -8), (T["why"], sfx.womp(), -10), (T["why"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["moves"], sfx.pop(41), -6), (T["spreads"], sfx.whoosh(0.8, False, 42), -10),
               (T["spreads"] + 1.4, sfx.sparkle(0.8, 8, 43), -10), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["round"], sfx.pop(51), -6)]
        ev += [(T["nobody"] + 0.1 * i, sfx.tick(), -14) for i in range(4)]
        ev += [(T["nobody"], sfx.womp(), -10), (T["nobody"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["pulls"], sfx.riser(0.8, 55), -12), (T["small"], sfx.pop(56), -5),
               (T["least"], sfx.sparkle(0.8, 8, 57), -10), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["seconds"], sfx.tick(), -8), (T["seconds"] + 0.5, sfx.tick(), -10),
               (T["slides"], sfx.hiss(0.9, 61), -16), (T["thinner"], sfx.womp(), -10), (T["thinner"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["sugar"], sfx.pop(65), -5), (T["glyc"], sfx.pop(66), -5),
               (T["slows"], sfx.whoosh(0.8, False, 67), -12), (T["longer"], sfx.sparkle(0.8, 8, 68), -9), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["light"], sfx.riser(0.7, 95), -12), (T["front"], sfx.pop(96), -6),
               (T["back"], sfx.pop(97), -6), (T["blend"], sfx.sparkle(1.0, 10, 98), -8), (T["blend"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 99), -6), (T["s1"], sfx.pop(198), -3), (T["soapA"], sfx.pop(199), -8),
               (T["waterS"], sfx.pop(200), -8), (T["soapB"], sfx.pop(201), -8), (T["black"], sfx.riser(0.8, 202), -12)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["pops"], sfx.pop(105), -9), (T["reach"], sfx.riser(0.8, 106), -14),
               (T["it2"], sfx.pop(107), -1), (T["it2"] + 0.02, sfx.snap(108), -6), (T["it2"] + 0.1, sfx.sparkle(0.9, 12, 109), -8)]
        return ev


NAME = "soapbubble"
EPISODE = SoapBubble
