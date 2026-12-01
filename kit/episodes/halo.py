"""Episode 130 - the halo of a Formula 1 car (Formula 1 / FIA "How to make an F1 halo" and "halo strong enough to hold a bus",
Autocar and ESPN on the Bahrain 2020 crash: a grade 5 titanium hoop of about 7 kg, three mounting points on the car's
carbon-fibre tub, a 12-tonne load test before it may race, the 5-second exit rule, on every car since 2018; in Bahrain in
2020 it parted a steel barrier and the driver walked out of the fire).  v2 look, look-3 finish.  A made-up blue car, an
orange helmet, no logos, no real people.

Sets: cockpit (hook: the car from the front, the hoop glows and a red bus lands on it; break1: the hoop pops away, a tyre
flies at the open head; cta; closer, for the cover), build (fix1: the titanium hoop and a strength / weight gauge; break2:
the hoop floats loose and drifts off; fix2: three arms and three numbered bolts, a hit spreads through the whole car;
reveal: a tyre hits the hoop and is thrown over the head), press (break3: a heavy iron block above the hoop; fix3: a
press pushes down to 12 tonnes, a bus beside the dial, a chequered flag), escape (break4: flames and a padlock over the
cockpit; fix4: the driver climbs out against a 5-second stopwatch), bahrain (stat: the hoop on a scale, 7 kg; a steel
barrier parted by the hoop, the driver walks out), kitchen (tag: a toy bus on a hoop on the counter, a man walks into the
open cabinet door).
"""
from v2_base import *  # noqa: F401,F403
from tappay import cross, stopwatch, padlock  # noqa: E402

TI = ("#F4F8FC", "#A9BBCF", "#5E7390")
BODY = ("#6AA6FF", "#2F62E6", "#1B2E8C")
HELM = ("#FFD596", "#FF9F43", "#BF5F17")
SUIT = ("#F8FAFC", "#CBD5E1", "#64748B")
IRON = ("#C9D3E0", "#7B8799", "#374152")
ELEC = "#FDE047"
SKYB = "#7DD3FC"
HOT = "#FB923C"


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def path_of(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


# ---------------------------------------------------------------------------------------------- the car, the hoop, props
def tyre(c, x, y, w, h, a=1.0):
    c.drawRRect(rr(x - w / 2 + 6, y - h / 2 + 14, w, h, w * 0.3), P("#000000", 0.35 * a, blur=10))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, w * 0.3),
                lin_paint(x - w / 2, 0, x + w / 2, 0, ["#0B0E16", "#2D3446", "#0B0E16"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, w * 0.3), P("#FFFFFF", 0.2 * a, stroke=3))
    c.drawRRect(rr(x - w * 0.3, y - h * 0.36, w * 0.6, h * 0.07, 5), P("#FDE047", 0.9 * a))
    for k in range(3):
        yy = y - h * 0.12 + k * h * 0.14
        c.drawLine(x - w * 0.3, yy, x + w * 0.3, yy, P("#000000", 0.45 * a, stroke=3))


def helmet(c, x, y, r, a=1.0, rot=0.0, scared=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawCircle(0, 0, r, rad_paint(-r * 0.3, -r * 0.45, r * 1.5, [HELM[0], HELM[1], HELM[2]], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-r * 0.88, -r * 0.24, r * 1.76, r * 0.5, r * 0.25), lin_paint(0, -r * 0.24, 0, r * 0.26, ["#25375C", "#05080F"], a=a))
    c.drawArc(R(-r * 0.7, -r * 0.2, r * 1.4, r * 0.34), 195, 70, False, P("#FFFFFF", 0.55 * a, stroke=max(3.0, r * 0.06)))
    c.drawCircle(0, 0, r, P("#FFFFFF", 0.3 * a, stroke=3))
    if scared > 0:
        for sg in (-1, 1):
            c.drawOval(R(sg * r * 0.33 - r * 0.15, -r * 0.14, r * 0.3, r * 0.3), P("#FFFFFF", scared * a))
            c.drawCircle(sg * r * 0.33, 0, r * 0.07, P("#0B1220", scared * a))
    c.restore()


BODY_PTS = [(-150, -45), (-255, 40), (-262, 170), (-130, 262), (130, 262), (262, 170), (255, 40), (150, -45)]


def f1_front(c, x, y, s, t, a=1.0, head=True, shake=0.0, scared=0.0, glow=0.0, flash=0.0):
    """A made-up Formula 1 car seen from the front. (x, y) is the middle of the helmet, s the scale (1 = about 820 px across).
    glow 0..1 lights the whole body (a hit spreading through the car), flash 0..1 a white flash on the body."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sg in (-1, 1):
        tyre(c, sg * 330, 150, 150, 250, a)
    c.drawRRect(rr(-400, 296, 800, 40, 16), lin_paint(0, 296, 0, 336, [BODY[1], BODY[2]], a=a))
    for sg in (-1, 1):
        c.drawRRect(rr(sg * 392 - 8, 262, 16, 90, 6), P("#E2E8F0", 0.9 * a))
    c.drawPath(path_of([(-72, 90), (72, 90), (50, 310), (-50, 310)]), lin_paint(-72, 0, 72, 0, [BODY[2], BODY[0], BODY[2]], [0.0, 0.5, 1.0], a))
    body = path_of(BODY_PTS)
    c.drawPath(body, lin_paint(-250, -45, 250, 262, [BODY[0], BODY[1], BODY[2]], [0.0, 0.5, 1.0], a))
    c.drawPath(body, P("#FFFFFF", 0.35 * a, stroke=4))
    c.drawRRect(rr(-30, 120, 60, 150, 14), P("#F8FAFC", 0.9 * a))
    text(c, "7", 0, 235, 90, "#1B2E8C", "Poppins-Black", a=a)
    if glow > 0:
        add_glow(c, 0, 90, 360, ELEC, 0.55 * glow * a)
        c.drawPath(body, P(ELEC, 0.9 * glow * a, stroke=10))
    if flash > 0:
        c.drawPath(body, P("#FFFFFF", 0.5 * flash * a))
    hole = rr(-112, -78, 224, 160, 64)
    c.drawRRect(hole, P("#05070D", a))
    if head:
        c.save()
        c.clipRRect(hole, skia.ClipOp.kIntersect, True)
        c.drawRRect(rr(-98, 44, 196, 100, 44), lin_paint(0, 44, 0, 144, [SUIT[0], SUIT[1], SUIT[2]], a=a))
        c.restore()
        helmet(c, 0, 0, 60, a=a, rot=shake, scared=scared)
    c.restore()


HALO_ARCH = [(-198, -20), (-146, -126), (-62, -178), (0, -186), (62, -178), (146, -126), (198, -20)]


def tube(c, pts, w, a=1.0, glow=0.0):
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1):
        p.quadTo(pts[i][0], pts[i][1], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
    p.lineTo(*pts[-1])
    if glow > 0:
        c.drawPath(p, P(SKYB, 0.5 * glow * a, stroke=w * 1.9, blur=w * 0.7))
    c.drawPath(p, P(TI[2], a, stroke=w))
    c.drawPath(p, P(TI[1], a, stroke=w * 0.72))
    c.save()
    c.translate(-w * 0.12, -w * 0.14)
    c.drawPath(p, P(TI[0], 0.9 * a, stroke=w * 0.26))
    c.restore()


def halo(c, x, y, s, a=1.0, k=1.0, glow=0.0, legs=1.0, pillar=1.0, bolts=(0.0, 0.0, 0.0), t=0.0, lift=0.0, rot=0.0, nums=False):
    """The halo seen from the front, origin at the middle of the helmet. k pops it in, legs / pillar extend the arms down to
    their mounting points, bolts light the three bolts (and nums puts 1 2 3 beside them)."""
    if a <= 0 or k <= 0:
        return
    c.save()
    c.translate(x, y + lift)
    c.rotate(rot)
    kk = s * (0.78 + 0.22 * min(1.0, k))
    c.scale(kk, kk)
    a = a * min(1.0, k * 3)
    yb = lerp(-20, 80, legs)
    yp = lerp(-186, 100, pillar)
    if pillar > 0:
        tube(c, [(0, -186), (0, yp)], 30, a, glow)
    if legs > 0:
        for sg in (-1, 1):
            tube(c, [(sg * 198, -20), (sg * 196, yb)], 26, a, glow)
    tube(c, HALO_ARCH, 26, a, glow)
    for i, (bx, by) in enumerate(((-196, 80), (0, 100), (196, 80))):
        b = bolts[i]
        if b > 0:
            add_glow(c, bx, by, 70, ELEC, 0.7 * b * a)
            c.drawCircle(bx, by, 17, P("#1E293B", a))
            c.drawCircle(bx, by, 17, P(ELEC, a, stroke=5))
            c.drawLine(bx - 9, by, bx + 9, by, P("#FFFFFF", a, stroke=4))
            if nums:
                text(c, str(i + 1), bx + (-52 if i == 0 else 52 if i == 2 else 0), by + (24 if i != 1 else 62), 50, ELEC, "Poppins-Black", a=a * min(1.0, b * 2))
    c.restore()


def bus(c, x, y, w, a=1.0, rot=0.0):
    """A red double-decker, bottom middle at (x, y)."""
    if a <= 0:
        return
    h = w * 0.40
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawRRect(rr(-w / 2 + 6, -h - 8 + 14, w, h, 18), P("#000000", 0.35 * a, blur=12))
    c.drawRRect(rr(-w / 2, -h - 8, w, h, 18), lin_paint(0, -h - 8, 0, -8, ["#FF6B6B", "#E11D48", "#9F1239"], a=a))
    for row in range(2):
        for k in range(6):
            c.drawRRect(rr(-w / 2 + w * 0.07 + k * w * 0.145, -h - 8 + h * 0.1 + row * h * 0.36, w * 0.11, h * 0.25, 6), P("#BFE9FF", 0.95 * a))
    c.drawRect(R(-w / 2, -8 - h * 0.17, w, h * 0.05), P("#FFFFFF", 0.55 * a))
    for sg in (-1, 1):
        c.drawCircle(sg * w * 0.3, -8, h * 0.2, P("#0B0E16", a))
        c.drawCircle(sg * w * 0.3, -8, h * 0.09, P("#94A3B8", a))
    c.restore()


def wheel(c, x, y, r, rot, a=1.0):
    """A loose tyre, face on."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawCircle(0, 0, r, P("#0B0E16", a))
    c.drawCircle(0, 0, r, P("#3B4458", a, stroke=r * 0.1))
    c.drawCircle(0, 0, r * 0.52, P("#94A3B8", a))
    c.drawCircle(0, 0, r * 0.52, P("#64748B", a, stroke=r * 0.07))
    for k in range(5):
        th = math.radians(k * 72)
        c.drawLine(0, 0, r * 0.5 * math.cos(th), r * 0.5 * math.sin(th), P("#334155", a, stroke=r * 0.06))
    c.drawCircle(0, 0, r * 0.1, P("#0B0E16", a))
    c.drawArc(R(-r * 0.86, -r * 0.86, r * 1.72, r * 1.72), -30, 60, False, P("#FDE047", 0.9 * a, stroke=r * 0.07))
    c.restore()


def stars(c, x, y, t, a=1.0, r=80):
    for i in range(3):
        th = t * 5 + i * 2.094
        sx, sy = x + r * math.cos(th), y + 0.38 * r * math.sin(th)
        p = skia.Path()
        for k in range(10):
            rad = 17 if k % 2 == 0 else 7
            ang = math.radians(-90 + k * 36)
            (p.moveTo if k == 0 else p.lineTo)(sx + rad * math.cos(ang), sy + rad * math.sin(ang))
        p.close()
        c.drawPath(p, P(ELEC, a))


def dial(c, x, y, r, val, vmax=12.0, a=1.0, done=0.0):
    """A half-circle gauge with a needle, centred at (x, y), reading val of vmax."""
    if a <= 0:
        return
    add_glow(c, x, y, r * 1.5, SKYB, 0.2 * a)
    c.drawCircle(x, y, r * 1.08, lin_paint(x - r, y - r, x + r, y + r, ["#E2E8F0", "#64748B"], a=a))
    c.drawCircle(x, y, r * 0.98, P("#0B1630", a))
    c.drawArc(R(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6), 150, 240, False, P("#334155", a, stroke=r * 0.13))
    c.drawArc(R(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6), 150, 240 * clamp(val / vmax), False, P(GOOD if done > 0.5 else HOT, a, stroke=r * 0.13))
    for k in range(13):
        th = math.radians(150 + k * 20)
        c.drawLine(x + r * 0.92 * math.cos(th), y + r * 0.92 * math.sin(th), x + r * 0.7 * math.cos(th), y + r * 0.7 * math.sin(th), P("#CBD5E1", a, stroke=3))
    th = math.radians(150 + 240 * clamp(val / vmax))
    c.drawLine(x, y, x + r * 0.7 * math.cos(th), y + r * 0.7 * math.sin(th), P("#F8FAFC", a, stroke=max(5.0, r * 0.05)))
    c.drawCircle(x, y, r * 0.09, P("#F8FAFC", a))
    text(c, "%d t" % int(round(val)), x, y + r * 0.62, r * 0.36, GOOD if done > 0.5 else "#FFFFFF", "Poppins-Black", a=a)


def flag(c, x, y, s, t, a=1.0):
    """A chequered flag on a pole, pole foot at (x, y)."""
    if a <= 0:
        return
    c.drawLine(x, y, x, y - 260 * s, P("#CBD5E1", a, stroke=10 * s))
    for i in range(4):
        for j in range(3):
            wav = 6 * s * math.sin(t * 6 + i * 0.9)
            c.drawRect(R(x + 6 + i * 44 * s, y - 260 * s + j * 40 * s + wav, 44 * s, 40 * s), P("#FFFFFF" if (i + j) % 2 == 0 else "#0B0E16", a))


class Halo(EpisodeV2):
    BUILD_NO = 130
    LOOK = 3
    FIRST_SET = "cockpit"
    CLEAR = "#060A18"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "F1 HALO", "ar_sa": "حلقة الفورمولا"}
    EMPH = {"en": ["HOOP", "BUS", "ROOF", "TITANIUM", "STEEL", "LIGHTER", "USELESS", "ARMS", "BOLT", "HEAVY", "TWELVE", "TONS",
                   "TRAP", "FIRE", "FIVE", "SECONDS", "VELCRO", "FOLLOW", "SEVEN", "BAHRAIN", "2020", "WALKED", "CONGRATS",
                   "YOURSELF", "CABINET"],
            "ar_sa": ["حلقة", "باص", "مكشوف", "التيتانيوم", "الحديد", "أخف", "تنفع", "أذرع", "تربطها", "ثقيل", "اثني", "طن",
                      "تحبس", "النار", "خمس", "ثواني", "الفيلكرو", "تابعنا", "سبع", "البحرين", "ألفين", "طلع", "مبروك",
                      "بنفسك", "دولاب"]}
    KEYS = {"ar_sa": {
        ("hook", "DRIVER"): "سائق", ("hook", "HOOP"): "حلقة", ("hook", "BUS"): "باص",
        ("break1", "HEAD"): "راس", ("break1", "ROOF"): "مكشوف", ("break1", "PROTECT"): "نحميه",
        ("fix1", "HOOP"): "حلقة", ("fix1", "TITANIUM"): "التيتانيوم", ("fix1", "STRONG"): "قوي", ("fix1", "STEEL"): "الحديد",
        ("fix1", "LIGHTER"): "أخف",
        ("break2", "AIR"): "الهوا", ("break2", "USELESS"): "تنفع", ("break2", "HOLDS"): "يثبتها", ("break2", "CAR"): "بالسيارة",
        ("fix2", "ARMS"): "أذرع", ("fix2", "BOLT"): "تربطها", ("fix2", "BODY"): "بجسم", ("fix2", "HIT"): "الضربة",
        ("fix2", "SPREADS"): "تتوزع", ("fix2", "WHOLE"): "كل",
        ("break3", "HEAVY"): "ثقيل", ("break3", "LANDS"): "نزل",
        ("fix3", "TEST"): "يختبرونها", ("fix3", "TWELVE"): "اثني", ("fix3", "TONS"): "طن", ("fix3", "BUS"): "باص",
        ("fix3", "RACE"): "تتحمل",
        ("break4", "TRAP"): "تحبس", ("break4", "FIRE"): "النار",
        ("fix4", "CLIMB"): "يطلع", ("fix4", "FIVE"): "خمس", ("fix4", "SECONDS"): "ثواني", ("fix4", "HOOP"): "الحلقة",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "VELCRO"): "الفيلكرو",
        ("reveal", "HOOP"): "حلقة", ("reveal", "ARMS"): "أذرع", ("reveal", "HIT"): "الضربة", ("reveal", "HEAD"): "الراس",
        ("reveal", "CLEAR"): "سليم",
        ("stat", "SEVEN"): "سبع", ("stat", "BAHRAIN"): "البحرين", ("stat", "2020"): "ألفين", ("stat", "PARTED"): "شقت",
        ("stat", "BARRIER"): "حاجز", ("stat", "WALKED"): "طلع",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BUS"): "باص", ("tag", "CABINET"): "دولاب"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: Velcro"),
                   "stat": [],
                   "stat2": [("7 kg", "THE HALO'S WEIGHT"), ("2020", "BAHRAIN: THE DRIVER WALKED OUT")],
                   "L": {"hoop": "THE HALO", "bus": "IT HOLDS UP A BUS",
                         "noroof": "THE HEAD HAS NO ROOF", "protect": "SO HOW DO YOU PROTECT IT?",
                         "ti": "A HOOP OF TITANIUM", "strong": "AS STRONG AS STEEL", "light": "BUT MUCH LIGHTER",
                         "g1": "STEEL: STRENGTH", "g2": "TITANIUM: STRENGTH", "g3": "STEEL: WEIGHT", "g4": "TITANIUM: WEIGHT",
                         "air": "A HOOP IN THE AIR IS USELESS", "holds": "WHAT HOLDS IT TO THE CAR?",
                         "arms": "THREE ARMS, THREE BOLTS", "spread": "THE HIT SPREADS THROUGH THE CAR",
                         "heavy": "SOMETHING VERY HEAVY LANDS",
                         "test": "THE TEST: 12 TONS PUSHING DOWN", "bus12": "ABOUT A BUS", "race": "PASS FIRST, THEN RACE",
                         "trap": "COULD THE HOOP TRAP THE DRIVER?", "fire": "THE CAR CATCHES FIRE",
                         "five": "OUT IN UNDER 5 SECONDS", "either": "HOOP OR NO HOOP",
                         "takes": "THE HOOP TAKES THE HIT", "clear": "THE HEAD STAYS CLEAR",
                         "name": "FORMULA 1 HALO",
                         "kg": "ABOUT 7 KG", "bah": "BAHRAIN, 2020", "parted": "IT PARTED A STEEL BARRIER",
                         "cabbus": "HOLDS UP A BUS", "cab": "BUT NOT THE CABINET DOOR"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الفيلكرو"),
                      "stat": [],
                      "stat2": [("7", "كيلو: وزن الحلقة"), ("2020", "البحرين: السائق طلع بنفسه")],
                      "L": {"hoop": "حلقة الحماية", "bus": "تتحمل وزن باص",
                            "noroof": "الراس مكشوف", "protect": "كيف نحميه؟",
                            "ti": "حلقة من التيتانيوم", "strong": "قوية مثل الحديد", "light": "وأخف منه بكثير",
                            "g1": "الحديد: القوة", "g2": "التيتانيوم: القوة", "g3": "الحديد: الوزن", "g4": "التيتانيوم: الوزن",
                            "air": "الحلقة في الهوا ما تنفع", "holds": "وش اللي يثبتها بالسيارة؟",
                            "arms": "ثلاث أذرع، ثلاث براغي", "spread": "الضربة تتوزع على كل الجسم",
                            "heavy": "ولو نزل عليها شي ثقيل؟",
                            "test": "الاختبار: ضغط 12 طن", "bus12": "تقريباً وزن باص", "race": "تنجح أول، وبعدين تسابق",
                            "trap": "ما تحبس السائق؟", "fire": "ولو شبّت النار",
                            "five": "يطلع في أقل من 5 ثواني", "either": "مع الحلقة وبدونها",
                            "takes": "الحلقة تاخذ الضربة", "clear": "الراس يبقى سليم",
                            "name": "حلقة حماية الفورمولا",
                            "kg": "حوالي 7 كيلو", "bah": "البحرين، 2020", "parted": "شقّت حاجز حديد",
                            "cabbus": "تتحمل وزن باص", "cab": "بس مو باب الدولاب"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "driver": ("hook", "DRIVER", 0.25), "hoop": ("hook", "HOOP", 0.55), "bus": ("hook", "BUS", 0.88),
            "head": ("break1", "HEAD", 0.25), "roof": ("break1", "ROOF", 0.5), "protect": ("break1", "PROTECT", 0.85),
            "hoop1": ("fix1", "HOOP", 0.2), "ti": ("fix1", "TITANIUM", 0.4), "strong": ("fix1", "STRONG", 0.62),
            "steel": ("fix1", "STEEL", 0.75), "lighter": ("fix1", "LIGHTER", 0.95),
            "air": ("break2", "AIR", 0.35), "useless": ("break2", "USELESS", 0.55), "holds": ("break2", "HOLDS", 0.75),
            "car": ("break2", "CAR", 0.93),
            "arms": ("fix2", "ARMS", 0.2), "bolt": ("fix2", "BOLT", 0.32), "body": ("fix2", "BODY", 0.52),
            "hit": ("fix2", "HIT", 0.7), "spreads": ("fix2", "SPREADS", 0.8), "whole": ("fix2", "WHOLE", 0.92),
            "heavy": ("break3", "HEAVY", 0.65), "lands": ("break3", "LANDS", 0.85),
            "test": ("fix3", "TEST", 0.25), "twelve": ("fix3", "TWELVE", 0.4), "tons": ("fix3", "TONS", 0.5),
            "bus3": ("fix3", "BUS", 0.72), "race": ("fix3", "RACE", 0.95),
            "trap": ("break4", "TRAP", 0.4), "fire": ("break4", "FIRE", 0.92),
            "climb": ("fix4", "CLIMB", 0.45), "five": ("fix4", "FIVE", 0.68), "seconds": ("fix4", "SECONDS", 0.78),
            "hoop4": ("fix4", "HOOP", 0.88),
            "follow": ("cta", "FOLLOW", 0.1), "velcro": ("cta", "VELCRO", 0.85),
            "hoop5": ("reveal", "HOOP", 0.15), "arms5": ("reveal", "ARMS", 0.45), "hit5": ("reveal", "HIT", 0.62),
            "head5": ("reveal", "HEAD", 0.8), "clear": ("reveal", "CLEAR", 0.95),
            "s1": ("stat", "SEVEN", 0.12), "bahrain": ("stat", "BAHRAIN", 0.36), "s2": ("stat", "2020", 0.46),
            "parted": ("stat", "PARTED", 0.6), "barrier": ("stat", "BARRIER", 0.72), "walked": ("stat", "WALKED", 0.92),
            "cong2": ("closer", "CONGRATS", 0.16),
            "bus6": ("tag", "BUS", 0.3), "cabinet": ("tag", "CABINET", 0.82)})
        T["roof"] = max(T["roof"], T["head"] + 0.3)
        T["protect"] = max(T["protect"], T["roof"] + 0.4)
        T["ti"] = max(T["ti"], T["hoop1"] + 0.3)
        T["strong"] = max(T["strong"], T["ti"] + 0.3)
        T["steel"] = max(T["steel"], T["strong"] + 0.3)
        T["lighter"] = max(T["lighter"], T["steel"] + 0.4)
        T["useless"] = max(T["useless"], T["air"] + 0.3)
        T["holds"] = max(T["holds"], T["useless"] + 0.3)
        T["car"] = max(T["car"], T["holds"] + 0.3)
        T["bolt"] = max(T["bolt"], T["arms"] + 0.35)
        T["body"] = max(T["body"], T["bolt"] + 0.35)
        T["hit"] = max(T["hit"], T["body"] + 0.4)
        T["spreads"] = max(T["spreads"], T["hit"] + 0.35)
        T["whole"] = max(T["whole"], T["spreads"] + 0.4)
        T["lands"] = max(T["lands"], T["heavy"] + 0.2)
        T["twelve"] = max(T["twelve"], T["test"] + 0.4)
        T["tons"] = max(T["tons"], T["twelve"] + 0.3)
        T["bus3"] = max(T["bus3"], T["tons"] + 0.5)
        T["race"] = max(T["race"], T["bus3"] + 0.4)
        T["five"] = max(T["five"], T["climb"] + 0.4)
        T["seconds"] = max(T["seconds"], T["five"] + 0.25)
        T["arms5"] = max(T["arms5"], T["hoop5"] + 0.3)
        T["hit5"] = max(T["hit5"], T["arms5"] + 0.3)
        T["clear"] = max(T["clear"], T["hit5"] + 0.5)
        T["bahrain"] = max(T["bahrain"], T["s1"] + 0.7)
        T["s2"] = max(T["s2"], T["bahrain"] + 0.2)
        T["parted"] = max(T["parted"], T["s2"] + 0.3)
        T["barrier"] = max(T["barrier"], T["parted"] + 0.3)
        T["walked"] = max(T["walked"], T["barrier"] + 0.5)
        T["cabinet"] = max(T["cabinet"], T["bus6"] + 1.2)
        self.cut(s("fix1") - 0.12, "build", -1)
        self.cut(s("break3") - 0.12, "press", 1)
        self.cut(s("break4") - 0.12, "escape", -1)
        self.cut(s("cta") - 0.12, "cockpit", 1)
        self.cut(s("reveal") - 0.12, "build", -1)
        self.cut(s("stat") - 0.12, "bahrain", 1)
        self.cut(s("closer") - 0.12, "cockpit", -1)
        self.cut(s("tag") - 0.2, "kitchen", 1)
        self.spans = [(T["roof"], T["lighter"]), (T["useless"], T["whole"]), (T["heavy"], T["race"]),
                      (min(T["trap"], T["fire"]), T["hoop4"])]
        self.shakes = [(T["bus"] + 0.2, 0.3, 5), (T["roof"] + 0.5, 0.35, 8), (T["useless"], 0.3, 5), (T["hit"], 0.3, 6),
                       (T["lands"], 0.4, 8), (T["fire"], 0.3, 5), (T["five"], 0.25, 4), (T["hit5"], 0.3, 6),
                       (T["parted"] + 0.1, 0.4, 8), (s("closer") + 0.2, 0.3, 5), (T["cabinet"] + 0.1, 0.35, 8)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1430", "#060A18"])

    # ------------------------------------------------------------------ shared pieces
    def floor(self, c, top="#14295C"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def backdrop(self, c, t, cols, glow=("#4C6FFF", 0.3), gxy=(540, 650)):
        vrect(c, 0, 0, W, 1260, cols, [0.0, 0.6, 1.0])
        add_glow(c, gxy[0], gxy[1], 620, glow[0], glow[1])
        for i in range(13):
            for j in range(15):
                x = (i * 96 + t * 6) % (W + 96) - 48
                c.drawCircle(x, 60 + j * 84, 2.5, P("#FFFFFF", 0.07))

    # ------------------------------------------------------------------ set: cockpit (hook, break1, cta, closer)
    def draw_cockpit(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.4, 0.3
        self.backdrop(c, t, ["#0C1233", "#1A2670", "#2A3C9E"], glow=("#5B8CFF", 0.3), gxy=(540, 700))
        z = lerp(0.84, 1.0, e_back(prog(t, s("hook"), s("hook") + 0.8))) if ph == "hook" else 1.0
        sc = (1.0 if ph == "closer" else 0.9) * z
        cy = 820 if ph == "closer" else 840
        bob = 6 * math.sin(t * 1.6)
        hoop_k, glow, shake, scared, flash = 1.0, 0.0, 0.0, 0.0, 0.0
        if ph == "hook":
            glow = bump(t, T["hoop"] - 0.1, T["hoop"] + 1.0)
        elif ph == "break1":
            hoop_k = 1.0 - e_in(prog(t, T["head"] - 0.05, T["head"] + 0.3))
        else:
            glow = 0.5 + 0.35 * math.sin(t * 3)
        hit = prog(t, T["roof"] + 0.45, T["roof"] + 0.55) * (1 - prog(t, T["roof"] + 0.55, T["roof"] + 1.1)) if ph == "break1" else 0.0
        if hit > 0 or (ph == "break1" and t > T["roof"] + 0.5):
            shake = 9 * math.sin(t * 40) * (1 - prog(t, T["roof"] + 0.5, T["roof"] + 1.3))
            scared = prog(t, T["roof"] + 0.5, T["roof"] + 0.6)
            flash = 0.6 * hit
        f1_front(c, 540, cy + bob, sc, t, shake=shake, scared=scared, flash=flash)
        halo(c, 540, cy + bob, sc, k=hoop_k, glow=glow, t=t)
        apex = cy + bob - 186 * sc - 6
        if ph == "hook":                                                        # the bus lands on the hoop
            u = e_back(prog(t, T["bus"] - 0.35, T["bus"] + 0.25))
            if u > 0:
                bus(c, 540, lerp(-200, apex, u), 560 * z, a=1.0)
        if ph == "break1":
            u = prog(t, T["roof"] - 0.05, T["roof"] + 0.5)                     # a tyre flies at the open head
            if 0 < u < 1.0:
                wheel(c, lerp(1160, 585, u), lerp(380, cy + bob - 30, u) - 90 * math.sin(math.pi * u), 100, t * 700, a=1.0)
            v = prog(t, T["roof"] + 0.5, T["roof"] + 1.1)
            if 0 < v < 1.0:
                wheel(c, lerp(585, 150, v), lerp(cy - 30, 330, v) - 120 * math.sin(math.pi * v), 100, t * 700, a=1 - v)
            if hit > 0:
                add_glow(c, 560, cy + bob - 20, 220, "#FFFFFF", 0.8 * hit)
                stars(c, 540, cy + bob - 150, t, a=prog(t, T["roof"] + 0.55, T["roof"] + 0.7) * (1 - prog(t, T["roof"] + 1.2, T["roof"] + 1.6)))
        self.floor(c, "#2A3C9E")

    def ui_cockpit(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hoop", T["hoop"] - 0.1, T["bus"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "bus", T["bus"] - 0.1, s("break1") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["bus"] + 0.4, s("break1") - 0.15, x=930, y=620)
        elif ph == "break1":
            self.red(T["roof"] + 0.5)
            self.chip(540, 340, "noroof", T["head"] - 0.1, T["protect"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "protect", T["protect"] - 0.1, s("fix1") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["roof"] + 0.5, s("fix1") - 0.2, x=930, y=620)
        elif ph == "closer":
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=ELEC, size=56)

    # ------------------------------------------------------------------ set: build (fix1, break2, fix2, reveal)
    def draw_build(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.backdrop(c, t, ["#08122E", "#102658", "#1B3F86"], glow=("#38BDF8", 0.25), gxy=(540, 760))
        sc, cy = (0.62, 600) if ph == "fix1" else (0.9, 820)
        shake, scared, glow, flash, bodyglow = 0.0, 0.0, 0.0, 0.0, 0.0
        hoop_k, legs, pillar, lift, rot, hx = 1.0, 1.0, 1.0, 0.0, 0.0, 0.0
        bolts = (0.0, 0.0, 0.0)
        if ph == "fix1":
            hoop_k = e_back(prog(t, T["hoop1"] - 0.1, T["hoop1"] + 0.5))
            lift = -140 * (1 - e_out(prog(t, T["hoop1"] - 0.1, T["hoop1"] + 0.5)))
            legs = pillar = 1.0
            glow = bump(t, T["strong"] - 0.2, T["strong"] + 0.9)
        elif ph == "break2":
            legs = pillar = 0.0
            lift = -90 - 14 * math.sin(t * 2.4)
            fall = e_in(prog(t, T["useless"], T["useless"] + 0.9))
            rot, hx = 28 * fall, 260 * fall
            lift += 520 * fall * fall
            hoop_k = 1 - prog(t, T["useless"] + 0.7, T["useless"] + 1.0)
        elif ph == "fix2":
            lift = -90 * (1 - e_out(prog(t, T["arms"] - 0.3, T["arms"] + 0.3)))
            legs = e_out(prog(t, T["arms"], T["arms"] + 0.45))
            pillar = e_out(prog(t, T["arms"] + 0.25, T["bolt"] + 0.2))
            bolts = tuple(e_back(prog(t, tt, tt + 0.25)) for tt in (T["bolt"] - 0.1, T["bolt"] + 0.15, T["bolt"] + 0.4))
            hit = prog(t, T["hit"], T["hit"] + 0.1) * (1 - prog(t, T["hit"] + 0.1, T["hit"] + 0.6))
            flash = 0.5 * hit
            bodyglow = bump(t, T["spreads"] - 0.1, T["whole"] + 0.9)
        else:
            glow = 0.4 + 0.3 * math.sin(t * 3)
            bolts = (1.0, 1.0, 1.0)
        hit5 = prog(t, T["hit5"], T["hit5"] + 0.08) * (1 - prog(t, T["hit5"] + 0.08, T["hit5"] + 0.5)) if ph == "reveal" else 0.0
        if ph == "break2":
            f1_front(c, 540, cy, sc, t)
        else:
            f1_front(c, 540, cy, sc, t, glow=bodyglow, flash=flash)
        halo(c, 540 + hx, cy, sc, k=hoop_k, glow=glow, legs=legs, pillar=pillar, bolts=bolts, t=t, lift=lift * sc, rot=rot, nums=(ph == "fix2"))
        apex = cy - 186 * sc
        if ph == "fix1":
            p = prog(t, T["strong"] - 0.2, T["strong"] + 0.3)
            q = prog(t, T["lighter"] - 0.6, T["lighter"] + 0.3)
            rows = [(self.L["g1"], 0.88 * e_out(prog(t, T["strong"], T["strong"] + 0.6)), "#94A3B8"),
                    (self.L["g2"], 0.88 * e_out(prog(t, T["strong"] + 0.3, T["strong"] + 0.9)), SKYB),
                    (self.L["g3"], 0.95 * e_out(prog(t, T["lighter"] - 0.5, T["lighter"] - 0.1)), "#94A3B8"),
                    (self.L["g4"], 0.55 * e_out(prog(t, T["lighter"] - 0.2, T["lighter"] + 0.4)), GOOD)]
            v2.gauge(c, 190, 880, rows, max(p, q), w=700)
        if ph == "fix2" and bodyglow > 0:                                       # the hit travels down the arms
            for sx in (-196, 0, 196):
                u = prog(t, T["hit"] + 0.05, T["spreads"] + 0.6)
                if 0 < u < 1.0:
                    add_glow(c, 540 + sx * sc * 0.9 * (1 - u * 0.2), lerp(apex, cy + 120 * sc, u), 60, "#FFFFFF", 0.8 * (1 - u))
            if hit5 == 0 and flash > 0:
                add_glow(c, 540, apex, 200, "#FFFFFF", 0.9 * flash * 2)
        if ph == "break2":
            for i, (qx, qy) in enumerate(((-330, -50), (350, -20), (-300, 260))):
                k = prog(t, T["holds"] - 0.1 + i * 0.2, T["holds"] + 0.3 + i * 0.2)
                text(c, "?", 540 + qx, cy + qy - 10 * math.sin(t * 3 + i), 120, ELEC, "Poppins-Black", a=k * (0.7 + 0.3 * math.sin(t * 4 + i)))
        if ph == "reveal":                                                      # a tyre hits the hoop and flies over the head
            u = prog(t, T["hit5"] - 0.55, T["hit5"])
            v = prog(t, T["hit5"], T["hit5"] + 0.75)
            if 0 < u < 1.0:
                wheel(c, lerp(1180, 600, u), lerp(apex - 250, apex - 30, u), 100, t * 700)
            elif v > 0 and v < 1.0:
                wheel(c, lerp(600, 60, v), lerp(apex - 30, apex - 300, v) - 110 * math.sin(math.pi * v), 100, t * 700, a=1 - v * 0.6)
            if hit5 > 0:
                add_glow(c, 590, apex - 30, 200, "#FFFFFF", 0.9 * hit5)
                sparks_shower(c, 590, apex - 20, t, T["hit5"], dur=0.6, n=22, speed=520)
        self.floor(c, "#1B3F86")

    def ui_build(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 340, "ti", T["hoop1"] - 0.1, T["strong"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "strong", T["strong"] - 0.1, T["lighter"] - 0.4, accent=ELEC, size=44)
            self.chip(540, 340, "light", T["lighter"] - 0.4, s("break2") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["lighter"] + 0.3, s("break2") - 0.15, x=930, y=620)
        elif ph == "break2":
            self.red(T["useless"])
            self.chip(540, 340, "air", T["air"] - 0.1, T["holds"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "holds", T["holds"] - 0.1, s("fix2") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["useless"], s("fix2") - 0.2, x=930, y=620)
        elif ph == "fix2":
            self.chip(540, 340, "arms", T["arms"] - 0.1, T["hit"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "spread", T["hit"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["whole"] + 0.3, s("break3") - 0.15, x=930, y=620)
        elif ph == "reveal":
            self.chip(540, 340, "takes", T["hoop5"] - 0.1, T["head5"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "clear", T["head5"] - 0.1, s("stat") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["clear"] + 0.2, s("stat") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: press (break3, fix3)
    def draw_press(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        self.backdrop(c, t, ["#150F33", "#2A1B66", "#43299A"], glow=("#8B5CF6", 0.28), gxy=(540, 720))
        sc, cy = 0.62, 1000
        apex = cy - 186 * sc
        f1_front(c, 540, cy, sc, t)
        loadk = 0.0
        if ph == "fix3":
            loadk = e_io(prog(t, T["twelve"] - 0.3, T["tons"] + 0.9))
        halo(c, 540, cy, sc, glow=0.6 * loadk, t=t, lift=3 * loadk)
        for sx in (150, 930):                                                    # the press frame
            c.drawRRect(rr(sx - 26, 420, 52, 560, 10), lin_paint(sx - 26, 0, sx + 26, 0, [IRON[1], IRON[0], IRON[2]], [0.0, 0.4, 1.0]))
        c.drawRRect(rr(110, 380, 860, 70, 16), lin_paint(0, 380, 0, 450, [IRON[0], IRON[1], IRON[2]]))
        if ph == "break3":
            fall = e_in(prog(t, T["lands"] - 0.45, T["lands"] + 0.05))
            yy = lerp(560, apex - 140, fall)
            if t < T["heavy"] - 0.2:
                yy = 520
            wk = e_back(prog(t, T["heavy"] - 0.3, T["heavy"] + 0.2))
            c.save()
            c.translate(540, yy)
            c.scale(0.4 + 0.6 * wk, 0.4 + 0.6 * wk)
            c.drawPath(path_of([(-170, -130), (170, -130), (260, 120), (-260, 120)]), lin_paint(0, -130, 0, 120, [IRON[0], IRON[1], IRON[2]], a=wk))
            c.drawPath(path_of([(-170, -130), (170, -130), (260, 120), (-260, 120)]), P("#FFFFFF", 0.45 * wk, stroke=5))
            text(c, "KG", 0, 40, 86, "#0F172A", "Poppins-Black", a=0.8 * wk)
            c.restore()
            hit = prog(t, T["lands"], T["lands"] + 0.1) * (1 - prog(t, T["lands"] + 0.1, T["lands"] + 0.6))
            if hit > 0:
                add_glow(c, 540, apex - 20, 260, WARN, 0.8 * hit)
        else:
            pl = lerp(560, apex - 30, e_io(prog(t, T["test"] - 0.1, T["twelve"] + 0.2)))   # the press plate comes down
            c.drawRRect(rr(300, 450, 480, 40, 12), lin_paint(0, 450, 0, 490, [IRON[1], IRON[2]]))
            c.drawRRect(rr(500, 490, 80, max(10.0, pl - 490), 8), lin_paint(500, 0, 580, 0, [IRON[1], IRON[0], IRON[2]], [0.0, 0.4, 1.0]))
            c.drawRRect(rr(330, pl, 420, 44, 12), lin_paint(0, pl, 0, pl + 44, [IRON[0], IRON[1], IRON[2]]))
            c.drawRRect(rr(330, pl, 420, 44, 12), P("#FFFFFF", 0.4, stroke=3))
            val = 12.0 * loadk
            dial(c, 840, 640, 110, val, done=prog(t, T["tons"] + 0.7, T["tons"] + 0.9))
            bk = e_back(prog(t, T["bus3"] - 0.2, T["bus3"] + 0.4))
            if bk > 0:
                bus(c, 250, 780 + 0 * bk, 330 * bk, a=min(1.0, bk))
                text(c, "= 12 t", 250, 890, 70, "#FFFFFF", "Poppins-Black", a=min(1.0, bk))
            fk = e_back(prog(t, T["race"] - 0.1, T["race"] + 0.4))
            if fk > 0:
                flag(c, 130, 1230, 0.9 * fk, t, a=min(1.0, fk))
        self.floor(c, "#43299A")

    def ui_press(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.red(T["lands"])
            self.chip(540, 340, "heavy", T["heavy"] - 0.2, s("fix3") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["lands"], s("fix3") - 0.2, x=930, y=620)
        elif ph == "fix3":
            self.chip(540, 340, "test", T["test"] - 0.1, T["bus3"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "bus12", T["bus3"] - 0.1, T["race"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "race", T["race"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["race"] + 0.2, s("break4") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: escape (break4, fix4)
    def draw_escape(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.4, 0.35
        self.backdrop(c, t, ["#240E14", "#4A1A24", "#6E2A2E"], glow=("#FB923C", 0.3), gxy=(540, 820))
        sc, cy = 0.85, 840
        out = 0.0
        if ph == "fix4":
            out = prog(t, T["climb"] - 0.3, T["five"] + 0.3)
        f1_front(c, 540, cy, sc, t, head=(out <= 0.0))
        halo(c, 540, cy, sc, glow=0.2, t=t)
        fp = e_out(prog(t, T["fire"] - 0.2, T["fire"] + 0.6)) if ph == "break4" else (1.0 - 0.7 * prog(t, T["five"], T["hoop4"] + 0.6))
        v2.flame(c, 540 + 215 * sc, cy + 30 * sc, 60, 200, t, power=fp * 0.75, seed=3, ang=-90)
        v2.flame(c, 540 - 200 * sc, cy + 50 * sc, 44, 130, t, power=fp * 0.6, seed=7, ang=-90)
        if ph == "break4":
            lk = e_back(prog(t, T["trap"] - 0.2, T["trap"] + 0.4))
            if lk > 0:
                c.save()
                c.translate(540, cy - 40)
                c.scale(lk, lk)
                padlock(c, 0, 0, 170, a=min(1.0, lk), shut=1.0)
                c.restore()
        else:
            if out > 0:                                                          # the driver climbs out over the left arm
                u = e_io(out)
                if u < 0.4:
                    k = u / 0.4
                    px, py = lerp(0, -110, k) * sc, lerp(20, -150, k) * sc
                else:
                    k = e_in((u - 0.4) / 0.6)
                    px, py = lerp(-110, -330, k) * sc, lerp(-150, 190, k) * sc
                c.save()
                c.translate(540 + px, cy + py)
                c.rotate(-30 * u)
                c.scale(0.9, 0.9)
                for sg in (-1, 1):
                    c.drawLine(sg * 52, 96, sg * 92, 30 - 20 * u, P(SUIT[1], 1.0, stroke=30))
                    c.drawLine(sg * 30, 170, sg * (38 + 22 * u), 262, P("#1E293B", 1.0, stroke=36))
                c.drawRRect(rr(-70, 52, 140, 130, 50), lin_paint(0, 52, 0, 182, [SUIT[0], SUIT[1], SUIT[2]]))
                helmet(c, 0, 0, 60)
                c.restore()
            sec = 5.0 * prog(t, T["climb"] - 0.3, T["seconds"] + 0.1)
            ck = e_back(prog(t, T["climb"] - 0.5, T["climb"] - 0.1))
            if ck > 0:
                c.save()
                c.translate(880, 600)
                c.scale(ck, ck)
                stopwatch(c, 0, 0, 100, 72.0 * sec, a=min(1.0, ck), arc=72.0 * sec)
                text(c, "%.1f s" % sec, 0, 190, 54, GOOD if sec >= 4.95 else "#FFFFFF", "Poppins-Black", a=min(1.0, ck))
                c.restore()
            xk = prog(t, T["hoop4"] - 0.1, T["hoop4"] + 0.5)
            if xk > 0:
                c.save()
                c.translate(540, cy - 20)
                padlock(c, 0, 0, 150, a=0.9 * (1 - xk * 0.5), shut=0.0)
                cross(c, 0, 0, 105, xk, 1.0)
                c.restore()
        self.floor(c, "#6E2A2E")

    def ui_escape(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.red(min(T["fire"], T["trap"]) - 0.1)
            first, second = ("trap", "fire") if T["trap"] <= T["fire"] else ("fire", "trap")
            acc = {"trap": WARN, "fire": HOT}
            self.chip(540, 340, first, T[first] - 0.1, T[second] - 0.1, accent=acc[first], size=44)
            self.chip(540, 340, second, T[second] - 0.1, s("fix4") - 0.12, accent=acc[second], size=44)
            self.badge("alert", min(T["fire"], T["trap"]), s("fix4") - 0.2, x=930, y=620)
        elif ph == "fix4":
            self.chip(540, 340, "five", T["climb"] - 0.1, T["hoop4"] - 0.1, accent=GOOD, size=44)
            self.chip(540, 340, "either", T["hoop4"] - 0.1, s("cta") - 0.12, accent=SKYB, size=44)
            self.badge("check", T["five"] + 0.3, s("cta") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: bahrain (stat)
    def draw_bahrain(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.backdrop(c, t, ["#0B1430", "#14295C", "#1C3B7A"], glow=("#38BDF8", 0.22), gxy=(540, 820))
        sl = e_io(prog(t, T["bahrain"] - 0.35, T["bahrain"] + 0.35))          # the scale slides out, the barrier slides in
        ox = -1100 * sl
        c.save()
        c.translate(ox, 0)
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        c.drawRRect(rr(190, 1010, 700, 150, 40), lin_paint(0, 1010, 0, 1160, ["#E2E8F0", "#94A3B8", "#475569"]))
        c.drawRRect(rr(190, 1010, 700, 150, 40), P("#FFFFFF", 0.5, stroke=4))
        c.drawRRect(rr(250, 1050, 580, 76, 16), P("#07101F"))
        val = 7.0 * e_out(prog(t, T["s1"] - 0.3, T["s1"] + 0.3))
        text(c, "%.1f kg" % val, 540, 1112, 68, GOOD if val > 6.9 else SKYB, "Poppins-Black")
        c.drawRRect(rr(230, 985, 620, 36, 14), lin_paint(0, 985, 0, 1021, ["#F8FAFC", "#94A3B8"]))
        halo(c, 540, 800 + 200 * (1 - k), 0.95, k=k, glow=0.3, t=t, a=min(1.0, k))
        c.restore()
        c.save()
        c.translate(1100 * (1 - sl), 0)
        for px in (150, 540, 930):
            c.drawRRect(rr(px - 24, 640, 48, 360, 12), lin_paint(px - 24, 0, px + 24, 0, [IRON[1], IRON[0], IRON[2]], [0.0, 0.4, 1.0]))
        u = e_out(prog(t, T["parted"] - 0.45, T["parted"] + 0.2))
        pk = e_out(prog(t, T["parted"], T["parted"] + 0.7))
        for y0, sg, col in ((740, -1, IRON), (880, 1, IRON)):
            p = skia.Path()
            for i in range(0, 25):
                x = -20 + i * 48
                yy = y0 + sg * 120 * pk * math.exp(-((x - 540) / 170.0) ** 2)
                (p.moveTo if i == 0 else p.lineTo)(x, yy)
            c.drawPath(p, P("#000000", 0.3, stroke=40, blur=8))
            c.drawPath(p, P(col[1], 1.0, stroke=36))
            c.drawPath(p, P(col[0], 0.9, stroke=14))
        halo(c, lerp(-250, 540, u), 800, 0.8, glow=0.4, t=t)
        if u > 0.9:
            sparks_shower(c, 540, 810, t, T["parted"], dur=0.7, n=30, speed=640)
        wk = prog(t, T["walked"] - 0.1, T["walked"] + 1.3)
        if wk > 0:
            person(c, lerp(560, 900, e_out(wk)), 1090, 300, "#F97316", t, pose="walk", face=1, hat="cap")
        c.restore()
        self.floor(c, "#1C3B7A")

    def ui_bahrain(self, c, t, tw):
        T, s = self.T, self.tl.s
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("s1", "s2"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3), col)
        self.chip(540, 1130, "bah", T["bahrain"] - 0.1, T["parted"] - 0.1, accent=SKYB, size=44)
        self.chip(540, 1130, "parted", T["parted"] - 0.1, T["walked"] - 0.1, accent=WARN, size=44)
        self.badge("check", T["walked"] + 0.3, s("closer") - 0.2, x=930, y=900)

    # ------------------------------------------------------------------ set: kitchen (tag)
    def draw_kitchen(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.2
        self.backdrop(c, t, ["#2A1B3D", "#4A2C5E", "#6B3F73"], glow=("#FDBA74", 0.2), gxy=(540, 800))
        c.drawRRect(rr(640, 380, 420, 420, 18), lin_paint(0, 380, 0, 800, ["#A0693D", "#7A4A28", "#4E2F18"]))      # the cabinet
        c.drawLine(850, 392, 850, 790, P("#3B2410", 0.8, stroke=5))
        c.drawRRect(rr(655, 395, 185, 395, 12), P("#C58B55", 0.6, stroke=4))
        open_ = e_out(prog(t, s("tag") + 0.2, s("tag") + 0.7))                    # its door swings open towards us
        c.drawRRect(rr(618 - 28 * open_, 380, 30 + 28 * open_, 424, 8), lin_paint(0, 380, 0, 804, ["#D8A06A", "#A0693D", "#6A3F1F"]))
        c.drawRRect(rr(20, 1085, 340, 190, 20), lin_paint(0, 1085, 0, 1275, ["#9AA7B8", "#64748B", "#334155"]))     # the counter
        k = e_back(prog(t, s("tag") + 0.1, s("tag") + 0.6))
        halo(c, 190, 985, 0.5 * k, k=k, glow=0.3 + 0.2 * math.sin(t * 3), t=t)
        bu = e_back(prog(t, T["bus6"] - 0.35, T["bus6"] + 0.25))
        if bu > 0:
            bus(c, 190, lerp(300, 985 - 186 * 0.5 - 6, bu), 230)
        wk = prog(t, s("tag") + 0.4, T["cabinet"])
        bonk = prog(t, T["cabinet"], T["cabinet"] + 0.25)
        back = prog(t, T["cabinet"] + 0.25, T["cabinet"] + 0.9)
        px = lerp(400, 592, e_in(wk)) - 110 * e_out(back) * bonk
        person(c, px, 1215, 400, "#3B82F6", t, pose="walk" if (wk < 1.0 or back > 0) else "stand", face=1, hat="none")
        if bonk > 0:
            stars(c, px + 40, 770, t, a=1 - prog(t, T["cabinet"] + 1.0, T["cabinet"] + 1.5), r=90)
        self.floor(c, "#334155")

    def ui_kitchen(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "cabbus", T["bus6"] - 0.1, T["cabinet"] - 0.2, accent=GOOD, size=44)
        self.chip(540, 340, "cab", T["cabinet"] - 0.2, self.duration + 1, accent=WARN, size=44)
        self.badge("check", T["bus6"] + 0.3, T["cabinet"] - 0.2, x=930, y=930)
        self.badge("alert", T["cabinet"] + 0.1, self.duration + 1, x=930, y=930)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (T["hoop"], sfx.sparkle(0.8, 10, 150), -12), (T["bus"], sfx.thud(0.4, 151), -4),
              (T["bus"] + 0.2, sfx.chime(), -8)]
        ev += [(T["head"], sfx.pop(152), -6), (T["roof"] + 0.3, sfx.whoosh(0.4, True, 153), -8),
               (T["roof"] + 0.5, sfx.thud(0.4, 154), -2), (T["roof"] + 0.6, sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 155), -6), (T["hoop1"], sfx.pop(156), -6),
               (T["strong"], sfx.ding(), -8), (T["lighter"], sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 157), -6), (T["useless"], sfx.womp(), -8),
               (T["useless"] + 0.6, sfx.thud(0.3, 158), -8)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 159), -6), (T["arms"], sfx.pop(160), -6),
               (T["bolt"] - 0.1, sfx.lock_click(161), -6), (T["bolt"] + 0.15, sfx.lock_click(162), -6),
               (T["bolt"] + 0.4, sfx.lock_click(163), -6), (T["hit"], sfx.thud(0.4, 164), -3),
               (T["spreads"], sfx.charge_up(0.8), -10), (T["whole"] + 0.4, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 165), -6), (T["heavy"], sfx.pop(166), -6),
               (T["lands"], sfx.thud(0.5, 167), -1), (T["lands"] + 0.1, sfx.womp(), -8)]
        ev += [(s("fix3") - 0.0, sfx.whirr(1.6, 120.0, 220.0, 168), -16), (T["twelve"], sfx.clank(300.0, 0.6, 169), -8),
               (T["tons"] + 0.7, sfx.ding(), -8), (T["bus3"], sfx.pop(170), -6), (T["race"], sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 171), -6), (T["trap"], sfx.lock_click(172), -6),
               (T["fire"], sfx.hiss(0.6, 173), -8), (T["fire"] + 0.1, sfx.buzz(0.3), -12)]
        ev += [(T["climb"], sfx.whoosh(0.5, True, 174), -8), (T["climb"] + 0.9, sfx.tick(), -10),
               (T["five"], sfx.ding(), -6), (T["five"] + 0.3, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["hit5"] - 0.1, sfx.whoosh(0.35, True, 95), -8),
               (T["hit5"], sfx.thud(0.4, 96), -2), (T["hit5"] + 0.2, sfx.clank(520.0, 0.5, 97), -8),
               (T["clear"], sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["s1"], sfx.pop(99), -3),
               (T["bahrain"] - 0.3, sfx.whoosh(0.6, True, 100), -10), (T["s2"], sfx.pop(101), -3),
               (T["parted"], sfx.clank(240.0, 0.8, 102), -2), (T["parted"] + 0.1, sfx.sizzle(0.5, 103), -12),
               (T["walked"], sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(104), -2), (T["cong2"], sfx.sparkle(1.4, 18, 105), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 106), -6), (T["bus6"], sfx.thud(0.3, 107), -6),
               (T["bus6"] + 0.2, sfx.chime(), -8), (T["cabinet"], sfx.thud(0.4, 108), -1),
               (T["cabinet"] + 0.1, sfx.womp(), -8)]
        return ev


NAME = "halo"
EPISODE = Halo
