"""Episode 173 - the car battery (STYLE v4, look 3).  A car starts because of a box of lead and acid: a starter needs a big push of
electricity; the box holds two kinds of lead plate in acid and together they make electricity; one pair of plates, a cell, gives only
about two volts and a car needs twelve, so six cells sit in a row and the volts add up to twelve point six; every start uses the plates
up and both kinds slowly turn into lead sulfate, so the alternator pushes electricity back in and runs the chemistry backwards; a
battery left flat for too long builds up sulfate and cracks the plates, but a start takes under three percent of the charge and the
alternator puts it back; the cold weakens it, about a third at freezing and more than half at minus eighteen Celsius (a motoring
club; the researched entry in kit/series/LINEUP.md).  Made-up car and parts, no brands.

Sets: stage (hook: a car and the box under it; break1: a starter, a box and a "?"; cta: a door closer teaser; closer: the finished
battery), plates (fix1 and reveal: one big cell, two plates in acid, a wire and a lamp), volts (break2: a short 2 V bar against a 12 V
line; fix2: six cells in a row that add up to 12.6 V), cell (break3: the plates turn to sulfate; fix3: the alternator pushes the power
back and the plates clear), flat (break4: a flat battery, a clock and cracks; fix4: a charge gauge that loses 3 percent and gets it
back), stat (two cold columns: a thermometer and a battery that gets weaker), tag (a frosty morning, a car that will not start).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
CELL = (350, 700, 380, 420)                          # the big cell: x, y, w, h
PLX = (CELL[0] + CELL[2] * 0.3, CELL[0] + CELL[2] * 0.72)      # the middles of the two plates
WIRE = [(PLX[0], 742), (PLX[0], 646), (PLX[1], 646), (PLX[1], 742)]


# ---------------------------------------------------------------------------------------------- icons
def car_side(c, x, y, s=1.0, a=1.0, t=0.0, lights=0.0, frost=0.0):
    """A little car from the side, (x, y) = the ground under the middle; 344 wide and 150 tall at s = 1, it faces right."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.Path()
    body.moveTo(-172, -34)
    body.lineTo(-172, -78)
    body.quadTo(-170, -96, -140, -98)
    body.lineTo(-90, -102)
    body.lineTo(-52, -148)
    body.lineTo(70, -148)
    body.lineTo(116, -102)
    body.lineTo(150, -98)
    body.quadTo(172, -94, 172, -70)
    body.lineTo(172, -34)
    body.close()
    c.drawPath(body, lin_paint(0, -150, 0, -34, [mix("#EF4444", "#BAE6FD", frost), mix("#B91C1C", "#7DD3FC", frost)], None, a))
    c.drawPath(body, P("#0F172A", 0.6 * a, stroke=3))
    poly(c, [(-44, -138), (-70, -104), (-6, -104), (-6, -138)], "#BAE6FD", 0.85 * a)
    poly(c, [(8, -138), (8, -104), (100, -104), (66, -138)], "#BAE6FD", 0.85 * a)
    for wx in (-100, 100):
        c.drawCircle(wx, -34, 36, P("#0F172A", a))
        c.drawCircle(wx, -34, 16, P("#94A3B8", a))
    if lights > 0.01:
        add_glow(c, 172, -72, 130 * lights, "#FEF08A", 0.8 * lights * a)
        c.drawCircle(166, -72, 11, P("#FEF9C3", a))
    else:
        c.drawCircle(166, -72, 11, P("#64748B", a))
    if frost > 0.05:
        for i in range(5):
            snowflake(c, -120 + i * 62, -120 - 10 * (i % 2), 12, a=0.9 * frost * a, rot=t * 20 + i * 15)
    c.restore()


def starter_icon(c, x, y, s=1.0, a=1.0, t=0.0, spin=0.0):
    """A starter motor with a small gear on its right end, (x, y) = the middle of the body; 170 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-110, -50, 170, 100, 18), lin_paint(0, -50, 0, 50, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-110, -50, 170, 100, 18), P("#94A3B8", 0.8 * a, stroke=3))
    for i in range(3):
        c.drawLine(-80 + i * 34, -42, -80 + i * 34, 42, P("#0F172A", 0.5 * a, stroke=3))
    c.save()
    c.translate(100, 0)
    c.rotate((t * spin * 360) % 360)
    c.drawCircle(0, 0, 40, P("#CBD5E1", a))
    for k in range(10):
        c.save()
        c.rotate(k * 36)
        c.drawRRect(rr(-7, -54, 14, 18, 3), P("#CBD5E1", a))
        c.restore()
    c.drawCircle(0, 0, 14, P("#475569", a))
    c.restore()
    c.restore()


def alternator_icon(c, x, y, s=1.0, a=1.0, t=0.0, spin=1.0):
    """The engine's generator: a round box with a pulley, (x, y) = the middle; 160 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-80, -80, 160, 160, 40), lin_paint(0, -80, 0, 80, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-80, -80, 160, 160, 40), P("#94A3B8", 0.8 * a, stroke=3))
    for i in range(3):
        c.drawRRect(rr(-58, -58 + i * 24, 116, 10, 5), P("#0F172A", 0.5 * a))
    c.save()
    c.rotate((t * spin * 240) % 360)
    c.drawCircle(0, 0, 46, P("#CBD5E1", a))
    for k in range(6):
        c.save()
        c.rotate(k * 60)
        c.drawLine(0, 0, 0, -38, P("#475569", a, stroke=5))
        c.restore()
    c.drawCircle(0, 0, 10, P("#0F172A", a))
    c.restore()
    c.restore()


def bulb(c, x, y, s=1.0, a=1.0, glow=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    if glow > 0.01:
        add_glow(c, x, y, 140 * s, "#FDE68A", 0.75 * clamp(glow) * a)
    c.drawCircle(x, y, 36 * s, P(mix("#475569", "#FEF08A", clamp(glow)), a))
    c.drawRRect(rr(x - 18 * s, y + 30 * s, 36 * s, 24 * s, 5 * s), P("#94A3B8", a))
    c.drawPath(path_of([(x - 12 * s, y + 28 * s), (x - 12 * s, y - 2 * s), (x - 4 * s, y + 8 * s), (x + 4 * s, y - 6 * s),
                        (x + 12 * s, y + 4 * s), (x + 12 * s, y + 28 * s)]), P("#0B0B0B", 0.8 * a, stroke=3 * s))


def clock(c, x, y, r, t, a=1.0, speed=1.0):
    c.drawCircle(x, y, r, P("#F1F5F9", a))
    c.drawCircle(x, y, r, P("#475569", a, stroke=6))
    for k in range(12):
        ang = math.radians(k * 30)
        c.drawLine(x + math.sin(ang) * r * 0.8, y - math.cos(ang) * r * 0.8, x + math.sin(ang) * r * 0.9, y - math.cos(ang) * r * 0.9,
                   P("#475569", a, stroke=3))
    for ln, sp, w_ in ((0.7, 360.0, 5), (0.5, 30.0, 7)):
        ang = math.radians(t * speed * sp)
        c.drawLine(x, y, x + math.sin(ang) * r * ln, y - math.cos(ang) * r * ln, P("#0F172A", a, stroke=w_))


def gauge(c, x, y, w, h, level, a=1.0):
    """A charge gauge, top-left (x, y), filled from the bottom to level (0..1); green when full, red when empty."""
    c.drawRRect(rr(x + w * 0.3, y - 14, w * 0.4, 16, 5), P("#CBD5E1", a))
    c.drawRRect(rr(x, y, w, h, 16), P("#0B1020", 0.9 * a))
    lv = clamp(level)
    if lv > 0.01:
        c.drawRRect(rr(x + 6, y + 6 + (h - 12) * (1 - lv), w - 12, (h - 12) * lv, 10), lin_paint(0, y, 0, y + h, [mix("#EF4444", "#34D399", lv), mix("#B91C1C", "#059669", lv)], None, a))
    c.drawRRect(rr(x, y, w, h, 16), P("#94A3B8", 0.9 * a, stroke=4))


# ---------------------------------------------------------------------------------------------- the episode
class CarBattery(Room5, Mix, EpisodeV2):
    BUILD_NO = 173
    LOOK = 3
    FIRST_SET = "stage"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "CAR BATTERY", "ar_sa": "بطارية سيارة"}
    EMPH = {"en": ["CAR", "STARTS", "LEAD", "ACID", "PUSH", "BOX", "TWO", "PLATE", "PLATES", "ELECTRICITY", "CELL", "VOLTS", "TWELVE", "SIX",
                   "SULFATE", "ALTERNATOR", "BACKWARDS", "FLAT", "CRACKS", "THREE", "COLD", "THIRD", "HALF", "ENGINE", "FOLLOW", "CONGRATS",
                   "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["سيارتك", "تشتغل", "رصاص", "حمض", "دفعة", "صندوق", "نوعين", "الواح", "كهرباء", "الخلية",
                                                    "فولتين", "اثنا", "ست", "كبريتات", "الدينمو", "بالعكس", "فاضي", "تكسر", "ثلاثة", "البرد",
                                                    "الثلث", "النص", "المحرك", "تابعنا", "مبروك", "بنفسك"]]}
    KEYS = {"ar_sa": {
        ("hook", "CAR"): "سيارتك", ("hook", "STARTS"): "تشتغل", ("hook", "LEAD"): "رصاص", ("hook", "ACID"): "حمض",
        ("break1", "STARTER"): "المحرك", ("break1", "PUSH"): "دفعة", ("break1", "BOX"): "صندوق", ("break1", "HOLD"): "يحفظها",
        ("fix1", "TWO"): "نوعين", ("fix1", "PLATE"): "الواح", ("fix1", "ACID"): "حمض", ("fix1", "ELECTRICITY"): "كهرباء",
        ("break2", "CELL"): "الخلية", ("break2", "TWO"): "فولتين", ("break2", "NEEDS"): "تحتاج", ("break2", "TWELVE"): "اثنا",
        ("fix2", "SIX"): "ست", ("fix2", "ROW"): "ورا", ("fix2", "ADD"): "تصير", ("fix2", "TWELVE"): "اثنا",
        ("break3", "START"): "تشغيل", ("break3", "SLOWLY"): "ببطء", ("break3", "SULFATE"): "كبريتات",
        ("fix3", "ALTERNATOR"): "الدينمو", ("fix3", "BACK"): "يرجع", ("fix3", "BACKWARDS"): "بالعكس",
        ("break4", "FLAT"): "فاضي", ("break4", "LONG"): "طويل", ("break4", "CRACKS"): "تكسر",
        ("fix4", "THREE"): "ثلاثة", ("fix4", "CHARGE"): "الشحنة", ("fix4", "PUTS"): "يعوضها",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "DOOR"): "ذراع",
        ("reveal", "BOX"): "صندوق", ("reveal", "PLATES"): "الواح", ("reveal", "CHEMISTRY"): "الكيمياء", ("reveal", "ELECTRICITY"): "كهرباء",
        ("stat", "COLD"): "البرد", ("stat", "THIRD"): "الثلث", ("stat", "HALF"): "ثمانية",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ENGINE"): "المحرك", ("tag", "COLD"): "بارد"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a door closer"),
                   "stat": [("33%", "WEAKER AT FREEZING"), ("50%+", "WEAKER AT -18 C")],
                   "L": {"name": "CAR BATTERY", "hookc": "YOUR CAR STARTS ON LEAD AND ACID", "stc": "A STARTER NEEDS A BIG PUSH OF POWER",
                         "whyc": "HOW CAN A BOX OF LEAD HOLD IT?",
                         "platec": "TWO KINDS OF LEAD PLATE IN ACID", "elecc": "TOGETHER THEY MAKE ELECTRICITY",
                         "cellc": "ONE CELL GIVES ONLY ABOUT 2 VOLTS", "needc": "A CAR NEEDS 12",
                         "rowc": "SIX CELLS SIT IN A ROW", "addc": "THE VOLTS ADD UP TO 12.6",
                         "usec": "EVERY START USES THE PLATES UP", "sulfc": "THEY TURN INTO LEAD SULFATE",
                         "altc": "THE ALTERNATOR PUSHES POWER BACK IN", "revc": "THE CHEMISTRY RUNS BACKWARDS",
                         "flatc": "LEFT FLAT FOR TOO LONG", "crackc": "SULFATE CRACKS THE PLATES",
                         "underc": "A START TAKES UNDER 3% OF THE CHARGE", "putc": "THE ALTERNATOR PUTS IT BACK",
                         "rv1": "LEAD PLATES IN ACID", "rv2": "CHEMISTRY BECOMES ELECTRICITY",
                         "tag1": "IT CAN START AN ENGINE", "tag2": "BUT NOT A COLD MORNING",
                         "u_lead": "LEAD", "u_dio": "LEAD DIOXIDE", "u_acid": "ACID", "u_starter": "STARTER", "u_alt": "ALTERNATOR",
                         "u_v2": "2 V", "u_v12": "12 V", "u_v126": "12.6 V", "u_cell": "CELL", "u_sulf": "LEAD SULFATE", "u_under": "UNDER 3%",
                         "u_charge": "CHARGE", "u_c0": "0 C", "u_c18": "-18 C", "u_zzz": "CLICK... CLICK...", "u_box": "A BOX OF LEAD"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: ذراع الباب"),
                      "stat": [("33", "بالمية أضعف عند التجمّد"), ("50", "بالمية وأكثر عند 18 تحت الصفر")],
                      "L": {"name": "بطارية سيارة", "hookc": "سيارتك تشتغل برصاص وحمض", "stc": "المحرك يحتاج دفعة كهرباء قوية",
                            "whyc": "كيف صندوق رصاص يحفظها؟",
                            "platec": "نوعين من ألواح الرصاص في حمض", "elecc": "مع بعض يسوّون كهرباء",
                            "cellc": "الخلية الوحدة تعطي فولتين", "needc": "والسيارة تحتاج 12",
                            "rowc": "ست خلايا ورا بعض", "addc": "والفولتات تصير 12.6",
                            "usec": "كل تشغيل يستهلك الألواح", "sulfc": "وتتحول لكبريتات الرصاص",
                            "altc": "الدينمو يرجّع الكهرباء", "revc": "والتفاعل يمشي بالعكس",
                            "flatc": "لو ظل فاضي وقت طويل", "crackc": "الكبريتات تكسر الألواح",
                            "underc": "التشغيل ياخذ أقل من 3 بالمية", "putc": "والدينمو يعوّضها",
                            "rv1": "ألواح رصاص في حمض", "rv2": "تحوّل الكيمياء لكهرباء",
                            "tag1": "تشغّل المحرك", "tag2": "بس ما تشغّل صباح بارد",
                            "u_lead": "رصاص", "u_dio": "ثاني أكسيد الرصاص", "u_acid": "حمض", "u_starter": "المحرك", "u_alt": "الدينمو",
                            "u_v2": "2 فولت", "u_v12": "12 فولت", "u_v126": "12.6 فولت", "u_cell": "خلية", "u_sulf": "كبريتات الرصاص",
                            "u_under": "أقل من 3 بالمية", "u_charge": "الشحنة", "u_c0": "صفر", "u_c18": "18 تحت الصفر", "u_zzz": "تك... تك...",
                            "u_box": "صندوق رصاص"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "car0": ("hook", "CAR", 0.05), "st0": ("hook", "STARTS", 0.25), "lead0": ("hook", "LEAD", 0.7), "acid0": ("hook", "ACID", 0.92),
            "stt1": ("break1", "STARTER", 0.1), "push1": ("break1", "PUSH", 0.35), "box1": ("break1", "BOX", 0.7), "hold1": ("break1", "HOLD", 0.95),
            "two2": ("fix1", "TWO", 0.2), "plate2": ("fix1", "PLATE", 0.4), "acid2": ("fix1", "ACID", 0.6), "elec2": ("fix1", "ELECTRICITY", 0.9),
            "cell3": ("break2", "CELL", 0.3), "two3": ("break2", "TWO", 0.55), "need3": ("break2", "NEEDS", 0.8), "twelve3": ("break2", "TWELVE", 0.92),
            "six4": ("fix2", "SIX", 0.15), "row4": ("fix2", "ROW", 0.45), "add4": ("fix2", "ADD", 0.7), "twelve4": ("fix2", "TWELVE", 0.9),
            "start5": ("break3", "START", 0.2), "slow5": ("break3", "SLOWLY", 0.65), "sulf5": ("break3", "SULFATE", 0.92),
            "alt6": ("fix3", "ALTERNATOR", 0.3), "back6": ("fix3", "BACK", 0.6), "rev6": ("fix3", "BACKWARDS", 0.92),
            "flat7": ("break4", "FLAT", 0.25), "long7": ("break4", "LONG", 0.5), "crack7": ("break4", "CRACKS", 0.88),
            "three8": ("fix4", "THREE", 0.3), "charge8": ("fix4", "CHARGE", 0.55), "puts8": ("fix4", "PUTS", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "door": ("cta", "DOOR", 0.9),
            "box9": ("reveal", "BOX", 0.1), "plates9": ("reveal", "PLATES", 0.45), "chem9": ("reveal", "CHEMISTRY", 0.7), "elec9": ("reveal", "ELECTRICITY", 0.9),
            "cold10": ("stat", "COLD", 0.05), "s1": ("stat", "THIRD", 0.45), "s2": ("stat", "HALF", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "eng11": ("tag", "ENGINE", 0.45), "cold11": ("tag", "COLD", 0.9)}
        self.anchors(spec)
        chain(T, ["car0", "st0", "lead0", "acid0"], 0.4)
        chain(T, ["stt1", "push1", "box1", "hold1"], 0.4)
        chain(T, ["two2", "plate2", "acid2", "elec2"], 0.4)
        chain(T, ["cell3", "two3", "need3", "twelve3"], 0.4)
        chain(T, ["six4", "row4", "add4", "twelve4"], 0.4)
        chain(T, ["start5", "slow5", "sulf5"], 0.5)
        chain(T, ["alt6", "back6", "rev6"], 0.5)
        chain(T, ["flat7", "long7", "crack7"], 0.5)
        chain(T, ["three8", "charge8", "puts8"], 0.5)
        chain(T, ["box9", "plates9", "chem9", "elec9"], 0.4)
        chain(T, ["eng11", "cold11"], 0.6)
        T["fix1end"] = min(T["elec2"] + 1.4, s("break2") - 0.5)
        T["fix2end"] = min(T["twelve4"] + 1.4, s("break3") - 0.5)
        T["fix3end"] = min(T["rev6"] + 1.3, s("break4") - 0.5)
        T["fix4end"] = min(T["puts8"] + 1.2, e("fix4") - 0.2)
        T["s1"] = max(T["s1"], s("stat") + 0.9)
        T["s2"] = max(T["s2"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "stage", 1), ("fix1", "plates", -1), ("break2", "volts", 1), ("break3", "cell", -1), ("break4", "flat", 1),
                           ("cta", "stage", -1), ("reveal", "plates", 1), ("stat", "stat", -1), ("closer", "stage", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["hold1"], T["fix1end"]), (T["twelve3"], T["fix2end"]), (T["sulf5"], T["fix3end"]), (T["crack7"], T["fix4end"])]
        self.shakes = [(T["hold1"] - 0.1, 0.3, 5), (T["elec2"], 0.3, 4), (T["twelve3"] - 0.1, 0.3, 5), (T["twelve4"], 0.3, 4),
                       (T["sulf5"] - 0.1, 0.3, 5), (T["rev6"], 0.3, 4), (T["crack7"] - 0.1, 0.3, 5), (T["puts8"], 0.3, 4),
                       (T["elec9"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["cold11"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ pieces shared by sets
    def _wire(self, c, t, k=1.0, flow=0.0, back=False, a=1.0):
        """The wire from one plate to the other (over the lamp); flow 0..1 = how fast the charges run; back = they run the other way."""
        pts = WIRE[::-1] if back else WIRE
        c.drawPath(path_of(WIRE), P("#0B0B0B", 0.6 * a, stroke=14))
        c.drawPath(path_of(WIRE), P("#CBD5E1", a, stroke=8))
        if flow > 0.02:
            beads(c, pts, t, n=8, speed=0.5, r=7, col=GOLD, a=a, on=flow, glow=0.5)

    def _bigcell(self, c, t, a=1.0, sulf=0.0, crack=0.0, bub=0.0):
        cell(c, *CELL, a=a, sulf=sulf, crack=crack, bub=bub, t=t)

    # ------------------------------------------------------------------ set: stage (hook, break1, cta, closer)
    def draw_stage(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "cta", "closer"))
        self._room(c, t)
        self._clip(c)
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.1, s("hook") + 0.4))
            ks = prog(t, T["st0"], T["st0"] + 0.4)
            shake = 3 * math.sin(t * 55) * ks * (1 - prog(t, T["st0"] + 1.2, T["st0"] + 1.6))
            car_side(c, 540 + shake, 800, 1.15 * k, a=clamp(k * 1.5), t=t, lights=ks)
            battery_icon(c, 540, CY + 20, 1.0 * k, a=clamp(k * 1.5), t=t, glow=ks, bub=ks)
            for bx_ in (250, 830):
                bolt(c, bx_, 850, 1.1 * ks * (1 + 0.15 * math.sin(t * 9 + bx_)), a=clamp(ks * 1.4))
            kl = e_back(prog(t, T["lead0"] - 0.1, T["lead0"] + 0.4))
            self.say(c, "u_lead", 250, 960, 34 * clamp(kl), "#CBD5E1", a=clamp(kl))
            ka = e_back(prog(t, T["acid0"] - 0.1, T["acid0"] + 0.4))
            self.say(c, "u_acid", 830, 960, 34 * clamp(ka), "#D9F99D", a=clamp(ka))
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4))
            kp = prog(t, T["push1"] - 0.1, T["push1"] + 0.4)
            starter_icon(c, 290, 880, 1.2 * k, a=clamp(k * 1.5), t=t, spin=kp * 1.5)
            self.say(c, "u_starter", 290, 1010, 30 * clamp(k), "#CBD5E1", a=clamp(k))
            kb = e_back(prog(t, T["box1"] - 0.1, T["box1"] + 0.4))
            c.drawRRect(rr(660, 820, 280, 200, 16), P("#1E293B", clamp(kb)))
            c.drawRRect(rr(660, 820, 280, 200, 16), P("#94A3B8", 0.8 * clamp(kb), stroke=4))
            c.drawRRect(rr(700, 796, 50, 24, 6), P("#CBD5E1", clamp(kb)))
            c.drawRRect(rr(850, 796, 50, 24, 6), P("#CBD5E1", clamp(kb)))
            self.say(c, "u_box", 800, 930, 30 * clamp(kb), "#CBD5E1", a=clamp(kb))
            wire = [(660, 920), (560, 920), (440, 880)]
            if kp > 0.01:
                c.drawPath(path_of(wire), P("#0B0B0B", 0.6, stroke=14))
                c.drawPath(path_of(wire), P("#CBD5E1", 1.0, stroke=8))
                beads(c, wire, t, n=6, speed=0.8, r=7, col=GOLD, a=1.0, on=kp, glow=0.5)
                bolt(c, 290, 790, 1.1 * kp * (1 + 0.12 * math.sin(t * 9)), a=clamp(kp * 1.4))
            self.q(c, t, T["hold1"], 800, 740, 170)
        elif ph == "cta":
            k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
            door_front(c, 540, CY - 4, 1.0 * k, a=clamp(k * 1.5), ang=prog(t, s("cta") + 0.2, s("cta") + 1.4) * 55 * (1 - prog(t, T["door"] - 0.2, T["door"] + 1.0)))
            for i in range(3):                                              # a ping from the door: a teaser for the next build
                u = prog(t, T["door"] - 0.1 + 0.28 * i, T["door"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 880, lerp(80, 360, e_out(u)), P(GOLD, 0.8 * (1 - u), stroke=6))
        else:                                                               # closer: the finished battery
            battery_icon(c, 540, CY - 4, 1.75, a=1.0, t=t, glow=0.45, bub=1.0)
            for dx, dy, ss_, ph_ in ((-420, -120, 1.0, 0.0), (400, -150, 0.8, 1.7), (-380, 160, 0.7, 3.1), (430, 150, 0.9, 2.2)):
                star4(c, 540 + dx, 760 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_stage(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 44)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("stc", s("break1") + 0.1, ORG, 42), ("whyc", T["box1"] - 0.2, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["hold1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["hold1"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: plates (fix1, reveal)
    def draw_plates(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix1", "reveal"))
        self._room(c, t, floor=False, wall=("#1F3B2E", "#10241B"))
        self._clip(c)
        if ph == "fix1":
            kc = e_back(prog(t, s("fix1") - 0.1, s("fix1") + 0.4))
            t_el, t_plate, t_acid = T["elec2"], T["plate2"], T["acid2"]
        else:
            kc = 1.0
            t_el, t_plate, t_acid = T["elec9"], T["plates9"], T["chem9"]
        self._bigcell(c, t, a=clamp(kc * 1.5), bub=prog(t, t_acid, t_acid + 0.5))
        kw = prog(t, t_el - 0.3, t_el + 0.3)
        self._wire(c, t, a=clamp(kc), flow=kw)
        bulb(c, (PLX[0] + PLX[1]) / 2, 640, 0.85 * clamp(kc), a=clamp(kc * 1.5), glow=kw)
        kp = e_back(prog(t, t_plate - 0.1, t_plate + 0.4))
        self.say(c, "u_lead", PLX[0] - 120, 1160, 30 * clamp(kp), "#CBD5E1", a=clamp(kp))
        self.say(c, "u_dio", PLX[1] + 130, 1160, 28 * clamp(kp), "#FDBA74", a=clamp(kp))
        ka = e_back(prog(t, t_acid - 0.1, t_acid + 0.4))
        self.say(c, "u_acid", 880, 900, 34 * clamp(ka), "#D9F99D", a=clamp(ka))
        self._end(c)

    def ui_plates(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("platec", s("fix1") + 0.1, CYAN, 42), ("elecc", T["elec2"] - 0.5, GOLD, 44)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46), ("rv2", T["chem9"] - 0.25, GOLD, 44)], s("stat") - 0.1)
            self.badge("check", T["elec9"] + 1.0, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: volts (break2, fix2)
    def draw_volts(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1F3B2E", "#10241B"))
        self._clip(c)
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.4))
            kc = e_back(prog(t, T["cell3"] - 0.1, T["cell3"] + 0.4))
            cell(c, 110, 740, 230, 330, a=clamp(kc), t=t, bub=1.0)
            self.say(c, "u_cell", 225, 1120, 30 * clamp(kc), "#CBD5E1", a=clamp(kc))
            # the bar: one cell gives about 2 V; the line shows the 12 V a car needs
            kb = prog(t, T["two3"] - 0.1, T["two3"] + 0.5)
            c.drawRRect(rr(470, 700, 500, 400, 16), P("#0B1020", 0.85 * clamp(k)))
            c.drawRRect(rr(560, 1090 - 63 * kb, 110, 63 * kb, 8), lin_paint(0, 1030, 0, 1090, [GOLD, "#B45309"], None, 0.95))
            self.say(c, "u_v2", 615, 1060 - 63 * kb - 20, 30 * clamp(kb), GOLD, a=clamp(kb))
            kn = prog(t, T["need3"] - 0.1, T["need3"] + 0.4)
            if kn > 0.01:
                yl = 1090 - 31.7 * 12
                c.drawLine(490, yl, 490 + 460 * kn, yl, P(RL, 0.95, stroke=6))
                self.say(c, "u_v12", 820, yl - 18, 34 * clamp(kn), "#FCA5A5", a=clamp(kn))
            kx = e_back(prog(t, T["twelve3"] - 0.1, T["twelve3"] + 0.35))
            xmark(c, 800, 880, clamp(kx), 1.0, size=44, lw=16)
        else:
            k = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.4))
            n_on = 0
            for i in range(6):
                tc = lerp(T["six4"], T["row4"] + 0.8, i / 5.0)
                kc = e_back(prog(t, tc - 0.1, tc + 0.35))
                if kc > 0.5:
                    n_on += 1
                cell(c, 80 + i * 150, 700, 130, 250, a=clamp(kc * 1.5), t=t + i * 0.3, bub=1.0)
                if i < 5:
                    c.drawRRect(rr(80 + i * 150 + 128, 790, 24, 14, 5), P("#CBD5E1", clamp(kc)))
            kb = prog(t, T["add4"] - 0.2, T["twelve4"] + 0.3)
            c.drawRRect(rr(90, 1010, 900, 56, 14), P("#0B1020", 0.9 * clamp(k)))
            fill = 900 * (12.6 / 12.6) * kb
            c.drawRRect(rr(94, 1014, max(0.0, fill - 8), 48, 10), lin_paint(94, 0, 986, 0, [GOLD, "#F59E0B"], None, 0.95))
            c.drawRRect(rr(90, 1010, 900, 56, 14), P("#94A3B8", 0.8 * clamp(k), stroke=3))
            self.say(c, "u_v126", 540, 985, 44 * clamp(kb), GOLD, a=clamp(kb))
            kc2 = e_back(prog(t, T["twelve4"] + 0.4, T["twelve4"] + 0.85))
            check_mark(c, 940, 960, clamp(kc2), 1.0, size=26, lw=12)
        self._end(c)

    def ui_volts(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("cellc", s("break2") + 0.1, CYAN, 42), ("needc", T["need3"] - 0.2, WARN, 48)], s("fix2") - 0.1)
            self.badge("alert", T["twelve3"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["twelve3"], 1.0)
        else:
            self.seq([("rowc", s("fix2") + 0.1, CYAN, 46), ("addc", T["add4"] - 0.3, GOLD, 46)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: cell (break3, fix3)
    def draw_cell(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1F3B2E", "#10241B"))
        self._clip(c)
        if ph == "break3":
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
            sulf = prog(t, T["start5"], T["sulf5"] + 0.4)
            self._bigcell(c, t, a=clamp(k * 1.5), sulf=sulf, bub=1.0 - 0.7 * sulf)
            self._wire(c, t, a=clamp(k), flow=1.0 - sulf)
            bulb(c, (PLX[0] + PLX[1]) / 2, 640, 0.85 * clamp(k), a=clamp(k * 1.5), glow=1.0 - sulf)
            ks = e_back(prog(t, T["sulf5"] - 0.1, T["sulf5"] + 0.4))
            self.say(c, "u_sulf", 540, 1160, 34 * clamp(ks), "#E2E8F0", a=clamp(ks))
        else:
            k = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.4))
            ka = e_back(prog(t, T["alt6"] - 0.1, T["alt6"] + 0.4))
            clear = prog(t, T["back6"], T["rev6"] + 0.5)
            self._bigcell(c, t, a=clamp(k * 1.5), sulf=1.0 - clear, bub=clear)
            self._wire(c, t, a=clamp(k), flow=prog(t, T["alt6"], T["alt6"] + 0.4), back=True)
            alternator_icon(c, 190, 930, 1.0 * ka, a=clamp(ka * 1.5), t=t, spin=1.0)
            self.say(c, "u_alt", 190, 1060, 28 * clamp(ka), "#CBD5E1", a=clamp(ka))
            if ka > 0.5:
                feed = [(260, 930), (260, 646), (PLX[0], 646)]
                c.drawPath(path_of(feed), P("#0B0B0B", 0.6, stroke=14))
                c.drawPath(path_of(feed), P("#CBD5E1", 1.0, stroke=8))
                beads(c, feed, t, n=6, speed=0.6, r=7, col=GL, a=1.0, on=prog(t, T["alt6"], T["alt6"] + 0.4), glow=0.5)
            kr = e_back(prog(t, T["rev6"] - 0.1, T["rev6"] + 0.4))
            if kr > 0.01:                                                   # a circular arrow: the chemistry runs backwards
                c.drawArc(R(830, 800, 120, 120), 40, 280, False, P(GOLD, clamp(kr), stroke=10))
                poly(c, [(950, 838), (947, 812), (925, 830)], GOLD, clamp(kr))
        self._end(c)

    def ui_cell(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("usec", s("break3") + 0.1, CYAN, 44), ("sulfc", T["sulf5"] - 0.4, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["sulf5"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["sulf5"], 1.0)
        else:
            self.seq([("altc", s("fix3") + 0.1, CYAN, 42), ("revc", T["rev6"] - 0.3, GOLD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: flat (break4, fix4)
    def draw_flat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1F3B2E", "#10241B"))
        self._clip(c)
        if ph == "break4":
            k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.4))
            crack = prog(t, T["long7"], T["crack7"] + 0.5)
            self._bigcell(c, t, a=clamp(k * 1.5), sulf=1.0, crack=crack, bub=0.0)
            kf = e_back(prog(t, T["flat7"] - 0.1, T["flat7"] + 0.4))
            gauge(c, 120, 720, 130, 400, 0.04 if kf > 0.5 else 0.5, a=clamp(kf))
            self.say(c, "u_charge", 185, 1160, 26 * clamp(kf), "#CBD5E1", a=clamp(kf))
            kl = e_back(prog(t, T["long7"] - 0.1, T["long7"] + 0.4))
            clock(c, 880, 820, 85 * clamp(kl), t, a=clamp(kl), speed=1.0 + 3 * kl)
            kx = e_back(prog(t, T["crack7"] - 0.1, T["crack7"] + 0.35))
            xmark(c, 540, 900, clamp(kx), 1.0, size=60, lw=20)
        else:
            k = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.4))
            self._bigcell(c, t, a=clamp(k * 1.5), sulf=0.0, crack=0.0, bub=1.0)
            lev = 1.0 - 0.06 * prog(t, T["three8"] - 0.1, T["three8"] + 0.3) + 0.06 * prog(t, T["puts8"] - 0.1, T["puts8"] + 0.6)
            gauge(c, 120, 720, 130, 400, clamp(lev), a=clamp(k))
            self.say(c, "u_charge", 185, 1160, 26 * clamp(k), "#CBD5E1", a=clamp(k))
            ku = e_back(prog(t, T["three8"] - 0.1, T["three8"] + 0.4))
            self.say(c, "u_under", 880, 800, 34 * clamp(ku), "#FCA5A5", a=clamp(ku))
            kp = e_back(prog(t, T["puts8"] - 0.1, T["puts8"] + 0.4))
            alternator_icon(c, 880, 960, 0.8 * kp, a=clamp(kp * 1.5), t=t)
            if kp > 0.3:
                arrow_path(c, [(790, 960), (270, 960), (270, 900)], prog(t, T["puts8"], T["puts8"] + 0.7), GL, 0.95, w=9, head=24, dash=(22, 14), t=t)
        self._end(c)

    def ui_flat(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("flatc", s("break4") + 0.1, CYAN, 46), ("crackc", T["crack7"] - 0.4, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["crack7"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["crack7"], 1.0)
        else:
            self.seq([("underc", s("fix4") + 0.1, CYAN, 42), ("putc", T["puts8"] - 0.3, GOOD, 46)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat")
        x1, x2 = (300, 780) if not self.rtl else (780, 300)
        for x, key, kk, strength, th, lab in ((x1, "s1", T["s1"], 0.65, 0.35, "u_c0"), (x2, "s2", T["s2"], 0.4, 0.1, "u_c18")):
            k = e_back(prog(t, kk - 0.1, kk + 0.4))
            if k <= 0.01:
                continue
            c.drawRRect(rr(x - 190, 700, 380, 440, 18), P("#0B1020", 0.85 * clamp(k)))
            thermo(c, x - 120, 1040, 260, th, a=clamp(k))
            snowflake(c, x - 120, 740, 22 * k, a=0.9 * clamp(k), rot=t * 40)
            battery_icon(c, x + 50, 960, 0.5 * k, a=clamp(k * 1.5), t=t, glow=strength * 0.5)
            c.drawRRect(rr(x - 40, 990, 180, 26, 8), P("#0F172A", 0.9 * clamp(k)))
            c.drawRRect(rr(x - 36, 994, 172 * strength * clamp(k), 18, 6), P(mix("#EF4444", "#34D399", strength), 0.95))
            self.say(c, lab, x, 1090, 26, "#BAE6FD", a=clamp(k))
        self._end(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "tag", light=(540, 780), stars=0.6)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E3A5F", "#9CC9E8"], None, 0.9))
        add_glow(c, 800, 700, 200, "#E0F2FE", 0.45)
        c.drawCircle(800, 700, 50, P("#F1F5F9", 0.9))
        c.drawRect(R(50, 1080, 980, 120), P("#E2E8F0", 1.0))
        cold = prog(t, T["cold11"] - 0.2, T["cold11"] + 0.8)
        ke = prog(t, T["eng11"] - 0.1, T["eng11"] + 0.4)
        car_side(c, 380, 1090, 1.1 * k, a=clamp(k * 1.5), t=t, lights=ke * (1 - cold), frost=cold)
        battery_icon(c, 790, 1090, 0.7 * k, a=clamp(k * 1.5), t=t, glow=ke * (1 - cold), bub=ke * (1 - cold))
        if cold > 0.05:
            for i in range(9):
                u = (t * 0.25 + i * 0.37) % 1.0
                snowflake(c, 120 + i * 100 + 20 * math.sin(t + i), 600 + 480 * u, 14 + 6 * (i % 3), a=0.8 * cold, rot=t * 30 + i * 20)
            self.say(c, "u_zzz", 540, 760, 40 * clamp(cold), "#0F172A", a=clamp(cold))
            xmark(c, 790, 930, clamp(e_back(cold)), 1.0, size=48, lw=18)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["cold11"] - 0.3, CYAN, 46)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["st0"], sfx.thunk(5), -6), (T["st0"] + 0.1, sfx.whirr(0.8, 120.0, 300.0, 6), -10),
              (T["lead0"], sfx.pop(7), -8), (T["acid0"], sfx.pop(8), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["stt1"], sfx.pop(25), -6), (T["push1"], sfx.whirr(0.8, 100.0, 300.0, 26), -10),
               (T["box1"], sfx.pop(27), -6), (T["hold1"], sfx.womp(), -10), (T["hold1"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["two2"], sfx.pop(31), -6), (T["plate2"], sfx.pop(32), -6),
               (T["acid2"], sfx.pop(33), -6), (T["elec2"], sfx.sparkle(0.9, 8, 34), -6), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["cell3"], sfx.pop(41), -6), (T["two3"], sfx.pop(42), -6),
               (T["need3"], sfx.pop(43), -6), (T["twelve3"], sfx.womp(), -10), (T["twelve3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6)]
        ev += [(lerp(T["six4"], T["row4"] + 0.8, i / 5.0), sfx.pop(46 + i), -8) for i in range(6)]
        ev += [(T["add4"], sfx.pop(52), -6), (T["twelve4"], sfx.sparkle(0.8, 8, 53), -8), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["start5"], sfx.pop(55), -6), (T["slow5"], sfx.buzz(0.4), -10),
               (T["sulf5"], sfx.womp(), -10), (T["sulf5"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 56), -6), (T["alt6"], sfx.whirr(0.9, 100.0, 260.0, 57), -10), (T["back6"], sfx.pop(58), -6),
               (T["rev6"], sfx.sparkle(0.8, 8, 59), -8), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["flat7"], sfx.pop(61), -6), (T["long7"], sfx.click(62), -4),
               (T["crack7"], sfx.clank(500.0, 0.5, 63), -4), (T["crack7"] + 0.05, sfx.womp(), -10), (T["crack7"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["three8"], sfx.pop(65), -6), (T["charge8"], sfx.pop(66), -6),
               (T["puts8"], sfx.whirr(0.8, 100.0, 260.0, 67), -10), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["door"], sfx.clank(300.0, 0.4, 94), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["box9"], sfx.pop(96), -6), (T["plates9"], sfx.pop(97), -6),
               (T["chem9"], sfx.pop(98), -6), (T["elec9"], sfx.sparkle(0.9, 8, 99), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["eng11"], sfx.whirr(0.7, 120.0, 300.0, 105), -8), (T["cold11"], sfx.buzz(0.4), -8),
               (T["cold11"] + 0.1, sfx.womp(), -10), (T["cold11"] + 0.8, sfx.click(106), -6), (T["cold11"] + 1.4, sfx.click(107), -6)]
        return ev


NAME = "carbattery"
EPISODE = CarBattery
