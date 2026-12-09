"""Shared pictures for builds 181-183 (the chess clock, the steady camera, the railway): a chess clock with two faces or two windows, a
sandglass, a balance, an infinity sign, a flat chess board, a finger, a phone from the back, a gyro, an image sensor, a lens piece, a
loudspeaker, a pair of rails seen end-on, a wheel on a rail, a horse wagon, a mine cart, a chariot, a law page, a crate, a globe, a ring
that fills, a checker strip, a toy track piece and a track that runs to the horizon.  Every function draws at (x, y) with a size s and an
alpha a and does nothing when a is nearly zero, like the helpers of b7util."""
from v2_base import *  # noqa: F401,F403
from b4util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401

CYAN8, GOLD8, PINK8 = "#7DD3FC", "#FBBF24", "#F472B6"
ORG8, GL8, RL8 = "#FB923C", "#34D399", "#EF4444"
INK8 = "#0B1220"


def _ok(a, s=1.0):
    return a > 0.01 and s > 0.01


# ---------------------------------------------------------------------------------------------- the chess clock
def lcd(c, x, y, w, h, txt, a=1.0, on=1.0, col="#86EFAC", size=None, red=0.0):
    """One window of a digital clock, (x, y) = its middle; txt in the middle; red 0..1 turns the digits red."""
    if not _ok(a):
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 12), P("#06130C", a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 12), P("#0B1220", 0.9 * a, stroke=4))
    size = size or min(h * 0.6, 100.0 * (w - 30.0) / max(1.0, text_width(txt, 100, "Poppins-Black")))
    ink = mix(mix("#3F6F52", col, on), "#F87171", red)
    text(c, txt, x, y + size * 0.36, size, ink, "Poppins-Black", a=a)


def chess_clock(c, x, y, s=1.0, a=1.0, run=0, t=0.0, digital=None, glow=0.0, red=0.0, pop=None, ph=None, eyes=0.0, look=(0.0, 0.0), lid=0.0):
    """A chess clock seen from the front, (x, y) = the middle of its bottom edge; 440 wide and 200 tall at s = 1 (plus the buttons on top).
    run -1 = the left face runs, +1 = the right face runs, 0 = none; the button of the player who just moved (the other side) is pushed in.
    digital = None (two round faces) or (left text, right text) (two windows); red 0..1 turns the digits red; pop = (side, k, text) shows a
    bubble over a face; ph = None or (left, right) extra degrees of the minute hands (so the scene keeps them continuous), else a running
    face turns with t; eyes 0..1 turns the round faces into eyes (pupils at look = (-1..1, -1..1)); lid 0..1 half closes them."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01 and run:
        add_glow(c, run * 105, -98, 190, "#FBBF24", 0.55 * glow * a)
    c.drawRRect(rr(-224, -202, 448, 202, 26), lin_paint(0, -202, 0, 0, ["#C2680C", "#8A4509", "#5C2D06"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-224, -202, 448, 202, 26), P(INK8, 0.85 * a, stroke=5))
    c.drawRRect(rr(-210, -190, 420, 178, 18), P("#FFFFFF", 0.08 * a))
    for sx in (-1, 1):
        pressed = run != 0 and sx == -run
        yb = -202 - 22 + (14 if pressed else 0)
        c.drawRRect(rr(sx * 105 - 54, yb, 108, 26, 11), lin_paint(0, yb, 0, yb + 26, ["#F1F5F9" if not pressed else "#FCA5A5",
                                                                                  "#94A3B8" if not pressed else "#DC2626"], None, a))
        c.drawRRect(rr(sx * 105 - 54, yb, 108, 26, 11), P(INK8, 0.85 * a, stroke=3))
        c.drawRRect(rr(sx * 105 - 50, -204, 100, 8, 3), P(INK8, 0.55 * a))
        fx, fy, r = sx * 105, -98, 74
        runs = (run == sx)
        if digital is None:
            c.drawCircle(fx, fy, r + 6, P(INK8, 0.9 * a))
            c.drawCircle(fx, fy, r, P("#F8FAFC", a))
            if runs and glow > 0.01:
                c.drawCircle(fx, fy, r + 3, P("#FBBF24", a * glow, stroke=7))
            for i in range(12):
                an = math.radians(i * 30)
                l0 = r - (14 if i % 3 == 0 else 8)
                c.drawLine(fx + l0 * math.sin(an), fy - l0 * math.cos(an), fx + (r - 3) * math.sin(an), fy - (r - 3) * math.cos(an),
                           P(INK8, a, stroke=4 if i % 3 == 0 else 2.5))
            ex_ = (ph[0 if sx < 0 else 1] if ph is not None else (t * 48.0 if runs else 0.0))
            if eyes < 0.5:
                hh = math.radians((300.0 if sx < 0 else 40.0) + ex_ / 12.0)
                mm = math.radians((70.0 if sx < 0 else 210.0) + ex_)
                c.drawLine(fx, fy, fx + r * 0.5 * math.sin(hh), fy - r * 0.5 * math.cos(hh), P(INK8, a, stroke=7))
                c.drawLine(fx, fy, fx + r * 0.78 * math.sin(mm), fy - r * 0.78 * math.cos(mm), P("#DC2626" if runs else INK8, a, stroke=5))
                c.drawCircle(fx, fy, 7, P(INK8, a))
            if eyes > 0.01:
                px_, py_ = fx + look[0] * 24, fy + look[1] * 20
                c.drawCircle(px_, py_, 30 * clamp(eyes), P(INK8, a))
                c.drawCircle(px_ - 9, py_ - 10, 9 * clamp(eyes), P("#FFFFFF", 0.9 * a))
                if lid > 0.01:
                    c.save()
                    c.clipPath(skia.Path().addCircle(fx, fy, r), skia.ClipOp.kIntersect, True)
                    c.drawRect(R(fx - r, fy - r, 2 * r, 2 * r * 0.62 * clamp(lid)), P("#B45309", a))
                    c.drawLine(fx - r, fy - r + 2 * r * 0.62 * clamp(lid), fx + r, fy - r + 2 * r * 0.62 * clamp(lid), P(INK8, 0.9 * a, stroke=5))
                    c.restore()
        else:
            lcd(c, fx, fy, 170, 108, digital[0 if sx < 0 else 1], a, on=1.0 if runs else 0.0, red=red * (1.0 if runs else 0.0))
            c.drawCircle(fx, fy - 70, 8, P("#4ADE80" if runs else "#14532D", a))
            if runs and glow > 0.01:
                c.drawRRect(rr(fx - 88, fy - 58, 176, 116, 14), P("#FBBF24", a * glow, stroke=6))
    c.drawRRect(rr(-20, -150, 40, 70, 8), P("#3B1D06", 0.7 * a))
    for sx in (-1, 1):
        c.drawRRect(rr(sx * 160 - 30, -2, 60, 14, 6), P("#1F2937", a))
    if pop is not None and pop[1] > 0.02:
        ps, pk, ptxt = pop
        k = clamp(pk)
        bx, by = ps * 105, -230 - 40 * k
        c.drawRRect(rr(bx - 70 * k, by - 40 * k, 140 * k, 80 * k, 24 * k), P("#34D399", a * clamp(k * 1.5)))
        c.drawRRect(rr(bx - 70 * k, by - 40 * k, 140 * k, 80 * k, 24 * k), P(INK8, 0.85 * a, stroke=4))
        text(c, ptxt, bx, by + 20 * k, 56 * k, "#052E1B", "Poppins-Black", a=a * clamp(k * 1.5))
    c.restore()


def analog(c, x, y, r, a=1.0, m=0.0, h=0.0, hot=0.0, glow=0.0, lost=0.0):
    """A round clock face with two hands, (x, y) = its middle, r its radius; m, h = the minute and hour hand angles (degrees from 12);
    hot 0..1 a red rim; glow 0..1 a gold ring; lost 0..1 a red slice that grows from 12 o'clock (time that was lost)."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r + 8, P(INK8, 0.9 * a))
    c.drawCircle(x, y, r, P("#F8FAFC", a))
    if lost > 0.01:
        c.drawArc(R(x - r * 0.92, y - r * 0.92, r * 1.84, r * 1.84), -90.0, 360.0 * 0.5 * clamp(lost), True, P("#EF4444", 0.75 * a))
    if glow > 0.01:
        c.drawCircle(x, y, r + 4, P("#FBBF24", a * glow, stroke=9))
    if hot > 0.01:
        c.drawCircle(x, y, r + 4, P("#EF4444", a * hot, stroke=9))
    for i in range(12):
        an = math.radians(i * 30)
        l0 = r - (r * 0.2 if i % 3 == 0 else r * 0.12)
        c.drawLine(x + l0 * math.sin(an), y - l0 * math.cos(an), x + (r - 4) * math.sin(an), y - (r - 4) * math.cos(an),
                   P(INK8, a, stroke=max(3.0, r * 0.05) if i % 3 == 0 else max(2.0, r * 0.03)))
    hh, mm = math.radians(h), math.radians(m)
    c.drawLine(x, y, x + r * 0.5 * math.sin(hh), y - r * 0.5 * math.cos(hh), P(INK8, a, stroke=max(5.0, r * 0.09)))
    c.drawLine(x, y, x + r * 0.78 * math.sin(mm), y - r * 0.78 * math.cos(mm), P("#DC2626", a, stroke=max(4.0, r * 0.07)))
    c.drawCircle(x, y, max(5.0, r * 0.09), P(INK8, a))


def sandglass(c, x, y, s=1.0, a=1.0, f=0.0, t=0.0, flow=1.0):
    """A sandglass, (x, y) = its middle; 200 wide and 372 tall at s = 1; f 0..1 = the share of the sand that has run into the bottom."""
    if not _ok(a, s):
        return
    f = clamp(f)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    top = [(-80, -158), (80, -158), (72, -110), (16, -22), (7, 0), (-7, 0), (-16, -22), (-72, -110)]
    bot = [(px, -py) for px, py in top]
    for pts in (top, bot):
        poly(c, pts, "#E0F2FE", 0.18 * a)
    # sand in the top bulb: the level drops as f grows
    lvl = lerp(-150.0, -4.0, f)
    c.save()
    pth = skia.Path()
    pth.moveTo(*top[0])
    for q in top[1:]:
        pth.lineTo(*q)
    pth.close()
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    c.drawRect(R(-100, lvl, 200, 160 - lvl), P("#FBBF24", a))
    c.restore()
    # sand in the bottom bulb: a heap that rises
    c.save()
    pth2 = skia.Path()
    pth2.moveTo(*bot[0])
    for q in bot[1:]:
        pth2.lineTo(*q)
    pth2.close()
    c.clipPath(pth2, skia.ClipOp.kIntersect, True)
    ytop = lerp(152.0, 30.0, f)
    peak = 36.0 * (1.0 - f)
    poly(c, [(-100, 160), (100, 160), (100, ytop + 6), (30, ytop + 4), (0, ytop - peak), (-30, ytop + 4), (-100, ytop + 6)], "#FBBF24", a)
    c.restore()
    if flow > 0.01 and 0.0 < f < 1.0:
        c.drawLine(0, -4, 0, ytop - peak, P("#FBBF24", a * flow, stroke=5))
    for pts in (top, bot):
        poly(c, pts, "#E0F2FE", a, stroke=6)
    for sy in (-1, 1):
        c.drawRRect(rr(-104, sy * 170 - 13, 208, 26, 9), lin_paint(0, sy * 170 - 13, 0, sy * 170 + 13, ["#B45309", "#78350F"], None, a))
        c.drawRRect(rr(-104, sy * 170 - 13, 208, 26, 9), P(INK8, 0.85 * a, stroke=3))
    for sx in (-1, 1):
        c.drawRRect(rr(sx * 92 - 5, -160, 10, 320, 4), P("#92400E", a))
    c.restore()


def balance(c, x, y, s=1.0, a=1.0, tilt=0.0, t=0.0):
    """A balance with two pans, (x, y) = the middle of its foot; 380 wide and 300 tall at s = 1; tilt (degrees) > 0 lowers the right pan."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-80, -14, 160, 14, 6), P("#475569", a))
    c.drawRRect(rr(-8, -262, 16, 250, 4), P("#94A3B8", a))
    an = math.radians(tilt)
    for sx in (-1, 1):
        ex, ey = sx * 170 * math.cos(an), -262 + sx * 170 * math.sin(an)
        py = ey + 120
        c.drawLine(ex, ey, ex - 62, py, P("#CBD5E1", 0.9 * a, stroke=3))
        c.drawLine(ex, ey, ex + 62, py, P("#CBD5E1", 0.9 * a, stroke=3))
        c.drawArc(R(ex - 66, py - 24, 132, 48), 0, 180, True, P("#FBBF24", a))
        c.drawArc(R(ex - 66, py - 24, 132, 48), 0, 180, False, P(INK8, 0.85 * a, stroke=4))
    c.save()
    c.translate(0, -262)
    c.rotate(tilt)
    c.drawRRect(rr(-176, -9, 352, 18, 9), lin_paint(0, -9, 0, 9, ["#FDE68A", "#B45309"], None, a))
    c.drawRRect(rr(-176, -9, 352, 18, 9), P(INK8, 0.85 * a, stroke=3))
    c.restore()
    c.drawCircle(0, -262, 14, P("#FBBF24", a))
    c.drawCircle(0, -262, 14, P(INK8, 0.85 * a, stroke=3))
    c.restore()


def infinity(c, x, y, w, a=1.0, col="#FBBF24", lw=20.0, k=1.0, t=0.0):
    """An infinity sign (a flat figure eight), (x, y) = its middle, w wide; k 0..1 draws it along its length."""
    if not _ok(a) or w <= 2 or k <= 0.01:
        return
    n = 90
    pts = []
    for i in range(int(n * clamp(k)) + 1):
        th = 2 * math.pi * i / n + math.pi / 2
        d = 1.0 + math.sin(th) ** 2
        pts.append((x + (w / 2) * math.cos(th) / d * 1.0, y + (w / 2) * math.sin(th) * math.cos(th) / d * 1.5))
    if len(pts) < 2:
        return
    add_glow(c, x, y, w * 0.7, col, 0.25 * a * (0.7 + 0.3 * math.sin(t * 5)))
    poly(c, pts, INK8, 0.6 * a, stroke=lw + 8, close=False)
    poly(c, pts, col, a, stroke=lw, close=False)


def board_flat(c, x, y, w, a=1.0, k=1.0):
    """A chess board seen from low in front, (x, y) = the middle of its front edge; w wide and about 0.4 w deep."""
    if not _ok(a):
        return
    c.save()
    c.translate(x, y)
    c.scale(w / 640.0, w / 640.0 * 0.40)
    c.drawRRect(rr(-330, -660, 660, 670, 14), P("#5C2D06", a))
    for i in range(8):
        for j in range(8):
            c.drawRect(R(-320 + i * 80, -650 + j * 80, 80, 80), P("#F1F5F9" if (i + j) % 2 == 0 else "#7C4A21", a))
    c.restore()
    c.drawLine(x - w / 2 - 6, y + 6, x + w / 2 + 6, y + 6, P("#3B1D06", a, stroke=10))


def finger(c, x, y, s=1.0, a=1.0, ang=0.0):
    """A finger that points down, (x, y) = its tip; about 50 wide and 130 tall at s = 1 (a little arm above)."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-26, -240, 52, 220, 24), P(SKIN, a))
    c.drawRRect(rr(-26, -240, 52, 220, 24), P(SKIN_INK, 0.55 * a, stroke=3))
    c.drawRRect(rr(-13, -48, 26, 38, 12), P("#FFE4CF", a))
    c.restore()


def think_cloud(c, x, y, s, a, t=0.0, tail_from=None):
    """A thought cloud with two small circles that lead down to tail_from = (x, y)."""
    if not _ok(a, s):
        return
    if tail_from is not None:
        tx, ty = tail_from
        for u, r_ in ((0.25, 12), (0.5, 18)):
            c.drawCircle(lerp(tx, x, u + 0.25), lerp(ty, y, u + 0.25), r_ * s, P("#E2E8F0", a))
    cloud_blob(c, x, y, s, "#E2E8F0", a, t)


# ---------------------------------------------------------------------------------------------- the steady camera
def phone_back(c, x, y, s=1.0, a=1.0, ang=0.0, glow=0.0, lens_dx=0.0, lens_dy=0.0):
    """A phone seen from the back, (x, y) = the middle of the phone; 300 wide and 580 tall at s = 1; ang turns it (degrees)."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-150, -290, 300, 580, 46), lin_paint(-150, -290, 150, 290, ["#7C8CA3", "#475569", "#334155"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(-150, -290, 300, 580, 46), P("#E2E8F0", 0.75 * a, stroke=5))
    c.drawRRect(rr(-130, -270, 160, 158, 36), lin_paint(0, -270, 0, -112, ["#334155", "#0B1220"], None, a))
    c.drawRRect(rr(-130, -270, 160, 158, 36), P("#CBD5E1", 0.8 * a, stroke=4))
    for lx, ly in ((-92, -230), (-24, -230), (-92, -160)):
        lens_cam(c, lx + lens_dx, ly + lens_dy, 27, a, glow if (lx, ly) == (-92, -230) else 0.0)
    c.drawCircle(-24, -160, 12, P("#FDE68A", a))
    c.drawCircle(-24, -160, 12, P(INK8, 0.8 * a, stroke=3))
    c.restore()


def gyro(c, x, y, s=1.0, a=1.0, t=0.0, spin=1.0):
    """A gyroscope: a spinning disc inside two rings; 200 wide and 220 tall at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-100, -110, 200, 220), P("#475569", a, stroke=12))
    c.drawOval(R(-100, -110, 200, 220), P("#CBD5E1", a, stroke=7))
    c.drawOval(R(-66, -80, 132, 160), P("#475569", a, stroke=10))
    c.drawOval(R(-66, -80, 132, 160), P("#FBBF24", a, stroke=6))
    c.drawLine(0, -120, 0, 120, P("#94A3B8", a, stroke=8))
    ph = t * 9.0 * spin
    c.drawOval(R(-58, -22, 116, 44), P("#1D4ED8", a))
    c.drawOval(R(-58, -22, 116, 44), P(INK8, 0.9 * a, stroke=4))
    for i in range(4):
        an = ph + i * math.pi / 2
        c.drawLine(0, 0, 54 * math.cos(an), 20 * math.sin(an), P("#BAE6FD", 0.9 * a, stroke=5))
    c.drawCircle(0, 0, 9, P("#F8FAFC", a))
    c.restore()


def sensor_icon(c, x, y, s=1.0, a=1.0, ang=0.0, glow=0.0):
    """An image sensor: a green board, gold pins and a die of coloured pixels; 270 wide at s = 1."""
    if not _ok(a, s):
        return
    if glow > 0.01:
        add_glow(c, x, y, 200 * s, "#7DD3FC", 0.5 * glow * a)
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    for i in range(-4, 5):
        for px, py, pw, ph in ((i * 26 - 5, -144, 10, 20), (i * 26 - 5, 124, 10, 20), (-144, i * 26 - 5, 20, 10), (124, i * 26 - 5, 20, 10)):
            c.drawRect(R(px, py, pw, ph), P("#FBBF24", a))
    c.drawRRect(rr(-130, -130, 260, 260, 18), lin_paint(0, -130, 0, 130, ["#0F766E", "#064E3B"], None, a))
    c.drawRRect(rr(-130, -130, 260, 260, 18), P(INK8, 0.85 * a, stroke=5))
    c.drawRRect(rr(-92, -92, 184, 184, 10), P("#0B1B3A", a))
    cols = ("#F87171", "#4ADE80", "#4ADE80", "#60A5FA")
    for i in range(6):
        for j in range(6):
            c.drawRect(R(-88 + i * 29.3, -88 + j * 29.3, 26, 26), P(cols[(i % 2) + 2 * (j % 2)], 0.85 * a))
    c.drawRRect(rr(-92, -92, 184, 184, 10), P("#E2E8F0", 0.9 * a, stroke=4))
    c.restore()


def lens_piece(c, x, y, h, w, a=1.0, tint="#7DD3FC"):
    """A lens piece seen from the side (the light goes left to right), (x, y) = its middle; h tall, w thick."""
    if not _ok(a):
        return
    pth = skia.Path()
    pth.moveTo(x, y - h / 2)
    pth.quadTo(x + w, y, x, y + h / 2)
    pth.quadTo(x - w, y, x, y - h / 2)
    pth.close()
    c.drawPath(pth, P(tint, 0.75 * a))
    c.drawPath(pth, P("#F0F9FF", a, stroke=4))


def speaker(c, x, y, r, a=1.0, k=0.0, t=0.0):
    """A loudspeaker seen from the front, (x, y) = its middle, r its radius; k -1..1 pushes the cone in or out."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r, P("#0B1220", a))
    c.drawCircle(x, y, r, P("#64748B", a, stroke=5))
    c.drawCircle(x, y, r * 0.84, rad_paint(x, y, r * 0.84, ["#334155", "#1E293B", "#0F172A"], [0.0, 0.7, 1.0], a))
    c.drawCircle(x, y, r * (0.84 + 0.05 * k), P("#94A3B8", 0.7 * a, stroke=3))
    c.drawCircle(x, y, r * 0.5, P("#475569", a, stroke=3))
    c.drawCircle(x, y, r * (0.27 + 0.04 * k), rad_paint(x - r * 0.06, y - r * 0.06, r * 0.34, ["#E2E8F0", "#64748B"], None, a))


def crop_frame(c, x, y, w, h, a=1.0, col="#FBBF24", lw=8.0):
    """The four corners of a crop frame (x, y = its middle)."""
    if not _ok(a):
        return
    L = min(w, h) * 0.22
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * w / 2, y + sy * h / 2
            c.drawLine(cx, cy, cx - sx * L, cy, P(col, a, stroke=lw, cap="butt"))
            c.drawLine(cx, cy, cx, cy - sy * L, P(col, a, stroke=lw, cap="butt"))


# ---------------------------------------------------------------------------------------------- the railway
def rail_end(c, x, y, a=1.0, s=1.0, hot=0.0, col="#CBD5E1"):
    """One rail seen end-on (its head up), (x, y) = the middle of its foot at the ground; the head is 40 wide and 82 high at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-32, -12, 64, 12, 4), P("#64748B", a))
    c.drawRRect(rr(-7, -54, 14, 44, 3), P("#64748B", a))
    c.drawRRect(rr(-20, -82, 40, 30, 10), lin_paint(0, -82, 0, -52, [col, "#94A3B8"], None, a))
    c.drawRRect(rr(-20, -82, 40, 30, 10), P(INK8, 0.85 * a, stroke=3))
    if hot > 0.01:
        c.drawRRect(rr(-20, -82, 40, 30, 10), P("#FB923C", hot * a, stroke=5))
    c.restore()


def rail_pair(c, x, y, gauge, a=1.0, s=1.0, ties=True, hot=0.0):
    """Two rails seen end-on on a sleeper with ballast, (x, y) = the middle of the ground line; gauge = the gap between the inner faces of
    the rail heads (pixels, before s)."""
    if not _ok(a, s):
        return
    half = gauge / 2.0 + 20.0
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if ties:
        c.drawRRect(rr(-half - 70, 0, 2 * half + 140, 24, 5), lin_paint(0, 0, 0, 24, ["#92400E", "#5C2D06"], None, a))
        c.drawRRect(rr(-half - 70, 0, 2 * half + 140, 24, 5), P(INK8, 0.7 * a, stroke=3))
        rng = random.Random(4)
        for _ in range(26):
            bx = rng.uniform(-half - 110, half + 110)
            c.drawCircle(bx, 30 + rng.uniform(0, 10), rng.uniform(7, 13), P("#64748B", 0.8 * a))
    for sx in (-1, 1):
        rail_end(c, sx * half, 0, a, 1.0, hot=hot)
    c.restore()


def wheelset(c, x, y, s=1.0, a=1.0, gap=0.0, hot=0.0, t=0.0):
    """Two train wheels on one axle standing on two rails, seen end-on as a cross-section; (x, y) = the ground under the middle; the middles
    of the two rail heads are 360 apart at s = 1 and the axle is 310 high; gap = the space (pixels at s = 1) between each wheel's flange and the
    inner face of its rail head; hot 0..1 shows sparks and a red glow where the flanges touch the rails."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rc, top = 180.0, -82.0
    ay = top - 46.0 - 150.0
    for sx in (-1, 1):
        rail_end(c, sx * rc, 0, a, 1.0)
    c.drawRRect(rr(-rc, ay - 13, 2 * rc, 26, 6), lin_paint(0, ay - 13, 0, ay + 13, ["#E2E8F0", "#64748B"], None, a))
    c.drawRRect(rr(-rc, ay - 13, 2 * rc, 26, 6), P(INK8, 0.85 * a, stroke=3))
    for sx in (-1, 1):
        wx = sx * rc
        c.drawRRect(rr(wx - 15, ay - 8, 30, (top - 46.0) - ay + 8, 6), lin_paint(wx - 15, 0, wx + 15, 0, ["#F1F5F9", "#64748B"], None, a))
        c.drawRRect(rr(wx - 15, ay - 8, 30, (top - 46.0) - ay + 8, 6), P(INK8, 0.85 * a, stroke=3))
        c.drawCircle(wx, ay, 30, lin_paint(wx - 30, ay - 30, wx + 30, ay + 30, ["#F8FAFC", "#64748B"], None, a))
        c.drawCircle(wx, ay, 30, P(INK8, 0.85 * a, stroke=4))
        c.drawCircle(wx, ay, 9, P("#0F172A", a))
        c.drawRRect(rr(wx - 42, top - 46, 84, 46, 9), lin_paint(0, top - 46, 0, top, ["#F1F5F9", "#94A3B8"], None, a))
        c.drawRRect(rr(wx - 42, top - 46, 84, 46, 9), P(INK8, 0.85 * a, stroke=4))
        fx = wx - sx * (20.0 + gap) - (18.0 if sx > 0 else 0.0)        # the flange hangs on the inner side of the head
        c.drawRRect(rr(fx, top - 46, 18, 80, 6), lin_paint(fx, 0, fx + 18, 0, ["#E2E8F0", "#64748B"], None, a))
        c.drawRRect(rr(fx, top - 46, 18, 80, 6), P(INK8, 0.85 * a, stroke=4))
        if hot > 0.01:
            px = wx - sx * 20.0
            add_glow(c, px, top + 14, 120, "#EF4444", 0.6 * hot * a)
            rng = random.Random(int(t * 12) * 2 + (1 if sx > 0 else 0))
            for _ in range(8):
                ang_ = math.radians(rng.uniform(-70, 70)) + (math.pi if sx > 0 else 0.0)
                r0 = rng.uniform(8, 18)
                r1 = r0 + rng.uniform(18, 46)
                c.drawLine(px + r0 * math.cos(ang_), top + 14 + r0 * math.sin(ang_), px + r1 * math.cos(ang_), top + 14 + r1 * math.sin(ang_),
                           P("#FDE047", hot * a, stroke=5))
    c.restore()


def wagon_front(c, x, y, s=1.0, a=1.0, wide=1.0):
    """A covered horse wagon seen from the front, (x, y) = the ground between its wheels; the middles of the two wheels are 360 apart
    at s = 1 (times wide); about 520 wide and 330 tall."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    g = 180.0 * wide
    c.drawRRect(rr(-g - 60, -190, 2 * g + 120, 70, 12), lin_paint(0, -190, 0, -120, ["#B45309", "#78350F"], None, a))
    c.drawRRect(rr(-g - 60, -190, 2 * g + 120, 70, 12), P(INK8, 0.85 * a, stroke=4))
    pth = skia.Path()
    pth.moveTo(-g - 50, -190)
    pth.cubicTo(-g - 50, -340, g + 50, -340, g + 50, -190)
    pth.close()
    c.drawPath(pth, lin_paint(0, -310, 0, -190, ["#F8FAFC", "#CBD5E1"], None, a))
    c.drawPath(pth, P(INK8, 0.85 * a, stroke=4))
    inn = skia.Path()
    inn.moveTo(-g - 22, -190)
    inn.cubicTo(-g - 22, -312, g + 22, -312, g + 22, -190)
    inn.close()
    c.drawPath(inn, lin_paint(0, -290, 0, -190, ["#334155", "#0B1220"], None, 0.95 * a))
    c.drawPath(inn, P(INK8, 0.6 * a, stroke=3))
    for bx_, bw_, bh_ in ((-g * 0.62, 90.0, 56.0), (-g * 0.05, 100.0, 70.0), (g * 0.5, 88.0, 50.0)):
        c.drawRRect(rr(bx_ - bw_ / 2, -190 - bh_, bw_, bh_, 10), lin_paint(0, -190 - bh_, 0, -190, ["#D6A56B", "#8A5A2B"], None, a))
        c.drawRRect(rr(bx_ - bw_ / 2, -190 - bh_, bw_, bh_, 10), P(INK8, 0.7 * a, stroke=3))
    for sx in (-1, 1):
        wx = sx * g
        c.drawOval(R(wx - 30, -160, 60, 160), P("#92400E", a))
        c.drawOval(R(wx - 30, -160, 60, 160), P(INK8, 0.85 * a, stroke=5))
        c.drawOval(R(wx - 18, -148, 36, 136), P("#5C2D06", a, stroke=4))
        for i in range(8):
            an = i * math.pi / 8 + 0.2
            c.drawLine(wx - 18 * math.cos(an), -80 - 68 * math.sin(an), wx + 18 * math.cos(an), -80 + 68 * math.sin(an), P("#D97706", a, stroke=4))
        c.drawCircle(wx, -80, 10, P("#FBBF24", a))
    c.restore()


def mine_cart(c, x, y, s=1.0, a=1.0, load=1.0):
    """A mine cart seen from the side, (x, y) = the ground under its wheels; 220 wide and 190 tall at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if load > 0.01:
        for cx_, cy_, r_ in ((-52, -134, 30), (4, -148, 36), (58, -132, 28)):
            c.drawCircle(cx_, cy_, r_ * load, P("#1F2937", a))
            c.drawCircle(cx_ - 8, cy_ - 8, r_ * 0.3 * load, P("#6B7280", 0.8 * a))
    poly(c, [(-100, -124), (100, -124), (78, -40), (-78, -40)], "#475569", a)
    poly(c, [(-100, -124), (100, -124), (78, -40), (-78, -40)], INK8, 0.85 * a, stroke=4)
    c.drawRRect(rr(-108, -138, 216, 18, 7), P("#94A3B8", a))
    for rx_ in (-60, 0, 60):
        c.drawCircle(rx_, -82, 5, P("#CBD5E1", 0.8 * a))
    for wx in (-52, 52):
        c.drawCircle(wx, -20, 22, P("#334155", a))
        c.drawCircle(wx, -20, 22, P(INK8, 0.85 * a, stroke=4))
        c.drawCircle(wx, -20, 7, P("#94A3B8", a))
    c.restore()


def chariot(c, x, y, s=1.0, a=1.0, t=0.0):
    """A two-wheeled chariot seen from the side, facing right, (x, y) = the ground under its wheel; 330 wide and 250 tall at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(40, -120, 190, -150, P("#7C4A21", a, stroke=10))
    c.drawCircle(196, -152, 12, P("#FBBF24", a))
    pth = skia.Path()
    pth.moveTo(-70, -108)
    pth.lineTo(66, -108)
    pth.lineTo(66, -200)
    pth.quadTo(66, -232, 30, -232)
    pth.lineTo(-70, -232)
    pth.close()
    c.drawPath(pth, lin_paint(0, -232, 0, -108, ["#B45309", "#78350F"], None, a))
    c.drawPath(pth, P(INK8, 0.85 * a, stroke=4))
    c.drawRRect(rr(-70, -186, 136, 10, 4), P("#FBBF24", a))
    c.drawCircle(0, -64, 64, P("#B45309", a, stroke=12))
    c.drawCircle(0, -64, 64, P(INK8, 0.8 * a, stroke=3))
    for i in range(8):
        an = t * 0.8 + i * math.pi / 4
        c.drawLine(0, -64, 58 * math.cos(an), -64 + 58 * math.sin(an), P("#92400E", a, stroke=6))
    c.drawCircle(0, -64, 12, P("#FBBF24", a))
    c.restore()


def law_page(c, x, y, s=1.0, a=1.0, seal=1.0):
    """A page of a law with a red seal, (x, y) = its middle; 190 wide and 250 tall at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-95, -125, 190, 250, 12), P("#0B1220", 0.45 * a))
    c.drawRRect(rr(-91, -121, 182, 242, 12), P("#FEF3C7", a))
    c.drawRect(R(-64, -94, 128, 16), P("#92400E", a))
    for i in range(6):
        c.drawLine(-64, -52 + i * 22, 64 - (30 if i == 5 else 0), -52 + i * 22, P("#A8A29E", a, stroke=5))
    if seal > 0.01:
        c.drawCircle(46, 82, 30 * seal, P("#B91C1C", a))
        c.drawCircle(46, 82, 20 * seal, P("#EF4444", a))
        star4(c, 46, 82, 0.5 * seal, a, col="#FECACA")
    c.restore()


def crate(c, x, y, s=1.0, a=1.0, ang=0.0):
    """A crate, (x, y) = its middle; 80 wide at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawRRect(rr(-40, -40, 80, 80, 6), lin_paint(0, -40, 0, 40, ["#D97706", "#92400E"], None, a))
    c.drawRRect(rr(-40, -40, 80, 80, 6), P(INK8, 0.85 * a, stroke=4))
    c.drawLine(-36, -36, 36, 36, P("#5C2D06", 0.8 * a, stroke=5))
    c.drawLine(36, -36, -36, 36, P("#5C2D06", 0.8 * a, stroke=5))
    c.restore()


def globe(c, x, y, r, a=1.0, rot=0.0):
    """A small globe, (x, y) = its middle."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.3, r * 1.5, ["#7DD3FC", "#1D4ED8", "#0B1E5C"], [0.0, 0.55, 1.0], a))
    c.save()
    c.clipPath(skia.Path().addCircle(x, y, r), skia.ClipOp.kIntersect, True)
    for dx, dy, w_, h_ in ((-0.35, -0.2, 0.6, 0.5), (0.3, 0.25, 0.5, 0.45), (0.1, -0.55, 0.3, 0.2)):
        ox = ((dx * r + rot * r * 0.4 + 3 * r) % (2 * r * 1.6)) - r * 1.6
        c.drawOval(R(x + ox - w_ * r / 2, y + dy * r - h_ * r / 2, w_ * r, h_ * r), P("#4ADE80", 0.9 * a))
    c.restore()
    for k in (-0.5, 0.0, 0.5):
        c.drawArc(R(x - r, y + k * r - r * 0.12, 2 * r, r * 0.24), 0, 180, False, P("#E0F2FE", 0.45 * a, stroke=2))
    c.drawOval(R(x - r * 0.45, y - r, r * 0.9, 2 * r), P("#E0F2FE", 0.45 * a, stroke=2))
    c.drawCircle(x, y, r, P("#E0F2FE", 0.9 * a, stroke=4))


def ring_pct(c, x, y, r, frac, a=1.0, col="#FBBF24", w=34.0):
    """A ring that is filled from the top clockwise up to frac (0..1)."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r, P("#334155", 0.9 * a, stroke=w))
    if frac > 0.005:
        c.drawArc(R(x - r, y - r, 2 * r, 2 * r), -90.0, 360.0 * clamp(frac), False, P(col, a, stroke=w, cap="butt"))


def checker(c, x, y, w, h, cols=2, rows=8, a=1.0):
    """A checkered strip (the finish line), (x, y) = its top left corner."""
    if not _ok(a):
        return
    cw, ch = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            c.drawRect(R(x + i * cw, y + j * ch, cw, ch), P("#F8FAFC" if (i + j) % 2 == 0 else "#0B1220", a))
    c.drawRect(R(x, y, w, h), P("#0B1220", 0.9 * a, stroke=3))


def toy_piece(c, x, y, s=1.0, a=1.0, left="peg", right="peg", ang=0.0):
    """A wooden toy track piece, (x, y) = its middle; 200 long at s = 1; each end is a peg ("peg") or a slot ("slot")."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    for kind, sx in ((left, -1), (right, 1)):
        if kind == "peg":
            c.drawRRect(rr(sx * 100 - (0 if sx > 0 else 32), -12, 32, 24, 8), P("#D97706", a))
            c.drawRRect(rr(sx * 100 - (0 if sx > 0 else 32), -12, 32, 24, 8), P(INK8, 0.8 * a, stroke=3))
    c.drawRRect(rr(-100, -34, 200, 68, 12), lin_paint(0, -34, 0, 34, ["#FBBF24", "#D97706"], None, a))
    c.drawRRect(rr(-100, -34, 200, 68, 12), P(INK8, 0.85 * a, stroke=4))
    for gy in (-17, 17):
        c.drawRRect(rr(-84, gy - 6, 168, 12, 6), P("#92400E", 0.85 * a))
    for kind, sx in ((left, -1), (right, 1)):
        if kind == "slot":
            c.drawRRect(rr(sx * 100 - (14 if sx > 0 else -2), -13, 16, 26, 6), P("#0B1220", a))
    c.restore()


def track_run(c, vx, vy, y0, half0, a=1.0, t=0.0, col="#CBD5E1", n=14):
    """A railway that runs to the horizon: the vanishing point is (vx, vy); at y0 the two rails are half0 either side of vx; the sleepers
    rush toward the viewer when t grows."""
    if not _ok(a):
        return
    L, Rr = (vx - half0, y0), (vx + half0, y0)
    poly(c, [(vx - 8, vy), (vx + 8, vy), (vx + half0 * 1.7, y0), (vx - half0 * 1.7, y0)], "#475569", 0.7 * a)
    for i in range(n):
        u = ((i + (t * 0.8) % 1.0) / n) ** 2.0
        yy = lerp(vy, y0, u)
        hw = lerp(8.0, half0 * 1.35, u)
        c.drawLine(vx - hw, yy, vx + hw, yy, P("#92400E", a * min(1.0, u * 3 + 0.2), stroke=max(2.0, 18 * u)))
    for sx, (px, py) in ((-1, L), (1, Rr)):
        c.drawLine(vx + sx * 3, vy, px, py, P(col, a, stroke=10))
        c.drawLine(vx + sx * 3, vy, px, py, P("#F8FAFC", 0.6 * a, stroke=3))


def run_state(t, segs):
    """segs = [(t0, t1, side)] says which face of a clock runs when (side -1 left, +1 right); returns (the side that runs at t or 0, the
    degrees the left minute hand has turned by t, the same for the right one) so that the hands never jump."""
    run, al, ar = 0, 0.0, 0.0
    for a_, b_, sd in segs:
        d = max(0.0, min(t, b_) - a_)
        if sd < 0:
            al += d
        else:
            ar += d
        if a_ <= t < b_:
            run = sd
    return run, al * 48.0, ar * 48.0


def pause_icon(c, x, y, r, a=1.0):
    """A round pause sign."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r, P(INK8, 0.85 * a))
    c.drawCircle(x, y, r, P("#E2E8F0", a, stroke=r * 0.12))
    for sx in (-1, 1):
        c.drawRRect(rr(x + sx * r * 0.28 - r * 0.13, y - r * 0.38, r * 0.26, r * 0.76, r * 0.06), P("#E2E8F0", a))


def play_icon(c, x, y, r, a=1.0):
    """A round play sign."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r, P(INK8, 0.85 * a))
    c.drawCircle(x, y, r, P("#E2E8F0", a, stroke=r * 0.12))
    poly(c, [(x - r * 0.25, y - r * 0.42), (x - r * 0.25, y + r * 0.42), (x + r * 0.5, y)], "#E2E8F0", a)


def crown(c, x, y, s=1.0, a=1.0):
    """A gold crown, (x, y) = the middle of its bottom edge; 150 wide and 100 tall at s = 1."""
    if not _ok(a, s):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pts = [(-75, 0), (-75, -62), (-38, -30), (0, -100), (38, -30), (75, -62), (75, 0)]
    poly(c, pts, "#FBBF24", a)
    poly(c, pts, INK8, 0.85 * a, stroke=5)
    c.drawRRect(rr(-75, -16, 150, 16, 5), P("#F59E0B", a))
    for jx in (-45, 0, 45):
        c.drawCircle(jx, -8, 6, P("#EF4444" if jx == 0 else "#38BDF8", a))
    for px, py in ((-75, -62), (0, -100), (75, -62)):
        c.drawCircle(px, py, 9, P("#FDE68A", a))
    c.restore()


def no_sign(c, x, y, r, a=1.0, col="#EF4444"):
    """A red ring with a slash (draw it over a picture to say "not this")."""
    if not _ok(a) or r <= 2:
        return
    c.drawCircle(x, y, r, P(INK8, 0.6 * a, stroke=r * 0.26))
    c.drawCircle(x, y, r, P(col, a, stroke=r * 0.18))
    d = r * 0.71
    c.drawLine(x - d, y - d, x + d, y + d, P(INK8, 0.6 * a, stroke=r * 0.26))
    c.drawLine(x - d, y - d, x + d, y + d, P(col, a, stroke=r * 0.18))


def bar_magnet(c, x, y, w, h, a=1.0, glow=0.0, flip=False):
    """A bar magnet, red half and blue half, (x, y) = its middle."""
    if not _ok(a) or w <= 2:
        return
    if glow > 0.01:
        add_glow(c, x, y, max(w, h) * 0.9, "#FBBF24", 0.45 * glow * a)
    cl, cr = ("#3B82F6", "#EF4444") if flip else ("#EF4444", "#3B82F6")
    c.save()
    c.clipRRect(rr(x - w / 2, y - h / 2, w, h, min(w, h) * 0.2), doAntiAlias=True)
    c.drawRect(R(x - w / 2, y - h / 2, w / 2, h), P(cl, a))
    c.drawRect(R(x, y - h / 2, w / 2, h), P(cr, a))
    c.restore()
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, min(w, h) * 0.2), P(INK8, 0.85 * a, stroke=4))
    sz = min(w * 0.4, h * 0.7)
    text(c, "N" if not flip else "S", x - w / 4, y + sz * 0.36, sz, "#FFFFFF", "Poppins-Black", a=a)
    text(c, "S" if not flip else "N", x + w / 4, y + sz * 0.36, sz, "#FFFFFF", "Poppins-Black", a=a)


def bar_magnet_v(c, x, y, w, h, a=1.0, glow=0.0, flip=False):
    """A bar magnet that stands up (red top, blue bottom, upright letters), (x, y) = its middle, w wide and h tall."""
    if not _ok(a) or h <= 2:
        return
    if glow > 0.01:
        add_glow(c, x, y, max(w, h) * 0.9, "#FBBF24", 0.45 * glow * a)
    ct, cb = ("#3B82F6", "#EF4444") if flip else ("#EF4444", "#3B82F6")
    c.save()
    c.clipRRect(rr(x - w / 2, y - h / 2, w, h, min(w, h) * 0.2), doAntiAlias=True)
    c.drawRect(R(x - w / 2, y - h / 2, w, h / 2), P(ct, a))
    c.drawRect(R(x - w / 2, y, w, h / 2), P(cb, a))
    c.restore()
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, min(w, h) * 0.2), P(INK8, 0.85 * a, stroke=4))
    sz = min(w * 0.7, h * 0.3)
    text(c, "S" if flip else "N", x, y - h / 4 + sz * 0.36, sz, "#FFFFFF", "Poppins-Black", a=a)
    text(c, "N" if flip else "S", x, y + h / 4 + sz * 0.36, sz, "#FFFFFF", "Poppins-Black", a=a)


def photo(c, x, y, w, h, a=1.0, blur=0.0):
    """A small photo of a sunny hill, (x, y) = its middle; blur (pixels) smears it into ghost copies sideways."""
    if not _ok(a):
        return

    def scene(cc, al, dx=0.0, dy=0.0):
        cc.save()
        cc.translate(dx, dy)
        cc.drawRect(R(x - w / 2 - 40, y - h / 2 - 40, w + 80, h * 0.62 + 40), lin_paint(0, y - h / 2, 0, y + h * 0.12, ["#7DD3FC", "#FDE68A"], None, al))
        cc.drawCircle(x + w * 0.22, y - h * 0.2, w * 0.1, P("#FBBF24", al))
        poly(cc, [(x - w / 2 - 40, y + h * 0.12), (x - w * 0.15, y - h * 0.14), (x + w * 0.14, y + h * 0.12)], "#334155", al)
        poly(cc, [(x - w * 0.2, y + h * 0.12), (x + w * 0.18, y - h * 0.06), (x + w / 2 + 40, y + h * 0.12)], "#475569", al)
        cc.drawRect(R(x - w / 2 - 40, y + h * 0.12, w + 80, h * 0.4 + 40), P("#22C55E", al))
        cc.restore()

    c.drawRRect(rr(x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, 18), P("#F8FAFC", a))
    c.save()
    c.clipRRect(rr(x - w / 2, y - h / 2, w, h, 8), doAntiAlias=True)
    scene(c, a)
    if blur > 1.0:
        for i in (-2, -1, 1, 2):
            scene(c, 0.32 * a * clamp(blur / 20.0), i * blur * 0.5, i * blur * 0.1)
    c.restore()


def arc_arrow(c, x, y, r, a0, a1, col, a=1.0, w=10.0, head=24.0):
    """An arc from angle a0 to a1 (degrees; 0 = 3 o'clock, growing clockwise on the screen) with an arrowhead at a1."""
    if not _ok(a) or r <= 2:
        return
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), a0, a1 - a0, False, P(INK8, 0.55 * a, stroke=w + 6))
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), a0, a1 - a0, False, P(col, a, stroke=w))
    e_ = math.radians(a1)
    sgn = 1.0 if a1 > a0 else -1.0
    px, py = x + r * math.cos(e_), y + r * math.sin(e_)
    tx, ty = -math.sin(e_) * sgn, math.cos(e_) * sgn
    nx, ny = math.cos(e_), math.sin(e_)
    pts = [(px + tx * head, py + ty * head), (px + nx * head * 0.62, py + ny * head * 0.62), (px - nx * head * 0.62, py - ny * head * 0.62)]
    poly(c, pts, INK8, 0.55 * a, stroke=6)
    poly(c, pts, col, a)


def barrel(c, x, y, w, h, a=1.0):
    """The side of a camera lens, (x, y) = its middle: a rounded tube with three fixed glass pieces (the light goes left to right)."""
    if not _ok(a) or w <= 2:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 28), lin_paint(0, y - h / 2, 0, y + h / 2, ["#8A99AF", "#475569", "#334155"], [0.0, 0.5, 1.0], a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 28), P(INK8, 0.9 * a, stroke=5))
    c.drawRRect(rr(x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 18), P("#0F172A", 0.92 * a))
    for fx_, fh in ((-0.36, 0.62), (-0.2, 0.7), (0.34, 0.6)):
        lens_piece(c, x + fx_ * w, y, (h - 56) * fh, 34, 0.55 * a, tint="#64748B")


def landscape(c, cx, cy, w, h, a=1.0):
    """A wide picture of a hill with a sun and a red house, (cx, cy) = its middle, w x h."""
    if not _ok(a):
        return
    c.drawRect(R(cx - w / 2, cy - h / 2, w, h * 0.64), lin_paint(0, cy - h / 2, 0, cy + h * 0.14, ["#7DD3FC", "#FDE68A"], None, a))
    c.drawCircle(cx + w * 0.3, cy - h * 0.22, h * 0.1, P("#FBBF24", a))
    poly(c, [(cx - w / 2, cy + h * 0.14), (cx - w * 0.25, cy - h * 0.1), (cx + w * 0.05, cy + h * 0.14)], "#334155", a)
    poly(c, [(cx - w * 0.1, cy + h * 0.14), (cx + w * 0.3, cy - h * 0.04), (cx + w / 2, cy + h * 0.14)], "#475569", a)
    c.drawRect(R(cx - w / 2, cy + h * 0.14, w, h * 0.36), P("#22C55E", a))
    hy = cy + h * 0.02
    c.drawRect(R(cx - 44, hy, 88, 70), P("#EF4444", a))
    poly(c, [(cx - 58, hy), (cx, hy - 50), (cx + 58, hy)], "#7F1D1D", a)
    c.drawRect(R(cx - 11, hy + 30, 22, 40), P("#FDE68A", a))
