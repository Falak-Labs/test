"""Episode 196 - the barcode (STYLE v4, look 3).  A barcode never holds the price: the stripes hold a product number and the
shop's computer looks it up; the scanner reads red light bounced back by the white gaps (black bars swallow it); every bar and gap is
one to four steps of one basic width (a module); the last digit is a check digit, so a smudged read is caught and scanned again.
A made-up pack, made-up numbers, no brand, no shop, no person named.

Sources (checked Dec 13 2026): Wasp Barcode "How barcode scanners work" (the sensor "detects the reflected light"; the scanned
number goes to "a computer software system holding a database of the maker, cost, and quantity"; "The last number is called a check
digit which enables the scanner to determine if the barcode was scanned correctly or not."); Wikipedia "Barcode" / "Universal
Product Code" (bars and spaces 1 to 4 modules wide); History.com "June 26, 1974" (the first UPC scan at a supermarket till, a pack
of chewing gum; the 1952 patent).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from doorcloser import walker
from shampoo import star4
from shelflabel import monitor, store_bg

L_CODES = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"]
DIGITS = "012345678905"


def upc_bits(code=DIGITS):
    """The 95 modules of a UPC-A code (1 = bar)."""
    bits = "101"
    for d in code[:6]:
        bits += L_CODES[int(d)]
    bits += "01010"
    for d in code[6:]:
        bits += "".join("0" if ch == "1" else "1" for ch in L_CODES[int(d)])
    bits += "101"
    return bits


BITS = upc_bits()


def runs(bits=BITS):
    """(start module, width, is_bar) for every bar and gap."""
    out, i = [], 0
    while i < len(bits):
        j = i
        while j < len(bits) and bits[j] == bits[i]:
            j += 1
        out.append((i, j - i, bits[i] == "1"))
        i = j
    return out


def barcode(c, x, y, w, h, a, digits=True, smudge=0.0, hi_last=0.0, reveal=1.0, bad=None):
    """A UPC-A barcode on a white label, (x, y) = the middle of the bars, w = width of the 95 modules."""
    if a <= 0.01 or w <= 1:
        return
    m = w / 95.0
    x0 = x - w / 2
    pad = 9 * m
    c.drawRRect(rr(x0 - pad, y - h / 2 - pad, w + 2 * pad, h + 2 * pad + (h * 0.32 if digits else 0), 12), P("#FFFFFF", a))
    nshow = int(95 * clamp(reveal))
    for i, ch in enumerate(BITS[:nshow]):
        if ch == "1":
            long_ = i < 3 or 45 <= i < 50 or i >= 92
            c.drawRect(R(x0 + i * m, y - h / 2, m + 0.4, h + (h * 0.12 if long_ else 0)), P("#0B0F1A", a))
    if digits and reveal > 0.99:
        ds = DIGITS if bad is None else bad
        size = h * 0.2
        for k, ch in enumerate(ds):
            if k == 0:
                xx = x0 - 5 * m
            elif k == 11:
                xx = x0 + 100 * m
            elif k < 6:
                xx = x0 + (3 + 7 * (k - 1) + 3.5) * m
            else:
                xx = x0 + (50 + 7 * (k - 6) + 3.5) * m
            col = "#0B0F1A"
            if k == 11 and hi_last > 0.02:
                c.drawCircle(xx, y + h / 2 + size * 0.75, size * 0.9 * hi_last, P(GOLD, a))
            if bad is not None and ch != DIGITS[k]:
                col = RL
            text(c, ch, xx, y + h / 2 + size * 1.15, size, col, "Poppins-Bold", a=a)
    if smudge > 0.02:
        sx = x0 + 60 * m
        for k in range(5):
            c.drawCircle(sx + 8 * m * math.sin(k * 2.1), y + h * (0.1 + 0.12 * math.cos(k)), (6 + 2 * k % 3) * m * smudge,
                         P("#6B4F3A", 0.75 * a * smudge))


def gum_pack(c, x, y, s, a, code=True, scan=0.0, t=0.0):
    """A plain chewing-gum pack (no brand), (x, y) = its middle, 520 x 260 at s = 1, with a barcode on its face."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-266, -126, 532, 262, 26), P("#000000", 0.3 * a, blur=12))
    c.drawRRect(rr(-260, -130, 520, 260, 24), lin_paint(0, -130, 0, 130, ["#34D399", "#059669"], None, a))
    c.drawRRect(rr(-260, -130, 520, 260, 24), P(INK9, 0.8 * a, stroke=5))
    for i in range(5):
        c.drawRRect(rr(-235 + 36 * i, -100, 26, 200, 10), P("#A7F3D0", 0.55 * a))
    if code:
        barcode(c, 95, -15, 230, 120, a, digits=True)
    if scan > 0.02:
        yy = -15 + 50 * math.sin(t * 5)
        c.drawLine(-30, yy, 220, yy, P(RL, 0.9 * a * scan, stroke=6))
        add_glow(c, 95, yy, 140, RL, 0.35 * a * scan)
    c.restore()


def scanner(c, x, y, s, a, beam=0.0, t=0.0):
    """A counter scanner window seen from the front (a box with a red slot)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-200, -60, 400, 120, 20), P("#334155", a))
    c.drawRRect(rr(-160, -30, 320, 46, 12), P("#111827", a))
    if beam > 0.02:
        c.drawRRect(rr(-160, -30, 320, 46, 12), P(RL, 0.35 * a * beam))
        for k in range(3):
            an = -0.5 + 0.5 * k + 0.25 * math.sin(t * 6 + k)
            c.drawLine(0, -8, 300 * math.sin(an), -260, P(RL, 0.55 * a * beam, stroke=4))
    c.restore()


def wave(c, x0, y, w, h, a, upto=1.0, col=CYAN):
    """The light the sensor sees: high on a white gap, low on a black bar."""
    m = w / 95.0
    pth = skia.Path()
    started = False
    n = int(95 * clamp(upto))
    for i, ch in enumerate(BITS[:n]):
        yy = y - (h if ch == "0" else 0)
        if not started:
            pth.moveTo(x0, yy)
            started = True
        else:
            pth.lineTo(x0 + i * m, yy)
        pth.lineTo(x0 + (i + 1) * m, yy)
    if started:
        c.drawPath(pth, P(col, a, stroke=5))


def contacts(c, x, y, s, a, hi=0.0):
    """A phone showing a list of names (the everyday look-up)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-110, -200, 220, 400, 30), P("#0B1220", a))
    c.drawRRect(rr(-110, -200, 220, 400, 30), P("#94A3B8", a, stroke=5))
    for i in range(5):
        yy = -150 + 70 * i
        on = i == 2
        if on and hi > 0.02:
            c.drawRRect(rr(-96, yy - 26, 192, 52, 10), P(GOLD, 0.9 * a * hi))
        c.drawCircle(-66, yy, 18, P("#60A5FA" if i % 2 else "#F472B6", a))
        c.drawRRect(rr(-38, yy - 8, 110 - 14 * (i % 3), 16, 8), P("#E2E8F0", a))
    c.restore()


def price_list(c, x, y, s, a, hi=0.0):
    """The shop computer's list: number -> price."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-200, -150, 400, 300, 22), P("#111827", a))
    c.drawRRect(rr(-180, -130, 360, 260, 12), P("#1D4ED8", a))
    rows = [("...8890", "3.20"), ("...6789", "1.25"), ("...4417", "0.99")]
    for i, (n, p) in enumerate(rows):
        yy = -70 + 80 * i
        if i == 1 and hi > 0.02:
            c.drawRRect(rr(-170, yy - 34, 340, 60, 10), P(GOLD, 0.9 * a * hi))
        text(c, n, -60, yy + 12, 34, "#F8FAFC" if not (i == 1 and hi > 0.5) else "#0B1220", "Poppins-Bold", a=a)
        text(c, p, 110, yy + 12, 38, "#F8FAFC" if not (i == 1 and hi > 0.5) else "#0B1220", "Poppins-Black", a=a)
    c.restore()


def beep(c, x, y, k, a, t):
    if k <= 0.02:
        return
    for i in range(3):
        r = 30 + 26 * i + 10 * math.sin(t * 8)
        c.drawArc(R(x - r, y - r, 2 * r, 2 * r), -40, 80, False, P(GOLD, a * k * (1 - 0.25 * i), stroke=7))


def slide_doors(c, x, y, s, a, open_=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRect(R(-260, -320, 520, 40), P("#475569", a))
    c.drawRect(R(-250, -280, 500, 400), P("#0F172A", a))
    for sg in (-1, 1):
        dx = sg * (125 + 230 * clamp(open_))
        c.drawRect(R(dx - 122, -280, 244, 400), P("#BAE6FD", 0.55 * a))
        c.drawRect(R(dx - 122, -280, 244, 400), P("#E2E8F0", a, stroke=8))
    c.restore()


class Barcode(Build4):
    BUILD_NO = 196
    SEED = 1960
    TITLE = {"en": "BARCODE", "ar_sa": "الباركود"}
    COVER_T = ("closer", 0.55)
    ANCH = {"hook": ["BARCODE", "PRICE", "BUY"], "break1": ["TILL", "CHARGE"],
            "fix1": ["STRIPES", "NUMBER", "COMPUTER", "CONTACTS"], "break2": ["INK", "DIGITS"],
            "fix2": ["RED", "WHITE", "BLACK", "BLINKS"], "break3": ["THICK", "THIN", "ALIKE"],
            "fix3": ["FOUR", "WIDTH", "RULER"], "break4": ["SMUDGE", "DIGIT", "WRONG"],
            "fix4": ["CHECK", "SUM", "BEEPS"], "cta": ["DOOR", "ITSELF"],
            "reveal": ["NAME", "COMPUTER", "CHANGE"], "stat": ["FIRST", "GUM", "JUNE"],
            "tag": ["ITEM", "BARCODE", "HAND"]}
    KEYS = {"ar_sa": {
        ("hook", "BARCODE"): "الباركود", ("hook", "PRICE"): "سعرها", ("hook", "BUY"): "ابدا",
        ("break1", "TILL"): "الكاشير", ("break1", "CHARGE"): "يحاسبك",
        ("fix1", "STRIPES"): "الخطوط", ("fix1", "NUMBER"): "رقم", ("fix1", "COMPUTER"): "الكمبيوتر", ("fix1", "CONTACTS"): "جوالك",
        ("break2", "INK"): "الحبر", ("break2", "DIGITS"): "ارقام",
        ("fix2", "RED"): "احمر", ("fix2", "WHITE"): "الابيض", ("fix2", "BLACK"): "الاسود", ("fix2", "BLINKS"): "الرمش",
        ("break3", "THICK"): "عريض", ("break3", "THIN"): "رفيعين", ("break3", "ALIKE"): "يتشابهون",
        ("fix3", "FOUR"): "لاربع", ("fix3", "WIDTH"): "ثابته", ("fix3", "RULER"): "المسطره",
        ("break4", "SMUDGE"): "الوسخ", ("break4", "DIGIT"): "يقلب", ("break4", "WRONG"): "غلط",
        ("fix4", "CHECK"): "التحقق", ("fix4", "SUM"): "حسبه", ("fix4", "BEEPS"): "ثانيه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "DOOR"): "باب", ("cta", "ITSELF"): "لحاله",
        ("reveal", "NAME"): "اسم", ("reveal", "COMPUTER"): "الكمبيوتر", ("reveal", "CHANGE"): "يتغير",
        ("stat", "FIRST"): "اول", ("stat", "GUM"): "علك", ("stat", "JUNE"): "سبعين",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "ITEM"): "الغرض", ("tag", "BARCODE"): "باركود", ("tag", "HAND"): "يدك"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 2)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 1)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 1)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 1)], "reveal": [("rv1", None), ("rv2", 1)],
           "tag": [("tag1", None), ("tag2", 2)]}
    EMPH = {"en": ["BARCODE", "PRICE", "TILL", "CHARGE", "STRIPES", "NUMBER", "COMPUTER", "CONTACTS", "INK", "DIGITS", "RED",
                   "WHITE", "BLACK", "BLINKS", "THICK", "THIN", "FOUR", "WIDTH", "RULER", "SMUDGE", "WRONG", "CHECK", "SUM",
                   "BEEPS", "FOLLOW", "DOOR", "NAME", "TAG", "CHANGE", "FIRST", "GUM", "1974", "CONGRATS", "YOURSELF", "HAND"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الباركود", "سعرها", "الكاشير", "الخطوط", "رقم", "الكمبيوتر", "الحبر",
                                                    "أحمر", "الأبيض", "الأسود", "عريض", "رفيعين", "المسطرة", "الوسخ", "غلط",
                                                    "التحقق", "حسبة", "تابعنا", "باب", "اسم", "السعر", "علك", "ومبروك",
                                                    "بنفسك", "يدك"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the shop door that opens by itself"),
                   "stat": [("1974", "FIRST SCAN AT A REAL SHOP TILL"), ("1 PACK", "OF GUM WAS THE FIRST ITEM")],
                   "L": {"name": "BARCODE", "hookc": "NO PRICE IN THE STRIPES", "c_b1": "SO HOW DOES THE TILL KNOW?",
                         "c_f1": "THE STRIPES = A NUMBER", "c_f1b": "THE COMPUTER LOOKS IT UP",
                         "c_b2": "A COMPUTER CAN'T READ INK", "c_f2": "RED LIGHT ACROSS THE STRIPES", "c_f2b": "WHITE BOUNCES, BLACK SWALLOWS",
                         "c_b3": "THICK OR TWO THIN?", "c_f3": "ONE BASIC WIDTH", "c_f3b": "1 TO 4 STEPS WIDE",
                         "c_b4": "A SMUDGE CHANGES A DIGIT", "c_f4": "THE LAST DIGIT CHECKS", "c_f4b": "WRONG SUM = SCAN AGAIN",
                         "rv1": "THE BARCODE IS A NAME TAG", "rv2": "THE PRICE LIVES IN THE COMPUTER",
                         "tag1": "NO BARCODE ON THIS ONE", "tag2": "THE ONE IN YOUR HAND", "u_price": "PRICE?",
                         "u_num": "PRODUCT NUMBER", "u_list": "PRICE LIST", "u_sensor": "SENSOR", "u_same": "SAME?",
                         "u_check": "CHECK DIGIT", "u_ok": "MATCH", "u_bad": "NO MATCH", "u_wrong": "WRONG PRICE",
                         "u_none": "NO BARCODE"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: باب المحل اللي يفتح لحاله"),
                      "stat": [("1974", "أول قراية في محل حقيقي"), ("علبة علك", "أول غرض انقرا")],
                      "L": {"name": "الباركود", "hookc": "ما فيه سعر في الخطوط", "c_b1": "كيف الكاشير يعرف؟",
                            "c_f1": "الخطوط = رقم المنتج", "c_f1b": "الكمبيوتر يدور السعر",
                            "c_b2": "الكمبيوتر ما يقرا الحبر", "c_f2": "ضوء أحمر على الخطوط", "c_f2b": "الأبيض يرجع والأسود يبلع",
                            "c_b3": "عريض ولا رفيعين؟", "c_f3": "عرض واحد ثابت", "c_f3b": "من خطوة لأربع",
                            "c_b4": "الوسخ يقلب الرقم", "c_f4": "آخر رقم للتحقق", "c_f4b": "ما ضبطت؟ مرة ثانية",
                            "rv1": "الباركود مجرد اسم", "rv2": "السعر في الكمبيوتر",
                            "tag1": "ما له باركود", "tag2": "دايم اللي في يدك", "u_price": "السعر؟",
                            "u_num": "رقم المنتج", "u_list": "قائمة الأسعار", "u_sensor": "حساس", "u_same": "نفسها؟",
                            "u_check": "رقم التحقق", "u_ok": "ضبطت", "u_bad": "ما ضبطت", "u_wrong": "سعر غلط",
                            "u_none": "بدون باركود"}}}

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            store_bg(c, a)
            k = clamp(e_back(prog(t, 0.0, 0.6)))
            gum_pack(c, 540, 820, 1.6 * k, a)
            kp = self.kk(t, "hook", 1)
            if kp > 0.02:
                self.pill(c, "u_price", 300, 1060, GOLD, kp, a, w=220)
                self.xmark_at(c, 470, 1060, 40, self.kk(t, "hook", 2), a)
        elif ph == "closer":
            store_bg(c, a)
            scanner(c, 540, 1130, 1.2, a, beam=1.0, t=t)
            gum_pack(c, 540, 820, 1.65, a, scan=1.0, t=t)
            for dx, dy, ss_, p_ in ((-400, -230, 0.9, 0.0), (400, -220, 0.8, 1.7)):
                star4(c, 540 + dx, 820 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            store_bg(c, a)
            c.save()
            c.translate(300, 860)
            c.rotate(-8 + 3 * math.sin(t * 2))
            c.drawRRect(rr(-190, -120, 380, 240, 22), P("#FDE68A", a))
            c.drawCircle(-160, -90, 12, P("#0B1220", a))
            barcode(c, 20, -10, 260, 120, a, digits=False)
            c.restore()
            kc = self.kk(t, "reveal", 1)
            arrow(c, 500, 860, 600, 860, GOLD, a * kc, w=8, head=22)
            price_list(c, 800, 860, 0.85, a * kc, hi=self.kk(t, "reveal", 1))
            kch = self.kk(t, "reveal", 2)
            if kch > 0.02:
                text(c, "0.99", 800, 1110, 70, GL, "Poppins-Black", a=a * kch)
        elif ph == "break1":
            store_bg(c, a)
            c.drawRect(R(50, 1000, 980, 200), P("#475569", a))
            scanner(c, 540, 1060, 1.1, a, beam=0.0)
            gum_pack(c, 540, 830, 1.0, a)
            monitor(c, 880, 760, 0.8, a * self.kk(t, "break1", 0), price="?", typed=1.0)
            if self.kk(t, "break1", 1) > 0.02:
                self.q(c, t, self.at("break1", 1), 200, 760, 130)
        elif ph == "fix1":
            store_bg(c, a)
            barcode(c, 290, 700, 330, 120, a, digits=True)
            kn = self.kk(t, "fix1", 1)
            self.pill(c, "u_num", 290, 870, CYAN, kn, a, w=300)
            kc = self.kk(t, "fix1", 2)
            arrow(c, 470, 720, 600, 760, GOLD, a * kc, w=8, head=22)
            price_list(c, 800, 790, 0.85, a * kc, hi=kc)
            kk = self.kk(t, "fix1", 3)
            contacts(c, 290, 1040, 0.55, a * kk, hi=kk)
            if kk > 0.02:
                text(c, "=", 470, 1060, 80, GOLD, "Poppins-Black", a=a * kk)
                price_list(c, 760, 1050, 0.55, a * kk, hi=kk)
        elif ph == "break2":
            store_bg(c, a)
            barcode(c, 540, 800, 520, 220, a, digits=False)
            monitor(c, 540, 1080, 0.6, a, price="", typed=1.0)
            if self.kk(t, "break2", 1) > 0.02:
                self.q(c, t, self.at("break2", 1), 540, 1100, 120)
        elif ph == "fix2":
            store_bg(c, a)
            bx, bw = 540, 760
            barcode(c, bx, 760, bw, 200, a, digits=False)
            kr = self.kk(t, "fix2", 0)
            sweep = self.u(t, "fix2", 0, 3, 0.8)
            if kr > 0.02:
                xx = bx - bw / 2 + bw * sweep
                c.drawLine(bx - bw / 2 - 20, 760, xx, 760, P(RL, 0.85 * a * kr, stroke=8))
                add_glow(c, xx, 760, 60, RL, 0.6 * a * kr)
                m = bw / 95.0
                idx = int(clamp(sweep) * 94)
                if BITS[idx] == "0" and self.kk(t, "fix2", 1) > 0.5:
                    arrow(c, xx, 740, xx, 640, "#FFFFFF", a * kr, w=6, head=16)
            kw = self.kk(t, "fix2", 1)
            wave(c, bx - bw / 2, 1060, bw, 90, a * kw, upto=sweep)
            self.pill(c, "u_sensor", 540, 1130, CYAN, self.kk(t, "fix2", 3), a, w=200)
        elif ph == "break3":
            store_bg(c, a)
            kt = self.kk(t, "break3", 0)
            c.drawRRect(rr(140, 660, 320, 360, 18), P("#FFFFFF", a))
            c.drawRect(R(240, 690, 120 * kt, 300), P("#0B0F1A", a))
            c.drawRRect(rr(620, 660, 320, 360, 18), P("#FFFFFF", a))
            kn = self.kk(t, "break3", 1)
            for dx in (0, 80):
                c.drawRect(R(700 + dx, 690, 40 * kn, 300), P("#0B0F1A", a))
            ka = self.kk(t, "break3", 2)
            self.pill(c, "u_same", 540, 1100, WARN, ka, a, w=200)
        elif ph == "fix3":
            store_bg(c, a)
            kf = self.kk(t, "fix3", 0)
            m = 60
            x0 = 540 - 5.5 * m
            c.drawRRect(rr(x0 - 30, 650, 11 * m + 60, 350, 18), P("#FFFFFF", a))
            xs = x0
            for w_, bar in ((1, True), (2, False), (3, True), (1, False), (4, True)):
                if bar:
                    c.drawRect(R(xs, 680, w_ * m * (0.4 + 0.6 * kf), 260), P("#0B0F1A", a))
                if kf > 0.5:
                    text(c, str(w_), xs + w_ * m / 2, 975 if bar else 975, 34, CYAN if bar else GOLD, "Poppins-Black", a=a * kf)
                xs += w_ * m
            kr = self.kk(t, "fix3", 2)
            if kr > 0.02:
                c.drawRect(R(x0, 1040, 11 * m, 70), P("#FBBF24", a * kr))
                for i in range(12):
                    c.drawLine(x0 + i * m, 1040, x0 + i * m, 1040 + (40 if i % 2 == 0 else 25), P("#0B1220", a * kr, stroke=4))
        elif ph == "break4":
            store_bg(c, a)
            kd = self.kk(t, "break4", 1)
            barcode(c, 540, 780, 640, 200, a, digits=True, smudge=self.kk(t, "break4", 0),
                    bad=("012345678805" if kd > 0.5 else None))
            self.pill(c, "u_wrong", 540, 1120, WARN, self.kk(t, "break4", 2), a, w=260)
        elif ph == "fix4":
            store_bg(c, a)
            kc = self.kk(t, "fix4", 0)
            barcode(c, 540, 760, 640, 200, a, digits=True, hi_last=kc)
            self.pill(c, "u_check", 820, 1030, GOLD, kc, a, w=240)
            ks = self.kk(t, "fix4", 1)
            if ks > 0.02:
                bad = (t % 2.0) < 1.0
                self.pill(c, "u_bad" if bad else "u_ok", 300, 1030, RL if bad else GL, ks, a, w=220)
            beep(c, 540, 1130, self.kk(t, "fix4", 2), a, t)
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#334155", "#1E293B"], None, a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            slide_doors(c, 540, 1000, 1.0 * k, a, open_=self.u(t, "cta", 0, 1, 0.8))
        elif ph == "stat":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            gum_pack(c, 540, 1000, 0.9 * max(self.kk(t, "stat", 0), 0.4), a, scan=self.kk(t, "stat", 1), t=t)
        elif ph == "tag":
            store_bg(c, a)
            scanner(c, 760, 1120, 1.0, a, beam=0.6, t=t)
            walker(c, 280, 1190, 1.1, a, t=t, face=1, shirt="#F472B6", shock=self.kk(t, "tag", 2))
            ki = self.kk(t, "tag", 0)
            c.drawRRect(rr(360, 820, 140, 110, 18), P(ORG, a * ki))
            c.drawRRect(rr(360, 820, 140, 110, 18), P(INK9, 0.8 * a * ki, stroke=4))
            if self.kk(t, "tag", 1) > 0.02:
                self.q(c, t, self.at("tag", 1), 430, 780, 110)
            self.pill(c, "u_none", 760, 760, WARN, self.kk(t, "tag", 1), a, w=260)


NAME = "barcode"
EPISODE = Barcode
