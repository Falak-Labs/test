"""Episode 163 - the first webcam (one of the first webcams watched a coffee pot in the Trojan Room of the Cambridge computer lab, so
people could check from their desks whether the pot was empty; a camera and a frame grabber turned the picture into numbers and a
program showed it on screens; it was tiny, 128 x 128 grey dots, and refreshed about three times a minute, which was enough because
coffee is grey and a pot fills slowly; it lived on the lab network until two colleagues put it on the Web two years later; the camera
was switched off after almost ten years and the machine was sold on eBay for 3,350 pounds to a German news website; the picture was
loaded more than a million times - the researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  Made-up people, no brands.

Sets: room (hook: a camera looks at a coffee pot; break1: a person walks from the desk to an empty pot; cta; closer: camera, pot and a
screen showing the pot), wire (fix1: camera -> numbers -> program -> screens; reveal: the same chain again), tiny (break2: a 128 x 128
grey picture and a dial with three refreshes; fix2: a real pot and its grey picture fill slowly), web (break3: the picture stays inside
the lab network; fix3: two colleagues push it out to the globe and screens light up), sold (break4: ten years pass and the camera goes
dark; fix4: the machine is sold at auction and a German news site buys it), stat (a wall of screens loading, a price tag), tag (people
with screens and empty cups).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark
from spamfilter import tdraw, twidth

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
COFFEE = "#6B3F1D"
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest, skia.MipmapMode.kNone)


def hexgrey(col):
    r, g, b = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
    v = int(0.3 * r + 0.59 * g + 0.11 * b)
    return "#%02X%02X%02X" % (v, v, v)


# ---------------------------------------------------------------------------------------------- icons
def pot(c, x, y, s=1.0, level=1.0, a=1.0, grey=False, t=0.0, steam=0.0, shell=True):
    """A drip coffee machine with its glass pot; (x, y) = bottom centre of the machine, about 220 wide and 330 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    g = (lambda col: hexgrey(col)) if grey else (lambda col: col)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if shell:
        c.drawRRect(rr(-100, -6, 200, 22, 8), P("#000000", 0.3 * a, blur=6))
    c.drawRRect(rr(-96, -26, 192, 26, 8), P(g("#334155"), a))                       # base plate
    c.drawRRect(rr(-40, -330, 130, 304, 14), P(g("#475569"), a))                    # back column
    c.drawRRect(rr(-96, -330, 210, 70, 18), P(g("#64748B"), a))                     # head with the water tank
    c.drawRRect(rr(-96, -330, 210, 70, 18), P(g("#CBD5E1"), 0.8 * a, stroke=4))
    c.drawRRect(rr(-82, -250, 150, 12, 6), P(g("#1E293B"), a))                      # drip spout
    c.drawCircle(78, -296, 9, P(g("#EF4444"), a))                                   # power light
    top, bot, wl = -236, -34, 86                                                     # the pot: top y, bottom y, half width
    body = rr(-wl, top, 2 * wl - 10, bot - top, 26)
    c.drawRRect(body, P(g("#BAE6FD"), 0.22 * a))
    c.save()
    c.clipRRect(body, doAntiAlias=True)
    ly = bot - (bot - top - 16) * clamp(level)
    if level > 0.01:
        c.drawRect(R(-wl, ly, 2 * wl, bot - ly), lin_paint(0, ly, 0, bot, [g("#8B5A2B"), g(COFFEE), g("#3E2412")], None, a))
        c.drawRect(R(-wl, ly, 2 * wl, 5), P(g("#C08552"), 0.9 * a))
    c.restore()
    c.drawRRect(body, P(g("#E0F2FE"), 0.9 * a, stroke=5))
    c.drawRRect(rr(-wl + 18, top + 10, 12, 100, 6), P("#FFFFFF", 0.35 * a))
    c.drawRRect(rr(-70, top - 14, 120, 20, 8), P(g("#0F172A"), a))                  # lid
    pth = skia.Path()
    pth.moveTo(wl - 12, top + 40)
    pth.cubicTo(wl + 60, top + 30, wl + 66, bot - 40, wl - 12, bot - 50)
    c.drawPath(pth, P(g("#0F172A"), a, stroke=14))
    if steam > 0.01 and level > 0.05:
        for i in range(3):
            u = (t * 0.5 + i * 0.33) % 1.0
            c.drawCircle(-30 + i * 30 + 10 * math.sin(u * 7 + i), top - 30 - u * 90, 9 + u * 10, P("#FFFFFF", 0.35 * (1 - u) * steam * a))
    c.restore()


def cam(c, x, y, s=1.0, face=1, a=1.0, rec=0.0, t=0.0, dark=0.0, legs=190):
    """A camera on a tripod, (x, y) = centre of the body; the lens looks right when face = 1, left when face = -1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    for dx in (-62, 0, 62):
        c.drawLine(0, 44, dx, legs, P("#64748B", a, stroke=10))
    c.drawRRect(rr(-70, -46, 140, 92, 16), P("#334155", a))
    c.drawRRect(rr(-70, -46, 140, 92, 16), P("#CBD5E1", 0.9 * a, stroke=5))
    c.drawRRect(rr(60, -28, 44, 56, 8), P("#1E293B", a))
    c.drawCircle(106, 0, 25, P("#0B1030", a))
    c.drawCircle(106, 0, 25, P(mix("#38BDF8", "#334155", dark), 0.95 * a, stroke=5))
    c.drawCircle(98, -8, 6, P("#FFFFFF", 0.6 * a * (1 - dark)))
    if rec > 0:
        c.drawCircle(-44, -26, 8, P("#EF4444", a * rec * (0.55 + 0.45 * math.sin(t * 7))))
    c.restore()


def monitor(c, x, y, w, h, a=1.0, draw=None, on=1.0, k=1.0):
    """A monitor centred at (x, y); draw(c, w, h) paints the picture centred on (0, 0)."""
    if a <= 0.01 or k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawRRect(rr(-14, h / 2 + 8, 28, 40, 6), P("#475569", a))
    c.drawRRect(rr(-64, h / 2 + 40, 128, 14, 7), P("#475569", a))
    c.drawRRect(rr(-w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 18), P("#0F172A", a))
    c.drawRRect(rr(-w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 18), P("#64748B", 0.9 * a, stroke=4))
    c.save()
    c.clipRRect(rr(-w / 2, -h / 2, w, h, 8), doAntiAlias=True)
    c.drawRect(R(-w / 2, -h / 2, w, h), P("#0B1220", a))
    if draw is not None and on > 0.01:
        draw(c, w, h)
    c.restore()
    if on > 0.01:
        add_glow(c, 0, 0, max(w, h) * 0.75, "#7DD3FC", 0.16 * on * a)
    c.restore()


_PIX = {}


def pixel_pic(c, x, y, size, n, level, a=1.0, frame=True, tone=1.0):
    """The camera picture: the machine drawn small in grey and shown with big square dots (n x n)."""
    if a <= 0.01 or size <= 1:
        return
    key = (n, int(round(clamp(level) * 24)))
    img = _PIX.get(key)
    if img is None:
        surf = skia.Surface(n, n)
        cc = surf.getCanvas()
        cc.clear(C("#7C8696"))
        cc.drawRect(R(0, n * 0.86, n, n * 0.14), P("#4B5563", 1.0))
        pot(cc, n * 0.5, n * 0.9, n / 400.0, key[1] / 24.0, 1.0, grey=True, shell=False)
        img = _PIX[key] = surf.makeImageSnapshot()
    p = P("#FFFFFF", a)
    c.save()
    c.translate(x - size / 2, y - size / 2)
    c.drawImageRect(img, skia.Rect(0, 0, n, n), skia.Rect(0, 0, size, size), NEAREST, p)
    if frame:
        c.drawRect(R(0, 0, size, size), P("#E2E8F0", 0.9 * a, stroke=4))
    c.restore()


def globe(c, x, y, r, a=1.0, lit=0.0, t=0.0):
    c.drawCircle(x, y + 8, r, P("#000000", 0.3 * a, blur=10))
    c.drawCircle(x, y, r, lin_paint(x, y - r, x, y + r, ["#1E4E8C", "#0F2A4A"], None, a))
    c.save()
    c.clipPath(skia.Path().addCircle(x, y, r), doAntiAlias=True)
    for ox, oy, w_, h_ in ((-0.45, -0.25, 0.55, 0.4), (0.15, 0.1, 0.5, 0.55), (-0.2, 0.5, 0.35, 0.25), (0.45, -0.4, 0.3, 0.25)):
        c.drawOval(R(x + ox * r - w_ * r / 2, y + oy * r - h_ * r / 2, w_ * r, h_ * r), P("#2F855A", 0.85 * a))
    c.restore()
    for kk in (0.35, 0.72):
        c.drawOval(R(x - r * kk, y - r, 2 * r * kk, 2 * r), P("#BAE6FD", 0.35 * a, stroke=3))
    for dy in (-0.5, 0.0, 0.5):
        hw = r * math.sqrt(1 - dy * dy)
        c.drawLine(x - hw, y + dy * r, x + hw, y + dy * r, P("#BAE6FD", 0.3 * a, stroke=3))
    c.drawCircle(x, y, r, P("#BAE6FD", 0.9 * a, stroke=5))
    if lit > 0.01:
        for i, (ox, oy) in enumerate(((-0.5, -0.2), (0.1, -0.5), (0.5, 0.0), (-0.1, 0.3), (0.35, 0.55), (-0.55, 0.45), (0.0, 0.0))):
            kk = clamp(lit * 7 - i)
            if kk > 0:
                add_glow(c, x + ox * r, y + oy * r, 22 * kk, GOLD, 0.95 * a)
                c.drawCircle(x + ox * r, y + oy * r, 6 * kk, P("#FFFFFF", a))


def cup(c, x, y, s=1.0, a=1.0, full=0.0, x_mark=0.0):
    """A coffee cup, (x, y) = bottom centre; full 0..1 coffee, x_mark 0..1 a red cross over it."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-34, -64)
    pth.lineTo(34, -64)
    pth.lineTo(26, -4)
    pth.quadTo(24, 0, 16, 0)
    pth.lineTo(-16, 0)
    pth.quadTo(-24, 0, -26, -4)
    pth.close()
    c.drawPath(pth, P("#F1F5F9", a))
    c.save()
    c.clipPath(pth, doAntiAlias=True)
    if full > 0.01:
        c.drawRect(R(-40, -4 - 52 * full, 80, 60), P(COFFEE, a))
    c.restore()
    c.drawPath(pth, P("#94A3B8", 0.9 * a, stroke=4))
    c.drawArc(R(18, -54, 34, 34), -90, 180, False, P("#F1F5F9", a, stroke=7))
    if x_mark > 0.01:
        xmark(c, 0, -34, clamp(x_mark), a, size=22, lw=8)
    c.restore()


def window_frame(c, x, y, w, h, a=1.0, title="", bar="#334155"):
    """A program window (title bar with three dots), (x, y) = top-left."""
    c.drawRRect(rr(x, y + 6, w, h, 14), P("#000000", 0.3 * a, blur=8))
    c.drawRRect(rr(x, y, w, h, 14), P("#0F172A", a))
    c.drawRRect(rr(x, y, w, 40, 14), P(bar, a))
    c.drawRect(R(x, y + 26, w, 14), P(bar, a))
    for i, col in enumerate(("#EF4444", "#FBBF24", "#34D399")):
        c.drawCircle(x + 24 + i * 24, y + 20, 7, P(col, a))
    c.drawRRect(rr(x, y, w, h, 14), P("#CBD5E1", 0.8 * a, stroke=3))
    if title:
        tdraw(c, title, x + w - 16, y + 28, 22, "#CBD5E1", align="right", a=a)


def digits(c, x, y, w, h, t, a=1.0, seed=3, col="#34D399", size=24):
    """Scrolling 0 and 1 in a rectangle (the picture as numbers)."""
    rng = random.Random(seed)
    cols_, rows_ = int(w / (size * 0.8)), int(h / (size * 1.25))
    for i in range(cols_):
        for j in range(rows_):
            if (i * 7 + j * 3 + int(t * 6 + i)) % 5 == 0:
                continue
            v = "1" if rng.random() > 0.5 else "0"
            text(c, v, x + i * size * 0.8, y + j * size * 1.25 + size, size, col, "Poppins-Bold", a=a * (0.55 + 0.45 * math.sin(t * 5 + i + j)))


# ---------------------------------------------------------------------------------------------- the episode
class Webcam(Mix, EpisodeV2):
    BUILD_NO = 163
    LOOK = 3
    FIRST_SET = "room"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "WEBCAM", "ar_sa": "كاميرا ويب"}
    EMPH = {"en": ["WEBCAMS", "COFFEE", "EMPTY", "DESK", "CAMERA", "NUMBERS", "PROGRAM", "SCREEN", "TINY", "GREY", "THREE", "SLOWLY",
                   "NETWORK", "FORGOTTEN", "WEB", "ANYONE", "TEN", "SWITCHED", "SOLD", "EBAY", "BOUGHT", "FOLLOW", "MILLION", "3,350",
                   "CONGRATS", "YOURSELF", "CUP"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الويب", "قهوة", "فاضي", "مكتبك", "كاميرا", "أرقام", "برنامج", "شاشة", "صغيرة", "رمادية",
                                                    "ثلاث", "ببطء", "شبكة", "تنساها", "زميلين", "طفوا", "انباعت", "مزاد", "اشتراها", "تابعنا",
                                                    "مليون", "ثلاثة", "مبروك", "بنفسك", "فنجان"]]}
    KEYS = {"ar_sa": {
        ("hook", "WEBCAMS"): "الويب", ("hook", "WATCHED"): "تراقب", ("hook", "COFFEE"): "قهوة",
        ("break1", "WALKED"): "يمشون", ("break1", "EMPTY"): "فاضي", ("break1", "HOW"): "كيف", ("break1", "DESK"): "مكتبك",
        ("fix1", "CAMERA"): "كاميرا", ("fix1", "POT"): "الإبريق", ("fix1", "COMPUTER"): "كمبيوتر", ("fix1", "NUMBERS"): "أرقام",
        ("fix1", "PROGRAM"): "برنامج", ("fix1", "SCREEN"): "شاشة",
        ("break2", "TINY"): "صغيرة", ("break2", "GREY"): "رمادية", ("break2", "CHANGED"): "تتغير", ("break2", "THREE"): "ثلاث",
        ("break2", "MINUTE"): "الدقيقة",
        ("fix2", "FINE"): "كفاية", ("fix2", "GREY"): "رمادية", ("fix2", "FILLS"): "يمتلي", ("fix2", "SLOWLY"): "ببطء",
        ("break3", "STAYED"): "بقيت", ("break3", "NETWORK"): "شبكة", ("break3", "FORGOTTEN"): "تنساها",
        ("fix3", "YEARS"): "سنتين", ("fix3", "COLLEAGUES"): "زميلين", ("fix3", "WEB"): "الويب", ("fix3", "ANYONE"): "واحد",
        ("fix3", "WATCH"): "يشوف",
        ("break4", "TEN"): "عشر", ("break4", "SWITCHED"): "طفوا",
        ("fix4", "SOLD"): "انباعت", ("fix4", "EBAY"): "مزاد", ("fix4", "BOUGHT"): "اشتراها",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "AUTOFOCUS"): "التركيز",
        ("reveal", "CAMERA"): "كاميرا", ("reveal", "POT"): "الإبريق", ("reveal", "PROGRAM"): "برنامج", ("reveal", "SCREEN"): "شاشتك",
        ("stat", "MILLION"): "مليون", ("stat", "3,350"): "ثلاثة",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ONE"): "واحد", ("tag", "WATCHING"): "المشاهدين", ("tag", "CUP"): "فنجان", ("tag", "COFFEE"): "قهوة"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: camera autofocus"),
                   "stat": [("1,000,000+", "TIMES ITS PICTURE LOADED"), ("3,350", "POUNDS: WHAT THE MACHINE SOLD FOR")],
                   "L": {"name": "WEBCAM", "spot": "ONE OF THE FIRST WEBCAMS", "watch": "IT WATCHED A COFFEE POT",
                         "walkc": "PEOPLE WALKED TO THE COFFEE ROOM", "emptyc": "THE POT WAS OFTEN EMPTY", "howc": "HOW TO CHECK FROM YOUR DESK?",
                         "roomk": "COFFEE ROOM", "deskk": "YOUR DESK", "emptyl": "EMPTY",
                         "pointc": "POINT A CAMERA AT THE POT", "numc": "A COMPUTER TURNS IT INTO NUMBERS", "progc": "A PROGRAM SHOWS IT ON ANY SCREEN",
                         "camk": "CAMERA", "pck": "COMPUTER", "prk": "PROGRAM",
                         "tinyc": "THE PICTURE IS TINY AND GREY", "dotsc": "128 BY 128 DOTS", "slowc": "IT CHANGES 3 TIMES A MINUTE",
                         "dots": "128 x 128", "refr": "NEW PICTURE", "plus1": "+1", "slowl": "SLOWLY",
                         "finec": "THAT WAS FINE", "greyc": "COFFEE IS GREY TOO", "fillc": "A POT FILLS SLOWLY", "realk": "REAL COFFEE",
                         "greyk": "WHAT THE CAMERA SEES",
                         "netc": "THE PICTURE STAYS IN THE LAB NETWORK", "forgc": "IT COULD HAVE BEEN FORGOTTEN", "labk": "LAB NETWORK",
                         "forg": "FORGOTTEN?",
                         "webc": "TWO YEARS LATER: ON THE WEB", "anyc": "ANYONE CAN WATCH THE POT", "webk": "THE WEB",
                         "tenc": "AFTER ALMOST 10 YEARS", "offc": "THE CAMERA IS SWITCHED OFF", "offl": "OFF", "yrs": "YEARS",
                         "soldc": "THE MACHINE SELLS AT AN AUCTION", "newsc": "A GERMAN NEWS WEBSITE BUYS IT", "soldl": "SOLD", "bid": "AUCTION",
                         "news": "NEWS",
                         "rv1": "A CAMERA WATCHES THE POT", "rv2": "A PROGRAM SHOWS THE PICTURE", "rv3": "ON YOUR SCREEN",
                         "tag1": "NOT ONE PERSON WATCHING", "tag2": "EVER GOT A CUP OF COFFEE", "loads": "LOADS"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: التركيز التلقائي"),
                      "stat": [("+1,000,000", "مرة انحمّلت صورته"), ("3,350", "جنيه: سعر بيع الماكينة")],
                      "L": {"name": "كاميرا الويب", "spot": "من أوائل كاميرات الويب", "watch": "راقبت ماكينة قهوة",
                            "walkc": "الناس يمشون لغرفة القهوة", "emptyc": "الإبريق فاضي مرات كثيرة", "howc": "كيف تعرف وإنت في مكتبك؟",
                            "roomk": "غرفة القهوة", "deskk": "مكتبك", "emptyl": "فاضي",
                            "pointc": "وجّه كاميرا على الإبريق", "numc": "كمبيوتر يحوّلها لأرقام", "progc": "وبرنامج يعرضها على أي شاشة",
                            "camk": "كاميرا", "pck": "كمبيوتر", "prk": "برنامج",
                            "tinyc": "الصورة صغيرة ورمادية", "dotsc": "128 × 128 نقطة", "slowc": "تتغيّر ثلاث مرات في الدقيقة",
                            "dots": "128 × 128", "refr": "صورة جديدة", "plus1": "+1", "slowl": "ببطء",
                            "finec": "وكان هذا كفاية", "greyc": "القهوة رمادية بعد", "fillc": "والإبريق يمتلي ببطء", "realk": "القهوة الحقيقية",
                            "greyk": "اللي تشوفه الكاميرا",
                            "netc": "الصورة بقيت في شبكة المعمل", "forgc": "ممكن الناس تنساها", "labk": "شبكة المعمل",
                            "forg": "منسية؟",
                            "webc": "بعد سنتين: على الويب", "anyc": "أي واحد يشوف الإبريق", "webk": "الويب",
                            "tenc": "بعد حوالي عشر سنين", "offc": "طفوا الكاميرا", "offl": "مطفية", "yrs": "سنين",
                            "soldc": "الماكينة تنباع في مزاد", "newsc": "موقع أخبار ألماني يشتريها", "soldl": "انباعت", "bid": "مزاد",
                            "news": "أخبار",
                            "rv1": "كاميرا تراقب الإبريق", "rv2": "وبرنامج يعرض الصورة", "rv3": "على شاشتك",
                            "tag1": "ولا واحد من المشاهدين", "tag2": "شرب فنجان قهوة", "loads": "تحميل"}}}
    CAMS = {"fix1": ((540, 960, 1.0), (540, 955, 1.04))}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "webcams": ("hook", "WEBCAMS", 0.2), "watched": ("hook", "WATCHED", 0.6), "coffee": ("hook", "COFFEE", 0.85),
            "walked": ("break1", "WALKED", 0.2), "empty": ("break1", "EMPTY", 0.5), "how": ("break1", "HOW", 0.75), "desk": ("break1", "DESK", 0.92),
            "camera": ("fix1", "CAMERA", 0.1), "potw": ("fix1", "POT", 0.28), "computer": ("fix1", "COMPUTER", 0.4),
            "numbers": ("fix1", "NUMBERS", 0.55), "program": ("fix1", "PROGRAM", 0.7), "screen": ("fix1", "SCREEN", 0.9),
            "tiny": ("break2", "TINY", 0.2), "grey": ("break2", "GREY", 0.5), "changed": ("break2", "CHANGED", 0.6),
            "three": ("break2", "THREE", 0.75), "minute": ("break2", "MINUTE", 0.92),
            "fine": ("fix2", "FINE", 0.12), "grey2": ("fix2", "GREY", 0.45), "fills": ("fix2", "FILLS", 0.72), "slowly": ("fix2", "SLOWLY", 0.9),
            "stayed": ("break3", "STAYED", 0.3), "network": ("break3", "NETWORK", 0.6), "forgotten": ("break3", "FORGOTTEN", 0.9),
            "years": ("fix3", "YEARS", 0.12), "colleagues": ("fix3", "COLLEAGUES", 0.3), "web": ("fix3", "WEB", 0.55),
            "anyone": ("fix3", "ANYONE", 0.72), "watch": ("fix3", "WATCH", 0.88),
            "ten": ("break4", "TEN", 0.35), "switched": ("break4", "SWITCHED", 0.75),
            "sold": ("fix4", "SOLD", 0.3), "ebay": ("fix4", "EBAY", 0.5), "bought": ("fix4", "BOUGHT", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "autofocus": ("cta", "AUTOFOCUS", 0.9),
            "camera5": ("reveal", "CAMERA", 0.1), "pot5": ("reveal", "POT", 0.35), "program5": ("reveal", "PROGRAM", 0.6),
            "screen5": ("reveal", "SCREEN", 0.9),
            "million": ("stat", "MILLION", 0.35), "n3350": ("stat", "3,350", 0.85),
            "cong2": ("closer", "CONGRATS", 0.16),
            "one": ("tag", "ONE", 0.2), "watching": ("tag", "WATCHING", 0.45), "cupw": ("tag", "CUP", 0.75), "coffee2": ("tag", "COFFEE", 0.92)})
        chain(T, ["webcams", "watched", "coffee"], 0.5)
        chain(T, ["walked", "empty", "how", "desk"], 0.55)
        chain(T, ["camera", "potw", "computer", "numbers", "program", "screen"], 0.45)
        T["fix1end"] = min(T["screen"] + 1.0, s("break2") - 0.5)
        chain(T, ["tiny", "grey", "changed", "three", "minute"], 0.4)
        chain(T, ["fine", "grey2", "fills", "slowly"], 0.5)
        T["fix2end"] = min(T["slowly"] + 0.9, s("break3") - 0.5)
        chain(T, ["stayed", "network", "forgotten"], 0.6)
        chain(T, ["years", "colleagues", "web", "anyone", "watch"], 0.5)
        T["fix3end"] = min(T["watch"] + 0.9, s("break4") - 0.5)
        chain(T, ["ten", "switched"], 0.7)
        chain(T, ["sold", "ebay", "bought"], 0.55)
        T["fix4end"] = min(T["bought"] + 1.0, e("fix4") - 0.2)
        chain(T, ["camera5", "pot5", "program5", "screen5"], 0.55)
        T["s1"] = max(T["million"], s("stat") + 1.0)
        T["s2"] = max(T["n3350"], T["s1"] + 1.8)
        chain(T, ["one", "watching", "cupw", "coffee2"], 0.55)
        for lab, ph, d in (("break1", "room", 1), ("fix1", "wire", -1), ("break2", "tiny", 1), ("break3", "web", -1),
                           ("break4", "sold", 1), ("cta", "room", -1), ("reveal", "wire", 1), ("stat", "stat", -1),
                           ("closer", "room", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["three"], T["fix2end"]), (T["forgotten"], T["fix3end"]), (T["switched"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["screen"], 0.3, 4), (T["minute"] - 0.1, 0.3, 4), (T["slowly"], 0.3, 4),
                       (T["forgotten"] - 0.1, 0.3, 5), (T["watch"], 0.3, 4), (T["switched"] - 0.1, 0.35, 6), (T["bought"], 0.3, 5),
                       (T["screen5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["coffee2"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ pieces shared by sets
    def _lab_floor(self, c, a=1.0):
        """The lab room panel and the table."""
        glass(c, 50, 560, 980, 640, r=28, a=a)
        c.drawRRect(rr(90, 1100, 900, 26, 10), P("#475569", a))
        c.drawRect(R(130, 1126, 20, 70), P("#334155", a))
        c.drawRect(R(930, 1126, 20, 70), P("#334155", a))

    def _beam(self, c, x0, y0, x1, ytop, ybot, k, a=1.0):
        """The camera's view: a pale cone from the lens at (x0, y0) to the edge (x1) between ytop and ybot, growing with k."""
        if k <= 0.01:
            return
        xe = lerp(x0, x1, e_out(k))
        pth = skia.Path()
        pth.moveTo(x0, y0)
        pth.lineTo(xe, lerp(y0, ytop, 1.0))
        pth.lineTo(xe, lerp(y0, ybot, 1.0))
        pth.close()
        c.drawPath(pth, lin_paint(x0, 0, x1, 0, [("#7DD3FC", 0.34 * a), ("#7DD3FC", 0.08 * a)]))
        c.drawLine(x0, y0, xe, ytop, P("#7DD3FC", 0.7 * a, stroke=3))
        c.drawLine(x0, y0, xe, ybot, P("#7DD3FC", 0.7 * a, stroke=3))

    # ------------------------------------------------------------------ set: room (hook, break1, cta, closer)
    def draw_room(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        self._lab_floor(c)
        if ph == "hook":
            kp = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4))
            kc = e_back(prog(t, T["webcams"] - 0.1, T["webcams"] + 0.4))
            kb = e_out(prog(t, T["watched"] - 0.1, T["watched"] + 0.7))
            pot(c, 300, 1100, 0.9 * kp, 0.85, min(1.0, kp * 1.5), t=t, steam=1.0)
            cam(c, 780, 905, 1.0 * kc, -1, min(1.0, kc * 1.5), rec=clamp(kb * 2), t=t, legs=195)
            self._beam(c, 660, 905, 400, 780, 1070, kb)
            kl = e_back(prog(t, T["coffee"] - 0.1, T["coffee"] + 0.4))
            if kl > 0.01:                                                  # a bracket around the pot
                for sx, sy, dx, dy in ((200, 800, 1, 1), (400, 800, -1, 1), (200, 1075, 1, -1), (400, 1075, -1, -1)):
                    c.drawLine(sx, sy, sx + 34 * dx * kl, sy, P(GOLD, 0.95, stroke=7))
                    c.drawLine(sx, sy, sx, sy + 34 * dy * kl, P(GOLD, 0.95, stroke=7))
        elif ph == "break1":
            k = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.45))
            # a desk on the left, the coffee room on the right
            c.drawRRect(rr(130, 1010, 260, 20, 8), P("#64748B", min(1.0, k * 1.5)))
            c.drawRect(R(160, 1030, 16, 70), P("#475569", min(1.0, k * 1.5)))
            c.drawRect(R(344, 1030, 16, 70), P("#475569", min(1.0, k * 1.5)))
            monitor(c, 260, 870, 150, 100, min(1.0, k * 1.5), k=k, on=0.0)
            self.say(c, "deskk", 260, 1180, 32, CYAN, a=clamp(k))
            fl = e_out(prog(t, T["empty"] - 0.2, T["empty"] + 0.5))
            pot(c, 800, 1100, 0.8 * k, 0.0, min(1.0, k * 1.5), t=t)
            self.say(c, "roomk", 800, 1180, 32, GOLD, a=clamp(k))
            wk = e_io(prog(t, T["walked"], T["walked"] + 1.7))
            back = e_io(prog(t, T["how"] - 0.1, T["how"] + 0.9))
            px = lerp(300, 650, wk) if back <= 0 else lerp(650, 300, back)
            moving = (0.02 < wk < 0.98) or (0.02 < back < 0.98)
            sit = wk < 0.02 and back <= 0
            dsh = P(CYAN, 0.8 * clamp(k), stroke=5)
            dsh.setPathEffect(skia.DashPathEffect.Make([16, 12], -t * 30))
            c.drawLine(310, 1145, 660, 1145, dsh)
            person(c, px, 1100, 130, SHIRTS[1], t, "walk" if moving else ("shrug" if wk >= 0.98 else "stand"), face=-1 if back > 0 else 1,
                   a=clamp(k * 2))
            if fl > 0.01:
                c.save()
                c.translate(800, 780)
                c.rotate(-8)
                c.scale(fl, fl)
                c.drawRRect(rr(-110, -38, 220, 76, 12), P(WARN, 0.18))
                c.drawRRect(rr(-110, -38, 220, 76, 12), P(WARN, 0.95, stroke=7))
                self.say(c, "emptyl", 0, 16, 44, WARN)
                c.restore()
            self.q(c, t, T["how"], 540, 700, 170)
        elif ph == "cta":
            pot(c, 300, 1100, 0.9, 0.85, 1.0, t=t, steam=1.0)
            cam(c, 780, 905, 1.0, -1, 1.0, rec=1.0, t=t, legs=195)
            self._beam(c, 660, 905, 400, 780, 1070, 1.0)
            kf = e_back(prog(t, T["autofocus"] - 0.2, T["autofocus"] + 0.5))
            if kf > 0.01:
                for sx, sy, dx, dy in ((205, 810, 1, 1), (395, 810, -1, 1), (205, 1065, 1, -1), (395, 1065, -1, -1)):
                    c.drawLine(sx, sy, sx + 40 * dx * kf, sy, P(GOOD, 0.95, stroke=8))
                    c.drawLine(sx, sy, sx, sy + 40 * dy * kf, P(GOOD, 0.95, stroke=8))
        else:                                                              # closer
            km = e_back(prog(t, T["cong2"] - 0.1, T["cong2"] + 0.5))
            pot(c, 220, 1100, 0.72, 0.9, 1.0, t=t, steam=1.0)
            cam(c, 850, 930, 0.85, -1, 1.0, rec=1.0, t=t, legs=190)
            self._beam(c, 760, 930, 340, 880, 1070, 1.0)
            monitor(c, 540, 700, 340, 220, min(1.0, km * 1.5), k=km,
                    draw=lambda cc, w_, h_: pixel_pic(cc, 0, 0, 216, 24, 0.9, 1.0, frame=False))
            for dx, dy, ss, ph_ in ((-420, -120, 1.0, 0.0), (420, -160, 0.8, 1.7), (-400, 340, 0.7, 3.1), (430, 330, 0.9, 2.2)):
                star4(c, 540 + dx, 780 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_room(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 48), ("watch", T["watched"], GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("walkc", s("break1") + 0.1, CYAN, 46), ("emptyc", T["empty"] - 0.2, GOLD, 46), ("howc", T["how"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: wire (fix1, reveal)
    def _wire(self, c, t, tc, tp, tpc, tn, tpr, tsc, fan=True):
        """camera + pot -> numbers -> program -> screens, each stage popping at the given times."""
        k1 = e_back(prog(t, tc - 0.1, tc + 0.4))
        kp = e_back(prog(t, tp - 0.15, tp + 0.4))
        kpc = e_back(prog(t, tpc - 0.1, tpc + 0.4))
        kn = e_io(prog(t, tn - 0.2, tn + 0.8))
        kpr = e_back(prog(t, tpr - 0.1, tpr + 0.4))
        ks = e_back(prog(t, tsc - 0.1, tsc + 0.4))
        # stage 1: the pot and the camera
        pot(c, 130, 1000, 0.52 * kp, 0.8, min(1.0, kp * 1.5), t=t, steam=1.0)
        cam(c, 350, 840, 0.62 * k1, -1, min(1.0, k1 * 1.5), rec=1.0, t=t, legs=185)
        self._beam(c, 292, 840, 190, 740, 940, k1)
        # stage 2: the computer with numbers
        def scr_num(cc, w_, h_):
            digits(cc, -w_ / 2 + 8, -h_ / 2 + 6, w_ - 16, h_ - 12, t, a=0.95, size=20)
        monitor(c, 590, 830, 180, 130, min(1.0, kpc * 1.5), k=kpc, draw=scr_num, on=kpc)
        self.say(c, "pck", 590, 1000, 30, "#E2E8F0", a=clamp(kpc))
        self.say(c, "camk", 330, 1060, 30, "#E2E8F0", a=clamp(k1))
        # numbers flowing from the camera to the computer
        if kn > 0.01:
            for i in range(8):
                u = (t * 0.7 + i / 8.0) % 1.0
                xx = lerp(430, 500, u)
                text(c, "1" if i % 2 else "0", xx, 842 + 10 * math.sin(i * 2.0 + t * 6), 26, "#34D399", "Poppins-Bold", a=0.95 * kn * min(1.0, u * 4, (1 - u) * 4))
        # stage 3: the program window
        if kpr > 0.01:
            c.save()
            c.translate(880, 830)
            c.scale(kpr, kpr)
            window_frame(c, -110, -90, 220, 170, min(1.0, kpr * 1.5), self.L["prk"])
            pixel_pic(c, 0, 14, 100, 14, 0.8, min(1.0, kpr * 1.5), frame=False)
            c.restore()
            c.drawLine(690, 830, 760, 830, P("#34D399", 0.9 * clamp(kpr), stroke=6))
            poly(c, [(758, 814), (784, 830), (758, 846)], "#34D399", 0.9 * clamp(kpr))
        # stage 4: screens everywhere
        if fan:
            for i, (sx, sy, sw) in enumerate(((220, 1090, 150), (540, 1090, 150), (860, 1090, 150))):
                kk = e_back(prog(t, tsc + 0.15 * i - 0.1, tsc + 0.15 * i + 0.4))
                if kk > 0.01:
                    monitor(c, sx, sy, sw, 100, min(1.0, kk * 1.5), k=kk * 0.85,
                            draw=lambda cc, w_, h_: pixel_pic(cc, 0, 0, 96, 12, 0.8, 1.0, frame=False))
            if ks > 0.01:
                for sx in (220, 540, 860):
                    ddd = P(CYAN, 0.7 * clamp(ks), stroke=4)
                    ddd.setPathEffect(skia.DashPathEffect.Make([12, 10], -t * 40))
                    c.drawLine(880, 930, sx, 1000, ddd)

    def draw_wire(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        glass(c, 50, 600, 980, 600, r=28)
        if ph == "fix1":
            self._wire(c, t, T["camera"], T["potw"], T["computer"], T["numbers"], T["program"], T["screen"])
        else:
            self._wire(c, t, T["camera5"], T["pot5"], (T["camera5"] + T["program5"]) / 2, (T["camera5"] + T["program5"]) / 2 + 0.1,
                       T["program5"], T["screen5"])
        c.restore()
        self.foot(c)

    def ui_wire(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("pointc", s("fix1") + 0.1, CYAN, 48), ("numc", T["computer"] - 0.1, GOLD, 42), ("progc", T["program"] - 0.1, PINK, 42)],
                     s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 48), ("rv2", T["program5"] - 0.1, GOLD, 46), ("rv3", T["screen5"] - 0.1, PINK, 50)],
                     s("stat") - 0.1)
            self.badge("check", T["screen5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: tiny (break2, fix2)
    def draw_tiny(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break2":
            kt = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.5))
            size = lerp(150, 400, kt)
            pixel_pic(c, 330, 880, size, 16, 0.3, min(1.0, kt * 1.5))
            kd = e_back(prog(t, T["tiny"] - 0.1, T["tiny"] + 0.4))
            if kd > 0.01:
                self.say(c, "dots", 330, 1130, 40 * clamp(kd), GOLD, a=clamp(kd))
                c.drawLine(130, 640, 530, 640, P(GOLD, 0.9 * clamp(kd), stroke=5))
                for xx in (130, 530):
                    c.drawLine(xx, 628, xx, 652, P(GOLD, 0.9 * clamp(kd), stroke=5))
            # the dial: one minute, three refreshes
            kdial = e_back(prog(t, T["changed"] - 0.2, T["changed"] + 0.4))
            if kdial > 0.01:
                cx, cy, r = 790, 880, 150 * kdial
                c.drawCircle(cx, cy, r, P("#0F172A", 0.95))
                c.drawCircle(cx, cy, r, P("#CBD5E1", 0.9, stroke=6))
                for i in range(12):
                    an = math.radians(i * 30 - 90)
                    big = i % 4 == 0
                    c.drawLine(cx + math.cos(an) * r * (0.8 if big else 0.88), cy + math.sin(an) * r * (0.8 if big else 0.88),
                               cx + math.cos(an) * r * 0.95, cy + math.sin(an) * r * 0.95, P(GOLD if big else "#64748B", 0.95, stroke=6 if big else 3))
                sw = e_io(prog(t, T["three"] - 0.1, T["minute"] + 0.5))
                an = math.radians(sw * 360 - 90)
                c.drawLine(cx, cy, cx + math.cos(an) * r * 0.78, cy + math.sin(an) * r * 0.78, P("#F8FAFC", 1.0, stroke=7))
                c.drawCircle(cx, cy, 10, P("#F8FAFC", 1.0))
                for i in range(3):                                          # three refreshes at 0, 1/3, 2/3 of the minute
                    u = (i / 3.0)
                    if sw >= u + 0.0001 or (i == 0 and sw > 0.001):
                        px, py = cx + math.cos(math.radians(u * 360 - 90)) * r * 0.62, cy + math.sin(math.radians(u * 360 - 90)) * r * 0.62
                        c.drawCircle(px, py, 14, P(GOOD, 0.95))
                        self.say(c, "plus1", px, py + 8, 20, "#0B0B0B")
                flash = 0.0
                for u in (0.0, 1 / 3.0, 2 / 3.0):
                    d = abs(sw - u - 0.02)
                    flash = max(flash, clamp(1 - d * 14) * (1 if sw > 0.001 else 0))
                if flash > 0.01:
                    c.drawRect(R(130, 680, 400, 400), P("#FFFFFF", 0.35 * flash))
                self.say(c, "refr", cx, cy + r + 56, 30, GOOD, a=clamp(kdial))
        else:
            kin = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.45))
            lvl = 0.25 + 0.55 * e_io(prog(t, T["fills"] - 0.4, e("fix2") - 0.1))
            pot(c, 250, 1130, 0.78 * kin, lvl, min(1.0, kin * 1.5), t=t)
            self.say(c, "realk", 250, 1210, 30, GOLD, a=clamp(kin))
            kg = e_io(prog(t, T["grey2"] - 0.2, T["grey2"] + 0.6))
            pixel_pic(c, 760, 860, 400 * kin, 20, lvl, min(1.0, kin * 1.5))
            self.say(c, "greyk", 760, 1120, 30, CYAN, a=clamp(kin))
            if kg > 0.01:                                                    # the coffee turns grey
                c.drawLine(420, 880, lerp(420, 540, kg), 880, P("#E2E8F0", 0.9, stroke=8))
                poly(c, [(lerp(420, 540, kg) - 4, 862), (lerp(420, 540, kg) + 26, 880), (lerp(420, 540, kg) - 4, 898)], "#E2E8F0", 0.9 * clamp(kg * 3))
            ks = e_back(prog(t, T["slowly"] - 0.2, T["slowly"] + 0.4))
            if ks > 0.01:
                self.say(c, "slowl", 540, 650, 52 * ks, GOLD, a=clamp(ks))
        c.restore()
        self.foot(c)

    def ui_tiny(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("tinyc", s("break2") + 0.1, CYAN, 46), ("slowc", T["three"] - 0.3, WARN, 42)], s("fix2") - 0.1)
            self.badge("alert", T["minute"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["minute"], 1.0)
        else:
            self.seq([("finec", s("fix2") + 0.1, CYAN, 52), ("greyc", T["grey2"] - 0.2, GOLD, 46), ("fillc", T["fills"] - 0.2, GOOD, 46)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: web (break3, fix3)
    def _lab_net(self, c, t, a=1.0, fade=0.0, push=0.0):
        """The lab network: a dashed box with three computers; the picture sits on the left one."""
        c.save()
        c.drawRRect(rr(80, 700, 520, 440, 26), P("#0F172A", 0.55 * a))
        dsh = P(CYAN, 0.9 * a, stroke=5)
        dsh.setPathEffect(skia.DashPathEffect.Make([18, 12], -t * 20))
        c.drawRRect(rr(80, 700, 520, 440, 26), dsh)
        pts = ((190, 840), (390, 790), (330, 1000))
        for (x0, y0), (x1, y1) in ((pts[0], pts[1]), (pts[1], pts[2]), (pts[0], pts[2])):
            c.drawLine(x0, y0, x1, y1, P("#64748B", 0.9 * a, stroke=5))
        for i, (px, py) in enumerate(pts):
            monitor(c, px, py, 110, 76, a, k=0.8,
                    draw=(lambda cc, w_, h_: pixel_pic(cc, 0, 0, 74, 10, 0.5, 1.0 - 0.8 * fade, frame=False)) if i == 0 else None, on=1.0 if i == 0 else 0.0)
        self.say(c, "labk", 340, 678, 30, CYAN, a=a)
        c.restore()

    def draw_web(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break3":
            k = e_back(prog(t, s("break3") - 0.1, s("break3") + 0.45))
            fg = e_io(prog(t, T["forgotten"] - 0.3, T["forgotten"] + 0.9))
            self._lab_net(c, t, min(1.0, k * 1.5), fade=fg)
            globe(c, 830, 900, 140 * k, min(1.0, k * 1.5), 0.0, t)
            kw = e_back(prog(t, T["network"] - 0.2, T["network"] + 0.4))
            if kw > 0.01:                                                    # a wall stops the picture
                c.drawRRect(rr(618, 740 * 1.0, 22, 360 * kw, 8), P(WARN, 0.95))
                xmark(c, 629, 1080 - 320 * 0 - 180, clamp(kw), 1.0, size=20, lw=8)
            if fg > 0.01:
                c.save()
                c.translate(340, 880)
                c.rotate(-10)
                c.scale(clamp(fg * 1.2), clamp(fg * 1.2))
                self.say(c, "forg", 0, 0, 58, WARN, a=clamp(fg * 1.5))
                c.restore()
        else:
            kin = e_back(prog(t, s("fix3") - 0.1, s("fix3") + 0.4))
            self._lab_net(c, t, min(1.0, kin * 1.5))
            kc = e_back(prog(t, T["colleagues"] - 0.2, T["colleagues"] + 0.4))
            push = e_io(prog(t, T["web"] - 0.5, T["web"] + 0.6))
            if kc > 0.01:
                person(c, 150, 1186, 120, SHIRTS[0], t, "walk" if 0.02 < push < 0.98 else "stand", face=1, a=clamp(kc * 2))
                person(c, 250, 1186, 120, SHIRTS[1], t, "walk" if 0.02 < push < 0.98 else "stand", face=1, a=clamp(kc * 2))
            lit = e_out(prog(t, T["web"], T["anyone"] + 0.6))
            globe(c, 830, 900, 140, 1.0, lit, t)
            # the picture travels out of the lab to the globe
            if push > 0.01:
                xx = lerp(190, 790, push)
                yy = lerp(840, 880, push) - 40 * math.sin(push * 3.14)
                pixel_pic(c, xx, yy, 84, 10, 0.5, 1.0)
            self.say(c, "webk", 830, 1090, 34, GOLD, a=clamp(lit * 2))
            for i, (sx, sy) in enumerate(((760, 700), (900, 720), (990, 1000), (700, 1090), (960, 1110))):
                kk = e_back(prog(t, T["anyone"] + 0.12 * i - 0.1, T["anyone"] + 0.12 * i + 0.4))
                if kk > 0.01:
                    monitor(c, sx, sy, 70, 48, min(1.0, kk * 1.5), k=kk * 0.7,
                            draw=lambda cc, w_, h_: pixel_pic(cc, 0, 0, 44, 8, 0.6, 1.0, frame=False))
        c.restore()
        self.foot(c)

    def ui_web(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("netc", s("break3") + 0.1, CYAN, 42), ("forgc", T["forgotten"] - 0.2, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["forgotten"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["forgotten"], 1.0)
        else:
            self.seq([("webc", s("fix3") + 0.1, CYAN, 46), ("anyc", T["anyone"] - 0.2, GOLD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: sold (break4, fix4)
    def draw_sold(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break4":
            k = e_back(prog(t, s("break4") - 0.1, s("break4") + 0.45))
            n_ = 10
            ky = prog(t, s("break4") + 0.2, T["ten"] + 0.9)
            for i in range(n_):
                x = 130 + i * 90
                kk = clamp(ky * n_ - i)
                c.drawRRect(rr(x - 36, 620, 72, 70, 12), P("#1E293B", 0.95 * clamp(k)))
                c.drawRRect(rr(x - 36, 620, 72, 70, 12), P("#64748B", 0.9 * clamp(k), stroke=3))
                if kk > 0:
                    c.drawRRect(rr(x - 30, 626, 60, 58, 9), P(GOLD, 0.95 * kk))
                    check_mark(c, x, 656, e_back(kk), 1.0, size=14, lw=7)
            self.say(c, "yrs", 540, 740, 36, GOLD, a=clamp(ky * 3))
            off = e_io(prog(t, T["switched"] - 0.1, T["switched"] + 0.5))
            cam(c, 540, 930, 1.35 * k, 1, min(1.0, k * 1.5), rec=1.0 - off, t=t, dark=off, legs=190)
            self._beam(c, 540 + 106 * 1.35, 930, 960, 840, 1020, 1.0 - off, a=1.0 - off)
            if off > 0.01:
                c.save()
                c.translate(280, 760)
                c.rotate(-8)
                c.scale(clamp(off * 1.2), clamp(off * 1.2))
                c.drawRRect(rr(-110, -40, 220, 80, 14), P(WARN, 0.2))
                c.drawRRect(rr(-110, -40, 220, 80, 14), P(WARN, 0.95, stroke=8))
                self.say(c, "offl", 0, 18, 50, WARN)
                c.restore()
                c.drawRect(R(0, 600, W, 650), P("#000000", 0.35 * off))
        else:
            kin = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.4))
            ks = e_back(prog(t, T["sold"] - 0.2, T["sold"] + 0.4))
            kb = e_io(prog(t, T["bought"] - 0.3, T["bought"] + 0.8))
            # auction block on the left with the machine; a hammer hits at "sold"
            mx = lerp(250, 790, kb)
            pot(c, mx, 1110, 0.62 * kin, 0.7, min(1.0, kin * 1.5), t=t)
            c.drawRRect(rr(120, 1112, 260, 40, 10), P("#92400E", clamp(kin * 2) * (1 - kb)))
            hit = prog(t, T["sold"] - 0.25, T["sold"])
            c.save()
            c.translate(300, 800)
            c.rotate(lerp(-50, 8, e_in(hit)) if hit < 1 else lerp(8, -30, e_out(prog(t, T["sold"] + 0.05, T["sold"] + 0.5))))
            c.drawRRect(rr(-14, -16, 28, 130, 8), P("#B45309", clamp(ks * 2)))
            c.drawRRect(rr(-70, -64, 140, 56, 12), P("#78350F", clamp(ks * 2)))
            c.restore()
            if ks > 0.01:
                c.save()
                c.translate(300, 700)
                c.rotate(-8)
                c.scale(ks, ks)
                c.drawRRect(rr(-120, -42, 240, 84, 14), P(GOOD, 0.2))
                c.drawRRect(rr(-120, -42, 240, 84, 14), P(GOOD, 0.95, stroke=8))
                self.say(c, "soldl", 0, 18, 52, GOOD)
                c.restore()
            kn = e_back(prog(t, T["bought"] - 0.3, T["bought"] + 0.4))
            if kn > 0.01:                                                    # the German news website
                c.save()
                c.translate(790, 820)
                c.scale(kn, kn)
                window_frame(c, -200, -170, 400, 340, min(1.0, kn * 1.5), self.L["news"], bar="#1E293B")
                for i, col in enumerate(("#0B0B0B", "#DD0000", "#FFCE00")):
                    c.drawRect(R(-200 + 14, -120 + i * 12, 372, 12), P(col, 0.95))
                c.drawRRect(rr(-176, -60, 120, 70, 8), P("#334155", 0.9))
                c.drawRRect(rr(-176, 24, 340, 12, 6), P("#64748B", 0.9))
                c.drawRRect(rr(-176, 48, 300, 12, 6), P("#475569", 0.9))
                c.drawRRect(rr(-176, 72, 320, 12, 6), P("#475569", 0.9))
                c.restore()
            ke = e_back(prog(t, T["ebay"] - 0.2, T["ebay"] + 0.4)) * (1 - kn)
            if ke > 0.01:
                self.say(c, "bid", 300, 1230, 40 * ke, GOLD, a=clamp(ke))
        c.restore()
        self.foot(c)

    def ui_sold(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("tenc", s("break4") + 0.1, CYAN, 50), ("offc", T["switched"] - 0.2, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["switched"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["switched"], 1.0)
        else:
            self.seq([("soldc", s("fix4") + 0.1, CYAN, 46), ("newsc", T["bought"] - 0.3, GOLD, 44)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        k0 = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        cols_, rows_ = 6, 4
        for j in range(rows_):
            for i in range(cols_):
                idx = j * cols_ + i
                on = prog(t, s("stat") + 0.3 + idx * 0.06, s("stat") + 0.6 + idx * 0.06)
                tick = (math.sin(t * 5 + idx * 1.7) > 0.2) * 1.0
                x, y = 140 + i * 160, 680 + j * 130
                monitor(c, x, y, 90, 62, min(1.0, k0 * 1.5), k=0.85 * k0, on=on,
                        draw=lambda cc, w_, h_: pixel_pic(cc, 0, 0, 58, 8, 0.6, 1.0, frame=False))
                if on > 0.5 and tick:
                    add_glow(c, x, y, 70, GOLD, 0.35)
        kp = e_back(prog(t, T["s2"] - 0.2, T["s2"] + 0.5))
        if kp > 0.01:                                                        # a price tag swings in
            c.save()
            c.translate(540, 1170)
            c.rotate(math.sin(t * 5) * 4 * (1 - prog(t, T["s2"] + 0.5, T["s2"] + 2.0)))
            c.scale(kp, kp)
            c.drawRRect(rr(-190, -48, 380, 96, 20), P("#1E293B", 0.95))
            c.drawRRect(rr(-190, -48, 380, 96, 20), P(GOLD, 0.95, stroke=6))
            pot(c, -120, 34, 0.17, 0.8, 1.0, t=t, shell=False)
            self.say(c, "soldl", 40, 20, 50, GOLD)
            c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        for i, x in enumerate((220, 540, 860)):
            kk = e_back(prog(t, T["one"] - 0.2 + 0.12 * i, T["one"] + 0.4 + 0.12 * i))
            monitor(c, x, 780, 200, 140, min(1.0, k * 1.5), k=k * (0.9 + 0.1 * kk),
                    draw=lambda cc, w_, h_: pixel_pic(cc, 0, 0, 132, 14, 0.9, 1.0, frame=False))
            person(c, x - 40, 1170, 170, SHIRTS[i % 3], t, "stand", face=1, a=clamp(kk * 2))
            kc = e_back(prog(t, T["cupw"] - 0.2 + 0.1 * i, T["cupw"] + 0.35 + 0.1 * i))
            cup(c, x + 60, 1160, 1.2 * kc, clamp(kc * 2), 0.0, x_mark=e_back(prog(t, T["coffee2"] - 0.1 + 0.1 * i, T["coffee2"] + 0.3 + 0.1 * i)))
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["cupw"] - 0.2, GOOD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["webcams"], sfx.pop(5), -6), (T["watched"], sfx.snap(6), -6),
              (T["watched"] + 0.1, sfx.sparkle(0.8, 8, 7), -10), (T["coffee"], sfx.pop(8), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["walked"], sfx.pop(25), -6), (T["walked"] + 0.2, sfx.tick(), -10),
               (T["walked"] + 0.7, sfx.tick(), -10), (T["walked"] + 1.2, sfx.tick(), -10), (T["empty"], sfx.thunk(26), -6),
               (T["how"], sfx.womp(), -10), (T["how"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["camera"], sfx.pop(31), -6), (T["potw"], sfx.pop(32), -6),
               (T["computer"], sfx.pop(33), -6), (T["numbers"], sfx.hiss(0.6, 34), -14), (T["program"], sfx.pop(35), -6),
               (T["screen"], sfx.pop(36), -6), (T["screen"] + 0.15, sfx.pop(37), -8), (T["screen"] + 0.3, sfx.pop(38), -8),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["tiny"], sfx.pop(41), -6), (T["changed"], sfx.pop(42), -6),
               (T["three"], sfx.tick(), -8), (T["three"] + 0.4, sfx.tick(), -8), (T["minute"], sfx.tick(), -8),
               (T["minute"] + 0.1, sfx.womp(), -10), (T["minute"] + 0.4, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["fine"], sfx.pop(46), -6), (T["grey2"], sfx.pop(47), -6),
               (T["fills"], sfx.hiss(0.8, 48), -16), (T["slowly"], sfx.pop(49), -6), (T["fix2end"], sfx.ding(), -8),
               (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["stayed"], sfx.pop(51), -6), (T["network"], sfx.thunk(52), -6),
               (T["forgotten"], sfx.womp(), -10), (T["forgotten"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["colleagues"], sfx.pop(55), -6), (T["web"], sfx.whoosh(0.6, False, 56), -10),
               (T["web"] + 0.5, sfx.sparkle(0.9, 12, 57), -9)]
        ev += [(T["anyone"] + 0.12 * i, sfx.pop(58 + i), -9) for i in range(5)]
        ev += [(T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6)]
        ev += [(s("break4") + 0.2 + 0.1 * i, sfx.tick(), -14) for i in range(10)]
        ev += [(T["switched"], sfx.thunk(61), -4), (T["switched"] + 0.05, sfx.womp(), -10), (T["switched"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["sold"] - 0.05, sfx.thunk(65), -3), (T["sold"], sfx.pop(66), -4),
               (T["ebay"], sfx.pop(67), -6), (T["bought"], sfx.whoosh(0.6, False, 68), -10), (T["bought"] + 0.4, sfx.pop(69), -4),
               (T["bought"] + 0.45, sfx.sparkle(0.8, 8, 70), -10), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["autofocus"], sfx.pop(94), -6)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["camera5"], sfx.pop(96), -6), (T["pot5"], sfx.pop(97), -6),
               (T["program5"], sfx.pop(98), -6), (T["screen5"], sfx.pop(99), -4), (T["screen5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(s("stat") + 0.3 + 0.06 * i, sfx.tick(), -16) for i in range(0, 24, 2)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["one"], sfx.pop(105), -6), (T["cupw"], sfx.pop(106), -6),
               (T["coffee2"], sfx.thunk(107), -4), (T["coffee2"] + 0.05, sfx.womp(), -10), (T["coffee2"] + 0.3, sfx.ding(), -8)]
        return ev


NAME = "webcam"
EPISODE = Webcam
