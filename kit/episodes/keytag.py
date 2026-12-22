"""Episode 200 - the key finder tag (STYLE v4, look 3).  The tag does not know where it is: it keeps calling out by Bluetooth and your phone
listens; Bluetooth reaches only about ninety metres, so any phone that walks past hears the tag and passes on where it heard it, locked so
only the owner can read it; a dot on a map only gives the room, so up close some tags use a second radio (ultra-wideband) that times how
long a blink takes to come back (distance), and the phone listens with more than one antenna, the tiny difference giving the direction.
A coin battery keeps it calling for about a year.  No brand, no product name, nothing about tracking people, a made-up phone and keys.

Sources (checked Dec 14 2026): Chipolo "Bluetooth vs GPS vs UWB" (range "about 300 feet (90 meters)", "Replaceable (CR2032)", battery
"~ 1 year", UWB "can guide you to the precise location"); Samsung Insights "What is ultra-wideband" (ranging by "time of flight (ToF)
between devices: the roundtrip time", direction by "angle-of-arrival (AoA)"); arXiv 2106.00217 (crowdsourced trackers: the location comes
from other users' phones near the tag, the owner sees it while far away).
"""
from hubkit import *  # noqa: F401,F403
from hubkit import Build4, CYAN, GOLD, PINK, GL, RL, ORG
from doorcloser import key_icon, walker
from shelflabel import waves
from shampoo import star4

BLUE = "#60A5FA"


def sofa(c, x, y, s, a, lift=0.0):
    """A sofa from the front, (x, y) = the floor under its middle; 620 wide at s = 1; lift raises the seat cushion a little."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-310, -330, 620, 200, 50), P("#6D5BD0", a))
    c.drawRRect(rr(-280, -150 - 40 * lift, 560, 90, 30), P("#8B7BE8", a))
    c.drawRRect(rr(-340, -230, 90, 210, 36), P("#5B4BC4", a))
    c.drawRRect(rr(250, -230, 90, 210, 36), P("#5B4BC4", a))
    c.drawRRect(rr(-300, -70, 600, 60, 16), P("#4C3DA8", a))
    for xx in (-270, 270):
        c.drawRect(R(xx - 10, -10, 20, 10), P("#1F2937", a))
    c.restore()


def tag(c, x, y, r, a, glow=0.0, t=0.0):
    """The round key finder tag, (x, y) = its middle."""
    if a <= 0.01 or r <= 0.5:
        return
    if glow > 0.02:
        add_glow(c, x, y, r * 2.2, CYAN, 0.5 * glow * a)
    c.drawCircle(x, y, r, P("#F8FAFC", a))
    c.drawCircle(x, y, r, P("#94A3B8", a, stroke=max(2.0, r * 0.08)))
    c.drawCircle(x, y, r * 0.42, P("#E2E8F0", a))
    c.drawCircle(x - r * 0.62, y - r * 0.62, r * 0.16, P("#0F172A", a))


def keys(c, x, y, s, a, t=0.0, glow=0.0):
    """A key ring with two keys and the tag, (x, y) = the ring."""
    if a <= 0.01:
        return
    key_icon(c, x, y, s, a, rot=30)
    key_icon(c, x, y, 0.9 * s, a, rot=70)
    tag(c, x - 50 * s, y + 30 * s, 46 * s, a, glow=glow, t=t)


def phone(c, x, y, s, a, arrow_ang=None, ka=1.0, screen="#1E3A5F", dot=0.0, dist=None):
    """A phone from the front, (x, y) = the middle; 200 x 390 at s = 1. arrow_ang (degrees, 0 = up) draws the finder arrow."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-100, -195, 200, 390, 34), P("#CBD5E1", a))
    c.drawRRect(rr(-88, -180, 176, 360, 24), P(screen, a))
    c.drawRRect(rr(-30, -172, 60, 12, 6), P("#000000", a))
    if arrow_ang is not None and ka > 0.02:
        c.save()
        c.translate(0, -10)
        c.rotate(arrow_ang)
        c.scale(ka, ka)
        pth = skia.Path()
        pth.moveTo(0, -90)
        pth.lineTo(58, 0)
        pth.lineTo(20, 0)
        pth.lineTo(20, 80)
        pth.lineTo(-20, 80)
        pth.lineTo(-20, 0)
        pth.lineTo(-58, 0)
        pth.close()
        c.drawPath(pth, P(GL, a))
        c.restore()
    if dist:
        text(c, dist, 0, 140, 40, "#F8FAFC", "Poppins-Black", a=a * ka)
    c.restore()


def map_card(c, x, y, w, h, a, dot=0.0, ring=0.0, t=0.0):
    """A little street map with a dot."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 26), P("#94A3B8", a))
    c.save()
    c.clipRRect(rr(x - w / 2, y - h / 2, w, h, 26))
    for i in range(5):
        c.drawLine(x - w / 2, y - h / 2 + h * (i + 0.5) / 5, x + w / 2, y - h / 2 + h * (i + 0.2) / 5, P("#FFFFFF", a, stroke=18))
    for i in range(4):
        c.drawLine(x - w / 2 + w * (i + 0.5) / 4, y - h / 2, x - w / 2 + w * (i + 0.3) / 4, y + h / 2, P("#FFFFFF", a, stroke=18))
    c.drawRect(R(x - w / 2 + 30, y - h / 2 + 40, 90, 70), P("#BBF7D0", a))
    c.restore()
    if ring > 0.02:
        c.drawCircle(x, y, 120 * ring, P(BLUE, 0.25 * a))
        c.drawCircle(x, y, 120 * ring, P(BLUE, 0.8 * a, stroke=4))
    if dot > 0.02:
        c.drawCircle(x, y, 22 * dot, P(BLUE, a))
        c.drawCircle(x, y, 22 * dot, P("#FFFFFF", a, stroke=5))


class KeyTag(Build4):
    BUILD_NO = 200
    SEED = 2000
    TITLE = {"en": "KEY FINDER TAG", "ar_sa": "قطعة تلقى المفاتيح"}
    COVER_T = ("closer", 0.55)
    ANCH = {"hook": ["KEYS", "SOFA", "ARROW"], "break1": ["TAG", "COOKIE", "WHERE"],
            "fix1": ["KNOW", "CALLING", "BLUETOOTH", "LISTENS"], "break2": ["NINETY", "LEFT"],
            "fix2": ["PHONE", "HEARS", "PASSES", "LOCKED"], "break3": ["DOT", "ROOM"],
            "fix3": ["CLOSE", "RADIO", "BLINK", "BACK"], "break4": ["DISTANCE", "WAY"],
            "fix4": ["ANTENNA", "DIFFERENCE", "DIRECTION"], "cta": ["DRYER", "SECONDS"],
            "reveal": ["CALLING", "EVERY", "HELP"], "stat": ["COIN", "YEAR"],
            "tag": ["KEYS", "REMOTE"]}
    KEYS = {"ar_sa": {
        ("hook", "KEYS"): "مفاتيحك", ("hook", "SOFA"): "الكنب", ("hook", "ARROW"): "سهم",
        ("break1", "TAG"): "قطعه", ("break1", "COOKIE"): "البسكوته", ("break1", "WHERE"): "وين",
        ("fix1", "KNOW"): "تعرف", ("fix1", "CALLING"): "تنادي", ("fix1", "BLUETOOTH"): "بالبلوتوث", ("fix1", "LISTENS"): "يسمعها",
        ("break2", "NINETY"): "تسعين", ("break2", "LEFT"): "نسيت",
        ("fix2", "PHONE"): "جوال", ("fix2", "HEARS"): "يسمعها", ("fix2", "PASSES"): "يرسل", ("fix2", "LOCKED"): "بقفل",
        ("break3", "DOT"): "النقطه", ("break3", "ROOM"): "الغرفه",
        ("fix3", "CLOSE"): "قريب", ("fix3", "RADIO"): "راديو", ("fix3", "BLINK"): "الاشاره", ("fix3", "BACK"): "ترجع",
        ("break4", "DISTANCE"): "المسافه", ("break4", "WAY"): "يسار",
        ("fix4", "ANTENNA"): "هوائي", ("fix4", "DIFFERENCE"): "الفرق", ("fix4", "DIRECTION"): "الاتجاه",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "DRYER"): "نشافه", ("cta", "SECONDS"): "بثواني",
        ("reveal", "CALLING"): "تنادي", ("reveal", "EVERY"): "جوال", ("reveal", "HELP"): "يساعد",
        ("stat", "COIN"): "العمله", ("stat", "YEAR"): "سنه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "KEYS"): "المفاتيح", ("tag", "REMOTE"): "الريموت"}}
    CAP = {"hook": [("hookc", None)], "break1": [("c_b1", None)], "fix1": [("c_f1", None), ("c_f1b", 3)], "break2": [("c_b2", None)],
           "fix2": [("c_f2", None), ("c_f2b", 3)], "break3": [("c_b3", None)], "fix3": [("c_f3", None), ("c_f3b", 2)],
           "break4": [("c_b4", None)], "fix4": [("c_f4", None), ("c_f4b", 2)], "reveal": [("rv1", None), ("rv2", 1)],
           "tag": [("tag1", None), ("tag2", 1)]}
    EMPH = {"en": ["KEYS", "SOFA", "ARROW", "TAG", "COOKIE", "KNOW", "CALLING", "BLUETOOTH", "LISTENS", "NINETY", "PHONE", "LOCKED",
                   "DOT", "ROOM", "RADIO", "BLINK", "DISTANCE", "TURN", "ANTENNA", "DIFFERENCE", "DIRECTION", "FOLLOW", "DRYER",
                   "SECONDS", "EVERY", "HELP", "COIN", "YEAR", "CONGRATS", "YOURSELF", "REMOTE"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["مفاتيحك", "الكنب", "سهم", "البسكوتة", "تنادي", "بالبلوتوث", "تسعين",
                                                    "جوال", "بقفل", "النقطة", "الغرفة", "راديو", "المسافة", "هوائي",
                                                    "الاتجاه", "تابعنا", "نشافة", "يساعد", "العملة", "سنة", "ومبروك",
                                                    "بنفسك", "الريموت"]]}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the hand dryer that blasts hands dry"),
                   "stat": [("1 YEAR", "ON A COIN BATTERY"), ("~90 m", "BLUETOOTH REACH")],
                   "L": {"name": "KEY FINDER TAG", "hookc": "AN ARROW TO YOUR KEYS", "c_b1": "HOW DOES IT KNOW?",
                         "c_f1": "IT DOESN'T KNOW", "c_f1b": "IT KEEPS CALLING",
                         "c_b2": "BLUETOOTH: ~90 m", "c_f2": "ANY PHONE NEARBY HEARS IT", "c_f2b": "LOCKED FOR YOU ONLY",
                         "c_b3": "A DOT = SOMEWHERE HERE", "c_f3": "A SECOND RADIO UP CLOSE", "c_f3b": "IT TIMES THE BLINK",
                         "c_b4": "BUT WHICH WAY?", "c_f4": "TWO ANTENNAS LISTEN", "c_f4b": "THE GAP GIVES THE DIRECTION",
                         "rv1": "IT NEVER STOPS CALLING", "rv2": "EVERY PHONE CAN HELP",
                         "tag1": "KEYS: FOUND", "tag2": "THE REMOTE: NEVER", "u_bt": "BLUETOOTH",
                         "u_lock": "LOCKED", "u_room": "THIS ROOM", "u_ant": "2 ANTENNAS", "u_far": "90 m"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: النشافة اللي تنشف يدينك بثواني"),
                      "stat": [("سنة", "على بطارية قد العملة"), ("90 م", "مدى البلوتوث")],
                      "L": {"name": "قطعة تلقى المفاتيح", "hookc": "سهم لمفاتيحك", "c_b1": "كيف تعرف هي وين؟",
                            "c_f1": "هي ما تعرف", "c_f1b": "بس تنادي على طول",
                            "c_b2": "البلوتوث: 90 متر", "c_f2": "أي جوال قريب يسمعها", "c_f2b": "بقفل لك أنت بس",
                            "c_b3": "نقطة = بهذي الغرفة", "c_f3": "راديو ثاني من قريب", "c_f3b": "يحسب وقت الإشارة",
                            "c_b4": "يمين ولا يسار؟", "c_f4": "هوائيين يسمعون", "c_f4b": "الفرق يعطي الاتجاه",
                            "rv1": "ما توقف تنادي", "rv2": "وكل جوال يساعد",
                            "tag1": "المفاتيح: لقيتها", "tag2": "الريموت: أبدا", "u_bt": "بلوتوث",
                            "u_lock": "مقفول", "u_room": "هذي الغرفة", "u_ant": "هوائيين", "u_far": "90 م"}}}

    def _bgr(self, c, a):
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#1E293B", "#0F172A"], None, a))
        c.drawRect(R(50, 1120, 980, 80), P("#3F2E1F", a))

    def pic(self, c, t, ph, a):
        s = self.tl.s
        if ph == "hook":
            self._bgr(c, a)
            sofa(c, 380, 1130, 0.95, a)
            keys(c, 300, 1050, 0.8 * max(self.kk(t, "hook", 0), 0.6), a, t=t, glow=self.kk(t, "hook", 2))
            ang = -55 + 4 * math.sin(t * 3)
            phone(c, 840, 820, 1.0, a, arrow_ang=ang, ka=self.kk(t, "hook", 2))
            if self.kk(t, "hook", 2) > 0.02:
                c.drawLine(760, 860, 360, 1030, P(GL, 0.35 * a * self.kk(t, "hook", 2), stroke=5))
        elif ph == "closer":
            self._bgr(c, a)
            sofa(c, 360, 1130, 0.9, a, lift=0.8)
            keys(c, 300, 960, 1.05, a, t=t, glow=1.0)
            waves(c, 250, 990, t, a, col=CYAN, n=3, r0=60, gap=40, ang0=-150, sweep=120)
            phone(c, 830, 820, 1.0, a, arrow_ang=-60 + 3 * math.sin(t * 3), ka=1.0, dist="0.4 m")
            for dx, dy, ss_, p_ in ((-400, -230, 0.9, 0.0), (400, -260, 0.8, 1.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + p_)), 0.9)
        elif ph == "reveal":
            self._bgr(c, a)
            keys(c, 540, 880, 1.2, a, t=t, glow=1.0)
            waves(c, 490, 910, t, a * self.kk(t, "reveal", 0), col=CYAN, n=4, r0=80, gap=50, ang0=0, sweep=360)
            kh = self.kk(t, "reveal", 1)
            for i, (x, y) in enumerate(((180, 720), (900, 700), (200, 1060), (880, 1060))):
                phone(c, x, y, 0.45 * kh, a, screen="#1E3A8A")
                self.tick_at(c, x + 50, y - 90, 24, self.kk(t, "reveal", 2), a)
        elif ph == "break1":
            self._bgr(c, a)
            kc = self.kk(t, "break1", 1)
            tag(c, 400, 860, 110 * max(self.kk(t, "break1", 0), 0.3), a)
            if kc > 0.02:
                c.drawCircle(700, 860, 150 * kc, P("#D97706", a))
                for i in range(6):
                    an = i * 1.05 + 0.4
                    c.drawCircle(700 + 80 * kc * math.cos(an), 860 + 80 * kc * math.sin(an), 16 * kc, P("#451A03", a))
            if self.kk(t, "break1", 2) > 0.02:
                self.q(c, t, self.at("break1", 2), 540, 1080, 110)
        elif ph == "fix1":
            self._bgr(c, a)
            kn = self.kk(t, "fix1", 0)
            tag(c, 300, 880, 100, a, glow=self.kk(t, "fix1", 1))
            if self.kk(t, "fix1", 1) > 0.02:
                waves(c, 300, 880, t, a * self.kk(t, "fix1", 1), col=CYAN, n=4, r0=120, gap=45, ang0=-60, sweep=120)
            self.pill(c, "u_bt", 300, 1080, CYAN, self.kk(t, "fix1", 2), a, w=220)
            phone(c, 820, 860, 0.85, a * max(self.kk(t, "fix1", 3), 0.3), screen="#2563EB" if self.kk(t, "fix1", 3) > 0.5 else "#1E3A5F")
            if kn > 0.02 and self.kk(t, "fix1", 1) < 0.5:
                self.xmark_at(c, 300, 700, 36, kn, a)
        elif ph == "break2":
            self._bgr(c, a)
            k9 = self.kk(t, "break2", 0)
            phone(c, 200, 860, 0.6, a)
            c.drawLine(280, 860, 280 + 330 * k9, 860, P(CYAN, a, stroke=6))
            self.pill(c, "u_far", 450, 780, CYAN, k9, a, w=150)
            kl = self.kk(t, "break2", 1)
            if kl > 0.02:
                # a café table far away with the keys on it
                c.drawRRect(rr(760, 920, 200, 24, 10), P("#A16207", a * kl))
                c.drawRect(R(850, 944, 20, 140), P("#78350F", a * kl))
                c.drawRRect(rr(800, 880, 60, 40, 8), P("#F8FAFC", a * kl))
                keys(c, 900, 900, 0.4, a * kl, t=t)
                self.xmark_at(c, 700, 860, 36, kl, a)
        elif ph == "fix2":
            self._bgr(c, a)
            keys(c, 260, 980, 0.6, a, t=t, glow=0.7)
            waves(c, 240, 1000, t, a, col=CYAN, n=3, r0=60, gap=40, ang0=-60, sweep=120)
            kw = self.u(t, "fix2", 0, 1)
            walker(c, 360 + 260 * kw, 1150, 0.85, a * self.kk(t, "fix2", 0), t=t, walk=1.0, face=1, shirt="#F472B6")
            kp = self.kk(t, "fix2", 2)
            if kp > 0.02:
                c.drawLine(620, 860, 860, 700, P(GOLD, a * kp, stroke=5))
                map_card(c, 860, 720, 220, 200, a * kp, dot=kp)
            kl = self.kk(t, "fix2", 3)
            self.pill(c, "u_lock", 860, 900, GOLD, kl, a, w=180)
        elif ph == "break3":
            self._bgr(c, a)
            kd = self.kk(t, "break3", 0)
            map_card(c, 540, 860, 600, 460, a, dot=kd, ring=self.kk(t, "break3", 1), t=t)
            self.pill(c, "u_room", 540, 1140, BLUE, self.kk(t, "break3", 1), a, w=220)
        elif ph == "fix3":
            self._bgr(c, a)
            phone(c, 220, 880, 0.8, a)
            tag(c, 860, 880, 70, a, glow=self.kk(t, "fix3", 1))
            kb = self.kk(t, "fix3", 2)
            if kb > 0.02:
                p = (t * 0.9) % 1.0
                go = p < 0.5
                xx = lerp(310, 790, p * 2) if go else lerp(790, 310, (p - 0.5) * 2)
                c.drawCircle(xx, 880, 22, P(GOLD if go else GL, a * kb))
                add_glow(c, xx, 880, 50, GOLD if go else GL, 0.6 * a * kb)
            kbk = self.kk(t, "fix3", 3)
            if kbk > 0.02:
                c.drawLine(310, 1020, 790, 1020, P("#F8FAFC", a * kbk, stroke=4))
                text(c, "2.3 m", 550, 1080, 52, GOLD, "Poppins-Black", a=a * kbk)
        elif ph == "break4":
            self._bgr(c, a)
            kd = self.kk(t, "break4", 0)
            c.drawCircle(540, 880, 260 * max(kd, 0.05), P(GOLD, 0.8 * a * kd, stroke=6))
            phone(c, 540, 880, 0.6, a, dist="2.3 m", ka=kd)
            kw = self.kk(t, "break4", 1)
            if kw > 0.02:
                for xx in (220, 860):
                    text(c, "?", xx, 900, 120, WARN, "Poppins-Black", a=a * kw)
        elif ph == "fix4":
            self._bgr(c, a)
            ka = self.kk(t, "fix4", 0)
            phone(c, 300, 900, 1.0, a)
            for dy, col in ((-130, CYAN), (130, PINK)):
                c.drawCircle(300 + 70, 900 + dy, 16 * max(ka, 0.05), P(col, a * ka))
            tag(c, 860, 760, 60, a, glow=1.0)
            kd = self.kk(t, "fix4", 1)
            if kd > 0.02:
                c.drawLine(860, 760, 370, 770, P(CYAN, a * kd, stroke=4))
                c.drawLine(860, 760, 370, 1030, P(PINK, a * kd, stroke=4))
                self.pill(c, "u_ant", 640, 1130, GOLD, kd, a, w=220)
            kdir = self.kk(t, "fix4", 2)
            if kdir > 0.02:
                arrow(c, 460, 900, 760, 790, GL, a * kdir, w=10, head=28)
        elif ph == "cta":
            self._bgr(c, a)
            k = clamp(e_back(prog(t, s("cta") + 0.1, s("cta") + 0.7)))
            c.save()
            c.translate(540, 860)
            c.scale(k, k)
            c.drawRRect(rr(-180, -150, 360, 300, 40), P("#E2E8F0", a))
            c.drawRRect(rr(-130, 60, 260, 40, 16), P("#0F172A", a))
            c.restore()
            kd = self.kk(t, "cta", 0)
            for i in range(4):
                xx = 440 + 66 * i
                c.drawLine(xx, 1000, xx - 20, 1000 + 90 * kd, P(CYAN, 0.8 * a * kd, stroke=8))
        elif ph == "stat":
            self._bgr(c, a)
            kc = self.kk(t, "stat", 0)
            c.drawCircle(540, 860, 150 * max(kc, 0.2), P("#CBD5E1", a))
            c.drawCircle(540, 860, 150 * max(kc, 0.2), P("#64748B", a, stroke=8))
            text(c, "+", 540, 890, 110 * max(kc, 0.2), "#475569", "Poppins-Black", a=a)
        elif ph == "tag":
            self._bgr(c, a)
            sofa(c, 540, 1130, 1.0, a, lift=self.kk(t, "tag", 0))
            keys(c, 300, 920, 0.9, a * self.kk(t, "tag", 0), t=t, glow=0.6)
            self.tick_at(c, 300, 760, 36, self.kk(t, "tag", 0), a)
            kr = self.kk(t, "tag", 1)
            if kr > 0.02:
                c.save()
                c.translate(760, 860)
                c.rotate(-20)
                c.drawRRect(rr(-50, -140, 100, 280, 30), P("#111827", a * kr))
                for i in range(6):
                    c.drawCircle(-20 + 40 * (i % 2), -90 + 40 * (i // 2), 12, P("#64748B", a * kr))
                c.restore()
                text(c, "?", 860, 720, 100, WARN, "Poppins-Black", a=a * kr)


NAME = "keytag"
EPISODE = KeyTag
