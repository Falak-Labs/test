"""Episode 189 - the dolly zoom (STYLE v4, look 3).  In this hallway the man never grows while the walls behind him run away: the camera
rolls toward him on a little cart (a dolly), but moving closer makes him bigger, so at the same time the lens zooms out and the zoom cancels the
move; moving closer grows near things a lot and far things only a little, and the zoom shrinks everything evenly, so the far walls shrink away;
roll back and zoom in and the background swells up behind him.  It needs three things together: the direction, the speed and the lens.
Made-up pictures only: no film, no director, no brand.

The hallway is drawn with real perspective: a plane at depth z behind the man shows at scale f / (d + z), where d is the camera's distance to
the man and f the lens (both 1 at the start).  A dolly zoom keeps f = d, so the man (z = 0) stays the same size and the back wall does not.

Sets: front (hook: the dolly zoom itself; reveal: the camera on its cart and the zoom ring; closer: the hallway breathing), dolly (break1:
how to make a room feel dizzy; fix1: a camera on a cart rolls in), grow (break2: rolling in makes him bigger; fix2: zoom out cancels it),
secret (break3: why does the room move?; fix3: near grows a lot, far a little, the zoom shrinks both evenly), reverse (break4/fix4: roll back
and zoom in, the background swells), teaser (cta: green circles in the desert), stat (three things; one feeling), tag (the hallway to the
fridge at midnight).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from b9util import *  # noqa: F401,F403
from doorcloser import walker
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
HCX, HCY = 540.0, 840.0          # the hallway's vanishing middle on screen
HW, HH = 250.0, 300.0            # half width / half height of the hallway at scale 1
BACK = 3.0                       # depth of the back wall behind the man


def hall(c, d=1.0, f=1.0, a=1.0, man=True, door_col="#FDE68A", t=0.0, man_s=1.0, fridge=0.0):
    """The hallway seen down its length with a man standing in it; d = camera distance to the man, f = lens (zoom)."""
    if a <= 0.01:
        return

    def sc(z):
        return f / max(d + z, 0.06)

    zs = [-0.9, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, BACK]
    rects = []
    for z in zs:
        s_ = sc(z)
        rects.append((HCX - HW * s_, HCY - HH * s_, HCX + HW * s_, HCY + HH * s_))
    for i in range(len(rects) - 1):
        o, n = rects[i], rects[i + 1]
        shade_k = i / (len(rects) - 1.0)
        for side, col in (("l", "#3B4A7A"), ("r", "#2E3B66"), ("t", "#1E2848"), ("b", "#5A4636")):
            if side == "l":
                pts = [(o[0], o[1]), (n[0], n[1]), (n[0], n[3]), (o[0], o[3])]
            elif side == "r":
                pts = [(o[2], o[1]), (n[2], n[1]), (n[2], n[3]), (o[2], o[3])]
            elif side == "t":
                pts = [(o[0], o[1]), (o[2], o[1]), (n[2], n[1]), (n[0], n[1])]
            else:
                pts = [(o[0], o[3]), (o[2], o[3]), (n[2], n[3]), (n[0], n[3])]
            cc = mix(col, "#0B1020", 0.45 * shade_k)
            if side in ("l", "r") and i % 2 == 1:
                cc = mix(cc, "#FFFFFF", 0.06)
            pth = skia.Path()
            pth.moveTo(*pts[0])
            for p_ in pts[1:]:
                pth.lineTo(*p_)
            pth.close()
            c.drawPath(pth, P(cc, a))
        c.drawRect(R(n[0], n[1], n[2] - n[0], n[3] - n[1]), P("#94A3B8", 0.35 * a, stroke=3))
    for z0, side, col in ((0.3, -1, "#F472B6"), (1.3, 1, "#34D399"), (2.2, -1, "#60A5FA"), (0.8, 1, "#FBBF24")):
        z1 = z0 + 0.35
        s0, s1 = sc(z0), sc(z1)
        x0, x1 = HCX + side * HW * s0, HCX + side * HW * s1
        pth = skia.Path()
        pth.moveTo(x0, HCY - 0.55 * HH * s0)
        pth.lineTo(x1, HCY - 0.55 * HH * s1)
        pth.lineTo(x1, HCY + 0.05 * HH * s1)
        pth.lineTo(x0, HCY + 0.05 * HH * s0)
        pth.close()
        c.drawPath(pth, P(col, 0.85 * a))
        c.drawPath(pth, P("#F8FAFC", 0.8 * a, stroke=max(2.0, 6 * s0)))
    b = rects[-1]
    c.drawRect(R(b[0], b[1], b[2] - b[0], b[3] - b[1]), lin_paint(0, b[1], 0, b[3], [door_col, shade(door_col, -0.35)], None, a))
    add_glow(c, HCX, HCY, (b[2] - b[0]) * 0.8, door_col, 0.35 * a)
    s_ = sc(BACK)
    dw, dh = 110 * s_, 220 * s_
    c.drawRect(R(HCX - dw, HCY + HH * s_ - 2 * dh, 2 * dw, 2 * dh), P("#3B2A1E", 0.95 * a))
    c.drawRect(R(HCX - dw, HCY + HH * s_ - 2 * dh, 2 * dw, 2 * dh), P("#F8FAFC", 0.8 * a, stroke=max(2.0, 8 * s_)))
    if fridge > 0.01:
        fw, fh = 70 * s_, 170 * s_
        fx, fy = HCX, HCY + HH * s_
        c.drawRRect(rr(fx - fw, fy - 2 * fh, 2 * fw, 2 * fh, 10 * s_), P("#E2E8F0", a * fridge))
        c.drawRRect(rr(fx - fw, fy - 2 * fh, 2 * fw, 2 * fh, 10 * s_), P(INK9, 0.8 * a * fridge, stroke=3))
        c.drawLine(fx - fw, fy - 1.2 * fh, fx + fw, fy - 1.2 * fh, P(INK9, 0.8 * a * fridge, stroke=3))
    if man:
        m = sc(0.0) * man_s
        walker(c, HCX, HCY + HH * m, 1.25 * m, a, t=t, walk=0.0, shirt="#F472B6")


def cam_cart(c, x, y, s=1.0, a=1.0, zoom=0.0, t=0.0, roll=0.0):
    """A film camera on a little cart with rails under it, seen from the side; (x, y) = the rail line; it faces right;
    zoom -1..1 slides the lens barrel (out = longer)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRect(R(-200, -6, 400, 10), P("#94A3B8", a))
    for i in range(8):
        c.drawRect(R(-190 + 52 * i, 4, 22, 14), P("#475569", a))
    c.drawRRect(rr(-110, -70, 220, 50, 12), lin_paint(0, -70, 0, -20, ["#64748B", "#334155"], None, a))
    for wx in (-70, 70):
        c.drawCircle(wx, -18, 18, P("#0B0F1A", a))
        c.drawCircle(wx, -18, 8, P("#94A3B8", a))
        an = roll + (0 if wx < 0 else 1.0)
        c.drawLine(wx, -18, wx + 14 * math.cos(an), -18 + 14 * math.sin(an), P("#CBD5E1", a, stroke=3))
    c.drawLine(0, -70, 0, -130, P("#94A3B8", a, stroke=10))
    c.drawRRect(rr(-80, -220, 150, 100, 14), lin_paint(0, -220, 0, -120, ["#1F2937", "#0B0F1A"], None, a))
    c.drawRRect(rr(-80, -220, 150, 100, 14), P(INK9, 0.8 * a, stroke=4))
    for i, rx in enumerate((-40, 20)):
        c.drawCircle(rx, -238, 26, P("#334155", a))
        c.drawCircle(rx, -238, 26, P("#94A3B8", a, stroke=4))
    ln = 70 + 50 * clamp(zoom + 0.5, 0.0, 1.5)
    c.drawRRect(rr(70, -196, ln, 52, 10), P("#475569", a))
    c.drawRRect(rr(70, -196, ln, 52, 10), P(INK9, 0.8 * a, stroke=3))
    c.drawRect(R(70 + ln - 12, -204, 16, 68), P(GOLD, a))
    c.restore()


def man_icon(c, x, y, h, a=1.0, col="#F472B6"):
    walker(c, x, y, h / 290.0, a, shirt=col)


def pivot_field(c, x, y, r, a=1.0, t=0.0):
    """One green circle in the sand with its turning pipe."""
    c.drawCircle(x, y, r, P("#22C55E", 0.9 * a))
    c.drawCircle(x, y, r, P("#14532D", 0.8 * a, stroke=4))
    an = t * 0.8
    c.drawLine(x, y, x + r * math.cos(an), y + r * math.sin(an), P("#E2E8F0", a, stroke=6))
    for i in range(1, 5):
        u = i / 5.0
        c.drawCircle(x + r * u * math.cos(an), y + r * u * math.sin(an), 6, P("#94A3B8", a))
    c.drawCircle(x, y, 8, P("#F8FAFC", a))


class DollyZoom(Room5, Mix, EpisodeV2):
    BUILD_NO = 189
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "DOLLY ZOOM", "ar_sa": "الدولي زوم"}
    EMPH = {"en": ["HALLWAY", "MAN", "NEVER", "WALLS", "CAMERA", "DIZZY", "ROLLS", "CART", "DOLLY", "CLOSER", "BIGGER", "LOST", "LENS",
                   "ZOOMS", "CANCELS", "SAME", "ROOM", "SECRET", "NEAR", "FAR", "EVENLY", "WORLD", "BACKGROUND", "SWELLS", "FOLLOW",
                   "GREEN", "DESERT", "STAYS", "STRETCHES", "THREE", "CONGRATS", "YOURSELF", "FRIDGE", "MIDNIGHT"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["هالممر", "الرجال", "يكبر", "والجدران", "تهرب", "الكاميرا", "يدوّخ", "عربية", "دولي",
                                                    "العدسة", "الزوم", "الحجم", "فالسر", "القريب", "والبعيد", "الدنيا", "الخلفية",
                                                    "تابعنا", "الخضرا", "ثابت", "تمتد", "ومبروك", "بنفسك", "للثلاجة", "يطول"]]}
    KEYS = {"ar_sa": {
        ("hook", "HALLWAY"): "هالممر", ("hook", "MAN"): "الرجال", ("hook", "NEVER"): "يكبر", ("hook", "WALLS"): "والجدران", ("hook", "RUN"): "تهرب",
        ("break1", "CAMERA"): "الغرفه", ("break1", "ROOM"): "الكاميرا", ("break1", "DIZZY"): "يدوخ",
        ("fix1", "ROLLS"): "تقرب", ("fix1", "CART"): "عربيه", ("fix1", "DOLLY"): "دولي",
        ("break2", "CLOSER"): "تقرب", ("break2", "BIGGER"): "يكبر", ("break2", "LOST"): "تروح",
        ("fix2", "LENS"): "العدسه", ("fix2", "ZOOMS"): "الزوم", ("fix2", "CANCELS"): "والرجال", ("fix2", "SAME"): "الحجم",
        ("break3", "WHY"): "ليش", ("break3", "ROOM"): "الغرفه", ("break3", "MOVE"): "تتحرك",
        ("fix3", "SECRET"): "فالسر", ("fix3", "NEAR"): "القريب", ("fix3", "FAR"): "والبعيد", ("fix3", "EVENLY"): "يصغر", ("fix3", "AWAY"): "وتهرب",
        ("break4", "WORLD"): "الدنيا", ("break4", "INSTEAD"): "عليه",
        ("fix4", "BACK"): "فنرجع", ("fix4", "ZOOM"): "الزوم", ("fix4", "BACKGROUND"): "الخلفيه", ("fix4", "SWELLS"): "تكبر",
        ("fix4", "REALLY"): "وراه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "GREEN"): "الخضرا", ("cta", "DESERT"): "صحرا",
        ("reveal", "DOLLY"): "الدولي", ("reveal", "CAMERA"): "الكاميرا", ("reveal", "ZOOMS"): "والزوم", ("reveal", "STAYS"): "ثابت",
        ("reveal", "STRETCHES"): "تمتد",
        ("stat", "THREE"): "يحتاج", ("stat", "DIRECTION"): "الاتجاه", ("stat", "SPEED"): "والسرعه", ("stat", "LENS"): "والعدسه",
        ("stat", "DIZZY"): "بالدوخه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "HALLWAY"): "الممر", ("tag", "FRIDGE"): "للثلاجه", ("tag", "STRETCHES"): "بالليل", ("tag", "MIDNIGHT"): "يطول"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: green circles in the Saudi desert"),
                   "stat": [("3 THINGS", "WORK TOGETHER"), ("1 FEELING", "DIZZY")],
                   "L": {"name": "DOLLY ZOOM", "hookc": "HE NEVER GROWS. THE WALLS RUN.", "dizzyc": "HOW DOES A ROOM FEEL DIZZY?",
                         "dollyc": "A CAMERA ON A CART: A DOLLY", "biggerc": "CLOSER = HE GETS BIGGER", "zoomc": "ZOOM OUT AT THE SAME TIME",
                         "samec": "HE STAYS THE SAME SIZE", "whyc": "THEN WHY DOES THE ROOM MOVE?", "nearc": "NEAR GROWS A LOT, FAR A LITTLE",
                         "evenc": "THE ZOOM SHRINKS BOTH EVENLY", "closec": "WHAT IF THE WORLD CLOSES IN?", "backc": "ROLL BACK, ZOOM IN",
                         "swellc": "THE BACKGROUND SWELLS", "rv1": "CAMERA ONE WAY, ZOOM THE OTHER", "rv2": "THE PERSON STAYS, THE WORLD STRETCHES",
                         "tag1": "THE HALLWAY TO THE FRIDGE", "tag2": "STRETCHES AT MIDNIGHT",
                         "u_dolly": "DOLLY", "u_zoomout": "ZOOM OUT", "u_zoomin": "ZOOM IN", "u_near": "NEAR", "u_far": "FAR", "u_x25": "x2.5",
                         "u_x12": "x1.2", "u_same": "SAME", "u_smaller": "SMALLER", "u_bigger": "BIGGER", "u_in": "ROLL IN", "u_back": "ROLL BACK",
                         "u_dir": "DIRECTION", "u_speed": "SPEED", "u_lens": "LENS", "u_cam": "CAMERA", "u_walls": "WALLS"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الدواير الخضرا في الصحرا"),
                      "stat": [("3 أشياء", "مع بعض"), ("إحساس", "الدوخة")],
                      "L": {"name": "الدولي زوم", "hookc": "ما يكبر، والجدران تهرب", "dizzyc": "كيف المشهد يدوّخ؟",
                            "dollyc": "كاميرا على عربية: دولي", "biggerc": "لما تقرب، يكبر", "zoomc": "تبعّد الزوم بنفس الوقت",
                            "samec": "يبقى بنفس الحجم", "whyc": "ليش الغرفة تتحرك؟", "nearc": "القريب يكبر مرة، والبعيد شوي",
                            "evenc": "الزوم يصغّر الكل بنفس القدر", "closec": "لو الدنيا تقرب عليه؟", "backc": "رجّع العربية وقرّب الزوم",
                            "swellc": "الخلفية تكبر وراه", "rv1": "الكاميرا لجهة والزوم لجهة", "rv2": "الشخص ثابت والدنيا تمتد",
                            "tag1": "الممر للثلاجة", "tag2": "يطول بالليل",
                            "u_dolly": "دولي", "u_zoomout": "بعّد الزوم", "u_zoomin": "قرّب الزوم", "u_near": "قريب", "u_far": "بعيد",
                            "u_x25": "x2.5", "u_x12": "x1.2", "u_same": "نفسه", "u_smaller": "أصغر", "u_bigger": "أكبر",
                            "u_in": "تقرب", "u_back": "ترجع", "u_dir": "الاتجاه", "u_speed": "السرعة", "u_lens": "العدسة",
                            "u_cam": "الكاميرا", "u_walls": "الجدران"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "hall1": ("hook", "HALLWAY", 0.1), "man1": ("hook", "MAN", 0.3), "never1": ("hook", "NEVER", 0.4), "walls1": ("hook", "WALLS", 0.7),
            "run1": ("hook", "RUN", 0.9),
            "camera2": ("break1", "CAMERA", 0.4), "room2": ("break1", "ROOM", 0.7), "dizzy2": ("break1", "DIZZY", 0.95),
            "rolls3": ("fix1", "ROLLS", 0.3), "cart3": ("fix1", "CART", 0.7), "dolly3": ("fix1", "DOLLY", 0.95),
            "closer4": ("break2", "CLOSER", 0.25), "bigger4": ("break2", "BIGGER", 0.55), "lost4": ("break2", "LOST", 0.95),
            "lens5": ("fix2", "LENS", 0.3), "zooms5": ("fix2", "ZOOMS", 0.4), "cancels5": ("fix2", "CANCELS", 0.65), "same5": ("fix2", "SAME", 0.9),
            "why6": ("break3", "WHY", 0.3), "room6": ("break3", "ROOM", 0.6), "move6": ("break3", "MOVE", 0.85),
            "secret7": ("fix3", "SECRET", 0.1), "near7": ("fix3", "NEAR", 0.3), "far7": ("fix3", "FAR", 0.5), "even7": ("fix3", "EVENLY", 0.75),
            "away7": ("fix3", "AWAY", 0.95),
            "world8": ("break4", "WORLD", 0.55), "instead8": ("break4", "INSTEAD", 0.95),
            "back9": ("fix4", "BACK", 0.2), "zoom9": ("fix4", "ZOOM", 0.3), "bg9": ("fix4", "BACKGROUND", 0.55), "swells9": ("fix4", "SWELLS", 0.7),
            "really9": ("fix4", "REALLY", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "green10": ("cta", "GREEN", 0.6), "next10": ("cta", "DESERT", 0.95),
            "dolly11": ("reveal", "DOLLY", 0.05), "camera11": ("reveal", "CAMERA", 0.25), "zooms11": ("reveal", "ZOOMS", 0.5),
            "stays11": ("reveal", "STAYS", 0.75), "stretch11": ("reveal", "STRETCHES", 0.95),
            "three12": ("stat", "THREE", 0.1), "dir12": ("stat", "DIRECTION", 0.3), "speed12": ("stat", "SPEED", 0.4), "lens12": ("stat", "LENS", 0.5),
            "dizzy12": ("stat", "DIZZY", 0.95),
            "cong13": ("closer", "CONGRATS", 0.16),
            "hall14": ("tag", "HALLWAY", 0.4), "fridge14": ("tag", "FRIDGE", 0.6), "stretch14": ("tag", "STRETCHES", 0.8), "mid14": ("tag", "MIDNIGHT", 0.95)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["hall1", "man1", "never1", "walls1", "run1"], 0.3)
        chain(T, ["camera2", "room2", "dizzy2"], 0.4)
        chain(T, ["rolls3", "cart3", "dolly3"], 0.4)
        chain(T, ["closer4", "bigger4", "lost4"], 0.5)
        chain(T, ["lens5", "zooms5", "cancels5", "same5"], 0.3)
        chain(T, ["why6", "room6", "move6"], 0.4)
        chain(T, ["secret7", "near7", "far7", "even7", "away7"], 0.6)
        chain(T, ["world8", "instead8"], 0.5)
        chain(T, ["back9", "zoom9", "bg9", "swells9", "really9"], 0.3)
        chain(T, ["dolly11", "camera11", "zooms11", "stays11", "stretch11"], 0.4)
        chain(T, ["three12", "dir12", "speed12", "lens12", "dizzy12"], 0.4)
        chain(T, ["hall14", "fridge14", "stretch14", "mid14"], 0.3)
        T["f1end"] = min(T["dolly3"] + 1.4, s("break2") - 0.5)
        T["f2end"] = min(T["same5"] + 1.4, s("break3") - 0.5)
        T["f3end"] = min(T["away7"] + 1.2, s("break4") - 0.5)
        T["f4end"] = min(T["really9"] + 1.2, s("cta") - 0.5)
        T["s1"] = max(T["three12"], s("stat") + 0.9)
        T["s2"] = max(T["dizzy12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "dolly", 1), ("break2", "grow", -1), ("break3", "secret", 1), ("break4", "reverse", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["dizzy2"], T["f1end"]), (T["lost4"], T["f2end"]), (T["move6"], T["f3end"]), (T["instead8"], T["f4end"])]
        self.shakes = [(T["walls1"], 0.3, 3), (T["dizzy2"], 0.3, 4), (T["f1end"], 0.3, 4), (T["lost4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["move6"], 0.3, 4), (T["f3end"], 0.3, 4), (T["instead8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ small pieces
    def _kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def _lab(self, c, key, x, y, size, col, k, a, tx=None, ty=None, ax=None, ay=None):
        if k <= 0.02:
            return
        self.say(c, key, x, y, size, col, a=clamp(k * 1.5) * a)
        if tx is not None:
            arrow(c, ax if ax is not None else x, ay if ay is not None else y + 14, tx, ty, col, 0.9 * a * clamp(k), w=6, head=16)

    def _pill(self, c, key, x, y, col, k, a, w=260):
        if k <= 0.02:
            return
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-w / 2, -40, w, 80, 40), P(col, a))
        c.drawRRect(rr(-w / 2, -40, w, 80, 40), P("#0B1220", 0.85 * a, stroke=4))
        self.say(c, key, 0, 14, 38, "#0B1220", a=a)
        c.restore()

    def _scene(self, c, t, ph, allowed):
        ph = self._begin(c, t, ph, allowed)
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        return ph

    @staticmethod
    def _dz(u, d1=0.35):
        """Camera distance and lens for a dolly zoom at progress u (0..1) from d = 1 to d = d1."""
        d = lerp(1.0, d1, u)
        return d, d

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        s = self.tl.s
        ph = self._scene(c, t, self.phase(t), ("hook", "reveal", "closer"))
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        T = self.T
        if ph == "hook":
            u = e_io(prog(t, s("hook") + 0.1, T["run1"] + 0.6))
            d, f = self._dz(u, 0.3)
            hall(c, d, f, a, t=t)
            kw = clamp(self._kk(t, "walls1", 0.45))
            if kw > 0.02:
                for sg in (-1, 1):
                    arrow(c, HCX + sg * 150, 700, HCX + sg * 60, 760, GOLD, 0.9 * a * kw, w=7, head=20)
        elif ph == "reveal":
            u = 0.5 + 0.5 * math.sin((t - s("reveal")) * 1.6)
            d, f = self._dz(u, 0.4)
            hall(c, d, f, a, t=t)
            t0 = min(T["camera11"], s("reveal") + 0.2)
            kc_ = clamp(e_back(prog(t, t0 - 0.1, t0 + 0.5)))
            c.drawRRect(rr(80, 960, 420, 220, 26), P("#0F172A", 0.85 * a * kc_))
            c.drawRRect(rr(80, 960, 420, 220, 26), P(CYAN, 0.9 * a * kc_, stroke=4))
            cam_cart(c, 250 + 60 * (1 - u), 1140, 0.6 * kc_, a * clamp(kc_ * 1.5), zoom=1.0 - u, roll=t * 3)
            kz = clamp(self._kk(t, "zooms11", 0.45))
            if kz > 0.02:
                self._lab(c, "u_zoomout", 290, 1010, 30, GOLD, kz, a)
        else:
            u = 0.5 + 0.5 * math.sin((t - s("closer")) * 1.4)
            d, f = self._dz(u, 0.45)
            hall(c, d, f, a, t=t)
            for dx, dy, ss_, ph_ in ((-400, -240, 1.0, 0.0), (390, -260, 0.8, 1.7), (-390, 140, 0.7, 3.1), (400, 160, 0.9, 2.2)):
                star4(c, 540 + dx, 850 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 44)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 42), ("rv2", T["stays11"] - 0.3, GOLD, 38)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: dolly (break1: make a room feel dizzy; fix1: a camera on a cart)
    def draw_dolly(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break1", "fix1"))
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            c.save()
            ang = 6.0 * math.sin((t - s("break1")) * 3.0) * clamp(kk("room2", 0.6))
            c.translate(HCX, HCY)
            c.rotate(ang)
            c.translate(-HCX, -HCY)
            hall(c, 1.0, 1.0, a, t=t)
            c.restore()
            kq = clamp(kk("dizzy2", 0.45))
            if kq > 0.02:
                self.q(c, t, T["dizzy2"], 880, 700, 130)
        else:
            kc_ = clamp(kk("rolls3", 0.5))
            roll = e_io(prog(t, T["rolls3"] - 0.2, T["dolly3"] + 0.8))
            cx_ = lerp(260.0, 470.0, roll)
            c.drawRect(R(50, 1040, 980, 160), lin_paint(0, 1040, 0, 1200, ["#5A4636", "#3A2C22"], None, a))
            man_icon(c, 860, 1060, 300, a)
            cam_cart(c, cx_, 1060, 1.0 * max(kc_, 0.01), a * clamp(kc_ * 1.5), roll=roll * 8)
            if roll > 0.02:
                arrow(c, cx_ + 150, 760, cx_ + 250, 760, GOLD, a * clamp(roll * 3), w=7, head=20)
                self._lab(c, "u_in", cx_ + 200, 720, 32, GOLD, clamp(roll * 3), a)
            kd = clamp(kk("dolly3", 0.45))
            if kd > 0.02:
                self._pill(c, "u_dolly", cx_, 1150, GOLD, kd, a, w=200)
        self._end(c)

    def ui_dolly(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("dizzyc", s("break1") + 0.1, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["dizzy2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["dizzy2"] + 0.1, 1.0)
        else:
            self.seq([("dollyc", s("fix1") + 0.1, CYAN, 42)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: grow (break2: closer = bigger; fix2: zoom out cancels it)
    def draw_grow(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break2", "fix2"))
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            u = e_io(prog(t, T["closer4"] - 0.3, T["bigger4"] + 0.6))
            d = lerp(1.0, 0.55, u)
            hall(c, d, 1.0, a, t=t)
            kb = clamp(kk("bigger4", 0.45))
            if kb > 0.02:
                self._pill(c, "u_bigger", 860, 700, RL, kb, a, w=240)
        else:
            u = e_io(prog(t, T["zooms5"] - 0.2, T["same5"] + 0.4))
            d = 0.55
            f = lerp(1.0, 0.55, u)
            hall(c, d, f, a, t=t)
            kz = clamp(kk("zooms5", 0.45))
            if kz > 0.02:
                self._pill(c, "u_zoomout", 230, 700, GOLD, kz, a, w=280)
            ks = clamp(kk("same5", 0.45))
            if ks > 0.02:
                self._pill(c, "u_same", 860, 700, GL, ks, a, w=220)
        self._end(c)

    def ui_grow(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("biggerc", s("break2") + 0.1, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["lost4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["lost4"] + 0.1, 1.0)
        else:
            self.seq([("zoomc", s("fix2") + 0.1, CYAN, 42), ("samec", T["cancels5"] - 0.3, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: secret (break3: why does the room move?; fix3: near and far)
    def draw_secret(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break3", "fix3"))
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            u = 0.5 + 0.5 * math.sin((t - s("break3")) * 2.0)
            d, f = self._dz(u, 0.4)
            hall(c, d, f, a, t=t)
            kq = clamp(kk("move6", 0.45))
            if kq > 0.02:
                self.q(c, t, T["move6"], 880, 700, 130)
        else:
            # two columns: near (the man) and far (the back wall); step 1 the move grows them, step 2 the zoom shrinks both
            step1 = e_io(prog(t, T["near7"] - 0.2, T["far7"] + 0.4))
            step2 = e_io(prog(t, T["even7"] - 0.2, T["even7"] + 0.8))
            near_g = lerp(1.0, 2.5, step1) / lerp(1.0, 2.5, step2)
            far_g = lerp(1.0, 1.2, step1) / lerp(1.0, 2.5, step2)
            t0n = min(T["near7"], s("fix3") + 0.2)
            kn = clamp(e_back(prog(t, t0n - 0.1, t0n + 0.5)))
            if kn > 0.02:
                man_icon(c, 300, 1140, 150 * near_g * kn, a * clamp(kn * 1.5))
                self._lab(c, "u_near", 300, 650, 38, PINK, kn, a)
                self.say(c, "u_x25" if step2 < 0.5 else "u_same", 300, 700, 32, GOLD, a=a * kn * (0.4 + 0.6 * clamp(step1 * 2)))
            t0f = min(T["far7"], s("fix3") + 0.4)
            kf = clamp(e_back(prog(t, t0f - 0.1, t0f + 0.5)))
            if kf > 0.02:
                wsz = 150 * far_g * kf
                c.drawRect(R(780 - wsz * 0.6, 1140 - wsz * 1.4, wsz * 1.2, wsz * 1.4), P("#FDE68A", 0.9 * a))
                c.drawRect(R(780 - wsz * 0.6, 1140 - wsz * 1.4, wsz * 1.2, wsz * 1.4), P(INK9, 0.8 * a, stroke=4))
                self._lab(c, "u_far", 780, 650, 38, CYAN, kf, a)
                self.say(c, "u_x12" if step2 < 0.5 else "u_smaller", 780, 700, 32, GOLD, a=a * kf)
            ke = clamp(kk("even7", 0.45))
            if ke > 0.02:
                self._pill(c, "u_zoomout", 540, 820, GOLD, ke * (1.0 - clamp(kk("away7", 0.45)) * 0.0), a, w=280)
        self._end(c)

    def ui_secret(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("whyc", s("break3") + 0.1, WARN, 42)], s("fix3") - 0.1)
            self.badge("alert", T["move6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["move6"] + 0.1, 1.0)
        else:
            self.seq([("nearc", s("fix3") + 0.1, CYAN, 40), ("evenc", T["even7"] - 0.3, GOOD, 42)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: reverse (break4: what if the world closes in?; fix4: roll back, zoom in)
    def draw_reverse(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._scene(c, t, self.phase(t), ("break4", "fix4"))
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            hall(c, 1.0, 1.0, a, t=t)
            kq = clamp(kk("instead8", 0.45))
            if kq > 0.02:
                self.q(c, t, T["instead8"], 880, 700, 130)
        else:
            u = e_io(prog(t, T["back9"] - 0.2, T["swells9"] + 0.6))
            d = lerp(1.0, 2.2, u)
            hall(c, d, d, a, t=t)
            kb = clamp(kk("back9", 0.45))
            if kb > 0.02:
                self._pill(c, "u_back", 220, 680, CYAN, kb, a, w=240)
            kz = clamp(kk("zoom9", 0.45))
            if kz > 0.02:
                self._pill(c, "u_zoomin", 220, 780, GOLD, kz, a, w=240)
            ks = clamp(kk("swells9", 0.45))
            if ks > 0.02:
                self._pill(c, "u_bigger", 860, 680, GL, ks, a, w=220)
        self._end(c)

    def ui_reverse(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("closec", s("break4") + 0.1, WARN, 42)], s("fix4") - 0.1)
            self.badge("alert", T["instead8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["instead8"] + 0.1, 1.0)
        else:
            self.seq([("backc", s("fix4") + 0.1, CYAN, 42), ("swellc", T["bg9"] - 0.3, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: green circles in the desert)
    def draw_teaser(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#E9C98B", "#C99A5B"], None, a))
        t0g = min(T["green10"], s("cta") + 0.3)
        g = clamp(prog(t, t0g - 0.2, t0g + 0.8))
        for i, (x, y, r) in enumerate(((300, 760, 150), (700, 720, 170), (480, 1040, 140), (880, 1060, 120))):
            kk_ = clamp(g * 4 - i)
            if kk_ > 0.02:
                pivot_field(c, x, y, r * kk_, a, t=t + i)
        self._end(c)

    # ------------------------------------------------------------------ set: stat (three things; one feeling)
    def draw_stat(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        x1, x2 = self.STAT_XS[1 if self.rtl else 0]
        for i, (key, lk) in enumerate((("dir12", "u_dir"), ("speed12", "u_speed"), ("lens12", "u_lens"))):
            k0 = clamp(e_back(prog(t, s("stat") + 0.1 * i, s("stat") + 0.1 * i + 0.5)))
            ki = max(0.45 * k0, clamp(self._kk(t, key, 0.45)))
            if ki <= 0.02:
                continue
            yy = 760 + 150 * i
            c.drawRRect(rr(x1 - 170, yy - 55, 340, 110, 24), P("#0F172A", 0.85 * a * ki))
            c.drawRRect(rr(x1 - 170, yy - 55, 340, 110, 24), P(GOLD, 0.9 * a * ki, stroke=5))
            self.say(c, lk, x1, yy + 12, 34, "#E2E8F0", a=a * clamp(ki * 1.5))
        k2 = clamp(e_back(prog(t, T["s2"] - 0.3, T["s2"] + 0.3)))
        if k2 > 0.02:
            c.save()
            c.translate(x2, 900)
            c.rotate(10.0 * math.sin(t * 4.0))
            c.translate(-x2, -900)
            for i in range(3):
                r_ = (60 + 40 * i) * k2
                c.drawArc(R(x2 - r_, 900 - r_, 2 * r_, 2 * r_), t * 120 + 90 * i, 250, False, P(PINK if i % 2 else CYAN, a * k2, stroke=8))
            c.restore()
        self._end(c)

    # ------------------------------------------------------------------ set: tag (the hallway to the fridge at midnight)
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self._scene(c, t, self.phase(t), ("tag",))
        k = e_back(prog(t, s("tag") - 0.2, s("tag") + 0.3))
        a = clamp(k * 1.5)
        u = e_io(prog(t, T["fridge14"] - 0.2, T["mid14"] + 0.8))
        d, f = self._dz(u, 0.3)
        hall(c, d, f, a, man=True, door_col="#93C5FD", t=t, fridge=clamp(self._kk(t, "fridge14", 0.5)))
        c.drawRect(R(50, 560, 980, 640), P("#020617", 0.35 * a))
        c.drawCircle(900, 660, 46, P("#F8FAFC", 0.9 * a))
        c.drawCircle(922, 648, 40, P("#121A36", a))
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["stretch14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 1891), -10), (0.1, sfx.pop(1892), -6), (T["hall1"], sfx.riser(1.6, 1893), -14),
              (T["man1"], sfx.pop(1894), -6), (T["walls1"], sfx.whoosh(0.5, False, 1895), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 1896), -6), (T["room2"], sfx.pop(1897), -6), (T["dizzy2"], sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 1898), -6), (T["rolls3"], sfx.pop(1899), -6), (T["cart3"], sfx.click(1900), -4),
               (T["dolly3"], sfx.pop(1901), -6), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 1902), -6), (T["bigger4"], sfx.pop(1903), -6), (T["lost4"], sfx.womp(), -10)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 1904), -6), (T["zooms5"], sfx.click(1905), -4), (T["same5"], sfx.pop(1906), -6),
               (T["f2end"], sfx.ding(), -8), (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 1907), -6), (T["room6"], sfx.pop(1908), -6), (T["move6"], sfx.womp(), -10)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 1909), -6), (T["near7"], sfx.pop(1910), -6), (T["far7"], sfx.pop(1911), -6),
               (T["even7"], sfx.click(1912), -4), (T["away7"], sfx.pop(1913), -6), (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 1914), -6), (T["world8"], sfx.pop(1915), -6), (T["instead8"], sfx.womp(), -10)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 1916), -6), (T["back9"], sfx.pop(1917), -6), (T["zoom9"], sfx.click(1918), -4),
               (T["swells9"], sfx.riser(1.0, 1919), -14), (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(1920), 0), (T["follow"] - 0.15, sfx.pop(1921), -4), (T["green10"], sfx.pop(1922), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 1923), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 1924), -6), (min(T["camera11"], s("reveal") + 0.2) + 0.05, sfx.pop(1925), -6),
               (T["zooms11"], sfx.click(1926), -4), (T["stretch11"], sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 1927), -6), (T["s1"], sfx.pop(1928), -3), (T["dir12"], sfx.pop(1929), -6),
               (T["speed12"], sfx.pop(1930), -6), (T["lens12"], sfx.pop(1931), -6), (T["s2"], sfx.pop(1932), -3)]
        ev += [(T["cong2"], sfx.pop(1933), -2), (T["cong2"], sfx.sparkle(1.4, 18, 1934), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 1935), -6), (T["fridge14"], sfx.pop(1936), -6), (T["stretch14"], sfx.riser(1.0, 1937), -14),
               (T["mid14"] + 0.3, sfx.sparkle(0.9, 8, 1938), -6)]
        return ev


NAME = "dollyzoom"
EPISODE = DollyZoom
