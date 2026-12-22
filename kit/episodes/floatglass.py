"""Episode 117 - float glass, every window floated on melted tin (molten glass at about 1,100 C pours onto a bath of
liquid tin, spreads flat by itself and leaves as a solid ribbon; before it, plate glass was ground and polished and
about a fifth of it went away as sand; nitrogen and hydrogen over the tin stop the dross; a long annealing lehr cools
it slowly; Alastair Pilkington's team, 1952-1959; plants run nonstop for 11 to 15 years; Pilkington, Wikipedia,
IEEE Spectrum Mar 2022).  v2 look.

Sets: window (hook: a window at sunset, the camera flies into the glass and lands on the glowing ribbon on the tin;
cta; stat; closer: a big window in front of the float line's glow, for the cover), old (break1: an old wavy window,
the view behind it bent; fix1: grinding wheels and polishers on a glass plate; break2: a pile of sand grows: a fifth of
the glass), bath (fix2: from above, hot glass pours onto the tin and spreads flat by itself; break3: grey crust spots
on the tin stick to the glass; fix3: a gas blanket over the bath, the spots gone), lehr (break4: a cold blast, the
glass cracks under the cutter; fix4: a long warm tunnel, clean sheets come out), float (reveal: a cut through the
bath, glass on tin, a scale: tin three times heavier), tag (someone walks into a glass door).
Everything is drawn in screen space; captions sit at y 1330, so the pictures stay above y 1240.
"""
from v2_base import *  # noqa: F401,F403

TIN = ("#B4BFCC", "#8C99A8", "#5F6B7A")
HOT = ("#FFC57A", "#F2913A", "#D2541A")
COOL = "#7FB3C4"
SKIN = ("#E8B48A", "#C68E62", "#A8754E")
BX0, BX1, BY0, BY1 = 230, 850, 400, 1180            # the tin bath from above (the glass flows down the frame)


def lerp_col(a, b, k):
    return mix(a, b, clamp(k))


def factory_bg(c, glow=1.0):
    vrect(c, 0, 0, W, 1250, ["#120B10", "#1D1320", "#0C0A12"], [0.0, 0.5, 1.0])
    for k in range(7):                                  # roof beams
        x = 60 + k * 160
        c.drawLine(x, 0, x + 80, 300, P("#2A2030", 0.8, stroke=10))
    add_glow(c, 540, 420, 520, "#FF8A3D", 0.16 * glow)


def ribbon_x(y, spread):
    """Half width of the glass ribbon at screen y (top view): a thin stream at the spout that spreads out."""
    u = clamp((y - BY0) / 260)
    return lerp(26, 230, e_out(u) * spread)


def bath_top(c, t, spread=1.0, pour=1.0, dross=0.0, blanket=0.0, flow=1.0):
    """The float bath from above. spread 0..1 how far the glass has spread; pour 0..1 how far down the ribbon reaches;
    dross 0..1 grey crust spots; blanket 0..1 the gas blanket over it."""
    factory_bg(c, 1.0)
    c.drawRRect(rr(BX0 - 40, BY0 - 40, BX1 - BX0 + 80, BY1 - BY0 + 70, 30), P("#3A3442"))          # the bath's walls
    c.drawRRect(rr(BX0, BY0, BX1 - BX0, BY1 - BY0, 18), lin_paint(BX0, 0, BX1, 0, [TIN[2], TIN[0], TIN[1], TIN[2]]))
    for k in range(9):                                  # reflections on the liquid tin
        y = BY0 + 40 + ((k * 90 + t * 40 * flow) % (BY1 - BY0 - 60))
        c.drawLine(BX0 + 30, y, BX1 - 30, y + 6, P("#FFFFFF", 0.16, stroke=6))
    # the furnace lip at the top
    c.drawRRect(rr(400, BY0 - 150, 280, 120, 24), P("#4A2A22"))
    add_glow(c, 540, BY0 - 60, 160, "#FF7A2A", 0.9)
    c.drawRRect(rr(470, BY0 - 70, 140, 80, 16), P(HOT[1]))
    yend = lerp(BY0, BY1, clamp(pour))
    if yend > BY0 + 4:
        p = skia.Path()
        ys = list(range(BY0, int(yend) + 1, 10))
        p.moveTo(540 - ribbon_x(ys[0], spread), ys[0])
        for y in ys:
            p.lineTo(540 - ribbon_x(y, spread), y)
        for y in reversed(ys):
            p.lineTo(540 + ribbon_x(y, spread), y)
        p.close()
        c.drawPath(p, lin_paint(0, BY0, 0, BY1, [HOT[1], "#E08A3C", "#B9A27E", COOL], [0.0, 0.25, 0.6, 1.0]))
        add_glow(c, 540, BY0 + 120, 200, "#FF9A4D", 0.22)
        for k in range(6):                              # it moves down the bath
            y = BY0 + 60 + ((k * 130 + t * 90 * flow) % max(20, (yend - BY0 - 60)))
            c.drawLine(540 - ribbon_x(y, spread) + 20, y, 540 + ribbon_x(y, spread) - 20, y, P("#FFFFFF", 0.12, stroke=4))
    if dross > 0:                                       # grey crust on the tin, sticking to the glass
        rng = random.Random(9)
        for i in range(26):
            x = rng.uniform(BX0 + 20, BX1 - 20)
            y = BY0 + 80 + ((rng.uniform(0, 700) + t * 90 * flow) % (BY1 - BY0 - 100))
            r = rng.uniform(10, 26) * clamp(dross * 2 - i / 26)
            if r > 1:
                c.drawCircle(x, y, r, P("#4B5563", 0.9))
                c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.4, P("#6B7280", 0.9))
    if blanket > 0:                                     # the gas blanket: nitrogen and hydrogen, no air
        c.drawRRect(rr(BX0 - 60, BY0 - 60, BX1 - BX0 + 120, BY1 - BY0 + 100, 40), P("#60A5FA", 0.18 * blanket))
        c.drawRRect(rr(BX0 - 60, BY0 - 60, BX1 - BX0 + 120, BY1 - BY0 + 100, 40), P("#93C5FD", 0.8 * blanket, stroke=6))
        rng = random.Random(4)
        for i in range(30):
            x = rng.uniform(BX0 - 40, BX1 + 40)
            y = BY1 + 20 - ((rng.uniform(0, 800) + t * 70) % (BY1 - BY0 + 40))
            c.drawCircle(x, y, rng.uniform(5, 10), P("#BFDBFE", 0.5 * blanket, stroke=2))
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#0C0A12", "#050407"]))


def window_scene(c, t, glow=0.0, wavy=0.0, x0=190, y0=260, w=700, h=860, sun_k=1.0):
    """A window in a wall at sunset: the view through the glass (bent when wavy > 0), the frame and reflections."""
    vrect(c, 0, 0, W, 1250, ["#7E6C5A", "#5E5044"])                                    # the wall
    c.save()
    c.clipRect(R(x0, y0, w, h))
    vrect(c, x0, y0, w, h, ["#2B3A75", "#7C5A9A", "#F2A65A"], [0.0, 0.55, 1.0])
    c.drawCircle(x0 + w * 0.7, y0 + h * 0.62, 60, P("#FFE08A", sun_k))
    add_glow(c, x0 + w * 0.7, y0 + h * 0.62, 160, "#FFD27A", 0.6 * sun_k)
    for i in range(7):                                  # houses and a palm in the view, bent by wavy glass
        bx = x0 + 30 + i * 100
        bh = 120 + (i * 53) % 140
        p = skia.Path()
        top = y0 + h - bh
        p.moveTo(bx, y0 + h)
        steps = 12
        for j in range(steps + 1):
            yy = lerp(y0 + h, top, j / steps)
            p.lineTo(bx + math.sin(yy * 0.05 + t * 1.5) * 18 * wavy, yy)
        for j in range(steps + 1):
            yy = lerp(top, y0 + h, j / steps)
            p.lineTo(bx + 80 + math.sin(yy * 0.05 + t * 1.5 + 0.7) * 18 * wavy, yy)
        p.close()
        c.drawPath(p, P(["#3A2E5A", "#4A3868", "#2E2550"][i % 3]))
    if wavy > 0:
        for j in range(14):
            yy = y0 + j * h / 14
            pth = skia.Path()
            pth.moveTo(x0, yy)
            for xx in range(int(x0), int(x0 + w) + 20, 20):
                pth.lineTo(xx, yy + math.sin(xx * 0.03 + j) * 10 * wavy)
            c.drawPath(pth, P("#FFFFFF", 0.18 * wavy, stroke=3))
    c.restore()
    c.drawLine(x0 + w * 0.15, y0 + 40, x0 + w * 0.45, y0 + h * 0.45, P("#FFFFFF", 0.14, stroke=26))       # reflections
    c.drawLine(x0 + w * 0.3, y0 + 40, x0 + w * 0.55, y0 + h * 0.32, P("#FFFFFF", 0.09, stroke=12))
    c.drawRect(R(x0 - 26, y0 - 26, w + 52, h + 52), P("#CFC6B6", 1, stroke=34))
    c.drawLine(x0 + w / 2, y0, x0 + w / 2, y0 + h, P("#CFC6B6", 1, stroke=20))
    c.drawRect(R(x0 - 50, y0 + h + 20, w + 100, 34), P("#9C8C76"))                                      # the sill
    if glow > 0:
        add_glow(c, x0 + w / 2, y0 + h / 2, 500, "#FF9A4D", 0.25 * glow)
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#2A2420", "#0C0A09"]))


def grinder(c, t, x, y, r, spin=1.0, a=1.0):
    if a <= 0:
        return
    c.drawCircle(x, y, r, P("#6B7280", a))
    c.drawCircle(x, y, r * 0.8, P("#9CA3AF", a))
    for k in range(8):
        ang = t * 9 * spin + k * math.pi / 4
        c.drawLine(x, y, x + math.cos(ang) * r * 0.8, y + math.sin(ang) * r * 0.8, P("#4B5563", a, stroke=6))
    c.drawCircle(x, y, 16, P("#374151", a))


def side_line(c, t, lehr=0.0, crack=0.0, cold=0.0, sheets=0.0, cut=0.0):
    """The ribbon leaving the bath in side view: rollers, the lehr tunnel (lehr 0..1), cracks, a cold blast and the
    cut sheets stacked at the end."""
    factory_bg(c, 0.6)
    gy = 900
    c.drawRect(R(0, gy + 40, W, 1250 - gy - 40), P("#1A1520"))
    for k in range(18):                                 # rollers
        x = 20 + k * 60
        c.drawCircle(x, gy + 22, 18, P("#475569"))
        c.drawLine(x, gy + 22, x + math.cos(t * 6 + k) * 16, gy + 22 + math.sin(t * 6 + k) * 16, P("#94A3B8", 1, stroke=3))
    c.drawRect(R(0, gy - 8, W, 12), lin_paint(0, 0, W, 0, [HOT[1], "#FFD9A0", COOL, COOL], [0.0, 0.3, 0.6, 1.0]))
    if lehr > 0:                                        # the long warm tunnel
        k = e_out(clamp(lehr))
        c.drawRRect(rr(60, gy - 200, 760 * k, 210, 30), lin_paint(60, 0, 820, 0, ["#7C2D12", "#9A3412", "#334155", "#1E293B"],
                                                                     [0.0, 0.3, 0.75, 1.0]))
        for j in range(int(12 * k)):
            x = 90 + j * 60
            add_glow(c, x, gy - 100, 40, "#FF9A4D", 0.35 * (1 - j / 12))
        c.drawRRect(rr(60, gy - 200, 760 * k, 210, 30), P("#FDBA74", 0.6, stroke=5))
    if cold > 0:                                        # a cold blast
        for j in range(6):
            u = (t * 1.4 + j / 6) % 1.0
            x = 200 + j * 110
            c.drawLine(x, 300 + u * 500, x, 360 + u * 500, P("#93C5FD", 0.7 * cold, stroke=8))
    # the cutter wheel
    cx = 900
    c.drawRect(R(cx - 8, gy - 260, 16, 200), P("#64748B"))
    c.drawCircle(cx, gy - 40 - 20 * cut, 26, P("#CBD5E1"))
    if crack > 0:
        rng = random.Random(7)
        for j in range(5):
            x = cx - 40 - j * 60
            pts = [(x, gy - 8)]
            for q in range(4):
                pts.append((pts[-1][0] + rng.uniform(-26, 26), pts[-1][1] + 4))
            for a_, b_ in zip(pts, pts[1:]):
                c.drawLine(a_[0], a_[1] - 6, b_[0], b_[1] - 6, P("#FFFFFF", crack, stroke=3))
            c.drawLine(x, gy - 30, x + rng.uniform(-30, 30), gy + 20, P("#FFFFFF", crack, stroke=3))
        add_glow(c, cx - 150, gy - 10, 200, WARN, 0.35 * crack)
    if sheets > 0:                                      # clean sheets stacked
        for j in range(int(5 * sheets) + 1):
            y = 1150 - j * 24
            c.drawRRect(rr(820, y, 220, 18, 4), P(COOL, 0.85))
            c.drawLine(830, y + 4, 1020, y + 4, P("#FFFFFF", 0.6, stroke=2))
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#0C0A12", "#050407"]))


def glass_door(c, t, bonk=0.0, walk=0.0, uncle=False):
    vrect(c, 0, 0, W, 1250, ["#8E9CB0", "#73829A"])
    c.drawRect(R(0, 1060, W, 190), P("#5E6B7E"))
    for k in range(6):
        c.drawLine(0, 1060 + k * 34, W, 1060 + k * 34, P("#4B5768", 0.6, stroke=2))
    if uncle:                                           # a mall: shop fronts behind the door
        for i in range(4):
            c.drawRect(R(40 + i * 260, 300, 220, 500), P(["#FCA5A5", "#93C5FD", "#FDE68A", "#86EFAC"][i], 0.5))
    else:
        for i in range(3):
            c.drawRect(R(80 + i * 330, 380, 250, 420), P(["#94A3B8", "#A5B4FC", "#99F6E4"][i], 0.45))
    c.drawRect(R(560, 240, 18, 820), P("#64748B"))                                  # the door frame and the almost
    c.drawRect(R(560, 240, 400, 18), P("#64748B"))                                  # invisible glass
    c.drawRect(R(578, 258, 382, 802), P("#DFF3FA", 0.18))
    c.drawLine(640, 320, 760, 520, P("#FFFFFF", 0.5, stroke=10))
    x = lerp(160, 520, e_in(clamp(walk))) - 40 * e_out(clamp(bonk))
    person(c, x, 1060, 460, "#0EA5E9" if not uncle else "#E5E7EB", t, pose="walk" if bonk <= 0 else "duck", face=1,
           skin=SKIN[1], hair="#141414")
    if bonk > 0:
        for j in range(5):                                                         # stars
            ang = t * 4 + j * 1.26
            sx, sy = x + math.cos(ang) * 90, 680 + math.sin(ang) * 30
            c.drawCircle(sx, sy, 12, P(HILITE, bonk))
        add_glow(c, 572, 700, 90, "#FFFFFF", 0.6 * bonk)


class FloatGlass(EpisodeV2):
    BUILD_NO = 117
    FIRST_SET = "window"
    CLEAR = "#050407"
    STAT_Y = 1050
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "FLOAT GLASS", "ar_sa": "زجاج الشبابيك"}
    EMPH = {"en": ["WINDOW", "FLOATED", "MELTED", "METAL", "WAVY", "SINK", "GROUND", "POLISHED", "FIFTH", "SAND",
                   "PILKINGTON", "TIN", "SPREAD", "FLAT", "CRUSTY", "STICKS", "BLANKET", "GAS", "AIR", "FAST", "CRACKS",
                   "SLOWLY", "TUNNEL", "FOLLOW", "BAHRAIN", "THREE", "HEAVIER", "FLOATS", "ELEVEN", "SEVEN", "TEN",
                   "NONSTOP", "CONGRATS", "YOURSELF", "INVISIBLE", "DOOR"],
            "ar_sa": ["شباك", "طافي", "معدن", "ذايب", "متموّج", "يغرق", "يحكّونه", "ويلمّعونه", "عشرين", "رمل",
                      "قصدير", "وانفرد", "مستوي", "يصدّي", "يلصق", "ببطانية", "غاز", "هوا", "بسرعة", "ينكسر", "شوي",
                      "نفق", "متابعة", "للبحرين", "أثقل", "بثلاث", "يطفو", "ألف", "سبع", "عشر", "مبروك", "بيدك",
                      "صافي", "باب", "المول"]}
    KEYS = {"ar_sa": {
        ("hook", "WINDOW"): "شباك", ("hook", "FLOATED"): "طافي", ("hook", "METAL"): "معدن",
        ("break1", "WAVY"): "متموّج", ("break1", "SINK"): "يغرق",
        ("fix1", "GROUND"): "يحكّونه", ("fix1", "POLISHED"): "ويلمّعونه",
        ("break2", "THREW"): "يضيّع", ("break2", "FIFTH"): "عشرين", ("break2", "SAND"): "رمل",
        ("fix2", "POURED"): "صبّ", ("fix2", "TIN"): "قصدير", ("fix2", "SPREAD"): "وانفرد",
        ("break3", "CRUSTY"): "يصدّي", ("break3", "STICKS"): "يلصق",
        ("fix3", "BLANKET"): "ببطانية", ("fix3", "GAS"): "غاز", ("fix3", "AIR"): "هوا",
        ("break4", "FAST"): "بسرعة", ("break4", "CRACKS"): "ينكسر",
        ("fix4", "SLOWLY"): "شوي", ("fix4", "TUNNEL"): "نفق",
        ("cta", "FOLLOW"): "متابعة", ("cta", "BAHRAIN"): "للبحرين",
        ("reveal", "ANSWER"): "الجواب", ("reveal", "THREE"): "بثلاث", ("reveal", "HEAVIER"): "أثقل",
        ("reveal", "FLOATS"): "يطفو",
        ("stat", "ELEVEN"): "ألف", ("stat", "SEVEN"): "سبع", ("stat", "TEN"): "عشر",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "INVISIBLE"): "صافي", ("tag", "WALKED"): "دخل", ("tag", "DOOR"): "باب"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a road over the sea"),
                   "stat": [("1,100°C", "HOT GLASS"), ("7 YEARS", "OF TRYING"), ("10+ YEARS", "NONSTOP")],
                   "L": {"floated": "FLOATED ON MELTED METAL", "wavy": "OLD GLASS: WAVY!", "sink": "WHY DOESN'T IT SINK?",
                         "ground": "GROUND FLAT...", "polished": "...AND POLISHED", "fifth": "1/5 OF THE GLASS: SAND!",
                         "tin": "POURED ON MELTED TIN", "spread": "IT SPREADS FLAT BY ITSELF", "crusty": "CRUST STICKS TO IT!",
                         "blanket": "A BLANKET OF GAS", "air": "NO AIR ALLOWED", "cracks": "TOO FAST: IT CRACKS!",
                         "tunnel": "A LONG, WARM TUNNEL", "heavier": "TIN: ~3x HEAVIER", "floats": "SO GLASS FLOATS",
                         "name": "FLOAT GLASS", "invisible": "SO CLEAR IT'S INVISIBLE", "door": "BONK!"}},
            "ar_sa": {"follow": ("تابعني", "الجاي: طريق فوق البحر"),
                      "stat": [("1100", "درجة"), ("7", "سنين محاولات"), ("10+", "سنين بدون وقفة")],
                      "L": {"floated": "طافي على معدن ذايب", "wavy": "زجاج زمان: متموّج!", "sink": "ليش ما يغرق؟",
                            "ground": "يحكّونه...", "polished": "...ويلمّعونه", "fifth": "عشرين بالمية تروح رمل!",
                            "tin": "ينصب على قصدير ذايب", "spread": "ينفرد مستوي لحاله", "crusty": "الصدا يلصق فيه!",
                            "blanket": "بطانية غاز", "air": "ولا ذرة هوا", "cracks": "برد بسرعة: انكسر!",
                            "tunnel": "نفق طويل ودافي", "heavier": "القصدير أثقل بثلاث مرات", "floats": "فالزجاج يطفو",
                            "name": "زجاج الشبابيك", "invisible": "صافي لدرجة ما تشوفه", "door": "طاخ!"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "window": ("hook", "WINDOW", 0.3), "floated": ("hook", "FLOATED", 0.7), "metal": ("hook", "METAL", 0.9),
            "wavy": ("break1", "WAVY", 0.3), "sink": ("break1", "SINK", 0.9),
            "ground": ("fix1", "GROUND", 0.3), "polished": ("fix1", "POLISHED", 0.7),
            "threw": ("break2", "THREW", 0.25), "fifth": ("break2", "FIFTH", 0.5), "sand": ("break2", "SAND", 0.9),
            "poured": ("fix2", "POURED", 0.35), "tin": ("fix2", "TIN", 0.6), "spread": ("fix2", "SPREAD", 0.85),
            "crusty": ("break3", "CRUSTY", 0.35), "sticks": ("break3", "STICKS", 0.8),
            "blanket": ("fix3", "BLANKET", 0.3), "gas": ("fix3", "GAS", 0.5), "air": ("fix3", "AIR", 0.85),
            "fast": ("break4", "FAST", 0.4), "cracks": ("break4", "CRACKS", 0.9),
            "slowly": ("fix4", "SLOWLY", 0.3), "tunnel": ("fix4", "TUNNEL", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "bahrain": ("cta", "BAHRAIN", 0.9),
            "answer": ("reveal", "ANSWER", 0.05), "three": ("reveal", "THREE", 0.35), "heavier": ("reveal", "HEAVIER", 0.5),
            "floats": ("reveal", "FLOATS", 0.9),
            "s1": ("stat", "ELEVEN", 0.05), "s2": ("stat", "SEVEN", 0.35), "s3": ("stat", "TEN", 0.75),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_inv": ("tag", "INVISIBLE", 0.2), "t_walked": ("tag", "WALKED", 0.65), "t_door": ("tag", "DOOR", 0.9)})
        T["wavy1"] = max(T["wavy"], s("break1") + 0.3)
        T["pol1"] = max(T["polished"], T["ground"] + 0.4)
        T["sand1"] = max(T["sand"], T["fifth"] + 0.3)
        T["spread1"] = max(T["spread"], T["tin"] + 0.4)
        T["stick1"] = max(T["sticks"], T["crusty"] + 0.4)
        T["air1"] = max(T["air"], T["gas"] + 0.4)
        T["crack1"] = max(T["cracks"], T["fast"] + 0.3)
        T["tun1"] = max(T["tunnel"], T["slowly"] + 0.4)
        self.cut(s("break1") - 0.12, "old", 1)
        self.cut(s("fix2") - 0.12, "bath", -1)
        self.cut(s("break4") - 0.12, "lehr", 1)
        self.cut(s("cta") - 0.12, "bath", -1)
        self.cut(s("reveal") - 0.12, "float", 1)
        self.cut(s("stat") - 0.12, "bath", -1)
        self.cut(s("closer") - 0.12, "window", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["wavy1"], T["pol1"]), (T["sand1"], T["spread1"]), (T["stick1"], T["air1"]), (T["crack1"], T["tun1"])]
        self.shakes = [(T["floated"], 0.3, 4), (T["wavy1"], 0.3, 5), (T["sand1"], 0.3, 5), (T["spread1"], 0.25, 4),
                       (T["stick1"], 0.3, 5), (T["crack1"], 0.4, 8), (T["floats"], 0.3, 4), (s("closer") + 0.2, 0.35, 6),
                       (T["t_door"], 0.4, 9)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#120B10", "#241826"])

    # ------------------------------------------------------------------ set: window (hook, closer)
    def draw_window(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "hook":
            tz = T["floated"] - 0.25
            if t < tz:                                  # fly into the window
                z = lerp(1.0, 3.2, e_in(prog(t, T["window"] - 0.3, tz)))
                c.save()
                c.translate(540, 690)
                c.scale(z, z)
                c.translate(-540, -690)
                window_scene(c, t)
                c.restore()
                c.drawRect(R(0, 0, W, H), P("#FF9A4D", 0.6 * prog(t, tz - 0.35, tz)))
            else:                                       # ...and land on the glowing glass on the tin
                z = lerp(1.7, 1.0, e_out(prog(t, tz, T["metal"] + 0.6)))
                c.save()
                c.translate(540, 700)
                c.scale(z, z)
                c.translate(-540, -560)
                bath_top(c, t)
                c.restore()
                c.drawRect(R(0, 0, W, H), P("#FFD9A0", 0.6 * (1 - prog(t, tz, tz + 0.3))))
                c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#0C0A12", "#050407"]))
        else:                                           # closer: a big window, the float line glowing behind it
            window_scene(c, t, glow=1.0, x0=170, y0=250, w=740, h=880)

    def ui_window(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 290, "floated", T["floated"] - 0.1, s("break1") + 0.1, accent=HILITE, size=52)
        else:
            self.chip(540, 290, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=60)

    # ------------------------------------------------------------------ set: old (break1, fix1, break2)
    def draw_old(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "break1":
            window_scene(c, t, wavy=prog(t, s("break1"), T["wavy1"] + 0.3), sun_k=0.6)
            return
        vrect(c, 0, 0, W, 1250, ["#2A2B33", "#3A3B45"])
        c.drawRect(R(0, 900, W, 350), P("#24252C"))
        c.drawRect(R(120, 860, 840, 40), P("#5B5F6B"))                    # the table
        c.drawRect(R(160, 830, 760, 30), P(COOL, 0.75))                   # the glass plate
        c.drawLine(180, 836, 900, 836, P("#FFFFFF", 0.5, stroke=3))
        if ph == "fix1":
            g = prog(t, T["ground"] - 0.3, T["ground"] + 0.2)
            pol = prog(t, T["polished"] - 0.3, T["polished"] + 0.2)
            for i, x in enumerate((300, 540, 780)):
                grinder(c, t, x, 760, 70, a=g if i != 2 else max(g, pol))
                c.drawRect(R(x - 6, 440, 12, 250), P("#6B7280", g))
            c.drawRect(R(200, 430, 680, 24), P("#4B5563", g))
            if pol > 0:                                 # the shine sweeps along the plate
                x = lerp(160, 920, (t * 0.7) % 1.0)
                add_glow(c, x, 840, 90, "#FFFFFF", 0.6 * pol)
            for k in range(14):                         # dust
                u = (t * 1.3 + k / 14) % 1.0
                c.drawCircle(220 + k * 50, 820 - u * 120, 4, P("#E5E7EB", 0.5 * g * (1 - u)))
        else:
            for i, x in enumerate((300, 540, 780)):
                grinder(c, t, x, 760, 70)
                c.drawRect(R(x - 6, 440, 12, 250), P("#6B7280"))
            c.drawRect(R(200, 430, 680, 24), P("#4B5563"))
            k = e_out(prog(t, T["threw"] - 0.3, T["sand1"] + 0.4))   # the sand pile grows
            p = skia.Path()
            p.moveTo(560 - 360 * k, 1180)
            p.quadTo(560, 1180 - 260 * k, 560 + 360 * k, 1180)
            p.close()
            c.drawPath(p, lin_paint(0, 900, 0, 1180, ["#E8D5A8", "#B89B66"]))
            for j in range(10):
                u = (t * 1.6 + j / 10) % 1.0
                c.drawCircle(300 + j * 50, 880 + u * 260, 4, P("#E8D5A8", 0.7 * k))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#18181D", "#07070A"]))

    def ui_old(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 290, "wavy", T["wavy"] - 0.2, T["sink"] - 0.4, accent=WARN, size=58)
            self.chip(540, 290, "sink", T["sink"] - 0.4, s("fix1") - 0.1, accent=HILITE, size=54)
            self.badge("alert", T["wavy1"], s("fix1") - 0.2, x=160, y=470)
            self.red(T["wavy1"], 1.2)
        elif ph == "fix1":
            self.chip(540, 290, "ground", T["ground"] - 0.2, T["polished"] - 0.3, accent="#CBD5E1", size=58)
            self.chip(540, 290, "polished", T["polished"] - 0.3, s("break2") - 0.15, accent=GOOD, size=58)
            self.badge("check", T["pol1"], s("break2") - 0.15, x=160, y=470)
        else:
            self.chip(540, 290, "fifth", T["fifth"] - 0.3, s("fix2") - 0.15, accent=WARN, size=52)
            self.badge("alert", T["sand1"], s("fix2") - 0.2, x=160, y=470)
            self.red(T["sand1"], 1.2)

    # ------------------------------------------------------------------ set: bath (fix2, break3, fix3, cta, stat)
    def draw_bath(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "fix2":
            pour = e_io(prog(t, T["poured"] - 0.3, T["spread1"] + 0.6))
            spread = e_out(prog(t, T["tin"], T["spread1"] + 0.4))
            bath_top(c, t, spread=max(0.12, spread), pour=pour)
        elif ph == "break3":
            bath_top(c, t, dross=prog(t, T["crusty"] - 0.3, T["stick1"] + 0.3))
        elif ph == "fix3":
            bl = prog(t, T["blanket"] - 0.3, T["gas"] + 0.2)
            bath_top(c, t, dross=1 - prog(t, T["gas"], T["air1"] + 0.3), blanket=bl)
        else:
            bath_top(c, t)

    def ui_bath(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.chip(540, 290, "tin", T["poured"] - 0.2, T["spread"] - 0.3, accent="#CBD5E1", size=56)
            self.chip(540, 290, "spread", T["spread"] - 0.3, s("break3") - 0.15, accent=GOOD, size=54)
            self.badge("check", T["spread1"], s("break3") - 0.15, x=160, y=470)
        elif ph == "break3":
            self.chip(540, 290, "crusty", T["crusty"] - 0.2, s("fix3") - 0.15, accent=WARN, size=56)
            self.badge("alert", T["stick1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["stick1"], 1.2)
        elif ph == "fix3":
            self.chip(540, 290, "blanket", T["blanket"] - 0.2, T["air"] - 0.3, accent="#93C5FD", size=58)
            self.chip(540, 290, "air", T["air"] - 0.3, s("break4") - 0.15, accent=GOOD, size=58)
            self.badge("check", T["air1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: lehr (break4, fix4)
    def draw_lehr(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "break4":
            side_line(c, t, cold=prog(t, T["fast"] - 0.4, T["fast"]), crack=prog(t, T["crack1"] - 0.2, T["crack1"]),
                      cut=prog(t, T["crack1"] - 0.4, T["crack1"]))
        else:
            side_line(c, t, lehr=prog(t, T["slowly"] - 0.4, T["tun1"]), sheets=prog(t, T["tun1"], self.tl.e("fix4")),
                      cut=abs(math.sin(t * 3)))

    def ui_lehr(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 290, "cracks", T["fast"] - 0.2, s("fix4") - 0.15, accent=WARN, size=56)
            self.badge("alert", T["crack1"], s("fix4") - 0.2, x=160, y=470)
            self.red(T["crack1"], 1.4)
        else:
            self.chip(540, 290, "tunnel", T["slowly"] - 0.2, s("cta") - 0.15, accent=GOOD, size=56)
            self.badge("check", T["tun1"], s("cta") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: float (reveal)
    def draw_float(self, c, t):
        T, s = self.T, self.tl.s
        factory_bg(c, 0.5)
        x0, x1, ytop = 120, 960, 520                     # a cut through the bath: glass floating on tin
        c.drawRect(R(x0 - 30, ytop - 20, x1 - x0 + 60, 360), P("#3A3442"))
        c.drawRect(R(x0, ytop + 70, x1 - x0, 240), lin_paint(0, ytop + 70, 0, ytop + 310, [TIN[0], TIN[2]]))
        bob = math.sin(t * 2.5) * 4
        c.drawRect(R(x0, ytop + 30 + bob, x1 - x0, 42), lin_paint(x0, 0, x1, 0, [HOT[1], "#C9A27A", COOL]))
        k = prog(t, T["three"] - 0.4, T["heavier"] + 0.3)      # the scale: tin three times heavier
        if k > 0:
            cx, cy = 540, 1010
            tilt = 14 * e_out(prog(t, T["heavier"] - 0.2, T["heavier"] + 0.5))
            c.drawPath(_tri(cx, cy + 150, 60), P("#94A3B8", k))
            c.save()
            c.translate(cx, cy)
            c.rotate(-tilt)
            c.drawRRect(rr(-330, -8, 660, 16, 6), P("#CBD5E1", k))
            c.drawRect(R(-330, -96, 100, 88), lin_paint(0, -96, 0, -8, [TIN[0], TIN[2]], a=k))     # a block of tin
            c.drawRect(R(230, -96, 100, 88), P(COOL, 0.8 * k))                                     # the same block of glass
            c.restore()
        f = prog(t, T["floats"] - 0.3, T["floats"] + 0.2)
        if f > 0:
            for d in (-1, 1):
                x = 540 + d * 260
                c.drawLine(x, ytop + 120, x, ytop + 60, P(GOOD, f, stroke=8))
                c.drawLine(x, ytop + 60, x - 16, ytop + 80, P(GOOD, f, stroke=8))
                c.drawLine(x, ytop + 60, x + 16, ytop + 80, P(GOOD, f, stroke=8))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#0C0A12", "#050407"]))

    def ui_float(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 290, "heavier", T["three"] - 0.3, T["floats"] - 0.3, accent=HILITE, size=52)
        self.chip(540, 290, "floats", T["floats"] - 0.3, s("stat") - 0.15, accent=GOOD, size=60)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        glass_door(c, t, bonk=prog(t, T["t_door"] - 0.15, T["t_door"]), walk=prog(t, T["t_inv"], T["t_door"] - 0.15),
                   uncle=self.rtl)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1500, ["#2A2E36", "#0A0B0E"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 290, "invisible", T["t_inv"] - 0.2, T["t_door"] - 0.1, accent=HILITE, size=52)
        self.chip(540, 290, "door", T["t_door"] - 0.1, self.duration + 1, accent=WARN, size=72)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.whoosh(0.6, False, 61), -14), (0.05, sfx.hum(3.0, 90.0), -20), (T["window"], sfx.tick(), -8),
              (T["floated"] - 0.3, sfx.whoosh(0.6, True, 62), -8), (T["floated"], sfx.sizzle(0.8, 63), -12),
              (T["metal"], sfx.ding(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["wavy1"], sfx.womp(), -10),
               (T["wavy1"] + 0.3, sfx.alarm(3, 820.0), -14), (T["sink"], sfx.tick(), -6)]
        ev += [(T["ground"], sfx.whirr(1.4, 120.0, 180.0, 65), -12), (T["pol1"], sfx.sparkle(0.8, 10, 66), -8),
               (T["pol1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["threw"], sfx.hiss(1.0, 67), -12), (T["sand1"], sfx.thud(0.5, 68), -8), (T["sand1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 69), -6), (T["poured"], sfx.sizzle(1.0, 70), -10),
               (T["spread1"], sfx.ding(), -8), (T["spread1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["crusty"], sfx.sizzle(0.6, 71), -10), (T["stick1"], sfx.thunk(72), -8), (T["stick1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["blanket"], sfx.hiss(0.9, 73), -10), (T["air1"], sfx.ding(), -8),
               (T["air1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 74), -6), (T["fast"], sfx.hiss(0.6, 75), -10),
               (T["crack1"], sfx.snap(76), -2), (T["crack1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["slowly"], sfx.hum(1.6, 110.0), -16), (T["tun1"], sfx.ding(), -8), (T["tun1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["heavier"], sfx.thunk(95), -6),
               (T["floats"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_door"], sfx.thud(0.4, 105), -2),
               (T["t_door"] + 0.15, sfx.womp(), -8)]
        return ev


def _tri(x, y, h):
    p = skia.Path()
    p.moveTo(x, y - h - 6)
    p.lineTo(x - h * 0.8, y)
    p.lineTo(x + h * 0.8, y)
    p.close()
    return p


NAME = "floatglass"
EPISODE = FloatGlass
