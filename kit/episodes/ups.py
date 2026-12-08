"""Episode 170 - the UPS (STYLE v4, look 3).  A battery in a box between the wall and the computer; a battery pushes power one way
and the wall pushes it back and forth, so an inverter turns battery power into wall power and a charger fills the battery; a switch
that watches the wall and moves the computer to the battery when the power dies still leaves a tiny gap, so the best kind runs
the computer from the battery all the time and the wall only keeps it full; a battery lasts minutes, up to about fifteen - enough
to save your work and shut down (the researched entry in kit/series/LINEUP.md).  Made-up desk and parts, no brands.

Sets: desk (hook: the power dies, the computer does not; break1: it needs power every second; cta: a tuning fork teaser; reveal:
a blackout and the battery takes over; closer: the finished UPS next to the computer), circuit (one diagram that grows beat by beat:
fix1 battery and box, break2 two kinds of power, fix2 inverter and charger, break3 a slow switch, fix3 a switch that watches,
break4 a tiny gap, fix4 the battery runs the computer all the time), stat (a battery that drains, a save icon), tag (a Save button
and a battery bar).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
RL, AL, GL = "#EF4444", "#FBBF24", "#34D399"
PANEL = (50, 560, 980, 640)
CY = 1090            # the top of the desk


# ---------------------------------------------------------------------------------------------- icons
def monitor(c, x, y, s=1.0, a=1.0, on=1.0, t=0.0, check=0.0):
    """A computer monitor on a stand; (x, y) = the foot of the stand; 240 wide and 216 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-64, -14, 128, 14, 6), P("#334155", a))
    c.drawRRect(rr(-14, -56, 28, 46, 4), P("#475569", a))
    c.drawRRect(rr(-120, -216, 240, 164, 14), P("#1E293B", a))
    c.drawRRect(rr(-120, -216, 240, 164, 14), P("#94A3B8", 0.7 * a, stroke=3))
    c.drawRRect(rr(-108, -204, 216, 140, 8), lin_paint(0, -204, 0, -64, [mix("#070B16", "#2563EB", on), mix("#070B16", "#1E3A8A", on)], None, a))
    if on > 0.05:
        for i, w_ in enumerate((150, 110, 130, 90)):
            c.drawRRect(rr(-90, -186 + i * 22, w_, 10, 5), P("#BFDBFE", 0.8 * on * a))
        add_glow(c, 0, -134, 190, "#60A5FA", 0.3 * on * a)
    else:
        c.drawLine(-100, -196, -40, -80, P("#FFFFFF", 0.05 * a, stroke=10))
    if check > 0.01:
        check_mark(c, 0, -136, check, a, size=30, lw=14)
    c.restore()


def battery(c, x, y, w=150, h=84, level=1.0, a=1.0, glow=0.0):
    """A battery with four charge bars; (x, y) = the middle."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 14), P("#0F172A", 0.95 * a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 14), P("#CBD5E1", 0.9 * a, stroke=4))
    c.drawRRect(rr(x + w / 2 + 2, y - h * 0.2, 12, h * 0.4, 4), P("#CBD5E1", 0.9 * a))
    col = GL if level > 0.5 else (AL if level > 0.25 else RL)
    n = 4
    bw = (w - 20 - 3 * 8) / n
    for i in range(n):
        f = clamp(level * n - i)
        if f > 0.01:
            c.drawRRect(rr(x - w / 2 + 10 + i * (bw + 8), y - h / 2 + 10, bw, h - 20, 6), P(col, a * (0.35 + 0.65 * f)))
    if glow > 0.01:
        add_glow(c, x, y, w * 0.9, col, 0.3 * glow * a)


def wall_plate(c, x, y, s=1.0, a=1.0, live=1.0):
    """A wall socket with a light (green when live, red when dead); (x, y) = the middle; 100 x 130 at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-50, -65, 100, 130, 14), P("#8A99AE", a))
    c.drawRRect(rr(-50, -65, 100, 130, 14), P("#475569", a, stroke=3))
    for dy in (-20, 30):
        c.drawCircle(0, dy, 20, P("#334155", a))
        c.drawRRect(rr(-11, dy - 6, 6, 13, 2), P("#0B1020", a))
        c.drawRRect(rr(5, dy - 6, 6, 13, 2), P("#0B1020", a))
    col = mix(RL, GL, clamp(live))
    c.drawCircle(34, -49, 7, P(col, a))
    add_glow(c, 34, -49, 30, col, 0.5 * a)
    c.restore()


def switch_icon(c, px, py, pos, a=1.0, col=GOLD):
    """A changeover switch with its pivot at (px, py): contacts 100 px away to the left and up-left; pos 0 = arm on the left one."""
    if a <= 0.01:
        return
    for ang in (math.pi, math.radians(228)):
        c.drawCircle(px + 100 * math.cos(ang), py + 100 * math.sin(ang), 9, P("#CBD5E1", a))
    ang = lerp(math.pi, math.radians(228), clamp(pos))
    ex, ey = px + 100 * math.cos(ang), py + 100 * math.sin(ang)
    c.drawLine(px, py, ex, ey, P("#0B0B0B", 0.6 * a, stroke=15))
    c.drawLine(px, py, ex, ey, P(col, a, stroke=10))
    c.drawCircle(px, py, 13, P("#CBD5E1", a))
    c.drawCircle(px, py, 6, P("#334155", a))


def eye_icon(c, x, y, s=1.0, a=1.0, look=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    e_ = skia.Path()
    e_.moveTo(-54, 0)
    e_.quadTo(0, -54, 54, 0)
    e_.quadTo(0, 54, -54, 0)
    e_.close()
    c.drawPath(e_, P("#F1F5F9", a))
    c.drawPath(e_, P("#0F172A", a, stroke=4))
    c.drawCircle(look * 16, 0, 20, P("#2563EB", a))
    c.drawCircle(look * 16, 0, 9, P("#0B1020", a))
    c.restore()


def bolt(c, x, y, s=1.0, a=1.0, col=GOLD):
    p = skia.Path()
    p.moveTo(x + 8 * s, y - 40 * s)
    p.lineTo(x - 22 * s, y + 4 * s)
    p.lineTo(x - 2 * s, y + 4 * s)
    p.lineTo(x - 10 * s, y + 40 * s)
    p.lineTo(x + 22 * s, y - 8 * s)
    p.lineTo(x + 2 * s, y - 8 * s)
    p.close()
    c.drawPath(p, P(col, a))


def ups_box(c, x, y, s=1.0, a=1.0, t=0.0, lit=1.0):
    """The finished UPS (front view); (x, y) = on the desk under the middle; 300 wide and 170 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-150, -170, 300, 170, 18), lin_paint(0, -170, 0, 0, ["#475569", "#1E293B"], None, a))
    c.drawRRect(rr(-150, -170, 300, 170, 18), P("#94A3B8", 0.8 * a, stroke=3))
    c.drawRRect(rr(-112, -142, 150, 84, 12), P("#0F172A", a))
    battery(c, -37, -100, 120, 56, 1.0, a, glow=lit)
    for i in range(2):
        c.drawRRect(rr(66 + i * 40, -130, 28, 42, 6), P("#0B1020", a))
    c.drawCircle(-124, -30, 7, P(GL, a))
    add_glow(c, -124, -30, 28, GL, 0.5 * a * lit * (0.7 + 0.3 * math.sin(t * 5)))
    c.restore()


def wire(c, pts, t=0.0, lit=0.0, col="#64748B", a=1.0, lit_col=GOLD, w=8):
    if a <= 0.01:
        return
    c.drawPath(path_of(pts), P("#0B0B0B", 0.5 * a, stroke=w + 4))
    c.drawPath(path_of(pts), P(col, a, stroke=w))
    if lit > 0.01:
        d = P(lit_col, lit * a, stroke=w - 2)
        d.setPathEffect(skia.DashPathEffect.Make([14, 16], -t * 80))
        c.drawPath(path_of(pts), d)


def scope(c, x, y, w, h, kind="sine", a=1.0, t=0.0, col=CYAN, k=1.0):
    """A little screen showing a line: flat (one way), sine (back and forth) or morph (k: 0 flat -> 1 sine)."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x, y, w, h, 12), P("#0B1020", 0.92 * a))
    c.drawRRect(rr(x, y, w, h, 12), P("#94A3B8", 0.7 * a, stroke=3))
    cy = y + h / 2
    for i in range(1, 4):
        c.drawLine(x + w * i / 4, y + 8, x + w * i / 4, y + h - 8, P("#FFFFFF", 0.07 * a, stroke=2))
    c.drawLine(x + 8, cy, x + w - 8, cy, P("#FFFFFF", 0.1 * a, stroke=2))
    if kind == "flat":
        c.drawLine(x + 14, cy - h * 0.22, x + w - 30, cy - h * 0.22, P(col, 0.3 * a, stroke=14, blur=6))
        c.drawLine(x + 14, cy - h * 0.22, x + w - 30, cy - h * 0.22, P(col, a, stroke=6))
        arrow(c, x + w - 50, cy - h * 0.22, x + w - 14, cy - h * 0.22, col, a, w=6, head=16)
    else:
        kk = 1.0 if kind == "sine" else clamp(k)
        wave(c, x + 14, x + w - 14, cy - h * 0.22 * (1 - kk), h * 0.3 * kk, 60, ph=-t * 7, col=col, a=a, w=6)
        if kk < 0.99:
            c.drawLine(x + 14, cy - h * 0.22 * (1 - kk), x + w - 14, cy - h * 0.22 * (1 - kk), P(col, 0.0))


def power_strip(c, x, y, w, h, gap_x, gap_w, t, a=1.0, col=CYAN):
    """The power over time: a sine line with a flat gap (red) where the power was lost; gap_w 0 = no gap."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x, y, w, h, 14), P("#0B1020", 0.92 * a))
    c.drawRRect(rr(x, y, w, h, 14), P("#94A3B8", 0.7 * a, stroke=3))
    cy = y + h / 2
    c.drawLine(x + 10, cy, x + w - 10, cy, P("#FFFFFF", 0.1 * a, stroke=2))
    gx0, gx1 = x + gap_x, x + gap_x + gap_w
    if gap_w <= 0.5:
        wave(c, x + 14, x + w - 14, cy, h * 0.32, 56, ph=-t * 8, col=col, a=a, w=6)
        return
    wave(c, x + 14, gx0, cy, h * 0.32, 56, ph=-t * 8, col=col, a=a, w=6)
    wave(c, gx1, x + w - 14, cy, h * 0.32, 56, ph=-t * 8 + 0.0, col=col, a=a, w=6)
    c.drawLine(gx0, cy, gx1, cy, P(RL, 0.35 * a, stroke=16, blur=6))
    c.drawLine(gx0, cy, gx1, cy, P(RL, a, stroke=6))


def floppy(c, x, y, s=1.0, a=1.0):
    """A save icon (a floppy disk)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-70, -70, 140, 140, 12), P("#2563EB", a))
    c.drawRRect(rr(-44, -70, 88, 52, 4), P("#E2E8F0", a))
    c.drawRRect(rr(18, -62, 16, 36, 3), P("#1E3A8A", a))
    c.drawRRect(rr(-48, 6, 96, 64, 6), P("#BFDBFE", a))
    for i in range(3):
        c.drawLine(-32, 24 + i * 16, 32, 24 + i * 16, P("#3B82F6", a, stroke=4))
    c.restore()


def cursor(c, x, y, s=1.0, a=1.0):
    """A mouse pointer, its tip at (x, y)."""
    if a <= 0.01:
        return
    pts = [(x, y), (x, y + 62 * s), (x + 15 * s, y + 48 * s), (x + 26 * s, y + 74 * s), (x + 38 * s, y + 68 * s), (x + 27 * s, y + 43 * s),
           (x + 46 * s, y + 43 * s)]
    poly(c, pts, "#FFFFFF", a)
    poly(c, pts, "#0B0B0B", a, stroke=4)


# ---------------------------------------------------------------------------------------------- the episode
class Ups(Mix, EpisodeV2):
    BUILD_NO = 170
    LOOK = 3
    FIRST_SET = "desk"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "UPS", "ar_sa": "يو بي إس"}
    EMPH = {"en": ["BLINK", "DIES", "EVERY", "BATTERY", "BOX", "UPS", "INVERTER", "CHARGER", "SLOW", "DARK", "SWITCH", "GAP", "TINY",
                   "FIFTEEN", "SAVE", "BLACKOUT", "FOLLOW", "CONGRATS", "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["يحس", "تنقطع", "ثانية", "بطارية", "البطارية", "صندوق", "العاكس", "الشاحن", "بطيء", "يطفي",
                                                    "مفتاح", "المفتاح", "فجوة", "صغيرة", "خمس", "تحفظ", "حفظ", "انقطاع", "تابعنا", "مبروك",
                                                    "بنفسك"]]}
    KEYS = {"ar_sa": {
        ("hook", "COMPUTER"): "كمبيوتر", ("hook", "BLINK"): "يحس", ("hook", "DIES"): "تنقطع",
        ("break1", "POWER"): "كهرباء", ("break1", "SECOND"): "ثانية", ("break1", "NOTICE"): "يحس",
        ("fix1", "BATTERY"): "بطارية", ("fix1", "BOX"): "صندوق", ("fix1", "WALL"): "الجدار", ("fix1", "UPS"): "اسمه",
        ("break2", "BATTERY"): "البطارية", ("break2", "ONE"): "واحد", ("break2", "WALL"): "الجدار", ("break2", "FORTH"): "جاية",
        ("fix2", "INVERTER"): "العاكس", ("fix2", "TURNS"): "يحول", ("fix2", "CHARGER"): "الشاحن", ("fix2", "FILLS"): "يعبيها",
        ("break3", "SWITCH"): "التبديل", ("break3", "SLOW"): "بطيء", ("break3", "DARK"): "يطفي",
        ("fix3", "SWITCH"): "مفتاح", ("fix3", "WATCHES"): "يراقب", ("fix3", "DIES"): "تنقطع",
        ("break4", "FAST"): "السريع", ("break4", "TINY"): "صغيرة", ("break4", "GAP"): "فجوة",
        ("fix4", "BEST"): "احسن", ("fix4", "BATTERY"): "البطارية", ("fix4", "ALL"): "دايما", ("fix4", "FULL"): "فجوة",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "TUNING"): "الشوكة",
        ("reveal", "BATTERY"): "البطارية", ("reveal", "FAST"): "تشتغل", ("reveal", "FEELS"): "يلاحظ",
        ("stat", "FIFTEEN"): "خمس", ("stat", "SAVE"): "تحفظ",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BLACKOUT"): "انقطاع", ("tag", "TIME"): "وقت", ("tag", "SAVE"): "حفظ"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a tuning fork"),
                   "stat": [("15", "MINUTES, AT MOST"), ("SAVE", "YOUR WORK, THEN SHUT DOWN")],
                   "L": {"name": "UPS", "hookc": "NOT EVEN A BLINK", "diesc": "THE POWER DIES",
                         "everyc": "IT NEEDS POWER EVERY SECOND", "noticec": "SO HOW DOES IT NOT NOTICE?",
                         "batc": "A BATTERY IN A BOX", "upsc": "THE BOX IS CALLED A UPS",
                         "onec": "A BATTERY PUSHES ONE WAY", "backc": "THE WALL PUSHES BACK AND FORTH",
                         "invc": "AN INVERTER MAKES WALL POWER", "chgc": "A CHARGER FILLS THE BATTERY",
                         "slowc": "A SLOW SWITCH", "darkc": "THE COMPUTER GOES DARK FIRST",
                         "watchc": "A SWITCH WATCHES THE WALL", "movec": "AND MOVES TO THE BATTERY AT ONCE",
                         "fastc": "EVEN A FAST SWITCH", "gapc": "LEAVES A TINY GAP",
                         "onlc": "THE BATTERY RUNS THE COMPUTER ALL THE TIME", "fullc": "THE WALL ONLY KEEPS IT FULL",
                         "rv1": "THE BATTERY TAKES OVER", "rv2": "THE COMPUTER NEVER FEELS THE GAP",
                         "tag1": "A UPS CANNOT BEAT A BLACKOUT", "tag2": "IT GIVES YOU TIME TO SAVE",
                         "u_wall": "WALL", "u_bat": "BATTERY", "u_inv": "INVERTER", "u_chg": "CHARGER", "u_sw": "SWITCH", "u_pc": "COMPUTER",
                         "u_ups": "UPS", "u_one": "ONE WAY", "u_two": "BACK AND FORTH", "u_min": "MINUTES", "u_save": "SAVE", "u_pow": "POWER",
                         "u_full": "FULL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: شوكة رنانة"),
                      "stat": [("15", "دقيقة على الأكثر"), ("حفظ", "شغلك وبعدين تطفّي")],
                      "L": {"name": "يو بي إس", "hookc": "ما يحس بشي", "diesc": "الكهرباء تنقطع",
                            "everyc": "يحتاج كهرباء كل ثانية", "noticec": "كيف ما يحس؟",
                            "batc": "بطارية في صندوق", "upsc": "الصندوق اسمه يو بي إس",
                            "onec": "البطارية تدفع باتجاه واحد", "backc": "والجدار رايحة جاية",
                            "invc": "العاكس يسوّي كهرباء مثل الجدار", "chgc": "والشاحن يعبّي البطارية",
                            "slowc": "تبديل بطيء", "darkc": "الكمبيوتر يطفي قبل",
                            "watchc": "مفتاح يراقب الجدار", "movec": "وينقل للبطارية فورًا",
                            "fastc": "حتى المفتاح السريع", "gapc": "يترك فجوة صغيرة",
                            "onlc": "الكمبيوتر على البطارية دايمًا", "fullc": "عشان ما تصير فجوة",
                            "rv1": "البطارية تشتغل أول", "rv2": "الكمبيوتر ما يحس بالفجوة",
                            "tag1": "اليو بي إس ما يغلب الانقطاع", "tag2": "يعطيك وقت تحفظ",
                            "u_wall": "الجدار", "u_bat": "بطارية", "u_inv": "عاكس", "u_chg": "شاحن", "u_sw": "مفتاح", "u_pc": "كمبيوتر",
                            "u_ups": "يو بي إس", "u_one": "اتجاه واحد", "u_two": "رايحة جاية", "u_min": "دقيقة", "u_save": "حفظ",
                            "u_pow": "الكهرباء", "u_full": "مليانة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "comp0": ("hook", "COMPUTER", 0.2), "blink0": ("hook", "BLINK", 0.45), "dies0": ("hook", "DIES", 0.9),
            "power1": ("break1", "POWER", 0.2), "second1": ("break1", "SECOND", 0.5), "notice1": ("break1", "NOTICE", 0.85),
            "bat1": ("fix1", "BATTERY", 0.25), "box1": ("fix1", "BOX", 0.4), "wall1": ("fix1", "WALL", 0.6), "ups1": ("fix1", "UPS", 0.9),
            "bat2": ("break2", "BATTERY", 0.15), "one2": ("break2", "ONE", 0.4), "wall2": ("break2", "WALL", 0.65),
            "forth2": ("break2", "FORTH", 0.92),
            "inv": ("fix2", "INVERTER", 0.15), "turns": ("fix2", "TURNS", 0.3), "chg": ("fix2", "CHARGER", 0.65), "fills": ("fix2", "FILLS", 0.9),
            "sw3": ("break3", "SWITCH", 0.2), "slow3": ("break3", "SLOW", 0.55), "dark3": ("break3", "DARK", 0.9),
            "sw4": ("fix3", "SWITCH", 0.1), "watch": ("fix3", "WATCHES", 0.35), "dies3": ("fix3", "DIES", 0.9),
            "fast4": ("break4", "FAST", 0.3), "tiny4": ("break4", "TINY", 0.6), "gap4": ("break4", "GAP", 0.9),
            "best5": ("fix4", "BEST", 0.1), "batt5": ("fix4", "BATTERY", 0.4), "all5": ("fix4", "ALL", 0.6), "full5": ("fix4", "FULL", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "tuning": ("cta", "TUNING", 0.9),
            "batt6": ("reveal", "BATTERY", 0.15), "fast6": ("reveal", "FAST", 0.5), "feels": ("reveal", "FEELS", 0.8),
            "n15": ("stat", "FIFTEEN", 0.25), "save7": ("stat", "SAVE", 0.7),
            "cong2": ("closer", "CONGRATS", 0.16),
            "black8": ("tag", "BLACKOUT", 0.45), "time8": ("tag", "TIME", 0.7), "save8": ("tag", "SAVE", 0.92)})
        chain(T, ["bat1", "box1", "wall1", "ups1"], 0.4)
        chain(T, ["bat2", "one2", "wall2", "forth2"], 0.4)
        chain(T, ["inv", "turns", "chg", "fills"], 0.4)
        chain(T, ["sw3", "slow3", "dark3"], 0.4)
        chain(T, ["sw4", "watch", "dies3"], 0.45)
        chain(T, ["fast4", "tiny4", "gap4"], 0.35)
        chain(T, ["best5", "batt5", "all5", "full5"], 0.4)
        T["fix1end"] = min(T["ups1"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(T["fills"] + 1.2, s("break3") - 0.5)
        T["fix3end"] = min(T["dies3"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["full5"] + 1.2, e("fix4") - 0.2)
        T["s1"] = max(T["n15"], s("stat") + 1.0)
        T["s2"] = max(T["save7"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "desk", 1), ("fix1", "circuit", -1), ("fix2", "circuit", 1), ("fix3", "circuit", -1),
                           ("fix4", "circuit", 1), ("cta", "desk", -1), ("reveal", "desk", 1), ("stat", "stat", -1),
                           ("closer", "desk", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["notice1"], T["fix1end"]), (T["forth2"], T["fix2end"]), (T["dark3"], T["fix3end"]), (T["gap4"], T["fix4end"])]
        self.shakes = [(T["notice1"] - 0.1, 0.3, 5), (T["ups1"], 0.3, 4), (T["forth2"] - 0.1, 0.3, 5), (T["fills"], 0.3, 4),
                       (T["dark3"] - 0.1, 0.3, 5), (T["dies3"], 0.3, 4), (T["gap4"] - 0.1, 0.3, 5), (T["full5"], 0.3, 4),
                       (T["feels"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["save8"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ pieces shared by sets
    def _begin(self, c, t, ph, allowed, light=(540, 800)):
        if ph not in allowed:
            ph = allowed[0]
        self.post.light, self.post.rays, self.post.dust = light, 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        return ph

    def _end(self, c):
        c.restore()
        c.restore()
        self.foot(c)

    def _room(self, c, t):
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#2A3152", "#1C2240"], None, 0.92))
        tile_wall(c, 50, 560, 980, CY - 560, 70)
        c.drawRect(R(50, CY, 980, 1200 - CY), lin_paint(0, CY, 0, 1200, ["#5A4636", "#3A2C22"]))
        c.drawRect(R(50, CY - 8, 980, 12), P("#8B6B4F"))
        c.restore()

    def _dark(self, c, k, glow_at=None):
        """The room goes dark (the lights are out); only a screen glows."""
        if k <= 0.01:
            return
        c.drawRect(R(50, 560, 980, 640), P("#02030A", 0.6 * clamp(k)))
        if glow_at:
            add_glow(c, glow_at[0], glow_at[1], 420, "#60A5FA", 0.28 * clamp(k))

    # ------------------------------------------------------------------ set: desk (hook, break1, cta, reveal, closer)
    def draw_desk(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "cta", "reveal", "closer"))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        mx = 640
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.1, s("hook") + 0.4))
            dk = prog(t, T["dies0"] - 0.05, T["dies0"] + 0.25)
            lamp = 1 - dk
            add_glow(c, 880, 870, 260, "#FDE68A", 0.18 * lamp)
            c.drawLine(880, CY, 880, 940, P("#94A3B8", 1.0, stroke=8))
            c.drawRRect(rr(850, 922, 70, 26, 10), P(mix("#475569", "#FDE68A", lamp), 1.0))
            wall_plate(c, 140, 880, 1.0, live=1 - dk)
            pts = [(140, 945), (140, 1060), (200, 1082), (mx - 20, 1082)]
            wire(c, pts, t, lit=(1 - dk) * 0.9, w=9)
            self._dark(c, dk, (mx, 930))
            monitor(c, mx, CY, 1.3 * k, a=clamp(k * 1.5), on=1.0, t=t)
            if dk > 0.5:                                                   # the computer does not blink
                kk = e_back(prog(t, T["dies0"] + 0.1, T["dies0"] + 0.5))
                check_mark(c, mx, 740, clamp(kk), 1.0, size=34, lw=16)
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4))
            dead = prog(t, T["notice1"] - 0.5, T["notice1"] - 0.25)
            add_glow(c, 880, 870, 220, "#FDE68A", 0.14)
            c.drawLine(880, CY, 880, 940, P("#94A3B8", 1.0, stroke=8))
            c.drawRRect(rr(850, 922, 70, 26, 10), P("#FDE68A", 1.0))
            wall_plate(c, 140, 880, 1.0, live=1 - dead)
            pts = [(140, 945), (140, 1060), (200, 1082), (mx - 20, 1082)]
            wire(c, pts, t, lit=(1 - dead) * 0.9, w=9)
            beads(c, pts, t, n=9, speed=0.5, r=7, col=GOLD, on=1 - dead, glow=0.4)
            monitor(c, mx, CY, 1.3 * k, a=clamp(k * 1.5), on=1.0, t=t)
            ks = e_back(prog(t, T["second1"] - 0.1, T["second1"] + 0.35))
            if ks > 0.01:                                                  # a stopwatch: one tick a second
                c.save()
                c.translate(300, 720)
                c.scale(ks, ks)
                c.drawCircle(0, 0, 58, P("#F1F5F9", 0.95))
                c.drawCircle(0, 0, 58, P("#475569", 1.0, stroke=8))
                an = math.radians((t * 360) % 360 - 90)
                c.drawLine(0, 0, math.cos(an) * 42, math.sin(an) * 42, P(RL, 1.0, stroke=6))
                c.drawCircle(0, 0, 7, P("#1E293B", 1.0))
                c.restore()
                u = (t % 1.0)
                c.drawCircle(300, 720, lerp(58, 100, e_out(u)), P(GOLD, 0.6 * (1 - u) * clamp(ks), stroke=5))
            self.q(c, t, T["notice1"], mx, 700, 190)
        elif ph == "cta":
            k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
            fk = 0.45 * math.sin(t * 26) * math.exp(-max(0.0, t - T["tuning"]) * 0.0)
            fork_icon(c, 540, CY - 4, 1.12 * k, a=clamp(k * 1.5), swing=7 * math.sin(t * 24) * clamp(prog(t, T["follow"], T["tuning"])), glow=0.6)
            for i in range(3):                                             # a ping from the fork: a teaser for the next build
                u = prog(t, T["tuning"] - 0.1 + 0.28 * i, T["tuning"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 800, lerp(60, 340, e_out(u)), P(CYAN, 0.8 * (1 - u), stroke=6))
        elif ph == "reveal":
            dk = prog(t, T["batt6"] - 0.25, T["batt6"] + 0.05)
            wall_plate(c, 140, 880, 1.0, live=1 - dk)
            c.drawLine(880, CY, 880, 940, P("#94A3B8", 1.0, stroke=8))
            c.drawRRect(rr(850, 922, 70, 26, 10), P(mix("#FDE68A", "#475569", dk), 1.0))
            pts = [(140, 945), (140, 1070), (200, 1082), (260, 1082)]
            wire(c, pts, t, lit=(1 - dk) * 0.9, w=9)
            wire(c, [(400, 1082), (mx - 20, 1082)], t, lit=0.9, w=9)
            ups_box(c, 330, CY - 2, 0.9, t=t, lit=1.0)
            self._dark(c, dk, (mx, 930))
            monitor(c, mx, CY, 1.3, a=1.0, on=1.0, t=t)
            kp = e_back(prog(t, T["fast6"] - 0.1, T["fast6"] + 0.4))
            power_strip(c, 150, 1112, 780, 76, 0, 0, t, a=clamp(kp))
            ko = e_back(prog(t, T["feels"] - 0.1, T["feels"] + 0.35))
            check_mark(c, mx, 740, clamp(ko), 1.0, size=34, lw=16)
        else:                                                              # closer: the finished UPS next to the computer
            wire(c, [(400, 1082), (mx + 40, 1082)], t, lit=0.9, w=9)
            ups_box(c, 330, CY - 2, 1.25, t=t, lit=1.0)
            monitor(c, mx + 60, CY, 1.3, a=1.0, on=1.0, t=t)
            for dx, dy, ss_, ph_ in ((-420, -120, 1.0, 0.0), (400, -150, 0.8, 1.7), (-380, 160, 0.7, 3.1), (430, 150, 0.9, 2.2)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_desk(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, CYAN, 48), ("diesc", T["dies0"] - 0.2, WARN, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("everyc", s("break1") + 0.1, CYAN, 46), ("noticec", T["notice1"] - 0.25, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["notice1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["notice1"], 1.0)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46), ("rv2", T["fast6"] - 0.2, GOLD, 42)], s("stat") - 0.1)
            self.badge("check", T["feels"] + 0.9, s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: circuit (fix1 .. fix4)
    PW, PB, PC_, PI, PS, PM = (110, 900), (460, 700), (265, 700), (633, 700), (700, 900), (880, 975)

    def draw_circuit(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix1", "break2", "fix2", "break3", "fix3", "break4", "fix4"))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), P("#0B1230", 0.8))
        tile_wall(c, 50, 560, 980, 640, 70, "#7DD3FC", 0.06)
        order = ("fix1", "break2", "fix2", "break3", "fix3", "break4", "fix4")
        at = order.index(ph)

        def started(lab):
            return at >= order.index(lab)
        wx, wy = self.PW
        kw = e_back(prog(t, s("fix1") - 0.1, s("fix1") + 0.4))
        # what the wall does: it dies in break3 (the slow switch) and in fix3 (the fast one)
        w_live = 1.0
        if ph == "break3":
            w_live = 1 - prog(t, T["slow3"] - 0.1, T["slow3"] + 0.1)
        elif ph == "fix3":
            w_live = 1 - prog(t, T["dies3"] - 0.05, T["dies3"] + 0.1)
        elif ph == "fix4":
            w_live = 1.0
        # the switch arm
        pos = 0.0
        if ph == "break3":
            pos = e_io(prog(t, T["slow3"], T["slow3"] + 2.6)) * 0.75
        elif ph == "fix3":
            pos = e_back(prog(t, T["dies3"], T["dies3"] + 0.25))
        elif ph in ("break4", "fix4"):
            pos = 1.0 if ph == "fix4" else 0.0
            if ph == "fix4":
                pos = e_io(prog(t, s("fix4") + 0.1, s("fix4") + 0.7))
        # the computer: lit unless the slow switch lets it go dark or the tiny gap flickers it
        on = 1.0
        if ph == "break3":
            on = 1 - e_out(prog(t, T["dark3"] - 0.1, T["dark3"] + 0.2))
        elif ph == "break4":
            on = 1 - 0.85 * bump(t, T["tiny4"], T["tiny4"] + 0.22)
        # --- wires
        invk = e_back(prog(t, T["inv"] - 0.1, T["inv"] + 0.45)) if started("fix2") else 0.0
        chk = e_back(prog(t, T["chg"] - 0.1, T["chg"] + 0.45)) if started("fix2") else 0.0
        bk = e_back(prog(t, T["bat1"] - 0.1, T["bat1"] + 0.45)) if started("fix1") else 0.0
        if ph != "fix1" or t > T["bat1"]:
            bk = 1.0 if ph != "fix1" else bk
        sw_k = e_back(prog(t, T["box1"] - 0.1, T["box1"] + 0.45)) if ph == "fix1" else 1.0
        w_to_s = [(160, 900), (600, 900)]
        s_to_pc = [(700, 900), (790, 900)]
        direct_fade = 1.0 - (prog(t, s("fix4") + 0.1, s("fix4") + 0.8) if ph == "fix4" else 0.0)
        if ph == "fix1" and t < T["box1"]:
            wire(c, [(160, 900), (790, 900)], t, lit=0.8 * w_live, a=clamp(kw))
        else:
            wire(c, w_to_s, t, lit=0.8 * w_live * (1 if pos < 0.5 else 0.2) * direct_fade, a=clamp(sw_k) * direct_fade)
            wire(c, s_to_pc, t, lit=0.8 * (on if on > 0.5 else 0.0), a=clamp(sw_k))
        if bk > 0.01 and invk > 0.01:
            wire(c, [(547, 700), (568, 700)], t, lit=0.9, a=clamp(invk))
            wire(c, [(633, 745), (633, 826)], t, lit=0.9 * (1 if pos > 0.5 else 0.15), a=clamp(invk))
        if chk > 0.01:
            wire(c, [(190, 900), (190, 700), (200, 700)], t, lit=0.8 * w_live, a=clamp(chk))
            wire(c, [(330, 700), (385, 700)], t, lit=0.9, a=clamp(chk))
        # --- the parts
        wall_plate(c, wx, wy, 1.0 * kw, a=clamp(kw * 1.5), live=w_live)
        if sw_k > 0.01:
            switch_icon(c, 700, 900, pos, a=clamp(sw_k))
            self.say(c, "u_sw", 690, 955, 26 * clamp(sw_k), "#CBD5E1", a=clamp(sw_k))
        if bk > 0.01:
            lev = 0.55 + 0.45 * prog(t, T["chg"] + 0.3, T["fills"] + 1.2) if started("fix2") and ph == "fix2" else (1.0 if at > 2 else 0.55)
            if ph == "fix4":
                lev = 1.0
            battery(c, 460, 700, 150, 84, lev, a=clamp(bk * 1.5), glow=0.7 if (ph in ("fix1",) or t > T["fills"]) else 0.0)
            c.save()
            c.translate(0, 0)
            self.say(c, "u_bat", 460, 648, 26 * clamp(bk), "#CBD5E1", a=clamp(bk))
            c.restore()
        if invk > 0.01:
            c.save()
            c.translate(633, 700)
            c.scale(invk, invk)
            glass(c, -65, -45, 130, 90, r=14)
            c.drawRRect(rr(-65, -45, 130, 90, 14), P(GOLD, 0.9, stroke=3))
            c.drawLine(-48, 0, -22, 0, P(CYAN, 1.0, stroke=6))
            wave(c, -6, 48, 0, 16, 36, ph=-t * 8, col=GOLD, a=1.0, w=6)
            c.restore()
            self.say(c, "u_inv", 633, 648, 26 * clamp(invk), "#CBD5E1", a=clamp(invk))
        if chk > 0.01:
            c.save()
            c.translate(265, 700)
            c.scale(chk, chk)
            glass(c, -65, -45, 130, 90, r=14)
            c.drawRRect(rr(-65, -45, 130, 90, 14), P(GL, 0.9, stroke=3))
            bolt(c, 0, 0, 1.0, 1.0, GL)
            c.restore()
            self.say(c, "u_chg", 265, 648, 26 * clamp(chk), "#CBD5E1", a=clamp(chk))
        kpc = e_back(prog(t, s("fix1") - 0.05, s("fix1") + 0.45))
        monitor(c, self.PM[0], self.PM[1], 0.8 * kpc, a=clamp(kpc * 1.5), on=on, t=t, check=(0.0 if on < 0.9 else 0.0))
        self.say(c, "u_wall", wx, 1004, 26 * clamp(kw), "#CBD5E1", a=clamp(kw))
        self.say(c, "u_pc", self.PM[0], 1010, 26 * clamp(kpc), "#CBD5E1", a=clamp(kpc))
        # --- the UPS box around the middle parts
        kb = e_io(prog(t, T["box1"] - 0.1, T["box1"] + 0.7)) if ph == "fix1" else 1.0
        if kb > 0.01 and t >= T["box1"] - 0.1:
            bx0, by0, bw, bh = 172, 610, 570, 376
            pth = P(GOLD, 0.95 * kb, stroke=6)
            pth.setPathEffect(skia.DashPathEffect.Make([22, 14], -t * 30))
            c.drawRRect(rr(bx0 + bw / 2 * (1 - kb), by0 + bh / 2 * (1 - kb), bw * kb, bh * kb, 24), pth)
            ku = e_back(prog(t, T["ups1"] - 0.1, T["ups1"] + 0.35)) if ph == "fix1" else 1.0
            if ku > 0.01:
                c.save()
                c.translate(222 if not self.rtl else 250, 592)
                c.scale(ku, ku)
                pw = 96 if not self.rtl else 150
                c.drawRRect(rr(-pw / 2, -26, pw, 52, 12), P(GOLD, 0.98))
                if self.rtl:
                    self.say(c, "u_ups", 0, 12, 30, "#0B0B0B")
                else:
                    text(c, "UPS", 0, 12, 36, "#0B0B0B", "Poppins-Black")
                c.restore()
        # --- scopes and the power strip (the bottom strip of the panel)
        if ph == "break2" or ph == "fix2":
            sa = e_back(prog(t, (T["one2"] if ph == "break2" else s("fix2")) - 0.1, (T["one2"] if ph == "break2" else s("fix2")) + 0.4))
            scope(c, 70, 1030, 270, 130, "flat", a=clamp(sa), t=t, col=CYAN)
            self.say(c, "u_one", 205, 1182, 24 * clamp(sa), CYAN, a=clamp(sa))
            sb = e_back(prog(t, T["wall2"] - 0.1, T["wall2"] + 0.4)) if ph == "break2" else 1.0
            scope(c, 740, 1030, 270, 130, "sine", a=clamp(sb), t=t, col=GOLD)
            self.say(c, "u_two", 875, 1182, 24 * clamp(sb), GOLD, a=clamp(sb))
            if ph == "break2":
                kx = e_back(prog(t, T["forth2"] - 0.1, T["forth2"] + 0.35))
                xmark(c, 540, 1095, clamp(kx), 1.0, size=36, lw=14)
            else:
                ki = e_back(prog(t, T["inv"] - 0.1, T["inv"] + 0.4))
                kt = e_io(prog(t, T["turns"] - 0.1, T["turns"] + 0.9))
                if ki > 0.01:
                    arrow(c, 355, 1095, 440, 1095, CYAN, clamp(ki), w=7, head=18)
                    c.save()
                    c.translate(540, 1095)
                    c.scale(ki, ki)
                    glass(c, -80, -45, 160, 90, r=14)
                    c.drawRRect(rr(-80, -45, 160, 90, 14), P(GOLD, 0.9, stroke=3))
                    c.drawLine(-62, 0, -30, 0, P(CYAN, 1.0, stroke=6))
                    wave(c, -12, 60, 0, 16 * kt, 40, ph=-t * 8, col=GOLD, a=1.0, w=6)
                    if kt < 0.99:
                        c.drawLine(-12, 0, 60, 0, P(GOLD, 1 - kt, stroke=6))
                    c.restore()
                    arrow(c, 640, 1095, 722, 1095, GOLD, clamp(ki), w=7, head=18)
        elif ph == "break3":
            sa = e_back(prog(t, T["sw3"] - 0.1, T["sw3"] + 0.4))
            gx = 300
            gw = 220 * prog(t, T["slow3"], T["slow3"] + 1.6)
            power_strip(c, 130, 1040, 780, 130, gx, gw, t, a=clamp(sa))
            self.say(c, "u_pow", 520, 1186, 24 * clamp(sa), "#CBD5E1", a=clamp(sa))
        elif ph == "break4":
            sa = e_back(prog(t, T["fast4"] - 0.1, T["fast4"] + 0.4))
            gw = 26 * prog(t, T["tiny4"] - 0.1, T["tiny4"] + 0.2)
            power_strip(c, 130, 1040, 780, 130, 300, gw, t, a=clamp(sa))
            kz = e_back(prog(t, T["tiny4"] - 0.1, T["tiny4"] + 0.4))
            if kz > 0.01:
                c.drawCircle(300 + 13, 1105, 54 * kz, P(CYAN, 0.9 * clamp(kz), stroke=6))
                arrow(c, 313, 1205 - 120, 313, 1155, CYAN, 0.0, w=1)
            self.say(c, "u_pow", 520, 1186, 24 * clamp(sa), "#CBD5E1", a=clamp(sa))
        elif ph == "fix4":
            sa = e_back(prog(t, s("fix4") + 0.1, s("fix4") + 0.6))
            power_strip(c, 130, 1040, 780, 130, 300, 0, t, a=clamp(sa))
            self.say(c, "u_pow", 520, 1186, 24 * clamp(sa), "#CBD5E1", a=clamp(sa))
            kf = e_back(prog(t, T["full5"] - 0.1, T["full5"] + 0.4))
            if kf > 0.01:
                self.say(c, "u_full", 460, 770, 28 * kf, GL, a=clamp(kf))
            beads(c, [(190, 900), (190, 700), (330, 700), (385, 700)], t, n=6, speed=0.45, r=6, col=GOLD, on=prog(t, s("fix4") + 0.3, s("fix4") + 0.8), glow=0.3)
            beads(c, [(547, 700), (633, 700), (633, 826)], t, n=5, speed=0.45, r=6, col=GOLD, on=prog(t, s("fix4") + 0.3, s("fix4") + 0.8), glow=0.3)
            beads(c, [(700, 900), (790, 900)], t, n=3, speed=0.45, r=6, col=GOLD, on=prog(t, s("fix4") + 0.3, s("fix4") + 0.8), glow=0.3)
        # --- the eye of the switch in fix3
        if ph == "fix3":
            ke = e_back(prog(t, T["watch"] - 0.2, T["watch"] + 0.3))
            eye_icon(c, 560, 842, 0.7 * ke, a=clamp(ke * 1.5), look=-1.0)
            if 0.0 < prog(t, T["dies3"], T["dies3"] + 0.7) < 1.0:
                u = prog(t, T["dies3"], T["dies3"] + 0.7)
                c.drawCircle(700, 900, lerp(30, 110, e_out(u)), P(GL, 0.8 * (1 - u), stroke=6))
        self._end(c)

    def ui_circuit(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("batc", s("fix1") + 0.1, CYAN, 46), ("upsc", T["ups1"] - 0.3, GOLD, 44)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "break2":
            self.seq([("onec", s("break2") + 0.1, CYAN, 44), ("backc", T["wall2"] - 0.25, WARN, 42)], s("fix2") - 0.1)
            self.badge("alert", T["forth2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["forth2"], 1.0)
        elif ph == "fix2":
            self.seq([("invc", s("fix2") + 0.1, CYAN, 44), ("chgc", T["chg"] - 0.25, GOLD, 44)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        elif ph == "break3":
            self.seq([("slowc", s("break3") + 0.1, CYAN, 46), ("darkc", T["dark3"] - 0.4, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["dark3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["dark3"], 1.0)
        elif ph == "fix3":
            self.seq([("watchc", s("fix3") + 0.1, CYAN, 44), ("movec", T["dies3"] - 0.3, GOLD, 42)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)
        elif ph == "break4":
            self.seq([("fastc", s("break4") + 0.1, CYAN, 46), ("gapc", T["gap4"] - 0.4, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["gap4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["gap4"], 1.0)
        else:
            self.seq([("onlc", s("fix4") + 0.1, CYAN, 40), ("fullc", T["full5"] - 0.3, GOOD, 44)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        x1, x2 = (300, 780) if not self.rtl else (780, 300)
        k1 = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        if k1 > 0.01:                                                      # a battery that drains over fifteen minutes
            lev = 1.0 - 0.9 * prog(t, T["s1"], T["s1"] + 5.0)
            battery(c, x1, 830, 360 * k1, 180 * k1, lev, a=clamp(k1 * 1.5), glow=0.8)
            self.say(c, "u_min", x1, 1010, 38 * k1, "#E2E8F0", a=clamp(k1))
        k2 = e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.4))
        if k2 > 0.01:                                                      # save, then shut down
            floppy(c, x2, 810, 1.7 * k2, a=clamp(k2 * 1.5))
            self.say(c, "u_save", x2, 1010, 38 * k2, "#E2E8F0", a=clamp(k2))
            kk = e_back(prog(t, T["s2"] + 0.6, T["s2"] + 1.0))
            check_mark(c, x2 + 100, 920, clamp(kk), 1.0, size=30, lw=14)
        c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        bl = prog(t, T["black8"] - 0.1, T["black8"] + 0.3)
        self._dark(c, bl, (540, 880))
        tm = prog(t, T["time8"], T["save8"])                            # the battery bar runs down until the save
        end = prog(t, T["save8"] + 0.6, T["save8"] + 1.4)
        on = 1.0 - end
        monitor(c, 540, CY, 1.9 * k, a=clamp(k * 1.5), on=on, t=t, check=clamp(prog(t, T["save8"] + 0.15, T["save8"] + 0.5)) * on)
        if on > 0.5 and t < T["save8"] + 0.15:                           # a Save button on the screen
            c.drawRRect(rr(560, 880, 160, 56, 14), P("#16A34A", 0.95 * k))
            self.say(c, "u_save", 640, 918, 30, "#FFFFFF", a=k)
        kc = e_back(prog(t, T["time8"] - 0.2, T["time8"] + 0.3))
        if kc > 0.01:
            lev = 0.28 - 0.26 * tm if end < 0.01 else 0.02
            battery(c, 200, 700, 190, 90, max(0.02, lev), a=clamp(kc * 1.5))
        up = prog(t, T["time8"] + 0.3, T["save8"] - 0.1)
        cx_, cy_ = lerp(900, 640, e_out(up)), lerp(1040, 912, e_out(up))
        if t > T["time8"] and t < T["save8"] + 0.6:
            sc_ = 1.0 - 0.2 * bump(t, T["save8"] - 0.05, T["save8"] + 0.2)
            cursor(c, cx_, cy_, sc_, a=clamp(prog(t, T["time8"], T["time8"] + 0.3)))
        c.restore()
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["time8"] - 0.3, GOOD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["dies0"], sfx.power_down(1.0, 6), -8), (T["dies0"] + 0.5, sfx.ding(), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["power1"], sfx.pop(25), -6)]
        ev += [(T["second1"] + i, sfx.tick(), -10) for i in range(3)]
        ev += [(T["notice1"], sfx.womp(), -10), (T["notice1"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["bat1"], sfx.pop(31), -6), (T["box1"], sfx.clank(420.0, 0.5, 32), -10),
               (T["ups1"], sfx.pop(33), -4), (T["ups1"] + 0.1, sfx.sparkle(0.7, 8, 34), -10), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["one2"], sfx.pop(41), -6), (T["wall2"], sfx.pop(42), -6),
               (T["forth2"], sfx.thunk(43), -6), (T["forth2"] + 0.05, sfx.womp(), -10), (T["forth2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["inv"], sfx.pop(46), -6), (T["turns"], sfx.whirr(0.8, 140.0, 260.0, 47), -14),
               (T["chg"], sfx.pop(48), -6), (T["fills"], sfx.charge_up(0.9), -10), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["sw3"], sfx.pop(51), -6), (T["slow3"], sfx.creak(1.2, 52), -12),
               (T["dark3"], sfx.power_down(0.9, 53), -8), (T["dark3"] + 0.05, sfx.womp(), -10), (T["dark3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["sw4"], sfx.pop(55), -6), (T["watch"], sfx.pop(56), -6),
               (T["dies3"], sfx.snap(57), -4), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 58), -6), (T["fast4"], sfx.pop(59), -6), (T["tiny4"], sfx.tick(), -4),
               (T["gap4"], sfx.thunk(60), -4), (T["gap4"] + 0.05, sfx.womp(), -10), (T["gap4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 61), -6), (T["best5"], sfx.pop(62), -6), (T["batt5"], sfx.pop(63), -6),
               (T["all5"], sfx.hum(1.0, 110.0), -16), (T["full5"], sfx.pop(64), -4), (T["full5"] + 0.1, sfx.sparkle(0.7, 8, 65), -10),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["tuning"], sfx.bell(880.0, 1.0, 0.8), -10)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["batt6"] - 0.2, sfx.power_down(0.8, 96), -10), (T["fast6"], sfx.pop(97), -6),
               (T["feels"], sfx.pop(98), -4), (T["feels"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["s1"] + 0.3 * i, sfx.tick(), -16) for i in range(5)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["black8"], sfx.power_down(0.9, 105), -8), (T["time8"], sfx.pop(106), -6),
               (T["save8"], sfx.click(107), -2), (T["save8"] + 0.15, sfx.ding(), -8), (T["save8"] + 0.7, sfx.power_down(0.8, 108), -10)]
        return ev


NAME = "ups"
EPISODE = Ups
