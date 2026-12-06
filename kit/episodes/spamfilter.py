"""Episode 162 - spam filter (a spam filter can spot junk it has never seen; fixed rules lose because spammers change one word, so
the filter learns from two piles of mail, good and junk, and counts how often each word shows up in each; one word alone is blunt
(blocking "click" blocks good mail), so it weighs many words at once and treats losing a good mail as worse than letting junk
through; spammers pad junk with random good words, so it looks only at the fifteen most telling words; spammers swap letters for
numbers, so it keeps learning - marking a mail as junk grows the junk pile; Paul Graham tried one on his own mail and in a month
only four of about 1,750 junk mails got through - the researched entry in higgsfield/ideas.md).  v2 look, look-3 finish.  Made-up
mail, no brand, no faces.

Sets: inbox (hook: an inbox with one junk mail flagged; break1: a "block FREE" rule stops FREE but FR33 slips by; cta; closer),
piles (fix1: a good pile, a junk pile and a table of word counts; reveal: a new mail is weighed), weigh (break2: a good mail
blocked because of "click"; fix2: a balance - many words at once, losing good mail weighs more), words (break3: junk padded with
filler words; fix3: the fifteen telling words light up), tricks (break4: letters swapped for numbers; fix4: a mail is marked as
junk and the pile grows), stat (a funnel, four specks get through), tag (a good-morning picture arrives in the inbox).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri, finger  # noqa: F401
from rustspray import chain, check_mark

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
JUNKC, GOODC = "#EF4444", "#34D399"


def tdraw(c, s, x, y, size, col, align="center", a=1.0):
    """One line of text in either script: Latin in Poppins-Bold, Arabic in Tajawal-Bold."""
    if arabic.is_ar(s):
        arabic.text_ar(c, s, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
    else:
        text(c, s, x, y, size, col, "Poppins-Bold", align=align, a=a)


def twidth(s, size):
    return arabic.width_ar(s, size * 1.05, "Tajawal-Bold") if arabic.is_ar(s) else text_width(s, size, "Poppins-Bold")


# ---------------------------------------------------------------------------------------------- icons
def envelope(c, x, y, s=1.0, a=1.0, col="#F8FAFC", rim="#94A3B8", seal=None):
    """A closed envelope centred at (x, y), 120 x 84 at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-60, -38, 120, 84, 10), P("#000000", 0.28 * a, blur=6))
    c.drawRRect(rr(-60, -42, 120, 84, 10), lin_paint(0, -42, 0, 42, [col, mix(col, "#94A3B8", 0.35)], None, a))
    c.drawRRect(rr(-60, -42, 120, 84, 10), P(rim, 0.9 * a, stroke=3))
    poly(c, [(-58, -38), (0, 6), (58, -38)], rim, 0.9 * a, stroke=4, close=False)
    if seal:
        c.drawCircle(0, 4, 14, P(seal, a))
    c.restore()


def mail_card(c, x, y, w, h, subject, a=1.0, junk=0.0, size=40, stamp=None, sk=1.0):
    """A mail card centred at (x, y) with a subject line.  junk 0..1 tints the card red."""
    if a <= 0.01 or sk <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(sk, sk)
    c.drawRRect(rr(-w / 2, -h / 2 + 8, w, h, 16), P("#000000", 0.35 * a, blur=12))
    c.drawRRect(rr(-w / 2, -h / 2, w, h, 16), P(mix("#F8FAFC", "#FECACA", junk), a))
    c.drawRRect(rr(-w / 2, -h / 2, w, h, 16), P(mix("#94A3B8", JUNKC, junk), 0.9 * a, stroke=4))
    c.drawCircle(-w / 2 + 40, -h / 2 + 38, 16, P("#94A3B8", a))
    c.drawRRect(rr(-w / 2 + 70, -h / 2 + 24, w * 0.35, 14, 7), P("#CBD5E1", a))
    if arabic.is_ar(subject):
        tdraw(c, subject, w / 2 - 28, h / 2 - 60 if h > 150 else 14, size, "#1E293B", align="right", a=a)
    else:
        text(c, subject, -w / 2 + 28, h / 2 - 60 if h > 150 else 14, size, "#1E293B", "Poppins-Bold", align="left", a=a)
    c.drawRRect(rr(-w / 2 + 28, h / 2 - 34, w * 0.6, 12, 6), P("#CBD5E1", a))
    c.restore()


def word_chip(c, x, y, word, a=1.0, kind="dim", size=28, k=1.0):
    if a <= 0.01 or k <= 0.01:
        return
    col, edge, tc = {"dim": ("#1E293B", "#475569", "#94A3B8"), "junk": ("#4C1D1D", JUNKC, "#FECACA"),
                     "good": ("#10382A", GOODC, "#BBF7D0"), "hot": ("#3B2A05", GOLD, "#FEF3C7")}[kind]
    w = twidth(word, size) + 36
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawRRect(rr(-w / 2, -26, w, 52, 14), P(col, 0.95 * a))
    c.drawRRect(rr(-w / 2, -26, w, 52, 14), P(edge, 0.9 * a, stroke=3))
    tdraw(c, word, 0, 10 if not arabic.is_ar(word) else 9, size, tc, a=a)
    c.restore()


def pile(c, x, y, n, col, a=1.0, t=0.0, k=1.0, sc=1.0):
    """A stack of n envelopes; (x, y) = centre of the bottom one.  Pink envelopes get a red rim, white ones a green rim."""
    rim = GOODC if col == "#F8FAFC" else JUNKC
    for i in range(n):
        kk = clamp(k * n - i)
        if kk <= 0:
            continue
        envelope(c, x + 14 * sc * math.sin(i * 2.1), y - i * 26 * sc - 40 * sc * (1 - e_out(kk)), sc, a * min(1.0, kk * 1.5), col=col, rim=rim)


def balance(c, x, y, tilt, a=1.0, size=1.0):
    """A balance: pillar at (x, y) = pivot; tilt in degrees (positive: the right pan goes down).  Returns pan centres (left, right)."""
    c.drawRRect(rr(x - 12, y, 24, 250 * size, 8), P("#94A3B8", a))
    c.drawRRect(rr(x - 110 * size, y + 240 * size, 220 * size, 26, 10), P("#64748B", a))
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.drawRRect(rr(-300 * size, -9, 600 * size, 18, 9), P("#CBD5E1", a))
    c.drawCircle(0, 0, 18, P("#F8FAFC", a))
    c.restore()
    an = math.radians(tilt)
    pans = []
    for sd in (-1, 1):
        px, py = x + sd * 300 * size * math.cos(an), y + sd * 300 * size * math.sin(an)
        c.drawLine(px, py, px - 70 * size, py + 130 * size, P("#CBD5E1", 0.9 * a, stroke=4))
        c.drawLine(px, py, px + 70 * size, py + 130 * size, P("#CBD5E1", 0.9 * a, stroke=4))
        c.drawRRect(rr(px - 100 * size, py + 128 * size, 200 * size, 18, 9), P("#94A3B8", a))
        pans.append((px, py + 128 * size))
    return pans


def funnel(c, x, y, a=1.0):
    poly(c, [(x - 330, y), (x + 330, y), (x + 60, y + 190), (x - 60, y + 190)], "#334155", 0.9 * a)
    poly(c, [(x - 330, y), (x + 330, y), (x + 60, y + 190), (x - 60, y + 190)], "#CBD5E1", 0.9 * a, stroke=5)
    for i in range(7):
        xx = x - 270 + i * 90
        c.drawLine(xx, y + 10, xx * 0.2 + x * 0.8, y + 170, P("#FFFFFF", 0.14 * a, stroke=3))


def webcam(c, x, y, s=1.0, a=1.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-14, 40, 28, 90, 8), P("#64748B", a))
    c.drawRRect(rr(-70, 120, 140, 22, 11), P("#475569", a))
    c.drawCircle(0, 0, 76, P("#1E293B", a))
    c.drawCircle(0, 0, 76, P("#CBD5E1", 0.9 * a, stroke=7))
    c.drawCircle(0, 0, 44, P("#0B1030", a))
    c.drawCircle(0, 0, 44, P("#38BDF8", 0.8 * a, stroke=5))
    c.drawCircle(-14, -14, 10, P("#FFFFFF", 0.7 * a))
    c.restore()


def sunrise_card(c, x, y, w, h, a=1.0):
    """The uncle's good-morning picture: sun over hills with a flower."""
    c.save()
    c.translate(x, y)
    c.drawRRect(rr(-w / 2, -h / 2 + 8, w, h, 16), P("#000000", 0.35 * a, blur=12))
    c.save()
    c.clipRRect(rr(-w / 2, -h / 2, w, h, 16))
    c.drawRect(R(-w / 2, -h / 2, w, h), lin_paint(0, -h / 2, 0, h / 2, ["#FDBA74", "#FDE68A", "#FEF3C7"], [0.0, 0.5, 1.0], a))
    add_glow(c, -w * 0.15, -h * 0.05, h * 0.5, "#FFFFFF", 0.8 * a)
    c.drawCircle(-w * 0.15, -h * 0.05, h * 0.2, P("#FEF08A", a))
    c.drawOval(R(-w * 0.8, h * 0.1, w * 1.1, h * 0.8), P("#4ADE80", a))
    c.drawOval(R(-w * 0.1, h * 0.2, w * 1.0, h * 0.8), P("#22C55E", a))
    for k_ in range(5):
        an = k_ * 72
        c.save()
        c.translate(w * 0.28, h * 0.12)
        c.rotate(an)
        c.drawCircle(0, -20, 14, P("#F472B6", a))
        c.restore()
    c.drawCircle(w * 0.28, h * 0.12, 9, P("#FDE047", a))
    c.restore()
    c.drawRRect(rr(-w / 2, -h / 2, w, h, 16), P("#FFFFFF", 0.9 * a, stroke=5))
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class SpamFilter(Mix, EpisodeV2):
    BUILD_NO = 162
    LOOK = 3
    FIRST_SET = "inbox"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "SPAM FILTER", "ar_sa": "فلتر الرسائل"}
    EMPH = {"en": ["EMAIL", "JUNK", "SEEN", "RULE", "CHANGING", "LEARN", "PILES", "GOOD", "COUNTS", "BLUNT", "CLICK", "WEIGHS", "WORSE",
                   "PAD", "FILLER", "FIFTEEN", "TELLING", "SWAPPING", "NUMBERS", "LEARNING", "GROWS", "FOLLOW", "CONGRATS", "YOURSELF",
                   "THROUGH", "FOUR"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["إيميلك", "مزعجة", "شافها", "القواعد", "يغيّر", "يتعلم", "كومتين", "سليمة", "ويعدّ",
                                                    "اضغط", "ويوزن", "أسوأ", "يحشون", "الحشو", "خمس", "تدل", "تبديل", "بأرقام", "تكبّر",
                                                    "تابعنا", "مبروك", "بنفسك", "تمر", "أربع"]]}
    KEYS = {"ar_sa": {
        ("hook", "EMAIL"): "ايميلك", ("hook", "JUNK"): "مزعجة", ("hook", "SEEN"): "شافها",
        ("break1", "RULE"): "القواعد", ("break1", "CHANGING"): "يغير", ("break1", "WORD"): "كلمة", ("break1", "HOW"): "كيف",
        ("break1", "LEARN"): "يتعلم",
        ("fix1", "PILES"): "كومتين", ("fix1", "GOOD"): "سليمة", ("fix1", "JUNK"): "ومزعجة", ("fix1", "COUNTS"): "ويعد",
        ("fix1", "WORD"): "كلمة", ("fix1", "PILE"): "كومة",
        ("break2", "ALONE"): "الوحدة", ("break2", "BLUNT"): "تكفي", ("break2", "CLICK"): "اضغط", ("break2", "GOOD"): "سليمة",
        ("fix2", "WEIGHS"): "فيوزن", ("fix2", "MANY"): "كثيرة", ("fix2", "LOSING"): "وخسارة", ("fix2", "WORSE"): "اسوا",
        ("fix2", "JUNK"): "مزعجة",
        ("break3", "SPAMMERS"): "المزعجين", ("break3", "PAD"): "يحشون", ("break3", "RANDOM"): "عشوائية",
        ("fix3", "IGNORES"): "يتجاهل", ("fix3", "FILLER"): "الحشو", ("fix3", "FIFTEEN"): "خمس", ("fix3", "TELLING"): "تدل",
        ("break4", "SPAMMERS"): "المزعجين", ("break4", "TRICKS"): "حيلهم", ("break4", "SWAPPING"): "تبديل", ("break4", "LETTERS"): "الحروف",
        ("break4", "NUMBERS"): "بارقام",
        ("fix4", "LEARNING"): "يتعلم", ("fix4", "MARK"): "رسالة", ("fix4", "JUNK"): "مزعجة", ("fix4", "GROWS"): "تكبر",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "WEBCAM"): "كاميرا",
        ("reveal", "COUNTS"): "يعد", ("reveal", "JUNK"): "كومتين", ("reveal", "WEIGHS"): "ويوزن", ("reveal", "TELLING"): "اقواها",
        ("reveal", "NEW"): "جديدة",
        ("stat", "FOUR"): "اربع", ("stat", "1,750"): "الف",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PICTURES"): "صور", ("tag", "STILL"): "لسا", ("tag", "THROUGH"): "تمر"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: the first webcam"),
                   "stat": [("4", "JUNK MAILS GOT THROUGH"), ("~1,750", "JUNK MAILS IN ONE MONTH")],
                   "L": {"name": "SPAM FILTER", "spot": "YOUR EMAIL CAN SPOT JUNK", "never": "JUNK IT HAS NEVER SEEN BEFORE",
                         "rulec": "A RULE BLOCKS ONE WORD", "changec": "SPAMMERS CHANGE ONE WORD", "howc": "HOW CAN A FILTER LEARN WHAT JUNK IS?",
                         "ruleb": "BLOCK THE WORD", "blocked": "BLOCKED", "slips": "SLIPS PAST", "new": "NEW!",
                         "pilesc": "TWO PILES OF MAIL: GOOD AND JUNK", "countc": "COUNT EACH WORD IN EACH PILE", "goodl": "GOOD",
                         "junkl": "JUNK", "goodw": "GOOD", "junkw": "JUNK",
                         "bluntc": "ONE WORD ALONE IS BLUNT", "clickc": "BLOCKING THE WORD CLICK BLOCKS GOOD MAIL", "goodmail": "GOOD MAIL",
                         "weighc": "IT WEIGHS MANY WORDS AT ONCE", "worsec": "LOSING GOOD MAIL IS WORSE", "lose": "LOSE GOOD MAIL",
                         "let": "LET JUNK THROUGH",
                         "padc": "SPAMMERS PAD JUNK WITH RANDOM WORDS", "fillc": "IT IGNORES THE FILLER", "fiftc": "THE 15 MOST TELLING WORDS",
                         "tricksc": "SPAMMERS KEEP CHANGING TRICKS", "swapc": "LETTERS SWAPPED FOR NUMBERS",
                         "learnc": "SO IT KEEPS LEARNING", "markc": "YOU MARK A MAIL AS JUNK", "growc": "ITS JUNK PILE GROWS",
                         "report": "MARK AS JUNK", "plus1": "+1",
                         "rv1": "IT COUNTS WORDS IN BOTH PILES", "rv2": "THEN WEIGHS THE MOST TELLING ONES", "rv3": "IN A NEW MAIL",
                         "verdict": "JUNK", "newmail": "NEW MAIL",
                         "tag1": "YOUR UNCLE'S GOOD MORNING PICTURES", "tag2": "STILL GET THROUGH", "inboxl": "INBOX", "fifteen": "15",
                         "lunch_pre": "Lunch? ", "lunch_click": "Click", "lunch_rest": " to confirm", "oneword": "ONE WORD"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: أول كاميرا ويب"),
                      "stat": [("4", "رسائل مزعجة مرّت"), ("~1,750", "رسالة مزعجة في شهر")],
                      "L": {"name": "فلتر الرسائل المزعجة", "spot": "إيميلك يعرف الرسالة المزعجة", "never": "اللي ما شافها من قبل",
                            "rulec": "قاعدة تمنع كلمة وحدة", "changec": "المزعج يغيّر كلمة", "howc": "كيف يتعلم الفلتر وش المزعج؟",
                            "ruleb": "امنع الكلمة", "blocked": "ممنوعة", "slips": "تفلت", "new": "جديدة!",
                            "pilesc": "كومتين: سليمة ومزعجة", "countc": "يعدّ كل كلمة في كل كومة", "goodl": "سليمة",
                            "junkl": "مزعجة", "goodw": "سليمة", "junkw": "مزعجة",
                            "bluntc": "الكلمة الوحدة ما تكفي", "clickc": "منع كلمة اضغط يمنع رسائل سليمة", "goodmail": "رسالة سليمة",
                            "weighc": "يوزن كلمات كثيرة مع بعض", "worsec": "خسارة رسالة سليمة أسوأ", "lose": "خسارة رسالة سليمة",
                            "let": "مرور مزعجة",
                            "padc": "المزعجين يحشون بكلمات عشوائية", "fillc": "يتجاهل الحشو", "fiftc": "أقوى خمس عشرة كلمة",
                            "tricksc": "المزعجين يغيّرون حيلهم", "swapc": "تبديل الحروف بأرقام",
                            "learnc": "فيظل يتعلم", "markc": "علّمت الرسالة مزعجة", "growc": "كومة المزعج تكبر",
                            "report": "علّم مزعجة", "plus1": "+1",
                            "rv1": "يعدّ الكلمات في الكومتين", "rv2": "ويوزن أقواها", "rv3": "في رسالة جديدة",
                            "verdict": "مزعجة", "newmail": "رسالة جديدة",
                            "tag1": "صور صباح الخير من عمك", "tag2": "لسا تمر", "inboxl": "الوارد", "fifteen": "15",
                            "lunch_pre": "غداء؟ ", "lunch_click": "اضغط", "lunch_rest": " للتأكيد", "oneword": "كلمة وحدة"}}}
    CAMS = {"break1": ((540, 960, 1.0), (540, 955, 1.04))}
    TELL = ["FREE", "CLICK", "WIN", "PRIZE", "CASH", "NOW", "URGENT", "OFFER", "BONUS", "CLAIM", "DEAL", "LIMITED", "PAY", "MONEY", "GIFT"]
    FILL = ["cat", "lunch", "hello", "thanks", "weather", "meeting", "soon", "tea", "today", "hi", "note", "good", "week", "book", "sun"]
    WORDS = {"en": {"tell": TELL, "fill": FILL, "reveal": ("FREE", "CLICK", "LUNCH"), "pan": ("FREE", "CLICK", "WIN", "PRIZE"),
                    "table": ("click", "lunch")},
             "ar_sa": {"tell": ["مجاني", "اضغط", "اربح", "جائزة", "نقد", "الآن", "عاجل", "عرض", "مكافأة", "استلم", "صفقة", "محدود", "ادفع",
                                "مال", "هدية"],
                       "fill": ["قطة", "غداء", "مرحبا", "شكرا", "طقس", "اجتماع", "قريبا", "شاي", "اليوم", "هاي", "ملاحظة", "جيد", "أسبوع",
                                "كتاب", "شمس"],
                       "reveal": ("مجاني", "اضغط", "غداء"), "pan": ("مجاني", "اضغط", "اربح", "جائزة"), "table": ("اضغط", "غداء")}}

    def wd(self, name):
        """Example words in the viewer's language."""
        return self.WORDS["ar_sa" if self.rtl else "en"][name]

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "email": ("hook", "EMAIL", 0.1), "junk1": ("hook", "JUNK", 0.55), "seen": ("hook", "SEEN", 0.85),
            "rule": ("break1", "RULE", 0.2), "changing": ("break1", "CHANGING", 0.4), "word": ("break1", "WORD", 0.5),
            "how": ("break1", "HOW", 0.65), "learn": ("break1", "LEARN", 0.88),
            "piles": ("fix1", "PILES", 0.15), "good1": ("fix1", "GOOD", 0.3), "junk2": ("fix1", "JUNK", 0.42),
            "counts": ("fix1", "COUNTS", 0.55), "word2": ("fix1", "WORD", 0.78), "pile": ("fix1", "PILE", 0.95),
            "alone": ("break2", "ALONE", 0.2), "blunt": ("break2", "BLUNT", 0.35), "click": ("break2", "CLICK", 0.7),
            "good3": ("break2", "GOOD", 0.9),
            "weighs": ("fix2", "WEIGHS", 0.1), "many": ("fix2", "MANY", 0.3), "losing": ("fix2", "LOSING", 0.55),
            "worse": ("fix2", "WORSE", 0.75), "junk3": ("fix2", "JUNK", 0.95),
            "spam3": ("break3", "SPAMMERS", 0.1), "pad": ("break3", "PAD", 0.3), "random": ("break3", "RANDOM", 0.8),
            "ignores": ("fix3", "IGNORES", 0.1), "filler": ("fix3", "FILLER", 0.35), "fifteen": ("fix3", "FIFTEEN", 0.65),
            "telling": ("fix3", "TELLING", 0.85),
            "spam4": ("break4", "SPAMMERS", 0.1), "tricks": ("break4", "TRICKS", 0.4), "swapping": ("break4", "SWAPPING", 0.62),
            "letters": ("break4", "LETTERS", 0.78), "numbers": ("break4", "NUMBERS", 0.93),
            "learning": ("fix4", "LEARNING", 0.15), "mark": ("fix4", "MARK", 0.45), "junk4": ("fix4", "JUNK", 0.65),
            "grows": ("fix4", "GROWS", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "webcam": ("cta", "WEBCAM", 0.85),
            "counts5": ("reveal", "COUNTS", 0.1), "piles5": ("reveal", "JUNK", 0.45), "weighs5": ("reveal", "WEIGHS", 0.65),
            "telling5": ("reveal", "TELLING", 0.78), "new5": ("reveal", "NEW", 0.92),
            "four": ("stat", "FOUR", 0.5), "n1750": ("stat", "1,750", 0.8),
            "cong2": ("closer", "CONGRATS", 0.16),
            "pictures": ("tag", "PICTURES", 0.3), "still": ("tag", "STILL", 0.7), "through": ("tag", "THROUGH", 0.9)})
        chain(T, ["email", "junk1", "seen"], 0.5)
        chain(T, ["rule", "changing", "word", "how", "learn"], 0.5)
        chain(T, ["piles", "good1", "junk2", "counts", "word2", "pile"], 0.45)
        T["fix1end"] = min(T["pile"] + 1.0, s("break2") - 0.5)
        chain(T, ["alone", "blunt", "click", "good3"], 0.55)
        chain(T, ["weighs", "many", "losing", "worse", "junk3"], 0.5)
        T["fix2end"] = min(T["junk3"] + 0.9, s("break3") - 0.5)
        chain(T, ["spam3", "pad", "random"], 0.6)
        chain(T, ["ignores", "filler", "fifteen", "telling"], 0.55)
        T["fix3end"] = min(T["telling"] + 0.9, s("break4") - 0.5)
        chain(T, ["spam4", "tricks", "swapping", "letters", "numbers"], 0.5)
        chain(T, ["learning", "mark", "junk4", "grows"], 0.55)
        T["fix4end"] = min(T["grows"] + 0.9, e("fix4") - 0.2)
        chain(T, ["counts5", "piles5", "weighs5", "telling5", "new5"], 0.55)
        T["s1"] = max(T["four"], s("stat") + 1.0)
        T["s2"] = max(T["n1750"], T["s1"] + 1.8)
        chain(T, ["pictures", "still", "through"], 0.6)
        for lab, ph, d in (("break1", "inbox", 1), ("fix1", "piles", -1), ("break2", "weigh", 1), ("break3", "words", -1),
                           ("break4", "tricks", 1), ("cta", "inbox", -1), ("reveal", "piles", 1), ("stat", "stat", -1),
                           ("closer", "inbox", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["how"], T["fix1end"]), (T["click"], T["fix2end"]), (T["random"], T["fix3end"]), (T["numbers"], T["fix4end"])]
        self.shakes = [(T["how"] - 0.1, 0.3, 5), (T["pile"], 0.3, 4), (T["good3"] - 0.1, 0.3, 5), (T["junk3"], 0.3, 4),
                       (T["random"] - 0.1, 0.3, 5), (T["telling"], 0.3, 4), (T["numbers"] - 0.1, 0.3, 5), (T["grows"], 0.3, 4),
                       (T["new5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["through"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ set: inbox (hook, break1, cta, closer)
    def _inbox(self, c, t, k, flag, a=1.0):
        """The inbox panel: four mail rows; row 2 is the junk one once flag > 0."""
        gx, gy, gw, gh = 130, 560, 820, 560
        glass(c, gx, gy, gw, gh, r=26, a=a * clamp(k))
        for i in range(4):
            yy = gy + 90 + i * 128
            kk = clamp(k * 3 - i * 0.5)
            if kk <= 0.01:
                continue
            junk_row = i == 2
            f = flag if junk_row else 0.0
            c.save()
            c.translate(0, 0)
            c.drawRRect(rr(gx + 30, yy - 48, gw - 60, 100, 16), P(mix("#1E293B", "#4C1D1D", f), 0.9 * kk * a))
            c.drawRRect(rr(gx + 30, yy - 48, gw - 60, 100, 16), P(mix("#334155", JUNKC, f), 0.9 * kk * a, stroke=3))
            envelope(c, gx + 110, yy, 0.62, kk * a, col=mix("#F8FAFC", "#FCA5A5", f), rim=mix("#94A3B8", JUNKC, f))
            c.drawRRect(rr(gx + 190, yy - 24, 330 - (i % 2) * 80, 16, 8), P("#CBD5E1", 0.85 * kk * a))
            c.drawRRect(rr(gx + 190, yy + 8, 230 - (i % 3) * 40, 14, 7), P("#64748B", 0.85 * kk * a))
            if f > 0.01:
                self.say(c, "new", gx + gw - 230, yy - 14, 34, GOLD, a=f * a)
            c.restore()

    def draw_inbox(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("hook", "break1", "cta", "closer"):
            ph = "hook"
        self.post.light, self.post.rays, self.post.dust = (540, 720), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break1":
            kr = e_back(prog(t, s("break1") - 0.1, s("break1") + 0.45))
            c.save()
            c.translate(540, 700)
            c.scale(kr, kr)
            glass(c, -390, -70, 780, 140, r=24)
            self.say(c, "ruleb", -190, 14, 38, "#E2E8F0")
            word_chip(c, 160, 0, "FREE", 1.0, "junk", size=40)
            c.restore()
            m1 = e_io(prog(t, T["rule"] - 0.3, T["rule"] + 0.6))
            bl = e_back(prog(t, T["rule"] + 0.7, T["rule"] + 1.1))
            gone = prog(t, T["changing"] - 0.3, T["changing"] + 0.1)
            if m1 > 0.01 and gone < 0.99:
                mail_card(c, lerp(1250, 540, m1), 920, 560, 190, "FREE PRIZE!", (1 - gone), junk=0.6, size=44)
                if bl > 0.01:
                    c.save()
                    c.translate(540, 920)
                    c.rotate(-10)
                    c.scale(bl, bl)
                    c.drawRRect(rr(-130, -40, 260, 80, 12), P(JUNKC, 0.15 * (1 - gone)))
                    c.drawRRect(rr(-130, -40, 260, 80, 12), P(JUNKC, 0.95 * (1 - gone), stroke=8))
                    self.say(c, "blocked", 0, 16, 46, JUNKC, a=1 - gone)
                    c.restore()
            m2 = e_io(prog(t, T["changing"], T["changing"] + 0.9))
            if m2 > 0.01:
                mail_card(c, lerp(-300, 540, m2), 1060, 560, 190, "FR33 PRIZE!", 1.0, junk=0.0, size=44)
                if m2 > 0.9:
                    ksl = e_back(prog(t, T["word"], T["word"] + 0.4))
                    c.save()
                    c.translate(540, 1060)
                    c.rotate(8)
                    c.scale(ksl, ksl)
                    self.say(c, "slips", 0, -150, 40, WARN, a=clamp(ksl))
                    c.restore()
                    pth = skia.Path()
                    pth.moveTo(110, 770)
                    pth.cubicTo(30, 830, 30, 900, 200, 950)
                    dsh = P(WARN, 0.9 * clamp(ksl), stroke=7)
                    dsh.setPathEffect(skia.DashPathEffect.Make([14, 10], -t * 40))
                    c.drawPath(pth, dsh)
            self.q(c, t, T["how"], 900, 600, 190)
        else:
            k = e_back(prog(t, s("hook") - 0.2, s("hook") + 0.4)) if ph == "hook" else 1.0
            flag = e_out(prog(t, T["junk1"] - 0.1, T["junk1"] + 0.5)) if ph == "hook" else 1.0
            self._inbox(c, t, k, flag)
            if ph == "cta":
                kw = e_back(prog(t, T["webcam"] - 0.2, T["webcam"] + 0.5))
                webcam(c, 850, 436, 0.85 * kw, min(1.0, kw * 1.5))
            elif ph == "closer":
                for dx, dy, ss, ph_ in ((-420, -120, 1.0, 0.0), (420, -160, 0.8, 1.7), (-400, 340, 0.7, 3.1), (430, 330, 0.9, 2.2)):
                    star4(c, 540 + dx, 780 + dy, ss * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        c.restore()
        self.foot(c)

    def ui_inbox(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("spot", s("hook") + 0.1, CYAN, 48), ("never", T["junk1"], GOLD, 44)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("rulec", s("break1") + 0.1, CYAN, 50), ("changec", T["changing"], GOLD, 46), ("howc", T["how"], WARN, 42)], s("fix1") - 0.1)
            self.badge("alert", T["how"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["how"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: piles (fix1, reveal)
    def draw_piles(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("fix1", "reveal"):
            ph = "fix1"
        self.post.light, self.post.rays, self.post.dust = (540, 800), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "fix1":
            kg = e_out(prog(t, T["good1"] - 0.5, T["good1"] + 0.8))
            kj = e_out(prog(t, T["junk2"] - 0.5, T["junk2"] + 0.8))
            kp = e_back(prog(t, s("fix1") - 0.05, s("fix1") + 0.4))
            for x_, k_, col, key, ac in ((290, kg, "#F8FAFC", "goodl", GOODC), (790, kj, "#FCA5A5", "junkl", JUNKC)):
                if kp > 0.01:
                    pile(c, x_, 770, 5, col, min(1.0, kp * 1.5), t, k=max(k_, 0.34) * kp, sc=1.35)
                    self.say(c, key, x_, 890, 42, ac, a=clamp(kp))
            kc = e_out(prog(t, T["counts"] - 0.4, T["counts"] + 0.3))
            if kc > 0.01:
                glass(c, 110, 940, 860, 280, r=24, a=kc)
                rows = ((self.wd("table")[0], 0.06, 0.95), (self.wd("table")[1], 0.85, 0.0))
                for i, (w_, g_, j_) in enumerate(rows):
                    yy = 1010 + i * 115
                    tdraw(c, w_, 160, yy + 14, 40, "#F8FAFC", align="left", a=kc)
                    kb = e_out(prog(t, T["counts"] + 0.1 + 0.5 * i, T["counts"] + 1.2 + 0.5 * i))
                    c.drawRRect(rr(390, yy - 30, 380 * g_ * kb + 6, 24, 12), P(GOODC, 0.95 * kc))
                    c.drawRRect(rr(390, yy + 4, 380 * j_ * kb + 6, 24, 12), P(JUNKC, 0.95 * kc))
                    text(c, str(int(round(g_ * 9 * kb))), 380, yy - 8, 26, GOODC, "Poppins-Bold", align="right", a=kc)
                    text(c, str(int(round(j_ * 9 * kb))), 380, yy + 26, 26, JUNKC, "Poppins-Bold", align="right", a=kc)
        else:
            kn = e_back(prog(t, s("reveal") - 0.05, s("reveal") + 0.45))
            mail_card(c, 270, 740, 440, 200, self.L["newmail"], min(1.0, kn * 1.5), size=40, sk=kn)
            ws = self.wd("reveal")
            kinds = ("junk", "junk", "good")
            wd_ = [twidth(w_, 30) + 36 for w_ in ws]
            x0_ = 270 - (sum(wd_) + 2 * 14) / 2
            for i, (w_, kd) in enumerate(zip(ws, kinds)):
                kw = e_back(prog(t, T["counts5"] + 0.25 * i, T["counts5"] + 0.6 + 0.25 * i))
                word_chip(c, x0_ + sum(wd_[:i]) + 14 * i + wd_[i] / 2, 890, w_, 1.0, kd, size=30, k=kw)
            kb = e_io(prog(t, T["weighs5"] - 0.2, T["weighs5"] + 0.9))
            pans = balance(c, 760, 780, lerp(0, 8, kb), min(1.0, kn * 1.5), size=0.55)
            if kb > 0.01:
                self.say(c, "junkw", pans[1][0], pans[1][1] + 56, 32, JUNKC, a=clamp(kb))
                self.say(c, "goodw", pans[0][0], pans[0][1] + 56, 32, GOODC, a=clamp(kb))
                for i in range(3):
                    c.drawRRect(rr(pans[1][0] - 60 + i * 42, pans[1][1] - 40, 36, 38, 6), P(JUNKC, 0.95 * kb))
                c.drawRRect(rr(pans[0][0] - 20, pans[0][1] - 26, 40, 26, 6), P(GOODC, 0.95 * kb))
            kv = e_back(prog(t, T["new5"] - 0.1, T["new5"] + 0.4))
            if kv > 0.01:
                c.save()
                c.translate(540, 1110)
                c.rotate(-8)
                c.scale(kv, kv)
                c.drawRRect(rr(-170, -52, 340, 104, 14), P(JUNKC, 0.15))
                c.drawRRect(rr(-170, -52, 340, 104, 14), P(JUNKC, 0.95, stroke=9))
                self.say(c, "verdict", 0, 22, 62, JUNKC)
                c.restore()
        c.restore()
        self.foot(c)

    def ui_piles(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("pilesc", s("fix1") + 0.1, CYAN, 46), ("countc", T["counts"], GOLD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 46), ("rv2", T["weighs5"], GOLD, 44), ("rv3", T["new5"], PINK, 50)], s("stat") - 0.1)
            self.badge("check", T["new5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: weigh (break2, fix2)
    def draw_weigh(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break2", "fix2"):
            ph = "break2"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break2":
            k = e_back(prog(t, s("break2") - 0.1, s("break2") + 0.45))
            kb = e_back(prog(t, T["blunt"] - 0.1, T["blunt"] + 0.4))
            pre, wrd, rest = self.L["lunch_pre"], self.L["lunch_click"], self.L["lunch_rest"]
            mail_card(c, 540, 900, 700, 270, pre + wrd + rest, min(1.0, k * 1.5), size=38, sk=k)
            self.say(c, "goodmail", 540, 1090, 36, GOODC, a=clamp(k))
            kc = e_back(prog(t, T["click"] - 0.1, T["click"] + 0.4))
            if kc > 0.01:
                w_ = twidth(wrd, 38)
                if arabic.is_ar(wrd):
                    bx0 = 540 + 350 - 28 - twidth(pre, 38) - w_ - 4
                else:
                    bx0 = 540 - 350 + 28 + twidth(pre, 38) - 4
                c.drawRRect(rr(bx0, 900 + 135 - 60 - 40, w_ + 8, 56, 10), P(JUNKC, 0.35 * kc))
                c.drawRRect(rr(bx0, 900 + 135 - 60 - 40, w_ + 8, 56, 10), P(JUNKC, 0.95 * kc, stroke=5))
            kx = e_back(prog(t, T["good3"] - 0.2, T["good3"] + 0.4))
            if kx > 0.01:
                c.save()
                c.translate(740, 790)
                c.rotate(-12)
                c.scale(kx, kx)
                c.drawRRect(rr(-130, -40, 260, 80, 12), P(JUNKC, 0.15))
                c.drawRRect(rr(-130, -40, 260, 80, 12), P(JUNKC, 0.95, stroke=8))
                self.say(c, "blocked", 0, 16, 46, JUNKC)
                c.restore()
            if kb > 0.01:
                word_chip(c, 540, 660, self.L["oneword"], 1.0, "hot", size=34, k=kb)
        else:
            kin = e_back(prog(t, s("fix2") - 0.1, s("fix2") + 0.4))
            kt = e_io(prog(t, T["losing"] - 0.3, T["worse"] + 0.5))
            pans = balance(c, 540, 690, lerp(0, 9, kt), min(1.0, kin * 1.5), size=1.05)
            # many junk words pile up on the left pan; one good mail on the right pan outweighs them
            for i, w_ in enumerate(self.wd("pan")):
                kw = e_back(prog(t, T["weighs"] + 0.12 * i, T["weighs"] + 0.5 + 0.12 * i))
                word_chip(c, pans[0][0] + (-62 if i % 2 == 0 else 62), pans[0][1] - 34 - (i // 2) * 58, w_, 1.0, "junk", size=24, k=kw)
            kl = e_out(prog(t, T["losing"] - 0.1, T["losing"] + 0.5))
            kj = e_out(prog(t, T["junk3"] - 0.4, T["junk3"] + 0.3))
            if kl > 0.01:
                bx, by = pans[1]
                c.save()
                c.translate(bx, by - 72 - 200 * (1 - kl))
                c.scale(1.2, 1.2)
                c.drawRRect(rr(-80, -54, 160, 108, 12), P("#14532D", 0.95 * kl))
                c.drawRRect(rr(-80, -54, 160, 108, 12), P(GOODC, 0.95 * kl, stroke=5))
                envelope(c, 0, 0, 0.7, kl)
                c.restore()
                self.say(c, "lose", bx, by + 70, 30, GOODC, a=clamp(kl))
            if kj > 0.01:
                bx, by = pans[0]
                c.save()
                c.translate(bx, by - 158 - 120 * (1 - kj))
                c.scale(1.1, 1.1)
                c.drawRRect(rr(-50, -34, 100, 68, 10), P("#4C1D1D", 0.95 * kj))
                c.drawRRect(rr(-50, -34, 100, 68, 10), P(JUNKC, 0.95 * kj, stroke=4))
                envelope(c, 0, 0, 0.45, kj, col="#FCA5A5", rim=JUNKC)
                c.restore()
                self.say(c, "let", bx, by + 70, 30, JUNKC, a=clamp(kj))
        c.restore()
        self.foot(c)

    def ui_weigh(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("bluntc", s("break2") + 0.1, CYAN, 50), ("clickc", T["click"], WARN, 38)], s("fix2") - 0.1)
            self.badge("alert", T["good3"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["good3"], 1.0)
        else:
            self.seq([("weighc", s("fix2") + 0.1, CYAN, 46), ("worsec", T["worse"] - 0.3, GOLD, 46)], s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: words (break3, fix3)
    def draw_words(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break3", "fix3"):
            ph = "break3"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        rng = random.Random(21)
        order = list(range(30))
        rng.shuffle(order)
        words = [(w_, "tell") for w_ in self.wd("tell")] + [(w_, "fill") for w_ in self.wd("fill")]
        for slot, idx in enumerate(order):
            w_, kind = words[idx]
            col_, row_ = slot % 5, slot // 5
            x, y = 150 + col_ * 195, 650 + row_ * 90
            if ph == "break3":
                kk = e_back(prog(t, s("break3") + 0.05 + 0.03 * slot, s("break3") + 0.4 + 0.03 * slot))
                knd = "junk" if kind == "tell" else "dim"
                word_chip(c, x, y, w_, 1.0, "junk" if kind == "tell" and kk > 0 and t > T["pad"] + 0.2 else "dim", size=26, k=kk)
            else:
                kd = e_io(prog(t, T["filler"] - 0.1, T["filler"] + 0.6))
                kh = e_io(prog(t, T["fifteen"] - 0.2, T["fifteen"] + 0.5))
                if kind == "fill":
                    word_chip(c, x, y, w_, 1.0 - 0.75 * kd, "dim", size=26, k=1.0 - 0.15 * kd)
                else:
                    kk = "hot" if kh > 0.5 else "junk"
                    word_chip(c, x, y, w_, 1.0, kk, size=26, k=1.0 + 0.08 * kh)
        if ph == "fix3":
            kf = e_back(prog(t, T["fifteen"] - 0.1, T["fifteen"] + 0.4))
            if kf > 0.01:
                text(c, "15", 540, 596, 110 * kf, GOLD, "Poppins-Black", a=min(1.0, kf * 1.5), stroke_color="#0B0B0B", stroke_w=12)
        c.restore()
        self.foot(c)

    def ui_words(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("padc", s("break3") + 0.1, CYAN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["random"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["random"], 1.0)
        else:
            self.seq([("fillc", s("fix3") + 0.1, CYAN, 50), ("fiftc", T["fifteen"] - 0.2, GOLD, 48)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: tricks (break4, fix4)
    def draw_tricks(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self.phase(t)
        if ph not in ("break4", "fix4"):
            ph = "break4"
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        if ph == "break4":
            pairs = (("FREE", "FR33"), ("CLICK", "CL1CK"), ("WIN", "W1N"), ("CASH", "C4SH"))
            times = (T["tricks"], T["swapping"], T["letters"], T["numbers"])
            for i, ((a_, b_), tt) in enumerate(zip(pairs, times)):
                kk = e_back(prog(t, tt - 0.1, tt + 0.4))
                yy = 700 + i * 120
                if kk <= 0.01:
                    continue
                word_chip(c, 330, yy, a_, 1.0, "good", size=40, k=kk)
                c.drawLine(440, yy, 600, yy, P("#E2E8F0", 0.9 * clamp(kk), stroke=6))
                poly(c, [(600, yy - 16), (630, yy), (600, yy + 16)], "#E2E8F0", 0.9 * clamp(kk))
                word_chip(c, 780, yy, b_, 1.0, "junk", size=40, k=kk)
        else:
            km = e_back(prog(t, s("fix4") - 0.05, s("fix4") + 0.4))
            tm = T["mark"]
            fly = e_io(prog(t, tm + 0.4, tm + 1.1))
            mail_card(c, lerp(290, 790, fly), lerp(880, 925, fly), 460, 230, "FR33 PRIZE!", min(1.0, km * 1.5) * (1 - prog(t, tm + 0.95, tm + 1.2)),
                      junk=clamp(fly + 0.3 * prog(t, tm, tm + 0.4)), size=40, sk=lerp(km, 0.55, fly))
            kbn = e_back(prog(t, tm - 0.2, tm + 0.3)) * (1 - prog(t, tm + 0.5, tm + 0.8))
            if kbn > 0.01:
                c.save()
                c.translate(290, 700)
                c.scale(kbn, kbn)
                c.drawRRect(rr(-150, -36, 300, 72, 36), P(JUNKC, 1.0))
                self.say(c, "report", 0, 14, 34, "#FFFFFF")
                c.restore()
                finger(c, 445 + (1 - kbn) * 200, 700, 0.0, 0.5, kbn, 0.0, t)
            nf = 3 + 4 * e_out(prog(t, T["junk4"], T["grows"] + 0.2))
            n_i = int(math.ceil(nf))
            pile(c, 790, 1090, n_i, "#FCA5A5", min(1.0, km * 1.5), t, k=nf / n_i)
            self.say(c, "junkl", 790, 1200, 40, JUNKC, a=clamp(km))
            kp = e_back(prog(t, T["grows"] - 0.2, T["grows"] + 0.3))
            if kp > 0.01:
                self.say(c, "plus1", 940, 860, 70 * kp, GOLD, a=clamp(kp))
        c.restore()
        self.foot(c)

    def ui_tricks(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("tricksc", s("break4") + 0.1, CYAN, 48), ("swapc", T["swapping"], WARN, 48)], s("fix4") - 0.1)
            self.badge("alert", T["numbers"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["numbers"], 1.0)
        else:
            self.seq([("learnc", s("fix4") + 0.1, CYAN, 52), ("markc", T["mark"], GOLD, 46), ("growc", T["grows"] - 0.2, GOOD, 48)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        kf = e_back(prog(t, s("stat") + 0.05, s("stat") + 0.5))
        c.save()
        c.translate(540, 760)
        c.scale(kf, kf)
        c.translate(-540, -760)
        funnel(c, 540, 700)
        c.restore()
        rng = random.Random(5)
        through = [T["s1"] + 0.0, T["s1"] + 0.5, T["s1"] + 1.0, T["s1"] + 1.5]
        for i in range(34):
            u = (t * 0.55 + rng.random()) % 1.0
            x0 = 540 + rng.uniform(-300, 300)
            y = 560 + u * 190
            a_ = prog(t, s("stat") + 0.4, s("stat") + 0.8)
            if y > 700 + 10:
                a_ *= 0.0
            c.drawRRect(rr(x0 - 14, y - 10, 28, 20, 4), P(JUNKC, 0.9 * a_))
        for tt in through:
            u = prog(t, tt - 0.1, tt + 1.0)
            if 0 < u < 1:
                c.drawRRect(rr(540 - 12, lerp(560, 1100, e_io(u)) - 9, 24, 18, 4), P(JUNKC, 1.0))
        ki = e_back(prog(t, T["s1"] - 0.2, T["s1"] + 0.4))
        if ki > 0.01:
            c.save()
            c.translate(540, 1150)
            c.scale(ki, ki)
            c.drawRRect(rr(-130, -50, 260, 90, 18), P("#1E293B", 0.95))
            c.drawRRect(rr(-130, -50, 260, 90, 18), P("#94A3B8", 0.9, stroke=4))
            self.say(c, "inboxl", 0, 14, 34, "#E2E8F0")
            c.restore()
            n_in = sum(1 for tt in through if t > tt + 0.9)
            for i in range(n_in):
                c.drawCircle(-80 + i * 24, -62, 9, P(JUNKC, 1.0))
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 760), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        k = e_back(prog(t, s("tag") - 0.12, s("tag") + 0.4))
        funnel(c, 540, 660, a=min(1.0, k * 1.5) * 0.9)
        kc = e_io(prog(t, T["pictures"] - 0.3, T["still"] + 0.5))
        y = lerp(430, 1000, kc)
        sunrise_card(c, 540, y, 380 - 120 * kc * 0.0, 250, min(1.0, k * 1.5))
        kx = prog(t, T["still"] - 0.3, T["still"] + 0.3)
        for i in range(5):
            u = clamp((t - T["pictures"] - 0.15 * i) / 1.2)
            if 0 < u < 1:
                sd = -1 if i % 2 else 1
                c.save()
                c.translate(540 + sd * (60 + 260 * u), 520 + 160 * u - 60 * math.sin(u * 3.1))
                c.rotate(sd * u * 300)
                c.drawRRect(rr(-14, -10, 28, 20, 4), P(JUNKC, 1 - u))
                c.restore()
        ki = e_back(prog(t, T["still"] - 0.2, T["still"] + 0.4))
        c.save()
        c.translate(540, 1150)
        c.scale(min(1.0, k * 1.5), min(1.0, k * 1.5))
        c.drawRRect(rr(-190, -60, 380, 110, 20), P("#1E293B", 0.95))
        c.drawRRect(rr(-190, -60, 380, 110, 20), P("#94A3B8", 0.9, stroke=4))
        self.say(c, "inboxl", 0, 16, 40, "#E2E8F0")
        c.restore()
        kg = e_back(prog(t, T["through"] - 0.2, T["through"] + 0.4))
        check_mark(c, 860, 900, kg, 1.0, size=34, lw=15)
        if kg > 0.01:
            star4(c, 280, 760, 0.9 * kg, 0.9)
            star4(c, 800, 700, 0.7 * kg, 0.9)
        c.restore()
        self.foot(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["still"], GOOD, 54)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["email"], sfx.pop(5), -6), (T["junk1"], sfx.snap(6), -6),
              (T["junk1"] + 0.05, sfx.alarm(2, 900.0), -14), (T["seen"], sfx.sparkle(0.8, 8, 7), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["rule"], sfx.pop(25), -6), (T["rule"] + 0.8, sfx.thunk(26), -6),
               (T["changing"], sfx.whoosh(0.6, False, 27), -10), (T["word"], sfx.pop(28), -6), (T["how"], sfx.womp(), -10),
               (T["how"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["good1"], sfx.pop(31), -6), (T["junk2"], sfx.pop(32), -6),
               (T["counts"], sfx.pop(33), -6), (T["counts"] + 0.5, sfx.tick(), -10), (T["counts"] + 1.0, sfx.tick(), -10),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 37), -6), (T["blunt"], sfx.pop(38), -6), (T["click"], sfx.pop(39), -6),
               (T["good3"], sfx.thunk(40), -4), (T["good3"] + 0.05, sfx.womp(), -10), (T["good3"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6)]
        ev += [(T["weighs"] + 0.1 * i, sfx.pop(46 + i), -9) for i in range(6)]
        ev += [(T["losing"], sfx.thunk(47), -6), (T["worse"], sfx.creak(0.7, 48), -10), (T["junk3"], sfx.pop(49), -8),
               (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6)]
        ev += [(s("break3") + 0.05 + 0.09 * i, sfx.tick(), -16) for i in range(8)]
        ev += [(T["random"], sfx.womp(), -10), (T["random"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["filler"], sfx.hiss(0.7, 55), -14), (T["fifteen"], sfx.pop(56), -3),
               (T["fifteen"] + 0.1, sfx.sparkle(0.8, 8, 57), -9), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 60), -6), (T["tricks"], sfx.pop(61), -6), (T["swapping"], sfx.pop(62), -6),
               (T["letters"], sfx.pop(63), -6), (T["numbers"], sfx.womp(), -10), (T["numbers"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 64), -6), (T["mark"], sfx.click(65), -2), (T["mark"] + 0.5, sfx.whoosh(0.6, False, 66), -10),
               (T["junk4"], sfx.thunk(67), -6), (T["grows"], sfx.pop(68), -4), (T["grows"] + 0.1, sfx.sparkle(0.8, 8, 69), -10),
               (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["webcam"], sfx.pop(94), -6)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["counts5"], sfx.pop(96), -6), (T["weighs5"], sfx.creak(0.7, 97), -10),
               (T["new5"], sfx.thunk(98), -4), (T["new5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(T["s1"] + 0.5 * i + 0.9, sfx.pop(200 + i), -10) for i in range(4)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["pictures"], sfx.pop(105), -6), (T["still"], sfx.riser(0.7, 106), -14),
               (T["through"], sfx.pop(107), -2), (T["through"] + 0.05, sfx.sparkle(0.9, 12, 108), -8), (T["through"] + 0.2, sfx.ding(), -8)]
        return ev


NAME = "spamfilter"
EPISODE = SpamFilter
