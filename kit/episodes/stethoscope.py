"""Episode 142 - how a stethoscope hears a heart (1816: René Laennec could not put his ear on a young woman's chest and rolled
paper into a tube; a wooden tube; two bendy tubes with soft tips in the 1850s; a little cup for low sounds and a flat disc for
high ones; the tube carries the sound to your ears and keeps the room's noise out - Lemelson-MIT, EBSCO, PBS NewsHour,
Linda Hall Library, Cleveland Clinic).  v2 look, look-3 finish.  A made-up doctor and patient, faceless, no portrait, no
brand, and no word "amplify" anywhere (the tube carries the sound, it does not make it louder).

Sets: roll (hook: the roll of paper), ward (break1: the doctor cannot put his ear on the chest, the heartbeat fades in the
air; fix1: a paper tube carries it; break2: paper is floppy, sound leaks out; fix2: a wooden tube keeps the sound in and the room
out; break3: one tube, one ear, noise leaks into the other; fix3: two bendy tubes, soft tips seal both ears), chest (break4: low
and high sounds meet a plain tube end; fix4: a little cup for low, a flat disc for high), full (cta, reveal, closer: the whole
stethoscope, the sound path, the room kept out), time (stat: 1816 to today), kid (tag: a child listens to dad through a kitchen roll).
"""
from v2_base import *  # noqa: F401,F403

SKIN = "#E8B48A"
SCRUBS = "#2F7F9C"
GOWN = "#A9C1E3"
PAPER = "#D6BC8A"
WOOD = "#B9803F"
RUBBER = "#FB923C"
METAL = "#D5DCE8"
SOUND = "#FF8FA3"
NOISE = "#A78BFA"
LOWC, HIGHC = "#60A5FA", "#FBBF24"
HEAD = (540, 585, 112)
EAR_L, EAR_R = (424, 612), (656, 612)
CHEST = (540, 1004)


# ---------------------------------------------------------------------------------------------- small helpers
def foot(c, col="#0B1030"):
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [col, "#05070F"]))


def bz(p0, p1, p2, p3, n=44):
    pts = []
    for i in range(n + 1):
        u = i / n
        w = 1 - u
        pts.append((w ** 3 * p0[0] + 3 * w * w * u * p1[0] + 3 * w * u * u * p2[0] + u ** 3 * p3[0],
                    w ** 3 * p0[1] + 3 * w * w * u * p1[1] + 3 * w * u * u * p2[1] + u ** 3 * p3[1]))
    return pts


def at(pts, u):
    u = clamp(u)
    f = u * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    k = f - i
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k


def stroke_pts(c, pts, col, w, a=1.0):
    if a <= 0:
        return
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    c.drawPath(path, P(col, a, stroke=w))


def tube(c, pts, col, w, a=1.0):
    """A tube along pts: dark outline, body, soft light stripe."""
    stroke_pts(c, pts, shade(col, -0.5), w + 9, a)
    stroke_pts(c, pts, col, w, a)
    stroke_pts(c, [(x - w * 0.17, y - w * 0.12) for x, y in pts], shade(col, 0.5), w * 0.24, a * 0.55)


def beat(t, bpm=74):
    ph = (t * bpm / 60.0) % 1.0
    return max(math.exp(-((ph - 0.04) / 0.05) ** 2), 0.65 * math.exp(-((ph - 0.27) / 0.05) ** 2))


def flow(c, pts, t, col, n=7, speed=0.5, r=9.0, a=1.0, rev=False):
    """Bright sound dots running along a path."""
    if a <= 0:
        return
    for i in range(n):
        u = (t * speed + i / n) % 1.0
        x, y = at(pts, 1 - u if rev else u)
        add_glow(c, x, y, r * 3.2, col, 0.75 * a)
        c.drawCircle(x, y, r, P("#FFFFFF", 0.95 * a))
        c.drawCircle(x, y, r * 0.6, P(col, a))


def leak(c, pts, t, col, a=1.0, n=14):
    """Sound dots slipping out through the sides of a floppy tube."""
    for i in range(n):
        u = (t * 0.7 + i / n) % 1.0
        x, y = at(pts, 0.1 + 0.8 * ((i * 0.37) % 1.0))
        side = -1 if i % 2 == 0 else 1
        d = 26 + 150 * u
        add_glow(c, x + side * d, y - d * 0.3, 34, col, 0.9 * (1 - u) * a)
        c.drawCircle(x + side * d, y - d * 0.3, 5 + 9 * (1 - u), P("#FFFFFF", 0.95 * (1 - u) * a))
        c.drawCircle(x + side * d, y - d * 0.3, 3 + 5 * (1 - u), P(col, (1 - u) * a))


def rings(c, x, y, t, col, a=1.0, n=3, period=0.82, r0=70, rmax=430):
    for i in range(n):
        u = ((t / period) + i / n) % 1.0
        r = r0 + (rmax - r0) * u
        c.drawCircle(x, y, r, P(col, a * (1 - u) ** 1.2, stroke=11 * (1 - 0.5 * u)))


def wave_line(c, x0, x1, y, amp, wl, t, col, a=1.0, w=7, speed=240.0, fade=None):
    """A sine wave train between x0 and x1; fade = x where it ends in a fade-out."""
    pts = []
    n = 70
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, y + amp * math.sin((x - speed * t * (1 if x1 > x0 else -1)) / wl * 2 * math.pi)))
    stroke_pts(c, pts, col, w, a)
    stroke_pts(c, pts, "#FFFFFF", w * 0.35, a * 0.55)


def noise_arrow(c, x0, y0, x1, y1, t, a=1.0, col=NOISE, wid=7):
    """A wavy arrow: room noise."""
    if a <= 0:
        return
    n = 30
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    pts = []
    for i in range(n + 1):
        u = i / n
        wv = math.sin(u * 19 - t * 13) * 9 * math.sin(u * math.pi)
        pts.append((x0 + dx * u + nx * wv, y0 + dy * u + ny * wv))
    stroke_pts(c, pts, col, wid, a)
    ang = math.atan2(dy, dx)
    tri = [(x1 + math.cos(ang) * 22, y1 + math.sin(ang) * 22), (x1 + math.cos(ang + 2.6) * 24, y1 + math.sin(ang + 2.6) * 24),
           (x1 + math.cos(ang - 2.6) * 24, y1 + math.sin(ang - 2.6) * 24)]
    poly(c, tri, col, a)


def bounce(c, x0, y0, wx, wy, rx, ry, t, a=1.0):
    """Noise runs at a wall (wx, wy), flashes, and goes back to (rx, ry), weaker."""
    if a <= 0:
        return
    noise_arrow(c, x0, y0, wx, wy, t, a)
    k = 0.5 + 0.5 * math.sin(t * 9)
    add_glow(c, wx, wy, 52, "#FFFFFF", 0.5 * a * (0.5 + 0.5 * k))
    noise_arrow(c, wx, wy, rx, ry, t + 0.3, a * 0.4, wid=5)


def no_sign(c, x, y, r, a=1.0, t=0.0):
    if a <= 0:
        return
    pr = 1 + 0.05 * math.sin(t * 8)
    add_glow(c, x, y, r * 2.2, WARN, 0.5 * a)
    c.drawCircle(x, y, r * pr, P("#0B1220", 0.82 * a))
    c.drawCircle(x, y, r * pr + r * 0.2, P("#FFFFFF", 0.95 * a, stroke=r * 0.1))
    c.drawCircle(x, y, r * pr, P(WARN, a, stroke=r * 0.2))
    c.drawLine(x - r * 0.62, y + r * 0.62, x + r * 0.62, y - r * 0.62, P(WARN, a, stroke=r * 0.2))


# ---------------------------------------------------------------------------------------------- the people
def doctor(c, t, gl=0.0, gr=0.0, gcol="#FFD43B", tilt=0.0):
    """Front view, faceless: scrubs, neck, head, hair, two ears that glow when sound reaches them."""
    x, y, r = HEAD
    c.drawRRect(rr(x - 300, y + 100, 600, 360, 140), lin_paint(0, y + 100, 0, y + 460, [shade(SCRUBS, 0.22), SCRUBS, shade(SCRUBS, -0.35)]))
    c.drawPath(_vneck(x, y + 104), P(shade(SCRUBS, -0.3), 0.8))
    box(c, x - 36, y + 64, 72, 70, shade(SKIN, -0.14), r=16)
    c.save()
    c.translate(x, y + 90)
    c.rotate(tilt)
    c.translate(-x, -(y + 90))
    for sd, g in ((-1, gl), (1, gr)):
        ex, ey = x + sd * (r + 4), y + 22
        if g > 0:
            add_glow(c, ex, ey, 110, gcol, 0.95 * g)
        c.drawCircle(ex, ey, 26, rad_paint(ex - 6, ey - 8, 42, [shade(SKIN, 0.12), SKIN, shade(SKIN, -0.3)]))
        c.drawCircle(ex + sd * 2, ey + 2, 11, P(shade(SKIN, -0.3), 0.6))
    c.drawCircle(x, y, r, rad_paint(x - 36, y - 46, r * 1.7, [shade(SKIN, 0.22), SKIN, shade(SKIN, -0.3)]))
    hair = skia.Path()
    hair.moveTo(x - r + 2, y - 6)
    hair.cubicTo(x - r - 14, y - r * 1.5, x + r + 14, y - r * 1.5, x + r - 2, y - 6)
    hair.cubicTo(x + r * 0.7, y - r * 0.66, x - r * 0.7, y - r * 0.66, x - r + 2, y - 6)
    hair.close()
    c.drawPath(hair, lin_paint(x - r, 0, x + r, 0, ["#4A3426", "#2B1D14", "#1A110B"]))
    c.restore()


def _vneck(x, y):
    p = skia.Path()
    p.moveTo(x - 58, y)
    p.lineTo(x, y + 92)
    p.lineTo(x + 58, y)
    p.close()
    return p


def patient(c, t, show_heart=True):
    """The top of the patient under the doctor: gown, a window into the chest, the beating heart."""
    c.drawRRect(rr(90, 1010, 900, 430, 170), lin_paint(0, 1010, 0, 1440, [shade(GOWN, 0.25), GOWN, shade(GOWN, -0.35)]))
    cx, cy = CHEST[0], 1128
    c.drawCircle(cx, cy, 124, P("#0A1226", 0.94))
    c.drawCircle(cx, cy, 124, P("#7DD3FC", 0.9, stroke=6))
    c.drawArc(R(cx - 98, cy - 84, 196, 130), 205, 130, False, P("#7DD3FC", 0.25, stroke=5))
    if show_heart:
        heart(c, cx, cy + 4, 1.0 + 0.24 * beat(t), 1.0)


def paper_roll(c, x, y, ang, s=1.0, a=1.0):
    """A sheet of paper rolled into a tube (a hero close-up)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    L, Rr = 440, 74
    contact_shadow(c, 0, Rr + 34, L * 0.9, 0.35 * a)
    c.drawRRect(rr(-L / 2, -Rr, L, 2 * Rr, 30), lin_paint(0, -Rr, 0, Rr, ["#E8D5A8", "#D2B887", "#A98F5C", "#6F5B38"], [0, 0.3, 0.75, 1.0], a))
    for k in range(6):
        yy = -Rr + 24 + k * 22
        c.drawLine(-L / 2 + 40, yy, L / 2 - 110 - (k % 3) * 34, yy, P("#4A3B20", 0.4 * a, stroke=4))
    c.drawLine(-L / 2 + 20, -Rr * 0.2, L / 2 - 40, Rr * 0.5, P("#4A3B20", 0.45 * a, stroke=3))
    c.drawOval(R(L / 2 - 36, -Rr, 72, 2 * Rr), P("#E3CE9C", a))
    sp = skia.Path()
    for i in range(0, 121):                                                        # the sheet seen end on: one spiral
        th = i / 120.0 * 6.2 * math.pi
        rr_ = 0.06 + 0.94 * (1 - i / 120.0)
        px, py = L / 2 + math.cos(th) * 34 * rr_, math.sin(th) * Rr * rr_
        sp.moveTo(px, py) if i == 0 else sp.lineTo(px, py)
    c.drawPath(sp, P("#6B5630", 0.9 * a, stroke=4))
    c.drawOval(R(L / 2 - 36, -Rr, 72, 2 * Rr), P("#6B5630", 0.8 * a, stroke=4))
    c.restore()


# ---------------------------------------------------------------------------------------------- the tools
DISC_Y = 340
STEM_PTS = [(0, 0), (0, 100), (0, DISC_Y - 130)]
LT_RUB = bz((0, 4), (-8, -100), (-238, -120), (-254, -250))
LT_MET = bz((-254, -250), (-272, -372), (-204, -468), (-94, -490))
RT_RUB = [(-x, y) for x, y in LT_RUB]
RT_MET = [(-x, y) for x, y in LT_MET]


def stetho(c, x, y, s, t, a=1.0, glow=0.0, flow_on=0.0, seal=0.0):
    """The whole stethoscope, front view, Y at (x, y). glow: soft light on it; flow_on: sound dots run from the chest piece to
    both ears; seal: the ear tips glow green."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    contact_shadow(c, 0, DISC_Y + 150, 420, 0.4)
    if glow > 0:
        add_glow(c, 0, 120, 640, "#FFD9A0", 0.22 * glow)
    tube(c, STEM_PTS, RUBBER, 44)
    tube(c, LT_RUB, RUBBER, 40)
    tube(c, RT_RUB, RUBBER, 40)
    tube(c, LT_MET, METAL, 28)
    tube(c, RT_MET, METAL, 28)
    c.drawRRect(rr(-36, -28, 72, 54, 16), lin_paint(0, -28, 0, 26, ["#5B6377", "#2B3142", "#171B27"]))
    c.drawRRect(rr(-36, -28, 72, 54, 16), P("#FFFFFF", 0.25, stroke=2.5))
    for sd, mp in ((-1, LT_MET), (1, RT_MET)):
        ex, ey = mp[-1]
        if seal > 0:
            add_glow(c, ex + sd * 8, ey + 4, 70, GOOD, 0.8 * seal)
        c.drawCircle(ex + sd * 16, ey + 9, 28, rad_paint(ex + sd * 12, ey, 40, ["#FFFFFF", "#E2E8F0", "#94A3B8"]))
        c.drawCircle(ex + sd * 16, ey + 9, 28, P("#64748B", 0.9, stroke=3))
    cx, cy = 0, DISC_Y                                                              # the chest piece, face on
    c.drawCircle(cx, cy + 12, 154, P("#000000", 0.35, blur=14))
    c.drawCircle(cx, cy, 152, rad_paint(cx - 44, cy - 56, 214, ["#F4F6FA", "#BFC8D8", "#5C6578"]))
    c.drawCircle(cx, cy, 152, P("#E8EDF5", 0.9, stroke=4))
    c.drawCircle(cx, cy, 118, rad_paint(cx - 30, cy - 38, 170, ["#DCE3EE", "#8B96AB", "#3B4356"]))
    c.drawCircle(cx, cy, 118, P("#2B3142", 0.55, stroke=5))
    c.drawArc(R(cx - 98, cy - 98, 196, 196), 200, 70, False, P("#FFFFFF", 0.6, stroke=8))
    c.drawCircle(cx, cy, 20, P("#1F2635"))
    if flow_on > 0:
        up = [(0, DISC_Y - 20), (0, DISC_Y - 130), (0, 100), (0, 4)]
        flow(c, up + LT_RUB[1:] + LT_MET[1:], t, SOUND, n=9, speed=0.34, r=8, a=flow_on)
        flow(c, up + RT_RUB[1:] + RT_MET[1:], t + 0.21, SOUND, n=9, speed=0.34, r=8, a=flow_on)
    if a < 1:
        c.restore()
    c.restore()


def chestpiece(c, x, y, s, cupk, diskk, t):
    """Side view: a little cup on the left, a flat disc on the right, one stem up to the tube. cupk / diskk 0..1 = how far
    each side has slid in."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    tube(c, [(0, -560), (0, -300), (0, -70)], RUBBER, 40)
    c.drawRRect(rr(-30, -96, 60, 56, 16), lin_paint(0, -96, 0, -40, ["#6B7388", "#2B3142"]))
    c.drawCircle(0, 0, 68, rad_paint(-18, -24, 100, ["#F4F6FA", "#AEB8CC", "#4B5468"]))
    c.drawCircle(0, 0, 68, P("#E8EDF5", 0.9, stroke=4))
    if cupk > 0:
        c.save()
        c.translate(-120 * (1 - cupk), 0)
        cup = skia.Path()
        cup.moveTo(-40, -40)
        cup.lineTo(-210, -88)
        cup.lineTo(-210, 88)
        cup.lineTo(-40, 40)
        cup.close()
        c.saveLayerAlpha(None, int(255 * clamp(cupk * 2)))
        c.drawPath(cup, lin_paint(0, -88, 0, 88, ["#F4F6FA", "#AEB8CC", "#4B5468"]))
        c.drawOval(R(-232, -92, 44, 184), P("#0A1226"))
        c.drawOval(R(-232, -92, 44, 184), P("#E8EDF5", 1, stroke=6))
        c.drawOval(R(-222, -68, 24, 136), P(LOWC, 0.35))
        c.restore()
        c.restore()
    if diskk > 0:
        c.save()
        c.translate(120 * (1 - diskk), 0)
        c.saveLayerAlpha(None, int(255 * clamp(diskk * 2)))
        c.drawOval(R(34, -178, 100, 356), P("#6B7388"))                                       # the thickness behind the face
        c.drawOval(R(56, -178, 100, 356), rad_paint(100, -70, 220, ["#F4F6FA", "#B8C2D4", "#566076"]))
        c.drawOval(R(56, -178, 100, 356), P("#E8EDF5", 1, stroke=6))
        c.drawOval(R(76, -146, 60, 292), P(HIGHC, 0.3))
        c.drawArc(R(66, -150, 80, 150), 210, 80, False, P("#FFFFFF", 0.6, stroke=6))
        c.restore()
        c.restore()
    c.restore()


def neck_loop(c, x, y, u):
    """A stethoscope worn round the neck of a person (feet at y, height 140 * u): two tubes meeting at a chest piece."""
    top = y - 112 * u
    pts = bz((x - 20 * u, top), (x - 36 * u, top + 60 * u), (x - 8 * u, top + 70 * u), (x, top + 78 * u), 20)
    pts2 = [(2 * x - px, py) for px, py in pts]
    tube(c, pts, RUBBER, 9 * u)
    tube(c, pts2, RUBBER, 9 * u)
    c.drawCircle(x, top + 86 * u, 12 * u, rad_paint(x - 3 * u, top + 82 * u, 22 * u, ["#F4F6FA", "#AEB8CC", "#4B5468"]))


def lungs(c, x, y, sc, a=1.0, col="#F9A8B8"):
    """Two lungs and the windpipe (the source of the high sounds)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    c.drawRRect(rr(-9, -78, 18, 80, 8), P(shade(col, -0.25), a))
    for sd in (-1, 1):
        p = skia.Path()
        p.moveTo(sd * 12, -44)
        p.cubicTo(sd * 96, -78, sd * 120, 44, sd * 74, 86)
        p.cubicTo(sd * 44, 106, sd * 14, 86, sd * 12, 40)
        p.close()
        c.drawPath(p, lin_paint(0, -78, 0, 106, [shade(col, 0.2), col, shade(col, -0.32)], None, a))
        c.drawLine(sd * 24, -20, sd * 70, 40, P(shade(col, -0.35), 0.5 * a, stroke=5))
        c.drawLine(sd * 24, 6, sd * 62, 62, P(shade(col, -0.35), 0.5 * a, stroke=5))
    c.restore()


def kitchen_roll(c, x0, y0, x1, y1, w, a=1.0):
    """A cardboard tube between two points."""
    if a <= 0:
        return
    stroke_pts(c, [(x0, y0), (x1, y1)], "#6E5638", w + 8, a)
    stroke_pts(c, [(x0, y0), (x1, y1)], "#D8B98A", w, a)
    stroke_pts(c, [(x0 - w * 0.2, y0 - w * 0.1), (x1 - w * 0.2, y1 - w * 0.1)], "#F6E7C8", w * 0.22, a * 0.7)
    for k in range(1, 6):
        f = k / 6.0
        px, py = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        c.drawLine(px - w * 0.5, py + w * 0.25, px + w * 0.5, py - w * 0.25, P("#8A6B45", 0.45 * a, stroke=2.5))


# ---------------------------------------------------------------------------------------------- the episode
class Stethoscope(EpisodeV2):
    BUILD_NO = 142
    LOOK = 3
    FIRST_SET = "roll"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "STETHOSCOPE", "ar_sa": "سماعة الدكتور"}
    EMPH = {"en": ["PAPER", "TUBE", "FLOPPY", "WOODEN", "FIRM", "NOISE", "ONE", "TWO", "SOFT", "SEAL", "LOW", "HIGH", "CUP",
                   "DISC", "FOLLOW", "SEALED", "1816", "CONGRATS", "YOURSELF", "KID", "DAD", "HEART"],
            "ar_sa": ["ورق", "الأنبوب", "طري", "خشب", "القاسية", "ضجة", "الواحد", "أنبوبين", "الطرية", "تسد", "واطي", "عالي",
                      "كاس", "قرص", "تابعنا", "المقفل", "مبروك", "بنفسك", "طفل", "أبوه", "القلب"]}
    KEYS = {"ar_sa": {
        ("hook", "STETHOSCOPE"): "سماعة", ("hook", "PAPER"): "ورق",
        ("break1", "DOCTOR"): "دكتور", ("break1", "EAR"): "أذنه", ("break1", "CHEST"): "صدر", ("break1", "HEART"): "القلب",
        ("fix1", "ROLLED"): "لف", ("fix1", "TUBE"): "الأنبوب", ("fix1", "CARRIED"): "فوصل", ("fix1", "EAR"): "لأذنه",
        ("break2", "FLOPPY"): "طري", ("break2", "HOLD"): "يبقى",
        ("fix2", "WOODEN"): "خشب", ("fix2", "FIRM"): "القاسية", ("fix2", "KEEP"): "تحبس", ("fix2", "NOISE"): "ضجة",
        ("break3", "ONE"): "الواحد", ("break3", "NOISE"): "والضجة", ("break3", "LEAKS"): "تدخل",
        ("fix3", "TWO"): "أنبوبين", ("fix3", "SOFT"): "الطرية", ("fix3", "SEAL"): "تسد", ("fix3", "STAYS"): "الأذن",
        ("break4", "LOW"): "واطي", ("break4", "HIGH"): "عالي", ("break4", "BOTH"): "تسمعها",
        ("fix4", "SIDES"): "وجهين", ("fix4", "CUP"): "كاس", ("fix4", "LOW"): "الواطية", ("fix4", "DISC"): "قرص",
        ("fix4", "HIGH"): "للعالية",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BABY"): "السونار",
        ("reveal", "HEARS"): "تسمع", ("reveal", "SEALED"): "المقفل", ("reveal", "CARRIES"): "يوصل", ("reveal", "ROOM"): "الغرفة",
        ("stat", "1816"): "قبل", ("stat", "HUNDRED"): "مئتين", ("stat", "NECKS"): "رقاب",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "KID"): "طفل", ("tag", "KITCHEN"): "مطبخ", ("tag", "DAD"): "أبوه"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a baby scan"),
                   "stat": [("1816", "THE PAPER TUBE"), ("200+", "YEARS LATER"), ("1", "SEALED TUBE")],
                   "L": {"name": "STETHOSCOPE", "paperroll": "BEGAN AS A ROLL OF PAPER", "y1816": "PARIS, 1816",
                         "noear": "NO EAR ON THE CHEST", "howhear": "HOW TO HEAR THE HEART?",
                         "papertube": "A PAPER TUBE", "carries": "THE TUBE CARRIES THE SOUND", "floppy": "PAPER IS FLOPPY",
                         "leak": "THE SOUND LEAKS OUT", "wood": "A WOODEN TUBE", "firm": "FIRM WALLS KEEP THE SOUND IN",
                         "noiseout": "AND THE ROOM'S NOISE OUT", "oneear": "ONE TUBE, ONE EAR", "noiseleak": "NOISE STILL LEAKS IN",
                         "twotubes": "TWO BENDY TUBES", "softtips": "SOFT TIPS SEAL THE EARS", "stays": "THE ROOM STAYS OUT",
                         "lowhigh": "LOW SOUNDS AND HIGH SOUNDS", "onetool": "ONE TOOL FOR BOTH?", "twosides": "TWO SIDES, TWO JOBS",
                         "cup": "CUP: LOW", "disc": "DISC: HIGH", "sealed": "A SEALED TUBE",
                         "carry2": "CARRIES THE SOUND TO YOUR EARS", "keepsout": "AND KEEPS THE ROOM OUT",
                         "neck": "STILL AROUND DOCTORS' NECKS", "kid": "A KID", "roll": "KITCHEN ROLL", "dad": "LISTENING TO DAD",
                         "t1816": "1816", "t1850": "1850s", "today": "TODAY", "lowl": "LOW", "highl": "HIGH"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: جهاز السونار"),
                      "stat": [("1816", "الأنبوب الورق"), ("200+", "سنة بعدها"), ("1", "أنبوب مقفل")],
                      "L": {"name": "سماعة الدكتور", "paperroll": "بدت من ورق ملفوف", "y1816": "باريس، 1816",
                            "noear": "ما يحط أذنه على الصدر", "howhear": "كيف يسمع القلب؟",
                            "papertube": "أنبوب من ورق", "carries": "الأنبوب يوصل الصوت", "floppy": "الورق طري",
                            "leak": "الصوت يطلع من الجوانب", "wood": "أنبوب من خشب", "firm": "الجدران القاسية تحبس الصوت",
                            "noiseout": "وتمنع ضجة الغرفة", "oneear": "أنبوب واحد لأذن واحدة", "noiseleak": "الضجة تدخل من الثانية",
                            "twotubes": "أنبوبين مرنين", "softtips": "الأطراف الطرية تسد الأذن", "stays": "ضجة الغرفة برا",
                            "lowhigh": "أصوات واطية وأصوات عالية", "onetool": "أداة وحدة لهم كلهم؟", "twosides": "وجهين، وكل واحد له شغل",
                            "cup": "كاس: واطي", "disc": "قرص: عالي", "sealed": "أنبوب مقفل",
                            "carry2": "يوصل الصوت لأذنك", "keepsout": "ويمنع ضجة الغرفة",
                            "neck": "ولسا في رقاب الأطباء", "kid": "طفل", "roll": "ورق مطبخ", "dad": "يسمع قلب أبوه",
                            "t1816": "1816", "t1850": "1850s", "today": "اليوم", "lowl": "واطي", "highl": "عالي"}}}

    # camera = (focus x, focus y, zoom): the focus point is drawn at screen (540, 750)
    FOC = {"break1": ((540, 800, 1.0), (520, 790, 1.1)), "fix1": ((470, 800, 1.16), (450, 770, 1.28)),
           "break2": ((470, 800, 1.2), (480, 790, 1.12)), "fix2": ((500, 800, 1.14), (540, 790, 1.02)),
           "break3": ((590, 760, 1.12), (610, 740, 1.2)), "fix3": ((540, 780, 1.04), (540, 750, 1.14))}

    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "stetho": ("hook", "STETHOSCOPE", 0.2), "paper": ("hook", "PAPER", 0.8),
            "doctor": ("break1", "DOCTOR", 0.1), "ear1": ("break1", "EAR", 0.38), "chest1": ("break1", "CHEST", 0.62),
            "heart1": ("break1", "HEART", 0.95),
            "rolled": ("fix1", "ROLLED", 0.1), "tube1": ("fix1", "TUBE", 0.3), "carried": ("fix1", "CARRIED", 0.62),
            "toear": ("fix1", "EAR", 0.95),
            "floppy": ("break2", "FLOPPY", 0.35), "hold": ("break2", "HOLD", 0.8),
            "wooden": ("fix2", "WOODEN", 0.15), "firm": ("fix2", "FIRM", 0.38), "keep": ("fix2", "KEEP", 0.55),
            "noise2": ("fix2", "NOISE", 0.88),
            "one": ("break3", "ONE", 0.12), "noise3": ("break3", "NOISE", 0.72), "leaks": ("break3", "LEAKS", 0.9),
            "two": ("fix3", "TWO", 0.2), "soft": ("fix3", "SOFT", 0.5), "seal": ("fix3", "SEAL", 0.65),
            "stays": ("fix3", "STAYS", 0.92),
            "low": ("break4", "LOW", 0.4), "high": ("break4", "HIGH", 0.65), "both": ("break4", "BOTH", 0.93),
            "sides": ("fix4", "SIDES", 0.15), "cup": ("fix4", "CUP", 0.42), "low4": ("fix4", "LOW", 0.55),
            "disc": ("fix4", "DISC", 0.75), "high4": ("fix4", "HIGH", 0.93),
            "follow": ("cta", "FOLLOW", 0.1), "scan": ("cta", "BABY", 0.8),
            "hears": ("reveal", "HEARS", 0.2), "sealed": ("reveal", "SEALED", 0.4), "carries": ("reveal", "CARRIES", 0.55),
            "room": ("reveal", "ROOM", 0.9),
            "s1": ("stat", "1816", 0.1), "s2": ("stat", "HUNDRED", 0.4), "s3": ("stat", "NECKS", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_kid": ("tag", "KID", 0.2), "t_roll": ("tag", "KITCHEN", 0.5), "t_dad": ("tag", "DAD", 0.93)})
        T["b1"] = max(T["heart1"], s("break1") + 0.9)
        T["f1"] = min(max(T["toear"], T["carried"] + 0.5), s("break2") - 0.4)
        T["b2"] = max(T["hold"], s("break2") + 0.8)
        T["f2"] = min(max(T["noise2"] + 0.6, T["firm"] + 1.0), s("break3") - 0.4)
        T["b3"] = max(T["leaks"], s("break3") + 0.8)
        T["f3"] = min(max(T["stays"], T["seal"] + 0.6), s("break4") - 0.4)
        T["b4"] = max(T["both"], s("break4") + 0.9)
        T["f4"] = min(max(T["high4"], T["disc"] + 0.5), s("cta") - 0.2)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        self.cut(s("break1") - 0.12, "ward", 1)
        self.cut(s("break4") - 0.12, "chest", -1)
        self.cut(s("cta") - 0.12, "full", 1)
        self.cut(s("stat") - 0.12, "time", -1)
        self.cut(s("closer") - 0.12, "full", 1)
        self.cut(s("tag") - 0.2, "kid", -1)
        self.spans = [(T["b1"], T["f1"]), (T["b2"], T["f2"]), (T["b3"], T["f3"]), (T["b4"], T["f4"])]
        self.shakes = [(T["paper"], 0.3, 5), (T["b1"], 0.3, 5), (T["f1"], 0.3, 4), (T["b2"], 0.3, 5), (T["f2"], 0.3, 5),
                       (T["b3"], 0.3, 5), (T["f3"], 0.3, 5), (T["b4"], 0.3, 5), (T["f4"], 0.3, 6), (T["cong2"] + 0.05, 0.35, 6),
                       (T["t_dad"], 0.3, 5)]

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
        (ax, ay, az), (bx, by, bz_) = self.FOC.get(ph, self.FOC["break1"])
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph))) if ph in self.FOC else 0.0
        fx, fy, z = lerp(ax, bx, k), lerp(ay, by, k), lerp(az, bz_, k)
        return (fx, fy + 210.0 / z, z)

    # ------------------------------------------------------------------ set: roll (hook)
    def draw_roll(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 770, 640, "#FFD9A0", 0.2)
        vrect(c, 0, 1170, W, 100, ["#3B2A22", "#1C1411"])
        c.drawRect(R(0, 1170, W, 5), P("#FFFFFF", 0.14))
        sw = 1 - e_io(prog(t, T["paper"] - 0.45, T["paper"] + 0.05))                 # "The stethoscope began as ..." - then it is a roll
        if sw > 0:
            stetho(c, 540, 836, 0.82, t, sw, glow=1.0)
        k = e_back(prog(t, T["paper"] - 0.2, T["paper"] + 0.5))
        zoom = 1.55 + 0.1 * prog(t, T["paper"], e("hook") + 0.5)
        paper_roll(c, 540, 810 + 9 * math.sin(t * 1.7), -13 + 5 * prog(t, T["paper"], e("hook")), zoom * k)
        rng = random.Random(4)
        for i in range(14):                                                                        # warm dust in the light
            px = 120 + rng.random() * 840
            py = 380 + rng.random() * 620 - ((t * 24 + i * 40) % 90)
            add_glow(c, px, py, 9 + 8 * rng.random(), "#FFE9B8", 0.5 * (0.5 + 0.5 * math.sin(t * 2 + i)))
        foot(c, "#1C1411")

    def ui_roll(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "name", T["stetho"] - 0.3, T["paper"] - 0.3, accent=HILITE, size=60)
        self.chip(540, 330, "paperroll", T["paper"] - 0.3, s("break1") - 0.1, accent="#F3E3C0", size=48)

    # ------------------------------------------------------------------ set: ward (break1 .. fix3)
    def draw_ward(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in self.FOC:
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (540, 330), 0.22, 0.3
        self.view(c, self.cam_for(ph, t))
        vrect(c, -300, -300, 1680, 1860, ["#0C1230", "#1B2250", "#232B66"])
        add_glow(c, 540, 700, 700, "#6D7FE0", 0.18)
        def fade_in(lab):
            return prog(t, s(lab) - 0.05, s(lab) + 0.4)
        paper_k = fade_in("fix1") * (1 - fade_in("fix2"))                  # the paper tube: fix1 and break2
        wood_k = fade_in("fix2") * (1 - fade_in("fix3"))                   # the wooden tube: fix2 and break3
        two_k = fade_in("fix3")                                            # two bendy tubes: fix3
        patient(c, t)
        # --- the sound leaving the chest (small rings near the chest while the sound is in a tube)
        if ph != "break1":
            rings(c, CHEST[0], 1128, t, SOUND, a=0.55, n=2, rmax=170)
        # --- room noise behind the tubes
        wob = 14 * math.sin(t * 3.1)
        # --- the tube
        pp = bz(CHEST, (560 + wob * 0.4, 880), (380 + wob, 800 + wob * 0.6), (EAR_L[0] + 2, EAR_L[1] + 26), 40)
        if ph == "break2":
            fl = e_io(prog(t, s("break2"), s("break2") + 0.9))
            pp = bz(CHEST, (580 + 40 * fl, 880), (330 + 40 * math.sin(t * 2.3) * fl, 760 + 130 * fl + 14 * math.sin(t * 3)),
                    (EAR_L[0] + 2, EAR_L[1] + 26), 40)
        wd = [lerp_pt((522, 1000), (EAR_L[0] + 6, EAR_L[1] + 30), i / 30.0) for i in range(31)]
        doctor(c, t)
        if ph == "break1":                                                  # the beat fades in the air before it reaches the ear
            rings(c, CHEST[0], 1128, t, SOUND, a=1.0, rmax=360)
        gl = gr = 0.0
        if paper_k > 0:
            tube(c, pp, PAPER, 52, paper_k)
            if ph == "fix1":
                flow(c, pp, t, SOUND, n=7, speed=0.5, r=9, a=paper_k)
                gl = beat(t - 0.35) * paper_k
            elif ph == "break2":
                flow(c, pp, t, SOUND, n=4, speed=0.4, r=8, a=0.45 * paper_k)
                leak(c, pp, t, SOUND, a=paper_k)
                gl = 0.25 * beat(t - 0.35) * paper_k
        if wood_k > 0:
            # a cone at the chest, a straight wooden pipe to the left ear, brass bands
            tube(c, wd, WOOD, 52, wood_k)
            cone = skia.Path()
            cone.moveTo(486, 1004)
            cone.lineTo(578, 1004)
            cone.lineTo(534, 940)
            cone.lineTo(512, 940)
            cone.close()
            c.drawPath(cone, lin_paint(486, 0, 578, 0, [shade(WOOD, -0.3), shade(WOOD, 0.2), shade(WOOD, -0.4)], None, wood_k))
            for u in (0.18, 0.86):
                px, py = at(wd, u)
                c.drawRRect(rr(px - 27, py - 6, 54, 12, 5), P("#E7C36A", wood_k))
            flow(c, wd, t, SOUND, n=6, speed=0.5, r=8, a=wood_k)
            gl = max(gl, beat(t - 0.3) * wood_k)
        if two_k > 0:
            ya = (540, 920)
            lt = bz(ya, (540, 840), (440, 760), (EAR_L[0] + 4, EAR_L[1] + 30), 36)
            rt = bz(ya, (540, 840), (640, 760), (EAR_R[0] - 4, EAR_R[1] + 30), 36)
            tube(c, [(540, 1004), (540, 960), ya], RUBBER, 36, two_k)
            tube(c, lt, RUBBER, 30, two_k)
            tube(c, rt, RUBBER, 30, two_k)
            c.drawRRect(rr(ya[0] - 26, ya[1] - 16, 52, 40, 12), P("#2B3142", two_k))
            flow(c, [(540, 1004), (540, 960), ya] + lt[1:], t, SOUND, n=7, speed=0.4, r=8, a=two_k)
            flow(c, [(540, 1004), (540, 960), ya] + rt[1:], t + 0.17, SOUND, n=7, speed=0.4, r=8, a=two_k)
            for sd, ep in ((-1, EAR_L), (1, EAR_R)):                                                   # the soft tips
                add_glow(c, ep[0], ep[1] + 8, 80, GOOD, 0.7 * two_k)
                c.drawCircle(ep[0] + sd * 2, ep[1] + 26, 20, P("#F8FAFC", two_k))
                c.drawCircle(ep[0] + sd * 2, ep[1] + 26, 20, P("#64748B", 0.9 * two_k, stroke=3))
            gl = gr = beat(t - 0.45) * two_k
        # --- the two ears glow when the sound arrives
        for sd, g, ep in ((-1, gl, EAR_L), (1, gr, EAR_R)):
            if g > 0:
                add_glow(c, ep[0], ep[1], 110, "#FFD43B", 0.9 * g)
        # --- break1: the ear cannot reach the chest
        if ph == "break1":
            q = prog(t, T["ear1"] - 0.2, T["ear1"] + 0.4)
            dashed(c, EAR_L[0] + 6, EAR_L[1] + 40, CHEST[0] - 40, 990, "#FFFFFF", w=5, dash=14, gap=12, phase=-t * 40, a=0.8 * q)
            no_sign(c, 482, 812, 58, q, t)
            qm = prog(t, T["heart1"] - 0.4, T["heart1"] + 0.1)
            text(c, "?", 770, 560 - 12 * math.sin(t * 4), 160, HILITE, "Poppins-Black", a=qm, stroke_color="#0B0B0B", stroke_w=12)
        # --- noise
        if ph == "fix2":
            q = prog(t, T["noise2"] - 0.5, T["noise2"] - 0.1)
            bounce(c, 110, 800, 450, 800, 340, 740, t, q)
            bounce(c, 980, 880, 514, 880, 650, 820, t + 0.4, q)
        elif ph == "break3":
            q = prog(t, T["noise3"] - 0.5, T["noise3"] - 0.1)
            noise_arrow(c, 990, EAR_R[1], EAR_R[0] + 38, EAR_R[1], t, q, col=WARN)
            noise_arrow(c, 980, EAR_R[1] + 90, EAR_R[0] + 50, EAR_R[1] + 34, t + 0.5, q * 0.8, col=WARN)
            add_glow(c, EAR_R[0], EAR_R[1], 120, WARN, 0.6 * q * (0.6 + 0.4 * math.sin(t * 9)))
        elif ph == "fix3":
            q = prog(t, T["stays"] - 0.9, T["stays"] - 0.4)
            bounce(c, 100, EAR_L[1] + 40, EAR_L[0] - 36, EAR_L[1] + 30, 250, EAR_L[1] + 110, t, q)
            bounce(c, 990, EAR_R[1] + 40, EAR_R[0] + 36, EAR_R[1] + 30, 840, EAR_R[1] + 110, t + 0.4, q)
        c.restore()
        foot(c, "#232B66")

    def ui_ward(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 330, "y1816", T["doctor"] - 0.2, T["ear1"] - 0.3, accent=HILITE, size=54)
            self.chip(540, 330, "noear", T["ear1"] - 0.3, T["heart1"] - 0.4, accent=WARN, size=50)
            self.chip(540, 330, "howhear", T["heart1"] - 0.4, s("fix1") - 0.1, accent=WARN, size=50)
            self.badge("alert", T["b1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["b1"], 1.0)
        elif ph == "fix1":
            self.chip(540, 330, "papertube", s("fix1") + 0.05, T["carried"] - 0.3, accent=PAPER, size=54)
            self.chip(540, 330, "carries", T["carried"] - 0.3, s("break2") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "break2":
            self.chip(540, 330, "floppy", T["floppy"] - 0.3, T["hold"] - 0.5, accent=WARN, size=54)
            self.chip(540, 330, "leak", T["hold"] - 0.5, s("fix2") - 0.1, accent=WARN, size=52)
            self.badge("alert", T["b2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["b2"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "wood", T["wooden"] - 0.2, T["firm"] - 0.3, accent=WOOD, size=54)
            self.chip(540, 330, "firm", T["firm"] - 0.3, T["noise2"] - 0.3, accent=GOOD, size=44)
            self.chip(540, 330, "noiseout", T["noise2"] - 0.3, s("break3") - 0.12, accent=NOISE, size=48)
            self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)
        elif ph == "break3":
            self.chip(540, 330, "oneear", T["one"] - 0.3, T["noise3"] - 0.4, accent="#94A3B8", size=52)
            self.chip(540, 330, "noiseleak", T["noise3"] - 0.4, s("fix3") - 0.1, accent=WARN, size=52)
            self.badge("alert", T["b3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["b3"], 1.0)
        elif ph == "fix3":
            self.chip(540, 330, "twotubes", T["two"] - 0.2, T["soft"] - 0.3, accent=RUBBER, size=52)
            self.chip(540, 330, "softtips", T["soft"] - 0.3, T["stays"] - 0.3, accent=GOOD, size=46)
            self.chip(540, 330, "stays", T["stays"] - 0.3, s("break4") - 0.12, accent=GOOD, size=52)
            self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: chest (break4, fix4)
    def draw_chest(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 360), 0.24, 0.3
        vrect(c, 0, 0, W, 1260, ["#07142B", "#0E2A4D", "#12385E"])
        add_glow(c, 540, 800, 620, "#4FA3E8", 0.16)
        cx, cy = 540, 800
        fix = ph != "break4"
        cupk = e_back(prog(t, T["cup"] - 0.25, T["cup"] + 0.35)) if fix else 0.0
        diskk = e_back(prog(t, T["disc"] - 0.25, T["disc"] + 0.35)) if fix else 0.0
        # the two sources: the heart (low sounds) and the lungs (high sounds), each in a little window
        for sx, col in ((104, LOWC), (976, HIGHC)):
            c.drawCircle(sx, cy, 92, P("#0A1226", 0.92))
            c.drawCircle(sx, cy, 92, P(col, 0.95, stroke=6))
        heart(c, 104, cy + 6, 0.95 + 0.2 * beat(t), 1.0)
        lungs(c, 976, cy + 4, 0.78 + 0.05 * math.sin(t * 3.2), 1.0)
        S = 0.86
        chestpiece(c, cx, cy, S, cupk, diskk, t)
        lowk = prog(t, T["low"] - 0.5, T["low"] - 0.1) if not fix else 1.0
        highk = prog(t, T["high"] - 0.5, T["high"] - 0.1) if not fix else 1.0
        # low sounds: big, slow waves from the left; high sounds: small, fast waves from the right
        end_l = (cx - 232 * S - 6) if cupk > 0.6 else (cx - 80)
        end_r = (cx + 156 * S + 6) if diskk > 0.6 else (cx + 80)
        wave_line(c, 204, end_l, cy, 44, 190, t, LOWC, a=lowk, w=9, speed=120)
        wave_line(c, 884, end_r, cy, 18, 50, t, HIGHC, a=highk, w=6, speed=330)
        if not fix:
            qk = prog(t, T["both"] - 0.4, T["both"] + 0.1)
            text(c, "?", 730, cy - 210 - 10 * math.sin(t * 4), 190, HILITE, "Poppins-Black", a=qk, stroke_color="#0B0B0B", stroke_w=12)
        else:
            if cupk > 0.9:                                                                     # the low sound travels up the tube
                flow(c, [(cx - 100 * S, cy), (cx, cy), (cx, cy - 200), (cx, cy - 330)], t, LOWC, n=4, speed=0.35, r=11, a=1.0)
            if diskk > 0.9:
                flow(c, [(cx + 150 * S, cy), (cx, cy), (cx, cy - 200), (cx, cy - 330)], t, HIGHC, n=7, speed=0.5, r=6, a=1.0)
        foot(c, "#12385E")

    def ui_chest(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "lowhigh", T["low"] - 0.4, T["both"] - 0.5, accent=LOWC, size=48)
            self.chip(540, 330, "onetool", T["both"] - 0.5, s("fix4") - 0.1, accent=WARN, size=54)
            self.chip(104, 960, "lowl", T["low"] - 0.2, s("fix4") - 0.1, accent=LOWC, size=40)
            self.chip(976, 960, "highl", T["high"] - 0.2, s("fix4") - 0.1, accent=HIGHC, size=40)
            self.badge("alert", T["b4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["b4"], 1.0)
        else:
            self.chip(540, 330, "twosides", T["sides"] - 0.2, s("cta") + 0.2, accent=HILITE, size=52)
            self.chip(330, 1030, "cup", T["cup"] - 0.2, s("cta") + 0.2, accent=LOWC, size=38)
            self.chip(780, 1030, "disc", T["disc"] - 0.3, s("cta") + 0.2, accent=HIGHC, size=38)
            self.chip(104, 960, "lowl", T["cup"] - 0.2, s("cta") + 0.2, accent=LOWC, size=36)
            self.chip(976, 960, "highl", T["disc"] - 0.3, s("cta") + 0.2, accent=HIGHC, size=36)
            self.badge("check", T["f4"], s("cta") - 0.1, x=950, y=520)

    # ------------------------------------------------------------------ set: full (cta, reveal, closer)
    def draw_full(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.35, 0.4
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 780, 700, "#FFD9A0", 0.16)
        vrect(c, 0, 1170, W, 100, ["#3B2A22", "#1C1411"])
        c.drawRect(R(0, 1170, W, 5), P("#FFFFFF", 0.14))
        sw = math.sin(t * 1.3) * 0.012
        c.save()
        c.translate(540, 860)
        c.rotate(math.degrees(sw))
        c.translate(-540, -860)
        fo = prog(t, s("reveal") + 0.3, s("reveal") + 0.9) if ph == "reveal" else (0.6 if ph == "closer" else 0.0)
        sl = prog(t, T["sealed"] - 0.2, T["sealed"] + 0.3) if ph == "reveal" else (0.5 if ph == "closer" else 0.0)
        stetho(c, 540, 836, 0.82, t, 1.0, glow=1.0, flow_on=fo, seal=sl)
        c.restore()
        if ph == "reveal":
            q = prog(t, T["room"] - 1.1, T["room"] - 0.6)
            sc, ox, oy = 0.82, 540, 836                                                          # the ear tips on screen
            lx, ly = ox + LT_MET[-1][0] * sc, oy + LT_MET[-1][1] * sc
            rx, ry = ox + RT_MET[-1][0] * sc, oy + RT_MET[-1][1] * sc
            bounce(c, 70, ly + 40, lx - 44, ly + 12, 200, ly + 100, t, q)
            bounce(c, 1010, ry + 40, rx + 44, ry + 12, 880, ry + 100, t + 0.4, q)
        for i in range(10):
            rng = random.Random(i + 30)
            px = 90 + rng.random() * 900
            py = 380 + rng.random() * 760 - ((t * 20 + i * 50) % 100)
            add_glow(c, px, py, 8 + 8 * rng.random(), "#FFE9B8", 0.4 * (0.5 + 0.5 * math.sin(t * 2 + i)))
        foot(c, "#1C1411")

    def ui_full(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 330, "sealed", T["sealed"] - 0.3, T["carries"] - 0.3, accent=RUBBER, size=56)
            self.chip(540, 330, "carry2", T["carries"] - 0.3, T["room"] - 0.4, accent=SOUND, size=44)
            self.chip(540, 330, "keepsout", T["room"] - 0.4, s("stat") - 0.1, accent=NOISE, size=50)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: time (stat)
    def draw_time(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
        yline = 1090
        ks = [e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.35)), e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.35)),
              e_back(prog(t, T["s2"] + 0.3, T["s2"] + 0.8)), e_back(prog(t, T["s3"] - 0.2, T["s3"] + 0.35))]
        run = e_io(prog(t, T["s1"], T["s3"] + 0.2))
        c.drawLine(110, yline, 970, yline, P("#FFFFFF", 0.18, stroke=8))
        c.drawLine(110, yline, 110 + 860 * run, yline, P(HILITE, 0.9, stroke=8))
        xs = (190, 400, 640, 880)
        for k, x in zip(ks, xs):
            if k > 0:
                c.drawCircle(x, yline, 17 * k, P("#0B1220"))
                c.drawCircle(x, yline, 17 * k, P(HILITE, 1, stroke=6))
        if ks[0] > 0:                                                                        # 1816: the rolled paper
            c.save()
            c.translate(180, 870)
            c.scale(0.62 * ks[0], 0.62 * ks[0])
            paper_roll(c, 0, 0, -18, 1.0, 1.0)
            c.restore()
        if ks[1] > 0:                                                                        # a wooden tube
            c.save()
            c.translate(420, 880)
            c.scale(1.3 * ks[1], 1.3 * ks[1])
            c.rotate(-24)
            c.drawRRect(rr(-110, -22, 220, 44, 14), lin_paint(0, -22, 0, 22, [shade(WOOD, 0.3), WOOD, shade(WOOD, -0.4)]))
            for sx in (-70, 70):
                c.drawRRect(rr(sx - 12, -26, 24, 52, 6), P("#E7C36A"))
            c.restore()
        if ks[2] > 0:                                                                        # two bendy tubes
            c.save()
            c.translate(640, 900)
            c.scale(0.66 * ks[2], 0.66 * ks[2])
            tube(c, [(0, 150), (0, 70), (0, 20)], RUBBER, 30)
            tube(c, bz((0, 20), (0, -40), (-70, -60), (-90, -140), 20), RUBBER, 28)
            tube(c, bz((0, 20), (0, -40), (70, -60), (90, -140), 20), RUBBER, 28)
            c.drawCircle(-92, -150, 16, P("#F8FAFC"))
            c.drawCircle(92, -150, 16, P("#F8FAFC"))
            c.drawCircle(0, 170, 38, rad_paint(-8, 160, 60, ["#F4F6FA", "#AEB8CC", "#4B5468"]))
            c.restore()
        if ks[3] > 0:                                                                        # today: a doctor, the tube round the neck
            person(c, 880, yline - 64, 330 * ks[3], "#F1F5F9", t, pose="stand", face=-1, hair="#2B1D14", pants="#334155")
            neck_loop(c, 880, yline - 64, 330 * ks[3] / 140.0)
        for x, key, k in ((190, "t1816", ks[0]), (400, "t1816", ks[1]), (640, "t1850", ks[2])):
            text(c, self.L.get(key, key), x, yline + 70, 36, "#CBD5E1", "Poppins-Black", a=clamp(k * 2))
        foot(c, "#0B1030")

    def ui_time(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 640, "neck", T["s3"] - 0.4, s("closer") - 0.1, accent=HILITE, size=44)
        self.chip(880, 1160, "today", T["s3"] - 0.1, s("closer") - 0.1, accent="#CBD5E1", size=34)

    # ------------------------------------------------------------------ set: kid (tag)
    def draw_kid(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (560, 360), 0.3, 0.4
        c.save()
        c.translate(540, 790)
        c.scale(1.36, 1.36)
        c.translate(-610, -900)
        room(c, -420, 120, W + 840, 960, wall="#3A4263", floor="#4A3A33", t=t, lamp=True, lamp_x=560,
             window=(300, 480, 210, 270), panels=0)
        vrect(c, -420, 1080, W + 840, 400, ["#4A3A33", "#201815"])
        # a sofa, dad on it
        box(c, 480, 700, 520, 190, "#7C4A57", r=44)
        box(c, 440, 880, 580, 170, "#9A5A6A", r=44)
        box(c, 440, 1000, 580, 50, "#6B3A47", r=20)
        person(c, 790, 1010, 330, "#6B8FBF", t, pose="sit", face=-1, hair="#3A2A22", pants="#2B3550")
        # the kid
        kx, ky, kh = 400, 1090, 215
        k_in = e_back(prog(t, s("tag") + 0.1, s("tag") + 0.6))
        person(c, kx, ky, kh * k_in, "#F59E0B", t, pose="look", face=1, hair="#2B1D14", pants="#334155")
        # the kitchen roll from the kid's ear to dad's chest
        rk = prog(t, T["t_roll"] - 0.5, T["t_roll"] - 0.1)
        kitchen_roll(c, kx + 26, ky - kh * 0.78, 760, 832, 38, a=rk)
        hb = beat(t, 70)
        if rk > 0:
            heart(c, 800, 822, 0.5 + 0.1 * hb, rk * 0.9)
            flow(c, [(752, 832), (kx + 30, ky - kh * 0.78)], t, SOUND, n=5, speed=0.5, r=7, a=rk)
            add_glow(c, kx + 14, ky - kh * 0.8, 70, "#FFD43B", 0.8 * hb * rk)
        add_glow(c, 560, 200, 260, "#FFE9B8", 0.5)
        c.restore()
        foot(c, "#201815")

    def ui_kid(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "kid", T["t_kid"] - 0.3, T["t_roll"] - 0.3, accent="#F59E0B", size=52)
        self.chip(540, 330, "roll", T["t_roll"] - 0.3, T["t_dad"] - 0.3, accent="#D8B98A", size=52)
        self.chip(540, 330, "dad", T["t_dad"] - 0.3, self.duration + 1, accent=SOUND, size=52)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.4, 70.0), -22), (T["stetho"], sfx.tick(), -8), (T["paper"], sfx.pop(111), -6),
              (T["paper"] + 0.05, sfx.sparkle(0.7, 8, 112), -12)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 113), -6), (T["b1"], sfx.womp(), -10),
               (T["b1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") + 0.1, sfx.pop(114), -6), (T["f1"], sfx.ding(), -8), (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["b2"], sfx.womp(), -10), (T["b2"] + 0.3, sfx.alarm(3, 820.0), -12), (T["wooden"], sfx.thunk(115), -6),
               (T["f2"], sfx.ding(), -8), (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(T["b3"], sfx.womp(), -10), (T["b3"] + 0.3, sfx.alarm(3, 820.0), -12), (T["two"], sfx.pop(116), -6),
               (T["soft"], sfx.click(117), -6), (T["f3"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 118), -6), (T["b4"], sfx.womp(), -10),
               (T["b4"] + 0.3, sfx.alarm(3, 820.0), -12), (T["cup"], sfx.clank(520.0, 0.5, 119), -8),
               (T["disc"], sfx.clank(760.0, 0.5, 120), -8), (T["f4"], sfx.ding(), -8), (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 121), -6), (T["sealed"], sfx.beep(1500.0, 0.08), -10),
               (T["carries"], sfx.sparkle(0.8, 9, 122), -10)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 123), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 124), -6), (T["t_roll"], sfx.pop(125), -6), (T["t_dad"], sfx.ding(), -6)]
        return ev


def lerp_pt(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


NAME = "stethoscope"
EPISODE = Stethoscope
