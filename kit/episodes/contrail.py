"""Episode 141 - why a plane leaves a white line in the sky, the contrail (burning jet fuel makes water, which leaves the
engine as hot invisible vapor; up high the air is about minus 40, so the vapor freezes onto specks of soot and the line is a
thin cloud of ice; dry air turns the ice back into vapor and the line fades fast, humid air keeps it for hours; long lines
spread into thin clouds; in trials pilots flew about 300 m higher or lower and far fewer lines formed; at 10 km the air is that
wet only 5 to 10 percent of the time - FAA and Met Office pages, see LINEUP 141).  v2 look, look-3 finish.  Cartoon jets in a
daytime sky, no airline, no real people.

Sets: sky (every picture of the plane and its line: hook, break1 two planes, break2 the invisible vapor, break3 a line that
vanishes, break4 + fix4 the wet layer and the climb, cta, reveal dry | humid zones, closer for the cover, tag at golden hour),
engine (fix1: a cut-away jet engine, fuel in, water out), ice (fix2: cold, vapor freezes onto soot, a thin cloud of ice),
air (fix3: dry air vs humid air; stat: 100 squares, 5 to 10 of them wet).
"""
from v2_base import *  # noqa: F401,F403


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------------------------------------- the plane and its line
def jet(c, x, y, s=1.0, ang=0.0, a=1.0, hot=0.0):
    """A twin-engine jet from the side, nose to the right; (x, y) is the middle of the body; hot = glow at the engine."""
    if a <= 0:
        return
    c.save()
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    farw = skia.Path()
    farw.moveTo(-10, -12)
    farw.lineTo(-70, -64)
    farw.lineTo(-36, -64)
    farw.lineTo(50, -12)
    farw.close()
    c.drawPath(farw, P("#9AA9C2"))
    tail = skia.Path()
    tail.moveTo(-110, -10)
    tail.lineTo(-150, -86)
    tail.lineTo(-96, -86)
    tail.lineTo(-52, -14)
    tail.close()
    c.drawPath(tail, P("#D5DEEB"))
    c.drawRRect(rr(-140, -30, 290, 60, 30), lin_paint(0, -30, 0, 30, ["#FFFFFF", "#E8EEF7", "#C3CEDF"]))
    c.drawRRect(rr(108, -22, 34, 16, 8), P("#0B1220"))
    for k in range(9):
        c.drawCircle(-104 + k * 20, -6, 5.5, P("#7FA6D9"))
    wing = skia.Path()
    wing.moveTo(-30, 8)
    wing.lineTo(-96, 80)
    wing.lineTo(-56, 80)
    wing.lineTo(44, 8)
    wing.close()
    c.drawPath(wing, P("#A5B3C9"))
    c.drawRRect(rr(-52, 36, 100, 38, 19), lin_paint(0, 36, 0, 74, ["#E8EEF7", "#9FAEC6", "#6F7E99"]))
    c.drawRRect(rr(38, 42, 12, 26, 6), P("#2B3447"))
    c.drawRRect(rr(-56, 44, 10, 22, 5), P("#59627A"))
    if hot > 0:
        add_glow(c, -58, 55, 36, "#FF9A3C", 0.8 * hot)
    if a < 1:
        c.restore()
    c.restore()


def exhaust(x, y, s, ang=0.0):
    """Where the engine's exhaust leaves the jet drawn by jet(): screen position."""
    r = math.radians(ang)
    lx, ly = -62 * s, 55 * s
    return x + lx * math.cos(r) - ly * math.sin(r), y + lx * math.sin(r) + ly * math.cos(r)


def trail(c, t, te0, pos, persist, spacing=9.0, r0=7.0, spread=1.0, dry=(0.4, 1.5), a0=0.95, vanish=None, emit=None,
          step=0.06, wind=(-5.0, -2.5)):
    """A condensation trail: soft white puffs left where the exhaust was.  pos(te) -> (x, y) at emission time te;
    persist(te): 0 = dry air (a puff fades in about a second), 1 = humid air (it stays and spreads)."""
    items = []
    n = int(max(0.0, t - te0) / step)
    for i in range(n + 1):
        te = te0 + i * step
        age = t - te
        if age < 0:
            continue
        pr = persist(te)
        a = a0 * (1 - (1 - pr) * prog(age, dry[0], dry[1]))
        if emit is not None:
            a *= emit(te)
        if vanish is not None:
            a *= 1 - prog(t, vanish, vanish + 1.4)
        if a < 0.03:
            continue
        x, y = pos(te)
        ag = min(age, 9.0)
        r = r0 + ag * (2.8 + 7.0 * pr * spread)
        items.append((x + wind[0] * age, y + wind[1] * age, r, a, age))
    for x, y, r, a, age in items:                                              # the shaded underside
        o = 0.5 * a
        k = max(1.0, 1.3 * r / spacing)
        pa = 1 - (1 - o) ** (1 / k)
        yy = y + r * 0.34
        c.drawCircle(x, yy, r, rad_paint(x, yy, r, [("#6F95CF", pa), ("#6F95CF", pa * 0.8), ("#6F95CF", 0.0)], [0.0, 0.55, 1.0]))
    for x, y, r, a, age in items:                                              # the white body
        o = a * lerp(0.97, 0.6, clamp(age / 6.0))
        k = max(1.0, 1.3 * r / spacing)
        pa = 1 - (1 - o) ** (1 / k)
        c.drawCircle(x, y, r, rad_paint(x, y, r, [("#FFFFFF", pa), ("#FFFFFF", pa * 0.92), ("#FFFFFF", 0.0)], [0.0, 0.6, 1.0]))


def vapor_ghost(c, t, te0, pos, k, drift=150.0):
    """Hot vapor you cannot see: a few very faint dots and a wavy shimmer (k = how visible, 0..1)."""
    if k <= 0:
        return
    n = int(max(0.0, t - te0) / 0.07)
    for i in range(n + 1):
        te = te0 + i * 0.07
        age = t - te
        if age < 0:
            continue
        x0, y0 = pos(te)
        x = x0 - drift * age
        y = y0 + 10 * math.sin(age * 5 + te * 3) - 9 * age
        a = 0.30 * k * (1 - prog(age, 0.9, 2.6))
        if a > 0.01:
            c.drawCircle(x, y, 5 + 5 * age, P("#E3F1FF", a))
    x0, y0 = pos(t)
    for j in range(3):
        path = skia.Path()
        for q in range(0, 21):
            xx = x0 - 20 - q * 14
            yy = y0 + (j - 1) * 20 + 6 * math.sin(q * 0.8 - t * 9 + j)
            path.moveTo(xx, yy) if q == 0 else path.lineTo(xx, yy)
        c.drawPath(path, P("#FFFFFF", 0.16 * k, stroke=3))


def sky_bg(c, t, warm=0.0):
    top = mix("#17479E", "#2A3F8F", warm)
    mid = mix("#3F8FE0", "#9C86C8", warm)
    low = mix("#BDE3FA", "#FFC48A", warm)
    vrect(c, -500, -800, 2100, 3300, [top, top, mid, low, low], [0.0, 0.2424, 0.4545, 0.6242, 1.0])
    sx, sy = lerp(180, 800, warm), lerp(470, 1000, warm)                     # low enough to stay clear of the cover's top shade
    add_glow(c, sx, sy, lerp(520, 640, warm), mix("#FFF6D0", "#FFB066", warm), 0.35 + 0.25 * warm)
    c.drawCircle(sx, sy, lerp(54, 80, warm), P(mix("#FFFFFF", "#FFE2A8", warm), 1.0))
    add_glow(c, sx, sy, lerp(110, 150, warm), mix("#FFFFFF", "#FFD9A0", warm), 1.0)
    add_glow(c, sx, sy, lerp(70, 100, warm), "#FFFFFF", 0.9)
    for k in range(3):                                                         # low clouds far below the plane
        x = (k * 640 - t * 9) % 1900 - 380
        v2.cloud(c, x, 1235 + (k % 2) * 40, 1.05, body="#EEF5FD", rim="#FFFFFF", a=0.8, seed=k + 3)


def wet_band(c, t, y0, y1, a=1.0):
    """A layer of humid air: a soft blue band with tiny droplets drifting in it."""
    if a <= 0:
        return
    vrect(c, -300, y0 - 70, 1700, (y1 - y0) + 140,
          [("#9CCBFF", 0.0), ("#7FB6F8", 0.62), ("#7FB6F8", 0.62), ("#9CCBFF", 0.0)], [0.0, 0.22, 0.78, 1.0], a=a)
    for yy in (y0, y1):                                                        # the edges of the wet layer, dashed
        pd = P("#FFFFFF", 0.55 * a, stroke=4)
        pd.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        c.drawLine(-300, yy, 1400, yy, pd)
    for k in range(60):
        x = (k * 97.3 + t * (14 + (k % 5) * 3)) % 1500 - 200
        y = y0 + 12 + (k * 61.7) % max(10.0, y1 - y0 - 24) + 4 * math.sin(t * 1.5 + k)
        c.drawCircle(x, y, 3.5 + (k % 3) * 1.6, P("#FFFFFF", 0.8 * a))


def crystal(c, x, y, r, a=1.0, rot=0.0, col="#FFFFFF"):
    """One ice crystal: a six-sided star."""
    if a <= 0 or r < 1.5:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    p = skia.Path()
    for k in range(6):
        an = math.radians(60 * k)
        px, py = math.cos(an) * r, math.sin(an) * r
        p.moveTo(px, py) if k == 0 else p.lineTo(px, py)
    p.close()
    c.drawPath(p, P("#BFE6FF", 0.30 * a))
    c.drawPath(p, P(col, 0.95 * a, stroke=max(1.5, r * 0.06)))
    for k in range(3):
        an = math.radians(60 * k)
        c.drawLine(-math.cos(an) * r, -math.sin(an) * r, math.cos(an) * r, math.sin(an) * r, P(col, 0.8 * a, stroke=max(1.2, r * 0.04)))
    c.restore()


def soot(c, x, y, r, a=1.0):
    for dx, dy, q in ((0, 0, 1.0), (-0.6, 0.2, 0.62), (0.55, -0.25, 0.6), (0.1, 0.62, 0.5), (-0.2, -0.6, 0.5)):
        c.drawCircle(x + dx * r, y + dy * r, q * r, P("#252A36", a))
    c.drawCircle(x - 0.3 * r, y - 0.35 * r, 0.26 * r, P("#5A6275", 0.7 * a))


def thermometer(c, x, y, s, k, a=1.0):
    """A big cold thermometer; k = how full (1 = hot, 0 = freezing)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-30, -300, 60, 520, 30), P("#FFFFFF", 0.20 * a))
    c.drawRRect(rr(-30, -300, 60, 520, 30), P("#FFFFFF", 0.7 * a, stroke=5))
    h = 440 * clamp(k)
    c.drawRRect(rr(-15, 190 - h, 30, h + 30, 15), P("#38BDF8", a))
    c.drawCircle(0, 220, 56, P("#38BDF8", a))
    c.drawCircle(0, 220, 56, P("#FFFFFF", 0.7 * a, stroke=5))
    c.drawCircle(-16, 204, 12, P("#FFFFFF", 0.6 * a))
    for i in range(9):
        c.drawLine(38, 190 - i * 56, 62 - (i % 2) * 14, 190 - i * 56, P("#FFFFFF", 0.7 * a, stroke=4))
    c.restore()


def nacelle_path(x0, x1, cy, h):
    p = skia.Path()
    p.moveTo(x0 + 40, cy - h / 2 + 10)
    p.cubicTo(x0 + 300, cy - h / 2 - 14, x1 - 260, cy - h / 2 - 8, x1, cy - h * 0.30)
    p.lineTo(x1, cy + h * 0.30)
    p.cubicTo(x1 - 260, cy + h / 2 + 8, x0 + 300, cy + h / 2 + 14, x0 + 40, cy + h / 2 - 10)
    p.cubicTo(x0 - 6, cy + h / 2 - 40, x0 - 6, cy - h / 2 + 40, x0 + 40, cy - h / 2 + 10)
    p.close()
    return p


class Contrail(EpisodeV2):
    BUILD_NO = 141
    LOOK = 3
    FIRST_SET = "sky"
    CLEAR = "#0B1F55"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "CONTRAIL", "ar_sa": "خط الطيارة"}
    EMPH = {"en": ["WHITE", "CLOUD", "SECONDS", "HOURS", "DECIDES", "WATER", "INVISIBLE", "FREEZING", "SOOT", "ICE", "VANISH",
                   "DRY", "HUMID", "DODGE", "HIGHER", "LOWER", "FEWER", "FOLLOW", "WET", "PERCENT", "CONGRATS", "YOURSELF",
                   "FORECAST"],
            "ar_sa": ["الأبيض", "غيمة", "بسرعة", "ساعات", "يفرق؟", "موية", "تشوفه", "متجمد", "دخان", "جليد", "يختفي؟", "الناشف",
                      "الرطب", "يتفاداها؟", "الارتفاع", "فقلت", "تابعنا،", "الرطوبة", "بالمية", "ومبروك،", "بنفسك", "الطقس"]}
    KEYS = {"ar_sa": {
        ("hook", "WHITE"): "الأبيض", ("hook", "PLANE"): "الطيارة", ("hook", "CLOUD"): "غيمة",
        ("break1", "SOME"): "بعض", ("break1", "FADE"): "تختفي", ("break1", "SECONDS"): "بسرعة", ("break1", "OTHERS"): "وبعضها",
        ("break1", "LAST"): "يبقى", ("break1", "HOURS"): "ساعات", ("break1", "DECIDES"): "يفرق",
        ("fix1", "BURNING"): "يحرق", ("fix1", "FUEL"): "وقود", ("fix1", "WATER"): "موية", ("fix1", "HOT"): "حار",
        ("fix1", "INVISIBLE"): "تشوفه",
        ("break2", "VAPOR"): "البخار", ("break2", "INVISIBLE"): "يبان", ("break2", "WHERE"): "وين", ("break2", "WHITE"): "الأبيض",
        ("fix2", "UP"): "فوق", ("fix2", "FREEZING"): "متجمد", ("fix2", "VAPOR"): "البخار", ("fix2", "FREEZES"): "يتجمد",
        ("fix2", "SPECKS"): "ذرات", ("fix2", "SOOT"): "دخان", ("fix2", "THIN"): "غيمة", ("fix2", "ICE"): "جليد",
        ("break3", "EVERY"): "كل", ("break3", "LAST"): "تبقى", ("break3", "WHY"): "ليش", ("break3", "VANISH"): "يختفي",
        ("fix3", "DRY"): "الناشف", ("fix3", "ICE"): "الجليد", ("fix3", "VAPOR"): "بخار", ("fix3", "FADES"): "يختفي",
        ("fix3", "HUMID"): "والرطب", ("fix3", "STAYS"): "يبقيه", ("fix3", "HOURS"): "ساعات",
        ("break4", "LONG"): "الطويلة", ("break4", "SPREAD"): "تتحول", ("break4", "CLOUDS"): "غيوم", ("break4", "PILOTS"): "الطيار",
        ("break4", "DODGE"): "يتفاداها",
        ("fix4", "PILOTS"): "يتوقعون", ("fix4", "FLEW"): "غيروا", ("fix4", "THREE"): "ثلاث", ("fix4", "METERS"): "متر",
        ("fix4", "FEWER"): "قلت",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "STETHOSCOPE"): "سماعة",
        ("reveal", "WET"): "الرطوبة", ("reveal", "DECIDES"): "تقرر", ("reveal", "DRY"): "الناشف", ("reveal", "ERASES"): "يمسح",
        ("reveal", "HUMID"): "والرطب", ("reveal", "KEEPS"): "يخليه",
        ("stat", "TEN"): "بعشره", ("stat", "FIVE"): "خمسه", ("stat", "TEN3"): "لعشره",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "STAYS"): "يبقى", ("tag", "AFTERNOON"): "العصر", ("tag", "WEATHER"): "نشرة", ("tag", "FORECAST"): "الطقس"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a stethoscope"),
                   "stat": [("10 KM", "CRUISE HEIGHT"), ("5%", "OF THE TIME"), ("10%", "OF THE TIME")],
                   "L": {"cloud": "A CLOUD THE PLANE MAKES", "fade": "FADES IN SECONDS", "last": "LASTS FOR HOURS",
                         "decides": "WHAT DECIDES IT?", "secs": "SECONDS", "hrs": "HOURS", "fuell": "JET FUEL",
                         "waterl": "WATER", "vaporl": "INVISIBLE VAPOR", "burn": "BURNING FUEL MAKES WATER",
                         "hotv": "HOT, INVISIBLE VAPOR", "invis": "VAPOR IS INVISIBLE",
                         "whitewhere": "WHERE DOES THE WHITE COME FROM?", "cold": "FAR BELOW FREEZING",
                         "freeze": "VAPOR FREEZES ONTO SOOT", "sootl": "SOOT SPECK", "iceband": "A THIN CLOUD OF ICE",
                         "every": "EVERY LINE WOULD LAST?", "vanishq": "WHY DO SOME VANISH?", "dry": "DRY AIR",
                         "humid": "HUMID AIR", "iceback": "ICE TURNS BACK INTO VAPOR", "humidstay": "HUMID AIR: STAYS FOR HOURS",
                         "spread": "LONG LINES SPREAD INTO CLOUDS", "dodge": "CAN PILOTS DODGE WET AIR?", "wetair": "WET AIR",
                         "climb": "ABOUT 300 M", "fewer": "FAR FEWER LINES", "wetdecides": "WET AIR DECIDES",
                         "dryl": "DRY: ERASED", "humidl": "HUMID: KEPT", "grid": "EACH SQUARE = 1% OF THE TIME",
                         "forecast": "THE PLANE'S WEATHER FORECAST", "afternoon": "A LINE THAT STAYS ALL AFTERNOON",
                         "name": "CONTRAIL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: سماعة الطبيب"),
                      "stat": [("10 KM", "ارتفاع الطيران"), ("5%", "من الوقت"), ("10%", "من الوقت")],
                      "L": {"cloud": "غيمة تصنعها الطيارة", "fade": "تختفي بسرعة", "last": "تبقى ساعات",
                            "decides": "وش اللي يفرق؟", "secs": "ثواني", "hrs": "ساعات", "fuell": "وقود الطيارة",
                            "waterl": "موية", "vaporl": "بخار ما يبان", "burn": "حرق الوقود يطلع موية",
                            "hotv": "بخار حار ما تشوفه", "invis": "البخار ما يبان",
                            "whitewhere": "من وين يجي الأبيض؟", "cold": "الهوا متجمد",
                            "freeze": "البخار يتجمد على الدخان", "sootl": "ذرة دخان", "iceband": "غيمة جليد رقيقة",
                            "every": "كل الخطوط تبقى؟", "vanishq": "ليش بعضها يختفي؟", "dry": "هوا ناشف",
                            "humid": "هوا رطب", "iceback": "الجليد يرجع بخار", "humidstay": "الهوا الرطب: يبقى ساعات",
                            "spread": "الخطوط الطويلة تصير غيوم", "dodge": "الطيار يتفادى الهوا الرطب؟", "wetair": "هوا رطب",
                            "climb": "300 متر", "fewer": "خطوط أقل بكثير", "wetdecides": "الرطوبة هي اللي تقرر",
                            "dryl": "ناشف: يختفي", "humidl": "رطب: يبقى", "grid": "كل مربع = 1% من الوقت",
                            "forecast": "نشرة الطقس من الطيارة", "afternoon": "خط يبقى العصر كله",
                            "name": "خط الطيارة"}}}
    # camera = (x, y, zoom); the picture is centred at screen y 750, so y = focus + 210 / zoom
    CAMS = {"hook": ((540, 960, 1.0), (560, 945, 1.1)), "break1": ((540, 960, 1.0), (540, 960, 1.05)),
            "break2": ((520, 800, 1.35), (500, 792, 1.42)), "break3": ((540, 960, 1.0), (540, 955, 1.06)),
            "band": ((540, 960, 1.0), (540, 960, 1.0)), "cta": ((540, 960, 1.0), (540, 950, 1.05)),
            "reveal": ((540, 960, 1.0), (540, 960, 1.0)), "closer": ((540, 960, 1.0), (560, 950, 1.06)),
            "tag": ((540, 960, 1.0), (520, 960, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "white": ("hook", "WHITE", 0.2), "plane": ("hook", "PLANE", 0.5), "cloud": ("hook", "CLOUD", 0.8),
            "some": ("break1", "SOME", 0.05), "fade": ("break1", "FADE", 0.2), "seconds": ("break1", "SECONDS", 0.38),
            "others": ("break1", "OTHERS", 0.5), "last": ("break1", "LAST", 0.62), "hours": ("break1", "HOURS", 0.75),
            "decides": ("break1", "DECIDES", 0.95),
            "burning": ("fix1", "BURNING", 0.05), "fuel": ("fix1", "FUEL", 0.25), "water": ("fix1", "WATER", 0.45),
            "hot": ("fix1", "HOT", 0.65), "invisible": ("fix1", "INVISIBLE", 0.85),
            "vapor2": ("break2", "VAPOR", 0.15), "invis2": ("break2", "INVISIBLE", 0.35), "where": ("break2", "WHERE", 0.65),
            "white2": ("break2", "WHITE", 0.8),
            "up": ("fix2", "UP", 0.02), "freezing": ("fix2", "FREEZING", 0.2), "vapor3": ("fix2", "VAPOR", 0.35),
            "freezes": ("fix2", "FREEZES", 0.45), "specks": ("fix2", "SPECKS", 0.55), "soot": ("fix2", "SOOT", 0.65),
            "thin": ("fix2", "THIN", 0.83), "ice": ("fix2", "ICE", 0.95),
            "every": ("break3", "EVERY", 0.1), "last3": ("break3", "LAST", 0.3), "why3": ("break3", "WHY", 0.5),
            "vanish": ("break3", "VANISH", 0.75),
            "dry": ("fix3", "DRY", 0.05), "ice4": ("fix3", "ICE", 0.15), "vapor4": ("fix3", "VAPOR", 0.3),
            "fades": ("fix3", "FADES", 0.45), "humid": ("fix3", "HUMID", 0.6), "stays": ("fix3", "STAYS", 0.75),
            "hours3": ("fix3", "HOURS", 0.92),
            "long": ("break4", "LONG", 0.1), "spread": ("break4", "SPREAD", 0.3), "clouds": ("break4", "CLOUDS", 0.5),
            "pilots": ("break4", "PILOTS", 0.7), "dodge": ("break4", "DODGE", 0.9),
            "pilots4": ("fix4", "PILOTS", 0.1), "flew": ("fix4", "FLEW", 0.3), "three": ("fix4", "THREE", 0.45),
            "meters": ("fix4", "METERS", 0.6), "fewer": ("fix4", "FEWER", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "stetho": ("cta", "STETHOSCOPE", 0.85),
            "wet5": ("reveal", "WET", 0.05), "decides5": ("reveal", "DECIDES", 0.2), "dry5": ("reveal", "DRY", 0.35),
            "erases": ("reveal", "ERASES", 0.5), "humid5": ("reveal", "HUMID", 0.65), "keeps": ("reveal", "KEEPS", 0.9),
            "s1": ("stat", "TEN", 0.1), "s2": ("stat", "FIVE", 0.6),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_stays": ("tag", "STAYS", 0.15), "t_after": ("tag", "AFTERNOON", 0.35), "t_wx": ("tag", "WEATHER", 0.75),
            "t_fc": ("tag", "FORECAST", 0.9)})
        T["s3"] = self.w("stat", "TEN", 0.9, 1) if self.lang == "en" else self.w("stat", "TEN3", 0.9)
        T["macro0"] = min(T["vapor3"], T["freezes"]) - 0.3
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["q1"] = max(T["decides"], s("break1") + 0.6)
        T["q2"] = max(T["where"], s("break2") + 0.6)
        T["q3"] = max(T["vanish"], s("break3") + 0.6)
        T["q4"] = max(T["dodge"], s("break4") + 0.6)
        T["f1"] = max(T["invisible"], T["hot"] + 0.7)
        T["f2"] = max(T["ice"], T["thin"] + 0.8)
        T["f3"] = max(T["hours3"], T["stays"] + 0.7)
        T["f4"] = max(T["fewer"], T["meters"] + 0.7)
        self.cut(s("break1") - 0.12, "sky", 1)
        self.cut(s("fix1") - 0.12, "engine", -1)
        self.cut(s("break2") - 0.12, "sky", 1)
        self.cut(s("fix2") - 0.12, "ice", -1)
        self.cut(s("break3") - 0.12, "sky", 1)
        self.cut(s("fix3") - 0.12, "air", -1)
        self.cut(s("break4") - 0.12, "sky", 1)
        self.cut(s("cta") - 0.12, "sky", 1)
        self.cut(s("reveal") - 0.12, "sky", -1)
        self.cut(s("stat") - 0.12, "air", 1)
        self.cut(s("closer") - 0.12, "sky", -1)
        self.cut(s("tag") - 0.2, "sky", 1)
        self.spans = [(T["q1"], T["f1"]), (T["q2"], T["f2"]), (T["q3"], T["f3"]), (T["q4"], T["f4"])]
        self.shakes = [(T["cloud"], 0.3, 5), (T["f1"], 0.3, 5), (T["f2"], 0.3, 5), (T["f3"], 0.3, 5), (T["f4"], 0.3, 5),
                       (T["keeps"], 0.3, 5), (s("closer") + 0.2, 0.35, 6), (T["t_fc"], 0.3, 5)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#17479E", "#081433"])

    def cam_for(self, sc, ph, t):
        c0, c1 = self.CAMS[sc]
        a0 = self.tl.s("break4") if sc == "band" else self.tl.s(ph)
        a1 = self.tl.e("fix4") if sc == "band" else self.tl.e(ph)
        k = e_io(prog(t, a0, a1))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    # ------------------------------------------------------------------ set: sky
    def fly(self, c, t, te0, xf, yf, sz, persist, spread=1.0, vanish=None, emit=None, hot=0.4, ang=0.0, a=1.0, speed=150.0):
        pos = lambda te: exhaust(xf(te), yf(te), sz, ang)                       # noqa: E731
        trail(c, t, te0, pos, persist, spacing=max(4.0, speed * 0.06), r0=11.0 * sz, spread=spread, vanish=vanish, emit=emit)
        jet(c, xf(t), yf(t), sz, ang, a=a, hot=hot)

    def draw_sky(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        sc = "band" if ph in ("break4", "fix4") else ph
        if sc not in self.CAMS:                                                  # a beat of another set: the hook picture
            sc, ph = "hook", "hook"
        s0 = s("break4") if sc == "band" else s(ph)
        warm = e_io(prog(t, s("tag"), s("tag") + 2.5)) if ph == "tag" else 0.0
        self.post.light, self.post.rays, self.post.dust = (lerp(200, 800, warm), lerp(460, 980, warm)), 0.3, 0.2
        self.view(c, self.cam_for(sc, ph, t))
        sky_bg(c, t, warm)
        bob = lambda te: 5 * math.sin(te * 1.7)                                  # noqa: E731
        if sc == "hook":
            xf = lambda te: 150 + 150 * (te - s0)                                # noqa: E731
            yf = lambda te: 640 - 8 * (te - s0) + bob(te)                        # noqa: E731
            self.fly(c, t, s0 - 1.2, xf, yf, 1.15, lambda te: 1.0, speed=150)
        elif sc == "break1":
            xf = lambda te: 40 + 150 * (te - s0)                                 # noqa: E731
            self.fly(c, t, s0 - 0.4, xf, lambda te: 470 + bob(te), 0.8, lambda te: 0.0, speed=150)
            self.fly(c, t, s0 - 0.4, xf, lambda te: 800 + bob(te + 2), 0.8, lambda te: 1.0, speed=150)
            q = prog(t, T["decides"] - 0.1, T["decides"] + 0.35)
            text(c, "?", 470, 700 - 14 * math.sin(t * 4), 210, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=14)
        elif sc == "break2":
            xf = lambda te: 560 + 18 * (te - s0)                                 # noqa: E731
            yf = lambda te: 640 + bob(te)                                        # noqa: E731
            pos = lambda te: exhaust(xf(te), yf(te), 0.9)                        # noqa: E731
            vapor_ghost(c, t, s0 - 2.5, pos, 1.0)
            jet(c, xf(t), yf(t), 0.9, 0.0, hot=0.5)
            q = e_back(prog(t, T["where"] - 0.1, T["where"] + 0.4))
            text(c, "?", 300, 650 - 12 * math.sin(t * 4), 250 * q, HILITE, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=14)
        elif sc == "break3":
            xf = lambda te: 110 + 140 * (te - s0)                                # noqa: E731
            yf = lambda te: 640 + bob(te)                                        # noqa: E731
            persist = lambda te: 1 - smooth(prog(te, T["vanish"] - 0.4, T["vanish"] - 0.1))   # noqa: E731
            self.fly(c, t, s0 - 1.0, xf, yf, 1.0, persist, vanish=T["vanish"], speed=140)
            q = e_back(prog(t, T["why3"] - 0.1, T["why3"] + 0.4))
            text(c, "?", 250, 610 - 12 * math.sin(t * 4), 200 * q, HILITE, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=14)
        elif sc == "band":
            y0, y1 = 560, 850
            wet_band(c, t, y0, y1, e_io(prog(t, s0 - 0.2, s0 + 0.6)))
            xf = lambda te: 90 + 85 * (te - s0)                                  # noqa: E731
            rise = lambda te: e_io(prog(te, T["flew"], T["flew"] + 1.0))         # noqa: E731
            yf = lambda te: 690 - 170 * rise(te) + bob(te)                       # noqa: E731
            emit = lambda te: 1 - prog(te, T["flew"] + 0.4, T["flew"] + 1.1)     # noqa: E731
            self.fly(c, t, s0 - 1.0, xf, yf, 0.9, lambda te: 1.0, spread=1.7, emit=emit, speed=85)
            if ph == "fix4":                                                     # the 300 m ruler
                rx = clamp(xf(T["flew"]) - 150, 420, 900)
                k = prog(t, T["three"] - 0.2, T["three"] + 0.4)
                if k > 0:
                    for col, w_ in (("#0B1F55", 13), ("#FFFFFF", 6)):
                        c.drawLine(rx, 690, rx, 690 - 170 * k, P(col, 0.95, stroke=w_))
                        c.drawLine(rx - 24, 690, rx + 24, 690, P(col, 0.95, stroke=w_))
                        c.drawLine(rx - 24, 690 - 170 * k, rx + 24, 690 - 170 * k, P(col, 0.95, stroke=w_))
                    self.ui["ruler"] = self.to_screen(self.cam_for(sc, ph, t), rx, 600)
        elif sc == "cta":
            xf = lambda te: 150 + 120 * (te - s0)                                # noqa: E731
            self.fly(c, t, s0 - 1.5, xf, lambda te: 620 + bob(te), 1.0, lambda te: 1.0, speed=120)
        elif sc == "reveal":
            split = 500
            vx = lambda te: lerp(60, 1000, prog(te, s0 + 0.1, e("reveal") + 0.3))   # noqa: E731
            c.drawRect(R(-400, 150, split + 400, 1100), P("#FFE7A8", 0.10))
            c.drawRect(R(split, 150, 1000, 1100), P("#3F7FE0", 0.20))
            for k in range(34):
                x = split + 14 + (k * 53.1 + t * (10 + k % 4 * 3)) % 560
                y = 190 + (k * 71.3) % 1000 + 4 * math.sin(t * 1.5 + k)
                c.drawCircle(x, y, 3 + (k % 3) * 1.3, P("#EAF4FF", 0.55))
            for y in range(150, 1250, 40):
                c.drawLine(split, y, split, y + 22, P("#FFFFFF", 0.5, stroke=4))
            persist = lambda te: smooth(prog(vx(te), split - 70, split + 70))    # noqa: E731
            self.fly(c, t, s0 - 0.1, vx, lambda te: 640 + bob(te), 0.95, persist, speed=140)
        elif sc == "closer":
            xf = lambda te: 60 + 90 * (te - (s0 - 7.0))                          # noqa: E731
            self.fly(c, t, s0 - 7.0, xf, lambda te: 600 - 8 * (te - s0) + bob(te), 1.2, lambda te: 1.0, speed=90)
        elif sc == "tag":
            xf = lambda te: 80 + 100 * (te - (s0 - 6.0))                         # noqa: E731
            self.fly(c, t, s0 - 6.0, xf, lambda te: 540 + bob(te), 1.05, lambda te: 1.0, speed=100)
            k = e_back(prog(t, T["t_wx"] - 0.2, T["t_wx"] + 0.4))                # a little weather card
            if k > 0:
                c.save()
                c.translate(300, 900)
                c.scale(k, k)
                v2.glass(c, -150, -105, 300, 210, r=30, a=clamp(k))
                c.drawCircle(-26, -10, 38, P("#FFD43B"))
                for q in range(8):
                    an = math.radians(45 * q + t * 20)
                    c.drawLine(-26 + math.cos(an) * 48, -10 + math.sin(an) * 48, -26 + math.cos(an) * 66, -10 + math.sin(an) * 66,
                               P("#FFD43B", 0.9, stroke=6))
                for dx, dy, r_ in ((20, 10, 40), (70, 6, 32), (-10, 22, 30), (46, 28, 34)):
                    c.drawCircle(dx, dy, r_, P("#F1F5FB"))
                c.drawRRect(rr(-14, 22, 100, 36, 18), P("#F1F5FB"))
                c.restore()
        c.restore()
        c.drawRect(R(0, 1180, W, H - 1180), lin_paint(0, 1180, 0, 1500, [("#081433", 0.0), ("#081433", 1.0)]))

    def ui_sky(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "cloud", T["cloud"] - 0.5, s("break1") + 0.1, accent=HILITE, size=50)
        elif ph == "break1":
            self.chip(540, 330, "fade", T["fade"] - 0.3, T["last"] - 0.3, accent="#94A3B8", size=54)
            self.chip(540, 330, "last", T["last"] - 0.3, T["decides"] - 0.3, accent=GOOD, size=54)
            self.chip(540, 330, "decides", T["decides"] - 0.3, s("fix1") - 0.1, accent=HILITE, size=54)
            self.chip(210, 390, "secs", T["seconds"] - 0.2, s("fix1") - 0.1, accent="#94A3B8", size=30)
            self.chip(210, 940, "hrs", T["hours"] - 0.2, s("fix1") - 0.1, accent=GOOD, size=30)
            self.badge("alert", T["q1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["q1"], 1.0)
        elif ph == "break2":
            self.chip(540, 330, "invis", T["vapor2"] - 0.2, T["where"] - 0.3, accent="#94A3B8", size=54)
            self.chip(540, 330, "whitewhere", T["where"] - 0.3, s("fix2") - 0.1, accent=WARN, size=44)
            self.badge("alert", T["q2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["q2"], 1.0)
        elif ph == "break3":
            self.chip(540, 330, "every", T["every"] - 0.2, T["why3"] - 0.3, accent="#94A3B8", size=52)
            self.chip(540, 330, "vanishq", T["why3"] - 0.3, s("fix3") - 0.1, accent=WARN, size=52)
            self.badge("alert", T["q3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["q3"], 1.0)
        elif ph == "break4":
            self.chip(540, 330, "spread", T["long"] - 0.2, T["pilots"] - 0.3, accent="#94A3B8", size=44)
            self.chip(540, 330, "dodge", T["pilots"] - 0.3, s("fix4") - 0.1, accent=WARN, size=46)
            self.chip(170, 925, "wetair", T["spread"], s("cta") - 0.12, accent="#7DD3FC", size=30)
            self.badge("alert", T["q4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["q4"], 1.0)
        elif ph == "fix4":
            self.chip(540, 330, "fewer", T["meters"] - 0.2, s("cta") - 0.1, accent=GOOD, size=56)
            self.chip(170, 925, "wetair", s("fix4"), s("cta") - 0.12, accent="#7DD3FC", size=30)
            if "ruler" in self.ui:
                rx, ry = self.ui["ruler"]
                self.chip(max(rx - 175, 190), ry, "climb", T["three"] - 0.1, s("cta") - 0.12, accent="#FFFFFF", size=34)
            self.badge("check", T["f4"], s("cta") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "wetdecides", T["wet5"] - 0.1, T["dry5"] - 0.3, accent=HILITE, size=56)
            self.chip(270, 950, "dryl", T["dry5"] - 0.1, s("stat") - 0.1, accent="#FFD43B", size=36)
            self.chip(810, 950, "humidl", T["humid5"] - 0.1, s("stat") - 0.1, accent="#7DD3FC", size=36)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)
        elif ph == "tag":
            self.chip(540, 330, "afternoon", T["t_stays"] - 0.3, T["t_wx"] - 0.3, accent="#FFD43B", size=46)
            self.chip(540, 330, "forecast", T["t_wx"] - 0.3, self.duration + 1, accent=HILITE, size=46)

    # ------------------------------------------------------------------ set: engine (fix1)
    def draw_engine(self, c, t):
        T = self.T
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.25
        vrect(c, 0, 0, W, 1260, ["#0A1434", "#14296A", "#0B1739"])
        for gx in range(0, W, 90):
            c.drawLine(gx, 150, gx, 1250, P("#5B7BC0", 0.07, stroke=2))
        for gy in range(150, 1260, 90):
            c.drawLine(0, gy, W, gy, P("#5B7BC0", 0.07, stroke=2))
        cy = 800
        burn = e_out(prog(t, T["burning"] - 0.1, T["burning"] + 0.5))
        fuel = e_out(prog(t, T["fuel"] - 0.1, T["fuel"] + 0.4))
        wat = prog(t, T["water"] - 0.1, T["water"] + 0.4)
        hot = prog(t, T["hot"] - 0.1, T["hot"] + 0.4)
        ghost = e_io(prog(t, T["invisible"] - 0.1, T["invisible"] + 0.6))
        shell = nacelle_path(50, 790, cy, 260)
        c.drawPath(shell, lin_paint(0, cy - 130, 0, cy + 130, ["#F1F5FB", "#A9B6CB", "#5F6D88"], [0.0, 0.5, 1.0]))
        c.drawPath(shell, P("#2B3550", 0.9, stroke=5))
        c.drawRRect(rr(140, cy - 96, 580, 192, 46), P("#0A1020"))
        for i in range(7):                                                     # the fan at the front
            hh = 40 + 52 * abs(math.sin(t * 16 + i * 0.9))
            c.drawRRect(rr(152 + i * 8, cy - hh, 6, 2 * hh, 3), P("#CBD5E1", 0.85))
        for k in range(5):                                                     # the compressor
            x0 = 232 + k * 36
            hh = 84 - k * 10
            c.drawRRect(rr(x0, cy - hh, 26, 2 * hh, 5), lin_paint(x0, 0, x0 + 26, 0, ["#7C8AA8", "#4A5672"]))
            for j in range(-3, 4):
                c.drawLine(x0 + 3, cy + j * hh / 3.6, x0 + 23, cy + j * hh / 3.6, P("#C4CEDF", 0.5, stroke=2))
        if burn > 0:                                                           # the flame
            c.drawRRect(rr(425, cy - 70, 185, 140, 28),
                        lin_paint(425, 0, 610, 0, [("#7C2D12", 0.9 * burn), ("#F97316", 0.95 * burn), ("#FDE047", 0.9 * burn)]))
            for i in range(6):
                fx_ = 455 + i * 28 + 6 * math.sin(t * 17 + i * 2.1)
                fh = 30 + 24 * (0.5 + 0.5 * math.sin(t * 21 + i * 1.7))
                add_glow(c, fx_, cy + 4 * math.sin(t * 13 + i), fh * 1.5, "#FFB347", 0.5 * burn)
                c.drawOval(R(fx_ - 14, cy - fh * 0.8, 40, fh * 1.6), P("#FFE08A", 0.55 * burn))
        for k in range(2):                                                     # the turbine
            c.drawRRect(rr(632 + k * 34, cy - 54 + k * 10, 24, 108 - k * 20, 5), lin_paint(0, 0, 24, 0, ["#8896B2", "#4A5672"]))
        if fuel > 0:                                                           # the fuel pipe and its drops
            c.drawRRect(rr(512, cy - 250, 22, 164, 8), P("#8A97B0", fuel))
            for i in range(5):
                yy = cy - 86 + ((t * 150 + i * 30) % 130)
                c.drawCircle(523 + 5 * math.sin(i * 3), yy, 7, P("#FFD43B", fuel))
                add_glow(c, 523, yy, 18, "#FFD43B", 0.35 * fuel)
        if wat > 0:                                                            # water leaves with the exhaust
            for i in range(9):
                px = 650 + ((t - T["water"]) * 170 + i * 46) % 440
                py = cy + (i % 3 - 1) * 34 + 14 * math.sin(t * 5 + i)
                vis = wat * (1 - 0.82 * ghost * smooth(prog(px, 780, 860)))
                c.drawCircle(px, py, 9, P("#7DD3FC", 0.95 * vis))
                c.drawCircle(px - 3, py - 3, 3, P("#FFFFFF", 0.8 * vis))
        if hot > 0:                                                            # the heat shimmer behind the nozzle
            for j in range(3):
                path = skia.Path()
                for q in range(0, 19):
                    xx = 800 + q * 16
                    yy = cy + (j - 1) * 50 + 10 * math.sin(q * 0.7 - t * 8 + j)
                    path.moveTo(xx, yy) if q == 0 else path.lineTo(xx, yy)
                c.drawPath(path, P("#FDBA74", 0.34 * hot * (1 - 0.6 * ghost), stroke=5))
        if ghost > 0:                                                          # invisible: a dashed outline only
            pd = P("#E2F1FF", 0.7 * ghost, stroke=4)
            pd.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawRRect(rr(800, cy - 100, 270, 200, 46), pd)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1739", "#05070F"]))

    def ui_engine(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "burn", T["burning"] - 0.2, T["hot"] - 0.3, accent=HILITE, size=48)
        self.chip(540, 330, "hotv", T["hot"] - 0.3, s("break2") - 0.1, accent="#7DD3FC", size=50)
        self.label(523, 600, 250, 520, "fuell", T["fuel"] - 0.1, s("break2") - 0.2, accent="#FFD43B", size=34)
        self.label(730, 800, 760, 1080, "waterl", T["water"] - 0.1, s("break2") - 0.2, accent="#7DD3FC", size=34)
        self.label(950, 800, 840, 560, "vaporl", T["invisible"] - 0.1, s("break2") - 0.2, accent="#E2F1FF", size=34)
        self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: ice (fix2)
    def draw_ice(self, c, t):
        T = self.T
        self.post.light, self.post.rays, self.post.dust = (540, 500), 0.2, 0.2
        cold = e_io(prog(t, T["up"], T["freezing"] + 0.3))
        vrect(c, 0, 0, W, 1260, [mix("#0B1F55", "#071536", cold), mix("#2C6CC4", "#12306F", cold), "#0A1738"], [0.0, 0.6, 1.0])
        for k in range(40):                                                    # snow sparkles
            x = (k * 131 + t * (10 + k % 5 * 4)) % 1160 - 40
            y = (k * 97 + t * (22 + k % 4 * 6)) % 1100 + 150
            c.drawCircle(x, y, 2 + k % 3, P("#FFFFFF", 0.25 + 0.3 * (0.5 + 0.5 * math.sin(t * 3 + k))))
        small = e_io(prog(t, T["macro0"] - 0.1, T["macro0"] + 0.7))
        tx, ty, ts = lerp(190, 120, small), lerp(790, 560, small), lerp(1.0, 0.45, small)
        thermometer(c, tx, ty, ts, lerp(0.85, 0.12, cold))
        text(c, "-40°C", tx + 280 * ts, ty - 120 * ts, 110 * ts, "#7DD3FC", "Poppins-Black", a=cold)
        mp = prog(t, T["macro0"], T["macro0"] + 0.6)
        zoom = e_io(prog(t, T["thin"] - 0.2, T["thin"] + 1.0))
        sc_ = lerp(1.6, 0.30, zoom)
        if mp > 0:
            c.save()
            c.clipRect(R(0, 150, W, 1100))
            c.translate(560, 800)
            c.scale(sc_, sc_)
            arrived = 0.0
            for i in range(14):                                                # vapor dots fly in and stick
                ta = T["macro0"] + 1.2 + i * 0.17
                kk = prog(t, ta - 1.4, ta)
                arrived += e_out(prog(t, ta, ta + 0.25))
                if t < ta:
                    an = i * 2.4 + (1 - kk) * 1.2
                    rad = lerp(470 + (i % 3) * 40, 66 + (i % 4) * 3, e_in(kk))
                    x, y = math.cos(an) * rad, math.sin(an) * rad
                    c.drawCircle(x, y, 9, P("#9DD8FF", 0.95 * mp))
                    c.drawCircle(x, y, 18, P("#9DD8FF", 0.25 * mp))
            rs = 62 + 5.5 * arrived
            crystal(c, 0, 0, rs, a=clamp(arrived / 3.0) * mp, rot=t * 5)
            soot(c, 0, 0, 40, a=mp)
            if zoom > 0:                                                       # many crystals make a thin cloud
                band = prog(t, T["thin"] + 0.3, T["thin"] + 1.6)
                c.drawRRect(rr(-1600, -90, 3200, 180, 90), P("#FFFFFF", 0.34 * band))
                for i in range(23):
                    d = abs(i - 11)
                    a_ = e_back(prog(t, T["thin"] + 0.5 + d * 0.06, T["thin"] + 0.9 + d * 0.06))
                    if i != 11 and a_ > 0:
                        crystal(c, (i - 11) * 130, 50 * math.sin(i * 1.7), 60 + (i * 37) % 50, a=clamp(a_), rot=t * 4 + i * 20)
            c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0A1738", "#05070F"]))

    def ui_ice(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "cold", T["up"] - 0.1, T["macro0"], accent="#7DD3FC", size=56)
        self.chip(540, 330, "freeze", T["macro0"], T["thin"] - 0.25, accent=HILITE, size=48)
        self.chip(540, 330, "iceband", T["thin"] - 0.25, s("break3") - 0.1, accent=GOOD, size=54)
        self.label(560, 800, 270, 1080, "sootl", T["specks"] - 0.1, T["thin"] - 0.2, accent="#CBD5E1", size=34)
        self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: air (fix3 dry | humid, stat 100 squares)
    def draw_air(self, c, t):
        T = self.T
        self.post.light, self.post.rays, self.post.dust = (540, 600), 0.25, 0.2
        if self.phase(t) == "stat":
            return self.draw_grid(c, t)
        vrect(c, 0, 0, W, 1260, ["#0B1F55", "#16408F", "#0B1F55"], [0.0, 0.5, 1.0])
        fa = e_io(prog(t, T["dry"] + 0.2, T["fades"] + 1.0))                       # the dry line fades
        for pi, (py, cols) in enumerate(((400, ["#7DB6EA", "#4F8FD6"]), (810, ["#4A74BC", "#2B4F96"]))):
            c.save()
            c.clipRRect(rr(60, py, 960, 370, 34), skia.ClipOp.kIntersect, True)
            vrect(c, 60, py, 960, 370, cols)
            yc = py + 200
            if pi == 0:
                c.drawCircle(900, py + 70, 34, P("#FFD43B"))                        # the sun: dry
                for q in range(8):
                    an = math.radians(45 * q + t * 20)
                    c.drawLine(900 + math.cos(an) * 46, py + 70 + math.sin(an) * 46, 900 + math.cos(an) * 64, py + 70 + math.sin(an) * 64,
                               P("#FFD43B", 0.9, stroke=6))
                th = lerp(64, 8, fa)
                al = 1 - 0.95 * fa
            else:
                for k in range(40):                                                 # water droplets all around: humid
                    x = 80 + (k * 71.7 + t * (12 + k % 4 * 4)) % 920
                    y = py + 20 + (k * 53.9) % 330 + 4 * math.sin(t * 1.5 + k)
                    c.drawCircle(x, y, 3 + (k % 3) * 1.4, P("#EAF4FF", 0.55))
                th = 64 + 22 * e_io(prog(t, T["humid"], T["hours3"] + 1.0))
                al = 1.0
            c.drawRRect(rr(130, yc - th / 2, 820, th, th / 2), P("#FFFFFF", 0.95 * al))
            for i in range(16):                                                     # crystals along the line
                cr = (14 + (i * 7) % 12) * (1 - 0.8 * fa if pi == 0 else 1.0)
                crystal(c, 160 + i * 52, yc + 8 * math.sin(i * 1.9), cr, a=al * 0.9, rot=i * 17 + t * 6, col="#4FA3E8")
            if pi == 0 and fa > 0:                                                  # ice turns into vapor: blue dots rise
                for i in range(18):
                    x = 150 + i * 45
                    y = yc - 30 - ((t * 70 + i * 23) % 150)
                    c.drawCircle(x, y, 7, P("#7DD3FC", 0.85 * fa * (1 - (yc - 30 - y) / 160)))
            if pi == 1:                                                             # the clock: it stays for hours
                k = e_back(prog(t, T["stays"] - 0.1, T["stays"] + 0.4))
                if k > 0:
                    c.save()
                    c.translate(890, py + 80)
                    c.scale(k, k)
                    c.drawCircle(0, 0, 50, P("#FFFFFF", 0.95))
                    c.drawCircle(0, 0, 50, P("#0B1220", 1.0, stroke=6))
                    an = t * 4
                    c.drawLine(0, 0, math.sin(an) * 34, -math.cos(an) * 34, P("#0B1220", 1.0, stroke=7))
                    c.drawLine(0, 0, math.sin(an / 12) * 22, -math.cos(an / 12) * 22, P("#DC2626", 1.0, stroke=7))
                    c.restore()
            c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1F55", "#05070F"]))

    WET_A = (7, 23, 38, 52, 71)
    WET_B = (14, 45, 64, 88, 93)

    def draw_grid(self, c, t):
        T = self.T
        vrect(c, 0, 0, W, 1260, ["#0B1F55", "#16408F", "#0B1F55"], [0.0, 0.5, 1.0])
        cols, cell, gap = 20, 38, 8
        x0, y0 = (W - (cols * cell + (cols - 1) * gap)) / 2, 760
        for idx in range(100):
            r_, c_ = divmod(idx, cols)
            x, y = x0 + c_ * (cell + gap), y0 + r_ * (cell + gap)
            ap = e_back(prog(t, T["s1"] - 0.1 + idx * 0.004, T["s1"] + 0.3 + idx * 0.004))
            if ap <= 0:
                continue
            col, al = "#4A5E9C", 0.9
            if idx in self.WET_A:
                k = e_out(prog(t, T["s2"] + self.WET_A.index(idx) * 0.1, T["s2"] + 0.25 + self.WET_A.index(idx) * 0.1))
                col, al = mix("#4A5E9C", "#38BDF8", k), 0.9 + 0.1 * k
            elif idx in self.WET_B:
                k = e_out(prog(t, T["s3"] + self.WET_B.index(idx) * 0.1, T["s3"] + 0.25 + self.WET_B.index(idx) * 0.1))
                col, al = mix("#4A5E9C", "#7DD3FC", 0.85 * k), 0.9
            c.save()
            c.translate(x + cell / 2, y + cell / 2)
            c.scale(clamp(ap), clamp(ap))
            c.drawRRect(rr(-cell / 2, -cell / 2, cell, cell, 9), P(col, al))
            c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1F55", "#05070F"]))

    def ui_air(self, c, t, tw):
        T, s = self.T, self.tl.s
        if self.phase(tw) == "stat":
            self.chip(540, 1110, "grid", T["s1"] + 0.3, s("closer") - 0.1, accent="#7DD3FC", size=38)
            return
        self.chip(540, 330, "iceback", T["ice4"] - 0.2, T["humid"] - 0.3, accent="#7DD3FC", size=50)
        self.chip(540, 330, "humidstay", T["humid"] - 0.3, s("break4") - 0.1, accent=GOOD, size=48)
        self.chip(290, 452, "dry", T["dry"] - 0.1, s("break4") - 0.1, accent="#FFD43B", size=32)
        self.chip(290, 862, "humid", T["humid"] - 0.1, s("break4") - 0.1, accent="#7DD3FC", size=32)
        self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 90.0), -20), (T["white"], sfx.tick(), -8), (T["cloud"], sfx.sparkle(0.8, 9, 110), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 111), -6), (T["q1"], sfx.womp(), -10),
               (T["q1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 112), -6), (T["burning"], sfx.power_down(1.0, 113), -10),
               (T["fuel"], sfx.click(114), -6), (T["water"], sfx.pop(115), -6), (T["f1"], sfx.ding(), -8),
               (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 116), -6), (T["q2"], sfx.womp(), -10),
               (T["q2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 117), -6), (T["freezing"], sfx.sparkle(0.9, 10, 118), -10),
               (T["freezes"], sfx.pop(119), -6), (T["thin"], sfx.sparkle(1.0, 12, 120), -8), (T["f2"], sfx.ding(), -8),
               (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 121), -6), (T["vanish"], sfx.power_down(1.0, 122), -10),
               (T["q3"], sfx.womp(), -10), (T["q3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 123), -6), (T["fades"], sfx.power_down(1.0, 124), -10),
               (T["stays"], sfx.pop(125), -6), (T["f3"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 126), -6), (T["q4"], sfx.womp(), -10),
               (T["q4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["flew"], sfx.whoosh(0.8, True, 127), -10), (T["three"], sfx.pop(128), -6), (T["f4"], sfx.ding(), -8),
               (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(129), 0), (T["follow"] - 0.15, sfx.pop(130), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 131), -6), (T["erases"], sfx.power_down(0.8, 132), -10),
               (T["keeps"], sfx.ding(), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 133), -6), (T["s1"], sfx.pop(134), -3), (T["s2"], sfx.pop(135), -3),
               (T["s3"], sfx.pop(136), -3)]
        ev += [(T["cong2"], sfx.pop(137), -2), (T["cong2"], sfx.sparkle(1.4, 18, 138), -4),
               (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 139), -6), (T["t_wx"], sfx.pop(140), -6),
               (T["t_fc"], sfx.womp(), -8)]
        return ev


NAME = "contrail"
EPISODE = Contrail
