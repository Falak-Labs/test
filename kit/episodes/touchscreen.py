"""Episode 125 - the touchscreen (projected capacitive: a grid of transparent electrodes in rows and columns under the
glass holds a small electric field; a finger, salty and wet and so a conductor, takes a little of the charge where it
touches, and the controller, scanning every crossing many times a second, finds the spot; each crossing is measured on
its own, so two touches show as two points (pinch to zoom); older resistive screens needed pressure and read one touch;
wool and leather are insulators, so touchscreen gloves sew conductive metal-coated thread into the fingertips; in the
winter of 2010 people in South Korea tapped their phones with snack sausages; TED-Ed "Why a sausage can do what your
gloves cannot", Wikipedia "Touchscreen").  v2 look, look-3 finish. A plain phone, no brand or logo, hands only.

Sets: phone (hook: a sausage taps an app and it opens, a woolly glove taps and nothing happens; cta; closer, for the
cover), glass (break1: the glass seen edge on, a finger presses, a level shows it does not bend), grid (fix1: the
layers lift apart, a grid of wires glowing with charge; break2: one glowing sheet, "where?"; fix2: rows and columns, a
chip checks crossing after crossing and finds the finger), old (break3: an old screen of two sheets pressed by a stylus,
two fingers give one wrong dot; fix3: the grid sees two spots and a photo zooms), glove (break4: a wool glove on the
grid, nothing; fix4: a touchscreen glove with silver thread in its tip, a ripple), circuit (reveal: the screen cut
across, the field bends into a salty, wet finger and the charge drains there), snow (stat: winter, a sausage taps a
phone), call (tag: a cheek presses mute in the middle of a call).
"""
from v2_base import *  # noqa: F401,F403
from phone import phone, finger  # noqa: E402

CYAN = "#22D3EE"
VIOLET = "#A78BFA"
GOLD = "#FACC15"
SAUS = ("#E07A5F", "#B5513A", "#F4A589")
WOOL = ("#DC2626", "#991B1B", "#F87171")
SKIN = ("#E8B48A", "#C68E62", "#F3CBA5")


def sausage(c, x, y, s, ang=0.0, a=1.0):
    """A cooked sausage, centre (x, y), pointing along ang degrees (its tip at +x)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-150, -36, 300, 72, 36), P("#000000", 0.35 * a, blur=10))
    c.drawRRect(rr(-150, -36, 300, 72, 36), lin_paint(0, -36, 0, 36, [SAUS[2], SAUS[0], SAUS[1]], a=a))
    for j in range(5):
        c.drawLine(-100 + j * 50, -26, -88 + j * 50, -8, P(SAUS[1], 0.6 * a, stroke=4))
    c.drawRRect(rr(-120, -26, 200, 10, 5), P("#FFFFFF", 0.25 * a))
    c.restore()


def wool_finger(c, x, y, s, ang=-30.0, a=1.0, smart=0.0, t=0.0):
    """A finger in a knitted wool glove, tip at (x, y); smart 0..1 sews silver thread into the tip."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-46, -8, 92, 440, 46), P("#000000", 0.3 * a, blur=12))
    c.drawRRect(rr(-46, -8, 92, 440, 46), lin_paint(-46, 0, 46, 0, [WOOL[1], WOOL[0], WOOL[1]], a=a))
    for j in range(16):
        yy = 16 + j * 26
        c.drawArc(R(-40, yy - 8, 40, 16), 0, 180, False, P(WOOL[2], 0.5 * a, stroke=4))
        c.drawArc(R(0, yy - 8, 40, 16), 0, 180, False, P(WOOL[2], 0.5 * a, stroke=4))
    if smart > 0:
        c.drawRRect(rr(-46, -8, 92, 80, 40), lin_paint(-46, 0, 46, 0, ["#94A3B8", "#F1F5F9", "#94A3B8"], a=a * smart))
        for j in range(5):
            c.drawLine(-36 + j * 18, 0, -30 + j * 18, 70, P("#CBD5E1", a * smart, stroke=3))
        add_glow(c, 0, 20, 70, "#E2E8F0", 0.5 * smart * (0.7 + 0.3 * math.sin(t * 8)))
    c.restore()


def ripple(c, x, y, t, t0, col=CYAN, n=2, a=1.0):
    if t < t0:
        return
    for j in range(n):
        u = ((t - t0) * 1.4 + j / n) % 1.0
        c.drawCircle(x, y, 20 + u * 150, P(col, a * (1 - u) * 0.9, stroke=6))
    add_glow(c, x, y, 80, col, 0.5 * a)


class Sheet:
    """A flat layer seen from above at an angle: a parallelogram centred at (cx, cy), width w, depth d, skew k."""
    def __init__(self, cx, cy, w, d, k=0.45):
        self.cx, self.cy, self.w, self.d, self.k = cx, cy, w, d, k

    def pt(self, u, v):
        """u 0..1 left to right, v 0..1 back to front."""
        x0 = self.cx - self.w / 2 + self.d * self.k * (0.5 - v)
        return x0 + u * self.w, self.cy - self.d / 2 + v * self.d

    def path(self):
        p = skia.Path()
        for i, (u, v) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            x, y = self.pt(u, v)
            if i == 0:
                p.moveTo(x, y)
            else:
                p.lineTo(x, y)
        p.close()
        return p


class Touchscreen(EpisodeV2):
    BUILD_NO = 125
    LOOK = 3
    FIRST_SET = "phone"
    CLEAR = "#0B1020"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    NX, NY = 7, 9
    TITLE = {"en": "TOUCHSCREEN", "ar_sa": "شاشة اللمس"}
    EMPH = {"en": ["SCREEN", "SAUSAGE", "GLOVE", "GLASS", "FINGER", "GRID", "INVISIBLE", "WIRES", "CHARGE", "EXACTLY",
                   "WHERE", "ROWS", "COLUMNS", "CHIP", "CROSSING", "PRESS", "ONE", "TWO", "SPOTS", "PINCH", "ZOOM",
                   "WOOL", "BLOCK", "ELECTRICITY", "METAL", "THREADS", "FOLLOW", "GPS", "CIRCUIT", "SALTY", "WET",
                   "PULLS", "KOREA", "2010", "SAUSAGES", "CONGRATS", "YOURSELF", "CHEEK", "MUTING"],
            "ar_sa": ["شاشة", "بالسجق", "بالقفاز", "الزجاج", "بإصبعك", "شبكة", "تنشاف", "شحنة", "بالضبط", "وين",
                      "صفوف", "وأعمدة", "وشريحة", "تقاطع", "ضغطة", "واحد", "نقطتين", "تكبّر", "الصوف", "يوقفها",
                      "الكهربا", "معدن", "تابعنا", "الجي", "إصبعك", "الدائرة", "ملح", "وموية", "فيسحب", "كوريا",
                      "ألفين", "مبروك", "بنفسك", "خدّك", "يسكّت"]}
    KEYS = {"ar_sa": {
        ("hook", "SCREEN"): "شاشه", ("hook", "SAUSAGE"): "سجق", ("hook", "GLOVE"): "قفاز",
        ("break1", "TAPPING"): "الزجاج", ("break1", "BEND"): "يتحرك", ("break1", "FINGER"): "اصبعك",
        ("fix1", "GRID"): "شبكه", ("fix1", "INVISIBLE"): "تنشاف", ("fix1", "CHARGE"): "شحنه",
        ("break2", "EXACTLY"): "بالضبط", ("break2", "WHERE"): "وين", ("break2", "TOUCHED"): "لمست",
        ("fix2", "ROWS"): "صفوف", ("fix2", "COLUMNS"): "اعمده", ("fix2", "CHIP"): "شريحه", ("fix2", "CROSSING"): "تقاطع",
        ("break3", "OLDER"): "القديمه", ("break3", "PRESS"): "ضغطه", ("break3", "ONE"): "واحد",
        ("fix3", "GRID"): "الشبكه", ("fix3", "TWO"): "نقطتين", ("fix3", "PINCH"): "تكبر",
        ("break4", "WOOL"): "الصوف", ("break4", "BLOCK"): "يوقفها", ("break4", "ELECTRICITY"): "الكهربا",
        ("fix4", "GLOVES"): "قفازات", ("fix4", "METAL"): "معدن", ("fix4", "FINGERTIPS"): "اطراف",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "GPS"): "الجي",
        ("reveal", "FINGER"): "اصبعك", ("reveal", "CIRCUIT"): "الدايره", ("reveal", "SALTY"): "ملح",
        ("reveal", "PULLS"): "فيسحب",
        ("stat", "KOREA"): "كوريا", ("stat", "2010"): "الفين", ("stat", "SAUSAGES"): "سجق",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "CHEEK"): "خدك", ("tag", "MUTING"): "يسكت", ("tag", "CALLS"): "المكالمه"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: GPS, how your phone finds you"),
                   "stat": [("2010", "SOUTH KOREA"), ("1", "SNACK SAUSAGE"), ("=", "AS GOOD AS A FINGER")],
                   "L": {"works": "SAUSAGE: WORKS", "nope": "WARM GLOVE: NOTHING", "nobend": "THE GLASS DOESN'T BEND",
                         "how": "HOW DOES IT FEEL YOU?", "glass": "GLASS", "grid": "A GRID OF INVISIBLE WIRES",
                         "charge": "A TINY ELECTRIC CHARGE", "where": "WHERE EXACTLY?", "rows": "ROWS",
                         "cols": "COLUMNS", "chip": "A CHIP CHECKS EVERY CROSSING", "found": "FOUND YOU",
                         "old": "OLDER SCREENS", "press": "PRESS HARD", "onefinger": "ONE FINGER AT A TIME",
                         "wrong": "WRONG SPOT", "two": "TWO FINGERS = TWO SPOTS", "pinch": "PINCH TO ZOOM",
                         "wool": "WOOL GLOVE", "block": "WOOL DOESN'T CARRY ELECTRICITY",
                         "thread": "METAL THREADS IN THE TIP", "works2": "IT WORKS", "part": "PART OF THE CIRCUIT",
                         "salty": "SALTY + WET", "pulls": "PULLS CHARGE AWAY", "name": "A TOUCHSCREEN",
                         "mute": "MUTED", "cheek": "YOUR CHEEK"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الجي بي إس"),
                      "stat": [("2010", "كوريا الجنوبية"), ("1", "سجق"), ("=", "مثل الإصبع")],
                      "L": {"works": "السجق: يشتغل", "nope": "القفاز: ولا شي", "nobend": "الزجاج ما يتحرك",
                            "how": "كيف تحس بإصبعك؟", "glass": "زجاج", "grid": "شبكة أسلاك ما تنشاف",
                            "charge": "شحنة كهربا صغيرة", "where": "وين بالضبط؟", "rows": "صفوف",
                            "cols": "أعمدة", "chip": "شريحة تفحص كل تقاطع", "found": "لقيتك",
                            "old": "الشاشات القديمة", "press": "ضغطة قوية", "onefinger": "إصبع واحد بس",
                            "wrong": "مكان غلط", "two": "إصبعين = نقطتين", "pinch": "تكبير الصورة",
                            "wool": "قفاز صوف", "block": "الصوف ما يوصّل الكهربا",
                            "thread": "خيوط معدن في الطرف", "works2": "اشتغلت", "part": "جزء من الدائرة",
                            "salty": "ملح + موية", "pulls": "يسحب شوية شحنة", "name": "شاشة اللمس",
                            "mute": "انكتم الصوت", "cheek": "خدّك"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "screen": ("hook", "SCREEN", 0.15), "sausage": ("hook", "SAUSAGE", 0.4), "glove": ("hook", "GLOVE", 0.9),
            "tap": ("break1", "TAPPING", 0.1), "bend": ("break1", "BEND", 0.3), "finger": ("break1", "FINGER", 0.9),
            "grid": ("fix1", "GRID", 0.3), "invisible": ("fix1", "INVISIBLE", 0.5), "charge": ("fix1", "CHARGE", 0.9),
            "exactly": ("break2", "EXACTLY", 0.3), "where": ("break2", "WHERE", 0.45), "touched": ("break2", "TOUCHED", 0.6),
            "rows": ("fix2", "ROWS", 0.25), "columns": ("fix2", "COLUMNS", 0.4), "chip": ("fix2", "CHIP", 0.55),
            "crossing": ("fix2", "CROSSING", 0.75),
            "older": ("break3", "OLDER", 0.05), "press": ("break3", "PRESS", 0.35), "one": ("break3", "ONE", 0.7),
            "grid3": ("fix3", "GRID", 0.05), "two": ("fix3", "TWO", 0.4), "pinch": ("fix3", "PINCH", 0.85),
            "wool": ("break4", "WOOL", 0.1), "block": ("break4", "BLOCK", 0.35), "elec": ("break4", "ELECTRICITY", 0.9),
            "gloves": ("fix4", "GLOVES", 0.2), "metal": ("fix4", "METAL", 0.5), "tips": ("fix4", "FINGERTIPS", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "gps": ("cta", "GPS", 0.5),
            "finger2": ("reveal", "FINGER", 0.05), "circuit": ("reveal", "CIRCUIT", 0.3), "salty": ("reveal", "SALTY", 0.55),
            "pulls": ("reveal", "PULLS", 0.8),
            "s1": ("stat", "KOREA", 0.1), "s2": ("stat", "2010", 0.3), "s3": ("stat", "SAUSAGES", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "cheek": ("tag", "CHEEK", 0.4), "muting": ("tag", "MUTING", 0.7), "calls": ("tag", "CALLS", 0.9)})
        T["glove1"] = max(T["glove"], T["sausage"] + 0.6)
        T["finger1"] = max(T["finger"], T["bend"] + 0.5)
        T["charge1"] = max(T["charge"], T["grid"] + 0.5)
        T["where1"] = max(T["where"], s("break2") + 0.3)
        T["crossing1"] = max(T["crossing"], T["rows"] + 0.8)
        T["one1"] = max(T["one"], T["press"] + 0.5)
        T["pinch1"] = max(T["pinch"], T["two"] + 0.5)
        T["block1"] = max(T["block"], T["wool"] + 0.3)
        T["tips1"] = max(T["tips"], T["metal"] + 0.4)
        T["pulls1"] = max(T["pulls"], T["salty"] + 0.4)
        T["s1"] = min(T["s1"], T["s2"] - 0.3)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["muting1"] = max(T["muting"], T["cheek"] + 0.4)
        self.cut(s("break1") - 0.12, "glass", 1)
        self.cut(s("fix1") - 0.12, "grid", -1)
        self.cut(s("break3") - 0.12, "old", 1)
        self.cut(s("break4") - 0.12, "glove", -1)
        self.cut(s("cta") - 0.12, "phone", 1)
        self.cut(s("reveal") - 0.12, "circuit", -1)
        self.cut(s("stat") - 0.12, "snow", 1)
        self.cut(s("closer") - 0.12, "phone", -1)
        self.cut(s("tag") - 0.2, "call", 1)
        self.spans = [(T["finger1"], T["charge1"]), (T["where1"], T["crossing1"]), (T["one1"], T["pinch1"]),
                      (T["block1"], T["tips1"])]
        self.shakes = [(T["sausage"] + 0.3, 0.3, 5), (T["glove1"], 0.3, 5), (T["finger1"], 0.3, 5),
                       (T["charge1"], 0.25, 4), (T["where1"], 0.3, 5), (T["crossing1"], 0.3, 5), (T["one1"], 0.3, 5),
                       (T["pinch1"], 0.25, 4), (T["block1"], 0.3, 5), (T["tips1"], 0.25, 4), (T["pulls1"], 0.35, 6),
                       (s("closer") + 0.2, 0.3, 5), (T["muting1"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1E1B4B", "#0B1020"])

    def floor(self, c, top="#1E1B4B"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#03040A"]))

    def studio(self, c, a="#1E1B4B", b="#312E81"):
        vrect(c, 0, 0, W, 1260, ["#0B1020", a, b], [0.0, 0.55, 1.0])
        add_glow(c, 540, 700, 520, "#6366F1", 0.25)

    def grid_on(self, c, sh, t, lit=1.0, scan=None, hits=(), cols=True, rows=True, a=1.0, drain=None):
        """Rows and columns of wires on a Sheet, charge dots along them; hits = [(u, v, k)] lit crossings."""
        for i in range(self.NX):
            u = (i + 0.5) / self.NX
            if cols:
                x0, y0 = sh.pt(u, 0)
                x1, y1 = sh.pt(u, 1)
                c.drawLine(x0, y0, x1, y1, P(CYAN, 0.8 * a, stroke=4))
        for j in range(self.NY):
            v = (j + 0.5) / self.NY
            if rows:
                x0, y0 = sh.pt(0, v)
                x1, y1 = sh.pt(1, v)
                c.drawLine(x0, y0, x1, y1, P(VIOLET, 0.8 * a, stroke=4))
        if lit > 0:
            for i in range(self.NX):
                for j in range(self.NY):
                    u, v = (i + 0.5) / self.NX, (j + 0.5) / self.NY
                    x, y = sh.pt(u, v)
                    k = 1.0
                    if drain:
                        du, dv, dk = drain
                        k = 1 - dk * clamp(1 - math.hypot(u - du, (v - dv) * 0.8) * 4)
                    c.drawCircle(x, y, 6, P("#E0F2FE", lit * a * (0.5 + 0.5 * math.sin(t * 5 + i + j)) * k))
        if scan is not None:
            n = self.NX * self.NY
            idx = int(scan * n) % n
            i, j = idx % self.NX, idx // self.NX
            x, y = sh.pt((i + 0.5) / self.NX, (j + 0.5) / self.NY)
            c.drawCircle(x, y, 16, P(GOLD, 0.9 * a, stroke=4))
        for (u, v, k) in hits:
            if k > 0:
                x, y = sh.pt(u, v)
                add_glow(c, x, y, 70, GOLD, 0.8 * k * a)
                c.drawCircle(x, y, 14, P(GOLD, k * a))

    # ------------------------------------------------------------------ set: phone (hook, cta, closer)
    def draw_phone(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        warm = 1.0 if ph == "closer" else 0.0
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.4, 0.25
        self.studio(c, mix("#1E1B4B", "#3B1F2B", warm), mix("#312E81", "#5B2333", warm))
        px, py, h = 540, 760, 900
        if ph == "hook":
            tap1 = T["sausage"] + 0.25
            phone(c, px, py, h, t, content="apps", hi=5 if t > tap1 else -1)
            sx = lerp(980, 700, e_io(prog(t, 0.0, tap1)))                # the sausage comes in and taps
            sy = lerp(1100, 700, e_io(prog(t, 0.0, tap1)))
            back = prog(t, tap1 + 0.3, T["glove1"] - 0.3)
            sausage(c, lerp(sx, 1150, e_in(back)) + 140, lerp(sy, 900, e_in(back)) + 50, 1.0, ang=200, a=1 - back)
            if t > tap1:
                ripple(c, 591, 696, t, tap1, CYAN, a=1 - prog(t, T["glove1"] - 0.4, T["glove1"]))
            gk = e_io(prog(t, T["glove"] - 0.6, T["glove1"]))             # then a woolly glove: nothing
            if gk > 0:
                wool_finger(c, lerp(900, 452, gk), lerp(1300, 900, gk), 1.0, ang=-30, a=1.0)
            xk = prog(t, T["glove1"] + 0.05, T["glove1"] + 0.3)
            if xk > 0:
                c.drawLine(390, 840, 520, 970, P(WARN, xk, stroke=14))
                c.drawLine(520, 840, 390, 970, P(WARN, xk, stroke=14))
            self.ui["tap"] = (591, 696)
        elif ph == "cta":
            phone(c, px, py, h, t, content="map", glow=0.3)
        else:                                                            # closer: grid glowing under a touch
            phone(c, px, py - 60, h * 0.98, t, content="apps", grid=0.55 + 0.15 * math.sin(t * 3), glow=0.6, hi=5)
            finger(c, 600, 640, 1.0, ang=-28)
            ripple(c, 600, 640, t, s("closer") - 0.1, GOLD, n=3)
        self.floor(c, mix("#1E1B4B", "#3B1F2B", warm))

    def ui_phone(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 300, "works", T["sausage"] + 0.3, T["glove1"] - 0.1, accent=GOOD, size=46)
            self.chip(540, 300, "nope", T["glove1"] - 0.1, s("break1") + 0.1, accent=WARN, size=46)
        elif ph == "closer":
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=GOLD, size=52)

    # ------------------------------------------------------------------ set: glass (break1)
    def draw_glass(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.35, 0.25
        self.studio(c)
        c.drawRect(R(80, 760, 920, 60), lin_paint(0, 760, 0, 820, ["#BAE6FD", "#7DD3FC"], a=0.55))   # the glass edge on
        c.drawLine(80, 760, 1000, 760, P("#F0F9FF", 0.9, stroke=4))
        c.drawRect(R(80, 820, 920, 120), P("#111827"))                 # the phone beneath
        press = 0.5 + 0.5 * math.sin((t - s("break1")) * 7)
        fk = prog(t, s("break1"), T["bend"])
        finger(c, 560, lerp(560, 758 - 2 * press, e_io(fk)), 1.25, ang=168)
        lk = prog(t, T["bend"] - 0.2, T["bend"] + 0.3)                  # a level on the glass: the bubble sits still
        if lk > 0:
            c.drawRRect(rr(160, 690, 260, 56, 20), P("#FDE68A", lk))
            c.drawRRect(rr(176, 700, 228, 36, 16), P("#D9F99D", lk))
            c.drawCircle(290, 718, 14, P("#F8FAFC", lk))
            c.drawLine(276, 700, 276, 736, P("#1F2937", lk, stroke=3))
            c.drawLine(304, 700, 304, 736, P("#1F2937", lk, stroke=3))
        qk = prog(t, T["finger1"] - 0.2, T["finger1"] + 0.3)
        if qk > 0:
            text(c, "?", 800, 640, 220 * e_back(qk), CYAN, "Poppins-Black", a=qk)
        self.floor(c)

    def ui_glass(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "nobend", T["bend"] - 0.1, T["finger1"] - 0.1, accent=CYAN, size=44)
        self.chip(540, 300, "how", T["finger1"] - 0.1, s("fix1") - 0.12, accent=GOLD, size=50)
        self.badge("alert", T["finger1"], s("fix1") - 0.2, x=920, y=1080)

    # ------------------------------------------------------------------ set: grid (fix1, break2, fix2)
    def draw_grid(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.4, 0.3
        self.studio(c)
        lift = e_io(prog(t, s("fix1"), T["grid"] + 0.3)) if ph == "fix1" else 1.0
        base = Sheet(520, 940, 640, 330)                                   # the wire grid
        top = Sheet(520, lerp(940, 690, lift), 640, 330)                   # the glass, lifted above it
        c.drawPath(base.path(), P("#0F172A"))
        u0, v0 = 0.64, 0.42                                                # where the finger touches
        if ph == "fix1":
            ck = prog(t, T["charge1"] - 0.3, T["charge1"] + 0.3)
            gk = prog(t, T["grid"] - 0.2, T["invisible"] + 0.2)
            self.grid_on(c, base, t, lit=ck, a=gk)
            if ck > 0:
                add_glow(c, 520, 940, 380, CYAN, 0.25 * ck)
        elif ph == "break2":
            wk = prog(t, s("break2"), T["where1"])
            c.drawPath(base.path(), P(CYAN, 0.35 + 0.25 * wk))            # one big sheet of charge: glows everywhere
            add_glow(c, 520, 940, 420, CYAN, 0.4 * wk)
        else:
            rk = prog(t, T["rows"] - 0.3, T["rows"] + 0.2)
            ck_ = prog(t, T["columns"] - 0.3, T["columns"] + 0.2)
            scanning = T["chip"] - 0.1 <= t < T["crossing1"] + 0.2
            sc = prog(t, T["chip"] - 0.1, T["crossing1"] + 0.2) if scanning else None
            hit = prog(t, T["crossing1"] + 0.1, T["crossing1"] + 0.4)
            self.grid_on(c, base, t, lit=1.0, rows=rk > 0, cols=ck_ > 0, a=max(rk, ck_), scan=sc,
                         hits=[(u0 - 0.5 / self.NX + 0.5 / self.NX, v0, hit)])
            bx, by = base.pt(1.0, 1.0)                                     # the chip at the corner, wired in
            c.drawRRect(rr(bx - 10, by + 30, 150, 90, 14), P("#111827"))
            c.drawRRect(rr(bx + 6, by + 44, 118, 62, 10), P("#10B981", 0.4 + 0.6 * prog(t, T["chip"] - 0.2, T["chip"] + 0.2)))
            c.drawLine(bx, by, bx + 40, by + 30, P("#10B981", 1, stroke=4))
            self.ui["chip"] = (bx + 65, by + 75)
        c.drawPath(top.path(), P("#BAE6FD", 0.18))                         # the glass
        c.drawPath(top.path(), P("#E0F2FE", 0.7, stroke=3))
        fx_, fy_ = top.pt(u0, v0)
        if ph != "fix1" or t > T["grid"]:
            finger(c, fx_, fy_, 1.0, ang=-30)
            if ph == "fix2":
                gx, gy = base.pt(u0, v0)
                c.drawLine(fx_, fy_, gx, gy, P(GOLD, 0.6 * prog(t, T["crossing1"], T["crossing1"] + 0.3), stroke=3))
        if ph == "break2":
            qk = prog(t, T["where1"] - 0.2, T["where1"] + 0.3)
            if qk > 0:
                for j, (u, v) in enumerate(((0.2, 0.3), (0.8, 0.7), (0.35, 0.8), (0.75, 0.2))):
                    x, y = base.pt(u, v)
                    text(c, "?", x, y + 20, 70, GOLD, "Poppins-Black", a=qk * (0.6 + 0.4 * math.sin(t * 6 + j)))
        self.ui["base"] = base.pt(0.1, 0.9)
        self.ui["glass"] = top.pt(0.12, 0.1)
        self.floor(c)

    def ui_grid(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        gx, gy = self.ui.get("glass", (290, 560))
        bx, by = self.ui.get("base", (260, 1040))
        if ph == "fix1":
            self.label(gx, gy, 300, 420, "glass", s("fix1") + 0.2, T["grid"], accent="#E0F2FE", size=38)
            self.label(bx, by, 360, 1160, "grid", T["grid"] - 0.1, s("break2") - 0.12, accent=CYAN, size=36)
            self.chip(540, 300, "charge", T["charge1"] - 0.2, s("break2") - 0.12, accent=CYAN, size=44)
            self.badge("check", T["charge1"] + 0.2, s("break2") - 0.15, x=920, y=420)
        elif ph == "break2":
            self.chip(540, 300, "where", T["where1"] - 0.2, s("fix2") - 0.12, accent=GOLD, size=54)
            self.badge("alert", T["where1"], s("fix2") - 0.2, x=920, y=420)
            self.red(T["where1"], 1.0)
        else:
            self.chip(260, 1160, "rows", T["rows"] - 0.1, s("break3") - 0.12, accent=VIOLET, size=34)
            self.chip(520, 1160, "cols", T["columns"] - 0.1, s("break3") - 0.12, accent=CYAN, size=34)
            self.chip(540, 300, "chip", T["chip"] - 0.1, T["crossing1"] + 0.2, accent="#10B981", size=40)
            self.chip(540, 300, "found", T["crossing1"] + 0.2, s("break3") - 0.12, accent=GOLD, size=50)
            self.badge("check", T["crossing1"] + 0.3, s("break3") - 0.15, x=920, y=420)

    # ------------------------------------------------------------------ set: old (break3, fix3)
    def draw_old(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.35, 0.25
        self.studio(c, "#1F2937", "#374151")
        if ph == "break3":
            c.drawRRect(rr(140, 520, 800, 600, 40), P("#57534E"))             # an old gadget with a grey screen
            c.drawRect(R(200, 580, 680, 480), P("#A8B5A2"))
            dent = prog(t, T["press"] - 0.2, T["press"] + 0.2) * (1 - prog(t, T["one"] - 0.4, T["one"] - 0.1))
            sx, sy = 420, 800
            c.drawLine(sx + 200, sy - 320, sx, sy - 10 * dent, P("#1F2937", 1, stroke=16))   # the stylus
            if dent > 0:
                c.drawCircle(sx, sy, 60 * dent, P("#000000", 0.18 * dent, blur=10))
                for k in range(3):
                    c.drawCircle(sx, sy, 30 + 30 * k * dent, P("#57534E", 0.4 * dent, stroke=3))
            ok = prog(t, T["one1"] - 0.3, T["one1"] + 0.2)
            if ok > 0:                                                         # two fingers, one wrong dot between them
                finger(c, 330, 880, 0.9, ang=-20, a=ok)
                finger(c, 720, 760, 0.9, ang=-40, a=ok)
                c.drawCircle(525, 820, 26, P(WARN, ok))
                add_glow(c, 525, 820, 80, WARN, 0.6 * ok)
            self.ui["dot"] = (525, 820)
        else:                                                                  # fix3: the new screen sees both, zooms
            pk = e_io(prog(t, T["pinch1"] - 0.3, T["pinch1"] + 0.6))
            gap = lerp(120, 300, pk)
            phone(c, 540, 760, 900, t, content="map", grid=0.5)
            for sgn in (-1, 1):
                fx_, fy_ = 540 + sgn * gap * 0.55, 720 - sgn * gap * 0.35
                finger(c, fx_, fy_, 0.85, ang=-30 + sgn * 18)
                add_glow(c, fx_, fy_, 60, GOLD, 0.8 * prog(t, T["two"] - 0.2, T["two"] + 0.2))
                c.drawCircle(fx_, fy_, 12, P(GOLD, prog(t, T["two"] - 0.2, T["two"] + 0.2)))
            if pk > 0:
                for sgn in (-1, 1):
                    x0, y0 = 540 + sgn * 70, 720 - sgn * 45
                    x1, y1 = 540 + sgn * gap * 0.55, 720 - sgn * gap * 0.35
                    c.drawLine(x0, y0, x1, y1, P("#FFFFFF", 0.7 * pk, stroke=6))
        self.floor(c, "#1F2937")

    def ui_old(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 300, "old", s("break3"), T["press"] - 0.1, accent="#A8A29E", size=46)
            self.chip(540, 300, "press", T["press"] - 0.1, T["one1"] - 0.2, accent=HILITE, size=46)
            self.chip(540, 300, "onefinger", T["one1"] - 0.2, s("fix3") - 0.12, accent=WARN, size=44)
            dx, dy = self.ui.get("dot", (525, 820))
            self.label(dx, dy, 700, 1170, "wrong", T["one1"], s("fix3") - 0.12, accent=WARN, size=34)
            self.badge("alert", T["one1"], s("fix3") - 0.2, x=920, y=420)
            self.red(T["one1"], 1.0)
        else:
            self.chip(540, 300, "two", T["two"] - 0.1, T["pinch1"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 300, "pinch", T["pinch1"] - 0.1, s("break4") - 0.12, accent=GOOD, size=50)
            self.badge("check", T["pinch1"] + 0.2, s("break4") - 0.15, x=920, y=1120)

    # ------------------------------------------------------------------ set: glove (break4, fix4)
    def draw_glove(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.4, 0.3
        self.studio(c, "#1E1B4B", "#3B0764")
        base = Sheet(540, 940, 700, 360)
        c.drawPath(base.path(), P("#0F172A"))
        u0, v0 = 0.5, 0.45
        fx_, fy_ = base.pt(u0, v0)
        if ph == "break4":
            self.grid_on(c, base, t, lit=1.0)
            gk = e_io(prog(t, s("break4"), T["wool"] + 0.3))
            wool_finger(c, fx_, lerp(fy_ - 300, fy_, gk), 1.1, ang=-26)
            bk = prog(t, T["block1"] - 0.2, T["block1"] + 0.3)
            if bk > 0:                                                    # a wall of wool: the charge stays put
                c.drawCircle(fx_, fy_, 60, P(WARN, bk, stroke=8))
                c.drawLine(fx_ - 42, fy_ - 42, fx_ + 42, fy_ + 42, P(WARN, bk, stroke=8))
        else:
            sk = prog(t, T["metal"] - 0.3, T["metal"] + 0.3)
            hit = prog(t, T["tips1"] - 0.2, T["tips1"] + 0.2)
            self.grid_on(c, base, t, lit=1.0, hits=[(u0, v0, hit)], drain=(u0, v0, hit))
            wool_finger(c, fx_, fy_, 1.1, ang=-26, smart=sk, t=t)
            if hit > 0:
                ripple(c, fx_, fy_, t, T["tips1"], GOLD, n=2, a=hit)
        self.ui["tip"] = (fx_, fy_)
        self.floor(c)

    def ui_glove(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        tx_, ty_ = self.ui.get("tip", (540, 900))
        if ph == "break4":
            self.label(tx_ + 60, ty_ + 120, 300, 1170, "wool", T["wool"], T["block1"], accent=WOOL[0], size=38)
            self.chip(540, 300, "block", T["block1"] - 0.1, s("fix4") - 0.12, accent=WARN, size=38)
            self.badge("alert", T["block1"], s("fix4") - 0.2, x=920, y=420)
            self.red(T["block1"], 1.0)
        else:
            self.label(tx_ + 30, ty_ + 40, 330, 1170, "thread", T["metal"] - 0.1, s("cta") - 0.12, accent="#E2E8F0", size=36)
            self.chip(540, 300, "works2", T["tips1"] - 0.1, s("cta") - 0.12, accent=GOOD, size=50)
            self.badge("check", T["tips1"], s("cta") - 0.15, x=920, y=420)

    # ------------------------------------------------------------------ set: circuit (reveal)
    def draw_circuit(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.45, 0.3
        self.studio(c, "#0F172A", "#1E1B4B")
        c.drawRect(R(60, 860, 960, 70), lin_paint(0, 860, 0, 930, ["#BAE6FD", "#7DD3FC"], a=0.45))   # the glass, cut across
        c.drawLine(60, 860, 1020, 860, P("#F0F9FF", 0.9, stroke=3))
        c.drawRect(R(60, 930, 960, 220), P("#0F172A"))
        xs = [140 + i * 160 for i in range(6)]
        for x in xs:                                                           # wires seen end on
            c.drawRRect(rr(x - 40, 950, 80, 26, 8), P(CYAN))
            c.drawRRect(rr(x - 40 + 80, 1010, 80, 26, 8), P(VIOLET))
        fx_ = 540
        fk = e_io(prog(t, s("reveal") - 0.1, T["finger2"] + 0.4))
        tip_y = lerp(560, 856, fk)
        dk = prog(t, T["pulls1"] - 0.3, T["pulls1"] + 0.4)
        for i, x in enumerate(xs):                                             # field lines over the glass
            near = clamp(1 - abs(x + 40 - fx_) / 260)
            for k in range(3):
                hgt = 70 + k * 45
                pth = skia.Path()
                pth.moveTo(x, 950)
                bend = near * fk
                cx1, cy1 = lerp(x + 40, fx_, bend), lerp(950 - hgt * 2, tip_y + 20, bend)
                pth.quadTo(cx1, cy1, x + 80, 1010)
                c.drawPath(pth, P(CYAN, 0.55 * (1 - 0.6 * dk * near), stroke=3))
        c.save()                                                               # the finger, cut open: salt and water
        c.translate(fx_, tip_y)
        c.drawRRect(rr(-80, -620, 160, 640, 80), P(SKIN[1]))
        c.drawRRect(rr(-70, -610, 140, 620, 70), lin_paint(-70, 0, 70, 0, [SKIN[1], SKIN[2], SKIN[1]]))
        sk = prog(t, T["salty"] - 0.3, T["salty"] + 0.3)
        if sk > 0:
            rng = random.Random(3)
            for j in range(26):
                x, y = rng.uniform(-55, 55), rng.uniform(-560, -30)
                y += math.sin(t * 3 + j) * 6
                if j % 2:
                    c.drawCircle(x, y, 9, P("#F8FAFC", sk))                     # salt
                else:
                    c.drawCircle(x, y, 8, P("#38BDF8", sk))                     # water
        c.restore()
        if dk > 0:                                                             # charge drains up into the finger
            for j in range(10):
                u = (t * 1.2 + j / 10) % 1.0
                c.drawCircle(fx_ + math.sin(j * 2.3) * 40, lerp(960, tip_y - 200, u), 7, P(GOLD, dk * (1 - u)))
            add_glow(c, fx_, 900, 160, GOLD, 0.5 * dk)
        ck = prog(t, T["circuit"] - 0.2, T["circuit"] + 0.3)
        if ck > 0:                                                             # the loop: wire -> finger -> body
            pth = skia.Path()
            pth.moveTo(fx_ + 90, tip_y - 300)
            pth.cubicTo(fx_ + 360, tip_y - 380, 980, 760, 940, 950)
            c.drawPath(pth, P(GOLD, 0.7 * ck, stroke=5))
        self.ui["tip"] = (fx_, tip_y)
        self.floor(c, "#0F172A")

    def ui_circuit(self, c, t, tw):
        T, s = self.T, self.tl.s
        fx_, fy_ = self.ui.get("tip", (540, 856))
        self.chip(540, 300, "part", T["circuit"] - 0.1, T["salty"] - 0.1, accent=GOLD, size=50)
        self.label(fx_ - 40, fy_ - 300, 260, 560, "salty", T["salty"] - 0.1, s("stat") - 0.1, accent="#38BDF8", size=38)
        self.chip(540, 300, "pulls", T["pulls1"] - 0.1, s("stat") - 0.1, accent=GOLD, size=46)

    # ------------------------------------------------------------------ set: snow (stat)
    def draw_snow(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (820, 360), 0.45, 0.2
        vrect(c, 0, 0, W, 1260, ["#0B1430", "#1E2A55", "#334A7A"], [0.0, 0.6, 1.0])
        for j in range(6):                                                    # a winter street
            x = j * 190 - 40
            hgt = 360 + (j * 97) % 220
            c.drawRect(R(x, 1080 - hgt, 170, hgt), P(mix("#1E293B", "#334155", j % 2 * 0.5)))
            for k in range(int(hgt / 70)):
                c.drawRect(R(x + 30, 1080 - hgt + 30 + k * 70, 40, 34), P("#FDE68A", 0.55 if (j + k) % 3 else 0.15))
                c.drawRect(R(x + 100, 1080 - hgt + 30 + k * 70, 40, 34), P("#FDE68A", 0.45 if (j * k) % 2 else 0.12))
        c.drawRect(R(0, 1080, W, 180), P("#E2E8F0"))
        c.drawLine(840, 1080, 840, 380, P("#475569", 1, stroke=12))            # a street lamp
        add_glow(c, 840, 380, 200, "#FDE68A", 0.6)
        phone(c, 430, 880, 560, t, content="apps", hi=4 if t > T["s3"] else -1, rot=-8)
        self.mitten(c, 430, 1080, 1.0, flip=False)                            # a mitten holding it
        tk = e_io(prog(t, T["s2"] - 0.2, T["s3"]))
        sx, sy = lerp(780, 560, tk), lerp(980, 830, tk)
        sausage(c, sx, sy, 0.9, ang=200)
        self.mitten(c, sx + 150, sy + 40, 0.9, flip=True)
        if t > T["s3"]:
            ripple(c, 470, 820, t, T["s3"], CYAN, a=1.0)
        rng = random.Random(8)
        for j in range(70):                                                   # snow
            x0, sp = rng.uniform(0, W), rng.uniform(40, 110)
            y = (rng.uniform(0, 1260) + t * sp) % 1260
            c.drawCircle((x0 + math.sin(t + j) * 20) % W, y, rng.uniform(3, 7), P("#FFFFFF", 0.8))
        self.floor(c, "#334A7A")

    def mitten(self, c, x, y, s_, flip=False):
        """A red wool mitten (palm towards us) with a thumb, centre (x, y)."""
        c.save()
        c.translate(x, y)
        c.scale(-s_ if flip else s_, s_)
        c.drawRRect(rr(-110, -90, 220, 200, 90), P(WOOL[1]))
        c.drawRRect(rr(-100, -84, 200, 186, 84), lin_paint(-100, 0, 100, 0, [WOOL[1], WOOL[0], WOOL[1]]))
        c.drawRRect(rr(-150, -40, 90, 60, 30), P(WOOL[0]))                    # the thumb
        c.drawRect(R(-90, 70, 180, 50), P("#F8FAFC"))                          # the cuff
        for j in range(6):
            c.drawLine(-80 + j * 32, 72, -80 + j * 32, 118, P("#CBD5E1", 1, stroke=4))
        c.restore()

    # ------------------------------------------------------------------ set: call (tag)
    def draw_call(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (300, 300), 0.45, 0.3
        room(c, 0, 0, W, 1260, wall="#3B3550", floor="#5A4A3E", t=t, lamp=True)
        hx, hy = 520, 760                                                     # a head in profile, looking left
        c.drawRect(R(hx - 60, hy + 140, 150, 300), P(SKIN[1]))
        c.drawCircle(hx, hy, 190, P(SKIN[0]))
        c.drawCircle(hx + 40, hy - 70, 180, P("#2B2118"))
        c.drawCircle(hx - 20, hy + 20, 170, P(SKIN[0]))
        c.drawCircle(hx - 120, hy - 20, 10, P("#111827"))                     # an eye
        c.drawArc(R(hx - 190, hy + 40, 60, 40), 20, 140, False, P("#7C2D12", 1, stroke=5))
        mk = prog(t, T["muting1"] - 0.2, T["muting1"] + 0.2)
        ang = lerp(-12, 8, mk)
        c.save()                                                              # the phone pressed to the cheek
        c.translate(hx + 60, hy + 40)
        c.rotate(ang)
        c.drawRRect(rr(-70, -150, 140, 300, 26), P("#0B0F19"))
        c.drawRRect(rr(-62, -142, 124, 284, 22), P("#1E293B"))
        c.drawCircle(-30, 90, 22, P("#22C55E"))
        c.drawCircle(30, 90, 22, P("#EF4444"))
        c.drawCircle(-30, 20, 22, P(mix("#475569", GOLD, mk)))                # the mute button
        if mk > 0:
            add_glow(c, -30, 20, 60, GOLD, 0.8 * mk)
        c.restore()
        ck = prog(t, T["cheek"] - 0.2, T["cheek"] + 0.3)
        if ck > 0:
            add_glow(c, hx + 20, hy + 60, 90, "#FB7185", 0.5 * ck)
        self.floor(c, "#5A4A3E")

    def ui_call(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.label(560, 810, 300, 1150, "cheek", T["cheek"] - 0.1, self.duration + 1, accent="#FB7185", size=38)
        self.chip(540, 300, "mute", T["muting1"] - 0.1, self.duration + 1, accent=GOLD, size=52)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (T["sausage"] + 0.25, sfx.tap(61), -4), (T["sausage"] + 0.3, sfx.ding(), -8),
              (T["glove1"], sfx.tap(62), -4), (T["glove1"] + 0.1, sfx.buzz(0.3), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["bend"], sfx.tap(64), -6),
               (T["finger1"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 65), -6), (T["grid"], sfx.whirr(0.6, 180.0, 260.0, 66), -14),
               (T["charge1"], sfx.charge_up(0.6), -12), (T["charge1"] + 0.3, sfx.chime(), -8)]
        ev += [(T["where1"], sfx.alarm(2, 820.0), -14)]
        ev += [(T["rows"], sfx.tick(), -10), (T["columns"], sfx.tick(), -10), (T["chip"], sfx.beep(1500.0, 0.08), -12),
               (T["crossing1"] + 0.2, sfx.ding(), -8), (T["crossing1"] + 0.4, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 67), -6), (T["press"], sfx.creak(0.5, 68), -10),
               (T["one1"], sfx.alarm(2, 760.0), -14)]
        ev += [(T["two"], sfx.tap(69), -6), (T["pinch1"], sfx.whoosh(0.4, False, 70), -10), (T["pinch1"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 71), -6), (T["wool"] + 0.3, sfx.tap(72), -8),
               (T["block1"], sfx.buzz(0.35), -10)]
        ev += [(T["metal"], sfx.sparkle(0.6, 8, 73), -12), (T["tips1"], sfx.tap(74), -6), (T["tips1"] + 0.1, sfx.ding(), -8),
               (T["tips1"] + 0.3, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["circuit"], sfx.charge_up(0.5), -12),
               (T["pulls1"], sfx.ding(), -6), (T["pulls1"] + 0.2, sfx.sparkle(1.0, 12, 95), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3), (T["s3"] + 0.05, sfx.tap(97), -6)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["cheek"], sfx.tap(105), -6),
               (T["muting1"], sfx.beep(900.0, 0.12), -10), (T["muting1"] + 0.2, sfx.womp(), -10)]
        return ev


NAME = "touchscreen"
EPISODE = Touchscreen
