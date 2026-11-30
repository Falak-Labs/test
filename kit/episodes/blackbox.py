"""Episode 124 - an airplane's black box, which is orange (ICAO Annex 6 / EUROCAE ED-112: the flight recorders are
painted a bright orange or yellow with reflective stripes so searchers can spot them; they sit in the tail, the part
that usually suffers least; the crash-survivable memory unit takes 3,400 g (an air cannon fires it into a target in the
test), a 1,100 C fire for an hour behind a thick insulation layer, and the deep sea; an underwater locator beacon wakes
when wet and pings once a second for at least 30 days; David Warren of Australia's Aeronautical Research Laboratories
built the first flight memory unit in the 1950s after the unexplained Comet crashes; NTSB, Airbus, Curtiss-Wright,
HowStuffWorks, Museums Victoria, DST Australia).  v2 look, look-3 finish. A made-up jet, no airline, no people hurt.

Sets: sky (hook: a jet at night, an x-ray of its tail finds a black box, which turns bright orange; fix1: the jet in
profile, the nose red and the tail green: the tail takes the least damage), desk (break1: the flight pours into the box,
"why orange?"; cta; closer, for the cover), lab (break2: a bare circuit board shatters against a wall; fix2: the memory
in steel armour, fired from a cannon into a target, unharmed), fire (break3: a furnace as hot as lava; fix3: the thick
layer inside keeps the chips cool for an hour, a thermos beside it), sea (break4: the box sinks into the dark; fix4:
the beacon pings every second and a ship listens, a month on the calendar), field (reveal: burnt black wreckage from
above, searchers' torches, the orange box shouts), lab50 (stat: a 1950s scientist with the first recorder), couch (tag:
the TV remote lost in the cushions, then painted orange).
"""
from v2_base import *  # noqa: F401,F403
from airwindow import jet  # noqa: E402

ORANGE = ("#FFA040", "#F97316", "#C2410C")
BLACKP = ("#2A2A2E", "#1A1A1D", "#0C0C0E")
STEELC = ("#E2E8F0", "#94A3B8", "#475569")
INSUL = "#F1E3C6"
CHIPG = "#16A34A"
SEA = ("#0E4A6E", "#082F49", "#020617")
SKIN = "#D9A77E"


def paint(col, k):
    """Black (k=0) to orange (k=1) for each tone of the box."""
    return [mix(b, o, k) for b, o in zip(BLACKP, ORANGE)][col]


def recorder(c, x, y, s, t, col=1.0, ping=0.0, a=1.0, rot=0.0, soot=0.0, glow=0.0):
    """The flight recorder in a three-quarter view, centred at (x, y), scale s: a box with white reflective stripes,
    the round armoured memory on its face and the beacon on its nose. col 0 = black paint, 1 = bright orange."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    if glow > 0:
        add_glow(c, 0, 0, 420, ORANGE[0], 0.45 * glow)
    c.drawOval(R(-270, 118, 560, 56), P("#000000", 0.5, blur=16))          # shadow
    top = skia.Path()                                                        # top face
    top.moveTo(-240, -70)
    top.lineTo(-180, -130)
    top.lineTo(240, -130)
    top.lineTo(180, -70)
    top.close()
    c.drawPath(top, P(paint(0, col)))
    side = skia.Path()                                                       # right face
    side.moveTo(180, -70)
    side.lineTo(240, -130)
    side.lineTo(240, 70)
    side.lineTo(180, 130)
    side.close()
    c.drawPath(side, P(paint(2, col)))
    c.drawRect(R(-240, -70, 420, 200), lin_paint(0, -70, 0, 130, [paint(1, col), paint(2, col)]))   # front face
    k = clamp((col - 0.35) / 0.65)
    if k > 0:                                                                # white reflective stripes
        for yy in (-52, 104):
            c.drawRect(R(-240, yy, 420, 14), P("#F8FAFC", 0.95 * k))
        st = skia.Path()
        st.moveTo(180, -52)
        st.lineTo(240, -112)
        st.lineTo(240, -98)
        st.lineTo(180, -38)
        st.close()
        c.drawPath(st, P("#E2E8F0", 0.9 * k))
        text(c, "FLIGHT RECORDER", 48, 24, 26, "#111111", "Poppins-Black", a=0.9 * k)
        text(c, "DO NOT OPEN", 48, 62, 21, "#111111", "Poppins-Bold", a=0.85 * k)
    c.drawCircle(-168, 30, 62, P(paint(2, col)))                             # the armoured memory, end on
    c.drawCircle(-168, 30, 53, rad_paint(-186, 12, 80, [paint(0, col), paint(1, col), paint(2, col)]))
    for j in range(6):
        an = j / 6 * math.tau
        c.drawCircle(-168 + math.cos(an) * 41, 30 + math.sin(an) * 41, 5, P("#111111", 0.6))
    c.drawRRect(rr(196, -6, 76, 40, 18), lin_paint(0, -6, 0, 34, ["#CBD5E1", "#475569"]))   # the beacon
    c.drawRRect(rr(264, 0, 20, 28, 8), P("#1E293B"))
    if ping > 0:
        add_glow(c, 280, 14, 70, "#7DD3FC", 0.8 * ping)
    if soot > 0:
        c.drawRect(R(-240, -70, 420, 200), P("#1C1917", 0.45 * soot))
        for j in range(9):
            c.drawCircle(-220 + (j * 53) % 400, -50 + (j * 37) % 170, 14 + j % 3 * 6, P("#0C0A09", 0.4 * soot, blur=6))
    c.drawPath(top, P("#000000", 0.25, stroke=2))
    if a < 1:
        c.restore()
    c.restore()


def core(c, x, y, r, t, layers=1.0, heat=0.0, cool=1.0, crack=0.0):
    """The memory unit cut open, end on: steel shell, a thick layer of insulation, the chips in the middle.
    layers 0..1 opens the cut; heat 0..1 glows the outside; cool 0..1 keeps the chips blue."""
    if heat > 0:
        add_glow(c, x, y, r * 1.8, "#FB923C", 0.6 * heat)
    c.drawCircle(x, y + r * 0.1, r * 1.04, P("#000000", 0.45, blur=14))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.5,
                                     [mix(STEELC[0], "#FDBA74", heat), mix(STEELC[1], "#EA580C", heat), STEELC[2]]))
    if layers > 0:
        ri = r * lerp(0.98, 0.82, layers)
        c.drawCircle(x, y, ri, P(INSUL))                                      # insulation
        tex(c, R(x - ri, y - ri, 2 * ri, 2 * ri), "grain", 0.6, 0.25)
        rc = r * lerp(0.9, 0.42, layers)
        c.drawCircle(x, y, rc, P(mix("#1E293B", "#7F1D1D", (1 - cool) * heat)))
        bw = rc * 1.3
        c.drawRRect(rr(x - bw / 2, y - rc * 0.45, bw, rc * 0.9, 8), P(CHIPG))   # the memory board
        for j in range(3):
            c.drawRRect(rr(x - bw / 2 + 10 + j * bw / 3.2, y - rc * 0.28, bw / 4.2, rc * 0.56, 4), P("#0F172A"))
        if cool > 0:
            add_glow(c, x, y, rc * 1.3, "#60A5FA", 0.35 * cool)
    if crack > 0:
        for j in range(5):
            an = j * 1.3 + 0.4
            c.drawLine(x + math.cos(an) * r * 0.3, y + math.sin(an) * r * 0.3, x + math.cos(an) * r * (0.3 + 0.7 * crack),
                       y + math.sin(an) * r * (0.3 + 0.7 * crack), P(WARN, 1, stroke=5))


def board(c, x, y, s, shatter=0.0, t=0.0):
    """A bare green circuit board with chips; shatter 0..1 throws its pieces apart."""
    rng = random.Random(5)
    for i in range(12):
        px, py = (i % 4) * 70 - 140, (i // 4) * 60 - 90
        dx, dy = rng.uniform(-1, 1) * 420 * shatter, (rng.uniform(-1, 0.4) * 360 + 300 * shatter) * shatter
        rot = rng.uniform(-200, 200) * shatter
        c.save()
        c.translate(x + (px + dx) * s, y + (py + dy) * s)
        c.rotate(rot)
        c.scale(s, s)
        c.drawRect(R(0, 0, 70, 60), P(CHIPG))
        c.drawRect(R(0, 0, 70, 60), P("#14532D", 1, stroke=2))
        if i % 3 != 1:
            c.drawRRect(rr(14, 14, 40, 30, 4), P("#0F172A"))
        c.drawLine(4, 52, 66, 52, P("#FACC15", 0.8, stroke=2))
        c.restore()


def flames(c, x, y, w, t, k=1.0, seed=0):
    """A row of flames along y, width w."""
    if k <= 0:
        return
    for i in range(9):
        fx_ = x - w / 2 + (i + 0.5) * w / 9
        v2.flame(c, fx_, y, 70 * k, 230 * k * (0.7 + 0.3 * math.sin(t * 7 + i * 1.7)), t, power=k, seed=seed + i, ang=-90.0)


def ship(c, x, y, s, t):
    """A small search ship on the surface (bow to the right) towing a listening pod."""
    c.save()
    c.translate(x, y + math.sin(t * 1.6) * 4)
    c.scale(s, s)
    hull = skia.Path()
    hull.moveTo(-170, -10)
    hull.lineTo(190, -10)
    hull.lineTo(150, 40)
    hull.lineTo(-150, 40)
    hull.close()
    c.drawPath(hull, P("#1E293B"))
    c.drawRect(R(-170, -14, 360, 10), P("#F8FAFC"))
    c.drawRect(R(-60, -80, 130, 66), P("#E2E8F0"))
    c.drawRect(R(-40, -70, 90, 20), P("#334155"))
    c.drawLine(20, -80, 20, -140, P("#94A3B8", 1, stroke=6))
    c.restore()


def remote(c, x, y, s, k=0.0, a=1.0, rot=0.0):
    """A TV remote; k 0..1 paints it orange with white stripes."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-44, -150, 88, 300, 36), P("#000000", 0.4 * a, blur=10))
    c.drawRRect(rr(-40, -150, 80, 300, 34), P(mix("#1F2937", ORANGE[1], k), a))
    c.drawCircle(0, -110, 14, P(mix("#EF4444", "#FFFFFF", 0.2), a))
    for j in range(9):
        c.drawCircle(-20 + (j % 3) * 20, -50 + (j // 3) * 34, 8, P(mix("#6B7280", "#FFEDD5", k), a))
    if k > 0:
        for yy in (60, 100):
            c.drawRect(R(-40, yy, 80, 12), P("#F8FAFC", a * k))
    c.restore()


class BlackBox(EpisodeV2):
    BUILD_NO = 124
    LOOK = 3
    FIRST_SET = "sky"
    CLEAR = "#070B14"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "BLACK BOX", "ar_sa": "الصندوق الأسود"}
    EMPH = {"en": ["BLACK", "BOX", "AIRLINER", "NOT", "ORANGE", "ACCIDENT", "ANSWERS", "WHY", "TAIL", "LEAST",
                   "DAMAGE", "CRASH", "THOUSANDS", "WEIGHT", "MEMORY", "STEEL", "ARMOR", "CANNON", "FIRE", "LAVA",
                   "THICK", "HEAT", "THERMOS", "HOUR", "SEA", "SINKS", "SIGHT", "BEACON", "WATER", "BEEPS", "MONTH",
                   "FOLLOW", "TOUCHSCREEN", "FINGER", "SEARCHERS", "FIND", "BURNT", "STANDS", "AUSTRALIAN",
                   "WARREN", "1950S", "EXPLAIN", "CONGRATS", "YOURSELF", "EASY", "PAINT", "REMOTE"],
            "ar_sa": ["الصندوق", "الأسود", "طيارة", "مو", "برتقالي", "حادث", "الأجوبة", "ليش", "ذيل", "يتضرر", "الصدمة",
                      "بآلاف", "وزنه", "ذاكرته", "درع", "مدفع", "النار", "البركان", "سميكة", "الحرارة", "ترمس",
                      "ساعة", "البحر", "يغرق", "ويختفي", "جهاز", "يتبلل", "ويصفّر", "شهر", "تابعنا", "شاشة",
                      "يلقونه", "ومحروق", "البرتقالي", "يبان", "أسترالي", "الخمسينات", "محيّرة", "مبروك", "بنفسك",
                      "بسهولة", "لريموت"]}
    KEYS = {"ar_sa": {
        ("hook", "BOX"): "الصندوق", ("hook", "AIRLINER"): "طياره", ("hook", "NOT"): "مو", ("hook", "ORANGE"): "برتقالي",
        ("break1", "ACCIDENT"): "حادث", ("break1", "ANSWERS"): "الاجوبه", ("break1", "WHY"): "ليش",
        ("break1", "ORANGE"): "برتقالي",
        ("fix1", "TAIL"): "ذيل", ("fix1", "LEAST"): "اقل", ("fix1", "DAMAGE"): "يتضرر",
        ("break2", "CRASH"): "الصدمه", ("break2", "THOUSANDS"): "الاف", ("break2", "WEIGHT"): "وزنه",
        ("fix2", "MEMORY"): "ذاكرته", ("fix2", "STEEL"): "درع", ("fix2", "CANNON"): "مدفع",
        ("break3", "FIRE"): "النار", ("break3", "FUEL"): "وقود", ("break3", "LAVA"): "البركان",
        ("fix3", "THICK"): "سميكه", ("fix3", "HEAT"): "الحراره", ("fix3", "THERMOS"): "ترمس", ("fix3", "HOUR"): "ساعه",
        ("break4", "SEA"): "البحر", ("break4", "SINKS"): "يغرق", ("break4", "SIGHT"): "ويختفي",
        ("fix4", "BEACON"): "جهاز", ("fix4", "WATER"): "يتبلل", ("fix4", "BEEPS"): "ويصفر", ("fix4", "MONTH"): "شهر",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "TOUCHSCREEN"): "شاشه",
        ("reveal", "SEARCHERS"): "يلقونه", ("reveal", "FIND"): "بسرعه", ("reveal", "BURNT"): "ومحروق",
        ("reveal", "ORANGE"): "البرتقالي", ("reveal", "STANDS"): "يبان",
        ("stat", "AUSTRALIAN"): "استرالي", ("stat", "1950S"): "الخمسينات", ("stat", "EXPLAIN"): "محيره",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "EASY"): "بسهوله", ("tag", "PAINT"): "يسوي", ("tag", "REMOTE"): "ريموت"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a touchscreen that feels you"),
                   "stat": [("1", "SCIENTIST: DAVID WARREN"), ("1950s", "THE FIRST ONE"), ("?", "CRASHES NO ONE COULD EXPLAIN")],
                   "L": {"bb": "THE BLACK BOX", "notblack": "NOT BLACK", "orange": "BRIGHT ORANGE",
                         "answers": "IT HOLDS THE ANSWERS", "why": "WHY ORANGE?", "speed": "SPEED", "height": "HEIGHT",
                         "voices": "COCKPIT VOICES", "tail": "IN THE TAIL", "most": "MOST DAMAGE", "least": "LEAST DAMAGE",
                         "weight": "1000s x ITS OWN WEIGHT", "bare": "BARE CHIPS", "armor": "STEEL ARMOR",
                         "cannon": "FIRED FROM A CANNON", "fine": "MEMORY: FINE", "lava": "AS HOT AS LAVA",
                         "fire": "JET FUEL FIRE", "layer": "A THICK LAYER", "cool": "CHIPS STAY COOL",
                         "thermos": "LIKE A THERMOS", "hour": "1 HOUR", "sinks": "IT SINKS OUT OF SIGHT",
                         "beacon": "A BEACON", "wet": "WAKES UP WHEN WET", "beep": "BEEP EVERY SECOND",
                         "month": "FOR A MONTH", "search": "SEARCHERS", "spot": "ORANGE STANDS OUT",
                         "find": "FIND IT FAST", "name": "AN AIRPLANE'S BLACK BOX", "first": "THE FIRST RECORDER",
                         "lost": "LOST AGAIN", "fixed": "PAINT IT ORANGE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: شاشة اللمس"),
                      "stat": [("1", "عالم أسترالي"), ("1950", "أول صندوق: الخمسينات"), ("?", "حوادث محيّرة")],
                      "L": {"bb": "الصندوق الأسود", "notblack": "مو أسود", "orange": "برتقالي فاقع",
                            "answers": "فيه كل الأجوبة", "why": "ليش برتقالي؟", "speed": "السرعة", "height": "الارتفاع",
                            "voices": "أصوات الطيارين", "tail": "في الذيل", "most": "أكثر ضرر", "least": "أقل ضرر",
                            "weight": "آلاف المرات وزنه", "bare": "شرائح بدون حماية", "armor": "درع حديد",
                            "cannon": "يطلقونه من مدفع", "fine": "الذاكرة سليمة", "lava": "حار مثل البركان",
                            "fire": "نار الوقود", "layer": "طبقة سميكة", "cool": "الشرائح باردة",
                            "thermos": "مثل ترمس القهوة", "hour": "ساعة كاملة", "sinks": "يغرق ويختفي",
                            "beacon": "جهاز صغير", "wet": "يشتغل أول ما يتبلل", "beep": "يصفّر كل ثانية",
                            "month": "لمدة شهر", "search": "فريق البحث", "spot": "البرتقالي يبان",
                            "find": "يلقونه بسرعة", "name": "الصندوق الأسود", "first": "أول صندوق",
                            "lost": "ضاع مرة ثانية", "fixed": "لوّنه برتقالي"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "box": ("hook", "BOX", 0.15), "airliner": ("hook", "AIRLINER", 0.35), "not": ("hook", "NOT", 0.6),
            "orange": ("hook", "ORANGE", 0.9),
            "accident": ("break1", "ACCIDENT", 0.15), "answers": ("break1", "ANSWERS", 0.45), "why": ("break1", "WHY", 0.75),
            "tail": ("fix1", "TAIL", 0.2), "least": ("fix1", "LEAST", 0.75), "damage": ("fix1", "DAMAGE", 0.9),
            "crash": ("break2", "CRASH", 0.2), "thousands": ("break2", "THOUSANDS", 0.5), "weight": ("break2", "WEIGHT", 0.9),
            "memory": ("fix2", "MEMORY", 0.15), "steel": ("fix2", "STEEL", 0.4), "cannon": ("fix2", "CANNON", 0.9),
            "fire": ("break3", "FIRE", 0.2), "fuel": ("break3", "FUEL", 0.5), "lava": ("break3", "LAVA", 0.9),
            "thick": ("fix3", "THICK", 0.15), "heat": ("fix3", "HEAT", 0.35), "thermos": ("fix3", "THERMOS", 0.65),
            "hour": ("fix3", "HOUR", 0.9),
            "sea": ("break4", "SEA", 0.4), "sinks": ("break4", "SINKS", 0.7), "sight": ("break4", "SIGHT", 0.9),
            "beacon": ("fix4", "BEACON", 0.15), "water": ("fix4", "WATER", 0.35), "beeps": ("fix4", "BEEPS", 0.6),
            "month": ("fix4", "MONTH", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "touch": ("cta", "TOUCHSCREEN", 0.6),
            "searchers": ("reveal", "SEARCHERS", 0.1), "find": ("reveal", "FIND", 0.3), "burnt": ("reveal", "BURNT", 0.55),
            "orange2": ("reveal", "ORANGE", 0.75), "stands": ("reveal", "STANDS", 0.9),
            "s1": ("stat", "AUSTRALIAN", 0.1), "s2": ("stat", "1950S", 0.5), "s3": ("stat", "EXPLAIN", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "easy": ("tag", "EASY", 0.3), "paint": ("tag", "PAINT", 0.65), "remote": ("tag", "REMOTE", 0.9)})
        T["orange1"] = max(T["orange"], T["not"] + 0.5)
        T["why1"] = max(T["why"], T["answers"] + 0.5)
        T["least1"] = max(T["least"], T["tail"] + 0.6)
        T["weight1"] = max(T["weight"], T["thousands"] + 0.4)
        T["cannon1"] = max(T["cannon"], T["steel"] + 0.6)
        T["lava1"] = max(T["lava"], T["fuel"] + 0.4)
        T["thermos1"] = max(T["thermos"], T["heat"] + 0.4)
        T["hour1"] = max(T["hour"], T["thermos1"] + 0.4)
        T["sinks1"] = max(T["sinks"], T["sea"] + 0.4)
        T["beeps1"] = max(T["beeps"], T["water"] + 0.4)
        T["month1"] = max(T["month"], T["beeps1"] + 0.4)
        T["stands1"] = max(T["stands"], T["burnt"] + 0.5)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["paint1"] = max(T["paint"], T["easy"] + 0.5)
        self.cut(s("break1") - 0.12, "desk", 1)
        self.cut(s("fix1") - 0.12, "sky", -1)
        self.cut(s("break2") - 0.12, "lab", 1)
        self.cut(s("break3") - 0.12, "fire", -1)
        self.cut(s("break4") - 0.12, "sea", 1)
        self.cut(s("cta") - 0.12, "desk", -1)
        self.cut(s("reveal") - 0.12, "field", 1)
        self.cut(s("stat") - 0.12, "lab50", -1)
        self.cut(s("closer") - 0.12, "desk", 1)
        self.cut(s("tag") - 0.2, "couch", -1)
        self.spans = [(T["why1"], T["least1"]), (T["weight1"], T["cannon1"]), (T["lava1"], T["hour1"]),
                      (T["sinks1"], T["month1"])]
        self.shakes = [(T["orange1"], 0.35, 6), (T["why1"], 0.3, 5), (T["least1"], 0.25, 4), (T["crash"], 0.4, 10),
                       (T["cannon1"], 0.35, 8), (T["lava1"], 0.3, 6), (T["hour1"], 0.25, 4), (T["sinks1"], 0.3, 5),
                       (T["month1"], 0.25, 4), (T["stands1"], 0.35, 6), (s("closer") + 0.2, 0.3, 5),
                       (T["paint1"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1E293B", "#070B14"])

    def floor(self, c, top="#1E293B"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#03050A"]))

    # ------------------------------------------------------------------ set: sky (hook, fix1)
    def night(self, c, t):
        vrect(c, 0, 0, W, 1260, ["#050816", "#0E1A3A", "#1E2A55"], [0.0, 0.6, 1.0])
        v2.stars(c, W, 1100, t, 0.8)
        add_glow(c, 860, 260, 120, "#E0E7FF", 0.25)
        c.drawCircle(860, 260, 44, P("#E2E8F0"))
        for i in range(5):
            y = 1000 + i * 55
            for j in range(6):
                x = (j * 230 + i * 90 - t * (20 + i * 6)) % (W + 460) - 230
                c.drawOval(R(x - 140, y - 40, 280, 80), P(mix("#1E2A55", "#334A7A", i / 5), 0.8, blur=10))

    def draw_sky(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (860, 260), 0.35, 0.2
        self.night(c, t)
        if ph == "hook":
            jx, jy, js = 700, 700, 1.05
            px, py = jx - 380 * js, jy - 12 * js                    # the tail, where the recorder sits
            kz = e_io(prog(t, T["airliner"] + 0.1, T["not"] + 0.2))
            z = lerp(1.0, 3.0, kz)
            rx, ry = lerp(px, 540, kz), lerp(py, 720, kz)
            c.save()
            c.translate(rx, ry)
            c.scale(z, z)
            c.translate(-px, -py)
            jet(c, jx + math.sin(t * 0.8) * 6, jy, js, t, oval=True)
            c.restore()
            xr = prog(t, T["box"] - 0.3, T["box"] + 0.3)              # the x-ray window on the tail
            if xr > 0:
                rad = lerp(60, 340, e_io(prog(t, T["box"] - 0.3, T["not"] + 0.2)))
                c.save()
                pth = skia.Path()
                pth.addCircle(rx, ry, rad * xr)
                c.clipPath(pth, doAntiAlias=True)
                c.drawRect(R(0, 0, W, 1260), P("#0B1E3A"))
                for j in range(-8, 9):
                    c.drawLine(rx + j * 40, ry - 400, rx + j * 40, ry + 400, P("#1D4ED8", 0.35, stroke=2))
                    c.drawLine(rx - 400, ry + j * 40, rx + 400, ry + j * 40, P("#1D4ED8", 0.35, stroke=2))
                ck = e_io(prog(t, T["not"] + 0.2, T["orange1"] + 0.1))
                recorder(c, rx, ry + 10, lerp(0.18, 0.6, e_io(prog(t, T["box"], T["not"] + 0.2))), t, col=ck,
                         glow=prog(t, T["orange1"] - 0.1, T["orange1"] + 0.4))
                c.restore()
                c.drawCircle(rx, ry, rad * xr, P("#93C5FD", 0.9, stroke=6))
                self.ui["xray"] = (rx, ry, rad * xr)
        else:                                                       # fix1: where it sits, nose red, tail green
            jx, jy = 540, 700
            jet(c, jx, jy, 1.1, t, oval=True)
            dk = prog(t, T["least1"] - 0.6, T["least1"])
            if dk > 0:
                for i in range(24):
                    u = i / 23
                    col = mix(GOOD, WARN, u)
                    c.drawCircle(jx - 470 * 1.1 + u * 920 * 1.1, jy + 120, 16, P(col, dk))
            tk = prog(t, T["tail"] - 0.2, T["tail"] + 0.3)
            bx, by = jx - 395 * 1.1, jy - 40 * 1.1
            if tk > 0:
                add_glow(c, bx, by, 110, ORANGE[0], 0.7 * tk)
                c.drawRRect(rr(bx - 44, by - 24, 88, 48, 10), P(ORANGE[1], tk))
                c.drawRect(R(bx - 44, by - 16, 88, 6), P("#FFFFFF", tk))
            self.ui["tailbox"] = (bx, by)
            self.ui["nose"] = (jx + 440 * 1.1, jy)
        self.floor(c, "#1E2A55")

    def ui_sky(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 300, "bb", T["box"] - 0.1, T["not"] - 0.1, accent="#94A3B8", size=50)
            self.chip(540, 300, "notblack", T["not"] - 0.1, T["orange1"] - 0.1, accent=WARN, size=50)
            self.chip(540, 300, "orange", T["orange1"] - 0.1, s("break1") + 0.1, accent=ORANGE[0], size=56)
        else:
            bx, by = self.ui.get("tailbox", (110, 650))
            self.label(bx, by, 330, 460, "tail", T["tail"] - 0.1, s("break2") - 0.12, accent=ORANGE[0], size=44)
            nx, ny = self.ui.get("nose", (1000, 700))
            self.chip(840, 980, "most", T["least1"] - 0.5, s("break2") - 0.12, accent=WARN, size=36)
            self.chip(240, 980, "least", T["least1"] - 0.3, s("break2") - 0.12, accent=GOOD, size=36)
            self.badge("check", T["least1"], s("break2") - 0.15, x=920, y=420)

    # ------------------------------------------------------------------ set: desk (break1, cta, closer)
    def draw_desk(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        warm = 1.0 if ph == "closer" else 0.0
        self.post.light, self.post.rays, self.post.dust = ((540, 260), 0.5, 0.3)
        vrect(c, 0, 0, W, 1260, [mix("#0B1120", "#1C1206", warm), mix("#16223A", "#3A2410", warm), "#0B1120"],
              [0.0, 0.6, 1.0])
        light_cone(c, 540, 120, 90, 900, 28, "#FFE7C2", 0.25 + 0.15 * warm)
        c.drawOval(R(140, 960, 800, 140), P(mix("#1E293B", "#3B2A1A", warm)))   # the plinth
        c.drawRect(R(140, 1030, 800, 220), lin_paint(0, 1030, 0, 1250, [mix("#1E293B", "#3B2A1A", warm), "#0B1120"]))
        if ph == "break1":
            ak = prog(t, T["answers"] - 0.4, T["answers"] + 0.3)        # the flight pours in
            for j, (col, amp, wl) in enumerate(((CHIPG, 50, 260), ("#60A5FA", 30, 140), ("#F472B6", 22, 70))):
                y0 = 420 + j * 110
                pth = skia.Path()
                for i in range(41):
                    x = lerp(1040, 640, i / 40)
                    yy = y0 - amp * math.sin(i / 40 * 6.0 + t * 4 + j) * (1 if j < 2 else math.sin(i * 1.7 + t * 9))
                    yy = lerp(yy, 760, (i / 40) ** 3)
                    if i == 0:
                        pth.moveTo(x, yy)
                    else:
                        pth.lineTo(x, yy)
                c.drawPath(pth, P(col, 0.9 * ak, stroke=7))
            recorder(c, 470, 830, 1.15, t, col=1.0, glow=0.4 * ak)
            wk = prog(t, T["why1"] - 0.2, T["why1"] + 0.3)
            if wk > 0:
                text(c, "?", 230, 560, 220 * e_back(wk), ORANGE[0], "Poppins-Black", a=wk)
        elif ph == "cta":
            recorder(c, 540, 830, 1.2, t, col=1.0, glow=0.3)
        else:                                                           # closer: the hero shot
            spin = math.sin(t * 0.6) * 4
            recorder(c, 540, 820, 1.42, t, col=1.0, glow=0.75, rot=spin * 0.3, ping=0.5 + 0.5 * math.sin(t * 6))
            for j in range(14):
                u = (t * 0.15 + j / 14) % 1.0
                c.drawCircle(120 + (j * 137) % 860, 1000 - u * 700, 3, P("#FFE7C2", 0.6 * (1 - u)))
        self.floor(c, mix("#1E293B", "#3B2A1A", warm))

    def ui_desk(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(870, 360, "height", T["accident"], s("fix1") - 0.12, accent=CHIPG, size=30)
            self.chip(870, 470, "speed", T["accident"] + 0.15, s("fix1") - 0.12, accent="#60A5FA", size=30)
            self.chip(850, 580, "voices", T["accident"] + 0.3, s("fix1") - 0.12, accent="#F472B6", size=30)
            self.chip(540, 300, "answers", T["answers"] - 0.1, T["why1"] - 0.1, accent=GOOD, size=48)
            self.chip(540, 300, "why", T["why1"] - 0.1, s("fix1") - 0.12, accent=ORANGE[0], size=56)
            self.badge("alert", T["why1"], s("fix1") - 0.2, x=920, y=1080)
        elif ph == "closer":
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=ORANGE[0], size=48)

    # ------------------------------------------------------------------ set: lab (break2, fix2)
    def draw_lab(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (300, 200), 0.3, 0.25
        vrect(c, 0, 0, W, 1260, ["#111827", "#1F2937", "#111827"], [0.0, 0.5, 1.0])
        for j in range(8):
            c.drawLine(0, 300 + j * 120, W, 300 + j * 120, P("#273449", 0.6, stroke=2))
        c.drawRect(R(900, 360, 140, 780), lin_paint(900, 0, 1040, 0, ["#4B5563", "#1F2937"]))   # the wall / target
        tex(c, R(900, 360, 140, 780), "concrete", 0.7, 0.3)
        if ph == "break2":
            hit = T["crash"]
            u = prog(t, s("break2"), hit)
            bx = lerp(200, 760, e_in(u))
            board(c, bx, 760, 1.0, shatter=e_out(prog(t, hit, hit + 0.9)), t=t)
            if t < hit:
                for j in range(6):
                    c.drawLine(bx - 200 - j * 30, 680 + j * 30, bx - 260 - j * 50, 680 + j * 30, P("#94A3B8", 0.5, stroke=4))
            wk = prog(t, T["weight1"] - 0.3, T["weight1"] + 0.3)       # the weight, thousands of times over
            if wk > 0:
                for j in range(5):
                    yy = 380 + j * 70
                    c.drawRRect(rr(140 + j * 22, yy, 280 - j * 44, 60, 10), P(mix("#6B7280", "#9CA3AF", j / 5), wk))
                text(c, "x 1000s", 280, 760, 64, HILITE, "Poppins-Black", a=wk)
        else:                                                           # fix2: armour and the cannon test
            mk = prog(t, T["memory"] - 0.3, T["memory"] + 0.3)
            ak = prog(t, T["steel"] - 0.3, T["steel"] + 0.3)
            if t < T["cannon1"] - 0.5:
                core(c, 540, 700, lerp(120, 200, ak), t, layers=1.0 - 0.0 * ak, cool=1.0)
                if ak < 1:
                    c.drawCircle(540, 700, 200, P(STEELC[1], ak, stroke=22 * ak))
            else:
                ck = prog(t, T["cannon1"] - 0.5, T["cannon1"])
                c.drawRRect(rr(40, 640, 420, 120, 30), lin_paint(0, 640, 0, 760, ["#64748B", "#1E293B"]))   # the cannon
                c.drawCircle(460, 700, 60, P("#0F172A"))
                fly = e_in(prog(t, T["cannon1"], T["cannon1"] + 0.25))
                cx_ = lerp(460, 830, fly)
                core(c, cx_, 700, 70, t, layers=0.0)
                if fly >= 1:
                    v2.shock_ring(c, 900, 700, t, T["cannon1"] + 0.25, dur=0.6, r1=300, col="#E2E8F0", width=14)
                    sk = prog(t, T["cannon1"] + 0.6, T["cannon1"] + 1.0)
                    if sk > 0:
                        core(c, 540, 960, 130 * sk, t, layers=1.0, cool=1.0)
                if ck < 1:
                    add_glow(c, 460, 700, 120, "#FDE68A", 0.0)
                v2.puff(c, 470, 700, 60 * fly, "#CBD5E1", 0.6 * (1 - fly) * prog(t, T["cannon1"], T["cannon1"] + 0.05))
            self.ui["core"] = (540, 700)
        self.floor(c, "#1F2937")

    def ui_lab(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 300, "bare", s("break2") + 0.1, T["weight1"] - 0.2, accent=CHIPG, size=44)
            self.chip(540, 300, "weight", T["weight1"] - 0.2, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["weight1"], s("fix2") - 0.2, x=920, y=1120)
            self.red(T["crash"], 1.0)
        else:
            cx_, cy_ = self.ui.get("core", (540, 700))
            if tw < T["cannon1"] - 0.5:
                self.label(cx_ + 130, cy_ - 140, 760, 330, "armor", T["steel"] - 0.1, T["cannon1"] - 0.5, accent=STEELC[1], size=40)
                self.chip(300, 1000, "fine", T["memory"], T["cannon1"] - 0.5, accent=CHIPG, size=36)
            else:
                self.chip(540, 300, "cannon", T["cannon1"] - 0.5, s("break3") - 0.12, accent=HILITE, size=44)
                self.chip(300, 1160, "fine", T["cannon1"] + 0.8, s("break3") - 0.12, accent=GOOD, size=40)
                self.badge("check", T["cannon1"] + 0.6, s("break3") - 0.15, x=920, y=420)

    # ------------------------------------------------------------------ set: fire (break3, fix3)
    def thermo(self, c, x, y, k, col):
        c.drawRRect(rr(x - 22, y - 300, 44, 320, 22), P("#E2E8F0"))
        c.drawCircle(x, y + 30, 40, P(col))
        h = 280 * clamp(k)
        c.drawRRect(rr(x - 12, y + 10 - h, 24, h + 20, 12), P(col))

    def draw_fire(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.45, 0.35
        vrect(c, 0, 0, W, 1260, ["#1C0A05", "#3B1208", "#1C0A05"], [0.0, 0.6, 1.0])
        c.drawRect(R(120, 380, 840, 760), P("#292524"))                    # the furnace
        c.drawRect(R(150, 410, 780, 700), lin_paint(0, 410, 0, 1110, ["#431407", "#7C2D12"]))
        fk = prog(t, T["fire"] - 0.3, T["fire"] + 0.4) if ph == "break3" else 1.0
        flames(c, 540, 1100, 760, t, k=fk, seed=3)
        if ph == "break3":
            recorder(c, 540, 800, 0.95, t, col=1.0, soot=prog(t, T["fuel"], T["lava1"] + 0.5))
            hk = prog(t, T["fuel"] - 0.2, T["lava1"])
            self.thermo(c, 940, 860, hk, mix("#F59E0B", "#DC2626", hk))
            lk = prog(t, T["lava1"] - 0.2, T["lava1"] + 0.4)
            if lk > 0:                                                    # a lava blob beside it
                c.drawOval(R(160, 1020, 220, 90), P("#F97316", lk))
                add_glow(c, 270, 1060, 160, "#FB923C", 0.7 * lk)
        else:                                                             # fix3: the cut shows the layer
            lk = prog(t, T["thick"] - 0.3, T["thick"] + 0.4)
            core(c, 540, 760, 230, t, layers=lk, heat=0.8, cool=prog(t, T["heat"] - 0.2, T["heat"] + 0.4))
            self.thermo(c, 940, 860, 0.18, "#3B82F6")
            tk = prog(t, T["thermos1"] - 0.3, T["thermos1"] + 0.2)
            if tk > 0:                                                    # a thermos flask
                c.save()
                c.translate(200, 560)
                c.scale(tk, tk)
                c.drawRRect(rr(-48, -150, 96, 300, 30), lin_paint(-48, 0, 48, 0, ["#94A3B8", "#F1F5F9", "#64748B"]))
                c.drawRRect(rr(-40, -190, 80, 50, 14), P("#B91C1C"))
                c.restore()
            hk = prog(t, T["hour1"] - 0.3, T["hour1"] + 0.3)
            if hk > 0:                                                    # a clock that goes all the way round
                c.drawCircle(860, 470, 70, P("#F8FAFC", hk))
                pth = skia.Path()
                pth.addArc(R(800, 410, 120, 120), -90, 360 * prog(t, T["hour1"] - 0.3, T["hour1"] + 0.7))
                c.drawPath(pth, P(GOOD, hk, stroke=14))
            self.ui["layer"] = (540 + 175, 760 - 60)
        self.floor(c, "#3B1208")

    def ui_fire(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 300, "fire", T["fire"] - 0.1, T["lava1"] - 0.2, accent="#FB923C", size=48)
            self.chip(540, 300, "lava", T["lava1"] - 0.2, s("fix3") - 0.12, accent=WARN, size=50)
            self.badge("alert", T["lava1"], s("fix3") - 0.2, x=860, y=470)
            self.red(T["lava1"], 1.0)
        else:
            lx, ly = self.ui.get("layer", (715, 700))
            self.label(lx, ly, 640, 300, "layer", T["thick"] - 0.1, s("break4") - 0.12, accent=INSUL, size=42)
            self.chip(540, 1160, "cool", T["heat"], s("break4") - 0.12, accent="#60A5FA", size=38)
            self.chip(220, 780, "thermos", T["thermos1"] - 0.1, s("break4") - 0.12, accent="#94A3B8", size=32)
            self.chip(860, 590, "hour", T["hour1"] - 0.2, s("break4") - 0.12, accent=GOOD, size=34)
            self.badge("check", T["hour1"] + 0.3, s("break4") - 0.15, x=920, y=1040)

    # ------------------------------------------------------------------ set: sea (break4, fix4)
    def draw_sea(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 150), 0.55, 0.35
        dark = prog(t, T["sinks1"], T["sight"] + 0.6) if ph == "break4" else 1.0
        vrect(c, 0, 0, W, 1260, [mix("#1E6A99", SEA[1], dark * 0.6), mix(SEA[1], SEA[2], dark * 0.5), SEA[2]],
              [0.0, 0.45, 1.0])
        c.drawRect(R(0, 0, W, 330), lin_paint(0, 0, 0, 330, ["#0B1430", "#3B4A7A"]))           # dusk sky above
        c.drawRect(R(0, 330, W, 120), lin_paint(0, 330, 0, 450, ["#38BDF8", "#0E4A6E"], a=0.8))  # the lit water
        for j in range(12):
            x = (j * 110 - t * 30) % (W + 110) - 55
            c.drawArc(R(x - 50, 318, 100, 30), 180, 180, False, P("#BAE6FD", 0.7, stroke=4))
        if ph == "break4":
            u = prog(t, T["sea"] - 0.3, T["sight"] + 0.5)
            bx, by = 540, lerp(430, 1080, e_io(u))
            v2set.bubbles(c, bx, by - 40, t, t0=T["sea"] - 0.3, t1=T["sight"] + 0.5, rate=8, rise=300, seed=4, a=0.7)
            recorder(c, bx, by, 0.6, t, col=1.0, rot=12 * math.sin(t * 1.3), a=1 - 0.75 * prog(t, T["sinks1"], T["sight"] + 0.6))
            c.drawRect(R(0, 700, W, 560), lin_paint(0, 700, 0, 1260, ["#00000000", "#020617"], a=dark))
            ship(c, 760, 322, 0.8, t)
        else:                                                             # fix4: the beacon calls, the ship listens
            ship(c, 380, 322, 0.8, t)
            bx, by = 640, 1040
            c.drawOval(R(380, 1080, 560, 90), P("#1E293B"))              # the sea floor
            recorder(c, bx, by, 0.55, t, col=1.0, rot=-8, ping=prog(t, T["beacon"] - 0.2, T["beacon"] + 0.2))
            pk = prog(t, T["water"] - 0.2, T["water"] + 0.3)
            if pk > 0:
                for j in range(4):
                    u = (t * 1.0 + j / 4) % 1.0                           # one ping a second, rising rings
                    c.drawCircle(bx + 140, by + 10, 40 + u * 700, P("#7DD3FC", pk * (1 - u) * 0.8, stroke=6))
            c.drawLine(380, 352, 520, 560, P("#94A3B8", 0.8, stroke=3))      # the towed listening pod
            c.drawRRect(rr(500, 550, 60, 28, 12), P("#FACC15"))
            lk = prog(t, T["beeps1"], T["beeps1"] + 0.3)
            if lk > 0:
                add_glow(c, 530, 564, 70, "#FACC15", 0.7 * lk * (0.6 + 0.4 * math.sin(t * math.tau)))
            mk = prog(t, T["month1"] - 0.3, T["month1"] + 0.3)
            if mk > 0:                                                    # a month on the calendar
                c.drawRRect(rr(760, 380, 240, 230, 20), P("#F8FAFC", mk))
                c.drawRect(R(760, 380, 240, 50), P(WARN, mk))
                n = int(30 * prog(t, T["month1"] - 0.3, T["month1"] + 0.9))
                for d in range(30):
                    cx_ = 785 + (d % 6) * 38
                    cy_ = 455 + (d // 6) * 30
                    c.drawCircle(cx_, cy_, 9, P(GOOD if d < n else "#CBD5E1", mk))
            self.ui["beacon"] = (bx + 140, by + 10)

    def ui_sea(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 420, "sinks", T["sinks1"] - 0.2, s("fix4") - 0.12, accent=WARN, size=46)
            self.badge("alert", T["sinks1"], s("fix4") - 0.2, x=920, y=560)
            self.red(T["sinks1"], 1.0)
        else:
            bx, by = self.ui.get("beacon", (780, 1050))
            self.label(bx, by, 300, 760, "beacon", T["beacon"] - 0.1, T["beeps1"] - 0.1, accent="#7DD3FC", size=40)
            self.chip(300, 880, "wet", T["water"] - 0.1, T["beeps1"] - 0.1, accent="#38BDF8", size=34)
            self.chip(300, 760, "beep", T["beeps1"] - 0.1, s("cta") - 0.12, accent=HILITE, size=40)
            self.chip(880, 660, "month", T["month1"] - 0.1, s("cta") - 0.12, accent=GOOD, size=34)
            self.badge("check", T["month1"] + 0.2, s("cta") - 0.15, x=920, y=1160)

    # ------------------------------------------------------------------ set: field (reveal)
    def draw_field(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.4, 0.4
        c.drawRect(R(0, 0, W, 1260), lin_paint(0, 0, 0, 1260, ["#3F3A2E", "#2B271F"]))   # scorched ground from above
        tex(c, R(0, 0, W, 1260), "sand", 1.0, 0.35)
        z = lerp(1.0, 1.5, e_io(prog(t, T["orange2"] - 0.2, T["stands1"] + 0.6)))
        c.save()
        c.translate(540, 700)
        c.scale(z, z)
        c.translate(-540, -700)
        rng = random.Random(11)
        for i in range(70):                                               # black, burnt pieces
            x, y = rng.uniform(40, 1040), rng.uniform(260, 1200)
            w, h = rng.uniform(30, 120), rng.uniform(16, 60)
            c.save()
            c.translate(x, y)
            c.rotate(rng.uniform(0, 180))
            c.drawRect(R(-w / 2, -h / 2, w, h), P(rng.choice(["#111111", "#1C1917", "#27272A", "#3F3F46"])))
            c.restore()
        ok = prog(t, T["orange2"] - 0.3, T["orange2"] + 0.2)
        recorder(c, 600, 760, 0.4, t, col=1.0, rot=-24, soot=0.4, glow=0.8 * ok)
        c.restore()
        sk = prog(t, T["searchers"] - 0.3, T["searchers"] + 0.4)          # searchers' torches sweep
        for j, (x0, y0) in enumerate(((150, 1150), (930, 1150), (120, 380))):
            ang = math.radians(-50 + j * 70 + 20 * math.sin(t * 1.3 + j))
            tx_, ty_ = 600 + 260 * math.cos(ang + t * 0.4), 760 + 220 * math.sin(ang + t * 0.4)
            ln = prog(t, T["find"], T["stands1"])
            tx_, ty_ = lerp(tx_, 600, ln), lerp(ty_, 760, ln)
            c.drawCircle(tx_, ty_, 110, P("#FEF3C7", 0.18 * sk, blur=20))
            c.drawLine(x0, y0, tx_, ty_, P("#FEF3C7", 0.12 * sk, stroke=60, blur=12))
        rk = prog(t, T["stands1"] - 0.2, T["stands1"] + 0.3)
        if rk > 0:
            for j in range(2):
                u = (t * 0.8 + j * 0.5) % 1.0
                c.drawCircle(600, 760, 90 + u * 200, P(ORANGE[0], rk * (1 - u), stroke=8))
        self.floor(c, "#2B271F")

    def ui_field(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "find", T["searchers"] - 0.1, T["orange2"] - 0.2, accent=HILITE, size=48)
        self.chip(540, 300, "spot", T["orange2"] - 0.2, s("stat") - 0.1, accent=ORANGE[0], size=52)

    # ------------------------------------------------------------------ set: lab50 (stat)
    def draw_lab50(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (260, 260), 0.45, 0.35
        room(c, 0, 0, W, 1260, wall="#3F4A3C", floor="#4A3B2C", t=t, lamp=True)
        c.drawRect(R(80, 900, 920, 40), P("#6B4F35"))                      # the bench
        c.drawRect(R(120, 940, 30, 300), P("#4B3726"))
        c.drawRect(R(930, 940, 30, 300), P("#4B3726"))
        c.drawRRect(rr(520, 740, 300, 160, 14), P("#57534E"))              # the first recorder: a box with a wire spool
        for sx in (600, 740):
            c.drawCircle(sx, 800, 46, P("#A8A29E"))
            c.drawCircle(sx, 800, 46, P("#44403C", 1, stroke=6))
            an = t * 4
            c.drawLine(sx, 800, sx + math.cos(an) * 40, 800 + math.sin(an) * 40, P("#44403C", 1, stroke=5))
        c.drawLine(600, 846, 740, 846, P("#D6D3D1", 1, stroke=3))
        person(c, 330, 1150, 360, "#E7E5E4", t, pose="point", face=1, skin="#E8B48A", hair="#3B2A20")
        jk = prog(t, T["s3"] - 0.4, T["s3"] + 0.3)
        if jk > 0:                                                         # a 1950s jet on the wall chart, a question mark
            c.drawRRect(rr(560, 330, 420, 300, 12), P("#F5F5F4", jk))
            jet(c, 770, 470, 0.4, t, a=jk)
            text(c, "?", 930, 610, 90, WARN, "Poppins-Black", a=jk)
        self.floor(c, "#4A3B2C")

    def ui_lab50(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.label(670, 760, 760, 690, "first", T["s2"], s("closer") - 0.1, accent=HILITE, size=34)

    # ------------------------------------------------------------------ set: couch (tag)
    def draw_couch(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (280, 300), 0.45, 0.3
        room(c, 0, 0, W, 1260, wall="#3B3550", floor="#5A4A3E", t=t, lamp=True)
        c.drawRRect(rr(100, 820, 880, 260, 50), P("#7C3AED"))                 # the couch
        c.drawRRect(rr(100, 700, 140, 380, 50), P("#6D28D9"))
        c.drawRRect(rr(840, 700, 140, 380, 50), P("#6D28D9"))
        pk = prog(t, T["paint1"] - 0.2, T["paint1"] + 0.4)
        for j in range(3):                                                    # cushions, one lifted
            lift = 0.0 if j != 1 else 60 * math.sin(clamp((t - s("tag")) * 2.0) * math.pi) * (1 - pk)
            c.drawRRect(rr(250 + j * 200, 760 - lift, 190, 120, 30), P("#8B5CF6"))
        remote(c, 560, 900, 0.6, k=pk, rot=78, a=1.0)
        if pk > 0:
            add_glow(c, 560, 900, 160, ORANGE[0], 0.6 * pk)
        hk = 1 - pk                                                           # a hand rummaging
        if hk > 0:
            hx = 640 + 60 * math.sin(t * 5)
            c.drawRRect(rr(hx - 40, 640, 80, 200, 36), P(SKIN, hk))
        self.floor(c, "#5A4A3E")

    def ui_couch(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "lost", s("tag"), T["paint1"] - 0.2, accent=WARN, size=48)
        self.chip(540, 300, "fixed", T["paint1"] - 0.2, self.duration + 1, accent=ORANGE[0], size=50)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.4, 70.0), -16), (T["box"], sfx.whoosh(0.5, False, 61), -10), (T["not"], sfx.tick(), -8),
              (T["orange1"], sfx.ding(), -8), (T["orange1"] + 0.1, sfx.sparkle(0.8, 10, 62), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["answers"], sfx.charge_up(0.6), -12),
               (T["why1"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["tail"], sfx.pop(65), -6),
               (T["least1"], sfx.ding(), -8), (T["least1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 66), -6), (T["crash"], sfx.snap(67), -4),
               (T["crash"] + 0.05, sfx.thud(0.5, 68), -6), (T["weight1"], sfx.alarm(2, 820.0), -14)]
        ev += [(T["steel"], sfx.clank(300.0, 0.6, 69), -8), (T["cannon1"], boom(1.2, 70), -10),
               (T["cannon1"] + 0.25, sfx.thunk(71), -6), (T["cannon1"] + 0.6, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 72), -6), (T["fire"], sfx.sizzle(1.2, 73), -10),
               (T["lava1"], sfx.alarm(2, 760.0), -14)]
        ev += [(T["thick"], sfx.thud(0.4, 74), -10), (T["thermos1"], sfx.pop(75), -6), (T["hour1"], sfx.ding(), -8),
               (T["hour1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 76), -6), (T["sea"], sfx.hiss(0.8, 77), -12),
               (T["sinks1"], sfx.womp(), -10)]
        ev += [(T["beacon"], sfx.click(78), -8)]
        ev += [(T["water"] + 0.3 + k * 1.0, sfx.beep(2400.0, 0.08), -14) for k in range(4)]
        ev += [(T["month1"], sfx.ding(), -8), (T["month1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["searchers"], sfx.whirr(1.0, 140.0, 200.0, 95), -16),
               (T["stands1"], sfx.ding(), -6), (T["stands1"] + 0.2, sfx.sparkle(1.0, 12, 96), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 97), -6),
               (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["easy"], sfx.creak(0.6, 105), -12),
               (T["paint1"], sfx.pop(106), -4), (T["paint1"] + 0.1, sfx.sparkle(0.8, 10, 107), -8)]
        return ev


NAME = "blackbox"
EPISODE = BlackBox
