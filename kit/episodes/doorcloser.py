"""Episode 174 - the door closer (STYLE v4, look 3).  A door can shut itself and never slam: a spring pulls the door shut (opening the door
stores your push in it) but alone it is fast and the door slams; a piston pushes oil through small holes, the oil squeezes through slowly
and works like a brake; a slow door can stop just short of closing and the latch never clicks, so the last few degrees get their own
valve and speed; someone can throw the door open and it swings into the wall, so a backcheck slows the opening swing near the end;
some fire doors are held open by a magnet that lets go when the alarm sounds, the door shuts and helps stop smoke and fire spreading
(the researched entry in kit/series/LINEUP.md).  Made-up door and parts, no brands.

Sets: stage (hook: a door that shuts itself, "BANG" crossed out; break1: a person leaves it open and a "?"; cta: a fluorescent tube
teaser), spring (fix1, reveal, closer: the door seen from above and the closer cut open, a spring that squeezes and stretches), slam
(break2: the spring alone, the door slams; fix2: a piston and oil, the door closes slowly), stop (break3: the door stops just short, a
magnifier on the latch; fix3: a valve for the last degrees, CLICK), wall (break4: the door is thrown open and hits the wall), back
(fix4: the backcheck, the door slows and stops softly), stat (a fire door held open by a magnet, an alarm, flames and smoke), tag (a person
and a key, the door closes calmly).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
OIL = "#F59E0B"
HX, HY, LEAF = 210, 640, 260        # the door seen from above: the hinge pin and the length of the leaf
JX = HX + LEAF + 2                  # the face of the jamb the door shuts against (the latch strike is in it)
SX0, SX1 = 96, 122                  # the side wall a thrown door can hit
FLOOR_END = 915
THMAX = 75.0                        # how far a hand opens it (degrees)
HIT = 108.0                         # the angle where the leaf touches the side wall
CUT = (540, 1062, 0.95)             # the closer cut open: middle x, middle y, scale


def e_soft(x):
    return 0.7 * x + 0.3 * x * x * (3 - 2 * x)


def e_out4(x):
    return 1 - (1 - x) ** 4


def kf(t, pts):
    """A value that moves through keys: pts = [(t0, v0), (t1, v1[, ease]), ...]; the later key's ease shapes the move into it."""
    if t <= pts[0][0]:
        return pts[0][1]
    for i in range(1, len(pts)):
        p0, p1 = pts[i - 1], pts[i]
        if t < p1[0]:
            ez = p1[2] if len(p1) > 2 else e_io
            return lerp(p0[1], p1[1], ez(prog(t, p0[0], p1[0])))
    return pts[-1][1]


# ---------------------------------------------------------------------------------------------- icons
def burst(c, x, y, r, a=1.0, rot=0.0):
    """A comic bang star."""
    if a <= 0.01 or r <= 2:
        return
    pts = []
    for i in range(16):
        ang = math.radians(rot + i * 22.5)
        rad = r if i % 2 == 0 else r * 0.55
        pts.append((x + rad * math.cos(ang), y + rad * math.sin(ang)))
    poly(c, pts, "#EF4444", a, stroke=8)
    poly(c, pts, "#FACC15", a)
    poly(c, [(x + (px - x) * 0.55, y + (py - y) * 0.55) for px, py in pts], "#FEF08A", a)


def bell(c, x, y, s=1.0, a=1.0, ring=0.0, t=0.0):
    """A gold alarm bell, (x, y) = the middle of its mouth, about 160 wide and 130 tall at s = 1; ring 0..1 shakes it."""
    if a <= 0.01 or s <= 0.01:
        return
    if ring > 0.02:
        for i in range(3):
            u = (t * 1.6 + i / 3.0) % 1.0
            rad = 96 * s + 70 * s * u
            for st_, sw_ in ((-38, 76), (142, 76)):
                c.drawArc(R(x - rad, y - 60 * s - rad, 2 * rad, 2 * rad), st_, sw_, False, P("#FDE68A", 0.75 * ring * a * (1 - u), stroke=6))
    c.save()
    c.translate(x, y - 112 * s)
    c.rotate(13 * ring * math.sin(t * 22))
    c.translate(0, 112 * s)
    c.scale(s, s)
    body = skia.Path()
    body.moveTo(-70, 0)
    body.quadTo(-70, -34, -56, -64)
    body.quadTo(-40, -112, 0, -112)
    body.quadTo(40, -112, 56, -64)
    body.quadTo(70, -34, 70, 0)
    body.close()
    c.drawPath(body, lin_paint(0, -112, 0, 0, ["#FDE68A", "#F59E0B"], None, a))
    c.drawPath(body, P("#78350F", 0.85 * a, stroke=4))
    c.drawRRect(rr(-82, -8, 164, 16, 8), P("#F59E0B", a))
    c.drawRRect(rr(-82, -8, 164, 16, 8), P("#78350F", 0.85 * a, stroke=3))
    c.drawCircle(0, 18, 13, P("#92400E", a))
    c.drawCircle(0, -118, 8, P("#92400E", a))
    c.restore()


def flame(c, x, y, s=1.0, a=1.0, t=0.0):
    """A flame, (x, y) = the middle of its base; about 90 wide and 130 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k, (col, w, h) in enumerate((("#DC2626", 44, 128), ("#FB923C", 32, 98), ("#FDE047", 19, 62))):
        hh = h * (1.0 + 0.09 * math.sin(t * (13 + 4 * k) + k))
        sway = 6 * math.sin(t * 9 + k)
        p = skia.Path()
        p.moveTo(-w, 0)
        p.cubicTo(-w, -hh * 0.45, -w * 0.25 + sway, -hh * 0.62, sway, -hh)
        p.cubicTo(w * 0.25 + sway, -hh * 0.62, w, -hh * 0.45, w, 0)
        p.close()
        c.drawPath(p, P(col, a))
    c.restore()


def magnet(c, x, y, s=1.0, a=1.0, on=0.0, t=0.0, rot=0.0):
    """A horseshoe magnet, (x, y) = the middle of its arch, the legs point down at rot = 0; on 0..1 = how strongly it holds."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if on > 0.01:
        add_glow(c, 0, 36, 120, "#FACC15", 0.5 * on * a * (0.85 + 0.15 * math.sin(t * 12)))
    pts = [(-38, 46), (-38, 0)] + [(38 * math.cos(math.radians(g)), 38 * math.sin(math.radians(g))) for g in range(180, 361, 12)] + [(38, 0), (38, 46)]
    p = path_of(pts)
    c.drawPath(p, P("#0B0B0B", 0.6 * a, stroke=34, cap="butt"))
    c.drawPath(p, P("#DC2626", a, stroke=26, cap="butt"))
    for sg in (-1, 1):
        c.drawRect(R(sg * 38 - 13, 34, 26, 18), P("#E2E8F0", a))
    c.restore()


def key_icon(c, x, y, s=1.0, a=1.0, rot=0.0):
    """A key, (x, y) = the middle of its ring; the shaft points right at rot = 0, about 150 long at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawCircle(0, 0, 26, P("#0B0B0B", 0.5 * a, stroke=17))
    c.drawLine(26, 0, 122, 0, P("#0B0B0B", 0.5 * a, stroke=17))
    c.drawCircle(0, 0, 26, P(GOLD, a, stroke=11))
    c.drawLine(26, 0, 122, 0, P(GOLD, a, stroke=11))
    for dx, ln in ((88, 20), (106, 14), (122, 22)):
        c.drawLine(dx, 0, dx, ln, P(GOLD, a, stroke=10))
    c.restore()


def walker(c, x, y, s=1.0, a=1.0, t=0.0, walk=0.0, face=1, shock=0.0, shirt="#38BDF8"):
    """A simple person, (x, y) = between the feet, about 290 tall at s = 1; face 1 looks right, -1 left; walk 0..1 swings the legs;
    shock 0..1 puts the hands up and opens the eyes and mouth."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    sw = math.sin(t * 9.0) * walk
    for sg in (-1, 1):
        fx = sg * 26 * sw
        c.drawLine(sg * 12, -100, fx, -12, P("#1E293B", a, stroke=22))
        c.drawRRect(rr(fx - 10, -16, 38, 16, 8), P("#0F172A", a))
    c.drawRRect(rr(-32, -214, 64, 122, 24), P(shirt, a))
    for sg in (-1, 1):
        hx_ = sg * (40 + 10 * shock) + 16 * sw * sg * (1 - shock)
        hy_ = lerp(-116, -262, shock)
        c.drawLine(sg * 30, -196, hx_, hy_, P(shirt, a, stroke=18))
        c.drawCircle(hx_, hy_, 11, P("#F2C9A0", a))
    c.drawCircle(0, -250, 34, P("#F2C9A0", a))
    c.drawArc(R(-36, -290, 72, 60), 180, 180, True, P("#3B2A1E", a))
    eye = 7 + 3 * shock
    for ex in (-12, 12):
        c.drawCircle(ex, -250, eye, P("#FFFFFF", a))
        c.drawCircle(ex + 2, -250, 3.4, P("#0B1020", a))
    if shock > 0.3:
        c.drawCircle(0, -229, 7 * shock, P("#7F1D1D", a))
    else:
        c.drawArc(R(-10, -240, 20, 12), 20, 140, False, P("#7F1D1D", a, stroke=3))
    c.restore()


# ---------------------------------------------------------------------------------------------- the door seen from above
def plan_base(c, a=1.0):
    """The floor of the room, the walls and the doorway of the plan view: everything except the door leaf."""
    c.drawRect(R(60, 578, 580, HY - 16 - 578), P("#0B1020", 0.55 * a))
    c.drawRect(R(SX1, HY + 16, 640 - SX1, FLOOR_END - HY - 16), lin_paint(0, HY + 16, 0, FLOOR_END, ["#4A3B2D", "#2E2319"], None, 0.97 * a))
    for i in range(1, 6):
        yy = HY + 16 + i * 48
        c.drawLine(SX1, yy, 640, yy, P("#000000", 0.18 * a, stroke=2))
    c.drawArc(R(HX - LEAF, HY - LEAF, 2 * LEAF, 2 * LEAF), 0, 112, False, P("#FFFFFF", 0.12 * a, stroke=3))
    wall = [(60, HY - 16), (HX, HY - 16), (HX, HY + 16), (SX1, HY + 16), (SX1, FLOOR_END), (SX0, FLOOR_END), (SX0, HY + 16), (60, HY + 16)]
    poly(c, wall, "#64748B", a)
    poly(c, wall, "#CBD5E1", 0.9 * a, stroke=3)
    c.drawRect(R(JX, HY - 16, 640 - JX, 32), P("#64748B", a))
    c.drawRect(R(JX, HY - 16, 640 - JX, 32), P("#CBD5E1", 0.9 * a, stroke=3))
    c.drawRect(R(JX, HY - 6, 14, 12), P("#0B1020", a))                              # the notch the latch snaps into
    c.drawRect(R(JX - 3, HY - 13, 4, 26), P("#E2E8F0", a))                           # the strike plate


def plan_leaf(c, th, a=1.0, glowc=0.0, col="#B7794A"):
    """The door leaf at th degrees with the closer box on its swing side and the latch bolt at its free end."""
    c.save()
    c.translate(HX, HY)
    c.rotate(th)
    c.drawRRect(rr(0, -8, LEAF, 16, 4), P(col, a))
    c.drawRRect(rr(0, -8, LEAF, 16, 4), P("#3B2410", 0.9 * a, stroke=3))
    c.drawLine(8, -3, LEAF - 8, -3, P("#E0A878", 0.5 * a, stroke=2))
    if glowc > 0.01:
        c.drawRRect(rr(16, 4, 112, 36, 12), P("#FBBF24", 0.6 * glowc * a, blur=9))
    c.drawRRect(rr(24, 8, 96, 20, 6), P("#94A3B8", a))
    c.drawRRect(rr(24, 8, 96, 20, 6), P("#E2E8F0", 0.9 * a, stroke=2.5))
    c.drawRRect(rr(LEAF - 2, -4, 12, 8, 2), P("#E2E8F0", a))
    c.restore()
    c.drawCircle(HX, HY, 9, P("#CBD5E1", a))
    c.drawCircle(HX, HY, 9, P("#0B1020", 0.8 * a, stroke=2.5))


def plan_push(c, th, k, a=1.0, col=GOLD):
    """An arrow that pushes the leaf open; it follows the leaf."""
    if k <= 0.01:
        return
    ang = math.radians(th)
    nx, ny = -math.sin(ang), math.cos(ang)
    mx, my = HX + 170 * math.cos(ang), HY + 170 * math.sin(ang)
    fx, fy = mx - nx * 14, my - ny * 14
    arrow(c, fx - nx * 100, fy - ny * 100, fx, fy, col, a * clamp(k), w=11, head=32)


def latch_inset(c, cx, cy, r, th, a=1.0, t=0.0, click=-1.0):
    """A round magnifier on the latch: the plan view around the strike at 2.6 times; click >= 0 = seconds since the latch snapped in."""
    if a <= 0.01:
        return
    z = 2.6
    c.drawCircle(cx, cy, r + 8, P("#0B1020", 0.92 * a))
    c.save()
    pth = skia.Path()
    pth.addCircle(cx, cy, r)
    c.clipPath(pth, doAntiAlias=True)
    c.translate(cx, cy)
    c.scale(z, z)
    c.translate(-(JX + 6), -HY)
    c.drawRect(R(JX - 80, HY - 60, 200, 60), P("#0B1020", a))
    c.drawRect(R(JX - 80, HY, 200, 80), P("#3A2C22", a))
    c.drawRect(R(JX, HY - 16, 120, 32), P("#64748B", a))
    c.drawRect(R(JX, HY - 16, 120, 32), P("#CBD5E1", 0.9 * a, stroke=1.5))
    c.drawRect(R(JX, HY - 6, 14, 12), P("#0B1020", a))
    c.drawRect(R(JX - 3, HY - 13, 4, 26), P("#E2E8F0", a))
    c.save()
    c.translate(HX, HY)
    c.rotate(th)
    c.drawRRect(rr(0, -8, LEAF, 16, 4), P("#B7794A", a))
    c.drawRRect(rr(0, -8, LEAF, 16, 4), P("#3B2410", 0.9 * a, stroke=1.5))
    c.drawRRect(rr(LEAF - 2, -4, 12, 8, 2), P("#E2E8F0", a))
    c.restore()
    if 0 <= click < 0.6:
        add_glow(c, JX + 6, HY, 40, "#FEF08A", 0.9 * (1 - click / 0.6) * a)
    c.restore()
    c.drawCircle(cx, cy, r, P("#CBD5E1", a, stroke=6))
    c.drawLine(cx - r * 0.7, cy + r * 0.7, cx - r * 1.05, cy + r * 1.05, P("#CBD5E1", a, stroke=12))


def closer_cut(c, x, y, s=1.0, a=1.0, t=0.0, u=0.0, oil=0.0, flow=0.0, fdir=1, cap=False, latchv=0.0, zone=0.0, hot=1.0, hi=None):
    """The closer cut open, (x, y) = its middle, 700 wide and 230 tall at s = 1.  u 0..1 = how far the door is open (the piston slides
    right and squeezes the spring), oil 0..1 = the oil that fills it, flow 0..1 = oil squeezing through the piston's holes (fdir 1: to
    the right, -1: to the left), cap = the third, capped hole (the latching valve; latchv = how far it is open), zone 0..1 = the
    backcheck narrowing near the open end, hot = how orange the spring turns when squeezed, hi = a part to light up."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-350, -115, 700, 230, 28), lin_paint(0, -115, 0, 115, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-350, -115, 700, 230, 28), P("#CBD5E1", 0.85 * a, stroke=4))
    cav = rr(-330, -95, 660, 190, 18)
    c.drawRRect(cav, P("#0B1220", 0.96 * a))
    c.save()
    c.clipRRect(cav, doAntiAlias=True)
    px = lerp(-150.0, 150.0, clamp(u))
    if oil > 0.01:
        c.drawRect(R(-330, -95, 660, 190), P(OIL, 0.30 * oil * a))
        for i in range(7):
            dx = ((i * 97 + t * 14) % 640) - 320
            dy = -70 + (i * 53) % 150
            c.drawCircle(dx, dy, 3.5, P("#FDE68A", 0.35 * oil * a))
    pulse = 0.65 + 0.35 * math.sin(t * 8)
    if hi == "spring":
        add_glow(c, 235, 0, 190, GOLD, 0.40 * pulse * a)
    elif hi == "piston":
        add_glow(c, px, 0, 120, GOLD, 0.45 * pulse * a)
    elif hi == "holes":
        for hy in (-56, 56):
            add_glow(c, px, hy, 70, GOLD, 0.55 * pulse * a)
    elif hi == "latchv":
        add_glow(c, px, 0, 80, GOLD, 0.6 * pulse * a)
    elif hi == "oil":
        c.drawRect(R(-330, -95, 660, 190), P(OIL, 0.22 * pulse * a))
    c.drawRRect(rr(px - 330, 70, 312, 16, 3), P("#94A3B8", a))                       # the rack that the pinion pushes
    for k in range(11):
        c.drawRect(R(px - 42 - 28 * k, 62, 12, 9), P("#CBD5E1", a))
    c.save()
    c.translate(-235, 38)
    c.rotate(px / 40.0 * 57.2958)
    c.drawCircle(0, 0, 40, P("#CBD5E1", a))
    for k in range(12):
        c.save()
        c.rotate(k * 30)
        c.drawRect(R(-6, -49, 12, 11), P("#CBD5E1", a))
        c.restore()
    c.drawCircle(0, 0, 14, P("#475569", a))
    c.drawLine(0, 0, 0, -30, P("#475569", a, stroke=6))
    c.restore()
    coil_h(c, px + 18, 322, 0, h=118, turns=9, a=a, col=mix("#CBD5E1", "#FB923C", clamp(u * hot)), w=10)
    c.drawRRect(rr(px - 16, -92, 32, 184, 6), lin_paint(px - 16, 0, px + 16, 0, ["#E2E8F0", "#64748B"], None, a))
    c.drawRRect(rr(px - 16, -92, 32, 184, 6), P("#0F172A", 0.8 * a, stroke=3))
    for hy in (-56, 56):
        c.drawCircle(px, hy, 6.5, P("#0B1220", a))
    if cap:
        c.drawCircle(px, 0, 8.5, P("#0B1220", a))
        c.drawRRect(rr(px - 12, -12 - 30 * clamp(latchv), 24, 24, 6), P(GOLD, a))
    if zone > 0.01:
        for sg in (-1, 1):
            poly(c, [(60, sg * 95), (175, sg * 95), (175, sg * 62)], ORG, 0.9 * zone * a)
    if flow > 0.02:
        holes = [-56, 56] + ([0] if cap and latchv > 0.3 else [])
        for hy in holes:
            for i in range(5):
                uu = (t * 0.7 * (1.5 if hy == 0 else 1.0) + i / 5.0 + (0.13 if hy > 0 else 0.0)) % 1.0
                c.drawCircle(px + fdir * (-74 + 148 * uu), hy + 2 * math.sin(uu * 12 + i), 4.2, P("#FEF3C7", flow * a * math.sin(math.pi * uu)))
    c.restore()
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class DoorCloser(Room5, Mix, EpisodeV2):
    BUILD_NO = 174
    LOOK = 3
    FIRST_SET = "stage"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "DOOR CLOSER", "ar_sa": "ذراع الباب"}
    EMPH = {"en": ["DOOR", "SHUT", "SLAM", "SPRING", "PUSH", "FAST", "PISTON", "OIL", "HOLES", "SLOWLY", "BRAKE", "LATCH", "CLICKS", "VALVE",
                   "SPEED", "THROW", "WALL", "BACKCHECK", "SOFTLY", "MAGNET", "ALARM", "SMOKE", "KEYS", "FOLLOW", "TUBE", "CONGRATS",
                   "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الباب", "يقفل", "يخبط", "نابض", "دفعتك", "بسرعة", "مكبس", "الزيت", "فتحات", "ببطء", "الفرامل",
                                                    "القفل", "صمام", "سرعة", "بقوة", "الجدار", "الجهاز", "بهدوء", "مغناطيس", "الإنذار", "الدخان",
                                                    "المفاتيح", "تابعنا", "لمبة", "مبروك", "بنفسك"]]}
    KEYS = {"ar_sa": {
        ("hook", "DOOR"): "الباب", ("hook", "SHUT"): "يقفل", ("hook", "SLAM"): "يخبط",
        ("break1", "PEOPLE"): "الناس", ("break1", "OPEN"): "يفتحون", ("break1", "SHUT"): "يقفلونها", ("break1", "SLAM"): "خبطة",
        ("fix1", "SPRING"): "نابض", ("fix1", "OPENING"): "تفتح", ("fix1", "STORES"): "يخزن", ("fix1", "PULLS"): "يسحبه", ("fix1", "SHUT"): "يقفله",
        ("break2", "ALONE"): "لحاله", ("break2", "FAST"): "بسرعة", ("break2", "SLAM"): "يخبط",
        ("fix2", "PISTON"): "مكبس", ("fix2", "OIL"): "الزيت", ("fix2", "HOLES"): "فتحات", ("fix2", "SLOWLY"): "ببطء", ("fix2", "BRAKE"): "الفرامل",
        ("break3", "SLOW"): "البطيء", ("break3", "STOP"): "يوقف", ("break3", "LATCH"): "القفل", ("break3", "CLICKS"): "دفعة",
        ("fix3", "LAST"): "آخر", ("fix3", "VALVE"): "صمام", ("fix3", "SPEED"): "سرعة",
        ("break4", "THROW"): "بقوة", ("break4", "SWINGS"): "يضرب", ("break4", "WALL"): "الجدار",
        ("fix4", "BACKCHECK"): "الجهاز", ("fix4", "SLOWS"): "يبطئ", ("fix4", "STOPS"): "يوقف", ("fix4", "SOFTLY"): "بهدوء",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "TUBE"): "لمبة",
        ("reveal", "SPRING"): "نابض", ("reveal", "PULLS"): "يسحبه", ("reveal", "OIL"): "زيت", ("reveal", "SLOWS"): "يبطئه",
        ("stat", "MAGNET"): "مغناطيس", ("stat", "ALARM"): "الإنذار", ("stat", "LETS"): "يترك", ("stat", "SMOKE"): "الدخان",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "CLOSES"): "يقفل", ("tag", "KEYS"): "المفاتيح"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a fluorescent tube"),
                   "stat": [("MAGNET", "HOLDS A FIRE DOOR OPEN"), ("ALARM", "MAGNET LETS GO, DOOR SHUTS")],
                   "L": {"name": "DOOR CLOSER", "hookc": "A DOOR THAT SHUTS ITSELF", "openc": "PEOPLE LEAVE DOORS OPEN",
                         "howc": "HOW DOES IT SHUT WITHOUT A SLAM?",
                         "springc": "FIRST: A SPRING", "storec": "OPENING THE DOOR STORES YOUR PUSH", "pullc": "THE SPRING PULLS IT SHUT",
                         "alonec": "A SPRING ALONE IS TOO FAST", "slamc": "THE DOOR SLAMS",
                         "pistc": "A PISTON PUSHES OIL", "holec": "THROUGH SMALL HOLES, SLOWLY", "brakec": "THE OIL WORKS LIKE A BRAKE",
                         "slowc": "A SLOW DOOR CAN STOP SHORT", "latchc": "THE LATCH NEVER CLICKS",
                         "lastc": "THE LAST FEW DEGREES GET A VALVE", "speedc": "THEIR OWN VALVE AND SPEED", "finc": "THE DOOR FINISHES THE JOB",
                         "throwc": "SOMEONE THROWS IT OPEN", "wallc": "IT SWINGS INTO THE WALL",
                         "backc": "A BACKCHECK SLOWS THE OPENING", "softc": "THE DOOR STOPS SOFTLY",
                         "rv1": "A SPRING PULLS", "rv2": "OIL SLOWS IT DOWN",
                         "tag1": "IT SHUTS CALMLY", "tag2": "RIGHT AFTER YOU REMEMBER THE KEYS",
                         "u_spring": "SPRING", "u_piston": "PISTON", "u_holes": "SMALL HOLES", "u_oil": "OIL", "u_nooil": "NO OIL",
                         "u_valve": "LATCH VALVE", "u_back": "BACKCHECK", "u_bang": "BANG!", "u_click": "CLICK!", "u_noclick": "NO CLICK",
                         "u_soft": "SOFT STOP", "u_magnet": "MAGNET", "u_alarm": "ALARM", "u_keys": "KEYS INSIDE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: لمبة الفلورسنت"),
                      "stat": [("مغناطيس", "يمسك باب الحريق مفتوح"), ("الإنذار", "المغناطيس يترك والباب يقفل")],
                      "L": {"name": "ذراع الباب", "hookc": "باب يقفل نفسه", "openc": "الناس يفتحون وما يقفلون",
                            "howc": "كيف يقفل بدون خبطة؟",
                            "springc": "أول شي: نابض", "storec": "فتح الباب يخزّن دفعتك", "pullc": "النابض يسحبه ويقفله",
                            "alonec": "النابض لحاله سريع", "slamc": "والباب يخبط",
                            "pistc": "مكبس يدفع الزيت", "holec": "من فتحات صغيرة وببطء", "brakec": "الزيت مثل الفرامل",
                            "slowc": "الباب البطيء يوقف قبل ما يقفل", "latchc": "القفل يحتاج دفعة",
                            "lastc": "آخر درجات: صمام خاص", "speedc": "وسرعة خاصة", "finc": "والباب يكمّل قفله",
                            "throwc": "واحد يفتحه بقوة", "wallc": "والباب يضرب الجدار",
                            "backc": "الجهاز يبطّئ الفتح", "softc": "والباب يوقف بهدوء",
                            "rv1": "النابض يسحب", "rv2": "والزيت يبطّئ",
                            "tag1": "يقفل بهدوء", "tag2": "بعد ما تتذكر المفاتيح",
                            "u_spring": "نابض", "u_piston": "مكبس", "u_holes": "فتحات صغيرة", "u_oil": "زيت", "u_nooil": "بدون زيت",
                            "u_valve": "صمام القفل", "u_back": "كابح الفتح", "u_bang": "خبطة!", "u_click": "طق!", "u_noclick": "بدون طق",
                            "u_soft": "توقف ناعم", "u_magnet": "مغناطيس", "u_alarm": "إنذار", "u_keys": "المفاتيح جوّا"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "door0": ("hook", "DOOR", 0.1), "shut0": ("hook", "SHUT", 0.4), "slam0": ("hook", "SLAM", 0.85),
            "peop1": ("break1", "PEOPLE", 0.1), "open1": ("break1", "OPEN", 0.3), "shut1": ("break1", "SHUT", 0.62), "slam1": ("break1", "SLAM", 0.92),
            "spring1": ("fix1", "SPRING", 0.15), "open1b": ("fix1", "OPENING", 0.35), "stores1": ("fix1", "STORES", 0.55),
            "pulls1": ("fix1", "PULLS", 0.8), "shut1b": ("fix1", "SHUT", 0.95),
            "alone2": ("break2", "ALONE", 0.4), "fast2": ("break2", "FAST", 0.65), "slam2": ("break2", "SLAM", 0.92),
            "piston2": ("fix2", "PISTON", 0.12), "oil2": ("fix2", "OIL", 0.3), "holes2": ("fix2", "HOLES", 0.5), "slowly2": ("fix2", "SLOWLY", 0.7),
            "brake2": ("fix2", "BRAKE", 0.92),
            "slow3": ("break3", "SLOW", 0.2), "stop3": ("break3", "STOP", 0.45), "latch3": ("break3", "LATCH", 0.8), "clicks3": ("break3", "CLICKS", 0.95),
            "last3": ("fix3", "LAST", 0.25), "valve3": ("fix3", "VALVE", 0.5), "speed3": ("fix3", "SPEED", 0.7),
            "throw4": ("break4", "THROW", 0.35), "swings4": ("break4", "SWINGS", 0.65), "wall4": ("break4", "WALL", 0.92),
            "bchk4": ("fix4", "BACKCHECK", 0.2), "slows4": ("fix4", "SLOWS", 0.4), "stops4": ("fix4", "STOPS", 0.75), "soft4": ("fix4", "SOFTLY", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "tube": ("cta", "TUBE", 0.9),
            "spring9": ("reveal", "SPRING", 0.45), "pulls9": ("reveal", "PULLS", 0.6), "oil9": ("reveal", "OIL", 0.8), "slows9": ("reveal", "SLOWS", 0.92),
            "mag12": ("stat", "MAGNET", 0.1), "alarm12": ("stat", "ALARM", 0.4), "lets12": ("stat", "LETS", 0.6), "smoke12": ("stat", "SMOKE", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "calm14": ("tag", "CLOSES", 0.3), "keys14": ("tag", "KEYS", 0.9)}
        self.anchors(spec)
        chain(T, ["door0", "shut0", "slam0"], 0.4)
        chain(T, ["peop1", "open1", "shut1", "slam1"], 0.4)
        chain(T, ["spring1", "open1b", "stores1", "pulls1", "shut1b"], 0.4)
        chain(T, ["alone2", "fast2", "slam2"], 0.5)
        chain(T, ["piston2", "oil2", "holes2", "slowly2", "brake2"], 0.4)
        chain(T, ["slow3", "stop3", "latch3", "clicks3"], 0.4)
        chain(T, ["last3", "valve3", "speed3"], 0.5)
        chain(T, ["throw4", "swings4", "wall4"], 0.4)
        chain(T, ["bchk4", "slows4", "stops4", "soft4"], 0.4)
        chain(T, ["spring9", "pulls9", "oil9", "slows9"], 0.4)
        chain(T, ["mag12", "alarm12", "lets12", "smoke12"], 0.5)
        chain(T, ["calm14", "keys14"], 0.6)
        T["fix1end"] = min(T["shut1b"] + 1.4, s("break2") - 0.5)
        T["bang2"] = max(T["slam2"], T["fast2"] + 0.5)
        T["fix2end"] = min(T["brake2"] + 1.6, s("break3") - 0.5)
        T["click3"] = T["speed3"] + 0.85
        T["fix3end"] = min(T["click3"] + 1.3, s("break4") - 0.5)
        T["fix4end"] = min(T["soft4"] + 1.2, e("fix4") - 0.2)
        T["s1"] = max(T["mag12"], s("stat") + 0.9)
        T["s2"] = max(T["lets12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "stage", 1), ("fix1", "spring", -1), ("break2", "slam", 1), ("break3", "stop", -1), ("break4", "wall", 1),
                           ("fix4", "back", -1), ("cta", "stage", 1), ("reveal", "spring", -1), ("stat", "stat", 1), ("closer", "spring", -1),
                           ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["slam1"], T["fix1end"]), (T["bang2"], T["fix2end"]), (T["clicks3"], T["fix3end"]), (T["wall4"], T["fix4end"])]
        self.shakes = [(T["slam1"] - 0.1, 0.3, 5), (T["fix1end"], 0.3, 4), (T["bang2"] - 0.05, 0.4, 8), (T["fix2end"], 0.3, 4),
                       (T["clicks3"] - 0.1, 0.3, 5), (T["click3"], 0.3, 4), (T["wall4"] - 0.05, 0.4, 9), (T["fix4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["keys14"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ what the door and the closer are doing at time t
    def _state(self, ph, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        st = {"th": 0.0, "oil": 0.0, "flow": 0.0, "fdir": 1, "cap": False, "latchv": 0.0, "zone": 0.0, "hi": None, "push": 0.0,
              "inset": 0.0, "click": -1.0, "arc": 0.0, "glowc": 0.0, "tb": -1.0, "bpos": (0, 0), "crack": 0.0, "gap": 0.0, "lab": []}
        if ph == "fix1":
            t0 = T["open1b"] - 0.1
            t1 = max(T["stores1"] + 0.3, t0 + 0.9)
            t2 = max(T["pulls1"], t1 + 0.2)
            t3 = max(T["fix1end"] - 0.1, t2 + 1.3)
            st["th"] = kf(t, [(t0, 0.0), (t1, THMAX, e_io), (t2, THMAX), (t3, 0.0, e_io)])
            st["push"] = bump(t, t0, t1)
            st["hi"] = "spring" if T["spring1"] <= t < T["stores1"] + 0.8 else None
            st["glowc"] = 0.0
        elif ph == "break2":
            tf, tb = T["fast2"], T["bang2"]
            th = kf(t, [(tf, THMAX), (tb, 0.0, e_in)])
            if t > tb:
                d = t - tb
                th = 9.0 * math.exp(-d * 5.5) * abs(math.sin(d * 13.0))
            st["th"] = th
            st["hi"] = "spring" if T["alone2"] <= t < tf else None
            st["tb"] = t - tb if t >= tb else -1.0
            st["bpos"] = (JX - 4, HY + 26)
        elif ph == "fix2":
            to0 = s("fix2") + 0.05
            to1 = to0 + 0.85
            tc0 = max(T["holes2"] - 0.1, to1 + 0.2)
            tc1 = max(T["fix2end"] - 0.15, tc0 + 2.5)
            st["th"] = kf(t, [(to0, 0.0), (to1, THMAX, e_out), (tc0, THMAX), (tc1, 0.0, e_soft)])
            st["oil"] = prog(t, T["oil2"] - 0.1, T["oil2"] + 0.6)
            st["flow"] = prog(t, tc0, tc0 + 0.3) * (1 - prog(t, tc1 - 0.3, tc1))
            st["push"] = bump(t, to0, to1)
            st["hi"] = ("piston" if T["piston2"] <= t < T["oil2"] else "oil" if T["oil2"] <= t < T["holes2"]
                        else "holes" if T["holes2"] <= t < T["brake2"] else None)
        elif ph == "break3":
            t0 = s("break3") + 0.1
            ts = max(T["stop3"], t0 + 1.2)
            th = kf(t, [(t0, 30.0), (ts, 6.0, e_out)])
            if t > ts:
                th += 0.35 * math.sin((t - ts) * 9.0) * math.exp(-(t - ts) * 1.2)
            st["th"] = th
            st["oil"] = 1.0
            st["flow"] = 0.4 * (1 - prog(t, ts - 0.4, ts))
            st["inset"] = prog(t, T["latch3"] - 0.1, T["latch3"] + 0.4)
        elif ph == "fix3":
            ts, tc = T["speed3"], T["click3"]
            st["th"] = kf(t, [(ts, 6.0), (tc, 0.0, e_in)])
            st["oil"] = 1.0
            st["cap"] = True
            st["latchv"] = prog(t, ts - 0.1, ts + 0.35)
            st["flow"] = prog(t, ts, ts + 0.2) * (1 - prog(t, tc + 0.2, tc + 0.5))
            st["arc"] = prog(t, T["last3"] - 0.1, T["last3"] + 0.4) * (1 - prog(t, tc + 0.5, tc + 0.9))
            st["hi"] = "latchv" if T["valve3"] <= t < ts + 0.5 else None
            st["inset"] = 1.0
            st["click"] = t - tc if t >= tc else -1.0
        elif ph == "break4":
            t0 = T["throw4"] - 0.2
            tw = max(T["wall4"], t0 + 0.9)
            th = kf(t, [(t0, 0.0), (tw, HIT, e_in)])
            if t > tw:
                d = t - tw
                th = HIT - 7.0 * math.exp(-d * 5.0) * abs(math.sin(d * 12.0))
            st["th"] = th
            st["oil"] = 1.0
            st["cap"] = True
            st["push"] = bump(t, t0, t0 + 0.8)
            st["tb"] = t - tw if t >= tw else -1.0
            st["bpos"] = (126, 880)
            st["crack"] = prog(t, tw + 0.05, tw + 0.35)
        elif ph == "fix4":
            a0 = s("fix4") + 0.05
            ta = max(T["stops4"], a0 + 2.2)
            st["th"] = kf(t, [(a0, 0.0), (ta, 84.0, e_out4)])
            st["oil"] = 1.0
            st["cap"] = True
            st["zone"] = prog(t, T["bchk4"] - 0.1, T["bchk4"] + 0.4)
            st["fdir"] = -1
            st["flow"] = prog(t, a0 + 0.15, a0 + 0.45) * (1 - prog(t, ta + 0.1, ta + 0.5))
            st["push"] = bump(t, a0, a0 + 0.8)
            st["gap"] = prog(t, T["soft4"] - 0.1, T["soft4"] + 0.4)
            st["hi"] = "oil" if T["bchk4"] <= t < T["slows4"] else None
        elif ph == "reveal":
            b0 = s("reveal")
            t1 = max(T["spring9"] - 0.1, b0 + 1.1)
            t2 = max(e("reveal") - 0.1, t1 + 1.5)
            f = lambda tt: kf(tt, [(b0 + 0.05, 0.0), (b0 + 0.9, THMAX, e_out), (t1, THMAX), (t2, 0.0, e_soft)])
            st["th"] = f(t)
            st["oil"] = 1.0
            st["cap"] = True
            st["flow"] = 1.0 if f(t + 0.05) < f(t) - 0.01 else 0.0
            st["push"] = bump(t, b0 + 0.05, b0 + 0.9)
            st["hi"] = "spring" if T["spring9"] <= t < T["oil9"] else "oil" if t >= T["oil9"] else None
        else:                                                                    # closer: the finished build, opening and closing
            L = 2.8
            off = 0.7 * L - 0.55 * (e("closer") - s("closer"))
            f = lambda tt: THMAX * (0.5 - 0.5 * math.cos(2 * math.pi * ((tt - s("closer") + off) / L)))
            st["th"] = f(t)
            st["oil"] = 1.0
            st["cap"] = True
            st["flow"] = 1.0 if f(t + 0.05) < f(t) - 0.01 else 0.0
        return st

    # ------------------------------------------------------------------ the door from above and the closer cut open
    def _mech(self, c, t, ph):
        T, s, e = self.T, self.tl.s, self.tl.e
        st = self._state(ph, t)
        th = st["th"]
        first = ph in ("fix1", "break2", "break3", "break4", "fix4", "reveal", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        c.save()
        c.translate(150, 0)                                                      # the plan view sits over the middle of the cut
        plan_base(c, a)
        if st["crack"] > 0.02:                                                   # cracks where the leaf hit the wall
            c.drawPath(path_of([(108, 842), (116, 860), (103, 872), (113, 892), (106, 908)]), P("#0B0B0B", 0.8 * st["crack"], stroke=3.5))
        if st["arc"] > 0.02:                                                     # the last few degrees
            rad = LEAF - 6
            c.drawArc(R(HX - rad, HY - rad, 2 * rad, 2 * rad), 0, 12, True, P(GOLD, 0.30 * st["arc"] * a))
            c.drawArc(R(HX - rad, HY - rad, 2 * rad, 2 * rad), 0, 12, False, P(GOLD, 0.95 * st["arc"] * a, stroke=7))
        pg = 0.6 + 0.4 * math.sin(t * 8)
        plan_leaf(c, th, a, glowc=0.0)
        plan_push(c, th, st["push"], a)
        if st["gap"] > 0.02:                                                     # the soft stop: a gap that stays between leaf and wall
            ang = math.radians(th)
            tipx, tipy = HX + LEAF * math.cos(ang), HY + LEAF * math.sin(ang)
            yy = min(tipy + 6, FLOOR_END - 4)
            arrow(c, tipx - 8, yy, SX1 + 4, yy, GL, 0.95 * st["gap"], w=8, head=22)
            arrow(c, SX1 + 4, yy, tipx - 8, yy, GL, 0.95 * st["gap"], w=8, head=22)
        if st["tb"] >= 0:                                                        # the bang
            tb = st["tb"]
            r = 80 * e_out(prog(tb, 0.0, 0.16)) * (1 - 0.5 * prog(tb, 0.3, 0.7))
            burst(c, st["bpos"][0], st["bpos"][1], r, a=clamp(1 - prog(tb, 0.45, 0.8)), rot=tb * 40)
            kb = e_back(prog(tb, 0.05, 0.4)) * (1 - prog(tb, 0.9, 1.3))
            bx, by = (590, 770) if ph == "break2" else (350, 880)
            self.say(c, "u_bang", bx, by, 70 * clamp(kb), "#FCA5A5", a=clamp(kb * 1.5))
        c.restore()
        if st["inset"] > 0.01:
            ki = e_back(clamp(st["inset"]))
            latch_inset(c, 885, 745, 108 * min(1.0, ki), th, a=clamp(st["inset"] * 1.5), t=t, click=st["click"])
            if ph == "break3" and t >= T["clicks3"]:
                xmark(c, 885, 745, clamp(e_back(prog(t, T["clicks3"], T["clicks3"] + 0.35))), 1.0, size=70, lw=20)
                self.say(c, "u_noclick", 885, 895, 32, "#FCA5A5", a=clamp(prog(t, T["clicks3"], T["clicks3"] + 0.3)))
            if st["click"] >= 0:
                kc = e_back(prog(st["click"], 0.0, 0.35))
                self.say(c, "u_click", 885, 895, 42 * clamp(kc), "#FEF08A", a=clamp(kc * 1.5))
                check_mark(c, 985, 640, clamp(e_back(prog(st["click"], 0.2, 0.55))), 1.0, size=30, lw=12)
        u = th / 90.0
        closer_cut(c, CUT[0], CUT[1], CUT[2] * k, a, t=t, u=u, oil=st["oil"], flow=st["flow"], fdir=st["fdir"], cap=st["cap"], latchv=st["latchv"],
                   zone=st["zone"], hi=st["hi"])
        # labels above the cut
        px_s = CUT[0] + CUT[2] * lerp(-150.0, 150.0, clamp(u))
        yl = 944

        def lab_(key, x, col, t0, t1=1e9, size=34):
            ka = prog(t, t0 - 0.05, t0 + 0.3) * (1 - prog(t, t1 - 0.3, t1))
            if ka > 0.01:
                self.say(c, key, x, yl, size * (0.6 + 0.4 * ka), col, a=clamp(ka * 1.4))

        x_spring = CUT[0] + CUT[2] * 235
        x_oil = CUT[0] + CUT[2] * -190
        if ph == "fix1":
            lab_("u_spring", x_spring, GOLD, T["spring1"])
        elif ph == "break2":
            lab_("u_spring", x_spring, GOLD, s("break2"))
            lab_("u_nooil", x_oil, "#FCA5A5", T["alone2"])
        elif ph == "fix2":
            lab_("u_piston", px_s, GOLD, T["piston2"], T["holes2"])
            lab_("u_holes", px_s, GOLD, T["holes2"])
            lab_("u_oil", x_oil, OIL, T["oil2"])
        elif ph == "break3":
            lab_("u_oil", x_oil, OIL, s("break3"))
        elif ph == "fix3":
            lab_("u_valve", px_s, GOLD, T["valve3"])
        elif ph == "fix4":
            lab_("u_back", CUT[0] + CUT[2] * 115, ORG, T["bchk4"])
            if st["gap"] > 0.02:
                self.say(c, "u_soft", 335, yl, 34, GL, a=clamp(st["gap"] * 1.4))
        elif ph == "reveal":
            lab_("u_spring", x_spring, GOLD, T["spring9"], T["oil9"] + 0.5)
            lab_("u_oil", x_oil, OIL, T["oil9"])
        elif ph == "closer":
            for dx, dy, ss_, ph_ in ((-440, -170, 1.0, 0.0), (430, -190, 0.8, 1.7), (-410, 150, 0.7, 3.1), (440, 130, 0.9, 2.2)):
                star4(c, 540 + dx, 790 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    # ------------------------------------------------------------------ set: stage (hook, break1, cta)
    def draw_stage(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "cta"))
        self._room(c, t)
        self._clip(c)
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.1, s("hook") + 0.4))
            th = kf(t, [(s("hook") + 0.2, 55.0), (T["slam0"] + 0.35, 0.0, e_out)])
            door_front(c, 540, CY - 4, 1.1 * k, a=clamp(k * 1.5), ang=th, arm=True)
            kb = e_back(prog(t, T["shut0"] - 0.1, T["shut0"] + 0.35))
            self.say(c, "u_bang", 880, 800, 84 * clamp(kb), "#FCA5A5", a=clamp(kb * 1.5))
            kx = e_back(prog(t, T["slam0"] - 0.1, T["slam0"] + 0.35))
            xmark(c, 880, 770, clamp(kx), 1.0, size=76, lw=20)
            ks = prog(t, T["slam0"] + 0.25, T["slam0"] + 0.6)
            if 0 < ks < 1:
                star4(c, 690, 820, 1.2 * math.sin(math.pi * ks), 0.95)
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4))
            door_front(c, 400, CY - 4, 1.0 * k, a=clamp(k * 1.5), ang=58.0, arm=True)
            kw = prog(t, T["peop1"] - 0.3, T["shut1"] + 0.4)
            walker(c, lerp(470, 930, kw), CY - 4, 0.9 * k, a=clamp(k * 1.5), t=t, walk=1.0 if 0.0 < kw < 1.0 else 0.0, face=1)
            self.q(c, t, T["slam1"], 400, 760, 170)
        else:                                                                    # cta: a fluorescent tube is next
            k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
            g = prog(t, T["tube"] - 0.1, T["tube"] + 0.35)
            tube_icon(c, 540, 850, 1.5 * k, a=clamp(k * 1.5), t=t, glow=g, ang=-6)
            for i in range(3):
                u = prog(t, T["tube"] - 0.1 + 0.28 * i, T["tube"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 850, lerp(120, 420, e_out(u)), P("#E0F2FE", 0.8 * (1 - u), stroke=6))
        self._end(c)

    def ui_stage(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("openc", s("break1") + 0.1, ORG, 42), ("howc", T["shut1"] - 0.2, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["slam1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["slam1"], 1.0)

    # ------------------------------------------------------------------ sets: spring, slam, stop, wall, back (the door + the closer)
    def _set(self, c, t, allowed, wall=("#1F3B2E", "#10241B")):
        ph = self._begin(c, t, self.phase(t), allowed)
        self._room(c, t, floor=False, wall=wall)
        self._clip(c)
        self._mech(c, t, ph)
        self._end(c)

    def draw_spring(self, c, t):
        self._set(c, t, ("fix1", "reveal", "closer"))

    def draw_slam(self, c, t):
        self._set(c, t, ("break2", "fix2"))

    def draw_stop(self, c, t):
        self._set(c, t, ("break3", "fix3"))

    def draw_wall(self, c, t):
        self._set(c, t, ("break4",))

    def draw_back(self, c, t):
        self._set(c, t, ("fix4",))

    def ui_spring(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("springc", s("fix1") + 0.1, CYAN, 46), ("storec", T["open1b"] - 0.3, GOLD, 40), ("pullc", T["pulls1"] - 0.3, GOOD, 42)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46), ("rv2", T["oil9"] - 0.25, GOLD, 46)], s("stat") - 0.1)
            self.badge("check", T["slows9"] + 0.9, s("stat") - 0.2, x=950, y=520)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    def ui_slam(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("alonec", s("break2") + 0.1, CYAN, 44), ("slamc", T["fast2"] - 0.2, WARN, 48)], s("fix2") - 0.1)
            self.badge("alert", T["bang2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["bang2"], 1.0)
        else:
            self.seq([("pistc", s("fix2") + 0.1, CYAN, 44), ("holec", T["holes2"] - 0.3, GOLD, 42), ("brakec", T["brake2"] - 0.3, GOOD, 46)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    def ui_stop(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("slowc", s("break3") + 0.1, CYAN, 42), ("latchc", T["latch3"] - 0.2, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["clicks3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["clicks3"], 1.0)
        else:
            self.seq([("lastc", s("fix3") + 0.1, CYAN, 40), ("speedc", T["speed3"] - 0.3, GOLD, 44), ("finc", T["click3"] - 0.1, GOOD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    def ui_wall(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("throwc", s("break4") + 0.1, CYAN, 44), ("wallc", T["swings4"] - 0.2, WARN, 46)], s("fix4") - 0.1)
        self.badge("alert", T["wall4"], s("fix4") - 0.2, x=950, y=520)
        self.red(T["wall4"], 1.0)

    def ui_back(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("backc", s("fix4") + 0.1, CYAN, 42), ("softc", T["stops4"] - 0.3, GOOD, 46)], s("cta") - 0.12)
        self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (a fire door held open by a magnet)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        tl_, ta_ = T["lets12"], T["alarm12"]
        th = kf(t, [(tl_ + 0.1, HIT), (tl_ + 2.5, 0.0, e_soft)])
        held = 1.0 - prog(t, ta_ + 0.1, tl_ + 0.05)                               # the magnet weakens when the power is cut
        px_ = lambda x: 60 + 1.3 * (x - 60)
        py_ = lambda y: 600 + 1.3 * (y - 600)
        c.save()
        c.translate(60, 600)
        c.scale(1.3, 1.3)
        c.translate(-60, -600)
        plan_base(c, a)
        plan_leaf(c, th, a)
        c.drawRRect(rr(SX1 - 2, 856, 34, 50, 6), P("#475569", a))                 # the magnet's box on the wall
        c.drawRRect(rr(SX1 - 2, 856, 34, 50, 6), P("#CBD5E1", 0.9 * a, stroke=3))
        c.restore()
        magnet(c, px_(SX1 + 16), py_(881), 0.62 * k, a, on=held, t=t, rot=-90)
        # the wire: power from the alarm box holds the magnet; the alarm cuts it
        wire = [(905, 880), (905, 1090), (px_(SX1 + 16), 1090), (px_(SX1 + 16), py_(906) + 6)]
        c.drawPath(path_of(wire), P("#0B0B0B", 0.5 * a, stroke=13))
        c.drawPath(path_of(wire), P("#64748B", a, stroke=7))
        beads(c, wire, t, n=10, speed=0.5, r=7, col=GOLD, a=a, on=held, glow=0.5)
        kr = prog(t, ta_ - 0.05, ta_ + 0.25)
        bell(c, 905, 800, 0.85 * k, a, ring=kr, t=t)
        self.say(c, "u_alarm", 905, 910, 30 * clamp(kr * 3), "#FDE68A", a=clamp(kr * 1.5))
        kmg = e_back(prog(t, T["mag12"] - 0.1, T["mag12"] + 0.4))
        self.say(c, "u_magnet", px_(SX1 + 80), py_(925) + 2, 30 * clamp(kmg), "#FCA5A5", a=clamp(kmg))
        # fire in the room and the smoke that tries to leave
        kf_ = e_back(prog(t, ta_ - 0.1, ta_ + 0.45))
        flame(c, px_(480), py_(880), 0.95 * kf_, clamp(kf_ * 1.5), t)
        flame(c, px_(560), py_(860), 0.7 * kf_, clamp(kf_ * 1.5), t + 1.1)
        shut = 1.0 - clamp((th - 8.0) / 25.0)
        path = [(px_(540), py_(800)), (px_(430), py_(730)), (px_(350), py_(668)), (px_(345), py_(590))]
        for i in range(7):
            u = ((t - ta_) * 0.15 + i / 7.0) % 1.0
            x_, y_ = along(path, u)
            fade = math.sin(math.pi * u) * (1 - shut) if u > 0.62 else math.sin(math.pi * min(1.0, u * 1.6))
            puff(c, x_, y_, 22 + 34 * u, "#9CA3AF", clamp(0.8 * fade * kf_), k=i, rot=t * 20 + i * 40)
        if shut > 0.98 and t > T["smoke12"]:
            check_mark(c, px_(345), py_(600), clamp(e_back(prog(t, T["smoke12"] + 0.2, T["smoke12"] + 0.55))), 1.0, size=40, lw=14)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (the door closes calmly, the keys are inside)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t)
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        th = kf(t, [(T["calm14"] - 0.1, 40.0), (T["keys14"] + 1.0, 0.0, e_soft)])
        door_front(c, 700, CY - 4, 1.0 * k, a=clamp(k * 1.5), ang=th, arm=True)
        kw = prog(t, T["calm14"] - 0.1, T["calm14"] + 1.4)
        shock = prog(t, T["keys14"], T["keys14"] + 0.3)
        walker(c, lerp(660, 320, e_out(kw)), CY - 4, 0.9 * k, a=clamp(k * 1.5), t=t, walk=1.0 if 0.0 < kw < 1.0 else 0.0, face=-1 if kw < 0.99 else 1,
               shock=shock)
        kb = e_back(prog(t, T["keys14"] - 0.05, T["keys14"] + 0.4))
        if kb > 0.01:                                                            # a thought: the keys on the hook, inside
            for dx, dy, rr_ in ((18, -290, 9), (34, -325, 13), (54, -365, 18)):
                c.drawCircle(320 + dx, CY + dy, rr_ * kb, P("#E2E8F0", 0.95 * clamp(kb)))
            cloud_blob(c, 350, CY - 440, 0.95 * clamp(kb), "#E2E8F0", a=clamp(kb * 1.5), t=t)
            key_icon(c, 300, CY - 440, 0.9 * clamp(kb), a=clamp(kb * 1.5), rot=-20)
            text(c, "!", 500, CY - 380, 120 * clamp(kb), RL, "Poppins-Black", a=clamp(kb * 1.5), stroke_color="#0B0B0B", stroke_w=10)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["keys14"] - 0.3, CYAN, 42)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["door0"], sfx.creak(1.4, 5), -10), (T["shut0"], sfx.pop(6), -8),
              (T["slam0"], sfx.pop(7), -8), (T["slam0"] + 0.35, sfx.click(8), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["peop1"], sfx.pop(25), -6), (T["open1"], sfx.creak(1.2, 26), -10),
               (T["shut1"], sfx.pop(27), -6), (T["slam1"], sfx.womp(), -10), (T["slam1"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["spring1"], sfx.pop(31), -6), (T["open1b"], sfx.creak(1.2, 32), -10),
               (T["stores1"], sfx.pop(33), -6), (T["pulls1"], sfx.whirr(1.3, 120.0, 220.0, 34), -12), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["alone2"], sfx.pop(41), -6), (T["fast2"], sfx.whoosh(0.5, True, 42), -8),
               (T["bang2"], sfx.thud(0.5, 43), -2), (T["bang2"] + 0.05, sfx.womp(), -10), (T["bang2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (s("fix2") + 0.05, sfx.creak(0.9, 46), -12), (T["piston2"], sfx.pop(47), -6),
               (T["oil2"], sfx.pop(48), -6), (T["holes2"], sfx.hiss(1.4, 49), -14), (T["brake2"], sfx.pop(50), -6), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["slow3"], sfx.pop(55), -6), (T["stop3"], sfx.click(56), -6),
               (T["latch3"], sfx.pop(57), -6), (T["clicks3"], sfx.womp(), -10), (T["clicks3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 58), -6), (T["last3"], sfx.pop(59), -6), (T["valve3"], sfx.pop(60), -6),
               (T["speed3"], sfx.whirr(0.8, 140.0, 260.0, 61), -10), (T["click3"], sfx.lock_click(62), -2), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["throw4"] - 0.1, sfx.whoosh(0.7, True, 64), -8),
               (T["wall4"], sfx.thud(0.5, 65), -2), (T["wall4"] + 0.05, sfx.womp(), -10), (T["wall4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 66), -6), (s("fix4") + 0.1, sfx.whoosh(0.6, True, 67), -10), (T["bchk4"], sfx.pop(68), -6),
               (T["slows4"], sfx.hiss(1.4, 69), -14), (T["stops4"], sfx.pop(70), -6), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["tube"], sfx.buzz(0.4), -8),
               (T["tube"] + 0.1, sfx.sparkle(0.8, 8, 94), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (s("reveal") + 0.05, sfx.creak(0.9, 96), -12), (T["spring9"], sfx.pop(97), -6),
               (T["oil9"], sfx.pop(98), -6), (T["slows9"], sfx.sparkle(0.9, 8, 99), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["alarm12"], sfx.ring(1.3), -8),
               (T["lets12"], sfx.snap(101), -4), (T["lets12"] + 0.2, sfx.creak(1.8, 102), -12), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(103), -2), (T["cong2"], sfx.sparkle(1.4, 18, 104), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 105), -6), (T["calm14"], sfx.creak(2.5, 106), -12), (T["keys14"], sfx.pop(107), -4),
               (T["keys14"] + 1.0, sfx.lock_click(108), -2), (T["keys14"] + 1.1, sfx.womp(), -12)]
        return ev


NAME = "doorcloser"
EPISODE = DoorCloser
