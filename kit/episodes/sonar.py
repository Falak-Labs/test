"""Episode 167 - sonar (in 1914 a ship sent a sound through the water at a tall iceberg and a little more than a second later the echo
came back; a steel tube sent the sound and listened for the echo; the ship halves the wait (the sound went there and back) and
multiplies by the speed of sound to get the distance; the same ping aimed down measures the sea floor; the tests heard ice from half a
mile to about two miles away - the researched entry in kit/series/LINEUP.md).  v2 look, look-3 finish.  Made-up people, no brands.

Sets: sea (hook: a ship, fog and a hidden iceberg, the ship hears it; break1: the ship sails into fog and the ice appears only when it
is close; cta: a ping and a stiletto heel; closer: ping out, echo back), tube (fix1: a steel tube in the hull sends sound and hears the
echo), echo (break2: would ice answer; fix2: 1914, a stopwatch runs while the ping goes there and back; reveal: the same trip, the wait
tells the distance), calc (break3: a sound is not a number; fix3: wait / 2 x speed of sound = distance), deep (break4: how deep; fix4: the
ping aimed down, then more ships), range (stat: ice heard from half a mile to two miles), tag (the iceberg repeats a word).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark
from spamfilter import tdraw, twidth  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
PANEL = (50, 560, 980, 640)
WY = 860             # the water line in the side view


# ---------------------------------------------------------------------------------------------- icons
def ship(c, x, y, s=1.0, a=1.0, face=1, bob=0.0, glow=0.0):
    """A steamship seen from the side, (x, y) = on the water line in the middle; about 400 wide and 190 tall at s = 1; bow to the right."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y + bob)
    c.scale(s * face, s)
    hull = skia.Path()
    hull.moveTo(-190, -44)
    hull.lineTo(210, -44)
    hull.cubicTo(200, 0, 164, 34, 122, 46)
    hull.lineTo(-150, 46)
    hull.cubicTo(-176, 32, -188, 0, -190, -44)
    hull.close()
    c.drawPath(hull, lin_paint(0, -44, 0, 46, ["#5B7DB1", "#2F4A78", "#1E3254"], None, a))
    c.save()
    c.clipPath(hull, doAntiAlias=True)
    c.drawRect(R(-200, -44, 420, 14), P("#F1F5F9", 0.95 * a))
    c.drawRect(R(-200, 0, 420, 60), P("#0A2540", 0.5 * a))
    c.restore()
    c.drawPath(hull, P("#0B1030", 0.5 * a, stroke=3))
    for i in range(7):
        c.drawCircle(-130 + i * 46, -18, 5, P("#FDE68A", 0.9 * a))
    c.drawRRect(rr(-96, -96, 170, 54, 8), P("#CBD5E1", a))
    for i in range(5):
        c.drawRect(R(-82 + i * 32, -84, 18, 16), P("#7DD3FC", 0.9 * a))
    c.drawRRect(rr(-40, -128, 84, 34, 6), P("#E2E8F0", a))
    c.drawRect(R(-26, -120, 56, 14), P("#7DD3FC", 0.9 * a))
    c.drawRRect(rr(-118, -150, 38, 62, 6), P("#F59E0B", a))
    c.drawRect(R(-118, -150, 38, 12), P("#0F172A", a))
    c.drawLine(120, -44, 120, -150, P("#94A3B8", a, stroke=5))
    c.drawCircle(120, -152, 6, P("#FEF3C7", a))
    if glow > 0.01:
        add_glow(c, 210, -10, 80 * glow, CYAN, 0.7 * a * glow)
    c.restore()


def iceberg(c, x, y, s=1.0, a=1.0, vis=1.0):
    """An iceberg, (x, y) = on the water line in the middle; the tip is about 230 tall, the body about 260 deep. vis fades it (fog)."""
    if a * vis <= 0.01 or s <= 0.01:
        return
    al = a * vis
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.Path()
    body.moveTo(-150, 0)
    body.lineTo(-195, 80)
    body.lineTo(-150, 160)
    body.lineTo(-60, 245)
    body.lineTo(50, 262)
    body.lineTo(140, 200)
    body.lineTo(196, 100)
    body.lineTo(150, 0)
    body.close()
    c.drawPath(body, lin_paint(0, 0, 0, 262, [("#9BD7F5", 0.5 * al), ("#3E8DC4", 0.28 * al)]))
    c.drawPath(body, P("#BAE6FD", 0.35 * al, stroke=3))
    tip = [(-150, 0), (-100, -70), (-52, -118), (-24, -96), (6, -232), (48, -150), (84, -176), (126, -66), (150, 0)]
    poly(c, tip, "#EAF6FF", al)
    poly(c, [(6, -232), (48, -150), (84, -176), (126, -66), (150, 0), (40, 0)], "#BFD9EE", 0.9 * al)
    poly(c, [(-24, -96), (6, -232), (10, -100), (-10, 0), (-150, 0), (-100, -70), (-52, -118)], "#FFFFFF", 0.35 * al)
    poly(c, tip, "#7DA2C9", 0.7 * al, stroke=3)
    c.restore()


def fog(c, t, a=1.0, x0=200, x1=950, y0=700, y1=920):
    if a <= 0.01:
        return
    for i, (fx, fy, fr) in enumerate(((0.05, 0.55, 150), (0.25, 0.3, 190), (0.45, 0.6, 200), (0.65, 0.25, 190), (0.85, 0.55, 170), (0.55, 0.9, 170))):
        cx = lerp(x0, x1, fx) + 34 * math.sin(t * 0.5 + i * 1.7)
        cy = lerp(y0, y1, fy) + 10 * math.sin(t * 0.7 + i)
        c.drawCircle(cx, cy, fr, rad_paint(cx, cy, fr, [("#E2E8F0", 0.62 * a), ("#E2E8F0", 0.0)], [0.0, 1.0]))


def arcs(c, x, y, r, a=1.0, col=CYAN, d=1, span=64, w=7, down=False):
    """A ring segment of a sound wave: facing right (d = 1), left (d = -1) or down."""
    if a <= 0.01 or r <= 2:
        return
    st = (90 - span / 2) if down else ((-span / 2) if d > 0 else (180 - span / 2))
    for dr, k in ((0, 1.0), (-26, 0.55), (-52, 0.28)):
        if r + dr > 4:
            c.drawArc(R(x - (r + dr), y - (r + dr), 2 * (r + dr), 2 * (r + dr)), st, span, False, P(col, a * k, stroke=w))


def stopwatch(c, x, y, r, u, a=1.0, k=1.0, col=GOLD):
    """A stopwatch; u = how far the hand has gone (turns, 0..1)."""
    if a <= 0.01 or k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawRRect(rr(-13, -r - 26, 26, 18, 5), P("#94A3B8", a))
    c.drawCircle(0, 8, r, P("#000000", 0.3 * a, blur=10))
    c.drawCircle(0, 0, r, P("#F1F5F9", a))
    c.drawCircle(0, 0, r, P("#475569", a, stroke=9))
    for i in range(12):
        an = math.radians(i * 30 - 90)
        c.drawLine(math.cos(an) * r * 0.8, math.sin(an) * r * 0.8, math.cos(an) * r * 0.92, math.sin(an) * r * 0.92, P("#1E293B", a, stroke=4))
    if u > 0.005:
        c.drawArc(R(-r * 0.62, -r * 0.62, r * 1.24, r * 1.24), -90, clamp(u) * 360, False, P(col, 0.85 * a, stroke=14))
    an = math.radians(u * 360 - 90)
    c.drawLine(0, 0, math.cos(an) * r * 0.76, math.sin(an) * r * 0.76, P("#EF4444", a, stroke=6))
    c.drawCircle(0, 0, 8, P("#1E293B", a))
    c.restore()


def phones(c, x, y, s=1.0, a=1.0, glow=0.0):
    """Headphones: the ship listens."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        add_glow(c, 0, 10, 100 * glow, GOLD, 0.6 * a * glow)
    c.drawArc(R(-46, -56, 92, 100), 180, 180, False, P("#E2E8F0", a, stroke=10))
    c.drawRRect(rr(-60, -12, 26, 46, 10), P("#334155", a))
    c.drawRRect(rr(34, -12, 26, 46, 10), P("#334155", a))
    c.drawRRect(rr(-60, -12, 26, 46, 10), P("#E2E8F0", 0.8 * a, stroke=3))
    c.drawRRect(rr(34, -12, 26, 46, 10), P("#E2E8F0", 0.8 * a, stroke=3))
    c.restore()


def heel_icon(c, x, y, s=1.0, a=1.0):
    """A stiletto shoe seen from the side (the next build), (x, y) = under the middle of the sole."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-100, -14)
    pth.cubicTo(-110, -70, -100, -130, -80, -150)
    pth.lineTo(-52, -146)
    pth.cubicTo(-40, -100, 10, -62, 80, -52)
    pth.cubicTo(112, -50, 118, -34, 100, -28)
    pth.lineTo(10, -24)
    pth.lineTo(-90, -4)
    pth.close()
    c.drawPath(pth, lin_paint(0, -150, 0, 0, ["#FB7185", "#BE123C"], None, a))
    c.drawPath(pth, P("#0B1030", 0.5 * a, stroke=3))
    poly(c, [(-92, -14), (-64, -18), (-76, 2), (-90, 2)], "#E2E8F0", a)
    c.restore()


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=6, head=18):
    ang = math.atan2(y1 - y0, x1 - x0)
    c.drawLine(x0, y0, x1 - math.cos(ang) * head * 0.6, y1 - math.sin(ang) * head * 0.6, P(col, a, stroke=w))
    poly(c, [(x1, y1), (x1 - math.cos(ang - 0.45) * head, y1 - math.sin(ang - 0.45) * head),
             (x1 - math.cos(ang + 0.45) * head, y1 - math.sin(ang + 0.45) * head)], col, a)


def pingfx(c, t, t0, sx, sy, ex, v=620.0, a=1.0, col_out=CYAN, col_back=GOLD, back=True):
    """A ping from (sx, sy) to a target at x = ex and the echo back: arcs facing right, then arcs facing left (back=False: no echo)."""
    d = abs(ex - sx)
    sgn = 1 if ex > sx else -1
    r = v * (t - t0)
    if 0 < r < d + 40:
        arcs(c, sx, sy, r, a * (1 - clamp((r - d) / 40.0)) * clamp(r / 30.0), col_out, sgn)
    t1 = t0 + d / v
    r2 = v * (t - t1)
    if back and 0 < r2 < d + 40:
        arcs(c, ex, sy, r2, a * (1 - clamp((r2 - d) / 40.0)) * clamp(r2 / 30.0), col_back, -sgn)
    return t1


# ---------------------------------------------------------------------------------------------- the episode
class Sonar(Mix, EpisodeV2):
    BUILD_NO = 167
    LOOK = 3
    FIRST_SET = "sea"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (540, 540))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "SONAR", "ar_sa": "سونار"}
    EMPH = {"en": ["ICEBERG", "HEAR", "SEE", "FOG", "CLOSE", "TUBE", "SOUND", "BACK", "ECHO", "1914", "SECOND", "NUMBER", "HALVES", "WAIT",
                   "MULTIPLIES", "SPEED", "DEEP", "PING", "FLOOR", "FOLLOW", "CONGRATS", "YOURSELF", "REPEATED", "STILETTO"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["جبل", "تسمع", "تشوفه", "الضباب", "قريب", "أسطوانة", "صوت", "يرجع", "صدى", "الصدى",
                                                    "ثانية", "رقم", "تقسم", "الوقت", "تضربه", "سرعة", "عمق", "قاع", "تابعنا", "مبروك",
                                                    "بنفسك", "كرر", "الكعب"]]}
    KEYS = {"ar_sa": {
        ("hook", "SHIP"): "السفينة", ("hook", "HEAR"): "تسمع", ("hook", "ICEBERG"): "جبل", ("hook", "SEE"): "تشوفه",
        ("break1", "FOG"): "الضباب", ("break1", "ICE"): "الجليد", ("break1", "CLOSE"): "قريب", ("break1", "FIND"): "تلقاه",
        ("break1", "FIRST"): "قبل",
        ("fix1", "INVENTOR"): "مخترع", ("fix1", "TUBE"): "أسطوانة", ("fix1", "SENDS"): "ترسل", ("fix1", "SOUND"): "صوت",
        ("fix1", "HEARS"): "تسمعه", ("fix1", "BACK"): "يرجع",
        ("break2", "ICE"): "الجليد", ("break2", "ECHO"): "صدى", ("break2", "NOBODY"): "أحد", ("break2", "TRIED"): "جرّبت",
        ("fix2", "1914"): "سنة", ("fix2", "SHIP"): "سفينة", ("fix2", "SENT"): "أرسلت", ("fix2", "ICEBERG"): "جبل",
        ("fix2", "SECOND"): "ثانية", ("fix2", "ECHO"): "الصدى", ("fix2", "BACK"): "رجع",
        ("break3", "ECHO"): "الصدى", ("break3", "SOUND"): "صوت", ("break3", "NUMBER"): "رقم", ("break3", "FAR"): "يبعد",
        ("fix3", "THERE"): "راح", ("fix3", "BACK"): "ورجع", ("fix3", "HALVES"): "تقسم", ("fix3", "WAIT"): "الوقت",
        ("fix3", "MULTIPLIES"): "تضربه", ("fix3", "SPEED"): "سرعة",
        ("break4", "SHIPS"): "السفينة", ("break4", "DEEP"): "عمق", ("break4", "WATER"): "الماء",
        ("fix4", "PING"): "الصوت", ("fix4", "DOWN"): "لتحت", ("fix4", "FLOOR"): "قاع", ("fix4", "STILL"): "لسا", ("fix4", "TODAY"): "اليوم",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "STILETTO"): "الكعب",
        ("reveal", "SHIP"): "السفينة", ("reveal", "SENDS"): "ترسل", ("reveal", "ICE"): "الجليد", ("reveal", "WAIT"): "الوقت",
        ("reveal", "FAR"): "يبعد",
        ("stat", "SECOND"): "ميل", ("stat", "MILES"): "ميلين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ICEBERG"): "جبل", ("tag", "REPEATED"): "كرر", ("tag", "EVERYTHING"): "كل", ("tag", "SAID"): "قلتها"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a stiletto heel"),
                   "stat": [("1+ s", "FOR THE FIRST ECHO"), ("0.5-2 mi", "WHERE TESTS HEARD ICE")],
                   "L": {"name": "SONAR", "spot": "HEAR AN ICEBERG YOU CANNOT SEE",
                         "fogc": "FOG HIDES ICE UNTIL IT IS CLOSE", "findc": "HOW CAN A SHIP FIND IT FIRST?",
                         "tubec": "A STEEL TUBE SENDS SOUND", "hearc": "AND HEARS IT COME BACK",
                         "echoc": "WOULD ICE SEND AN ECHO BACK?", "nobc": "NOBODY KNEW UNTIL A SHIP TRIED",
                         "soundc": "A SHIP SENDS A SOUND AT AN ICEBERG", "backc": "THE ECHO COMES BACK",
                         "numc": "A SHIP NEEDS A NUMBER", "farc": "HOW FAR AWAY IS THE ICE?",
                         "therec": "THERE AND BACK: HALVE THE WAIT", "multc": "THEN MULTIPLY BY THE SPEED OF SOUND",
                         "deepc": "HOW DEEP IS THE WATER?", "pingc": "THE SAME PING, AIMED DOWN", "floorc": "MEASURES THE SEA FLOOR",
                         "rv1": "A SHIP SENDS OUT A SOUND", "rv2": "THE ICE SENDS IT BACK", "rv3": "THE WAIT TELLS HOW FAR",
                         "tag1": "THE ICEBERG REPEATED", "tag2": "EVERYTHING YOU SAID",
                         "sound": "SOUND", "number": "NUMBER", "wait": "WAIT", "speedk": "SPEED OF SOUND", "distk": "DISTANCE",
                         "depth": "DEPTH", "u_s": "s", "u_mi": "mi", "hello": "HELLO!", "half": "HALF A MILE", "two": "TWO MILES",
                         "ice": "ICE", "tgo": "THERE", "tback": "BACK"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الكعب الرفيع"),
                      "stat": [("0.5-2", "ميل: من وين جاء الصدى")],
                      "L": {"name": "سونار", "spot": "تسمع جبل جليد ما تشوفه",
                            "fogc": "الضباب يخبّي الجليد لحد ما يصير قريب", "findc": "كيف تلقاه السفينة قبل؟",
                            "tubec": "أسطوانة حديد ترسل صوت", "hearc": "وتسمعه لما يرجع",
                            "echoc": "هل الجليد يرجّع صدى؟", "nobc": "ما أحد يعرف لحد ما سفينة جرّبت",
                            "soundc": "سفينة ترسل صوت على جبل جليد", "backc": "والصدى يرجع",
                            "numc": "السفينة تحتاج رقم", "farc": "كم يبعد الجليد؟",
                            "therec": "راح ورجع: نقسم الوقت على اثنين", "multc": "ونضربه في سرعة الصوت",
                            "deepc": "كم عمق الماء؟", "pingc": "نفس الصوت، لتحت", "floorc": "يقيس قاع البحر",
                            "rv1": "السفينة ترسل صوت", "rv2": "والجليد يرجّعه", "rv3": "والوقت يقول كم يبعد",
                            "tag1": "جبل الجليد كرّر", "tag2": "كل كلمة قلتها",
                            "sound": "صوت", "number": "رقم", "wait": "الوقت", "speedk": "سرعة الصوت", "distk": "المسافة",
                            "depth": "العمق", "u_s": "ثانية", "u_mi": "ميل", "hello": "مرحبا!", "half": "نص ميل", "two": "ميلين",
                            "ice": "جليد", "tgo": "رايح", "tback": "راجع"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "ship": ("hook", "SHIP", 0.1), "hear": ("hook", "HEAR", 0.4), "iceberg": ("hook", "ICEBERG", 0.62), "see": ("hook", "SEE", 0.9),
            "fog": ("break1", "FOG", 0.1), "ice1": ("break1", "ICE", 0.25), "close": ("break1", "CLOSE", 0.45), "find": ("break1", "FIND", 0.75),
            "first": ("break1", "FIRST", 0.92),
            "inventor": ("fix1", "INVENTOR", 0.15), "tube": ("fix1", "TUBE", 0.35), "sends": ("fix1", "SENDS", 0.5), "sound": ("fix1", "SOUND", 0.6),
            "hears": ("fix1", "HEARS", 0.78), "back": ("fix1", "BACK", 0.94),
            "ice2": ("break2", "ICE", 0.15), "echo": ("break2", "ECHO", 0.35), "nobody": ("break2", "NOBODY", 0.6), "tried": ("break2", "TRIED", 0.9),
            "y1914": ("fix2", "1914", 0.1), "ship2": ("fix2", "SHIP", 0.25), "sent": ("fix2", "SENT", 0.35), "iceberg2": ("fix2", "ICEBERG", 0.5),
            "second": ("fix2", "SECOND", 0.7), "echo2": ("fix2", "ECHO", 0.86), "back2": ("fix2", "BACK", 0.95),
            "echo3": ("break3", "ECHO", 0.12), "sound3": ("break3", "SOUND", 0.3), "number": ("break3", "NUMBER", 0.55), "far": ("break3", "FAR", 0.85),
            "there": ("fix3", "THERE", 0.15), "back3": ("fix3", "BACK", 0.3), "halves": ("fix3", "HALVES", 0.5), "wait": ("fix3", "WAIT", 0.6),
            "mult": ("fix3", "MULTIPLIES", 0.75), "speed": ("fix3", "SPEED", 0.9),
            "ships": ("break4", "SHIPS", 0.2), "deep": ("break4", "DEEP", 0.6), "water": ("break4", "WATER", 0.9),
            "ping": ("fix4", "PING", 0.2), "down": ("fix4", "DOWN", 0.4), "floor": ("fix4", "FLOOR", 0.6), "still": ("fix4", "STILL", 0.8),
            "today": ("fix4", "TODAY", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "heel": ("cta", "STILETTO", 0.9),
            "ship5": ("reveal", "SHIP", 0.1), "sends5": ("reveal", "SENDS", 0.25), "ice5": ("reveal", "ICE", 0.5), "wait5": ("reveal", "WAIT", 0.75),
            "far5": ("reveal", "FAR", 0.9),
            "n1": ("stat", "SECOND", 0.35), "n2": ("stat", "MILES", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "iceberg6": ("tag", "ICEBERG", 0.25), "repeated": ("tag", "REPEATED", 0.45), "everything": ("tag", "EVERYTHING", 0.7),
            "said": ("tag", "SAID", 0.9)})
        chain(T, ["inventor", "tube", "sends", "hears"], 0.5)
        chain(T, ["there", "back3", "halves", "wait", "mult", "speed"], 0.45)
        T["fix1end"] = min(T["back"] + 1.0, s("break2") - 0.5)
        T["fix2end"] = min(T["back2"] + 1.0, s("break3") - 0.5)
        T["fix3end"] = min(T["speed"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["today"] + 1.0, e("fix4") - 0.2)
        T["s1"] = max(T["n1"], s("stat") + 1.0)
        T["s2"] = max(T["n2"], T["s1"] + 1.8)
        if self.rtl:                                                       # one Arabic card: the range
            T["s1"] = max(T["n1"], s("stat") + 0.9)
        for lab, ph, d in (("break1", "sea", 1), ("fix1", "tube", -1), ("break2", "echo", 1), ("break3", "calc", -1), ("break4", "deep", 1),
                           ("cta", "sea", -1), ("reveal", "echo", 1), ("stat", "range", -1), ("closer", "sea", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["first"], T["fix1end"]), (T["tried"], T["fix2end"]), (T["far"], T["fix3end"]), (T["water"], T["fix4end"])]
        self.shakes = [(T["first"] - 0.1, 0.3, 5), (T["back"], 0.3, 4), (T["tried"] - 0.1, 0.3, 5), (T["back2"], 0.3, 4),
                       (T["far"] - 0.1, 0.3, 5), (T["speed"], 0.3, 4), (T["water"] - 0.1, 0.3, 5), (T["today"], 0.3, 4),
                       (T["far5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["said"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ shared pieces
    def _sea_back(self, c, t, wy=WY, moon=True):
        """The glass panel with a dusk sky above the water line and the sea below it."""
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        vrect(c, 50, 560, 980, wy - 560, ["#0B1030", "#2B2466", "#74406F"], [0.0, 0.7, 1.0])
        if moon:
            v2.moon(c, 880, 650, 44)
        vrect(c, 50, wy, 980, 1200 - wy, ["#0F4468", "#0A2540", "#040C1C"], [0.0, 0.45, 1.0])
        pth = skia.Path()
        pth.moveTo(50, wy)
        for xx in range(50, 1031, 20):
            pth.lineTo(xx, wy + 4 * math.sin(xx * 0.02 + t * 1.6))
        c.drawPath(pth, P("#9BC4F5", 0.55, stroke=4))
        c.restore()

    def _tile(self, c, cx, cy, w, h, col, a=1.0):
        c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 22), P("#0F172A", 0.92 * a))
        c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 22), P(col, 0.95 * a, stroke=4))

    # ------------------------------------------------------------------ set: sea (hook, break1, cta, closer)
    def draw_sea(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._sea_back(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        bob = 5 * math.sin(t * 1.5)
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.35))
            sx = 250
            per = 2.6
            t0 = T["hear"] - 0.1
            nping = int(max(0.0, (t - t0) / per))
            tp = t0 + per * nping
            iv = 0.22
            if t >= t0:
                t1 = pingfx(c, t, tp, sx + 200 * 0.8, WY - 14, 700, v=560.0)
                hit = clamp(1 - abs(t - t1) / 0.5)
                iv = 0.22 + 0.5 * hit
            iceberg(c, 800, WY, 1.0, vis=iv)
            fog(c, t, 0.95 * (1 - 0.0))
            ship(c, sx, WY, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            kh = e_back(prog(t, T["hear"] - 0.1, T["hear"] + 0.35))
            phones(c, sx - 10, 690, 0.8 * kh, a=clamp(kh * 1.5), glow=0.5 + 0.5 * math.sin(t * 6) if kh > 0.5 else 0.0)
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4))
            u = prog(t, s("break1") + 0.2, T["close"] + 0.6)
            sx = lerp(190, 470, e_io(u))
            vis = prog(t, T["close"] - 0.3, T["close"] + 0.5)
            iceberg(c, 800, WY, 1.0, vis=vis)
            fa = 0.95 - 0.7 * vis
            fog(c, t, fa)
            ship(c, sx, WY, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            if vis > 0.5:
                kk = e_back(prog(t, T["close"] + 0.1, T["close"] + 0.5))
                alert_tri(c, 800, 590 + 60 * 0, clamp(kk), 1.0)
            self.q(c, t, T["find"], 640, 740, 150)
        elif ph == "cta":
            sx = 300
            iceberg(c, 830, WY, 0.9, vis=1.0)
            ship(c, sx, WY, 0.8, bob=bob)
            per = 2.4
            tp = s("cta") + per * int(max(0.0, (t - s("cta")) / per))
            pingfx(c, t, tp, sx + 160, WY - 14, 700, v=560.0)
            kh = e_back(prog(t, T["heel"] - 0.15, T["heel"] + 0.4))
            if kh > 0.01:
                add_glow(c, 560, 700, 150 * kh, GOLD, 0.35)
                heel_icon(c, 560, 770, 1.1 * kh, a=clamp(kh * 1.5))
        else:                                                              # closer: ping out, echo back
            iceberg(c, 800, WY, 1.0, vis=1.0)
            ship(c, 250, WY, 0.8, bob=bob)
            per = 2.4
            tp = s("closer") + per * int(max(0.0, (t - s("closer")) / per)) - 0.8
            pingfx(c, t, tp, 450, WY - 14, 700, v=560.0)
            pingfx(c, t, tp + 0.0 + 1.2, 450, WY - 14, 700, v=560.0, a=0.6)
            for dx, dy, ss_, ph_ in ((-420, -150, 1.0, 0.0), (400, -160, 0.8, 1.7), (-380, 150, 0.7, 3.1), (430, 140, 0.9, 2.2)):
                star4(c, 540 + dx, 800 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_sea(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("fogc", s("break1") + 0.1, CYAN, 44), ("findc", T["find"] - 0.2, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["first"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["first"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: tube (fix1)
    def draw_tube(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        vrect(c, 330, 560, 700, 640, ["#0F4468", "#0A2540", "#040C1C"], [0.0, 0.45, 1.0])
        vrect(c, 50, 560, 290, 640, ["#2B3347", "#1B2133"])                  # inside the hull
        for i in range(6):                                                    # hull plates and rivets
            yy = 600 + i * 108
            c.drawRect(R(300, yy, 50, 6), P("#475569", 0.9))
            for j in range(2):
                c.drawCircle(318 + j * 18, yy + 40, 5, P("#94A3B8", 0.9))
        c.drawRect(R(330, 560, 14, 640), P("#64748B", 1.0))
        ke = e_back(prog(t, T["inventor"] - 0.1, T["inventor"] + 0.4))
        if ke > 0.02:
            person(c, 150, 1150, 170 * ke, SHIRTS[1], t, "point", face=1)
        kt = e_back(prog(t, T["tube"] - 0.1, T["tube"] + 0.4))
        if kt > 0.01:
            x0, x1 = 330, lerp(330, 560, e_out(kt))
            c.drawRRect(rr(x0 - 120, 890, x1 - x0 + 120, 76, 12), lin_paint(0, 890, 0, 966, ["#E2E8F0", "#94A3B8", "#475569"], None, clamp(kt * 2)))
            c.drawRRect(rr(x0 - 120, 890, x1 - x0 + 120, 76, 12), P("#0B1030", 0.5, stroke=3))
            c.drawRRect(rr(x1 - 14, 876, 28, 104, 8), P("#CBD5E1", clamp(kt * 2)))
            for xx in (x0 - 60, x0 + 20, x0 + 100):
                c.drawRect(R(xx, 890, 8, 76), P("#0B1030", 0.25 * clamp(kt * 2)))
        kp = e_back(prog(t, T["hears"] - 0.1, T["hears"] + 0.4))
        lit = clamp(kp * 1.5)
        phones(c, 190, 760, 0.9 * kp, a=lit, glow=0.5 + 0.5 * math.sin(t * 6) if kp > 0.5 else 0.0)
        # sound goes out, the echo comes back
        per = 3.0
        if t >= T["sends"] - 0.1:
            tp = T["sends"] - 0.1 + per * int((t - (T["sends"] - 0.1)) / per)
            r = 380.0 * (t - tp)
            if 0 < r < 440:
                arcs(c, 562, 928, r, 1 - clamp((r - 340) / 100.0), CYAN, 1, 70)
            if t >= T["hears"] - 0.3:
                tq = T["hears"] - 0.3 + per * int((t - (T["hears"] - 0.3)) / per)
                r2 = 380.0 * (t - tq)
                if 0 < r2 < 440:
                    rr_ = 440 - r2
                    if rr_ > 6:
                        arcs(c, 562 + rr_, 928, rr_, 1 - clamp(r2 / 440.0) * 0.4, GOLD, -1, 70)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_tube(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tubec", s("fix1") + 0.1, CYAN, 46), ("hearc", T["hears"] - 0.3, GOLD, 46)], s("break2") - 0.1)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: echo (break2, fix2, reveal)
    def draw_echo(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2", "reveal"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._sea_back(c, t, moon=(ph != "fix2"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        bob = 4 * math.sin(t * 1.5)
        sx0, ex0 = 240, 800
        bow = sx0 + 0.8 * 210
        v = 560.0
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.4))
            iceberg(c, ex0, WY, 1.0 * k, a=min(1.0, k * 1.5))
            ship(c, sx0, WY, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            if t >= T["echo"] - 0.2:                                       # a ping goes out and nothing comes back
                tp = T["echo"] - 0.2
                pingfx(c, t, tp, bow, WY - 14, 700, v=420.0, back=False)
                kq = e_back(prog(t, T["echo"] + 0.3, T["echo"] + 0.8))
                if kq > 0.01:
                    text(c, "?", ex0 + 10, 560 + 150 - 12 * math.sin(t * 4), 190 * kq, HILITE, "Poppins-Black", a=clamp(kq), stroke_color="#0B0B0B", stroke_w=12)
            kg = clamp(prog(t, T["tried"] - 0.2, T["tried"] + 0.3))
            if kg > 0.01:
                add_glow(c, bow, WY - 20, 100 * kg, CYAN, 0.6)
        elif ph == "fix2":
            k = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.4))
            iceberg(c, ex0, WY, 1.0 * k, a=min(1.0, k * 1.5))
            ship(c, sx0, WY, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            ky = e_back(prog(t, T["y1914"] - 0.1, T["y1914"] + 0.4))
            if ky > 0.01:
                c.save()
                c.translate(170, 650)
                c.scale(ky, ky)
                c.drawRRect(rr(-80, -38, 160, 76, 14), P("#0F172A", 0.92))
                c.drawRRect(rr(-80, -38, 160, 76, 14), P(GOLD, 0.95, stroke=5))
                text(c, "1914", 0, 18, 52, GOLD, "Poppins-Black")
                c.restore()
            ks = clamp(prog(t, T["sent"] - 0.1, T["sent"] + 0.4))
            if ks > 0.01:                                                  # the tube is ready: a glow at the bow and a dashed line to the ice
                add_glow(c, bow, WY - 20, 90 * ks * (0.7 + 0.3 * math.sin(t * 7)), CYAN, 0.6)
            kd = e_io(prog(t, T["iceberg2"] - 0.1, T["iceberg2"] + 0.7))
            if kd > 0.01:
                dsh = P(CYAN, 0.9, stroke=5)
                dsh.setPathEffect(skia.DashPathEffect.Make([14, 12], -t * 40))
                c.drawLine(bow + 20, WY - 14, lerp(bow + 20, 680, kd), WY - 14, dsh)
            # the real trip, timed so that the echo is back at the word "echo": there and back takes about a second
            d = 700 - bow
            trip = 2 * d / v
            t0 = T["echo2"] + 0.3 - trip
            kw = e_back(prog(t, T["second"] - 0.15, T["second"] + 0.35))
            if kw > 0.01:
                u = clamp((t - t0) / max(trip, 0.1)) * 0.55
                stopwatch(c, 540, 690, 70, u, a=clamp(kw * 1.5), k=kw)
                kl = e_back(prog(t, t0 + trip, t0 + trip + 0.4))
                if kl > 0.01:
                    text(c, "1+", 540 - 22, 826 - 0, 54 * kl, GOLD, "Poppins-Black", a=clamp(kl))
                    self.say(c, "u_s", 540 + 48, 826, 30 * kl, GOLD, a=clamp(kl))
            if t >= t0 - 0.05:
                pingfx(c, t, t0, bow, WY - 14, 700, v=v)
                hit = clamp(1 - abs(t - (t0 + d / v)) / 0.35)
                if hit > 0.01:
                    add_glow(c, 690, WY - 40, 90 * hit, GOLD, 0.7)
        else:                                                              # reveal: the same trip, again and again; the wait tells the distance
            k = e_back(prog(t, s("reveal") - 0.1, s("reveal") + 0.4))
            iceberg(c, ex0, WY, 1.0 * k, a=min(1.0, k * 1.5))
            ship(c, sx0, WY, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            per = 2.6
            t0 = T["sends5"] - 0.2
            if t >= t0:
                tp = t0 + per * int((t - t0) / per)
                pingfx(c, t, tp, bow, WY - 14, 700, v=v)
                hit = clamp(1 - abs(t - (tp + (700 - bow) / v)) / 0.35)
                if hit > 0.01:
                    add_glow(c, 690, WY - 40, 90 * hit, GOLD, 0.7)
            kw = e_back(prog(t, T["wait5"] - 0.1, T["wait5"] + 0.35))
            if kw > 0.01 and t >= t0:
                tp = t0 + per * int((t - t0) / per)
                trip = 2 * (700 - bow) / v
                u = clamp((t - tp) / trip) * 0.55
                stopwatch(c, 540, 690, 70, u, a=clamp(kw * 1.5), k=kw)
            kf = e_io(prog(t, T["far5"] - 0.2, T["far5"] + 0.7))
            if kf > 0.01:                                                  # the distance, drawn below the water line
                xa, xb = bow + 20, lerp(bow + 20, 650, kf)
                c.drawLine(xa, 1060, xb, 1060, P(GOLD, 0.95, stroke=6))
                for xx in (xa, xb):
                    c.drawLine(xx, 1044, xx, 1076, P(GOLD, 0.95, stroke=6))
                self.say(c, "distk", (xa + xb) / 2, 1030, 32 * clamp(kf), GOLD, a=clamp(kf))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_echo(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("echoc", s("break2") + 0.1, CYAN, 46), ("nobc", T["nobody"] - 0.2, WARN, 42)], s("fix2") - 0.1)
            self.badge("alert", T["tried"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["tried"], 1.0)
        elif ph == "fix2":
            self.seq([("soundc", s("fix2") + 0.1, CYAN, 44), ("backc", T["echo2"] - 0.2, GOLD, 48)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46), ("rv2", T["ice5"] - 0.1, GOLD, 46), ("rv3", T["wait5"] - 0.1, PINK, 44)], s("stat") - 0.1)
            self.badge("check", T["far5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: calc (break3, fix3)
    def draw_calc(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._sea_back(c, t, wy=900, moon=False)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        bob = 3 * math.sin(t * 1.5)
        sx0, ex0, wy = 190, 850, 900
        bow = sx0 + 0.55 * 210
        if ph == "break3":
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
            ship(c, sx0, wy, 0.55 * k, a=min(1.0, k * 1.5), bob=bob)
            iceberg(c, ex0, wy, 0.7 * k, a=min(1.0, k * 1.5))
            k1 = e_back(prog(t, T["sound3"] - 0.1, T["sound3"] + 0.4))
            if k1 > 0.01:                                                  # tile 1: a sound is a wiggle
                c.save()
                c.translate(300, 690)
                c.scale(k1, k1)
                self._tile(c, 0, 0, 340, 150, CYAN)
                pth = skia.Path()
                pth.moveTo(-130, 0)
                for xx in range(-130, 131, 6):
                    pth.lineTo(xx, -26 * math.sin((xx + t * 120) * 0.09) * math.exp(-abs(xx) / 160.0))
                c.drawPath(pth, P(CYAN, 0.95, stroke=6))
                self.say(c, "sound", 0, 62, 30, CYAN)
                c.restore()
            k2 = e_back(prog(t, T["number"] - 0.1, T["number"] + 0.4))
            if k2 > 0.01:                                                  # tile 2: a number
                c.save()
                c.translate(780, 690)
                c.scale(k2, k2)
                self._tile(c, 0, 0, 340, 150, GOLD)
                text(c, "? ? ?", 0, 14, 64, "#F8FAFC", "Poppins-Black")
                self.say(c, "number", 0, 62, 30, GOLD)
                c.restore()
                arrow(c, 480, 690, 600, 690, "#CBD5E1", clamp(k2), w=7, head=24)
            kq = e_io(prog(t, T["far"] - 0.2, T["far"] + 0.7))
            if kq > 0.01:                                                  # how far is the ice?
                xa, xb = bow + 40, lerp(bow + 40, 690, kq)
                c.drawLine(xa, 1090, xb, 1090, P(GOLD, 0.95, stroke=6))
                for xx in (xa, xb):
                    c.drawLine(xx, 1074, xx, 1106, P(GOLD, 0.95, stroke=6))
                text(c, "?", (xa + xb) / 2, 1190 - 20, 110 * clamp(kq), HILITE, "Poppins-Black", a=clamp(kq), stroke_color="#0B0B0B", stroke_w=10)
        else:
            k = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.4))
            ship(c, sx0, wy, 0.55 * k, a=min(1.0, k * 1.5), bob=bob)
            iceberg(c, ex0, wy, 0.7 * k, a=min(1.0, k * 1.5))
            # there and back: two arrows below the water line
            kt = e_io(prog(t, T["there"] - 0.1, T["there"] + 0.6))
            kb = e_io(prog(t, T["back3"] - 0.1, T["back3"] + 0.6))
            if kt > 0.01:
                arrow(c, bow + 30, 1040, lerp(bow + 30, 700, kt), 1040, CYAN, 0.95, w=8, head=26)
                self.say(c, "tgo", 420, 1020, 28 * clamp(kt), CYAN, a=clamp(kt))
            if kb > 0.01:
                arrow(c, 700, 1110, lerp(700, bow + 30, kb), 1110, GOLD, 0.95, w=8, head=26)
                self.say(c, "tback", 420, 1160, 28 * clamp(kb), GOLD, a=clamp(kb))
            # the formula: wait / 2 x speed of sound = distance
            xs = (160, 400, 650, 890)
            if self.rtl:
                xs = (890, 650, 400, 160)
            times = (T["wait"], T["halves"], T["mult"], T["speed"] + 0.5)
            cols = (CYAN, GOLD, PINK, GOOD)
            for i in range(4):
                kk = e_back(prog(t, times[i] - 0.1, times[i] + 0.35))
                if kk <= 0.01:
                    continue
                c.save()
                c.translate(xs[i], 690)
                c.scale(kk, kk)
                wd = 210 if i != 2 else 250
                self._tile(c, 0, 0, wd, 124, cols[i])
                if i == 0:
                    self.say(c, "wait", 0, 12, 36, cols[i])
                elif i == 1:
                    text(c, "÷ 2", 0, 20, 62, "#F8FAFC", "Poppins-Black")
                elif i == 2:
                    text(c, "×", -78, 14, 52, "#F8FAFC", "Poppins-Black")
                    self.say(c, "speedk", 16, 12, 28, cols[i])
                else:
                    text(c, "=", -70, 14, 52, "#F8FAFC", "Poppins-Black")
                    self.say(c, "distk", 24, 12, 28, cols[i])
                c.restore()
        c.restore()
        c.restore()
        self.foot(c)

    def ui_calc(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("numc", s("break3") + 0.1, CYAN, 48), ("farc", T["far"] - 0.2, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["far"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["far"], 1.0)
        else:
            self.seq([("therec", s("fix3") + 0.1, CYAN, 44), ("multc", T["mult"] - 0.25, GOLD, 42)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: deep (break4, fix4)
    def draw_deep(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        wy = 740
        self._sea_back(c, t, wy=wy, moon=True)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        floor = skia.Path()                                                # the sea floor
        floor.moveTo(50, 1200)
        for xx in range(50, 1031, 40):
            floor.lineTo(xx, 1130 + 24 * math.sin(xx * 0.017) + 14 * math.sin(xx * 0.05))
        floor.lineTo(1030, 1200)
        floor.close()
        c.drawPath(floor, lin_paint(0, 1120, 0, 1200, ["#4B5563", "#1F2937"]))
        bob = 4 * math.sin(t * 1.5)
        if ph == "break4":
            k = e_back(prog(t, T["ships"] - 0.2, T["ships"] + 0.4))
            ship(c, 540, wy, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            kd = e_io(prog(t, T["deep"] - 0.2, T["deep"] + 0.7))
            if kd > 0.01:                                                  # how deep?
                yb = lerp(wy + 70, 1120, kd)
                dsh = P(GOLD, 0.95, stroke=6)
                dsh.setPathEffect(skia.DashPathEffect.Make([14, 12], -t * 40))
                c.drawLine(540, wy + 60, 540, yb, dsh)
                text(c, "?", 640, 1010, 160 * clamp(kd), HILITE, "Poppins-Black", a=clamp(kd), stroke_color="#0B0B0B", stroke_w=12)
            kw = clamp(prog(t, T["water"] - 0.2, T["water"] + 0.4))
            if kw > 0.01:
                for i in range(3):
                    yy = wy + 120 + i * 90
                    c.drawLine(180, yy, 300, yy, P(CYAN, 0.5 * kw, stroke=4))
                    c.drawLine(780, yy + 20, 900, yy + 20, P(CYAN, 0.5 * kw, stroke=4))
        else:
            k = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.4))
            ship(c, 540, wy, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
            per = 2.6
            t0 = T["ping"] - 0.1
            v = 460.0
            dfl = 1120 - (wy + 40)
            if t >= t0:
                tp = t0 + per * int((t - t0) / per)
                r = v * (t - tp)
                if 0 < r < dfl + 40:
                    arcs(c, 540, wy + 40, r, 1 - clamp((r - dfl) / 40.0), CYAN, 1, 64, down=True)
                r2 = v * (t - tp - dfl / v)
                if 0 < r2 < dfl + 40:
                    c.save()
                    c.translate(0, 0)
                    arcs_up = r2
                    for dr, kk in ((0, 1.0), (-26, 0.55), (-52, 0.28)):
                        rr2 = arcs_up + dr
                        if rr2 > 4:
                            c.drawArc(R(540 - rr2, 1120 - rr2, 2 * rr2, 2 * rr2), 270 - 32, 64, False, P(GOLD, clamp(1 - (arcs_up - dfl) / 40.0) * kk, stroke=7))
                    c.restore()
            kf = e_io(prog(t, T["floor"] - 0.2, T["floor"] + 0.7))
            if kf > 0.01:                                                  # the depth, measured
                yb = lerp(wy + 60, 1120, kf)
                c.drawLine(300, wy + 60, 300, yb, P(GOLD, 0.95, stroke=6))
                for yy in (wy + 60, yb):
                    c.drawLine(284, yy, 316, yy, P(GOLD, 0.95, stroke=6))
                self.say(c, "depth", 190, 940, 34 * clamp(kf), GOLD, a=clamp(kf))
            kt = e_back(prog(t, T["today"] - 0.2, T["today"] + 0.4))
            if kt > 0.01:                                                  # more ships, each with its own ping
                for i, (xx, ss_) in enumerate(((200, 0.4), (880, 0.4))):
                    kk = e_back(prog(t, T["today"] - 0.2 + 0.2 * i, T["today"] + 0.4 + 0.2 * i))
                    ship(c, xx, wy, ss_ * kk, a=clamp(kk * 1.5), bob=bob * 0.7, face=1 if i == 0 else -1)
                    tq = t0 + per * int((t - t0) / per) + 0.5 * i
                    rq = 380.0 * (t - tq)
                    if kk > 0.3 and 0 < rq < 330:
                        arcs(c, xx, wy + 20, rq, 1 - clamp(rq / 330.0), CYAN, 1, 60, w=5, down=True)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_deep(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("deepc", s("break4") + 0.1, CYAN, 50)], s("fix4") - 0.1)
            self.badge("alert", T["water"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["water"], 1.0)
        else:
            self.seq([("pingc", s("fix4") + 0.1, CYAN, 48), ("floorc", T["floor"] - 0.2, GOLD, 48)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: range (stat)
    def draw_range(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        self._sea_back(c, t, wy=840, moon=False)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        k0 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        bob = 3 * math.sin(t * 1.5)
        ship(c, 170, 840, 0.5 * k0, a=min(1.0, k0 * 1.5), bob=bob)
        k1 = e_back(prog(t, T["s1"] - 0.2, T["s1"] + 0.4))
        iceberg(c, 470, 840, 0.5 * k1, a=min(1.0, k1 * 1.5))
        k2 = e_back(prog(t, T["s2"] - 0.2, T["s2"] + 0.4)) if not self.rtl else k1
        iceberg(c, 880, 840, 0.35 * k2, a=min(1.0, k2 * 1.5))
        per = 2.4
        tp = s("stat") + per * int(max(0.0, (t - s("stat")) / per))
        pingfx(c, t, tp, 260, 826, 400, v=420.0)
        if k2 > 0.3:
            pingfx(c, t, tp + 0.9, 260, 826, 840, v=520.0, a=0.6)
        if k1 > 0.01:                                                      # a ruler under the water
            c.drawLine(260, 1060, 260 + 700 * k0, 1060, P("#CBD5E1", 0.9, stroke=5))
            for xx, key in ((260, None), (420, "half"), (840, "two")):
                if xx > 260 + 700 * k0:
                    continue
                c.drawLine(xx, 1044, xx, 1076, P("#CBD5E1", 0.9, stroke=5))
                if key == "half" and k1 > 0.2:
                    self.say(c, key, xx, 1118, 30 * clamp(k1), GOLD, a=clamp(k1))
                if key == "two" and k2 > 0.2:
                    self.say(c, key, xx - 20, 1118, 30 * clamp(k2), GOLD, a=clamp(k2))
        c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        self._sea_back(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        bob = 4 * math.sin(t * 1.5)
        ship(c, 230, WY, 0.8 * k, a=min(1.0, k * 1.5), bob=bob)
        person(c, 210, WY - 40 + bob, 110 * k, SHIRTS[1], t, "cheer", face=1, a=clamp(k * 2))
        ki = e_back(prog(t, T["iceberg6"] - 0.2, T["iceberg6"] + 0.4))
        iceberg(c, 810, WY, 1.0 * ki, a=min(1.0, ki * 1.5))
        if ki > 0.3:                                                       # a face on the iceberg
            for dx in (-34, 34):
                c.drawCircle(810 + dx, WY - 120, 12, P("#0B1030", 0.9))
            c.drawArc(R(790, WY - 100, 40, 30), 0, 180, False, P("#0B1030", 0.9, stroke=6))

        def bubble(x, y, sc, a, col, txt_col):
            if a <= 0.01:
                return
            c.save()
            c.translate(x, y)
            c.scale(sc, sc)
            c.drawRRect(rr(-120, -44, 240, 88, 40), P(col, 0.96 * a))
            self.say(c, "hello", 0, 14, 46, txt_col, a=a)
            c.restore()
        kb = e_back(prog(t, s("tag") + 0.1, s("tag") + 0.55))
        bubble(280, 640, kb, clamp(kb), "#F1F5F9", "#0B1030")
        for i, tt in enumerate((T["repeated"], T["everything"], T["said"])):
            kk = e_back(prog(t, tt - 0.1, tt + 0.35))
            bubble(740 - 8 * i, 600 - 70 * i + 70, (1.0 - 0.18 * i) * kk, clamp(kk * 1.5) * (1 - 0.25 * i), "#BAE6FD", "#0B1030")
        c.restore()
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["everything"] - 0.2, GOOD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["hear"] - 0.1, sfx.beep(900.0, 0.14), -8),
              (T["hear"] + 0.9, sfx.beep(1250.0, 0.1), -12), (T["iceberg"], sfx.pop(5), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["fog"], sfx.hiss(0.9, 25), -16), (T["close"], sfx.thunk(26), -6),
               (T["find"], sfx.womp(), -10), (T["first"], sfx.pop(27), -6), (T["first"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["inventor"], sfx.pop(31), -6), (T["tube"], sfx.clank(380.0, 0.5, 32), -8),
               (T["sends"] - 0.1, sfx.beep(900.0, 0.14), -8), (T["hears"] - 0.3, sfx.beep(1250.0, 0.1), -10), (T["hears"], sfx.pop(33), -6),
               (T["back"], sfx.pop(34), -6), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["echo"] - 0.2, sfx.beep(900.0, 0.14), -8), (T["echo"] + 0.3, sfx.pop(41), -6),
               (T["tried"], sfx.womp(), -10), (T["tried"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["y1914"], sfx.pop(46), -6), (T["ship2"], sfx.pop(47), -6),
               (T["sent"], sfx.pop(48), -6), (T["second"], sfx.pop(49), -6), (T["echo2"] - 0.7, sfx.beep(900.0, 0.14), -8),
               (T["echo2"] + 0.3, sfx.beep(1250.0, 0.1), -10), (T["back2"] + 0.2, sfx.pop(50), -4),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["sound3"], sfx.pop(55), -6), (T["number"], sfx.pop(56), -6),
               (T["far"], sfx.womp(), -10), (T["far"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 58), -6), (T["there"], sfx.pop(59), -6), (T["back3"], sfx.pop(60), -6),
               (T["halves"], sfx.pop(61), -6), (T["wait"], sfx.pop(62), -6), (T["mult"], sfx.pop(63), -6), (T["speed"], sfx.pop(64), -4),
               (T["speed"] + 0.5, sfx.sparkle(0.7, 8, 65), -10), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 66), -6), (T["ships"], sfx.pop(67), -6), (T["deep"], sfx.womp(), -10),
               (T["water"], sfx.thunk(68), -6), (T["water"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 69), -6), (T["ping"] - 0.1, sfx.beep(900.0, 0.14), -8), (T["floor"], sfx.pop(70), -6),
               (T["today"], sfx.pop(71), -6), (T["today"] + 0.2, sfx.pop(72), -8), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["heel"], sfx.pop(94), -6),
               (T["heel"] + 0.05, sfx.sparkle(0.7, 8, 95), -10)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 96), -6), (T["ship5"], sfx.pop(97), -6), (T["sends5"] - 0.2, sfx.beep(900.0, 0.14), -8),
               (T["ice5"], sfx.pop(98), -6), (T["wait5"], sfx.pop(99), -6), (T["far5"], sfx.pop(100), -4), (T["far5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 101), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(102), -2), (T["cong2"], sfx.sparkle(1.4, 18, 103), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (s("tag") + 0.1, sfx.pop(105), -6), (T["iceberg6"], sfx.pop(106), -6),
               (T["repeated"], sfx.pop(107), -6), (T["everything"], sfx.pop(108), -8), (T["said"], sfx.pop(109), -10),
               (T["said"] + 0.3, sfx.ding(), -8)]
        return ev


NAME = "sonar"
EPISODE = Sonar
