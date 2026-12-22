"""Episode 185 - the phone signal from space, "a phone tower in space" (STYLE v4, look 3).  Some normal phones can text a satellite.  A phone is a
weak little radio, so the satellite, hundreds of kilometers up, unfolds a giant antenna (a big ear); the satellite flies more than seven
kilometers every second, so like an ambulance siren its signal is squeezed and stretched, and the network predicts the change and undoes it
before the phone hears it; the answer also comes back late (the trip is long), so the network fixes the timing and the phone thinks it talks to
a tower; the satellite is overhead for only a few minutes, so the call moves to the next satellite and the signal stays aimed at one patch of
ground.  One company says its antenna spans nearly 2,400 square feet (about a tennis court); the satellite serving you changes every 5-10
minutes (the researched brief claude/build-it-phone-satellite-dec-8.md).  Made-up pictures only: no company, brand, phone model or country.

Sets: front (hook: a phone texts a satellite; reveal: phone, satellite with a giant antenna and the network; closer: a satellite serves a phone
on a patch of ground), weak (break1: the weak signal dies before the folded satellite; fix1: the antenna unfolds and catches it), shift (break2:
the satellite flies and its waves bunch up like an ambulance siren; fix2: the network turns the squeezed wave back into a clean one), delay (break3:
the answer lands in the wrong time slot; fix3: the network shifts it into the right slot and the phone thinks of a tower), pass (break4: the
satellite crosses the sky in minutes; fix4: the next satellite takes over the same patch), teaser (cta: an engine valve), stat (an antenna next to
a tennis court; satellites handing over every 5-10 minutes), tag (a person holds a phone up to the sky).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from b9util import *  # noqa: F401,F403
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WALL = ("#1E2A4A", "#121A36")


def msg_bubble(c, x, y, s=1.0, a=1.0, col="#F8FAFC", dots=True, t=0.0):
    """A little chat bubble with three dots, (x, y) = its middle; about 90 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-45, -30, 90, 60, 20), P(col, a))
    poly(c, [(-18, 28), (-30, 52), (2, 28)], col, a)
    c.drawRRect(rr(-45, -30, 90, 60, 20), P("#0B1220", 0.75 * a, stroke=3.5))
    if dots:
        for i in range(3):
            c.drawCircle(-20 + 20 * i, -2 - 4 * max(0.0, math.sin(t * 8 - i)), 6, P("#0B1220", 0.85 * a))
    c.restore()


def net_box(c, x, y, s=1.0, a=1.0, glow=0.0):
    """The network: a box with a small phone mast inside, (x, y) = its middle; 200 wide and 160 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-100, -80, 200, 160, 24), lin_paint(0, -80, 0, 80, ["#334155", "#1E293B"], None, a))
    c.drawRRect(rr(-100, -80, 200, 160, 24), P("#7DD3FC", 0.9 * a, stroke=5))
    phone_mast(c, 0, 62, 0.24, a, t=0.0, arcs=0.0)
    if glow > 0.01:
        add_glow(c, 0, 0, 170, "#34D399", 0.4 * glow * a)
    c.restore()


class SpaceSignal(Room5, Mix, EpisodeV2):
    BUILD_NO = 185
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "PHONE TOWER IN SPACE", "ar_sa": "برج جوال في الفضاء"}
    EMPH = {"en": ["PHONES", "TEXT", "SATELLITE", "WEAK", "RADIO", "ANTENNA", "EAR", "SEVEN", "SIREN", "SQUEEZED", "STRETCHED", "NETWORK",
                   "PREDICTS", "UNDOES", "LATE", "TIMING", "TOWER", "OVERHEAD", "MINUTES", "NEXT", "AIMED", "PATCH", "FOLLOW", "VALVE",
                   "CONGRATS", "YOURSELF", "SKY", "SHIFT", "TWENTY", "FIVE"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الجوالات", "رسالة", "قمر", "القمر", "راديو", "ضعيف", "هوائي", "أذن", "سبعة", "صفّارة",
                                                    "تنضغط", "وتتمدد", "الشبكة", "تحسب", "تلغيه", "متأخر", "التوقيت", "برج", "دقايق", "الجاي",
                                                    "موجّهة", "البقعة", "تابعنا", "صمام", "ومبروك", "بنفسك", "للسما", "مئتين", "خمس"]]}
    KEYS = {"ar_sa": {
        ("hook", "PHONES"): "الجوالات", ("hook", "TEXT"): "رساله", ("hook", "SATELLITE"): "قمر",
        ("break1", "PHONE"): "الجوال", ("break1", "WEAK"): "ضعيف", ("break1", "RADIO"): "راديو", ("break1", "HEAR"): "يسمعه",
        ("fix1", "SATELLITE"): "القمر", ("fix1", "HUNDREDS"): "بمئات", ("fix1", "UNFOLDS"): "يفتح", ("fix1", "EAR"): "اذن",
        ("break2", "FLIES"): "يطير", ("break2", "SEVEN"): "سبعه", ("break2", "SIREN"): "صفاره", ("break2", "SQUEEZED"): "تنضغط",
        ("break2", "STRETCHED"): "تتمدد",
        ("fix2", "NETWORK"): "الشبكه", ("fix2", "PREDICTS"): "تحسب", ("fix2", "UNDOES"): "تلغيه", ("fix2", "HEARS"): "يسمعه",
        ("break3", "ANSWER"): "الرد", ("break3", "LATE"): "متاخر", ("break3", "TRIP"): "المسافه", ("break3", "LONG"): "طويله",
        ("fix3", "NETWORK"): "الشبكه", ("fix3", "TIMING"): "التوقيت", ("fix3", "PHONE"): "الجوال", ("fix3", "TOWER"): "برج",
        ("break4", "OVERHEAD"): "فوقك", ("break4", "FEW"): "قليله", ("break4", "MINUTES"): "دقايق",
        ("fix4", "CALL"): "المكالمه", ("fix4", "NEXT"): "الجاي", ("fix4", "SATELLITE"): "قمر", ("fix4", "AIMED"): "موجهه", ("fix4", "PATCH"): "البقعه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "VALVE"): "صمام",
        ("reveal", "SATELLITE"): "القمر", ("reveal", "ANTENNA"): "هوائي", ("reveal", "SHIFT"): "تصلح", ("reveal", "TIMING"): "الشغل",
        ("stat", "TWENTY"): "مئتين", ("stat", "FIVE"): "خمس",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "YES"): "اكيد", ("tag", "HOLD"): "ترفع", ("tag", "SKY"): "للسما"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: an engine valve"),
                   "stat": [("2,400 SQ FT", "ANTENNA, A COMPANY SAYS"), ("5-10 MIN", "THEN THE NEXT SATELLITE")],
                   "L": {"name": "PHONE TOWER IN SPACE", "hookc": "A NORMAL PHONE TEXTS A SATELLITE", "weakc": "A PHONE IS A WEAK LITTLE RADIO",
                         "hearc": "HOW CAN A SATELLITE HEAR IT?", "earc": "A GIANT ANTENNA: A BIG EAR", "spdc": "IT FLIES 7+ KM EVERY SECOND",
                         "sqzc": "LIKE A SIREN, THE SIGNAL IS SQUEEZED", "netc": "THE NETWORK UNDOES THE CHANGE", "latec": "THE ANSWER COMES BACK LATE",
                         "fixtc": "THE NETWORK FIXES THE TIMING", "overc": "OVERHEAD FOR ONLY A FEW MINUTES", "nextc": "THE CALL MOVES TO THE NEXT ONE",
                         "rv1": "A GIANT ANTENNA HEARS THE PHONE", "rv2": "THE NETWORK FIXES SHIFT AND TIMING", "tag1": "YES, YOU STILL HOLD IT UP",
                         "tag2": "UP TO THE SKY", "u_msg": "TEXT", "u_sat": "SATELLITE", "u_phone": "PHONE", "u_weak": "WEAK", "u_up": "HUNDREDS OF KM",
                         "u_ear": "A BIG EAR", "u_sqz": "SQUEEZED", "u_str": "STRETCHED", "u_siren": "LIKE A SIREN", "u_speed": "7+ KM / SECOND",
                         "u_pred": "PREDICTS THE CHANGE", "u_net": "NETWORK", "u_exp": "EXPECTED", "u_late": "LATE", "u_ok": "ON TIME",
                         "u_tower": "A TOWER?", "u_min": "A FEW MINUTES", "u_patch": "SAME PATCH", "u_court": "ABOUT A TENNIS COURT",
                         "u_shift": "SHIFT", "u_timing": "TIMING", "u_next": "NEXT", "u_five": "5-10 MINUTES"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: صمام المحرّك"),
                      "stat": [("220 متر مربع", "هوائي، حسب كلام شركة"), ("5-10 دقايق", "وبعدها قمر ثاني")],
                      "L": {"name": "برج جوال في الفضاء", "hookc": "جوال عادي يرسل لقمر صناعي", "weakc": "الجوال راديو صغير وضعيف",
                            "hearc": "كيف يسمعه القمر؟", "earc": "هوائي ضخم، أذن كبيرة", "spdc": "يطير أكثر من 7 كيلومترات في الثانية",
                            "sqzc": "مثل الصفّارة، الإشارة تنضغط", "netc": "الشبكة تلغي التغيير", "latec": "الرد يوصل متأخر",
                            "fixtc": "الشبكة تضبط التوقيت", "overc": "فوقك دقايق قليلة بس", "nextc": "المكالمة تنتقل للقمر الجاي",
                            "rv1": "هوائي ضخم يسمع الجوال", "rv2": "والشبكة تصلّح باقي الشغل", "tag1": "وراح تظل ترفع جوالك",
                            "tag2": "للسما", "u_msg": "رسالة", "u_sat": "قمر صناعي", "u_phone": "جوال", "u_weak": "ضعيف", "u_up": "مئات الكيلومترات",
                            "u_ear": "أذن كبيرة", "u_sqz": "انضغاط", "u_str": "تمدد", "u_siren": "مثل الصفّارة", "u_speed": "7+ كم / ثانية",
                            "u_pred": "تحسب التغيير", "u_net": "الشبكة", "u_exp": "المتوقع", "u_late": "متأخر", "u_ok": "في وقته",
                            "u_tower": "برج؟", "u_min": "دقايق قليلة", "u_patch": "نفس البقعة", "u_court": "تقريبا ملعب تنس",
                            "u_shift": "الانزياح", "u_timing": "التوقيت", "u_next": "الجاي", "u_five": "5-10 دقايق"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "phones1": ("hook", "PHONES", 0.25), "text1": ("hook", "TEXT", 0.5), "sat1": ("hook", "SATELLITE", 0.8),
            "phone2": ("break1", "PHONE", 0.1), "weak2": ("break1", "WEAK", 0.3), "radio2": ("break1", "RADIO", 0.5), "hear2": ("break1", "HEAR", 0.9),
            "sat3": ("fix1", "SATELLITE", 0.1), "up3": ("fix1", "HUNDREDS", 0.3), "unfold3": ("fix1", "UNFOLDS", 0.5), "ear3": ("fix1", "EAR", 0.85),
            "flies4": ("break2", "FLIES", 0.1), "seven4": ("break2", "SEVEN", 0.3), "siren4": ("break2", "SIREN", 0.6),
            "sqz4": ("break2", "SQUEEZED", 0.8), "str4": ("break2", "STRETCHED", 0.95),
            "net5": ("fix2", "NETWORK", 0.1), "pred5": ("fix2", "PREDICTS", 0.3), "undo5": ("fix2", "UNDOES", 0.55), "hears5": ("fix2", "HEARS", 0.9),
            "ans6": ("break3", "ANSWER", 0.15), "late6": ("break3", "LATE", 0.45), "trip6": ("break3", "TRIP", 0.8), "long6": ("break3", "LONG", 0.95),
            "net7": ("fix3", "NETWORK", 0.1), "timing7": ("fix3", "TIMING", 0.3), "phone7": ("fix3", "PHONE", 0.6), "tower7": ("fix3", "TOWER", 0.9),
            "over8": ("break4", "OVERHEAD", 0.4), "few8": ("break4", "FEW", 0.7), "min8": ("break4", "MINUTES", 0.9),
            "call9": ("fix4", "CALL", 0.1), "next9": ("fix4", "NEXT", 0.4), "sat9": ("fix4", "SATELLITE", 0.55), "aimed9": ("fix4", "AIMED", 0.8),
            "patch9": ("fix4", "PATCH", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "VALVE", 0.85),
            "sat11": ("reveal", "SATELLITE", 0.1), "ant11": ("reveal", "ANTENNA", 0.4), "shift11": ("reveal", "SHIFT", 0.7), "timing11": ("reveal", "TIMING", 0.9),
            "tw12": ("stat", "TWENTY", 0.2), "five12": ("stat", "FIVE", 0.75),
            "cong13": ("closer", "CONGRATS", 0.16),
            "yes14": ("tag", "YES", 0.1), "hold14": ("tag", "HOLD", 0.5), "sky14": ("tag", "SKY", 0.92)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["phones1", "text1"], 0.5)
        chain(T, ["phone2", "weak2", "radio2", "hear2"], 0.5)
        chain(T, ["sat3", "up3", "unfold3", "ear3"], 0.6)
        chain(T, ["flies4", "seven4", "sqz4", "str4"], 0.6)
        chain(T, ["net5", "pred5", "undo5", "hears5"], 0.6)
        chain(T, ["ans6", "late6", "trip6", "long6"], 0.5)
        chain(T, ["net7", "timing7", "phone7", "tower7"], 0.6)
        chain(T, ["over8", "min8"], 0.6)
        chain(T, ["call9", "aimed9", "patch9"], 0.7)
        chain(T, ["sat11", "ant11", "shift11", "timing11"], 0.7)
        chain(T, ["yes14", "hold14", "sky14"], 0.6)
        T["hand9"] = min(T["next9"], T["sat9"])
        T["f1end"] = min(T["ear3"] + 1.5, s("break2") - 0.5)
        T["f2end"] = min(T["hears5"] + 1.5, s("break3") - 0.5)
        T["f3end"] = min(T["tower7"] + 1.5, s("break4") - 0.5)
        T["f4end"] = min(T["patch9"] + 1.6, s("cta") - 0.5)
        T["s1"] = max(T["tw12"], s("stat") + 0.9)
        T["s2"] = max(T["five12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "weak", 1), ("break2", "shift", -1), ("break3", "delay", 1), ("break4", "pass", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["hear2"], T["f1end"]), (T["str4"], T["f2end"]), (T["long6"], T["f3end"]), (T["min8"], T["f4end"])]
        self.shakes = [(T["hear2"] - 0.1, 0.25, 3), (T["f1end"], 0.3, 4), (T["str4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["long6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["min8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    def _kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def _frame(self, c, t, allowed, first_lab=None):
        s = self.tl.s
        ph = self._begin(c, t, self.phase(t), allowed)
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == (first_lab or allowed[0])
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        return ph, first, k, clamp(k * 1.5)

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "reveal", "closer"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if ph == "hook":
            self._front_hook(c, t, k, a, kk)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a, kk)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a, kk):
        T = self.T
        kp = clamp(kk("phones1", 0.45))
        ks = clamp(kk("sat1", 0.45))
        sent = t > T["text1"]
        phone_front(c, 250, 990, 0.95 * kp, a * clamp(kp * 1.5), bars=1 if sent else 0, nox=0.0 if sent else 1.0, glow=0.6 if sent else 0.0)
        sat_icon(c, 770, 760, 0.85 * ks, a * clamp(ks * 1.5), open_k=1.0, glow=0.5 if sent else 0.0)
        if kp > 0.5 and ks > 0.5:
            for i in range(9):
                u = i / 8.0
                x = lerp(300, 720, u)
                y = lerp(820, 800, u) - 200 * math.sin(math.pi * u) * 0.9
                c.drawCircle(x, y, 4, P("#94A3B8", 0.55 * a))
        if sent:
            u = ((t - T["text1"]) / 1.4) % 1.0
            x = lerp(300, 720, u)
            y = lerp(820, 800, u) - 200 * math.sin(math.pi * u) * 0.9
            msg_bubble(c, x, y, 0.7, a, t=t)
            self.say(c, "u_msg", 170, 770, 34, GOLD, a=a)

    def _front_reveal(self, c, t, k, a, kk):
        T = self.T
        kp = clamp(kk("sat11", 0.45))
        ka = clamp(kk("ant11", 0.45))
        phone_front(c, 190, 1010, 0.6 * clamp(k), a, bars=3, glow=0.4)
        sat_icon(c, 540, 700, 0.8 * clamp(kp), a * clamp(kp * 1.5), open_k=clamp(ka * 1.2), glow=0.6 * clamp(ka))
        net_box(c, 860, 1020, 0.9 * clamp(kp), a * clamp(kp * 1.5), glow=clamp(kk("shift11", 0.4)))
        if kp > 0.4:
            arrow(c, 260, 900, 440, 790, CYAN, 0.9 * a * clamp(kp), w=6, head=16)
            arrow(c, 640, 800, 800, 940, GOLD, 0.9 * a * clamp(kp), w=6, head=16)
        for key, name, x, y, col in (("shift11", "u_shift", 760, 880, PINK), ("timing11", "u_timing", 960, 880, CYAN)):
            kq = clamp(kk(key, 0.45))
            if kq > 0.02:
                self.say(c, name, x, y, 30, col, a=clamp(kq * 1.5) * a)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        gl = 0.55 + 0.45 * abs(math.sin((t - s("closer")) * 3.0))
        ground_patch(c, 540, 1110, 560 * clamp(k), a, glow=gl)
        beam(c, 540, 905, 540, 1105, 360, a, t=t)
        sat_icon(c, 540, 790, 1.25 * clamp(k), a, open_k=1.0, glow=gl)
        phone_front(c, 540, 1085, 0.3 * clamp(k), a, bars=4, glow=0.0)
        for dx, dy, ss_, ph_ in ((-420, -170, 1.0, 0.0), (400, -190, 0.8, 1.7), (-390, 120, 0.7, 3.1), (410, 130, 0.9, 2.2)):
            star4(c, 540 + dx, 880 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 44)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["shift11"] - 0.3, GOLD, 42)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: weak (break1: the signal dies; fix1: a giant antenna unfolds)
    def draw_weak(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph, first, k, a = self._frame(c, t, ("break1", "fix1"))
        kk = lambda key, d=0.4: self._kk(t, key, d)
        px, py = 540, 1060                                    # the phone
        sx, sy = 540, 690                                     # the satellite
        if first:
            kp = clamp(kk("phone2", 0.45))
            phone_front(c, px, py, 0.72 * clamp(kp), a * clamp(kp * 1.5), bars=1, glow=0.0)
            sat_icon(c, sx, sy, 0.95 * clamp(k), a, open_k=0.0)
            kw = clamp(kk("weak2", 0.45))
            if kw > 0.02:                                      # a weak signal: little arcs that die away
                for i in range(3):
                    u = ((t - T["weak2"]) * 0.9 + i / 3.0) % 1.0
                    r = 40 + 130 * u
                    c.drawArc(R(px - r, py - 105 - r, 2 * r, 2 * r), 215, 110, False, P(CYAN, 0.9 * (1 - u) ** 1.6 * a * clamp(kw), stroke=6))
                self.say(c, "u_weak", 760, 1010, 36, CYAN, a=clamp(kw * 1.5) * a)
            kq = clamp(kk("hear2", 0.4))
            if kq > 0.02:
                self.q(c, t, T["hear2"], 760, 750, 130)
        else:
            ku = e_io(prog(t, T["unfold3"] - 0.2, T["unfold3"] + 1.4))
            ks = clamp(kk("sat3", 0.45))
            gl = clamp(kk("ear3", 0.45))
            sat_icon(c, sx, sy, 0.95, a, open_k=ku, glow=0.7 * gl)
            phone_front(c, px, py, 0.72, a, bars=3 if ku > 0.9 else 1, glow=0.5 * gl)
            for i in range(3):                                 # now the signal is caught by the big antenna
                u = (t * 0.6 + i / 3.0) % 1.0
                r = 40 + 330 * u
                c.drawArc(R(px - r, py - 105 - r, 2 * r, 2 * r), 235, 70, False, P(CYAN, 0.95 * (1 - u) * a * clamp(ku * 2), stroke=7))
            ku2 = clamp(kk("up3", 0.45))
            if ku2 > 0.02:                                     # the distance: hundreds of kilometers
                c.drawLine(880, 800, 880, 1010, P("#94A3B8", 0.9 * a * clamp(ku2), stroke=4))
                arrow(c, 880, 900, 880, 790, "#94A3B8", 0.9 * a * clamp(ku2), w=5, head=14)
                arrow(c, 880, 910, 880, 1020, "#94A3B8", 0.9 * a * clamp(ku2), w=5, head=14)
                self.say(c, "u_up", 880, 1080, 28, "#E2E8F0", a=clamp(ku2 * 1.5) * a)
            ke = clamp(kk("ear3", 0.45))
            if ke > 0.02:
                self.say(c, "u_ear", 840, 640, 34, GOLD, a=clamp(ke * 1.5) * a)
                arrow(c, 790, 656, 680, 770, GOLD, 0.9 * a * clamp(ke), w=6, head=16)
        self._end(c)

    def ui_weak(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("weakc", s("break1") + 0.1, CYAN, 44), ("hearc", T["hear2"] - 0.3, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["hear2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["hear2"] + 0.1, 1.0)
        else:
            self.seq([("earc", s("fix1") + 0.1, CYAN, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: shift (break2: squeezed and stretched; fix2: the network undoes it)
    def draw_shift(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph, first, k, a = self._frame(c, t, ("break2", "fix2"))
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            u = prog(t, T["flies4"] - 0.2, T["str4"] + 1.4)
            sx = lerp(210, 870, e_io(u))
            sy = 720
            ksq = clamp(kk("sqz4", 0.45))
            doppler_waves(c, sx, sy + 8, t, a * clamp(k), v=0.5, n=5, period=0.5, speed=120.0, col=CYAN, dirn=1, w=5)
            sat_icon(c, sx, sy, 0.5 * clamp(k), a, open_k=1.0)
            ks = clamp(kk("seven4", 0.45))
            if ks > 0.02:
                self.say(c, "u_speed", 540, 628, 34, GOLD, a=clamp(ks * 1.5) * a)
            kr = clamp(kk("siren4", 0.45))
            if kr > 0.02:
                ax = lerp(240, 800, e_io(prog(t, T["siren4"] - 0.2, T["siren4"] + 4.0)))
                doppler_waves(c, ax, 1060, t, a * clamp(kr), v=0.45, n=4, period=0.55, speed=95.0, col="#FCA5A5", dirn=1, w=4)
                ambulance_icon(c, ax, 1130, 0.8 * clamp(kr), a * clamp(kr * 1.5), t=t)
                self.say(c, "u_siren", 540, 960, 30, "#FCA5A5", a=clamp(kr * 1.5) * a)
            if ksq > 0.02:
                self.say(c, "u_sqz", min(sx + 150, 940), 830, 34, PINK, a=clamp(ksq * 1.5) * a)
            kst = clamp(kk("str4", 0.45))
            if kst > 0.02:
                self.say(c, "u_str", max(sx - 150, 140), 830, 34, GL, a=clamp(kst * 1.5) * a)
        else:
            kn = clamp(kk("net5", 0.45))
            kp = clamp(kk("pred5", 0.45))
            ku = clamp(kk("undo5", 0.45))
            ky = 800
            sat_icon(c, 140, ky - 60, 0.4 * clamp(k), a, open_k=1.0)
            sine_line(c, 245, ky, 190, 30, 8, a * clamp(kn * 1.5), col=PINK, lw=6, phase=t * 6)
            net_box(c, 540, ky, 1.0 * clamp(kn), a * clamp(kn * 1.5), glow=clamp(ku))
            if kp > 0.02:
                text(c, "?", 540, ky - 120, 70 * clamp(kp), HILITE, "Poppins-Black", a=a, stroke_color="#0B0B0B", stroke_w=8)
                self.say(c, "u_pred", 540, ky + 140, 32, GOLD, a=clamp(kp * 1.5) * a)
            if ku > 0.02:
                arc_arrow(c, 540, ky - 130, 46 * clamp(ku), -200, 20, GL, a * clamp(ku), w=9, head=20)
                sine_line(c, 660, ky, 170, 30, 3, a * clamp(ku * 1.5), col=GL, lw=6, phase=t * 4)
                arrow(c, 835, ky, 870, ky, GL, 0.9 * a * clamp(ku), w=5, head=12)
            kh = clamp(kk("hears5", 0.45))
            phone_front(c, 940, ky + 10, 0.42 * clamp(kn), a, bars=4 if kh > 0.3 else 0, glow=0.6 * kh)
            if kh > 0.3:
                check_mark(c, 940, ky - 150, clamp(kh), a, size=22, lw=10)
        self._end(c)

    def ui_shift(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("spdc", s("break2") + 0.1, CYAN, 42), ("sqzc", T["siren4"] - 0.3, WARN, 40)], s("fix2") - 0.1)
            self.badge("alert", T["str4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["str4"] + 0.1, 1.0)
        else:
            self.seq([("netc", s("fix2") + 0.1, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: delay (break3: the answer lands late; fix3: the timing is fixed)
    def draw_delay(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph, first, k, a = self._frame(c, t, ("break3", "fix3"))
        kk = lambda key, d=0.4: self._kk(t, key, d)
        phone_front(c, 170, 800, 0.5 * clamp(k), a, bars=1)
        sat_icon(c, 850, 700, 0.5 * clamp(k), a, open_k=1.0)
        for i in range(14):                                    # the long trip
            u = i / 13.0
            c.drawCircle(lerp(220, 790, u), lerp(740, 700, u) - 30 * math.sin(math.pi * u), 3.5, P("#94A3B8", 0.6 * a))
        sy = 1050                                              # five time slots
        slot_x = [140 + 160 * i for i in range(5)]
        for i, x in enumerate(slot_x):
            good = i == 2
            c.drawRRect(rr(x - 6, sy, 148, 90, 14), P("#34D399" if good else "#334155", (0.35 if good else 0.8) * a))
            c.drawRRect(rr(x - 6, sy, 148, 90, 14), P("#34D399" if good else "#64748B", 0.9 * a, stroke=4))
        kx = clamp(kk("ans6" if first else "net7", 0.45))
        if kx > 0.02:
            self.say(c, "u_exp", slot_x[2] + 68, sy - 22, 30, GL, a=clamp(kx * 1.5) * a)
        if first:
            ta = T["ans6"]
            tl_ = T["late6"] + 0.9
            xs = lerp(slot_x[0] + 20, slot_x[3] + 20, e_io(prog(t, ta - 0.2, tl_)))
            kp = clamp(kk("ans6", 0.4))
            if kp > 0.02:
                c.drawRRect(rr(xs, sy + 18, 100, 54, 14), P(CYAN, a * clamp(kp)))
                c.drawRRect(rr(xs, sy + 18, 100, 54, 14), P("#0B1220", 0.7 * a, stroke=3))
                msg_bubble(c, xs + 50, sy + 45, 0.42, a, t=t)
            kl = clamp(kk("late6", 0.45))
            if kl > 0.02 and t > T["late6"] + 0.5:
                self.say(c, "u_late", slot_x[3] + 68, sy + 140, 36, RL, a=clamp(kl * 1.5) * a)
                xmark(c, slot_x[3] + 68, sy - 34, clamp(kl), a, size=20, lw=9)
        else:
            tf_ = T["timing7"]
            xs = lerp(slot_x[0] + 20, slot_x[2] + 20, e_io(prog(t, tf_ - 0.1, tf_ + 1.2)))
            kn = clamp(kk("net7", 0.45))
            net_box(c, 540, 880, 0.55 * clamp(kn), a * clamp(kn * 1.5), glow=clamp(kk("timing7", 0.4)))
            c.drawRRect(rr(xs, sy + 18, 100, 54, 14), P(CYAN, a))
            c.drawRRect(rr(xs, sy + 18, 100, 54, 14), P("#0B1220", 0.7 * a, stroke=3))
            msg_bubble(c, xs + 50, sy + 45, 0.42, a, t=t)
            if t > tf_ + 1.1:
                check_mark(c, slot_x[2] + 68, sy - 36, clamp((t - tf_ - 1.1) * 4), a, size=22, lw=10)
                self.say(c, "u_ok", slot_x[2] + 68, sy + 140, 34, GL, a=a)
            kt = clamp(kk("tower7", 0.45))
            if kt > 0.02:
                think_cloud(c, 330, 640, 0.75 * kt, a * clamp(kt * 1.5), t=t, tail_from=(215, 740))
                phone_mast(c, 330, 700, 0.3 * kt, a * clamp(kt * 1.5), t=t, arcs=0.0)
        self._end(c)

    def ui_delay(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("latec", s("break3") + 0.1, CYAN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["long6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["long6"] + 0.1, 1.0)
        else:
            self.seq([("fixtc", s("fix3") + 0.1, GOOD, 44)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: pass (break4: only minutes overhead; fix4: the next satellite)
    def draw_pass(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph, first, k, a = self._frame(c, t, ("break4", "fix4"))
        kk = lambda key, d=0.4: self._kk(t, key, d)
        gx, gy = 540, 1090
        if first:
            u = prog(t, s("break4") + 0.3, T["min8"] + 1.4)
            sx = lerp(110, 970, u)
            ground_patch(c, gx, gy, 520 * clamp(k), a, glow=1.0 if abs(sx - gx) < 330 else 0.0)
            near = abs(sx - gx) < 330
            if near:
                beam(c, sx, 740, gx, gy - 10, 200, a * 0.9, t=t)
            sat_icon(c, sx, 690, 0.5 * clamp(k), a, open_k=1.0)
            ko = clamp(kk("over8", 0.45))
            if ko > 0.02:
                ring_pct(c, 200, 810, 56 * clamp(ko), u, a, col=GOLD, w=18)
                self.say(c, "u_min", 200, 910, 28, GOLD, a=clamp(ko * 1.5) * a)
            if u >= 0.98:
                text(c, "!", 540, 800, 130, RL, "Poppins-Black", a=a, stroke_color="#0B0B0B", stroke_w=10)
        else:
            th = T["hand9"]
            ua = prog(t, s("fix4"), th + 2.4)
            ax = lerp(540, 990, e_io(ua))                      # satellite A leaves to the right
            bx = lerp(90, 540, e_io(prog(t, th - 0.8, th + 1.6)))  # satellite B arrives from the left
            ground_patch(c, gx, gy, 520, a, glow=1.0)
            fa = 1.0 - clamp(prog(t, th, th + 1.2))
            fb = clamp(prog(t, th + 0.3, th + 1.6))
            if fa > 0.02:
                beam(c, ax, 740, gx, gy - 10, 180, a * fa * 0.9, t=t)
            if fb > 0.02:
                beam(c, bx, 740, gx, gy - 10, 180, a * fb * 0.9, col=GOLD, t=t)
            sat_icon(c, ax, 690, 0.5, a * (1.0 - 0.0), open_k=1.0)
            sat_icon(c, bx, 690, 0.5 * clamp(kk("call9", 0.45)), a, open_k=1.0)
            kp = clamp(kk("patch9", 0.45))
            if kp > 0.02:
                self.say(c, "u_patch", gx, gy + 90, 32, CYAN, a=clamp(kp * 1.5) * a)
            kn = clamp(kk("next9", 0.4))
            if kn > 0.02 and t > th:
                self.say(c, "u_next", 250, 790, 32, GOLD, a=clamp(kn * 1.5) * a)
        self._end(c)

    def ui_pass(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("overc", s("break4") + 0.1, CYAN, 42)], s("fix4") - 0.1)
            self.badge("alert", T["min8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["min8"] + 0.1, 1.0)
        else:
            self.seq([("nextc", s("fix4") + 0.1, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: an engine valve is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        lift = 0.55 * (0.5 + 0.5 * math.sin(max(0.0, t - T["next10"] + 0.3) * 5.0)) * clamp(g)
        coil_v(c, 540, 840, 1000 - 54 * lift * 0.0, 120, 7, a * clamp(k), col="#CBD5E1", lw=11)
        valve_icon(c, 540, 1010, 1.45 * clamp(k), a, lift=lift, seat=True, glow=clamp(g) * lift, cap=True)
        for dx, dy, ss_, ph_ in ((-360, -250, 0.8, 0.0), (350, -330, 0.7, 1.7), (-300, -90, 0.6, 3.1)):
            star4(c, 540 + dx, 900 + dy, ss_ * clamp(g) * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    # ------------------------------------------------------------------ set: stat (an antenna next to a tennis court; handovers every 5-10 minutes)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        k1 = clamp(kk("s1"))
        k0 = clamp(k) * (1.0 - clamp(k1 * 1.6))                  # the satellite with its big antenna while the sentence starts, until the number comes
        if k0 > 0.02:
            sat_icon(c, 540, 800, 1.15 * k0, a * clamp(k0 * 1.5), open_k=1.0, glow=0.4 * k0)
        if k1 > 0.02:
            cx, cy, w = 540, 790, 560 * k1
            tennis_court(c, cx, cy, w, a * clamp(k1 * 1.5))
            aw = w * 0.925
            ah = aw * 0.46
            c.drawRRect(rr(cx - aw / 2, cy - ah / 2, aw, ah, 8), P("#E2E8F0", 0.6 * a * clamp(k1)))
            for i in range(1, 8):
                c.drawLine(cx - aw / 2 + aw * i / 8, cy - ah / 2, cx - aw / 2 + aw * i / 8, cy + ah / 2, P("#64748B", 0.8 * a * clamp(k1), stroke=2))
            for i in range(1, 3):
                c.drawLine(cx - aw / 2, cy - ah / 2 + ah * i / 3, cx + aw / 2, cy - ah / 2 + ah * i / 3, P("#64748B", 0.8 * a * clamp(k1), stroke=2))
            c.drawRRect(rr(cx - aw / 2, cy - ah / 2, aw, ah, 8), P("#FBBF24", 0.95 * a * clamp(k1), stroke=4))
            self.say(c, "u_court", cx, cy + 190, 32, GOLD, a=clamp(k1 * 1.5) * a)
        k2 = clamp(kk("s2"))
        if k2 > 0.02:
            for i, x in enumerate((250, 540, 830)):
                sat_icon(c, x, 1055, 0.34 * k2, a * clamp(k2 * 1.5), open_k=1.0)
                if i < 2:
                    arrow(c, x + 100, 1055, x + 190, 1055, GOLD, 0.9 * a * k2, w=5, head=14)
            self.say(c, "u_five", 540, 1160, 34, GOLD, a=clamp(k2 * 1.5) * a)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a person holds a phone up to the sky)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        gy = 1160
        c.drawRect(R(50, gy, 980, 60), lin_paint(0, gy, 0, gy + 60, ["#5A4636", "#3A2C22"]))
        up = clamp(e_out(prog(t, T["hold14"] - 0.2, T["hold14"] + 0.6)))
        person_phone(c, 440, gy, 1.9 * clamp(k), a, t=t, up=up)
        ks = clamp(kk("sky14", 0.45))
        if ks > 0.02:
            sat_icon(c, 800, 700, 0.55 * ks, a * clamp(ks * 1.5), open_k=1.0, glow=0.5)
            for i in range(8):
                u = i / 7.0
                c.drawCircle(lerp(560, 740, u), lerp(640, 690, u) - 10 * math.sin(math.pi * u), 3.5, P("#94A3B8", 0.6 * a * ks))
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["sky14"] - 0.3, CYAN, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 1851), -10), (0.1, sfx.pop(1852), -6), (T["phones1"], sfx.pop(1853), -6), (T["text1"], sfx.click(1854), -6),
              (T["sat1"], sfx.pop(1855), -6), (T["text1"] + 1.0, sfx.sparkle(0.6, 6, 1856), -12)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 1857), -6), (T["phone2"], sfx.pop(1858), -6), (T["weak2"], sfx.pop(1859), -6),
               (T["hear2"], sfx.pop(1860), -6), (T["hear2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 1861), -6), (T["sat3"], sfx.pop(1862), -6), (T["unfold3"], sfx.clank(520.0, 0.4, 1863), -10),
               (T["unfold3"] + 0.2, sfx.riser(1.0, 1864), -14), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 1865), -6), (T["flies4"], sfx.pop(1866), -6), (T["siren4"], sfx.alarm(2, 700.0), -14),
               (T["sqz4"], sfx.pop(1867), -6), (T["str4"], sfx.pop(1868), -6), (T["str4"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 1869), -6), (T["net5"], sfx.pop(1870), -6), (T["pred5"], sfx.pop(1871), -6),
               (T["undo5"], sfx.click(1872), -4), (T["hears5"], sfx.pop(1873), -6), (T["f2end"], sfx.ding(), -8), (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 1874), -6), (T["ans6"], sfx.pop(1875), -6), (T["late6"], sfx.buzz(0.4), -14),
               (T["late6"] + 0.5, sfx.womp(), -10), (T["long6"], sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 1876), -6), (T["net7"], sfx.pop(1877), -6), (T["timing7"], sfx.click(1878), -4),
               (T["tower7"], sfx.pop(1879), -6), (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 1880), -6), (T["over8"], sfx.pop(1881), -6), (T["min8"], sfx.womp(), -10),
               (T["min8"] + 0.15, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 1882), -6), (T["call9"], sfx.pop(1883), -6), (T["hand9"], sfx.click(1884), -4),
               (T["patch9"], sfx.pop(1885), -6), (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(1886), 0), (T["follow"] - 0.15, sfx.pop(1887), -4), (T["next10"], sfx.click(1888), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 1889), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 1890), -6), (T["sat11"], sfx.pop(1891), -6), (T["ant11"], sfx.pop(1892), -6),
               (T["shift11"], sfx.pop(1893), -6), (T["timing11"], sfx.pop(1894), -6), (T["timing11"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 1895), -6), (T["s1"], sfx.pop(1896), -3), (T["s2"], sfx.pop(1897), -3),
               (T["s2"] + 0.2, sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(1898), -2), (T["cong2"], sfx.sparkle(1.4, 18, 1899), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 1900), -6), (T["yes14"], sfx.pop(1901), -6), (T["hold14"], sfx.click(1902), -6),
               (T["sky14"], sfx.pop(1903), -6), (T["sky14"] + 0.1, sfx.sparkle(0.9, 8, 1904), -6)]
        return ev


NAME = "spacesignal"
EPISODE = SpaceSignal
