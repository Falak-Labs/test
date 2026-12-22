"""Episode 164 - camera autofocus (a camera sees only a flat picture, so it has to work out the distance; the first autofocus cameras
sent out a sound and timed the echo, like a bat, but glass bounces sound back, so through a window they focused on the glass; then
cameras read the picture: a sharp edge has dark next to light, so the lens moves until that gap is biggest, but a blur does not say
which way to go, so the lens hunts back and forth; then cameras compared two views from opposite sides of the lens: if they match
the picture is sharp, if not the gap says which way and how far, but that needed a box of mirrors where one tiny error missed the
subject; so some cameras split each dot of the sensor in two and the halves compare views by themselves; the first mass-produced
autofocus camera came out in 1977 - the researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up cat, no brands.

Sets: view (hook: camera and cat with a "?" between; break1: a flat picture and a roaming focus square; cta; closer: a locked
focus square on the cat), echo (fix1: sound rings out, echo back, a stopwatch, a bat; break2: a glass pane bounces the rings and
the focus lands on the glass), edge (fix2: a dark/light edge sharpens while the lens moves; break3: the lens hunts back and forth),
split (fix3 and reveal: two rays through opposite halves of the lens and two small views that match or show a gap; break4: a box of
mirrors with one mirror a little off, the focus square lands beside the cat), dots (fix4: a sensor whose dots are split in two),
stat (one focus point in 1977, a whole grid today), tag (a sharp wall, a blurred cat, the focus square on the wall).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark
from spamfilter import tdraw, twidth

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
CAM_X, CAM_Y, CAM_S = 215, 930, 1.3
LENS_X = CAM_X + 182 * CAM_S
FUR, FUR2 = "#F59E0B", "#B45309"


def blur_on(c, sigma, a=1.0):
    """Start a layer; everything drawn until c.restore() is blurred by sigma and faded by a."""
    p = skia.Paint()
    p.setAlphaf(clamp(a))
    if sigma > 0.4:
        p.setImageFilter(skia.ImageFilters.Blur(sigma, sigma))
    c.saveLayer(None, p)


def pw(t, keys):
    """Eased piecewise value: keys = [(time, value), ...] in time order."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            return lerp(v0, v1, e_io(prog(t, t0, t1)))
    return keys[-1][1]


# ---------------------------------------------------------------------------------------------- icons
def cat(c, x, y, s=1.0, a=1.0, face=-1, t=0.0, blink=0.0):
    """A sitting cat; (x, y) = bottom centre; it looks right when face = 1 and left when face = -1.  About 250 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    pth = skia.Path()                                                       # tail
    pth.moveTo(-60, -14)
    pth.cubicTo(-140, -10, -160, -90, -120, -130 + 8 * math.sin(t * 3))
    c.drawPath(pth, P(FUR2, a, stroke=24))
    c.drawOval(R(-84, -158, 160, 158), P(FUR, a))                           # body
    for dx in (-30, 0, 30):
        c.drawLine(dx - 6, -150, dx + 4, -110, P(FUR2, 0.8 * a, stroke=9))
    c.drawRRect(rr(26, -86, 32, 86, 14), P(FUR, a))                         # front leg
    c.drawOval(R(18, -22, 52, 24), P("#FDE68A", a))                         # paw
    c.drawCircle(52, -192, 54, P(FUR, a))                                   # head
    poly(c, [(12, -226), (20, -286), (54, -240)], FUR, a)                   # ears
    poly(c, [(60, -240), (88, -286), (96, -224)], FUR, a)
    poly(c, [(22, -236), (26, -270), (46, -244)], "#FBCFE8", 0.9 * a)
    poly(c, [(68, -244), (86, -270), (90, -234)], "#FBCFE8", 0.9 * a)
    for ex in (36, 72):
        c.drawOval(R(ex - 11, -208, 22, 28 * (1 - blink)), P("#ECFCCB", a))
        c.drawOval(R(ex - 4, -206, 8, 24 * (1 - blink)), P("#0B1030", a))
    poly(c, [(60, -178), (74, -178), (67, -168)], "#F472B6", a)
    for dy in (-6, 2, 10):
        c.drawLine(66, -170, 112, -170 + dy * 1.4, P("#FFFFFF", 0.55 * a, stroke=2.5))
        c.drawLine(62, -170, 16, -170 + dy * 1.4, P("#FFFFFF", 0.55 * a, stroke=2.5))
    c.restore()


def slr(c, x, y, s=1.0, face=1, a=1.0, flash=0.0):
    """A camera with a lens barrel; (x, y) = centre of the body; the lens looks right when face = 1.  Front glass at x + 182 s."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    c.drawRRect(rr(-90, -62, 180, 124, 20), P("#334155", a))
    c.drawRRect(rr(-90, -62, 180, 124, 20), P("#CBD5E1", 0.9 * a, stroke=5))
    c.drawRRect(rr(-44, -94, 76, 40, 12), P("#475569", a))
    c.drawRRect(rr(-90, -40, 34, 92, 12), P("#1E293B", a))
    c.drawCircle(52, -76, 8, P("#EF4444", a))
    c.drawRRect(rr(90, -46, 74, 92, 10), P("#1E293B", a))
    c.drawLine(110, -46, 110, 46, P("#475569", a, stroke=4))
    c.drawLine(134, -46, 134, 46, P("#475569", a, stroke=4))
    c.drawRRect(rr(158, -54, 26, 108, 8), P("#0F172A", a))
    c.drawRRect(rr(158, -54, 26, 108, 8), P("#94A3B8", 0.9 * a, stroke=4))
    c.drawOval(R(166, -42, 20, 84), P("#38BDF8", 0.85 * a))
    if flash > 0.01:
        add_glow(c, 184, 0, 90 * flash, "#FFFFFF", 0.6 * flash)
    c.restore()


def lens_shape(c, x, y, h, w, a=1.0, tint="#7DD3FC"):
    """A convex lens seen from the side (a thin vertical lens), centred at (x, y)."""
    pth = skia.Path()
    pth.moveTo(x, y - h / 2)
    pth.quadTo(x + w, y, x, y + h / 2)
    pth.quadTo(x - w, y, x, y - h / 2)
    c.drawPath(pth, P(tint, 0.28 * a))
    c.drawPath(pth, P("#E0F2FE", 0.95 * a, stroke=5))


def bracket(c, x, y, w, h, col, a=1.0, k=1.0, lw=7):
    """Four corner marks of a focus frame, centred at (x, y); k scales it."""
    if a <= 0.01 or k <= 0.01:
        return
    w, h = w * k, h * k
    ln = min(w, h) * 0.28
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        px, py = x + sx * w / 2, y + sy * h / 2
        c.drawLine(px, py, px - sx * ln, py, P("#0B0B0B", 0.6 * a, stroke=lw + 4))
        c.drawLine(px, py, px, py - sy * ln, P("#0B0B0B", 0.6 * a, stroke=lw + 4))
        c.drawLine(px, py, px - sx * ln, py, P(col, a, stroke=lw))
        c.drawLine(px, py, px, py - sy * ln, P(col, a, stroke=lw))


def stopwatch(c, x, y, r, frac, a=1.0, k=1.0):
    if a <= 0.01 or k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawRRect(rr(-12, -r - 26, 24, 22, 6), P("#94A3B8", a))
    c.drawCircle(0, 0, r, P("#0F172A", 0.95 * a))
    c.drawCircle(0, 0, r, P("#E2E8F0", 0.95 * a, stroke=7))
    for i in range(12):
        an = math.radians(i * 30 - 90)
        c.drawLine(math.cos(an) * r * 0.82, math.sin(an) * r * 0.82, math.cos(an) * r * 0.94, math.sin(an) * r * 0.94, P("#94A3B8", a, stroke=4))
    an = math.radians(clamp(frac) * 360 - 90)
    c.drawLine(0, 0, math.cos(an) * r * 0.74, math.sin(an) * r * 0.74, P(GOLD, a, stroke=8))
    c.drawCircle(0, 0, 9, P("#F8FAFC", a))
    c.restore()


def bat(c, x, y, s=1.0, a=1.0, t=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s * (1 + 0.12 * math.sin(t * 9)))
    wing = [(0, -6), (-70, -58), (-150, -34), (-132, -6), (-106, 12), (-80, -2), (-50, 24), (-20, 12)]
    for sx in (1, -1):
        poly(c, [(sx * px, py) for px, py in wing], "#A78BFA", a)
        poly(c, [(sx * px, py) for px, py in wing], "#EDE9FE", 0.9 * a, stroke=3)
    c.drawOval(R(-20, -34, 40, 64), P("#7C3AED", a))
    c.drawCircle(0, -40, 20, P("#7C3AED", a))
    poly(c, [(-18, -50), (-14, -76), (-4, -54)], "#7C3AED", a)
    poly(c, [(18, -50), (14, -76), (4, -54)], "#7C3AED", a)
    c.drawCircle(-7, -42, 4, P("#FEF08A", a))
    c.drawCircle(7, -42, 4, P("#FEF08A", a))
    c.restore()


def photo(c, x, y, w, h, a=1.0, cat_s=0.55, cat_blur=0.0, wall=False, wall_blur=0.0, t=0.0, cat_dx=0.0, show_cat=True):
    """A picture in a white frame, centred at (x, y): a room with a cat (and a brick wall behind it when wall is set)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.drawRRect(rr(-w / 2, -h / 2 + 8, w, h, 16), P("#000000", 0.35 * a, blur=12))
    c.save()
    c.clipRRect(rr(-w / 2, -h / 2, w, h, 16), doAntiAlias=True)
    c.drawRect(R(-w / 2, -h / 2, w, h), lin_paint(0, -h / 2, 0, h / 2, ["#BAE6FD", "#E0F2FE", "#FDE68A"], [0.0, 0.62, 1.0], a))
    if wall:
        blur_on(c, wall_blur, a)
        c.drawRect(R(-w / 2, -h / 2, w, h * 0.82), P("#9A3412", 0.95))
        bw, bh = 70, 34
        for j in range(int(h * 0.82 / bh) + 1):
            for i in range(int(w / bw) + 2):
                bx = -w / 2 + i * bw - (bw / 2 if j % 2 else 0)
                by = -h / 2 + j * bh
                c.drawRect(R(bx + 2, by + 2, bw - 4, bh - 4), P("#C2410C" if (i + j) % 3 else "#B45309", 0.95))
        c.restore()
    c.drawRect(R(-w / 2, h * 0.18, w, h * 0.32), P("#FDE68A", 0.9 * a))
    if show_cat:
        blur_on(c, cat_blur, a)
        cat(c, cat_dx, h / 2 - 16, cat_s, 1.0, face=-1, t=t)
        c.restore()
    c.restore()
    c.drawRRect(rr(-w / 2, -h / 2, w, h, 16), P("#FFFFFF", 0.95 * a, stroke=7))
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class Autofocus(Mix, EpisodeV2):
    BUILD_NO = 164
    LOOK = 3
    FIRST_SET = "view"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "AUTOFOCUS", "ar_sa": "التركيز التلقائي"}
    EMPH = {"en": ["CAMERA", "FAR", "CAT", "FLAT", "SOUND", "ECHO", "BAT", "GLASS", "BOUNCES", "WINDOW", "READ", "EDGES", "DARK", "LIGHT",
                   "GAP", "BLUR", "HUNTS", "OPPOSITE", "MATCH", "SHARP", "MIRRORS", "ERROR", "MISSED", "SPLIT", "HALVES", "COMPARE",
                   "FOLLOW", "FARADAY", "1977", "ANYWHERE", "CONGRATS", "YOURSELF", "STILL", "WALL"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["كاميرتك", "تبعد", "قطتك", "مسطحة", "صوت", "رجوعه", "الخفاش", "الزجاج", "يرجّع", "الشباك",
                                                    "تقرأ", "الحافة", "غامق", "فاتح", "الفرق", "الضبابية", "تروح", "جهتين", "تطابقوا",
                                                    "واضحة", "مرايا", "خطأ", "يضيّع", "قسمت", "لنصين", "يقارنون", "تابعنا", "فاراداي",
                                                    "ألف", "مبروك", "بنفسك", "ولسا", "الجدار"]]}
    KEYS = {"ar_sa": {
        ("hook", "CAMERA"): "كاميرتك", ("hook", "FAR"): "تبعد", ("hook", "CAT"): "قطتك",
        ("break1", "FLAT"): "مسطحة", ("break1", "HOW"): "كيف", ("break1", "FOCUS"): "تركز",
        ("fix1", "SOUND"): "صوت", ("fix1", "ECHO"): "رجوعه", ("fix1", "BAT"): "الخفاش",
        ("break2", "GLASS"): "الزجاج", ("break2", "BOUNCES"): "يرجع", ("break2", "WINDOW"): "الشباك",
        ("fix2", "READ"): "تقرا", ("fix2", "EDGES"): "الحافة", ("fix2", "DARK"): "غامق", ("fix2", "LIGHT"): "فاتح",
        ("fix2", "LENS"): "العدسة", ("fix2", "GAP"): "الفرق",
        ("break3", "BLUR"): "الضبابية", ("break3", "WAY"): "جهة", ("break3", "LENS"): "العدسة", ("break3", "HUNTS"): "تروح",
        ("fix3", "TWO"): "منظرين", ("fix3", "OPPOSITE"): "جهتين", ("fix3", "MATCH"): "تطابقوا", ("fix3", "SHARP"): "واضحة",
        ("fix3", "GAP"): "الفرق", ("fix3", "WAY"): "جهة", ("fix3", "FAR"): "تتحرك",
        ("break4", "MIRRORS"): "مرايا", ("break4", "ERROR"): "خطا", ("break4", "MISSED"): "يضيع", ("break4", "CAT"): "القطة",
        ("fix4", "SPLIT"): "قسمت", ("fix4", "DOT"): "نقطة", ("fix4", "SENSOR"): "الحساس", ("fix4", "HALVES"): "لنصين",
        ("fix4", "COMPARE"): "يقارنون",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "FARADAY"): "فاراداي",
        ("reveal", "COMPARES"): "تقارن", ("reveal", "TWO"): "منظرين", ("reveal", "OPPOSITE"): "جهتين", ("reveal", "GAP"): "الفرق",
        ("reveal", "WAY"): "جهة",
        ("stat", "1977"): "الف", ("stat", "ANYWHERE"): "وسبعين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "STILL"): "ولسا", ("tag", "WALL"): "الجدار", ("tag", "CAT"): "قطتك"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a Faraday cage"),
                   "stat": [("1977", "FIRST MASS-PRODUCED AUTOFOCUS CAMERA"), ("ANY SPOT", "TODAY SOME FOCUS ANYWHERE IN THE PICTURE")],
                   "L": {"name": "AUTOFOCUS", "spot": "YOUR CAMERA HAS NO IDEA", "never": "HOW FAR YOUR CAT IS",
                         "flatc": "IT SEES ONLY A FLAT PICTURE", "howc": "HOW DOES IT KNOW WHERE TO FOCUS?",
                         "soundc": "EARLY CAMERAS SENT OUT A SOUND", "echoc": "AND TIMED THE ECHO", "batc": "LIKE A BAT",
                         "time": "TIME", "dist": "DISTANCE", "echol": "ECHO",
                         "glassc": "GLASS BOUNCES SOUND BACK", "winc": "THROUGH A WINDOW IT FOCUSED ON THE GLASS", "wrong": "WRONG",
                         "glassl": "GLASS",
                         "readc": "CAMERAS READ THE PICTURE", "edgec": "A SHARP EDGE: DARK NEXT TO LIGHT", "lensc": "THE LENS MOVES UNTIL THE GAP IS BIGGEST",
                         "darkl": "DARK", "lightl": "LIGHT", "gapl": "GAP", "sharpl": "SHARPNESS",
                         "blurc": "A BLUR DOES NOT SAY WHICH WAY", "huntc": "SO THE LENS HUNTS BACK AND FORTH", "wayl": "WHICH WAY?",
                         "twoc": "TWO VIEWS FROM OPPOSITE SIDES OF THE LENS", "matchc": "THEY MATCH: SHARP", "gapc": "NO MATCH: THE GAP SAYS WHICH WAY",
                         "viewa": "VIEW 1", "viewb": "VIEW 2", "matchl": "MATCH", "gapl2": "GAP", "movel": "MOVE THIS WAY",
                         "mirrc": "THAT NEEDED A BOX OF MIRRORS", "errc": "ONE TINY ERROR MISSED THE CAT", "mirk": "MIRROR", "misl": "MISSED",
                         "splitc": "SPLIT EACH DOT OF THE SENSOR IN TWO", "halvc": "THE HALVES COMPARE VIEWS BY THEMSELVES",
                         "sensk": "SENSOR", "dotk": "ONE DOT",
                         "rv1": "IT COMPARES TWO VIEWS", "rv2": "FROM OPPOSITE SIDES OF THE LENS", "rv3": "THE GAP SAYS WHICH WAY",
                         "tag1": "IT STILL FOCUSES", "tag2": "ON THE WALL BEHIND YOUR CAT", "one": "ONE POINT", "many": "ANYWHERE",
                         "lensk": "LENS", "flatl": "FLAT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: قفص فاراداي"),
                      "stat": [("1977", "أول كاميرا بتركيز تلقائي بكميات كبيرة")],          # the Arabic line 12 says only the year: one card
                      "L": {"name": "التركيز التلقائي", "spot": "كاميرتك ما تعرف", "never": "كم تبعد عنها قطتك",
                            "flatc": "ما تشوف إلا صورة مسطحة", "howc": "كيف تعرف وين تركّز؟",
                            "soundc": "الكاميرات القديمة ترسل صوت", "echoc": "وتحسب وقت رجوعه", "batc": "مثل الخفاش",
                            "time": "الوقت", "dist": "المسافة", "echol": "الصدى",
                            "glassc": "الزجاج يرجّع الصوت", "winc": "من ورا الشباك ركّزت على الزجاج", "wrong": "غلط", "glassl": "زجاج",
                            "readc": "الكاميرا تقرأ الصورة", "edgec": "الحافة الواضحة: غامق جنب فاتح", "lensc": "تتحرّك العدسة لين يكبر الفرق",
                            "darkl": "غامق", "lightl": "فاتح", "gapl": "الفرق", "sharpl": "الوضوح",
                            "blurc": "الضبابية ما تقول لأي جهة", "huntc": "فالعدسة تروح وترجع", "wayl": "أي جهة؟",
                            "twoc": "منظران من جهتين للعدسة", "matchc": "تطابقوا: الصورة واضحة", "gapc": "ما تطابقوا: الفرق يقول الجهة",
                            "viewa": "منظر 1", "viewb": "منظر 2", "matchl": "تطابق", "gapl2": "الفرق", "movel": "تحرّك هنا",
                            "mirrc": "هذا يحتاج صندوق مرايا", "errc": "خطأ صغير يضيّع القطة", "mirk": "مرآة", "misl": "ضاعت",
                            "splitc": "نقسم كل نقطة في الحساس", "halvc": "والنصين يقارنون بنفسهم",
                            "sensk": "الحساس", "dotk": "نقطة وحدة",
                            "rv1": "تقارن منظرين", "rv2": "من جهتين للعدسة", "rv3": "والفرق يقول لأي جهة",
                            "tag1": "ولسا يركّز", "tag2": "على الجدار اللي ورا قطتك", "one": "نقطة وحدة", "many": "أي مكان",
                            "lensk": "العدسة", "flatl": "مسطحة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "camera": ("hook", "CAMERA", 0.1), "far": ("hook", "FAR", 0.55), "cat": ("hook", "CAT", 0.88),
            "flat": ("break1", "FLAT", 0.3), "how": ("break1", "HOW", 0.55), "focus": ("break1", "FOCUS", 0.85),
            "sound": ("fix1", "SOUND", 0.3), "echo": ("fix1", "ECHO", 0.62), "bat": ("fix1", "BAT", 0.9),
            "glass1": ("break2", "GLASS", 0.1), "bounces": ("break2", "BOUNCES", 0.3), "window": ("break2", "WINDOW", 0.6),
            "read": ("fix2", "READ", 0.1), "edges": ("fix2", "EDGES", 0.25), "dark": ("fix2", "DARK", 0.4), "light": ("fix2", "LIGHT", 0.55),
            "lens2": ("fix2", "LENS", 0.7), "gap2": ("fix2", "GAP", 0.88),
            "blur": ("break3", "BLUR", 0.15), "way": ("break3", "WAY", 0.4), "lens3": ("break3", "LENS", 0.6), "hunts": ("break3", "HUNTS", 0.8),
            "two": ("fix3", "TWO", 0.12), "opposite": ("fix3", "OPPOSITE", 0.28), "match": ("fix3", "MATCH", 0.5),
            "sharp": ("fix3", "SHARP", 0.62), "gap3": ("fix3", "GAP", 0.78), "way3": ("fix3", "WAY", 0.88), "far3": ("fix3", "FAR", 0.97),
            "mirrors": ("break4", "MIRRORS", 0.3), "error": ("break4", "ERROR", 0.6), "missed": ("break4", "MISSED", 0.78),
            "cat4": ("break4", "CAT", 0.95),
            "split": ("fix4", "SPLIT", 0.15), "dot": ("fix4", "DOT", 0.35), "sensor": ("fix4", "SENSOR", 0.5), "halves": ("fix4", "HALVES", 0.7),
            "compare": ("fix4", "COMPARE", 0.88),
            "follow": ("cta", "FOLLOW", 0.1), "faraday": ("cta", "FARADAY", 0.9),
            "compares": ("reveal", "COMPARES", 0.1), "two5": ("reveal", "TWO", 0.25), "opposite5": ("reveal", "OPPOSITE", 0.45),
            "gap5": ("reveal", "GAP", 0.7), "way5": ("reveal", "WAY", 0.85),
            "y1977": ("stat", "1977", 0.45), "anywhere": ("stat", "ANYWHERE", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "still": ("tag", "STILL", 0.3), "wall": ("tag", "WALL", 0.7), "cat7": ("tag", "CAT", 0.92)})
        T["glass2"] = self.w("break2", "GLASS", 0.9, 1)
        chain(T, ["camera", "far", "cat"], 0.5)
        chain(T, ["flat", "how", "focus"], 0.55)
        chain(T, ["sound", "echo", "bat"], 0.6)
        chain(T, ["glass1", "bounces", "window", "glass2"], 0.45)
        chain(T, ["read", "edges", "dark", "light", "lens2", "gap2"], 0.4)
        chain(T, ["blur", "way", "lens3", "hunts"], 0.45)
        chain(T, ["two", "opposite", "match", "sharp", "gap3", "way3", "far3"], 0.4)
        chain(T, ["mirrors", "error", "missed", "cat4"], 0.4)
        chain(T, ["split", "dot", "sensor", "halves", "compare"], 0.45)
        chain(T, ["compares", "two5", "opposite5", "gap5", "way5"], 0.5)
        T["fix1end"] = min(T["bat"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(T["gap2"] + 1.0, s("break3") - 0.5)
        T["fix3end"] = min(T["far3"] + 1.0, s("break4") - 0.5)
        T["fix4end"] = min(T["compare"] + 1.0, e("fix4") - 0.2)
        T["s1"] = max(T["y1977"], s("stat") + 1.0)
        T["s2"] = max(T["anywhere"], T["s1"] + 1.8)
        chain(T, ["still", "wall", "cat7"], 0.55)
        for lab, ph, d in (("break1", "view", 1), ("fix1", "echo", -1), ("break2", "echo", 1), ("fix2", "edge", -1), ("break3", "edge", 1),
                           ("fix3", "split", -1), ("break4", "split", 1), ("fix4", "dots", -1), ("cta", "view", -1), ("reveal", "split", 1),
                           ("stat", "stat", -1), ("closer", "view", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["window"], T["fix2end"]), (T["hunts"], T["fix3end"]), (T["missed"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["bat"], 0.3, 4), (T["glass2"] - 0.1, 0.3, 5), (T["gap2"], 0.3, 4),
                       (T["hunts"] - 0.1, 0.3, 5), (T["far3"], 0.3, 4), (T["missed"] - 0.1, 0.3, 5), (T["compare"], 0.3, 4),
                       (T["way5"], 0.3, 4), (T["s1"], 0.25, 4)] + ([] if self.rtl else [(T["s2"], 0.25, 4)]) + [(T["wall"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: view (hook, break1, cta, closer)
    def draw_view(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "hook":
            kc = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4))
            kcam = e_back(prog(t, T["camera"] - 0.1, T["camera"] + 0.4))
            kd = e_out(prog(t, T["far"] - 0.1, T["far"] + 0.6))
            cat(c, 810, 1150, 1.2 * kc, min(1.0, kc * 1.5), face=-1, t=t, blink=0.0)
            slr(c, CAM_X, CAM_Y, CAM_S * kcam, 1, min(1.0, kcam * 1.5))
            if kd > 0.01:
                x0, x1, y0 = LENS_X + 30, 690, 960
                dsh = P(GOLD, 0.95 * clamp(kd * 2), stroke=6)
                dsh.setPathEffect(skia.DashPathEffect.Make([16, 12], -t * 30))
                c.drawLine(x0, y0, lerp(x0, x1, kd), y0, dsh)
                for xx in (x0, lerp(x0, x1, kd)):
                    c.drawLine(xx, y0 - 22, xx, y0 + 22, P(GOLD, 0.95 * clamp(kd * 2), stroke=7))
                self.q(c, t, T["far"] + 0.3, (LENS_X + 30 + 690) / 2, 890, 150)
            kr = e_back(prog(t, T["cat"] - 0.1, T["cat"] + 0.4))
            if kr > 0.01:
                bracket(c, 745, 935, 170, 150, GOLD, a=1.0, k=1.6 - 0.6 * kr)
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.45))
            slr(c, 150, 930, 0.8 * k, 1, min(1.0, k * 1.5))
            photo(c, 700, 900, 560, 380, min(1.0, k * 1.5), cat_s=0.62, t=t)
            kd = e_out(prog(t, T["flat"] - 0.1, T["flat"] + 0.5))
            if kd > 0.01:                                                   # the flat picture: a thin slab seen from the side
                self.say(c, "flatl", 700, 1150, 36 * clamp(kd), GOLD, a=clamp(kd))
                c.drawRRect(rr(420, 1182, 560 * kd, 14, 7), P(GOLD, 0.9 * clamp(kd)))
            ks = e_back(prog(t, T["how"] - 0.1, T["how"] + 0.4))
            if ks > 0.01:                                                   # a focus frame roams over the picture, looking for a distance
                u = (t - T["how"]) * 1.7
                bx = 700 + 160 * math.sin(u * 1.3) + 40 * math.sin(u * 3.1)
                by = 900 + 60 * math.sin(u * 1.9 + 1.0)
                bracket(c, bx, by, 120, 100, WARN, a=0.95 * clamp(ks), k=ks)
            self.q(c, t, T["how"], 700, 700, 170)
        elif ph == "cta":
            cat(c, 810, 1150, 1.2, 1.0, face=-1, t=t)
            slr(c, CAM_X, CAM_Y, CAM_S, 1, 1.0)
            kf = e_back(prog(t, T["faraday"] - 0.2, T["faraday"] + 0.5))
            if kf > 0.01:                                                   # the cat inside a metal-mesh cage: next build
                c.save()
                c.translate(780, 960)
                c.scale(kf, kf)
                c.drawRRect(rr(-210, -240, 420, 460, 24), P("#CBD5E1", 0.12))
                c.drawRRect(rr(-210, -240, 420, 460, 24), P("#E2E8F0", 0.95, stroke=7))
                for i in range(-5, 6):
                    c.drawLine(i * 38, -240, i * 38, 220, P("#E2E8F0", 0.55, stroke=3))
                for j in range(-5, 6):
                    c.drawLine(-210, j * 40 - 10, 210, j * 40 - 10, P("#E2E8F0", 0.55, stroke=3))
                c.restore()
                star4(c, 590, 740, 0.9 * kf, 0.9)
        else:                                                               # closer: the focus frame locks on the cat's eyes
            km = e_back(prog(t, T["cong2"] - 0.1, T["cong2"] + 0.5))
            cat(c, 810, 1150, 1.2, 1.0, face=-1, t=t, blink=0.6 * (1 if int(t * 1.7) % 5 == 0 else 0))
            slr(c, CAM_X, CAM_Y, CAM_S, 1, 1.0)
            bracket(c, 750, 940, 170 - 20 * km, 150 - 20 * km, GOOD, a=1.0)
            check_mark(c, 940, 760, km, 1.0, size=34, lw=15)
            for dx, dy, ss, ph_ in ((-440, -150, 1.0, 0.0), (440, -190, 0.8, 1.7), (-420, 330, 0.7, 3.1), (420, 330, 0.9, 2.2)):
                star4(c, 540 + dx, 780 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_view(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 50), ("never", T["far"], GOLD, 48)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("flatc", s("break1") + 0.1, CYAN, 48), ("howc", T["how"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: echo (fix1, break2)
    def draw_echo(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "break2"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        cx0, cy0 = LENS_X, CAM_Y                                              # the lens of the camera
        if ph == "fix1":
            k = e_back(prog(t, s("fix1") - 0.1, s("fix1") + 0.45))
            cat(c, 880, 1150, 1.1 * k, min(1.0, k * 1.5), face=-1, t=t)
            slr(c, CAM_X, CAM_Y, CAM_S * k, 1, min(1.0, k * 1.5))
            cat_x = 810
            dt = max(1.0, T["echo"] - T["sound"])
            speed = (cat_x - cx0) / dt
            for i in range(4):                                                # the sound goes out
                r = (t - T["sound"] - 0.25 * i) * speed
                if 0 < r < cat_x - cx0 + 30:
                    c.drawArc(R(cx0 - r, cy0 - r, 2 * r, 2 * r), -36, 72, False, P(CYAN, 0.9 * (1 - r / 520), stroke=9))
            t_hit = T["sound"] + dt
            for i in range(4):                                                # and comes back
                r = (t - t_hit - 0.25 * i) * speed
                if 0 < r < cat_x - cx0:
                    c.drawArc(R(cat_x - r, 1010 - r, 2 * r, 2 * r), 144, 72, False, P(PINK, 0.9 * (1 - r / 420), stroke=9))
            ksw = e_back(prog(t, T["sound"] - 0.2, T["sound"] + 0.3))
            frac = prog(t, T["sound"], t_hit + dt)
            stopwatch(c, 600, 720, 74, frac, min(1.0, ksw * 1.5), k=ksw)
            self.say(c, "time", 600, 855, 30, GOLD, a=clamp(ksw))
            kd = e_out(prog(t, t_hit + dt, t_hit + dt + 0.7))
            if kd > 0.01:                                                     # the time becomes a distance
                y0 = 1210
                c.drawLine(cx0, y0, lerp(cx0, cat_x, kd), y0, P(GOLD, 0.95, stroke=6))
                for xx in (cx0, lerp(cx0, cat_x, kd)):
                    c.drawLine(xx, y0 - 18, xx, y0 + 18, P(GOLD, 0.95, stroke=7))
                self.say(c, "dist", 600, y0 - 28, 32, GOLD, a=clamp(kd))
            kb = e_back(prog(t, T["bat"] - 0.1, T["bat"] + 0.4))
            if kb > 0.01:
                bat(c, 900, 690, 0.8 * kb, min(1.0, kb * 1.5), t)
                for i in range(2):
                    r = ((t * 0.9 + 0.5 * i) % 1.0) * 120
                    c.drawArc(R(850 - r, 700 - r, 2 * r, 2 * r), 140, 90, False, P("#C4B5FD", 0.8 * (1 - r / 120) * clamp(kb), stroke=6))
        else:
            kin = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.45))
            kg = e_back(prog(t, T["glass1"] - 0.3, T["glass1"] + 0.3))
            gl2 = e_out(prog(t, T["glass2"] - 0.3, T["glass2"] + 0.6))
            blur_on(c, 9 * gl2)
            cat(c, 880, 1150, 1.1 * kin, min(1.0, kin * 1.5), face=-1, t=t)
            c.restore()
            slr(c, CAM_X, CAM_Y, CAM_S * kin, 1, min(1.0, kin * 1.5))
            gx = 630
            if kg > 0.01:                                                     # a pane of glass
                c.save()
                c.translate(gx, 930)
                c.scale(1.0, kg)
                c.drawRRect(rr(-22, -240, 44, 480, 14), P("#BAE6FD", 0.22))
                c.drawRRect(rr(-22, -240, 44, 480, 14), P("#E0F2FE", 0.95, stroke=6))
                c.drawLine(-8, -200, -8, -80, P("#FFFFFF", 0.5, stroke=5))
                c.restore()
                self.say(c, "glassl", gx, 1205, 34, CYAN, a=clamp(kg))
            for i in range(3):                                                # the rings hit the glass and bounce straight back
                u = (t - T["glass1"] - 0.3 * i) * 380
                if 0 < u < gx - cx0:
                    c.drawArc(R(cx0 - u, cy0 - u, 2 * u, 2 * u), -36, 72, False, P(CYAN, 0.9 * (1 - u / 520), stroke=9))
                u2 = (t - T["bounces"] - 0.3 * i) * 380
                if kg > 0.5 and 0 < u2 < gx - cx0:
                    c.drawArc(R(gx - u2, 930 - u2, 2 * u2, 2 * u2), 144, 72, False, P(PINK, 0.9 * (1 - u2 / 420), stroke=9))
            kf = e_back(prog(t, T["glass2"] - 0.2, T["glass2"] + 0.4))
            if kf > 0.01:                                                     # the focus frame sits on the glass
                bracket(c, gx, 930, 150, 300, WARN, a=0.95 * clamp(kf), k=kf)
                xmark(c, 880, 800, e_back(prog(t, T["glass2"] + 0.2, T["glass2"] + 0.6)), 1.0, size=26, lw=10)
                self.say(c, "wrong", 880, 740, 40, WARN, a=clamp(prog(t, T["glass2"] + 0.2, T["glass2"] + 0.6)))
        c.restore()
        self.foot(c)

    def ui_echo(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("soundc", s("fix1") + 0.1, CYAN, 46), ("echoc", T["echo"] - 0.2, GOLD, 48), ("batc", T["bat"] - 0.2, PINK, 52)],
                     s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("glassc", s("break2") + 0.1, CYAN, 46), ("winc", T["window"] - 0.2, WARN, 38)], s("fix2") - 0.1)
            self.badge("alert", T["glass2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["glass2"], 1.0)

    # ------------------------------------------------------------------ set: edge (fix2, break3)
    def _edge_pic(self, c, x, y, w, h, blur, a=1.0):
        """A picture of a dark shape next to a light one; blur is the width in pixels of the soft border."""
        c.save()
        c.translate(x - w / 2, y - h / 2)
        c.clipRRect(rr(0, 0, w, h, 14), doAntiAlias=True)
        mid = w * 0.5
        b = max(blur, 1.5)
        c.drawRect(R(0, 0, mid - b, h), P("#1E293B", a))
        c.drawRect(R(mid + b, 0, w - mid - b, h), P("#E2E8F0", a))
        c.drawRect(R(mid - b, 0, 2 * b, h), lin_paint(mid - b, 0, mid + b, 0, ["#1E293B", "#E2E8F0"], None, a))
        for j in range(5):                                                   # a little texture so it looks like a picture
            c.drawRRect(rr(w * 0.1, h * 0.12 + j * h * 0.17, w * 0.28 - (j % 2) * 40, 14, 7), P("#475569", 0.8 * a))
            c.drawRRect(rr(w * 0.58, h * 0.12 + j * h * 0.17, w * 0.28 - (j % 2) * 40, 14, 7), P("#CBD5E1", 0.8 * a))
        c.restore()
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 14), P("#FFFFFF", 0.95 * a, stroke=6))

    def _profile(self, c, x, y, w, h, blur, a=1.0, hot=0.0):
        """Brightness along a line across the edge: a step; the softer the picture the gentler the slope."""
        glass(c, x, y, w, h, r=20, a=a)
        c.save()
        c.translate(x, y)
        pts = []
        mid, b = w * 0.5, max(blur, 2.0) * (w / 440.0) * 2.2
        for i in range(61):
            px = 24 + (w - 48) * i / 60.0
            u = clamp((px - (mid - b)) / (2 * b))
            u = u * u * (3 - 2 * u)
            pts.append((px, lerp(h - 40, 40, u)))
        pth = skia.Path()
        pth.moveTo(*pts[0])
        for pp in pts[1:]:
            pth.lineTo(*pp)
        c.drawPath(pth, P(CYAN, a, stroke=7))
        sl = max(0.0, 1.0 - blur / 60.0)
        c.drawLine(mid, 28, mid, h - 28, P(GOLD, 0.45 * a, stroke=3))
        c.restore()
        return sl

    def draw_edge(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix2", "break3"):
            ph = "fix2"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "fix2":
            k = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.45))
            blur = pw(t, [(s("fix2"), 62.0), (T["lens2"] - 0.2, 62.0), (T["gap2"] + 0.2, 3.0)])
            lens_dx = pw(t, [(T["lens2"] - 0.3, -70.0), (T["lens2"] + 0.3, -70.0), (T["gap2"] + 0.2, 70.0)])
            self._edge_pic(c, 300, 880, 460, 360, blur * (460 / 440.0) * 0.5, min(1.0, k * 1.5))
            sl = self._profile(c, 580, 700, 440, 320, blur, min(1.0, k * 1.5))
            ke = e_out(prog(t, T["edges"] - 0.1, T["edges"] + 0.5))
            if ke > 0.01:                                                     # the edge, picked out
                add_glow(c, 300, 880, 120, GOLD, 0.35 * ke * (0.7 + 0.3 * math.sin(t * 8)))
                c.drawLine(300, 710, 300, 1050, P(GOLD, 0.95 * ke, stroke=6))
            kd = e_back(prog(t, T["dark"] - 0.1, T["dark"] + 0.35))
            kl = e_back(prog(t, T["light"] - 0.1, T["light"] + 0.35))
            self.say(c, "darkl", 185, 664, 34 * kd, "#94A3B8", a=clamp(kd))
            self.say(c, "lightl", 415, 664, 34 * kl, "#E2E8F0", a=clamp(kl))
            kz = e_back(prog(t, T["lens2"] - 0.2, T["lens2"] + 0.4))
            if kz > 0.01:                                                     # the lens slides until the picture is sharp
                lens_shape(c, 300 + lens_dx, 1130, 130 * kz, 34, min(1.0, kz * 1.5))
                c.drawLine(210, 1130, 390, 1130, P("#64748B", 0.8 * clamp(kz), stroke=4))
            kg = e_out(prog(t, T["gap2"] - 0.3, T["gap2"] + 0.5))
            bar = 0.15 + 0.85 * clamp(1 - blur / 62.0)
            c.drawRRect(rr(580, 1070, 440, 26, 13), P("#0F172A", 0.9 * clamp(k)))
            c.drawRRect(rr(580, 1070, 440 * bar, 26, 13), P(mix(WARN, GOOD, bar), 0.95 * clamp(k)))
            self.say(c, "sharpl", 800, 1130, 30, "#E2E8F0", a=clamp(k))
            if kg > 0.01:                                                     # the gap at its biggest: a bracket over the step
                gx = 580 + 220
                c.drawLine(gx + 120, 740, gx + 120, 980, P(GOLD, 0.95 * kg, stroke=6))
                for yy in (740, 980):
                    c.drawLine(gx + 106, yy, gx + 134, yy, P(GOLD, 0.95 * kg, stroke=6))
                self.say(c, "gapl", gx + 90, 870, 34, GOLD, a=clamp(kg), align="right")
                check_mark(c, 960, 770, kg, 1.0, size=26, lw=12)
        else:
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.45))
            ph_ = (t - s("break3")) * 1.5
            blur = 38.0 + 16.0 * math.sin(ph_ * 2.2) * clamp((t - T["lens3"]) * 2 + 1.0)
            self._edge_pic(c, 300, 880, 460, 360, blur * 0.5, min(1.0, k * 1.5))
            self._profile(c, 580, 700, 440, 320, blur, min(1.0, k * 1.5))
            kz = e_back(prog(t, T["lens3"] - 0.2, T["lens3"] + 0.4))
            hx = 300 + 90 * math.sin((t - T["lens3"]) * 3.2) * clamp((t - T["lens3"]) * 3)
            lens_shape(c, hx if kz > 0 else 300, 1130, 130 * max(kz, 0.01), 34, min(1.0, kz * 1.5))
            c.drawLine(190, 1130, 410, 1130, P("#64748B", 0.8 * clamp(kz), stroke=4))
            if kz > 0.01:
                for sd in (-1, 1):
                    poly(c, [(300 + sd * 130, 1130), (300 + sd * 160, 1112), (300 + sd * 160, 1148)], WARN, 0.95 * clamp(kz))
            kw = e_back(prog(t, T["way"] - 0.1, T["way"] + 0.4))
            if kw > 0.01:
                self.say(c, "wayl", 300, 1230, 40 * kw, WARN, a=clamp(kw))
            self.q(c, t, T["way"], 640, 640, 150)
            bar = 0.15 + 0.2 * (0.5 + 0.5 * math.sin(ph_ * 4.4))
            c.drawRRect(rr(580, 1070, 440, 26, 13), P("#0F172A", 0.9 * clamp(k)))
            c.drawRRect(rr(580, 1070, 440 * bar, 26, 13), P(WARN, 0.95 * clamp(k)))
            self.say(c, "sharpl", 800, 1130, 30, "#E2E8F0", a=clamp(k))
        c.restore()
        self.foot(c)

    def ui_edge(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.seq([("readc", s("fix2") + 0.1, CYAN, 50), ("edgec", T["edges"] - 0.1, GOLD, 42), ("lensc", T["lens2"] - 0.2, GOOD, 42)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.seq([("blurc", s("break3") + 0.1, CYAN, 46), ("huntc", T["lens3"] - 0.2, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["hunts"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["hunts"], 1.0)

    # ------------------------------------------------------------------ set: split (fix3, break4, reveal)
    def _rays(self, c, t, kk, sx, hot=1.0):
        """A point of light, a lens, the sensor line at sx, two rays through opposite halves of the lens, and the two small views.
        Returns the vertical offset between the two ray hits (0 = they match)."""
        Ox, Oy, Lx, Fx = 130, 900, 450, 740
        lens_shape(c, Lx, Oy, 330 * kk, 46, min(1.0, kk * 1.5))
        c.drawCircle(Ox, Oy, 14 * kk, P("#FEF08A", min(1.0, kk * 1.5)))
        add_glow(c, Ox, Oy, 60 * kk, "#FEF08A", 0.5)
        self.say(c, "lensk", Lx, 722, 30, CYAN, a=clamp(kk))
        f = (sx - Lx) / float(Fx - Lx)
        y1 = (Oy - 120) + 120 * f
        y2 = (Oy + 120) - 120 * f
        for yy, col in ((Oy - 120, CYAN), (Oy + 120, PINK)):
            c.drawLine(Ox, Oy, Lx, yy, P(col, 0.8 * clamp(kk), stroke=5))
        c.drawLine(Lx, Oy - 120, sx, y1, P(CYAN, 0.95 * clamp(kk), stroke=6))
        c.drawLine(Lx, Oy + 120, sx, y2, P(PINK, 0.95 * clamp(kk), stroke=6))
        c.drawRRect(rr(sx - 8, Oy - 190, 16, 380, 6), P("#E2E8F0", 0.95 * clamp(kk)))
        c.drawCircle(sx, y1, 11, P(CYAN, clamp(kk)))
        c.drawCircle(sx, y2, 11, P(PINK, clamp(kk)))
        return y2 - y1

    def _views(self, c, t, kk, gap, tm=None):
        """Two small views side by side; the dot in each sits where its ray lands. They coincide when gap = 0."""
        match = abs(gap) < 6
        for i, (cx, col, key) in enumerate(((330, CYAN, "viewa"), (750, PINK, "viewb"))):
            c.drawRRect(rr(cx - 150, 1130, 300, 110, 14), P("#0F172A", 0.9 * clamp(kk)))
            c.drawRRect(rr(cx - 150, 1130, 300, 110, 14), P(GOOD if match else "#64748B", 0.95 * clamp(kk), stroke=5))
            off = (gap / 2.0) * (1 if i == 1 else -1) * 0.7
            c.drawLine(cx, 1140, cx, 1230, P("#475569", 0.8 * clamp(kk), stroke=3, ))
            c.drawCircle(cx + off, 1185, 14, P(col, clamp(kk)))
            self.say(c, key, cx, 1112, 26, col, a=clamp(kk))

    def draw_split(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix3", "break4", "reveal"):
            ph = "fix3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        Lx, Fx = 450, 740
        if ph == "fix3":
            kk = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.45))
            sx = pw(t, [(s("fix3"), Fx + 150), (T["match"] - 0.8, Fx + 150), (T["match"] + 0.1, Fx), (T["gap3"] - 0.6, Fx), (T["gap3"] + 0.2, Fx + 130)])
            gap = self._rays(c, t, kk, sx)
            self._views(c, t, kk, gap)
            kmt = e_back(prog(t, T["match"] - 0.1, T["match"] + 0.4)) * (1 - prog(t, T["gap3"] - 0.6, T["gap3"] - 0.2))
            if kmt > 0.01:
                self.say(c, "matchl", 740, 690, 40 * kmt, GOOD, a=clamp(kmt))
                check_mark(c, 860, 676, kmt, 1.0, size=22, lw=11)
            kg = e_back(prog(t, T["gap3"] - 0.1, T["gap3"] + 0.4))
            if kg > 0.01:                                                     # no match: an arrow says which way and how far
                x0, x1 = sx, Fx
                yy = 760
                c.drawLine(x0, yy, x1, yy, P(GOLD, 0.95 * clamp(kg), stroke=7))
                poly(c, [(x1 + 4, yy - 16), (x1 - 26, yy), (x1 + 4, yy + 16)], GOLD, 0.95 * clamp(kg))
                self.say(c, "gapl2", (x0 + x1) / 2, yy - 24, 30, GOLD, a=clamp(kg))
            kw = e_back(prog(t, T["way3"] - 0.1, T["way3"] + 0.4))
            if kw > 0.01:
                self.say(c, "movel", 760, 668, 34 * kw, GOLD, a=clamp(kw))
        elif ph == "reveal":
            kk = e_back(prog(t, s("reveal") - 0.1, s("reveal") + 0.45))
            sx = pw(t, [(s("reveal"), Fx + 150), (T["way5"] - 0.1, Fx + 150), (T["way5"] + 1.0, Fx)])
            gap = self._rays(c, t, kk, sx)
            self._views(c, t, kk, gap)
            kg = e_back(prog(t, T["gap5"] - 0.1, T["gap5"] + 0.4))
            if kg > 0.01 and abs(gap) > 6:
                x0, x1, yy = sx, Fx, 770
                c.drawLine(x0, yy, x1, yy, P(GOLD, 0.95 * clamp(kg), stroke=7))
                poly(c, [(x1 + 4, yy - 16), (x1 - 26, yy), (x1 + 4, yy + 16)], GOLD, 0.95 * clamp(kg))
                self.say(c, "gapl2", (x0 + x1) / 2, yy - 24, 30, GOLD, a=clamp(kg))
            if abs(gap) <= 6 and t > T["way5"]:
                check_mark(c, 880, 780, e_back(prog(t, T["way5"] + 0.8, T["way5"] + 1.2)), 1.0, size=28, lw=13)
        else:                                                                 # break4: a box of mirrors
            k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.45))
            ke = e_back(prog(t, T["error"] - 0.1, T["error"] + 0.4))
            kmiss = e_back(prog(t, T["missed"] - 0.1, T["missed"] + 0.4))
            c.save()
            c.translate(0, 0)
            c.drawRRect(rr(190, 700, 400, 470, 24), P("#334155", 0.95 * clamp(k)))
            c.drawRRect(rr(190, 700, 400, 470, 24), P("#CBD5E1", 0.9 * clamp(k), stroke=5))
            c.drawRRect(rr(80, 800, 130, 270, 14), P("#1E293B", 0.95 * clamp(k)))
            c.drawRRect(rr(80, 800, 130, 270, 14), P("#94A3B8", 0.9 * clamp(k), stroke=4))
            c.restore()
            a_ = clamp(k)
            # main mirror and the little mirror below it (a little off after the error)
            c.drawLine(300, 990, 380, 890, P("#E2E8F0", a_, stroke=12))
            ang = 8 * ke
            c.save()
            c.translate(410, 1040)
            c.rotate(-ang)
            c.drawLine(-36, 22, 36, -22, P("#E2E8F0", a_, stroke=10))
            c.restore()
            c.drawRRect(rr(380, 1100, 90, 30, 6), P("#475569", a_))
            self.say(c, "mirk", 460, 760, 28, CYAN, a=a_)
            dsh = P(CYAN, 0.9 * a_, stroke=5)
            dsh.setPathEffect(skia.DashPathEffect.Make([14, 10], -t * 40))
            ex = 410 + 56 * ke
            c.drawLine(110, 930, 340, 930, dsh)
            c.drawLine(340, 930, 410, 1020, dsh)
            c.drawLine(410, 1020, ex + 14, 1100 + 4, dsh)
            c.drawCircle(ex + 14, 1100, 10, P(WARN if ke > 0.5 else GOOD, a_))
            # the picture: the focus frame lands next to the cat
            photo(c, 830, 890, 360, 300, a_, cat_s=0.5, t=t)
            fx = lerp(840, 950, ke)
            bracket(c, fx, 880, 110, 110, WARN if ke > 0.4 else GOOD, a=a_ * 0.95)
            if kmiss > 0.01:
                self.say(c, "misl", 830, 1090, 38 * clamp(kmiss), WARN, a=clamp(kmiss))
                xmark(c, 950, 800, kmiss, 1.0, size=22, lw=9)
        c.restore()
        self.foot(c)

    def ui_split(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix3":
            self.seq([("twoc", s("fix3") + 0.1, CYAN, 40), ("matchc", T["match"] - 0.2, GOOD, 48), ("gapc", T["gap3"] - 0.2, GOLD, 40)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)
        elif ph == "break4":
            self.seq([("mirrc", s("break4") + 0.1, CYAN, 48), ("errc", T["error"] - 0.2, WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["missed"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["missed"], 1.0)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 50), ("rv2", T["opposite5"] - 0.2, GOLD, 42), ("rv3", T["gap5"] - 0.2, PINK, 46)],
                     s("stat") - 0.1)
            self.badge("check", T["way5"] + 1.0, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: dots (fix4)
    def draw_dots(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix4", t))
        k = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.45))
        gx, gy, cw, ch = 189, 620, 78, 44                                     # the sensor: a grid of dots
        c.drawRRect(rr(gx - 18, gy - 18, 9 * cw + 36, 6 * ch + 36, 18), P("#0F172A", 0.95 * clamp(k)))
        c.drawRRect(rr(gx - 18, gy - 18, 9 * cw + 36, 6 * ch + 36, 18), P("#94A3B8", 0.9 * clamp(k), stroke=4))
        self.say(c, "sensk", 540, gy + 6 * ch + 52, 30, "#E2E8F0", a=clamp(k))
        kall = e_io(prog(t, T["compare"] - 0.1, T["compare"] + 1.0))
        for j in range(6):
            for i in range(9):
                x, y = gx + i * cw, gy + j * ch
                is_one = (i, j) == (6, 2)
                kk = clamp(k * 3 - (i + j) * 0.12)
                c.drawRRect(rr(x + 4, y + 4, cw - 8, ch - 8, 8), P("#1E293B", 0.95 * kk))
                c.drawRRect(rr(x + 4, y + 4, cw - 8, ch - 8, 8), P("#475569", 0.9 * kk, stroke=2))
                if kall > 0.01 and not is_one:
                    d = clamp(kall * 2.2 - (i + j) * 0.12)
                    c.drawLine(x + cw / 2, y + 8, x + cw / 2, y + ch - 8, P(GOOD, 0.9 * d, stroke=3))
                    c.drawRRect(rr(x + 6, y + 6, cw - 12, ch - 12, 6), P(GOOD, 0.14 * d))
        ksp = e_back(prog(t, T["split"] - 0.1, T["split"] + 0.4))
        kz = e_io(prog(t, T["dot"] - 0.2, T["dot"] + 0.6))
        cx1, cy1 = 540, 1090
        if kz > 0.01:                                                         # one dot: a ring and its enlarged picture
            x, y = gx + 6 * cw + cw / 2, gy + 2 * ch + ch / 2
            c.drawRRect(rr(x - cw / 2 + 2, y - ch / 2 + 2, cw - 4, ch - 4, 8), P(GOLD, 0.95 * kz, stroke=6))
            c.drawLine(x, y + ch / 2, cx1 + 90, cy1 - 118 * kz, P(GOLD, 0.7 * kz, stroke=4))
            c.save()
            c.translate(cx1, cy1)
            c.scale(kz, kz)
            c.drawRRect(rr(-190, -115, 380, 230, 22), P("#0F172A", 0.97))
            c.drawRRect(rr(-190, -115, 380, 230, 22), P(GOLD, 0.95, stroke=6))
            for x_, col in ((-150, CYAN), (4, PINK)):
                c.drawRRect(rr(x_, -85, 146, 170, 12), P(mix("#1E293B", col, 0.15 + 0.4 * ksp), 0.95))
            c.drawLine(0, -95, 0, 95, P("#F8FAFC", 0.95 * ksp, stroke=5))
            c.restore()
            self.say(c, "dotk", cx1, cy1 + 150, 28, GOLD, a=clamp(kz))
        kh = e_back(prog(t, T["halves"] - 0.1, T["halves"] + 0.4))
        kc = e_back(prog(t, T["compare"] - 0.2, T["compare"] + 0.4))
        if kh > 0.01 and kz > 0.5:                                            # light from opposite sides lands on each half
            for sd, col in ((-1, CYAN), (1, PINK)):
                c.drawLine(cx1 + sd * 330, cy1 - 40, cx1 + sd * 100, cy1, P(col, 0.9 * clamp(kh), stroke=6))
                poly(c, [(cx1 + sd * 100, cy1), (cx1 + sd * 128, cy1 - 14), (cx1 + sd * 128, cy1 + 14)], col, 0.9 * clamp(kh))
        if kc > 0.01 and kz > 0.5:
            c.drawLine(cx1 - 60, cy1 - 12, cx1 + 60, cy1 - 12, P(GOOD, 0.95 * kc, stroke=8))
            c.drawLine(cx1 - 60, cy1 + 12, cx1 + 60, cy1 + 12, P(GOOD, 0.95 * kc, stroke=8))
        c.restore()
        self.foot(c)

    def ui_dots(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("splitc", s("fix4") + 0.1, CYAN, 42), ("halvc", T["halves"] - 0.2, GOLD, 40)], s("cta") - 0.12)
        self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        photo(c, 540, 900, 800, 540, min(1.0, k * 1.5), cat_s=0.9, t=t)
        k1 = e_back(prog(t, s("stat") + 0.3, s("stat") + 0.8))
        bracket(c, 590, 760, 170, 150, GOLD, a=clamp(k1 * 1.5), k=k1)           # 1977: one focus point
        many = not self.rtl                                                      # the Arabic line says only the year: no "anywhere" part
        ao = clamp(k1) * (1 - (prog(t, T["anywhere"] - 0.3, T["anywhere"]) if many else 0.0))
        c.drawRRect(rr(812 - 110, 775 - 30, 220, 52, 26), P("#0B1220", 0.82 * ao))        # a label to the right of the bracket
        self.say(c, "one", 812, 775, 32, GOLD, a=ao)
        ka = prog(t, T["anywhere"] - 0.2, T["anywhere"] + 1.4) if many else 0.0   # today: points everywhere
        if ka > 0.01:
            for j in range(6):
                for i in range(9):
                    d = clamp(ka * 2.5 - (i + j) * 0.12)
                    if d <= 0:
                        continue
                    x, y = 540 - 330 + i * 82.5, 900 - 210 + j * 84
                    bracket(c, x, y, 54, 54, GOOD, a=0.95 * d, k=e_back(d), lw=4)
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        photo(c, 540, 900, 820, 560, min(1.0, k * 1.5), cat_s=0.95, cat_blur=8.0, wall=True, wall_blur=0.0, t=t, cat_dx=120)
        kb = e_back(prog(t, T["wall"] - 0.2, T["wall"] + 0.4))
        bracket(c, 330, 760, 140, 120, GOOD, a=clamp(kb * 1.5), k=lerp(1.6, 1.0, kb))
        kc = e_back(prog(t, T["cat7"] - 0.1, T["cat7"] + 0.4))
        if kc > 0.01:
            xmark(c, 780, 780, kc, 1.0, size=22, lw=9)
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["wall"] - 0.2, GOOD, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["camera"], sfx.pop(5), -6), (T["far"], sfx.snap(6), -6),
              (T["cat"], sfx.sparkle(0.8, 8, 7), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["flat"], sfx.pop(25), -6), (T["how"], sfx.womp(), -10),
               (T["how"] + 0.3, sfx.alarm(3, 820.0), -12), (T["how"] + 0.5, sfx.tick(), -10), (T["how"] + 1.0, sfx.tick(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["sound"], sfx.pop(31), -6), (T["sound"] + 0.1, sfx.riser(0.8, 32), -16),
               (T["echo"], sfx.pop(33), -6), (T["echo"] + 0.3, sfx.tick(), -10), (T["bat"], sfx.pop(34), -6),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 37), -6), (T["glass1"], sfx.pop(38), -6), (T["window"], sfx.thunk(39), -6),
               (T["glass2"], sfx.womp(), -10), (T["glass2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["read"], sfx.pop(46), -6), (T["edges"], sfx.pop(47), -6),
               (T["dark"], sfx.pop(48), -8), (T["light"], sfx.pop(49), -8), (T["lens2"], sfx.hiss(0.7, 50), -14),
               (T["gap2"], sfx.pop(51), -4), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 52), -6), (T["blur"], sfx.pop(53), -6), (T["way"], sfx.pop(54), -6)]
        ev += [(T["lens3"] + 0.35 * i, sfx.tick(), -10) for i in range(5)]
        ev += [(T["hunts"], sfx.womp(), -10), (T["hunts"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 56), -6), (T["two"], sfx.pop(57), -6), (T["opposite"], sfx.pop(58), -6),
               (T["match"], sfx.pop(59), -6), (T["sharp"], sfx.ding(), -8), (T["gap3"], sfx.pop(60), -6), (T["way3"], sfx.pop(61), -6),
               (T["far3"], sfx.pop(62), -6), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["mirrors"], sfx.pop(64), -6), (T["error"], sfx.thunk(65), -6),
               (T["missed"], sfx.womp(), -10), (T["missed"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 66), -6), (T["split"], sfx.click(67), -2), (T["dot"], sfx.pop(68), -6),
               (T["sensor"], sfx.pop(69), -8), (T["halves"], sfx.pop(70), -6), (T["compare"], sfx.pop(71), -4),
               (T["compare"] + 0.1, sfx.sparkle(0.9, 12, 72), -9), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["faraday"], sfx.thunk(94), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["compares"], sfx.pop(96), -6), (T["two5"], sfx.pop(97), -6),
               (T["opposite5"], sfx.pop(98), -6), (T["gap5"], sfx.pop(99), -6), (T["way5"], sfx.whoosh(0.6, False, 100), -10),
               (T["way5"] + 1.0, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 103), -6), (T["s1"], sfx.pop(198), -3)]
        if not self.rtl:
            ev += [(T["s2"], sfx.pop(199), -3)] + [(T["anywhere"] + 0.08 * i, sfx.tick(), -16) for i in range(12)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["still"], sfx.pop(105), -6), (T["wall"], sfx.click(106), -4),
               (T["wall"] + 0.05, sfx.sparkle(0.9, 12, 107), -9), (T["cat7"], sfx.womp(), -10), (T["cat7"] + 0.3, sfx.ding(), -8)]
        return ev


NAME = "autofocus"
EPISODE = Autofocus
