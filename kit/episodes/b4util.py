"""Small shared helpers for the three builds of the evening of Dec 7 2026 (169 range hood, 170 UPS, 171 tuning fork): things that
move along a path, a sine line, one drop, a tile wall, a bubble bath.  Scenes use  from b4util import *  after v2_base."""
from v2_base import *  # noqa: F401,F403


def along(pts, u):
    """The point at fraction u (0..1) of the polyline pts."""
    segs = [math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(pts, pts[1:])]
    tot = sum(segs) or 1.0
    d = clamp(u) * tot
    for i, ((x0, y0), (x1, y1), sl) in enumerate(zip(pts, pts[1:], segs)):
        if d <= sl or i == len(segs) - 1:
            k = clamp(d / sl) if sl else 0.0
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        d -= sl
    return pts[-1]


def path_of(pts):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    return p


def stream(c, pts, t, n=8, speed=0.3, r0=20, r1=44, col="#9CA3AF", a=0.8, on=1.0, k0=0, fade=0.18, grow=True):
    """A line of smoke puffs moving along the polyline pts (each one grows and fades)."""
    if on <= 0.01:
        return
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        x, y = along(pts, ph)
        env = min(prog(ph, 0.0, fade), 1 - prog(ph, 1 - fade, 1.0))
        r = lerp(r0, r1, ph) if grow else r0
        puff(c, x, y, r, col, a * on * env, k=k0 + i, rot=i * 47)


def beads(c, pts, t, n=10, speed=0.4, r=8, col="#FBBF24", a=1.0, on=1.0, glow=0.5, fade=0.08):
    """Small bright dots (drops, charges) moving along the polyline pts."""
    if on <= 0.01:
        return
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        x, y = along(pts, ph)
        env = min(prog(ph, 0.0, fade), 1 - prog(ph, 1 - fade, 1.0)) * on * a
        if env <= 0.01:
            continue
        c.drawCircle(x, y, r, P(col, env))
        c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.35, P("#FFFFFF", 0.55 * env))
        if glow > 0:
            add_glow(c, x, y, r * 3.2, col, glow * env)


def ramp_int(t, t0, t1):
    """The integral of a 0 -> 1 linear ramp between t0 and t1 (for an angle that speeds up or slows down)."""
    if t <= t0:
        return 0.0
    if t < t1:
        return (t - t0) ** 2 / (2.0 * (t1 - t0))
    return (t1 - t0) / 2.0 + (t - t1)


def wave(c, x0, x1, y, amp, wl, ph=0.0, col="#7DD3FC", a=1.0, w=6, env=None, step=8):
    """A sine line from x0 to x1 (wavelength wl, phase ph in radians); env(u) = amplitude factor along the line."""
    if a <= 0.01 or x1 <= x0:
        return
    pth = skia.Path()
    x = x0
    first = True
    while x <= x1 + 0.01:
        u = (x - x0) / (x1 - x0)
        k = env(u) if env else 1.0
        yy = y + amp * k * math.sin((x - x0) / wl * 2 * math.pi + ph)
        if first:
            pth.moveTo(x, yy)
            first = False
        else:
            pth.lineTo(x, yy)
        x += step
    c.drawPath(pth, P(col, 0.28 * a, stroke=w + 8, blur=6))
    c.drawPath(pth, P(col, a, stroke=w))


def tile_wall(c, x, y, w, h, step=70, col="#FFFFFF", a=0.05):
    for xx in range(int(x), int(x + w) + 1, step):
        c.drawLine(xx, y, xx, y + h, P(col, a, stroke=2))
    for yy in range(int(y), int(y + h) + 1, step):
        c.drawLine(x, yy, x + w, yy, P(col, a, stroke=2))


def drop(c, x, y, r, col="#38BDF8", a=1.0):
    """One water drop (round at the bottom, a point at the top)."""
    if a <= 0.01 or r <= 0.5:
        return
    p = skia.Path()
    p.moveTo(x, y - r * 1.9)
    p.quadTo(x + r * 0.2, y - r * 0.9, x + r, y)
    p.arcTo(R(x - r, y - r, 2 * r, 2 * r), 0, 180, False)
    p.quadTo(x - r * 0.2, y - r * 0.9, x, y - r * 1.9)
    c.drawPath(p, P(col, a))
    c.drawCircle(x - r * 0.35, y + r * 0.05, r * 0.28, P("#FFFFFF", 0.55 * a))


def duck(c, x, y, s=1.0, a=1.0):
    """A little rubber duck, (x, y) = under the middle; about 130 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-62, -58, 124, 66), P("#FACC15", a))
    c.drawCircle(34, -78, 28, P("#FACC15", a))
    c.drawOval(R(-52, -46, 62, 38), P("#EAB308", a))
    poly(c, [(54, -80), (88, -72), (54, -62)], "#FB923C", a)
    c.drawCircle(42, -88, 5, P("#1F2937", a))
    c.restore()


def bubble_bath(c, x, y, w, t, a=1.0, n=14, seed=3):
    """A heap of soap bubbles along a line (x .. x + w, resting at y)."""
    rng = random.Random(seed)
    for i in range(n):
        bx = x + w * (i + rng.random() * 0.6) / n
        r = rng.uniform(20, 38)
        by = y - rng.uniform(0, 26) + 3 * math.sin(t * 1.6 + i)
        c.drawCircle(bx, by, r, P("#E0F2FE", 0.55 * a))
        c.drawCircle(bx, by, r, P("#FFFFFF", 0.8 * a, stroke=2.5))
        c.drawCircle(bx - r * 0.35, by - r * 0.35, r * 0.2, P("#FFFFFF", 0.8 * a))


def face(c, x, y, s=1.0, a=1.0, blink_t=0.0, mood="calm"):
    """Two eyes and a mouth on whatever is under them: mood calm | smile | worry | dizzy."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    lid = 0.12 if (blink_t and (blink_t * 0.37) % 1.0 > 0.94) else 1.0
    for ex in (-26, 26):
        c.drawOval(R(ex - 12, -16 - 14 * lid, 24, 28 * lid), P("#FFFFFF", a))
        c.drawCircle(ex + 2, -2, 6 * min(1.0, lid + 0.2), P("#111827", a))
    if mood == "smile":
        c.drawArc(R(-24, 6, 48, 34), 20, 140, False, P("#111827", a, stroke=5))
    elif mood == "worry":
        c.drawArc(R(-22, 24, 44, 28), 200, 140, False, P("#111827", a, stroke=5))
    elif mood == "dizzy":
        c.drawLine(-20, 30, 20, 30, P("#111827", a, stroke=5))
    else:
        c.drawLine(-14, 30, 14, 30, P("#111827", a, stroke=5))
    c.restore()


def cloud_blob(c, x, y, s, col="#9CA3AF", a=1.0, t=0.0):
    """A flat cartoon cloud made of circles, about 220 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    for dx, dy, r in ((-70, 6, 46), (-26, -22, 58), (30, -14, 52), (74, 10, 42), (0, 14, 56)):
        c.drawCircle(x + dx * s, y + dy * s + 3 * math.sin(t * 2 + dx), r * s, P(col, a))
    c.drawRRect(rr(x - 100 * s, y + 6 * s, 200 * s, 50 * s, 24 * s), P(col, a))


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=6, head=18):
    ang = math.atan2(y1 - y0, x1 - x0)
    c.drawLine(x0, y0, x1 - math.cos(ang) * head * 0.6, y1 - math.sin(ang) * head * 0.6, P(col, a, stroke=w))
    poly(c, [(x1, y1), (x1 - math.cos(ang - 0.45) * head, y1 - math.sin(ang - 0.45) * head),
             (x1 - math.cos(ang + 0.45) * head, y1 - math.sin(ang + 0.45) * head)], col, a)


def arrow_path(c, pts, k, col, a=1.0, w=6, head=18, dash=None, t=0.0):
    """A polyline arrow drawn on up to the fraction k (0..1) of its length; dash=(on, off) makes it a moving dash."""
    if k <= 0.01 or a <= 0.01:
        return
    n = max(8, int(40 * k))
    sub = [along(pts, k * i / n) for i in range(n + 1)]
    p = P(col, a, stroke=w)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), -t * 60))
    c.drawPath(path_of(sub), p)
    if k > 0.97:
        x1, y1 = sub[-1]
        x0, y0 = sub[-3]
        ang = math.atan2(y1 - y0, x1 - x0)
        poly(c, [(x1 + math.cos(ang) * head * 0.6, y1 + math.sin(ang) * head * 0.6),
                 (x1 - math.cos(ang - 0.6) * head * 0.7, y1 - math.sin(ang - 0.6) * head * 0.7),
                 (x1 - math.cos(ang + 0.6) * head * 0.7, y1 - math.sin(ang + 0.6) * head * 0.7)], col, a)


def fork_icon(c, x, y, s=1.0, a=1.0, ang=0.0, swing=0.0, glow=0.0):
    """A tuning fork, (x, y) = the bottom of the stem; the stem is 120 tall and the prongs 300 tall at s = 1.
    ang = turns it (radians); swing = how far the prongs bend (pixels at the tips, they move in opposite ways)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(math.degrees(ang))
    c.scale(s, s)
    steel = lin_paint(-40, 0, 40, 0, ["#7C8AA0", "#E2E8F0", "#64748B"], [0.0, 0.45, 1.0], a)
    c.drawRRect(rr(-11, -130, 22, 130, 10), steel)                         # the stem
    for sx in (-1, 1):
        pr = skia.Path()
        x0, x1 = sx * 18, sx * 52 + sx * swing
        pr.moveTo(sx * 11, -128)
        pr.cubicTo(sx * 11, -170, sx * 40, -170, sx * 44, -190)
        pr.lineTo(x1 + sx * 9, -420)
        pr.lineTo(x1 - sx * 9, -420)
        pr.lineTo(sx * 28, -196)
        pr.cubicTo(sx * 16, -170, sx * 4, -146, 0, -128)
        pr.close()
        c.drawPath(pr, steel)
        c.drawPath(pr, P("#0F172A", 0.5 * a, stroke=2))
    if glow > 0.01:
        add_glow(c, 0, -300, 190, "#7DD3FC", 0.4 * glow * a)
    c.restore()


def curve(c, x0, x1, y, fn, col="#7DD3FC", a=1.0, w=6, step=6):
    """A line y + fn(x) from x0 to x1 (fn gives the offset in pixels at x)."""
    if a <= 0.01 or x1 <= x0:
        return
    pth = skia.Path()
    x = x0
    first = True
    while x <= x1 + 0.01:
        yy = y + fn(x)
        if first:
            pth.moveTo(x, yy)
            first = False
        else:
            pth.lineTo(x, yy)
        x += step
    c.drawPath(pth, P(col, 0.28 * a, stroke=w + 8, blur=6))
    c.drawPath(pth, P(col, a, stroke=w))


def rings(c, x, y, t, t0, r0=30, r1=360, col="#7DD3FC", a=0.8, period=1.2, n=4, w=5, on=1.0, sx=1.0, sy=1.0):
    """Sound rings spreading from (x, y) from t0 on, one every period / n seconds (sx, sy squash them into ovals)."""
    if on <= 0.01 or t < t0:
        return
    for i in range(n):
        age = (t - t0) - i * period / n
        if age < 0:
            continue
        u = (age % period) / period
        r = lerp(r0, r1, e_out(u))
        c.save()
        c.translate(x, y)
        c.scale(sx, sy)
        c.drawCircle(0, 0, r, P(col, a * on * (1 - u), stroke=w))
        c.restore()


def hand(c, x, y, s=1.0, a=1.0):
    """A fist from the side gripping something that goes through it (draw the thing first); (x, y) = its middle; 100 x 90 at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-50, -42, 100, 84, 26), P("#E8B48A", a))
    for dy in (-14, 6, 26):
        c.drawLine(-44, dy, 44, dy, P("#C98E5F", 0.9 * a, stroke=4))
    c.drawRRect(rr(-52, -58, 64, 28, 14), P("#F0C29C", a))
    c.drawRRect(rr(-50, -42, 100, 84, 26), P("#9A6B45", 0.5 * a, stroke=3))
    c.restore()


def note_sym(c, x, y, s=1.0, a=1.0, col="#FFFFFF", stem=True):
    """A music note (a filled head, a stem and a flag); (x, y) = the middle of the head."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(-18)
    c.drawOval(R(-17 * s, -12 * s, 34 * s, 24 * s), P(col, a))
    c.restore()
    if stem:
        c.drawLine(x + 14 * s, y - 4 * s, x + 14 * s, y - 70 * s, P(col, a, stroke=5 * s))
        pth = skia.Path()
        pth.moveTo(x + 14 * s, y - 70 * s)
        pth.cubicTo(x + 40 * s, y - 62 * s, x + 44 * s, y - 40 * s, x + 30 * s, y - 28 * s)
        c.drawPath(pth, P(col, a, stroke=5 * s))
