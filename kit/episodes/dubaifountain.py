"""Episode 134 - the Dubai Fountain (a jet leaves a narrow nozzle fast because strong pressure squeezes the water through it; a
computer switches every jet on and off to the beat; some nozzles sit on robots that turn them side to side so the water sways;
thousands of lights and color projectors make the jets glow at night; the lake is 275 meters long and more than eighty
thousand liters of water hang in the air at once).  v2 look, look-3 finish.  A made-up skyline and faceless crowd, no brand marks.

Sets: lake (hook: a water column above a 30-floor tower; reveal and closer: the whole show), nozzle (break1: an open pipe only
gushes; fix1: pressure and a narrow nozzle), beat (break2: one jet; fix2: a row of jets switched by a computer), sway (break3:
stiff jets; fix3: robots turn them), night (break4: a dark lake; fix4, cta: lights and color projectors), length (stat: the
lake's length, the water hanging in the air), toe (tag: a jet dances beside a shoe and never touches it).
"""
from v2_base import *  # noqa: F401,F403

LAKE_Y = 1180                    # the water line: the jets leave the lake here
SHORE_Y = 1262                   # the near edge: people stand here
GRAV = 1500.0
WCOL = "#BDEBFF"
SHOW = ["#22D3EE", "#F472B6", "#FBBF24", "#A78BFA", "#4ADE80", "#60A5FA"]
GOLD = "#FDE047"
SKYLINE = [(10, 62, 150), (80, 50, 240), (140, 74, 120), (225, 56, 310), (292, 84, 170), (385, 52, 125), (448, 66, 215),
           (525, 90, 150), (630, 56, 280), (695, 78, 130), (780, 64, 195), (855, 90, 110), (955, 54, 250), (1020, 62, 135)]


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


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=14.0):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - math.cos(ang) * w * 1.7, y1 - math.sin(ang) * w * 1.7
    c.drawLine(x0, y0, hx, hy, P(col, a, stroke=w))
    nx, ny = -math.sin(ang), math.cos(ang)
    c.drawPath(path_of([(x1, y1), (hx + nx * w * 1.5, hy + ny * w * 1.5), (hx - nx * w * 1.5, hy - ny * w * 1.5)]), P(col, a))


def scol(i, t, speed=1.3):
    return SHOW[int(i + t * speed) % len(SHOW)]


# ---------------------------------------------------------------------------------------------- water
def jet_up(c, x, y0, h, t, a=1.0, w=16.0, col=WCOL, seed=0, ts=None, glow=0.0):
    """A vertical water jet from (x, y0) up to h pixels, spray at the top, mist and ripples at the foot."""
    if a <= 0 or h < 8:
        return
    ts = t if ts is None else ts
    top = y0 - h
    if glow > 0:
        add_glow(c, x, y0 - h * 0.5, h * 0.55 + 40, col, 0.30 * glow * a)
        add_glow(c, x, top + 30, 90 + w * 3, col, 0.40 * glow * a)
    c.drawLine(x, y0, x, top, P(col, 0.22 * a, stroke=w * 2.3))
    c.drawLine(x, y0, x, top, P(col, 0.6 * a, stroke=w * 1.2))
    c.drawLine(x, y0, x, top, P("#FFFFFF", 0.9 * a, stroke=w * 0.42))
    rng = random.Random(seed * 131 + 7)
    n = int(8 + h / 45)
    gg = GRAV * 0.55
    tf = math.sqrt(2 * h / gg)
    for i in range(n):
        ph = (ts * (0.55 + 0.4 * rng.random()) + rng.random()) % 1.0
        vx = rng.uniform(-1, 1) * (40 + 0.11 * h)
        tau = ph * tf
        px = x + vx * tau
        py = top + 0.5 * gg * tau * tau - 90 * tau * (1 - ph)
        if py < y0:
            c.drawCircle(px, py, 2.2 + 2.4 * rng.random(), P("#FFFFFF", 0.8 * a * (1 - 0.5 * ph)))
    for k in range(3):
        u = (ts * 0.8 + k / 3.0 + seed * 0.13) % 1.0
        rw = w * 1.5 + 60 * u
        c.drawOval(R(x - rw, y0 - 6, 2 * rw, 12 + 6 * u), P(col, 0.55 * a * (1 - u), stroke=3))
    c.drawOval(R(x - w * 1.8, y0 - 12, w * 3.6, 24), P("#FFFFFF", 0.35 * a))
    c.drawLine(x, y0 + 4, x, y0 + min(h * 0.3, 120), P(col, 0.16 * a, stroke=w))


def jet_arc(c, x0, y0, hh, ang, t, a=1.0, w=14.0, col=WCOL, seed=0, ts=None, glow=0.0):
    """A jet that leaves (x0, y0) leaning ang degrees from the vertical and peaks hh pixels above the lake."""
    if a <= 0 or hh < 8:
        return
    ts = t if ts is None else ts
    vy = math.sqrt(2 * GRAV * hh)
    vx = vy * math.tan(math.radians(ang))
    te = 2 * vy / GRAV
    pts = [(x0 + vx * te * k / 24.0, y0 - (vy * te * k / 24.0 - 0.5 * GRAV * (te * k / 24.0) ** 2)) for k in range(25)]
    if glow > 0:
        add_glow(c, x0 + vx * te * 0.5, y0 - hh * 0.75, hh * 0.5 + 40, col, 0.30 * glow * a)
    pth = path_of(pts, close=False)
    c.drawPath(pth, P(col, 0.22 * a, stroke=w * 2.3))
    c.drawPath(pth, P(col, 0.6 * a, stroke=w * 1.2))
    c.drawPath(pth, P("#FFFFFF", 0.9 * a, stroke=w * 0.42))
    rng = random.Random(seed * 71 + 3)
    for i in range(11):
        u = (ts * 1.1 + i / 11.0) % 1.0
        tau = u * te
        px = x0 + vx * tau + rng.uniform(-9, 9)
        py = y0 - (vy * tau - 0.5 * GRAV * tau * tau) + rng.uniform(-9, 9)
        c.drawCircle(px, py, 2.4 + 2.2 * rng.random(), P("#FFFFFF", 0.85 * a))
    for xx in (x0, pts[-1][0]):
        for k in range(2):
            u = (ts * 0.8 + k / 2.0 + seed * 0.1) % 1.0
            rw = w * 1.4 + 50 * u
            c.drawOval(R(xx - rw, y0 - 6, 2 * rw, 12 + 5 * u), P(col, 0.5 * a * (1 - u), stroke=3))
        c.drawOval(R(xx - w * 1.6, y0 - 11, w * 3.2, 22), P("#FFFFFF", 0.3 * a))


def jet(c, x, y0, hh, ang, t, a=1.0, w=14.0, col=WCOL, seed=0, ts=None, glow=0.0):
    if abs(ang) < 0.6:
        jet_up(c, x, y0, hh, t, a, w, col, seed, ts, glow)
    else:
        jet_arc(c, x, y0, hh, ang, t, a, w, col, seed, ts, glow)


# ---------------------------------------------------------------------------------------------- the place
def night_bg(c, t, dim=0.0, far=True):
    """Night sky, a made-up skyline, the lake and the near shore."""
    vrect(c, 0, 0, W, LAKE_Y + 4, ["#040818", "#0B1A47", "#244C95"], [0.0, 0.6, 1.0])
    rng = random.Random(5)
    for i in range(54):
        x, y = rng.uniform(0, W), rng.uniform(330, 860)
        tw = 0.5 + 0.5 * math.sin(t * rng.uniform(0.8, 2.6) + i)
        c.drawCircle(x, y, rng.uniform(1.0, 2.1), P("#FFFFFF", (0.3 + 0.5 * tw) * (1 - 0.7 * dim)))
    if far:
        for k, (x, w_, h_) in enumerate(SKYLINE):
            c.drawRect(R(x, LAKE_Y - h_, w_, h_), lin_paint(0, LAKE_Y - h_, 0, LAKE_Y, ["#0F1D4A", "#0A1334"], a=1 - 0.4 * dim))
            r2 = random.Random(k * 17 + 1)
            for wy in range(int(LAKE_Y - h_ + 14), LAKE_Y - 8, 22):
                for wx in range(int(x + 9), int(x + w_ - 10), 18):
                    if r2.random() < 0.42:
                        c.drawRect(R(wx, wy, 7, 9), P("#FDE68A", 0.55 * (1 - 0.7 * dim)))
    vrect(c, 0, LAKE_Y, W, H - LAKE_Y, ["#0D2E5C", "#071835", "#02060F"], [0.0, 0.18, 0.45])
    for i in range(9):
        yy = LAKE_Y + 14 + i * 17
        sx = (i * 197 + t * (12 + 3 * i)) % 1240 - 80
        c.drawLine(sx, yy, sx + 150, yy, P("#9BC8FF", 0.10 * (1 - 0.6 * dim), stroke=3))
    c.drawRect(R(0, SHORE_Y, W, H - SHORE_Y), lin_paint(0, SHORE_Y, 0, SHORE_Y + 300, ["#1B2547", "#02040A"]))
    c.drawLine(0, SHORE_Y, W, SHORE_Y, P("#8FA6E0", 0.5 * (1 - 0.5 * dim), stroke=3))


def tower(c, x, w, floors, a=1.0):
    """A plain made-up tower, 16 px a floor, standing at the water line; returns the y of its top."""
    fh = 16
    h = floors * fh
    y = LAKE_Y - h
    c.drawRRect(rr(x, y, w, h, 6), lin_paint(x, 0, x + w, 0, ["#2A3F80", "#1A2C66", "#0C1740"], a=a))
    c.drawRRect(rr(x, y, w, h, 6), P("#9DB4F0", 0.55 * a, stroke=2))
    for f in range(floors):
        r2 = random.Random(f * 7 + 3)
        for k in range(5):
            if r2.random() < 0.6:
                c.drawRect(R(x + 8 + k * (w - 16) / 5.0, y + f * fh + 4, (w - 16) / 5.0 - 5, 8), P("#FDE68A", 0.7 * a))
    return y


def person_sil(c, x, y, s=1.0, a=1.0, t=0.0, cheer=0.0, rim=None, seed=0):
    """A faceless person seen from behind, feet at (x, y)."""
    if a <= 0:
        return
    bob = -abs(math.sin(t * 5 + seed)) * 14 * cheer
    c.save()
    c.translate(x, y + bob)
    c.scale(s, s)
    ink = "#070B1A"
    for sg in (-1, 1):
        c.drawLine(sg * 14, -88, sg * (20 + 12 * cheer), -50 - 56 * cheer, P(ink, a, stroke=10))
        c.drawRRect(rr(sg * 8 - 7, -40, 14, 40, 6), P(ink, a))
    body = rr(-16, -98, 32, 66, 14)
    c.drawRRect(body, P(ink, a))
    c.drawCircle(0, -114, 15, P(ink, a))
    if rim:
        c.drawRRect(body, P(rim, 0.85 * a, stroke=2.5))
        c.drawCircle(0, -114, 15, P(rim, 0.85 * a, stroke=2.5))
    c.restore()


def crowd(c, t, a=1.0, cheer=0.0, rims=None, seed=0):
    for i, x in enumerate((90, 200, 330, 450, 610, 730, 850, 970)):
        rim = rims[i % len(rims)] if rims else None
        person_sil(c, x, SHORE_Y + 6 + (i % 2) * 8, 1.0 + 0.08 * (i % 3), a, t, cheer, rim, seed + i)


def projector(c, x, y, ang, col, k, t):
    """A color projector on the shore throwing a beam up at the jets (ang 270 = straight up)."""
    if k <= 0:
        return
    v2.light_cone(c, x, y, ang + 6 * math.sin(t * 1.7 + x), 700, 15, col, 0.55 * k)
    c.drawRRect(rr(x - 22, y - 4, 44, 26, 6), P("#CBD5E1", k))
    c.drawCircle(x, y - 6, 12, P(col, k))
    add_glow(c, x, y - 6, 50, col, 0.7 * k)


def uw_light(c, x, col, k):
    """A light under the water at the foot of a jet."""
    if k <= 0:
        return
    add_glow(c, x, LAKE_Y + 8, 70, col, 0.8 * k)
    c.drawOval(R(x - 16, LAKE_Y + 3, 32, 10), P("#FFFFFF", 0.9 * k))


def beat(t, bpm=118.0):
    """0..1 pulse on every beat."""
    u = (t * bpm / 60.0) % 1.0
    return (1 - u) ** 2.2


def note(c, x, y, s, col, a):
    """A little eighth note."""
    if a <= 0:
        return
    c.drawOval(R(x - 14 * s, y - 9 * s, 28 * s, 20 * s), P(col, a))
    c.drawLine(x + 12 * s, y - 2 * s, x + 12 * s, y - 56 * s, P(col, a, stroke=5 * s))
    c.drawPath(path_of([(x + 12 * s, y - 56 * s), (x + 34 * s, y - 40 * s), (x + 12 * s, y - 38 * s)]), P(col, a))


class DubaiFountain(EpisodeV2):
    BUILD_NO = 134
    LOOK = 3
    FIRST_SET = "lake"
    CLEAR = "#040818"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "DUBAI FOUNTAIN", "ar_sa": "نافورة دبي"}
    EMPH = {"en": ["FOUNTAIN", "HIGHER", "PRESSURE", "NOZZLE", "FAST", "DANCE", "COMPUTER", "BEAT", "ROBOTS", "SWAY", "SWAYS", "DARK",
                   "LIGHTS", "GLOWS", "FOLLOW", "WING", "275", "EIGHTY", "TONS", "TOE", "CONGRATS", "YOURSELF"],
            "ar_sa": ["نافورة", "أعلى", "ضغط", "فوهة", "بسرعة", "ترقص", "كمبيوتر", "الموسيقى", "روبوتات", "تتمايل", "مظلمة",
                      "الأضواء", "فيلمع", "تابعنا", "جناح", "ميتين", "ثمانين", "أطنان", "مبروك", "بنفسك", "رجل"]}
    KEYS = {"ar_sa": {
        ("hook", "FOUNTAIN"): "نافورة", ("hook", "DUBAI"): "دبي", ("hook", "SHOOT"): "ترمي", ("hook", "WATER"): "الموية",
        ("hook", "HIGHER"): "أعلى", ("hook", "THIRTY"): "ثلاثين", ("hook", "TOWER"): "برج",
        ("break1", "HOW"): "كيف", ("break1", "THROW"): "نرمي", ("break1", "WATER"): "الموية", ("break1", "HIGH"): "عالي",
        ("fix1", "STRONG"): "قوي", ("fix1", "PRESSURE"): "ضغط", ("fix1", "SQUEEZES"): "يدفع", ("fix1", "NARROW"): "ضيقة",
        ("fix1", "NOZZLE"): "فوهة", ("fix1", "LEAVES"): "تطلع", ("fix1", "FAST"): "بسرعة", ("fix1", "FLIES"): "تطير",
        ("break2", "ONE"): "وحدة", ("break2", "JET"): "فوهة", ("break2", "UP"): "لفوق", ("break2", "DANCE"): "ترقص",
        ("fix2", "LINE"): "نحط", ("fix2", "LAKE"): "البحيرة", ("fix2", "JETS"): "الفوهات", ("fix2", "COMPUTER"): "كمبيوتر",
        ("fix2", "SWITCHES"): "يشغل", ("fix2", "OFF"): "ويطفيها", ("fix2", "BEAT"): "موسيق",
        ("break3", "WATER"): "الموية", ("break3", "STIFF"): "مستقيمة", ("break3", "HOW"): "كيف", ("break3", "SWAY"): "تتمايل",
        ("fix3", "SOME"): "بعض", ("fix3", "JETS"): "الفوهات", ("fix3", "ROBOTS"): "روبوتات", ("fix3", "TURN"): "تحركها",
        ("fix3", "SIDE"): "يمين", ("fix3", "SWEEPS"): "ويسار", ("fix3", "SWAYS"): "تتمايل",
        ("break4", "LAKE"): "البحيرة", ("break4", "NIGHT"): "بالليل", ("break4", "DARK"): "مظلمة", ("break4", "PEOPLE"): "الناس",
        ("break4", "SEE"): "يشوف",
        ("fix4", "THOUSANDS"): "آلاف", ("fix4", "LIGHTS"): "الأضواء", ("fix4", "COLOR"): "الملونة", ("fix4", "WATER"): "الموية",
        ("fix4", "GLOWS"): "فيلمع",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "WING"): "جناح",
        ("reveal", "PRESSURE"): "ضغط", ("reveal", "THROWS"): "يرمي", ("reveal", "COMPUTER"): "كمبيوتر", ("reveal", "PLAYS"): "يشغل",
        ("reveal", "ROBOTS"): "روبوتات", ("reveal", "SWAY"): "تحركها", ("reveal", "LIGHTS"): "اضواء", ("reveal", "GLOW"): "تنور",
        ("stat", "LAKE"): "البحيرة", ("stat", "275"): "ميتين", ("stat", "METERS"): "متر", ("stat", "EIGHTY"): "ثمانين",
        ("stat", "LITERS"): "لتر", ("stat", "WATER"): "موية", ("stat", "AIR"): "الهوا",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "DANCES"): "ترقص", ("tag", "TONS"): "اطنان", ("tag", "WATER"): "الموية", ("tag", "NEVER"): "عمرها",
        ("tag", "STEPPED"): "داست", ("tag", "TOE"): "رجل"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a wing that bends"),
                   "stat": [],
                   "stat2": [("275 M", "LONG: THE LAKE"), ("80,000+", "LITERS IN THE AIR AT ONCE")],
                   "L": {"hook1": "A FOUNTAIN IN DUBAI", "hook2": "WATER HIGHER THAN A TOWER", "tower": "A 30-FLOOR TOWER",
                         "how": "HOW DO YOU THROW WATER THAT HIGH?", "open": "AN OPEN PIPE ONLY GUSHES",
                         "press": "STRONG PRESSURE", "narrow": "A NARROW NOZZLE", "fast": "THE WATER LEAVES FAST",
                         "flies": "SO IT FLIES UP", "one": "ONE JET: JUST UP", "dance": "HOW DO YOU MAKE IT DANCE?",
                         "line": "A ROW OF JETS", "comp": "A COMPUTER SWITCHES THEM", "onoff": "ON AND OFF TO THE BEAT",
                         "stiff": "ONLY UP: STIFF", "sway": "HOW CAN WATER SWAY?", "robots": "JETS ON ROBOTS",
                         "turn": "THEY TURN SIDE TO SIDE", "sways": "THE WATER SWAYS", "dark": "A LAKE AT NIGHT IS DARK",
                         "see": "HOW DO PEOPLE SEE IT?", "lights": "THOUSANDS OF LIGHTS", "proj": "COLOR PROJECTORS",
                         "glow": "EVERY JET GLOWS", "r1": "PRESSURE THROWS IT UP", "r2": "A COMPUTER PLAYS THE JETS",
                         "r3": "ROBOTS SWAY THEM", "r4": "LIGHTS MAKE THEM GLOW", "lake": "THE LAKE: 275 METERS",
                         "air": "WATER HANGING IN THE AIR", "name": "DUBAI FOUNTAIN", "tons": "TONS OF WATER",
                         "toe": "NEVER STEPPED ON A TOE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: جناح ينحني"),
                      "stat": [],
                      "stat2": [("275", "متر: طول البحيرة"), ("80,000+", "لتر في الهوا مرة وحدة")],
                      "L": {"hook1": "نافورة في دبي", "hook2": "الموية أعلى من برج", "tower": "برج من ثلاثين دور",
                            "how": "كيف نرمي الموية كذا عالي؟", "open": "أنبوب مفتوح: الموية تنسكب بس",
                            "press": "ضغط قوي", "narrow": "فوهة ضيقة", "fast": "الموية تطلع بسرعة",
                            "flies": "وتطير لفوق", "one": "فوهة وحدة: لفوق وبس", "dance": "كيف نخليها ترقص؟",
                            "line": "صف من الفوهات", "comp": "كمبيوتر يشغّلها", "onoff": "تشتغل وتطفي مع الموسيقى",
                            "stiff": "لفوق وبس: جامدة", "sway": "كيف نخليها تتمايل؟", "robots": "فوهات فوق روبوتات",
                            "turn": "تحركها يمين ويسار", "sways": "الموية تتمايل", "dark": "البحيرة بالليل مظلمة",
                            "see": "كيف يشوف الناس العرض؟", "lights": "آلاف الأضواء", "proj": "كشّافات ملونة",
                            "glow": "كل فوهة تلمع", "r1": "ضغط يرمي الموية لفوق", "r2": "كمبيوتر يشغّل الفوهات",
                            "r3": "روبوتات تحركها", "r4": "أضواء تنوّرها", "lake": "البحيرة: 275 متر",
                            "air": "موية معلّقة في الهوا", "name": "نافورة دبي", "tons": "أطنان من الموية",
                            "toe": "عمرها ما داست على رجل"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "fountain": ("hook", "FOUNTAIN", 0.1), "dubai": ("hook", "DUBAI", 0.25), "shoot": ("hook", "SHOOT", 0.4),
            "water": ("hook", "WATER", 0.55), "higher": ("hook", "HIGHER", 0.7), "thirty": ("hook", "THIRTY", 0.85),
            "how": ("break1", "HOW", 0.1), "throw": ("break1", "THROW", 0.35), "water1": ("break1", "WATER", 0.5),
            "high": ("break1", "HIGH", 0.8),
            "strong": ("fix1", "STRONG", 0.05), "press": ("fix1", "PRESSURE", 0.15), "squeezes": ("fix1", "SQUEEZES", 0.3),
            "narrow": ("fix1", "NARROW", 0.5), "nozzle": ("fix1", "NOZZLE", 0.6), "leaves": ("fix1", "LEAVES", 0.72),
            "fast": ("fix1", "FAST", 0.8), "flies": ("fix1", "FLIES", 0.92),
            "one": ("break2", "ONE", 0.2), "up": ("break2", "UP", 0.5), "dance": ("break2", "DANCE", 0.9),
            "line": ("fix2", "LINE", 0.1), "jets": ("fix2", "JETS", 0.3), "comp": ("fix2", "COMPUTER", 0.45),
            "switches": ("fix2", "SWITCHES", 0.6), "off": ("fix2", "OFF", 0.8), "beat": ("fix2", "BEAT", 0.95),
            "stiff": ("break3", "STIFF", 0.4), "how3": ("break3", "HOW", 0.6), "sway": ("break3", "SWAY", 0.9),
            "some": ("fix3", "SOME", 0.05), "jets3": ("fix3", "JETS", 0.15), "robots": ("fix3", "ROBOTS", 0.3),
            "turn": ("fix3", "TURN", 0.5), "side": ("fix3", "SIDE", 0.65), "sweeps": ("fix3", "SWEEPS", 0.8),
            "sways": ("fix3", "SWAYS", 0.92),
            "lake4": ("break4", "LAKE", 0.15), "night": ("break4", "NIGHT", 0.3), "dark": ("break4", "DARK", 0.5),
            "people": ("break4", "PEOPLE", 0.7), "see": ("break4", "SEE", 0.85),
            "thousands": ("fix4", "THOUSANDS", 0.1), "lights": ("fix4", "LIGHTS", 0.25), "color": ("fix4", "COLOR", 0.45),
            "water4": ("fix4", "WATER", 0.65), "glows": ("fix4", "GLOWS", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "wing": ("cta", "WING", 0.85),
            "press5": ("reveal", "PRESSURE", 0.05), "throws": ("reveal", "THROWS", 0.15), "comp5": ("reveal", "COMPUTER", 0.3),
            "plays": ("reveal", "PLAYS", 0.45), "robots5": ("reveal", "ROBOTS", 0.6), "sway5": ("reveal", "SWAY", 0.7),
            "lights5": ("reveal", "LIGHTS", 0.82), "glow5": ("reveal", "GLOW", 0.93),
            "lake6": ("stat", "LAKE", 0.05), "n275": ("stat", "275", 0.2), "meters": ("stat", "METERS", 0.3),
            "eighty": ("stat", "EIGHTY", 0.55), "liters": ("stat", "LITERS", 0.7),
            "cong2": ("closer", "CONGRATS", 0.16),
            "dances": ("tag", "DANCES", 0.1), "tons": ("tag", "TONS", 0.3), "water7": ("tag", "WATER", 0.45),
            "never": ("tag", "NEVER", 0.6), "stepped": ("tag", "STEPPED", 0.75), "toe": ("tag", "TOE", 0.9)})
        for a_, b_, d_ in (("dubai", "fountain", 0.4), ("shoot", "dubai", 0.4), ("higher", "water", 0.5), ("thirty", "higher", 0.5),
                           ("throw", "how", 0.4), ("high", "throw", 0.6), ("press", "strong", 0.3), ("squeezes", "press", 0.4),
                           ("narrow", "squeezes", 0.4), ("nozzle", "narrow", 0.3), ("leaves", "nozzle", 0.4), ("fast", "leaves", 0.3),
                           ("flies", "fast", 0.4), ("up", "one", 0.4), ("dance", "up", 0.6), ("jets", "line", 0.4),
                           ("comp", "jets", 0.4), ("switches", "comp", 0.4), ("off", "switches", 0.4), ("beat", "off", 0.4),
                           ("how3", "stiff", 0.5), ("sway", "how3", 0.5), ("jets3", "some", 0.3), ("robots", "jets3", 0.3),
                           ("turn", "robots", 0.4), ("side", "turn", 0.4), ("sweeps", "side", 0.4), ("sways", "sweeps", 0.3),
                           ("night", "lake4", 0.4), ("dark", "night", 0.4), ("people", "dark", 0.5), ("see", "people", 0.3),
                           ("lights", "thousands", 0.4), ("color", "lights", 0.4), ("water4", "color", 0.4),
                           ("glows", "water4", 0.4), ("throws", "press5", 0.4), ("comp5", "throws", 0.4), ("plays", "comp5", 0.4),
                           ("robots5", "plays", 0.4), ("sway5", "robots5", 0.4), ("lights5", "sway5", 0.4),
                           ("glow5", "lights5", 0.4), ("n275", "lake6", 0.5), ("meters", "n275", 0.5), ("eighty", "meters", 0.6),
                           ("liters", "eighty", 0.5), ("tons", "dances", 0.4), ("water7", "tons", 0.4), ("never", "water7", 0.4),
                           ("stepped", "never", 0.4), ("toe", "stepped", 0.4)):
            T[a_] = max(T[a_], T[b_] + d_)
        self.cut(s("break1") - 0.12, "nozzle", 1)
        self.cut(s("break2") - 0.12, "beat", -1)
        self.cut(s("break3") - 0.12, "sway", 1)
        self.cut(s("break4") - 0.12, "night", -1)
        self.cut(s("reveal") - 0.12, "lake", 1)
        self.cut(s("stat") - 0.12, "length", -1)
        self.cut(s("closer") - 0.12, "lake", 1)
        self.cut(s("tag") - 0.2, "toe", -1)
        self.spans = [(T["how"], T["flies"]), (T["dance"], T["beat"]), (T["sway"], T["sways"]), (T["see"], T["glows"])]
        self.shakes = [(T["fast"], 0.3, 6), (T["comp"], 0.25, 3), (T["robots"], 0.25, 3), (T["glows"] - 0.1, 0.3, 4),
                       (s("closer") + 0.2, 0.3, 5)]
        # flow of the water inside the pipe (phase in pixels), faster once the pressure is up
        self._fl, acc, dt = [], 0.0, 0.05
        for i in range(int((self.duration + 4) / dt) + 2):
            self._fl.append(acc)
            acc += (110.0 + 330.0 * e_io(prog(i * dt, T["press"] - 0.1, T["press"] + 0.9))) * dt

    def flow_phase(self, t):
        i = clamp(t / 0.05, 0, len(self._fl) - 1.001)
        j = int(i)
        return lerp(self._fl[j], self._fl[j + 1], i - j)

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1A47", "#040818"])

    # ------------------------------------------------------------------ the whole show (reveal, closer)
    def show(self, c, t, up, dn, sw, li):
        """Eleven jets across the lake. up: how high they throw, dn: the computer's on/off dance, sw: the robots' sway,
        li: the lights."""
        n = 11
        xs = [70 + i * 94 for i in range(n)]
        for i, x in enumerate(xs):
            uw_light(c, x, scol(i, t), li)
        for px, ang, col in ((60, 262, SHOW[0]), (1020, 278, SHOW[1]), (330, 266, SHOW[2]), (750, 274, SHOW[4])):
            projector(c, px, SHORE_Y - 6, ang, col, li, t)
        order = sorted(range(n), key=lambda i: -abs(i - 5))
        for i in order:
            cen = 1 - abs(i - 5) / 5.0
            base = (250 + 470 * cen ** 1.1) * up
            dd = 0.5 + 0.5 * math.sin(2 * math.pi * (0.8 * t - 0.09 * i))
            on = lerp(1.0, 0.18 + 0.82 * smooth((dd - 0.2) / 0.5) + 0.12 * beat(t), dn)
            ang = sw * (14 - 9 * cen) * math.sin(1.6 * t + i * 0.9)
            col = mix(WCOL, scol(i, t), 0.85 * li)
            jet(c, xs[i], LAKE_Y, base * min(1.0, on), ang, t, 1.0, 15.0 + 9 * cen, col, i, glow=li)
        if dn > 0.05:
            for k in range(4):
                u = (t * 0.33 + k / 4.0) % 1.0
                note(c, 120 + k * 250 + 30 * math.sin(t * 2 + k), SHORE_Y - 60 - 520 * u, 1.0, SHOW[(k + 1) % 6], dn * (1 - u) * 0.9)

    # ------------------------------------------------------------------ set: lake (hook, reveal, closer)
    def draw_lake(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 560), 0.45, 0.3
        night_bg(c, t)
        if ph == "hook":
            k = e_out(prog(t, 0.3, 1.7))
            ttop = tower(c, 110, 190, 30, a=min(1.0, prog(t, 0.0, 0.5) * 1.6))
            jet_up(c, 700, LAKE_Y, 735 * k, t, 1.0, 34.0, WCOL, 1, glow=0.55 + 0.2 * math.sin(t * 2))
            lk = prog(t, T["higher"] - 0.2, T["higher"] + 0.55)
            for xx in range(310, int(310 + 390 * lk), 28):
                c.drawLine(xx, ttop, xx + 14, ttop, P(GOLD, 0.9, stroke=4))
            self.ui["ttop"] = ttop
        elif ph == "reveal":
            up = e_out(prog(t, T["press5"] - 0.1, T["throws"] + 0.6))
            dn = smooth(prog(t, T["plays"] - 0.1, T["plays"] + 0.6))
            sw = smooth(prog(t, T["sway5"] - 0.2, T["sway5"] + 0.6))
            li = smooth(prog(t, T["glow5"] - 0.5, T["glow5"] + 0.4))
            self.show(c, t, up, dn, sw, li)
            crowd(c, t, 1.0, 0.0, None, 3)
        else:
            self.show(c, t, 1.0, 1.0, 1.0, 1.0)
            crowd(c, t, 1.0, prog(t, s("closer") + 0.2, s("closer") + 0.7), SHOW, 3)

    def ui_lake(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hook1", T["fountain"] - 0.1, T["higher"] - 0.1, accent=GOLD, size=46)
            self.chip(540, 340, "hook2", T["higher"] - 0.1, s("break1") - 0.12, accent=GOLD, size=42)
            self.label(205, self.ui.get("ttop", 700), 300, 600, "tower", T["thirty"] - 0.1, s("break1") - 0.12, GOLD, 34)
            self.badge("check", T["thirty"] + 0.4, s("break1") - 0.15, x=930, y=620)
        elif ph == "reveal":
            self.chip(540, 340, "r1", T["press5"] - 0.1, T["comp5"] - 0.1, accent=SHOW[0], size=42)
            self.chip(540, 340, "r2", T["comp5"] - 0.1, T["robots5"] - 0.1, accent=SHOW[1], size=42)
            self.chip(540, 340, "r3", T["robots5"] - 0.1, T["lights5"] - 0.1, accent=SHOW[2], size=42)
            self.chip(540, 340, "r4", T["lights5"] - 0.1, s("stat") - 0.12, accent=SHOW[4], size=42)
            self.badge("check", T["glow5"] + 0.3, s("stat") - 0.15, x=930, y=620)
        else:
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=GOLD, size=56)

    # ------------------------------------------------------------------ set: nozzle (break1, fix1)
    def gauge(self, c, x, y, val, a=1.0):
        c.drawCircle(x, y, 92, P("#000000", 0.4 * a, blur=10))
        c.drawCircle(x, y, 88, rad_paint(x - 20, y - 24, 130, ["#F8FAFC", "#CBD5E1", "#64748B"], a=a))
        c.drawCircle(x, y, 88, P("#FFFFFF", 0.9 * a, stroke=5))
        for k, col in enumerate((GOOD, GOLD, WARN)):
            c.drawArc(R(x - 66, y - 66, 132, 132), 150 + k * 80, 78, False, P(col, 0.95 * a, stroke=13))
        ang = math.radians(150 + 240 * clamp(val))
        c.drawLine(x, y, x + 62 * math.cos(ang), y + 62 * math.sin(ang), P("#0F172A", a, stroke=7))
        c.drawCircle(x, y, 11, P("#0F172A", a))

    def draw_nozzle(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.2
        vrect(c, 0, 0, W, H, ["#06102B", "#0C1F4D", "#071536"], [0.0, 0.55, 1.0])
        for gx in range(0, W + 1, 90):
            c.drawLine(gx, 380, gx, 1262, P("#6EA8FF", 0.06, stroke=2))
        for gy in range(380, 1263, 90):
            c.drawLine(0, gy, W, gy, P("#6EA8FF", 0.06, stroke=2))
        TOP = 880
        c.drawRect(R(0, TOP, W, 310), lin_paint(0, TOP, 0, TOP + 310, ["#1B5A9C", "#0E3768"], a=0.55))     # lake water
        c.drawLine(0, TOP, W, TOP, P("#9BE3FF", 0.8, stroke=4))
        c.drawRect(R(0, 1190, W, 72), lin_paint(0, 1190, 0, 1262, ["#3B3A46", "#1B1B26"]))                  # lake bed
        # the pump, the pipe and the water inside
        c.drawRRect(rr(120, 1050, 150, 130, 18), lin_paint(0, 1050, 0, 1180, ["#94A3B8", "#475569", "#1E293B"]))
        c.drawCircle(195, 1115, 46, P("#0F172A"))
        spin = self.flow_phase(t) * 0.02
        for k in range(4):
            a_ = spin + k * math.pi / 2
            c.drawLine(195, 1115, 195 + 40 * math.cos(a_), 1115 + 40 * math.sin(a_), P("#7DD3FC", 1.0, stroke=10))
        pts = [(270, 1120), (540, 1120), (540, TOP)]
        for pa, pb in zip(pts, pts[1:]):
            c.drawLine(pa[0], pa[1], pb[0], pb[1], P("#334155", 1.0, stroke=96))
            c.drawLine(pa[0], pa[1], pb[0], pb[1], P("#94A3B8", 1.0, stroke=84))
            c.drawLine(pa[0], pa[1], pb[0], pb[1], P("#0B3B66", 1.0, stroke=66))
        fp = self.flow_phase(t)
        ln = (540 - 270) + (1120 - TOP)
        for i in range(int(ln / 46)):
            d = (fp + i * 46) % ln
            if d < 270:
                px_, py_ = 270 + d, 1120
            else:
                px_, py_ = 540, 1120 - (d - 270)
            c.drawCircle(px_, py_, 9, P("#9BE3FF", 0.95))
        press = 0.22 + 0.74 * e_io(prog(t, T["press"] - 0.1, T["press"] + 0.8)) if ph == "fix1" else 0.22
        self.gauge(c, 840, 1010, press)
        c.drawLine(840, 1098, 840, 1130, P("#94A3B8", 1.0, stroke=14))
        c.drawLine(585, 1130, 840, 1130, P("#94A3B8", 1.0, stroke=14))
        if ph == "break1":
            k = prog(t, s("break1") + 0.1, s("break1") + 0.6)
            jet_up(c, 540, TOP, 70 * k, t, 0.9, 30.0, WCOL, 2)
        else:
            nk = e_back(prog(t, T["narrow"] - 0.3, T["narrow"] + 0.4))
            sq = e_out(prog(t, T["squeezes"] - 0.2, T["squeezes"] + 0.5))
            c.save()
            c.translate(0, -90 * (1 - nk))
            c.drawPath(path_of([(492, TOP + 8), (588, TOP + 8), (554, TOP - 62), (526, TOP - 62)]),
                       lin_paint(492, 0, 588, 0, ["#E2E8F0", "#94A3B8", "#475569"], a=min(1.0, nk * 2)))
            c.drawPath(path_of([(492, TOP + 8), (588, TOP + 8), (554, TOP - 62), (526, TOP - 62)]), P("#FFFFFF", 0.6 * min(1.0, nk * 2), stroke=3))
            c.restore()
            for sg in (-1, 1):
                arrow(c, 540 + sg * 230, TOP - 20, 540 + sg * 90, TOP - 20, GOLD, sq * 0.95, 12)
            jk = e_out(prog(t, T["leaves"] - 0.2, T["flies"] + 0.2))
            jet_up(c, 540, TOP - 62, 420 * jk + 40 * min(1.0, nk), t, 1.0, 13.0, WCOL, 3, glow=0.3 * jk)

    def ui_nozzle(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 340, "how", s("break1") + 0.1, T["throw"] + 0.3, accent=GOLD, size=42)
            self.chip(540, 340, "open", T["throw"] + 0.3, s("fix1") - 0.12, accent=WARN, size=42)
            self.red(T["high"])
            self.badge("alert", T["high"], s("fix1") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "press", T["strong"] - 0.1, T["narrow"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "narrow", T["narrow"] - 0.1, T["leaves"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "fast", T["leaves"] - 0.1, T["flies"] - 0.1, accent=SHOW[0], size=44)
            self.chip(540, 340, "flies", T["flies"] - 0.1, s("break2") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["flies"] + 0.4, s("break2") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: beat (break2, fix2)
    def pat(self, i, k):
        return 1.0 if ((k * 5 + i * 3 + (k // 4) * i) % 4) != 0 else 0.0

    def onv(self, i, t):
        bt = t * 118.0 / 60.0
        k = int(math.floor(bt))
        return lerp(self.pat(i, k - 1), self.pat(i, k), smooth((bt - k) / 0.25))

    def laptop(self, c, x, y, k, t, hs):
        """A laptop on the near shore; its screen shows one bar per jet."""
        if k <= 0:
            return
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-110, -142, 220, 130, 10), P("#1E293B"))
        c.drawRRect(rr(-100, -132, 200, 110, 6), P("#07102A"))
        for i, hv in enumerate(hs):
            bw = 200 / (len(hs) * 1.5)
            bx = -92 + i * bw * 1.5
            bh = 96 * clamp(hv)
            c.drawRect(R(bx, -26 - bh, bw, bh), P(SHOW[i % 6], 0.95))
        c.drawRRect(rr(-130, -12, 260, 16, 8), lin_paint(0, -12, 0, 4, ["#CBD5E1", "#64748B"]))
        c.drawRRect(rr(-110, -142, 220, 130, 10), P("#FFFFFF", 0.7, stroke=3))
        c.restore()

    def draw_beat(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 600), 0.4, 0.25
        night_bg(c, t)
        if ph == "break2":
            k = e_out(prog(t, s("break2") + 0.0, s("break2") + 0.6))
            jet_up(c, 540, LAKE_Y, 560 * k, t, 1.0, 30.0, WCOL, 4, glow=0.2)
            qk = e_back(prog(t, T["dance"] - 0.1, T["dance"] + 0.3))
            if qk > 0:
                text(c, "?", 540, 560 - 40 + 8 * math.sin(t * 4), 130 * qk, GOLD, "Poppins-Black")
        else:
            n = 7
            xs = [380 + i * 105 for i in range(n)]
            hmax = [360, 450, 540, 620, 540, 450, 360]
            hs = []
            lap = e_back(prog(t, T["comp"] - 0.2, T["comp"] + 0.4))
            for i in sorted(range(n), key=lambda q: -abs(q - 3)):
                ap = e_out(prog(t, T["line"] + 0.05 + 0.1 * abs(i - 3), T["line"] + 0.6 + 0.1 * abs(i - 3)))
                dancing = smooth(prog(t, T["switches"] - 0.2, T["switches"] + 0.3))
                on = lerp(1.0, self.onv(i, t), dancing)
                hs.append((i, on))
                jet_up(c, xs[i], LAKE_Y, hmax[i] * ap * (0.12 + 0.88 * on), t, 1.0, 18.0, WCOL, 5 + i)
            hv = [0.0] * n
            for i, on in hs:
                hv[i] = on
            if lap > 0.01:
                wire = prog(t, T["comp"], T["comp"] + 0.6)
                c.drawLine(270, 1225, 270 + (1010 - 270) * wire, 1225, P("#8FA6E0", 0.6, stroke=4))
                for x in xs:
                    if wire > 0.95:
                        c.drawLine(x, 1225, x, LAKE_Y + 18, P("#8FA6E0", 0.45, stroke=3))
                        c.drawRRect(rr(x - 9, LAKE_Y + 16, 18, 14, 4), P("#4ADE80" if self.onv(xs.index(x), t) > 0.5 else WARN))
                if wire > 0.95:
                    u = (t * 118 / 60.0) % 1.0
                    add_glow(c, lerp(270, 1010, u), 1225, 30, GOLD, 0.9)
                    c.drawCircle(lerp(270, 1010, u), 1225, 9, P("#FFFFFF"))
            self.laptop(c, 160, 1250, lap, t, hv if lap > 0 else [])
            if prog(t, T["off"], T["off"] + 0.4) > 0:
                for k in range(3):
                    u = (t * 0.4 + k / 3.0) % 1.0
                    note(c, 200 + 90 * k + 20 * math.sin(t * 2 + k), 1030 - 420 * u, 1.0, SHOW[k], 0.9 * (1 - u))

    def ui_beat(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 340, "one", s("break2") + 0.1, T["dance"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "dance", T["dance"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.red(T["dance"])
            self.badge("alert", T["dance"], s("fix2") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "line", T["line"] - 0.1, T["comp"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "comp", T["comp"] - 0.1, T["off"] - 0.1, accent=SHOW[0], size=42)
            self.chip(540, 340, "onoff", T["off"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["beat"] + 0.3, s("break3") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: sway (break3, fix3)
    def robot(self, c, x, ang, k):
        """A little robot under a jet: a base with a light and an arm that turns the nozzle; returns the nozzle tip."""
        px, py = x, LAKE_Y - 2
        r = math.radians(ang)
        tx, ty = px + 58 * math.sin(r), py - 58 * math.cos(r)
        if k <= 0:
            return px, py
        c.save()
        c.translate(0, (1 - k) * 90)
        c.drawRRect(rr(x - 52, LAKE_Y + 2, 104, 56, 12), lin_paint(0, LAKE_Y, 0, LAKE_Y + 58, ["#CBD5E1", "#64748B", "#1E293B"]))
        c.drawRRect(rr(x - 52, LAKE_Y + 2, 104, 56, 12), P("#FFFFFF", 0.7, stroke=3))
        c.drawCircle(x, LAKE_Y + 32, 10, P(SHOW[0]))
        add_glow(c, x, LAKE_Y + 32, 34, SHOW[0], 0.8)
        c.drawLine(px, py, tx, ty, P("#94A3B8", 1.0, stroke=24))
        c.drawLine(px, py, tx, ty, P("#E2E8F0", 1.0, stroke=10))
        c.drawCircle(px, py, 15, P("#475569"))
        c.drawCircle(tx, ty, 12, P("#F8FAFC"))
        c.restore()
        return tx, ty + (1 - k) * 90

    def draw_sway(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.4, 0.25
        night_bg(c, t)
        xs = [140, 340, 540, 740, 940]
        if ph == "break3":
            k = e_out(prog(t, s("break3") + 0.0, s("break3") + 0.5))
            for i, x in enumerate(xs):
                jet_up(c, x, LAKE_Y, 400 * k, t, 1.0, 18.0, WCOL, 8 + i)
            qk = e_back(prog(t, T["how3"] - 0.1, T["how3"] + 0.3))
            if qk > 0:
                text(c, "?", 540, 600 + 8 * math.sin(t * 4), 130 * qk, GOLD, "Poppins-Black")
        else:
            rk = e_back(prog(t, T["robots"] - 0.2, T["robots"] + 0.4))
            amp = smooth(prog(t, T["turn"] - 0.1, T["turn"] + 0.6)) * 11.0
            for i, x in enumerate(xs):
                ang = amp * math.sin(1.7 * (t - T["turn"]) + i * 0.9)
                tx, ty = self.robot(c, x, ang, rk)
                jet(c, tx, ty, 340, ang, t, 1.0, 17.0, WCOL, 8 + i)
                if prog(t, T["side"] - 0.1, T["side"] + 0.3) > 0 and i % 2 == 0:
                    ak = prog(t, T["side"] - 0.1, T["side"] + 0.3)
                    arrow(c, x - 66, 1210, x - 118, 1210, GOLD, ak, 10)
                    arrow(c, x + 66, 1210, x + 118, 1210, GOLD, ak, 10)

    def ui_sway(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 340, "stiff", s("break3") + 0.1, T["how3"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "sway", T["how3"] - 0.1, s("fix3") - 0.12, accent=WARN, size=44)
            self.red(T["sway"])
            self.badge("alert", T["sway"], s("fix3") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "robots", T["jets3"] - 0.1, T["turn"] - 0.1, accent=SHOW[0], size=44)
            self.chip(540, 340, "turn", T["turn"] - 0.1, T["sweeps"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "sways", T["sweeps"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["sways"] + 0.4, s("break4") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: night (break4, fix4, cta)
    def draw_night(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.4, 0.25
        l1 = smooth(prog(t, T["lights"] - 0.1, T["lights"] + 0.5)) if ph in ("fix4", "cta") else 0.0
        l2 = smooth(prog(t, T["color"] - 0.1, T["color"] + 0.5)) if ph in ("fix4", "cta") else 0.0
        l3 = smooth(prog(t, T["glows"] - 0.3, T["glows"] + 0.4)) if ph in ("fix4", "cta") else 0.0
        night_bg(c, t, dim=0.8 * (1 - l1))
        c.drawRect(R(0, 0, W, H), P("#000000", 0.42 * (1 - l1)))
        n = 7
        xs = [100 + i * 146 for i in range(n)]
        for i, x in enumerate(xs):
            uw_light(c, x, scol(i, t), l1)
        for px, ang, col in ((70, 264, SHOW[0]), (1010, 276, SHOW[1]), (330, 268, SHOW[2]), (750, 272, SHOW[4])):
            projector(c, px, SHORE_Y - 6, ang, col, l2, t)
        for i, x in enumerate(xs):
            hh = 380 + 120 * math.sin(t * 1.5 + i * 1.1) + 60 * beat(t) * l3
            col = mix(WCOL, scol(i, t), 0.9 * l3)
            jet(c, x, LAKE_Y, hh, 3.5 * math.sin(t * 1.3 + i), t, 0.28 + 0.72 * l1, 17.0, col, 20 + i, glow=l3)
        rims = SHOW if l2 > 0.3 else ["#3B4F8F"]
        crowd(c, t, 1.0, l3, rims, 5)
        if ph == "break4":
            qk = e_back(prog(t, T["see"] - 0.1, T["see"] + 0.3))
            for x, y in ((330, 1040), (610, 1020), (850, 1040)):
                if qk > 0:
                    text(c, "?", x, y + 6 * math.sin(t * 4 + x), 96 * qk, GOLD, "Poppins-Black")

    def ui_night(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 340, "dark", T["lake4"] - 0.1, T["people"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "see", T["people"] - 0.1, s("fix4") - 0.12, accent=WARN, size=44)
            self.red(T["see"])
            self.badge("alert", T["see"], s("fix4") - 0.2, x=930, y=620)
        elif ph == "fix4":
            self.chip(540, 340, "lights", T["thousands"] - 0.1, T["color"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "proj", T["color"] - 0.1, T["glows"] - 0.1, accent=SHOW[1], size=44)
            self.chip(540, 340, "glow", T["glows"] - 0.1, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["glows"] + 0.4, s("cta") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: length (stat)
    def draw_length(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        night_bg(c, t)
        te = T["eighty"]
        ts = t if t < te else te + (t - te) * 0.1                                  # the spray hangs: time slows down
        hang = smooth(prog(t, te - 0.1, te + 0.9))
        n = 11
        xs = [70 + i * 94 for i in range(n)]
        for i, x in enumerate(xs):
            uw_light(c, x, scol(i, t), 0.7)
        for i in sorted(range(n), key=lambda q: -abs(q - 5)):
            cen = 1 - abs(i - 5) / 5.0
            hh = (230 + 220 * cen) * (0.55 + 0.45 * e_out(prog(t, s("stat") + 0.1, s("stat") + 0.8)))
            dd = 0.5 + 0.5 * math.sin(2 * math.pi * (0.8 * ts - 0.09 * i))
            hh *= lerp(0.55 + 0.45 * smooth((dd - 0.2) / 0.5), 1.0, hang)
            col = mix(WCOL, scol(i, t), 0.7)
            if hang > 0.05:
                add_glow(c, xs[i], LAKE_Y - hh * 0.6, 120 + 60 * cen, WCOL, 0.30 * hang)
            jet_up(c, xs[i], LAKE_Y, hh, ts, 1.0, 15.0 + 6 * cen, col, 30 + i, ts=ts, glow=0.5)
        crowd(c, t, 1.0, 0.0, SHOW, 7)
        bk = e_out(prog(t, T["n275"] - 0.4, T["n275"] + 0.9))                         # the lake's length
        y = 1236
        c.drawLine(40, y, 40 + 1000 * bk, y, P(GOLD, 0.95, stroke=6))
        for xx in (40, 40 + 1000 * bk):
            c.drawLine(xx, y - 22, xx, y + 22, P(GOLD, 0.95 * min(1.0, bk * 3), stroke=6))

    def ui_length(self, c, t, tw):
        T, s = self.T, self.tl.s
        bt = 1 - prog(t, s("closer") - 0.1, s("closer") + 0.3)
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("n275", "eighty"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        self.chip(540, 650, "lake", T["lake6"] - 0.1, T["eighty"] - 0.3, accent=GOLD, size=40)
        self.chip(540, 650, "air", T["eighty"] - 0.1, s("closer") - 0.12, accent=SHOW[0], size=40)
        self.badge("check", T["liters"] + 0.4, s("closer") - 0.2, x=930, y=760)

    # ------------------------------------------------------------------ set: toe (tag)
    def shoe(self, c, x, y, sc, a=1.0):
        c.save()
        c.translate(x, y)
        c.scale(sc, sc)
        c.drawRRect(rr(-96, 14, 204, 30, 14), P("#F1F5F9", a))
        up = skia.Path()
        up.moveTo(-92, 20)
        up.lineTo(-92, -40)
        up.cubicTo(-40, -34, 8, -66, 44, -34)
        up.cubicTo(76, -10, 108, -2, 110, 22)
        up.close()
        c.drawPath(up, lin_paint(0, -66, 0, 24, ["#FB923C", "#EA580C"], a=a))
        c.drawPath(up, P("#FFFFFF", 0.8 * a, stroke=4))
        for k in range(3):
            c.drawLine(-10 + k * 26, -40 + k * 8, 6 + k * 26, -24 + k * 8, P("#FFFFFF", 0.9 * a, stroke=5))
        c.drawArc(R(40, -14, 80, 56), 200, 140, False, P("#FFFFFF", 0.7 * a, stroke=4))
        c.restore()

    def draw_toe(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (640, 620), 0.4, 0.25
        night_bg(c, t)
        for i, x in enumerate((560, 700, 840, 980)):                                 # a few more jets dancing behind
            jet_up(c, x, LAKE_Y, 250 + 80 * math.sin(t * 2 + i * 1.3), t, 0.6, 10.0, mix(WCOL, scol(i, t), 0.7), 40 + i, glow=0.4)
        ang = 5.0 * math.sin(t * 2.3)
        jet_arc(c, 700, LAKE_Y, 480, ang, t, 1.0, 22.0, mix(WCOL, SHOW[0], 0.5), 50, glow=0.8)
        k = e_back(prog(t, s("tag") + 0.0, s("tag") + 0.45))
        self.shoe(c, 250, 1218, 1.25 * k)
        ok = prog(t, T["toe"] - 0.1, T["toe"] + 0.3)
        if ok > 0:
            v2.badge(c, 250, 1030, ok, "check", t, 1.0)

    def ui_toe(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "tons", T["dances"] - 0.1, T["never"] - 0.1, accent=SHOW[0], size=44)
        self.chip(540, 340, "toe", T["never"] - 0.1, self.duration + 1, accent=GOOD, size=44)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.whoosh(0.8, True, 150), -8), (T["higher"], sfx.chime(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 151), -6), (T["how"], sfx.pop(152), -4),
               (T["high"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 153), -6), (T["press"], sfx.thud(0.4, 154), -6),
               (T["narrow"], sfx.click(155), -6), (T["leaves"], sfx.hiss(1.2, 156), -8), (T["fast"], sfx.whoosh(0.6, True, 157), -6),
               (T["flies"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 158), -6), (T["one"], sfx.hiss(0.8, 159), -10),
               (T["dance"], sfx.womp(), -8)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.35, False, 160), -8), (T["line"], sfx.pop(161), -4), (T["jets"], sfx.pop(162), -6),
               (T["comp"], sfx.click(163), -4), (T["switches"], sfx.beep(1400.0, 0.08), -12), (T["beat"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 164), -6), (T["stiff"], sfx.thunk(165), -6), (T["sway"], sfx.womp(), -8)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 166), -6), (T["robots"], sfx.whirr(0.8, 150.0, 260.0, 167), -10),
               (T["turn"], sfx.whirr(0.8, 200.0, 320.0, 168), -12), (T["sways"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 169), -6), (T["dark"], sfx.power_down(1.0, 170), -10),
               (T["see"], sfx.womp(), -8)]
        ev += [(s("fix4") - 0.0, sfx.whoosh(0.35, True, 171), -8), (T["lights"], sfx.charge_up(0.8), -8),
               (T["color"], sfx.sparkle(0.8, 10, 172), -8), (T["glows"], sfx.pop(173), -4), (T["glows"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["throws"], sfx.hiss(0.8, 95), -10),
               (T["plays"], sfx.click(96), -6), (T["robots5"], sfx.whirr(0.6, 150.0, 240.0, 97), -12),
               (T["glow5"], sfx.sparkle(0.8, 10, 98), -8), (T["glow5"] + 0.3, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["n275"], sfx.pop(103), -3),
               (T["eighty"], sfx.pop(104), -3), (T["eighty"] + 0.2, sfx.hiss(1.4, 105), -14), (T["liters"] + 0.2, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(109), -2), (T["cong2"], sfx.sparkle(1.4, 18, 111), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 174), -6), (T["dances"], sfx.pop(175), -6),
               (T["never"], sfx.click(176), -6), (T["toe"], sfx.chime(), -8)]
        return ev


NAME = "dubaifountain"
EPISODE = DubaiFountain
