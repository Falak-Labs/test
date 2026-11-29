"""Episode 118 - the King Fahd Causeway, the road across the sea from Saudi Arabia to Bahrain (about 25 km: five
bridges totalling about 12.4 km and seven embankments of sand and rock in the shallower water, with the border on
embankment No. 4, a man-made island in the middle with its two tower restaurants; opened November 1986 after building
from 1982; concrete chosen against the hot salty Gulf and test pieces kept in submerged, tidal and air zones; Wikipedia,
Road Traffic Technology, Structurae, Saudipedia, ACI SP-109 1988, Creamer Media).  v2 look, look-3 finish.

Sets: sea (hook: close on the border island with its two towers at dusk, then up and back over the whole road; break1:
from the Saudi shore, no road, Bahrain far out on the horizon; cta; reveal: the land strips and the bridges light up,
then the island; stat; closer: along the long bridge to the island, for the cover), build (fix1: a cut across the
sea: a dredger sprays sand until a strip of land rises above the water; break2: waves wash the sand away; fix2: big
rocks on its sides break the waves), deep (break3: from above, the deep channel and a wall of sand that stops the
flow; fix3: the wall becomes a bridge and the water flows under it), salt (break4: a cut through a pier, salt creeps
in and the steel rusts and cracks it; fix4: a dense concrete the salt bounces off, test blocks in the sea for years),
tag (four years of building, then a holiday queue at the border).
Screen space in the 2D sets; the sea set projects the world (X across, Z along the road, Y up, in km) through a
simple camera. Captions sit at y 1330, so the pictures keep what matters above y 1240.
"""
from v2_base import *  # noqa: F401,F403

HOR = 470                                            # the horizon in the sea set
FOC = 1000.0
SEGS = [(0.0, 1.3, "L"), (1.3, 2.25, "B"), (2.25, 3.6, "L"), (3.6, 5.6, "B"), (5.6, 6.9, "L"), (6.9, 12.1, "B"),
        (12.1, 13.6, "I"), (13.6, 16.9, "B"), (16.9, 17.9, "L"), (17.9, 20.6, "N"), (20.6, 21.6, "L"),
        (21.6, 22.55, "B"), (22.55, 25.0, "L")]
SAND = ("#EAD5A2", "#CFB37C", "#A88C58")
ROCK = ("#8E8879", "#6C675A", "#4D493F")
ROAD = "#3B3F4A"
DECK = ("#B9BEC8", "#8E95A3", "#5E6573")
TOWER = ("#D9D0BE", "#9C9283")
CONC = ("#B7B5AE", "#9A978E", "#77746C")
RUST = ("#D9772B", "#A8501C")
SALT = "#F8FAFC"


def road_x(z):
    return 0.45 * math.sin(z / 25.0 * math.pi * 1.2 + 0.3) - 0.25


class Cam:
    def __init__(self, x, z, h, foc=FOC, hor=HOR):
        self.x, self.z, self.h, self.f, self.hor = x, z, h, foc, hor

    def p(self, X, Z, Y=0.0):
        d = max(Z - self.z, 0.05)
        return 540 + self.f * (X - self.x) / d, self.hor + self.f * (self.h - Y) / d

    def k(self, Z):                                   # pixels per km at depth Z
        return self.f / max(Z - self.z, 0.05)


def cam_mix(a, b, k):
    k = clamp(k)
    return Cam(lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k))


def _zs(cam, z0, z1):
    a, b = max(z0, cam.z + 0.22), z1
    if b <= a:
        return []
    out, z = [], a
    while z < b:
        out.append(z)
        z += max(0.025, (z - cam.z) * 0.045)
    out.append(b)
    return out


def band(c, cam, z0, z1, hw, paint, y=0.0, dx=0.0):
    """A strip along the road from z0 to z1 (km), half width hw (km), at height y."""
    zs = _zs(cam, z0, z1)
    if len(zs) < 2:
        return None
    pts = [cam.p(road_x(z) + dx - hw, z, y) for z in zs] + [cam.p(road_x(z) + dx + hw, z, y) for z in reversed(zs)]
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    c.drawPath(p, paint)
    return p


def blob(c, cam, cx, cz, rx, rz, paint, wob=0.0, seed=1, n=40):
    """A rounded island (ellipse in world X/Z with a wobble) projected to the screen."""
    rng = random.Random(seed)
    ph = [rng.uniform(0, 6.28) for _ in range(3)]
    p = skia.Path()
    first = True
    for i in range(n + 1):
        a = i / n * 2 * math.pi
        r = 1 + wob * (0.5 * math.sin(3 * a + ph[0]) + 0.3 * math.sin(5 * a + ph[1]) + 0.2 * math.sin(7 * a + ph[2]))
        X, Z = cx + rx * r * math.cos(a), cz + rz * r * math.sin(a)
        if Z < cam.z + 0.22:
            Z = cam.z + 0.22
        q = cam.p(X, Z)
        if first:
            p.moveTo(*q)
            first = False
        else:
            p.lineTo(*q)
    p.close()
    c.drawPath(p, paint)
    return p


def seg_kind(z):
    for a, b, k in SEGS:
        if a <= z < b:
            return k
    return "L"


def sea_world(c, t, cam, road=1.0, lit=0.0, night=0.0, hl_land=0.0, hl_bridge=0.0, hl_island=0.0, cars=1.0,
              towers_lit=0.0):
    """The Gulf at golden hour from the camera: sky, sun, the Bahrain coast on the horizon, the sea, the causeway's
    land strips (sand with rock edges) and bridges (a deck on legs with its shadow), the border island with its two
    towers, Umm an Nasan, cars. road 0..1 draws the causeway; hl_* light up the land, the bridges and the island."""
    sky_cols = [mix("#253A75", "#0B1430", night), mix("#8C5A8E", "#26244E", night), mix("#F6A35E", "#6B4A6A", night)]
    vrect(c, 0, 0, W, HOR + 2, sky_cols, [0.0, 0.62, 1.0])
    sx, sy = 255, HOR - 46 + 30 * night
    if night < 0.95:
        add_glow(c, sx, sy, 260, "#FFB25E", 0.55 * (1 - night))
        c.drawCircle(sx, sy, 34, P("#FFE3A3", 1 - night))
    for i, (px, py, s_) in enumerate(((180, 250, 0.9), (620, 180, 0.7), (960, 300, 0.6))):
        v2.cloud(c, (px + t * (4 + i)) % (W + 500) - 200, py, s_, body=mix("#5A4374", "#1A1A38", night),
                 rim=mix("#FFB27A", "#3A3460", night), a=0.75, seed=i + 3)
    # the sea
    c.drawRect(R(0, HOR, W, H - HOR), lin_paint(0, HOR, 0, H, [mix("#E7A06A", "#3A3557", night), mix("#2A8E9C", "#123846", night),
                                                                mix("#156C80", "#0A2633", night)], [0.0, 0.25, 1.0]))
    for j in range(26):                                  # the sun's path on the water
        y = HOR + 6 + j * j * 1.6
        if y > H:
            break
        w_ = 18 + j * 7
        x = sx + math.sin(t * 2 + j * 1.7) * (4 + j)
        c.drawRect(R(x - w_ / 2, y, w_, 2 + j * 0.25), P("#FFD9A0", (0.5 - j * 0.017) * (1 - night)))
    for j in range(34):                                  # ripples, thinner far away
        Z = cam.z + 0.4 + (j * 0.9) ** 1.25
        y = cam.p(0, Z)[1]
        if y > H:
            continue
        w_ = cam.k(Z) * 0.9
        x0 = (j * 173 + t * 12 * (1 + j % 3)) % (W + 400) - 200
        c.drawLine(x0, y, x0 + w_, y, P("#BFF3EE", 0.10 + 0.06 * (j % 2), stroke=max(1.0, cam.k(Z) * 0.006)))
    # Bahrain on the horizon, the Saudi shore near
    coast = skia.Path()
    q0 = cam.p(-30, 25.6)
    coast.moveTo(-50, q0[1])
    for X in range(-30, 31, 2):
        coast.lineTo(*cam.p(X, 25.6 + 0.4 * math.sin(X * 0.7)))
    coast.lineTo(W + 50, HOR - 1)
    coast.lineTo(-50, HOR - 1)
    coast.close()
    c.drawPath(coast, lin_paint(0, HOR, 0, max(HOR + 4, q0[1] + 30), [mix("#D79A7E", "#2A2440", night),
                                                                        mix("#B69C73", "#1C1A2A", night)]))
    rng = random.Random(5)
    for i in range(34):                                  # buildings and lights on the Bahrain coast
        X = rng.uniform(-6, 6)
        q = cam.p(X, rng.uniform(26.0, 30.0))
        hgt = rng.uniform(3, 14) * (cam.k(27.0) / 40.0)
        c.drawRect(R(q[0], q[1] - hgt, max(2, hgt * 0.35), hgt), P(mix("#5B4C53", "#151424", night)))
        if night > 0 or lit > 0:
            add_glow(c, q[0], q[1] - hgt * 0.6, 5, "#FFD98A", 0.7 * max(night, lit))
    if cam.z < 0.4:                                     # the Saudi shore in front of the camera
        zt = 0.25
        if zt > cam.z + 0.22:
            pth = skia.Path()
            pth.moveTo(-50, H)
            for X in range(-12, 13):
                pth.lineTo(*cam.p(X * 0.5, zt + 0.05 * math.sin(X * 1.3)))
            pth.lineTo(W + 50, H)
            pth.close()
            c.drawPath(pth, lin_paint(0, HOR, 0, H, [SAND[1], SAND[2]]))
    nat = blob(c, cam, road_x(19.2) - 0.3, 19.25, 1.6, 1.5, P(mix("#B79C6A", "#2E2B2A", night)), wob=0.25, seed=4)  # Umm an Nasan
    if nat is not None:
        rng = random.Random(8)
        for i in range(40):
            X, Z = road_x(19.2) - 0.3 + rng.uniform(-1.3, 1.3), 19.25 + rng.uniform(-1.2, 1.2)
            if Z > cam.z + 0.3:
                q = cam.p(X, Z)
                c.drawCircle(q[0], q[1], max(1.0, cam.k(Z) * 0.03), P(mix("#4E7B3A", "#1E2A1E", night), 0.9))
    if road <= 0:
        return
    a = clamp(road)
    # shallow water glows around the land strips; shadows of the bridges on the water
    for z0, z1, k in SEGS:
        if k in "LI":
            band(c, cam, z0 - 0.1, z1 + 0.1, 0.55, P("#7FE0D6", 0.28 * a, blur=10))
    for z0, z1, k in SEGS:
        if k == "B":
            band(c, cam, z0, z1, 0.05, P("#06222C", 0.35 * a, blur=3), dx=0.09)
    # the island (embankment No. 4)
    icx, icz = road_x(12.85) + 0.18, 12.85
    blob(c, cam, icx + 0.05, icz + 0.04, 1.0, 0.86, P("#06222C", 0.3 * a, blur=6), wob=0.08, seed=2)
    blob(c, cam, icx, icz, 0.95, 0.82, P(ROCK[2], a), wob=0.08, seed=2)
    blob(c, cam, icx, icz - 0.015, 0.93, 0.8, P(ROCK[1], a), wob=0.08, seed=2)
    isl = blob(c, cam, icx, icz, 0.88, 0.75, P(mix(SAND[1], "#4A4036", night), a), wob=0.08, seed=2)
    if isl is not None:
        c.save()
        c.clipPath(isl, skia.ClipOp.kIntersect, True)
        tex(c, isl, "sand", 0.9, 0.25 * a)
        rx = road_x(12.85)
        for (x0_, x1_, z0_, z1_, col) in ((rx + 0.12, rx + 0.42, 12.28, 12.58, "#F1ECE2"), (rx - 0.42, rx - 0.12, 13.12, 13.42, "#F1ECE2"),
                                          (rx + 0.16, rx + 0.62, 12.92, 13.36, "#5E6470"), (rx - 0.66, rx - 0.16, 12.32, 12.72, "#5E6470")):
            pts_ = [cam.p(x0_, z0_), cam.p(x1_, z0_), cam.p(x1_, z1_), cam.p(x0_, z1_)]
            pq = skia.Path()
            pq.moveTo(*pts_[0])
            for q_ in pts_[1:]:
                pq.lineTo(*q_)
            pq.close()
            c.drawPath(pq, P(mix(col, "#3A3440", night), a))
            if col == "#5E6470":                                # rows of parked cars
                for i_ in range(5):
                    for j_ in range(6):
                        q_ = cam.p(lerp(x0_ + 0.04, x1_ - 0.04, j_ / 5), lerp(z0_ + 0.05, z1_ - 0.05, i_ / 4))
                        c.drawCircle(q_[0], q_[1], max(1.0, cam.k(z0_) * 0.012),
                                     P(["#F8FAFC", "#F97316", "#38BDF8", "#FDE047"][(i_ + j_) % 4], 0.9 * a))
        for (gx, gz, gw, gd) in ((-0.55, 12.45, 0.28, 0.22), (0.55, 13.15, 0.3, 0.2), (-0.5, 13.2, 0.22, 0.16)):
            q0, q1 = cam.p(icx + gx - gw, icz + (gz - icz) - gd), cam.p(icx + gx + gw, icz + (gz - icz) + gd)
            c.drawRect(R(min(q0[0], q1[0]), min(q0[1], q1[1]), abs(q1[0] - q0[0]), abs(q1[1] - q0[1])),
                       P(mix("#5F8A45", "#1F2D1C", night), 0.85 * a))
        c.restore()
    # the land strips: rocks, sand, the road on top
    for z0, z1, k in SEGS:
        if k == "L":
            band(c, cam, z0, z1, 0.24, P(ROCK[1], a))
            band(c, cam, z0, z1, 0.19, P(mix(SAND[0], "#5A4E3E", night), a))
            if hl_land > 0:
                band(c, cam, z0, z1, 0.26, P(HILITE, 0.55 * hl_land, blur=6))
    # bridges: legs and deck
    for z0, z1, k in SEGS:
        if k == "B":
            z = z0 + 0.08
            while z < z1:
                if z > cam.z + 0.3:
                    for side in (-0.035, 0.035):
                        q0, q1 = cam.p(road_x(z) + side, z, 0.0), cam.p(road_x(z) + side, z, 0.045)
                        c.drawLine(q0[0], q0[1], q1[0], q1[1], P(DECK[2], a, stroke=max(1.0, cam.k(z) * 0.014)))
                z += 0.15
            band(c, cam, z0, z1, 0.055, P(DECK[1], a), y=0.045)
            if hl_bridge > 0:
                band(c, cam, z0, z1, 0.09, P("#7DD3FC", 0.6 * hl_bridge, blur=6), y=0.045)
    for z0, z1, k in SEGS:                               # the road surface everywhere
        y = 0.046 if k == "B" else 0.0
        band(c, cam, z0, z1, 0.042, P(ROAD, a), y=y)
        band(c, cam, z0, z1, 0.0025, P("#F5E6B8", 0.7 * a), y=y)
    # the island's plaza, the gates and the two towers
    if isl is not None:
        for zz in (12.45, 13.25):                        # the two customs canopies over the lanes
            q0, q1 = cam.p(road_x(zz) - 0.16, zz, 0.03), cam.p(road_x(zz) + 0.16, zz, 0.03)
            th = max(2.0, cam.k(zz) * 0.02)
            c.drawRect(R(q0[0], q0[1] - th, q1[0] - q0[0], th), P(mix("#F4F1EA", "#6F6A66", night), a))
            if lit > 0 or night > 0:
                add_glow(c, (q0[0] + q1[0]) / 2, q0[1], (q1[0] - q0[0]) * 0.6, "#FFE7B0", 0.35 * max(lit, night))
        for zz in (12.7, 13.02):
            X = icx + 0.42
            if zz > cam.z + 0.3:
                kk = cam.k(zz)
                b0, b1 = cam.p(X, zz, 0.0), cam.p(X, zz, 0.27)
                sh = skia.Path()                                 # its shadow on the island, away from the sun
                s0, s1 = cam.p(X - 0.02, zz + 0.02), cam.p(X - 0.36, zz + 0.12)
                sh.moveTo(s0[0] - kk * 0.012, s0[1])
                sh.lineTo(s1[0], s1[1])
                sh.lineTo(s0[0] + kk * 0.012, s0[1])
                sh.close()
                c.drawPath(sh, P("#3A2A20", 0.35 * a, blur=3))
                c.drawLine(b0[0], b0[1], b1[0], b1[1], P(TOWER[1], a, stroke=max(2.0, kk * 0.03), cap="butt"))
                c.drawLine(b0[0] + kk * 0.006, b0[1], b1[0] + kk * 0.006, b1[1],
                           P(mix(TOWER[0], "#FFD6A0", 0.35), a, stroke=max(1.0, kk * 0.012), cap="butt"))
                top = cam.p(X, zz, 0.27)
                c.drawRRect(rr(top[0] - kk * 0.05, top[1] - kk * 0.05, kk * 0.1, kk * 0.06, kk * 0.02),
                            P(mix(TOWER[0], "#8A8070", night), a))
                c.drawRRect(rr(top[0] - kk * 0.035, top[1] - kk * 0.075, kk * 0.07, kk * 0.03, kk * 0.012),
                            P(mix(TOWER[1], "#6E665A", night), a))
                c.drawLine(top[0], top[1] - kk * 0.075, top[0], top[1] - kk * 0.11, P(TOWER[1], a, stroke=max(1.0, kk * 0.006)))
                win = max(lit, night, towers_lit)
                if win > 0:
                    c.drawRect(R(top[0] - kk * 0.045, top[1] - kk * 0.03, kk * 0.09, kk * 0.016), P("#FFE7A8", win * a))
                    add_glow(c, top[0], top[1] - kk * 0.022, kk * 0.07, "#FFC46B", 0.3 * win * a)
        if hl_island > 0:
            blob(c, cam, icx, icz, 1.0, 0.86, P(HILITE, 0.75 * hl_island, stroke=max(2.0, cam.k(icz) * 0.03)), wob=0.08, seed=2)
    # cars: white heads coming toward us, red tails going away
    if cars > 0:
        for i in range(46):
            d = 1 if i % 2 else -1
            z = (i * 0.61 + t * 0.55 * d) % 25.0
            if z < cam.z + 0.35:
                continue
            y = 0.047 if seg_kind(z) == "B" else 0.002
            q = cam.p(road_x(z) + 0.02 * d, z, y)
            r_ = max(1.1, cam.k(z) * 0.0085)
            col = "#FFF6D8" if d < 0 else "#FF4D4F"
            c.drawCircle(q[0], q[1], r_, P(col, cars * a))
            if r_ > 2.2:
                add_glow(c, q[0], q[1], r_ * 4, col, 0.25 * cars * a)


def sky_sea_2d(c, t, sea_y, sun=(880, 240), dusk=0.4):
    vrect(c, 0, 0, W, sea_y + 2, [mix("#5B8FD0", "#2D3E78", dusk), mix("#A9C7E6", "#C98A7A", dusk)])
    add_glow(c, sun[0], sun[1], 170, "#FFE0A0", 0.55)
    c.drawCircle(sun[0], sun[1], 46, P("#FFF0C2"))
    for i, (px, py, s_) in enumerate(((150, 180, 0.8), (600, 120, 0.6))):
        v2.cloud(c, (px + t * 6) % (W + 400) - 150, py, s_, body="#D9E2EF", rim="#FFFFFF", a=0.7, seed=i + 11)


def water_path(y0, t, amp=8.0, k=0.018, speed=2.2, x0=-20, x1=W + 20):
    p = skia.Path()
    p.moveTo(x0, y0)
    for x in range(int(x0), int(x1) + 1, 12):
        p.lineTo(x, y0 + amp * math.sin(x * k - t * speed) + amp * 0.4 * math.sin(x * k * 2.3 + t * 1.3))
    return p


def boulder(c, x, y, r, seed, a=1.0):
    rng = random.Random(seed)
    p = skia.Path()
    n = 9
    for i in range(n + 1):
        ang = i / n * 2 * math.pi
        rr_ = r * rng.uniform(0.78, 1.08) if i < n else None
        if i == 0:
            first = (x + r * math.cos(ang), y + r * 0.8 * math.sin(ang))
            p.moveTo(*first)
        elif i < n:
            p.lineTo(x + rr_ * math.cos(ang), y + rr_ * 0.8 * math.sin(ang))
    p.close()
    c.drawPath(p, P(ROCK[1], a))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawCircle(x - r * 0.3, y - r * 0.35, r * 0.75, P(ROCK[0], 0.8 * a))
    c.drawCircle(x + r * 0.4, y + r * 0.4, r * 0.7, P(ROCK[2], 0.7 * a))
    c.restore()


def car_side(c, x, y, s=1.0, col="#E2E8F0", lit=0.0, flip=False):
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    c.drawRRect(rr(-60, -34, 120, 26, 10), P(col))
    c.drawRRect(rr(-36, -56, 70, 26, 10), P(mix(col, "#94A3B8", 0.3)))
    c.drawRRect(rr(-28, -51, 26, 17, 4), P("#1E293B"))
    c.drawRRect(rr(3, -51, 24, 17, 4), P("#1E293B"))
    for wx in (-36, 36):
        c.drawCircle(wx, -8, 13, P("#111827"))
        c.drawCircle(wx, -8, 5, P("#9CA3AF"))
    if lit > 0:
        c.drawCircle(-60, -24, 5, P("#FF4D4F", lit))
        add_glow(c, -60, -24, 26, "#FF4D4F", 0.6 * lit)
    c.restore()


class Causeway(EpisodeV2):
    BUILD_NO = 118
    LOOK = 3
    FIRST_SET = "sea"
    CLEAR = "#0A1C26"
    STAT_Y = 1090
    TITLE = {"en": "KING FAHD CAUSEWAY", "ar_sa": "جسر الملك فهد"}
    EMPH = {"en": ["SAUDI", "BAHRAIN", "ISLAND", "SEA", "DRIVE", "SHALLOW", "SAND", "WAVES", "ROCKS", "DEEPER", "WALL",
                   "BLOCK", "BRIDGE", "FLOWS", "SALTY", "SALT", "RUSTS", "STEEL", "CONCRETE", "YEARS", "FOLLOW",
                   "AIRPLANE", "LAND", "BRIDGES", "BORDER", "TWENTY-FIVE", "FIVE", "1986", "CONGRATS", "KING", "FAHD",
                   "CAUSEWAY", "YOURSELF", "FOUR", "HOLIDAY", "LONG"],
            "ar_sa": ["السعودية", "والبحرين", "جزيرة", "البحر", "بالسيارة", "العمق", "الرمل", "الأمواج", "بصخور",
                      "أعمق", "والجدار", "جسرًا", "يجري", "مالح", "يُصدئ", "الحديد", "الخرسانة", "سنوات", "تابعنا",
                      "الطائرة", "أرض", "جسور", "للحدود", "خمسة", "وعشرون", "أربعين", "مبروك", "فهد", "بنفسك",
                      "أربع", "العطلة"]}
    KEYS = {"ar_sa": {
        ("hook", "SAUDI"): "السعودية", ("hook", "BAHRAIN"): "البحرين", ("hook", "ISLAND"): "جزيرة", ("hook", "SEA"): "وسط",
        ("break1", "COUNTRY"): "جزيرة", ("break1", "DRIVE"): "بالسيارة",
        ("fix1", "SHALLOW"): "العمق", ("fix1", "PILED"): "صبوا", ("fix1", "SAND"): "الرمل", ("fix1", "ROSE"): "ارتفع",
        ("break2", "WAVES"): "الامواج", ("break2", "CARRY"): "تاخذه",
        ("fix2", "ROCKS"): "بصخور", ("fix2", "BREAK"): "تكسر",
        ("break3", "DEEPER"): "اعمق", ("break3", "WALL"): "الجدار", ("break3", "BLOCK"): "يمنع",
        ("fix3", "BRIDGE"): "جسرا", ("fix3", "FLOWS"): "يجري",
        ("break4", "SALTY"): "مالح", ("break4", "RUSTS"): "يصدئ", ("break4", "CONCRETE"): "الخرسانة",
        ("fix4", "KEEPS"): "تمنع", ("fix4", "TESTED"): "واختبروها", ("fix4", "YEARS"): "سنوات",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "AIRPLANE"): "الطائرة",
        ("reveal", "HOW"): "كيف", ("reveal", "LAND"): "ارض", ("reveal", "BRIDGES"): "جسور", ("reveal", "BORDER"): "للحدود",
        ("stat", "TWENTY"): "خمسة", ("stat", "BRIDGES"): "وافتتح", ("stat", "1986"): "اربعين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "FOUR"): "اربع", ("tag", "HOLIDAY"): "العطلة", ("tag", "LONG"): "مثلها"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the round airplane window"),
                   "stat": [("25 KM", "OF ROAD"), ("5", "BRIDGES"), ("1986", "OPENED")],
                   "L": {"saudi": "SAUDI ARABIA", "bahrain": "BAHRAIN", "border": "THE BORDER IS HERE",
                         "island": "A MAN-MADE ISLAND", "drive": "HOW DO YOU DRIVE THERE?", "shallow": "SHALLOW SEA",
                         "sand": "SAND PILED UP", "rose": "NEW LAND!", "waves": "WAVES CARRY SAND AWAY",
                         "rocks": "BIG ROCKS", "breakw": "THEY BREAK THE WAVES", "deeper": "DEEPER WATER",
                         "wall": "A WALL BLOCKS THE FLOW", "bridge": "A BRIDGE", "flows": "THE SEA FLOWS UNDER",
                         "salty": "HOT + SALTY", "rust": "SALT RUSTS THE STEEL", "cracks": "CRACKS!",
                         "keeps": "CONCRETE THAT KEEPS SALT OUT", "tested": "TESTED IN THE SEA FOR YEARS",
                         "land": "HALF NEW LAND", "bridges": "HALF BRIDGES", "bisland": "THE BORDER ISLAND",
                         "name": "KING FAHD CAUSEWAY", "four": "BUILT IN 4 YEARS", "queue": "...THE HOLIDAY LINE",
                         "air": "UNDER WATER", "tide": "IN THE WAVES", "dry": "IN THE AIR"}},
            "ar_sa": {"follow": ("تابعنا", "القادم: نافذة الطائرة"),
                      "stat": [("25", "كيلومترًا"), ("1986", "سنة الافتتاح"), ("40", "عامًا")],
                      "L": {"saudi": "السعودية", "bahrain": "البحرين", "border": "الحدود هنا",
                            "island": "جزيرة صنعها الناس", "drive": "كيف تصل بالسيارة؟", "shallow": "بحر قليل العمق",
                            "sand": "صبّوا الرمل", "rose": "أرض جديدة!", "waves": "الأمواج تأخذ الرمل",
                            "rocks": "صخور كبيرة", "breakw": "تكسر الأمواج", "deeper": "ماء أعمق",
                            "wall": "الجدار يمنع الجريان", "bridge": "جسر", "flows": "الماء يجري تحته",
                            "salty": "حار ومالح", "rust": "الملح يُصدئ الحديد", "cracks": "تشققات!",
                            "keeps": "خرسانة تمنع الملح", "tested": "اختبار في البحر سنوات",
                            "land": "نصفه أرض جديدة", "bridges": "ونصفه جسور", "bisland": "جزيرة الحدود",
                            "name": "جسر الملك فهد", "four": "أربع سنوات بناء", "queue": "...وزحمة العطلة",
                            "air": "تحت الماء", "tide": "بين الأمواج", "dry": "في الهواء"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "saudi": ("hook", "SAUDI", 0.1), "bahrain": ("hook", "BAHRAIN", 0.35), "island": ("hook", "ISLAND", 0.65),
            "sea": ("hook", "SEA", 0.9),
            "country": ("break1", "COUNTRY", 0.3), "drive": ("break1", "DRIVE", 0.85),
            "shallow": ("fix1", "SHALLOW", 0.15), "piled": ("fix1", "PILED", 0.4), "sand": ("fix1", "SAND", 0.45),
            "rose": ("fix1", "ROSE", 0.8),
            "waves": ("break2", "WAVES", 0.2), "carry": ("break2", "CARRY", 0.8),
            "rocks": ("fix2", "ROCKS", 0.45), "breakw": ("fix2", "BREAK", 0.8),
            "deeper": ("break3", "DEEPER", 0.3), "wall": ("break3", "WALL", 0.6), "block": ("break3", "BLOCK", 0.85),
            "bridge": ("fix3", "BRIDGE", 0.4), "flows": ("fix3", "FLOWS", 0.85),
            "salty": ("break4", "SALTY", 0.3), "rusts": ("break4", "RUSTS", 0.65), "concrete": ("break4", "CONCRETE", 0.9),
            "keeps": ("fix4", "KEEPS", 0.35), "tested": ("fix4", "TESTED", 0.65), "years": ("fix4", "YEARS", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "plane": ("cta", "AIRPLANE", 0.9),
            "how": ("reveal", "HOW", 0.05), "land": ("reveal", "LAND", 0.35), "bridges": ("reveal", "BRIDGES", 0.55),
            "border": ("reveal", "BORDER", 0.85),
            "s1": ("stat", "TWENTY", 0.05), "s2": ("stat", "BRIDGES", 0.45), "s3": ("stat", "1986", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_four": ("tag", "FOUR", 0.2), "t_hol": ("tag", "HOLIDAY", 0.6), "t_long": ("tag", "LONG", 0.9)})
        T["drive1"] = max(T["drive"], s("break1") + 0.4)
        T["rose1"] = max(T["rose"], T["piled"] + 0.6)
        T["carry1"] = max(T["carry"], T["waves"] + 0.5)
        T["break1w"] = max(T["breakw"], T["rocks"] + 0.4)
        T["block1"] = max(T["block"], T["wall"] + 0.3)
        T["flows1"] = max(T["flows"], T["bridge"] + 0.4)
        T["rust1"] = max(T["rusts"], T["salty"] + 0.4)
        T["years1"] = max(T["years"], T["tested"] + 0.4)
        self.cut(s("fix1") - 0.12, "build", 1)
        self.cut(s("break3") - 0.12, "deep", -1)
        self.cut(s("break4") - 0.12, "salt", 1)
        self.cut(s("cta") - 0.12, "sea", -1)
        self.cut(s("reveal") - 0.12, "map", 1)
        self.cut(s("closer") - 0.12, "sea", -1)
        self.cut(s("tag") - 0.2, "tag", 1)
        self.spans = [(T["drive1"], T["rose1"]), (T["carry1"], T["break1w"]), (T["block1"], T["flows1"]),
                      (T["rust1"], T["years1"])]
        self.shakes = [(T["island"], 0.3, 4), (T["drive1"], 0.3, 5), (T["rose1"], 0.3, 5), (T["carry1"], 0.35, 6),
                       (T["break1w"], 0.3, 5), (T["block1"], 0.35, 6), (T["flows1"], 0.25, 4), (T["rust1"], 0.3, 5),
                       (T["concrete"] + 0.2, 0.35, 7), (T["border"], 0.3, 5), (s("closer") + 0.2, 0.35, 6),
                       (T["t_long"], 0.4, 8)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#2A3D74", "#0A1C26"])

    # ------------------------------------------------------------------ set: sea
    ISLAND_CAM = (0.4, 10.25, 1.1)
    WIDE_CAM = (0.0, -6.0, 8.0)
    SHORE_CAM = (-0.25, -1.25, 0.9)
    LONG_CAM = (0.35, 9.35, 1.0)

    def sea_cam(self, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "hook":
            k = e_io(prog(t, T["sea"] - 0.4, s("break1") + 0.3))
            cam = cam_mix(self.ISLAND_CAM, self.WIDE_CAM, k)
            cam.z += 0.25 * prog(t, 0, T["sea"])                    # a slow push in before it pulls out
            return cam
        if ph == "break1":
            k = e_io(prog(t, s("break1") - 0.12, s("break1") + 0.6))
            cam = cam_mix(self.WIDE_CAM, self.SHORE_CAM, k)
            cam.x += 0.05 * math.sin(t * 0.6)
            return cam
        if ph == "cta":
            u = prog(t, s("cta"), self.tl.e("cta"))
            return Cam(-0.35 + 0.3 * u, 5.4 + 1.6 * u, 1.05)
        if ph in ("reveal", "stat"):
            u = prog(t, s("reveal"), self.tl.e("stat"))
            return Cam(0.0, -6.0 + 1.0 * u, 8.0 - 0.6 * u)
        u = prog(t, s("closer") - 0.2, self.tl.e("closer") + 1.0)
        return Cam(self.LONG_CAM[0], self.LONG_CAM[1] + 0.35 * u, self.LONG_CAM[2])

    def draw_sea(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        cam = self.sea_cam(t)
        self.post.light, self.post.rays, self.post.dust = (255, HOR - 46), 0.42, 0.22
        if ph == "hook":
            sea_world(c, t, cam, lit=0.6, towers_lit=prog(t, T["island"] - 0.2, T["island"] + 0.3))
            if s("hook") <= t < T["sea"]:                          # the border line across the island
                icx, icz = road_x(12.85) + 0.18, 12.85
                k = prog(t, T["bahrain"] - 0.2, T["bahrain"] + 0.3)
                if k > 0:
                    q0, q1 = cam.p(icx - 0.85 * k, icz), cam.p(icx + 0.85 * k, icz)
                    dashed(c, q0[0], q0[1], q1[0], q1[1], HILITE, w=5, dash=18, gap=12, phase=t * 40)
                    self.ui["border"] = ((q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2)
        elif ph == "break1":
            sea_world(c, t, cam, road=0.0, lit=0.3)
            q = cam.p(-0.25, 0.32)                                 # a car stopped at the water's edge
            car_side(c, q[0], q[1] + 6, 0.9, "#F8FAFC", lit=1.0)
            self.ui["car"] = q
            bq = cam.p(0.0, 26.0)
            self.ui["bahrain"] = bq
        elif ph == "cta":
            sea_world(c, t, cam, lit=0.4)
        elif ph in ("reveal", "stat"):
            hl = 1 - prog(t, s("stat") - 0.1, s("stat") + 0.3)
            sea_world(c, t, cam, lit=0.5, hl_land=prog(t, T["land"] - 0.2, T["land"] + 0.3) * hl,
                      hl_bridge=prog(t, T["bridges"] - 0.2, T["bridges"] + 0.3) * hl,
                      hl_island=prog(t, T["border"] - 0.2, T["border"] + 0.3) * hl)
            self.ui["isl"] = cam.p(road_x(12.85) + 0.18, 12.85)
            self.ui["land"] = cam.p(road_x(4.3), 4.3)
            self.ui["brg"] = cam.p(road_x(9.5), 9.5, 0.05)
        else:
            sea_world(c, t, cam, lit=0.9, night=0.25, towers_lit=1.0)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0A1C26", "#030A0E"], a=0.85))

    def ui_sea(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(300, 1150, "saudi", T["saudi"] - 0.15, T["sea"] + 0.3, accent="#86EFAC", size=46)
            self.chip(780, 560, "bahrain", T["bahrain"] - 0.15, T["sea"] + 0.3, accent="#FCA5A5", size=46)
            if "border" in self.ui:
                bx, by = self.ui["border"]
                self.label(bx, by, 540, 300, "border", T["bahrain"] + 0.2, T["sea"] + 0.2, accent=HILITE, size=40)
            self.chip(540, 300, "island", T["sea"] + 0.05, s("break1") - 0.05, accent=HILITE, size=50)
        elif ph == "break1":
            if "bahrain" in self.ui:
                bx, by = self.ui["bahrain"]
                self.label(bx, by - 8, 760, 400, "bahrain", s("break1") + 0.2, s("fix1") - 0.1, accent="#FCA5A5", size=40)
            self.chip(540, 300, "drive", T["drive"] - 0.3, s("fix1") - 0.1, accent=HILITE, size=50)
            self.badge("alert", T["drive1"], s("fix1") - 0.2, x=160, y=470)
            self.red(T["drive1"], 1.0)
        elif ph == "reveal":
            if "land" in self.ui:
                lx, ly = self.ui["land"]
                self.label(lx + 20, ly, 250, 1000, "land", T["land"] - 0.1, s("stat") - 0.1, accent=HILITE, size=40)
            if "brg" in self.ui:
                bx, by = self.ui["brg"]
                self.label(bx + 6, by, 820, 820, "bridges", T["bridges"] - 0.1, s("stat") - 0.1, accent="#7DD3FC", size=40)
            if "isl" in self.ui:
                ix, iy = self.ui["isl"]
                self.label(ix, iy - 6, 540, 560, "bisland", T["border"] - 0.1, s("stat") - 0.1, accent=HILITE, size=40)
        elif ph == "closer":
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=56)

    # ------------------------------------------------------------------ set: map (reveal, stat), from straight above
    MAP_A, MAP_C1, MAP_C2, MAP_B = (150, 1180), (330, 980), (640, 760), (905, 395)

    def map_pt(self, z):
        u = clamp(z / 25.0)
        (ax, ay), (bx, by), (cx_, cy_), (dx, dy) = self.MAP_A, self.MAP_C1, self.MAP_C2, self.MAP_B
        v = 1 - u
        return (v ** 3 * ax + 3 * v * v * u * bx + 3 * v * u * u * cx_ + u ** 3 * dx,
                v ** 3 * ay + 3 * v * v * u * by + 3 * v * u * u * cy_ + u ** 3 * dy)

    def map_path(self, z0, z1):
        p = skia.Path()
        n = max(2, int((z1 - z0) * 6))
        for i in range(n + 1):
            q = self.map_pt(lerp(z0, z1, i / n))
            p.moveTo(*q) if i == 0 else p.lineTo(*q)
        return p

    def draw_map(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (900, 200), 0.25, 0.15
        k_stat = e_io(prog(t, s("stat") - 0.1, s("stat") + 0.6))
        c.save()
        c.translate(0, -150 * k_stat)
        vrect(c, 0, -200, W, 1650, ["#1C7F95", "#2BA3AE", "#1D8293"])
        rng = random.Random(3)
        for i in range(70):                                 # ripples
            x, y = rng.uniform(0, W), rng.uniform(0, 1450)
            x = (x + t * 8) % W
            c.drawLine(x, y, x + 40, y, P("#BFF3EE", 0.12, stroke=3))
        # the coasts: Saudi Arabia bottom left, Bahrain top right, Umm an Nasan on the way
        sa = skia.Path()
        sa.moveTo(-20, 900)
        sa.cubicTo(80, 940, 120, 1060, 170, 1170)
        sa.cubicTo(200, 1260, 260, 1330, 300, 1460)
        sa.lineTo(-20, 1460)
        sa.close()
        c.drawPath(sa, P(SAND[1]))
        tex(c, sa, "sand", 0.8, 0.3)
        bh = skia.Path()
        bh.moveTo(760, -220)
        bh.cubicTo(800, 120, 860, 300, 920, 380)
        bh.cubicTo(980, 430, 1040, 470, 1110, 480)
        bh.lineTo(1110, -220)
        bh.close()
        c.drawPath(bh, P("#C9B07A"))
        tex(c, bh, "sand", 0.8, 0.3)
        un = self.map_pt(19.25)
        c.drawOval(R(un[0] - 70, un[1] - 52, 140, 104), P("#B89D6A"))
        for i in range(14):
            c.drawCircle(un[0] - 50 + (i * 37) % 100, un[1] - 30 + (i * 23) % 60, 7, P("#4E7B3A", 0.9))
        # shallow water glows around the causeway
        glow = self.map_path(-0.5, 25.5)
        c.drawPath(glow, P("#7FE0D6", 0.35, stroke=120, blur=30))
        hl_land = prog(t, T["land"] - 0.2, T["land"] + 0.3)
        hl_br = prog(t, T["bridges"] - 0.2, T["bridges"] + 0.3)
        hl_is = prog(t, T["border"] - 0.2, T["border"] + 0.3)
        for z0, z1, k in SEGS:
            seg = self.map_path(z0, z1)
            if k in "LN":
                c.drawPath(seg, P(ROCK[1], 1, stroke=40, cap="butt"))
                c.drawPath(seg, P(SAND[0], 1, stroke=30, cap="butt"))
                if hl_land > 0:
                    c.drawPath(seg, P(HILITE, 0.75 * hl_land, stroke=46, cap="butt", blur=4))
                    c.drawPath(seg, P(SAND[0], 1, stroke=30, cap="butt"))
            elif k == "B":
                for j in range(int((z1 - z0) / 0.25) + 1):
                    q = self.map_pt(z0 + j * 0.25)
                    c.drawCircle(q[0] + 5, q[1] + 5, 6, P("#06222C", 0.35))
                if hl_br > 0:
                    c.drawPath(seg, P("#7DD3FC", 0.85 * hl_br, stroke=34, cap="butt", blur=4))
                c.drawPath(seg, P(DECK[1], 1, stroke=18, cap="butt"))
            c.drawPath(seg, P(ROAD, 1, stroke=12, cap="butt"))
        ip = self.map_pt(12.85)
        c.drawCircle(ip[0], ip[1], 60, P(ROCK[1]))
        c.drawCircle(ip[0], ip[1], 54, P(SAND[0]))
        tex(c, R(ip[0] - 54, ip[1] - 54, 108, 108), "sand", 0.6, 0.25)
        c.drawPath(self.map_path(12.1, 13.6), P(ROAD, 1, stroke=22, cap="butt"))
        for dz in (-0.55, 0.45):                             # the two customs plazas
            q = self.map_pt(12.85 + dz)
            c.drawCircle(q[0], q[1], 16, P("#F4F1EA"))
        for dx_ in (22, 34):                                 # the two towers from above
            c.drawCircle(ip[0] + dx_, ip[1] + 26 - dx_ * 0.6, 7, P(TOWER[0]))
        if hl_is > 0:
            c.drawCircle(ip[0], ip[1], 70 + 8 * math.sin(t * 6), P(HILITE, hl_is, stroke=8))
            dashed(c, ip[0] - 70, ip[1] - 62, ip[0] + 62, ip[1] + 70, HILITE, w=5, dash=14, gap=9, phase=t * 30, a=hl_is)
        for i in range(18):                                  # cars both ways
            d = 1 if i % 2 else -1
            z = (i * 1.39 + t * 0.7 * d) % 25.0
            q = self.map_pt(z)
            c.drawCircle(q[0] + 3 * d, q[1] + 3 * d, 4, P("#FFF6D8" if d < 0 else "#FF6B6B"))
        c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0E4C68", "#030A0E"]))
        self.ui["m_land"] = self.map_pt(4.3)
        self.ui["m_br"] = self.map_pt(9.4)
        self.ui["m_is"] = ip
        self.ui["m_sa"] = (110, 1100)
        self.ui["m_bh"] = (960, 250)

    def ui_map(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        k = 150 * e_io(prog(tw, s("stat") - 0.1, s("stat") + 0.6))
        self.chip(150, 1010 - k, "saudi", s("reveal") - 0.05, self.tl.e("stat") + 0.3, accent="#86EFAC", size=36)
        self.chip(955, 400 - k, "bahrain", s("reveal") - 0.05, self.tl.e("stat") + 0.3, accent="#FCA5A5", size=36)
        if ph == "reveal":
            lx, ly = self.ui["m_land"]
            self.label(lx + 10, ly, 330, 1150, "land", T["land"] - 0.1, s("stat") - 0.1, accent=HILITE, size=40)
            bx, by = self.ui["m_br"]
            self.label(bx + 8, by + 4, 800, 980, "bridges", T["bridges"] - 0.1, s("stat") - 0.1, accent="#7DD3FC", size=40)
            ix, iy = self.ui["m_is"]
            self.label(ix - 40, iy - 40, 330, 520, "bisland", T["border"] - 0.1, s("stat") - 0.1, accent=HILITE, size=40)

    # ------------------------------------------------------------------ set: build (fix1, break2, fix2)
    def draw_build(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (880, 240), 0.3, 0.2
        SEA_Y, FLOOR = 640, 1060
        sky_sea_2d(c, t, SEA_Y)
        c.drawRect(R(0, SEA_Y, W, FLOOR - SEA_Y + 200), lin_paint(0, SEA_Y, 0, FLOOR, ["#3FB6B5", "#1F7E8E"]))
        c.drawRect(R(0, FLOOR, W, 260), lin_paint(0, FLOOR, 0, FLOOR + 200, [SAND[1], SAND[2]]))     # the sea floor
        for k in range(10):
            x = 40 + k * 110
            c.drawLine(x, FLOOR + 8, x + 60, FLOOR + 4, P(SAND[2], 0.6, stroke=4))
        # the strip of new land, cut across: a mound that rises from the floor
        if ph == "fix1":
            grow = e_out(prog(t, T["piled"] - 0.2, T["rose1"] + 0.2))
            erode = 0.0
        else:
            grow = 1.0
            erode = e_out(prog(t, T["waves"], T["carry1"] + 0.6)) if ph == "break2" else 0.0
        top_y = lerp(FLOOR, 560, grow)
        lw, rw = lerp(430, 300, grow), lerp(430, 300, grow)
        cx = 560
        right_cut = 120 * erode
        mound = skia.Path()
        mound.moveTo(cx - lw - 140, FLOOR)
        mound.lineTo(cx - lw + 40, top_y)
        mound.lineTo(cx + rw - 40 - right_cut, top_y + 30 * erode)
        mound.lineTo(cx + rw + 140 - right_cut * 0.6, FLOOR)
        mound.close()
        if grow > 0.02:
            c.drawPath(mound, lin_paint(0, top_y, 0, FLOOR, [SAND[0], SAND[1], SAND[2]]))
            tex(c, mound, "sand", 1.0, 0.3)
        rocks = prog(t, T["rocks"] - 0.4, T["break1w"]) if ph == "fix2" else 0.0
        if rocks > 0:                                           # boulders laid up both slopes
            pts = []
            for side in (-1, 1):
                for row in (0, 1):
                    for j in range(8):
                        u = (j + 0.5 * row) / 7.5
                        y = lerp(FLOOR - 26, top_y + 34, u)
                        edge = lerp(rw + 140, rw - 40, u) if side > 0 else lerp(lw + 140, lw - 40, u)
                        x = cx + side * (edge - 26 - 34 * row)
                        pts.append((x, y, 54 - 12 * u - 8 * row, side * 17 + j * 3 + row))
            pts.sort(key=lambda q: -q[1])
            for i, (x, y, r_, sd) in enumerate(pts):
                a = clamp(rocks * len(pts) - i)
                if a > 0:
                    boulder(c, x, y - (1 - a) * 120, r_, sd, a)
        if grow > 0.95 and ph == "fix2":                        # the road on top and a car
            c.drawRect(R(cx - lw + 60, top_y - 14, lw + rw - 120, 16), P(ROAD))
            car_side(c, lerp(cx - 200, cx + 200, (t * 0.3) % 1.0), top_y - 12, 0.6, "#F97316")
        # the dredger spraying sand (fix1)
        if ph == "fix1":
            bx = 140 + 20 * math.sin(t * 0.8)
            c.drawRRect(rr(bx - 120, SEA_Y - 60, 240, 70, 16), P("#E85D3F"))
            c.drawRect(R(bx - 60, SEA_Y - 120, 90, 64), P("#F1F5F9"))
            c.drawRect(R(bx + 10, SEA_Y - 170, 18, 60), P("#334155"))
            k = prog(t, T["piled"] - 0.4, T["piled"]) * (1 - prog(t, T["rose1"] + 0.3, T["rose1"] + 0.8))
            if k > 0:
                for j in range(40):                               # the arc of sand
                    u = (j / 40 + t * 0.9) % 1.0
                    x = lerp(bx + 30, cx, u)
                    y = (SEA_Y - 170) + (top_y - 40 - (SEA_Y - 170)) * u - 260 * math.sin(u * math.pi)
                    c.drawCircle(x, y, 7 - 3 * u, P(SAND[0], 0.85 * k))
        # the water over everything below its surface, then its surface line
        wp = water_path(SEA_Y, t, 6 if ph != "break2" else 14)
        full = skia.Path(wp)
        full.lineTo(W + 20, FLOOR + 300)
        full.lineTo(-20, FLOOR + 300)
        full.close()
        c.drawPath(full, P("#1C8EA0", 0.42))
        c.drawPath(wp, P("#E0F7FA", 0.85, stroke=4))
        if ph in ("break2", "fix2"):                              # waves rolling in from the right
            for j in range(3):
                u = ((t * 0.55 + j / 3) % 1.0)
                x = lerp(W + 60, cx + rw + 60, u)
                hgt = 50 * math.sin(u * math.pi)
                p = skia.Path()
                p.moveTo(x - 110, SEA_Y)
                p.quadTo(x - 20, SEA_Y - hgt * 1.6, x + 30, SEA_Y - hgt * 0.6)
                p.quadTo(x + 60, SEA_Y, x + 110, SEA_Y)
                c.drawPath(p, P("#5FD0D0", 0.9))
                c.drawPath(p, P("#FFFFFF", 0.7, stroke=4))
                if u > 0.85:
                    if ph == "fix2" and rocks > 0.5:
                        v2set.splash(c, cx + rw + 40, SEA_Y - 20, t, t - (u - 0.85) * 1.8, dur=0.6, n=16, speed=420)
                    elif ph == "break2":
                        for q in range(10):                      # sand grains carried off
                            ang = q * 0.6 + j
                            c.drawCircle(cx + rw + 20 + q * 14, SEA_Y + 40 + math.sin(ang + t * 4) * 30, 5,
                                         P(SAND[0], 0.8))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0F3A44", "#030A0E"]))
        self.ui["top"] = (cx, top_y)
        self.ui["rock"] = (cx + rw + 70, lerp(FLOOR, top_y, 0.5))

    def ui_build(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 300, "shallow", T["shallow"] - 0.2, T["piled"] - 0.1, accent="#7DD3FC", size=52)
            self.chip(540, 300, "sand", T["piled"] - 0.1, T["rose1"] - 0.2, accent=HILITE, size=52)
            self.chip(540, 300, "rose", T["rose1"] - 0.2, s("break2") - 0.12, accent=GOOD, size=58)
            self.badge("check", T["rose1"], s("break2") - 0.15, x=160, y=470)
        elif ph == "break2":
            self.chip(540, 300, "waves", T["waves"] - 0.2, s("fix2") - 0.12, accent=WARN, size=50)
            self.badge("alert", T["carry1"], s("fix2") - 0.2, x=160, y=470)
            self.red(T["carry1"], 1.2)
        else:
            rx, ry = self.ui.get("rock", (800, 900))
            self.label(rx, ry, 780, 470, "rocks", T["rocks"] - 0.1, T["breakw"] - 0.2, accent="#CBD5E1", size=42)
            self.chip(540, 300, "breakw", T["breakw"] - 0.2, s("break3") - 0.12, accent=GOOD, size=54)
            self.badge("check", T["break1w"], s("break3") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: deep (break3, fix3), from above
    def draw_deep(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (900, 160), 0.25, 0.15
        vrect(c, 0, 0, W, 1250, ["#2FA9B0", "#1E8A98"])
        deep = prog(t, T["deeper"] - 0.4, T["deeper"] + 0.4) if ph == "break3" else 1.0
        ch = skia.Path()                                        # the deep channel, darker
        ch.moveTo(250, -20)
        ch.cubicTo(330, 400, 280, 800, 330, 1270)
        ch.lineTo(760, 1270)
        ch.cubicTo(800, 800, 730, 400, 800, -20)
        ch.close()
        c.drawPath(ch, P("#0E4C68", 0.75 * deep, blur=30))
        # current lines (the tide flowing up the screen)
        blocked = prog(t, T["wall"] - 0.2, T["block1"]) if ph == "break3" else 0.0
        gone = prog(t, T["bridge"] - 0.4, T["bridge"]) if ph == "fix3" else 0.0
        wall = blocked if ph == "break3" else 1 - gone
        road_y = 700
        for j in range(9):
            x = 150 + j * 100
            for q in range(5):
                u = (t * 0.35 + q / 5 + j * 0.13) % 1.0
                y0 = 1240 - u * 1300
                stop = road_y + 70
                if wall > 0.5 and ph == "break3" and y0 < stop:
                    continue                                    # the wall stops the flow
                stall = 1.0 if not (ph == "break3" and wall > 0.5) else 0.35
                a = 0.65 * math.sin(u * math.pi) * stall
                if ph == "fix3" and gone > 0.5:
                    a = 0.8 * math.sin(u * math.pi)
                c.drawLine(x, y0, x, y0 - 60, P("#E0F7FA", a, stroke=6))
                c.drawLine(x, y0 - 60, x - 14, y0 - 40, P("#E0F7FA", a, stroke=6))
                c.drawLine(x, y0 - 60, x + 14, y0 - 40, P("#E0F7FA", a, stroke=6))
        if ph == "break3" and wall > 0.5:                       # still water behind the wall turns murky
            c.drawRect(R(0, 0, W, road_y - 60), P("#55705A", 0.35 * prog(t, T["block1"], T["block1"] + 1.0)))
        # the land strips coming in from both sides
        for x0, x1 in ((-20, 250), (830, W + 20)):
            c.drawRect(R(x0, road_y - 90, x1 - x0, 180), P(ROCK[1]))
            c.drawRect(R(x0, road_y - 70, x1 - x0, 140), P(SAND[0]))
            tex(c, R(x0, road_y - 70, x1 - x0, 140), "sand", 0.8, 0.3)
            c.drawRect(R(x0, road_y - 26, x1 - x0, 52), P(ROAD))
            c.drawRect(R(x0, road_y - 2, x1 - x0, 4), P("#F5E6B8", 0.8))
        if wall > 0:                                            # a wall of sand across the channel (break3)
            c.drawRect(R(250, road_y - 70, 580, 140), P(SAND[1], wall))
            if ph == "break3":
                c.drawRect(R(250, road_y - 70, 580, 140), P(WARN, 0.8 * wall, stroke=6))
        if ph == "fix3" and gone > 0:                           # the bridge: a deck on legs, the sea underneath
            k = e_out(gone)
            for j in range(10):
                x = 280 + j * 58
                c.drawCircle(x + 14, road_y + 34, 12, P("#06222C", 0.4 * k))
                c.drawCircle(x, road_y + 20, 11, P(DECK[2], k))
            c.drawRect(R(250, road_y - 30 + 6, 580, 52), P("#06222C", 0.35 * k, blur=6))
            c.drawRect(R(250, road_y - 30, 580 * k, 56), P(DECK[1]))
            c.drawRect(R(250, road_y - 24, 580 * k, 44), P(ROAD))
            c.drawRect(R(250, road_y - 2, 580 * k, 4), P("#F5E6B8", 0.8))
            for j in range(3):
                u = (t * 0.25 + j / 3) % 1.0
                car_x = lerp(-80, W + 80, u)
                c.drawRRect(rr(car_x - 30, road_y - 18, 60, 16, 6), P(["#F8FAFC", "#F97316", "#38BDF8"][j]))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0E4C68", "#030A0E"]))
        self.ui["chan"] = (540, 1000)
        self.ui["deck"] = (540, road_y)

    def ui_deep(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.label(540, 1000, 540, 1130, "deeper", T["deeper"] - 0.1, T["wall"] + 0.2, accent="#7DD3FC", size=40)
            self.chip(540, 300, "wall", T["wall"] - 0.15, s("fix3") - 0.12, accent=WARN, size=50)
            self.badge("alert", T["block1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["block1"], 1.2)
        else:
            self.label(540, 700, 540, 500, "bridge", T["bridge"] - 0.1, T["flows"] - 0.2, accent="#CBD5E1", size=44)
            self.chip(540, 300, "flows", T["flows"] - 0.25, s("break4") - 0.12, accent=GOOD, size=52)
            self.badge("check", T["flows1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: salt (break4, fix4), a cut through a leg
    def draw_salt(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (860, 150), 0.35, 0.35
        SEA_Y = 560
        sky_sea_2d(c, t, SEA_Y, sun=(860, 150), dusk=0.1)
        c.drawRect(R(0, SEA_Y, W, 700), lin_paint(0, SEA_Y, 0, 1250, ["#2FA9B0", "#0E4C68"]))
        dense = prog(t, T["keeps"] - 0.4, T["keeps"] + 0.2) if ph == "fix4" else 0.0
        x0, x1, y0, y1 = 300, 780, 240, 1250                     # the leg, cut open
        col = mix(CONC[1], "#8E9AA6", dense)
        c.drawRect(R(x0, y0, x1 - x0, y1 - y0), lin_paint(x0, 0, x1, 0, [CONC[2], col, CONC[0], col, CONC[2]]))
        tex(c, R(x0, y0, x1 - x0, y1 - y0), "stone", 0.7 + 0.6 * dense, 0.35 + 0.2 * dense)
        c.drawRect(R(x0 - 30, y0 - 40, x1 - x0 + 60, 50), P(DECK[1]))              # the deck it holds up
        rust = prog(t, T["rusts"] - 0.2, T["rust1"] + 0.6) if ph == "break4" else 0.0
        crack = prog(t, T["concrete"] - 0.3, T["concrete"] + 0.4) if ph == "break4" else 0.0
        for j in range(6):                                       # steel bars inside, in two rows
            for xb in (x0 + 70, x1 - 70):
                yb = 380 + j * 140
                near = 1.0 if xb > 540 else 0.5
                rr_ = 22 + 8 * rust * near
                c.drawCircle(xb, yb, rr_, P(mix("#6B7280", RUST[0], rust * near)))
                c.drawCircle(xb - 5, yb - 5, rr_ * 0.45, P(mix("#9CA3AF", RUST[1], rust * near), 0.9))
                if crack > 0 and xb > 540:
                    rng = random.Random(j * 7 + 3)
                    px, py = xb + rr_, yb
                    for q in range(5):
                        nx, ny = px + (x1 - xb) / 5 * crack, py + rng.uniform(-14, 14)
                        c.drawLine(px, py, nx, ny, P("#F8FAFC", 0.9 * crack, stroke=3))
                        px, py = nx, ny
        # salt in the water: drifting in (break4), bouncing off (fix4)
        if ph in ("break4", "fix4"):
            rng = random.Random(3)
            for i in range(60):
                yy = rng.uniform(SEA_Y + 20, 1230)
                ph0 = rng.uniform(0, 1)
                u = (t * 0.3 + ph0) % 1.0
                if ph == "break4":
                    k = prog(t, T["salty"] - 0.3, T["salty"] + 0.3)
                    xx = lerp(W + 10, x1 - 120 * clamp(rust * 1.4), u)
                else:
                    k = 1.0
                    xx = lerp(W + 10, x1 + 6, min(1, u * 2)) if u < 0.5 else lerp(x1 + 6, W + 10, (u - 0.5) * 2)
                    xx = max(xx, x1 + 6)
                if xx < W and k > 0:
                    sz = rng.uniform(5, 9)
                    c.drawRect(R(xx - sz / 2, yy - sz / 2, sz, sz), P(SALT, 0.85 * k))
        if ph == "break4":                                      # heat
            k = prog(t, T["salty"] - 0.3, T["salty"] + 0.2)
            c.drawRRect(rr(880, 280, 36, 200, 18), P("#F1F5F9", k))
            c.drawRect(R(890, 300 + 150 * (1 - k), 16, 160 - 150 * (1 - k)), P(WARN, k))
            c.drawCircle(898, 470, 26, P(WARN, k))
        tested = prog(t, T["tested"] - 0.3, T["tested"] + 0.3) if ph == "fix4" else 0.0
        if tested > 0:                                          # test blocks on a rope: in the water, the waves, the air
            rx = 160
            c.drawLine(rx, 200, rx, 1120, P("#E2E8F0", tested, stroke=4))
            for yb, sh in ((380, 0.0), (SEA_Y - 10, 0.5), (980, 1.0)):
                c.drawRect(R(rx - 50, yb - 45, 100, 90), P(CONC[1], tested))
                c.drawRect(R(rx - 50, yb - 45, 100, 90), P("#F1F5F9", tested, stroke=3))
            yrs = prog(t, T["tested"], T["years1"] + 1.0)
            for j in range(int(yrs * 6)):                          # calendar pages flying off
                u = (t * 1.6 + j * 0.3) % 1.0
                c.drawRect(R(170 + u * 140, 860 - u * 260, 44, 36), P("#F8FAFC", 0.8 * (1 - u)))
        wp = water_path(SEA_Y, t, 7)
        c.drawPath(wp, P("#E0F7FA", 0.9, stroke=4))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0E4C68", "#030A0E"]))
        self.ui["bar"] = (x1 - 70, 520)
        self.ui["face"] = (x1, 800)

    def ui_salt(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 300, "salty", T["salty"] - 0.2, T["rusts"] - 0.2, accent=WARN, size=50)
            bx, by = self.ui.get("bar", (710, 520))
            self.label(bx, by, 860, 650, "rust", T["rusts"] - 0.1, s("fix4") - 0.15, accent=RUST[0], size=38)
            self.chip(540, 300, "cracks", T["concrete"] - 0.1, s("fix4") - 0.12, accent=WARN, size=60)
            self.badge("alert", T["rust1"], s("fix4") - 0.2, x=160, y=470)
            self.red(T["rust1"], 1.2)
        else:
            self.chip(540, 300, "keeps", T["keeps"] - 0.2, T["tested"] - 0.2, accent=GOOD, size=44)
            self.chip(540, 300, "tested", T["tested"] - 0.2, s("cta") - 0.12, accent="#7DD3FC", size=44)
            self.badge("check", T["years1"], s("cta") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (820, 420), 0.4, 0.2
        vrect(c, 0, 0, W, 760, ["#2C2F6B", "#C2607A", "#F4A261"], [0.0, 0.6, 1.0])
        add_glow(c, 820, 470, 220, "#FFB25E", 0.6)
        c.drawCircle(820, 480, 40, P("#FFE3A3"))
        c.drawRect(R(0, 600, W, 650), lin_paint(0, 600, 0, 1250, ["#E39A6A", "#1D5E6E", "#0D3440"], [0.0, 0.2, 1.0]))
        k4 = prog(t, T["t_four"] - 0.2, T["t_four"] + 0.8)
        hol = prog(t, T["t_hol"] - 0.3, T["t_hol"] + 0.3)
        # the bridge deck in side view, a long line of cars with brake lights
        dy = 860
        c.drawRect(R(-20, dy, W + 40, 34), P(DECK[1]))
        for j in range(9):
            c.drawRect(R(30 + j * 130, dy + 34, 26, 380), P(DECK[2]))
        n = int(2 + 12 * hol)
        for j in range(n):
            x = 1040 - j * 92 + 4 * math.sin(t * 0.7 + j)
            car_side(c, x, dy, 0.62, ["#F8FAFC", "#F97316", "#38BDF8", "#A3E635", "#FDE047"][j % 5], lit=hol, flip=True)
        if k4 > 0:                                              # four years of building, a progress bar
            c.drawRRect(rr(190, 380, 700, 36, 18), P("#0F172A", 0.6 * k4))
            c.drawRRect(rr(196, 386, 688 * k4, 24, 12), P(HILITE, k4))
        if hol > 0:                                             # ...and the queue feels as long
            for j in range(int(hol * 8)):
                u = (t * 1.3 + j * 0.27) % 1.0
                c.drawRect(R(560 + u * 300, 760 - u * 300, 46, 38), P("#F8FAFC", 0.85 * (1 - u)))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0D3440", "#030A0E"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 300, "four", T["t_four"] - 0.2, T["t_hol"] - 0.2, accent=HILITE, size=52)
        self.chip(540, 300, "queue", T["t_hol"] - 0.2, self.duration + 1, accent=WARN, size=52)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.whoosh(0.6, False, 61), -14), (0.05, sfx.hum(3.0, 70.0), -22), (T["saudi"], sfx.tick(), -8),
              (T["bahrain"], sfx.tick(), -8), (T["island"], sfx.ding(), -8), (T["sea"] - 0.3, sfx.whoosh(0.8, True, 62), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["drive1"], sfx.womp(), -10),
               (T["drive1"] + 0.3, sfx.alarm(3, 820.0), -14)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 65), -6), (T["piled"], sfx.hiss(1.6, 66), -14),
               (T["rose1"], sfx.ding(), -8), (T["rose1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["waves"], sfx.hiss(1.2, 67), -10), (T["carry1"], sfx.womp(), -10), (T["carry1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["rocks"], sfx.thud(0.4, 68), -6), (T["rocks"] + 0.25, sfx.thud(0.4, 69), -8),
               (T["break1w"], sfx.ding(), -8), (T["break1w"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 70), -6), (T["wall"], sfx.thunk(71), -6),
               (T["block1"], sfx.womp(), -10), (T["block1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["bridge"], sfx.whoosh(0.5, True, 72), -8), (T["flows1"], sfx.ding(), -8), (T["flows1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 73), -6), (T["salty"], sfx.sizzle(0.6, 74), -12),
               (T["rust1"], sfx.creak(0.8, 75), -8), (T["concrete"] + 0.2, sfx.snap(76), -4),
               (T["concrete"] + 0.5, sfx.alarm(3, 820.0), -12)]
        ev += [(T["keeps"], sfx.sparkle(0.6, 9, 77), -8), (T["years1"], sfx.ding(), -8), (T["years1"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["land"], sfx.tick(), -6),
               (T["bridges"], sfx.tick(), -6), (T["border"], sfx.ding(), -6)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_four"], sfx.tick(), -6),
               (T["t_hol"], sfx.buzz(0.4), -14), (T["t_long"], sfx.womp(), -8)]
        return ev


NAME = "causeway"
EPISODE = Causeway
