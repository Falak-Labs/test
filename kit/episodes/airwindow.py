"""Episode 119 - why airplane windows are round (the de Havilland Comet, the first jet airliner, had nearly square
windows; two Comets broke apart in the air in January and April 1954; the cabin of a jet is pumped up on every
flight and let down on landing, and metal stretched over and over tires and cracks (metal fatigue); at Farnborough a
whole Comet was put in a water tank and pumped up and down, because water cannot be squeezed, so a failure only leaks
instead of exploding; after 3,057 cycles, real and simulated, the cabin split open, the crack starting at the corner
of a window opening; a sharp corner gathers the stress, a rounded one spreads it; the Comet 4 came back with rounded
windows and flew the first transatlantic jet service on 4 October 1958; Wikipedia, FAA lessons learned, Smithsonian,
Engineers Ireland).  v2 look, look-3 finish.

Sets: sky (hook: a 1950s jet with nearly square windows in a sunset sky, a red crack from a window corner and the jet
splits like a diagram; cta; stat: the new jet with rounded windows over the Atlantic, London to New York), window
(break1: a square window and the question; closer: a round window from inside at sunset, for the cover), cabin (fix1:
a cut through the cabin up high, thin air outside, pumped air inside; break2: the cabin swells and shrinks, a paper
clip bent until it snaps), tank (fix2: the whole jet in a giant water tank, wings outside, a flight counter; break4:
it splits open; fix4: a lens on the window's sharp corner), burst (break3: a tube full of squeezed air bursts like a
bomb; fix3: the same tube under water just leaks), flow (reveal: the stretch flows around a square window and piles
up at its corners; around a round one it spreads out), tag (a window seat facing a wall).
"""
from v2_base import *  # noqa: F401,F403

SILVER = ("#E8EDF3", "#BCC5D1", "#8893A3")
LIVERY = "#1E3A8A"
WATER = ("#3FA7D6", "#1D6FA3", "#0E3F66")
SKIN = ("#E8B48A", "#C68E62", "#A8754E")


def jet(c, x, y, s, t, oval=False, split=0.0, crack=0.0, swell=0.0, a=1.0, wing=True, tilt=0.0, glow=0.0):
    """A 1950s jet airliner in side view (nose to the right), centre (x, y), scale s. oval: rounded windows (the
    Comet 4); split 0..1 breaks it in two like a diagram; crack 0..1 draws a red crack from a window corner;
    swell 0..1 puffs the cabin out."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    hh = 46 + 8 * swell

    def body():
        p = skia.Path()
        p.moveTo(-430, -28)
        p.cubicTo(-300, -hh, 200, -hh, 330, -hh + 2)
        p.cubicTo(400, -hh + 4, 440, -12, 446, 4)
        p.cubicTo(440, 26, 400, hh - 6, 320, hh)
        p.lineTo(-240, hh)
        p.cubicTo(-330, hh - 2, -400, 10, -440, -12)
        p.close()
        return p

    def draw_half(side):
        c.save()
        if side < 0:
            c.clipRect(R(-600, -400, 600 + 2, 800))
            c.translate(-70 * split, 30 * split)
            c.rotate(-8 * split)
        elif side > 0:
            c.clipRect(R(0, -400, 600, 800))
            c.translate(70 * split, -24 * split)
            c.rotate(10 * split)
        fin = skia.Path()
        fin.moveTo(-430, -26)
        fin.lineTo(-470, -150)
        fin.lineTo(-420, -150)
        fin.lineTo(-330, -40)
        fin.close()
        c.drawPath(fin, P(SILVER[1]))
        c.drawPath(fin, P(LIVERY, 0.9, stroke=6))
        if wing:
            wg = skia.Path()                                   # the far wing, then the near one, swept back
            wg.moveTo(-40, 18)
            wg.lineTo(-170, 120)
            wg.lineTo(-120, 124)
            wg.lineTo(60, 26)
            wg.close()
            c.drawPath(wg, P(SILVER[2]))
        b = body()
        c.drawPath(b, lin_paint(0, -hh, 0, hh, [SILVER[0], SILVER[1], SILVER[2]]))
        c.save()
        c.clipPath(b, skia.ClipOp.kIntersect, True)
        c.drawRect(R(-460, 6, 920, 10), P(LIVERY, 0.9))           # the cheat line
        c.drawRect(R(-460, -hh, 920, 14), P("#FFFFFF", 0.35))
        c.restore()
        c.drawPath(b, P("#5B6676", 0.8, stroke=3))
        for i in range(15):                                       # the windows
            wx = -290 + i * 40
            if oval:
                c.drawRRect(rr(wx - 9, -28, 18, 26, 9), P("#1E293B"))
                c.drawRRect(rr(wx - 6, -25, 6, 10, 3), P("#93C5FD", 0.6))
            else:
                c.drawRRect(rr(wx - 11, -26, 22, 22, 2), P("#1E293B"))
                c.drawRect(R(wx - 8, -23, 7, 8), P("#93C5FD", 0.6))
        c.drawPath(_cockpit(), P("#1E293B"))
        if wing:
            wg = skia.Path()
            wg.moveTo(-30, 22)
            wg.lineTo(-210, 150)
            wg.lineTo(-150, 156)
            wg.lineTo(90, 30)
            wg.close()
            c.drawPath(wg, lin_paint(0, 20, 0, 156, [SILVER[1], SILVER[2]]))
            c.drawRRect(rr(-50, 16, 120, 18, 8), P("#475569"))      # engine intakes in the wing root
        c.restore()

    draw_half(-1 if split > 0 else 0)
    if split > 0:
        draw_half(1)
    if crack > 0:                                                 # a red crack from a window corner
        x0, y0 = 51, -26
        pts = [(x0, y0)]
        rng = random.Random(4)
        for k in range(8):
            pts.append((pts[-1][0] + rng.uniform(-14, 14), pts[-1][1] - 6 - k * 0.5))
        for k in range(8):
            pts.append((pts[-1][0] + rng.uniform(-10, 10), pts[-1][1] + 13))
        n = int(len(pts) * clamp(crack))
        for p0, p1 in zip(pts[:n], pts[1:n + 1]):
            c.drawLine(p0[0], p0[1], p1[0], p1[1], P(WARN, 1, stroke=5))
        add_glow(c, x0, y0, 40, WARN, 0.7 * clamp(crack * 3))
    if glow > 0:
        add_glow(c, 0, 0, 500, "#FFFFFF", 0.15 * glow)
    if a < 1:
        c.restore()
    c.restore()


def _cockpit():
    p = skia.Path()
    p.moveTo(360, -30)
    p.lineTo(400, -30)
    p.lineTo(418, -14)
    p.lineTo(368, -14)
    p.close()
    return p


def soft_cloud(c, x, y, s, top="#FFD8BC", bot="#C98FA2", a=0.95, seed=0):
    """A soft cumulus puff lit from the right: a lavender base and a warm top."""
    rng = random.Random(seed)
    parts = [(rng.uniform(-100, 100) * s, rng.uniform(-14, 18) * s, rng.uniform(42, 74) * s) for _ in range(7)]
    for dx, dy, r in parts:
        c.drawCircle(x + dx, y + dy, r, P(bot, a))
    for dx, dy, r in parts:
        c.drawCircle(x + dx + 8 * s, y + dy - 16 * s, r * 0.78, P(top, a * 0.85, blur=7 * s))


def sunset_sky(c, t, k_clouds=1.0, night=0.0):
    vrect(c, 0, 0, W, 1260, [mix("#24346B", "#0B1430", night), mix("#8E5C8C", "#2A2550", night),
                              mix("#F4A261", "#6B4A6A", night)], [0.0, 0.55, 1.0])
    add_glow(c, 820, 900, 300, "#FFB25E", 0.5 * (1 - night))
    c.drawCircle(820, 900, 52, P("#FFE3A3", 1 - night))
    c.drawRect(R(0, 1000, W, 260), lin_paint(0, 1000, 0, 1260, ["#D99A9E", "#9C6F93"], a=k_clouds))
    for i in range(6):                                      # a sea of clouds below
        y = 960 + i * 50
        for j in range(7):
            x = (j * 190 + i * 70 - t * (14 + i * 4)) % (W + 380) - 190
            soft_cloud(c, x, y, 0.8 + 0.12 * i, top=mix("#FFD8BC", "#8C7FA8", night),
                       bot=mix("#C98FA2", "#4A3F6E", night + i * 0.04), a=k_clouds, seed=i * 7 + j)


def window_frame(c, cx, cy, w, h, r, t, view=1.0, sun=1.0, inside="#D8D2C6"):
    """An airliner window seen from inside: the cabin wall, the bezel, the view outside (clouds, the wing)."""
    c.drawRect(R(0, 0, W, 1260), lin_paint(0, 0, 0, 1260, [inside, mix(inside, "#8B8577", 0.4)]))
    tex(c, R(0, 0, W, 1260), "grain", 0.8, 0.12)
    c.drawRRect(rr(cx - w / 2 - 70, cy - h / 2 - 70, w + 140, h + 140, r + 60), P(mix(inside, "#FFFFFF", 0.4)))
    c.drawRRect(rr(cx - w / 2 - 70, cy - h / 2 - 70, w + 140, h + 140, r + 60), P("#9E978A", 0.6, stroke=6))
    hole = rr(cx - w / 2, cy - h / 2, w, h, r)
    c.save()
    c.clipRRect(hole, skia.ClipOp.kIntersect, True)
    vrect(c, cx - w / 2, cy - h / 2, w, h, ["#3B5AA8", "#C77B8E", "#F6B26B"], [0.0, 0.6, 1.0])
    add_glow(c, cx + w * 0.2, cy + h * 0.15, 220, "#FFD9A0", 0.8 * sun)
    c.drawCircle(cx + w * 0.2, cy + h * 0.15, 40, P("#FFF1C9", sun))
    for j in range(6):
        x = (j * 130 - t * 30) % (w + 260) + cx - w / 2 - 130
        soft_cloud(c, x, cy + h * 0.32 + (j % 2) * 34, 0.7, top="#FFE3C8", bot="#E3A7A8", seed=j + 30)
    wg = skia.Path()                                           # the wing
    wg.moveTo(cx - w / 2 - 20, cy + h * 0.32)
    wg.lineTo(cx + w * 0.15, cy + h * 0.2)
    wg.lineTo(cx + w * 0.2, cy + h * 0.27)
    wg.lineTo(cx - w / 2 - 20, cy + h * 0.5)
    wg.close()
    c.drawPath(wg, lin_paint(0, cy, 0, cy + h / 2, ["#CBD5E1", "#64748B"]))
    c.restore()
    c.drawRRect(hole, P("#6B6558", 1, stroke=10))
    c.drawRRect(rr(cx - w / 2 + 8, cy - h / 2 + 8, w - 16, h - 16, max(0, r - 8)), P("#FFFFFF", 0.18, stroke=4))


def person_seat(c, x, y, t, look=0.0, shirt="#2563EB"):
    """A passenger in a seat, seen from the side, head turning toward the window (look 0..1)."""
    c.drawRRect(rr(x - 70, y - 210, 60, 240, 20), P("#334155"))                # seat back
    c.drawRRect(rr(x - 80, y + 10, 190, 40, 14), P("#334155"))                  # seat
    c.drawRRect(rr(x - 40, y - 150, 90, 170, 34), P(shirt))                     # body
    hx, hy = x + 10 + 30 * look, y - 190
    c.drawCircle(hx, hy, 42, P(SKIN[1]))
    c.drawPath(_hair(hx, hy), P("#1F1A17"))
    c.drawCircle(hx + 24 + 6 * look, hy - 4, 5, P("#111827"))


def _hair(x, y):
    p = skia.Path()
    p.addCircle(x - 6, y - 14, 38)
    q = skia.Path()
    q.addRect(R(x - 60, y - 6, 140, 70))
    return p.makeDifference(q) if hasattr(p, "makeDifference") else skia.Op(p, q, skia.PathOp.kDifference_PathOp)


class AirWindow(EpisodeV2):
    BUILD_NO = 119
    LOOK = 3
    FIRST_SET = "sky"
    CLEAR = "#0B1430"
    STAT_Y = 1090
    COVER_T = ("closer", 0.6)
    TITLE = {"en": "ROUND WINDOWS", "ar_sa": "شبابيك الطيارة"}
    EMPH = {"en": ["JETS", "APART", "WINDOWS", "WINDOW", "TEAR", "THIN", "BREATHE", "PUMPED", "STRETCHES", "CRACKS",
                   "CLIP", "TANK", "WATER", "EXPLODE", "SQUEEZED", "LEAKS", "THOUSAND", "SPLIT", "CORNER", "SHARP",
                   "FOLLOW", "AIRBAG", "TEARS", "ROUND", "1958", "COMET", "ATLANTIC", "CONGRATS", "YOURSELF",
                   "SEVENTY", "WALL"],
            "ar_sa": ["طيارتين", "تحطّمت", "شبابيكها", "شباك", "يكسّر", "خفيف", "فيضخّون", "نتنفس", "تشدّ", "يشقّقه",
                      "مشبك", "حوض", "موية", "تنفجر", "تنضغط", "يسرّب", "آلاف", "انشقّت", "زاوية", "تابعنا",
                      "الوسادة", "الحادة", "فينشق", "المدوّر", "بشبابيك", "المحيط", "مبروك", "بنفسك", "سبعين",
                      "جدار"]}
    KEYS = {"ar_sa": {
        ("hook", "JETS"): "طيارتين", ("hook", "APART"): "تحطمت", ("hook", "WINDOWS"): "شبابيكها",
        ("break1", "WINDOW"): "شباك", ("break1", "TEAR"): "يكسر",
        ("fix1", "THIN"): "خفيف", ("fix1", "PUMPED"): "يضخون",
        ("break2", "STRETCHES"): "تشد", ("break2", "CRACKS"): "يشققه", ("break2", "CLIP"): "مشبك",
        ("fix2", "TANK"): "حوض", ("fix2", "PUMPED"): "وعبوها",
        ("break3", "WATER"): "مويه", ("break3", "EXPLODE"): "تنفجر",
        ("fix3", "SQUEEZED"): "تنضغط", ("fix3", "LEAKS"): "يسرب",
        ("break4", "THOUSAND"): "الاف", ("break4", "SPLIT"): "انشقت",
        ("fix4", "PIECE"): "قطعه", ("fix4", "CORNER"): "زاويه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "AIRBAG"): "الوساده",
        ("reveal", "SHARP"): "الحاده", ("reveal", "TEARS"): "فينشق", ("reveal", "ROUND"): "المدور",
        ("stat", "1958"): "اربع", ("stat", "WINDOWS"): "بشبابيك", ("stat", "ATLANTIC"): "المحيط",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SEVENTY"): "سبعين", ("tag", "WALL"): "جدار"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the car airbag"),
                   "stat": [("1958", "BACK IN THE AIR"), ("0", "SHARP CORNERS"), ("LONDON", "TO NEW YORK")],
                   "L": {"first": "THE FIRST JET AIRLINER", "square": "NEARLY SQUARE WINDOWS", "apart": "BROKE APART!",
                         "how": "HOW CAN A WINDOW TEAR A PLANE?", "thin": "THIN AIR OUTSIDE",
                         "pumped": "PUMPED FULL OF AIR", "stretch": "EVERY FLIGHT STRETCHES IT",
                         "clip": "BENT AGAIN AND AGAIN...", "snap": "...IT CRACKS", "tank": "A WHOLE JET IN A WATER TANK",
                         "flights": "FLIGHTS", "air": "SQUEEZED AIR", "boom": "BOOM!", "water": "WATER",
                         "leaks": "IT ONLY LEAKS", "split": "IT SPLIT OPEN", "corner": "THE CRACK BEGAN HERE",
                         "sharp": "SHARP CORNER: STRETCH PILES UP", "round": "ROUND: IT SPREADS OUT",
                         "name": "ROUND AIRPLANE WINDOW", "seat": "WINDOW SEAT...", "wall": "...A WALL",
                         "london": "LONDON", "ny": "NEW YORK"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الوسادة الهوائية"),
                      "stat": [("4", "سنين بعدها"), ("0", "زوايا حادة"), ("1958", "عبرت المحيط")],
                      "L": {"first": "أول طائرة ركاب نفاثة", "square": "شبابيك شبه مربعة", "apart": "تحطّمت!",
                            "how": "كيف شباك يكسّر طيارة؟", "thin": "الهوا برّا خفيف",
                            "pumped": "يضخّون هوا داخلها", "stretch": "كل رحلة تشدّ المعدن",
                            "clip": "شدّ مرة ورا مرة...", "snap": "...فينشق", "tank": "طيارة كاملة في حوض موية",
                            "flights": "رحلة", "air": "هوا مضغوط", "boom": "انفجار!", "water": "موية",
                            "leaks": "تتسرّب موية وبس", "split": "انشقت!", "corner": "هنا بدأ الشق",
                            "sharp": "الزاوية الحادة تجمع الشد", "round": "المدوّر يوزّعه",
                            "name": "شباك الطيارة", "seat": "مقعد الشباك...", "wall": "...قدّامه جدار",
                            "london": "لندن", "ny": "نيويورك"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "jets": ("hook", "JETS", 0.15), "apart": ("hook", "APART", 0.45), "windows": ("hook", "WINDOWS", 0.85),
            "window": ("break1", "WINDOW", 0.4), "tear": ("break1", "TEAR", 0.7),
            "thin": ("fix1", "THIN", 0.35), "pumped": ("fix1", "PUMPED", 0.75),
            "stretch": ("break2", "STRETCHES", 0.15), "cracks": ("break2", "CRACKS", 0.65), "clip": ("break2", "CLIP", 0.9),
            "tank": ("fix2", "TANK", 0.6), "pump2": ("fix2", "PUMPED", 0.8),
            "water": ("break3", "WATER", 0.08), "explode": ("break3", "EXPLODE", 0.9),
            "squeezed": ("fix3", "SQUEEZED", 0.35), "leaks": ("fix3", "LEAKS", 0.85),
            "thousand": ("break4", "THOUSAND", 0.3), "split": ("break4", "SPLIT", 0.85),
            "piece": ("fix4", "PIECE", 0.2), "corner": ("fix4", "CORNER", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "airbag": ("cta", "AIRBAG", 0.9),
            "sharp": ("reveal", "SHARP", 0.05), "tears": ("reveal", "TEARS", 0.45), "round": ("reveal", "ROUND", 0.75),
            "s1": ("stat", "1958", 0.05), "s2": ("stat", "WINDOWS", 0.45), "s3": ("stat", "ATLANTIC", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_70": ("tag", "SEVENTY", 0.1), "t_wall": ("tag", "WALL", 0.9)})
        T["apart1"] = max(T["apart"], s("hook") + 0.6)
        T["tear1"] = max(T["tear"], s("break1") + 0.4)
        T["pump1"] = max(T["pumped"], T["thin"] + 0.4)
        T["crack1"] = max(T["cracks"], T["stretch"] + 0.5)
        T["pump2b"] = max(T["pump2"], T["tank"] + 0.4)
        T["explode1"] = max(T["explode"], T["water"] + 0.5)
        T["leaks1"] = max(T["leaks"], T["squeezed"] + 0.4)
        T["split1"] = max(T["split"], T["thousand"] + 0.5)
        T["corner1"] = max(T["corner"], T["piece"] + 0.5)
        self.cut(s("break1") - 0.12, "window", 1)
        self.cut(s("fix1") - 0.12, "cabin", -1)
        self.cut(s("fix2") - 0.12, "tank", 1)
        self.cut(s("break3") - 0.12, "burst", -1)
        self.cut(s("break4") - 0.12, "tank", 1)
        self.cut(s("cta") - 0.12, "sky", -1)
        self.cut(s("reveal") - 0.12, "flow", 1)
        self.cut(s("stat") - 0.12, "sky", -1)
        self.cut(s("closer") - 0.12, "window", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["tear1"], T["pump1"]), (T["crack1"], T["pump2b"]), (T["explode1"], T["leaks1"]),
                      (T["split1"], T["corner1"])]
        self.shakes = [(T["apart1"], 0.45, 9), (T["tear1"], 0.3, 5), (T["crack1"], 0.3, 6), (T["explode1"], 0.5, 12),
                       (T["leaks1"], 0.25, 4), (T["split1"], 0.45, 9), (T["corner1"], 0.25, 4), (T["tears"], 0.3, 5),
                       (s("closer") + 0.2, 0.35, 5), (T["t_wall"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#24346B", "#0B1430"])

    # ------------------------------------------------------------------ set: sky (hook, cta, stat)
    def draw_sky(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (820, 900), 0.45, 0.2
        sunset_sky(c, t)
        if ph == "hook":
            crack = prog(t, T["apart"] - 0.6, T["apart"])
            split = e_out(prog(t, T["apart1"], T["apart1"] + 0.6))
            z = lerp(1.05, 1.18, prog(t, 0, T["apart1"]))
            jet(c, 560 + 30 * math.sin(t * 0.7), 600, z, t, crack=crack, split=split, tilt=-2)
            if split > 0:
                c.drawRect(R(0, 0, W, 1260), P("#000000", 0.25 * split))
            lens = prog(t, T["windows"] - 0.3, T["windows"] + 0.1)
            if lens > 0:                                       # a lens on a window's corner
                lx, ly = 560 + 51 * z, 600 - 26 * z
                r = 190 * e_back(lens)
                c.save()
                c.clipPath(_circle(540, 980, r), skia.ClipOp.kIntersect, True)
                c.drawRect(R(0, 0, W, 1260), P(SILVER[0]))
                c.drawRRect(rr(540 - 120, 980 - 120, 240, 240, 10), P("#1E293B"))
                c.drawRect(R(540 - 90, 980 - 95, 70, 60), P("#93C5FD", 0.5))
                for dx_, dy_ in ((-120, -120), (120, -120), (120, 120), (-120, 120)):
                    add_glow(c, 540 + dx_, 980 + dy_, 46, WARN, 0.8 * lens)
                c.restore()
                c.drawCircle(540, 980, r, P("#F8FAFC", lens, stroke=10))
                c.drawLine(lx, ly, 540, 980 - r, P("#F8FAFC", 0.6 * lens, stroke=4))
        elif ph == "cta":
            jet(c, lerp(-200, 1300, prog(t, s("cta") - 0.4, self.tl.e("cta") + 1.5)), 640, 0.9, t, oval=True, tilt=-3)
        else:                                                   # stat: the Comet back with rounded windows
            k = e_out(prog(t, s("stat") - 0.1, s("stat") + 0.8))
            c.drawRect(R(0, 0, W, 1260), P("#0B1430", 0.35))
            # a little map strip: London to New York over the Atlantic
            ax, ay, bx, by = 900, 420, 180, 470
            c.drawCircle(ax, ay, 10, P("#F8FAFC", k))
            c.drawCircle(bx, by, 10, P("#F8FAFC", k))
            pth = skia.Path()
            pth.moveTo(ax, ay)
            pth.quadTo(540, 300, bx, by)
            c.drawPath(pth, dash_paint(HILITE, k, 5, t))
            u = prog(t, T["s3"] - 0.6, self.tl.e("stat"))
            jx, jy = (1 - u) ** 2 * ax + 2 * (1 - u) * u * 540 + u * u * bx, (1 - u) ** 2 * ay + 2 * (1 - u) * u * 300 + u * u * by
            jet(c, lerp(560, 540, k), 720, 1.0, t, oval=True, tilt=-1)
            c.drawCircle(jx, jy, 12, P(HILITE, k * prog(t, T["s3"] - 0.6, T["s3"] - 0.3)))
            self.ui["ldn"], self.ui["ny"] = (ax, ay), (bx, by)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#3A2E4E", "#06070F"]))

    def ui_sky(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 300, "first", 0.0, T["apart"] - 0.4, accent="#93C5FD", size=50)
            self.chip(540, 300, "apart", T["apart"] - 0.3, T["windows"] - 0.25, accent=WARN, size=64)
            self.chip(540, 300, "square", T["windows"] - 0.25, s("break1") - 0.05, accent=HILITE, size=50)
            self.red(T["apart1"], 1.4)
        elif ph == "stat":
            self.chip(900, 370, "london", s("stat"), self.tl.e("stat"), accent="#F8FAFC", size=32)
            self.chip(180, 420, "ny", s("stat"), self.tl.e("stat"), accent="#F8FAFC", size=32)

    # ------------------------------------------------------------------ set: window (break1, closer)
    def draw_window(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "break1":
            self.post.light, self.post.rays, self.post.dust = (650, 640), 0.4, 0.4
            window_frame(c, 540, 690, 520, 520, 14, t, inside="#CFC8BA")
            k = prog(t, T["tear"] - 0.4, T["tear"] + 0.2)
            for dx_, dy_ in ((-260, -260), (260, -260), (260, 260), (-260, 260)):
                add_glow(c, 540 + dx_, 690 + dy_, 70, WARN, 0.75 * k)
            if k > 0:
                text(c, "?", 540, 790, 300, "#FFFFFF", "Poppins-Black", a=0.85 * k)
        else:                                                    # closer: a round window, sunset light pouring in
            self.post.light, self.post.rays, self.post.dust = (640, 720), 0.55, 0.5
            window_frame(c, 540, 690, 470, 650, 200, t, inside="#D9D2C4")
            add_glow(c, 540, 690, 520, "#FFD9A0", 0.16)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#6B6558", "#0C0B09"]))

    def ui_window(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 300, "how", T["window"] - 0.3, s("fix1") - 0.1, accent=HILITE, size=46)
            self.badge("alert", T["tear1"], s("fix1") - 0.2, x=920, y=470)
        else:
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=54)

    # ------------------------------------------------------------------ set: cabin (fix1, break2)
    def draw_cabin(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (880, 220), 0.3, 0.15
        vrect(c, 0, 0, W, 1260, ["#0E1B47", "#26407A", "#5470A8"], [0.0, 0.6, 1.0])
        cx, cy = 540, 720
        if ph == "fix1":
            swell = 0.0
            pump = prog(t, T["pumped"] - 0.4, T["pump1"] + 0.4)
        else:
            cyc = prog(t, s("break2"), T["crack1"])
            swell = 0.5 + 0.5 * math.sin(t * 5.0) if cyc < 1 else 0.5
            pump = 1.0
        rad = 300 + 22 * swell
        rng = random.Random(2)                                   # thin air outside: few molecules
        thin = prog(t, T["thin"] - 0.4, T["thin"] + 0.2) if ph == "fix1" else 1.0
        for i in range(26):
            ang = rng.uniform(0, 6.283)
            d = rng.uniform(rad + 40, 700)
            x = cx + math.cos(ang + t * 0.1) * d
            y = cy + math.sin(ang + t * 0.1) * d * 0.8
            if 0 < y < 1240:
                c.drawCircle(x, y, 7, P("#BFDBFE", 0.7 * thin))
        c.drawCircle(cx, cy, rad + 22, P(SILVER[2]))              # the cabin in cross-section
        c.drawCircle(cx, cy, rad, P("#EDE7DC"))
        c.drawRect(R(cx - rad * 0.92, cy + rad * 0.45, rad * 1.84, 18), P("#94A3B8"))      # the floor
        for sx_ in (-170, -60, 60, 170):                          # seats and people
            c.drawRRect(rr(cx + sx_ - 36, cy + 30, 72, 140, 16), P("#3B82F6"))
            c.drawCircle(cx + sx_, cy + 10, 32, P(SKIN[(sx_ // 60) % 3]))
            c.drawRRect(rr(cx + sx_ - 30, cy + 40, 60, 90, 20), P(["#F97316", "#16A34A", "#DB2777", "#0EA5E9"][(sx_ + 170) // 110 % 4]))
        for side in (-1, 1):                                      # two little windows in the wall
            c.drawRRect(rr(cx + side * (rad - 20) - 10, cy - 70, 20, 54, 4), P("#1E293B"))
        n = int(60 * pump)                                        # pumped air inside: many molecules
        rng = random.Random(5)
        for i in range(n):
            ang = rng.uniform(0, 6.283)
            d = rng.uniform(0, rad - 30)
            x = cx + math.cos(ang + t * 0.7) * d
            y = cy + math.sin(ang + t * 0.7) * d
            c.drawCircle(x, y, 7, P("#60A5FA", 0.75))
        if ph == "fix1" and pump > 0:                             # the pump arrow
            k = e_out(pump)
            c.drawLine(140, 300, 140 + 200 * k, 300 + 160 * k, P(GOOD, 1, stroke=16))
            c.drawCircle(140, 300, 40, P("#64748B"))
        if ph == "break2":                                        # swelling arrows, then the paper clip
            for k_ in range(8):
                ang = k_ * math.pi / 4
                r0 = rad + 40
                r1 = r0 + 40 * swell
                c.drawLine(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1,
                           P(WARN, 0.8, stroke=8))
            cl = prog(t, T["crack1"] - 0.3, T["crack1"] + 0.2)
            if cl > 0:
                bend = math.sin(t * 9) * 30 * (1 - prog(t, T["clip"], T["clip"] + 0.3))
                snap = prog(t, T["clip"], T["clip"] + 0.4)
                paper_clip(c, 820, 1080, bend, snap, cl)
                rngc = random.Random(9)
                for q in range(6):                                # tiny cracks on the skin
                    ang = rngc.uniform(-2.6, -0.5)
                    x0, y0 = cx + math.cos(ang) * (rad + 10), cy + math.sin(ang) * (rad + 10)
                    c.drawLine(x0, y0, x0 + 26 * math.cos(ang + 1.2), y0 + 26 * math.sin(ang + 1.2), P(WARN, cl, stroke=4))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#1F335F", "#05070F"]))

    def ui_cabin(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 300, "thin", T["thin"] - 0.25, T["pumped"] - 0.2, accent="#BFDBFE", size=50)
            self.chip(540, 300, "pumped", T["pumped"] - 0.2, s("break2") - 0.12, accent=GOOD, size=54)
            self.badge("check", T["pump1"], s("break2") - 0.15, x=920, y=470)
        else:
            self.chip(540, 300, "stretch", T["stretch"] - 0.2, T["crack1"] - 0.3, accent=WARN, size=50)
            self.chip(540, 300, "clip", T["crack1"] - 0.3, T["clip"] - 0.05, accent="#F8FAFC", size=50)
            self.chip(540, 300, "snap", T["clip"] - 0.05, s("fix2") - 0.12, accent=WARN, size=56)
            self.badge("alert", T["crack1"], s("fix2") - 0.2, x=920, y=470)
            self.red(T["crack1"], 1.2)

    # ------------------------------------------------------------------ set: tank (fix2, break4, fix4)
    def draw_tank(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 140), 0.35, 0.4
        vrect(c, 0, 0, W, 1260, ["#2A2E38", "#3B404C", "#22252D"], [0.0, 0.5, 1.0])     # a big shed
        for k in range(8):
            c.drawLine(k * 160, 0, k * 160 + 60, 220, P("#4B5160", 0.7, stroke=10))
        tx0, tx1, ty0, ty1 = 150, 930, 470, 1120
        fill = prog(t, T["tank"] - 0.6, T["tank"]) if ph == "fix2" else 1.0
        c.drawRect(R(tx0 - 20, ty0 - 20, tx1 - tx0 + 40, ty1 - ty0 + 40), P("#5B6170"))
        wl = lerp(ty1, ty0 + 20, fill)
        jet_y = 790
        split = e_out(prog(t, T["split1"] - 0.1, T["split1"] + 0.5)) * 0.35 if ph == "break4" else (0.35 if ph == "fix4" else 0)
        swell = 0.5 + 0.5 * math.sin(t * 7) if ph in ("fix2", "break4") else 0.0
        if ph == "break4":
            swell *= 1 - prog(t, T["split1"] - 0.1, T["split1"])
        jet(c, 540, jet_y, 0.78, t, wing=False, swell=swell * 0.6, split=split)
        for side in (-1, 1):                                     # the wings stick out through the tank walls
            c.drawRect(R(540 + side * 420 - (60 if side > 0 else 0) - 20, jet_y + 30, 80, 26), P(SILVER[2]))
            c.drawRect(R((tx1 + 20) if side > 0 else (tx0 - 120), jet_y + 26, 100, 34), P(SILVER[1]))
            jx = (tx1 + 90) if side > 0 else (tx0 - 90)
            c.drawRect(R(jx - 14, jet_y + 60, 28, 140 + 20 * math.sin(t * 7)), P("#F59E0B"))       # jacks flex them
        c.drawRect(R(tx0, wl, tx1 - tx0, ty1 - wl), lin_paint(0, ty0, 0, ty1, [WATER[0], WATER[1]], a=0.55))
        c.drawLine(tx0, wl, tx1, wl, P("#E0F2FE", 0.8, stroke=4))
        c.drawRect(R(tx0, ty0, tx1 - tx0, ty1 - ty0), P("#CBD5E1", 0.9, stroke=8))
        if ph in ("fix2", "break4"):                             # the flight counter
            if ph == "fix2":
                n = int(lerp(0, 600, prog(t, T["pump2"] - 0.2, self.tl.e("fix2"))))
            else:
                n = int(lerp(600, 3057, prog(t, s("break4"), T["split1"])))
            c.drawRRect(rr(390, 1150, 300, 84, 18), P("#0F172A", 0.9))
            text(c, f"{n:,}" if self.lang == "en" else f"{n}", 540, 1210, 58, "#FDE68A", "Poppins-Black")
            for k in range(4):                                   # pumps
                u = (t * 1.2 + k / 4) % 1.0
                c.drawCircle(tx0 + 40, lerp(ty1 - 40, ty0 + 60, u), 9, P("#E0F2FE", 0.6))
        if ph == "break4":
            k = prog(t, T["split1"] - 0.1, T["split1"] + 0.3)
            v2set.bubbles(c, 560, jet_y - 20, t, T["split1"], T["split1"] + 1.5, rate=30, spread=80, rise=260, a=0.8)
            add_glow(c, 560, jet_y, 200, WARN, 0.3 * k)
        if ph == "fix4":                                         # a lens on the sharp corner where it began
            k = e_back(prog(t, T["piece"] - 0.2, T["piece"] + 0.4))
            r = 230 * k
            cx_, cy_ = 540, 600
            if r > 4:
                c.save()
                c.clipPath(_circle(cx_, cy_, r), skia.ClipOp.kIntersect, True)
                c.drawRect(R(0, 0, W, 1260), lin_paint(0, cy_ - r, 0, cy_ + r, [SILVER[0], SILVER[1]]))
                for q in range(-3, 4):                               # rivets
                    for q2 in range(-3, 4):
                        c.drawCircle(cx_ + q * 70 + 35, cy_ + q2 * 70 - 35, 5, P(SILVER[2], 0.8))
                c.drawRect(R(cx_ - 300, cy_, 300, 300), P("#1E293B"))          # the window opening, its corner here
                c.drawRect(R(cx_ - 260, cy_ + 40, 120, 90), P("#93C5FD", 0.45))
                ck = prog(t, T["corner"] - 0.5, T["corner1"])
                pts = [(cx_, cy_)]
                rng = random.Random(3)
                for q in range(9):
                    pts.append((pts[-1][0] + 24, pts[-1][1] - rng.uniform(6, 24)))
                n = int(len(pts) * ck)
                for p0, p1 in zip(pts[:n], pts[1:n + 1]):
                    c.drawLine(p0[0], p0[1], p1[0], p1[1], P(WARN, 1, stroke=8))
                add_glow(c, cx_, cy_, 70, WARN, 0.9 * clamp(ck * 2))
                c.restore()
                c.drawCircle(cx_, cy_, r, P("#F8FAFC", 1, stroke=10))
                self.ui["corner"] = (cx_, cy_)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#22252D", "#05070F"]))

    def ui_tank(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.chip(540, 300, "tank", T["tank"] - 0.5, s("break3") - 0.12, accent="#7DD3FC", size=44)
            self.badge("check", T["pump2b"], s("break3") - 0.15, x=920, y=430)
        elif ph == "break4":
            self.chip(540, 300, "split", T["split1"] - 0.1, s("fix4") - 0.12, accent=WARN, size=60)
            self.badge("alert", T["split1"], s("fix4") - 0.2, x=920, y=430)
            self.red(T["split1"], 1.2)
        else:
            if "corner" in self.ui:
                cx_, cy_ = self.ui["corner"]
                self.label(cx_, cy_, 760, 920, "corner", T["corner"] - 0.2, s("cta") - 0.1, accent=WARN, size=40)
            self.badge("check", T["corner1"], s("cta") - 0.15, x=920, y=430)

    # ------------------------------------------------------------------ set: burst (break3, fix3)
    def draw_burst(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 300), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#1F2533", "#343B4D"])
        c.drawRect(R(0, 1030, W, 230), P("#2A2F3B"))
        cx, cy = 540, 780
        if ph == "break3":                                       # a tube full of squeezed air
            boom = prog(t, T["explode1"] - 0.1, T["explode1"] + 0.1)
            if boom < 1:
                tube(c, cx, cy, 0.45 + 0.1 * math.sin(t * 8), "#93C5FD", 70)
            if boom > 0:
                v2.shock_ring(c, cx, cy, t, T["explode1"], dur=0.7, r1=900, col="#FFE3A3", width=30, squash=0.6)
                v2.debris(c, cx, cy, t, T["explode1"], dur=2.0, n=24, speed=1100, cols=(SILVER[0], SILVER[1], SILVER[2]))
                add_glow(c, cx, cy, 420, "#FFE3A3", 0.7 * (1 - prog(t, T["explode1"], T["explode1"] + 0.8)))
        else:                                                    # the same tube under water: it only leaks
            c.drawRect(R(0, 420, W, 840), lin_paint(0, 420, 0, 1260, [WATER[0], WATER[2]], a=0.6))
            c.drawLine(0, 420, W, 420, P("#E0F2FE", 0.8, stroke=4))
            tube(c, cx, cy, 0.45, WATER[0], 0)
            k = prog(t, T["leaks"] - 0.5, T["leaks1"] + 0.2)
            if k > 0:
                c.drawLine(cx + 40, cy - 90, cx + 90, cy - 70, P(WARN, 1, stroke=5))
                for q in range(14):                              # a gentle squirt
                    u = (t * 1.6 + q / 14) % 1.0
                    c.drawCircle(cx + 90 + u * 160, cy - 80 - u * 120 + u * u * 160, 9 * (1 - u * 0.5),
                                 P("#E0F2FE", 0.8 * k * (1 - u)))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#2A2F3B", "#05070F"]))

    def ui_burst(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 300, "air", T["water"] + 0.2, T["explode1"] - 0.1, accent="#93C5FD", size=54)
            self.chip(540, 300, "boom", T["explode1"] - 0.1, s("fix3") - 0.12, accent=WARN, size=72)
            self.badge("alert", T["explode1"], s("fix3") - 0.2, x=920, y=470)
            self.red(T["explode1"], 1.4)
        else:
            self.chip(540, 300, "water", s("fix3") - 0.05, T["leaks"] - 0.3, accent="#7DD3FC", size=56)
            self.chip(540, 300, "leaks", T["leaks"] - 0.3, s("break4") - 0.12, accent=GOOD, size=56)
            self.badge("check", T["leaks1"], s("break4") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: flow (reveal)
    def draw_flow(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.25, 0.2
        vrect(c, 0, 0, W, 1260, [SILVER[1], SILVER[0], SILVER[1]])
        tex(c, R(0, 0, W, 1260), "grain", 0.6, 0.15)
        hot = prog(t, T["sharp"] - 0.2, T["tears"])
        rnd = prog(t, T["round"] - 0.4, T["round"] + 0.3)
        for (wx, wy, ww, wh, r, k) in ((300, 720, 230, 300, 6, hot), (790, 720, 210, 300, 105, rnd)):
            # streamlines of stretch flowing around each window
            for j in range(13):
                y0 = wy - 330 + j * 55
                p = skia.Path()
                first = True
                for xi in range(-20, 25):
                    x = wx + xi * 12
                    dx = (x - wx) / (ww * 0.5 + 40)
                    dy = (y0 - wy) / (wh * 0.5 + 40)
                    rr2 = dx * dx + dy * dy
                    push = 0.0
                    if abs(y0 - wy) < wh * 0.5 + 110:
                        side = 1 if y0 >= wy else -1
                        push = side * max(0.0, (wh * 0.5 + 60) - abs(y0 - wy)) * math.exp(-dx * dx * (3.0 if r < 20 else 1.4))
                    y = y0 + push
                    if first:
                        p.moveTo(x, y)
                        first = False
                    else:
                        p.lineTo(x, y)
                near = abs(y0 - wy) < wh * 0.5 + 60
                col = mix("#3B82F6", WARN, 0.9 * k) if (r < 20 and near) else mix("#3B82F6", GOOD, 0.5 * k if near else 0)
                c.drawPath(p, P(col, 0.85, stroke=5))
            c.drawRRect(rr(wx - ww / 2 - 18, wy - wh / 2 - 18, ww + 36, wh + 36, r + 14), P("#94A3B8"))
            c.drawRRect(rr(wx - ww / 2, wy - wh / 2, ww, wh, r), P("#1E293B"))
            c.drawRRect(rr(wx - ww / 2 + 14, wy - wh / 2 + 14, ww * 0.35, wh * 0.3, max(2, r * 0.4)), P("#93C5FD", 0.5))
            if r < 20 and k > 0:                                 # hot spots and a crack at the sharp corners
                for dx_, dy_ in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    add_glow(c, wx + dx_ * ww / 2, wy + dy_ * wh / 2, 70, WARN, 0.85 * k)
                ck = prog(t, T["tears"] - 0.2, T["tears"] + 0.4)
                cx_, cy_ = wx + ww / 2, wy - wh / 2
                c.drawLine(cx_, cy_, cx_ + 50 * ck, cy_ - 40 * ck, P(WARN, ck, stroke=6))
                c.drawLine(cx_ + 50 * ck, cy_ - 40 * ck, cx_ + 80 * ck, cy_ - 30 * ck, P(WARN, ck, stroke=6))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#64748B", "#05070F"]))

    def ui_flow(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 300, "sharp", T["sharp"] - 0.1, T["round"] - 0.35, accent=WARN, size=40)
        self.chip(540, 300, "round", T["round"] - 0.35, s("stat") - 0.1, accent=GOOD, size=48)
        self.badge("check", T["round"] + 0.2, s("stat") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (300, 400), 0.2, 0.3
        vrect(c, 0, 0, W, 1260, ["#D6CFC1", "#BDB5A6"])
        tex(c, R(0, 0, W, 1260), "grain", 0.8, 0.12)
        for i, x in enumerate((-90, 720)):                       # the windows ahead and behind, out of reach
            c.drawRRect(rr(x, 520, 170, 240, 80), P("#9E978A"))
            c.drawRRect(rr(x + 20, 540, 130, 200, 60), lin_paint(0, 540, 0, 740, ["#3B5AA8", "#F6B26B"]))
        c.drawRRect(rr(300, 540, 280, 240, 30), P("#C9C1B1"))     # where the window should be: a plain panel
        c.drawRRect(rr(300, 540, 280, 240, 30), P("#A39B8C", 0.8, stroke=4))
        look = prog(t, T["t_wall"] - 0.8, T["t_wall"] - 0.2)
        c.save()
        c.translate(780, 1240)
        c.scale(-1.9, 1.9)
        c.translate(-560, -980)
        person_seat(c, 560, 980, t, look=look)
        c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#6B6558", "#0C0B09"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 300, "seat", T["t_70"] - 0.1, T["t_wall"] - 0.15, accent=HILITE, size=54)
        self.chip(540, 300, "wall", T["t_wall"] - 0.15, self.duration + 1, accent=WARN, size=60)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.whoosh(0.8, False, 61), -12), (0.05, sfx.hum(3.2, 110.0), -18), (T["jets"], sfx.tick(), -8),
              (T["apart"] - 0.3, sfx.creak(0.6, 62), -8), (T["apart1"], sfx.snap(63), -2), (T["apart1"] + 0.3, sfx.alarm(3, 820.0), -12),
              (T["windows"], sfx.ding(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["tear1"], sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 65), -6), (T["thin"], sfx.hiss(0.8, 66), -14),
               (T["pumped"], sfx.whirr(1.2, 140.0, 220.0, 67), -12), (T["pump1"], sfx.ding(), -8), (T["pump1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["stretch"], sfx.creak(1.0, 68), -10), (T["crack1"], sfx.creak(0.5, 69), -8), (T["clip"] + 0.05, sfx.snap(70), -4),
               (T["crack1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, True, 71), -6), (T["tank"] - 0.5, sfx.hiss(1.2, 72), -12),
               (T["pump2b"], sfx.ding(), -8), (T["pump2b"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 73), -6), (T["explode1"], boom(1.6, 74), -2),
               (T["explode1"] + 0.4, sfx.alarm(3, 820.0), -12)]
        ev += [(T["squeezed"], sfx.hiss(0.8, 75), -14), (T["leaks"], sfx.tap(76), -6), (T["leaks1"], sfx.ding(), -8),
               (T["leaks1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 77), -6), (T["thousand"], sfx.tick(), -6),
               (T["split1"], sfx.snap(78), -2), (T["split1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["piece"], sfx.whoosh(0.4, True, 79), -10), (T["corner1"], sfx.ding(), -8), (T["corner1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["tears"], sfx.snap(95), -8), (T["round"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_wall"], sfx.womp(), -6)]
        return ev


def _circle(x, y, r):
    p = skia.Path()
    p.addCircle(x, y, r)
    return p


def tube(c, cx, cy, k, inner, dots):
    """A test section of cabin: a fat tube on stands with end caps; dots = molecules of squeezed air inside."""
    c.drawRect(R(cx - 300, cy + 100, 30, 150), P("#64748B"))
    c.drawRect(R(cx + 270, cy + 100, 30, 150), P("#64748B"))
    c.drawRRect(rr(cx - 360, cy - 120, 720, 240, 120), lin_paint(0, cy - 120, 0, cy + 120, [SILVER[0], SILVER[1], SILVER[2]]))
    c.drawRRect(rr(cx - 330, cy - 92, 660, 184, 92), P(inner, 0.55))
    rng = random.Random(7)
    for i in range(dots):
        x = cx + rng.uniform(-300, 300) + math.sin(k * 20 + i) * 6
        y = cy + rng.uniform(-70, 70)
        c.drawCircle(x, y, 7, P("#1D4ED8", 0.8))
    for i in range(6):
        c.drawRRect(rr(cx - 250 + i * 95, cy - 70, 26, 40, 4), P("#1E293B"))


def paper_clip(c, x, y, bend, snap, a):
    """A paper clip bent back and forth (bend in degrees) until it snaps (snap 0..1)."""
    for side in (-1, 1):
        c.save()
        c.translate(x + side * 6 * snap * 10, y + side * 4 * snap * 10)
        c.rotate(side * (bend if side > 0 else 0) + side * 18 * snap)
        p = skia.Path()
        if side < 0:
            p.moveTo(0, 0)
            p.lineTo(-120, 0)
            p.quadTo(-150, 0, -150, 25)
            p.quadTo(-150, 50, -120, 50)
            p.lineTo(-30, 50)
        else:
            p.moveTo(0, 0)
            p.lineTo(90, 0)
            p.quadTo(120, 0, 120, 22)
            p.quadTo(120, 44, 90, 44)
            p.lineTo(20, 44)
        c.drawPath(p, P("#CBD5E1", a, stroke=9))
        c.restore()
    if snap > 0:
        add_glow(c, x, y, 50, WARN, 0.8 * (1 - snap) * a)


NAME = "airwindow"
EPISODE = AirWindow
