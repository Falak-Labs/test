"""Episode 179 - the self-checkout (STYLE v4, look 3).  The machine cannot see what is in the bag: it weighs the bagging area; every item you scan
has a weight it expects and you may go on only if the two match; loose fruit has no barcode, so you pick the kind on the screen and the scale
weighs it; no scale is exact (a patent says weight measurement errors do occur), so a match only has to be close and the machine stops when the
weights differ by more than a set amount; one article says light things, like bread or a thin fruit bag, can confuse the scale; so the machine
tells you to wait and a person comes to check; it only checks that the weight is what it expected; these machines reached shoppers in July 1986
and by 2013 there were 191,000 (the researched entry in kit/series/LINEUP.md).
Made-up machine, bag and worker: no brand, store, maker or person, no tolerance number, no theft numbers, no flagged-shopper angle, and a shopper
is never shown doing anything wrong.

Sets: front (hook: the machine with a crossed-out eye and a bag; break1: the alert lamp and a "?"; fix1: the scanned item goes in the bag, a dial
reads the weight and a gold tick marks the expected weight; reveal: the same with the eye crossed out; closer: the whole machine with sparkles),
fruit (break2: apples and a crossed-out barcode; fix2: a touch screen of fruit tiles and a scale with an apple), gauge (break3: a dial that wobbles
and a patent page; fix3: a green band, a stop sign and the needle leaving the band), bread (break4: a newspaper, bread and a thin bag on a scale and
a confused dial; fix4: the amber lamp and a worker who comes to check), teaser (cta: the lunar lander), stat (a calendar page and a grid of small
machines), tag (a dial with a face that has never doubted itself).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from bathscale import dial, weight_icon
from chairlift import bananas
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
KX, KY, KS = 330.0, 1165.0, 0.9                         # the machine: the middle of its foot and its scale
BAGX, BAGY = KX + 245 * KS, KY - 202 * KS               # the bag stands on the shelf here
DX, DY, DR = 830.0, 850.0, 100.0                        # the dial of the front set
TICK = 25.0                                             # the expected weight on a dial (degrees from straight up)


# ---------------------------------------------------------------------------------------------- small pictures
def dial_arc(c, x, y, r, a0, a1, col, a=1.0, w=16.0):
    """A band on a dial from angle a0 to a1 (degrees from straight up, clockwise), at radius r."""
    if a <= 0.01:
        return
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), a0 - 90.0, a1 - a0, False, P(col, a, stroke=w, cap="butt"))


def dial_tick(c, x, y, r, ang, col=GOLD, a=1.0, w=9.0):
    """A gold mark on the rim of a dial (the expected weight)."""
    if a <= 0.01:
        return
    an = math.radians(ang)
    p0 = (x + math.sin(an) * r * 0.66, y - math.cos(an) * r * 0.66)
    p1 = (x + math.sin(an) * r * 1.08, y - math.cos(an) * r * 1.08)
    c.drawLine(p0[0], p0[1], p1[0], p1[1], P("#0B0B0B", 0.8 * a, stroke=w + 5))
    c.drawLine(p0[0], p0[1], p1[0], p1[1], P(col, a, stroke=w))


def stop_sign(c, x, y, s=1.0, a=1.0, lit=0.0):
    """A stop sign (a red octagon with a white bar), (x, y) = its middle, about 150 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    pts = [(x + 76 * s * math.cos(math.radians(22.5 + 45 * i)), y + 76 * s * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    if lit > 0.01:
        add_glow(c, x, y, 130 * s, RL, 0.6 * lit * a)
    poly(c, pts, "#0B0B0B", a, stroke=14 * s)
    poly(c, pts, mix("#7F1D1D", RL, 0.5 + 0.5 * lit), a)
    c.drawRRect(rr(x - 46 * s, y - 9 * s, 92 * s, 18 * s, 6 * s), P("#FFFFFF", a))


def hourglass(c, x, y, s=1.0, a=1.0, t=0.0):
    """An hourglass, (x, y) = its middle, about 56 wide and 84 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    top = [(x - 26 * s, y - 40 * s), (x + 26 * s, y - 40 * s), (x, y)]
    bot = [(x - 26 * s, y + 40 * s), (x + 26 * s, y + 40 * s), (x, y)]
    f = (t * 0.5) % 1.0
    poly(c, bot, "#FDE68A", a)
    poly(c, [(x - 22 * s * (1 - f), y - 36 * s + 20 * s * f), (x + 22 * s * (1 - f), y - 36 * s + 20 * s * f), (x, y - 2 * s)], "#FBBF24", a)
    poly(c, top, "#E0F2FE", 0.35 * a)
    poly(c, top, "#E0F2FE", a, stroke=4 * s)
    poly(c, bot, "#E0F2FE", a, stroke=4 * s)
    c.drawLine(x - 30 * s, y - 42 * s, x + 30 * s, y - 42 * s, P("#E0F2FE", a, stroke=6 * s))
    c.drawLine(x - 30 * s, y + 42 * s, x + 30 * s, y + 42 * s, P("#E0F2FE", a, stroke=6 * s))


def fruit_tile(cc, x, y, kind, a=1.0, hi=0.0):
    """One tile of the touch screen (96 x 96 at (x, y)) with a fruit on it."""
    cc.drawRRect(rr(x, y, 96, 96, 12), P("#E2E8F0", 0.95 * a))
    if hi > 0.01:
        cc.drawRRect(rr(x - 3, y - 3, 102, 102, 14), P(GOLD, a * hi, stroke=6))
    if kind == "apple":
        apple_icon(cc, x + 48, y + 88, 0.95, a)
    elif kind == "banana":
        bananas(cc, x + 48, y + 18, 0.62, a)
    else:
        cc.drawCircle(x + 48, y + 52, 32, P("#FB923C", a))
        cc.drawCircle(x + 48, y + 52, 32, P("#0B1220", 0.8 * a, stroke=4))
        cc.drawCircle(x + 38, y + 42, 7, P("#FFFFFF", 0.45 * a))
        cc.drawCircle(x + 48, y + 20, 5, P("#4ADE80", a))


# ---------------------------------------------------------------------------------------------- the episode
class SelfCheckout(Room5, Mix, EpisodeV2):
    BUILD_NO = 179
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "SELF-CHECKOUT", "ar_sa": "كاشير ذاتي"}
    EMPH = {"en": ["MACHINE", "SEE", "BAG", "WRONG", "BAGGING", "KNOW", "WEIGHS", "SCAN", "EXPECTS", "MATCH", "FRUIT", "BARCODE", "PICK",
                   "SCREEN", "SCALE", "EXACT", "PATENT", "ERRORS", "CLOSE", "STOPS", "DIFFER", "AMOUNT", "ARTICLE", "LIGHT", "BREAD",
                   "CONFUSE", "WAIT", "PERSON", "CHECK", "FOLLOW", "LUNAR", "LANDER", "WEIGHT", "EXPECTED", "JULY", "HUNDRED", "THOUSAND",
                   "CONGRATS", "YOURSELF", "NEVER", "DOUBTED"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["مكينة", "تشوف", "الكيس", "غلط", "الأكياس", "تعرف", "تزن", "تمسحه", "متوقع", "نفسه", "الفواكه",
                                                    "باركود", "تختار", "الشاشة", "الميزان", "ميزان", "دقيق", "براءة", "أخطاء", "يتقاربون",
                                                    "توقف", "الفرق", "معيّن", "مقالة", "الخفيفة", "الخبز", "تلخبط", "انتظر", "موظف", "يشوف",
                                                    "تابعنا", "مركبة", "الوزن", "توقعت", "يوليو", "واحد", "مبروك", "ومبروك", "بنفسك", "عمره",
                                                    "شك"]]}
    KEYS = {"ar_sa": {
        ("hook", "MACHINE"): "مكينه", ("hook", "SEE"): "تشوف", ("hook", "BAG"): "الكيس",
        ("break1", "WRONG"): "غلط", ("break1", "BAGGING"): "الاكياس", ("break1", "KNOW"): "تعرف",
        ("fix1", "WEIGHS"): "تزن", ("fix1", "SCAN"): "تمسحه", ("fix1", "EXPECTS"): "متوقع", ("fix1", "MATCH"): "نفسه",
        ("break2", "FRUIT"): "الفواكه", ("break2", "BARCODE"): "باركود", ("break2", "KNOW"): "تعرف",
        ("fix2", "PICK"): "تختار", ("fix2", "SCREEN"): "الشاشه", ("fix2", "SCALE"): "الميزان",
        ("break3", "SCALE"): "ميزان", ("break3", "EXACT"): "دقيق", ("break3", "PATENT"): "براءه", ("break3", "ERRORS"): "اخطاء",
        ("fix3", "CLOSE"): "يتقاربون", ("fix3", "STOPS"): "توقف", ("fix3", "DIFFER"): "الفرق", ("fix3", "AMOUNT"): "معين",
        ("break4", "ARTICLE"): "مقاله", ("break4", "LIGHT"): "الخفيفه", ("break4", "BREAD"): "الخبز", ("break4", "CONFUSE"): "تلخبط",
        ("fix4", "WAIT"): "انتظر", ("fix4", "PERSON"): "موظف", ("fix4", "CHECK"): "يشوف",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "LUNAR"): "مركبه",
        ("reveal", "SEE"): "تشوف", ("reveal", "CHECKS"): "تتاكد", ("reveal", "WEIGHT"): "الوزن", ("reveal", "EXPECTED"): "توقعت",
        ("stat", "JULY"): "يوليو", ("stat", "HUNDRED"): "واحد",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SCALE"): "الميزان", ("tag", "NEVER"): "عمره", ("tag", "DOUBTED"): "شك"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a lunar lander"),
                   "stat": [("1986", "REACHED SHOPPERS"), ("191,000", "MACHINES BY 2013")],
                   "L": {"name": "SELF-CHECKOUT", "hookc": "IT CANNOT SEE INSIDE THE BAG", "wrongc": "BUT IT SAYS SOMETHING IS WRONG",
                         "whyc": "HOW DOES IT KNOW?", "weighc": "IT WEIGHS THE BAGGING AREA", "matchc": "THE TWO WEIGHTS MUST MATCH",
                         "fruitc": "LOOSE FRUIT HAS NO BARCODE", "knowc": "SO IT CANNOT KNOW WHAT IT IS", "pickc": "YOU PICK THE KIND ON SCREEN",
                         "scalec": "AND THE SCALE WEIGHS IT", "exactc": "BUT NO SCALE IS EXACT", "patc": "A PATENT: ERRORS DO OCCUR",
                         "closec": "A MATCH ONLY HAS TO BE CLOSE", "stopc": "TOO FAR OFF, IT STOPS", "artc": "ONE ARTICLE SAYS LIGHT THINGS",
                         "confc": "BREAD AND THIN BAGS CONFUSE IT", "waitc": "IT TELLS YOU TO WAIT", "perc": "A PERSON COMES TO CHECK",
                         "rv1": "IT NEVER SEES YOUR BAG", "rv2": "IT ONLY CHECKS THE WEIGHT", "tag1": "THE SCALE IS SURE OF ITSELF",
                         "tag2": "IT HAS NEVER DOUBTED",
                         "u_eye": "CANNOT SEE", "u_scan": "SCAN", "u_expect": "EXPECTED", "u_weigh": "WEIGHT", "u_apple": "APPLE",
                         "u_nobar": "NO BARCODE", "u_err": "ERRORS DO OCCUR", "u_band": "CLOSE ENOUGH", "u_amount": "SET AMOUNT",
                         "u_light": "LIGHT", "u_wait": "PLEASE WAIT", "u_next": "NEXT", "u_jul": "JULY", "u_stop": "STOP"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: مركبة هبوط على القمر"),
                      "stat": [("1986", "وصلت للمتسوقين"), ("191,000", "مكينة بحلول 2013")],
                      "L": {"name": "كاشير ذاتي", "hookc": "ما تشوف وش في الكيس", "wrongc": "ومع كذا تقول فيه شي غلط",
                            "whyc": "كيف تعرف؟", "weighc": "تزن الأكياس", "matchc": "الوزنين لازم يتطابقون",
                            "fruitc": "الفواكه ما عليها باركود", "knowc": "فما تعرف وش هي", "pickc": "تختار النوع من الشاشة",
                            "scalec": "والميزان يوزنها", "exactc": "بس ما فيه ميزان دقيق", "patc": "براءة اختراع: الأخطاء تصير",
                            "closec": "يكفي إن الوزنين يتقاربون", "stopc": "لو الفرق كبير توقف", "artc": "مقالة: الأشياء الخفيفة",
                            "confc": "الخبز والأكياس الرفيعة تلخبط", "waitc": "تقول لك انتظر", "perc": "ويجي موظف يشوف",
                            "rv1": "ما تشوف كيسك أبدًا", "rv2": "بس تتأكد من الوزن", "tag1": "الميزان واثق من نفسه",
                            "tag2": "عمره ما شك",
                            "u_eye": "ما تشوف", "u_scan": "مسح", "u_expect": "المتوقع", "u_weigh": "الوزن", "u_apple": "تفاح",
                            "u_nobar": "بدون باركود", "u_err": "الأخطاء تصير", "u_band": "قريب كفاية", "u_amount": "حد معيّن",
                            "u_light": "خفيف", "u_wait": "انتظر", "u_next": "الجاي", "u_jul": "يوليو", "u_stop": "وقف"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "mach1": ("hook", "MACHINE", 0.2), "see1": ("hook", "SEE", 0.5), "bag1": ("hook", "BAG", 0.88),
            "wrong2": ("break1", "WRONG", 0.2), "bagging2": ("break1", "BAGGING", 0.55), "know2": ("break1", "KNOW", 0.9),
            "weigh3": ("fix1", "WEIGHS", 0.1), "scan3": ("fix1", "SCAN", 0.3), "expect3": ("fix1", "EXPECTS", 0.6), "match3": ("fix1", "MATCH", 0.92),
            "fruit4": ("break2", "FRUIT", 0.2), "bar4": ("break2", "BARCODE", 0.4), "know4": ("break2", "KNOW", 0.85),
            "pick5": ("fix2", "PICK", 0.25), "screen5": ("fix2", "SCREEN", 0.55), "scale5": ("fix2", "SCALE", 0.82),
            "scale6": ("break3", "SCALE", 0.2), "exact6": ("break3", "EXACT", 0.4), "patent6": ("break3", "PATENT", 0.6), "err6": ("break3", "ERRORS", 0.85),
            "close7": ("fix3", "CLOSE", 0.2), "stops7": ("fix3", "STOPS", 0.4), "differ7": ("fix3", "DIFFER", 0.6), "amount7": ("fix3", "AMOUNT", 0.85),
            "art8": ("break4", "ARTICLE", 0.2), "light8": ("break4", "LIGHT", 0.4), "bread8": ("break4", "BREAD", 0.6), "conf8": ("break4", "CONFUSE", 0.88),
            "wait9": ("fix4", "WAIT", 0.3), "person9": ("fix4", "PERSON", 0.6), "check9": ("fix4", "CHECK", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "LUNAR", 0.85),
            "see11": ("reveal", "SEE", 0.15), "checks11": ("reveal", "CHECKS", 0.4), "weight11": ("reveal", "WEIGHT", 0.65), "exp11": ("reveal", "EXPECTED", 0.9),
            "jul12": ("stat", "JULY", 0.3), "hun12": ("stat", "HUNDRED", 0.8),
            "cong13": ("closer", "CONGRATS", 0.16),
            "scale14": ("tag", "SCALE", 0.2), "never14": ("tag", "NEVER", 0.5), "doubt14": ("tag", "DOUBTED", 0.85)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["mach1", "see1", "bag1"], 0.5)
        chain(T, ["wrong2", "bagging2", "know2"], 0.6)
        chain(T, ["weigh3", "scan3", "expect3", "match3"], 0.9)
        chain(T, ["fruit4", "bar4", "know4"], 0.6)
        chain(T, ["pick5", "screen5", "scale5"], 0.6)
        chain(T, ["scale6", "exact6", "patent6", "err6"], 0.5)
        chain(T, ["close7", "stops7", "differ7", "amount7"], 0.6)
        chain(T, ["art8", "light8", "bread8", "conf8"], 0.5)
        chain(T, ["wait9", "person9", "check9"], 0.6)
        chain(T, ["see11", "checks11", "weight11", "exp11"], 0.5)
        chain(T, ["scale14", "never14", "doubt14"], 0.6)
        T["fix1end"] = min(T["match3"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(T["scale5"] + 1.5, s("break3") - 0.5)
        T["fix3end"] = min(T["amount7"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["check9"] + 1.3, s("cta") - 0.5)
        T["s1"] = max(T["jul12"], s("stat") + 0.9)
        T["s2"] = max(T["hun12"], T["s1"] + 1.8)
        for lab, ph, d in (("break2", "fruit", 1), ("break3", "gauge", -1), ("break4", "bread", 1), ("cta", "teaser", -1),
                           ("reveal", "front", 1), ("stat", "stat", -1), ("closer", "front", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["know2"], T["fix1end"]), (T["know4"], T["fix2end"]), (T["err6"], T["fix3end"]), (T["conf8"], T["fix4end"])]
        self.shakes = [(T["know2"] - 0.1, 0.25, 3), (T["fix1end"], 0.3, 4), (T["know4"], 0.3, 4), (T["fix2end"], 0.3, 4),
                       (T["err6"], 0.35, 5), (T["fix3end"], 0.3, 4), (T["conf8"], 0.4, 6), (T["fix4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: front (hook, break1, fix1, reveal, closer)
    def draw_front(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "fix1", "reveal", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("hook", "reveal", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "closer":
            self._front_closer(c, t, k, a)
        else:
            self._front_main(c, t, ph, k, a, kk)
        self._end(c)

    def _front_main(self, c, t, ph, k, a, kk):
        T, s = self.T, self.tl.s
        pulse = 0.5 + 0.5 * math.sin(t * 8.0)
        pk = clamp(kk("mach1", 0.45)) if ph == "hook" else clamp(k)
        kb = clamp(kk("bag1", 0.45)) if ph == "hook" else 1.0
        lamp = 0.0
        if ph == "break1":
            lamp = clamp(kk("wrong2", 0.4)) * (0.55 + 0.45 * pulse)
        elif ph == "fix1":
            lamp = (1.0 - prog(t, T["weigh3"], T["weigh3"] + 0.4)) * (0.55 + 0.45 * pulse)
        scan_on = (ph == "fix1") and (T["scan3"] - 0.3 < t < T["scan3"] + 0.9)

        def scr(cc):                                                                           # what the glass shows
            if ph == "hook":
                ke = clamp(kk("see1", 0.4))
                if ke > 0.02:
                    eye_icon(cc, 88, 63, 0.95 * ke, a)
                    xmark(cc, 88, 63, ke, a, size=32, lw=11)
            elif ph == "break1":
                kw = clamp(kk("wrong2", 0.4))
                if kw > 0.02:
                    alert_tri(cc, 88, 66, 1.7 * kw, a)
            elif ph == "fix1":
                kx_ = clamp(kk("expect3", 0.4))
                if kx_ > 0.02:
                    weight_icon(cc, 88, 76, 0.55 * kx_, a)
            else:
                if t < T["exp11"]:
                    ke = clamp(kk("see11", 0.4))
                    if ke > 0.02:
                        eye_icon(cc, 88, 63, 0.95 * ke, a)
                        xmark(cc, 88, 63, ke, a, size=32, lw=11)
                else:
                    weight_icon(cc, 88, 76, 0.55 * clamp(kk("exp11", 0.4)), a)
        kiosk_icon(c, KX, KY, KS * pk, a * clamp(pk * 1.5), scan=(t * 0.2 + 0.05) if scan_on else 0.0, lamp=lamp, bag=kb, screen=scr)
        if ph == "hook" and clamp(kk("see1", 0.4)) > 0.3:
            self.say(c, "u_eye", 760, 800, 34, "#E2E8F0", a=clamp(kk("see1", 0.4) * 1.5) * a)
        if ph == "break1":
            kbg = clamp(kk("bagging2", 0.4))
            if kbg > 0.02:
                add_glow(c, BAGX, BAGY - 50, 120, RL, 0.55 * kbg * (0.6 + 0.4 * pulse) * a)
            self.q(c, t, T["know2"], 840, 820, 150)
        if ph in ("fix1", "reveal"):
            self._front_dial(c, t, ph, a, kk)

    def _front_dial(self, c, t, ph, a, kk):
        T = self.T
        if ph == "fix1":
            kd = clamp(kk("weigh3", 0.45))
            t_add = T["scan3"] + 0.9
            n_add = e_out(prog(t, t_add, t_add + 0.8))
            ang = lerp(-75.0, TICK, n_add) + (2.0 * math.sin(t * 9.0) * n_add)
            kt = clamp(kk("expect3", 0.4))
            km = clamp(kk("match3", 0.4))
            # the scanned item travels over the scanner and into the bag
            u1 = e_io(prog(t, T["scan3"] - 0.6, T["scan3"] + 0.1))
            u2 = e_io(prog(t, T["scan3"] + 0.4, T["scan3"] + 1.1))
            if t > T["scan3"] - 0.7 and u2 < 1.0:
                ix = lerp(lerp(800.0, KX, u1), BAGX, u2)
                iy = lerp(lerp(780.0, 862.0, u1), BAGY - 80.0, u2)
                pack_item(c, ix, iy, lerp(0.85, 0.5, u2), a * (1.0 - 0.8 * u2))
                if u1 > 0.6 and u2 < 0.1:
                    self.say(c, "u_scan", KX + 10, 690, 32, GOLD, a=a)
        else:
            kd = clamp(kk("weight11", 0.45))
            ang = TICK + 2.0 * math.sin(t * 9.0)
            kt = clamp(kk("exp11", 0.4))
            km = clamp(kk("checks11", 0.4))
        if kd > 0.02:
            dial(c, DX, DY, DR * clamp(kd), ang, a * clamp(kd * 1.5), glow=0.0)
            if ph == "fix1":
                arrow(c, BAGX + 100, BAGY + 26, DX - 140, DY + 60, GOLD, 0.9 * a * clamp(kd), w=6, head=18)
            self.say(c, "u_weigh", DX, DY + 150, 30, "#E2E8F0", a=clamp(kd * 1.5) * a)
        if kt > 0.02:
            dial_tick(c, DX, DY, DR, TICK, GOLD, clamp(kt * 1.5) * a)
            self.say(c, "u_expect", DX, DY - 150, 30, GOLD, a=clamp(kt * 1.5) * a)
        if km > 0.02 and (ph == "reveal" or t > T["match3"] - 0.1):
            text(c, "=", 640, 800, 84 * clamp(km), GOLD, "Poppins-Black", a=clamp(km * 1.5) * a, stroke_color="#0B0B0B", stroke_w=8)
            check_mark(c, DX + 120, DY - 110, clamp(km), 1.0, size=30, lw=12)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        kiosk_icon(c, 350.0, 1172.0, 1.1 * clamp(k), a, lamp=0.0, bag=1.0)
        for dx, dy, ss_, ph_ in ((-420, -330, 1.0, 0.0), (400, -350, 0.8, 1.7), (-380, 40, 0.7, 3.1), (420, 20, 0.9, 2.2)):
            star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("wrongc", s("break1") + 0.1, ORG, 44), ("whyc", T["know2"] - 0.3, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["know2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["know2"] + 0.1, 1.0)
        elif ph == "fix1":
            self.seq([("weighc", s("fix1") + 0.1, CYAN, 44), ("matchc", T["expect3"] - 0.3, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["checks11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: fruit (break2: no barcode; fix2: pick on the screen, the scale weighs)
    def draw_fruit(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break2":
            for i, (ax, ay, asz) in enumerate(((250.0, 1060.0, 1.7), (400.0, 1075.0, 1.8), (320.0, 960.0, 1.5))):
                kf_ = clamp(kk("fruit4", 0.45 + 0.1 * i)) if t > T["fruit4"] - 0.1 + 0.12 * i else 0.0
                apple_icon(c, ax, ay, asz * kf_, a * clamp(kf_ * 1.5))
            kbc = clamp(kk("bar4", 0.45))
            if kbc > 0.02:
                barcode_icon(c, 740, 900, 230 * clamp(kbc), 130 * clamp(kbc), a * clamp(kbc * 1.5))
                xmark(c, 740, 900, clamp(kbc), a, size=78, lw=22)
                self.say(c, "u_nobar", 740, 1040, 34, "#E2E8F0", a=clamp(kbc * 1.5) * a)
            self.q(c, t, T["know4"], 330, 800, 150)
        else:
            self._fruit_fix(c, t, a, kk)
        self._end(c)

    def _fruit_fix(self, c, t, a, kk):
        T = self.T
        mx_, my_, ms_ = 290.0, 1010.0, 1.0
        km = clamp(kk("pick5", 0.45))
        hi = clamp(kk("screen5", 0.4))

        def scr(cc):
            cc.drawRRect(rr(14, 14, 324, 30, 8), P("#7DD3FC", 0.8 * a))
            for i, kind in enumerate(("apple", "banana", "orange")):
                fruit_tile(cc, 18 + i * 112, 66, kind, a, hi if kind == "apple" else 0.0)
        monitor_icon(c, mx_, my_, ms_ * km, a * clamp(km * 1.5), scr)
        if km > 0.6:
            tx, ty = mx_ - 176 + 18 + 48, my_ - 328 + 66 + 48
            rings(c, tx, ty, t, T["pick5"] + 0.2, r0=20, r1=90, col=GOLD, a=0.9 * a, period=1.2, n=2, w=6, on=1.0 - hi)
            if hi > 0.2:
                check_mark(c, tx + 60, ty - 70, clamp(hi), 1.0, size=22, lw=10)
        ks = clamp(kk("scale5", 0.45))
        if ks > 0.02:
            drop_ = e_in(prog(t, T["scale5"], T["scale5"] + 0.45))
            press = e_out(prog(t, T["scale5"] + 0.4, T["scale5"] + 0.8))
            scale_pan(c, 800.0, 1170.0, 0.9 * ks, a * clamp(ks * 1.5), press)
            top = 1170.0 - (150.0 - 40.0 * press) * 0.9
            ay = lerp(760.0, top, drop_)
            apple_icon(c, 800.0, ay, 1.3 * clamp(ks), a * clamp(ks * 1.5))
            ang = lerp(-75.0, -20.0, press) + 2.0 * math.sin(t * 9.0) * press
            dial(c, 800.0, 760.0, 80.0 * clamp(ks), ang, a * clamp(ks * 1.5), glow=0.0)

    def ui_fruit(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("fruitc", s("break2") + 0.1, CYAN, 44), ("knowc", T["know4"] - 0.3, WARN, 42)], s("fix2") - 0.1)
            self.badge("alert", T["know4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["know4"] + 0.1, 1.0)
        else:
            self.seq([("pickc", s("fix2") + 0.1, CYAN, 42), ("scalec", T["scale5"] - 0.3, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: gauge (break3: a wobbling dial and a patent page; fix3: a green band and a stop sign)
    def draw_gauge(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        gx, gy, gr = 390.0, 900.0, 170.0
        if ph == "break3":
            kd = clamp(kk("scale6", 0.45))
            amp = 4.0 + 24.0 * e_out(prog(t, T["exact6"] - 0.1, T["exact6"] + 0.8))
            ang = TICK + amp * math.sin(t * 9.0) + 0.6 * amp * math.sin(t * 14.0 + 1.0)
            if kd > 0.02:
                c.drawArc(R(gx - gr * 0.9, gy - gr * 0.9, gr * 1.8, gr * 1.8), TICK - amp - 90.0, 2 * amp, True, P(ORG, 0.35 * a * kd))
                dial(c, gx, gy, gr * clamp(kd), ang, a * clamp(kd * 1.5), glow=0.0)
            kp = clamp(kk("patent6", 0.45))
            if kp > 0.02:
                c.save()
                c.translate(800.0, 880.0)
                c.scale(clamp(kp), clamp(kp))
                c.drawRRect(rr(-100, -140, 200, 280, 12), P("#0B1220", 0.45 * a))
                c.drawRRect(rr(-96, -136, 192, 272, 12), P("#F8FAFC", a))
                c.drawRect(R(-70, -110, 140, 20), P("#334155", a))
                for i in range(6):
                    c.drawLine(-70, -70 + i * 22, 70 - (24 if i == 5 else 0), -70 + i * 22, P("#94A3B8", a, stroke=6))
                c.drawCircle(52, 96, 24, P("#EF4444", a))
                c.drawCircle(52, 96, 12, P("#FCA5A5", a))
                c.restore()
            ke = clamp(kk("err6", 0.45))
            if ke > 0.02:
                alert_tri(c, 880, 760, clamp(ke) * 1.2, a)
                self.say(c, "u_err", 800, 1090, 32, WARN, a=clamp(ke * 1.5) * a)
        else:
            kc = clamp(kk("close7", 0.45))
            ks_ = clamp(kk("stops7", 0.4))
            kdf = e_out(prog(t, T["differ7"] - 0.1, T["differ7"] + 0.5))
            inside = TICK + 5.0 * math.sin(t * 9.0) + 3.0 * math.sin(t * 15.0)
            ang = lerp(inside, TICK + 62.0, kdf)
            dial(c, gx, gy, gr, ang, a, glow=0.0)
            dial_tick(c, gx, gy, gr, TICK, GOLD, a)
            if kc > 0.02:
                dial_arc(c, gx, gy, gr * 0.92, TICK - 12.0 * clamp(kc), TICK + 12.0 * clamp(kc), mix(GL, RL, kdf), 0.85 * a, w=18)
                if kdf < 0.3:
                    check_mark(c, gx + 150, gy - 150, clamp(kc), 1.0, size=30, lw=12)
            if ks_ > 0.02:
                stop_sign(c, 810.0, 830.0, 1.1 * clamp(ks_), a * clamp(ks_ * 1.5), lit=kdf)
                if kdf > 0.4:
                    self.say(c, "u_stop", 810.0, 960.0, 34, WARN, a=clamp(kdf * 1.5) * a)
            ka = clamp(kk("amount7", 0.45))
            if ka > 0.02:
                dial_arc(c, gx, gy, gr * 1.22, TICK - 12.0, TICK + 12.0, GOLD, 0.95 * a * clamp(ka), w=7)
                self.say(c, "u_amount", gx, 1130, 32, GOLD, a=clamp(ka * 1.5) * a)
        self._end(c)

    def ui_gauge(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("exactc", s("break3") + 0.1, CYAN, 46), ("patc", T["patent6"] - 0.3, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["err6"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["err6"], 1.0)
        else:
            self.seq([("closec", s("fix3") + 0.1, CYAN, 44), ("stopc", T["differ7"] - 0.3, GOOD, 44)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: bread (break4: light things confuse the scale; fix4: the lamp and a worker)
    def draw_bread(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break4":
            ka = clamp(kk("art8", 0.45))
            if ka > 0.02:
                newspaper_icon(c, 220.0, 830.0, 1.0 * ka, a * clamp(ka * 1.5), ang=-6.0)
            kl = clamp(kk("light8", 0.4))
            kbr = clamp(kk("bread8", 0.45))
            kbg = clamp(kk("bread8", 0.45)) if t > T["bread8"] + 0.7 else 0.0
            kcf = e_out(prog(t, T["conf8"] - 0.1, T["conf8"] + 0.4))
            pan = clamp(kl)
            if pan > 0.02:
                scale_pan(c, 700.0, 1170.0, 0.95 * pan, a * clamp(pan * 1.5), press=0.12 * kbr)
                top = 1170.0 - (150.0 - 40.0 * 0.12 * kbr) * 0.95
                bdrop = e_in(prog(t, T["bread8"] - 0.1, T["bread8"] + 0.35))
                if kbr > 0.02:
                    bread_icon(c, 650.0, lerp(780.0, top, bdrop), 1.1 * clamp(kbr), a * clamp(kbr * 1.5))
                bg_ = e_in(prog(t, T["bread8"] + 0.7, T["bread8"] + 1.0))
                if t > T["bread8"] + 0.6:
                    bag_thin(c, 775.0, lerp(780.0, top, bg_), 0.9, a * clamp(bg_ * 1.5))
                jit = 3.0 * math.sin(t * 9.0) + 30.0 * kcf * math.sin(t * 14.0) + 20.0 * kcf * math.sin(t * 23.0 + 1.0)
                dial(c, 700.0, 790.0, 95.0 * pan, -88.0 + jit + 6.0 * kbr, a * clamp(pan * 1.5), glow=0.0)
                self.say(c, "u_light", 700.0, 938.0, 30, "#E2E8F0", a=clamp(kl * 1.5) * a)
            if kcf > 0.02:
                for i, (qx, qy) in enumerate(((580.0, 700.0), (820.0, 720.0), (700.0, 640.0))):
                    text(c, "?", qx, qy - 10 * math.sin(t * 4 + i), 78 * kcf, HILITE, "Poppins-Black", a=clamp(kcf * 1.5) * a,
                         stroke_color="#0B0B0B", stroke_w=9)
        else:
            self._bread_fix(c, t, a, kk)
        self._end(c)

    def _bread_fix(self, c, t, a, kk):
        T = self.T
        pulse = 0.5 + 0.5 * math.sin(t * 8.0)
        kw = clamp(kk("wait9", 0.45))
        kp = clamp(kk("person9", 0.4))
        kc = clamp(kk("check9", 0.4))
        lamp = kw * (0.55 + 0.45 * pulse) * (1.0 - 0.7 * kc)

        def scr(cc):
            if kw > 0.02:
                hourglass(cc, 88, 63, 1.2 * kw, a, t)
        kiosk_icon(c, KX, KY, KS, a, lamp=lamp, bag=1.0, screen=scr)
        if kw > 0.3:
            self.say(c, "u_wait", 330, 690, 34, GOLD, a=clamp(kw * 1.5) * a)
        if kp > 0.02:
            wx = lerp(1010.0, 800.0, e_out(prog(t, T["person9"] - 0.3, T["person9"] + 1.1)))
            moving = prog(t, T["person9"] - 0.3, T["person9"] + 1.1) < 0.98
            staff_icon(c, wx, 1170.0, 0.95, a * clamp(kp * 1.5), t, walk=1.0 if moving else 0.0)
        if kc > 0.02:
            check_mark(c, BAGX + 20, BAGY - 150, clamp(kc), 1.0, size=34, lw=14)

    def ui_bread(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("artc", s("break4") + 0.1, CYAN, 44), ("confc", T["bread8"] - 0.3, WARN, 42)], s("fix4") - 0.1)
            self.badge("alert", T["conf8"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["conf8"], 1.0)
        else:
            self.seq([("waitc", s("fix4") + 0.1, CYAN, 46), ("perc", T["person9"] - 0.3, GOOD, 44)], s("cta") - 0.1)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (the lunar lander is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        moon_ground(c, 1085.0, a)
        lander_icon(c, 540.0, 1075.0, 1.1 * clamp(k), a, t, flame=0.0, lamp=clamp(g))
        for i in range(3):
            u = prog(t, T["next10"] - 0.1 + 0.28 * i, T["next10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(540, 900, lerp(120, 440, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1160, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (a calendar page and a grid of small machines)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        mx = (lambda x: W - x) if self.rtl else (lambda x: x)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kj = clamp(kk("jul12"))
        if kj > 0.02:
            c.save()
            c.translate(mx(300.0), 830.0)
            c.scale(kj, kj)
            c.drawRRect(rr(-110, -120, 220, 240, 18), P("#0B1220", 0.5 * a))
            c.drawRRect(rr(-106, -116, 212, 232, 18), P("#F8FAFC", a))
            c.drawRRect(rr(-106, -116, 212, 60, 18), P("#EF4444", a))
            c.drawRect(R(-106, -82, 212, 26), P("#EF4444", a))
            self.say(c, "u_jul", 0, -70, 34, "#FFFFFF", a=a)
            text(c, "1986", 0, 52, 80, "#0B1220", "Poppins-Black", a=a)
            c.restore()
        kh = prog(t, T["hun12"] - 0.2, T["hun12"] + 2.2)
        for i in range(9):
            ki = clamp(e_back(prog(t, T["hun12"] - 0.1 + 0.16 * i, T["hun12"] + 0.35 + 0.16 * i)))
            if ki <= 0.02:
                continue
            col_, row_ = i % 3, i // 3
            cx = 520.0 + 170.0 * col_ + 22.0
            cx = mx(cx)
            kiosk_icon(c, cx - 22.0, 880.0 + 150.0 * row_, 0.2 * ki, a * clamp(ki * 1.5), bag=1.0)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a dial with a face)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kd = clamp(kk("scale14", 0.45))
        scale_pan(c, 540.0, 1180.0, 1.0 * kd, a * clamp(kd * 1.5), press=0.0)
        dial(c, 540.0, 880.0, 190.0 * kd, 0.0 + 1.5 * math.sin(t * 2.0), a * clamp(kd * 1.5), glow=0.0)
        kn = clamp(kk("never14", 0.4))
        eyes_look(c, 540.0, 790.0, 1.1 * kd, a, dx=0.0, dy=0.0)
        c.drawArc(R(500.0, 925.0, 80.0, 40.0), 20, 140, False, P("#0B1220", a * kd, stroke=7))
        if kn > 0.02:
            for dx, dy, ss_ in ((-300, -230, 1.0), (300, -250, 0.8), (-250, 40, 0.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * clamp(kn) * (0.8 + 0.2 * math.sin(t * 5 + dx)), 0.9)
        kb = clamp(kk("doubt14", 0.45))
        if kb > 0.02:
            ia = clamp(kb * 1.5) * a
            for cx_, cy_, r_ in ((730, 740, 12), (765, 700, 8)):
                c.drawCircle(cx_, cy_, r_ * clamp(kb), P("#E2E8F0", ia))
            cloud_blob(c, 850, 620, 1.0 * clamp(kb), "#E2E8F0", ia, t)
            text(c, "?", 850, 662, 90 * clamp(kb), "#475569", "Poppins-Black", a=ia)
            xmark(c, 850, 640, clamp(kb), a, size=70, lw=20)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["never14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 210), -10), (0.1, sfx.pop(211), -6), (T["mach1"], sfx.pop(212), -6), (T["see1"], sfx.pop(213), -6),
              (T["see1"] + 0.15, sfx.womp(), -12), (T["bag1"], sfx.pop(214), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 215), -6), (T["wrong2"], sfx.alarm(2, 900.0), -12), (T["bagging2"], sfx.pop(216), -6),
               (T["know2"], sfx.pop(217), -6), (T["know2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 218), -6), (T["weigh3"], sfx.pop(219), -6), (T["scan3"], sfx.beep(1700.0, 0.09), -8),
               (T["scan3"] + 0.9, sfx.thud(0.25), -12), (T["expect3"], sfx.pop(220), -6), (T["match3"], sfx.click(221), -6),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 222), -6), (T["fruit4"], sfx.pop(223), -6), (T["fruit4"] + 0.12, sfx.pop(224), -8),
               (T["bar4"], sfx.pop(225), -6), (T["bar4"] + 0.1, sfx.womp(), -10), (T["know4"], sfx.pop(226), -6), (T["know4"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 227), -6), (T["pick5"], sfx.pop(228), -6), (T["screen5"], sfx.click(229), -6),
               (T["scale5"], sfx.pop(230), -6), (T["scale5"] + 0.45, sfx.thud(0.25), -12), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 231), -6), (T["scale6"], sfx.pop(232), -6), (T["exact6"], sfx.buzz(0.4), -12),
               (T["patent6"], sfx.pop(233), -6), (T["err6"], sfx.womp(), -10), (T["err6"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 234), -6), (T["close7"], sfx.pop(235), -6), (T["stops7"], sfx.pop(236), -6),
               (T["differ7"], sfx.alarm(2, 700.0), -12), (T["amount7"], sfx.pop(237), -6), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 238), -6), (T["art8"], sfx.pop(239), -6), (T["light8"], sfx.pop(240), -6),
               (T["bread8"], sfx.thud(0.2), -14), (T["conf8"], sfx.buzz(0.5), -10), (T["conf8"] + 0.2, sfx.womp(), -10),
               (T["conf8"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 241), -6), (T["wait9"], sfx.pop(242), -6), (T["person9"], sfx.pop(243), -6),
               (T["check9"], sfx.pop(244), -6), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(245), 0), (T["follow"] - 0.15, sfx.pop(246), -4), (T["next10"], sfx.click(247), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 248), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 249), -6), (T["see11"], sfx.pop(250), -6), (T["checks11"], sfx.pop(251), -6),
               (T["weight11"], sfx.pop(252), -6), (T["exp11"], sfx.click(253), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 254), -6), (T["s1"], sfx.pop(298), -3), (T["s2"], sfx.pop(299), -3)]
        ev += [(T["cong2"], sfx.pop(255), -2), (T["cong2"], sfx.sparkle(1.4, 18, 256), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 257), -6), (T["scale14"], sfx.pop(258), -6), (T["never14"], sfx.sparkle(0.9, 8, 259), -6),
               (T["doubt14"], sfx.pop(260), -6), (T["doubt14"] + 0.15, sfx.ding(), -8)]
        return ev


NAME = "selfcheckout"
EPISODE = SelfCheckout
