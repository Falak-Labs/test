"""Episode 146 - why a highlighter glows (plain yellow ink would cover your words, so the ink is see-through; a dye in the ink
soaks up light you cannot see and gives it back as yellow, so the stripe sends out yellow light of its own; no light, no glow,
and under a black light the ink glows hard; yellow is the best color for photocopies because it leaves no shadow on the copy;
the first highlighter came out in 1963 and yellow is still the most common color - the researched entry in
higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up pen, no brand, no faces.

Sets: desk (hook: a stripe glows with no battery; break1: plain ink hides the words; fix1: see-through ink; break2: pale against
bright; tag: the whole page highlighted, nothing stands out), macro (fix2: dye molecules soak up unseen light and give back yellow),
dark (break3: the lamp goes off and the glow stops; fix3: a black light and the ink glows hard), pens (break4: why yellow?; stat:
yellow wears the crown), copier (fix4: a yellow stripe vanishes on the copy, a dark one leaves a gray bar), show (cta, reveal:
unseen light in, yellow out; closer: the pen for the cover).
"""
from v2_base import *  # noqa: F401,F403

YEL = "#FFEA00"
PAPER = "#F5F2E9"
INKB = "#2B3345"
UV, VIO = "#B79CFF", "#7C3AED"
PENC = ("#FF5FA2", "#4ADE80", "#FB923C", "#60A5FA", "#C084FC")
ROW_Y = [600 + 82 * i for i in range(7)]
PAGE_R = (110, 520, 860, 640)


# ---------------------------------------------------------------------------------------------- small helpers
def foot(c, col="#0B1030"):
    c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [col, "#05070F"]))


def bz(p0, p1, p2, p3, n=44):
    pts = []
    for i in range(n + 1):
        u = i / n
        w = 1 - u
        pts.append((w ** 3 * p0[0] + 3 * w * w * u * p1[0] + 3 * w * u * u * p2[0] + u ** 3 * p3[0],
                    w ** 3 * p0[1] + 3 * w * w * u * p1[1] + 3 * w * u * u * p2[1] + u ** 3 * p3[1]))
    return pts


def at(pts, u):
    u = clamp(u)
    f = u * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    k = f - i
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k


def stroke_pts(c, pts, col, w, a=1.0):
    if a <= 0:
        return
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    c.drawPath(path, P(col, a, stroke=w))


def flow2(c, pts, t, col, k=1.0, n=8, speed=0.5, r=8.0, a=1.0, rev=False):
    """Bright light dots running along a path; k 0..1 fades the dots in one after the other."""
    if a <= 0 or k <= 0:
        return
    for i in range(n):
        al = clamp(k * n - i) * a
        if al <= 0:
            continue
        u = (t * speed + i / n) % 1.0
        x, y = at(pts, 1 - u if rev else u)
        add_glow(c, x, y, r * 3.2, col, 0.75 * al)
        c.drawCircle(x, y, r, P("#FFFFFF", 0.95 * al))
        c.drawCircle(x, y, r * 0.6, P(col, al))


def no_sign(c, x, y, r, a=1.0, t=0.0):
    if a <= 0:
        return
    pr = 1 + 0.05 * math.sin(t * 8)
    add_glow(c, x, y, r * 2.2, WARN, 0.5 * a)
    c.drawCircle(x, y, r * pr + r * 0.2, P("#FFFFFF", 0.95 * a, stroke=r * 0.1))
    c.drawCircle(x, y, r * pr, P(WARN, a, stroke=r * 0.2))
    c.drawLine(x - r * 0.62, y + r * 0.62, x + r * 0.62, y - r * 0.62, P(WARN, a, stroke=r * 0.2))


def big_eye(c, x, y, s, pupil, a=1.0, slash=0.0):
    """A big eye; pupil 0..1 opens the pupil; slash 0..1 draws a red bar through it."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-170, 0)
    p.quadTo(0, -150, 170, 0)
    p.quadTo(0, 150, -170, 0)
    p.close()
    c.drawPath(p, P("#F8FAFC", a))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawCircle(0, 0, 80, rad_paint(0, 0, 80, ["#7DD3FC", "#2563EB", "#1E3A8A"], [0.0, 0.7, 1.0], a=a))
    c.drawCircle(0, 0, 16 + 44 * pupil, P("#050816", a))
    c.drawCircle(-24, -28, 12, P("#FFFFFF", 0.9 * a))
    c.restore()
    c.drawPath(p, P("#94A3B8", a, stroke=7))
    if slash > 0:
        c.drawLine(-150, 110 * slash - 20, 150 - 300 * (1 - slash), -110 * slash + 20, P(WARN, a, stroke=22))
    c.restore()


_ROWS = {}


def row_bars(seed, total):
    key = (seed, int(total))
    if key not in _ROWS:
        rng = random.Random(seed)
        out, x = [], 0
        while True:
            w = rng.choice((50, 70, 90, 110, 140, 170))
            if x + w > total:
                break
            out.append((x, w))
            x += w + 20
        _ROWS[key] = out
    return _ROWS[key]


def page(c, x, y, w, h, row_ys, seed=3, a=1.0, bar_h=24, margin=50, ink=INKB):
    """A sheet of paper with rows of 'words' (dark bars)."""
    c.drawRRect(rr(x + 6, y + 14, w, h, 26), P("#000000", 0.35 * a, blur=16))
    c.drawRRect(rr(x, y, w, h, 24), lin_paint(0, y, 0, y + h, ["#FFFFFF", PAPER], None, a))
    for i, ry in enumerate(row_ys):
        for wx, ww in row_bars(seed + i, w - 2 * margin - (200 if i % 3 == 2 else 0)):
            c.drawRRect(rr(x + margin + wx, ry - bar_h / 2, ww, bar_h, bar_h / 2), P(ink, 0.9 * a))


def stripe(c, x0, x1, y, h, mode="see", a=1.0, glow=0.0, t=0.0, col=YEL):
    """A highlighter stripe.  mode "see": see-through (multiply, the words stay), "opaque": plain paint (hides the words)."""
    if x1 - x0 < 4 or a <= 0:
        return
    if glow > 0:
        c.drawRRect(rr(x0 - 6, y - h / 2 - 6, x1 - x0 + 12, h + 12, h * 0.4), P(col, 0.5 * glow * a, blur=22))
        n = max(2, int((x1 - x0) / 150))
        for i in range(n + 1):
            add_glow(c, x0 + (x1 - x0) * i / n, y, h * 2.3, col, 0.4 * glow * a * (0.8 + 0.2 * math.sin(t * 6 + i)))
    p = P(col, a)
    if mode == "see":
        p.setBlendMode(skia.BlendMode.kMultiply)
    c.drawRRect(rr(x0, y - h / 2, x1 - x0, h, h * 0.28), p)
    if glow > 0.3:
        c.drawRRect(rr(x0 + 4, y - h * 0.2, x1 - x0 - 8, h * 0.4, h * 0.2), P("#FFFFFF", 0.22 * glow * a))


def pen(c, x, y, ang, s, a=1.0, glow=0.0, body=YEL):
    """A chisel-tip highlighter.  (x, y) is the tip, ang 0 points left, a negative angle tilts the body up to the right."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    if glow > 0:
        add_glow(c, 230, 0, 340, body, 0.5 * glow)
    nib = skia.Path()
    nib.moveTo(0, 8)
    nib.lineTo(64, -38)
    nib.lineTo(64, 38)
    nib.lineTo(0, 22)
    nib.close()
    c.drawPath(nib, lin_paint(0, -38, 0, 38, [shade(body, 0.25), body, shade(body, -0.3)]))
    c.drawRRect(rr(62, -42, 44, 84, 8), lin_paint(0, -42, 0, 42, ["#F3F4F6", "#CBD5E1", "#94A3B8"]))
    c.drawRRect(rr(102, -48, 360, 96, 24), lin_paint(0, -48, 0, 48, [shade(body, 0.4), body, shade(body, -0.3)]))
    c.drawRRect(rr(230, -48, 130, 96, 0), P("#FFFFFF", 0.55))
    c.drawRRect(rr(244, -20, 100, 12, 6), P(INKB, 0.55))
    c.drawRRect(rr(244, 2, 70, 12, 6), P(INKB, 0.4))
    c.drawRRect(rr(112, -40, 340, 14, 7), P("#FFFFFF", 0.4))
    c.drawRRect(rr(452, -52, 86, 104, 22), lin_paint(0, -52, 0, 52, [shade(body, 0.2), shade(body, -0.2), shade(body, -0.45)]))
    c.drawRRect(rr(466, -62, 66, 12, 5), P("#CBD5E1"))
    c.restore()


def battery(c, x, y, s, a=1.0):
    if a <= 0:
        return
    c.drawRRect(rr(x - 60 * s, y - 28 * s, 120 * s, 56 * s, 12 * s), P("#0B1220", 0.9 * a))
    c.drawRRect(rr(x - 60 * s, y - 28 * s, 120 * s, 56 * s, 12 * s), P("#CBD5E1", a, stroke=5 * s))
    c.drawRRect(rr(x + 60 * s, y - 12 * s, 12 * s, 24 * s, 4 * s), P("#CBD5E1", a))
    for k in range(3):
        c.drawRRect(rr(x - 50 * s + k * 34 * s, y - 18 * s, 28 * s, 36 * s, 6 * s), P("#34D399", 0.9 * a))


def molecule(c, x, y, r, t, hit=0.0, emit=0.0, ph=0.0):
    """A dye molecule: a core and six petals; it flashes when light hits it and glows yellow when it gives light back."""
    col = mix("#FF7A59", YEL, emit)
    if emit > 0:
        add_glow(c, x, y, r * 3.6, YEL, 0.75 * emit)
    if hit > 0:
        add_glow(c, x, y, r * 3.0, UV, 0.9 * hit)
    for k in range(6):
        an = t * 0.8 + ph + k * math.pi / 3
        px, py = x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78
        c.drawCircle(px, py, r * 0.42, rad_paint(px - r * 0.1, py - r * 0.12, r * 0.6, [shade(col, 0.4), col, shade(col, -0.3)]))
    c.drawCircle(x, y, r * 0.58, rad_paint(x - r * 0.15, y - r * 0.18, r, [shade(col, 0.55), shade(col, 0.1), shade(col, -0.35)]))
    c.drawCircle(x, y, r * 0.58, P("#FFFFFF", 0.4, stroke=2))


def lamp(c, x, y, on=1.0, uv=False):
    """A ceiling lamp: a cord, a shade and a bulb (or a violet tube for the black light)."""
    c.drawLine(x, 120, x, y - 70, P("#0B0F1A", 1, stroke=7))
    sh = skia.Path()
    sh.moveTo(x - 50, y - 70)
    sh.lineTo(x + 50, y - 70)
    sh.lineTo(x + 112, y + 12)
    sh.lineTo(x - 112, y + 12)
    sh.close()
    c.drawPath(sh, lin_paint(x - 112, 0, x + 112, 0, ["#4B5568", "#2C3248", "#151926"]))
    col = "#B79CFF" if uv else "#FFF1C9"
    if on > 0:
        add_glow(c, x, y + 20, 150, col, 0.8 * on)
    c.drawRRect(rr(x - 62, y + 4, 124, 22, 11), P(mix("#2A2F45", col, on)))


def mini_page(c, x, y, w, h, stripe_col=None, bar_col=None, a=1.0, paper=PAPER, t=0.0):
    """A small sheet with five rows of words; a stripe over the third row (stripe_col), or a gray bar (bar_col)."""
    if a <= 0:
        return
    c.save()
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    c.drawRRect(rr(x - w / 2 + 5, y - h / 2 + 10, w, h, 18), P("#000000", 0.35, blur=12))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 18), lin_paint(0, y - h / 2, 0, y + h / 2, ["#FFFFFF", paper]))
    ys = [y - 90, y - 45, y, y + 45, y + 90]
    for i, ry in enumerate(ys):
        for wx, ww in row_bars(40 + i, w - 56 - (50 if i % 2 else 0)):
            c.drawRRect(rr(x - w / 2 + 28 + wx * 0.8, ry - 8, ww * 0.8, 16, 8), P(INKB, 0.9))
    if stripe_col:
        p = P(stripe_col, 0.95)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRRect(rr(x - w / 2 + 14, y - 20, w - 28, 40, 10), p)
    if bar_col:
        c.drawRRect(rr(x - w / 2 + 14, y - 20, w - 28, 40, 10), P(bar_col, 0.92))
    c.restore()


def copier(c, x, y, t, scan=0.0):
    """A small flatbed copier with a sweeping light bar."""
    c.drawRRect(rr(x - 120, y - 30, 240, 110, 18), lin_paint(0, y - 30, 0, y + 80, ["#C9D2E3", "#8F9BB5", "#5B657E"]))
    c.drawRRect(rr(x - 130, y - 70, 260, 52, 16), lin_paint(0, y - 70, 0, y - 18, ["#E5E9F2", "#B6C0D6"]))
    c.drawRRect(rr(x - 90, y + 40, 180, 14, 7), P("#2B3345"))
    if scan > 0:
        sy = y - 24 + 40 * (0.5 - 0.5 * math.cos(scan * math.pi * 2))
        c.drawRRect(rr(x - 100, sy - 5, 200, 10, 5), P("#FFFFFF", 0.95))
        add_glow(c, x, sy, 120, "#FFFFFF", 0.7)


def pen_up(c, x, y, ang, col, s=1.0, glow=0.0, t=0.0):
    """A pen standing upright in a cup (tip up).  (x, y) is the point where it enters the cup, ang tilts it."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    if glow > 0:
        add_glow(c, 0, -190, 260, col, 0.55 * glow)
    nib = skia.Path()
    nib.moveTo(-22, -338)
    nib.lineTo(22, -338)
    nib.lineTo(30, -368)
    nib.lineTo(-30, -352)
    nib.close()
    c.drawPath(nib, P(col))
    c.drawRRect(rr(-34, -340, 68, 40, 8), lin_paint(-34, 0, 34, 0, ["#F3F4F6", "#CBD5E1", "#94A3B8"]))
    c.drawRRect(rr(-34, -300, 68, 300, 14), lin_paint(-34, 0, 34, 0, [shade(col, 0.4), col, shade(col, -0.3)]))
    c.drawRRect(rr(-34, -230, 68, 90, 0), P("#FFFFFF", 0.5))
    c.drawRRect(rr(-20, -208, 40, 10, 5), P(INKB, 0.5))
    c.drawRRect(rr(-20, -190, 28, 10, 5), P(INKB, 0.38))
    c.drawRRect(rr(-24, -292, 8, 240, 4), P("#FFFFFF", 0.4))
    c.restore()


def cup(c, x, y, a=1.0):
    c.drawRRect(rr(x - 150, y - 190, 300, 190, 34), lin_paint(x - 150, 0, x + 150, 0, ["#3B4560", "#27304A", "#161B2E"]))
    c.drawRRect(rr(x - 150, y - 190, 300, 190, 34), P("#FFFFFF", 0.25, stroke=3))
    c.drawRRect(rr(x - 150, y - 150, 300, 22, 0), P("#FFFFFF", 0.1))


# ================================================================================================================ the episode
class Highlighter(EpisodeV2):
    BUILD_NO = 146
    LOOK = 3
    FIRST_SET = "desk"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "HIGHLIGHTER", "ar_sa": "القلم الفسفوري"}
    EMPH = {"en": ["BATTERY", "GLOW", "COVER", "SEETHROUGH", "PALE", "BRIGHT", "DYE", "SOAKS", "CANNOT", "DARK", "STOPS",
                   "BLACK", "HARD", "PHOTOCOPIES", "SHADOW", "FOLLOW", "1963", "COMMON", "CONGRATS", "YOURSELF", "NOTHING"],
            "ar_sa": ["بطارية", "يلمع", "يغطي", "شفاف", "باهت", "صبغة", "تمتص", "تشوفه", "مظلمة", "يوقف", "الأسود", "بقوة",
                      "لتصوير", "ظل", "تابعنا", "أكثر", "مبروك", "بنفسك", "يبرز"]}
    KEYS = {"ar_sa": {
        ("hook", "HIGHLIGHTER"): "الفسفوري", ("hook", "BATTERY"): "بطارية", ("hook", "GLOW"): "يلمع",
        ("break1", "COVER"): "يغطي", ("break1", "WORDS"): "كلامك", ("break1", "WHERE"): "وين", ("break1", "GLOW"): "اللمعان",
        ("fix1", "SEE-THROUGH"): "شفاف", ("fix1", "WORDS"): "كلامك", ("fix1", "SHOW"): "يبان", ("fix1", "YELLOW"): "الأصفر",
        ("break2", "PALE"): "باهت", ("break2", "WHAT"): "كيف", ("break2", "BRIGHT"): "لامع",
        ("fix2", "DYE"): "صبغة", ("fix2", "SOAKS"): "تمتص", ("fix2", "CANNOT"): "تشوفه", ("fix2", "GIVES"): "ترجع",
        ("fix2", "STRIPE"): "فالخط", ("fix2", "OWN"): "نفسه",
        ("break3", "DARK"): "مظلمة", ("break3", "STOPS"): "يوقف", ("break3", "LIGHT"): "الضوء",
        ("fix3", "BLACK"): "الأسود", ("fix3", "CANNOT"): "تشوفه", ("fix3", "GLOWS"): "يلمع", ("fix3", "HARD"): "بقوة",
        ("break4", "WHY"): "ليش", ("break4", "YELLOW"): "صفراء",
        ("fix4", "YELLOW"): "الأصفر", ("fix4", "PHOTOCOPIES"): "لتصوير", ("fix4", "BECAUSE"): "وما", ("fix4", "SHADOW"): "ظل",
        ("fix4", "COPY"): "النسخة",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "BATHROOM"): "ميزان",
        ("reveal", "GLOWS"): "يلمع", ("reveal", "SOAKS"): "يمتص", ("reveal", "CANNOT"): "تشوفه", ("reveal", "GIVES"): "يرجع",
        ("reveal", "YELLOW"): "أصفر",
        ("stat", "1963"): "سنة", ("stat", "YELLOW"): "الأصفر", ("stat", "COMMON"): "أكثر",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "HIGHLIGHT"): "لونت", ("tag", "PAGE"): "الصفحة", ("tag", "NOTHING"): "يبرز", ("tag", "OUT"): "شي"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a bathroom scale"),
                   "stat": [("1963", "FIRST HIGHLIGHTER"), ("YELLOW", "MOST COMMON COLOR"), ("STILL", "TRUE TODAY")],
                   "L": {"name": "HIGHLIGHTER", "nobat": "NO BATTERY", "stillglow": "BUT IT STILL GLOWS",
                         "plain": "PLAIN YELLOW INK COVERS WORDS", "whereglow": "WHERE DOES THE GLOW COME FROM?",
                         "seethru": "SEE-THROUGH INK", "wshow": "YOUR WORDS SHOW THROUGH", "pale": "PALE", "bright": "BRIGHT",
                         "whatmakes": "WHAT MAKES IT SO BRIGHT?", "dye": "A DYE IN THE INK", "soaks": "SOAKS UP UNSEEN LIGHT",
                         "gives": "GIVES IT BACK AS YELLOW", "own": "YELLOW LIGHT OF ITS OWN", "uvl": "LIGHT YOU CANNOT SEE",
                         "darkroom": "A DARK ROOM", "noglow": "NO LIGHT, NO GLOW", "blackl": "UNDER A BLACK LIGHT",
                         "hard": "THE INK GLOWS HARD", "whyyel": "WHY YELLOW?", "best": "BEST COLOR FOR PHOTOCOPIES",
                         "noshadow": "NO SHADOW ON THE COPY", "c_yel": "YELLOW", "c_blue": "BLUE", "shadowl": "A GRAY SHADOW",
                         "clean": "A CLEAN COPY", "unseen": "LIGHT YOU CANNOT SEE", "backyel": "BACK AS YELLOW",
                         "crown": "MOST COMMON", "whole": "HIGHLIGHT THE WHOLE PAGE", "nothing": "NOTHING STANDS OUT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: ميزان الوزن"),
                      "stat": [("1963", "أول قلم فسفوري"), ("أصفر", "أكثر لون"), ("لسا", "لين اليوم")],
                      "L": {"name": "القلم الفسفوري", "nobat": "بدون بطارية", "stillglow": "ومع كذا يلمع",
                            "plain": "الحبر الأصفر العادي يغطي الكلام", "whereglow": "من وين يجي اللمعان؟",
                            "seethru": "حبر شفاف", "wshow": "كلامك يبان من تحت", "pale": "باهت", "bright": "لامع",
                            "whatmakes": "كيف يصير لامع كذا؟", "dye": "صبغة داخل الحبر", "soaks": "تمتص ضوء ما تشوفه",
                            "gives": "وترجعه لك أصفر", "own": "ضوء أصفر من نفسه", "uvl": "ضوء ما تشوفه",
                            "darkroom": "غرفة مظلمة", "noglow": "بدون ضوء، بدون لمعان", "blackl": "تحت الضوء الأسود",
                            "hard": "الحبر يلمع بقوة", "whyyel": "ليش أصفر؟", "best": "أحسن لون لتصوير الورق",
                            "noshadow": "بدون ظل في النسخة", "c_yel": "أصفر", "c_blue": "أزرق", "shadowl": "ظل رمادي",
                            "clean": "نسخة نظيفة", "unseen": "ضوء ما تشوفه", "backyel": "ويرجعه أصفر",
                            "crown": "الأكثر", "whole": "لوّن الصفحة كلها", "nothing": "ما يبرز شي"}}}
    # camera for the desk = (focus x, focus y, zoom): the focus point is drawn at screen (540, 750)
    DCAMS = {"hook": ((540, 800, 1.0), (540, 800, 1.04)), "break1": ((540, 870, 1.12), (540, 870, 1.2)),
             "fix1": ((540, 880, 1.2), (540, 880, 1.28)), "break2": ((540, 850, 1.08), (540, 850, 1.14)),
             "tag": ((540, 800, 1.0), (540, 800, 1.03))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "hl0": ("hook", "HIGHLIGHTER", 0.12), "battery": ("hook", "BATTERY", 0.4), "glow0": ("hook", "GLOW", 0.9),
            "cover": ("break1", "COVER", 0.5), "words1": ("break1", "WORDS", 0.65), "where": ("break1", "WHERE", 0.8),
            "glow1": ("break1", "GLOW", 0.92),
            "seethru": ("fix1", "SEE-THROUGH", 0.2), "words2": ("fix1", "WORDS", 0.5), "wshow": ("fix1", "SHOW", 0.78),
            "yel1": ("fix1", "YELLOW", 0.95),
            "pale": ("break2", "PALE", 0.45), "what": ("break2", "WHAT", 0.65), "bright": ("break2", "BRIGHT", 0.92),
            "dye": ("fix2", "DYE", 0.1), "soaks": ("fix2", "SOAKS", 0.27), "cannot": ("fix2", "CANNOT", 0.45),
            "gives": ("fix2", "GIVES", 0.6), "stripe": ("fix2", "STRIPE", 0.78), "own": ("fix2", "OWN", 0.95),
            "dark": ("break3", "DARK", 0.55), "gstops": ("break3", "STOPS", 0.7), "light3": ("break3", "LIGHT", 0.92),
            "black": ("fix3", "BLACK", 0.2), "cannot3": ("fix3", "CANNOT", 0.55), "glows": ("fix3", "GLOWS", 0.82),
            "hard": ("fix3", "HARD", 0.95),
            "why4": ("break4", "WHY", 0.15), "yel4": ("break4", "YELLOW", 0.6),
            "yelf": ("fix4", "YELLOW", 0.05), "photo": ("fix4", "PHOTOCOPIES", 0.3), "because": ("fix4", "BECAUSE", 0.6),
            "shadow": ("fix4", "SHADOW", 0.85), "copy": ("fix4", "COPY", 0.97),
            "follow": ("cta", "FOLLOW", 0.1), "scale": ("cta", "BATHROOM", 0.8),
            "rglows": ("reveal", "GLOWS", 0.1), "rsoaks": ("reveal", "SOAKS", 0.4), "rcannot": ("reveal", "CANNOT", 0.62),
            "rgives": ("reveal", "GIVES", 0.8), "ryel": ("reveal", "YELLOW", 0.95),
            "s1": ("stat", "1963", 0.15), "s2": ("stat", "YELLOW", 0.6), "s3": ("stat", "COMMON", 0.82),
            "cong2": ("closer", "CONGRATS", 0.16),
            "t_hl": ("tag", "HIGHLIGHT", 0.2), "t_page": ("tag", "PAGE", 0.4), "t_nothing": ("tag", "NOTHING", 0.7),
            "t_out": ("tag", "OUT", 0.95)})
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["b1"] = max(T["glow1"], s("break1") + 0.9)
        T["f1"] = min(max(T["yel1"], T["wshow"] + 0.8), s("break2") - 0.4)
        T["b2"] = max(T["bright"], s("break2") + 0.9)
        T["f2"] = min(max(T["own"], T["stripe"] + 0.8), s("break3") - 0.4)
        T["b3"] = max(T["light3"], s("break3") + 0.9)
        T["f3"] = min(max(T["hard"], T["glows"] + 0.6), s("break4") - 0.4)
        T["b4"] = max(T["yel4"] + 0.5, s("break4") + 0.9)
        T["f4"] = min(max(T["copy"], T["shadow"] + 0.6), s("cta") - 0.2)
        self.cut(s("fix2") - 0.12, "macro", 1)
        self.cut(s("break3") - 0.12, "dark", -1)
        self.cut(s("break4") - 0.12, "pens", 1)
        self.cut(s("fix4") - 0.12, "copier", -1)
        self.cut(s("cta") - 0.12, "show", 1)
        self.cut(s("stat") - 0.12, "pens", -1)
        self.cut(s("closer") - 0.12, "show", 1)
        self.cut(s("tag") - 0.2, "desk", -1)
        self.spans = [(T["b1"], T["f1"]), (T["b2"], T["f2"]), (T["b3"], T["f3"]), (T["b4"], T["f4"])]
        self.shakes = [(T["glow0"] - 0.1, 0.3, 5), (T["b1"], 0.3, 5), (T["f1"], 0.3, 4), (T["b2"], 0.3, 5), (T["f2"], 0.3, 5),
                       (T["dark"], 0.3, 5), (T["b3"], 0.3, 5), (T["glows"], 0.35, 6), (T["b4"], 0.3, 5), (T["f4"], 0.3, 5),
                       (T["rgives"], 0.3, 4), (T["cong2"] + 0.05, 0.35, 6), (T["t_nothing"], 0.3, 5)]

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
        c0, c1 = self.DCAMS[ph]
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        fx, fy, z = (lerp(u, v, k) for u, v in zip(c0, c1))
        return (fx, fy + 210.0 / z, z)

    def wxy(self, ph, tw, x, y):
        return self.to_screen(self.cam_for(ph, tw), x, y)

    # ------------------------------------------------------------------ set: desk (hook, break1, fix1, break2, tag)
    def draw_desk(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in self.DCAMS:
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 840, 560, "#FFE9A8", 0.12)
        self.view(c, self.cam_for(ph, t))
        page(c, *PAGE_R, ROW_Y, seed=3)
        y2, y3 = ROW_Y[2], ROW_Y[3]
        if ph == "hook":
            sp = e_io(prog(t, 0.35, T["glow0"] - 0.15))
            x1 = 150 + 780 * sp
            g = e_out(prog(t, T["glow0"] - 0.2, T["glow0"] + 0.4))
            stripe(c, 150, x1, y2, 62, "see", 1.0, glow=0.15 + 0.85 * g, t=t)
            pen(c, x1 + 6, y2 + 2, -32, 0.95, glow=g)
            nb = e_back(prog(t, T["battery"] - 0.4, T["battery"] + 0.1))
            if nb > 0:
                c.save()
                c.translate(860, 470)
                c.scale(nb, nb)
                battery(c, 0, 0, 0.9)
                c.restore()
                no_sign(c, 860, 470, 46, a=prog(t, T["battery"] + 0.05, T["battery"] + 0.35), t=t)
        elif ph == "break1":
            pen_out = prog(t, s("break1"), s("break1") + 0.4)
            stripe(c, 150, 930, y2, 62, "see", 1.0, glow=0.4, t=t)
            if pen_out < 1:
                pen(c, 936 + 600 * e_in(pen_out), y2 + 2 - 120 * pen_out, -32, 0.95, glow=1 - pen_out)
            wipe = e_io(prog(t, s("break1") + 0.3, T["cover"] + 0.6))
            stripe(c, 150, 150 + 780 * wipe, y3, 62, "opaque", 1.0)
            q = prog(t, T["where"] - 0.3, T["where"] + 0.2)
            text(c, "?", 540, y3 - 62 - 10 * math.sin(t * 4), 150, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=12)
        elif ph == "fix1":
            k = e_io(prog(t, T["seethru"] - 0.1, T["seethru"] + 0.7))
            stripe(c, 150, 930, y2, 62, "see", 1.0, glow=0.4, t=t)
            stripe(c, 150, 930, y3, 62, "opaque", 1.0 - k)
            stripe(c, 150, 930, y3, 62, "see", k)
            pulse = prog(t, T["wshow"] - 0.3, T["wshow"] + 0.3) * (0.6 + 0.4 * math.sin(t * 9))
            if pulse > 0:
                for wx, ww in row_bars(3 + 3, PAGE_R[2] - 100 - (0 if 3 % 3 != 2 else 200)):
                    c.drawRRect(rr(PAGE_R[0] + 50 + wx - 4, y3 - 17, ww + 8, 34, 17), P("#FFFFFF", 0.95 * pulse, stroke=3.5))
        elif ph == "break2":
            pale = e_io(prog(t, T["pale"] - 0.3, T["pale"] + 0.4))
            hot = e_io(prog(t, T["what"] - 0.2, T["what"] + 0.5))
            stripe(c, 150, 930, y3, 62, "see", lerp(1.0, 0.62, pale), col=mix(YEL, "#F7F2B8", pale))
            stripe(c, 150, 930, y2, 62, "see", 1.0, glow=0.5 + 0.5 * hot, t=t)
            q = prog(t, T["what"], T["what"] + 0.4)
            text(c, "?", 540, (y2 + y3) / 2 + 52, 130, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=11)
        else:                                                                              # tag: the whole page is highlighted
            fill = prog(t, T["t_hl"] - 0.1, T["t_page"] + 0.4)
            g = 0.95 * (1 - e_io(prog(t, T["t_hl"] + 0.1, T["t_nothing"] + 0.1)))
            for i in range(7):
                t0 = lerp(T["t_hl"], T["t_page"] + 0.1, i / 7)
                sp = e_io(prog(t, t0, t0 + 0.4))
                stripe(c, 150, 150 + 780 * sp, ROW_Y[i], 62, "see", 1.0, glow=(g if i == 2 else 0.0), t=t)
            self.ui["fill"] = fill
        c.restore()
        foot(c, "#161E52")

    def ui_desk(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "hook":
            self.chip(540, 330, "nobat", T["battery"] - 0.3, T["glow0"] - 0.3, accent=WARN, size=54)
            self.chip(540, 330, "stillglow", T["glow0"] - 0.3, s("break1") - 0.1, accent=HILITE, size=54)
        elif ph == "break1":
            self.chip(540, 330, "plain", T["cover"] - 0.4, T["where"] - 0.3, accent="#94A3B8", size=44)
            self.chip(540, 330, "whereglow", T["where"] - 0.3, s("fix1") - 0.1, accent=HILITE, size=44)
            self.badge("alert", T["b1"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["b1"], 1.0)
        elif ph == "fix1":
            self.chip(540, 330, "seethru", T["seethru"] - 0.3, T["wshow"] - 0.4, accent=GOOD, size=54)
            self.chip(540, 330, "wshow", T["wshow"] - 0.4, s("break2") - 0.1, accent=GOOD, size=50)
            self.badge("check", T["f1"], s("break2") - 0.15, x=950, y=520)
        elif ph == "break2":
            self.chip(540, 330, "whatmakes", T["what"] - 0.3, s("fix2") - 0.1, accent=HILITE, size=48)
            x, y = self.wxy(ph, tw, 790, ROW_Y[3] + 64)
            self.chip(x, y, "pale", T["pale"] - 0.1, s("fix2") - 0.1, accent="#F7F2B8", size=32)
            x, y = self.wxy(ph, tw, 790, ROW_Y[2] - 64)
            self.chip(x, y, "bright", T["what"] - 0.1, s("fix2") - 0.1, accent=YEL, size=32)
            self.badge("alert", T["b2"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["b2"], 1.0)
        else:
            self.chip(540, 330, "whole", T["t_hl"] - 0.3, T["t_nothing"] - 0.3, accent=YEL, size=50)
            self.chip(540, 330, "nothing", T["t_nothing"] - 0.3, self.duration + 1, accent=HILITE, size=54)

    # ------------------------------------------------------------------ set: macro (fix2)
    def draw_macro(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
        for gy in range(420, 1250, 70):
            c.drawLine(0, gy, W, gy, P("#FFFFFF", 0.03, stroke=2))
        band_a = e_io(prog(t, T["dye"] - 0.3, T["dye"] + 0.3))
        lit = e_io(prog(t, T["stripe"] - 0.2, T["stripe"] + 0.6))
        c.drawRRect(rr(60, 780, 960, 220, 44), lin_paint(0, 780, 0, 1000, [(YEL, 0.10 + 0.5 * lit), (YEL, 0.2 + 0.5 * lit)], None, band_a))
        c.drawRRect(rr(60, 780, 960, 220, 44), P("#FFFFFF", 0.3 * band_a, stroke=3))
        if lit > 0:
            for gx in range(120, 1000, 150):
                add_glow(c, gx, 890, 150, YEL, 0.35 * lit * (0.8 + 0.2 * math.sin(t * 6 + gx)))
        src = (170, 560)
        on = prog(t, T["soaks"] - 0.4, T["soaks"] + 0.2)
        if on > 0:
            add_glow(c, src[0], src[1], 130, UV, 0.7 * on)
            c.drawCircle(src[0], src[1], 38, rad_paint(src[0] - 10, src[1] - 10, 60, ["#F5F0FF", UV, VIO]))
        xs = (190, 350, 510, 670, 830)
        for i, mx in enumerate(xs):
            k = e_back(prog(t, T["dye"] + i * 0.1, T["dye"] + i * 0.1 + 0.35))
            if k <= 0:
                continue
            h_t = T["soaks"] + 0.25 + i * 0.22
            hit = max(0.0, 1 - abs(t - h_t) / 0.22)
            emit = e_io(prog(t, T["gives"] + i * 0.12, T["gives"] + i * 0.12 + 0.5))
            if on > 0 and emit < 1:
                dashed(c, src[0], src[1], mx, 860, UV, w=5, dash=16, gap=14, phase=-t * 140, a=0.7 * on * (1 - emit))
            c.save()
            c.translate(mx, 890)
            c.scale(k, k)
            c.translate(-mx, -890)
            molecule(c, mx, 890, 46, t, hit=hit, emit=emit, ph=i)
            c.restore()
            if emit > 0:
                flow2(c, [(mx, 940), (540 + (mx - 540) * 0.25, 1105)], t + i * 0.13, YEL, k=emit, n=3, speed=0.6, r=6, a=0.95)
        em_all = e_io(prog(t, T["gives"], T["gives"] + 0.7))
        big_eye(c, 540, 1130, 0.46, 0.25 + 0.2 * em_all, a=1.0)
        if em_all > 0:
            add_glow(c, 540, 1130, 200, YEL, 0.45 * em_all)
        cn = prog(t, T["cannot"] - 0.2, T["cannot"] + 0.4)
        if cn > 0:                                                                          # you cannot see the violet light
            big_eye(c, 360, 640, 0.3, 0.2, a=cn, slash=cn)
        foot(c, "#0B1030")

    def ui_macro(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.chip(540, 330, "dye", T["dye"] - 0.2, T["soaks"] - 0.3, accent="#FF7A59", size=52)
        self.chip(540, 330, "soaks", T["soaks"] - 0.3, T["gives"] - 0.3, accent=UV, size=48)
        self.chip(540, 330, "gives", T["gives"] - 0.3, T["stripe"] - 0.2, accent=YEL, size=48)
        self.chip(540, 330, "own", T["stripe"] - 0.2, s("break3") - 0.1, accent=GOOD, size=48)
        self.chip(540, 520, "uvl", T["cannot"] - 0.1, T["gives"] + 0.6, accent=UV, size=30)
        self.badge("check", T["f2"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: dark (break3, fix3)
    def draw_dark(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 520), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#04050D", "#0A0D24"])
        px, py, pw, ph_ = 130, 790, 820, 390
        rows = [py + 70, py + 160, py + 250, py + 335]
        if ph == "break3":
            lamp_on = 1 - e_io(prog(t, T["dark"] - 0.1, T["dark"] + 0.35))
            gl = 1 - e_io(prog(t, T["gstops"] - 0.1, T["gstops"] + 0.5))
            bl = 0.0
        else:
            lamp_on = 0.0
            gl_on = e_out(prog(t, T["glows"] - 0.4, T["glows"] + 0.5))
            bl = e_out(prog(t, T["black"] - 0.2, T["black"] + 0.4))
            gl = gl_on
        if lamp_on > 0.01:
            light_cone(c, 540, 470, 90, 640, 56, "#FFF1C9", a=0.42 * lamp_on)
        if bl > 0:
            light_cone(c, 540, 470, 90, 700, 62, VIO, a=0.55 * bl)
            add_glow(c, 540, 900, 560, VIO, 0.22 * bl)
        page(c, px, py, pw, ph_, rows, seed=11)
        shade_a = 0.82 * (1 - lamp_on) * (1 - 0.55 * bl)
        c.drawRect(R(px - 20, py - 20, pw + 40, ph_ + 40), P("#02030A", shade_a))
        ys = rows[1]
        col = mix("#6E6200", YEL, clamp(gl))
        stripe(c, 190, 890, ys, 70, "see", 1.0, glow=gl * (1.0 if ph == "fix3" else 0.9), t=t, col=col)
        if ph == "fix3" and gl > 0.2:
            c.drawRRect(rr(190, ys - 10, 700, 20, 10), P("#FFFFFF", 0.35 * gl))
            add_glow(c, 540, ys, 520, YEL, 0.3 * gl)
        if lamp_on > 0 or bl <= 0:
            lamp(c, 540, 430, on=lamp_on)
        else:
            lamp(c, 540, 430, on=0.0)
        if bl > 0:
            lamp(c, 540, 430, on=bl, uv=True)
            un = prog(t, T["cannot3"] - 0.2, T["cannot3"] + 0.3)
            if un > 0:
                for bx in (330, 540, 750):
                    dashed(c, 540, 480, bx, ys - 40, UV, w=4, dash=12, gap=14, phase=-t * 120, a=0.7 * un * bl)
        foot(c, "#05070F")

    def ui_dark(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "break3":
            self.chip(540, 330, "darkroom", T["dark"] - 0.4, T["gstops"] - 0.3, accent="#94A3B8", size=54)
            self.chip(540, 330, "noglow", T["gstops"] - 0.3, s("fix3") - 0.1, accent=WARN, size=52)
            self.badge("alert", T["b3"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["b3"], 1.0)
        else:
            self.chip(540, 330, "blackl", T["black"] - 0.3, T["glows"] - 0.4, accent=VIO, size=54)
            self.chip(540, 330, "hard", T["glows"] - 0.4, s("break4") - 0.1, accent=YEL, size=54)
            self.chip(540, 600, "uvl", T["cannot3"] - 0.1, T["glows"] - 0.2, accent=UV, size=28)
            self.badge("check", T["f3"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: pens (break4, stat)
    def draw_pens(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 900, 520, "#7C8CFF", 0.2)
        vrect(c, 0, 1170, W, 90, ["#1B2036", "#0B0F24"])
        c.drawRect(R(0, 1170, W, 4), P("#FFFFFF", 0.12))
        contact_shadow(c, 540, 1176, 380, 0.5)
        base_t = s(ph) if ph in ("break4", "stat") else 0.0
        order = ((PENC[0], -26, 0.0), (PENC[1], -13, 0.0), (PENC[3], 13, 0.0), (PENC[2], 27, 0.0))
        for i, (col, ang, _) in enumerate(order):
            k = e_back(prog(t, base_t + 0.05 + i * 0.07, base_t + 0.45 + i * 0.07))
            if k > 0:
                pen_up(c, 540 + ang * 3.0, 1010, ang + 2 * math.sin(t * 1.3 + i), col, s=k)
        yk = e_back(prog(t, base_t + 0.2, base_t + 0.7))
        crown = e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.4)) if ph == "stat" else 0.0
        pen_up(c, 540, 1010, 0, YEL, s=yk, glow=(0.5 + 0.5 * math.sin(t * 5)) * 0.6 + crown * 0.5)
        cup(c, 540, 1170)
        if ph == "break4":
            q = prog(t, T["why4"] - 0.1, T["why4"] + 0.4)
            text(c, "?", 540, 600 - 10 * math.sin(t * 4), 170, HILITE, "Poppins-Black", a=q, stroke_color="#0B0B0B", stroke_w=13)
        else:
            if crown > 0:
                c.save()
                c.translate(540, 600)
                c.scale(crown, crown)
                cr = skia.Path()
                cr.moveTo(-70, 40)
                cr.lineTo(-86, -34)
                cr.lineTo(-38, 8)
                cr.lineTo(0, -52)
                cr.lineTo(38, 8)
                cr.lineTo(86, -34)
                cr.lineTo(70, 40)
                cr.close()
                add_glow(c, 0, 0, 150, HILITE, 0.6)
                c.drawPath(cr, lin_paint(0, -52, 0, 40, ["#FFE38A", "#FFC107", "#C98A00"]))
                c.drawPath(cr, P("#FFFFFF", 0.9, stroke=5))
                c.restore()
        foot(c, "#0B0F24")

    def ui_pens(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 330, "whyyel", T["why4"] - 0.3, s("fix4") - 0.1, accent=HILITE, size=60)
            self.badge("alert", T["b4"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["b4"], 1.0)
        else:
            self.chip(540, 700, "crown", T["s2"], s("closer") - 0.15, accent=HILITE, size=34)

    # ------------------------------------------------------------------ set: copier (fix4)
    def draw_copier(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.25, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#141C48", "#0B1030"], [0.0, 0.5, 1.0])
        ya, yb = 720, 1030
        ka = e_back(prog(t, T["yelf"] - 0.2, T["yelf"] + 0.3))
        scan_a = prog(t, T["photo"] - 0.1, T["photo"] + 1.0)
        cpa = e_back(prog(t, T["photo"] + 0.7, T["photo"] + 1.2))
        kb = e_back(prog(t, T["because"] - 0.2, T["because"] + 0.3))
        scan_b = prog(t, T["because"] + 0.2, T["because"] + 1.2)
        cpb = e_back(prog(t, T["shadow"] - 0.3, T["shadow"] + 0.2))
        for (y, k, sc, cp, scol, bcol) in ((ya, ka, scan_a, cpa, YEL, None), (yb, kb, scan_b, cpb, "#3B82F6", "#6B7280")):
            if k <= 0:
                continue
            c.save()
            c.translate(540, y)
            c.scale(k, k)
            c.translate(-540, -y)
            mini_page(c, 190, y, 230, 270, stripe_col=scol, t=t)
            copier(c, 540, y, t, scan=(sc if 0 < sc < 1 else 0.0))
            for ax in (350, 700):
                chev = skia.Path()
                chev.moveTo(ax, y - 18)
                chev.lineTo(ax + 26, y)
                chev.lineTo(ax, y + 18)
                c.drawPath(chev, P("#CBD5E1", 0.9, stroke=8))
            if cp > 0:
                c.save()
                c.translate(890, y)
                c.scale(cp, cp)
                c.translate(-890, -y)
                mini_page(c, 890, y, 230, 270, stripe_col=None, bar_col=bcol, paper="#FFFFFF", t=t)
                c.restore()
            c.restore()
        ok = e_back(prog(t, T["shadow"] + 0.35, T["shadow"] + 0.8))
        if ok > 0:
            for (kx, ky, good) in ((1000, ya - 120, True), (1000, yb - 120, False)):
                c.save()
                c.translate(kx - 40, ky)
                c.scale(ok, ok)
                col = GOOD if good else WARN
                c.drawCircle(0, 0, 36, P(col))
                c.drawCircle(0, 0, 36, P("#FFFFFF", 0.95, stroke=5))
                pth = skia.Path()
                if good:
                    pth.moveTo(-14, 2)
                    pth.lineTo(-3, 13)
                    pth.lineTo(16, -11)
                else:
                    pth.moveTo(-12, -12)
                    pth.lineTo(12, 12)
                    pth.moveTo(12, -12)
                    pth.lineTo(-12, 12)
                c.drawPath(pth, P("#FFFFFF", 1, stroke=8))
                c.restore()
        foot(c, "#0B1030")

    def ui_copier(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.chip(540, 330, "best", T["yelf"] - 0.2, T["because"] - 0.3, accent=YEL, size=44)
        self.chip(540, 330, "noshadow", T["because"] - 0.3, s("cta") - 0.15, accent=GOOD, size=48)
        self.chip(190, 540, "c_yel", T["yelf"] - 0.1, s("cta") - 0.15, accent=YEL, size=32)
        self.chip(190, 850, "c_blue", T["because"] - 0.1, s("cta") - 0.15, accent="#3B82F6", size=32)
        self.chip(890, 570, "clean", T["photo"] + 0.9, s("cta") - 0.15, accent=GOOD, size=30)
        self.chip(890, 880, "shadowl", T["shadow"] - 0.1, s("cta") - 0.15, accent=WARN, size=30)
        self.badge("check", T["f4"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: show (cta, reveal, closer)
    def draw_show(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 420), 0.3, 0.35
        vrect(c, 0, 0, W, 1260, ["#0B1030", "#1B2358", "#2B2466"])
        add_glow(c, 540, 800, 600, "#7C8CFF", 0.22)
        vrect(c, 0, 1150, W, 110, ["#1B2036", "#0B0F24"])
        c.drawRect(R(0, 1150, W, 4), P("#FFFFFF", 0.12))
        page(c, 110, 880, 780, 250, [920, 970, 1020, 1070], seed=21, bar_h=22)
        gl = 0.8 + 0.2 * math.sin(t * 3)
        bob = 5 * math.sin(t * 1.6)
        stripe(c, 150, 340, 970, 60, "see", 1.0, glow=(gl if ph != "reveal" else 1.0), t=t)
        pen(c, 346, 970 + bob, -32, 1.3, glow=0.7)
        if ph == "reveal":
            on = prog(t, T["rsoaks"] - 0.3, T["rsoaks"] + 0.2)
            out = e_io(prog(t, T["rgives"] - 0.2, T["rgives"] + 0.4))
            src = (140, 620)
            if on > 0:
                add_glow(c, src[0], src[1], 120, UV, 0.7 * on)
                c.drawCircle(src[0], src[1], 34, rad_paint(src[0] - 9, src[1] - 9, 54, ["#F5F0FF", UV, VIO]))
                for dx in (170, 250, 330):
                    dashed(c, src[0], src[1], dx, 950, UV, w=5, dash=16, gap=14, phase=-t * 140, a=0.75 * on)
            cn = prog(t, T["rcannot"] - 0.2, T["rcannot"] + 0.4)
            if cn > 0:
                big_eye(c, 330, 690, 0.28, 0.2, a=cn, slash=cn)
            if out > 0:
                for i, tx in enumerate((520, 680, 840)):
                    flow2(c, [(280, 950), (tx, 760 - 60 * i)], t + i * 0.2, YEL, k=out, n=4, speed=0.7, r=7, a=0.95)
                add_glow(c, 250, 960, 280, YEL, 0.35 * out)
        foot(c, "#0B0F24")

    def ui_show(self, c, t, tw):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 330, "unseen", T["rsoaks"] - 0.3, T["rgives"] - 0.3, accent=UV, size=50)
            self.chip(540, 330, "backyel", T["rgives"] - 0.3, s("stat") - 0.1, accent=YEL, size=54)
        elif ph == "closer":
            self.chip(540, 330, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.6, 90.0), -22), (0.4, sfx.whoosh(0.7, True, 61), -12), (T["battery"], sfx.click(62), -6),
              (T["glow0"], sfx.charge_up(0.8), -12), (T["glow0"] + 0.1, sfx.sparkle(0.8, 9, 63), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 64), -6), (T["cover"], sfx.thunk(65), -10),
               (T["b1"], sfx.womp(), -10), (T["b1"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["seethru"], sfx.sparkle(0.7, 8, 66), -10), (T["f1"], sfx.ding(), -8), (T["f1"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 67), -6), (T["pale"], sfx.tick(), -8),
               (T["b2"], sfx.womp(), -10), (T["b2"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 68), -6), (T["dye"], sfx.pop(69), -6),
               (T["soaks"], sfx.charge_up(0.7), -12), (T["gives"], sfx.sparkle(0.9, 10, 70), -10),
               (T["stripe"], sfx.sparkle(0.9, 10, 71), -10), (T["f2"], sfx.ding(), -8), (T["f2"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 72), -6), (T["dark"], sfx.click(73), -4),
               (T["dark"] + 0.05, sfx.power_down(1.0, 74), -10), (T["b3"], sfx.womp(), -10),
               (T["b3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(T["black"], sfx.click(75), -4), (T["black"] + 0.05, sfx.charge_up(0.9), -10),
               (T["glows"], sfx.sparkle(1.0, 12, 76), -8), (T["f3"], sfx.ding(), -8), (T["f3"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 77), -6), (T["why4"], sfx.pop(78), -6),
               (T["b4"], sfx.womp(), -10), (T["b4"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 79), -6), (T["yelf"], sfx.pop(80), -6),
               (T["photo"], sfx.whirr(1.0, 200.0, 420.0), -14), (T["because"], sfx.pop(81), -6),
               (T["shadow"], sfx.thud(0.3, 82), -10), (T["f4"], sfx.ding(), -8), (T["f4"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["rsoaks"], sfx.charge_up(0.7), -12),
               (T["rgives"], sfx.sparkle(0.9, 10, 95), -10), (T["ryel"], sfx.ding(), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, True, 96), -6), (T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3),
               (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4),
               (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["t_hl"], sfx.whirr(0.8, 220.0, 380.0), -14),
               (T["t_nothing"], sfx.womp(), -8)]
        return ev


NAME = "highlighter"
EPISODE = Highlighter
