"""Episode 144 - how a carbon monoxide alarm works (the gas has no colour, smell or taste; a fire or heater with too little air
makes it; a small electrochemical cell gives a tiny electric signal when the gas touches it; a smoke alarm waits for smoke so it
cannot sense this gas; the gas takes the place of oxygen in the blood; the alarm tracks amount and time - a little for hours or a
lot for minutes sounds it; charcoal gives very little smoke; never burn charcoal in a home, garage, car or tent; four beeps means
go outside and call for help; replace the alarm every five to seven years).  v2 look, look-3 finish.  No death story, no
numbers that are not in the script, no brand.

Sets: room (hook: a room, a heater, the gas you cannot see, three crossed-out senses; break1: too little air makes it, how do
you find it?), alarm (fix1: the cut-open alarm with its cell; cta, reveal, closer: the alarm on the wall), smoke (break2, fix2: a
smoke alarm and the gas it cannot sense, then a second alarm), blood (break3: the gas takes oxygen's place), graph (fix3: amount
and time), tent (break4: charcoal in a tent, almost no smoke), outside (fix4: home, car, tent crossed out, light it outside),
numbers (stat: four beeps, go outside, five to seven years), calm (tag: the quiet alarm in a calm room).
"""
from v2_base import *  # noqa: F401,F403

CO_C, CO_O, O2C, FLAME = "#64748B", "#F43F5E", "#60A5FA", "#FF9F43"
NO_RED = "#FF4D4F"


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
    if a <= 0 or len(pts) < 2:
        return
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    c.drawPath(path, P(col, a, stroke=w))


def co_mol(c, x, y, s=1.0, a=1.0, rot=0.0):
    """A carbon monoxide molecule: a grey carbon ball touching a red oxygen ball."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawCircle(-11, 0, 17, rad_paint(-17, -7, 30, ["#CBD5E1", CO_C, "#334155"], None, a))
    c.drawCircle(13, 0, 14, rad_paint(9, -5, 26, ["#FDA4AF", CO_O, "#9F1239"], None, a))
    c.restore()


def o2_mol(c, x, y, s=1.0, a=1.0, rot=0.0):
    """An oxygen molecule: two blue balls."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    for dx in (-12, 12):
        c.drawCircle(dx, 0, 15, rad_paint(dx - 4, -5, 26, ["#DBEAFE", O2C, "#1E40AF"], None, a))
    c.restore()


def co_cloud(c, t, x0, x1, y0, y1, n, a, seed=1, drift=36.0, s=0.8):
    """Gas molecules wandering about in a box."""
    if a <= 0:
        return
    rng = random.Random(seed)
    for _ in range(n):
        bx, by, ph, sp = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(0, 6.28), rng.uniform(0.5, 1.2)
        co_mol(c, bx + drift * math.sin(t * sp + ph), by + 0.7 * drift * math.cos(t * sp * 0.8 + ph),
               s * rng.uniform(0.8, 1.15), a * rng.uniform(0.6, 1.0), 40 * math.sin(t * sp + ph))


def alarm_unit(c, x, y, r=150, t=0.0, led="#34D399", led_on=1.0, ring=0.0, ring_col="#FFD43B", a=1.0, ring_n=3, label=None):
    """A round alarm seen from the front, centred at (x, y); ring 0..1 = sound rings."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    layered = a < 1
    if layered:
        c.saveLayerAlpha(None, int(255 * a))
    if ring > 0:
        for i in range(ring_n):
            u = (t * 1.3 + i / ring_n) % 1.0
            c.drawCircle(0, 0, r * (1.05 + 0.9 * u), P(ring_col, ring * (1 - u) * 0.85, stroke=9))
    c.drawCircle(0, 12, r + 6, P("#000000", 0.35, blur=14))
    c.drawCircle(0, 0, r, rad_paint(-r * 0.3, -r * 0.4, r * 1.6, ["#FFFFFF", "#E2E8F0", "#94A3B8"], None, 1.0))
    c.drawCircle(0, 0, r, P("#FFFFFF", 0.55, stroke=3))
    c.drawCircle(0, 0, r * 0.74, P("#94A3B8", 0.55, stroke=3))
    for k in range(12):                                                                         # the vent slots
        ang = k * math.pi / 6
        c.drawLine(math.cos(ang) * r * 0.46, math.sin(ang) * r * 0.46, math.cos(ang) * r * 0.66, math.sin(ang) * r * 0.66,
                   P("#64748B", 0.75, stroke=max(4.0, r * 0.035)))
    c.drawCircle(0, 0, r * 0.2, rad_paint(-r * 0.06, -r * 0.08, r * 0.3, ["#F8FAFC", "#CBD5E1", "#94A3B8"], None, 1.0))
    if label:
        text(c, label, 0, r * 0.075, r * 0.21, "#334155", "Poppins-Black")
    lx, ly = r * 0.62, -r * 0.62
    c.drawCircle(lx, ly, r * 0.075, P("#334155"))
    if led_on > 0:
        add_glow(c, lx, ly, r * 0.5, led, 0.7 * led_on)
        c.drawCircle(lx, ly, r * 0.055, P(led, led_on))
    if layered:
        c.restore()
    c.restore()


def card(c, x, y, s=1.0, a=1.0):
    """A dark square tile 260 wide for an icon."""
    c.drawRRect(rr(x - 130 * s, y - 118 * s, 260 * s, 260 * s, 36 * s), P("#000000", 0.35 * a, blur=12))
    c.drawRRect(rr(x - 130 * s, y - 130 * s, 260 * s, 260 * s, 36 * s),
                lin_paint(0, y - 130 * s, 0, y + 130 * s, [("#2B3658", a), ("#161C34", a)]))
    c.drawRRect(rr(x - 128 * s, y - 128 * s, 256 * s, 256 * s, 35 * s), P("#FFFFFF", 0.2 * a, stroke=2.5))


def no_sign(c, x, y, r, k, a=1.0):
    """A red 'no' sign drawing itself: the circle, then the bar (k 0..1)."""
    if k <= 0 or a <= 0:
        return
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), -90, 360 * min(1.0, k * 1.6), False, P(NO_RED, a, stroke=r * 0.14))
    if k > 0.5:
        kk = (k - 0.5) / 0.5
        d = r * 0.7
        c.drawLine(x - d, y + d, x - d + 2 * d * kk, y + d - 2 * d * kk, P(NO_RED, a, stroke=r * 0.14))


def icon_eye(c, x, y, s=1.0, a=1.0):
    p = skia.Path()
    p.moveTo(x - 80 * s, y)
    p.quadTo(x, y - 90 * s, x + 80 * s, y)
    p.quadTo(x, y + 90 * s, x - 80 * s, y)
    p.close()
    c.drawPath(p, P("#F1F5F9", a))
    c.drawCircle(x, y, 34 * s, P("#38BDF8", a))
    c.drawCircle(x, y, 16 * s, P("#0B1020", a))
    c.drawCircle(x - 9 * s, y - 10 * s, 6 * s, P("#FFFFFF", a))


def icon_nose(c, x, y, s=1.0, a=1.0):
    p = skia.Path()
    p.moveTo(x - 6 * s, y - 80 * s)
    p.cubicTo(x - 10 * s, y - 10 * s, x - 50 * s, y + 20 * s, x - 52 * s, y + 52 * s)
    p.quadTo(x - 30 * s, y + 78 * s, x - 4 * s, y + 52 * s)
    p.quadTo(x + 14 * s, y + 78 * s, x + 44 * s, y + 52 * s)
    c.drawPath(p, P("#F2B994", a, stroke=14 * s))
    c.drawCircle(x - 24 * s, y + 54 * s, 8 * s, P("#8E5A3C", a))
    c.drawCircle(x + 20 * s, y + 54 * s, 8 * s, P("#8E5A3C", a))


def icon_tongue(c, x, y, s=1.0, a=1.0):
    c.drawRRect(rr(x - 80 * s, y - 36 * s, 160 * s, 70 * s, 35 * s), P("#B91C1C", a))
    c.drawRRect(rr(x - 40 * s, y + 0 * s, 80 * s, 70 * s, 34 * s), P("#FB7185", a))
    c.drawLine(x, y + 8 * s, x, y + 48 * s, P("#E11D48", a, stroke=4 * s))


def icon_house(c, x, y, s=1.0, a=1.0):
    c.drawRect(R(x - 76 * s, y - 14 * s, 152 * s, 86 * s), P("#CBD5E1", a))
    poly(c, [(x - 96 * s, y - 12 * s), (x, y - 84 * s), (x + 96 * s, y - 12 * s)], "#EF4444", a)
    c.drawRect(R(x - 62 * s, y + 8 * s, 34 * s, 64 * s), P("#78350F", a))                      # the door
    c.drawRect(R(x - 12 * s, y + 18 * s, 78 * s, 54 * s), P("#94A3B8", a))                     # the garage door
    for k in range(4):
        c.drawLine(x - 12 * s, y + (28 + k * 13) * s, x + 66 * s, y + (28 + k * 13) * s, P("#64748B", a, stroke=3 * s))


def icon_car(c, x, y, s=1.0, a=1.0):
    c.drawRRect(rr(x - 95 * s, y - 10 * s, 190 * s, 60 * s, 18 * s), P("#60A5FA", a))
    c.drawRRect(rr(x - 55 * s, y - 55 * s, 110 * s, 56 * s, 20 * s), P("#93C5FD", a))
    c.drawRRect(rr(x - 42 * s, y - 44 * s, 38 * s, 34 * s, 8 * s), P("#1E3A8A", a))
    c.drawRRect(rr(x + 4 * s, y - 44 * s, 38 * s, 34 * s, 8 * s), P("#1E3A8A", a))
    for dx in (-52, 52):
        c.drawCircle(x + dx * s, y + 52 * s, 22 * s, P("#0F172A", a))
        c.drawCircle(x + dx * s, y + 52 * s, 9 * s, P("#94A3B8", a))


def icon_tent(c, x, y, s=1.0, a=1.0):
    poly(c, [(x - 100 * s, y + 66 * s), (x, y - 70 * s), (x + 100 * s, y + 66 * s)], "#F59E0B", a)
    poly(c, [(x - 30 * s, y + 66 * s), (x, y - 4 * s), (x + 30 * s, y + 66 * s)], "#78350F", a)
    c.drawLine(x - 100 * s, y + 66 * s, x + 100 * s, y + 66 * s, P("#FDE68A", a, stroke=6 * s))


def blood_cell(c, x, y, r, a=1.0):
    c.drawCircle(x, y + 8, r * 1.02, P("#000000", 0.3 * a, blur=14))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.35, r * 1.5, ["#FCA5A5", "#EF4444", "#991B1B"], None, a))
    c.drawOval(R(x - r * 0.5, y - r * 0.38, r, r * 0.76), P("#7F1D1D", 0.45 * a, blur=r * 0.1))
    c.drawCircle(x, y, r, P("#FFFFFF", 0.25 * a, stroke=3))


def grill(c, x, y, s=1.0, t=0.0, glow=1.0, a=1.0):
    """A small round charcoal grill, feet at (x, y)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    contact_shadow(c, 0, 0, 260, 0.4 * a)
    for dx in (-70, 70):
        c.drawLine(dx, -90, dx * 1.25, 0, P("#111827", a, stroke=12))
    bowl = skia.Path()
    bowl.moveTo(-120, -150)
    bowl.cubicTo(-120, -60, -60, -50, 0, -50)
    bowl.cubicTo(60, -50, 120, -60, 120, -150)
    bowl.close()
    c.drawPath(bowl, lin_paint(-120, 0, 120, 0, [("#4B5563", a), ("#9CA3AF", a), ("#374151", a)], [0, 0.4, 1]))
    for k in range(9):
        kx = -90 + k * 22.5
        c.drawCircle(kx, -150 + 6 * math.sin(k * 2.1), 14, P(mix("#F97316", "#FDE047", 0.5 + 0.5 * math.sin(t * 3 + k)), glow * a))
    add_glow(c, 0, -160, 190, "#FB923C", 0.55 * glow * a)
    c.drawRRect(rr(-130, -162, 260, 14, 7), P("#6B7280", a))
    c.restore()


def heater(c, x, y, s=1.0, t=0.0, flame=1.0, yellow=0.0, a=1.0):
    """A standing gas heater, feet at (x, y); yellow 0..1 turns the blue flames yellow (too little air)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    contact_shadow(c, 0, 0, 300, 0.4 * a)
    box(c, -115, -330, 230, 330, "#6B7280", r=20)
    box(c, -92, -300, 184, 200, "#111827", r=12)
    for k in range(7):
        c.drawRect(R(-84 + k * 28, -292, 6, 184), P("#9CA3AF", 0.75))
    for k in range(5):
        fx = -64 + k * 32
        h = (58 + 16 * math.sin(t * 9 + k * 1.7)) * flame
        col = mix("#60A5FA", "#FFB454", yellow)
        fl = skia.Path()
        fl.moveTo(fx - 13, -100)
        fl.quadTo(fx - 16, -100 - h * 0.55, fx, -100 - h)
        fl.quadTo(fx + 16, -100 - h * 0.55, fx + 13, -100)
        fl.close()
        c.drawPath(fl, P(col, 0.95 * flame))
        c.drawCircle(fx, -108, 7, P("#FFFFFF", 0.7 * flame))
    add_glow(c, 0, -190, 240, mix("#60A5FA", FLAME, yellow), 0.35 * flame)
    c.drawRRect(rr(-96, -326, 192, 22, 8), P("#374151"))
    c.restore()


def poly_at(pts, u):
    """The point a fraction u (0..1) of the way along a polyline."""
    segs = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    d = clamp(u) * sum(segs)
    for i, sl in enumerate(segs):
        if d <= sl or i == len(segs) - 1:
            k = d / sl if sl else 0.0
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k)
        d -= sl
    return pts[-1]


def pop_card(c, x, y, k, a=1.0):
    """Scale the canvas about (x, y) for a pop-in; the caller draws, then restores."""
    c.save()
    c.translate(x, y)
    c.scale(max(k, 0.001), max(k, 0.001))
    c.translate(-x, -y)


# ---------------------------------------------------------------------------------------------- the episode
class CoAlarm(EpisodeV2):
    BUILD_NO = 144
    LOOK = 3
    FIRST_SET = "room"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "CO ALARM", "ar_sa": "جهاز إنذار الغاز"}
    EMPH = {"en": ["CARBON", "MONOXIDE", "SEE", "SMELL", "TASTE", "AIR", "FIND", "ALARM", "CELL", "SIGNAL", "SMOKE", "SENSOR", "OXYGEN",
                   "BLOOD", "AMOUNT", "TIME", "FAST", "CHARCOAL", "NEVER", "OUTSIDE", "HEARING", "FOUR", "BEEPS", "SEVEN", "CONGRATS",
                   "YOURSELF", "HOPE", "HEAR"],
            "ar_sa": ["الكربون", "لون", "ريحة", "طعم", "هوا", "تكشفه", "الجهاز", "خلية", "كهرباء", "دخان", "الأكسجين", "دمك", "الكمية",
                      "الوقت", "دقايق", "الفحم", "الخيمة", "برا", "السمع", "أربع", "سنين", "مبروك", "بنفسك", "تتمنى", "تسمعه"]}
    KEYS = {"ar_sa": {
        ("hook", "SEE"): "لون", ("hook", "SMELL"): "ريحة", ("hook", "TASTE"): "طعم", ("hook", "CARBON"): "الكربون",
        ("break1", "FIRE"): "نار", ("break1", "AIR"): "هوا", ("break1", "MAKES"): "تطلعه", ("break1", "FIND"): "تكشفه",
        ("fix1", "ALARM"): "فالجهاز", ("fix1", "CELL"): "خلية", ("fix1", "SIGNAL"): "كهرباء",
        ("break2", "SMOKE"): "دخان", ("break2", "ENOUGH"): "يكفي",
        ("fix2", "NO"): "لا", ("fix2", "GAS"): "الغاز", ("fix2", "SENSOR"): "يحس",
        ("break3", "MUCH"): "كم", ("break3", "TAKES"): "يحل", ("break3", "OXYGEN"): "الأكسجين", ("break3", "BLOOD"): "دمك",
        ("fix3", "AMOUNT"): "الكمية", ("fix3", "TIME"): "والوقت", ("fix3", "LITTLE"): "قليل", ("fix3", "HOURS"): "لساعات",
        ("fix3", "LOT"): "وكثير", ("fix3", "FAST"): "دقايق",
        ("break4", "CHARCOAL"): "الفحم", ("break4", "SMOKE"): "ودخانه", ("break4", "WARNS"): "ينذرك",
        ("fix4", "NEVER"): "تشعل", ("fix4", "HOME"): "البيت", ("fix4", "CAR"): "السيارة", ("fix4", "TENT"): "الخيمة",
        ("fix4", "OUTSIDE"): "برا",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "HEARING"): "السمع",
        ("reveal", "FINDS"): "يكشف", ("reveal", "SENSOR"): "بحساس", ("reveal", "NOSE"): "أنفك",
        ("stat", "FOUR"): "أربع", ("stat", "OUTSIDE"): "برا", ("stat", "SEVEN"): "سنين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ONE"): "الوحيد", ("tag", "HOPE"): "تتمنى", ("tag", "HEAR"): "تسمعه"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a hearing aid"),
                   "stat": [("4", "BEEPS = THE GAS"), ("1ST", "GO OUTSIDE"), ("5-7", "YEARS, THEN REPLACE")],
                   "L": {"name": "CARBON MONOXIDE", "see": "NO COLOUR", "smell": "NO SMELL", "taste": "NO TASTE",
                         "littleair": "TOO LITTLE AIR", "findit": "HOW DO YOU FIND IT?",
                         "alarm": "AN ALARM SENSES IT", "cellc": "A SMALL CHEMICAL CELL", "signalc": "GAS TOUCHES IT = TINY SIGNAL",
                         "smokeq": "IS A SMOKE ALARM ENOUGH?", "smokea": "SMOKE ALARM", "nosmoke": "THIS GAS IS NOT SMOKE",
                         "own": "IT NEEDS ITS OWN SENSOR", "howmuch": "HOW MUCH IS TOO MUCH?", "oxy": "OXYGEN IN YOUR BLOOD",
                         "takes": "THE GAS TAKES ITS PLACE", "amount": "AMOUNT", "time": "TIME", "alittle": "A LITTLE FOR HOURS",
                         "alot": "A LOT, FAST", "zone": "ALARM SOUNDS", "charcoal": "CHARCOAL", "fewsmoke": "VERY LITTLE SMOKE",
                         "nowarn": "NOTHING ELSE WARNS YOU", "never": "NEVER BURN IT INSIDE", "home": "HOME", "car": "CAR",
                         "tent": "TENT", "outside": "LIGHT IT OUTSIDE", "sensor": "A SENSOR MADE FOR IT", "nonose": "NO NOSE CAN",
                         "oneal": "THE ONE ALARM", "hopec": "YOU HOPE NEVER TO HEAR"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: جهاز السمع"),
                      "stat": [("4", "بيبات = الغاز"), ("1ST", "اطلع برا"), ("5-7", "سنين وبدّل")],
                      "L": {"name": "أول أكسيد الكربون", "see": "بدون لون", "smell": "بدون ريحة", "taste": "بدون طعم",
                            "littleair": "هوا ما يكفي", "findit": "كيف تكشفه؟",
                            "alarm": "الجهاز يحس فيه", "cellc": "خلية كيميائية صغيرة", "signalc": "الغاز يلمسها = إشارة صغيرة",
                            "smokeq": "جهاز الدخان يكفي؟", "smokea": "جهاز الدخان", "nosmoke": "الغاز مو دخان",
                            "own": "يبي حساس خاص فيه", "howmuch": "كم الكمية الخطرة؟", "oxy": "الأكسجين في دمك",
                            "takes": "الغاز يحل مكانه", "amount": "الكمية", "time": "الوقت", "alittle": "قليل لساعات",
                            "alot": "كثير بسرعة", "zone": "الإنذار يشتغل", "charcoal": "الفحم", "fewsmoke": "دخانه قليل",
                            "nowarn": "ما ينذرك شي", "never": "لا تشعله داخل", "home": "البيت", "car": "السيارة",
                            "tent": "الخيمة", "outside": "اشعله برا", "sensor": "حساس مصنوع له", "nonose": "الأنف ما يقدر",
                            "oneal": "الجهاز الوحيد", "hopec": "اللي تتمنى ما تسمعه"}}}

    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "see": ("hook", "SEE", 0.2), "smell": ("hook", "SMELL", 0.2), "taste": ("hook", "TASTE", 0.2), "co": ("hook", "CARBON", 0.1),
            "fire": ("break1", "FIRE", 0.2), "air": ("break1", "AIR", 0.4), "makes": ("break1", "MAKES", 0.3), "find": ("break1", "FIND", 0.9),
            "alarm": ("fix1", "ALARM", 0.2), "cell": ("fix1", "CELL", 0.3), "signal": ("fix1", "SIGNAL", 0.9),
            "smoke": ("break2", "SMOKE", 0.2), "enough": ("break2", "ENOUGH", 0.9),
            "no": ("fix2", "NO", 0.3), "gas2": ("fix2", "GAS", 0.2), "sensor2": ("fix2", "SENSOR", 0.9),
            "much": ("break3", "MUCH", 0.3), "takes": ("break3", "TAKES", 0.2), "oxygen": ("break3", "OXYGEN", 0.3),
            "blood": ("break3", "BLOOD", 0.95),
            "amount": ("fix3", "AMOUNT", 0.2), "time": ("fix3", "TIME", 0.3), "little": ("fix3", "LITTLE", 0.2),
            "hours": ("fix3", "HOURS", 0.8), "lot": ("fix3", "LOT", 0.2), "fast": ("fix3", "FAST", 0.9),
            "charcoal": ("break4", "CHARCOAL", 0.2), "smoke4": ("break4", "SMOKE", 0.2), "warns": ("break4", "WARNS", 0.9),
            "never": ("fix4", "NEVER", 0.2), "home": ("fix4", "HOME", 0.3), "car": ("fix4", "CAR", 0.3), "tent": ("fix4", "TENT", 0.3),
            "outside": ("fix4", "OUTSIDE", 0.8),
            "follow": ("cta", "FOLLOW", 0.1), "hearing": ("cta", "HEARING", 0.8),
            "finds": ("reveal", "FINDS", 0.2), "sensor": ("reveal", "SENSOR", 0.3), "nose": ("reveal", "NOSE", 0.9),
            "s1": ("stat", "FOUR", 0.3), "s2": ("stat", "OUTSIDE", 0.5), "s3": ("stat", "SEVEN", 0.97),
            "cong2": ("closer", "CONGRATS", 0.16),
            "one": ("tag", "ONE", 0.2), "hope": ("tag", "HOPE", 0.3), "hear": ("tag", "HEAR", 0.9)})
        T["b1"] = max(T["find"], s("break1") + 0.9)
        T["f1"] = min(max(T["signal"], T["cell"] + 0.8), s("break2") - 0.4)
        T["b2"] = max(T["enough"], s("break2") + 0.9)
        T["f2"] = min(max(T["sensor2"], T["gas2"] + 0.8), s("break3") - 0.4)
        T["b3"] = max(T["blood"], s("break3") + 0.9)
        T["f3"] = min(max(T["fast"], T["hours"] + 0.6), s("break4") - 0.4)
        T["b4"] = max(T["warns"], s("break4") + 0.8)
        T["f4"] = min(max(T["outside"], T["car"] + 0.6), s("cta") - 0.2)
        T["s2"] = max(T["s2"], T["s1"] + 0.6)
        T["s3"] = max(T["s3"], T["s2"] + 0.6)
        self.cut(s("fix1") - 0.12, "alarm", -1)
        self.cut(s("break2") - 0.12, "smoke", 1)
        self.cut(s("break3") - 0.12, "blood", -1)
        self.cut(s("fix3") - 0.12, "graph", 1)
        self.cut(s("break4") - 0.12, "tent", -1)
        self.cut(s("fix4") - 0.12, "outside", 1)
        self.cut(s("cta") - 0.12, "alarm", -1)
        self.cut(s("stat") - 0.12, "numbers", -1)
        self.cut(s("closer") - 0.12, "alarm", 1)
        self.cut(s("tag") - 0.2, "calm", -1)
        self.spans = [(T["b1"], T["f1"]), (T["b2"], T["f2"]), (T["b3"], T["f3"]), (T["b4"], T["f4"])]
        self.shakes = [(T["b1"], 0.3, 5), (T["f1"], 0.3, 5), (T["b2"], 0.3, 5), (T["f2"], 0.3, 5), (T["b3"], 0.3, 6),
                       (T["f3"], 0.3, 5), (T["b4"], 0.3, 5), (T["f4"], 0.3, 6), (T["cong2"] + 0.05, 0.35, 6), (T["hear"], 0.3, 4)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1B2036", "#070B1F"])

    # ------------------------------------------------------------------ set: room (hook, break1)
    def draw_room(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = "break1" if t >= s("break1") - 0.12 else "hook"
        self.post.light, self.post.rays, self.post.dust = (260, 760), 0.2, 0.3
        room(c, 0, 250, W, 880, wall="#2A2F4A", floor="#3B4160", t=t, lamp=False, window=(700, 420, 240, 300))
        yellow = e_io(prog(t, T["air"] - 0.3, T["air"] + 0.8)) if ph == "break1" else 0.0
        heater(c, 250, 1130, 1.0, t, 1.0, yellow)
        person(c, 840, 1130, 330, "#5B8DEF", t, pose="look" if ph == "hook" else "shrug", face=-1)
        if ph == "break1":
            kair = e_io(prog(t, T["air"] - 0.3, T["air"] + 0.7))                                 # the air going in gets thin
            for i in range(3):
                ay = 900 + i * 62
                al = 0.9 * (1.0 - kair * (0.65 if i == 0 else 1.0))
                stroke_pts(c, [(34, ay), (110, ay)], "#BFE3FF", 8, al)
                poly(c, [(112, ay - 14), (112, ay + 14), (138, ay)], "#BFE3FF", al)
        kg = 0.10
        if ph == "break1":
            kg = 0.10 + 0.85 * e_io(prog(t, T["makes"] - 0.2, T["makes"] + 0.8))
        co_cloud(c, t, 380, 720, 760, 1070, 11, kg, seed=3)
        if ph == "hook":                                                                          # the three senses, crossed out
            for i, (key, ic) in enumerate((("see", icon_eye), ("smell", icon_nose), ("taste", icon_tongue))):
                x = 190 + i * 350
                k = e_back(prog(t, T[key] - 0.5 + 0.0, T[key] - 0.1))
                if k <= 0:
                    continue
                pop_card(c, x, 580, k)
                card(c, x, 580)
                ic(c, x, 590, 1.0)
                no_sign(c, x, 580, 105, e_io(prog(t, T[key], T[key] + 0.45)))
                c.restore()
        else:
            kq = e_back(prog(t, T["makes"] + 0.2, T["makes"] + 0.8))
            if kq > 0:
                text(c, "?", 540, 640 - 10 * math.sin(t * 4), 210 * kq, HILITE, "Poppins-Black", stroke_color="#0B0B0B", stroke_w=12)
        foot(c, "#232B66")

    def ui_room(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "name", 0.3, s("break1") - 0.1, accent=HILITE, size=56)
            for i, key in enumerate(("see", "smell", "taste")):
                self.chip(190 + i * 350, 760, key, T[key] - 0.1, s("break1") - 0.1, accent=NO_RED, size=34)
        else:
            self.chip(540, 330, "littleair", T["fire"] - 0.1, T["makes"] + 0.7, accent=FLAME, size=52)
            self.chip(540, 330, "findit", T["makes"] + 0.7, s("fix1") - 0.1, accent=HILITE, size=52)
            self.badge("alert", T["b1"], s("fix1") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: alarm (fix1 cut-away; cta, reveal, closer)
    def cutaway(self, c, t):
        T = self.T
        kb = e_back(prog(t, T["alarm"] - 0.45, T["alarm"] + 0.15))
        op = e_io(prog(t, T["cell"] - 0.55, T["cell"] + 0.05))
        add_glow(c, 540, 760, 520, "#6D7FE0", 0.14)
        pop_card(c, 540, 760, kb)
        alarm_unit(c, 540, 760, 340, t, led="#34D399", led_on=1.0 - op, label="CO")
        if op > 0:
            c.saveLayerAlpha(None, int(255 * op))
            c.drawCircle(540, 760, 322, P("#0B1224"))
            c.drawCircle(540, 760, 322, P("#94A3B8", 0.7, stroke=6))
            for vy in (700, 760, 820):                                                           # vents in the wall
                c.drawRRect(rr(206, vy - 9, 36, 18, 6), P("#475569"))
            path = [(460, 655), (460, 560), (590, 560), (690, 560), (760, 560), (760, 818)]
            stroke_pts(c, path, "#475569", 9)
            u = prog(t, T["signal"] - 1.0, T["signal"] + 0.2)
            if u > 0:
                stroke_pts(c, [poly_at(path, u * k / 24.0) for k in range(25)], "#FFD43B", 7, 0.9)
                px, py = poly_at(path, u)
                add_glow(c, px, py, 90, "#FFE066", 0.9)
                c.drawCircle(px, py, 11, P("#FFFFFF"))
            c.drawRRect(rr(590, 520, 100, 80, 10), P("#14532D"))                                   # the little chip
            c.drawRRect(rr(590, 520, 100, 80, 10), P("#34D399", 0.6, stroke=3))
            for k in range(4):
                c.drawRect(R(584, 530 + k * 18, 8, 7), P("#E5C16A"))
                c.drawRect(R(688, 530 + k * 18, 8, 7), P("#E5C16A"))
            ring = e_io(prog(t, T["signal"] + 0.15, T["signal"] + 0.45))                           # the buzzer
            if ring > 0:
                for i in range(3):
                    v = (t * 1.4 + i / 3) % 1.0
                    c.drawCircle(760, 880, 62 + 70 * v, P("#FFD43B", ring * (1 - v) * 0.85, stroke=8))
            c.drawCircle(760, 880, 62, rad_paint(750, 868, 90, ["#475569", "#1E293B", "#0F172A"], None, 1.0))
            c.drawCircle(760, 880, 20, P("#0B1224"))
            touch = e_io(prog(t, T["cell"] + 0.5, T["cell"] + 1.0))
            if touch > 0:
                add_glow(c, 410, 760, 170, "#7DD3FC", 0.55 * touch * (0.7 + 0.3 * math.sin(t * 6)))
            cyl(c, 360, 650, 100, 220, "#38BDF8", r=22)                                           # the chemical cell
            c.drawRRect(rr(360, 650, 100, 220, 22), P("#FFFFFF", 0.35, stroke=3))
            c.drawRRect(rr(378, 630, 14, 44, 4), P("#FBBF24"))
            c.drawRRect(rr(430, 630, 14, 44, 4), P("#FBBF24"))
            if t > T["cell"] - 0.1:                                                              # gas drifting in
                for i in range(6):
                    v = (t * 0.32 + i / 6) % 1.0
                    co_mol(c, 130 + 230 * v, 760 + 22 * math.sin(v * 10 + i * 2), 0.9,
                           min(1.0, v * 5) * (1 - prog(v, 0.92, 1.0)), 30 * math.sin(t * 2 + i))
            c.restore()
        c.restore()

    def wall_alarm(self, c, t, ph):
        T, s = self.T, self.tl.s
        vrect(c, 0, 250, W, 1000, ["#1B2036", "#262E4E", "#1B2036"])
        add_glow(c, 540, 760, 560, "#6D7FE0", 0.15)
        r = 270 if ph == "closer" else 250
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.45)) if ph in ("cta", "closer") else 1.0
        ring = 0.0
        if ph == "reveal":
            ring = e_io(prog(t, T["sensor"] - 0.1, T["sensor"] + 0.3)) * (1 - e_io(prog(t, T["sensor"] + 1.2, T["sensor"] + 1.6)))
        pop_card(c, 540, 760, k)
        alarm_unit(c, 540, 760, r, t, led="#34D399", led_on=0.55 + 0.45 * math.sin(t * 3.0), ring=ring, ring_col="#5EEAD4", label="CO")
        c.restore()
        if ph == "reveal":
            g = e_io(prog(t, T["finds"] - 0.2, T["finds"] + 0.4))
            for i in range(7):
                v = (t * 0.3 + i / 7) % 1.0
                co_mol(c, lerp(60, 380, v), 760 + 140 * math.sin(i * 2.3) * (1 - v), 0.9, g * min(1.0, v * 6) * (1 - prog(v, 0.9, 1.0)),
                       30 * math.sin(t + i))
            kn = e_back(prog(t, T["nose"] - 0.5, T["nose"] - 0.1))
            if kn > 0:
                pop_card(c, 170, 520, kn * 0.62)
                card(c, 170, 520)
                icon_nose(c, 170, 530, 1.0)
                no_sign(c, 170, 520, 105, e_io(prog(t, T["nose"] - 0.05, T["nose"] + 0.4)))
                c.restore()

    def draw_alarm(self, c, t):
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.25, 0.3
        if ph == "fix1":
            vrect(c, 0, 250, W, 1000, ["#1B2036", "#262E4E", "#1B2036"])
            self.cutaway(c, t)
        else:
            self.wall_alarm(c, t, ph)
        foot(c, "#1C1230")

    def ui_alarm(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 330, "alarm", T["alarm"] - 0.2, T["cell"] - 0.3, accent=HILITE, size=52)
            self.chip(540, 330, "cellc", T["cell"] - 0.3, T["signal"] - 0.6, accent=GOOD, size=52)
            self.chip(540, 330, "signalc", T["signal"] - 0.6, s("break2") - 0.12, accent=HILITE, size=46)
            self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "sensor", T["finds"] - 0.1, T["nose"] - 0.5, accent=GOOD, size=52)
            self.chip(540, 330, "nonose", T["nose"] - 0.5, s("stat") - 0.1, accent=NO_RED, size=52)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=60)

    # ------------------------------------------------------------------ set: smoke (break2, fix2)
    def draw_smoke(self, c, t):
        T, s = self.T, self.tl.s
        ph = "fix2" if t >= s("fix2") - 0.12 else "break2"
        self.post.light, self.post.rays, self.post.dust = (310, 520), 0.22, 0.3
        room(c, 0, 250, W, 880, wall="#2A2F4A", floor="#3B4160", t=t, lamp=False)
        c.drawRect(R(0, 250, W, 64), P("#39416A"))
        c.drawRect(R(0, 312, W, 6), P("#000000", 0.25))
        box(c, 110, 980, 400, 150, "#4B5563", r=14)                                                # a stove with a pan
        c.drawRRect(rr(150, 944, 320, 40, 12), P("#111827"))
        c.drawRRect(rr(460, 952, 140, 14, 7), P("#111827"))
        smk = e_io(prog(t, T["no"] - 0.1, T["no"] + 0.6)) if ph == "fix2" else 0.0
        ring_end = max(T["no"] + 0.9, min(T["gas2"], T["no"] + 1.6))
        ring = e_io(prog(t, T["no"] + 0.5, T["no"] + 0.8)) * (1 - e_io(prog(t, ring_end, ring_end + 0.3))) if ph == "fix2" else 0.0
        for i in range(7):
            u = (t * 0.45 + i / 7) % 1.0
            puff(c, 310 + 30 * math.sin(u * 7 + i), 930 - 440 * u, 34 + 70 * u, "#CBD5E1", smk * 0.7 * (1 - u) * min(1.0, u * 8), k=i,
                 rot=u * 3)
        ks = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.4))
        pop_card(c, 310, 500, ks)
        alarm_unit(c, 310, 500, 120, t, led="#34D399", led_on=0.55 + 0.45 * math.sin(t * 3), ring=ring, ring_col="#FFD43B")
        c.restore()
        if ph == "break2":
            kq = e_back(prog(t, T["enough"] - 0.6, T["enough"] - 0.1))
            if kq > 0:
                text(c, "?", 780, 580 - 10 * math.sin(t * 4), 220 * kq, HILITE, "Poppins-Black", stroke_color="#0B0B0B", stroke_w=12)
        else:
            g = e_io(prog(t, T["gas2"] - 0.2, T["gas2"] + 0.5))
            for i in range(9):
                u = (t * 0.22 + i / 9) % 1.0
                co_mol(c, lerp(1040, 330, u), 700 + 250 * math.sin(i * 2.7) + 30 * math.sin(t * 2 + i), 0.95,
                       g * min(1.0, u * 8) * (1 - prog(u, 0.93, 1.0)), 30 * math.sin(t + i))
            if g > 0.5 and ring < 0.2:
                text(c, "z z z", 310, 690, 64, "#94A3B8", "Poppins-Black", a=0.9 * g, stroke_color="#0B0B0B", stroke_w=8)
            k2 = e_back(prog(t, T["sensor2"] - 0.6, T["sensor2"] - 0.1))
            if k2 > 0:
                ring2 = e_io(prog(t, T["sensor2"] - 0.05, T["sensor2"] + 0.3))
                pop_card(c, 780, 500, k2)
                alarm_unit(c, 780, 500, 120, t, led="#FF4D4F" if ring2 > 0 else "#34D399", led_on=0.6 + 0.4 * math.sin(t * 8) if ring2 > 0 else 1.0,
                           ring=ring2, ring_col="#FFD43B", label="CO")
                c.restore()
        foot(c, "#232B66")

    def ui_smoke(self, c, t, tw):
        T, s = self.T, self.tl.s
        if self.phase(tw) == "break2":
            self.chip(540, 330, "smokeq", s("break2") + 0.2, s("fix2") - 0.1, accent=HILITE, size=50)
            self.badge("alert", T["b2"], s("fix2") - 0.15, x=950, y=520)
        else:
            self.chip(540, 330, "smokea", T["no"] - 0.1, T["gas2"] - 0.2, accent=HILITE, size=50)
            self.chip(540, 330, "nosmoke", T["gas2"] - 0.2, T["sensor2"] - 0.6, accent=NO_RED, size=50)
            self.chip(540, 330, "own", T["sensor2"] - 0.6, s("break3") - 0.1, accent=GOOD, size=50)
            self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: blood (break3)
    def draw_blood(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.25, 0.3
        vrect(c, 0, 250, W, 1000, ["#2A0F26", "#4A1534", "#2A0F26"])
        vrect(c, 0, 520, W, 440, ["#5B1230", "#8A1F45", "#5B1230"], [0.0, 0.5, 1.0])
        c.drawRect(R(0, 520, W, 8), P("#FFFFFF", 0.18))
        c.drawRect(R(0, 952, W, 8), P("#000000", 0.3))
        for i in range(5):
            u = (t * 0.12 + i / 5) % 1.0
            blood_cell(c, lerp(-80, 1160, u), 590 + 80 * i, 46, 0.5)
        k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.45))
        cx, cy, r = 540, 740, 175
        pop_card(c, cx, cy, k)
        blood_cell(c, cx, cy, r)
        c.restore()
        for i, ang in enumerate((-125, -35, 55, 145)):
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            ax, ay = cx + (r + 30) * dx, cy + (r + 30) * dy
            sw = e_io(prog(t, T["takes"] + 0.35 * i, T["takes"] + 0.35 * i + 0.5))
            if sw < 1:
                o2_mol(c, ax + dx * 230 * sw, ay + dy * 230 * sw, 1.3, k * (1 - sw), ang + 200 * sw)
            if sw > 0:
                sx = cx - 620 if dx < 0 else cx + 620
                co_mol(c, lerp(sx, ax, sw), lerp(ay - 220, ay, sw), 1.5, sw, 40 * (1 - sw))
        foot(c, "#2A0F26")

    def ui_blood(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "howmuch", s("break3") + 0.2, T["takes"] - 0.2, accent=HILITE, size=50)
        self.chip(540, 330, "takes", T["takes"] - 0.2, s("fix3") - 0.1, accent=NO_RED, size=50)
        self.chip(540, 1070, "oxy", T["oxygen"] - 0.3, s("fix3") - 0.1, accent=O2C, size=40)
        self.badge("alert", T["b3"], s("fix3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: graph (fix3)
    GX0, GX1, GY0, GY1 = 150, 980, 1120, 580

    @staticmethod
    def thr(u):
        return 0.12 + 0.75 * math.exp(-3.2 * u)

    def gpt(self, u, v):
        return (self.GX0 + u * (self.GX1 - self.GX0), self.GY0 - v * (self.GY0 - self.GY1))

    def draw_graph(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.2, 0.3
        vrect(c, 0, 250, W, 1000, ["#101733", "#1B2350", "#101733"])
        ka = e_io(prog(t, s("fix3") - 0.05, s("fix3") + 0.6))
        kt = e_io(prog(t, s("fix3") + 0.3, s("fix3") + 0.9))
        c.drawLine(self.GX0, self.GY0, self.GX0, self.GY0 - (self.GY0 - self.GY1 + 40) * ka, P("#E2E8F0", 0.9, stroke=6))
        c.drawLine(self.GX0, self.GY0, self.GX0 + (self.GX1 - self.GX0 + 30) * kt, self.GY0, P("#E2E8F0", 0.9, stroke=6))
        kc = e_io(prog(t, T["time"] + 0.1, T["time"] + 1.3))
        pts = [self.gpt(i / 40.0, self.thr(i / 40.0)) for i in range(41)]
        if kc > 0:
            n = max(2, int(41 * kc))
            zone = skia.Path()
            zone.moveTo(pts[0][0], self.GY1)
            for p in pts[:n]:
                zone.lineTo(*p)
            zone.lineTo(pts[n - 1][0], self.GY1)
            zone.close()
            c.drawPath(zone, P(NO_RED, 0.16))
            stroke_pts(c, pts[:n], "#FF6B6B", 8)
        D = max(1.2, (T["lot"] - 0.15 - T["little"]) / 0.91)
        hit1 = T["little"] + 0.91 * D
        hit2 = T["lot"] + 0.08 * D
        rng_ring = 0.0
        if T["little"] - 0.1 <= t:
            u1 = min(1.0, (t - T["little"]) / D)
            x1, y1 = self.gpt(u1, 0.16)
            dashed(c, self.GX0, y1, x1, y1, "#7DD3FC", w=4, dash=14, gap=10, a=0.7)
            co_mol(c, x1, y1, 1.35, 1.0)
            if t >= hit1:
                add_glow(c, x1, y1, 90, NO_RED, 0.6 * (0.6 + 0.4 * math.sin(t * 9)))
                rng_ring = 1.0 if t <= hit1 + 1.0 else 0.0
        if T["lot"] - 0.1 <= t:
            u2 = min(1.0, (t - T["lot"]) / D)
            x2, y2 = self.gpt(u2, 0.7)
            dashed(c, self.GX0, y2, x2, y2, "#FFB454", w=4, dash=14, gap=10, a=0.7)
            co_mol(c, x2, y2, 1.35, 1.0)
            if t >= hit2:
                add_glow(c, x2, y2, 90, NO_RED, 0.6 * (0.6 + 0.4 * math.sin(t * 9)))
                rng_ring = 1.0
        if kc > 0.9:
            alarm_unit(c, 890, 470, 80, t, led="#FF4D4F" if rng_ring > 0 else "#34D399", led_on=1.0, ring=rng_ring, ring_col="#FFD43B", label="CO")
        foot(c, "#101733")

    def ui_graph(self, c, t, tw):
        T, s = self.T, self.tl.s
        end = s("break4") - 0.1
        self.chip(300, 520, "amount", T["amount"] - 0.1, end, accent=HILITE, size=38)
        self.chip(860, 1190, "time", T["time"] - 0.1, end, accent=HILITE, size=38)
        self.chip(540, 330, "alittle", T["little"] - 0.1, T["lot"] - 0.1, accent=GOOD, size=50)
        self.chip(540, 330, "alot", T["lot"] - 0.1, end, accent=NO_RED, size=50)
        self.chip(700, 650, "zone", T["time"] + 1.0, end, accent=NO_RED, size=32)
        self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: tent (break4)
    def draw_tent(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.25, 0.3
        vrect(c, 0, 250, W, 880, ["#0B1030", "#1B1F55", "#3A2A5E"])
        rng = random.Random(5)
        for _ in range(40):
            c.drawCircle(rng.uniform(0, W), rng.uniform(260, 800), rng.uniform(1.5, 3.5), P("#FFFFFF", rng.uniform(0.3, 0.9)))
        vrect(c, 0, 1130, W, 130, ["#1F2A22", "#0E1410"])
        k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.45))
        pop_card(c, 540, 1130, k)
        tent = skia.Path()
        tent.moveTo(130, 1130)
        tent.lineTo(540, 600)
        tent.lineTo(950, 1130)
        tent.close()
        c.drawPath(tent, lin_paint(0, 600, 0, 1130, [("#F59E0B", 0.55), ("#B45309", 0.45)]))
        c.drawPath(tent, P("#FDE68A", 0.8, stroke=7))
        add_glow(c, 540, 1000, 320, "#FB923C", 0.28)
        grill(c, 540, 1120, 0.78, t, 1.0)
        thin = e_io(prog(t, T["smoke4"] - 0.2, T["smoke4"] + 0.5))
        for i in range(3):
            u = (t * 0.25 + i / 3) % 1.0
            puff(c, 540 + 10 * math.sin(u * 6 + i), 960 - 200 * u, 16 + 22 * u, "#CBD5E1", 0.22 * thin * (1 - u), k=i)
        alarm_unit(c, 540, 770, 62, t, led="#475569", led_on=0.0)
        co_cloud(c, t, 400, 690, 820, 1080, 7, 0.35, seed=9, drift=22, s=0.7)
        c.restore()
        foot(c, "#0E1410")

    def ui_tent(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "charcoal", s("break4") + 0.2, T["smoke4"] - 0.1, accent=FLAME, size=52)
        self.chip(540, 330, "fewsmoke", T["smoke4"] - 0.1, T["warns"] - 0.3, accent=HILITE, size=52)
        self.chip(540, 330, "nowarn", T["warns"] - 0.3, s("fix4") - 0.1, accent=NO_RED, size=52)
        self.badge("alert", T["b4"], s("fix4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: outside (fix4)
    def draw_outside(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.22, 0.3
        vrect(c, 0, 250, W, 1000, ["#101733", "#1B2350", "#101733"])
        for i, (key, ic) in enumerate((("home", icon_house), ("car", icon_car), ("tent", icon_tent))):
            x = 190 + i * 350
            k = e_back(prog(t, T["never"] - 0.1 + 0.12 * i, T["never"] + 0.3 + 0.12 * i))
            if k <= 0:
                continue
            pop_card(c, x, 560, k)
            card(c, x, 560)
            ic(c, x, 565, 1.0)
            no_sign(c, x, 560, 105, e_io(prog(t, T[key], T[key] + 0.45)))
            c.restore()
        ko = e_back(prog(t, T["outside"] - 0.5, T["outside"]))
        if ko > 0:
            pop_card(c, 540, 1000, ko)
            c.save()
            c.clipRRect(rr(90, 800, 900, 390, 40), skia.ClipOp.kIntersect, True)
            vrect(c, 90, 800, 900, 390, ["#2B3A8A", "#7C5BA8", "#F2A66B"], [0.0, 0.6, 1.0])
            c.drawRect(R(90, 1090, 900, 100), P("#2C3B2A"))
            c.drawRect(R(180, 960, 26, 140), P("#5B3A22"))
            c.drawCircle(193, 930, 90, P("#2F6B3A"))
            c.drawCircle(150, 970, 60, P("#3A7D44"))
            c.drawCircle(860, 900, 44, P("#FFE9A8"))
            add_glow(c, 860, 900, 160, "#FFE9A8", 0.4)
            c.restore()
            c.drawRRect(rr(90, 800, 900, 390, 40), P("#FFFFFF", 0.3, stroke=3))
            grill(c, 540, 1150, 0.8, t, 1.0)
            for i in range(6):
                u = (t * 0.3 + i / 6) % 1.0
                puff(c, 540 + 90 * u + 20 * math.sin(u * 6 + i), 990 - 230 * u, 30 + 60 * u, "#E2E8F0", 0.55 * (1 - u) * min(1.0, u * 8), k=i)
            c.restore()
        foot(c, "#101733")

    def ui_outside(self, c, t, tw):
        T, s = self.T, self.tl.s
        end = s("cta") - 0.1
        self.chip(540, 330, "never", T["never"] - 0.2, T["outside"] - 0.4, accent=NO_RED, size=52)
        self.chip(540, 330, "outside", T["outside"] - 0.4, end, accent=GOOD, size=52)
        for i, key in enumerate(("home", "car", "tent")):
            self.chip(190 + i * 350, 740, key, T["never"] + 0.2 + 0.12 * i, end, accent=NO_RED, size=34)
        self.badge("check", T["f4"], end - 0.05, x=950, y=520)

    # ------------------------------------------------------------------ set: numbers (stat)
    def draw_numbers(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.25, 0.3
        vrect(c, 0, 250, W, 1010, ["#101733", "#1B2350", "#101733"])
        k1 = e_back(prog(t, T["s1"] - 0.2, T["s1"] + 0.3))
        if k1 > 0:                                                                                 # four beeps
            pop_card(c, 200, 960, k1)
            ring = e_io(prog(t, T["s1"], T["s1"] + 0.3))
            alarm_unit(c, 200, 960, 100, t, led="#FF4D4F", led_on=0.7 + 0.3 * math.sin(t * 8), ring=ring, ring_col="#FFD43B", label="CO")
            for i in range(4):
                on = e_io(prog(t, T["s1"] + 0.15 + 0.3 * i, T["s1"] + 0.3 + 0.3 * i))
                c.drawCircle(125 + i * 50, 810, 17, P("#334155"))
                if on > 0:
                    add_glow(c, 125 + i * 50, 810, 46, "#FFD43B", 0.6 * on)
                    c.drawCircle(125 + i * 50, 810, 17, P("#FFD43B", on))
            c.restore()
        k2 = e_back(prog(t, T["s2"] - 0.2, T["s2"] + 0.3))
        if k2 > 0:                                                                                 # out of the door, call for help
            pop_card(c, 540, 960, k2)
            c.drawRRect(rr(380, 800, 130, 310, 10), P("#0B1224"))
            vrect(c, 388, 810, 114, 290, ["#7DD3FC", "#FDE68A"])
            c.drawRRect(rr(360, 800, 30, 310, 8), P("#8B6B4A"))
            stroke_pts(c, [(525, 900), (585, 900)], "#34D399", 10)
            poly(c, [(583, 878), (583, 922), (620, 900)], "#34D399")
            person(c, 640, 1110, 190, "#5B8DEF", t, pose="walk", face=1)
            c.drawRRect(rr(704, 940, 66, 116, 12), P("#0F172A"))
            c.drawRRect(rr(711, 952, 52, 88, 8), P("#34D399", 0.85))
            c.drawCircle(737, 1000, 12, P("#FFFFFF"))
            c.restore()
        k3 = e_back(prog(t, T["s3"] - 0.2, T["s3"] + 0.3))
        if k3 > 0:                                                                                 # a calendar page
            pop_card(c, 900, 960, k3)
            c.drawRRect(rr(810, 840, 180, 240, 20), P("#F8FAFC"))
            c.drawRRect(rr(810, 840, 180, 60, 20), P("#EF4444"))
            c.drawRect(R(810, 870, 180, 30), P("#EF4444"))
            for dx in (850, 950):
                c.drawRRect(rr(dx - 6, 822, 12, 40, 6), P("#334155"))
            text(c, "5-7", 900, 1020, 78, "#0F172A", "Poppins-Black")
            c.restore()
        foot(c, "#101733")

    def ui_numbers(self, c, t, tw):
        pass

    # ------------------------------------------------------------------ set: calm (tag)
    def draw_calm(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (700, 520), 0.2, 0.4
        room(c, 0, 250, W, 880, wall="#1E2742", floor="#2A3252", t=t, lamp=False)
        window_night(c, 110, 430, 260, 330, t, moon=True)
        c.drawRRect(rr(450, 800, 540, 200, 44), P("#3D4A7A"))
        c.drawRRect(rr(430, 940, 580, 190, 40), P("#52609A"))
        c.drawRRect(rr(430, 940, 580, 24, 12), P("#FFFFFF", 0.12))
        c.drawCircle(520, 900, 44, P("#E8B48A"))
        c.drawRRect(rr(540, 880, 400, 130, 56), P("#F59E0B"))
        c.drawRRect(rr(540, 880, 400, 26, 13), P("#FFFFFF", 0.18))
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1.0
            text(c, "z", 600 + 50 * i + 14 * u, 850 - 90 * u - 24 * i, 52 + 18 * i, "#CBD5E1", "Poppins-Black", a=(1 - u) * 0.9)
        k = e_back(prog(t, s("tag") + 0.05, s("tag") + 0.5))
        pop_card(c, 700, 560, k)
        alarm_unit(c, 700, 560, 120, t, led="#34D399", led_on=0.5 + 0.5 * math.sin(t * 2.0), label="CO")
        c.restore()
        add_glow(c, 560, 800, 380, "#FFB454", 0.10)
        foot(c, "#1E2742")

    def ui_calm(self, c, t, tw):
        T = self.T
        self.chip(540, 330, "oneal", T["one"] - 0.2, T["hope"] - 0.2, accent=HILITE, size=54)
        self.chip(540, 330, "hopec", T["hope"] - 0.2, self.duration + 1, accent=GOOD, size=50)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.4, 75.0), -22), (T["see"], sfx.pop(161), -8), (T["smell"], sfx.pop(162), -8), (T["taste"], sfx.pop(163), -8)]
        ev += [(T["air"], sfx.sizzle(0.5, 164), -14), (T["b1"], sfx.womp(), -10), (T["b1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 165), -6), (T["alarm"], sfx.pop(166), -6), (T["cell"], sfx.pop(167), -6)]
        ev += [(T["signal"] + 0.2 + 0.3 * i, sfx.beep(2900.0, 0.12), -12) for i in range(4)]
        ev += [(T["f1"], sfx.ding(), -8), (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 168), -6), (T["enough"], sfx.thunk(169), -8), (T["b2"], sfx.womp(), -10),
               (T["b2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["no"] + 0.5 + 0.3 * i, sfx.beep(3100.0, 0.1), -14) for i in range(3)]
        ev += [(T["sensor2"] + 0.1 + 0.3 * i, sfx.beep(2900.0, 0.12), -12) for i in range(3)]
        ev += [(T["f2"], sfx.ding(), -8), (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 170), -6)]
        ev += [(T["takes"] + 0.25 + 0.35 * i, sfx.thunk(171 + i), -8) for i in range(4)]
        ev += [(T["b3"], sfx.womp(), -10), (T["b3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, True, 176), -6), (T["time"], sfx.tick(), -8), (T["hours"] + 0.3, sfx.beep(2900.0, 0.12), -12),
               (T["lot"] + 0.3, sfx.beep(2900.0, 0.12), -12), (T["f3"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 177), -6), (T["smoke4"], sfx.sizzle(0.5, 178), -14), (T["b4"], sfx.womp(), -10),
               (T["b4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, True, 179), -6), (T["home"], sfx.thunk(180), -8), (T["car"], sfx.thunk(181), -8),
               (T["tent"], sfx.thunk(182), -8), (T["outside"], sfx.whoosh(0.6, True, 183), -10), (T["f4"], sfx.ding(), -8),
               (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(T["finds"], sfx.whoosh(0.6, True, 184), -10), (T["sensor"], sfx.sparkle(0.8, 10, 185), -10), (T["nose"], sfx.thunk(186), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 187), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["s1"] + 0.15 + 0.3 * i, sfx.beep(2900.0, 0.12), -14) for i in range(4)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 188), -6), (T["one"], sfx.pop(189), -6), (T["hope"], sfx.chime(), -8),
               (T["hear"], sfx.ding(), -6)]
        return ev


NAME = "coalarm"
EPISODE = CoAlarm
