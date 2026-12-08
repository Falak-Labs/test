"""Episode 171 - the tuning fork (STYLE v4, look 3).  A fork rings one steady note because steel rings the same note every time; the
U shape gives two prongs that swing apart and together, so where they join it hardly moves and you can hold it; a struck bar also
rings with higher notes that muddy the sound, in a fork they fade much faster and leave one pure note; in open air the two prongs
push the air in opposite ways and cancel, so it is almost silent until the stem is pressed on a table that pushes much more air;
the first higher note is about six times higher; the fork was invented in 1711 (the researched entry in kit/series/LINEUP.md).
Made-up room and parts, no brands.

Sets: stage (hook: a fork almost silent in the air, loud on a table; break1: one steady note and a "?" at the U; cta: a swamp cooler
teaser; closer: the finished fork), steel (fix1: steel rings the same note every time), hold (break2: a hand stops a bar shaking;
fix2 and reveal: a fork with two prongs and a still spot to hold), waves (break3: a struck bar rings with higher notes, a muddy
line; fix3: the higher notes fade, one pure note), air (break4: two prongs, two opposite lines that add up to nothing; fix4: the
stem on a table, a big loud line), stat (a note six times higher, 1711), tag (a song crossed out, one note left).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
PANEL = (50, 560, 980, 640)
CY = 1090            # the top of the table


# ---------------------------------------------------------------------------------------------- icons
def bar_steel(c, x0, x1, y, amp, t, freq, a=1.0, w=36, col="#94A3B8"):
    """A steel bar bending in its first mode (amp = pixels at the middle); returns nothing."""
    if a <= 0.01:
        return
    n = 36
    pts = []
    for i in range(n + 1):
        u = i / n
        pts.append((lerp(x0, x1, u), y - amp * math.sin(math.pi * u) * math.sin(t * freq)))
    p = path_of(pts)
    c.drawPath(p, P("#0B0B0B", 0.45 * a, stroke=w + 6))
    c.drawPath(p, P(col, a, stroke=w))
    c.drawPath(path_of([(px, py - w * 0.28) for px, py in pts]), P("#E2E8F0", 0.7 * a, stroke=w * 0.22))


def mallet(c, x, y, ang, a=1.0):
    """A small hammer whose head is at (x, y); ang = degrees from vertical (the handle goes up and to the right)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawRRect(rr(-8, -200, 16, 190, 6), P("#A16207", a))
    c.drawRRect(rr(-30, -30, 60, 40, 10), P("#475569", a))
    c.restore()


def table_top(c, x0, x1, y, a=1.0, glow=0.0):
    c.drawRRect(rr(x0, y, x1 - x0, 34, 8), P("#8B6B4F", a))
    c.drawRect(R(x0 + 30, y + 30, 24, 70), P("#5A4636", a))
    c.drawRect(R(x1 - 54, y + 30, 24, 70), P("#5A4636", a))
    if glow > 0.01:
        add_glow(c, (x0 + x1) / 2, y, (x1 - x0) * 0.6, GOLD, 0.35 * glow * a)


def cooler_icon(c, x, y, s=1.0, a=1.0, t=0.0):
    """A little swamp cooler (a box with a wet pad, a fan and a water tank); (x, y) = on the floor under the middle."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-130, -250, 260, 250, 18), lin_paint(0, -250, 0, 0, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-130, -250, 260, 250, 18), P("#94A3B8", 0.8 * a, stroke=3))
    for i in range(5):                                                   # the louvres
        c.drawRRect(rr(-104, -226 + i * 20, 208, 9, 4), P("#0F172A", 0.8 * a))
    c.drawCircle(0, -108, 62, P("#0B1020", a))
    for k in range(3):
        c.save()
        c.translate(0, -108)
        c.rotate(t * 300 + k * 120)
        bl = skia.Path()
        bl.moveTo(0, 0)
        bl.cubicTo(14, -20, 50, -30, 52, -4)
        bl.cubicTo(40, 8, 12, 12, 0, 0)
        c.drawPath(bl, P("#CBD5E1", a))
        c.restore()
    c.drawRRect(rr(-110, -42, 220, 30, 8), P("#38BDF8", 0.55 * a))
    for i in range(3):
        u = (t * 1.3 + i / 3.0) % 1.0
        c.drawCircle(-60 + i * 60, -30 + 40 * u, 7, P("#38BDF8", a * (1 - u)))
    c.restore()


def staff(c, x0, x1, y, a=1.0, gap=22):
    for i in range(5):
        c.drawLine(x0, y + i * gap, x1, y + i * gap, P("#CBD5E1", 0.7 * a, stroke=3))


# ---------------------------------------------------------------------------------------------- the episode
class TuningFork(Mix, EpisodeV2):
    BUILD_NO = 171
    LOOK = 3
    FIRST_SET = "stage"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (540, 300))                  # Arabic has one card: centred
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "TUNING FORK", "ar_sa": "شوكة رنانة"}
    EMPH = {"en": ["FORK", "SILENT", "STEM", "TABLE", "RINGS", "STEADY", "STEEL", "HOLD", "PRONGS", "OPPOSITE", "STILL", "HIGHER", "MUDDY",
                   "FADE", "PURE", "CANCEL", "SIX", "SONG", "TRUTH", "FOLLOW", "CONGRATS", "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الشوكة", "ضعيف", "تلمس", "طاولة", "ترن", "ثابتة", "الحديد", "تمسكه", "تمسكها", "الذراعين",
                                                    "عكس", "اعلى", "العالية", "تخلط", "تختفي", "صافية", "تلغي", "بست", "اغنية", "الحقيقة",
                                                    "تابعنا", "مبروك", "بنفسك"]]}
    KEYS = {"ar_sa": {
        ("hook", "FORK"): "الشوكة", ("hook", "SILENT"): "ضعيف", ("hook", "STEM"): "تلمس", ("hook", "TABLE"): "طاولة",
        ("break1", "RINGS"): "ترن", ("break1", "STEADY"): "ثابتة", ("break1", "WHY"): "ليش", ("break1", "U"): "شكلها",
        ("fix1", "MUSICIANS"): "الموسيقي", ("fix1", "NEVER"): "تتغير", ("fix1", "STEEL"): "الحديد", ("fix1", "SAME"): "نفس",
        ("break2", "HOLD"): "تمسكه", ("break2", "HAND"): "اليد", ("break2", "STOP"): "توقف",
        ("fix2", "TWO"): "ذراعين", ("fix2", "PRONGS"): "يتحركون", ("fix2", "JOIN"): "القاعدة", ("fix2", "HARDLY"): "تقريبا",
        ("fix2", "HOLD"): "تمسكها",
        ("break3", "STRUCK"): "القضيب", ("break3", "HIGHER"): "اعلى", ("break3", "MUDDY"): "تخلط",
        ("fix3", "HIGHER"): "العالية", ("fix3", "FADE"): "تختفي", ("fix3", "PURE"): "صافية",
        ("break4", "SILENT"): "ضعيف", ("break4", "PRONGS"): "الذراعين", ("break4", "OPPOSITE"): "عكس", ("break4", "CANCEL"): "تلغي",
        ("fix4", "PRESS"): "تحط", ("fix4", "TABLE"): "طاولة", ("fix4", "PUSHES"): "تدفع", ("fix4", "MORE"): "اكثر",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SWAMP"): "الصحراوي",
        ("reveal", "PRONGS"): "الذراعين", ("reveal", "OPPOSITE"): "عكس", ("reveal", "STILL"): "ثابتة", ("reveal", "HOLD"): "تمسكها",
        ("stat", "SIX"): "بست",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SONG"): "اغنية", ("tag", "TRUTH"): "الحقيقة", ("tag", "ONE"): "وحدة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a swamp cooler"),
                   "stat": [("6x", "FIRST HIGHER NOTE, ABOUT"), ("1711", "THE FORK WAS INVENTED")],
                   "L": {"name": "TUNING FORK", "hookc": "ALMOST SILENT IN THE AIR", "tablec": "LOUD ON A TABLE",
                         "ringc": "IT RINGS ONE STEADY NOTE", "whyc": "SO WHY A U?",
                         "musc": "A NOTE THAT NEVER CHANGES", "steelc": "STEEL RINGS THE SAME NOTE EVERY TIME",
                         "holdc": "YOU MUST HOLD IT", "handc": "A HAND CAN STOP THE SHAKING",
                         "prongc": "TWO PRONGS SWING APART AND TOGETHER", "stillc": "WHERE THEY JOIN IT HARDLY MOVES",
                         "strucc": "A STRUCK BAR ALSO RINGS HIGHER NOTES", "muddyc": "THEY MUDDY THE SOUND",
                         "fadec": "IN A FORK THE HIGHER NOTES FADE FAST", "purec": "ONE PURE NOTE IS LEFT",
                         "airc": "IN OPEN AIR IT IS ALMOST SILENT", "cancelc": "THE PRONGS CANCEL EACH OTHER",
                         "tabc": "PRESS THE STEM ON A TABLE", "bigc": "THE BIG TABLE PUSHES MORE AIR",
                         "rv1": "A U: TWO PRONGS, OPPOSITE WAYS", "rv2": "A STILL SPOT TO HOLD",
                         "tag1": "IT CANNOT PLAY A SONG", "tag2": "IT TELLS THE TRUTH ABOUT ONE NOTE",
                         "u_p1": "PRONG 1", "u_p2": "PRONG 2", "u_sum": "TOGETHER", "u_still": "STILL", "u_loud": "LOUD", "u_table": "TABLE",
                         "u_main": "THE NOTE", "u_over": "HIGHER NOTES", "u_air": "IN THE AIR", "u_hand": "HAND", "u_pure": "PURE",
                         "u_x6": "6 TIMES FASTER", "u_one": "THE NOTE", "u_year": "1711"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: مكيّف صحراوي"),
                      "stat": [("6", "مرات: أول نغمة أعلى")],
                      "L": {"name": "شوكة رنانة", "hookc": "ضعيفة في الهوا", "tablec": "وعلى الطاولة تعلى",
                            "ringc": "ترنّ نغمة ثابتة", "whyc": "ليش شكلها كذا؟",
                            "musc": "نغمة ما تتغيّر", "steelc": "والحديد يرنّ نفس النغمة كل مرة",
                            "holdc": "لازم تمسكه", "handc": "واليد توقّف الاهتزاز",
                            "prongc": "ذراعين يتحركون عكس بعض", "stillc": "وعند القاعدة تقريبًا ما تتحرك",
                            "strucc": "القضيب يرنّ بنغمات أعلى", "muddyc": "وتخلّط الصوت",
                            "fadec": "في الشوكة النغمات العالية تختفي", "purec": "وتبقى نغمة صافية",
                            "airc": "في الهوا صوتها ضعيف", "cancelc": "الذراعين يلغون بعض",
                            "tabc": "حط ساقها على طاولة", "bigc": "والطاولة تدفع هوا أكثر",
                            "rv1": "حرف يو: الذراعين عكس بعض", "rv2": "ونقطة ثابتة تمسكها",
                            "tag1": "ما تعزف أغنية", "tag2": "تقول الحقيقة عن نغمة وحدة",
                            "u_p1": "ذراع 1", "u_p2": "ذراع 2", "u_sum": "مع بعض", "u_still": "ثابت", "u_loud": "عالي", "u_table": "طاولة",
                            "u_main": "النغمة", "u_over": "نغمات أعلى", "u_air": "في الهوا", "u_hand": "اليد", "u_pure": "صافية",
                            "u_x6": "أسرع بست مرات", "u_one": "النغمة", "u_year": "١٧١١"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "fork0": ("hook", "FORK", 0.15), "silent0": ("hook", "SILENT", 0.35), "stem0": ("hook", "STEM", 0.7), "table0": ("hook", "TABLE", 0.92),
            "rings1": ("break1", "RINGS", 0.15), "steady1": ("break1", "STEADY", 0.35), "why1": ("break1", "WHY", 0.6), "u1": ("break1", "U", 0.92),
            "mus1": ("fix1", "MUSICIANS", 0.1), "never1": ("fix1", "NEVER", 0.35), "steel1": ("fix1", "STEEL", 0.6), "same1": ("fix1", "SAME", 0.78),
            "hold2": ("break2", "HOLD", 0.35), "hand2": ("break2", "HAND", 0.6), "stop2": ("break2", "STOP", 0.85),
            "two3": ("fix2", "TWO", 0.1), "prongs3": ("fix2", "PRONGS", 0.25), "join3": ("fix2", "JOIN", 0.55), "hardly3": ("fix2", "HARDLY", 0.7),
            "hold3": ("fix2", "HOLD", 0.92),
            "struck4": ("break3", "STRUCK", 0.2), "higher4": ("break3", "HIGHER", 0.5), "muddy4": ("break3", "MUDDY", 0.88),
            "higher5": ("fix3", "HIGHER", 0.25), "fade5": ("fix3", "FADE", 0.5), "pure5": ("fix3", "PURE", 0.85),
            "silent6": ("break4", "SILENT", 0.3), "prongs6": ("break4", "PRONGS", 0.5), "opp6": ("break4", "OPPOSITE", 0.72),
            "cancel6": ("break4", "CANCEL", 0.92),
            "press7": ("fix4", "PRESS", 0.15), "table7": ("fix4", "TABLE", 0.4), "pushes7": ("fix4", "PUSHES", 0.65), "more7": ("fix4", "MORE", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "swamp": ("cta", "SWAMP", 0.9),
            "prongs8": ("reveal", "PRONGS", 0.3), "opp8": ("reveal", "OPPOSITE", 0.5), "still8": ("reveal", "STILL", 0.7), "hold8": ("reveal", "HOLD", 0.9),
            "n6": ("stat", "SIX", 0.3),
            "cong2": ("closer", "CONGRATS", 0.16),
            "song9": ("tag", "SONG", 0.3), "truth9": ("tag", "TRUTH", 0.65), "one9": ("tag", "ONE", 0.85)}
        if not self.rtl:
            spec["n1711"] = ("stat", "SEVENTEEN", 0.75)                  # the Arabic line leaves the year out: one stat card there
        self.anchors(spec)
        chain(T, ["mus1", "never1", "steel1", "same1"], 0.4)
        chain(T, ["two3", "prongs3", "join3", "hardly3", "hold3"], 0.35)
        chain(T, ["struck4", "higher4", "muddy4"], 0.4)
        chain(T, ["higher5", "fade5", "pure5"], 0.45)
        chain(T, ["silent6", "prongs6", "opp6", "cancel6"], 0.4)
        chain(T, ["press7", "table7", "pushes7", "more7"], 0.4)
        chain(T, ["prongs8", "opp8", "still8", "hold8"], 0.4)
        chain(T, ["song9", "truth9", "one9"], 0.45)
        T["fix1end"] = min(T["same1"] + 1.3, s("break2") - 0.5)
        T["fix2end"] = min(T["hold3"] + 1.2, s("break3") - 0.5)
        T["fix3end"] = min(T["pure5"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["more7"] + 1.2, e("fix4") - 0.2)
        T["s1"] = max(T["n6"], s("stat") + 1.0)
        if not self.rtl:
            T["s2"] = max(T["n1711"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "stage", 1), ("fix1", "steel", -1), ("break2", "hold", 1), ("break3", "waves", -1), ("break4", "air", 1),
                           ("cta", "stage", -1), ("reveal", "hold", 1), ("stat", "stat", -1), ("closer", "stage", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["u1"], T["fix1end"]), (T["stop2"], T["fix2end"]), (T["muddy4"], T["fix3end"]), (T["cancel6"], T["fix4end"])]
        self.shakes = [(T["u1"] - 0.1, 0.3, 5), (T["same1"], 0.3, 4), (T["stop2"] - 0.1, 0.3, 5), (T["hold3"], 0.3, 4),
                       (T["muddy4"] - 0.1, 0.3, 5), (T["pure5"], 0.3, 4), (T["cancel6"] - 0.1, 0.3, 5), (T["more7"], 0.3, 4),
                       (T["hold8"], 0.3, 4), (T["s1"], 0.25, 4), (T.get("s2", T["s1"]), 0.25, 4), (T["one9"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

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

    def _room(self, c, t, floor=True, wall=("#2A3152", "#1C2240")):
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, [wall[0], wall[1]], None, 0.92))
        tile_wall(c, 50, 560, 980, CY - 560, 70)
        if floor:
            c.drawRect(R(50, CY, 980, 1200 - CY), lin_paint(0, CY, 0, 1200, ["#5A4636", "#3A2C22"]))
            c.drawRect(R(50, CY - 8, 980, 12), P("#8B6B4F"))
        c.restore()

    # ------------------------------------------------------------------ set: stage (hook, break1, cta, closer)
    def draw_stage(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "cta", "closer"))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.1, s("hook") + 0.4))
            u = prog(t, T["table0"] - 0.55, T["table0"])
            yb = lerp(930, CY - 6, e_in(u))
            loud = prog(t, T["table0"], T["table0"] + 0.4)
            sw = (6 + 8 * loud) * math.sin(t * 38)
            fork_icon(c, 540, yb, 0.78 * k, a=clamp(k * 1.5), swing=sw, glow=0.3 + 0.7 * loud)
            rings(c, 540, yb - 250 * 0.78, t, s("hook") + 0.2, r0=14, r1=70, col="#94A3B8", a=0.5, period=1.4, n=3, w=3, on=1 - loud)
            rings(c, 540, CY - 150, t, T["table0"], r0=40, r1=440, col=CYAN, a=0.9, period=1.3, n=4, w=6, on=loud, sy=0.8)
            if loud > 0.2:
                for i in range(7):
                    hh = 30 + 70 * abs(math.sin(t * 9 + i * 1.3)) * loud
                    c.drawRRect(rr(150 + i * 28, CY - 40 - hh, 16, hh, 6), P(GOLD, 0.9 * loud))
                    c.drawRRect(rr(890 - i * 28, CY - 40 - hh, 16, hh, 6), P(GOLD, 0.9 * loud))
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4))
            fork_icon(c, 540, CY - 6, 0.95 * k, a=clamp(k * 1.5), swing=7 * math.sin(t * 38), glow=0.6)
            kw = prog(t, T["rings1"] - 0.1, T["rings1"] + 0.5)
            wave(c, 110, 970, 690, 34, 90, ph=-t * 9, col=CYAN, a=0.95 * kw, w=7)
            rings(c, 540, CY - 220, t, s("break1"), r0=60, r1=460, col=CYAN, a=0.5, period=1.4, n=3, w=4, on=0.8, sy=0.8)
            ku = e_back(prog(t, T["why1"] - 0.1, T["why1"] + 0.4))
            if ku > 0.01:                                                   # a ring around the U
                c.drawCircle(540, 780, 140 * ku, P(GOLD, 0.95 * clamp(ku), stroke=7))
            self.q(c, t, T["u1"], 800, 800, 190)
        elif ph == "cta":
            k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
            cooler_icon(c, 540, CY - 4, 1.3 * k, a=clamp(k * 1.5), t=t)
            for i in range(3):                                              # a ping from the cooler: a teaser for the next build
                u = prog(t, T["swamp"] - 0.1 + 0.28 * i, T["swamp"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 880, lerp(80, 360, e_out(u)), P(CYAN, 0.8 * (1 - u), stroke=6))
        else:                                                               # closer: the finished fork, ringing
            fork_icon(c, 540, CY - 6, 0.95, a=1.0, swing=7 * math.sin(t * 38), glow=0.8)
            rings(c, 540, CY - 220, t, s("closer"), r0=60, r1=460, col=CYAN, a=0.6, period=1.4, n=3, w=4, sy=0.8)
            for dx, dy, ss_, ph_ in ((-420, -120, 1.0, 0.0), (400, -150, 0.8, 1.7), (-380, 160, 0.7, 3.1), (430, 150, 0.9, 2.2)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_stage(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, CYAN, 46), ("tablec", T["table0"] - 0.25, GOLD, 48)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("ringc", s("break1") + 0.1, CYAN, 46), ("whyc", T["why1"] - 0.2, WARN, 48)], s("fix1") - 0.1)
            self.badge("alert", T["u1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["u1"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: steel (fix1)
    def draw_steel(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix1",))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        km = e_back(prog(t, T["mus1"] - 0.1, T["mus1"] + 0.4))
        note_sym(c, 150, 790, 1.8 * km, a=clamp(km * 1.5), col=GOLD)
        kn = prog(t, T["never1"] - 0.1, T["never1"] + 0.5)
        if kn > 0.01:                                                       # the pitch line stays flat: a note that never changes
            c.drawLine(260, 790, 260 + 700 * kn, 790, P(GL, 0.35, stroke=14, blur=6))
            c.drawLine(260, 790, 260 + 700 * kn, 790, P(GL, 0.95, stroke=6))
        kb = e_back(prog(t, T["steel1"] - 0.15, T["steel1"] + 0.4))
        bx0, bx1, by = 200, 880, 1000
        for xx in (bx0 + 90, bx1 - 90):
            c.drawRRect(rr(xx - 22, by + 18, 44, 70, 10), P("#475569", clamp(kb)))
        # three strikes: the bar rings the same note every time (the same wave each time)
        st = [T["steel1"] + 0.15, T["steel1"] + 1.15, T["steel1"] + 2.15]
        amp = 0.0
        for t0 in st:
            if t >= t0:
                amp = 16 * math.exp(-(t - t0) * 1.6)
        bar_steel(c, bx0, bx1, by, amp, t, 34.0, a=clamp(kb * 1.5))
        for i, t0 in enumerate(st):
            u = prog(t, t0 - 0.3, t0 + 0.05)
            if 0.0 < u < 1.0 or (t0 - 0.3 <= t < t0 + 0.15):
                mallet(c, 540, by - 22 - 90 * (1 - u) * 0.0, 20 - 40 * u, a=1.0)
            if t >= t0:
                kk = clamp(prog(t, t0, t0 + 0.2))
                yy = 860 + 0 * i
                wave(c, 260 + 240 * i, 480 + 240 * i, 880, 26 * math.exp(-(t - t0) * 0.8), 44, ph=-t * 12, col=CYAN, a=0.95 * kk, w=5)
        self._end(c)

    def ui_steel(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("musc", s("fix1") + 0.1, CYAN, 46), ("steelc", T["steel1"] - 0.25, GOLD, 40)], s("break2") - 0.1)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: hold (break2, fix2, reveal)
    def _fork_hold(self, c, t, t_prongs, t_still, t_hold, t_opp):
        """A fork held at the stem: the prongs swing, the junction hardly moves."""
        kf = e_back(prog(t, t_prongs - 0.4, t_prongs + 0.2))
        yb = 1070
        sw = 16 * math.sin(t * 30) * clamp(kf)
        fork_icon(c, 540, yb, 1.0 * kf, a=clamp(kf * 1.5), swing=sw, glow=0.4)
        ka = e_back(prog(t, t_opp - 0.1, t_opp + 0.4))
        if ka > 0.01:                                                       # opposite arrows on the two prongs
            for sx, col in ((-1, CYAN), (1, ORG)):
                px = 540 + sx * 74
                d = sx * 40 * math.sin(t * 8)
                arrow(c, px + d * 0.2, 700, px + sx * 60 * 0.0 + d, 700, col, clamp(ka), w=9, head=24)
        ks = e_back(prog(t, t_still - 0.1, t_still + 0.4))
        if ks > 0.01:                                                       # the still spot where the prongs join
            c.drawCircle(540, yb - 128, 36 * ks, P(GL, 0.95 * clamp(ks), stroke=7))
            add_glow(c, 540, yb - 128, 90, GL, 0.5 * clamp(ks))
            self.say(c, "u_still", 640, yb - 140, 30 * ks, GL, align="left" if not self.rtl else "right", a=clamp(ks))
        kh = e_back(prog(t, t_hold - 0.15, t_hold + 0.35))
        if kh > 0.01:
            hand(c, 540, yb - 56, 1.1 * kh, a=clamp(kh * 1.5))

    def draw_hold(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2", "reveal"))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.4))
            kd = prog(t, T["hand2"], T["hand2"] + 0.45)                    # the hand closes on the bar and the shaking stops
            amp = 22 * math.exp(-(t - s("break2")) * 0.4) * (1 - kd)
            for xx in (290, 790):
                c.drawRRect(rr(xx - 22, 1018, 44, 70, 10), P("#475569", clamp(k)))
            bar_steel(c, 150, 930, 1000, amp, t, 34.0, a=clamp(k * 1.5))
            kw = prog(t, T["hold2"] - 0.2, T["hold2"] + 0.3)
            wave(c, 150, 930, 760, 30 * (1 - kd), 80, ph=-t * 10, col=CYAN, a=0.95 * kw, w=7)
            if kd > 0.01:
                hand(c, 540, 1000 - 0 * kd - 90 * (1 - e_out(kd)), 1.2, a=clamp(kd * 1.6))
                xk = e_back(prog(t, T["stop2"] - 0.1, T["stop2"] + 0.35))
                xmark(c, 540, 760, clamp(xk), 1.0, size=40, lw=16)
        elif ph == "fix2":
            self._fork_hold(c, t, T["prongs3"], T["join3"], T["hold3"], T["prongs3"] + 0.3)
        else:
            self._fork_hold(c, t, T["prongs8"], T["still8"], T["hold8"], T["opp8"])
        self._end(c)

    def ui_hold(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("holdc", s("break2") + 0.1, CYAN, 48), ("handc", T["hand2"] - 0.25, WARN, 46)], s("fix2") - 0.1)
            self.badge("alert", T["stop2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["stop2"], 1.0)
        elif ph == "fix2":
            self.seq([("prongc", s("fix2") + 0.1, CYAN, 42), ("stillc", T["join3"] - 0.25, GOLD, 42)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["still8"] - 0.25, GOLD, 46)], s("stat") - 0.1)
            self.badge("check", T["hold8"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: waves (break3, fix3)
    HARM = ((1.0, 1.0), (2.76, 0.55), (5.4, 0.45), (8.9, 0.35), (13.3, 0.28), (18.6, 0.22))

    def draw_waves(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#141B3E", "#0E1430"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        kk = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
        k_over = prog(t, T["higher4"] - 0.1, T["higher4"] + 0.5)           # the higher notes arrive
        fade = prog(t, T["fade5"], T["fade5"] + 0.9)                        # and fade away
        levels = []
        for i, (ratio, lv) in enumerate(self.HARM):
            f = 1.0 if i == 0 else k_over * (1 - fade) ** 1.0
            levels.append(lv * f)
        # the line on top: the sum of the notes
        top = 760

        def y_of(x):
            u = (x - 110) * 0.075 - t * 9
            return -sum(36 * lv * math.sin(u * r) for (r, _), lv in zip(self.HARM, levels)) * 0.9
        muddy = k_over * (1 - fade)
        col = mix(CYAN, ORG, muddy)
        c.drawRRect(rr(80, 620, 920, 280, 18), P("#0B1020", 0.9 * clamp(kk)))
        c.drawRRect(rr(80, 620, 920, 280, 18), P("#94A3B8", 0.6 * clamp(kk), stroke=3))
        c.drawLine(100, top, 980, top, P("#FFFFFF", 0.1, stroke=2))
        curve(c, 110, 970, top, y_of, col=col, a=clamp(kk), w=6, step=5)
        # the spectrum below: one bar for each note
        for i, lv in enumerate(levels):
            bx = 170 + i * 128
            hh = 200 * lv
            kb = e_back(prog(t, (s("break3") + 0.1) if i == 0 else (T["higher4"] + 0.08 * i), (s("break3") + 0.5) if i == 0 else (T["higher4"] + 0.4 + 0.08 * i)))
            cc = CYAN if i == 0 else ORG
            c.drawRRect(rr(bx - 34, 1160 - 200, 68, 200, 10), P("#FFFFFF", 0.05 * clamp(kb)))
            if hh > 2 and kb > 0.01:
                c.drawRRect(rr(bx - 34, 1160 - hh * kb, 68, hh * kb, 10), lin_paint(0, 1160 - hh, 0, 1160, [cc, shade(cc, -0.3)], None, 0.95))
        self.say(c, "u_main", 170, 1190, 24, CYAN, a=clamp(kk))
        if k_over > 0.2:
            self.say(c, "u_over", 560, 1190, 24, ORG, a=clamp(k_over) * (1 - 0.8 * fade))
        kp = e_back(prog(t, T["pure5"] - 0.1, T["pure5"] + 0.4))
        if kp > 0.01:
            add_glow(c, 540, top, 330, CYAN, 0.2 * clamp(kp))
            self.say(c, "u_pure", 900, 660, 30 * kp, GL, a=clamp(kp))
        self._end(c)

    def ui_waves(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("strucc", s("break3") + 0.1, CYAN, 42), ("muddyc", T["muddy4"] - 0.25, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["muddy4"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["muddy4"], 1.0)
        else:
            self.seq([("fadec", s("fix3") + 0.1, CYAN, 42), ("purec", T["pure5"] - 0.25, GOOD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: air (break4, fix4)
    def draw_air(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#141B3E", "#0E1430"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        loud = prog(t, T["pushes7"], T["pushes7"] + 0.7) if ph == "fix4" else 0.0
        # the fork on the left: in the air in break4, pressed on the table in fix4
        if ph == "fix4":
            u = prog(t, T["press7"] - 0.1, T["press7"] + 0.5)
            yb = lerp(1000, 1096, e_out(u))
            kt = e_back(prog(t, T["table7"] - 0.1, T["table7"] + 0.4))
            table_top(c, 70, 410, 1096, a=clamp(kt), glow=loud)
            if loud > 0.05:
                rings(c, 240, 1096, t, T["pushes7"], r0=30, r1=240, col=GOLD, a=0.8, period=1.2, n=3, w=6, on=loud, sy=0.6)
            self.say(c, "u_table", 240, 1190, 26 * clamp(kt), GOLD, a=clamp(kt))
        else:
            yb = 1060 + 8 * math.sin(t * 2)
        fork_icon(c, 240, yb, 0.68, a=1.0, swing=14 * math.sin(t * 30), glow=0.3 + 0.7 * loud)
        # the three lines: prong 1, prong 2, and the two together
        k1 = e_back(prog(t, (T["prongs6"] if ph == "break4" else s("fix4")) - 0.1, (T["prongs6"] if ph == "break4" else s("fix4")) + 0.4))
        k2 = e_back(prog(t, (T["opp6"] if ph == "break4" else s("fix4")) - 0.1, (T["opp6"] if ph == "break4" else s("fix4")) + 0.4))
        k3 = e_back(prog(t, (T["cancel6"] if ph == "break4" else s("fix4")) - 0.1, (T["cancel6"] if ph == "break4" else s("fix4")) + 0.4))
        c.drawRRect(rr(440, 620, 560, 560, 18), P("#0B1020", 0.9 * clamp(max(k1, 0.0))))
        c.drawRRect(rr(440, 620, 560, 560, 18), P("#94A3B8", 0.6 * clamp(k1), stroke=3))
        wv = lambda sgn, amp: (lambda x: sgn * amp * math.sin((x - 460) * 0.07 - t * 11))     # noqa: E731
        curve(c, 460, 980, 730, wv(1, 40), col=CYAN, a=clamp(k1), w=6)
        curve(c, 460, 980, 880, wv(-1, 40), col=ORG, a=clamp(k2), w=6)
        self.say(c, "u_p1", 720, 660, 26 * clamp(k1), CYAN, a=clamp(k1))
        self.say(c, "u_p2", 720, 810, 26 * clamp(k2), ORG, a=clamp(k2))
        amp = 0.0 if ph == "break4" else 70 * loud
        curve(c, 460, 980, 1060, lambda x: amp * math.sin((x - 460) * 0.07 - t * 11) * 1.0, col="#F8FAFC" if ph == "break4" else GOLD, a=clamp(k3), w=7)
        self.say(c, "u_sum", 720, 1160, 26 * clamp(k3), "#F8FAFC", a=clamp(k3))
        if ph == "break4":
            ka = e_back(prog(t, T["opp6"] - 0.1, T["opp6"] + 0.4))
            if ka > 0.01:
                arrow(c, 450, 760, 450, 790, CYAN, 0.0, w=1)
                for yy, col, d in ((730, CYAN, -1), (880, ORG, 1)):
                    arrow(c, 560, yy - 60 * d, 560, yy - 100 * d, col, clamp(ka), w=7, head=18)
            if k3 > 0.01:
                self.say(c, "u_air", 330, 700, 24 * clamp(k3), "#CBD5E1", a=clamp(k3))
        else:
            if loud > 0.05:
                self.say(c, "u_loud", 900, 1010, 30 * loud, GOLD, a=clamp(loud))
        self._end(c)

    def ui_air(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("airc", s("break4") + 0.1, CYAN, 44), ("cancelc", T["cancel6"] - 0.4, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["cancel6"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["cancel6"], 1.0)
        else:
            self.seq([("tabc", s("fix4") + 0.1, CYAN, 46), ("bigc", T["pushes7"] - 0.25, GOLD, 44)], s("cta") - 0.12)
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
        x1, x2 = (300, 780) if not self.rtl else (540, 300)
        k1 = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        if k1 > 0.01:                                                      # a note, and a higher one six times as fast that fades
            xa, xb = x1 - 210, x1 + 210
            c.drawRRect(rr(xa - 20, 690, 440, 430, 18), P("#0B1020", 0.85 * clamp(k1)))
            curve(c, xa, xb, 800, lambda x: 50 * math.sin((x - xa) * 2 * math.pi / 420 * 1.0 * 1.6 - t * 5), col=CYAN, a=clamp(k1), w=7)
            curve(c, xa, xb, 980, lambda x: 40 * math.exp(-(x - xa) / 260.0) * math.sin((x - xa) * 2 * math.pi / 420 * 9.6 - t * 30), col=ORG, a=clamp(k1), w=6, step=3)
            self.say(c, "u_main", x1, 735, 26 * k1, CYAN, a=clamp(k1))
            self.say(c, "u_over", x1, 1100, 26 * k1, ORG, a=clamp(k1))
        k2 = e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.4)) if "s2" in T else 0.0
        if k2 > 0.01:                                                      # an old paper with a fork drawn on it
            c.save()
            c.translate(x2, 900)
            c.rotate(-4)
            c.scale(k2, k2)
            c.drawRRect(rr(-170, -200, 340, 400, 14), P("#D9C79B", 0.96))
            c.drawRRect(rr(-170, -200, 340, 400, 14), P("#8B6B4F", 0.9, stroke=4))
            for i in range(4):
                c.drawLine(-120, 110 + i * 22, 120, 110 + i * 22, P("#8B6B4F", 0.7, stroke=3))
            c.restore()
            fork_icon(c, x2, 930, 0.6 * k2, a=clamp(k2 * 1.5), swing=5 * math.sin(t * 30), glow=0.0)
        c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        self._room(c, t, wall=("#2E2650", "#1B1636"))
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        add_glow(c, 540, 700, 520, "#C4B5FD", 0.12)
        fork_icon(c, 200, CY - 6, 0.62 * k, a=clamp(k * 1.5), swing=6 * math.sin(t * 38), glow=0.5)
        kst = e_back(prog(t, T["song9"] - 0.2, T["song9"] + 0.4))
        staff(c, 330, 990, 700, a=clamp(kst))
        melody = (3, 1, 4, 0, 2, 5, 1)
        truth = prog(t, T["truth9"] - 0.1, T["truth9"] + 0.6)
        for i, p in enumerate(melody):
            kn = e_back(prog(t, T["song9"] + 0.12 * i, T["song9"] + 0.5 + 0.12 * i))
            if kn <= 0.01:
                continue
            yy = lerp(700 + 44 - 11 * p, 700 + 44, e_io(truth)) + 3 * math.sin(t * 5 + i)
            note_sym(c, 380 + i * 86, yy, 1.0 * kn, a=clamp(kn), col="#F8FAFC" if truth < 0.5 else GOLD)
        xk = e_back(prog(t, T["song9"] + 0.9, T["song9"] + 1.3)) * (1 - truth)
        if xk > 0.01:
            xmark(c, 660, 770, clamp(xk), 1.0, size=70, lw=22)
        ko = e_back(prog(t, T["one9"] - 0.1, T["one9"] + 0.4))
        if ko > 0.01:
            add_glow(c, 660, 900, 220, GOLD, 0.35 * clamp(ko))
            note_sym(c, 660, 960, 3.0 * ko, a=clamp(ko * 1.5), col=GOLD)
        c.restore()
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["truth9"] - 0.3, GOOD, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["silent0"], sfx.pop(5), -10), (T["table0"], sfx.bell(880.0, 1.6, 1.0), -4),
              (T["table0"], sfx.thunk(6), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["rings1"], sfx.bell(880.0, 1.2, 0.7), -10), (T["why1"], sfx.pop(25), -6),
               (T["u1"], sfx.womp(), -10), (T["u1"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["mus1"], sfx.pop(31), -6), (T["never1"], sfx.pop(32), -6)]
        ev += [(T["steel1"] + 0.15 + i, sfx.bell(880.0, 1.0, 0.8), -8) for i in range(3)]
        ev += [(T["steel1"] + 0.15 + i, sfx.clank(900.0, 0.3, 33 + i), -12) for i in range(3)]
        ev += [(T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["hold2"], sfx.pop(41), -6), (T["hand2"], sfx.thunk(42), -6),
               (T["stop2"], sfx.womp(), -10), (T["stop2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["two3"], sfx.pop(46), -6), (T["prongs3"], sfx.bell(880.0, 1.4, 0.8), -10),
               (T["join3"], sfx.pop(47), -6), (T["hold3"], sfx.pop(48), -4), (T["hold3"] + 0.1, sfx.sparkle(0.7, 8, 49), -10),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["struck4"], sfx.clank(700.0, 0.6, 51), -8), (T["higher4"], sfx.pop(52), -6),
               (T["muddy4"], sfx.buzz(0.4), -8), (T["muddy4"] + 0.05, sfx.womp(), -10), (T["muddy4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["higher5"], sfx.pop(55), -6), (T["fade5"], sfx.whoosh(0.7, False, 56), -12),
               (T["pure5"], sfx.bell(880.0, 1.4, 0.9), -8), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 58), -6), (T["silent6"], sfx.pop(59), -6), (T["prongs6"], sfx.pop(60), -6),
               (T["opp6"], sfx.pop(61), -6), (T["cancel6"], sfx.thunk(62), -4), (T["cancel6"] + 0.05, sfx.womp(), -10),
               (T["cancel6"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 63), -6), (T["press7"], sfx.thunk(64), -6), (T["table7"], sfx.pop(65), -6),
               (T["pushes7"], sfx.bell(880.0, 1.8, 1.0), -4), (T["more7"], sfx.sparkle(0.7, 8, 66), -10), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["swamp"], sfx.whirr(0.8, 150.0, 260.0, 94), -14)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["prongs8"], sfx.pop(96), -6), (T["opp8"], sfx.pop(97), -6),
               (T["still8"], sfx.pop(98), -4), (T["hold8"], sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3)]
        if "s2" in T:
            ev += [(T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["song9"], sfx.pop(105), -6), (T["song9"] + 0.9, sfx.buzz(0.3), -10),
               (T["truth9"], sfx.pop(106), -6), (T["one9"], sfx.bell(880.0, 1.4, 0.9), -8)]
        return ev


NAME = "tuningfork"
EPISODE = TuningFork
