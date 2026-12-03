"""Episode 143 - why there is cold gel at a baby scan (a baby scan began as a way to find cracks in steel: in the 1950s the Glasgow
obstetrician Ian Donald and the young engineer Tom Brown of Kelvin & Hughes tried an industrial flaw detector on the body, a
prototype built from a disused flaw detector, bits of Meccano and a hospital bed table - Glasgow University 2008; on dry skin a thin
layer of air sends almost all the sound back, between muscle and air almost 99 percent - Radiopaedia; the gel pushes the air
out, olive oil at first - Smithsonian; the 1958 Lancet paper held the first ultrasound pictures of a fetus - Scotsman, Campbell
PMC 2013).  v2 look, look-3 finish.  A made-up patient, nothing intimate, no real faces, no brand.

Sets: steel (hook: the scan picture, then a steel block with a crack, the echo and the scope spike; fix1: the same trick, the
block turns into a body), body (break1: sound goes into the body, why gel?; break2: a thin layer of air bounces the sound back;
fix2: gel fills the gap and pushes the air out, olive oil at first; reveal: the gel, the air, the sound gets in), scope (break3:
one echo is a spike on a line, how do you get a picture?; fix3: the probe slides and the picture is drawn), lab (break4: a
steel tester on a person?; fix4: a doctor and an engineer, a steel tester, toy parts and a hospital bed table), scan (cta,
closer: the machine with the picture), numbers (stat: 99 of 100 bounce, the 1958 paper), phone (tag: the picture in the
family group chat).
"""
from v2_base import *  # noqa: F401,F403

SKINC = "#F2B994"
STEEL_ST = ["#B7C1D3", "#8793A9", "#4C566B"]
TISSUE_ST = ["#E39A9A", "#C4707A", "#8E3F50"]
GELC = "#5EEAD4"
AIRC = "#CFE9FF"
ECHO = "#FFB454"
SND = "#7DD3FC"
OLIVE = "#A3B84A"
BX, BY, BW, BH = 70, 780, 940, 400                     # the block (steel, then a body): x, y, width, height
PX = 600                                               # the probe's x over the block


# ---------------------------------------------------------------------------------------------- small helpers
def foot(c, col="#0B1030"):
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [col, "#05070F"]))


def bz(p0, p1, p2, p3, n=44):
    pts = []
    for i in range(n + 1):
        u = i / n
        w = 1 - u
        pts.append((w ** 3 * p0[0] + 3 * w * w * u * p1[0] + 3 * w * u * u * p2[0] + u ** 3 * p3[0],
                    w ** 3 * p0[1] + 3 * w * w * u * p1[1] + 3 * w * u * u * p2[1] + u ** 3 * p3[1]))
    return pts


def stroke_pts(c, pts, col, w, a=1.0):
    if a <= 0:
        return
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    c.drawPath(path, P(col, a, stroke=w))


def arc_front(c, px, y, w, col, a, width=8, up=False):
    """One sound front: a shallow bowl going down, or a cap coming back up."""
    if a <= 0:
        return
    oval = R(px - w / 2, y - 26, w, 52)
    c.drawArc(oval, 200 if up else 20, 140, False, P(col, a * 0.35, stroke=width + 8, blur=5))
    c.drawArc(oval, 200 if up else 20, 140, False, P(col, a, stroke=width))
    c.drawArc(oval, 200 if up else 20, 140, False, P("#FFFFFF", a * 0.5, stroke=width * 0.35))


def round_trip(c, px, y0, yc, t, n=4, period=1.5, w=200, a=1.0, a_back=1.0, col_out=SND, col_back=ECHO, width=8):
    """Fronts leave the probe face at y0, reach the depth yc and come back as an echo (orange)."""
    for i in range(n):
        u = (t / period + i / n) % 1.0
        if u < 0.5:
            v, col, al, up = u * 2, col_out, a, False
        else:
            v, col, al, up = 2 - u * 2, col_back, a_back, True
        y = y0 + (yc - y0) * v
        fade = min(1.0, v * 6.0) * min(1.0, (1 - v) * 6.0 + 0.4)
        arc_front(c, px, y, w, col, al * fade, width, up)


def probe(c, x, face_y, s=1.0, a=1.0):
    """A hand-held transducer, its flat face at (x, face_y), the cable curling up behind."""
    if a <= 0:
        return
    c.save()
    c.translate(x, face_y)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    cable = bz((0, -236), (0, -330), (150, -320), (190, -470), 30)
    stroke_pts(c, cable, "#0F1320", 26)
    stroke_pts(c, cable, "#39425A", 17)
    body = skia.Path()
    body.moveTo(-50, -250)
    body.cubicTo(-52, -190, -102, -84, -106, -16)
    body.lineTo(106, -16)
    body.cubicTo(102, -84, 52, -190, 50, -250)
    body.close()
    c.drawPath(body, lin_paint(-106, 0, 106, 0, ["#7B879F", "#F1F5F9", "#C9D2E3", "#6E7A92"], [0.0, 0.3, 0.72, 1.0]))
    c.drawPath(body, P("#FFFFFF", 0.35, stroke=3))
    c.drawRRect(rr(-30, -190, 60, 84, 14), P("#2563EB"))
    c.drawRRect(rr(-30, -190, 60, 84, 14), P("#FFFFFF", 0.4, stroke=3))
    c.drawRRect(rr(-108, -18, 216, 22, 9), P("#1E2538"))
    c.drawRRect(rr(-108, -18, 216, 7, 3), P(SND, 0.55))
    if a < 1:
        c.restore()
    c.restore()


_SPECK = []
_rng = random.Random(7)
while len(_SPECK) < 1000:
    _x, _y = _rng.uniform(-260, 260), _rng.uniform(30, 430)
    if abs(_x) <= _y * math.tan(math.radians(37)) and math.hypot(_x, _y) <= 428:
        _SPECK.append((_x, _y, _rng.uniform(1.2, 3.4), _rng.uniform(0.1, 0.55), _rng.uniform(0, 6.28)))


def scan_image(c, x, y, s, t, a=1.0, upto=1.0):
    """The sector picture of a baby scan, apex at (x, y). upto 0..1 draws it from the left, a bright line at the edge."""
    if a <= 0 or upto <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sector = skia.Path()
    sector.moveTo(0, 0)
    sector.arcTo(R(-430, -430, 860, 860), 90 - 38, 76, False)
    sector.close()
    c.save()
    c.clipPath(sector, skia.ClipOp.kIntersect, True)
    if upto < 1:
        c.clipRect(R(-300, 0, 600 * upto, 460))
    c.drawPaint(rad_paint(0, 90, 520, [("#16324F", a), ("#0B1B30", a), ("#050B16", a)], [0.0, 0.55, 1.0]))
    pt = skia.Paint(AntiAlias=True)
    for sx, sy, sr, sa, ph in _SPECK:
        pt.setColor(C("#9FB6CC", sa * a * (0.7 + 0.3 * math.sin(t * 7 + ph))))
        c.drawCircle(sx, sy, sr, pt)
    soft = lambda col, al, bl: P(col, al * a, blur=bl)
    c.drawOval(R(-116, 196, 156, 140), soft("#8FA6BD", 0.5, 16))                                   # the head
    c.drawOval(R(-100, 208, 124, 112), soft("#E7EEF5", 0.9, 8))
    c.drawOval(R(-96, 232, 26, 16), soft("#10243C", 0.9, 3))
    c.drawCircle(-116, 266, 13, soft("#E7EEF5", 0.9, 4))                                           # nose
    body = skia.Path()
    body.moveTo(30, 288)
    body.quadTo(140, 300, 176, 408)
    c.drawPath(body, P("#8FA6BD", 0.5 * a, stroke=84, blur=16))
    c.drawPath(body, P("#DCE6F0", 0.88 * a, stroke=62, blur=8))
    arm = skia.Path()
    arm.moveTo(96, 346)
    arm.quadTo(64, 372, 56, 404)
    c.drawPath(arm, P("#DCE6F0", 0.85 * a, stroke=26, blur=5))
    for r_ in (150, 300):                                                                          # depth marks
        c.drawArc(R(-r_, -r_, 2 * r_, 2 * r_), 90 - 38, 76, False, P("#9FB6CC", 0.22 * a, stroke=3))
    for k in range(1, 9):
        yy = 52 * k
        w_ = yy * math.tan(math.radians(38))
        c.drawLine(-w_, yy, -w_ + (22 if k % 2 == 0 else 12), yy, P("#C9DAEA", 0.5 * a, stroke=3))
    c.restore()
    c.drawPath(sector, P("#9FB6CC", 0.7 * a, stroke=4))
    if upto < 1:
        ex = -300 + 600 * upto
        c.save()
        c.clipPath(sector, skia.ClipOp.kIntersect, True)
        c.drawLine(ex, 0, ex, 460, P("#E0FFFA", 0.95 * a, stroke=5))
        add_glow(c, ex, 230, 90, "#5EEAD4", 0.5 * a)
        c.restore()
    c.restore()


def monitor(c, x, y, w, h, a=1.0):
    """A screen with a bezel, centred at (x, y)."""
    if a <= 0:
        return
    c.drawRRect(rr(x - w / 2 - 6, y - h / 2 + 12, w + 12, h + 12, 36), P("#000000", 0.4 * a, blur=16))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 34), lin_paint(0, y - h / 2, 0, y + h / 2, [("#4A5470", a), ("#232A40", a), ("#10131F", a)]))
    c.drawRRect(rr(x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 22), P("#04080F", a))
    c.drawRRect(rr(x - w / 2 + 2, y - h / 2 + 2, w - 4, h - 4, 32), P("#FFFFFF", 0.22 * a, stroke=2.5))


def gel_bottle(c, x, y, s=1.0, a=1.0, squeeze=0.0):
    """A squeeze bottle of gel, its base at (x, y)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    contact_shadow(c, 0, 0, 150, 0.35 * a)
    body = skia.Path()
    body.moveTo(-58, 0)
    body.cubicTo(-70, -110, -64, -190, -34, -250)
    body.lineTo(34, -250)
    body.cubicTo(64, -190, 70, -110, 58, 0)
    body.close()
    c.drawPath(body, lin_paint(-70, 0, 70, 0, [("#0E7490", a), ("#22D3EE", a), ("#A5F3FC", a), ("#0891B2", a)], [0, 0.35, 0.6, 1.0]))
    c.drawPath(body, P("#FFFFFF", 0.4 * a, stroke=3))
    c.drawRRect(rr(-46, -168, 92, 74, 14), P("#F8FAFC", 0.92 * a))
    c.drawRRect(rr(-30, -150, 60, 12, 5), P("#0E7490", a))
    c.drawRRect(rr(-22, -128, 44, 10, 5), P("#0E7490", 0.7 * a))
    c.drawRRect(rr(-26, -296, 52, 56, 10), P("#F8FAFC", a))
    c.drawRRect(rr(-10, -318, 20, 30, 6), P("#E2E8F0", a))
    if squeeze > 0:
        c.drawCircle(0, -330 - 30 * squeeze, 15, P(GELC, 0.9 * a * squeeze))
    c.restore()


def beat(t, bpm=74):
    ph = (t * bpm / 60.0) % 1.0
    return max(math.exp(-((ph - 0.04) / 0.05) ** 2), 0.65 * math.exp(-((ph - 0.27) / 0.05) ** 2))


def scope_screen(c, x, y, w, h, t, spikes, a=1.0, label_alpha=1.0):
    """A flaw detector's green screen: a trace with spikes. spikes: [(position 0..1, height 0..1, alpha)]."""
    if a <= 0:
        return
    c.drawRRect(rr(x - 8, y - 8, w + 16, h + 16, 18), P("#1B2233", a))
    c.drawRRect(rr(x, y, w, h, 12), P("#04140C", a))
    for k in range(1, 8):
        c.drawLine(x + w * k / 8, y + 6, x + w * k / 8, y + h - 6, P("#22C55E", 0.13 * a, stroke=2))
    for k in range(1, 4):
        c.drawLine(x + 6, y + h * k / 4, x + w - 6, y + h * k / 4, P("#22C55E", 0.13 * a, stroke=2))
    base = y + h * 0.78
    pts = []
    n = 120
    for i in range(n + 1):
        u = i / n
        v = 0.0
        for pos, hh, al in spikes:
            v += hh * al * math.exp(-((u - pos) / 0.012) ** 2)
        v += 0.015 * math.sin(i * 1.7 + t * 9)
        pts.append((x + 10 + (w - 20) * u, base - v * h * 0.7))
    stroke_pts(c, pts, "#22C55E", 9, 0.35 * a)
    stroke_pts(c, pts, "#86EFAC", 4, a)
    c.drawRRect(rr(x, y, w, h, 12), P("#FFFFFF", 0.1 * a, stroke=2))


# ---------------------------------------------------------------------------------------------- the episode
class BabyScan(EpisodeV2):
    BUILD_NO = 143
    LOOK = 3
    FIRST_SET = "steel"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "BABY SCAN", "ar_sa": "جهاز السونار"}
    EMPH = {"en": ["BABY", "CRACKS", "STEEL", "GEL", "COLD", "SOUND", "AIR", "BOUNCES", "NONE", "FILLS", "PUSHES", "OLIVE", "ECHO",
                   "SPIKE", "PICTURE", "PROBE", "PEOPLE", "PERSON", "GLASGOW", "ENGINEER", "TOY", "TABLE", "FOLLOW", "NINETY", "1958",
                   "BABIES", "CONGRATS", "YOURSELF", "FAMILY", "DOOR"],
            "ar_sa": ["السونار", "الشقوق", "الحديد", "جل", "بارد", "الصوت", "الهوا", "ترجع", "يدخل", "يملأ", "الفراغات", "الزيتون",
                      "الصدى", "نقطة", "صورة", "الناس", "إنسان", "غلاسكو", "ومهندس", "لعبة", "وطاولة", "تابعنا", "تسعة", "الجنين",
                      "مبروك", "بنفسك", "العائلة", "الباب"]}
    KEYS = {"ar_sa": {
        ("hook", "BABY"): "السونار", ("hook", "CRACKS"): "الشقوق", ("hook", "STEEL"): "الحديد",
        ("break1", "SOUND"): "صوت", ("break1", "BODY"): "جسمك", ("break1", "GEL"): "جل", ("break1", "COLD"): "بارد",
        ("fix1", "ECHOES"): "صدى", ("fix1", "CRACKS"): "الشق", ("fix1", "DOCTORS"): "الأطباء", ("fix1", "PEOPLE"): "الناس",
        ("break2", "THIN"): "رقيقة", ("break2", "AIR"): "هوا", ("break2", "BOUNCES"): "ترجع", ("break2", "NONE"): "يدخل",
        ("fix2", "FILLS"): "يملأ", ("fix2", "PUSHES"): "الفراغات", ("fix2", "OLIVE"): "الزيتون",
        ("break3", "ECHO"): "الصدى", ("break3", "SPIKE"): "نقطة", ("break3", "PICTURE"): "صورة",
        ("fix3", "PROBE"): "الجهاز", ("fix3", "SLIDES"): "فيتحرك", ("fix3", "MACHINE"): "الكمبيوتر", ("fix3", "DRAWS"): "يرسم",
        ("fix3", "PICTURE"): "صورة",
        ("break4", "STEEL"): "الحديد", ("break4", "PERSON"): "إنسان",
        ("fix4", "GLASGOW"): "غلاسكو", ("fix4", "ENGINEER"): "ومهندس", ("fix4", "STEEL"): "الحديد", ("fix4", "TOY"): "لعبة",
        ("fix4", "TABLE"): "وطاولة",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CARBON"): "الكربون",
        ("reveal", "GEL"): "الجل", ("reveal", "PUSHES"): "يطلع", ("reveal", "AIR"): "الهوا", ("reveal", "BOUNCES"): "يرجع",
        ("reveal", "BEFORE"): "قبل",
        ("stat", "NINETY"): "تسعة", ("stat", "1958"): "ونشروا", ("stat", "BABIES"): "الجنين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PICTURE"): "الصورة", ("tag", "FAMILY"): "العائلة", ("tag", "DOOR"): "الباب"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a carbon monoxide alarm"),
                   "stat": [("99%", "BOUNCES BACK"), ("1958", "THE FIRST PAPER"), ("1ST", "BABY PICTURES")],
                   "L": {"name": "BABY SCAN", "steelc": "FINDING CRACKS IN STEEL", "soundin": "SOUND GOES INTO YOUR BODY",
                         "whygel": "WHY THE COLD GEL?", "echo": "SOUND ECHOES OFF A CRACK", "people": "THE SAME TRICK ON PEOPLE",
                         "thinair": "A THIN LAYER OF AIR", "bouncesback": "BOUNCES THE SOUND BACK", "nonein": "NONE GETS IN",
                         "gelfills": "GEL FILLS THE GAPS", "airout": "AND PUSHES THE AIR OUT", "olive": "AT FIRST: OLIVE OIL",
                         "oneecho": "ONE ECHO = ONE SPIKE", "getpic": "HOW DO YOU GET A PICTURE?",
                         "slides": "THE PROBE SLIDES AROUND", "draws": "EVERY ECHO BECOMES A PICTURE",
                         "steeltester": "A STEEL TESTER...", "onperson": "...ON A PERSON?", "glasgow": "GLASGOW, 1950s",
                         "team": "A DOCTOR AND AN ENGINEER", "parts": "STEEL TESTER + TOY PARTS + BED TABLE",
                         "airbounce": "AIR BOUNCES THE SOUND BACK", "gelpush": "GEL PUSHES THE AIR OUT", "goesin": "NOW THE SOUND GETS IN",
                         "sound100": "100 SOUNDS", "bounce99": "99 BOUNCE BACK", "gets1": "1 GETS IN", "y1958": "1958",
                         "chat": "FAMILY GROUP", "pic": "THE FIRST PICTURE", "door": "THE DOOR", "air": "AIR", "gel": "GEL",
                         "muscle": "MUSCLE", "skin": "SKIN", "steelb": "STEEL", "crack": "CRACK", "baby": "BABY",
                         "scope": "THE SCREEN", "olivel": "OLIVE OIL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: جهاز إنذار أول أكسيد الكربون"),
                      "stat": [("99%", "يرجع للخلف"), ("1958", "الورقة الأولى"), ("1ST", "صور الجنين")],
                      "L": {"name": "جهاز السونار", "steelc": "يكشف الشقوق في الحديد", "soundin": "الصوت يدخل جسمك",
                            "whygel": "ليش الجل البارد؟", "echo": "الصوت يرجع صدى من الشق", "people": "نفس الفكرة على الناس",
                            "thinair": "طبقة هوا رقيقة", "bouncesback": "ترجّع الصوت", "nonein": "ما يدخل شي",
                            "gelfills": "الجل يملأ الفراغات", "airout": "ويطلع الهوا", "olive": "في البداية: زيت زيتون",
                            "oneecho": "صدى واحد = نقطة", "getpic": "كيف تصير صورة؟",
                            "slides": "الجهاز يتحرك على الجلد", "draws": "كل صدى يصير في صورة",
                            "steeltester": "جهاز الحديد...", "onperson": "...على إنسان؟", "glasgow": "غلاسكو، الخمسينات",
                            "team": "دكتور ومهندس", "parts": "جهاز حديد + قطع لعبة + طاولة مستشفى",
                            "airbounce": "الهوا يرجّع الصوت", "gelpush": "الجل يطلع الهوا", "goesin": "الحين الصوت يدخل",
                            "sound100": "100 صوت", "bounce99": "99 يرجعون", "gets1": "1 يدخل", "y1958": "1958",
                            "chat": "قروب العائلة", "pic": "أول صورة", "door": "الباب", "air": "هوا", "gel": "جل",
                            "muscle": "عضل", "skin": "جلد", "steelb": "حديد", "crack": "شق", "baby": "الجنين",
                            "scope": "الشاشة", "olivel": "زيت زيتون"}}}
    # camera = focus x, focus y, zoom (the focus point is drawn at screen (540, 750))
    FOC = {"hook": ((540, 840, 1.0), (540, 840, 1.06)), "break1": ((540, 900, 1.0), (560, 880, 1.1)),
           "fix1": ((560, 880, 1.04), (600, 890, 1.1)), "break2": ((560, 790, 1.5), (560, 790, 1.62)),
           "fix2": ((560, 820, 1.4), (560, 900, 1.15)), "reveal": ((560, 880, 1.15), (560, 890, 1.08))}

    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "baby": ("hook", "BABY", 0.15), "cracks": ("hook", "CRACKS", 0.7), "steel": ("hook", "STEEL", 0.95),
            "sound": ("break1", "SOUND", 0.3), "body": ("break1", "BODY", 0.5), "gel": ("break1", "GEL", 0.95),
            "echoes": ("fix1", "ECHOES", 0.15), "cracks3": ("fix1", "CRACKS", 0.35), "doctors": ("fix1", "DOCTORS", 0.7),
            "people": ("fix1", "PEOPLE", 0.95),
            "thin": ("break2", "THIN", 0.25), "air2": ("break2", "AIR", 0.4), "bounces": ("break2", "BOUNCES", 0.55),
            "none": ("break2", "NONE", 0.92),
            "fills": ("fix2", "FILLS", 0.15), "pushes": ("fix2", "PUSHES", 0.4), "olive": ("fix2", "OLIVE", 0.85),
            "echo4": ("break3", "ECHO", 0.2), "spike": ("break3", "SPIKE", 0.5), "pic3": ("break3", "PICTURE", 0.95),
            "probe": ("fix3", "PROBE", 0.15), "slides": ("fix3", "SLIDES", 0.3), "machine": ("fix3", "MACHINE", 0.55),
            "draws": ("fix3", "DRAWS", 0.7), "pic4": ("fix3", "PICTURE", 0.95),
            "steelt": ("break4", "STEEL", 0.5), "person": ("break4", "PERSON", 0.9),
            "glasgow": ("fix4", "GLASGOW", 0.12), "engineer": ("fix4", "ENGINEER", 0.3), "steelf": ("fix4", "STEEL", 0.5),
            "toy": ("fix4", "TOY", 0.65), "table": ("fix4", "TABLE", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "carbon": ("cta", "CARBON", 0.8),
            "gelr": ("reveal", "GEL", 0.05), "pushr": ("reveal", "PUSHES", 0.25), "airr": ("reveal", "AIR", 0.4),
            "bouncer": ("reveal", "BOUNCES", 0.7), "before": ("reveal", "BEFORE", 0.85),
            "s1": ("stat", "NINETY", 0.3), "s2": ("stat", "1958", 0.62), "s3": ("stat", "BABIES", 0.97),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_pic": ("tag", "PICTURE", 0.2), "t_family": ("tag", "FAMILY", 0.5), "t_door": ("tag", "DOOR", 0.95)})
        T["b1"] = max(T["gel"], s("break1") + 0.9)
        T["f1"] = min(max(T["people"], T["doctors"] + 0.5), s("break2") - 0.4)
        T["b2"] = max(T["none"], s("break2") + 0.9)
        T["f2"] = min(max(T["olive"], T["pushes"] + 0.8), s("break3") - 0.4)
        T["b3"] = max(T["pic3"], s("break3") + 0.9)
        T["f3"] = min(max(T["pic4"], T["draws"] + 0.6), s("break4") - 0.4)
        T["b4"] = max(T["person"], s("break4") + 0.8)
        T["f4"] = min(max(T["table"], T["toy"] + 0.6), s("cta") - 0.2)
        T["s2"] = max(T["s2"], T["s1"] + 0.6)
        T["s3"] = max(T["s3"], T["s2"] + 0.6)
        self.cut(s("break1") - 0.12, "body", 1)
        self.cut(s("fix1") - 0.12, "steel", -1)
        self.cut(s("break2") - 0.12, "body", 1)
        self.cut(s("break3") - 0.12, "scope", -1)
        self.cut(s("break4") - 0.12, "lab", 1)
        self.cut(s("cta") - 0.12, "scan", -1)
        self.cut(s("reveal") - 0.12, "body", 1)
        self.cut(s("stat") - 0.12, "numbers", -1)
        self.cut(s("closer") - 0.12, "scan", 1)
        self.cut(s("tag") - 0.2, "phone", -1)
        self.spans = [(T["b1"], T["f1"]), (T["b2"], T["f2"]), (T["b3"], T["f3"]), (T["b4"], T["f4"])]
        self.shakes = [(T["cracks"], 0.3, 5), (T["b1"], 0.3, 5), (T["f1"], 0.3, 4), (T["b2"], 0.3, 6), (T["f2"], 0.3, 5),
                       (T["b3"], 0.3, 5), (T["f3"], 0.3, 5), (T["b4"], 0.3, 5), (T["f4"], 0.3, 6), (T["cong2"] + 0.05, 0.35, 6),
                       (T["t_door"], 0.3, 5)]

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
        (ax, ay, az), (bx, by, bz_) = self.FOC.get(ph, self.FOC["break1"])
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph))) if ph in self.FOC else 0.0
        fx, fy, z = lerp(ax, bx, k), lerp(ay, by, k), lerp(az, bz_, k)
        return (fx, fy + 210.0 / z, z)

    # ------------------------------------------------------------------ the block that is steel, then a body
    def block(self, c, t, morph):
        cols = [mix(a, b, morph) for a, b in zip(STEEL_ST, TISSUE_ST)]
        vrect(c, BX, BY, BW, BH, cols, [0.0, 0.4, 1.0], r=34)
        if morph < 1:
            for k in range(14):
                c.drawLine(BX + 30, BY + 34 + k * 26, BX + BW - 30, BY + 34 + k * 26, P("#FFFFFF", 0.08 * (1 - morph), stroke=2))
        if morph > 0:
            c.drawRRect(rr(BX, BY, BW, 28, 14), P(SKINC, morph))                                    # the skin
            c.drawRect(R(BX, BY + 28, BW, 4), P("#B4705A", 0.5 * morph))
            for k in range(4):                                                                       # muscle fibres
                yy = BY + 70 + k * 36
                c.drawArc(R(BX + 60, yy, BW - 120, 90), 200, 140, False, P("#8E3F50", 0.35 * morph, stroke=5))
            c.drawOval(R(470, 905, 400, 240), P("#9AD1F5", 0.32 * morph))                           # fluid round the baby
            hx, hy = 700, 1010
            c.drawCircle(hx, hy, 62, rad_paint(hx - 18, hy - 22, 96, [mix("#FFE9D6", "#FFFFFF", 0.0), "#F2B994", "#B97B5C"], None, morph))
            bd = skia.Path()
            bd.moveTo(hx - 40, hy + 36)
            bd.quadTo(hx - 130, hy + 70, hx - 140, hy + 130)
            c.drawPath(bd, P("#E8A988", morph, stroke=58))
        if morph < 1:                                                                                # the crack
            pts = [(700, 890), (684, 928), (712, 962), (694, 1002), (724, 1046)]
            stroke_pts(c, [(x + 4, y) for x, y in pts], "#E2E8F0", 6, 0.45 * (1 - morph))
            stroke_pts(c, pts, "#0B0E16", 8, 0.95 * (1 - morph))

    def air_bubbles(self, c, t, x0, x1, y0, y1, a, pushed=0.0):
        rng = random.Random(21)
        for i in range(16):
            bx = lerp(x0, x1, rng.random())
            by = lerp(y0, y1, rng.random())
            drift = pushed * (150 + 120 * rng.random())
            dx = (bx - (x0 + x1) / 2)
            bx2 = bx + (1 if dx > 0 else -1) * drift
            by2 = by - 20 * pushed * rng.random()
            r = 4 + 5 * rng.random()
            al = a * (1 - 0.9 * pushed) * (0.65 + 0.35 * math.sin(t * 3 + i))
            c.drawCircle(bx2, by2, r, P("#FFFFFF", 0.85 * al))
            c.drawCircle(bx2, by2, r, P(AIRC, 0.9 * al, stroke=1.6))

    # ------------------------------------------------------------------ set: steel (hook, fix1)
    def draw_steel(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "fix1"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 360), 0.22, 0.3
        if ph == "hook":
            mon = 1 - e_io(prog(t, T["cracks"] - 0.5, T["cracks"] - 0.05))
            mac = e_io(prog(t, T["cracks"] - 0.35, T["cracks"] + 0.15))
            self.view(c, (540, 840 + 210.0 / 1.0, 1.0))
        else:
            mon, mac = 0.0, 1.0
            self.view(c, self.cam_for("fix1", t))
        vrect(c, -300, -300, 1680, 1860, ["#0C1230", "#1B2250", "#232B66"])
        add_glow(c, 540, 760, 700, "#6D7FE0", 0.16)
        if mon > 0:
            monitor(c, 540, 760, 820, 640, mon)
            scan_image(c, 540, 500, 1.08, t, mon)
        if mac > 0:
            layered = mac < 1
            c.save()
            if layered:
                c.saveLayerAlpha(None, int(255 * mac))
            morph = e_io(prog(t, T["people"] - 0.5, T["people"] + 0.3)) if ph == "fix1" else 0.0
            self.block(c, t, morph)
            face = BY - 2
            # the steel tester's screen
            cyc = (t % 1.5) / 1.5
            echo_a = e_io(prog(cyc, 0.5, 0.62)) * (1 - e_io(prog(cyc, 0.9, 1.0)))
            scope_screen(c, 130, 566, 340, 190, t, [(0.06, 0.95, 1.0), (0.55, 0.62, echo_a), (0.93, 0.4, 0.5 * (1 - morph))], 1.0)
            round_trip(c, PX, face, 950, t, n=4, period=1.5, w=210)
            probe(c, PX, face + 4)
            if layered:
                c.restore()
            c.restore()
        c.restore()
        foot(c, "#232B66")

    def ui_steel(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "name", T["baby"] - 0.3, T["cracks"] - 0.5, accent=HILITE, size=60)
            self.chip(540, 330, "steelc", T["cracks"] - 0.5, s("break1") - 0.1, accent="#B7C1D3", size=50)
        else:
            self.chip(540, 330, "echo", T["echoes"] - 0.2, T["doctors"] - 0.3, accent=ECHO, size=48)
            self.chip(540, 330, "people", T["doctors"] - 0.3, s("break2") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: body (break1, break2, fix2, reveal)
    def draw_body(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break1", "break2", "fix2", "reveal"):
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (540, 380), 0.22, 0.3
        self.view(c, self.cam_for(ph, t))
        vrect(c, -300, -300, 1680, 1860, ["#0C1230", "#1B2250", "#232B66"])
        add_glow(c, 540, 760, 700, "#6D7FE0", 0.16)
        self.block(c, t, 1.0)
        gap, gel, pushed = 0.0, 0.0, 0.0
        if ph == "break1":
            gap = 0.0
        elif ph == "break2":
            gap = 40.0 * e_io(prog(t, s("break2") - 0.05, s("break2") + 0.8))
        elif ph == "fix2":
            gap = 40.0 * (1 - 0.15 * prog(t, T["fills"], T["fills"] + 0.8))
            gel = e_io(prog(t, T["fills"] - 0.1, T["fills"] + 0.9))
            pushed = e_io(prog(t, T["pushes"] - 0.1, T["pushes"] + 1.2))
        else:
            gap, gel = 34.0, 1.0
            pushed = 0.7 + 0.3 * math.sin(t * 2.0) ** 2
        face = BY - gap - 2
        # the air band (dry) or the gel (wet) between the probe and the skin
        px0, px1 = PX - 112, PX + 112
        if gap > 2:
            air_a = 1 - gel
            c.drawRect(R(px0, face, px1 - px0, BY - face), P(AIRC, 0.5 * air_a))
            self.air_bubbles(c, t, px0 + 10, px1 - 10, face + 4, BY - 4, 0.9 * (1 - gel * 0.0), pushed if gel > 0 else 0.0)
        if gel > 0:
            gx = 130 * gel + 60
            c.drawRRect(rr(PX - 112 - gx * 0.4, face - 6, 224 + gx * 0.8, (BY + 14) - (face - 6), 20), P(GELC, 0.7 * gel))
            c.drawRRect(rr(PX - 112 - gx * 0.4, face - 6, 224 + gx * 0.8, 12, 6), P("#FFFFFF", 0.45 * gel))
            c.drawOval(R(PX - 150 - gx, BY - 8, 300 + 2 * gx, 30), P(GELC, 0.6 * gel))
        # sound
        if ph == "break1":
            round_trip(c, PX, face, 1000, t, n=4, period=1.8, w=210, a_back=0.8)
        elif ph == "break2":
            k = prog(t, s("break2") + 0.7, s("break2") + 1.2)
            round_trip(c, PX, face, BY - 4, t, n=3, period=0.9, w=210, a=k, a_back=k, col_back="#FF6B6B")
            if k > 0:                                                                                  # almost nothing gets through
                rt = (t * 0.9) % 1.0
                arc_front(c, PX, BY + 40 + 220 * rt, 150, SND, 0.18 * k * (1 - rt), 4)
        elif ph == "fix2":
            round_trip(c, PX, face, 1000, t, n=4, period=1.6, w=210, a=1.0, a_back=0.9 * gel + 0.0)
        else:
            round_trip(c, PX, face, 1010, t, n=4, period=1.6, w=210)
        probe(c, PX, face + 4)
        c.restore()
        # the bottle of gel and the question mark (break1) / olive oil (fix2)
        if ph == "break1":
            gk = e_back(prog(t, T["gel"] - 0.6, T["gel"] - 0.1))
            if gk > 0:
                gel_bottle(c, 900, 1130, 0.78 * gk, 1.0, squeeze=0.0)
                text(c, "?", 905, 815 - 10 * math.sin(t * 4), 170, HILITE, "Poppins-Black", a=clamp(gk), stroke_color="#0B0B0B", stroke_w=12)
        elif ph == "fix2":
            ok = e_back(prog(t, T["olive"] - 0.6, T["olive"] - 0.1))
            if ok > 0:                                                                               # an olive oil bottle
                c.save()
                c.translate(920, 1130)
                c.scale(0.8 * ok, 0.8 * ok)
                body = skia.Path()
                body.moveTo(-50, 0)
                body.cubicTo(-60, -90, -40, -150, -20, -200)
                body.lineTo(20, -200)
                body.cubicTo(40, -150, 60, -90, 50, 0)
                body.close()
                c.drawPath(body, lin_paint(-60, 0, 60, 0, ["#5B6B1C", OLIVE, "#DDE79A", "#667820"], [0, 0.35, 0.6, 1]))
                c.drawPath(body, P("#FFFFFF", 0.4, stroke=3))
                c.drawRRect(rr(-14, -250, 28, 56, 8), P("#1F2937"))
                c.drawRRect(rr(-36, -110, 72, 50, 8), P("#F8FAFC", 0.9))
                c.restore()
        foot(c, "#232B66")

    def ui_body(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 330, "soundin", T["sound"] - 0.2, T["gel"] - 0.6, accent=SND, size=48)
            self.chip(540, 330, "whygel", T["gel"] - 0.6, s("fix1") - 0.1, accent=WARN, size=54)
            self.badge("alert", T["b1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["b1"], 1.0)
        elif ph == "break2":
            self.chip(540, 330, "thinair", T["thin"] - 0.3, T["bounces"] - 0.4, accent=AIRC, size=52)
            self.chip(540, 330, "bouncesback", T["bounces"] - 0.4, T["none"] - 0.3, accent=WARN, size=48)
            self.chip(540, 330, "nonein", T["none"] - 0.3, s("fix2") - 0.1, accent=WARN, size=54)
            self.badge("alert", T["b2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["b2"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "gelfills", T["fills"] - 0.2, T["pushes"] - 0.3, accent=GELC, size=52)
            self.chip(540, 330, "airout", T["pushes"] - 0.3, T["olive"] - 0.4, accent=GOOD, size=52)
            self.chip(540, 330, "olive", T["olive"] - 0.4, s("break3") - 0.12, accent=OLIVE, size=52)
            self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "gelpush", T["gelr"] - 0.2, T["bouncer"] - 0.4, accent=GELC, size=50)
            self.chip(540, 330, "airbounce", T["bouncer"] - 0.4, T["before"] - 0.3, accent=WARN, size=48)
            self.chip(540, 330, "goesin", T["before"] - 0.3, s("stat") - 0.1, accent=GOOD, size=52)

    # ------------------------------------------------------------------ set: scope (break3, fix3)
    def draw_scope(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.22, 0.3
        vrect(c, 0, 0, W, 1260, ["#0C1230", "#1B2250", "#232B66"])
        add_glow(c, 540, 760, 700, "#6D7FE0", 0.16)
        if ph == "break3":
            cyc = (t % 1.5) / 1.5
            sp = 0.7 + 0.3 * math.sin(t * 5)
            scope_screen(c, 90, 470, 900, 420, t, [(0.05, 1.0, 1.0), (0.55, 0.7, sp)], 1.0)
            k = prog(t, T["pic3"] - 0.9, T["pic3"] - 0.4)
            c.save()                                                                                   # an empty picture: how?
            c.translate(540, 1000)
            p = skia.Path()
            p.moveTo(0, 0)
            p.arcTo(R(-250, -250, 500, 500), 52, 76, False)
            p.close()
            dp = P("#9FB6CC", 0.7 * k, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([18, 14], -t * 30))
            c.drawPath(p, dp)
            text(c, "?", 0, 150, 190, HILITE, "Poppins-Black", a=k, stroke_color="#0B0B0B", stroke_w=12)
            c.restore()
        else:
            u = e_io(prog(t, s("fix3") + 0.1, e("fix3") - 0.2))
            upto = clamp((u - 0.0) * 1.0)
            monitor(c, 540, 650, 760, 470)
            scan_image(c, 540, 450, 0.92, t, 1.0, upto=max(0.001, upto))
            bx = lerp(260, 820, u)
            # the belly and the sliding probe
            c.drawRRect(rr(60, 1120, 960, 120, 40), lin_paint(0, 1120, 0, 1240, [SKINC, "#C98E72", "#8E3F50"]))
            c.drawRRect(rr(60, 1120, 960, 14, 7), P("#FFFFFF", 0.25))
            gl = prog(t, s("fix3"), s("fix3") + 0.4)
            c.drawRRect(rr(bx - 120, 1108, 240, 20, 10), P(GELC, 0.6 * gl))
            probe(c, bx, 1112, 0.62)
            # a thin beam under the probe, and a dotted line to the screen
            c.drawLine(bx, 1112, bx, 1200, P(SND, 0.5, stroke=6))
            dp = P(SND, 0.7, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([12, 14], -t * 60))
            path = skia.Path()
            path.moveTo(bx + 100, 960)
            path.quadTo(bx + 160, 900, lerp(280, 800, u), 900)
            c.drawPath(path, dp)
        foot(c, "#232B66")

    def ui_scope(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "oneecho", T["echo4"] - 0.2, T["pic3"] - 0.9, accent=ECHO, size=50)
            self.chip(540, 330, "getpic", T["pic3"] - 0.9, s("fix3") - 0.1, accent=WARN, size=50)
            self.badge("alert", T["b3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["b3"], 1.0)
        else:
            self.chip(540, 330, "slides", T["probe"] - 0.2, T["draws"] - 0.3, accent=SND, size=50)
            self.chip(540, 330, "draws", T["draws"] - 0.3, s("break4") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: lab (break4, fix4)
    def tester(self, c, x, y, s_, t, a=1.0):
        """A steel flaw detector: a grey-green box with a handle, a green screen, two knobs and a probe on a cable."""
        c.save()
        c.translate(x, y)
        c.scale(s_, s_)
        if a < 1:
            c.saveLayerAlpha(None, int(255 * a))
        c.drawRRect(rr(-60, -300, 120, 40, 20), P("#3B4358"))                                         # the handle
        c.drawRRect(rr(-215, -270, 430, 330, 28), lin_paint(0, -270, 0, 60, ["#8A9784", "#6F7B66", "#4C5646"]))
        c.drawRRect(rr(-215, -270, 430, 330, 28), P("#FFFFFF", 0.3, stroke=3))
        scope_screen(c, -170, -240, 250, 170, t, [(0.06, 0.95, 1.0), (0.55, 0.6, 0.5 + 0.5 * math.sin(t * 5) ** 2)], 1.0)
        for kx in (135, 135):
            pass
        c.drawCircle(150, -200, 32, rad_paint(142, -208, 50, ["#E5E7EB", "#9CA3AF", "#4B5563"]))
        c.drawLine(150, -200, 150 + 18 * math.cos(t), -200 - 18 * math.sin(t), P("#111827", 1, stroke=6))
        c.drawCircle(150, -110, 28, rad_paint(142, -118, 44, ["#E5E7EB", "#9CA3AF", "#4B5563"]))
        c.drawLine(150, -110, 150 + 16, -110 - 8, P("#111827", 1, stroke=6))
        c.drawRRect(rr(-170, -50, 200, 22, 8), P("#2B3142", 0.8))
        cab = bz((215, -40), (300, -40), (300, 80), (230, 80), 20)
        stroke_pts(c, cab, "#0F1320", 16)
        c.drawRRect(rr(190, 66, 90, 30, 10), P("#CBD5E1"))
        if a < 1:
            c.restore()
        c.restore()

    def meccano(self, c, x, y, ang, length, col="#9CA3AF"):
        """A strip with holes, like a Meccano piece."""
        c.save()
        c.translate(x, y)
        c.rotate(ang)
        c.drawRRect(rr(-length / 2, -12, length, 24, 8), P(col))
        c.drawRRect(rr(-length / 2, -12, length, 8, 4), P("#FFFFFF", 0.35))
        for k in range(int(length // 26)):
            c.drawCircle(-length / 2 + 18 + k * 26, 2, 6, P("#1F2937"))
        c.restore()

    def draw_lab(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 380), 0.22, 0.3
        vrect(c, 0, 0, W, 1260, ["#10162E", "#222B52", "#2B3566"])
        vrect(c, 0, 1130, W, 140, ["#3B3A4A", "#1B1A24"])
        c.drawRect(R(0, 1130, W, 5), P("#FFFFFF", 0.14))
        add_glow(c, 540, 700, 640, "#8EA0F0", 0.14)
        if ph == "break4":
            self.tester(c, 330, 940, 1.0, t)
            person(c, 800, 1130, 380, "#A9C1E3", t, pose="shrug", face=-1, hair="#2B1D14", pants="#334155")
            k = prog(t, T["person"] - 0.5, T["person"] - 0.1)
            text(c, "?", 640, 640 - 10 * math.sin(t * 4), 190, HILITE, "Poppins-Black", a=k, stroke_color="#0B0B0B", stroke_w=12)
        else:
            tk = e_back(prog(t, T["glasgow"] - 0.1, T["glasgow"] + 0.5))
            pk = e_back(prog(t, T["toy"] - 0.3, T["toy"] + 0.3))
            bk = e_back(prog(t, T["table"] - 0.7, T["table"] - 0.2))
            # a hospital bed table on wheels
            c.save()
            c.translate(540, 0)
            c.scale(1.0, 1.0)
            if bk > 0:
                c.saveLayerAlpha(None, int(255 * clamp(bk)))
                c.drawRRect(rr(-260, 1000, 520, 26, 10), lin_paint(0, 1000, 0, 1026, ["#D9DEE8", "#9AA3B5"]))
                c.drawRect(R(-8, 1026, 16, 96), P("#8D96A8"))
                c.drawRRect(rr(-130, 1118, 260, 14, 6), P("#6B7488"))
                for wx in (-110, 110):
                    c.drawCircle(wx, 1138, 14, P("#1F2937"))
                c.restore()
            c.restore()
            self.tester(c, 540, 1000, 0.94, t, a=1.0)
            if pk > 0:                                                                                  # toy parts round the machine
                c.save()
                c.translate(540, 1000)
                c.scale(pk, pk)
                c.translate(-540, -1000)
                self.meccano(c, 300, 960, -0.4, 150, "#E5484D")
                self.meccano(c, 790, 950, 0.5, 170, "#9CA3AF")
                self.meccano(c, 360, 850, 1.2, 120, "#FBBF24")
                self.meccano(c, 760, 800, -0.9, 140, "#E5484D")
                c.drawCircle(250, 1010, 26, P("#3B82F6"))
                c.drawCircle(250, 1010, 9, P("#1F2937"))
                c.restore()
            person(c, 170 + 60 * (1 - tk), 1130, 380 * clamp(tk), "#F1F5F9", t, pose="point", face=1, hair="#2B1D14", pants="#334155")
            person(c, 910 - 60 * (1 - tk), 1130, 380 * clamp(tk), "#F59E0B", t, pose="look", face=-1, hat="hard", band=True, pants="#334155")
        foot(c, "#1B1A24")

    def ui_lab(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "steeltester", T["steelt"] - 0.4, T["person"] - 0.3, accent="#8A9784", size=52)
            self.chip(540, 330, "onperson", T["person"] - 0.3, s("fix4") - 0.1, accent=WARN, size=54)
            self.badge("alert", T["b4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["b4"], 1.0)
        else:
            self.chip(540, 330, "glasgow", T["glasgow"] - 0.2, T["engineer"] - 0.1, accent=HILITE, size=52)
            self.chip(540, 330, "team", T["engineer"] - 0.1, T["toy"] - 0.5, accent="#F59E0B", size=48)
            self.chip(540, 330, "parts", T["toy"] - 0.5, s("cta") + 0.2, accent="#9CA3AF", size=40)
            self.badge("check", T["f4"], s("cta") - 0.1, x=950, y=520)

    # ------------------------------------------------------------------ set: scan (cta, closer)
    def draw_scan(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 760, 700, "#8EA0F0", 0.16)
        vrect(c, 0, 1180, W, 90, ["#3B2A4A", "#1C1230"])
        sway = math.sin(t * 1.2) * 4
        monitor(c, 540, 740, 860, 700)
        scan_image(c, 540, 470, 1.14, t, 1.0)
        c.drawRRect(rr(200, 1110, 680, 60, 24), lin_paint(0, 1110, 0, 1170, ["#6B7388", "#3B4358"]))     # the console
        for kx in range(260, 840, 90):
            c.drawRRect(rr(kx, 1126, 52, 18, 8), P("#CBD5E1", 0.7))
        gel_bottle(c, 120, 1190, 0.62)
        probe(c, 940, 1120 + sway * 0.0, 0.6)
        stroke_pts(c, bz((880, 1140), (800, 1190), (700, 1190), (640, 1170), 24), "#39425A", 14)
        foot(c, "#1C1230")

    def ui_scan(self, c, t, tw):
        ph = self.phase(tw)
        if ph == "closer":
            self.chip(540, 330, "name", self.tl.s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: numbers (stat)
    def draw_numbers(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
        n = int(100 * e_io(prog(t, T["s1"] - 0.1, T["s1"] + 1.8)) + 0.5)
        gx0, gy0, sp = 78, 760, 46
        for i in range(100):
            if i >= n:
                continue
            r_, cc = divmod(i, 10)
            x, y = gx0 + cc * sp, gy0 + r_ * sp
            if i == 99:
                add_glow(c, x, y, 40, GOOD, 0.8)
                c.drawCircle(x, y, 16, P(GOOD))
                c.drawCircle(x, y, 16, P("#FFFFFF", 0.9, stroke=3))
            else:
                c.drawCircle(x, y, 15, P(SND, 0.9))
                c.drawLine(x - 6, y + 6, x + 6, y - 6, P("#0B1030", 0.8, stroke=3.5))
        k2 = e_back(prog(t, T["s2"] - 0.2, T["s2"] + 0.4))
        if k2 > 0:
            c.save()
            c.translate(785, 1000)
            c.scale(0.62 * k2, 0.62 * k2)
            c.translate(-785, -1000)
            monitor(c, 785, 1000 + 0, 600, 520)
            scan_image(c, 785, 800, 0.78, t, 1.0)
            c.restore()
            text(c, "1958", 785, 700, 70, HILITE, "Poppins-Black", a=clamp(k2), stroke_color="#0B0B0B", stroke_w=8)
        foot(c, "#0B1030")

    def ui_numbers(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(300, 690, "sound100", T["s1"] - 0.2, T["s1"] + 1.0, accent=SND, size=36)
        self.chip(300, 690, "bounce99", T["s1"] + 1.0, s("closer") - 0.1, accent=SND, size=36)
        self.chip(300, 1260 - 60, "gets1", T["s1"] + 1.6, s("closer") - 0.1, accent=GOOD, size=36)

    # ------------------------------------------------------------------ set: phone (tag)
    def draw_phone(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (560, 420), 0.25, 0.35
        vrect(c, 0, 0, W, 1260, ["#1F2A44", "#2B3A5E", "#1B2540"])
        vrect(c, 0, 1130, W, 140, ["#4A4F66", "#1F2233"])
        c.drawRect(R(0, 1130, W, 5), P("#FFFFFF", 0.14))
        box(c, 840, 560, 150, 575, "#8B6B4A", r=10)                                                      # the door
        c.drawRRect(rr(870, 600, 90, 150, 10), P("#BFE3FF", 0.7))
        c.drawCircle(955, 860, 9, P("#E5C16A"))
        add_glow(c, 915, 675, 120, "#BFE3FF", 0.4)
        # the phone
        k = e_back(prog(t, s("tag") + 0.05, s("tag") + 0.55))
        c.save()
        c.translate(520, 700)
        c.scale(k, k)
        c.rotate(-3)
        c.translate(-520, -700)
        c.drawRRect(rr(250, 380, 560, 760, 56), P("#000000", 0.4, blur=18))
        c.drawRRect(rr(244, 370, 572, 780, 58), lin_paint(0, 370, 0, 1150, ["#3B4358", "#161A27"]))
        c.drawRRect(rr(262, 392, 536, 736, 44), P("#0F172A"))
        c.drawRRect(rr(262, 392, 536, 110, 44), P("#1E293B"))
        c.drawRect(R(262, 460, 536, 42), P("#1E293B"))
        for i, col in enumerate(("#FB7185", "#34D399", "#FBBF24")):
            c.drawCircle(318 + i * 34, 448, 20, P(col))
            c.drawCircle(318 + i * 34, 448, 20, P("#0F172A", 1, stroke=3))
        # the sent picture: a bubble with the scan inside
        sk = e_back(prog(t, T["t_pic"] - 0.3, T["t_pic"] + 0.3))
        c.save()
        c.translate(560, 720)
        c.scale(sk, sk)
        c.translate(-560, -720)
        c.drawRRect(rr(330, 530, 440, 360, 30), lin_paint(0, 530, 0, 890, ["#3B82F6", "#1D4ED8"]))
        c.drawRRect(rr(346, 546, 408, 328, 20), P("#04080F"))
        scan_image(c, 550, 556, 0.74, t, 1.0)
        c.restore()
        # hearts coming back from the family
        hk = prog(t, T["t_family"] - 0.2, T["t_family"] + 0.5)
        for i in range(5):
            u = clamp((t - (T["t_family"] + 0.1 * i)) / 1.6)
            if u > 0 and u < 1:
                heart(c, 430 + i * 70, 1010 - 190 * u, 0.4, (1 - u) * 0.95, "#FB7185")
        # typing dots
        if hk > 0:
            c.drawRRect(rr(290, 930, 150, 70, 34), P("#334155", hk))
            for i in range(3):
                c.drawCircle(330 + i * 36, 965 - 6 * max(0, math.sin(t * 8 - i)), 9, P("#E2E8F0", hk))
        c.restore()
        foot(c, "#1F2233")

    def ui_phone(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "pic", T["t_pic"] - 0.3, T["t_family"] - 0.3, accent=SND, size=52)
        self.chip(540, 330, "chat", T["t_family"] - 0.3, T["t_door"] - 0.3, accent=GOOD, size=52)
        self.chip(540, 330, "door", T["t_door"] - 0.3, self.duration + 1, accent=HILITE, size=52)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.4, 75.0), -22), (T["baby"], sfx.tick(), -8), (T["cracks"], sfx.pop(131), -6),
              (T["cracks"] + 0.05, sfx.sparkle(0.7, 8, 132), -12)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 133), -6), (T["gel"], sfx.pop(134), -6), (T["b1"], sfx.womp(), -10),
               (T["b1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 135), -6), (T["echoes"], sfx.beep(1300.0, 0.08), -10),
               (T["people"], sfx.pop(136), -6), (T["f1"], sfx.ding(), -8), (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 137), -6), (T["bounces"], sfx.thunk(138), -8), (T["b2"], sfx.womp(), -10),
               (T["b2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["fills"], sfx.sizzle(0.5, 139), -14), (T["pushes"], sfx.whoosh(0.6, True, 140), -10), (T["f2"], sfx.ding(), -8),
               (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 141), -6), (T["spike"], sfx.beep(1500.0, 0.1), -8),
               (T["b3"], sfx.womp(), -10), (T["b3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["slides"], sfx.whoosh(0.8, True, 142), -10), (T["draws"], sfx.sparkle(0.8, 10, 143), -10),
               (T["f3"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 144), -6), (T["b4"], sfx.womp(), -10),
               (T["b4"] + 0.3, sfx.alarm(3, 820.0), -12), (T["glasgow"], sfx.pop(145), -6), (T["toy"], sfx.clank(520.0, 0.5, 146), -8),
               (T["f4"], sfx.ding(), -8), (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 147), -6), (T["pushr"], sfx.whoosh(0.6, True, 148), -10),
               (T["before"], sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 149), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 150), -6), (T["t_pic"], sfx.pop(151), -6), (T["t_family"], sfx.chime(), -8),
               (T["t_door"], sfx.ding(), -6)]
        return ev


NAME = "babyscan"
EPISODE = BabyScan
