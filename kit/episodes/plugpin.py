"""Episode 137 - why the earth pin of a three-pin plug is the longest (it carries no electricity: its job is to open the two
shutters behind the power holes, and to link a metal case to the ground when a live wire touches it, so the extra current flows
away and a fuse melts; a fuse must match its wire - after World War Two one big fuse guarded a whole house, too big for a lamp
cord, so every plug got its own fuse, small for a lamp and bigger for a kettle; a plug can slip half out, so since 1984 the power
pins wear plastic sleeves and only the tips are bare; the plug began in Britain in 1947 and is used from Ireland to Saudi
Arabia).  v2 look, look-3 finish.  A made-up plug, no brand marks, no faces, no hands, nothing but the plug in a socket.

Sets: plug (hook, break1: the long pin carries no power), shutter (fix1: the long pin opens the shutters), toaster (break2: a
live wire touches the case; fix2: the long pin links the case to the ground, a fuse melts), fuses (break3: one big fuse and a
thin lamp cord; fix3: a small fuse for a lamp, a bigger one for a kettle), slip (break4: a plug half out; fix4, cta: sleeves),
done (reveal, closer: the plug goes in, then the plug itself), map (stat: 1947, Ireland to Saudi Arabia), floor (tag: the foot).
"""
from v2_base import *  # noqa: F401,F403

GOLD = "#FDE047"
CYAN = "#38BDF8"
ORG = "#FB923C"
RED = "#F43F5E"
GRN = "#34D399"
BRASS = ("#FFF1B8", "#E0B253", "#8C6A22")
PLASTIC = ("#E2E9F5", "#8EA2C8")          # not pure white: the finishing pass blooms white into a blob
SLEEVE = "#2F6BEB"
PIN_E, PIN_L = 330, 250           # how far the long (earth) pin and the two short pins stick out of the plug body
XF = 420                          # the face of the cut-open socket
SY = 860                          # the middle line of plug and socket in the side views


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def path_of(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def circle_path(x, y, r):
    p = skia.Path()
    p.addCircle(x, y, r)
    return p


def along(pts, u):
    """The point at the fraction u (0..1) of the way along a polyline."""
    segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    d = clamp(u) * sum(segs)
    for (a, b), sg in zip(zip(pts, pts[1:]), segs):
        if d <= sg:
            k = d / sg if sg else 0.0
            return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        d -= sg
    return pts[-1]


def prefix(pts, u):
    """The first part (0..1) of a polyline, as a shorter polyline."""
    segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    d = clamp(u) * sum(segs)
    out = [pts[0]]
    for (a, b), sg in zip(zip(pts, pts[1:]), segs):
        if d >= sg:
            out.append(b)
            d -= sg
        else:
            k = d / sg if sg else 0.0
            out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            break
    return out


def flow(c, pts, t, col, n=7, speed=0.45, a=1.0, r=8):
    """Glowing dots running along a polyline: current."""
    if a <= 0:
        return
    for k in range(n):
        x, y = along(pts, (t * speed + k / n) % 1.0)
        add_glow(c, x, y, r * 3.4, col, 0.7 * a)
        c.drawCircle(x, y, r, P("#FFFFFF", 0.95 * a))
        c.drawCircle(x, y, r * 0.7, P(col, a))


def wire(c, pts, col, a=1.0, w=12.0):
    c.drawPath(path_of(pts, close=False), P("#000000", 0.35 * a, stroke=w + 6, blur=4))
    c.drawPath(path_of(pts, close=False), P(col, a, stroke=w))


def bolt(c, x, y, s, col, a=1.0):
    pts = [(0.15, -1.0), (-0.55, 0.12), (-0.08, 0.12), (-0.30, 1.0), (0.55, -0.22), (0.06, -0.22), (0.42, -1.0)]
    c.drawPath(path_of([(x + px * s, y + py * s) for px, py in pts]), P(col, a))


def pin_rect(c, x, y, w, h, a=1.0, hot=0.0):
    if a <= 0:
        return
    if hot > 0:
        add_glow(c, x + w / 2, y + h / 2, w * 0.6, GOLD, 0.55 * hot * a)
    c.drawRRect(rr(x, y, w, h, 10), lin_paint(0, y, 0, y + h, list(BRASS), a=a))
    c.drawRRect(rr(x, y, w, h, 10), P("#FFFFFF", 0.5 * a, stroke=2.5))
    c.drawLine(x + 10, y + h * 0.3, x + w - 14, y + h * 0.3, P("#FFFFFF", 0.45 * a, stroke=4))


def sleeve_rect(c, x, y, w, h, a=1.0):
    c.drawRRect(rr(x, y, w, h, 8), P(SLEEVE, a))
    c.drawRRect(rr(x, y, w, h, 8), P("#93C5FD", 0.75 * a, stroke=3))
    c.drawLine(x + 8, y + 9, x + w - 6, y + 9, P("#FFFFFF", 0.35 * a, stroke=3))


def plug_side(c, x, y, a=1.0, sleeves=0.0, hot=0.0, power=0.0, t=0.0, bare=0.0):
    """A made-up three-pin plug seen from the side, pins pointing left.  (x, y) = the middle of its front face.
    sleeves 0..1: the plastic sleeves grow over the base of the two short pins.  power: orange current in the short pins.
    hot: a glow on the long pin.  bare: a red warning glow on the metal that shows."""
    if a <= 0:
        return
    bw, bh = 240, 330
    c.drawRRect(rr(x, y - bh / 2 + 16, bw, bh, 46), P("#000000", 0.35 * a, blur=18))
    c.drawRRect(rr(x + bw / 2 - 28, y + bh / 2 - 24, 56, 130, 16), P("#0F172A", a))
    c.drawRRect(rr(x, y - bh / 2, bw, bh, 46), lin_paint(0, y - bh / 2, 0, y + bh / 2, list(PLASTIC), a=a))
    c.drawRRect(rr(x, y - bh / 2, bw, bh, 46), P("#FFFFFF", 0.8 * a, stroke=4))
    c.drawRRect(rr(x + 18, y - bh / 2 + 22, 10, bh - 44, 5), P("#FFFFFF", 0.45 * a, blur=4))
    c.drawLine(x + 40, y - bh / 2 + 20, x + 40, y + bh / 2 - 20, P("#5B6B90", 0.55 * a, stroke=3))          # the seam of the front plate
    for k in range(4):                                                                                       # grip ridges
        c.drawLine(x + 120 + k * 24, y - bh / 2 + 56, x + 120 + k * 24, y + bh / 2 - 56, P("#5B6B90", 0.4 * a, stroke=5))
    ey, ly = y - 100, y + 80
    sl = 0.62 * PIN_L * sleeves
    if bare > 0:
        add_glow(c, x - 120, ly, 190, RED, 0.5 * bare * a)                 # only the power pins are live
    pin_rect(c, x - PIN_E, ey - 19, PIN_E + 12, 38, a, hot)
    pin_rect(c, x - PIN_L + 14, ly - 7, PIN_L, 38, 0.55 * a)                    # the second short pin, behind the first
    if sl > 4:
        sleeve_rect(c, x - sl + 14, ly - 12, sl + 2, 48, 0.55 * a)
    pin_rect(c, x - PIN_L, ly - 19, PIN_L + 12, 38, a)
    if power > 0:                                                              # the current runs under the sleeves
        for k in range(6):
            u = (t * 0.8 + k / 6.0) % 1.0
            px = x - PIN_L * u
            add_glow(c, px, ly, 26, ORG, 0.9 * power * a)
            c.drawCircle(px, ly, 7, P("#FFE4B5", power * a))
    if sl > 4:
        sleeve_rect(c, x - sl, ly - 24, sl + 4, 48, a)


def socket_cut(c, xf, y, a=1.0, shut=0.0, glow=0.0, t=0.0):
    """A wall socket cut open from the side: its face is at x = xf, the body runs to the left.  The top channel is the earth
    hole with a wedge at its end, the bottom one is the power hole behind its shutter.  shut: 0 closed .. 1 open."""
    if a <= 0:
        return
    bw, bh = 360, 400
    x0 = xf - bw
    ey, ly = y - 100, y + 80
    c.drawRRect(rr(x0, y - bh / 2 + 14, bw, bh, 30), P("#000000", 0.35 * a, blur=18))
    c.drawRRect(rr(x0, y - bh / 2, bw, bh, 30), lin_paint(0, y - bh / 2, 0, y + bh / 2, ["#5B6B90", "#232E4F"], a=a))
    c.drawRRect(rr(x0, y - bh / 2, bw, bh, 30), P("#FFFFFF", 0.6 * a, stroke=4))
    for cy_, xe in ((ey, x0 + 60), (ly, x0 + 100)):
        c.drawRect(R(xe, cy_ - 29, xf - xe, 58), P("#05070F", a))
        c.drawRRect(rr(xe, cy_ - 22, 36, 44, 6), lin_paint(0, cy_ - 22, 0, cy_ + 22, [BRASS[1], BRASS[2]], a=a))
    if glow > 0:
        add_glow(c, x0 + 130, ly, 110, ORG, 0.55 * glow * a * (0.7 + 0.3 * math.sin(t * 6)))
        bolt(c, x0 + 190, ly - 62, 26, ORG, glow * a)
    wx = xf - 80 - 40 * shut
    c.drawPath(path_of([(wx - 6, ey - 25), (wx + 40, ey), (wx - 6, ey + 25)]), P(ORG, a))
    c.drawPath(path_of([(wx - 6, ey - 25), (wx + 40, ey), (wx - 6, ey + 25)]), P("#FFFFFF", 0.7 * a, stroke=3))
    sx, sy = xf - 34, ly + 70 * shut
    c.drawRect(R(xf - 60, ly + 29, 52, 90), P("#02040A", 0.85 * a))                # the pocket the shutter slides into
    c.drawLine(wx + 14, ey + 18, sx, sy - 26, P("#94A3B8", a, stroke=7))
    c.save()
    c.clipRect(R(xf - 60, ly - 29, 60, 160))
    c.drawRRect(rr(sx - 9, sy - 29, 18, 58, 5), P("#F97316", a))
    c.drawRRect(rr(sx - 9, sy - 29, 18, 58, 5), P("#FFFFFF", 0.7 * a, stroke=2.5))
    c.restore()


def toaster(c, x, y, a=1.0, hot=0.0, ok=0.0):
    w, h = 380, 230
    for dx in (-w / 2 + 40, w / 2 - 110):
        c.drawRRect(rr(x + dx, y + h / 2 - 6, 70, 28, 10), P("#0F172A", a))
    c.drawRRect(rr(x - w / 2, y - h / 2 + 16, w, h, 62), P("#000000", 0.35 * a, blur=16))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 62), lin_paint(0, y - h / 2, 0, y + h / 2, ["#F1F5F9", "#94A3B8", "#475569"], a=a))
    c.drawRRect(rr(x - w / 2 + 26, y - h / 2 - 6, w - 52, 56, 28), lin_paint(0, y - h / 2, 0, y - h / 2 + 50, ["#E2E8F0", "#94A3B8"], a=a))
    for dx in (-120, 24):
        c.drawRRect(rr(x + dx, y - h / 2 + 8, 100, 24, 12), P("#0B1020", a))
    c.drawRRect(rr(x + w / 2 - 78, y - 14, 36, 86, 10), P("#1E293B", a))
    c.drawRRect(rr(x + w / 2 - 86, y + 26, 52, 24, 8), P(ORG, a))
    c.drawRRect(rr(x - w / 2 + 22, y - 40, 16, 120, 8), P("#FFFFFF", 0.45 * a, blur=4))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 62), P("#FFFFFF", 0.7 * a, stroke=4))
    if hot > 0:
        add_glow(c, x, y, 250, RED, 0.45 * hot * a)
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 62), P(RED, 0.9 * hot * a, stroke=8))
    if ok > 0:
        c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 62), P(GRN, 0.9 * ok * a, stroke=8))


def crackle(c, x, y, w, h, t, a=1.0, col="#FFE4B5"):
    """Jagged little arcs of electricity round a rounded box."""
    rng = random.Random(int(t * 14))
    for _ in range(7):
        ang = rng.uniform(0, 2 * math.pi)
        r0 = 0.5 * (w if abs(math.cos(ang)) > 0.5 else h)
        px, py = x + math.cos(ang) * w / 2, y + math.sin(ang) * h / 2
        pts = [(px, py)]
        for k in range(1, 5):
            pts.append((px + math.cos(ang) * 22 * k + rng.uniform(-14, 14), py + math.sin(ang) * 22 * k + rng.uniform(-14, 14)))
        c.drawPath(path_of(pts, close=False), P("#FFFFFF", 0.9 * a, stroke=7, blur=2))
        c.drawPath(path_of(pts, close=False), P(col, a, stroke=3.5))


def fuse(c, x, y, w, h, a=1.0, blown=0.0, t=0.0, hot=0.0):
    """A glass fuse: two brass caps and a thin wire inside.  blown: the wire has melted and the glass is sooty."""
    if a <= 0:
        return
    x0 = x - w / 2
    cap = h * 0.7
    c.drawRRect(rr(x0, y - h / 2, w, h, h * 0.32), P("#000000", 0.3 * a, blur=10))
    c.drawRRect(rr(x0 + cap * 0.6, y - h / 2, w - cap * 1.2, h, h * 0.2), lin_paint(0, y - h / 2, 0, y + h / 2, ["#E0F2FE", "#7DD3FC"], a=0.55 * a))
    if blown > 0:
        c.drawRect(R(x0 + cap, y - h / 2 + 3, w - 2 * cap, h - 6), P("#0B0A10", 0.55 * blown * a))
    mid = x
    if blown < 0.5:
        zz = [(x0 + cap, y)] + [(lerp(x0 + cap, x0 + w - cap, (k + 0.5) / 6.0), y + (6 if k % 2 else -6)) for k in range(6)] + [(x0 + w - cap, y)]
        c.drawPath(path_of(zz, close=False), P("#FDE68A", a, stroke=3))
    else:
        c.drawLine(x0 + cap, y, mid - w * 0.12, y, P("#FDE68A", a, stroke=3))
        c.drawLine(mid + w * 0.12, y, x0 + w - cap, y, P("#FDE68A", a, stroke=3))
    for sx in (x0, x0 + w - cap):
        c.drawRRect(rr(sx, y - h / 2 - 3, cap, h + 6, h * 0.2), lin_paint(0, y - h / 2, 0, y + h / 2, list(BRASS), a=a))
        c.drawRRect(rr(sx, y - h / 2 - 3, cap, h + 6, h * 0.2), P("#FFFFFF", 0.5 * a, stroke=2.5))
    c.drawRRect(rr(x0, y - h / 2 - 3, w, h + 6, h * 0.3), P("#FFFFFF", 0.7 * a, stroke=3))
    if hot > 0:
        add_glow(c, x, y, w * 0.8, ORG, 0.6 * hot * a * (0.7 + 0.3 * math.sin(t * 20)))


def ground_symbol(c, x, y, a=1.0, col="#E2E8F0"):
    c.drawLine(x, y - 70, x, y, P(col, a, stroke=9))
    for k, hw in enumerate((64, 44, 24)):
        c.drawLine(x - hw, y + k * 24, x + hw, y + k * 24, P(col, a, stroke=9))


def lamp(c, x, y, s=1.0, on=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if on > 0:
        add_glow(c, 0, -120, 200, GOLD, 0.5 * on * a)
    c.drawRRect(rr(-60, 0, 120, 22, 10), P("#64748B", a))
    c.drawLine(0, 0, 0, -110, P("#94A3B8", a, stroke=12))
    c.drawPath(path_of([(-70, -80), (70, -80), (46, -170), (-46, -170)]), P("#FDE68A" if on > 0.5 else "#E2E8F0", a))
    c.drawPath(path_of([(-70, -80), (70, -80), (46, -170), (-46, -170)]), P("#FFFFFF", 0.8 * a, stroke=4))
    c.restore()


def kettle(c, x, y, s=1.0, a=1.0):
    """A plain electric kettle on its power base (no brand, no face)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-96, -4, 192, 28, 12), P("#1E293B", a))
    c.drawRRect(rr(-96, -4, 192, 28, 12), P("#FFFFFF", 0.4 * a, stroke=3))
    body = path_of([(-86, 0), (86, 0), (68, -170), (-68, -170)])
    c.drawPath(body, P("#000000", 0.35 * a, blur=12))
    c.drawPath(body, lin_paint(-86, 0, 86, 0, ["#7C8CA5", "#F1F5F9", "#64748B"], a=a))
    c.drawPath(body, P("#FFFFFF", 0.8 * a, stroke=4))
    c.drawRRect(rr(-14, -150, 28, 112, 12), P("#7DD3FC", 0.55 * a))                 # the water window
    c.drawRRect(rr(-54, -182, 108, 24, 12), P("#334155", a))                         # the lid
    c.drawCircle(0, -196, 13, P("#0F172A", a))
    c.drawPath(path_of([(60, -166), (116, -176), (122, -162), (72, -126)]), P("#CBD5E1", a))    # a short spout
    c.drawArc(R(-156, -168, 104, 140), 90, 180, False, P("#1E293B", a, stroke=16))             # the handle
    c.restore()


def house(c, x, base, w, h, a=1.0):
    wall = h * 0.76
    c.drawRect(R(x, base - wall + 12, w, wall), P("#000000", 0.35 * a, blur=14))
    c.drawRect(R(x, base - wall, w, wall), P("#3F5AA8", 0.95 * a))
    c.drawPath(path_of([(x - 14, base - wall), (x + w + 14, base - wall), (x + w / 2, base - h)]), P("#7C5BC4", 0.97 * a))
    c.drawPath(path_of([(x - 14, base - wall), (x + w + 14, base - wall), (x + w / 2, base - h)]), P("#D8CCFF", 0.9 * a, stroke=4))
    c.drawRect(R(x, base - wall, w, wall), P("#C7D6FF", 0.9 * a, stroke=4))
    for fl in range(2):
        for k in range(2):
            c.drawRect(R(x + 30 + k * (w - 60) / 2.0, base - wall + 26 + fl * wall * 0.48, (w - 60) / 2.0 - 20, 44), P("#FDE68A", 0.85 * a))
    c.drawRect(R(x + w / 2 - 20, base - 60, 40, 60), P("#0B1230", 0.9 * a))


def plug_front(c, cx, cy, s=1.0, a=1.0, pk=(1.0, 1.0, 1.0), hot=0.0, t=0.0):
    """The plug seen from the front: three brass pins (one on top, two below) in a plastic body.  pk: each pin's pop-in 0..1.
    hot: a glow on the long (top) pin."""
    if a <= 0:
        return
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawRRect(rr(-160, -150, 320, 340, 56), P("#000000", 0.4 * a, blur=22))
    c.drawRRect(rr(-160, -170, 320, 340, 56), lin_paint(0, -170, 0, 170, list(PLASTIC), a=a))
    c.drawRRect(rr(-160, -170, 320, 340, 56), P("#FFFFFF", 0.85 * a, stroke=5))
    c.drawRRect(rr(-130, -140, 16, 280, 8), P("#FFFFFF", 0.5 * a, blur=5))
    for i, (px, py, pw, ph_, col) in enumerate(((-28, -130, 56, 96, BRASS), (-112, 24, 54, 100, BRASS), (58, 24, 54, 100, BRASS))):
        kk = pk[i]
        if kk <= 0:
            continue
        c.save()
        c.translate(px + pw / 2, py + ph_ / 2)
        c.scale(kk, kk)
        c.translate(-(px + pw / 2), -(py + ph_ / 2))
        if i == 0 and hot > 0:
            add_glow(c, px + pw / 2, py + ph_ / 2, 110, GOLD, 0.7 * hot * (0.75 + 0.25 * math.sin(t * 6)))
        c.drawRRect(rr(px - 8, py - 8, pw + 16, ph_ + 16, 14), P("#0F172A", 0.5 * a))
        c.drawRRect(rr(px, py, pw, ph_, 10), lin_paint(px, 0, px + pw, 0, list(col), a=a))
        c.drawRRect(rr(px, py, pw, ph_, 10), P("#FFFFFF", 0.55 * a, stroke=3))
        c.restore()
    c.restore()


def xray(c, lx, ly, r, t, spark, a=1.0):
    """A round window into the toaster: a loose live wire (orange) has come off and touches the metal case."""
    if a <= 0:
        return
    c.drawCircle(lx, ly, r + 6, P("#000000", 0.35 * a, blur=16))
    c.save()
    c.clipPath(circle_path(lx, ly, r), doAntiAlias=True)
    c.drawRect(R(lx - r, ly - r, 2 * r, 2 * r), P("#0B1020", a))
    c.drawRect(R(lx - r, ly - r, r * 0.55, 2 * r), lin_paint(lx - r, 0, lx - r * 0.45, 0, ["#E2E8F0", "#64748B"], a=a))
    wp = [(lx + r, ly + r * 0.5), (lx + r * 0.4, ly + r * 0.55), (lx - r * 0.1, ly + r * 0.1), (lx - r * 0.42, ly - r * 0.15)]
    c.drawPath(path_of(wp, close=False), P("#000000", 0.4 * a, stroke=20, blur=3))
    c.drawPath(path_of(wp, close=False), P("#EA580C", a, stroke=14))
    c.drawPath(path_of(wp, close=False), P("#FDBA74", 0.7 * a, stroke=4))
    if spark > 0:
        sx, sy = lx - r * 0.42, ly - r * 0.15
        add_glow(c, sx, sy, r * 0.8, "#FFF1B8", 0.9 * spark * a)
        rng = random.Random(int(t * 12))
        for _ in range(8):
            ang = rng.uniform(0, 2 * math.pi)
            ln = rng.uniform(20, 56)
            c.drawLine(sx, sy, sx + math.cos(ang) * ln, sy + math.sin(ang) * ln, P("#FFFFFF", 0.95 * spark * a, stroke=4))
    c.restore()
    c.drawCircle(lx, ly, r, P("#FFFFFF", 0.95 * a, stroke=8))


def foot_side(c, x, y, s=1.0, a=1.0, ow=0.0):
    """A plain bare foot and leg seen from the side, toes pointing left, the sole on the line y.  No face, nothing else.
    The leg runs up off the screen.  ow 0..1: three little 'ouch' lines at the toes."""
    if a <= 0:
        return
    skin, edge = "#EDB890", "#A9714A"
    p = skia.Path()
    p.moveTo(150, 0)
    p.lineTo(-120, 0)
    p.cubicTo(-175, 0, -215, -8, -218, -34)                 # the big toe
    p.cubicTo(-220, -62, -190, -70, -160, -76)
    p.cubicTo(-130, -82, -112, -96, -92, -104)              # the other toes roll back
    p.cubicTo(-50, -116, 0, -130, 20, -175)                 # the instep up to the ankle
    p.lineTo(36, -2200)
    p.lineTo(176, -2200)
    p.lineTo(182, -190)
    p.cubicTo(190, -120, 186, -50, 150, 0)                  # the heel
    p.close()
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(p, P("#000000", 0.3 * a, blur=14))
    c.drawPath(p, lin_paint(-220, 0, 190, 0, [skin, "#F6C9A6", "#DDA079"], a=a))
    c.drawPath(p, P(edge, a, stroke=8))
    for (x0, y0, x1, y1) in ((-186, -66, -180, -38), (-150, -78, -146, -54), (-118, -90, -116, -68)):      # the toes
        c.drawLine(x0, y0, x1, y1, P(edge, 0.7 * a, stroke=5))
    c.drawRRect(rr(-214, -52, 24, 20, 8), P("#FBD9C3", 0.95 * a))                   # a toenail
    c.drawOval(R(-70, -26, 150, 28), P("#C98C63", 0.35 * a))                       # the hollow of the sole
    c.drawCircle(130, -150, 20, P("#C98C63", 0.45 * a))                             # an ankle bone
    if ow > 0:
        for ang in (195, 225, 255):
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            c.drawLine(-190 + ca * 70, -70 + sa * 70, -190 + ca * 130, -70 + sa * 130, P("#0B0A24", 0.7 * ow * a, stroke=17))
            c.drawLine(-190 + ca * 70, -70 + sa * 70, -190 + ca * 130, -70 + sa * 130, P("#FFE08A", ow * a, stroke=9))
    c.restore()


def shield(c, x, y, s, a=1.0, col=GRN):
    """A badge shaped like a shield with a tick: protected."""
    if a <= 0:
        return
    pts = [(0, -1.0), (0.85, -0.72), (0.85, 0.1), (0.0, 1.0), (-0.85, 0.1), (-0.85, -0.72)]
    pp = path_of([(x + px * s, y + py * s) for px, py in pts])
    add_glow(c, x, y, s * 1.9, col, 0.5 * a)
    c.drawPath(pp, P("#000000", 0.35 * a, blur=10))
    c.drawPath(pp, lin_paint(0, y - s, 0, y + s, [shade(col, 0.3), col, shade(col, -0.3)], a=a))
    c.drawPath(pp, P("#FFFFFF", 0.95 * a, stroke=max(4.0, s * 0.07)))
    c.drawPath(path_of([(x - 0.42 * s, y + 0.02 * s), (x - 0.1 * s, y + 0.34 * s), (x + 0.46 * s, y - 0.3 * s)], close=False),
               P("#FFFFFF", a, stroke=max(6.0, s * 0.14)))


def plug_box(c, cx, cy, fw, fh, a=1.0, t=0.0, fk=1.0, ring=0.0, hot=0.0, sc=1.0):
    """A plug seen through its plastic, pins down: a fuse sits in a window in the body (fw x fh; fk 0..1 pops it in)."""
    if a <= 0:
        return
    c.save()
    c.translate(cx, cy)
    c.scale(sc, sc)
    c.translate(-cx, -cy)
    bw, bh = 300, 200
    c.drawRRect(rr(cx - bw / 2, cy - bh / 2 + 14, bw, bh, 40), P("#000000", 0.35 * a, blur=16))
    for px, pl in ((cx - 100, 66), (cx + 60, 66), (cx - 20, 92)):                  # the three pins below the body
        pin_rect(c, px, cy + bh / 2 - 8, 40, pl + 8, a)
    c.drawRRect(rr(cx - bw / 2, cy - bh / 2, bw, bh, 40), lin_paint(0, cy - bh / 2, 0, cy + bh / 2, list(PLASTIC), a=a))
    c.drawRRect(rr(cx - bw / 2, cy - bh / 2, bw, bh, 40), P("#FFFFFF", 0.8 * a, stroke=4))
    c.drawRRect(rr(cx - 128, cy - 56, 256, 112, 22), P("#0B1230", 0.88 * a))
    c.drawRRect(rr(cx - 128, cy - 56, 256, 112, 22), P("#94A3B8", 0.7 * a, stroke=3))
    if fk > 0 and fw > 0:
        c.save()
        c.translate(cx, cy)
        c.scale(fk, fk)
        c.translate(-cx, -cy)
        fuse(c, cx, cy, fw, fh, a, 0.0, t, hot)
        c.restore()
    if ring > 0:
        c.drawRRect(rr(cx - bw / 2 - 12, cy - bh / 2 - 12, bw + 24, bh + 24, 50),
                    P(GOLD, 0.95 * ring * a * (0.75 + 0.25 * math.sin(t * 8)), stroke=7))
    c.restore()


def ll(pts, lon0, lat0, cosl):
    """Longitude / latitude pairs -> flat map units (1 unit = 1 degree of latitude), measured from (lon0, lat0)."""
    return [((lo - lon0) * cosl, -(la - lat0)) for lo, la in pts]


# rough coastlines (longitude, latitude), only for a picture: Great Britain, Ireland, Saudi Arabia
GB = ll([(-5.0, 58.63), (-4.4, 58.55), (-3.4, 58.65), (-3.05, 58.63), (-3.1, 58.4), (-3.5, 58.1), (-3.65, 58.12), (-3.78, 57.86),
         (-4.0, 57.65), (-4.25, 57.48), (-3.87, 57.58), (-3.3, 57.72), (-2.0, 57.7), (-1.8, 57.5), (-2.05, 57.15), (-2.45, 56.7),
         (-2.9, 56.45), (-2.6, 56.27), (-3.1, 56.05), (-2.7, 56.05), (-2.0, 55.77), (-1.4, 55.0), (-1.35, 54.9), (-0.6, 54.48),
         (-0.08, 54.12), (0.1, 53.58), (0.35, 53.15), (0.3, 52.95), (0.5, 52.95), (1.3, 52.93), (1.7, 52.6), (1.75, 52.48),
         (1.35, 51.95), (1.1, 51.78), (0.7, 51.52), (0.75, 51.4), (1.4, 51.38), (1.35, 51.12), (0.97, 50.9), (0.25, 50.73),
         (-0.8, 50.72), (-1.85, 50.72), (-2.45, 50.55), (-3.4, 50.6), (-3.65, 50.22), (-4.65, 50.3), (-5.2, 49.96), (-5.7, 50.07),
         (-5.1, 50.42), (-4.52, 51.02), (-3.45, 51.2), (-3.0, 51.35), (-2.65, 51.6), (-3.15, 51.45), (-4.1, 51.55), (-5.1, 51.65),
         (-5.3, 51.9), (-4.7, 52.1), (-4.1, 52.4), (-4.1, 52.85), (-4.75, 52.8), (-4.3, 53.15), (-4.65, 53.3), (-4.4, 53.42),
         (-3.7, 53.3), (-3.0, 53.4), (-3.0, 53.65), (-2.9, 54.1), (-3.65, 54.5), (-3.4, 54.95), (-4.85, 54.63), (-4.65, 55.45),
         (-5.8, 55.3), (-5.5, 56.4), (-6.2, 56.73), (-5.7, 57.3), (-5.7, 57.7), (-5.15, 57.9), (-5.25, 58.15)], -1.5, 54.0, 0.588)
IE = ll([(-7.4, 55.38), (-6.9, 55.2), (-6.2, 55.2), (-5.85, 54.7), (-5.5, 54.5), (-5.6, 54.3), (-6.2, 54.0), (-6.1, 53.7),
         (-6.1, 53.35), (-6.05, 52.95), (-6.35, 52.2), (-7.0, 52.15), (-8.3, 51.8), (-9.8, 51.45), (-10.2, 51.6), (-10.45, 52.1),
         (-9.9, 52.4), (-9.3, 53.1), (-10.25, 53.4), (-10.2, 53.95), (-10.0, 54.3), (-9.2, 54.3), (-8.6, 54.4), (-8.7, 54.65),
         (-8.3, 55.15), (-7.6, 55.27)], -1.5, 54.0, 0.588)
SA = ll([(34.95, 29.35), (36.1, 29.2), (37.0, 29.9), (37.5, 30.5), (38.0, 31.5), (39.2, 32.15), (41.5, 31.2), (44.7, 29.2),
         (46.55, 29.1), (48.4, 28.55), (49.5, 27.2), (50.15, 26.2), (50.85, 24.7), (51.6, 24.25), (52.5, 22.95), (55.2, 22.7),
         (55.0, 20.0), (52.0, 19.0), (47.0, 17.0), (44.4, 17.4), (42.7, 16.9), (41.1, 19.1), (39.1, 21.5), (38.0, 24.1),
         (36.5, 26.2), (35.7, 27.35)], 45.0, 24.5, 0.91)


def land(c, pts, cx, cy, sc, lit, a=1.0):
    """A rough made-up outline of a country on the map: dim blue, turning bright with a gold edge when lit (0..1)."""
    pp = path_of([(cx + px * sc, cy + py * sc) for px, py in pts])
    c.drawPath(pp, P("#000000", 0.35 * a, blur=12))
    c.drawPath(pp, P(mix("#24407A", "#3B82F6", lit), a))
    c.drawPath(pp, P(mix("#6EA8FF", GOLD, lit), 0.95 * a, stroke=4))


def curve_pts(p0, ctl, p2, n=36):
    return [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * ctl[0] + u * u * p2[0],
             (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * ctl[1] + u * u * p2[1]) for u in (i / n for i in range(n + 1))]


def star_burst(c, x, y, r, a=1.0, col=GOLD, n=10):
    """A spiky comic burst."""
    if a <= 0 or r <= 0:
        return
    pts = []
    for i in range(2 * n):
        ang = math.pi * i / n
        rad = r if i % 2 == 0 else r * 0.55
        pts.append((x + math.cos(ang) * rad, y + math.sin(ang) * rad))
    c.drawPath(path_of(pts), P("#000000", 0.3 * a, blur=8))
    c.drawPath(path_of(pts), P(col, a))
    c.drawPath(path_of(pts), P("#FFFFFF", 0.95 * a, stroke=6))
    add_glow(c, x, y, r * 1.5, "#FFF1B8", 0.6 * a)


class PlugPin(EpisodeV2):
    BUILD_NO = 137
    LOOK = 3
    FIRST_SET = "plug"
    CLEAR = "#0A0722"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "THREE-PIN PLUG", "ar_sa": "فيشة ثلاثية"}
    EMPH = {"en": ["LONGEST", "PLUG", "ELECTRICITY", "WRONG", "SHUTTERS", "OPENS", "SHOCK", "GROUND", "CURRENT", "FUSE", "MELTS",
                   "BIG", "LAMP", "KETTLE", "HALF", "BARE", "FINGERS", "1984", "SLEEVES", "TIPS", "FOLLOW", "MIRROR", "FIRST",
                   "BRITAIN", "1947", "IRELAND", "SAUDI", "CONGRATS", "YOURSELF", "PROTECTS", "AMBUSHES", "FOOT"],
            "ar_sa": ["اطول", "الفيشه", "كهرباء", "غلط", "اغطيه", "تفتحها", "يكهربك", "بالارض", "الكهرباء", "فيوز", "يحترق", "اكبر",
                      "لمبه", "للغلايه", "نصها", "العاري", "اصابعك", "الثمانينات", "مغطاه", "الطرف", "تابعنا", "مراية", "اول",
                      "بريطانيا", "ثمانين", "ايرلندا", "للسعوديه", "مبروك", "بنفسك", "تحميك", "وتفاجئ", "رجلك"]}
    KEYS = {"ar_sa": {
        ("hook", "LONGEST"): "اطول", ("hook", "PLUG"): "الفيشه", ("hook", "ELECTRICITY"): "كهرباء",
        ("break1", "HELPS"): "تنفع", ("break1", "WRONG"): "غلط", ("break1", "WHY"): "ليش", ("break1", "LONGEST"): "الاطول",
        ("fix1", "POWER"): "الكهرباء", ("fix1", "HOLES"): "فتحتين", ("fix1", "SHUTTERS"): "اغطيه", ("fix1", "LONG"): "الطويله",
        ("fix1", "OPENS"): "تفتحها",
        ("break2", "WIRE"): "سلك", ("break2", "TOUCHES"): "لمس", ("break2", "TOASTER"): "التوستر", ("break2", "SHOCK"): "يكهربك",
        ("fix2", "LONG"): "الطويله", ("fix2", "LINKS"): "توصل", ("fix2", "GROUND"): "بالارض", ("fix2", "CURRENT"): "الكهرباء",
        ("fix2", "FLOWS"): "تهرب", ("fix2", "FUSE"): "فيوز", ("fix2", "MELTS"): "يحترق",
        ("break3", "FUSE"): "الفيوز", ("break3", "MATCH"): "يناسب", ("break3", "WAR"): "الحرب", ("break3", "BIG"): "اكبر",
        ("break3", "LAMP"): "لمبه",
        ("fix3", "PLUG"): "فيشه", ("fix3", "FUSE"): "فيوزها", ("fix3", "SMALL"): "صغير", ("fix3", "LAMP"): "للمبه",
        ("fix3", "BIGGER"): "اكبر", ("fix3", "KETTLE"): "للغلايه",
        ("break4", "SLIP"): "تطلع", ("break4", "HALF"): "نصها", ("break4", "BARE"): "العاري", ("break4", "FINGERS"): "اصابعك",
        ("fix4", "1984"): "الثمانينات", ("fix4", "POWER"): "الكهرباء", ("fix4", "SLEEVES"): "مغطاه", ("fix4", "TIPS"): "الطرف",
        ("cta", "FOLLOW"): "تابعنا",
        ("reveal", "LONG"): "الطويله", ("reveal", "FIRST"): "اول", ("reveal", "OPENS"): "وتفتحها", ("reveal", "PLUG"): "فيشه",
        ("stat", "BRITAIN"): "بريطانيا", ("stat", "1947"): "ثمانين", ("stat", "IRELAND"): "ايرلندا", ("stat", "SAUDI"): "للسعوديه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PROTECTS"): "تحميك", ("tag", "WALL"): "الجدار", ("tag", "AMBUSHES"): "وتفاجئ", ("tag", "FOOT"): "رجلك",
        ("tag", "FLOOR"): "الارض"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a side mirror with a warning"),
                   "stat": [],
                   "stat2": [("1947", "THE PLUG BEGAN")],
                   "L": {"hook1": "THE LONGEST PIN ON THIS PLUG", "hook2": "CARRIES NO ELECTRICITY AT ALL",
                         "lab_longpin": "THE LONG PIN", "lab_power": "POWER FLOWS HERE",
                         "helps": "IT HELPS WHEN THINGS GO WRONG", "why1": "SO WHY IS IT THE LONGEST?",
                         "waits": "POWER WAITS BEHIND TWO HOLES", "shut": "PLASTIC SHUTTERS COVER THEM",
                         "opens": "THE LONG PIN OPENS THEM", "lab_shutter": "SHUTTER",
                         "wire": "A WIRE TOUCHES THE METAL CASE", "shock": "IT COULD SHOCK YOU",
                         "link": "THE LONG PIN LINKS CASE TO GROUND", "extra": "THE EXTRA CURRENT FLOWS AWAY",
                         "melts": "A FUSE MELTS", "lab_case": "METAL CASE", "lab_ground": "GROUND", "lab_fuse": "FUSE",
                         "lab_lp": "LONG PIN",
                         "match": "A FUSE MUST MATCH ITS WIRE", "ww2": "AFTER WORLD WAR TWO: ONE BIG FUSE",
                         "toobig": "TOO BIG FOR A LAMP CORD", "lab_bigfuse": "ONE BIG FUSE", "lab_cord": "THIN LAMP CORD",
                         "own": "EVERY PLUG GOT ITS OWN FUSE", "small": "SMALL FOR A LAMP", "bigger": "BIGGER FOR A KETTLE",
                         "slip": "A PLUG CAN SLIP HALF OUT", "bare": "BARE METAL BY YOUR FINGERS", "lab_bare": "BARE METAL",
                         "since": "SINCE 1984", "sleeves": "PLASTIC SLEEVES ON THE POWER PINS", "tips": "ONLY THE TIPS ARE BARE",
                         "lab_sleeve": "PLASTIC SLEEVE", "lab_tip": "BARE TIP",
                         "r1": "THE LONG PIN GOES IN FIRST", "r2": "IT OPENS THE SHUTTERS", "r3": "ONLY A PLUG GETS IN",
                         "name": "THREE-PIN PLUG",
                         "born": "BORN IN BRITAIN, 1947", "used": "USED FROM IRELAND TO SAUDI ARABIA",
                         "lab_irl": "IRELAND", "lab_brit": "BRITAIN", "lab_ksa": "SAUDI ARABIA",
                         "prot": "IT PROTECTS YOU IN THE WALL", "amb": "AND AMBUSHES YOUR BARE FOOT", "ouch": "OUCH!"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: مراية جانبية عليها تحذير"),
                      "stat": [],
                      "stat2": [("1947", "بدت الفيشة")],
                      "L": {"hook1": "أطول رجل في هذي الفيشة", "hook2": "ما تشيل كهرباء أبد",
                            "lab_longpin": "الرجل الطويلة", "lab_power": "الكهرباء تمر هنا",
                            "helps": "تنفع لما يصير شي غلط", "why1": "طيب، ليش هي الأطول؟",
                            "waits": "الكهرباء ورا فتحتين", "shut": "أغطية بلاستيك تسكّرها",
                            "opens": "والرجل الطويلة تفتحها", "lab_shutter": "غطاء",
                            "wire": "سلك لمس الجسم المعدني", "shock": "ممكن يكهربك",
                            "link": "الرجل الطويلة توصل الجسم بالأرض", "extra": "الكهرباء الزايدة تهرب",
                            "melts": "الفيوز يحترق", "lab_case": "جسم معدني", "lab_ground": "الأرض", "lab_fuse": "فيوز",
                            "lab_lp": "الرجل الطويلة",
                            "match": "الفيوز لازم يناسب السلك", "ww2": "بعد الحرب: فيوز كبير للبيت",
                            "toobig": "أكبر من سلك لمبة", "lab_bigfuse": "فيوز كبير", "lab_cord": "سلك لمبة رفيع",
                            "own": "لكل فيشة فيوزها", "small": "صغير للمبة", "bigger": "وأكبر للغلاية",
                            "slip": "الفيشة تطلع نصها", "bare": "المعدن العاري عند أصابعك", "lab_bare": "معدن عاري",
                            "since": "من الثمانينات", "sleeves": "أكمام بلاستيك على رجلين الكهرباء", "tips": "الطرف بس عاري",
                            "lab_sleeve": "كم بلاستيك", "lab_tip": "طرف عاري",
                            "r1": "الرجل الطويلة تدخل أول", "r2": "وتفتح الأغطية", "r3": "ما يدخل إلا فيشة",
                            "name": "فيشة ثلاثية",
                            "born": "بدت في بريطانيا قبل ثمانين سنة", "used": "من أيرلندا للسعودية",
                            "lab_irl": "أيرلندا", "lab_brit": "بريطانيا", "lab_ksa": "السعودية",
                            "prot": "تحميك وهي في الجدار", "amb": "وتفاجئ رجلك الحافية", "ouch": "آخ!"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "longest": ("hook", "LONGEST", 0.2), "plug": ("hook", "PLUG", 0.5), "elec": ("hook", "ELECTRICITY", 0.8),
            "helps": ("break1", "HELPS", 0.2), "wrong": ("break1", "WRONG", 0.45), "why1": ("break1", "WHY", 0.7),
            "longest1": ("break1", "LONGEST", 0.9),
            "power": ("fix1", "POWER", 0.08), "holes": ("fix1", "HOLES", 0.3), "shutters": ("fix1", "SHUTTERS", 0.5),
            "long": ("fix1", "LONG", 0.7), "opens": ("fix1", "OPENS", 0.9),
            "wire": ("break2", "WIRE", 0.3), "touches": ("break2", "TOUCHES", 0.45), "toaster": ("break2", "TOASTER", 0.6),
            "shock": ("break2", "SHOCK", 0.92),
            "long2": ("fix2", "LONG", 0.1), "links": ("fix2", "LINKS", 0.25), "ground": ("fix2", "GROUND", 0.4),
            "current": ("fix2", "CURRENT", 0.55), "flows": ("fix2", "FLOWS", 0.68), "fuse2": ("fix2", "FUSE", 0.8),
            "melts": ("fix2", "MELTS", 0.95),
            "fuse3": ("break3", "FUSE", 0.1), "match": ("break3", "MATCH", 0.25), "war": ("break3", "WAR", 0.45),
            "big": ("break3", "BIG", 0.7), "lamp3": ("break3", "LAMP", 0.92),
            "plug4": ("fix3", "PLUG", 0.2), "fuse4": ("fix3", "FUSE", 0.35), "small": ("fix3", "SMALL", 0.45),
            "lamp4": ("fix3", "LAMP", 0.6), "bigger": ("fix3", "BIGGER", 0.75), "kettle": ("fix3", "KETTLE", 0.92),
            "slip": ("break4", "SLIP", 0.2), "half": ("break4", "HALF", 0.4), "bare": ("break4", "BARE", 0.65),
            "fingers": ("break4", "FINGERS", 0.92),
            "y1984": ("fix4", "1984", 0.15), "power4": ("fix4", "POWER", 0.4), "sleeves": ("fix4", "SLEEVES", 0.62),
            "tips": ("fix4", "TIPS", 0.9),
            "follow": ("cta", "FOLLOW", 0.1),
            "long5": ("reveal", "LONG", 0.15), "first": ("reveal", "FIRST", 0.4), "opens5": ("reveal", "OPENS", 0.6),
            "plug5": ("reveal", "PLUG", 0.9),
            "britain": ("stat", "BRITAIN", 0.2), "y1947": ("stat", "1947", 0.4), "ireland": ("stat", "IRELAND", 0.7),
            "saudi": ("stat", "SAUDI", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "protects": ("tag", "PROTECTS", 0.1), "wall": ("tag", "WALL", 0.35), "ambushes": ("tag", "AMBUSHES", 0.55),
            "foot": ("tag", "FOOT", 0.75), "floor": ("tag", "FLOOR", 0.92)})
        for a_, b_, d_ in (("plug", "longest", 0.4), ("elec", "plug", 0.4), ("wrong", "helps", 0.5), ("why1", "wrong", 0.5),
                           ("longest1", "why1", 0.4),
                           ("holes", "power", 0.4), ("shutters", "holes", 0.4), ("long", "shutters", 0.5), ("opens", "long", 0.4),
                           ("touches", "wire", 0.4), ("toaster", "touches", 0.4), ("shock", "toaster", 0.5),
                           ("links", "long2", 0.4), ("ground", "links", 0.4), ("current", "ground", 0.5), ("flows", "current", 0.4),
                           ("fuse2", "flows", 0.4), ("melts", "fuse2", 0.4),
                           ("match", "fuse3", 0.5), ("war", "match", 0.5), ("big", "war", 0.6), ("lamp3", "big", 0.5),
                           ("fuse4", "plug4", 0.4), ("small", "fuse4", 0.4), ("lamp4", "small", 0.4), ("bigger", "lamp4", 0.5),
                           ("kettle", "bigger", 0.4),
                           ("half", "slip", 0.4), ("bare", "half", 0.5), ("fingers", "bare", 0.5),
                           ("power4", "y1984", 0.4), ("sleeves", "power4", 0.5), ("tips", "sleeves", 0.5),
                           ("first", "long5", 0.4), ("opens5", "first", 0.4), ("plug5", "opens5", 0.6),
                           ("y1947", "britain", 0.5), ("ireland", "y1947", 0.5), ("saudi", "ireland", 0.5),
                           ("wall", "protects", 0.5), ("ambushes", "wall", 0.5), ("foot", "ambushes", 0.4), ("floor", "foot", 0.5)):
            T[a_] = max(T[a_], T[b_] + d_)
        self.cut(s("fix1") - 0.12, "shutter", 1)
        self.cut(s("break2") - 0.12, "toaster", -1)
        self.cut(s("break3") - 0.12, "fuses", 1)
        self.cut(s("break4") - 0.12, "slip", -1)
        self.cut(s("reveal") - 0.12, "done", 1)
        self.cut(s("stat") - 0.12, "map", -1)
        self.cut(s("closer") - 0.12, "done", 1)
        self.cut(s("tag") - 0.2, "floor", -1)
        self.spans = [(T["why1"], T["opens"]), (T["wire"], T["melts"]), (T["match"], T["kettle"]), (T["slip"], T["tips"])]
        self.shakes = [(T["why1"], 0.3, 5), (T["shock"], 0.5, 9), (T["lamp3"], 0.4, 7), (T["bare"], 0.3, 6),
                       (T["melts"], 0.4, 8), (s("closer") + 0.2, 0.3, 5), (T["floor"], 0.4, 9)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1A1348", "#0A0722"])

    # ------------------------------------------------------------------ shared pieces
    def room(self, c, t):
        vrect(c, 0, 0, W, H, ["#0E0B2C", "#221A5A", "#33277C"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, 1262, P("#B8AEFF", 0.06, stroke=2))
        for gy in range(280, 1263, 135):
            c.drawLine(0, gy, W, gy, P("#B8AEFF", 0.06, stroke=2))
        add_glow(c, 540, 760, 650, "#A99BFF", 0.12)

    def pop(self, c, cx, cy, k):
        c.translate(cx, cy)
        c.scale(k, k)
        c.translate(-cx, -cy)

    def plug_x(self, t, a0, a1):
        """Where the plug's front face is while it is pushed into the socket between the times a0 and a1."""
        return lerp(820, 424, e_io(prog(t, a0, a1)))

    # ------------------------------------------------------------------ set: plug (hook, break1)
    def draw_plug(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.35, 0.25
        self.room(c, t)
        px, py = 600, 840
        k = e_back(prog(t, 0.05, 0.75))
        pw = smooth(prog(t, T["longest"] + 0.3, T["longest"] + 0.9))
        hot = smooth(prog(t, T["longest"] - 0.1, T["longest"] + 0.4)) * (0.75 + 0.25 * math.sin(t * 5))
        c.save()
        self.pop(c, px, py, k)
        plug_side(c, px, py, 1.0, 0.0, hot=hot, power=pw, t=t)
        c.restore()
        nk = e_back(prog(t, T["elec"] - 0.1, T["elec"] + 0.4))
        if nk > 0:
            c.save()
            c.translate(450, 610)
            c.scale(nk, nk)
            c.drawCircle(0, 0, 64, P("#0B0A24", 0.88))
            bolt(c, 0, 0, 34, "#FFE4B5", 1.0)
            c.drawCircle(0, 0, 64, P(RED, 1.0, stroke=9))
            c.drawLine(-45, -45, 45, 45, P(RED, 1.0, stroke=9))
            c.restore()
        if ph == "break1":
            qk = e_back(prog(t, T["why1"] - 0.1, T["why1"] + 0.3))
            if qk > 0:
                text(c, "?", 720, 610 + 8 * math.sin(t * 4), 150 * qk, GOLD, "Poppins-Black")

    def ui_plug(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "hook1", s("hook"), T["elec"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "hook2", T["elec"] - 0.1, s("break1") - 0.12, accent=GOLD, size=40)
            self.label(290, 750, 190, 610, "lab_longpin", T["longest"] - 0.1, s("break1") - 0.12, GOLD, 30)
            self.label(430, 950, 290, 1110, "lab_power", T["longest"] + 0.3, s("break1") - 0.12, ORG, 30)
            self.badge("check", T["elec"] + 0.5, s("break1") - 0.15, x=950, y=560)
        else:
            self.chip(540, 340, "helps", s("break1") + 0.05, T["why1"] - 0.1, accent=GOLD, size=40)
            self.chip(540, 340, "why1", T["why1"] - 0.1, s("fix1") - 0.12, accent=GOLD, size=44)
            self.red(T["why1"])
            self.badge("alert", T["why1"] + 0.2, s("fix1") - 0.2, x=950, y=560)

    # ------------------------------------------------------------------ set: shutter (fix1)
    def draw_shutter(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.room(c, t)
        k = e_back(prog(t, s("fix1") - 0.05, s("fix1") + 0.5))
        xp = self.plug_x(t, T["long"] - 0.5, T["opens"] + 1.0)
        shut = smooth((670 - xp) / 26.0)
        glow = smooth(prog(t, T["power"] - 0.1, T["power"] + 0.4))
        pw = smooth(prog(t, T["opens"] + 0.9, T["opens"] + 1.4)) if xp < 440 else 0.0
        hot = smooth(prog(t, T["long"] - 0.2, T["long"] + 0.3))
        c.save()
        self.pop(c, 540, SY, k)
        socket_cut(c, XF, SY, 1.0, shut, glow, t)
        ring = bump(t, T["shutters"] - 0.1, T["long"] + 0.2)
        if ring > 0 and shut < 0.2:
            c.drawRRect(rr(XF - 34 - 22, SY + 80 - 42, 44, 84, 12), P(GOLD, 0.95 * ring * (0.7 + 0.3 * math.sin(t * 8)), stroke=5))
        plug_side(c, xp, SY, 1.0, 0.0, hot=hot, power=pw, t=t)
        c.restore()

    def ui_shutter(self, c, t, tw):
        T, s = self.T, self.tl.s
        xp = self.plug_x(tw, T["long"] - 0.5, T["opens"] + 1.0)
        self.chip(540, 340, "waits", s("fix1") + 0.05, T["shutters"] - 0.1, accent=ORG, size=40)
        self.chip(540, 340, "shut", T["shutters"] - 0.1, T["long"] - 0.1, accent=GOLD, size=40)
        self.chip(540, 340, "opens", T["long"] - 0.1, s("break2") - 0.12, accent=GOOD, size=40)
        self.label(XF - 34, SY + 60, 250, 1130, "lab_shutter", T["shutters"] - 0.1, T["opens"] + 0.8, ORG, 30)
        self.label(xp - 200, SY - 108, 800, 610, "lab_longpin", T["long"] - 0.1, s("break2") - 0.12, GOLD, 30)
        self.badge("check", T["opens"] + 1.2, s("break2") - 0.15, x=950, y=560)

    # ------------------------------------------------------------------ set: toaster (break2, fix2)
    def draw_toaster(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.room(c, t)
        tx, ty = 290, 960
        kk = e_back(prog(t, s("break2") - 0.05, s("break2") + 0.5))
        c.save()
        self.pop(c, tx, ty, kk)
        if ph == "break2":
            hot = smooth(prog(t, T["touches"] - 0.1, T["touches"] + 0.4)) * (0.7 + 0.3 * math.sin(t * 9))
            toaster(c, tx, ty, 1.0, hot=hot)
            if hot > 0.05:
                crackle(c, tx, ty, 380, 230, t, hot)
        else:
            toaster(c, tx, ty, 1.0, ok=smooth(prog(t, T["ground"] - 0.1, T["ground"] + 0.6)))
        c.restore()
        if ph == "break2":
            lk = e_back(prog(t, T["wire"] - 0.2, T["wire"] + 0.4))
            if lk > 0:
                kk2 = min(lk, 1.0)
                dashed(c, 440, 880, 640, 800, "#FFFFFF", 3, 12, 10, t * 20, 0.5 * kk2)
                c.save()
                self.pop(c, 770, 780, lk)
                xray(c, 770, 780, 150, t, smooth(prog(t, T["touches"] - 0.05, T["touches"] + 0.3)))
                c.restore()
            wk = e_back(prog(t, T["shock"] - 0.1, T["shock"] + 0.4))
            if wk > 0:
                c.save()
                self.pop(c, 800, 1090, wk)
                c.drawPath(path_of([(800, 1000), (900, 1170), (700, 1170)]), P("#FACC15", 0.97))
                c.drawPath(path_of([(800, 1000), (900, 1170), (700, 1170)]), P("#0B0A24", 1.0, stroke=10))
                bolt(c, 800, 1115, 42, "#0B0A24", 1.0)
                c.restore()
            return
        wpts = [(480, 960), (560, 960), (800, 960), (940, 960), (940, 1075)]
        ek = e_back(prog(t, T["long2"] - 0.2, T["long2"] + 0.4))
        if ek > 0:
            kk3 = min(ek, 1.0)
            wire(c, wpts, "#65A30D", kk3, 12)
            dp = P("#FDE047", kk3, stroke=6)
            dp.setPathEffect(skia.DashPathEffect.Make([16, 16], 0))
            c.drawPath(path_of(wpts, close=False), dp)
            pin_rect(c, 590, 941, 250, 38, kk3, hot=smooth(prog(t, T["long2"], T["long2"] + 0.4)) * 0.8)
        gk = e_back(prog(t, T["ground"] - 0.2, T["ground"] + 0.4))
        if gk > 0:
            c.save()
            self.pop(c, 940, 1150, gk)
            ground_symbol(c, 940, 1150, min(gk, 1.0))
            c.restore()
        fk = e_back(prog(t, T["fuse2"] - 0.4, T["fuse2"] + 0.2))
        blown = smooth(prog(t, T["melts"], T["melts"] + 0.15))
        lpts = [(330, 840), (330, 700), (570, 700)]
        if fk > 0:
            kk4 = min(fk, 1.0)
            wire(c, lpts, "#B45309", kk4 * (0.45 if blown > 0.5 else 1.0), 12)
            heat = smooth(prog(t, T["flows"], T["melts"])) * (1 - blown)
            fuse(c, 700, 700, 260, 80, kk4, blown, t, heat)
        flow(c, wpts, t, "#FDE68A", n=6, speed=0.5, a=smooth(prog(t, T["current"] - 0.1, T["current"] + 0.3)), r=9)
        if t >= T["melts"]:
            v2.shock_ring(c, 700, 700, t, T["melts"], dur=0.5, r1=220, col="#FFFFFF", width=10, squash=1.0)
            v2.debris(c, 700, 700, t, T["melts"], dur=1.2, n=10, speed=420, seed=7, gravity=900)

    def ui_toaster(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 340, "wire", s("break2") + 0.05, T["shock"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "shock", T["shock"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.red(T["touches"])
            self.badge("alert", T["touches"] + 0.2, s("fix2") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "link", s("fix2") + 0.05, T["current"] - 0.1, accent=GOLD, size=38)
            self.chip(540, 340, "extra", T["current"] - 0.1, T["fuse2"] - 0.1, accent=CYAN, size=40)
            self.chip(540, 340, "melts", T["fuse2"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            self.label(270, 850, 160, 740, "lab_case", T["links"] - 0.1, T["ground"] + 0.4, GOLD, 30)
            self.label(720, 965, 690, 1090, "lab_lp", T["long2"] + 0.1, T["current"] + 0.4, GOLD, 30)
            self.label(940, 1120, 790, 1200, "lab_ground", T["ground"] - 0.1, T["fuse2"] + 0.3, CYAN, 30)
            self.label(700, 662, 700, 580, "lab_fuse", T["fuse2"] - 0.2, s("break3") - 0.12, ORG, 30)
            self.badge("check", T["melts"] + 0.5, s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: fuses (break3, fix3)
    def draw_fuses(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.room(c, t)
        if ph == "break3":
            k = e_back(prog(t, s("break3") - 0.05, s("break3") + 0.5))
            big = smooth(prog(t, T["big"] - 0.1, T["big"] + 0.45))
            hk = e_back(prog(t, T["war"] - 0.1, T["war"] + 0.4))
            lk = e_back(prog(t, T["lamp3"] - 0.25, T["lamp3"] + 0.3))
            heat = smooth(prog(t, T["lamp3"] + 0.1, T["lamp3"] + 0.8))
            fw, fh = lerp(250, 340, big), lerp(80, 112, big)
            fx_, fy_ = 545, 860
            lcap, rcap = fx_ - fw / 2, fx_ + fw / 2
            ring = self.span(T["match"] - 0.1, T["war"] - 0.1, 0.2, 0.2)
            cord = [(rcap - 8, fy_), (800, fy_), (800, 949), (852, 949)]
            hh = min(hk, 1.0)
            if hk > 0:
                c.save()
                self.pop(c, 155, 950, hk)
                house(c, 30, 950, 250, 280, 1.0)
                c.restore()
            if k > 0:
                x_l = lerp(lcap - 80, 280, hh)
                wire(c, [(x_l, fy_), (lcap + 8, fy_)], "#EA580C", min(k, 1.0), lerp(8, 20, hh))
                cc = mix("#B45309", "#FF4D4D", heat)
                wire(c, prefix(cord, max(0.1, min(lk, 1.0))), cc, min(k, 1.0), lerp(7, 10, heat))
                c.save()
                self.pop(c, fx_, fy_, k)
                fuse(c, fx_, fy_, fw, fh, 1.0, 0.0, t, 0.0)
                c.restore()
                if ring > 0:
                    c.drawRRect(rr(lcap - 16, fy_ - fh / 2 - 20, fw + 32, fh + 40, 26), P(GOLD, 0.95 * ring, stroke=6))
            if lk > 0:
                c.save()
                self.pop(c, 900, 940, lk)
                lamp(c, 900, 940, 1.0, 0.0, 1.0)
                c.restore()
            if heat > 0:
                for u in (0.3, 0.5, 0.7, 0.9):
                    x, y = along(cord, u)
                    add_glow(c, x, y, 46, RED, 0.75 * heat * (0.75 + 0.25 * math.sin(t * 15 + u * 9)))
                v2.smoke(c, 800, 860, t, T["lamp3"] + 0.3, None, rate=9, life=1.5, spread=(30, -20), rise=-120, size=(12, 38),
                         col="#9CA3AF", seed=3, a=0.8)
            flow(c, [(x_l, fy_), (rcap, fy_)] + cord[1:], t, "#FDE68A", n=7, speed=0.5, a=heat * 0.9, r=8) if k > 0 else None
            return
        xl, xr = (790, 290) if self.rtl else (290, 790)
        k0 = e_back(prog(t, T["plug4"] - 0.15, T["plug4"] + 0.35))
        fk = e_back(prog(t, T["fuse4"] - 0.1, T["fuse4"] + 0.35))
        lk = e_back(prog(t, T["small"] - 0.15, T["small"] + 0.35))
        kk = e_back(prog(t, T["bigger"] - 0.15, T["bigger"] + 0.35))
        on = smooth(prog(t, T["lamp4"] - 0.1, T["lamp4"] + 0.3))
        ring1 = self.span(T["small"] - 0.1, T["bigger"] - 0.1, 0.2, 0.2)
        ring2 = self.span(T["bigger"] - 0.1, s("break4") - 0.2, 0.2, 0.2)
        for cx_, fw_, fh_, ring_, ak, cw, ccol in ((xl, 150, 46, ring1, lk, 8, "#B45309"), (xr, 220, 66, ring2, kk, 14, "#334155")):
            if k0 > 0:
                wire(c, prefix([(cx_, 810), (cx_, 722)], 0.25 + 0.75 * min(ak, 1.0)), ccol, min(k0, 1.0), cw)
                c.save()
                self.pop(c, cx_, 930, k0)
                plug_box(c, cx_, 930, fw_, fh_, 1.0, t, fk, ring_, 0.0, 1.15)
                c.restore()
        if lk > 0:
            c.save()
            self.pop(c, xl, 706, lk)
            lamp(c, xl, 706, 1.05, on, 1.0)
            c.restore()
        if kk > 0:
            c.save()
            self.pop(c, xr, 716, kk)
            kettle(c, xr, 716, 1.05, 1.0)
            c.restore()
            v2.smoke(c, xr + 121, 540, t, T["bigger"] + 0.2, None, rate=8, life=1.3, spread=(25, -20), rise=-100, size=(10, 30),
                     col="#E5E7EB", seed=5, a=0.7, lit_until=0.0)

    def ui_fuses(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 340, "match", s("break3") + 0.05, T["war"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "ww2", T["war"] - 0.1, T["lamp3"] - 0.35, accent=GOLD, size=34)
            self.chip(540, 340, "toobig", T["lamp3"] - 0.35, s("fix3") - 0.12, accent=WARN, size=42)
            self.label(500, 804, 300, 660, "lab_bigfuse", T["big"] - 0.1, T["lamp3"] - 0.45, GOLD, 30)
            self.label(750, 860, 790, 720, "lab_cord", T["lamp3"] - 0.1, s("fix3") - 0.12, RED, 30)
            self.red(T["lamp3"] + 0.2)
            self.badge("alert", T["lamp3"] + 0.3, s("fix3") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "own", s("fix3") + 0.05, T["small"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "small", T["small"] - 0.1, T["bigger"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "bigger", T["bigger"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["kettle"] + 0.3, s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: slip (break4, fix4, cta)
    def slip_x(self, t):
        return lerp(424, 624, e_io(prog(t, self.T["slip"] - 0.05, self.T["half"] + 0.3)))

    def draw_slip(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.room(c, t)
        sy = 800
        k = e_back(prog(t, s("break4") - 0.05, s("break4") + 0.5))
        xp = self.slip_x(t)
        shut = smooth((670 - xp) / 26.0)
        slv = smooth(prog(t, T["y1984"] - 0.1, T["sleeves"] + 0.5))
        bare = smooth(prog(t, T["bare"] - 0.1, T["bare"] + 0.4)) * (1 - smooth(prog(t, T["y1984"], T["y1984"] + 0.5)))
        pw = smooth(prog(t, T["half"] + 0.2, T["half"] + 0.6))
        c.save()
        self.pop(c, 540, sy, k)
        socket_cut(c, XF, sy, 1.0, shut, 0.0, t)
        plug_side(c, xp, sy, 1.0, slv, hot=0.0, power=pw, t=t, bare=bare)
        c.restore()
        fz = smooth(prog(t, T["fingers"] - 0.2, T["fingers"] + 0.3)) * (1 - smooth(prog(t, T["y1984"], T["y1984"] + 0.4)))
        if fz > 0:                                                  # a dashed ring round the bare metal: this is where fingers go
            dp = P(RED, 0.95 * fz, stroke=6)
            dp.setPathEffect(skia.DashPathEffect.Make([18, 14], t * 40))
            c.drawCircle(522, sy + 80, 96 + 6 * math.sin(t * 8), dp)
        tr = self.span(T["tips"] - 0.2, s("cta") - 0.12, 0.25, 0.2)
        if tr > 0:                                                  # a gold ring round the tip that stays bare
            dp = P(GOLD, 0.95 * tr, stroke=6)
            dp.setPathEffect(skia.DashPathEffect.Make([14, 10], t * 30))
            c.drawCircle(446, sy + 80, 50, dp)

    def ui_slip(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        xp = self.slip_x(tw)
        if ph == "break4":
            self.chip(540, 340, "slip", s("break4") + 0.05, T["bare"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "bare", T["bare"] - 0.1, s("fix4") - 0.12, accent=WARN, size=42)
            self.label(522, 880, 522, 1150, "lab_bare", T["bare"] - 0.1, s("fix4") - 0.12, RED, 30)
            self.red(T["bare"])
            self.badge("alert", T["bare"] + 0.2, s("fix4") - 0.2, x=950, y=560)
        else:
            self.chip(540, 340, "since", s("fix4") + 0.05, T["power4"] - 0.1, accent=GOLD, size=44)
            self.chip(540, 340, "sleeves", T["power4"] - 0.1, T["tips"] - 0.1, accent=CYAN, size=36)
            self.chip(540, 340, "tips", T["tips"] - 0.1, s("cta") - 0.12, accent=GOOD, size=42)
            self.label(xp - 100, 904, 800, 1150, "lab_sleeve", T["sleeves"] - 0.1, s("cta") - 0.12, CYAN, 30)
            self.label(446, 880, 300, 1150, "lab_tip", T["tips"] - 0.2, s("cta") - 0.12, GOLD, 30)
            self.badge("check", T["tips"] + 0.3, s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: done (reveal, closer)
    def draw_done(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.4, 0.3
        self.room(c, t)
        if ph == "reveal":
            k = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.5))
            xp = self.plug_x(t, T["long5"] - 0.4, T["opens5"] + 0.7)
            shut = smooth((670 - xp) / 26.0)
            hot = smooth(prog(t, T["long5"] - 0.1, T["long5"] + 0.3))
            pw = smooth(prog(t, T["plug5"] - 0.5, T["plug5"] + 0.1)) if xp < 440 else 0.0
            ok = smooth(prog(t, T["plug5"] - 0.1, T["plug5"] + 0.4))
            c.save()
            self.pop(c, 540, SY, k)
            socket_cut(c, XF, SY, 1.0, shut, 1.0, t)
            plug_side(c, xp, SY, 1.0, 1.0, hot=hot, power=pw, t=t)
            if ok > 0:
                c.drawRRect(rr(36, SY - 218, 648, 436, 44), P(GOOD, 0.9 * ok, stroke=7))
            c.restore()
            return
        k = e_back(prog(t, s("closer") - 0.05, s("closer") + 0.55))
        pk = tuple(e_back(prog(t, s("closer") + d, s("closer") + d + 0.4)) for d in (0.05, 0.2, 0.35))
        add_glow(c, 540, 840, 470, GOLD, 0.16)
        c.save()
        self.pop(c, 540, 840, k)
        plug_front(c, 540, 840, 1.45, 1.0, pk, hot=smooth(prog(t, s("closer") + 0.4, s("closer") + 0.9)), t=t)
        c.restore()

    def ui_done(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            xp = self.plug_x(tw, T["long5"] - 0.4, T["opens5"] + 0.7)
            self.chip(540, 340, "r1", s("reveal") + 0.05, T["opens5"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "r2", T["opens5"] - 0.1, T["plug5"] - 0.1, accent=GOLD, size=42)
            self.chip(540, 340, "r3", T["plug5"] - 0.1, s("stat") - 0.12, accent=GOOD, size=44)
            self.label(xp - 200, SY - 108, 800, 610, "lab_longpin", T["long5"] - 0.1, T["opens5"] + 0.3, GOLD, 30)
            self.badge("check", T["plug5"] + 0.2, s("stat") - 0.15, x=950, y=560)
        else:
            self.chip(540, 420, "name", s("closer") + 0.2, self.duration + 1, accent=GOLD, size=56)

    # ------------------------------------------------------------------ set: map (stat)
    def draw_map(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 860), 0.3, 0.2
        vrect(c, 0, 0, W, H, ["#06122A", "#0B2A4D", "#0F3C66"], [0.0, 0.6, 1.0])
        for gx in range(0, W + 1, 135):
            c.drawLine(gx, 280, gx, 1262, P("#6EA8FF", 0.06, stroke=2))
        for gy in range(280, 1263, 135):
            c.drawLine(0, gy, W, gy, P("#6EA8FF", 0.06, stroke=2))
        k = e_back(prog(t, s("stat") - 0.05, s("stat") + 0.5))
        lb = smooth(prog(t, T["britain"] - 0.1, T["britain"] + 0.4))
        li = smooth(prog(t, T["ireland"] - 0.1, T["ireland"] + 0.4))
        ls = smooth(prog(t, T["saudi"] - 0.1, T["saudi"] + 0.4))
        c.save()
        self.pop(c, 540, 950, k)
        land(c, GB, 330, 860, 34, lb)
        land(c, IE, 330, 860, 34, li)
        land(c, SA, 770, 1040, 20, ls)
        c.restore()
        gbr, irl, ksa = (330, 911), (200, 887), (801, 1036)
        a1 = curve_pts(gbr, (265, 840), irl, 16)
        a2 = curve_pts(gbr, (470, 1150), ksa, 36)
        u1 = smooth(prog(t, T["ireland"] - 0.2, T["ireland"] + 0.5))
        u2 = smooth(prog(t, T["saudi"] - 0.7, T["saudi"] + 0.2))
        for pts, u in ((a1, u1), (a2, u2)):
            if u > 0.01:
                dp = P(GOLD, 0.9, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([16, 12], t * 30))
                c.drawPath(path_of(prefix(pts, u), close=False), dp)
        for (mx, my), key in ((gbr, "britain"), (irl, "ireland"), (ksa, "saudi")):
            mk = e_back(prog(t, T[key] - 0.05, T[key] + 0.3))
            if mk > 0:
                ring = (t * 1.4) % 1.0
                add_glow(c, mx, my, 50 * mk, GOLD, 0.6)
                c.drawCircle(mx, my, (12 + 30 * ring) * mk, P(GOLD, 0.6 * (1 - ring), stroke=3))
                c.drawCircle(mx, my, 12 * mk, P("#FFFFFF"))
                c.drawCircle(mx, my, 7 * mk, P(GOLD))
        if 0.01 < u2 < 0.995:                                                    # a little plug rides the arc from Britain to Saudi
            x, y = along(a2, u2)
            plug_front(c, x, y, 0.28, 1.0)

    def ui_map(self, c, t, tw):
        T, s = self.T, self.tl.s
        bt = 1 - prog(t, s("closer") - 0.1, s("closer") + 0.3)
        (big, small), = self.tx["stat2"]
        v2.stat_card(c, 540, self.STAT_Y, big, small, prog(t, T["y1947"], T["y1947"] + 0.3) * bt, self.STAT_COLORS[0])
        self.chip(540, 640, "born", T["britain"] - 0.1, T["ireland"] - 0.1, accent=GOLD, size=40)
        self.chip(540, 640, "used", T["ireland"] - 0.1, s("closer") - 0.12, accent=GOOD, size=36)
        self.label(330, 911, 560, 750, "lab_brit", T["britain"] - 0.1, s("closer") - 0.12, GOLD, 30)
        self.label(200, 887, 170, 1040, "lab_irl", T["ireland"] - 0.1, s("closer") - 0.12, GOLD, 30)
        self.label(801, 1036, 790, 850, "lab_ksa", T["saudi"] - 0.1, s("closer") - 0.12, GOLD, 30)
        self.badge("check", T["saudi"] + 0.5, s("closer") - 0.2, x=950, y=780)

    # ------------------------------------------------------------------ set: floor (tag)
    def draw_floor(self, c, t):
        T, s = self.T, self.tl.s
        sl = e_io(prog(t, T["ambushes"] - 0.3, T["ambushes"] + 0.15))
        if sl < 1:
            c.save()
            c.translate(-W * sl, 0)
            self.floor_a(c, t)
            c.restore()
        if sl > 0:
            c.save()
            c.translate(W * (1 - sl), 0)
            self.floor_b(c, t)
            c.restore()

    def floor_a(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.room(c, t)
        k = e_back(prog(t, s("tag") - 0.05, s("tag") + 0.5))
        pw = smooth(prog(t, T["protects"] - 0.1, T["protects"] + 0.3))
        c.save()
        self.pop(c, 540, SY, k)
        socket_cut(c, XF, SY, 1.0, 1.0, 0.0, t)
        plug_side(c, 424, SY, 1.0, 1.0, 0.0, pw, t)
        c.restore()
        sk = e_back(prog(t, T["protects"] - 0.05, T["protects"] + 0.4))
        if sk > 0:
            c.save()
            self.pop(c, 760, 560, sk)
            shield(c, 760, 560, 100, 1.0)
            c.restore()

    def floor_b(self, c, t):
        T, s = self.T, self.tl.s
        self.room(c, t)
        fy = 1215
        vrect(c, 0, fy, W, H - fy + 40, ["#3B2F8F", "#150F45"])
        c.drawLine(0, fy, W, fy, P("#C4B5FD", 0.55, stroke=4))
        cx, py = 480, fy - 240
        drop = e_back(prog(t, T["ambushes"] - 0.1, T["ambushes"] + 0.45))
        dy = -(1 - drop) * 520
        contact_shadow(c, cx, fy + 6, 330, 0.5)
        wire(c, [(cx - 271 + 6, py + dy + 120), (120, py + dy + 150), (-30, py + dy + 130)], "#0F172A", 1.0, 22)
        c.save()
        c.translate(cx, py + dy)
        c.rotate(90)
        plug_side(c, 0, 0, 1.0, 1.0, 0.0, 0.0, t)
        c.restore()
        ytip = py - PIN_E                                               # where the top of the long pin ends up
        fa = prog(t, T["ambushes"] + 0.05, T["foot"] + 0.1)             # the foot comes down and hovers ...
        fb = prog(t, T["foot"] + 0.1, T["floor"])                       # ... then stomps
        lift = e_out(prog(t, T["floor"] + 0.3, T["floor"] + 0.8))
        ysole = lerp(-120, 470, e_out(fa)) if fb <= 0 else lerp(470, ytip, e_in(fb))
        ysole -= 170 * lift
        if t >= T["floor"]:
            v2.shock_ring(c, cx + 100, ytip, t, T["floor"], dur=0.5, r1=220, col="#FFFFFF", width=10, squash=1.0)
            bk = prog(t, T["floor"], T["floor"] + 0.12) * (1 - prog(t, T["floor"] + 0.45, T["floor"] + 0.8))
            star_burst(c, cx + 100, ytip + 6, 125 * e_back(clamp(bk * 1.2)), clamp(bk * 2))
        if ysole > -240:
            foot_side(c, 540, ysole, 1.2, 1.0, smooth(prog(t, T["floor"] + 0.05, T["floor"] + 0.2)))

    def ui_floor(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "prot", s("tag") + 0.05, T["ambushes"] - 0.1, accent=GOOD, size=42)
        self.chip(540, 340, "amb", T["ambushes"] - 0.1, self.duration + 1, accent=WARN, size=42)
        self.chip(250, 640, "ouch", T["floor"], self.duration + 1, accent=WARN, size=64)
        self.red(T["floor"])
        self.badge("alert", T["floor"] + 0.2, self.duration + 1, x=950, y=560)
        self.badge("check", T["protects"] + 0.3, T["ambushes"] - 0.2, x=950, y=560)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (0.5, sfx.whoosh(0.8, True, 320), -8), (T["longest"], sfx.pop(321), -6),
              (T["elec"], sfx.buzz(0.35), -10)]
        ev += [(T["why1"], sfx.pop(322), -4), (T["why1"] + 0.05, sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 323), -6), (T["shutters"], sfx.pop(324), -6),
               (T["long"], sfx.click(325), -6), (T["opens"], sfx.lock_click(326), -4), (T["opens"] + 1.0, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 327), -6), (T["wire"], sfx.pop(328), -6),
               (T["touches"], sfx.sizzle(0.7, 329), -6), (T["shock"], sfx.alarm(2), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.35, False, 330), -8), (T["long2"], sfx.pop(331), -6),
               (T["ground"], sfx.thunk(332), -6), (T["flows"], sfx.whirr(0.9, 200.0, 420.0, 333), -14),
               (T["melts"], sfx.snap(334), -2), (T["melts"] + 0.1, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 335), -6), (T["fuse3"], sfx.pop(336), -6),
               (T["war"], sfx.thunk(337), -6), (T["big"], sfx.pop(338), -4), (T["lamp3"], sfx.sizzle(0.9, 339), -8),
               (T["lamp3"] + 0.1, sfx.womp(), -8)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, True, 340), -6), (T["plug4"], sfx.pop(341), -6),
               (T["fuse4"], sfx.click(342), -6), (T["small"], sfx.pop(343), -6), (T["bigger"], sfx.pop(344), -6),
               (T["kettle"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 345), -6), (T["slip"], sfx.thunk(346), -8),
               (T["bare"], sfx.buzz(0.4), -8), (T["fingers"], sfx.womp(), -8)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.35, False, 347), -8), (T["y1984"], sfx.pop(348), -4),
               (T["sleeves"], sfx.click(349), -6), (T["tips"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["long5"], sfx.pop(95), -6),
               (T["opens5"], sfx.lock_click(96), -4), (T["plug5"] + 0.1, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 102), -6), (T["britain"], sfx.pop(103), -4),
               (T["y1947"], sfx.pop(104), -3), (T["ireland"], sfx.pop(105), -4), (T["saudi"], sfx.pop(106), -4),
               (T["saudi"] + 0.3, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(109), -2), (T["cong2"], sfx.sparkle(1.4, 18, 111), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 350), -6), (T["protects"], sfx.pop(351), -6),
               (T["ambushes"] - 0.3, sfx.whoosh(0.4, True, 352), -8), (T["foot"], sfx.whoosh(0.5, False, 353), -10),
               (T["floor"], sfx.thunk(354), -2), (T["floor"] + 0.05, sfx.buzz(0.4), -8)]
        return ev


NAME = "plugpin"
EPISODE = PlugPin
