"""Episode 152 - the day-night mirror (a rear-view mirror's glass is a thin wedge: the front surface reflects a weak picture
(about 4 percent of the light) and the silvered back a strong one; the flip tab tilts the mirror so the strong picture swings
away from the eyes and only the dim one reaches them; by day you flip it back, at night a dim copy still shows headlights;
flip-tab mirrors began in the 1930s, a carmaker used a magnet to flip it in 1959, today an electric current darkens the glass
itself - the researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up mirror and car, no brand, no faces
(an eye icon only).

Sets: road (hook, cta, closer, break4, tag: the mirror seen from the driver's seat with a bright and a dim picture of the
road; break4: a hand reaches for the tab; tag: the car behind with blinding lights), side (break1, break2, fix2, reveal: the
side view - a car behind, the wedge mirror, the eye; the tab tilts the mirror), wedge (fix1: the glass cross-section zoomed,
a weak ray off the front and a strong ray off the shiny back), dn (break3, fix3: a day panel and a night panel seen in the
dim mirror), auto (fix4: a magnet flips the tab in 1959, an electric current darkens the glass today), facts (stat: a light bar
with the 4 percent and a short timeline).
"""
from v2_base import *  # noqa: F401,F403

RED = "#FF4D4F"
CYAN = "#7DD3FC"
GREEN = "#34D399"
GOLD = "#FBBF24"
ORANGE = "#FF9F43"
BG = ["#0B1030", "#141C48", "#0B1030"]

# ---------------------------------------------------------------------------------------------- the optics (side view)
M = (300.0, 760.0)           # where the beam meets the mirror
HL = (862.0, 575.0)          # the lamp of the car behind
EYE = (862.0, 945.0)         # the driver's eye
HALF = 190.0                 # half the height of the glass
AW = math.radians(3.2)       # wedge angle used for the rays
TANA = math.tan(AW)
TANV = 0.12                  # the wedge as drawn (a bit exaggerated)
T0 = 44.0
T0V = T0 + HALF * (math.tan(math.radians(3.2)) - 0.12)     # drawn thickness at the top (equal to the traced one at the middle)
GL = 1.5


def rot(v, a):
    ca, sa = math.cos(a), math.sin(a)
    return (v[0] * ca - v[1] * sa, v[0] * sa + v[1] * ca)


def trace(delta):
    """Rays for a mirror turned by delta radians (clockwise positive): the weak one off the front face, the strong one
    in through the glass, off the silvered back and out again.  Returns world points and directions."""
    d = (M[0] - HL[0], M[1] - HL[1])
    ln = math.hypot(*d)
    d = (d[0] / ln, d[1] / ln)
    dl = rot(d, -delta)
    wl = (-dl[0], dl[1])
    th_i = math.atan2(dl[1], -dl[0])
    th_t = math.asin(math.sin(th_i) / GL)
    din = (-math.cos(th_t), math.sin(th_t))
    s = (T0 + HALF * TANA) / (math.cos(th_t) - TANA * math.sin(th_t))
    B = (din[0] * s, din[1] * s)
    nb = (math.cos(AW), math.sin(AW))
    dd = din[0] * nb[0] + din[1] * nb[1]
    dr = (din[0] - 2 * dd * nb[0], din[1] - 2 * dd * nb[1])
    s2 = -B[0] / dr[0]
    X = (B[0] + dr[0] * s2, B[1] + dr[1] * s2)
    th_g = math.atan2(dr[1], dr[0])
    th_o = math.asin(max(-1.0, min(1.0, GL * math.sin(th_g))))
    so = (math.cos(th_o), math.sin(th_o))

    def w(p):
        q = rot(p, delta)
        return (M[0] + q[0], M[1] + q[1])
    return {"weak_d": rot(wl, delta), "B": w(B), "X": w(X), "strong_d": rot(so, delta), "din": d}


def _day_delta():
    lo, hi = -0.4, 0.1
    for _ in range(60):
        mid = (lo + hi) / 2
        r = trace(mid)
        x0, y0 = r["X"]
        y = y0 + (EYE[0] - x0) * r["strong_d"][1] / r["strong_d"][0]
        if y - EYE[1] > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


D_DAY = _day_delta()          # the mirror at its day position: the strong ray lands on the eye
D_NIGHT = 0.0                 # tilted by the tab: the weak ray lands on the eye


def ray(c, x0, y0, x1, y1, w, col, a=1.0):
    if a <= 0.01:
        return
    c.drawLine(x0, y0, x1, y1, P(col, 0.20 * a, stroke=w * 3.4))
    c.drawLine(x0, y0, x1, y1, P(col, 0.55 * a, stroke=w * 1.7))
    c.drawLine(x0, y0, x1, y1, P("#FFFFFF", a, stroke=w))


def lamp_glow(c, x, y, r, a=1.0, col="#FFF1C4"):
    if a <= 0.01:
        return
    add_glow(c, x, y, r * 4.2, col, 0.55 * a)
    add_glow(c, x, y, r * 2.0, "#FFFFFF", 0.7 * a)
    c.drawCircle(x, y, r, P("#FFFFFF", a))
    c.drawCircle(x, y, r * 0.55, P("#FFF6D6", a))


def eye_icon(c, x, y, s=1.0, strain=0.0, look=(-1.0, 0.3), a=1.0):
    """An eye on its own (no face): an almond with an iris looking along `look`; strain 0..1 reddens it and squints."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    almond = skia.Path()
    almond.moveTo(-74, 0)
    almond.quadTo(0, -66, 74, 0)
    almond.quadTo(0, 66, -74, 0)
    almond.close()
    c.drawPath(almond, lin_paint(0, -60, 0, 60, [(mix("#F8FAFF", "#FFC4C4", strain), a), (mix("#DCE4FF", "#FF8E8E", strain), a)]))
    c.save()
    c.clipPath(almond, doAntiAlias=True)
    ix, iy = look[0] * 16, look[1] * 10
    c.drawCircle(ix, iy, 33, rad_paint(ix - 8, iy - 8, 44, [(mix("#8CC8FF", "#C95A5A", strain), a), (mix("#2B6CC4", "#7A1F1F", strain), a)]))
    pr = 15 - 7 * strain
    c.drawCircle(ix, iy, pr, P("#05070F", a))
    c.drawCircle(ix - 9, iy - 10, 6, P("#FFFFFF", 0.9 * a))
    if strain > 0.05:
        for k in range(6):
            sg = -1 if k < 3 else 1
            yy = -10 + (k % 3) * 14
            c.drawLine(sg * 70, yy * 0.3, sg * (34 + 8 * (k % 3)), yy, P("#E23B3B", 0.55 * strain * a, stroke=2.5))
        lid = -66 + 52 * strain
        c.drawRect(R(-80, -70, 160, lid + 70), P("#1A2040", 0.96 * a))
        c.drawLine(-80, lid, 80, lid, P("#0A0D1E", a, stroke=5))
    c.restore()
    c.drawPath(almond, P(mix("#E2E8F0", "#FF6B6B", strain), a, stroke=4))
    if strain > 0.05:
        for k in range(7):
            an = math.radians(-150 + k * 20)
            c.drawLine(math.cos(an) * 90, math.sin(an) * 78, math.cos(an) * 118, math.sin(an) * 104, P("#FFB4B4", 0.85 * strain * a, stroke=5))
    c.restore()


def car_silhouette(c, x, y, s=1.0, a=1.0, lamp=1.0, face=-1):
    """The car behind, a dark side view; the front (with the lamp) points to `face` (-1 left)."""
    c.save()
    c.translate(x, y)
    c.scale(-face * s, s)
    body = skia.Path()
    body.moveTo(-170, 0)
    body.lineTo(-170, -60)
    body.quadTo(-165, -80, -130, -84)
    body.lineTo(-70, -92)
    body.quadTo(-40, -150, 10, -150)
    body.lineTo(80, -150)
    body.quadTo(125, -146, 150, -88)
    body.quadTo(175, -80, 178, -50)
    body.lineTo(178, 0)
    body.close()
    c.drawPath(body, lin_paint(0, -150, 0, 0, [("#1B2142", a), ("#0A0D1E", a)]))
    c.drawPath(body, P("#8FA2D8", 0.5 * a, stroke=3))
    c.drawPath(skia.Path.Polygon([skia.Point(-50, -96), skia.Point(-24, -138), skia.Point(60, -140), skia.Point(60, -96)], True),
               P("#2E3966", 0.9 * a))
    for wx in (-100, 100):
        c.drawCircle(wx, 6, 30, P("#05070F", a))
        c.drawCircle(wx, 6, 30, P("#8FA2D8", 0.6 * a, stroke=3))
    c.restore()
    lamp_glow(c, x + face * 160 * s, y - 56 * s, 14 * s, a * lamp)


def road_scene(c, cx, cy, w, h, t, car_s=1.0, glow=1.0, a=1.0, day=0.0, layer="all"):
    """The road behind as it shows in the mirror (call inside a clip): sky, road in perspective, the car behind with its lamps."""
    top, bot = cy - h / 2, cy + h / 2
    hz = cy - h * 0.06
    sky_a = mix("#04061A", "#7FB6F5", day)
    sky_b = mix("#101A4A", "#D6ECFF", day)
    if layer == "all":
        c.drawRect(R(cx - w / 2, top, w, hz - top + 2), lin_paint(0, top, 0, hz, [(sky_a, a), (sky_b, a)]))
    road = skia.Path()
    road.moveTo(cx - 14, hz)
    road.lineTo(cx + 14, hz)
    road.lineTo(cx + w * 0.62, bot + 4)
    road.lineTo(cx - w * 0.62, bot + 4)
    road.close()
    if layer == "all":
        c.drawRect(R(cx - w / 2, hz, w, bot - hz + 4), P(mix("#0A0E24", "#7A8396", day), a))
        c.drawPath(road, lin_paint(0, hz, 0, bot, [(mix("#10163A", "#8A93A8", day), a), (mix("#1C2550", "#5D667C", day), a)]))
        for k in range(8):
            u = ((k + (t * 0.9) % 1.0) / 8.0)
            v0, v1 = u ** 1.8, min(1.0, (u + 0.05) ** 1.8)
            y0, y1 = hz + (bot - hz) * v0, hz + (bot - hz) * v1
            c.drawLine(cx, y0, cx, y1, P("#FFFFFF", 0.45 * a, stroke=2 + 9 * v1))
        for sx in (-1, 1):
            c.drawLine(cx + sx * 16, hz, cx + sx * w * 0.6, bot, P("#E5ECFF", 0.35 * a, stroke=4))
    cw, chh = 0.30 * w * car_s, 0.17 * h * car_s
    yc = hz + (bot - hz) * 0.16 + 20 * car_s
    body = skia.Path()
    body.addRRect(rr(cx - cw / 2, yc - chh, cw, chh, chh * 0.25))
    c.drawPath(body, P("#070A18", a))
    c.drawRRect(rr(cx - cw * 0.34, yc - chh * 1.55, cw * 0.68, chh * 0.65, chh * 0.25), P("#0B0F26", a))
    for sx in (-1, 1):
        lamp_glow(c, cx + sx * cw * 0.33, yc - chh * 0.5, max(5.0, cw * 0.05), a * glow)
        if glow > 0.05:
            add_glow(c, cx + sx * cw * 0.33, yc - chh * 0.5, cw * 0.9, "#FFF1C4", 0.30 * glow * a)


def lamp_pts(cx, cy, w, h, car_s=1.0):
    """Where road_scene puts the two lamps of the car behind."""
    hz = cy - h * 0.06
    bot = cy + h / 2
    cw, chh = 0.30 * w * car_s, 0.17 * h * car_s
    yc = hz + (bot - hz) * 0.16 + 20 * car_s
    return [(cx + sx * cw * 0.33, yc - chh * 0.5) for sx in (-1, 1)]


def mirror_front(c, cx, cy, t, w=780, h=400, picture=None, flip=0.0, a=1.0, tab_s=1.0):
    """The mirror seen from the driver's seat: housing, glass with `picture(c, cx, cy, w, h)` drawn inside, the flip tab."""
    if a <= 0.01:
        return
    c.drawRRect(rr(cx - w / 2 - 38, cy - h / 2 - 34, w + 76, h + 68, 72), P("#000000", 0.4 * a, blur=22))
    c.drawRRect(rr(cx - w / 2 - 38, cy - h / 2 - 34, w + 76, h + 68, 72),
                lin_paint(0, cy - h / 2 - 34, 0, cy + h / 2 + 34, [("#4A5384", a), ("#1B2142", a)]))
    c.drawRRect(rr(cx - w / 2 - 38, cy - h / 2 - 34, w + 76, h + 68, 72), P("#C7D2FE", 0.55 * a, stroke=3))
    glass_p = skia.Path()
    glass_p.addRRect(rr(cx - w / 2, cy - h / 2, w, h, 48))
    c.save()
    c.clipPath(glass_p, doAntiAlias=True)
    c.drawRect(R(cx - w / 2, cy - h / 2, w, h), P("#05070F", a))
    if picture:
        picture(c, cx, cy, w, h)
    c.drawRect(R(cx - w / 2, cy - h / 2, w, h * 0.42), lin_paint(0, cy - h / 2, 0, cy, [("#FFFFFF", 0.10 * a), ("#FFFFFF", 0.0)]))
    c.restore()
    c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 48), P("#DCE4FF", 0.6 * a, stroke=3))
    if tab_s > 0.01:
        tab_front(c, cx, cy + h / 2 + 34, flip, a, tab_s)


def tab_front(c, x, y, flip=0.0, a=1.0, sc=1.0):
    """The little flip tab hanging under the mirror; flip -1..1 swings it."""
    c.save()
    c.translate(x, y - 6)
    c.rotate(18 * flip)
    c.scale(sc, sc)
    c.drawRRect(rr(-15, 0, 30, 70, 14), lin_paint(0, 0, 0, 70, [("#FFE08A", a), ("#D18B0A", a)]))
    c.drawRRect(rr(-15, 0, 30, 70, 14), P("#FFF6D6", 0.8 * a, stroke=2.5))
    c.drawCircle(0, 70, 17, P("#FBBF24", a))
    c.drawCircle(0, 70, 17, P("#FFF6D6", 0.8 * a, stroke=2.5))
    c.restore()


def hand(c, x, y, a=1.0):
    """A hand with the index finger up, (x, y) = the fingertip."""
    if a <= 0.01:
        return
    skin, edge = "#F2C29B", "#B9805A"
    c.drawRRect(rr(x - 60, y + 250, 120, 330, 30), P("#3F5BB5", a))
    c.drawRRect(rr(x - 62, y + 120, 124, 160, 44), P(skin, a))
    c.drawRRect(rr(x - 62, y + 120, 124, 160, 44), P(edge, 0.8 * a, stroke=3))
    c.drawRRect(rr(x - 17, y, 34, 170, 17), P(skin, a))
    c.drawRRect(rr(x - 17, y, 34, 170, 17), P(edge, 0.8 * a, stroke=3))
    c.drawRRect(rr(x - 8, y + 8, 16, 26, 8), P("#FFE4D0", 0.85 * a))
    for k, fx in enumerate((22, 44, 64)):
        c.drawCircle(x + fx - 6, y + 138 + 4 * k, 17, P(skin, a))
        c.drawCircle(x + fx - 6, y + 138 + 4 * k, 17, P(edge, 0.8 * a, stroke=3))
    c.save()
    c.translate(x - 58, y + 190)
    c.rotate(-32)
    c.drawRRect(rr(-14, -46, 28, 72, 14), P(skin, a))
    c.drawRRect(rr(-14, -46, 28, 72, 14), P(edge, 0.8 * a, stroke=3))
    c.restore()


def magnet(c, x, y, s=1.0, a=1.0):
    """A horseshoe magnet, open end up."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-52, -60)
    pth.lineTo(-52, 10)
    pth.addArc(R(-52, -42, 104, 104), 180, -180)
    pth.lineTo(52, -60)
    st = P("#E5484D", a, stroke=34)
    st.setStrokeCap(skia.Paint.kButt_Cap)
    c.drawPath(pth, st)
    for sx in (-1, 1):
        c.drawRect(R(sx * 52 - 17, -60, 34, 24), P("#E8EDFF", a))
    c.restore()


class NightMirror(EpisodeV2):
    BUILD_NO = 152
    LOOK = 3
    FIRST_SET = "road"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.5)
    TITLE = {"en": "DAY-NIGHT MIRROR", "ar_sa": "مراية السيارة"}
    EMPH = {"en": ["BRIGHT", "DIM", "TAB", "WEDGE", "STRONG", "WEAK", "TILTS", "FLIP", "MAGNET", "CURRENT", "DARKENS", "FOLLOW",
                   "CONGRATS", "YOURSELF", "BRIGHTEST", "1959", "4", "1930S", "HURT", "HURTS"],
            "ar_sa": ["قوية", "ضعيفة", "القوية", "الضعيفة", "الزر", "أرفع", "يميل", "يقلبها", "مغناطيس", "تيار", "يغمق", "تابعنا",
                      "مبروك", "بنفسك", "أقوى", "ألف", "أربعة", "الثلاثينات", "تتعب"]}
    KEYS = {"ar_sa": {
        ("hook", "MIRROR"): "مراية", ("hook", "BRIGHT"): "قوية", ("hook", "DIM"): "ضعيفة", ("hook", "ROAD"): "الطريق",
        ("break1", "NIGHT"): "بالليل", ("break1", "HEADLIGHTS"): "أنوار", ("break1", "HURT"): "تتعب", ("break1", "EYES"): "عينك",
        ("break1", "TAB"): "الزر",
        ("fix1", "WEDGE"): "أرفع", ("fix1", "FRONT"): "وجهه", ("fix1", "WEAK"): "ضعيفة", ("fix1", "SHINY"): "اللامع",
        ("fix1", "STRONG"): "قوية",
        ("break2", "STRONG"): "القوية", ("break2", "HURTS"): "تتعب", ("break2", "HOW"): "كيف", ("break2", "LOSE"): "تتخلص",
        ("fix2", "TAB"): "الزر", ("fix2", "TILTS"): "يميل", ("fix2", "STRONG"): "القوية", ("fix2", "SWINGS"): "تروح",
        ("fix2", "AWAY"): "بعيد", ("fix2", "DIM"): "الضعيفة", ("fix2", "STAYS"): "تبقى",
        ("break3", "DIM"): "الضعيفة", ("break3", "USE"): "تنفع", ("break3", "DAY"): "بالنهار", ("break3", "WHY"): "فكيف",
        ("break3", "NIGHT"): "بالليل",
        ("fix3", "FLIP"): "ترجعها", ("fix3", "DAY"): "بالنهار", ("fix3", "NIGHT"): "بالليل", ("fix3", "DARK"): "مظلم",
        ("fix3", "DIM"): "الضعيفة", ("fix3", "HEADLIGHTS"): "الأنوار",
        ("break4", "REACH"): "تمد", ("break4", "FLIP"): "تقلبها", ("break4", "CAN"): "هل", ("break4", "ITSELF"): "نفسها",
        ("fix4", "1959"): "ألف", ("fix4", "MAGNET"): "مغناطيس", ("fix4", "FLIP"): "يقلبها", ("fix4", "TODAY"): "اليوم",
        ("fix4", "CURRENT"): "تيار", ("fix4", "DARKENS"): "يغمق",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "POLARIZED"): "نظارة",
        ("reveal", "TAB"): "الزر", ("reveal", "TILTS"): "يميل", ("reveal", "EYES"): "عينك", ("reveal", "DIM"): "الضعيفة",
        ("reveal", "BRIGHT"): "القوية",
        ("stat", "4"): "أربعة", ("stat", "1930S"): "الثلاثينات",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "CAR"): "السيارة", ("tag", "BEHIND"): "وراك", ("tag", "ALWAYS"): "دايم", ("tag", "BRIGHTEST"): "أقوى"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: polarized sunglasses"),
                   "stat": [("4%", "FRONT REFLECTS"), ("1930s", "FLIP TABS BEGAN")],
                   "L": {"name": "DAY-NIGHT MIRROR", "mirror": "A REAR-VIEW MIRROR", "brightp": "A BRIGHT PICTURE",
                         "dimp": "AND A DIM PICTURE", "bright": "BRIGHT", "dimc": "DIM",
                         "night": "AT NIGHT", "lights": "HEADLIGHTS HURT YOUR EYES", "tabq": "WHAT IS THE LITTLE TAB FOR?",
                         "tab": "TAB",
                         "wedge": "THE GLASS IS A THIN WEDGE", "front": "FRONT: A WEAK PICTURE",
                         "back": "SHINY BACK: A STRONG ONE", "weak": "WEAK", "strong": "STRONG",
                         "stronghurts": "THE STRONG PICTURE STILL HURTS", "lose": "HOW DO YOU LOSE IT?",
                         "tilts": "THE TAB TILTS THE MIRROR", "away": "THE STRONG ONE SWINGS AWAY", "stays": "THE DIM ONE STAYS",
                         "nodayuse": "A DIM MIRROR IS NO USE BY DAY", "whynight": "WHY IS IT FINE AT NIGHT?",
                         "day": "DAY", "nightl": "NIGHT",
                         "flipback": "BY DAY YOU FLIP IT BACK", "dark": "AT NIGHT THE ROAD IS DARK",
                         "copy": "A DIM COPY STILL SHOWS HEADLIGHTS",
                         "reach": "YOU MUST REACH UP AND FLIP IT", "itself": "CAN THE MIRROR FLIP ITSELF?",
                         "magnet": "A MAGNET FLIPS IT", "currentc": "AN ELECTRIC CURRENT DARKENS THE GLASS",
                         "todayl": "TODAY", "tabl": "FLIP TAB", "glassl": "THE GLASS ITSELF",
                         "recap": "THE TAB TILTS THE MIRROR", "recap2": "YOUR EYES GET THE DIM PICTURE",
                         "light": "LIGHT HITS THE GLASS", "frontseg": "FRONT", "backseg": "THE SHINY BACK DOES THE REST",
                         "t1930": "FLIP TAB", "t1959": "MAGNET", "tnow": "ELECTRIC",
                         "tag": "THE CAR BEHIND HAS THE BRIGHTEST LIGHTS", "bl": "BRIGHTEST", "hl": "HEADLIGHTS"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: نظارة شمس"),
                      "stat": [("4%", "الوجه الأمامي يعكس"), ("1930", "بدأ زر القلب")],
                      "L": {"name": "مراية السيارة", "mirror": "مراية السيارة الوسط", "brightp": "صورة قوية",
                            "dimp": "وصورة ضعيفة", "bright": "قوية", "dimc": "ضعيفة",
                            "night": "بالليل", "lights": "الأنوار تتعب عينك", "tabq": "وش الزر الصغير؟", "tab": "الزر",
                            "wedge": "الزجاج أرفع من جهة", "front": "الوجه: صورة ضعيفة", "back": "الظهر اللامع: صورة قوية",
                            "weak": "ضعيفة", "strong": "قوية",
                            "stronghurts": "القوية لسا تتعب عينك", "lose": "كيف تتخلص منها؟",
                            "tilts": "الزر يميّل المراية", "away": "القوية تروح بعيد", "stays": "وتبقى الضعيفة",
                            "nodayuse": "الضعيفة ما تنفع بالنهار", "whynight": "كيف تنفع بالليل؟",
                            "day": "نهار", "nightl": "ليل",
                            "flipback": "بالنهار ترجعها", "dark": "بالليل الطريق مظلم",
                            "copy": "الضعيفة تكفي تبين الأنوار",
                            "reach": "لازم تمد يدك وتقلبها", "itself": "هل تقلب المراية نفسها؟",
                            "magnet": "مغناطيس يقلبها", "currentc": "تيار كهربا يغمّق الزجاج",
                            "todayl": "اليوم", "tabl": "زر القلب", "glassl": "الزجاج نفسه",
                            "recap": "الزر يميّل المراية", "recap2": "فتوصل عينك الضعيفة",
                            "light": "الضوء يضرب الزجاج", "frontseg": "الوجه", "backseg": "الظهر اللامع يعكس الباقي",
                            "t1930": "زر القلب", "t1959": "مغناطيس", "tnow": "كهربا",
                            "tag": "والسيارة اللي وراك أنوارها أقوى", "bl": "أقوى", "hl": "الأنوار"}}}
    CAMS = {"hook": ((540, 960, 1.0), (540, 955, 1.03)), "cta": ((540, 960, 1.0), (540, 955, 1.02)),
            "closer": ((540, 960, 1.0), (540, 950, 1.06)), "break4": ((540, 960, 1.0), (540, 955, 1.02)),
            "tag": ((540, 960, 1.0), (540, 952, 1.04)),
            "break1": ((540, 960, 1.0), (540, 955, 1.02)), "break2": ((540, 960, 1.0), (540, 955, 1.02)),
            "fix2": ((540, 960, 1.0), (540, 955, 1.02)), "reveal": ((540, 960, 1.0), (540, 955, 1.02)),
            "fix1": ((461, 849, 1.8), (459, 848, 1.82)),
            "break3": ((540, 960, 1.0), (540, 955, 1.02)), "fix3": ((540, 960, 1.0), (540, 955, 1.02)),
            "fix4": ((540, 960, 1.0), (540, 955, 1.02)), "stat": ((540, 960, 1.0), (540, 955, 1.02))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "mirror": ("hook", "MIRROR", 0.1), "bright": ("hook", "BRIGHT", 0.4), "dim": ("hook", "DIM", 0.65),
            "road": ("hook", "ROAD", 0.9),
            "night": ("break1", "NIGHT", 0.1), "lights": ("break1", "HEADLIGHTS", 0.25), "hurt": ("break1", "HURT", 0.4),
            "eyes": ("break1", "EYES", 0.5), "tab": ("break1", "TAB", 0.9),
            "wedge": ("fix1", "WEDGE", 0.15), "front": ("fix1", "FRONT", 0.35), "weak": ("fix1", "WEAK", 0.5),
            "shiny": ("fix1", "SHINY", 0.7), "strong": ("fix1", "STRONG", 0.9),
            "strong2": ("break2", "STRONG", 0.2), "hurts": ("break2", "HURTS", 0.4), "how2": ("break2", "HOW", 0.65),
            "lose": ("break2", "LOSE", 0.9),
            "tab2": ("fix2", "TAB", 0.1), "tilts": ("fix2", "TILTS", 0.25), "strong3": ("fix2", "STRONG", 0.4),
            "swings": ("fix2", "SWINGS", 0.55), "away": ("fix2", "AWAY", 0.65), "dim2": ("fix2", "DIM", 0.8),
            "stays": ("fix2", "STAYS", 0.92),
            "dim3": ("break3", "DIM", 0.1), "use": ("break3", "USE", 0.3), "day": ("break3", "DAY", 0.5),
            "why3": ("break3", "WHY", 0.7), "night3": ("break3", "NIGHT", 0.92),
            "flip": ("fix3", "FLIP", 0.12), "day2": ("fix3", "DAY", 0.3), "night4": ("fix3", "NIGHT", 0.5),
            "dark": ("fix3", "DARK", 0.65), "dim4": ("fix3", "DIM", 0.78), "lights3": ("fix3", "HEADLIGHTS", 0.93),
            "reach": ("break4", "REACH", 0.2), "flip5": ("break4", "FLIP", 0.4), "can": ("break4", "CAN", 0.65),
            "itself": ("break4", "ITSELF", 0.92),
            "y1959": ("fix4", "1959", 0.15), "magnet": ("fix4", "MAGNET", 0.3), "flip6": ("fix4", "FLIP", 0.45),
            "today": ("fix4", "TODAY", 0.6), "current": ("fix4", "CURRENT", 0.75), "darkens": ("fix4", "DARKENS", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "polar": ("cta", "POLARIZED", 0.9),
            "tab5": ("reveal", "TAB", 0.1), "tilts5": ("reveal", "TILTS", 0.25), "eyes5": ("reveal", "EYES", 0.55),
            "dim5": ("reveal", "DIM", 0.75), "bright5": ("reveal", "BRIGHT", 0.92),
            "s1": ("stat", "4", 0.3), "s2": ("stat", "1930S", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "car": ("tag", "CAR", 0.2), "behind": ("tag", "BEHIND", 0.4), "always": ("tag", "ALWAYS", 0.6),
            "brightest": ("tag", "BRIGHTEST", 0.85)})
        T["lights"] = max(T["lights"], T["night"] + 0.3)
        T["hurt"] = max(T["hurt"], T["lights"] + 0.6)
        T["tab"] = max(T["tab"], T["hurt"] + 0.9, s("break1") + 2.6)
        T["front"] = max(T["front"], T["wedge"] + 0.5)
        T["weak"] = max(T["weak"], T["front"] + 0.5)
        T["shiny"] = max(T["shiny"], T["weak"] + 0.6)
        T["strong"] = max(T["strong"], T["shiny"] + 0.5)
        T["hurts"] = max(T["hurts"], s("break2") + 0.8)
        T["how2"] = max(T["how2"], T["hurts"] + 0.5)
        T["lose"] = max(T["lose"], T["how2"] + 0.5)
        T["tilts"] = max(T["tilts"], s("fix2") + 0.5)
        T["swings"] = max(T["swings"], T["tilts"] + 0.9)
        T["dim2"] = max(T["dim2"], T["swings"] + 0.7)
        T["fix2end"] = min(T["dim2"] + 1.3, s("break3") - 0.4)
        T["fix1end"] = min(T["strong"] + 1.1, s("break2") - 0.4)
        T["fix1end"] = max(T["fix1end"], T["strong"] + 0.4)
        T["fix2end"] = max(T["fix2end"], T["dim2"] + 0.3)
        T["dim3"] = max(T["dim3"], s("break3") + 0.4)
        T["use"] = max(T["use"], T["dim3"] + 0.5)
        T["day"] = max(T["day"], T["use"] + 0.4)
        T["why3"] = max(T["why3"], T["day"] + 0.5, s("break3") + 1.6)
        T["night3"] = max(T["night3"], T["why3"] + 0.4)
        T["flip"] = max(T["flip"], s("fix3") + 0.3)
        T["dark"] = max(T["dark"], T["flip"] + 0.9)
        T["dim4"] = max(T["dim4"], T["dark"] + 0.4)
        T["lights3"] = max(T["lights3"], T["dim4"] + 0.4)
        T["fix3end"] = min(T["lights3"] + 0.9, s("break4") - 0.4)
        T["reach"] = max(T["reach"], s("break4") + 0.4)
        T["flip5"] = max(T["flip5"], T["reach"] + 0.7)
        T["can"] = max(T["can"], T["flip5"] + 0.8)
        T["itself"] = max(T["itself"], T["can"] + 0.4)
        T["magnet"] = max(T["magnet"], T["y1959"] + 0.5)
        T["flip6"] = max(T["flip6"], T["magnet"] + 0.4)
        T["today"] = max(T["today"], T["flip6"] + 0.5)
        T["current"] = max(T["current"], T["today"] + 0.5)
        T["darkens"] = max(T["darkens"], T["current"] + 0.5)
        T["fix4end"] = min(T["darkens"] + 1.2, self.tl.pause_start - 0.05)
        T["tilts5"] = max(T["tilts5"], T["tab5"] + 0.4)
        T["eyes5"] = max(T["eyes5"], T["tilts5"] + 0.4)
        T["s2"] = max(T["s2"], T["s1"] + 0.6)
        T["always"] = max(T["always"], T["behind"] + 0.3)
        T["brightest"] = max(T["brightest"], T["always"] + 0.3)
        self.cut(s("break1") - 0.12, "side", 1)
        self.cut(s("fix1") - 0.12, "wedge", -1)
        self.cut(s("break2") - 0.12, "side", 1)
        self.cut(s("fix2") - 0.12, "side", -1)
        self.cut(s("break3") - 0.12, "dn", 1)
        self.cut(s("break4") - 0.12, "road", -1)
        self.cut(s("fix4") - 0.12, "auto", 1)
        self.cut(s("cta") - 0.12, "road", -1)
        self.cut(s("reveal") - 0.12, "side", 1)
        self.cut(s("stat") - 0.12, "facts", -1)
        self.cut(s("closer") - 0.12, "road", 1)
        self.cut(s("tag") - 0.2, "road", -1)
        self.spans = [(T["tab"], T["fix1end"]), (T["how2"], T["fix2end"]), (T["why3"], T["fix3end"]), (T["itself"], T["fix4end"])]
        self.shakes = [(T["tab"] - 0.1, 0.3, 5), (T["strong"], 0.25, 4), (T["how2"] - 0.1, 0.3, 5), (T["tilts"] + 0.5, 0.3, 5),
                       (T["why3"] - 0.1, 0.3, 5), (T["flip"], 0.25, 4), (T["itself"] - 0.1, 0.3, 5), (T["magnet"], 0.3, 5),
                       (T["darkens"], 0.25, 4), (T["s1"], 0.3, 5), (T["s2"], 0.3, 5), (s("closer") + 0.2, 0.35, 6),
                       (T["brightest"], 0.4, 7)]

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
        c0, c1 = self.CAMS[ph]
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    def bg(self, c, t, stars=0.6):
        vrect(c, 0, 0, W, 1260, BG, [0.0, 0.5, 1.0])
        v2.stars(c, W, H, t, stars, dx=-t * 6)

    def foot(self, c, col="#05070F"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", col]))

    def say(self, c, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        s_ = self.L.get(key, key)
        if self.rtl:
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    def ui_common(self, c, t, tw):
        """Two stat cards, centred (the base draws three)."""
        T, tl = self.T, self.tl
        bt = 1 - prog(t, tl.s("closer") - 0.1, tl.s("closer") + 0.3)
        xs = (690, 390) if self.rtl else (390, 690)
        for (big, small), x, key, col in zip(self.tx["stat"], xs, ("s1", "s2"), self.STAT_COLORS):
            if key in T:
                v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col)
        if "cong2" in T:
            fx.confetti(c, W, H, t, T["cong2"], 2.6)
        pz = prog(t, T["pause"], T["pause"] + 0.25) * (1 - prog(t, tl.s("cta") + 0.55, tl.s("cta") + 0.85))
        v2.pause_overlay(c, W, H, pz)
        if "follow" in T:
            pill = prog(t, T["follow"] - 0.15, T["follow"] + 0.2) * (1 - prog(t, tl.e("cta") + 0.1, tl.e("cta") + 0.4))
            v2.follow_pill(c, W, self.tx["follow"][0], self.tx["follow"][1], pill, rtl=self.rtl)

    # ------------------------------------------------------------------ set: road (hook, cta, closer, break4, tag)
    def draw_road(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "cta", "closer", "break4", "tag"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        cx, cy = 540, 800
        a_s, a_w, flip, car_s, blind, sc = 1.0, 1.0, 0.3 * math.sin(t * 1.4), 1.0, 0.0, 1.0
        if ph == "hook":
            sc = lerp(0.88, 1.0, e_back(prog(t, s("hook") + 0.05, s("hook") + 0.5)))
            a_s = prog(t, s("hook") + 0.3, s("hook") + 0.8)
            a_w = prog(t, T["dim"] - 0.05, T["dim"] + 0.25)
            flip = 0.0
        elif ph == "break4":
            cy = 690
            fk = e_io(prog(t, T["flip5"] - 0.05, T["flip5"] + 0.3))
            flip = fk
            a_s = lerp(1.0, 0.16, fk)
        elif ph == "tag":
            car_s = lerp(1.0, 2.2, e_in(prog(t, T["car"], T["brightest"])))
            blind = bump(t, T["brightest"] - 0.1, T["brightest"] + 1.3)
            flip = 0.0

        def pic(c_, cx_, cy_, w_, h_):
            if a_s > 0.01:
                road_scene(c_, cx_, cy_, w_, h_, t, car_s=car_s, glow=1.0, a=a_s)
            if a_w > 0.01:
                c_.save()
                c_.translate(-34, -22)
                road_scene(c_, cx_, cy_, w_, h_, t, car_s=car_s, glow=1.0, a=0.42 * a_w, layer="car")
                c_.restore()
        c.save()
        c.translate(cx, cy)
        c.scale(sc, sc)
        c.translate(-cx, -cy)
        mirror_front(c, cx, cy, t, 780, 400, pic, flip)
        c.restore()
        if ph == "break4":
            reach = e_out(prog(t, T["reach"] - 0.2, T["reach"] + 0.6))
            leave = e_in(prog(t, T["flip5"] + 0.5, T["flip5"] + 1.3))
            poke = bump(t, T["flip5"] - 0.12, T["flip5"] + 0.25)
            ty = lerp(1560, 1010, reach) + 480 * leave - 22 * poke
            c.save()
            c.translate(540, ty)
            c.scale(0.8, 0.8)
            c.translate(-540, -ty)
            hand(c, 540, ty, 1.0)
            c.restore()
            q = e_back(prog(t, T["itself"] - 0.1, T["itself"] + 0.3))
            if q > 0.01:
                text(c, "?", 850, 1090, 170 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
        if blind > 0.01:
            for sx in (-1, 1):
                add_glow(c, cx + sx * 120, cy + 30, 520, "#FFF1C4", 0.55 * blind)
        c.restore()
        self.foot(c)

    def ui_road(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            cam = self.cam_for("hook", tw)
            self.chip(540, 330, "mirror", T["mirror"] - 0.2, T["bright"] - 0.2, accent=CYAN, size=48)
            self.chip(540, 330, "brightp", T["bright"] - 0.2, T["dim"] - 0.2, accent=GOLD, size=48)
            self.chip(540, 330, "dimp", T["dim"] - 0.2, s("break1") - 0.1, accent=CYAN, size=48)
            ax, ay = self.to_screen(cam, 617, 798)
            self.label(ax, ay, 790, 480, "bright", T["bright"] + 0.1, s("break1") - 0.2, accent=GOLD, size=34)
            ax, ay = self.to_screen(cam, 429, 776)
            self.label(ax, ay, 290, 480, "dimc", T["dim"] + 0.1, s("break1") - 0.2, accent=CYAN, size=34)
        elif ph == "break4":
            self.chip(540, 330, "reach", T["reach"] - 0.2, T["can"] - 0.2, accent=ORANGE, size=42)
            self.chip(540, 330, "itself", T["can"] - 0.2, s("fix4") - 0.1, accent=WARN, size=44)
            self.badge("alert", T["itself"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["itself"], 1.0)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=60)
        elif ph == "tag":
            self.chip(540, 330, "tag", T["car"] - 0.2, self.duration + 1, accent=HILITE, size=34)

    # ------------------------------------------------------------------ the wedge mirror in cross-section
    def glass_wedge(self, c, delta, a=1.0, hf=0.0, hb=0.0, pulse=0.0, dims=0.0, t=0.0):
        """The mirror glass at M, turned by delta; hf / hb light up the front / back faces; pulse rings the tab knob."""
        c.save()
        c.translate(*M)
        c.rotate(math.degrees(delta))
        bk = T0V + 2 * HALF * TANV
        hs = skia.Path()
        hs.moveTo(-150, -HALF - 22)
        hs.lineTo(-T0V - 5, -HALF - 22)
        hs.lineTo(-T0V - 5, -HALF)
        hs.lineTo(-bk - 5, HALF)
        hs.lineTo(-bk - 5, HALF + 22)
        hs.lineTo(-150, HALF + 22)
        hs.close()
        c.drawPath(hs, lin_paint(-150, 0, -30, 0, [("#262E5C", a), ("#141935", a)]))
        c.drawPath(hs, P("#8FA2D8", 0.5 * a, stroke=3))
        gl = skia.Path()
        gl.moveTo(0, -HALF)
        gl.lineTo(0, HALF)
        gl.lineTo(-bk, HALF)
        gl.lineTo(-T0V, -HALF)
        gl.close()
        c.drawPath(gl, lin_paint(-bk, 0, 0, 0, [("#9CC8FF", 0.38 * a), ("#E3F0FF", 0.62 * a)]))
        c.drawPath(gl, P("#DCE9FF", 0.9 * a, stroke=3))
        c.drawLine(-T0V, -HALF, -bk, HALF, P("#EEF2FF", a, stroke=7))
        if hf > 0.01:
            c.drawLine(0, -HALF, 0, HALF, P(CYAN, 0.35 * hf, stroke=22))
            c.drawLine(0, -HALF, 0, HALF, P(CYAN, hf, stroke=8))
        if hb > 0.01:
            c.drawLine(-T0V, -HALF, -bk, HALF, P(GOLD, 0.35 * hb, stroke=22))
            c.drawLine(-T0V, -HALF, -bk, HALF, P(GOLD, hb, stroke=9))
        c.drawRRect(rr(-70, HALF + 8, 140, 26, 12), lin_paint(0, HALF + 8, 0, HALF + 34, [("#FFE08A", a), ("#D18B0A", a)]))
        c.drawCircle(60, HALF + 21, 17, P("#FBBF24", a))
        c.drawCircle(60, HALF + 21, 17, P("#FFF6D6", 0.8 * a, stroke=2.5))
        if pulse > 0.01:
            c.drawCircle(60, HALF + 21, 24 + 22 * (1 - pulse), P(GOLD, 0.9 * pulse, stroke=5))
            add_glow(c, 60, HALF + 21, 70, GOLD, 0.6 * pulse)
        if dims > 0.01:
            for yy, th_ in ((-HALF - 40, T0V), (HALF + 62, bk)):
                c.drawLine(-th_, yy, 0, yy, P(GOLD, 0.95 * dims, stroke=5))
                for xx in (-th_, 0):
                    c.drawLine(xx, yy - 12, xx, yy + 12, P(GOLD, 0.95 * dims, stroke=5))
        c.restore()

    def beams(self, c, delta, a_in, a_weak, a_strong, x_end):
        r = trace(delta)
        if a_in > 0.01:
            cone = skia.Path()
            cone.moveTo(*HL)
            cone.lineTo(M[0] - 6, M[1] - 150)
            cone.lineTo(M[0] - 6, M[1] + 150)
            cone.close()
            c.drawPath(cone, lin_paint(HL[0], HL[1], M[0], M[1], [("#FFF1C4", 0.0), ("#FFF1C4", 0.20 * a_in)]))
            ray(c, HL[0], HL[1], M[0], M[1], 6, "#FFF1C4", a_in)
        wd = r["weak_d"]
        ray(c, M[0], M[1], x_end, M[1] + (x_end - M[0]) * wd[1] / wd[0], 4, "#9CC8FF", 0.8 * a_weak)
        if a_strong > 0.01:
            bx, by = r["B"]
            xx, xy = r["X"]
            sd = r["strong_d"]
            ray(c, M[0], M[1], bx, by, 3.5, "#FFE9A8", 0.85 * a_strong)
            ray(c, bx, by, xx, xy, 3.5, "#FFE9A8", 0.85 * a_strong)
            ray(c, xx, xy, x_end, xy + (x_end - xx) * sd[1] / sd[0], 9, "#FFF1C4", a_strong)
        return r

    # ------------------------------------------------------------------ set: side (break1, break2, fix2, reveal)
    def draw_side(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break1", "break2", "fix2", "reveal"):
            ph = "break1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph in ("break1", "break2"):
            delta, strain = D_DAY, 1.0
        elif ph == "fix2":
            delta = lerp(D_DAY, D_NIGHT, e_io(prog(t, T["tilts"] + 0.1, T["tilts"] + 0.9)))
            strain = 1 - e_io(prog(t, T["swings"] - 0.1, T["swings"] + 0.8))
        else:
            delta, strain = D_NIGHT, 0.0
        lamp = prog(t, T["lights"] - 0.3, T["lights"] + 0.1) if ph == "break1" else 1.0
        a_ray = prog(t, T["lights"] + 0.1, T["lights"] + 0.5) if ph == "break1" else 1.0
        if ph == "break1":
            strain = prog(t, T["hurt"], T["hurt"] + 0.5)
        car_silhouette(c, HL[0] + 160, HL[1] + 56, 1.0, 1.0, lamp=lamp, face=-1)
        pulse = bump(t, T["tab"] - 0.1, T["tab"] + 1.2) if ph == "break1" else (
            bump(t, T["tilts"] - 0.1, T["tilts"] + 0.9) if ph == "fix2" else 0.0)
        self.glass_wedge(c, delta, 1.0, pulse=pulse)
        r = self.beams(c, delta, lamp, a_ray, a_ray, EYE[0] + 36)
        if strain * a_ray > 0.05 and ph != "reveal":
            sx_ = clamp(strain)
            add_glow(c, EYE[0] - 30, EYE[1], 150, "#FFFFFF", 0.55 * sx_ * (1 if delta < -0.05 else 1 - e_io(prog(t, T["swings"], T["swings"] + 0.5))))
        eye_icon(c, EYE[0], EYE[1], 1.0, strain * (a_ray if ph == "break1" else 1.0), look=(-1.0, -0.25))
        if ph == "break1":
            q = e_back(prog(t, T["tab"] - 0.1, T["tab"] + 0.3))
            if q > 0.01:
                text(c, "?", 150, 960, 170 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
        c.restore()
        self.foot(c)

    def tab_screen(self, ph, tw, delta):
        q = rot((60, HALF + 21), delta)
        return self.to_screen(self.cam_for(ph, tw), M[0] + q[0], M[1] + q[1])

    def ui_side(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.chip(540, 330, "night", s("break1") + 0.1, T["lights"] - 0.1, accent=CYAN, size=52)
            self.chip(540, 330, "lights", T["lights"] - 0.1, T["tab"] - 0.2, accent=ORANGE, size=44)
            self.chip(540, 330, "tabq", T["tab"] - 0.2, s("fix1") - 0.1, accent=WARN, size=42)
            ax, ay = self.tab_screen(ph, tw, D_DAY)
            self.label(ax, ay, 260, 1090, "tab", T["tab"] + 0.1, s("fix1") - 0.2, accent=GOLD, size=34)
            self.badge("alert", T["tab"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["tab"], 1.0)
        elif ph == "break2":
            self.chip(540, 330, "stronghurts", s("break2") + 0.1, T["how2"] - 0.2, accent=ORANGE, size=40)
            self.chip(540, 330, "lose", T["how2"] - 0.2, s("fix2") - 0.1, accent=WARN, size=48)
            self.badge("alert", T["how2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["how2"], 1.0)
        elif ph == "fix2":
            self.chip(540, 330, "tilts", s("fix2") + 0.05, T["swings"] - 0.2, accent=GOLD, size=46)
            self.chip(540, 330, "away", T["swings"] - 0.2, T["dim2"] - 0.2, accent=ORANGE, size=44)
            self.chip(540, 330, "stays", T["dim2"] - 0.2, s("break3") - 0.12, accent=GOOD, size=48)
            ax, ay = self.tab_screen(ph, tw, lerp(D_DAY, D_NIGHT, e_io(prog(tw, T["tilts"] + 0.1, T["tilts"] + 0.9))))
            self.label(ax, ay, 260, 1090, "tab", T["tab2"] + 0.1, T["swings"], accent=GOLD, size=34)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.chip(540, 330, "recap", s("reveal") + 0.1, T["eyes5"] - 0.3, accent=GOLD, size=46)
            self.chip(540, 330, "recap2", T["eyes5"] - 0.3, s("stat") - 0.1, accent=GOOD, size=42)

    # ------------------------------------------------------------------ set: wedge (fix1)
    def draw_wedge(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        cam = self.cam_for("fix1", t)
        self.view(c, cam)
        a_in = prog(t, s("fix1") + 0.0, s("fix1") + 0.4)
        hf = prog(t, T["front"] - 0.1, T["front"] + 0.3) * (1 - 0.55 * prog(t, T["shiny"] - 0.1, T["shiny"] + 0.2))
        hb = prog(t, T["shiny"] - 0.1, T["shiny"] + 0.3)
        dims = prog(t, T["wedge"] - 0.1, T["wedge"] + 0.3)
        a_w = prog(t, T["weak"] - 0.1, T["weak"] + 0.3)
        a_s = prog(t, T["strong"] - 0.1, T["strong"] + 0.3)
        self.glass_wedge(c, D_DAY, a_in, hf=hf, hb=hb, dims=dims)
        self.beams(c, D_DAY, a_in, a_w, a_s, 760)
        c.restore()
        self.foot(c)

    def ui_wedge(self, c, t, tw):
        T, s = self.T, self.tl.s
        cam = self.cam_for("fix1", tw)
        r = trace(D_DAY)
        wd, sd = r["weak_d"], r["strong_d"]
        wy = M[1] + (760 - M[0]) * wd[1] / wd[0]
        sy = r["X"][1] + (760 - r["X"][0]) * sd[1] / sd[0]
        wx_, wy_ = self.to_screen(cam, 740, M[1] + (740 - M[0]) * wd[1] / wd[0])
        sx_, sy_ = self.to_screen(cam, 740, r["X"][1] + (740 - r["X"][0]) * sd[1] / sd[0])
        self.chip(540, 330, "wedge", s("fix1") + 0.05, T["front"] - 0.2, accent=CYAN, size=46)
        self.chip(540, 330, "front", T["front"] - 0.2, T["shiny"] - 0.2, accent=CYAN, size=42)
        self.chip(540, 330, "back", T["shiny"] - 0.2, s("break2") - 0.12, accent=GOLD, size=42)
        self.label(wx_, wy_, 820, wy_ - 110, "weak", T["weak"] + 0.1, s("break2") - 0.2, accent=CYAN, size=34)
        self.label(sx_, sy_, 820, sy_ + 110, "strong", T["strong"] + 0.1, s("break2") - 0.2, accent=GOLD, size=34)
        self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: dn (break3, fix3)
    DAYP = (540, 610, 720, 220)
    NIGHTP = (540, 985, 720, 220)

    def draw_dn(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        dx, dy, dw, dh = self.DAYP
        dy = lerp(800.0, float(dy), e_io(prog(t, T["why3"] - 0.2, T["why3"] + 0.35)))
        nx, ny, nw, nh = self.NIGHTP
        kd = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.4))
        kn = e_back(prog(t, T["why3"] - 0.1, T["why3"] + 0.3))
        fixing = ph == "fix3"
        if fixing:
            flipk = e_io(prog(t, T["flip"], T["flip"] + 0.55))
            tabk = 1 - flipk
            veil = 0.9 * (1 - e_io(prog(t, T["flip"] + 0.15, T["flip"] + 0.75)))
        else:
            tabk, veil = 1.0, 0.9
        sc_n = prog(t, T["night4"], T["night4"] + 0.5) if fixing else 0.0
        lk = prog(t, T["dim4"] - 0.1, T["dim4"] + 0.4) if fixing else 0.0
        fl = bump(t, T["lights3"] - 0.1, T["lights3"] + 0.9) if fixing else 0.0

        def day_pic(c_, cx_, cy_, w_, h_):
            road_scene(c_, cx_, cy_, w_, h_, t, car_s=1.0, glow=0.0, a=1.0, day=1.0)
            add_glow(c_, cx_ + w_ * 0.30, cy_ - h_ * 0.30, 130, "#FFF3C4", 0.9)
            c_.drawCircle(cx_ + w_ * 0.30, cy_ - h_ * 0.30, 22, P("#FFFBE0"))
            if veil > 0.01:
                c_.drawRect(R(cx_ - w_ / 2, cy_ - h_ / 2, w_, h_), P("#05070F", veil))

        def night_pic(c_, cx_, cy_, w_, h_):
            if sc_n > 0.01:
                road_scene(c_, cx_, cy_, w_, h_, t, car_s=1.0, glow=0.0, a=0.34 * sc_n)
            if lk > 0.01:
                road_scene(c_, cx_, cy_, w_, h_, t, car_s=1.0, glow=lk, a=1.0, layer="car")
                for lx_, ly_ in lamp_pts(cx_, cy_, w_, h_):
                    add_glow(c_, lx_, ly_, 230, "#FFF1C4", 0.55 * fl)

        def pop(c_, cx_, cy_, k_):
            c_.save()
            c_.translate(cx_, cy_)
            c_.scale(lerp(0.9, 1.0, clamp(k_)), lerp(0.9, 1.0, clamp(k_)))
            c_.translate(-cx_, -cy_)

        if kd > 0.01:
            pop(c, dx, dy, kd)
            mirror_front(c, dx, dy, t, dw, dh, day_pic, tabk, a=clamp(kd), tab_s=0.8)
            c.restore()
        if kn > 0.01:
            pop(c, nx, ny, kn)
            mirror_front(c, nx, ny, t, nw, nh, night_pic, 1.0, a=clamp(kn), tab_s=0.8)
            c.restore()
        # which panel is being talked about
        if fixing:
            dk = 0.5 * e_io(prog(t, T["night4"] - 0.1, T["night4"] + 0.4))
            if dk > 0.01:
                c.drawRRect(rr(dx - dw / 2 - 38, dy - dh / 2 - 34, dw + 76, dh + 68, 72), P("#0B1030", dk))
            hd = bump(t, T["day2"] - 0.1, T["day2"] + 1.0)
            if hd > 0.01:
                c.drawRRect(rr(dx - dw / 2 - 38, dy - dh / 2 - 34, dw + 76, dh + 68, 72), P(GOLD, 0.95 * hd, stroke=7))
            hn = bump(t, T["night4"] - 0.1, T["night4"] + 1.1)
            if hn > 0.01:
                c.drawRRect(rr(nx - nw / 2 - 38, ny - nh / 2 - 34, nw + 76, nh + 68, 72), P(CYAN, 0.95 * hn, stroke=7))
        lx = 910 if self.rtl else 170
        al = "right" if self.rtl else "left"
        self.say(c, "day", lx, dy - 158, 44, GOLD, align=al, a=clamp(kd))
        self.say(c, "nightl", lx, 826, 44, CYAN, align=al, a=clamp(kn))
        # the cross over the dim day picture
        xm = e_back(prog(t, T["use"], T["use"] + 0.3)) * (1 - prog(t, T["flip"] - 0.05, T["flip"] + 0.2))
        if xm > 0.01:
            r_ = 70 * min(xm, 1.15)
            for sg in (1, -1):
                pa = P("#000000", 0.55 * clamp(xm), stroke=38)
                pa.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(dx - r_, dy - sg * r_, dx + r_, dy + sg * r_, pa)
            for sg in (1, -1):
                pb = P(WARN, clamp(xm), stroke=24)
                pb.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(dx - r_, dy - sg * r_, dx + r_, dy + sg * r_, pb)
        # the question over the night panel
        q = e_back(prog(t, T["why3"], T["why3"] + 0.3)) * (1 - prog(t, T["night4"] - 0.05, T["night4"] + 0.2))
        if q > 0.01:
            text(c, "?", nx, ny + 62, 170 * q, WARN, "Poppins-Black", a=clamp(q), stroke_color="#0B0B0B", stroke_w=8)
        c.restore()
        self.foot(c)

    def ui_dn(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        cam = self.cam_for(ph, tw)
        self.chip(540, 330, "nodayuse", s("break3") + 0.1, T["why3"] - 0.2, accent=ORANGE, size=40)
        self.chip(540, 330, "whynight", T["why3"] - 0.2, s("fix3") - 0.1, accent=WARN, size=46)
        self.chip(540, 330, "flipback", s("fix3") + 0.05, T["night4"] - 0.15, accent=GOLD, size=44)
        self.chip(540, 330, "dark", T["night4"] - 0.15, T["dim4"] - 0.2, accent=CYAN, size=44)
        self.chip(540, 330, "copy", T["dim4"] - 0.2, s("break4") - 0.1, accent=GOOD, size=40)
        if ph == "break3":
            self.badge("alert", T["why3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["why3"], 1.0)
        else:
            nx, ny, nw, nh = self.NIGHTP
            lp = lamp_pts(nx, ny, nw, nh)
            ax, ay = self.to_screen(cam, lp[1][0], lp[1][1])
            self.label(ax, ay, 790, 1205, "hl", T["lights3"] - 0.1, s("break4") - 0.2, accent=GOLD, size=34)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: auto (fix4)
    CARD_A = (540, 640, 780, 330)
    CARD_B = (540, 1030, 780, 330)
    MA = (610, 620, 0.70)          # the 1959 mirror: centre and scale
    MB = (440, 1040, 0.74)         # today's mirror

    def card(self, c, spec, a=1.0, accent=GOLD, hot=0.0):
        cx, cy, w, h = spec
        c.drawRRect(rr(cx - w / 2, cy - h / 2 + 10, w, h, 44), P("#000000", 0.35 * a, blur=20))
        c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 44), lin_paint(0, cy - h / 2, 0, cy + h / 2, [("#202A5E", 0.95 * a), ("#121836", 0.95 * a)]))
        c.drawRRect(rr(cx - w / 2, cy - h / 2, w, h, 44), P(accent, (0.55 + 0.4 * hot) * a, stroke=4))

    def a_off(self, t):
        """Card A starts lower on the screen and slides up when card B arrives."""
        return 190.0 * (1 - e_io(prog(t, self.T["today"] - 0.3, self.T["today"] + 0.4)))

    def knob_a(self, tabk, off=0.0):
        """World position of the tab knob of the 1959 mirror."""
        mx, my, sc = self.MA
        th = math.radians(18 * tabk)
        return (mx - 70 * sc * math.sin(th), my + off + (95 + 34 - 6) * sc + 70 * sc * math.cos(th))

    def draw_auto(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("fix4", t))
        ka = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.35))
        kb = e_back(prog(t, T["today"] - 0.15, T["today"] + 0.3))
        tabk = e_io(prog(t, T["flip6"] - 0.1, T["flip6"] + 0.35))
        tabk = tabk + 0.07 * math.sin(t * 3.1) * (1 - tabk) * prog(t, s("fix4") + 0.5, s("fix4") + 0.9)
        dimk = e_io(prog(t, T["flip6"] - 0.05, T["flip6"] + 0.45))
        off = self.a_off(t)
        hx = 890 if self.rtl else 190
        al = "right" if self.rtl else "left"
        # ---- card A: 1959
        if ka > 0.01:
            ax_, ay_, aw_, ah_ = self.CARD_A
            c.save()
            c.translate(0, off)
            c.translate(ax_, ay_)
            c.scale(lerp(0.92, 1.0, clamp(ka)), lerp(0.92, 1.0, clamp(ka)))
            c.translate(-ax_, -ay_)
            self.card(c, self.CARD_A, clamp(ka), GOLD, bump(t, T["y1959"] - 0.1, T["y1959"] + 0.8))
            yk = 1 + 0.18 * bump(t, T["y1959"] - 0.05, T["y1959"] + 0.5)
            c.save()
            c.translate(hx, 548)
            c.scale(yk, yk)
            text(c, "1959", 0, 0, 66, GOLD, "Poppins-Black", align=al, a=clamp(ka))
            c.restore()
            mx, my, sc = self.MA

            def pic_a(c_, cx_, cy_, w_, h_):
                road_scene(c_, cx_, cy_, w_, h_, t, car_s=1.0, glow=1.0, a=lerp(1.0, 0.16, dimk))

            c.save()
            c.translate(mx, my)
            c.scale(sc, sc)
            c.translate(-mx, -my)
            mirror_front(c, mx, my, t, 520, 190, pic_a, tabk, a=clamp(ka))
            c.restore()
            # the magnet slides in from the left of the card and pulls the tab
            gk = e_out(prog(t, T["magnet"] - 0.2, T["magnet"] + 0.6))
            if gk > 0.01:
                kx, ky = self.knob_a(0.0)
                gx = lerp(150.0, 532.0, gk)
                path = skia.Path()
                path.addRRect(rr(ax_ - aw_ / 2, ay_ - ah_ / 2, aw_, ah_, 44))
                c.save()
                c.clipPath(path, doAntiAlias=True)
                c.save()
                c.translate(gx, ky)
                c.rotate(90)
                magnet(c, 0, 0, 0.6, 1.0)
                c.restore()
                tip_x = gx + 36
                pull = prog(t, T["magnet"] + 0.3, T["magnet"] + 0.7)
                for i in range(3):
                    u = (t * 1.6 + i / 3.0) % 1.0
                    rad = 12 + 20 * u
                    if pull > 0.01:
                        pa = skia.Path()
                        pa.addArc(R(tip_x - rad, ky - rad, 2 * rad, 2 * rad), -38, 76)
                        c.drawPath(pa, P(CYAN, 0.8 * (1 - u) * pull, stroke=4))
                c.restore()
            if kb > 0.01:
                c.drawRRect(rr(ax_ - aw_ / 2, ay_ - ah_ / 2, aw_, ah_, 44), P("#0B1030", 0.5 * e_io(prog(t, T["today"] - 0.1, T["today"] + 0.4))))
            c.restore()
        # ---- card B: today
        if kb > 0.01:
            bx_, by_, bw_, bh_ = self.CARD_B
            c.save()
            c.translate(bx_, by_)
            c.scale(lerp(0.92, 1.0, clamp(kb)), lerp(0.92, 1.0, clamp(kb)))
            c.translate(-bx_, -by_)
            self.card(c, self.CARD_B, clamp(kb), CYAN, bump(t, T["today"] - 0.1, T["today"] + 0.8))
            self.say(c, "todayl", hx, 925, 56, CYAN, align=al, a=clamp(kb))
            mx, my, sc = self.MB
            ck = prog(t, T["current"], T["current"] + 0.3)
            dk = 0.86 * e_io(prog(t, T["current"] + 0.2, T["darkens"] + 0.5))

            def pic_b(c_, cx_, cy_, w_, h_):
                road_scene(c_, cx_, cy_, w_, h_, t, car_s=1.0, glow=1.0, a=1.0)
                if dk > 0.01:
                    c_.drawRect(R(cx_ - w_ / 2, cy_ - h_ / 2, w_, h_), P("#05070F", dk))

            c.save()
            c.translate(mx, my)
            c.scale(sc, sc)
            c.translate(-mx, -my)
            mirror_front(c, mx, my, t, 520, 190, pic_b, 0.0, a=clamp(kb), tab_s=0.0)
            if ck > 0.01:
                c.drawRRect(rr(mx - 260, my - 95, 520, 190, 48), P(GOLD, 0.55 * ck * (0.7 + 0.3 * math.sin(t * 14)), stroke=8))
            c.restore()
            if ck > 0.01:
                bolt_x, bolt_y = 775, 1040
                add_glow(c, bolt_x, bolt_y, 150, GOLD, 0.5 * ck)
                for wy in (1000, 1080):
                    c.drawLine(bolt_x - 34, wy, mx + 260 * sc - 6, wy, P("#E8EDFF", 0.8 * ck, stroke=5))
                    for i in range(3):
                        u = (t * 1.5 + i / 3.0) % 1.0
                        px = lerp(bolt_x - 34, mx + 260 * sc - 6, u)
                        add_glow(c, px, wy, 26, GOLD, 0.8 * ck)
                        c.drawCircle(px, wy, 7, P("#FFF1B0", ck))
                bp = skia.Path()
                for k_, (px, py) in enumerate(((12, -62), (-30, 8), (-4, 8), (-16, 62), (32, -12), (5, -12))):
                    if k_ == 0:
                        bp.moveTo(bolt_x + px * 1.1, bolt_y + py * 1.1)
                    else:
                        bp.lineTo(bolt_x + px * 1.1, bolt_y + py * 1.1)
                bp.close()
                c.drawPath(bp, lin_paint(0, bolt_y - 70, 0, bolt_y + 70, [("#FFF3B0", ck), ("#F5A524", ck)]))
                c.drawPath(bp, P("#FFFFFF", 0.95 * ck, stroke=4))
            c.restore()
        c.restore()
        self.foot(c)

    def ui_auto(self, c, t, tw):
        T, s = self.T, self.tl.s
        cam = self.cam_for("fix4", tw)
        self.chip(540, 330, "magnet", s("fix4") + 0.05, T["today"] - 0.2, accent=GOLD, size=46)
        self.chip(540, 330, "currentc", T["today"] - 0.2, s("cta") + 1.0, accent=CYAN, size=36)
        off = self.a_off(tw)
        kx, ky = self.knob_a(e_io(prog(tw, T["flip6"] - 0.1, T["flip6"] + 0.35)), off)
        ax, ay = self.to_screen(cam, kx, ky)
        self.label(ax, ay, 800, 765 + off, "tabl", T["magnet"] + 0.1, T["today"], accent=GOLD, size=32)
        mx, my, sc = self.MB
        gx, gy = self.to_screen(cam, mx + 120 * sc, my + 70 * sc)
        self.label(gx, gy, 740, 1150, "glassl", T["darkens"] - 0.2, s("cta") + 1.0, accent=CYAN, size=32)
        self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: facts (stat)
    def tl_icon(self, c, kind, x, y, a=1.0):
        c.save()
        if kind == 0:                                   # the flip tab
            c.translate(x, y - 24)
            c.scale(0.58, 0.58)
            tab_front(c, 0, 0, 0.4, a)
        elif kind == 1:                                 # the magnet
            magnet(c, x, y + 4, 0.4, a)
        else:                                           # the glass with a current
            c.translate(x, y)
            c.drawRRect(rr(-34, -24, 68, 48, 10), lin_paint(-34, 0, 34, 0, [("#EAF2FF", a), ("#1A2146", a)]))
            c.drawRRect(rr(-34, -24, 68, 48, 10), P("#C7D2FE", a, stroke=3))
            bp = skia.Path()
            for k_, (px, py) in enumerate(((7, -20), (-14, 4), (-2, 4), (-8, 22), (14, -4), (3, -4))):
                if k_ == 0:
                    bp.moveTo(px, py)
                else:
                    bp.lineTo(px, py)
            bp.close()
            c.drawPath(bp, P(GOLD, a))
        c.restore()

    def draw_facts(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.35
        self.bg(c, t)
        self.view(c, self.cam_for("stat", t))
        rtl = self.rtl
        bx0, bx1, by0, bh = 140.0, 940.0, 760.0, 70.0
        seg = (bx1 - bx0) * 0.04
        grow = e_out(prog(t, s("stat") + 0.1, s("stat") + 0.8))
        k4 = e_back(prog(t, T["s1"] - 0.25, T["s1"] + 0.15))
        pulse = bump(t, T["s1"] - 0.1, T["s1"] + 0.9)
        al = "right" if rtl else "left"
        # the whole beam of light as a bar
        self.say(c, "light", 540, by0 - 26, 38, "#E2E8F0", a=grow)
        w_all = (bx1 - bx0) * grow
        xl = bx1 - w_all if rtl else bx0
        if w_all > 4:
            c.drawRRect(rr(xl, by0 + 6, w_all, bh, 20), P("#000000", 0.35, blur=14))
            c.drawRRect(rr(xl, by0, w_all, bh, 20), lin_paint(0, by0, 0, by0 + bh, [("#FFE9A8", 1.0), ("#F5A524", 1.0)]))
            c.drawRRect(rr(xl, by0, w_all, bh, 20), P("#FFF6D6", 0.9, stroke=3))
        # the first 4 percent
        sx = (bx1 - seg - 6) if rtl else bx0
        if k4 > 0.01:
            add_glow(c, sx + seg / 2 + 3, by0 + bh / 2, 120 + 40 * pulse, CYAN, 0.55 * clamp(k4) * (0.6 + 0.4 * pulse))
            c.drawRRect(rr(sx, by0 - 6, seg + 6, bh + 12, 12), lin_paint(0, by0, 0, by0 + bh, [("#E6FAFF", clamp(k4)), (CYAN, clamp(k4))]))
            c.drawRRect(rr(sx, by0 - 6, seg + 6, bh + 12, 12), P("#FFFFFF", clamp(k4), stroke=4))
            xs = sx + (seg + 6) / 2
            c.drawLine(xs, by0 + bh + 10, xs, 846, P(CYAN, 0.9 * clamp(k4), stroke=4))
            c.drawCircle(xs, by0 + bh + 10, 7, P(CYAN, clamp(k4)))
            self.say(c, "frontseg", xs + (12 if rtl else -12), 892, 36, CYAN, align=al, a=clamp(k4))
        kb2 = prog(t, T["s1"] + 0.5, T["s1"] + 0.9)
        if kb2 > 0.01:
            self.say(c, "backseg", 540 + (-110 if rtl else 120), 942, 34, GOLD, a=kb2)
        # a short timeline
        ty = 1085.0
        xs3 = [840.0, 540.0, 240.0] if rtl else [240.0, 540.0, 840.0]
        ks = prog(t, T["s1"] + 0.8, T["s1"] + 1.2)
        on = [prog(t, T["s2"] - 0.1, T["s2"] + 0.25), prog(t, T["s2"] + 0.3, T["s2"] + 0.65), prog(t, T["s2"] + 0.65, T["s2"] + 1.0)]
        if ks > 0.01:
            c.drawLine(xs3[0], ty, xs3[2], ty, P("#8FA2D8", 0.5 * ks, stroke=5))
            for i in (0, 1):
                kk = on[i + 1] if i == 0 else on[2]
                c.drawLine(xs3[i], ty, lerp(xs3[i], xs3[i + 1], kk), ty, P(GOLD, 0.95 * ks, stroke=7))
        years = ["1930" if rtl else "1930s", "1959", self.L.get("todayl", "TODAY")]
        names = ["t1930", "t1959", "tnow"]
        for i in range(3):
            x_ = xs3[i]
            kk = ks * (0.4 + 0.6 * on[i])
            if ks <= 0.01:
                continue
            pk = 1 + 0.2 * bump(t, T["s2"] - 0.1 + 0.35 * i, T["s2"] + 0.5 + 0.35 * i) * (1 if on[i] > 0 else 0)
            c.save()
            c.translate(x_, ty)
            c.scale(pk * e_back(clamp(ks)), pk * e_back(clamp(ks)))
            c.translate(-x_, -ty)
            c.drawCircle(x_, ty, 50, P("#141C48", clamp(0.5 + 0.5 * on[i])))
            c.drawCircle(x_, ty, 50, P(mix("#8FA2D8", GOLD, on[i]), 0.95 * ks, stroke=5))
            if on[i] > 0.01:
                add_glow(c, x_, ty, 110, GOLD, 0.35 * on[i])
            self.tl_icon(c, i, x_, ty, kk)
            c.restore()
            text(c, years[i], x_, ty - 72, 40, GOLD, "Poppins-Black", a=kk) if i < 2 else self.say(c, "todayl", x_, ty - 72, 40, GOLD, a=kk)
            self.say(c, names[i], x_, ty + 106, 32, "#E2E8F0", a=kk)
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(3.0, 110.0), -30)]
        ev += [(T["bright"], sfx.pop(201), -5), (T["dim"], sfx.pop(202), -7), (T["road"], sfx.sparkle(0.5, 6, 203), -14)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 204), -6), (T["lights"], sfx.beep(1250.0, 0.12), -12),
               (T["hurt"], sfx.womp(), -10), (T["tab"], sfx.womp(), -10), (T["tab"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 205), -6), (T["front"], sfx.pop(206), -6), (T["shiny"], sfx.pop(207), -5),
               (T["strong"], sfx.sparkle(0.6, 8, 208), -10), (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 209), -6), (T["hurts"], sfx.womp(), -10), (T["how2"], sfx.womp(), -10),
               (T["how2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 210), -6), (T["tilts"], sfx.click(211), -6),
               (T["tilts"] + 0.1, sfx.creak(0.6, 212), -14), (T["swings"], sfx.whoosh(0.55, True, 213), -10),
               (T["dim2"], sfx.pop(214), -6), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 215), -6), (T["use"], sfx.thud(0.3, 216), -6),
               (T["why3"], sfx.womp(), -10), (T["why3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["flip"], sfx.click(217), -4), (T["flip"] + 0.1, sfx.pop(218), -6), (T["night4"], sfx.pop(219), -6),
               (T["dim4"], sfx.pop(220), -6), (T["lights3"], sfx.beep(1250.0, 0.1), -12), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 221), -6), (T["reach"], sfx.whoosh(0.4, True, 222), -12),
               (T["flip5"], sfx.click(223), -4), (T["can"], sfx.womp(), -10), (T["itself"], sfx.womp(), -10),
               (T["itself"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, True, 224), -6), (T["y1959"], sfx.pop(225), -5),
               (T["magnet"], sfx.whoosh(0.5, True, 226), -10), (T["flip6"], sfx.thunk(227), -6), (T["flip6"] + 0.05, sfx.click(228), -8),
               (T["today"], sfx.pop(229), -5), (T["current"], sfx.charge_up(0.7), -10), (T["darkens"], sfx.power_down(0.7, 230), -10),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["tilts5"], sfx.click(231), -6), (T["dim5"], sfx.pop(232), -7)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 96), -6)]
        ev += [(T["s1"] + (T["s2"] - T["s1"] - 0.2) * i / 20.0, sfx.tick(), -22) for i in range(21)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s2"], sfx.whoosh(1.1, True, 97), -10)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, True, 104), -6), (T["car"], sfx.riser(1.2, 233), -16),
               (T["brightest"], sfx.thud(0.3, 234), -5), (T["brightest"] + 0.05, sfx.sparkle(0.8, 10, 235), -8)]
        return ev


NAME = "nightmirror"
EPISODE = NightMirror
