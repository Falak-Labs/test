"""Episode 131 - Velcro (Swiss engineer George de Mestral copied the burr seeds that stuck to his dog after a walk in the
Alps; a strip of tiny nylon hooks locks into a second strip of soft loops; the first strips were cotton and wore out, so he
switched to nylon, which is tough and springy; you peel it from one end so one row of hooks lets go at a time; patented in
1955, the name joins the French words velours (velvet) and crochet (hook)).  v2 look, look-3 finish.  A made-up dog, no
brand marks, no real people.

Sets: walk (hook: a dog trots up to a burdock bush, burrs fly onto its back, a lens shows one burr; break1: a close-up of
the fur, a burr stuck in it, one tug and it lets go), strip (fix1: a strip grows thousands of tiny hooks and a gauge says one
hook holds nothing; break2: the hooks reach for nothing; fix2: a strip of soft loops comes down and the hooks slip in),
cotton (break3: a cotton pair opens and closes five times and wears out; fix3: a cotton hook stays bent, a nylon hook
springs back), peel (break4: arrows pull the locked strips straight apart and nothing gives, a padlock; fix4: a hand peels
the top strip off from one end, one row of hooks at a time; cta), shoe (reveal: a sneaker strap with a lens on the lock, the
strap peels open; closer, for the cover), patent (stat: an engineer, a Swiss flag, a paper stamped 1955, then
velours + crochet = VELCRO), library (tag: a rip in a quiet library).
"""
from v2_base import *  # noqa: F401,F403
from tappay import cross, padlock  # noqa: E402

NYL = ("#9BF2EA", "#14B8A6", "#0B6B66")
TOPC = ("#DDD6FE", "#8B5CF6", "#4C1D95")
LOOPC = ("#FFD0E4", "#F472B6", "#9D2E6B")
COT = ("#FFF8E8", "#E7D6AE", "#9A8760")
FUR = ("#E2B27A", "#B27B43", "#6E4521")
BURRC = ("#B5E57F", "#6AA83A", "#2F5D1A")
SHOEC = ("#FFFFFF", "#E2E8F5", "#9AA9C2")
STRAPC = ("#5B7CFA", "#2F4FD6", "#1A2A85")
ELEC = "#FDE047"
HOT = "#FB923C"
SKYB = "#7DD3FC"
SKIN = "#E8B48A"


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


def stepped(u, n):
    """0..1 -> 0..n in n separate ticks, each one eased."""
    v = clamp(u) * n
    k = min(int(v), n - 1)
    return k + smooth(v - k)


# ---------------------------------------------------------------------------------------------- hooks, loops, strips
def hook(c, x, y, h=110, w=34, a=1.0, tilt=0.0, glow=0.0, col=NYL, sw=11.0, k=1.0):
    """One hook standing on (x, y): up, over to the right, and a short tip pointing down."""
    if a <= 0 or k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(k, k)
    p = skia.Path()
    p.moveTo(0, 0)
    p.lineTo(0, -h * 0.62)
    p.cubicTo(0, -h * 1.04, w, -h * 1.04, w, -h * 0.6)
    if glow > 0:
        c.drawPath(p, P(ELEC, 0.55 * glow * a, stroke=sw * 2.3, blur=sw * 0.8))
    c.drawPath(p, P(col[2], a, stroke=sw + 3))
    c.drawPath(p, P(col[1], a, stroke=sw))
    c.save()
    c.translate(-sw * 0.18, -sw * 0.2)
    c.drawPath(p, P(col[0], 0.85 * a, stroke=sw * 0.3))
    c.restore()
    c.restore()


def loop(c, x, y, lw=46, lh=64, a=1.0, col=LOOPC, sw=7.0, pulse=0.0, frayed=0.0, seed=0):
    """A soft loop hanging from (x, y), the lower edge of the strip."""
    if a <= 0:
        return
    k = 1.0 + 0.3 * pulse
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawOval(R(-lw / 2, 0, lw, lh), P(col[2], a, stroke=sw + 2))
    c.drawOval(R(-lw / 2, 0, lw, lh), P(col[1], a, stroke=sw))
    c.drawOval(R(-lw * 0.28, lh * 0.12, lw * 0.56, lh * 0.76), P(col[0], 0.7 * a, stroke=sw * 0.45))
    if frayed > 0:
        rng = random.Random(seed * 7 + 3)
        for _ in range(3):
            ax, ay = rng.uniform(-lw * 0.5, lw * 0.5), rng.uniform(lh * 0.4, lh)
            c.drawLine(ax, ay, ax + rng.uniform(-14, 14) * frayed, ay + rng.uniform(4, 20) * frayed, P(col[2], a, stroke=3))
    if pulse > 0:
        c.drawOval(R(-lw / 2, 0, lw, lh), P("#FFFFFF", 0.7 * pulse * a, stroke=3))
    c.restore()


def band(c, x0, y0, x1, y1, col, a=1.0, r=18):
    c.drawRRect(rr(x0, y0, x1 - x0, y1 - y0, r), lin_paint(0, y0, 0, y1, [col[0], col[1], col[2]], a=a))
    x = x0 + 14
    while x < x1 - 10:
        c.drawLine(x, y0 + 12, x, y1 - 12, P("#FFFFFF", 0.1 * a, stroke=2))
        x += 14
    c.drawRRect(rr(x0, y0, x1 - x0, y1 - y0, r), P("#FFFFFF", 0.35 * a, stroke=3))


def pair(c, x0, x1, yb, t, reveal=1.0, hcol=NYL, tcol=TOPC, lcol=LOOPC, ye=None, front=None, ang=0.0, wear=0.0,
         sway=0.0, glow=0.0, hh=110.0, ph=56.0, a=1.0, topdx=0.0, pulse=0.0, away=0.0):
    """The cross-section of the two strips. Bottom strip: its top edge at yb, hooks standing up from x0 every ph pixels, a
    second row behind. Top strip (if ye is given): its lower edge at ye, loops hanging from it; ye = yb - 118 is 'locked'.
    front / ang: the top strip is peeled off from the left, hinged at x = front and lifted by ang degrees."""
    n = int((x1 - x0) / ph) + 1
    band(c, x0 - 22, yb, x1 + 40, yb + 64, hcol, a)
    xs = [x0 + i * ph for i in range(n)]
    for row in (0, 1):
        for i, xx in enumerate(xs):
            hx = xx + (ph / 2 if row == 0 else 0.0)
            if hx > x1 + 1:
                continue
            u = (hx - x0) / max(1.0, x1 - x0)
            k = e_back(prog(reveal, u * 0.7, u * 0.7 + 0.3))
            if k <= 0:
                continue
            free = front is not None and hx + 17 < front
            tilt = sway * math.sin(t * 5.0 + i * 0.9 + row * 2.0) + wear * 34.0
            sc_ = 0.82 if row == 0 else 1.0
            hook(c, hx, yb + 4, hh * sc_ * (1 - 0.28 * wear), 34 * sc_, a * (0.55 if row == 0 else 1.0), tilt,
                 0.0 if free else glow, hcol, k=k)
    if ye is None:
        return
    xa = (x0 - 22) if front is None else front
    c.save()
    c.translate(topdx, 0)
    if xa < x1 + 30:
        band(c, xa, ye - 64, x1 + 40, ye, tcol, a)
    for i, xx in enumerate(xs):
        for row in (0, 1):
            lx = xx + 17 + (ph / 2 if row == 0 else 0.0)
            if lx > xa + 6 and lx < x1 + 36:
                loop(c, lx, ye - 2, 46 * (0.84 if row == 0 else 1.0), 64 * (1 - 0.18 * wear), a * (0.55 if row == 0 else 1.0), lcol,
                     pulse=pulse, frayed=wear, seed=i + row * 20)
    c.restore()
    if front is not None and ang > 0:
        L = front - (x0 - 22)
        c.save()
        c.translate(front + topdx - 520 * away, ye - 110 * away)
        c.rotate(ang + 6 * away)
        al = a * (1 - away)
        band(c, -L, -64, 0, 0, tcol, al)
        for i, xx in enumerate(xs):
            for row in (0, 1):
                lx = xx + 17 + (ph / 2 if row == 0 else 0.0) - front
                if lx < -6 and lx > -L + 6:
                    loop(c, lx, -2, 46 * (0.84 if row == 0 else 1.0), 64, al * (0.55 if row == 0 else 1.0), lcol, seed=i + row * 20)
        c.restore()


def lens_open(c, x, y, r, k=1.0, bg="#0B1630"):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    p = skia.Path()
    p.addCircle(0, 0, r)
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawCircle(0, 0, r, lin_paint(0, -r, 0, r, ["#16264F", bg]))


def lens_close(c, x, y, r, k=1.0, a=1.0):
    c.restore()
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    add_glow(c, 0, 0, r * 1.3, SKYB, 0.25 * a)
    c.drawCircle(0, 0, r, P("#FFFFFF", 0.95 * a, stroke=10))
    c.drawCircle(0, 0, r + 9, P(SKYB, 0.4 * a, stroke=6))
    c.drawLine(r * 0.72, r * 0.72, r * 1.3, r * 1.3, P("#E2E8F0", a, stroke=22))
    c.restore()


def arrow(c, x0, y0, x1, y1, col, a=1.0, w=18.0):
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - math.cos(ang) * w * 1.7, y1 - math.sin(ang) * w * 1.7
    c.drawLine(x0, y0, hx, hy, P(col, a, stroke=w))
    nx, ny = -math.sin(ang), math.cos(ang)
    c.drawPath(path_of([(x1, y1), (hx + nx * w * 1.5, hy + ny * w * 1.5), (hx - nx * w * 1.5, hy - ny * w * 1.5)]), P(col, a))


def hand(c, x, y, s=1.0, rot=0.0, a=1.0):
    """A pinching hand: a rounded palm with a thumb, the pinch point at (x, y)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-14, -34, 120, 68, 32), lin_paint(0, -34, 0, 34, [SKIN, "#C98A60"], a=a))
    c.drawRRect(rr(-14, -34, 120, 68, 32), P("#FFFFFF", 0.3 * a, stroke=3))
    c.drawRRect(rr(-26, -8, 70, 28, 14), lin_paint(0, -8, 0, 20, ["#F3C9A5", "#C98A60"], a=a))
    c.restore()


# ---------------------------------------------------------------------------------------------- the dog, the burr, the fur
def burr(c, x, y, r, a=1.0, rot=0.0, glow=0.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if glow > 0:
        add_glow(c, 0, 0, r * 2.4, ELEC, 0.55 * glow * a)
    n = 20
    sw = max(2.0, r * 0.07)
    for i in range(n):
        th = math.radians(i * 360.0 / n)
        ca, sa = math.cos(th), math.sin(th)
        x1, y1 = ca * r * 1.34, sa * r * 1.34
        c.drawLine(ca * r * 0.7, sa * r * 0.7, x1, y1, P(BURRC[2], a, stroke=sw))
        c.drawLine(x1, y1, x1 - sa * r * 0.22 - ca * r * 0.1, y1 + ca * r * 0.22 - sa * r * 0.1, P(BURRC[2], a, stroke=sw))
    c.drawCircle(0, 0, r, rad_paint(-r * 0.3, -r * 0.35, r * 1.3, [BURRC[0], BURRC[1], BURRC[2]], [0.0, 0.5, 1.0], a))
    c.drawCircle(0, 0, r, P("#FFFFFF", 0.25 * a, stroke=2))
    c.restore()


BURR_SPOTS = [(-50, -262), (30, -274), (-118, -240)]


def dog(c, x, y, s, t, walk=0.0, nb=0, shake=0.0):
    """A made-up dog seen from the side, facing right, feet at (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    contact_shadow(c, 0, 0, 380, 0.4, 30)
    c.save()
    c.translate(0, -110)
    c.rotate(shake * math.sin(t * 38))
    c.translate(0, 110)
    sw = math.sin(t * 9.0) * 24 * walk
    for dx, sg in ((-112, 1), (-78, -1), (92, -1), (126, 1)):                  # four legs
        c.save()
        c.translate(dx, -130)
        c.rotate(sw * sg * 1.1)
        c.drawRRect(rr(-19, 0, 38, 128, 16), lin_paint(-19, 0, 19, 0, [FUR[1], FUR[2]]))
        c.drawOval(R(-24, 112, 56, 28), P(FUR[2]))
        c.restore()
    c.save()                                                                    # tail
    c.translate(-160, -222)
    c.rotate(-40 + math.sin(t * 13) * 16)
    tail = skia.Path()
    tail.moveTo(0, 0)
    tail.quadTo(-40, -40, -86, -34)
    c.drawPath(tail, P(FUR[2], 1.0, stroke=34))
    c.drawPath(tail, P(FUR[1], 1.0, stroke=26))
    c.restore()
    c.drawOval(R(-178, -280, 356, 176), lin_paint(0, -280, 0, -104, [FUR[0], FUR[1], FUR[2]]))     # body
    c.drawOval(R(-178, -280, 356, 176), P("#FFFFFF", 0.22, stroke=3))
    c.drawOval(R(-58, -188, 190, 84), P(FUR[0], 0.35))
    c.drawCircle(190, -256, 68, rad_paint(168, -284, 120, [FUR[0], FUR[1], FUR[2]], [0.0, 0.5, 1.0]))   # head
    c.drawOval(R(212, -262, 104, 72), lin_paint(0, -262, 0, -190, [FUR[0], FUR[1]]))                    # snout
    c.drawCircle(306, -240, 15, P("#1B1410"))
    c.drawCircle(214, -276, 9, P("#1B1410"))
    c.drawCircle(217, -279, 3.2, P("#FFFFFF"))
    c.save()                                                                    # floppy ear
    c.translate(160, -300)
    c.rotate(14 + math.sin(t * 9.0) * 6 * walk)
    c.drawOval(R(-30, -6, 60, 118), lin_paint(0, 0, 0, 110, [FUR[1], FUR[2]]))
    c.restore()
    for i in range(min(nb, len(BURR_SPOTS))):
        burr(c, BURR_SPOTS[i][0], BURR_SPOTS[i][1], 22, rot=i * 40)
    c.restore()
    c.restore()


_RNG = random.Random(11)
FUR_PTS = [(_RNG.random(), _RNG.random(), _RNG.uniform(0, 360), _RNG.uniform(26, 50), _RNG.randrange(3)) for _ in range(170)]


def fur_patch(c, x, y, w, h, a=1.0):
    c.save()
    c.clipRRect(rr(x, y, w, h, 34), skia.ClipOp.kIntersect, True)
    c.drawRect(R(x, y, w, h), lin_paint(0, y, 0, y + h, [FUR[1], FUR[2]], a=a))
    for fx, fy, ang, r, k in FUR_PTS:
        c.drawArc(R(x + fx * w - r, y + fy * h - r, 2 * r, 2 * r), ang, 250, False, P(FUR[k], 0.9 * a, stroke=8))
    c.restore()
    c.drawRRect(rr(x, y, w, h, 34), P("#FFFFFF", 0.35 * a, stroke=4))


# ---------------------------------------------------------------------------------------------- the sneaker
def sneaker(c, x, y, s, flap=0.0, a=1.0, show_patch=True):
    """A made-up sneaker facing right, bottom middle at (x, y); the strap's loose end lifts by flap degrees."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.Path()
    body.moveTo(-372, -60)
    body.lineTo(-372, -235)
    body.cubicTo(-372, -290, -330, -310, -270, -312)
    body.lineTo(-110, -318)
    body.cubicTo(-60, -300, 0, -240, 80, -200)
    body.cubicTo(180, -160, 280, -140, 350, -112)
    body.cubicTo(392, -96, 396, -76, 392, -60)
    body.close()
    c.drawPath(body, P("#000000", 0.3 * a, blur=14))
    c.drawPath(body, lin_paint(0, -318, 0, -60, [SHOEC[0], SHOEC[1], SHOEC[2]], a=a))
    c.drawPath(body, P("#8EA0BE", 0.9 * a, stroke=4))
    c.drawOval(R(-292, -326, 190, 30), P("#2B3550", a))                           # the opening and the tongue
    c.drawOval(R(-292, -326, 190, 30), P("#8EA0BE", 0.9 * a, stroke=3))
    c.drawRRect(rr(-130, -352, 80, 50, 18), lin_paint(0, -352, 0, -302, ["#FFFFFF", "#C9D5EA"], a=a))
    c.drawRRect(rr(-130, -352, 80, 50, 18), P("#8EA0BE", 0.9 * a, stroke=3))
    c.drawRRect(rr(-372, -190, 56, 126, 18), lin_paint(0, -190, 0, -64, [STRAPC[0], STRAPC[2]], a=a))   # heel patch
    seam = skia.Path()
    seam.moveTo(240, -150)
    seam.quadTo(310, -128, 336, -62)
    c.drawPath(seam, P("#8EA0BE", 0.9 * a, stroke=5))
    c.drawRRect(rr(-394, -64, 788, 64, 26), lin_paint(0, -64, 0, 0, ["#FFB066", "#FB923C", "#C2570C"], a=a))
    c.drawRRect(rr(-394, -64, 788, 64, 26), P("#FFFFFF", 0.4 * a, stroke=3))
    for i in range(5):                                                          # sole grooves
        c.drawLine(-330 + i * 160, -14, -300 + i * 160, -14, P("#7C2D12", 0.5 * a, stroke=5))
    ax, ay, bx, by = -170.0, -306.0, 40.0, -132.0
    ln = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / ln, (by - ay) / ln
    nx, ny = -uy, ux
    hw = 42.0
    hl = ln * 0.58
    hx, hy = ax + ux * hl, ay + uy * hl
    if show_patch:                                                              # the loops patch on the shoe, under the flap
        c.drawPath(path_of([(hx + nx * hw * 0.8, hy + ny * hw * 0.8), (bx + nx * hw * 0.8, by + ny * hw * 0.8),
                            (bx - nx * hw * 0.8, by - ny * hw * 0.8), (hx - nx * hw * 0.8, hy - ny * hw * 0.8)]),
                   lin_paint(0, -250, 0, -100, [LOOPC[0], LOOPC[1]], a=a))
    c.drawPath(path_of([(ax + nx * hw, ay + ny * hw), (hx + nx * hw, hy + ny * hw), (hx - nx * hw, hy - ny * hw),
                        (ax - nx * hw, ay - ny * hw)]), lin_paint(0, -310, 0, -190, [STRAPC[0], STRAPC[1], STRAPC[2]], a=a))
    c.save()                                                                    # the loose end
    c.translate(hx, hy)
    c.rotate(-flap)
    fl = ln - hl
    fp = path_of([(0, -hw), (ux * 0 + fl, -hw), (fl, hw), (0, hw)])
    c.save()
    c.rotate(math.degrees(math.atan2(uy, ux)))
    if flap > 4:
        c.drawRRect(rr(6, -hw * 0.7, fl - 14, hw * 1.4, 10), lin_paint(0, -hw, 0, hw, [NYL[0], NYL[1]], a=a))
        for i in range(5):
            c.drawLine(18 + i * (fl - 40) / 4, -hw * 0.5, 18 + i * (fl - 40) / 4, hw * 0.5, P(NYL[2], 0.6 * a, stroke=3))
    else:
        c.drawPath(fp, lin_paint(0, -hw, 0, hw, [STRAPC[0], STRAPC[1], STRAPC[2]], a=a))
    c.drawPath(fp, P("#FFFFFF", 0.4 * a, stroke=3))
    c.restore()
    c.restore()
    c.drawLine(ax + nx * hw * 0.9, ay + ny * hw * 0.9, hx + nx * hw * 0.9, hy + ny * hw * 0.9, P("#FFFFFF", 0.45 * a, stroke=2))
    c.restore()


def wire_flag(c, x, y, s, a=1.0):
    """A Swiss flag: a red square with a white cross."""
    if a <= 0:
        return
    c.drawRRect(rr(x - 90 * s, y - 90 * s, 180 * s, 180 * s, 12 * s), lin_paint(0, y - 90 * s, 0, y + 90 * s, ["#F87171", "#DC2626"], a=a))
    c.drawRRect(rr(x - 22 * s, y - 62 * s, 44 * s, 124 * s, 4 * s), P("#FFFFFF", a))
    c.drawRRect(rr(x - 62 * s, y - 22 * s, 124 * s, 44 * s, 4 * s), P("#FFFFFF", a))
    c.drawRRect(rr(x - 90 * s, y - 90 * s, 180 * s, 180 * s, 12 * s), P("#FFFFFF", 0.5 * a, stroke=4))


class Velcro(EpisodeV2):
    BUILD_NO = 131
    LOOK = 3
    FIRST_SET = "walk"
    CLEAR = "#06141A"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "VELCRO", "ar_sa": "الفيلكرو"}
    EMPH = {"en": ["VELCRO", "SEED", "DOG", "STRIP", "THOUSANDS", "HOOKS", "LOOPS", "COTTON", "NYLON", "TOUGH", "SPRINGY", "PEEL",
                   "ROW", "OPEN", "FOLLOW", "MANHOLE", "1955", "VELVET", "HOOK", "CONGRATS", "YOURSELF", "QUIETLY", "LIBRARY"],
            "ar_sa": ["الفيلكرو", "بذرة", "بكلب", "شريط", "آلاف", "الخطاطيف", "حلقات", "الحلقات", "القطن", "النايلون", "قوي",
                      "يرجع", "تقشرها", "والتقشير", "صف", "تفتحها", "تابعنا", "المنهول", "المخمل", "الخطاف", "مبروك", "بنفسك",
                      "بهدوء", "المكتبة"]}
    KEYS = {"ar_sa": {
        ("hook", "VELCRO"): "الفيلكرو", ("hook", "SEED"): "بذرة", ("hook", "STUCK"): "علقت", ("hook", "DOG"): "كلب",
        ("break1", "COPY"): "تسوي", ("break1", "GRIP"): "يمسك", ("break1", "TUG"): "بسحبة",
        ("fix1", "STRIP"): "شريط", ("fix1", "THOUSANDS"): "لاف", ("fix1", "TINY"): "الصغيرة", ("fix1", "ONE"): "الواحد",
        ("fix1", "HOLDS"): "يمسك",
        ("break2", "HOOKS"): "الخطاطيف", ("break2", "GRAB"): "تمسكه", ("break2", "WHAT"): "وش",
        ("fix2", "SECOND"): "ثاني", ("fix2", "LOOPS"): "حلقات", ("fix2", "SLIP"): "تدخل", ("fix2", "HOLD"): "وتمسك",
        ("break3", "COTTON"): "القطن", ("break3", "WORE"): "يتلف", ("break3", "FEW"): "بسرعة",
        ("fix3", "NYLON"): "النايلون", ("fix3", "TOUGH"): "قوي", ("fix3", "SPRINGY"): "يرجع",
        ("break4", "HOLDS"): "مسكها", ("break4", "OPEN"): "تفتحها",
        ("fix4", "PEEL"): "تقشرها", ("fix4", "END"): "الطرف", ("fix4", "ROW"): "صف", ("fix4", "EASILY"): "بسهولة",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "MANHOLE"): "المنهول",
        ("reveal", "THOUSANDS"): "لاف", ("reveal", "LOOPS"): "الحلقات", ("reveal", "PEEL"): "والتقشير", ("reveal", "ROW"): "صف",
        ("stat", "SWISS"): "السويسري", ("stat", "GEORGE"): "جورج", ("stat", "1955"): "ألف", ("stat", "FRENCH"): "فرنسيتين",
        ("stat", "VELVET"): "المخمل", ("stat", "HOOK"): "الخطاف",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SHOE"): "الحذاء", ("tag", "QUIETLY"): "بهدوء", ("tag", "LIBRARY"): "المكتبة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: manhole cover"),
                   "stat": [],
                   "stat2": [("1955", "THE PATENT"), ("2", "FRENCH WORDS")],
                   "L": {"seed": "A BURR SEED", "stuckdog": "IT STUCK TO A DOG",
                         "copy": "HOW DO YOU COPY THIS GRIP?", "tug": "IT LETS GO WITH ONE TUG",
                         "strip": "A STRIP OF TINY HOOKS", "one": "ONE HOOK HOLDS ALMOST NOTHING",
                         "g1": "ONE HOOK", "g2": "THOUSANDS OF HOOKS",
                         "need": "HOOKS NEED SOMETHING TO GRAB", "what": "WHAT DO THEY HOLD ON TO?",
                         "loops": "A SECOND STRIP OF SOFT LOOPS", "slip": "THE HOOKS SLIP IN AND HOLD",
                         "cotton": "THE FIRST STRIPS WERE COTTON", "wore": "COTTON WORE OUT",
                         "nylon": "SO HE SWITCHED TO NYLON", "tough": "TOUGH", "springy": "AND SPRINGY",
                         "holds": "IT HOLDS SO WELL", "open": "HOW DO YOU OPEN IT?",
                         "peel": "PEEL IT FROM ONE END", "row": "ONE ROW OF HOOKS AT A TIME",
                         "lock": "HOOKS LOCK INTO SOFT LOOPS", "peelrow": "A PEEL OPENS THEM ROW BY ROW",
                         "swiss": "A SWISS ENGINEER", "eq": "VELOURS + CROCHET = VELCRO", "fr": "THE NAME: VELVET + HOOK",
                         "name": "VELCRO", "shoe": "HOLDS A SHOE SHUT", "lib": "BUT NOT QUIETLY IN A LIBRARY"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: غطاء المنهول"),
                      "stat": [],
                      "stat2": [("1955", "سنة البراءة"), ("2", "كلمتين فرنسيتين")],
                      "L": {"seed": "بذرة شوكية", "stuckdog": "علقت بكلب",
                            "copy": "كيف ننسخ هالمسكة؟", "tug": "تنفك بسحبة وحدة",
                            "strip": "شريط خطاطيف صغيرة", "one": "الخطاف الواحد ما يمسك شي",
                            "g1": "خطاف واحد", "g2": "آلاف الخطاطيف",
                            "need": "الخطاطيف تحتاج شي تمسكه", "what": "وش تمسك؟",
                            "loops": "شريط ثاني من الحلقات الناعمة", "slip": "الخطاطيف تدخل وتمسك",
                            "cotton": "أول الشرايط كانت قطن", "wore": "القطن يتلف بسرعة",
                            "nylon": "فجرّب النايلون", "tough": "قوي", "springy": "ويرجع لشكله",
                            "holds": "تمسك قوي", "open": "كيف تفتحها؟",
                            "peel": "تقشرها من الطرف", "row": "صف خطاطيف كل مرة",
                            "lock": "الخطاطيف تدخل في الحلقات", "peelrow": "التقشير يفتحها صف صف",
                            "swiss": "مهندس سويسري", "eq": "VELOURS + CROCHET = VELCRO", "fr": "الاسم: المخمل + الخطاف",
                            "name": "الفيلكرو", "shoe": "يقفل الحذاء", "lib": "بس مو بهدوء في المكتبة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "velcro": ("hook", "VELCRO", 0.15), "seed": ("hook", "SEED", 0.55), "stuck": ("hook", "STUCK", 0.75),
            "dog": ("hook", "DOG", 0.92),
            "copy": ("break1", "COPY", 0.3), "grip": ("break1", "GRIP", 0.5), "tug": ("break1", "TUG", 0.92),
            "strip1": ("fix1", "STRIP", 0.2), "thousands": ("fix1", "THOUSANDS", 0.4), "tiny": ("fix1", "TINY", 0.5),
            "one": ("fix1", "ONE", 0.78), "holds1": ("fix1", "HOLDS", 0.88),
            "hooks2": ("break2", "HOOKS", 0.2), "grab": ("break2", "GRAB", 0.55), "what": ("break2", "WHAT", 0.75),
            "second": ("fix2", "SECOND", 0.2), "loops": ("fix2", "LOOPS", 0.5), "slip": ("fix2", "SLIP", 0.72),
            "hold2": ("fix2", "HOLD", 0.92),
            "cotton": ("break3", "COTTON", 0.4), "wore": ("break3", "WORE", 0.7), "few": ("break3", "FEW", 0.85),
            "nylon": ("fix3", "NYLON", 0.4), "tough": ("fix3", "TOUGH", 0.7), "springy": ("fix3", "SPRINGY", 0.92),
            "holds4": ("break4", "HOLDS", 0.3), "open": ("break4", "OPEN", 0.9),
            "peel": ("fix4", "PEEL", 0.1), "end": ("fix4", "END", 0.25), "row": ("fix4", "ROW", 0.5),
            "easily": ("fix4", "EASILY", 0.93),
            "follow": ("cta", "FOLLOW", 0.1), "manhole": ("cta", "MANHOLE", 0.85),
            "thousands5": ("reveal", "THOUSANDS", 0.1), "loops5": ("reveal", "LOOPS", 0.45), "peel5": ("reveal", "PEEL", 0.62),
            "row5": ("reveal", "ROW", 0.82),
            "swiss": ("stat", "SWISS", 0.1), "george": ("stat", "GEORGE", 0.2), "y1955": ("stat", "1955", 0.4),
            "french": ("stat", "FRENCH", 0.7), "velvet": ("stat", "VELVET", 0.85), "hook5": ("stat", "HOOK", 0.96),
            "cong2": ("closer", "CONGRATS", 0.16),
            "shoe": ("tag", "SHOE", 0.35), "quietly": ("tag", "QUIETLY", 0.75), "library": ("tag", "LIBRARY", 0.92)})
        T["stuck"] = max(T["stuck"], T["seed"] + 0.5)
        T["dog"] = max(T["dog"], T["stuck"] + 0.4)
        T["grip"] = max(T["grip"], T["copy"] + 0.3)
        T["tug"] = max(T["tug"], T["grip"] + 0.5)
        T["thousands"] = max(T["thousands"], T["strip1"] + 0.3)
        T["tiny"] = max(T["tiny"], T["thousands"] + 0.4)
        T["one"] = max(T["one"], T["tiny"] + 0.5)
        T["holds1"] = max(T["holds1"], T["one"] + 0.3)
        T["grab"] = max(T["grab"], T["hooks2"] + 0.4)
        T["what"] = max(T["what"], T["grab"] + 0.4)
        T["loops"] = max(T["loops"], T["second"] + 0.3)
        T["slip"] = max(T["slip"], T["loops"] + 0.4)
        T["hold2"] = max(T["hold2"], T["slip"] + 0.5)
        T["wore"] = max(T["wore"], T["cotton"] + 0.5)
        T["few"] = max(T["few"], T["wore"] + 0.3)
        T["tough"] = max(T["tough"], T["nylon"] + 0.5)
        T["springy"] = max(T["springy"], T["tough"] + 0.6)
        T["open"] = max(T["open"], T["holds4"] + 0.6)
        T["end"] = max(T["end"], T["peel"] + 0.3)
        T["row"] = max(T["row"], T["end"] + 0.4)
        T["easily"] = max(T["easily"], T["row"] + 1.0)
        T["loops5"] = max(T["loops5"], T["thousands5"] + 0.4)
        T["peel5"] = max(T["peel5"], T["loops5"] + 0.4)
        T["row5"] = max(T["row5"], T["peel5"] + 0.4)
        T["george"] = max(T["george"], T["swiss"] + 0.3)
        T["y1955"] = max(T["y1955"], T["george"] + 0.4)
        T["french"] = max(T["french"], T["y1955"] + 0.8)
        T["velvet"] = max(T["velvet"], T["french"] + 0.3)
        T["hook5"] = max(T["hook5"], T["velvet"] + 0.3)
        T["quietly"] = max(T["quietly"], T["shoe"] + 0.8)
        T["library"] = max(T["library"], T["quietly"] + 0.3)
        self.cut(s("fix1") - 0.12, "strip", -1)
        self.cut(s("break3") - 0.12, "cotton", 1)
        self.cut(s("break4") - 0.12, "peel", -1)
        self.cut(s("reveal") - 0.12, "shoe", 1)
        self.cut(s("stat") - 0.12, "patent", -1)
        self.cut(s("closer") - 0.12, "shoe", 1)
        self.cut(s("tag") - 0.2, "library", -1)
        self.spans = [(T["tug"], T["holds1"]), (T["grab"], T["hold2"]), (T["wore"], T["springy"]), (T["open"], T["easily"])]
        self.shakes = [(T["tug"] + 0.3, 0.3, 6), (T["what"], 0.25, 4), (T["wore"] + 0.5, 0.3, 5), (T["open"], 0.35, 6),
                       (T["hold2"], 0.25, 4), (s("closer") + 0.2, 0.3, 5), (T["library"] + 0.1, 0.4, 8)]
        # the peel: one row of hooks at a time
        self.peel_t0 = T["peel"] + 0.2
        self.peel_t1 = T["easily"] - 0.3
        self.peel_n = 14
        self.reveal_t0 = T["peel5"] - 0.1
        self.reveal_t1 = s("stat") - 0.35

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B2A33", "#06141A"])

    # ------------------------------------------------------------------ shared pieces
    def floor(self, c, top="#14515A"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02070A"]))

    def backdrop(self, c, t, cols, glow=("#5EEAD4", 0.3), gxy=(540, 650)):
        vrect(c, 0, 0, W, 1260, cols, [0.0, 0.6, 1.0])
        add_glow(c, gxy[0], gxy[1], 620, glow[0], glow[1])
        for i in range(13):
            for j in range(15):
                x = (i * 96 + t * 6) % (W + 96) - 48
                c.drawCircle(x, 60 + j * 84, 2.5, P("#FFFFFF", 0.07))

    def hills(self, c, y0, amp, col, seed):
        p = skia.Path()
        p.moveTo(0, 1260)
        for x in range(0, W + 61, 60):
            yy = y0 - amp * (0.5 + 0.5 * math.sin(x * 0.006 + seed)) - amp * 0.4 * math.sin(x * 0.017 + seed * 2)
            p.lineTo(x, yy)
        p.lineTo(W, 1260)
        p.close()
        c.drawPath(p, lin_paint(0, y0 - amp, 0, 1260, [col, shade(col, -0.55)]))

    def peel_front(self, t):
        """(front x, lift angle, flying away 0..1) of the peel in the fix4 set, x0 = 150."""
        u = prog(t, self.peel_t0, self.peel_t1)
        k = stepped(u, self.peel_n)
        front = 150 + 6 + 56 * k
        ang = (34 - 22 * u * u) * e_out(prog(t, self.peel_t0 - 0.2, self.peel_t0 + 0.25))
        away = e_in(prog(t, self.peel_t1 + 0.05, self.peel_t1 + 0.6))
        return front, ang, away

    # ------------------------------------------------------------------ set: walk (hook, break1)
    def draw_walk(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.3
        self.backdrop(c, t, ["#07222B", "#0F4A55", "#1B766F"], glow=("#5EEAD4", 0.25), gxy=(540, 760))
        if ph == "hook":
            self.hills(c, 1010, 120, "#0E5C5A", 1.0)
            self.hills(c, 1130, 90, "#0B4A46", 2.3)
            for bx, by, br in ((900, 1130, 100), (840, 1170, 86), (960, 1180, 80), (880, 1075, 80)):         # the burdock bush
                c.drawCircle(bx, by, br, rad_paint(bx - br * 0.3, by - br * 0.4, br * 1.4, ["#4ADE80", "#15803D", "#14532D"], [0.0, 0.5, 1.0]))
            bush = ((850, 1100), (930, 1130), (880, 1030), (820, 1180))
            nb = sum(1 for i in range(3) if t >= T["stuck"] + 0.05 + i * 0.22)
            for i, (bx, by) in enumerate(bush):
                if i < 3 and t >= T["stuck"] + 0.05 + i * 0.22 - 0.55:
                    continue
                burr(c, bx, by, 22, rot=i * 33)
            dx = lerp(-380, 400, e_out(prog(t, 0.15, T["seed"] + 0.4)))
            walking = 1.0 - prog(t, T["seed"] + 0.1, T["seed"] + 0.6)
            dog(c, dx, 1215, 0.92, t, walk=walking, nb=nb, shake=7 * bump(t, T["dog"] - 0.1, T["dog"] + 0.7))
            for i in range(3):                                                  # the burrs fly onto its back
                land = T["stuck"] + 0.05 + i * 0.22
                u = prog(t, land - 0.55, land)
                if 0 < u < 1.0:
                    bx0, by0 = bush[i][0], bush[i][1]
                    tx = dx + BURR_SPOTS[i][0] * 0.92
                    ty = 1215 + BURR_SPOTS[i][1] * 0.92
                    burr(c, lerp(bx0, tx, e_out(u)), lerp(by0, ty, u) - 260 * math.sin(math.pi * u), 22, rot=u * 300)
                elif u >= 1.0 and t < land + 0.35:
                    add_glow(c, dx + BURR_SPOTS[i][0] * 0.92, 1215 + BURR_SPOTS[i][1] * 0.92, 90, "#FFFFFF", 0.7 * (1 - prog(t, land, land + 0.35)))
            k = e_back(prog(t, T["seed"] - 0.1, T["seed"] + 0.35)) * (1 - prog(t, T["stuck"] + 0.9, T["stuck"] + 1.2))
            if k > 0.02:
                lx, ly, lr = 760, 640, 180
                c.drawLine(dx - 46, 974, lx - 60, ly + 150, P("#FFFFFF", 0.3 * k, stroke=4))
                lens_open(c, lx, ly, lr, k)
                burr(c, 0, 10, 92, rot=t * 20, glow=bump(t, T["seed"], T["stuck"] + 0.6))
                lens_close(c, lx, ly, lr, k)
        else:                                                                   # break1: a burr stuck in fur, one tug
            self.hills(c, 1010, 120, "#0E5C5A", 1.0)
            k = e_back(prog(t, s("break1") - 0.05, s("break1") + 0.45))
            c.save()
            c.translate(540, 870)
            c.scale(k, k)
            c.translate(-540, -870)
            fur_patch(c, 90, 520, 900, 700)
            d = e_out(prog(t, T["tug"] - 0.1, T["tug"] + 0.4))
            fl = prog(t, T["tug"] + 0.4, T["tug"] + 1.0)
            ox, oy = d * 120 + fl * 520, -d * 170 - fl * 520
            glow = bump(t, T["grip"] - 0.1, T["grip"] + 0.9)
            if 0 < d < 0.97:
                for j in range(9):
                    th = math.radians(18 + j * 18)
                    axx, ayy = 540 + math.cos(th) * 120 * 1.34, 880 + math.sin(th) * 120 * 1.34
                    c.drawLine(axx, ayy, axx + ox, ayy + oy, P(FUR[2], 0.95, stroke=5))
            burr(c, 540 + ox, 880 + oy, 120, a=1 - fl, rot=-d * 25, glow=glow)
            if 0.9 < d < 1.0 or (d >= 1.0 and t < T["tug"] + 0.6):
                add_glow(c, 600, 800, 240, "#FFFFFF", 0.45 * (1 - prog(t, T["tug"] + 0.35, T["tug"] + 0.6)))
            c.restore()
        self.floor(c, "#14515A")

    def ui_walk(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "seed", T["seed"] - 0.1, T["stuck"] - 0.1, accent=GOOD, size=44)
            self.chip(540, 340, "stuckdog", T["stuck"] - 0.1, s("break1") - 0.12, accent=ELEC, size=44)
        else:
            self.red(T["tug"] + 0.3)
            self.chip(540, 340, "copy", s("break1") + 0.1, T["tug"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "tug", T["tug"] - 0.1, s("fix1") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["tug"] + 0.3, s("fix1") - 0.2, x=930, y=620)

    # ------------------------------------------------------------------ set: strip (fix1, break2, fix2)
    def draw_strip(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.backdrop(c, t, ["#071C2B", "#0C3A57", "#14618A"], glow=("#38BDF8", 0.25), gxy=(540, 800))
        X0, X1, YB = 150, 878, 1040
        if ph == "fix1":
            yb = YB + 520 * (1 - e_out(prog(t, s("fix1") - 0.1, s("fix1") + 0.55)))
            pair(c, X0, X1, yb, t, reveal=prog(t, T["thousands"] - 0.15, T["thousands"] + 1.0))
            k = e_back(prog(t, T["tiny"] - 0.1, T["tiny"] + 0.35)) * (1 - prog(t, T["one"] - 0.25, T["one"] - 0.05))
            if k > 0.02:                                                        # a lens on one hook
                lx, ly, lr = 800, 640, 175
                lens_open(c, lx, ly, lr, k)
                c.drawRect(R(-200, 70, 400, 140), lin_paint(0, 70, 0, 210, [NYL[0], NYL[1], NYL[2]]))
                hook(c, -40, 80, 230, 78, 1.0, 0.0, 0.0, NYL, 26.0)
                lens_close(c, lx, ly, lr, k)
            p = prog(t, T["one"] - 0.1, T["one"] + 0.35)
            rows = [(self.L["g1"], 0.05 * e_out(prog(t, T["one"], T["one"] + 0.5)), WARN),
                    (self.L["g2"], 0.92 * e_out(prog(t, T["holds1"] - 0.1, T["holds1"] + 0.7)), GOOD)]
            v2.gauge(c, 190, 470, rows, p, w=700)
        elif ph == "break2":
            pair(c, X0, X1, YB, t, sway=16.0 * prog(t, T["hooks2"] - 0.2, T["hooks2"] + 0.4), glow=0.0)
            for i, (qx, qy) in enumerate(((330, 850), (560, 790), (790, 850))):
                k = prog(t, T["what"] - 0.3 + i * 0.18, T["what"] + 0.1 + i * 0.18)
                text(c, "?", qx, qy - 10 * math.sin(t * 3 + i), 150, ELEC, "Poppins-Black", a=k * (0.7 + 0.3 * math.sin(t * 4 + i)))
        else:                                                                   # fix2
            YE = YB - 118
            ye_hi = 600
            ye = lerp(ye_hi, YE, e_io(prog(t, T["slip"] - 0.1, T["slip"] + 0.55)))
            enter = e_out(prog(t, s("fix2") - 0.1, T["second"] + 0.3))
            ye = ye - 500 * (1 - enter)
            lock = prog(t, T["slip"] + 0.5, T["hold2"] + 0.1)
            pair(c, X0, X1, YB, t, ye=ye, glow=0.9 * bump(t, T["hold2"] - 0.1, T["hold2"] + 1.0),
                 pulse=bump(t, T["loops"], T["loops"] + 0.8), topdx=2.5 * math.sin(t * 60) * (1 - prog(t, T["hold2"] + 0.2, T["hold2"] + 0.35)) * lock)
            if lock > 0:
                for i in range(7):
                    u = (i + 0.5) / 7
                    add_glow(c, lerp(150, 880, u) + 17, YB - 80, 46, ELEC, 0.7 * bump(t, T["slip"] + 0.35 + u * 0.3, T["slip"] + 0.9 + u * 0.3))
        self.floor(c, "#14618A")

    def ui_strip(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 340, "strip", T["strip1"] - 0.1, T["one"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "one", T["one"] - 0.1, s("break2") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["holds1"] + 0.4, s("break2") - 0.15, x=930, y=720)
        elif ph == "break2":
            self.red(T["what"])
            self.chip(540, 340, "need", T["hooks2"] - 0.1, T["what"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "what", T["what"] - 0.1, s("fix2") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["what"], s("fix2") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "loops", T["second"] - 0.1, T["slip"] - 0.1, accent=LOOPC[1], size=44)
            self.chip(540, 340, "slip", T["slip"] - 0.1, s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["hold2"] + 0.3, s("break3") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: cotton (break3, fix3)
    def draw_cotton(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.25
        self.backdrop(c, t, ["#241A12", "#3E2D1C", "#5C4429"], glow=("#FBBF24", 0.2), gxy=(540, 800))
        X0, X1, YB = 150, 878, 1040
        if ph == "break3":
            u = prog(t, T["cotton"] - 0.1, T["few"] + 0.7)
            wear = e_io(prog(u, 0.0, 1.0))
            lift = 100 * (0.5 - 0.5 * math.cos(2 * math.pi * 5 * u)) * (1 if u < 1 else 0)
            pair(c, X0, X1, YB, t, hcol=COT, tcol=COT, lcol=COT, ye=YB - 118 - lift, wear=wear)
            uses = 5.0 * u
            c.drawRRect(rr(300, 560, 480, 100, 50), P("#000000", 0.3))
            c.drawRRect(rr(300, 560, 480, 100, 50), P("#FFFFFF", 0.3, stroke=3))
            for i in range(5):
                on = clamp(uses - i)
                col = mix(GOOD, WARN, i / 4.0)
                c.drawCircle(364 + i * 88, 610, 26, P("#FFFFFF", 0.15))
                if on > 0:
                    c.drawCircle(364 + i * 88, 610, 26 * e_back(on), P(col))
            if wear > 0.9:
                cross(c, 540, 860, 170, prog(wear, 0.9, 1.0), 0.9)
        else:                                                                   # fix3: cotton stays bent, nylon springs back
            yb = 1120
            ent = e_back(prog(t, T["nylon"] - 0.2, T["nylon"] + 0.35))
            band(c, 190, yb, 880, yb + 70, COT, a=1.0)
            c.drawRRect(rr(186, yb - 4, 354, 78, 18), lin_paint(0, yb, 0, yb + 70, [NYL[0], NYL[1], NYL[2]], a=min(1.0, ent)))
            press = e_io(prog(t, T["tough"] - 0.15, T["tough"] + 0.45)) * (1 - e_io(prog(t, T["springy"] - 0.05, T["springy"] + 0.2)))
            rel = prog(t, T["springy"] - 0.05, T["springy"] + 1.0)
            wob = math.sin(rel * 22) * math.exp(-rel * 4.5) * 12 if rel > 0 else 0.0
            hook(c, 700, yb + 2, 300, 100, 1.0, 34.0, 0.0, COT, 32.0)           # the cotton hook stays bent
            tilt = 32.0 * press + wob
            hook(c, 340, yb + 2, 300, 100, min(1.0, ent), tilt, 0.6 * bump(t, T["springy"] - 0.05, T["springy"] + 0.9), NYL, 32.0, k=max(0.01, ent))
            if ent > 0.9 and (press > 0.002 or rel < 0.6):                       # the pusher comes in from the left
                hc = 190.0
                ctx = 340 + hc * math.sin(math.radians(tilt))
                cyy = yb - hc * math.cos(math.radians(tilt))
                c.drawRRect(rr(ctx - 232, cyy - 38, 224, 76, 18), lin_paint(0, cyy - 38, 0, cyy + 38, [IRON_[0], IRON_[1], IRON_[2]]))
                c.drawRRect(rr(ctx - 232, cyy - 38, 224, 76, 18), P("#FFFFFF", 0.4, stroke=3))
                c.drawRRect(rr(20, cyy - 16, max(10.0, ctx - 232 - 20), 32, 8), lin_paint(0, cyy - 16, 0, cyy + 16, [IRON_[1], IRON_[2]]))
            if rel > 0:
                add_glow(c, 380, yb - 240, 120, GOOD, 0.5 * bump(rel, 0.0, 0.6))
        self.floor(c, "#5C4429")

    def ui_cotton(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.red(T["wore"] + 0.4)
            self.chip(540, 340, "cotton", T["cotton"] - 0.1, T["wore"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "wore", T["wore"] - 0.1, s("fix3") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["wore"] + 0.5, s("fix3") - 0.2, x=930, y=620)
        else:
            self.chip(540, 340, "nylon", T["nylon"] - 0.1, T["tough"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "tough", T["tough"] - 0.1, T["springy"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "springy", T["springy"] - 0.1, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["springy"] + 0.3, s("break4") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: peel (break4, fix4, cta)
    def draw_peel(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.backdrop(c, t, ["#150F33", "#2A1B66", "#43299A"], glow=("#A78BFA", 0.25), gxy=(540, 780))
        X0, X1, YB = 150, 878, 1040
        YE = YB - 118
        if ph == "break4":
            pull = prog(t, T["holds4"] - 0.1, T["holds4"] + 0.4)
            jit = 3.0 * math.sin(t * 55) * pull
            pair(c, X0, X1, YB, t, ye=YE, glow=0.8 * pull, topdx=jit)
            if pull > 0:
                arrow(c, 380, YE - 64 - 70, 170 - 20 * math.sin(t * 20), YE - 64 - 70, WARN, a=pull, w=20)
                arrow(c, 700, YB + 64 + 70, 910 + 20 * math.sin(t * 20), YB + 64 + 70, WARN, a=pull, w=20)
            lk = e_back(prog(t, T["holds4"] + 0.1, T["holds4"] + 0.6))
            if lk > 0:
                c.save()
                c.translate(540, 650)
                c.scale(lk, lk)
                padlock(c, 0, 0, 190, a=min(1.0, lk), shut=1.0)
                c.restore()
        else:
            front, ang, away = self.peel_front(t)
            if ang <= 0.01:
                front = None
            pair(c, X0, X1, YB, t, ye=YE, front=front, ang=ang, glow=0.0, away=away)
            if ph == "fix4" and away < 0.05 and ang > 1 and front is not None:  # the hand and the row that lets go
                L = front - (X0 - 22)
                ex, ey = front - L * math.cos(math.radians(ang)), YE - L * math.sin(math.radians(ang)) - 30
                hand(c, ex - 4, ey, 1.0, rot=180 + 10)
                u = prog(t, self.peel_t0, self.peel_t1)
                k = stepped(u, self.peel_n)
                fr = k - math.floor(k)
                add_glow(c, front, YE + 20, 70, ELEC, 0.8 * (1 - abs(2 * fr - 1)) * (1 if u < 1 else 0))
            if ph == "cta" or away > 0.9:
                add_glow(c, 540, YB - 40, 360, GOOD, 0.14)
        self.floor(c, "#43299A")

    def ui_peel(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.red(T["open"])
            self.chip(540, 340, "holds", T["holds4"] - 0.1, T["open"] - 0.1, accent=GOOD, size=44)
            self.chip(540, 340, "open", T["open"] - 0.1, s("fix4") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["open"], s("fix4") - 0.2, x=930, y=620)
        elif ph == "fix4":
            self.chip(540, 340, "peel", T["peel"] - 0.1, T["row"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "row", T["row"] - 0.1, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["easily"] + 0.3, s("cta") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: shoe (reveal, closer)
    def draw_shoe(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.3
        self.backdrop(c, t, ["#1B1030", "#3A1C5A", "#5B2A86"], glow=("#F472B6", 0.25), gxy=(540, 850))
        if ph == "reveal":
            u = prog(t, self.reveal_t0, self.reveal_t1)
            flap = 58 * e_io(prog(t, self.reveal_t0, self.reveal_t0 + 0.7))
            sx, sy, ss = 470, 1190, 0.95
            sneaker(c, sx, sy, ss, flap=flap)
            k = e_back(prog(t, T["thousands5"] - 0.2, T["thousands5"] + 0.3))
            if k > 0.02:
                lx, ly, lr = 790, 650, 190
                c.drawLine(sx - 20, sy - 250, lx - 70, ly + 140, P("#FFFFFF", 0.3 * k, stroke=4))
                lens_open(c, lx, ly, lr, k)
                c.scale(0.92, 0.92)
                kk = stepped(u, 8)
                front = -185 + 8 + 56 * kk
                ang = 32 * e_out(prog(t, self.reveal_t0, self.reveal_t0 + 0.4))
                if ang <= 0.01:
                    front = None
                pair(c, -185, 185, 60, t, ye=60 - 118, front=front, ang=ang, glow=0.7 * bump(t, T["loops5"] - 0.2, T["loops5"] + 0.9))
                lens_close(c, lx, ly, lr, k)
        else:                                                                   # closer: the strap shut, a happy shoe
            k = e_back(prog(t, s("closer") - 0.1, s("closer") + 0.5))
            sneaker(c, 540, 1180, 1.05 * (0.9 + 0.1 * k), flap=0.0, a=1.0)
            add_glow(c, 460, 960, 300, ELEC, 0.18 * (0.6 + 0.4 * math.sin(t * 3)))
        self.floor(c, "#5B2A86")

    def ui_shoe(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 340, "lock", T["thousands5"] - 0.1, T["peel5"] - 0.1, accent=SKYB, size=44)
            self.chip(540, 340, "peelrow", T["peel5"] - 0.1, s("stat") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["row5"] + 0.4, s("stat") - 0.15, x=930, y=1000)
        else:
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=ELEC, size=56)

    # ------------------------------------------------------------------ set: patent (stat)
    def draw_patent(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.25
        self.backdrop(c, t, ["#0B1430", "#14295C", "#1C3B7A"], glow=("#38BDF8", 0.22), gxy=(540, 900))
        sl = e_io(prog(t, T["french"] - 0.45, T["french"] + 0.3))
        c.save()
        c.translate(-1150 * sl, 0)
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        c.save()                                                                 # the paper
        c.translate(660, 985)
        c.rotate(-4)
        c.scale(0.9 * k, 0.9 * k)
        c.drawRRect(rr(-230 + 8, -290 + 14, 460, 580, 14), P("#000000", 0.35, blur=14))
        c.drawRRect(rr(-230, -290, 460, 580, 14), lin_paint(0, -290, 0, 290, ["#E9EEF8", "#B9C6DD"]))
        c.drawRRect(rr(-200, -262, 260, 26, 8), P("#64748B"))
        for i in range(5):
            c.drawRRect(rr(-200, -210 + i * 34, 400 - (i % 2) * 90, 14, 6), P("#8795AD"))
        c.drawRRect(rr(-200, -26, 400, 190, 14), P("#DCE4F3"))
        hook(c, -110, 120, 130, 42, 1.0, 0.0, 0.0, NYL, 13.0)
        loop(c, -90, -10, 56, 76, 1.0, LOOPC, 8.0)
        hook(c, 40, 120, 130, 42, 1.0, 0.0, 0.0, NYL, 13.0)
        loop(c, 60, -10, 56, 76, 1.0, LOOPC, 8.0)
        sk = e_back(prog(t, T["y1955"] - 0.15, T["y1955"] + 0.3))
        if sk > 0:
            c.save()
            c.translate(110, 210)
            c.rotate(-14)
            c.scale(sk, sk)
            c.drawCircle(0, 0, 92, P(WARN, 0.18))
            c.drawCircle(0, 0, 92, P(WARN, 0.95, stroke=9))
            c.drawCircle(0, 0, 74, P(WARN, 0.8, stroke=3))
            text(c, "1955", 0, 20, 56, WARN, "Poppins-Black")
            c.restore()
        c.restore()
        wk = e_back(prog(t, T["swiss"] - 0.2, T["swiss"] + 0.3))
        person(c, 230, 1215, 380, "#EF4444", t, pose="point" if wk > 0.9 else "stand", face=1, hat="none")
        wire_flag(c, 230, 765, 0.8 * wk, a=min(1.0, wk))
        c.restore()
        c.save()                                                                 # velours + crochet = velcro
        c.translate(1150 * (1 - sl), 0)
        for i, (word, col) in enumerate((("velours", LOOPC[1]), ("crochet", NYL[1]))):
            kk = e_back(prog(t, T["french"] - 0.1 + i * 0.3, T["french"] + 0.35 + i * 0.3))
            yy = 760 + i * 180
            c.save()
            c.translate(540, yy)
            c.scale(kk, kk)
            c.drawRRect(rr(-270, -66, 540, 132, 34), P("#000000", 0.3, blur=12))
            c.drawRRect(rr(-270, -66, 540, 132, 34), lin_paint(0, -66, 0, 66, [shade(col, 0.25), col, shade(col, -0.25)]))
            c.drawRRect(rr(-270, -66, 540, 132, 34), P("#FFFFFF", 0.6, stroke=4))
            text(c, word, 0, 26, 84, "#FFFFFF", "Poppins-Black")
            c.restore()
        pk = e_back(prog(t, T["velvet"] - 0.1, T["velvet"] + 0.3))
        if pk > 0.05:
            text(c, "+", 540, 880, 100 * pk, ELEC, "Poppins-Black", a=min(1.0, pk))
        ek = e_back(prog(t, T["hook5"] - 0.15, T["hook5"] + 0.35))
        if ek > 0:
            c.save()
            c.translate(540, 1150)
            c.scale(ek, ek)
            add_glow(c, 0, 0, 300, ELEC, 0.3)
            c.drawRRect(rr(-300, -78, 600, 156, 40), lin_paint(0, -78, 0, 78, ["#FFF3A0", "#FDE047", "#CA8A04"]))
            c.drawRRect(rr(-300, -78, 600, 156, 40), P("#FFFFFF", 0.8, stroke=5))
            text(c, "VELCRO", 0, 36, 108, "#1B1030", "Poppins-Black")
            c.restore()
        c.restore()
        self.floor(c, "#1C3B7A")

    def ui_patent(self, c, t, tw):
        T, s = self.T, self.tl.s
        xs = (740, 340) if self.rtl else (340, 740)
        for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("y1955", "french"), self.STAT_COLORS):
            v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3), col)
        self.chip(540, 640, "swiss", T["swiss"] - 0.1, T["french"] - 0.4, accent=SKYB, size=44)
        self.chip(540, 640, "fr", T["french"] - 0.2, s("closer") - 0.12, accent=ELEC, size=44)
        self.badge("check", T["hook5"] + 0.4, s("closer") - 0.2, x=930, y=880)

    # ------------------------------------------------------------------ set: library (tag)
    def draw_library(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.3, 0.2
        self.backdrop(c, t, ["#2B1D12", "#4A3320", "#6B4A2E"], glow=("#FDBA74", 0.2), gxy=(540, 800))
        rng = random.Random(4)
        for row in range(3):                                                    # the bookshelves
            y0 = 520 + row * 230
            c.drawRRect(rr(40, y0 + 190, W - 80, 24, 6), lin_paint(0, y0 + 190, 0, y0 + 214, ["#8B5E34", "#5A3A1C"]))
            x = 52
            while x < W - 90:
                bw = rng.uniform(34, 62)
                bh = rng.uniform(120, 184)
                col = mix(rng.choice(["#E11D48", "#2563EB", "#16A34A", "#F59E0B", "#7C3AED", "#0EA5E9", "#F97316"]), "#2B1D12", 0.5)
                c.drawRRect(rr(x, y0 + 190 - bh, bw, bh, 5), lin_paint(0, y0 + 190 - bh, 0, y0 + 190, [shade(col, 0.15), shade(col, -0.25)]))
                c.drawLine(x + bw * 0.5, y0 + 190 - bh + 14, x + bw * 0.5, y0 + 190 - 14, P("#FFFFFF", 0.25, stroke=3))
                x += bw + 4
        wk = e_back(prog(t, s("tag") + 0.1, s("tag") + 0.6))
        sh = e_back(prog(t, T["shoe"] - 0.1, T["shoe"] + 0.3))
        rip = prog(t, T["quietly"] - 0.1, T["quietly"] + 0.35)
        person(c, 330, 1215, 440, "#3B82F6", t, pose="carry", face=1, hat="none", a=min(1.0, wk))
        if sh > 0:
            sneaker(c, 515, 1030, 0.38 * min(1.0, sh), flap=50 * e_out(rip), a=min(1.0, sh))
        if rip > 0:
            for i in range(3):
                u = ((t - T["quietly"]) * 1.6 + i * 0.33) % 1.0
                c.drawArc(R(560 - 60 - 160 * u, 930 - 60 - 160 * u, 120 + 320 * u, 120 + 320 * u), -40, 80, False, P(HOT, 0.8 * (1 - u), stroke=8))
        lb = e_back(prog(t, T["library"] - 0.3, T["library"] + 0.2))
        person(c, 850, 1215, 400, "#8B5CF6", t, pose="look" if lb < 0.9 else "point", face=-1, hat="none", hair="#C2410C", a=min(1.0, max(wk, lb)))
        if lb > 0.05:
            sc_ = min(1.0, lb)
            c.save()
            c.translate(850, 760)
            c.scale(sc_, sc_)
            c.drawRRect(rr(-60, -34, 120, 68, 34), P("#FFFFFF", 0.95))
            c.drawPath(path_of([(-16, 32), (4, 32), (-26, 62)]), P("#FFFFFF", 0.95))
            text(c, "!", 0, 22, 70, WARN, "Poppins-Black")
            c.restore()
        self.floor(c, "#4A3320")

    def ui_library(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.chip(540, 340, "shoe", T["shoe"] - 0.1, T["quietly"] - 0.2, accent=GOOD, size=44)
        self.chip(540, 340, "lib", T["quietly"] - 0.2, self.duration + 1, accent=WARN, size=44)
        self.badge("check", T["shoe"] + 0.3, T["quietly"] - 0.2, x=930, y=620)
        self.badge("alert", T["quietly"] + 0.1, self.duration + 1, x=930, y=620)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (T["seed"], sfx.pop(110), -6)]
        for i in range(3):
            ev.append((T["stuck"] + 0.05 + i * 0.22, sfx.thud(0.25, 111 + i), -8))
        ev.append((T["stuck"] + 0.3, sfx.chime(), -8))
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 115), -6), (T["grip"], sfx.click(116), -6),
               (T["tug"], sfx.snap(117), -3), (T["tug"] + 0.3, sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 118), -6), (T["thousands"], sfx.sparkle(1.0, 14, 119), -10),
               (T["tiny"], sfx.pop(120), -6), (T["one"], sfx.ding(), -8), (T["holds1"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 121), -6), (T["what"], sfx.womp(), -8),
               (T["what"] + 0.1, sfx.buzz(0.3), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 122), -6), (T["second"], sfx.pop(123), -6),
               (T["slip"] + 0.3, sfx.lock_click(124), -4), (T["slip"] + 0.45, sfx.lock_click(125), -6),
               (T["hold2"], sfx.ding(), -8), (T["hold2"] + 0.4, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 126), -6)]
        u0, u1 = T["cotton"] - 0.1, T["few"] + 0.7
        for i in range(5):
            ev.append((lerp(u0, u1, (i + 0.5) / 5.0), sfx.tick(), -8))
        ev += [(T["wore"] + 0.5, sfx.womp(), -8), (T["wore"] + 0.55, sfx.creak(0.6, 127), -10)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 128), -6), (T["nylon"], sfx.pop(129), -6),
               (T["tough"], sfx.thud(0.3, 130), -4), (T["springy"], sfx.pop(131), -4), (T["springy"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 132), -6), (T["holds4"] + 0.1, sfx.lock_click(133), -6),
               (T["open"], sfx.womp(), -8), (T["open"] + 0.1, sfx.buzz(0.3), -12)]
        ev += [(s("fix4") - 0.0, sfx.whoosh(0.35, True, 134), -8), (self.peel_t0, sfx.hiss(0.5, 135), -10)]
        for i in range(self.peel_n):
            ev.append((lerp(self.peel_t0, self.peel_t1, (i + 0.5) / self.peel_n), sfx.tick(), -10))
        ev += [(T["easily"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["thousands5"], sfx.pop(95), -6),
               (T["loops5"], sfx.lock_click(96), -6), (self.reveal_t0 + 0.1, sfx.hiss(0.5, 97), -10)]
        for i in range(8):
            ev.append((lerp(self.reveal_t0, self.reveal_t1, (i + 0.5) / 8.0), sfx.tick(), -12))
        ev += [(T["row5"] + 0.4, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 98), -6), (T["swiss"], sfx.pop(99), -6),
               (T["y1955"], sfx.thud(0.3, 100), -3), (T["y1955"] + 0.05, sfx.pop(101), -3),
               (T["french"] - 0.3, sfx.whoosh(0.6, True, 102), -10), (T["french"], sfx.pop(103), -6),
               (T["velvet"], sfx.pop(104), -6), (T["hook5"], sfx.sparkle(0.8, 10, 105), -8), (T["hook5"] + 0.1, sfx.chime(), -8)]
        ev += [(T["cong2"], sfx.pop(106), -2), (T["cong2"], sfx.sparkle(1.4, 18, 107), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 108), -6), (T["shoe"], sfx.pop(109), -6),
               (T["quietly"], sfx.hiss(0.7, 136), -4), (T["quietly"] + 0.05, sfx.snap(137), -3),
               (T["library"], sfx.womp(), -8)]
        return ev


IRON_ = ("#C9D3E0", "#7B8799", "#374152")
NAME = "velcro"
EPISODE = Velcro
