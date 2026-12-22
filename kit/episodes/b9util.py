"""Shared pictures for builds 184-186 (the photo finish camera, the phone signal from space, the engine valve): a side-view runner, a
photo-finish camera, the finish-line picture made of slices, a kid, a dog and a cookie jar, a phone mast, a phone seen from the front, a
satellite with an antenna that unfolds, moving waves, an ambulance, a ground patch, a tennis court, a cut-open engine cylinder with its two
valves, a valve in its seat, a cam, a coil spring, a pulley and a belt.  Every function draws at (x, y) with a size s and an alpha a and does
nothing when a is nearly zero, like the helpers of b7util and b8util."""
from v2_base import *  # noqa: F401,F403
from b4util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403

CYAN9, GOLD9, PINK9 = "#7DD3FC", "#FBBF24", "#F472B6"
ORG9, GL9, RL9 = "#FB923C", "#34D399", "#EF4444"
INK9 = "#0B1220"
STEEL9, STEEL9D = "#94A3B8", "#475569"


def _ok9(a, s=1.0):
    return a > 0.01 and s > 0.01


def _path(pts, close=False):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


# ---------------------------------------------------------------------------------------------- the photo finish build
def runner_side(c, x, y, s=1.0, a=1.0, col="#F472B6", t=0.0, face=1, pace=1.0, skin="#E8B48A", lean=0.18):
    """A cartoon runner seen from the side, feet at (x, y), about 150 tall at s = 1, running to the right (face = 1) or left (-1)."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    ph = t * 9.0 * pace
    hip = (0.0, -64.0)
    sh = (14.0 * lean * 5, -112.0)
    def leg(p0, sg):
        th1 = 0.95 * math.sin(ph + sg * 1.57)
        th2 = th1 - 0.95 - 0.55 * math.sin(ph + sg * 1.57 + 0.6)
        k = (p0[0] + 32 * math.sin(th1), p0[1] + 32 * math.cos(th1))
        f = (k[0] + 32 * math.sin(th2), k[1] + 32 * math.cos(th2))
        return k, f
    for sg, shade_ in ((1, 0.78), (-1, 1.0)):
        k, f = leg(hip, sg)
        col_leg = mix("#1F2937", "#000000", 0.0) if sg == 1 else "#273449"
        c.drawPath(_path([hip, k, f]), P("#0B0B0B", 0.45 * a, stroke=17))
        c.drawPath(_path([hip, k, f]), P(col_leg, a, stroke=13))
        c.drawCircle(f[0] + 5, f[1] + 1, 8, P("#E5E7EB", a))
    c.drawRRect(rr(-17, -118, 34, 62, 14), P(col, a))
    c.drawRRect(rr(-17, -118, 34, 62, 14), P("#0B0B0B", 0.4 * a, stroke=3))
    for sg in (-1, 1):
        a1 = 1.1 * math.sin(ph + sg * 1.57 + 3.14)
        el = (sh[0] + 22 * math.sin(a1), sh[1] + 22 * math.cos(a1))
        hd = (el[0] + 20 * math.sin(a1 + 1.4 + 0.5 * sg), el[1] + 20 * math.cos(a1 + 1.4 + 0.5 * sg))
        c.drawPath(_path([sh, el, hd]), P(skin, a, stroke=9))
    c.drawCircle(12, -136, 16, P(skin, a))
    c.drawCircle(12, -136, 16, P("#0B0B0B", 0.4 * a, stroke=2.5))
    c.drawArc(R(-4, -154, 32, 30), 180, 150, False, P("#2B2530", a))
    c.drawCircle(18, -139, 2.4, P("#0B0B0B", a))
    c.restore()


def finish_cam(c, x, y, s=1.0, a=1.0, glow=0.0, ang=0.0):
    """A camera on three legs, lens to the right; (x, y) = the middle of the body; about 230 wide and 260 tall at s = 1."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    for dx in (-52, 0, 52):
        c.drawLine(dx * 0.3, 52, dx * 1.5, 128, P("#0B0B0B", 0.5 * a, stroke=12))
        c.drawLine(dx * 0.3, 52, dx * 1.5, 128, P("#64748B", a, stroke=8))
    c.drawRRect(rr(-84, -52, 168, 104, 20), lin_paint(0, -52, 0, 52, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-84, -52, 168, 104, 20), P(INK9, 0.85 * a, stroke=5))
    c.drawRRect(rr(-52, -72, 66, 26, 9), P("#475569", a))
    c.drawRRect(rr(60, -26, 58, 52, 12), lin_paint(0, -26, 0, 26, ["#94A3B8", "#475569"], None, a))
    c.drawRRect(rr(60, -26, 58, 52, 12), P(INK9, 0.8 * a, stroke=4))
    c.drawCircle(-52, -22, 7, P("#EF4444", a))
    c.drawRRect(rr(112, -44, 16, 88, 6), P("#CBD5E1", a))
    c.drawRRect(rr(112, -44, 16, 88, 6), P(INK9, 0.8 * a, stroke=3))
    c.drawRect(R(118, -40, 4, 80), P("#0B1220", a))
    if glow > 0.01:
        c.drawRect(R(118, -40, 4, 80), P("#FFFFFF", glow * a))
        add_glow(c, 120, 0, 60 + 40 * glow, "#7DD3FC", 0.55 * glow * a)
    c.restore()


_PHOTO_TORSOS = (  # (centre as a fraction of the width, width fraction, lane, colour, arm reaches ahead)
    (0.40, 0.095, 0, "#F472B6", 0.045),
    (0.50, 0.105, 1, "#7DD3FC", 0.04),
    (0.61, 0.09, 2, "#FBBF24", 0.0),
)


def photo_scene(c, x0, y0, w, h, a=1.0, u=1.0, step=0.0, ink=3.0, order=None, hot=None, ticks=0.0, glow_x=None, border=True):
    """The finish-line picture: three lanes, the standing lines turned into long streaks, and three runners that appear wide or narrow
    along the time axis (left to right).  x0, y0 = top left, w x h.  u 0..1 draws the picture up to that share of its width.
    step > 0 keeps only a thin slice of every `step` pixels (a camera that takes too few slices).  hot = the lane index to light.
    ticks 0..1 draws the time ruler under the picture.  glow_x = x of a bright line (the slit) or None."""
    if not _ok9(a):
        return
    if border:
        c.drawRRect(rr(x0 - 16, y0 - 16, w + 32, h + 32 + (46 if ticks > 0.01 else 0), 14), P("#F8FAFC", a))
        c.drawRRect(rr(x0 - 16, y0 - 16, w + 32, h + 32 + (46 if ticks > 0.01 else 0), 14), P(INK9, 0.85 * a, stroke=4))
    c.save()
    c.clipRect(R(x0, y0, w, h))
    c.drawRect(R(x0, y0, w, h), P("#0B1220", a))
    ux = x0 + w * clamp(u)
    c.save()
    if step > 1.0:
        path = skia.Path()
        xx = x0
        while xx < ux:
            path.addRect(R(xx, y0, min(7.0, ux - xx), h))
            xx += step
        c.clipPath(path, doAntiAlias=False)
    else:
        c.clipRect(R(x0, y0, max(0.0, ux - x0), h))
    lh = h / 3.0
    for i in range(3):
        c.drawRect(R(x0, y0 + i * lh, w, lh), lin_paint(0, y0 + i * lh, 0, y0 + (i + 1) * lh, ["#B45F3C", "#9A4B2E"], None, a))
    for k in range(1, 3):                                                         # the standing lane lines: long streaks
        c.drawRect(R(x0, y0 + k * lh - 3, w, 6), P("#F8FAFC", 0.9 * a))
    c.drawRect(R(x0, y0 + 3, w, 4), P("#F8FAFC", 0.55 * a))
    c.drawRect(R(x0, y0 + h - 7, w, 4), P("#F8FAFC", 0.55 * a))
    for fx_, fw, lane, col, arm in _PHOTO_TORSOS:
        cx = x0 + fx_ * w
        ww = fw * w
        top = y0 + lane * lh
        k_hot = 1.0 if hot == lane else 0.0
        body_h = lh * 0.7
        by = top + lh * 0.30
        c.drawRRect(rr(cx - ww / 2, by, ww, body_h, ww * 0.35), P(col, a))
        c.drawRRect(rr(cx - ww / 2, by, ww, body_h, ww * 0.35), P(INK9, 0.55 * a, stroke=ink))
        c.drawOval(R(cx - ww * 0.26, top + lh * 0.04, ww * 0.52, lh * 0.30), P("#E8B48A", a))
        if arm > 0:
            c.drawRRect(rr(cx - ww / 2 - arm * w, by + body_h * 0.18, arm * w + ww * 0.3, lh * 0.14, lh * 0.07), P("#E8B48A", a))
        if k_hot:
            c.drawRRect(rr(cx - ww / 2 - 8, by - 8, ww + 16, body_h + 16, ww * 0.4), P("#FFFFFF", 0.95 * a, stroke=5))
    c.restore()
    if glow_x is not None:
        c.drawRect(R(glow_x - 2, y0, 4, h), P("#FFFFFF", 0.95 * a))
        add_glow(c, glow_x, y0 + h / 2, 90, "#7DD3FC", 0.4 * a)
    c.restore()
    if step <= 1.0 and u < 0.999 and u > 0.002:
        c.drawRect(R(ux - 2, y0 - 6, 4, h + 12), P("#FFFFFF", 0.95 * a))
        add_glow(c, ux, y0 + h / 2, 70, "#7DD3FC", 0.35 * a)
    if ticks > 0.01:
        ty = y0 + h + 14
        n = 9
        for i in range(n):
            xx = x0 + 14 + (w - 28) * i / (n - 1)
            c.drawLine(xx, ty, xx, ty + (22 if i % 2 == 0 else 14), P(INK9, 0.85 * a * ticks, stroke=3))
        arrow(c, x0 + 20, ty + 36, x0 + w - 20, ty + 36, "#0B1220", 0.85 * a * ticks, w=4, head=12)


def kid_dog_cookie(c, kind, x, y, s=1.0, a=1.0, t=0.0, run=0.0):
    """kind = "dog" (feet at y, about 90 tall at s = 1, running right), "kid" (a small runner), or "jar" (a cookie jar, (x, y) = its base)."""
    if not _ok9(a, s):
        return
    if kind == "kid":
        runner_side(c, x, y, 0.62 * s, a, col="#60A5FA", t=t, pace=1.2 * run)
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if kind == "dog":
        body = "#C98A4B"
        sw = math.sin(t * 16.0) * 16.0 * run
        for dx, ph in ((-34, 0.0), (-22, 3.1), (26, 1.6), (36, 4.6)):
            c.drawLine(dx, -34, dx + sw * math.sin(ph + 1.0), 0, P("#7A4A22", a, stroke=11))
        c.drawOval(R(-52, -76, 112, 56), P(body, a))
        c.drawOval(R(-52, -76, 112, 56), P("#0B0B0B", 0.35 * a, stroke=3))
        c.drawPath(_path([(-50, -62), (-76, -86 - 6 * math.sin(t * 20.0 * run)), (-66, -56)], True), P(body, a))
        c.drawCircle(70, -78, 24, P(body, a))
        c.drawCircle(70, -78, 24, P("#0B0B0B", 0.35 * a, stroke=3))
        c.drawOval(R(82, -78, 34, 22), P("#E7B98A", a))
        c.drawCircle(113, -72, 5.5, P("#0B0B0B", a))
        c.drawOval(R(52, -108, 22, 38), P("#7A4A22", a))
        c.drawCircle(76, -86, 4, P("#0B0B0B", a))
        if run > 0.3:
            c.drawOval(R(94, -58, 14, 20), P("#F87171", a))
    else:
        c.drawRRect(rr(-52, -118, 104, 118, 28), P("#BAE6FD", 0.55 * a))
        c.drawRRect(rr(-52, -118, 104, 118, 28), P("#E0F2FE", 0.85 * a, stroke=5))
        for cx_, cy_ in ((-22, -24), (18, -30), (-4, -60), (24, -72), (-26, -86)):
            c.drawCircle(cx_, cy_, 17, P("#B7742F", a))
            for dx, dy in ((-6, -4), (5, 3), (2, -9)):
                c.drawCircle(cx_ + dx, cy_ + dy, 2.8, P("#3B2210", a))
        c.drawRRect(rr(-58, -140, 116, 28, 12), P("#F472B6", a))
        c.drawCircle(0, -150, 9, P("#FBBF24", a))
    c.restore()


def phone_mast(c, x, y, s=1.0, a=1.0, t=0.0, arcs=1.0):
    """A phone mast (lattice tower with three little antennas), (x, y) = its foot; about 150 wide and 420 tall at s = 1."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sg in (-1, 1):
        c.drawLine(sg * 62, 0, sg * 8, -380, P("#CBD5E1", a, stroke=9))
    for i in range(9):
        yy = -i * 42
        xx = 62 - 54 * (-yy) / 380.0
        c.drawLine(-xx, yy, xx, yy, P("#94A3B8", a, stroke=5))
        if i < 8:
            yy2 = -(i + 1) * 42
            xx2 = 62 - 54 * (-yy2) / 380.0
            c.drawLine(-xx, yy, xx2, yy2, P("#94A3B8", 0.8 * a, stroke=4))
            c.drawLine(xx, yy, -xx2, yy2, P("#94A3B8", 0.8 * a, stroke=4))
    for dx in (-26, 0, 26):
        c.drawRRect(rr(dx - 8, -450, 16, 78, 6), P("#E2E8F0", a))
        c.drawRRect(rr(dx - 8, -450, 16, 78, 6), P(INK9, 0.7 * a, stroke=2.5))
    c.drawCircle(0, -462, 7 + 2 * math.sin(t * 6), P("#EF4444", a))
    if arcs > 0.01:
        for i in range(3):
            u = (t * 0.8 + i * 0.33) % 1.0
            c.drawCircle(0, -420, 40 + 150 * u, P("#7DD3FC", 0.65 * (1 - u) * a * arcs, stroke=6))
    c.restore()


# ---------------------------------------------------------------------------------------------- the phone-from-space build
def phone_front(c, x, y, s=1.0, a=1.0, bars=0, glow=0.0, ang=0.0, nox=1.0):
    """A phone seen from the front, (x, y) = the middle; 190 wide and 370 tall at s = 1.  bars 0..4 filled signal bars; with 0 bars a
    red cross shows next to them (nox 0..1 fades it)."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-95, -185, 190, 370, 34), lin_paint(0, -185, 0, 185, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-95, -185, 190, 370, 34), P("#CBD5E1", 0.85 * a, stroke=4))
    c.drawRRect(rr(-80, -168, 160, 336, 22), lin_paint(0, -168, 0, 168, ["#2B5FA8", "#17386B"], None, a))
    c.drawRRect(rr(-24, -176, 48, 8, 4), P("#0B1220", a))
    for i in range(4):
        bh = 12 + 9 * i
        on = i < bars
        c.drawRRect(rr(-66 + 14 * i, -140 + (33 - bh), 9, bh, 3), P("#F8FAFC" if on else "#7C8BA1", a))
    if bars == 0 and nox > 0.01:
        for sg in (-1, 1):
            c.drawLine(-6 + sg * 10, -128 - 10, -6 - sg * 10, -128 + 10, P("#EF4444", a * nox, stroke=6))
    if glow > 0.01:
        add_glow(c, 0, 0, 220, "#7DD3FC", 0.35 * glow * a)
    c.restore()


def sat_icon(c, x, y, s=1.0, a=1.0, ang=0.0, open_k=1.0, glow=0.0, t=0.0):
    """A satellite: a gold box, two dark solar wings and a big antenna panel under it that unfolds (open_k 0 folded .. 1 open);
    (x, y) = the middle of the box; 340 wide and 190 tall at s = 1 when open."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    for sg in (-1, 1):
        c.drawLine(sg * 40, 0, sg * 68, 0, P("#94A3B8", a, stroke=6))
        c.save()
        c.translate(sg * 68, 0)
        c.drawRRect(rr(0 if sg > 0 else -118, -26, 118, 52, 4), P("#1E3A8A", a))
        for i in range(1, 4):
            xx = (118 * i / 4.0) * sg
            c.drawLine(xx, -26, xx, 26, P("#60A5FA", 0.7 * a, stroke=2.5))
        c.drawLine(0 if sg > 0 else -118, 0, 118 if sg > 0 else 0, 0, P("#60A5FA", 0.7 * a, stroke=2.5))
        c.drawRRect(rr(0 if sg > 0 else -118, -26, 118, 52, 4), P(INK9, 0.8 * a, stroke=3))
        c.restore()
    c.drawRRect(rr(-40, -36, 80, 72, 10), lin_paint(0, -36, 0, 36, ["#FDE68A", "#D97706"], None, a))
    c.drawRRect(rr(-40, -36, 80, 72, 10), P(INK9, 0.8 * a, stroke=4))
    c.drawCircle(0, -4, 11, P("#0B1220", 0.7 * a))
    if open_k > 0.01:
        wd = 30 + 260 * e_out(clamp(open_k))
        hd = 14 + 88 * e_out(clamp(open_k))
        c.drawLine(0, 36, 0, 36 + 12, P("#94A3B8", a, stroke=7))
        c.save()
        c.translate(0, 48)
        c.drawRRect(rr(-wd / 2, 0, wd, hd, 6), lin_paint(0, 0, 0, hd, ["#E2E8F0", "#94A3B8"], None, a))
        n = max(1, int(wd / 40))
        for i in range(1, n):
            xx = -wd / 2 + wd * i / n
            c.drawLine(xx, 0, xx, hd, P("#64748B", 0.75 * a, stroke=2.5))
        for i in range(1, 3):
            c.drawLine(-wd / 2, hd * i / 3, wd / 2, hd * i / 3, P("#64748B", 0.75 * a, stroke=2.5))
        c.drawRRect(rr(-wd / 2, 0, wd, hd, 6), P(INK9, 0.85 * a, stroke=4))
        c.restore()
    if glow > 0.01:
        add_glow(c, 0, 40, 200, "#7DD3FC", 0.4 * glow * a)
    c.restore()


def doppler_waves(c, x, y, t, a=1.0, v=0.45, n=7, period=0.5, speed=240.0, col="#7DD3FC", dirn=1, w=6):
    """Rings left behind by a source that moves to the right (dirn = 1) or left, drawn around (x, y) = the source now: they bunch up in
    front of it and spread out behind it."""
    if a <= 0.01:
        return
    for k in range(n):
        age = (k + (t / period) % 1.0) * period
        r = age * speed
        cx = x - dirn * v * speed * age
        fade = clamp(1.0 - age / (n * period))
        c.drawCircle(cx, y, max(2.0, r), P(col, 0.85 * a * fade, stroke=w))


def ambulance_icon(c, x, y, s=1.0, a=1.0, t=0.0):
    """A small ambulance facing right, (x, y) = the middle of its base; 230 wide and 130 tall at s = 1."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-115, -100, 160, 90, 12), P("#F8FAFC", a))
    c.drawPath(_path([(45, -100), (88, -100), (115, -58), (115, -10), (45, -10)], True), P("#E2E8F0", a))
    c.drawPath(_path([(58, -90), (86, -90), (104, -60), (58, -60)], True), P("#7DD3FC", a))
    c.drawRRect(rr(-115, -50, 230, 14, 4), P("#EF4444", a))
    c.drawRect(R(-72, -92, 16, 46), P("#EF4444", a))
    c.drawRect(R(-87, -77, 46, 16), P("#EF4444", a))
    on = (math.sin(t * 14.0) > 0)
    c.drawRRect(rr(-30, -112, 36, 14, 5), P("#EF4444" if on else "#7DD3FC", a))
    add_glow(c, -12, -105, 46, "#EF4444" if on else "#7DD3FC", 0.55 * a)
    for wx in (-62, 70):
        c.drawCircle(wx, -4, 19, P("#0F172A", a))
        c.drawCircle(wx, -4, 8, P("#94A3B8", a))
    c.restore()


def ground_patch(c, x, y, w, a=1.0, glow=0.0, t=0.0, dots=True):
    """A patch of ground seen at a slant: a flat green-brown ellipse with a dashed edge and a few small houses; (x, y) = its middle."""
    if not _ok9(a, w):
        return
    h = w * 0.26
    c.drawOval(R(x - w / 2, y - h / 2, w, h), lin_paint(0, y - h / 2, 0, y + h / 2, ["#65A30D", "#3F6212"], None, a))
    c.drawOval(R(x - w / 2, y - h / 2, w, h), P("#D9F99D", 0.8 * a, stroke=4))
    if dots:
        for dx, dy in ((-0.28, -0.1), (-0.08, 0.16), (0.12, -0.14), (0.3, 0.1), (0.02, -0.02)):
            px, py = x + dx * w, y + dy * h
            c.drawRect(R(px - 9, py - 11, 18, 14), P("#F8FAFC", a))
            c.drawPath(_path([(px - 12, py - 11), (px, py - 22), (px + 12, py - 11)], True), P("#EF4444", a))
    if glow > 0.01:
        add_glow(c, x, y, w * 0.55, "#7DD3FC", 0.45 * glow * a)
        c.drawOval(R(x - w / 2, y - h / 2, w, h), P("#7DD3FC", 0.95 * glow * a, stroke=6))


def tennis_court(c, x, y, w, a=1.0):
    """A tennis court seen from above (w wide, 0.46 w tall), (x, y) = its middle."""
    if not _ok9(a, w):
        return
    h = w * 0.46
    c.drawRect(R(x - w / 2, y - h / 2, w, h), P("#2F7D4F", a))
    for r_ in (R(x - w / 2 + 6, y - h / 2 + 6, w - 12, h - 12), R(x - w * 0.36, y - h / 2 + 6, w * 0.72, h - 12)):
        c.drawRect(r_, P("#F8FAFC", a, stroke=2.5))
    c.drawLine(x, y - h / 2 + 4, x, y + h / 2 - 4, P("#F8FAFC", a, stroke=3))
    c.drawLine(x - w * 0.36, y, x + w * 0.36, y, P("#F8FAFC", a, stroke=2.5))
    c.drawRect(R(x - w / 2, y - h / 2, w, h), P(INK9, 0.7 * a, stroke=3))


def beam(c, x0, y0, x1, y1, w1, a=1.0, col="#7DD3FC", t=0.0):
    """A beam: a thin point at (x0, y0) that widens to w1 at (x1, y1)."""
    if a <= 0.01:
        return
    dx, dy = x1 - x0, y1 - y0
    d = max(1.0, math.hypot(dx, dy))
    nx, ny = -dy / d, dx / d
    pts = [(x0, y0), (x1 + nx * w1 / 2, y1 + ny * w1 / 2), (x1 - nx * w1 / 2, y1 - ny * w1 / 2)]
    c.drawPath(_path(pts, True), lin_paint(x0, y0, x1, y1, [(col, 0.75 * a), (col, 0.22 * a)], None, 1.0))
    c.drawPath(_path(pts, True), P(mix(col, "#FFFFFF", 0.3), 0.7 * a, stroke=3))
    if t:
        for i in range(3):
            u = (t * 0.9 + i / 3.0) % 1.0
            c.drawCircle(lerp(x0, x1, u), lerp(y0, y1, u), 5 + 5 * u, P("#FFFFFF", 0.8 * a * (1 - u)))


# ---------------------------------------------------------------------------------------------- the engine valve build
def coil_v(c, x, y0, y1, w=44, turns=6, a=1.0, col="#CBD5E1", lw=8):
    """A vertical coil spring from y0 (top) to y1 (bottom) centred on x."""
    if a <= 0.01 or abs(y1 - y0) < 6:
        return
    n = turns * 2
    pts = [(x, y0)]
    for i in range(n):
        u = (i + 0.5) / n
        pts.append((x + (-w / 2 if i % 2 == 0 else w / 2), lerp(y0, y1, u)))
    pts.append((x, y1))
    p = _path(pts)
    c.drawPath(p, P("#0B0B0B", 0.5 * a, stroke=lw + 5))
    c.drawPath(p, P(col, a, stroke=lw))
    c.drawPath(_path([(px - 2, py) for px, py in pts]), P("#FFFFFF", 0.3 * a, stroke=lw * 0.3))


def valve_icon(c, x, y, s=1.0, a=1.0, lift=0.0, seat=True, glow=0.0, col="#FBBF24", cap=False):
    """One valve (a plug on a long stem) standing in its seat, (x, y) = the middle of the seat opening; the plug is 96 wide, the stem
    runs up 230.  lift 0..1 lowers the plug into the chamber (it opens) by up to 54 px."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    d = 54.0 * clamp(lift)
    if seat:
        for sg in (-1, 1):
            c.drawPath(_path([(sg * 44, -16), (sg * 78, -16), (sg * 78, 22), (sg * 44, 22), (sg * 36, 6)], True), P("#64748B", a))
            c.drawPath(_path([(sg * 44, -16), (sg * 78, -16), (sg * 78, 22), (sg * 44, 22), (sg * 36, 6)], True), P(INK9, 0.7 * a, stroke=3))
    c.drawRRect(rr(-9, -230 + d, 18, 232, 6), lin_paint(-9, 0, 9, 0, ["#E2E8F0", "#94A3B8"], None, a))
    if cap:
        c.drawRRect(rr(-24, -240 + d, 48, 14, 6), P("#CBD5E1", a))
        c.drawRRect(rr(-24, -240 + d, 48, 14, 6), P(INK9, 0.8 * a, stroke=3))
    c.drawPath(_path([(-48, 8 + d), (48, 8 + d), (36, -10 + d), (-36, -10 + d)], True), lin_paint(0, -10 + d, 0, 8 + d, [mix(col, "#FFFFFF", 0.4), col], None, a))
    c.drawPath(_path([(-48, 8 + d), (48, 8 + d), (36, -10 + d), (-36, -10 + d)], True), P(INK9, 0.8 * a, stroke=3.5))
    c.drawRRect(rr(-48, 4 + d, 96, 12, 5), P(mix(col, "#B45309", 0.5), a))
    c.drawRRect(rr(-48, 4 + d, 96, 12, 5), P(INK9, 0.7 * a, stroke=3))
    if glow > 0.01:
        add_glow(c, 0, 8 + d, 90, "#FDE68A", 0.5 * glow * a)
    c.restore()


def cam_rho(theta, r0=36.0, r1=64.0):
    """Radius of an egg-shaped cam at angle theta (0 = the lobe's tip)."""
    k = max(0.0, math.cos(theta)) ** 3
    return r0 + (r1 - r0) * k


def cam_icon(c, x, y, ang=0.0, a=1.0, s=1.0, col="#F472B6", r0=36.0, r1=64.0, shaft=True):
    """An egg-shaped cam on a shaft, (x, y) = the shaft; ang (degrees) turns it; the lobe tip points down at ang = 0."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(ang)
    pts = []
    for i in range(72):
        th = math.radians(5 * i)
        rho = cam_rho(th, r0, r1)
        pts.append((rho * math.sin(th), rho * math.cos(th)))
    c.drawPath(_path(pts, True), lin_paint(-r1, -r1, r1, r1, [mix(col, "#FFFFFF", 0.3), mix(col, "#000000", 0.25)], None, a))
    c.drawPath(_path(pts, True), P(INK9, 0.85 * a, stroke=4))
    c.drawCircle(0, 0, 13, P("#E2E8F0", a))
    c.drawCircle(0, 0, 13, P(INK9, 0.8 * a, stroke=3))
    c.drawCircle(0, 0, 4, P(INK9, a))
    c.restore()


def _along(pts, u):
    """The point a share u (0..1) of the way along the polyline pts."""
    ls = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    d = clamp(u) * sum(ls)
    for i, l_ in enumerate(ls):
        if d <= l_ or i == len(ls) - 1:
            k = d / max(l_, 1e-6)
            return (lerp(pts[i][0], pts[i + 1][0], min(k, 1.0)), lerp(pts[i][1], pts[i + 1][1], min(k, 1.0)))
        d -= l_
    return pts[-1]


_PORT_IN = [(-260, -150), (-215, -128), (-66, -92), (-66, 0), (-66, 96)]
_PORT_OUT = [(66, 96), (66, 0), (66, -92), (215, -128), (260, -150)]


def cyl_cut(c, x, y, s=1.0, a=1.0, piston=0.5, v_in=0.0, v_ex=0.0, fill=None, fill_k=0.0, burn=0.0, t=0.0, flow_in=0.0, flow_out=0.0,
            rod=True, ports=True, plugs=True):
    """A cut-open engine cylinder; (x, y) = the middle of the roof line.  About 330 wide at s = 1: a steel head above the roof (190 tall)
    with an air channel on the left and a smoke channel on the right, each closed by a plug (valve) whose stem comes up through the
    head, and a bore 250 wide and 330 deep with a piston (piston 0 = top .. 1 = bottom).  v_in / v_ex 0..1 lower the left (air) and
    right (smoke) plug into the chamber.  fill = a colour that fills the chamber above the piston (strength fill_k); burn lights it.
    ports=False gives a solid roof; plugs=False leaves the two openings empty."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bw, bot, hh = 250, 330, 190
    head = rr(-bw / 2 - 40, -hh, bw + 80, hh, 14)
    c.drawRRect(head, lin_paint(0, -hh, 0, 0, ["#64748B", "#475569"], None, a))
    if ports:
        c.save()
        c.clipRRect(head, doAntiAlias=True)
        for sg, col in ((-1, "#1E3A5F"), (1, "#3F3F46")):
            ch = _path([(sg * 270, -150), (sg * 215, -128), (sg * 66, -92), (sg * 66, 0)])
            c.drawPath(ch, P("#0B1220", 0.9 * a, stroke=62))
            c.drawPath(ch, P(col, 0.97 * a, stroke=50))
        c.restore()
    c.drawRRect(head, P(INK9, 0.85 * a, stroke=4))
    c.drawRect(R(-bw / 2 - 26, 0, 26, bot), lin_paint(-bw / 2 - 26, 0, -bw / 2, 0, ["#475569", "#64748B"], None, a))
    c.drawRect(R(bw / 2, 0, 26, bot), lin_paint(bw / 2, 0, bw / 2 + 26, 0, ["#64748B", "#475569"], None, a))
    c.drawRect(R(-bw / 2, 0, bw, bot), P("#0B1220", 0.85 * a))
    py = lerp(40, 250, piston)
    if fill is not None and fill_k > 0.01:
        c.drawRect(R(-bw / 2, 0, bw, py), P(fill, 0.5 * fill_k * a))
    if burn > 0.01:
        c.drawRect(R(-bw / 2, 0, bw, py), rad_paint(0, 20, 200, [("#FFF7ED", 0.95), ("#FB923C", 0.8), ("#DC2626", 0.0)], None, burn * a))
        add_glow(c, 0, 40, 170, "#FB923C", 0.6 * burn * a)
    if rod:
        c.drawRRect(rr(-20, py + 56, 40, bot - py - 20, 8), P("#94A3B8", a))
    c.drawRRect(rr(-bw / 2, py, bw, 62, 12), lin_paint(0, py, 0, py + 62, ["#CBD5E1", "#64748B"], None, a))
    for k in (14, 28):
        c.drawRect(R(-bw / 2, py + k, bw, 4), P(INK9, 0.55 * a))
    c.drawRRect(rr(-bw / 2, py, bw, 62, 12), P(INK9, 0.85 * a, stroke=4))
    if ports and plugs:
        for sg, lift in ((-1, v_in), (1, v_ex)):
            c.save()
            c.translate(sg * 66, 0)
            valve_icon(c, 0, 0, 0.9, a, lift=lift, seat=False, cap=True)
            c.restore()
    if ports and flow_in > 0.01:
        for i in range(4):
            u = (t * 0.55 + i / 4.0) % 1.0
            px_, py_ = _along(_PORT_IN, u)
            c.drawCircle(px_, py_, 10, P("#7DD3FC", 0.9 * flow_in * a * (1.0 - 0.3 * u)))
    if ports and flow_out > 0.01:
        for i in range(4):
            u = (t * 0.55 + i / 4.0) % 1.0
            px_, py_ = _along(_PORT_OUT, u)
            c.drawCircle(px_, py_, 9 + 9 * u, P("#9CA3AF", 0.9 * flow_out * a * (1.0 - 0.5 * u)))
    c.restore()


def cam_low(ang, r0=36.0, r1=64.0):
    """How far below its shaft the egg-shaped cam reaches when turned ang degrees (a flat follower under it rides on this)."""
    a_ = math.radians(ang)
    return max(cam_rho(math.radians(3 * i), r0, r1) * math.cos(math.radians(3 * i) - a_) for i in range(120))


# ---------------------------------------------------------------------------------------------- small shared pictures
def planet(c, x, y, r, a=1.0, col="#2563EB"):
    """A round planet with a thin bright rim of air."""
    if not _ok9(a, r):
        return
    c.drawCircle(x, y, r, rad_paint(x - r * 0.35, y - r * 0.4, r * 1.5, [mix(col, "#FFFFFF", 0.25), col, mix(col, "#000000", 0.55)], None, a))
    c.drawCircle(x, y, r, P("#BAE6FD", 0.8 * a, stroke=5))
    add_glow(c, x, y, r * 1.12, "#38BDF8", 0.18 * a)


def sine_line(c, x0, y0, w, amp, cycles, a=1.0, col="#7DD3FC", lw=7.0, phase=0.0):
    """A sine wave from x0 to x0 + w centred on y0."""
    if a <= 0.01:
        return
    n = 90
    pts = [(x0 + w * i / n, y0 - amp * math.sin(phase + 2 * math.pi * cycles * i / n)) for i in range(n + 1)]
    c.drawPath(_path(pts), P("#0B0B0B", 0.4 * a, stroke=lw + 4))
    c.drawPath(_path(pts), P(col, a, stroke=lw))


def person_phone(c, x, y, s=1.0, a=1.0, t=0.0, up=1.0, col="#60A5FA"):
    """A standing person (feet at (x, y), about 300 tall) who holds a phone up in the right hand."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-16, 16):
        c.drawLine(dx, -110, dx * 1.3, 0, P("#0B0B0B", 0.5 * a, stroke=25))
        c.drawLine(dx, -110, dx * 1.3, 0, P("#64748B", a, stroke=20))
    c.drawRRect(rr(-38, -232, 76, 130, 26), P(col, a))
    c.drawRRect(rr(-38, -232, 76, 130, 26), P("#0B0B0B", 0.4 * a, stroke=3))
    c.drawLine(-34, -214, -52, -130, P("#E8B48A", a, stroke=15))
    hx, hy = lerp(52, 70, up), lerp(-120, -330, up)
    c.drawLine(30, -214, hx, hy, P("#E8B48A", a, stroke=15))
    c.drawCircle(0, -266, 32, P("#E8B48A", a))
    c.drawCircle(0, -266, 32, P("#0B0B0B", 0.4 * a, stroke=3))
    c.drawArc(R(-34, -304, 68, 52), 180, 180, False, P("#2B2530", a))
    c.drawCircle(12, -268, 3.2, P("#0B0B0B", a))
    c.drawCircle(-6, -268, 3.2, P("#0B0B0B", a))
    phone_front(c, hx + 6, hy - 30, 0.2, a, bars=int(1 + 3 * (0.5 + 0.5 * math.sin(t * 3.0))))
    c.restore()


def face_puff(c, x, y, r, puff=0.0, a=1.0, t=0.0, col="#E8B48A", hair="#2B2530", look=0.0):
    """A round face with a held breath: puff 0..1 swells the cheeks, opens the eyes wide and squeezes the mouth shut."""
    if not _ok9(a, r):
        return
    k = clamp(puff)
    c.drawCircle(x, y, r, P(col, a))
    c.drawCircle(x, y, r, P("#0B0B0B", 0.4 * a, stroke=3))
    c.drawArc(R(x - r * 1.02, y - r * 1.12, r * 2.04, r * 1.5), 180, 180, False, P(hair, a))
    for sg in (-1, 1):
        c.drawCircle(x + sg * r * 0.56, y + r * 0.30, r * 0.40 * k, P(mix(col, "#F472B6", 0.3), a))
        c.drawCircle(x + sg * r * 0.56, y + r * 0.30, r * 0.40 * k, P("#0B0B0B", 0.35 * a, stroke=2.5))
        ex = x + sg * r * 0.38
        c.drawCircle(ex, y - r * 0.12, r * (0.11 + 0.05 * k), P("#F8FAFC", a))
        c.drawCircle(ex, y - r * 0.12, r * (0.11 + 0.05 * k), P("#0B0B0B", 0.7 * a, stroke=2))
        c.drawCircle(ex + look * r * 0.04, y - r * 0.12, r * 0.06, P("#0B0B0B", a))
        c.drawLine(ex - r * 0.14, y - r * (0.34 + 0.08 * k), ex + r * 0.14, y - r * (0.38 + 0.1 * k), P("#2B2530", a, stroke=max(3.0, r * 0.06)))
    c.drawLine(x - r * 0.15, y + r * 0.42, x + r * 0.15, y + r * 0.42, P("#7C2D12", a, stroke=max(3.0, r * 0.07)))


def shutter_gate(c, x, y, s=1.0, a=1.0, open_k=0.0, alarm=0.0, t=0.0):
    """A shop's rolling security gate; (x, y) = the middle of the foot line.  open_k 0 closed .. 1 rolled up; 380 wide, 430 tall at s = 1."""
    if not _ok9(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-190, -430, 380, 430, 10), P("#0F172A", a))
    drop = (1.0 - clamp(open_k)) * 376
    if drop > 2:
        c.save()
        c.clipRect(R(-176, -376, 352, 376))
        n = 14
        for i in range(n):
            yy = -376 + drop - 28 * (i + 1)
            if yy < -376 - 28:
                break
            c.drawRect(R(-176, yy, 352, 27), lin_paint(0, yy, 0, yy + 27, ["#CBD5E1", "#64748B"], None, a))
            c.drawLine(-176, yy + 27, 176, yy + 27, P(INK9, 0.7 * a, stroke=2.5))
        c.drawRRect(rr(-176, -376 + drop - 6, 352, 14, 5), P("#FBBF24", a))
        c.restore()
    c.drawRRect(rr(-200, -430, 400, 62, 14), lin_paint(0, -430, 0, -368, ["#94A3B8", "#475569"], None, a))
    c.drawRRect(rr(-200, -430, 400, 62, 14), P(INK9, 0.85 * a, stroke=4))
    for sg in (-1, 1):
        c.drawRect(R(sg * 190 - (0 if sg > 0 else 14), -368, 14, 368), P("#64748B", a))
    bx, by = 150, -470
    c.drawArc(R(bx - 30, by - 30, 60, 52), 180, 180, False, P("#FBBF24", a))
    c.drawRect(R(bx - 30, by - 4, 60, 12), P("#FBBF24", a))
    c.drawCircle(bx, by + 14, 7, P("#FBBF24", a))
    if alarm > 0.01:
        for i in range(3):
            u = (t * 1.6 + i / 3.0) % 1.0
            c.drawCircle(bx, by - 6, 40 + 80 * u, P("#EF4444", 0.8 * (1 - u) * alarm * a, stroke=6))
    c.restore()


def pulley(c, x, y, r, ang=0.0, a=1.0, col="#94A3B8", teeth=0, mark=True):
    """A pulley (or a gear when teeth > 0) with spokes and a bright mark that shows its turns; ang in degrees."""
    if not _ok9(a, r):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    if teeth > 0:
        pts = []
        for i in range(teeth * 4):
            th = 2 * math.pi * i / (teeth * 4)
            rr_ = r + (9 if i % 4 in (0, 1) else 0)
            pts.append((rr_ * math.cos(th), rr_ * math.sin(th)))
        c.drawPath(_path(pts, True), P(col, a))
        c.drawPath(_path(pts, True), P(INK9, 0.8 * a, stroke=3.5))
    else:
        c.drawCircle(0, 0, r, lin_paint(-r, -r, r, r, [mix(col, "#FFFFFF", 0.3), mix(col, "#000000", 0.3)], None, a))
        c.drawCircle(0, 0, r, P(INK9, 0.85 * a, stroke=4.5))
    c.drawCircle(0, 0, r * 0.72, P("#0B1220", 0.45 * a))
    for i in range(4):
        th = math.pi * i / 4
        c.drawLine(-r * 0.7 * math.cos(th), -r * 0.7 * math.sin(th), r * 0.7 * math.cos(th), r * 0.7 * math.sin(th), P(col, a, stroke=7))
    c.drawCircle(0, 0, r * 0.2, P("#E2E8F0", a))
    if mark:
        c.drawCircle(0, -r * 0.88, max(4.0, r * 0.1), P("#FBBF24", a))
    c.restore()


def belt(c, x1, y1, r1, x2, y2, r2, a=1.0, t=0.0, col="#1F2937", speed=0.0):
    """A belt around two circles (the outer tangents and the arcs); small bright ticks run along it when speed != 0."""
    if a <= 0.01:
        return
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    base = math.atan2(dy, dx)
    phi = math.acos(clamp((r1 - r2) / d, -1.0, 1.0))
    pts = []
    for i in range(0, 37):                                   # around circle 1, the far side
        th = base + phi + (2 * math.pi - 2 * phi) * i / 36.0
        pts.append((x1 + r1 * math.cos(th), y1 + r1 * math.sin(th)))
    for i in range(0, 37):                                   # around circle 2, the near side
        th = base - phi + 2 * phi * i / 36.0
        pts.append((x2 + r2 * math.cos(th), y2 + r2 * math.sin(th)))
    p = _path(pts, True)
    c.drawPath(p, P("#0B0B0B", 0.5 * a, stroke=17))
    c.drawPath(p, P(col, a, stroke=12))
    if speed:
        n = len(pts)
        for k in range(18):
            u = ((k / 18.0) + t * speed) % 1.0
            px, py = pts[int(u * (n - 1))]
            c.drawCircle(px, py, 3.4, P("#E2E8F0", 0.85 * a))
