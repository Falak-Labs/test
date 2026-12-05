"""Episode 153 - polarized sunglasses (glare off a lake or a road mostly wiggles sideways; a polarizing lens has a filter that
passes only up-and-down wiggles, so glare fades; metal and upright windows reflect every way so their shine stays; test a pair by
turning one lens in front of a shiny car hood - the glare gets stronger or weaker over a quarter turn, 90 degrees; tag: a phone
screen goes dark when you tilt your head).  v2 look, look-3 finish.  Made-up lake, car and phone, no brand, no faces.

The wiggle direction of light is drawn as a double-headed arrow: horizontal = sideways, vertical = up-and-down.

Sets: lake (hook, break1, cta, closer: a lake with stones under a glare, a pair of sunglasses over it), bounce (fix1: sunlight
hits the water, glare leaves with mostly sideways arrows), filter (break2, fix2, reveal: arrows of every angle stream into a lens;
a grille passes only the up-and-down ones), tiles (break3, fix3: no lens | polarized lens on a metal door, a window, water, a road),
hood (break4, fix4, stat: two identical pairs; then one lens turns in front of a car hood), phone (tag).
"""
from v2_base import *  # noqa: F401,F403

RED = "#FF4D4F"
CYAN = "#7DD3FC"
GREEN = "#34D399"
GOLD = "#FBBF24"
ORANGE = "#FF9F43"
BG = ["#0B1030", "#141C48", "#0B1030"]

# panel of the lake picture
LX, LY, LW, LH = 110.0, 520.0, 860.0, 600.0
LCY = 830.0
STONES = [(0.12, 0.70, 46, 26, "#8B8077"), (0.30, 0.86, 60, 34, "#6B635B"), (0.50, 0.60, 52, 30, "#9A8F85"),
          (0.50, 0.84, 70, 38, "#756C63"), (0.70, 0.72, 56, 32, "#8A7F75"), (0.86, 0.60, 44, 26, "#766D64"),
          (0.22, 0.50, 40, 24, "#948980"), (0.76, 0.88, 52, 30, "#675F57"), (0.38, 0.70, 46, 26, "#82776D"),
          (0.62, 0.52, 42, 24, "#8F8379"), (0.90, 0.84, 48, 28, "#6E665E"), (0.08, 0.88, 50, 28, "#78706A"),
          (0.30, 0.58, 38, 22, "#7C7167"), (0.70, 0.40, 40, 24, "#8B8077"), (0.50, 0.38, 46, 26, "#7B7168"),
          (0.20, 0.34, 36, 22, "#8A7F76"), (0.84, 0.40, 38, 22, "#75695F")]


def wig(c, x, y, ang, s=1.0, col="#FFFFFF", a=1.0, w=5.0):
    """A double-headed arrow: the direction a light wave wiggles.  ang 0 = sideways, 90 = up-and-down."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    add_glow(c, 0, 0, 52, col, 0.30 * a)
    ln = 34.0
    pa = P(col, a, stroke=w)
    pa.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawLine(-ln, 0, ln, 0, pa)
    for sg in (-1, 1):
        hp = skia.Path()
        hp.moveTo(sg * (ln - 15), -12)
        hp.lineTo(sg * (ln + 3), 0)
        hp.lineTo(sg * (ln - 15), 12)
        ph = P(col, a, stroke=w)
        ph.setStrokeCap(skia.Paint.kRound_Cap)
        ph.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(hp, ph)
    c.restore()


def lake_scene(c, x0, y0, w, h, t, glare=1.0, tint=0.0, ss=1.0):
    """The lake seen from above: water, stones under it, a glare of sun on top (call inside a clip)."""
    c.drawRect(R(x0, y0, w, h), lin_paint(0, y0, 0, y0 + h, [("#2F9AC0", 1.0), ("#0E4468", 1.0)]))
    for k in range(7):
        yy = y0 + h * (0.10 + 0.13 * k)
        pa = skia.Path()
        pa.moveTo(x0, yy)
        for i in range(1, 25):
            xx = x0 + w * i / 24.0
            pa.lineTo(xx, yy + 7 * ss * math.sin(i * 0.9 + t * 1.3 + k * 1.7))
        c.drawPath(pa, P("#CFF3FF", 0.10, stroke=2.5))
    for fx_, fy_, rx, ry, col in STONES:
        sx, sy = x0 + w * fx_, y0 + h * fy_
        rx, ry = rx * ss, ry * ss
        c.drawOval(R(sx - rx - 4, sy - ry + 7, 2 * rx + 8, 2 * ry), P("#04243A", 0.35))
        c.drawOval(R(sx - rx, sy - ry, 2 * rx, 2 * ry), lin_paint(0, sy - ry, 0, sy + ry, [(shade(col, 0.2), 1.0), (shade(col, -0.25), 1.0)]))
        c.drawOval(R(sx - rx, sy - ry, 2 * rx, 2 * ry), P("#1E6A8E", 0.28))
    if glare > 0.01:
        gx, gy = x0 + w * 0.5, y0 + h * 0.5
        c.save()
        c.translate(gx, gy)
        c.scale(1.0, 0.82)
        c.drawCircle(0, 0, w * 0.62, rad_paint(0, 0, w * 0.62, [("#FFFFFF", 0.97 * glare), ("#FFFFFF", 0.93 * glare), ("#EAF9FF", 0.0)],
                                               [0.0, 0.50, 1.0]))
        c.restore()
        for k in range(16):
            u = (k * 0.37 + t * 0.35) % 1.0
            yy = y0 + h * (0.12 + 0.80 * ((k * 0.211) % 1.0))
            ww = (40 + 90 * ((k * 0.53) % 1.0)) * ss
            xx = gx + (((k * 0.618) % 1.0) - 0.5) * w * 0.8
            c.drawRRect(rr(xx - ww / 2, yy, ww, 7 * max(ss, 0.5), 3.5), P("#FFFFFF", (0.55 + 0.4 * math.sin(u * 6.283)) * glare))
    if tint > 0.01:
        c.drawRect(R(x0, y0, w, h), P("#0A0704", tint))


def glasses(c, cx, cy, r=170.0, gap=380.0, inner=None, a=1.0, tilt=0.0, frame="#0A0D1A"):
    """A pair of sunglasses (two round lenses, a bridge, two arms).  inner(c, lens_cx, lens_cy, r, i) draws inside each lens."""
    if a <= 0.01:
        return
    c.save()
    c.translate(cx, cy)
    c.rotate(tilt)
    c.translate(-cx, -cy)
    xs = (cx - gap / 2, cx + gap / 2)
    c.drawRRect(rr(xs[0] - r - 14, cy - r - 8, gap + 2 * r + 28, 2 * r + 30, r), P("#000000", 0.30 * a, blur=22))
    for i, x in enumerate(xs):
        pth = skia.Path()
        pth.addCircle(x, cy, r)
        c.save()
        c.clipPath(pth, doAntiAlias=True)
        if inner:
            inner(c, x, cy, r, i)
        c.restore()
    for x in xs:
        c.drawCircle(x, cy, r, P(frame, a, stroke=22))
        c.drawCircle(x, cy, r + 10, P("#8FA2D8", 0.55 * a, stroke=3))
        c.drawCircle(x, cy, r - 11, P("#FBBF24", 0.45 * a, stroke=2.5))
    br = skia.Path()
    br.moveTo(xs[0] + r, cy - 14)
    br.quadTo(cx, cy - 70, xs[1] - r, cy - 14)
    bp = P(frame, a, stroke=15)
    bp.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPath(br, bp)
    for sg, x in ((-1, xs[0]), (1, xs[1])):
        ap = P(frame, a, stroke=14)
        ap.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x + sg * r, cy - 36, x + sg * (r + 70), cy - 62, ap)
    c.restore()


def hood_scene(c, x0, y0, w, h, t, glare=1.0):
    """A shiny car hood seen from above-front (call inside a clip): windshield on top, lamps at the bottom, glare band."""
    c.drawRect(R(x0, y0, w, h), lin_paint(0, y0, 0, y0 + h, [("#C2303B", 1.0), ("#6A111B", 1.0)]))
    c.drawRect(R(x0 + w * 0.495, y0 + h * 0.12, w * 0.01, h * 0.80), P("#7A141F", 0.8))
    for sx in (-1, 1):
        c.drawLine(x0 + w * (0.5 + sx * 0.30), y0 + h * 0.20, x0 + w * (0.5 + sx * 0.20), y0 + h * 0.92, P("#8E1A26", 0.7, stroke=4))
    c.drawRect(R(x0, y0, w, h * 0.12), lin_paint(0, y0, 0, y0 + h * 0.12, [("#0B1535", 1.0), ("#26396E", 1.0)]))
    c.drawRect(R(x0, y0 + h * 0.12 - 2, w, 4), P("#9FB4F0", 0.7))
    for sx in (-1, 1):
        lx_ = x0 + w * (0.5 + sx * 0.38)
        c.drawRRect(rr(lx_ - 54, y0 + h * 0.90, 108, h * 0.12, 22), lin_paint(0, y0 + h * 0.9, 0, y0 + h, [("#FFF6D6", 1.0), ("#D9B96A", 1.0)]))
    if glare > 0.01:
        c.save()
        c.translate(x0 + w * 0.5, y0 + h * 0.34)
        c.scale(1.0, 0.36)
        c.drawCircle(0, 0, w * 0.46, rad_paint(0, 0, w * 0.46, [("#FFFFFF", 0.98 * glare), ("#FFFFFF", 0.92 * glare), ("#FFFFFF", 0.0)],
                                               [0.0, 0.5, 1.0]))
        c.restore()
        c.drawRRect(rr(x0 + w * 0.22, y0 + h * 0.58, w * 0.56, 16, 8), P("#FFFFFF", 0.55 * glare))


class Polarized(EpisodeV2):
    BUILD_NO = 153
    LOOK = 3
    FIRST_SET = "lake"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.5)
    TITLE = {"en": "POLARIZED SUNGLASSES", "ar_sa": "نظارة مستقطبة"}
    EMPH = {"en": ["SUNGLASSES", "GLARE", "STONES", "DARK", "DIM", "SIDEWAYS", "WIGGLES", "FILTER", "UP-AND-DOWN", "SHINE", "METAL",
                   "WATER", "ROADS", "POLARIZED", "TEST", "HOOD", "TURN", "QUARTER", "90", "STRONGER", "WEAKER", "UPDATE", "TILT",
                   "FOLLOW", "CONGRATS", "YOURSELF"],
            "ar_sa": ["نظارة", "اللمعة", "لمعة", "الحجارة", "الغامقة", "تغمق", "للجنب", "الجنب", "يهتز", "تهتز", "فلتر", "والفلتر",
                      "لفوق", "المعدن", "الموية", "الشارع", "والشارع", "مستقطبة", "فجربها", "سطح", "ولف", "ربع", "تسعين", "أقوى",
                      "أضعف", "طفى", "تحديث", "ميل", "تابعنا", "مبروك", "بنفسك"]}
    KEYS = {"ar_sa": {
        ("hook", "SUNGLASSES"): "نظارة", ("hook", "GLARE"): "لمعة", ("hook", "STONES"): "الحجارة",
        ("break1", "DARK"): "الغامقة", ("break1", "DIM"): "تغمق", ("break1", "EVERYTHING"): "كل", ("break1", "HOW"): "كيف",
        ("break1", "BLOCK"): "توقف", ("break1", "GLARE"): "اللمعة",
        ("fix1", "GLARE"): "اللمعة", ("fix1", "BOUNCING"): "يرتد", ("fix1", "LAKE"): "الموية", ("fix1", "ROAD"): "الشارع",
        ("fix1", "WIGGLES"): "يهتز", ("fix1", "SIDEWAYS"): "للجنب",
        ("break2", "SUNLIGHT"): "الشمس", ("break2", "EVERY"): "كل", ("break2", "HOW"): "كيف", ("break2", "STOP"): "توقف",
        ("break2", "SIDEWAYS"): "الجنب",
        ("fix2", "FILTER"): "فلتر", ("fix2", "PASSES"): "يمرر", ("fix2", "STOPS"): "عشان", ("fix2", "FADES"): "تخف",
        ("break3", "SHINE"): "لمعة", ("break3", "STAYS"): "تبقى", ("break3", "METAL"): "المعدن", ("break3", "WINDOW"): "الشباك",
        ("break3", "SIDEWAYS"): "للجنب",
        ("fix3", "WATER"): "الموية", ("fix3", "ROADS"): "والشارع", ("fix3", "DOOR"): "باب", ("fix3", "SAME"): "يلمع",
        ("break4", "HOW"): "كيف", ("break4", "PAIR"): "نظارتك", ("break4", "POLARIZED"): "مستقطبة", ("break4", "SOME"): "بعضها",
        ("break4", "NOT"): "كذا",
        ("fix4", "TEST"): "جربها", ("fix4", "HOOD"): "سطح", ("fix4", "LENS"): "عدسة", ("fix4", "TURN"): "ولف",
        ("fix4", "SLOWLY"): "ببطء",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "LENS"): "العدسة", ("reveal", "BLOCKS"): "توقف", ("reveal", "GLARE"): "اللمعة", ("reveal", "WIGGLES"): "تهتز",
        ("reveal", "SIDEWAYS"): "للجنب", ("reveal", "FILTER"): "والفلتر", ("reveal", "STOPS"): "يوقف",
        ("stat", "QUARTER"): "ربع", ("stat", "90"): "تسعين", ("stat", "STRONGER"): "أقوى", ("stat", "WEAKER"): "أضعف",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PHONE"): "جوالك", ("tag", "DARK"): "طفى", ("tag", "UPDATE"): "تحديث", ("tag", "TILT"): "ميل"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: freezer burn"),
                   "stat": [("1/4", "TURN"), ("90°", "DEGREES")],
                   "L": {"name": "POLARIZED SUNGLASSES", "sungl": "THE RIGHT SUNGLASSES", "cut": "CUT A LAKE'S GLARE",
                         "show": "AND SHOW THE STONES BELOW", "glare": "GLARE", "stones": "STONES",
                         "dimall": "DARK LENSES DIM EVERYTHING", "block": "HOW CAN A LENS BLOCK ONLY GLARE?",
                         "studied": "MAKERS STUDIED THE GLARE", "bounce": "GLARE BOUNCES OFF A LAKE OR A ROAD",
                         "mostly": "IT MOSTLY WIGGLES SIDEWAYS", "lakel": "LAKE", "roadl": "ROAD", "sunl": "SUNLIGHT",
                         "sidew": "SIDEWAYS", "wigl": "WIGGLE DIRECTION",
                         "everyway": "SUNLIGHT WIGGLES EVERY WAY", "stoponly": "STOP ONLY THE SIDEWAYS WIGGLE?",
                         "filter": "THE LENS HAS A FILTER", "passes": "IT PASSES ONLY UP-AND-DOWN LIGHT",
                         "stops": "SIDEWAYS LIGHT STOPS", "fades": "SO THE GLARE FADES", "filterl": "FILTER",
                         "udl": "UP-AND-DOWN", "swl": "SIDEWAYS",
                         "blocks": "A LENS BLOCKS ONLY GLARE", "wigs": "GLARE WIGGLES SIDEWAYS",
                         "stopsside": "THE FILTER STOPS SIDEWAYS LIGHT",
                         "shine": "SOME SHINE STAYS", "metalwin": "METAL AND UPRIGHT WINDOWS", "notside": "NOT MOSTLY SIDEWAYS",
                         "best": "BEST ON FLAT WATER AND ROADS", "same": "A METAL DOOR LOOKS THE SAME",
                         "door": "METAL DOOR", "window": "UPRIGHT WINDOW", "water": "FLAT WATER", "road": "ROAD",
                         "nolens": "NO LENS", "polar": "POLARIZED",
                         "howknow": "HOW DO YOU KNOW A PAIR IS POLARIZED?", "somenot": "SOME ARE NOT",
                         "test": "TEST IT", "lookhood": "LOOK AT A SHINY CAR HOOD", "turnlens": "TURN THE LENS SLOWLY",
                         "stronger": "STRONGER", "weaker": "WEAKER",
                         "phone": "YOUR PHONE GOES DARK", "notupd": "IT IS NOT AN UPDATE", "tilt": "TILT YOUR HEAD",
                         "tag": "TILT YOUR HEAD AND THE SCREEN COMES BACK"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: حرق الفريزر"),
                      "stat": [("1/4", "لفة"), ("90°", "درجة")],
                      "L": {"name": "نظارة شمس مستقطبة", "sungl": "نظارة الشمس الصح", "cut": "تخفف لمعة الموية",
                            "show": "وتبين الحجارة تحتها", "glare": "اللمعة", "stones": "الحجارة",
                            "dimall": "العدسة الغامقة تغمّق كل شي", "block": "كيف توقف اللمعة بس؟",
                            "studied": "درسوا اللمعة", "bounce": "اللمعة ترتد من الموية والشارع",
                            "mostly": "تهتز غالبًا للجنب", "lakel": "موية", "roadl": "شارع", "sunl": "الشمس",
                            "sidew": "للجنب", "wigl": "اتجاه الاهتزاز",
                            "everyway": "الشمس تهتز في كل اتجاه", "stoponly": "كيف توقف الجنب بس؟",
                            "filter": "العدسة فيها فلتر", "passes": "يمرر بس لفوق ولتحت",
                            "stops": "والجنب يوقف", "fades": "عشان كذا تخف اللمعة", "filterl": "الفلتر",
                            "udl": "لفوق ولتحت", "swl": "للجنب",
                            "blocks": "العدسة توقف اللمعة بس", "wigs": "اللمعة تهتز للجنب",
                            "stopsside": "الفلتر يوقف الجنب",
                            "shine": "لمعة تبقى", "metalwin": "المعدن والشباك الواقف", "notside": "مو غالبًا للجنب",
                            "best": "تنفع مع الموية والشارع", "same": "باب المعدن يبقى يلمع",
                            "door": "باب معدن", "window": "شباك واقف", "water": "موية ساكنة", "road": "شارع",
                            "nolens": "بدون عدسة", "polar": "مستقطبة",
                            "howknow": "كيف تعرف إن نظارتك مستقطبة؟", "somenot": "بعضها مو كذا",
                            "test": "جربها", "lookhood": "طالع سطح لامع", "turnlens": "لف العدسة ببطء",
                            "stronger": "أقوى", "weaker": "أضعف",
                            "phone": "جوالك يطفي", "notupd": "مو تحديث", "tilt": "ميّل راسك",
                            "tag": "ميّل راسك ويرجع الضو"}}}
    CAMS = {k: ((540, 960, 1.0), (540, 955, 1.02)) for k in
            ("hook", "break1", "fix1", "break2", "fix2", "break3", "fix3", "break4", "fix4", "cta", "reveal", "stat", "closer")}
    CAMS["tag"] = ((540, 960, 1.0), (540, 952, 1.04))

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "sung": ("hook", "SUNGLASSES", 0.1), "glare": ("hook", "GLARE", 0.55), "stones": ("hook", "STONES", 0.85),
            "dark": ("break1", "DARK", 0.1), "dimw": ("break1", "DIM", 0.3), "every": ("break1", "EVERYTHING", 0.5),
            "how1": ("break1", "HOW", 0.7), "block": ("break1", "BLOCK", 0.82), "glare1": ("break1", "GLARE", 0.95),
            "glare2": ("fix1", "GLARE", 0.2), "bounce": ("fix1", "BOUNCING", 0.4), "lake": ("fix1", "LAKE", 0.55),
            "road": ("fix1", "ROAD", 0.68), "wiggles": ("fix1", "WIGGLES", 0.8), "sideways": ("fix1", "SIDEWAYS", 0.95),
            "sunl": ("break2", "SUNLIGHT", 0.1), "every2": ("break2", "EVERY", 0.3), "how2": ("break2", "HOW", 0.55),
            "stop": ("break2", "STOP", 0.7), "sideways2": ("break2", "SIDEWAYS", 0.88),
            "filter": ("fix2", "FILTER", 0.2), "passes": ("fix2", "PASSES", 0.38), "stops": ("fix2", "STOPS", 0.7),
            "fades": ("fix2", "FADES", 0.95),
            "shine": ("break3", "SHINE", 0.2), "stays": ("break3", "STAYS", 0.35), "metal": ("break3", "METAL", 0.55),
            "window": ("break3", "WINDOW", 0.72), "sideways3": ("break3", "SIDEWAYS", 0.93),
            "water": ("fix3", "WATER", 0.4), "roads": ("fix3", "ROADS", 0.55), "door": ("fix3", "DOOR", 0.8),
            "same": ("fix3", "SAME", 0.95),
            "how4": ("break4", "HOW", 0.15), "pair": ("break4", "PAIR", 0.4), "polar": ("break4", "POLARIZED", 0.6),
            "some": ("break4", "SOME", 0.78), "not": ("break4", "NOT", 0.95),
            "test": ("fix4", "TEST", 0.1), "hood": ("fix4", "HOOD", 0.45), "lens": ("fix4", "LENS", 0.6),
            "turn": ("fix4", "TURN", 0.8), "slowly": ("fix4", "SLOWLY", 0.95),
            "follow": ("cta", "FOLLOW", 0.1),
            "lens5": ("reveal", "LENS", 0.1), "blocks": ("reveal", "BLOCKS", 0.25), "glare5": ("reveal", "GLARE", 0.4),
            "wiggles5": ("reveal", "WIGGLES", 0.55), "sideways5": ("reveal", "SIDEWAYS", 0.65),
            "filter5": ("reveal", "FILTER", 0.8), "stops5": ("reveal", "STOPS", 0.9),
            "s1": ("stat", "QUARTER", 0.15), "s2": ("stat", "90", 0.35), "stronger": ("stat", "STRONGER", 0.7),
            "weaker": ("stat", "WEAKER", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "phone": ("tag", "PHONE", 0.2), "dark4": ("tag", "DARK", 0.4), "update": ("tag", "UPDATE", 0.6),
            "tilt": ("tag", "TILT", 0.85)})
        T["sung"] = max(T["sung"], s("hook") + 0.7)
        T["glare"] = max(T["glare"], T["sung"] + 0.8, s("hook") + 1.6)
        T["stones"] = max(T["stones"], T["glare"] + 0.8)
        T["dimw"] = max(T["dimw"], s("break1") + 0.5)
        T["every"] = max(T["every"], T["dimw"] + 0.4)
        T["how1"] = max(T["how1"], T["every"] + 0.6, s("break1") + 2.4)
        T["block"] = max(T["block"], T["how1"] + 0.4)
        T["bounce"] = max(T["bounce"], s("fix1") + 0.7)
        T["lake"] = max(T["lake"], T["bounce"] + 0.4)
        T["road"] = max(T["road"], T["lake"] + 0.6)
        T["wiggles"] = max(T["wiggles"], T["road"] + 0.5)
        T["sideways"] = max(T["sideways"], T["wiggles"] + 0.5)
        T["fix1end"] = max(min(T["sideways"] + 1.0, s("break2") - 0.6), T["sideways"] + 0.1)
        T["every2"] = max(T["every2"], s("break2") + 0.6)
        T["how2"] = max(T["how2"], T["every2"] + 0.7, s("break2") + 1.8)
        T["stop"] = max(T["stop"], T["how2"] + 0.4)
        T["sideways2"] = max(T["sideways2"], T["stop"] + 0.4)
        T["filter"] = max(T["filter"], s("fix2") + 0.5)
        T["passes"] = max(T["passes"], T["filter"] + 0.7)
        T["stops"] = max(T["stops"], T["passes"] + 0.9)
        T["fades"] = max(T["fades"], T["stops"] + 0.8)
        T["fix2end"] = max(min(T["fades"] + 1.0, s("break3") - 0.6), T["fades"] + 0.1)
        T["stays"] = max(T["stays"], s("break3") + 0.7)
        T["metal"] = max(T["metal"], T["stays"] + 0.5)
        T["window"] = max(T["window"], T["metal"] + 0.6)
        T["sideways3"] = max(T["sideways3"], T["window"] + 0.6)
        T["water"] = max(T["water"], s("fix3") + 0.6)
        T["roads"] = max(T["roads"], T["water"] + 0.6)
        T["door"] = max(T["door"], T["roads"] + 0.6)
        T["same"] = max(T["same"], T["door"] + 0.4)
        T["fix3end"] = max(min(T["same"] + 1.0, s("break4") - 0.6), T["same"] + 0.1)
        T["how4"] = max(T["how4"], s("break4") + 0.5)
        T["pair"] = max(T["pair"], T["how4"] + 0.5)
        T["polar"] = max(T["polar"], T["pair"] + 0.4)
        T["some"] = max(T["some"], T["polar"] + 0.6)
        T["not"] = max(T["not"], T["some"] + 0.4)
        T["test"] = max(T["test"], s("fix4") + 0.3)
        T["hood"] = max(T["hood"], T["test"] + 0.6)
        T["lens"] = max(T["lens"], T["hood"] + 0.6)
        T["turn"] = max(T["turn"], T["lens"] + 0.7)
        T["slowly"] = max(T["slowly"], T["turn"] + 0.8)
        T["fix4end"] = max(min(T["slowly"] + 1.0, self.tl.pause_start - 0.05), T["slowly"] + 0.3)
        T["blocks"] = max(T["blocks"], T["lens5"] + 0.4)
        T["glare5"] = max(T["glare5"], T["blocks"] + 0.4)
        T["wiggles5"] = max(T["wiggles5"], T["glare5"] + 0.4)
        T["sideways5"] = max(T["sideways5"], T["wiggles5"] + 0.4)
        T["filter5"] = max(T["filter5"], T["sideways5"] + 0.6)
        T["stops5"] = max(T["stops5"], T["filter5"] + 0.4)
        T["s2"] = max(T["s2"], T["s1"] + 0.6)
        T["stronger"] = max(T["stronger"], T["s2"] + 0.7)
        T["weaker"] = max(T["weaker"], T["stronger"] + 0.7)
        T["dark4"] = max(T["dark4"], T["phone"] + 0.6)
        T["update"] = max(T["update"], T["dark4"] + 0.6)
        T["tilt"] = max(T["tilt"], T["update"] + 0.6)
        self.cut(s("fix1") - 0.12, "bounce", 1)
        self.cut(s("break2") - 0.12, "filter", -1)
        self.cut(s("break3") - 0.12, "tiles", 1)
        self.cut(s("break4") - 0.12, "hood", -1)
        self.cut(s("cta") - 0.12, "lake", -1)
        self.cut(s("reveal") - 0.12, "filter", 1)
        self.cut(s("stat") - 0.12, "hood", -1)
        self.cut(s("closer") - 0.12, "lake", 1)
        self.cut(s("tag") - 0.2, "phone", -1)
        self.spans = [(T["how1"], T["fix1end"]), (T["how2"], T["fix2end"]), (T["stays"], T["fix3end"]), (T["how4"], T["fix4end"])]
        self.shakes = [(T["how1"] - 0.1, 0.3, 5), (T["bounce"], 0.25, 4), (T["how2"] - 0.1, 0.3, 5), (T["stops"], 0.25, 4),
                       (T["stays"] - 0.1, 0.3, 5), (T["same"], 0.25, 4), (T["how4"] - 0.1, 0.3, 5), (T["turn"], 0.25, 4),
                       (T["s1"], 0.3, 5), (T["s2"], 0.3, 5), (s("closer") + 0.2, 0.35, 6), (T["dark4"], 0.3, 5)]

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

    def bg(self, c, t, stars=0.6):
        vrect(c, 0, 0, W, 1260, BG, [0.0, 0.5, 1.0])
        v2.stars(c, W, H, t, stars, dx=-t * 6)

    def foot(self, c, col="#05070F"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", col]))

    def say(self, c, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        s_ = self.L.get(key, key)
        if self.rtl:
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    def ui_common(self, c, t, tw):
        """Two stat cards, centred (the base draws three)."""
        T, tl = self.T, self.tl
        bt = 1 - prog(t, tl.s("closer") - 0.1, tl.s("closer") + 0.3)
        xs = (690, 390) if self.rtl else (390, 690)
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

    # ------------------------------------------------------------------ set: lake (hook, break1, cta, closer)
    def draw_lake(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        sc, py, pa = 1.0, 0.0, 1.0
        if ph == "hook":
            sc = lerp(0.88, 1.0, e_back(prog(t, s("hook") + 0.05, s("hook") + 0.5)))
            py = lerp(-300.0, 0.0, e_out(prog(t, T["sung"] - 0.2, T["sung"] + 0.7)))
            pa = prog(t, T["sung"] - 0.2, T["sung"] + 0.1)
        k = e_io(prog(t, T["dimw"] - 0.1, T["dimw"] + 0.5)) if ph == "break1" else 0.0
        g_in, tint = lerp(0.06, 1.0, k), lerp(0.14, 0.74, k)

        def inner(c_, lx, ly, r, i):
            lake_scene(c_, LX, LY, LW, LH, t, glare=g_in, tint=tint)
            c_.drawLine(lx - r * 0.55, ly - r * 0.55, lx - r * 0.12, ly - r * 0.88, P("#FFFFFF", 0.30, stroke=12))

        c.save()
        c.translate(540, LY + LH / 2)
        c.scale(sc, sc)
        c.translate(-540, -(LY + LH / 2))
        c.drawRRect(rr(LX - 6, LY + 2, LW + 12, LH + 12, 50), P("#000000", 0.4, blur=20))
        pth = skia.Path()
        pth.addRRect(rr(LX, LY, LW, LH, 46))
        c.save()
        c.clipPath(pth, doAntiAlias=True)
        lake_scene(c, LX, LY, LW, LH, t, glare=1.0)
        c.restore()
        c.drawRRect(rr(LX, LY, LW, LH, 46), P("#BFE8FF", 0.6, stroke=3))
        glasses(c, 540, LCY + py, 170, 380, inner, a=clamp(pa))
        if ph == "break1":
            q = e_back(prog(t, T["how1"], T["how1"] + 0.3))
            if q > 0.01:
                text(c, "?", 540, 668, 150 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_lake(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        cam = self.cam_for(ph, tw)
        if ph == "hook":
            self.chip(540, 330, "sungl", s("hook") + 0.3, T["glare"] - 0.2, accent=GOLD, size=48)
            self.chip(540, 330, "cut", T["glare"] - 0.2, T["stones"] - 0.2, accent=CYAN, size=48)
            self.chip(540, 330, "show", T["stones"] - 0.2, s("break1") - 0.1, accent=GOOD, size=44)
            ax, ay = self.to_screen(cam, 600, 1060)
            self.label(ax, ay, 820, 1180, "glare", T["glare"] + 0.1, s("break1") - 0.2, accent=ORANGE, size=34)
            ax, ay = self.to_screen(cam, 437, 940)
            self.label(ax, ay, 250, 1180, "stones", T["stones"] + 0.1, s("break1") - 0.2, accent=GOOD, size=34)
        elif ph == "break1":
            self.chip(540, 330, "dimall", s("break1") + 0.1, T["how1"] - 0.2, accent=ORANGE, size=42)
            self.chip(540, 330, "block", T["how1"] - 0.2, s("fix1") - 0.1, accent=WARN, size=40)
            self.badge("alert", T["how1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how1"], 1.0)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=52)

    # ------------------------------------------------------------------ set: bounce (fix1)
    def beam(self, c, x0, y0, x1, y1, col, w, a=1.0):
        if a <= 0.01:
            return
        c.drawLine(x0, y0, x1, y1, P(col, 0.20 * a, stroke=w * 3.4))
        c.drawLine(x0, y0, x1, y1, P(col, 0.55 * a, stroke=w * 1.7))
        c.drawLine(x0, y0, x1, y1, P("#FFFFFF", a, stroke=w))

    SUN = (200.0, 585.0)
    HIT = (540.0, 930.0)
    OUT = (880.0, 590.0)
    ANG_IN = (0, 90, 45, 135, 20, 110, 65)
    ANG_OUT = (0, 3, -4, 90, 0, 6, -2)

    def draw_bounce(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        ks = e_back(prog(t, s("fix1"), s("fix1") + 0.4))
        rk = e_io(prog(t, T["road"] - 0.2, T["road"] + 0.5))
        sx, sy = self.SUN
        hx, hy = self.HIT
        ox, oy = self.OUT
        # the flat surface: water, then a road
        c.drawRect(R(90, 930, 900, 200), lin_paint(0, 930, 0, 1130, [("#2F9AC0", 1 - rk), ("#0E4468", 1 - rk)]))
        c.drawRect(R(90, 930, 900, 200), lin_paint(0, 930, 0, 1130, [("#5A647C", rk), ("#262C3E", rk)]))
        for k in range(14):
            xx = 110 + 64 * k + (t * 40) % 64
            c.drawRRect(rr(xx, 1022, 38, 9, 4), P("#E5ECFF", 0.7 * rk))
        for k in range(6):
            yy = 960 + 30 * k
            pa = skia.Path()
            pa.moveTo(90, yy)
            for i in range(1, 19):
                pa.lineTo(90 + 900 * i / 18.0, yy + 5 * math.sin(i * 1.1 + t * 1.4 + k))
            c.drawPath(pa, P("#CFF3FF", 0.12 * (1 - rk), stroke=2.5))
        c.drawLine(90, 930, 990, 930, P("#EAF6FF", 0.9, stroke=4))
        # the sun
        add_glow(c, sx, sy, 190, "#FFE08A", 0.75 * ks)
        c.drawCircle(sx, sy, 56 * ks, lin_paint(0, sy - 56, 0, sy + 56, [("#FFF6C8", 1.0), ("#FFC933", 1.0)]))
        # rays
        self.beam(c, sx, sy, hx, hy, "#FFE9A8", 5, ks)
        ak = prog(t, T["bounce"] - 0.1, T["bounce"] + 0.4)
        if ak > 0.01:
            add_glow(c, hx, hy, 120, "#FFFFFF", 0.7 * ak)
            self.beam(c, hx, hy, ox, oy, "#BFE3FF", 6, ak)
        # packets of light: every angle going in, mostly sideways coming out
        for i, ang in enumerate(self.ANG_IN):
            u = (t * 0.30 + i / len(self.ANG_IN)) % 1.0
            wig(c, lerp(sx, hx, u), lerp(sy, hy, u), ang, 0.78, "#FFE9A8", ks * min(1.0, u * 6) * min(1.0, (1 - u) * 6))
        pk = bump(t, T["sideways"] - 0.1, T["sideways"] + 1.1)
        for i, ang in enumerate(self.ANG_OUT):
            u = (t * 0.30 + i / len(self.ANG_OUT) + 0.07) % 1.0
            sideways = abs(ang) < 20
            col = CYAN if sideways else ORANGE
            wig(c, lerp(hx, ox, u), lerp(hy, oy, u), ang, 0.78 * (1 + 0.45 * pk * (1 if sideways else 0)), col,
                ak * min(1.0, u * 6) * min(1.0, (1 - u) * 6))
        # the card that says what the arrow means
        ck = e_back(prog(t, T["sideways"] - 0.1, T["sideways"] + 0.3))
        if ck > 0.01:
            c.save()
            c.translate(700, 470)
            c.scale(ck, ck)
            c.drawRRect(rr(-150, -60, 300, 120, 28), P("#000000", 0.35, blur=14))
            c.drawRRect(rr(-150, -60, 300, 120, 28), lin_paint(0, -60, 0, 60, [("#202A5E", 0.96), ("#121836", 0.96)]))
            c.drawRRect(rr(-150, -60, 300, 120, 28), P(CYAN, 0.9, stroke=4))
            wig(c, -92, 0, 0, 1.1, CYAN, 1.0)
            self.say(c, "sidew", 52 if not self.rtl else 52, 14, 36, CYAN)
            c.restore()
        c.restore()
        self.foot(c)

    def ui_bounce(self, c, t, tw):
        T, s = self.T, self.tl.s
        cam = self.cam_for("fix1", tw)
        self.chip(540, 330, "studied", s("fix1") + 0.05, T["bounce"] - 0.2, accent=CYAN, size=46)
        self.chip(540, 330, "bounce", T["bounce"] - 0.2, T["wiggles"] - 0.2, accent=GOLD, size=40)
        self.chip(540, 330, "mostly", T["wiggles"] - 0.2, s("break2") - 0.1, accent=CYAN, size=46)
        ax, ay = self.to_screen(cam, self.SUN[0], self.SUN[1] + 60)
        self.label(ax, ay, 190, 780, "sunl", s("fix1") + 0.5, s("break2") - 0.2, accent=GOLD, size=32)
        ax, ay = self.to_screen(cam, self.OUT[0] - 10, self.OUT[1] + 12)
        self.label(ax, ay, 830, 720, "glare", T["bounce"] + 0.3, s("break2") - 0.2, accent=ORANGE, size=32)
        ax, ay = self.to_screen(cam, 300, 975)
        self.label(ax, ay, 190, 1085, "lakel", T["lake"] + 0.1, T["road"] + 0.1, accent=CYAN, size=32)
        self.label(ax, ay, 190, 1085, "roadl", T["road"] + 0.1, s("break2") - 0.2, accent=CYAN, size=32)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: filter (break2, fix2, reveal)
    LC = (540.0, 800.0)
    LR = 190.0
    ANGS = (0, 90, 30, 150, 0, 60, 120, 0, 90, 15, 165, 45, 135, 0, 80, 100)
    LANES = tuple(650.0 + 37.5 * i for i in range(9))
    BARS = (490.0, 540.0, 590.0)
    XF = 462.0                   # where sideways light stops (left face of the grille)
    SPD = 150.0
    PER = 280.0

    @staticmethod
    def passes(ang):
        a = ang % 180
        return 40 <= a <= 140

    def draw_filter(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2", "reveal"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        lx, ly = self.LC
        if ph == "break2":
            fk, fade, hs, hf = 0.0, 0.0, bump(t, T["sideways2"] - 0.1, T["sideways2"] + 1.2), 0.0
        elif ph == "fix2":
            fk = e_io(prog(t, T["filter"] - 0.1, T["filter"] + 0.45))
            fade = e_io(prog(t, T["fades"] - 0.2, T["fades"] + 0.9))
            hs, hf = bump(t, T["stops"] - 0.1, T["stops"] + 1.0), bump(t, T["passes"] - 0.1, T["passes"] + 1.0)
        else:
            fk, fade = 1.0, 1.0
            hs, hf = bump(t, T["sideways5"] - 0.1, T["sideways5"] + 1.0), bump(t, T["filter5"] - 0.1, T["filter5"] + 1.0)
            hs = max(hs, bump(t, T["stops5"] - 0.1, T["stops5"] + 0.8))
        # the sun the light comes from
        add_glow(c, 120, ly, 170, "#FFE08A", 0.7)
        c.drawCircle(120, ly, 46, lin_paint(0, ly - 46, 0, ly + 46, [("#FFF6C8", 1.0), ("#FFC933", 1.0)]))
        # the lens glass
        c.drawCircle(lx, ly, self.LR, lin_paint(0, ly - self.LR, 0, ly + self.LR, [("#1A2860", 0.78), ("#0C1236", 0.78)]))
        # the stream of light packets
        for i, yy in enumerate(self.LANES):
            base = t * self.SPD + i * 83.0
            idn = int(base // self.PER)
            frac = (base % self.PER) / self.PER
            for j in range(2):
                x = 200.0 + frac * self.PER + j * self.PER
                if x > 770:
                    continue
                ang = self.ANGS[((idn - j) * 7 + i * 3) % len(self.ANGS)]
                a_ = min(1.0, (x - 200) / 40.0) * min(1.0, (770 - x) / 40.0)
                sidew = not self.passes(ang)
                col, sc_, aa = "#FFE9A8", 0.95, a_
                if ph == "break2":
                    if sidew and hs > 0.01:
                        col, sc_ = CYAN, 0.95 * (1 + 0.40 * hs)
                else:
                    if sidew:
                        if x > self.XF - 70:
                            aa = a_ * lerp(1.0, clamp((self.XF - x) / 28.0), fk)
                            if fk > 0.5 and x > self.XF - 24:
                                aa = a_ * lerp(1.0, 0.0, fk)
                        col, sc_ = (CYAN if fk > 0.5 else "#FFE9A8"), 0.95 * (1 + 0.40 * hs * fk)
                        if fk > 0.5 and 0 < self.XF - x < 36 and aa > 0.05:
                            add_glow(c, x + 10, yy, 40, CYAN, 0.7 * aa * (0.5 + 0.5 * hs))
                    else:
                        k2 = clamp((x - (self.XF - 30)) / 70.0) * fk
                        ang = lerp(ang, 90.0, k2)
                        if k2 > 0.3:
                            col = GOLD
                if aa > 0.02:
                    wig(c, x, yy, ang, sc_, col, aa)
        # the grille: vertical slats in the lens
        if fk > 0.01:
            for bx in self.BARS:
                c.drawRRect(rr(bx - 7, ly - self.LR + 14, 14, 2 * self.LR - 28, 7), P("#9FB4F0", 0.95 * fk))
                c.drawRRect(rr(bx - 7, ly - self.LR + 14, 14, 2 * self.LR - 28, 7), P("#FFFFFF", 0.7 * fk, stroke=2))
            if hf > 0.01:
                add_glow(c, lx, ly, 200, GOLD, 0.40 * hf * fk)
        c.drawCircle(lx, ly, self.LR, P("#0A0D1A", 1.0, stroke=24))
        c.drawCircle(lx, ly, self.LR + 11, P("#8FA2D8", 0.55, stroke=3))
        c.drawCircle(lx, ly, self.LR - 12, P("#FBBF24", 0.45, stroke=2.5))
        c.drawLine(lx - 120, ly - 128, lx - 60, ly - 160, P("#FFFFFF", 0.28, stroke=12))
        # what reaches the eye: the lake with its glare
        wx, wy, ww_ = 785.0, 705.0, 190.0
        wp = skia.Path()
        wp.addRRect(rr(wx, wy, ww_, ww_, 30))
        c.drawRRect(rr(wx - 4, wy + 6, ww_ + 8, ww_ + 8, 32), P("#000000", 0.4, blur=14))
        c.save()
        c.clipPath(wp, doAntiAlias=True)
        lake_scene(c, wx, wy, ww_, ww_, t, glare=lerp(1.0, 0.07, fade), ss=0.42)
        c.restore()
        c.drawRRect(rr(wx, wy, ww_, ww_, 30), P("#BFE8FF", 0.7, stroke=3))
        if ph == "break2":
            q = e_back(prog(t, T["how2"], T["how2"] + 0.3))
            if q > 0.01:
                text(c, "?", lx, 1110, 150 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
        c.restore()
        self.foot(c)

    def ui_filter(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        cam = self.cam_for(ph, tw)
        if ph == "break2":
            self.chip(540, 330, "everyway", s("break2") + 0.1, T["how2"] - 0.2, accent=GOLD, size=42)
            self.chip(540, 330, "stoponly", T["how2"] - 0.2, s("fix2") - 0.1, accent=WARN, size=40)
            self.badge("alert", T["how2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["how2"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "filter", s("fix2") + 0.05, T["passes"] - 0.2, accent=GOLD, size=44)
            self.chip(540, 330, "passes", T["passes"] - 0.2, T["stops"] - 0.2, accent=GOOD, size=38)
            self.chip(540, 330, "stops", T["stops"] - 0.2, T["fades"] - 0.2, accent=CYAN, size=46)
            self.chip(540, 330, "fades", T["fades"] - 0.2, s("break3") - 0.12, accent=GOOD, size=46)
            ax, ay = self.to_screen(cam, 540, 650)
            self.label(ax, ay, 330, 560, "filterl", T["filter"] + 0.2, s("break3") - 0.2, accent=GOLD, size=34)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.chip(540, 330, "blocks", s("reveal") + 0.1, T["wiggles5"] - 0.2, accent=GOLD, size=46)
            self.chip(540, 330, "wigs", T["wiggles5"] - 0.2, T["filter5"] - 0.2, accent=CYAN, size=44)
            self.chip(540, 330, "stopsside", T["filter5"] - 0.2, s("stat") - 0.1, accent=GOOD, size=38)

    # ------------------------------------------------------------------ set: tiles (break3, fix3)
    def pill(self, c, key, x, y, size, col, a=1.0, align="center"):
        s_ = self.L.get(key, key)
        w = arabic.width_ar(s_, size * 1.05, "Tajawal-Bold") if self.rtl else text_width(s_, size, "Poppins-Bold")
        x0 = x - w / 2 if align == "center" else (x if align == "left" else x - w)
        c.drawRRect(rr(x0 - 14, y - size * 0.98, w + 28, size * 1.5, size * 0.75), P("#0A0F2A", 0.80 * a))
        self.say(c, key, x, y, size, col, align=align, a=a)

    def tile(self, c, kind, cx, cy, k, t, mark=0.0, hot=0.0):
        """One comparison tile: no lens (left half) | polarized lens (right half).  Water and road lose their glare, metal and a
        window keep their shine."""
        if k <= 0.01:
            return
        w, h = 800.0, 210.0
        x0, y0 = cx - w / 2, cy - h / 2
        c.save()
        c.translate(cx, cy)
        c.scale(lerp(0.9, 1.0, clamp(k)), lerp(0.9, 1.0, clamp(k)))
        c.translate(-cx, -cy)
        a = clamp(k)
        c.drawRRect(rr(x0, y0 + 8, w, h, 34), P("#000000", 0.4 * a, blur=16))
        full = skia.Path()
        full.addRRect(rr(x0, y0, w, h, 34))
        c.save()
        c.clipPath(full, doAntiAlias=True)
        for side in (0, 1):
            hx0 = x0 + side * w / 2
            gl = 1.0 if side == 0 else (0.07 if kind in ("water", "road") else 0.95)
            c.save()
            c.clipRect(R(hx0, y0, w / 2, h))
            if kind == "water":
                lake_scene(c, hx0, y0, w / 2, h, t, glare=gl, ss=0.5)
            elif kind == "road":
                c.drawRect(R(hx0, y0, w / 2, h), lin_paint(0, y0, 0, y0 + h, [("#6A7490", 1.0), ("#262C3E", 1.0)]))
                for q in range(7):
                    c.drawRRect(rr(hx0 + 20 + 62 * q, y0 + h * 0.62, 36, 8, 4), P("#E5ECFF", 0.7))
                if gl > 0.01:
                    c.save()
                    c.translate(hx0 + w / 4, y0 + h * 0.42)
                    c.scale(1.0, 0.45)
                    c.drawCircle(0, 0, w * 0.26, rad_paint(0, 0, w * 0.26, [("#FFFFFF", 0.97 * gl), ("#FFFFFF", 0.9 * gl), ("#FFFFFF", 0.0)],
                                                           [0.0, 0.5, 1.0]))
                    c.restore()
            elif kind == "door":
                c.drawRect(R(hx0, y0, w / 2, h), lin_paint(0, y0, 0, y0 + h, [("#E4EAF6", 1.0), ("#98A3BC", 1.0), ("#5F6A86", 1.0)],
                                                          [0.0, 0.5, 1.0]))
                c.drawLine(hx0, y0 + h * 0.28, hx0 + w / 2, y0 + h * 0.28, P("#56617E", 0.8, stroke=3))
                c.drawRRect(rr(hx0 + w * 0.28, y0 + h * 0.50, 96, 20, 10), lin_paint(0, y0 + h * 0.5, 0, y0 + h * 0.5 + 20, [("#39425C", 1.0), ("#1B2136", 1.0)]))
                bp = skia.Path.Polygon([skia.Point(hx0 + 60, y0 + h), skia.Point(hx0 + 150, y0), skia.Point(hx0 + 230, y0),
                                        skia.Point(hx0 + 140, y0 + h)], True)
                c.drawPath(bp, P("#FFFFFF", 0.9 * gl))
            else:
                c.drawRect(R(hx0, y0, w / 2, h), lin_paint(0, y0, 0, y0 + h, [("#22366E", 1.0), ("#0A1230", 1.0)]))
                c.drawRRect(rr(hx0 + 26, y0 + 26, w / 2 - 52, h - 52, 18), P("#8FA2D8", 0.5, stroke=4))
                bp = skia.Path.Polygon([skia.Point(hx0 + 70, y0 + h), skia.Point(hx0 + 170, y0), skia.Point(hx0 + 260, y0),
                                        skia.Point(hx0 + 160, y0 + h)], True)
                c.drawPath(bp, P("#FFFFFF", 0.85 * gl))
            c.restore()
        c.restore()
        c.drawLine(cx, y0, cx, y0 + h, P("#FFFFFF", 0.9 * a, stroke=4))
        c.drawRRect(rr(x0, y0, w, h, 34), P(mix("#C7D2FE", GOLD, hot), (0.6 + 0.4 * hot) * a, stroke=3 + 3 * hot))
        self.pill(c, "nolens", cx - w / 4, y0 + 40, 26, "#FFFFFF", a)
        self.pill(c, "polar", cx + w / 4, y0 + 40, 26, "#FFFFFF", a)
        self.pill(c, kind, cx - w / 2 + 34, y0 + h - 24, 28, GOLD, a, align="left")
        if mark > 0.01:
            mx_, my_ = cx + w / 2 - 56, cy + h / 2 - 50
            c.save()
            c.translate(mx_, my_)
            c.scale(e_back(clamp(mark)), e_back(clamp(mark)))
            if kind in ("water", "road"):
                c.drawCircle(0, 0, 34, P("#000000", 0.35, blur=8))
                c.drawCircle(0, 0, 32, rad_paint(-8, -10, 50, [shade(GOOD, 0.3), GOOD, shade(GOOD, -0.28)]))
                c.drawCircle(0, 0, 32, P("#FFFFFF", 0.95, stroke=4))
                ck = skia.Path()
                ck.moveTo(-13, 1)
                ck.lineTo(-4, 10)
                ck.lineTo(14, -9)
                c.drawPath(ck, P("#FFFFFF", 1.0, stroke=8))
            else:
                c.drawCircle(0, 0, 34, P("#000000", 0.35, blur=8))
                c.drawCircle(0, 0, 32, rad_paint(-8, -10, 50, [shade(ORANGE, 0.3), ORANGE, shade(ORANGE, -0.28)]))
                c.drawCircle(0, 0, 32, P("#FFFFFF", 0.95, stroke=4))
                c.drawLine(-14, -6, 14, -6, P("#FFFFFF", 1.0, stroke=7))
                c.drawLine(-14, 8, 14, 8, P("#FFFFFF", 1.0, stroke=7))
            c.restore()
        c.restore()

    def draw_tiles(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        fixing = ph == "fix3"
        kdoor = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
        kwin = e_back(prog(t, T["window"] - 0.15, T["window"] + 0.3)) * (1 - prog(t, s("fix3") - 0.05, s("fix3") + 0.4))
        ydoor = lerp(700.0, 1080.0, e_io(prog(t, s("fix3") + 0.1, s("fix3") + 0.75)))
        kwat = e_back(prog(t, T["water"] - 0.15, T["water"] + 0.3))
        krod = e_back(prog(t, T["roads"] - 0.15, T["roads"] + 0.3))
        self.tile(c, "water", 540, 610, kwat, t, mark=prog(t, T["water"] + 0.35, T["water"] + 0.65))
        self.tile(c, "road", 540, 845, krod, t, mark=prog(t, T["roads"] + 0.35, T["roads"] + 0.65))
        self.tile(c, "window", 540, 990, kwin, t, mark=prog(t, T["window"] + 0.45, T["window"] + 0.75))
        mk = prog(t, T["stays"] + 0.2, T["stays"] + 0.5) if not fixing else 1.0
        self.tile(c, "door", 540, ydoor, kdoor, t, mark=mk, hot=bump(t, T["same"] - 0.1, T["same"] + 1.0) if fixing else 0.0)
        c.restore()
        self.foot(c)

    def ui_tiles(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "shine", s("break3") + 0.1, T["metal"] - 0.2, accent=ORANGE, size=48)
            self.chip(540, 330, "metalwin", T["metal"] - 0.2, T["sideways3"] - 0.2, accent=GOLD, size=42)
            self.chip(540, 330, "notside", T["sideways3"] - 0.2, s("fix3") - 0.1, accent=WARN, size=46)
            self.badge("alert", T["stays"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["stays"], 1.0)
        else:
            self.chip(540, 330, "best", s("fix3") + 0.05, T["door"] - 0.2, accent=GOOD, size=42)
            self.chip(540, 330, "same", T["door"] - 0.2, s("break4") - 0.1, accent=ORANGE, size=42)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: hood (break4, fix4, stat)
    HC = (540.0, 905.0)
    HR = 185.0

    def hood_theta(self, t, ph):
        T = self.T
        if ph == "fix4":
            return 90.0 * e_io(prog(t, T["turn"] - 0.1, T["slowly"] + 0.9))
        if ph == "stat":
            up = e_io(prog(t, T["s1"] - 0.1, T["s2"] + 0.3))
            down = e_io(prog(t, T["weaker"] - 0.3, T["weaker"] + 0.8))
            return 90.0 * up * (1 - down)
        return 0.0

    def draw_hood(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4", "stat"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break4":
            def inner(c_, lx, ly, r, i):
                c_.drawRect(R(lx - r, ly - r, 2 * r, 2 * r), lin_paint(0, ly - r, 0, ly + r, [("#46506C", 1.0), ("#0E1120", 1.0)]))
                c_.drawLine(lx - r * 0.55, ly - r * 0.5, lx - r * 0.1, ly - r * 0.85, P("#FFFFFF", 0.35, stroke=10))
            k1 = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.4))
            k2 = e_back(prog(t, s("break4") + 0.05, s("break4") + 0.55))
            dim = 1 - 0.6 * e_io(prog(t, T["not"] - 0.1, T["not"] + 0.4))
            wob = 3.0 * math.sin(t * 9) * bump(t, T["pair"] - 0.1, T["pair"] + 0.7)
            for yy, kk, aa, tilt in ((760.0, k1, 1.0, wob), (1040.0, k2, dim, -wob)):
                if kk > 0.01:
                    c.save()
                    c.translate(540, yy)
                    c.scale(lerp(0.85, 1.0, clamp(kk)), lerp(0.85, 1.0, clamp(kk)))
                    c.translate(-540, -yy)
                    glasses(c, 540, yy, 120, 270, inner, a=clamp(kk) * aa, tilt=tilt)
                    c.restore()
            q = e_back(prog(t, T["how4"], T["how4"] + 0.3))
            if q > 0.01:
                text(c, "?", 915, 800, 130 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
                text(c, "?", 915, 1080, 130 * q, WARN, "Poppins-Black", a=clamp(q) * dim, stroke_color="#0B0B0B", stroke_w=8)
        else:
            th = self.hood_theta(t, ph)
            gi = 0.05 + 0.95 * math.sin(math.radians(th)) ** 2
            hx, hy, hw, hh = 150.0, 650.0, 780.0, 480.0
            kp = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
            lx, ly = self.HC
            c.save()
            c.translate(540, hy + hh / 2)
            c.scale(lerp(0.9, 1.0, clamp(kp)), lerp(0.9, 1.0, clamp(kp)))
            c.translate(-540, -(hy + hh / 2))
            c.drawRRect(rr(hx - 6, hy + 4, hw + 12, hh + 12, 44), P("#000000", 0.4, blur=18))
            hp = skia.Path()
            hp.addRRect(rr(hx, hy, hw, hh, 40))
            c.save()
            c.clipPath(hp, doAntiAlias=True)
            hood_scene(c, hx, hy, hw, hh, t, glare=1.0)
            c.restore()
            c.drawRRect(rr(hx, hy, hw, hh, 40), P("#FFD5D5", 0.55, stroke=3))
            # the one lens, turning
            lp = skia.Path()
            lp.addCircle(lx, ly, self.HR)
            c.save()
            c.clipPath(lp, doAntiAlias=True)
            hood_scene(c, hx, hy, hw, hh, t, glare=gi)
            c.drawRect(R(lx - self.HR, ly - self.HR, 2 * self.HR, 2 * self.HR), P("#0A0704", 0.22))
            c.save()
            c.translate(lx, ly)
            c.rotate(th)
            for q in range(-6, 7):
                c.drawLine(q * 34.0, -self.HR, q * 34.0, self.HR, P("#FFFFFF", 0.20, stroke=3))
            c.restore()
            c.restore()
            c.drawCircle(lx, ly, self.HR, P("#0A0D1A", 1.0, stroke=24))
            c.drawCircle(lx, ly, self.HR + 11, P("#8FA2D8", 0.55, stroke=3))
            an = math.radians(-135 + th)
            mx_, my_ = lx + math.cos(an) * self.HR, ly + math.sin(an) * self.HR
            add_glow(c, mx_, my_, 50, GOLD, 0.8)
            c.drawCircle(mx_, my_, 12, P(GOLD, 1.0))
            if th > 1.0:
                rr_ = self.HR + 36
                ap = skia.Path()
                ap.addArc(R(lx - rr_, ly - rr_, 2 * rr_, 2 * rr_), -135, th)
                c.drawPath(ap, P(GOLD, 0.95, stroke=8))
            ro = (prog(t, T["lens"], T["lens"] + 0.3) if ph == "fix4" else prog(t, s("stat") + 0.3, s("stat") + 0.6))
            if ro > 0.01:
                text(c, "%d°" % int(round(th)), 540, 706, 54, GOLD, "Poppins-Black", a=ro, stroke_color="#0B0B0B", stroke_w=7)
            c.restore()
        c.restore()
        self.foot(c)

    def ui_hood(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        cam = self.cam_for(ph, tw)
        if ph == "break4":
            self.chip(540, 330, "howknow", s("break4") + 0.1, T["some"] - 0.2, accent=WARN, size=36)
            self.chip(540, 330, "somenot", T["some"] - 0.2, s("fix4") - 0.1, accent=ORANGE, size=48)
            self.badge("alert", T["how4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["how4"], 1.0)
        elif ph == "fix4":
            self.chip(540, 330, "test", s("fix4") + 0.05, T["hood"] - 0.2, accent=GOLD, size=54)
            self.chip(540, 330, "lookhood", T["hood"] - 0.2, T["turn"] - 0.2, accent=CYAN, size=42)
            self.chip(540, 330, "turnlens", T["turn"] - 0.2, s("cta") + 1.0, accent=GOOD, size=44)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)
        else:
            ax, ay = self.to_screen(cam, 540, 800)
            self.label(ax, ay, 800, 640, "stronger", T["stronger"] + 0.1, T["weaker"] - 0.1, accent=ORANGE, size=36)
            self.label(ax, ay, 800, 640, "weaker", T["weaker"] + 0.1, s("closer") - 0.2, accent=GOOD, size=36)

    # ------------------------------------------------------------------ set: phone (tag)
    def draw_phone(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("tag", t))
        kp = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        turn = e_io(prog(t, T["dark4"] - 0.2, T["dark4"] + 0.8)) * (1 - e_io(prog(t, T["tilt"] - 0.1, T["tilt"] + 0.7)))
        th = 90.0 * turn
        bright = math.cos(math.radians(th)) ** 2
        bx, by, bw, bh = 340.0, 490.0, 400.0, 680.0
        c.save()
        c.translate(540, by + bh / 2)
        c.scale(lerp(0.9, 1.0, clamp(kp)), lerp(0.9, 1.0, clamp(kp)))
        c.translate(-540, -(by + bh / 2))
        c.drawRRect(rr(bx - 6, by + 10, bw + 12, bh + 12, 64), P("#000000", 0.45, blur=22))
        c.drawRRect(rr(bx, by, bw, bh, 60), lin_paint(0, by, 0, by + bh, [("#3A4570", 1.0), ("#161B38", 1.0)]))
        c.drawRRect(rr(bx, by, bw, bh, 60), P("#C7D2FE", 0.6, stroke=3))

        def screen(c_, dim=0.0):
            sp = skia.Path()
            sp.addRRect(rr(bx + 20, by + 20, bw - 40, bh - 40, 44))
            c_.save()
            c_.clipPath(sp, doAntiAlias=True)
            c_.drawRect(R(bx + 20, by + 20, bw - 40, bh - 40), lin_paint(0, by, 0, by + bh, [("#38BDF8", 1.0), ("#7C3AED", 1.0)]))
            text(c_, "10:09", 540, by + 130, 72, "#FFFFFF", "Poppins-Black")
            cols = ["#FDE68A", "#FCA5A5", "#A7F3D0", "#BFDBFE", "#F5D0FE", "#FED7AA", "#99F6E4", "#FBCFE8", "#C7D2FE"]
            for q in range(9):
                ix, iy = bx + 70 + (q % 3) * 100, by + 220 + (q // 3) * 110
                c_.drawRRect(rr(ix, iy, 76, 76, 20), P(cols[q], 0.95))
            if dim > 0.01:
                c_.drawRect(R(bx, by, bw, bh), P("#02030A", dim))
            c_.restore()

        screen(c, 0.0)
        # the lens that turns
        lx, ly, lr = 540.0, 720.0, 150.0
        lp = skia.Path()
        lp.addCircle(lx, ly, lr)
        c.save()
        c.clipPath(lp, doAntiAlias=True)
        screen(c, 0.97 * (1 - bright))
        c.save()
        c.translate(lx, ly)
        c.rotate(th)
        for q in range(-5, 6):
            c.drawLine(q * 30.0, -lr, q * 30.0, lr, P("#FFFFFF", 0.20, stroke=3))
        c.restore()
        c.restore()
        c.drawCircle(lx, ly, lr, P("#0A0D1A", 1.0, stroke=22))
        c.drawCircle(lx, ly, lr + 10, P("#8FA2D8", 0.55, stroke=3))
        an = math.radians(-135 + th)
        mx_, my_ = lx + math.cos(an) * lr, ly + math.sin(an) * lr
        add_glow(c, mx_, my_, 46, GOLD, 0.8)
        c.drawCircle(mx_, my_, 11, P(GOLD, 1.0))
        # an update that is not an update
        uk = e_back(prog(t, T["update"] - 0.1, T["update"] + 0.3)) * (1 - prog(t, T["tilt"] - 0.15, T["tilt"] + 0.15))
        if uk > 0.01:
            c.save()
            c.translate(540, 980)
            c.scale(uk, uk)
            c.drawRRect(rr(-60, -60, 120, 120, 28), P("#0A0F2A", 0.9))
            c.drawRRect(rr(-60, -60, 120, 120, 28), P("#C7D2FE", 0.8, stroke=3))
            ap = skia.Path()
            ap.addArc(R(-30, -30, 60, 60), -40, 270)
            c.drawPath(ap, P("#FFFFFF", 1.0, stroke=8))
            hp = skia.Path()
            hp.moveTo(22, -40)
            hp.lineTo(36, -20)
            hp.lineTo(12, -16)
            c.drawPath(hp, P("#FFFFFF", 1.0, stroke=7))
            for sg in (1, -1):
                pa = P("#000000", 0.5, stroke=26)
                c.drawLine(-52, -sg * 52, 52, sg * 52, pa)
            for sg in (1, -1):
                c.drawLine(-52, -sg * 52, 52, sg * 52, P(WARN, 1.0, stroke=16))
            c.restore()
        c.restore()
        c.restore()
        self.foot(c)

    def ui_phone(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "phone", s("tag") + 0.1, T["update"] - 0.2, accent=GOLD, size=46)
        self.chip(540, 330, "notupd", T["update"] - 0.2, T["tilt"] - 0.2, accent=ORANGE, size=46)
        self.chip(540, 330, "tilt", T["tilt"] - 0.2, self.duration + 1, accent=GOOD, size=52)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(3.0, 120.0), -30)]
        ev += [(T["sung"], sfx.whoosh(0.5, False, 301), -8), (T["sung"] + 0.4, sfx.thunk(302), -8), (T["glare"], sfx.pop(303), -6),
               (T["stones"], sfx.pop(304), -6), (T["stones"] + 0.05, sfx.sparkle(0.6, 8, 305), -12)]
        ev += [(T["dimw"], sfx.power_down(0.6, 306), -10), (T["how1"], sfx.womp(), -10), (T["how1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, True, 307), -6), (T["bounce"], sfx.snap(308), -8), (T["lake"], sfx.pop(309), -7),
               (T["road"], sfx.pop(310), -7), (T["sideways"], sfx.pop(311), -5), (T["sideways"] + 0.05, sfx.ding(), -9),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, False, 312), -6), (T["every2"], sfx.riser(0.8, 313), -16),
               (T["how2"], sfx.womp(), -10), (T["how2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["filter"], sfx.thunk(314), -6), (T["filter"] + 0.05, sfx.click(315), -8), (T["passes"], sfx.pop(316), -7),
               (T["stops"], sfx.thud(0.25, 317), -8), (T["fades"], sfx.power_down(0.7, 318), -10),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 319), -6), (T["stays"], sfx.womp(), -10), (T["stays"] + 0.3, sfx.alarm(3, 820.0), -12),
               (T["metal"], sfx.pop(320), -7), (T["window"], sfx.pop(321), -7)]
        ev += [(T["water"], sfx.pop(322), -6), (T["water"] + 0.4, sfx.ding(), -10), (T["roads"], sfx.pop(323), -6),
               (T["roads"] + 0.4, sfx.ding(), -10), (T["door"], sfx.thud(0.3, 324), -7), (T["same"], sfx.womp(), -12),
               (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 325), -6), (T["how4"], sfx.womp(), -10), (T["how4"] + 0.3, sfx.alarm(3, 820.0), -12),
               (T["pair"], sfx.pop(326), -7), (T["not"], sfx.thud(0.25, 327), -8)]
        ev += [(T["test"], sfx.pop(328), -6), (T["hood"], sfx.pop(329), -7), (T["lens"], sfx.thunk(330), -8),
               (T["turn"], sfx.whirr(1.8, 200.0, 320.0, 331), -14), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["wiggles5"], sfx.pop(332), -8), (T["filter5"], sfx.click(333), -8),
               (T["stops5"], sfx.thud(0.25, 334), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6)]
        ev += [(T["s1"] + (T["s2"] - T["s1"] - 0.2) * i / 20.0, sfx.tick(), -22) for i in range(21)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s2"], sfx.whoosh(1.1, True, 97), -10),
               (T["stronger"], sfx.sparkle(0.6, 8, 335), -10), (T["weaker"], sfx.power_down(0.6, 336), -10)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 104), -6), (T["dark4"], sfx.power_down(0.8, 337), -8),
               (T["update"], sfx.womp(), -9), (T["tilt"], sfx.charge_up(0.7), -10)]
        return ev


NAME = "polarized"
EPISODE = Polarized
