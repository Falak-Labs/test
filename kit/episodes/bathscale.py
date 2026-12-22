"""Episode 147 - how a bathroom scale turns a bend into a number (four small metal bars bend under your feet; a thin metal strip
on each bar changes how electricity flows when it stretches; four strips form a bridge that makes a small voltage when your
weight throws it off balance; a chip reads the voltage and shows it as a number; old scales had levers that cut your weight to
a twelfth so a small spring could carry it, and the spring turned a dial - the researched entry in higgsfield/ideas.md).
v2 look, look-3 finish.  No faces, no brand.

Sets: side (hook: four bars bend as feet step on the slab; break1: a bent bar is not a number), gauge (fix1: the strain strip,
relaxed and stretched; break2: a tiny change on a ruler), bridge (fix2: four strips make a diamond, your weight unbalances it;
break3: a voltage is not your weight), chip (fix3: the chip reads the voltage and shows a number), old (break4: a dial scale
with no chip and no power; fix4: levers cut the weight to a twelfth, a spring turns a dial), show (cta, reveal, stat: the
scale seen from above with its bars, strips and chip; closer: feet and the number for the cover; tag: holding your breath).
"""
from v2_base import *  # noqa: F401,F403

STEEL = ["#CBD5E3", "#8E9BB3", "#4A566E"]
COPPER, HOTC = "#F2A63B", "#FF6A3D"
CYAN, VOLT, BLUE = "#38BDF8", "#FDE047", "#60A5FA"
GLASSC = ["#FFFFFF", "#DCE6F5", "#AFC0DA"]


# ---------------------------------------------------------------------------------------------- small helpers
def foot(c, col="#0B1030"):
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [col, "#05070F"]))


def layer(c, a):
    """save() plus, when a < 1, a transparency layer: always close with unlayer(c, a)."""
    c.save()
    if a < 1.0:
        c.saveLayerAlpha(None, int(255 * clamp(a)))


def unlayer(c, a):
    if a < 1.0:
        c.restore()
    c.restore()


def at(pts, u):
    u = clamp(u)
    f = u * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    k = f - i
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k


def resample(pts, n):
    """n + 1 points spread evenly along the polyline (so flowing dots keep one speed)."""
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    out, j = [], 0
    for i in range(n + 1):
        d = cum[-1] * i / n
        while j < len(cum) - 2 and cum[j + 1] < d:
            j += 1
        seg = cum[j + 1] - cum[j]
        u = 0.0 if seg < 1e-9 else (d - cum[j]) / seg
        out.append((pts[j][0] + (pts[j + 1][0] - pts[j][0]) * u, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * u))
    return out


def stroke_pts(c, pts, col, w, a=1.0):
    if a <= 0:
        return
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    c.drawPath(path, P(col, a, stroke=w))


def flow2(c, pts, t, col, k=1.0, n=8, speed=0.5, r=8.0, a=1.0, rev=False):
    """Bright dots running along a path (use resample() first); k 0..1 fades the dots in one after the other."""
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


def no_sign(c, x, y, r, a=1.0, t=0.0):
    if a <= 0:
        return
    pr = 1 + 0.05 * math.sin(t * 8)
    add_glow(c, x, y, r * 2.2, WARN, 0.5 * a)
    c.drawCircle(x, y, r * pr + r * 0.2, P("#FFFFFF", 0.95 * a, stroke=r * 0.1))
    c.drawCircle(x, y, r * pr, P(WARN, a, stroke=r * 0.2))
    c.drawLine(x - r * 0.62, y + r * 0.62, x + r * 0.62, y - r * 0.62, P(WARN, a, stroke=r * 0.2))


def battery(c, x, y, s, a=1.0):
    if a <= 0:
        return
    c.drawRRect(rr(x - 60 * s, y - 28 * s, 120 * s, 56 * s, 12 * s), P("#0B1220", 0.9 * a))
    c.drawRRect(rr(x - 60 * s, y - 28 * s, 120 * s, 56 * s, 12 * s), P("#CBD5E1", a, stroke=5 * s))
    c.drawRRect(rr(x + 60 * s, y - 12 * s, 12 * s, 24 * s, 4 * s), P("#CBD5E1", a))
    for k in range(3):
        c.drawRRect(rr(x - 50 * s + k * 34 * s, y - 18 * s, 28 * s, 36 * s, 6 * s), P("#34D399", 0.9 * a))


def ic_chip(c, x, y, s=1.0, a=1.0, glow=0.0, t=0.0):
    """A chip seen from above: a dark body, gold pins on every side and a lit core with an amplifier triangle."""
    if a <= 0:
        return
    layer(c, a)
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        add_glow(c, 0, 0, 170, CYAN, 0.6 * glow)
    for k in range(5):
        q = -48 + k * 24
        c.drawRRect(rr(q - 6, -82, 12, 26, 3), P("#E9C46A"))
        c.drawRRect(rr(q - 6, 56, 12, 26, 3), P("#E9C46A"))
        c.drawRRect(rr(-82, q - 6, 26, 12, 3), P("#E9C46A"))
        c.drawRRect(rr(56, q - 6, 26, 12, 3), P("#E9C46A"))
    c.drawRRect(rr(-62, -62, 124, 124, 16), lin_paint(0, -62, 0, 62, ["#303B5A", "#121830"]))
    c.drawRRect(rr(-62, -62, 124, 124, 16), P("#94A3B8", 0.7, stroke=3))
    pulse = 0.75 + 0.25 * math.sin(t * 6)
    c.drawRRect(rr(-34, -34, 68, 68, 10), rad_paint(0, 0, 50, [mix("#0E7490", CYAN, glow * pulse), "#0B1220"], [0.0, 1.0]))
    tri = skia.Path()
    tri.moveTo(-12, -18)
    tri.lineTo(-12, 18)
    tri.lineTo(18, 0)
    tri.close()
    c.drawPath(tri, P("#E0F2FE", 0.55 + 0.4 * glow))
    unlayer(c, a)


def beam_pts(x0, y, length, direction, bend, n=26):
    """Centre line of a bar fixed at x0 and reaching `length` px in `direction` (+1 right, -1 left); its free end sags by `bend`."""
    return [(x0 + direction * length * i / n, y + bend * (3 * (i / n) ** 2 - (i / n) ** 3) / 2) for i in range(n + 1)]


def beam(c, pts, h, a=1.0, hot=0.0):
    """A bar drawn along a centre line; hot 0..1 puts an orange stress glow on the top face next to the fixed end (pts[0])."""
    top = [(x, y - h / 2) for x, y in pts]
    bot = [(x, y + h / 2) for x, y in reversed(pts)]
    p = skia.Path()
    p.moveTo(*top[0])
    for q in top[1:] + bot:
        p.lineTo(*q)
    p.close()
    y0, y1 = min(q[1] for q in top), max(q[1] for q in bot)
    c.drawPath(p, lin_paint(0, y0, 0, y1, STEEL, [0.0, 0.5, 1.0], a))
    c.drawPath(p, P("#FFFFFF", 0.3 * a, stroke=2))
    if hot > 0:
        gx, gy = pts[int(len(pts) * 0.18)]
        add_glow(c, gx, gy - h / 2, 70, HOTC, 0.85 * hot * a)


def mini_bar(c, x, y, bend, a=1.0, s=1.0, hot=0.0):
    """Side view of one bar: fixed on the right, the free end (left) sags by `bend` px."""
    layer(c, a)
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(58, -26, 50, 86, 8), lin_paint(0, -26, 0, 60, ["#64748B", "#334155"]))
    beam(c, beam_pts(70, 0, 170, -1, bend), 26, hot=hot)
    unlayer(c, a)


def serp(x0, y0, w, h, runs=7, tab=46):
    """A serpentine foil path between two solder tabs: `runs` (odd) horizontal strokes joined at their ends."""
    pts = [(x0 - tab, y0)]
    for i in range(runs):
        y = y0 + h * i / (runs - 1)
        pts += [(x0, y), (x0 + w, y)] if i % 2 == 0 else [(x0 + w, y), (x0, y)]
    pts.append((x0 + w + tab, y0 + h))
    return pts


def foil(c, cx, cy, stretch, t, flow=1.0, speed=0.5, n=10, a=1.0, scale=1.0):
    """A strain-gauge foil (a thin serpentine metal strip) centred at (cx, cy); stretch 0..1 makes it longer, thinner and warmer.
    Light dots run along it: many and fast when relaxed, few and slow when stretched."""
    w, h = 300 * scale * (1 + 0.32 * stretch), 104 * scale * (1 - 0.14 * stretch)
    x0, y0 = cx - w / 2, cy - h / 2
    pts = serp(x0, y0, w, h, 7, tab=46 * scale)
    col = mix(COPPER, HOTC, stretch)
    layer(c, a)
    for tx, ty in ((pts[0][0], pts[0][1]), (pts[-1][0], pts[-1][1])):
        c.drawRRect(rr(tx - 22 * scale, ty - 22 * scale, 44 * scale, 44 * scale, 9 * scale), lin_paint(0, ty - 22, 0, ty + 22, ["#FDE68A", "#B7791F"]))
    stroke_pts(c, pts, "#3A2A12", (9.5 - 3.4 * stretch) * scale + 3)
    stroke_pts(c, pts, col, (8.0 - 3.2 * stretch) * scale)
    if flow > 0:
        flow2(c, resample(pts, 160), t, CYAN, k=flow, n=n, speed=speed, r=6.5 * scale, a=1.0)
    unlayer(c, a)
    return pts


def bar_top(c, x0, x1, y, h, a=1.0):
    """A flat metal bar seen from above."""
    layer(c, a)
    c.drawRRect(rr(x0 + 6, y - h / 2 + 12, x1 - x0, h, 22), P("#000000", 0.35, blur=14))
    c.drawRRect(rr(x0, y - h / 2, x1 - x0, h, 22), lin_paint(0, y - h / 2, 0, y + h / 2, STEEL))
    c.drawRRect(rr(x0 + 14, y - h / 2 + 10, x1 - x0 - 28, 10, 5), P("#FFFFFF", 0.45))
    for rx in (x0 + 34, x1 - 34):
        c.drawCircle(rx, y + h / 2 - 26, 11, rad_paint(rx - 3, y + h / 2 - 29, 14, ["#F8FAFC", "#7B879D"]))
    unlayer(c, a)


def sneaker(c, x, y, s=1.0, a=1.0, col="#F8FAFC"):
    """Side view of a sneaker standing with its sole bottom at y and its toe tip at x (toe to the left); a jeans leg rises from the
    ankle and fades out upward."""
    layer(c, a)
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(176, -440, 112, 330, 34), lin_paint(0, -440, 0, -120, [("#3B4A6B", 0.0), ("#3B4A6B", 0.9), "#2A3550"], [0.0, 0.5, 1.0]))
    up = skia.Path()
    up.moveTo(6, -30)
    up.quadTo(-2, -70, 62, -90)
    up.quadTo(130, -104, 170, -134)
    up.lineTo(184, -170)
    up.lineTo(284, -160)
    up.quadTo(308, -96, 298, -30)
    up.close()
    c.drawPath(up, lin_paint(0, -170, 0, -30, [col, "#D5DEEC"]))
    c.drawPath(up, P("#94A3B8", 0.6, stroke=2.5))
    for k in range(3):
        c.drawLine(104 + k * 22, -112 + k * -12, 128 + k * 22, -96 + k * -12, P("#64748B", 0.9, stroke=6))
    c.drawRRect(rr(-4, -34, 312, 36, 16), lin_paint(0, -34, 0, 2, ["#FFFFFF", "#C4CFE0"]))
    c.drawRRect(rr(10, -16, 284, 6, 3), P(CYAN, 0.85))
    unlayer(c, a)


def bare_foot(c, x, y, s=1.0, a=1.0, mirror=False, col="#E0A27A"):
    """A bare foot seen from above, toes up, centred at (x, y)."""
    layer(c, a)
    c.translate(x, y)
    c.scale(-s if mirror else s, s)
    p = lin_paint(0, -110, 0, 120, [shade(col, 0.12), col, shade(col, -0.22)])
    ov = ((0, 70, 34, 44), (0, 10, 30, 62), (2, -40, 39, 44))
    to = ((-27, -92, 12), (-10, -104, 11), (7, -106, 10), (23, -100, 9), (37, -87, 8))
    for cx, cy, rx, ry in ov:                                              # outline first, so only the outer edge shows
        c.drawOval(R(cx - rx, cy - ry, 2 * rx, 2 * ry), P("#6B3F22", 0.75, stroke=9))
    for tx, ty, tr in to:
        c.drawCircle(tx, ty, tr, P("#6B3F22", 0.75, stroke=9))
    for cx, cy, rx, ry in ov:
        c.drawOval(R(cx - rx, cy - ry, 2 * rx, 2 * ry), p)
    for tx, ty, tr in to:
        c.drawCircle(tx, ty, tr, p)
    unlayer(c, a)


def lcd(c, x, y, w, h, s, a=1.0, glow=0.0, col=CYAN, size=None):
    """A little display window centred at (x, y) showing the text s."""
    if a <= 0:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, h * 0.2), lin_paint(0, y - h / 2, 0, y + h / 2, ["#0A1124", "#050912"], None, a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, h * 0.2), P("#94A3B8", 0.55 * a, stroke=3))
    if glow > 0:
        add_glow(c, x, y, w * 0.55, col, 0.45 * glow * a)
    sz = size or h * 0.66
    text(c, s, x, y + sz * 0.35, sz, col, "Poppins-Black", a=a)


def coil(c, x, y0, y1, w=74, turns=7, a=1.0, hot=0.0):
    """A coil spring between y0 (top) and y1 (bottom), drawn as a zigzag with a metal highlight."""
    if a <= 0:
        return
    path = skia.Path()
    path.moveTo(x, y0)
    n = turns * 2
    for i in range(1, n + 1):
        path.lineTo(x + (w / 2 if i % 2 else -w / 2), y0 + (y1 - y0) * (i - 0.5) / n)
    path.lineTo(x, y1)
    if hot > 0:
        add_glow(c, x, (y0 + y1) / 2, 130, VOLT, 0.5 * hot * a)
    c.drawPath(path, P("#3B4660", a, stroke=13))
    c.drawPath(path, P("#E2E8F0", a, stroke=6))
    c.drawPath(path, P("#FFFFFF", 0.7 * a, stroke=2))


def arrow_down(c, x, y0, y1, w, col, a=1.0):
    """A fat arrow pointing down from y0 to y1."""
    if a <= 0 or y1 - y0 < 4:
        return
    hl = min(w * 1.1, (y1 - y0) * 0.8)
    p = skia.Path()
    p.moveTo(x - w / 2, y0)
    p.lineTo(x + w / 2, y0)
    p.lineTo(x + w / 2, y1 - hl)
    p.lineTo(x + w * 1.1, y1 - hl)
    p.lineTo(x, y1)
    p.lineTo(x - w * 1.1, y1 - hl)
    p.lineTo(x - w / 2, y1 - hl)
    p.close()
    c.drawPath(p, lin_paint(0, y0, 0, y1, [shade(col, 0.3), col, shade(col, -0.2)], None, a))
    c.drawPath(p, P("#FFFFFF", 0.35 * a, stroke=2))


def weight_icon(c, x, y, s=1.0, a=1.0):
    """A kettlebell-style weight marked kg."""
    layer(c, a)
    c.translate(x, y)
    c.scale(s, s)
    c.drawArc(R(-34, -86, 68, 70), 180, 180, False, P("#1E293B", 1, stroke=14))
    p = skia.Path()
    p.moveTo(-70, 56)
    p.lineTo(-48, -22)
    p.lineTo(48, -22)
    p.lineTo(70, 56)
    p.close()
    c.drawPath(p, lin_paint(-70, 0, 70, 0, ["#475569", "#1E293B", "#0F172A"]))
    c.drawRRect(rr(-76, 44, 152, 20, 8), P("#0F172A"))
    text(c, "kg", 0, 30, 40, "#E2E8F0", "Poppins-Black")
    unlayer(c, a)


def lungs(c, x, y, s=1.0, infl=0.0, a=1.0):
    """Two lungs with a windpipe; infl 0..1 swells them."""
    layer(c, a)
    c.translate(x, y)
    c.scale(s, s)
    k = 1 + 0.28 * infl
    c.drawRRect(rr(-9, -92, 18, 76, 8), P("#FDA4AF"))
    c.drawLine(0, -16, -34, 8, P("#FDA4AF", 1, stroke=12))
    c.drawLine(0, -16, 34, 8, P("#FDA4AF", 1, stroke=12))
    for sx in (-1, 1):
        c.save()
        c.translate(sx * 56 * k, 30)
        c.scale(k, k)
        p = skia.Path()
        p.moveTo(-sx * 20, -52)
        p.cubicTo(sx * 30, -66, sx * 58, 4, sx * 40, 60)
        p.cubicTo(sx * 24, 88, -sx * 22, 84, -sx * 24, 40)
        p.cubicTo(-sx * 26, 0, -sx * 30, -36, -sx * 20, -52)
        p.close()
        c.drawPath(p, lin_paint(0, -60, 0, 86, ["#FDA4AF", "#FB7185", "#BE123C"]))
        c.drawPath(p, P("#FFFFFF", 0.35, stroke=3))
        c.restore()
    unlayer(c, a)


def dial(c, x, y, r, ang, a=1.0, glow=0.0):
    """A round dial; ang = needle angle in degrees (-120 .. 120, 0 = straight up)."""
    if a <= 0:
        return
    layer(c, a)
    if glow > 0:
        add_glow(c, x, y, r * 1.8, VOLT, 0.4 * glow)
    c.drawCircle(x, y, r + 14, lin_paint(0, y - r, 0, y + r, ["#E2E8F0", "#64748B"]))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.2, y - r * 0.3, r * 1.3, ["#FFFFFF", "#E8EEF8", "#C3CFE3"]))
    for i in range(13):
        an = math.radians(-120 + 20 * i)
        l0, l1 = r * (0.78 if i % 3 else 0.7), r * 0.9
        c.drawLine(x + math.sin(an) * l0, y - math.cos(an) * l0, x + math.sin(an) * l1, y - math.cos(an) * l1,
                   P("#1E293B", 1, stroke=5 if i % 3 == 0 else 3))
    an = math.radians(ang)
    c.drawLine(x - math.sin(an) * r * 0.16, y + math.cos(an) * r * 0.16, x + math.sin(an) * r * 0.82, y - math.cos(an) * r * 0.82,
               P(WARN, 1, stroke=7))
    c.drawCircle(x, y, r * 0.1, P("#1E293B"))
    unlayer(c, a)


def meter(c, x, y, r, needle, a=1.0, glow=0.0):
    """A round voltmeter; needle -1 .. 1 swings the red needle left or right of straight up."""
    if a <= 0:
        return
    layer(c, a)
    if glow > 0:
        add_glow(c, x, y, r * 2.4, VOLT, 0.55 * glow)
    c.drawCircle(x, y, r + 9, lin_paint(0, y - r, 0, y + r, ["#E2E8F0", "#475569"]))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.2, y - r * 0.3, r * 1.4, ["#FFFFFF", "#DCE5F3", "#AEBBD3"]))
    cy = y + r * 0.22
    for i in range(7):
        an = math.radians(-50 + i * 100 / 6)
        c.drawLine(x + math.sin(an) * r * 0.62, cy - math.cos(an) * r * 0.62, x + math.sin(an) * r * 0.82, cy - math.cos(an) * r * 0.82,
                   P("#1E293B", 1, stroke=3.5 if i == 3 else 2.5))
    an = math.radians(needle * 50)
    c.drawLine(x, cy, x + math.sin(an) * r * 0.8, cy - math.cos(an) * r * 0.8, P(WARN, 1, stroke=5))
    c.drawCircle(x, cy, r * 0.09, P("#1E293B"))
    unlayer(c, a)


def strip_edge(c, p0, p1, st, t, a=1.0, w=50, flow=0.0):
    """One strip of the bridge between p0 and p1: a dark capsule with a zigzag foil.  st +1: stretched (orange, long and thin),
    -1: squeezed (blue, short and dense), 0: at rest.  Light dots run from p0 to p1 (slower when stretched, faster when squeezed)."""
    if a <= 0:
        return
    layer(c, a)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    nx, ny = -uy, ux
    col = mix(COPPER, HOTC, clamp(st)) if st >= 0 else mix(COPPER, BLUE, clamp(-st))
    if abs(st) > 0.05:
        add_glow(c, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 150, col, 0.35 * abs(st))
    c.drawLine(p0[0], p0[1], p1[0], p1[1], P("#0B1220", 0.95, stroke=w + 14))
    c.drawLine(p0[0], p0[1], p1[0], p1[1], P("#2A3550", 1, stroke=w))
    n = int(round(9 - 2 * st))
    amp = w * 0.27 * (1 - 0.3 * st)
    pts = []
    for i in range(n + 1):
        u = 0.1 + 0.8 * i / n
        off = amp * (1 if i % 2 else -1)
        pts.append((p0[0] + dx * u + nx * off, p0[1] + dy * u + ny * off))
    stroke_pts(c, [(p0[0] + dx * 0.04, p0[1] + dy * 0.04)] + pts + [(p0[0] + dx * 0.96, p0[1] + dy * 0.96)], col, 6.5 - 2.2 * st)
    if flow > 0:
        sp = 0.45 - 0.2 * st
        flow2(c, resample([p0, p1], 60), t, CYAN, k=flow, n=4, speed=sp, r=6.5, a=1.0)
    unlayer(c, a)


SC = (250, 640, 580, 540)                        # the scale seen from above: x, y, width, height (world coordinates)


def scale_top(c, glass=1.0, a=1.0):
    """The bathroom scale seen from above; glass 1 = opaque glass top, lower values let the insides show through."""
    x, y, w, h = SC
    c.drawRRect(rr(x + 10, y + 26, w, h, 54), P("#000000", 0.45 * a, blur=26))
    c.drawRRect(rr(x, y, w, h, 54), lin_paint(0, y, 0, y + h, ["#F8FAFD", "#DCE6F5", "#B4C4DE"], None, a * (0.2 + 0.8 * glass)))
    c.drawRRect(rr(x, y, w, h, 54), P("#FFFFFF", 0.75 * a, stroke=4))
    c.drawRRect(rr(x + 28, y + 20, w - 56, 14, 7), P("#FFFFFF", 0.55 * a * glass))


CORNERS = [(SC[0] + 70, SC[1] + 70, 1, 1), (SC[0] + SC[2] - 70, SC[1] + 70, -1, 1),
           (SC[0] + 70, SC[1] + SC[3] - 70, 1, -1), (SC[0] + SC[2] - 70, SC[1] + SC[3] - 70, -1, -1)]
CHIP_XY = (SC[0] + SC[2] / 2, SC[1] + SC[3] * 0.56)


# ================================================================================================================ the episode
class BathScale(EpisodeV2):
    BUILD_NO = 147
    LOOK = 3
    FIRST_SET = "side"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "BATHROOM SCALE", "ar_sa": "ميزان وزن"}
    SETOF = {"hook": "side", "break1": "side", "fix1": "gauge", "break2": "gauge", "fix2": "bridge", "break3": "bridge",
             "fix3": "chip", "break4": "old", "fix4": "old", "cta": "show", "reveal": "show", "stat": "show", "closer": "show",
             "tag": "show"}
    EMPH = {"en": ["BARS", "BEND", "BENDING", "NUMBER", "STRIP", "STRETCHES", "ELECTRICITY", "TINY", "CHIP", "DIAMOND", "BRIDGE",
                   "BALANCE", "VOLTAGE", "SCREEN", "POWER", "LEVERS", "TWELFTH", "SPRING", "DIAL", "FOLLOW", "CONGRATS",
                   "YOURSELF", "BREATH", "SMALLER"],
            "ar_sa": ["قطع", "تنحني", "الانحناء", "رقم", "لرقم", "شريط", "يتمدد", "الكهرباء", "صغير", "الشريحة", "شريحة", "الجسر",
                      "توازنها", "إشارة", "الإشارة", "الشاشة", "روافع", "اثني", "زنبرك", "تابعنا", "مبروك", "بنفسك", "نفسك",
                      "يصغر"]}
    KEYS = {"ar_sa": {
        ("hook", "FOUR"): "أربع", ("hook", "BARS"): "قطع", ("hook", "BEND"): "تنحني", ("hook", "EVERY"): "كل", ("hook", "STEP"): "تقف",
        ("break1", "BENDING"): "الانحناء", ("break1", "NUMBER"): "رقم", ("break1", "HOW"): "كيف", ("break1", "SCALE"): "الميزان",
        ("break1", "ONE"): "لرقم",
        ("fix1", "EACH"): "فكل", ("fix1", "WEARS"): "عليها", ("fix1", "STRIP"): "شريط", ("fix1", "STRETCHES"): "يتمدد",
        ("fix1", "ELECTRICITY"): "الكهرباء", ("fix1", "FLOWS"): "مرور", ("fix1", "DIFFERENTLY"): "تتغير",
        ("break2", "CHANGE"): "التغيير", ("break2", "TINY"): "صغير", ("break2", "HOW"): "كيف", ("break2", "CHIP"): "الشريحة",
        ("break2", "READ"): "تقرأه",
        ("fix2", "FOUR"): "أربع", ("fix2", "STRIPS"): "شرايط", ("fix2", "FORM"): "توصل", ("fix2", "DIAMOND"): "دائرة",
        ("fix2", "BRIDGE"): "الجسر", ("fix2", "WEIGHT"): "وزنك", ("fix2", "THROWS"): "يخل", ("fix2", "BALANCE"): "توازنها",
        ("fix2", "SMALL"): "صغيرة", ("fix2", "VOLTAGE"): "إشارة",
        ("break3", "VOLTAGE"): "الإشارة", ("break3", "NOT"): "مو", ("break3", "WEIGHT"): "وزنك", ("break3", "WHAT"): "مين",
        ("break3", "NUMBER"): "لرقم",
        ("fix3", "CHIP"): "الشريحة", ("fix3", "READS"): "تقرأ", ("fix3", "VOLTAGE"): "الإشارة", ("fix3", "SHOWS"): "تعرض",
        ("fix3", "NUMBER"): "رقم", ("fix3", "SCREEN"): "الشاشة",
        ("break4", "OLD"): "القديمة", ("break4", "CHIP"): "شريحة", ("break4", "POWER"): "كهرباء", ("break4", "HOW"): "كيف",
        ("break4", "WORK"): "تشتغل",
        ("fix4", "LEVERS"): "روافع", ("fix4", "WEIGHT"): "وزنك", ("fix4", "TWELFTH"): "اثني", ("fix4", "SPRING"): "زنبرك",
        ("fix4", "CARRY"): "فيكفي", ("fix4", "TURNED"): "صغير", ("fix4", "DIAL"): "صغير",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "STICKY"): "شريط",
        ("reveal", "BEND"): "الانحناء", ("reveal", "NUMBER"): "لرقم", ("reveal", "STRIPS"): "شرايطه", ("reveal", "CHANGE"): "تغير",
        ("reveal", "FLOWS"): "مرور", ("reveal", "CHIP"): "الشريحة", ("reveal", "READS"): "تقرأها",
        ("stat", "FOUR"): "أربع", ("stat", "STRIPS"): "شرايط", ("stat", "CHIP"): "شريحة", ("stat", "OLD"): "القديم",
        ("stat", "TWELFTH"): "جزء",
        ("closer", "CONGRATS"): "مبروك", ("closer", "BATHROOM"): "ميزان",
        ("tag", "HOLDING"): "حبس", ("tag", "BREATH"): "نفسك", ("tag", "NOT"): "ما", ("tag", "NUMBER"): "الرقم",
        ("tag", "SMALLER"): "يصغر"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: sticky tape"),
                   "stat": [("4", "BARS"), ("4", "STRIPS"), ("1", "CHIP")],
                   "L": {"name": "BATHROOM SCALE", "fourbars": "FOUR SMALL METAL BARS", "bends": "THEY BEND WHEN YOU STEP ON",
                         "notnum": "BENDING IS NOT A NUMBER", "howturn": "HOW DOES IT BECOME ONE?",
                         "strip": "A THIN METAL STRIP ON EACH BAR", "stretch": "WHEN IT STRETCHES",
                         "flowdiff": "ELECTRICITY FLOWS DIFFERENTLY", "relaxed": "RELAXED", "stretched": "STRETCHED",
                         "tiny": "A TINY CHANGE", "howchip": "HOW CAN A CHIP READ IT?", "track": "HOW EASILY IT FLOWS",
                         "bridge": "FOUR STRIPS MAKE A BRIDGE", "unbal": "YOUR WEIGHT UNBALANCES IT",
                         "smallv": "A SMALL VOLTAGE", "notw": "A VOLTAGE IS NOT YOUR WEIGHT",
                         "whatturn": "WHAT TURNS IT INTO A NUMBER?", "volt": "VOLTAGE", "weight": "WEIGHT",
                         "chipreads": "THE CHIP READS THE VOLTAGE", "shows": "AND SHOWS A NUMBER",
                         "oldno": "OLD SCALES: NO CHIP, NO POWER", "howwork": "HOW DID THEY WORK?",
                         "levers": "FOUR LEVERS", "twelfth": "ONLY A TWELFTH OF YOUR WEIGHT", "spring": "A SMALL SPRING CARRIES IT",
                         "dial": "THE SPRING TURNS A DIAL", "div12": "÷ 12", "bendnum": "A BEND BECOMES A NUMBER",
                         "stripsflow": "STRIPS CHANGE THE FLOW", "chipreads2": "A CHIP READS IT",
                         "oldt": "OLD SCALES: ONLY 1/12 REACHED THE SPRING", "holding": "HOLDING YOUR BREATH",
                         "nosmall": "THE NUMBER STAYS THE SAME"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الشريط اللاصق"),
                      "stat": [("4", "قطع"), ("4", "شرايط"), ("1", "شريحة")],
                      "L": {"name": "ميزان وزن", "fourbars": "أربع قطع معدن صغيرة", "bends": "تنحني لما تقف عليها",
                            "notnum": "الانحناء مو رقم", "howturn": "كيف يصير رقم؟",
                            "strip": "شريط معدن رفيع على كل قطعة", "stretch": "لما يتمدد",
                            "flowdiff": "الكهرباء تمر بشكل مختلف", "relaxed": "مرتاح", "stretched": "ممدود",
                            "tiny": "تغيير صغير جدًا", "howchip": "كيف تقرأه الشريحة؟", "track": "سهولة مرور الكهرباء",
                            "bridge": "أربع شرايط تسوي جسر", "unbal": "وزنك يخل توازنها",
                            "smallv": "إشارة كهرباء صغيرة", "notw": "الإشارة مو وزنك",
                            "whatturn": "مين يحوّلها لرقم؟", "volt": "الإشارة", "weight": "الوزن",
                            "chipreads": "الشريحة تقرأ الإشارة", "shows": "وتعرضها رقم",
                            "oldno": "القديمة: بدون شريحة وكهرباء", "howwork": "كيف تشتغل؟",
                            "levers": "أربع روافع", "twelfth": "جزء من اثني عشر من وزنك", "spring": "زنبرك صغير يشيله",
                            "dial": "الزنبرك يلف المؤشر", "div12": "÷ 12", "bendnum": "الانحناء يصير رقم",
                            "stripsflow": "الشرايط تغيّر مرور الكهرباء", "chipreads2": "والشريحة تقرأها",
                            "oldt": "القديمة: يوصل للزنبرك جزء من اثني عشر", "holding": "حبس النفس",
                            "nosmall": "الرقم ما يتغير"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "four": ("hook", "FOUR", 0.05), "bars": ("hook", "BARS", 0.3), "bend": ("hook", "BEND", 0.5),
            "every": ("hook", "EVERY", 0.62), "step": ("hook", "STEP", 0.8),
            "bending": ("break1", "BENDING", 0.1), "num1": ("break1", "NUMBER", 0.3), "how1": ("break1", "HOW", 0.55),
            "scale1": ("break1", "SCALE", 0.65), "one1": ("break1", "ONE", 0.95),
            "each": ("fix1", "EACH", 0.05), "wears": ("fix1", "WEARS", 0.2), "strip": ("fix1", "STRIP", 0.42),
            "stretches": ("fix1", "STRETCHES", 0.55), "elec": ("fix1", "ELECTRICITY", 0.68), "flows": ("fix1", "FLOWS", 0.8),
            "flowd": ("fix1", "DIFFERENTLY", 0.95),
            "change": ("break2", "CHANGE", 0.25), "tiny": ("break2", "TINY", 0.45), "how2": ("break2", "HOW", 0.6),
            "chip2": ("break2", "CHIP", 0.8), "read2": ("break2", "READ", 0.9),
            "four2": ("fix2", "FOUR", 0.05), "strips2": ("fix2", "STRIPS", 0.15), "form": ("fix2", "FORM", 0.3),
            "diamond": ("fix2", "DIAMOND", 0.4), "bridge": ("fix2", "BRIDGE", 0.55), "weight2": ("fix2", "WEIGHT", 0.65),
            "throws": ("fix2", "THROWS", 0.72), "balance": ("fix2", "BALANCE", 0.82), "small": ("fix2", "SMALL", 0.9),
            "volt2": ("fix2", "VOLTAGE", 0.95),
            "volt3": ("break3", "VOLTAGE", 0.2), "not3": ("break3", "NOT", 0.4), "weight3": ("break3", "WEIGHT", 0.55),
            "what3": ("break3", "WHAT", 0.72), "num3": ("break3", "NUMBER", 0.95),
            "chip3": ("fix3", "CHIP", 0.1), "reads3": ("fix3", "READS", 0.25), "volt4": ("fix3", "VOLTAGE", 0.45),
            "shows": ("fix3", "SHOWS", 0.6), "num4": ("fix3", "NUMBER", 0.8), "screen": ("fix3", "SCREEN", 0.95),
            "old4": ("break4", "OLD", 0.12), "chip4": ("break4", "CHIP", 0.4), "power4": ("break4", "POWER", 0.6),
            "how4": ("break4", "HOW", 0.78), "work4": ("break4", "WORK", 0.95),
            "levers": ("fix4", "LEVERS", 0.1), "weight4": ("fix4", "WEIGHT", 0.3), "twelfth": ("fix4", "TWELFTH", 0.45),
            "spring1": ("fix4", "SPRING", 0.6), "carry": ("fix4", "CARRY", 0.75), "turned": ("fix4", "TURNED", 0.88),
            "dial": ("fix4", "DIAL", 0.97),
            "follow": ("cta", "FOLLOW", 0.1), "sticky": ("cta", "STICKY", 0.8),
            "rbend": ("reveal", "BEND", 0.15), "rnum": ("reveal", "NUMBER", 0.38), "rstrips": ("reveal", "STRIPS", 0.55),
            "rchange": ("reveal", "CHANGE", 0.62), "rflows": ("reveal", "FLOWS", 0.78), "rchip": ("reveal", "CHIP", 0.88),
            "rreads": ("reveal", "READS", 0.95),
            "s1": ("stat", "FOUR", 0.05), "s2": ("stat", "STRIPS", 0.3), "s3": ("stat", "CHIP", 0.45),
            "sold": ("stat", "OLD", 0.6), "stw": ("stat", "TWELFTH", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_hold": ("tag", "HOLDING", 0.3), "t_breath": ("tag", "BREATH", 0.5), "t_not": ("tag", "NOT", 0.7),
            "t_num": ("tag", "NUMBER", 0.85), "t_small": ("tag", "SMALLER", 0.95)})
        T["spring2"] = self.w("fix4", "SPRING", 0.8, nth=1)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["fs"] = min(T["elec"], T["flows"], T["flowd"])              # electricity starts to flow (English: electricity; Arabic: "changes")
        T["fe"] = max(T["elec"], T["flows"], T["flowd"])
        T["vs"] = min(T["small"], T["volt2"])                         # the small voltage (English "small" first, Arabic "signal" first)
        T["ve"] = max(T["small"], T["volt2"])
        T["dial"] = max(T["dial"], T["turned"] + 0.45)
        T["b1"] = max(T["num1"], s("break1") + 0.9)
        T["f1"] = min(max(T["fe"] + 0.5, T["stretches"] + 1.0), s("break2") - 0.4)
        T["b2"] = max(T["tiny"], s("break2") + 0.9)
        T["f2"] = min(max(T["ve"] + 0.4, T["balance"] + 0.6), s("break3") - 0.4)
        T["b3"] = max(T["weight3"], s("break3") + 0.9)
        T["f3"] = min(max(T["screen"], T["num4"] + 0.6), s("break4") - 0.4)
        T["b4"] = max(T["power4"], s("break4") + 0.9)
        T["f4"] = min(max(T["turned"] + 0.5, T["spring2"] + 0.2, T["dial"]), s("cta") - 0.2)
        self.cut(s("fix1") - 0.12, "gauge", 1)
        self.cut(s("fix2") - 0.12, "bridge", -1)
        self.cut(s("fix3") - 0.12, "chip", 1)
        self.cut(s("break4") - 0.12, "old", -1)
        self.cut(s("cta") - 0.12, "show", 1)
        self.spans = [(T["b1"], T["f1"]), (T["b2"], T["f2"]), (T["b3"], T["f3"]), (T["b4"], T["f4"])]
        self.shakes = [(T["bend"], 0.3, 5), (T["step"], 0.3, 6), (T["b1"], 0.3, 5), (T["f1"], 0.3, 4), (T["b2"], 0.3, 5),
                       (T["balance"], 0.3, 5), (T["f2"], 0.3, 4), (T["b3"], 0.3, 5), (T["screen"], 0.3, 5), (T["b4"], 0.3, 5),
                       (T["weight4"], 0.3, 5), (T["f4"], 0.3, 4), (T["rnum"], 0.3, 4), (T["cong2"] + 0.05, 0.35, 6),
                       (T["t_small"], 0.3, 4)]
        self.kf = {
            "side": [(0.0, (540, 660, 1.0)), (s("break1"), (540, 660, 1.05)), (s("fix1") - 0.1, (560, 690, 1.16))],
            "gauge": [(s("fix1") - 0.12, (540, 720, 1.0)), (s("break2"), (540, 720, 1.04)), (s("fix2") - 0.1, (540, 740, 1.08))],
            "bridge": [(s("fix2") - 0.12, (540, 850, 1.0)), (s("break3"), (540, 850, 1.04)), (s("fix3") - 0.1, (540, 850, 1.1))],
            "chip": [(s("fix3") - 0.12, (540, 840, 1.0)), (s("break4") - 0.1, (540, 840, 1.08))],
            "old": [(s("break4") - 0.12, (540, 800, 1.0)), (s("fix4"), (540, 770, 0.9)), (s("cta") - 0.1, (540, 770, 0.93))],
            "show": [(s("cta") - 0.12, (540, 850, 1.0)), (s("reveal"), (540, 840, 1.04)), (s("stat") - 0.2, (540, 810, 1.05)),
                     (s("stat") + 0.3, (540, 790, 0.92)), (s("closer") - 0.1, (540, 790, 0.94)), (s("closer"), (540, 840, 0.98)),
                     (e("closer"), (540, 840, 1.05)), (s("tag"), (540, 780, 0.92)), (e("tag"), (540, 780, 0.95))]}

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
        kf = self.kf[self.SETOF[ph]]
        if t <= kf[0][0]:
            fx, fy, z = kf[0][1]
        elif t >= kf[-1][0]:
            fx, fy, z = kf[-1][1]
        else:
            for (t0, c0), (t1, c1) in zip(kf, kf[1:]):
                if t0 <= t < t1:
                    k = e_io(prog(t, t0, t1))
                    fx, fy, z = (lerp(u, v, k) for u, v in zip(c0, c1))
                    break
        return (fx, fy + 210.0 / z, z)

    def wxy(self, ph, tw, x, y):
        return self.to_screen(self.cam_for(ph, tw), x, y)

    def backdrop(self, c, ph, glow=0.12):
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 840, 560, "#9DB4FF", glow)

    # ------------------------------------------------------------------ set: side (hook, break1)
    def foot_off(self, t):
        """Vertical offset of the feet: high above, down at the word "bend", up again at "every", down at "step"."""
        T = self.T
        if t < T["every"]:
            return -520.0 * (1 - e_in(prog(t, T["bend"] - 0.45, T["bend"])))
        return -130.0 * e_out(prog(t, T["every"], T["every"] + 0.3)) * (1 - e_in(prog(t, T["step"] - 0.35, T["step"])))

    def load_at(self, t):
        T = self.T
        k = clamp(1 + self.foot_off(t) / 22.0)
        b = 0.0
        for t0 in (T["bend"], T["step"]):
            if t > t0:
                b += 0.12 * math.sin((t - t0) * 18) * math.exp(-(t - t0) * 6)
        return clamp(k * (1 + b), 0.0, 1.15)

    def draw_side(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if self.SETOF[ph] != "side":
            ph = "hook"
        self.backdrop(c, ph)
        self.view(c, self.cam_for(ph, t))
        load = self.load_at(t)
        bend = 40.0 * load
        c.drawRRect(rr(60, 925, 960, 56, 22), lin_paint(0, 925, 0, 981, ["#5B6A8A", "#2A3350", "#171C30"]))
        c.drawRRect(rr(60, 925, 960, 56, 22), P("#FFFFFF", 0.25, stroke=2))
        cent = []
        for ox, oy, al in ((-44, -38, 0.5), (0, 0, 1.0)):                    # the back pair of bars first, dimmer
            layer(c, al)
            for fx, d in ((360, -1), (720, 1)):
                c.drawRRect(rr(fx - 32 + ox, 864 + oy, 64, 925 - 864 - oy, 8), lin_paint(0, 864, 0, 925, ["#64748B", "#334155"]))
                beam(c, beam_pts(fx + ox, 850 + oy, 170, d, bend), 28, hot=load)
                cent.append((fx + ox + d * 85, 850 + oy + bend * 0.5))
            for px in (190 + ox, 890 + ox):
                c.drawRRect(rr(px - 14, 720 + bend, 28, 116 + oy, 6), lin_paint(px - 14, 0, px + 14, 0, ["#94A3B8", "#475569"]))
            unlayer(c, al)
        for i, (cx, cy) in enumerate(cent[::-1]):                           # the four bars light up one after the other
            g = max(0.0, 1 - abs(t - (T["four"] + 0.14 * i)) / 0.45)
            if g > 0:
                add_glow(c, cx, cy, 130, CYAN, 0.9 * g)
        sy = 640 + bend
        c.drawRRect(rr(122, sy + 16, 860, 80, 34), P("#000000", 0.35, blur=14))
        c.drawRRect(rr(110, sy, 860, 80, 34), lin_paint(0, sy, 0, sy + 80, GLASSC, [0.0, 0.5, 1.0]))
        c.drawRRect(rr(110, sy, 860, 80, 34), P("#FFFFFF", 0.7, stroke=3))
        c.drawRRect(rr(140, sy + 10, 800, 10, 5), P("#FFFFFF", 0.7))
        fy = sy + self.foot_off(t)
        sneaker(c, 470, fy - 20, 0.96, a=0.6, col="#CBD5E1")
        sneaker(c, 400, fy, 1.0)
        if ph == "break1":
            pk = e_back(prog(t, T["num1"] - 0.2, T["num1"] + 0.3))
            if pk > 0:
                dashed(c, 150, 630, 190, 506, CYAN, w=5, dash=14, gap=12, phase=-t * 120, a=0.85 * pk)
                c.save()
                c.translate(215, 440)
                c.scale(pk, pk)
                lcd(c, 0, 0, 220, 100, "?.?", glow=0.6, col=HILITE)
                q = prog(t, T["how1"] - 0.1, T["how1"] + 0.3)
                text(c, "?", 0, -76 - 8 * math.sin(t * 4), 100, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=10)
                c.restore()
        c.restore()
        foot(c, "#161E52")

    def ui_side(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "fourbars", 0.3, T["bend"] - 0.15, accent=ACCENT, size=50)
            self.chip(540, 330, "bends", T["bend"] - 0.15, s("break1") - 0.1, accent=HILITE, size=50)
        else:
            self.chip(540, 330, "notnum", s("break1") + 0.1, T["how1"] - 0.2, accent=WARN, size=54)
            self.chip(540, 330, "howturn", T["how1"] - 0.2, s("fix1") - 0.1, accent=HILITE, size=50)
            self.badge("alert", T["b1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["b1"], 1.0)

    # ------------------------------------------------------------------ set: gauge (fix1, break2)
    def draw_gauge(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if self.SETOF[ph] != "gauge":
            ph = "fix1"
        self.backdrop(c, ph)
        self.view(c, self.cam_for(ph, t))
        rk = 1 - e_io(prog(t, s("break2") - 0.1, s("break2") + 0.3))
        if rk > 0:
            fl = prog(t, T["fs"], T["fs"] + 0.5)
            k1 = e_back(prog(t, T["each"] - 0.1, T["each"] + 0.35))
            a1 = clamp(k1 * 3) * rk
            if a1 > 0:
                layer(c, a1)
                c.translate(540, 560)
                c.scale(0.92 + 0.08 * k1, 0.92 + 0.08 * k1)
                c.translate(-540, -560)
                mini_bar(c, 190, 560, 0, s=0.9)
                bar_top(c, 330, 1010, 560, 170)
                wr = prog(t, T["wears"], T["strip"] + 0.35)
                if wr > 0:
                    c.save()
                    c.clipRect(R(0, 0, 440 + 560 * wr, H))
                    foil(c, 700, 560, 0.0, t, flow=fl, speed=0.5, n=12)
                    c.restore()
                unlayer(c, a1)
            k2 = e_back(prog(t, T["stretches"] - 0.2, T["stretches"] + 0.35))
            a2 = clamp(k2 * 3) * rk
            if a2 > 0:
                st = e_io(prog(t, T["stretches"] + 0.1, T["stretches"] + 0.9))
                layer(c, a2)
                c.translate(540, 900)
                c.scale(0.92 + 0.08 * k2, 0.92 + 0.08 * k2)
                c.translate(-540, -900)
                mini_bar(c, 190, 900, 40 * st, s=0.9, hot=st)
                bar_top(c, 330, 1010, 900, 170)
                foil(c, 700, 900, st, t, flow=fl, speed=0.2, n=5)
                unlayer(c, a2)
        bk = e_io(prog(t, s("break2") + 0.05, s("break2") + 0.4))
        tk = e_io(prog(t, T["change"] - 0.25, T["change"] + 0.25)) * bk
        if tk > 0:
            layer(c, tk)
            c.drawRRect(rr(140, 610, 800, 20, 10), lin_paint(0, 610, 0, 630, ["#1B2342", "#0B1020"]))
            c.drawRRect(rr(140, 610, 800, 20, 10), P("#94A3B8", 0.6, stroke=2.5))
            for i in range(21):
                xx = 150 + i * 39
                c.drawLine(xx, 640, xx, 654 if i % 5 else 668, P("#94A3B8", 0.6, stroke=2.5))
            m2 = 500 + 28 * e_io(prog(t, T["change"] + 0.15, T["change"] + 0.7))
            for mx, col in ((500, CYAN), (m2, HOTC)):
                tri = skia.Path()
                tri.moveTo(mx - 11, 584)
                tri.lineTo(mx + 11, 584)
                tri.lineTo(mx, 610)
                tri.close()
                c.drawCircle(mx, 570, 14, P(col))
                c.drawPath(tri, P(col))
            unlayer(c, tk)
        mg = e_back(prog(t, T["tiny"] - 0.25, T["tiny"] + 0.25)) * bk
        if mg > 0:
            cx, cy, r0 = 514, 930, 170
            dashed(c, 514, 676, cx - 70, cy - r0 + 20, "#FFFFFF", w=3, dash=10, gap=10, phase=-t * 80, a=0.7 * mg)
            dashed(c, 514, 676, cx + 70, cy - r0 + 20, "#FFFFFF", w=3, dash=10, gap=10, phase=-t * 80, a=0.7 * mg)
            c.save()
            c.translate(cx, cy)
            c.scale(mg, mg)
            c.save()
            ring = skia.Path()
            ring.addCircle(0, 0, r0)
            c.clipPath(ring, skia.ClipOp.kIntersect, True)
            c.drawCircle(0, 0, r0, lin_paint(0, -r0, 0, r0, ["#141C3A", "#080C1C"]))
            c.drawRRect(rr(-r0, 4, 2 * r0, 56, 12), lin_paint(0, 4, 0, 60, ["#1B2342", "#0B1020"]))
            for xx in (-234, -78, 78, 234):
                c.drawLine(xx, 70, xx, 100, P("#94A3B8", 0.6, stroke=4))
            for mx, col in ((-84, CYAN), (84, HOTC)):
                tri = skia.Path()
                tri.moveTo(mx - 24, -26)
                tri.lineTo(mx + 24, -26)
                tri.lineTo(mx, 8)
                tri.close()
                c.drawCircle(mx, -56, 30, P(col))
                c.drawPath(tri, P(col))
            c.drawLine(-60, 40, 60, 40, P("#FFFFFF", 0.9, stroke=4))
            c.restore()
            c.drawCircle(0, 0, r0, P("#E2E8F0", 0.95, stroke=9))
            c.restore()
        cq = e_back(prog(t, T["how2"] - 0.2, T["how2"] + 0.3)) * bk
        if cq > 0:
            c.save()
            c.translate(850, 930)
            c.scale(cq, cq)
            ic_chip(c, 0, 0, 1.05, glow=prog(t, T["chip2"] - 0.2, T["chip2"] + 0.2), t=t)
            text(c, "?", 0, -108 - 10 * math.sin(t * 4), 120, HILITE, "Poppins-Black", stroke_color="#0B0B0B", stroke_w=11)
            c.restore()
        c.restore()
        foot(c, "#161E52")

    def ui_gauge(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 330, "strip", T["wears"] - 0.3, T["stretches"] - 0.3, accent=COPPER, size=48)
            self.chip(540, 330, "stretch", T["stretches"] - 0.3, T["fs"] - 0.1, accent=HOTC, size=54)
            self.chip(540, 330, "flowdiff", T["fs"] - 0.1, s("break2") - 0.1, accent=CYAN, size=50)
            x, y = self.wxy(ph, tw, 700, 410)
            self.chip(x, y, "relaxed", T["each"] + 0.2, s("break2") - 0.15, accent=CYAN, size=34)
            x, y = self.wxy(ph, tw, 700, 750)
            self.chip(x, y, "stretched", T["stretches"] + 0.1, s("break2") - 0.15, accent=HOTC, size=34)
            self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)
        else:
            self.chip(540, 330, "tiny", s("break2") + 0.1, T["how2"] - 0.2, accent=WARN, size=54)
            self.chip(540, 330, "howchip", T["how2"] - 0.2, s("fix2") - 0.1, accent=HILITE, size=50)
            x, y = self.wxy(ph, tw, 540, 712)
            self.chip(x, y, "track", T["change"], s("fix2") - 0.15, accent="#94A3B8", size=32)
            self.badge("alert", T["b2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["b2"], 1.0)

    # ------------------------------------------------------------------ set: bridge (fix2, break3)
    def draw_bridge(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if self.SETOF[ph] != "bridge":
            ph = "fix2"
        self.backdrop(c, ph)
        self.view(c, self.cam_for(ph, t))
        sh = e_io(prog(t, s("break3"), s("break3") + 0.5))
        c.save()
        c.translate(540, lerp(850, 700, sh))
        c.scale(lerp(1.0, 0.62, sh), lerp(1.0, 0.62, sh))
        c.translate(-540, -850)
        top, right, bot, left = (540, 600), (790, 850), (540, 1100), (290, 850)
        gap = 90 * (1 - e_io(prog(t, T["form"] - 0.1, T["diamond"] + 0.3)))
        u = e_io(prog(t, T["throws"], T["throws"] + 0.5))
        fl = prog(t, T["diamond"] + 0.3, T["diamond"] + 0.8)
        na = e_back(prog(t, T["diamond"] + 0.1, T["diamond"] + 0.4))
        if na > 0:
            c.drawLine(540, 560, 540, 600, P("#8A97B0", 1, stroke=9))
            c.drawLine(540, 1100, 540, 1140, P("#8A97B0", 1, stroke=9))
            for (mx, my, sym, col) in ((540, 534, "+", VOLT), (540, 1166, "-", "#94A3B8")):
                c.drawCircle(mx, my, 30 * na, P(col))
                text(c, sym, mx, my + 16 * na, 48 * na, "#0B1220", "Poppins-Black")
            c.drawLine(left[0], left[1], right[0], right[1], P("#8A97B0", 1, stroke=9))
        edges = [(top, left, (-0.707, -0.707), 1), (top, right, (0.707, -0.707), -1), (left, bot, (-0.707, 0.707), -1),
                 (right, bot, (0.707, 0.707), 1)]
        for i, (p0, p1, (dx, dy), sg) in enumerate(edges):
            t0 = T["four2"] + 0.18 * i
            a = clamp(e_back(prog(t, t0, t0 + 0.3)) * 3)
            q0 = (p0[0] + dx * gap, p0[1] + dy * gap)
            q1 = (p1[0] + dx * gap, p1[1] + dy * gap)
            strip_edge(c, q0, q1, sg * u, t, a=a, w=46, flow=fl)
        pul = max(0.0, 1 - abs(t - T["bridge"] - 0.2) / 0.5)
        if pul > 0:
            dm = skia.Path()
            dm.moveTo(*top)
            dm.lineTo(*right)
            dm.lineTo(*bot)
            dm.lineTo(*left)
            dm.close()
            c.drawPath(dm, P("#FFFFFF", 0.8 * pul, stroke=10))
        if na > 0:
            for (nx_, ny_) in (top, right, bot, left):
                c.drawCircle(nx_, ny_, 19 * na, rad_paint(nx_ - 5, ny_ - 6, 26, ["#FFF3C4", "#E9C46A", "#9A6B12"]))
            ma = e_back(prog(t, T["diamond"] + 0.25, T["diamond"] + 0.6))
            nd = 0.45 * e_back(prog(t, T["balance"] - 0.1, T["balance"] + 0.5))
            meter(c, 540, 850, 60 * ma, nd, a=clamp(ma * 3), glow=prog(t, T["vs"] - 0.1, T["vs"] + 0.3))
        wv = prog(t, T["vs"] - 0.1, T["vs"] + 0.3)
        if wv > 0:
            pts = [(480 + i * 6, 952 + 11 * wv * math.sin(i * 0.55 + t * 9)) for i in range(21)]
            add_glow(c, 540, 952, 90, VOLT, 0.4 * wv)
            stroke_pts(c, pts, VOLT, 6, a=wv)
        wa = e_back(prog(t, T["weight2"] - 0.45, T["weight2"] - 0.05)) * (1 - prog(t, s("break3") - 0.1, s("break3") + 0.2))
        if wa > 0:
            bnd = 40 * e_io(prog(t, T["weight2"] + 0.05, T["weight2"] + 0.45))
            mini_bar(c, 225, 650, bnd, a=clamp(wa * 3), s=1.0, hot=bnd / 40)
            weight_icon(c, 135, 556 - 90 * (1 - wa) + bnd, 0.66, a=clamp(wa * 3))
            dashed(c, 300, 700, 405, 780, HOTC, w=4, dash=12, gap=10, phase=-t * 100, a=0.8 * clamp(wa * 3) * u)
        c.restore()
        if ph == "break3":
            va = e_back(prog(t, T["volt3"] - 0.15, T["volt3"] + 0.3))
            if va > 0:
                c.save()
                c.translate(300, 1030)
                c.scale(va, va)
                add_glow(c, 0, 0, 110, VOLT, 0.45)
                c.drawCircle(0, 0, 66, P("#0B1220", 0.92))
                c.drawCircle(0, 0, 66, P(VOLT, 1, stroke=6))
                bolt = skia.Path()
                for k, (bx, by) in enumerate([(12, -48), (-26, 8), (-2, 8), (-14, 48), (28, -12), (2, -12)]):
                    bolt.moveTo(bx, by) if k == 0 else bolt.lineTo(bx, by)
                bolt.close()
                c.drawPath(bolt, P(VOLT))
                c.restore()
            wa3 = e_back(prog(t, T["weight3"] - 0.2, T["weight3"] + 0.25))
            if wa3 > 0:
                weight_icon(c, 780, 1050, 0.8 * wa3, a=clamp(wa3 * 3))
            ne = e_back(prog(t, T["weight3"] + 0.1, T["weight3"] + 0.5))
            if ne > 0:                                                                      # a "not equal" sign drawn by hand
                for yy in (-22, 22):
                    c.drawLine(540 - 52 * ne, 1040 + yy * ne, 540 + 52 * ne, 1040 + yy * ne, P("#0B0B0B", 1, stroke=24 * ne))
                    c.drawLine(540 - 52 * ne, 1040 + yy * ne, 540 + 52 * ne, 1040 + yy * ne, P(WARN, 1, stroke=14 * ne))
                c.drawLine(540 - 34 * ne, 1040 + 62 * ne, 540 + 34 * ne, 1040 - 62 * ne, P("#0B0B0B", 1, stroke=24 * ne))
                c.drawLine(540 - 34 * ne, 1040 + 62 * ne, 540 + 34 * ne, 1040 - 62 * ne, P(WARN, 1, stroke=14 * ne))
            dq = e_back(prog(t, T["what3"] - 0.15, T["what3"] + 0.3))
            if dq > 0:
                dashed(c, 300, 1100, 380, 1180, "#FFFFFF", w=4, dash=12, gap=10, phase=-t * 100, a=0.7 * dq)
                c.save()
                c.translate(560, 1215)
                c.scale(dq, dq)
                lcd(c, 0, 0, 340, 92, "--.-", glow=0.3, col="#94A3B8")
                text(c, "?", 250, 44 - 8 * math.sin(t * 4), 110, HILITE, "Poppins-Black", stroke_color="#0B0B0B", stroke_w=10)
                c.restore()
        c.restore()
        foot(c, "#161E52")

    def ui_bridge(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.chip(540, 330, "bridge", T["four2"] - 0.2, T["weight2"] - 0.25, accent=COPPER, size=50)
            self.chip(540, 330, "unbal", T["weight2"] - 0.25, T["vs"] - 0.2, accent=HOTC, size=50)
            self.chip(540, 330, "smallv", T["vs"] - 0.2, s("break3") - 0.1, accent=VOLT, size=54)
            self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)
        else:
            self.chip(540, 330, "notw", s("break3") + 0.1, T["what3"] - 0.2, accent=WARN, size=50)
            self.chip(540, 330, "whatturn", T["what3"] - 0.2, s("fix3") - 0.1, accent=HILITE, size=50)
            x, y = self.wxy(ph, tw, 300, 1140)
            self.chip(x, y, "volt", T["volt3"], s("fix3") - 0.15, accent=VOLT, size=32)
            x, y = self.wxy(ph, tw, 780, 1140)
            self.chip(x, y, "weight", T["weight3"], s("fix3") - 0.15, accent="#94A3B8", size=32)
            self.badge("alert", T["b3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["b3"], 1.0)

    # ------------------------------------------------------------------ set: chip (fix3)
    def draw_chip(self, c, t):
        T, s = self.T, self.tl.s
        ph = "fix3"
        self.backdrop(c, ph)
        self.view(c, self.cam_for(ph, t))
        k0 = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.3))
        top, right, bot, left = (540, 488), (612, 560), (540, 632), (468, 560)
        c.save()
        c.translate(540, 560)
        c.scale(max(k0, 0.001), max(k0, 0.001))
        c.translate(-540, -560)
        for p0, p1, sg in ((top, left, 1), (top, right, -1), (left, bot, -1), (right, bot, 1)):
            strip_edge(c, p0, p1, sg, t, a=1.0, w=22)
        for (nx_, ny_) in (top, right, bot, left):
            c.drawCircle(nx_, ny_, 11, rad_paint(nx_ - 3, ny_ - 4, 16, ["#FFF3C4", "#E9C46A", "#9A6B12"]))
        c.drawLine(left[0], left[1], right[0], right[1], P("#8A97B0", 1, stroke=6))
        meter(c, 540, 560, 30, 0.45)
        c.restore()
        kc = e_back(prog(t, T["chip3"] - 0.2, T["chip3"] + 0.3))
        wr = prog(t, T["reads3"], T["reads3"] + 0.4)
        for wx in (468, 612):
            c.drawLine(wx, 560, wx, 707, P("#8A97B0", 1, stroke=7))
            if wr > 0:
                flow2(c, resample([(wx, 560), (wx, 707)], 24), t, VOLT, k=wr, n=3, speed=0.8, r=5.5)
        scan = max(0.0, min(prog(t, T["reads3"], T["reads3"] + 0.2), 1 - prog(t, T["volt4"] + 0.4, T["volt4"] + 0.7)))
        if kc > 0:
            c.save()
            c.translate(540, 830)
            c.scale(kc, kc)
            c.translate(-540, -830)
            ic_chip(c, 540, 830, 1.5, glow=scan, t=t)
            if scan > 0:
                sy = 830 - 90 + 180 * ((t - T["reads3"]) % 0.8) / 0.8
                c.drawRRect(rr(450, sy - 4, 180, 8, 4), P("#FFFFFF", 0.9 * scan))
                add_glow(c, 540, sy, 110, CYAN, 0.6 * scan)
            c.restore()
        sk = prog(t, T["shows"], T["shows"] + 0.4)
        c.drawLine(540, 955, 540, 1070, P("#8A97B0", 1, stroke=7))
        for i in range(6):
            yy = 970 + ((t * 150 + i * 19) % 114)
            if sk > 0:
                text(c, "1" if (int(t * 6) + i) % 2 else "0", 540 + (-34 if i % 2 else 34), yy + 12, 34, CYAN, "Poppins-Black",
                     a=sk * (1 - abs(yy - 1012) / 70))
        val = 72.4 * e_out(prog(t, T["num4"] - 0.1, T["num4"] + 0.7))
        txt = "--.-" if t < T["num4"] - 0.1 else "%04.1f" % val
        fl = max(0.0, 1 - abs(t - T["screen"]) / 0.5)
        lcd(c, 540, 1150, 440, 150, txt, glow=0.3 + 0.7 * fl, col=CYAN if t >= T["num4"] - 0.1 else "#64748B", size=104)
        c.restore()
        foot(c, "#161E52")

    def ui_chip(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 330, "chipreads", T["chip3"] - 0.3, T["shows"] - 0.3, accent=CYAN, size=50)
        self.chip(540, 330, "shows", T["shows"] - 0.3, s("break4") - 0.1, accent=GOOD, size=54)
        self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: old (break4, fix4)
    def draw_old(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if self.SETOF[ph] != "old":
            ph = "break4"
        self.backdrop(c, ph)
        self.view(c, self.cam_for(ph, t))
        bk = 1 - e_io(prog(t, s("fix4") - 0.25, s("fix4") + 0.1))
        fk = e_io(prog(t, s("fix4") - 0.1, s("fix4") + 0.3))
        if bk > 0:                                                                        # break4: an old dial scale, no chip, no power
            layer(c, bk)
            sl = 1 - e_back(prog(t, T["old4"] - 0.3, T["old4"] + 0.35))
            c.translate(0, 260 * sl)
            c.drawRRect(rr(180, 640, 740, 56, 24), lin_paint(0, 640, 0, 696, ["#F1F5F9", "#B5C0D3"]))
            c.drawRRect(rr(180, 640, 740, 56, 24), P("#FFFFFF", 0.7, stroke=3))
            c.drawRRect(rr(210, 696, 680, 260, 40), lin_paint(0, 696, 0, 956, ["#EFE6CF", "#CBBF9F", "#9C906F"]))
            c.drawRRect(rr(210, 696, 680, 260, 40), P("#FFFFFF", 0.5, stroke=3))
            for fx in (250, 770):
                c.drawRRect(rr(fx, 950, 80, 24, 9), P("#3B3F4D"))
            dial(c, 550, 826, 104, -112 + 5 * math.sin(t * 2.2))
            unlayer(c, bk)
            ci = e_back(prog(t, T["chip4"] - 0.3, T["chip4"] + 0.1)) * bk
            if ci > 0:
                c.save()
                c.translate(290, 470)
                c.scale(ci, ci)
                ic_chip(c, 0, 0, 0.9, t=t)
                c.restore()
                no_sign(c, 290, 470, 80, a=prog(t, T["chip4"] + 0.05, T["chip4"] + 0.35) * bk, t=t)
            bt = e_back(prog(t, T["power4"] - 0.3, T["power4"] + 0.1)) * bk
            if bt > 0:
                c.save()
                c.translate(690, 470)
                c.scale(bt, bt)
                battery(c, 0, 0, 1.15)
                c.restore()
                no_sign(c, 690, 470, 80, a=prog(t, T["power4"] + 0.05, T["power4"] + 0.35) * bk, t=t)
            q = e_back(prog(t, T["how4"] - 0.1, T["how4"] + 0.3)) * bk
            if q > 0:
                text(c, "?", 550, 586 - 10 * math.sin(t * 4), 130 * q, HILITE, "Poppins-Black", stroke_color="#0B0B0B", stroke_w=11)
        if fk > 0:                                                                        # fix4: four levers, a spring and a dial
            layer(c, fk)
            lv = e_back(prog(t, T["levers"] - 0.25, T["levers"] + 0.3))
            wd = e_io(prog(t, T["weight4"] + 0.1, T["weight4"] + 0.55))
            d = 36.0 * wd
            th = math.degrees(math.atan2(d, 360))
            sd = 0.194 * d
            c.drawRRect(rr(110, 790, 860, 48, 18), lin_paint(0, 790, 0, 838, ["#5B6A8A", "#2A3350", "#171C30"]))
            for ox, oy, al in ((-30, -26, 0.38), (0, 0, 1.0)):
                layer(c, al * clamp(lv * 3))
                c.translate(ox, oy)
                for fxp, sg in ((160, 1), (920, -1)):
                    tri = skia.Path()
                    tri.moveTo(fxp, 672)
                    tri.lineTo(fxp - 32, 790 - oy)
                    tri.lineTo(fxp + 32, 790 - oy)
                    tri.close()
                    c.drawPath(tri, lin_paint(0, 672, 0, 790, ["#94A3B8", "#475569"]))
                    c.save()
                    c.translate(fxp, 660)
                    c.rotate(th * sg)
                    c.drawRRect(rr(-24 if sg > 0 else -360, -12, 384, 24, 10), lin_paint(0, -12, 0, 12, STEEL))
                    c.restore()
                unlayer(c, al * clamp(lv * 3))
            for px, sg in ((230, 1), (850, -1)):
                ly = 660 + 70 * d / 360
                c.drawRRect(rr(px - 14, 560 + sd, 28, ly - 12 - 560 - sd, 5), lin_paint(px - 14, 0, px + 14, 0, ["#94A3B8", "#475569"]))
            c.drawRRect(rr(490, 672 + d, 100, 22, 8), lin_paint(0, 672, 0, 694, ["#CBD5E1", "#64748B"]))
            hot = max(0.0, 1 - abs(t - T["spring1"] - 0.2) / 0.5) + max(0.0, 1 - abs(t - T["spring2"] - 0.2) / 0.5)
            coil(c, 540, 694 + d, 790, 74, 7, a=clamp(lv * 3), hot=clamp(hot))
            c.drawRRect(rr(110, 500 + sd, 860, 60, 26), lin_paint(0, 500 + sd, 0, 560 + sd, GLASSC, [0.0, 0.5, 1.0]))
            c.drawRRect(rr(110, 500 + sd, 860, 60, 26), P("#FFFFFF", 0.7, stroke=3))
            wa = e_back(prog(t, T["weight4"] - 0.3, T["weight4"] + 0.05))
            if wa > 0:
                arrow_down(c, 540, 372, 488 + sd, 70, "#FB923C", a=clamp(wa * 3))
                text(c, "12", 680, 452 + sd, 60, "#FDBA74", "Poppins-Black", a=clamp(wa * 3), stroke_color="#0B0B0B", stroke_w=9)
            ta = e_back(prog(t, T["twelfth"] - 0.2, T["twelfth"] + 0.25))
            if ta > 0:
                arrow_down(c, 680, 700 + d, 782, 12, VOLT, a=clamp(ta * 3))
                text(c, "1", 680, 692 + d, 40, VOLT, "Poppins-Black", a=clamp(ta * 3), stroke_color="#0B0B0B", stroke_w=7)
            dk = e_back(prog(t, T["turned"] - 0.35, T["turned"] + 0.1))
            if dk > 0:
                nd = e_io(prog(t, T["turned"] - 0.05, T["dial"]))
                dashed(c, 540, 838, 540, 926, VOLT, w=5, dash=12, gap=10, phase=-t * 90, a=0.85 * clamp(dk))
                c.save()
                c.translate(540, 1040)
                c.scale(dk, dk)
                dial(c, 0, 0, 118, -112 + 160 * nd, glow=prog(t, T["dial"] - 0.2, T["dial"] + 0.2))
                c.restore()
            unlayer(c, fk)
        c.restore()
        foot(c, "#161E52")

    def ui_old(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "oldno", s("break4") + 0.1, T["how4"] - 0.2, accent=WARN, size=46)
            self.chip(540, 330, "howwork", T["how4"] - 0.2, s("fix4") - 0.1, accent=HILITE, size=54)
            self.badge("alert", T["b4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["b4"], 1.0)
        else:
            self.chip(540, 330, "levers", s("fix4") + 0.1, T["twelfth"] - 0.25, accent=COPPER, size=54)
            self.chip(540, 330, "twelfth", T["twelfth"] - 0.25, T["carry"] - 0.2, accent=VOLT, size=48)
            self.chip(540, 330, "spring", T["carry"] - 0.2, T["turned"] - 0.3, accent=CYAN, size=50)
            self.chip(540, 330, "dial", T["turned"] - 0.3, s("cta") - 0.1, accent=GOOD, size=50)
            x, y = self.wxy(ph, tw, 540, 610)
            self.chip(x, y, "div12", T["twelfth"] - 0.1, s("cta") - 0.15, accent=VOLT, size=56)
            self.badge("check", T["f4"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: show (cta, reveal, stat, closer, tag)
    def draw_show(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if self.SETOF[ph] != "show":
            ph = "cta"
        self.backdrop(c, ph, glow=0.2)
        self.view(c, self.cam_for(ph, t))
        x, y, w, h = SC
        xr = e_io(prog(t, T["rbend"] - 0.3, T["rbend"] + 0.2)) * (1 - e_io(prog(t, s("closer") - 0.1, s("closer") + 0.35)))
        scale_top(c, glass=1 - 0.78 * xr)
        cx0, cy0 = CHIP_XY[0], 925
        if xr > 0.01:                                                                    # the insides: four bars, four strips, one chip
            layer(c, xr)
            wires = []
            for i, (bx, by, sx, sy) in enumerate(CORNERS):
                x0, x1 = (bx, bx + 100) if sx > 0 else (bx - 100, bx)
                bar_top(c, x0, x1, by, 34)
                g = max(0.0, 1 - abs(t - (T["rbend"] + 0.1 * i)) / 0.45)
                if g > 0:
                    add_glow(c, (x0 + x1) / 2, by, 110, CYAN, 0.9 * g)
                ex = bx + sx * 100
                ey = 905 if by < 900 else 945
                wires.append([(ex, by), (ex, ey), (cx0 - sx * 54, ey)])
            for i, (bx, by, sx, sy) in enumerate(CORNERS):
                ka = e_back(prog(t, T["rstrips"] - 0.1 + 0.08 * i, T["rstrips"] + 0.3 + 0.08 * i))
                if ka > 0:
                    st = e_io(prog(t, T["rchange"], T["rchange"] + 0.5)) * (1 if i in (0, 3) else -0.8)
                    foil(c, bx + sx * 48, by, st, t, flow=0.0, scale=0.3 * ka, a=clamp(ka * 3))
            wk = e_io(prog(t, T["rflows"] - 0.4, T["rflows"] - 0.1))
            fl = prog(t, T["rflows"] - 0.1, T["rflows"] + 0.4)
            for wp in wires:
                stroke_pts(c, wp, "#8A97B0", 6, a=wk)
                if fl > 0:
                    flow2(c, resample(wp, 50), t, CYAN, k=fl, n=3, speed=0.5, r=5.5)
            kc = e_back(prog(t, T["rflows"] - 0.35, T["rflows"] - 0.05))
            if kc > 0:
                c.save()
                c.translate(cx0, cy0)
                c.scale(kc, kc)
                gl = max(prog(t, T["rchip"] - 0.1, T["rchip"] + 0.2) * (1 - prog(t, T["rreads"] + 0.6, T["rreads"] + 0.9)), 0.0)
                ic_chip(c, 0, 0, 0.8, glow=max(gl, 0.35 * (ph == "stat")), t=t)
                c.restore()
            unlayer(c, xr)
        val = 72.4 * e_out(prog(t, T["rnum"] - 0.1, T["rnum"] + 0.7))
        known = t >= T["rnum"] - 0.1
        flash = max(0.0, 1 - abs(t - T["rnum"] - 0.5) / 0.5) + max(0.0, 1 - abs(t - T["t_num"]) / 0.5)
        lcd(c, 540, 722, 200, 84, "%04.1f" % val if known else "--.-", glow=0.3 + 0.7 * clamp(flash),
            col=CYAN if known else "#64748B", size=62)
        fa = e_in(prog(t, s("closer") - 0.05, s("closer") + 0.4))
        for fx, mir in ((460, False), (640, True)):                                    # footprints, then bare feet at the closer
            if fa < 1:
                bare_foot(c, fx, 1010, 0.92, a=0.2 * (1 - fa), mirror=mir, col="#8EA2C4")
            if fa > 0:
                bare_foot(c, fx, 1010 - 420 * (1 - fa), 0.92, mirror=mir)
        pv = prog(t, T["stw"] - 0.2, T["stw"] + 0.3)
        if pv > 0 and ph == "stat":
            k = e_back(pv)
            c.save()
            c.translate(540, 1252)
            c.scale(k, k)
            v2.glass(c, -230, -50, 460, 100, r=28, a=clamp(pv * 3))
            text(c, "1/12", -62, 24, 66, VOLT, "Poppins-Black", a=clamp(pv * 3))
            coil(c, 130, -40, 40, 44, 5, a=clamp(pv * 3))
            c.restore()
        lg = e_back(prog(t, T["t_hold"] - 0.25, T["t_hold"] + 0.2)) * (1 if ph == "tag" else 0)
        if lg > 0:
            infl = e_io(prog(t, T["t_hold"], T["t_breath"] + 0.45))
            lungs(c, 540, 520, 1.0 * lg, infl, a=clamp(lg * 3))
            ns = prog(t, T["t_small"] - 0.15, T["t_small"] + 0.25)
            if ns > 0:
                arrow_down(c, 720, 690, 760, 18, WARN, a=ns)
                no_sign(c, 720, 725, 44, a=ns, t=t)
        c.restore()
        foot(c, "#161E52")

    def ui_show(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 330, "bendnum", s("reveal") + 0.1, T["rstrips"] - 0.3, accent=HILITE, size=50)
            self.chip(540, 330, "stripsflow", T["rstrips"] - 0.3, T["rchip"] - 0.25, accent=COPPER, size=50)
            self.chip(540, 330, "chipreads2", T["rchip"] - 0.25, s("stat") - 0.1, accent=CYAN, size=54)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)
        elif ph == "tag":
            self.chip(540, 330, "holding", s("tag") + 0.1, T["t_not"] - 0.3, accent=ACCENT, size=54)
            self.chip(540, 330, "nosmall", T["t_not"] - 0.3, self.duration + 1, accent=GOOD, size=54)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 90.0), -22), (T["four"], sfx.pop(61), -6), (T["four"] + 0.28, sfx.pop(62), -8),
              (T["bend"], sfx.thunk(63), -8), (T["every"], sfx.whoosh(0.35, True, 64), -12), (T["step"], sfx.thunk(65), -6)]
        ev += [(T["b1"], sfx.womp(), -10), (T["b1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 66), -6), (T["wears"], sfx.pop(67), -6),
               (T["strip"], sfx.sparkle(0.7, 8, 68), -10), (T["stretches"], sfx.whirr(0.6, 200.0, 320.0), -14),
               (T["fs"], sfx.charge_up(0.7), -12), (T["f1"], sfx.ding(), -8), (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["tiny"], sfx.tick(), -8), (T["how2"], sfx.pop(69), -6), (T["b2"], sfx.womp(), -10),
               (T["b2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, True, 70), -6), (T["four2"], sfx.pop(71), -6),
               (T["four2"] + 0.54, sfx.pop(72), -8), (T["diamond"], sfx.sparkle(0.8, 9, 73), -10),
               (T["weight2"], sfx.thud(0.3, 74), -8), (T["balance"], sfx.click(75), -6), (T["vs"], sfx.charge_up(0.7), -12),
               (T["f2"], sfx.ding(), -8), (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(T["volt3"], sfx.pop(76), -6), (T["weight3"], sfx.thud(0.3, 77), -8), (T["what3"], sfx.pop(78), -6),
               (T["b3"], sfx.womp(), -10), (T["b3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 79), -6), (T["chip3"], sfx.pop(80), -6),
               (T["reads3"], sfx.whirr(0.9, 220.0, 420.0), -14), (T["shows"], sfx.sparkle(0.8, 10, 81), -10),
               (T["num4"], sfx.charge_up(0.7), -12), (T["screen"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 82), -6), (T["chip4"], sfx.click(83), -4),
               (T["power4"], sfx.click(84), -4), (T["b4"], sfx.womp(), -10), (T["b4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["levers"], sfx.pop(85), -6), (T["weight4"], sfx.thud(0.3, 86), -8), (T["twelfth"], sfx.pop(87), -6),
               (T["spring2"], sfx.tick(), -8), (T["turned"], sfx.whirr(0.8, 200.0, 360.0), -14),
               (T["f4"], sfx.ding(), -8), (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(T["rbend"], sfx.pop(94), -6), (T["rnum"], sfx.sparkle(0.8, 9, 95), -10), (T["rstrips"], sfx.pop(96), -6),
               (T["rflows"], sfx.charge_up(0.7), -12), (T["rchip"], sfx.ding(), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, True, 97), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3), (T["stw"], sfx.pop(101), -4)]
        ev += [(T["cong2"], sfx.pop(102), -2), (T["cong2"], sfx.sparkle(1.4, 18, 103), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(T["t_hold"], sfx.pop(104), -6), (T["t_breath"], sfx.whoosh(0.5, True, 105), -12), (T["t_small"], sfx.womp(), -8)]
        return ev


NAME = "bathscale"
EPISODE = BathScale
