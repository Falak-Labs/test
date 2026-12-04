"""Episode 145 - why a hearing aid whistles (the sound leaks from the ear back into the aid's own microphone and goes round
again, the same loop as a wedding microphone that squeals at its speaker; a snug fit and a small vent of the right size let less
sound out; ears change and wax builds up, and turning the volume down stops the leak but you hear less; a chip that listens
for the whistle and takes it out began around 1990, so the aid can be louder before the whistle starts; check wax, a loose fit
and a worn tube; the first electric aid in 1898 needed a six-volt battery in a rubber case and was very bulky - the researched
entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up aid, a faceless cross-section of an ear, no brand.

Sets: show (hook: the whistling aid; cta; reveal: keep the sound in, take the whistle out; closer: the aid for the cover),
wedding (hook: a wedding mic squeals at its speaker; tag: the DJ walks the mic away), ear (break1: sound leaks out of the ear
into the mic; fix1: a snug fit and a small vent; break2: ears change, wax, volume down, you hear less; break4: loose fit and wax
bring the whistle back), chip (fix2: the whistle and its mirror cancel; break3: a loud aid reaches the whistle line; fix3: the
chip moves the line), check (fix4: wax, a loose fit, a worn tube), old (stat: the 1898 aid and its battery).
"""
from v2_base import *  # noqa: F401,F403

SKIN, SKIN_D, HAIR = "#EDB48F", "#CF8A66", "#2B2530"
AIDC = "#EBD9BC"                                                    # the aid's shell
MOLD = "#8FC4FF"                                                    # the soft ear plug
SND, AMP, LEAKC = "#FF8FA3", "#FFD43B", "#FF5C5C"                   # sound, amplified sound, leaking sound
WAXC = "#D99A22"
TEAL = "#2DD4BF"
HX, CY, CH, DX = 335, 800, 110, 770         # head edge at the canal mouth, canal centre line, canal height, eardrum x
AID_O = (240, 688)                          # where the aid's origin sits in the ear picture
VOL_C = (108, 702)                          # the volume wheel in the ear picture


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
    stroke_pts(c, pts, shade(col, -0.5), w + 7, a)
    stroke_pts(c, pts, col, w, a)
    stroke_pts(c, [(x - w * 0.17, y - w * 0.12) for x, y in pts], shade(col, 0.5), w * 0.24, a * 0.55)


def flow2(c, pts, t, col, k=1.0, n=8, speed=0.5, r=8.0, a=1.0, rev=False):
    """Bright sound dots running along a path; k 0..1 fades the dots in one after the other (their places stay put)."""
    if a <= 0 or k <= 0:
        return
    for i in range(n):
        al = clamp(k * n - i) * a
        if al <= 0:
            continue
        u = (t * speed + i / n) % 1.0
        x, y = at(pts, 1 - u if rev else u)
        add_glow(c, x, y, r * 3.2, col, 0.75 * al)
        c.drawCircle(x, y, r, P("#FFFFFF", 0.95 * al))
        c.drawCircle(x, y, r * 0.6, P(col, al))


def squeal(c, x, y, t, k, s=1.0, ang=-135.0, col=WARN):
    """A burst of jagged lines: the whistle."""
    if k <= 0.02:
        return
    add_glow(c, x, y, 70 * s + 60 * s * k, col, 0.55 * k)
    n = 7
    for i in range(n):
        a = math.radians(ang - 55 + 110 * i / (n - 1))
        L = (110 + 55 * (i % 3)) * s * (0.5 + 0.5 * k)
        pts = [(x + math.cos(a) * 26 * s, y + math.sin(a) * 26 * s)]
        for j in range(1, 7):
            r = 26 * s + L * j / 6
            jag = 13 * s * (1 if j % 2 else -1) * (0.55 + 0.45 * math.sin(t * 23 + i * 1.9 + j))
            pts.append((x + math.cos(a) * r - math.sin(a) * jag, y + math.sin(a) * r + math.cos(a) * jag))
        stroke_pts(c, pts, col, 9 * s, 0.95 * k)
        stroke_pts(c, pts, "#FFFFFF", 3.2 * s, 0.75 * k)


def wave(c, x0, x1, y, amp, wl, ph, col, a=1.0, w=8):
    if a <= 0:
        return
    pts = [(x, y + amp * math.sin((x - x0) / wl * 2 * math.pi + ph)) for x in range(int(x0), int(x1) + 1, 8)]
    stroke_pts(c, pts, col, w, a)
    stroke_pts(c, pts, "#FFFFFF", w * 0.34, a * 0.5)


# ---------------------------------------------------------------------------------------------- the aid
_AID = []


def aid_pts():
    if not _AID:
        hook = bz((95, -128), (50, -190), (-70, -175), (-95, -70), 26)
        body = bz((-95, -70), (-125, 20), (-105, 90), (-70, 118), 20)
        _AID.extend(hook + body[1:])
    return _AID


def aid_w(i, n):
    u = i / (n - 1)
    w = 20 + 44 * e_io(clamp((u - 0.16) / 0.34))
    return w * (1 - 0.16 * clamp((u - 0.88) / 0.12))


def aid_xy(x, y, s, lx, ly):
    return x + s * lx, y + s * ly


def aid(c, x, y, s=1.0, a=1.0, hot=0.0, wheel=0.0, chip=0.0, t=0.0):
    """A behind-the-ear hearing aid: body, ear hook, microphone ports, volume wheel.  (x, y) is the body's origin."""
    if a <= 0:
        return
    pts = aid_pts()
    n = len(pts)
    ws = [aid_w(i, n) for i in range(n)]
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))

    def stroke(col, grow, ox, oy, shrink=1.0):
        for i in range(n - 1):
            c.drawLine(x + s * (pts[i][0] + ox * ws[i]), y + s * (pts[i][1] + oy * ws[i]),
                       x + s * (pts[i + 1][0] + ox * ws[i + 1]), y + s * (pts[i + 1][1] + oy * ws[i + 1]),
                       P(col, 1.0, stroke=(ws[i] * shrink + grow) * s))
    stroke(shade(AIDC, -0.62), 9, 0, 0)
    stroke(AIDC, 0, 0, 0)
    stroke(shade(AIDC, -0.2), 0, 0.2, 0.2, 0.42)
    stroke(shade(AIDC, 0.4), 0, -0.2, -0.22, 0.3)
    mx, my = aid_xy(x, y, s, -28, -171)                                          # the microphone ports
    for dx in (-10, 10):
        c.drawCircle(mx + dx * s, my + (2 if dx > 0 else 0) * s, 4.6 * s, P("#3B3326"))
    if hot > 0:
        add_glow(c, mx, my, 60 * s, AMP, 0.8 * hot)
    wx_, wy_ = aid_xy(x, y, s, -134, 12)                                        # the volume wheel
    c.drawCircle(wx_, wy_, 19 * s, P(shade(AIDC, -0.55)))
    c.drawCircle(wx_, wy_, 16 * s, P(shade(AIDC, -0.18)))
    for k in range(8):
        an = wheel + k * math.pi / 4
        c.drawLine(wx_ + math.cos(an) * 6 * s, wy_ + math.sin(an) * 6 * s, wx_ + math.cos(an) * 15 * s, wy_ + math.sin(an) * 15 * s,
                   P(shade(AIDC, -0.5), 1, stroke=2.4 * s))
    c.drawCircle(wx_ + math.cos(wheel) * 11 * s, wy_ + math.sin(wheel) * 11 * s, 2.6 * s, P("#FF6B6B"))
    c.drawLine(*aid_xy(x, y, s, -100, 98), *aid_xy(x, y, s, -52, 114), P(shade(AIDC, -0.5), 1, stroke=3 * s))
    if chip > 0:                                                                # a glowing chip seen through the shell
        cx_, cy_ = aid_xy(x, y, s, -96, 28)
        add_glow(c, cx_, cy_, 60 * s, TEAL, 0.8 * chip)
        ic_chip(c, cx_, cy_, 0.26 * s, t, glow=chip)
    if a < 1:
        c.restore()


def ic_chip(c, x, y, s, t, glow=0.0, a=1.0):
    """A microchip: dark body, silver pins, a bright die."""
    if a <= 0:
        return
    if glow > 0:
        add_glow(c, x, y, 230 * s, TEAL, 0.6 * glow * a)
    for k in range(5):
        px = x - 56 * s + k * 28 * s
        c.drawRRect(rr(px - 6 * s, y - 100 * s, 12 * s, 36 * s, 4 * s), P("#C9D2E3", a))
        c.drawRRect(rr(px - 6 * s, y + 64 * s, 12 * s, 36 * s, 4 * s), P("#C9D2E3", a))
        c.drawRRect(rr(x - 100 * s, px - x + y - 6 * s, 36 * s, 12 * s, 4 * s), P("#C9D2E3", a))
        c.drawRRect(rr(x + 64 * s, px - x + y - 6 * s, 36 * s, 12 * s, 4 * s), P("#C9D2E3", a))
    c.drawRRect(rr(x - 74 * s, y - 74 * s, 148 * s, 148 * s, 16 * s), lin_paint(0, y - 74 * s, 0, y + 74 * s, ["#3B4560", "#1A2033", "#0F1424"], None, a))
    c.drawRRect(rr(x - 74 * s, y - 74 * s, 148 * s, 148 * s, 16 * s), P("#FFFFFF", 0.35 * a, stroke=3 * s))
    c.drawRRect(rr(x - 42 * s, y - 42 * s, 84 * s, 84 * s, 8 * s), lin_paint(x - 42 * s, y - 42 * s, x + 42 * s, y + 42 * s, ["#5EEAD4", "#0F766E"], None, a))
    for k in range(3):
        c.drawLine(x - 30 * s, y - 20 * s + k * 20 * s, x + 30 * s - k * 10 * s, y - 20 * s + k * 20 * s, P("#A7F3D0", 0.8 * a, stroke=3.5 * s))
    c.drawCircle(x - 60 * s, y - 60 * s, 5 * s, P("#E5E7EB", a))
    if glow > 0:
        pulse = 0.5 + 0.5 * math.sin(t * 9)
        add_glow(c, x, y, 70 * s, "#FFFFFF", 0.35 * glow * pulse * a)


def mold_product(c, x, y, s, rot, a=1.0, sealed=0.0):
    """The soft ear plug seen from the side: a shell, a canal part, a sound bore, a vent."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-54, -38, 108, 78, 32), lin_paint(0, -38, 0, 40, [shade(MOLD, 0.4), MOLD, shade(MOLD, -0.3)], None, a))
    c.drawRRect(rr(30, -20, 66, 40, 20), lin_paint(0, -20, 0, 20, [shade(MOLD, 0.35), MOLD, shade(MOLD, -0.3)], None, a))
    c.drawRRect(rr(-54, -38, 108, 78, 32), P("#FFFFFF", 0.45 * a, stroke=3))
    c.drawCircle(92, 0, 6, P("#15244A", a))
    c.drawRRect(rr(-30, -22, 118, 6, 3), P("#15244A", 0.8 * a))
    c.drawCircle(-40, 4, 8, P("#15244A", a))
    if sealed > 0:
        c.drawRRect(rr(-62, -46, 164, 94, 38), P(TEAL, 0.9 * sealed, stroke=5))
        add_glow(c, 20, 0, 120, TEAL, 0.5 * sealed)
    c.restore()


# ---------------------------------------------------------------------------------------------- the ear, in cross-section
def ear_bg(c, t, drum=0.0):
    vrect(c, -400, 100, 2000, 1400, ["#0B1030", "#161E52"])
    c.drawRRect(rr(HX, 420, 1100, 800, 80), rad_paint(HX + 220, CY - 160, 900, ["#F7CBAA", "#E8AB88", "#C98664", "#A96A4C"], [0.0, 0.4, 0.8, 1.0]))
    c.drawRect(R(HX, CY - 190, 1100, 380), lin_paint(0, CY - 190, 0, CY + 190, [("#5C2434", 0.0), ("#5C2434", 0.28), ("#5C2434", 0.0)], [0.0, 0.5, 1.0]))
    c.drawRRect(rr(HX - 4, 410, 1104, 100, 46), lin_paint(0, 410, 0, 510, ["#3A323F", HAIR]))
    pin = skia.Path()                                                           # the outer ear
    pin.moveTo(HX + 18, 610)
    pin.cubicTo(HX - 40, 548, HX - 150, 575, HX - 150, 690)
    pin.cubicTo(HX - 150, 800, HX - 120, 930, HX - 70, 985)
    pin.cubicTo(HX - 40, 1030, HX + 20, 1030, HX + 25, 975)
    pin.close()
    c.drawPath(pin, lin_paint(HX - 150, 0, HX + 25, 0, ["#DDA07C", "#EDB48F"]))
    c.drawPath(pin, P(SKIN_D, 1, stroke=6))
    fold = skia.Path()
    fold.moveTo(HX - 8, 660)
    fold.cubicTo(HX - 70, 630, HX - 110, 690, HX - 105, 760)
    fold.cubicTo(HX - 100, 840, HX - 85, 900, HX - 45, 935)
    c.drawPath(fold, P(SKIN_D, 0.85, stroke=8))
    c.drawRRect(rr(HX - 12, CY - CH / 2 - 7, DX - HX + 22, CH + 14, 30), P("#B76A62"))             # the canal
    c.drawRRect(rr(HX - 8, CY - CH / 2, DX - HX + 12, CH, 24), lin_paint(0, CY - CH / 2, 0, CY + CH / 2, ["#5C2434", "#2E0F1D", "#4A1B2B"]))
    dv = drum * 7 * math.sin(t * 38)                                                         # the eardrum
    c.drawOval(R(DX - 12 + dv, CY - 78, 24, 156), P("#F8DCCB"))
    c.drawOval(R(DX - 12 + dv, CY - 78, 24, 156), P("#E9B7A3", 1, stroke=4))
    for bx, bw in ((DX + 34, 52), (DX + 98, 40)):                                            # the little bones
        c.drawRRect(rr(bx, CY - 8, bw, 16, 8), P("#F4D6C0"))
    c.drawCircle(DX + 160, CY, 12, P("#F4D6C0"))
    cx_, cy_ = DX + 270, CY + 14                                                              # the snail
    c.drawCircle(cx_, cy_, 78, rad_paint(cx_ - 20, cy_ - 24, 120, ["#FBD9B5", "#F2B88E", "#D98C68"]))
    sp = []
    for i in range(80):
        th = i * 0.12
        r_ = 6 + 3.2 * th
        sp.append((cx_ + math.cos(th + 2.2) * r_, cy_ + math.sin(th + 2.2) * r_))
    stroke_pts(c, sp, "#B8605A", 5, 0.85)


def wax_blobs(c, k):
    if k <= 0:
        return
    for wx, side, r in ((505, -1, 26), (552, 1, 28), (604, -1, 22), (648, 1, 24), (470, 1, 20), (580, 1, 18)):
        rr_ = r * k
        y = CY + side * (CH / 2 - rr_ * 0.5)
        c.drawCircle(wx, y, rr_, rad_paint(wx - rr_ * 0.3, y - rr_ * 0.3, rr_ * 1.7, [shade(WAXC, 0.4), WAXC, shade(WAXC, -0.3)]))


def earmold(c, gap, vent, seal=0.0):
    """The plug in the canal: a flange at the mouth, a canal part with a sound bore and a vent."""
    h = CH - 2 * gap + 2
    x0, x1 = HX + 8, HX + 160
    c.drawRRect(rr(HX - 22, CY - 62, 34, 124, 16), lin_paint(0, CY - 62, 0, CY + 62, [shade(MOLD, 0.35), MOLD, shade(MOLD, -0.25)]))
    c.drawRRect(rr(x0, CY - h / 2, x1 - x0, h, h * 0.45), lin_paint(0, CY - h / 2, 0, CY + h / 2, [shade(MOLD, 0.35), MOLD, shade(MOLD, -0.25)]))
    c.drawRRect(rr(HX - 22, CY - 62, 34, 124, 16), P("#FFFFFF", 0.4, stroke=3))
    c.drawRRect(rr(x0, CY - h / 2, x1 - x0, h, h * 0.45), P("#FFFFFF", 0.4, stroke=3))
    c.drawRRect(rr(HX - 18, CY - 6, x1 - HX + 14, 12, 6), P("#15244A"))
    if vent > 0:
        vy = CY - h / 2 + 18
        c.drawRRect(rr(HX - 18, vy - 3, (x1 - HX + 10) * vent, 6, 3), P("#15244A"))
    if seal > 0:
        c.drawRRect(rr(x0 - 2, CY - h / 2 - 3, x1 - x0 + 4, h + 6, h * 0.45), P(TEAL, 0.9 * seal, stroke=5))


# ---------------------------------------------------------------------------------------------- the wedding
def fairy_lights(c, t, y0=470, sag=70):
    pts = [(-20 + 1120 * i / 40, y0 + sag * math.sin(math.pi * i / 40)) for i in range(41)]
    stroke_pts(c, pts, "#120A24", 5, 0.9)
    for i in range(14):
        x, y = at(pts, (i + 0.5) / 14)
        tw = 0.65 + 0.35 * math.sin(t * 3 + i * 1.7)
        add_glow(c, x, y + 12, 34, "#FFD98A", 0.65 * tw)
        c.drawCircle(x, y + 10, 7, P("#FFF1C9", 0.95))


def rings2(c, x, y, s, t):
    add_glow(c, x, y, 120 * s, "#FFD98A", 0.45)
    c.drawCircle(x - 24 * s, y, 38 * s, P("#FBBF24", 1, stroke=9 * s))
    c.drawCircle(x + 24 * s, y, 38 * s, P("#FDE68A", 1, stroke=9 * s))
    poly(c, [(x - 24 * s, y - 56 * s), (x - 12 * s, y - 70 * s), (x - 36 * s, y - 70 * s)], "#E0F2FE")


def pa_speaker(c, x, y, s, t, k=0.0):
    """A PA speaker box; (x, y) is its bottom centre; k how hard the cone moves."""
    w, h = 250 * s, 360 * s
    box(c, x - w / 2, y - h, w, h, "#2C3248", r=24 * s)
    c.drawRRect(rr(x - w / 2 + 8, y - h + 8, w - 16, h - 16, 18 * s), P("#FFFFFF", 0.07, stroke=3))
    pulse = 1 + 0.05 * k * math.sin(t * 46)
    for cy_, r_ in ((y - h * 0.74, 32 * s), (y - h * 0.34, 86 * s)):
        c.drawCircle(x, cy_, r_ + 8 * s, P("#05070F"))
        c.drawCircle(x, cy_, r_ * pulse, rad_paint(x - r_ * 0.3, cy_ - r_ * 0.3, r_ * 1.5, ["#4B5568", "#1F2433", "#0B0F1A"]))
        c.drawCircle(x, cy_, r_ * 0.28 * pulse, P("#111827"))
        c.drawCircle(x, cy_, r_ * pulse, P("#FFFFFF", 0.12, stroke=2))


def mic_handheld(c, x, y, s, ang, glow=0.0):
    """A handheld microphone; (x, y) is the middle of its ball, ang 0 = pointing up."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-13, 14, 26, 118, 12), lin_paint(-13, 0, 13, 0, ["#4B5568", "#1F2433", "#12151F"]))
    c.drawCircle(0, 0, 38, rad_paint(-10, -12, 58, ["#F3F4F6", "#9CA3AF", "#4B5563"]))
    for k in range(-2, 3):
        c.drawLine(-32, k * 12, 32, k * 12, P("#374151", 0.5, stroke=2))
    c.drawRRect(rr(-15, 12, 30, 8, 3), P("#FFD43B"))
    c.restore()
    if glow > 0:
        add_glow(c, x, y, 90 * s, SND, 0.6 * glow)


# ---------------------------------------------------------------------------------------------- the check cards
def icon_wax(c, x, y, s, t):
    for dx, dy, r in ((-26, 8, 34), (22, 14, 38), (-2, -22, 36), (30, -16, 22)):
        c.drawCircle(x + dx * s, y + dy * s, r * s, rad_paint(x + (dx - 10) * s, y + (dy - 12) * s, r * 1.8 * s, [shade(WAXC, 0.45), WAXC, shade(WAXC, -0.35)]))
    c.drawArc(R(x - 20 * s, y - 14 * s, 36 * s, 30 * s), 200, 240, False, P(shade(WAXC, -0.45), 0.8, stroke=4 * s))
    sp = 0.5 + 0.5 * math.sin(t * 5)
    add_glow(c, x - 34 * s, y - 40 * s, 24 * s, "#FFFFFF", 0.6 * sp)


def icon_fit(c, x, y, s, t):
    c.drawRRect(rr(x - 74 * s, y - 52 * s, 148 * s, 104 * s, 20 * s), lin_paint(0, y - 52 * s, 0, y + 52 * s, ["#7A2F3E", "#2E0F1D"]))
    sh = math.sin(t * 11) * 4 * s
    c.drawRRect(rr(x - 52 * s + sh, y - 30 * s, 112 * s, 60 * s, 24 * s), lin_paint(0, y - 30 * s, 0, y + 30 * s, [shade(MOLD, 0.35), MOLD, shade(MOLD, -0.25)]))
    for sd in (-1, 1):
        gy = y + sd * 41 * s
        for k in range(3):
            ax = x - 30 * s + k * 30 * s
            c.drawLine(ax, gy, ax + 10 * s, gy + sd * 12 * s, P(LEAKC, 0.9, stroke=3.5 * s))


def icon_tube(c, x, y, s, t):
    pts = [(x + (-70 + 140 * i / 30) * s, y + (24 * math.sin(i / 30 * math.pi * 1.6 + 0.4) - 6) * s) for i in range(31)]
    tube(c, pts, "#C9B28A", 14 * s)
    cx_, cy_ = at(pts, 0.5)
    zz = [(cx_ - 14 * s, cy_ - 12 * s), (cx_ - 3 * s, cy_ - 2 * s), (cx_ - 11 * s, cy_ + 4 * s), (cx_ + 4 * s, cy_ + 14 * s)]
    stroke_pts(c, zz, "#0B1220", 4.5 * s)
    for k in range(4):
        c.drawCircle(cx_ + (-30 + 20 * k) * s, cy_ + (10 - 6 * (k % 2)) * s, 5 * s, P("#8B6B3E", 0.8))


# ---------------------------------------------------------------------------------------------- the 1898 aid
def old_rig(c, x, y, t, glow=0.0, a=1.0):
    """The 1898 set: a carbon microphone, a thick rubber case holding a six-volt battery, an earpiece, wires."""
    if a <= 0:
        return
    c.save()
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    caseX, caseY, cw, ch = x - 100, y - 60, 440, 250
    contact_shadow(c, caseX + cw / 2, caseY + ch + 4, cw * 1.1, 0.5)
    box(c, caseX, caseY, cw, ch, "#2D2D33", r=30)
    for k in range(7):
        c.drawLine(caseX + 40 + k * 60, caseY + 26, caseX + 40 + k * 60, caseY + ch - 26, P("#000000", 0.35, stroke=7))
    c.drawRRect(rr(caseX, caseY, cw, ch, 30), P("#FFFFFF", 0.18, stroke=3))
    plate = rr(caseX + 120, caseY + 78, 200, 100, 14)
    c.drawRRect(plate, lin_paint(0, caseY + 78, 0, caseY + 178, ["#F6D68A", "#C9962E", "#8A6420"]))
    c.drawRRect(plate, P("#5B3F10", 0.9, stroke=4))
    text(c, "6 V", caseX + 220, caseY + 150, 70, "#3B2A0A", "Poppins-Black")
    if glow > 0:
        add_glow(c, caseX + 220, caseY + 130, 240, "#FFD98A", 0.55 * glow)
    for tx in (caseX + 70, caseX + cw - 70):
        c.drawCircle(tx, caseY - 8, 17, rad_paint(tx - 5, caseY - 14, 30, ["#FCE9A8", "#C9962E", "#6B4A12"]))
    mic = (x - 210, y - 2)                                                                   # the carbon microphone
    c.drawCircle(mic[0], mic[1], 80, rad_paint(mic[0] - 20, mic[1] - 20, 130, ["#52525B", "#27272A", "#0B0B0E"]))
    c.drawCircle(mic[0], mic[1], 80, P("#FFFFFF", 0.25, stroke=3))
    for k in range(-3, 4):
        c.drawLine(mic[0] - 60, mic[1] + k * 17, mic[0] + 60, mic[1] + k * 17, P("#71717A", 0.55, stroke=3))
    ear = (x + 395, y + 120)                                                                 # the earpiece
    c.drawCircle(ear[0], ear[1], 56, rad_paint(ear[0] - 14, ear[1] - 14, 90, ["#52525B", "#27272A", "#0B0B0E"]))
    c.drawCircle(ear[0], ear[1], 56, P("#FFFFFF", 0.25, stroke=3))
    c.drawCircle(ear[0], ear[1], 18, P("#0B0B0E"))
    w1 = bz((mic[0] + 40, mic[1] - 62), (mic[0] + 70, mic[1] - 170), (caseX + 40, caseY - 150), (caseX + 70, caseY - 8), 30)
    w2 = bz((caseX + cw - 70, caseY - 8), (caseX + cw + 20, caseY - 190), (ear[0] - 160, ear[1] - 220), (ear[0] - 20, ear[1] - 44), 30)
    stroke_pts(c, w1, "#0B0B0E", 7)
    stroke_pts(c, w2, "#0B0B0E", 7)
    if a < 1:
        c.restore()
    c.restore()


# ================================================================================================================ the episode
class HearingAid(EpisodeV2):
    BUILD_NO = 145
    LOOK = 3
    FIRST_SET = "show"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "HEARING AID", "ar_sa": "جهاز السمع"}
    EMPH = {"en": ["WHISTLES", "SQUEALS", "LEAKS", "SNUG", "VENT", "WAX", "VOLUME", "LESS", "CHIP", "1990", "LOUDER", "SOONER",
                   "LOOSE", "WORN", "TUBE", "FOLLOW", "KEEPING", "TAKING", "1898", "SIXVOLT", "BULKY", "CONGRATS", "YOURSELF",
                   "AWAY"],
            "ar_sa": ["يصفر", "الصفير", "يطلع", "مضبوط", "فتحة", "الشمع", "تنزيل", "أقل", "شريحة", "ثلاثين", "عالي", "أسرع",
                      "يرتخي", "الأنبوب", "تلف", "تابعنا", "يحبس", "يشيل", "ثقيل", "فولت", "مبروك", "بنفسك", "يبعدون"]}
    KEYS = {"ar_sa": {
        ("hook", "HEARING"): "السمع", ("hook", "WHISTLES"): "يصفر", ("hook", "WEDDING"): "العرس", ("hook", "MICROPHONE"): "مايك",
        ("hook", "SQUEALS"): "يصفر",
        ("break1", "LEAKS"): "يطلع", ("break1", "EAR"): "أذنك", ("break1", "MICROPHONE"): "مايك", ("break1", "HOW"): "كيف",
        ("break1", "STOP"): "توقف",
        ("fix1", "KEEP"): "يحبس", ("fix1", "SNUG"): "تركيب", ("fix1", "VENT"): "فتحة", ("fix1", "RIGHT"): "الصح",
        ("fix1", "LESS"): "أقل",
        ("break2", "CHANGE"): "تتغير", ("break2", "WAX"): "الشمع", ("break2", "BUILDS"): "يتجمع", ("break2", "TURNING"): "تنزيل",
        ("break2", "STOPS"): "يوقف", ("break2", "HEAR"): "تسمع",
        ("fix2", "CHIP"): "شريحة", ("fix2", "LISTENS"): "تسمع", ("fix2", "WHISTLE"): "الصفير", ("fix2", "TAKES"): "تشيل",
        ("fix2", "BEGAN"): "حوالي", ("fix2", "1990"): "وثلاثين",
        ("break3", "NEED"): "يحتاج", ("break3", "LOUD"): "عالي", ("break3", "WHISTLES"): "يصفر", ("break3", "SOONER"): "أسرع",
        ("fix3", "CHIP"): "شريحة", ("fix3", "LOUDER"): "يرفع", ("fix3", "BEFORE"): "قبل", ("fix3", "STARTS"): "يصفر",
        ("break4", "LOOSE"): "يرتخي", ("break4", "WAX"): "الشمع", ("break4", "BACK"): "يرجع",
        ("fix4", "CHECK"): "افحص", ("fix4", "WAX"): "الشمع", ("fix4", "LOOSE"): "تركيب", ("fix4", "WORN"): "تلف",
        ("fix4", "TUBE"): "انبوب",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "HIGHLIGHTER"): "الفسفوري",
        ("reveal", "KEEPING"): "يحبس", ("reveal", "TAKING"): "يشيل", ("reveal", "OUT"): "يبدأ",
        ("stat", "1898"): "سنة", ("stat", "SIXVOLT"): "بطاريته", ("stat", "BULKY"): "وثقيل",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "KEEPS"): "يبعدون", ("tag", "AWAY"): "عن", ("tag", "SPEAKER"): "السماعة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a highlighter"),
                   "stat": [("1898", "FIRST ELECTRIC AID"), ("6 V", "BATTERY"), ("BULKY", "RUBBER CASE")],
                   "L": {"name": "HEARING AID", "haw": "A WHISTLING HEARING AID", "wedmic": "A SQUEALING WEDDING MIC",
                         "leakout": "SOUND LEAKS OUT OF THE EAR", "intomic": "INTO ITS OWN MICROPHONE",
                         "howstop": "HOW DO YOU STOP IT?", "keepin": "KEEP THE SOUND IN", "snug": "A SNUG FIT",
                         "vent": "A SMALL VENT", "lessout": "LESS SOUND LEAKS OUT", "earchange": "EARS CHANGE",
                         "waxup": "WAX BUILDS UP", "voldown": "VOLUME DOWN", "hearless": "BUT YOU HEAR LESS",
                         "youhear": "WHAT YOU HEAR", "chiplisten": "A CHIP LISTENS FOR THE WHISTLE",
                         "takeout": "AND TAKES IT OUT", "since": "SINCE ABOUT 1990", "whistlew": "THE WHISTLE",
                         "mirror": "THE CHIP'S MIRROR", "gone": "NO WHISTLE", "loudaid": "A LOUD AID",
                         "sooner": "WHISTLES SOONER", "loudness": "LOUDNESS", "wline": "WHISTLE LINE",
                         "withchip": "WITH THE CHIP", "louderb": "LOUDER BEFORE THE WHISTLE", "loosewax": "LOOSE FIT OR WAX",
                         "wback": "THE WHISTLE IS BACK", "simple": "CHECK THE SIMPLE THINGS", "c_wax": "EARWAX",
                         "c_fit": "LOOSE FIT", "c_tube": "WORN TUBE", "keepi": "KEEP THE SOUND IN",
                         "takew": "TAKE THE WHISTLE OUT", "y1898": "1898", "case": "RUBBER CASE", "bat": "A SIX-VOLT BATTERY",
                         "bulky": "VERY BULKY", "today": "TODAY", "dj": "THE WEDDING DJ", "awayl": "MIC AWAY FROM THE SPEAKER",
                         "mic": "MICROPHONE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: القلم الفسفوري"),
                      "stat": [("1898", "أول جهاز كهربائي"), ("ثقيل", "كبير وثقيل"), ("6 V", "بطارية")],
                      "L": {"name": "جهاز السمع", "haw": "جهاز سمع يصفّر", "wedmic": "مايك عرس يصفّر",
                            "leakout": "الصوت يطلع من الأذن", "intomic": "ويرجع لمايكه", "howstop": "كيف توقفه؟",
                            "keepin": "احبس الصوت داخل الأذن", "snug": "تركيب مضبوط", "vent": "فتحة صغيرة",
                            "lessout": "يطلع صوت أقل", "earchange": "الأذن تتغير", "waxup": "الشمع يتجمع",
                            "voldown": "نزّل الصوت", "hearless": "بس تسمع أقل", "youhear": "اللي تسمعه",
                            "chiplisten": "شريحة تسمع الصفير", "takeout": "وتشيله", "since": "من حوالي 36 سنة",
                            "whistlew": "الصفير", "mirror": "عكس الصفير", "gone": "ما فيه صفير", "loudaid": "جهاز بصوت عالي",
                            "sooner": "يصفّر أسرع", "loudness": "الصوت", "wline": "خط الصفير", "withchip": "مع الشريحة",
                            "louderb": "صوت أعلى قبل الصفير", "loosewax": "تركيب مرتخي أو شمع", "wback": "الصفير يرجع",
                            "simple": "افحص الأشياء البسيطة", "c_wax": "الشمع", "c_fit": "التركيب", "c_tube": "الأنبوب التالف",
                            "keepi": "يحبس الصوت داخل الأذن", "takew": "ويشيل الصفير", "y1898": "1898",
                            "case": "علبة مطاط", "bat": "بطارية ست فولت", "bulky": "كبير وثقيل", "today": "اليوم",
                            "dj": "دي جي العرس", "awayl": "المايك بعيد عن السماعة", "mic": "مايك"}}}
    # camera = (focus x, focus y, zoom): the focus point is drawn at screen (540, 750)
    CAMS = {"break1": ((420, 700, 1.05), (430, 700, 1.12)), "fix1": ((470, 770, 1.3), (480, 775, 1.45)),
            "break2": ((400, 720, 1.05), (430, 740, 1.12)), "break4": ((430, 730, 1.12), (440, 735, 1.2))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "hearing": ("hook", "HEARING", 0.12), "whistles": ("hook", "WHISTLES", 0.3), "wedding": ("hook", "WEDDING", 0.62),
            "mic0": ("hook", "MICROPHONE", 0.78),
            "leaks": ("break1", "LEAKS", 0.25), "ear1": ("break1", "EAR", 0.45), "mic1": ("break1", "MICROPHONE", 0.58),
            "how1": ("break1", "HOW", 0.78), "stop1": ("break1", "STOP", 0.92),
            "keep": ("fix1", "KEEP", 0.1), "snug": ("fix1", "SNUG", 0.45), "vent": ("fix1", "VENT", 0.62),
            "right": ("fix1", "RIGHT", 0.8), "less": ("fix1", "LESS", 0.9),
            "change": ("break2", "CHANGE", 0.2), "wax": ("break2", "WAX", 0.38), "builds": ("break2", "BUILDS", 0.5),
            "turning": ("break2", "TURNING", 0.6), "stops2": ("break2", "STOPS", 0.75), "hear": ("break2", "HEAR", 0.9),
            "chip": ("fix2", "CHIP", 0.15), "listens": ("fix2", "LISTENS", 0.3), "whistle2": ("fix2", "WHISTLE", 0.5),
            "takes": ("fix2", "TAKES", 0.62), "began": ("fix2", "BEGAN", 0.8), "y1990": ("fix2", "1990", 0.9),
            "need": ("break3", "NEED", 0.3), "loud": ("break3", "LOUD", 0.5), "whistle3": ("break3", "WHISTLES", 0.8),
            "sooner": ("break3", "SOONER", 0.95),
            "chip3": ("fix3", "CHIP", 0.15), "louder3": ("fix3", "LOUDER", 0.55), "before": ("fix3", "BEFORE", 0.78),
            "starts": ("fix3", "STARTS", 0.92),
            "loose4": ("break4", "LOOSE", 0.2), "wax4": ("break4", "WAX", 0.45), "back4": ("break4", "BACK", 0.9),
            "check": ("fix4", "CHECK", 0.1), "wax5": ("fix4", "WAX", 0.45), "loose5": ("fix4", "LOOSE", 0.65),
            "worn": ("fix4", "WORN", 0.85), "tube5": ("fix4", "TUBE", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "hl": ("cta", "HIGHLIGHTER", 0.8),
            "keeping": ("reveal", "KEEPING", 0.4), "taking": ("reveal", "TAKING", 0.75), "out5": ("reveal", "OUT", 0.95),
            "old_year": ("stat", "1898", 0.15), "old_bat": ("stat", "SIXVOLT", 0.45), "old_bulk": ("stat", "BULKY", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_keeps": ("tag", "KEEPS", 0.3), "t_away": ("tag", "AWAY", 0.6), "t_speaker": ("tag", "SPEAKER", 0.92)})
        T["squeals"] = self.w("hook", "SQUEALS", 0.88, nth=1 if self.lang != "en" else 0)
        T["tube4"] = min(T["worn"], T["tube5"])
        T["s1"] = T["old_year"]
        T["s2"], T["s3"] = sorted((T["old_bat"], T["old_bulk"]))
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["b1"] = max(T["how1"] + 0.3, s("break1") + 0.9)
        T["f1"] = min(max(T["less"] + 0.3, T["vent"] + 0.9), s("break2") - 0.4)
        T["b2"] = max(T["hear"], s("break2") + 0.9)
        T["f2"] = min(max(T["y1990"] + 0.2, T["takes"] + 1.0), s("break3") - 0.4)
        T["b3"] = max(T["sooner"], s("break3") + 0.8)
        T["f3"] = min(max(T["starts"], T["louder3"] + 0.6), s("break4") - 0.4)
        T["b4"] = max(T["back4"] + 0.2, s("break4") + 0.9)
        T["f4"] = min(max(T["tube4"] + 0.9, T["wax5"] + 1.5), s("cta") - 0.2)
        self.cut(min(T["wedding"], T["mic0"]) - 0.12, "wedding", 1)
        self.cut(s("break1") - 0.12, "ear", 1)
        self.cut(s("fix2") - 0.12, "chip", 1)
        self.cut(s("break4") - 0.12, "ear", -1)
        self.cut(s("fix4") - 0.12, "check", 1)
        self.cut(s("cta") - 0.12, "show", -1)
        self.cut(s("stat") - 0.12, "old", 1)
        self.cut(s("closer") - 0.12, "show", -1)
        self.cut(s("tag") - 0.2, "wedding", 1)
        self.spans = [(T["b1"], T["f1"]), (T["b2"], T["f2"]), (T["b3"], T["f3"]), (T["b4"], T["f4"])]
        self.shakes = [(T["whistles"], 0.3, 5), (T["squeals"] - 0.1, 0.3, 5), (T["b1"], 0.3, 5), (T["f1"], 0.3, 4),
                       (T["b2"], 0.3, 5), (T["f2"], 0.3, 5), (T["b3"], 0.3, 5), (T["f3"], 0.3, 5), (T["b4"], 0.3, 5),
                       (T["f4"], 0.3, 6), (T["taking"], 0.3, 4), (T["cong2"] + 0.05, 0.35, 6), (T["t_speaker"], 0.3, 5)]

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
        fx, fy, z = (lerp(u, v, k) for u, v in zip(c0, c1))
        return (fx, fy + 210.0 / z, z)

    # ------------------------------------------------------------------ set: show (hook, cta, reveal, closer)
    SHOW_O, SHOW_S = (564, 816), 1.6
    SHOW_TIP = (716, 611)
    SHOW_DY = 30

    def draw_show(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 780, 600, "#7C8CFF", 0.26)
        vrect(c, 0, 1130, W, 130, ["#1B2036", "#0B0F24"])
        c.drawRect(R(0, 1130, W, 4), P("#FFFFFF", 0.12))
        contact_shadow(c, 590, 1138, 560, 0.5)
        ox, oy = self.SHOW_O
        sc = self.SHOW_S
        whistling = 0.0
        if ph == "hook":
            whistling = e_out(prog(t, T["whistles"] - 0.1, T["whistles"] + 0.4))
        bob = 6 * math.sin(t * 1.6)
        jit = (math.sin(t * 53) * 3.0 * whistling, math.cos(t * 47) * 2.0 * whistling)
        keep = prog(t, T["keeping"] - 0.1, T["keeping"] + 0.4) if ph == "reveal" else 0.0
        take = prog(t, T["taking"] - 0.1, T["taking"] + 0.4) if ph == "reveal" else 0.0
        c.save()
        c.translate(0, self.SHOW_DY)
        tp = bz(self.SHOW_TIP, (810 + jit[0], 645), (860, 790), (770, 905), 30)
        tube(c, tp, "#D8E4F2", 11, 1.0)
        mold_product(c, 745 + jit[0], 962 + bob + jit[1], 1.05, -18, sealed=keep)
        if keep > 0:                                                                # the sound stays inside the sealed ear plug
            flow2(c, [(700, 980), (770, 1000), (800, 1010)], t, SND, k=keep, n=4, speed=0.9, r=6, a=0.9)
        aid(c, ox + jit[0], oy + bob + jit[1], sc, hot=whistling, wheel=t * 0.4, chip=take, t=t)
        if whistling > 0:
            squeal(c, 440, 520 + bob, t, whistling, 1.1, ang=-135)
            add_glow(c, 480, 560, 300, WARN, 0.28 * whistling * (0.6 + 0.4 * math.sin(t * 20)))
        if take > 0:                                                                # the chip cancels the whistle: a flat line
            wave(c, 150, 380, 1075, 26 * (1 - take), 40, -t * 14, TEAL, a=take, w=7)
        c.restore()
        foot(c, "#0B0F24")

    def ui_show(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        ox, oy = self.SHOW_O
        sc = self.SHOW_S
        if ph == "hook":
            self.chip(540, 330, "haw", 0.3, min(T["wedding"], T["mic0"]) - 0.2, accent=WARN, size=50)
        elif ph == "cta":
            pass
        elif ph == "reveal":
            dy = self.SHOW_DY
            self.label(745, 975 + dy, 780, 1170, "keepi", T["keeping"] - 0.1, s("stat") - 0.2, accent=TEAL, size=34)
            ax, ay = aid_xy(ox, oy, sc, -96, 28)
            self.label(ax, ay + dy, 300, 1170, "takew", T["taking"] - 0.1, s("stat") - 0.2, accent=TEAL, size=34)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: wedding (hook second half, tag)
    SPK = (825, 1150)

    def draw_wedding(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        tag = ph == "tag"
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#120A2E", "#2A1550", "#4A2060"])
        add_glow(c, 540, 700, 520, "#C77DFF", 0.2)
        fairy_lights(c, t)
        rings2(c, 170, 640, 0.9, t)
        vrect(c, 0, 1150, W, 110, ["#3A2418", "#1C1109"])
        c.drawRect(R(0, 1150, W, 4), P("#FFFFFF", 0.14))
        sx, sy = self.SPK
        if not tag:
            sq = e_out(prog(t, min(T["wedding"], T["mic0"]) - 0.1, T["squeals"] + 0.2))
            mic_x, mic_y, ang = 470, 870, 18
            bx = 470
            c.drawLine(bx, 1150, bx, 920, P("#2D3347", 1, stroke=11))
            c.drawRRect(rr(bx - 70, 1138, 140, 22, 10), P("#2D3347"))
            cable = bz((bx + 10, 1146), (560, 1190), (660, 1196), (sx - 110, 1120), 30)
            stroke_pts(c, cable, "#0B0F1A", 7)
            flow2(c, cable, t, AMP, k=sq, n=5, speed=0.55, r=6, a=0.9)
            pa_speaker(c, sx, sy, 1.0, t, sq)
            for i in range(4):                                                      # sound rings from the speaker to the mic
                u = ((t * 0.9) + i / 4) % 1.0
                r_ = 110 + 330 * u
                c.drawArc(R(sx - 8 - r_, 980 - r_, 2 * r_, 2 * r_), 156, 48, False, P(SND, 0.85 * (1 - u) * sq, stroke=10 * (1 - 0.4 * u)))
            mic_handheld(c, mic_x, mic_y, 1.0, ang, glow=sq)
            squeal(c, mic_x - 10, mic_y - 44, t, sq, 1.0, ang=-125)
            add_glow(c, mic_x, mic_y, 280, WARN, 0.22 * sq * (0.6 + 0.4 * math.sin(t * 20)))
        else:
            walk = e_io(prog(t, T["t_keeps"] - 0.1, T["t_away"] + 0.9))
            dj_x = lerp(560, 240, walk)
            near = 1 - walk                                                         # 1 close to the speaker .. 0 far away
            sq = near * (1 - prog(t, T["t_keeps"] + 0.1, T["t_away"])) * 1.0
            pa_speaker(c, sx, sy, 1.0, t, 0.3 + 0.7 * near)
            mx, my = dj_x - 62, 936
            for i in range(4):
                u = ((t * 0.9) + i / 4) % 1.0
                r_ = 110 + 330 * u
                al = 0.85 * (1 - u) * clamp(near * 1.4 - 0.1) * (1 - 0.0)
                c.drawArc(R(sx - 8 - r_, 980 - r_, 2 * r_, 2 * r_), 156, 48, False, P(SND, al, stroke=10 * (1 - 0.4 * u)))
            person(c, dj_x, 1150, 340, "#6D5BD0", t, pose="walk" if 0.02 < walk < 0.98 else "carry", face=-1, hair="#1F1A17")
            mic_handheld(c, mx, my, 0.8, -30, glow=near * 0.5)
            squeal(c, mx - 8, my - 36, t, sq, 0.8, ang=-125)
            ok = prog(t, T["t_away"] + 0.7, T["t_away"] + 1.2)
            if ok > 0:
                add_glow(c, mx, my, 200, GOOD, 0.35 * ok)
        foot(c, "#1C1109")

    def ui_wedding(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "wedmic", min(T["wedding"], T["mic0"]) - 0.1, s("break1") - 0.1, accent=WARN, size=50)
        else:
            self.chip(540, 330, "dj", s("tag") + 0.1, T["t_keeps"] - 0.1, accent="#C4B5FD", size=50)
            self.chip(540, 330, "awayl", T["t_keeps"] - 0.1, self.duration + 1, accent=GOOD, size=46)

    # ------------------------------------------------------------------ set: ear (break1, fix1, break2, break4)
    def ear_state(self, t, ph):
        T = self.T
        g, vent, wax, vol, leak, loop, down = 14.0, 0.0, 0.0, 0.85, 0.0, 0.0, 0.0
        if ph == "break1":
            leak = e_out(prog(t, T["leaks"] - 0.2, T["leaks"] + 0.6))
            loop = prog(t, T["mic1"] - 0.5, T["mic1"] + 0.9)
        elif ph == "fix1":
            k = e_io(prog(t, T["snug"] - 0.1, T["snug"] + 0.7))
            g = 14.0 * (1 - k)
            vent = e_io(prog(t, T["vent"] - 0.15, T["vent"] + 0.45))
            leak = (1 - k) + 0.2 * k * vent
            loop = 1 - k
        elif ph == "break2":
            g = 11.0 * e_io(prog(t, T["change"] - 0.1, T["change"] + 0.9))
            wax = e_io(prog(t, T["wax"] - 0.1, T["wax"] + 1.1))
            vent = 1.0
            down = e_io(prog(t, T["turning"] - 0.1, T["turning"] + 1.0))
            vol = 0.85 - 0.6 * down
            base = clamp(g / 11.0 * 0.6 + wax * 0.5)
            leak = base * (vol / 0.85)
            loop = clamp(base * 1.5 - 0.2) * (1 - e_io(prog(t, T["turning"] + 0.3, T["stops2"] + 0.4)))
        elif ph == "break4":
            gt = min(T["loose4"], T["back4"] - 0.7)
            g = 14.0 * e_io(prog(t, gt, gt + 0.7))
            wax = e_io(prog(t, T["wax4"] - 0.1, T["wax4"] + 1.0))
            vent = 1.0
            leak = clamp(g / 14.0 * 0.7 + wax * 0.4)
            loop = prog(t, max(gt + 0.4, T["back4"] - 1.1), max(gt + 1.4, T["back4"] - 0.1))
        return dict(gap=g, vent=vent, wax=wax, vol=vol, leak=leak, loop=loop, down=down)

    def draw_ear(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in self.CAMS:
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.25, 0.3
        st = self.ear_state(t, ph)
        self.view(c, self.cam_for(ph, t))
        ear_bg(c, t, drum=st["vol"])
        wax_blobs(c, st["wax"])
        ox, oy = AID_O
        tube_pts = bz((ox + 95, oy - 128), (372, 640), (318, 730), (HX - 16, CY - 4), 30)
        tube(c, tube_pts, "#D8E4F2", 10)
        earmold(c, st["gap"], st["vent"], seal=(1.0 if ph == "fix1" and st["gap"] < 1.0 else 0.0))
        wheel = 0.9 + 2.0 * (1 - st["vol"]) * 1.6
        aid(c, ox, oy, 1.0, hot=st["loop"], wheel=wheel)
        if ph == "fix1":
            self.ui["mold"] = (HX + 80, CY - CH / 2 + 4)
        # sound: out of the plug to the drum, leaking out, round the aid
        main_k = clamp(st["vol"] * (1 - 0.3 * st["wax"]) - 0.05)
        flow2(c, [(HX + 160, CY), (DX - 16, CY)], t, SND, k=main_k, n=8, speed=0.55, r=4 + 7 * st["vol"], a=1.0)
        leak_top = bz((HX + 150, CY - CH / 2 + 8), (330, 748), (170, 700), (212, 530), 40)
        leak_bot = bz((HX + 150, CY + CH / 2 - 8), (330, 852), (200, 900), (120, 960), 40)
        vent_leak = bz((HX - 20, CY - 36), (270, 740), (250, 660), (214, 538), 30)
        flow2(c, leak_top, t, LEAKC, k=st["leak"], n=9, speed=0.42, r=5 + 4 * st["leak"], a=0.95)
        flow2(c, leak_bot, t, LEAKC, k=st["leak"] * 0.8, n=6, speed=0.4, r=5 + 3 * st["leak"], a=0.8)
        if st["vent"] > 0.5:
            flow2(c, vent_leak, t, LEAKC, k=0.25 + 0.2 * st["leak"], n=4, speed=0.4, r=4, a=0.7)
        hook_world = [(ox + p[0], oy + p[1]) for p in aid_pts()[:17][::-1]]
        amp_path = hook_world + tube_pts[1:]
        flow2(c, amp_path, t, AMP, k=clamp(0.35 + 0.65 * max(st["loop"], st["leak"] * 0.6)), n=9, speed=0.5,
              r=5 + 5 * st["loop"], a=0.95)
        if st["loop"] > 0.02:
            squeal(c, 160, 470, t, st["loop"], 1.0, ang=-140)
            add_glow(c, 212, 540, 260, WARN, 0.3 * st["loop"] * (0.6 + 0.4 * math.sin(t * 20)))
        self.ui["st"] = st
        c.restore()
        foot(c, "#161E52")

    def ui_ear(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 330, "leakout", T["leaks"] - 0.3, T["mic1"] - 0.3, accent="#FF8FA3", size=44)
            self.chip(540, 330, "intomic", T["mic1"] - 0.3, T["how1"] - 0.2, accent=WARN, size=46)
            self.chip(540, 330, "howstop", T["how1"] - 0.2, s("fix1") - 0.1, accent=HILITE, size=56)
            self.badge("alert", T["b1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["b1"], 1.0)
        elif ph == "fix1":
            self.chip(540, 330, "keepin", T["keep"] - 0.2, T["snug"] - 0.3, accent=TEAL, size=52)
            self.chip(540, 330, "snug", T["snug"] - 0.3, T["vent"] - 0.3, accent=GOOD, size=56)
            self.chip(540, 330, "vent", T["vent"] - 0.3, T["less"] - 0.3, accent=GOOD, size=56)
            self.chip(540, 330, "lessout", T["less"] - 0.3, s("break2") - 0.1, accent=GOOD, size=48)
            self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "break2":
            self.chip(540, 330, "earchange", T["change"] - 0.3, T["wax"] - 0.3, accent="#94A3B8", size=52)
            self.chip(540, 330, "waxup", T["wax"] - 0.3, T["turning"] - 0.3, accent=WAXC, size=52)
            self.chip(540, 330, "voldown", T["turning"] - 0.3, T["hear"] - 0.3, accent=HILITE, size=52)
            self.chip(540, 330, "hearless", T["hear"] - 0.3, s("fix2") - 0.1, accent=WARN, size=52)
            st = self.ui.get("st", {})
            v2.gauge(self._c, 660, 1000, [(self.L["youhear"], st.get("vol", 0.85) / 0.85, "#FF8FA3")],
                     prog(tw, T["turning"] - 0.2, T["turning"] + 0.3), w=380)
            self.badge("alert", T["b2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["b2"], 1.0)
        elif ph == "break4":
            self.chip(540, 330, "loosewax", T["loose4"] - 0.3, T["back4"] - 0.4, accent="#94A3B8", size=52)
            self.chip(540, 330, "wback", T["back4"] - 0.4, s("fix4") - 0.1, accent=WARN, size=54)
            self.badge("alert", T["b4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["b4"], 1.0)

    # ------------------------------------------------------------------ set: chip (fix2, break3, fix3)
    def draw_chip(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
        for gy in range(420, 1250, 70):
            c.drawLine(0, gy, W, gy, P("#FFFFFF", 0.035, stroke=2))
        if ph == "fix2":
            listen = prog(t, T["chip"] - 0.1, T["listens"] + 0.4)
            ic_chip(c, 540, 600, 1.15, t, glow=listen)
            for i in range(3):                                                      # the chip listens: rings run in
                u = ((t * 0.8) + i / 3) % 1.0
                c.drawArc(R(300 - 150 * (1 - u), 600 - 150 * (1 - u), 300 * (1 - u), 300 * (1 - u)), -50, 100, False,
                          P(WARN, 0.8 * u * listen, stroke=9))
            wh = prog(t, T["whistle2"] - 0.2, T["whistle2"] + 0.4)
            mr = prog(t, T["takes"] - 0.1, T["takes"] + 0.5)
            ph1 = -t * 13
            wave(c, 110, 970, 880, 46, 74, ph1, WARN, a=wh)
            wave(c, 110, 970, 1020, 46, 74, ph1 + math.pi, "#60A5FA", a=mr)
            cancel = e_io(prog(t, T["takes"] + 0.2, T["takes"] + 1.0))
            sumcol = mix(WARN, GOOD, cancel)
            wave(c, 110, 970, 1160, 46 * (1 - cancel), 74, ph1, sumcol, a=max(wh * 0.9, mr))
            text(c, "+", 56, 975, 70, "#CBD5E1", "Poppins-Black", a=mr)
            text(c, "=", 56, 1115, 70, "#CBD5E1", "Poppins-Black", a=mr)
            if cancel > 0.9:
                add_glow(c, 540, 1160, 260, GOOD, 0.3 * (cancel - 0.9) * 10 * (0.6 + 0.4 * math.sin(t * 8)))
        else:
            fx = ph == "fix3"
            xm = 140 + 800 * (0.55 + 0.35 * e_io(prog(t, T["chip3"] + 0.1, T["chip3"] + 1.2)) if fx else 0.55)
            if ph == "break3":
                lv = lerp(0.25, 0.5, e_io(prog(t, T["need"], T["whistle3"] - 0.3)))
                lv += 0.32 * e_io(prog(t, T["whistle3"] - 0.3, T["whistle3"] + 0.1))
                loop = prog(t, T["whistle3"] - 0.05, T["whistle3"] + 0.4)
            else:
                lv = 0.8 + 0.07 * e_io(prog(t, T["louder3"] - 0.1, T["louder3"] + 0.9))
                loop = (1 - e_io(prog(t, T["chip3"] + 0.1, T["chip3"] + 0.9))) * 1.0
            xf = 140 + 800 * lv
            wave(c, 100, 980, 620, 10 + 70 * lv, 90, -t * 12, mix(AMP, WARN, loop), a=0.95, w=9)
            c.drawRRect(rr(140, 840, 800, 80, 40), P("#0B1220", 0.9))
            c.drawRRect(rr(140, 840, 800, 80, 40), P("#FFFFFF", 0.3, stroke=3))
            fw = max(60.0, xf - 140)
            c.save()
            c.clipRRect(rr(140, 840, 800, 80, 40), skia.ClipOp.kIntersect, True)
            c.drawRect(R(140, 840, fw, 80), lin_paint(140, 0, 940, 0, [TEAL, mix(AMP, WARN, loop)], [0.0, 1.0]))
            c.restore()
            add_glow(c, xf, 880, 60, mix(AMP, WARN, loop), 0.7)
            c.drawLine(xm, 790, xm, 970, P(WARN, 0.95, stroke=7))
            for yy in range(796, 970, 22):
                c.drawRect(R(xm - 3, yy, 6, 11), P("#0B1220", 0.7))
            if fx:
                ic_chip(c, xm, 760, 0.3, t, glow=1.0)
            squeal(c, xm, 780, t, loop, 0.9, ang=-90)
            if loop > 0.1:
                add_glow(c, xm, 870, 300, WARN, 0.25 * loop * (0.6 + 0.4 * math.sin(t * 20)))
            self.ui["xm"] = xm
            self.ui["xf"] = xf
        foot(c, "#0B1030")

    def ui_chip(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "fix2":
            self.chip(540, 330, "chiplisten", T["chip"] - 0.2, T["takes"] - 0.3, accent=TEAL, size=44)
            self.chip(540, 330, "takeout", T["takes"] - 0.3, T["began"] - 0.2, accent=GOOD, size=52)
            self.chip(540, 330, "since", T["began"] - 0.2, s("break3") - 0.1, accent=HILITE, size=54)
            self.chip(310, 796, "whistlew", T["whistle2"] - 0.1, s("break3") - 0.1, accent=WARN, size=30)
            self.chip(310, 936, "mirror", T["takes"] - 0.1, s("break3") - 0.1, accent="#60A5FA", size=30)
            self.chip(310, 1076, "gone", T["takes"] + 0.8, s("break3") - 0.1, accent=GOOD, size=30)
            self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)
        elif ph == "break3":
            self.chip(540, 330, "loudaid", T["need"] - 0.2, T["whistle3"] - 0.3, accent=HILITE, size=54)
            self.chip(540, 330, "sooner", T["whistle3"] - 0.3, s("fix3") - 0.1, accent=WARN, size=54)
            self.chip(250, 1010, "loudness", T["need"] - 0.2, s("fix3") - 0.1, accent="#94A3B8", size=30)
            xm = self.ui.get("xm", 140 + 800 * 0.55)
            self.chip(xm, 1010, "wline", T["need"], s("fix3") - 0.1, accent=WARN, size=28)
            self.badge("alert", T["b3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["b3"], 1.0)
        else:
            self.chip(540, 330, "withchip", T["chip3"] - 0.2, T["louder3"] - 0.3, accent=TEAL, size=54)
            self.chip(540, 330, "louderb", T["louder3"] - 0.3, s("break4") - 0.1, accent=GOOD, size=48)
            self.chip(250, 1010, "loudness", s("fix3"), s("break4") - 0.1, accent="#94A3B8", size=30)
            xm = self.ui.get("xm", 140 + 800 * 0.9)
            self.chip(xm, 1010, "wline", s("fix3"), s("break4") - 0.1, accent=WARN, size=28)
            self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: check (fix4)
    def draw_check(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
        mir = -1 if self.rtl else 1
        cards = ((560, T["wax5"], icon_wax), (790, T["loose5"], icon_fit), (1020, T["tube4"], icon_tube))
        for i, (cy_, t0, icon) in enumerate(cards):
            p = e_back(prog(t, t0 - 0.35, t0 + 0.15))
            if p <= 0:
                continue
            c.save()
            c.translate(540, cy_)
            c.scale(p, p)
            c.translate(-540, -cy_)
            v2.glass(c, 70, cy_ - 98, 940, 196, r=36, a=clamp(p))
            ix = 200 if mir > 0 else 880
            icon(c, ix, cy_, 1.05, t)
            ck = e_back(prog(t, t0 + 0.7, t0 + 1.1))
            if ck > 0:
                kx = 940 if mir > 0 else 140
                c.save()
                c.translate(kx, cy_)
                c.scale(ck, ck)
                c.drawCircle(0, 0, 40, P(GOOD))
                c.drawCircle(0, 0, 40, P("#FFFFFF", 0.95, stroke=5))
                pth = skia.Path()
                pth.moveTo(-16, 2)
                pth.lineTo(-4, 14)
                pth.lineTo(18, -12)
                c.drawPath(pth, P("#FFFFFF", 1, stroke=9))
                c.restore()
            c.restore()
        foot(c, "#0B1030")

    def ui_check(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.chip(540, 330, "simple", T["check"] - 0.2, s("cta") - 0.15, accent=HILITE, size=50)
        x = 650 if not self.rtl else 430
        self.chip(x, 560, "c_wax", T["wax5"] - 0.3, s("cta") - 0.15, accent=WAXC, size=44)
        self.chip(x, 790, "c_fit", T["loose5"] - 0.3, s("cta") - 0.15, accent=MOLD, size=44)
        self.chip(x, 1020, "c_tube", T["tube4"] - 0.3, s("cta") - 0.15, accent="#C9B28A", size=44)
        self.badge("check", T["f4"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: old (stat)
    def draw_old(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#1A1208", "#2A1C10", "#120C06"])
        add_glow(c, 460, 900, 520, "#FFB86B", 0.16)
        vrect(c, 0, 1110, W, 150, ["#4A3020", "#24160C"])
        c.drawRect(R(0, 1110, W, 4), P("#FFFFFF", 0.14))
        k = e_back(prog(t, T["old_year"] - 0.25, T["old_year"] + 0.35))
        bat = prog(t, T["old_bat"] - 0.1, T["old_bat"] + 0.4) * (1 - prog(t, T["old_bulk"] - 0.1, T["old_bulk"] + 0.3) * 0.6)
        c.save()
        c.translate(390, 940)
        c.scale(0.98 * k, 0.98 * k)
        c.translate(-390, -940)
        old_rig(c, 390, 940, t, glow=bat)
        c.restore()
        nk = e_back(prog(t, T["old_bulk"] - 0.1, T["old_bulk"] + 0.5))
        if nk > 0:                                                                   # a tiny modern aid for scale
            c.save()
            c.translate(905, 1040)
            c.scale(nk, nk)
            c.translate(-905, -1040)
            contact_shadow(c, 900, 1100, 130, 0.5)
            aid(c, 925, 960, 0.56, wheel=t * 0.3)
            c.restore()
            br = bz((700, 700), (790, 640), (860, 640), (905, 760), 20)
            stroke_pts(c, br, HILITE, 5, 0.9 * nk)
        foot(c, "#120C06")

    def ui_old(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.chip(330, 700, "y1898", T["old_year"] - 0.1, s("closer") - 0.15, accent="#F6D68A", size=40)
        self.chip(330, 770, "case", T["old_bat"] - 0.1, s("closer") - 0.15, accent="#94A3B8", size=34)
        self.chip(850, 760, "today", T["old_bulk"], s("closer") - 0.15, accent=GOOD, size=34)
        self.chip(540, 640, "bulky", T["old_bulk"] - 0.1, s("closer") - 0.15, accent=WARN, size=44)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 90.0), -22), (T["whistles"] - 0.05, sfx.beep(2500.0, 0.5), -16),
              (T["whistles"], sfx.riser(0.9, 15), -16), (T["squeals"] - 0.05, sfx.beep(2300.0, 0.5), -16)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 61), -6), (T["leaks"], sfx.riser(0.9, 17), -14),
               (T["b1"], sfx.womp(), -10), (T["b1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["snug"], sfx.click(62), -6), (T["vent"], sfx.pop(63), -8), (T["f1"], sfx.ding(), -8),
               (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["wax"], sfx.thud(0.3, 65), -12),
               (T["turning"], sfx.click(66), -6), (T["b2"], sfx.womp(), -10), (T["b2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 67), -6), (T["chip"], sfx.beep(1500.0, 0.08), -10),
               (T["takes"], sfx.sparkle(0.8, 9, 68), -10), (T["f2"], sfx.ding(), -8), (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 69), -6), (T["whistle3"] - 0.05, sfx.beep(2400.0, 0.5), -16),
               (T["b3"], sfx.womp(), -10), (T["b3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["chip3"], sfx.beep(1500.0, 0.08), -10), (T["louder3"], sfx.sparkle(0.7, 8, 70), -10),
               (T["f3"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 71), -6), (T["loose4"], sfx.snap(72), -10),
               (T["back4"] - 0.5, sfx.beep(2400.0, 0.5), -16), (T["b4"], sfx.womp(), -10),
               (T["b4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 73), -6), (T["wax5"], sfx.pop(74), -6),
               (T["loose5"], sfx.pop(75), -6), (T["tube4"], sfx.pop(76), -6), (T["f4"], sfx.ding(), -8),
               (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["keeping"], sfx.click(95), -6),
               (T["taking"], sfx.sparkle(0.8, 9, 96), -10), (T["out5"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4),
               (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_keeps"], sfx.click(105), -6),
               (T["t_speaker"], sfx.ding(), -8)]
        return ev


NAME = "hearingaid"
EPISODE = HearingAid
