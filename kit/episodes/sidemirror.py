"""Episode 138 - why the passenger side mirror is curved and says "objects in mirror are closer than they appear" (a flat mirror
shows a thin slice of road, a mirror curved like the back of a spoon shows much more, but the wider view makes everything look
smaller and the brain reads small as far away, so a car that looks far back may be close; the driver's mirror is close to your
eyes so flat works, the far mirror would show only a strip, so it curves; even a curved mirror cannot show everything, a car can
hide beside you, so glance over your shoulder; in the United States the driver's mirror must be flat, in Europe the warning is
not even required).  v2 look, look-3 finish.  Made-up cars, no brand marks, no faces, no hands.

Sets: mirror (hook: the passenger mirror shrinks the road; break1: flat shows true sizes, this one shrinks), curve (fix1: flat =
a thin slice, curved like the back of a spoon = much more), brain (break2: a wider view makes everything smaller; fix2: the brain
reads small as far away), both (break3: why not flat on both sides; fix3: the near mirror is flat, the far one would show a
strip so it curves), blind (break4: a car hides beside you; fix4, cta: glance over your shoulder), done (reveal: a curve shows
more road but smaller; closer: the finished mirror), law (stat: USA flat driver's mirror, Europe needs no warning), park (tag:
it warns you every day and you still park by the beeping).
"""
from v2_base import *  # noqa: F401,F403

GOLD = "#FDE047"
CYAN = "#38BDF8"
ORG = "#FB923C"
RED = "#F43F5E"
GRN = "#34D399"
CAR1, CAR2, CAR3 = "#38BDF8", "#F59E0B", "#A78BFA"
WARN_TXT = ("OBJECTS IN MIRROR ARE", "CLOSER THAN THEY APPEAR")      # the real printed warning (US), always in English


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


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=10, head=26):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - math.cos(ang) * head * 0.8, y1 - math.sin(ang) * head * 0.8
    nx, ny = -math.sin(ang), math.cos(ang)
    c.drawLine(x0, y0, bx, by, P("#000000", 0.35 * a, stroke=w + 5, blur=3))
    c.drawLine(x0, y0, bx, by, P(col, a, stroke=w))
    c.drawPath(path_of([(x1, y1), (bx + nx * head * 0.6, by + ny * head * 0.6), (bx - nx * head * 0.6, by - ny * head * 0.6)]), P(col, a))


def road_top(c, x0, x1, y0, y1, lanes=3, a=1.0, scroll=0.0):
    """A road seen from above: dark asphalt, bright edge lines, dashed lane lines."""
    if a <= 0:
        return
    c.drawRect(R(x0, y0, x1 - x0, y1 - y0), lin_paint(x0, 0, x1, 0, ["#1F2547", "#2D3562", "#1F2547"], a=a))
    for i in range(lanes + 1):
        x = lerp(x0, x1, i / lanes)
        if i in (0, lanes):
            c.drawLine(x, y0, x, y1, P("#C9D2FF", 0.85 * a, stroke=6))
        else:
            dp = P("#C9D2FF", 0.55 * a, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([44, 38], scroll))
            c.drawLine(x, y0, x, y1, dp)


def car_top(c, x, y, s=1.0, col=CAR1, a=1.0, lights=0.0, rot=0.0):
    """A made-up car seen from above, front up, 150 x 330 at s = 1.  (x, y) = its middle."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-82, -148, 164, 330, 52), P("#000000", 0.4 * a, blur=16))
    for wx in (-86, 70):
        for wy in (-112, 66):
            c.drawRRect(rr(wx, wy, 16, 64, 6), P("#0B1020", a))
    body = rr(-75, -165, 150, 330, 46)
    c.drawRRect(body, lin_paint(-75, 0, 75, 0, [shade(col, -0.35), col, shade(col, -0.35)], a=a))
    c.drawRRect(body, P("#FFFFFF", 0.7 * a, stroke=3.5))
    c.drawPath(path_of([(-56, -96), (56, -96), (64, -44), (-64, -44)]), P("#BFE6FF", 0.85 * a))
    c.drawRRect(rr(-58, -44, 116, 96, 14), lin_paint(-58, 0, 58, 0, [shade(col, 0.15), shade(col, 0.35)], a=a))
    c.drawPath(path_of([(-52, 52), (52, 52), (58, 92), (-58, 92)]), P("#8FC8EF", 0.85 * a))
    for hx in (-54, 30):
        c.drawRRect(rr(hx, -161, 24, 10, 5), P("#FEF3C7", a))
        c.drawRRect(rr(hx, 151, 24, 10, 5), P(RED, (0.55 + 0.45 * lights) * a))
    for mx in (-102, 74):
        c.drawRRect(rr(mx, -92, 28, 22, 9), P(shade(col, -0.2), a))
    c.restore()


def rear_car(c, x, y, s=1.0, col=CAR1, a=1.0):
    """A made-up car seen from behind (200 wide at s = 1); y = the ground under its wheels."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-110, -8, 220, 36), P("#000000", 0.35 * a, blur=8))
    c.drawRRect(rr(-70, -150, 140, 62, 26), lin_paint(0, -150, 0, -88, [shade(col, 0.1), shade(col, -0.25)], a=a))
    c.drawRRect(rr(-100, -112, 200, 112, 30), lin_paint(0, -112, 0, 0, [shade(col, 0.25), col, shade(col, -0.3)], a=a))
    c.drawRRect(rr(-56, -140, 112, 40, 16), P("#BFE6FF", 0.9 * a))
    for lx in (-94, 64):
        c.drawRRect(rr(lx, -78, 30, 16, 6), P(RED, a))
    c.drawRRect(rr(-30, -40, 60, 14, 6), P("#E2E8F0", 0.9 * a))
    for wx in (-90, 58):
        c.drawRRect(rr(wx, -22, 32, 24, 8), P("#0B1020", a))
    c.drawRRect(rr(-100, -112, 200, 112, 30), P("#FFFFFF", 0.5 * a, stroke=3))
    c.restore()


def mirror_glass(c, cx, cy, w, h, cars, convex=False, a=1.0, t=0.0, txt=0.0, wide=0.0):
    """A side mirror seen from the driver's seat: a dark housing round a pane that shows the road behind.  cars: [(dx, dy, scale,
    colour, alpha)] as pixel offsets of the ground under each car from the middle of the pane.  convex: the vignette and the round
    glare of a curved pane.  txt: how much of the printed warning shows.  wide: extra buildings / road at the sides."""
    if a <= 0:
        return
    c.drawRRect(rr(cx - w / 2 - 14, cy - h / 2 - 4, w + 28, h + 28, 64), P("#000000", 0.4 * a, blur=18))
    c.drawRRect(rr(cx - w / 2 - 22, cy - h / 2 - 22, w + 44, h + 44, 64), lin_paint(0, cy - h / 2, 0, cy + h / 2, ["#46557A", "#1A243F"], a=a))
    c.drawRRect(rr(cx - w / 2 - 22, cy - h / 2 - 22, w + 44, h + 44, 64), P("#FFFFFF", 0.55 * a, stroke=4))
    c.save()
    c.clipRRect(rr(cx - w / 2, cy - h / 2, w, h, 46), doAntiAlias=True)
    yh = cy - h * 0.12
    c.drawRect(R(cx - w / 2, cy - h / 2, w, yh - (cy - h / 2) + 2), lin_paint(0, cy - h / 2, 0, yh, ["#7EC0FF", "#DDF0FF"], a=a))
    for i, (bx, bw, bh) in enumerate(((-0.42, 0.14, 0.12), (-0.24, 0.1, 0.18), (0.18, 0.12, 0.15), (0.36, 0.14, 0.2), (0.05, 0.08, 0.1))):
        c.drawRect(R(cx + bx * w - bw * w / 2, yh - bh * h, bw * w, bh * h + 2), P("#6D8DBF", 0.85 * a))
    c.drawRect(R(cx - w / 2, yh, w, cy + h / 2 - yh), P("#33405F", a))
    c.drawPath(path_of([(cx - w * 0.07, yh), (cx + w * 0.07, yh), (cx + w * 0.58, cy + h / 2), (cx - w * 0.58, cy + h / 2)]), P("#252C4B", a))
    for k_ in (-1, 0, 1):
        c.drawLine(cx + k_ * w * 0.035, yh, cx + k_ * w * 0.3, cy + h / 2, P("#E2E8FF", 0.55 * a, stroke=4))
    if wide > 0:                                                     # a curved pane shows more at the sides
        for sg in (-1, 1):
            c.drawRect(R(cx + sg * w * 0.5 - (w * 0.1 if sg > 0 else 0) - (0 if sg > 0 else w * 0.0), yh - h * 0.14, w * 0.1, h * 0.16),
                       P("#5F7FB0", 0.8 * wide * a))
    for dx, dy, sc, col, ca in sorted(cars, key=lambda q: q[1]):
        rear_car(c, cx + dx, cy + dy, sc, col, a * ca)
    if convex:
        c.drawRect(R(cx - w / 2, cy - h / 2, w, h), rad_paint(cx, cy, w * 0.62, [("#000000", 0.0), ("#000000", 0.0), ("#031018", 0.6)], [0.0, 0.58, 1.0]))
        c.drawArc(R(cx - w / 2 + 24, cy - h / 2 + 18, w * 0.62, h * 0.7), 195, 62, False, P("#FFFFFF", 0.4 * a, stroke=12))
    else:
        c.drawPath(path_of([(cx - w * 0.5, cy - h * 0.5), (cx - w * 0.18, cy - h * 0.5), (cx - w * 0.5, cy + h * 0.1)]), P("#FFFFFF", 0.14 * a))
    if txt > 0:
        fs = max(14.0, w * 0.045)
        text(c, WARN_TXT[0], cx, cy + h / 2 - fs * 2.7, fs, "#FFFFFF", "Poppins-Bold", a=0.92 * txt * a)
        text(c, WARN_TXT[1], cx, cy + h / 2 - fs * 1.3, fs, "#FFFFFF", "Poppins-Bold", a=0.92 * txt * a)
    c.restore()
    c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 46), P("#0B1020", 0.8 * a, stroke=4))


def eye(c, x, y, r, a=1.0, look=0.0):
    """A plain eye symbol (almond, iris, pupil): where the driver looks from.  No face."""
    if a <= 0:
        return
    p = skia.Path()
    p.moveTo(x - r, y)
    p.quadTo(x, y - r * 1.0, x + r, y)
    p.quadTo(x, y + r * 1.0, x - r, y)
    add_glow(c, x, y, r * 1.8, "#FFFFFF", 0.25 * a)
    c.drawPath(p, P("#FFFFFF", a))
    c.drawCircle(x + look * r * 0.45, y, r * 0.46, P("#0369A1", a))
    c.drawCircle(x + look * r * 0.45, y, r * 0.22, P("#04121E", a))
    c.drawPath(p, P("#0B1020", 0.8 * a, stroke=3))


def wedge(c, ox, oy, ang, half, length, col, a=1.0):
    """A view cone from (ox, oy) opening along ang (degrees, 90 = straight down the screen)."""
    if a <= 0 or half <= 0:
        return
    pts = [(ox, oy)]
    for k in range(9):
        aa = math.radians(ang - half + 2 * half * k / 8.0)
        pts.append((ox + math.cos(aa) * length, oy + math.sin(aa) * length))
    c.drawPath(path_of(pts), rad_paint(ox, oy, length, [(col, 0.6 * a), (col, 0.1 * a)], [0.0, 1.0]))
    for sg in (-1, 1):
        aa = math.radians(ang + sg * half)
        c.drawLine(ox, oy, ox + math.cos(aa) * length, oy + math.sin(aa) * length, P(col, 0.85 * a, stroke=4))


def mirror_td(c, x, y, ang, bend, a=1.0, w=96):
    """A mirror seen from above: a short bar that bends into a curve as bend goes 0 -> 1.  ang: where its glass faces."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang - 90)
    sag = 34 * bend
    p = skia.Path()
    p.moveTo(-w / 2, 0)
    p.quadTo(0, 2 * sag, w / 2, 0)
    c.drawPath(p, P("#000000", 0.35 * a, stroke=26, blur=4))
    c.drawPath(p, P("#1E293B", a, stroke=24))
    c.drawPath(p, P("#E2E8F0", a, stroke=13))
    c.drawPath(p, P("#FFFFFF", 0.8 * a, stroke=4))
    c.restore()


def spoon(c, x, y, s=1.0, a=1.0, rot=0.0):
    """A plain spoon seen from the back (the round side), bowl up."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-12, 40, 24, 190, 12), lin_paint(-12, 0, 12, 0, ["#8FA0BC", "#F1F5F9", "#8FA0BC"], a=a))
    c.drawOval(R(-62, -80, 124, 150), P("#000000", 0.35 * a, blur=10))
    c.drawOval(R(-62, -86, 124, 150), lin_paint(-62, -86, 62, 64, ["#F8FAFC", "#9FB0C8", "#5B6B88"], a=a))
    c.drawOval(R(-62, -86, 124, 150), P("#FFFFFF", 0.8 * a, stroke=4))
    c.drawOval(R(-36, -64, 40, 70), P("#FFFFFF", 0.45 * a, blur=5))
    c.restore()


def brain(c, x, y, s=1.0, a=1.0):
    """A cartoon brain (two lobes and some folds): where the guess about far and near is made."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-48, 48):
        c.drawOval(R(dx - 62, -62, 124, 124), P("#000000", 0.3 * a, blur=8))
    for dx in (-48, 48):
        c.drawOval(R(dx - 62, -66, 124, 124), P("#F9A8D4", a))
        c.drawOval(R(dx - 62, -66, 124, 124), P("#BE185D", 0.9 * a, stroke=4))
    c.drawLine(0, -62, 0, 54, P("#BE185D", 0.9 * a, stroke=5))
    for dx, dy in ((-66, -24), (-30, 14), (-60, 30), (30, -28), (64, 6), (34, 34)):
        c.drawArc(R(x * 0 + dx - 20, dy - 14, 40, 30), 200, 220, False, P("#BE185D", 0.8 * a, stroke=4))
    c.restore()


def prefix_pts(pts, u):
    """The first part (0..1) of a polyline, as a shorter polyline."""
    segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    d = clamp(u) * sum(segs)
    out = [pts[0]]
    for (a, b), sg in zip(zip(pts, pts[1:]), segs):
        if d >= sg:
            out.append(b)
            d -= sg
        else:
            k = d / sg if sg else 0.0
            out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            break
    return out


class SideMirror(EpisodeV2):
    BUILD_NO = 138
    LOOK = 3
    FIRST_SET = "mirror"
    CLEAR = "#041320"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "SIDE MIRROR", "ar_sa": "مراية جانبية"}
    EMPH = {"en": ["PASSENGER", "MIRROR", "SHRINKS", "PURPOSE", "FLAT", "TRUE", "SLICE", "CURVED", "SPOON", "MORE", "WIDER",
                   "SMALLER", "PROBLEM", "BRAIN", "FAR", "CLOSE", "BOTH", "EYES", "STRIP", "CURVES", "EVERYTHING", "HIDE",
                   "BESIDE", "GLANCE", "SHOULDER", "LANES", "FOLLOW", "SWITCH", "FARTHER", "STATES", "EUROPE", "WARNING",
                   "REQUIRED", "CONGRATS", "YOURSELF", "WARNS", "DAY", "PARK", "BEEPING"],
            "ar_sa": ["الراكب", "مراية", "تصغر", "قصد", "المسطحه", "صح", "شريحه", "المقوسه", "الملعقه", "اكثر", "الواسع", "اصغر",
                      "المشكله", "مخك", "بعيد", "قريبه", "الجهتين", "عينك", "شريط", "نقوسها", "كل", "تختبي", "جنبك", "التفت",
                      "كتفك", "المسار", "تابعنا", "المفتاح", "ابعد", "امريكا", "اوروبا", "التحذير", "مطلوب", "مبروك", "بنفسك",
                      "تحذرك", "يوم", "تركن", "الصفير"]}
    KEYS = {"ar_sa": {
        ("hook", "PASSENGER"): "الراكب", ("hook", "SHRINKS"): "تصغر", ("hook", "PURPOSE"): "قصد",
        ("break1", "FLAT"): "المسطحه", ("break1", "TRUE"): "صح", ("break1", "WHY"): "ليش", ("break1", "SHRINK"): "تصغر",
        ("fix1", "FLAT"): "المسطحه", ("fix1", "SLICE"): "شريحه", ("fix1", "CURVED"): "المقوسه", ("fix1", "SPOON"): "الملعقه",
        ("fix1", "MORE"): "اكثر",
        ("break2", "WIDER"): "الواسع", ("break2", "SMALLER"): "اصغر", ("break2", "WHY"): "وش", ("break2", "PROBLEM"): "المشكله",
        ("fix2", "BRAIN"): "مخك", ("fix2", "SMALL"): "الصغير", ("fix2", "FAR"): "بعيد", ("fix2", "CAR"): "السياره",
        ("fix2", "CLOSE"): "قريبه",
        ("break3", "WHY"): "ليش", ("break3", "FLAT"): "مسطحه", ("break3", "BOTH"): "الجهتين",
        ("fix3", "EYES"): "عينك", ("fix3", "FLAT"): "المسطحه", ("fix3", "FAR"): "البعيده", ("fix3", "STRIP"): "شريط",
        ("fix3", "CURVES"): "نقوسها",
        ("break4", "CURVED"): "المقوسه", ("break4", "EVERYTHING"): "كل", ("break4", "HIDE"): "تختبي", ("break4", "BESIDE"): "جنبك",
        ("fix4", "GLANCE"): "التفت", ("fix4", "SHOULDER"): "كتفك", ("fix4", "LANES"): "المسار", ("fix4", "SHOWS"): "يعرض",
        ("fix4", "CANNOT"): "تخفيه",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "CURVE"): "المقوسه", ("reveal", "MORE"): "اكثر", ("reveal", "SMALLER"): "اصغر", ("reveal", "FARTHER"): "ابعد",
        ("stat", "STATES"): "امريكا", ("stat", "FLAT"): "مسطحه", ("stat", "EUROPE"): "اوروبا", ("stat", "WARNING"): "التحذير",
        ("stat", "REQUIRED"): "مطلوب",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "WARNS"): "تحذرك", ("tag", "DAY"): "يوم", ("tag", "PARK"): "تركن", ("tag", "BEEPING"): "الصفير"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a ceiling fan switch"),
                   "stat": [],
                   "stat2": [("USA", "DRIVER'S MIRROR: FLAT"), ("EU", "NO WARNING NEEDED")],
                   "L": {"hook1": "YOUR CAR'S PASSENGER MIRROR", "hook2": "SHRINKS THE ROAD ON PURPOSE",
                         "lab_true": "TRUE SIZE", "lab_shrunk": "SHRUNK",
                         "flatshows": "A FLAT MIRROR SHOWS TRUE SIZES", "why1": "SO WHY DOES THIS ONE SHRINK THINGS?",
                         "lab_flat": "FLAT: TRUE SIZE", "lab_this": "THIS ONE: SHRUNK",
                         "slice": "A FLAT MIRROR SHOWS A THIN SLICE", "spoonchip": "CURVED LIKE THE BACK OF A SPOON",
                         "muchmore": "IT SHOWS MUCH MORE", "lab_slice": "THIN SLICE", "lab_wide": "WIDE VIEW",
                         "lab_spoon": "BACK OF A SPOON",
                         "wider": "A WIDER VIEW", "smaller": "MAKES EVERYTHING LOOK SMALLER", "prob": "WHY IS THAT A PROBLEM?",
                         "brainsays": "YOUR BRAIN READS SMALL AS FAR", "carclose": "A CAR THAT LOOKS FAR MAY BE CLOSE",
                         "lab_looksfar": "LOOKS FAR", "lab_isclose": "IS CLOSE", "lab_brain": "YOUR BRAIN",
                         "bothflat": "WHY NOT A FLAT MIRROR ON BOTH SIDES?",
                         "near": "THE DRIVER'S MIRROR IS CLOSE TO YOUR EYES", "farstrip": "THE FAR ONE WOULD SHOW ONLY A STRIP",
                         "socurve": "SO IT CURVES", "lab_eyes": "YOUR EYES", "lab_near": "CLOSE: FLAT WORKS",
                         "lab_far": "FAR: ONLY A STRIP",
                         "evencurve": "EVEN A CURVED MIRROR CAN'T SHOW ALL", "hides": "A CAR CAN HIDE BESIDE YOU",
                         "lab_blind": "BLIND SPOT",
                         "glance": "GLANCE OVER YOUR SHOULDER", "beforelane": "BEFORE YOU CHANGE LANES",
                         "shows": "IT SHOWS WHAT THE MIRROR CANNOT", "lab_seen": "SEEN!",
                         "r1": "A CURVE SHOWS MORE ROAD", "r2": "BUT SMALLER", "r3": "SO THINGS LOOK FARTHER THAN THEY ARE",
                         "lab_more": "MORE ROAD", "lab_smaller": "SMALLER", "name": "SIDE MIRROR",
                         "uslaw": "IN THE US THE DRIVER'S MIRROR MUST BE FLAT", "eulaw": "IN EUROPE THE WARNING IS NOT REQUIRED",
                         "lab_warn": "THE WARNING", "lab_nowarn": "NO WARNING", "lab_drv": "DRIVER'S MIRROR",
                         "warnsyou": "IT WARNS YOU EVERY DAY", "stillpark": "YOU STILL PARK BY THE BEEPING",
                         "lab_beep": "BEEP BEEP"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: مفتاح مروحة السقف"),
                      "stat": [],
                      "stat2": [("USA", "مراية السواق: مسطحة"), ("EU", "التحذير مو مطلوب")],
                      "L": {"hook1": "مراية الراكب في سيارتك", "hook2": "تصغّر الشارع عن قصد",
                            "lab_true": "الحجم الصحيح", "lab_shrunk": "مصغّر",
                            "flatshows": "المسطحة تعرض الأحجام صح", "why1": "طيب، ليش هذي تصغّر؟",
                            "lab_flat": "مسطحة: حجم صحيح", "lab_this": "هذي: مصغّر",
                            "slice": "المسطحة تعرض شريحة ضيقة", "spoonchip": "مقوسة مثل ظهر الملعقة",
                            "muchmore": "تعرض أكثر بكثير", "lab_slice": "شريحة ضيقة", "lab_wide": "منظر واسع",
                            "lab_spoon": "ظهر الملعقة",
                            "wider": "المنظر الواسع", "smaller": "يخلي كل شي يبان أصغر", "prob": "وش المشكلة؟",
                            "brainsays": "مخك يحسب الصغير بعيد", "carclose": "اللي تبان بعيدة ممكن تكون قريبة",
                            "lab_looksfar": "تبان بعيدة", "lab_isclose": "قريبة", "lab_brain": "مخك",
                            "bothflat": "ليش ما نخليها مسطحة على الجهتين؟",
                            "near": "مراية السواق قريبة من عينك", "farstrip": "والبعيدة تعرض شريط بس",
                            "socurve": "عشان كذا نقوّسها", "lab_eyes": "عينك", "lab_near": "قريبة: المسطحة تكفي",
                            "lab_far": "بعيدة: شريط بس",
                            "evencurve": "المقوسة ما تعرض كل شي", "hides": "سيارة ممكن تختبي جنبك",
                            "lab_blind": "النقطة العمياء",
                            "glance": "التفت فوق كتفك", "beforelane": "قبل ما تغير المسار",
                            "shows": "يعرض اللي تخفيه المراية", "lab_seen": "شفتها!",
                            "r1": "المقوسة تعرض شارع أكثر", "r2": "بس أصغر", "r3": "فتبان الأشياء أبعد من حقيقتها",
                            "lab_more": "شارع أكثر", "lab_smaller": "أصغر", "name": "مراية جانبية",
                            "uslaw": "في أمريكا مراية السواق مسطحة بالقانون", "eulaw": "في أوروبا التحذير مو مطلوب",
                            "lab_warn": "التحذير", "lab_nowarn": "بدون تحذير", "lab_drv": "مراية السواق",
                            "warnsyou": "تحذرك كل يوم", "stillpark": "ولسا تركن على صوت الصفير",
                            "lab_beep": "بيب بيب"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "passenger": ("hook", "PASSENGER", 0.25), "shrinks": ("hook", "SHRINKS", 0.6), "purpose": ("hook", "PURPOSE", 0.9),
            "flat1": ("break1", "FLAT", 0.1), "true": ("break1", "TRUE", 0.35), "why1": ("break1", "WHY", 0.62),
            "shrink1": ("break1", "SHRINK", 0.9),
            "flat2": ("fix1", "FLAT", 0.08), "slice": ("fix1", "SLICE", 0.3), "curved": ("fix1", "CURVED", 0.5),
            "spoon": ("fix1", "SPOON", 0.72), "more": ("fix1", "MORE", 0.92),
            "wider": ("break2", "WIDER", 0.2), "smaller": ("break2", "SMALLER", 0.5), "why2": ("break2", "WHY", 0.75),
            "problem": ("break2", "PROBLEM", 0.92),
            "brain": ("fix2", "BRAIN", 0.1), "small2": ("fix2", "SMALL", 0.3), "far": ("fix2", "FAR", 0.5),
            "car": ("fix2", "CAR", 0.68), "close": ("fix2", "CLOSE", 0.92),
            "why3": ("break3", "WHY", 0.15), "flat3": ("break3", "FLAT", 0.5), "both": ("break3", "BOTH", 0.85),
            "eyes": ("fix3", "EYES", 0.22), "flat4": ("fix3", "FLAT", 0.4), "far4": ("fix3", "FAR", 0.58),
            "strip": ("fix3", "STRIP", 0.78), "curves": ("fix3", "CURVES", 0.95),
            "curved4": ("break4", "CURVED", 0.15), "everything": ("break4", "EVERYTHING", 0.5), "hide": ("break4", "HIDE", 0.78),
            "beside": ("break4", "BESIDE", 0.93),
            "glance": ("fix4", "GLANCE", 0.15), "shoulder": ("fix4", "SHOULDER", 0.35), "lanes": ("fix4", "LANES", 0.6),
            "shows": ("fix4", "SHOWS", 0.8), "cannot": ("fix4", "CANNOT", 0.95),
            "follow": ("cta", "FOLLOW", 0.1),
            "curve5": ("reveal", "CURVE", 0.08), "more5": ("reveal", "MORE", 0.3), "smaller5": ("reveal", "SMALLER", 0.55),
            "farther": ("reveal", "FARTHER", 0.8),
            "states": ("stat", "STATES", 0.15), "flat5": ("stat", "FLAT", 0.38), "europe": ("stat", "EUROPE", 0.6),
            "warning": ("stat", "WARNING", 0.8), "required": ("stat", "REQUIRED", 0.95),
            "cong2": ("closer", "CONGRATS", 0.16),
            "warns": ("tag", "WARNS", 0.1), "day": ("tag", "DAY", 0.4), "park": ("tag", "PARK", 0.65),
            "beeping": ("tag", "BEEPING", 0.92)})
        for a_, b_, d_ in (("shrinks", "passenger", 0.4), ("purpose", "shrinks", 0.4),
                           ("true", "flat1", 0.4), ("why1", "true", 0.5), ("shrink1", "why1", 0.4),
                           ("slice", "flat2", 0.4), ("curved", "slice", 0.5), ("spoon", "curved", 0.4), ("more", "spoon", 0.5),
                           ("smaller", "wider", 0.4), ("why2", "smaller", 0.5), ("problem", "why2", 0.4),
                           ("small2", "brain", 0.4), ("far", "small2", 0.4), ("car", "far", 0.5), ("close", "car", 0.5),
                           ("flat3", "why3", 0.5), ("both", "flat3", 0.4),
                           ("flat4", "eyes", 0.5), ("far4", "flat4", 0.4), ("strip", "far4", 0.4), ("curves", "strip", 0.5),
                           ("everything", "curved4", 0.5), ("hide", "everything", 0.4), ("beside", "hide", 0.4),
                           ("shoulder", "glance", 0.4), ("lanes", "shoulder", 0.5), ("shows", "lanes", 0.5),
                           ("cannot", "shows", 0.4),
                           ("more5", "curve5", 0.4), ("smaller5", "more5", 0.5), ("farther", "smaller5", 0.5),
                           ("flat5", "states", 0.5), ("europe", "flat5", 0.5), ("warning", "europe", 0.4),
                           ("required", "warning", 0.4),
                           ("day", "warns", 0.4), ("park", "day", 0.5), ("beeping", "park", 0.5)):
            T[a_] = max(T[a_], T[b_] + d_)
        self.cut(s("fix1") - 0.12, "curve", 1)
        self.cut(s("break2") - 0.12, "brain", -1)
        self.cut(s("break3") - 0.12, "both", 1)
        self.cut(s("break4") - 0.12, "blind", -1)
        self.cut(s("reveal") - 0.12, "done", 1)
        self.cut(s("stat") - 0.12, "law", -1)
        self.cut(s("closer") - 0.12, "done", 1)
        self.cut(s("tag") - 0.2, "park", -1)
        self.spans = [(T["why1"], T["more"]), (T["wider"], T["close"]), (T["why3"], T["curves"]), (T["hide"], T["cannot"])]
        self.shakes = [(T["why1"], 0.3, 5), (T["problem"], 0.4, 6), (T["why3"], 0.3, 5), (T["hide"], 0.4, 7),
                       (s("closer") + 0.2, 0.3, 5), (T["beeping"], 0.4, 8)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B2F44", "#04141F"])

    def room(self, c, t):
        vrect(c, 0, 0, W, H, ["#04141F", "#0B2F44", "#124A66"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, 1262, P("#7DD3FC", 0.06, stroke=2))
        for gy in range(280, 1263, 135):
            c.drawLine(0, gy, W, gy, P("#7DD3FC", 0.06, stroke=2))
        add_glow(c, 540, 760, 650, "#5EC8FF", 0.12)

    def pop(self, c, cx, cy, k):
        c.translate(cx, cy)
        c.scale(k, k)
        c.translate(-cx, -cy)

    # ------------------------------------------------------------------ set: mirror (hook, break1)
    def draw_mirror(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.35, 0.25
        self.room(c, t)
        if ph == "hook":
            k = e_back(prog(t, 0.05, 0.75))
            sh = smooth(prog(t, T["shrinks"] - 0.2, T["shrinks"] + 0.7))
            cx, cy = 540, 860
            c.save()
            self.pop(c, cx, cy, k)
            mirror_glass(c, cx, cy, 640, 440, [(0, 90, lerp(1.0, 0.42, sh), CAR1, 1.0)], convex=True, t=t)
            c.restore()
            da = smooth(prog(t, T["shrinks"] - 0.1, T["shrinks"] + 0.3)) * min(k, 1.0)
            if da > 0:
                dp = P(GOLD, 0.95 * da, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([16, 12], t * 30))
                c.drawRRect(rr(cx - 104, cy + 90 - 156, 208, 162, 34), dp)
                arrow(c, cx - 196, cy + 20, cx - 118, cy + 20, GOLD, 0.95 * da * sh, 9, 24)
                arrow(c, cx + 196, cy + 20, cx + 118, cy + 20, GOLD, 0.95 * da * sh, 9, 24)
            return
        k = e_back(prog(t, s("break1") - 0.05, s("break1") + 0.5))
        k2 = e_back(prog(t, T["why1"] - 0.3, T["why1"] + 0.2))
        c.save()
        self.pop(c, 300, 860, k)
        mirror_glass(c, 300, 860, 400, 300, [(0, 70, 0.78, CAR1, 1.0)], convex=False, t=t)
        c.restore()
        if k2 > 0:
            c.save()
            self.pop(c, 780, 860, k2)
            mirror_glass(c, 780, 860, 400, 300, [(0, 70, 0.34, CAR1, 1.0)], convex=True, t=t, wide=1.0)
            c.restore()
            qk = e_back(prog(t, T["why1"] - 0.1, T["why1"] + 0.3))
            if qk > 0:
                text(c, "?", 780, 650 + 8 * math.sin(t * 4), 140 * qk, GOLD, "Poppins-Black")

    def ui_mirror(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hook1", s("hook"), T["shrinks"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "hook2", T["shrinks"] - 0.1, s("break1") - 0.12, accent=GOLD, size=42)
            self.label(644, 796, 800, 560, "lab_true", T["shrinks"] + 0.2, s("break1") - 0.12, GOLD, 30)
            self.label(540, 920, 540, 1150, "lab_shrunk", T["shrinks"] + 0.4, s("break1") - 0.12, CYAN, 30)
        else:
            self.chip(540, 340, "flatshows", s("break1") + 0.05, T["why1"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "why1", T["why1"] - 0.1, s("fix1") - 0.12, accent=GOLD, size=38)
            self.label(300, 1010, 300, 1120, "lab_flat", T["true"] - 0.1, s("fix1") - 0.12, GRN, 28)
            self.label(780, 1010, 780, 1120, "lab_this", T["why1"] + 0.1, s("fix1") - 0.12, RED, 28)
            self.red(T["why1"])
            self.badge("alert", T["why1"] + 0.2, s("fix1") - 0.2, x=950, y=560)

    # ------------------------------------------------------------------ set: curve (fix1)
    def draw_curve(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.35, 0.25
        self.room(c, t)
        k = e_back(prog(t, s("fix1") - 0.05, s("fix1") + 0.5))
        bend = smooth(prog(t, T["curved"] - 0.2, T["curved"] + 0.7))
        half = lerp(9.0, 38.0, bend)
        mx, my = 540, 640
        c.save()
        self.pop(c, 540, 900, k)
        road_top(c, 240, 840, 690, 1250, 3, 1.0, t * 40)
        wedge(c, mx, my + 20, 90, half, 600, GOLD, 0.9)
        for cx_, cy_, col in ((340, 1010, CAR2), (540, 880, CAR1), (740, 1120, CAR3)):
            ang = abs(math.degrees(math.atan2(cx_ - mx, cy_ - (my + 20))))
            vis = smooth((half - ang) / 5.0 + 0.5)
            car_top(c, cx_, cy_, 0.55, mix("#5B6B88", col, vis), 0.55 + 0.45 * vis)
            if vis > 0.2:
                c.drawRRect(rr(cx_ - 50, cy_ - 104, 100, 208, 28), P(GRN, 0.9 * vis, stroke=5))
        mirror_td(c, mx, my, 90, bend)
        c.restore()
        spk = e_back(prog(t, T["spoon"] - 0.2, T["spoon"] + 0.4))
        if spk > 0:
            c.save()
            self.pop(c, 890, 590, spk)
            spoon(c, 890, 560, 0.62, 1.0, -18)
            c.restore()

    def ui_curve(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "slice", s("fix1") + 0.05, T["curved"] - 0.1, accent=GOLD, size=40)
        self.chip(540, 340, "spoonchip", T["curved"] - 0.1, T["more"] - 0.1, accent=CYAN, size=38)
        self.chip(540, 340, "muchmore", T["more"] - 0.1, s("break2") - 0.12, accent=GOOD, size=44)
        self.label(540, 800, 240, 780, "lab_slice", T["slice"] - 0.1, T["curved"] + 0.2, GOLD, 30)
        self.label(640, 800, 880, 800, "lab_wide", T["more"] - 0.2, s("break2") - 0.12, GRN, 30)
        self.label(890, 530, 690, 470, "lab_spoon", T["spoon"] - 0.1, s("break2") - 0.12, CYAN, 30)
        self.badge("check", T["more"] + 0.3, s("break2") - 0.15, x=140, y=560)

    # ------------------------------------------------------------------ set: brain (break2, fix2)
    def draw_brain(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.35, 0.25
        self.room(c, t)
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.05, s("break2") + 0.5))
            wide = smooth(prog(t, T["wider"] - 0.1, T["wider"] + 0.8))
            cs = lerp(0.95, 0.42, wide)
            cars = [(0, 110, cs, CAR1, 1.0), (-190, 70, 0.3, CAR2, wide), (190, 55, 0.27, CAR3, wide)]
            c.save()
            self.pop(c, 540, 860, k)
            mirror_glass(c, 540, 860, 640, 440, cars, convex=True, t=t, wide=wide)
            c.restore()
            if wide > 0.02:
                for sg in (-1, 1):
                    arrow(c, 540 + sg * 350, 860, 540 + sg * 440, 860, CYAN, 0.95 * wide, 9, 24)
            da = smooth(prog(t, T["smaller"] - 0.1, T["smaller"] + 0.3))
            if da > 0:
                dp = P(GOLD, 0.95 * da, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([16, 12], t * 30))
                c.drawRRect(rr(540 - 98, 860 + 110 - 148, 196, 154, 32), dp)
            qk = e_back(prog(t, T["problem"] - 0.1, T["problem"] + 0.3))
            if qk > 0:
                text(c, "?", 540, 690 + 8 * math.sin(t * 4), 150 * qk, GOLD, "Poppins-Black")
            return
        kk = e_back(prog(t, s("fix2") - 0.05, s("fix2") + 0.5))
        bk = e_back(prog(t, T["brain"] - 0.1, T["brain"] + 0.4))
        sm = e_back(prog(t, T["small2"] - 0.1, T["small2"] + 0.4))
        ck = e_back(prog(t, T["car"] - 0.2, T["car"] + 0.4))
        c.save()
        self.pop(c, 540, 700, kk)
        mirror_glass(c, 540, 700, 500, 300, [(0, 50, 0.3 * min(sm, 1.0), CAR1, min(sm, 1.0))], convex=True, t=t, wide=1.0)
        c.restore()
        if bk > 0:
            c.save()
            self.pop(c, 130, 700, bk)
            brain(c, 130, 700, 0.62, 1.0)
            c.restore()
        if ck > 0:
            c.save()
            self.pop(c, 540, 1060, ck)
            road_top(c, 380, 700, 900, 1252, 2, 1.0, t * 40)
            car_top(c, 460, 990, 0.5, CAR1, 1.0)
            car_top(c, 460, 1170, 0.5, CAR2, 1.0)
            gap = smooth(prog(t, T["close"] - 0.2, T["close"] + 0.3))
            if gap > 0:
                c.drawRRect(rr(412, 1066, 96, 22, 8), P(RED, 0.9 * gap * (0.7 + 0.3 * math.sin(t * 10))))
            c.restore()

    def ui_brain(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 340, "wider", s("break2") + 0.05, T["smaller"] - 0.1, accent=CYAN, size=44)
            self.chip(540, 340, "smaller", T["smaller"] - 0.1, T["why2"] - 0.1, accent=GOLD, size=36)
            self.chip(540, 340, "prob", T["why2"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.red(T["problem"] - 0.3)
            self.badge("alert", T["problem"] - 0.1, s("fix2") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "brainsays", s("fix2") + 0.05, T["car"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "carclose", T["car"] - 0.1, s("cta") - 0.12, accent=GOOD, size=38)
            self.label(130, 760, 130, 860, "lab_brain", T["brain"] - 0.1, s("cta") - 0.12, "#F9A8D4", 28)
            self.label(540, 750, 800, 500, "lab_looksfar", T["far"] - 0.1, s("cta") - 0.12, GOLD, 30)
            self.label(460, 1078, 830, 1078, "lab_isclose", T["close"] - 0.1, s("cta") - 0.12, RED, 30)
            self.badge("check", T["close"] + 0.4, s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: both (break3, fix3)
    def draw_both(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 840), 0.35, 0.25
        self.room(c, t)
        k = e_back(prog(t, s("break3") - 0.05, s("break3") + 0.5))
        wa = smooth(prog(t, T["flat3"] - 0.2, T["flat3"] + 0.3))
        bendR = smooth(prog(t, T["curves"] - 0.3, T["curves"] + 0.6))
        halfR = lerp(9.0, 26.0, bendR)
        ea = smooth(prog(t, T["eyes"] - 0.15, T["eyes"] + 0.35))
        cx, cy, sc = 540, 900, 1.5
        lm, rm = (cx - 132, cy - 122), (cx + 132, cy - 122)
        eyep = (cx - 45, cy - 22)
        c.save()
        self.pop(c, cx, cy, k)
        road_top(c, 230, 850, 600, 1252, 3, 1.0, t * 50)
        wedge(c, lm[0], lm[1] + 16, 100, 24, 520, GOLD, 0.9 * wa)
        wedge(c, rm[0], rm[1] + 16, 80, halfR, 520, GOLD if bendR < 0.5 else GRN, 0.9 * wa)
        car_top(c, cx, cy, sc, CAR1, 1.0)
        if ea > 0:
            for (mx_, my_) in (lm, rm):
                tri = path_of([eyep, (mx_ - 48, my_), (mx_ + 48, my_)])
                c.drawPath(tri, P("#FFFFFF", 0.16 * ea))
                c.drawLine(eyep[0], eyep[1], mx_ - 48, my_, P("#FFFFFF", 0.7 * ea, stroke=3))
                c.drawLine(eyep[0], eyep[1], mx_ + 48, my_, P("#FFFFFF", 0.7 * ea, stroke=3))
            eye(c, eyep[0], eyep[1], 24, ea, -0.2)
        mirror_td(c, lm[0], lm[1], 90, 0.0)
        mirror_td(c, rm[0], rm[1], 90, bendR)
        c.restore()
        qk = e_back(prog(t, T["both"] - 0.1, T["both"] + 0.3))
        if qk > 0 and self.phase(t) == "break3":
            text(c, "?", 540, 690 + 8 * math.sin(t * 4), 150 * qk, GOLD, "Poppins-Black")

    def ui_both(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 340, "bothflat", s("break3") + 0.05, s("fix3") - 0.12, accent=GOLD, size=38)
            self.red(T["both"])
            self.badge("alert", T["both"] + 0.1, s("fix3") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "near", s("fix3") + 0.05, T["far4"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "farstrip", T["far4"] - 0.1, T["curves"] - 0.1, accent=WARN, size=40)
            self.chip(540, 340, "socurve", T["curves"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.label(495, 878, 200, 700, "lab_eyes", T["eyes"] - 0.1, s("break4") - 0.12, "#FFFFFF", 30)
            self.label(408, 800, 190, 1080, "lab_near", T["flat4"] - 0.1, T["far4"] + 0.2, GRN, 28)
            self.label(672, 800, 880, 1080, "lab_far", T["far4"] - 0.1, T["curves"] + 0.2, RED, 28)
            self.badge("check", T["curves"] + 0.4, s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: blind (break4, fix4, cta)
    def draw_blind(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.35, 0.25
        self.room(c, t)
        k = e_back(prog(t, s("break4") - 0.05, s("break4") + 0.5))
        bz = smooth(prog(t, T["everything"] - 0.1, T["everything"] + 0.5))
        seen = smooth(prog(t, T["shows"] - 0.1, T["shows"] + 0.5))
        ent = e_out(prog(t, T["hide"] - 0.3, T["beside"] + 0.1))
        ox, oy = lerp(830, 695, ent), lerp(1330, 1050, ent)
        cx, cy, sc = 540, 780, 1.2
        c.save()
        self.pop(c, cx, cy, k)
        road_top(c, 240, 840, 560, 1252, 3, 1.0, t * 50)
        wa = smooth(prog(t, T["curved4"] - 0.1, T["curved4"] + 0.4))
        wedge(c, 646, 696, 46, 26, 520, GOLD, 0.9 * wa)
        wedge(c, 434, 696, 134, 26, 520, GOLD, 0.9 * wa)
        zone = [(632, 690), (646, 683), (817, 1153), (632, 1153)]
        if bz > 0:
            col = mix(RED, GRN, seen)
            c.save()
            c.clipPath(path_of(zone), doAntiAlias=True)
            c.drawRect(R(632, 683, 190, 480), P(col, 0.3 * bz))
            for yy in range(700, 1160, 34):
                c.drawLine(620, yy + 40, 830, yy - 120, P(col, 0.5 * bz, stroke=5))
            c.restore()
            c.drawPath(path_of(zone), P(col, 0.9 * bz, stroke=5))
        car_top(c, cx, cy, sc, CAR1, 1.0)
        mirror_td(c, 646, 696, 46, 1.0, 1.0, 70)
        mirror_td(c, 434, 696, 134, 1.0, 1.0, 70)
        if ent > 0:
            car_top(c, ox, oy, 0.7, CAR2, min(1.0, ent * 3))
            if seen > 0.05:
                c.drawRRect(rr(ox - 66, oy - 130, 132, 260, 36), P(GRN, 0.95 * seen, stroke=6))
        # the look over the shoulder
        la = smooth(prog(t, T["glance"] - 0.1, T["glance"] + 0.4))
        ps = smooth(prog(t, T["shoulder"] - 0.1, T["shoulder"] + 0.6))
        if la > 0:
            hx, hy = cx - 43, cy - 14
            if ps > 0.02:
                pts = [((1 - u) ** 2 * hx + 2 * u * (1 - u) * 690 + u * u * ox, (1 - u) ** 2 * hy + 2 * u * (1 - u) * 700 + u * u * (oy - 60))
                       for u in (i / 24.0 for i in range(25))]
                dp = P(GRN, 0.95 * la, stroke=6)
                dp.setPathEffect(skia.DashPathEffect.Make([16, 12], t * 40))
                c.drawPath(path_of(prefix_pts(pts, ps), close=False), dp)
            eye(c, hx, hy, 22, la, 0.5 * ps)
        c.restore()

    def ui_blind(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 340, "evencurve", s("break4") + 0.05, T["hide"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "hides", T["hide"] - 0.1, s("fix4") - 0.12, accent=WARN, size=42)
            self.label(720, 900, 880, 700, "lab_blind", T["everything"] - 0.1, s("fix4") - 0.12, RED, 30)
            self.red(T["hide"])
            self.badge("alert", T["hide"] + 0.2, s("fix4") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "glance", s("fix4") + 0.05, T["lanes"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "beforelane", T["lanes"] - 0.1, T["shows"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "shows", T["shows"] - 0.1, s("cta") - 0.12, accent=GOOD, size=38)
            self.label(695, 1130, 880, 1230, "lab_seen", T["shows"] + 0.1, s("cta") - 0.12, GRN, 30)
            self.badge("check", T["shows"] + 0.4, s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: done (reveal, closer)
    def draw_done(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.4, 0.3
        self.room(c, t)
        if ph == "reveal":
            k = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.5))
            wide = smooth(prog(t, T["more5"] - 0.1, T["more5"] + 0.7))
            sm = smooth(prog(t, T["smaller5"] - 0.1, T["smaller5"] + 0.6))
            cars = [(0, 110, lerp(0.95, 0.42, sm), CAR1, 1.0), (-190, 70, 0.3, CAR2, wide), (190, 55, 0.27, CAR3, wide)]
            c.save()
            self.pop(c, 540, 860, k)
            mirror_glass(c, 540, 860, 640, 440, cars, convex=True, t=t, wide=wide)
            c.restore()
            for sg in (-1, 1):
                arrow(c, 540 + sg * 350, 860, 540 + sg * 440, 860, CYAN, 0.95 * wide, 9, 24)
            da = smooth(prog(t, T["smaller5"] - 0.1, T["smaller5"] + 0.3))
            if da > 0:
                dp = P(GOLD, 0.95 * da, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([16, 12], t * 30))
                c.drawRRect(rr(540 - 98, 860 + 110 - 148, 196, 154, 32), dp)
            return
        k = e_back(prog(t, s("closer") - 0.05, s("closer") + 0.55))
        add_glow(c, 540, 850, 520, GOLD, 0.15)
        c.save()
        self.pop(c, 540, 850, k)
        c.drawRRect(rr(540 - 70, 850 + 196, 140, 150, 34), lin_paint(0, 1046, 0, 1196, ["#46557A", "#1A243F"]))
        c.drawRRect(rr(540 - 70, 850 + 196, 140, 150, 34), P("#FFFFFF", 0.5, stroke=3))
        mirror_glass(c, 540, 840, 640, 440, [(0, 110, 0.5, CAR1, 1.0), (-170, 70, 0.3, CAR2, 1.0), (180, 56, 0.27, CAR3, 1.0)],
                     convex=True, t=t, txt=smooth(prog(t, s("closer") + 0.3, s("closer") + 0.8)), wide=1.0)
        c.restore()

    def ui_done(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 340, "r1", s("reveal") + 0.05, T["smaller5"] - 0.1, accent=CYAN, size=42)
            self.chip(540, 340, "r2", T["smaller5"] - 0.1, T["farther"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "r3", T["farther"] - 0.1, s("stat") - 0.12, accent=WARN, size=34)
            self.label(540, 930, 540, 1150, "lab_looksfar", T["farther"] - 0.1, s("stat") - 0.12, GOLD, 30)
            self.badge("check", T["farther"] + 0.4, s("stat") - 0.15, x=950, y=560)
        else:
            self.chip(540, 420, "name", s("closer") + 0.2, self.duration + 1, accent=GOLD, size=56)

    # ------------------------------------------------------------------ set: law (stat)
    def draw_law(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 860), 0.3, 0.2
        vrect(c, 0, 0, W, H, ["#06122A", "#0B2A4D", "#0F3C66"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, 1262, P("#6EA8FF", 0.06, stroke=2))
        for gy in range(280, 1263, 135):
            c.drawLine(0, gy, W, gy, P("#6EA8FF", 0.06, stroke=2))
        xus, xeu = (750, 330) if self.rtl else (330, 750)
        k1 = e_back(prog(t, T["states"] - 0.1, T["states"] + 0.4))
        k2 = e_back(prog(t, T["europe"] - 0.1, T["europe"] + 0.4))
        k3 = e_back(prog(t, T["europe"] + 0.1, T["europe"] + 0.6))
        okf = smooth(prog(t, T["flat5"] - 0.1, T["flat5"] + 0.3))
        if k1 > 0:
            c.save()
            self.pop(c, xus, 840, k1)
            mirror_glass(c, xus, 840, 340, 190, [(0, 56, 0.5, CAR1, 1.0)], convex=False, t=t)
            if okf > 0:
                c.drawRRect(rr(xus - 170 - 30, 840 - 95 - 30, 340 + 60, 190 + 60, 70), P(GRN, 0.95 * okf, stroke=7))
            c.restore()
        if k2 > 0:
            c.save()
            self.pop(c, xus, 1118, k2)
            mirror_glass(c, xus, 1118, 340, 190, [(0, 56, 0.26, CAR1, 1.0)], convex=True, t=t, txt=1.0, wide=1.0)
            c.restore()
        if k3 > 0:
            c.save()
            self.pop(c, xeu, 980, k3)
            mirror_glass(c, xeu, 980, 340, 240, [(0, 70, 0.3, CAR1, 1.0)], convex=True, t=t, wide=1.0)
            dp = P(RED, 0.95, stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([14, 10], t * 30))
            c.drawRRect(rr(xeu - 150, 980 + 120 - 62, 300, 50, 14), dp)
            c.drawLine(xeu - 150, 980 + 120 - 12, xeu + 150, 980 + 120 - 62, P(RED, 0.95, stroke=6))
            c.restore()

    def ui_law(self, c, t, tw):
        T, s = self.T, self.tl.s
        bt = 1 - prog(t, s("closer") - 0.1, s("closer") + 0.3)
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("states", "europe"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        xus, xeu = (750, 330) if self.rtl else (330, 750)
        self.chip(540, 640, "uslaw", s("stat") + 0.05, T["europe"] - 0.1, accent=GOLD, size=30)
        self.chip(540, 640, "eulaw", T["europe"] - 0.1, s("closer") - 0.12, accent=GOOD, size=34)
        self.label(xus, 1218, xus, 1264, "lab_warn", T["warning"] - 0.1, s("closer") - 0.12, GOLD, 28)
        self.label(xeu, 1108, xeu, 1264, "lab_nowarn", T["warning"] - 0.1, s("closer") - 0.12, RED, 28)
        self.badge("check", T["required"] + 0.3, s("closer") - 0.2, x=540, y=820)

    # ------------------------------------------------------------------ set: park (tag)
    def draw_park(self, c, t):
        T, s = self.T, self.tl.s
        sl = e_io(prog(t, T["park"] - 0.35, T["park"] + 0.1))
        if sl < 1:
            c.save()
            c.translate(-W * sl, 0)
            self.park_a(c, t)
            c.restore()
        if sl > 0:
            c.save()
            c.translate(W * (1 - sl), 0)
            self.park_b(c, t)
            c.restore()

    def park_a(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.35, 0.25
        self.room(c, t)
        k = e_back(prog(t, s("tag") - 0.05, s("tag") + 0.5))
        c.save()
        self.pop(c, 540, 800, k)
        mirror_glass(c, 540, 800, 640, 420, [(0, 100, 0.5, CAR1, 1.0), (-170, 60, 0.3, CAR2, 1.0), (180, 50, 0.28, CAR3, 1.0)],
                     convex=True, t=t, txt=1.0, wide=1.0)
        c.restore()
        u = prog(t, T["warns"] + 0.1, T["day"] + 0.7)
        for i in range(7):
            x = 270 + i * 90
            on = smooth(clamp(u * 7 - i))
            c.drawCircle(x, 1120, 26, P("#FFFFFF", 0.35, stroke=4))
            if on > 0:
                add_glow(c, x, 1120, 46, GOLD, 0.6 * on)
                c.drawCircle(x, 1120, 26 * on, P(GOLD))
                c.drawPath(path_of([(x - 11, 1121), (x - 3, 1130), (x + 13, 1111)], close=False), P("#0B1020", on, stroke=6))

    def park_b(self, c, t):
        T, s = self.T, self.tl.s
        self.room(c, t)
        c.drawRect(R(130, 1160, 820, 96), lin_paint(0, 1160, 0, 1256, ["#6B7390", "#3B4260"]))
        for bx in range(130, 950, 82):
            c.drawLine(bx, 1160, bx, 1256, P("#2A3050", 0.8, stroke=3))
        c.drawLine(130, 1208, 950, 1208, P("#2A3050", 0.8, stroke=3))
        c.drawRect(R(130, 1160, 820, 96), P("#FFFFFF", 0.55, stroke=4))
        road_top(c, 340, 740, 540, 1160, 2, 1.0, 0)
        mv = e_io(prog(t, T["park"] - 0.2, T["beeping"] + 0.2))
        cy = lerp(700, 905, mv)
        car_top(c, 540, cy, 0.9, CAR1, 1.0, lights=1.0)
        bump_y = cy + 150 * 0.9 + 14
        near = smooth((cy - 700) / 205.0)
        if t >= T["park"]:
            rate = lerp(2.0, 6.0, near)
            for j in range(3):
                u = ((t - T["park"]) * rate + j / 3.0) % 1.0
                ar = 40 + 110 * u
                p = skia.Path()
                p.addArc(R(540 - ar, bump_y - ar, 2 * ar, 2 * ar), 55, 70)
                c.drawPath(p, P(ORG, 0.9 * (1 - u), stroke=9))
        segs = (GRN, GRN, "#FACC15", ORG, RED)
        lit = int(round(near * 4.0)) + 1 if t >= T["park"] else 0
        for i, col in enumerate(segs):
            yy = 1060 - i * 62
            c.drawRRect(rr(870, yy, 80, 48, 12), P(col, 0.95 if i < lit else 0.18))
            if i < lit:
                add_glow(c, 910, yy + 24, 60, col, 0.35)

    def ui_park(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "warnsyou", s("tag") + 0.05, T["park"] - 0.2, accent=GOLD, size=44)
        self.chip(540, 340, "stillpark", T["park"] - 0.2, self.duration + 1, accent=WARN, size=40)
        self.red(T["beeping"])
        self.badge("alert", T["beeping"] + 0.1, self.duration + 1, x=950, y=560)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.whoosh(0.8, True, 420), -8), (T["passenger"], sfx.pop(421), -6),
              (T["shrinks"], sfx.whoosh(0.5, False, 422), -8), (T["shrinks"] + 0.4, sfx.chime(), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.35, True, 423), -8), (T["flat1"], sfx.pop(424), -6),
               (T["why1"], sfx.pop(425), -4), (T["why1"] + 0.05, sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 426), -6), (T["slice"], sfx.pop(427), -6),
               (T["curved"], sfx.whoosh(0.7, True, 428), -8), (T["spoon"], sfx.pop(429), -6), (T["more"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 430), -6), (T["wider"], sfx.whoosh(0.6, True, 431), -8),
               (T["smaller"], sfx.pop(432), -6), (T["problem"], sfx.womp(), -6)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.35, False, 433), -8), (T["brain"], sfx.pop(434), -6),
               (T["small2"], sfx.pop(435), -6), (T["car"], sfx.thunk(436), -6), (T["close"], sfx.alarm(2), -12),
               (T["close"] + 0.5, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 437), -6), (T["flat3"], sfx.pop(438), -6),
               (T["both"], sfx.womp(), -8)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, True, 439), -6), (T["eyes"], sfx.pop(440), -6),
               (T["far4"], sfx.pop(441), -6), (T["curves"], sfx.whoosh(0.6, True, 442), -8), (T["curves"] + 0.5, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 443), -6), (T["everything"], sfx.pop(444), -6),
               (T["hide"], sfx.thunk(445), -6), (T["beside"], sfx.buzz(0.4), -10)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.35, False, 446), -8), (T["glance"], sfx.pop(447), -6),
               (T["shoulder"], sfx.whoosh(0.5, True, 448), -10), (T["shows"], sfx.pop(449), -6), (T["cannot"] + 0.3, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["more5"], sfx.whoosh(0.5, True, 95), -8),
               (T["smaller5"], sfx.pop(96), -6), (T["farther"], sfx.pop(97), -6), (T["farther"] + 0.5, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["states"], sfx.pop(103), -4),
               (T["europe"], sfx.pop(104), -4), (T["warning"], sfx.pop(105), -6), (T["required"] + 0.3, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(109), -2), (T["cong2"], sfx.sparkle(1.4, 18, 111), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 450), -6), (T["warns"], sfx.pop(451), -6),
               (T["park"] - 0.3, sfx.whoosh(0.4, True, 452), -8)]
        ev += [(T["park"] + 0.4 * i, sfx.beep(1700.0, 0.09), -8) for i in range(0, int(max(1, (T["beeping"] - T["park"]) / 0.4)) + 2)]
        ev += [(T["beeping"], sfx.thunk(453), -4)]
        return ev


NAME = "sidemirror"
EPISODE = SideMirror
