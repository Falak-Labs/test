"""Episode 165 - the Faraday cage (a microwave door is full of holes and still keeps the waves in; the oven is a closed metal box: the
waves push on its charges and the charges push back, which is a Faraday cage; a solid door would be blind, so the door gets holes that
are far smaller than the waves, so the waves cannot pass while light, smaller still, can; a car in a storm is a cage, the lightning runs
around the metal body and through the tires; a cage works both ways, a metal elevator takes a phone's signal; a hospital builds its MRI
scan room as a cage on purpose; the waves are about 120 times longer than the holes and light about 2,000 times smaller - the
researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  A made-up oven, car and room, no brands.

Sets: oven (hook: a microwave with a holed door and waves inside; break1: the waves heat the food and a "?" asks how holes can hold them;
cta; closer), cage (fix1: a closed metal box, the wave pushes on its charges and they push back; break2: a solid door hides the food),
mesh (fix2 and reveal: a wall with small holes, a long wave bounces off it and a fine ray passes through), car (break3: lightning on a
car with a person inside; fix3: the current runs round the metal body and down through the tires), elevator (break4: a phone loses its
bars inside a metal elevator; fix4: an MRI room built as a cage that keeps radio noise out), stat (120 times and 2,000 times), tag (a
phone held up to the ceiling still has no bars).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark
from spamfilter import tdraw, twidth

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
WAVEC, CHP, CHN, METAL = "#FB923C", "#F87171", "#60A5FA", "#94A3B8"


def wave_line(c, x0, y0, x1, amp, wl, col, a=1.0, ph=0.0, stroke=7, taper=None):
    """A sine wave from x0 to x1 (centre line y0); ph moves it (positive: towards the right)."""
    if a <= 0.01 or amp <= 0:
        return
    n = max(4, int(abs(x1 - x0) / 4))
    pth = skia.Path()
    for i in range(n + 1):
        u = i / float(n)
        x = lerp(x0, x1, u)
        k = 1.0 if taper is None else taper(u)
        y = y0 + amp * k * math.sin((x - x0) / wl * 2 * math.pi - ph)
        pth.moveTo(x, y) if i == 0 else pth.lineTo(x, y)
    c.drawPath(pth, P(col, a, stroke=stroke))


def partial(c, pts, u, col, w, a=1.0, glow=0.0):
    """Draw the first fraction u of a polyline."""
    if u <= 0.001 or a <= 0.01:
        return
    segs = [math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(pts, pts[1:])]
    tot, run = sum(segs), 0.0
    target = tot * clamp(u)
    pth = skia.Path()
    pth.moveTo(*pts[0])
    last = pts[0]
    for (x0, y0), (x1, y1), sl in zip(pts, pts[1:], segs):
        if run + sl <= target:
            pth.lineTo(x1, y1)
            last = (x1, y1)
            run += sl
        else:
            f = (target - run) / max(sl, 1e-6)
            last = (lerp(x0, x1, f), lerp(y0, y1, f))
            pth.lineTo(*last)
            break
    if glow > 0:
        c.drawPath(pth, P(col, 0.35 * a * glow, stroke=w * 2.6, blur=8))
    c.drawPath(pth, P(col, a, stroke=w))
    return last


def bolt(c, x0, y0, x1, y1, a=1.0, seed=1, n=7):
    """A zig-zag lightning bolt from (x0, y0) to (x1, y1)."""
    rng = random.Random(seed)
    pts = [(x0, y0)]
    for i in range(1, n):
        u = i / float(n)
        pts.append((lerp(x0, x1, u) + rng.uniform(-38, 38), lerp(y0, y1, u)))
    pts.append((x1, y1))
    pth = skia.Path()
    pth.moveTo(*pts[0])
    for p_ in pts[1:]:
        pth.lineTo(*p_)
    c.drawPath(pth, P("#FDE047", 0.5 * a, stroke=34, blur=14))
    c.drawPath(pth, P("#FDE047", a, stroke=14))
    c.drawPath(pth, P("#FFFFFF", a, stroke=6))
    add_glow(c, x1, y1, 120, "#FDE047", 0.6 * a)


# ---------------------------------------------------------------------------------------------- icons
def eye(c, x, y, s=1.0, a=1.0, slash=0.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-74, -42, 148, 84), P("#F8FAFC", a))
    c.drawCircle(0, 0, 28, P("#38BDF8", a))
    c.drawCircle(0, 0, 13, P("#0B1030", a))
    c.drawCircle(-8, -9, 6, P("#FFFFFF", 0.85 * a))
    c.drawOval(R(-74, -42, 148, 84), P("#CBD5E1", a, stroke=5))
    if slash > 0.01:
        c.drawLine(-70 * slash, 60 * slash, 70 * slash, -60 * slash, P("#0B0B0B", a, stroke=17))
        c.drawLine(-70 * slash, 60 * slash, 70 * slash, -60 * slash, P(WARN, a, stroke=10))
    c.restore()


def bars_icon(c, x, y, n, s=1.0, a=1.0, col="#E2E8F0"):
    """Signal bars (4 of them, n lit); (x, y) = bottom left."""
    for i in range(4):
        h = (14 + i * 14) * s
        c.drawRRect(rr(x + i * 20 * s, y - h, 14 * s, h, 3 * s), P(col if i < n else "#334155", a))


def phone(c, x, y, s=1.0, a=1.0, bars=4, rot=0.0, x_mark=0.0):
    """A phone centred at (x, y); about 130 x 250 at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawRRect(rr(-68, -128, 136, 256, 22), P("#0F172A", a))
    c.drawRRect(rr(-68, -128, 136, 256, 22), P("#CBD5E1", 0.9 * a, stroke=5))
    c.drawRRect(rr(-56, -108, 112, 216, 10), P("#1E293B", a))
    bars_icon(c, -42, -70, bars, 0.9, a, "#34D399" if bars > 0 else "#E2E8F0")
    c.drawCircle(0, 112, 6, P("#475569", a))
    if x_mark > 0.01:
        xmark(c, 0, 10, clamp(x_mark), a, size=34, lw=12)
    c.restore()


def oven_front(c, x, y, s=1.0, a=1.0, solid=0.0, glow=0.0, waves=0.0, t=0.0, heat=0.0, hole_hot=0.0, mesh=1.0):
    """A microwave seen from the front, centred at (x, y); 660 x 460 at s = 1.  solid 0..1 closes the door window with plain metal."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-330, -222, 660, 460, 30), P("#000000", 0.35 * a, blur=16))
    c.drawRRect(rr(-330, -230, 660, 460, 30), lin_paint(0, -230, 0, 230, ["#64748B", "#334155"], None, a))
    c.drawRRect(rr(-330, -230, 660, 460, 30), P("#CBD5E1", 0.9 * a, stroke=5))
    c.drawRRect(rr(-305, -205, 430, 410, 20), P("#1E293B", a))
    win = rr(-280, -180, 380, 360, 14)
    c.drawRRect(win, P("#0B1220", a))
    c.save()
    c.clipRRect(win, doAntiAlias=True)
    if glow > 0.01:
        c.drawRect(R(-280, -180, 380, 360), rad_paint(-90, 20, 260, [("#FDE68A", 0.45 * glow * a), ("#FDE68A", 0.0)], [0.0, 1.0]))
    c.drawRRect(rr(-240, 126, 300, 16, 8), P("#CBD5E1", a))                             # plate
    bowl = skia.Path()                                                                  # a bowl of soup
    bowl.moveTo(-210, 126)
    bowl.quadTo(-90, 210, 30, 126)
    bowl.close()
    c.drawPath(bowl, P("#F1F5F9", a))
    c.drawOval(R(-210, 100, 240, 52), P("#F59E0B", a))
    if heat > 0.01:
        for i in range(3):
            u = (t * 0.55 + i * 0.33) % 1.0
            c.drawCircle(-150 + i * 60 + 8 * math.sin(u * 7 + i), 90 - u * 120, 10 + u * 12, P("#FFFFFF", 0.4 * (1 - u) * heat * a))
    if waves > 0.01:
        for i in range(4):
            wave_line(c, -270, -120 + i * 70, 86, 13, 52, WAVEC, 0.9 * waves * a, ph=t * 9 + i, stroke=6)
    c.restore()
    if solid < 0.99 and mesh > 0.01:                                                    # the metal sheet over the window, with holes
        pth = skia.Path()
        pth.setFillType(skia.PathFillType.kEvenOdd)
        pth.addRRect(win)
        for i in range(11):
            for j in range(10):
                pth.addCircle(-258 + i * 34, -156 + j * 36, 8)
        c.drawPath(pth, P("#94A3B8", 0.78 * mesh * a * (1 - solid)))
        if hole_hot > 0.01:
            for i in range(11):
                for j in range(10):
                    c.drawCircle(-258 + i * 34, -156 + j * 36, 9, P(GOLD, 0.9 * hole_hot * a * (0.6 + 0.4 * math.sin(t * 6 + i + j)), stroke=3))
    if solid > 0.01:
        c.drawRRect(win, lin_paint(0, -180, 0, 180, ["#E2E8F0", "#94A3B8"], None, a * solid))
        c.drawRRect(win, P("#64748B", 0.9 * a * solid, stroke=4))
    c.drawRRect(win, P("#CBD5E1", 0.7 * a, stroke=3))
    c.drawRRect(rr(104, -110, 14, 220, 7), P("#CBD5E1", a))
    c.drawRRect(rr(150, -205, 155, 410, 16), P("#0F172A", a))                           # control panel
    c.drawRRect(rr(165, -185, 125, 54, 8), P("#0B1220", a))
    text(c, "0:30", 227, -145, 32, "#34D399", "Poppins-Bold", a=a)
    for i in range(3):
        for j in range(3):
            c.drawCircle(185 + i * 42, -70 + j * 44, 13, P("#475569", a))
    c.drawCircle(228, 150, 34, P("#334155", a))
    c.drawCircle(228, 150, 34, P("#CBD5E1", 0.8 * a, stroke=4))
    c.drawLine(228, 150, 228, 122, P("#F8FAFC", a, stroke=5))
    c.restore()


def car(c, x, y, s=1.0, a=1.0, person=True, rim=0.0, t=0.0, safe=0.0, col="#3B82F6"):
    """A car seen from the side; (x, y) = the ground below its middle; 340 x 180 at s = 1.  rim 0..1 lights the metal outline."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.Path()
    body.moveTo(-170, -50)
    body.lineTo(-170, -95)
    body.quadTo(-170, -110, -150, -112)
    body.lineTo(-104, -112)
    body.lineTo(-64, -180)
    body.lineTo(80, -180)
    body.lineTo(130, -112)
    body.lineTo(158, -108)
    body.quadTo(176, -104, 172, -80)
    body.lineTo(170, -50)
    body.close()
    contact = P("#000000", 0.4 * a, blur=10)
    c.drawOval(R(-190, -10, 380, 26), contact)
    c.drawPath(body, lin_paint(0, -180, 0, -50, [mix(col, "#FFFFFF", 0.2), col, mix(col, "#000000", 0.3)], None, a))
    win1 = [(-88, -118), (-58, -170), (-6, -170), (-6, -118)]
    win2 = [(6, -170), (72, -170), (112, -118), (6, -118)]
    poly(c, win1, "#BAE6FD", 0.95 * a)
    poly(c, win2, "#BAE6FD", 0.95 * a)
    if person:
        c.drawCircle(-34, -140, 17, P("#E8B48A", a))
        c.drawRRect(rr(-52, -124, 38, 14, 6), P("#F97316", a))
    c.drawLine(-6, -170, -6, -50, P(mix(col, "#000000", 0.35), 0.8 * a, stroke=4))
    c.drawCircle(-100, -34, 36, P("#0F172A", a))
    c.drawCircle(-100, -34, 20, P("#94A3B8", a))
    c.drawCircle(100, -34, 36, P("#0F172A", a))
    c.drawCircle(100, -34, 20, P("#94A3B8", a))
    c.drawRRect(rr(150, -80, 22, 14, 6), P("#FEF08A", a))
    if rim > 0.01:
        c.drawPath(body, P("#E2E8F0", 0.95 * rim * a, stroke=9))
        add_glow(c, 0, -110, 220, "#E2E8F0", 0.12 * rim)
    if safe > 0.01:
        add_glow(c, -34, -140, 70, GOOD, 0.7 * safe * a)
    c.restore()


def cloud(c, x, y, s=1.0, a=1.0, col="#334155"):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for ox, oy, rw, rh in ((-150, 0, 150, 70), (-40, -34, 190, 96), (90, -6, 170, 80), (170, 20, 110, 56), (-210, 24, 100, 52)):
        c.drawOval(R(ox - rw / 2, oy - rh / 2, rw, rh), P(col, a))
    c.restore()


def tower(c, x, y, s=1.0, a=1.0):
    """A radio mast, (x, y) = its foot."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    poly(c, [(-34, 0), (34, 0), (6, -300), (-6, -300)], "#64748B", a)
    for yy in (-60, -130, -200):
        c.drawLine(-22 + (-yy) * 0.06, yy, 22 - (-yy) * 0.06, yy - 40, P("#CBD5E1", 0.8 * a, stroke=4))
    c.drawCircle(0, -310, 12, P("#EF4444", a))
    c.restore()


def mri(c, x, y, s=1.0, a=1.0, glow=0.0):
    """A scanner (a ring on feet) with a bed and a person; (x, y) = the centre of the ring."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-130, 60, 40, 80, 8), P("#475569", a))
    c.drawRRect(rr(90, 60, 40, 80, 8), P("#475569", a))
    c.drawRRect(rr(-190, 30, 380, 26, 12), P("#CBD5E1", a))                         # the bed
    c.drawRRect(rr(-160, 0, 250, 32, 16), P("#F59E0B", a))                          # the person lying on it
    c.drawCircle(-160, 14, 20, P("#E8B48A", a))
    c.drawCircle(0, 0, 130, P("#E2E8F0", a))
    c.drawCircle(0, 0, 130, P("#94A3B8", a, stroke=6))
    c.drawCircle(0, 0, 82, P("#0F172A", a))
    c.drawCircle(0, 0, 82, P("#64748B", a, stroke=5))
    if glow > 0.01:
        add_glow(c, 0, 0, 120, GOOD, 0.4 * glow)
    c.restore()


def cage_mesh(c, x, y, w, h, a=1.0, col="#E2E8F0", step=44, lw=3):
    """A mesh box outline (the cage) with its grid."""
    c.drawRRect(rr(x, y, w, h, 16), P(col, 0.06 * a))
    for xx in range(int(x + step), int(x + w), step):
        c.drawLine(xx, y, xx, y + h, P(col, 0.5 * a, stroke=lw))
    for yy in range(int(y + step), int(y + h), step):
        c.drawLine(x, yy, x + w, yy, P(col, 0.5 * a, stroke=lw))
    c.drawRRect(rr(x, y, w, h, 16), P(col, 0.95 * a, stroke=7))


# ---------------------------------------------------------------------------------------------- the episode
class FaradayCage(Mix, EpisodeV2):
    BUILD_NO = 165
    LOOK = 3
    FIRST_SET = "oven"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "FARADAY CAGE", "ar_sa": "قفص فاراداي"}
    EMPH = {"en": ["MICROWAVE", "HOLES", "WAVES", "HEAT", "STAY", "HOLD", "BOX", "PUSH", "CHARGES", "BACK", "CAGE", "BLIND", "SEE", "LONG",
                   "FIT", "LIGHT", "SMALL", "CAR", "STORM", "LIGHTNING", "GROUND", "BODY", "AROUND", "TIRES", "BOTH", "ELEVATOR", "PHONE",
                   "SIGNAL", "GOAL", "MRI", "FOLLOW", "GREEN", "PASS", "120", "2000", "CONGRATS", "YOURSELF", "HOLDING", "CEILING", "HELP"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الميكروويف", "ثقوب", "الموجات", "تسخّن", "تبقى", "تحبسها", "صندوق", "تدفع", "شحناته",
                                                    "ترجّعها", "قفص", "أعمى", "تشوف", "أطول", "تمر", "الضوء", "أصغر", "سيارة", "عاصفة",
                                                    "البرق", "للأرض", "جسم", "حواليك", "الكفرات", "بالاتجاهين", "مصعد", "جوالك", "الشبكة",
                                                    "المطلوب", "الرنين", "تابعنا", "تخضرّ", "الثقوب", "بمية", "بألفين", "مبروك", "بنفسك",
                                                    "ورفع", "للسقف", "يفيد"]]}
    KEYS = {"ar_sa": {
        ("hook", "MICROWAVE"): "الميكروويف", ("hook", "HOLES"): "ثقوب", ("hook", "WAVES"): "الموجات",
        ("break1", "HEAT"): "تسخن", ("break1", "STAY"): "تبقى", ("break1", "HOLES"): "الثقوب", ("break1", "HOLD"): "تحبسها",
        ("fix1", "BOX"): "صندوق", ("fix1", "PUSH"): "تدفع", ("fix1", "CHARGES"): "شحنات", ("fix1", "BACK"): "ترجعها", ("fix1", "CAGE"): "قفص",
        ("break2", "BLIND"): "اعمى", ("break2", "SEE"): "تشوف", ("break2", "FOOD"): "اكلك",
        ("fix2", "HOLES"): "ثقوب", ("fix2", "LONG"): "اطول", ("fix2", "FIT"): "تمر", ("fix2", "LIGHT"): "الضوء", ("fix2", "SMALL"): "اصغر",
        ("break3", "CAR"): "سيارة", ("break3", "STORM"): "عاصفة", ("break3", "LIGHTNING"): "البرق", ("break3", "GROUND"): "ارض",
        ("break3", "WAY"): "طريقه",
        ("fix3", "BODY"): "جسم", ("fix3", "CAGE"): "قفص", ("fix3", "AROUND"): "حواليك", ("fix3", "TIRES"): "الكفرات",
        ("break4", "BOTH"): "بالاتجاهين", ("break4", "ELEVATOR"): "مصعد", ("break4", "PHONE"): "جوالك", ("break4", "SIGNAL"): "الشبكة",
        ("fix4", "GOAL"): "المطلوب", ("fix4", "MRI"): "الرنين", ("fix4", "CAGE"): "قفص",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "GREEN"): "تخضر",
        ("reveal", "HOLES"): "الثقوب", ("reveal", "WAVES"): "الموجات", ("reveal", "PASS"): "تمر", ("reveal", "LIGHT"): "الضوء",
        ("stat", "120"): "مية", ("stat", "2,000"): "الفين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "HOLDING"): "ورفع", ("tag", "PHONE"): "جوالك", ("tag", "CEILING"): "للسقف", ("tag", "HELP"): "يفيد"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the green wave"),
                   "stat": [("120x", "WAVES ARE LONGER THAN THE HOLES"), ("2,000x", "LIGHT IS SMALLER THAN THE HOLES")],
                   "L": {"name": "FARADAY CAGE", "spot": "A DOOR FULL OF HOLES", "never": "STILL KEEPS THE WAVES IN",
                         "heatc": "THE WAVES HEAT YOUR FOOD", "stayc": "SO THEY MUST STAY IN", "howc": "HOW CAN HOLES HOLD THEM?",
                         "boxc": "THE OVEN IS A CLOSED METAL BOX", "pushc": "WAVES PUSH ON ITS CHARGES", "backc": "THE CHARGES PUSH BACK",
                         "cagec": "THAT IS A FARADAY CAGE", "inl": "INSIDE: CALM", "wavel": "WAVE", "chargel": "CHARGES",
                         "blindc": "A SOLID DOOR IS BLIND", "seec": "YOU COULD NOT SEE YOUR FOOD", "blindl": "SOLID METAL",
                         "tinyc": "THE DOOR GETS TINY HOLES", "longc": "WAVES ARE TOO LONG TO FIT", "lightc": "LIGHT IS SMALL ENOUGH",
                         "wavek": "WAVE", "holek": "HOLE", "lightk": "LIGHT",
                         "carc": "A CAR IN A STORM", "boltc": "LIGHTNING WANTS THE GROUND", "wayc": "AND YOU ARE IN THE WAY",
                         "groundl": "GROUND",
                         "bodyc": "THE METAL BODY IS A CAGE", "aroundc": "THE LIGHTNING RUNS AROUND YOU", "tiresc": "AND DOWN THROUGH THE TIRES",
                         "bothc": "A CAGE WORKS BOTH WAYS", "elevc": "IN A METAL ELEVATOR", "sigc": "YOUR PHONE LOSES ITS SIGNAL",
                         "nosig": "NO SIGNAL", "goalc": "SOMETIMES THAT IS THE GOAL", "mric": "AN MRI ROOM IS BUILT AS A CAGE",
                         "noisek": "RADIO NOISE", "mrik": "MRI ROOM",
                         "rv1": "THE HOLES ARE TINY NEXT TO THE WAVES", "rv2": "SO THE WAVES CANNOT PASS", "rv3": "LIGHT IS SMALLER STILL: IT CAN",
                         "tag1": "HOLDING YOUR PHONE UP", "tag2": "WILL NOT HELP", "x120": "x120", "x2000": "x2,000",
                         "wavs": "WAVE", "hols": "HOLE", "ligs": "LIGHT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: إشارات المرور الخضراء"),
                      "stat": [("120x", "الموجات أطول من الثقوب"), ("2,000x", "الضوء أصغر من الثقوب")],
                      "L": {"name": "قفص فاراداي", "spot": "باب كله ثقوب", "never": "ويحبس الموجات",
                            "heatc": "الموجات تسخّن أكلك", "stayc": "فلازم تبقى جوّا", "howc": "كيف الثقوب تحبسها؟",
                            "boxc": "الفرن صندوق معدن مقفول", "pushc": "الموجات تدفع شحناته", "backc": "والشحنات ترجّعها",
                            "cagec": "هذا قفص فاراداي", "inl": "جوّا: هادي", "wavel": "موجة", "chargel": "شحنات",
                            "blindc": "باب معدن كامل أعمى", "seec": "ما تشوف أكلك", "blindl": "معدن كامل",
                            "tinyc": "ثقوب صغيرة في الباب", "longc": "الموجات أطول منها فما تمر", "lightc": "والضوء أصغر فيمر",
                            "wavek": "موجة", "holek": "ثقب", "lightk": "ضوء",
                            "carc": "سيارة وقت عاصفة", "boltc": "البرق ينزل للأرض", "wayc": "وإنت في طريقه",
                            "groundl": "الأرض",
                            "bodyc": "جسم السيارة المعدني قفص", "aroundc": "البرق يمشي حواليك", "tiresc": "وينزل من الكفرات",
                            "bothc": "القفص يشتغل بالاتجاهين", "elevc": "في مصعد معدني", "sigc": "جوالك يفقد الشبكة",
                            "nosig": "ما فيه شبكة", "goalc": "ومرات هذا المطلوب", "mric": "غرفة الرنين قفص",
                            "noisek": "تشويش لاسلكي", "mrik": "غرفة الرنين",
                            "rv1": "الثقوب أصغر من الموجات", "rv2": "فالموجات ما تمر", "rv3": "والضوء أصغر فيمر",
                            "tag1": "رفع جوالك للسقف", "tag2": "ما راح يفيد", "x120": "x120", "x2000": "x2,000",
                            "wavs": "موجة", "hols": "ثقب", "ligs": "ضوء"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "microwave": ("hook", "MICROWAVE", 0.15), "holes": ("hook", "HOLES", 0.5), "waves": ("hook", "WAVES", 0.8),
            "heat": ("break1", "HEAT", 0.25), "stay": ("break1", "STAY", 0.5), "holes2": ("break1", "HOLES", 0.78), "hold": ("break1", "HOLD", 0.9),
            "box": ("fix1", "BOX", 0.2), "push": ("fix1", "PUSH", 0.4), "charges": ("fix1", "CHARGES", 0.55), "back": ("fix1", "BACK", 0.75),
            "cage": ("fix1", "CAGE", 0.92),
            "blind": ("break2", "BLIND", 0.35), "see": ("break2", "SEE", 0.65), "food": ("break2", "FOOD", 0.9),
            "holes3": ("fix2", "HOLES", 0.2), "long": ("fix2", "LONG", 0.5), "fit": ("fix2", "FIT", 0.65), "light": ("fix2", "LIGHT", 0.8),
            "small": ("fix2", "SMALL", 0.92),
            "car": ("break3", "CAR", 0.2), "storm": ("break3", "STORM", 0.4), "lightning": ("break3", "LIGHTNING", 0.55),
            "ground": ("break3", "GROUND", 0.75), "way": ("break3", "WAY", 0.95),
            "body": ("fix3", "BODY", 0.25), "cage3": ("fix3", "CAGE", 0.45), "around": ("fix3", "AROUND", 0.7), "tires": ("fix3", "TIRES", 0.92),
            "both": ("break4", "BOTH", 0.2), "elevator": ("break4", "ELEVATOR", 0.45), "phone": ("break4", "PHONE", 0.7),
            "signal": ("break4", "SIGNAL", 0.9),
            "goal": ("fix4", "GOAL", 0.25), "mri": ("fix4", "MRI", 0.6), "cage4": ("fix4", "CAGE", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "green": ("cta", "GREEN", 0.9),
            "holes5": ("reveal", "HOLES", 0.1), "waves5": ("reveal", "WAVES", 0.4), "pass5": ("reveal", "PASS", 0.6),
            "light5": ("reveal", "LIGHT", 0.8),
            "n120": ("stat", "120", 0.35), "n2000": ("stat", "2,000", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "holding": ("tag", "HOLDING", 0.15), "phone7": ("tag", "PHONE", 0.4), "ceiling": ("tag", "CEILING", 0.65), "help": ("tag", "HELP", 0.9)})
        chain(T, ["microwave", "holes", "waves"], 0.5)
        chain(T, ["heat", "stay", "holes2", "hold"], 0.5)
        chain(T, ["box", "push", "charges", "back", "cage"], 0.5)
        chain(T, ["blind", "see", "food"], 0.5)
        chain(T, ["holes3", "long", "fit", "light", "small"], 0.45)
        chain(T, ["car", "storm", "lightning", "ground", "way"], 0.5)
        chain(T, ["body", "cage3", "around", "tires"], 0.5)
        chain(T, ["both", "elevator", "phone", "signal"], 0.5)
        chain(T, ["goal", "mri", "cage4"], 0.5)
        chain(T, ["holes5", "waves5", "pass5", "light5"], 0.5)
        T["fix1end"] = min(T["cage"] + 1.0, s("break2") - 0.5)
        T["fix2end"] = min(T["small"] + 1.0, s("break3") - 0.5)
        T["fix3end"] = min(T["tires"] + 1.0, s("break4") - 0.5)
        T["fix4end"] = min(T["cage4"] + 1.0, e("fix4") - 0.2)
        T["s1"] = max(T["n120"], s("stat") + 1.0)
        T["s2"] = max(T["n2000"], T["s1"] + 1.8)
        chain(T, ["holding", "phone7", "ceiling", "help"], 0.5)
        for lab, ph, d in (("break1", "oven", 1), ("fix1", "cage", -1), ("break2", "cage", 1), ("fix2", "mesh", -1), ("break3", "car", 1),
                           ("fix3", "car", -1), ("break4", "elevator", 1), ("fix4", "elevator", -1), ("cta", "oven", -1), ("reveal", "mesh", 1),
                           ("stat", "stat", -1), ("closer", "oven", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["hold"], T["fix1end"]), (T["food"], T["fix2end"]), (T["way"], T["fix3end"]), (T["signal"], T["fix4end"])]
        self.shakes = [(T["hold"] - 0.1, 0.3, 5), (T["cage"], 0.3, 4), (T["food"] - 0.1, 0.3, 5), (T["small"], 0.3, 4),
                       (T["lightning"] - 0.05, 0.4, 8), (T["way"] - 0.1, 0.3, 5), (T["around"], 0.3, 4), (T["tires"], 0.3, 5),
                       (T["signal"] - 0.1, 0.3, 5), (T["cage4"], 0.3, 4), (T["light5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4),
                       (T["help"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: oven (hook, break1, cta, closer)
    def draw_oven(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "hook":
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4))
            kh = e_out(prog(t, T["holes"] - 0.1, T["holes"] + 0.5))
            kw = e_out(prog(t, T["waves"] - 0.1, T["waves"] + 0.5))
            oven_front(c, 540, 930, 1.0 * k, min(1.0, k * 1.5), glow=0.7 * kw + 0.3, waves=kw, t=t, hole_hot=kh * (1 - 0.7 * kw))
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.45))
            kh = e_out(prog(t, T["heat"] - 0.1, T["heat"] + 0.6))
            kl = e_out(prog(t, T["stay"] - 0.1, T["stay"] + 0.8))
            oven_front(c, 540, 930, 1.0, min(1.0, k * 1.5), glow=0.8, waves=1.0, t=t, heat=kh, hole_hot=clamp(prog(t, T["holes2"] - 0.2, T["holes2"] + 0.3)))
            if kl > 0.01:                                                    # the waves try to get out through the holes
                for i in range(4):
                    u = (t * 0.8 + i * 0.25) % 1.0
                    xx = 260 - u * 190
                    yy = 770 + i * 70
                    wave_line(c, xx, yy, xx - 60, 9, 30, WAVEC, 0.9 * (1 - u) * kl, ph=t * 9, stroke=5)
            self.q(c, t, T["hold"], 540, 640, 170)
        elif ph == "cta":
            oven_front(c, 540, 930, 0.8, 1.0, glow=0.7, waves=1.0, t=t)
            kg = e_back(prog(t, T["green"] - 0.2, T["green"] + 0.5))
            for i, (tx, ty, sc) in enumerate(((870, 1000, 1.0), (940, 940, 0.75), (990, 890, 0.55))):
                kk = clamp(kg * 2 - i * 0.5)
                if kk <= 0.01:
                    continue
                c.save()
                c.translate(tx, ty)
                c.scale(sc * kk, sc * kk)
                c.drawRRect(rr(-30, -170, 60, 170, 14), P("#0F172A", 0.97))
                c.drawRRect(rr(-30, -170, 60, 170, 14), P("#94A3B8", 0.9, stroke=4))
                for j, col in enumerate(("#7F1D1D", "#78350F", "#22C55E")):
                    c.drawCircle(0, -135 + j * 50, 18, P(col, 1.0))
                add_glow(c, 0, -35, 56, "#22C55E", 0.8)
                c.restore()
        else:
            km = e_back(prog(t, T["cong2"] - 0.1, T["cong2"] + 0.5))
            oven_front(c, 540, 930, 1.0, 1.0, glow=0.9, waves=1.0, t=t, hole_hot=0.0)
            check_mark(c, 900, 680, km, 1.0, size=34, lw=15)
            for dx, dy, ss, ph_ in ((-440, -150, 1.0, 0.0), (440, -190, 0.8, 1.7), (-420, 330, 0.7, 3.1), (420, 330, 0.9, 2.2)):
                star4(c, 540 + dx, 780 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_oven(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 50), ("never", T["waves"] - 0.3, GOLD, 48)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("heatc", s("break1") + 0.1, CYAN, 48), ("stayc", T["stay"] - 0.2, GOLD, 48), ("howc", T["holes2"] - 0.2, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["hold"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["hold"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: cage (fix1, break2)
    def draw_cage(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "break2"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "fix1":
            k = e_back(prog(t, s("fix1") - 0.1, s("fix1") + 0.45))
            kb = e_out(prog(t, T["box"] - 0.1, T["box"] + 0.5))
            bx, by, bw, bh = 340, 700, 640, 440
            wallx = bx
            c.drawRRect(rr(bx, by, bw, bh, 20), P("#0F172A", 0.9 * clamp(k)))
            c.drawRRect(rr(bx, by, bw, bh, 20), P(mix(METAL, GOOD, clamp(prog(t, T["cage"], T["cage"] + 0.5))), 0.95 * clamp(k), stroke=24))
            if kb > 0.01:
                add_glow(c, bx + bw / 2, by + bh / 2, 360, "#E2E8F0", 0.1 * kb * (0.6 + 0.4 * math.sin(t * 5)))
            # a bowl of soup inside, untouched
            c.drawOval(R(bx + 360, by + 280, 180, 60), P("#F59E0B", 0.9 * clamp(k)))
            bowl = skia.Path()
            bowl.moveTo(bx + 360, by + 310)
            bowl.quadTo(bx + 450, by + 400, bx + 540, by + 310)
            bowl.close()
            c.drawPath(bowl, P("#F1F5F9", 0.95 * clamp(k)))
            self.say(c, "inl", bx + 450, by + 130, 32, GOOD, a=clamp(kb))
            # the incoming wave
            kp = e_out(prog(t, T["push"] - 0.2, T["push"] + 0.4))
            kc = e_out(prog(t, T["charges"] - 0.1, T["charges"] + 0.7))
            kk = e_out(prog(t, T["back"] - 0.1, T["back"] + 0.9))
            if kp > 0.01:
                wave_line(c, 60, 920, wallx - 14, 62 * (1 - 0.35 * kk), 90, WAVEC, 0.95 * kp, ph=t * 9, stroke=9,
                          taper=lambda u: 0.4 + 0.6 * u)
            # charges along the wall: they separate when the wave pushes
            for i in range(9):
                yy = by + 40 + i * 45
                c.drawCircle(wallx - 12 - 22 * kc, yy, 11, P(CHN, 0.95 * clamp(kp * 2)))
                c.drawCircle(wallx + 12 + 22 * kc, yy, 11, P(CHP, 0.95 * clamp(kp * 2)))
                if kp > 0.5:
                    c.drawLine(wallx - 12 - 22 * kc - 5, yy, wallx - 12 - 22 * kc + 5, yy, P("#0B1030", 1.0, stroke=3))
                    c.drawLine(wallx + 12 + 22 * kc - 5, yy, wallx + 12 + 22 * kc + 5, yy, P("#0B1030", 1.0, stroke=3))
                    c.drawLine(wallx + 12 + 22 * kc, yy - 5, wallx + 12 + 22 * kc, yy + 5, P("#0B1030", 1.0, stroke=3))
            if kk > 0.01:                                                    # the charges push back: a wave leaves to the left
                wave_line(c, wallx - 40, 1060, wallx - 40 - 240 * kk, 40, 80, CHN, 0.95 * clamp(kk * 2), ph=-t * 9, stroke=8)
                for i in range(3):
                    poly(c, [(wallx - 280 * kk - 14, 1060 + (i - 1) * 0), (wallx - 280 * kk + 14, 1046), (wallx - 280 * kk + 14, 1074)], CHN,
                         0.0)
            self.say(c, "chargel", wallx - 60, by - 24, 30, CHN, a=clamp(kc), align="right")
            kcg = e_back(prog(t, T["cage"] - 0.1, T["cage"] + 0.5))
            if kcg > 0.01:
                star4(c, bx + bw - 60, by + 50, 0.9 * kcg, 0.9)
                star4(c, bx + 60, by + bh - 50, 0.7 * kcg, 0.9)
                check_mark(c, bx + bw + 20 - 40, by - 50, kcg, 1.0, size=28, lw=13)
        else:
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.45))
            kb = e_back(prog(t, T["blind"] - 0.1, T["blind"] + 0.4))
            ke = e_back(prog(t, T["see"] - 0.1, T["see"] + 0.4))
            oven_front(c, 540, 960, 0.92 * k, min(1.0, k * 1.5), solid=1.0, glow=0.0, mesh=0.0)
            eye(c, 540, 690, 1.0 * kb, clamp(kb * 1.5), slash=e_out(prog(t, T["see"], T["see"] + 0.5)))
            self.say(c, "blindl", 380, 1210, 34, METAL, a=clamp(kb))
            if ke > 0.01:
                self.q(c, t, T["food"], 880, 730, 150)
        c.restore()
        self.foot(c)

    def ui_cage(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("boxc", s("fix1") + 0.1, CYAN, 46), ("pushc", T["push"] - 0.2, GOLD, 44), ("backc", T["back"] - 0.2, PINK, 46),
                      ("cagec", T["cage"] - 0.2, GOOD, 52)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("blindc", s("break2") + 0.1, CYAN, 50), ("seec", T["see"] - 0.2, WARN, 46)], s("fix2") - 0.1)
            self.badge("alert", T["food"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["food"], 1.0)

    # ------------------------------------------------------------------ set: mesh (fix2, reveal)
    def _mesh(self, c, t, k, t_hole, t_long, t_light, t_small, brackets=True):
        wx = 600
        gaps = [700 + 90 * i for i in range(5)]
        edges = [640] + [g for gg in gaps for g in (gg - 20, gg + 20)] + [1120]
        for y0, y1 in zip(edges[0::2], edges[1::2]):
            c.drawRRect(rr(wx - 14, y0, 28, y1 - y0, 6), P(METAL, 0.95 * clamp(k)))
        kh = e_out(prog(t, t_hole - 0.1, t_hole + 0.5))
        for g in gaps:
            if kh > 0.01:
                c.drawLine(wx - 24, g - 20, wx + 24, g - 20, P(GOLD, 0.9 * kh * (0.5 + 0.5 * math.sin(t * 5)), stroke=4))
                c.drawLine(wx - 24, g + 20, wx + 24, g + 20, P(GOLD, 0.9 * kh * (0.5 + 0.5 * math.sin(t * 5)), stroke=4))
        kl = e_out(prog(t, t_long - 0.3, t_long + 0.4))
        if kl > 0.01:                                                        # the long waves arrive and bounce off the wall
            hit = 0.5 + 0.5 * math.sin(t * 6)
            wave_line(c, 80, 850, wx - 22, 66, 210, WAVEC, 0.95 * kl, ph=t * 7, stroke=10, taper=lambda u: 0.5 + 0.5 * u)
            add_glow(c, wx - 24, 850, 90, WAVEC, 0.35 * kl * hit)
            wave_line(c, wx - 40, 1060, 140, 36, 210, WAVEC, 0.4 * kl, ph=-t * 7, stroke=7)
        klg = e_out(prog(t, t_light - 0.2, t_light + 0.5))
        if klg > 0.01:                                                       # the fine light passes straight through the holes
            for g in gaps[1:4]:
                wave_line(c, 80, g, 1000, 7, 24, CYAN, 0.95 * klg, ph=t * 12 + g, stroke=5,
                          taper=lambda u: 1.0)
            add_glow(c, 900, 880, 150, CYAN, 0.25 * klg)
        ks = e_back(prog(t, t_small - 0.1, t_small + 0.4))
        if brackets:
            if kl > 0.01:
                c.drawLine(300, 740, 510, 740, P(WAVEC, 0.95 * kl, stroke=6))
                for xx in (300, 510):
                    c.drawLine(xx, 726, xx, 754, P(WAVEC, 0.95 * kl, stroke=6))
                self.say(c, "wavek", 405, 715, 32, WAVEC, a=clamp(kl))
            if kh > 0.01:
                c.drawLine(670, 860, 670, 900, P(GOLD, 0.95 * kh, stroke=6))
                for yy in (860, 900):
                    c.drawLine(656, yy, 684, yy, P(GOLD, 0.95 * kh, stroke=6))
                self.say(c, "holek", 760, 892, 32, GOLD, a=clamp(kh), align="center")
            if ks > 0.01:
                self.say(c, "lightk", 880, 790, 32, CYAN, a=clamp(ks))

    def draw_mesh(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix2", "reveal"):
            ph = "fix2"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "fix2":
            k = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.45))
            self._mesh(c, t, k, T["holes3"], T["long"], T["light"], T["small"])
        else:
            k = e_back(prog(t, s("reveal") - 0.1, s("reveal") + 0.45))
            self._mesh(c, t, k, T["holes5"], T["waves5"], T["light5"], T["light5"] + 0.6)
            kp = e_back(prog(t, T["pass5"] - 0.1, T["pass5"] + 0.4)) * (1 - prog(t, T["light5"] - 0.1, T["light5"] + 0.2))
            if kp > 0.01:
                xmark(c, 520, 850, kp, 1.0, size=34, lw=14)
            kc = e_back(prog(t, T["light5"] + 0.6, T["light5"] + 1.0))
            check_mark(c, 900, 1010, kc, 1.0, size=28, lw=13)
        c.restore()
        self.foot(c)

    def ui_mesh(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.seq([("tinyc", s("fix2") + 0.1, CYAN, 50), ("longc", T["long"] - 0.2, WAVEC, 46), ("lightc", T["light"] - 0.2, GOOD, 48)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 42), ("rv2", T["pass5"] - 0.3, WAVEC, 46), ("rv3", T["light5"] - 0.2, GOOD, 46)],
                     s("stat") - 0.1)
            self.badge("check", T["light5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: car (break3, fix3)
    def _storm(self, c, t, k):
        cloud(c, 540, 700, 1.5, clamp(k), "#334155")
        rng = random.Random(8)
        for i in range(34):
            x0 = rng.uniform(80, 1000)
            u = (t * 1.6 + rng.random()) % 1.0
            c.drawLine(x0 + u * 18, 770 + u * 380, x0 + u * 18 - 8, 770 + u * 380 + 38, P("#93C5FD", 0.55 * clamp(k), stroke=3))

    def draw_car(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        gy = 1150
        c.drawRect(R(0, gy, W, 120), P("#111827", 0.9))
        c.drawLine(0, gy + 6, W, gy + 6, P("#475569", 0.9, stroke=4))
        CX, CS = 540, 1.5
        roof = (CX, gy - 180 * CS)
        if ph == "break3":
            kc = e_back(prog(t, T["car"] - 0.3, T["car"] + 0.4))
            ks = e_out(prog(t, T["storm"] - 0.3, T["storm"] + 0.5))
            self._storm(c, t, ks)
            car(c, CX, gy, CS * kc, min(1.0, kc * 1.5), t=t)
            fl = prog(t, T["lightning"] - 0.05, T["lightning"] + 0.08) * (1 - prog(t, T["lightning"] + 0.4, T["lightning"] + 0.9))
            if fl > 0.01:
                bolt(c, CX - 30, 760, roof[0], roof[1] + 10, a=fl, seed=3)
                c.drawRect(R(0, 0, W, H), P("#FFFFFF", 0.18 * fl))
            kg = e_back(prog(t, T["ground"] - 0.1, T["ground"] + 0.4))
            if kg > 0.01:                                                    # the bolt wants the ground
                c.drawLine(CX + 330, 960, CX + 330, 1120, P("#FDE047", 0.95 * kg, stroke=8))
                poly(c, [(CX + 310, 1110), (CX + 330, 1140), (CX + 350, 1110)], "#FDE047", 0.95 * clamp(kg))
                self.say(c, "groundl", CX + 330, 1210, 30, "#FDE047", a=clamp(kg))
            kw = e_back(prog(t, T["way"] - 0.1, T["way"] + 0.4))
            if kw > 0.01:                                                    # the person is in its way
                pts = [(roof[0], roof[1] + 10), (CX - 50, gy - 140 * CS), (CX - 50, gy)]
                partial(c, pts, e_out(kw), WARN, 8, a=0.95, glow=1.0)
                alert_tri(c, CX - 160, 800, kw, 1.0)
        else:
            kc = e_out(prog(t, s("fix3") - 0.1, s("fix3") + 0.4))
            self._storm(c, t, 1.0)
            kb = e_out(prog(t, T["body"] - 0.1, T["body"] + 0.6))
            kk = e_out(prog(t, T["cage3"] - 0.1, T["cage3"] + 0.5))
            safe = e_out(prog(t, T["around"] + 0.3, T["around"] + 1.0))
            car(c, CX, gy, CS, 1.0, t=t, rim=kb * (0.6 + 0.4 * math.sin(t * 5)), safe=safe)
            if kk > 0.01:                                                    # a faint cage around the car body
                cage_mesh(c, CX - 290, gy - 300, 580, 296, a=0.6 * kk, col="#E2E8F0", step=48, lw=2)
            fl = prog(t, T["around"] - 0.4, T["around"] - 0.3) * (1 - prog(t, T["around"] + 0.1, T["around"] + 0.5))
            if fl > 0.01:
                bolt(c, CX - 30, 760, roof[0], roof[1] + 10, a=fl, seed=3)
            ua = e_io(prog(t, T["around"] - 0.2, T["tires"] + 0.5))
            sx = lambda v: CX + v * CS
            sy = lambda v: gy + v * CS
            path = [(sx(0), sy(-180)), (sx(80), sy(-180)), (sx(130), sy(-112)), (sx(172), sy(-100)), (sx(170), sy(-50)), (sx(100), sy(-34)),
                    (sx(100), sy(0)), (sx(100), sy(0) + 40)]
            partial(c, path, ua, "#FDE047", 12, a=0.95, glow=1.0)
            path2 = [(sx(0), sy(-180)), (sx(-64), sy(-180)), (sx(-104), sy(-112)), (sx(-170), sy(-100)), (sx(-170), sy(-50)),
                     (sx(-100), sy(-34)), (sx(-100), sy(0)), (sx(-100), sy(0) + 40)]
            partial(c, path2, ua, "#FDE047", 12, a=0.95, glow=1.0)
            kt = e_back(prog(t, T["tires"] - 0.1, T["tires"] + 0.4))
            if kt > 0.01:
                for sd in (-1, 1):
                    star4(c, sx(sd * 100), gy + 20, 0.9 * kt, 0.9, col="#FDE047")
                check_mark(c, CX - 40, sy(-215), kt, 1.0, size=24, lw=12)
        c.restore()
        self.foot(c)

    def ui_car(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("carc", s("break3") + 0.1, CYAN, 50), ("boltc", T["lightning"] - 0.2, GOLD, 46), ("wayc", T["way"] - 0.3, WARN, 46)],
                     s("fix3") - 0.1)
            self.badge("alert", T["way"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["way"], 1.0)
        else:
            self.seq([("bodyc", s("fix3") + 0.1, CYAN, 46), ("aroundc", T["around"] - 0.3, GOLD, 46), ("tiresc", T["tires"] - 0.3, GOOD, 46)],
                     s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: elevator (break4, fix4)
    def draw_elevator(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break4":
            k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.45))
            tower(c, 120, 1160, 0.75 * k, clamp(k * 1.5))
            ex, ey, ew, eh = 330, 680, 330, 480
            ke = e_back(prog(t, T["elevator"] - 0.2, T["elevator"] + 0.4))
            kb = e_out(prog(t, T["both"] - 0.2, T["both"] + 0.4))
            c.drawRRect(rr(ex, ey, ew, eh, 18), P("#0F172A", 0.92 * clamp(ke)))
            c.drawRRect(rr(ex, ey, ew, eh, 18), P(METAL, 0.95 * clamp(ke), stroke=22))
            c.drawLine(ex + ew / 2, ey + 20, ex + ew / 2, ey + eh - 10, P("#475569", 0.9 * clamp(ke), stroke=5))
            if ke > 0.5:
                person(c, ex + 110, ey + eh - 14, 190, SHIRTS[1], t, "stand", face=1)
                phone(c, ex + 190, ey + eh - 130, 0.34, 1.0, 1)
            # signal arcs come from the mast and bounce off the metal walls
            for i in range(4):
                r = ((t * 0.5 + i * 0.25) % 1.0) * 320
                if kb > 0.01 or t > T["both"] - 0.2:
                    c.drawArc(R(150 - r, 850 - r, 2 * r, 2 * r), -40, 80, False, P(CYAN, 0.8 * (1 - r / 320) * clamp(k), stroke=7))
            if kb > 0.01:
                for i in range(3):
                    u = (t * 0.7 + i * 0.33) % 1.0
                    c.drawLine(ex - 6, 800 + i * 80, ex - 6 - 70 * u, 800 + i * 80 + 20 * u, P(PINK, 0.9 * (1 - u) * kb, stroke=6))
            kp = e_back(prog(t, T["phone"] - 0.2, T["phone"] + 0.4))
            ks = e_out(prog(t, T["signal"] - 0.2, T["signal"] + 0.6))
            if kp > 0.01:
                c.drawLine(ex + 190, ey + eh - 150, 860, 880, P("#64748B", 0.8 * kp, stroke=4))
                phone(c, 860, 900, 1.15 * kp, clamp(kp * 1.5), bars=4 - int(round(4 * ks)), x_mark=e_back(prog(t, T["signal"] + 0.1, T["signal"] + 0.5)))
                self.say(c, "nosig", 860, 1110, 30, WARN, a=clamp(prog(t, T["signal"] + 0.1, T["signal"] + 0.5)))
        else:
            k = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.45))
            rx, ry, rw, rh = 120, 660, 840, 500
            kc = e_out(prog(t, T["mri"] - 0.3, T["mri"] + 0.6))
            kg = e_out(prog(t, T["cage4"] - 0.2, T["cage4"] + 0.5))
            mri(c, 540, 930, 1.05 * k, clamp(k * 1.5), glow=kg)
            if kc > 0.01:
                cage_mesh(c, rx, ry, rw, rh, a=clamp(kc), col="#E2E8F0", step=52, lw=2)
                self.say(c, "mrik", 540, ry - 22, 30, CYAN, a=clamp(kc))
            kn = e_out(prog(t, T["goal"] - 0.1, T["goal"] + 0.5))
            if kn > 0.01:                                                    # radio noise outside bounces off the cage
                rng = random.Random(4)
                for i in range(9):
                    side = -1 if i % 2 == 0 else 1
                    y0 = 700 + (i * 53) % 440
                    u = (t * 0.6 + rng.random()) % 1.0
                    x0 = (rx - 100 - 60 * u) if side < 0 else (rx + rw + 100 + 60 * u)
                    px = [(x0 + side * 60, y0 - 20), (x0 + side * 30, y0 + 10), (x0, y0 - 14), (x0 - side * 30, y0 + 14), (x0 - side * 60, y0)]
                    pth = skia.Path()
                    pth.moveTo(*px[0])
                    for p_ in px[1:]:
                        pth.lineTo(*p_)
                    c.drawPath(pth, P(PINK, 0.85 * (1 - u) * kn, stroke=5))
                self.say(c, "noisek", 120, 1200, 28, PINK, a=clamp(kn), align="left")
            if kg > 0.01:
                check_mark(c, 900, 700, kg, 1.0, size=28, lw=13)
                star4(c, 220, 740, 0.9 * kg, 0.9)
        c.restore()
        self.foot(c)

    def ui_elevator(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("bothc", s("break4") + 0.1, CYAN, 50), ("elevc", T["elevator"] - 0.2, GOLD, 46), ("sigc", T["phone"] - 0.2, WARN, 44)],
                     s("fix4") - 0.1)
            self.badge("alert", T["signal"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["signal"], 1.0)
        else:
            self.seq([("goalc", s("fix4") + 0.1, CYAN, 50), ("mric", T["mri"] - 0.2, GOOD, 44)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        k1 = e_back(prog(t, T["n120"] - 0.2, T["n120"] + 0.4))
        k2 = e_back(prog(t, T["n2000"] - 0.2, T["n2000"] + 0.4))
        # three sizes in a row: a long wave, a hole, a speck of light (a picture, not to scale)
        wave_line(c, 90, 760, 560, 60, 235, WAVEC, 0.95 * clamp(k * 1.5), ph=t * 6, stroke=10)
        c.drawLine(90, 860, 560, 860, P(WAVEC, 0.9 * clamp(k), stroke=6))
        for xx in (90, 560):
            c.drawLine(xx, 846, xx, 874, P(WAVEC, 0.9 * clamp(k), stroke=6))
        self.say(c, "wavs", 325, 920, 34, WAVEC, a=clamp(k))
        c.drawCircle(760, 760, 34 * clamp(k), P(GOLD, 0.95 * clamp(k), stroke=8))
        self.say(c, "hols", 760, 850, 34, GOLD, a=clamp(k))
        c.drawCircle(940, 760, 6 * clamp(k), P("#FFFFFF", clamp(k)))
        add_glow(c, 940, 760, 40, CYAN, 0.8 * clamp(k))
        self.say(c, "ligs", 940, 850, 34, CYAN, a=clamp(k))
        if k1 > 0.01:
            self.say(c, "x120", 660, 1030, 70 * k1, GOLD, a=clamp(k1))
        if k2 > 0.01:
            self.say(c, "x2000", 850, 1130, 70 * k2, CYAN, a=clamp(k2))
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        ex, ey, ew, eh = 300, 640, 480, 560
        c.drawRRect(rr(ex, ey, ew, eh, 18), P("#0F172A", 0.92 * clamp(k)))
        c.drawRRect(rr(ex, ey, ew, eh, 18), P(METAL, 0.95 * clamp(k), stroke=22))
        c.drawLine(ex + 24, ey + 110, ex + ew - 24, ey + 110, P("#475569", 0.9 * clamp(k), stroke=4))
        kh = e_out(prog(t, T["holding"] - 0.1, T["holding"] + 0.6))
        kc = e_back(prog(t, T["ceiling"] - 0.1, T["ceiling"] + 0.4))
        # an arm holding the phone up towards the ceiling
        up = e_out(prog(t, T["holding"] - 0.1, T["ceiling"] + 0.3))
        hy = lerp(1000, 800, up)
        c.drawRRect(rr(ex + ew / 2 - 22, hy, 44, 1160 - hy, 20), P("#E8B48A", 0.95 * clamp(k)))
        phone(c, ex + ew / 2, hy - 100, 0.72 * clamp(k * 2), clamp(k * 1.5), bars=0, rot=-6)
        c.drawCircle(ex + ew / 2, hy - 8, 26, P("#E8B48A", 0.95 * clamp(k)))
        if kc > 0.01:
            c.drawLine(ex + ew / 2, 760, ex + ew / 2, 690, P(WARN, 0.9 * kc, stroke=8))
            poly(c, [(ex + ew / 2 - 22, 702), (ex + ew / 2, 666), (ex + ew / 2 + 22, 702)], WARN, 0.9 * clamp(kc))
        kx = e_back(prog(t, T["help"] - 0.1, T["help"] + 0.4))
        if kx > 0.01:
            xmark(c, 880, 760, kx, 1.0, size=34, lw=14)
            self.say(c, "nosig", 880, 850, 32, WARN, a=clamp(kx))
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["help"] - 0.3, GOOD, 52)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["microwave"], sfx.pop(5), -6), (T["holes"], sfx.pop(6), -6),
              (T["waves"], sfx.sparkle(0.8, 8, 7), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["heat"], sfx.pop(25), -6), (T["stay"], sfx.pop(26), -6),
               (T["holes2"], sfx.pop(27), -6), (T["hold"], sfx.womp(), -10), (T["hold"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["box"], sfx.thunk(31), -6), (T["push"], sfx.pop(32), -6),
               (T["charges"], sfx.pop(33), -6), (T["back"], sfx.whoosh(0.6, False, 34), -10), (T["cage"], sfx.pop(35), -4),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 37), -6), (T["blind"], sfx.thunk(38), -6), (T["see"], sfx.pop(39), -6),
               (T["food"], sfx.womp(), -10), (T["food"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["holes3"], sfx.pop(46), -6), (T["long"], sfx.thunk(47), -6),
               (T["fit"], sfx.pop(48), -8), (T["light"], sfx.sparkle(0.8, 8, 49), -9), (T["small"], sfx.pop(50), -6),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 52), -6), (T["car"], sfx.pop(53), -6), (T["storm"], sfx.hiss(1.0, 54), -14),
               (T["lightning"], sfx.snap(55), -2), (T["lightning"] + 0.05, sfx.thud(0.5, 57), -4), (T["ground"], sfx.pop(56), -6),
               (T["way"], sfx.womp(), -10), (T["way"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 57), -6), (T["body"], sfx.pop(58), -6), (T["cage3"], sfx.pop(59), -6),
               (T["around"] - 0.4, sfx.snap(60), -4), (T["around"], sfx.whoosh(0.7, False, 61), -8), (T["tires"], sfx.thunk(62), -4),
               (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 63), -6), (T["both"], sfx.pop(64), -6), (T["elevator"], sfx.thunk(65), -6),
               (T["phone"], sfx.pop(66), -6), (T["signal"], sfx.womp(), -10), (T["signal"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 67), -6), (T["goal"], sfx.pop(68), -6), (T["mri"], sfx.thunk(69), -6),
               (T["cage4"], sfx.pop(70), -4), (T["cage4"] + 0.1, sfx.sparkle(0.9, 12, 71), -9), (T["fix4end"], sfx.ding(), -8),
               (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["green"], sfx.pop(94), -6),
               (T["green"] + 0.2, sfx.pop(95), -8), (T["green"] + 0.4, sfx.pop(96), -10)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 97), -6), (T["holes5"], sfx.pop(98), -6), (T["waves5"], sfx.thunk(99), -6),
               (T["pass5"], sfx.womp(), -10), (T["light5"], sfx.sparkle(0.8, 8, 100), -9), (T["light5"] + 0.6, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 103), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["holding"], sfx.pop(105), -6), (T["ceiling"], sfx.pop(106), -6),
               (T["help"], sfx.womp(), -10), (T["help"] + 0.3, sfx.ding(), -8)]
        return ev


NAME = "faradaycage"
EPISODE = FaradayCage
