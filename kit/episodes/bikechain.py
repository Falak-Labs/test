"""Episode 151 - the bicycle chain (why it has rollers: a roller turns on a gear tooth instead of scraping, so a good chain
passes about 98 percent of your leg power to the wheel; a loop that opens at one pin or a quick link; "stretch" is really
wear in the pins and sleeves; more gears at the back means a thinner chain; twenty half-inch steps of a new chain are ten
inches and one common rule calls a chain worn at ten and a sixteenth - researched entry in higgsfield/ideas.md, Dec 2 18:20).
v2 look, look-3 finish.  A made-up chain, no brand, no faces.  The chain is drawn as an X-ray: plates are see-through so the
rollers show.

Sets: drive (hook, cta, closer: the whole drive train with the chain moving), teeth (break1: bare pins scraping the gear teeth;
fix1: rollers turning; reveal: rollers rolling), open (break2: a loop with no ends; fix2: a pin is pressed out, a quick link
clicks shut), wear (break3: a new and an old chain, rubber against steel; fix3: a worn pin and sleeve and the step that grows),
gears (break4: a wide chain rubs the next gear; fix4: more gears, a thinner chain, thinner than a pencil), ruler (stat),
leg (tag: the grease stripe on a trouser leg).
"""
from v2_base import *  # noqa: F401,F403

RED = "#FF4D4F"
CYAN = "#7DD3FC"
GREEN = "#34D399"
GOLD = "#FBBF24"
ORANGE = "#FF9F43"
BG = ["#0B1030", "#141C48", "#0B1030"]
PITCH = 104.0
ROLL_R = 0.30 * PITCH
PLATE_H = 0.50 * PITCH


# ---------------------------------------------------------------------------------------------- the chain loop
class Loop:
    """A chain round two sprockets (screen coordinates, y down): tangent runs top and bottom, an arc on each sprocket."""

    def __init__(self, x1, y1, n1, x2, y2, n2, pitch=PITCH):
        self.p, self.n1, self.n2 = pitch, n1, n2
        self.r1, self.r2 = n1 * pitch / (2 * math.pi), n2 * pitch / (2 * math.pi)
        best = None
        for k in range(-480, 481):                       # fit the centre distance so that the loop is an even number of links
            d = math.hypot(x2 - x1, y2 - y1) + k * 0.25
            lt = math.sqrt(d * d - (self.r1 - self.r2) ** 2)
            psi = math.asin((self.r1 - self.r2) / d)
            tot = 2 * lt + self.r1 * (math.pi + 2 * psi) + self.r2 * (math.pi - 2 * psi)
            res = abs(tot / (2 * pitch) - round(tot / (2 * pitch)))
            if best is None or res < best[0]:
                best = (res, d, lt, psi, tot)
        _, d, self.Lt, self.psi, self.total = best
        self.c1 = (x1, y1)
        self.c2 = (x1 + d, y1)
        self.a_top = -math.pi / 2 + self.psi
        self.a_bot = math.pi / 2 - self.psi
        self.A2 = self.r2 * (math.pi - 2 * self.psi)
        self.n = int(round(self.total / pitch))
        self.pt = self.total / self.n

    def at(self, s):
        """(x, y, region) at arclength s: region is top, arc2 (the rear sprocket), bot or arc1."""
        s %= self.total
        (x1, y1), (x2, y2) = self.c1, self.c2
        ca, sa, cb, sb = math.cos(self.a_top), math.sin(self.a_top), math.cos(self.a_bot), math.sin(self.a_bot)
        if s < self.Lt:
            u = s / self.Lt
            return lerp(x1 + self.r1 * ca, x2 + self.r2 * ca, u), lerp(y1 + self.r1 * sa, y2 + self.r2 * sa, u), "top"
        s -= self.Lt
        if s < self.A2:
            th = self.a_top + s / self.r2
            return x2 + self.r2 * math.cos(th), y2 + self.r2 * math.sin(th), "arc2"
        s -= self.A2
        if s < self.Lt:
            u = s / self.Lt
            return lerp(x2 + self.r2 * cb, x1 + self.r1 * cb, u), lerp(y2 + self.r2 * sb, y1 + self.r1 * sb, u), "bot"
        s -= self.Lt
        th = self.a_bot + s / self.r1
        return x1 + self.r1 * math.cos(th), y1 + self.r1 * math.sin(th), "arc1"

    def base2(self, off):                                  # where the sockets of the rear sprocket are
        return self.a_top + (off - self.Lt) / self.r2

    def base1(self, off):
        return self.a_bot + (off - 2 * self.Lt - self.A2) / self.r1


def plate(c, x0, y0, x1, y1, h, col, a=1.0, edge="#D6DEFA"):
    if a <= 0.01:
        return
    L = math.hypot(x1 - x0, y1 - y0)
    c.save()
    c.translate(x0, y0)
    c.rotate(math.degrees(math.atan2(y1 - y0, x1 - x0)))
    body = rr(-h / 2, -h / 2, L + h, h, h / 2)
    c.drawRRect(body, lin_paint(0, -h / 2, 0, h / 2, [(shade(col, 0.28), a), (col, a), (shade(col, -0.32), a)]))
    c.drawRRect(body, P(edge, 0.6 * a, stroke=2.5))
    c.restore()


def roller(c, x, y, r, spin, a=1.0, col=ORANGE, mark=True):
    if a <= 0.01 or r <= 0.5:
        return
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.4, [(shade(col, 0.4), a), (col, a), (shade(col, -0.45), a)],
                                    [0.0, 0.5, 1.0]))
    c.drawCircle(x, y, r, P("#FFE6C4", 0.7 * a, stroke=2.5))
    if mark:
        c.drawLine(x + r * 0.22 * math.cos(spin), y + r * 0.22 * math.sin(spin), x + r * 0.86 * math.cos(spin),
                   y + r * 0.86 * math.sin(spin), P("#7A3B00", 0.95 * a, stroke=5))


def pin_dot(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, P("#1B2036", a))
    c.drawCircle(x - r * 0.25, y - r * 0.25, r * 0.4, P("#C7D2FE", 0.8 * a))


def sprocket(c, cx, cy, n, base, a=1.0, wear=0.0, p=PITCH, hub_col="#242B49"):
    """A sprocket with n teeth; sockets (where the rollers sit) at base + j * 2pi/n.  wear 0..1 shortens the teeth."""
    if a <= 0.01:
        return
    rp = n * p / (2 * math.pi)
    dth = 2 * math.pi / n
    c.drawCircle(cx, cy, rp - ROLL_R * 0.95, lin_paint(cx - rp, cy - rp, cx + rp, cy + rp,
                                                         [(mix("#7C8BB8", "#B25A5A", wear * 0.5), a), ("#3A456B", a)]))
    path = skia.Path()
    for j in range(n):
        th = base + (j + 0.5) * dth
        tip = rp + (0.55 - 0.45 * wear) * ROLL_R
        spec = ((rp - ROLL_R * 1.0, th - 0.42 * dth), (rp, th - 0.20 * dth), (tip, th - 0.07 * dth), (tip, th + 0.07 * dth),
                (rp, th + 0.20 * dth), (rp - ROLL_R * 1.0, th + 0.42 * dth))
        for k, (r_, an) in enumerate(spec):
            x_, y_ = cx + r_ * math.cos(an), cy + r_ * math.sin(an)
            path.moveTo(x_, y_) if k == 0 else path.lineTo(x_, y_)
        path.close()
    c.drawPath(path, lin_paint(cx - rp, cy - rp, cx + rp, cy + rp, [(mix("#8D9BC7", "#D96A6A", wear * 0.6), a), ("#44507A", a)]))
    c.drawPath(path, P("#DCE4FF", 0.45 * a, stroke=2.5))
    c.drawCircle(cx, cy, rp * 0.62, P(hub_col, a))
    c.drawCircle(cx, cy, rp * 0.62, P("#8FA2D8", 0.55 * a, stroke=4))
    for k in range(5):
        an = base + k * 2 * math.pi / 5 + 0.3
        c.drawCircle(cx + rp * 0.40 * math.cos(an), cy + rp * 0.40 * math.sin(an), rp * 0.09, P("#0B1030", 0.9 * a))
    c.drawCircle(cx, cy, rp * 0.14, P("#8FA2D8", a))


def chain_draw(c, lp, off, t, a=1.0, mode="roller", rv=1.0, cull=None, hot=0.0, flow=None):
    """The chain as an X-ray.  mode roller: plates, orange rollers and pins; plain: bare pins and sleeves (no rollers).
    rv 0..1 pops the rollers in.  hot 0..1 tints the contact on the rear sprocket red.  flow: (t0, t1) gold energy dots."""
    n, pt = lp.n, lp.pt
    pts = [lp.at(off + i * pt) for i in range(n)]

    def seen(i):
        if cull is None:
            return True
        x, y, _ = pts[i]
        return cull[0] - 130 <= x <= cull[2] + 130 and cull[1] - 130 <= y <= cull[3] + 130

    for i in range(n):                                  # inner plates first (darker)
        j = (i + 1) % n
        if i % 2 == 0 and (seen(i) or seen(j)):
            plate(c, pts[i][0], pts[i][1], pts[j][0], pts[j][1], PLATE_H * 0.86, "#5B6B94", a * 0.92)
    for i in range(n):
        x, y, reg = pts[i]
        if not seen(i):
            continue
        if mode == "roller":
            sp = (t * 4.2 + i * 0.9) if reg in ("arc1", "arc2") else 0.0
            roller(c, x, y, ROLL_R * clamp(rv), sp, a)
        else:
            c.drawCircle(x, y, ROLL_R * 0.84, lin_paint(x, y - 26, x, y + 26, [("#C3CCE8", a), ("#6F7BA3", a)]))
            c.drawCircle(x, y, ROLL_R * 0.84, P("#E8EDFF", 0.6 * a, stroke=2.5))
    for i in range(n):                                  # outer plates on top, see-through
        j = (i + 1) % n
        if i % 2 == 1 and (seen(i) or seen(j)):
            plate(c, pts[i][0], pts[i][1], pts[j][0], pts[j][1], PLATE_H, "#AEBBE0", a * 0.46)
    for i in range(n):
        if seen(i):
            pin_dot(c, pts[i][0], pts[i][1], PITCH * 0.075, a)
    if hot > 0.01:
        for i in range(n):
            x, y, reg = pts[i]
            if reg == "arc2" and seen(i):
                add_glow(c, x, y, 62, RED, 0.5 * hot)
    if flow:
        t0, t1 = flow
        k = prog(t, t0, t0 + 0.3) * (1 - prog(t, t1 - 0.3, t1))
        if k > 0.01:
            for m in range(14):
                s = ((t - t0) * 330 + m * lp.total / 14) % lp.total
                x, y, _ = lp.at(s)
                add_glow(c, x, y, 26, GOLD, 0.95 * k)
                c.drawCircle(x, y, 9, P("#FFF3C4", k))


def scrape_sparks(c, x, y, t, a=1.0, seed=0, col="#FFD27A"):
    rng = random.Random(seed)
    for k in range(9):
        ph = (t * 3.1 + rng.random()) % 1.0
        ang = math.radians(rng.uniform(200, 340))
        d = 20 + 120 * ph
        px, py = x + math.cos(ang) * d, y + math.sin(ang) * d + 140 * ph * ph
        c.drawCircle(px, py, 6 * (1 - ph) + 1.5, P(col, a * (1 - ph)))
    add_glow(c, x, y, 50, "#FF7A59", 0.55 * a)


def crank(c, cx, cy, ang, a=1.0, length=300):
    """A crank arm with a pedal at the end (angle in radians)."""
    ex, ey = cx + length * math.cos(ang), cy + length * math.sin(ang)
    plate(c, cx, cy, ex, ey, 56, "#7E8DB8", a, edge="#E3E9FF")
    c.drawRRect(rr(ex - 60, ey - 15, 120, 30, 10), P("#10162B", a))
    c.drawRRect(rr(ex - 60, ey - 15, 120, 30, 10), P("#8FA2D8", 0.8 * a, stroke=3))


def wheel(c, cx, cy, r, ang, a=1.0):
    """The rear wheel behind the sprocket: a tyre ring and spokes."""
    c.drawCircle(cx, cy, r, P("#10162B", 0.85 * a, stroke=34))
    c.drawCircle(cx, cy, r - 24, P("#8FA2D8", 0.35 * a, stroke=4))
    for k in range(18):
        an = ang + k * math.pi / 9
        c.drawLine(cx, cy, cx + (r - 24) * math.cos(an), cy + (r - 24) * math.sin(an), P("#8FA2D8", 0.3 * a, stroke=2))


def tool_icon(c, x, y, s, a=1.0):
    """A tiny wrench for 'quick link / chain tool' hints."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-8, -70, 16, 110, 8), P("#C7D2FE", a))
    c.drawCircle(0, -78, 24, P("#C7D2FE", a))
    c.drawRRect(rr(-9, -102, 18, 30, 4), P("#0B1030", a))
    c.restore()


def cog_h(j):
    """Height of the j-th back gear (0 = biggest) in the side view of the cassette."""
    return 380 - 240 * j / 12


LP = Loop(300, 790, 10, 820, 790, 6)            # front chainring (10 teeth) and rear sprocket (6 teeth), 18 links
CX2, CY2 = LP.c2
SPEED = 110.0                                   # chain speed, pixels per second


def cap_text(c, s_, x, y, size, col="#E2E8F0", a=1.0, rtl=False, font="Poppins-Bold", align="center"):
    if rtl:
        arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
    else:
        text(c, s_, x, y, size, col, font, align=align, a=a)


class BikeChain(EpisodeV2):
    BUILD_NO = 151
    LOOK = 3
    FIRST_SET = "drive"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.5)
    TITLE = {"en": "BICYCLE CHAIN", "ar_sa": "جنزير دراجة"}
    EMPH = {"en": ["98", "PERCENT", "ROLLERS", "TOOTH", "TURNS", "LOOP", "OPEN", "WEAR", "STRETCH", "THINNER", "PENCIL",
                   "FOLLOW", "CONGRATS", "YOURSELF", "SIXTEENTH", "WORN", "TROUSER", "SCRAPING"],
            "ar_sa": ["ثمانية", "بالمية", "بكرات", "السن", "دايرة", "وصلة", "القديم", "يبلى", "أرفع", "قلم", "تابعنا", "مبروك",
                      "بنفسك", "بنطلونك", "يحك", "تحك"]}
    KEYS = {"ar_sa": {
        ("hook", "CHAIN"): "جنزير", ("hook", "98"): "ثمانية", ("hook", "PERCENT"): "بالمية", ("hook", "LEG"): "رجولك",
        ("hook", "POWER"): "قوة",
        ("break1", "METAL"): "المعدن", ("break1", "SCRAPING"): "حك", ("break1", "WASTES"): "يضيع", ("break1", "HOW"): "كيف",
        ("break1", "LITTLE"): "القليل",
        ("fix1", "ROLLERS"): "بكرات", ("fix1", "TOOTH"): "السن", ("fix1", "PUSHES"): "يدفع", ("fix1", "TURNS"): "تلف",
        ("fix1", "SCRAPING"): "تحك",
        ("break2", "LOOP"): "دايرة", ("break2", "ENDS"): "مقفلة", ("break2", "HOW"): "كيف", ("break2", "BIKE"): "الدراجة",
        ("fix2", "OPEN"): "تنفتح", ("fix2", "TOOL"): "أداة", ("fix2", "PIN"): "مسمارها", ("fix2", "QUICK"): "وصلة",
        ("fix2", "CLICKS"): "بكبسة",
        ("break3", "OLD"): "القديم", ("break3", "LONGER"): "يطول", ("break3", "STRETCH"): "يتمدد", ("break3", "RUBBER"): "المعدن",
        ("break3", "WHY"): "ليش",
        ("fix3", "WEAR"): "يبلى", ("fix3", "STRETCH"): "يتمدد", ("fix3", "PINS"): "المسامير", ("fix3", "THINNER"): "أرفع",
        ("fix3", "APART"): "تبعد",
        ("break4", "GEARS"): "التروس", ("break4", "CLOSE"): "قريبة", ("break4", "WIDE"): "العريض", ("break4", "RUB"): "يحك",
        ("break4", "THEN"): "وش",
        ("fix4", "MORE"): "زادت", ("fix4", "THINNER"): "أرفع", ("fix4", "THIRTEEN"): "ثلاثة", ("fix4", "PENCIL"): "قلم",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "MIRROR"): "مراية",
        ("reveal", "WASTES"): "يضيع", ("reveal", "TOOTH"): "سن", ("reveal", "ROLLER"): "بكرة", ("reveal", "SCRAPING"): "يحك",
        ("stat", "TWENTY"): "عشرين", ("stat", "TEN"): "إنشات", ("stat", "SIXTEENTH"): "ستة", ("stat", "WORN"): "خلص",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "STILL"): "لسا", ("tag", "FINDS"): "يلقى", ("tag", "TROUSER"): "بنطلونك"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a day-night mirror"),
                   "stat": [("20", "STEPS"), ("10", "INCHES"), ("1/16", "TOO LONG")],
                   "L": {"name": "BICYCLE CHAIN", "good": "A GOOD BIKE CHAIN", "leg": "OF YOUR LEG POWER REACHES THE WHEEL",
                         "scrape": "METAL SCRAPES METAL", "lost": "POWER WASTED AS HEAT",
                         "how1": "HOW DOES A CHAIN WASTE SO LITTLE?",
                         "rollers": "TINY ROLLERS", "tooth": "TOOTH", "roller": "ROLLER", "push": "A TOOTH PUSHES A ROLLER",
                         "turns": "IT TURNS, NOT SCRAPES",
                         "loop": "A LOOP WITH NO ENDS", "how2": "HOW DOES IT GET ON A BIKE?", "frame": "THE BIKE",
                         "open": "ONE LINK CAN OPEN", "tool": "A TOOL PRESSES OUT THE PIN", "quick": "OR A QUICK LINK CLICKS SHUT",
                         "pin": "PIN", "qlink": "QUICK LINK",
                         "old": "AN OLD CHAIN GROWS LONGER", "new": "NEW", "olds": "OLD",
                         "rubber": "METAL DOES NOT STRETCH LIKE RUBBER", "rub": "RUBBER", "steel": "METAL",
                         "why3": "WHY DOES IT GROW?",
                         "wear": "IT IS WEAR, NOT STRETCH", "pins": "THE PINS RUB THINNER", "apart": "EACH LINK SITS FARTHER APART",
                         "worn": "WORN", "pitch": "LINK LENGTH",
                         "gears": "BACK GEARS SIT CLOSE", "wide": "A WIDE CHAIN RUBS THE NEXT ONE", "then": "WHAT THEN?",
                         "more": "MORE GEARS", "thin": "A THINNER CHAIN", "pencil": "THINNER THAN A PENCIL",
                         "chainl": "CHAIN", "pencill": "PENCIL",
                         "recap": "EVERY TOOTH MEETS A TURNING ROLLER", "notmetal": "NOT SCRAPING METAL",
                         "rule": "20 STEPS = 10 INCHES", "limit": "10 AND 1/16 = WORN OUT", "newc": "NEW CHAIN",
                         "wornc": "WORN CHAIN", "wornout": "WORN OUT",
                         "tag": "IT STILL FINDS YOUR TROUSER LEG", "grease": "GREASE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: مراية السيارة"),
                      "stat": [("20", "خطوة"), ("10", "إنش"), ("1/16", "زيادة")],
                      "L": {"name": "جنزير دراجة", "good": "جنزير دراجة كويس", "leg": "من قوة رجولك توصل للعجلة",
                            "scrape": "معدن يحك معدن", "lost": "قوة تضيع حرارة", "how1": "كيف يضيّع القليل؟",
                            "rollers": "بكرات صغيرة", "tooth": "سن", "roller": "بكرة", "push": "السن يدفع البكرة",
                            "turns": "تلف ولا تحك",
                            "loop": "دايرة مقفلة", "how2": "كيف يركب على الدراجة؟", "frame": "الدراجة",
                            "open": "تنفتح منه حلقة", "tool": "أداة تطلع المسمار", "quick": "أو وصلة تنقفل بكبسة",
                            "pin": "مسمار", "qlink": "وصلة سريعة",
                            "old": "الجنزير القديم يطول", "new": "جديد", "olds": "قديم",
                            "rubber": "المعدن ما يتمدد مثل المطاط", "rub": "مطاط", "steel": "معدن",
                            "why3": "ليش يطول؟",
                            "wear": "يبلى، ما يتمدد", "pins": "المسامير تصير أرفع", "apart": "الحلقات تبعد عن بعض",
                            "worn": "مبلي", "pitch": "طول الحلقة",
                            "gears": "التروس قريبة من بعض", "wide": "العريض يحك اللي جنبه", "then": "وش الحل؟",
                            "more": "تروس أكثر", "thin": "جنزير أرفع", "pencil": "أرفع من قلم",
                            "chainl": "جنزير", "pencill": "قلم",
                            "recap": "كل سن يلاقي بكرة تلف", "notmetal": "مو معدن يحك",
                            "rule": "عشرين خطوة = عشر إنشات", "limit": "عشر وجزء من ستة عشر = خلص", "newc": "جنزير جديد",
                            "wornc": "جنزير مبلي", "wornout": "خلص",
                            "tag": "ولسا يلقى بنطلونك", "grease": "شحم"}}}
    CAMS = {"hook": ((540, 960, 1.0), (540, 955, 1.03)), "cta": ((540, 960, 1.0), (540, 955, 1.02)),
            "closer": ((540, 960, 1.0), (540, 950, 1.06)),
            "break1": ((738, 837, 1.7), (736, 836, 1.72)), "fix1": ((738, 837, 1.7), (736, 836, 1.72)),
            "reveal": ((738, 837, 1.7), (736, 836, 1.72)),
            "break2": ((540, 960, 1.0), (540, 955, 1.02)), "fix2": ((540, 960, 1.0), (540, 955, 1.02)),
            "break3": ((540, 960, 1.0), (540, 955, 1.02)), "fix3": ((540, 960, 1.0), (540, 955, 1.02)),
            "break4": ((540, 960, 1.0), (540, 955, 1.02)), "fix4": ((540, 960, 1.0), (540, 955, 1.02)),
            "stat": ((540, 960, 1.0), (540, 955, 1.02)), "tag": ((540, 960, 1.0), (540, 952, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "chain": ("hook", "CHAIN", 0.12), "n98": ("hook", "98", 0.45), "pct": ("hook", "PERCENT", 0.55),
            "leg": ("hook", "LEG", 0.8), "power": ("hook", "POWER", 0.92),
            "metal": ("break1", "METAL", 0.1), "scrape": ("break1", "SCRAPING", 0.2), "wastes": ("break1", "WASTES", 0.4),
            "how1": ("break1", "HOW", 0.62), "little": ("break1", "LITTLE", 0.9),
            "rollers": ("fix1", "ROLLERS", 0.25), "tooth": ("fix1", "TOOTH", 0.45), "pushes": ("fix1", "PUSHES", 0.6),
            "turns": ("fix1", "TURNS", 0.78), "scrape1": ("fix1", "SCRAPING", 0.95),
            "loop": ("break2", "LOOP", 0.2), "ends": ("break2", "ENDS", 0.4), "how2": ("break2", "HOW", 0.6),
            "bike": ("break2", "BIKE", 0.92),
            "open": ("fix2", "OPEN", 0.2), "tool": ("fix2", "TOOL", 0.4), "pin": ("fix2", "PIN", 0.6),
            "quick": ("fix2", "QUICK", 0.75), "clicks": ("fix2", "CLICKS", 0.9),
            "old": ("break3", "OLD", 0.1), "longer": ("break3", "LONGER", 0.3), "stretch": ("break3", "STRETCH", 0.55),
            "rubber": ("break3", "RUBBER", 0.75), "why3": ("break3", "WHY", 0.93),
            "wear": ("fix3", "WEAR", 0.1), "pins": ("fix3", "PINS", 0.45), "thinner": ("fix3", "THINNER", 0.6),
            "apart": ("fix3", "APART", 0.92),
            "gears": ("break4", "GEARS", 0.1), "close": ("break4", "CLOSE", 0.3), "wide": ("break4", "WIDE", 0.5),
            "rubs": ("break4", "RUB", 0.62), "then": ("break4", "THEN", 0.92),
            "more": ("fix4", "MORE", 0.1), "thin4": ("fix4", "THINNER", 0.3), "thirteen": ("fix4", "THIRTEEN", 0.55),
            "pencil": ("fix4", "PENCIL", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "mirror": ("cta", "MIRROR", 0.9),
            "wastes5": ("reveal", "WASTES", 0.2), "tooth5": ("reveal", "TOOTH", 0.5), "roller5": ("reveal", "ROLLER", 0.7),
            "scrape5": ("reveal", "SCRAPING", 0.88),
            "s1": ("stat", "TWENTY", 0.1), "s2": ("stat", "TEN", 0.35), "s3": ("stat", "SIXTEENTH", 0.7),
            "worn5": ("stat", "WORN", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "still": ("tag", "STILL", 0.2), "finds": ("tag", "FINDS", 0.5), "trouser": ("tag", "TROUSER", 0.8)})
        T["how1"] = max(T["how1"], s("break1") + 0.8)
        T["scrape"] = max(T["scrape"], T["metal"] + 0.4)
        T["wastes"] = max(T["wastes"], T["scrape"] + 0.4)
        T["rollers"] = max(T["rollers"], s("fix1") + 0.3)
        T["tooth"] = max(T["tooth"], T["rollers"] + 0.7)
        T["pushes"] = max(T["pushes"], T["tooth"] + 0.5)
        T["turns"] = max(T["turns"], T["pushes"] + 0.7)
        T["fix1end"] = min(max(T["scrape1"] + 0.3, T["turns"] + 1.0), s("break2") - 0.4)
        T["how2"] = max(T["how2"], s("break2") + 0.8)
        T["ends"] = max(T["ends"], T["loop"] + 0.5)
        T["tool"] = max(T["tool"], s("fix2") + 0.7)
        T["pin"] = max(T["pin"], T["tool"] + 0.6)
        T["quick"] = max(T["quick"], T["pin"] + 1.0)
        T["clicks"] = max(T["clicks"], T["quick"] + 0.8)
        T["fix2end"] = min(T["clicks"] + 0.9, s("break3") - 0.4)
        T["longer"] = max(T["longer"], T["old"] + 0.5)
        T["stretch"] = max(T["stretch"], T["longer"] + 0.5)
        T["rubber"] = max(T["rubber"], T["stretch"] + 0.4)
        T["why3"] = max(T["why3"], s("break3") + 1.0, T["rubber"] + 0.5)
        T["pins"] = max(T["pins"], T["wear"] + 0.6)
        T["thinner"] = max(T["thinner"], T["pins"] + 0.6)
        T["apart"] = max(T["apart"], T["thinner"] + 0.7)
        T["fix3end"] = min(T["apart"] + 0.7, s("break4") - 0.4)
        T["wide"] = max(T["wide"], T["close"] + 0.5)
        T["rubs"] = max(T["rubs"], T["wide"] + 0.5)
        T["then"] = max(T["then"], s("break4") + 1.0, T["rubs"] + 0.5)
        T["thin4"] = max(T["thin4"], T["more"] + 0.8)
        T["thirteen"] = max(T["thirteen"], T["thin4"] + 0.6)
        T["pencil"] = max(T["pencil"], T["thirteen"] + 0.6)
        T["fix4end"] = min(T["pencil"] + 0.9, self.tl.pause_start - 0.05)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.6)
        self.cut(s("break1") - 0.12, "teeth", 1)
        self.cut(s("break2") - 0.12, "open", -1)
        self.cut(s("break3") - 0.12, "wear", 1)
        self.cut(s("break4") - 0.12, "gears", -1)
        self.cut(s("cta") - 0.12, "drive", 1)
        self.cut(s("reveal") - 0.12, "teeth", -1)
        self.cut(s("stat") - 0.12, "ruler", 1)
        self.cut(s("closer") - 0.12, "drive", -1)
        self.cut(s("tag") - 0.2, "leg", 1)
        self.spans = [(T["how1"], T["fix1end"]), (T["how2"], T["fix2end"]), (T["why3"], T["fix3end"]),
                      (T["then"], T["fix4end"])]
        tt = np.arange(0.0, self.duration + 1.0, 1 / 60)           # chain position: slower while the picture is zoomed in
        sp = np.full_like(tt, SPEED)
        for lab in ("break1", "fix1", "reveal"):
            sp = np.where((tt >= s(lab) - 0.12) & (tt < e(lab) + 0.05), 0.5 * SPEED, sp)
        self._tt = tt
        self._oo = np.concatenate([[0.0], np.cumsum(sp[:-1] / 60.0)])
        self.shakes = [(T["how1"] - 0.1, 0.3, 5), (T["turns"], 0.25, 4), (T["how2"] - 0.1, 0.3, 5), (T["pin"], 0.3, 5),
                       (T["clicks"], 0.3, 5), (T["why3"] - 0.1, 0.3, 5), (T["apart"], 0.25, 4), (T["rubs"], 0.3, 5),
                       (T["pencil"], 0.25, 4), (T["s2"], 0.3, 5), (T["s3"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1B2036", "#070B1F"])

    def cam_for(self, ph, t):
        c0, c1 = self.CAMS[ph]
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    def bg(self, c, t, stars=0.6):
        vrect(c, 0, 0, W, 1260, BG, [0.0, 0.5, 1.0])
        v2.stars(c, W, H, t, stars, dx=-t * 6)

    def foot(self, c, col="#05070F"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", col]))

    def say(self, c, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        cap_text(c, self.L.get(key, key), x, y, size, col, a, self.rtl, align=align)

    def off(self, t):
        return float(np.interp(t, self._tt, self._oo))

    def arc_pins(self, off):
        out = []
        for i in range(LP.n):
            x, y, reg = LP.at(off + i * LP.pt)
            if reg == "arc2":
                out.append((x, y, i))
        return out

    def track_pin(self, t, t0, frac=0.12):
        """The chain point that sits at fraction frac along the rear sprocket at time t0, followed to time t."""
        tgt = LP.Lt + frac * LP.A2
        o0 = self.off(t0)
        k = min(range(LP.n), key=lambda i: abs(((o0 + i * LP.pt - tgt + LP.total / 2) % LP.total) - LP.total / 2))
        x, y, reg = LP.at(self.off(t) + k * LP.pt)
        return x, y, reg, k

    # ------------------------------------------------------------------ drawing helpers
    @staticmethod
    def head(c, x, y, ang, size, col, a=1.0):
        pth = skia.Path()
        pth.moveTo(x + size * math.cos(ang), y + size * math.sin(ang))
        pth.lineTo(x + size * 0.7 * math.cos(ang + 2.5), y + size * 0.7 * math.sin(ang + 2.5))
        pth.lineTo(x + size * 0.7 * math.cos(ang - 2.5), y + size * 0.7 * math.sin(ang - 2.5))
        pth.close()
        c.drawPath(pth, P(col, a))

    def arc_arrow(self, c, x, y, r, a0, sweep, col, w=7, a=1.0):
        """Curved arrow round (x, y): from a0 degrees through sweep degrees (clockwise on screen when sweep > 0)."""
        if a <= 0.01:
            return
        pth = skia.Path()
        pth.addArc(R(x - r, y - r, 2 * r, 2 * r), a0, sweep)
        c.drawPath(pth, P(col, a, stroke=w))
        end = math.radians(a0 + sweep)
        ex, ey = x + r * math.cos(end), y + r * math.sin(end)
        tang = end + (math.pi / 2 if sweep > 0 else -math.pi / 2)
        self.head(c, ex, ey, tang, w * 2.6, col, a)

    def straight_arrow(self, c, x0, y0, x1, y1, col, w=8, a=1.0):
        if a <= 0.01:
            return
        ang = math.atan2(y1 - y0, x1 - x0)
        hx, hy = x1 - 14 * math.cos(ang), y1 - 14 * math.sin(ang)
        c.drawLine(x0, y0, hx, hy, P(col, a, stroke=w))
        self.head(c, x1, y1, ang, w * 2.4, col, a)

    def drive_train(self, c, t, a=1.0, flow=None, wheel_a=0.3):
        off = self.off(t)
        x1, y1 = LP.c1
        wheel(c, CX2, CY2, 330, off / LP.r2, wheel_a * a)
        sprocket(c, x1, y1, LP.n1, LP.base1(off), a)
        sprocket(c, CX2, CY2, LP.n2, LP.base2(off), a)
        ang = LP.base1(off) + 0.9
        crank(c, x1, y1, ang, 0.95 * a, length=190)
        chain_draw(c, LP, off, t, a, "roller", flow=flow)
        return x1 + 190 * math.cos(ang), y1 + 190 * math.sin(ang)

    # ------------------------------------------------------------------ set: drive (hook, cta, closer)
    def draw_drive(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 740), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        flow = (T["n98"], s("break1") - 0.15) if ph == "hook" else None
        px, py = self.drive_train(c, t, flow=flow)
        if ph == "hook":
            k = bump(t, T["leg"] - 0.3, T["leg"] + 1.5) * (0.6 + 0.4 * math.sin(t * 7.0))
            add_glow(c, px, py, 90, GOLD, 0.8 * k)
            p = e_back(prog(t, T["n98"] - 0.1, T["n98"] + 0.35))
            if p > 0.01:
                text(c, "98%", 540, 1170, 200 * p, GOLD, "Poppins-Black", a=clamp(p), stroke_color="#0B0B0B", stroke_w=10)
        elif ph == "closer":
            for i in range(5):
                x_, y_, _ = LP.at(self.off(t) * 1.0 + i * LP.total / 5)
                add_glow(c, x_, y_, 60, GOLD, 0.25 * bump(t, s("closer") + 0.1, s("closer") + 1.8))
        c.restore()
        self.foot(c)

    def ui_drive(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "good", T["chain"] - 0.2, T["leg"] - 0.2, accent=CYAN, size=48)
            self.chip(540, 330, "leg", T["leg"] - 0.2, s("break1") - 0.1, accent=GOLD, size=36)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: teeth (break1, fix1, reveal)
    def draw_teeth(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break1", "fix1", "reveal"):
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (540, 880), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        off = self.off(t)
        cull = (380, 360, 1100, 1300)
        if ph == "break1":
            hot = prog(t, T["wastes"], T["wastes"] + 0.8)
            sprocket(c, CX2, CY2, LP.n2, LP.base2(off), 1.0, wear=0.8 * prog(t, T["scrape"], T["wastes"] + 0.5))
            chain_draw(c, LP, off, t, 1.0, "plain", cull=cull, hot=hot)
            k = prog(t, T["scrape"] - 0.1, T["scrape"] + 0.4)
            for x, y, i in self.arc_pins(off):
                scrape_sparks(c, x, y, t, 0.9 * k, seed=i)
        else:
            rv = e_back(prog(t, T["rollers"] - 0.1, T["rollers"] + 0.4)) if ph == "fix1" else 1.0
            sprocket(c, CX2, CY2, LP.n2, LP.base2(off), 1.0)
            chain_draw(c, LP, off, t, 1.0, "roller", rv=rv, cull=cull)
            t0 = T["pushes"] - 0.3 if ph == "fix1" else T["tooth5"] - 0.3
            tt = T["pushes"] if ph == "fix1" else T["tooth5"]
            x, y, reg, k = self.track_pin(t, t0, 0.18)
            kk = prog(t, tt - 0.1, tt + 0.3) if ph == "fix1" else prog(t, s("reveal") + 0.3, s("reveal") + 0.7)
            if reg == "arc2" and kk > 0.01:
                th = math.atan2(y - CY2, x - CX2)
                dth = 2 * math.pi / LP.n2
                tx, ty = CX2 + (LP.r2 + 18) * math.cos(th - 0.5 * dth), CY2 + (LP.r2 + 18) * math.sin(th - 0.5 * dth)
                add_glow(c, tx, ty, 50, GOLD, 0.7 * kk)
                self.arc_arrow(c, CX2, CY2, LP.r2 + 80, math.degrees(th - 0.95 * dth), math.degrees(0.8 * dth), GOLD, 10, kk)
                self.arc_arrow(c, x, y, ROLL_R * 1.45, math.degrees(th) + 200, 250, GREEN, 6, kk * 0.95)
        c.restore()
        self.foot(c)

    def ui_teeth(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 330, "scrape", T["metal"] - 0.2, T["wastes"] - 0.1, accent=ORANGE, size=48)
            self.chip(540, 330, "lost", T["wastes"] - 0.1, T["how1"] - 0.3, accent=RED, size=44)
            self.chip(540, 330, "how1", T["how1"] - 0.3, s("fix1") - 0.1, accent=WARN, size=38)
            self.badge("alert", T["how1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how1"], 1.0)
        elif ph == "fix1":
            self.chip(540, 330, "rollers", T["rollers"] - 0.2, T["pushes"] - 0.1, accent=ORANGE, size=50)
            self.chip(540, 330, "push", T["pushes"] - 0.1, T["turns"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 330, "turns", T["turns"] - 0.1, s("break2") - 0.12, accent=GOOD, size=46)
            x, y, reg, k = self.track_pin(tw, T["rollers"] - 0.2, 0.1)
            if reg == "arc2":
                ax, ay = self.to_screen(self.cam_for("fix1", tw), x, y)
                self.label(ax, ay, 790, 590, "roller", T["rollers"] + 0.1, T["pushes"] - 0.2, accent=ORANGE, size=34)
            x2, y2, reg2, k2 = self.track_pin(tw, T["pushes"] - 0.3, 0.18)
            if reg2 == "arc2":
                th = math.atan2(y2 - CY2, x2 - CX2) - math.pi / LP.n2
                ax, ay = self.to_screen(self.cam_for("fix1", tw), CX2 + (LP.r2 + 14) * math.cos(th), CY2 + (LP.r2 + 14) * math.sin(th))
                self.label(ax, ay, 300, 560, "tooth", T["tooth"] + 0.1, T["turns"] - 0.1, accent=GOLD, size=34)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "recap", s("reveal") + 0.1, T["scrape5"] - 0.3, accent=CYAN, size=40)
            self.chip(540, 330, "notmetal", T["scrape5"] - 0.3, s("stat") - 0.1, accent=GOOD, size=46)


    # ------------------------------------------------------------------ a straight piece of chain
    def strip(self, c, xs, y, a=1.0, gap_at=None, g=0.0, hide=(), scale=1.0, mark_hot=None):
        """Pins at xs (list of x) on the line y.  gap_at = m with gap g: pin m is out, the two halves sit g apart."""
        n = len(xs)
        px = []
        for i, x in enumerate(xs):
            if gap_at is not None and i < gap_at:
                x -= g / 2
            elif gap_at is not None and i > gap_at:
                x += g / 2
            px.append(x)
        left = {i: px[i] for i in range(n)}
        for i in range(n - 1):
            if i % 2 == 0:
                x0, x1 = px[i], px[i + 1]
                if gap_at is not None and i == gap_at:
                    x0, x1 = xs[i] + g / 2, px[i + 1]
                elif gap_at is not None and i + 1 == gap_at:
                    x1 = xs[i + 1] - g / 2
                plate(c, x0, y, x1, y, PLATE_H * 0.86, "#5B6B94", a * 0.92)
        for i in range(n):
            if i not in hide:
                roller(c, px[i], y, ROLL_R, 0.0, a, mark=False)
        for i in range(n - 1):
            if i % 2 == 1:
                x0, x1 = px[i], px[i + 1]
                if gap_at is not None and i == gap_at:
                    x0, x1 = xs[i] + g / 2, px[i + 1]
                elif gap_at is not None and i + 1 == gap_at:
                    x1 = xs[i + 1] - g / 2
                plate(c, x0, y, x1, y, PLATE_H, "#AEBBE0", a * 0.46)
        for i in range(n):
            if i not in hide:
                pin_dot(c, px[i], y, PITCH * 0.075, a)
        return px

    # ------------------------------------------------------------------ set: open (break2, fix2)
    def draw_open(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 860), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        off = self.off(t)
        if ph == "break2":
            a_in = prog(t, s("break2") + 0.05, s("break2") + 0.45)
            c.save()
            c.translate(540, 590)
            c.scale(0.62, 0.62)
            c.translate(-524, -790)
            chain_draw(c, LP, off, t, a_in, "roller", flow=(T["loop"], s("fix2") - 0.1))
            c.restore()
            c.save()
            c.translate(540, 1040)
            c.scale(0.62, 0.62)
            c.translate(-524, -790)
            plate(c, LP.c1[0], LP.c1[1], CX2, CY2, 46, "#3B4770", a_in * 0.95, edge="#8FA2D8")
            sprocket(c, LP.c1[0], LP.c1[1], LP.n1, 0.3 + off / LP.r1 * 0.0, a_in)
            sprocket(c, CX2, CY2, LP.n2, 0.6, a_in)
            c.restore()
            k = prog(t, T["ends"], T["ends"] + 0.5)
            if k > 0.01:
                dy = 12 * math.sin(t * 5.0) * prog(t, T["how2"], T["how2"] + 0.3)
                c.drawLine(540, 735, 540, 735 + 235 * k + dy, P(CYAN, 0.85, stroke=7))
                if k > 0.95:
                    self.head(c, 540, 985 + dy, math.pi / 2, 24, CYAN, 0.9)
            x_ = e_back(prog(t, T["how2"] - 0.1, T["how2"] + 0.3))
            if x_ > 0.01:
                cx_, cy_ = 540, 1005
                c.drawLine(cx_ - 34 * x_, cy_ - 34 * x_, cx_ + 34 * x_, cy_ + 34 * x_, P(RED, 1.0, stroke=14))
                c.drawLine(cx_ - 34 * x_, cy_ + 34 * x_, cx_ + 34 * x_, cy_ - 34 * x_, P(RED, 1.0, stroke=14))
                add_glow(c, cx_, cy_, 90, RED, 0.5 * x_)
                q = e_back(prog(t, T["how2"] + 0.1, T["how2"] + 0.5))
                text(c, "?", 905, 1075, 190 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
        else:
            c.save()
            c.translate(540, 900)
            c.scale(1.18, 1.18)
            c.translate(-540, -900)
            self.draw_link_open(c, t)
            c.restore()
        c.restore()
        self.foot(c)

    XS = [540 + (i - 3) * PITCH for i in range(7)]

    def draw_link_open(self, c, t):
        T, s = self.T, self.tl.s
        y = 900
        m = 3
        a_in = prog(t, s("fix2") + 0.0, s("fix2") + 0.4)
        press = e_in(prog(t, T["pin"], T["pin"] + 0.28))
        g = 74 * e_out(prog(t, T["pin"] + 0.1, T["pin"] + 0.6)) * (1 - e_in(prog(t, T["clicks"] - 0.25, T["clicks"])))
        out = prog(t, T["pin"] + 0.05, T["pin"] + 0.25) > 0
        px = self.strip(c, self.XS, y, a_in, gap_at=m, g=g, hide=(m,) if out else ())
        x_m = self.XS[m]
        # the pin being pressed out
        if out:
            fall = prog(t, T["pin"] + 0.05, T["pin"] + 0.9)
            pa = 1 - prog(t, T["pin"] + 0.55, T["pin"] + 1.0)
            if pa > 0.01:
                c.drawRRect(rr(x_m - 11, y - 38 + 150 * fall * fall, 22, 76, 8), P("#C7D2FE", pa))
                c.drawRRect(rr(x_m - 11, y - 38 + 150 * fall * fall, 22, 76, 8), P("#FFFFFF", 0.7 * pa, stroke=2.5))
        # the chain tool: an anvil under the chain and a pusher on top
        tk = prog(t, T["tool"] - 0.3, T["tool"] + 0.2) * (1 - prog(t, T["pin"] + 0.9, T["pin"] + 1.3))
        if tk > 0.01:
            dx = (1 - e_out(tk)) * 280
            top = 730 + press * 86
            c.drawRRect(rr(x_m - 20 + dx, 640, 40, top - 640 + 60, 10), P("#C7D2FE", 0.95 * tk))
            c.drawRRect(rr(x_m - 14 + dx, top + 20, 28, 50, 8), P(GOLD, 0.95 * tk))
            c.drawRRect(rr(x_m - 20 + dx, 600, 380, 52, 18), P("#8FA2D8", 0.95 * tk))
            c.drawRRect(rr(x_m - 20 + dx, 600, 380, 52, 18), P("#FFFFFF", 0.6 * tk, stroke=3))
            c.drawRRect(rr(x_m - 62 + dx, 962, 124, 40, 14), P("#8FA2D8", 0.95 * tk))
            c.drawRRect(rr(x_m - 62 + dx, 962, 124, 40, 14), P("#FFFFFF", 0.6 * tk, stroke=3))
            if press > 0.05:
                add_glow(c, x_m + dx, y, 90, GOLD, 0.5 * bump(t, T["pin"], T["pin"] + 0.6))
        # the quick link: two gold plates and two pins that drop into the gap and click shut
        q = prog(t, T["quick"] - 0.1, T["quick"] + 0.5)
        if q > 0.01:
            qy = lerp(640, y, e_out(q))
            qa = clamp(q * 1.5)
            c.drawRRect(rr(x_m - 70, qy - 36, 140, 72, 36), P(GOLD, 0.30 * qa))
            c.drawRRect(rr(x_m - 70, qy - 36, 140, 72, 36), P(GOLD, qa, stroke=7))
            for sx in (-1, 1):
                roller(c, x_m + 38 * sx, qy, ROLL_R * 0.8, 0.0, qa, col=GOLD, mark=False)
                pin_dot(c, x_m + 38 * sx, qy, PITCH * 0.07, qa)
            lk = bump(t, T["clicks"] - 0.05, T["clicks"] + 0.8)
            if lk > 0.01:
                add_glow(c, x_m, y, 130, GREEN, 0.75 * lk)
                c.drawCircle(x_m, y, 70 + 60 * (1 - lk), P(GREEN, 0.8 * lk, stroke=6))

    def ui_open(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 330, "loop", T["loop"] - 0.2, T["how2"] - 0.3, accent=CYAN, size=50)
            self.chip(540, 330, "how2", T["how2"] - 0.3, s("fix2") - 0.1, accent=WARN, size=42)
            self.badge("alert", T["how2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["how2"], 1.0)
        else:
            self.chip(540, 330, "open", s("fix2") + 0.05, T["tool"] - 0.1, accent=CYAN, size=50)
            self.chip(540, 330, "tool", T["tool"] - 0.1, T["quick"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 330, "quick", T["quick"] - 0.1, s("break3") - 0.12, accent=GOOD, size=42)
            self.label(540 + 38, 900, 790, 760, "qlink", T["quick"] + 0.35, s("break3") - 0.2, accent=GOLD, size=34)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: wear (break3, fix3)
    def draw_wear(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 820), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break3":
            self.draw_old_new(c, t)
        else:
            self.draw_pin_wear(c, t)
        c.restore()
        self.foot(c)

    def rubber_band(self, c, cx, y, d, thick, a=1.0):
        """A rubber band round two pegs d apart."""
        for sx in (-1, 1):
            c.drawCircle(cx + sx * d / 2, y, 17, P("#8FA2D8", a))
        pth = skia.Path()
        pth.moveTo(cx - d / 2, y - 17)
        pth.lineTo(cx + d / 2, y - 17)
        pth.addArc(R(cx + d / 2 - 17, y - 17, 34, 34), -90, 180)
        pth.lineTo(cx - d / 2, y + 17)
        pth.addArc(R(cx - d / 2 - 17, y - 17, 34, 34), 90, 180)
        c.drawPath(pth, P(RED, a, stroke=thick))

    def draw_old_new(self, c, t):
        T, s = self.T, self.tl.s
        a_in = prog(t, s("break3") + 0.05, s("break3") + 0.45)
        grow = e_io(prog(t, T["longer"] - 0.1, T["longer"] + 0.8))
        pitch_old = PITCH * (1 + 0.095 * grow)
        xs_new = [150 + i * PITCH for i in range(6)]
        xs_old = [150 + i * pitch_old for i in range(6)]
        self.strip(c, xs_new, 600, a_in)
        self.strip(c, xs_old, 790, a_in * prog(t, s("break3") + 0.2, s("break3") + 0.6))
        endx = xs_new[-1] + ROLL_R
        dsh = prog(t, T["longer"] - 0.1, T["longer"] + 0.5)
        if dsh > 0.01:
            dashed(c, endx, 540, endx, 880, GOLD, 4, 14, 10, a=0.9 * dsh)
            x2 = xs_old[-1] + ROLL_R
            if x2 - endx > 4:
                c.drawLine(endx, 905, x2, 905, P(RED, 0.95 * dsh, stroke=8))
                self.head(c, x2, 905, 0.0, 20, RED, 0.95 * dsh)
                self.head(c, endx, 905, math.pi, 20, RED, 0.95 * dsh)
        if self.cap_ok(a_in):
            self.say(c, "new", 150 - ROLL_R, 536, 38, CYAN, align="left", a=a_in)
            self.say(c, "olds", 150 - ROLL_R, 726, 38, ORANGE, align="left", a=a_in * prog(t, s("break3") + 0.3, s("break3") + 0.7))
        # rubber stretches, metal does not
        rb = prog(t, T["rubber"] - 0.1, T["rubber"] + 0.4)
        if rb > 0.01:
            d = lerp(150, 330, e_io(prog(t, T["rubber"] + 0.1, T["rubber"] + 1.4)))
            self.rubber_band(c, 290, 1060, d, lerp(14, 7, e_io(prog(t, T["rubber"] + 0.1, T["rubber"] + 1.4))), rb)
            self.say(c, "rub", 290, 1150, 32, RED, a=rb)
            c.drawRRect(rr(640, 1043, 240, 34, 12), lin_paint(0, 1043, 0, 1077, [("#E3E9FF", rb), ("#6F7BA3", rb)]))
            c.drawRRect(rr(640, 1043, 240, 34, 12), P("#FFFFFF", 0.7 * rb, stroke=2.5))
            for sx in (640, 880):
                c.drawCircle(sx, 1060, 17, P("#8FA2D8", rb))
            self.say(c, "steel", 760, 1150, 32, CYAN, a=rb)
        w_ = e_back(prog(t, T["why3"] - 0.1, T["why3"] + 0.3))
        if w_ > 0.01:
            text(c, "?", 880, 905, 180 * w_, WARN, "Poppins-Black", a=clamp(w_), stroke_color="#0B0B0B", stroke_w=8)

    @staticmethod
    def cap_ok(a):
        return a > 0.05

    def draw_pin_wear(self, c, t):
        T, s = self.T, self.tl.s
        a_in = prog(t, s("fix3") + 0.05, s("fix3") + 0.45)
        a_w = prog(t, s("fix3") + 0.3, s("fix3") + 0.7)
        p = e_io(prog(t, T["pins"] - 0.1, T["thinner"] + 0.7))
        HOLE = 62.0
        for k, (cy, wear, a, lab) in enumerate(((650, 0.0, a_in, "new"), (990, p, a_w, "worn"))):
            if a <= 0.01:
                continue
            pr = lerp(60.0, 38.0, wear)
            off = HOLE - pr
            cxl, cxr = 540 - 150 - off, 540 + 150 + off
            c.drawRRect(rr(540 - 150 - HOLE - 28, cy - 88, 300 + 2 * HOLE + 56, 176, 88), lin_paint(0, cy - 88, 0, cy + 88, [("#C9D4F5", 0.55 * a), ("#6F7BA3", 0.55 * a)]))
            c.drawRRect(rr(540 - 150 - HOLE - 28, cy - 88, 300 + 2 * HOLE + 56, 176, 88), P("#E8EDFF", 0.75 * a, stroke=3))
            for hx in (540 - 150, 540 + 150):
                c.drawCircle(hx, cy, HOLE, P("#0B1030", 0.92 * a))
                c.drawCircle(hx, cy, HOLE, P("#8FA2D8", 0.6 * a, stroke=3))
            for px_ in (cxl, cxr):
                c.drawCircle(px_, cy, pr, rad_paint(px_ - pr * 0.3, cy - pr * 0.3, pr * 1.5, [("#F1F5FF", a), ("#8E9BC4", a), ("#4A5580", a)], [0.0, 0.5, 1.0]))
                c.drawCircle(px_, cy, pr, P("#FFFFFF", 0.7 * a, stroke=2.5))
            # the length between the two pins
            dy = cy + 118
            c.drawLine(cxl, dy, cxr, dy, P(GOLD, 0.95 * a, stroke=6))
            for xx in (cxl, cxr):
                c.drawLine(xx, dy - 16, xx, dy + 16, P(GOLD, 0.95 * a, stroke=6))
            self.say(c, lab, 540, cy - 106, 34, CYAN if k == 0 else ORANGE, a=a)
            if k == 1 and wear > 0.05:
                ex = 540 + 150 + (HOLE - 60.0)
                dashed(c, ex, cy - 30, ex, dy + 20, "#FFFFFF", 3, 10, 8, a=0.7 * wear)
                for i in range(7):                                     # specks of metal wearing off the pins
                    ph_ = (t * 1.6 + i * 0.37) % 1.0
                    if 0.02 < wear < 0.98:
                        c.drawCircle(cxl - pr + ((i % 3) - 1) * 10, cy + pr * 0.5 + 60 * ph_, 4 * (1 - ph_) + 1, P("#FFD27A", 0.9 * (1 - ph_)))
                        c.drawCircle(cxr + pr + ((i % 3) - 1) * 10, cy + pr * 0.5 + 60 * ph_, 4 * (1 - ph_) + 1, P("#FFD27A", 0.9 * (1 - ph_)))
                self.say(c, "pitch", 540, dy + 58, 28, GOLD, a=a_w)

    def ui_wear(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "old", s("break3") + 0.1, T["rubber"] - 0.2, accent=ORANGE, size=44)
            self.chip(540, 330, "rubber", T["rubber"] - 0.2, T["why3"] - 0.3, accent=CYAN, size=36)
            self.chip(540, 330, "why3", T["why3"] - 0.3, s("fix3") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["why3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["why3"], 1.0)
        else:
            self.chip(540, 330, "wear", s("fix3") + 0.05, T["pins"] - 0.2, accent=GOLD, size=46)
            self.chip(540, 330, "pins", T["pins"] - 0.2, T["apart"] - 0.2, accent=ORANGE, size=44)
            self.chip(540, 330, "apart", T["apart"] - 0.2, s("break4") - 0.12, accent=GOOD, size=42)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: gears (break4, fix4)
    def pencil(self, c, x, y, L=260, th=44, a=1.0):
        """A pencil lying flat, eraser on the left, tip on the right, thickness th."""
        if a <= 0.01:
            return
        c.drawRRect(rr(x, y - th / 2, 34, th, 8), P("#F9A8D4", a))
        c.drawRect(R(x + 34, y - th / 2, 30, th), lin_paint(0, y - th / 2, 0, y + th / 2, [("#F1F5F9", a), ("#8E9BC4", a)]))
        c.drawRect(R(x + 64, y - th / 2, L - 64 - 52, th), lin_paint(0, y - th / 2, 0, y + th / 2, [("#FDE68A", a), ("#FBBF24", a), ("#D18B0A", a)]))
        pth = skia.Path()
        pth.moveTo(x + L - 52, y - th / 2)
        pth.lineTo(x + L, y)
        pth.lineTo(x + L - 52, y + th / 2)
        pth.close()
        c.drawPath(pth, P("#E8C9A0", a))
        c.drawLine(x + L - 14, y - 4, x + L, y, P("#1F2937", a, stroke=6))

    def draw_gears(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        CY = 800
        a_in = prog(t, s("break4") + 0.05, s("break4") + 0.45)
        if ph == "break4":
            wid = lerp(190.0, 380.0, e_out(prog(t, T["wide"], T["wide"] + 0.5)))
            thick, rub = 100.0, prog(t, T["rubs"] - 0.05, T["rubs"] + 0.25)
            more = 0.0
        else:
            more = e_io(prog(t, T["more"], T["more"] + 1.0))
            thick = lerp(100.0, 30.0, more)
            wid = lerp(380.0, 36.0, e_io(prog(t, T["thin4"], T["thin4"] + 0.9)))
            rub = 1 - prog(t, T["more"], T["thin4"] + 0.5)
        a_in = 1.0 if ph == "fix4" else a_in
        for j in range(13):
            orig = (j % 3 == 0)
            k = 1.0
            if not orig:
                k = e_back(prog(t, T["more"] + 0.5 + 0.06 * j, T["more"] + 0.85 + 0.06 * j)) if ph == "fix4" else 0.0
                if k <= 0.01:
                    continue
            x = 150 + 65 * j
            h = cog_h(j) * clamp(k)
            w_ = thick * (1.0 if orig else clamp(k))
            c.drawRRect(rr(x - w_ / 2, CY - h / 2, w_, h, min(w_ / 2, 22)),
                        lin_paint(x - w_ / 2, 0, x + w_ / 2, 0, [("#44507A", a_in), ("#A3B0DC", a_in), ("#44507A", a_in)]))
            c.drawRRect(rr(x - w_ / 2, CY - h / 2, w_, h, min(w_ / 2, 22)), P("#DCE4FF", 0.5 * a_in, stroke=2.5))
        xc = 150 + 65 * 3
        top = CY - cog_h(3) / 2
        c.drawRRect(rr(xc - wid / 2, top - 58, wid, 58, 16), lin_paint(0, top - 58, 0, top, [("#D6DEFA", 0.60 * a_in), ("#8794C4", 0.60 * a_in)]))
        c.drawRRect(rr(xc - wid / 2, top - 58, wid, 58, 16), P("#F1F5FF", 0.9 * a_in, stroke=3.5))
        for i in range(int(wid // 52)):
            pin_dot(c, xc - wid / 2 + 26 + 52 * i + (wid % 52) / 2, top - 29, 6, a_in)
        left_edge, cog0_edge = xc - wid / 2, 150 + thick / 2
        if left_edge < cog0_edge - 2 and rub > 0.01:
            ox, oy = (left_edge + cog0_edge) / 2, top - 22
            c.drawRect(R(left_edge, max(top - 58, CY - cog_h(0) / 2), cog0_edge - left_edge, 58), P(RED, 0.55 * rub))
            scrape_sparks(c, ox, oy, t, rub, seed=7)
        if ph == "fix4":
            q = e_back(prog(t, T["thirteen"] - 0.1, T["thirteen"] + 0.35))
            if q > 0.01:
                text(c, "13", 540, 545, 130 * q, GOLD, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=9)
            pk = prog(t, T["pencil"] - 0.25, T["pencil"] + 0.25)
            if pk > 0.01:
                v2.glass(c, 250, 1040, 580, 172, r=26, a=pk)
                self.pencil(c, 285, 1092, 260, 44, pk)
                c.drawRRect(rr(285, 1155, 260, 28, 6), lin_paint(0, 1155, 0, 1183, [("#D6DEFA", pk), ("#6F7BA3", pk)]))
                self.say(c, "pencill", 580, 1103, 30, GOLD, "left", a=pk)
                self.say(c, "chainl", 580, 1176, 30, CYAN, "left", a=pk)
        else:
            w_ = e_back(prog(t, T["then"] - 0.1, T["then"] + 0.3))
            if w_ > 0.01:
                text(c, "?", 870, 1080, 170 * w_, WARN, "Poppins-Black", a=clamp(w_), stroke_color="#0B0B0B", stroke_w=8)
        c.restore()
        self.foot(c)

    def ui_gears(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "gears", s("break4") + 0.1, T["wide"] - 0.2, accent=CYAN, size=46)
            self.chip(540, 330, "wide", T["wide"] - 0.2, T["then"] - 0.3, accent=ORANGE, size=42)
            self.chip(540, 330, "then", T["then"] - 0.3, s("fix4") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["then"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["then"], 1.0)
        else:
            self.chip(540, 330, "more", s("fix4") + 0.05, T["thin4"] - 0.2, accent=CYAN, size=50)
            self.chip(540, 330, "thin", T["thin4"] - 0.2, T["pencil"] - 0.2, accent=GOLD, size=50)
            self.chip(540, 330, "pencil", T["pencil"] - 0.2, s("cta") + 1.0, accent=GOOD, size=44)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: ruler (stat)
    def mini_chain(self, c, xs, y, a=1.0):
        n = len(xs)
        for i in range(n - 1):
            if i % 2 == 0:
                plate(c, xs[i], y, xs[i + 1], y, 17, "#5B6B94", a * 0.95)
        for x in xs:
            roller(c, x, y, 10.5, 0.0, a, mark=False)
        for i in range(n - 1):
            if i % 2 == 1:
                plate(c, xs[i], y, xs[i + 1], y, 22, "#AEBBE0", a * 0.5)
        for x in xs:
            pin_dot(c, x, y, 4, a)

    def draw_ruler(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 820), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("stat", t))
        X = lambda inch: 110 + 80 * inch
        a_in = prog(t, s("stat") + 0.0, s("stat") + 0.4)
        c.drawRRect(rr(90, 790, 900, 86, 12), lin_paint(0, 790, 0, 876, [("#EAD9A8", a_in), ("#C9B26B", a_in)]))
        for k in range(0, 22):
            x = X(k / 2)
            c.drawLine(x, 790, x, 790 + (36 if k % 2 == 0 else 20), P("#3A2F10", 0.9 * a_in, stroke=2.5))
            if k % 2 == 0:
                text(c, str(k // 2), x, 868, 26, "#3A2F10", "Poppins-Bold", a=0.9 * a_in)
        nv = 1 + int(20 * e_out(prog(t, T["s1"] - 0.1, T["s2"] - 0.15)))
        if t < T["s1"] - 0.1:
            nv = 0
        if nv > 0:
            self.mini_chain(c, [X(0.5 * i) for i in range(nv)], 700, a_in)
        endk = bump(t, T["s2"] - 0.1, T["s2"] + 0.9)
        if endk > 0.01:
            add_glow(c, X(10), 745, 120, GREEN, 0.7 * endk)
            dashed(c, X(10), 690, X(10), 880, GREEN, 4, 12, 8, a=0.9 * min(1.0, endk * 2))
        wk = e_out(prog(t, T["s3"] - 0.3, T["s3"] + 0.3))
        if wk > 0.01:
            self.mini_chain(c, [110 + 40.25 * i for i in range(21)], 972, wk)
            dashed(c, 110 + 805, 880, 110 + 805, 1000, RED, 4, 12, 8, a=0.9 * wk)
            self.say(c, "wornc", 110, 1042, 30, ORANGE, "left", a=wk)
        if a_in > 0.05:
            self.say(c, "newc", 110, 648, 30, CYAN, "left", a=a_in)
        lk = e_back(prog(t, T["s3"] + 0.05, T["s3"] + 0.5))
        if lk > 0.01:
            lcx, lcy, lr = 790, 1120, 104
            c.save()
            c.translate(lcx, lcy)
            c.scale(lk, lk)
            pth = skia.Path()
            pth.addCircle(0, 0, lr)
            c.drawPath(pth, P("#0B1030", 0.95))
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            for q in range(-3, 4):
                c.drawLine(-30 + 56 * q, 40, -30 + 56 * q, 100 if q % 2 == 0 else 70, P("#EAD9A8", 0.6, stroke=3))
            c.drawLine(-30, -100, -30, 100, P(GREEN, 0.95, stroke=7))
            c.drawLine(26, -100, 26, 100, P(RED, 0.95, stroke=7))
            c.drawLine(-26, -26, 22, -26, P("#FFFFFF", 0.9, stroke=4))
            self.head(c, 22, -26, 0.0, 12, "#FFFFFF", 0.9)
            self.head(c, -26, -26, math.pi, 12, "#FFFFFF", 0.9)
            text(c, "1/16", -2, -48, 28, "#FFFFFF", "Poppins-Bold")
            c.restore()
            c.drawCircle(0, 0, lr, P("#8FA2D8", 0.95, stroke=7))
            c.restore()
            c.drawLine(110 + 805, 988, lcx + 40, lcy - lr + 8, P("#8FA2D8", 0.6 * lk, stroke=3))
        st = e_back(prog(t, T["worn5"] - 0.05, T["worn5"] + 0.3))
        if st > 0.01:
            c.save()
            c.translate(400, 1135)
            c.rotate(-7)
            c.scale(st, st)
            c.drawRRect(rr(-200, -58, 400, 116, 20), P("#2A0F14", 0.85))
            c.drawRRect(rr(-200, -58, 400, 116, 20), P(RED, 1.0, stroke=8))
            self.say(c, "wornout", 0, 24, 64, "#FF8A8C")
            c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: leg (tag)
    def draw_leg(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 840), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("tag", t))
        off = self.off(t)
        c.save()
        c.translate(390, 50)
        x1, y1 = LP.c1
        sprocket(c, x1, y1, LP.n1, LP.base1(off), 1.0)
        crank(c, x1, y1, LP.base1(off) + 0.9, 0.95, length=190)
        chain_draw(c, LP, off, t, 1.0, "roller", cull=(0, 0, 640, 1300))
        c.restore()
        c.save()                                                    # a bent leg, hip off the left edge, knee, shin, shoe
        c.translate(-60, 600)
        c.rotate(1.2 * math.sin(t * 1.7))
        c.translate(60, -600)
        leg = skia.Path()
        leg.moveTo(-80, 590)
        leg.lineTo(380, 640)
        leg.lineTo(420, 950)
        edge = P("#9FB0E8", 0.9, stroke=186)
        edge.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(leg, edge)
        body = lin_paint(0, 520, 0, 700, [("#6C80C4", 1.0), ("#3F5190", 1.0), ("#34447D", 1.0)])
        body.setStyle(skia.Paint.kStroke_Style)
        body.setStrokeWidth(170)
        body.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(leg, body)
        for yy in (700, 740, 780):                                  # creases at the knee
            c.drawLine(340 + (yy - 700) * 0.1, yy - 70, 440 + (yy - 700) * 0.1, yy - 50, P("#1B2340", 0.35, stroke=3))
        c.drawRRect(rr(332, 930, 176, 40, 10), P("#7F93D6", 1.0))
        c.drawRRect(rr(332, 930, 176, 40, 10), P("#E3E9FF", 0.8, stroke=3))
        c.drawRRect(rr(340, 972, 300, 78, 34), lin_paint(0, 972, 0, 1050, [("#FF6B6B", 1.0), ("#C2263B", 1.0)]))
        c.drawRRect(rr(340, 1034, 300, 20, 10), P("#F1F5FF", 1.0))
        p = e_out(prog(t, T["finds"] - 0.1, T["finds"] + 0.5))
        if p > 0.01:
            c.save()
            c.clipRect(R(320, 760, 200 * p, 220))
            band = skia.Path()
            band.moveTo(332, 842)
            band.lineTo(512, 872)
            band.lineTo(510, 916)
            band.lineTo(336, 886)
            band.close()
            c.drawPath(band, P("#06070C", 0.92))
            for i in range(4):
                bx = 358 + 40 * i
                c.drawRRect(rr(bx, 853 + 7 * i, 28, 26, 12), P("#1B1F30", 1.0))
                c.drawCircle(bx + 7, 866 + 7 * i, 4, P("#5B6472", 0.9))
            for dxx, ln in ((372, 40), (440, 62), (492, 30)):
                c.drawLine(dxx, 898 + 6 * ((dxx - 372) // 60), dxx, 898 + ln, P("#06070C", 0.92, stroke=8))
            c.restore()
        c.restore()
        c.restore()
        self.foot(c)

    def ui_leg(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "tag", T["still"] - 0.2, self.duration + 1, accent=HILITE, size=40)
        self.label(385, 880, 195, 790, "grease", T["finds"] + 0.3, self.duration + 1, accent=RED, size=36)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.whirr(3.2, 120.0, 150.0, 20), -26)]
        ev += [(0.2 + 0.34 * i, sfx.tick(), -26) for i in range(12)]
        ev += [(T["n98"], sfx.pop(21), -4), (T["n98"] + 0.05, sfx.ding(), -9)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["scrape"], sfx.sizzle(0.9, 25), -12),
               (T["how1"], sfx.womp(), -10), (T["how1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["rollers"], sfx.pop(26), -5), (T["pushes"], sfx.thunk(27), -8), (T["turns"], sfx.click(28), -8),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, False, 29), -6), (T["loop"], sfx.pop(30), -7),
               (T["how2"], sfx.womp(), -10), (T["how2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["tool"], sfx.clank(300.0, 0.4, 31), -8), (T["pin"], sfx.thud(0.3, 32), -4), (T["pin"] + 0.05, sfx.snap(33), -8),
               (T["quick"], sfx.pop(34), -5), (T["clicks"], sfx.lock_click(35), -4), (T["clicks"] + 0.1, sfx.pop(36), -6),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 37), -6), (T["longer"], sfx.creak(0.8, 38), -12),
               (T["rubber"], sfx.pop(39), -6), (T["why3"], sfx.womp(), -10), (T["why3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["pins"], sfx.sizzle(0.6, 40), -14), (T["thinner"], sfx.pop(41), -6), (T["apart"], sfx.thunk(42), -6),
               (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 43), -6), (T["wide"], sfx.pop(44), -6),
               (T["rubs"], sfx.sizzle(0.7, 45), -10), (T["then"], sfx.womp(), -10), (T["then"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["more"], sfx.riser(0.9, 46), -14), (T["thin4"], sfx.snap(47), -8), (T["thirteen"], sfx.pop(48), -5),
               (T["pencil"], sfx.pop(49), -5), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["tooth5"], sfx.thunk(95), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6)]
        ev += [(T["s1"] + (T["s2"] - T["s1"] - 0.2) * i / 20.0, sfx.tick(), -22) for i in range(21)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s2"], sfx.whoosh(1.1, True, 97), -10),
               (T["s3"], sfx.pop(100), -3), (T["worn5"], sfx.thud(0.3, 103), -6), (T["worn5"] + 0.1, sfx.womp(), -10)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 104), -6), (T["still"], sfx.beep(1500.0, 0.08), -9),
               (T["finds"], sfx.thud(0.25, 105), -6), (T["trouser"], sfx.womp(), -8)]
        return ev


NAME = "bikechain"
EPISODE = BikeChain
