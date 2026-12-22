"""Episode 176 - the shipping container (STYLE v4, look 3).  In the 1950s most ship cargo was still loaded by hand, which was slow and costly;
the cargo goes into one big box that a crane lifts whole; boxes of every size will not stack or fit the next ship, truck or train, so an
international standard fixed the sizes (8 ft wide, 8.5 ft high); a tall stack on a rocking ship could slide apart, so each corner has a hole
and a twistlock turns a quarter turn inside it; ships were built for loose cargo, so a tanker was refitted and in 1956 it carried 58 boxes;
"one page says" hand loading cost $5.86 a ton and boxes cut it to 16 cents (the researched entry in kit/series/LINEUP.md).  Made-up boxes,
ships and cranes: no person, company, port or ship name, no route.

Sets: dock (hook: a quay, sacks and workers carrying them up a plank onto a ship; break1: a slow clock, a coin, a "?"; fix1: a box and a
crane lifting it whole onto the ship; cta: a power-line tower teaser; closer: a ship with a neat stack of boxes), sizes (break2: boxes of
every size, a stack that falls over, a truck and a train they do not fit; fix2: one standard box with its width and height, then a neat
stack; reveal: the same box on a crane, a truck, a train and a ship), stack (break3: a tall stack on a rocking ship slides; fix3: the
stack stays, a corner fitting seen from above and a twistlock turning a quarter turn), ship (break4: a hold full of sacks and barrels, a
box that does not fit; fix4: a tanker with a platform of 58 boxes), stat (two bars: $5.86 and 16 cents a ton), tag (a boring box).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
BOXCOL = ["#C2410C", "#1D4ED8", "#15803D", "#CA8A04", "#7E22CE", "#0E7490"]
WY = 1085                                   # the waterline


# ---------------------------------------------------------------------------------------------- small pictures
def cbox(c, x, y, w, h, col="#C2410C", a=1.0, ang=0.0, corners=True):
    """A box with ribs and corner fittings seen from the side, (x, y) = the middle of its bottom edge; ang turns it about its own middle."""
    if a <= 0.01 or w < 4 or h < 4:
        return
    c.save()
    c.translate(x, y - h / 2.0)
    c.rotate(ang)
    c.translate(-w / 2.0, -h / 2.0)
    r_ = min(6.0, h * 0.1)
    c.drawRRect(rr(0, 0, w, h, r_), lin_paint(0, 0, 0, h, [mix(col, "#FFFFFF", 0.16), col], None, a))
    n = max(3, int(w / 18))
    for i in range(1, n):
        xx = w * i / n
        c.drawLine(xx, h * 0.1, xx, h * 0.9, P(mix(col, "#000000", 0.35), 0.55 * a, stroke=max(2.0, h * 0.03)))
    c.drawRRect(rr(0, 0, w, h, r_), P("#0B1220", 0.85 * a, stroke=max(2.5, h * 0.025)))
    if corners:
        cs = min(22.0, h * 0.17)
        for xx in (0, w - cs):
            for yy in (0, h - cs):
                c.drawRect(R(xx, yy, cs, cs), P("#475569", a))
                c.drawRect(R(xx, yy, cs, cs), P("#CBD5E1", 0.8 * a, stroke=max(1.5, cs * 0.08)))
    c.restore()


def cbox_end(c, x, y, w, h, col="#C2410C", a=1.0):
    """A box seen from its end (two doors with locking bars), (x, y) = the middle of its bottom edge."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x - w / 2.0, y - h)
    c.drawRRect(rr(0, 0, w, h, 8), lin_paint(0, 0, 0, h, [mix(col, "#FFFFFF", 0.14), col], None, a))
    for dx in (0.5 * w - 3, 0.5 * w + 3):
        c.drawLine(dx, h * 0.1, dx, h * 0.9, P("#0B1220", 0.7 * a, stroke=3))
    for fx in (0.22, 0.38, 0.62, 0.78):
        c.drawLine(w * fx, h * 0.1, w * fx, h * 0.9, P("#E2E8F0", 0.75 * a, stroke=5))
    c.drawRRect(rr(0, 0, w, h, 8), P("#0B1220", 0.85 * a, stroke=4))
    cs = 26
    for xx in (0, w - cs):
        for yy in (0, h - cs):
            c.drawRect(R(xx, yy, cs, cs), P("#475569", a))
            c.drawRect(R(xx, yy, cs, cs), P("#CBD5E1", 0.8 * a, stroke=2))
    c.restore()


def sack(c, x, y, s=1.0, a=1.0):
    """A sack, (x, y) = the middle of its bottom."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-28, -64, 56, 64), P("#D6A25B", a))
    c.drawOval(R(-28, -64, 56, 64), P("#78350F", 0.7 * a, stroke=3))
    c.drawRect(R(-11, -76, 22, 16), P("#A16207", a))
    c.drawLine(-12, -62, 12, -62, P("#78350F", a, stroke=4))
    c.drawLine(-10, -40, 10, -34, P("#78350F", 0.35 * a, stroke=2))
    c.restore()


def barrel(c, x, y, s=1.0, a=1.0):
    """A barrel, (x, y) = the middle of its bottom."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-26, -64, 52, 64, 14), P("#92400E", a))
    for yy in (-50, -32, -14):
        c.drawLine(-26, yy, 26, yy, P("#451A03", 0.8 * a, stroke=4))
    c.drawRRect(rr(-26, -64, 52, 64, 14), P("#0B1220", 0.7 * a, stroke=3))
    c.restore()


def worker(c, x, y, s=1.0, a=1.0, t=0.0, carry=True, walk=1.0, shirt="#38BDF8"):
    """A dock worker with a hard hat (a simple cartoon walking to the right), (x, y) = between the feet, about 150 tall at s = 1; carry puts
    a sack on the shoulder."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sw = math.sin(t * 9.0) * walk
    for sg in (-1, 1):
        fx = sg * 16 * sw
        c.drawLine(sg * 5, -52, fx, -6, P("#1E293B", a, stroke=12))
        c.drawRRect(rr(fx - 4, -9, 22, 9, 4), P("#0F172A", a))
    c.drawRRect(rr(-17, -112, 34, 66, 13), P(shirt, a))
    c.drawLine(8, -100, 20, -128 if carry else -72, P(shirt, a, stroke=10))
    c.drawCircle(0, -134, 18, P("#F2C9A0", a))
    c.drawArc(R(-20, -156, 40, 34), 180, 180, True, P("#FACC15", a))
    c.drawCircle(7, -135, 2.4, P("#0B1020", a))
    if carry:
        sack(c, -8, -118, 0.62, a)
    c.restore()


def water(c, y, t, a=1.0, x0=50, x1=1030, bottom=1200):
    c.drawRect(R(x0, y, x1 - x0, bottom - y), lin_paint(0, y, 0, bottom, ["#0E5A87", "#082F49"], None, 0.93 * a))
    for i in range(3):
        wave(c, x0, x1, y + 6 + 18 * i, 5 + 2 * i, 120 + 40 * i, ph=t * (1.2 + 0.4 * i) + i, col="#7DD3FC", a=0.5 * a, w=3)


def ship_hull(c, x, y, w=520, h=130, a=1.0, ang=0.0, cabin=True):
    """A cargo ship seen from the side, the bow to the left; (x, y) = the middle of the waterline (the ship turns about it by ang degrees);
    the deck is h above it.  The deck is open between the bow and the cabin on the right."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    hw = w / 2.0
    hull = [(-hw - 36, -h), (hw, -h), (hw - 34, 0), (-hw + 44, 0)]
    poly(c, hull, "#334155", a)
    poly(c, [(-hw - 36 + (h - 34) / h * 80, -34), (hw - 4, -34), (hw - 34, 0), (-hw + 44, 0)], "#991B1B", 0.95 * a)
    poly(c, hull, "#0B1220", 0.85 * a, stroke=4)
    c.drawRect(R(-hw - 36, -h - 8, w + 36, 10), P("#64748B", a))
    if cabin:
        c.drawRRect(rr(hw - 128, -h - 96, 112, 90, 8), P("#E2E8F0", a))
        for i in range(3):
            c.drawRRect(rr(hw - 114 + i * 34, -h - 78, 22, 22, 4), P("#0B1220", a))
        c.drawRRect(rr(hw - 96, -h - 138, 30, 46, 6), P("#EF4444", a))
    c.restore()


def dock_crane(c, x, ytop, ybase, a=1.0, boom=(-130, 600)):
    """A quay crane seen from the side: two legs with cross bracing, a boom at ytop reaching out to the right."""
    if a <= 0.01:
        return
    steel = P("#94A3B8", a, stroke=10)
    for dx in (-34, 34):
        c.drawLine(x + dx, ybase, x + dx, ytop, steel)
    n = 7
    for i in range(n):
        y0, y1 = lerp(ybase, ytop, i / n), lerp(ybase, ytop, (i + 1) / n)
        c.drawLine(x - 34, y0, x + 34, y1, P("#94A3B8", 0.8 * a, stroke=4))
        c.drawLine(x + 34, y0, x - 34, y1, P("#94A3B8", 0.8 * a, stroke=4))
    c.drawRRect(rr(x + boom[0], ytop - 12, boom[1] - boom[0], 24, 6), P("#CBD5E1", a))
    c.drawRRect(rr(x + boom[0], ytop - 12, boom[1] - boom[0], 24, 6), P("#0B1220", 0.8 * a, stroke=3))
    c.drawLine(x, ytop - 90, x + boom[0], ytop, P("#94A3B8", 0.8 * a, stroke=4))
    c.drawLine(x, ytop - 90, x + boom[1], ytop, P("#94A3B8", 0.8 * a, stroke=4))
    c.drawLine(x, ytop, x, ytop - 90, P("#94A3B8", a, stroke=8))


def clock_icon(c, x, y, r, a=1.0, t=0.0):
    """A wall clock whose hands crawl."""
    if a <= 0.01 or r <= 2:
        return
    c.drawCircle(x, y, r, P("#F1F5F9", 0.96 * a))
    c.drawCircle(x, y, r, P("#0B1220", 0.9 * a, stroke=5))
    for i in range(12):
        ang = math.radians(i * 30)
        c.drawLine(x + (r - 12) * math.cos(ang), y + (r - 12) * math.sin(ang), x + (r - 4) * math.cos(ang), y + (r - 4) * math.sin(ang),
                   P("#0B1220", 0.8 * a, stroke=3))
    for ln, sp, w_ in ((r * 0.72, 0.5, 5), (r * 0.5, 0.05, 7)):
        ang = math.radians(-90 + 360 * (t * sp * 0.2) % 360)
        c.drawLine(x, y, x + ln * math.cos(ang), y + ln * math.sin(ang), P("#0B1220", a, stroke=w_))
    c.drawCircle(x, y, 6, P("#EF4444", a))


def coin(c, x, y, r, a=1.0):
    if a <= 0.01 or r <= 2:
        return
    c.drawCircle(x, y, r, P("#FBBF24", a))
    c.drawCircle(x, y, r, P("#92400E", 0.9 * a, stroke=5))
    c.drawCircle(x, y, r * 0.74, P("#FDE68A", 0.9 * a, stroke=3))
    text(c, "$", x, y + r * 0.34, r * 1.0, "#92400E", "Poppins-Black", a=a)


def tile(c, x, y, w, h, a=1.0, hi=0.0):
    c.drawRRect(rr(x, y, w, h, 20), P("#0B1220", 0.78 * a))
    c.drawRRect(rr(x, y, w, h, 20), P(mix("#94A3B8", GOLD, clamp(hi)), (0.7 + 0.3 * hi) * a, stroke=3 + 3 * hi))


# ---------------------------------------------------------------------------------------------- the episode
class Container(Room5, Mix, EpisodeV2):
    BUILD_NO = 176
    LOOK = 3
    FIRST_SET = "dock"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "SHIPPING CONTAINER", "ar_sa": "حاوية الشحن"}
    EMPH = {"en": ["HAND", "SLOW", "COSTLY", "SAME", "BOX", "CRANE", "WHOLE", "STACK", "STANDARD", "WIDE", "HIGH", "TALL", "ROCKING", "SLIDE",
                   "HOLE", "TWISTLOCK", "QUARTER", "LOCKING", "LOOSE", "TANKER", "FOLLOW", "LINE", "TRUCK", "TRAIN", "SHIP", "FIVE", "SIXTEEN",
                   "BORING", "CONGRATS", "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["بالإيد", "بطيء", "غالي", "بنفس", "صندوق", "الرافعة", "كامل", "تنرصّ", "معيار", "عرضه",
                                                    "وارتفاعه", "عالية", "تهتز", "تنزلق", "فتحة", "قفل", "ربع", "فيثبّت", "للأكياس", "ناقلة",
                                                    "تابعنا", "خط", "الشاحنة", "القطار", "خمسة", "ستة", "ممل", "مبروك", "بنفسك"]]}
    KEYS = {"ar_sa": {
        ("hook", "FIFTIES"): "الخمسينات", ("hook", "LOADED"): "يحمل", ("hook", "HAND"): "بالإيد",
        ("break1", "SLOW"): "بطيء", ("break1", "COSTLY"): "غالي", ("break1", "WHY"): "ليش", ("break1", "SAME"): "بنفس",
        ("fix1", "BOX"): "صندوق", ("fix1", "CRANE"): "الرافعة", ("fix1", "WHOLE"): "كامل",
        ("break2", "EVERY"): "المختلفة", ("break2", "STACK"): "تنرص", ("break2", "TRUCK"): "الشاحنة", ("break2", "TRAIN"): "القطار",
        ("fix2", "STANDARD"): "معيار", ("fix2", "WIDE"): "عرضه", ("fix2", "HIGH"): "ارتفاع",
        ("break3", "TALL"): "عالية", ("break3", "ROCKING"): "تهتز", ("break3", "SLIDE"): "تنزلق",
        ("fix3", "CORNER"): "ركن", ("fix3", "HOLE"): "فتحة", ("fix3", "TWISTLOCK"): "قفل", ("fix3", "QUARTER"): "ربع", ("fix3", "LOCKING"): "فيثبت",
        ("break4", "SHIPS"): "السفن", ("break4", "BUILT"): "مبنية", ("break4", "LOOSE"): "اكياس", ("break4", "BOXES"): "صناديق",
        ("fix4", "TANKER"): "ناقلة", ("fix4", "NINETEEN"): "تسعمي", ("fix4", "CARRIED"): "حملت", ("fix4", "FIFTYEIGHT"): "ثماني",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "LINE"): "خط",
        ("reveal", "SAME"): "بنفس", ("reveal", "CRANE"): "رافعة", ("reveal", "TRUCK"): "شاحنة", ("reveal", "TRAIN"): "قطار",
        ("reveal", "SHIP"): "سفينة", ("reveal", "HANDLE"): "تتعامل",
        ("stat", "PAGE"): "صفحة", ("stat", "FIVE"): "خمسة", ("stat", "BOXES"): "صناديق", ("stat", "SIXTEEN"): "ستة",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BORING"): "ممل", ("tag", "WHY"): "سبب", ("tag", "WORKS"): "نجاحه"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a power line"),
                   "stat": [("$5.86", "BY HAND, PER TON"), ("16¢", "IN BOXES, PER TON")],
                   "L": {"name": "SHIPPING CONTAINER", "hookc": "CARGO WAS LOADED BY HAND", "slowc": "SLOW AND COSTLY",
                         "whyc": "WHY ARE ALL THE BOXES THE SAME SIZE?", "boxc": "ONE BIG BOX", "cranec": "A CRANE LIFTS IT WHOLE",
                         "mixc": "BOXES OF EVERY SIZE", "nostackc": "THEY WILL NOT STACK OR FIT", "stdc": "AN INTERNATIONAL STANDARD",
                         "sizec": "8 FT WIDE, 8.5 FT HIGH", "tallc": "A TALL STACK ON A ROCKING SHIP", "slidec": "IT COULD SLIDE APART",
                         "cornerc": "EACH CORNER HAS A HOLE", "twistc": "A TWISTLOCK TURNS A QUARTER", "lockc": "THE BOXES LOCK TOGETHER",
                         "looc": "SHIPS WERE BUILT FOR LOOSE CARGO", "nofitc": "NOT FOR STACKS OF BOXES", "tankc": "A TANKER WAS REFITTED",
                         "carc": "IN 1956 IT CARRIED 58 BOXES", "rv1": "ONE SIZE FITS EVERY CARRIER", "tag1": "A BORING BOX",
                         "tag2": "THAT IS WHY IT WORKS",
                         "u_year": "1950s", "u_slow": "SLOW", "u_cost": "COSTLY", "u_std": "STANDARD", "u_w": "8 FT", "u_h": "8.5 FT",
                         "u_hole": "HOLE", "u_twist": "TWISTLOCK", "u_quarter": "QUARTER TURN", "u_locked": "LOCKED", "u_loose": "LOOSE CARGO",
                         "u_next": "NEXT", "u_crane": "CRANE", "u_truck": "TRUCK", "u_train": "TRAIN", "u_ship": "SHIP", "u_hand": "BY HAND",
                         "u_boxes": "IN BOXES", "u_year56": "1956"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: خط كهرباء"),
                      "stat": [("$5.86", "بالإيد للطن"), ("16¢", "بالصناديق للطن")],
                      "L": {"name": "حاوية الشحن", "hookc": "البضائع تتحمّل بالإيد", "slowc": "بطيء وغالي",
                            "whyc": "ليش كل الحاويات بنفس الحجم؟", "boxc": "صندوق كبير واحد", "cranec": "رافعة ترفعه كامل",
                            "mixc": "صناديق بأحجام مختلفة", "nostackc": "ما تنرصّ وما تناسب", "stdc": "معيار دولي",
                            "sizec": "العرض 8 أقدام والارتفاع 8.5", "tallc": "كومة عالية على سفينة تهتز", "slidec": "ممكن تنزلق",
                            "cornerc": "كل ركن فيه فتحة", "twistc": "قفل يدور ربع لفة", "lockc": "الصناديق تثبت ببعض",
                            "looc": "السفن مبنية للأكياس والبراميل", "nofitc": "مو لصناديق ضخمة", "tankc": "عدّلوا ناقلة نفط",
                            "carc": "سنة 1956 حملت 58 صندوق", "rv1": "مقاس واحد يناسب كل وسيلة", "tag1": "صندوق ممل",
                            "tag2": "وهذا سبب نجاحه",
                            "u_year": "الخمسينات", "u_slow": "بطيء", "u_cost": "غالي", "u_std": "معيار", "u_w": "8 أقدام", "u_h": "8.5 أقدام",
                            "u_hole": "فتحة", "u_twist": "قفل الدوران", "u_quarter": "ربع لفة", "u_locked": "مقفل", "u_loose": "بضاعة سايبة",
                            "u_next": "الجاي", "u_crane": "رافعة", "u_truck": "شاحنة", "u_train": "قطار", "u_ship": "سفينة", "u_hand": "بالإيد",
                            "u_boxes": "بالصناديق", "u_year56": "1956"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "fif0": ("hook", "FIFTIES", 0.9), "load0": ("hook", "LOADED", 0.5), "hand0": ("hook", "HAND", 0.75),
            "slow1": ("break1", "SLOW", 0.15), "cost1": ("break1", "COSTLY", 0.3), "why1": ("break1", "WHY", 0.6), "same1": ("break1", "SAME", 0.85),
            "box1": ("fix1", "BOX", 0.3), "crane1": ("fix1", "CRANE", 0.55), "whole1": ("fix1", "WHOLE", 0.7),
            "every2": ("break2", "EVERY", 0.3), "stack2": ("break2", "STACK", 0.55), "truck2": ("break2", "TRUCK", 0.82),
            "train2": ("break2", "TRAIN", 0.95),
            "std3": ("fix2", "STANDARD", 0.2), "wide3": ("fix2", "WIDE", 0.55), "high3": ("fix2", "HIGH", 0.9),
            "tall4": ("break3", "TALL", 0.25), "rock4": ("break3", "ROCKING", 0.6), "slide4": ("break3", "SLIDE", 0.9),
            "corner5": ("fix3", "CORNER", 0.1), "hole5": ("fix3", "HOLE", 0.3), "twist5": ("fix3", "TWISTLOCK", 0.45),
            "quarter5": ("fix3", "QUARTER", 0.65), "lock5": ("fix3", "LOCKING", 0.85),
            "ships6": ("break4", "SHIPS", 0.15), "built6": ("break4", "BUILT", 0.35), "loose6": ("break4", "LOOSE", 0.55),
            "boxes6": ("break4", "BOXES", 0.9),
            "tanker7": ("fix4", "TANKER", 0.15), "nine7": ("fix4", "NINETEEN", 0.4), "carried7": ("fix4", "CARRIED", 0.65),
            "fifty7": ("fix4", "FIFTYEIGHT", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "line10": ("cta", "LINE", 0.92),
            "same9": ("reveal", "SAME", 0.15), "crane9": ("reveal", "CRANE", 0.35), "truck9": ("reveal", "TRUCK", 0.5),
            "train9": ("reveal", "TRAIN", 0.65), "ship9": ("reveal", "SHIP", 0.8), "handle9": ("reveal", "HANDLE", 0.92),
            "page12": ("stat", "PAGE", 0.1), "five12": ("stat", "FIVE", 0.35), "boxes12": ("stat", "BOXES", 0.6),
            "sixteen12": ("stat", "SIXTEEN", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "boring14": ("tag", "BORING", 0.35), "why14": ("tag", "WHY", 0.65), "works14": ("tag", "WORKS", 0.9)}
        self.anchors(spec)
        chain(T, ["load0", "hand0"], 0.4)
        chain(T, ["slow1", "cost1", "why1", "same1"], 0.4)
        chain(T, ["box1", "crane1", "whole1"], 0.5)
        chain(T, ["every2", "stack2", "truck2", "train2"], 0.5)
        chain(T, ["std3", "wide3", "high3"], 0.6)
        chain(T, ["tall4", "rock4", "slide4"], 0.5)
        chain(T, ["corner5", "hole5", "twist5", "quarter5", "lock5"], 0.45)
        chain(T, ["ships6", "built6", "loose6", "boxes6"], 0.4)
        chain(T, ["tanker7", "nine7", "carried7", "fifty7"], 0.5)
        chain(T, ["same9", "crane9", "truck9", "train9", "ship9", "handle9"], 0.4)
        chain(T, ["page12", "five12", "boxes12", "sixteen12"], 0.5)
        chain(T, ["boring14", "why14", "works14"], 0.5)
        T["lift1"] = T["box1"] + 0.7
        T["land1"] = min(max(T["whole1"], T["lift1"] + 1.7), s("break2") - 0.55)
        T["fix1end"] = min(T["land1"] + 1.3, s("break2") - 0.5)
        T["fix2end"] = min(T["high3"] + 1.8, s("break3") - 0.5)
        T["fix3end"] = min(T["lock5"] + 1.4, s("break4") - 0.5)
        T["fix4end"] = min(T["fifty7"] + 1.5, s("cta") - 0.5)
        T["s1"] = max(T["five12"], s("stat") + 0.9)
        T["s2"] = max(T["sixteen12"], T["s1"] + 1.8)
        for lab, ph, d in (("break2", "sizes", 1), ("break3", "stack", -1), ("break4", "ship", 1), ("cta", "dock", -1), ("reveal", "sizes", 1),
                           ("stat", "stat", -1), ("closer", "dock", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["why1"], T["fix1end"]), (T["truck2"], T["fix2end"]), (T["slide4"], T["fix3end"]), (T["boxes6"], T["fix4end"])]
        self.shakes = [(T["why1"] - 0.1, 0.25, 3), (T["land1"] - 0.05, 0.35, 7), (T["fix1end"], 0.3, 4), (T["stack2"] + 0.5, 0.4, 7),
                       (T["fix2end"], 0.3, 4), (T["slide4"] - 0.05, 0.4, 7), (T["lock5"], 0.3, 5), (T["boxes6"] - 0.05, 0.3, 5),
                       (T["fix4end"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: dock
    def _dock(self, c, t, ph, k, a):
        T, s = self.T, self.tl.s
        bob = 3.0 * math.sin(t * 1.3)
        c.drawRect(R(50, 1040, 430, 160), lin_paint(0, 1040, 0, 1200, ["#64748B", "#334155"], None, a))
        c.drawRect(R(50, 1036, 430, 8), P("#CBD5E1", 0.9 * a))
        sh_y = WY + bob
        ship_hull(c, 800, sh_y, w=470, a=a)
        crew = 1.0 if ph != "fix1" else 1.0 - prog(t, T["box1"] - 0.2, T["box1"] + 0.5)
        for i, (sx, sy, rows) in enumerate(((100, 1040, 4), (200, 1040, 3))):               # the pile of sacks on the quay
            for r_ in range(rows):
                for q_ in range(rows - r_):
                    sack(c, sx + q_ * 52 + r_ * 26 - (rows - 1) * 26 / 2.0, sy - r_ * 46, 0.9, a)
        barrel(c, 380, 1040, 1.0, a)
        barrel(c, 322, 1040, 1.0, a)
        for sx in (640, 700, 760):                                                          # sacks already on the deck
            sack(c, sx, sh_y - 130, 0.9, a)
        if crew > 0.01:
            path = [(270, 1040), (470, 1040), (575, sh_y - 128), (690, sh_y - 128)]
            for i in range(3):
                u = (t * 0.17 + i / 3.0) % 1.0
                wx, wy = along(path, u)
                env = min(prog(u, 0.0, 0.05), 1 - prog(u, 0.95, 1.0))
                if env > 0.01:
                    worker(c, wx, wy, 1.0 * k, clamp(env * 1.5) * a * crew, t + i, carry=True, walk=1.0)
        c.drawLine(470, 1040, 575, sh_y - 128, P("#0B0B0B", 0.5 * a, stroke=14))
        c.drawLine(470, 1040, 575, sh_y - 128, P("#B7794A", a, stroke=9))
        water(c, WY, t, a)
        if ph == "hook":
            ky = e_back(prog(t, T["fif0"] - 0.1, T["fif0"] + 0.4))
            self.say(c, "u_year", 800, 700, (62 if self.rtl else 76) * clamp(ky), GOLD, a=clamp(ky * 1.5))
        elif ph == "break1":
            kc = e_back(prog(t, T["slow1"] - 0.1, T["slow1"] + 0.4))
            clock_icon(c, 190, 720, 66 * clamp(kc), clamp(kc * 1.5), t)
            self.say(c, "u_slow", 190, 826, 34, "#E2E8F0", a=clamp(kc * 1.5))
            kd = e_back(prog(t, T["cost1"] - 0.1, T["cost1"] + 0.4))
            coin(c, 400, 720, 62 * clamp(kd), clamp(kd * 1.5))
            self.say(c, "u_cost", 400, 826, 34, "#E2E8F0", a=clamp(kd * 1.5))
            self.q(c, t, T["why1"], 800, 700, 150)
        elif ph == "fix1":
            kb = e_back(prog(t, T["box1"] - 0.1, T["box1"] + 0.4))
            kr = e_back(prog(t, T["box1"] - 0.3, T["box1"] + 0.3))
            dock_crane(c, 470, 640, 1040, clamp(kr * 1.5))
            lift = e_io(prog(t, T["lift1"], T["lift1"] + 0.6))
            move = e_io(prog(t, T["lift1"] + 0.5, T["land1"] - 0.4))
            drop_ = e_in(prog(t, T["land1"] - 0.5, T["land1"]))
            bx = lerp(330, 790, move)
            by = lerp(lerp(1040, 700, lift), sh_y - 130, drop_)
            if kr > 0.05:
                c.drawRRect(rr(bx - 30, 628, 60, 26, 6), P("#475569", clamp(kr * 1.5)))
                c.drawLine(bx, 654, bx, by - 110 * clamp(kb), P("#E2E8F0", 0.9 * clamp(kr * 1.5), stroke=4))
            cbox(c, bx, by, 240 * clamp(kb), 110 * clamp(kb), BOXCOL[0], clamp(kb * 1.5))
            if t > T["land1"]:
                kk = e_back(prog(t, T["land1"], T["land1"] + 0.4))
                check_mark(c, bx, 740, clamp(kk), 1.0, size=34, lw=13)

    def draw_dock(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "fix1", "closer", "cta"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("hook", "closer", "cta")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "closer":
            bob = 3.0 * math.sin(t * 1.3)
            ship_hull(c, 520, WY + bob, w=640, a=a)
            for r_ in range(3):
                for q_ in range(4):
                    kk = e_back(prog(t, s("closer") + 0.05 * (q_ + 4 * r_), s("closer") + 0.05 * (q_ + 4 * r_) + 0.4))
                    cbox(c, 250 + q_ * 118, WY + bob - 130 - r_ * 52, 112, 50, BOXCOL[(q_ + r_) % 6], clamp(kk * 1.5) * a)
            water(c, WY, t, a)
            for dx, dy, ss_, ph_ in ((-420, -330, 1.0, 0.0), (400, -350, 0.8, 1.7), (-380, 40, 0.7, 3.1), (420, 20, 0.9, 2.2)):
                star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        elif ph == "cta":                                                                      # a power line is next
            g = prog(t, T["line10"] - 0.1, T["line10"] + 0.35)
            pylon_icon(c, 540, 1150, 1.15 * k, a)
            for i in range(3):
                u = prog(t, T["line10"] - 0.1 + 0.28 * i, T["line10"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 900, lerp(120, 440, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
            self.say(c, "u_next", 540, 1110, 44, GOLD, a=clamp(g * 1.5))
        else:
            self._dock(c, t, ph, k, a)
        self._end(c)

    def ui_dock(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("slowc", s("break1") + 0.1, ORG, 46), ("whyc", T["why1"] - 0.2, WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["why1"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["why1"] + 0.1, 1.0)
        elif ph == "fix1":
            self.seq([("boxc", s("fix1") + 0.1, CYAN, 46), ("cranec", T["crane1"] - 0.3, GOOD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: sizes (break2, fix2, reveal)
    def draw_sizes(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2", "reveal"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("break2", "reveal")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "break2":
            yf = 1130
            c.drawRect(R(50, yf, 980, 70), P("#334155", 0.9 * a))
            c.drawRect(R(50, yf - 3, 980, 6), P("#CBD5E1", 0.8 * a))
            sizes = ((210, 80), (90, 170), (150, 110), (120, 120))
            xrow = (130, 280, 410, 560)
            xst = (300, 330, 290)
            yst = (yf, yf - 80, yf - 250)
            mv = e_io(prog(t, T["stack2"] - 0.1, T["stack2"] + 0.4))
            fall = e_in(prog(t, T["stack2"] + 0.35, T["stack2"] + 1.1))
            for i, (bw, bh) in enumerate(sizes):
                kk = e_back(prog(t, T["every2"] - 0.1 + 0.16 * i, T["every2"] + 0.3 + 0.16 * i))
                bx, by, ang = xrow[i], yf, 0.0
                if i < 3:
                    bx, by = lerp(xrow[i], xst[i], mv), lerp(yf, yst[i], mv)
                    ang = (0.0, 4.0, -9.0)[i] * mv
                    if i == 1:
                        bx -= 50 * fall
                        by += (yf - yst[1]) * fall
                        ang += 22 * fall
                    elif i == 2:
                        bx += 95 * fall
                        by += (yf - yst[2]) * fall
                        ang += -38 * fall
                cbox(c, bx, by, bw * clamp(kk), bh * clamp(kk), BOXCOL[i % 6], clamp(kk * 1.5) * a, ang=ang)
            kx = e_back(prog(t, T["stack2"] + 0.5, T["stack2"] + 0.85))
            xmark(c, 330, 800, clamp(kx), 1.0, size=44, lw=14)
            for kind, cx0, cy0, t0 in (("truck", 780, 1130, T["truck2"]), ("train", 760, 905, T["train2"])):
                kc = e_back(prog(t, t0 - 0.1, t0 + 0.4))
                if kc <= 0.01:
                    continue
                ac = clamp(kc * 1.5) * a
                if kind == "truck":
                    c.drawRRect(rr(cx0 - 170, cy0 - 56, 230, 22, 6), P("#64748B", ac))
                    c.drawRRect(rr(cx0 + 66, cy0 - 100, 96, 66, 12), P("#475569", ac))
                    c.drawRRect(rr(cx0 + 112, cy0 - 90, 40, 30, 6), P("#7DD3FC", 0.8 * ac))
                    for wx in (cx0 - 110, cx0 - 20, cx0 + 110):
                        c.drawCircle(wx, cy0 - 30, 24, P("#0B1220", ac))
                        c.drawCircle(wx, cy0 - 30, 11, P("#94A3B8", ac))
                    cbox(c, cx0 - 55, cy0 - 56, 300, 90, BOXCOL[3], ac)
                    ym = cy0 - 56 - 90 - 30
                else:
                    c.drawRRect(rr(cx0 - 190, cy0 - 56, 380, 22, 6), P("#64748B", ac))
                    for wx in (cx0 - 130, cx0 - 90, cx0 + 90, cx0 + 130):
                        c.drawCircle(wx, cy0 - 26, 17, P("#0B1220", ac))
                        c.drawCircle(wx, cy0 - 26, 8, P("#94A3B8", ac))
                    c.drawLine(cx0 - 230, cy0 - 8, cx0 + 260, cy0 - 8, P("#94A3B8", 0.8 * ac, stroke=5))
                    cbox(c, cx0 + 90, cy0 - 56, 280, 100, BOXCOL[2], ac)
                    ym = cy0 - 56 - 100 - 30
                xmark(c, cx0 + 20, ym, clamp(e_back(prog(t, t0 + 0.2, t0 + 0.5))), 1.0, size=36, lw=12)
        elif ph == "fix2":
            c.drawRect(R(50, 1100, 980, 100), P("#334155", 0.9))
            c.drawRect(R(50, 1097, 980, 6), P("#CBD5E1", 0.8))
            kb = e_back(prog(t, T["std3"] - 0.1, T["std3"] + 0.4))
            ww, hh = 230 * clamp(kb), 245 * clamp(kb)
            cbox_end(c, 330, 1010, ww, hh, BOXCOL[0], clamp(kb * 1.5))
            self.say(c, "u_std", 330, 1060, 40 * clamp(kb), GOLD, a=clamp(kb * 1.5))
            kw = prog(t, T["wide3"] - 0.1, T["wide3"] + 0.4)
            if kw > 0.01:
                arrow(c, 330, 1090, 330 - 115 * kw, 1090, "#E2E8F0", clamp(kw * 1.5), w=7, head=20)
                arrow(c, 330, 1090, 330 + 115 * kw, 1090, "#E2E8F0", clamp(kw * 1.5), w=7, head=20)
                self.say(c, "u_w", 330, 1160, 38, "#E2E8F0", a=clamp(kw * 1.5))
            kh = prog(t, T["high3"] - 0.1, T["high3"] + 0.4)
            if kh > 0.01:
                arrow(c, 500, 890, 500, 890 - 122 * kh, "#E2E8F0", clamp(kh * 1.5), w=7, head=20)
                arrow(c, 500, 890, 500, 890 + 122 * kh, "#E2E8F0", clamp(kh * 1.5), w=7, head=20)
                self.say(c, "u_h", 600, 892, 38, "#E2E8F0", a=clamp(kh * 1.5))
            for r_ in range(3):
                for q_ in range(2):
                    kk = e_back(prog(t, T["high3"] + 0.3 + 0.12 * (q_ + 2 * r_), T["high3"] + 0.7 + 0.12 * (q_ + 2 * r_)))
                    cbox(c, 770 + q_ * 134, 1090 - r_ * 62, 130, 60, BOXCOL[(q_ + r_) % 6], clamp(kk * 1.5))
        else:                                                                                  # reveal: the same box on every carrier
            xs = (545, 65) if self.rtl else (65, 545)
            tiles = ((xs[0], 580, "crane", T["crane9"]), (xs[1], 580, "truck", T["truck9"]), (xs[0], 890, "train", T["train9"]),
                     (xs[1], 890, "ship", T["ship9"]))
            hh_all = prog(t, T["handle9"] - 0.1, T["handle9"] + 0.3)
            for i, (tx, ty, kind, t0) in enumerate(tiles):
                kt = e_back(prog(t, s("reveal") + 0.05 + 0.08 * i, s("reveal") + 0.45 + 0.08 * i))
                ta = clamp(kt * 1.5)
                hi = prog(t, t0 - 0.1, t0 + 0.25) * (1 - prog(t, t0 + 0.7, t0 + 1.0)) + 0.8 * hh_all
                tile(c, tx, ty, 470, 290, ta, clamp(hi))
                c.save()
                c.translate(tx, ty)
                c.clipRRect(rr(0, 0, 470, 290, 20), doAntiAlias=True)
                if kind == "crane":
                    c.drawRRect(rr(0, 40, 470, 16, 4), P("#94A3B8", ta))
                    c.drawRRect(rr(205, 30, 60, 32, 6), P("#475569", ta))
                    c.drawLine(235, 62, 235, 160, P("#E2E8F0", 0.9 * ta, stroke=4))
                    container_icon(c, 235, 258, 0.6, ta)
                elif kind == "truck":
                    c.drawLine(0, 262, 470, 262, P("#94A3B8", 0.7 * ta, stroke=5))
                    c.drawRRect(rr(60, 196, 240, 20, 6), P("#64748B", ta))
                    c.drawRRect(rr(306, 150, 100, 66, 12), P("#475569", ta))
                    c.drawRRect(rr(360, 160, 38, 28, 6), P("#7DD3FC", 0.8 * ta))
                    for wx in (110, 210, 360):
                        c.drawCircle(wx, 232, 24, P("#0B1220", ta))
                        c.drawCircle(wx, 232, 11, P("#94A3B8", ta))
                    container_icon(c, 180, 196, 0.66, ta)
                elif kind == "train":
                    c.drawLine(0, 264, 470, 264, P("#94A3B8", 0.8 * ta, stroke=5))
                    c.drawRRect(rr(40, 202, 390, 20, 6), P("#64748B", ta))
                    for wx in (110, 150, 330, 370):
                        c.drawCircle(wx, 244, 17, P("#0B1220", ta))
                        c.drawCircle(wx, 244, 8, P("#94A3B8", ta))
                    container_icon(c, 235, 202, 0.66, ta)
                else:
                    c.drawRect(R(0, 224, 470, 70), P("#0E5A87", 0.9 * ta))
                    poly(c, [(40, 190), (430, 190), (396, 244), (80, 244)], "#334155", ta)
                    poly(c, [(60, 226), (414, 226), (396, 244), (80, 244)], "#991B1B", 0.95 * ta)
                    container_icon(c, 235, 190, 0.66, ta)
                    wave(c, 0, 470, 246, 4, 90, ph=t * 1.4, col="#7DD3FC", a=0.5 * ta, w=3)
                c.restore()
                self.say(c, "u_" + kind, tx + 235, ty + 36, 30, "#E2E8F0", a=ta)
                if hh_all > 0.01:
                    check_mark(c, tx + 430, ty + 36, clamp(e_back(hh_all)), 1.0, size=16, lw=8)
        self._end(c)

    def ui_sizes(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("mixc", s("break2") + 0.1, CYAN, 46), ("nostackc", T["stack2"] - 0.3, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["stack2"] + 0.5, s("fix2") - 0.2, x=950, y=520)
            self.red(T["stack2"] + 0.5, 1.0)
        elif ph == "fix2":
            self.seq([("stdc", s("fix2") + 0.1, CYAN, 46), ("sizec", T["wide3"] - 0.3, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46)], s("stat") - 0.1)

    # ------------------------------------------------------------------ set: stack (a tall stack on a rocking ship; the twistlock)
    def _stack_ship(self, c, t, ox, oy, sc, nrows, slide, rock, a=1.0):
        bob = rock * 6.5 * math.sin(t * 1.9)
        c.save()
        c.translate(ox, oy)
        c.scale(sc, sc)
        c.translate(0, 0)
        ship_hull(c, 0, 0, w=640, a=a, ang=bob)
        c.save()
        c.rotate(bob)
        for r_ in range(nrows):
            kk = e_back(prog(t, self._tstack + 0.12 * r_, self._tstack + 0.12 * r_ + 0.35))
            sl = slide if r_ >= 2 else 0.0
            for q_ in range(3):
                cbox(c, -190 + q_ * 130 - 110 * sl * (r_ - 1), -130 - r_ * 54 + 6 * sl * (r_ - 1), 124, 52 * clamp(kk), BOXCOL[(q_ + r_) % 6],
                     clamp(kk * 1.5) * a, ang=-(16 if r_ == 3 else 9) * sl)
        c.restore()
        c.restore()

    def draw_stack(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "break3":
            self._tstack = T["tall4"] - 0.2
            rock = prog(t, T["rock4"] - 0.2, T["rock4"] + 0.5)
            slide = e_in(prog(t, T["slide4"] - 0.1, T["slide4"] + 0.8))
            self._stack_ship(c, t, 540, WY, 1.0, 4, slide, rock, a)
            water(c, WY + 4, t, a)
            kx = e_back(prog(t, T["slide4"] + 0.5, T["slide4"] + 0.85))
            xmark(c, 800, 720, clamp(kx), 1.0, size=44, lw=14)
        else:
            self._tstack = -10.0
            self._stack_ship(c, t, 300, WY, 0.62, 4, 0.0, 1.0, a)
            water(c, WY + 4, t, a)
            kc = e_back(prog(t, T["corner5"] - 0.1, T["corner5"] + 0.4))
            ccx, ccy = 760, 880
            if kc > 0.01:
                arrow(c, 340, 880, 566, 880, GOLD, 0.8 * clamp(kc), w=5, head=18)
                c.drawRRect(rr(ccx - 190, ccy - 190, 380, 380, 30), P("#0B1220", 0.9 * clamp(kc * 1.5)))
                c.drawRRect(rr(ccx - 190, ccy - 190, 380, 380, 30), P("#CBD5E1", 0.8 * clamp(kc * 1.5), stroke=4))
                c.drawRRect(rr(ccx - 130, ccy - 130, 260, 260, 22), lin_paint(ccx - 130, ccy - 130, ccx + 130, ccy + 130, ["#94A3B8", "#475569"], None, clamp(kc * 1.5)))
                c.drawRRect(rr(ccx - 130, ccy - 130, 260, 260, 22), P("#0F172A", 0.8 * clamp(kc * 1.5), stroke=4))
                kh = prog(t, T["hole5"] - 0.1, T["hole5"] + 0.3)
                c.drawOval(R(ccx - 84, ccy - 32, 168, 64), P("#05070F", clamp(kc * 1.5)))
                c.drawOval(R(ccx - 84, ccy - 32, 168, 64), P(mix("#64748B", GOLD, kh), clamp(kc * 1.5), stroke=4 + 3 * kh))
                self.say(c, "u_hole", ccx, ccy - 150, 34 * clamp(kh), GOLD, a=clamp(kh * 1.5))
                ki = e_out(prog(t, T["twist5"] - 0.1, T["twist5"] + 0.5))
                turn = e_io(prog(t, T["quarter5"] - 0.1, T["quarter5"] + 0.6))
                if ki > 0.01:
                    c.save()
                    c.translate(ccx, ccy)
                    c.rotate(90 * turn)
                    c.drawOval(R(-70, -22, 140, 44), P("#FBBF24", clamp(ki * 1.5)))
                    c.drawOval(R(-70, -22, 140, 44), P("#78350F", 0.9 * clamp(ki * 1.5), stroke=4))
                    c.drawCircle(0, 0, 15, P("#FDE68A", clamp(ki * 1.5)))
                    c.restore()
                    self.say(c, "u_twist", ccx, ccy + 170, 32, "#E2E8F0", a=clamp(ki * 1.5))
                if 0.0 < turn < 1.0 or turn >= 1.0:
                    c.drawArc(R(ccx - 108, ccy - 108, 216, 216), -20, 90 * clamp(turn), False, P(GOLD, 0.9 * clamp(turn * 3), stroke=7))
                kl = e_back(prog(t, T["lock5"] - 0.1, T["lock5"] + 0.4))
                if kl > 0.01:
                    check_mark(c, ccx + 130, ccy - 150, clamp(kl), 1.0, size=26, lw=11)
        self._end(c)

    def ui_stack(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("tallc", s("break3") + 0.1, CYAN, 42), ("slidec", T["slide4"] - 0.3, WARN, 48)], s("fix3") - 0.1)
            self.badge("alert", T["slide4"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["slide4"], 1.0)
        else:
            self.seq([("cornerc", s("fix3") + 0.1, CYAN, 46), ("twistc", T["twist5"] - 0.3, GOLD, 44), ("lockc", T["lock5"] - 0.2, GOOD, 46)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: ship (a hold full of sacks; the refitted tanker with 58 boxes)
    def draw_ship(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        bob = 3.0 * math.sin(t * 1.3)
        if ph == "break4":
            ship_hull(c, 540, WY + bob, w=700, h=150, a=a)
            c.drawRRect(rr(300, WY + bob - 150, 330, 100, 8), P("#05070F", 0.92 * a))
            rng = random.Random(4)
            for i in range(9):
                bx = 330 + (i % 5) * 58 + rng.uniform(-6, 6)
                by = WY + bob - 52 - (i // 5) * 40
                if i % 3 == 1:
                    barrel(c, bx, by, 0.7, a)
                else:
                    sack(c, bx, by, 0.66, a)
            water(c, WY, t, a)
            kl = prog(t, T["loose6"] - 0.1, T["loose6"] + 0.35)
            self.say(c, "u_loose", 465, 1060, 36, GOLD, a=clamp(kl * 1.5))
            kb = e_back(prog(t, T["boxes6"] - 0.15, T["boxes6"] + 0.35))
            if kb > 0.01:
                container_icon(c, 540, 770 + 20 * (1 - clamp(kb)), 1.0, clamp(kb * 1.5))
                xmark(c, 540, 700, clamp(kb), 1.0, size=50, lw=16)
        else:
            ship_hull(c, 540, WY + bob, w=780, h=120, a=a)
            kt = e_back(prog(t, T["tanker7"] - 0.1, T["tanker7"] + 0.4))
            for i in range(6):                                                                 # the tanker's pipes along the deck
                c.drawRRect(rr(190 + i * 100, WY + bob - 148, 46, 22, 6), P("#64748B", clamp(kt * 1.5) * a))
            c.drawLine(180, WY + bob - 152, 760, WY + bob - 152, P("#94A3B8", 0.9 * clamp(kt * 1.5) * a, stroke=7))
            n_all = 58
            u = prog(t, T["carried7"] - 0.1, T["fifty7"] + 0.8)
            cnt = int(round(n_all * e_io(u)))
            for i in range(cnt):
                r_, q_ = i // 15, i % 15
                bx = 215 + q_ * 38
                cbox(c, bx, WY + bob - 154 - r_ * 26, 36, 24, BOXCOL[(q_ + r_) % 6], a, corners=False)
            water(c, WY, t, a)
            if kt > 0.01:
                self.say(c, "u_year56", 200, 720, 70 * clamp(prog(t, T["nine7"] - 0.1, T["nine7"] + 0.35)), GOLD,
                         a=clamp(prog(t, T["nine7"] - 0.1, T["nine7"] + 0.35) * 1.5))
            if cnt > 0:
                text(c, str(cnt), 850, 745, 100, "#F8FAFC", "Poppins-Black", a=clamp(prog(t, T["carried7"] - 0.1, T["carried7"] + 0.3) * 1.5),
                     stroke_color="#0B0B0B", stroke_w=10)
        self._end(c)

    def ui_ship(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("looc", s("break4") + 0.1, CYAN, 42), ("nofitc", T["boxes6"] - 0.4, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["boxes6"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["boxes6"], 1.0)
        else:
            self.seq([("tankc", s("fix4") + 0.1, CYAN, 46), ("carc", T["carried7"] - 0.3, GOOD, 44)], s("cta") - 0.1)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (two bars: dollars a ton by hand and in boxes)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        mx = (lambda x: W - x) if self.rtl else (lambda x: x)
        xa, xb, yb = mx(300), mx(780), 1110
        c.drawLine(mx(120), yb, mx(960), yb, P("#CBD5E1", 0.7 * a, stroke=6))
        h1 = 330 * e_out(prog(t, T["s1"], T["s1"] + 0.9))
        h2 = max(10.0, 330 * 0.0273) * e_out(prog(t, T["s2"], T["s2"] + 0.5))
        if h1 > 1:
            c.drawRRect(rr(xa - 80, yb - h1, 160, h1, 10), lin_paint(0, yb - h1, 0, yb, ["#FDBA74", "#C2410C"], None, a))
            c.drawRRect(rr(xa - 80, yb - h1, 160, h1, 10), P("#0B1220", 0.8 * a, stroke=4))
            sack(c, xa, yb - h1 - 6, 1.1 * clamp(h1 / 60), a)
        if h2 > 1:
            c.drawRRect(rr(xb - 80, yb - h2, 160, h2, 4), lin_paint(0, yb - h2, 0, yb, ["#7DD3FC", "#0E7490"], None, a))
            c.drawRRect(rr(xb - 80, yb - h2, 160, h2, 4), P("#0B1220", 0.8 * a, stroke=3))
            container_icon(c, xb, yb - h2 - 4, 0.42 * clamp(h2 / 10), a)
        self.say(c, "u_hand", xa, yb + 52, 36, "#E2E8F0", a=clamp(prog(t, T["s1"], T["s1"] + 0.4) * 1.5))
        self.say(c, "u_boxes", xb, yb + 52, 36, "#E2E8F0", a=clamp(prog(t, T["s2"], T["s2"] + 0.4) * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a boring box)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        yy = 1060
        c.drawRect(R(50, yy, 980, 140), P("#334155", 0.9 * a))
        c.drawRect(R(50, yy - 3, 980, 6), P("#CBD5E1", 0.8 * a))
        container_icon(c, 540, yy, 1.9 * k, a)
        kb = prog(t, T["boring14"] - 0.1, T["boring14"] + 0.4)
        happy = prog(t, T["works14"] - 0.1, T["works14"] + 0.3)
        face(c, 540, yy - 150, 1.5 * k, a, blink_t=t, mood="smile" if happy > 0.5 else "calm")
        for i, (zx, zy, zs) in enumerate(((780, 760, 56), (830, 705, 74), (890, 640, 92))):
            text(c, "Z", zx, zy - 8 * math.sin(t * 2 + i), zs, "#93C5FD", "Poppins-Black",
                 a=clamp(kb * 1.4) * (1 - happy) * (0.6 + 0.4 * math.sin(t * 3 + i)), stroke_color="#0B0B0B", stroke_w=7)
        if happy > 0.01:
            check_mark(c, 540, 700, clamp(e_back(happy)), 1.0, size=60, lw=22)
            for dx, dy, ss_ in ((-300, -40, 1.0), (300, -20, 0.8), (-240, 120, 0.7), (250, 150, 0.9)):
                star4(c, 540 + dx, 760 + dy, ss_ * clamp(happy) * (0.8 + 0.2 * math.sin(t * 5 + dx)), 0.9)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["why14"] - 0.3, CYAN, 42)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["load0"], sfx.pop(5), -6), (T["hand0"], sfx.thud(0.3, 6), -8),
              (T["fif0"], sfx.pop(7), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["slow1"], sfx.tick(), -4), (T["slow1"] + 0.5, sfx.tick(), -6),
               (T["cost1"], sfx.pop(25), -6), (T["why1"], sfx.pop(26), -6), (T["why1"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["box1"], sfx.pop(31), -6), (T["lift1"], sfx.whirr(1.4, 120.0, 220.0, 32), -12),
               (T["land1"], sfx.thud(0.5, 33), -2), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["every2"], sfx.pop(41), -6), (T["stack2"], sfx.pop(42), -6),
               (T["stack2"] + 0.6, sfx.thud(0.6, 43), -2), (T["stack2"] + 0.7, sfx.womp(), -10), (T["truck2"], sfx.pop(44), -6),
               (T["train2"], sfx.pop(45), -6)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 46), -6), (T["std3"], sfx.pop(47), -6), (T["wide3"], sfx.click(48), -6),
               (T["high3"], sfx.click(49), -6), (T["high3"] + 0.4, sfx.pop(50), -6), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["tall4"], sfx.pop(55), -6), (T["rock4"], sfx.creak(1.6, 56), -12),
               (T["slide4"], sfx.whoosh(0.5, True, 57), -8), (T["slide4"] + 0.5, sfx.thud(0.5, 58), -2), (T["slide4"] + 0.6, sfx.womp(), -10)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 59), -6), (T["corner5"], sfx.pop(60), -6), (T["hole5"], sfx.pop(61), -6),
               (T["twist5"], sfx.click(62), -6), (T["quarter5"], sfx.lock_click(63), -2), (T["lock5"], sfx.pop(64), -6),
               (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 65), -6), (T["ships6"], sfx.pop(66), -6), (T["loose6"], sfx.pop(67), -6),
               (T["boxes6"], sfx.womp(), -10), (T["boxes6"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 68), -6), (T["tanker7"], sfx.pop(69), -6), (T["nine7"], sfx.pop(70), -6),
               (T["carried7"], sfx.riser(1.8, 71), -14), (T["fifty7"] + 0.8, sfx.thud(0.4, 72), -4), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["line10"], sfx.buzz(0.4), -8),
               (T["line10"] + 0.1, sfx.sparkle(0.8, 8, 94), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6)]
        ev += [(T[nm], sfx.pop(96 + i), -6) for i, nm in enumerate(("same9", "crane9", "truck9", "train9", "ship9"))]
        ev += [(T["handle9"], sfx.sparkle(0.9, 8, 102), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(103), -2), (T["cong2"], sfx.sparkle(1.4, 18, 104), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 105), -6), (T["boring14"], sfx.pop(106), -6), (T["works14"], sfx.sparkle(0.9, 8, 107), -6),
               (T["works14"] + 0.1, sfx.ding(), -8)]
        return ev


NAME = "container"
EPISODE = Container
