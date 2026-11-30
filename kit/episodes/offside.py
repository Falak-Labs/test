"""Episode 121 - the World Cup's offside robot, semi-automated offside (FIFA: cameras under the stadium roof follow
every player and every limb; an inertial measurement unit in the centre of the ball reports about 500 times a second
and marks the kick point; the computer draws the line at the second-last defender's nearest body part and alerts the
video officials within seconds; people still make the final call. Trials at the FIFA Arab Cup 2021 in Qatar, then the
2022 World Cup; 2026: 16 tracking cameras per stadium, 3D-scanned player avatars. 2026 World Cup (AP, ITV, FIFA): a
late equaliser was ruled out when the ball's "heartbeat graphic" showed it grazing an attacker's head, which left a
teammate offside.)  v2 look, look-3 finish. Plain kits (red against blue), no numbers, badges, names or faces.

Sets: pitch (hook: a header goal, then NO GOAL and the ball's heartbeat; break1: the pass, everyone sprinting, the last
defender's line; cta; closer at night with the whole system, for the cover), roof (fix1: cameras under the roof track
every player), body (break2: a knee ahead while the feet are behind; fix2: every body part tracked, the line at the
defender's nearest part), frames (break3: two camera pictures, the kick falls between them; fix3: the ball cut open, a
motion chip like a phone's, the exact kick on a fine timeline), brush (break4: a ball brushing hair, cameras unsure;
fix4: the heartbeat spike), line (reveal, stat: the 3D replay, the brush was the pass, a teammate past the line), tag
(fans call it a robot, the referee gets the blame).
"""
from v2_base import *  # noqa: F401,F403

SKIN = "#D9A77E"
RED = ("#E5484D", "#9F1D22", "#F8FAFC")      # shirt, shorts, socks
BLUE = ("#3B82F6", "#1E3A8A", "#1E3A8A")
KEEPER = ("#22C55E", "#14532D", "#14532D")
REF = ("#111827", "#111827", "#111827")
GRASS = ("#2E8B4F", "#277A44")
LINE_BLUE = "#38BDF8"
TRACK = "#7DD3FC"
GROUND = 1150                                   # the players' feet in the side view


def runner(c, x, y, s, ph, kit, run=1.0, lean=0.18, skel=0.0, glow=0.0, a=1.0, face=1, ghost=0.0, head_tilt=0.0,
           tuck=0.0, fold=None):
    """A footballer from the side, feet on the ground at (x, y), about 300*s tall. ph = stride phase (radians), run
    0..1 how hard he runs, face 1 looks right. skel 0..1 adds the tracking dots and bones, ghost 0..1 turns him into a
    see-through replay figure. Returns his joints in screen space and "front": the x of his body part nearest the goal
    (arms left out, as in the law)."""
    J = {}
    hip = (0.0, -150.0)
    sh = (hip[0] + math.sin(lean) * 100, hip[1] - math.cos(lean) * 100)
    neck = (sh[0] + math.sin(lean) * 14, sh[1] - math.cos(lean) * 14)
    hd = (neck[0] + math.sin(lean + head_tilt) * 26 + 3, neck[1] - math.cos(lean + head_tilt) * 26)
    legs, arms = [], []
    for i in (0, 1):
        p = ph + i * math.pi
        th = run * 0.62 * math.sin(p)
        kb = 0.15 + run * (0.25 + 0.75 * max(0.0, math.sin(p + 1.3))) + (tuck if i == 0 else 0.0)
        if fold is not None and i == 0:                   # a swing leg: thigh forward, shin folded back
            th, kb = fold
        kn = (hip[0] + math.sin(th) * 78, hip[1] + math.cos(th) * 78)
        an = (kn[0] + math.sin(th - kb) * 76, kn[1] + math.cos(th - kb) * 76)
        to = (an[0] + 24, an[1] + 3) if not (fold is not None and i == 0) else (an[0] + 10, an[1] + 20)
        legs.append((kn, an, to))
        ua = -run * 0.75 * math.sin(p)
        el = (sh[0] + math.sin(ua) * 54, sh[1] + math.cos(ua) * 54)
        wr = (el[0] + math.sin(ua + 1.5) * 46, el[1] + math.cos(ua + 1.5) * 46)
        arms.append((el, wr))
    low = max(l[2][1] for l in legs + [((0, 0), (0, 0), (0, 0))])
    dy = -low

    def S(pt):
        return (x + face * pt[0] * s, y + (pt[1] + dy) * s)

    shirt, shorts, socks = kit
    alpha = a * (1 - 0.55 * ghost)
    if glow > 0:
        add_glow(c, x, y - 150 * s, 190 * s, kit[0], 0.45 * glow * a)
    order = (1, 0)
    for i in order:                                       # the back arm and leg first
        back = i == 1
        dark = 0.35 if back else 0.0
        kn, an, to = legs[i]
        c.drawLine(*S(hip), *S(kn), P(shade(shorts, -dark), alpha, stroke=30 * s))
        c.drawLine(*S(kn), *S(an), P(shade(SKIN, -dark), alpha, stroke=22 * s))
        mid = ((kn[0] * 0.35 + an[0] * 0.65), (kn[1] * 0.35 + an[1] * 0.65))
        c.drawLine(*S(mid), *S(an), P(shade(socks, -dark), alpha, stroke=23 * s))
        c.drawLine(*S(an), *S(to), P(shade("#111827", -dark * 0.5), alpha, stroke=17 * s))
        if back:
            el, wr = arms[i]
            c.drawLine(*S(sh), *S(el), P(shade(shirt, -dark), alpha, stroke=19 * s))
            c.drawLine(*S(el), *S(wr), P(shade(SKIN, -dark), alpha, stroke=15 * s))
        if i == 1:
            c.drawLine(*S(hip), *S(sh), P(shirt, alpha, stroke=56 * s))          # the torso
            c.drawLine(*S((hip[0] - 2, hip[1] + 4)), *S((hip[0] + 2, hip[1] - 14)), P(shorts, alpha, stroke=44 * s))
            c.drawLine(*S(neck), *S(sh), P(SKIN, alpha, stroke=16 * s))
            hx, hy = S(hd)
            c.drawCircle(hx, hy, 24 * s, P(SKIN, alpha))
            c.drawCircle(hx - face * 3 * s, hy - 7 * s, 22 * s, P("#2B2118", alpha))   # hair, no face
            c.drawCircle(hx + face * 7 * s, hy + 4 * s, 17 * s, P(SKIN, alpha))
    el, wr = arms[0]
    c.drawLine(*S(sh), *S(el), P(shirt, alpha, stroke=19 * s))
    c.drawLine(*S(el), *S(wr), P(SKIN, alpha, stroke=15 * s))
    if ghost > 0:
        for pt in (hip, sh, legs[0][0], legs[1][0]):
            px, py = S(pt)
            add_glow(c, px, py, 70 * s, TRACK, 0.25 * ghost * a)
    pts = {"head": hd, "neck": neck, "sh": sh, "hip": hip, "el0": arms[0][0], "el1": arms[1][0], "wr0": arms[0][1],
           "wr1": arms[1][1], "kn0": legs[0][0], "kn1": legs[1][0], "an0": legs[0][1], "an1": legs[1][1],
           "to0": legs[0][2], "to1": legs[1][2]}
    for k_, v in pts.items():
        J[k_] = S(v)
    if skel > 0:
        bones = (("head", "neck"), ("neck", "sh"), ("sh", "hip"), ("sh", "el0"), ("el0", "wr0"), ("sh", "el1"),
                 ("el1", "wr1"), ("hip", "kn0"), ("kn0", "an0"), ("an0", "to0"), ("hip", "kn1"), ("kn1", "an1"),
                 ("an1", "to1"))
        for a_, b_ in bones:
            c.drawLine(*J[a_], *J[b_], P(TRACK, 0.85 * skel * a, stroke=4))
        for k_, (px, py) in J.items():
            c.drawCircle(px, py, 8, P("#FFFFFF", skel * a))
            c.drawCircle(px, py, 8, P(TRACK, skel * a, stroke=3))
    body = [J[k_] for k_ in ("head", "sh", "hip", "kn0", "kn1", "an0", "an1", "to0", "to1")]
    J["front"] = max(p_[0] for p_ in body) if face > 0 else min(p_[0] for p_ in body)
    J["top"] = J["head"][1] - 26 * s
    return J


def ball(c, x, y, r, rot=0.0, a=1.0, xray=0.0, glow=0.0):
    """A plain white football with dark patches; xray 0..1 cuts it open to show the motion chip in the middle."""
    if a <= 0:
        return
    if glow > 0:
        add_glow(c, x, y, r * 3.2, "#A7F3D0", 0.6 * glow * a)
    c.drawCircle(x, y + r * 0.08, r, P("#000000", 0.25 * a, blur=r * 0.2))
    c.drawCircle(x, y, r, rad_paint(x - r * 0.35, y - r * 0.4, r * 1.4, ["#FFFFFF", "#E5E7EB", "#9CA3AF"], [0, 0.6, 1], a=a))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for j in range(5):                                    # five patches round a middle one
        ang = j * 72
        px, py = math.cos(math.radians(ang)) * r * 0.62, math.sin(math.radians(ang)) * r * 0.62
        c.drawCircle(px, py, r * 0.2, P("#1F2937", 0.9 * a * (1 - xray)))
    c.drawCircle(0, 0, r * 0.22, P("#1F2937", 0.9 * a * (1 - xray)))
    c.restore()
    if xray > 0:
        c.drawCircle(x, y, r * 0.93, P("#0F172A", 0.85 * xray * a))
        c.drawCircle(x, y, r * 0.93, P(TRACK, 0.6 * xray * a, stroke=max(2, r * 0.03)))
        for j in range(6):                                # the suspension that holds the chip in the middle
            ang = math.radians(j * 60 + 30)
            c.drawLine(x + math.cos(ang) * r * 0.9, y + math.sin(ang) * r * 0.9, x + math.cos(ang) * r * 0.2,
                       y + math.sin(ang) * r * 0.2, P("#64748B", xray * a, stroke=max(2, r * 0.025)))
        c.drawRRect(rr(x - r * 0.2, y - r * 0.14, r * 0.4, r * 0.28, r * 0.04), P("#10B981", xray * a))
        c.drawRRect(rr(x - r * 0.13, y - r * 0.08, r * 0.26, r * 0.16, r * 0.03), P("#064E3B", xray * a))
        add_glow(c, x, y, r * 0.6, "#34D399", 0.6 * xray * a)


def heartbeat(c, x0, x1, y, t, spike_x=None, k=1.0, a=1.0, col="#34D399", amp=120.0, w=8):
    """The ball's sensor trace: a flat, jittery line drawn up to x0 + k*(x1-x0), with a sharp spike at spike_x."""
    if a <= 0 or k <= 0:
        return
    pth = skia.Path()
    xe = lerp(x0, x1, clamp(k))
    n = int((xe - x0) / 6) + 1
    for i in range(n + 1):
        xx = min(xe, x0 + i * 6)
        yy = y + math.sin(xx * 0.21 + t * 9) * 3 + math.sin(xx * 0.53) * 2
        if spike_x is not None and abs(xx - spike_x) < 26:
            u = (xx - spike_x) / 26
            yy -= amp * (1 - abs(u)) * (1 if u < 0.3 else -0.6)
        if i == 0:
            pth.moveTo(xx, yy)
        else:
            pth.lineTo(xx, yy)
    c.drawPath(pth, P(col, 0.35 * a, stroke=w * 3, blur=6))
    c.drawPath(pth, P(col, a, stroke=w))
    c.drawCircle(xe, y, w * 1.3, P("#FFFFFF", a))


def camera_box(c, x, y, s, a=1.0, ang=0.0, eyes=0.0):
    """A small tracking camera hanging under the roof; ang turns the lens; eyes 0..1 gives it a cartoon face."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(0, -40, 0, -8, P("#475569", a, stroke=8))
    c.rotate(ang)
    c.drawRRect(rr(-34, -18, 68, 40, 10), P("#E2E8F0", a))
    c.drawRRect(rr(-34, -18, 68, 40, 10), P("#64748B", a, stroke=3))
    c.drawCircle(0, 26, 15, P("#0F172A", a))
    c.drawCircle(0, 26, 8, P("#38BDF8", a))
    c.drawCircle(-3, 23, 3, P("#FFFFFF", a))
    if eyes > 0:
        for ex in (-14, 14):
            c.drawCircle(ex, 0, 6, P("#0F172A", eyes * a))
    c.restore()


def stadium(c, t, night=0.0, cams=0.0, dim=0.0, roof_y=170):
    """The stadium from the side: the roof edge with its floodlights, three tiers of crowd, the pitch with its
    mowing stripes, the far touchline and a goal on the right. cams 0..1 hangs the tracking cameras under the roof."""
    sky = mix("#3E6FB5", "#070B1F", night)
    vrect(c, 0, 0, W, 520, [sky, mix("#9CC3E8", "#1A2350", night)], [0.0, 1.0])
    c.drawRect(R(0, roof_y - 70, W, 90), P(mix("#CBD5E1", "#1E293B", night)))          # the roof's front edge
    c.drawRect(R(0, roof_y + 10, W, 16), P(mix("#94A3B8", "#0F172A", night)))
    for j in range(7):                                    # floodlights along the roof
        fx_ = 70 + j * 156
        c.drawRRect(rr(fx_ - 30, roof_y - 50, 60, 28, 6), P("#F8FAFC"))
        add_glow(c, fx_, roof_y - 36, 60 + 40 * night, "#FFF7D6", 0.5 + 0.4 * night)
        if night > 0:
            light_cone(c, fx_, roof_y - 30, 90 + (j - 3) * 6, 1100, 18, "#FFF7D6", 0.10 * night)
    tiers = ((roof_y + 30, 620, "#334155"), (620, 760, "#1F2937"), (760, 900, "#273449"))
    rng = random.Random(7)
    for (y0, y1, col) in tiers:
        c.drawRect(R(0, y0, W, y1 - y0), P(mix(col, "#0B1020", night * 0.6)))
        rows = int((y1 - y0) / 34)
        for r_ in range(rows):
            for k in range(30):
                px = k * 37 + (r_ % 2) * 18 + rng.uniform(-6, 6)
                py = y0 + 16 + r_ * 34 + math.sin(t * 3 + k + r_) * 1.5
                cc = rng.choice(("#E5484D", "#3B82F6", "#F8FAFC", "#FACC15", "#F97316", "#94A3B8"))
                c.drawCircle(px, py, 9, P(mix(cc, "#0B1020", 0.45 + 0.3 * night)))
        c.drawRect(R(0, y1 - 6, W, 6), P("#0F172A", 0.6))
    c.drawRect(R(0, 900, W, 30), P(mix("#1E3A8A", "#0B1020", night)))                 # the advertising boards
    for j in range(6):
        c.drawRect(R(20 + j * 180, 906, 150, 18), P(mix("#60A5FA", "#1E293B", night), 0.8))
    for j in range(9):                                     # the pitch, mowing stripes
        col = GRASS[j % 2]
        c.drawRect(R(j * 120, 930, 120, 330), P(mix(col, "#0F2A1C", night * 0.55)))
    c.drawRect(R(0, 940, W, 6), P("#F8FAFC", 0.8))
    if dim > 0:
        c.drawRect(R(0, 0, W, 1260), P("#020617", 0.55 * dim))
    if cams > 0:
        for j in range(6):
            camera_box(c, 110 + j * 172, roof_y + 70, 1.0, a=clamp(cams * 6 - j))
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [mix("#205E37", "#0A1A12", night), "#05070F"]))


def goal(c, x, y, s, bulge=0.0, a=1.0):
    """The goal on the right, seen from the side: post, crossbar going away, the net; bulge 0..1 pushes the net."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    net = skia.Path()
    net.moveTo(0, -400)
    net.cubicTo(120 + 60 * bulge, -380, 160 + 90 * bulge, -200, 140 + 60 * bulge, 0)
    net.lineTo(0, 0)
    net.close()
    c.drawPath(net, P("#E2E8F0", 0.18 * a))
    c.save()
    c.clipPath(net, skia.ClipOp.kIntersect, True)
    for j in range(16):
        c.drawLine(0, -400 + j * 26, 240, -400 + j * 26 + 40 * bulge, P("#F8FAFC", 0.5 * a, stroke=2))
        c.drawLine(j * 16, -420, j * 16 + 30 * bulge, 0, P("#F8FAFC", 0.5 * a, stroke=2))
    c.restore()
    c.drawLine(0, 0, 0, -400, P("#F8FAFC", a, stroke=16))
    c.drawLine(0, -400, 150, -390, P("#F8FAFC", a, stroke=12))
    c.restore()


def offside_line(c, x, y_top, y_bot, k=1.0, col=LINE_BLUE, a=1.0, w=10):
    """The offside line drawn upright at x: a bright bar with a soft see-through plane around it."""
    if k <= 0 or a <= 0:
        return
    yb = lerp(y_top, y_bot, 1.0)
    yt = lerp(yb, y_top, e_out(clamp(k)))
    c.drawRect(R(x - 46, yt, 92, yb - yt), P(col, 0.14 * a))
    c.drawLine(x, yt, x, yb, P(col, 0.35 * a, stroke=w * 3, blur=6))
    c.drawLine(x, yt, x, yb, P(col, a, stroke=w))


def scoreboard(c, x, y, state, a=1.0):
    """A big screen: state 0 blank, 1 a goal (green tick), 2 no goal (red cross)."""
    if a <= 0:
        return
    c.drawRRect(rr(x - 130, y - 90, 260, 180, 22), P("#0F172A", 0.92 * a))
    c.drawRRect(rr(x - 130, y - 90, 260, 180, 22), P("#475569", a, stroke=6))
    if state == 1:
        c.drawCircle(x, y, 62, P(GOOD, a))
        c.drawLine(x - 30, y + 2, x - 8, y + 26, P("#FFFFFF", a, stroke=14))
        c.drawLine(x - 8, y + 26, x + 32, y - 22, P("#FFFFFF", a, stroke=14))
    elif state == 2:
        c.drawCircle(x, y, 62, P(WARN, a))
        c.drawLine(x - 26, y - 26, x + 26, y + 26, P("#FFFFFF", a, stroke=14))
        c.drawLine(x + 26, y - 26, x - 26, y + 26, P("#FFFFFF", a, stroke=14))


class Offside(EpisodeV2):
    BUILD_NO = 121
    LOOK = 3
    FIRST_SET = "pitch"
    CLEAR = "#0B1120"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "OFFSIDE ROBOT", "ar_sa": "روبوت التسلل"}
    EMPH = {"en": ["WORLD", "GOAL", "CANCELLED", "BALL", "TINY", "TOUCH", "OFFSIDE", "PASS", "SPRINTING",
                   "AHEAD", "DEFENDER", "CAMERAS", "ROOF", "EVERY", "DOT", "KNEE", "FEET", "COMPUTER", "BODY",
                   "LINE", "NEAREST", "PICTURES", "STEPS", "BETWEEN", "MOTION", "CHIP", "PHONE'S", "KICK", "TOUCHES",
                   "LIGHT", "FEELS", "BRUSH", "JOLTS", "FOLLOW", "HEADPHONES", "WHEN", "WHERE", "HEAD", "TEAMMATE",
                   "FIVE", "HUNDRED", "ARAB", "CONGRATS", "YOURSELF", "ROBOT", "REFEREE", "BLAME"],
            "ar_sa": ["كأس", "أُلغي", "هدف", "الكرة", "بلمسة", "صغيرة", "التمرير", "يركضون", "متقدمًا", "كاميرات",
                      "سقف", "لاعب", "نقطة", "ركبته", "وقدماه", "الحاسوب", "الجسم", "الخط", "أقرب", "الكاميرا",
                      "صورة", "بينهما", "شريحة", "الركلة", "اللمسات", "خفيفة", "تشعر", "تهزّ", "تابعنا", "سماعات",
                      "متى", "أين", "رأسًا", "وزميله", "خمسمئة", "قطر", "مبروك", "بنفسك", "روبوتًا", "اللوم",
                      "الحكم"]}
    KEYS = {"ar_sa": {
        ("hook", "WORLD"): "كاس", ("hook", "GOAL"): "هدف", ("hook", "CANCELLED"): "الغي", ("hook", "BALL"): "الكره",
        ("hook", "TOUCH"): "بلمسه", ("hook", "TINY"): "صغيره",
        ("break1", "PASS"): "الجميع", ("break1", "SPRINTING"): "يركضون",
        ("break1", "AHEAD"): "متقدما", ("break1", "DEFENDER"): "لحظه",
        ("fix1", "CAMERAS"): "كاميرات", ("fix1", "ROOF"): "سقف", ("fix1", "EVERY"): "لاعب",
        ("break2", "DOT"): "نقطه", ("break2", "KNEE"): "ركبته", ("break2", "FEET"): "وقدماه",
        ("fix2", "COMPUTER"): "الحاسوب", ("fix2", "BODY"): "الجسم", ("fix2", "LINE"): "الخط", ("fix2", "NEAREST"): "اقرب",
        ("break3", "PICTURES"): "صوره", ("break3", "STEPS"): "بعد", ("break3", "BETWEEN"): "بينهما",
        ("fix3", "MOTION"): "شريحه", ("fix3", "BALL"): "الكره", ("fix3", "PHONE"): "تشعر", ("fix3", "KICK"): "الركله",
        ("break4", "TOUCHES"): "اللمسات", ("break4", "LIGHT"): "خفيفه", ("break4", "CAMERA"): "الكاميرا",
        ("fix4", "CHIP"): "والشريحه", ("fix4", "FEELS"): "تشعر", ("fix4", "BRUSH"): "لمسه", ("fix4", "JOLTS"): "تهز",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "HEADPHONES"): "سماعات",
        ("reveal", "WHEN"): "متي", ("reveal", "WHERE"): "اين", ("reveal", "BRUSH"): "لمست", ("reveal", "HEAD"): "راسا",
        ("reveal", "TEAMMATE"): "وزميله", ("reveal", "OFFSIDE"): "متقدم",
        ("stat", "CHIP"): "الشريحه", ("stat", "FIVE"): "خمسمئه", ("stat", "ARAB"): "قطر",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "FANS"): "الناس", ("tag", "ROBOT"): "روبوتا", ("tag", "REFEREE"): "الحكم", ("tag", "BLAME"): "اللوم"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: noise-cancelling headphones"),
                   "stat": [("1", "CHIP IN THE BALL"), ("500", "CHECKS A SECOND"), ("2021", "FIRST TEST: ARAB CUP")],
                   "L": {"goal": "GOAL!", "nogoal": "NO GOAL", "felt": "THE BALL FELT A TOUCH", "pass": "THE PASS",
                         "attacker": "ATTACKER", "defender": "LAST DEFENDER", "q": "AHEAD RIGHT THEN?",
                         "cameras": "CAMERAS UNDER THE ROOF", "every": "EVERY PLAYER, ALL GAME",
                         "dot": "A PLAYER ISN'T A DOT", "knee": "KNEE: AHEAD", "feet": "FEET: BEHIND",
                         "computer": "EVERY BODY PART", "nearest": "THE DEFENDER'S NEAREST PART",
                         "pic1": "PICTURE 1", "pic2": "PICTURE 2", "between": "THE KICK: IN BETWEEN?",
                         "chip": "A MOTION CHIP", "phone": "LIKE IN YOUR PHONE", "kick": "THE EXACT KICK",
                         "light": "TOO LIGHT TO SEE", "unsure": "?", "feels": "THE CHIP FEELS IT",
                         "jolt": "A TINY JOLT", "when": "THE BALL: WHEN", "where": "THE CAMERAS: WHERE",
                         "brush": "THE BRUSH = THE PASS", "teammate": "TEAMMATE PAST THE LINE",
                         "offside": "OFFSIDE", "name": "OFFSIDE ROBOT", "robot": "FANS: \"A ROBOT!\"",
                         "blame": "THE REFEREE: BLAMED", "frame": "1/500 s"}},
            "ar_sa": {"follow": ("تابعنا", "القادم: سماعات تُلغي الضجيج"),
                      "stat": [("1", "شريحة في الكرة"), ("500", "مرة في الثانية"), ("2021", "أول تجربة: قطر")],
                      "L": {"goal": "هدف!", "nogoal": "أُلغي الهدف", "felt": "الكرة شعرت بلمسة", "pass": "التمريرة",
                            "attacker": "المهاجم", "defender": "آخر مدافع", "q": "متقدم في تلك اللحظة؟",
                            "cameras": "كاميرات في سقف الملعب", "every": "كل لاعب، طوال المباراة",
                            "dot": "اللاعب ليس نقطة", "knee": "الركبة: متقدمة", "feet": "القدمان: خلف الخط",
                            "computer": "كل أجزاء الجسم", "nearest": "أقرب جزء من المدافع",
                            "pic1": "صورة 1", "pic2": "صورة 2", "between": "الركلة: بين الصورتين؟",
                            "chip": "شريحة تشعر بالحركة", "phone": "مثل شريحة هاتفك", "kick": "لحظة الركلة بالضبط",
                            "light": "لمسة لا تُرى", "unsure": "؟", "feels": "الشريحة تشعر بها",
                            "jolt": "هزة صغيرة", "when": "الكرة: متى", "where": "الكاميرات: أين",
                            "brush": "اللمسة هي التمريرة", "teammate": "زميله متقدم على الخط",
                            "offside": "تسلل", "name": "روبوت التسلل", "robot": "الناس: روبوت!",
                            "blame": "اللوم على الحكم", "frame": "1/500"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "world": ("hook", "WORLD", 0.05), "goal": ("hook", "GOAL", 0.2), "cancel": ("hook", "CANCELLED", 0.4),
            "ball": ("hook", "BALL", 0.55), "touch": ("hook", "TOUCH", 0.75), "see": ("hook", "TINY", 0.95),
            "pass": ("break1", "PASS", 0.3), "sprint": ("break1", "SPRINTING", 0.2),
            "attacker": ("break1", "AHEAD", 0.7), "defender": ("break1", "DEFENDER", 0.85),
            "cameras": ("fix1", "CAMERAS", 0.15), "roof": ("fix1", "ROOF", 0.5), "every": ("fix1", "EVERY", 0.75),
            "dot": ("break2", "DOT", 0.3), "knee": ("break2", "KNEE", 0.55), "feet": ("break2", "FEET", 0.85),
            "computer": ("fix2", "COMPUTER", 0.1), "body": ("fix2", "BODY", 0.35), "line": ("fix2", "LINE", 0.6),
            "nearest": ("fix2", "NEAREST", 0.85),
            "pictures": ("break3", "PICTURES", 0.25), "steps": ("break3", "STEPS", 0.45),
            "between": ("break3", "BETWEEN", 0.85),
            "motion": ("fix3", "MOTION", 0.1), "cball": ("fix3", "BALL", 0.25), "phone": ("fix3", "PHONE", 0.55),
            "kick": ("fix3", "KICK", 0.9),
            "touches": ("break4", "TOUCHES", 0.2), "light": ("break4", "LIGHT", 0.5), "camera": ("break4", "CAMERA", 0.8),
            "chip4": ("fix4", "CHIP", 0.1), "feels": ("fix4", "FEELS", 0.3), "brush4": ("fix4", "BRUSH", 0.7),
            "jolts": ("fix4", "JOLTS", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "headphones": ("cta", "HEADPHONES", 0.9),
            "when": ("reveal", "WHEN", 0.1), "where": ("reveal", "WHERE", 0.3), "brush": ("reveal", "BRUSH", 0.55),
            "head": ("reveal", "HEAD", 0.65), "teammate": ("reveal", "TEAMMATE", 0.85), "pline": ("reveal", "OFFSIDE", 0.95),
            "s1": ("stat", "CHIP", 0.1), "s2": ("stat", "FIVE", 0.4), "s3": ("stat", "ARAB", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "fans": ("tag", "FANS", 0.05), "robot": ("tag", "ROBOT", 0.35), "referee": ("tag", "REFEREE", 0.6),
            "blame": ("tag", "BLAME", 0.9)})
        T["cancel1"] = max(T["cancel"], T["goal"] + 0.6)
        T["attacker1"] = max(T["attacker"], T["pass"] + 0.5)
        T["def1"] = max(T["defender"], T["attacker1"] + 0.4)
        T["every1"] = max(T["every"], T["cameras"] + 0.6)
        T["feet1"] = max(T["feet"], T["knee"] + 0.5)
        T["near1"] = max(T["nearest"], T["line"] + 0.4)
        T["between1"] = max(T["between"], T["steps"] + 0.4)
        T["kick1"] = max(T["kick"], T["phone"] + 0.5)
        T["camera1"] = max(T["camera"], T["light"] + 0.4)
        T["jolts1"] = max(T["jolts"], T["brush4"] + 0.3)
        T["where1"] = max(T["where"], T["when"] + 0.5)
        T["team1"] = max(T["teammate"], T["brush"] + 0.6)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["blame1"] = max(T["blame"], T["referee"] + 0.4)
        self.cut(s("fix1") - 0.12, "roof", 1)
        self.cut(s("break2") - 0.12, "body", -1)
        self.cut(s("break3") - 0.12, "frames", 1)
        self.cut(s("break4") - 0.12, "brush", -1)
        self.cut(s("cta") - 0.12, "pitch", 1)
        self.cut(s("reveal") - 0.12, "line", -1)
        self.cut(s("closer") - 0.12, "pitch", 1)
        self.cut(s("tag") - 0.2, "tag", -1)
        self.spans = [(T["def1"], T["every1"]), (T["feet1"], T["near1"]), (T["between1"], T["kick1"]),
                      (T["camera1"], T["jolts1"])]
        self.shakes = [(T["goal"] - 0.15, 0.4, 10), (T["cancel1"], 0.35, 8), (T["pass"], 0.25, 4),
                       (T["feet1"], 0.3, 5), (T["near1"], 0.25, 4), (T["between1"], 0.3, 5), (T["kick1"], 0.25, 4),
                       (T["jolts1"], 0.35, 7), (T["team1"], 0.35, 7), (s("closer") + 0.2, 0.35, 6),
                       (T["blame1"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1E3A5F", "#0B1120"])

    # ------------------------------------------------------------------ the hook story (used by pitch and line)
    def story(self, t, t_goal):
        """Where everything is in the header goal: a cross, a brush on red A's head, red B shoots into the net.
        Returns a dict of positions and the ball's place, for any time t (t_goal = the moment the net bulges)."""
        tb = t_goal - 1.05                                  # the brush on A's head
        ts = t_goal - 0.45                                  # B's shot
        A = (560, GROUND)
        B = (790, GROUND)
        D = (700, GROUND)                                   # the last defender, between them
        headA = (A[0] + 50, GROUND - 300)
        if t < tb:
            u = prog(t, tb - 1.0, tb)
            bx, by = lerp(60, headA[0], u), lerp(560, headA[1], u) - math.sin(u * math.pi) * 120
        elif t < ts:
            u = prog(t, tb, ts)
            bx, by = lerp(headA[0], B[0] + 40, u), lerp(headA[1], GROUND - 40, u) - math.sin(u * math.pi) * 80
        else:
            u = e_out(prog(t, ts, t_goal))
            bx, by = lerp(B[0] + 40, 1020, u), lerp(GROUND - 40, GROUND - 230, u)
        return {"A": A, "B": B, "D": D, "ball": (bx, by), "tb": tb, "ts": ts}

    # ------------------------------------------------------------------ set: pitch (hook, break1, cta, closer)
    def zoom_in(self, c, z, cx, gy=GROUND, sy=1170):
        """Start drawing the side view zoomed by z around world x = cx, the ground line landing on screen y = sy."""
        self._zoom = (z, cx, gy, sy)
        c.save()
        c.translate(540, sy)
        c.scale(z, z)
        c.translate(-cx, -gy)

    def zp(self, x, y):
        z, cx, gy, sy = getattr(self, "_zoom", (1.0, 540, GROUND, GROUND))
        return (x - cx) * z + 540, (y - gy) * z + sy

    def draw_pitch(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        if ph == "hook":
            self.post.light, self.post.rays, self.post.dust = (700, 120), 0.4, 0.25
            self.zoom_in(c, 1.3, 700)
            stadium(c, t, roof_y=-200)
            st = self.story(t, T["goal"])
            bulge = math.exp(-((t - T["goal"]) * 4) ** 2) if t > T["goal"] - 0.3 else 0.0
            goal(c, 1000, GROUND - 10, 1.0, bulge=bulge)
            runner(c, st["D"][0], GROUND, 1.0, t * 9 + 1.0, BLUE, run=0.8)
            runner(c, st["A"][0], GROUND, 1.0, t * 9, RED, run=0.6, lean=0.05 - 0.15 * prog(t, st["tb"] - 0.3, st["tb"]))
            kick = prog(t, st["ts"] - 0.25, st["ts"]) * (1 - prog(t, st["ts"], st["ts"] + 0.4))
            runner(c, st["B"][0], GROUND, 1.0, t * 9 + 2.0 + kick * 2.0, RED, run=0.7 + 0.3 * kick)
            runner(c, 960, GROUND, 0.95, 0.0, KEEPER, run=0.2 + 0.6 * prog(t, st["ts"], T["goal"]), lean=-0.3)
            bx, by = st["ball"]
            if t < T["goal"] + 0.2:
                for j in range(5):                          # the ball's trail
                    q = self.story(t - j * 0.04, T["goal"])["ball"]
                    c.drawCircle(q[0], q[1], 22 - j * 3, P("#FFFFFF", 0.25 - j * 0.04))
                ball(c, bx, by, 24, rot=t * 400)
            else:
                ball(c, 1050, GROUND - 60 + 40 * prog(t, T["goal"] + 0.2, T["goal"] + 0.7), 24, rot=t * 50)
            c.restore()
            sb = 2 if t >= T["cancel1"] else 1 if t >= T["goal"] else 0
            scoreboard(c, 540, 330, sb, a=prog(t, T["goal"] - 0.2, T["goal"] + 0.1))
            hb = prog(t, T["ball"] - 0.2, T["ball"] + 0.3)        # the ball's heartbeat
            if hb > 0:
                c.drawRRect(rr(80, 470, 920, 230, 26), P("#020617", 0.8 * hb))
                ball(c, 180, 585, 60, rot=0, a=hb, xray=0.8 * hb, glow=prog(t, T["touch"], T["touch"] + 0.3))
                heartbeat(c, 280, 960, 600, t, spike_x=lerp(280, 960, 0.62),
                          k=prog(t, T["ball"], T["touch"] + 0.6), a=hb, amp=90)
        elif ph in ("break1", "cta"):
            self.post.light, self.post.rays, self.post.dust = (700, 120), 0.35, 0.2
            self.zoom_in(c, 1.3, 640)
            stadium(c, t, roof_y=-200)
            goal(c, 1000, GROUND - 10, 1.0)
            frz = prog(t, T["pass"], T["pass"] + 0.35) if ph == "break1" else 1.0
            tt = lerp(t, T["pass"] + 0.2, frz) if ph == "break1" else 0.0
            sp = 1 - frz * 0.98
            passer = runner(c, 330, GROUND, 0.95, tt * 9 + 0.5, RED, run=0.9 * sp + 0.1)
            dfd = runner(c, 660, GROUND, 1.0, tt * 9 + 2.4, BLUE, run=0.9 * sp + 0.1)
            att = runner(c, 600 + 50 * prog(t, s("break1"), T["pass"]), GROUND, 1.0, tt * 9 + 1.2, RED,
                         run=0.9 * sp + 0.1, glow=prog(t, T["attacker1"], T["attacker1"] + 0.3) if ph == "break1" else 0)
            runner(c, 950, GROUND, 0.95, 0.0, KEEPER, run=0.15, lean=-0.2)
            bx = lerp(passer["to0"][0] + 10, passer["to0"][0] + 150, prog(t, T["pass"], T["pass"] + 0.4)) if ph == "break1" else 410
            ball(c, bx, GROUND - 24, 22, rot=t * 300 * (1 - frz))
            if ph == "break1":
                lk = prog(t, T["def1"], T["def1"] + 0.4)
                offside_line(c, dfd["front"], 780, GROUND + 60, k=lk, a=1.0, col=LINE_BLUE)
                if lk > 0:
                    dashed(c, att["front"], 780, att["front"], GROUND + 60, WARN, w=5, dash=14, gap=10, a=lk)
                self.ui["att"] = self.zp(att["front"], att["top"])
                self.ui["dfd"] = self.zp(dfd["front"], dfd["top"])
                self.ui["pass"] = self.zp(bx, GROUND - 24)
            c.restore()
            if ph == "break1":
                fl = math.exp(-((t - T["pass"] - 0.1) * 9) ** 2)
                if fl > 0.02:
                    c.drawRect(R(0, 0, W, 1260), P("#FFFFFF", 0.5 * fl))
        else:                                              # closer: night, the whole system at work (the cover)
            self.post.light, self.post.rays, self.post.dust = (540, 120), 0.55, 0.35
            stadium(c, t, night=1.0, cams=1.0, roof_y=170)
            for j in range(6):
                light_cone(c, 110 + j * 172, 270, 90 + (j - 2.5) * 9, 1000, 16, TRACK, 0.13)
            self.zoom_in(c, 1.35, 690, sy=1190)
            goal(c, 1000, GROUND - 10, 1.0)
            dfd = runner(c, 690, GROUND, 1.0, 2.4, BLUE, run=0.7, skel=1.0)
            runner(c, 560, GROUND, 1.0, 1.2, RED, run=0.7, skel=1.0)
            runner(c, 810, GROUND, 1.0, 0.4, RED, run=0.7, skel=1.0, glow=0.5)
            offside_line(c, dfd["front"], 760, GROUND + 60, k=1.0)
            c.restore()
            c.drawRRect(rr(70, 520, 940, 200, 26), P("#020617", 0.7))
            ball(c, 190, 620, 70, rot=t * 40, xray=0.85, glow=0.9)
            heartbeat(c, 290, 980, 630, t, spike_x=lerp(290, 980, 0.55), k=1.0, amp=70, w=7)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#205E37", "#05070F"]))

    def ui_pitch(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 470, "goal", T["goal"], T["cancel1"] - 0.05, accent=GOOD, size=56)
            self.chip(540, 470, "nogoal", T["cancel1"], T["ball"] - 0.25, accent=WARN, size=56)
            self.chip(540, 760, "felt", T["touch"] - 0.2, s("break1") + 0.1, accent="#34D399", size=46)
            self.red(T["cancel1"], 1.0)
        elif ph == "break1":
            px, py = self.ui.get("pass", (300, GROUND))
            self.label(px, py - 20, 300, 520, "pass", T["pass"], T["attacker1"], accent=HILITE, size=38)
            self.chip(300, 400, "attacker", T["attacker1"], s("fix1") - 0.1, accent=RED[0], size=44)
            self.chip(780, 400, "defender", T["def1"] - 0.1, s("fix1") - 0.1, accent=LINE_BLUE, size=44)
            self.chip(540, 560, "q", T["def1"] + 0.3, s("fix1") - 0.1, accent=HILITE, size=46)
            self.badge("alert", T["def1"] + 0.3, s("fix1") - 0.2, x=920, y=680)
        elif ph == "closer":
            self.chip(540, 430, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: roof (fix1)
    def draw_roof(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 140), 0.45, 0.3
        stadium(c, t, night=0.35, cams=prog(t, T["cameras"] - 0.3, T["roof"] + 0.4), roof_y=200)
        goal(c, 1000, GROUND - 10, 1.0)
        k = prog(t, T["roof"], T["every1"])
        for j in range(6):
            light_cone(c, 110 + j * 172, 300, 90 + (j - 2.5) * 10, 1000, 18, TRACK, 0.16 * k)
        runs = ((170, RED, 0.3), (430, BLUE, 1.6), (600, RED, 2.7), (690, BLUE, 0.9), (930, KEEPER, 0.0))
        tr = prog(t, T["every1"] - 0.2, T["every1"] + 0.6)
        for i, (px, kit, ph0) in enumerate(runs):
            x = px + math.sin(t * 0.8 + i) * 30
            J = runner(c, x, GROUND, 0.95 if kit is KEEPER else 1.0, t * 8 + ph0, kit, run=0.2 if kit is KEEPER else 0.85,
                       skel=0.6 * tr)
            if tr > 0:                                     # a tracking box round each player
                bx0, by0 = x - 80, J["top"] - 10
                for (cx, cy, dx_, dy_) in ((bx0, by0, 1, 1), (bx0 + 160, by0, -1, 1), (bx0, GROUND + 10, 1, -1),
                                           (bx0 + 160, GROUND + 10, -1, -1)):
                    c.drawLine(cx, cy, cx + 30 * dx_, cy, P(TRACK, tr, stroke=5))
                    c.drawLine(cx, cy, cx, cy + 30 * dy_, P(TRACK, tr, stroke=5))
        ball(c, 260 + math.sin(t) * 20, GROUND - 24, 22, rot=t * 200)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#205E37", "#05070F"]))

    def ui_roof(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.label(282, 280, 400, 470, "cameras", T["cameras"], T["every1"] - 0.1, accent=TRACK, size=40)
        self.chip(540, 470, "every", T["every1"], s("break2") - 0.12, accent=GOOD, size=46)
        self.badge("check", T["every1"] + 0.2, s("break2") - 0.15, x=920, y=600)

    # ------------------------------------------------------------------ set: body (break2, fix2)
    def draw_body(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (700, 200), 0.35, 0.2
        vrect(c, 0, 0, W, 1260, ["#0E2A1A", "#174A2C", "#0E2A1A"], [0.0, 0.6, 1.0])
        for j in range(9):
            c.drawRect(R(j * 120, 960, 120, 300), P(GRASS[j % 2], 0.9))
        gy_a, gy_d, sc_a, sc_d = 1200, 1090, 2.0, 1.75
        ax_ = 400
        probe = runner(c, 0, 0, sc_a, 1.57, RED, run=0.9, lean=0.2, fold=(1.05, 1.95), a=0.0)
        knee_off = max(probe["kn0"][0], probe["kn1"][0])
        toe_off = max(probe["to0"][0], probe["to1"][0], probe["an0"][0], probe["an1"][0])
        x_line = ax_ + toe_off + 0.45 * (knee_off - toe_off)
        probe_d = runner(c, 0, 0, sc_d, 2.4, BLUE, run=0.45, lean=0.38, a=0.0)
        dx_ = x_line - max(probe_d["to0"][0], probe_d["to1"][0])
        skel = prog(t, T["body"] - 0.2, T["body"] + 0.4) if ph == "fix2" else 0.0
        dot = 0.0
        if ph == "break2":
            dot = 1 - prog(t, T["dot"], T["dot"] + 0.45)
        bodies = 1 - dot
        dfd = runner(c, dx_, gy_d, sc_d, 2.4, BLUE, run=0.45, lean=0.38, skel=skel, a=bodies)
        att = runner(c, ax_, gy_a, sc_a, 1.57, RED, run=0.9, lean=0.2, fold=(1.05, 1.95), skel=skel, a=bodies)
        if dot > 0:                                         # first the players as two dots
            c.drawCircle(ax_ + 40, gy_a - 200, 44, P(RED[0], dot))
            c.drawCircle(dx_ + 40, gy_d - 190, 40, P(BLUE[0], dot))
        if ph == "break2":
            lk = prog(t, T["dot"] + 0.1, T["knee"])
            offside_line(c, x_line, 330, gy_a + 40, k=lk)
            kx, ky = max((att["kn0"], att["kn1"]), key=lambda p_: p_[0])
            kp = prog(t, T["knee"] - 0.2, T["knee"] + 0.2)
            if kp > 0:
                add_glow(c, kx, ky, 90, WARN, 0.7 * kp)
                c.drawCircle(kx, ky, 30, P(WARN, kp, stroke=8))
            fp = prog(t, T["feet1"] - 0.2, T["feet1"] + 0.2)
            if fp > 0:
                for k_ in ("to0", "to1"):
                    c.drawCircle(att[k_][0], att[k_][1], 26, P(GOOD, fp, stroke=8))
            self.ui["knee"] = (kx, ky)
            self.ui["feet"] = max((att["to0"], att["to1"]), key=lambda p_: p_[0])
        else:
            k_new = e_io(prog(t, T["line"], T["near1"]))
            nx = lerp(x_line, dfd["front"], k_new)
            offside_line(c, nx, 330, gy_a + 40, k=1.0)
            if k_new < 1:
                offside_line(c, x_line, 330, gy_a + 40, k=1.0, a=0.35 * (1 - k_new), col="#94A3B8")
            part = min(("head", "sh", "kn0", "kn1", "to0", "to1"), key=lambda k_: abs(dfd[k_][0] - dfd["front"]))
            px, py = dfd[part]
            pk = prog(t, T["line"], T["near1"])
            if pk > 0:
                add_glow(c, px, py, 80, LINE_BLUE, 0.6 * pk)
                c.drawCircle(px, py, 28, P(LINE_BLUE, pk, stroke=8))
            self.ui["near"] = (px, py)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#174A2C", "#05070F"]))

    def ui_body(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.chip(540, 300, "dot", s("break2") + 0.1, T["knee"] - 0.1, accent=HILITE, size=50)
            kx, ky = self.ui.get("knee", (700, 900))
            self.label(kx, ky, 830, 300, "knee", T["knee"], s("fix2") - 0.12, accent=WARN, size=40)
            fx_, fy = self.ui.get("feet", (700, 1150))
            self.label(fx_, fy, 260, 300, "feet", T["feet1"], s("fix2") - 0.12, accent=GOOD, size=40)
            self.badge("alert", T["feet1"], s("fix2") - 0.2, x=160, y=470)
            self.red(T["feet1"], 1.0)
        else:
            self.chip(540, 300, "computer", T["body"] - 0.2, T["line"], accent=TRACK, size=50)
            nx, ny = self.ui.get("near", (700, 800))
            self.label(nx, ny, 540, 300, "nearest", T["line"] + 0.2, s("break3") - 0.12, accent=LINE_BLUE, size=36)
            self.badge("check", T["near1"], s("break3") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: frames (break3, fix3)
    def draw_frames(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.3, 0.25
        vrect(c, 0, 0, W, 1260, ["#0F172A", "#1E293B", "#0F172A"], [0.0, 0.5, 1.0])
        if ph == "break3":
            for j, (fx_, foot, bx) in enumerate(((290, -0.4, 0), (790, 0.9, 1))):    # two camera pictures
                k = prog(t, T["pictures"] - 0.3 + j * 0.45, T["pictures"] + j * 0.45)
                if k <= 0:
                    continue
                c.save()
                c.translate(fx_, 640)
                c.scale(e_back(k), e_back(k))
                c.drawRRect(rr(-220, -260, 440, 520, 20), P("#111827"))
                c.drawRRect(rr(-200, -240, 400, 480, 14), P("#2E8B4F"))
                for q in range(8):                          # film holes
                    c.drawRect(R(-210 + q * 54, -256, 30, 12), P("#E5E7EB", 0.7))
                    c.drawRect(R(-210 + q * 54, 244, 30, 12), P("#E5E7EB", 0.7))
                c.save()
                c.clipRect(R(-200, -240, 400, 480))
                J = runner(c, -40, 200, 1.1, 0.4 + foot * 1.6, RED, run=0.9)
                if bx == 0:
                    ball(c, J["to0"][0] + 34, 200 - 26, 26)
                else:
                    ball(c, 150, 120, 26)
                    c.drawLine(40, 160, 130, 125, P("#FFFFFF", 0.5, stroke=6))
                c.restore()
                c.restore()
            y_ = 1020
            c.drawLine(120, y_, 960, y_, P("#64748B", 1, stroke=6))
            for j, x in enumerate((290, 790)):
                c.drawLine(x, y_ - 30, x, y_ + 30, P("#E2E8F0", 1, stroke=8))
            bk = prog(t, T["between1"] - 0.3, T["between1"])
            if bk > 0:
                c.drawCircle(560, y_, 22 * e_back(bk), P(WARN, 1))
                add_glow(c, 560, y_, 90, WARN, 0.6 * bk)
        else:
            k = e_out(prog(t, s("fix3") - 0.1, T["motion"] + 0.3))
            xr = prog(t, T["motion"], T["cball"] + 0.3)
            ball(c, 540, 600, 250 * k + 10, rot=t * 20, xray=xr, glow=0.3 * xr)
            pk = prog(t, T["phone"] - 0.3, T["phone"] + 0.2)
            if pk > 0:                                      # a phone turning its screen, beside the ball
                ang = 90 * e_io(prog(t, T["phone"], T["phone"] + 0.8))
                c.save()
                c.translate(880, 330)
                c.rotate(-ang)
                c.drawRRect(rr(-70, -120, 140, 240, 22), P("#111827", pk))
                c.drawRRect(rr(-60, -105, 120, 210, 14), P("#38BDF8", pk))
                c.drawRRect(rr(-14, -20, 28, 40, 4), P("#10B981", pk))
                c.restore()
                c.drawLine(880, 450, 650, 560, P(TRACK, 0.6 * pk, stroke=5))
            y_ = 1020                                        # the fine timeline: the exact kick
            tk = prog(t, T["kick"] - 0.8, T["kick1"])
            c.drawLine(120, y_, 960, y_, P("#64748B", 1, stroke=6))
            for j in range(int(84 * tk)):
                x = 120 + j * 10
                c.drawLine(x, y_ - 14, x, y_ + 14, P("#94A3B8", 0.8, stroke=2))
            for x in (290, 790):
                c.drawLine(x, y_ - 30, x, y_ + 30, P("#E2E8F0", 1, stroke=8))
            kk = prog(t, T["kick1"] - 0.2, T["kick1"] + 0.2)
            if kk > 0:
                c.drawLine(560, y_ - 50, 560, y_ + 50, P(GOOD, kk, stroke=10))
                add_glow(c, 560, y_, 100, GOOD, 0.6 * kk)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0F172A", "#05070F"]))

    def ui_frames(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(290, 300, "pic1", T["pictures"] - 0.2, s("fix3") - 0.12, accent="#E2E8F0", size=40)
            self.chip(790, 300, "pic2", T["pictures"] + 0.25, s("fix3") - 0.12, accent="#E2E8F0", size=40)
            self.chip(540, 930, "between", T["between1"] - 0.2, s("fix3") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["between1"], s("fix3") - 0.2, x=160, y=470)
            self.red(T["between1"], 1.0)
        else:
            self.chip(540, 300, "chip", T["motion"], T["phone"] - 0.1, accent="#34D399", size=50)
            self.chip(540, 300, "phone", T["phone"] - 0.1, T["kick1"] - 0.2, accent=TRACK, size=50)
            self.chip(540, 930, "kick", T["kick1"] - 0.2, s("break4") - 0.12, accent=GOOD, size=46)
            self.badge("check", T["kick1"], s("break4") - 0.15, x=160, y=470)

    # ------------------------------------------------------------------ set: brush (break4, fix4)
    def draw_brush(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (800, 200), 0.35, 0.3
        vrect(c, 0, 0, W, 1260, ["#16213E", "#22305A", "#141B2E"], [0.0, 0.5, 1.0])
        add_glow(c, 800, 200, 260, "#FFF1C9", 0.25)
        loop = s("break4") if ph == "break4" else s("fix4")
        u = ((t - loop) / 2.6) % 1.0                         # the ball crossing the head, in slow motion
        hx, hy = 520, 820
        c.drawRRect(rr(hx - 300, hy + 170, 520, 420, 150), P(RED[0]))                    # shoulders, plain shirt
        c.drawRRect(rr(hx - 300, hy + 170, 520, 420, 150), P(RED[1], 0.5, stroke=10))
        c.drawRect(R(hx - 55, hy + 90, 100, 110), P(shade(SKIN, -0.1)))                  # neck
        c.drawCircle(hx, hy, 150, P(SKIN))
        c.drawCircle(hx - 20, hy - 35, 145, P("#2B2118"))                                # hair
        c.drawCircle(hx + 38, hy + 28, 118, P(SKIN))
        c.drawOval(R(hx - 46, hy - 12, 46, 70), P(shade(SKIN, -0.18)))                   # ear
        bx = lerp(-120, 1200, u)
        by = hy - 252 + (bx - (hx - 20)) ** 2 / 9000.0
        near = math.exp(-((bx - (hx - 20)) / 80.0) ** 2)
        for j in range(9):                                  # hair strands flicked by the brush
            ang = math.radians(-125 + j * 9)
            sx, sy = hx - 20 + math.cos(ang) * 145, hy - 35 + math.sin(ang) * 145
            ln = 16 + 34 * near
            c.drawLine(sx, sy, sx + math.cos(ang - 0.4 * near) * ln, sy + math.sin(ang - 0.4 * near) * ln,
                       P("#2B2118", 1, stroke=9))
        if near > 0.2 and ph == "fix4":
            add_glow(c, hx - 20, hy - 190, 120, "#34D399", 0.6 * near)
        ball(c, bx, by, 80, rot=u * 720, glow=(near if ph == "fix4" else 0.0))
        if ph == "break4":
            ck = prog(t, T["camera1"] - 0.4, T["camera1"])
            for j, (cx, cy) in enumerate(((170, 420), (910, 430))):
                camera_box(c, cx, cy, 1.5, a=ck, ang=(-25 if j == 0 else 25))
                if ck > 0:
                    text(c, "?", cx, cy + 140, 96, "#FDE68A", "Poppins-Black", a=ck * (0.6 + 0.4 * math.sin(t * 6)))
        else:
            k = prog(t, T["feels"] - 0.3, T["jolts1"] + 0.6)
            hb_ = prog(t, T["chip4"] - 0.3, T["chip4"])
            c.drawRRect(rr(60, 1010, 960, 210, 24), P("#020617", 0.8 * hb_))
            heartbeat(c, 90, 990, 1125, t, spike_x=lerp(90, 990, 0.55), k=k, a=hb_, amp=90)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#141B2E", "#05070F"]))

    def ui_brush(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 300, "light", T["light"] - 0.2, s("fix4") - 0.12, accent=WARN, size=52)
            self.badge("alert", T["camera1"], s("fix4") - 0.2, x=920, y=1150)
            self.red(T["camera1"], 1.0)
        else:
            self.chip(540, 300, "feels", T["chip4"] - 0.1, T["jolts1"] - 0.2, accent="#34D399", size=52)
            self.chip(540, 300, "jolt", T["jolts1"] - 0.2, s("cta") - 0.12, accent=GOOD, size=52)
            self.badge("check", T["jolts1"], s("cta") - 0.15, x=920, y=1150)

    # ------------------------------------------------------------------ set: line (reveal, stat)
    def draw_line(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 160), 0.4, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1736", "#13255A", "#0B1736"], [0.0, 0.55, 1.0])
        cams = prog(t, T["where1"] - 0.3, T["where1"] + 0.3)
        for j in range(5):
            camera_box(c, 140 + j * 200, 250, 0.9, a=cams)
            light_cone(c, 140 + j * 200, 290, 90 + (j - 2) * 12, 1100, 18, TRACK, 0.14 * cams)
        self.zoom_in(c, 1.35, 680, sy=1190)
        for j in range(9):                                   # the replay's pitch, drawn as a grid
            c.drawRect(R(j * 120, 930, 120, 360), P(mix(GRASS[j % 2], "#0B1736", 0.45)))
        for j in range(12):
            c.drawLine(j * 100, 930, j * 100 - 80, 1290, P(TRACK, 0.15, stroke=2))
        tb = T["goal"] - 1.05                                # the frozen moment: the brush on A's head
        st = self.story(tb, T["goal"])
        dfd = runner(c, st["D"][0], GROUND, 1.0, 1.0, BLUE, run=0.8, skel=cams, ghost=1.0)
        runner(c, st["A"][0], GROUND, 1.0, 0.0, RED, run=0.6, skel=cams, ghost=1.0, lean=-0.1)
        tm = prog(t, T["team1"] - 0.3, T["team1"] + 0.2)
        B = runner(c, st["B"][0], GROUND, 1.0, 2.0, RED, run=0.7, skel=cams, ghost=1.0, glow=tm)
        bx, by = st["ball"]
        wk = prog(t, T["when"] - 0.2, T["when"] + 0.3)
        br = math.exp(-((t - T["brush"]) * 3) ** 2)
        ball(c, bx + 10, by - 30, 26, glow=max(wk * 0.6, br))
        lk = prog(t, T["team1"] - 0.6, T["team1"])
        offside_line(c, dfd["front"], 780, GROUND + 60, k=lk)
        if tm > 0:
            offside_line(c, B["front"], 780, GROUND + 60, k=tm, col=WARN, w=8)
        self.ui["head"] = self.zp(st["A"][0] + 50, GROUND - 300)
        self.ui["B"] = self.zp(B["front"], B["top"])
        c.restore()
        if wk > 0:
            c.drawRRect(rr(90, 470, 900, 200, 24), P("#020617", 0.75 * wk))
            heartbeat(c, 120, 960, 580, t, spike_x=lerp(120, 960, 0.5), k=prog(t, T["when"], T["brush"] + 0.4),
                      a=wk, amp=80)
        if ph == "stat":
            c.drawRect(R(0, 0, W, 1260), P("#020617", 0.35 * prog(t, s("stat"), s("stat") + 0.4)))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#13255A", "#05070F"]))

    def ui_line(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(290, 730, "when", T["when"] - 0.1, T["brush"] - 0.3, accent="#34D399", size=40)
            self.chip(790, 730, "where", T["where1"] - 0.1, T["brush"] - 0.3, accent=TRACK, size=40)
            hx, hy = self.ui.get("head", (610, 850))
            self.label(hx, hy, 330, 730, "brush", T["brush"] - 0.1, T["team1"] - 0.1, accent=HILITE, size=38)
            bx_, by_ = self.ui.get("B", (850, 850))
            self.label(bx_, by_ + 40, 720, 730, "teammate", T["team1"], s("stat") - 0.1, accent=WARN, size=36)
            self.chip(540, 300, "offside", T["team1"] + 0.2, s("stat") - 0.1, accent=WARN, size=60)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (540, 160), 0.45, 0.3
        stadium(c, t, night=0.5, roof_y=-100)
        rob = prog(t, T["robot"] - 0.3, T["robot"] + 0.2)
        camera_box(c, 830, 380, 2.4, a=1.0, ang=10 * math.sin(t * 3) * rob, eyes=1.0)
        if rob > 0:                                          # the 'robot' whistles, innocent
            for j in range(3):
                u = (t * 0.8 + j / 3) % 1.0
                text(c, "~", 930 + u * 80, 340 - u * 90, 56, "#FDE68A", "Poppins-Black", a=rob * (1 - u))
        person(c, 470, 1200, 520, REF[0], t, pose="shrug" if t > T["blame1"] else "stand", face=1, skin=SKIN,
               hair="#1F1A17")
        bl = prog(t, T["blame1"] - 0.3, T["blame1"] + 0.3)
        rng = random.Random(3)
        for j in range(10):                                   # the crowd's anger flying at him
            ang = rng.uniform(math.pi * 0.9, math.pi * 2.1)
            d = lerp(560, 260, e_out(clamp(bl * 1.4 - j * 0.05)))
            x, y = 470 + math.cos(ang) * d, 860 + math.sin(ang) * d * 0.7
            c.drawRRect(rr(x - 50, y - 34, 100, 68, 26), P("#F8FAFC", 0.92 * bl))
            text(c, "!!", x, y + 17, 46, WARN, "Poppins-Black", a=bl)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#205E37", "#05070F"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 560, "robot", T["robot"] - 0.2, T["referee"] - 0.1, accent=TRACK, size=50)
        self.chip(540, 560, "blame", T["referee"] - 0.1, self.duration + 1, accent=WARN, size=50)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        st = self.story(0.0, T["goal"])
        ev = [(0.05, sfx.hum(2.4, 70.0), -22), (st["tb"], sfx.tick(), -10), (st["ts"], sfx.thunk(61), -4),
              (T["goal"] - 0.05, sfx.whoosh(0.5, True, 62), -6), (T["goal"], sfx.chime(), -4),
              (T["cancel1"], sfx.womp(), -6), (T["cancel1"] + 0.05, sfx.alarm(2, 700.0), -12),
              (T["touch"], sfx.beep(1400.0, 0.08), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["pass"], sfx.thunk(64), -6),
               (T["pass"] + 0.08, sfx.click(65), -6), (T["def1"], sfx.tick(), -8), (T["def1"] + 0.3, sfx.alarm(2, 820.0), -14)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 66), -6), (T["cameras"], sfx.click(67), -8),
               (T["roof"], sfx.beep(1200.0, 0.06), -12), (T["every1"], sfx.ding(), -8), (T["every1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 68), -6), (T["knee"], sfx.tick(), -6),
               (T["feet1"], sfx.womp(), -10)]
        ev += [(T["body"], sfx.beep(1500.0, 0.08), -12), (T["near1"], sfx.ding(), -8), (T["near1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, False, 69), -6), (T["pictures"], sfx.click(70), -6),
               (T["pictures"] + 0.45, sfx.click(71), -6), (T["between1"], sfx.alarm(2, 820.0), -14)]
        ev += [(T["motion"], sfx.whoosh(0.4, True, 72), -10), (T["phone"], sfx.tick(), -8), (T["kick1"], sfx.ding(), -8),
               (T["kick1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 73), -6), (T["camera1"], sfx.womp(), -10)]
        ev += [(T["feels"], sfx.beep(1300.0, 0.08), -10), (T["jolts1"], sfx.pop(74), -6), (T["jolts1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["when"], sfx.beep(1400.0, 0.08), -10),
               (T["brush"], sfx.tick(), -6), (T["team1"], sfx.alarm(2, 760.0), -12), (T["team1"] + 0.3, sfx.ding(), -8)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["robot"], sfx.pop(105), -6),
               (T["blame1"], sfx.womp(), -8)]
        return ev


NAME = "offside"
EPISODE = Offside
