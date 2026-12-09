"""Episode 178 - the computer mouse (STYLE v4, look 3).  A computer cannot see your hand, so a mouse turns how the hand slides into two numbers
(left-right and forward-back) as steps a computer can count with a direction; the old ball mouse pushed two rollers, each spinning a slotted
wheel that breaks a beam of light, and the order of two beams shows the way; the rollers pick up dirt and lint and the pointer stutters, so a
tiny camera takes the ball's place and a chip works out how far each picture slid; early ones needed a printed pad and their small light fails
on polished stone, glossy and clear surfaces; some use a laser, which does better on glossy surfaces; the mouse never feels the hand, it only
measures how the desk slid under it, about a thousand pictures or more a second (the researched entry in kit/series/LINEUP.md).
Made-up mouse and hand: no brand, person or place, never "the first mouse", no cleaning advice, never "works on glass", no DPI or polling number.

Sets: desk (hook: a screen with a crossed-out eye and an open hand; break1: the mouse under the hand and a "?"; fix1: two readouts, left-right and
forward-back; reveal: the desk slides under a still mouse and the hand is crossed out; closer: the whole mouse with sparkles), ball (break2: a
smooth path counted into steps with directions; fix2: the ball, two rollers, slotted wheels, flickering beams and two traces), dirt (break3: a
roller with lint and a stuttering pointer; fix3: a camera over a patch of desk, two pictures with matching dots, a chip), shine (break4: a mouse
over a printed pad, polished stone and clear glass; fix4: a laser over the glossy slab), selfcheckout (cta: a self-checkout machine teaser), stat (a
film strip of pictures), tag (the mouse with big eyes staring down).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from bathscale import ic_chip, lcd
from container import clock_icon
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
HX, HY = 700.0, 1030.0                      # where the hand and mouse rest after the hook


# ---------------------------------------------------------------------------------------------- small pictures
def path_pt(u):
    """The smooth curve a hand draws on the card of break2 (u 0..1)."""
    return 170.0 + 760.0 * u, 905.0 - 170.0 * math.sin(2 * math.pi * (u * 1.15) + 0.5)


def path_dir(u):
    """The direction of that curve at u, kept to the eight compass steps (a unit vector)."""
    x0, y0 = path_pt(max(0.0, u - 0.01))
    x1, y1 = path_pt(min(1.0, u + 0.01))
    ang = round(math.atan2(y1 - y0, x1 - x0) / (math.pi / 4)) * (math.pi / 4)
    return math.cos(ang), math.sin(ang)


def cable_to(c, x0, y0, x1, y1, a=1.0):
    """A mouse cable from (x0, y0) (the top of the mouse) to (x1, y1) (the foot of the screen)."""
    if a <= 0.01:
        return
    p = skia.Path()
    p.moveTo(x0, y0)
    p.cubicTo(x0, y0 - 60, x1 + 70, y1 + 90, x1, y1)
    c.drawPath(p, P("#0B1220", 0.7 * a, stroke=11))
    c.drawPath(p, P("#94A3B8", a, stroke=6))


def mouse_side(c, x, y, a=1.0, laser=0.0, ok=0.0, bad=0.0, sc=1.5):
    """A mouse seen from the side, (x, y) = the middle of its bottom edge (200 wide, 86 tall at sc = 1): a lamp at the left of its underside, a
    sensor window a little right of the middle; the sensor glows green when ok and red when bad; laser 1 makes the lamp a violet laser."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    body = rr(-100, -86, 200, 86, 40)
    c.drawRRect(body, lin_paint(0, -86, 0, 0, ["#E2E8F0", "#94A3B8", "#64748B"], [0.0, 0.5, 1.0], a))
    c.drawRRect(body, P("#0F172A", 0.85 * a, stroke=5 / sc))
    c.drawLine(-100, -42, 4, -42, P("#0B1220", 0.45 * a, stroke=3 / sc))
    c.drawRRect(rr(-8, -14, 44, 14, 4), P(mix("#0B1220", GL if ok > bad else RL, max(ok, bad)), a))                      # the sensor window
    c.drawRRect(rr(-80, -14, 26, 14, 4), P(mix("#78350F", "#C4B5FD" if laser > 0.5 else "#FDE68A", 0.9), a))            # the lamp
    if max(ok, bad) > 0.05:
        add_glow(c, 14, -6, 60, GL if ok > bad else RL, 0.6 * max(ok, bad) * a)
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class ComputerMouse(Room5, Mix, EpisodeV2):
    BUILD_NO = 178
    LOOK = 3
    FIRST_SET = "desk"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "COMPUTER MOUSE", "ar_sa": "ماوس كمبيوتر"}
    EMPH = {"en": ["COMPUTER", "HAND", "MOUSE", "NUMBERS", "STEPS", "COUNT", "WAY", "BALL", "ROLLERS", "WHEEL", "BEAM", "DIRT", "LINT",
                   "STUTTERS", "CAMERA", "CHIP", "PICTURE", "SLID", "PAD", "GLOSSY", "CLEAR", "LASER", "DESK", "FOLLOW", "SELFCHECKOUT",
                   "THOUSAND", "PICTURES", "SECOND", "CONGRATS", "YOURSELF", "NEVER", "UP"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["كمبيوتر", "ايدك", "ماوس", "رقمين", "خطوات", "الاتجاه", "كرة", "عجلتين", "شعاع", "الغبار",
                                                    "الوسخ", "يتقطع", "كاميرا", "صورة", "لوح", "اللامعة", "الشفافة", "ليزر", "المكتب", "تابعنا",
                                                    "الكاشير", "ألف", "ثانية", "مبروك", "ومبروك", "بنفسك", "أبدًا", "رفع"]]}
    KEYS = {"ar_sa": {
        ("hook", "COMPUTER"): "كمبيوتر", ("hook", "SEE"): "يشوف", ("hook", "HAND"): "ايدك",
        ("break1", "MOUSE"): "ماوس", ("break1", "WENT"): "راحت",
        ("fix1", "SLIDES"): "حركه", ("fix1", "TWO"): "رقمين", ("fix1", "LEFT"): "يمين", ("fix1", "FORWARD"): "قدام",
        ("break2", "COMPUTER"): "كمبيوتر", ("break2", "STEPS"): "خطوات", ("break2", "WAY"): "اتجاه",
        ("fix2", "BALL"): "كره", ("fix2", "ROLLERS"): "عجلتين", ("fix2", "SLOTTED"): "بفتحات", ("fix2", "BEAM"): "شعاع",
        ("fix2", "ORDER"): "ترتيب", ("fix2", "WAY"): "اتجاه",
        ("break3", "ROLLERS"): "عجلات", ("break3", "DIRT"): "غبار", ("break3", "LINT"): "وسخ", ("break3", "STUTTERS"): "يتقطع",
        ("fix3", "BALL"): "كره", ("fix3", "CAMERA"): "كاميرا", ("fix3", "CHIP"): "تحسب", ("fix3", "SLID"): "انزلقت",
        ("break4", "PAD"): "لوح", ("break4", "LIGHT"): "ضوءها", ("break4", "STONE"): "الحجر", ("break4", "GLOSSY"): "اللامعه",
        ("break4", "CLEAR"): "الشفافه",
        ("fix4", "LASER"): "ليزر", ("fix4", "GLOSSY"): "اللامعه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SELF"): "كاشير",
        ("reveal", "FEELS"): "يحس", ("reveal", "MEASURES"): "يقيس", ("reveal", "SLID"): "انزلق",
        ("stat", "THOUSAND"): "الف", ("stat", "PICTURES"): "صوره", ("stat", "SECOND"): "ثانيه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "STARES"): "يطالع", ("tag", "DAY"): "اليوم", ("tag", "UP"): "رفع"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a self-checkout"),
                   "stat": [("1,000+", "PICTURES"), ("1", "SECOND")],
                   "L": {"name": "COMPUTER MOUSE", "hookc": "IT CANNOT SEE YOUR HAND", "whc": "WHERE DID YOUR HAND GO?",
                         "numc": "YOUR SLIDE BECOMES TWO NUMBERS", "dirc": "SIDEWAYS, AND FORWARD-BACK",
                         "stepc": "A COMPUTER COUNTS STEPS", "wayc": "AND WHICH WAY EACH WENT",
                         "ballc": "A BALL TURNS TWO ROLLERS", "beamc": "BEAMS: THE ORDER SHOWS THE WAY",
                         "dirtc": "ROLLERS PICK UP DIRT", "stutc": "THE POINTER STUTTERS",
                         "camc": "A TINY CAMERA TAKES ITS PLACE", "chipc": "A CHIP MEASURES THE SLIDE",
                         "padc": "EARLY ONES NEEDED A PAD", "glossc": "GLOSSY OR CLEAR: THE LIGHT FAILS",
                         "lasc": "SOME USE A LASER", "betc": "BETTER ON GLOSSY SURFACES",
                         "rv1": "IT NEVER FEELS YOUR HAND", "rv2": "IT MEASURES THE DESK SLIDING",
                         "tag1": "IT WATCHES THE DESK ALL DAY", "tag2": "AND NEVER LOOKS UP",
                         "u_eye": "CANNOT SEE", "u_x": "LEFT-RIGHT", "u_y": "FORWARD-BACK", "u_count": "COUNT", "u_ball": "RUBBER BALL",
                         "u_wheel": "SLOTTED WHEEL", "u_order": "THE ORDER = THE WAY", "u_dirt": "DIRT AND LINT",
                         "u_cam": "CAMERA", "u_chip": "CHIP", "u_far": "HOW FAR IT SLID", "u_pad": "PRINTED PAD",
                         "u_stone": "POLISHED STONE", "u_clear": "CLEAR", "u_gloss": "GLOSSY", "u_laser": "LASER",
                         "u_hand": "NOT THE HAND", "u_desk": "THE DESK SLID", "u_next": "NEXT", "u_day": "ALL DAY", "u_up": "UP?"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الكاشير الذاتي"),
                      "stat": [("1,000+", "صورة"), ("1", "ثانية")],
                      "L": {"name": "ماوس كمبيوتر", "hookc": "ما يقدر يشوف إيدك", "whc": "وين راحت إيدك؟",
                            "numc": "حركة إيدك تصير رقمين", "dirc": "يمين ويسار، وقدّام ورا",
                            "stepc": "الكمبيوتر يعدّ الخطوات", "wayc": "ويعرف الاتجاه",
                            "ballc": "كرة تدفع عجلتين", "beamc": "ترتيب الشعاعين يبيّن الاتجاه",
                            "dirtc": "العجلات تمسك الوسخ", "stutc": "المؤشر يتقطّع",
                            "camc": "كاميرا صغيرة بدل الكرة", "chipc": "شريحة تحسب الانزلاق",
                            "padc": "أول الماوسات تحتاج لوح", "glossc": "اللامع والشفاف: الضوء يفشل",
                            "lasc": "بعضها يستخدم ليزر", "betc": "أحسن على الأسطح اللامعة",
                            "rv1": "ما يحس بإيدك أبدًا", "rv2": "يقيس انزلاق المكتب بس",
                            "tag1": "يطالع المكتب طول اليوم", "tag2": "وما يرفع راسه أبدًا",
                            "u_eye": "ما يشوف", "u_x": "يمين ويسار", "u_y": "قدّام ورا", "u_count": "العدّ", "u_ball": "كرة مطاط",
                            "u_wheel": "عجلة بفتحات", "u_order": "الترتيب = الاتجاه", "u_dirt": "غبار ووسخ",
                            "u_cam": "كاميرا", "u_chip": "شريحة", "u_far": "كم انزلقت", "u_pad": "لوح مطبوع",
                            "u_stone": "حجر مصقول", "u_clear": "شفاف", "u_gloss": "لامع", "u_laser": "ليزر",
                            "u_hand": "مو إيدك", "u_desk": "المكتب انزلق", "u_next": "الجاي", "u_day": "طول اليوم", "u_up": "فوق؟"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "comp1": ("hook", "COMPUTER", 0.2), "see1": ("hook", "SEE", 0.55), "hand1": ("hook", "HAND", 0.8),
            "mouse2": ("break1", "MOUSE", 0.4), "went2": ("break1", "WENT", 0.9),
            "slides3": ("fix1", "SLIDES", 0.2), "two3": ("fix1", "TWO", 0.45), "left3": ("fix1", "LEFT", 0.62), "fwd3": ("fix1", "FORWARD", 0.82),
            "comp4": ("break2", "COMPUTER", 0.2), "steps4": ("break2", "STEPS", 0.4), "way4": ("break2", "WAY", 0.85),
            "ball5": ("fix2", "BALL", 0.1), "roll5": ("fix2", "ROLLERS", 0.2), "slot5": ("fix2", "SLOTTED", 0.5), "beam5": ("fix2", "BEAM", 0.65),
            "order5": ("fix2", "ORDER", 0.82), "way5": ("fix2", "WAY", 0.95),
            "roll6": ("break3", "ROLLERS", 0.2), "dirt6": ("break3", "DIRT", 0.4), "lint6": ("break3", "LINT", 0.6), "stut6": ("break3", "STUTTERS", 0.85),
            "ball7": ("fix3", "BALL", 0.1), "cam7": ("fix3", "CAMERA", 0.3), "chip7": ("fix3", "CHIP", 0.55), "slid7": ("fix3", "SLID", 0.9),
            "pad8": ("break4", "PAD", 0.2), "light8": ("break4", "LIGHT", 0.4), "stone8": ("break4", "STONE", 0.6),
            "gloss8": ("break4", "GLOSSY", 0.8), "clear8": ("break4", "CLEAR", 0.92),
            "laser9": ("fix4", "LASER", 0.3), "gloss9": ("fix4", "GLOSSY", 0.8),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "SELF", 0.85),
            "feel11": ("reveal", "FEELS", 0.15), "meas11": ("reveal", "MEASURES", 0.4), "slid11": ("reveal", "SLID", 0.88),
            "thou12": ("stat", "THOUSAND", 0.3), "pic12": ("stat", "PICTURES", 0.55), "sec12": ("stat", "SECOND", 0.9),
            "cong13": ("closer", "CONGRATS", 0.16),
            "stare14": ("tag", "STARES", 0.2), "day14": ("tag", "DAY", 0.6), "up14": ("tag", "UP", 0.92)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]                                                                # the confetti and sound key used by ui_common
        chain(T, ["comp1", "see1", "hand1"], 0.5)
        chain(T, ["mouse2", "went2"], 0.8)
        chain(T, ["slides3", "two3", "left3", "fwd3"], 0.5)
        chain(T, ["comp4", "steps4", "way4"], 0.6)
        chain(T, ["ball5", "roll5", "slot5", "beam5", "order5", "way5"], 0.4)
        chain(T, ["roll6", "dirt6", "lint6", "stut6"], 0.45)
        chain(T, ["ball7", "cam7", "chip7", "slid7"], 0.5)
        chain(T, ["pad8", "light8", "stone8", "gloss8", "clear8"], 0.5)
        chain(T, ["laser9", "gloss9"], 0.6)
        chain(T, ["feel11", "meas11", "slid11"], 0.5)
        chain(T, ["thou12", "pic12", "sec12"], 0.6)
        chain(T, ["stare14", "day14", "up14"], 0.6)
        T["fix1end"] = min(T["fwd3"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(T["way5"] + 1.3, s("break3") - 0.5)
        T["fix3end"] = min(T["slid7"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["gloss9"] + 1.2, s("cta") - 0.5)
        T["s1"] = max(T["thou12"], s("stat") + 0.9)
        T["s2"] = max(T["sec12"], T["s1"] + 1.8)
        for lab, ph, d in (("break2", "ball", 1), ("break3", "dirt", -1), ("break4", "shine", 1), ("cta", "selfcheckout", -1),
                           ("reveal", "desk", 1), ("stat", "stat", -1), ("closer", "desk", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["went2"], T["fix1end"]), (T["way4"], T["fix2end"]), (T["stut6"], T["fix3end"]), (T["clear8"], T["fix4end"])]
        self.shakes = [(T["went2"] - 0.1, 0.25, 3), (T["fix1end"], 0.3, 4), (T["way4"], 0.35, 5), (T["fix2end"], 0.3, 4),
                       (T["stut6"], 0.4, 6), (T["fix3end"], 0.3, 4), (T["clear8"], 0.3, 5), (T["fix4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: desk (hook, break1, fix1, reveal, closer)
    def hand_xy(self, t):
        """Where the hand (and the mouse under it) is: still in the hook, drifting right in break1, then wandering, sliding sideways and then
        forward and back while the two numbers are told."""
        T, s = self.T, self.tl.s
        kmon = e_io(prog(t, s("break1") - 0.05, s("break1") + 0.55))
        k1 = e_out(prog(t, T["mouse2"], T["mouse2"] + 0.6))
        wl = e_io(prog(t, T["left3"] - 0.2, T["left3"] + 0.3))
        wf = e_io(prog(t, T["fwd3"] - 0.2, T["fwd3"] + 0.3))
        ax = lerp(lerp(80.0, 120.0, wl), 0.0, wf) * k1
        ay = lerp(lerp(26.0, 0.0, wl), 55.0, wf) * k1
        return lerp(540.0, HX, kmon) + ax * math.sin(2.4 * t), lerp(1040.0, HY, kmon) + ay * math.sin(2.4 * t + 0.7)

    def draw_desk(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "fix1", "reveal", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("hook", "reveal", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph in ("hook", "break1", "fix1"):
            self._desk_hand(c, t, ph, a, kk)
        elif ph == "reveal":
            self._desk_reveal(c, t, a, kk)
        else:
            self._desk_closer(c, t, k, a)
        self._end(c)

    def _desk_hand(self, c, t, ph, a, kk):
        T, s = self.T, self.tl.s
        desk_top(c, 70, 880, 1010, 1185, a)
        surface_dots(c, 70, 880, 1010, 1185, 0.0, 0.0, 0.45 * a, n=60, seed=21)
        kmon = e_io(prog(t, s("break1") - 0.05, s("break1") + 0.55))
        pm = clamp(kk("comp1", 0.45))
        ms = lerp(1.0, 0.72, kmon) * pm
        mxp, myp = lerp(540.0, 300.0, kmon), lerp(905.0, 862.0, kmon)
        hx, hy = self.hand_xy(t)
        km = clamp(kk("mouse2", 0.45))
        fade_eye = 1.0 - prog(t, s("break1") - 0.05, s("break1") + 0.3)
        ke = clamp(kk("see1", 0.4)) * fade_eye
        # the cable (under the screen) and the trail of where the hand went
        if km > 0.02:
            cable_to(c, hx, hy - 108, mxp + 40 * ms, myp - 8, a * clamp(km * 1.5))
        if ph == "break1" and km > 0.5:
            for i in range(18):
                tt = t - 0.06 * (i + 1)
                if tt > T["mouse2"]:
                    px, py = self.hand_xy(tt)
                    c.drawCircle(px, py + 18, 9 - 0.3 * i, P(CYAN, 0.5 * (1 - i / 18.0) * a))

        def scr(cc):                                                                           # what the glass shows
            if ke > 0.02:
                eye_icon(cc, 176, 108, 1.35 * ke, a * clamp(ke * 1.5))
                xmark(cc, 176, 108, ke, a, size=52, lw=16)
            kc = clamp(1.0 - fade_eye) * clamp(km * 1.5)
            if kc > 0.02:
                cx_ = 176 + (hx - HX) * 0.9
                cy_ = 118 + (hy - HY) * 1.5
                cursor_arrow(cc, clamp(cx_, 20, 320), clamp(cy_, 20, 196), 2.4, a * kc)
        monitor_icon(c, mxp, myp, ms, a * clamp(pm * 1.5), scr)
        if ph == "hook" and ke > 0.3:
            self.say(c, "u_eye", 880, 700, 32, "#E2E8F0", a=clamp(ke * 1.5) * a)
        # the mouse and the hand
        click = clamp(1.0 - abs(t - (T["two3"] + 0.15)) / 0.25) if ph == "fix1" else 0.0
        mouse_body(c, hx, hy + 22, 1.0 * km, clamp(km * 1.5) * a, click=click)
        kh = clamp(kk("hand1", 0.45)) if ph == "hook" else 1.0
        hand_top(c, hx, hy, 0.8 * kh, clamp(kh * 1.5) * a, press=click, ang=6.0 * math.sin(1.7 * t))
        if ph == "break1":
            self.q(c, t, T["went2"], 905, 760, 150)
        if ph == "fix1":
            # the two readouts, and the arrows for the two kinds of slide
            k2 = clamp(kk("two3", 0.45))
            xv, yv = int((hx - HX) * 0.2), int((hy - HY) * 0.4)
            if k2 > 0.02:
                lcd(c, 600, 700, 190, 66, "X %+d" % xv, a * clamp(k2 * 1.5), glow=0.5, col=CYAN, size=40)
                lcd(c, 830, 700, 190, 66, "Y %+d" % yv, a * clamp(k2 * 1.5), glow=0.5, col=PINK, size=40)
            kl = clamp(kk("left3", 0.4))
            if kl > 0.02:
                ya = 1160
                arrow(c, HX, ya, HX - 170 * kl, ya, CYAN, 0.95 * a, w=7, head=22)
                arrow(c, HX, ya, HX + 170 * kl, ya, CYAN, 0.95 * a, w=7, head=22)
                self.say(c, "u_x", 600, 765, 30, CYAN, a=clamp(kl * 1.5) * a)
            kf_ = clamp(kk("fwd3", 0.4))
            if kf_ > 0.02:
                xa = HX + 215
                arrow(c, xa, 1030, xa, 1030 - 110 * kf_, PINK, 0.95 * a, w=7, head=22)
                arrow(c, xa, 1030, xa, 1030 + 110 * kf_, PINK, 0.95 * a, w=7, head=22)
                self.say(c, "u_y", 830, 765, 30, PINK, a=clamp(kf_ * 1.5) * a)

    def _desk_reveal(self, c, t, a, kk):
        T, s = self.T, self.tl.s
        desk_top(c, 70, 780, 1010, 1185, a)
        slide = e_io(prog(t, T["slid11"] - 0.1, T["slid11"] + 0.4))
        ox = 70.0 * math.sin(2.2 * (t - T["slid11"])) * slide + 0.0
        surface_dots(c, 70, 780, 1010, 1185, ox, 0.0, 0.85 * a, n=90, seed=33, rmax=7.0)
        mouse_body(c, 540, 985, 1.0, a)
        kf_ = kk("feel11", 0.45)
        if kf_ > 0.02:
            hand_top(c, 760, 860, 0.9 * clamp(kf_), 0.55 * clamp(kf_ * 1.5) * a, ang=14)
            xmark(c, 760, 880, clamp(kf_), a, size=44, lw=15)
            self.say(c, "u_hand", 760, 995, 32, "#E2E8F0", a=clamp(kf_ * 1.5) * a)
        km_ = kk("meas11", 0.45)
        if km_ > 0.02:
            arrow(c, 540, 1150, 540 - 150 * clamp(km_), 1150, GOLD, 0.95 * a, w=7, head=22)
            arrow(c, 540, 1150, 540 + 150 * clamp(km_), 1150, GOLD, 0.95 * a, w=7, head=22)
        ks_ = clamp(kk("slid11", 0.45))
        if ks_ > 0.02:
            ay_ = 830
            dx = 60 * math.sin(2.2 * (t - T["slid11"]))
            arrow(c, 250, ay_, 250 + dx * ks_ * 2.0 + 0.1, ay_, GOLD, 0.95 * a, w=7, head=22)
            self.say(c, "u_desk", 250, ay_ - 40, 32, GOLD, a=clamp(ks_ * 1.5) * a)

    def _desk_closer(self, c, t, k, a):
        s = self.tl.s
        desk_top(c, 70, 1000, 1010, 1185, a)
        surface_dots(c, 70, 1000, 1010, 1185, 0.0, 0.0, 0.5 * a, n=50, seed=44)
        cable = skia.Path()
        cable.moveTo(540, 880)
        cable.cubicTo(540, 760, 700, 720, 640, 600)
        c.drawPath(cable, P("#0B1220", 0.7 * a, stroke=14))
        c.drawPath(cable, P("#94A3B8", a, stroke=8))
        click = clamp(1.0 - abs(t - (s("closer") + 0.5)) / 0.3)
        mouse_body(c, 540, 1000, 1.35 * clamp(k), a, click=click)
        for dx, dy, ss_, ph_ in ((-400, -300, 1.0, 0.0), (390, -330, 0.8, 1.7), (-360, 80, 0.7, 3.1), (400, 60, 0.9, 2.2)):
            star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_desk(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("whc", T["mouse2"] - 0.2, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["went2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["went2"] + 0.1, 1.0)
        elif ph == "fix1":
            self.seq([("numc", s("fix1") + 0.1, CYAN, 42), ("dirc", T["left3"] - 0.3, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["meas11"] - 0.3, GOLD, 42)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: ball (break2: counted steps; fix2: ball, rollers, wheels, beams)
    def draw_ball(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break2":
            c.drawRRect(rr(90, 650, 900, 520, 30), P("#0B1220", 0.55 * a))
            c.drawRRect(rr(90, 650, 900, 520, 30), P("#8FA3C8", 0.4 * a, stroke=3))
            pts = [path_pt(u / 60.0) for u in range(61)]
            kp = e_out(prog(t, T["comp4"] - 0.2, T["comp4"] + 0.9))
            arrow_path(c, pts, kp, CYAN, a, w=9, head=26)
            n = 12
            shown = 0
            for i in range(n):
                ti = T["steps4"] + 0.11 * i
                ks = clamp(e_back(prog(t, ti - 0.05, ti + 0.25)))
                if ks > 0.02:
                    shown += 1
                    px, py = path_pt((i + 0.5) / n)
                    c.drawRRect(rr(px - 11 * ks, py - 11 * ks, 22 * ks, 22 * ks, 5), P("#0B1220", 0.8 * a))
                    c.drawRRect(rr(px - 8 * ks, py - 8 * ks, 16 * ks, 16 * ks, 4), P(GOLD, a))
                tw_ = T["way4"] + 0.07 * i
                kw = clamp(e_back(prog(t, tw_ - 0.05, tw_ + 0.25)))
                if kw > 0.02:
                    dx, dy = path_dir((i + 0.5) / n)
                    px, py = path_pt((i + 0.5) / n)
                    arrow(c, px, py - 34, px + dx * 44 * kw, py - 34 + dy * 44 * kw, PINK, a, w=6, head=16)
            if shown:
                lcd(c, 540, 705, 150, 70, "%d" % shown, a, glow=0.5, col=GOLD, size=48)
                self.say(c, "u_count", 540, 772, 30, GOLD, a=a)
        else:
            self._mech(c, t, a, kk)
        self._end(c)

    def _mech(self, c, t, a, kk):
        T = self.T
        bx, by, br = 300.0, 880.0, 108.0
        kb = clamp(kk("ball5", 0.45))
        ang_b = 70.0 * (t - T["ball5"])
        ball_icon(c, bx, by, br * kb, a * clamp(kb * 1.5), ang_b)
        if kb > 0.5:
            self.say(c, "u_ball", bx, 1150, 30, "#E2E8F0", a=clamp(kb * 1.5) * a)
        kr = clamp(kk("roll5", 0.45))
        slide = 260.0 * (t - T["roll5"])
        roller_icon(c, bx + br + 16, by, 170 * kr, a, vertical=True, ang=slide)
        roller_icon(c, 290.0, by + br + 16, 170 * kr, a, vertical=False, ang=slide * 0.8)
        kw = clamp(kk("slot5", 0.45))
        w1, w2 = (bx + br + 16, 739.0), (149.0, by + br + 16)
        a1, a2 = 150.0 * (t - T["slot5"]), 110.0 * (t - T["slot5"]) + 20.0
        slot_wheel(c, w1[0], w1[1], 50 * kw, a1, a * clamp(kw * 1.5))
        slot_wheel(c, w2[0], w2[1], 50 * kw, a2, a * clamp(kw * 1.5))
        if kw > 0.5:
            self.say(c, "u_wheel", w1[0], 662, 28, "#E2E8F0", a=clamp(kw * 1.5) * a)
        kbm = clamp(kk("beam5", 0.45))
        if kbm > 0.02:
            for (cx_, cy_, ang_) in ((w1[0], w1[1], a1), (w2[0], w2[1], a2)):
                for j, (th, col) in enumerate(((-112.0, CYAN), (-68.0, PINK))):
                    px, py = cx_ + 38 * math.cos(math.radians(th)), cy_ + 38 * math.sin(math.radians(th))
                    c.drawRRect(rr(px - 12, py - 20, 24, 34, 7), P("#0B1220", 0.85 * a * kbm))
                    lit = 0.5 + 0.5 * math.sin(math.radians((ang_ + (7.5 if j else 0.0)) * 12.0))
                    c.drawCircle(px, py - 3, 7.5 * clamp(kbm), P(mix("#334155", col, lit), a * clamp(kbm * 1.5)))
                    if lit > 0.6:
                        add_glow(c, px, py - 3, 36, col, 0.6 * (lit - 0.5) * 2 * a * kbm)
        ko = clamp(kk("order5", 0.45))
        if ko > 0.02:
            flip = -1.0 if t > T["way5"] else 1.0
            c.drawRRect(rr(560, 690, 440, 210, 18), P("#0B1220", 0.0))
            scope_traces(c, 575.0, 700.0, 410.0, 190.0, t, d=flip, a=a * clamp(ko * 1.5))
            text(c, "A", 600, 745, 34, CYAN, "Poppins-Black", a=a * clamp(ko * 1.5), stroke_color="#0B0B0B", stroke_w=6)
            text(c, "B", 600, 835, 34, PINK, "Poppins-Black", a=a * clamp(ko * 1.5), stroke_color="#0B0B0B", stroke_w=6)
            kw5 = clamp(kk("way5", 0.45))
            ax0, ax1 = (680.0, 880.0) if flip > 0 else (880.0, 680.0)
            arrow(c, ax0, 990, ax1, 990, GOLD, 0.95 * a * clamp(ko * 1.5), w=9, head=28)
            self.say(c, "u_order", 780, 1065, 32, GOLD, a=a * clamp(ko * 1.5))
            if kw5 > 0.3:
                check_mark(c, 940, 990, clamp(kw5), 1.0, size=28, lw=12)

    def ui_ball(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("stepc", s("break2") + 0.1, CYAN, 44), ("wayc", T["way4"] - 0.3, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["way4"] + 0.2, s("fix2") - 0.2, x=950, y=520)
            self.red(T["way4"] + 0.2, 1.0)
        else:
            self.seq([("ballc", s("fix2") + 0.1, CYAN, 44), ("beamc", T["order5"] - 0.3, GOOD, 42)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: dirt (break3: lint and a stuttering pointer; fix3: a camera and a chip)
    def draw_dirt(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break3":
            bx, by, br = 280.0, 880.0, 100.0
            ball_icon(c, bx, by, br * clamp(k), a, 60.0 * t)
            kd = clamp((t - T["dirt6"]) / max(0.4, T["lint6"] - T["dirt6"] + 0.6))
            roller_icon(c, bx + br + 16, by, 200, a, vertical=True, ang=200.0 * t, dirt=kd)
            roller_icon(c, 280.0, by + br + 16, 190, a, vertical=False, ang=160.0 * t, dirt=kd)
            kr = clamp(kk("dirt6", 0.45))
            if kr > 0.3:
                self.say(c, "u_dirt", 400, 1150, 32, "#E2E8F0", a=clamp(kr * 1.5) * a)
            ks = clamp(kk("stut6", 0.45))
            tq = math.floor(t * 3.0) / 3.0                                                      # the pointer moves in jerks
            u = (0.5 + 0.5 * math.sin(tq * 2.0 - 1.0)) if ks > 0.05 else (0.5 + 0.5 * math.sin(t * 1.3 - 1.0))

            def scr(cc):
                pts = [(30 + 292 * i / 40.0, 120 - 52 * math.sin(i / 40.0 * 6.0)) for i in range(41)]
                cc.drawPath(path_of(pts), P("#334155", 0.9 * a, stroke=8))
                px, py = along(pts, u)
                if ks > 0.05:
                    for j in range(1, 4):
                        gx, gy = along(pts, clamp(u - 0.09 * j))
                        cursor_arrow(cc, gx, gy, 1.9, 0.28 * a * (1 - j / 4.0))
                cursor_arrow(cc, px, py, 2.3, a)
            monitor_icon(c, 760, 1010, 1.0 * clamp(k), a, scr)
            if ks > 0.05:
                alert_tri(c, 905, 700, clamp(ks), a)
        else:
            self._camera(c, t, a, kk)
        self._end(c)

    def _camera(self, c, t, a, kk):
        T = self.T
        kb = 1.0 - e_in(prog(t, T["ball7"] - 0.1, T["ball7"] + 0.45))
        if kb > 0.02:                                                                           # the ball goes (rolls off to the left)
            bx = 280.0 - 260.0 * (1 - kb)
            ball_icon(c, bx, 880.0, 100.0 * kb, a * kb, 200.0 * t)
            roller_icon(c, 396.0, 880.0, 200 * kb, a * kb, vertical=True, ang=200.0 * t, dirt=1.0)
        kc = clamp(kk("cam7", 0.45))
        lx, ly = 330.0, 700.0
        if kc > 0.02:
            lens_cam(c, lx, ly, 46 * kc, a * clamp(kc * 1.5), glow=0.5 + 0.5 * math.sin(t * 6.0))
            cone = [(lx - 26, ly + 52), (lx + 26, ly + 52), (lx + 190, 850), (lx - 190, 850)]
            poly(c, cone, "#7DD3FC", 0.16 * a * kc)
        fx0, fy0, fw, fh = 140.0, 850.0, 380.0, 230.0
        kf_ = clamp(kk("cam7", 0.6))
        if kf_ > 0.02:
            c.drawRRect(rr(fx0, fy0, fw, fh, 16), P("#0B1426", 0.9 * a * kf_))
            for (px, py) in dot_positions(fx0, fy0, fx0 + fw, fy0 + fh, 0.0, 0.0, n=12):
                c.drawCircle(px, py, 8, P(CYAN, 0.9 * a * kf_))
            c.drawRRect(rr(fx0, fy0, fw, fh, 16), P("#CBD5E1", 0.9 * a * kf_, stroke=4))
            if kf_ > 0.5:
                self.say(c, "u_cam", 330, 1130, 30, "#E2E8F0", a=clamp(kf_ * 1.5) * a)
        kp = clamp(kk("chip7", 0.45))
        if kp > 0.02:
            ic_chip(c, 840.0, 930.0, 0.9 * kp, a * clamp(kp * 1.5), glow=kp, t=t)
            arrow(c, 540, 965, 540 + 150 * kp, 965, GOLD, 0.95 * a, w=7, head=22)
            self.say(c, "u_chip", 840, 1060, 30, "#E2E8F0", a=clamp(kp * 1.5) * a)
        ks_ = clamp(kk("slid7", 0.45))
        if ks_ > 0.02:
            d0 = dot_positions(fx0, fy0, fx0 + fw, fy0 + fh, 0.0, 0.0, n=12)
            d1 = dot_positions(fx0, fy0, fx0 + fw, fy0 + fh, -60.0, -24.0, n=12)
            for (x0_, y0_), (x1_, y1_) in zip(d0, d1):
                if fx0 + 8 < x1_ < fx0 + fw - 8 and fy0 + 8 < y1_ < fy0 + fh - 8:
                    c.drawCircle(x1_, y1_, 8 * ks_, P(PINK, 0.95 * a))
                    arrow(c, x0_, y0_, x0_ + (x1_ - x0_) * ks_, y0_ + (y1_ - y0_) * ks_, GOLD, 0.9 * a, w=4, head=11)
            self.say(c, "u_far", 330, 810, 30, GOLD, a=clamp(ks_ * 1.5) * a)

    def ui_dirt(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("dirtc", s("break3") + 0.1, CYAN, 44), ("stutc", T["stut6"] - 0.3, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["stut6"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["stut6"], 1.0)
        else:
            self.seq([("camc", s("fix3") + 0.1, CYAN, 44), ("chipc", T["chip7"] - 0.3, GOOD, 44)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: shine (break4: pad, stone, glass; fix4: a laser)
    def draw_shine(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        y0, y1 = 1040.0, 1120.0
        ym, sc = 955.0, 1.5
        segs = ((90.0, 380.0, "pad"), (395.0, 685.0, "stone"), (700.0, 990.0, "glass"))
        for x0_, x1_, kind in segs:
            glossy_slab(c, x0_, y0, x1_, y1, a, t, kind)
        if ph == "break4":
            u1 = e_io(prog(t, T["stone8"] - 0.2, T["stone8"] + 0.5))
            u2 = e_io(prog(t, T["clear8"] - 0.2, T["clear8"] + 0.5))
            xm = lerp(lerp(235.0, 540.0, u1), 845.0, u2)
            on_pad, on_stone, on_glass = 1.0 - u1, u1 * (1.0 - u2), u2
            kk_pad = clamp(kk("pad8", 0.4))
            mouse_side(c, xm, ym, a * clamp(k * 1.5), ok=0.9 * on_pad * kk_pad, bad=0.9 * (on_stone + on_glass), sc=sc)
            hit = (xm + 21.0, y0)
            lamp = (xm - 100.0, ym - 10.0)
            kl = clamp(kk("light8", 0.4))
            if kl > 0.02:
                c.drawLine(lamp[0], lamp[1], hit[0], hit[1], P("#FDE68A", 0.95 * a * kl, stroke=5))
                add_glow(c, lamp[0], lamp[1], 34, "#FDE68A", 0.6 * a * kl)
            if on_pad > 0.5 and kk_pad > 0.5 and kl > 0.5:                                      # scatters on the printed pad: the sensor sees it
                for j in range(5):
                    ang_ = math.radians(-60 + 30 * j)
                    c.drawLine(hit[0], hit[1], hit[0] + 80 * math.sin(ang_), hit[1] - 80 * math.cos(ang_), P("#FDE68A", 0.6 * a, stroke=3))
                check_mark(c, xm + 21, 780, 1.0, 1.0, size=28, lw=12)
            if on_stone > 0.5 and kl > 0.5:                                                    # a mirror on stone: the light bounces away
                c.drawLine(hit[0], hit[1], hit[0] + 190, hit[1] - 150, P("#FDE68A", 0.9 * a, stroke=5))
                xmark(c, xm + 21, 780, 1.0, a, size=26, lw=12)
            if on_glass > 0.5 and kl > 0.5:                                                    # through clear glass: the light goes on down
                c.drawLine(hit[0], hit[1], hit[0] + 190, 1190, P("#FDE68A", 0.8 * a, stroke=5))
                xmark(c, xm + 21, 780, 1.0, a, size=26, lw=12)
            for (xa, xb, key, tk) in ((90.0, 380.0, "u_pad", "pad8"), (395.0, 685.0, "u_stone", "stone8"), (700.0, 990.0, "u_clear", "clear8")):
                kt = clamp(kk(tk, 0.45))
                if kt > 0.02:
                    self.say(c, key, (xa + xb) / 2, 1172, 26, "#E2E8F0", a=clamp(kt * 1.5) * a)
            kg = clamp(kk("gloss8", 0.45))
            if kg > 0.02:
                star4(c, 560, 1060, 0.9 * kg, a * clamp(kg * 1.5), col="#FFFFFF")
                star4(c, 640, 1098, 0.6 * kg, a * clamp(kg * 1.5), col="#FFFFFF")
                self.say(c, "u_gloss", 540, 650, 36, GOLD, a=clamp(kg * 1.5) * a)
        else:
            xm = 540.0
            kl = clamp(kk("laser9", 0.45))
            kg = clamp(kk("gloss9", 0.4))
            mouse_side(c, xm, ym, a, laser=1.0 if kl > 0.3 else 0.0, ok=0.9 * kg, bad=0.0, sc=sc)
            if kl > 0.02:
                lamp = (xm - 100.0, ym - 10.0)
                hit = (xm + 21.0, y0)
                c.drawLine(lamp[0], lamp[1], hit[0], hit[1], P("#C4B5FD", 0.95 * a * kl, stroke=5))
                c.drawLine(lamp[0], lamp[1], hit[0], hit[1], P("#FFFFFF", 0.9 * a * kl, stroke=2))
                add_glow(c, hit[0], hit[1], 46, "#C4B5FD", 0.7 * a * kl)
                self.say(c, "u_laser", xm - 190, 760, 36, "#C4B5FD", a=clamp(kl * 1.5) * a)
            if kg > 0.02:
                rng = random.Random(4)
                for j in range(14):
                    c.drawCircle(xm + 21 + rng.uniform(-90, 90), 1030 + rng.uniform(-20, 8), 4 * kg, P("#C4B5FD", 0.8 * a * kg))
                check_mark(c, xm + 21, 780, clamp(kg), 1.0, size=28, lw=12)
                self.say(c, "u_gloss", 540, 650, 36, GOLD, a=clamp(kg * 1.5) * a)
        self._end(c)

    def ui_shine(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("padc", s("break4") + 0.1, CYAN, 44), ("glossc", T["stone8"] - 0.3, WARN, 42)], s("fix4") - 0.1)
            self.badge("alert", T["clear8"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["clear8"], 1.0)
        else:
            self.seq([("lasc", s("fix4") + 0.1, CYAN, 46), ("betc", T["gloss9"] - 0.3, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: selfcheckout (a self-checkout machine is next)
    def draw_selfcheckout(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("cta",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        sc = clamp(prog(t, T["next10"] - 0.1, T["next10"] + 0.9))
        kiosk_icon(c, 420.0, 1150.0, 0.95 * clamp(k), a, scan=t * 0.18 if sc > 0.02 else 0.0, lamp=clamp(g), bag=clamp(g * 1.5))
        for i in range(3):
            u = prog(t, T["next10"] - 0.1 + 0.28 * i, T["next10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(420, 860, lerp(120, 420, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1190, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (a film strip of pictures)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        d = -1.0 if self.rtl else 1.0
        kk = lambda key, d_=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d_))
        kl = clamp(kk("thou12", 0.5))
        lens_cam(c, 540, 770, 50 * kl, a * clamp(kl * 1.5), glow=clamp(0.5 + 0.5 * math.sin(t * 9.0)))
        ks = clamp(kk("pic12", 0.5))
        if ks > 0.02:
            c.drawRRect(rr(60, 900, 960, 190, 12), P("#05070F", 0.9 * a * ks))
            for i in range(8):
                xx = ((i * 160.0 + d * t * 520.0) % 1280.0) - 160.0
                c.drawRRect(rr(xx + 10, 920, 140, 150, 10), P("#16213F", 0.95 * a * ks))
                surface_dots(c, xx + 16, 926, xx + 144, 1064, 0.0, 0.0, 0.9 * a * ks, col=CYAN, n=7, seed=100 + i, rmax=6.0)
            for sx in range(0, 1040, 40):
                c.drawRect(R(70 + sx, 906, 18, 10), P("#0B1220", 0.9 * a * ks))
                c.drawRect(R(70 + sx, 1074, 18, 10), P("#0B1220", 0.9 * a * ks))
        kc = clamp(kk("sec12", 0.5))
        if kc > 0.02:
            clock_icon(c, 880 if not self.rtl else 200, 740, 62 * kc, a, t * 14.0)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (the mouse stares at the desk)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        desk_top(c, 70, 900, 1010, 1185, a)
        surface_dots(c, 70, 900, 1010, 1185, 40.0 * math.sin(t * 0.9), 0.0, 0.55 * a, n=60, seed=55)
        mouse_body(c, 540, 930, 1.35 * clamp(k), a)
        kst = clamp(kk("stare14", 0.4))
        eyes_look(c, 540, 850, 1.1 * clamp(k), a, dx=0.0, dy=1.0 * kst)
        kd = clamp(kk("day14", 0.45))
        if kd > 0.02:
            clock_icon(c, 880, 700, 62 * kd, a, t * 14.0)
            self.say(c, "u_day", 880, 810, 30, "#E2E8F0", a=clamp(kd * 1.5) * a)
        ku = clamp(kk("up14", 0.45))
        if ku > 0.02:
            arrow(c, 250, 800, 250, 800 - 110 * ku, GOLD, 0.95 * a, w=9, head=28)
            xmark(c, 250, 740, ku, a, size=48, lw=16)
            self.say(c, "u_up", 250, 840, 30, GOLD, a=clamp(ku * 1.5) * a)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["up14"] - 0.5, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 110), -10), (0.1, sfx.pop(111), -6), (T["comp1"], sfx.pop(112), -6), (T["see1"], sfx.pop(113), -6),
              (T["see1"] + 0.15, sfx.womp(), -12), (T["hand1"], sfx.pop(114), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 115), -6), (T["mouse2"], sfx.click(116), -6), (T["went2"], sfx.pop(117), -6),
               (T["went2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 118), -6), (T["two3"], sfx.pop(119), -6), (T["two3"] + 0.15, sfx.click(120), -6),
               (T["left3"], sfx.pop(121), -6), (T["fwd3"], sfx.pop(122), -6), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 123), -6), (T["comp4"], sfx.whoosh(0.7, True, 124), -10), (T["way4"], sfx.pop(125), -6),
               (T["way4"] + 0.2, sfx.womp(), -10), (T["way4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["steps4"] + 0.11 * i, sfx.tick(), -12) for i in range(0, 12, 2)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 126), -6), (T["ball5"], sfx.pop(127), -6), (T["roll5"], sfx.pop(128), -6),
               (T["slot5"], sfx.click(129), -6), (T["beam5"], sfx.beep(1700.0, 0.09), -14), (T["order5"], sfx.pop(130), -6),
               (T["way5"], sfx.click(131), -6), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 132), -6), (T["roll6"], sfx.pop(133), -6), (T["dirt6"], sfx.pop(134), -6),
               (T["lint6"], sfx.pop(135), -6), (T["stut6"], sfx.buzz(0.4), -10), (T["stut6"] + 0.1, sfx.womp(), -10),
               (T["stut6"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 136), -6), (T["ball7"], sfx.whoosh(0.5, True, 137), -8), (T["cam7"], sfx.click(138), -6),
               (T["chip7"], sfx.pop(139), -6), (T["slid7"], sfx.pop(140), -6), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 141), -6), (T["pad8"], sfx.pop(142), -6), (T["light8"], sfx.pop(143), -6),
               (T["stone8"], sfx.pop(144), -6), (T["gloss8"], sfx.sparkle(0.6, 6, 145), -10), (T["clear8"], sfx.womp(), -10),
               (T["clear8"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 146), -6), (T["laser9"], sfx.beep(2400.0, 0.12), -10), (T["gloss9"], sfx.pop(147), -6),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(148), 0), (T["follow"] - 0.15, sfx.pop(149), -4), (T["next10"], sfx.click(150), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 151), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 152), -6), (T["feel11"], sfx.pop(153), -6), (T["meas11"], sfx.pop(154), -6),
               (T["slid11"], sfx.whoosh(0.5, True, 155), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 156), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(157), -2), (T["cong2"], sfx.sparkle(1.4, 18, 158), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 159), -6), (T["stare14"], sfx.pop(160), -6), (T["day14"], sfx.pop(161), -6),
               (T["up14"], sfx.sparkle(0.9, 8, 162), -6), (T["up14"] + 0.1, sfx.ding(), -8)]
        return ev


NAME = "mouse"
EPISODE = ComputerMouse
