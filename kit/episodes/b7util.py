"""Small shared pictures for builds 178 (computer mouse), 179 (self-checkout) and 180 (lunar lander): an open hand seen from above, the
pointer arrow, a computer screen, a rubber ball with its rollers and slotted wheels, a camera lens, a speckled desk, a glossy slab, eyes that
look down, and (further down) the check-out kiosk, a scale pan, fruit and a bag, and the lander with its moon.  Scenes use
from b7util import *  after v2_base / b4util / b5util / b6util."""
from v2_base import *  # noqa: F401,F403
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403

SKIN, SKIN_HI, SKIN_INK = "#E8B48A", "#F0C29C", "#7C4A21"


# ---------------------------------------------------------------------------------------------- the mouse build
def hand_top(c, x, y, s=1.0, a=1.0, press=0.0, ang=0.0):
    """An open hand seen from above, fingers up, (x, y) = the middle of the palm; about 150 wide and 190 tall at s = 1.
    press 0..1 bends the fingers down a little (a click); ang turns the whole hand (degrees)."""
    if a <= 0.01 or s <= 0.01:
        return
    ink = P(SKIN_INK, 0.55 * a, stroke=3.5)
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    for xc, ln in ((-42, 66), (-14, 82), (14, 78), (42, 60)):                                   # fingers (behind the palm)
        top = -14 - ln + 14 * press
        c.drawRRect(rr(xc - 13, top, 26, ln + 30, 13), P(SKIN_HI, a))
        c.drawRRect(rr(xc - 13, top, 26, ln + 30, 13), ink)
    c.save()                                                                                  # thumb
    c.translate(-56, 40)
    c.rotate(-50)
    c.drawRRect(rr(-15, -70, 30, 92, 15), P("#E0A67A", a))
    c.drawRRect(rr(-15, -70, 30, 92, 15), ink)
    c.restore()
    c.drawRRect(rr(-62, -20, 124, 116, 40), lin_paint(0, -20, 0, 96, [SKIN_HI, SKIN], None, a))
    c.drawRRect(rr(-62, -20, 124, 116, 40), ink)
    c.restore()


def cursor_arrow(c, x, y, s=1.0, a=1.0):
    """The pointer arrow, (x, y) = its tip; about 28 wide and 43 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    pts = [(x + px * s, y + py * s) for px, py in ((0, 0), (0, 36), (9, 28), (16, 43), (23, 40), (16, 25), (28, 25))]
    poly(c, pts, "#0B0B0B", a, stroke=7 * s)
    poly(c, pts, "#FFFFFF", a)


def monitor_icon(c, x, y, s=1.0, a=1.0, content=None):
    """A computer screen seen from the front, (x, y) = the middle of its foot; about 380 wide and 342 tall at s = 1.  The glass is 352 x 236;
    content(c) draws on it in glass pixels ((0, 0) = its top left corner) and takes care of its own alpha."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-96, -16, 192, 16, 8), P("#475569", a))
    c.drawRect(R(-18, -84, 36, 72), lin_paint(-18, 0, 18, 0, ["#64748B", "#CBD5E1", "#475569"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-190, -342, 380, 270, 20), lin_paint(0, -342, 0, -72, ["#CBD5E1", "#64748B"], None, a))
    c.drawRRect(rr(-190, -342, 380, 270, 20), P("#0B1220", 0.85 * a, stroke=5))
    glass_ = rr(-176, -328, 352, 236, 10)
    c.drawRRect(glass_, lin_paint(0, -328, 0, -92, ["#16213F", "#0B1426"], None, a))
    if content is not None:
        c.save()
        c.clipRRect(glass_, doAntiAlias=True)
        c.translate(-176, -328)
        content(c)
        c.restore()
    c.restore()


def ball_icon(c, x, y, r, a=1.0, ang=0.0):
    """A rubber ball seen from above with pale specks that turn with ang (degrees)."""
    if a <= 0.01 or r <= 2:
        return
    c.drawCircle(x, y, r + 5, P("#0B1220", 0.85 * a))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.35, r * 1.5, ["#94A3B8", "#475569", "#1E293B"], [0.0, 0.5, 1.0], a))
    c.save()
    c.clipRRect(rr(x - r, y - r, 2 * r, 2 * r, r), doAntiAlias=True)
    c.translate(x, y)
    c.rotate(ang)
    rng = random.Random(11)
    for _ in range(9):
        th, rad_ = rng.uniform(0, 6.283), rng.uniform(0.2, 0.85) * r
        c.drawCircle(math.cos(th) * rad_, math.sin(th) * rad_, rng.uniform(0.05, 0.1) * r, P("#E2E8F0", 0.55 * a))
    c.restore()
    c.drawCircle(x - r * 0.38, y - r * 0.42, r * 0.17, P("#FFFFFF", 0.35 * a))
    c.drawCircle(x, y, r, P("#0B1220", 0.9 * a, stroke=4))


def roller_icon(c, x, y, ln, a=1.0, vertical=False, ang=0.0, dirt=0.0, th=30.0):
    """A thin rod (a roller) of length ln centred at (x, y); ang (degrees) slides its ridges along it; dirt 0..1 grows grey lint on it."""
    if a <= 0.01 or ln <= 4:
        return
    c.save()
    c.translate(x, y)
    if vertical:
        c.rotate(90)
    body = rr(-ln / 2, -th / 2, ln, th, th / 2)
    c.drawRRect(body, lin_paint(0, -th / 2, 0, th / 2, ["#E2E8F0", "#94A3B8", "#475569"], [0.0, 0.4, 1.0], a))
    n = 8
    for i in range(n):
        u = ((i / n) + ang / 360.0) % 1.0
        xx = -ln / 2 + 12 + u * (ln - 24)
        c.drawLine(xx, -th / 2 + 4, xx, th / 2 - 4, P("#0B1220", 0.4 * a, stroke=3))
    c.drawRRect(body, P("#0B1220", 0.85 * a, stroke=4))
    if dirt > 0.01:
        rng = random.Random(5)
        for i in range(9):
            if i / 9.0 > dirt:
                break
            dx = rng.uniform(-ln / 2 + 14, ln / 2 - 14)
            dy = rng.choice((-1, 1)) * th * 0.5
            rad_ = rng.uniform(6, 11)
            c.drawCircle(dx, dy, rad_, P(rng.choice(("#9CA3AF", "#6B7280", "#D1D5DB")), 0.95 * a))
            for k in range(3):                                                                  # a few hairs of lint
                ex, ey = dx + rng.uniform(-18, 18), dy + math.copysign(rng.uniform(10, 24), dy)
                c.drawLine(dx, dy, ex, ey, P("#E5E7EB", 0.9 * a, stroke=2.5))
    c.restore()


def slot_wheel(c, x, y, r, ang, a=1.0, slots=12):
    """A round disc with slots round its rim, ang in degrees."""
    if a <= 0.01 or r <= 2:
        return
    c.drawCircle(x, y, r + 4, P("#0B1220", 0.85 * a))
    c.drawCircle(x, y, r, lin_paint(x - r, y - r, x + r, y + r, ["#E2E8F0", "#94A3B8", "#64748B"], [0.0, 0.5, 1.0], a))
    for i in range(slots):
        th = math.radians(ang + i * 360.0 / slots)
        c.drawLine(x + math.cos(th) * r * 0.58, y + math.sin(th) * r * 0.58, x + math.cos(th) * r * 0.9, y + math.sin(th) * r * 0.9,
                   P("#0B1220", 0.92 * a, stroke=max(3.0, r * 0.13), cap="butt"))
    c.drawCircle(x, y, r * 0.22, P("#334155", a))
    c.drawCircle(x, y, r * 0.22, P("#0B1220", 0.9 * a, stroke=3))


def lens_cam(c, x, y, r, a=1.0, glow=0.0):
    """A camera lens seen from the front, (x, y) = its middle; glow 0..1 makes it flash."""
    if a <= 0.01 or r <= 2:
        return
    if glow > 0.01:
        add_glow(c, x, y, r * 2.6, "#7DD3FC", 0.55 * glow * a)
    c.drawCircle(x, y, r + 9, P("#0B1220", 0.9 * a))
    c.drawCircle(x, y, r + 4, P("#64748B", a))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.5, ["#7DD3FC", "#1D4ED8", "#0B1426"], [0.0, 0.5, 1.0], a))
    c.drawCircle(x, y, r * 0.45, P("#050912", a))
    c.drawCircle(x - r * 0.32, y - r * 0.32, r * 0.17, P("#FFFFFF", 0.85 * a))


def surface_dots(c, x0, y0, x1, y1, ox=0.0, oy=0.0, a=1.0, col="#94A3B8", n=46, seed=3, rmax=5.5):
    """A speckled surface (a desk) clipped to the rectangle and shifted by (ox, oy) pixels with wrap-around."""
    if a <= 0.01:
        return
    w, h = x1 - x0, y1 - y0
    rng = random.Random(seed)
    c.save()
    c.clipRect(R(x0, y0, w, h), doAntiAlias=True)
    for _ in range(n):
        u, v, r_, k = rng.random(), rng.random(), rng.uniform(2.0, rmax), rng.random()
        px, py = x0 + ((u * w + ox) % w), y0 + ((v * h + oy) % h)
        c.drawCircle(px, py, r_, P(mix(col, "#FFFFFF", 0.4 * k), a * (0.55 + 0.4 * k)))
    c.restore()


def dot_positions(x0, y0, x1, y1, ox=0.0, oy=0.0, n=14, seed=9):
    """The same speckles as surface_dots but as a list of (x, y) so that two pictures of a slid surface can be matched dot by dot."""
    w, h = x1 - x0, y1 - y0
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        u, v = rng.uniform(0.12, 0.88), rng.uniform(0.12, 0.88)
        out.append((x0 + u * w + ox, y0 + v * h + oy))
    return out


def glossy_slab(c, x0, y0, x1, y1, a=1.0, t=0.0, kind="stone"):
    """A slab seen from the side (a thin bar): kind stone = polished dark stone with streaks of light, glass = clear with a pale edge,
    pad = a printed pad (a pattern of small squares)."""
    if a <= 0.01 or x1 <= x0:
        return
    w, h = x1 - x0, y1 - y0
    body = rr(x0, y0, w, h, 8)
    if kind == "stone":
        c.drawRRect(body, lin_paint(0, y0, 0, y1, ["#64748B", "#1E293B"], None, a))
        c.save()
        c.clipRRect(body, doAntiAlias=True)
        for i in range(3):
            sx = x0 + ((i * 0.37 + t * 0.05) % 1.0) * (w + 80) - 40
            poly(c, [(sx, y0), (sx + 34, y0), (sx + 4, y1), (sx - 30, y1)], "#FFFFFF", 0.38 * a)
        c.restore()
    elif kind == "glass":
        c.drawRRect(body, lin_paint(0, y0, 0, y1, ["#BAE6FD", "#7DD3FC"], None, 0.4 * a))
        c.save()
        c.clipRRect(body, doAntiAlias=True)
        for i in range(2):
            sx = x0 + ((i * 0.5 + 0.2 + t * 0.04) % 1.0) * (w + 80) - 40
            poly(c, [(sx, y0), (sx + 22, y0), (sx - 2, y1), (sx - 24, y1)], "#FFFFFF", 0.5 * a)
        c.restore()
    else:
        c.drawRRect(body, lin_paint(0, y0, 0, y1, ["#FDE68A", "#D97706"], None, a))
        c.save()
        c.clipRRect(body, doAntiAlias=True)
        for i in range(int(w / 22)):
            c.drawRect(R(x0 + 6 + i * 22, y0 + 4, 10, h - 8), P("#7C2D12", 0.45 * a))
        c.restore()
    c.drawRRect(body, P("#0B1220", 0.85 * a, stroke=3.5))


def eyes_look(c, x, y, s=1.0, a=1.0, dx=0.0, dy=0.0, gap=62.0):
    """Two big cartoon eyes side by side, (x, y) = the middle between them; the pupils look toward (dx, dy) (-1..1)."""
    if a <= 0.01 or s <= 0.01:
        return
    for sx in (-1, 1):
        ex = x + sx * gap * s / 2.0
        c.drawOval(R(ex - 34 * s, y - 40 * s, 68 * s, 80 * s), P("#F8FAFC", a))
        c.drawOval(R(ex - 34 * s, y - 40 * s, 68 * s, 80 * s), P("#0B1220", 0.9 * a, stroke=4 * s))
        px, py = ex + dx * 13 * s, y + dy * 18 * s
        c.drawCircle(px, py, 17 * s, P("#0B1220", a))
        c.drawCircle(px - 5 * s, py - 6 * s, 5 * s, P("#FFFFFF", 0.9 * a))


def desk_top(c, x0, y0, x1, y1, a=1.0):
    """A desk seen from above: a soft panel with a lighter rim (the dots on it are surface_dots)."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x0, y0, x1 - x0, y1 - y0, 26), lin_paint(0, y0, 0, y1, ["#334066", "#232C4D"], None, a))
    c.drawRRect(rr(x0, y0, x1 - x0, y1 - y0, 26), P("#8FA3C8", 0.5 * a, stroke=4))


def mouse_body(c, x, y, s=1.0, a=1.0, click=0.0):
    """A computer mouse seen from above without its cable, (x, y) = the middle of the body, 170 wide and 260 tall at s = 1; click 0..1 lights
    the left button."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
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


def scope_traces(c, x, y, w, h, t, d=1.0, a=1.0, speed=0.9, cols=("#7DD3FC", "#F472B6")):
    """Two square-wave traces (A above, B below) in a dark window, (x, y) = its top left corner.  B follows A by a quarter turn when d = 1 and
    leads it when d = -1."""
    if a <= 0.01:
        return
    win = rr(x, y, w, h, 16)
    c.drawRRect(win, P("#050912", 0.92 * a))
    c.save()
    c.clipRRect(win, doAntiAlias=True)
    per = 130.0
    for row, (col, lag) in enumerate(((cols[0], 0.0), (cols[1], 0.25 * d))):
        yc = y + h * (0.29 + 0.44 * row)
        hh = h * 0.15
        pts = []
        for i in range(int(w / 2) + 1):
            xx = x + 2 * i
            ph_ = ((xx - x) / per + t * speed - lag) % 1.0
            pts.append((xx, yc - (hh if ph_ < 0.5 else -hh)))
        c.drawPath(path_of(pts), P("#0B1220", 0.8 * a, stroke=10))
        c.drawPath(path_of(pts), P(col, a, stroke=6))
    c.restore()
    c.drawRRect(win, P("#94A3B8", 0.7 * a, stroke=3))


# ---------------------------------------------------------------------------------------------- the self-checkout build
def bag_paper(c, x, y, s=1.0, a=1.0, k=1.0):
    """A brown paper bag standing on the ground, (x, y) = the middle of its bottom, 100 wide and 110 tall at s = 1."""
    if a <= 0.01 or s * k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * k, s * k)
    pts = [(-46, -110), (46, -110), (52, 0), (-52, 0)]
    poly(c, pts, "#0B1220", 0.8 * a, stroke=7)
    poly(c, pts, "#C08A52", a)
    poly(c, [(-46, -110), (0, -96), (46, -110), (40, -122), (-40, -122)], "#D9A46A", a)
    c.drawLine(0, -96, 0, -8, P("#7C4A21", 0.35 * a, stroke=3))
    c.drawLine(-46, -110, 46, -110, P("#7C4A21", 0.6 * a, stroke=4))
    c.restore()


def apple_icon(c, x, y, s=1.0, a=1.0):
    """A red apple, (x, y) = the middle of its bottom, about 76 wide and 84 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawCircle(-14, -38, 30, P("#DC2626", a))
    c.drawCircle(14, -38, 30, P("#DC2626", a))
    c.drawOval(R(-40, -70, 80, 66), rad_paint(-12, -52, 50, ["#F87171", "#DC2626", "#991B1B"], [0.0, 0.5, 1.0], a))
    c.drawOval(R(-40, -70, 80, 66), P("#0B1220", 0.8 * a, stroke=4))
    c.drawLine(0, -68, 4, -86, P("#713F12", a, stroke=6))
    poly(c, [(4, -80), (26, -92), (30, -76), (10, -72)], "#4ADE80", a)
    c.drawCircle(-14, -52, 6, P("#FFFFFF", 0.5 * a))
    c.restore()


def bread_icon(c, x, y, s=1.0, a=1.0):
    """A loaf of bread, (x, y) = the middle of its bottom, 140 wide and 66 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-70, -66, 140, 66, 30), lin_paint(0, -66, 0, 0, ["#E0A864", "#B7791F"], None, a))
    c.drawRRect(rr(-70, -66, 140, 66, 30), P("#0B1220", 0.8 * a, stroke=4))
    for dx in (-34, 0, 34):
        c.drawLine(dx - 8, -48, dx + 8, -24, P("#7C4A21", 0.7 * a, stroke=5))
    c.restore()


def bag_thin(c, x, y, s=1.0, a=1.0):
    """A thin see-through fruit bag lying flat with a knot, (x, y) = the middle of its bottom, 130 wide and 60 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-65, 0)
    pth.quadTo(-70, -60, -20, -56)
    pth.quadTo(10, -76, 24, -58)
    pth.quadTo(70, -56, 65, 0)
    pth.close()
    c.drawPath(pth, P("#E0F2FE", 0.55 * a))
    c.drawPath(pth, P("#BAE6FD", 0.95 * a, stroke=4))
    c.drawCircle(14, -64, 7, P("#BAE6FD", a))
    c.restore()


def kiosk_icon(c, x, y, s=1.0, a=1.0, scan=0.0, lamp=0.0, bag=0.0, screen=None, eye=0.0):
    """A self-checkout machine seen from the front, (x, y) = the middle of its foot (the column); the column is 208 wide and the machine is
    500 tall at s = 1, with the bagging shelf out to the right (to x + 340).  scan 0..1 sweeps the red scan line over the scanner window; lamp
    0..1 lights the amber lamp on top; bag 0..1 sets a paper bag on the shelf; screen(c) draws on the glass in glass pixels (176 x 126, (0, 0) =
    its top left corner)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ink = P("#0B1220", 0.85 * a, stroke=5)
    c.drawRRect(rr(236, -178, 18, 178, 4), P("#64748B", a))                                   # the shelf leg
    c.drawRRect(rr(-120, -22, 240, 22, 8), P("#475569", a))                                    # plinth
    c.drawRRect(rr(104, -184, 76, 20, 6), P("#64748B", a))                                     # the arm to the shelf
    c.drawRRect(rr(-104, -340, 208, 322, 26), lin_paint(-104, 0, 104, 0, ["#E2E8F0", "#CBD5E1", "#94A3B8"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-104, -340, 208, 322, 26), ink)
    c.drawRRect(rr(-98, -500, 196, 170, 20), lin_paint(0, -500, 0, -330, ["#475569", "#1E293B"], None, a))
    c.drawRRect(rr(-98, -500, 196, 170, 20), ink)
    glass_ = rr(-88, -490, 176, 126, 12)
    c.drawRRect(glass_, lin_paint(0, -490, 0, -364, ["#1E3A8A", "#0B1426"], None, a))
    c.save()
    c.clipRRect(glass_, doAntiAlias=True)
    c.translate(-88, -490)
    if screen is not None:
        screen(c)
    else:
        c.drawRRect(rr(14, 14, 148, 16, 6), P("#7DD3FC", 0.8 * a))
        for i in range(3):
            c.drawRRect(rr(14 + i * 52, 46, 44, 44, 8), P("#38BDF8", 0.55 * a))
    c.restore()
    c.drawRRect(glass_, P("#0B1220", 0.9 * a, stroke=3))
    c.drawRRect(rr(-18, -528, 36, 30, 10), P(mix("#78350F", "#FDE68A", lamp), a))             # the lamp
    c.drawRRect(rr(-18, -528, 36, 30, 10), P("#0B1220", 0.85 * a, stroke=4))
    if lamp > 0.01:
        add_glow(c, 0, -514, 120, "#FBBF24", 0.7 * lamp * a)
    c.drawRRect(rr(-84, -318, 168, 56, 12), P("#0F172A", a))                                  # the scanner
    c.drawRRect(rr(-70, -308, 140, 30, 8), P("#050912", a))
    if scan > 0.01:
        yy = -308 + 4 + 22 * (0.5 + 0.5 * math.sin(scan * 18.0))
        c.drawLine(-62, yy, 62, yy, P("#EF4444", a, stroke=4))
        add_glow(c, 0, yy, 90, "#EF4444", 0.35 * a)
    c.drawRRect(rr(-84, -236, 74, 60, 10), P("#334155", a))                                   # card reader
    for i in range(6):
        c.drawRRect(rr(-76 + (i % 3) * 22, -226 + (i // 3) * 22, 16, 16, 4), P("#94A3B8", 0.9 * a))
    c.drawRRect(rr(10, -222, 76, 18, 6), P("#0F172A", a))                                      # receipt slot
    c.drawRRect(rr(150, -202, 190, 22, 8), lin_paint(0, -202, 0, -180, ["#F1F5F9", "#94A3B8"], None, a))   # the bagging shelf
    c.drawRRect(rr(150, -202, 190, 22, 8), ink)
    if bag > 0.01:
        bag_paper(c, 245, -202, 1.0, a, clamp(bag))
    c.restore()


def barcode_icon(c, x, y, w=100.0, h=60.0, a=1.0):
    """A barcode label (white with black bars), (x, y) = its middle."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 6), P("#F8FAFC", a))
    rng = random.Random(8)
    xx = x - w / 2 + 8
    while xx < x + w / 2 - 10:
        bw = rng.choice((2.0, 3.0, 5.0))
        c.drawRect(R(xx, y - h / 2 + 7, bw, h - 14), P("#0B1220", a))
        xx += bw + rng.choice((2.0, 3.0, 4.0))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 6), P("#0B1220", 0.8 * a, stroke=2.5))


def pack_item(c, x, y, s=1.0, a=1.0, col="#F59E0B"):
    """A boxed item with a barcode label, (x, y) = the middle of its bottom, 100 wide and 120 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-50, -120, 100, 120, 10), lin_paint(0, -120, 0, 0, [mix(col, "#FFFFFF", 0.25), col], None, a))
    c.drawRect(R(-50, -104, 100, 20), P("#FFFFFF", 0.35 * a))
    c.drawRRect(rr(-50, -120, 100, 120, 10), P("#0B1220", 0.85 * a, stroke=4))
    barcode_icon(c, 0, -40, 72, 40, a)
    c.restore()


def scale_pan(c, x, y, s=1.0, a=1.0, press=0.0):
    """A scale: a foot, a spring and a flat pan on top, (x, y) = the middle of the foot; the pan is 300 wide and its top is 150 above the foot
    (pressed down by up to 40 when press = 1)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    top = -150.0 + 40.0 * clamp(press)
    c.drawRRect(rr(-130, -18, 260, 18, 8), P("#475569", a))
    pts = [(-40, -18)]
    n = 6
    for i in range(n * 2):
        pts.append((40 if i % 2 == 0 else -40, -18 + (top + 22 + 18) * (i + 1) / (n * 2 + 1)))
    pts.append((0, top + 22))
    poly(c, pts, "#0B0B0B", 0.5 * a, stroke=14, close=False)
    poly(c, pts, "#CBD5E1", a, stroke=8, close=False)
    c.drawRRect(rr(-150, top, 300, 22, 10), lin_paint(0, top, 0, top + 22, ["#F1F5F9", "#94A3B8"], None, a))
    c.drawRRect(rr(-150, top, 300, 22, 10), P("#0B1220", 0.85 * a, stroke=4))
    c.restore()


def staff_icon(c, x, y, s=1.0, a=1.0, t=0.0, walk=1.0):
    """A shop worker seen from the front in a green vest, (x, y) = the middle of the feet; about 100 wide and 270 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sw = math.sin(t * 7.0) * 10.0 * walk
    bob = abs(math.sin(t * 7.0)) * 6.0 * walk
    ink = P("#0B1220", 0.85 * a, stroke=4)
    for lx, ph_ in ((-20, 1.0), (20, -1.0)):                                                  # legs
        c.drawRRect(rr(lx - 14, -112 - bob + sw * ph_ * 0.0, 28, 112 - 0 + sw * ph_ * 0.0 * 0, 10), P("#334155", a))
        c.drawRRect(rr(lx - 20, -14 + sw * ph_ * 0.2, 40, 14, 6), P("#0F172A", a))
    c.drawRRect(rr(-44, -214 - bob, 88, 118, 22), P("#1E3A8A", a))                             # shirt
    c.drawRRect(rr(-44, -214 - bob, 88, 118, 22), ink)
    c.drawRRect(rr(-34, -204 - bob, 68, 100, 16), P("#34D399", a))                             # vest
    c.drawLine(0, -204 - bob, 0, -106 - bob, P("#065F46", 0.6 * a, stroke=3))
    for sx in (-1, 1):                                                                         # arms
        c.drawRRect(rr(sx * 52 - 11, -204 - bob, 22, 90 + sw * sx * 0.6, 11), P("#1E3A8A", a))
        c.drawCircle(sx * 52, -112 - bob + sw * sx * 0.6, 12, P(SKIN, a))
    c.drawCircle(0, -246 - bob, 32, P(SKIN, a))
    c.drawCircle(0, -246 - bob, 32, ink)
    c.drawArc(R(-34, -290 - bob, 68, 50), 180, 180, True, P("#EF4444", a))                    # a cap
    c.drawCircle(-11, -246 - bob, 4, P("#0B1220", a))
    c.drawCircle(11, -246 - bob, 4, P("#0B1220", a))
    c.drawArc(R(-12, -242 - bob, 24, 16), 20, 140, False, P("#0B1220", a, stroke=3))
    c.restore()


def newspaper_icon(c, x, y, s=1.0, a=1.0, ang=0.0):
    """A newspaper page, (x, y) = its middle, 150 wide and 190 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-75, -95, 150, 190, 8), P("#0B1220", 0.45 * a))
    c.drawRRect(rr(-72, -92, 144, 184, 8), P("#F1F5F9", a))
    c.drawRect(R(-58, -76, 116, 26), P("#1E293B", a))
    c.drawRect(R(-58, -40, 52, 46), P("#94A3B8", a))
    for i in range(4):
        c.drawLine(2, -34 + i * 14, 58, -34 + i * 14, P("#64748B", a, stroke=4))
    for i in range(5):
        c.drawLine(-58, 18 + i * 14, 58, 18 + i * 14, P("#64748B", a, stroke=4))
    c.drawRRect(rr(-72, -92, 144, 184, 8), P("#0B1220", 0.8 * a, stroke=4))
    c.restore()


def chess_clock_icon(c, x, y, s=1.0, a=1.0, press=0.0, t=0.0):
    """A chess clock seen from the front, (x, y) = the middle of its bottom, 340 wide and 160 tall at s = 1; press -1..1 pushes the left (-1)
    or the right (+1) button down."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-170, -120, 340, 120, 20), lin_paint(0, -120, 0, 0, ["#B45309", "#78350F"], None, a))
    c.drawRRect(rr(-170, -120, 340, 120, 20), P("#0B1220", 0.85 * a, stroke=5))
    for sx, pr in ((-1, press < -0.3), (1, press > 0.3)):
        yb = -138 + (14 if pr else 0)
        c.drawRRect(rr(sx * 92 - 38, yb, 76, 22, 8), P("#EF4444" if pr else "#CBD5E1", a))
        c.drawRRect(rr(sx * 92 - 38, yb, 76, 22, 8), P("#0B1220", 0.85 * a, stroke=3))
        fx, fy = sx * 92, -62
        c.drawCircle(fx, fy, 48, P("#F8FAFC", a))
        c.drawCircle(fx, fy, 48, P("#0B1220", 0.85 * a, stroke=4))
        for i in range(12):
            an = math.radians(i * 30)
            c.drawLine(fx + 38 * math.sin(an), fy - 38 * math.cos(an), fx + 44 * math.sin(an), fy - 44 * math.cos(an), P("#0B1220", a, stroke=3))
        run = (sx * press > 0.3)
        ah = math.radians(40 + 20 * sx + (t * 12.0 if run else 0.0))
        c.drawLine(fx, fy, fx + 26 * math.sin(ah), fy - 26 * math.cos(ah), P("#0B1220", a, stroke=5))
        c.drawLine(fx, fy, fx + 36 * math.sin(ah * 6.0), fy - 36 * math.cos(ah * 6.0), P("#EF4444", a, stroke=3))
    c.restore()


# ---------------------------------------------------------------------------------------------- the lunar lander build
def moon_ground(c, y, a=1.0, x0=50.0, x1=1030.0, seed=2, crater_a=1.0):
    """The grey moon ground seen from the side, its top edge at y, down past the bottom of the panel (1200)."""
    if a <= 0.01:
        return
    c.drawRect(R(x0, y, x1 - x0, 1230 - y), lin_paint(0, y, 0, 1230, ["#B8BEC9", "#8B93A1", "#4B5563"], [0.0, 0.3, 1.0], a))
    c.drawLine(x0, y + 1, x1, y + 1, P("#E5E7EB", 0.9 * a, stroke=4))
    rng = random.Random(seed)
    for _ in range(6):
        cx_ = rng.uniform(x0 + 70, x1 - 70)
        cy_ = y + rng.uniform(34, max(40.0, 1190 - y))
        w_, h_ = rng.uniform(70, 150), rng.uniform(14, 26)
        c.drawOval(R(cx_ - w_ / 2, cy_ - h_ / 2, w_, h_), P("#6B7280", 0.75 * a * crater_a))
        c.drawArc(R(cx_ - w_ / 2, cy_ - h_ / 2, w_, h_), 190, 150, False, P("#D1D5DB", 0.5 * a * crater_a, stroke=3))


def lander_icon(c, x, y, s=1.0, a=1.0, t=0.0, flame=0.0, probe=0.0, lamp=0.0, crumple=0.0, tilt=0.0):
    """The lunar lander seen from the side, (x, y) = the middle between its two front footpads at their bottom edge; about 300 wide and 270 tall
    at s = 1.  flame 0..1 = the engine exhaust pointing down (its size); probe 0..1 lowers a long rod under each footpad (up to 60 px);
    lamp 0..1 lights the cabin lamp; crumple 0..1 squashes the legs by up to 18; tilt turns the whole lander (degrees)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    ink = P("#0B1220", 0.85 * a, stroke=4)
    cr = 18.0 * clamp(crumple)
    if flame > 0.02:                                                                           # the exhaust, behind everything
        c.save()
        c.translate(0, -34 + cr)
        c.rotate(180)
        flame_icon(c, 0, 0, 1.3 * flame, a, t)
        c.restore()
        add_glow(c, 0, 10 + cr + 40 * flame, 110 * flame, "#FDE68A", 0.35 * a)
    for sx in (-1, 1):                                                                         # the back legs
        c.drawLine(sx * 30, -118 + cr, sx * 84, -16, P("#64748B", a, stroke=6))
    for sx in (-1, 1):                                                                         # the front legs, struts, footpads, probes
        tx, ty = sx * 66, -112 + cr
        fx, fy = sx * 128, -12.0
        if probe > 0.02:
            c.drawLine(fx, fy + 6, fx, fy + 6 + 60 * probe, P("#0B1220", 0.6 * a, stroke=8))
            c.drawLine(fx, fy + 6, fx, fy + 6 + 60 * probe, P("#E2E8F0", a, stroke=4))
        c.drawLine(sx * 30, -100 + cr, sx * 104, -52 + 0.4 * cr, P("#94A3B8", a, stroke=5))
        c.drawLine(tx, ty, fx, fy, P("#0B1220", 0.7 * a, stroke=13))
        c.drawLine(tx, ty, fx, fy, P("#CBD5E1", a, stroke=8))
        c.drawOval(R(fx - 34, fy - 6, 68, 18), P("#475569", a))
        c.drawOval(R(fx - 34, fy - 6, 68, 18), P("#0B1220", 0.8 * a, stroke=3))
    c.drawPath(path_of([(-24, -78 + cr), (24, -78 + cr), (40, -34 + cr), (-40, -34 + cr)]), P("#334155", a))        # engine bell
    c.drawPath(path_of([(-24, -78 + cr), (24, -78 + cr), (40, -34 + cr), (-40, -34 + cr), (-24, -78 + cr)]), P("#0B1220", 0.85 * a, stroke=3))
    body = rr(-86, -152 + cr, 172, 74, 16)                                                     # the lower body in gold foil
    c.drawRRect(body, lin_paint(0, -152 + cr, 0, -78 + cr, ["#FDE68A", "#F59E0B", "#B45309"], [0.0, 0.5, 1.0], a))
    for i in range(-3, 4):
        c.drawLine(i * 24, -146 + cr, i * 24 + 8, -84 + cr, P("#92400E", 0.35 * a, stroke=3))
    c.drawRRect(body, ink)
    top = rr(-58, -236 + cr, 116, 88, 24)                                                      # the cabin
    c.drawRRect(top, lin_paint(0, -236 + cr, 0, -148 + cr, ["#F1F5F9", "#94A3B8"], None, a))
    c.drawRRect(top, ink)
    c.drawRRect(rr(-38, -214 + cr, 46, 38, 12), P("#0B1426", a))
    c.drawRRect(rr(-38, -214 + cr, 46, 38, 12), P("#7DD3FC", 0.55 * a, stroke=3))
    c.drawCircle(34, -192 + cr, 10, P(mix("#78350F", "#FDE047", lamp), a))
    if lamp > 0.02:
        add_glow(c, 34, -192 + cr, 70, "#FDE047", 0.8 * lamp * a)
    c.drawLine(30, -236 + cr, 48, -272 + cr, P("#CBD5E1", a, stroke=4))
    c.drawCircle(48, -274 + cr, 7, P("#E2E8F0", a))
    c.restore()
