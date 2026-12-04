"""Episode 149 - how a dash cam never runs out of space (loop recording: it records in short clips and records over the
oldest one when the card is full; a motion / G sensor feels a hard stop and locks that clip so nothing records over it; a small
battery or a capacitor keeps it alive for the last clip when the car's power goes off; parking mode waits and records only
on a bump or movement; "about four hours" on a small card is the vendor's usual claim; in 2013 most videos of the meteor over
the Russian city of Chelyabinsk came from dash cams - the researched entry in higgsfield/ideas.md).  v2 look, look-3
finish.  A made-up cartoon dash cam and car, no brand, no faces, no real crash shown.

Sets: dash (hook: the view through the windshield, the cam records; cta; closer for the cover), card (break1: a small card and
its bar; fix1: six clips in a row, the newest writes over the oldest; reveal: the same row, one clip locked and skipped),
lock (break2: the row, a crash clip about to be written over; fix2: a car stops hard, the sensor locks the clip), power
(break3: the car's power goes off; fix3: a battery or a capacitor saves the last clip), park (break4: hours of an empty
street; fix4: the cam waits, wakes on a bump and on a person walking by; tag), meteor (stat).
"""
from v2_base import *  # noqa: F401,F403

RED = "#FF4D4F"
CYAN = "#7DD3FC"
GREEN = "#34D399"
GOLD = "#FBBF24"
BG = ["#0B1030", "#141C48", "#0B1030"]
SLOTS = [165 + 150 * i for i in range(6)]


# ---------------------------------------------------------------------------------------------- small things
def lock_icon(c, x, y, s=1.0, a=1.0, col=GREEN):
    if a <= 0.01:
        return
    sh = skia.Path()
    sh.addArc(R(x - 16 * s, y - 40 * s, 32 * s, 44 * s), 180, 180)
    c.drawPath(sh, P(col, a, stroke=7 * s))
    c.drawRRect(rr(x - 25 * s, y - 8 * s, 50 * s, 38 * s, 8 * s), P(col, a))
    c.drawCircle(x, y + 9 * s, 5 * s, P("#0B1220", a))


def cam_body(c, x, y, s=1.0, rec=1.0, a=1.0, on=1.0):
    """A dash cam from the front (made up, no brand): a stalk up to the glass, a body, a big lens, a red REC light."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.drawRRect(rr(-14, -170, 28, 110, 8), P("#5A6482"))
    box(c, -110, -62, 220, 124, mix("#1B2036", "#2B3556", on), r=26)
    c.drawRRect(rr(-110, -62, 220, 124, 26), P("#8FA2D8", 0.55, stroke=3))
    c.drawCircle(0, 0, 44, P("#05070F"))
    c.drawCircle(0, 0, 44, P("#8FA2D8", 0.9, stroke=5))
    c.drawCircle(0, 0, 28, rad_paint(-8, -8, 32, [mix("#243056", CYAN, on), mix("#0B1030", "#1E3A8A", on), "#05070F"], [0.0, 0.5, 1.0]))
    c.drawCircle(-9, -10, 6, P("#FFFFFF", 0.4 + 0.5 * on))
    c.drawCircle(-78, -36, 9, P(RED, 0.18 + 0.82 * rec * on))
    if rec * on > 0.3:
        add_glow(c, -78, -36, 34, RED, 0.75 * rec * on)
    c.drawRRect(rr(52, -40, 46, 12, 6), P("#8FA2D8", 0.5))
    c.drawRRect(rr(52, 28, 46, 12, 6), P("#8FA2D8", 0.5))
    if a < 1:
        c.restore()
    c.restore()


def tile(c, x, y, col=CYAN, a=1.0, locked=False, flash=0.0, red=0.0, glyph="play", w=128, h=92):
    """One clip: a small film tile with a play mark (or a car, or an empty street)."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), P("#0B1220", 0.92 * a))
    c.drawRRect(rr(x - w / 2 + 6, y - h / 2 + 6, w - 12, h - 12, 11),
                lin_paint(0, y - h / 2, 0, y + h / 2, [(col, 0.85 * a), (shade(col, -0.4), 0.85 * a)]))
    if glyph == "play":
        pl = skia.Path()
        pl.moveTo(x - 11, y - 17)
        pl.lineTo(x + 19, y)
        pl.lineTo(x - 11, y + 17)
        pl.close()
        c.drawPath(pl, P("#FFFFFF", 0.9 * a))
    elif glyph == "car":
        c.drawRRect(rr(x - 28, y - 4, 56, 18, 7), P("#FFFFFF", 0.95 * a))
        c.drawRRect(rr(x - 15, y - 17, 30, 15, 6), P("#FFFFFF", 0.95 * a))
        c.drawCircle(x - 16, y + 16, 6, P("#0B1220", a))
        c.drawCircle(x + 16, y + 16, 6, P("#0B1220", a))
    elif glyph == "street":
        c.drawRect(R(x - 46, y + 6, 92, 3), P("#FFFFFF", 0.55 * a))
        c.drawRect(R(x - 6, y - 12, 12, 18), P("#FFFFFF", 0.25 * a))
    if red > 0:
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), P(RED, 0.65 * red * a))
        c.drawLine(x - 22, y - 22, x + 22, y + 22, P("#FFFFFF", red * a, stroke=7))
        c.drawLine(x + 22, y - 22, x - 22, y + 22, P("#FFFFFF", red * a, stroke=7))
    if flash > 0:
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), P("#FFFFFF", 0.55 * flash * a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 16), P(GREEN if locked else "#FFFFFF", (0.95 if locked else 0.28) * a,
                                                       stroke=5 if locked else 2))
    if locked:
        lock_icon(c, x + w / 2 - 20, y - h / 2 + 2, 0.62, a)


def head_marker(c, x, y, a=1.0, t=0.0):
    """A red marker over the clip that is being recorded."""
    if a <= 0.01:
        return
    bob = 5 * math.sin(t * 9)
    tri = skia.Path()
    tri.moveTo(x - 17, y - 22 + bob)
    tri.lineTo(x + 17, y - 22 + bob)
    tri.lineTo(x, y + bob)
    tri.close()
    c.drawPath(tri, P(RED, a))
    add_glow(c, x, y - 12 + bob, 34, RED, 0.6 * a)


def clip_row(c, t, events, y=830, locked=(), crash=None, glyph="play", a=1.0):
    """Six clips in a row.  events = [(time, slot)]: a clip is empty until its first write; a later write on the same slot is
    a write over the oldest (a red flash, then a fresh clip).  The red marker sits on the clip that was written last."""
    last, over = {}, {}
    for tj, sl in sorted(events):
        if tj <= t:
            over[sl] = sl in last
            last[sl] = tj
    cur = max(((tj, sl) for tj, sl in events if tj <= t), default=None)
    for i in range(6):
        x = SLOTS[i]
        if i not in last:
            c.drawRRect(rr(x - 64, y - 46, 128, 92, 16), P("#FFFFFF", 0.2 * a, stroke=2))
            continue
        age = t - last[i]
        col = mix(CYAN, "#3B4A78", clamp(age / 4.0)) if crash != i else mix("#FB7185", "#7F3A52", clamp(age / 4.0))
        tile(c, x, y, col, a, locked=i in locked, flash=clamp(1 - age / 0.35),
             red=clamp(1 - age / 0.32) if over.get(i) else 0.0, glyph="car" if crash == i else glyph)
    if cur:
        head_marker(c, SLOTS[cur[1]], y - 58, a * clamp(1 - (t - cur[0]) / 1.6 + 0.35), t)


def sd_card(c, x, y, s=1.0, fill=0.0, full=0.0, a=1.0):
    """A small memory card with a fill bar."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-90, -120)
    p.lineTo(50, -120)
    p.lineTo(90, -80)
    p.lineTo(90, 120)
    p.lineTo(-90, 120)
    p.close()
    c.drawPath(p, P("#000000", 0.3 * a, blur=14))
    c.drawPath(p, lin_paint(0, -120, 0, 120, [("#3B4A8F", a), ("#1E2A5C", a)]))
    c.drawPath(p, P("#8FA2D8", 0.85 * a, stroke=4))
    for k in range(5):
        c.drawRect(R(-70 + k * 26, -106, 16, 42), P("#F5C242", 0.95 * a))
    c.drawRRect(rr(-66, 6, 132, 96, 10), P("#0B1220", 0.7 * a))
    text(c, "SD", 0, 52, 40, "#E2E8F0", "Poppins-Black", a=a)
    c.drawRRect(rr(-54, 68, 108, 18, 9), P("#FFFFFF", 0.16 * a))
    if fill > 0.01:
        c.drawRRect(rr(-54, 68, 108 * clamp(fill), 18, 9), P(mix(CYAN, RED, full), a))
    c.restore()


def car_side(c, x, y, s=1.0, col="#FB7185", dive=0.0, a=1.0):
    """A small cartoon car from the side, nose to the right, wheels on y; dive 0..1 tips the nose down."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.rotate(dive * 4.0)
    body = skia.Path()
    body.moveTo(-172, -40)
    body.lineTo(-172, -80)
    body.quadTo(-168, -98, -122, -102)
    body.lineTo(-88, -152)
    body.quadTo(-74, -168, -44, -168)
    body.lineTo(52, -168)
    body.quadTo(80, -168, 100, -144)
    body.lineTo(124, -106)
    body.quadTo(178, -100, 180, -68)
    body.lineTo(180, -40)
    body.close()
    c.drawPath(body, lin_paint(0, -170, 0, -34, [shade(col, 0.25), col, shade(col, -0.25)]))
    win = skia.Path()
    win.moveTo(-76, -110)
    win.lineTo(-48, -152)
    win.lineTo(46, -152)
    win.lineTo(92, -110)
    win.close()
    c.drawPath(win, P("#BFE3FF", 0.88))
    c.drawLine(-12, -150, -12, -110, P(shade(col, -0.3), 1, stroke=5))
    for wx in (-104, 112):
        c.drawCircle(wx, -28, 38, P("#11151F"))
        c.drawCircle(wx, -28, 17, P("#8B96B2"))
    c.drawCircle(170, -74, 10, P("#FFF3C4"))
    add_glow(c, 170, -74, 40, "#FFF3C4", 0.5)
    if a < 1:
        c.restore()
    c.restore()


def road_view(c, t, speed=1.0, y0=470, y1=1250, horizon=770):
    """The road from the driver's seat at dusk: a glowing horizon, the road in perspective, dashes coming at you."""
    vrect(c, 0, y0, W, horizon - y0, ["#241F5E", "#8B3F72", "#F0A27A"], [0.0, 0.7, 1.0])
    add_glow(c, 540, horizon, 420, "#FFC38A", 0.35)
    vrect(c, 0, horizon, W, y1 - horizon, ["#1B1C3A", "#0B0D1E"])
    road = skia.Path()
    road.moveTo(498, horizon)
    road.lineTo(582, horizon)
    road.lineTo(1160, y1)
    road.lineTo(-80, y1)
    road.close()
    c.drawPath(road, lin_paint(0, horizon, 0, y1, ["#3A3F5C", "#232740"]))
    for i in range(9):
        u = ((i / 9.0) + t * 0.45 * speed) % 1.0
        v = u ** 2.3
        yy = horizon + (y1 - horizon) * v
        c.drawRect(R(540 - (3 + 14 * v), yy, 6 + 28 * v, 8 + 110 * v), P("#FFFFFF", 0.85 * (0.25 + 0.75 * v)))
    for sd in (-1, 1):
        c.drawLine(540 + sd * 44, horizon, 540 + sd * 640, y1, P("#FFFFFF", 0.35, stroke=5))


def battery(c, x, y, s=1.0, charge=1.0, a=1.0):
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-60, -34, 112, 68, 12), P("#0B1220", 0.9 * a))
    c.drawRRect(rr(-60, -34, 112, 68, 12), P("#E2E8F0", 0.9 * a, stroke=5))
    c.drawRRect(rr(52, -14, 12, 28, 4), P("#E2E8F0", 0.9 * a))
    for k in range(3):
        if charge > (k + 0.2) / 3:
            c.drawRRect(rr(-50 + k * 34, -24, 28, 48, 6), P(GREEN, a))
    c.restore()


def capacitor(c, x, y, s=1.0, charge=1.0, a=1.0):
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-30, -44, 60, 88, 14), lin_paint(-30, 0, 30, 0, [("#1E3A8A", a), ("#3B82F6", a), ("#1E3A8A", a)]))
    c.drawRect(R(-30, -44, 60, 14), P("#E2E8F0", 0.9 * a))
    c.drawLine(-14, -56, -14, -86, P("#CBD5E1", a, stroke=6))
    c.drawLine(14, -56, 14, -86, P("#CBD5E1", a, stroke=6))
    c.drawRRect(rr(-8, -20, 16, 56, 6), P(GOLD, (0.25 + 0.75 * charge) * a))
    c.restore()


def clock(c, x, y, r, hours, a=1.0):
    """A round clock whose hands go round fast (hours counts the hours that have gone by)."""
    if a <= 0.01:
        return
    c.drawCircle(x, y, r, P("#0B1220", 0.85 * a))
    c.drawCircle(x, y, r, P("#E2E8F0", 0.9 * a, stroke=5))
    for k in range(12):
        an = math.radians(k * 30 - 90)
        c.drawLine(x + math.cos(an) * r * 0.82, y + math.sin(an) * r * 0.82, x + math.cos(an) * r * 0.94, y + math.sin(an) * r * 0.94,
                   P("#E2E8F0", 0.8 * a, stroke=3))
    for turns, ln, wd in ((hours, 0.55, 6), (hours * 12, 0.8, 4)):
        an = math.radians(turns * 30 - 90)
        c.drawLine(x, y, x + math.cos(an) * r * ln, y + math.sin(an) * r * ln, P(GOLD, a, stroke=wd))
    c.drawCircle(x, y, 7, P(GOLD, a))


class DashCam(EpisodeV2):
    BUILD_NO = 149
    LOOK = 3
    FIRST_SET = "dash"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "DASH CAM", "ar_sa": "كاميرا السيارة"}
    EMPH = {"en": ["RECORDS", "SPACE", "FOUR", "CLIPS", "OVER", "OLDEST", "ERASES", "CRASH", "SENSOR", "LOCKS", "POWER",
                   "BATTERY", "CAPACITOR", "PARKED", "WAITS", "BUMP", "MOVEMENT", "FOLLOW", "CONGRATS", "YOURSELF",
                   "METEOR", "2013", "FOURTH", "NEVER"],
            "ar_sa": ["تسجل", "مساحتها", "أربع", "مقاطع", "فوق", "أقدم", "تمسح", "حادث", "حساس", "يقفل", "الكهرباء", "بطارية",
                      "مكثف", "الواقفة", "ينتظر", "ضربة", "حركة", "تابعنا", "مبروك", "بنفسك", "نيزك", "الرابعة", "تمتلي"]}
    KEYS = {"ar_sa": {
        ("hook", "RECORDS"): "تسجل", ("hook", "SPACE"): "مساحتها",
        ("break1", "CARD"): "الكرت", ("break1", "FOUR"): "أربع", ("break1", "HOW"): "كيف",
        ("fix1", "CLIPS"): "مقاطع", ("fix1", "FULL"): "يمتلي", ("fix1", "OVER"): "فوق", ("fix1", "OLDEST"): "أقدم",
        ("break2", "ERASES"): "تمسح", ("break2", "CRASH"): "حادث",
        ("fix2", "SENSOR"): "حساس", ("fix2", "STOP"): "وقفت", ("fix2", "LOCKS"): "يقفل", ("fix2", "OVER"): "فوقه",
        ("break3", "POWER"): "الكهرباء", ("break3", "PARK"): "توقف", ("break3", "SAVE"): "تحفظ",
        ("fix3", "BATTERY"): "بطارية", ("fix3", "CAPACITOR"): "مكثف", ("fix3", "ENERGY"): "طاقة",
        ("break4", "PARKED"): "الواقفة", ("break4", "EMPTY"): "فاضي", ("break4", "WHY"): "ليش",
        ("fix4", "WAITS"): "ينتظر", ("fix4", "BUMP"): "ضربة", ("fix4", "MOVEMENT"): "حركة",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SHAMPOO"): "شامبو",
        ("reveal", "FILLS"): "تمتلي", ("reveal", "OVER"): "فوق", ("reveal", "LOCKS"): "يقفل",
        ("stat", "2013"): "ألفين", ("stat", "METEOR"): "نيزك", ("stat", "CAMS"): "الكاميرات",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "YES"): "وأكيد", ("tag", "SAW"): "صورتك", ("tag", "FOURTH"): "الرابعة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: shampoo"),
                   "stat": [("2013", "THE YEAR"), ("1", "METEOR"), ("MOST", "VIDEOS: DASH CAMS")],
                   "L": {"name": "DASH CAM", "rec": "RECORDS THE WHOLE DRIVE", "never": "NEVER RUNS OUT OF SPACE",
                         "card": "A SMALL CARD", "hours": "HOURS", "how": "HOW DOES IT KEEP GOING?", "full": "FULL",
                         "clips": "SHORT CLIPS", "overold": "RECORDS OVER THE OLDEST", "oldest": "OLDEST",
                         "cardfull": "THE CARD IS FULL", "erases": "IT ERASES WITHOUT ASKING",
                         "crash": "WHAT KEEPS IT FROM ERASING A CRASH?", "crashclip": "THE CRASH CLIP",
                         "sensor": "A MOTION SENSOR FEELS THE STOP", "locked": "THE CLIP IS LOCKED",
                         "nothing": "NOTHING RECORDS OVER IT", "poweroff": "POWER GOES OFF",
                         "save": "HOW DOES IT SAVE THE LAST CLIP?", "last": "LAST CLIP", "battery": "A SMALL BATTERY",
                         "cap": "OR A CAPACITOR", "energy": "JUST ENOUGH TO SAVE IT", "saved": "SAVED",
                         "parked": "PARKED FOR HOURS", "empty": "AN EMPTY STREET", "why": "WHY RECORD ALL OF THAT?",
                         "waits": "PARKING MODE WAITS", "bump": "A BUMP: RECORD", "move": "MOVEMENT: RECORD",
                         "recap": "IT RECORDS OVER OLD CLIPS", "lockimp": "A SENSOR LOCKS THE ONE THAT MATTERS",
                         "tag": "IT SAW YOU PARK: 4TH TRY", "sleep": "WAITING", "rec": "RECORDS THE WHOLE DRIVE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: شامبو"),
                      "stat": [("2013", "السنة"), ("1", "نيزك"), ("CAM", "أغلب الفيديوهات")],
                      "L": {"name": "كاميرا السيارة", "rec": "تسجل كل الرحلة", "never": "ما تخلص مساحتها",
                            "card": "كرت صغير", "hours": "ساعات", "how": "كيف تكمل التسجيل؟", "full": "ممتلي",
                            "clips": "مقاطع قصيرة", "overold": "تسجل فوق الأقدم", "oldest": "الأقدم",
                            "cardfull": "الكرت ممتلي", "erases": "تمسح من غير ما تسأل",
                            "crash": "وش يمنعها تمسح حادث؟", "crashclip": "مقطع الحادث",
                            "sensor": "حساس الحركة يحس بالوقفة", "locked": "المقطع مقفول",
                            "nothing": "ما أحد يسجل فوقه", "poweroff": "الكهرباء تنقطع",
                            "save": "كيف تحفظ آخر مقطع؟", "last": "آخر مقطع", "battery": "بطارية صغيرة",
                            "cap": "أو مكثف", "energy": "يكفي عشان تحفظ", "saved": "انحفظ",
                            "parked": "واقفة ساعات", "empty": "شارع فاضي", "why": "ليش تسجل كل هذا؟",
                            "waits": "وضع الوقوف ينتظر", "bump": "ضربة: تسجل", "move": "حركة: تسجل",
                            "recap": "تسجل فوق القديم", "lockimp": "والحساس يقفل المهم",
                            "tag": "صورتك وانت تركن: المرة الرابعة", "sleep": "ينتظر"}}}
    CAMS = {"hook": ((540, 960, 1.0), (540, 952, 1.04)), "cta": ((540, 960, 1.0), (540, 955, 1.02)),
            "closer": ((540, 960, 1.0), (540, 950, 1.05)), "break1": ((540, 960, 1.0), (540, 954, 1.03)),
            "fix1": ((540, 960, 1.0), (540, 955, 1.02)), "reveal": ((540, 960, 1.0), (540, 955, 1.03)),
            "break2": ((540, 960, 1.0), (540, 955, 1.02)), "fix2": ((540, 960, 1.0), (540, 955, 1.02)),
            "break3": ((540, 960, 1.0), (540, 954, 1.03)), "fix3": ((540, 960, 1.0), (540, 955, 1.02)),
            "break4": ((540, 960, 1.0), (540, 955, 1.02)), "fix4": ((540, 960, 1.0), (540, 955, 1.02)),
            "stat": ((540, 960, 1.0), (540, 955, 1.03)), "tag": ((540, 960, 1.0), (540, 952, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "records": ("hook", "RECORDS", 0.15), "space": ("hook", "SPACE", 0.9),
            "card": ("break1", "CARD", 0.2), "four": ("break1", "FOUR", 0.45), "how1": ("break1", "HOW", 0.8),
            "clips": ("fix1", "CLIPS", 0.2), "full": ("fix1", "FULL", 0.55), "over1": ("fix1", "OVER", 0.75),
            "oldest": ("fix1", "OLDEST", 0.9),
            "erases": ("break2", "ERASES", 0.2), "crash": ("break2", "CRASH", 0.9),
            "sensor": ("fix2", "SENSOR", 0.15), "stop": ("fix2", "STOP", 0.4), "locks": ("fix2", "LOCKS", 0.6),
            "over2": ("fix2", "OVER", 0.9),
            "power": ("break3", "POWER", 0.15), "park": ("break3", "PARK", 0.5), "save": ("break3", "SAVE", 0.85),
            "battery": ("fix3", "BATTERY", 0.3), "cap": ("fix3", "CAPACITOR", 0.55), "energy": ("fix3", "ENERGY", 0.8),
            "parked": ("break4", "PARKED", 0.2), "empty": ("break4", "EMPTY", 0.55), "why4": ("break4", "WHY", 0.85),
            "waits": ("fix4", "WAITS", 0.15), "bump": ("fix4", "BUMP", 0.6), "move": ("fix4", "MOVEMENT", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "shampoo": ("cta", "SHAMPOO", 0.85),
            "fills": ("reveal", "FILLS", 0.2), "over5": ("reveal", "OVER", 0.5), "locks5": ("reveal", "LOCKS", 0.85),
            "s1": ("stat", "2013", 0.1), "s2": ("stat", "METEOR", 0.5), "s3": ("stat", "CAMS", 0.92),
            "cong2": ("closer", "CONGRATS", 0.16),
            "yes": ("tag", "YES", 0.1), "saw": ("tag", "SAW", 0.4), "fourth": ("tag", "FOURTH", 0.9)})
        T["how1"] = max(T["how1"], s("break1") + 0.8)
        T["full"] = max(T["full"], T["clips"] + 1.4)
        T["over1"] = max(T["over1"], T["full"] + 0.5)
        T["oldest1"] = max(T["oldest"], T["over1"] + 0.6)
        T["crash1"] = max(T["crash"], s("break2") + 2.4)
        T["stop"] = max(T["stop"], s("fix2") + 0.9)
        T["locks1"] = max(T["locks"], T["stop"] + 0.7)
        T["over2"] = max(T["over2"], T["locks1"] + 0.6)
        T["fix2end"] = min(max(T["over2"] + 0.2, T["locks1"] + 1.2), s("break3") - 0.5)
        T["save1"] = max(T["save"], s("break3") + 1.2)
        T["cap"] = max(T["cap"], T["battery"] + 0.5)
        T["energy1"] = max(T["energy"], T["cap"] + 0.7)
        T["why4"] = max(T["why4"], s("break4") + 1.0)
        T["bump"] = max(T["bump"], s("fix4") + 1.2)
        T["move1"] = max(T["move"], T["bump"] + 1.2)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        sp = clamp((T["full"] - T["clips"] - 0.2) / 5.5, 0.18, 0.45)
        self.ev1 = [(T["clips"] + sp * i, i) for i in range(6)] + [(T["over1"] + 0.7 * j, j % 6) for j in range(10)]
        sp2 = clamp((T["crash1"] - s("break2") - 0.3) / 3.0, 0.3, 0.7)
        self.ev2 = [(s("break2") - 5.0 + 0.4 * i, i) for i in range(6)] + [(T["crash1"] - sp2 * (3 - j), j) for j in range(4)]
        self.ev3 = [(s("fix2") - 6.0 + 0.4 * i, i) for i in range(3)] + [(T["stop"] - 0.4, 3)] + \
                   [(T["over2"] + 0.7 * j, sl) for j, sl in enumerate([4, 5, 0, 1, 2, 4, 5, 0])]
        self.ev5 = [(s("reveal") - 6.0 + 0.4 * i, i) for i in range(6)] + \
                   [(T["fills"] + 0.55 * j, sl) for j, sl in enumerate([0, 1, 2, 4, 5, 0, 1, 2, 4, 5, 0, 1, 2])]
        self.ev4 = [(s("break4") + 0.3 + 0.4 * j, j % 6) for j in range(14)]
        self.ev6 = [(T["bump"], 0), (T["move1"], 1)]
        self.cut(s("break1") - 0.12, "card", 1)
        self.cut(s("break2") - 0.12, "lock", -1)
        self.cut(s("break3") - 0.12, "power", 1)
        self.cut(s("break4") - 0.12, "park", -1)
        self.cut(s("cta") - 0.12, "dash", 1)
        self.cut(s("reveal") - 0.12, "card", -1)
        self.cut(s("stat") - 0.12, "meteor", 1)
        self.cut(s("closer") - 0.12, "dash", -1)
        self.cut(s("tag") - 0.2, "park", 1)
        self.spans = [(T["how1"], T["oldest1"]), (T["crash1"], T["fix2end"]), (T["save1"], T["energy1"]),
                      (T["why4"], T["move1"])]
        self.shakes = [(T["how1"] - 0.1, 0.3, 5), (T["over1"], 0.25, 4), (T["stop"], 0.4, 7), (T["locks1"], 0.3, 5),
                       (T["park"], 0.3, 5), (T["energy1"], 0.3, 5), (T["bump"], 0.4, 7), (T["s2"], 0.3, 5),
                       (s("closer") + 0.2, 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1B2036", "#070B1F"])

    def cam_for(self, ph, t):
        c0, c1 = self.CAMS[ph]
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    def bg(self, c, t, stars=0.6):
        vrect(c, 0, 0, W, 1260, BG, [0.0, 0.5, 1.0])
        v2.stars(c, W, H, t, stars, dx=-t * 6)

    def foot(self, c, col="#05070F"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", col]))

    def say(self, c, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        s_ = self.L.get(key, key)
        if self.rtl:
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    # ------------------------------------------------------------------ set: dash (hook, cta, closer)
    def draw_dash(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        road_view(c, t, 0.5 if ph == "closer" else 1.0)
        c.drawRect(R(-100, 380, W + 200, 100), P("#0B0D1E", 0.96))
        c.drawRect(R(-100, 478, W + 200, 4), P("#FFFFFF", 0.14))
        rec = 1.0 if int(t * 1.6) % 2 == 0 else 0.35
        cam_body(c, 540, 700 if ph == "closer" else 650, 1.75 if ph == "closer" else 1.35, rec=rec)
        if ph == "hook":
            sec = max(0.0, t - s("hook")) * 6800.0
            hh, mm, ss = int(sec // 3600), int(sec % 3600 // 60), int(sec % 60)
            v2.glass(c, 330, 1090, 420, 88, r=26)
            c.drawCircle(382, 1134, 11, P(RED, 0.5 + 0.5 * rec))
            text(c, f"{hh}:{mm:02d}:{ss:02d}", 580, 1160, 54, "#F8FAFC", "Poppins-Black")
        c.restore()
        self.foot(c)

    def ui_dash(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "rec", T["records"] - 0.2, T["space"] - 0.2, accent=RED, size=50)
            self.chip(540, 330, "never", T["space"] - 0.2, s("break1") - 0.1, accent=GOOD, size=50)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: card (break1, fix1, reveal)
    def loop_arrow(self, c, y, a=1.0):
        path = skia.Path()
        path.moveTo(915, y + 56)
        path.quadTo(540, y + 210, 175, y + 62)
        c.drawPath(path, P("#94A3B8", 0.75 * a, stroke=6))
        ah = skia.Path()
        ah.moveTo(165, y + 52)
        ah.lineTo(196, y + 64)
        ah.lineTo(178, y + 90)
        ah.close()
        c.drawPath(ah, P("#94A3B8", 0.9 * a))

    def draw_card(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break1", "fix1", "reveal"):
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break1":
            sd_card(c, 540, 640, 1.55, fill=prog(t, T["card"], T["four"] + 0.8), full=prog(t, T["how1"] - 0.3, T["how1"]))
            p = e_back(prog(t, T["four"] - 0.1, T["four"] + 0.3))
            if p > 0.01:
                text(c, "4", 540, 1040, 240 * p, GOLD, "Poppins-Black", a=clamp(p), stroke_color="#0B0B0B", stroke_w=10)
                self.say(c, "hours", 540, 1130, 48, "#E2E8F0", a=clamp(p))
        elif ph == "fix1":
            sd_card(c, 540, 580, 0.8, fill=prog(t, T["clips"], T["full"]), full=prog(t, T["full"], T["full"] + 0.4))
            clip_row(c, t, self.ev1, 830)
            self.loop_arrow(c, 830, prog(t, T["full"] - 0.2, T["full"] + 0.3))
        else:
            clip_row(c, t, self.ev5, 830, locked=(3,), crash=3)
            self.loop_arrow(c, 830)
            k = bump(t, T["locks5"] - 0.1, T["locks5"] + 0.8)
            add_glow(c, SLOTS[3], 830, 150, GREEN, 0.7 * k)
        c.restore()
        self.foot(c)

    def ui_card(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 330, "card", T["card"] - 0.2, T["how1"] - 0.3, accent="#8FA2D8", size=52)
            self.chip(540, 330, "how", T["how1"] - 0.3, s("fix1") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["how1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how1"], 1.0)
        elif ph == "fix1":
            self.chip(540, 330, "clips", T["clips"] - 0.2, T["full"] - 0.2, accent=CYAN, size=52)
            self.chip(540, 330, "cardfull", T["full"] - 0.2, T["over1"] - 0.1, accent=GOLD, size=50)
            self.chip(540, 330, "overold", T["over1"] - 0.1, s("break2") - 0.12, accent=GOOD, size=46)
            self.label(165, 786, 215, 700, "oldest", T["oldest"] - 0.5, s("break2") - 0.2, accent=RED, size=32)
            self.badge("check", T["oldest1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "recap", s("reveal") + 0.1, T["locks5"] - 0.3, accent=CYAN, size=46)
            self.chip(540, 330, "lockimp", T["locks5"] - 0.3, s("stat") - 0.1, accent=GOOD, size=42)

    # ------------------------------------------------------------------ set: lock (break2, fix2)
    def draw_lock(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        vrect(c, -100, 800, W + 200, 120, ["#2B2F4A", "#1B1E33"])
        if ph == "break2":
            cx_, dive, speed = 540, 0.0, 1.0
        else:
            cx_ = 540 - 760 * (1 - e_out(prog(t, s("fix2") - 0.1, T["stop"])))
            dive = e_back(prog(t, T["stop"], T["stop"] + 0.22)) * (1 - prog(t, T["stop"] + 0.6, T["stop"] + 1.4))
            speed = 1 - prog(t, T["stop"] - 0.6, T["stop"] + 0.2)
        for k in range(10):
            x = (k * 130 - t * 260 * speed) % (W + 260) - 130
            c.drawRect(R(x, 858, 70, 8), P("#FFFFFF", 0.5))
        if ph == "fix2" and t > T["stop"]:                                   # skid marks
            c.drawRect(R(cx_ - 330, 796, 200, 8), P("#0B0D1E", 0.75 * prog(t, T["stop"], T["stop"] + 0.3)))
        car_side(c, cx_, 800, 0.95, dive=dive)
        if ph == "fix2":
            q = bump(t, T["stop"], T["stop"] + 0.9)
            text(c, "!", cx_ + 40, 540 - 10 * math.sin(t * 20) * q, 200 * q, WARN, "Poppins-Black", a=clamp(q * 2),
                 stroke_color="#0B0B0B", stroke_w=10)
            bx, by, bw, bh = 700, 470, 300, 150
            k = prog(t, T["sensor"] - 0.2, T["sensor"] + 0.3)
            v2.glass(c, bx, by, bw, bh, r=22, a=k)
            path = skia.Path()
            for i in range(41):
                tt = t - 1.8 * (1 - i / 40.0)
                yy = by + bh / 2 + math.sin(tt * 50) * bh * (0.04 + 0.4 * bump(tt, T["stop"], T["stop"] + 0.6))
                path.lineTo(bx + 20 + (bw - 40) * i / 40.0, yy) if i else path.moveTo(bx + 20, yy)
            c.drawPath(path, P(CYAN, k, stroke=5))
        crash = 3 if (ph == "fix2" or t < T["crash1"]) else None
        if ph == "break2":
            clip_row(c, t, self.ev2, 1060, crash=crash)
        else:
            clip_row(c, t, self.ev3, 1060, locked=(3,) if t >= T["locks1"] else (), crash=3)
            lk = prog(t, T["locks1"] - 0.5, T["locks1"])
            if 0 < lk < 1:                                                   # the lock flies down to the clip
                lock_icon(c, lerp(cx_ + 80, SLOTS[3] + 44, e_in(lk)), lerp(560, 1030, e_in(lk)), lerp(1.7, 0.62, e_in(lk)))
        c.restore()
        self.foot(c)

    def ui_lock(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 330, "erases", T["erases"] - 0.2, T["crash"] - 0.3, accent=WARN, size=48)
            self.chip(540, 330, "crash", T["crash"] - 0.3, s("fix2") - 0.1, accent=WARN, size=40)
            self.badge("alert", T["crash1"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["crash1"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "sensor", T["sensor"] - 0.1, T["locks"] - 0.3, accent=CYAN, size=44)
            self.chip(540, 330, "locked", T["locks"] - 0.3, T["over2"] - 0.1, accent=GOOD, size=50)
            self.chip(540, 330, "nothing", T["over2"] - 0.1, s("break3") - 0.12, accent=GOOD, size=46)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: power (break3, fix3)
    def draw_power(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 660), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break3":
            off = e_io(prog(t, T["park"] - 0.1, T["park"] + 0.3))
            on = 1 - 0.85 * off
            fill = 0.8 * prog(t, s("break3"), T["park"])
            flow = 0.0
        else:
            off = 1.0
            flow = prog(t, T["battery"] - 0.1, T["battery"] + 0.3)
            on = 0.15 + 0.85 * e_io(prog(t, T["battery"], T["battery"] + 0.6))
            fill = 0.8 + 0.2 * e_io(prog(t, T["energy"] - 0.2, T["energy"] + 1.0))
        cam_body(c, 580, 650, 1.5, rec=1.0 if (on > 0.5 and int(t * 1.6) % 2 == 0) else 0.3, on=on)
        c.drawCircle(160, 650, 66, P("#0B1220", 0.9))                      # the car's power
        c.drawCircle(160, 650, 66, P(mix("#475569", GOLD, 1 - off), 0.95, stroke=6))
        bolt = skia.Path()
        for i, (bx, by) in enumerate(((172, 604), (140, 656), (160, 656), (146, 700), (184, 640), (162, 640))):
            bolt.moveTo(bx, by) if i == 0 else bolt.lineTo(bx, by)
        bolt.close()
        c.drawPath(bolt, P(mix("#475569", GOLD, 1 - off), 1))
        if off < 0.5:
            c.drawLine(226, 650, 415, 650, P(GOLD, 0.9, stroke=8))
            for k in range(4):
                u = (t * 1.4 + k * 0.25) % 1.0
                c.drawCircle(226 + 189 * u, 650, 7, P("#FFFFFF", 0.9))
        else:
            c.drawLine(226, 650, 300, 650, P("#475569", 0.9, stroke=8))
            c.drawLine(340, 650, 415, 650, P("#475569", 0.9, stroke=8))
            sp = bump(t, T["park"], T["park"] + 0.6) if ph == "break3" else 0.0
            add_glow(c, 320, 650, 80, "#FFE9B8", 0.9 * sp)
        bx0, by0, bw_, bh_ = 160, 900, 760, 44                             # the last clip is being written
        c.drawRRect(rr(bx0, by0, bw_, bh_, 22), P("#FFFFFF", 0.14))
        c.drawRRect(rr(bx0, by0, bw_ * fill, bh_, 22), P(GOOD if fill > 0.99 else CYAN, 0.95))
        if fill < 0.99:
            d = P("#FFFFFF", 0.4, stroke=3)
            d.setPathEffect(skia.DashPathEffect.Make([10, 10], 0))
            c.drawRRect(rr(bx0, by0, bw_, bh_, 22), d)
        self.say(c, "last", bx0, by0 - 18, 30, "#CBD5E1", "left")
        if ph == "break3":
            q = prog(t, T["save1"] - 0.2, T["save1"] + 0.2)
            text(c, "?", 860, 560 - 12 * math.sin(t * 4), 160, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=12)
        else:
            ba = prog(t, T["battery"] - 0.2, T["battery"] + 0.3)
            ca = prog(t, T["cap"] - 0.2, T["cap"] + 0.3)
            battery(c, 320, 1090, 1.3, 1.0, ba)
            capacitor(c, 760, 1100, 1.3, 1.0, ca)
            for (sx, a_) in ((320, ba), (760, ca)):
                for k in range(3):
                    u = (t * 0.9 + k / 3.0) % 1.0
                    c.drawCircle(lerp(sx, 580, u), lerp(1040, 730, u), 8, P(GOLD, 0.9 * flow * a_ * (1 - u)))
        c.restore()
        self.foot(c)

    def ui_power(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "poweroff", T["power"] - 0.2, T["save"] - 0.3, accent=WARN, size=50)
            self.chip(540, 330, "save", T["save"] - 0.3, s("fix3") - 0.1, accent=WARN, size=44)
            self.badge("alert", T["save1"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["save1"], 1.0)
        elif ph == "fix3":
            self.chip(540, 330, "battery", T["battery"] - 0.3, T["cap"] - 0.2, accent=GOOD, size=50)
            self.chip(540, 330, "cap", T["cap"] - 0.2, T["energy"] - 0.2, accent=CYAN, size=50)
            self.chip(540, 330, "energy", T["energy"] - 0.2, s("break4") - 0.12, accent=GOOD, size=46)
            self.badge("check", T["energy1"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: park (break4, fix4, tag)
    def draw_park(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4", "tag"):
            ph = "tag"
        self.post.light, self.post.rays, self.post.dust = (540, 600), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#070B1F", "#141C52", "#2A2A6A"], [0.0, 0.6, 1.0])
        v2.stars(c, W, H, t, 0.9, dx=-t * 5)
        v2.moon(c, 880, 480, 46)
        self.view(c, self.cam_for(ph, t))
        skyline_night(c, -100, W + 100, 960, seed=4, hmin=110, hmax=300, t=t)
        vrect(c, -100, 960, W + 200, 330, ["#1B1E36", "#0B0D1E"])
        for k in range(8):
            c.drawRect(R(k * 150 - 60, 1018, 80, 7), P("#FFFFFF", 0.4))
        bump_k = bump(t, T["bump"], T["bump"] + 0.5) if ph == "fix4" else 0.0
        cx_ = 260 + 7 * math.sin(t * 60) * bump_k
        tilt = 1.3 if ph == "tag" else 0.0
        awake = 1.0
        if ph == "fix4":
            awake = 0.12 + 0.88 * e_io(prog(t, T["bump"] - 0.05, T["bump"] + 0.3))
        car_side(c, cx_, 960, 0.9, dive=-tilt)
        rec = 1.0 if int(t * 1.6) % 2 == 0 else 0.4
        cam_body(c, cx_ + 78, 842, 0.34, rec=rec if awake > 0.5 else 0.0, on=awake)
        cone_a = 0.22 if awake > 0.5 else 0.05
        v2.light_cone(c, cx_ + 130, 850, 2, 640, 20, "#FF8A8A" if awake > 0.5 and ph == "fix4" else "#BFE3FF", cone_a)
        if ph == "break4":
            hours = (t - s("break4")) * 2.6
            clock(c, 840, 640, 70, hours, a=prog(t, T["parked"] - 0.3, T["parked"] + 0.2))
            clip_row(c, t, self.ev4, 1130, glyph="street")
            q = prog(t, T["why4"] - 0.2, T["why4"] + 0.2)
            text(c, "?", 560, 660 - 12 * math.sin(t * 4), 170, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=12)
        elif ph == "fix4":
            hours = (t - s("fix4")) * 2.6
            clock(c, 840, 640, 70, hours)
            clip_row(c, t, self.ev6, 1130)
            if t < T["bump"]:                                                # asleep: little Zs float up
                for k in range(3):
                    u = (t * 0.7 + k / 3.0) % 1.0
                    text(c, "Z", cx_ + 120 + 30 * k, 800 - 120 * u, 40 + 22 * k, "#BFE3FF", "Poppins-Black", a=(1 - u) * 0.9)
            if bump_k > 0.01:                                                # the bump
                add_glow(c, cx_ - 150, 900, 130 * bump_k + 40, "#FFE9B8", 0.9)
                for k in range(8):
                    an = k * math.pi / 4 + 0.3
                    c.drawLine(cx_ - 150 + math.cos(an) * 30, 900 + math.sin(an) * 30, cx_ - 150 + math.cos(an) * (60 + 50 * bump_k),
                               900 + math.sin(an) * (60 + 50 * bump_k), P("#FFFFFF", bump_k, stroke=6))
            wx = 1120 - 250 * (t - (T["move1"] - 1.4))
            if -80 < wx < 1160:
                person(c, wx, 985, 150, "#FBBF24", t, pose="walk", face=-1, hat="beanie")
                mk = prog(t, T["move1"] - 0.5, T["move1"] - 0.2)
                if mk > 0:
                    for (qx, qy, dx_, dy_) in ((-48, -180, 1, 1), (48, -180, -1, 1), (-48, 10, 1, -1), (48, 10, -1, -1)):
                        c.drawLine(wx + qx, 985 + qy, wx + qx + 26 * dx_, 985 + qy, P(GREEN, mk, stroke=6))
                        c.drawLine(wx + qx, 985 + qy, wx + qx, 985 + qy + 26 * dy_, P(GREEN, mk, stroke=6))
        else:
            for i, tt in enumerate((T["yes"], T["saw"], T["fourth"] - 0.4, T["fourth"])):
                k = e_back(prog(t, tt, tt + 0.25))
                if k <= 0.01:
                    continue
                if i < 3:
                    c.drawLine(520 + 46 * i, 560 - 60 * k, 520 + 46 * i, 560 + 60 * k, P(GOLD, 1, stroke=12))
                else:
                    c.drawLine(500, 590 - 40 * k, 650, 530 + 40 * k, P(GOLD, 1, stroke=12))
        c.restore()
        self.foot(c, "#05070F")

    def ui_park(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "parked", T["parked"] - 0.2, T["empty"] - 0.2, accent="#94A3B8", size=50)
            self.chip(540, 330, "empty", T["empty"] - 0.2, T["why4"] - 0.3, accent="#94A3B8", size=50)
            self.chip(540, 330, "why", T["why4"] - 0.3, s("fix4") - 0.1, accent=WARN, size=46)
            self.badge("alert", T["why4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["why4"], 1.0)
        elif ph == "fix4":
            self.chip(540, 330, "waits", T["waits"] - 0.1, T["bump"] - 0.3, accent=CYAN, size=50)
            self.chip(540, 330, "bump", T["bump"] - 0.3, T["move"] - 0.3, accent=GOLD, size=50)
            self.chip(540, 330, "move", T["move"] - 0.3, self.tl.e("fix4") + 0.5, accent=GOOD, size=50)
            self.badge("check", T["move1"] + 0.4, s("cta") - 0.15, x=950, y=520)
        else:
            self.chip(540, 330, "tag", T["yes"] - 0.2, self.duration + 1, accent=HILITE, size=44)

    # ------------------------------------------------------------------ set: meteor (stat)
    def draw_meteor(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#050918", "#141C52", "#3B2F78"], [0.0, 0.6, 1.0])
        v2.stars(c, W, H, t, 0.95, dx=-t * 4)
        self.view(c, self.cam_for("stat", t))
        u = e_io(prog(t, s("stat") + 0.2, e("stat") + 0.4))
        hx, hy = lerp(980, 150, u), lerp(640, 1000, u)
        ang = math.atan2(1000 - 640, 150 - 980)
        tx, ty = hx - math.cos(ang) * 420, hy - math.sin(ang) * 420
        tail = P("#FFFFFF", 1.0, stroke=18)
        tail.setShader(skia.GradientShader.MakeLinear([skia.Point(tx, ty), skia.Point(hx, hy)],
                                                      [C("#FFB86B", 0.0), C("#FFE9B8", 0.95)]))
        c.drawLine(tx, ty, hx, hy, tail)
        add_glow(c, hx, hy, 170, "#FFE9B8", 0.95)
        c.drawCircle(hx, hy, 20, P("#FFFFFF"))
        add_glow(c, 540, 900, 700, "#FFD9A0", 0.10 * bump(t, s("stat") + 1.5, e("stat") + 0.6))
        skyline_night(c, -100, W + 100, 1250, seed=6, hmin=60, hmax=210, t=t)
        for i in range(5):                                                  # the windshield views: a REC light in each
            k = e_back(prog(t, T["s3"] - 0.2 + 0.12 * i, T["s3"] + 0.25 + 0.12 * i))
            if k <= 0.01:
                continue
            x_ = 150 + 195 * i
            c.save()
            c.translate(x_, 1110)
            c.scale(k, k)
            c.drawRRect(rr(-80, -48, 160, 96, 16), P("#0B1220", 0.92))
            c.drawRRect(rr(-80, -48, 160, 96, 16), P("#8FA2D8", 0.7, stroke=3))
            c.drawLine(-50, -26, 40, 22, P("#FFE9B8", 0.9, stroke=5))
            c.drawCircle(60, -30, 8, P(RED, 0.5 + 0.5 * (1.0 if int(t * 1.6 + i * 0.4) % 2 == 0 else 0.2)))
            c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 90.0), -22), (T["records"], sfx.beep(1500.0, 0.08), -9), (T["space"], sfx.ding(), -9)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["four"], sfx.pop(25), -5), (T["how1"], sfx.womp(), -10),
               (T["how1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(tj, sfx.click(30 + i), -9) for i, (tj, _) in enumerate(self.ev1[:12])]
        ev += [(T["over1"], sfx.pop(44), -5), (T["oldest1"], sfx.ding(), -8), (T["oldest1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 45), -6), (T["crash1"], sfx.womp(), -10),
               (T["crash1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["stop"], sfx.thud(0.4, 46), -4), (T["stop"] + 0.05, sfx.snap(47), -8), (T["locks1"], sfx.lock_click(48), -4),
               (T["locks1"] + 0.1, sfx.pop(49), -6), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["park"], sfx.power_down(1.0, 51), -8),
               (T["park"] + 0.05, sfx.sizzle(0.4, 52), -12), (T["save1"], sfx.womp(), -10),
               (T["save1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["battery"], sfx.pop(53), -5), (T["cap"], sfx.pop(54), -5), (T["energy1"], sfx.ding(), -8),
               (T["energy1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 55), -6), (T["why4"], sfx.womp(), -10),
               (T["why4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["bump"], sfx.thud(0.3, 56), -4), (T["bump"] + 0.05, sfx.beep(1700.0, 0.09), -8),
               (T["move1"], sfx.beep(1500.0, 0.08), -9), (T["move1"] + 0.4, sfx.ding(), -8), (T["move1"] + 0.6, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["locks5"], sfx.lock_click(95), -5)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s2"], sfx.whoosh(1.1, True, 97), -10), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4),
               (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["yes"], sfx.beep(1500.0, 0.08), -9),
               (T["fourth"], sfx.womp(), -8)]
        return ev


NAME = "dashcam"
EPISODE = DashCam
