"""Episode 158 - car differential (when a car turns, the outer wheel rolls farther than the inner one, so the wheels must turn at
different speeds although one engine drives both: small gears between the two half shafts let one gain speed while the other
loses it; but the push goes to the easiest wheel, so on ice one wheel spins and takes it all; a limited slip adds clutch plates
that link the wheels; a wheel lifted into the air spins freely and the car stays stuck, so off-road cars use a locking
differential that splits the push fifty-fifty; locked wheels cannot differ, so on a road a tyre would drag in every turn; new
cars use sensors and brake the spinning wheel so the push moves to the grippy one; in a quarter turn the outer wheel rolls about
two meters farther).  v2 look, look-3 finish.  A made-up car and gears, no brand, no faces.

Sets: car (hook: a car turns, the outer wheel spins faster; break1: one engine, one solid axle, "?"; cta; reveal: the gears
between the wheels spin, one gains speed and one loses it; closer), gears (fix1: the differential cut open), ice (break2: the push
goes to the wheel on ice; fix2: clutch plates link the wheels), air (break3: a wheel lifted into the air spins, the car is stuck;
fix3: the locking differential, 50/50), lock (break4: a locked axle makes the inner tyre drag in a turn; fix4: sensors and a
brake on the spinning wheel), stat (a quarter turn: the outer wheel rolls two meters farther, as tall as a door), lazy (tag: the
laziest wheel gets all the effort).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from plasmaball import alert_tri  # noqa: F401
from shampoo import star4  # noqa: F401

PUSH, GOLD, GREEN, CYAN, BLUE, VIO, PINK, REDG = "#FF8A3D", "#FBBF24", "#34D399", "#7DD3FC", "#60A5FA", "#A78BFA", "#F472B6", "#FF4D5E"
STEEL = "#CBD5E1"
CAR_L, CAR, CAR_D = "#93C5FD", "#3B82F6", "#1E40AF"
ORANGE_C = "#FB923C"


def lerp_col(c0, c1, k):
    """Blend two #RRGGBB colours."""
    return mix(c0, c1, clamp(k))


def travel(t, pts):
    """Distance covered by something whose speed goes linearly through the points (time, speed); constant before and after."""
    d = pts[0][1] * min(t, pts[0][0])
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t0:
            break
        te = min(t, t1)
        d += (v0 + lerp(v0, v1, (te - t0) / max(1e-6, t1 - t0))) / 2.0 * (te - t0)
    if t > pts[-1][0]:
        d += pts[-1][1] * (t - pts[-1][0])
    return d


# ---------------------------------------------------------------------------------------------- parts
def tire(c, x, y, w=110, h=300, scroll=0.0, a=1.0, glow=0.0, red=0.0):
    """A tyre seen from above: dark, with slanted tread bars that scroll with the wheel's speed."""
    if a <= 0.01:
        return
    if glow > 0.02:
        c.drawRRect(rr(x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, 30), P(GOLD, 0.6 * glow * a, blur=24))
    body = rr(x - w / 2, y - h / 2, w, h, 26)
    c.drawRRect(body, lin_paint(x - w / 2, 0, x + w / 2, 0, ["#3B4658", "#111827", "#3B4658"], [0.0, 0.5, 1.0], a))
    c.save()
    clip = skia.Path()
    clip.addRRect(body)
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    step = max(18.0, h / 9.0)
    yy = y - h / 2 - step + (scroll % step)
    while yy < y + h / 2 + step:
        c.drawLine(x - w / 2 + 8, yy, x + w / 2 - 8, yy + 9, P("#5B6578", 0.95 * a, stroke=max(4.0, w * 0.06)))
        yy += step
    if red > 0.02:
        c.drawRect(R(x - w / 2, y - h / 2, w, h), P(REDG, 0.55 * red * a))
    c.restore()
    c.drawRRect(body, P("#A7B0C0", 0.75 * a, stroke=3))


def chevrons(c, x, y, n, a=1.0, col=GREEN, size=26):
    """n stacked up-chevrons: how fast a wheel goes."""
    for i in range(n):
        yy = y - i * size * 0.95
        path = skia.Path()
        path.moveTo(x - size, yy + size * 0.5)
        path.lineTo(x, yy - size * 0.4)
        path.lineTo(x + size, yy + size * 0.5)
        c.drawPath(path, P("#0B1030", 0.55 * a, stroke=14))
        c.drawPath(path, P(col, a * (1 - 0.1 * i), stroke=8))


def gear(c, x, y, r, teeth=12, rot=0.0, a=1.0, col=STEEL, hub=0.3, glow=0.0):
    if a <= 0.01:
        return
    if glow > 0.02:
        add_glow(c, x, y, r * 1.8, GOLD, 0.7 * glow * a)
    path = skia.Path()
    n = teeth * 4
    for i in range(n):
        ang = math.radians(rot + i * 360.0 / n)
        rr_ = r if (i % 4) in (0, 1) else r * 0.8
        px, py = x + math.cos(ang) * rr_, y + math.sin(ang) * rr_
        path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
    path.close()
    c.drawPath(path, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.4, [shade(col, 0.25), col, shade(col, -0.35)], [0.0, 0.55, 1.0], a))
    c.drawPath(path, P("#FFFFFF", 0.55 * a, stroke=3))
    if hub > 0:
        for k in range(3):
            ang = math.radians(rot + k * 120)
            c.drawLine(x, y, x + math.cos(ang) * r * 0.64, y + math.sin(ang) * r * 0.64, P("#475569", 0.6 * a, stroke=max(3.0, r * 0.1)))
        c.drawCircle(x, y, r * hub, P("#334155", a))
        c.drawCircle(x, y, r * hub, P("#FFFFFF", 0.4 * a, stroke=2.5))


def shaft(c, x0, x1, y, a=1.0, w=26):
    c.drawRRect(rr(min(x0, x1), y - w / 2, abs(x1 - x0), w, w / 2), lin_paint(0, y - w / 2, 0, y + w / 2, ["#F1F5F9", "#94A3B8", "#475569"], None, a))


def push_arrow(c, x0, y0, x1, y1, w, a=1.0):
    """A thick glowing arrow for the push (the engine's turning force)."""
    if a <= 0.02 or w < 2:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    ln = math.hypot(x1 - x0, y1 - y0)
    hl = min(ln * 0.5, w * 1.5)
    ex, ey = x1 - math.cos(ang) * hl, y1 - math.sin(ang) * hl
    c.drawLine(x0, y0, ex, ey, P(PUSH, 0.4 * a, stroke=w * 1.8, blur=10))
    c.drawLine(x0, y0, ex, ey, P(PUSH, a, stroke=w))
    c.drawLine(x0, y0, ex, ey, P("#FFE7C7", 0.9 * a, stroke=max(2.0, w * 0.3)))
    nx, ny = -math.sin(ang), math.cos(ang)
    poly(c, [(x1, y1), (ex + nx * w * 0.95, ey + ny * w * 0.95), (ex - nx * w * 0.95, ey - ny * w * 0.95)], PUSH, a)


def padlock(c, x, y, s=1.0, a=1.0, closed=1.0):
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sh = skia.Path()
    sh.moveTo(-26, -6)
    sh.lineTo(-26, -34 - 14 * (1 - closed))
    sh.addArc(R(-26, -76 - 14 * (1 - closed), 52, 84), 180, 180)
    sh.lineTo(26, -6 if closed > 0.5 else -26)
    c.drawPath(sh, P("#E2E8F0", a, stroke=12))
    c.drawRRect(rr(-46, -8, 92, 74, 14), lin_paint(0, -8, 0, 66, ["#FDE68A", "#FBBF24", "#B45309"], None, a))
    c.drawRRect(rr(-46, -8, 92, 74, 14), P("#FFFFFF", 0.7 * a, stroke=3.5))
    c.drawCircle(0, 24, 9, P("#78350F", a))
    c.drawRRect(rr(-4, 24, 8, 26, 4), P("#78350F", a))
    c.restore()


def wheel_rear(c, x, y, r, rot, a=1.0, blur=0.0):
    """A wheel seen from behind: tyre, rim, spokes (rot degrees)."""
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, rad_paint(x, y, r, ["#4B5563", "#1F2937", "#0B1220"], [0.0, 0.7, 1.0], a))
    c.drawCircle(x, y, r, P("#9CA3AF", 0.7 * a, stroke=3.5))
    c.drawCircle(x, y, r * 0.62, rad_paint(x - 6, y - 6, r * 0.7, ["#F1F5F9", "#94A3B8", "#475569"], [0.0, 0.6, 1.0], a))
    for k in range(5):
        an = math.radians(rot + k * 72)
        c.drawLine(x, y, x + math.cos(an) * r * 0.58, y + math.sin(an) * r * 0.58, P("#334155", 0.9 * a, stroke=max(5.0, r * 0.1)))
    c.drawCircle(x, y, r * 0.14, P("#1E293B", a))
    if blur > 0.02:
        for k in range(3):
            arc = skia.Path()
            arc.addArc(R(x - r * 1.18 - k * 14, y - r * 1.18 - k * 14, (r * 1.18 + k * 14) * 2, (r * 1.18 + k * 14) * 2), rot * 1.3 + k * 120, 55)
            c.drawPath(arc, P("#FFFFFF", 0.7 * blur, stroke=7))


def car_top(c, x, y, s=1.0, a=1.0, rot=0.0, scr_in=0.0, scr_out=0.0, glow_out=0.0, skid=0.0, t=0.0, lock=0.0):
    """A car from above (front up): blue body, windscreen, four tyres.  Left wheels = inner, right wheels = outer in a left turn."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if skid > 0.02:
        for j in range(2):
            p = skia.Path()
            p.moveTo(-190 - 12 * j, 150)
            p.quadTo(-190 - 70 - 12 * j, 330, -190 - 190 - 12 * j, 470)
            c.drawPath(p, P("#05070F", 0.7 * skid * a, stroke=14))
        for q in range(4):
            u = ((t * 1.1) + q * 0.25) % 1.0
            add_glow(c, -190 - 50 * u - 20, 170 + 160 * u, 38 + 40 * u, "#CBD5E1", 0.6 * skid * (1 - u) * a, mode=skia.BlendMode.kSrcOver)
    for wx, scr, gl in ((-190, scr_in, 0.0), (190, scr_out, glow_out)):
        for wy in (-150, 150):
            tire(c, wx, wy, 72, 150, scr, a, glow=gl)
    c.drawRRect(rr(-150, -265, 300, 560, 80), P("#000000", 0.4 * a, blur=16))
    body = rr(-150, -280, 300, 560, 80)
    c.drawRRect(body, lin_paint(-150, -280, 150, 280, [CAR_L, CAR, CAR_D], [0.0, 0.5, 1.0], a))
    c.drawRRect(body, P("#FFFFFF", 0.6 * a, stroke=3.5))
    poly(c, [(-100, -120), (100, -120), (116, -40), (-116, -40)], "#0F1B3D", 0.95 * a)
    c.drawRRect(rr(-100, 30, 200, 120, 24), P("#0F1B3D", 0.9 * a))
    c.drawRRect(rr(-84, -270, 44, 18, 8), P("#FEF9C3", a))
    c.drawRRect(rr(40, -270, 44, 18, 8), P("#FEF9C3", a))
    if lock > 0.02:
        padlock(c, 0, 96, 0.85 * lock, a, 1.0)
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class Differential(Mix, EpisodeV2):
    BUILD_NO = 158
    LOOK = 3
    FIRST_SET = "car"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((540,), (540,))
    STAT_KEYS = ("s1",)
    STAT_W = 640
    TITLE = {"en": "CAR DIFFERENTIAL", "ar_sa": "دفرنس سيارة"}
    EMPH = {"en": ["WHEELS", "FASTER", "TURN", "ENGINE", "GEARS", "OUTER", "FARTHER", "PUSH", "EASIEST", "ICE", "SLIP", "CLUTCH",
                   "GRIPPY", "LIFTED", "STUCK", "LOCKING", "FIFTYFIFTY", "LOCKED", "DRAG", "SENSORS", "BRAKE", "DIFFER", "GAINS",
                   "LOSES", "DOOR", "CONGRATS", "YOURSELF", "LAZIEST", "EFFORT", "FOLLOW"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["عجلة", "أسرع", "المحرك", "تروس", "برا", "أكثر", "الدفع", "الأسهل", "الجليد", "جزئي",
                                                    "صفايح", "تمسك", "مرفوعة", "تعلق", "قفل", "نص", "المقفولة", "يحتك", "حساسات", "تفرمل",
                                                    "تختلف", "تكسب", "تخسرها", "مترين", "باب", "مبروك", "بنفسك", "الكسلانة", "الجهد",
                                                    "تابعنا"]]}
    KEYS = {"ar_sa": {
        ("hook", "WHEELS"): "عجلة", ("hook", "FASTER"): "أسرع", ("hook", "TURN"): "تلف",
        ("break1", "ENGINE"): "المحرك", ("break1", "BOTH"): "العجلتين", ("break1", "HOW"): "كيف", ("break1", "FASTER"): "أسرع",
        ("fix1", "GEARS"): "تروس", ("fix1", "BETWEEN"): "بينهم", ("fix1", "OUTER"): "برا", ("fix1", "FARTHER"): "أكثر",
        ("fix1", "FASTER"): "تسرّعها",
        ("break2", "PUSH"): "الدفع", ("break2", "EASIEST"): "الأسهل", ("break2", "ICE"): "الجليد", ("break2", "TAKES"): "تاخذ",
        ("fix2", "SLIP"): "جزئي", ("fix2", "CLUTCH"): "صفايح", ("fix2", "LINK"): "تربط", ("fix2", "GRIPPY"): "تمسك",
        ("fix2", "PUSHED"): "دفع",
        ("break3", "LIFTED"): "مرفوعة", ("break3", "AIR"): "الهوا", ("break3", "FREELY"): "فاضي", ("break3", "STUCK"): "تعلق",
        ("fix3", "OFFROAD"): "الوعرة", ("fix3", "LOCKING"): "قفل", ("fix3", "SPLITS"): "يقسم", ("fix3", "FIFTYFIFTY"): "نص",
        ("break4", "LOCKED"): "المقفولة", ("break4", "DIFFER"): "تختلف", ("break4", "ROAD"): "الشارع", ("break4", "TIRE"): "إطار",
        ("break4", "DRAG"): "يحتك", ("break4", "TURN"): "لفة",
        ("fix4", "SENSORS"): "حساسات", ("fix4", "BRAKE"): "تفرمل", ("fix4", "SPINNING"): "الفاضية", ("fix4", "PUSH"): "والدفع",
        ("fix4", "GRIPPY"): "تمسك",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "DIFFER"): "تختلف", ("reveal", "GEARS"): "تروس", ("reveal", "GAINS"): "تكسب", ("reveal", "LOSES"): "تخسرها",
        ("stat", "QUARTER"): "ربع", ("stat", "OUTER"): "برا", ("stat", "TWO"): "مترين", ("stat", "DOOR"): "باب",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "GROUP"): "المجموعة", ("tag", "LAZIEST"): "الكسلانة", ("tag", "EFFORT"): "الجهد"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: frozen smoke"),
                   "stat": [("+2 m", "FARTHER IN A QUARTER TURN")],
                   "L": {"name": "CAR DIFFERENTIAL", "turnc": "A CAR TURNS", "outerc": "THE OUTER WHEEL SPINS FASTER",
                         "engc": "ONE ENGINE TURNS BOTH WHEELS", "howc": "HOW CAN ONE SPIN FASTER?", "outl": "OUTER: FAST", "inl": "INNER: SLOW",
                         "gearsc": "SMALL GEARS SIT BETWEEN THEM", "farc": "THE OUTER WHEEL ROLLS FARTHER", "letc": "SO IT SPINS FASTER",
                         "spiderl": "SMALL GEARS", "outw": "OUTER WHEEL", "inw": "INNER WHEEL",
                         "pushc": "THE PUSH GOES TO THE EASIEST WHEEL", "icec": "ON ICE ONE WHEEL TAKES IT ALL", "icel": "ICE", "gripl": "GRIPPY",
                         "slipc": "MAKERS ADD A LIMITED SLIP", "clutchc": "CLUTCH PLATES LINK THE WHEELS", "grippyc": "THE GRIPPY ONE STILL GETS PUSHED",
                         "platel": "CLUTCH PLATES", "liftc": "A LIFTED WHEEL SPINS FREELY", "stuckc": "THE CAR STAYS STUCK",
                         "airl": "IN THE AIR", "offc": "OFF-ROAD CARS: A LOCKING DIFFERENTIAL", "splitc": "IT SPLITS THE PUSH 50/50", "fifty": "50 | 50",
                         "lockedc": "LOCKED WHEELS CANNOT DIFFER", "dragc": "ON A ROAD A TIRE DRAGS", "dragl": "DRAGGING",
                         "sensc": "NEW CARS USE SENSORS", "brakec": "THEY BRAKE THE SPINNING WHEEL", "movec": "THE PUSH MOVES TO THE GRIPPY ONE",
                         "sensl": "SENSOR", "brakel": "BRAKE", "rv1": "THE GEARS BETWEEN THEM SPIN", "rv2": "ONE GAINS SPEED, THE OTHER LOSES IT",
                         "gainl": "GAINS SPEED", "losel": "LOSES SPEED", "quarterc": "IN A QUARTER TURN", "extrac": "THE OUTER WHEEL ROLLS 2 M FARTHER",
                         "doorc": "AS TALL AS A DOOR", "innerl": "INNER", "outerl": "OUTER", "doorl": "DOOR", "groupc": "A SIMPLE DIFFERENTIAL",
                         "lazyc": "IS A GROUP PROJECT", "effortc": "THE LAZIEST WHEEL GETS ALL THE EFFORT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الدخان المتجمد"),
                      "stat": [("+2", "متر أبعد في ربع لفة")],
                      "L": {"name": "دفرنس سيارة", "turnc": "سيارة تلف", "outerc": "العجلة اللي برا تلف أسرع",
                            "engc": "محرك واحد يدوّر العجلتين", "howc": "كيف وحدة تلف أسرع؟", "outl": "برا: سريعة", "inl": "جوا: بطيئة",
                            "gearsc": "تروس صغيرة بينهم", "farc": "العجلة اللي برا تمشي أكثر", "letc": "فتلف أسرع",
                            "spiderl": "تروس صغيرة", "outw": "العجلة اللي برا", "inw": "العجلة اللي جوا",
                            "pushc": "الدفع يروح للعجلة الأسهل", "icec": "على الجليد عجلة تاخذ كل الدفع", "icel": "جليد", "gripl": "تمسك",
                            "slipc": "يضيفون قفل جزئي", "clutchc": "صفايح تربط العجلتين", "grippyc": "اللي تمسك تاخذ دفع بعد",
                            "platel": "صفايح الربط", "liftc": "عجلة مرفوعة تلف فاضي", "stuckc": "والسيارة تعلق",
                            "airl": "في الهوا", "offc": "سيارات الوعر: قفل كامل", "splitc": "يقسم الدفع نص ونص", "fifty": "50 | 50",
                            "lockedc": "العجلات المقفولة ما تختلف", "dragc": "على الشارع إطار يحتك", "dragl": "يحتك",
                            "sensc": "الجديدة تستخدم حساسات", "brakec": "تفرمل العجلة الفاضية", "movec": "والدفع يروح للي تمسك",
                            "sensl": "حساس", "brakel": "فرامل", "rv1": "التروس بينهم تلف", "rv2": "وحدة تكسب سرعة والثانية تخسرها",
                            "gainl": "تكسب سرعة", "losel": "تخسر سرعة", "quarterc": "في ربع لفة", "extrac": "العجلة اللي برا تقطع مترين زيادة",
                            "doorc": "طول باب", "innerl": "جوا", "outerl": "برا", "doorl": "باب", "groupc": "الدفرنس البسيط",
                            "lazyc": "مثل شغل المجموعة", "effortc": "الكسلانة تاخذ كل الجهد"}}}
    CAMS = {"break1": ((540, 960, 1.02), (540, 955, 1.07))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "wheels": ("hook", "WHEELS", 0.2), "faster": ("hook", "FASTER", 0.55),
            "engine": ("break1", "ENGINE", 0.2), "both": ("break1", "BOTH", 0.4), "how": ("break1", "HOW", 0.7), "faster1": ("break1", "FASTER", 0.9),
            "gears": ("fix1", "GEARS", 0.2), "between": ("fix1", "BETWEEN", 0.35), "outer": ("fix1", "OUTER", 0.5),
            "farther": ("fix1", "FARTHER", 0.7), "faster2": ("fix1", "FASTER", 0.92),
            "push": ("break2", "PUSH", 0.1), "easy": ("break2", "EASIEST", 0.3), "ice": ("break2", "ICE", 0.55), "takes": ("break2", "TAKES", 0.85),
            "slip": ("fix2", "SLIP", 0.2), "clutch": ("fix2", "CLUTCH", 0.35), "link": ("fix2", "LINK", 0.5),
            "grippy": ("fix2", "GRIPPY", 0.75), "pushed": ("fix2", "PUSHED", 0.92),
            "lifted": ("break3", "LIFTED", 0.15), "air": ("break3", "AIR", 0.4), "freely": ("break3", "FREELY", 0.65),
            "stuck": ("break3", "STUCK", 0.92),
            "offroad": ("fix3", "OFFROAD", 0.15), "locking": ("fix3", "LOCKING", 0.4), "splits": ("fix3", "SPLITS", 0.7),
            "fifty": ("fix3", "FIFTYFIFTY", 0.9),
            "locked": ("break4", "LOCKED", 0.1), "differ4": ("break4", "DIFFER", 0.35), "road": ("break4", "ROAD", 0.55),
            "tire": ("break4", "TIRE", 0.7), "drag": ("break4", "DRAG", 0.85),
            "sensors": ("fix4", "SENSORS", 0.2), "brake": ("fix4", "BRAKE", 0.4), "spinning": ("fix4", "SPINNING", 0.55),
            "push4": ("fix4", "PUSH", 0.75), "grippy4": ("fix4", "GRIPPY", 0.92),
            "follow": ("cta", "FOLLOW", 0.1),
            "differ5": ("reveal", "DIFFER", 0.1), "gears5": ("reveal", "GEARS", 0.4), "gains": ("reveal", "GAINS", 0.65),
            "loses": ("reveal", "LOSES", 0.9),
            "quarter": ("stat", "QUARTER", 0.1), "outer6": ("stat", "OUTER", 0.35), "s1": ("stat", "TWO", 0.55), "door": ("stat", "DOOR", 0.95),
            "cong2": ("closer", "CONGRATS", 0.16),
            "group": ("tag", "GROUP", 0.4), "lazy": ("tag", "LAZIEST", 0.65), "effort": ("tag", "EFFORT", 0.95)})
        T["turn"] = self.w("hook", "TURN", 0.95, 1 if self.rtl else 0)
        T["turn"] = max(T["turn"], T["faster"] + 0.5)
        T["faster"] = max(T["faster"], s("hook") + 1.4)
        T["how"] = max(T["how"], s("break1") + 1.4)
        T["faster1"] = max(T["faster1"], T["how"] + 0.6)
        T["outer"] = max(T["outer"], T["gears"] + 0.7)
        T["farther"] = max(T["farther"], T["outer"] + 0.7)
        T["faster2"] = max(T["faster2"], T["farther"] + 0.8, s("fix1") + 3.6)
        T["fix1end"] = min(T["faster2"] + 1.1, s("break2") - 0.5)
        T["easy"] = max(T["easy"], T["push"] + 0.6)
        T["ice"] = max(T["ice"], T["easy"] + 0.6)
        T["takes"] = max(T["takes"], T["ice"] + 0.8, s("break2") + 3.4)
        T["clutch"] = max(T["clutch"], T["slip"] + 0.5)
        T["link"] = max(T["link"], T["clutch"] + 0.5)
        T["grippy"] = max(T["grippy"], T["link"] + 0.6)
        T["pushed"] = max(T["pushed"], T["grippy"] + 0.5, s("fix2") + 3.6)
        T["fix2end"] = min(T["pushed"] + 1.0, s("break3") - 0.5)
        T["air"] = max(T["air"], T["lifted"] + 0.5)
        T["freely"] = max(T["freely"], T["air"] + 0.5)
        T["stuck"] = max(T["stuck"], T["freely"] + 0.8, s("break3") + 3.0)
        T["locking"] = max(T["locking"], T["offroad"] + 0.8)
        T["splits"] = max(T["splits"], T["locking"] + 0.6)
        T["fifty"] = max(T["fifty"], T["splits"] + 0.7, s("fix3") + 3.4)
        T["fix3end"] = min(T["fifty"] + 1.0, s("break4") - 0.5)
        T["differ4"] = max(T["differ4"], T["locked"] + 0.5)
        T["road"] = max(T["road"], T["differ4"] + 0.6)
        T["drag"] = max(T["drag"], T["road"] + 1.0, s("break4") + 3.6)
        T["brake"] = max(T["brake"], T["sensors"] + 0.7)
        T["push4"] = max(T["push4"], T["brake"] + 1.2)
        T["grippy4"] = max(T["grippy4"], T["push4"] + 0.5)
        T["fix4end"] = min(T["grippy4"] + 0.8, e("fix4") - 0.2)
        T["gears5"] = max(T["gears5"], T["differ5"] + 0.6)
        T["gains"] = max(T["gains"], T["gears5"] + 0.9)
        T["loses"] = max(T["loses"], T["gains"] + 0.9)
        T["s1"] = max(T["s1"], s("stat") + 0.5)
        T["door"] = max(T["door"], T["s1"] + 0.8)
        T["lazy"] = max(T["lazy"], T["group"] + 0.8)
        T["effort"] = max(T["effort"], T["lazy"] + 0.8)
        for lab, ph, d in (("break1", "car", 1), ("fix1", "gears", -1), ("break2", "ice", 1), ("break3", "air", -1),
                           ("break4", "lock", 1), ("cta", "car", -1), ("reveal", "car", 1), ("stat", "stat", -1),
                           ("closer", "car", 1), ("tag", "lazy", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["takes"], T["fix2end"]), (T["stuck"], T["fix3end"]), (T["drag"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["faster2"], 0.3, 4), (T["takes"] - 0.1, 0.3, 5), (T["pushed"], 0.3, 4),
                       (T["stuck"] - 0.1, 0.3, 5), (T["fifty"], 0.3, 4), (T["drag"] - 0.1, 0.3, 5), (T["grippy4"], 0.3, 4),
                       (T["s1"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ the rear axle seen from above
    def axle(self, c, t, k=1.0, lp=((0.0, 0.0),), rp=((0.0, 0.0),), hmode="gears", ice=0.0, pl=0.5, pr=0.5, plates=0.0, brake=0.0,
             sens=0.0, scale=1.0, engine=1.0, hl=0.0, hr=0.0, spin=1.0, hot=0.0):
        """Engine and drive shaft on top, the differential housing in the middle, a half shaft and a tyre on each side
        (local origin = the housing at (540, 800)).  lp / rp: the speed of the left / right wheel as (time, speed) points."""
        a = min(1.0, k * 1.5)
        sl, sr = travel(t, lp), travel(t, rp)
        vl, vr = (travel(t + 0.04, lp) - sl) / 0.04, (travel(t + 0.04, rp) - sr) / 0.04
        c.save()
        c.translate(540, 800)
        c.scale(scale * k, scale * k)
        if ice > 0.02:
            c.drawRRect(rr(272, -222, 196, 444, 28), lin_paint(0, -222, 0, 222, ["#E0F7FF", "#9ADBF5", "#5BB8E6"], None, 0.92 * ice * a))
            c.drawRRect(rr(272, -222, 196, 444, 28), P("#FFFFFF", 0.7 * ice * a, stroke=3))
            for gx, gy, gl in ((-50, -150, 70), (20, -40, 90), (-30, 120, 60)):
                c.drawLine(370 + gx, gy, 370 + gx + gl * 0.5, gy - gl, P("#FFFFFF", 0.7 * ice * a, stroke=5))
        if engine > 0.02:
            ea = a * engine
            c.drawRRect(rr(-17, -290, 34, 190, 12), lin_paint(-17, 0, 17, 0, ["#475569", "#E2E8F0", "#475569"], [0.0, 0.5, 1.0], ea))
            c.drawRRect(rr(-105, -400, 210, 116, 28), lin_paint(0, -400, 0, -284, ["#64748B", "#334155"], None, ea))
            c.drawRRect(rr(-105, -400, 210, 116, 28), P("#E2E8F0", 0.7 * ea, stroke=3.5))
            for ex_ in (-62, 0, 62):
                c.drawRRect(rr(ex_ - 22, -424, 44, 28, 8), P("#94A3B8", ea))
                c.drawRRect(rr(ex_ - 22, -424, 44, 28, 8), P("#FFFFFF", 0.5 * ea, stroke=2))
            add_glow(c, 0, -342, 90, PUSH, 0.5 * ea * (0.6 + 0.4 * math.sin(t * 8)))
        if hmode == "solid":
            shaft(c, -315, 315, 0, a, 32)
            gear(c, 0, 0, 66, 14, 0.0, a, col="#94A3B8", hub=0.25)
        else:
            shaft(c, -315, -100, 0, a, 28)
            shaft(c, 100, 315, 0, a, 28)
            c.drawCircle(0, 8, 126, P("#000000", 0.4 * a, blur=14))
            gear(c, 0, 0, 120, 28, t * 6.0, a, col="#94A3B8", hub=0.0, glow=hot)
            c.drawCircle(0, 0, 98, rad_paint(-20, -20, 150, ["#334155", "#1E293B", "#0B1220"], [0.0, 0.6, 1.0], a))
            c.drawCircle(0, 0, 98, P("#CBD5E1", 0.5 * a, stroke=3))
            if hmode == "gears":
                gl, gr_, gs = -sl * 0.5 * spin, sr * 0.5 * spin, (sr - sl) * 0.4 * spin
                gear(c, -47, 0, 35, 8, gl, a, hub=0.3, glow=hl)
                gear(c, 47, 0, 35, 8, 180 + gr_, a, hub=0.3, glow=hr)
                gear(c, 0, -47, 35, 8, gs, a, col="#FDE68A", hub=0.3, glow=hot)
                gear(c, 0, 47, 35, 8, -gs, a, col="#FDE68A", hub=0.3, glow=hot)
            elif hmode == "clutch":
                g = lerp(8.0, 1.5, plates)
                for side in (-1, 1):
                    for i in range(5):
                        px = side * (84 - i * (8 + g)) - 4
                        col = lerp_col("#CBD5E1", "#FB923C", plates) if i % 2 == 0 else "#64748B"
                        c.drawRRect(rr(px, -50, 8, 100, 3), P(col, a))
                        c.drawRRect(rr(px, -50, 8, 100, 3), P("#FFFFFF", 0.5 * a, stroke=1.5))
                if plates > 0.3:
                    add_glow(c, 0, 0, 80, PUSH, 0.6 * plates * a)
                c.drawLine(-14, 0, 14, 0, P(GOLD, a * plates, stroke=7))
            else:
                for i in range(6):
                    an = math.radians(i * 60 + 30)
                    c.drawCircle(math.cos(an) * 66, math.sin(an) * 66, 8, P("#94A3B8", a))
                    c.drawCircle(math.cos(an) * 66, math.sin(an) * 66, 8, P("#FFFFFF", 0.5 * a, stroke=2))
                c.drawCircle(0, 0, 30, P("#475569", a))
        nl, nr = max(0, min(4, int(round(vl / 110.0)))), max(0, min(4, int(round(vr / 110.0))))
        tire(c, -370, 0, 110, 300, sl, a, glow=hl)
        tire(c, 370, 0, 110, 300, sr, a, glow=hr, red=brake)
        chevrons(c, -370, -178, nl, a, GREEN)
        chevrons(c, 370, -178, nr, a, GREEN if hmode != "closed" or ice < 0.5 else ORANGE_C)
        if pl > 0.02:
            push_arrow(c, -118, 0, -306, 0, 12 + 40 * pl, a * clamp(pl * 3))
        if pr > 0.02:
            push_arrow(c, 118, 0, 306, 0, 12 + 40 * pr, a * clamp(pr * 3))
        if engine > 0.02:
            push_arrow(c, 0, -280, 0, -135, 26, a * engine * 0.9)
        if brake > 0.02:
            ba = a * clamp(brake * 2)
            c.drawRRect(rr(432, -64, 30, 128, 12), P("#7F1D1D", ba))
            c.drawRRect(rr(432, -64, 30, 128, 12), P(REDG, ba, stroke=5))
            c.drawLine(470, -50, 442, -50, P("#FFFFFF", ba, stroke=6))
            c.drawLine(470, 50, 442, 50, P("#FFFFFF", ba, stroke=6))
        if sens > 0.02:
            for sx_ in (-250, 250):
                c.save()
                c.translate(sx_, -70)
                c.scale(e_back(clamp(sens)), e_back(clamp(sens)))
                c.drawRRect(rr(-26, -16, 52, 32, 8), P("#0F1B3D", a))
                c.drawRRect(rr(-26, -16, 52, 32, 8), P(CYAN, a, stroke=3.5))
                c.drawCircle(0, 0, 6, P(CYAN, a))
                for q in range(2):
                    arc = skia.Path()
                    arc.addArc(R(-20 - q * 14, -52 - q * 14, 40 + q * 28, 40 + q * 28), 225, 90)
                    c.drawPath(arc, P(CYAN, a * (0.9 - 0.3 * q), stroke=5))
                c.restore()
        c.restore()

    def tip(self, ph, x, y, scale=1.0):
        """Screen position of a point given in the axle's local coordinates."""
        return self.sc(self._tw, 540 + scale * x, 800 + scale * y)

    # ------------------------------------------------------------------ set: car (hook, break1, cta, reveal, closer)
    def draw_car(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "reveal", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
        if ph == "hook":
            rot = -24 * e_io(prog(t, s("hook") + 0.3, T["turn"] + 0.3))
            go = e_io(prog(t, T["faster"] - 0.1, T["faster"] + 0.4))
            sc_in = travel(t, ((0.0, 120.0),))
            sc_out = travel(t, ((0.0, 120.0), (T["faster"], 120.0), (T["faster"] + 0.6, 360.0)))
            c.save()
            c.translate(540, 810)
            c.scale(k, k)
            c.translate(-540, -810)
            car_top(c, 540, 810, 1.0, min(1.0, k * 1.5), rot, sc_in, sc_out, glow_out=go)
            # two chevron stacks: the outer wheel is faster
            c.save()
            c.translate(540, 810)
            c.rotate(rot)
            chevrons(c, 190, 52, 1 + int(2 * go), min(1.0, k * 1.5), GREEN, 15)
            chevrons(c, -190, 52, 1, min(1.0, k * 1.5), GREEN, 15)
            c.restore()
            c.restore()
        elif ph == "break1":
            self.axle(c, t, 1.0, ((0.0, 200.0),), ((0.0, 200.0),), "solid", pl=0.6, pr=0.6)
            self.q(c, t, T["how"], 850, 540, 150)
        elif ph == "cta":
            self.axle(c, t, 1.0, ((0.0, 120.0),), ((0.0, 120.0),), "gears", pl=0.45, pr=0.45, engine=0.0, hot=0.5 + 0.5 * math.sin(t * 3))
        elif ph == "reveal":
            fast = e_io(prog(t, T["differ5"], T["gears5"] + 0.6))
            hl_ = e_io(prog(t, T["loses"] - 0.2, T["loses"] + 0.3))
            hr_ = e_io(prog(t, T["gains"] - 0.2, T["gains"] + 0.3))
            self.axle(c, t, 1.0, ((0.0, 120.0), (T["differ5"], 120.0), (T["gears5"] + 0.6, 70.0)),
                      ((0.0, 120.0), (T["differ5"], 120.0), (T["gears5"] + 0.6, 330.0)), "gears", pl=0.28 + 0.1 * fast,
                      pr=0.28 + 0.5 * fast, engine=0.0, hl=hl_, hr=hr_, hot=fast * (0.5 + 0.5 * math.sin(t * 4)))
        else:
            self.big_diff(c, t, 1.0, travel(t, ((0.0, 110.0),)), travel(t, ((0.0, 110.0),)), hot=0.55 + 0.25 * math.sin(t * 4))
            for dx, dy, ss, ph_ in ((-400, -300, 1.0, 0.0), (410, -330, 0.8, 1.7), (-380, 300, 0.7, 3.1), (400, 320, 0.9, 2.2)):
                star4(c, 540 + dx, 800 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_car(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("turnc", s("hook") + 0.1, CYAN, 50), ("outerc", T["faster"] - 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("engc", s("break1") + 0.1, CYAN, 46), ("howc", T["how"] - 0.2, WARN, 48)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, VIO, 44), ("rv2", T["gains"] - 0.3, GOLD, 42)], s("stat") - 0.1)
            rx, ry = self.sc(tw, 910, 640)
            self.lab(rx, ry, rx - 90, ry - 130, "gainl", T["gains"], T["loses"] + 1.2, accent=GREEN, size=32)
            lx, ly = self.sc(tw, 170, 640)
            self.lab(lx, ly, lx + 90, ly - 130, "losel", T["loses"], T["loses"] + 1.8, accent=WARN, size=32)
            self.badge("check", T["loses"] + 0.5, s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: gears (fix1)
    def big_diff(self, c, t, k, sl, sr, hr=0.0, sp=0.0, arrows=0.0, hot=0.0):
        """The differential cut open, big: ring gear, two side gears, two small gears between them, a half shaft and a tyre on each side."""
        a = min(1.0, k * 1.5)
        c.save()
        c.translate(540, 790)
        c.scale(k, k)
        c.translate(-540, -790)
        c.drawCircle(540, 800, 326, P("#000000", 0.4 * a, blur=18))
        gear(c, 540, 790, 318, 40, t * 5.0, a, col="#94A3B8", hub=0.0, glow=hot)
        c.drawCircle(540, 790, 286, rad_paint(500, 740, 360, ["#334155", "#1E293B", "#0B1220"], [0.0, 0.6, 1.0], a))
        c.drawCircle(540, 790, 286, P("#CBD5E1", 0.5 * a, stroke=4))
        shaft(c, 100, 396, 790, a, 34)
        shaft(c, 684, 980, 790, a, 34)
        gear(c, 396, 790, 98, 12, -sl * 0.4, a, hub=0.3, glow=hot)
        gear(c, 684, 790, 98, 12, 180 + sr * 0.4, a, hub=0.3, glow=max(hr, hot))
        spin = (sr - sl) * 0.3
        gear(c, 540, 646, 98, 12, spin, a, col="#FDE68A", hub=0.3, glow=max(sp, hot))
        gear(c, 540, 934, 98, 12, -spin, a, col="#FDE68A", hub=0.3, glow=max(sp, hot))
        tire(c, 62, 790, 84, 250, sl, a)
        tire(c, 1018, 790, 84, 250, sr, a, glow=hr)
        if arrows > 0.01:
            push_arrow(c, 1018, 640, 1018, 470, 30 * arrows, 1.0)
            push_arrow(c, 62, 640, 62, 590, 18 * arrows, 1.0)
        c.restore()

    def draw_gears(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        k0 = e_back(prog(t, s("fix1") - 0.12, s("fix1") + 0.3))
        sl = travel(t, ((0.0, 90.0),))
        sr = travel(t, ((0.0, 90.0), (T["outer"], 90.0), (T["farther"] + 0.4, 300.0)))
        self.big_diff(c, t, k0, sl, sr, hr=e_io(prog(t, T["outer"] - 0.1, T["outer"] + 0.4)),
                      sp=e_io(prog(t, T["gears"] - 0.1, T["gears"] + 0.4)), arrows=e_back(prog(t, T["farther"] - 0.1, T["farther"] + 0.3)))
        c.restore()
        self.foot(c)

    def ui_gears(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("gearsc", s("fix1") + 0.1, CYAN, 44), ("farc", T["outer"] - 0.2, GOLD, 44), ("letc", T["faster2"] - 0.3, GREEN, 50)],
                 s("break2") - 0.1)
        ax, ay = self.sc(tw, 540, 646)
        self.lab(ax, ay, ax + 10, ay - 110, "spiderl", T["gears"], T["outer"] - 0.2, accent=GOLD, size=32)
        rx, ry = self.sc(tw, 1018, 920)
        self.lab(rx, ry, rx - 110, ry + 130, "outw", T["outer"], T["faster2"] + 0.4, accent=GREEN, size=30)
        lx, ly = self.sc(tw, 62, 920)
        self.lab(lx, ly, lx + 140, ly + 130, "inw", T["outer"] + 0.3, T["faster2"] + 0.4, accent=CYAN, size=30)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: ice (break2, fix2)
    def draw_ice(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s("break2") - 0.12, s("break2") + 0.3)) if ph == "break2" else 1.0
        if ph == "break2":
            ice = e_io(prog(t, T["ice"] - 0.2, T["ice"] + 0.4))
            pr = e_io(prog(t, T["easy"] - 0.1, T["easy"] + 0.5))
            self.axle(c, t, k0, ((0.0, 0.0),), ((0.0, 0.0), (T["ice"] - 0.1, 0.0), (T["ice"] + 0.5, 420.0)), "closed", ice=ice, pl=0.0,
                      pr=pr, engine=1.0, hr=0.5 * e_io(prog(t, T["takes"] - 0.2, T["takes"] + 0.4)))
        else:
            pl_ = e_io(prog(t, T["grippy"] - 0.1, T["grippy"] + 0.5))
            self.axle(c, t, 1.0, ((0.0, 0.0), (T["link"], 0.0), (T["grippy"] + 0.4, 130.0)), ((0.0, 420.0), (T["link"], 420.0), (T["grippy"] + 0.4, 330.0)),
                      "clutch", ice=1.0, pl=0.6 * pl_, pr=1.0 - 0.3 * pl_, plates=e_io(prog(t, T["clutch"], T["clutch"] + 0.8)),
                      engine=1.0, hl=pl_ * 0.6)
        c.restore()
        self.foot(c)

    def ui_ice(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("pushc", s("break2") + 0.1, CYAN, 42), ("icec", T["ice"] - 0.2, WARN, 44)], s("fix2") - 0.1)
            ax, ay = self.tip(ph, 370, -222)
            self.lab(ax, ay, ax - 90, ay - 100, "icel", T["ice"], T["takes"] + 1.0, accent=CYAN, size=32)
            self.badge("alert", T["takes"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["takes"], 1.0)
        else:
            self.seq([("slipc", s("fix2") + 0.1, CYAN, 46), ("clutchc", T["clutch"], GOLD, 44), ("grippyc", T["grippy"] - 0.2, GREEN, 42)],
                     s("break3") - 0.1)
            ax, ay = self.tip(ph, 0, 0)
            self.lab(ax, ay, ax, ay + 190, "platel", T["clutch"] + 0.2, T["grippy"], accent=PUSH, size=32)
            gx, gy = self.tip(ph, -370, 150)
            self.lab(gx, gy, gx + 150, gy + 120, "gripl", T["grippy"] - 0.1, T["pushed"] + 0.8, accent=GREEN, size=32)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: air (break3, fix3)
    def draw_air(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s("break3") - 0.12, s("break3") + 0.3)) if ph == "break3" else 1.0
        a = min(1.0, k0 * 1.5)
        gy = 1050
        c.drawRRect(rr(90, gy, 565, 150, 24), lin_paint(0, gy, 0, gy + 150, ["#7C8AA5", "#3B475F"], None, a))
        c.drawRRect(rr(845, gy, 145, 150, 24), lin_paint(0, gy, 0, gy + 150, ["#7C8AA5", "#3B475F"], None, a))
        c.drawRect(R(655, gy, 190, 150), P("#0B1220", a))
        if ph == "break3":
            tilt = -8.0 * e_back(prog(t, T["lifted"] - 0.1, T["lifted"] + 0.5))
            lp, rp = ((0.0, 0.0),), ((0.0, 0.0), (T["lifted"] + 0.2, 0.0), (T["lifted"] + 0.8, 520.0))
        else:
            tilt = lerp(-8.0, -2.0, e_io(prog(t, T["splits"], T["fifty"] + 0.4)))
            eq = e_io(prog(t, T["locking"], T["locking"] + 0.7))
            lp = ((0.0, 0.0), (T["locking"], 0.0), (T["locking"] + 0.7, 300.0))
            rp = ((0.0, 520.0), (T["locking"], 520.0), (T["locking"] + 0.7, 300.0))
        rl, rr_ = travel(t, lp) * 0.7, travel(t, rp) * 0.7
        vr = (travel(t + 0.04, rp) - travel(t, rp)) / 0.04
        c.save()
        c.translate(330, 950)
        c.rotate(tilt)
        c.translate(-330, -950)
        wheel_rear(c, 330, 950, 100, rl, a)
        wheel_rear(c, 750, 950, 100, rr_, a, blur=clamp(vr / 450.0))
        c.drawRRect(rr(330, 944, 420, 12, 6), P("#94A3B8", a))
        c.drawCircle(540, 950, 40, rad_paint(530, 940, 60, ["#E2E8F0", "#64748B", "#334155"], [0.0, 0.6, 1.0], a))
        c.drawRRect(rr(236, 716, 620, 200, 52), P("#000000", 0.4 * a, blur=16))
        body = rr(230, 700, 620, 200, 52)
        c.drawRRect(body, lin_paint(0, 700, 0, 900, [CAR_L, CAR, CAR_D], [0.0, 0.5, 1.0], a))
        c.drawRRect(body, P("#FFFFFF", 0.6 * a, stroke=3.5))
        c.drawRRect(rr(310, 580, 460, 150, 56), lin_paint(0, 580, 0, 730, [CAR_L, CAR], None, a))
        c.drawRRect(rr(334, 604, 412, 100, 34), P("#0F1B3D", 0.95 * a))
        c.drawRRect(rr(252, 764, 76, 36, 10), P("#FB7185", a))
        c.drawRRect(rr(752, 764, 76, 36, 10), P("#FB7185", a))
        if ph == "fix3":
            padlock(c, 540, 962, 0.62 * e_back(prog(t, T["locking"] - 0.1, T["locking"] + 0.3)), a, 1.0)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_air(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("liftc", s("break3") + 0.1, CYAN, 46), ("stuckc", T["stuck"] - 0.3, WARN, 50)], s("fix3") - 0.1)
            ax, ay = self.sc(tw, 750 + 20, 880)
            self.lab(ax, ay, ax - 20, ay - 330, "airl", T["air"], T["stuck"] + 0.4, accent=CYAN, size=32)
            self.badge("alert", T["stuck"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["stuck"], 1.0)
        else:
            self.seq([("offc", s("fix3") + 0.1, CYAN, 40), ("splitc", T["splits"] - 0.2, GOLD, 46)], s("break4") - 0.1)
            self.chip(540, 480, "fifty", T["fifty"] - 0.1, s("break4") - 0.2, accent=PUSH, size=66)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: lock (break4, fix4)
    def draw_lock(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s("break4") - 0.12, s("break4") + 0.3)) if ph == "break4" else 1.0
        if ph == "break4":
            a = min(1.0, k0 * 1.5)
            rot = -24 * e_io(prog(t, s("break4") + 0.2, T["road"] + 0.3))
            lk = e_back(prog(t, T["locked"] - 0.1, T["locked"] + 0.3))
            sk = e_io(prog(t, T["tire"] - 0.1, T["tire"] + 0.5))
            sc_ = travel(t, ((0.0, 220.0),))
            c.save()
            c.translate(540, 800)
            c.scale(k0, k0)
            c.translate(-540, -800)
            car_top(c, 540, 800, 0.95, a, rot, sc_, sc_, 0.0, skid=sk, t=t, lock=lk)
            c.restore()
        else:
            sn = e_io(prog(t, T["sensors"] - 0.1, T["sensors"] + 0.4))
            br = e_io(prog(t, T["brake"] - 0.1, T["brake"] + 0.5))
            sh = e_io(prog(t, T["push4"] - 0.2, T["push4"] + 0.5))
            self.axle(c, t, 1.0, ((0.0, 0.0), (T["push4"], 0.0), (T["push4"] + 0.6, 130.0)),
                      ((0.0, 420.0), (T["brake"], 420.0), (T["brake"] + 1.0, 60.0)), "closed", ice=1.0, pl=0.7 * sh, pr=1.0 - 0.85 * br,
                      engine=1.0, sens=sn, brake=br, hl=0.6 * sh)
        c.restore()
        self.foot(c)

    def ui_lock(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("lockedc", s("break4") + 0.1, CYAN, 44), ("dragc", T["road"] - 0.2, WARN, 48)], s("fix4") - 0.1)
            rot = math.radians(-24 * e_io(prog(tw, s("break4") + 0.2, T["road"] + 0.3)))
            lx, ly = -190, 150
            wx, wy = 540 + 0.95 * (lx * math.cos(rot) - ly * math.sin(rot)), 800 + 0.95 * (lx * math.sin(rot) + ly * math.cos(rot))
            ax, ay = self.sc(tw, wx, wy)
            self.lab(ax, ay, ax - 40, ay + 200, "dragl", T["tire"], T["drag"] + 1.0, accent=WARN, size=32)
            self.badge("alert", T["drag"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["drag"], 1.0)
        else:
            self.seq([("sensc", s("fix4") + 0.1, CYAN, 46), ("brakec", T["brake"] - 0.2, REDG, 44), ("movec", T["push4"] - 0.2, GREEN, 42)],
                     s("cta") - 0.12)
            ax, ay = self.tip(ph, 250, -70)
            self.lab(ax, ay, ax + 20, ay - 170, "sensl", T["sensors"] + 0.2, T["brake"] + 0.6, accent=CYAN, size=30)
            bx, by = self.tip(ph, 447, 0)
            self.lab(bx, by, bx - 10, by + 250, "brakel", T["brake"] + 0.1, T["grippy4"] + 0.4, accent=REDG, size=30)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (a quarter turn)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k1 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        px, py, pw, ph_ = 90, 640, 900, 540
        ymid = py + ph_ / 2.0
        c.save()
        c.translate(540, ymid)
        c.scale(k1, k1)
        c.translate(-540, -ymid)
        v2.glass(c, px, py, pw, ph_, r=34)
        c.drawRRect(rr(px + 16, py + 16, pw - 32, ph_ - 32, 24), lin_paint(0, py, 0, py + ph_, ["#2E3A58", "#1A2238"], None, 0.95))
        cx0, cy0, ri, ro = 430, 1120, 190, 350
        li, lo = math.pi / 2 * ri, math.pi / 2 * ro
        dp = e_io(prog(t, s("stat") + 0.3, T["outer6"] + 1.6))
        for r_, col, ln in ((ri, CYAN, li), (ro, GOLD, lo)):
            arc = skia.Path()
            arc.addArc(R(cx0 - r_, cy0 - r_, 2 * r_, 2 * r_), 270, 90)
            c.drawPath(arc, P("#FFFFFF", 0.14, stroke=14, cap="butt"))
        for r_, col, u in ((ri, CYAN, clamp(dp * lo / li)), (ro, GOLD, dp)):
            if u > 0.01:
                arc = skia.Path()
                arc.addArc(R(cx0 - r_, cy0 - r_, 2 * r_, 2 * r_), 360 - 90 * u, 90 * u)
                c.drawPath(arc, P(col, 0.35, stroke=26, blur=10))
                c.drawPath(arc, P(col, 0.95, stroke=12, cap="butt"))
                ang = math.radians(360 - 90 * u)
                add_glow(c, cx0 + r_ * math.cos(ang), cy0 + r_ * math.sin(ang), 46, col, 0.9)
                c.drawCircle(cx0 + r_ * math.cos(ang), cy0 + r_ * math.sin(ang), 13, P("#FFFFFF"))
        d1 = e_io(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        if d1 > 0.01:
            ln = (lo - li) * d1
            c.drawLine(px + 60, py + 70, px + 60 + ln, py + 70, P(PUSH, 0.4, stroke=30, blur=8))
            c.drawLine(px + 60, py + 70, px + 60 + ln, py + 70, P(PUSH, 1.0, stroke=14, cap="butt"))
        d2 = e_back(prog(t, T["door"] - 0.1, T["door"] + 0.4))
        if d2 > 0.01:
            h = (lo - li) * d2
            dx, dy = 880, py + ph_ - 40
            c.drawRRect(rr(dx - 56, dy - h, 112, h, 10), lin_paint(dx - 56, 0, dx + 56, 0, ["#D9A066", "#B9783F"], None, 1.0))
            c.drawRRect(rr(dx - 56, dy - h, 112, h, 10), P("#FFE9C2", 0.8, stroke=4))
            c.drawRRect(rr(dx - 38, dy - h + 24, 76, h * 0.38, 6), P("#8F5E2F", 0.7, stroke=3))
            c.drawRRect(rr(dx - 38, dy - h * 0.5, 76, h * 0.38, 6), P("#8F5E2F", 0.7, stroke=3))
            c.drawCircle(dx + 36, dy - h * 0.46, 8, P(GOLD))
            c.drawLine(dx - 90, dy, dx - 90, dy - h, P(PUSH, 1.0, stroke=10, cap="butt"))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_stat(self, c, t, tw):
        T, s = self.T, self.tl.s
        # the chips stop before the stat card pops up at y=440 (a chip behind the card would peek out); the door gets a label instead
        self.seq([("quarterc", s("stat") + 0.1, CYAN, 46), ("extrac", T["outer6"] - 0.1, GOLD, 40)], T["s1"] - 0.25)
        ax, ay = self.sc(tw, 880, 892)
        self.lab(ax, ay, ax, ay - 64, "doorl", T["door"] + 0.1, s("closer") - 0.1, accent=PUSH, size=34)

    # ------------------------------------------------------------------ set: lazy (tag)
    def draw_lazy(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        self.axle(c, t, k, ((0.0, 0.0),), ((0.0, 380.0),), "closed", ice=1.0, pl=0.0, pr=1.0, engine=1.0, scale=0.95)
        kz = prog(t, T["lazy"] - 0.2, T["lazy"] + 0.4)
        for i in range(3):
            zy = 560 - 46 * i - 14 * math.sin(t * 2.4 + i)
            text(c, "Z", 800 + 54 * i, zy, 46 + 22 * i, "#E9D5FF", "Poppins-Black", a=clamp(kz * 1.5 - 0.3 * i), stroke_color="#0B1030", stroke_w=8)
        c.restore()
        self.foot(c)

    def ui_lazy(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("groupc", s("tag") + 0.1, VIO, 46), ("lazyc", T["group"] + 0.2, PINK, 46), ("effortc", T["lazy"] - 0.1, GOLD, 40)],
                 self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(1.6, 110.0), -24), (0.1, sfx.sparkle(0.8, 8, 3), -10), (T["faster"], sfx.riser(0.8, 4), -12),
              (T["faster"] + 0.6, sfx.pop(5), -5)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["how"], sfx.womp(), -10), (T["how"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["gears"], sfx.click(31), -6), (T["outer"], sfx.pop(32), -6),
               (T["farther"], sfx.riser(0.7, 33), -12), (T["faster2"], sfx.sparkle(0.8, 8, 34), -9), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 36), -6), (T["push"], sfx.hum(1.2, 90.0), -18), (T["ice"], sfx.pop(37), -6),
               (T["takes"], sfx.womp(), -10), (T["takes"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["clutch"], sfx.click(41), -6), (T["link"], sfx.pop(42), -6),
               (T["grippy"], sfx.sparkle(0.9, 10, 43), -10), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["lifted"], sfx.pop(51), -6), (T["freely"], sfx.buzz(0.5), -12),
               (T["stuck"], sfx.womp(), -10), (T["stuck"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["locking"], sfx.click(55), -4), (T["fifty"], sfx.pop(57), -5),
               (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["locked"], sfx.click(61), -6), (T["tire"], sfx.buzz(0.6), -10),
               (T["drag"], sfx.womp(), -10), (T["drag"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["sensors"], sfx.beep(1700.0, 0.09), -12), (T["brake"], sfx.snap(65), -6),
               (T["push4"], sfx.riser(0.7, 66), -12), (T["grippy4"], sfx.sparkle(0.8, 8, 67), -9), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["gears5"], sfx.hum(1.4, 120.0), -16), (T["gains"], sfx.pop(95), -5),
               (T["loses"], sfx.pop(96), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["s1"], sfx.pop(198), -3), (T["door"], sfx.pop(199), -5)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["group"], sfx.pop(105), -6), (T["lazy"], sfx.hum(1.0, 70.0), -18),
               (T["effort"], sfx.womp(), -12)]
        return ev


NAME = "differential"
EPISODE = Differential
