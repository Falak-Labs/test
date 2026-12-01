"""Episode 129 - how a tap-to-pay bank card works (EMVCo and NFC Forum notes, card-network contactless pages, Octopus history:
a contactless card has no battery; the reader's 13.56 MHz magnetic field couples into the wire loop in the card and induces
the current that wakes the chip; it only works within about 4 cm; every tap makes a one-time code, so a recorded copy is
useless; a phone pays with a stand-in number (a token), so the shop never sees the real card number; Hong Kong's Octopus
card took the trains in 1997).  v2 look, look-3 finish.  A generic blue card, no bank brand, no real people.

Sets: desk (hook: the card, a crossed-out battery, a magnifier on the chip; break1: a crossed-out plug and question marks;
cta; closer, for the cover), field (fix1: the reader's invisible field, the wire loop lights up, electricity runs to the chip;
break2: the reader far away from the card, the field dies out; fix2: the field is two thumbs tall; reveal: power goes in, the
chip's code comes back), codes (break3: a masked thief's recorder catches the signal; fix3: a new code for every tap, the
copy is refused), phone (break4: a phone with no card inside; fix4: a stand-in number goes to the reader, the real one stays
locked), watch (stat: a stopwatch and a metro car; tag: half a second against a minute of searching a bag).
"""
from v2_base import *  # noqa: F401,F403
from phone import phone  # noqa: E402

CARD = ("#67D1FF", "#2F6BFF", "#1B2A8F")
GOLDC = ("#FFF0B8", "#F5B83D", "#A8731A")
FIELDC = "#7DD3FC"
ELEC = "#FDE047"
CODEC = "#C4B5FD"
SLATE = ("#64748B", "#334155", "#1E293B")


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def loop_pt(w_, h_, u):
    """Point at fraction u (0..1) round a w_ x h_ rectangle centred on the origin, clockwise from the top-left corner."""
    d = (u % 1.0) * 2 * (w_ + h_)
    if d < w_:
        return -w_ / 2 + d, -h_ / 2
    d -= w_
    if d < h_:
        return w_ / 2, -h_ / 2 + d
    d -= h_
    if d < w_:
        return w_ / 2 - d, h_ / 2
    d -= w_
    return -w_ / 2, h_ / 2 - d


# ---------------------------------------------------------------------------------------------- small icons
def waves(c, x, y, s, a=1.0, col="#FFFFFF", lit=4.0):
    """The contactless symbol: arcs opening to the right, centred on (x, y); lit = how many arcs are bright."""
    if a <= 0:
        return
    for k in range(4):
        r = s * (0.28 + 0.26 * k)
        c.drawArc(R(x - r, y - r, 2 * r, 2 * r), -44, 88, False, P(col, a * (1.0 if k < lit else 0.3), stroke=max(3.0, s * 0.09)))


def cross(c, x, y, s, k, a=1.0):
    """A red 'no' sign (ring and slash) over something; k 0..1 draws it in."""
    if k <= 0 or a <= 0:
        return
    wd = max(6.0, s * 0.13)
    c.drawCircle(x, y, s, P(WARN, 0.16 * k * a))
    c.drawArc(R(x - s, y - s, 2 * s, 2 * s), -90, 360 * e_out(k), False, P(WARN, a, stroke=wd))
    kk = prog(k, 0.4, 1.0)
    if kk > 0:
        d = s * 0.7
        c.drawLine(x - d, y - d, x - d + 2 * d * kk, y - d + 2 * d * kk, P(WARN, a, stroke=wd))


def battery(c, x, y, w, a=1.0, lvl=0.0):
    if a <= 0:
        return
    h = w * 0.5
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, h * 0.22), P("#E2E8F0", 0.95 * a, stroke=max(5.0, w * 0.04)))
    c.drawRRect(rr(x + w / 2 + 4, y - h * 0.18, w * 0.07, h * 0.36, 5), P("#E2E8F0", 0.95 * a))
    for k in range(3):
        c.drawRRect(rr(x - w / 2 + w * 0.07 + k * w * 0.29, y - h / 2 + h * 0.15, w * 0.24, h * 0.7, 6),
                    P("#4ADE80" if k < 3 * lvl else "#334155", 0.9 * a))


def plug(c, x, y, s, a=1.0):
    """A two-prong mains plug, prongs up, with its cord."""
    if a <= 0:
        return
    for sx in (-1, 1):
        c.drawRRect(rr(x + sx * s * 0.2 - s * 0.05, y - s * 0.62, s * 0.1, s * 0.36, 4), P("#CBD5E1", a))
    c.drawRRect(rr(x - s * 0.42, y - s * 0.3, s * 0.84, s * 0.55, s * 0.16),
                lin_paint(x - s * 0.42, 0, x + s * 0.42, 0, ["#64748B", "#E2E8F0", "#64748B"], a=a))
    c.drawRRect(rr(x - s * 0.42, y - s * 0.3, s * 0.84, s * 0.55, s * 0.16), P("#FFFFFF", 0.4 * a, stroke=3))
    c.drawLine(x, y + s * 0.25, x, y + s * 0.62, P("#94A3B8", a, stroke=max(6.0, s * 0.08)))


BOLT = [(0.25, -1.0), (-0.5, 0.1), (-0.05, 0.1), (-0.25, 1.0), (0.5, -0.15), (0.05, -0.15)]


def bolt(c, x, y, s, col=ELEC, a=1.0):
    if a <= 0:
        return
    p = skia.Path()
    for i, (px, py) in enumerate(BOLT):
        (p.moveTo if i == 0 else p.lineTo)(x + px * s, y + py * s)
    p.close()
    add_glow(c, x, y, s * 1.6, col, 0.5 * a)
    c.drawPath(p, P(col, a))
    c.drawPath(p, P("#FFFFFF", 0.7 * a, stroke=max(2.0, s * 0.05)))


def die(c, x, y, r, t, a=1.0):
    """A magnifier over the chip: a processor die with pins and a pulsing core."""
    if a <= 0 or r <= 0:
        return
    add_glow(c, x, y, r * 1.5, FIELDC, 0.25 * a)
    c.drawCircle(x, y, r, P("#0B1630", a))
    c.save()
    pth = skia.Path()
    pth.addCircle(x, y, r - 5)
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    d = r
    for k in range(6):
        pp = -d / 2 + d * (k + 0.5) / 6
        for sg in (-1, 1):
            c.drawRRect(rr(x + sg * d * 0.58 - d * 0.1, y + pp - d * 0.03, d * 0.2, d * 0.06, 3), P("#CBD5E1", 0.9 * a))
            c.drawRRect(rr(x + pp - d * 0.03, y + sg * d * 0.58 - d * 0.1, d * 0.06, d * 0.2, 3), P("#CBD5E1", 0.9 * a))
    c.drawRRect(rr(x - d / 2, y - d / 2, d, d, d * 0.08), lin_paint(x - d / 2, y - d / 2, x + d / 2, y + d / 2, ["#334155", "#0F172A"], a=a))
    for k in range(-2, 3):
        c.drawLine(x - d * 0.4, y + k * d * 0.16, x + d * 0.4, y + k * d * 0.16, P(FIELDC, 0.28 * a, stroke=2))
        c.drawLine(x + k * d * 0.16, y - d * 0.4, x + k * d * 0.16, y + d * 0.4, P(FIELDC, 0.28 * a, stroke=2))
    pulse = 0.55 + 0.45 * math.sin(t * 6)
    add_glow(c, x, y, d * 0.6, ELEC, 0.5 * pulse * a)
    core = d * 0.34
    c.drawRRect(rr(x - core / 2, y - core / 2, core, core, 8), P(GOLDC[1], a))
    c.restore()
    c.drawCircle(x, y, r, P("#FFFFFF", a, stroke=max(6.0, r * 0.06)))
    c.drawLine(x + r * 0.72, y + r * 0.72, x + r * 1.22, y + r * 1.22, P("#FFFFFF", a, stroke=max(10.0, r * 0.12)))


def eye(c, x, y, s, a=1.0, look=(0.0, 0.0)):
    if a <= 0:
        return
    p = skia.Path()
    p.moveTo(x - s, y)
    p.quadTo(x, y - s * 0.95, x + s, y)
    p.quadTo(x, y + s * 0.95, x - s, y)
    p.close()
    c.drawPath(p, P("#F8FAFC", a))
    c.drawPath(p, P("#475569", a, stroke=max(3.0, s * 0.06)))
    ix, iy = x + look[0] * s * 0.3, y + look[1] * s * 0.3
    c.drawCircle(ix, iy, s * 0.38, P("#2563EB", a))
    c.drawCircle(ix, iy, s * 0.18, P("#0B1220", a))
    c.drawCircle(ix - s * 0.08, iy - s * 0.1, s * 0.07, P("#FFFFFF", a))


def padlock(c, x, y, s, a=1.0, shut=1.0):
    if a <= 0:
        return
    lift = (1 - shut) * s * 0.3
    c.drawArc(R(x - s * 0.3, y - s * 0.78 - lift, s * 0.6, s * 0.8), 180, 180, False, P("#E2E8F0", a, stroke=max(6.0, s * 0.13)))
    c.drawLine(x - s * 0.3, y - s * 0.38 - lift, x - s * 0.3, y - s * 0.26, P("#E2E8F0", a, stroke=max(6.0, s * 0.13)))
    c.drawLine(x + s * 0.3, y - s * 0.38 - lift, x + s * 0.3, y - s * 0.26, P("#E2E8F0", a, stroke=max(6.0, s * 0.13)))
    c.drawRRect(rr(x - s * 0.45, y - s * 0.28, s * 0.9, s * 0.7, s * 0.12), lin_paint(0, y - s * 0.28, 0, y + s * 0.42, [GOLDC[0], GOLDC[1], GOLDC[2]], a=a))
    c.drawCircle(x, y + s * 0.02, s * 0.09, P("#3B2A0A", a))
    c.drawRect(R(x - s * 0.03, y + s * 0.02, s * 0.06, s * 0.2), P("#3B2A0A", a))


def thumb(c, x, y, w, h, a=1.0):
    """A thumb seen from the front, (x, y) the top-left corner."""
    if a <= 0:
        return
    c.drawRRect(rr(x, y, w, h, w * 0.46), lin_paint(x, 0, x + w, 0, ["#E0A981", "#F3C9A5", "#D9A07A"], a=a))
    c.drawRRect(rr(x + w * 0.2, y + h * 0.08, w * 0.6, h * 0.32, w * 0.2), P("#FBE4D0", 0.95 * a))
    c.drawRRect(rr(x, y, w, h, w * 0.46), P("#8A5A3A", 0.6 * a, stroke=2))
    c.drawLine(x + w * 0.3, y + h * 0.72, x + w * 0.7, y + h * 0.72, P("#B97B53", 0.7 * a, stroke=3))


def ticket(c, x, y, w, code, col=CODEC, a=1.0, dots=False, grey=False):
    """A little code ticket: a one-time code (dots = a masked number)."""
    if a <= 0:
        return
    h = w * 0.5
    fill = ["#2B2F45", "#1B1F33"] if grey else ["#2A2070", "#120F33"]
    colr = "#94A3B8" if grey else col
    c.drawRRect(rr(x - w / 2 + 3, y - h / 2 + 9, w, h, 18), P("#000000", 0.4 * a, blur=10))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 18), lin_paint(0, y - h / 2, 0, y + h / 2, fill, a=a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 18), P(colr, 0.95 * a, stroke=4))
    size = w * 0.27
    if dots:
        for k in range(4):
            c.drawCircle(x - w * 0.38 + k * w * 0.07, y, w * 0.024, P(colr, a))
        text(c, code, x + w * 0.2, y + size * 0.3, size * 0.78, colr, "Poppins-Black", a=a)
    else:
        text(c, code, x, y + size * 0.36, size, colr, "Poppins-Black", a=a)


def stopwatch(c, x, y, r, ang, a=1.0, arc=0.0):
    if a <= 0:
        return
    add_glow(c, x, y, r * 1.5, FIELDC, 0.18 * a)
    c.drawRRect(rr(x - r * 0.13, y - r * 1.3, r * 0.26, r * 0.28, 6), P("#94A3B8", a))
    c.drawCircle(x, y, r * 1.08, lin_paint(x - r, y - r, x + r, y + r, ["#E2E8F0", "#64748B"], a=a))
    c.drawCircle(x, y, r * 0.96, P("#F8FAFC", a))
    for k in range(12):
        th = math.radians(k * 30)
        r0, r1 = r * (0.8 if k % 3 == 0 else 0.86), r * 0.93
        c.drawLine(x + r0 * math.sin(th), y - r0 * math.cos(th), x + r1 * math.sin(th), y - r1 * math.cos(th),
                   P("#475569", a, stroke=max(3.0, r * (0.035 if k % 3 == 0 else 0.02))))
    if arc > 0:
        c.drawArc(R(x - r * 0.66, y - r * 0.66, r * 1.32, r * 1.32), -90, arc, False, P(GOOD, 0.9 * a, stroke=r * 0.13))
    th = math.radians(ang)
    c.drawLine(x - r * 0.12 * math.sin(th), y + r * 0.12 * math.cos(th), x + r * 0.78 * math.sin(th), y - r * 0.78 * math.cos(th),
               P("#EF4444", a, stroke=max(5.0, r * 0.045)))
    c.drawCircle(x, y, r * 0.07, P("#1E293B", a))


def train(c, x, y, w, a=1.0):
    """A metro car from the side, centred on (x, y)."""
    if a <= 0:
        return
    h = w * 0.16
    top = y - h / 2
    c.drawRRect(rr(x - w / 2 + 4, top + 12, w, h, h * 0.3), P("#000000", 0.35 * a, blur=12))
    c.drawRRect(rr(x - w / 2, top, w, h, h * 0.3), lin_paint(0, top, 0, top + h, ["#F1F5F9", "#CBD5E1", "#94A3B8"], [0.0, 0.5, 1.0], a))
    c.drawRect(R(x - w / 2, top + h * 0.72, w, h * 0.12), P("#22D3EE", a))
    n = 6
    for k in range(n):
        wx_ = x - w / 2 + w * (k + 0.5) / n
        door = k in (1, 4)
        ww = w * (0.1 if door else 0.085)
        c.drawRRect(rr(wx_ - ww / 2, top + h * 0.14, ww, h * 0.5, 8), P("#0F2A52", a))
        c.drawRRect(rr(wx_ - ww / 2, top + h * 0.14, ww * 0.35, h * 0.5, 8), P("#FFFFFF", 0.18 * a))
        if door:
            c.drawLine(wx_, top + h * 0.1, wx_, top + h * 0.86, P("#64748B", a, stroke=3))
    for sg in (-1, 1):
        c.drawCircle(x + sg * w * 0.33, top + h + 4, h * 0.13, P("#334155", a))
    c.drawLine(x - w * 0.62, top + h + h * 0.13 + 6, x + w * 0.62, top + h + h * 0.13 + 6, P("#475569", a, stroke=6))


def bag(c, x, y, s, rot=0.0, a=1.0):
    """A tote bag; (x, y) is the middle of its bottom edge."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawArc(R(-95, -330, 190, 260), 180, 180, False, P("#7C2D12", a, stroke=16))
    body = skia.Path()
    body.moveTo(-170, -230)
    body.lineTo(170, -230)
    body.lineTo(200, 0)
    body.lineTo(-200, 0)
    body.close()
    c.drawPath(body, lin_paint(-200, -230, 200, 0, ["#F59E0B", "#D97706", "#92400E"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-120, -150, 240, 110, 18), P("#92400E", 0.7 * a))
    c.drawLine(-120, -150, 120, -150, P("#FCD34D", 0.8 * a, stroke=5))
    c.restore()


def thief(c, x, y, s, a=1.0):
    """A masked thief in a beanie, head and shoulders; y is the neckline."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-160, -10, 320, 240), lin_paint(0, 0, 0, 220, ["#374151", "#111827"], a=a))
    c.drawRect(R(-28, -50, 56, 60), P("#C9946B", a))
    c.drawCircle(0, -120, 92, rad_paint(-28, -150, 160, ["#EBB98F", "#C9946B"], [0.3, 1.0], a))
    c.drawArc(R(-96, -216, 192, 192), 180, 180, True, P("#1F2937", a))
    c.drawRRect(rr(-98, -140, 196, 34, 14), P("#0F172A", a))
    c.drawRRect(rr(-92, -112, 184, 50, 24), P("#05070D", a))
    for sg in (-1, 1):
        c.drawOval(R(sg * 38 - 17, -100, 34, 22), P("#F8FAFC", a))
        c.drawCircle(sg * 38 + 3, -89, 6, P("#0B1220", a))
    c.drawArc(R(-30, -62, 60, 34), 20, 140, False, P("#7F1D1D", a, stroke=6))
    c.restore()


def recorder(c, x, y, w, t, rec=0.0, code=None, a=1.0):
    """A hand-held recorder with an antenna and a red light."""
    if a <= 0:
        return
    h = w * 0.62
    c.drawLine(x + w * 0.32, y - h / 2, x + w * 0.42, y - h / 2 - w * 0.34, P("#94A3B8", a, stroke=6))
    c.drawCircle(x + w * 0.42, y - h / 2 - w * 0.34, 9, P("#EF4444", (0.4 + 0.6 * rec) * a))
    c.drawRRect(rr(x - w / 2 + 3, y - h / 2 + 10, w, h, 20), P("#000000", 0.4 * a, blur=10))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 20), lin_paint(0, y - h / 2, 0, y + h / 2, ["#475569", "#1E293B"], a=a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 20), P("#FFFFFF", 0.25 * a, stroke=2))
    c.drawRRect(rr(x - w * 0.4, y - h * 0.34, w * 0.8, h * 0.48, 10), P("#07101F", a))
    if code:
        text(c, code, x, y - h * 0.34 + h * 0.34, h * 0.3, CODEC, "Poppins-Black", a=a)
    on = rec > 0 and int(t * 3) % 2 == 0
    c.drawCircle(x - w * 0.32, y + h * 0.3, 9, P("#EF4444", (1.0 if on else 0.3) * a))
    c.drawRRect(rr(x - w * 0.18, y + h * 0.24, w * 0.5, h * 0.1, 5), P("#94A3B8", 0.6 * a))


# ---------------------------------------------------------------------------------------------- the card and the reader
def card(c, x, y, w, rot=0.0, a=1.0, glow=0.0, coil=0.0, chipg=0.0, flow=0.0, t=0.0):
    """A bank card seen from the front, centred at (x, y), width w. coil 0..1 shows the wire loop inside it, flow 0..1 runs
    electricity round the loop, chipg 0..1 lights the chip."""
    if a <= 0 or w <= 0:
        return
    h = w * 0.63
    r = w * 0.06
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if glow > 0:
        add_glow(c, 0, 0, w * 0.8, "#60A5FA", 0.5 * glow * a)
    c.drawRRect(rr(-w / 2 + 4, -h / 2 + 16, w, h, r), P("#000000", 0.4 * a, blur=w * 0.05))
    c.drawRRect(rr(-w / 2, -h / 2, w, h, r), lin_paint(-w / 2, -h / 2, w / 2, h / 2, [CARD[0], CARD[1], CARD[2]], [0.0, 0.55, 1.0], a))
    c.drawRRect(rr(-w / 2, -h / 2, w, h * 0.45, r), P("#FFFFFF", 0.10 * a))
    cx_, cy_ = -w * 0.27, -h * 0.02
    cw, ch = w * 0.17, w * 0.13
    if coil > 0:
        for ins in (0.05, 0.08, 0.11):
            lw, lh = w - 2 * ins * w, h - 2 * ins * w
            c.drawRect(R(-lw / 2, -lh / 2, lw, lh), P(ELEC, 0.35 * coil * a, stroke=max(8.0, w * 0.02), blur=6))
            c.drawRect(R(-lw / 2, -lh / 2, lw, lh), P(ELEC, 0.95 * coil * a, stroke=max(3.0, w * 0.008)))
        c.drawLine(-w / 2 + 0.11 * w, cy_, cx_ - cw / 2, cy_, P(ELEC, 0.95 * coil * a, stroke=max(3.0, w * 0.008)))
        if flow > 0:
            lw, lh = w - 0.16 * w, h - 0.16 * w
            for k in range(5):
                px, py = loop_pt(lw, lh, t * 0.5 + k / 5.0)
                add_glow(c, px, py, w * 0.05, ELEC, 0.9 * flow * coil * a)
                c.drawCircle(px, py, max(4.0, w * 0.011), P("#FFFFFF", flow * coil * a))
    if chipg > 0:
        add_glow(c, cx_, cy_, w * 0.28, ELEC, 0.7 * chipg * a)
    c.drawRRect(rr(cx_ - cw / 2, cy_ - ch / 2, cw, ch, 8), lin_paint(cx_ - cw / 2, cy_ - ch / 2, cx_ + cw / 2, cy_ + ch / 2,
                                                                      [GOLDC[0], GOLDC[1], GOLDC[2]], a=a))
    for dy in (-ch * 0.17, ch * 0.17):
        c.drawLine(cx_ - cw / 2, cy_ + dy, cx_ + cw / 2, cy_ + dy, P("#7A4F10", 0.8 * a, stroke=2))
    c.drawLine(cx_ - cw * 0.12, cy_ - ch / 2, cx_ - cw * 0.12, cy_ + ch / 2, P("#7A4F10", 0.8 * a, stroke=2))
    waves(c, w * 0.2, 0.0, w * 0.09, a=0.9 * a)
    for k in range(4):
        c.drawRRect(rr(-w * 0.43 + k * w * 0.115, h * 0.24, w * 0.09, w * 0.022, 6), P("#FFFFFF", 0.65 * a))
    text(c, "BANK", w * 0.34, h * 0.27, w * 0.06, "#FFFFFF", "Poppins-Black", align="right", a=0.8 * a)
    c.drawRRect(rr(-w / 2, -h / 2, w, h, r), P("#FFFFFF", 0.35 * a, stroke=max(2.0, w * 0.006)))
    c.restore()


def reader(c, x, y, w, a=1.0, state="idle", pad=0.0, code=None):
    """A card reader seen from the front, centred at (x, y), width w. pad 0..1 lights the contactless pad on top.
    state: idle (an amount), ok (green tick), no (red cross), code (shows `code`)."""
    if a <= 0 or w <= 0:
        return
    h = w * 1.1
    x0, y0 = x - w / 2, y - h / 2
    c.drawRRect(rr(x0 + 4, y0 + 14, w, h, w * 0.1), P("#000000", 0.4 * a, blur=w * 0.06))
    c.drawRRect(rr(x0, y0, w, h, w * 0.1), lin_paint(x0, y0, x0 + w, y0 + h, [SLATE[0], SLATE[1], SLATE[2]], a=a))
    c.drawRRect(rr(x0, y0, w, h, w * 0.1), P("#FFFFFF", 0.22 * a, stroke=max(2.0, w * 0.008)))
    px_, py_, pw_, ph_ = x0 + w * 0.16, y0 + h * 0.05, w * 0.68, h * 0.14
    if pad > 0:
        add_glow(c, x, py_ + ph_ / 2, w * 0.7, FIELDC, 0.55 * pad * a)
    c.drawRRect(rr(px_, py_, pw_, ph_, ph_ * 0.35), P("#0B1220", a))
    c.drawRRect(rr(px_, py_, pw_, ph_, ph_ * 0.35), P(FIELDC, (0.35 + 0.55 * pad) * a, stroke=max(2.0, w * 0.012)))
    waves(c, x - w * 0.05, py_ + ph_ / 2, ph_ * 0.5, a=(0.5 + 0.5 * pad) * a, col=FIELDC)
    sx_, sy_, sw_, sh_ = x0 + w * 0.12, y0 + h * 0.24, w * 0.76, h * 0.26
    c.drawRRect(rr(sx_, sy_, sw_, sh_, 12), P("#07101F", a))
    scx, scy = x, sy_ + sh_ / 2
    if state == "ok":
        c.drawLine(scx - sh_ * 0.22, scy, scx - sh_ * 0.06, scy + sh_ * 0.18, P(GOOD, a, stroke=sh_ * 0.12))
        c.drawLine(scx - sh_ * 0.06, scy + sh_ * 0.18, scx + sh_ * 0.26, scy - sh_ * 0.2, P(GOOD, a, stroke=sh_ * 0.12))
    elif state == "no":
        d_ = sh_ * 0.24
        c.drawLine(scx - d_, scy - d_, scx + d_, scy + d_, P(WARN, a, stroke=sh_ * 0.12))
        c.drawLine(scx - d_, scy + d_, scx + d_, scy - d_, P(WARN, a, stroke=sh_ * 0.12))
    elif state == "code" and code:
        text(c, code, scx, scy + sh_ * 0.2, sh_ * 0.55, CODEC, "Poppins-Black", a=a)
    else:
        text(c, "4.20", scx, scy + sh_ * 0.2, sh_ * 0.5, FIELDC, "Poppins-Black", a=0.9 * a)
    for i in range(3):
        for j in range(3):
            c.drawRRect(rr(x0 + w * (0.17 + 0.255 * j), y0 + h * (0.56 + 0.1 * i), w * 0.2, h * 0.07, 8), P("#94A3B8", 0.55 * a))


def pay_screen(c_, sx, sy, sw, sh):
    """What a phone shows when it is ready to pay: the contactless symbol."""
    c_.drawRect(R(sx, sy, sw, sh), lin_paint(0, sy, 0, sy + sh, ["#1E3A8A", "#0F172A"]))
    waves(c_, sx + sw * 0.36, sy + sh * 0.42, sw * 0.4, 1.0, "#FFFFFF", lit=4)


class TapPay(EpisodeV2):
    BUILD_NO = 129
    LOOK = 3
    FIRST_SET = "desk"
    CLEAR = "#060A18"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "TAP-TO-PAY CARD", "ar_sa": "بطاقة الدفع بالتقريب"}
    EMPH = {"en": ["BATTERY", "COMPUTER", "PLUG", "POWER", "INVISIBLE", "MAGNETIC", "ELECTRICITY", "ACROSS", "CENTIMETERS",
                   "THUMBS", "THIEF", "RECORDS", "SECRET", "USELESS", "PHONES", "STANDIN", "NEVER", "REAL", "FOLLOW", "HALO",
                   "HALF", "1997", "CONGRATS", "YOURSELF", "LONGER"],
            "ar_sa": ["بطارية", "كمبيوتر", "سلك", "الطاقة", "ينشاف", "مغناطيسي", "كهربا", "بعيد", "يقدر", "سنتيمتر", "سارق",
                      "سجل", "سري", "تنفع", "الجوال", "بديل", "رقمك", "تابعنا", "حلقة", "نص", "ثلاثين", "مبروك", "بنفسك",
                      "دقيقة"]}
    KEYS = {"ar_sa": {
        ("hook", "CARD"): "بطاقتك", ("hook", "BATTERY"): "بطارية", ("hook", "COMPUTER"): "كمبيوتر",
        ("break1", "PLUG"): "سلك", ("break1", "WHERE"): "وين", ("break1", "POWER"): "الطاقة",
        ("fix1", "READER"): "جهاز", ("fix1", "FIELD"): "مجال", ("fix1", "LOOP"): "ولفة", ("fix1", "ELECTRICITY"): "كهربا",
        ("break2", "SOMEONE"): "أحد", ("break2", "READ"): "يقرأ", ("break2", "ACROSS"): "بعيد",
        ("fix2", "CANT"): "يقدر", ("fix2", "FIELD"): "المجال", ("fix2", "REACHES"): "يوصل", ("fix2", "CENTIMETERS"): "سنتيمتر",
        ("fix2", "THUMBS"): "بس",
        ("break3", "THIEF"): "سارق", ("break3", "RECORDS"): "سجل", ("break3", "SIGNAL"): "الإشارة", ("break3", "TAP"): "تقرب",
        ("fix3", "CHIP"): "الشريحة", ("fix3", "CODE"): "رمز", ("fix3", "EVERY"): "لكل", ("fix3", "PURCHASE"): "عملية",
        ("fix3", "COPY"): "النسخة", ("fix3", "USELESS"): "تنفع",
        ("break4", "PHONES"): "الجوال", ("break4", "CARD"): "بطاقة",
        ("fix4", "STANDIN"): "بديل", ("fix4", "SHOP"): "المحل", ("fix4", "SEES"): "يشوف", ("fix4", "REAL"): "رقمك",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "HALO"): "حلقة",
        ("reveal", "READER"): "جهاز", ("reveal", "LENDS"): "يعطي", ("reveal", "POWER"): "لحظة", ("reveal", "CHIP"): "الشريحة",
        ("reveal", "ANSWERS"): "ترد", ("reveal", "CODE"): "برمزها",
        ("stat", "HALF"): "نص", ("stat", "TRAINS"): "قطارات", ("stat", "1997"): "ثلاثين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PAYING"): "الدفع", ("tag", "HALF"): "نص", ("tag", "FINDING"): "تدوير", ("tag", "BAG"): "الشنطة",
        ("tag", "LONGER"): "دقيقة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the F1 halo"),
                   "stat": [],
                   "stat2": [("<0.5 s", "TIME FOR ONE TAP"), ("1997", "HONG KONG TRAINS TOOK TAP CARDS")],
                   "L": {"bank": "YOUR BANK CARD", "nobat": "NO BATTERY", "comp": "STILL A TINY COMPUTER",
                         "noplug": "NO PLUG EITHER", "power": "SO WHERE IS THE POWER FROM?",
                         "field": "AN INVISIBLE MAGNETIC FIELD", "loop": "A WIRE LOOP IN THE CARD", "elec": "= ELECTRICITY",
                         "room": "READ IT FROM ACROSS THE ROOM?",
                         "reach": "THE FIELD REACHES A FEW CM", "thumbs": "ABOUT TWO THUMBS WIDE",
                         "thief": "A THIEF RECORDS THE SIGNAL",
                         "newcode": "A NEW SECRET CODE EVERY TIME", "useless": "A COPY IS USELESS",
                         "phone": "PHONES TAP TOO", "nocard": "BUT NO CARD INSIDE", "standin": "A STAND-IN NUMBER",
                         "hidden": "YOUR REAL ONE STAYS HIDDEN",
                         "lends": "THE READER LENDS POWER", "answers": "THE CHIP ANSWERS WITH ITS CODE",
                         "name": "TAP-TO-PAY CARD",
                         "paying": "PAYING: HALF A SECOND", "finding": "FINDING THE CARD: MUCH LONGER"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: حلقة الفورمولا"),
                      "stat": [],
                      "stat2": [("0.5", "ثانية: وقت التقريب"), ("30", "سنة: قطارات هونغ كونغ")],
                      "L": {"bank": "بطاقتك البنكية", "nobat": "ما فيها بطارية", "comp": "ومع كذا كمبيوتر صغير",
                            "noplug": "وما فيها سلك", "power": "من وين تجيها الطاقة؟",
                            "field": "مجال مغناطيسي ما ينشاف", "loop": "لفة سلك داخل البطاقة", "elec": "= كهربا",
                            "room": "يقرأها أحد من بعيد؟",
                            "reach": "المجال يوصل كم سنتيمتر بس", "thumbs": "بعرض إبهامين تقريباً",
                            "thief": "سارق يسجّل الإشارة",
                            "newcode": "رمز سري جديد كل مرة", "useless": "النسخة ما تنفع",
                            "phone": "الجوال يدفع كمان", "nocard": "بس ما فيه بطاقة", "standin": "رقم بديل",
                            "hidden": "رقمك الحقيقي يبقى مخفي",
                            "lends": "الجهاز يعطي البطاقة طاقة", "answers": "الشريحة تردّ برمزها",
                            "name": "بطاقة الدفع بالتقريب",
                            "paying": "الدفع: نص ثانية", "finding": "تدوير البطاقة: دقيقة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "card": ("hook", "CARD", 0.15), "battery": ("hook", "BATTERY", 0.5), "computer": ("hook", "COMPUTER", 0.85),
            "plug": ("break1", "PLUG", 0.3), "where": ("break1", "WHERE", 0.55), "power": ("break1", "POWER", 0.85),
            "reader": ("fix1", "READER", 0.1), "field": ("fix1", "FIELD", 0.4), "loop": ("fix1", "LOOP", 0.62),
            "elec": ("fix1", "ELECTRICITY", 0.9),
            "someone": ("break2", "SOMEONE", 0.25), "read2": ("break2", "READ", 0.5), "across": ("break2", "ACROSS", 0.78),
            "cant": ("fix2", "CANT", 0.1), "field2": ("fix2", "FIELD", 0.3), "reaches": ("fix2", "REACHES", 0.45),
            "cm": ("fix2", "CENTIMETERS", 0.65), "thumbs": ("fix2", "THUMBS", 0.9),
            "thief": ("break3", "THIEF", 0.35), "records": ("break3", "RECORDS", 0.55), "signal": ("break3", "SIGNAL", 0.75),
            "tap3": ("break3", "TAP", 0.92),
            "chip": ("fix3", "CHIP", 0.08), "code": ("fix3", "CODE", 0.4), "every": ("fix3", "EVERY", 0.55),
            "purchase": ("fix3", "PURCHASE", 0.7), "copy": ("fix3", "COPY", 0.82), "useless": ("fix3", "USELESS", 0.95),
            "phones": ("break4", "PHONES", 0.1), "card4": ("break4", "CARD", 0.75),
            "standin": ("fix4", "STANDIN", 0.2), "shop": ("fix4", "SHOP", 0.55), "sees": ("fix4", "SEES", 0.75),
            "real": ("fix4", "REAL", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "halo": ("cta", "HALO", 0.8),
            "reader5": ("reveal", "READER", 0.08), "lends": ("reveal", "LENDS", 0.2), "power5": ("reveal", "POWER", 0.4),
            "chip5": ("reveal", "CHIP", 0.62), "answers": ("reveal", "ANSWERS", 0.75), "code5": ("reveal", "CODE", 0.92),
            "s1": ("stat", "HALF", 0.3), "trains": ("stat", "TRAINS", 0.65), "s2": ("stat", "1997", 0.92),
            "cong2": ("closer", "CONGRATS", 0.16),
            "paying": ("tag", "PAYING", 0.05), "half6": ("tag", "HALF", 0.2), "finding": ("tag", "FINDING", 0.45),
            "bag": ("tag", "BAG", 0.7), "longer": ("tag", "LONGER", 0.92)})
        T["computer"] = max(T["computer"], T["battery"] + 0.8)
        T["where"] = max(T["where"], T["plug"] + 0.4)
        T["power"] = max(T["power"], T["where"] + 0.4)
        T["field"] = max(T["field"], T["reader"] + 0.4)
        T["loop"] = max(T["loop"], T["field"] + 0.5)
        T["elec"] = max(T["elec"], T["loop"] + 0.6)
        T["read2"] = max(T["read2"], T["someone"] + 0.4)
        T["across"] = max(T["across"], T["read2"] + 0.4)
        T["field2"] = max(T["field2"], T["cant"] + 0.3)
        T["reaches"] = max(T["reaches"], T["field2"] + 0.3)
        T["cm"] = max(T["cm"], T["reaches"] + 0.4)
        T["thumbs"] = max(T["thumbs"], T["cm"] + 0.4)
        T["records"] = max(T["records"], T["thief"] + 0.4)
        T["signal"] = max(T["signal"], T["records"] + 0.4)
        T["every"] = max(T["every"], T["code"] + 0.5)
        T["purchase"] = max(T["purchase"], T["every"] + 0.5)
        T["copy"] = max(T["copy"], T["purchase"] + 0.5)
        T["useless"] = max(T["useless"], T["copy"] + 0.7)
        T["card4"] = max(T["card4"], T["phones"] + 0.8)
        T["shop"] = max(T["shop"], T["standin"] + 0.5)
        T["sees"] = max(T["sees"], T["shop"] + 0.4)
        T["real"] = max(T["real"], T["sees"] + 0.5)
        T["power5"] = max(T["power5"], T["lends"] + 0.4)
        T["answers"] = max(T["answers"], T["chip5"] + 0.4)
        T["code5"] = max(T["code5"], T["answers"] + 0.5)
        T["trains"] = max(T["trains"], T["s1"] + 0.6)
        T["s2"] = max(T["s2"], T["trains"] + 0.5)
        T["half6"] = max(T["half6"], T["paying"] + 0.3)
        T["finding"] = max(T["finding"], T["half6"] + 0.8)
        T["bag"] = max(T["bag"], T["finding"] + 0.4)
        T["longer"] = max(T["longer"], T["bag"] + 0.5)
        self.cut(s("fix1") - 0.12, "field", -1)
        self.cut(s("break3") - 0.12, "codes", 1)
        self.cut(s("break4") - 0.12, "phone", -1)
        self.cut(s("cta") - 0.12, "desk", 1)
        self.cut(s("reveal") - 0.12, "field", -1)
        self.cut(s("stat") - 0.12, "watch", 1)
        self.cut(s("closer") - 0.12, "desk", -1)
        self.cut(s("tag") - 0.2, "watch", 1)
        self.spans = [(T["power"], T["elec"]), (T["across"], T["thumbs"]), (T["signal"], T["useless"]), (T["card4"], T["real"])]
        self.shakes = [(T["battery"] + 0.2, 0.3, 5), (T["power"], 0.3, 5), (T["elec"], 0.3, 5), (T["across"], 0.3, 5),
                       (T["thumbs"], 0.25, 4), (T["signal"], 0.3, 5), (T["useless"], 0.3, 5), (T["card4"], 0.3, 5),
                       (T["real"], 0.25, 4), (T["code5"], 0.3, 5), (s("closer") + 0.2, 0.3, 5), (T["longer"], 0.3, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#0B1430", "#060A18"])

    # ------------------------------------------------------------------ shared pieces
    def floor(self, c, top="#14295C"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [top, "#02040A"]))

    def backdrop(self, c, t, cols, glow=("#4C6FFF", 0.3), gxy=(540, 650)):
        vrect(c, 0, 0, W, 1260, cols, [0.0, 0.6, 1.0])
        add_glow(c, gxy[0], gxy[1], 620, glow[0], glow[1])
        for i in range(13):
            for j in range(15):
                x = (i * 96 + t * 6) % (W + 96) - 48
                y = 60 + j * 84
                c.drawCircle(x, y, 2.5, P("#FFFFFF", 0.07))

    # ------------------------------------------------------------------ set: desk (hook, break1, cta, closer)
    def draw_desk(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.4, 0.3
        self.backdrop(c, t, ["#140F3A", "#2B1B66", "#4B2A86"])
        z = lerp(0.82, 1.0, e_back(prog(t, s("hook"), s("hook") + 0.8))) if ph == "hook" else 1.0
        cw = 700 if ph == "closer" else 600 * z
        cy = 790 if ph == "closer" else 680
        bob = 12 * math.sin(t * 1.6)
        rot = 3.0 * math.sin(t * 0.9)
        chipg = bump(t, T["computer"] - 0.2, T["computer"] + 1.6) if ph == "hook" else (1.0 if ph in ("cta", "closer") else 0.0)
        if ph in ("hook", "break1"):
            kd = e_out(prog(t, T["computer"] - 0.2, T["computer"] + 0.4)) * (1 - prog(t, s("break1") - 0.1, s("break1") + 0.3))
            if kd > 0:
                chx, chy = 540 - 0.27 * cw, cy + bob - 0.02 * 0.63 * cw
                dashed(c, chx + 30, chy + 40, 790, 960, "#FFFFFF", 3, 14, 12, -t * 40, 0.55 * kd)
                die(c, 830, 1040, 125 * (0.6 + 0.4 * kd), t, a=kd)
            kb = e_out(prog(t, T["battery"] - 0.2, T["battery"] + 0.3))
            if kb > 0:
                c.save()
                c.translate(260, 1040)
                c.scale(0.6 + 0.4 * kb, 0.6 + 0.4 * kb)
                battery(c, 0, 0, 230, a=kb)
                cross(c, 0, 0, 120, prog(t, T["battery"] + 0.15, T["battery"] + 0.6), kb)
                c.restore()
            kp = e_out(prog(t, T["plug"] - 0.2, T["plug"] + 0.3)) if ph == "break1" else 0.0
            if kp > 0:
                c.save()
                c.translate(830, 1040)
                c.scale(0.6 + 0.4 * kp, 0.6 + 0.4 * kp)
                plug(c, 0, 0, 210, a=kp)
                cross(c, 0, 0, 125, prog(t, T["plug"] + 0.15, T["plug"] + 0.6), kp)
                c.restore()
        card(c, 540, cy + bob, cw, rot=rot, glow=0.7 if ph == "closer" else 0.3, chipg=0.9 * chipg, t=t)
        if ph == "break1":
            qk = prog(t, T["where"] - 0.2, T["where"] + 0.3)
            if qk > 0:
                for i, (qx, qy) in enumerate(((-380, -170), (390, -120), (-370, 220), (380, 260))):
                    text(c, "?", 540 + qx, cy + qy - 12 * math.sin(t * 3 + i), 120 + 20 * (i % 2), ELEC, "Poppins-Black",
                         a=qk * (0.7 + 0.3 * math.sin(t * 4 + i)))
        self.floor(c, "#4B2A86")

    def ui_desk(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 340, "bank", T["card"] - 0.1, T["battery"] - 0.1, accent=FIELDC, size=44)
            self.chip(540, 340, "nobat", T["battery"] - 0.1, T["computer"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "comp", T["computer"] - 0.1, s("break1") - 0.12, accent=GOOD, size=44)
            self.badge("alert", T["battery"] + 0.2, T["computer"] - 0.1, x=930, y=620)
            self.badge("check", T["computer"] + 0.3, s("break1") - 0.15, x=930, y=620)
        elif ph == "break1":
            self.chip(540, 340, "noplug", T["plug"] - 0.1, T["where"] - 0.1, accent=WARN, size=44)
            self.chip(540, 340, "power", T["where"] - 0.1, s("fix1") - 0.12, accent=ELEC, size=44)
            self.badge("alert", T["where"], s("fix1") - 0.2, x=930, y=620)
        elif ph == "closer":
            self.chip(540, 440, "name", s("closer") + 0.2, self.duration + 1, accent=ELEC, size=56)

    # ------------------------------------------------------------------ set: field (fix1, break2, fix2, reveal)
    def draw_field(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.backdrop(c, t, ["#06122B", "#0B2350", "#123F78"], glow=("#2F6BFF", 0.28), gxy=(540, 800))
        far = e_io(prog(t, s("break2"), s("break2") + 0.8)) * (1.0 - e_io(prog(t, s("fix2"), s("fix2") + 0.7)))
        rw = lerp(380, 250, far)
        rx, ry = lerp(540, 240, far), lerp(1020, 1010, far)
        rh = rw * 1.1
        padx, pady = rx, ry - rh / 2 + rh * 0.12
        cw = lerp(560, 320, far)
        cx_, cy_ = lerp(540, 800, far), lerp(640, 600, far) + 10 * math.sin(t * 1.5)
        crot = lerp(-3.0, 9.0, far) + 2 * math.sin(t * 0.8)
        near = 1.0 - far
        if ph == "fix1":
            fa = e_out(prog(t, T["reader"], T["reader"] + 0.5))
            coil = e_out(prog(t, T["loop"] - 0.1, T["loop"] + 0.5))
            flow = prog(t, T["elec"] - 0.1, T["elec"] + 0.4)
            chipg = flow
            rmax = 520
            state, code = "idle", None
        elif ph == "break2":
            fa = 1.0
            coil, flow, chipg = near, near, near * 0.5
            rmax = lerp(520, 210, far)
            state, code = "idle", None
        elif ph == "fix2":
            fa = 1.0
            coil, flow, chipg = near, near, near * 0.6
            rmax = lerp(210, 260, near)
            state, code = "idle", None
        else:
            fa = 1.0
            coil = 1.0
            flow = prog(t, T["lends"], T["lends"] + 0.4)
            chipg = prog(t, T["chip5"] - 0.1, T["chip5"] + 0.4)
            rmax = 330
            state = "ok" if t >= T["code5"] + 0.3 else ("code" if t >= T["answers"] + 0.9 else "idle")
            code = "7F3A"
        # the field: domes rising from the reader's pad
        for k in range(4):
            u = (t * 0.55 + k / 4.0) % 1.0
            r = lerp(rw * 0.28, rmax, u)
            al = (1 - u) ** 1.3 * fa * (0.35 + 0.65 * smooth(u * 6))
            pp = P(FIELDC, 0.9 * al, stroke=6)
            pp.setPathEffect(skia.DashPathEffect.Make([22, 16], -t * 40))
            c.drawArc(R(padx - r, pady - r, 2 * r, 2 * r), 180, 180, False, pp)
        reader(c, rx, ry, rw, state=state, pad=fa * (0.6 + 0.4 * math.sin(t * 4)), code=code)
        # a far-away reader tries and fails
        if far > 0.02:
            x0_, y0_ = rx + rw * 0.36, pady - 30
            x1_, y1_ = cx_ - cw * 0.55, cy_ + 70
            dashed(c, x0_, y0_, x1_, y1_, "#FFFFFF", 4, 16, 14, -t * 50, 0.6 * far)
            cross(c, (x0_ + x1_) / 2, (y0_ + y1_) / 2, 62, prog(t, T["across"] - 0.1, T["across"] + 0.5), far)
        card(c, cx_, cy_, cw, rot=crot, glow=0.25 * near, coil=coil, chipg=chipg, flow=flow, t=t)
        if ph == "fix2" and near > 0.5:                                       # the field in front of the card: its reach is visible
            for k in range(4):
                u = (t * 0.55 + k / 4.0) % 1.0
                r = lerp(rw * 0.28, rmax, u)
                pp = P("#E0F2FE", 0.85 * (1 - u) ** 1.2 * near, stroke=7)
                pp.setPathEffect(skia.DashPathEffect.Make([22, 16], -t * 40))
                c.drawArc(R(padx - r, pady - r, 2 * r, 2 * r), 180, 180, False, pp)
        if ph == "fix1":
            bk = e_out(prog(t, T["elec"] - 0.1, T["elec"] + 0.4))
            bolt(c, 170, 640 + 8 * math.sin(t * 5), 70 * bk, a=bk)
        if ph == "fix2":                                                      # the field is two thumbs tall
            kk = e_out(prog(t, T["reaches"] - 0.1, T["reaches"] + 0.5))
            if kk > 0:
                bx = 205
                top = pady - 260 * kk
                c.drawLine(bx, pady, bx, top, P(ELEC, kk, stroke=6))
                c.drawLine(bx - 24, pady, bx + 24, pady, P(ELEC, kk, stroke=6))
                c.drawLine(bx - 24, top, bx + 24, top, P(ELEC, kk, stroke=6))
                dashed(c, bx + 24, top, padx, top, ELEC, 3, 12, 10, -t * 30, 0.6 * kk)
            for j, tt_ in enumerate((T["thumbs"] - 0.3, T["thumbs"])):
                tk = e_back(prog(t, tt_, tt_ + 0.4))
                if tk > 0:
                    c.save()
                    c.translate(130, pady - 65 - 130 * j)
                    c.scale(tk, tk)
                    thumb(c, -55, -65, 110, 130, a=min(1.0, tk))
                    c.restore()
        if ph == "reveal":
            for k in range(3):                                                # power goes up into the card
                u = (t * 0.9 + k / 3.0) % 1.0
                al = math.sin(math.pi * u) * prog(t, T["lends"] - 0.1, T["lends"] + 0.3) * (1 - prog(t, T["chip5"], T["chip5"] + 0.3))
                bolt(c, rx + (k - 1) * 120, lerp(pady - 20, cy_ + 120, u), 26, a=al)
            u = e_io(prog(t, T["answers"], T["answers"] + 0.9))
            if 0 < u < 1:                                                     # the chip's code comes back down
                chx, chy = cx_ - 0.27 * cw, cy_
                ticket(c, lerp(chx, rx, u), lerp(chy, ry - rh / 2 + rh * 0.37, u), 150, "7F3A", a=1.0)
        self.floor(c, "#123F78")

    def ui_field(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 340, "field", T["reader"] - 0.1, T["loop"] - 0.1, accent=FIELDC, size=44)
            self.chip(540, 340, "loop", T["loop"] - 0.1, T["elec"] - 0.1, accent=ELEC, size=44)
            self.chip(540, 340, "elec", T["elec"] - 0.1, s("break2") - 0.12, accent=GOOD, size=48)
            self.badge("check", T["elec"] + 0.3, s("break2") - 0.15, x=930, y=620)
        elif ph == "break2":
            self.chip(540, 340, "room", T["someone"] - 0.1, s("fix2") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["across"], s("fix2") - 0.2, x=930, y=900)
        elif ph == "fix2":
            self.chip(540, 340, "reach", T["cant"] - 0.1, T["thumbs"] - 0.3, accent=FIELDC, size=44)
            self.chip(540, 340, "thumbs", T["thumbs"] - 0.3, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["thumbs"] + 0.3, s("cta") - 0.15, x=930, y=620)
        elif ph == "reveal":
            self.chip(540, 340, "lends", T["reader5"] - 0.1, T["chip5"] - 0.1, accent=FIELDC, size=44)
            self.chip(540, 340, "answers", T["chip5"] - 0.1, s("stat") - 0.12, accent=CODEC, size=44)
            self.badge("check", T["code5"] + 0.3, s("stat") - 0.15, x=930, y=620)

    # ------------------------------------------------------------------ set: codes (break3, fix3)
    def draw_codes(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 640), 0.35, 0.25
        self.backdrop(c, t, ["#1A0F33", "#2E1A5E", "#4A2587"], glow=("#8B5CF6", 0.28), gxy=(540, 700))
        rx, ry, rw = 800, 620, 300
        cx_, cy_, cw = 330, 610, 400
        bob = 8 * math.sin(t * 1.5)
        state = "no" if (ph == "fix3" and t >= T["useless"]) else "idle"
        pulse = 0.6 + 0.4 * math.sin(t * 5)
        reader(c, rx, ry, rw, state=state, pad=pulse)
        card(c, cx_, cy_ + bob, cw, rot=-6, glow=0.2, coil=0.0, chipg=0.5 + 0.5 * pulse, t=t)
        gap_x = (cx_ + cw / 2 + rx - rw / 2) / 2
        waves(c, gap_x - 22, 600, 62, a=0.9, col=FIELDC, lit=1 + 3 * pulse)
        if ph == "break3":
            ta = 1 - prog(t, s("fix3") - 0.15, s("fix3") + 0.25)
            kt = e_back(prog(t, T["thief"] - 0.2, T["thief"] + 0.4))
            if kt > 0 and ta > 0:
                c.save()
                c.translate(250, 1100)
                c.scale(kt, kt)
                thief(c, 0, 0, 1.0, a=ta)
                c.restore()
                recorder(c, 640, 1075, 250, t, rec=prog(t, T["records"] - 0.1, T["records"] + 0.2), a=ta * kt,
                         code="7F3A" if t >= T["signal"] + 0.9 else None)
            u = e_io(prog(t, T["records"], T["records"] + 0.9))
            if 0 < u < 1:                                                      # the signal is caught
                ticket(c, lerp(gap_x, 640, u), lerp(690, 1030, u), 150, "7F3A", a=1.0)
        else:
            for k, (code, tt_) in enumerate((("7F3A", T["code"]), ("B91C", T["every"]), ("20E5", T["purchase"]))):
                u = e_io(prog(t, tt_, tt_ + 0.6))
                if u > 0:
                    tx_ = (190, 540, 890)[k]
                    ticket(c, lerp(cx_, tx_, u), lerp(cy_, 990, u), lerp(120, 270, u), code, a=min(1.0, u * 3))
            uc = e_io(prog(t, T["copy"], T["copy"] + 0.8))
            if uc > 0:
                back = prog(t, T["useless"], T["useless"] + 0.5)
                xx = lerp(160, 760, uc) - 70 * back
                yy = lerp(1150, 820, uc) + 180 * back * back
                ticket(c, xx, yy, 190, "7F3A", a=(1 - back) * min(1.0, uc * 3), grey=True)
        self.floor(c, "#4A2587")

    def ui_codes(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 340, "thief", T["thief"] - 0.1, s("fix3") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["signal"], s("fix3") - 0.2, x=930, y=960)
        elif ph == "fix3":
            self.chip(540, 340, "newcode", T["chip"] - 0.1, T["copy"] - 0.15, accent=CODEC, size=44)
            self.chip(540, 340, "useless", T["copy"] - 0.15, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["useless"] + 0.2, s("break4") - 0.15, x=950, y=830)

    # ------------------------------------------------------------------ set: phone (break4, fix4)
    def draw_phone(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 700), 0.35, 0.25
        self.backdrop(c, t, ["#0A1636", "#122A5C", "#1B3F7E"], glow=("#38BDF8", 0.25), gxy=(540, 780))
        px, py, phh = 320, 760, 640
        rx, ry, rw = 800, 800, 320
        pulse = 0.6 + 0.4 * math.sin(t * 5)
        on = prog(t, T["phones"] - 0.1, T["phones"] + 0.4)
        eyek = e_back(prog(t, T["shop"] - 0.2, T["shop"] + 0.4)) if ph == "fix4" else 0.0
        arrived = ph == "fix4" and t >= T["standin"] + 1.0
        reader(c, rx, ry, rw, state="code" if arrived else "idle", pad=on * pulse, code="9021")
        phone(c, px, py, phh, t, content="dark", inner=pay_screen, glow=0.3 + 0.2 * on)
        waves(c, 486, py, 130, a=0.9 * on, col=FIELDC, lit=1 + 3 * pulse)
        if ph == "break4":
            gk = e_out(prog(t, T["card4"] - 0.2, T["card4"] + 0.4))
            if gk > 0:                                                         # an x-ray of the phone: no card in there
                c.save()
                c.translate(px, py + 20)
                c.scale(0.7 + 0.3 * gk, 0.7 + 0.3 * gk)
                c.drawRRect(rr(-125, -79, 250, 158, 16), P("#0B1630", 0.8 * gk))
                c.drawRRect(rr(-125, -79, 250, 158, 16), P("#FFFFFF", 0.7 * gk, stroke=4))
                waves(c, -40, 0, 70, a=0.5 * gk, col="#FFFFFF")
                cross(c, 0, 0, 105, prog(t, T["card4"] + 0.1, T["card4"] + 0.6), gk)
                c.restore()
        else:
            gk = e_out(prog(t, T["real"] - 0.8, T["real"] - 0.3))
            lk = prog(t, T["real"] - 0.2, T["real"] + 0.2)
            c.save()
            c.translate(px, py + 20)
            c.drawRRect(rr(-125, -79, 250, 158, 16), P("#0B1630", 0.8 * gk))
            c.drawRRect(rr(-125, -79, 250, 158, 16), P("#FFFFFF", 0.7 * gk, stroke=4))
            for k in range(4):
                c.drawRRect(rr(-100 + k * 52, 36, 40, 12, 5), P("#FFFFFF", 0.6 * gk))
            padlock(c, 0, -10, 110 * (0.7 + 0.3 * gk), a=gk, shut=lk)
            c.restore()
            u = e_io(prog(t, T["standin"], T["standin"] + 1.0))
            if 0 < u < 1.0:
                ticket(c, lerp(px, rx, u), lerp(py - 20, 770, u) - 60 * math.sin(math.pi * u), 210, "9021", dots=True)
            if eyek > 0:
                c.save()
                c.translate(rx, 530)
                c.scale(eyek, eyek)
                eye(c, 0, 0, 62, a=min(1.0, eyek), look=(-0.4, 0.8))
                c.restore()
                dk = prog(t, T["real"] - 0.1, T["real"] + 0.5)
                if dk > 0:
                    dashed(c, px + 80, py - 120, rx - 90, 520, "#FFFFFF", 3, 12, 10, -t * 40, 0.5 * dk)
                    cross(c, 520, 600, 52, dk, 1.0)
        self.floor(c, "#1B3F7E")

    def ui_phone(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 340, "phone", T["phones"] - 0.1, T["card4"] - 0.1, accent=FIELDC, size=44)
            self.chip(540, 340, "nocard", T["card4"] - 0.1, s("fix4") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["card4"] + 0.2, s("fix4") - 0.2, x=940, y=1060)
        elif ph == "fix4":
            self.chip(540, 340, "standin", T["standin"] - 0.1, T["shop"] - 0.1, accent=CODEC, size=44)
            self.chip(540, 340, "hidden", T["shop"] - 0.1, s("cta") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["real"] + 0.3, s("cta") - 0.15, x=940, y=1060)

    # ------------------------------------------------------------------ set: watch (stat, tag)
    def draw_watch(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.35, 0.25
        self.backdrop(c, t, ["#0B1430", "#14295C", "#1C3B7A"], glow=("#38BDF8", 0.22), gxy=(540, 820))
        if ph == "stat":
            ang = lerp(0.0, 180.0, e_out(prog(t, T["s1"] - 0.5, T["s1"] + 0.2)))
            stopwatch(c, 540, 830, 175, ang, arc=ang)
            tx = lerp(-520.0, 540.0, e_out(prog(t, T["trains"] - 0.4, T["trains"] + 1.1)))
            train(c, tx, 1115, 860)
        else:
            k1 = e_out(prog(t, s("tag") + 0.2, T["half6"] + 0.2))
            hand = 180.0 * k1
            lab, col = "0.5 s", GOOD
            fd = t - T["finding"]
            if fd >= 0:
                secs = min(60, int(fd * 13))
                hand = (fd * 540.0) % 360.0
                lab, col = "%d:%02d" % (secs // 60, secs % 60), WARN
                if t >= T["longer"] + 0.2:
                    lab, hand = "1:00", 0.0
            stopwatch(c, 300, 800, 170, hand, arc=180.0 * k1 if fd < 0 else 0.0)
            text(c, lab, 300, 1090, 84, col, "Poppins-Black")
            wig = 0.0
            if fd >= 0 and t < T["longer"] + 0.2:
                wig = 5 * math.sin(t * 11)
            pk = e_out(prog(t, T["longer"] + 0.5, T["longer"] + 1.2))
            card(c, 790, 1100 - 255 - 30 * pk, 190, rot=-12 + 4 * wig, glow=0.3 * pk, a=pk, t=t)
            bag(c, 790, 1110, 1.1, rot=wig)
            if 0 <= fd < (T["longer"] - T["finding"]) + 0.2:
                for i in range(3):
                    text(c, "?", 640 + i * 150, 700 - 14 * math.sin(t * 4 + i) - (i % 2) * 40, 90, ELEC, "Poppins-Black",
                         a=0.5 + 0.5 * math.sin(t * 5 + i))
        self.floor(c, "#1C3B7A")

    def ui_watch(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "stat":
            xs = (740, 340) if self.rtl else (340, 740)
            for (big, small), x, key, col in zip(self.tx["stat2"], xs, ("s1", "s2"), self.STAT_COLORS):
                v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3), col)
        elif ph == "tag":
            self.chip(540, 340, "paying", T["paying"] - 0.1, T["finding"] - 0.15, accent=GOOD, size=44)
            self.chip(540, 340, "finding", T["finding"] - 0.15, self.duration + 1, accent=WARN, size=44)
            self.badge("check", T["half6"] + 0.3, T["finding"] - 0.2, x=930, y=560)
            self.badge("alert", T["longer"], self.duration + 1, x=930, y=560)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.0, 90.0), -16), (T["battery"], sfx.tick(), -8), (T["computer"], sfx.beep(1800.0, 0.06), -10),
              (T["computer"] + 0.15, sfx.sparkle(0.8, 10, 150), -14)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 151), -6), (T["plug"], sfx.tick(), -8), (T["where"], sfx.womp(), -8)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 152), -6), (T["field"], sfx.whirr(1.0, 200.0, 320.0, 153), -16),
               (T["loop"], sfx.pop(154), -8), (T["elec"], sfx.charge_up(0.8), -10), (T["elec"] + 0.5, sfx.ding(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 155), -6), (T["across"] + 0.3, sfx.buzz(0.3), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 156), -6), (T["reaches"], sfx.pop(157), -8),
               (T["thumbs"], sfx.pop(158), -6), (T["thumbs"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 159), -6), (T["thief"], sfx.pop(160), -6),
               (T["records"], sfx.beep(1400.0, 0.1), -8), (T["signal"], sfx.buzz(0.3), -12)]
        ev += [(T["code"], sfx.pop(161), -8), (T["every"], sfx.pop(162), -8), (T["purchase"], sfx.pop(163), -8),
               (T["copy"], sfx.whoosh(0.4, True, 164), -10), (T["useless"], sfx.buzz(0.35), -8),
               (T["useless"] + 0.3, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 165), -6), (T["phones"], sfx.tap(), -6), (T["card4"], sfx.womp(), -8)]
        ev += [(T["standin"], sfx.pop(166), -6), (T["shop"], sfx.tick(), -8), (T["real"], sfx.lock_click(), -6),
               (T["real"] + 0.25, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["lends"], sfx.charge_up(0.8), -10),
               (T["answers"], sfx.beep(1800.0, 0.06), -8), (T["code5"], sfx.ding(), -8), (T["code5"] + 0.2, sfx.chime(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 97), -6), (T["s1"], sfx.pop(98), -3),
               (T["trains"] - 0.3, sfx.whoosh(0.8, True, 99), -10), (T["s2"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 104), -6), (T["half6"], sfx.tap(), -6),
               (T["half6"] + 0.2, sfx.ding(), -8), (T["finding"], sfx.whirr(1.4, 180.0, 320.0, 105), -14),
               (T["longer"] + 0.2, sfx.womp(), -8), (T["longer"] + 0.6, sfx.pop(106), -6)]
        return ev


NAME = "tappay"
EPISODE = TapPay
