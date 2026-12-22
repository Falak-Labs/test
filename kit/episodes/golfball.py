"""Episode 127 - why a golf ball has dimples (Scientific American 2004, Penn State 2007, ScienceABC, Mental Floss, Gizmodo:
a smooth ball would go about half as far; the air leaves the back of a smooth ball early and the wide, low-pressure
wake behind it pulls the ball back; dimples stir the thin layer of air next to the ball into a turbulent one that
clings on longer, so the wake shrinks and the drag is about half; backspin gives about half of a golf ball's lift and
the dimples the other half; most balls have 300 to 500 dimples about 0.25 mm (0.010 inch) deep; golfers found that
old, nicked balls flew farther than new smooth ones, so makers dented new balls on purpose; dimples were in use by
1905).  v2 look, look-3 finish.  Plain white balls, no brand, no real people.

Sets: range (hook: a smooth ball and a dimpled ball leave the tee together, the smooth one lands half way), tee (break1:
a huge dimpled ball on a tee and the question; cta; closer, for the cover), wind (fix1: air flowing past a smooth ball
lets go at the back and leaves a big messy swirl; break2: zoom to the thin calm layer that lets go early; fix2: dimples
appear, tiny swirls stir the layer, it holds on longer, the swirl behind shrinks; reveal: smooth and dimpled side by
side and two bars, one twice as long), shop (break3: smooth balls on a shelf, a maker's thought of a dented ball
crossed out; fix3: an old scuffed ball outflies a new smooth one, then a hammer dents a new ball), spin (break4: the
backspinning ball and a wing, a lift bar half full; fix4: dimples pop in and the other half fills), paper (stat: a
dimple cut open beside a stack of three sheets of paper), pond (tag: the golfer's shot plops into a pond).
"""
from v2_base import *  # noqa: F401,F403

BALL = ("#FFFFFF", "#E7ECF3", "#A9B5C7")
AIR = "#7DD3FC"
WAKE = "#FB7185"
LAYER = "#FDE047"
LIFT = "#4ADE80"
DIMP = "#22D3EE"
SPINC = "#60A5FA"
GRASS = ("#2F9461", "#1F6B43", "#124A2E")
WOOD = ("#B98A55", "#8A5F36", "#5A3E22")


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------------------------------------- the ball
LATT = [(math.asin(1 - 2 * (i + 0.5) / 420), i * 2.399963229728653) for i in range(420)]


def dimples(c, x, y, r, ry=0.0, rz=0.0, k=1.0, a=1.0):
    """Dimples on the near face of a ball. ry turns it about its vertical axis, rz about the axis towards us (radians);
    k grows them from nothing (0) to full size (1)."""
    if a <= 0 or k <= 0:
        return
    rho = r * 0.088 * k
    cz, sz = math.cos(rz), math.sin(rz)
    step = 2 if r < 45 else 1
    for lat, lon in LATT[::step]:
        cl = math.cos(lat)
        x3, y3, z3 = cl * math.sin(lon + ry), math.sin(lat), cl * math.cos(lon + ry)
        if z3 < 0.12:
            continue
        xr, yr = x3 * cz - y3 * sz, x3 * sz + y3 * cz
        px, py = x + r * 0.985 * xr, y - r * 0.985 * yr
        rr_ = rho * (1.4 if step == 2 else 1.0)
        c.save()
        c.translate(px, py)
        c.rotate(math.degrees(math.atan2(-yr, xr)))
        c.scale(z3 ** 0.8, 1.0)
        c.drawCircle(0, 0, rr_, P("#7F8DA3", 0.5 * a))
        c.restore()
        c.drawCircle(px + rr_ * 0.28, py + rr_ * 0.30, rr_ * 0.55, P("#FFFFFF", 0.55 * a * z3))


def scuffs(c, x, y, r, a):
    """Scratches and nicks on an old ball."""
    rng = random.Random(7)
    c.save()
    pth = skia.Path()
    pth.addCircle(x, y, r * 0.97)
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    for _ in range(18):
        an, d = rng.uniform(0, math.tau), rng.uniform(0.05, 0.8) * r
        px, py = x + math.cos(an) * d, y + math.sin(an) * d
        ln, ang2 = rng.uniform(0.12, 0.3) * r, rng.uniform(0, math.pi)
        c.drawLine(px, py, px + math.cos(ang2) * ln, py + math.sin(ang2) * ln, P("#5F6B7D", 0.75 * a, stroke=max(2.0, r * 0.04)))
    for _ in range(7):
        c.drawCircle(x + rng.uniform(-0.7, 0.7) * r, y + rng.uniform(-0.7, 0.7) * r, max(2.0, r * 0.05), P("#7B8798", 0.7 * a))
    c.restore()


def ball(c, x, y, r, ry=0.0, rz=0.0, dk=1.0, a=1.0, glow=0.0, scuff=0.0):
    """A plain white golf ball. dk 0 = smooth .. 1 = fully dimpled."""
    if a <= 0 or r <= 0:
        return
    if glow > 0:
        add_glow(c, x, y, r * 2.3, "#FFE3A8", glow * a)
    c.drawCircle(x + r * 0.05, y + r * 0.09, r, P("#000000", 0.28 * a, blur=max(2.0, r * 0.12)))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.38, y - r * 0.42, r * 1.6, [BALL[0], BALL[1], BALL[2]], [0.0, 0.55, 1.0], a))
    if dk > 0:
        dimples(c, x, y, r, ry, rz, dk, a)
    if scuff > 0:
        scuffs(c, x, y, r, scuff * a)
    c.drawCircle(x, y, r, P("#FFFFFF", 0.22 * a, stroke=max(1.5, r * 0.02)))


def flight(c, t, t0, x0, gy, xl, apex, dur, r=24, dimp=True, scuff=0.0, a=1.0):
    """A ball leaving x0 at t0 and landing on the ground line gy at xl. Returns (x, y, u) with u >= 1 once it has landed."""
    u = (t - t0) / dur
    if u < 0:
        x, y = x0, gy - r
    elif u >= 1:
        age = t - t0 - dur
        x, y = xl, gy - r - 16 * abs(math.sin(age * 9)) * math.exp(-age * 4.5)
    else:
        x, y = lerp(x0, xl, u), gy - r - apex * 4 * u * (1 - u)
    if 0 < u < 1:
        for j in range(18):
            uj = max(0.0, u - (j + 1) * 0.024)
            c.drawCircle(lerp(x0, xl, uj), gy - r - apex * 4 * uj * (1 - uj), r * 0.3 * (1 - j / 18), P("#FFFFFF", 0.5 * (1 - j / 18) * a))
    ball(c, x, y, r, ry=t * 6 if 0 < u < 1 else 0.0, dk=1.0 if dimp else 0.0, a=a, scuff=scuff)
    if u >= 1:                                                           # a puff of dust where it landed
        age = t - t0 - dur
        if age < 0.7:
            for j in range(5):
                c.drawCircle(xl + (j - 2) * 14 * (0.5 + age * 2), gy - 8 - 22 * age * (1 + j % 2), (6 + 10 * age) * (1 + j % 2 * 0.3),
                             P("#E8DCC0", 0.5 * (1 - age / 0.7) * a))
    return x, y, u


# ---------------------------------------------------------------------------------------------- the air
def pot_y(x, yi, R_):
    """Height of the streamline that comes in at height yi, at flow position x, round a ball of radius R_ (flow +x)."""
    y = yi + R_
    for _ in range(14):
        d = x * x + y * y
        f = y - R_ * R_ * y / d - yi
        df = 1 - R_ * R_ * (x * x - y * y) / (d * d)
        y -= f / df
    return y


def stream(yi, R_, sep_x, close, x0=-560.0, x1=800.0, n=72):
    """A streamline as (x, y up) points; past sep_x it lets go of the ball and only slowly rejoins the outer flow."""
    ys = pot_y(sep_x, yi, R_) if sep_x is not None else 0.0
    pts = []
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        y = pot_y(x, yi, R_)
        if sep_x is not None and x > sep_x:
            y = ys + (y - ys) * smooth((x - sep_x) / close)
        pts.append((x, y))
    return pts


def swirl(c, x, y, r, rot, col, a, side=1):
    """A little spiral eddy."""
    if a <= 0 or r <= 1:
        return
    pth = skia.Path()
    for j in range(46):
        an = rot + side * j * 0.26
        rad = r * (0.12 + 0.88 * j / 45)
        px, py = x + math.cos(an) * rad, y + math.sin(an) * rad
        pth.moveTo(px, py) if j == 0 else pth.lineTo(px, py)
    c.drawPath(pth, P(col, a, stroke=max(3.0, r * 0.13)))


class GolfBall(EpisodeV2):
    BUILD_NO = 127
    LOOK = 3
    FIRST_SET = "range"
    CLEAR = "#060A18"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "GOLF BALL", "ar_sa": "كورة الجولف"}
    EMPH = {"en": ["SMOOTH", "HALF", "DENTS", "WHY", "SWIRL", "MESSY", "EARLY", "STIR", "TINY", "LONGER", "NOBODY",
                   "SCUFFED", "FARTHER", "BACKSPIN", "WING", "OTHER", "CLING", "SMALL", "TWICE", "300", "500", "PAPER",
                   "FOLLOW", "CABLE", "CONGRATS", "GOLF", "YOURSELF", "SWING", "DIMPLES"],
            "ar_sa": ["ناعمة", "نص", "الحفر", "ليش", "دوامة", "الدوامة", "بدري", "تلخبط", "صغيرة", "أطول", "أحد", "المخدوشة",
                      "أبعد", "تدور", "جناح", "الثاني", "يلصق", "تصغر", "ضعف", "ثلاث", "خمس", "ورقة", "تابعنا", "كابل",
                      "مبروك", "الجولف", "بنفسك", "ضربتك"]}
    KEYS = {"ar_sa": {
        ("hook", "SMOOTH"): "ناعمة", ("hook", "FLY"): "تطير", ("hook", "HALF"): "نص",
        ("break1", "DENTS"): "الحفر", ("break1", "SLOW"): "تبطئها", ("break1", "WHY"): "ليش", ("break1", "HELP"): "تخليها",
        ("fix1", "AIR"): "الهوا", ("fix1", "LETS"): "يترك", ("fix1", "SWIRL"): "دوامة", ("fix1", "PULLS"): "تسحبها",
        ("break2", "LAYER"): "طبقة", ("break2", "TOUCHING"): "تلمس", ("break2", "CALM"): "هادية", ("break2", "WEAK"): "ضعيفة",
        ("break2", "EARLY"): "بدري",
        ("fix2", "STIR"): "تلخبط", ("fix2", "TINY"): "صغيرة", ("fix2", "HOLDS"): "يمسك", ("fix2", "LONGER"): "أطول",
        ("break3", "MAKERS"): "زمان", ("break3", "SMOOTH"): "ناعمة", ("break3", "NOBODY"): "أحد", ("break3", "DENTS"): "الحفر",
        ("fix3", "NOTICED"): "لاحظوا", ("fix3", "SCUFFED"): "المخدوشة", ("fix3", "FARTHER"): "أبعد", ("fix3", "DENTING"): "يحفرون",
        ("break4", "BACKSPIN"): "تدور", ("break4", "LIFTS"): "يرفعها", ("break4", "WING"): "جناح", ("break4", "HALF"): "نص",
        ("fix4", "DIMPLES"): "الحفر", ("fix4", "OTHER"): "الثاني", ("fix4", "CLINGING"): "يلصق", ("fix4", "UP"): "يرفعها",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CABLE"): "كابل",
        ("reveal", "CLING"): "يلصق", ("reveal", "SWIRL"): "الدوامة", ("reveal", "SMALL"): "تصغر", ("reveal", "TWICE"): "ضعف",
        ("stat", "300"): "ثلاث", ("stat", "500"): "خمس", ("stat", "DEEP"): "عمق", ("stat", "PAPER"): "ورقة",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "DIMPLES"): "الحفر", ("tag", "AIR"): "الهوا", ("tag", "SWING"): "ضربتك"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the cable under the sea"),
                   "stat": [("300", "DIMPLES, AT LEAST"), ("500", "DIMPLES, AT MOST"), ("0.25 mm", "DEEP: A FEW SHEETS OF PAPER")],
                   "L": {"smooth": "SMOOTH", "dimpled": "DIMPLED", "half": "ONLY HALF AS FAR", "far": "FULL DISTANCE",
                         "dents": "DENTS SHOULD SLOW IT", "why": "SO WHY DO DIMPLES HELP?",
                         "letgo": "THE AIR LETS GO AT THE BACK", "mess": "MESSY SWIRL", "pull": "PULLS THE BALL BACK",
                         "layer": "A THIN LAYER OF AIR", "weak": "CALM AND WEAK", "early": "LETS GO EARLY",
                         "stir": "DIMPLES STIR IT UP", "tiny": "TINY SWIRLS", "holds": "HOLDS ON LONGER", "small": "SMALL MESS",
                         "nomade": "SMOOTH BALLS ONLY", "nobody": "NOBODY GUESSED DENTS HELP",
                         "old": "OLD, SCUFFED", "new": "NEW, SMOOTH", "farther": "FLEW FARTHER", "denting": "SO MAKERS DENTED THEM",
                         "spin": "BACKSPIN", "lift": "LIFT", "wing": "LIKE A WING", "spinhalf": "SPIN = HALF",
                         "dimphalf": "DIMPLES = HALF", "other": "THE OTHER HALF",
                         "cling": "THE AIR CLINGS", "smallswirl": "SMALL SWIRL", "twice": "ABOUT TWICE AS FAR",
                         "name": "GOLF BALL", "airfixed": "AIR: FIXED", "swing": "YOUR SWING: NOT FIXED"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الكابل تحت البحر"),
                      "stat": [("300", "حفرة على الأقل"), ("500", "حفرة على الأكثر"), ("0.25", "ملم عمق: كم ورقة بس")],
                      "L": {"smooth": "ناعمة", "dimpled": "فيها حفر", "half": "نص المسافة بس", "far": "المسافة كاملة",
                            "dents": "الحفر تبطّئها", "why": "ليش الحفر تساعد؟",
                            "letgo": "الهوا يتركها من ورا", "mess": "دوامة فوضى", "pull": "تسحب الكورة للخلف",
                            "layer": "طبقة هوا رفيعة", "weak": "هادية وضعيفة", "early": "تتركها بدري",
                            "stir": "الحفر تلخبطها", "tiny": "دوامات صغيرة", "holds": "تمسك أطول", "small": "فوضى صغيرة",
                            "nomade": "كور ناعمة بس", "nobody": "ما أحد توقع إن الحفر تفيد",
                            "old": "قديمة ومخدوشة", "new": "جديدة وناعمة", "farther": "تطير أبعد", "denting": "فحفروا الجديدة",
                            "spin": "دوران للخلف", "lift": "رفع", "wing": "مثل جناح", "spinhalf": "الدوران = النص",
                            "dimphalf": "الحفر = النص", "other": "النص الثاني",
                            "cling": "الهوا يلصق", "smallswirl": "دوامة صغيرة", "twice": "حوالي ضعف المسافة",
                            "name": "كورة الجولف", "airfixed": "الهوا: تصلّح", "swing": "ضربتك: ما تصلّحت"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "smooth": ("hook", "SMOOTH", 0.25), "fly": ("hook", "FLY", 0.6), "half": ("hook", "HALF", 0.85),
            "dents": ("break1", "DENTS", 0.1), "slow": ("break1", "SLOW", 0.3), "why": ("break1", "WHY", 0.6),
            "help": ("break1", "HELP", 0.8),
            "air": ("fix1", "AIR", 0.35), "lets": ("fix1", "LETS", 0.5), "swirl": ("fix1", "SWIRL", 0.75),
            "pulls": ("fix1", "PULLS", 0.9),
            "layer": ("break2", "LAYER", 0.2), "touching": ("break2", "TOUCHING", 0.4), "calm": ("break2", "CALM", 0.6),
            "weak": ("break2", "WEAK", 0.72), "early": ("break2", "EARLY", 0.92),
            "stir": ("fix2", "STIR", 0.12), "tiny": ("fix2", "TINY", 0.3), "holds": ("fix2", "HOLDS", 0.6),
            "longer": ("fix2", "LONGER", 0.75),
            "makers": ("break3", "MAKERS", 0.2), "smooth3": ("break3", "SMOOTH", 0.4), "nobody": ("break3", "NOBODY", 0.62),
            "dents3": ("break3", "DENTS", 0.86),
            "noticed": ("fix3", "NOTICED", 0.2), "scuffed": ("fix3", "SCUFFED", 0.35), "farther": ("fix3", "FARTHER", 0.55),
            "denting": ("fix3", "DENTING", 0.8),
            "backspin": ("break4", "BACKSPIN", 0.1), "lifts": ("break4", "LIFTS", 0.3), "wing": ("break4", "WING", 0.55),
            "half4": ("break4", "HALF", 0.88),
            "dimples4": ("fix4", "DIMPLES", 0.1), "other": ("fix4", "OTHER", 0.3), "clinging": ("fix4", "CLINGING", 0.58),
            "up": ("fix4", "UP", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "cable": ("cta", "CABLE", 0.8),
            "cling": ("reveal", "CLING", 0.22), "swirl5": ("reveal", "SWIRL", 0.42), "small": ("reveal", "SMALL", 0.58),
            "twice": ("reveal", "TWICE", 0.85),
            "s1": ("stat", "300", 0.15), "s2": ("stat", "500", 0.4), "deep": ("stat", "DEEP", 0.62), "s3": ("stat", "PAPER", 0.92),
            "cong2": ("closer", "CONGRATS", 0.16),
            "dimples6": ("tag", "DIMPLES", 0.1), "air6": ("tag", "AIR", 0.4), "swing": ("tag", "SWING", 0.9)})
        T["why1"] = max(T["why"], T["slow"] + 0.4)
        T["pulls1"] = max(T["pulls"], T["swirl"] + 0.3)
        T["early1"] = max(T["early"], T["weak"] + 0.3)
        T["longer1"] = max(T["longer"], T["tiny"] + 0.6)
        T["dents31"] = max(T["dents3"], T["nobody"] + 0.3)
        T["denting1"] = max(T["denting"], T["farther"] + 0.6)
        T["half41"] = max(T["half4"], T["wing"] + 0.4)
        T["up1"] = max(T["up"], T["clinging"] + 0.5)
        T["twice1"] = max(T["twice"], T["small"] + 0.4)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.6, T["deep"] + 0.5)
        T["swing1"] = max(T["swing"], T["air6"] + 0.5)
        self.cut(s("break1") - 0.12, "tee", 1)
        self.cut(s("fix1") - 0.12, "wind", -1)
        self.cut(s("break3") - 0.12, "shop", 1)
        self.cut(s("break4") - 0.12, "spin", -1)
        self.cut(s("cta") - 0.12, "tee", 1)
        self.cut(s("reveal") - 0.12, "wind", -1)
        self.cut(s("stat") - 0.12, "paper", 1)
        self.cut(s("closer") - 0.12, "tee", -1)
        self.cut(s("tag") - 0.2, "pond", 1)
        self.spans = [(T["why1"], T["pulls1"]), (T["early1"], T["longer1"]), (T["dents31"], T["denting1"]),
                      (T["half41"], T["up1"])]
        self.shakes = [(T["half"] + 0.3, 0.3, 5), (T["why1"], 0.3, 5), (T["pulls1"], 0.3, 5), (T["early1"], 0.3, 5),
                       (T["longer1"], 0.25, 4), (T["dents31"], 0.3, 5), (T["denting1"], 0.25, 4), (T["half41"], 0.3, 5),
                       (T["up1"], 0.3, 5), (T["twice1"], 0.35, 6), (s("closer") + 0.2, 0.3, 5), (T["swing1"], 0.3, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1430", "#060A18"])

    # ------------------------------------------------------------------ shared backgrounds
    def floor(self, c, top="#0B3B22"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def dusk(self, c, t, gy=1120, sun=(790, 960)):
        vrect(c, 0, 0, W, gy + 140, ["#1A1D4D", "#5B3A7A", "#E0805A", "#F7B26B"], [0.0, 0.5, 0.86, 1.0])
        v2.stars(c, W, 700, t, 0.5)
        add_glow(c, sun[0], sun[1], 480, "#FFC27A", 0.55)
        c.drawCircle(sun[0], sun[1], 72, P("#FFE3A8", 0.95))
        c.save()
        c.translate(W / 2, gy)
        v2.ridge(c, -1200, 1200, 0, 190, "#3A3378", "#B25A72", seed=5, step=120, rough=0.5)
        c.restore()

    def turf(self, c, y0, y1=1250):
        c.drawRect(R(0, y0, W, y1 - y0), lin_paint(0, y0, 0, y1, [GRASS[0], GRASS[1], GRASS[2]], [0.0, 0.5, 1.0]))
        for k in range(14):
            c.drawRect(R(k * 160 - 40, y0, 80, y1 - y0), P("#FFFFFF", 0.04))

    # ------------------------------------------------------------------ set: range (hook)
    def draw_range(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (790, 960), 0.45, 0.25
        gy, x0 = 1120, 170
        self.dusk(c, t, gy)
        self.turf(c, gy)
        for k in range(1, 6):
            c.drawLine(x0 + k * 150, gy + 8, x0 + k * 150, gy + 34, P("#FFFFFF", 0.35, stroke=4))
        c.drawRRect(rr(x0 - 6, gy - 8, 12, 14, 3), P("#F1D9A5"))
        t0 = s("hook") + 0.3
        xs, ys_, us = flight(c, t, t0, x0, gy, 560, 330, 2.0, 34, dimp=False)
        xd, yd, ud = flight(c, t, t0, x0, gy, 960, 560, 3.1, 34, dimp=True)
        self.ui["sb"], self.ui["db"] = (xs, ys_), (xd, yd)
        for xl, u_, col, y_ in ((560, us, WARN, gy + 62), (960, ud, GOOD, gy + 108)):      # rulers once they have landed
            k = prog(t, t0 + (2.0 if y_ < gy + 80 else 3.1), t0 + (2.4 if y_ < gy + 80 else 3.5))
            if k > 0:
                xe = lerp(x0, xl, e_out(k))
                c.drawLine(x0, y_, xe, y_, P(col, 0.9, stroke=7))
                c.drawLine(x0, y_ - 14, x0, y_ + 14, P(col, 0.9, stroke=6))
                c.drawLine(xe, y_ - 14, xe, y_ + 14, P(col, 0.9, stroke=6))
        self.floor(c)

    def ui_range(self, c, t, tw):
        T, s = self.T, self.tl.s
        sx, sy = self.ui.get("sb", (560, 900))
        dx, dy = self.ui.get("db", (900, 800))
        end = s("break1") + 0.1
        self.chip(clamp(sx, 190, 890), sy - 70, "smooth", T["smooth"] - 0.1, end, accent=WARN, size=34)
        self.chip(clamp(dx, 190, 890), dy - 70, "dimpled", T["smooth"] + 0.2, end, accent=GOOD, size=34)
        self.chip(540, 470, "half", T["half"] - 0.1, end, accent=WARN, size=46)
        self.badge("alert", T["half"] + 0.2, end - 0.1, x=920, y=600)

    # ------------------------------------------------------------------ set: tee (break1, cta, closer)
    def draw_tee(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        warm = 1.0 if ph == "closer" else 0.0
        self.post.light, self.post.rays, self.post.dust = (700, 560), (0.55 if warm else 0.35), 0.3
        gy = 1120
        self.dusk(c, t, gy, sun=(760, 900))
        self.turf(c, gy)
        bx, by, br = 540, 790, 245
        z = lerp(0.8, 1.0, e_out(prog(t, s("break1"), s("break1") + 1.0))) if ph == "break1" else 1.0
        c.save()
        c.translate(bx, by + br)
        c.scale(z, z)
        c.translate(-bx, -(by + br))
        peg = skia.Path()
        peg.moveTo(bx - 36, by + br - 8)
        peg.lineTo(bx + 36, by + br - 8)
        peg.lineTo(bx + 11, gy + 6)
        peg.lineTo(bx - 11, gy + 6)
        peg.close()
        c.drawPath(peg, lin_paint(bx - 36, 0, bx + 36, 0, ["#F1D9A5", "#E7C384", "#B88E4F"]))
        contact_shadow(c, bx, gy + 10, 330, 0.4)
        pulse = bump(t, T["dents"], T["dents"] + 0.6) if ph == "break1" else 0.0
        ball(c, bx, by, br, ry=t * 0.28, dk=1.0, glow=0.35 * warm + 0.25 * pulse)
        qk = prog(t, T["why1"] - 0.2, T["why1"] + 0.3) if ph == "break1" else 0.0
        if qk > 0:                                                          # question marks float up round the ball
            for i, (qx, qy) in enumerate(((-330, -120), (340, -60), (-300, 220), (330, 250))):
                text(c, "?", bx + qx, by + qy - 12 * math.sin(t * 3 + i), 120 + 20 * (i % 2), "#FDE047", "Poppins-Black",
                     a=qk * (0.7 + 0.3 * math.sin(t * 4 + i)))
        c.restore()
        self.floor(c)

    def ui_tee(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 440, "dents", T["dents"] - 0.1, T["why1"] - 0.2, accent=WARN, size=44)
            self.chip(540, 440, "why", T["why1"] - 0.2, s("fix1") - 0.12, accent=DIMP, size=44)
            self.badge("alert", T["why1"], s("fix1") - 0.2, x=920, y=600)
        elif ph == "closer":
            self.chip(540, 470, "name", s("closer") + 0.2, self.duration + 1, accent=LAYER, size=56)

    # ------------------------------------------------------------------ set: wind (fix1, break2, fix2, reveal)
    def draw_flow(self, c, t, cx, cy, R_, th, dk, thick=1.0, wake_a=1.0, lines=True, layer=0.0, curls=0.0):
        """Air flowing right to left past a ball. th: where, in degrees from the front of the ball, the thin layer of air lets go."""
        thr = math.radians(th)
        xs = -R_ * math.cos(thr)
        k = clamp((th - 80.0) / 34.0)
        close = R_ * lerp(3.4, 1.3, k)
        ys = pot_y(xs, 0.12 * R_, R_)
        # the messy region behind the ball
        if wake_a > 0:
            up, dn = [], []
            for j in range(31):
                x = xs + close * j / 30
                yy = pot_y(x, 0.12 * R_, R_)
                if x > xs:
                    yy = ys + (yy - ys) * smooth((x - xs) / close)
                up.append((cx - x, cy - yy))
                dn.append((cx - x, cy + yy))
            pth = skia.Path()
            pth.moveTo(*up[0])
            for p_ in up[1:]:
                pth.lineTo(*p_)
            for p_ in dn[::-1]:
                pth.lineTo(*p_)
            pth.close()
            c.drawPath(pth, P(WAKE, 0.20 * wake_a))
            for i in range(6):
                u = (t * 0.28 + i / 6) % 1.0
                side = 1 if i % 2 == 0 else -1
                ex = xs + 0.3 * R_ + u * (close - 0.4 * R_)
                ey = side * 0.5 * R_ * lerp(1.0, 0.5, k) * (1 - 0.3 * u)
                er = (0.2 + 0.14 * math.sin(math.pi * u)) * R_ * lerp(1.0, 0.55, k)
                swirl(c, cx - ex, cy - ey, er, t * 6 * side, WAKE, 0.9 * math.sin(math.pi * u) * wake_a, side)
        if lines:
            for i, yi in enumerate((0.12, 0.42, 0.85, 1.4, 2.1)):
                sep = xs if yi < 0.5 else None
                for sg in (1, -1):
                    pts = stream(yi * R_, R_, sep, close)
                    pth = skia.Path()
                    for j, (x, y) in enumerate(pts):
                        pth.moveTo(cx - x, cy - sg * y) if j == 0 else pth.lineTo(cx - x, cy - sg * y)
                    p_ = P(AIR if yi >= 0.5 else mix(AIR, WAKE, 0.35 * (1 - k)), 0.75, stroke=(5.0 - i * 0.5) * thick)
                    p_.setPathEffect(skia.DashPathEffect.Make([40 * thick, 26 * thick], (-t * 190) % 66))
                    c.drawPath(pth, p_)
        ball(c, cx, cy, R_, dk=dk)
        # the thin layer touching the ball
        if layer > 0 or curls > 0:
            for sg in (1, -1):
                arc = skia.Path()
                for j in range(40):
                    an = math.radians(6 + (th - 6) * j / 39)
                    px, py = cx - (-R_ * 1.05 * math.cos(an)), cy - sg * R_ * 1.05 * math.sin(an)
                    arc.moveTo(px, py) if j == 0 else arc.lineTo(px, py)
                if layer > 0:
                    c.drawPath(arc, P(LAYER, 0.9 * layer, stroke=R_ * 0.075))
                    for j in range(5):                                       # little arrows riding the layer
                        an = math.radians(6 + (th - 6) * ((t * 0.6 + j / 5) % 1.0))
                        px, py = cx + R_ * 1.05 * math.cos(an), cy - sg * R_ * 1.05 * math.sin(an)
                        c.drawCircle(px, py, R_ * 0.05, P("#FFFFFF", 0.9 * layer))
                    ex, ey = cx - (-R_ * 1.05 * math.cos(thr)), cy - sg * R_ * 1.05 * math.sin(thr)
                    tx, ty = -math.sin(thr), -sg * math.cos(thr)
                    for j in range(6):                                       # past that point it lets go and drifts off
                        d0, d1 = R_ * 0.4 * j, R_ * 0.4 * (j + 0.6)
                        c.drawLine(ex + tx * d0, ey + ty * d0, ex + tx * d1, ey + ty * d1,
                                   P(LAYER, 0.8 * layer * (1 - j / 6), stroke=R_ * 0.05))
                if curls > 0:
                    for j in range(13):
                        an = math.radians(14 + (th - 14) * j / 12)
                        px, py = cx + R_ * 1.07 * math.cos(an), cy - sg * R_ * 1.07 * math.sin(an)
                        r2 = R_ * 0.07
                        c.drawArc(R(px - r2, py - r2, 2 * r2, 2 * r2), math.degrees(t * 9 + j), 280, False,
                                  P(DIMP, 0.95 * curls, stroke=R_ * 0.026))

    def draw_wind(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 240), 0.3, 0.15
        vrect(c, 0, 0, W, 1260, ["#06122A", "#0A1E48", "#0E2C63"], [0.0, 0.6, 1.0])
        cx, cy, R_ = 640.0, 700.0, 190.0
        if ph == "reveal":
            self.wind_compare(c, t)
            self.floor(c, "#0E2C63")
            return
        th, dk, layer, curls = 80.0, 0.0, 0.0, 0.0
        if ph == "break2":
            layer = prog(t, T["layer"] - 0.3, T["layer"] + 0.2)
        elif ph == "fix2":
            kk = e_io(prog(t, T["tiny"] - 0.1, T["longer"] + 0.2))
            th = lerp(80.0, 114.0, kk)
            dk = e_out(prog(t, s("fix2"), T["tiny"] + 0.2))
            layer = 1 - prog(t, s("fix2"), T["stir"] + 0.4)
            curls = prog(t, T["stir"] + 0.1, T["stir"] + 0.6)
        zk = 0.0
        if ph == "break2":
            zk = e_io(prog(t, s("break2"), s("break2") + 1.3))
        elif ph == "fix2":
            zk = 1 - e_io(prog(t, T["holds"] - 0.2, T["holds"] + 1.0))
        z = 1.0 + 1.2 * zk
        fx_, fy_ = lerp(cx, cx - 0.3 * R_, zk), lerp(cy, cy - 0.9 * R_, zk)
        sx_, sy_ = lerp(cx, 540.0, zk), lerp(cy, 840.0, zk)
        c.save()
        c.translate(sx_, sy_)
        c.scale(z, z)
        c.translate(-fx_, -fy_)
        self.draw_flow(c, t, cx, cy, R_, th, dk, thick=1.0, wake_a=1.0 if ph != "break2" else 1.0, layer=layer, curls=curls)
        c.restore()
        self.ui["map"] = (sx_, sy_, z, fx_, fy_)
        self.floor(c, "#0E2C63")

    def to_screen_w(self, wx, wy):
        sx_, sy_, z, fx_, fy_ = self.ui.get("map", (640.0, 700.0, 1.0, 640.0, 700.0))
        return sx_ + z * (wx - fx_), sy_ + z * (wy - fy_)

    def wind_compare(self, c, t):
        T, s = self.T, self.tl.s
        R2, cx = 100.0, 720.0
        for row, (cy, th, dk, a0) in enumerate(((520.0, 80.0, 0.0, 0.0), (850.0, 114.0, 1.0, T["cling"] - 0.4))):
            a = prog(t, a0, a0 + 0.4) if row else 1.0
            if a <= 0:
                continue
            c.saveLayerAlpha(None, int(255 * a))
            self.draw_flow(c, t, cx, cy, R2, th, dk, thick=0.6, wake_a=1.0)
            c.restore()
        bk = e_out(prog(t, T["twice1"] - 0.5, T["twice1"] + 0.3))
        if bk > 0:                                                            # distance bars: one, and twice that
            c.drawRRect(rr(150, 1040, 300 * bk, 40, 20), P(WARN, 0.95))
            c.drawRRect(rr(150, 1100, 600 * bk, 40, 20), P(GOOD, 0.95))

    def ui_wind(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 330, "letgo", T["lets"] - 0.3, T["swirl"] - 0.1, accent=AIR, size=40)
            self.chip(540, 330, "mess", T["swirl"] - 0.1, T["pulls1"] - 0.1, accent=WARN, size=44)
            self.chip(540, 330, "pull", T["pulls1"] - 0.1, s("break2") - 0.12, accent=WARN, size=44)
            ax, ay = self.to_screen_w(640 - 250, 700 + 40)
            self.label(ax, ay, 300, 1050, "mess", T["swirl"] - 0.1, s("break2") - 0.12, accent=WARN, size=34)
            k = prog(tw, T["pulls1"] - 0.2, T["pulls1"] + 0.3)
            if k > 0:
                c.drawLine(420, 1180, 420 - 190 * k, 1180, P(WARN, 0.95, stroke=16))
                c.drawLine(420 - 190 * k, 1180, 420 - 190 * k + 44, 1180 - 34, P(WARN, 0.95, stroke=16))
                c.drawLine(420 - 190 * k, 1180, 420 - 190 * k + 44, 1180 + 34, P(WARN, 0.95, stroke=16))
            self.badge("alert", T["pulls1"], s("break2") - 0.2, x=920, y=1000)
        elif ph == "break2":
            self.chip(540, 330, "layer", T["layer"] - 0.1, T["weak"] - 0.1, accent=LAYER, size=44)
            self.chip(540, 330, "weak", T["weak"] - 0.1, T["early1"] - 0.1, accent=LAYER, size=44)
            self.chip(540, 330, "early", T["early1"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["early1"], s("fix2") - 0.2, x=920, y=1000)
        elif ph == "fix2":
            self.chip(540, 330, "stir", T["stir"] - 0.1, T["tiny"] + 0.5, accent=DIMP, size=44)
            self.chip(540, 330, "holds", T["tiny"] + 0.5, T["longer1"], accent=DIMP, size=44)
            self.chip(540, 330, "small", T["longer1"], s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["longer1"] + 0.1, s("break3") - 0.15, x=920, y=1000)
        else:
            self.chip(190, 520, "smooth", T["cling"] - 0.8, s("stat") - 0.1, accent=WARN, size=32)
            self.chip(190, 850, "dimpled", T["cling"] - 0.3, s("stat") - 0.1, accent=GOOD, size=32)
            self.chip(540, 330, "cling", T["cling"] - 0.1, T["small"] - 0.1, accent=DIMP, size=44)
            self.chip(540, 330, "smallswirl", T["small"] - 0.1, T["twice1"] - 0.2, accent=GOOD, size=44)
            self.chip(540, 1190, "twice", T["twice1"] - 0.2, s("stat") - 0.1, accent=GOOD, size=40)

    # ------------------------------------------------------------------ set: shop (break3, fix3)
    def draw_shop(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (300, 260), 0.35, 0.25
        vrect(c, 0, 0, W, 1260, ["#2B1D14", "#4A3220", "#6B4A2F"], [0.0, 0.6, 1.0])
        for k in range(8):
            c.drawLine(0, 190 + k * 140, W, 190 + k * 140, P("#000000", 0.18, stroke=4))
        if ph == "break3":
            c.drawRRect(rr(40, 1030, 1000, 46, 10), lin_paint(0, 1030, 0, 1076, [WOOD[0], WOOD[1]]))
            for i in range(5):                                                # smooth balls on the shelf
                k = e_back(prog(t, s("break3") + 0.1 + i * 0.13, s("break3") + 0.45 + i * 0.13))
                if k > 0:
                    ball(c, 130 + i * 150, 1030 - 64 * k, 64 * k, dk=0.0)
            person(c, 880, 1030, 340, "#B45309", t, pose="shrug", face=-1, hat="cap", skin="#E8B48A", hair="#2B2118")
            bk = e_back(prog(t, T["makers"], T["makers"] + 0.4))
            if bk > 0:                                                        # the maker's thought: a dented ball, crossed out
                for j, (px, py, pr) in enumerate(((790, 770, 12), (740, 740, 18), (690, 700, 25))):
                    c.drawCircle(px, py, pr * bk, P("#CBD5E1", 0.95))
                cx_, cy_ = 480, 560
                for ox, oy, rr_ in ((-130, 20, 90), (-50, -60, 110), (60, -70, 110), (140, -5, 95), (110, 70, 80), (-40, 80, 90)):
                    c.drawCircle(cx_ + ox, cy_ + oy, rr_ * bk + 6, P("#F8FAFC", 0.95))
                    c.drawCircle(cx_ + ox, cy_ + oy, rr_ * bk, P("#475569", 0.98))
                ball(c, cx_, cy_, 78 * bk, dk=bk, ry=0.4)
                xk = prog(t, T["nobody"], T["nobody"] + 0.3)
                if xk > 0:
                    c.drawLine(cx_ - 100, cy_ - 100, cx_ + 100, cy_ + 100, P(WARN, xk, stroke=22))
                    c.drawLine(cx_ + 100, cy_ - 100, cx_ - 100, cy_ + 100, P(WARN, xk, stroke=22))
        else:
            a1 = prog(t, s("fix3"), s("fix3") + 0.3) * (1 - prog(t, T["denting"] - 0.35, T["denting"] - 0.05))
            if a1 > 0:                                                        # old scuffed ball against a new smooth one
                c.save()
                c.translate(0, 0)
                c.drawRRect(rr(60, 300, 960, 770, 30), lin_paint(0, 300, 0, 1070, ["#1B2A52", "#2F4D86", "#E0805A"], a=0.9 * a1))
                gy = 990
                c.drawRRect(rr(60, gy, 960, 80, 30), P(GRASS[1], 0.95 * a1))
                c.drawRect(R(60, gy, 960, 30), P(GRASS[1], 0.95 * a1))
                t0 = T["noticed"] + 0.2
                xo, yo, uo = flight(c, t, t0, 150, gy, 900, 420, 1.7, 40, dimp=False, scuff=1.0, a=a1)
                xn, yn, un = flight(c, t, t0, 150, gy, 560, 250, 1.2, 40, dimp=False, a=a1)
                self.ui["old"], self.ui["new"] = (xo, yo), (xn, yn)
                c.restore()
            a2 = prog(t, T["denting"] - 0.2, T["denting"] + 0.3)
            if a2 > 0:                                                        # a hammer dents a new ball
                t_d = T["denting"] + 0.3
                n_hit = int(clamp((t - t_d) / 0.55 + 0.45, 0, 5))
                c.drawRRect(rr(340, 1030, 400, 130, 14), lin_paint(0, 1030, 0, 1160, [WOOD[0], WOOD[1], WOOD[2]]))
                ball(c, 540, 930, 100, dk=(0.35 + 0.65 * n_hit / 5.0) if n_hit else 0.0, ry=0.3, a=a2)
                u = ((t - t_d) % 0.55) / 0.55 if t >= t_d and n_hit < 5 else 0.0
                phi = 202.0
                if t >= t_d and n_hit < 5:
                    phi = lerp(202.0, 132.0, e_in(u / 0.3)) if u < 0.3 else lerp(132.0, 202.0, e_out((u - 0.3) / 0.7))
                c.save()
                c.translate(880, 640)
                c.rotate(phi)
                c.drawRRect(rr(0, -9, 300, 18, 8), lin_paint(0, 0, 300, 0, ["#B98A55", "#8A5F36"], a=a2))
                c.drawRRect(rr(262, -36, 70, 72, 10), lin_paint(262, -36, 262, 36, ["#CBD5E1", "#64748B", "#334155"], a=a2))
                c.restore()
        self.floor(c, "#2B1D14")

    def ui_shop(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "nomade", T["makers"] - 0.1, T["nobody"] - 0.1, accent=LAYER, size=40)
            self.chip(540, 330, "nobody", T["nobody"] - 0.1, s("fix3") - 0.12, accent=WARN, size=40)
            self.badge("alert", T["dents31"], s("fix3") - 0.2, x=920, y=1000)
        else:
            ox, oy = self.ui.get("old", (900, 600))
            nx, ny = self.ui.get("new", (560, 600))
            if tw < T["denting"] - 0.3:
                self.chip(clamp(ox, 200, 880), oy - 80, "old", T["noticed"] + 0.1, T["denting"] - 0.35, accent=LAYER, size=28)
                self.chip(clamp(nx, 200, 880), ny + 70, "new", T["noticed"] + 0.4, T["denting"] - 0.35, accent=AIR, size=28)
                self.chip(540, 330, "farther", T["farther"] - 0.2, T["denting"] - 0.35, accent=GOOD, size=44)
            self.chip(540, 330, "denting", T["denting"] - 0.1, s("break4") - 0.12, accent=LAYER, size=40)
            self.badge("check", T["denting1"], s("break4") - 0.15, x=920, y=1000)

    # ------------------------------------------------------------------ set: spin (break4, fix4)
    def draw_spin(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.35, 0.2
        vrect(c, 0, 0, W, 1260, ["#050B20", "#0A1740", "#12306A"], [0.0, 0.55, 1.0])
        for i in range(9):                                                    # air streaks: the ball is flying right
            y = 560 + i * 62 + (i * 37 % 40)
            x = W + 300 - ((t * (420 + 55 * (i % 3)) + i * 170) % (W + 600))
            c.drawLine(x, y, x + 150 + 40 * (i % 3), y, P("#FFFFFF", 0.10 + 0.05 * (i % 2), stroke=5))
        bx, by, br = 540, 790, 175
        dk = e_out(prog(t, T["dimples4"] - 0.1, T["dimples4"] + 0.5)) if ph == "fix4" else 0.0
        ball(c, bx, by, br, rz=t * 2.6, dk=dk, glow=0.25 * dk)
        ak = prog(t, T["backspin"] - 0.1, T["backspin"] + 0.4)
        if ak > 0:                                                            # backspin: the top moves backwards
            rad = br + 36
            pth = skia.Path()
            pth.addArc(R(bx - rad, by - rad, 2 * rad, 2 * rad), -20, -140 * ak)
            c.drawPath(pth, P(SPINC, ak, stroke=14))
            an = math.radians(-20 - 140 * ak)
            hx, hy = bx + rad * math.cos(an), by + rad * math.sin(an)
            dx_, dy_ = math.sin(an), -math.cos(an)
            for sg in (1, -1):
                ca, sa = math.cos(math.radians(150)), math.sin(math.radians(150) * sg)
                c.drawLine(hx, hy, hx + 46 * (dx_ * ca - dy_ * sa), hy + 46 * (dx_ * sa + dy_ * ca), P(SPINC, ak, stroke=14))
        lk = prog(t, T["lifts"] - 0.1, T["lifts"] + 0.4)
        if lk > 0:                                                            # lift: an arrow up
            c.drawLine(bx, by - br - 70, bx, by - br - 70 - 150 * lk, P(LIFT, lk, stroke=20))
            c.drawLine(bx, by - br - 70 - 150 * lk, bx - 34, by - br - 70 - 150 * lk + 44, P(LIFT, lk, stroke=20))
            c.drawLine(bx, by - br - 70 - 150 * lk, bx + 34, by - br - 70 - 150 * lk + 44, P(LIFT, lk, stroke=20))
        wk = e_out(prog(t, T["wing"] - 0.2, T["wing"] + 0.4))
        if wk > 0:                                                            # a wing section
            c.save()
            c.translate(820, 640)
            c.rotate(-6)
            c.scale(wk, wk)
            wing = skia.Path()
            wing.moveTo(-130, 0)
            wing.cubicTo(-100, -42, 20, -46, 130, -4)
            wing.cubicTo(60, 6, -60, 16, -130, 0)
            c.drawPath(wing, lin_paint(0, -46, 0, 16, ["#F1F5F9", "#94A3B8"]))
            c.drawLine(0, -70, 0, -150, P(LIFT, 1, stroke=14))
            c.drawLine(0, -150, -24, -120, P(LIFT, 1, stroke=14))
            c.drawLine(0, -150, 24, -120, P(LIFT, 1, stroke=14))
            c.restore()
        # the lift bar: spin fills the first half, dimples the second
        bk = e_out(prog(t, T["half41"] - 0.9, T["half41"]))
        c.drawRRect(rr(160, 1040, 760, 58, 29), P("#0B1220", 0.85))
        if bk > 0:
            c.drawRRect(rr(160, 1040, 380 * bk, 58, 29), P(SPINC, 0.95))
        dkk = e_out(prog(t, T["other"], T["up1"])) if ph == "fix4" else 0.0
        if dkk > 0:
            c.drawRRect(rr(540, 1040, 380 * dkk, 58, 29), P(DIMP, 0.95))
        elif bk > 0.99:
            dashed(c, 548, 1069, 912, 1069, "#FFFFFF", 6, 18, 14, -t * 30, 0.5)
            text(c, "?", 730, 1090, 64, "#FFFFFF", "Poppins-Black", a=0.7)
        c.drawLine(540, 1030, 540, 1108, P("#FFFFFF", 0.7, stroke=5))
        self.floor(c, "#12306A")

    def ui_spin(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "spin", T["backspin"] - 0.1, T["wing"] - 0.1, accent=SPINC, size=44)
            self.chip(540, 330, "wing", T["wing"] - 0.1, T["half41"] - 0.1, accent=LIFT, size=44)
            self.chip(350, 1160, "spinhalf", T["half41"] - 0.4, s("fix4") - 0.12, accent=SPINC, size=30)
            self.badge("alert", T["half41"], s("fix4") - 0.2, x=920, y=900)
        else:
            self.chip(540, 330, "other", T["dimples4"] - 0.1, T["up1"] - 0.1, accent=DIMP, size=44)
            self.chip(350, 1160, "spinhalf", s("fix4"), s("cta") - 0.12, accent=SPINC, size=30)
            self.chip(730, 1160, "dimphalf", T["other"], s("cta") - 0.12, accent=DIMP, size=30)
            self.badge("check", T["up1"], s("cta") - 0.15, x=920, y=900)

    # ------------------------------------------------------------------ set: paper (stat)
    def draw_paper(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.35, 0.2
        vrect(c, 0, 0, W, 1260, ["#07122B", "#0B1B40", "#10285A"], [0.0, 0.6, 1.0])
        bx, by, br = 320, 920, 215
        ball(c, bx, by, br, ry=t * 0.4, dk=1.0, glow=0.25)
        mk = e_out(prog(t, T["deep"] - 0.4, T["deep"] + 0.3))
        if mk > 0:
            wx, wy, wr = 790, 920, 190 * mk
            dashed(c, bx + br * 0.8, by - br * 0.3, wx - 150, wy - 60, "#FFFFFF", 4, 14, 12, -t * 40, 0.5 * mk)
            c.drawCircle(wx, wy, wr, P("#0E1B3D"))
            c.save()
            pth = skia.Path()
            pth.addCircle(wx, wy, wr - 4)
            c.clipPath(pth, skia.ClipOp.kIntersect, True)
            ys = wy + 10
            body = skia.Path()
            body.moveTo(wx - 200, ys + 30)
            body.quadTo(wx - 150, ys + 8, wx - 95, ys + 2)
            body.quadTo(wx - 32, ys + 92, wx + 30, ys + 2)
            body.quadTo(wx + 120, ys + 8, wx + 200, ys + 30)
            body.lineTo(wx + 200, wy + 260)
            body.lineTo(wx - 200, wy + 260)
            body.close()
            c.drawPath(body, lin_paint(0, ys, 0, wy + 260, [BALL[0], BALL[1], BALL[2]]))
            c.drawLine(wx - 140, ys + 2, wx + 40, ys + 2, P("#FDE047", 0.9, stroke=3))
            c.drawLine(wx - 32 - 62, ys + 2, wx - 32 - 62, ys + 90, P("#FDE047", 0.0, stroke=3))
            c.drawLine(wx - 100, ys + 2, wx - 100, ys + 90, P("#FDE047", mk, stroke=5))      # depth bracket
            c.drawLine(wx - 114, ys + 90, wx - 86, ys + 90, P("#FDE047", mk, stroke=5))
            c.drawLine(wx - 114, ys + 2, wx - 86, ys + 2, P("#FDE047", mk, stroke=5))
            c.restore()
            pk = e_out(prog(t, T["deep"] + 0.1, T["s3"]))
            for j in range(3):                                                # three sheets, as thick as the dent is deep
                yy = ys + 2 - 30 * (j + 1) * pk
                c.drawRRect(rr(wx + 70, yy, 120, 28 * pk, 4), lin_paint(0, yy, 0, yy + 28, ["#FFFFFF", "#DDE3EC"]))
                c.drawRRect(rr(wx + 70, yy, 120, 28 * pk, 4), P("#94A3B8", 0.9 * pk, stroke=2))
            c.drawCircle(wx, wy, wr, P("#FFFFFF", 0.95 * mk, stroke=8))
        self.floor(c, "#10285A")

    # ------------------------------------------------------------------ set: pond (tag)
    def draw_pond(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (780, 900), 0.4, 0.2
        gy = 1130
        self.dusk(c, t, gy, sun=(780, 900))
        self.turf(c, gy)
        pond = skia.Path()
        pond.addOval(R(450, gy + 6, 560, 150))
        c.drawPath(pond, lin_paint(0, gy + 6, 0, gy + 156, ["#3B82F6", "#1E3A8A"]))
        c.drawPath(pond, P("#BFDBFE", 0.5, stroke=4))
        th = T["swing"] - 0.85                                               # the hit
        gx = 230
        hx, hy = gx + 22, gy - 150
        ang = 60.0
        if t >= th - 0.9:
            if t < th - 0.25:
                ang = lerp(60.0, 250.0, e_io(prog(t, th - 0.9, th - 0.25)))
            elif t < th:
                ang = lerp(250.0, 60.0, e_in(prog(t, th - 0.25, th)))
            else:
                ang = lerp(60.0, -80.0, e_out(prog(t, th, th + 0.4)))
        landed = t >= T["swing"]
        person(c, gx, gy + 6, 380, "#2563EB", t, pose="shrug" if landed else "stand", face=1, hat="cap", skin="#E8B48A",
               hair="#2B2118")
        c.save()
        c.translate(hx, hy)
        c.rotate(ang)
        c.drawLine(0, 0, 175, 0, P("#CBD5E1", 1, stroke=7))
        c.drawRRect(rr(165, -6, 34, 20, 6), P("#475569"))
        c.restore()
        bx0, bx1 = hx + 175 * math.cos(math.radians(60)), 640
        u = (t - th) / 0.85
        if u < 0:
            ball(c, bx0, gy - 8 + 0, 15, dk=1.0)
        elif u < 1:
            bxx = lerp(bx0, bx1, u)
            byy = lerp(gy - 8, gy + 60, u) - 150 * 4 * u * (1 - u)
            ball(c, bxx, byy, 15, ry=t * 8, dk=1.0)
        splash(c, bx1, gy + 70, t, T["swing"], dur=0.9, n=26, speed=520, seed=8)
        if landed:
            for k in range(3):
                uu = ((t - T["swing"]) * 0.8 + k / 3) % 1.0
                c.save()
                c.translate(bx1, gy + 80)
                c.scale(1, 0.25)
                c.drawCircle(0, 0, 20 + 110 * uu, P("#FFFFFF", 0.6 * (1 - uu), stroke=4))
                c.restore()
        self.floor(c, "#0B3B22")

    def ui_pond(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 470, "airfixed", T["air6"] - 0.1, T["swing1"] - 0.1, accent=GOOD, size=44)
        self.badge("check", T["air6"] + 0.1, T["swing1"] - 0.1, x=920, y=600)
        self.chip(540, 470, "swing", T["swing1"] - 0.1, self.duration + 1, accent=WARN, size=42)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        t0 = s("hook") + 0.3
        ev = [(t0 - 0.02, sfx.thunk(110), -4), (t0, sfx.whoosh(0.7, True, 111), -10), (t0 + 2.0, sfx.thud(0.3, 112), -8),
              (t0 + 3.1, sfx.thud(0.3, 113), -8), (T["half"], sfx.womp(), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 114), -6), (T["dents"], sfx.tick(), -8), (T["why1"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 115), -6), (T["lets"], sfx.whirr(1.0, 220.0, 330.0, 116), -16),
               (T["pulls1"], sfx.womp(), -8)]
        ev += [(T["layer"], sfx.pop(117), -8), (T["early1"], sfx.buzz(0.3), -12)]
        ev += [(T["stir"], sfx.sparkle(0.8, 10, 118), -12), (T["longer1"], sfx.ding(), -8), (T["longer1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 119), -6)]
        ev += [(s("break3") + 0.1 + i * 0.13, sfx.pop(120 + i), -10) for i in range(5)]
        ev += [(T["nobody"], sfx.buzz(0.3), -12), (T["noticed"] + 0.2, sfx.thunk(125), -5), (T["noticed"] + 0.25, sfx.whoosh(0.5, True, 126), -12)]
        ev += [(T["denting"] + 0.3 + 0.55 * k + 0.17, sfx.clank(520.0, 0.35, 130 + k), -8) for k in range(5)]
        ev += [(T["denting1"], sfx.ding(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 140), -6), (T["backspin"], sfx.whirr(1.4, 180.0, 300.0, 141), -14),
               (T["wing"], sfx.pop(142), -8), (T["half41"], sfx.buzz(0.3), -12)]
        ev += [(T["dimples4"], sfx.sparkle(0.8, 10, 143), -10), (T["other"], sfx.pop(144), -6), (T["up1"], sfx.ding(), -6),
               (T["up1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["cling"], sfx.pop(95), -8), (T["small"], sfx.ding(), -8),
               (T["twice1"], sfx.chime(), -8), (T["twice1"] + 0.1, sfx.sparkle(1.0, 12, 96), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 97), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        th = T["swing"] - 0.85
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 104), -6), (th - 0.25, sfx.whoosh(0.4, True, 105), -12),
               (th, sfx.thunk(106), -4), (T["swing"], sfx.pop(107), -4), (T["swing"] + 0.1, sfx.womp(), -10)]
        return ev


NAME = "golfball"
EPISODE = GolfBall
