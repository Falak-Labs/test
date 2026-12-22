"""Episode 161 - cotton candy (a dentist helped invent it; sugar is hard little crystals, like sand; a spinning head melts the sugar
with heaters and flings it out through tiny holes as threads; melted sugar that cools slowly sets into crystals, so the threads
fly into the open air and cool in a flash; the first machines shook themselves apart, a spring base was added in 1949; sugar
pulls water out of humid air and the candy turns to goo, so factories seal it in plastic bags; the head spins about 3,400 times a
minute and the two inventors sold 68,655 boxes at the 1904 world's fair - the researched entry in higgsfield/ideas.md).  v2 look,
look-3 finish.  A made-up machine, cone, tooth and bag, no brand, no faces.

Sets: cone (hook: the candy and a tooth; break1: a sugar pile like sand; cta; closer), machine (fix1: sugar, heaters, a spinning
head and flung threads; reveal: hot threads cool before crystals form), crystals (break2: syrup cooling slowly, crystals grow;
fix2: threads fly through the air and cool in a flash), shake (break3: a machine rattles apart; fix3: it stands on a spring), humid
(break4: the candy sags in damp air; fix4: a sealed bag), stat (a spinner and boxes), tag (a tooth and a brush).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, drop_icon  # noqa: F401
from rustspray import chain, check_mark
from soapbubble import stopwatch, sugar_icon  # noqa: F401

PK1, PK2, PK3, CONE = "#F9A8D4", "#FBCFE8", "#F472B6", "#FFF7ED"
CYAN, GOLD, PINK, AMBER = "#7DD3FC", "#FBBF24", "#F472B6", "#F59E0B"
FLUFF = [(-70, 30, 62), (-30, -40, 70), (30, -52, 72), (78, 22, 64), (0, 24, 80), (-90, -10, 52), (92, -22, 50), (-10, -88, 52),
         (40, 70, 52), (-50, 74, 50)]


# ---------------------------------------------------------------------------------------------- icons
def candy(c, x, y, s=1.0, a=1.0, t=0.0, droop=0.0, goo=0.0):
    """Cotton candy on a paper cone; (x, y) is the middle of the fluff, the cone hangs below it."""
    if a <= 0.01 or s <= 0.01:
        return
    cp = skia.Path()
    cp.moveTo(x - 76 * s, y + 66 * s)
    cp.lineTo(x + 76 * s, y + 66 * s)
    cp.lineTo(x, y + 360 * s)
    cp.close()
    c.drawPath(cp, P(CONE, a))
    c.save()
    c.clipPath(cp, skia.ClipOp.kIntersect, True)
    for i in range(5):
        yy = y + (96 + i * 58) * s
        c.drawRect(R(x - 90 * s, yy, 180 * s, 22 * s), P(PK3, 0.55 * a))
    c.restore()
    c.drawPath(cp, P("#E5C07B", 0.8 * a, stroke=3))
    for i, (dx, dy, r) in enumerate(FLUFF):
        col = mix((PK1, PK2, PK3)[i % 3], "#C0568A", 0.55 * goo)
        cx_ = x + dx * s * (1 + 0.28 * droop)
        cy_ = y + (dy * (1 - 0.6 * droop) + 34 * droop) * s
        rr_ = r * s * (1 - 0.25 * droop) + 2.5 * math.sin(t * 2.2 + i)
        c.drawCircle(cx_, cy_, rr_, P(col, 0.96 * a))
        c.drawCircle(cx_ - rr_ * 0.3, cy_ - rr_ * 0.34, rr_ * 0.4, P("#FFFFFF", 0.22 * a))
    if goo > 0.02:
        for i, dx in enumerate((-60, -20, 24, 62)):
            ln = goo * (60 + 40 * ((i * 7) % 3)) * s
            c.drawLine(x + dx * s, y + 60 * s, x + dx * s + 6, y + 60 * s + ln, P("#C0568A", 0.9 * a, stroke=12 * s))
            c.drawCircle(x + dx * s + 6, y + 60 * s + ln, 10 * s, P("#C0568A", 0.9 * a))


def tooth(c, x, y, s=1.0, a=1.0, shine=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-60, -50)
    p.cubicTo(-60, -104, -10, -98, 0, -72)
    p.cubicTo(10, -98, 60, -104, 60, -50)
    p.cubicTo(60, 0, 42, 22, 38, 62)
    p.cubicTo(36, 104, 18, 104, 14, 62)
    p.cubicTo(10, 32, -10, 32, -14, 62)
    p.cubicTo(-18, 104, -36, 104, -38, 62)
    p.cubicTo(-42, 22, -60, 0, -60, -50)
    add_glow(c, 0, -10, 130, "#BAE6FD", 0.25 * a * (0.5 + shine))
    c.drawPath(p, lin_paint(0, -100, 0, 100, ["#FFFFFF", "#E8F1FF", "#C7D6EE"], [0.0, 0.55, 1.0], a))
    c.drawPath(p, P("#9FB4D6", 0.9 * a, stroke=4))
    c.drawOval(R(-40, -66, 26, 44), P("#FFFFFF", 0.65 * a))
    c.restore()
    if shine > 0.01:
        star4(c, x + 42 * s, y - 70 * s, (0.7 + 0.3 * math.sin(shine * 9)) * shine * s, 0.95)


def dental_mirror(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(28)
    c.scale(s, s)
    c.drawRRect(rr(-6, 30, 12, 170, 6), P("#CBD5E1", a))
    c.drawCircle(0, 0, 40, P("#94A3B8", a))
    c.drawCircle(0, 0, 33, lin_paint(-30, -30, 30, 30, ["#E0F2FE", "#7DD3FC", "#38BDF8"], None, a))
    c.drawCircle(-10, -10, 8, P("#FFFFFF", 0.7 * a))
    c.restore()


def crystal(c, x, y, r, a=1.0, rot=0.0):
    """One hard little sugar crystal (a white diamond with facets)."""
    if r < 2 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    pts = [(0, -r), (r * 0.78, -r * 0.1), (r * 0.5, r * 0.8), (-r * 0.5, r * 0.8), (-r * 0.78, -r * 0.1)]
    poly(c, pts, "#F8FAFC", a)
    poly(c, [(0, -r), (r * 0.78, -r * 0.1), (0, r * 0.2)], "#E2E8F0", a)
    poly(c, pts, "#94A3B8", 0.9 * a, stroke=2.5)
    c.restore()


def sand_pile(c, x, y, a=1.0, k=1.0):
    rng = random.Random(8)
    for i in range(int(90 * k)):
        u = rng.random()
        px = x + (u - 0.5) * 250
        top = (1 - ((u - 0.5) * 2) ** 2) * 100
        py = y - rng.random() * top
        c.drawCircle(px, py, 4 + 2.5 * rng.random(), P(("#E5C07B", "#D6A85F", "#F0D9A0")[i % 3], a))


def spring(c, x, y0, y1, w=120, turns=6, a=1.0, col="#CBD5E1"):
    pts = [(x - w / 2, y0)]
    for i in range(turns * 2):
        pts.append((x + (w / 2 if i % 2 == 0 else -w / 2), y0 + (y1 - y0) * (i + 1) / (turns * 2 + 1)))
    pts.append((x, y1))
    poly(c, pts, "#0B0B0B", 0.5 * a, stroke=15, close=False)
    poly(c, pts, col, a, stroke=9, close=False)


def mach_small(c, x, y, a=1.0, t=0.0, lamp=0.0, sc=1.0):
    """A small cotton-candy machine: body bottom at y, centre x (about 280 wide, 330 tall with the bowl)."""
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    cyl(c, -120, -250, 240, 250, "#E2E8F0", r=24, a=a)
    c.drawRRect(rr(-96, -176, 192, 90, 16), P("#0B1030", 0.8 * a))
    c.drawCircle(-52, -131, 14, P(WARN if lamp < 0.5 else GOOD, a))
    c.drawCircle(0, -131, 14, P("#475569", a))
    c.drawCircle(52, -131, 14, P("#475569", a))
    c.drawOval(R(-170, -300, 340, 100), P("#94A3B8", a))
    c.drawOval(R(-150, -292, 300, 80), P("#1E293B", a))
    c.drawRRect(rr(-26, -296, 52, 48, 10), P("#CBD5E1", a))
    for i in range(5):
        c.drawCircle(-80 + i * 40, -258, 10 + 3 * math.sin(t * 2 + i), P(PK1, 0.9 * a))
    c.restore()


def bag(c, x, y, w, h, k, a=1.0, t=0.0):
    """A clear plastic bag (a rounded shape with a twist at the neck) around the candy; (x, y) is its centre."""
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    p = skia.Path()
    p.moveTo(-w * 0.12, -h / 2)
    p.cubicTo(-w * 0.62, -h * 0.34, -w * 0.62, h * 0.30, -w * 0.30, h / 2)
    p.lineTo(w * 0.30, h / 2)
    p.cubicTo(w * 0.62, h * 0.30, w * 0.62, -h * 0.34, w * 0.12, -h / 2)
    p.close()
    c.drawPath(p, P("#BFE9FF", 0.16 * a))
    c.drawPath(p, P("#FFFFFF", 0.85 * a, stroke=5))
    c.drawRRect(rr(-w * 0.2, -h / 2 - 16, w * 0.4, 22, 8), P("#F472B6", a))
    c.drawLine(-w * 0.36, -h * 0.2, -w * 0.36, h * 0.12, P("#FFFFFF", 0.55 * a, stroke=8))
    c.restore()


def spin_ring(c, x, y, r, t, a=1.0, spd=9.0):
    c.drawCircle(x, y, r, P("#1E2A4A", 0.9 * a))
    c.drawCircle(x, y, r, P("#7DD3FC", 0.8 * a, stroke=6))
    for i in range(10):
        an = t * spd + i * math.tau / 10
        c.drawLine(x + math.cos(an) * r * 0.62, y + math.sin(an) * r * 0.62, x + math.cos(an) * r * 0.9, y + math.sin(an) * r * 0.9,
                   P("#F9A8D4", 0.9 * a, stroke=7))
    cyl(c, x - 34, y - 26, 68, 52, "#94A3B8", r=10, a=a)
    c.drawCircle(x, y, 8, P("#0B1030", a))


def box_icon(c, x, y, s=1.0, a=1.0):
    """A striped paper candy box, bottom centre (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-46, -70, 92, 70, 8), P("#F8FAFC", a))
    for i in range(4):
        c.drawRect(R(-46 + i * 26, -70, 13, 70), P("#F472B6", 0.9 * a))
    c.drawRRect(rr(-46, -70, 92, 70, 8), P("#0B0B0B", 0.5 * a, stroke=3))
    c.drawCircle(0, -86, 26, P(PK2, a))
    c.restore()


def brush_tool(c, x, y, s=1.0, a=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(60, -14, 250, 28, 14), P("#38BDF8", a))
    c.drawRRect(rr(-20, -26, 100, 52, 10), P("#F8FAFC", a))
    for i in range(5):
        c.drawLine(-20, -20 + i * 10, -50, -20 + i * 10, P("#F472B6", a, stroke=8))
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class CottonCandy(Mix, EpisodeV2):
    BUILD_NO = 161
    LOOK = 3
    FIRST_SET = "cone"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "COTTON CANDY", "ar_sa": "غزل البنات"}
    EMPH = {"en": ["DENTIST", "COTTON", "CANDY", "SUGAR", "CRYSTALS", "SAND", "THREADS", "SOFT", "HEAD", "HEATERS", "TINY", "HOLES",
                   "SLOWLY", "FLASH", "SPRING", "LONGER", "GOO", "BAGS", "FOLLOW", "CONGRATS", "YOURSELF", "BRUSH", "HUMID"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["طبيب", "غزل", "السكر", "صلبة", "الرمل", "خيوط", "الخيوط", "راس", "السخانات",
                                                    "ثقوب", "ببطء", "بسرعة", "بزنبرك", "أطول", "لزق", "أكياس", "تابعنا", "مبروك",
                                                    "بنفسك", "نظّف", "حبات", "الرطب"]]}
    KEYS = {"ar_sa": {
        ("hook", "DENTIST"): "طبيب", ("hook", "INVENT"): "اختراع", ("hook", "COTTON"): "غزل",
        ("break1", "SUGAR"): "السكر", ("break1", "HARD"): "صلبة", ("break1", "SAND"): "الرمل", ("break1", "HOW"): "كيف",
        ("break1", "THREADS"): "خيوط",
        ("fix1", "MACHINE"): "الجهاز", ("fix1", "HEAD"): "راس", ("fix1", "HEATERS"): "السخانات", ("fix1", "FLINGS"): "يطلعه",
        ("fix1", "HOLES"): "ثقوب",
        ("break2", "COOLS"): "برد", ("break2", "SLOWLY"): "ببطء", ("break2", "CRYSTALS"): "حبات",
        ("fix2", "THREADS"): "الخيوط", ("fix2", "AIR"): "الهوا", ("fix2", "FLASH"): "بسرعة", ("fix2", "TIME"): "يلحق",
        ("fix2", "CRYSTALS"): "حبات",
        ("break3", "FIRST"): "اول", ("break3", "RATTLED"): "تهتز", ("break3", "APART"): "وتتفكك",
        ("fix3", "1949"): "سنة", ("fix3", "SPRING"): "بزنبرك", ("fix3", "LONGER"): "اطول",
        ("break4", "PULLS"): "يسحب", ("break4", "AIR"): "الهوا", ("break4", "HUMID"): "الرطب", ("break4", "GOO"): "لزق",
        ("fix4", "FACTORIES"): "المصانع", ("fix4", "BAGS"): "اكياس", ("fix4", "WATER"): "الموية",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SPAM"): "فلتر",
        ("reveal", "HEAD"): "راس", ("reveal", "MELTS"): "يذوب", ("reveal", "FLINGS"): "يرميه", ("reveal", "THREADS"): "خيوط",
        ("reveal", "COOL"): "وتبرد", ("reveal", "CRYSTALS"): "حبات",
        ("stat", "3,400"): "ثلاثة", ("stat", "68,655"): "سبعين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "DENTIST"): "طبيب", ("tag", "BRUSH"): "نظف"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: spam filter"),
                   "stat": [("3,400", "SPINS A MINUTE"), ("68,655", "BOXES SOLD IN 1904")],
                   "L": {"name": "COTTON CANDY", "cotton": "COTTON CANDY", "dentist": "A DENTIST HELPED INVENT IT",
                         "sugarc": "SUGAR IS HARD LITTLE CRYSTALS", "sandc": "LIKE SAND", "howc": "HOW DO YOU MAKE SOFT THREADS?",
                         "sandl": "SAND", "sugarl": "SUGAR",
                         "machinec": "THE MACHINE MELTS IT IN A SPINNING HEAD", "heatc": "HEATERS MELT THE SUGAR",
                         "flingc": "THE SPIN FLINGS IT OUT", "holec": "THROUGH TINY HOLES", "headl": "SPINNING HEAD",
                         "heatl": "HEATERS", "holel": "TINY HOLES",
                         "slowc": "MELTED SUGAR COOLS SLOWLY", "setc": "IT SETS INTO HARD CRYSTALS", "slowl": "SLOW",
                         "airc": "THREADS FLY INTO THE OPEN AIR", "flashc": "THEY COOL IN A FLASH", "notimec": "NO TIME FOR CRYSTALS",
                         "flashl": "IN A FLASH",
                         "shakec": "THE FIRST MACHINES RATTLED", "apartc": "AND SHOOK THEMSELVES APART",
                         "springc": "IN 1949 A SPRING BASE WAS ADDED", "lastc": "THE MACHINE LASTED LONGER",
                         "pullc": "SUGAR PULLS WATER OUT OF THE AIR", "humidc": "ON A HUMID DAY IT TURNS TO GOO",
                         "bagc": "FACTORIES SEAL IT IN PLASTIC BAGS", "outc": "THE WATER STAYS OUT",
                         "rv1": "THE HEAD MELTS SUGAR AND FLINGS IT OUT", "rv2": "THE THREADS COOL FIRST", "rv3": "NO TIME FOR CRYSTALS",
                         "hotl": "HOT SUGAR", "cooll": "COOL THREADS", "crysl": "NO CRYSTALS",
                         "tag1": "THE DENTIST WHO HELPED INVENT IT", "tag2": "WOULD STILL TELL YOU TO BRUSH",
                         "box": "BOXES", "spin": "SPINS"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: فلتر الرسائل"),
                      "stat": [("3,400", "لفة في الدقيقة"), ("70,000", "علبة تقريبًا انباعت")],
                      "L": {"name": "غزل البنات", "cotton": "غزل البنات", "dentist": "طبيب أسنان ساعد في اختراعه",
                            "sugarc": "السكر حبات صلبة صغيرة", "sandc": "مثل الرمل", "howc": "كيف تسوي خيوط ناعمة؟",
                            "sandl": "رمل", "sugarl": "سكر",
                            "machinec": "الجهاز يذوّبه في راس يلف", "heatc": "السخانات تذوّب السكر",
                            "flingc": "واللف يطلعه برا", "holec": "من ثقوب صغيرة", "headl": "راس يلف",
                            "heatl": "سخانات", "holel": "ثقوب صغيرة",
                            "slowc": "السكر المذاب يبرد ببطء", "setc": "يتجمد حبات صلبة", "slowl": "ببطء",
                            "airc": "الخيوط تطير في الهوا", "flashc": "وتبرد بسرعة", "notimec": "ما يلحق يصير حبات",
                            "flashl": "بسرعة",
                            "shakec": "أول الأجهزة كانت تهتز", "apartc": "وتتفكك",
                            "springc": "حطوا لها قاعدة بزنبرك", "lastc": "الجهاز يعيش أطول",
                            "pullc": "السكر يسحب الموية من الهوا", "humidc": "في الجو الرطب يصير لزق",
                            "bagc": "المصانع تغلّفه في أكياس بلاستيك", "outc": "الموية ما تدخل",
                            "rv1": "الراس يذوّب السكر ويرميه خيوط", "rv2": "الخيوط تبرد أول", "rv3": "ما يلحق يصير حبات",
                            "hotl": "سكر حار", "cooll": "خيوط باردة", "crysl": "بدون حبات",
                            "tag1": "طبيب الأسنان اللي ساعد في اختراعه", "tag2": "بيقول لك: نظّف أسنانك",
                            "box": "علب", "spin": "لفة"}}}
    CAMS = {"break1": ((540, 960, 1.0), (540, 955, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "dentist": ("hook", "DENTIST", 0.1), "invent": ("hook", "INVENT", 0.5), "cottonw": ("hook", "COTTON", 0.8),
            "sugar": ("break1", "SUGAR", 0.12), "hard": ("break1", "HARD", 0.3), "sand": ("break1", "SAND", 0.5),
            "how": ("break1", "HOW", 0.62), "threads": ("break1", "THREADS", 0.9),
            "machine": ("fix1", "MACHINE", 0.1), "head": ("fix1", "HEAD", 0.3), "heaters": ("fix1", "HEATERS", 0.5),
            "flings": ("fix1", "FLINGS", 0.75), "holes": ("fix1", "HOLES", 0.95),
            "cools": ("break2", "COOLS", 0.35), "slowly": ("break2", "SLOWLY", 0.5), "crys": ("break2", "CRYSTALS", 0.85),
            "thr2": ("fix2", "THREADS", 0.1), "air": ("fix2", "AIR", 0.35), "flash": ("fix2", "FLASH", 0.55),
            "time": ("fix2", "TIME", 0.8), "crys2": ("fix2", "CRYSTALS", 0.95),
            "first": ("break3", "FIRST", 0.15), "rattled": ("break3", "RATTLED", 0.5), "apart": ("break3", "APART", 0.95),
            "y1949": ("fix3", "1949", 0.2), "spring": ("fix3", "SPRING", 0.5), "longer": ("fix3", "LONGER", 0.95),
            "pulls": ("break4", "PULLS", 0.15), "air4": ("break4", "AIR", 0.45), "humid": ("break4", "HUMID", 0.65),
            "goo": ("break4", "GOO", 0.92),
            "factories": ("fix4", "FACTORIES", 0.1), "bags": ("fix4", "BAGS", 0.5), "water4": ("fix4", "WATER", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "spam": ("cta", "SPAM", 0.85),
            "head5": ("reveal", "HEAD", 0.05), "melts": ("reveal", "MELTS", 0.25), "flings5": ("reveal", "FLINGS", 0.4),
            "threads5": ("reveal", "THREADS", 0.55), "cool5": ("reveal", "COOL", 0.75), "crys5": ("reveal", "CRYSTALS", 0.95),
            "n3400": ("stat", "3,400", 0.1), "n68": ("stat", "68,655", 0.7),
            "cong2": ("closer", "CONGRATS", 0.16),
            "dentist2": ("tag", "DENTIST", 0.1), "brush": ("tag", "BRUSH", 0.9)})
        chain(T, ["sugar", "hard", "sand", "how", "threads"], 0.5)
        chain(T, ["machine", "head", "heaters", "flings", "holes"], 0.55)
        T["fix1end"] = min(T["holes"] + 1.0, s("break2") - 0.5)
        chain(T, ["cools", "slowly", "crys"], 0.6)
        chain(T, ["thr2", "air", "flash", "time", "crys2"], 0.5)
        T["fix2end"] = min(T["crys2"] + 0.9, s("break3") - 0.5)
        chain(T, ["first", "rattled", "apart"], 0.6)
        chain(T, ["y1949", "spring", "longer"], 0.6)
        T["fix3end"] = min(T["longer"] + 0.9, s("break4") - 0.5)
        chain(T, ["pulls", "air4", "humid", "goo"], 0.55)
        chain(T, ["factories", "bags", "water4"], 0.6)
        T["fix4end"] = min(T["water4"] + 0.9, e("fix4") - 0.2)
        chain(T, ["head5", "melts", "flings5", "threads5", "cool5", "crys5"], 0.55)
        T["s1"] = max(T["n3400"], s("stat") + 0.4)
        T["s2"] = max(T["n68"], T["s1"] + 1.8)
        T["brush"] = max(T["brush"], s("tag") + 1.4)
        for lab, ph, d in (("break1", "cone", 1), ("fix1", "machine", -1), ("break2", "crystals", 1), ("break3", "shake", -1),
                           ("break4", "humid", 1), ("cta", "cone", -1), ("reveal", "machine", 1), ("stat", "stat", -1),
                           ("closer", "cone", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["slowly"], T["fix2end"]), (T["rattled"], T["fix3end"]), (T["humid"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["holes"], 0.3, 4), (T["crys"] - 0.1, 0.3, 5), (T["crys2"], 0.3, 4),
                       (T["apart"] - 0.1, 0.3, 7), (T["longer"], 0.3, 4), (T["goo"] - 0.1, 0.3, 5), (T["water4"], 0.3, 4),
                       (T["crys5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: cone (hook, break1, cta, closer)
    def draw_cone(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break1":
            ks = lambda tt: e_back(prog(t, tt - 0.1, tt + 0.4))
            kk = ks(T["sugar"])
            for i, (x, y) in enumerate(((220, 1080), (320, 1080), (420, 1080), (270, 1005), (370, 1005), (320, 930))):
                ki = e_back(prog(t, T["sugar"] - 0.1 + 0.07 * i, T["sugar"] + 0.3 + 0.07 * i))
                sugar_icon(c, x, y, 1.15 * ki, min(1.0, ki * 1.5))
            self.say(c, "sugarl", 320, 1170, 36, "#E2E8F0", a=clamp(kk))
            kn = ks(T["sand"])
            sand_pile(c, 760, 1100, clamp(kn), clamp(kn))
            self.say(c, "sandl", 760, 1170, 36, "#F0D9A0", a=clamp(kn))
            kq = prog(t, T["how"] - 0.2, T["how"] + 0.4)
            candy(c, 700, 640, 0.5, 0.35 * kq, t)
            self.q(c, t, T["how"], 700, 640, 190)
        else:
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
            fl = 8 * math.sin(t * 1.2)
            if ph == "hook":
                cx, cy, sc_ = 480, 700, 1.4
                kt = e_back(prog(t, T["dentist"] - 0.1, T["dentist"] + 0.5))
                tooth(c, 850, 760 + 8 * math.sin(t * 1.5), 1.25 * kt, min(1.0, kt * 1.5), shine=prog(t, T["invent"], T["invent"] + 0.5))
                dental_mirror(c, 960, 520, 0.9 * kt, min(1.0, kt * 1.5))
            elif ph == "cta":
                cx, cy, sc_ = 440, 700, 1.3
                ke = e_back(prog(t, T["spam"] - 0.2, T["spam"] + 0.4))
                if ke > 0.01:
                    c.save()
                    c.translate(830, 800)
                    c.scale(ke, ke)
                    c.drawRRect(rr(-110, -75, 220, 150, 16), lin_paint(0, -75, 0, 75, ["#F8FAFC", "#CBD5E1"], None, 1.0))
                    poly(c, [(-110, -62), (0, 20), (110, -62)], "#94A3B8", 0.9, stroke=6, close=False)
                    c.drawCircle(76, -62, 24, P(WARN, 1.0))
                    text(c, "!", 76, -50, 36, "#FFFFFF", "Poppins-Black")
                    c.restore()
            else:
                cx, cy, sc_ = 540, 720, 1.5
                for dx, dy, ss, ph_ in ((-340, -280, 1.0, 0.0), (340, -300, 0.8, 1.7), (-310, 160, 0.7, 3.1), (330, 130, 0.9, 2.2)):
                    star4(c, 540 + dx, 720 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
            candy(c, cx, cy + fl, sc_ * k, min(1.0, k * 1.5), t)
        c.restore()
        self.foot(c)

    def ui_cone(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("cotton", s("hook") + 0.1, PINK, 52), ("dentist", T["dentist"], GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("sugarc", s("break1") + 0.1, CYAN, 46), ("sandc", T["sand"], GOLD, 52), ("howc", T["how"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: machine (fix1, reveal)
    def _bowl(self, c, t, fx, hot=1.0, cool=0.0, flow_t=0.0, kth=1.0, heat=0.0, spin=0.0):
        """The cut-away: dish, candy gathering on the wall, flung threads, the head with its holes.  hot > 0.5: threads orange near the
        head; cool > 0.5: pink all the way."""
        cx, cy = 540, 960
        outer = skia.Path()
        outer.moveTo(cx - 410, cy - 30)
        outer.cubicTo(cx - 400, cy + 190, cx - 220, cy + 250, cx, cy + 250)
        outer.cubicTo(cx + 220, cy + 250, cx + 400, cy + 190, cx + 410, cy - 30)
        outer.close()
        c.drawRRect(rr(cx - 100, cy + 232, 200, 30, 12), P("#475569", 1.0))
        c.drawPath(outer, lin_paint(cx - 410, 0, cx + 410, 0, ["#7C8AA6", "#CBD5E1", "#94A3B8", "#5B6882"], [0.0, 0.3, 0.6, 1.0], 1.0))
        c.drawPath(outer, P("#FFFFFF", 0.45, stroke=3))
        inner = skia.Path()
        inner.moveTo(cx - 380, cy - 30)
        inner.cubicTo(cx - 372, cy + 160, cx - 210, cy + 215, cx, cy + 215)
        inner.cubicTo(cx + 210, cy + 215, cx + 372, cy + 160, cx + 380, cy - 30)
        inner.close()
        c.drawPath(inner, lin_paint(0, cy - 30, 0, cy + 215, ["#2A3560", "#141B3A"], None, 1.0))
        wall = ((335, 14), (322, 78), (290, 132), (232, 174), (150, 198))
        for i, (dx, dy) in enumerate(wall):
            kk = clamp(fx * 1.4 - i * 0.16) * kth
            if kk > 0.02:
                for sd in (-1, 1):
                    c.drawCircle(cx + sd * dx, cy + dy, 38 * kk, P(PK1, 0.95))
                    c.drawCircle(cx + sd * dx - 10, cy + dy - 12, 14 * kk, P("#FFFFFF", 0.25))
        if kth > 0.01 and fx > 0.01:
            for j in range(16):
                sd = 1 if j % 2 else -1
                dx, dy = wall[(j // 2) % 5]
                ex, ey = cx + sd * dx, cy + dy - 8
                y0 = cy - 26 + (j % 5 - 2) * 9
                th = skia.Path()
                th.moveTo(cx + sd * 50, y0)
                th.quadTo(cx + sd * 190, y0 - 70 - 12 * (j % 4), ex, ey)
                pc = lin_paint(cx - 380, 0, cx + 380, 0,
                               [PK1, PK2, "#FDBA74" if hot > 0.5 else PK2, PK2, PK1], [0.0, 0.3, 0.5, 0.7, 1.0], 0.9 * clamp(fx))
                pc.setStyle(skia.Paint.kStroke_Style)
                pc.setStrokeWidth(5)
                pc.setStrokeCap(skia.Paint.kRound_Cap)
                pc.setPathEffect(skia.DashPathEffect.Make([34, 14], -flow_t * 260 * sd))
                c.drawPath(th, pc)
        add_glow(c, cx, cy - 8, 140 * (0.4 + heat), "#FB923C", 0.55 * heat)
        cyl(c, cx - 66, cy - 66, 132, 84, "#94A3B8", r=16)
        c.drawRRect(rr(cx - 76, cy - 80, 152, 20, 8), P("#CBD5E1", 1.0))
        for i in range(6):
            ang = spin + i * math.tau / 6
            if math.cos(ang) > 0:
                c.drawCircle(cx + math.sin(ang) * 56, cy - 26, 5.5, P("#0B1030", 0.9))
        if heat > 0.01:
            c.drawRRect(rr(cx - 50, cy - 4, 100, 10, 5), P("#FDBA74", 0.9 * heat))

    def draw_machine(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "fix1":
            kin = e_back(prog(t, s("fix1") - 0.1, s("fix1") + 0.4))
            c.save()
            c.translate(540, 960)
            c.scale(0.001 + kin * 0.999, 0.001 + kin * 0.999)
            c.translate(-540, -960)
            heat = e_out(prog(t, T["heaters"] - 0.1, T["heaters"] + 0.5))
            spin = (t - T["head"]) * 9 if t > T["head"] else 0.0
            fx = e_out(prog(t, T["flings"] - 0.2, T["flings"] + 1.0))
            self._bowl(c, t, fx, hot=1.0, cool=0.0, flow_t=t, kth=1.0, heat=heat, spin=spin)
            c.restore()
            ps = prog(t, T["machine"] + 0.1, T["machine"] + 0.4) * (1 - prog(t, T["heaters"] + 0.6, T["heaters"] + 1.0))
            if ps > 0.01:
                for i in range(14):
                    u = (t * 1.1 + i / 14) % 1.0
                    c.save()
                    c.translate(540 + 22 * math.sin(i * 2.7), 700 + u * 190)
                    c.rotate(i * 40 + t * 90)
                    c.drawRRect(rr(-9, -9, 18, 18, 4), P("#F8FAFC", 0.95 * ps))
                    c.restore()
            kh = e_io(prog(t, T["holes"] - 0.3, T["holes"] + 0.3))
            if kh > 0.01:
                dsh = P(GOLD, 0.9 * kh, stroke=6)
                dsh.setPathEffect(skia.DashPathEffect.Make([14, 10], t * 30))
                c.drawCircle(600, 934, 46, dsh)
        else:
            kin = e_back(prog(t, s("reveal") - 0.1, s("reveal") + 0.4))
            c.save()
            c.translate(540, 960)
            c.scale(0.001 + kin * 0.999, 0.001 + kin * 0.999)
            c.translate(-540, -960)
            cool = prog(t, T["cool5"] - 0.2, T["cool5"] + 0.4)
            fx = e_out(prog(t, T["flings5"] - 0.2, T["flings5"] + 1.0))
            self._bowl(c, t, fx, hot=1.0 - cool, cool=cool, flow_t=t, kth=1.0, heat=0.8 * (1 - cool * 0.5), spin=t * 9)
            c.restore()
            kc = e_back(prog(t, T["crys5"] - 0.2, T["crys5"] + 0.4))
            if kc > 0.01:
                crystal(c, 220, 800, 52 * kc, min(1.0, kc * 1.4), -12)
                xmark(c, 220, 800, kc, size=44, lw=13)
        c.restore()
        self.foot(c)

    def ui_machine(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("machinec", s("fix1") + 0.1, CYAN, 42), ("heatc", T["heaters"], WARN, 46), ("flingc", T["flings"], GOLD, 50),
                      ("holec", T["holes"], PINK, 50)], s("break2") - 0.1)
            ax, ay = self.sc(tw, 540, 920)
            self.lab(ax, ay, ax - 160, ay - 270, "headl", T["head"], T["heaters"] + 0.8, accent=CYAN, size=32)
            hx, hy = self.sc(tw, 540, 960)
            self.lab(hx, hy, hx + 190, hy + 260, "heatl", T["heaters"], T["flings"] + 0.5, accent="#FB923C", size=32)
            ox, oy = self.sc(tw, 600, 934)
            self.lab(ox, oy, ox + 200, oy - 250, "holel", T["holes"], s("break2") - 0.2, accent=GOLD, size=32)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, GOLD, 42), ("rv2", T["cool5"], CYAN, 50), ("rv3", T["crys5"], PINK, 50)], s("stat") - 0.1)
            ax, ay = self.sc(tw, 540, 900)
            self.lab(ax, ay, ax - 170, ay - 230, "hotl", T["melts"], T["cool5"], accent="#FB923C", size=32)
            bx, by = self.sc(tw, 800, 1000)
            self.lab(bx, by, bx - 60, by + 270, "cooll", T["cool5"], T["crys5"] + 1.0, accent=PK1, size=32)
            self.badge("check", T["crys5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: crystals (break2, fix2)
    def draw_crystals(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.45))
            c.save()
            c.translate(540, 1000)
            c.scale(k, k)
            c.drawOval(R(-300, -70, 600, 140), P("#7C2D12", 0.9))
            c.drawOval(R(-280, -64, 560, 112), lin_paint(0, -64, 0, 48, ["#FBBF24", "#F59E0B", "#B45309"], None, 1.0))
            c.drawOval(R(-190, -50, 150, 24), P("#FFFFFF", 0.35))
            kc = prog(t, T["cools"], T["crys"] + 0.6)
            for i, (dx, dy, rr_) in enumerate(((-170, -6, 34), (-40, 16, 42), (110, -10, 36), (190, 18, 30), (30, -28, 28), (-110, 30, 26))):
                kk = e_back(clamp(kc * 1.4 - i * 0.14))
                crystal(c, dx, dy, rr_ * kk, min(1.0, kk * 1.5), i * 17)
            c.restore()
            sw = prog(t, T["cools"], T["crys"])
            stopwatch(c, 250, 700, 84 * k, 0.28 * sw, min(1.0, k * 1.5))
            self.say(c, "slowl", 250, 840, 34, "#C7D2FE", a=clamp(sw * 3))
        else:
            ks = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.4))
            kf = prog(t, T["flash"] - 0.2, T["flash"] + 0.3)
            for j in range(7):
                yy = 760 + j * 52 + 10 * math.sin(t * 2 + j)
                th = skia.Path()
                th.moveTo(80, yy)
                th.cubicTo(300, yy - 70, 520, yy + 70, 760 + 20 * (j % 3), yy - 8)
                pc = lin_paint(80, 0, 800, 0, ["#FDBA74", PK2, PK1], [0.0, 0.4, 1.0], 0.9 * clamp(ks))
                pc.setStyle(skia.Paint.kStroke_Style)
                pc.setStrokeWidth(5)
                pc.setStrokeCap(skia.Paint.kRound_Cap)
                pc.setPathEffect(skia.DashPathEffect.Make([44, 18], -t * 300))
                c.drawPath(th, pc)
            for j in range(4):
                u = (t * 0.6 + j * 0.27) % 1.0
                c.drawLine(120 + u * 700, 700 + j * 90, 200 + u * 700, 700 + j * 90, P("#FFFFFF", 0.14 * ks, stroke=6))
            stopwatch(c, 860, 640, 84 * ks, (t * 3.0) % 1.0, min(1.0, ks * 1.5))
            self.say(c, "flashl", 860, 780, 34, "#C7D2FE", a=clamp(kf * 2))
            kx = e_back(prog(t, T["crys2"] - 0.2, T["crys2"] + 0.4))
            if kx > 0.01:
                crystal(c, 840, 1060, 48 * kx, min(1.0, kx * 1.4), 10)
                xmark(c, 840, 1060, kx, size=44, lw=13)
        c.restore()
        self.foot(c)

    def ui_crystals(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("slowc", s("break2") + 0.1, CYAN, 46), ("setc", T["crys"], WARN, 48)], s("fix2") - 0.1)
            self.badge("alert", T["crys"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["crys"], 1.0)
        else:
            self.seq([("airc", s("fix2") + 0.1, CYAN, 46), ("flashc", T["flash"], GOLD, 50), ("notimec", T["time"], GOOD, 48)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: shake (break3, fix3)
    def draw_shake(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        gy = 1180
        c.drawRect(R(60, gy, 960, 12), P("#1E2A4A", 0.9))
        k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.45))
        if ph == "break3":
            amp = 16 * prog(t, T["rattled"] - 0.2, T["rattled"] + 0.4) * (1 - 0.5 * prog(t, T["apart"], T["apart"] + 0.6))
            dx, dy = math.sin(t * 58) * amp, math.cos(t * 47) * amp * 0.6
            sp = e_out(prog(t, T["apart"], T["apart"] + 0.7))
            c.save()
            c.translate(0, 0)
            c.save()
            c.clipRect(R(0, 0, 1080, 960))
            c.translate(dx - 30 * sp, dy - 36 * sp)
            mach_small(c, 540, gy - 10, min(1.0, k * 1.5), t, lamp=0.0, sc=1.3)
            c.restore()
            c.save()
            c.clipRect(R(0, 960, 1080, 400))
            c.translate(dx + 30 * sp, dy + 26 * sp)
            mach_small(c, 540, gy - 10, min(1.0, k * 1.5), t, lamp=0.0, sc=1.3)
            c.restore()
            if sp > 0.01:
                crk = [(440, 960), (500, 935), (480, 990), (560, 965), (545, 1015), (610, 985)]
                poly(c, crk, "#0B0B0B", sp, stroke=7, close=False)
            c.restore()
            for i in range(6):
                u = clamp((t - T["rattled"] - 0.1 * i) / 1.6)
                if 0 < u < 1:
                    an = i * 1.05 + 0.4
                    bxp, byp = 540 + math.cos(an) * 300 * u, 900 + math.sin(an) * 140 * u + 900 * u * u * 0.5
                    c.save()
                    c.translate(bxp, byp)
                    c.rotate(u * 520)
                    poly(c, [(-12, 0), (-6, -11), (6, -11), (12, 0), (6, 11), (-6, 11)], "#CBD5E1", 1 - u * 0.6)
                    poly(c, [(-12, 0), (-6, -11), (6, -11), (12, 0), (6, 11), (-6, 11)], "#0B0B0B", 0.7 * (1 - u * 0.6), stroke=2.5)
                    c.restore()
        else:
            ksp = e_back(prog(t, T["spring"] - 0.3, T["spring"] + 0.4))
            bob = 6 * math.sin(t * 3.2) * ksp
            c.drawRRect(rr(300, gy - 30, 480, 30, 8), P("#475569", 1.0))
            for x_ in (360, 540, 720):
                spring(c, x_, gy - 30 - 60 * ksp + bob * 0.3, gy - 30, 70, 5, min(1.0, ksp * 1.5))
            mach_small(c, 540, gy - 90 * ksp + bob, 1.0, t, lamp=1.0, sc=1.3)
            kn = e_back(prog(t, T["y1949"] - 0.1, T["y1949"] + 0.4))
            if kn > 0.01:
                c.save()
                c.translate(865, 700)
                c.scale(kn * 0.85, kn * 0.85)
                c.drawLine(-90, -80, -70, -10, P("#94A3B8", 0.9, stroke=5))
                c.drawLine(90, -80, 70, -10, P("#94A3B8", 0.9, stroke=5))
                c.drawRRect(rr(-150, -10, 300, 150, 18), lin_paint(0, -10, 0, 140, ["#FDE68A", "#F59E0B"], None, 1.0))
                c.drawRRect(rr(-150, -10, 300, 150, 18), P("#7C4A03", 0.9, stroke=4))
                text(c, "1949", 0, 98, 84, "#3B2208", "Poppins-Black")
                c.restore()
        c.restore()
        self.foot(c)

    def ui_shake(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("shakec", s("break3") + 0.1, CYAN, 50), ("apartc", T["apart"], WARN, 50)], s("fix3") - 0.1)
            self.badge("alert", T["apart"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["apart"], 1.0)
        else:
            self.seq([("springc", s("fix3") + 0.1, CYAN, 44), ("lastc", T["longer"], GOOD, 50)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: humid (break4, fix4)
    def draw_humid(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.45))
        cx, cy = 540, 760
        if ph == "break4":
            kd = e_io(prog(t, T["humid"] - 0.2, T["goo"] + 0.8))
            kg = e_io(prog(t, T["goo"] - 0.3, T["goo"] + 1.0))
            candy(c, cx, cy, 1.15 * k, min(1.0, k * 1.5), t, droop=kd, goo=kg)
            kc = e_back(prog(t, T["humid"] - 0.2, T["humid"] + 0.4))
            if kc > 0.01:
                c.save()
                c.translate(860, 470)
                c.scale(kc, kc)
                for dx, dy, r in ((-50, 8, 44), (0, -18, 56), (52, 10, 42)):
                    c.drawCircle(dx, dy, r, P("#94A3B8", 0.95))
                c.restore()
            for j in range(9):
                u = (t * 0.5 + j / 9) % 1.0
                kk = prog(t, T["pulls"] - 0.2, T["pulls"] + 0.4)
                if kk <= 0.01:
                    continue
                sd = -1 if j % 2 else 1
                x0, y0 = cx + sd * (420 - 30 * (j % 3)), 520 + 80 * (j % 4)
                px = lerp(x0, cx + sd * 40, u)
                py = lerp(y0, cy + 20, u) + 30 * math.sin(u * 3)
                drop_icon(c, px, py, 0.36 * (1 - 0.6 * u), min(1.0, kk * 1.2) * (1 - 0.7 * prog(u, 0.8, 1.0)))
        else:
            c.drawRect(R(60, 1160, 960, 12), P("#1E2A4A", 0.9))
            candy(c, cx, cy + 20, 1.05, 1.0, t)
            kb = e_back(prog(t, T["bags"] - 0.2, T["bags"] + 0.5))
            bag(c, cx, 925, 470, 560, kb, 1.0, t)
            for j in range(8):
                u = (t * 0.55 + j / 8) % 1.0
                kk = prog(t, T["water4"] - 0.6, T["water4"] - 0.1)
                if kk <= 0.01:
                    continue
                x0 = 190 + 100 * j
                py = lerp(420, 560 + 60 * math.sin(j * 1.9), u)
                if u < 0.8:
                    drop_icon(c, x0, py, 0.34, min(1.0, kk))
                else:
                    c.drawCircle(x0 + (u - 0.8) * 160, py - 30 * math.sin((u - 0.8) * 8), 6, P(CYAN, 0.8 * kk))
            check_mark(c, 900, 620, e_back(prog(t, T["water4"] + 0.2, T["water4"] + 0.6)), 1.0, size=30, lw=14)
        c.restore()
        self.foot(c)

    def ui_humid(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("pullc", s("break4") + 0.1, CYAN, 46), ("humidc", T["humid"], WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["goo"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["goo"], 1.0)
        else:
            self.seq([("bagc", s("fix4") + 0.1, CYAN, 44), ("outc", T["water4"], GOOD, 50)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k1 = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        spin_ring(c, 290, 920, 150 * clamp(k1, 0, 1.2), t, min(1.0, k1 * 1.5))
        self.say(c, "spin", 290, 1150, 40, "#C7D2FE", a=clamp(k1))
        for i in range(9):
            kk = e_back(prog(t, T["s2"] - 0.1 + 0.12 * i, T["s2"] + 0.3 + 0.12 * i))
            bx, by = 640 + (i % 3) * 112, 1080 - (i // 3) * 112
            box_icon(c, bx, by, 0.95 * kk, min(1.0, kk * 1.5))
        self.say(c, "box", 752, 1170, 40, "#FBCFE8", a=prog(t, T["s2"], T["s2"] + 0.4))
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        kb = e_io(prog(t, T["brush"] - 0.6, T["brush"] + 0.1))
        scrub = math.sin(t * 14) * 16 * kb
        tooth(c, 540, 820 + 8 * math.sin(t * 1.4), 2.4 * k, min(1.0, k * 1.5), shine=prog(t, T["brush"] + 0.1, T["brush"] + 0.7))
        if kb > 0.01:
            bx = lerp(1100, 600, kb) + scrub
            brush_tool(c, bx, 800, 1.0, kb, ang=0)
            for j in range(6):
                u = (t * 1.2 + j / 6) % 1.0
                c.drawCircle(560 + 70 * math.sin(j * 2.3), 760 - u * 120 + 40 * math.cos(j), 8 + 6 * (1 - u), P("#FFFFFF", 0.7 * (1 - u) * kb))
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["brush"] - 0.9, CYAN, 50)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["dentist"], sfx.pop(5), -6),
              (T["invent"], sfx.sparkle(0.9, 10, 7), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["sugar"], sfx.pop(25), -6), (T["sand"], sfx.pop(26), -6),
               (T["how"], sfx.womp(), -10), (T["how"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["machine"], sfx.pop(31), -6), (T["head"], sfx.whirr(1.4, 150.0, 260.0, 32), -14),
               (T["heaters"], sfx.sizzle(0.6, 33), -10), (T["flings"], sfx.whoosh(0.8, False, 34), -10), (T["holes"], sfx.pop(35), -5),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 37), -6), (T["cools"], sfx.tick(), -10), (T["slowly"], sfx.tick(), -10),
               (T["crys"], sfx.snap(38), -6), (T["crys"] + 0.1, sfx.womp(), -10), (T["crys"] + 0.4, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["thr2"], sfx.whoosh(0.8, False, 41), -12), (T["flash"], sfx.snap(42), -6),
               (T["crys2"], sfx.pop(43), -5), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["rattled"], sfx.buzz(0.6), -12), (T["apart"], sfx.clank(300.0, 0.7, 51), -4),
               (T["apart"] + 0.1, sfx.womp(), -10), (T["apart"] + 0.4, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["y1949"], sfx.pop(55), -6), (T["spring"], sfx.thunk(56), -8),
               (T["longer"], sfx.sparkle(0.8, 8, 57), -10), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["pulls"], sfx.hiss(0.8, 61), -16), (T["humid"], sfx.creak(0.8, 62), -14),
               (T["goo"], sfx.womp(), -10), (T["goo"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["bags"], sfx.pop(65), -5), (T["water4"], sfx.thunk(66), -8),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["spam"], sfx.pop(94), -6)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["head5"], sfx.whirr(1.4, 150.0, 260.0, 96), -14),
               (T["melts"], sfx.sizzle(0.6, 97), -10), (T["flings5"], sfx.whoosh(0.8, False, 98), -10), (T["cool5"], sfx.sparkle(0.8, 8, 99), -10),
               (T["crys5"], sfx.pop(100), -5), (T["crys5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 101), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["s2"] + 0.12 * i, sfx.tick(), -12) for i in range(9)]
        ev += [(T["cong2"], sfx.pop(102), -2), (T["cong2"], sfx.sparkle(1.4, 18, 103), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["dentist2"], sfx.pop(105), -6), (T["brush"] - 0.5, sfx.riser(0.7, 106), -14),
               (T["brush"], sfx.sparkle(0.9, 12, 107), -8), (T["brush"] + 0.1, sfx.ding(), -8)]
        return ev


NAME = "cottoncandy"
EPISODE = CottonCandy
