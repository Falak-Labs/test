"""Episode 115 - a tower crane, the machine that makes itself taller (it stands on a concrete pad heavier than a hundred
cars, concrete counterweights balance the long arm, a climbing frame's rams push the top up 6 m so a new mast section
slides in, after work the arm is left free to swing with the wind like a weathervane, and when the building is done the
crane takes its own tower apart and smaller and smaller cranes lower the rest; HowStuffWorks, HSE FOD 5-2014).  v2 look.

Sets: site (hook: the crane beside a rising tower at dusk, its top climbing as the camera pulls out from the cab; cta;
stat; closer: the crane lit at night over the finished tower, for the cover), base (break1: the tall crane sways, "who
gets it down?"; fix1: the ground cut open, a concrete slab with bolts, cars counted beside it), balance (break2: a load
runs out to the tip and the crane leans; fix2: concrete blocks drop onto the short arm, a seesaw), climb (break3: the
floors rise past the cab; fix3: the climbing frame's rams push the top up and a new mast piece slides into the gap),
storm (break4: rain and wind, the long arm caught like a sail; fix4: the brake let go, the arm swings round downwind, a
weathervane from above), down (reveal: the crane drops its own mast pieces, a smaller crane on the roof lowers it, then
an even smaller one), tag (EN: the man up top and his lunch box on the ground; AR: mom calls, bring bread).
Everything is drawn in screen space; captions sit at y 1330, so the pictures stay above y 1240.
"""
from v2_base import *  # noqa: F401,F403

YEL = ("#F5B82E", "#D89A1C", "#9A6A10")              # crane yellow: light, mid, dark
CONC = ("#A9A49A", "#8A857C", "#5E5A54")             # concrete
GROUND_Y = 1160
MX = 380                                             # mast centre x
MW = 56                                              # mast width
JL, CJ = 600, 230                                    # long arm and short arm (px)
SEC = 92                                             # one mast section (6 m)
SKIN = ("#E8B48A", "#C68E62", "#A8754E")


def dusk_sky(c, night=0.0):
    day = ["#1E2A55", "#3E4C8A", "#B5677E", "#F4A261"]
    ngt = ["#03060F", "#08102A", "#121C40", "#1C2550"]
    vrect(c, 0, 0, W, GROUND_Y, [mix(a, b, night) for a, b in zip(day, ngt)], [0.0, 0.45, 0.8, 1.0])
    if night > 0:
        v2.stars(c, W, H, 0.0, 0.8 * night, n=160)


def city(c, t, night=0.0, y=GROUND_Y):
    skyline_night(c, -40, W + 40, base_y=y, seed=5, hmin=120, hmax=420,
                  cols=(mix("#3A3F6E", "#161A38", night), mix("#2E345F", "#121633", night), mix("#454A7A", "#1A1E40", night)),
                  lit=0.15 + 0.3 * night, t=t)
    c.drawRect(R(0, y - 120, W, 120), P(mix("#2A2F55", "#0A0D1E", night), 0.55))


def ground(c, night=0.0, y=GROUND_Y):
    c.drawRect(R(0, y, W, 1250 - y), lin_paint(0, y, 0, 1250, [mix("#5B5346", "#2A2620", night), mix("#3B342A", "#16130F", night)]))
    c.drawLine(0, y, W, y, P(mix("#8A7B62", "#463E32", night), 1, stroke=5))
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#14110D", "#07080C"]))


def tower_block(c, x0, x1, top, night=0.0, done=False, y=GROUND_Y, t=0.0):
    """The building the crane builds: concrete floors, columns, windows; formwork on top while it is not done."""
    if top >= y - 4:
        return
    fl = 46
    c.drawRect(R(x0, top, x1 - x0, y - top), lin_paint(x0, 0, x1, 0, [mix(CONC[0], "#3A3A44", night), mix(CONC[1], "#2C2C36", night),
                                                                      mix(CONC[2], "#1E1E28", night)]))
    rng = random.Random(4)
    yy = y - fl
    while yy > top + 6:
        c.drawRect(R(x0 - 6, yy, x1 - x0 + 12, 8), P(mix("#C9C3B6", "#4A4A58", night)))
        for wx in range(int(x0) + 16, int(x1) - 30, 44):
            lit = night > 0 and rng.random() < 0.55
            col = "#FFD98A" if lit else mix("#4B6B8C", "#1A2438", night)
            c.drawRect(R(wx, yy + 12, 28, 24), P(col, 0.9 if done else 0.75))
        yy -= fl
    if not done:                                     # formwork and rebar on the top floor
        c.drawRect(R(x0, top - 26, x1 - x0, 26), P("#C2410C", 0.9))
        for rx in range(int(x0) + 10, int(x1), 26):
            c.drawLine(rx, top - 26, rx, top - 56, P("#7C6A58", 1, stroke=3))
    else:
        c.drawRect(R(x0 - 8, top - 12, x1 - x0 + 16, 14), P(mix("#D6D0C4", "#5A5A68", night)))


def truss_h(c, x0, x1, y, h, col=YEL, a=1.0, glow=0.0):
    """A horizontal lattice arm from x0 to x1, bottom chord at y, top chord at y - h."""
    lo, hi = min(x0, x1), max(x0, x1)
    if hi - lo < 3:
        return
    c.drawRect(R(lo, y - h, hi - lo, 6), P(col[0], a))
    c.drawRect(R(lo, y - 6, hi - lo, 6), P(col[1], a))
    n = max(1, int((hi - lo) / 38))
    for k in range(n):
        xa, xb = lo + (hi - lo) * k / n, lo + (hi - lo) * (k + 1) / n
        ya, yb = (y - 3, y - h + 3) if k % 2 == 0 else (y - h + 3, y - 3)
        c.drawLine(xa, ya, xb, yb, P(col[1], a, stroke=4))
    if glow > 0:
        add_glow(c, (lo + hi) / 2, y - h / 2, (hi - lo) * 0.45, WARN, 0.5 * glow)


def load_shape(c, x, y, kind, a=1.0):
    if kind == "beam":
        c.drawRect(R(x - 120, y, 240, 30), lin_paint(0, y, 0, y + 30, ["#8B95A5", "#4E5869"], a=a))
        c.drawLine(x, y, x - 90, y - 40, P("#2B2F38", a, stroke=3))
        c.drawLine(x, y, x + 90, y - 40, P("#2B2F38", a, stroke=3))
    elif kind == "crate":
        c.drawRect(R(x - 70, y, 140, 100), lin_paint(0, y, 0, y + 100, ["#C08A4E", "#8A5E30"], a=a))
        c.drawRect(R(x - 70, y, 140, 100), P("#5A3A1C", a, stroke=4))
    elif kind == "piece":
        lattice(c, x, y + SEC, y, w=MW, col=YEL[1])


def crane(c, t, mast_y, slew=0.0, trolley=0.35, load=None, drop=200, lean=0.0, weights=1.0, gap=0.0, frame=0.0,
          piece=None, lit=0.0, a=1.0, x=MX, base_y=GROUND_Y, s=1.0, strain=0.0, cab_glow=0.0):
    """The tower crane in side view. mast_y = top of the steel mast; slew 0: the long arm points right, 1: it has swung
    round to the left (seen side on, its length goes with cos); trolley 0..1 along the arm; load: None | "beam" |
    "crate" | "piece" hanging `drop` px under the arm; lean: degrees about the base; weights 0..1 drops the three
    counterweight blocks in; gap: px the top is pushed up off the mast; frame 0..1 shows the climbing frame; piece:
    (x, y) of a loose mast section; lit 0..1 night lights; s: scale about the base."""
    if a <= 0:
        return
    c.save()
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.translate(x, base_y)
    c.scale(s, s)
    c.rotate(lean)
    c.translate(-x, -base_y)
    c.drawRect(R(x - 60, base_y - 16, 120, 18), P(CONC[2]))
    lattice(c, x, base_y, mast_y, w=MW, col=YEL[1])
    yT = mast_y - gap                                   # the top: slewing unit, cab and arms
    if frame > 0:                                       # the climbing frame and its rams
        fa = clamp(frame * 2)
        c.drawRect(R(x - MW / 2 - 16, yT - 6, MW + 32, mast_y - yT + SEC + 16), P("#E76F1E", 0.85 * fa, stroke=8))
        for sx in (-1, 1):
            rx = x + sx * (MW / 2 + 26)
            c.drawRect(R(rx - 9, mast_y + 6, 18, SEC - 6), P("#64748B", fa))
            c.drawRect(R(rx - 5, yT, 10, mast_y - yT + 10), P("#CBD5E1", fa))
    if piece is not None:
        lattice(c, piece[0], piece[1] + SEC, piece[1], w=MW, col=YEL[0])
    cs = math.cos(clamp(slew) * math.pi)
    jy = yT - 34                                        # bottom chord of both arms
    # apex and ties
    ax, ay = x, yT - 150
    c.drawLine(x - 20, jy - 30, ax, ay, P(YEL[1], 1, stroke=6))
    c.drawLine(x + 20, jy - 30, ax, ay, P(YEL[1], 1, stroke=6))
    c.drawLine(ax, ay, x + cs * JL * 0.62, jy - 30, P("#3A3F4A", 1, stroke=3))
    c.drawLine(ax, ay, x - cs * CJ * 0.95, jy - 30, P("#3A3F4A", 1, stroke=3))
    truss_h(c, x, x - cs * CJ, jy, 30, glow=0.0)
    truss_h(c, x, x + cs * JL, jy, 30, glow=strain)
    # counterweights on the short arm
    for i in range(3):
        k = e_out(clamp(weights * 3 - i))
        if k <= 0:
            continue
        bx = x - cs * (CJ - 40 - i * 44)
        by = jy - 4 - (1 - k) * 260
        c.drawRect(R(bx - 20, by, 40, 74), lin_paint(bx - 20, 0, bx + 20, 0, [CONC[0], CONC[1]], a=k))
        c.drawRect(R(bx - 20, by, 40, 74), P(CONC[2], k, stroke=3))
    # slewing unit and cab
    c.drawRect(R(x - 44, yT - 34, 88, 34), P("#3A3F4A"))
    c.drawRRect(rr(x + 18, yT - 92, 64, 58, 8), lin_paint(0, yT - 92, 0, yT - 34, ["#E9EEF5", "#B8C2D0"]))
    c.drawRRect(rr(x + 26, yT - 84, 48, 30, 5), P(mix("#5B8DBF", "#FFD98A", cab_glow)))
    if cab_glow > 0:
        add_glow(c, x + 50, yT - 70, 60, "#FFD98A", 0.6 * cab_glow)
    # trolley, hook and load
    tx = x + cs * (80 + clamp(trolley) * (JL - 120))
    c.drawRect(R(tx - 16, jy - 4, 32, 14), P("#3A3F4A"))
    if load is not None or drop > 0:
        c.drawLine(tx - 5, jy + 10, tx - 5, jy + drop, P("#1F2937", 1, stroke=2))
        c.drawLine(tx + 5, jy + 10, tx + 5, jy + drop, P("#1F2937", 1, stroke=2))
        c.drawRect(R(tx - 10, jy + drop - 4, 20, 14), P("#F59E0B"))
        if load:
            load_shape(c, tx, jy + drop + 10, load)
    if lit > 0:
        beacon(c, ax, ay - 6, t, r=8)
        beacon(c, x + cs * JL, jy - 20, t, r=7, ph=0.4)
        beacon(c, x - cs * CJ, jy - 20, t, r=6, ph=0.7)
        add_glow(c, x, jy, 260, "#FFD98A", 0.10 * lit)
    if a < 1:
        c.restore()
    c.restore()


def car_icon(c, x, y, s, col, a=1.0):
    c.drawRRect(rr(x - 26 * s, y - 20 * s, 52 * s, 16 * s, 6 * s), P(col, a))
    c.drawRRect(rr(x - 14 * s, y - 32 * s, 28 * s, 14 * s, 5 * s), P(col, a))
    for dx in (-15, 15):
        c.drawCircle(x + dx * s, y - 4 * s, 6 * s, P("#111827", a))


def rain(c, t, a=1.0, wind=-0.35):
    rng = random.Random(3)
    for _ in range(140):
        x0 = rng.uniform(-200, W + 200)
        sp = rng.uniform(900, 1400)
        y = (rng.uniform(0, 1300) + t * sp) % 1300 - 40
        x = x0 + wind * (y + 40) + t * 0.0
        c.drawLine(x, y, x + wind * 40, y + 40, P("#9FB4D8", 0.35 * a, stroke=2))


def wind_arrows(c, t, a=1.0, ys=(380, 560, 760, 960), d=-1):
    for i, y in enumerate(ys):
        u = (t * 0.8 + i * 0.27) % 1.0
        x = W + 120 - u * (W + 300) if d < 0 else -120 + u * (W + 300)
        k = a * math.sin(u * math.pi)
        c.drawLine(x, y, x - d * 160, y, P("#E0F2FE", 0.8 * k, stroke=7))
        c.drawLine(x, y, x - d * 26, y - 18, P("#E0F2FE", 0.8 * k, stroke=7))
        c.drawLine(x, y, x - d * 26, y + 18, P("#E0F2FE", 0.8 * k, stroke=7))


def seesaw(c, x, y, tilt, a=1.0):
    """A small seesaw: tilt in degrees (positive: the right end down)."""
    if a <= 0:
        return
    c.drawPath(_tri(x, y, 34), P("#94A3B8", a))
    c.save()
    c.translate(x, y - 40)
    c.rotate(tilt)
    c.drawRRect(rr(-150, -8, 300, 16, 6), P("#F59E0B", a))
    c.drawRect(R(-150, -60, 50, 52), P(CONC[1], a))                  # the concrete blocks
    c.drawRect(R(110, -40, 30, 32), P("#60A5FA", a))                  # the load
    c.restore()


def _tri(x, y, h):
    p = skia.Path()
    p.moveTo(x, y - h - 6)
    p.lineTo(x - h * 0.8, y)
    p.lineTo(x + h * 0.8, y)
    p.close()
    return p


def phone_icon(c, x, y, t, a=1.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(math.sin(t * 40) * 8)
    c.drawRRect(rr(-30, -54, 60, 108, 12), P("#111827", a))
    c.drawRRect(rr(-24, -44, 48, 80, 6), P("#22C55E", a))
    c.restore()
    for k in range(3):
        rr_ = 60 + k * 26 + (t * 60) % 26
        c.drawArc(R(x - rr_, y - rr_, 2 * rr_, 2 * rr_), -60, 40, False, P("#86EFAC", a * 0.8, stroke=5))
        c.drawArc(R(x - rr_, y - rr_, 2 * rr_, 2 * rr_), 200, 40, False, P("#86EFAC", a * 0.8, stroke=5))


class TowerCrane(EpisodeV2):
    BUILD_NO = 115
    FIRST_SET = "site"
    CLEAR = "#07080C"
    STAT_Y = 1010
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "TOWER CRANE", "ar_sa": "رافعة برجية"}
    EMPH = {"en": ["CRANE", "SKYSCRAPER", "TALLER", "TIP", "DOWN", "CONCRETE", "HUNDRED", "CARS", "LOAD", "LONG", "LEANS",
                   "BLOCKS", "SHORT", "SEESAW", "RISING", "PAST", "CLIMBS", "RAMS", "SIX", "NEW", "STORMS", "SAIL", "SPINS",
                   "FREE", "WEATHERVANE", "FOLLOW", "EARTHQUAKE", "LONGER", "APART", "SMALLER", "EIGHTY", "EIGHTEEN",
                   "CONGRATS", "YOURSELF", "SKY", "LUNCH"],
            "ar_sa": ["الرافعة", "ناطحة", "تطوّل", "تطيح", "ينزّلها", "خرسانة", "مية", "سيارة", "حمل", "الطويل", "وتميل",
                      "بلوكات", "القصير", "الميزان", "العمارة", "تعدّي", "فتتسلق", "مكابس", "ستة", "جديدة", "العاصفة",
                      "الشراع", "تدور", "دوارة", "متابعة", "زلزال", "تفكك", "أصغر", "ثمانين", "ثمنطعش", "مبروك", "بيدك",
                      "للسما", "خبز"]}
    KEYS = {"ar_sa": {
        ("hook", "CRANE"): "الرافعة", ("hook", "SKYSCRAPER"): "ناطحة", ("hook", "TALLER"): "تطوّل",
        ("break1", "TIP"): "تطيح", ("break1", "DONE"): "خلص", ("break1", "DOWN"): "ينزّلها",
        ("fix1", "CONCRETE"): "خرسانة", ("fix1", "HUNDRED"): "مية", ("fix1", "CARS"): "سيارة",
        ("break2", "LOAD"): "حمل", ("break2", "ARM"): "الذراع", ("break2", "LEANS"): "وتميل",
        ("fix2", "BLOCKS"): "بلوكات", ("fix2", "SHORT"): "القصير", ("fix2", "SEESAW"): "الميزان",
        ("break3", "RISING"): "تطلع", ("break3", "PAST"): "تعدّي",
        ("fix3", "CLIMBS"): "فتتسلق", ("fix3", "RAMS"): "مكابس", ("fix3", "SIX"): "ستة", ("fix3", "NEW"): "جديدة",
        ("break4", "STORMS"): "العاصفة", ("break4", "SAIL"): "الشراع",
        ("fix4", "SPINS"): "تدور", ("fix4", "WEATHERVANE"): "دوارة",
        ("cta", "FOLLOW"): "متابعة", ("cta", "EARTHQUAKE"): "زلزال",
        ("reveal", "ANSWER"): "الجواب", ("reveal", "APART"): "تفكك", ("reveal", "SMALLER"): "أصغر",
        ("reveal", "THEN"): "ووحدة",
        ("stat", "SIX"): "ستة", ("stat", "EIGHTY"): "ثمانين", ("stat", "EIGHTEEN"): "ثمنطعش",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "LIFTS"): "ترفع", ("tag", "GUY"): "أمك", ("tag", "LUNCH"): "خبز"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the quake bridge"),
                   "stat": [("6 M", "EACH CLIMB"), ("80 M", "STANDING ALONE"), ("18 T", "ONE LIFT")],
                   "L": {"taller": "IT MAKES ITSELF TALLER", "tip": "IT COULD TIP OVER!", "down": "WHO GETS IT DOWN?",
                         "slab": "A CONCRETE SLAB", "cars": "HEAVIER THAN 100 CARS", "leans": "IT LEANS!",
                         "blocks": "BLOCKS ON THE SHORT ARM", "seesaw": "LIKE A SEESAW", "past": "THE BUILDING PASSED IT!",
                         "climb": "IT CLIMBS: +6 M", "piece": "A NEW TOWER PIECE", "sail": "THE ARM CATCHES THE WIND",
                         "free": "LET IT SPIN FREE", "vane": "LIKE A WEATHERVANE", "apart": "IT TAKES ITSELF APART",
                         "smaller": "A SMALLER CRANE LOWERS IT", "smallest": "...THEN A SMALLER ONE",
                         "name": "THE TOWER CRANE", "lunch": "HIS LUNCH...", "sky": "LIFTS STEEL TO THE SKY"}},
            "ar_sa": {"follow": ("تابعني", "الجاي: جسر طوّله زلزال"),
                      "stat": [("6", "متر كل طلعة"), ("80", "متر لحالها"), ("18", "طن بالمرة")],
                      "L": {"taller": "تطوّل نفسها بنفسها", "tip": "ممكن تطيح!", "down": "مين ينزّلها؟",
                            "slab": "قاعدة خرسانة", "cars": "أثقل من مية سيارة", "leans": "تميل!",
                            "blocks": "بلوكات على الذراع القصير", "seesaw": "مثل الميزان", "past": "العمارة عدّتها!",
                            "climb": "تتسلق ستة متر", "piece": "قطعة برج جديدة", "sail": "الذراع يمسك الهوا",
                            "free": "خلّوها تدور", "vane": "مثل دوارة الريح", "apart": "تفكك نفسها بنفسها",
                            "smaller": "رافعة أصغر تنزّلها", "smallest": "...ووحدة أصغر بعد",
                            "name": "الرافعة البرجية", "lunch": "انزل جيب خبز!", "sky": "ترفع الحديد للسما"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "crane": ("hook", "CRANE", 0.2), "sky": ("hook", "SKYSCRAPER", 0.45), "taller": ("hook", "TALLER", 0.8),
            "tip": ("break1", "TIP", 0.3), "done": ("break1", "DONE", 0.6), "down": ("break1", "DOWN", 0.9),
            "concrete": ("fix1", "CONCRETE", 0.3), "hundred": ("fix1", "HUNDRED", 0.7), "cars": ("fix1", "CARS", 0.9),
            "load": ("break2", "LOAD", 0.25), "arm": ("break2", "ARM", 0.55), "leans": ("break2", "LEANS", 0.9),
            "blocks": ("fix2", "BLOCKS", 0.2), "short": ("fix2", "SHORT", 0.45), "seesaw": ("fix2", "SEESAW", 0.9),
            "rising": ("break3", "RISING", 0.35), "past": ("break3", "PAST", 0.8),
            "climbs": ("fix3", "CLIMBS", 0.1), "rams": ("fix3", "RAMS", 0.3), "six": ("fix3", "SIX", 0.5),
            "new": ("fix3", "NEW", 0.8),
            "storms": ("break4", "STORMS", 0.3), "sail": ("break4", "SAIL", 0.9),
            "spins": ("fix4", "SPINS", 0.4), "vane": ("fix4", "WEATHERVANE", 0.8),
            "follow": ("cta", "FOLLOW", 0.1), "quake": ("cta", "EARTHQUAKE", 0.75),
            "answer": ("reveal", "ANSWER", 0.05), "apart": ("reveal", "APART", 0.25), "smaller": ("reveal", "SMALLER", 0.5),
            "then": ("reveal", "THEN", 0.75),
            "s1": ("stat", "SIX", 0.05), "s2": ("stat", "EIGHTY", 0.35), "s3": ("stat", "EIGHTEEN", 0.7),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_lifts": ("tag", "LIFTS", 0.1), "t_guy": ("tag", "GUY", 0.55), "t_lunch": ("tag", "LUNCH", 0.9)})
        T["tip1"] = max(T["tip"], s("break1") + 0.3)
        T["slab1"] = max(T["cars"], T["concrete"] + 0.5)
        T["lean1"] = max(T["leans"], T["load"] + 0.5)
        T["bal1"] = max(T["seesaw"], T["blocks"] + 0.6)
        T["past1"] = max(T["past"], T["rising"] + 0.4)
        T["new1"] = max(T["new"], T["rams"] + 0.6)
        T["sail1"] = max(T["sail"], T["storms"] + 0.4)
        T["vane1"] = max(T["vane"], T["spins"] + 0.4)
        self.cut(s("break1") - 0.12, "base", 1)
        self.cut(s("break2") - 0.12, "balance", -1)
        self.cut(s("break3") - 0.12, "climb", 1)
        self.cut(s("break4") - 0.12, "storm", -1)
        self.cut(s("cta") - 0.12, "site", 1)
        self.cut(s("reveal") - 0.12, "down", -1)
        self.cut(s("stat") - 0.12, "site", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["tip1"], T["slab1"]), (T["lean1"], T["bal1"]), (T["past1"], T["new1"]), (T["sail1"], T["vane1"])]
        self.shakes = [(T["taller"], 0.3, 4), (T["tip1"], 0.4, 7), (T["slab1"], 0.3, 5), (T["lean1"], 0.4, 7),
                       (T["bal1"], 0.25, 4), (T["past1"], 0.3, 5), (T["new1"], 0.3, 5), (T["sail1"], 0.5, 8),
                       (T["apart"], 0.3, 5), (s("closer") + 0.2, 0.35, 6), (T["t_lunch"], 0.3, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1020", "#1A2238"])

    # ------------------------------------------------------------------ set: site (hook, cta, stat, closer)
    def draw_site(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "hook":
            k = e_io(prog(t, 0.2, T["taller"] + 0.2))
            climb = e_io(prog(t, T["sky"], T["taller"] + 0.4))
            mast_y = 560 - SEC * climb
            top = lerp(740, 620, prog(t, 0.0, T["taller"] + 0.4))
            z = lerp(2.4, 1.0, k)
            fx, fy = lerp(MX + 40, 540, k), lerp(mast_y - 90, 720, k)
            c.save()
            c.translate(540, 720)
            c.scale(z, z)
            c.translate(-fx, -fy)
            dusk_sky(c, 0.0)
            city(c, t)
            tower_block(c, 560, 900, top)
            ground(c)
            crane(c, t, mast_y, trolley=0.55, load="beam", drop=max(60, top - (mast_y - 34) - 90))
            c.restore()
            c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#14110D", "#07080C"]))
        elif ph == "closer":
            dusk_sky(c, 1.0)
            city(c, t, night=1.0)
            tower_block(c, 560, 900, 680, night=1.0, done=True)
            ground(c, night=1.0)
            crane(c, t, 610, trolley=0.2, load=None, drop=120, lit=1.0, cab_glow=1.0)
            add_glow(c, MX, 560, 300, "#FFD98A", 0.12)
        else:
            night = 0.0 if ph == "cta" else 0.35
            dusk_sky(c, night)
            city(c, t, night=night)
            tower_block(c, 560, 900, 560 if ph == "cta" else 480, night=night, done=(ph == "stat"))
            ground(c, night=night)
            crane(c, t, 470, trolley=0.4 + 0.1 * math.sin(t * 0.6), load="crate" if ph == "cta" else None,
                  drop=260, lit=night, cab_glow=night)

    def ui_site(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 300, "taller", T["taller"] - 0.3, s("break1") + 0.1, accent=HILITE, size=54)
        elif ph == "closer":
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=56)

    # ------------------------------------------------------------------ set: base (break1, fix1)
    def draw_base(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "break1":
            dusk_sky(c, 0.2)
            city(c, t, 0.2)
            ground(c, 0.2)
            k = prog(t, s("break1"), T["tip1"] + 0.3)
            sway = math.sin(t * 2.6) * 5.5 * k * (1 - 0.4 * prog(t, T["down"] - 0.2, T["down"] + 0.4))
            crane(c, t, 380, trolley=0.3, drop=160, lean=sway, strain=0.5 * k)
            q = prog(t, T["down"] - 0.3, T["down"] + 0.2)
            if q > 0:
                text(c, "?", MX + 330, 640, 220 * e_back(q), HILITE, "Poppins-Black", a=q)
        else:
            dusk_sky(c, 0.2)
            city(c, t, 0.2, y=980)
            gy = 980
            c.drawRect(R(0, gy, W, 1250 - gy), lin_paint(0, gy, 0, 1250, ["#6B5A44", "#3B2F22"]))
            for k in range(5):
                c.drawLine(0, gy + 40 + k * 46, W, gy + 44 + k * 46, P("#2E241A", 0.5, stroke=3))
            c.drawLine(0, gy, W, gy, P("#8A7B62", 1, stroke=5))
            sk = e_out(prog(t, T["concrete"] - 0.3, T["concrete"] + 0.4))
            c.drawRect(R(MX - 190, gy + 6, 380, 130 * sk), lin_paint(0, gy, 0, gy + 140, [CONC[0], CONC[2]]))
            c.drawRect(R(MX - 190, gy + 6, 380, 130 * sk), P("#E5E7EB", 0.5 * sk, stroke=4))
            for bx in (-60, -20, 20, 60):
                c.drawLine(MX + bx, gy - 10, MX + bx, gy + 100 * sk, P("#D1D5DB", sk, stroke=6))
            add_glow(c, MX, gy + 70, 230, HILITE, 0.18 * sk)
            crane(c, t, 430, trolley=0.3, drop=140, base_y=gy)
            n = int(20 * prog(t, T["hundred"] - 0.4, T["cars"] + 0.3))
            for i in range(n):
                col = ["#EF4444", "#3B82F6", "#22C55E", "#F59E0B", "#A855F7"][i % 5]
                car_icon(c, 640 + (i % 5) * 80, 1060 + (i // 5) * 46, 1.2, col)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#14110D", "#07080C"]))

    def ui_base(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 300, "tip", T["tip"] - 0.2, T["done"] - 0.1, accent=WARN, size=58)
            self.chip(540, 300, "down", T["done"] - 0.1, s("fix1") - 0.1, accent=HILITE, size=56)
            self.badge("alert", T["tip1"], s("fix1") - 0.2, x=160, y=470)
            self.red(T["tip1"], 1.4)
        else:
            self.chip(540, 300, "slab", T["concrete"] - 0.2, T["hundred"] - 0.3, accent="#CBD5E1", size=56)
            self.chip(540, 300, "cars", T["hundred"] - 0.3, s("break2") - 0.15, accent=GOOD, size=52)
            self.badge("check", T["slab1"], s("break2") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: balance (break2, fix2)
    def draw_balance(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        dusk_sky(c, 0.1)
        city(c, t, 0.1)
        ground(c, 0.1)
        if ph == "break2":
            tr = e_io(prog(t, T["load"] - 0.2, T["arm"] + 0.4))
            lean = 6.0 * e_out(prog(t, T["arm"], T["lean1"] + 0.3)) + math.sin(t * 7) * 0.6 * prog(t, T["lean1"], T["lean1"] + 0.3)
            crane(c, t, 430, trolley=0.1 + 0.9 * tr, load="beam", drop=260, lean=lean, weights=0.0,
                  strain=prog(t, T["lean1"] - 0.3, T["lean1"]))
        else:
            w = prog(t, T["blocks"] - 0.3, T["short"] + 0.3)
            lean = 6.0 * (1 - e_out(prog(t, T["short"], T["bal1"])))
            crane(c, t, 430, trolley=1.0, load="beam", drop=260, lean=lean, weights=w)
            sa = prog(t, T["seesaw"] - 0.5, T["seesaw"])
            if sa > 0:
                c.drawRRect(rr(600, 820, 400, 260, 26), P("#0B1220", 0.85 * sa))
                seesaw(c, 800, 1040, 9 * (1 - e_out(prog(t, T["seesaw"] - 0.2, T["bal1"] + 0.4))), sa)

    def ui_balance(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 300, "leans", T["arm"] - 0.1, s("fix2") - 0.15, accent=WARN, size=64)
            self.badge("alert", T["lean1"], s("fix2") - 0.2, x=160, y=470)
            self.red(T["lean1"], 1.4)
        else:
            self.chip(540, 300, "blocks", T["blocks"] - 0.2, T["seesaw"] - 0.3, accent="#CBD5E1", size=50)
            self.chip(540, 300, "seesaw", T["seesaw"] - 0.3, s("break3") - 0.15, accent=GOOD, size=58)
            self.badge("check", T["bal1"], s("break3") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: climb (break3, fix3)
    def draw_climb(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        dusk_sky(c, 0.3)
        city(c, t, 0.3)
        if ph == "break3":
            top = lerp(820, 470, e_io(prog(t, s("break3"), T["past1"] + 0.2)))
            tower_block(c, 520, 880, top, night=0.3)
            ground(c, 0.3)
            crane(c, t, 560, trolley=0.6, load="crate", drop=max(40, top - 646))
            if top < 540:
                add_glow(c, 700, top, 200, WARN, 0.4 * prog(t, T["past1"] - 0.2, T["past1"] + 0.2))
        else:
            tower_block(c, 520, 880, 470, night=0.3)
            ground(c, 0.3)
            up = e_io(prog(t, T["rams"] - 0.2, T["six"] + 0.3))          # the top rises by one section
            slide = e_io(prog(t, T["six"] + 0.2, T["new1"] + 0.3))        # the new piece goes in
            frame = prog(t, s("fix3"), T["climbs"] + 0.4)
            if slide < 1:
                px = lerp(MX + 210, MX, slide)
                piece = (px, 560 - SEC)
            else:
                piece = None
            crane(c, t, 560 if slide < 1 else 560 - SEC, trolley=0.05, load=None, drop=60,
                  gap=SEC * up if slide < 1 else 0.0, frame=frame, piece=piece)
            if up > 0 and slide < 1:
                ry = 560 - SEC * up
                c.drawLine(MX + 140, 560, MX + 140, ry, P(HILITE, up, stroke=5))
                c.drawLine(MX + 124, ry, MX + 156, ry, P(HILITE, up, stroke=5))
                c.drawLine(MX + 124, 560, MX + 156, 560, P(HILITE, up, stroke=5))

    def ui_climb(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 300, "past", T["rising"] - 0.1, s("fix3") - 0.15, accent=WARN, size=54)
            self.badge("alert", T["past1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["past1"], 1.4)
        else:
            self.chip(540, 300, "climb", T["climbs"] - 0.2, T["new"] - 0.3, accent=HILITE, size=60)
            self.chip(540, 300, "piece", T["new"] - 0.3, s("break4") - 0.15, accent=GOOD, size=56)
            self.badge("check", T["new1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: storm (break4, fix4)
    def draw_storm(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        vrect(c, 0, 0, W, GROUND_Y, ["#05070F", "#0E1630", "#1B2547"], [0.0, 0.6, 1.0])
        flash = prog(t, T["storms"] - 0.1, T["storms"]) * (1 - prog(t, T["storms"] + 0.05, T["storms"] + 0.4))
        if flash > 0:
            c.drawRect(R(0, 0, W, GROUND_Y), P("#DCE6FF", 0.35 * flash))
        city(c, t, night=1.0)
        tower_block(c, 600, 920, 520, night=1.0)
        ground(c, night=1.0)
        if ph == "break4":
            k = prog(t, T["storms"] - 0.2, T["sail1"] + 0.3)
            crane(c, t, 440, slew=0.0, trolley=0.5, drop=80, lean=math.sin(t * 9) * 1.6 * k, strain=k, lit=1.0)
            wind_arrows(c, t, a=k, d=-1)
            rain(c, t, 1.0)
        else:
            sw = e_io(prog(t, T["spins"] - 0.3, T["vane1"] + 0.4))
            crane(c, t, 440, slew=sw, trolley=0.5, drop=80, lit=1.0, strain=0.6 * (1 - sw))
            wind_arrows(c, t, a=1.0, d=-1)
            rain(c, t, 1.0)
            va = prog(t, T["vane"] - 0.5, T["vane"])                   # the arm from above, a weathervane
            if va > 0:
                cx, cy = 840, 900
                c.drawCircle(cx, cy, 130, P("#0B1220", 0.85 * va))
                c.drawCircle(cx, cy, 130, P("#7DD3FC", va, stroke=5))
                ang = lerp(90, 180, sw)
                c.save()
                c.translate(cx, cy)
                c.rotate(ang)
                c.drawLine(0, 0, 105, 0, P(YEL[0], va, stroke=14))
                c.drawLine(0, 0, -45, 0, P(CONC[1], va, stroke=18))
                c.restore()
                c.drawCircle(cx, cy, 12, P("#F8FAFC", va))
                for j in range(3):
                    y = cy - 60 + j * 60
                    c.drawLine(cx + 128, y, cx + 70, y, P("#E0F2FE", 0.7 * va, stroke=5))

    def ui_storm(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 300, "sail", T["storms"] - 0.1, s("fix4") - 0.15, accent=WARN, size=50)
            self.badge("alert", T["sail1"], s("fix4") - 0.2, x=160, y=470)
            self.red(T["sail1"], 1.6)
        else:
            self.chip(540, 300, "free", T["spins"] - 0.3, T["vane"] - 0.3, accent="#CBD5E1", size=58)
            self.chip(540, 300, "vane", T["vane"] - 0.3, s("cta") - 0.15, accent=GOOD, size=56)
            self.badge("check", T["vane1"], s("cta") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: down (reveal)
    def draw_down(self, c, t):
        T, s = self.T, self.tl.s
        dusk_sky(c, 0.45)
        city(c, t, 0.45)
        tower_block(c, 470, 880, 610, night=0.45, done=True)
        ground(c, 0.45)
        k1 = e_io(prog(t, T["apart"] - 0.2, T["smaller"] - 0.1))          # the big crane drops its own mast pieces
        big_y = lerp(380, 640, k1)
        crane(c, t, big_y, x=300, trolley=0.1, drop=50, a=1 - prog(t, T["smaller"] + 0.6, T["then"]))
        for j in range(3):                                                 # pieces going down on the side
            u = prog(t, T["apart"] + j * 0.25, T["apart"] + j * 0.25 + 0.9)
            if 0 < u < 1:
                lattice(c, 160, lerp(560, 1150, u) + SEC, lerp(560, 1150, u), w=MW, col=YEL[1])
        k2 = prog(t, T["smaller"] - 0.3, T["smaller"])                    # a smaller crane on the roof
        crane(c, t, 610 - 480, x=700, s=0.5, base_y=610, trolley=0.95, load="piece",
              drop=lerp(80, 1400, e_io(prog(t, T["smaller"], T["then"] + 0.4))),
              a=k2 * (1 - prog(t, T["then"] + 0.6, T["then"] + 1.4)), slew=1.0)
        k3 = prog(t, T["then"] - 0.3, T["then"])                          # ...and an even smaller one
        crane(c, t, 610 - 420, x=760, s=0.28, base_y=610, trolley=0.95, load="crate",
              drop=lerp(60, 1700, e_io(prog(t, T["then"], T["then"] + 1.6))), a=k3, slew=0.0)

    def ui_down(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "apart", T["apart"] - 0.3, T["smaller"] - 0.3, accent=HILITE, size=54)
        self.chip(540, 300, "smaller", T["smaller"] - 0.3, T["then"] - 0.2, accent="#CBD5E1", size=50)
        self.chip(540, 300, "smallest", T["then"] - 0.2, s("stat") - 0.15, accent=GOOD, size=54)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        dusk_sky(c, 0.25)
        city(c, t, 0.25)
        ground(c, 0.25)
        crane(c, t, 520, trolley=0.5, load="beam", drop=lerp(560, 60, e_io(prog(t, s("tag"), T["t_guy"]))), cab_glow=0.6)
        person(c, MX + 50, 520 - 40, 46, "#F97316", t, pose="look", face=-1, hat="hard", skin=SKIN[1])
        if not self.rtl:
            g = prog(t, T["t_lunch"] - 0.3, T["t_lunch"] + 0.1)
            c.drawRRect(rr(700, 1110, 110, 60, 10), P("#2563EB"))                 # the lunch box, left on a bench
            c.drawRRect(rr(735, 1096, 40, 20, 8), P("#1E3A8A", 1, stroke=6))
            c.drawRect(R(640, 1170, 230, 14), P("#7C4A1F"))
            if g > 0:
                add_glow(c, 755, 1140, 120, "#FFE29A", 0.8 * g)
                dashed(c, MX + 60, 560, 755, 1090, HILITE, 4, 18, 12, t * 40, g)
        else:
            phone_icon(c, MX + 230, 430, t, prog(t, T["t_guy"] - 0.3, T["t_guy"]))
            g = prog(t, T["t_lunch"] - 0.3, T["t_lunch"] + 0.1)
            if g > 0:                                                           # a loaf of bread, waiting on the ground
                c.drawRRect(rr(690, 1100, 160, 70, 34), P("#D69E5A", g))
                for j in range(3):
                    c.drawLine(725 + j * 40, 1110, 745 + j * 40, 1160, P("#A86F35", g, stroke=6))
                add_glow(c, 770, 1135, 120, "#FFE29A", 0.6 * g)

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 300, "sky", T["t_lifts"] - 0.2, T["t_guy"] - 0.2, accent=HILITE, size=54)
        self.chip(540, 300, "lunch", T["t_guy"] - 0.2, self.duration + 1, accent=WARN, size=60)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.whoosh(0.6, False, 61), -14), (0.05, sfx.hum(3.0, 70.0), -20), (T["sky"], sfx.clank(380.0, 0.6, 62), -12),
              (T["taller"], sfx.hiss(0.6, 63), -10), (T["taller"] + 0.3, sfx.ding(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["tip1"], sfx.creak(1.0, 65), -8),
               (T["tip1"] + 0.3, sfx.alarm(3, 820.0), -14), (T["down"], sfx.tick(), -6)]
        ev += [(T["concrete"], sfx.thud(0.5, 66), -6), (T["slab1"], sfx.ding(), -8), (T["slab1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["load"], sfx.whirr(1.2, 150.0, 230.0, 67), -14), (T["lean1"], sfx.creak(1.0, 68), -6),
               (T["lean1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["blocks"], sfx.thunk(69), -6), (T["blocks"] + 0.35, sfx.thunk(70), -6), (T["short"], sfx.thunk(71), -6),
               (T["bal1"], sfx.ding(), -8), (T["bal1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["rising"], sfx.clank(500.0, 0.5, 72), -12), (T["past1"], sfx.alarm(3, 820.0), -12)]
        ev += [(T["rams"], sfx.hiss(1.0, 73), -8), (T["six"], sfx.clank(420.0, 0.6, 74), -10), (T["new1"], sfx.lock_click(75), -4),
               (T["new1"] + 0.15, sfx.ding(), -8), (T["new1"] + 0.3, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 76), -6), (T["storms"], rumble(2.4, 77), -6),
               (T["sail1"], sfx.creak(1.0, 78), -6), (T["sail1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["spins"], sfx.whoosh(1.0, True, 79), -10), (T["vane1"], sfx.ding(), -8), (T["vane1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["apart"], sfx.clank(400.0, 0.5, 95), -8),
               (T["smaller"], sfx.whirr(1.0, 180.0, 260.0, 96), -14), (T["then"], sfx.pop(97), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_lifts"], sfx.whirr(1.0, 150.0, 230.0, 105), -14)]
        if self.rtl:
            ev += [(T["t_guy"], sfx.ring(1.3), -10), (T["t_lunch"], sfx.womp(), -8)]
        else:
            ev += [(T["t_lunch"], sfx.womp(), -8)]
        return ev


NAME = "towercrane"
EPISODE = TowerCrane
