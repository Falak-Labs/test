"""Episode 194 - the electronic shelf label (STYLE v4, look 3).  Hundreds of tiny screens on a supermarket shelf flip to new prices at
the same moment: the new price is typed once into the store's computer; a wire to every tag would be a mess of cables, so the price
travels through the air by radio or light to a small receiver in each tag; thousands of batteries would need changing, so the screen
is e-paper, which uses power only when the number changes; the right price finds the right tag because each tag has its own address.
A made-up store, made-up products, no brand, no company, nothing about pricing politics.

Sources (checked Dec 12 2026): Wikipedia "Electronic shelf label" ("The means of wireless communication can be based on radio,
infrared or even visible light communication."; e-paper "only needing power during updates, and no power to retain an image";
Bluetooth ESL "allowing for a total of 32,640 ESLs to be allocated for one Bluetooth ESL network"); RetailWire "How electronic shelf
labels work" (a price changes once in a source system).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from doorcloser import walker
from shampoo import star4

PRICES = [("2.49", "1.99"), ("5.10", "4.75"), ("3.80", "3.20"), ("1.25", "0.99"), ("7.40", "6.90"), ("4.60", "3.95")]
BOX_COLS = ["#F87171", "#60A5FA", "#FBBF24", "#34D399", "#A78BFA", "#FB923C"]


def label(c, x, y, s, a, price="1.99", flip=0.0, addr=None, glow=0.0, blank=0.0):
    """A small e-paper shelf tag, (x, y) = its middle, 200 x 110 at s = 1.  flip 0..1 wipes the screen (a dark bar sweeps down)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.02:
        add_glow(c, 0, 0, 140, CYAN, 0.5 * a * glow)
    c.drawRRect(rr(-100, -55, 200, 110, 14), P("#374151", a))
    c.drawRRect(rr(-88, -45, 176, 90, 8), P("#E7E5E4", a))
    if blank < 0.98:
        text(c, price, 0, 18, 50, "#111827", "Poppins-Black", a=a * (1 - blank))
    if 0.02 < flip < 0.98:
        yy = -45 + 90 * flip
        c.drawRect(R(-88, yy - 10, 176, 20), P("#111827", a))
    if addr:
        c.drawRRect(rr(-46, -86, 92, 34, 10), P(GOLD, a))
        text(c, addr, 0, -61, 24, "#0B1220", "Poppins-Black", a=a)
    c.restore()


def shelf(c, y, a, t, flip=0.0, n=4, x0=170, dx=250, s=1.0, new=False, glow=0.0, shown=1.0):
    """A shelf board with boxes on it and a row of tags on its front edge."""
    c.drawRect(R(60, y, 960, 26), P("#94A3B8", a))
    c.drawRect(R(60, y + 26, 960, 8), P("#475569", a))
    for i in range(n):
        x = x0 + dx * i
        col = BOX_COLS[(i + int(y)) % len(BOX_COLS)]
        c.drawRRect(rr(x - 80 * s, y - 170 * s, 160 * s, 170 * s, 12), P(col, a))
        c.drawRRect(rr(x - 80 * s, y - 170 * s, 160 * s, 170 * s, 12), P("#0B1220", 0.6 * a, stroke=4))
        c.drawCircle(x, y - 95 * s, 36 * s, P("#F8FAFC", 0.75 * a))
        old_, new_ = PRICES[(i + int(y) // 7) % len(PRICES)]
        fl = clamp(flip * 1.0)
        if clamp(shown * n - i) > 0.02:
            label(c, x, y + 70 * s, 0.9 * s, a * clamp(shown * n - i), price=(new_ if (fl > 0.5 or new) else old_), flip=fl, glow=glow)


def store_bg(c, a):
    c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#334155", "#1E293B"], None, a))
    for i in range(5):
        c.drawRect(R(90 + 200 * i, 580, 120, 18), P("#F8FAFC", 0.35 * a))


def waves(c, x, y, t, a, col=CYAN, n=3, r0=40, gap=50, ang0=-60, sweep=120):
    for i in range(n):
        ph = (t * 1.2 + i / float(n)) % 1.0
        r = r0 + gap * n * ph
        c.drawArc(R(x - r, y - r, 2 * r, 2 * r), ang0, sweep, False, P(col, a * (1 - ph), stroke=7))


def monitor(c, x, y, s, a, price="1.99", typed=1.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-170, -130, 340, 220, 18), P("#111827", a))
    c.drawRRect(rr(-150, -110, 300, 180, 8), P("#1D4ED8", a))
    c.drawRect(R(-25, 90, 50, 50), P("#475569", a))
    c.drawRRect(rr(-90, 135, 180, 22, 10), P("#475569", a))
    n = int(round(len(price) * clamp(typed)))
    text(c, price[:n], 0, -5, 70, "#F8FAFC", "Poppins-Black", a=a)
    c.restore()


class ShelfLabel(Build4):
    BUILD_NO = 194
    SEED = 1940
    TITLE = {"en": "SHELF LABEL", "ar_sa": "بطاقة السعر الذكية"}
    ANCH = {"hook": ["SCREENS", "SHELF", "PRICES"], "break1": ["PRICE", "ITSELF", "TOUCHING"],
            "fix1": ["SCREEN", "TYPED", "COMPUTER"], "break2": ["WIRE", "MESS", "CABLES"],
            "fix2": ["AIR", "RADIO", "LIGHT", "RECEIVER"], "break3": ["THOUSANDS", "BATTERY", "BATTERIES"],
            "fix3": ["SCREEN", "POWER", "CHANGES"], "break4": ["RIGHT", "LAND", "NEXT"],
            "fix4": ["ADDRESS", "HOUSE", "LISTENS"], "cta": ["FAKE", "ROAD"],
            "reveal": ["SCREEN", "MAILBOX", "SENDS", "TAKES"], "stat": ["BLUETOOTH", "THOUSAND", "ADDRESSES"],
            "tag": ["PRICE", "CHANGE", "REACH"]}
    KEYS = {"ar_sa": {
        ("hook", "SCREENS"): "الشاشات", ("hook", "SHELF"): "السوبرماركت", ("hook", "PRICES"): "اسعارها",
        ("break1", "PRICE"): "السعر", ("break1", "ITSELF"): "لحالها", ("break1", "TOUCHING"): "لمسها",
        ("fix1", "SCREEN"): "شاشه", ("fix1", "TYPED"): "ينكتب", ("fix1", "COMPUTER"): "كمبيوتر",
        ("break2", "WIRE"): "سلك", ("break2", "MESS"): "بيخلي", ("break2", "CABLES"): "اسلاك",
        ("fix2", "AIR"): "الهوا", ("fix2", "RADIO"): "بالراديو", ("fix2", "LIGHT"): "بالضوء", ("fix2", "RECEIVER"): "لمستقبل",
        ("break3", "THOUSANDS"): "لاف", ("break3", "BATTERY"): "بطاريات", ("break3", "BATTERIES"): "جديده",
        ("fix3", "SCREEN"): "ورق", ("fix3", "POWER"): "كهربا", ("fix3", "CHANGES"): "يتغير",
        ("break4", "RIGHT"): "الصح", ("break4", "LAND"): "يوصل", ("break4", "NEXT"): "جنبها",
        ("fix4", "ADDRESS"): "عنوان", ("fix4", "HOUSE"): "البيت", ("fix4", "LISTENS"): "تسمع",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "FAKE"): "الوهميه", ("cta", "ROAD"): "الشارع",
        ("reveal", "SCREEN"): "شاشه", ("reveal", "MAILBOX"): "بريد", ("reveal", "SENDS"): "يرسل", ("reveal", "TAKES"): "تاخذ",
        ("stat", "BLUETOOTH"): "بلوتوث", ("stat", "THOUSAND"): "ثلاثين", ("stat", "ADDRESSES"): "عناوينها",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PRICE"): "السعر", ("tag", "CHANGE"): "يتغير", ("tag", "REACH"): "تمد"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 1)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 3)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 1)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 2)],
           "tag": [("tag1", None), ("tag2", 2)]}
    EMPH = {"en": ["SCREENS", "SHELF", "PRICES", "PRICE", "ITSELF", "TOUCHING", "SCREEN", "TYPED", "ONCE", "COMPUTER", "WIRE",
                   "MESS", "CABLES", "AIR", "RADIO", "LIGHT", "RECEIVER", "THOUSANDS", "BATTERIES", "PAPER", "POWER", "CHANGES",
                   "RIGHT", "ADDRESS", "HOUSE", "LISTENS", "FOLLOW", "FAKE", "MAILBOX", "BLUETOOTH", "THOUSAND", "CONGRATS",
                   "YOURSELF", "REACH"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الشاشات", "السوبرماركت", "أسعارها", "السعر", "لحالها", "ينكتب",
                                                    "كمبيوتر", "سلك", "أسلاك", "الهوا", "بالراديو", "بالضوء", "بطاريات",
                                                    "إلكتروني", "كهربا", "الصح", "عنوان", "البيت", "تسمع", "تابعنا",
                                                    "الوهمية", "بريد", "بلوتوث", "ومبروك", "بنفسك", "يتغير"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the fake water on a hot road"),
                   "stat": [("32,640", "TAGS ON ONE BLUETOOTH NETWORK"), ("1", "ADDRESS FOR EVERY TAG")],
                   "L": {"name": "SHELF LABEL", "hookc": "EVERY PRICE FLIPS AT ONCE", "c_b1": "NO ONE TOUCHES IT?",
                         "c_f1": "EACH TAG IS A SMALL SCREEN", "c_f1b": "THE PRICE IS TYPED ONCE",
                         "c_b2": "A WIRE TO EVERY TAG?", "c_f2": "THE PRICE TRAVELS THROUGH THE AIR", "c_f2b": "A RECEIVER IN EACH TAG",
                         "c_b3": "THOUSANDS OF BATTERIES", "c_f3": "E-PAPER SCREEN", "c_f3b": "POWER ONLY WHEN IT CHANGES",
                         "c_b4": "WHICH TAG GETS WHICH PRICE?", "c_f4": "EVERY TAG HAS AN ADDRESS", "c_f4b": "IT LISTENS FOR ITS NUMBER",
                         "rv1": "A SCREEN WITH A MAILBOX", "rv2": "SENT ONCE, EACH TAKES ITS OWN", "tag1": "YOU REACH FOR THE BOX",
                         "tag2": "THE PRICE CHANGES", "u_radio": "RADIO", "u_light": "LIGHT", "u_rx": "RECEIVER",
                         "u_batt": "BATTERY", "u_zero": "0 POWER", "u_pow": "POWER", "u_addr": "ADDRESS",
                         "u_store": "STORE COMPUTER", "u_q": "?"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: الموية الوهمية في الشارع الحار"),
                      "stat": [("32 ألف", "بطاقة في شبكة بلوتوث وحدة"), ("عنوان واحد", "لكل بطاقة")],
                      "L": {"name": "بطاقة السعر الذكية", "hookc": "كل الأسعار تتغير مرة وحدة", "c_b1": "وما أحد لمسها؟",
                            "c_f1": "كل بطاقة شاشة صغيرة", "c_f1b": "السعر ينكتب مرة وحدة",
                            "c_b2": "سلك لكل بطاقة؟", "c_f2": "السعر يطير في الهوا", "c_f2b": "مستقبل صغير في كل بطاقة",
                            "c_b3": "آلاف البطاريات", "c_f3": "شاشة ورق إلكتروني", "c_f3b": "كهربا بس لما يتغير الرقم",
                            "c_b4": "مين ياخذ أي سعر؟", "c_f4": "كل بطاقة لها عنوان", "c_f4b": "تسمع بس رسالتها",
                            "rv1": "شاشة معها صندوق بريد", "rv2": "يرسل مرة وحدة", "tag1": "تمد يدك على الغرض",
                            "tag2": "والسعر يتغير", "u_radio": "راديو", "u_light": "ضوء", "u_rx": "مستقبل",
                            "u_batt": "بطارية", "u_zero": "بدون كهربا", "u_pow": "كهربا", "u_addr": "عنوان",
                            "u_store": "كمبيوتر المحل", "u_q": "؟"}}}

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            store_bg(c, a)
            k = clamp(e_back(prog(t, 0.0, 0.6)))
            fl = self.u(t, "hook", 1, 2, 0.6)
            shelf(c, 800, a * k, t, flip=fl, glow=fl * (1 - fl) * 4)
            shelf(c, 1090, a * k, t, flip=fl, glow=fl * (1 - fl) * 4)
        elif ph == "closer":
            store_bg(c, a)
            shelf(c, 930, a, t, new=True, s=1.25, glow=0.4 + 0.3 * math.sin(t * 3) ** 2)
            for dx, dy, ss_, p_ in ((-400, -230, 0.9, 0.0), (400, -240, 0.8, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            store_bg(c, a)
            label(c, 540, 860, 2.6, a, price="1.99", glow=0.5, addr="#204")
            km = self.kk(t, "reveal", 1)
            if km > 0.02:
                c.drawRRect(rr(760, 640, 160, 110, 12), P(GOLD, a * km))
                pth = skia.Path()
                pth.moveTo(760, 640)
                pth.lineTo(840, 700)
                pth.lineTo(920, 640)
                c.drawPath(pth, P("#0B1220", a * km, stroke=6))
            ks = self.kk(t, "reveal", 2)
            if ks > 0.02:
                waves(c, 200, 680, t, a * ks, ang0=-30, sweep=60)
        elif ph == "break1":
            store_bg(c, a)
            shelf(c, 900, a, t, flip=0.0, n=3, x0=180, dx=250)
            walker(c, 930, 1190, 0.8, a, t=t, face=-1, shirt="#F472B6")
            for i, (x, y) in enumerate(((260, 660), (640, 640))):
                if self.kk(t, "break1", i + 1) > 0.02:
                    self.q(c, t, self.at("break1", i + 1), x, y, 110)
        elif ph == "fix1":
            store_bg(c, a)
            kt = self.kk(t, "fix1", 1)
            monitor(c, 300, 760, 1.0, a, price="1.99", typed=self.u(t, "fix1", 1, 1, 0.8))
            label(c, 790, 820, 1.7, a * self.kk(t, "fix1", 0), price="2.49")
            self.pill(c, "u_store", 300, 1010, CYAN, self.kk(t, "fix1", 2), a, w=300)
        elif ph == "break2":
            store_bg(c, a)
            shelf(c, 820, a, t)
            km = self.u(t, "break2", 0, 2, 0.8)
            for i in range(4):
                x = 170 + 250 * i
                pth = skia.Path()
                pth.moveTo(x, 890)
                for j in range(6):
                    pth.lineTo(x + 60 * math.sin(j * 1.3 + i), 900 + 50 * j * km)
                c.drawPath(pth, P(["#F87171", "#FBBF24", "#34D399", "#60A5FA"][i], a * clamp(km * 2), stroke=8))
            self.xmark_at(c, 900, 650, 50, self.kk(t, "break2", 2), a)
        elif ph == "fix2":
            store_bg(c, a)
            c.drawRRect(rr(140, 620, 200, 60, 14), P("#E5E7EB", a))
            kr, kl = self.kk(t, "fix2", 1), self.kk(t, "fix2", 2)
            waves(c, 240, 680, t, a * max(self.kk(t, "fix2", 0), 0.0), ang0=30, sweep=60)
            label(c, 700, 920, 2.0, a, price="1.99" if self.kk(t, "fix2", 0) > 0.5 else "2.49", glow=self.kk(t, "fix2", 3))
            self.pill(c, "u_radio", 230, 860, CYAN, kr, a, w=150)
            self.pill(c, "u_light", 230, 980, GOLD, kl, a, w=150)
            self.pill(c, "u_rx", 700, 1100, GL, self.kk(t, "fix2", 3), a, w=180)
        elif ph == "break3":
            store_bg(c, a)
            kt = self.kk(t, "break3", 0)
            for r in range(3):
                for i in range(6):
                    label(c, 150 + 156 * i, 680 + 150 * r, 0.62, a * clamp(kt * 3 - r), price=PRICES[(i + r) % 6][0])
            kb = self.kk(t, "break3", 1)
            if kb > 0.02:
                for i in range(5):
                    x, y = 200 + 170 * i, 1110 - 20 * (i % 2)
                    c.drawRRect(rr(x - 26, y - 50, 52, 100, 10), P("#E2E8F0", a * kb))
                    c.drawRect(R(x - 10, y - 62, 20, 12), P("#E2E8F0", a * kb))
                    c.drawRRect(rr(x - 18, y + 30 - 70 * 0.15, 36, 12, 4), P(RL, a * kb))
            self.xmark_at(c, 900, 1100, 44, self.kk(t, "break3", 2), a)
        elif ph == "fix3":
            store_bg(c, a)
            kc = self.kk(t, "fix3", 2)
            fl = clamp(prog(t, self.at("fix3", 2), self.at("fix3", 2) + 0.6))
            label(c, 540, 840, 2.6, a, price="1.99" if fl > 0.5 else "2.49", flip=fl)
            kp = self.kk(t, "fix3", 1)
            if kp > 0.02:
                bolt_on = 0.02 < fl < 0.98
                pth = skia.Path()
                pth.moveTo(860, 640)
                pth.lineTo(820, 720)
                pth.lineTo(860, 720)
                pth.lineTo(830, 800)
                c.drawPath(pth, P(GOLD if bolt_on else "#64748B", a * kp, stroke=12))
            self.pill(c, "u_zero", 540, 1110, GL, self.kk(t, "fix3", 2), a, w=220)
        elif ph == "break4":
            store_bg(c, a)
            shelf(c, 900, a, t)
            k = self.kk(t, "break4", 1)
            for i in range(4):
                x = 170 + 250 * i
                arrow(c, 540, 640, x, 840, GOLD, a * k * (0.4 if i else 1.0), w=6, head=18)
            if self.kk(t, "break4", 2) > 0.02:
                self.q(c, t, self.at("break4", 2), 900, 660, 100)
        elif ph == "fix4":
            store_bg(c, a)
            ka = self.kk(t, "fix4", 0)
            for i in range(3):
                label(c, 220 + 320 * i, 900, 1.3, a, price=PRICES[i][0], addr=f"#{201 + i}" if ka > 0.5 else None,
                      glow=(self.kk(t, "fix4", 2) if i == 1 else 0.0))
            kl = self.kk(t, "fix4", 2)
            if kl > 0.02:
                c.drawRRect(rr(400, 640, 280, 80, 16), P(CYAN, a * kl))
                text(c, "#202: 4.75", 540, 695, 40, "#0B1220", "Poppins-Black", a=a * kl)
                arrow(c, 540, 730, 540, 790, CYAN, a * kl, w=8, head=20)
            khouse = self.kk(t, "fix4", 1)
            if khouse > 0.02:
                c.drawRect(R(820, 1060, 120, 90), P("#FDE68A", a * khouse))
                pth = skia.Path()
                pth.moveTo(800, 1060)
                pth.lineTo(880, 1000)
                pth.lineTo(960, 1060)
                pth.close()
                c.drawPath(pth, P(RL, a * khouse))
                text(c, "12", 880, 1125, 40, "#0B1220", "Poppins-Black", a=a * khouse)
        elif ph == "cta":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#7DD3FC", "#FDE68A"], None, a))
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            pth = skia.Path()
            pth.moveTo(470, 800)
            pth.lineTo(610, 800)
            pth.lineTo(980, 1200)
            pth.lineTo(100, 1200)
            pth.close()
            c.drawPath(pth, P("#374151", a * k))
            kf = self.kk(t, "cta", 0)
            if kf > 0.02:
                c.drawOval(R(470, 880, 160, 30), P("#BAE6FD", a * kf * (0.6 + 0.3 * math.sin(t * 5))))
        elif ph == "stat":
            c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
            n = int(60 * clamp(self.u(t, "stat", 0, 2, 1.0)))
            for i in range(n):
                x = 120 + 84 * (i % 11)
                y = 700 + 80 * (i // 11)
                c.drawRRect(rr(x - 34, y - 20, 68, 40, 6), P("#E7E5E4", a))
            waves(c, 540, 650, t, a * self.kk(t, "stat", 0), ang0=30, sweep=120)
        elif ph == "tag":
            store_bg(c, a)
            shelf(c, 860, a, t, n=2, x0=640, dx=260, shown=0.0)
            kr = self.u(t, "tag", 1, 2, 0.6)
            walker(c, 250, 1180, 1.05, a, t=t, face=1, shirt="#F472B6")
            arrow(c, 330, 900, 330 + 200 * kr, 860, GOLD, a * kr, w=8, head=22)
            fl = self.kk(t, "tag", 2)
            label(c, 640, 1010, 1.3, a, price="4.75" if fl > 0.5 else "3.99", flip=fl if fl < 0.98 else 0.0, glow=fl)


NAME = "shelflabel"
EPISODE = ShelfLabel
