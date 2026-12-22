"""Small shared helpers for builds 172 (swamp cooler), 173 (car battery) and 174 (door closer): a lightning bolt, a thermometer, a
snowflake, one battery cell, the whole car battery, a coil spring, a front-view door with its closer, a fluorescent tube.
Scenes use  from b5util import *  after v2_base / b4util."""
from v2_base import *  # noqa: F401,F403
from b4util import *  # noqa: F401,F403


def bolt(c, x, y, s=1.0, col="#FACC15", a=1.0):
    """A lightning bolt, (x, y) = its middle, about 46 wide and 110 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    pts = [(10, -55), (-22, 5), (-2, 5), (-14, 55), (24, -12), (4, -12), (18, -55)]
    pts = [(x + px * s, y + py * s) for px, py in pts]
    poly(c, pts, "#0B0B0B", a, stroke=7 * s)
    poly(c, pts, col, a)


def thermo(c, x, y, h, k, a=1.0):
    """A thermometer: bulb centre (x, y), the tube goes up h pixels, k = 0..1 how full (blue when low, red when high)."""
    if a <= 0.01:
        return
    col = mix("#38BDF8", "#EF4444", clamp(k))
    c.drawRRect(rr(x - 15, y - h, 30, h, 15), P("#E2E8F0", 0.25 * a))
    c.drawRRect(rr(x - 8, y - h * clamp(k) - 6, 16, h * clamp(k) + 6, 8), P(col, a))
    c.drawCircle(x, y, 27, P(col, a))
    c.drawCircle(x - 8, y - 8, 7, P("#FFFFFF", 0.5 * a))
    c.drawRRect(rr(x - 15, y - h, 30, h, 15), P("#E2E8F0", 0.9 * a, stroke=3))
    for i in range(1, 6):
        c.drawLine(x + 20, y - h * i / 6, x + 32, y - h * i / 6, P("#E2E8F0", 0.7 * a, stroke=3))


def snowflake(c, x, y, r, a=1.0, rot=0.0, col="#E0F2FE"):
    if a <= 0.01 or r <= 1:
        return
    for i in range(6):
        ang = math.radians(rot + i * 60)
        ex, ey = x + r * math.cos(ang), y + r * math.sin(ang)
        c.drawLine(x, y, ex, ey, P(col, a, stroke=max(2.0, r * 0.12)))
        mx, my = x + r * 0.6 * math.cos(ang), y + r * 0.6 * math.sin(ang)
        for sgn in (-1, 1):
            a2 = ang + sgn * 0.8
            c.drawLine(mx, my, mx + r * 0.3 * math.cos(a2), my + r * 0.3 * math.sin(a2), P(col, a, stroke=max(2.0, r * 0.1)))


def coil_h(c, x0, x1, y, h=60, turns=7, a=1.0, col="#CBD5E1", w=9):
    """A horizontal coil spring from x0 to x1 (it looks shorter and tighter when x1 - x0 is small)."""
    if a <= 0.01 or x1 - x0 < 6:
        return
    n = turns * 2
    pts = [(x0, y)]
    for i in range(n):
        u = (i + 0.5) / n
        pts.append((lerp(x0, x1, u), y + (-h / 2 if i % 2 == 0 else h / 2)))
    pts.append((x1, y))
    p = path_of(pts)
    c.drawPath(p, P("#0B0B0B", 0.5 * a, stroke=w + 5))
    c.drawPath(p, P(col, a, stroke=w))
    c.drawPath(path_of([(px, py - 2) for px, py in pts]), P("#FFFFFF", 0.35 * a, stroke=w * 0.3))


LEAD, DIOX, ACID = "#64748B", "#7C2D12", "#D9F99D"


def cell(c, x, y, w, h, a=1.0, sulf=0.0, crack=0.0, bub=0.0, t=0.0):
    """One battery cell, top-left (x, y): a grey lead plate and a brown lead-dioxide plate in acid (sulf 0..1 = both turn pale and
    crusty, crack 0..1 = cracks run through them, bub = bubbles of working chemistry)."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x, y, w, h, 8), P("#0F172A", 0.8 * a))
    c.drawRect(R(x + 3, y + h * 0.22, w - 6, h * 0.78 - 3), P(ACID, 0.30 * a))
    pw = w * 0.2
    for px, col, pale in ((x + w * 0.2, LEAD, "#A8A29E"), (x + w * 0.62, DIOX, "#D6D3D1")):
        c.drawRRect(rr(px, y + h * 0.1, pw, h * 0.86, 4), P(mix(col, pale, sulf), a))
        c.drawLine(px + pw * 0.3, y + h * 0.14, px + pw * 0.3, y + h * 0.92, P("#FFFFFF", 0.22 * a, stroke=2))
        if sulf > 0.05:
            for j in range(7):
                yy = y + h * (0.2 + 0.1 * j)
                c.drawCircle(px + pw * (0.2 if j % 2 else 0.8), yy, 3 + 3 * sulf, P("#E7E5E4", 0.5 * sulf * a))
        if crack > 0.05:
            zz = [(px + pw * 0.5, y + h * 0.12), (px + pw * 0.15, y + h * 0.3), (px + pw * 0.85, y + h * 0.5), (px + pw * 0.2, y + h * 0.7),
                  (px + pw * 0.7, y + h * 0.9)]
            c.drawPath(path_of(zz[: 2 + int(3 * crack)]), P("#0B0B0B", a * clamp(crack * 2), stroke=3.5))
    for i in range(4):
        if bub > 0.01:
            u = (t * 0.7 + i * 0.27) % 1.0
            c.drawCircle(x + w * (0.4 + 0.07 * i) + 3 * math.sin(t * 5 + i), y + h * (0.95 - 0.7 * u), 3.5, P("#FFFFFF", 0.8 * bub * a * (1 - u)))


def battery_icon(c, x, y, s=1.0, a=1.0, t=0.0, glow=0.0, sulf=0.0, crack=0.0, bub=0.0, cells=6):
    """A car battery in cutaway, (x, y) = the middle of its bottom edge, 380 wide and 230 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-190, -230, 380, 230, 22), lin_paint(0, -230, 0, 0, ["#334155", "#1E293B"], None, a))
    c.drawRRect(rr(-190, -230, 380, 230, 22), P("#94A3B8", 0.8 * a, stroke=3))
    for px, sym, col in ((-120, "+", "#EF4444"), (120, "-", "#38BDF8")):
        c.drawRRect(rr(px - 30, -266, 60, 40, 8), P("#CBD5E1", a))
        text(c, sym, px, -222, 52, col, "Poppins-Black", a=a)
    n = cells
    cw = 340 / n - 5
    for i in range(n):
        cell(c, -170 + i * (340 / n) + 2, -200, cw, 160, a, sulf, crack, bub, t + i * 0.3)
    if glow > 0.01:
        add_glow(c, 0, -120, 260, "#FACC15", 0.35 * glow * a)
        for px in (-120, 120):
            add_glow(c, px, -250, 70, "#FACC15", 0.6 * glow * a)
    c.restore()


def door_front(c, x, y, s=1.0, a=1.0, ang=0.0, arm=True, glow=0.0):
    """A door seen from the front, (x, y) = the floor under the middle of the doorway; the doorway is 250 x 440 at s = 1, the door
    hinges on the left and opens toward you by ang degrees (0 = shut).  A grey closer box sits on the door's top corner."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    hx, w, h = -125, 250, 440
    c.drawRect(R(-150, -h - 24, 300, h + 24), P("#0B1220", a))                       # the doorway (dark room behind)
    if glow > 0.01:
        c.drawRect(R(-125, -h, 250, h), P("#FDE68A", 0.35 * glow * a))
    c.drawRRect(rr(-158, -h - 30, 316, 20, 4), P("#475569", a))                      # the header
    cs = math.cos(math.radians(ang))
    near = 1.0 + 0.10 * math.sin(math.radians(ang))
    xr = hx + w * cs
    top_r, bot_r = -h * near, 0.0 + h * (near - 1) * 0.0
    pts = [(hx, 0), (xr, bot_r), (xr, top_r), (hx, -h)]
    poly(c, pts, "#B7794A", a)
    for k in (0.12, 0.56):                                                           # two panels
        px0, px1 = lerp(hx, xr, 0.14), lerp(hx, xr, 0.86)
        c.drawPath(path_of([(px0, -h * (k + 0.04)), (px1, -h * near * (k + 0.04)), (px1, -h * near * (k + 0.38)), (px0, -h * (k + 0.38)),
                            (px0, -h * (k + 0.04))]), P("#7C4A21", 0.8 * a, stroke=5))
    c.drawCircle(lerp(hx, xr, 0.88), -h * 0.45 * near, 11, P("#E2E8F0", a))
    poly(c, pts, "#3B2410", 0.9 * a, stroke=4)
    top_y = lambda u: -h * (1 + (near - 1) * u)
    bx0, bx1 = lerp(hx, xr, 0.04), lerp(hx, xr, 0.36)
    c.drawRRect(rr(bx0, top_y(0.1) - 34, bx1 - bx0, 34, 5), P("#94A3B8", a))      # the closer box on the door's top
    c.drawRRect(rr(bx0, top_y(0.1) - 34, bx1 - bx0, 34, 5), P("#E2E8F0", 0.8 * a, stroke=2.5))
    if arm:
        ax, ay = bx1, top_y(0.3) - 20
        qx, qy = hx + w * 0.78, -h - 44                                              # the bracket on the header
        ex, ey = lerp(ax, qx, 0.5) + 26 * math.sin(math.radians(ang)), lerp(ay, qy, 0.5) - 8 - 28 * math.sin(math.radians(ang))
        c.drawPath(path_of([(ax, ay), (ex, ey), (qx, qy)]), P("#0B0B0B", 0.6 * a, stroke=13))
        c.drawPath(path_of([(ax, ay), (ex, ey), (qx, qy)]), P("#CBD5E1", a, stroke=8))
        c.drawCircle(ex, ey, 7, P("#64748B", a))
    c.restore()


def tube_icon(c, x, y, s=1.0, a=1.0, t=0.0, glow=1.0, ang=0.0):
    """A fluorescent tube lying flat, (x, y) = its middle, 440 long at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    g = glow * (0.92 + 0.08 * math.sin(t * 30))
    if g > 0.01:
        add_glow(c, 0, 0, 300, "#E0F2FE", 0.45 * g * a)
    c.drawRRect(rr(-210, -20, 420, 40, 20), P(mix("#475569", "#F8FAFC", clamp(g)), a))
    c.drawRRect(rr(-210, -20, 420, 40, 20), P("#E2E8F0", 0.9 * a, stroke=3))
    c.drawRRect(rr(-224, -16, 28, 32, 6), P("#94A3B8", a))
    c.drawRRect(rr(196, -16, 28, 32, 6), P("#94A3B8", a))
    c.restore()


# ---------------------------------------------------------------------------------------------- the frame every set shares
PANEL = (50, 560, 980, 640)
CY = 1090            # the floor line of the room


class Room5:
    """The same frame in every set of builds 172-174 (as tuningfork.py had it): the background and camera, a glass panel with a tiled wall
    and a floor, the foot.  A draw_<set> is  ph = self._begin(...); self._room(...); c.save(); c.clipRRect(...); ...; self._end(c)."""

    def _begin(self, c, t, ph, allowed, light=(540, 800)):
        if ph not in allowed:
            ph = allowed[0]
        self.post.light, self.post.rays, self.post.dust = light, 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        return ph

    def _end(self, c):
        c.restore()
        c.restore()
        self.foot(c)

    def _clip(self, c):
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)

    def _room(self, c, t, floor=True, wall=("#2A3152", "#1C2240"), floor_cols=("#5A4636", "#3A2C22")):
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, [wall[0], wall[1]], None, 0.92))
        tile_wall(c, 50, 560, 980, CY - 560, 70)
        if floor:
            c.drawRect(R(50, CY, 980, 1200 - CY), lin_paint(0, CY, 0, 1200, list(floor_cols)))
            c.drawRect(R(50, CY - 8, 980, 12), P("#8B6B4F"))
        c.restore()

    def _plain(self, c, t, ph, light=(540, 900), stars=0.7):
        """Start a set that has no room (the stat and tag sets): background, camera, the glass panel; ends with _end()."""
        self.post.light, self.post.rays, self.post.dust = light, 0.3, 0.4
        self.bg(c, t, stars)
        self.view(c, self.cam_for(ph, t))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)

    def pop_in(self, t, t0, dur=0.45):
        """A 0..1 pop-in (it overshoots a little)."""
        return e_back(prog(t, t0 - 0.1, t0 - 0.1 + dur))
