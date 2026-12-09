"""Episode 175 - the fluorescent tube (STYLE v4, look 3).  A tube makes light you cannot see: a little mercury gas gives off invisible violet
light, a white powder coated on the inside of the glass soaks it up and glows white; the gas lets more current through the more it carries,
so a ballast (a small box, like a tap turned almost closed) holds the current down; the glow needs a push to start, so a starter warms both
ends and then sends a quick pulse; the tube holds a little mercury that harms nature, so countries that joined a UN treaty on mercury agreed
end dates for making these lamps; first on sale in 1938, the last end date for long tubes is 2027 (the researched entry in
kit/series/LINEUP.md).  Made-up tube and parts, no brands, no people, nothing about breaking or cleaning a lamp, "agreed", never "banned".

Sets: tube (hook: the tube with violet rays inside and a crossed-out eye; break1: the mercury gas, then the tube turns white and a "?";
fix1: the white powder grows on the inside of the glass; reveal: the powder as a translator, violet in, white out; cta: a shipping
container teaser; closer: the lit tube), ballast (break2: a current meter runs into the red; fix2: a ballast box on the wire and a tap
almost closed), strike (break3: a sleeping tube and a match; fix3: a starter warms both ends, a pulse strikes the glow), mercury (break4:
a silver drop and a wilting sapling; fix4: a globe of countries and a calendar page), stat (a timeline 1938 to 2027), tag (the tube
flickers as if thinking).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
VIO = "#A78BFA"                     # the invisible (violet) light


# ---------------------------------------------------------------------------------------------- the tube cut open
def glass_tube(c, cx, cy, L, Ht, t, coat=0.0, lit=0.0, rays=0.0, ends=0.0, atoms=1.0, hi=0.0, a=1.0, sc=1.0):
    """A fluorescent tube cut open, lying flat, (cx, cy) = its middle, L long and Ht thick (end caps and pins stick out about 70 px).
    coat 0..1 = the white powder on the inside of the glass, lit 0..1 = glowing white, rays 0..1 = the violet light flying from the gas to
    the glass (a white spark where it hits the powder), ends 0..1 = the two filaments warmed up (orange), atoms 0..1 = the mercury gas,
    hi 0..1 = a violet glow behind the gas."""
    if a <= 0.01 or sc <= 0.01:
        return
    ll, hh = L / 2.0, Ht / 2.0
    c.save()
    c.translate(cx, cy)
    c.scale(sc, sc)
    if lit > 0.01:
        add_glow(c, 0, 0, L * 0.56, "#BAE6FD", 0.24 * lit * a)
    body = rr(-ll, -hh, L, Ht, hh)
    c.drawRRect(body, P(mix("#0D1630", "#BCD3EA", clamp(lit)), a))
    c.save()
    c.clipRRect(body, doAntiAlias=True)
    if hi > 0.01:
        c.drawRect(R(-ll, -hh, L, Ht), P(VIO, 0.24 * hi * (0.7 + 0.3 * math.sin(t * 7)) * a))
    if coat > 0.01:
        c.drawRRect(rr(-ll + 2, -hh + 2, L - 4, Ht - 4, hh - 2), P("#E2E8F0", 0.92 * coat * a, stroke=26))
        rng = random.Random(7)
        for i in range(80):
            gx = rng.uniform(-ll + hh, ll - hh)
            gy = (-hh + 26 if i % 2 == 0 else hh - 26) + rng.uniform(-6, 6)
            c.drawCircle(gx, gy, rng.uniform(2.0, 4.6), P("#FFFFFF", 0.95 * coat * a))
    pos = []
    for i in range(22):
        pos.append(((ll - 78) * math.sin(0.45 * t * (1.0 + 0.07 * (i % 5)) + i * 2.399),
                    (hh - 44) * math.sin(0.61 * t * (1.0 + 0.05 * (i % 7)) + i * 1.713)))
    if rays > 0.01:
        dash = P(VIO, 0.85 * rays * a, stroke=4)
        dash.setPathEffect(skia.DashPathEffect.Make([12, 9], -t * 90))
        for i in range(0, 22, 2):
            ax, ay = pos[i]
            wy = -(hh - 24) if ay < 0 else (hh - 24)
            wx = ax + 46 * math.sin(i * 1.9 + t * 0.9)
            c.drawLine(ax, ay, wx, wy, dash)
            if coat > 0.3:
                kk = 0.5 + 0.5 * math.sin(t * 9 + i)
                c.drawCircle(wx, wy, 6 + 4 * kk, P("#FFFFFF", 0.8 * kk * coat * rays * a))
    for sg in (-1, 1):                                                     # a filament at each end
        fx = sg * (ll - 46)
        if ends > 0.01:
            add_glow(c, fx, 0, 96, "#FB923C", 0.55 * ends * a)
        zz = [(fx + (-9 if j % 2 else 9), -30 + j * 10) for j in range(7)]
        c.drawPath(path_of(zz), P(mix("#64748B", "#FDBA74", clamp(ends)), a, stroke=5))
    for i in range(22):                                                    # the mercury gas
        ax, ay = pos[i]
        c.drawCircle(ax, ay, 7, P("#CBD5E1", 0.95 * atoms * a))
        c.drawCircle(ax - 2.4, ay - 2.4, 2.6, P("#FFFFFF", 0.8 * atoms * a))
    c.restore()
    c.drawRRect(body, P("#E2E8F0", 0.85 * a, stroke=5))
    c.drawLine(-ll + hh, -hh + 15, ll - hh, -hh + 15, P("#FFFFFF", 0.28 * a, stroke=5))
    for sg in (-1, 1):                                                     # end caps and pins
        c.drawRRect(rr(sg * (ll + 12) - 22, -hh * 0.62, 44, hh * 1.24, 8), P("#94A3B8", a))
        c.drawRRect(rr(sg * (ll + 12) - 22, -hh * 0.62, 44, hh * 1.24, 8), P("#E2E8F0", 0.85 * a, stroke=3))
        for py in (-16, 16):
            c.drawLine(sg * (ll + 34), py, sg * (ll + 56), py, P("#E2E8F0", a, stroke=6))
    c.restore()


def gauge_dial(c, x, y, r, cur, t, a=1.0):
    """A half-round current meter, (x, y) = the middle of its flat side, r = its radius; cur 0..1 = where the needle points."""
    if a <= 0.01:
        return
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), 180, 180, True, P("#0B1220", 0.88 * a))
    for u0, u1, col in ((0.0, 0.5, "#34D399"), (0.5, 0.75, "#FBBF24"), (0.75, 1.0, "#EF4444")):
        c.drawArc(R(x - r + 16, y - r + 16, 2 * r - 32, 2 * r - 32), 180 + 180 * u0, 180 * (u1 - u0), False, P(col, 0.9 * a, stroke=24, cap="butt"))
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), 180, 180, False, P("#E2E8F0", 0.9 * a, stroke=5))
    ang = math.radians(180 + 180 * clamp(cur) + (3.0 * math.sin(t * 38) if cur > 0.92 else 0.0))
    nx, ny = x + (r - 44) * math.cos(ang), y + (r - 44) * math.sin(ang)
    c.drawLine(x, y, nx, ny, P("#0B0B0B", 0.6 * a, stroke=13))
    c.drawLine(x, y, nx, ny, P("#F8FAFC", a, stroke=7))
    c.drawCircle(x, y, 15, P("#CBD5E1", a))


def ballast_box(c, x, y, s=1.0, a=1.0, glow=0.0):
    """A ballast: a small steel box with a coil inside, (x, y) = the middle of its bottom edge, 220 wide and 130 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-110, -130, 220, 130, 16), lin_paint(0, -130, 0, 0, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-110, -130, 220, 130, 16), P("#CBD5E1", 0.85 * a, stroke=4))
    c.drawRRect(rr(-92, -112, 184, 94, 10), P("#0B1220", 0.9 * a))
    coil_h(c, -78, 78, -65, h=64, turns=6, a=a, col="#FDBA74", w=8)
    if glow > 0.01:
        add_glow(c, 0, -65, 110, GOLD, 0.35 * glow * a)
    c.restore()


def tap_icon(c, x, y, s=1.0, a=1.0, t=0.0, flow=0.2):
    """A water tap turned almost closed, (x, y) = under the spout; flow 0..1 = how much water runs (a thin trickle when small)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-240, -96, 250, 34, 8), lin_paint(0, -96, 0, -62, ["#E2E8F0", "#64748B"], None, a))
    c.drawRRect(rr(-34, -66, 44, 44, 8), lin_paint(0, -66, 0, -22, ["#E2E8F0", "#64748B"], None, a))
    c.drawRRect(rr(-170, -124, 64, 84, 12), P("#475569", a))
    c.drawRRect(rr(-170, -124, 64, 84, 12), P("#CBD5E1", 0.85 * a, stroke=3))
    c.drawLine(-138, -124, -138, -158, P("#CBD5E1", a, stroke=10))
    c.drawLine(-184, -162, -92, -162, P("#0B0B0B", 0.6 * a, stroke=20))
    c.drawLine(-184, -162, -92, -162, P("#F87171", a, stroke=12))
    n = 3
    for i in range(n):
        u = (t * (0.9 + 1.4 * flow) + i / n) % 1.0
        drop(c, -12, -20 + 120 * u, 4.0 + 5.0 * flow, "#38BDF8", a * (1 - u) * clamp(flow * 4 + 0.35))
    c.restore()


def mercury_drop(c, x, y, r, a=1.0, t=0.0):
    """A drop of liquid silver metal, (x, y) = the middle of its round bottom."""
    if a <= 0.01 or r <= 1:
        return
    p = skia.Path()
    p.moveTo(x, y - r * 1.9)
    p.quadTo(x + r * 0.2, y - r * 0.9, x + r, y)
    p.arcTo(R(x - r, y - r, 2 * r, 2 * r), 0, 180, False)
    p.quadTo(x - r * 0.2, y - r * 0.9, x, y - r * 1.9)
    c.drawPath(p, lin_paint(x - r, y - r, x + r, y + r, ["#F1F5F9", "#94A3B8", "#475569"], [0.0, 0.5, 1.0], a))
    c.drawPath(p, P("#0F172A", 0.7 * a, stroke=3))
    k = 0.5 + 0.5 * math.sin(t * 3)
    c.drawCircle(x - r * 0.38, y - r * 0.2, r * 0.22, P("#FFFFFF", (0.5 + 0.4 * k) * a))


def sapling(c, x, y, s=1.0, a=1.0, droop=0.0):
    """A little plant in a pot, (x, y) = the middle of the pot's rim; droop 0..1 = the leaves hang down and turn yellow-brown."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(path_of([(-70, 0), (70, 0), (54, 90), (-54, 90)]), P("#9A3412", a))
    c.drawRRect(rr(-80, -14, 160, 22, 8), P("#C2410C", a))
    stem = mix("#16A34A", "#A16207", droop)
    c.drawPath(path_of([(0, -8), (4 * droop, -90), (14 * droop, -170 + 40 * droop)]), P(stem, a, stroke=10))
    leaf = mix("#22C55E", "#CA8A04", droop)
    for sg, yy in ((-1, -70), (1, -108), (-1, -140), (1, -168)):
        c.save()
        c.translate(2, yy + 20 * droop)
        c.rotate(-(40 - 95 * droop) if sg > 0 else (40 - 95 * droop) + 180)
        p = skia.Path()
        p.moveTo(0, 0)
        p.quadTo(50, -34, 96, 0)
        p.quadTo(50, 34, 0, 0)
        c.drawPath(p, P(leaf, a))
        c.drawLine(8, 0, 84, 0, P("#14532D", 0.5 * a, stroke=3))
        c.restore()
    c.restore()


def calendar_page(c, x, y, s=1.0, a=1.0, mark=0.0):
    """A wall-calendar page, (x, y) = its middle, 220 wide and 280 tall at s = 1; mark 0..1 circles the last square in red."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-110, -140, 220, 280, 18), P("#E2E8F0", 0.96 * a))
    c.drawRRect(rr(-110, -140, 220, 62, 18), P("#DC2626", a))
    c.drawRect(R(-110, -104, 220, 26), P("#DC2626", a))
    for rx in (-60, 60):
        c.drawRRect(rr(rx - 7, -158, 14, 38, 7), P("#475569", a))
    for r_ in range(4):
        for q_ in range(4):
            cx_, cy_ = -78 + q_ * 52, -42 + r_ * 50
            c.drawRRect(rr(cx_ - 15, cy_ - 15, 30, 30, 6), P("#94A3B8", 0.55 * a))
    if mark > 0.01:
        c.drawCircle(78 - 0 * 52, -42 + 3 * 50, 30 * (1.4 - 0.4 * clamp(mark)), P("#DC2626", clamp(mark) * a, stroke=7))
    c.drawRRect(rr(-110, -140, 220, 280, 18), P("#0B1220", 0.8 * a, stroke=4))
    c.restore()


def globe(c, x, y, r, a=1.0, t=0.0):
    """A little globe (a ball with its grid lines and some land), (x, y) = its middle."""
    if a <= 0.01 or r <= 2:
        return
    c.drawCircle(x, y, r, rad_paint(x - r * 0.3, y - r * 0.35, r * 1.3, ["#7DD3FC", "#2563EB", "#0B1B4D"], [0.0, 0.5, 1.0], a))
    c.save()
    pth = skia.Path()
    pth.addCircle(x, y, r)
    c.clipPath(pth, doAntiAlias=True)
    off = (t * 8) % 60
    for dx, dy, w_, h_ in ((-0.45, -0.25, 0.5, 0.34), (0.2, 0.15, 0.6, 0.4), (-0.15, 0.55, 0.4, 0.22)):
        c.drawOval(R(x + r * dx - off * 0.2, y + r * dy, r * w_, r * h_), P("#34D399", 0.85 * a))
    c.restore()
    c.drawOval(R(x - r, y - r * 0.3, 2 * r, r * 0.6), P("#FFFFFF", 0.35 * a, stroke=2.5))
    c.drawOval(R(x - r * 0.45, y - r, r * 0.9, 2 * r), P("#FFFFFF", 0.35 * a, stroke=2.5))
    c.drawLine(x, y - r, x, y + r, P("#FFFFFF", 0.3 * a, stroke=2.5))
    c.drawCircle(x, y, r, P("#E2E8F0", 0.85 * a, stroke=4))


def tube_face(c, x, y, s=1.0, a=1.0, t=0.0, happy=0.0):
    """Two outlined eyes (looking up to the right, as if thinking), a raised eyebrow and a mouth that turns into a smile (happy 0..1)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    lid = 0.15 if (t * 0.37) % 1.0 > 0.94 else 1.0
    for ex in (-44, 44):
        c.drawOval(R(ex - 21, -10 - 21 * lid, 42, 42 * lid), P("#FFFFFF", a))
        c.drawOval(R(ex - 21, -10 - 21 * lid, 42, 42 * lid), P("#0B0B0B", a, stroke=4.5))
        c.drawCircle(ex + 7, -17, 9 * min(1.0, lid + 0.2), P("#0B1020", a))
    c.drawLine(-66, -48, -22, -56, P("#0B0B0B", a, stroke=5))
    c.drawLine(24, -50, 66, -46, P("#0B0B0B", a, stroke=5))
    if happy > 0.5:
        c.drawArc(R(-22, 10, 44, 30), 20, 140, False, P("#0B0B0B", a, stroke=5))
    else:
        c.drawLine(-14, 30, 14, 26, P("#0B0B0B", a, stroke=5))
    c.restore()


def flick(t, t0, t1):
    """A flicker that settles: 0.18 .. 1 jumping between on and off from t0 to t1, then steady 1."""
    if t < t0:
        return 0.18
    if t >= t1:
        return 1.0
    pat = [0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1]
    i = int((t - t0) / (t1 - t0) * len(pat))
    return 0.18 + 0.82 * pat[min(i, len(pat) - 1)]


# ---------------------------------------------------------------------------------------------- the episode
class Fluorescent(Room5, Mix, EpisodeV2):
    BUILD_NO = 175
    LOOK = 3
    FIRST_SET = "tube"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "FLUORESCENT TUBE", "ar_sa": "لمبة فلورسنت"}
    EMPH = {"en": ["TUBE", "LIGHT", "CANNOT", "MERCURY", "WHITE", "POWDER", "INVISIBLE", "CURRENT", "BALLAST", "TAP", "PUSH", "MATCH",
                   "STARTER", "PULSE", "TREATY", "COUNTRIES", "AGREED", "FOLLOW", "CONTAINER", "TRANSLATOR", "NINETEEN", "TWENTY",
                   "CONGRATS", "YOURSELF", "THINKING"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["لمبة", "ضوء", "تقدر", "زئبق", "أبيض", "مسحوق", "الخفي", "تيار", "بالاست", "حنفية", "شرارة",
                                                    "الكبريت", "الستارتر", "نبضة", "اتفاقية", "دول", "اتفقت", "تابعنا", "حاوية", "يترجم",
                                                    "مبروك", "بنفسك", "تفكّر"]]}
    KEYS = {"ar_sa": {
        ("hook", "TUBE"): "لمبة", ("hook", "LIGHT"): "ضوء", ("hook", "CANNOT"): "تقدر",
        ("break1", "MERCURY"): "زئبق", ("break1", "WHY"): "ليش", ("break1", "WHITE"): "أبيض",
        ("fix1", "GLASS"): "زجاج", ("fix1", "COATED"): "مغط", ("fix1", "POWDER"): "مسحوق", ("fix1", "INVISIBLE"): "خفي", ("fix1", "GLOWS"): "ويحول",
        ("break2", "CURRENT"): "تيار", ("break2", "THROUGH"): "يمرر", ("break2", "RUN"): "وأكثر",
        ("fix2", "BALLAST"): "بالاست", ("fix2", "HOLDS"): "تمسك", ("fix2", "TAP"): "حنفية",
        ("break3", "GLOW"): "توهج", ("break3", "PUSH"): "شرارة", ("break3", "MATCH"): "كبريت",
        ("fix3", "STARTER"): "ستارتر", ("fix3", "WARMS"): "يسخن", ("fix3", "PULSE"): "نبضة", ("fix3", "STRIKES"): "تبدأ",
        ("break4", "COST"): "داخل", ("break4", "MERCURY"): "زئبق", ("break4", "HARMS"): "يضر",
        ("fix4", "COUNTRIES"): "دول", ("fix4", "TREATY"): "اتفاقية", ("fix4", "AGREED"): "اتفقت", ("fix4", "DATES"): "تواريخ",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CONTAINER"): "حاوية",
        ("reveal", "WHITE"): "الأبيض", ("reveal", "POWDER"): "مسحوق", ("reveal", "TRANSLATOR"): "يترجم",
        ("stat", "SALE"): "بيعها", ("stat", "NINETEEN"): "تسعمي", ("stat", "LAST"): "موعد", ("stat", "TWENTY"): "ألفين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "FLICKERS"): "ترمش", ("tag", "THINKING"): "تفكر"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a shipping container"),
                   "stat": [("1938", "FIRST ON SALE"), ("2027", "LAST END DATE, LONG TUBES")],
                   "L": {"name": "FLUORESCENT TUBE", "hookc": "LIGHT YOU CANNOT SEE", "gasc": "A LITTLE MERCURY GAS MAKES IT",
                         "whyc": "SO WHY DOES IT LOOK WHITE?", "coatc": "THE GLASS IS COATED INSIDE", "powc": "A WHITE POWDER GLOWS",
                         "curc": "THE GAS LETS MORE CURRENT THROUGH", "runc": "THE CURRENT RUNS AWAY",
                         "balc": "A BALLAST HOLDS IT DOWN", "tapc": "LIKE A TAP ALMOST CLOSED",
                         "pushc": "THE GLOW NEEDS A PUSH", "matchc": "LIKE STRIKING A MATCH",
                         "warmc": "A STARTER WARMS BOTH ENDS", "pulsec": "THEN A QUICK PULSE STRIKES IT",
                         "costc": "THE TUBE HAS A COST", "mercc": "A METAL THAT HARMS NATURE",
                         "treatc": "COUNTRIES JOINED A TREATY", "endc": "THEY AGREED END DATES",
                         "rv1": "THE POWDER TRANSLATES LIGHT", "tag1": "IT FLICKERS FIRST", "tag2": "AS IF IT IS THINKING",
                         "u_gas": "MERCURY GAS", "u_invis": "INVISIBLE LIGHT", "u_powder": "WHITE POWDER", "u_white": "WHITE LIGHT",
                         "u_cur": "CURRENT", "u_ballast": "BALLAST", "u_push": "PUSH", "u_starter": "STARTER", "u_hot": "WARM",
                         "u_merc": "MERCURY", "u_dates": "END DATES", "u_sale": "ON SALE", "u_end": "END DATE", "u_next": "NEXT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: حاوية الشحن"),
                      "stat": [("1938", "بدأ البيع"), ("2027", "آخر موعد للطويلة")],
                      "L": {"name": "لمبة فلورسنت", "hookc": "ضوء ما تقدر تشوفه", "gasc": "غاز فيه شوية زئبق يسوّيه",
                            "whyc": "ليش ضوءها أبيض؟", "coatc": "الزجاج مغطّى من جوّا", "powc": "مسحوق أبيض يتوهّج",
                            "curc": "الغاز يمرّر تيار أكثر", "runc": "والتيار ينفلت",
                            "balc": "البالاست يمسك التيار", "tapc": "مثل حنفية شبه مقفلة",
                            "pushc": "التوهّج يحتاج شرارة", "matchc": "مثل عود الكبريت",
                            "warmc": "الستارتر يسخّن الطرفين", "pulsec": "ونبضة سريعة تبدأ التوهّج",
                            "costc": "داخل الأنبوب زئبق", "mercc": "معدن يضرّ الطبيعة",
                            "treatc": "دول انضمّت لاتفاقية", "endc": "واتفقت على تواريخ إيقاف",
                            "rv1": "المسحوق يترجم الضوء", "tag1": "ترمش شوي أول", "tag2": "كأنها تفكّر",
                            "u_gas": "غاز الزئبق", "u_invis": "ضوء خفي", "u_powder": "مسحوق أبيض", "u_white": "ضوء أبيض",
                            "u_cur": "التيار", "u_ballast": "بالاست", "u_push": "شرارة", "u_starter": "ستارتر", "u_hot": "سخونة",
                            "u_merc": "زئبق", "u_dates": "تواريخ الإيقاف", "u_sale": "بدأ البيع", "u_end": "موعد الإيقاف", "u_next": "الجاي"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "tube0": ("hook", "TUBE", 0.2), "light0": ("hook", "LIGHT", 0.55), "cannot0": ("hook", "CANNOT", 0.8),
            "merc1": ("break1", "MERCURY", 0.2), "why1": ("break1", "WHY", 0.6), "white1": ("break1", "WHITE", 0.9),
            "glass3": ("fix1", "GLASS", 0.1), "coat3": ("fix1", "COATED", 0.25), "pow3": ("fix1", "POWDER", 0.5),
            "invis3": ("fix1", "INVISIBLE", 0.7), "glows3": ("fix1", "GLOWS", 0.88),
            "cur4": ("break2", "CURRENT", 0.3), "thr4": ("break2", "THROUGH", 0.6), "run4": ("break2", "RUN", 0.9),
            "bal5": ("fix2", "BALLAST", 0.15), "holds5": ("fix2", "HOLDS", 0.5), "tap5": ("fix2", "TAP", 0.85),
            "glow6": ("break3", "GLOW", 0.2), "push6": ("break3", "PUSH", 0.45), "match6": ("break3", "MATCH", 0.9),
            "start7": ("fix3", "STARTER", 0.15), "warms7": ("fix3", "WARMS", 0.3), "pulse7": ("fix3", "PULSE", 0.65),
            "strikes7": ("fix3", "STRIKES", 0.85),
            "cost8": ("break4", "COST", 0.2), "merc8": ("break4", "MERCURY", 0.55), "harms8": ("break4", "HARMS", 0.88),
            "count9": ("fix4", "COUNTRIES", 0.1), "treaty9": ("fix4", "TREATY", 0.4), "agreed9": ("fix4", "AGREED", 0.6),
            "dates9": ("fix4", "DATES", 0.8),
            "follow": ("cta", "FOLLOW", 0.1), "box10": ("cta", "CONTAINER", 0.9),
            "white11": ("reveal", "WHITE", 0.15), "pow11": ("reveal", "POWDER", 0.5), "trans11": ("reveal", "TRANSLATOR", 0.85),
            "sale12": ("stat", "SALE", 0.2), "nine12": ("stat", "NINETEEN", 0.3), "last12": ("stat", "LAST", 0.6),
            "twenty12": ("stat", "TWENTY", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "flick14": ("tag", "FLICKERS", 0.35), "think14": ("tag", "THINKING", 0.9)}
        self.anchors(spec)
        chain(T, ["tube0", "light0", "cannot0"], 0.4)
        chain(T, ["merc1", "why1", "white1"], 0.5)
        chain(T, ["glass3", "coat3", "pow3", "invis3", "glows3"], 0.4)
        chain(T, ["cur4", "thr4", "run4"], 0.5)
        chain(T, ["bal5", "holds5", "tap5"], 0.5)
        chain(T, ["glow6", "push6", "match6"], 0.5)
        chain(T, ["start7", "warms7", "pulse7", "strikes7"], 0.55)
        chain(T, ["cost8", "merc8", "harms8"], 0.5)
        chain(T, ["count9", "treaty9", "agreed9", "dates9"], 0.45)
        chain(T, ["white11", "pow11", "trans11"], 0.5)
        chain(T, ["sale12", "nine12", "last12", "twenty12"], 0.5)
        chain(T, ["flick14", "think14"], 0.6)
        T["fix1end"] = min(T["glows3"] + 1.4, s("break2") - 0.5)
        T["fix2end"] = min(T["tap5"] + 1.6, s("break3") - 0.5)
        T["lit7"] = max(T["strikes7"], T["pulse7"] + 0.6)
        T["fix3end"] = min(T["lit7"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["dates9"] + 1.4, s("cta") - 0.5)
        T["s1"] = max(T["nine12"], s("stat") + 0.9)
        T["s2"] = max(T["twenty12"], T["s1"] + 1.8)
        for lab, ph, d in (("break2", "ballast", 1), ("break3", "strike", -1), ("break4", "mercury", 1), ("cta", "tube", -1),
                           ("stat", "stat", 1), ("closer", "tube", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["white1"], T["fix1end"]), (T["run4"], T["fix2end"]), (T["match6"], T["fix3end"]), (T["harms8"], T["fix4end"])]
        self.shakes = [(T["white1"] - 0.1, 0.3, 4), (T["fix1end"], 0.3, 4), (T["run4"] - 0.05, 0.4, 7), (T["fix2end"], 0.3, 4),
                       (T["match6"] - 0.05, 0.3, 4), (T["lit7"], 0.3, 5), (T["harms8"] - 0.05, 0.3, 4), (T["fix4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: tube
    def draw_tube(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "fix1", "reveal", "cta", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("hook", "reveal", "cta", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "hook":
            ray = prog(t, T["light0"] - 0.1, T["light0"] + 0.6)
            glass_tube(c, 540, 930, 740, 170, t, rays=ray, sc=k, a=a)
            ke = e_back(prog(t, T["cannot0"] - 0.15, T["cannot0"] + 0.3))
            eye_icon(c, 540, 720, 1.25 * clamp(ke), clamp(ke * 1.5))
            kx = e_back(prog(t, T["cannot0"] + 0.2, T["cannot0"] + 0.5))
            xmark(c, 540, 720, clamp(kx), 1.0, size=84, lw=20)
            self.say(c, "u_invis", 540, 1100, 38, VIO, a=clamp(prog(t, T["light0"], T["light0"] + 0.4) * 1.4))
        elif ph == "break1":
            hi = prog(t, T["merc1"] - 0.1, T["merc1"] + 0.3) * (1 - prog(t, T["white1"] - 0.2, T["white1"] + 0.2))
            lit = 0.95 * prog(t, T["white1"] - 0.05, T["white1"] + 0.5)
            glass_tube(c, 540, 930, 740, 170, t, rays=1.0, lit=lit, hi=hi, a=a)
            self.say(c, "u_gas", 540, 790, 40, "#DDD6FE", a=clamp(hi * 1.5))
            arrow(c, 540, 812, 540, 846, "#DDD6FE", clamp(hi * 1.5), w=6, head=18)
            self.q(c, t, T["white1"], 540, 760, 150)
        elif ph == "fix1":
            coat = prog(t, T["coat3"] - 0.1, T["coat3"] + 1.0)
            lit = 0.95 + 0.05 * prog(t, T["glows3"] - 0.1, T["glows3"] + 0.4)
            glass_tube(c, 540, 930, 740, 170, t, coat=coat, rays=1.0, lit=lit, a=a)
            kp = prog(t, T["pow3"] - 0.1, T["pow3"] + 0.3)
            self.say(c, "u_powder", 540, 790, 40, GOLD, a=clamp(kp * 1.5))
            arrow(c, 540, 812, 540, 846, GOLD, clamp(kp * 1.5), w=6, head=18)
            ki = prog(t, T["invis3"] - 0.1, T["invis3"] + 0.3)
            self.say(c, "u_invis", 540, 1100, 38, "#DDD6FE", a=clamp(ki * 1.5))
            for i in range(5):
                u = prog(t, T["glows3"] + 0.12 * i, T["glows3"] + 0.9 + 0.12 * i)
                if 0.0 < u < 1.0:
                    star4(c, 190 + i * 175, 760 - 20 * math.sin(i * 2.0), 1.1 * math.sin(math.pi * u), 0.95)
        elif ph == "reveal":
            kin = prog(t, T["white11"] - 0.4, T["white11"] + 0.4)
            kout = prog(t, T["pow11"], T["pow11"] + 0.5)
            kt = e_back(prog(t, T["trans11"] - 0.15, T["trans11"] + 0.3))
            dash = P(VIO, 0.95 * kin * a, stroke=7)
            dash.setPathEffect(skia.DashPathEffect.Make([16, 11], -t * 120))
            c.drawLine(110, 900, 110 + 270 * e_out(kin), 900, dash)
            self.say(c, "u_invis", 250, 840, 36, "#DDD6FE", a=clamp(kin * 1.5))
            c.drawCircle(540, 900, 128 * k, rad_paint(510, 860, 170, ["#F8FAFC", "#CBD5E1", "#94A3B8"], [0.0, 0.6, 1.0], a))
            c.drawCircle(540, 900, 128 * k, P("#E2E8F0", 0.9 * a, stroke=4))
            for i in range(11):
                ang = i * 2.399
                rr_ = 20 + 78 * ((i * 0.37) % 1.0)
                c.drawCircle(540 + rr_ * math.cos(ang), 900 + rr_ * math.sin(ang), 5, P("#FFFFFF", 0.9 * a))
            self.say(c, "u_powder", 540, 760, 36, GOLD, a=clamp(prog(t, T["pow11"] - 0.1, T["pow11"] + 0.3) * 1.5))
            for j, (ex, ey) in enumerate(((930, 760), (950, 900), (930, 1040))):
                u = clamp(kout - 0.12 * j)
                if u > 0.01:
                    c.drawLine(620, 900 + (ey - 900) * 0.18, lerp(620, ex, e_out(u)), lerp(900 + (ey - 900) * 0.18, ey, e_out(u)),
                               P("#F1F5F9", 0.95 * a, stroke=8))
                    star4(c, lerp(620, ex, e_out(u)), lerp(900 + (ey - 900) * 0.18, ey, e_out(u)), 0.9 * u * (0.8 + 0.2 * math.sin(t * 9 + j)), 0.95)
            self.say(c, "u_white", 800, 1100, 36, "#F1F5F9", a=clamp(kout * 1.5))
            if kt > 0.01:
                for sg in (-1, 1):
                    star4(c, 540 + sg * 150, 780, 0.9 * clamp(kt) * (0.8 + 0.2 * math.sin(t * 6 + sg)), 0.95)
        elif ph == "cta":                                                        # a shipping container is next
            g = prog(t, T["box10"] - 0.1, T["box10"] + 0.35)
            container_icon(c, 540, 1010, 1.6 * k, a)
            for i in range(3):
                u = prog(t, T["box10"] - 0.1 + 0.28 * i, T["box10"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 930, lerp(120, 420, e_out(u)), P("#FDBA74", 0.8 * (1 - u), stroke=6))
            self.say(c, "u_next", 540, 1100, 44, GOLD, a=clamp(g * 1.5))
        else:                                                                    # closer: the finished tube
            glass_tube(c, 540, 900, 760, 176, t, coat=1.0, lit=1.0, rays=0.8, atoms=0.8, sc=k, a=a)
            for dx, dy, ss_, ph_ in ((-420, -250, 1.0, 0.0), (400, -270, 0.8, 1.7), (-380, 250, 0.7, 3.1), (420, 230, 0.9, 2.2)):
                star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_tube(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("gasc", s("break1") + 0.1, CYAN, 42), ("whyc", T["why1"] - 0.2, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["white1"] + 0.2, s("fix1") - 0.2, x=950, y=520)
            self.red(T["white1"] + 0.2, 1.0)
        elif ph == "fix1":
            self.seq([("coatc", s("fix1") + 0.1, CYAN, 44), ("powc", T["pow3"] - 0.2, GOOD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: ballast (the current meter, the ballast, the tap)
    def draw_ballast(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "break2":
            cur = kf(t, [(s("break2") + 0.2, 0.28), (T["thr4"], 0.55, e_io), (T["run4"] + 0.2, 1.0, e_in)])
        else:
            cur = kf(t, [(s("fix2") + 0.05, 1.0), (T["bal5"] + 0.2, 1.0), (T["holds5"] + 0.5, 0.33, e_io)])
        yw = 1070
        bal = e_back(prog(t, T["bal5"] - 0.1, T["bal5"] + 0.4)) if ph == "fix2" else 0.0
        gauge_dial(c, 380, 880, 170 * k, cur, t, a)
        self.say(c, "u_cur", 380, 930, 36, "#E2E8F0", a=a)
        c.drawCircle(120, yw, 40, P("#1E293B", a))
        c.drawCircle(120, yw, 40, P("#CBD5E1", 0.9 * a, stroke=4))
        bolt(c, 120, yw, 0.55, GOLD, a)
        c.drawLine(160, yw, 650, yw, P("#0B0B0B", 0.5 * a, stroke=15))
        c.drawLine(160, yw, 650, yw, P("#64748B", a, stroke=9))
        lit = 0.30 + 0.55 * clamp(cur) if ph == "break2" else 0.30 + 0.55 * clamp(cur) * 0.9
        glass_tube(c, 820, yw, 230, 84, t, lit=lit, rays=0.6, atoms=0.7, sc=k, a=a)
        wire = [(160, yw), (650, yw)]
        pre = 1.0 - prog(t, T["bal5"] + 0.3, T["bal5"] + 0.9) if ph == "fix2" else 1.0
        dense = clamp((cur - 0.2) / 0.6)
        beads(c, wire, t, n=5, speed=0.30, r=8, col=GOLD, a=a, on=pre, glow=0.4)
        beads(c, wire, t, n=12, speed=0.30, r=8, col="#FDE68A", a=a, on=pre * dense, glow=0.4)
        if ph == "fix2":
            post = 1.0 - pre
            beads(c, [(160, yw), (325, yw)], t, n=5, speed=0.45, r=8, col=GOLD, a=a, on=post, glow=0.4)
            beads(c, [(545, yw), (650, yw)], t, n=2, speed=0.30, r=8, col=GOLD, a=a, on=post, glow=0.4)
            yb = lerp(yw - 260, yw + 8, e_out(bal))
            ballast_box(c, 435, yb, 0.9 * clamp(bal) if bal > 0.01 else 0.0, clamp(bal * 1.5), glow=prog(t, T["holds5"] - 0.1, T["holds5"] + 0.3))
            self.say(c, "u_ballast", 435, yw + 100, 38, GOLD, a=clamp(prog(t, T["bal5"] + 0.4, T["bal5"] + 0.8) * 1.5))
            tp = e_back(prog(t, T["tap5"] - 0.1, T["tap5"] + 0.4))
            tap_icon(c, 850, 790, 0.95 * clamp(tp), clamp(tp * 1.5), t, flow=0.15)
        else:
            if cur > 0.8:
                for i in range(4):
                    u = (t * 1.3 + i / 4.0) % 1.0
                    c.drawCircle(820, yw, 110 + 80 * u, P("#EF4444", 0.5 * (1 - u) * clamp((cur - 0.8) * 5), stroke=5))
        self._end(c)

    def ui_ballast(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("curc", s("break2") + 0.1, CYAN, 42), ("runc", T["run4"] - 0.3, WARN, 48)], s("fix2") - 0.1)
            self.badge("alert", T["run4"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["run4"], 1.0)
        else:
            self.seq([("balc", s("fix2") + 0.1, CYAN, 46), ("tapc", T["tap5"] - 0.3, GOOD, 46)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: strike (a sleeping tube and a match; the starter)
    def draw_strike(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "break3":
            glass_tube(c, 540, 1020, 700, 150, t, atoms=0.9, rays=0.0, sc=k, a=a)
            kz = prog(t, T["glow6"] - 0.1, T["glow6"] + 0.4)
            for i, (zx, zy, zs) in enumerate(((600, 930, 60), (650, 880, 80), (710, 820, 100))):
                text(c, "Z", zx, zy - 10 * math.sin(t * 2 + i), zs, "#93C5FD", "Poppins-Black", a=clamp(kz * 1.4) * (0.6 + 0.4 * math.sin(t * 3 + i)),
                     stroke_color="#0B0B0B", stroke_w=7)
            kp = e_back(prog(t, T["push6"] - 0.1, T["push6"] + 0.35))
            arrow(c, 70, 1020, 70 + 80 * clamp(kp), 1020, GOLD, clamp(kp * 1.5), w=14, head=36)
            self.say(c, "u_push", 150, 940, 40, GOLD, a=clamp(kp * 1.5))
            u = prog(t, T["match6"] - 0.3, T["match6"] + 0.45)
            c.drawRRect(rr(130, 700, 220, 96, 10), P("#B45309", a))
            c.drawRRect(rr(130, 700, 220, 96, 10), P("#0B1220", 0.8 * a, stroke=4))
            c.drawRRect(rr(150, 758, 180, 26, 6), P("#7F1D1D", a))
            mx, my = lerp(190, 300, u), 756 - 4 * math.sin(math.pi * u)
            c.save()
            c.translate(mx, my)
            c.rotate(-35)
            c.drawRRect(rr(-8, -4, 130, 8, 4), P("#D6A25B", a))
            c.drawCircle(-6, 0, 12, P("#DC2626", a))
            c.restore()
            if u > 0.6:
                flame_icon(c, mx - 6, my - 12, 0.55 * clamp((u - 0.6) * 3), a, t)
                add_glow(c, mx - 6, my - 40, 90, "#FDBA74", 0.4 * clamp((u - 0.6) * 3) * a)
        else:
            yt = 880
            ends = prog(t, T["warms7"] - 0.1, T["warms7"] + 0.6) * (1 - 0.6 * prog(t, T["lit7"], T["lit7"] + 0.5))
            lit = prog(t, T["lit7"] - 0.05, T["lit7"] + 0.4)
            glass_tube(c, 540, yt, 700, 150, t, ends=ends, lit=lit, coat=1.0 if lit > 0.01 else 0.0, rays=lit, atoms=0.8, a=a)
            ks = e_back(prog(t, T["start7"] - 0.1, T["start7"] + 0.35))
            if ks > 0.01:
                c.save()
                c.translate(540, 1150)
                c.scale(clamp(ks), clamp(ks))
                c.drawRRect(rr(-62, -100, 124, 100, 16), lin_paint(0, -100, 0, 0, ["#64748B", "#334155"], None, a))
                c.drawRRect(rr(-62, -100, 124, 100, 16), P("#CBD5E1", 0.85 * a, stroke=4))
                c.drawCircle(0, -52, 26, P("#0B1220", a))
                add_glow(c, 0, -52, 70, GOLD, 0.35 * ends * a)
                c.restore()
                self.say(c, "u_starter", 540, 1000, 38, GOLD, a=clamp(ks * 1.5))
            wl = [(478, 1090), (134, 1090), (134, 880)]
            wr = [(602, 1090), (946, 1090), (946, 880)]
            for w_ in (wl, wr):
                c.drawPath(path_of(w_), P("#0B0B0B", 0.5 * a, stroke=13))
                c.drawPath(path_of(w_), P("#64748B", clamp(ks * 1.5) * a, stroke=7))
                beads(c, w_, t, n=6, speed=0.5, r=6, col=ORG, a=a, on=ends, glow=0.4)
            tp = T["pulse7"]
            up = prog(t, tp, tp + 0.5)
            if 0.0 < up < 1.0:
                for w_ in (wl, wr):
                    px, py = along(w_, e_out(up))
                    c.drawCircle(px, py, 15, P("#FEF08A", 0.95 * a))
                    add_glow(c, px, py, 70, "#FDE68A", 0.8 * a)
            zz = prog(t, tp + 0.5, tp + 0.56) * (1 - prog(t, tp + 0.85, tp + 1.0))
            if zz > 0.02:
                rng = random.Random(int(t * 30))
                pts = [(178 + (902 - 178) * j / 14.0, yt + (rng.uniform(-30, 30) if 0 < j < 14 else 0)) for j in range(15)]
                c.drawPath(path_of(pts), P("#FEF9C3", 0.95 * zz * a, stroke=9))
                add_glow(c, 540, yt, 330, "#FDE68A", 0.35 * zz * a)
        self._end(c)

    def ui_strike(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("pushc", s("break3") + 0.1, CYAN, 46), ("matchc", T["match6"] - 0.4, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["match6"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["match6"], 1.0)
        else:
            self.seq([("warmc", s("fix3") + 0.1, CYAN, 44), ("pulsec", T["pulse7"] - 0.3, GOOD, 42)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: mercury (the silver drop and the sapling; the treaty)
    def draw_mercury(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if ph == "break4":
            glass_tube(c, 330, 770, 420, 100, t, atoms=1.0, sc=k, a=a)
            km = e_back(prog(t, T["merc8"] - 0.1, T["merc8"] + 0.4))
            arrow(c, 330, 850, 330, 925, GOLD, clamp(km * 1.5), w=7, head=20)
            mercury_drop(c, 330, 1060, 60 * clamp(km), clamp(km * 1.5), t)
            self.say(c, "u_merc", 330, 1130, 38, "#E2E8F0", a=clamp(km * 1.5))
            dr = prog(t, T["harms8"] - 0.1, T["harms8"] + 0.9)
            sapling(c, 760, 1010, 1.0 * k, a, droop=dr)
            ka = e_back(prog(t, T["harms8"] + 0.15, T["harms8"] + 0.5))
            alert_tri(c, 760, 720, clamp(ka), 1.0)
        else:
            globe(c, 380, 900, 118, a, t)
            n = 8
            for i in range(n):
                ang = math.radians(-90 + 360.0 * i / n)
                u = e_back(prog(t, T["count9"] + 0.14 * i, T["count9"] + 0.14 * i + 0.35))
                if u > 0.01:
                    px, py = 380 + 188 * math.cos(ang), 900 + 188 * math.sin(ang)
                    col = ("#38BDF8", "#F472B6", "#FBBF24", "#34D399")[i % 4]
                    c.drawCircle(px, py, 27 * clamp(u), P(col, a))
                    c.drawCircle(px, py, 27 * clamp(u), P("#0B1220", 0.8 * a, stroke=3))
                    check_mark(c, px, py + 2, clamp(u), 1.0, size=11, lw=6)
            kc = e_back(prog(t, T["dates9"] - 0.15, T["dates9"] + 0.4))
            calendar_page(c, 820, 900, 0.95 * clamp(kc), clamp(kc * 1.5), mark=prog(t, T["dates9"] + 0.2, T["dates9"] + 0.6))
            self.say(c, "u_dates", 820, 1100, 36, GOLD, a=clamp(kc * 1.5))
        self._end(c)

    def ui_mercury(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("costc", s("break4") + 0.1, CYAN, 46), ("mercc", T["harms8"] - 0.4, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["harms8"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["harms8"], 1.0)
        else:
            self.seq([("treatc", s("fix4") + 0.1, CYAN, 44), ("endc", T["agreed9"] - 0.3, GOOD, 46)], s("cta") - 0.1)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: stat (a timeline from 1938 to 2027)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        mx = (lambda x: W - x) if self.rtl else (lambda x: x)
        xa, xb, yl = mx(250), mx(830), 1040
        c.drawLine(mx(140), yl, mx(940), yl, P("#0B0B0B", 0.5 * a, stroke=14))
        c.drawLine(mx(140), yl, mx(940), yl, P("#64748B", a, stroke=8))
        for i in range(10):
            xx = lerp(xa, xb, i / 9.0)
            c.drawLine(xx, yl - 16, xx, yl + 16, P("#CBD5E1", 0.8 * a, stroke=4))
        up = prog(t, T["nine12"] + 0.25, T["twenty12"] + 0.1)
        px = lerp(xa, xb, e_io(up))
        c.drawLine(xa, yl, px, yl, P(GOLD, a, stroke=10))
        c.drawCircle(px, yl, 17, P(GOLD, a))
        c.drawCircle(xa, yl, 24, P("#34D399", a))
        c.drawCircle(xb, yl, 24, P("#EF4444", prog(t, T["twenty12"] - 0.1, T["twenty12"] + 0.3) * a))
        c.drawCircle(xb, yl, 24, P("#E2E8F0", a, stroke=4))
        tube_icon(c, xa, 820, 0.78 * k, a, t, glow=0.55)
        self.say(c, "u_sale", xa, 1130, 36, "#E2E8F0", a=clamp(prog(t, T["sale12"], T["sale12"] + 0.3) * 1.5))
        kx = prog(t, T["twenty12"] - 0.1, T["twenty12"] + 0.4)
        tube_icon(c, xb, 820, 0.78 * k, a, t, glow=0.55 - 0.5 * kx)
        xmark(c, xb, 820, clamp(e_back(prog(t, T["twenty12"] + 0.2, T["twenty12"] + 0.5))), 1.0, size=44, lw=14)
        self.say(c, "u_end", xb, 1130, 36, "#E2E8F0", a=clamp(kx * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: tag (the tube flickers as if thinking)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        fl = flick(t, T["flick14"] - 0.2, T["think14"] + 0.4)
        tube_icon(c, 540, 960, 2.0 * k, a, t, glow=fl)
        tube_face(c, 540, 962, 0.85 * k, a, t, happy=1.0 if t > T["think14"] + 0.5 else 0.0)
        kb = e_back(prog(t, T["flick14"] - 0.1, T["flick14"] + 0.4))
        if kb > 0.01:
            for dx, dy, r_ in ((70, -90, 9), (100, -135, 13), (140, -185, 18)):
                c.drawCircle(540 + 150 + dx * 0.4, 960 + dy - 20, r_ * kb, P("#E2E8F0", 0.95 * clamp(kb)))
            cloud_blob(c, 800, 700, 0.95 * clamp(kb), "#E2E8F0", a=clamp(kb * 1.5), t=t)
            for i in range(3):
                c.drawCircle(762 + 38 * i, 706, 9, P("#475569", clamp(kb * 1.5) * (0.35 + 0.65 * ((t * 1.6 - i * 0.33) % 1.0))))
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["think14"] - 0.3, CYAN, 42)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["tube0"], sfx.pop(5), -6), (T["light0"], sfx.hum(1.4, 120.0), -14),
              (T["cannot0"], sfx.pop(6), -6), (T["cannot0"] + 0.25, sfx.click(7), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["merc1"], sfx.pop(25), -6), (T["why1"], sfx.pop(26), -6),
               (T["white1"], sfx.charge_up(0.7), -10), (T["white1"] + 0.3, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["coat3"], sfx.pop(31), -6), (T["pow3"], sfx.pop(32), -6),
               (T["invis3"], sfx.pop(33), -6), (T["glows3"], sfx.sparkle(0.9, 8, 34), -6), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["cur4"], sfx.pop(41), -6), (T["thr4"], sfx.riser(1.0, 42), -12),
               (T["run4"], sfx.womp(), -10), (T["run4"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["bal5"], sfx.thud(0.4, 46), -4), (T["holds5"], sfx.pop(47), -6),
               (T["tap5"], sfx.pop(48), -6), (T["tap5"] + 0.2, sfx.hiss(1.0, 49), -16), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 54), -6), (T["glow6"], sfx.pop(55), -6), (T["push6"], sfx.pop(56), -6),
               (T["match6"], sfx.sizzle(0.7, 57), -8), (T["match6"] + 0.4, sfx.womp(), -10), (T["match6"] + 0.5, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 58), -6), (T["start7"], sfx.pop(59), -6), (T["warms7"], sfx.hum(1.4, 180.0), -14),
               (T["pulse7"], sfx.whoosh(0.4, True, 60), -8), (T["pulse7"] + 0.5, sfx.snap(61), -2), (T["lit7"], sfx.sparkle(0.9, 8, 62), -6),
               (T["lit7"] + 0.1, sfx.buzz(0.5), -12), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["cost8"], sfx.pop(64), -6), (T["merc8"], sfx.pop(65), -6),
               (T["harms8"], sfx.womp(), -10), (T["harms8"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 66), -6), (T["count9"], sfx.pop(67), -6), (T["treaty9"], sfx.pop(68), -6),
               (T["agreed9"], sfx.click(69), -6), (T["dates9"], sfx.pop(70), -6), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["box10"], sfx.thud(0.4, 94), -4),
               (T["box10"] + 0.1, sfx.sparkle(0.8, 8, 95), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 96), -6), (T["white11"], sfx.pop(97), -6), (T["pow11"], sfx.pop(98), -6),
               (T["trans11"], sfx.sparkle(0.9, 8, 99), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3),
               (T["s2"] + 0.2, sfx.power_down(0.9), -10)]
        ev += [(T["cong2"], sfx.pop(103), -2), (T["cong2"], sfx.sparkle(1.4, 18, 104), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 105), -6)]
        ev += [(T["flick14"] + 0.18 * i, sfx.tick(), -8) for i in range(6)]
        ev += [(T["think14"], sfx.pop(107), -4), (T["think14"] + 0.9, sfx.buzz(0.4), -12)]
        return ev


NAME = "fluorescent"
EPISODE = Fluorescent
