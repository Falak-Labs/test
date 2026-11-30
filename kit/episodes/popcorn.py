"""Episode 123 - popcorn, the seed that is its own pressure cooker (Virot and Ponomarenko, J. R. Soc. Interface 2015:
the hard hull seals the water in; heated, it turns to steam at about 10 bar, the hull gives way near 180 C, the pop is
the release of water vapour, not the hull cracking, and the kernel flips on a "leg" of starch like a gymnast; Purdue
2020: about 13-14.5 % of a kernel's weight is water, kernels with cuts or weak hulls do not pop, the best popping
kernels have a stronger pericarp; Cretors: a steam-powered machine that stirred the corn in a kettle, Chicago 1893;
Smithsonian: the oldest popcorn, cobs from coastal Peru, about 6,700 years old.)  v2 look, look-3 finish.

Sets: pan (hook: one kernel bursting in slow motion with sound rings from the steam; break1: a field-corn kernel burning
beside a popcorn kernel bursting; cta; closer: a bowl of popcorn in warm cinema light, for the cover), kernel (fix1: the
kernel cut open, water sealed inside; break2: a dried kernel, water gone; fix2: a sealed jar and one seventh of a bar
in blue; break3: a cracked hull leaking steam, the gauge stays low; fix3: a strong hull and the gauge to ten times),
fire (break4: a wire basket over a fire, some black, some hard; fix4: the 1893 steam machine stirring a kettle), burst
(reveal: water to steam, 180 degrees, the hull bursts, sound rings from the steam, the starch puffs out; stat: ancient
cobs from Peru), tag (a perfect flip scored 10, then stuck to a tooth).
"""
from v2_base import *  # noqa: F401,F403

HULL = ("#F4B63F", "#D98A1C", "#A65F0E")
STARCH = ("#F2E2BE", "#E3CC98", "#C9AE76")
WATER = "#60A5FA"
STEAM = "#E0F2FE"


def kernel(c, x, y, r, rot=0.0, a=1.0, cut=0.0, water=0.0, crack=0.0, char=0.0, steam=0.0, swell=0.0, thick=0.0,
           t=0.0):
    """A popcorn kernel (rounded top, pointed tip at the bottom), r = half its width. cut 0..1 shows it cut open:
    starch with water drops (water 0..1) or steam bubbles (steam 0..1); crack 0..1 a split in the hull; char 0..1
    burns it black; swell 0..1 puffs it up before the burst; thick 0..1 draws a thicker hull."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    s = r * (1 + 0.12 * swell)
    pth = skia.Path()
    pth.moveTo(0, s * 1.35)
    pth.cubicTo(-s * 1.15, s * 0.55, -s * 1.05, -s * 1.1, 0, -s * 1.05)
    pth.cubicTo(s * 1.05, -s * 1.1, s * 1.15, s * 0.55, 0, s * 1.35)
    pth.close()
    c.drawPath(pth, P("#000000", 0.3 * a, blur=s * 0.12))
    cols = [mix(HULL[0], "#1F1A17", char), mix(HULL[1], "#120F0D", char), mix(HULL[2], "#0B0908", char)]
    c.drawPath(pth, rad_paint(-s * 0.35, -s * 0.4, s * 1.6, cols, [0.0, 0.55, 1.0], a=a))
    c.drawOval(R(-s * 0.55, -s * 0.85, s * 0.5, s * 0.75), P("#FFFFFF", 0.35 * a * (1 - char), blur=s * 0.06))   # shine
    c.drawOval(R(-s * 0.2, s * 0.95, s * 0.4, s * 0.38), P("#7A4A12", a))                                          # the tip
    if cut > 0:
        inner = skia.Path()
        k = 0.8 - 0.1 * thick
        inner.moveTo(0, s * 1.2 * k)
        inner.cubicTo(-s * 1.1 * k, s * 0.5 * k, -s * k, -s * 1.05 * k, 0, -s * k)
        inner.cubicTo(s * k, -s * 1.05 * k, s * 1.1 * k, s * 0.5 * k, 0, s * 1.2 * k)
        inner.close()
        c.drawPath(inner, rad_paint(0, -s * 0.2, s * 1.2, list(STARCH), [0.0, 0.6, 1.0], a=a * cut))
        rng = random.Random(5)
        for i in range(26):                                   # starch granules
            gx, gy = rng.uniform(-0.6, 0.6) * s, rng.uniform(-0.75, 0.8) * s
            c.drawCircle(gx, gy, s * 0.05, P(STARCH[2], 0.6 * a * cut))
        if water > 0:
            for i in range(14):                               # water drops between the granules
                gx, gy = rng.uniform(-0.55, 0.55) * s, rng.uniform(-0.7, 0.75) * s
                c.drawCircle(gx, gy, s * 0.07, P(WATER, a * cut * water))
        if steam > 0:
            for i in range(14):                               # steam bubbles pressing out
                gx, gy = rng.uniform(-0.55, 0.55) * s, rng.uniform(-0.7, 0.75) * s
                rr_ = s * (0.06 + 0.07 * steam) * (1 + 0.15 * math.sin(t * 9 + i))
                c.drawCircle(gx, gy, rr_, P(STEAM, 0.85 * a * cut * steam))
                c.drawCircle(gx, gy, rr_, P("#93C5FD", 0.7 * a * cut * steam, stroke=max(1.5, s * 0.01)))
    if thick > 0:
        c.drawPath(pth, P(HULL[2], a * thick, stroke=s * 0.12))
    if crack > 0:
        cr = skia.Path()
        cr.moveTo(s * 0.15, -s * 0.95)
        cr.lineTo(s * 0.35, -s * 0.55)
        cr.lineTo(s * 0.2, -s * 0.2)
        cr.lineTo(s * 0.45, s * 0.2)
        c.drawPath(cr, P("#2A1606", a * crack, stroke=s * 0.06))
    c.restore()


def popped(c, x, y, r, rot=0.0, a=1.0, seed=0):
    """A popped piece: lumpy white foam with a few hull flakes."""
    if a <= 0:
        return
    rng = random.Random(seed)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    lumps = [(rng.uniform(-0.55, 0.55) * r, rng.uniform(-0.5, 0.5) * r, rng.uniform(0.45, 0.7) * r) for _ in range(7)]
    for lx, ly, lr in lumps:
        c.drawCircle(lx, ly + lr * 0.08, lr, P("#9C8457", 0.6 * a))
    for lx, ly, lr in lumps:
        c.drawCircle(lx, ly, lr, rad_paint(lx - lr * 0.3, ly - lr * 0.35, lr * 1.3, ["#FBEFD2", "#EDD8A8", "#D2B67E"],
                                           [0.0, 0.6, 1.0], a=a))
    for j in range(2):                                    # thin hull slivers on the rim
        ang = rng.uniform(0, math.tau)
        c.save()
        c.translate(math.cos(ang) * r * 0.75, math.sin(ang) * r * 0.75)
        c.rotate(math.degrees(ang) + 90)
        c.drawOval(R(-r * 0.22, -r * 0.05, r * 0.44, r * 0.1), P(HULL[1], 0.9 * a))
        c.restore()
    c.restore()


def rings(c, x, y, t, t0, a=1.0, col="#FDE68A", n=3, r1=260.0):
    """Sound rings spreading from (x, y) after t0."""
    for j in range(n):
        u = (t - t0 - j * 0.12) / 0.8
        if 0 <= u <= 1:
            c.drawCircle(x, y, 30 + r1 * u, P(col, a * (1 - u), stroke=10 * (1 - u) + 2))


def steam_puff(c, x, y, r, a=1.0):
    if a <= 0:
        return
    for j, (dx, dy, k) in enumerate(((0, 0, 1.0), (-0.5, 0.2, 0.7), (0.5, 0.25, 0.75), (0.1, -0.45, 0.65))):
        c.drawCircle(x + dx * r, y + dy * r, r * k, P(STEAM, 0.55 * a, blur=r * 0.25))


def dial(c, x, y, r, k, a=1.0, col=GOOD, label=None):
    """A round pressure gauge, the needle at k 0..1 (the red zone at the top end)."""
    if a <= 0:
        return
    c.drawCircle(x, y, r, P("#F8FAFC", a))
    c.drawCircle(x, y, r, P("#334155", a, stroke=r * 0.1))
    arc = skia.Path()
    arc.addArc(R(x - r * 0.75, y - r * 0.75, r * 1.5, r * 1.5), 315, 45)
    c.drawPath(arc, P(WARN, a, stroke=r * 0.12, cap="butt"))
    for j in range(9):
        ang = math.radians(135 + j * 33.75)
        c.drawLine(x + math.cos(ang) * r * 0.62, y + math.sin(ang) * r * 0.62, x + math.cos(ang) * r * 0.78,
                   y + math.sin(ang) * r * 0.78, P("#334155", a, stroke=r * 0.04))
    ang = math.radians(135 + 270 * clamp(k))
    c.drawLine(x, y, x + math.cos(ang) * r * 0.66, y + math.sin(ang) * r * 0.66, P(col, a, stroke=r * 0.07))
    c.drawCircle(x, y, r * 0.09, P("#111827", a))
    if label:
        text(c, label, x, y + r * 0.5, r * 0.32, "#111827", "Poppins-Black", a=a)


def pan(c, x, y, w, t, heat=1.0):
    """A dark frying pan on a burner from the side, slightly from above; (x, y) = the pan's centre."""
    for j in range(9):                                        # the blue gas flames
        fx = x - w * 0.36 + j * w * 0.09
        fl = 26 + 10 * math.sin(t * 20 + j * 1.7)
        c.drawOval(R(fx - 9, y + 70 - fl * heat, 18, fl * heat), P("#60A5FA", 0.8 * heat))
        add_glow(c, fx, y + 70 - fl * 0.4, 24, "#3B82F6", 0.4 * heat)
    c.drawRect(R(x - w * 0.45, y + 70, w * 0.9, 24), P("#1F2937"))
    c.drawOval(R(x - w / 2, y - 44, w, 110), P("#111827"))
    c.drawOval(R(x - w / 2 + 14, y - 40, w - 28, 84), P("#2B2F3A"))
    c.drawLine(x + w / 2 - 10, y + 6, x + w / 2 + 220, y - 30, P("#111827", 1, stroke=30))


class Popcorn(EpisodeV2):
    BUILD_NO = 123
    LOOK = 3
    FIRST_SET = "pan"
    CLEAR = "#120B07"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "POPCORN", "ar_sa": "الفشار"}
    EMPH = {"en": ["POP", "POPCORN", "SHELL", "BREAKING", "BURNS", "BURST", "SPECIAL", "SHINY", "WATER", "DRIES",
                   "SEALED", "JAR", "SEVENTH", "CRACK", "STEAM", "NEVER", "STRONG", "TEN", "FIRE", "BURNED", "HARD",
                   "1893", "MACHINE", "EVENLY", "FOLLOW", "BLACK", "ORANGE", "180", "BURSTS", "PUFFS", "OLDEST",
                   "PERU", "THOUSAND", "CONGRATS", "YOURSELF", "GYMNAST", "TEETH", "MOVIE"],
            "ar_sa": ["صوت", "الفشار", "قشرته", "تنكسر", "تحترق", "تنفجر", "خاص", "صلبة", "الماء", "تجف", "مغلق",
                      "سُبع", "شق", "البخار", "أقوى", "ضغطه", "النار", "فاحترق", "صلبًا", "آلة", "بالتساوي", "تابعنا",
                      "الأسود", "برتقالي", "بخارًا", "وثمانين", "بفرقعة", "البيرو", "آلاف", "مبروك", "بنفسك", "جمباز",
                      "أسنانك", "الفيلم"]}
    KEYS = {"ar_sa": {
        ("hook", "POP"): "صوت", ("hook", "SHELL"): "قشرته", ("hook", "BREAKING"): "تنكسر",
        ("break1", "CORN"): "الذره", ("break1", "BURNS"): "تحترق", ("break1", "BURST"): "تنفجر",
        ("fix1", "SPECIAL"): "خاص", ("fix1", "SHELL"): "قشرته", ("fix1", "WATER"): "الماء",
        ("break2", "DRIES"): "تجف", ("break2", "WATER"): "ماء",
        ("fix2", "JAR"): "وعاء", ("fix2", "SEVENTH"): "سبع",
        ("break3", "CRACK"): "شق", ("break3", "STEAM"): "البخار", ("break3", "NEVER"): "تنفجر",
        ("fix3", "STRONG"): "اقوي", ("fix3", "STEAM"): "البخار", ("fix3", "TEN"): "ضغطه",
        ("break4", "FIRE"): "النار", ("break4", "BURNED"): "فاحترق", ("break4", "HARD"): "صلبا",
        ("fix4", "1893"): "صنعوا", ("fix4", "MACHINE"): "اله", ("fix4", "EVENLY"): "بالتساوي",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BLACK"): "الاسود", ("cta", "ORANGE"): "برتقالي",
        ("reveal", "STEAM"): "بخارا", ("reveal", "180"): "وثمانين", ("reveal", "BURSTS"): "تنفتح",
        ("reveal", "POP"): "بفرقعه", ("reveal", "PUFFS"): "بفرقعه",
        ("stat", "OLDEST"): "واقدم", ("stat", "PERU"): "البيرو", ("stat", "THOUSAND"): "الاف",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "GYMNAST"): "جمباز", ("tag", "TEETH"): "اسنانك", ("tag", "MOVIE"): "الفيلم"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a black box that's orange"),
                   "stat": [("180°", "IT BURSTS"), ("10×", "THE AIR'S PUSH"), ("6,000+", "YEARS, PERU")],
                   "L": {"notshell": "NOT THE SHELL BREAKING", "burns": "MOST CORN: BURNS", "why": "WHY DOES POPCORN BURST?",
                         "shell": "A HARD, SHINY SHELL", "water": "A LITTLE WATER INSIDE", "dry": "DRIED OUT: NO WATER",
                         "jar": "A SEALED JAR", "seventh": "1/7 WATER", "crack": "A TINY CRACK", "never": "IT NEVER POPS",
                         "strong": "A STRONG SHELL", "ten": "10× THE AIR'S PUSH", "fire": "OVER A FIRE",
                         "uneven": "SOME BURN, SOME STAY HARD", "machine": "1893: A STEAM MACHINE", "even": "STIRRED EVENLY",
                         "steam": "WATER TO STEAM", "deg": "180°", "burst": "THE SHELL BURSTS", "popsound": "THE POP = STEAM ESCAPING",
                         "puff": "THE STARCH PUFFS UP", "peru": "PERU: 6,000+ YEARS", "name": "POPCORN",
                         "flip": "A PERFECT FLIP", "teeth": "STUCK IN YOUR TEETH"}},
            "ar_sa": {"follow": ("تابعنا", "القادم: الصندوق الأسود البرتقالي"),
                      "stat": [("180°", "تنفجر"), ("10×", "ضغط الهواء"), ("6000+", "سنة، البيرو")],
                      "L": {"notshell": "ليس صوت القشرة", "burns": "أغلب الذرة: تحترق", "why": "لماذا تنفجر؟",
                            "shell": "قشرة صلبة لامعة", "water": "قليل من الماء داخلها", "dry": "جفت: لا ماء",
                            "jar": "وعاء مغلق", "seventh": "سُبع وزنها ماء", "crack": "شق صغير", "never": "لا تنفجر أبدًا",
                            "strong": "قشرة أقوى", "ten": "ضغط أقوى عشر مرات", "fire": "فوق النار",
                            "uneven": "بعضه يحترق وبعضه صلب", "machine": "آلة بخارية", "even": "تقلّبه بالتساوي",
                            "steam": "الماء يصير بخارًا", "deg": "180°", "burst": "القشرة تنفتح", "popsound": "الفرقعة = البخار",
                            "puff": "النشا ينتفخ", "peru": "البيرو: أكثر من 6000 سنة", "name": "الفشار",
                            "flip": "قفزة مثالية", "teeth": "عالق في أسنانك"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "pop": ("hook", "POP", 0.1), "shell": ("hook", "SHELL", 0.6), "breaking": ("hook", "BREAKING", 0.9),
            "corn": ("break1", "CORN", 0.1), "burns": ("break1", "BURNS", 0.3), "burst": ("break1", "BURST", 0.9),
            "special": ("fix1", "SPECIAL", 0.2), "shell1": ("fix1", "SHELL", 0.5), "water": ("fix1", "WATER", 0.8),
            "dries": ("break2", "DRIES", 0.4), "water2": ("break2", "WATER", 0.8),
            "jar": ("fix2", "JAR", 0.35), "seventh": ("fix2", "SEVENTH", 0.75),
            "crack": ("break3", "CRACK", 0.25), "steam3": ("break3", "STEAM", 0.5), "never": ("break3", "NEVER", 0.9),
            "strong": ("fix3", "STRONG", 0.15), "steam4": ("fix3", "STEAM", 0.45), "ten": ("fix3", "TEN", 0.75),
            "fire": ("break4", "FIRE", 0.15), "burned": ("break4", "BURNED", 0.45), "hard": ("break4", "HARD", 0.9),
            "y1893": ("fix4", "1893", 0.1), "machine": ("fix4", "MACHINE", 0.3), "evenly": ("fix4", "EVENLY", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "black": ("cta", "BLACK", 0.7), "orange": ("cta", "ORANGE", 0.95),
            "steam": ("reveal", "STEAM", 0.15), "deg": ("reveal", "180", 0.35), "bursts": ("reveal", "BURSTS", 0.5),
            "popr": ("reveal", "POP", 0.75), "puffs": ("reveal", "PUFFS", 0.9),
            "s1": ("stat", "OLDEST", 0.1), "s2": ("stat", "PERU", 0.4), "s3": ("stat", "THOUSAND", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "gym": ("tag", "GYMNAST", 0.3), "teeth": ("tag", "TEETH", 0.7), "movie": ("tag", "MOVIE", 0.95)})
        T["why1"] = max(T["burst"], T["burns"] + 0.6)
        T["water1"] = max(T["water"], T["shell1"] + 0.4)
        T["water2a"] = max(T["water2"], T["dries"] + 0.4)
        T["seventh1"] = max(T["seventh"], T["jar"] + 0.4)
        T["never1"] = max(T["never"], T["crack"] + 0.6)
        T["ten1"] = max(T["ten"], T["strong"] + 0.6)
        T["hard1"] = max(T["hard"], T["burned"] + 0.4)
        T["even1"] = max(T["evenly"], T["machine"] + 0.5)
        T["bursts1"] = max(T["bursts"], T["steam"] + 0.6)
        T["popr1"] = max(T["popr"], T["bursts1"] + 0.3)
        T["puffs1"] = max(T["puffs"], T["popr1"] + 0.3)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["teeth1"] = max(T["teeth"], T["gym"] + 0.7)
        self.cut(s("fix1") - 0.12, "kernel", 1)
        self.cut(s("break4") - 0.12, "fire", -1)
        self.cut(s("cta") - 0.12, "pan", 1)
        self.cut(s("reveal") - 0.12, "burst", -1)
        self.cut(s("closer") - 0.12, "pan", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["why1"], T["water1"]), (T["water2a"], T["seventh1"]), (T["never1"], T["ten1"]),
                      (T["hard1"], T["even1"])]
        self.shakes = [(T["pop"], 0.35, 8), (T["why1"], 0.3, 5), (T["water1"], 0.25, 4), (T["water2a"], 0.3, 5),
                       (T["seventh1"], 0.25, 4), (T["never1"], 0.3, 5), (T["ten1"], 0.3, 5), (T["hard1"], 0.3, 5),
                       (T["even1"], 0.25, 4), (T["bursts1"], 0.4, 10), (s("closer") + 0.2, 0.3, 5), (T["teeth1"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#3A2416", "#120B07"])

    def kitchen(self, c, t, warm=0.0):
        vrect(c, 0, 0, W, 1260, [mix("#2A1C14", "#3B1E10", warm), mix("#4A3022", "#5A2A14", warm), mix("#20150F", "#1E0E06", warm)],
              [0.0, 0.55, 1.0])
        for j in range(8):                                    # tiles
            c.drawLine(0, 120 + j * 110, W, 120 + j * 110, P("#000000", 0.12, stroke=3))
        add_glow(c, 820, 200, 320, "#FFB86B", 0.25 + 0.25 * warm)
        c.drawRect(R(0, 1060, W, 200), P("#2A2F3A"))                # the stove top

    # ------------------------------------------------------------------ set: pan (hook, break1, cta, closer)
    def draw_pan(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "hook":                                       # one kernel, huge, bursting in slow motion
            self.post.light, self.post.rays, self.post.dust = (540, 300), 0.45, 0.35
            vrect(c, 0, 0, W, 1260, ["#1A0F08", "#3A2214", "#1A0F08"], [0.0, 0.5, 1.0])
            add_glow(c, 540, 1180, 600, "#FF7A2F", 0.4)
            c.drawRect(R(0, 1100, W, 160), lin_paint(0, 1100, 0, 1260, ["#2B2F3A", "#111318"]))
            tb = T["pop"] + 0.05
            sw = prog(t, 0.0, tb)
            k = prog(t, tb, tb + 1.6)
            if k <= 0:
                kernel(c, 540, 760, 200, rot=-8 + 4 * math.sin(t * 30) * sw, swell=sw, t=t)
                for j in range(3):
                    u = (t * 1.4 + j / 3) % 1.0
                    c.drawCircle(470 + j * 70, 1080 - u * 220, 10 + 16 * u, P("#FFFFFF", 0.18 * (1 - u), blur=6))
            else:
                steam_puff(c, 560, 600 - 120 * k, 120 + 160 * k, a=0.55 * (1 - k))
                rings(c, 560, 600, t, tb, a=1.0, n=3, r1=340)
                popped(c, 540, 740 - 60 * e_out(k), 90 + 190 * e_out(k), rot=-10 + 30 * k, seed=3)
                for j, ang in enumerate((-140, -40, 200)):        # hull pieces flying apart
                    d = 180 + 260 * e_out(k)
                    hx, hy = 540 + math.cos(math.radians(ang)) * d, 740 + math.sin(math.radians(ang)) * d * 0.6
                    c.save()
                    c.translate(hx, hy)
                    c.rotate(ang + 300 * k)
                    c.drawOval(R(-50, -20, 100, 40), P(HULL[1], 1 - 0.4 * k))
                    c.restore()
            self.ui["k"] = (540, 760)
        elif ph in ("break1", "cta"):
            self.post.light, self.post.rays, self.post.dust = (820, 200), 0.4, 0.3
            self.kitchen(c, t)
            pan(c, 540, 980, 760, t)
            if ph == "break1":
                kb = prog(t, T["burns"] - 0.2, T["burns"] + 1.0)      # field corn: it just burns
                kernel(c, 330, 880, 120, rot=-12, char=kb)
                if kb > 0:
                    for j in range(4):
                        u = (t * 0.8 + j / 4) % 1.0
                        c.drawCircle(330 + math.sin(u * 6 + j) * 30, 820 - u * 360, 30 + 50 * u, P("#3F3F46", 0.5 * kb * (1 - u), blur=10))
                kp = prog(t, T["why1"] - 0.3, T["why1"] + 0.4)         # popcorn: it bursts
                if kp <= 0:
                    kernel(c, 750, 880, 120, rot=8)
                else:
                    popped(c, 750, 860 - 60 * e_out(kp), 90 + 100 * e_out(kp), rot=20 * kp, seed=5)
                    rings(c, 750, 860, t, T["why1"] - 0.3, a=1.0, n=2, r1=220)
                self.ui["field"] = (330, 880)
            else:
                for j in range(9):
                    popped(c, 260 + j * 62, 930 - (j % 3) * 30, 52, rot=j * 37, seed=j)
        else:                                                  # closer: a bowl of popcorn in warm cinema light
            self.post.light, self.post.rays, self.post.dust = (540, 160), 0.6, 0.4
            vrect(c, 0, 0, W, 1260, ["#2A0F0A", "#5A1E12", "#1A0806"], [0.0, 0.6, 1.0])
            for j in range(5):                                 # the cinema's light beam and red seats
                c.drawRRect(rr(-40 + j * 240, 1000, 200, 300, 60), P("#7F1D1D"))
            light_cone(c, 540, -40, 90, 1300, 40, "#FFE8B0", 0.22)
            c.drawPath(self._bowl_path(), P("#E5484D"))
            for j in range(7):
                c.drawRect(R(300 + j * 70, 760, 30, 300), P("#F8FAFC", 0.85))
            rng = random.Random(11)
            for i in range(30):
                px_ = rng.uniform(300, 780)
                py_ = rng.uniform(560, 780) - (1 - abs(px_ - 540) / 260) * 120
                popped(c, px_, py_, rng.uniform(52, 72), rot=rng.uniform(0, 360), seed=i)
            for j in range(3):                                  # a few still flying
                u = (t * 0.6 + j / 3) % 1.0
                popped(c, 400 + j * 140, 520 - math.sin(u * math.pi) * 260, 48, rot=u * 540, seed=40 + j, a=1 - u * 0.3)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2B2F3A", "#05070F"]))

    def _bowl_path(self):
        b = skia.Path()
        b.moveTo(270, 760)
        b.lineTo(810, 760)
        b.lineTo(730, 1150)
        b.lineTo(350, 1150)
        b.close()
        return b

    def ui_pan(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 300, "notshell", T["shell"] - 0.2, s("break1") + 0.1, accent=HILITE, size=50)
        elif ph == "break1":
            fx_, fy = self.ui.get("field", (330, 900))
            self.label(fx_, fy - 100, 300, 470, "burns", T["burns"] - 0.1, s("fix1") - 0.12, accent="#94A3B8", size=40)
            self.chip(540, 300, "why", T["why1"] - 0.2, s("fix1") - 0.12, accent=HILITE, size=50)
            self.badge("alert", T["why1"], s("fix1") - 0.2, x=920, y=470)
        elif ph == "closer":
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: kernel (fix1 .. fix3)
    def draw_kernel(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 220), 0.35, 0.25
        vrect(c, 0, 0, W, 1260, ["#1C130D", "#2E1F14", "#1C130D"], [0.0, 0.5, 1.0])
        add_glow(c, 540, 700, 420, "#F59E0B", 0.15)
        kx, ky, kr = 540, 760, 230
        if ph == "fix1":
            cut = prog(t, T["shell1"] - 0.2, T["shell1"] + 0.4)
            wat = prog(t, T["water1"] - 0.3, T["water1"] + 0.3)
            kernel(c, kx, ky, kr, cut=cut, water=wat, t=t)
            if cut > 0:
                add_glow(c, kx, ky, 300, HULL[0], 0.25 * prog(t, T["shell1"], T["shell1"] + 0.3))
        elif ph == "break2":
            dry = prog(t, T["dries"] - 0.3, T["water2a"])
            kernel(c, kx, ky, kr * (1 - 0.05 * dry), cut=1.0, water=1 - dry, t=t)
            for j in range(10):                                 # water drifting away
                u = clamp(dry * 1.3 - j * 0.03)
                if 0 < u < 1:
                    c.drawCircle(kx - 140 + j * 30 + u * 60 * math.sin(j), ky - 100 - u * 420, 14, P(WATER, 0.9 * (1 - u)))
        elif ph == "fix2":                                      # a sealed jar, and a seventh of the weight in blue
            jk = prog(t, s("fix2"), T["jar"] + 0.2)
            c.drawRRect(rr(300, 420, 480, 640, 60), P("#BFDBFE", 0.18 * jk))
            c.drawRRect(rr(300, 420, 480, 640, 60), P("#E0F2FE", 0.8 * jk, stroke=10))
            lid = prog(t, T["jar"] - 0.2, T["jar"] + 0.3)
            c.drawRRect(rr(280, 380 - 120 * (1 - lid), 520, 70, 20), P("#B45309", jk))
            rng = random.Random(2)
            for i in range(34):
                kernel(c, rng.uniform(350, 730), rng.uniform(720, 1020), 34, rot=rng.uniform(-60, 60), a=jk)
            sk = prog(t, T["seventh1"] - 0.3, T["seventh1"] + 0.3)
            if sk > 0:                                          # one seventh of a bar
                x0, y0, w_ = 160, 1120, 760
                for j in range(7):
                    col = WATER if j == 0 else HULL[1]
                    c.drawRRect(rr(x0 + j * w_ / 7 + 4, y0, w_ / 7 - 8, 70, 12), P(col, sk))
        elif ph == "break3":
            crk = prog(t, T["crack"] - 0.2, T["crack"] + 0.3)
            kernel(c, kx, ky, kr, cut=0.0, crack=crk, t=t)
            if crk > 0:
                for j in range(4):                              # steam hissing out of the crack
                    u = (t * 1.3 + j / 4) % 1.0
                    c.drawCircle(kx + 90 + u * 200, ky - 200 - u * 220, 16 + 40 * u, P(STEAM, 0.6 * crk * (1 - u), blur=8))
            dial(c, 860, 400, 120, 0.15 + 0.05 * math.sin(t * 3), col=WARN)
        else:                                                   # fix3: a strong shell, steam pushing, the gauge to 10x
            st_ = prog(t, T["steam4"] - 0.3, T["ten1"])
            kernel(c, kx, ky, kr, cut=1.0, steam=st_, thick=prog(t, T["strong"] - 0.2, T["strong"] + 0.3), swell=0.4 * st_, t=t)
            for j in range(8):                                  # the steam pushing on the shell
                ang = math.radians(j * 45)
                r0 = kr * 0.95
                c.drawLine(kx + math.cos(ang) * r0 * 0.7, ky + math.sin(ang) * r0 * 0.7, kx + math.cos(ang) * r0 * 1.05,
                           ky + math.sin(ang) * r0 * 1.05, P(STEAM, st_, stroke=8))
            dial(c, 860, 400, 120, 0.15 + 0.8 * prog(t, T["steam4"], T["ten1"]), col=GOOD)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#1C130D", "#05070F"]))

    def ui_kernel(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 300, "shell", T["shell1"] - 0.2, T["water1"] - 0.2, accent=HULL[0], size=50)
            self.chip(540, 300, "water", T["water1"] - 0.2, s("break2") - 0.12, accent=WATER, size=50)
            self.badge("check", T["water1"], s("break2") - 0.15, x=920, y=470)
        elif ph == "break2":
            self.chip(540, 300, "dry", T["dries"] - 0.1, s("fix2") - 0.12, accent=WARN, size=50)
            self.badge("alert", T["water2a"], s("fix2") - 0.2, x=920, y=470)
            self.red(T["water2a"], 1.0)
        elif ph == "fix2":
            self.chip(540, 300, "jar", T["jar"] - 0.2, s("break3") - 0.12, accent="#E0F2FE", size=48)
            self.chip(540, 1215, "seventh", T["seventh1"] - 0.2, s("break3") - 0.12, accent=WATER, size=40)
            self.badge("check", T["seventh1"], s("break3") - 0.15, x=920, y=470)
        elif ph == "break3":
            self.label(630, 590, 300, 300, "crack", T["crack"] - 0.1, s("fix3") - 0.12, accent=WARN, size=42)
            self.chip(540, 1150, "never", T["never1"] - 0.2, s("fix3") - 0.12, accent=WARN, size=48)
            self.badge("alert", T["never1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["never1"], 1.0)
        else:
            self.chip(540, 300, "strong", T["strong"] - 0.1, T["ten1"] - 0.2, accent=HULL[0], size=50)
            self.chip(540, 1150, "ten", T["ten1"] - 0.2, s("break4") - 0.12, accent=GOOD, size=46)
            self.badge("check", T["ten1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: fire (break4, fix4)
    def draw_fire(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "break4":                                     # a wire basket over a fire
            self.post.light, self.post.rays, self.post.dust = (540, 980), 0.45, 0.4
            vrect(c, 0, 0, W, 1260, ["#0B0F1F", "#1A1430", "#2A1A14"], [0.0, 0.6, 1.0])
            v2.stars(c, W, H, t, 0.6)
            c.drawRect(R(0, 1080, W, 180), P("#2A1D14"))
            for j in range(5):
                c.drawLine(380 + j * 70, 1120, 470 + j * 40, 1060, P("#5B3A1E", 1, stroke=26))
            v2.flame(c, 600, 1090, 110, 420, t, power=1.0, seed=2, ang=-90)
            c.save()
            c.translate(630, 700)
            c.scale(1.5, 1.5)
            c.translate(-630, -700)
            c.drawLine(140, 700, 540, 640, P("#8B5A2B", 1, stroke=18))               # the handle
            c.drawOval(R(480, 600, 300, 200), P("#94A3B8", 0.9, stroke=6))
            for j in range(9):
                c.drawLine(490 + j * 32, 610, 490 + j * 32, 790, P("#94A3B8", 0.6, stroke=3))
            kb = prog(t, T["burned"] - 0.3, T["hard1"])
            rng = random.Random(8)
            for i in range(10):
                x, y = rng.uniform(520, 740), rng.uniform(650, 760)
                fate = i % 3
                if fate == 0:
                    kernel(c, x, y, 26, rot=rng.uniform(-40, 40), char=kb)
                elif fate == 1:
                    kernel(c, x, y, 26, rot=rng.uniform(-40, 40))
                else:
                    popped(c, x, y - 10, 34, rot=i * 50, seed=i, a=kb)
            c.restore()
        else:                                                  # the 1893 steam machine
            self.post.light, self.post.rays, self.post.dust = (760, 300), 0.5, 0.35
            vrect(c, 0, 0, W, 1260, ["#3B2A1A", "#5A3E24", "#2A1C10"], [0.0, 0.55, 1.0])
            add_glow(c, 760, 300, 300, "#FFD28A", 0.4)
            c.drawRRect(rr(180, 380, 720, 700, 30), P("#7A1F1F"))                     # the cart
            c.drawRRect(rr(220, 420, 640, 440, 20), P("#FDE7C2", 0.25))                  # the glass case
            c.drawRRect(rr(220, 420, 640, 440, 20), P("#FCD34D", 1, stroke=10))
            for wx in (300, 780):
                c.drawCircle(wx, 1110, 80, P("#1F1A17"))
                c.drawCircle(wx, 1110, 36, P("#B45309"))
            c.drawRRect(rr(270, 520, 120, 200, 20), P("#B45309"))                       # the brass steam engine
            c.drawCircle(330, 500, 30, P("#D97706"))
            steam_puff(c, 330, 440 - 40 * ((t * 0.7) % 1.0), 40, a=0.6)
            ang = t * 4                                          # the flywheel and the stirrer in the kettle
            c.drawCircle(450, 620, 50, P("#78350F", 1, stroke=10))
            c.drawLine(450, 620, 450 + math.cos(ang) * 50, 620 + math.sin(ang) * 50, P("#78350F", 1, stroke=8))
            c.drawLine(450, 620, 620, 560, P("#A16207", 1, stroke=8))
            c.drawPath(self._kettle(), P("#9CA3AF"))
            c.drawLine(640, 540, 640 + math.cos(ang * 1.5) * 70, 610, P("#4B5563", 1, stroke=8))
            ev = prog(t, T["even1"] - 0.6, T["even1"] + 0.6)
            rng = random.Random(4)
            for i in range(16):                                  # kernels tumbling, popping evenly
                u = (t * 0.9 + i / 16) % 1.0
                x = 540 + 160 * math.cos(u * math.tau + i)
                y = 760 - 140 * abs(math.sin(u * math.tau * 1.5 + i))
                if rng.random() < 0.5 + 0.5 * ev:
                    popped(c, x, y, 30, rot=u * 400, seed=i)
                else:
                    kernel(c, x, y, 16, rot=u * 400)
            for i in range(14):
                popped(c, 260 + (i % 7) * 85, 820 - (i // 7) * 40, 40, rot=i * 40, seed=60 + i)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A1C10", "#05070F"]))

    def _kettle(self):
        k = skia.Path()
        k.moveTo(560, 540)
        k.lineTo(740, 540)
        k.lineTo(710, 640)
        k.lineTo(590, 640)
        k.close()
        return k

    def ui_fire(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 300, "fire", T["fire"] - 0.2, T["burned"] - 0.1, accent="#FB923C", size=50)
            self.chip(540, 300, "uneven", T["burned"] - 0.1, s("fix4") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["hard1"], s("fix4") - 0.2, x=920, y=470)
            self.red(T["hard1"], 1.0)
        else:
            self.chip(540, 300, "machine", T["y1893"] - 0.2, T["even1"] - 0.2, accent=HILITE, size=48)
            self.chip(540, 300, "even", T["even1"] - 0.2, s("cta") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["even1"], s("cta") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: burst (reveal, stat)
    def draw_burst(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.45, 0.35
        vrect(c, 0, 0, W, 1260, ["#1A0F08", "#3A2214", "#1A0F08"], [0.0, 0.5, 1.0])
        kx, ky, kr = 520, 760, 210
        if ph == "reveal":
            st_ = prog(t, T["steam"] - 0.2, T["deg"] + 0.3)
            b = prog(t, T["bursts1"] - 0.1, T["bursts1"] + 0.9)
            tk = prog(t, T["steam"], T["deg"] + 0.2)
            c.drawRRect(rr(880, 360, 70, 520, 35), P("#F8FAFC"))                       # the thermometer
            c.drawRRect(rr(895, 380 + 440 * (1 - tk), 40, 440 * tk + 10, 20), P(WARN))
            c.drawCircle(915, 880, 50, P(WARN))
            if b <= 0:
                kernel(c, kx, ky, kr, cut=1.0, water=1 - st_, steam=st_, swell=0.6 * st_ + 0.1 * math.sin(t * 40) * st_, t=t)
            else:
                steam_puff(c, kx + 40, ky - 160 - 120 * b, 120 + 180 * b, a=1 - 0.7 * b)
                rings(c, kx + 40, ky - 160, t, T["popr1"] - 0.1, a=1.0, n=3, r1=360)
                pk = e_out(prog(t, T["puffs1"] - 0.4, T["puffs1"] + 0.5))
                popped(c, kx, ky - 40 * pk, 120 + 160 * max(pk, 0.3 * b), rot=-10 + 20 * b, seed=7)
                for j, ang in enumerate((-150, -30, 160, 20)):
                    d = 200 + 200 * e_out(b)
                    c.save()
                    c.translate(kx + math.cos(math.radians(ang)) * d, ky + math.sin(math.radians(ang)) * d * 0.6)
                    c.rotate(ang + 300 * b)
                    c.drawOval(R(-46, -18, 92, 36), P(HULL[1], 1 - 0.5 * b))
                    c.restore()
            self.ui["steam"] = (kx + 40, ky - 200)
        else:                                                  # stat: ancient cobs from Peru
            c.drawRect(R(0, 900, W, 360), lin_paint(0, 900, 0, 1260, ["#C8A36A", "#8C6A3A"]))
            for j in range(4):
                cx, cy = 260 + j * 190, 1010 + (j % 2) * 40
                c.save()
                c.translate(cx, cy)
                c.rotate(-20 + j * 12)
                c.drawRRect(rr(-30, -90, 60, 180, 30), P("#C08A3E"))
                for q in range(6):
                    for w_ in range(3):
                        c.drawCircle(-16 + w_ * 16, -70 + q * 28, 8, P("#7C4A16"))
                c.restore()
            c.drawPath(self._pot(), P("#9A3412"))
            c.drawPath(self._pot(), P("#7C2D12", 1, stroke=8))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#3A2214", "#05070F"]))

    def _pot(self):
        p = skia.Path()
        p.moveTo(800, 900)
        p.cubicTo(700, 920, 700, 1120, 820, 1150)
        p.lineTo(940, 1150)
        p.cubicTo(1060, 1120, 1060, 920, 960, 900)
        p.close()
        return p

    def ui_burst(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 300, "steam", T["steam"] - 0.1, T["deg"] - 0.1, accent=STEAM, size=50)
            self.chip(915, 300, "deg", T["deg"] - 0.1, T["bursts1"] - 0.1, accent=WARN, size=56)
            self.chip(540, 300, "burst", T["bursts1"] - 0.1, T["popr1"] - 0.1, accent=HULL[0], size=50)
            self.chip(540, 300, "popsound", T["popr1"] - 0.1, T["puffs1"] - 0.1, accent=HILITE, size=46)
            self.chip(540, 300, "puff", T["puffs1"] - 0.1, s("stat") - 0.1, accent=GOOD, size=50)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 120), 0.5, 0.35
        vrect(c, 0, 0, W, 1260, ["#0B0F1F", "#1E1B3A", "#120B07"], [0.0, 0.6, 1.0])
        c.drawRect(R(60, 120, 960, 420), P("#E0F2FE", 0.18))                            # the cinema screen's glow
        add_glow(c, 540, 330, 500, "#BFDBFE", 0.3)
        for j in range(5):
            c.drawRRect(rr(-40 + j * 240, 1020, 200, 260, 60), P("#7F1D1D"))
        g = prog(t, T["gym"] - 0.6, T["gym"] + 0.4)                                     # the flip
        if t < T["teeth1"] - 0.2:
            x = lerp(260, 720, g)
            y = 860 - math.sin(g * math.pi) * 420
            popped(c, x, y, 70, rot=300 * e_io(g), seed=9)
            for q in range(5):
                gg = clamp(g - q * 0.04)
                popped(c, lerp(260, 720, gg), 860 - math.sin(gg * math.pi) * 420, 60, rot=300 * gg, seed=9, a=0.12)
            sc = prog(t, T["gym"] + 0.3, T["gym"] + 0.6)
            if sc > 0:                                                                   # a judge's card: 10
                c.drawRRect(rr(820, 640, 160, 200, 16), P("#F8FAFC", sc))
                text(c, "10", 900, 780, 110, "#111827", "Poppins-Black", a=sc)
        else:                                                                            # stuck to a tooth
            k = prog(t, T["teeth1"] - 0.2, T["teeth1"] + 0.3)
            c.save()
            c.translate(540, 760)
            c.scale(0.6 + 0.4 * e_back(k), 0.6 + 0.4 * e_back(k))
            tooth = skia.Path()
            tooth.moveTo(-180, -200)
            tooth.cubicTo(-200, -320, -40, -300, 0, -250)
            tooth.cubicTo(40, -300, 200, -320, 180, -200)
            tooth.cubicTo(170, -40, 120, 120, 90, 260)
            tooth.cubicTo(70, 320, 20, 280, 0, 120)
            tooth.cubicTo(-20, 280, -70, 320, -90, 260)
            tooth.cubicTo(-120, 120, -170, -40, -180, -200)
            tooth.close()
            c.drawPath(tooth, P("#F8FAFC"))
            c.drawPath(tooth, P("#CBD5E1", 1, stroke=8))
            c.drawOval(R(-30, -250, 120, 60), P(HULL[1]))                               # the hull flake, stuck
            c.drawOval(R(-10, -244, 50, 20), P(HULL[0]))
            c.restore()
            for j in range(3):
                u = (t * 1.5 + j / 3) % 1.0
                text(c, "!", 780 + j * 50, 520 - u * 40, 80, WARN, "Poppins-Black", a=k * (1 - u))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#120B07", "#05070F"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 300, "flip", T["gym"] - 0.3, T["teeth1"] - 0.2, accent=HILITE, size=50)
        self.chip(540, 300, "teeth", T["teeth1"] - 0.2, self.duration + 1, accent=WARN, size=50)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(1.4, 60.0), -20), (T["pop"] + 0.05, sfx.pop(61), 0), (T["pop"] + 0.08, sfx.whoosh(0.4, True, 62), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["burns"], sfx.hiss(1.0, 64), -16),
               (T["why1"] - 0.3, sfx.pop(65), -2), (T["why1"], sfx.alarm(2, 820.0), -14)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 66), -6), (T["shell1"], sfx.click(67), -8),
               (T["water1"], sfx.ding(), -8), (T["water1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["water2a"], sfx.womp(), -10), (T["jar"], sfx.thunk(68), -6), (T["seventh1"], sfx.ding(), -8),
               (T["seventh1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["crack"], sfx.tick(), -6), (T["crack"] + 0.2, sfx.hiss(1.2, 69), -14), (T["never1"], sfx.womp(), -10)]
        ev += [(T["strong"], sfx.thud(0.4, 70), -8), (T["ten1"], sfx.ding(), -8), (T["ten1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 71), -6), (T["fire"], sfx.hiss(1.4, 72), -16),
               (T["hard1"], sfx.alarm(2, 820.0), -14)]
        ev += [(T["y1893"], sfx.hiss(0.8, 73), -14), (T["even1"], sfx.pop(74), -6), (T["even1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["steam"], sfx.hiss(1.2, 95), -14),
               (T["bursts1"], sfx.pop(96), 0), (T["bursts1"] + 0.05, boom(0.5, 97), -10), (T["puffs1"], sfx.ding(), -8)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["gym"], sfx.whoosh(0.4, True, 105), -8),
               (T["gym"] + 0.4, sfx.ding(), -8), (T["teeth1"], sfx.womp(), -8)]
        return ev


NAME = "popcorn"
EPISODE = Popcorn
