"""Episode 139 - the ceiling fan and the little switch on its motor (a ceiling fan cools people, not the room: moving air
takes heat off your skin; in winter warm air floats up to the ceiling and a fan turned the other way, slowly, brings it
down without a draft; in an empty room a fan wastes power; with a fan on you can set the thermostat about 4 F (about 2 C)
higher and the air conditioner works less; turn it off when you leave; the switch is on the motor housing; counterclockwise
pushes air down in summer, clockwise on low lifts it in winter - US Department of Energy advice).  v2 look, look-3 finish.
A side-view living room, no brand, no real people.

Sets: room (hook: the fan spins and the wall thermostat does not move; break1: what is the little switch on its motor;
cta; closer: the fan for the cover), skin (fix1: a tilted blade throws a breeze onto a person and heat lifts off the skin),
winter (break2: warm air sits at the ceiling, the person is cold; fix2: a cold draft, the switch slides, the blades turn
the other way and the warm air rolls down the walls), bill (break3: an empty room and a power meter; fix3: the thermostat
goes up and the air conditioner works less), leave (break4: the person walks out and the fan spins on; fix4: the wall switch
flips and the fan stops), switch (reveal: summer panel down, winter panel up; stat), tag (a person on a wobbling chair
reaching for the switch).
"""
from v2_base import *  # noqa: F401,F403

WOOD = "#C99A62"
COOL, WARMC, HOTC = "#7DD3FC", "#FDBA74", "#FB923C"
SOFA = "#5B6BB0"
K_FAN = 0.2                                                  # how flat the fan's circle looks from the side


# ---------------------------------------------------------------------------------------------- small helpers
def vel(t, pts):
    """Speed (turns per second) at time t for a polyline of (time, speed) points."""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1:
            return lerp(v0, v1, (t - t0) / max(1e-6, t1 - t0))
    return pts[-1][1]


def spin(t, pts):
    """Fan angle in degrees at time t: the integral of the speed polyline (negative speed = the other way)."""
    pts = list(pts)
    if pts[0][0] > 0:
        pts.insert(0, (0.0, pts[0][1]))
    ang = 0.0
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t0:
            return ang * 360
        tt = min(t, t1)
        ang += (v0 + lerp(v0, v1, (tt - t0) / max(1e-6, t1 - t0))) / 2 * (tt - t0)
        if t <= t1:
            return ang * 360
    return (ang + pts[-1][1] * max(0.0, t - pts[-1][0])) * 360


def along(pts, u):
    """The point a fraction u (0..1) of the way along a polyline."""
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    d = clamp(u) * sum(seg)
    for i, sl in enumerate(seg):
        if d <= sl or i == len(seg) - 1:
            k = clamp(d / sl) if sl else 0.0
            return lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)
        d -= sl
    return pts[-1]


def flow_dots(c, pts, t, col, a=1.0, n=14, r=9.0, speed=0.22, seed=0):
    """Dots drifting along a polyline: warm or cool air on the move."""
    if a <= 0:
        return
    for i in range(n):
        u = (t * speed + i / n + seed * 0.13) % 1.0
        x, y = along(pts, u)
        al = a * math.sin(math.pi * u) ** 0.6
        c.drawCircle(x, y, r * (0.7 + 0.5 * math.sin(i * 2.1)), P(col, 0.85 * al))
        c.drawCircle(x, y, r * 2.4, P(col, 0.18 * al, blur=6))


def stream(c, x, y, dx, dy, length, spread, t, col, a=1.0, n=6, w=8, speed=0.9, seg=52):
    """Streaks of air: n lines side by side around (x, y), flowing along (dx, dy)."""
    if a <= 0:
        return
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    for i in range(n):
        off = (i / max(1, n - 1) - 0.5) * spread
        u = (t * speed + (i * 0.37) % 1.0) % 1.0
        al = a * math.sin(math.pi * u) ** 0.8
        sx, sy = x + px * off + ux * u * length, y + py * off + uy * u * length
        c.drawLine(sx, sy, sx + ux * seg, sy + uy * seg, P(col, 0.85 * al, stroke=w))


def air_curve(c, p0, p1, p2, t, col, a=1.0, w=8, dash=34, gap=28, speed=210):
    """A curved line of moving dashes (a quadratic curve from p0 through p1 to p2)."""
    if a <= 0:
        return
    path = skia.Path()
    path.moveTo(*p0)
    path.quadTo(*p1, *p2)
    p = P(col, a, stroke=w)
    p.setPathEffect(skia.DashPathEffect.Make([dash, gap], -t * speed))
    c.drawPath(path, p)


def room_bg(c, wall=("#3D4373", "#2A2F57"), floor="#4B4F7A", y0=250, y1=1180):
    """A living room from the side: a strip of ceiling under the HUD, the wall, the floor."""
    vrect(c, 0, 0, W, y0, ["#0B1020", "#151B35"])
    vrect(c, 0, y0, W, y1 - y0, [wall[0], wall[1]])
    for x in range(110, W, 190):
        c.drawRect(R(x, y0, 2, y1 - y0), P("#000000", 0.07))
    c.drawRect(R(0, y0, W, 9), P("#000000", 0.35))
    vrect(c, 0, y1 - 90, W, 90, [("#000000", 0.0), ("#000000", 0.25)])
    vrect(c, 0, y1, W, 110, [shade(floor, 0.08), shade(floor, -0.4)])
    c.drawRect(R(0, y1, W, 4), P("#FFFFFF", 0.16))


def sofa(c, x, y, w, col=SOFA, a=1.0):
    """A sofa from the front with its seat on the floor line y."""
    box(c, x, y - 190, w, 150, shade(col, -0.12), r=34, a=a)
    box(c, x - 26, y - 120, 58, 112, col, r=24, a=a)
    box(c, x + w - 32, y - 120, 58, 112, col, r=24, a=a)
    box(c, x + 14, y - 92, w - 28, 70, shade(col, 0.1), r=26, a=a)
    c.drawRect(R(x + 4, y - 24, 14, 24), P("#1F2538", a))
    c.drawRect(R(x + w - 18, y - 24, 14, 24), P("#1F2538", a))


def fan_blade(cx, cy, ang, r0, r1, hw0, hw1):
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    p = skia.Path()
    for i, (r, o) in enumerate(((r0, -hw0), (r1, -hw1), (r1, hw1), (r0, hw0))):
        x, y = cx + r * ca - o * sa, cy + K_FAN * (r * sa + o * ca)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    return p


def ceiling_fan(c, cx, cy, ang, s=1.0, blur=0.0, a=1.0, ceil=None, lever=0.0, accent="#F59E0B"):
    """A ceiling fan seen from the side and a little above: four blades round a motor housing at (cx, cy).
    ang: where blade 0 points (degrees); blur 0..1 turns the blades into a soft disk; ceil = y of the ceiling (draws the
    rod up to it); lever -1..1 slides the little switch on the motor (-1 summer, 1 winter)."""
    r0, r1 = 62 * s, 330 * s
    order = sorted(((math.sin(math.radians(ang + 90 * k)), ang + 90 * k, k) for k in range(4)))
    ba = a * (1 - 0.75 * blur)

    def blade(ak, k):
        col = accent if k == 0 else WOOD
        p = fan_blade(cx, cy, ak, r0, r1, 20 * s, 34 * s)
        c.drawPath(p, P(shade(col, -0.32), ba, stroke=10 * s))
        c.drawPath(p, P(col, ba))

    if ceil is not None:
        c.drawRect(R(cx - 7 * s, ceil, 14 * s, cy - 56 * s - ceil), P("#6B7280", a))
        c.drawRRect(rr(cx - 36 * s, ceil - 4, 72 * s, 26 * s, 8 * s), P("#4B5563", a))
    for _, ak, k in order[:2]:
        blade(ak, k)
    if blur > 0:
        disk = R(cx - r1, cy - K_FAN * r1 - 4, 2 * r1, 2 * K_FAN * r1 + 8)
        c.drawOval(disk, P(WOOD, 0.3 * blur * a))
        c.drawOval(disk, P("#FFFFFF", 0.2 * blur * a, stroke=6 * s))
    c.drawRRect(rr(cx - 34 * s, cy - 66 * s, 68 * s, 30 * s, 10 * s), P("#4B5563", a))
    cyl(c, cx - 62 * s, cy - 46 * s, 124 * s, 76 * s, "#8B93A6", r=30 * s, a=a)
    c.drawRRect(rr(cx - 66 * s, cy + 14 * s, 132 * s, 18 * s, 9 * s), P("#4B5563", a))
    sx, sy = cx + 30 * s, cy - 8 * s                                       # the little switch on the motor
    c.drawRRect(rr(sx - 24 * s, sy - 11 * s, 48 * s, 22 * s, 11 * s), P("#111827", a))
    c.drawCircle(sx + lever * 12 * s, sy, 10 * s, P("#FDE68A", a))
    for _, ak, k in order[2:]:
        blade(ak, k)


def thermostat(c, x, y, s, label, a=1.0, col=COOL):
    """A wall thermostat with a digital reading."""
    if a <= 0:
        return
    c.drawRRect(rr(x - 74 * s, y - 74 * s, 148 * s, 148 * s, 28 * s), P("#E2E8F0", a))
    c.drawRRect(rr(x - 74 * s, y - 74 * s, 148 * s, 148 * s, 28 * s), P("#94A3B8", a, stroke=5 * s))
    c.drawRRect(rr(x - 56 * s, y - 54 * s, 112 * s, 108 * s, 16 * s), P("#0F172A", a))
    text(c, label, x, y + 22 * s, 58 * s, col, "Poppins-Black", a=a)


def wall_switch(c, x, y, s, on, a=1.0):
    """A light-switch plate on the wall; on 0..1 (1 = up = on)."""
    c.drawRRect(rr(x - 42 * s, y - 66 * s, 84 * s, 132 * s, 14 * s), P("#E5E7EB", a))
    c.drawRRect(rr(x - 42 * s, y - 66 * s, 84 * s, 132 * s, 14 * s), P("#9CA3AF", a, stroke=4 * s))
    c.drawRRect(rr(x - 22 * s, y - 42 * s, 44 * s, 84 * s, 10 * s), P("#9CA3AF", a))
    ky = y + (1 - 2 * on) * 20 * s
    c.drawRRect(rr(x - 18 * s, ky - 22 * s, 36 * s, 44 * s, 9 * s), P("#F8FAFC" if on > 0.5 else "#64748B", a))


def bolt(c, x, y, s, col="#FACC15", a=1.0):
    """A little lightning bolt."""
    if a <= 0:
        return
    p = skia.Path()
    for i, (px, py) in enumerate(((10, -40), (-18, 4), (-2, 4), (-12, 40), (20, -6), (4, -6))):
        p.moveTo(x + px * s, y + py * s) if i == 0 else p.lineTo(x + px * s, y + py * s)
    p.close()
    c.drawPath(p, P(col, a))
    c.drawPath(p, P(shade(col, -0.35), a, stroke=3 * s))


def meter(c, x, y, r, level, t, a=1.0):
    """A round electric meter: the needle shows how much power is going."""
    if a <= 0:
        return
    c.drawCircle(x, y + 8, r, P("#000000", 0.35 * a, blur=14))
    c.drawCircle(x, y, r, P("#E2E8F0", a))
    c.drawCircle(x, y, r * 0.88, P("#0F172A", a))
    for i in range(9):
        ang = math.radians(-210 + i * 30)
        c.drawLine(x + math.cos(ang) * r * 0.66, y + math.sin(ang) * r * 0.66, x + math.cos(ang) * r * 0.78,
                   y + math.sin(ang) * r * 0.78, P("#94A3B8", a, stroke=5))
    ang = math.radians(-210 + 240 * clamp(level)) + math.sin(t * 17) * 0.025 * clamp(level)
    col = WARN if level > 0.6 else GOOD
    c.drawLine(x, y, x + math.cos(ang) * r * 0.7, y + math.sin(ang) * r * 0.7, P(col, a, stroke=8))
    c.drawCircle(x, y, r * 0.09, P("#F8FAFC", a))
    bolt(c, x, y + r * 0.4, r / 150, "#FACC15", a)


def breath(c, x, y, t, a=1.0, face=1):
    """Puffs of cold breath."""
    if a <= 0:
        return
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1.0
        c.drawCircle(x + face * u * 60, y - u * 40, 10 + 16 * u, P("#E0F2FE", 0.55 * (1 - u) * a))


class FanSwitch(EpisodeV2):
    BUILD_NO = 139
    LOOK = 3
    FIRST_SET = "room"
    CLEAR = "#0B1020"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "CEILING FAN", "ar_sa": "مروحة السقف"}
    EMPH = {"en": ["CEILING", "COOLER", "SWITCH", "MOTOR", "BLADES", "BREEZE", "SKIN", "WARM", "FLOATS", "DRAFT", "OTHER",
                   "DOWN", "EMPTY", "POWER", "THERMOSTAT", "SAME", "LESS", "OFF", "FOLLOW", "AIRPLANE", "SUMMER",
                   "WINTER", "FOUR", "CONGRATS", "YOURSELF", "CHAIR", "ONCE"],
            "ar_sa": ["مروحة", "تبرد", "مفتاح", "الريش", "نسيم", "جلدك", "الدافي", "تيار", "بالعكس", "ينزل", "فاضية",
                      "كهرباء", "المكيف", "أقل", "طفها", "تابعنا", "طيارة", "الصيف", "الشتاء", "درجتين", "مبروك",
                      "بنفسك", "الكرسي", "مرة"]}
    KEYS = {"ar_sa": {
        ("hook", "CEILING"): "مروحة", ("hook", "COOLER"): "تبرد",
        ("break1", "MOVES"): "تحرك", ("break1", "MOTOR"): "موتورها", ("break1", "SWITCH"): "مفتاح",
        ("fix1", "BLADES"): "الريش", ("fix1", "BREEZE"): "نسيم", ("fix1", "HEAT"): "حرارة", ("fix1", "SKIN"): "جلدك",
        ("fix1", "COOLER"): "بالبرد",
        ("break2", "WARM"): "الدافي", ("break2", "FLOATS"): "يطلع", ("break2", "WINTER"): "الشتاء",
        ("break2", "CEILING"): "السقف",
        ("fix2", "DRAFT"): "تيار", ("fix2", "OTHER"): "بالعكس", ("fix2", "SLOWLY"): "ببطء", ("fix2", "DOWN"): "وينزل",
        ("break3", "EMPTY"): "فاضية", ("break3", "NOBODY"): "أحد", ("break3", "POWER"): "كهرباء",
        ("fix3", "RAISE"): "ترفع", ("fix3", "SAME"): "مرتاح", ("fix3", "CONDITIONER"): "فالمكيف", ("fix3", "LESS"): "أقل",
        ("break4", "COOLS"): "تبردك", ("break4", "WALK"): "طلعت", ("break4", "NOBODY"): "أحد",
        ("fix4", "OFF"): "طفها", ("fix4", "LEAVE"): "تطلع",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "AIRPLANE"): "طيارة",
        ("reveal", "SWITCH"): "المفتاح", ("reveal", "COUNTERCLOCKWISE"): "عقارب", ("reveal", "SUMMER"): "الصيف",
        ("reveal", "CLOCKWISE"): "يرفعه", ("reveal", "WINTER"): "الشتاء",
        ("stat", "FOUR"): "درجتين", ("stat", "THERMOSTAT"): "ترفع", ("stat", "GO"): "المكيف",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SWITCH"): "المفتاح", ("tag", "MOTOR"): "الموتور", ("tag", "CHAIR"): "الكرسي", ("tag", "ONCE"): "مرة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: an airplane's dimmed lights"),
                   "stat": [("4°F", "HIGHER"), ("A/C", "WORKS LESS"), ("SAME", "COMFORT")],
                   "L": {"same": "NOT ONE DEGREE COOLER", "why": "WHY A SWITCH?", "tilted": "TILTED BLADES",
                         "breeze": "A BREEZE ON YOU", "skin": "HEAT LEAVES YOUR SKIN", "feel": "YOU FEEL COOLER",
                         "floats": "WARM AIR FLOATS", "ceiling": "IT SITS BY THE CEILING", "draft": "A COLD DRAFT",
                         "reverse": "TURN THE OTHER WAY", "down": "WARM AIR COMES DOWN", "empty": "AN EMPTY ROOM",
                         "nobody": "COOLS NOBODY", "power": "HOW DOES IT SAVE POWER?", "raise": "RAISE THE THERMOSTAT",
                         "less": "THE A/C WORKS LESS", "walk": "YOU WALK OUT", "spins": "IT SPINS FOR NOBODY",
                         "off": "TURN IT OFF", "summer": "SUMMER: AIR DOWN", "winter": "WINTER: AIR UP",
                         "name": "CEILING FAN", "t0": "75°", "t1": "79°", "motor": "THE SWITCH IS UP THERE",
                         "chair": "SO WE CLIMB A CHAIR"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كابينة طيارة خافتة"),
                      "stat": [("2°C", "أعلى"), ("A/C", "يشتغل أقل"), ("=", "نفس الراحة")],
                      "L": {"same": "ولا درجة أبرد", "why": "ليش مفتاح؟", "tilted": "ريش مايلة", "breeze": "نسيم عليك",
                            "skin": "الحرارة تطلع من جلدك", "feel": "تحس بالبرد", "floats": "الدافي يطلع لفوق",
                            "ceiling": "يتجمع عند السقف", "draft": "تيار بارد", "reverse": "تلف بالعكس",
                            "down": "الدفا ينزل", "empty": "غرفة فاضية", "nobody": "ما تبرّد أحد",
                            "power": "كيف توفر كهرباء؟", "raise": "ارفع حرارة المكيف", "less": "المكيف يشتغل أقل",
                            "walk": "تطلع من الغرفة", "spins": "تدور بدون أحد", "off": "طفها", "summer": "الصيف: لتحت",
                            "winter": "الشتاء: لفوق", "name": "مروحة السقف", "t0": "24°", "t1": "26°",
                            "motor": "المفتاح فوق", "chair": "نطلع الكرسي"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "ceiling": ("hook", "CEILING", 0.15), "cooler0": ("hook", "COOLER", 0.9),
            "moves": ("break1", "MOVES", 0.25), "motor": ("break1", "MOTOR", 0.6), "switch": ("break1", "SWITCH", 0.88),
            "blades": ("fix1", "BLADES", 0.15), "breeze": ("fix1", "BREEZE", 0.35), "heat": ("fix1", "HEAT", 0.55),
            "skin": ("fix1", "SKIN", 0.7), "cooler": ("fix1", "COOLER", 0.93),
            "warm": ("break2", "WARM", 0.1), "floats": ("break2", "FLOATS", 0.35), "winter": ("break2", "WINTER", 0.6),
            "ceil2": ("break2", "CEILING", 0.9),
            "draft": ("fix2", "DRAFT", 0.2), "other": ("fix2", "OTHER", 0.5), "slowly": ("fix2", "SLOWLY", 0.65),
            "down": ("fix2", "DOWN", 0.95),
            "empty": ("break3", "EMPTY", 0.3), "nobody": ("break3", "NOBODY", 0.55), "power": ("break3", "POWER", 0.92),
            "raise": ("fix3", "RAISE", 0.3), "same": ("fix3", "SAME", 0.55), "cond": ("fix3", "CONDITIONER", 0.78),
            "less": ("fix3", "LESS", 0.95),
            "cools": ("break4", "COOLS", 0.2), "walk": ("break4", "WALK", 0.6), "nobody4": ("break4", "NOBODY", 0.95),
            "off": ("fix4", "OFF", 0.5), "leave": ("fix4", "LEAVE", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "airplane": ("cta", "AIRPLANE", 0.85),
            "sw2": ("reveal", "SWITCH", 0.05), "ccw": ("reveal", "COUNTERCLOCKWISE", 0.3),
            "summer": ("reveal", "SUMMER", 0.5), "cw": ("reveal", "CLOCKWISE", 0.68), "winter2": ("reveal", "WINTER", 0.93),
            "s1": ("stat", "FOUR", 0.1), "s2": ("stat", "THERMOSTAT", 0.6), "s3": ("stat", "GO", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_switch": ("tag", "SWITCH", 0.1), "t_motor": ("tag", "MOTOR", 0.3), "t_chair": ("tag", "CHAIR", 0.75),
            "t_once": ("tag", "ONCE", 0.95)})
        T["why1"] = max(T["switch"], s("break1") + 0.5)
        T["feel1"] = max(T["cooler"], T["skin"] + 0.5)
        T["ceil1"] = max(T["ceil2"], T["warm"] + 0.6)
        T["other"] = max(T["other"], T["draft"] + 1.0)
        T["down1"] = max(min(T["down"], e("fix2") - 0.6), T["other"] + 1.2)
        T["power1"] = max(T["power"], T["empty"] + 0.6)
        T["less1"] = max(T["less"], T["raise"] + 0.9)
        T["nob1"] = max(T["nobody4"], T["walk"] + 0.5)
        T["off1"] = max(T["off"], s("fix4") + 0.3)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        self.cut(s("fix1") - 0.12, "skin", 1)
        self.cut(s("break2") - 0.12, "winter", -1)
        self.cut(s("break3") - 0.12, "bill", 1)
        self.cut(s("break4") - 0.12, "leave", -1)
        self.cut(s("cta") - 0.12, "room", 1)
        self.cut(s("reveal") - 0.12, "switch", -1)
        self.cut(s("closer") - 0.12, "room", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["why1"], T["feel1"]), (T["ceil1"], T["down1"]), (T["power1"], T["less1"]), (T["nob1"], T["off1"])]
        self.shakes = [(T["ceiling"] - 0.1, 0.3, 6), (T["feel1"], 0.3, 5), (T["draft"], 0.4, 8), (T["down1"] - 0.3, 0.3, 5),
                       (T["less1"], 0.3, 5), (T["off1"], 0.35, 8), (T["cw"], 0.3, 5), (s("closer") + 0.2, 0.35, 6),
                       (T["t_once"], 0.35, 7)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1F2B4D", "#0B1020"])

    def shirt(self, i=0):
        return ("#FB7185", "#34D399", "#FBBF24")[i % 3]

    # ------------------------------------------------------------------ set: room (hook, break1, cta, closer)
    def draw_room(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.3, 0.3
        room_bg(c)
        window_night(c, 800, 380, 200, 290, t)
        sofa(c, 650, 1180, 320)
        cx, cy = 620, 720
        sp = [(0.0, 2.3), (s("cta") - 0.3, 2.3), (s("cta") + 0.2, 0.9), (s("closer") - 0.2, 0.9), (s("closer") + 0.4, 1.6)]
        ang, bl, v = spin(t, sp), clamp((vel(t, sp) - 1.1) / 1.0), vel(t, sp)
        thermostat(c, 150, 540, 1.0, self.L["t0"])
        stream(c, cx, 800, 0, 1, 360, 340, t, COOL, a=0.7 * clamp(v / 2.3), n=7)
        pose = {"hook": "stand", "break1": "look", "cta": "stand"}.get(ph, "cheer")
        person(c, 340, 1180, 330, self.shirt(0), t, pose=pose, face=1, hair="#1F1A17")
        if ph == "closer":
            add_glow(c, cx, 700, 460, "#FFD9A0", 0.22)
        ceiling_fan(c, cx, cy, ang, 1.0, blur=bl, ceil=250, lever=-1)
        if ph == "break1":
            sx, sy = cx + 30, cy - 8                                      # the little switch: ring and a magnifier
            k = e_out(prog(t, T["motor"] - 0.3, T["motor"] + 0.2))
            if k > 0:
                lx, ly, lr = 800, 1010, 150
                c.drawCircle(sx, sy, 40 + 6 * math.sin(t * 9), P(HILITE, 0.95 * k, stroke=6))
                c.drawLine(sx + 18, sy + 36, lx - 70, ly - lr + 24, P(HILITE, 0.6 * k, stroke=5))
                c.save()
                c.clipRRect(rr(lx - lr * k, ly - lr * k, 2 * lr * k, 2 * lr * k, lr * k), skia.ClipOp.kIntersect, True)
                vrect(c, lx - lr, ly - lr, 2 * lr, 2 * lr, ["#26304F", "#161B33"])
                c.translate(lx, ly)
                c.scale(3.6, 3.6)
                c.translate(-sx, -sy)
                ceiling_fan(c, cx, cy, ang, 1.0, blur=bl, lever=-1)
                c.restore()
                c.drawCircle(lx, ly, lr * k, P(HILITE, 0.95 * k, stroke=7))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A2D4A", "#05070F"]))

    def ui_room(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "same", max(T["ceiling"] + 0.6, T["cooler0"] - 1.3), s("break1") + 0.15, accent=HILITE, size=50)
        elif ph == "break1":
            self.chip(540, 330, "why", T["motor"] - 0.5, s("fix1") - 0.1, accent=HILITE, size=54)
            self.badge("alert", T["why1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["why1"], 1.0)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: skin (fix1)
    def draw_skin(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (700, 300), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#0F1F2E", "#143349", "#0B1A26"], [0.0, 0.5, 1.0])
        cool = e_io(prog(t, T["heat"], T["feel1"]))
        k = e_back(prog(t, T["blades"] - 0.5, T["blades"] - 0.1))
        air = prog(t, T["breeze"] - 0.3, T["breeze"] + 0.2)
        # the person, big, facing the blade
        col = mix("#E8B48A", "#A9D3F0", 0.8 * cool)
        person(c, 300, 1200, 600, self.shirt(0), t, pose="stand", face=1, hair="#1F1A17", skin=col)
        if cool > 0:
            add_glow(c, 380, 840, 300, COOL, 0.22 * cool)
        # one blade in profile, tilted, moving left
        c.save()
        c.translate(770, 540 - 80 * (1 - k))
        c.rotate(14)
        c.drawRRect(rr(-270, -20, 540, 54, 24), P("#000000", 0.3, blur=14))
        c.drawRRect(rr(-270, -26, 540, 52, 24), lin_paint(0, -26, 0, 26, [shade(WOOD, 0.15), WOOD, "#8A5F33"]))
        c.restore()
        if k > 0.2:
            for j in range(3):
                c.drawLine(900 + j * 45, 600 + j * 22, 1040 + j * 20, 600 + j * 22, P("#FFFFFF", 0.4 * k * (1 - j * 0.3), stroke=7))
            c.drawLine(990, 440, 760, 440, P("#FFFFFF", 0.85 * k, stroke=10))
            c.drawLine(760, 440, 800, 412, P("#FFFFFF", 0.85 * k, stroke=10))
            c.drawLine(760, 440, 800, 468, P("#FFFFFF", 0.85 * k, stroke=10))
        # the breeze: curved streaks from under the blade down onto the person
        for i in range(5):
            bx = 560 + i * 95
            by = 540 + (bx - 770) * 0.249 + 34
            air_curve(c, (bx, by), (bx - 150, by + 190), (415, 790 + i * 62), t, "#BAE6FD", a=0.9 * air, w=9)
        # heat dots lift off the skin and ride the air away
        ht = prog(t, T["heat"] - 0.2, T["heat"] + 0.3)
        for i in range(12):
            u = (t * 0.55 + i / 12) % 1.0
            x = 392 + (i % 4) * 8 + u * 190 + math.sin(i * 3 + t * 3) * 10
            y = 760 + (i // 4) * 120 + (i % 3) * 18 - u * 70
            c.drawCircle(x, y, 11 - 5 * u, P(HOTC, 0.95 * (1 - u) * ht))
            c.drawCircle(x, y, 24 - 10 * u, P(HOTC, 0.25 * (1 - u) * ht, blur=7))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1A26", "#05070F"]))

    def ui_skin(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "tilted", T["blades"] - 0.3, T["breeze"] - 0.2, accent="#E2C79B", size=52)
        self.chip(540, 330, "breeze", T["breeze"] - 0.2, T["heat"] - 0.1, accent=COOL, size=52)
        self.chip(540, 330, "skin", T["heat"] - 0.1, T["cooler"] - 0.2, accent=HOTC, size=48)
        self.chip(540, 330, "feel", T["cooler"] - 0.2, s("break2") - 0.12, accent=GOOD, size=52)
        self.badge("check", T["feel1"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: winter (break2, fix2)
    def draw_winter(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.3
        room_bg(c, wall=("#2F3563", "#222749"))
        cx, cy = 600, 590
        warm = e_out(prog(t, T["warm"] - 0.1, T["warm"] + 0.8))
        spread = e_io(prog(t, T["other"] + 0.5, T["down1"]))              # the warm air comes down
        drf = prog(t, T["draft"] - 0.15, T["draft"] + 0.3) * (1 - prog(t, T["other"] - 0.2, T["other"] + 0.2))
        cold = clamp(warm * (1 - spread))
        vrect(c, 0, 250, W, lerp(380, 880, spread), [(HOTC, 0.6 * warm), (HOTC, 0.0)])
        sp = [(0.0, 0.0), (T["draft"] - 0.2, 0.0), (T["draft"] + 0.5, 2.0), (T["other"] - 0.1, 2.0), (T["other"] + 0.6, 0.0),
              (T["other"] + 1.3, -0.7)]
        ang, v = spin(t, sp), vel(t, sp)
        lever = -1 + 2 * e_io(prog(t, T["other"] - 0.15, T["other"] + 0.4))
        if ph == "break2":                                                   # heat wiggles up to the ceiling
            for i in range(7):
                u = (t * 0.35 + i / 7) % 1.0
                x = 120 + i * 140 + math.sin(t * 2 + i) * 14
                c.drawLine(x, 760 - u * 440, x + math.sin(u * 9 + i) * 16, 730 - u * 440, P(HOTC, 0.6 * warm * math.sin(math.pi * u), stroke=8))
        if drf > 0:                                                          # the cold draft
            stream(c, cx - 150, 700, -0.3, 1, 460, 120, t, COOL, a=0.9 * drf, n=5, w=10)
            stream(c, cx + 20, 700, 0.0, 1, 470, 160, t, COOL, a=0.6 * drf, n=4, w=9)
        if ph == "fix2" and t > T["other"] + 0.5:                            # the loops: up the middle, along the ceiling, down the walls
            k = prog(t, T["other"] + 0.5, T["other"] + 1.2)
            for sd in (-1, 1):
                pts = [(cx, 880), (cx, 330), (cx + sd * 500, 330), (cx + sd * 500, 1090), (cx + sd * 230, 1135)]
                flow_dots(c, pts, t, "#FFB26B", a=k, n=15, r=10, speed=0.2, seed=sd)
        shiver = math.sin(t * 58) * 3.5 * cold * (0.4 + 0.6 * drf + 0.3 * (1 - spread))
        px, ph_h = 250, 430
        sk = mix("#E8B48A", "#8FB7E8", 0.7 * cold)
        c.save()
        c.translate(shiver, 0)
        person(c, px, 1180, ph_h, self.shirt(0), t, pose="stand", face=1, hair="#1F1A17", skin=sk)
        c.restore()
        breath(c, px + 50, 820, t, a=cold * 0.9, face=1)
        if spread > 0:
            add_glow(c, px, 1000, 300, "#FFB26B", 0.28 * spread)
        ceiling_fan(c, cx, cy, ang, 0.9, blur=clamp((abs(v) - 1.1) / 1.0), ceil=250, lever=lever)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A2D4A", "#05070F"]))

    def ui_winter(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 330, "floats", T["floats"] - 0.4, T["ceil2"] - 0.5, accent=HOTC, size=52)
            self.chip(540, 330, "ceiling", T["ceil2"] - 0.5, s("fix2") - 0.1, accent=HOTC, size=48)
            self.badge("alert", T["ceil1"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["ceil1"], 1.0)
        else:
            self.chip(540, 330, "draft", T["draft"] - 0.3, T["other"] - 0.3, accent=COOL, size=52)
            self.chip(540, 330, "reverse", T["other"] - 0.3, T["down"] - 0.5, accent=HILITE, size=52)
            self.chip(540, 330, "down", T["down"] - 0.5, s("break3") - 0.12, accent=GOOD, size=50)
            self.badge("check", T["down1"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: bill (break3, fix3)
    def draw_bill(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.3
        room_bg(c)
        sofa(c, 100, 1180, 320, col="#4F5F9E")
        cx, cy = 540, 700
        fix = ph == "fix3"
        up = e_io(prog(t, T["raise"], T["raise"] + 0.6)) if fix else 0.0
        low = e_io(prog(t, T["cond"] - 0.1, T["less1"])) if fix else 0.0
        work = (1.0 - 0.78 * low) if fix else 0.0                       # how hard the air conditioner works
        lvl = 0.88 - 0.58 * low
        # the air conditioner on the wall, top right
        c.drawRRect(rr(650, 470, 360, 110, 30), P("#000000", 0.3, blur=12))
        c.drawRRect(rr(650, 466, 360, 110, 30), lin_paint(0, 466, 0, 576, ["#F1F5F9", "#CBD5E1"]))
        c.drawRRect(rr(676, 540, 308, 18, 9), P("#64748B"))
        c.drawCircle(980 - 24, 494, 8, P(WARN if work > 0.6 else (GOOD if fix else "#64748B")))
        if work > 0:
            stream(c, 800, 580, -0.3, 1, 380, 240, t, "#93C5FD", a=0.85 * work, n=6, w=9)
        thermostat(c, 150, 540, 0.9, self.L["t1"] if up > 0.5 else self.L["t0"], col=WARMC if up > 0.5 else COOL)
        if up > 0:                                                       # the thermostat goes up
            k = e_back(prog(t, T["raise"], T["raise"] + 0.4))
            c.save()
            c.translate(150, 650 - 14 * math.sin(t * 6))
            c.scale(k, k)
            p = skia.Path()
            for i, (px_, py_) in enumerate(((0, -34), (34, 6), (14, 6), (14, 34), (-14, 34), (-14, 6), (-34, 6))):
                p.moveTo(px_, py_) if i == 0 else p.lineTo(px_, py_)
            p.close()
            c.drawPath(p, P(GOOD, 0.95 * up))
            c.restore()
        sp = [(0.0, 2.0)]
        stream(c, cx, 780, 0, 1, 340, 300, t, COOL, a=0.7, n=6)
        if fix:
            person(c, 270, 1176, 300, self.shirt(0), t, pose="sit", face=1, hair="#1F1A17")
        ceiling_fan(c, cx, cy, spin(t, sp), 0.8, blur=0.7, ceil=250, lever=-1)
        meter(c, 860, 1010, 112, lvl, t)
        if work > 0.5 or not fix:                                         # power going to waste
            for i in range(3):
                u = (t * 0.45 + i / 3) % 1.0
                bolt(c, 760 + i * 100, 880 - u * 170, 0.7, "#FACC15", 0.9 * math.sin(math.pi * u) * (1 if not fix else work))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A2D4A", "#05070F"]))

    def ui_bill(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "empty", T["empty"] - 0.3, T["nobody"] - 0.2, accent="#94A3B8", size=54)
            self.chip(540, 330, "nobody", T["nobody"] - 0.2, T["power"] - 0.3, accent=WARN, size=54)
            self.chip(540, 330, "power", T["power"] - 0.3, s("fix3") - 0.1, accent=HILITE, size=50)
            self.badge("alert", T["power1"], s("fix3") - 0.2, x=950, y=700)
            self.red(T["power1"], 1.0)
        else:
            self.chip(540, 330, "raise", T["raise"] - 0.3, T["cond"] - 0.3, accent=WARMC, size=50)
            self.chip(540, 330, "less", T["cond"] - 0.3, s("break4") - 0.12, accent=GOOD, size=52)
            self.badge("check", T["less1"], s("break4") - 0.15, x=950, y=700)

    # ------------------------------------------------------------------ set: leave (break4, fix4)
    def draw_leave(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.3
        room_bg(c)
        doorway(c, 830, 1180, 190, 520)
        cx, cy = 400, 680
        sp = [(0.0, 2.2), (T["off"], 2.2), (T["off"] + 1.8, 0.0)]
        ang, v = spin(t, sp), vel(t, sp)
        on = 1 - e_io(prog(t, T["off"], T["off"] + 0.15))
        wall_switch(c, 735, 880, 0.9, on if ph == "fix4" else 1.0)
        stream(c, cx, 760, 0, 1, 370, 320, t, COOL, a=0.7 * clamp(v / 2.2), n=7)
        fan_on = clamp(v / 2.2)
        for i in range(3):                                               # power going to waste
            u = (t * 0.5 + i / 3) % 1.0
            bolt(c, cx - 190 + i * 190, cy - 110 - u * 170, 0.7, "#FACC15", 0.9 * math.sin(math.pi * u) * fan_on)
        if ph == "break4":
            k = e_io(prog(t, T["cools"] + 0.2, T["walk"] + 1.5))
            px = lerp(330, 915, k)
            al = 1 - prog(t, T["walk"] + 1.2, T["walk"] + 1.6)
            if al > 0:
                person(c, px, 1180, 330, self.shirt(0), t, pose="walk" if 0.02 < k < 0.98 else "stand", face=1,
                       hair="#1F1A17", a=al)
        else:
            k = e_io(prog(t, T["off1"] + 0.6, e("fix4") - 0.05))
            al = prog(t, s("fix4") + 0.05, s("fix4") + 0.35)
            pose = "point" if k < 0.02 else "walk"
            person(c, lerp(660, 915, k), 1180, 330, self.shirt(0), t, pose=pose, face=1, hair="#1F1A17", a=al * (1 - prog(t, e("fix4") - 0.2, e("fix4"))))
        ceiling_fan(c, cx, cy, ang, 0.9, blur=clamp((v - 1.1) / 1.0), ceil=250, lever=-1)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A2D4A", "#05070F"]))

    def ui_leave(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "walk", T["walk"] - 0.3, T["walk"] + 1.1, accent="#94A3B8", size=54)
            self.chip(540, 330, "spins", T["walk"] + 1.1, s("fix4") - 0.1, accent=WARN, size=54)
            self.badge("alert", T["nob1"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["nob1"], 1.0)
        else:
            self.chip(540, 330, "off", s("fix4") + 0.1, s("cta") - 0.12, accent=GOOD, size=60)
            self.badge("check", T["off1"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: switch (reveal, stat)
    def draw_switch(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 260), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#10172E", "#1A2347", "#0F1530"], [0.0, 0.5, 1.0])
        act_s = prog(t, T["ccw"] - 0.3, T["ccw"]) * (1 - prog(t, T["cw"] - 0.4, T["cw"] - 0.1))
        act_w = prog(t, T["cw"] - 0.4, T["cw"] - 0.1)
        pk = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.4))
        for x, mode, act in ((36, "summer", act_s), (550, "winter", act_w)):
            c.save()
            c.translate(0, 80 * (1 - pk))
            mini_room(c, x, 620, 494, 590, mode, t, 0.3 + 0.7 * act, act)
            c.restore()
        sw = prog(t, s("reveal") + 0.05, s("reveal") + 0.35) * (1 - prog(t, s("stat") - 0.15, s("stat") + 0.1))
        if sw > 0:                                                        # the slide switch: summer left, winter right
            lever = -1 + 2 * e_io(prog(t, T["cw"] - 0.5, T["cw"] - 0.1))
            c.drawRRect(rr(380, 444, 320, 66, 33), P("#0B1220", 0.92 * sw))
            c.drawRRect(rr(380, 444, 320, 66, 33), P("#94A3B8", 0.9 * sw, stroke=5))
            c.drawCircle(420, 477, 12, P("#FACC15", sw))
            for j in range(3):
                an = math.radians(j * 60)
                c.drawLine(660 - math.cos(an) * 14, 477 - math.sin(an) * 14, 660 + math.cos(an) * 14, 477 + math.sin(an) * 14,
                           P("#BAE6FD", sw, stroke=4))
            kx = 540 + lever * 96
            c.drawCircle(kx, 477, 27, P("#FDE68A", sw))
            c.drawCircle(kx, 477, 27, P("#B45309", 0.8 * sw, stroke=4))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0F1530", "#05070F"]))

    def ui_switch(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 330, "summer", T["ccw"] - 0.2, T["cw"] - 0.3, accent=COOL, size=52)
            self.chip(540, 330, "winter", T["cw"] - 0.3, s("stat") - 0.1, accent=HOTC, size=52)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (700, 420), 0.4, 0.25
        room_bg(c, wall=("#3A3F6E", "#2A2F57"))
        sofa(c, 70, 1180, 300)
        cx, cy = 560, 640
        ceiling_fan(c, cx, cy, 35, 1.0, ceil=250, lever=-1)
        wob = math.sin(t * 8.5) * (1.2 + 3.2 * prog(t, T["t_motor"], T["t_chair"]))
        c.save()
        c.translate(700, 1180)
        c.rotate(wob)
        c.translate(-700, -1180)
        stool(c, 700, 1180)
        pose = "shrug" if t > T["t_once"] - 0.1 else "point"
        person(c, 700, 1180 - 224, 330, self.shirt(1), t, pose=pose, face=-1, hair="#1F1A17")
        c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A2D4A", "#05070F"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 330, "motor", T["t_switch"] - 0.2, T["t_chair"] - 0.3, accent=COOL, size=50)
        self.chip(540, 330, "chair", T["t_chair"] - 0.3, self.duration + 1, accent=HILITE, size=54)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 90.0), -18), (T["ceiling"], sfx.whoosh(0.7, True, 61), -8), (T["cooler0"], sfx.tick(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 62), -6), (T["motor"], sfx.click(63), -6),
               (T["why1"], sfx.womp(), -10), (T["why1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["blades"], sfx.whirr(1.2, 160.0, 230.0, 65), -14),
               (T["breeze"], sfx.whoosh(0.9, True, 66), -10), (T["feel1"], sfx.ding(), -8),
               (T["feel1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 67), -6), (T["warm"], sfx.hiss(1.0, 68), -16),
               (T["ceil1"], sfx.womp(), -10), (T["ceil1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["draft"], sfx.whoosh(0.8, True, 69), -8), (T["other"], sfx.click(70), -4),
               (T["other"] + 0.5, sfx.whirr(1.4, 230.0, 120.0, 71), -14), (T["down1"], sfx.ding(), -8),
               (T["down1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 72), -6), (T["empty"], sfx.tick(), -8),
               (T["power1"], sfx.womp(), -10), (T["power1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["raise"], sfx.beep(1500.0, 0.08), -10), (T["raise"] + 0.2, sfx.pop(73), -6),
               (T["less1"], sfx.ding(), -8), (T["less1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 74), -6), (T["walk"], sfx.tick(), -8),
               (T["nob1"], sfx.womp(), -10), (T["nob1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["off"], sfx.click(75), -2), (T["off"] + 0.1, sfx.power_down(1.3, 76), -10), (T["off1"], sfx.ding(), -8),
               (T["off1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["ccw"] - 0.3, sfx.click(95), -6),
               (T["cw"] - 0.3, sfx.click(96), -6), (T["winter2"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_motor"], sfx.creak(0.8, 105), -12),
               (T["t_once"], sfx.womp(), -8)]
        return ev


# ---------------------------------------------------------------------------------------------- pieces used by the sets
def doorway(c, x, y1, w=190, h=520):
    """An open doorway to a bright hall."""
    c.drawRRect(rr(x - 14, y1 - h - 14, w + 28, h + 14, 8), P("#171B30"))
    vrect(c, x, y1 - h, w, h, ["#FFF1C9", "#FFD38A"])
    add_glow(c, x + w / 2, y1 - h / 2, 220, "#FFE9B8", 0.35)


def stool(c, x, y, a=1.0):
    """A wooden stool from the side: the seat is 224 high."""
    for dx in (-84, 84):
        c.drawLine(x + dx * 0.9, y - 214, x + dx * 1.2, y, P("#5B3A22", a, stroke=16))
    c.drawRRect(rr(x - 110, y - 240, 220, 34, 12), P("#8A5F33", a))
    c.drawRRect(rr(x - 110, y - 240, 220, 9, 4), P("#FFFFFF", 0.22 * a))


def mini_room(c, x, y, w, h, mode, t, a, glow):
    """One panel of the reveal: a room cut-away with the fan turning one way and the air moving (mode summer / winter)."""
    sm = mode == "summer"
    c.save()
    c.clipRRect(rr(x, y, w, h, 34), skia.ClipOp.kIntersect, True)
    vrect(c, x, y, w, h, ["#2B6A9E", "#173152"] if sm else ["#2B2F6B", "#171A3E"])
    c.drawRect(R(x, y, w, 36), P("#0B1020", 0.7))
    cx = x + w / 2
    ang = spin(t, [(0.0, 1.5 if sm else -0.6)])
    if sm:
        stream(c, cx, y + 240, 0, 1, 260, 220, t, COOL, a=0.95 * a, n=5, w=7, seg=44)
    else:
        for sd in (-1, 1):
            pts = [(cx, y + 300), (cx, y + 92), (cx + sd * 205, y + 92), (cx + sd * 205, y + 480), (cx + sd * 80, y + 510)]
            flow_dots(c, pts, t, "#FFB26B", a=a, n=9, r=8, speed=0.2, seed=sd)
    person(c, cx, y + h - 44, 190, "#FB7185", t, pose="stand", face=1, hair="#1F1A17")
    ceiling_fan(c, cx, y + 170, ang, 0.5, blur=0.7 if sm else 0.0, ceil=y + 36, lever=-1 if sm else 1)
    ix, iy = x + 56, y + 84                                               # the sun or a snowflake
    if sm:
        c.drawCircle(ix, iy, 16, P("#FACC15", 0.95))
        for j in range(8):
            an = math.radians(j * 45)
            c.drawLine(ix + math.cos(an) * 24, iy + math.sin(an) * 24, ix + math.cos(an) * 34, iy + math.sin(an) * 34,
                       P("#FACC15", 0.95, stroke=5))
    else:
        for j in range(3):
            an = math.radians(j * 60)
            c.drawLine(ix - math.cos(an) * 28, iy - math.sin(an) * 28, ix + math.cos(an) * 28, iy + math.sin(an) * 28,
                       P("#BAE6FD", 0.95, stroke=5))
    if glow < 1:
        c.drawRect(R(x, y, w, h), P("#0B1020", 0.35 * (1 - glow)))
    c.restore()
    c.drawRRect(rr(x, y, w, h, 34), P(COOL if sm else HOTC, 0.95 * glow, stroke=7))


NAME = "fanswitch"
EPISODE = FanSwitch
