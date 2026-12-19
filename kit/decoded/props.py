# Shared cartoon props for "decoded" builds (machines, belts, presses, blades, boxes...). A build loads them with
#   exec(open(os.path.join(HERE, 'props.py')).read())
# right after its LABELS. Coordinates are the engine's drawn 1080x1920 space (see decoded.py SCREEN RULE): keep the
# important parts in x 90-660 below y 930 (the camera zoom pushes x > ~660 under the TikTok buttons).

def belt(t, x0, x1, y, u, speed=120, col=(90, 95, 110), h=34):
    t.rr(x0, y, x1, y + h, h / 2, col, 5)
    for k in range(int((x1 - x0) / 60) + 2):
        x = x0 + ((k * 60 - u * speed) % (x1 - x0 + 60))
        if x0 + 8 < x < x1 - 8: t.line([(x, y + 6), (x - 14, y + h - 6)], lt(col, .3) + (255,), 4)
    for x in (x0 + h / 2, x1 - h / 2): t.ell(x, y + h / 2, h / 2 - 4, h / 2 - 4, (150, 155, 170), 3, False)
    t.rr(x0 + 30, y + h, x0 + 50, y + h + 120, 4, (120, 120, 135), 4, False)
    t.rr(x1 - 50, y + h, x1 - 30, y + h + 120, 4, (120, 120, 135), 4, False)

def machine(t, x0, y0, x1, y1, col, u, lights=3, gauge=True):
    t.rr(x0, y0, x1, y1, 22, col, 6)
    t.rr(x0 + 24, y0 + 24, x1 - 24, y0 + 64, 10, dk(col, .55), 4, False)
    for q in range(lights):
        on = (int(u * 5) + q) % 3 == 0
        t.ell(x0 + 50 + q * 44, y0 + 44, 12, 12, (120, 255, 140) if on else (40, 90, 50), 3, False)
    if gauge:
        gx, gy = x1 - 70, y0 + 120
        t.ell(gx, gy, 38, 38, (245, 245, 240), 4, False)
        a = -2.2 + 0.6 * math.sin(u * 3)
        t.line([(gx, gy), (gx + math.cos(a) * 28, gy + math.sin(a) * 28)], (220, 50, 50), 5)

def press(t, cx, ytop, ybot, k, w=150, col=(150, 155, 175)):
    """A stamping ram. k in 0..1 one press cycle: ram goes down then up."""
    d = math.sin(math.pi * max(0, min(1, k)))
    y = lerp(ytop, ybot, d)
    t.rr(cx - 18, ytop - 160, cx + 18, y - 40, 6, (110, 115, 130), 4, False)
    t.rr(cx - w / 2, y - 60, cx + w / 2, y, 10, col, 5)
    return y

def blade(t, x, ytop, ybot, k, w=24):
    d = math.sin(math.pi * max(0, min(1, k)))
    y = lerp(ytop, ybot, d)
    t.poly([(x - w, y - 120), (x + w, y - 120), (x + w, y - 10), (x, y + 10), (x - w, y - 10)], (215, 222, 235), 5)
    t.rr(x - w - 10, y - 160, x + w + 10, y - 115, 8, (230, 120, 60), 5)
    return y

def arrow(t, x0, y0, x1, y1, col=(255, 255, 255), w=12):
    a = math.atan2(y1 - y0, x1 - x0)
    t.line([(x0, y0), (x1 - math.cos(a) * 20, y1 - math.sin(a) * 20)], OUT, w + 8)
    t.line([(x0, y0), (x1 - math.cos(a) * 20, y1 - math.sin(a) * 20)], col, w)
    p = [(x1, y1), (x1 - math.cos(a - .5) * 50, y1 - math.sin(a - .5) * 50), (x1 - math.cos(a + .5) * 50, y1 - math.sin(a + .5) * 50)]
    t.poly(p, col, 5)

def gear(t, cx, cy, r, ang, col=(170, 175, 190), teeth=10):
    pts = []
    for k in range(teeth * 2):
        a = ang + k * math.pi / teeth; rr_ = r if k % 2 == 0 else r * .78
        pts += [(cx + math.cos(a - .12) * rr_, cy + math.sin(a - .12) * rr_), (cx + math.cos(a + .12) * rr_, cy + math.sin(a + .12) * rr_)]
    t.poly(pts, col, 5); t.ell(cx, cy, r * .3, r * .3, dk(col, .7), 4, False)

def steam(t, x, y, u, n=3, col=(255, 255, 255)):
    for k in range(n):
        ph = (u * .8 + k / n) % 1
        yy = y - ph * 160; a = int(200 * (1 - ph))
        t.d.ellipse(sc([x + 20 * math.sin(ph * 6 + k) - 26, yy - 26, x + 20 * math.sin(ph * 6 + k) + 26, yy + 26]), fill=col + (a,))

def sparkle(t, x, y, u, col=(255, 240, 120), s=1.0):
    k = 0.6 + 0.4 * math.sin(u * 8)
    r = 26 * s * k
    t.poly([(x, y - r * 1.6), (x + r * .35, y - r * .35), (x + r * 1.6, y), (x + r * .35, y + r * .35), (x, y + r * 1.6),
            (x - r * .35, y + r * .35), (x - r * 1.6, y), (x - r * .35, y - r * .35)], col, 3)

def house(t, cx, by, w=360, wall=(250, 225, 190), roof=(200, 80, 70), smoke=0.0, u=0):
    t.rr(cx - w / 2, by - w * .7, cx + w / 2, by, 8, wall, 6)
    t.poly([(cx - w / 2 - 30, by - w * .7), (cx, by - w * 1.15), (cx + w / 2 + 30, by - w * .7)], roof, 6)
    t.rr(cx + w * .2, by - w * 1.12, cx + w * .32, by - w * .85, 4, (150, 90, 80), 5)
    t.rr(cx - 40, by - 150, cx + 40, by, 8, (140, 90, 60), 5)
    for wx in (cx - w * .32, cx + w * .32):
        t.rr(wx - 45, by - w * .55, wx + 45, by - w * .55 + 80, 6, (170, 220, 250), 5)
    if smoke > 0:
        for k in range(4):
            ph = (u * .5 + k / 4) % 1
            r = 20 + 40 * ph
            t.d.ellipse(sc([cx + w * .26 - r + 40 * ph, by - w * 1.12 - 200 * ph - r, cx + w * .26 + r + 40 * ph, by - w * 1.12 - 200 * ph + r]),
                        fill=(60, 60, 70, int(200 * smoke * (1 - ph))))

def chart_down(t, x0, y0, x1, y1, k, col=(230, 60, 60)):
    t.rr(x0, y0, x1, y1, 12, (250, 250, 245), 6, False)
    pts = [(x0 + 40, y0 + 80), (x0 + (x1 - x0) * .3, y0 + 120), (x0 + (x1 - x0) * .5, y0 + 90), (x0 + (x1 - x0) * .75, y1 - 120), (x1 - 40, y1 - 50)]
    n = 1 + int(k * (len(pts) - 1))
    if n >= 2: t.line(pts[:n], col, 12)
    if k >= 1: arrow(t, pts[-2][0], pts[-2][1], pts[-1][0] + 10, pts[-1][1] + 20, col, 12)

def kid(t, cx, by, shirt, hair=(60, 40, 30), s=0.55, armL=None, armR=None):
    person(t, cx, by, s, shirt, hair, armL=armL, armR=armR)

def box(t, cx, by, w, h, col=(214, 160, 100), open_=0.0):
    t.rr(cx - w / 2, by - h, cx + w / 2, by, 6, col, 6)
    t.line([(cx - w / 2 + 10, by - h + 20), (cx + w / 2 - 10, by - h + 20)], dk(col, .8), 4)
    if open_ > 0:
        t.poly([(cx - w / 2, by - h), (cx - w / 2 - 50 * open_, by - h - 60 * open_), (cx - 10, by - h - 60 * open_), (cx, by - h)], lt(col, .15), 5)
        t.poly([(cx + w / 2, by - h), (cx + w / 2 + 50 * open_, by - h - 60 * open_), (cx + 10, by - h - 60 * open_), (cx, by - h)], lt(col, .15), 5)

def lightbulb(t, cx, cy, k):
    if k <= 0: return
    s = min(1, k * 3)
    t.ell(cx, cy, 70 * s, 76 * s, (255, 236, 110), 6)
    t.rr(cx - 34 * s, cy + 60 * s, cx + 34 * s, cy + 110 * s, 8, (170, 175, 190), 5)
    for q in range(8):
        a = q * math.pi / 4 + .2
        t.line([(cx + math.cos(a) * 95 * s, cy + math.sin(a) * 95 * s), (cx + math.cos(a) * 130 * s, cy + math.sin(a) * 130 * s)], (255, 236, 110, 230), 8)

def money(t, cx, cy, txt, k, col=(120, 200, 110)):
    if k <= 0: return
    t.rr(cx - 120, cy - 60, cx + 120, cy + 60, 12, col, 6)
    t.ell(cx, cy, 44, 44, lt(col, .3), 4, False)
    t.text(cx, cy + 4, txt, 48, (40, 90, 40, 255), 5, font=F_EN)

def calendar(t, cx, cy, txt, k=1.0):
    t.rr(cx - 110, cy - 110, cx + 110, cy + 110, 14, (250, 250, 245), 6)
    t.rr(cx - 110, cy - 110, cx + 110, cy - 50, 14, (220, 70, 70), 6)
    for x in (cx - 50, cx + 50): t.rr(x - 8, cy - 130, x + 8, cy - 90, 4, (120, 120, 135), 3, False)
    t.text(cx, cy + 30, txt, 64, OUT + (255,), 0, font=F_EN)

F_EN = 'Poppins-Black.ttf'
