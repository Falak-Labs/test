"""Small shared helpers for builds 175 (fluorescent tube), 176 (shipping container) and 177 (power line): the teasers of the next build (a
shipping container, a lattice tower, a computer mouse), an eye, a flame, and the two easing / keyframe helpers every scene of the evening
needs.  Scenes use  from b6util import *  after v2_base / b4util / b5util."""
from v2_base import *  # noqa: F401,F403
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403


def e_soft(x):
    return 0.7 * x + 0.3 * x * x * (3 - 2 * x)


def kf(t, pts):
    """A value that moves through keys: pts = [(t0, v0), (t1, v1[, ease]), ...]; the later key's ease shapes the move into it."""
    if t <= pts[0][0]:
        return pts[0][1]
    for i in range(1, len(pts)):
        p0, p1 = pts[i - 1], pts[i]
        if t < p1[0]:
            ez = p1[2] if len(p1) > 2 else e_io
            return lerp(p0[1], p1[1], ez(prog(t, p0[0], p1[0])))
    return pts[-1][1]


def container_icon(c, x, y, s=1.0, a=1.0, col="#C2410C"):
    """A shipping container seen from the side (corrugated, with its corner fittings), (x, y) = the middle of its bottom edge, 360 wide and
    150 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-180, -150, 360, 150, 6), lin_paint(0, -150, 0, 0, [mix(col, "#FFFFFF", 0.16), col], None, a))
    for i in range(-8, 9):
        c.drawLine(i * 20, -138, i * 20, -12, P(mix(col, "#000000", 0.35), 0.6 * a, stroke=5))
        c.drawLine(i * 20 + 4, -138, i * 20 + 4, -12, P("#FFFFFF", 0.10 * a, stroke=2))
    c.drawRRect(rr(-180, -150, 360, 150, 6), P("#0B1220", 0.85 * a, stroke=4))
    for sx in (-1, 1):
        for yy in (-150, -26):
            c.drawRRect(rr(sx * 168 - 12, yy, 24, 26, 4), P("#475569", a))
            c.drawRRect(rr(sx * 168 - 12, yy, 24, 26, 4), P("#CBD5E1", 0.8 * a, stroke=2))
            c.drawRRect(rr(sx * 168 - 5, yy + 8, 10, 10, 3), P("#0B1220", a))
    c.restore()


def pylon_icon(c, x, y, s=1.0, a=1.0, col="#94A3B8"):
    """A steel lattice tower with two cross arms and sagging wires, (x, y) = the middle of its base; 120 wide at the foot, 430 tall and about
    820 wide with its wires at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    hw = lambda yy: 58.0 - 46.0 * min(1.0, -yy / 330.0)
    line_p = P(col, a, stroke=6)
    c.drawLine(-58, 0, -12, -330, line_p)
    c.drawLine(58, 0, 12, -330, line_p)
    c.drawLine(-12, -330, 0, -430, line_p)
    c.drawLine(12, -330, 0, -430, line_p)
    thin = P(col, 0.9 * a, stroke=4)
    for k in range(1, 7):
        y0, y1 = -(k - 1) * 55.0, -k * 55.0
        c.drawLine(-hw(y1), y1, hw(y1), y1, thin)
        c.drawLine(-hw(y0), y0, hw(y1), y1, thin)
        c.drawLine(hw(y0), y0, -hw(y1), y1, thin)
    for ay, arm in ((-300, 150), (-360, 118)):
        c.drawLine(-arm, ay, arm, ay, P(col, a, stroke=9))
        for sg in (-1, 1):
            c.drawLine(sg * arm, ay, sg * arm, ay + 26, P("#E2E8F0", a, stroke=7))
            x0, y0 = sg * arm, ay + 30
            pts = [(x0 + sg * 340 * u, y0 + 16 * u + 34 * 4 * u * (1 - u)) for u in [i / 16.0 for i in range(17)]]
            c.drawPath(path_of(pts), P("#0B1220", 0.55 * a, stroke=7))
            c.drawPath(path_of(pts), P("#CBD5E1", 0.9 * a, stroke=3.5))
    c.restore()


def mouse_icon(c, x, y, s=1.0, a=1.0, click=0.0, t=0.0):
    """A computer mouse seen from above with its cable, (x, y) = the middle of the body, 170 wide and 260 tall at s = 1; click 0..1 lights the
    left button."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    cab = skia.Path()
    cab.moveTo(0, -126)
    cab.cubicTo(0, -190, 80, -200, 66, -262)
    cab.cubicTo(54, -318, -70, -296, -56, -352)
    c.drawPath(cab, P("#0B1220", 0.6 * a, stroke=12))
    c.drawPath(cab, P("#94A3B8", a, stroke=7))
    body = rr(-85, -130, 170, 260, 78)
    c.drawRRect(body, lin_paint(-85, -130, 85, 130, ["#E2E8F0", "#94A3B8", "#64748B"], [0.0, 0.5, 1.0], a))
    if click > 0.01:
        c.save()
        c.clipRRect(body, doAntiAlias=True)
        c.drawRect(R(-85, -130, 85, 112), P("#7DD3FC", 0.55 * click * a))
        c.restore()
        add_glow(c, -42, -75, 90, "#7DD3FC", 0.35 * click * a)
    c.drawLine(0, -130, 0, -22, P("#0B1220", 0.8 * a, stroke=4))
    c.drawLine(-85, -22, 85, -22, P("#0B1220", 0.6 * a, stroke=4))
    c.drawRRect(rr(-9, -100, 18, 46, 9), P("#0F172A", a))
    c.drawRRect(rr(-9, -100, 18, 46, 9), P("#E2E8F0", 0.8 * a, stroke=2))
    c.drawRRect(body, P("#0F172A", 0.85 * a, stroke=5))
    c.restore()


def eye_icon(c, x, y, s=1.0, a=1.0):
    """An open eye, (x, y) = its middle, about 150 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-76, 0)
    p.quadTo(0, -86, 76, 0)
    p.quadTo(0, 86, -76, 0)
    p.close()
    c.drawPath(p, P("#F1F5F9", 0.95 * a))
    c.drawCircle(0, 0, 27, P("#38BDF8", a))
    c.drawCircle(0, 0, 13, P("#0B1020", a))
    c.drawCircle(-7, -8, 5, P("#FFFFFF", 0.9 * a))
    c.drawPath(p, P("#0B0B0B", 0.9 * a, stroke=6))
    c.restore()


def flame_icon(c, x, y, s=1.0, a=1.0, t=0.0):
    """A small flame, (x, y) = the middle of its base; about 90 wide and 130 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k, (col, w, h) in enumerate((("#DC2626", 44, 128), ("#FB923C", 32, 98), ("#FDE047", 19, 62))):
        hh = h * (1.0 + 0.09 * math.sin(t * (13 + 4 * k) + k))
        sway = 6 * math.sin(t * 9 + k)
        p = skia.Path()
        p.moveTo(-w, 0)
        p.cubicTo(-w, -hh * 0.45, -w * 0.25 + sway, -hh * 0.62, sway, -hh)
        p.cubicTo(w * 0.25 + sway, -hh * 0.62, w, -hh * 0.45, w, 0)
        p.close()
        c.drawPath(p, P(col, a))
    c.restore()
