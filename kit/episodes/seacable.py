"""Episode 128 - the internet cable under the sea (Engadget 2026, WEF 2016, Hackaday 2023, SubTel Forum 2026, IEEE Spectrum
2019, History.com 2025: about 99 percent of international internet traffic runs through undersea cables, each about as
thick as a garden hose, with strands of glass fibre no thicker than a human hair inside; the message is flashes of light;
light fades, so repeaters spaced every few dozen kilometres boost it; the sea floor has no power outlets, so a copper
layer carries high-voltage current from the landing station on shore to every repeater in series; ship anchors and
fishing trawlers cause about 80 percent of the 150-200 cable faults a year; near the coast the cable wears steel wires
and is buried, and ships lay and fish it up to mend it; the first transatlantic cable of 1858 took almost 16 hours to
send the queen's 98-word message).  v2 look, look-3 finish.  Cables, ships and the sea floor drawn plain, no company
names or logos.

Sets: seabed (hook: a cut through the ocean, two coasts and a glowing cable on the sea floor; break1: an envelope thrown
at the sea sinks, the water is deep; cta; reveal: repeaters flash, current runs from the shore; closer, for the cover),
cable (fix1: a cable beside a garden hose, cut open to a ring of steel, copper and glass threads, a hair beside a
thread, light bouncing down a thread), line (break2: pulses fade along the cable; fix2: repeaters make them strong
again), power (break3: a dark repeater and a crossed-out socket; fix3: current runs from the shore station along the
copper and the repeater lights), anchor (break4: an anchor and a trawler's net drag over the floor and snap the cable;
fix4: armoured, buried cable and a ship hauling a loop up), telegram (stat: a donut at 99, an 1858 telegram, a clock
at 16 hours), call (tag: a video call freezes mid-sentence).
"""
import bisect

from v2_base import *  # noqa: F401,F403
from phone import phone  # noqa: E402

SAND = ("#8C7355", "#5E4A36", "#3A2D22")
JACKET = "#2A3441"
METAL = ("#E5E7EB", "#9CA3AF", "#4B5563")
COPPER = ("#FBBF77", "#D97706", "#92400E")
LIGHT = "#67E8F9"
VOLT = "#FDE047"
HULL = "#1F2937"
SKIN = ("#E8B48A", "#C68E62")


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def floor_y(x):
    """The sea floor in the cut-through view: land on both sides, a slope down, a flat bottom."""
    if x <= 200:
        return 470.0
    if x < 470:
        return lerp(470.0, 1060.0, smooth((x - 200) / 270))
    if x <= 610:
        return 1060.0
    if x < 880:
        return lerp(1060.0, 470.0, smooth((x - 610) / 270))
    return 470.0


CAB = [(float(x), floor_y(x) - 9.0) for x in range(150, 931, 10)]
CL = [0.0]
for _i in range(1, len(CAB)):
    CL.append(CL[-1] + math.hypot(CAB[_i][0] - CAB[_i - 1][0], CAB[_i][1] - CAB[_i - 1][1]))


def cab_at(u):
    """Point (x, y, angle in degrees) a fraction u of the way along the cable."""
    d = clamp(u) * CL[-1]
    i = max(1, min(len(CAB) - 1, bisect.bisect_left(CL, d)))
    k = (d - CL[i - 1]) / max(1e-6, CL[i] - CL[i - 1])
    x0, y0 = CAB[i - 1]
    x1, y1 = CAB[i]
    return lerp(x0, x1, k), lerp(y0, y1, k), math.degrees(math.atan2(y1 - y0, x1 - x0))


def pulse_dot(c, x, y, a=1.0, s=1.0):
    if a <= 0.01:
        return
    add_glow(c, x, y, 38 * s, LIGHT, 0.85 * a)
    c.drawCircle(x, y, 8 * s, P("#FFFFFF", a))


def repeater(c, x, y, ang, s=1.0, on=0.0, a=1.0, lamp=LIGHT):
    """A repeater: a steel capsule on the cable with a lamp."""
    if a <= 0 or s <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    w, h = 124 * s, 62 * s
    c.drawRRect(rr(-w / 2, -h / 2 + 8 * s, w, h, 24 * s), P("#000000", 0.35 * a, blur=10 * s))
    box(c, -w / 2, -h / 2, w, h, METAL[1], r=24 * s, a=a, top=0.28, bottom=-0.35)
    for sx in (-0.3, 0.3):
        c.drawRRect(rr(w * sx - 5 * s, -h / 2, 10 * s, h, 4 * s), P(METAL[2], 0.9 * a))
    c.drawCircle(0, -h / 2 - 2 * s, 11 * s, P(mix("#374151", lamp, on), a))
    if on > 0:
        add_glow(c, 0, -h / 2 - 2 * s, 70 * s, lamp, 0.8 * on * a)
    c.restore()


def ship(c, x, y, s, t, a=1.0, col=HULL):
    """A plain ship on the water line y."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(2.0 * math.sin(t * 1.3 + x * 0.01))
    c.scale(s, s)
    hull = skia.Path()
    hull.moveTo(-120, -8)
    hull.lineTo(120, -8)
    hull.lineTo(92, 36)
    hull.lineTo(-96, 36)
    hull.close()
    c.drawPath(hull, lin_paint(0, -8, 0, 36, [shade(col, 0.2), col], a=a))
    c.drawRect(R(-108, 4, 216, 9), P("#DC2626", a))
    box(c, -30, -58, 78, 52, "#E5E7EB", r=6, a=a)
    c.drawRect(R(-18, -44, 14, 14), P("#38BDF8", a))
    c.drawRect(R(6, -44, 14, 14), P("#38BDF8", a))
    c.drawRect(R(-86, -42, 20, 36), P("#9CA3AF", a))
    c.drawRect(R(70, -78, 6, 70), P("#9CA3AF", a))
    c.drawLine(73, -78, 120, -8, P("#9CA3AF", a, stroke=3))
    c.restore()


def anchor_icon(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    col = P("#CBD5E1", a, stroke=11)
    c.drawLine(0, -58, 0, 48, col)
    c.drawCircle(0, -68, 12, P("#CBD5E1", a, stroke=8))
    c.drawLine(-28, -36, 28, -36, col)
    arc = skia.Path()
    arc.moveTo(-56, 16)
    arc.quadTo(-44, 62, 0, 52)
    arc.quadTo(44, 62, 56, 16)
    c.drawPath(arc, col)
    c.drawLine(-56, 16, -40, 22, col)
    c.drawLine(56, 16, 40, 22, col)
    c.restore()


def envelope(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-50, -34, 100, 68, 8), P("#F8FAFC", a))
    c.drawRRect(rr(-50, -34, 100, 68, 8), P("#94A3B8", a, stroke=3))
    flap = skia.Path()
    flap.moveTo(-50, -30)
    flap.lineTo(0, 6)
    flap.lineTo(50, -30)
    c.drawPath(flap, P("#94A3B8", a, stroke=4))
    c.restore()


def cable_section(c, x, y, r, layers=1.0, t=0.0):
    """The cable cut across: jacket, steel strands, copper tube and seven glass threads."""
    if r <= 1:
        return
    c.drawCircle(x + r * 0.04, y + r * 0.07, r, P("#000000", 0.35, blur=r * 0.08))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.35, r * 1.5, ["#4B5563", JACKET, "#11151D"], [0.0, 0.5, 1.0]))
    if layers <= 0:
        return
    a = layers
    c.drawCircle(x, y, r * 0.86, P("#1B222C", a))
    for i in range(22):
        an = i / 22 * math.tau + 0.1
        px, py = x + math.cos(an) * r * 0.74, y + math.sin(an) * r * 0.74
        c.drawCircle(px, py, r * 0.075, P(METAL[1], a))
        c.drawCircle(px - r * 0.02, py - r * 0.02, r * 0.03, P(METAL[0], 0.8 * a))
    c.drawCircle(x, y, r * 0.6, P("#0F141C", a))
    c.drawCircle(x, y, r * 0.52, P(COPPER[1], a, stroke=r * 0.1))
    c.drawCircle(x, y, r * 0.44, P("#0A2A4A", a))
    for i in range(7):
        an = i / 6 * math.tau
        fx, fy = (x + math.cos(an) * r * 0.2, y + math.sin(an) * r * 0.2) if i < 6 else (x, y)
        add_glow(c, fx, fy, r * 0.17, LIGHT, 0.7 * a * (0.8 + 0.2 * math.sin(t * 6 + i)))
        c.drawCircle(fx, fy, r * 0.065, P("#CFFAFE", a))


def hose_section(c, x, y, r, a=1.0):
    if r <= 1 or a <= 0:
        return
    c.drawCircle(x + r * 0.04, y + r * 0.07, r, P("#000000", 0.35 * a, blur=r * 0.08))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.35, r * 1.5, ["#4ADE80", "#16A34A", "#14532D"], [0.0, 0.5, 1.0], a))
    c.drawCircle(x, y, r * 0.58, P("#0B1B3A", a))
    c.drawCircle(x, y, r * 0.58, P("#86EFAC", 0.6 * a, stroke=r * 0.03))


class SeaCable(EpisodeV2):
    BUILD_NO = 128
    LOOK = 3
    FIRST_SET = "seabed"
    CLEAR = "#050A16"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "SEA CABLE", "ar_sa": "كابل البحر"}
    EMPH = {"en": ["INTERNET", "COUNTRIES", "DEEP", "BLINK", "HOSE", "INSIDE", "GLASS", "HAIR", "FLASHES", "FADES", "FAINT",
                   "BOOSTERS", "REPEATERS", "STRONG", "OUTLETS", "WIRE", "POWER", "SHORE", "ANCHORS", "NETS", "BREAKS",
                   "ARMOR", "BURIED", "REPAIRS", "FOLLOW", "CARD", "BOOSTED", "POWERED", "99", "1858", "SIXTEEN", "CONGRATS",
                   "UNDERSEA", "YOURSELF", "FREEZES"],
            "ar_sa": ["الإنترنت", "الدول", "عميق", "بسرعة", "خرطوم", "داخله", "زجاج", "الشعرة", "نبضات", "يضعف", "ضعيفة",
                      "أجهزة", "تقوي", "كهربا", "سلك", "الشاطئ", "مراسي", "شباك", "الانقطاعات", "حديد", "يدفنونه", "تصلحه",
                      "تابعنا", "البطاقة", "تتقوى", "تسعة", "ستة", "مبروك", "بنفسك", "تعلق"]}
    KEYS = {"ar_sa": {
        ("hook", "INTERNET"): "الإنترنت", ("hook", "COUNTRIES"): "الدول", ("hook", "FLOOR"): "قاع",
        ("break1", "DEEP"): "عميق", ("break1", "MESSAGE"): "الرسالة", ("break1", "CROSS"): "توصل", ("break1", "BLINK"): "بسرعة",
        ("fix1", "HOSE"): "خرطوم", ("fix1", "INSIDE"): "داخله", ("fix1", "GLASS"): "زجاج", ("fix1", "HAIR"): "الشعرة",
        ("fix1", "FLASHES"): "نبضات",
        ("break2", "FADES"): "يضعف", ("break2", "DOZEN"): "عشرات", ("break2", "FAINT"): "ضعيفة",
        ("fix2", "BOOSTERS"): "أجهزة", ("fix2", "ALONG"): "طول", ("fix2", "STRONG"): "تقوي",
        ("break3", "OUTLETS"): "كهربا", ("break3", "WHAT"): "وين", ("break3", "REPEATERS"): "الأجهزة",
        ("fix3", "WIRE"): "سلك", ("fix3", "CARRIES"): "يوصل", ("fix3", "POWER"): "الكهربا", ("fix3", "SHORE"): "الشاطئ",
        ("break4", "ANCHORS"): "مراسي", ("break4", "NETS"): "شباك", ("break4", "BREAKS"): "الانقطاعات",
        ("fix4", "COAST"): "الشاطئ", ("fix4", "ARMOR"): "حديد", ("fix4", "BURIED"): "يدفنونه", ("fix4", "HAUL"): "سفن",
        ("fix4", "REPAIRS"): "تصلحه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CARD"): "البطاقة",
        ("reveal", "FLASHES"): "نبضات", ("reveal", "BOOSTED"): "تتقوى", ("reveal", "POWERED"): "الكهربا",
        ("stat", "99"): "تسعة", ("stat", "1858"): "قبل", ("stat", "SIXTEEN"): "ستة",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BLINK"): "بسرعة", ("tag", "CALL"): "مكالمتك", ("tag", "FREEZES"): "تعلق"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the card with no battery"),
                   "stat": [("99%", "OF INTERNATIONAL TRAFFIC"), ("1858", "THE FIRST CABLE, ACROSS THE ATLANTIC"),
                            ("16 h", "TO SEND 98 WORDS")],
                   "L": {"route": "MOST OF THE INTERNET RUNS HERE", "deep": "OCEANS ARE DEEP", "how": "HOW IN A BLINK?",
                         "hosel": "AS THICK AS A GARDEN HOSE", "cable": "CABLE", "hose": "GARDEN HOSE",
                         "inside": "INSIDE: GLASS THREADS", "thinner": "THINNER THAN A HAIR", "hair": "HAIR",
                         "thread": "GLASS THREAD", "flash": "FLASHES OF LIGHT",
                         "fades": "LIGHT FADES", "dozen": "A FEW DOZEN KM", "faint": "TOO FAINT", "boost": "BOOSTERS: REPEATERS",
                         "strong": "STRONG AGAIN", "rep": "REPEATER",
                         "outlets": "NO POWER OUTLETS", "what": "WHAT RUNS THEM?", "wire": "A WIRE IN THE CABLE",
                         "carries": "POWER FROM THE SHORE", "shore": "SHORE STATION",
                         "anchors": "ANCHORS", "nets": "FISHING NETS", "breaks": "MOST BREAKS", "armor": "STEEL ARMOR",
                         "buried": "BURIED", "repair": "SHIPS HAUL IT UP",
                         "light": "FLASHES OF LIGHT", "boosted": "BOOSTED", "powered": "POWERED FROM SHORE",
                         "name": "UNDERSEA CABLE", "blink": "AN OCEAN IN A BLINK", "frozen": "FROZEN MID-SENTENCE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: البطاقة بدون بطارية"),
                      "stat": [("99%", "من الإنترنت بين الدول"), ("1858", "أول كابل عبر الأطلسي"), ("16", "ساعة لـ 98 كلمة")],
                      "L": {"route": "أغلب الإنترنت يمشي هنا", "deep": "المحيط عميق", "how": "كيف بسرعة؟",
                            "hosel": "بسماكة خرطوم الماء", "cable": "الكابل", "hose": "خرطوم الماء",
                            "inside": "داخله: خيوط زجاج", "thinner": "أرفع من الشعرة", "hair": "شعرة",
                            "thread": "خيط زجاج", "flash": "نبضات ضوء",
                            "fades": "الضوء يضعف", "dozen": "عشرات الكيلومترات", "faint": "ضعيف جدًا", "boost": "أجهزة التقوية",
                            "strong": "قوي من جديد", "rep": "جهاز تقوية",
                            "outlets": "ما فيه كهربا", "what": "من وين تشتغل؟", "wire": "سلك داخل الكابل",
                            "carries": "كهربا من الشاطئ", "shore": "محطة الشاطئ",
                            "anchors": "مراسي السفن", "nets": "شباك الصيد", "breaks": "أغلب الانقطاعات", "armor": "حديد يلفّه",
                            "buried": "مدفون", "repair": "سفن ترفعه",
                            "light": "نبضات ضوء", "boosted": "تتقوّى", "powered": "كهربا من الشاطئ",
                            "name": "كابل تحت البحر", "blink": "محيط بسرعة", "frozen": "علقت في نص الجملة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "internet": ("hook", "INTERNET", 0.25), "countries": ("hook", "COUNTRIES", 0.55), "floor": ("hook", "FLOOR", 0.9),
            "deep": ("break1", "DEEP", 0.2), "msg": ("break1", "MESSAGE", 0.55), "cross": ("break1", "CROSS", 0.7),
            "blink": ("break1", "BLINK", 0.95),
            "hose": ("fix1", "HOSE", 0.2), "inside": ("fix1", "INSIDE", 0.38), "glass": ("fix1", "GLASS", 0.5),
            "hair": ("fix1", "HAIR", 0.68), "flashes": ("fix1", "FLASHES", 0.85),
            "fades": ("break2", "FADES", 0.2), "dozen": ("break2", "DOZEN", 0.5), "faint": ("break2", "FAINT", 0.9),
            "boosters": ("fix2", "BOOSTERS", 0.15), "along": ("fix2", "ALONG", 0.55), "strong": ("fix2", "STRONG", 0.8),
            "outlets": ("break3", "OUTLETS", 0.45), "what": ("break3", "WHAT", 0.7), "reps": ("break3", "REPEATERS", 0.92),
            "wire": ("fix3", "WIRE", 0.1), "carries": ("fix3", "CARRIES", 0.4), "power": ("fix3", "POWER", 0.6),
            "shore": ("fix3", "SHORE", 0.9),
            "anchors": ("break4", "ANCHORS", 0.2), "nets": ("break4", "NETS", 0.5), "breaks": ("break4", "BREAKS", 0.92),
            "coast": ("fix4", "COAST", 0.2), "armor": ("fix4", "ARMOR", 0.4), "buried": ("fix4", "BURIED", 0.65),
            "haul": ("fix4", "HAUL", 0.78), "repairs": ("fix4", "REPAIRS", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "card": ("cta", "CARD", 0.85),
            "flashes5": ("reveal", "FLASHES", 0.25), "boosted": ("reveal", "BOOSTED", 0.62), "powered": ("reveal", "POWERED", 0.82),
            "s1": ("stat", "99", 0.1), "s2": ("stat", "1858", 0.45), "s3": ("stat", "SIXTEEN", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "blink6": ("tag", "BLINK", 0.35), "call": ("tag", "CALL", 0.6), "freezes": ("tag", "FREEZES", 0.9)})
        T["blink1"] = max(T["blink"], T["cross"] + 0.5, T["msg"] + 0.9)
        T["flashes1"] = max(T["flashes"], T["hair"] + 0.8)
        T["faint1"] = max(T["faint"], T["dozen"] + 0.5)
        T["strong1"] = max(T["strong"], T["boosters"] + 1.0)
        T["what1"] = max(T["what"], T["outlets"] + 0.4)
        T["power1"] = max(T["power"], T["wire"] + 0.6)
        T["snap"] = max(T["breaks"], T["nets"] + 0.7, T["anchors"] + 1.4)
        T["repairs1"] = max(T["repairs"], T["haul"] + 0.6)
        T["boosted1"] = max(T["boosted"], T["flashes5"] + 0.5)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["freezes1"] = max(T["freezes"], T["call"] + 0.5)
        self.cut(s("fix1") - 0.12, "cable", 1)
        self.cut(s("break2") - 0.12, "line", -1)
        self.cut(s("break3") - 0.12, "power", 1)
        self.cut(s("break4") - 0.12, "anchor", -1)
        self.cut(s("cta") - 0.12, "seabed", 1)
        self.cut(s("stat") - 0.12, "telegram", -1)
        self.cut(s("closer") - 0.12, "seabed", 1)
        self.cut(s("tag") - 0.2, "call", -1)
        self.spans = [(T["blink1"], T["flashes1"]), (T["faint1"], T["strong1"]), (T["what1"], T["power1"]),
                      (T["snap"], T["repairs1"])]
        self.shakes = [(T["blink1"], 0.3, 5), (T["flashes1"], 0.3, 5), (T["faint1"], 0.3, 5), (T["strong1"], 0.25, 4),
                       (T["what1"], 0.3, 5), (T["power1"], 0.25, 4), (T["snap"], 0.45, 9), (T["repairs1"], 0.3, 5),
                       (T["boosted1"], 0.3, 5), (s("closer") + 0.2, 0.3, 5), (T["freezes1"], 0.3, 5)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1430", "#050A16"])

    # ------------------------------------------------------------------ shared pieces
    def floor(self, c, top="#06203D"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def sky(self, c, t, y1=500):
        vrect(c, 0, 0, W, y1, ["#1A1D4D", "#5B3A7A", "#E0805A"], [0.0, 0.62, 1.0])
        v2.stars(c, W, y1 - 100, t, 0.6)
        add_glow(c, 540, y1 - 20, 380, "#FFC27A", 0.35)

    def stroke_cable(self, c, a=1.0):
        pth = skia.Path()
        for i, (x, y) in enumerate(CAB):
            pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
        c.drawPath(pth, P("#000000", 0.4 * a, stroke=20, blur=4))
        c.drawPath(pth, P(JACKET, a, stroke=15))
        c.drawPath(pth, P("#64748B", 0.8 * a, stroke=4))
        c.drawPath(pth, P(LIGHT, 0.55 * a, stroke=3))

    # ------------------------------------------------------------------ set: seabed (hook, break1, cta, reveal, closer)
    def draw_seabed(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        glow = 1.0 if ph == "closer" else 0.0
        self.post.light, self.post.rays, self.post.dust = (540, 480), (0.5 if glow else 0.35), 0.25
        self.sky(c, t)
        skyline_night(c, -30, 215, base_y=470, seed=4, hmin=110, hmax=300, t=t)
        skyline_night(c, 865, 1110, base_y=470, seed=11, hmin=110, hmax=300, t=t)
        underwater(c, W, 1260, t, surface_y=500)
        land = skia.Path()
        land.moveTo(0, 1260)
        for x in range(0, 1081, 10):
            land.lineTo(x, floor_y(x))
        land.lineTo(1080, 1260)
        land.close()
        c.drawPath(land, lin_paint(0, 440, 0, 1260, [SAND[0], SAND[1], SAND[2]]))
        for sx, bx in ((60, 1), (960, -1)):                                  # landing stations on the shore
            box(c, sx - 40, 430, 80, 42, "#CBD5E1", r=4)
            c.drawRect(R(sx - 46, 420, 92, 12), P("#475569"))
            c.drawRect(R(sx - 12, 440, 24, 32), P("#FDE68A", 0.9))
        wl = skia.Path()
        for i, x in enumerate(range(206, 876, 6)):
            y = 500 + 2.5 * math.sin(x * 0.04 + t * 2)
            wl.moveTo(x, y) if i == 0 else wl.lineTo(x, y)
        c.drawPath(wl, P("#FFFFFF", 0.35, stroke=3))
        ship(c, 540 + 30 * math.sin(t * 0.4), 504, 0.9, t)
        self.stroke_cable(c)
        reps = ph in ("cta", "reveal", "closer")
        rk = 1.0 if ph in ("closer", "cta") else e_back(prog(t, T["flashes5"] - 0.3, T["flashes5"] + 0.2))
        rep_u = (0.3, 0.5, 0.7)
        n = 9
        for k in range(n):                                                    # flashes of light running along
            u = (t * 0.16 + k / n) % 1.0
            x, y, _ = cab_at(u)
            pulse_dot(c, x, y, 1.0, 1.0 + 0.4 * glow)
        if reps:
            for j, u in enumerate(rep_u):
                x, y, ang = cab_at(u)
                near = max(math.exp(-(((t * 0.16 + k / n) % 1.0 - u) / 0.03) ** 2) for k in range(n))
                repeater(c, x, y, ang, 0.8 * rk, on=min(1.0, 0.25 + near), a=clamp(rk * 2))
            pk = prog(t, T["powered"] - 0.3, T["powered"] + 0.3) if ph == "reveal" else (1.0 if ph == "closer" else 0.0)
            if pk > 0:                                                         # current from both shores towards the repeaters
                for k in range(8):
                    for side in (0, 1):
                        u = (t * 0.2 + k / 8) % 1.0
                        uu = lerp(0.0, 0.5, u) if side == 0 else lerp(1.0, 0.5, u)
                        x, y, ang = cab_at(uu)
                        nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
                        c.drawCircle(x + nx * 12, y + ny * 12, 5, P(VOLT, 0.95 * pk))
        if ph == "break1":
            dk = e_out(prog(t, T["deep"] - 0.2, T["deep"] + 0.5))
            if dk > 0:                                                         # how deep: an arrow from the surface to the floor
                c.drawLine(700, 510, 700, 510 + 520 * dk, P("#FDE047", 0.9, stroke=8))
                for sg, yy in ((1, 510 + 520 * dk), (-1, 510)):
                    c.drawLine(700, yy, 676, yy - sg * 36, P("#FDE047", 0.9, stroke=8))
                    c.drawLine(700, yy, 724, yy - sg * 36, P("#FDE047", 0.9, stroke=8))
            t0 = min(T["msg"], T["cross"]) - 0.1
            u = (t - t0) / 1.25
            if 0 <= u < 1:                                                     # the message thrown at the sea falls short
                ex, ey = lerp(120, 470, u), 330 - 230 * 4 * u * (1 - u) + 150 * u * u
                envelope(c, ex, ey, 0.8, 1.0, rot=-18 + 60 * u)
            elif u >= 1:
                v2set.splash(c, 470, 505, t, t0 + 1.25, dur=0.9, n=18, speed=480, seed=12)
                sink = prog(t, t0 + 1.25, t0 + 2.6)
                envelope(c, 470, 520 + 260 * sink, 0.8, 1 - sink, rot=40)
            qk = prog(t, T["blink1"] - 0.3, T["blink1"])
            if qk > 0:
                text(c, "?", 540, 740, 220, "#FDE047", "Poppins-Black", a=qk * (0.75 + 0.25 * math.sin(t * 4)))
        self.ui["cab"] = cab_at(0.5)[:2]
        self.floor(c)

    def ui_seabed(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        cx, cy = self.ui.get("cab", (540, 1040))
        if ph == "hook":
            self.chip(540, 330, "route", T["internet"] - 0.1, s("break1") + 0.1, accent=LIGHT, size=40)
            self.label(cx, cy, 540, 1160, "name", T["floor"] - 0.2, s("break1") + 0.1, accent=LIGHT, size=34)
        elif ph == "break1":
            self.chip(540, 330, "deep", T["deep"] - 0.1, T["blink1"] - 0.3, accent="#FDE047", size=44)
            self.chip(540, 330, "how", T["blink1"] - 0.3, s("fix1") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["blink1"], s("fix1") - 0.2, x=920, y=700)
        elif ph == "reveal":
            self.chip(540, 330, "light", T["flashes5"] - 0.1, T["boosted1"] - 0.1, accent=LIGHT, size=44)
            self.chip(540, 330, "boosted", T["boosted1"] - 0.1, T["powered"] - 0.1, accent=GOOD, size=44)
            self.chip(540, 330, "powered", T["powered"] - 0.1, s("stat") - 0.1, accent=VOLT, size=44)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=LIGHT, size=52)

    # ------------------------------------------------------------------ set: cable (fix1)
    def draw_cable(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.2
        vrect(c, 0, 0, W, 1260, ["#06122A", "#0A1E48", "#0B2A5E"], [0.0, 0.6, 1.0])
        k1 = e_back(prog(t, s("fix1") + 0.1, s("fix1") + 0.5))
        layers = prog(t, T["inside"] - 0.1, T["inside"] + 0.9)
        cable_section(c, 300, 700, 190 * k1, layers=layers, t=t)
        if layers > 0:
            ring = bump(t, T["inside"], T["inside"] + 1.6)
            if ring > 0:
                c.drawCircle(300, 700, 80 + 40 * ring, P(LIGHT, 0.8 * ring, stroke=6))
        kh = e_back(prog(t, T["hose"] - 0.3, T["hose"] + 0.1)) * (1 - prog(t, T["hair"] - 0.25, T["hair"] + 0.1))
        hose_section(c, 780, 700, 190 * kh, a=clamp(kh * 3))
        if kh > 0.05:
            c.drawRRect(rr(510, 676, 60, 14, 6), P("#FFFFFF", 0.9 * clamp(kh)))
            c.drawRRect(rr(510, 712, 60, 14, 6), P("#FFFFFF", 0.9 * clamp(kh)))
        hk = e_back(prog(t, T["hair"] - 0.15, T["hair"] + 0.3))
        if hk > 0:                                                           # a hair, and a glass thread thinner than it
            c.drawCircle(650, 700, 96 * hk, rad_paint(620, 670, 150, ["#B07A4F", "#7C4A2D", "#3E2412"], [0.0, 0.5, 1.0]))
            c.drawCircle(880, 700, 58 * hk, rad_paint(860, 680, 90, ["#E0F7FF", "#7DD3FC", "#0E7490"], [0.0, 0.5, 1.0]))
            add_glow(c, 880, 700, 90 * hk, LIGHT, 0.5)
            c.drawCircle(880, 700, 22 * hk, P("#FFFFFF", 0.95))
        fk = prog(t, T["flashes1"] - 0.3, T["flashes1"] + 0.3)
        if fk > 0:                                                           # a glass thread, side on, with light bouncing down it
            y0, h = 1040, 70
            c.drawRRect(rr(40, y0 - h / 2, 1000, h, h / 2), P("#0A2A4A", 0.9 * fk))
            c.drawRRect(rr(40, y0 - h / 2, 1000, h, h / 2), P(LIGHT, 0.8 * fk, stroke=4))
            ray = skia.Path()
            n = 0
            for i in range(0, 1001, 50):
                yy = y0 + (h / 2 - 8) * (1 if (i // 50) % 2 == 0 else -1)
                ray.moveTo(40 + i, yy) if n == 0 else ray.lineTo(40 + i, yy)
                n += 1
            p_ = P("#FFFFFF", 0.9 * fk, stroke=5)
            p_.setPathEffect(skia.DashPathEffect.Make([90, 150], (-t * 420) % 240))
            c.drawPath(ray, p_)
            for j in range(4):
                x = (t * 300 + j * 250) % 1000 + 40
                add_glow(c, x, y0, 50, LIGHT, 0.8 * fk)
        self.floor(c, "#0B2A5E")

    def ui_cable(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "hosel", T["hose"] - 0.3, T["inside"] - 0.1, accent=GOOD, size=40)
        self.chip(540, 330, "inside", T["inside"] - 0.1, T["hair"] - 0.3, accent=LIGHT, size=40)
        self.chip(540, 330, "thinner", T["hair"] - 0.3, T["flashes1"] - 0.1, accent=LIGHT, size=44)
        self.chip(540, 330, "flash", T["flashes1"] - 0.1, s("break2") - 0.12, accent="#FFFFFF", size=44)
        self.chip(300, 940, "cable", s("fix1") + 0.3, s("break2") - 0.12, accent=METAL[1], size=28)
        self.chip(780, 940, "hose", T["hose"] - 0.1, T["hair"] - 0.2, accent=GOOD, size=28)
        self.chip(650, 850, "hair", T["hair"], s("break2") - 0.12, accent="#B07A4F", size=28)
        self.chip(900, 850, "thread", T["hair"] + 0.2, s("break2") - 0.12, accent=LIGHT, size=28)
        self.badge("check", T["flashes1"] + 0.2, s("break2") - 0.15, x=920, y=560)

    # ------------------------------------------------------------------ set: line (break2, fix2)
    def bright(self, x, reps):
        x0 = -60.0
        for rx in reps:
            if rx <= x:
                x0 = rx
        return math.exp(-(x - x0) / 330.0)

    def draw_line(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 120), 0.3, 0.2
        underwater(c, W, 1260, t)
        c.drawRect(R(0, 930, W, 330), lin_paint(0, 930, 0, 1260, [SAND[1], SAND[2]]))
        c.drawRect(R(0, 926, W, 8), P("#FFFFFF", 0.08))
        cy = 880
        c.drawRRect(rr(-40, cy - 24, W + 80, 48, 24), P("#000000", 0.4, blur=8))
        c.drawRRect(rr(-40, cy - 22, W + 80, 44, 22), P(JACKET, 0.9))
        c.drawRRect(rr(-40, cy - 22, W + 80, 44, 22), P("#94A3B8", 0.5, stroke=3))
        reps = []
        if ph == "fix2":
            for rx, tt in ((360.0, T["boosters"]), (740.0, T["along"])):
                if t >= tt - 0.1:
                    reps.append(rx)
        for i in range(0, 1100, 20):                                        # the light in the glass: fading, or boosted again
            b = self.bright(i + 10, reps)
            c.drawLine(i - 20, cy, i + 2, cy, P(LIGHT, 0.85 * b, stroke=6))
        for k in range(6):
            x = ((t * 230 + k * 200) % (W + 200)) - 100
            b = self.bright(x, reps)
            if ph == "break2":
                b = b * (1 - 0.35 * prog(t, s("break2"), T["faint1"]))
            pulse_dot(c, x, cy, b, 1.0)
        for j, rx in enumerate(reps):
            kk = e_back(prog(t, (T["boosters"] if j == 0 else T["along"]) - 0.1, (T["boosters"] if j == 0 else T["along"]) + 0.35))
            near = max(math.exp(-(((t * 230 + k * 200) % (W + 200) - 100 - rx) / 60.0) ** 2) for k in range(6))
            repeater(c, rx, cy - 400 * (1 - kk), 0, 1.0, on=min(1.0, 0.3 + near), a=clamp(kk * 2))
            self.ui["rep%d" % j] = (rx, cy - 60)
        if ph == "break2":
            bk = e_out(prog(t, T["dozen"] - 0.5, T["dozen"] + 0.3))
            if bk > 0:                                                       # how far it goes before it is too faint
                x1 = lerp(100, 980, bk)
                c.drawLine(100, 990, x1, 990, P("#FDE047", 0.9, stroke=6))
                for xx in (100, x1):
                    c.drawLine(xx, 970, xx, 1010, P("#FDE047", 0.9, stroke=6))
            fk = prog(t, T["faint1"] - 0.2, T["faint1"] + 0.3)
            if fk > 0:
                text(c, "?", 930, 800, 150, WARN, "Poppins-Black", a=fk * (0.7 + 0.3 * math.sin(t * 5)))
        bubbles(c, 200, 930, t, 0.0, None, rate=5, seed=4)
        bubbles(c, 820, 930, t, 0.0, None, rate=4, seed=6)
        self.floor(c, "#050B1C")

    def ui_line(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 330, "fades", T["fades"] - 0.1, T["dozen"] - 0.1, accent=LIGHT, size=44)
            self.chip(540, 330, "dozen", T["dozen"] - 0.1, T["faint1"] - 0.1, accent="#FDE047", size=44)
            self.chip(540, 330, "faint", T["faint1"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["faint1"], s("fix2") - 0.2, x=920, y=640)
            self.red(T["faint1"], 1.0)
        else:
            self.chip(540, 330, "boost", T["boosters"] - 0.1, T["strong1"] - 0.1, accent=METAL[0], size=44)
            self.chip(540, 330, "strong", T["strong1"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            rx, ry = self.ui.get("rep0", (360, 820))
            self.label(rx, ry, 300, 640, "rep", T["boosters"] + 0.2, s("break3") - 0.12, accent=METAL[0], size=34)
            self.badge("check", T["strong1"], s("break3") - 0.15, x=920, y=640)

    # ------------------------------------------------------------------ set: power (break3, fix3)
    def draw_power(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 120), 0.3, 0.2
        underwater(c, W, 1260, t)
        land = skia.Path()
        land.moveTo(0, 1260)
        land.lineTo(0, 700)
        land.lineTo(230, 700)
        land.quadTo(300, 760, 340, 925)
        land.lineTo(W, 930)
        land.lineTo(W, 1260)
        land.close()
        c.drawPath(land, lin_paint(0, 700, 0, 1260, [SAND[0], SAND[1], SAND[2]]))
        box(c, 30, 580, 190, 122, "#CBD5E1", r=8)                              # the landing station
        c.drawRect(R(14, 566, 222, 20), P("#475569"))
        c.drawRect(R(60, 610, 36, 50), P("#FDE68A", 0.9))
        c.drawRect(R(130, 610, 60, 36), P("#38BDF8", 0.8))
        pts = [(200, 668), (250, 672), (300, 760), (350, 880), (420, 907), (1120, 907)]
        pth = skia.Path()
        for i, (x, y) in enumerate(pts):
            pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
        c.drawPath(pth, P("#000000", 0.4, stroke=22, blur=4))
        c.drawPath(pth, P(JACKET, 1, stroke=17))
        c.drawPath(pth, P("#64748B", 0.8, stroke=4))
        rx, ry = 760.0, 907.0
        on = 0.0
        if ph == "fix3":
            vk = prog(t, T["carries"] - 0.2, T["carries"] + 0.3)
            ck = prog(t, T["wire"] - 0.3, T["wire"] + 0.4)
            if ck > 0:                                                         # a window cut in the jacket shows the copper inside
                c.save()
                c.clipRect(R(500, 880, 190, 56))
                c.drawRect(R(500, 880, 190, 56), P("#0F141C", ck))
                c.drawRRect(rr(500, 898, 190, 20, 10), lin_paint(0, 898, 0, 918, [COPPER[0], COPPER[1], COPPER[2]], a=ck))
                c.restore()
                c.drawRect(R(500, 878, 190, 60), P("#FFFFFF", 0.35 * ck, stroke=3))
            if vk > 0:                                                         # current along the wire, shore to repeater
                total = 0.0
                seg = []
                for i in range(1, len(pts)):
                    d = math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])
                    seg.append(d)
                    total += d
                for k in range(26):
                    u = (t * 0.35 + k / 26) % 1.0
                    dist = u * (total * 0.62)
                    for i, d in enumerate(seg):
                        if dist <= d:
                            q = dist / d
                            x, y = lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q)
                            break
                        dist -= d
                    else:
                        continue
                    if x < rx - 50:
                        c.drawCircle(x, y - 1, 6, P(VOLT, 0.95 * vk))
                        add_glow(c, x, y, 20, VOLT, 0.5 * vk)
            on = prog(t, T["power1"] - 0.2, T["power1"] + 0.4)
        repeater(c, rx, ry, 0, 1.1, on=on, lamp=GOOD)
        if ph == "break3":
            ok = e_back(prog(t, T["outlets"] - 0.3, T["outlets"] + 0.1))
            if ok > 0:                                                         # a wall socket, crossed out
                c.save()
                c.translate(760, 560)
                c.scale(ok, ok)
                c.drawRRect(rr(-80, -80, 160, 160, 26), P("#F8FAFC"))
                c.drawRRect(rr(-80, -80, 160, 160, 26), P("#94A3B8", 1, stroke=5))
                for sx in (-26, 26):
                    c.drawRRect(rr(sx - 7, -34, 14, 44, 5), P("#334155"))
                c.drawCircle(0, 40, 9, P("#334155"))
                c.drawCircle(0, 0, 116, P(WARN, 0.95, stroke=18))
                c.drawLine(-82, -82, 82, 82, P(WARN, 0.95, stroke=18))
                c.restore()
            qk = prog(t, T["what1"] - 0.2, T["what1"] + 0.3)
            if qk > 0:
                text(c, "?", 760, 820, 150, "#FDE047", "Poppins-Black", a=qk * (0.75 + 0.25 * math.sin(t * 4)))
        bubbles(c, 560, 930, t, 0.0, None, rate=4, seed=8)
        self.ui["rep"] = (rx, ry - 60)
        self.ui["st"] = (130, 640)
        self.floor(c, "#050B1C")

    def ui_power(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "outlets", T["outlets"] - 0.2, T["what1"] - 0.1, accent=WARN, size=44)
            self.chip(540, 330, "what", T["what1"] - 0.1, s("fix3") - 0.12, accent="#FDE047", size=44)
            self.badge("alert", T["what1"], s("fix3") - 0.2, x=920, y=700)
        else:
            self.chip(540, 330, "wire", T["wire"] - 0.2, T["carries"] - 0.1, accent=COPPER[1], size=44)
            self.chip(540, 330, "carries", T["carries"] - 0.1, s("break4") - 0.12, accent=VOLT, size=44)
            sx, sy = self.ui.get("st", (130, 640))
            self.label(sx, sy - 70, 300, 470, "shore", T["shore"] - 0.6, s("break4") - 0.12, accent=VOLT, size=30)
            self.badge("check", T["power1"] + 0.2, s("break4") - 0.15, x=920, y=700)

    # ------------------------------------------------------------------ set: anchor (break4, fix4)
    def draw_anchor(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 440), 0.3, 0.2
        self.sky(c, t, 480)
        underwater(c, W, 1260, t, surface_y=480)
        c.drawRect(R(0, 930, W, 330), lin_paint(0, 930, 0, 1260, [SAND[1], SAND[2]]))
        wl = skia.Path()
        for i, x in enumerate(range(0, 1086, 6)):
            y = 480 + 3 * math.sin(x * 0.04 + t * 2)
            wl.moveTo(x, y) if i == 0 else wl.lineTo(x, y)
        c.drawPath(wl, P("#FFFFFF", 0.4, stroke=3))
        cy = 910
        if ph == "break4":
            t0 = s("break4") + 0.2
            xa = lerp(250.0, 610.0, e_io(prog(t, T["anchors"] - 0.3, T["snap"])))
            nk = prog(t, T["nets"] - 0.3, T["nets"] + 0.4)
            xt = lerp(960.0, 640.0, e_io(prog(t, T["nets"] - 0.2, T["snap"] + 0.2))) if nk > 0 else 1200.0
            snap = t >= T["snap"]
            sk = clamp((t - T["snap"]) / 1.2)
            # the cable: pulled into a V by the anchor, then snapped
            pull = e_in(prog(t, T["snap"] - 0.8, T["snap"])) * 60 if not snap else 0.0
            if not snap:
                pth = skia.Path()
                pth.moveTo(-40, cy)
                pth.lineTo(xa - 20, cy + pull)
                pth.lineTo(W + 40, cy)
                c.drawPath(pth, P(JACKET, 1, stroke=16))
                c.drawPath(pth, P("#64748B", 0.8, stroke=4))
            else:
                for sg, x_end in ((-1, 560 - 60 * sk), (1, 700 + 60 * sk)):
                    pth = skia.Path()
                    xs0 = -40 if sg < 0 else W + 40
                    pth.moveTo(xs0, cy)
                    pth.quadTo(lerp(xs0, x_end, 0.5), cy + 6, x_end, cy - 20 * sk * (1 if sg < 0 else 1))
                    c.drawPath(pth, P(JACKET, 1, stroke=16))
                    c.drawPath(pth, P("#64748B", 0.8, stroke=4))
                    c.drawCircle(x_end, cy - 20 * sk, 9, P(COPPER[1]))
                v2set.sparks_shower(c, 630, cy - 10, t, T["snap"], dur=0.9, n=30, seed=9)
                add_glow(c, 630, cy, 120 * (1 - sk), WARN, 0.8)
            ship(c, xa + 60, 486, 0.85, t)                                       # a ship with its anchor down
            c.drawLine(xa + 20, 490, xa, cy - 20, P("#94A3B8", 0.9, stroke=4))
            ak = e_out(prog(t, T["anchors"] - 0.3, T["anchors"] + 0.3))
            anchor_icon(c, xa, cy - 4, 0.85 * ak, 1.0, rot=-20)
            if nk > 0:                                                           # a trawler and its net
                ship(c, xt + 20, 486, 0.7, t, col="#7C2D12")
                c.drawLine(xt - 20, 490, xt - 70, cy - 90, P("#94A3B8", 0.9, stroke=3))
                c.drawLine(xt - 20, 490, xt + 10, cy - 90, P("#94A3B8", 0.9, stroke=3))
                net = skia.Path()
                net.moveTo(xt - 70, cy - 90)
                net.lineTo(xt + 10, cy - 90)
                net.lineTo(xt + 110, cy + 10)
                net.lineTo(xt - 30, cy + 14)
                net.close()
                c.drawPath(net, P("#FDE68A", 0.25 * nk))
                for j in range(1, 6):
                    c.drawLine(lerp(xt - 70, xt - 30, j / 6), lerp(cy - 90, cy + 14, j / 6), lerp(xt + 10, xt + 110, j / 6),
                               lerp(cy - 90, cy + 10, j / 6), P("#FDE68A", 0.55 * nk, stroke=2))
                c.drawPath(net, P("#FDE68A", 0.8 * nk, stroke=3))
        else:
            ak = prog(t, T["armor"] - 0.3, T["armor"] + 0.4)
            bk = e_io(prog(t, T["buried"] - 0.2, T["buried"] + 0.8))
            cyy = lerp(910.0, 958.0, bk)
            c.drawRRect(rr(-40, cyy - 8, W + 80, 17, 8), P(JACKET, 1))                # the cable
            if ak > 0:                                                              # steel wires wound round it
                c.save()
                c.clipRect(R(0, cyy - 10, W, 20))
                for i in range(-2, 60):
                    xx = i * 24 + ((t * 20) % 24)
                    c.drawLine(xx, cyy + 12, xx + 18, cyy - 12, P(METAL[0], 0.9 * ak, stroke=5))
                c.restore()
            sandm = skia.Path()                                                     # sand over the top
            sandm.moveTo(0, 940)
            sandm.lineTo(0, lerp(950.0, 922.0, bk))
            for i in range(0, 1081, 40):
                sandm.lineTo(i, lerp(950.0, 920.0 + 3 * math.sin(i * 0.05), bk))
            sandm.lineTo(1080, 940)
            sandm.close()
            c.drawPath(sandm, lin_paint(0, 900, 0, 960, [SAND[0], SAND[1]], a=bk))
            if bk > 0.2:                                                            # an anchor now only scrapes the top
                xa = (t * 160) % 1300 - 100
                c.drawLine(xa + 60, 486, xa, 900, P("#94A3B8", 0.7, stroke=3))
                ship(c, xa + 60, 486, 0.85, t)
                anchor_icon(c, xa, 890, 0.8, 1.0, rot=-20)
            hk = e_io(prog(t, T["haul"] - 0.2, T["repairs1"] + 0.2))
            if hk > 0:                                                              # a ship hauls a loop of cable up
                xr = 760
                ship(c, xr, 486, 1.0, t, col="#065F46")
                lp = skia.Path()
                lp.moveTo(xr - 220, 930)
                lp.quadTo(xr - 40, 930 - 520 * hk, xr + 140, 930)
                c.drawPath(lp, P(JACKET, 1, stroke=14))
                c.drawPath(lp, P("#64748B", 0.8, stroke=3))
                c.drawLine(xr, 520, xr - 40 + 0, 930 - 260 * hk, P("#94A3B8", 0.9, stroke=4))
        bubbles(c, 120, 930, t, 0.0, None, rate=4, seed=3)
        self.floor(c, "#050B1C")

    def ui_anchor(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "anchors", T["anchors"] - 0.2, T["nets"] - 0.1, accent="#CBD5E1", size=44)
            self.chip(540, 330, "nets", T["nets"] - 0.1, T["snap"] - 0.1, accent="#FDE68A", size=44)
            self.chip(540, 330, "breaks", T["snap"] - 0.1, s("fix4") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["snap"], s("fix4") - 0.2, x=920, y=640)
            self.red(T["snap"], 1.2)
        else:
            self.chip(540, 330, "armor", T["armor"] - 0.2, T["buried"] - 0.1, accent=METAL[0], size=44)
            self.chip(540, 330, "buried", T["buried"] - 0.1, T["haul"] - 0.1, accent=SAND[0], size=44)
            self.chip(540, 330, "repair", T["haul"] - 0.1, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["repairs1"], s("cta") - 0.15, x=920, y=640)

    # ------------------------------------------------------------------ set: telegram (stat)
    def draw_telegram(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.2
        vrect(c, 0, 0, W, 1260, ["#07122B", "#0B1B40", "#10285A"], [0.0, 0.6, 1.0])
        # 99 percent: a ring filling up
        k1 = e_out(prog(t, T["s1"] - 0.1, T["s1"] + 1.4))
        if prog(t, T["s1"] - 0.3, T["s1"]) > 0:
            c.drawCircle(190, 900, 130, P("#1E3A5F", 1, stroke=44))
            ring = skia.Path()
            ring.addArc(R(60, 770, 260, 260), -90, 356 * k1)
            c.drawPath(ring, P(LIGHT, 1, stroke=44))
            add_glow(c, 190, 900, 170, LIGHT, 0.25 * k1)
        # the 1858 telegram: lines of writing appear
        pk = e_back(prog(t, T["s2"] - 0.3, T["s2"] + 0.2))
        if pk > 0:
            c.save()
            c.translate(540, 900)
            c.rotate(-4)
            c.scale(pk, pk)
            c.drawRRect(rr(-135, -170, 270, 340, 10), P("#000000", 0.4, blur=16))
            c.drawRRect(rr(-135, -170, 270, 340, 10), lin_paint(0, -170, 0, 170, ["#FEF3C7", "#FDE68A", "#EAD7A1"]))
            c.drawRect(R(-135, -170, 270, 34), P("#92400E", 0.9))
            for j in range(12):
                lk = prog(t, T["s2"] + 0.2 + j * 0.12, T["s2"] + 0.5 + j * 0.12)
                c.drawRRect(rr(-108, -120 + j * 24, (170 + (j * 37) % 40) * lk, 9, 4), P("#92400E", 0.7))
            c.restore()
        # sixteen hours: a day clock with a sector filling up
        ck = e_back(prog(t, T["s3"] - 0.3, T["s3"] + 0.2))
        if ck > 0:
            c.save()
            c.translate(890, 900)
            c.scale(ck, ck)
            c.drawCircle(0, 0, 150, P("#F8FAFC"))
            sweep = 240 * e_io(prog(t, T["s3"] - 0.1, T["s3"] + 1.8))
            sec = skia.Path()
            sec.moveTo(0, 0)
            sec.arcTo(R(-142, -142, 284, 284), -90, sweep, False)
            sec.close()
            c.drawPath(sec, P(WARN, 0.55))
            for i in range(24):
                an = math.radians(i * 15 - 90)
                r0 = 118 if i % 6 == 0 else 132
                c.drawLine(math.cos(an) * r0, math.sin(an) * r0, math.cos(an) * 142, math.sin(an) * 142, P("#334155", 1, stroke=5 if i % 6 == 0 else 3))
            an = math.radians(-90 + sweep)
            c.drawLine(0, 0, math.cos(an) * 112, math.sin(an) * 112, P("#0F172A", 1, stroke=9))
            c.drawCircle(0, 0, 10, P("#0F172A"))
            c.drawCircle(0, 0, 150, P("#92400E", 1, stroke=10))
            c.restore()
        self.floor(c, "#10285A")

    # ------------------------------------------------------------------ set: call (tag)
    def draw_call(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.25
        vrect(c, 0, 0, W, 1260, ["#1B1340", "#33206B", "#5B2F7F"], [0.0, 0.6, 1.0])
        frozen = t >= T["freezes1"]
        tt = min(t, T["freezes1"])

        def screen(c_, sx, sy, sw, sh):
            c_.drawRect(R(sx, sy, sw, sh), lin_paint(0, sy, 0, sy + sh, ["#334155", "#1E293B"]))
            fx, fy, fr = sx + sw / 2, sy + sh * 0.42, sw * 0.3
            c_.drawCircle(fx, fy + fr * 1.7, fr * 1.2, P("#2563EB"))                 # shoulders
            c_.drawCircle(fx, fy, fr, rad_paint(fx - fr * 0.3, fy - fr * 0.3, fr * 1.6, [SKIN[0], SKIN[1]], [0.3, 1.0]))
            c_.drawCircle(fx, fy - fr * 0.55, fr * 0.98, P("#2B2118", 1.0, stroke=0))
            c_.drawCircle(fx, fy + fr * 0.08, fr * 0.96, rad_paint(fx - fr * 0.3, fy - fr * 0.3, fr * 1.6, [SKIN[0], SKIN[1]], [0.3, 1.0]))
            blink_ = 0.2 if (frozen is False and (tt * 1.1) % 1.0 < 0.08) else 1.0
            for sg in (-1, 1):
                c_.drawOval(R(fx + sg * fr * 0.36 - fr * 0.1, fy - fr * 0.05 - fr * 0.12 * blink_, fr * 0.2, fr * 0.24 * blink_), P("#0F172A"))
            mouth = 0.25 + 0.75 * abs(math.sin(tt * 5.0)) if not frozen else 1.0                # the mouth, stuck open
            c_.drawOval(R(fx - fr * 0.28, fy + fr * 0.38, fr * 0.56, fr * 0.45 * mouth + fr * 0.06), P("#7F1D1D"))
            if frozen:
                for j in range(5):
                    yy = sy + ((j * 97 + int(t * 9) * 41) % int(sh))
                    c_.drawRect(R(sx, yy, sw, 6 + (j % 2) * 4), P("#FFFFFF", 0.07))
                k = prog(t, T["freezes1"], T["freezes1"] + 0.4)
                c_.drawCircle(fx, sy + sh * 0.82, 54, P("#000000", 0.45 * k))
                c_.drawArc(R(fx - 40, sy + sh * 0.82 - 40, 80, 80), math.degrees(t * 7), 260, False, P("#FFFFFF", k, stroke=10))

        phone(c, 540, 790, 720, t, content="dark", inner=screen, glow=0.3)
        self.floor(c, "#33206B")

    def ui_call(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "blink", T["blink6"] - 0.2, T["freezes1"] - 0.2, accent=LIGHT, size=44)
        self.chip(540, 330, "frozen", T["freezes1"] - 0.2, self.duration + 1, accent=WARN, size=44)
        self.badge("check", T["blink6"] + 0.1, T["freezes1"] - 0.3, x=930, y=620)
        self.badge("alert", T["freezes1"], self.duration + 1, x=930, y=620)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 70.0), -16), (T["internet"], sfx.tick(), -8), (T["floor"], sfx.ding(), -8)]
        t0 = min(T["msg"], T["cross"]) - 0.1
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 61), -6), (T["deep"], sfx.whirr(0.9, 120.0, 90.0, 62), -14),
               (t0, sfx.whoosh(0.7, True, 63), -10), (t0 + 1.25, sfx.pop(64), -6), (T["blink1"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 65), -6), (T["hose"], sfx.pop(66), -6), (T["inside"], sfx.sparkle(0.8, 10, 67), -12),
               (T["hair"], sfx.pop(68), -6), (T["flashes1"], sfx.beep(1800.0, 0.06), -12), (T["flashes1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 69), -6), (T["fades"], sfx.power_down(1.0, 70), -14),
               (T["faint1"], sfx.buzz(0.3), -12)]
        ev += [(T["boosters"], sfx.clank(520.0, 0.4, 71), -8), (T["along"], sfx.clank(560.0, 0.4, 72), -8),
               (T["strong1"], sfx.ding(), -8), (T["strong1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 73), -6), (T["outlets"], sfx.pop(74), -6), (T["what1"], sfx.womp(), -8)]
        ev += [(T["wire"], sfx.pop(75), -6), (T["carries"], sfx.whirr(1.2, 200.0, 400.0, 76), -14), (T["power1"], sfx.ding(), -6),
               (T["power1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 77), -6), (T["anchors"], sfx.thud(0.3, 78), -8),
               (T["nets"], sfx.pop(79), -8), (T["snap"], sfx.snap(80), -2), (T["snap"] + 0.05, sfx.alarm(2, 800.0), -14)]
        ev += [(T["armor"], sfx.clank(480.0, 0.4, 81), -8), (T["buried"], sfx.thud(0.4, 82), -8), (T["haul"], sfx.creak(0.8, 83), -8),
               (T["repairs1"], sfx.ding(), -6), (T["repairs1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(T["flashes5"], sfx.beep(1700.0, 0.06), -12), (T["boosted1"], sfx.ding(), -8), (T["powered"], sfx.chime(), -8),
               (T["powered"] + 0.1, sfx.sparkle(1.0, 12, 94), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 95), -6), (T["s1"], sfx.pop(96), -3), (T["s2"], sfx.pop(97), -3),
               (T["s3"], sfx.pop(98), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["freezes1"], sfx.buzz(0.4), -8), (T["freezes1"] + 0.1, sfx.womp(), -10)]
        return ev


NAME = "seacable"
EPISODE = SeaCable
