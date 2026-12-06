"""Episode 157 - stud finder (a small yellow box finds the wooden studs hidden behind a wall: the first boxes used a magnet that
only finds the nails, so nobody knew where the wood ends; the next ones make a tiny electric field, and wood changes it more than
air does, so the box reads the edges of the stud; walls differ, so you start on a spot with no wood, press the button, slide
along and mark where it beeps; some boxes use radar and also find pipes and live wires; studs sit 16 or 24 inches apart).
v2 look, look-3 finish.  A made-up wall, box, hand, shelf and level: no brand, no faces.

Sets: wall (hook: the box finds the wood inside the wall; break1: the wall looks blank; cta; reveal: the field is stronger over
wood; closer), magnet (fix1: nails light up under a magnet), scan (break2: a magnet shows only the nail, the stud's ends are
"?"; fix2: the field reading rises over the wood and shows both edges), calib (break3: the box's edge is an inch off; fix3: start
on a blank spot, press, slide, mark where it beeps), radar (break4: an old wall hides more than wood; fix4: radar waves show a
pipe and a live wire), stat (16 or 24 inches between studs), shelf (tag: the shelf still hangs crooked).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from plasmaball import eye_icon, xmark, alert_tri, finger  # noqa: F401  (small drawing helpers shared with the plasma ball scene)
from shampoo import star4  # noqa: F401

WOOD, WOOD_D, WOOD_L = "#D9A066", "#8F5E2F", "#F6D2A2"
GOLD, GREEN, CYAN, BLUE, VIO, PINK, ORANGE, REDG = "#FBBF24", "#34D399", "#7DD3FC", "#60A5FA", "#A78BFA", "#F472B6", "#FB923C", "#FF4D5E"
SX = (250, 540, 830)                    # the three studs of the main wall (centres)
SW = 110                                # stud width on screen
CRACKS = (((170, 560), (215, 610), (196, 668), (250, 722)), ((830, 930), (782, 985), (800, 1040), (742, 1100)),
          ((420, 1090), (468, 1050), (452, 998)), ((700, 520), (676, 568), (712, 610)))


# ---------------------------------------------------------------------------------------------- the wall
def wall_panel(c, a=1.0, old=0.0, y0=430, y1=1190):
    """The wall seen from the front: a pale board with a soft shadow; old > 0 turns it into cracked old plaster."""
    x0, x1 = 90, 990
    w, h = x1 - x0, y1 - y0
    c.drawRRect(rr(x0, y0 + 12, w, h, 34), P("#000000", 0.4 * a, blur=20))
    c.drawRRect(rr(x0, y0, w, h, 34), lin_paint(x0, y0, x0, y1, ["#E1E8F4", "#BCC8DD", "#A2B0C9"], [0.0, 0.55, 1.0], a))
    if old > 0.02:
        c.drawRRect(rr(x0, y0, w, h, 34), lin_paint(x0, y0, x0, y1, ["#EFE6CC", "#D2C6A2", "#B2A47E"], [0.0, 0.55, 1.0], 0.85 * old * a))
        for k, pts in enumerate(CRACKS):
            path = skia.Path()
            for i, (px, py) in enumerate(pts):
                path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
            c.drawPath(path, P("#6B5B3A", 0.7 * old * a, stroke=4))
        for sx_, sy_, sr in ((330, 640, 70), (860, 700, 60), (200, 1040, 80)):
            c.drawCircle(sx_, sy_, sr, P("#A18B58", 0.22 * old * a, blur=26))
    c.drawRRect(rr(x0 + 1.5, y0 + 1.5, w - 3, h - 3, 33), P("#FFFFFF", 0.5 * a, stroke=3))


def xstud(c, x, y0, y1, w=SW, a=1.0, solid=1.0, glow=0.0, dash=0.0):
    """A wooden stud seen through the wall.  solid: 0 faint .. 1 full wood; dash: 1 = only a dashed outline."""
    if a <= 0.01:
        return
    h = y1 - y0
    if glow > 0.02:
        c.drawRRect(rr(x - w / 2 - 10, y0 - 10, w + 20, h + 20, 16), P(GOLD, 0.55 * glow * a, blur=24))
    body = rr(x - w / 2, y0, w, h, 8)
    fa = a * (0.2 + 0.8 * solid) * (1 - dash)
    if fa > 0.01:
        c.drawRRect(body, lin_paint(x - w / 2, 0, x + w / 2, 0, [WOOD_L, WOOD, WOOD_D], [0.0, 0.5, 1.0], fa))
        for k in range(4):
            gx = x - w / 2 + (k + 0.8) * w / 4.6
            gp = skia.Path()
            for j in range(9):
                px, py = gx + 5 * math.sin(j * 1.1 + k * 1.7), y0 + 10 + j * (h - 20) / 8.0
                gp.moveTo(px, py) if j == 0 else gp.lineTo(px, py)
            c.drawPath(gp, P(WOOD_D, 0.55 * fa, stroke=3))
    if dash > 0.01:
        for (ax_, ay_, bx_, by_) in ((x - w / 2, y0, x + w / 2, y0), (x + w / 2, y0, x + w / 2, y1), (x + w / 2, y1, x - w / 2, y1),
                                     (x - w / 2, y1, x - w / 2, y0)):
            dashed(c, ax_, ay_, bx_, by_, "#FFE9C2", 4, 14, 10, 0.0, 0.8 * dash * a)
    else:
        c.drawRRect(body, P("#FFE9C2", (0.3 + 0.6 * solid) * a, stroke=3.5))


def nail(c, x, y, glow=0.0, a=1.0, s=1.0):
    if a <= 0.01:
        return
    if glow > 0.02:
        add_glow(c, x, y, 50 * s, GOLD, 0.95 * glow * a)
    c.drawCircle(x, y, 11 * s, rad_paint(x - 3, y - 3, 16 * s, ["#F8FAFC", "#94A3B8", "#475569"], [0.0, 0.5, 1.0], a))
    c.drawCircle(x, y, 11 * s, P("#0B1030", 0.5 * a, stroke=2))


def magnet(c, x, y, s=1.0, a=1.0):
    """A horseshoe magnet, tips pointing down; (x, y) = the middle of its arch."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    arc = skia.Path()
    arc.addArc(R(-54, -54, 108, 108), 180, 180)
    c.drawPath(arc, P("#CBD5E1", a, stroke=44, cap="butt"))
    c.drawLine(-54, 0, -54, 112, P("#CBD5E1", a, stroke=44, cap="butt"))
    c.drawLine(54, 0, 54, 112, P("#CBD5E1", a, stroke=44, cap="butt"))
    c.drawLine(-54, 66, -54, 112, P("#EF4444", a, stroke=44, cap="butt"))
    c.drawLine(54, 66, 54, 112, P("#3B82F6", a, stroke=44, cap="butt"))
    c.drawPath(arc, P("#FFFFFF", 0.5 * a, stroke=8, cap="butt"))
    c.drawLine(-54, 4, -54, 60, P("#FFFFFF", 0.35 * a, stroke=8, cap="butt"))
    c.restore()


def finder(c, x, y, s=1.0, a=1.0, lit=0.0, led=0.0, tilt=0.0, press=0.0, pod=0.0):
    """The stud finder: a small yellow box, 192 x 300 at scale 1, centred at (x, y): a light on top, a meter screen, a round button
    and a grip.  lit 0..1 = how many meter bars are on, led 0..1 = the green light, press 0..1 = the button pushed in, pod = a horseshoe
    magnet hanging under the box."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    c.drawRRect(rr(-86, -118, 192, 300, 46), P("#000000", 0.42 * a, blur=20))
    if pod > 0.02:
        magnet(c, 0, 150 + 56 * pod, 0.62 * pod, a)
    body = rr(-96, -150, 192, 300, 46)
    c.drawRRect(body, lin_paint(-96, -150, 96, 150, ["#FEF08A", "#FACC15", "#CA8A04"], [0.0, 0.5, 1.0], a))
    c.drawRRect(body, P("#FFFFFF", 0.6 * a, stroke=3.5))
    c.drawRRect(rr(-84, -140, 168, 62, 30), P("#FFFFFF", 0.18 * a))
    c.drawCircle(0, -114, 13, P(GREEN if led > 0.5 else "#14532D", a))
    if led > 0.02:
        add_glow(c, 0, -114, 76, GREEN, 0.9 * led * a)
    c.drawRRect(rr(-62, -88, 124, 92, 16), P("#0B1220", a))
    c.drawRRect(rr(-62, -88, 124, 92, 16), P("#94A3B8", 0.6 * a, stroke=2.5))
    for i in range(5):
        on = lit * 5.0 > i + 0.2
        bh = 18 + 11 * i
        c.drawRRect(rr(-50 + i * 22, -12 - bh, 15, bh, 4), P(GREEN if on else "#334155", a))
    py_ = 62 + 5 * press
    c.drawCircle(0, py_, 34, rad_paint(-8, py_ - 10, 50, ["#FCA5A5", REDG, "#9F1239"], [0.0, 0.5, 1.0], a))
    c.drawCircle(0, py_, 34, P("#FFFFFF", 0.7 * a, stroke=3))
    c.drawRRect(rr(-64, 112, 128, 24, 12), P("#1E293B", 0.9 * a))
    c.restore()


def rings(c, x, y, t, a=1.0, col=CYAN, r0=70, r1=300, n=3, speed=0.7, w=6):
    """Rings that grow out of (x, y) and fade: the field of the box, or its radar."""
    if a <= 0.02:
        return
    for k in range(n):
        u = (t * speed + k / float(n)) % 1.0
        c.drawCircle(x, y, lerp(r0, r1, u), P(col, 0.7 * a * (1 - u) ** 1.2, stroke=w))


def beep_arcs(c, x, y, a=1.0, t=0.0):
    """Three little sound arcs to the right of (x, y): the box beeps."""
    if a <= 0.02:
        return
    for k in range(3):
        rr_ = 36 + k * 26
        arc = skia.Path()
        arc.addArc(R(x - rr_, y - rr_, rr_ * 2, rr_ * 2), -50, 100)
        c.drawPath(arc, P("#FFFFFF", a * (0.95 - 0.2 * k) * (0.7 + 0.3 * math.sin(t * 30 - k)), stroke=8))


def dim_arrow(c, x0, x1, y, col="#FFFFFF", a=1.0, w=5):
    """A double-headed measuring arrow with end ticks."""
    if a <= 0.02 or abs(x1 - x0) < 6:
        return
    c.drawLine(x0, y, x1, y, P(col, a, stroke=w))
    for xx, d in ((x0, 1), (x1, -1)):
        c.drawLine(xx, y - 18, xx, y + 18, P(col, a, stroke=w))
        c.drawLine(xx, y, xx + d * 20, y - 14, P(col, a, stroke=w))
        c.drawLine(xx, y, xx + d * 20, y + 14, P(col, a, stroke=w))


def plateau(x, x0, x1, soft=18.0):
    """The reading of the field box at x: low over air, high over wood (x0..x1), soft edges."""
    return e_io(prog(x, x0 - soft, x0 + soft)) * (1 - e_io(prog(x, x1 - soft, x1 + soft)))


def trace(c, x0, x1, ytop, ybot, fn, upto, a=1.0, col=CYAN, fill=0.0):
    """A glass strip with the reading drawn so far (from x0 up to x = upto); fn(x) is 0..1."""
    glass(c, x0 - 24, ytop - 20, x1 - x0 + 48, ybot - ytop + 40, r=22, a=a)
    c.drawLine(x0, ybot, x1, ybot, P("#FFFFFF", 0.25 * a, stroke=2))
    if upto <= x0 + 2:
        return
    path = skia.Path()
    xx = x0
    first = True
    while xx <= min(upto, x1) + 0.01:
        yy = ybot - 8 - fn(xx) * (ybot - ytop - 16)
        path.moveTo(xx, yy) if first else path.lineTo(xx, yy)
        first = False
        xx += 6
    c.drawPath(path, P(col, 0.3 * a, stroke=16, blur=8))
    c.drawPath(path, P(col, 0.95 * a, stroke=6))
    c.drawPath(path, P("#FFFFFF", 0.9 * a, stroke=2.5))


def pencil_mark(c, x, y, k=1.0, a=1.0):
    """A short red pencil line across the wall at (x, y)."""
    if k <= 0.01:
        return
    c.drawLine(x - 38 * k, y, x + 38 * k, y, P("#7F1D1D", 0.5 * a, stroke=12))
    c.drawLine(x - 38 * k, y, x + 38 * k, y, P("#EF4444", a, stroke=7))


def level_tool(c, x, y, w, a=1.0, bubble=0.0):
    """A spirit level lying flat, centred at (x, y); bubble -1..1 shifts the bubble in its vial."""
    c.drawRRect(rr(x - w / 2, y - 24, w, 48, 12), lin_paint(x - w / 2, y - 24, x - w / 2, y + 24, ["#86EFAC", "#22C55E", "#15803D"], None, a))
    c.drawRRect(rr(x - w / 2, y - 24, w, 48, 12), P("#FFFFFF", 0.6 * a, stroke=3))
    c.drawRRect(rr(x - 62, y - 15, 124, 30, 15), P("#ECFCCB", 0.95 * a))
    c.drawRRect(rr(x - 62, y - 15, 124, 30, 15), P("#365314", 0.6 * a, stroke=2.5))
    c.drawCircle(x + bubble * 42, y, 11, P("#FFFFFF", 0.95 * a))
    c.drawCircle(x + bubble * 42, y, 11, P("#4D7C0F", 0.8 * a, stroke=2))


# ---------------------------------------------------------------------------------------------- the episode
class StudFinder(Mix, EpisodeV2):
    BUILD_NO = 157
    LOOK = 3
    FIRST_SET = "wall"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((540,), (540,))
    STAT_KEYS = ("s1",)
    STAT_W = 640
    TITLE = {"en": "STUD FINDER", "ar_sa": "كاشف الخشب"}
    EMPH = {"en": ["WOOD", "WALL", "MAGNET", "NAILS", "FIELD", "AIR", "WRONG", "INCH", "BEEPS", "RADAR", "PIPES", "WIRES", "AVOID",
                   "SIXTEEN", "TWENTYFOUR", "CONGRATS", "YOURSELF", "CROOKED", "FOLLOW"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الخشب", "خشب", "الجدار", "مغناطيس", "المسامير", "مجال", "الهوا", "يغلط", "إنش",
                                                    "الصفير", "الرادار", "الأنابيب", "الأسلاك", "تتجنبها", "ستة", "أربعة", "مبروك",
                                                    "بنفسك", "مايل", "تابعنا"]]}
    KEYS = {"ar_sa": {
        ("hook", "BOX"): "جهاز", ("hook", "WOOD"): "الخشب", ("hook", "WALL"): "الجدار",
        ("break1", "WALL"): "الجدار", ("break1", "BLANK"): "واحد", ("break1", "KNOW"): "يعرف",
        ("fix1", "MAGNET"): "مغناطيس", ("fix1", "STUDS"): "أعمدة", ("fix1", "NAILS"): "المسامير",
        ("break2", "NAIL"): "المسمار", ("break2", "ANYWHERE"): "مكان", ("break2", "CANNOT"): "يبين", ("break2", "ENDS"): "ينتهي",
        ("fix2", "FIELD"): "مجال", ("fix2", "WOOD"): "الخشب", ("fix2", "AIR"): "الهوا", ("fix2", "FEELS"): "فيحس",
        ("break3", "DIFFER"): "يختلف", ("break3", "WRONG"): "يغلط", ("break3", "INCH"): "إنش",
        ("fix3", "START"): "فابدأ", ("fix3", "WOOD"): "خشب", ("fix3", "PRESS"): "اكبس", ("fix3", "SLIDE"): "وحرّك",
        ("fix3", "MARK"): "وعلّم", ("fix3", "BEEPS"): "الصفير",
        ("break4", "OLD"): "القديمة", ("break4", "HARD"): "صعبة", ("break4", "WOOD"): "والخشب", ("break4", "HIDES"): "جوا",
        ("fix4", "RADAR"): "الرادار", ("fix4", "PIPES"): "الأنابيب", ("fix4", "WIRES"): "والأسلاك", ("fix4", "AVOID"): "تتجنبها",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CAR"): "السيارة",
        ("reveal", "KNOWS"): "يعرف", ("reveal", "WOOD"): "الخشب", ("reveal", "FIELD"): "المجال", ("reveal", "AIR"): "الهوا",
        ("reveal", "SEES"): "يشوف",
        ("stat", "STUDS"): "الأعمدة", ("stat", "SIXTEEN"): "ستة", ("stat", "TWENTYFOUR"): "أربعة", ("stat", "FIND"): "لقيت",
        ("stat", "KNOW"): "عرفت",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SHELF"): "الرف", ("tag", "HANGS"): "يطلع", ("tag", "CROOKED"): "مايل"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: car differential"),
                   "stat": [("16 / 24", "INCHES BETWEEN STUDS")],
                   "L": {"name": "STUD FINDER", "hidec": "WOOD HIDES IN YOUR WALL", "boxc": "A SMALL BOX FINDS IT",
                         "blankc": "THE WALL LOOKS BLANK", "howc": "HOW DOES THE BOX KNOW?", "noeyes": "NO X-RAY EYES",
                         "magc": "THE FIRST BOX: A MAGNET", "nailsc": "IT FINDS THE NAILS", "nailedc": "BOARDS ARE NAILED TO STUDS", "nailw": "NAIL", "studl": "WOODEN STUD",
                         "anyc": "A NAIL CAN SIT ANYWHERE", "endc": "WHERE DOES THE WOOD END?", "magl": "MAGNET: NAIL ONLY",
                         "fieldc": "THE NEXT BOX: A TINY ELECTRIC FIELD", "woodc": "WOOD CHANGES IT MORE", "airl": "AIR: WEAK",
                         "woodl": "WOOD: STRONG", "edgec": "BOTH EDGES FOUND",
                         "diffc": "WALLS DIFFER", "guessc": "THE BOX GUESSES WRONG", "offc": "OFF BY AN INCH OR MORE",
                         "truel": "REAL EDGE", "guessl": "BOX SAYS", "startc": "START ON A SPOT WITH NO WOOD",
                         "pressc": "PRESS THE BUTTON", "slidec": "SLIDE ALONG", "markc": "MARK WHERE IT BEEPS", "markl": "MARK",
                         "oldc": "OLD WALLS ARE HARD TO READ", "morec": "WOOD IS NOT ALL THAT HIDES", "radarc": "SOME BOXES USE RADAR",
                         "pipel": "WATER PIPE", "wirel": "LIVE WIRE", "avoidc": "SO YOU CAN AVOID THEM",
                         "rv1": "WOOD CHANGES THE FIELD", "rv2": "THE BOX NEVER SEES THE WOOD", "airf": "AIR: SMALL CHANGE",
                         "woodf": "WOOD: BIG CHANGE", "findc": "FIND ONE STUD", "nextc": "KNOW WHERE TO LOOK NEXT",
                         "d16": "16 IN", "d24": "24 IN", "shelfc": "THE SHELF HANGS CROOKED", "tagc": "AFTER ALL THAT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: دفرنس السيارة"),
                      "stat": [("16 / 24", "إنش بين الأعمدة")],
                      "L": {"name": "كاشف الخشب", "hidec": "الخشب مخبّى بالجدار", "boxc": "جهاز صغير يلقاه",
                            "blankc": "الجدار شكله واحد", "howc": "كيف يعرف الجهاز؟", "noeyes": "بدون عيون أشعة",
                            "magc": "أول جهاز: مغناطيس", "nailsc": "يلقى المسامير", "nailedc": "الألواح مسمّرة بالأعمدة", "nailw": "مسمار", "studl": "عمود خشب",
                            "anyc": "المسمار يكون بأي مكان", "endc": "وين ينتهي الخشب؟", "magl": "المغناطيس: مسمار بس",
                            "fieldc": "الثاني: مجال كهربائي صغير", "woodc": "الخشب يغيّره أكثر", "airl": "هوا: ضعيف",
                            "woodl": "خشب: قوي", "edgec": "لقى الطرفين",
                            "diffc": "كل جدار يختلف", "guessc": "الجهاز ممكن يغلط", "offc": "يغلط بإنش أو أكثر",
                            "truel": "الطرف الحقيقي", "guessl": "الجهاز يقول", "startc": "ابدأ من مكان بدون خشب",
                            "pressc": "اكبس الزر", "slidec": "حرّك الجهاز", "markc": "علّم مكان الصفير", "markl": "علامة",
                            "oldc": "الجدران القديمة صعبة", "morec": "الخشب مو الوحيد جوا", "radarc": "بعض الأجهزة رادار",
                            "pipel": "أنبوب موية", "wirel": "سلك كهرباء", "avoidc": "عشان تتجنبها",
                            "rv1": "الخشب يغيّر المجال", "rv2": "ما يشوف الخشب أبدًا", "airf": "هوا: تغيير صغير",
                            "woodf": "خشب: تغيير كبير", "findc": "لقيت عمود", "nextc": "عرفت اللي بعده",
                            "d16": "16 إنش", "d24": "24 إنش", "shelfc": "الرف مايل", "tagc": "وبعد كل هذا"}}}
    CAMS = {"break1": ((540, 960, 1.02), (540, 955, 1.08))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "box": ("hook", "BOX", 0.15), "wood": ("hook", "WOOD", 0.55), "wall": ("hook", "WALL", 0.95),
            "wall1": ("break1", "WALL", 0.2), "blank": ("break1", "BLANK", 0.5), "know": ("break1", "KNOW", 0.9),
            "magnet": ("fix1", "MAGNET", 0.3), "studs": ("fix1", "STUDS", 0.6), "nails": ("fix1", "NAILS", 0.9),
            "nail2": ("break2", "NAIL", 0.15), "anyw": ("break2", "ANYWHERE", 0.4), "cant": ("break2", "CANNOT", 0.65),
            "ends": ("break2", "ENDS", 0.95),
            "field": ("fix2", "FIELD", 0.3), "wood2": ("fix2", "WOOD", 0.5), "air2": ("fix2", "AIR", 0.7), "feels": ("fix2", "FEELS", 0.92),
            "differ": ("break3", "DIFFER", 0.2), "wrong": ("break3", "WRONG", 0.55), "inch": ("break3", "INCH", 0.9),
            "start3": ("fix3", "START", 0.1), "nowood": ("fix3", "WOOD", 0.35), "press": ("fix3", "PRESS", 0.5),
            "slide": ("fix3", "SLIDE", 0.65), "mark": ("fix3", "MARK", 0.8), "beeps": ("fix3", "BEEPS", 0.95),
            "old4": ("break4", "OLD", 0.2), "hard4": ("break4", "HARD", 0.4), "wood4": ("break4", "WOOD", 0.65),
            "hides": ("break4", "HIDES", 0.9),
            "radar": ("fix4", "RADAR", 0.3), "pipes": ("fix4", "PIPES", 0.5), "wires": ("fix4", "WIRES", 0.7), "avoid": ("fix4", "AVOID", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "car": ("cta", "CAR", 0.85),
            "knows": ("reveal", "KNOWS", 0.1), "wood5": ("reveal", "WOOD", 0.3), "field5": ("reveal", "FIELD", 0.5),
            "air5": ("reveal", "AIR", 0.7), "sees": ("reveal", "SEES", 0.9),
            "studs6": ("stat", "STUDS", 0.1), "s1": ("stat", "SIXTEEN", 0.3), "s24": ("stat", "TWENTYFOUR", 0.5),
            "find6": ("stat", "FIND", 0.65), "know6": ("stat", "KNOW", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "shelf": ("tag", "SHELF", 0.3), "hangs": ("tag", "HANGS", 0.7), "crooked": ("tag", "CROOKED", 0.95)})
        T["wood"] = max(T["wood"], s("hook") + 1.3)
        T["blank"] = max(T["blank"], s("break1") + 0.4)
        T["know"] = max(T["know"], T["blank"] + 1.0, s("break1") + 1.6)
        T["nails"] = max(T["nails"], T["magnet"] + 1.6, s("fix1") + 3.0)
        T["fix1end"] = min(T["nails"] + 1.2, s("break2") - 0.5)
        T["anyw"] = max(T["anyw"], T["nail2"] + 0.6)
        T["ends"] = max(T["ends"], T["cant"] + 0.5, s("break2") + 3.0)
        T["wood2"] = max(T["wood2"], T["field"] + 0.5)
        T["feels"] = max(T["feels"], T["wood2"] + 1.6, s("fix2") + 3.2)
        T["fix2end"] = min(T["feels"] + 1.2, s("break3") - 0.5)
        T["wrong"] = max(T["wrong"], T["differ"] + 0.6)
        T["inch"] = max(T["inch"], T["wrong"] + 1.0, s("break3") + 2.8)
        T["press"] = max(T["press"], T["start3"] + 0.9)
        T["slide"] = max(T["slide"], T["press"] + 0.5)
        T["beeps"] = max(T["beeps"], T["slide"] + 1.2, s("fix3") + 3.2)
        T["fix3end"] = min(T["beeps"] + 1.0, s("break4") - 0.5)
        T["hides"] = max(T["hides"], T["old4"] + 2.0)
        T["wires"] = max(T["wires"], T["pipes"] + 0.5)
        T["avoid"] = max(T["avoid"], T["wires"] + 0.9)
        T["fix4end"] = min(T["avoid"] + 1.0, e("fix4") - 0.2)
        T["field5"] = max(T["field5"], T["wood5"] + 0.9)
        T["sees"] = max(T["sees"], T["field5"] + 1.4)
        T["s24"] = max(T["s24"], T["s1"] + 0.8)
        T["find6"] = max(T["find6"], T["s24"] + 0.8)
        T["know6"] = max(T["know6"], T["find6"] + 0.6)
        T["s1"] = max(T["s1"], s("stat") + 0.5)
        for lab, ph, d in (("break1", "wall", 1), ("fix1", "magnet", -1), ("break2", "scan", 1), ("break3", "calib", -1),
                           ("break4", "radar", 1), ("cta", "wall", -1), ("reveal", "wall", 1), ("stat", "stat", -1),
                           ("closer", "wall", 1), ("tag", "shelf", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["know"], T["fix1end"]), (T["ends"], T["fix2end"]), (T["inch"], T["fix3end"]), (T["hides"], T["fix4end"])]
        self.shakes = [(T["know"] - 0.1, 0.3, 5), (T["nails"], 0.3, 4), (T["ends"] - 0.1, 0.3, 5), (T["feels"], 0.3, 4),
                       (T["inch"] - 0.1, 0.3, 5), (T["beeps"], 0.3, 4), (T["hides"] - 0.1, 0.3, 5), (T["wires"], 0.3, 4),
                       (T["s1"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: wall (hook, break1, cta, reveal, closer)
    def draw_wall(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "reveal", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
        c.save()
        c.translate(540, 810)
        c.scale(k, k)
        c.translate(-540, -810)
        wall_panel(c, min(1.0, k * 1.5))
        by, bs, bx, led, lit, vis, glow, tilt = 800, 1.0, 540, 0.0, 0.0, [0.0, 0.0, 0.0], 0.0, 0.0
        if ph == "hook":
            bx = lerp(250, 540, e_io(prog(t, s("hook") + 0.3, T["wood"] - 0.1)))
            found = prog(t, T["wood"], T["wood"] + 0.35)
            led, lit, glow = found, found, found
            side = prog(t, T["wall"] - 0.3, T["wall"] + 0.3) * 0.75
            vis = [side, found, side]
        elif ph == "break1":
            bx = 540 + 150 * math.sin((t - s("break1")) * 1.7)
            fade = 1 - prog(t, T["wall1"], T["blank"] + 0.2)
            vis = [fade, fade, fade]
            led = lit = fade
            glow = fade
            tilt = 4 * math.sin((t - s("break1")) * 2.4)
        elif ph == "cta":
            bx, by = 540, 800 + 10 * math.sin(t * 2.2)
            vis, led, lit, glow = [1.0, 1.0, 1.0], 1.0, 1.0, 0.6 + 0.4 * math.sin(t * 3)
        elif ph == "reveal":
            move = e_io(prog(t, T["wood5"] - 0.1, T["wood5"] + 0.6))
            bx = lerp(395, 540, move)
            vis = [0.35, 0.35 + 0.65 * move, 0.35]
            led, lit, glow = move, 0.25 + 0.75 * move, move
        else:
            bx, bs = 540, 1.55
            vis, led, lit, glow = [1.0, 1.0, 1.0], 1.0, 1.0, 0.8 + 0.2 * math.sin(t * 4)
        for i, x in enumerate(SX):
            xstud(c, x, 470, 1150, SW, a=vis[i], solid=0.85, glow=glow * vis[i] * (1.0 if ph in ("closer", "cta") else 0.6))
        if ph == "hook":
            pulse = prog(t, T["wood"], T["wood"] + 0.9)
            if 0 < pulse < 1:
                c.drawCircle(bx, by, lerp(120, 380, pulse), P(GOLD, 0.8 * (1 - pulse), stroke=8))
        if ph == "reveal":
            over = move
            rings(c, bx, by, t, 0.5 + 0.5 * over, GOLD if over > 0.5 else CYAN, 90, 330, 3, 0.7, 6 + 4 * over)
        elif ph == "closer":
            rings(c, bx, by, t, 0.7, GOLD, 200, 470, 3, 0.5, 8)
        finder(c, bx, by, bs, 1.0, lit=lit, led=led, tilt=tilt)
        if ph == "break1":
            self.q(c, t, T["know"], 850, 610, 150)
        if ph == "reveal":
            ke = e_back(prog(t, T["sees"] - 0.1, T["sees"] + 0.35))
            if ke > 0.01:
                eye_icon(c, 175, 985, 0.85 * ke, clamp(ke * 2))
                xmark(c, 175, 985, e_back(prog(t, T["sees"] + 0.2, T["sees"] + 0.5)), size=64, lw=14)
        if ph == "closer":
            for dx, dy, ss, ph_ in ((-390, -300, 1.0, 0.0), (400, -330, 0.8, 1.7), (-360, 300, 0.7, 3.1), (390, 320, 0.9, 2.2)):
                star4(c, 540 + dx, 800 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_wall(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hidec", s("hook") + 0.1, GOLD, 48), ("boxc", T["wood"], CYAN, 50)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("blankc", s("break1") + 0.1, WARN, 48), ("howc", T["know"] - 0.4, WARN, 48)], s("fix1") - 0.1)
            self.badge("alert", T["know"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["know"], 1.0)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, VIO, 46), ("rv2", T["sees"] - 0.3, GOLD, 44)], s("stat") - 0.1)
            ax, ay = self.sc(tw, 395, 800)
            self.lab(ax, ay, ax - 40, ay - 330, "airf", T["knows"], T["wood5"] - 0.2, accent=CYAN, size=32)
            bx2, by2 = self.sc(tw, 540, 800)
            self.lab(bx2, by2, bx2 + 40, by2 - 330, "woodf", T["wood5"] + 0.5, T["sees"] - 0.2, accent=GOLD, size=32)
            self.badge("check", T["field5"], s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: magnet (fix1)
    NAIL_Y = (610, 760, 910, 1060)

    def draw_magnet(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        k0 = e_back(prog(t, s("fix1") - 0.12, s("fix1") + 0.3))
        wall_panel(c, min(1.0, k0 * 1.5))
        bx = lerp(150, 930, e_io(prog(t, s("fix1") + 0.5, T["nails"] + 0.4)))
        by = 800
        for i, x in enumerate(SX):
            xstud(c, x, 470, 1150, SW, a=min(1.0, k0 * 1.5), solid=0.8)
            for j, ny in enumerate(self.NAIL_Y):
                nx = x + (-18 if (i + j) % 2 else 20)
                near = clamp(1 - math.hypot(nx - bx, ny - by) / 210.0) * k0
                if near > 0.05:
                    c.drawLine(nx, ny, bx, by, P(GOLD, 0.5 * near, stroke=3 + 3 * near))
                nail(c, nx, ny, glow=near, a=min(1.0, k0 * 1.5), s=1.0 + 0.35 * near)
        near_any = max(clamp(1 - math.hypot(x + 20 - bx, ny - by) / 210.0) for x in SX for ny in self.NAIL_Y)
        finder(c, bx, by, 1.0, k0, lit=near_any, led=near_any, pod=1.0)
        c.restore()
        self.foot(c)

    def ui_magnet(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("magc", s("fix1") + 0.1, CYAN, 46), ("nailedc", T["studs"] - 0.3, GOLD, 46), ("nailsc", T["nails"] - 0.2, GREEN, 50)],
                 s("break2") - 0.1)
        ax, ay = self.sc(tw, 540, 470)
        self.lab(ax, ay, ax + 10, ay - 120, "studl", T["studs"], T["nails"] - 0.3, accent=GOLD, size=32)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: scan (break2, fix2)
    def draw_scan(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s(ph) - 0.12, s(ph) + 0.3)) if ph == "break2" else 1.0
        wall_panel(c, min(1.0, k0 * 1.5))
        by, X0, X1, NX = 870, 480, 600, 592
        if ph == "break2":
            bx = lerp(200, 880, e_io(prog(t, s("break2") + 0.4, T["ends"] + 0.3)))
            xstud(c, 540, 650, 1160, 120, a=min(1.0, k0 * 1.5), solid=0.5, dash=1.0)
            nail(c, NX, 930, glow=clamp(1 - abs(bx - NX) / 120.0), a=min(1.0, k0 * 1.5))
            fn = lambda x: math.exp(-((x - NX) / 14.0) ** 2)
            trace(c, 130, 950, 470, 575, fn, bx, a=min(1.0, k0 * 1.5), col=ORANGE)
            near = clamp(1 - abs(bx - NX) / 40.0)
            finder(c, bx, by, 1.0, k0, lit=near, led=near, pod=1.0)
            kq = e_back(prog(t, T["cant"] - 0.1, T["cant"] + 0.3))
            for qx in (X0 - 12, X1 + 12):
                text(c, "?", qx, 700 - 8 * math.sin(t * 4 + qx), 96 * kq, HILITE, "Poppins-Black", a=clamp(kq), stroke_color="#0B0B0B", stroke_w=10)
        else:
            bx = lerp(200, 880, e_io(prog(t, s("fix2") + 0.4, T["feels"] + 0.5)))
            pl = plateau(bx, X0, X1)
            xstud(c, 540, 650, 1160, 120, a=1.0, solid=0.55, glow=0.5 * pl)
            fn = lambda x: 0.12 + 0.78 * plateau(x, X0, X1)
            trace(c, 130, 950, 470, 575, fn, bx, a=1.0, col=CYAN)
            for ex_ in (X0, X1):
                kf = prog(bx, ex_ - 4, ex_ + 6)
                if kf > 0.01:
                    c.drawLine(ex_, 600, ex_, 1160, P(GREEN, 0.9 * kf, stroke=5))
                    add_glow(c, ex_, 600, 44, GREEN, 0.8 * kf)
            rings(c, bx, by, t, 0.45 + 0.55 * pl, GOLD if pl > 0.5 else CYAN, 90, 330, 3, 0.7, 6 + 4 * pl)
            finder(c, bx, by, 1.0, 1.0, lit=0.15 + 0.85 * pl, led=pl)
        c.restore()
        self.foot(c)

    def ui_scan(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("anyc", s("break2") + 0.1, CYAN, 46), ("endc", T["cant"] - 0.2, WARN, 48)], s("fix2") - 0.1)
            ax, ay = self.sc(tw, 592, 930)
            self.lab(ax, ay, ax + 90, ay + 120, "nailw", T["nail2"], T["ends"] - 0.2, accent=ORANGE, size=32)
            self.badge("alert", T["ends"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["ends"], 1.0)
        else:
            self.seq([("fieldc", s("fix2") + 0.1, CYAN, 42), ("woodc", T["wood2"], GOLD, 48), ("edgec", T["feels"], GREEN, 50)],
                     s("break3") - 0.1)
            ax, ay = self.sc(tw, 250, 570)
            self.lab(ax, ay, ax, ay + 130, "airl", T["air2"], T["feels"] - 0.2, accent=CYAN, size=32)
            bx2, by2 = self.sc(tw, 540, 480)
            self.lab(bx2, by2, bx2 + 190, by2 + 190, "woodl", T["air2"] + 0.4, T["feels"] - 0.2, accent=GOLD, size=32)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: calib (break3, fix3)
    def draw_calib(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s(ph) - 0.12, s(ph) + 0.3)) if ph == "break3" else 1.0
        by, X0, X1 = 860, 480, 600
        old = 0.7 * e_io(prog(t, T["differ"] - 0.1, T["differ"] + 0.7)) if ph == "break3" else 0.0
        wall_panel(c, min(1.0, k0 * 1.5), old=old)
        if ph == "break3":
            xstud(c, 540, 640, 1160, 120, a=min(1.0, k0 * 1.5), solid=0.7)
            bx = 540 + 10 * math.sin(t * 2.0)
            kg = e_back(prog(t, T["wrong"] - 0.1, T["wrong"] + 0.3))
            for gx in (X0 - 28, X1 - 28):
                if kg > 0.01:
                    c.drawLine(gx, 620, gx, 1160, P(REDG, 0.9 * kg, stroke=6))
                    c.drawCircle(gx, 620, 14 * kg, P(REDG, 1.0))
            ka = prog(t, T["inch"] - 0.1, T["inch"] + 0.35)
            if ka > 0.01:
                dim_arrow(c, X0 - 28, X0, 1120, "#FFFFFF", ka, 5)
            finder(c, bx, by, 1.0, k0, lit=0.9, led=1.0)
        else:
            xstud(c, 540, 640, 1160, 120, a=1.0, solid=0.55)
            fa = e_io(prog(t, T["start3"] - 0.2, T["start3"] + 0.4))
            slide0 = T["slide"]
            if t < slide0:
                bx = 230.0
            elif t < T["mark"] + 0.1:
                bx = lerp(230, X0, e_io(prog(t, slide0, T["mark"] + 0.1)))
            elif t < T["beeps"] + 0.1:
                bx = lerp(X0, X1, prog(t, T["mark"] + 0.1, T["beeps"] + 0.1))
            else:
                bx = lerp(X1, 700, e_io(prog(t, T["beeps"] + 0.1, T["beeps"] + 0.9)))
            pr = e_io(prog(t, T["press"] - 0.25, T["press"])) * (1 - e_io(prog(t, T["press"] + 0.15, T["press"] + 0.45)))
            ready = e_io(prog(t, T["press"], T["press"] + 0.3))
            # marks on the wall where the box beeps
            m1 = e_back(prog(t, T["mark"] + 0.1, T["mark"] + 0.4))
            m2 = e_back(prog(t, T["beeps"] + 0.1, T["beeps"] + 0.4))
            pencil_mark(c, X0, 1010, m1)
            pencil_mark(c, X1, 1010, m2)
            p1 = prog(t, T["press"], T["press"] + 0.9)
            if 0 < p1 < 1:
                c.drawCircle(bx, by, lerp(130, 360, p1), P(GREEN, 0.8 * (1 - p1), stroke=9))
            if ready > 0.5:
                rings(c, bx, by, t, 0.35 + 0.35 * plateau(bx, X0, X1), GOLD if plateau(bx, X0, X1) > 0.5 else CYAN, 90, 300, 3, 0.7, 6)
            beep = max(1 - prog(t, T["mark"] + 0.1, T["mark"] + 0.5) if t >= T["mark"] + 0.1 else 0.0,
                       1 - prog(t, T["beeps"] + 0.1, T["beeps"] + 0.5) if t >= T["beeps"] + 0.1 else 0.0)
            finder(c, bx, by, 1.0, 1.0, lit=ready * (0.15 + 0.85 * plateau(bx, X0, X1)), led=ready, press=pr)
            if beep > 0.02:
                beep_arcs(c, bx + 110, by - 60, beep, t)
            fx_ = bx + 90 + (1 - fa) * 520 + 10 * pr
            finger(c, fx_ if pr < 0.01 and t > T["press"] + 0.5 else bx + 34 + (1 - e_io(prog(t, T["press"] - 0.6, T["press"] - 0.25))) * 460,
                   by + 66, 0.0, 0.55, e_io(prog(t, T["press"] - 0.7, T["press"] - 0.4)) * (1 - e_io(prog(t, T["press"] + 0.3, T["press"] + 0.7))))
        c.restore()
        self.foot(c)

    def ui_calib(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("diffc", s("break3") + 0.1, CYAN, 48), ("guessc", T["wrong"] - 0.2, WARN, 48), ("offc", T["inch"] - 0.2, WARN, 46)],
                     s("fix3") - 0.1)
            ax, ay = self.sc(tw, 480, 700)
            self.lab(ax, ay, ax + 250, ay - 60, "truel", T["wrong"] + 0.3, T["inch"] - 0.2, accent=GREEN, size=32)
            gx, gy = self.sc(tw, 452, 640)
            self.lab(gx, gy, gx - 190, gy + 90, "guessl", T["wrong"] + 0.1, T["inch"] - 0.2, accent=REDG, size=32)
            self.badge("alert", T["inch"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["inch"], 1.0)
        else:
            self.seq([("startc", s("fix3") + 0.1, CYAN, 44), ("pressc", T["press"] - 0.1, PINK, 48), ("slidec", T["slide"] - 0.1, GOLD, 48),
                      ("markc", T["mark"], GREEN, 48)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: radar (break4, fix4)
    def pipe_wire(self, c, t, pa, wa, la=1.0):
        """A water pipe (blue, along the lower wall) and a live wire (orange, up the right side): pa / wa = how visible each is."""
        if pa > 0.02:
            path = skia.Path()
            path.moveTo(120, 1010)
            path.lineTo(660, 1010)
            path.lineTo(660, 760)
            path.lineTo(960, 760)
            c.drawPath(path, P("#0B1030", 0.45 * pa, stroke=46))
            c.drawPath(path, P("#38BDF8", 0.95 * pa, stroke=34))
            c.drawPath(path, P("#E0F2FE", 0.7 * pa, stroke=9))
            for jx, jy in ((660, 1010), (660, 760)):
                c.drawCircle(jx, jy, 26, P("#7DD3FC", pa))
                c.drawCircle(jx, jy, 26, P("#E0F2FE", 0.8 * pa, stroke=4))
        if wa > 0.02:
            wp = skia.Path()
            for i in range(14):
                u = i / 13.0
                px, py = 830 + 22 * math.sin(u * 9.0), 470 + u * 690
                wp.moveTo(px, py) if i == 0 else wp.lineTo(px, py)
            c.drawPath(wp, P("#0B1030", 0.45 * wa, stroke=20))
            c.drawPath(wp, P(ORANGE, 0.95 * wa, stroke=12))
            c.drawPath(wp, P("#FFF1B8", 0.8 * wa, stroke=4))
            if wa > 0.5:
                for q in range(3):
                    sy = 560 + ((t * 260 + q * 230) % 600)
                    add_glow(c, 830 + 22 * math.sin((sy - 470) / 690.0 * 9.0), sy, 30, GOLD, 0.8 * wa)

    def draw_radar(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s(ph) - 0.12, s(ph) + 0.3)) if ph == "break4" else 1.0
        wall_panel(c, min(1.0, k0 * 1.5), old=1.0)
        by = 800
        if ph == "break4":
            bx = 540 + 120 * math.sin((t - s("break4")) * 1.3)
            xstud(c, 300, 640, 1160, 110, a=min(1.0, k0 * 1.5), solid=0.35, dash=0.6)
            hint = 0.3 * prog(t, T["wood4"] - 0.1, T["wood4"] + 0.5) + 0.25 * prog(t, T["hides"] - 0.2, T["hides"] + 0.4)
            self.pipe_wire(c, t, hint, hint)
            fn = lambda x: 0.35 + 0.3 * math.sin(x * 0.07) + 0.2 * math.sin(x * 0.19 + 3.0) + 0.12 * math.sin(x * 0.41 + t * 3)
            trace(c, 130, 950, 470, 575, fn, 950, a=min(1.0, k0 * 1.5), col=ORANGE)
            finder(c, bx, by, 1.0, k0, lit=0.5 + 0.4 * math.sin(t * 5), led=0.0)
            kq = e_back(prog(t, T["hides"] - 0.1, T["hides"] + 0.3))
            if kq > 0.01:
                text(c, "?", 590, 700 - 8 * math.sin(t * 4), 120 * kq, HILITE, "Poppins-Black", a=clamp(kq), stroke_color="#0B0B0B", stroke_w=12)
        else:
            bx = lerp(520, 600, e_io(prog(t, s("fix4"), T["avoid"])))
            pa = e_io(prog(t, T["pipes"] - 0.1, T["pipes"] + 0.5))
            wa = e_io(prog(t, T["wires"] - 0.1, T["wires"] + 0.5))
            sa = e_io(prog(t, T["radar"] + 0.2, T["radar"] + 0.8))
            xstud(c, 300, 640, 1160, 110, a=1.0, solid=0.35 + 0.5 * sa, glow=0.5 * sa)
            self.pipe_wire(c, t, 0.12 + 0.88 * pa, 0.12 + 0.88 * wa)
            rings(c, bx, by, t, 1.0 if t > T["radar"] - 0.2 else 0.0, CYAN, 80, 520, 4, 0.45, 7)
            finder(c, bx, by, 1.0, 1.0, lit=1.0, led=1.0)
            kw = e_back(prog(t, T["wires"] + 0.2, T["wires"] + 0.5))
            alert_tri(c, 860, 540, kw)
            kp = e_back(prog(t, T["pipes"] + 0.2, T["pipes"] + 0.5))
            alert_tri(c, 190, 940, kp)
        c.restore()
        self.foot(c)

    def ui_radar(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("oldc", s("break4") + 0.1, CYAN, 46), ("morec", T["wood4"] - 0.2, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["hides"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["hides"], 1.0)
        else:
            self.seq([("radarc", s("fix4") + 0.1, CYAN, 48), ("avoidc", T["avoid"] - 0.3, GREEN, 48)], s("cta") - 0.12)
            ax, ay = self.sc(tw, 400, 1010)
            self.lab(ax, ay, ax - 60, ay + 150, "pipel", T["pipes"] + 0.1, T["avoid"] - 0.2, accent=BLUE, size=32)
            wx, wy = self.sc(tw, 830, 900)
            self.lab(wx, wy, wx - 20, wy + 190, "wirel", T["wires"] + 0.1, T["avoid"] - 0.2, accent=ORANGE, size=32)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (16 or 24 inches)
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
        c.drawRRect(rr(px + 16, py + 16, pw - 32, ph_ - 32, 24), lin_paint(0, py, 0, py + ph_, ["#E6ECF7", "#B9C6DC"], None, 0.95))
        sw_ = e_io(prog(t, T["s24"] - 0.2, T["s24"] + 0.7))
        sp = lerp(270.0, 405.0, sw_)
        sa = prog(t, T["studs6"] - 0.1, T["studs6"] + 0.4)
        first = px + 105
        xs = [first + i * sp for i in range(4) if first + i * sp < px + pw - 40]
        for i, x in enumerate(xs):
            hl = e_io(prog(t, T["find6"] - 0.1, T["find6"] + 0.4)) if i == 0 else 0.0
            xstud(c, x, py + 40, py + ph_ - 40, 60, a=sa, solid=0.85, glow=hl)
        # the measuring arrow between the first two studs
        da = e_io(prog(t, T["s1"] - 0.1, T["s1"] + 0.3))
        if len(xs) > 1 and da > 0.01:
            dim_arrow(c, xs[0] + 40, xs[1] - 40, py + 110, "#0B1030", da, 6)
        d16 = da * (1 - sw_)
        d24 = da * sw_
        mid = (xs[0] + xs[1]) / 2.0 if len(xs) > 1 else first
        self.say(c, "d16", mid, py + 84, 52, "#0B1030", a=d16)
        self.say(c, "d24", mid, py + 84, 52, "#0B1030", a=d24)
        # find one stud, know where the next ones are
        kf = e_back(prog(t, T["find6"], T["find6"] + 0.35))
        if kf > 0.01:
            finder(c, xs[0], py + ph_ - 130, 0.36 * kf, 1.0, lit=1.0, led=1.0)
        kn = prog(t, T["know6"] - 0.1, T["know6"] + 0.4)
        for x in xs[1:]:
            if kn > 0.01:
                rr_ = 52 + 8 * math.sin(t * 6)
                c.drawCircle(x, py + ph_ - 120, rr_ * kn, P(GREEN, 0.9 * kn, stroke=7))
                dashed(c, xs[0] + 30, py + ph_ - 120, x - 60, py + ph_ - 120, "#0B1030", 5, 14, 10, -t * 40, 0.7 * kn)
        c.restore()
        c.restore()
        self.foot(c)

    def cards(self, c, t, xs_en, xs_ar, key_pairs=("s1",), w=290):
        """Like Mix.cards, but the card steps aside when the two chips take over the top of the picture (a chip behind the card peeks out)."""
        T = self.T
        bt = 1 - prog(t, T["find6"] - 0.45, T["find6"] - 0.15)
        xs = xs_ar if self.rtl else xs_en
        for (big, small), x, key, col in zip(self.tx["stat"], xs, key_pairs, self.STAT_COLORS):
            if key in T:
                v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col, w=w)

    def ui_stat(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("findc", T["find6"] - 0.1, GREEN, 48), ("nextc", T["know6"] - 0.2, GOLD, 46)], s("closer") - 0.1)

    # ------------------------------------------------------------------ set: shelf (tag)
    def draw_shelf(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        wall_panel(c, min(1.0, k * 1.5), y0=450)
        tilt = -9.0 * e_back(prog(t, T["shelf"] - 0.2, T["shelf"] + 0.6)) + 0.6 * math.sin(t * 3) * prog(t, T["shelf"], T["shelf"] + 1.0)
        c.save()
        c.translate(540, 840)
        c.scale(k, k)
        c.rotate(tilt)
        for bx_ in (-250, 250):
            poly(c, [(bx_ - 26, 18), (bx_ + 26, 18), (bx_ - 26, 120)], "#64748B", 1.0)
            poly(c, [(bx_ - 26, 18), (bx_ + 26, 18), (bx_ - 26, 120)], "#E2E8F0", 0.8, stroke=3)
            c.drawCircle(bx_ - 14, 40, 7, P("#CBD5E1"))
        c.drawRRect(rr(-360, -20, 720, 40, 10), lin_paint(0, -20, 0, 20, [WOOD_L, WOOD, WOOD_D], [0.0, 0.5, 1.0], 1.0))
        c.drawRRect(rr(-360, -20, 720, 40, 10), P("#FFE9C2", 0.7, stroke=3))
        # a plant, a stack of books, and a ball that rolls down to the low end
        c.drawRRect(rr(-250, -80, 90, 60, 8), P("#C2410C"))
        c.drawRRect(rr(-250, -80, 90, 14, 6), P("#EA580C"))
        for lx_, ly_, la in ((-205, -128, -30), (-205, -138, 0), (-205, -126, 32)):
            c.save()
            c.translate(lx_, ly_ + 40)
            c.rotate(la)
            c.drawOval(R(-14, -64, 28, 70), P("#22C55E"))
            c.restore()
        for i_, (bw, col) in enumerate(((150, "#EF4444"), (130, "#3B82F6"), (140, "#FBBF24"))):
            c.drawRRect(rr(110 - bw / 2 + 6 * (i_ % 2), -20 - 34 * (i_ + 1), bw, 34, 6), P(col))
            c.drawRRect(rr(110 - bw / 2 + 6 * (i_ % 2), -20 - 34 * (i_ + 1), bw, 34, 6), P("#FFFFFF", 0.5, stroke=2.5))
        roll = e_io(prog(t, T["hangs"] - 0.2, T["hangs"] + 1.2))
        ballx = lerp(300, -330, roll)
        c.drawCircle(ballx, -20 - 24, 24, rad_paint(ballx - 8, -52, 36, ["#FFFFFF", "#F472B6", "#9D174D"], [0.0, 0.45, 1.0]))
        level_tool(c, -62, -44, 172, 1.0, bubble=-0.95 * e_back(prog(t, T["shelf"], T["shelf"] + 0.6)))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_shelf(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tagc", s("tag") + 0.1, VIO, 48), ("shelfc", T["shelf"], PINK, 52)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(1.6, 110.0), -24), (0.1, sfx.sparkle(0.8, 8, 3), -10), (T["wood"], sfx.beep(1700.0, 0.09), -12),
              (T["wood"] + 0.1, sfx.pop(5), -5)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["know"], sfx.womp(), -10), (T["know"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6)]
        ev += [(s("fix1") + 1.2 + 0.9 * i, sfx.tick(), -14) for i in range(5)]
        ev += [(T["nails"], sfx.pop(31), -6), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 36), -6), (T["nail2"] + 0.5, sfx.beep(900.0, 0.08), -12),
               (T["ends"], sfx.womp(), -10), (T["ends"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["field"], sfx.hum(1.2, 90.0), -18), (T["wood2"], sfx.pop(41), -5),
               (T["feels"], sfx.sparkle(0.9, 10, 43), -10), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["wrong"], sfx.buzz(0.4), -10), (T["inch"], sfx.womp(), -10),
               (T["inch"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["press"], sfx.click(55), -4), (T["mark"] + 0.1, sfx.beep(1700.0, 0.12), -8),
               (T["beeps"] + 0.1, sfx.beep(1700.0, 0.12), -8), (T["beeps"] + 0.5, sfx.pop(57), -6), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["hides"], sfx.womp(), -10), (T["hides"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["radar"], sfx.riser(0.8, 65), -12), (T["pipes"], sfx.pop(66), -6),
               (T["wires"], sfx.buzz(0.4), -10), (T["wires"] + 0.02, sfx.snap(67), -6), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["wood5"], sfx.pop(95), -5), (T["field5"], sfx.hum(1.2, 120.0), -16),
               (T["sees"], sfx.womp(), -14)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["s1"], sfx.pop(198), -3), (T["s24"], sfx.pop(199), -5),
               (T["know6"], sfx.sparkle(0.8, 8, 200), -9)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["shelf"], sfx.womp(), -12), (T["hangs"], sfx.tick(), -10)]
        return ev


NAME = "studfinder"
EPISODE = StudFinder
