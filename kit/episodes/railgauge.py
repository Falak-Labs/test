"""Episode 183 - the railway (STYLE v4, look 3).  Most railway tracks are four feet eight and a half inches apart (1,435 mm), an odd number.
An early railway matched the horse wagons already in use; wheels that fit tightly can jam, so half an inch of room was added (the odd half);
another builder chose seven feet for a steadier ride and where the two met, goods were unloaded and loaded again, so a law said new passenger
lines must use the narrow width and the wide railway was changed to match.  The story that Roman chariots set the width is a myth: chariots
were for racing and parades, and the width came from mine wagons.  About sixty percent of the world's lines use it (the researched entry 183
of kit/series/LINEUP.md and higgsfield/ideas.md section DL).
Made-up pictures only: no person, company, country, place or real train; the chariot story is said to be a myth, plainly.

Sets: front (hook: two rails and a measure; reveal: three railways that match and an old wagon; closer: a track to the horizon),
odd (break1: a globe and the odd number; fix1: a horse wagon on the rails), wheel (break2: a wheel that touches the rail and jams; fix2: half an
inch of room), meet (break3: a narrow and a wide railway and crates reloaded; fix3: a law page and the wide rails moving in), chariot (break4: a
chariot and the story; fix4: the chariot crossed out, a mine wagon on a track), teaser (cta: a finish line and a camera), stat (60 percent and
1,435 mm), tag (real rails agree, toy pieces never fit).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
GAUGE = 320.0          # the drawn gap between the inner faces of the rail heads for four feet eight and a half inches
WIDE = 480.0           # and for seven feet (a little over one and a half times)


def dim_arrow(c, x0, x1, y, col, a, w=7, head=20):
    """A double-headed measuring arrow from x0 to x1 at height y."""
    xm = (x0 + x1) / 2.0
    arrow(c, xm, y, x0, y, col, a, w=w, head=head)
    arrow(c, xm, y, x1, y, col, a, w=w, head=head)


def deck(c, x, y, w, a=1.0):
    """A flat wagon deck that rests on two rail heads, (x, y) = the middle of its top face, w wide."""
    c.drawRRect(rr(x - w / 2, y, w, 16, 6), lin_paint(0, y, 0, y + 16, ["#B45309", "#78350F"], None, a))
    c.drawRRect(rr(x - w / 2, y, w, 16, 6), P(INK8, 0.85 * a, stroke=3))


class RailGauge(Room5, Mix, EpisodeV2):
    BUILD_NO = 183
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "RAILWAY", "ar_sa": "سكة قطار"}
    EMPH = {"en": ["TRACKS", "FOUR", "INCHES", "ODD", "WORLD", "PICK", "EARLY", "WAGONS", "ROLL", "WHEELS", "TIGHTLY", "JAM", "HALF", "ROOM",
                   "SEVEN", "STEADIER", "UNLOADED", "LAW", "NARROW", "WIDE", "STORY", "ROMAN", "CHARIOTS", "MYTH", "RACING", "MINE", "FOLLOW",
                   "PHOTO", "FINISH", "PICKED", "MATCH", "COPIED", "SIXTY", "MILLIMETERS", "CONGRATS", "YOURSELF", "AGREED", "TOY", "FIT"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["سكك", "أربع", "بوصات", "غريب", "العالم", "اختاره", "قديمة", "عربات", "تمشي", "العجلات",
                                                    "بالضبط", "تعلق", "نص", "مجال", "الرقم", "سبع", "أقدام", "يفرغون", "قانون", "الأضيق",
                                                    "والعريضة", "قصة", "الرومان", "خرافة", "للسباق", "المناجم", "تابعنا", "النهاية", "تناسب",
                                                    "نسخت", "ستين", "ألف", "مبروك", "ومبروك", "بنفسك", "اتفقت", "الألعاب", "تركب"]]}
    KEYS = {"ar_sa": {
        ("hook", "TRACKS"): "سكك", ("hook", "FOUR"): "اربع", ("hook", "INCHES"): "بوصات",
        ("break1", "ODD"): "غريب", ("break1", "WORLD"): "العالم", ("break1", "PICK"): "اختاره",
        ("fix1", "EARLY"): "قديمه", ("fix1", "WAGONS"): "عربات", ("fix1", "ROLL"): "تمشي",
        ("break2", "WHEELS"): "العجلات", ("break2", "TIGHTLY"): "بالضبط", ("break2", "JAM"): "تعلق",
        ("fix2", "HALF"): "نص", ("fix2", "ROOM"): "مجال", ("fix2", "ODD"): "الرقم",
        ("break3", "SEVEN"): "سبع", ("break3", "STEADIER"): "اقدام", ("break3", "UNLOADED"): "يفرغون",
        ("fix3", "LAW"): "قانون", ("fix3", "NARROW"): "الاضيق", ("fix3", "WIDE"): "والعريضه",
        ("break4", "STORY"): "قصه", ("break4", "ROMAN"): "الرومان", ("break4", "CHARIOTS"): "عربات",
        ("fix4", "MYTH"): "خرافه", ("fix4", "RACING"): "للسباق", ("fix4", "MINE"): "المناجم",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "FINISH"): "النهايه",
        ("reveal", "PICKED"): "اختاره", ("reveal", "MATCH"): "تناسب", ("reveal", "COPIED"): "نسخت",
        ("stat", "SIXTY"): "ستين", ("stat", "THOUSAND"): "الف",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "AGREED"): "اتفقت", ("tag", "TOY"): "الالعاب", ("tag", "FIT"): "تركب"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: photo finish"),
                   "stat": [("60%", "OF THE WORLD'S LINES"), ("1,435 mm", "THE WIDTH")],
                   "L": {"name": "RAILWAY", "hookc": "MOST TRACKS ARE THIS WIDE", "oddc": "AN ODD NUMBER", "whyc": "WHY DID THE WORLD PICK IT?",
                         "earlyc": "AN EARLY RAILWAY MATCHED HORSE WAGONS", "rollc": "SO THEY COULD ROLL ON IT",
                         "tightc": "WHEELS THAT FIT TIGHTLY", "jamc": "CAN JAM", "halfc": "HALF AN INCH OF ROOM WAS ADDED",
                         "oddhc": "THAT IS THE ODD HALF", "sevenc": "ANOTHER BUILDER CHOSE SEVEN FEET",
                         "meetc": "WHERE THEY MET, GOODS WERE RELOADED", "lawc": "A LAW: NEW LINES USE THE NARROW WIDTH",
                         "matchc": "THE WIDE RAILWAY WAS CHANGED TO MATCH", "storyc": "A POPULAR STORY: ROMAN CHARIOTS",
                         "setc": "DID THEY SET THE WIDTH?", "mythc": "IT IS A MYTH", "minec": "THE WIDTH CAME FROM MINE WAGONS",
                         "rv1": "EACH RAILWAY MATCHED THE ONE BEFORE", "rv2": "THE FIRST COPIED OLD WAGONS",
                         "tag1": "REAL TRAINS AGREED ON ONE WIDTH", "tag2": "TOY TRACKS STILL NEVER FIT",
                         "u_width": "4 ft 8.5 in", "u_wagon": "HORSE WAGON", "u_same": "SAME WIDTH", "u_tight": "NO GAP",
                         "u_jam": "JAM!", "u_wheel": "WHEEL", "u_axle": "AXLE", "u_room": "HALF AN INCH", "u_eight": "4 ft 8 in", "u_plus": "+ 0.5 in", "u_seven": "7 ft",
                         "u_steady": "STEADIER RIDE", "u_reload": "RELOAD", "u_myth": "MYTH", "u_race": "RACING, PARADES",
                         "u_mine": "MINE WAGONS", "u_roman": "ROMAN CHARIOT", "u_old": "OLD WAGONS", "u_next": "NEXT", "u_mm": "1,435 mm",
                         "u_nofit": "NEVER FIT", "u_real": "SAME WIDTH", "u_toy": "TOY TRACKS", "u_law": "THE LAW"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: خط النهاية"),
                      "stat": [("60%", "من سكك العالم"), ("1435 ملم", "هو العرض")],
                      "L": {"name": "سكة قطار", "hookc": "أغلب السكك بهذا العرض", "oddc": "رقم غريب", "whyc": "ليش اختاره العالم؟",
                            "earlyc": "سكة قديمة طابقت عربات الخيل", "rollc": "عشان تمشي عليها",
                            "tightc": "عجلات تركب بالضبط", "jamc": "تعلق", "halfc": "زادوا نص بوصة مجال",
                            "oddhc": "ومن هنا جا النص", "sevenc": "بنّاء ثاني اختار سبع أقدام",
                            "meetc": "عند التقاء السكتين: تفريغ وتحميل", "lawc": "قانون: السكك الجديدة بالعرض الأضيق",
                            "matchc": "والعريضة تغيرت لتناسبه", "storyc": "قصة مشهورة: عربات الرومان",
                            "setc": "هم حددوا العرض؟", "mythc": "هذي خرافة", "minec": "العرض جا من عربات المناجم",
                            "rv1": "كل سكة طابقت اللي قبلها", "rv2": "والأولى نسخت عربات قديمة",
                            "tag1": "القطارات الحقيقية اتفقت على عرض", "tag2": "وسكك الألعاب ما تركب",
                            "u_width": "4 أقدام و 8.5 بوصة", "u_wagon": "عربة خيل", "u_same": "نفس العرض", "u_tight": "ما في فراغ",
                            "u_jam": "تعلق!", "u_wheel": "عجلة", "u_axle": "محور", "u_room": "نص بوصة", "u_eight": "4 أقدام و 8 بوصات", "u_plus": "+ 0.5 بوصة", "u_seven": "7 أقدام",
                            "u_steady": "رحلة أثبت", "u_reload": "تفريغ وتحميل", "u_myth": "خرافة", "u_race": "سباق واستعراض",
                            "u_mine": "عربات المناجم", "u_roman": "عربة رومانية", "u_old": "عربات قديمة", "u_next": "الجاي", "u_mm": "1435 ملم",
                            "u_nofit": "ما تركب", "u_real": "نفس العرض", "u_toy": "سكك الألعاب", "u_law": "القانون"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "tracks1": ("hook", "TRACKS", 0.2), "four1": ("hook", "FOUR", 0.5), "inches1": ("hook", "INCHES", 0.9),
            "odd2": ("break1", "ODD", 0.2), "world2": ("break1", "WORLD", 0.55), "pick2": ("break1", "PICK", 0.9),
            "early3": ("fix1", "EARLY", 0.2), "wagons3": ("fix1", "WAGONS", 0.5), "roll3": ("fix1", "ROLL", 0.85),
            "wheels4": ("break2", "WHEELS", 0.2), "tight4": ("break2", "TIGHTLY", 0.5), "jam4": ("break2", "JAM", 0.85),
            "half5": ("fix2", "HALF", 0.2), "room5": ("fix2", "ROOM", 0.5), "odd5": ("fix2", "ODD", 0.85),
            "seven6": ("break3", "SEVEN", 0.2), "steady6": ("break3", "STEADIER", 0.5), "unload6": ("break3", "UNLOADED", 0.85),
            "law7": ("fix3", "LAW", 0.2), "narrow7": ("fix3", "NARROW", 0.5), "wide7": ("fix3", "WIDE", 0.85),
            "story8": ("break4", "STORY", 0.2), "roman8": ("break4", "ROMAN", 0.5), "chariots8": ("break4", "CHARIOTS", 0.88),
            "myth9": ("fix4", "MYTH", 0.2), "racing9": ("fix4", "RACING", 0.5), "mine9": ("fix4", "MINE", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "FINISH", 0.85),
            "picked11": ("reveal", "PICKED", 0.2), "match11": ("reveal", "MATCH", 0.5), "copied11": ("reveal", "COPIED", 0.9),
            "sixty12": ("stat", "SIXTY", 0.3), "thousand12": ("stat", "THOUSAND", 0.85),
            "cong13": ("closer", "CONGRATS", 0.16),
            "agreed14": ("tag", "AGREED", 0.25), "toy14": ("tag", "TOY", 0.5), "fit14": ("tag", "FIT", 0.9)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["tracks1", "four1", "inches1"], 0.5)
        chain(T, ["odd2", "world2", "pick2"], 0.6)
        chain(T, ["early3", "wagons3", "roll3"], 0.6)
        chain(T, ["wheels4", "tight4", "jam4"], 0.6)
        chain(T, ["half5", "room5", "odd5"], 0.6)
        chain(T, ["seven6", "steady6", "unload6"], 0.7)
        chain(T, ["law7", "narrow7", "wide7"], 0.7)
        chain(T, ["story8", "roman8", "chariots8"], 0.6)
        chain(T, ["myth9", "racing9", "mine9"], 0.7)
        chain(T, ["picked11", "match11", "copied11"], 0.8)
        chain(T, ["agreed14", "toy14", "fit14"], 0.6)
        T["f1end"] = min(T["roll3"] + 1.4, s("break2") - 0.5)
        T["f2end"] = min(T["odd5"] + 1.6, s("break3") - 0.5)
        T["f3end"] = min(T["wide7"] + 1.8, s("break4") - 0.5)
        T["f4end"] = min(T["mine9"] + 1.6, s("cta") - 0.5)
        T["s1"] = max(T["sixty12"], s("stat") + 0.9)
        T["s2"] = max(T["thousand12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "odd", 1), ("break2", "wheel", -1), ("break3", "meet", 1), ("break4", "chariot", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["pick2"], T["f1end"]), (T["jam4"], T["f2end"]), (T["unload6"], T["f3end"]), (T["chariots8"], T["f4end"])]
        self.shakes = [(T["pick2"] - 0.1, 0.25, 3), (T["f1end"], 0.3, 4), (T["jam4"], 0.4, 6), (T["f2end"], 0.3, 4),
                       (T["unload6"], 0.3, 4), (T["f3end"], 0.3, 4), (T["chariots8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ small helpers
    def plate(self, c, key, x, y, k, a, wd=470.0, ht=120.0, size=60.0, fill=("#FDE68A", "#F59E0B"), col="#0B1220"):
        """A rounded plate with a label, (x, y) = its middle; k 0..1 pops it in."""
        if k <= 0.02:
            return
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-wd / 2, -ht / 2 + 5, wd, ht, 28), P("#0B1220", 0.45 * a))
        c.drawRRect(rr(-wd / 2, -ht / 2, wd, ht, 28), lin_paint(0, -ht / 2, 0, ht / 2, list(fill), None, a))
        c.drawRRect(rr(-wd / 2, -ht / 2, wd, ht, 28), P("#0B1220", 0.85 * a, stroke=6))
        sz = self.fit(key, size, wd - 70.0)
        self.say(c, key, 0, sz * 0.36, sz, col, a=a)
        c.restore()

    def kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def fit(self, key, size, maxw):
        """The font size (at most `size`) that keeps the label `key` within maxw pixels (Arabic labels are longer)."""
        s_ = self.L.get(key, key)
        if self.rtl and arabic.is_ar(s_):
            w = arabic.width_ar(s_, size * 1.05, "Tajawal-Bold")
        else:
            w = text_width(s_, size, "Poppins-Bold")
        return size * min(1.0, maxw / max(1.0, w))

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("hook", "reveal", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        if ph == "hook":
            self._front_hook(c, t, k, a)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a):
        T = self.T
        gy, sc = 1135.0, 1.9
        kt = clamp(self.kk(t, "tracks1", 0.4))
        kf = clamp(self.kk(t, "four1", 0.45))
        ki = clamp(self.kk(t, "inches1", 0.45))
        hot = 0.9 * kt * (1.0 - prog(t, T["tracks1"] + 0.5, T["tracks1"] + 1.0))
        rail_pair(c, 540.0, gy, GAUGE, a, s=sc * clamp(k), hot=hot)
        yh = gy - 67.0 * sc
        hw = GAUGE / 2.0 * sc
        if kf > 0.02:
            dim_arrow(c, 540.0 - hw * kf, 540.0 + hw * kf, yh, GOLD, 0.95 * a)
            for sx in (-1, 1):
                c.drawLine(540.0 + sx * hw, yh - 60, 540.0 + sx * hw, yh + 60, P(GOLD, 0.9 * a * kf, stroke=5))
        if kf > 0.02:
            self.plate(c, "u_width", 540.0, 750.0, kf, a, wd=520.0, ht=130.0, size=70.0)
        if ki > 0.02:
            for i in range(3):
                u = prog(t, T["inches1"] - 0.1 + 0.25 * i, T["inches1"] + 0.8 + 0.25 * i)
                if 0.0 < u < 1.0:
                    c.drawRRect(rr(540 - 260 - 60 * u, 750 - 65 - 40 * u, 520 + 120 * u, 130 + 80 * u, 28 + 30 * u), P(GOLD, 0.7 * (1 - u), stroke=5))

    def _front_reveal(self, c, t, k, a):
        T = self.T
        gy, sc = 1040.0, 0.7                                   # the three railways sit in the middle of the panel, not on its floor
        xs = (240.0, 545.0, 850.0)
        for i, x in enumerate(xs):
            kp = clamp(e_back(prog(t, T["picked11"] - 0.1 + 0.28 * i, T["picked11"] + 0.4 + 0.28 * i)))
            rail_pair(c, x, gy, GAUGE, a * clamp(kp * 1.5), s=sc * kp, ties=False)
            if kp > 0.02:
                c.drawRRect(rr(x - 150 * sc * 1.25 * kp, gy, 300 * sc * 1.25 * kp, 20 * sc * 1.3 * kp, 5), lin_paint(0, gy, 0, gy + 20, ["#92400E", "#5C2D06"], None, a))
        km = clamp(self.kk(t, "match11", 0.45))
        if km > 0.02:
            for x0, x1 in ((360.0, 430.0), (665.0, 735.0)):
                arrow(c, x0, gy - 90.0, x0 + (x1 - x0) * km, gy - 90.0, GOLD, 0.95 * a * km, w=9, head=24)
            self.say(c, "u_same", 540.0, gy - 190.0, 36, GOLD, a=clamp(km * 1.5) * a)
        kw = clamp(e_back(prog(t, T["copied11"] - 0.2, T["copied11"] + 0.5)))
        if kw > 0.02:
            wagon_front(c, 240.0, gy - 82.0 * sc - 150.0 * (1.0 - kw), sc, a * clamp(kw * 1.5))
            if kw > 0.6:
                self.say(c, "u_old", 240.0, 700, 32, "#E2E8F0", a=clamp(kw * 1.5) * a)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        track_run(c, 540.0, 700.0, 1185.0, 330.0 * clamp(k), a=a, t=t)
        add_glow(c, 540, 700, 230, "#FDE68A", 0.55 * clamp(k))
        for dx, dy, ss_, ph_ in ((-400, -250, 1.0, 0.0), (390, -270, 0.8, 1.7), (-370, 130, 0.7, 3.1), (400, 90, 0.9, 2.2)):
            star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["copied11"] - 0.4, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: odd (break1: the odd number; fix1: a horse wagon on the rails)
    def draw_odd(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break1", "fix1"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if first:
            self._odd_break(c, t, k, a)
        else:
            self._odd_fix(c, t, a)
        self._end(c)

    def _odd_break(self, c, t, k, a):
        T = self.T
        ko = clamp(self.kk(t, "odd2", 0.45))
        kw = clamp(self.kk(t, "world2", 0.45))
        if kw > 0.02:
            add_glow(c, 285.0, 905.0, 260 * kw, "#7DD3FC", 0.45 * kw * a)
        globe(c, 285.0, 905.0, 150.0 * clamp(k), a, rot=t * 0.8)
        self.plate(c, "u_width", 715.0, 840.0, ko, a, wd=520.0, ht=130.0, size=66.0)
        self.q(c, t, T["pick2"], 735.0, 700.0, 150)

    def _odd_fix(self, c, t, a):
        T = self.T
        gy = 1150.0
        kr = clamp(e_back(prog(t, self.tl.s("fix1") - 0.1, self.tl.s("fix1") + 0.4)))
        rail_pair(c, 540.0, gy, GAUGE, a * clamp(kr * 1.5), s=kr)
        kw = clamp(e_back(prog(t, T["early3"] - 0.1, T["early3"] + 0.6)))          # the wagon comes in with the word "early"
        rolling = clamp(prog(t, T["roll3"] - 0.1, T["roll3"] + 0.3))
        bob = 2.5 * math.sin(t * 28.0) * rolling
        if kw > 0.02:
            wagon_front(c, 540.0, gy - 82.0 - 280.0 * (1.0 - kw) + bob, 1.0, a * clamp(kw * 1.5))
            self.say(c, "u_wagon", 540.0, 690, 34, "#E2E8F0", a=clamp(kw * 1.5) * a)
        if rolling > 0.05:
            dim_arrow(c, 540.0 - 140 * rolling, 540.0 + 140 * rolling, gy - 82.0 - 60.0, GOLD, 0.95 * a * rolling, w=6, head=16)
            self.say(c, "u_same", 540.0, gy - 82.0 - 18.0, 28, GOLD, a=clamp(rolling * 1.5) * a)
            for sx in (-1, 1):
                for i in range(3):
                    u = (t * 2.2 + i / 3.0) % 1.0
                    c.drawCircle(540.0 + sx * (180.0 + 18 + 70.0 * u), gy - 90.0 - 8 * i, 10 + 14 * u, P("#E7E5E4", 0.55 * a * rolling * (1.0 - u)))

    def ui_odd(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("oddc", s("break1") + 0.1, CYAN, 46), ("whyc", T["world2"] - 0.2, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["pick2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["pick2"] + 0.1, 1.0)
        else:
            self.seq([("earlyc", s("fix1") + 0.1, CYAN, 40), ("rollc", T["roll3"] - 0.4, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: wheel (break2: a tight wheel jams; fix2: half an inch of room)
    def draw_wheel(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        wx, wy, ws = 540.0, 1165.0, 1.5
        cl = wx - 180.0 * ws + 20.0 * ws                # the inner face of the left rail head
        cr = wx + 180.0 * ws - 20.0 * ws
        fy = wy + (-82.0 + 14.0) * ws                    # where a flange meets a rail head
        if first:
            kt = clamp(self.kk(t, "tight4", 0.45))
            kj = clamp(self.kk(t, "jam4", 0.4))
            hot = kj * (0.7 + 0.3 * math.sin(t * 19.0))
            jx, jy = 4.0 * kj * math.sin(t * 61.0), 3.0 * kj * math.cos(t * 47.0)
            wheelset(c, wx + jx, wy + jy, ws * clamp(k), a, gap=0.0, hot=hot, t=t)
            kw_ = clamp(self.kk(t, "wheels4", 0.45))
            if kw_ > 0.02:
                self.say(c, "u_wheel", 150.0, 905.0, 34, "#E2E8F0", a=clamp(kw_ * 1.5) * a)
                arrow(c, 215.0, 905.0, 252.0, 905.0, "#E2E8F0", 0.9 * a * kw_, w=5, head=14)
                self.say(c, "u_axle", 540.0, 705.0, 32, "#E2E8F0", a=clamp(kw_ * 1.5) * a)
            if kt > 0.02:
                self.say(c, "u_tight", 540.0, 985.0, 40, ORG, a=clamp(kt * 1.5) * a)
                arrow(c, 450.0, 1000.0, cl + 30.0, fy - 6, ORG, 0.95 * a * kt, w=6, head=18)
                arrow(c, 630.0, 1000.0, cr - 30.0, fy - 6, ORG, 0.95 * a * kt, w=6, head=18)
            if kj > 0.05:
                c.save()
                c.translate(540.0, 880.0)
                c.rotate(-6.0 + 2.0 * math.sin(t * 40.0))
                self.say(c, "u_jam", 0, 0, 110 * clamp(kj), RL, a=a)
                c.restore()
        else:
            kh = clamp(self.kk(t, "half5", 0.45))
            gap = 26.0 * e_out(prog(t, T["half5"] - 0.1, T["half5"] + 0.9))
            wheelset(c, wx, wy, ws, a, gap=gap, hot=0.0, t=t)
            xf0, xf1 = cl, cl + gap * ws
            if kh > 0.02 and gap > 3.0:
                for xx in (xf0, xf1):
                    c.drawLine(xx, fy - 40, xx, fy + 40, P(GOLD, 0.95 * a, stroke=4))
                dim_arrow(c, xf0, xf1, fy + 6, GOLD, 0.95 * a, w=5, head=12)
            kr = clamp(self.kk(t, "room5", 0.45))
            ko = clamp(self.kk(t, "odd5", 0.45))
            if kr > 0.02:
                al = clamp(kr * 1.5) * (1.0 - clamp(ko * 1.5)) * a
                c.drawLine((xf0 + xf1) / 2.0, fy + 36, 470.0, 940.0, P(GOLD, 0.8 * al, stroke=4))
                self.say(c, "u_room", 560.0, 940.0, 44, GOLD, a=al)
            if ko > 0.02:
                self.say(c, "u_eight", 540.0, 868.0, self.fit("u_eight", 54, 420), "#E2E8F0", a=clamp(ko * 1.5) * a)
                self.plate(c, "u_plus", 540.0, 985.0, ko, a, wd=380.0, ht=100.0, size=54.0)
                star4(c, 735.0, 940.0, 0.9 * ko, 0.9)
        self._end(c)

    def ui_wheel(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("tightc", s("break2") + 0.1, CYAN, 46), ("jamc", T["jam4"] - 0.3, WARN, 48)], s("fix2") - 0.1)
            self.badge("alert", T["jam4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["jam4"] + 0.1, 1.0)
        else:
            self.seq([("halfc", s("fix2") + 0.1, CYAN, 42), ("oddhc", T["odd5"] - 0.4, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: meet (break3: two widths, crates reloaded; fix3: a law, the wide rails move in)
    def draw_meet(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if first:
            self._meet_break(c, t, k, a)
        else:
            self._meet_fix(c, t, a)
        self._end(c)

    def _meet_break(self, c, t, k, a):
        T = self.T
        gy, sc = 1150.0, 0.85
        nx, wx = 262.0, 745.0
        rail_pair(c, nx, gy, GAUGE, a, s=sc * clamp(k))
        yh = gy - 67.0 * sc
        dim_arrow(c, nx - GAUGE / 2 * sc, nx + GAUGE / 2 * sc, yh - 36, "#E2E8F0", 0.9 * a * clamp(k), w=5, head=14)
        self.say(c, "u_width", nx, 870, self.fit("u_width", 40, 380), "#E2E8F0", a=a)
        deck(c, nx, gy - 82.0 * sc - 14, 260.0, a * clamp(k))
        k7 = clamp(self.kk(t, "seven6", 0.45))
        if k7 > 0.02:
            rail_pair(c, wx, gy, WIDE, a * clamp(k7 * 1.5), s=sc * k7)
            dim_arrow(c, wx - WIDE / 2 * sc * k7, wx + WIDE / 2 * sc * k7, yh - 36, GOLD, 0.95 * a, w=5, head=14)
            self.say(c, "u_seven", wx, 870, 46, GOLD, a=clamp(k7 * 1.5) * a)
            deck(c, wx, gy - 82.0 * sc - 14, 400.0 * k7, a * clamp(k7 * 1.5))
        ks = clamp(self.kk(t, "steady6", 0.45))
        if ks > 0.02:
            wave(c, wx - 150.0, wx + 150.0, 945.0, 7.0 * (1.0 - 0.5 * ks), 46.0, ph=t * 7.0, col=GL, a=0.95 * a * ks, w=7, env=None)
            self.say(c, "u_steady", wx, 915, 30, GL, a=clamp(ks * 1.5) * a)
        crates0 = ((wx - 95.0, 0.0), (wx, 0.0), (wx + 95.0, 0.0))
        crates1 = ((nx - 72.0, 0.0), (nx, 0.0), (nx + 72.0, 0.0))
        ybase = gy - 82.0 * sc - 14 - 36.0 * 0.9
        for i in range(3):
            u = prog(t, T["unload6"] + 0.22 * i - 0.1, T["unload6"] + 0.22 * i + 0.9)
            ee = e_io(u)
            x0, x1 = crates0[i][0], crates1[i][0]
            x = lerp(x0, x1, ee)
            y = ybase - 200.0 * math.sin(math.pi * ee)
            if k7 > 0.5 or u > 0:
                crate(c, x, y, 0.9 * (clamp(k7) if u <= 0 else 1.0), a)
        kr = clamp(self.kk(t, "unload6", 0.45))
        if kr > 0.02:
            arc_arrow(c, 505.0, 1050.0, 250.0, 215.0, 325.0, ORG, a * kr, w=8, head=22)
            self.say(c, "u_reload", 505.0, 780, 36, ORG, a=clamp(kr * 1.5) * a)

    def _meet_fix(self, c, t, a):
        T = self.T
        gy, sc = 1150.0, 1.0
        rx = 600.0
        kl = clamp(e_back(prog(t, T["law7"] - 0.2, T["law7"] + 0.55)))
        if kl > 0.02:
            law_page(c, 200.0, 800.0, 1.1 * kl, a * clamp(kl * 1.5), seal=clamp(prog(t, T["law7"] + 0.2, T["law7"] + 0.6)))
            self.say(c, "u_law", 200.0, 985, 34, GOLD, a=clamp(kl * 1.5) * a)
        kw = e_io(prog(t, T["wide7"] - 0.1, T["wide7"] + 1.1))
        gauge = lerp(WIDE, GAUGE, kw)
        rail_pair(c, rx, gy, gauge, a, s=sc)
        yh = gy - 67.0 * sc
        kn = clamp(self.kk(t, "narrow7", 0.45))
        if kn > 0.02:
            for sx in (-1, 1):
                c.drawLine(rx + sx * GAUGE / 2 * sc, yh - 170, rx + sx * GAUGE / 2 * sc, yh + 40, P(GOLD, 0.75 * a * kn, stroke=3))
            self.say(c, "u_width", rx + 60.0, 760, self.fit("u_width", 42, 420), GOLD, a=clamp(kn * 1.5) * a)
        if 0.02 < kw < 0.98:
            for sx in (-1, 1):
                x_out = rx + sx * (WIDE / 2 + 80) * sc
                x_in = rx + sx * (gauge / 2 + 60) * sc
                arrow(c, x_out, yh - 90, x_in, yh - 90, ORG, 0.95 * a, w=8, head=22)

    def ui_meet(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("sevenc", s("break3") + 0.1, CYAN, 42), ("meetc", T["unload6"] - 0.5, WARN, 40)], s("fix3") - 0.1)
            self.badge("alert", T["unload6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["unload6"] + 0.1, 1.0)
        else:
            self.seq([("lawc", s("fix3") + 0.1, CYAN, 40), ("matchc", T["wide7"] - 0.4, GOOD, 40)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: chariot (break4: the story; fix4: it is a myth, a mine wagon)
    def draw_chariot(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if first:
            self._chariot_break(c, t, k, a)
        else:
            self._chariot_fix(c, t, a)
        self._end(c)

    def _chariot_break(self, c, t, k, a):
        T = self.T
        ks = clamp(self.kk(t, "story8", 0.45))
        kr = clamp(self.kk(t, "roman8", 0.45))
        kc = clamp(self.kk(t, "chariots8", 0.45))
        chariot(c, 360.0, 1130.0, 1.4 * clamp(k), a, t=t * (1.0 if kc > 0.3 else 0.0))
        if kr > 0.02:
            self.say(c, "u_roman", 440.0, 1185, 34, GOLD, a=clamp(kr * 1.5) * a)
        if ks > 0.02:
            think_cloud(c, 790.0, 790.0, 1.6 * ks, a * clamp(ks * 1.5), t=t, tail_from=(640.0, 940.0))
            self.say(c, "u_width", 790.0, 805, self.fit("u_width", 38, 310) * clamp(ks), "#0B1220", a=a)
        if kc > 0.02:
            self.q(c, t, T["chariots8"], 930.0, 960.0, 110)

    def _chariot_fix(self, c, t, a):
        T = self.T
        km = clamp(self.kk(t, "myth9", 0.45))
        kr = clamp(self.kk(t, "racing9", 0.45))
        kn = clamp(self.kk(t, "mine9", 0.45))
        chariot(c, 250.0, 1110.0, 0.95, a * (1.0 - 0.4 * km), t=0.0)
        if km > 0.02:
            xmark(c, 340.0, 990.0, 2.4 * km, a, size=44, lw=14)
            c.save()
            c.translate(300.0, 760.0)
            c.rotate(-8.0)
            c.scale(km, km)
            c.drawRRect(rr(-190, -64, 380, 128, 22), P("#0B1220", 0.55 * a))
            c.drawRRect(rr(-190, -64, 380, 128, 22), P("#FEE2E2", 0.92 * a, stroke=8))
            self.say(c, "u_myth", 0, 36, 92, RL, a=a)
            c.restore()
        if kr > 0.02:
            self.say(c, "u_race", 250.0, 1178, 28, "#E2E8F0", a=clamp(kr * 1.5) * a)
            c.drawLine(470, 900, 470, 1010, P("#E2E8F0", a * kr, stroke=6))
            checker(c, 472, 900, 100 * kr, 56, cols=6, rows=4, a=a * clamp(kr * 1.5))
        if kn > 0.02:
            gx = 760.0
            c.drawRRect(rr(540, 1103, 440, 12, 5), P("#94A3B8", a * clamp(kn * 1.5)))
            for i in range(8):
                c.drawRRect(rr(548 + i * 56, 1115, 22, 14, 3), P("#92400E", a * clamp(kn * 1.5)))
            mine_cart(c, gx + 160.0 * (1.0 - kn), 1100.0, 1.3, a * clamp(kn * 1.5), load=1.0)
            self.say(c, "u_mine", gx, 790, 32, GL, a=clamp(kn * 1.5) * a)
            check_mark(c, gx + 175.0, 850.0, clamp(kn), 1.0, size=30, lw=12)

    def ui_chariot(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("storyc", s("break4") + 0.1, CYAN, 42), ("setc", T["chariots8"] - 0.4, WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["chariots8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["chariots8"] + 0.1, 1.0)
        else:
            self.seq([("mythc", s("fix4") + 0.1, WARN, 46), ("minec", T["mine9"] - 0.5, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: a finish line and a camera)
    def draw_teaser(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        checker(c, 640.0, 640.0, 90.0, 540.0 * clamp(k), cols=2, rows=14, a=a)
        c.drawLine(300.0, 910.0, 640.0, 910.0, P(CYAN, 0.45 * a, stroke=5))
        kb = clamp(k)
        c.drawRRect(rr(90.0, 810.0, 250.0 * kb, 190.0 * kb, 26), lin_paint(0, 810, 0, 1000, ["#64748B", "#1E293B"], None, a))
        c.drawRRect(rr(90.0, 810.0, 250.0 * kb, 190.0 * kb, 26), P(INK8, 0.85 * a, stroke=5))
        c.drawRRect(rr(130.0, 785.0, 80.0 * kb, 32.0 * kb, 8), P("#475569", a))
        lens_cam(c, 255.0, 910.0, 78.0 * kb, a, glow=clamp(g))
        add_glow(c, 685.0, 910.0, 300 * clamp(g), "#FDE68A", 0.6 * clamp(g))
        for i in range(3):
            u = prog(t, T["next10"] - 0.1 + 0.28 * i, T["next10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(685.0, 910.0, lerp(40, 340, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1160, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (60 percent and 1,435 mm)
    def draw_stat(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        mx = (lambda x: 1080.0 - x) if self.rtl else (lambda x: x)
        kd = clamp(e_back(prog(t, T["sixty12"] - 0.1, T["sixty12"] + 0.45)))
        ep = e_io(prog(t, T["sixty12"] - 0.1, T["sixty12"] + 1.6))
        gx = mx(300.0)
        globe(c, gx, 900.0, 100.0 * clamp(kd), a * clamp(kd * 1.5), rot=t * 0.7)
        ring_pct(c, gx, 900.0, 150.0 * clamp(kd), 0.60 * ep, a * clamp(kd * 1.5), w=38.0)
        km = clamp(e_back(prog(t, T["thousand12"] - 0.1, T["thousand12"] + 0.45)))
        rx, gy, sc = mx(780.0), 1120.0, 0.95
        rail_pair(c, rx, gy, GAUGE, a * clamp(km * 1.5), s=sc * km)
        if km > 0.02:
            yh = gy - 67.0 * sc
            dim_arrow(c, rx - GAUGE / 2 * sc * km, rx + GAUGE / 2 * sc * km, yh - 30, GOLD, 0.95 * a, w=6, head=18)
            self.say(c, "u_mm", rx, 880.0, 44, GOLD, a=clamp(km * 1.5) * a)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (real rails agree, toy pieces never fit)
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        ka = clamp(self.kk(t, "agreed14", 0.45))
        kt = clamp(self.kk(t, "toy14", 0.45))
        kf = clamp(self.kk(t, "fit14", 0.45))
        rail_pair(c, 540.0, 870.0, GAUGE, a, s=0.9 * clamp(k))            # the rails come in with the beat
        if ka > 0.02:
            self.say(c, "u_real", 540.0, 690, 38, GOLD, a=clamp(ka * 1.5) * a)
            check_mark(c, 840.0, 760.0, clamp(ka), 1.0, size=34, lw=13)
        if kt > 0.02:
            u = e_io(prog(t, T["toy14"] - 0.1, T["fit14"] - 0.1))
            lx = lerp(-100.0, 365.0, u)
            rx = lerp(1180.0, 715.0, u)
            toy_piece(c, lx, 1050.0, 1.15, a * clamp(kt * 1.5), left="slot", right="peg")
            toy_piece(c, rx, 1050.0, 1.15, a * clamp(kt * 1.5), left="peg", right="slot", ang=0.0)
            self.say(c, "u_toy", 540.0, 1160, 30, "#E2E8F0", a=clamp(kt * 1.5) * a)
        if kf > 0.02:
            xmark(c, 540.0, 1050.0, 1.8 * kf, a, size=34, lw=11)
            self.say(c, "u_nofit", 540.0, 940, 40, WARN, a=clamp(kf * 1.5) * a)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["toy14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 501), -10), (0.1, sfx.pop(502), -6), (T["tracks1"], sfx.clank(520.0, 0.35, 503), -12),
              (T["four1"], sfx.pop(504), -6), (T["inches1"], sfx.pop(505), -6), (T["inches1"] + 0.1, sfx.ding(), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 506), -6), (T["odd2"], sfx.pop(507), -6), (T["world2"], sfx.pop(508), -6),
               (T["pick2"], sfx.pop(509), -6), (T["pick2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 510), -6), (T["early3"] - 0.1, sfx.click(511), -6), (T["early3"] + 0.1, sfx.thunk(512), -6),
               (T["roll3"], sfx.whirr(0.7, 150.0, 240.0, 513), -18), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 514), -6), (T["wheels4"], sfx.pop(515), -6), (T["tight4"], sfx.pop(516), -6),
               (T["jam4"], sfx.clank(300.0, 0.4, 517), -8), (T["jam4"] + 0.05, sfx.sizzle(0.6, 518), -14), (T["jam4"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 519), -6), (T["half5"], sfx.pop(520), -6), (T["room5"], sfx.click(521), -6),
               (T["odd5"], sfx.pop(522), -4), (T["odd5"] + 0.1, sfx.sparkle(0.7, 7, 523), -8), (T["f2end"], sfx.ding(), -8),
               (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 524), -6), (T["seven6"], sfx.pop(525), -6), (T["steady6"], sfx.pop(526), -6)]
        ev += [(T["unload6"] + 0.22 * i, sfx.thunk(527 + i), -8) for i in range(3)]
        ev += [(T["unload6"] + 0.9, sfx.womp(), -10), (T["unload6"] + 1.0, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 530), -6), (T["law7"], sfx.pop(531), -6), (T["law7"] + 0.3, sfx.thunk(532), -6),
               (T["narrow7"], sfx.pop(533), -6), (T["wide7"], sfx.whoosh(0.8, False, 534), -8), (T["wide7"] + 1.0, sfx.clank(420.0, 0.3, 535), -10),
               (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 536), -6), (T["story8"], sfx.pop(537), -6), (T["roman8"], sfx.pop(538), -6),
               (T["chariots8"], sfx.pop(539), -6), (T["chariots8"] + 0.1, sfx.womp(), -10), (T["chariots8"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 540), -6), (T["myth9"], sfx.thud(0.3), -8), (T["myth9"] + 0.05, sfx.snap(541), -8),
               (T["racing9"], sfx.pop(542), -6), (T["mine9"], sfx.thunk(543), -6), (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(544), 0), (T["follow"] - 0.15, sfx.pop(545), -4), (T["next10"], sfx.snap(546), -4),
               (T["next10"] + 0.05, sfx.sparkle(0.8, 8, 547), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 548), -6), (T["picked11"], sfx.pop(549), -6), (T["picked11"] + 0.28, sfx.pop(550), -8),
               (T["picked11"] + 0.56, sfx.pop(551), -8), (T["match11"], sfx.click(552), -6), (T["copied11"], sfx.thunk(553), -6),
               (T["copied11"] + 0.2, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 554), -6), (T["s1"], sfx.pop(555), -3), (T["s2"], sfx.pop(556), -3),
               (T["sixty12"], sfx.riser(0.8, 557), -14), (T["thousand12"], sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(558), -2), (T["cong2"], sfx.sparkle(1.4, 18, 559), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 560), -6), (T["agreed14"], sfx.pop(561), -6), (T["agreed14"] + 0.3, sfx.ding(), -10),
               (T["toy14"], sfx.pop(562), -6), (T["fit14"], sfx.thud(0.2), -8), (T["fit14"] + 0.1, sfx.womp(), -10)]
        return ev


NAME = "railgauge"
EPISODE = RailGauge
