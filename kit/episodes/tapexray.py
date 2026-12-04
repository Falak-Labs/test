"""Episode 148 - sticky tape that flashes X-rays when it is peeled in a vacuum (Nature 455, 2008: nanosecond X-ray flashes
that follow the stick-slip of peeling tape, strong enough to X-ray a finger - Nature, NPR, Discover; electrons jump from the
roll to the sticky side across a gap about as wide as a hair; in normal air there are no X-rays, so far only in a vacuum;
the first clear tape was made in 1930 by Richard Drew).  v2 look, look-3 finish.  A made-up roll, no brand, no faces,
nothing about a dose or a risk at home.

Sets: chamber (hook: the roll in a glass jar flashes as the air is pumped out; fix4: the same jar, the air pumped out, the
flashes appear; cta; closer for the cover), peel (break1: plastic and glue; fix1: electrons jump across the gap; break2: a
steady pull; fix2: stick and slip; reveal), eye (break3: a flash gone before a blink), finger (fix3: the X-ray picture of a
finger), desk (break4: peeling in normal air does nothing; tag: the end of the roll hides), time (stat).
"""
from v2_base import *  # noqa: F401,F403

AMBER = "#F5C242"
FILM = "#CFE8FF"
ELEC = "#7DD3FC"
XCOL = "#9DB4FF"
BG = ["#0B1030", "#141C48", "#0B1030"]


# ---------------------------------------------------------------------------------------------- small things
def bursts(t, t0, rate=5.0, seed=1, dur=0.15):
    """0..1 irregular short flashes after t0: about `rate` a second, never evenly spaced (stick, slip, stick, slip)."""
    if t < t0:
        return 0.0
    k = int((t - t0) * rate)
    best = 0.0
    for j in (k - 1, k):
        rng = random.Random(seed * 1000 + j)
        tj = t0 + (j + rng.uniform(0.0, 0.8)) / rate
        d = t - tj
        if 0.0 <= d < dur:
            best = max(best, rng.uniform(0.65, 1.0) * (1 - d / dur) ** 1.4)
    return best


def flash(c, x, y, s=1.0, a=1.0, seed=0.0):
    """An X-ray flash: a white core, a blue-violet glow and a jagged star."""
    if a <= 0.01:
        return
    add_glow(c, x, y, 190 * s, XCOL, 0.5 * a)
    add_glow(c, x, y, 80 * s, "#FFFFFF", 0.9 * a)
    p = skia.Path()
    n = 11
    for i in range(n * 2):
        ang = math.pi * i / n + seed
        rad = (118 if i % 2 == 0 else 34) * s * (1 + 0.22 * math.sin(seed * 7 + i * 2.3))
        px, py = x + math.cos(ang) * rad, y + math.sin(ang) * rad
        if i == 0:
            p.moveTo(px, py)
        else:
            p.lineTo(px, py)
    p.close()
    c.drawPath(p, P("#FFFFFF", 0.95 * a))
    c.drawCircle(x, y, 22 * s, P("#FFFFFF", a))


def electron(c, x, y, s=1.0, a=1.0):
    if a <= 0.01:
        return
    add_glow(c, x, y, 26 * s, ELEC, 0.85 * a)
    c.drawCircle(x, y, 9 * s, P("#D8F3FF", a))
    c.drawLine(x - 4.5 * s, y, x + 4.5 * s, y, P("#0B3B66", a, stroke=2.4 * s))


def roll(c, cx, cy, r, a=1.0, spin=0.0):
    """A roll of clear tape seen from the side (made up, no brand): layers, a card core, a bright shine."""
    if a <= 0.01:
        return
    c.save()
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.drawCircle(cx + r * 0.06, cy + r * 0.08, r * 1.02, P("#000000", 0.28, blur=r * 0.08))
    c.drawCircle(cx, cy, r, rad_paint(cx - r * 0.3, cy - r * 0.35, r * 1.7, ["#FFF6D2", AMBER, "#B7791F"], [0.0, 0.55, 1.0]))
    for k in range(1, 8):
        c.drawCircle(cx, cy, r * (0.36 + 0.088 * k), P("#7A4B07", 0.16, stroke=2.2))
    core = r * 0.38
    c.drawCircle(cx, cy, core, rad_paint(cx, cy, core, ["#E8D2A8", "#C8A870"], [0.0, 1.0]))
    c.drawCircle(cx, cy, core * 0.74, P("#0B1030"))
    for k in range(3):                                         # three spokes turn with the roll
        an = spin + k * 2.094
        c.drawLine(cx + math.cos(an) * core * 0.3, cy + math.sin(an) * core * 0.3,
                   cx + math.cos(an) * core * 0.72, cy + math.sin(an) * core * 0.72, P("#E8D2A8", 0.9, stroke=r * 0.05))
    shine = skia.Path()
    shine.addArc(R(cx - r * 0.86, cy - r * 0.86, r * 1.72, r * 1.72), 200, 55)
    c.drawPath(shine, P("#FFFFFF", 0.55, stroke=r * 0.05))
    if a < 1:
        c.restore()
    c.restore()


def strip(c, pts, w=34, a=1.0, glue=True):
    """A strip of clear tape along a curve (a polyline or a list of 3-4 points): clear film on top, amber glue below."""
    if a <= 0.01:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    if len(pts) == 3:
        p.quadTo(*pts[1], *pts[2])
    elif len(pts) == 4:
        p.cubicTo(*pts[1], *pts[2], *pts[3])
    else:
        for q in pts[1:]:
            p.lineTo(*q)
    c.drawPath(p, P(FILM, 0.38 * a, stroke=w))
    c.drawPath(p, P("#FFFFFF", 0.5 * a, stroke=w * 0.12))
    if glue:
        c.save()
        c.translate(0, w * 0.26)
        c.drawPath(p, P(AMBER, 0.55 * a, stroke=w * 0.34))
        c.restore()


def gripper(c, x, y, ang=0.0, s=1.0):
    """The little gripper that pulls the tape."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    box(c, -26, -30, 52, 24, "#8B96B2", r=8)
    box(c, -26, 6, 52, 24, "#6B7690", r=8)
    c.drawRRect(rr(-8, -12, 62, 24, 8), P("#A5B0C8"))
    c.drawCircle(46, 0, 8, P("#5A6482"))
    c.restore()


def air_dots(c, x0, y0, x1, y1, t, amount, n=46, seed=3, col="#BFE3FF"):
    """Specks of air floating in a box; amount 1 = full, 0 = none (the pump has taken them)."""
    rng = random.Random(seed)
    for i in range(n):
        keep = rng.random()
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1)
        ph, sp = rng.uniform(0, 6.28), rng.uniform(0.6, 1.4)
        if keep > amount:
            continue
        dx, dy = math.sin(t * sp + ph) * 18, math.cos(t * sp * 0.8 + ph) * 14
        c.drawCircle(px + dx, py + dy, 4.0 + (i % 3), P(col, 0.5))


def bell_jar(c, t, air=1.0, hose_flow=0.0, lit=0.0):
    """A glass jar on a base with a pump hose.  World: jar x 150-930, y 420-1010; the hose runs to a pump below."""
    jar = skia.Path()
    jar.moveTo(150, 1010)
    jar.lineTo(150, 640)
    jar.cubicTo(150, 420, 930, 420, 930, 640)
    jar.lineTo(930, 1010)
    jar.close()
    c.drawPath(jar, lin_paint(0, 420, 0, 1010, [("#9DC8FF", 0.10 + 0.22 * lit), ("#6FA7E8", 0.16 + 0.2 * lit)]))
    box(c, 110, 1000, 860, 46, "#5A6482", r=16)
    c.drawRect(R(110, 1000, 860, 6), P("#FFFFFF", 0.25))
    c.drawPath(jar, P("#DCEBFF", 0.8, stroke=7))
    sh = skia.Path()
    sh.moveTo(196, 930)
    sh.lineTo(196, 650)
    sh.cubicTo(196, 520, 330, 470, 430, 462)
    c.drawPath(sh, P("#FFFFFF", 0.42, stroke=10))
    c.drawRRect(rr(780, 1046, 40, 90, 8), P("#8B96B2"))                       # the hose from the base to the pump
    c.drawRRect(rr(660, 1120, 300, 96, 26), P("#3B4A78"))
    c.drawRRect(rr(660, 1120, 300, 96, 26), P("#8FA2D8", 0.8, stroke=4))
    c.drawCircle(740, 1168, 30, P("#0B1030"))
    c.drawCircle(740, 1168, 30, P("#8FA2D8", 0.9, stroke=4))
    ang = math.radians(-130 + 160 * (1 - air))
    c.drawLine(740, 1168, 740 + math.cos(ang) * 22, 1168 + math.sin(ang) * 22, P("#FF6B6B", 1, stroke=4))
    c.drawRRect(rr(830, 1146, 86, 44, 10), P("#0B1030"))
    for k in range(3):
        c.drawCircle(850 + k * 24, 1168, 7, P(["#34D399", "#FBBF24", "#64748B"][k], 0.95))
    if hose_flow > 0:                                                         # dots run down the hose while it pumps
        for k in range(5):
            u = ((t * 1.6 + k * 0.2) % 1.0)
            c.drawCircle(800, 1050 + 70 * u, 6, P("#BFE3FF", 0.8 * hose_flow * (1 - u)))
    air_dots(c, 200, 520, 880, 960, t, air)


def finger(c, x, y, s=1.0, a=1.0, bones=0.0):
    """A cartoon finger pointing up (one rounded shape); bones 0..1 fades it into an X-ray (white bones on blue)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    skin = mix("#E8B48A", "#173A7A", bones)
    c.drawRRect(rr(-52, -210, 104, 420, 52), lin_paint(-52, 0, 52, 0, [shade(skin, 0.15), skin, shade(skin, -0.25)], a=a))
    if bones < 0.99:
        c.drawRRect(rr(-30, -190, 60, 36, 18), P("#FFE7D0", 0.7 * (1 - bones) * a))     # nail
    if bones > 0.01:
        for (y0, y1) in ((-170, -80), (-62, 38), (56, 190)):
            c.drawRRect(rr(-15, y0, 30, y1 - y0, 14), P("#F4F8FF", 0.95 * bones * a))
            add_glow(c, 0, (y0 + y1) / 2, 60, "#BFD4FF", 0.5 * bones * a)
        for jy in (-70, 46):
            c.drawCircle(0, jy, 22, P("#FFFFFF", 0.95 * bones * a))
    c.restore()


def eye(c, x, y, s, lid, a=1.0):
    """A big eye; lid 0 = open .. 1 = shut."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-170, 0)
    p.quadTo(0, -150, 170, 0)
    p.quadTo(0, 150, -170, 0)
    p.close()
    c.drawPath(p, P("#F8FAFC", a))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawCircle(0, 0, 80, rad_paint(0, 0, 80, ["#7DD3FC", "#2563EB", "#1E3A8A"], [0.0, 0.7, 1.0]))
    c.drawCircle(0, 0, 30, P("#050816"))
    c.drawCircle(-24, -28, 12, P("#FFFFFF", 0.9))
    if lid > 0:                                                               # the lid comes down over the eye
        c.drawRect(R(-200, -200, 400, 200 * lid + 0), P("#C48A6A"))
        c.drawRect(R(-200, 200 - 200 * lid, 400, 200 * lid), P("#C48A6A"))
        c.drawLine(-200, 200 * lid - 1, 200, 200 * lid - 1, P("#7A4B35", 1, stroke=8))
    c.restore()
    c.drawPath(p, P("#94A3B8", a, stroke=7))
    c.restore()


# ---------------------------------------------------------------------------------------------- the rig
def pulse(t, ts, dur=0.16):
    """0..1: a short flash right after any time in `ts`."""
    best = 0.0
    for tj in ts:
        d = t - tj
        if 0.0 <= d < dur:
            best = max(best, (1 - d / dur) ** 1.4)
    return best


def slip_times(t0, t1, rate=2.4, seed=3):
    """Irregular times between t0 and t1: the slips of stick, slip, stick, slip (never evenly spaced)."""
    out, j = [], 0
    while True:
        rng = random.Random(seed * 1000 + j)
        tj = t0 + (j + rng.uniform(0.15, 0.85)) / rate
        if tj > t1:
            return out
        out.append(tj)
        j += 1


def quad(p0, p1, p2, u):
    w = 1 - u
    return (w * w * p0[0] + 2 * w * u * p1[0] + u * u * p2[0], w * w * p0[1] + 2 * w * u * p1[1] + u * u * p2[1])


def rig(c, rc, rad, ang, end, w=44, spin=0.0, tension=0.5, flow=None, a=1.0, grip=True):
    """The roll, the strip leaving it at `ang` (degrees, screen) and the gripper at `end`; returns the geometry."""
    p0 = (rc[0] + rad * math.cos(math.radians(ang)), rc[1] + rad * math.sin(math.radians(ang)))
    dx, dy = end[0] - p0[0], end[1] - p0[1]
    lift = (0.34 - 0.24 * tension) * abs(dx)
    ctrl = (p0[0] + 0.30 * dx, p0[1] + 0.30 * dy - lift)
    roll(c, rc[0], rc[1], rad, a, spin)
    strip(c, [p0, ctrl, end], w, a)
    if flow is not None and a > 0.01:                          # marks slide along the film toward the gripper
        path = skia.Path()
        path.moveTo(*p0)
        path.quadTo(*ctrl, *end)
        pp = P("#FFFFFF", 0.6 * a, stroke=3)
        pp.setPathEffect(skia.DashPathEffect.Make([14, 40], -flow))
        c.save()
        c.translate(0, -w * 0.14)
        c.drawPath(path, pp)
        c.restore()
    if grip and a > 0.01:
        gripper(c, end[0] + 4, end[1], math.degrees(math.atan2(end[1] - ctrl[1], end[0] - ctrl[0])), 0.9)
    return {"p0": p0, "ctrl": ctrl, "end": end, "w": w, "rc": rc, "rad": rad, "ang": ang}


def gap_pt(g, u=0.2, da=15):
    """The middle of the gap: between the roll's surface and the sticky side of the strip."""
    an = math.radians(g["ang"] + da)
    sx, sy = g["rc"][0] + g["rad"] * math.cos(an), g["rc"][1] + g["rad"] * math.sin(an)
    bx, by = quad(g["p0"], g["ctrl"], g["end"], u)
    return (sx + bx) / 2, (sy + by + g["w"] * 0.43) / 2


def electrons(c, t, g, n=8, speed=1.7, a=1.0, s=1.25):
    """Electrons hop from the roll's surface to the sticky side of the strip, across the gap."""
    if a <= 0.01:
        return
    for i in range(n):
        ph = (t * speed + i * 0.618) % 1.0
        hop = prog(ph, 0.04, 0.62)
        if hop <= 0 or hop >= 1:
            continue
        f1, f2 = (i * 0.381) % 1.0, (i * 0.724) % 1.0
        an = math.radians(g["ang"] + 8 + 34 * f1)
        ax, ay = g["rc"][0] + g["rad"] * math.cos(an), g["rc"][1] + g["rad"] * math.sin(an)
        bx, by = quad(g["p0"], g["ctrl"], g["end"], 0.10 + 0.24 * f2)
        by += g["w"] * 0.43
        k = e_io(hop)
        electron(c, lerp(ax, bx, k), lerp(ay, by, k) - 18 * math.sin(math.pi * k), s, a * math.sin(math.pi * hop) ** 0.5)


class TapeXray(EpisodeV2):
    BUILD_NO = 148
    LOOK = 3
    FIRST_SET = "chamber"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "STICKY TAPE", "ar_sa": "شريط لاصق"}
    EMPH = {"en": ["X-RAYS", "VACUUM", "ELECTRONS", "STICKS", "SLIPS", "FLASH", "FLASHES", "BLINK", "FINGER", "PEEL", "STEADY",
                   "GLOW", "AIR", "PUMPED", "BILLIONTH", "1930", "DESK", "HIDES", "FOLLOW", "CONGRATS", "YOURSELF", "NO"],
            "ar_sa": ["أشعة", "إكس", "الإلكترونات", "تقفز", "يلتصق", "وينزلق", "ومضات", "الومضة", "رمشة", "إصبع", "الهادي",
                      "هادي", "الهوا", "طلعوا", "مليار", "مكتبك", "يخبي", "تابعنا", "مبروك", "بنفسك", "تقشره", "التقشير"]}
    KEYS = {"ar_sa": {
        ("hook", "PEEL"): "تقشره", ("hook", "FLASHES"): "أشعة",
        ("break1", "PLASTIC"): "بلاستيك", ("break1", "GLUE"): "صمغ", ("break1", "HOW"): "كيف",
        ("fix1", "PEEL"): "التقشير", ("fix1", "ELECTRONS"): "الإلكترونات", ("fix1", "JUMP"): "تقفز",
        ("fix1", "STICKY"): "اللاصقة", ("fix1", "GIVING"): "وتطلع",
        ("break2", "STEADY"): "الهادي", ("break2", "GLOW"): "نور", ("break2", "WHY"): "ليش", ("break2", "FLASH"): "ومضات",
        ("fix2", "STICKS"): "يلتصق", ("fix2", "SLIPS"): "وينزلق", ("fix2", "AGAIN"): "مرة", ("fix2", "BURST"): "دفعة",
        ("break3", "SHORT"): "الومضة", ("break3", "GONE"): "أسرع", ("break3", "BLINK"): "رمشة", ("break3", "KNOW"): "تعرف",
        ("fix3", "SCIENTISTS"): "العلماء", ("fix3", "PICTURE"): "تصوّر", ("fix3", "FINGER"): "إصبع",
        ("break4", "NORMAL"): "العادي", ("break4", "XRAYS"): "أشعة", ("break4", "WHERE"): "وين",
        ("fix4", "TEAM"): "فقشروه", ("fix4", "CHAMBER"): "غرفة", ("fix4", "PUMPED"): "طلعوا", ("fix4", "SHOWED"): "ظهرت",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "DASH"): "كاميرا",
        ("reveal", "TAPE"): "الشريط", ("reveal", "ELECTRONS"): "الإلكترونات", ("reveal", "JUMP"): "تقفز",
        ("stat", "BILLIONTH"): "مليار", ("stat", "FIRST"): "أول", ("stat", "1930"): "وثلاثين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "DESK"): "مكتبك", ("tag", "NO"): "ما", ("tag", "HIDES"): "يخبي", ("tag", "END"): "طرف"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: dash cam"),
                   "stat": [("1 NS", "ONE FLASH"), ("FIRST", "CLEAR TAPE"), ("1930", "RICHARD DREW")],
                   "L": {"name": "STICKY TAPE", "xrays": "IT FLASHES X-RAYS", "vac": "IN A VACUUM",
                         "plastic": "CLEAR PLASTIC", "glue": "STICKY GLUE", "how": "HOW CAN IT MAKE X-RAYS?",
                         "peel": "LOOK AT THE PEEL", "jump": "ELECTRONS JUMP ACROSS", "rollside": "THE ROLL",
                         "stickyside": "STICKY SIDE", "steady": "A STEADY PULL", "steadyglow": "SHOULD GLOW STEADILY",
                         "why": "WHY DOES IT FLASH?", "stickslip": "STICK, SLIP, STICK, SLIP",
                         "burst": "EACH SLIP: A BURST OF ELECTRONS", "pull": "PULL", "light": "LIGHT", "xr": "X-RAYS",
                         "gone": "GONE BEFORE A BLINK", "know": "HOW DO YOU KNOW?", "flashbar": "FLASH",
                         "blinkbar": "BLINK", "sci": "THE SCIENTISTS USED IT", "finger": "AN X-RAY OF A FINGER",
                         "noxr": "NO X-RAYS IN NORMAL AIR", "where": "WHERE DID THEY PEEL IT?",
                         "chamber": "A VACUUM CHAMBER", "pumped": "AIR PUMPED OUT", "showed": "X-RAYS SHOW UP",
                         "recap": "ELECTRONS JUMP ACROSS THE PEEL", "desk": "AT YOUR DESK", "nox": "NO X-RAYS",
                         "hides": "IT ONLY HIDES THE END"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كاميرا السيارة"),
                      "stat": [("1 NS", "مدة الومضة"), ("1", "أول شريط شفاف"), ("1930", "السنة")],
                      "L": {"name": "شريط لاصق", "xrays": "يطلع أشعة إكس", "vac": "بدون هوا",
                            "plastic": "بلاستيك شفاف", "glue": "صمغ لاصق", "how": "كيف يطلع أشعة؟",
                            "peel": "شوف التقشير", "jump": "الإلكترونات تقفز", "rollside": "الرول",
                            "stickyside": "الجهة اللاصقة", "steady": "سحب هادي", "steadyglow": "المفروض نور هادي",
                            "why": "ليش يطلع ومضات؟", "stickslip": "يلتصق، ينزلق، يلتصق، ينزلق",
                            "burst": "كل انزلاق: دفعة إلكترونات", "pull": "السحب", "light": "النور", "xr": "الأشعة",
                            "gone": "أسرع من رمشة عين", "know": "كيف تعرف؟", "flashbar": "ومضة", "blinkbar": "رمشة",
                            "sci": "العلماء استخدموها", "finger": "صورة أشعة لإصبع",
                            "noxr": "ما فيه أشعة في الهوا العادي", "where": "وين قشروه؟",
                            "chamber": "غرفة بلا هوا", "pumped": "طلعوا الهوا", "showed": "ظهرت الأشعة",
                            "recap": "الإلكترونات تقفز وقت التقشير", "desk": "على مكتبك", "nox": "ما فيه أشعة",
                            "hides": "بس يخبي طرف الرول"}}}
    # camera = (x, y, zoom); the picture is centred at screen y 750, so y = focus + 210 / zoom
    CAMS = {"hook": ((540, 930, 1.0), (540, 915, 1.06)), "fix4": ((540, 930, 1.0), (560, 905, 1.1)),
            "cta": ((540, 930, 1.0), (540, 922, 1.03)), "closer": ((540, 930, 1.0), (540, 920, 1.05)),
            "break1": ((560, 676, 1.35), (600, 660, 1.5)), "fix1": ((450, 721, 1.6), (460, 700, 1.75)),
            "break2": ((540, 920, 1.0), (540, 916, 1.03)), "fix2": ((540, 920, 1.0), (540, 916, 1.03)),
            "reveal": ((460, 746, 1.35), (470, 735, 1.45)),
            "break3": ((540, 960, 1.0), (540, 950, 1.05)), "fix3": ((540, 960, 1.0), (540, 952, 1.05)),
            "break4": ((540, 960, 1.0), (540, 950, 1.05)), "tag": ((540, 960, 1.0), (540, 950, 1.06)),
            "stat": ((540, 960, 1.0), (540, 955, 1.03))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "peel": ("hook", "PEEL", 0.1), "flashes": ("hook", "FLASHES", 0.85),
            "plastic": ("break1", "PLASTIC", 0.3), "glue": ("break1", "GLUE", 0.5), "how1": ("break1", "HOW", 0.75),
            "peel1": ("fix1", "PEEL", 0.1), "electrons": ("fix1", "ELECTRONS", 0.25), "jump": ("fix1", "JUMP", 0.5),
            "sticky": ("fix1", "STICKY", 0.75), "giving": ("fix1", "GIVING", 0.9),
            "steady": ("break2", "STEADY", 0.2), "glow": ("break2", "GLOW", 0.5), "why2": ("break2", "WHY", 0.7),
            "flash2": ("break2", "FLASH", 0.9),
            "sticks": ("fix2", "STICKS", 0.1), "slips": ("fix2", "SLIPS", 0.3), "again": ("fix2", "AGAIN", 0.5),
            "burst": ("fix2", "BURST", 0.8),
            "short": ("break3", "SHORT", 0.3), "gone": ("break3", "GONE", 0.5), "blink": ("break3", "BLINK", 0.7),
            "know": ("break3", "KNOW", 0.95),
            "sci": ("fix3", "SCIENTISTS", 0.2), "picture": ("fix3", "PICTURE", 0.7), "finger": ("fix3", "FINGER", 0.9),
            "normal": ("break4", "NORMAL", 0.2), "xrays4": ("break4", "XRAYS", 0.55), "where": ("break4", "WHERE", 0.8),
            "team": ("fix4", "TEAM", 0.1), "chamber": ("fix4", "CHAMBER", 0.4), "pumped": ("fix4", "PUMPED", 0.65),
            "showed": ("fix4", "SHOWED", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "dash": ("cta", "DASH", 0.8),
            "tape5": ("reveal", "TAPE", 0.1), "elec5": ("reveal", "ELECTRONS", 0.5), "jump5": ("reveal", "JUMP", 0.7),
            "s1": ("stat", "BILLIONTH", 0.2), "s2": ("stat", "FIRST", 0.55), "s3": ("stat", "1930", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "desk": ("tag", "DESK", 0.2), "nox": ("tag", "NO", 0.4), "hides": ("tag", "HIDES", 0.7), "end": ("tag", "END", 0.85)})
        T["flash0"] = max(T["flashes"], s("hook") + 1.4)                  # the air is out, the flashes start
        T["air4"] = max(T["pumped"] + 0.5, T["chamber"] + 1.1)              # fix4: the pump runs, then the air is gone
        T["show4"] = max(T["showed"], T["air4"] - 0.1)
        T["showed1"] = max(T["showed"], T["show4"] + 0.5)
        T["how1"] = max(T["how1"], s("break1") + 0.8)
        T["jump"] = max(T["jump"], s("fix1") + 0.6)
        T["giving1"] = max(T["giving"], T["jump"] + 0.9)
        T["why2"] = max(T["why2"], s("break2") + 0.9)
        T["flash2"] = max(T["flash2"], T["why2"] + 0.3)
        T["sticks"] = max(T["sticks"], s("fix2") + 0.1)
        T["burst1"] = max(T["burst"], T["slips"] + 0.6)
        T["know1"] = max(T["know"], s("break3") + 1.0)
        T["finger1"] = max(T["finger"], T["picture"] + 0.7)
        T["where1"] = max(T["where"], s("break4") + 1.0)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        self.slip_b2 = [T["flash2"] + 0.05, T["flash2"] + 0.75, T["flash2"] + 1.2]
        self.slip_t = slip_times(T["sticks"] + 0.2, e("fix2") + 0.4, 2.4, 3)
        self.cut(s("break1") - 0.12, "peel", 1)
        self.cut(s("break3") - 0.12, "eye", -1)
        self.cut(s("fix3") - 0.12, "finger", 1)
        self.cut(s("break4") - 0.12, "desk", -1)
        self.cut(s("fix4") - 0.12, "chamber", 1)
        self.cut(s("reveal") - 0.12, "peel", -1)
        self.cut(s("stat") - 0.12, "time", 1)
        self.cut(s("closer") - 0.12, "chamber", -1)
        self.cut(s("tag") - 0.2, "desk", 1)
        self.spans = [(T["how1"], T["giving1"]), (T["why2"], T["burst1"]), (T["know1"], T["finger1"]),
                      (T["where1"], T["showed1"])]
        self.shakes = [(T["flash0"], 0.3, 5), (T["giving1"], 0.3, 5), (T["burst1"], 0.3, 5), (T["picture"], 0.35, 6),
                       (T["show4"], 0.3, 6), (T["s1"], 0.25, 4), (s("closer") + 0.2, 0.35, 6), (T["hides"], 0.25, 4)]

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

    def say(self, c, key, x, y, size, col="#E2E8F0", align="left", a=1.0):
        s_ = self.L.get(key, key)
        if self.rtl:
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    def stick_val(self, tt):
        """0..1: how far the tape has stretched since its last slip (the saw tooth)."""
        ts = self.slip_t
        prev = max([x for x in ts if x <= tt], default=self.T["sticks"] - 0.2)
        nxt = min([x for x in ts if x > tt], default=prev + 0.5)
        return clamp((tt - prev) / max(nxt - prev, 0.25))

    # ------------------------------------------------------------------ set: chamber (hook, fix4, cta, closer)
    def draw_chamber(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "fix4", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 560), 0.3, 0.35
        self.bg(c, t)
        if ph == "hook":
            a0, a1, fl0, sd = s("hook") + 0.3, T["flash0"] - 0.1, T["flash0"], 1
        elif ph == "fix4":
            a0, a1, fl0, sd = T["chamber"] - 0.1, T["air4"], T["show4"], 2
        else:
            a0, a1, fl0, sd = 0.0, 0.1, s("cta"), 4
        k = prog(t, a0, a1)
        air = (1 - e_io(k)) if ph in ("hook", "fix4") else 0.0
        pumping = 1.0 if (ph in ("hook", "fix4") and 0 < k < 1) else 0.0
        fa = 0.62 + 0.38 * math.sin(t * 7.0) ** 2 if ph == "closer" else bursts(t, fl0, 5.0, sd)
        self.view(c, self.cam_for(ph, t))
        bell_jar(c, t, air, pumping, lit=fa)
        g = rig(c, (400, 850), 145, -55, (815, 610), w=38, spin=0.7 * t, tension=0.55, flow=t * 130.0)
        if fa > 0.01:
            gx, gy = gap_pt(g)
            flash(c, gx, gy, 0.85, fa, seed=1.7 + int(t * 5) * 0.9)
        c.restore()
        self.foot(c)

    def ui_chamber(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "vac", s("hook") + 0.3, T["flash0"] - 0.1, accent="#BFE3FF", size=52)
            self.chip(540, 330, "xrays", T["flash0"] - 0.1, s("break1") - 0.1, accent=XCOL, size=54)
        elif ph == "fix4":
            self.chip(540, 330, "chamber", T["team"] - 0.1, T["pumped"] - 0.2, accent="#BFE3FF", size=52)
            self.chip(540, 330, "pumped", T["pumped"] - 0.2, T["show4"] - 0.1, accent=HILITE, size=54)
            self.chip(540, 330, "showed", T["show4"] - 0.1, self.tl.e("fix4") + 0.5, accent=XCOL, size=54)
            self.badge("check", T["showed1"], s("cta") - 0.15, x=950, y=520)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: peel (break1, fix1, break2, fix2, reveal)
    def draw_peel(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break1", "fix1", "break2", "fix2", "reveal"):
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (420, 540), 0.3, 0.35
        self.bg(c, t)
        tension, spin, fl, ea = 0.55 + 0.05 * math.sin(t * 2.0), 0.9 * t, 0.0, 0.0
        if ph == "fix1":
            fl = bursts(t, T["giving"], 4.0, 5)
            ea = prog(t, T["jump"] - 0.1, T["jump"] + 0.3)
        elif ph == "break2":
            fl = max(pulse(t, self.slip_b2, 0.16), 0.0)
        elif ph == "fix2":
            tension = self.stick_val(t)
            steps = sum(e_io(prog(t, tj, tj + 0.12)) for tj in self.slip_t)
            spin = 0.9 * min(t, T["sticks"]) + 0.42 * steps
            fl = pulse(t, self.slip_t, 0.16)
            ea = max(pulse(t, self.slip_t, 0.45), 0.0)
        elif ph == "reveal":
            fl = bursts(t, T["jump5"] - 0.4, 3.0, 6)
            ea = prog(t, T["elec5"] - 0.3, T["elec5"] + 0.2)
        self.view(c, self.cam_for(ph, t))
        g = rig(c, (250, 690), 180, -50, (900, 520), w=44, spin=spin, tension=tension, flow=spin * 170.0)
        self.ui["g"] = g
        gx, gy = gap_pt(g)
        if ph == "break2" and t < T["flash2"]:                               # the glow it should make: steady
            add_glow(c, gx, gy, 120, XCOL, 0.30 * prog(t, T["steady"], T["steady"] + 0.4))
        electrons(c, t, g, a=ea, speed=2.2 if ph == "fix2" else 1.7)
        if fl > 0.01:
            flash(c, gx, gy, 0.7, fl, seed=2.1 + int(t * 6) * 0.7)
        c.restore()
        self.foot(c)

    def trace_rows(self, tt):
        """(pull, light) in 0..1 at the absolute time tt for the graph."""
        T = self.T
        pull = 0.5 if tt < T["sticks"] else 0.12 + 0.76 * self.stick_val(tt)
        if tt < T["flash2"]:
            light = 0.55
        else:
            light = 0.08 + 0.9 * max(pulse(tt, self.slip_b2, 0.14), pulse(tt, self.slip_t, 0.14))
        return pull, light

    def graph(self, c, t, tw):
        T, e = self.T, self.tl.e
        p = self.span(T["steady"] - 0.4, e("fix2") + 0.3, 0.35, 0.3)
        if p <= 0.01:
            return
        x0, y0, w, h = 90, 960, 900, 250
        v2.glass(c, x0, y0, w, h, r=26, a=p)
        rows = (("pull", y0 + 30, "#7DD3FC"), ("xr" if tw >= T["sticks"] else "light", y0 + 142, XCOL))
        for ri, (key, ry, col) in enumerate(rows):
            self.say(c, key, x0 + 24, ry + 22, 26, "#CBD5E1", "left", p)
            top, hh = ry + 30, 66
            c.drawRect(R(x0 + 24, top + hh, w - 48, 2), P("#FFFFFF", 0.18 * p))
            path = skia.Path()
            n = 110
            for i in range(n + 1):
                tt = tw - 4.2 + 4.2 * i / n
                v = self.trace_rows(tt)[ri]
                px, py = x0 + 24 + (w - 48) * i / n, top + hh * (1 - v)
                if i == 0:
                    path.moveTo(px, py)
                else:
                    path.lineTo(px, py)
            c.drawPath(path, P(col, 0.95 * p, stroke=5))
            v = self.trace_rows(tw)[ri]
            add_glow(c, x0 + w - 24, top + hh * (1 - v), 30, col, 0.7 * p)

    def ui_peel(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph not in self.CAMS:
            return
        cam = self.cam_for(ph, tw)
        g = self.ui.get("g")
        if ph == "break1":
            if g:
                fx_, fy_ = quad(g["p0"], g["ctrl"], g["end"], 0.55)
                self.label(*self.to_screen(cam, fx_, fy_ - g["w"] * 0.22), 790, 600, "plastic", T["plastic"] - 0.2,
                           T["how1"] - 0.3, accent="#CFE8FF", size=34)
                self.label(*self.to_screen(cam, fx_, fy_ + g["w"] * 0.40), 790, 910, "glue", T["glue"] - 0.2,
                           T["how1"] - 0.3, accent=AMBER, size=34)
            self.chip(540, 330, "how", T["how1"] - 0.3, s("fix1") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["how1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how1"], 1.0)
        elif ph == "fix1":
            self.chip(540, 330, "peel", T["peel1"] - 0.1, T["jump"] - 0.3, accent="#7DD3FC", size=50)
            self.chip(540, 330, "jump", T["jump"] - 0.3, s("break2") - 0.12, accent=GOOD, size=50)
            if g:
                rx, ry = g["rc"][0] + g["rad"] * math.cos(math.radians(g["ang"] + 25)), g["rc"][1] + g["rad"] * math.sin(math.radians(g["ang"] + 25))
                bx, by = quad(g["p0"], g["ctrl"], g["end"], 0.3)
                self.label(*self.to_screen(cam, rx, ry), 190, 1010, "rollside", T["jump"] - 0.1, s("break2") - 0.2,
                           accent=AMBER, size=32)
                self.label(*self.to_screen(cam, bx, by + g["w"] * 0.4), 850, 1010, "stickyside", T["sticky"] - 0.2,
                           s("break2") - 0.2, accent=ELEC, size=32)
            self.badge("check", T["giving1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "break2":
            self.chip(540, 330, "steady", T["steady"] - 0.3, T["glow"] - 0.2, accent="#7DD3FC", size=52)
            self.chip(540, 330, "steadyglow", T["glow"] - 0.2, T["why2"] - 0.2, accent=XCOL, size=48)
            self.chip(540, 330, "why", T["why2"] - 0.2, s("fix2") - 0.1, accent=WARN, size=52)
            self.badge("alert", T["why2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["why2"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "stickslip", T["sticks"] - 0.1, T["burst"] - 0.3, accent=HILITE, size=44)
            self.chip(540, 330, "burst", T["burst"] - 0.3, s("break3") - 0.12, accent=GOOD, size=40)
            self.badge("check", T["burst1"], s("break3") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "recap", T["tape5"] - 0.1, s("stat") - 0.1, accent=GOOD, size=42)
        if ph in ("break2", "fix2"):
            self.graph(c, t, tw)

    # ------------------------------------------------------------------ set: eye (break3)
    def draw_eye(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.25, 0.3
        self.bg(c, t, 0.5)
        self.view(c, self.cam_for("break3", t))
        lid = bump(t, T["blink"] - 0.05, T["blink"] + 0.4)
        eye(c, 540, 700, 1.5, lid)
        fa = bump(t, T["short"], T["short"] + 0.16)
        if fa > 0.01:
            flash(c, 245, 520, 0.7, fa, seed=0.8)
        fk = e_out(prog(t, T["short"] - 0.1, T["short"] + 0.4))
        bl = e_io(prog(t, T["gone"], T["blink"] + 0.6))
        self.say(c, "flashbar", 90, 1030, 30, XCOL, "left", fk)
        self.say(c, "blinkbar", 90, 1130, 30, "#7DD3FC", "left", fk)
        c.drawRRect(rr(330, 1002, 12, 38, 6), P("#FFFFFF", fk))
        add_glow(c, 336, 1021, 40, XCOL, 0.8 * fk)
        c.drawRRect(rr(330, 1102, 12 + 600 * bl, 38, 19), P("#7DD3FC", 0.95 * fk))
        q = prog(t, T["know1"] - 0.2, T["know1"] + 0.2)
        text(c, "?", 860, 540 - 12 * math.sin(t * 4), 170, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=12)
        c.restore()
        self.foot(c)

    def ui_eye(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "gone", T["short"] - 0.3, T["know1"] - 0.3, accent=XCOL, size=50)
        self.chip(540, 330, "know", T["know1"] - 0.3, s("fix3") - 0.1, accent=WARN, size=52)
        self.badge("alert", T["know1"], s("fix3") - 0.2, x=950, y=520)
        self.red(T["know1"], 1.0)

    # ------------------------------------------------------------------ set: finger (fix3)
    def draw_finger(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 560), 0.3, 0.35
        self.bg(c, t, 0.5)
        self.view(c, self.cam_for("fix3", t))
        pop = e_back(prog(t, T["sci"] - 0.1, T["sci"] + 0.45))
        hit = e_io(prog(t, T["picture"] - 0.05, T["picture"] + 0.5))
        fa = bursts(t, T["sci"], 4.0, 8) * (1 - hit) + bump(t, T["picture"] - 0.05, T["picture"] + 0.35)
        g = rig(c, (330, 560), 78, -30, (780, 520), w=30, spin=0.9 * t, tension=0.6, flow=t * 140.0)
        gx, gy = gap_pt(g, 0.22, 18)
        c.save()
        c.translate(0, 40 * (1 - pop))
        c.drawRRect(rr(300, 700, 560, 520, 36), P("#0B1220", 0.9 * clamp(pop)))
        c.drawRRect(rr(300, 700, 560, 520, 36), P("#7DD3FC", 0.45 * clamp(pop), stroke=4))
        if fa > 0.01:                                                    # the X-ray beam from the peel down to the finger
            beam = skia.Path()
            beam.moveTo(gx - 16, gy + 10)
            beam.lineTo(gx + 16, gy + 10)
            beam.lineTo(840, 1200)
            beam.lineTo(320, 1200)
            beam.close()
            c.drawPath(beam, lin_paint(0, gy, 0, 1200, [(XCOL, 0.42 * min(1.0, fa)), (XCOL, 0.06 * min(1.0, fa))]))
        finger(c, 580, 960, 1.05, clamp(pop), bones=hit)
        c.restore()
        if fa > 0.01:
            flash(c, gx, gy, 0.6, min(1.0, fa), seed=3.3 + int(t * 6) * 0.8)
        pw = bump(t, T["picture"] - 0.05, T["picture"] + 0.25)
        if pw > 0.01:
            c.drawRect(R(-200, -200, W + 400, H + 400), P("#FFFFFF", 0.45 * pw))
        c.restore()
        self.foot(c)

    def ui_finger(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "sci", T["sci"] - 0.1, T["picture"] - 0.3, accent="#7DD3FC", size=48)
        self.chip(540, 330, "finger", T["picture"] - 0.3, s("break4") - 0.12, accent=GOOD, size=50)
        self.badge("check", T["finger1"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: desk (break4, tag)
    def draw_desk(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "tag"):
            ph = "tag"
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.2, 0.3
        self.bg(c, t, 0.35)
        self.view(c, self.cam_for(ph, t))
        vrect(c, -300, 960, W + 600, 700, ["#6B5242", "#3A2B22", "#241A15"], [0.0, 0.18, 1.0])
        c.drawRect(R(-300, 960, W + 600, 5), P("#FFFFFF", 0.22))
        if ph == "break4":
            air_dots(c, 80, 470, 1000, 930, t, 1.0, n=70, seed=5)
            g = rig(c, (400, 770), 190, -50, (860, 560), w=44, spin=0.9 * t, tension=0.55, flow=t * 150.0)
            gx, gy = gap_pt(g)
            k = e_back(prog(t, T["xrays4"] - 0.2, T["xrays4"] + 0.3))
            if k > 0.01:                                                  # no flash: the sign says it
                c.drawCircle(gx, gy, 84 * k, P(WARN, 0.95, stroke=14))
                c.drawLine(gx - 60 * k, gy + 60 * k, gx + 60 * k, gy - 60 * k, P(WARN, 0.95, stroke=14))
            q = prog(t, T["where1"] - 0.2, T["where1"] + 0.2)
            text(c, "?", 800, 700 - 12 * math.sin(t * 4), 170, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=12)
        else:
            roll(c, 540, 770, 190, 1.0, 0.0)
            ex, ey = 540 + 190 * math.cos(math.radians(-35)), 770 + 190 * math.sin(math.radians(-35))
            hide = e_io(prog(t, T["hides"] - 0.1, T["hides"] + 0.6))
            tab = skia.Path()
            tab.moveTo(ex - 36, ey + 24)
            tab.quadTo(ex - 8, ey - 8, ex + 42, ey - 26)
            c.drawPath(tab, P(FILM, 0.7 * (1 - hide), stroke=26))
            c.drawPath(tab, P("#FFFFFF", 0.7 * (1 - hide), stroke=4))
            ring = bump(t, T["end"] - 0.6, T["end"] + 0.9)
            c.drawCircle(ex, ey, 70, P(HILITE, 0.9 * clamp(ring * 2), stroke=6))
            q = prog(t, T["hides"] + 0.3, T["hides"] + 0.7)
            text(c, "?", ex + 150, ey - 70 - 10 * math.sin(t * 4), 150, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B",
                 stroke_w=12)
        c.restore()
        self.foot(c, "#120D0B")

    def ui_desk(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "noxr", T["normal"] - 0.3, T["where1"] - 0.3, accent=WARN, size=46)
            self.chip(540, 330, "where", T["where1"] - 0.3, s("fix4") - 0.1, accent=HILITE, size=48)
            self.badge("alert", T["where1"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["where1"], 1.0)
        else:
            self.chip(540, 330, "desk", T["desk"] - 0.2, T["hides"] - 0.2, accent="#94A3B8", size=52)
            self.chip(540, 330, "hides", T["hides"] - 0.2, self.duration + 1, accent=HILITE, size=48)

    # ------------------------------------------------------------------ set: time (stat)
    def draw_time(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        cx, cy, rr_ = 540, 930, 215
        ring = skia.Path()
        ring.addCircle(cx, cy, 285)
        c.drawPath(ring, P("#FFFFFF", 0.16, stroke=10))
        an = -math.pi / 2 + (t * 2.2) % (2 * math.pi)                  # a second hand going round
        c.drawLine(cx, cy, cx + 285 * math.cos(an), cy + 285 * math.sin(an), P("#FFFFFF", 0.22, stroke=4))
        k = prog(t, T["s1"] - 0.2, T["s1"] + 0.3)
        a0 = -90.0
        c.drawArc(R(cx - 285, cy - 285, 570, 570), a0 - 1.2, 2.4, False, P(HILITE, 0.95 * k, stroke=16))
        add_glow(c, cx, cy - 285, 70, HILITE, 0.8 * k)
        g = rig(c, (cx, cy), rr_, -55, (cx + 330, cy - 330), w=40, spin=0.9 * t, tension=0.55, flow=t * 140.0, grip=False)
        fa = bursts(t, T["s1"] - 0.1, 3.0, 9)
        if fa > 0.01:
            gx, gy = gap_pt(g)
            flash(c, gx, gy, 0.7, fa, seed=4.4 + int(t * 6) * 0.6)
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 80.0), -22), (s("hook") + 0.3, sfx.whirr(1.5, 130.0, 240.0, 21), -16),
              (T["flash0"], sfx.pop(22), -5), (T["flash0"] + 0.02, sfx.sparkle(0.7, 9, 23), -9)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["how1"], sfx.womp(), -10),
               (T["how1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["jump"], sfx.sparkle(0.8, 9, 25), -10), (T["giving"], sfx.pop(26), -5),
               (T["giving1"], sfx.ding(), -8), (T["giving1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.05, sfx.tick(), -10), (T["why2"], sfx.womp(), -10), (T["why2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(tj, sfx.click(30 + i), -9) for i, tj in enumerate(self.slip_b2)]
        ev += [(tj, sfx.click(40 + i), -9) for i, tj in enumerate(self.slip_t) if tj < e("fix2")]
        ev += [(T["burst1"], sfx.ding(), -8), (T["burst1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 70), -6), (T["short"], sfx.pop(71), -4),
               (T["know1"], sfx.womp(), -10), (T["know1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 72), -6), (T["sci"], sfx.pop(73), -6),
               (T["picture"], sfx.pop(74), -3), (T["picture"] + 0.05, sfx.sparkle(0.9, 12, 75), -8),
               (T["finger1"], sfx.ding(), -8), (T["finger1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 76), -6), (T["xrays4"], sfx.buzz(0.3), -14),
               (T["where1"], sfx.womp(), -10), (T["where1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 77), -6), (T["chamber"] - 0.1, sfx.whirr(1.6, 130.0, 240.0, 78), -14),
               (T["show4"], sfx.pop(79), -5), (T["show4"] + 0.02, sfx.sparkle(0.7, 9, 80), -9),
               (T["showed1"], sfx.ding(), -8), (T["showed1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["jump5"], sfx.sparkle(0.8, 9, 95), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4),
               (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["hides"], sfx.womp(), -8)]
        return ev


NAME = "tapexray"
EPISODE = TapeXray
