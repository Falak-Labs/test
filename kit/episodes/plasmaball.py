"""Episode 155 - plasma ball (a metal tip in the middle of a glass ball sends thousands of volts into a low-pressure gas and the
gas glows; one gas alone is a dull red blob, makers mix gases: argon makes the thin threads, a little xenon adds flowers at their
tips; glass blocks electricity, but a finger gives the charge an easy way out - the body is mostly salt water, so charge flows
through it - and the threads run to the finger; the ball is also a tiny radio transmitter that can disturb cordless phones, Wi-Fi
and laptop touchpads, so keep them away; the power swings back and forth about 35,000 times a second - the researched entry in
higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up ball, hand, phone, router and laptop, no brand, no faces.

Sets: ball (hook: a finger comes to the ball and the threads run to it; break1: why? the ball cannot see you; cta; reveal: the
light chases the finger, the charge flows out through the arm; closer), tip (fix1: the metal tip, bolts, the gas glows red),
gas (break2: a dull red blob; fix2: argon threads and xenon flowers), glass (break3: threads stop at the glass wall; fix3: the
finger touches, charge flows through the arm, salt water), radio (break4: waves hit a phone, a router and a laptop; fix4: they
move away and are fine), stat (35,000 swings a second: a wave on a screen), hand (tag: a hand held to the ball).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401  (a small drawing helper shared with the shampoo scene)

VIO, PINK, BLUE, REDG, CYAN, GOLD = "#A78BFA", "#F472B6", "#7DD3FC", "#FF4D5E", "#7DD3FC", "#FBBF24"
SKIN, SKIN_D, SKIN_L, SLEEVE = "#F7CFA6", "#D9A070", "#FFE6CC", "#4C5BD4"
GREEN = "#34D399"


# ---------------------------------------------------------------------------------------------- the ball
def stand(c, cx, cy, rad, a=1.0):
    y0 = cy + rad * 0.9
    c.drawOval(R(cx - rad * 0.8, y0 + rad * 0.14, rad * 1.6, rad * 0.22), P("#000000", 0.4 * a, blur=16))
    box_ = rr(cx - rad * 0.58, y0 + rad * 0.02, rad * 1.16, rad * 0.22, rad * 0.09)
    c.drawRRect(box_, lin_paint(cx - rad * 0.58, 0, cx + rad * 0.58, 0, ["#2A2F4F", "#6A729C", "#2A2F4F"], [0.0, 0.5, 1.0], a))
    c.drawRRect(box_, P("#FFFFFF", 0.35 * a, stroke=3))


def eff_ang(ang, fa, gather):
    """Direction of a thread when it is pulled toward the finger (angle fa) by gather 0..1."""
    d = ((ang - fa + 180.0) % 360.0) - 180.0
    return fa + d * lerp(1.0, 0.14, gather)


def thread(c, cx, cy, r0, r1, ang, t, seed, a=1.0, w=1.0, col=VIO, amp=20.0):
    """One wobbling thread of light from radius r0 to r1 at angle ang; returns its tip."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    path = skia.Path()
    end = (cx, cy)
    for i in range(15):
        u = i / 14.0
        r = lerp(r0, r1, u)
        env = math.sin(min(1.0, u * 1.2) * math.pi * 0.5) * (1 - 0.85 * prog(u, 0.8, 1.0))
        wob = amp * env * (math.sin(u * 6.5 + t * 3.0 + seed * 1.7) + 0.5 * math.sin(u * 13.0 - t * 4.1 + seed * 2.3))
        end = (cx + ca * r - sa * wob, cy + sa * r + ca * wob)
        path.moveTo(*end) if i == 0 else path.lineTo(*end)
    c.drawPath(path, P(col, 0.2 * a, stroke=24 * w, blur=10))
    c.drawPath(path, P(col, 0.55 * a, stroke=9 * w))
    c.drawPath(path, P("#FFFFFF", 0.95 * a, stroke=3.2 * w))
    return end


def flower(c, x, y, r, a=1.0, rot=0.0, col=PINK):
    if a <= 0.02 or r < 2:
        return
    add_glow(c, x, y, r * 2.4, col, 0.5 * a)
    for k in range(5):
        an = math.radians(rot + k * 72)
        px, py = x + math.cos(an) * r * 0.62, y + math.sin(an) * r * 0.62
        c.drawCircle(px, py, r * 0.5, P(col, 0.92 * a))
        c.drawCircle(px, py, r * 0.5, P("#FFFFFF", 0.55 * a, stroke=2))
    c.drawCircle(x, y, r * 0.36, P("#FFF1B8", a))


def electrode(c, cx, cy, s, a=1.0, glow=1.0, post=0.0):
    if post > 0:
        c.drawRRect(rr(cx - 7 * s, cy + 12 * s, 14 * s, post, 5),
                    lin_paint(cx - 7 * s, 0, cx + 7 * s, 0, ["#7A83A8", "#E5E9F8", "#7A83A8"], [0.0, 0.5, 1.0], a))
    if glow > 0.02:
        add_glow(c, cx, cy, 80 * s, "#E9D5FF", 0.8 * a * glow)
    c.drawCircle(cx, cy, 26 * s, rad_paint(cx - 9 * s, cy - 9 * s, 42 * s, ["#FFFFFF", "#C9CFE6", "#7A83A8"], [0.0, 0.5, 1.0], a))
    c.drawCircle(cx, cy, 26 * s, P("#FFFFFF", 0.6 * a, stroke=2.5))


def bolt(c, x, y, ang, ln, seed, a=1.0):
    """A short jagged spark."""
    rng = random.Random(seed)
    path = skia.Path()
    path.moveTo(x, y)
    px, py = x, y
    for _ in range(6):
        an = math.radians(ang + rng.uniform(-38, 38))
        px += math.cos(an) * ln / 6.0
        py += math.sin(an) * ln / 6.0
        path.lineTo(px, py)
    c.drawPath(path, P("#C4B5FD", 0.5 * a, stroke=14, blur=6))
    c.drawPath(path, P("#FFFFFF", a, stroke=4))


def gas_dots(c, cx, cy, rad, t, a=1.0, two=False):
    """Little gas atoms drifting about inside the ball (two colours for the mix)."""
    for i in range(40):
        ph = i * 2.399
        r = rad * 0.86 * math.sqrt((i + 0.5) / 40.0)
        x = cx + r * math.cos(ph + t * 0.35 * (1 if i % 2 else -1)) + 10 * math.sin(t * 1.7 + i)
        y = cy + r * math.sin(ph + t * 0.35 * (1 if i % 2 else -1)) + 10 * math.cos(t * 1.3 + i * 1.3)
        col = (VIO if i % 2 else PINK) if two else "#E9D5FF"
        c.drawCircle(x, y, 5.5 if i % 3 else 8, P(col, 0.8 * a))


def ball(c, cx, cy, rad, t, a=1.0, n=9, gather=0.0, fa=0.0, glow=0.0, blob=0.0, reach=1.0, flowers=0.0, es=1.0,
         seed=0, wall=0.0, dots=0.0, two=False, tips_out=None):
    """The plasma ball: stand, dark glass sphere, glow, red blob, n threads (pulled toward angle fa), electrode, glass shine."""
    if a <= 0.01 or rad < 4:
        return
    stand(c, cx, cy, rad, a)
    c.drawCircle(cx, cy, rad, rad_paint(cx, cy, rad, ["#1E1146", "#0F0A2C", "#070518"], [0.0, 0.7, 1.0], a))
    c.save()
    clip = skia.Path()
    clip.addCircle(cx, cy, rad - 3)
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    if glow > 0.02:
        c.drawCircle(cx, cy, rad, rad_paint(cx, cy, rad, [(PINK, 0.42 * glow), (VIO, 0.30 * glow), (BLUE, 0.0)], [0.0, 0.55, 1.0], a))
    for k in range(2 if blob > 0.02 else 0):
        bx, by = cx + 22 * math.sin(t * 1.3 + k * 2.0), cy + 16 * math.cos(t * 1.1 + k)
        add_glow(c, bx, by, rad * (0.66 - 0.14 * k), REDG, (0.8 - 0.28 * k) * blob * a)
    if dots > 0.02:
        gas_dots(c, cx, cy, rad, t, dots * a, two)
    c.restore()
    if n > 0 and reach > 0.03:
        for i in range(n):
            base = i * 360.0 / n + 23 * math.sin(seed + i * 1.9) + t * (6 + 3 * (i % 3)) * (1 if i % 2 else -1)
            ang = eff_ang(base, fa, gather)
            end = thread(c, cx, cy, 18, rad * 0.95 * reach, ang, t, seed + i, a, 1.0 if i % 3 else 1.25,
                         (VIO, BLUE, PINK)[i % 3])
            if tips_out is not None:
                tips_out.append(end)
            if flowers > 0.02:
                flower(c, end[0], end[1], 21 * flowers, a * clamp(flowers), ang + t * 40)
    es_ = es * rad / 250.0
    electrode(c, cx, cy, es_, a, glow=max(0.3, glow, 0.6 if n > 0 else 0.0), post=rad - 12 if es_ <= 1.01 else rad - 20)
    c.drawCircle(cx, cy, rad, P("#FFFFFF", 0.06 * a))
    if wall > 0.02:
        c.drawCircle(cx, cy, rad - 8, P("#9FC4FF", 0.55 * wall * a, stroke=20))
    c.drawCircle(cx, cy, rad, P("#DCE6FF", 0.8 * a, stroke=6))
    hl = skia.Path()
    hl.addArc(R(cx - rad * 0.86, cy - rad * 0.86, rad * 1.72, rad * 1.72), 205, 50)
    c.drawPath(hl, P("#FFFFFF", 0.7 * a, stroke=11))
    c.drawCircle(cx + rad * 0.62, cy - rad * 0.58, rad * 0.05, P("#FFFFFF", 0.7 * a))


# ---------------------------------------------------------------------------------------------- hands and icons
def flow_dots(c, x0, x1, y, t, a, n=10):
    """Bright charge dots running from x0 to x1 along y."""
    for i in range(n):
        u = (t * 0.55 + i / float(n)) % 1.0
        px, py = lerp(x0, x1, u), y + 10 * math.sin(i * 2.3 + t * 5)
        add_glow(c, px, py, 28, "#E9D5FF", 0.55 * a)
        c.drawCircle(px, py, 8, P("#FFFFFF", 0.95 * a))


def finger(c, tx, ty, ang=0.0, s=1.0, a=1.0, flow=0.0, t=0.0, glow=0.0):
    """A made-up hand whose pointing finger tip is at (tx, ty); the finger points along ang (0 = to the left), the arm leaves to the
    right (off the frame).  flow = charge dots running down the arm."""
    if a <= 0.01:
        return
    c.save()
    c.translate(tx, ty)
    c.rotate(ang)
    c.scale(s, s)
    skin = lin_paint(0, -70, 0, 100, [SKIN_L, SKIN, SKIN_D], [0.0, 0.45, 1.0], a)
    c.drawRRect(rr(520, -84, 700, 190, 44), P(SLEEVE, a))
    c.drawRRect(rr(520, -84, 40, 190, 20), P("#3A47B0", a))
    c.drawRRect(rr(410, -54, 150, 130, 30), skin)
    c.drawRRect(rr(190, -74, 240, 176, 62), skin)
    c.drawRRect(rr(0, -37, 300, 74, 37), skin)
    c.drawRRect(rr(12, -27, 64, 32, 16), P("#FFEDEE", 0.95 * a))
    c.drawRRect(rr(0, -37, 300, 74, 37), P(SKIN_D, 0.55 * a, stroke=3))
    c.drawRRect(rr(200, 36, 170, 58, 29), skin)
    c.drawRRect(rr(200, 36, 170, 58, 29), P(SKIN_D, 0.6 * a, stroke=3))
    for i in range(3):
        c.drawLine(300 + i * 34, -62 + i * 8, 300 + i * 34, -34 + i * 8, P(SKIN_D, 0.5 * a, stroke=3))
    if flow > 0.02:
        flow_dots(c, 10, 1100, 10, t, flow * a)
    if glow > 0.02:
        add_glow(c, 0, 0, 90, "#F5EEFF", 0.8 * glow * a)
    c.restore()


def hand_open(c, tx, ty, rad, s=1.0, a=1.0, flow=0.0, t=0.0, glow=0.0):
    """An open hand pressed on the glass: (tx, ty) = middle of the finger tips, the fingers point left, the arm leaves to the right."""
    if a <= 0.01:
        return
    c.save()
    c.translate(tx, ty)
    c.scale(s, s)
    skin = lin_paint(0, -110, 0, 110, [SKIN_L, SKIN, SKIN_D], [0.0, 0.45, 1.0], a)
    c.drawRRect(rr(330, -92, 760, 184, 40), P(SLEEVE, a))
    c.drawRRect(rr(330, -92, 36, 184, 18), P("#3A47B0", a))
    c.drawRRect(rr(250, -64, 110, 128, 26), skin)
    c.save()
    c.translate(140, 96)
    c.rotate(-28)
    c.drawRRect(rr(-130, -22, 150, 44, 22), skin)
    c.drawRRect(rr(-130, -22, 150, 44, 22), P(SKIN_D, 0.5 * a, stroke=3))
    c.restore()
    c.drawRRect(rr(90, -112, 190, 224, 60), skin)
    for yy, off in ((-84, 6), (-28, 0), (28, 2), (84, 16)):
        tipx = math.sqrt(max(0.0, rad * rad - yy * yy)) - rad + off
        c.drawRRect(rr(tipx, yy - 24, 170 - tipx, 48, 24), skin)
        c.drawRRect(rr(tipx, yy - 24, 170 - tipx, 48, 24), P(SKIN_D, 0.5 * a, stroke=3))
    if flow > 0.02:
        flow_dots(c, 40, 1000, 0, t, flow * a)
    if glow > 0.02:
        add_glow(c, 0, 0, 120, "#F5EEFF", 0.8 * glow * a)
    c.restore()


def eye_icon(c, x, y, s=1.0, a=1.0):
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-95, 0)
    p.quadTo(0, -86, 95, 0)
    p.quadTo(0, 86, -95, 0)
    p.close()
    c.drawPath(p, P("#F8FAFC", 0.97 * a))
    c.drawPath(p, P("#94A3B8", 0.9 * a, stroke=5))
    c.drawCircle(0, 0, 38, rad_paint(-8, -8, 52, ["#7DD3FC", "#2563EB", "#1E3A8A"], [0.0, 0.6, 1.0], a))
    c.drawCircle(0, 0, 17, P("#0B1030", a))
    c.drawCircle(-9, -10, 7, P("#FFFFFF", 0.9 * a))
    c.restore()


def xmark(c, x, y, k=1.0, a=1.0, size=16, lw=7):
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for col, w in (("#0B0B0B", lw + 5), (WARN, lw)):
        c.drawLine(-size, -size, size, size, P(col, a, stroke=w))
        c.drawLine(-size, size, size, -size, P(col, a, stroke=w))
    c.restore()


def alert_tri(c, x, y, k=1.0, a=1.0):
    """A small red warning triangle with a bar and a dot."""
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    poly(c, [(0, -30), (30, 24), (-30, 24)], "#0B0B0B", a, stroke=12)
    poly(c, [(0, -30), (30, 24), (-30, 24)], WARN, a)
    c.drawLine(0, -8, 0, 6, P("#FFFFFF", a, stroke=6))
    c.drawCircle(0, 15, 3.4, P("#FFFFFF", a))
    c.restore()


def phone_icon(c, x, y, s=1.0, a=1.0, jit=0.0, t=0.0):
    """A cordless phone: a handset with an aerial and a screen; static on the screen when disturbed."""
    c.save()
    c.translate(x + jit * 7 * math.sin(t * 61), y + jit * 5 * math.cos(t * 47))
    c.scale(s, s)
    c.drawRRect(rr(26, -128, 12, 44, 6), P("#475A8E", a))
    c.drawRRect(rr(-48, -92, 96, 184, 20), P("#2A3358", a))
    c.drawRRect(rr(-48, -92, 96, 184, 20), P("#C7D2FE", 0.8 * a, stroke=4))
    c.drawRRect(rr(-38, -76, 76, 90, 8), P("#0F1B3D", a))
    if jit > 0.05:
        rng = random.Random(int(t * 14))
        for k in range(6):
            yy = -70 + k * 14
            c.drawLine(-34, yy, -34 + rng.uniform(20, 68), yy, P(rng.choice(["#F87171", "#FDE68A", "#93C5FD"]), 0.85 * a, stroke=5))
    else:
        c.drawRRect(rr(-30, -68, 60, 14, 5), P(BLUE, 0.85 * a))
        c.drawRRect(rr(-30, -46, 40, 10, 5), P("#93A4D6", 0.7 * a))
    for i in range(6):
        c.drawCircle(-22 + (i % 3) * 22, 36 + (i // 3) * 26, 7, P("#93A4D6", 0.9 * a))
    c.restore()


def wifi_icon(c, x, y, s=1.0, a=1.0, jit=0.0, t=0.0):
    """A router: a box with two aerials and Wi-Fi arcs above it; the arcs flicker when disturbed."""
    c.save()
    c.translate(x + jit * 6 * math.sin(t * 57), y + jit * 4 * math.cos(t * 43))
    c.scale(s, s)
    c.drawRRect(rr(-86, 34, 172, 54, 14), P("#2A3358", a))
    c.drawRRect(rr(-86, 34, 172, 54, 14), P("#C7D2FE", 0.8 * a, stroke=4))
    for i in range(3):
        c.drawCircle(-46 + i * 20, 62, 5, P(GREEN if jit < 0.05 else WARN, a))
    c.drawRRect(rr(-70, -26, 12, 64, 6), P("#475A8E", a))
    c.drawRRect(rr(58, -26, 12, 64, 6), P("#475A8E", a))
    flick = random.Random(int(t * 12)).random() if jit > 0.05 else 1.0
    for k in range(3):
        rr_ = 30 + k * 26
        arc = skia.Path()
        arc.addArc(R(-rr_, -34 - rr_, rr_ * 2, rr_ * 2), 225, 90)
        al = a * (1.0 if (jit < 0.05 or flick > 0.25 * (k + 1)) else 0.15)
        c.drawPath(arc, P(BLUE if jit < 0.05 else "#FCA5A5", 0.95 * al, stroke=9))
    c.drawCircle(0, -34, 7, P(BLUE if jit < 0.05 else "#FCA5A5", a))
    c.restore()


def laptop_icon(c, x, y, s=1.0, a=1.0, jit=0.0, t=0.0):
    """A laptop: a screen, a keyboard base and a touchpad; the cursor jumps about when disturbed."""
    c.save()
    c.translate(x + jit * 6 * math.sin(t * 53), y + jit * 4 * math.cos(t * 41))
    c.scale(s, s)
    c.drawRRect(rr(-96, -86, 192, 124, 12), P("#2A3358", a))
    c.drawRRect(rr(-86, -76, 172, 104, 6), P("#0F1B3D", a))
    poly(c, [(-124, 48), (124, 48), (104, 80), (-104, 80)], "#475A8E", a)
    c.drawRRect(rr(-30, 56, 60, 16, 5), P(WARN if jit > 0.05 else "#93A4D6", 0.95 * a))
    if jit > 0.05:
        rng = random.Random(int(t * 10))
        for _ in range(3):
            cx_, cy_ = rng.uniform(-70, 60), rng.uniform(-64, 6)
            poly(c, [(cx_, cy_), (cx_ + 14, cy_ + 22), (cx_ + 4, cy_ + 18), (cx_ - 2, cy_ + 28)], "#F8FAFC", 0.9 * a)
    else:
        c.drawRRect(rr(-66, -58, 90, 10, 5), P(BLUE, 0.8 * a))
        c.drawRRect(rr(-66, -38, 130, 8, 4), P("#93A4D6", 0.6 * a))
    c.restore()


def waves(c, cx, cy, r0, rmax, t, a=1.0, col="#7DD3FC", n=3):
    """Radio waves: rings that grow out of the ball and fade."""
    if a <= 0.02:
        return
    for k in range(n):
        u = (t * 0.45 + k / float(n)) % 1.0
        c.drawCircle(cx, cy, lerp(r0, rmax, u), P(col, 0.65 * a * (1 - u) ** 1.2, stroke=7))


def drop_icon(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(0, -46)
    p.cubicTo(30, -6, 40, 14, 40, 28)
    p.cubicTo(40, 52, 22, 62, 0, 62)
    p.cubicTo(-22, 62, -40, 52, -40, 28)
    p.cubicTo(-40, 14, -30, -6, 0, -46)
    c.drawPath(p, rad_paint(-10, 10, 70, ["#E0F7FF", "#38BDF8", "#0284C7"], [0.0, 0.5, 1.0], a))
    c.drawPath(p, P("#FFFFFF", 0.7 * a, stroke=3))
    c.restore()


def salt_icon(c, x, y, s=1.0, a=1.0):
    for dx, dy, an in ((-26, 8, 15), (4, -6, -20), (30, 14, 35)):
        c.save()
        c.translate(x + dx * s, y + dy * s)
        c.rotate(an)
        c.drawRRect(rr(-12 * s, -12 * s, 24 * s, 24 * s, 4), P("#F8FAFC", a))
        c.drawRRect(rr(-12 * s, -12 * s, 24 * s, 24 * s, 4), P("#94A3B8", 0.8 * a, stroke=2.5))
        c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class PlasmaBall(Mix, EpisodeV2):
    BUILD_NO = 155
    LOOK = 3
    FIRST_SET = "ball"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((540,), (540,))
    STAT_KEYS = ("s1",)
    STAT_W = 640
    TITLE = {"en": "PLASMA BALL", "ar_sa": "كرة بلازما"}
    EMPH = {"en": ["GLASS", "THREADS", "FINGER", "VOLTS", "GAS", "GLOWS", "RED", "ARGON", "XENON", "FLOWERS", "ELECTRICITY", "BODY",
                   "SALT", "RADIO", "WIFI", "AWAY", "FINE", "FOLLOW", "EASIER", "THIRTYFIVE", "THOUSAND", "CONGRATS", "YOURSELF",
                   "LAMP", "HAND"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["زجاج", "خيوط", "إصبعك", "فولتات", "غاز", "ينوّر", "أحمر", "أرغون", "الزينون",
                                                    "زهور", "الكهرباء", "جسمك", "مالحة", "راديو", "الواي", "عادي", "تابعنا", "أسهل",
                                                    "خمسة", "ألف", "مبروك", "بنفسك", "اللمبة", "عليك"]]}
    KEYS = {"ar_sa": {
        ("hook", "GLASS"): "زجاج", ("hook", "THREADS"): "خيوط", ("hook", "RUN"): "تركض",
        ("break1", "WHY"): "ليش", ("break1", "CHASE"): "يلحق", ("break1", "SEE"): "تشوفك",
        ("fix1", "TIP"): "طرف", ("fix1", "MIDDLE"): "بالنص", ("fix1", "SENDS"): "يرسل", ("fix1", "VOLTS"): "فولتات",
        ("fix1", "GAS"): "للغاز", ("fix1", "GLOWS"): "ينوّر",
        ("break2", "ONE"): "واحد", ("break2", "GLOWS"): "توهج", ("break2", "DULL"): "أحمر", ("break2", "BLOB"): "باهت",
        ("break2", "WHERE"): "وين", ("break2", "THREADS"): "الخيوط",
        ("fix2", "MIX"): "فيخلطون", ("fix2", "GASES"): "غازات", ("fix2", "ARGON"): "أرغون", ("fix2", "MAKES"): "يسوي",
        ("fix2", "THREADS"): "الخيوط", ("fix2", "XENON"): "الزينون", ("fix2", "FLOWERS"): "زهور", ("fix2", "TIPS"): "أطرافها",
        ("break3", "GLASS"): "الزجاج", ("break3", "BLOCKS"): "عازل", ("break3", "ELECTRICITY"): "كهرباء", ("break3", "INSIDE"): "جوا",
        ("break3", "FINGER"): "إصبعك", ("break3", "CHANGE"): "يغيّر",
        ("fix3", "HAND"): "يدك", ("fix3", "EASY"): "الأسهل", ("fix3", "BODY"): "جسمك", ("fix3", "SALT"): "مالحة",
        ("fix3", "WATER"): "موية", ("fix3", "CHARGE"): "الشحنة", ("fix3", "FLOW"): "تمشي",
        ("break4", "RADIO"): "راديو", ("break4", "TRANSMITTER"): "بث", ("break4", "DISTURB"): "وتشوّش",
        ("break4", "CORDLESS"): "وتشوّش", ("break4", "WIFI"): "الواي", ("break4", "LAPTOP"): "واللابتوب",
        ("fix4", "KEEP"): "فبعّد", ("fix4", "PHONES"): "جوالك", ("fix4", "LAPTOPS"): "ولابتوبك", ("fix4", "AWAY"): "عنها",
        ("fix4", "FINE"): "عادي",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SOAP"): "فقاعة",
        ("reveal", "CHASES"): "يلحق", ("reveal", "FINGER"): "إصبعك", ("reveal", "BODY"): "جسمك", ("reveal", "GIVES"): "يعطي",
        ("reveal", "ELECTRICITY"): "الكهرباء", ("reveal", "EASIER"): "أسهل", ("reveal", "OUT"): "تطلع",
        ("stat", "SWINGS"): "تروح", ("stat", "BACK"): "وترجع", ("stat", "THIRTYFIVE"): "خمسة", ("stat", "THOUSAND"): "ألف",
        ("stat", "SECOND"): "بالثانية",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "LAMP"): "اللمبة", ("tag", "ONLY"): "الوحيدة", ("tag", "HOLD"): "تحب", ("tag", "HAND"): "عليك"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: soap bubble"),
                   "stat": [("35,000", "SWINGS PER SECOND")],
                   "L": {"name": "PLASMA BALL", "touch": "TOUCH A GLASS BALL", "threadsc": "THREADS OF LIGHT",
                         "runc": "THEY RUN TO YOUR FINGER", "whyc": "WHY CHASE A FINGER?", "noeyes": "THE BALL CANNOT SEE YOU",
                         "eyel": "NO EYES", "tipc": "A METAL TIP IN THE MIDDLE", "voltsc": "THOUSANDS OF VOLTS",
                         "glowsc": "THE GAS GLOWS", "metal": "METAL TIP", "gaslab": "GAS", "onec": "ONE GAS ALONE",
                         "blobc": "A DULL RED BLOB", "wherec": "WHERE DO THE THREADS COME FROM?", "mixc": "MAKERS MIX GASES",
                         "argonc": "ARGON MAKES THE THREADS", "xenonc": "XENON ADDS FLOWERS", "argon": "ARGON: THREADS",
                         "xenon": "XENON: FLOWERS", "glassc": "GLASS BLOCKS ELECTRICITY", "stayc": "IT SHOULD STAY INSIDE",
                         "changec": "WHAT DOES YOUR FINGER CHANGE?", "wall": "GLASS WALL", "handc": "YOUR HAND: THE EASY WAY OUT",
                         "bodyc": "YOUR BODY IS MOSTLY SALT WATER", "flowc": "CHARGE FLOWS THROUGH YOU", "saltw": "SALT WATER",
                         "chargef": "CHARGE FLOWS", "radioc": "A TINY RADIO TRANSMITTER", "disturbc": "IT DISTURBS",
                         "phones": "CORDLESS PHONES", "wifi": "WI-FI", "laptop": "LAPTOP TOUCHPADS", "keepc": "KEEP THEM AWAY FROM IT",
                         "finec": "THEY WORK FINE", "rv1": "THE LIGHT CHASES YOUR FINGER", "rv2": "YOUR BODY: AN EASIER WAY OUT",
                         "lamp": "THE ONLY LAMP", "hold": "THAT WANTS TO HOLD YOUR HAND", "wave": "SWINGS BACK AND FORTH"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: فقاعة الصابون"),
                      "stat": [("35,000", "مرة بالثانية")],
                      "L": {"name": "كرة بلازما", "touch": "كرة من زجاج", "threadsc": "خيوط من الضوء", "runc": "تركض لإصبعك",
                            "whyc": "ليش يلحق إصبعك؟", "noeyes": "الكرة ما تشوفك", "eyel": "بدون عيون", "tipc": "طرف معدني بالنص",
                            "voltsc": "آلاف الفولتات", "glowsc": "الغاز ينوّر", "metal": "طرف معدني", "gaslab": "غاز",
                            "onec": "غاز واحد بس", "blobc": "توهج أحمر باهت", "wherec": "من وين تجي الخيوط؟",
                            "mixc": "يخلطون غازات", "argonc": "الأرغون يسوي الخيوط", "xenonc": "الزينون يسوي الزهور",
                            "argon": "أرغون: خيوط", "xenon": "زينون: زهور", "glassc": "الزجاج عازل", "stayc": "الكهرباء تبقى جوا",
                            "changec": "وش يغيّر إصبعك؟", "wall": "جدار الزجاج", "handc": "يدك هي الطريق الأسهل",
                            "bodyc": "جسمك أغلبه موية مالحة", "flowc": "الشحنة تمشي فيك", "saltw": "موية مالحة",
                            "chargef": "الشحنة تمشي", "radioc": "جهاز بث راديو صغير", "disturbc": "يشوّش", "phones": "الجوال",
                            "wifi": "الواي فاي", "laptop": "اللابتوب", "keepc": "بعّدها عن أجهزتك", "finec": "تشتغل عادي",
                            "rv1": "الضوء يلحق إصبعك", "rv2": "جسمك طريق أسهل", "lamp": "اللمبة الوحيدة",
                            "hold": "اللي تحب تسلّم عليك", "wave": "تروح وترجع"}}}
    CAMS = {"break1": ((540, 960, 1.03), (540, 955, 1.10))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "glass": ("hook", "GLASS", 0.15), "threads": ("hook", "THREADS", 0.4), "run": ("hook", "RUN", 0.7),
            "why": ("break1", "WHY", 0.15), "chase": ("break1", "CHASE", 0.4), "see": ("break1", "SEE", 0.85),
            "tip": ("fix1", "TIP", 0.2), "middle": ("fix1", "MIDDLE", 0.35), "sends": ("fix1", "SENDS", 0.5),
            "volts": ("fix1", "VOLTS", 0.65), "gas1": ("fix1", "GAS", 0.78), "glows": ("fix1", "GLOWS", 0.92),
            "one": ("break2", "ONE", 0.15), "glowsb": ("break2", "GLOWS", 0.3), "dull": ("break2", "DULL", 0.45),
            "blob": ("break2", "BLOB", 0.6), "where": ("break2", "WHERE", 0.75), "thr": ("break2", "THREADS", 0.9),
            "mix": ("fix2", "MIX", 0.1), "gases": ("fix2", "GASES", 0.2), "argon": ("fix2", "ARGON", 0.4),
            "makes": ("fix2", "MAKES", 0.5), "thr2": ("fix2", "THREADS", 0.6), "xenon": ("fix2", "XENON", 0.75),
            "flowers": ("fix2", "FLOWERS", 0.9), "tips": ("fix2", "TIPS", 0.98),
            "glass3": ("break3", "GLASS", 0.1), "blocks": ("break3", "BLOCKS", 0.25), "elec": ("break3", "ELECTRICITY", 0.4),
            "inside": ("break3", "INSIDE", 0.6), "fing3": ("break3", "FINGER", 0.85), "change": ("break3", "CHANGE", 0.95),
            "hand": ("fix3", "HAND", 0.1), "easy": ("fix3", "EASY", 0.3), "body3": ("fix3", "BODY", 0.5),
            "salt": ("fix3", "SALT", 0.65), "water": ("fix3", "WATER", 0.72), "charge": ("fix3", "CHARGE", 0.85),
            "flow": ("fix3", "FLOW", 0.95),
            "radio": ("break4", "RADIO", 0.2), "trans": ("break4", "TRANSMITTER", 0.35), "disturb": ("break4", "DISTURB", 0.5),
            "cordless": ("break4", "CORDLESS", 0.6), "wifi": ("break4", "WIFI", 0.75), "laptop": ("break4", "LAPTOP", 0.9),
            "keep": ("fix4", "KEEP", 0.1), "phones": ("fix4", "PHONES", 0.3), "laptops": ("fix4", "LAPTOPS", 0.5),
            "away": ("fix4", "AWAY", 0.65), "fine": ("fix4", "FINE", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "soap": ("cta", "SOAP", 0.85),
            "chases": ("reveal", "CHASES", 0.1), "fing5": ("reveal", "FINGER", 0.3), "body5": ("reveal", "BODY", 0.5),
            "gives": ("reveal", "GIVES", 0.6), "elec5": ("reveal", "ELECTRICITY", 0.7), "easier": ("reveal", "EASIER", 0.8),
            "out5": ("reveal", "OUT", 0.95),
            "swings": ("stat", "SWINGS", 0.15), "back": ("stat", "BACK", 0.3), "s1": ("stat", "THIRTYFIVE", 0.5),
            "thousand": ("stat", "THOUSAND", 0.75), "second": ("stat", "SECOND", 0.95),
            "cong2": ("closer", "CONGRATS", 0.16),
            "lamp": ("tag", "LAMP", 0.3), "only": ("tag", "ONLY", 0.5), "hold": ("tag", "HOLD", 0.75), "hand6": ("tag", "HAND", 0.95)})
        T["run"] = max(T["run"], s("hook") + 1.4)
        T["threads"] = min(T["threads"], T["run"] - 0.6)
        T["why"] = max(T["why"], s("break1") + 0.3)
        T["see"] = max(T["see"], T["why"] + 1.3)
        T["volts"] = max(T["volts"], T["tip"] + 0.9)
        T["gas1"] = max(T["gas1"], T["volts"] + 0.4)
        T["glows"] = max(T["glows"], T["gas1"] + 0.7)
        T["fix1end"] = min(T["glows"] + 1.1, s("break2") - 0.5)
        T["dull"] = max(T["dull"], T["glowsb"] + 0.4)
        T["blob"] = max(T["blob"], T["dull"] + 0.4)
        T["where"] = max(T["where"], T["blob"] + 0.8, s("break2") + 2.0)
        T["argon"] = max(T["argon"], T["mix"] + 0.8)
        T["thr2"] = max(T["thr2"], T["argon"] + 0.5)
        T["xenon"] = max(T["xenon"], T["thr2"] + 0.6)
        T["flowers"] = max(T["flowers"], T["xenon"] + 0.5)
        T["tips"] = max(T["tips"], T["flowers"] + 0.4)
        T["fix2end"] = min(T["tips"] + 1.1, s("break3") - 0.5)
        T["blocks"] = max(T["blocks"], T["glass3"] + 0.5)
        T["inside"] = max(T["inside"], T["blocks"] + 0.7)
        T["change"] = max(T["change"], T["inside"] + 1.3)
        T["fing3"] = min(T["fing3"], T["change"] - 0.4)
        T["easy"] = max(T["easy"], T["hand"] + 0.5)
        T["salt"] = max(T["salt"], T["easy"] + 1.0)
        T["flow"] = max(T["flow"], T["salt"] + 1.1)
        T["fix3end"] = min(T["flow"] + 1.1, s("break4") - 0.5)
        T["disturb"] = max(T["disturb"], T["radio"] + 0.9)
        T["cordless"] = max(T["cordless"], T["disturb"] + 0.5)
        T["wifi"] = max(T["wifi"], T["cordless"] + 0.7)
        T["laptop"] = max(T["laptop"], T["wifi"] + 0.7)
        T["away"] = max(T["away"], T["keep"] + 0.5)
        T["fine"] = max(T["fine"], T["away"] + 0.7)
        T["fix4end"] = min(T["fine"] + 0.8, e("fix4") - 0.2)
        T["body5"] = max(T["body5"], T["fing5"] + 0.8)
        T["easier"] = max(T["easier"], T["body5"] + 1.2)
        T["out5"] = max(T["out5"], T["easier"] + 0.5)
        T["s1"] = max(T["s1"], s("stat") + 0.5)
        T["hold"] = max(T["hold"], T["lamp"] + 1.0)
        T["hand6"] = max(T["hand6"], T["hold"] + 0.6)
        for lab, ph, d in (("break1", "ball", 1), ("fix1", "tip", -1), ("break2", "gas", 1), ("break3", "glass", -1),
                           ("break4", "radio", 1), ("cta", "ball", -1), ("reveal", "ball", 1), ("stat", "stat", -1),
                           ("closer", "ball", 1), ("tag", "hand", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["why"], T["fix1end"]), (T["where"], T["fix2end"]), (T["change"], T["fix3end"]), (T["disturb"], T["fix4end"])]
        self.shakes = [(T["why"] - 0.1, 0.3, 5), (T["volts"], 0.3, 5), (T["glows"], 0.3, 4), (T["where"] - 0.1, 0.3, 5),
                       (T["xenon"], 0.3, 4), (T["change"] - 0.1, 0.3, 5), (T["easy"], 0.3, 4), (T["disturb"] - 0.1, 0.3, 5),
                       (T["fine"], 0.3, 4), (T["s1"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    def fang(self, t, ph):
        """Where the finger touches the glass: the angle (degrees) seen from the ball's centre."""
        if ph in ("break1", "cta", "closer"):
            return 18 + 14 * math.sin((t - self.tl.s(ph)) * 1.1)
        return 18.0

    # ------------------------------------------------------------------ set: ball (hook, break1, cta, reveal, closer)
    def draw_ball(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "reveal", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        cx, cy, rad = 540, 800, 250
        k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
        if ph == "hook":
            fin = e_io(prog(t, s("hook") + 0.4, T["run"] - 0.05))
            gather = e_io(prog(t, T["run"], T["run"] + 0.7))
        else:
            fin, gather = 1.0, 1.0
        fa = self.fang(t, ph)
        add_glow(c, cx, cy, rad * 1.35, VIO, 0.20 * k)
        ball(c, cx, cy, rad * k, t, a=min(1.0, k * 1.5), n=9, gather=gather, fa=fa, glow=0.7 + 0.2 * gather)
        d = rad + 4 + (1 - fin) * 460
        tx_, ty_ = cx + d * math.cos(math.radians(fa)), cy + d * math.sin(math.radians(fa))
        flow = 0.0
        if ph == "reveal":
            flow = prog(t, T["body5"] - 0.2, T["body5"] + 0.5)
        elif ph in ("cta", "closer"):
            flow = 0.7
        finger(c, tx_, ty_, fa, 1.0, 1.0, flow, t, glow=gather * 0.9)
        if ph == "break1":
            self.q(c, t, T["why"], 200, 640, 150)
            ke = e_back(prog(t, T["see"] - 0.1, T["see"] + 0.35))
            if ke > 0.01:
                eye_icon(c, 175, 985, 0.85 * ke, clamp(ke * 2))
                xmark(c, 175, 985, e_back(prog(t, T["see"] + 0.2, T["see"] + 0.5)), size=64, lw=14)
        if ph == "closer":
            for dx, dy, ss, ph_ in ((-330, -230, 1.0, 0.0), (330, -250, 0.8, 1.7), (-300, 250, 0.7, 3.1)):
                star4(c, cx + dx, cy + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_ball(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("touch", s("hook") + 0.1, CYAN, 50), ("threadsc", T["threads"], VIO, 52), ("runc", T["run"], GOLD, 50)],
                     s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("whyc", s("break1") + 0.1, WARN, 46), ("noeyes", T["see"], WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["why"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["why"], 1.0)
            ax, ay = self.sc(tw, 175, 985)
            self.lab(ax, ay, ax + 60, ay + 150, "eyel", T["see"] + 0.2, s("fix1") - 0.3, accent=WARN, size=32)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, VIO, 44), ("rv2", T["body5"], GOLD, 44)], s("stat") - 0.1)
            self.badge("check", T["out5"] + 0.2, s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: tip (fix1)
    def draw_tip(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for("fix1", t))
        cx, cy, rad = 540, 800, 250
        k0 = e_back(prog(t, s("fix1") - 0.12, s("fix1") + 0.3))
        gl = e_out(prog(t, T["glows"] - 0.1, T["glows"] + 0.9))
        dots = prog(t, T["gas1"] - 0.2, T["gas1"] + 0.5)
        add_glow(c, cx, cy, rad * 1.3, REDG, 0.16 * gl)
        ball(c, cx, cy, rad * k0, t, a=min(1.0, k0 * 1.5), n=0, blob=0.6 * gl, es=1.7, dots=dots * (1 - 0.5 * gl))
        kb = prog(t, T["volts"] - 0.1, T["volts"] + 0.25) * (1 - 0.6 * prog(t, T["glows"] + 0.2, T["glows"] + 0.8))
        if kb > 0.02:
            sd = int(t * 14)
            for i in range(7):
                bolt(c, cx, cy, i * 360 / 7 + 11 * (sd % 5), 150 + 60 * ((sd + i) % 3), sd * 31 + i, kb)
        c.restore()
        self.foot(c)

    def ui_tip(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tipc", s("fix1") + 0.1, CYAN, 46), ("voltsc", T["volts"], GOLD, 52), ("glowsc", T["glows"], PINK, 52)],
                 s("break2") - 0.1)
        ax, ay = self.sc(tw, 540, 800)
        self.lab(ax, ay, ax - 260, ay - 300, "metal", T["tip"], T["volts"] - 0.1, accent=CYAN, size=32)
        gx, gy = self.sc(tw, 400, 880)
        self.lab(gx, gy, gx - 300, gy - 40, "gaslab", T["gas1"], T["glows"] - 0.1, accent=VIO, size=32)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: gas (break2, fix2)
    def draw_gas(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 740), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        cx, cy, rad = 540, 745, 240
        if ph == "break2":
            k0 = e_back(prog(t, s("break2") - 0.12, s("break2") + 0.3))
            blob = 0.55 + 0.45 * e_out(prog(t, T["dull"] - 0.2, T["blob"] + 0.4))
            add_glow(c, cx, cy, rad * 1.3, REDG, 0.16 * blob)
            ball(c, cx, cy, rad * k0, t, a=min(1.0, k0 * 1.5), n=0, blob=blob, es=1.0, dots=0.7)
            self.q(c, t, T["where"], 200, 640, 150)
        else:
            ma = prog(t, T["mix"] - 0.1, T["mix"] + 0.5)
            fade = e_io(prog(t, T["argon"] - 0.3, T["argon"] + 1.0))
            reach = e_out(prog(t, T["argon"], T["thr2"] + 1.0))
            fl = e_back(prog(t, T["xenon"], T["flowers"] + 0.7))
            add_glow(c, cx, cy, rad * 1.3, VIO, 0.2 * fade)
            ball(c, cx, cy, rad, t, n=9, reach=reach, blob=0.9 * (1 - fade), glow=0.75 * fade, flowers=fl,
                 dots=(0.7 + 0.3 * ma) * (1 - 0.7 * fade), two=t > T["mix"], seed=3)
            ka = e_back(prog(t, T["argon"] - 0.2, T["argon"] + 0.3))
            kx = e_back(prog(t, T["xenon"] - 0.2, T["xenon"] + 0.3))
            for cx_, k_, key in (((810, ka, "argon"), (270, kx, "xenon")) if self.rtl else ((270, ka, "argon"), (810, kx, "xenon"))):
                if k_ <= 0.01:
                    continue
                c.save()
                c.translate(cx_, 1135)
                c.scale(k_, k_)
                v2.glass(c, -220, -96, 440, 192, r=30)
                if key == "argon":
                    thread(c, -70, -26, 0, 140, 0, t, 1.0, 1.0, 0.8, VIO, amp=10)
                else:
                    flower(c, 0, -24, 30, 1.0, t * 30)
                self.say(c, key, 0, 70, 34, "#F8FAFC")
                c.restore()
        c.restore()
        self.foot(c)

    def ui_gas(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("onec", s("break2") + 0.1, CYAN, 50), ("blobc", T["dull"], WARN, 52), ("wherec", T["where"], WARN, 42)],
                     s("fix2") - 0.1)
            self.badge("alert", T["where"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["where"], 1.0)
        else:
            self.seq([("mixc", s("fix2") + 0.1, CYAN, 50), ("argonc", T["argon"], VIO, 46), ("xenonc", T["xenon"], PINK, 48)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: glass (break3, fix3)
    def draw_glass(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 740), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        cx, cy, rad, fa = 540, 770, 250, 10.0
        wall = e_io(prog(t, T["glass3"] - 0.2, T["glass3"] + 0.5)) if ph == "break3" else 1.0
        if ph == "break3":
            dist = lerp(480, 110, e_io(prog(t, T["fing3"] - 0.2, T["fing3"] + 0.7)))
            touch, gather, flow = 0.0, 0.0, 0.0
        else:
            touch = e_io(prog(t, T["hand"] - 0.1, T["hand"] + 0.5))
            dist = lerp(110, 0, touch)
            gather = e_io(prog(t, T["hand"] + 0.2, T["hand"] + 1.0))
            flow = prog(t, T["easy"], T["easy"] + 0.5)
        add_glow(c, cx, cy, rad * 1.3, VIO, 0.18)
        tips = []
        ball(c, cx, cy, rad, t, n=9, gather=gather, fa=fa, glow=0.7, wall=wall, tips_out=tips, seed=7)
        for i, (px, py) in enumerate(tips):
            kx = e_back(prog(t, T["blocks"] + 0.08 * i, T["blocks"] + 0.08 * i + 0.3)) * (1 - touch)
            xmark(c, px, py, kx, size=15, lw=6)
        d = rad + 4 + dist
        finger(c, cx + d * math.cos(math.radians(fa)), cy + d * math.sin(math.radians(fa)), fa, 1.0, 1.0, flow, t, glow=touch)
        if ph == "break3":
            self.q(c, t, T["change"], 200, 640, 150)
        else:
            ks = e_back(prog(t, T["salt"] - 0.2, T["salt"] + 0.3))
            kf = e_back(prog(t, T["flow"] - 0.2, T["flow"] + 0.3))
            for cx_, k_, key in (((810, ks, "saltw"), (270, kf, "chargef")) if self.rtl else ((270, ks, "saltw"), (810, kf, "chargef"))):
                if k_ <= 0.01:
                    continue
                c.save()
                c.translate(cx_, 1135)
                c.scale(k_, k_)
                v2.glass(c, -220, -96, 440, 192, r=30)
                if key == "saltw":
                    drop_icon(c, -46, -22, 0.78)
                    salt_icon(c, 52, -20, 1.0)
                else:
                    c.drawLine(-110, -26, 110, -26, P("#E9D5FF", 0.55, stroke=6))
                    flow_dots(c, -100, 100, -26, t, 1.0, 5)
                self.say(c, key, 0, 70, 34, "#F8FAFC")
                c.restore()
        c.restore()
        self.foot(c)

    def ui_glass(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("glassc", s("break3") + 0.1, CYAN, 48), ("stayc", T["inside"], WARN, 48), ("changec", T["change"], WARN, 42)],
                     s("fix3") - 0.1)
            ax, ay = self.sc(tw, 540 - 0.72 * 250, 770 - 0.72 * 250)
            self.lab(ax, ay, ax - 60, ay - 140, "wall", T["glass3"], T["change"] - 0.3, accent=BLUE, size=32)
            self.badge("alert", T["change"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["change"], 1.0)
        else:
            self.seq([("handc", s("fix3") + 0.1, GOOD, 46), ("bodyc", T["body3"], CYAN, 44), ("flowc", T["charge"], VIO, 48)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: radio (break4, fix4)
    def draw_radio(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        away = e_io(prog(t, T["away"] - 0.2, T["away"] + 0.9)) if ph == "fix4" else 0.0
        bx, by, br = 540, lerp(690, 640, away), lerp(150, 118, away)
        k0 = e_back(prog(t, s("break4") - 0.12, s("break4") + 0.3)) if ph == "break4" else 1.0
        dy = lerp(1060, 1085, away)
        wa = prog(t, T["radio"] - 0.2, T["radio"] + 0.4)
        waves(c, bx, by, br, lerp(640, 300, away), t, wa * (1 - 0.6 * away), VIO, 3)
        add_glow(c, bx, by, br * 1.4, VIO, 0.2)
        ball(c, bx, by, br * k0, t, a=min(1.0, k0 * 1.5), n=7, glow=0.8, seed=5)
        xs = (865, 540, 215) if self.rtl else (215, 540, 865)
        for i, (x_, td, ic, key) in enumerate(zip(xs, (T["cordless"], T["wifi"], T["laptop"]), (phone_icon, wifi_icon, laptop_icon),
                                                  ("phones", "wifi", "laptop"))):
            calm = e_io(prog(t, T["away"], T["away"] + 0.5)) if ph == "fix4" else 0.0
            hit = prog(t, td - 0.15, td + 0.1) * (1 - calm)
            ic(c, x_, dy, 1.0, 1.0, hit, t)
            alert_tri(c, x_, dy - 150, e_back(prog(t, td, td + 0.3)) * (1 - calm))
            self.say(c, key, x_, dy + 130, 34, "#F8FAFC", a=prog(t, td - 0.1, td + 0.3))
            if ph == "fix4":
                ok = e_back(prog(t, T["fine"] + 0.15 * i, T["fine"] + 0.15 * i + 0.35))
                if ok > 0.01:
                    c.save()
                    c.translate(x_, dy - 150)
                    c.scale(ok, ok)
                    c.drawCircle(0, 0, 30, P(GREEN))
                    c.drawCircle(0, 0, 30, P("#0B0B0B", 1.0, stroke=5))
                    ck = skia.Path()
                    ck.moveTo(-14, 2)
                    ck.lineTo(-4, 13)
                    ck.lineTo(16, -12)
                    c.drawPath(ck, P("#FFFFFF", 1.0, stroke=8))
                    c.restore()
        c.restore()
        self.foot(c)

    def ui_radio(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("radioc", s("break4") + 0.1, VIO, 48), ("disturbc", T["disturb"], WARN, 54)], s("fix4") - 0.1)
            self.badge("alert", T["laptop"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["laptop"] + 0.1, 1.0)
        else:
            self.seq([("keepc", s("fix4") + 0.1, GOOD, 48), ("finec", T["fine"], GOOD, 54)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k1 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        px, py, pw, ph_ = 90, 640, 900, 520
        ymid = py + ph_ / 2.0
        c.save()
        c.translate(540, ymid)
        c.scale(k1, k1)
        c.translate(-540, -ymid)
        v2.glass(c, px, py, pw, ph_, r=34)
        for i in range(1, 8):
            c.drawLine(px + i * pw / 8.0, py + 24, px + i * pw / 8.0, py + ph_ - 24, P("#FFFFFF", 0.07, stroke=2))
        c.drawLine(px + 24, ymid, px + pw - 24, ymid, P("#FFFFFF", 0.25, stroke=3))
        sw = e_io(prog(t, T["swings"] - 0.2, T["swings"] + 0.6))
        amp = 190 * sw
        ph0 = (t - s("stat")) * 9.0
        path = skia.Path()
        for i in range(91):
            u = i / 90.0
            x, y = px + 40 + u * (pw - 80), ymid - amp * math.sin(u * 5 * 2 * math.pi - ph0)
            path.moveTo(x, y) if i == 0 else path.lineTo(x, y)
        c.drawPath(path, P(VIO, 0.30, stroke=26, blur=12))
        c.drawPath(path, P(PINK, 0.75, stroke=10))
        c.drawPath(path, P("#FFFFFF", 0.95, stroke=4))
        dx, dy = px + 40 + 0.5 * (pw - 80), ymid - amp * math.sin(0.5 * 5 * 2 * math.pi - ph0)
        add_glow(c, dx, dy, 60, "#F5EEFF", 0.8 * sw)
        c.drawCircle(dx, dy, 13, P("#FFFFFF", sw))
        up = clamp((ymid - dy) / 190.0 * 0.5 + 0.5)
        text(c, "+", px + 52, py + 70, 54, GREEN, "Poppins-Black", a=(0.35 + 0.65 * up) * sw)
        text(c, "−", px + 52, py + ph_ - 28, 54, WARN, "Poppins-Black", a=(0.35 + 0.65 * (1 - up)) * sw)
        c.restore()
        self.say(c, "wave", 540, 1228, 40, "#C4B5FD", a=sw)
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: hand (tag)
    def draw_hand(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        cx, cy, rad = 460, 800, 230
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        near = e_io(prog(t, s("tag") + 0.2, T["hold"] + 0.3))
        add_glow(c, cx, cy, rad * 1.35, VIO, 0.2 * k)
        ball(c, cx, cy, rad * k, t, a=min(1.0, k * 1.5), n=9, gather=near, fa=0.0, glow=0.8)
        hand_open(c, cx + rad + 2 + (1 - near) * 260, cy, rad, 1.0, 1.0, flow=0.6 * near, t=t, glow=near)
        kh = e_back(prog(t, T["hand6"] - 0.1, T["hand6"] + 0.4))
        if kh > 0.01:
            heart(c, 760, 600 - 40 * prog(t, T["hand6"], T["hand6"] + 1.4), 1.2 * kh, clamp(kh))
        c.restore()
        self.foot(c)

    def ui_hand(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("lamp", s("tag") + 0.1, VIO, 52), ("hold", T["hold"], PINK, 46)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(1.6, 110.0), -24), (0.1, sfx.sparkle(0.8, 8, 3), -10), (T["run"], sfx.riser(0.8, 4), -12),
              (T["run"] + 0.6, sfx.pop(5), -5)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["why"], sfx.womp(), -10),
               (T["why"] + 0.3, sfx.alarm(3, 820.0), -12), (T["see"], sfx.pop(25), -6)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["tip"], sfx.click(31), -6), (T["volts"], sfx.buzz(0.4), -10),
               (T["volts"] + 0.02, sfx.snap(32), -6), (T["gas1"], sfx.hiss(0.9, 33), -16), (T["glows"], sfx.sparkle(0.8, 8, 34), -9),
               (T["glows"] + 0.05, sfx.pop(35), -5), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 36), -6), (T["dull"], sfx.hum(1.2, 80.0), -18),
               (T["where"], sfx.womp(), -10), (T["where"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 40), -6), (T["mix"], sfx.hiss(0.8, 41), -16), (T["argon"], sfx.pop(42), -5),
               (T["thr2"], sfx.sparkle(0.9, 10, 43), -10), (T["xenon"], sfx.pop(44), -5), (T["flowers"], sfx.sparkle(0.8, 8, 45), -9),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["glass3"], sfx.click(51), -6)]
        ev += [(T["blocks"] + 0.08 * i, sfx.tick(), -14) for i in range(5)]
        ev += [(T["change"], sfx.womp(), -10), (T["change"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["hand"], sfx.pop(55), -5), (T["easy"], sfx.riser(0.8, 56), -12),
               (T["salt"], sfx.pop(57), -5), (T["flow"], sfx.sparkle(0.9, 10, 58), -10), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["radio"], sfx.beep(1700.0, 0.09), -14),
               (T["disturb"], sfx.buzz(0.5), -10), (T["cordless"], sfx.pop(61), -8), (T["wifi"], sfx.pop(62), -8),
               (T["laptop"], sfx.pop(63), -8), (T["laptop"] + 0.1, sfx.womp(), -10), (T["laptop"] + 0.4, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["away"], sfx.whoosh(0.7, False, 65), -10),
               (T["fine"], sfx.ding(), -8), (T["fix4end"], sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["chases"], sfx.riser(0.7, 95), -12),
               (T["body5"], sfx.sparkle(0.8, 8, 96), -10), (T["out5"], sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["swings"], sfx.hum(1.6, 120.0), -16), (T["s1"], sfx.pop(198), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["lamp"], sfx.pop(105), -5), (T["hold"], sfx.riser(0.8, 106), -14),
               (T["hand6"], sfx.sparkle(0.8, 8, 107), -9), (T["hand6"] + 0.05, sfx.pop(108), -5)]
        return ev


NAME = "plasmaball"
EPISODE = PlasmaBall
