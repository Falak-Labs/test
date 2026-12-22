"""Episode 187 - the shop security gate (STYLE v4, look 3).  A shop gate beeps because a tiny tag in your bag just rang like a bell: nobody
can watch every item, so a thin tag hides inside the label (a coil, a tiny plate, no battery); a tag with no battery cannot shout, so the gate
sends a radio wave and the tag rings back at one note, like a humming glass; a paid item would ring too, so at the till a pad hits the label
with a strong wave and a tiny part burns out; clothes need a tag that will not peel off, so a hard plastic tag clips on and only a tool at the
till lets it go.  One common kind rings about eight million times a second; the first tags came in 1964.
Made-up pictures only: no shop, no brand, no logo, no person's name.

Sets: front (hook: a shopper walks through the gate and it beeps; reveal: the gate and the ringing tag; closer: the gate glowing green),
shelf (break1: a long shelf and one pair of eyes; fix1: the label opens to show its coil and plate), ring (break2: a quiet tag;
fix2: the gate's wave and the tag ringing like a glass), till (break3: a paid bag still beeps; fix3: the pad zaps the label quiet),
hard (break4: a shirt and a label that peels off; fix4: a hard tag clips on, the tool at the till opens it), teaser (cta: a car keeps its
distance), stat (eight million rings a second; 1964), tag (the gate beeps as the shopper walks IN).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from b9util import *  # noqa: F401,F403
from enginevalve import eas_gate, shopper
from greenwave import car
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WALL = ("#1E2A4A", "#121A36")


def rf_tag(c, x, y, s=1.0, a=1.0, ring=0.0, dead=0.0, t=0.0, open_k=1.0):
    """The soft shop tag: a white label 240 x 300 at s = 1 with a square coil and a small plate (open_k shows the inside);
    ring 0..1 makes it glow and send rings; dead 0..1 burns a black mark on the plate and greys it."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-120, -150, 240, 300, 18), P("#F8FAFC", a))
    c.drawRRect(rr(-120, -150, 240, 300, 18), P(INK9, 0.85 * a, stroke=4))
    if open_k > 0.01:
        col = mix(GOLD, "#64748B", clamp(dead))
        ao = a * clamp(open_k)
        for i in range(5):
            d = 92 - i * 16
            c.drawRect(R(-d, -d - 20, 2 * d, 2 * d), P(col, ao, stroke=7))
        c.drawRRect(rr(-30, -50, 60, 60, 8), P(mix(CYAN, "#475569", clamp(dead)), ao))
        c.drawRRect(rr(-30, -50, 60, 60, 8), P(INK9, 0.8 * ao, stroke=3))
        if dead > 0.01:
            c.drawCircle(0, -20, 18 * clamp(dead), P("#111827", ao))
            add_glow(c, 0, -20, 50, ORG, 0.7 * ao * clamp(1.0 - abs(dead * 2 - 1.0)))
    for i in range(3):
        c.drawRect(R(-90, 100 + i * 14, 180 - 50 * i, 6), P("#94A3B8", 0.8 * a))
    if ring > 0.01:
        add_glow(c, 0, -20, 170, "#FDE68A", 0.45 * ring * a)
        for i in range(3):
            u = (t * 1.6 + i / 3.0) % 1.0
            c.drawCircle(0, -20, 140 + 120 * u, P(GOLD, 0.7 * (1 - u) * ring * a, stroke=6))
    c.restore()


def box_item(c, x, y, s=1.0, a=1.0, col="#60A5FA", tagged=0.0):
    """A product box 110 x 150 at s = 1, (x, y) = bottom middle; tagged shows a small white label on it."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-55, -150, 110, 150, 10), lin_paint(0, -150, 0, 0, [shade(col, 0.15), shade(col, -0.2)], None, a))
    c.drawRRect(rr(-55, -150, 110, 150, 10), P(INK9, 0.8 * a, stroke=3.5))
    c.drawRRect(rr(-35, -120, 70, 26, 6), P("#F8FAFC", 0.85 * a))
    if tagged > 0.01:
        c.drawRRect(rr(-24, -70, 48, 46, 5), P("#F8FAFC", a * tagged))
        c.drawRect(R(-15, -61, 30, 28), P(GOLD, a * tagged, stroke=3))
    c.restore()


def shelf(c, x0, x1, y, a=1.0):
    c.drawRRect(rr(x0, y, x1 - x0, 16, 6), P("#94A3B8", a))
    c.drawRRect(rr(x0, y, x1 - x0, 16, 6), P(INK9, 0.7 * a, stroke=3))


def wine_glass(c, x, y, s=1.0, a=1.0, hum=0.0, t=0.0):
    """A glass on its stem, (x, y) = the foot, 230 tall at s = 1; hum 0..1 draws its sound waves."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bowl = skia.Path()
    bowl.moveTo(-60, -230)
    bowl.cubicTo(-64, -150, -30, -120, 0, -118)
    bowl.cubicTo(30, -120, 64, -150, 60, -230)
    bowl.close()
    c.drawPath(bowl, P("#BAE6FD", 0.35 * a))
    c.drawPath(bowl, P("#E0F2FE", 0.95 * a, stroke=5))
    c.drawLine(0, -118, 0, -12, P("#E0F2FE", 0.95 * a, stroke=7))
    c.drawOval(R(-48, -16, 96, 20), P("#E0F2FE", 0.95 * a, stroke=5))
    if hum > 0.01:
        for sg in (-1, 1):
            for i in range(3):
                u = (t * 1.4 + i / 3.0) % 1.0
                rr_ = 80 + 90 * u
                c.drawArc(R(-rr_, -180 - rr_, 2 * rr_, 2 * rr_), -30 if sg > 0 else 150, 60, False, P(CYAN, 0.8 * (1 - u) * hum * a, stroke=6))
    c.restore()


def till_pad(c, x, y, s=1.0, a=1.0, zap=0.0, t=0.0):
    """The flat black pad by the till, 300 x 70 at s = 1; zap 0..1 lights it and sends a pulse up."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-150, -35, 300, 70, 16), lin_paint(0, -35, 0, 35, ["#334155", "#0F172A"], None, a))
    c.drawRRect(rr(-150, -35, 300, 70, 16), P(INK9, 0.85 * a, stroke=4))
    c.drawRRect(rr(-110, -18, 220, 12, 6), P(mix("#475569", ORG, clamp(zap)), a))
    if zap > 0.01:
        add_glow(c, 0, -20, 160, ORG, 0.55 * zap * a)
        for i in range(3):
            u = (t * 2.2 + i / 3.0) % 1.0
            c.drawLine(-80 + 80 * i, -40, -80 + 80 * i, -40 - 140 * u, P("#FDBA74", 0.8 * (1 - u) * zap * a, stroke=6))
    c.restore()


def shirt(c, x, y, s=1.0, a=1.0, col="#F472B6"):
    """A T-shirt laid flat, (x, y) = the middle, 300 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pts = [(-60, -140), (-150, -100), (-120, -40), (-90, -60), (-90, 140), (90, 140), (90, -60), (120, -40), (150, -100), (60, -140), (30, -120), (-30, -120)]
    pth = skia.Path()
    pth.moveTo(*pts[0])
    for p_ in pts[1:]:
        pth.lineTo(*p_)
    pth.close()
    c.drawPath(pth, lin_paint(0, -140, 0, 140, [shade(col, 0.15), shade(col, -0.2)], None, a))
    c.drawPath(pth, P(INK9, 0.8 * a, stroke=4))
    c.restore()


def hard_tag(c, x, y, s=1.0, a=1.0, open_k=0.0):
    """The hard plastic tag: a grey oval with a pin; open_k lifts the pin out."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(R(-70, -40, 140, 80), lin_paint(0, -40, 0, 40, ["#E2E8F0", "#94A3B8"], None, a))
    c.drawOval(R(-70, -40, 140, 80), P(INK9, 0.85 * a, stroke=4))
    c.drawCircle(0, 0, 16, P("#475569", a))
    py = -60 * clamp(open_k)
    c.drawLine(0, py - 34, 0, py + 10, P("#CBD5E1", a, stroke=8))
    c.drawCircle(0, py - 40, 12, P("#CBD5E1", a))
    c.restore()


def detacher(c, x, y, s=1.0, a=1.0, glow=0.0):
    """The tool at the till: a dark dome on a base, 200 wide at s = 1, (x, y) = the base middle."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-100, -30, 200, 30, 10), P("#1F2937", a))
    c.drawArc(R(-80, -110, 160, 160), 180, 180, True, P("#374151", a))
    c.drawArc(R(-80, -110, 160, 160), 180, 180, True, P(INK9, 0.8 * a, stroke=4))
    if glow > 0.01:
        add_glow(c, 0, -60, 120, GL, 0.5 * glow * a)
        c.drawCircle(0, -60, 16, P(GL, a * glow))
    c.restore()


def eyes_pair(c, x, y, s=1.0, a=1.0, look=0.0):
    """One worried pair of eyes that looks left and right (look -1..1)."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sg in (-1, 1):
        c.drawOval(R(sg * 52 - 40, -30, 80, 60), P("#F8FAFC", a))
        c.drawOval(R(sg * 52 - 40, -30, 80, 60), P(INK9, 0.85 * a, stroke=4))
        c.drawCircle(sg * 52 + 22 * look, 4, 14, P("#0B1220", a))
    c.restore()


class ShopGate(Room5, Mix, EpisodeV2):
    BUILD_NO = 187
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "SHOP SECURITY GATE", "ar_sa": "بوابة إنذار المحلات"}
    EMPH = {"en": ["GATE", "BEEPS", "TAG", "BELL", "WATCH", "ITEM", "PAY", "LABEL", "COIL", "PLATE", "BATTERY", "SHOUT", "HEAR", "RADIO",
                   "RINGS", "NOTE", "GLASS", "PAID", "BEEP", "TILL", "PAD", "BURNS", "QUIET", "CLOTHES", "PEEL", "HARD", "TOOL",
                   "FOLLOW", "CONGRATS", "YOURSELF", "MILLION", "WALK", "FORGOT"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["بوابة", "تصفّر", "ملصق", "الجرس", "يراقب", "غرض", "دفعت", "السعر", "سلك", "بطارية",
                                                    "يصارخ", "تسمعه", "راديو", "بنغمة", "كاسة", "الكاشير", "تحرق", "ويسكت", "الملابس",
                                                    "قاسية", "جهاز", "تابعنا", "ومبروك", "بنفسك", "ملايين", "داخل", "نسي"]]}
    KEYS = {"ar_sa": {
        ("hook", "GATE"): "بوابه", ("hook", "BEEPS"): "تصفر", ("hook", "TAG"): "ملصق", ("hook", "BELL"): "الجرس",
        ("break1", "NOBODY"): "محد", ("break1", "ITEM"): "غرض", ("break1", "GATE"): "طيب", ("break1", "KNOW"): "البوابه",
        ("fix1", "TAG"): "ملصق", ("fix1", "LABEL"): "السعر", ("fix1", "COIL"): "سلك", ("fix1", "PLATE"): "وقطعه", ("fix1", "BATTERY"): "بطاريه",
        ("break2", "SHOUT"): "يصارخ", ("break2", "HEAR"): "تسمعه",
        ("fix2", "RADIO"): "راديو", ("fix2", "RINGS"): "يرد", ("fix2", "NOTE"): "بنغمه", ("fix2", "GLASS"): "كاسه",
        ("break3", "PAID"): "دفعت", ("break3", "RING"): "بيرن", ("break3", "BEEP"): "ويصفر", ("break3", "DOOR"): "الباب",
        ("fix3", "TILL"): "الكاشير", ("fix3", "PAD"): "جهاز", ("fix3", "WAVE"): "موجه", ("fix3", "BURNS"): "تحرق", ("fix3", "QUIET"): "ويسكت",
        ("break4", "CLOTHES"): "الملابس", ("break4", "PEEL"): "تنشال",
        ("fix4", "HARD"): "فنركب", ("fix4", "CLIPS"): "قاسيه", ("fix4", "TOOL"): "يفكها", ("fix4", "GO"): "الكاشير",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CAR"): "سياره", ("cta", "DISTANCE"): "المسافه",
        ("reveal", "GATE"): "بوابه", ("reveal", "LISTENS"): "تسمع", ("reveal", "NOTE"): "بنغمه", ("reveal", "SILENCES"): "يسكته",
        ("reveal", "PAY"): "تدفع",
        ("stat", "MILLION"): "ملايين", ("stat", "SECOND"): "الثانيه", ("stat", "FIRST"): "واول", ("stat", "TAGS"): "ملصقات",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "BEEPS"): "وتصفر", ("tag", "WALK"): "داخل", ("tag", "ANOTHER"): "ثاني", ("tag", "FORGOT"): "نسي"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a car that keeps its distance"),
                   "stat": [("8 MILLION", "RINGS A SECOND"), ("1964", "THE FIRST TAGS")],
                   "L": {"name": "SHOP SECURITY GATE", "hookc": "A TINY TAG JUST RANG", "watchc": "NOBODY CAN WATCH EVERY ITEM",
                         "howc": "HOW DOES A GATE KNOW?", "insidec": "A COIL, A PLATE, NO BATTERY", "hidec": "A THIN TAG IN THE LABEL",
                         "shoutc": "NO BATTERY, NO SHOUT", "hearc": "HOW DOES THE GATE HEAR IT?", "wavec": "THE GATE SENDS A RADIO WAVE",
                         "notec": "THE TAG RINGS AT ONE NOTE", "paidc": "A PAID ITEM RINGS TOO", "zapc": "THE PAD BURNS IT QUIET",
                         "peelc": "A LABEL PEELS OFF", "hardc": "A HARD TAG CLIPS ON", "toolc": "ONLY THE TILL'S TOOL OPENS IT",
                         "rv1": "THE GATE LISTENS FOR ONE NOTE", "rv2": "PAYING SILENCES THE TAG", "tag1": "IT BEEPS AS YOU WALK IN",
                         "tag2": "ANOTHER SHOP FORGOT YOUR TAG",
                         "u_gate": "GATE", "u_tag": "TAG", "u_coil": "COIL", "u_plate": "PLATE", "u_nobat": "NO BATTERY", "u_wave": "RADIO WAVE",
                         "u_ring": "RING!", "u_paid": "PAID", "u_beep": "BEEP!", "u_pad": "PAD", "u_quiet": "QUIET", "u_hard": "HARD TAG",
                         "u_tool": "TOOL", "u_peel": "PEELS OFF", "u_in": "WALKING IN", "u_item": "ITEMS", "u_one": "ONE NOTE",
                         "u_radar": "RADAR"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: سيارة تحافظ على المسافة"),
                      "stat": [("8 ملايين", "رنّة في الثانية"), ("الستينات", "أول ملصقات")],
                      "L": {"name": "بوابة إنذار المحلات", "hookc": "ملصق صغير رنّ", "watchc": "محد يقدر يراقب كل غرض",
                            "howc": "كيف تعرف البوابة؟", "insidec": "سلك وقطعة، بدون بطارية", "hidec": "ملصق رفيع داخل السعر",
                            "shoutc": "بدون بطارية ما يصارخ", "hearc": "كيف تسمعه البوابة؟", "wavec": "البوابة ترسل موجة راديو",
                            "notec": "الملصق يرد بنغمة وحدة", "paidc": "اللي دفعت حقه يرنّ كمان", "zapc": "الجهاز يحرقه ويسكت",
                            "peelc": "الملصق ينشال", "hardc": "قطعة بلاستيك قاسية", "toolc": "ما يفكّها إلا جهاز الكاشير",
                            "rv1": "البوابة تسمع نغمة وحدة", "rv2": "لما تدفع يسكت الملصق", "tag1": "تصفّر لك وانت داخل",
                            "tag2": "محل ثاني نسي يسكّت ملصقك",
                            "u_gate": "البوابة", "u_tag": "ملصق", "u_coil": "سلك", "u_plate": "قطعة", "u_nobat": "بدون بطارية",
                            "u_wave": "موجة راديو", "u_ring": "رنّ!", "u_paid": "مدفوع", "u_beep": "صفّرت!", "u_pad": "الجهاز",
                            "u_quiet": "سكت", "u_hard": "قطعة قاسية", "u_tool": "جهاز الفك", "u_peel": "ينشال", "u_in": "داخل",
                            "u_item": "أغراض", "u_one": "نغمة وحدة", "u_radar": "رادار"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "gate1": ("hook", "GATE", 0.15), "beeps1": ("hook", "BEEPS", 0.3), "tag1": ("hook", "TAG", 0.55), "bell1": ("hook", "BELL", 0.92),
            "nobody2": ("break1", "NOBODY", 0.08), "item2": ("break1", "ITEM", 0.3), "gate2": ("break1", "GATE", 0.6), "pay2": ("break1", "KNOW", 0.9),
            "tag3": ("fix1", "TAG", 0.2), "label3": ("fix1", "LABEL", 0.4), "coil3": ("fix1", "COIL", 0.6), "plate3": ("fix1", "PLATE", 0.75),
            "bat3": ("fix1", "BATTERY", 0.95),
            "shout4": ("break2", "SHOUT", 0.4), "hear4": ("break2", "HEAR", 0.85),
            "radio5": ("fix2", "RADIO", 0.25), "rings5": ("fix2", "RINGS", 0.5), "note5": ("fix2", "NOTE", 0.7), "glass5": ("fix2", "GLASS", 0.92),
            "paid6": ("break3", "PAID", 0.25), "ring6": ("break3", "RING", 0.5), "beep6": ("break3", "BEEP", 0.75), "door6": ("break3", "DOOR", 0.92),
            "till7": ("fix3", "TILL", 0.1), "pad7": ("fix3", "PAD", 0.25), "wave7": ("fix3", "WAVE", 0.45), "burns7": ("fix3", "BURNS", 0.7),
            "quiet7": ("fix3", "QUIET", 0.95),
            "clothes8": ("break4", "CLOTHES", 0.3), "peel8": ("break4", "PEEL", 0.85),
            "hard9": ("fix4", "HARD", 0.2), "clips9": ("fix4", "CLIPS", 0.45), "tool9": ("fix4", "TOOL", 0.7), "go9": ("fix4", "GO", 0.95),
            "follow": ("cta", "FOLLOW", 0.1), "car10": ("cta", "CAR", 0.7), "next10": ("cta", "DISTANCE", 0.9),
            "gate11": ("reveal", "GATE", 0.1), "listens11": ("reveal", "LISTENS", 0.25), "note11": ("reveal", "NOTE", 0.5),
            "silences11": ("reveal", "SILENCES", 0.8), "pay11": ("reveal", "PAY", 0.95),
            "million12": ("stat", "MILLION", 0.3), "second12": ("stat", "SECOND", 0.45), "first12": ("stat", "FIRST", 0.7), "tags12": ("stat", "TAGS", 0.85),
            "cong13": ("closer", "CONGRATS", 0.16),
            "beeps14": ("tag", "BEEPS", 0.2), "walk14": ("tag", "WALK", 0.35), "another14": ("tag", "ANOTHER", 0.6), "forgot14": ("tag", "FORGOT", 0.8)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["gate1", "beeps1", "tag1", "bell1"], 0.4)
        chain(T, ["nobody2", "item2", "gate2", "pay2"], 0.5)
        chain(T, ["tag3", "label3", "coil3", "plate3", "bat3"], 0.4)
        chain(T, ["shout4", "hear4"], 0.6)
        chain(T, ["radio5", "rings5", "note5", "glass5"], 0.5)
        chain(T, ["paid6", "ring6", "beep6", "door6"], 0.4)
        chain(T, ["till7", "pad7", "wave7", "burns7", "quiet7"], 0.4)
        chain(T, ["clothes8", "peel8"], 0.6)
        chain(T, ["hard9", "clips9", "tool9", "go9"], 0.5)
        chain(T, ["gate11", "listens11", "note11", "silences11", "pay11"], 0.4)
        chain(T, ["million12", "second12", "first12", "tags12"], 0.4)
        chain(T, ["beeps14", "walk14", "another14", "forgot14"], 0.4)
        T["f1end"] = min(T["bat3"] + 1.5, s("break2") - 0.5)
        T["f2end"] = min(T["glass5"] + 1.5, s("break3") - 0.5)
        T["f3end"] = min(T["quiet7"] + 1.2, s("break4") - 0.5)
        T["f4end"] = min(T["go9"] + 1.4, s("cta") - 0.5)
        T["s1"] = max(T["million12"], s("stat") + 0.9)
        T["s2"] = max(T["first12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "shelf", 1), ("break2", "ring", -1), ("break3", "till", 1), ("break4", "hard", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["pay2"], T["f1end"]), (T["hear4"], T["f2end"]), (T["beep6"], T["f3end"]), (T["peel8"], T["f4end"])]
        self.shakes = [(T["beeps1"], 0.3, 4), (T["pay2"], 0.25, 3), (T["f1end"], 0.3, 4), (T["hear4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["beep6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["peel8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6), (T["beeps14"], 0.3, 5)]

    # ------------------------------------------------------------------ small pieces
    def _kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def _lab(self, c, key, x, y, size, col, k, a, tx=None, ty=None, ax=None, ay=None):
        if k <= 0.02:
            return
        self.say(c, key, x, y, size, col, a=clamp(k * 1.5) * a)
        if tx is not None:
            arrow(c, ax if ax is not None else x, ay if ay is not None else y + 14, tx, ty, col, 0.9 * a * clamp(k), w=6, head=16)

    def _pill(self, c, key, x, y, col, k, a, w=260):
        if k <= 0.02:
            return
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-w / 2, -40, w, 80, 40), P(col, a))
        c.drawRRect(rr(-w / 2, -40, w, 80, 40), P("#0B1220", 0.85 * a, stroke=4))
        self.say(c, key, 0, 14, 40, "#0B1220", a=a)
        c.restore()

    def _floor_line(self, c, a, y=1120):
        c.drawRect(R(50, y, 980, 80), lin_paint(0, y, 0, 1200, ["#334155", "#1E293B"], None, a))
        c.drawRect(R(50, y - 4, 980, 6), P("#64748B", a))

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        s = self.tl.s
        ph = self._begin(c, t, self.phase(t), ("hook", "reveal", "closer"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        self._floor_line(c, a)
        if ph == "hook":
            self._front_hook(c, t, k, a)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a):
        T, s = self.T, self.tl.s
        t0 = s("hook")
        wx = lerp(150.0, 560.0, e_io(prog(t, t0, T["beeps1"] + 0.1))) + 30.0 * e_out(prog(t, T["beeps1"], T["beeps1"] + 1.0))
        alarm = clamp(prog(t, T["beeps1"] - 0.05, T["beeps1"] + 0.15))
        eas_gate(c, 540, 1120, 1.15, a, t, alarm=alarm)
        shopper(c, wx, 1120, 1.2, a, t, walk=1.0 - 0.9 * alarm)
        kt = clamp(self._kk(t, "tag1", 0.45))
        if kt > 0.02:
            tx, ty = wx + 70 * 1.2, 1120 - 160 * 1.2
            c.drawCircle(tx, ty, 46 * kt, P(GOLD, 0.95 * a * kt, stroke=7))
            add_glow(c, tx, ty, 120, "#FDE68A", 0.6 * a * kt)
            self._lab(c, "u_tag", 880, 700, 40, GOLD, kt, a, tx=tx + 30, ty=ty - 40, ax=860, ay=720)
        kb = clamp(self._kk(t, "bell1", 0.45))
        if kb > 0.02:
            self._lab(c, "u_ring", 230, 700, 52, RL, kb, a)

    def _front_reveal(self, c, t, k, a):
        T, s = self.T, self.tl.s
        t0 = min(T["gate11"], s("reveal") + 0.2)
        kg = clamp(e_back(prog(t, t0 - 0.1, t0 + 0.5)))
        eas_gate(c, 360, 1120, 0.95 * kg, a * clamp(kg * 1.5), t, alarm=0.0)
        if kg > 0.5:
            self._lab(c, "u_gate", 360, 640, 38, CYAN, kg, a)
        kn = clamp(self._kk(t, "note11", 0.45))
        ks = clamp(self._kk(t, "silences11", 0.45))
        rf_tag(c, 790, 840, 0.9 * clamp(self._kk(t, "listens11", 0.5)), a, ring=kn * (1.0 - ks), dead=ks, t=t)
        if kn > 0.02:
            self._lab(c, "u_one", 790, 1060, 36, GOLD, kn, a)
        if ks > 0.02:
            self._pill(c, "u_quiet", 790, 1140, GL, ks, a, w=220)

    def _front_closer(self, c, t, k, a):
        eas_gate(c, 540, 1120, 1.2 * clamp(k), a, t, alarm=0.0)
        rf_tag(c, 540, 860, 0.7 * clamp(k), a, ring=0.6 + 0.4 * math.sin(t * 3.0), t=t)
        for dx, dy, ss_, ph_ in ((-400, -240, 1.0, 0.0), (390, -260, 0.8, 1.7), (-390, 120, 0.7, 3.1), (400, 140, 0.9, 2.2)):
            star4(c, 540 + dx, 850 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["silences11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=58)

    # ------------------------------------------------------------------ set: shelf (break1: nobody can watch every item; fix1: a tag in the label)
    def draw_shelf(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break1", "fix1"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        cols = ("#60A5FA", "#F472B6", "#34D399", "#FBBF24", "#A78BFA", "#FB923C", "#38BDF8")
        if first:
            ki = clamp(kk("item2", 0.6))
            for row, yb in enumerate((860, 1100)):
                shelf(c, 80, 1000, yb, a)
                for i in range(7):
                    kx = clamp(prog(ki, i / 10.0, i / 10.0 + 0.4)) if row == 1 else clamp(k)
                    box_item(c, 140 + 133 * i, yb, 0.9 * kx, a, col=cols[(i + row * 3) % 7])
            look = math.sin((t - s("break1")) * 3.0)
            eyes_pair(c, 540, 650, clamp(kk("nobody2", 0.5)) * 1.1, a, look=look)
            kq = clamp(kk("pay2", 0.45))
            if kq > 0.02:
                self.q(c, t, T["pay2"], 900, 660, 130)
        else:
            kt = clamp(kk("tag3", 0.5))
            box_item(c, 250, 1100, 2.2, a, col="#60A5FA", tagged=1.0)
            kl = clamp(kk("label3", 0.5))
            if kl > 0.02:
                arrow(c, 300, 1000, 560, 860, GOLD, 0.9 * a * kl, w=6, head=18)
            rf_tag(c, 760, 860, 1.05 * kt, a * clamp(kt * 1.5), open_k=clamp(kk("coil3", 0.5)))
            kc_ = clamp(kk("coil3"))
            if kc_ > 0.02:
                self._lab(c, "u_coil", 760, 640, 38, GOLD, kc_, a, tx=700, ty=716, ax=730, ay=652)
            kp = clamp(kk("plate3"))
            if kp > 0.02:
                self._lab(c, "u_plate", 960, 760, 34, CYAN, kp, a, tx=800, ty=840, ax=930, ay=780)
            kb = clamp(kk("bat3", 0.45))
            if kb > 0.02:
                battery_icon(c, 260, 700, 0.6 * kb, a * clamp(kb * 1.5))
                no_sign(c, 260, 700, 80 * kb, a)
                self._lab(c, "u_nobat", 260, 820, 34, RL, kb, a)
        self._end(c)

    def ui_shelf(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("watchc", s("break1") + 0.1, CYAN, 42), ("howc", T["gate2"] - 0.3, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["pay2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["pay2"] + 0.1, 1.0)
        else:
            self.seq([("hidec", s("fix1") + 0.1, CYAN, 42), ("insidec", T["coil3"] - 0.3, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: ring (break2: no battery, no shout; fix2: the wave and the ringing glass)
    def draw_ring(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            rf_tag(c, 540, 860, 1.1 * clamp(k), a, open_k=1.0)
            ksh = clamp(kk("shout4", 0.45))
            if ksh > 0.02:
                no_sign(c, 820, 700, 60 * ksh, a)
                self._lab(c, "u_nobat", 820, 800, 34, RL, ksh, a)
            kq = clamp(kk("hear4", 0.45))
            if kq > 0.02:
                self.q(c, t, T["hear4"], 250, 720, 150)
        else:
            kr = clamp(kk("radio5", 0.5))
            eas_gate(c, 230, 1150, 0.7, a, t, alarm=0.0)
            if kr > 0.02:
                for i in range(3):
                    sine_line(c, 400, 780 + 60 * i, 250 * kr, 16, 3, a * 0.8, col=CYAN, lw=6.0, phase=t * 6.0 + i)
                self._lab(c, "u_wave", 520, 680, 36, CYAN, kr, a)
            kg = clamp(kk("rings5", 0.5))
            rf_tag(c, 820, 840, 0.7, a, ring=kg, t=t)
            kn = clamp(kk("note5"))
            if kn > 0.02:
                self._lab(c, "u_one", 820, 1040, 36, GOLD, kn, a)
            kgl = clamp(kk("glass5", 0.5))
            if kgl > 0.02:
                wine_glass(c, 560, 1160, 0.75 * kgl, a * clamp(kgl * 1.5), hum=kgl, t=t)
        self._end(c)

    def ui_ring(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("shoutc", s("break2") + 0.1, CYAN, 44), ("hearc", T["hear4"] - 0.3, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["hear4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["hear4"] + 0.1, 1.0)
        else:
            self.seq([("wavec", s("fix2") + 0.1, CYAN, 42), ("notec", T["note5"] - 0.3, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: till (break3: a paid item rings too; fix3: the pad burns it quiet)
    def draw_till(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            self._floor_line(c, a)
            alarm = clamp(prog(t, T["beep6"] - 0.05, T["beep6"] + 0.15))
            eas_gate(c, 620, 1120, 1.0 * clamp(k), a, t, alarm=alarm)
            wx = lerp(200.0, 620.0, e_io(prog(t, s("break3"), T["beep6"] + 0.1)))
            shopper(c, wx, 1120, 1.1 * clamp(k), a, t, walk=1.0 - 0.9 * alarm)
            kp = clamp(kk("paid6", 0.45))
            if kp > 0.02:
                self._pill(c, "u_paid", 230, 680, GL, kp, a, w=220)
            kb = clamp(kk("beep6", 0.45))
            if kb > 0.02:
                self._lab(c, "u_beep", 880, 680, 52, RL, kb, a)
        else:
            kpd = clamp(kk("pad7", 0.5))
            c.drawRRect(rr(90, 1020, 900, 160, 20), P("#334155", a))
            c.drawRRect(rr(90, 1020, 900, 160, 20), P(INK9, 0.8 * a, stroke=4))
            zap = clamp(prog(t, T["wave7"] - 0.1, T["wave7"] + 0.2)) * (1.0 - clamp(prog(t, T["quiet7"], T["quiet7"] + 0.6)))
            till_pad(c, 540, 1010, 1.2 * kpd, a * clamp(kpd * 1.5), zap=zap, t=t)
            dead = clamp(prog(t, T["burns7"] - 0.1, T["burns7"] + 0.4))
            ty = lerp(760.0, 820.0, clamp(kk("till7", 0.6)))
            rf_tag(c, 540, ty, 0.7, a, ring=0.0, dead=dead, t=t)
            if kpd > 0.02:
                self._lab(c, "u_pad", 880, 960, 36, ORG, kpd, a, tx=730, ty=1000, ax=850, ay=980)
            kq = clamp(kk("quiet7", 0.45))
            if kq > 0.02:
                self._pill(c, "u_quiet", 220, 720, GL, kq, a, w=220)
                check_mark(c, 220, 820, kq, a, size=30, lw=12)
        self._end(c)

    def ui_till(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("paidc", s("break3") + 0.1, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["beep6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["beep6"] + 0.1, 1.0)
        else:
            self.seq([("zapc", s("fix3") + 0.1, GOOD, 44)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: hard (break4: a label peels off clothes; fix4: the hard tag and the tool)
    def draw_hard(self, c, t):
        T, s = self.T, self.tl.s
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            shirt(c, 450, 860, 1.4 * clamp(k), a)
            pe = e_io(prog(t, T["peel8"] - 0.4, T["peel8"] + 0.5))
            c.save()
            c.translate(560 + 200 * pe, 900 - 120 * pe)
            c.rotate(35.0 * pe)
            rf_tag(c, 0, 0, 0.42, a, open_k=1.0)
            c.restore()
            if pe > 0.05:
                self._lab(c, "u_peel", 830, 700, 38, RL, clamp(pe * 2), a)
        else:
            shirt(c, 360, 860, 1.25, a, col="#F472B6")
            kh = clamp(kk("hard9", 0.5))
            op = clamp(prog(t, T["tool9"] + 0.2, T["go9"]))
            hx = lerp(420.0, 780.0, e_io(prog(t, T["tool9"] - 0.4, T["tool9"] + 0.3)))
            hy = lerp(960.0, 900.0, e_io(prog(t, T["tool9"] - 0.4, T["tool9"] + 0.3)))
            kt = clamp(kk("tool9", 0.5))
            if kt > 0.02:
                detacher(c, 780, 1060, 1.1 * kt, a * clamp(kt * 1.5), glow=op)
            hard_tag(c, hx, hy, 1.1 * kh, a * clamp(kh * 1.5), open_k=op)
            kc_ = clamp(kk("clips9"))
            if kc_ > 0.02:
                self._lab(c, "u_hard", 360, 660, 36, GOLD, kc_, a, tx=hx - 40, ty=hy - 60, ax=380, ay=680)
            if kt > 0.02:
                self._lab(c, "u_tool", 860, 1140, 34, GL, kt, a)
        self._end(c)

    def ui_hard(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("peelc", s("break4") + 0.1, WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["peel8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["peel8"] + 0.1, 1.0)
        else:
            self.seq([("hardc", s("fix4") + 0.1, CYAN, 44), ("toolc", T["tool9"] - 0.3, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: a car that keeps its distance)
    def draw_teaser(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        c.drawRect(R(50, 1000, 980, 200), P("#1F2937", a))
        for i in range(6):
            xx = (i * 200 - (t * 260) % 200) + 60
            c.drawRect(R(xx, 1092, 90, 10), P("#E5E7EB", 0.7 * a))
        g = clamp(prog(t, T["car10"] - 0.1, T["car10"] + 0.35))
        car(c, 300, 1060, 1.3 * clamp(k), col="#38BDF8", a=a)
        car(c, 760, 1060, 1.3 * clamp(k), col="#F472B6", a=a)
        if g > 0.02:
            for i in range(3):
                u = (t * 1.5 + i / 3.0) % 1.0
                c.drawArc(R(430 + 200 * u - 60, 1000 - 60, 120, 120), -40, 80, False, P(CYAN, 0.8 * (1 - u) * g * a, stroke=6))
        kn = clamp(prog(t, T["next10"] - 0.1, T["next10"] + 0.35))
        if kn > 0.02:
            arrow(c, 440, 920, 640, 920, GOLD, a * kn, w=7, head=20)
            arrow(c, 640, 920, 440, 920, GOLD, a * kn, w=7, head=20)
        self._end(c)

    # ------------------------------------------------------------------ set: stat (8 million rings a second; the first tags in 1964)
    def draw_stat(self, c, t):
        T, s = self.T, self.tl.s
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        x1, x2 = self.STAT_XS[1 if self.rtl else 0]
        k1 = clamp(e_back(prog(t, s("stat") - 0.1, s("stat") + 0.5)))
        rf_tag(c, x1, 900, 0.85 * k1, a, ring=clamp(prog(t, T["s1"] - 0.2, T["s1"] + 0.3)), t=t)
        k2 = clamp(e_back(prog(t, T["s2"] - 0.3, T["s2"] + 0.3)))
        if k2 > 0.02:
            box_item(c, x2, 1080, 1.4 * k2, a * clamp(k2 * 1.5), col="#A78BFA", tagged=1.0)
            for dx, dy, ss_, ph_ in ((-150, -360, 0.6, 0.0), (150, -330, 0.5, 1.7)):
                star4(c, x2 + dx, 1080 + dy, ss_ * k2 * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (it beeps as you walk IN)
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.2, s("tag") + 0.3))
        a = clamp(k * 1.5)
        self._floor_line(c, a)
        alarm = clamp(prog(t, T["beeps14"] - 0.05, T["beeps14"] + 0.15))
        eas_gate(c, 540, 1120, 1.1, a, t, alarm=alarm)
        wx = lerp(980.0, 600.0, e_io(prog(t, s("tag"), T["beeps14"] + 0.1)))
        c.save()
        c.translate(wx, 0)
        c.scale(-1, 1)
        shopper(c, 0, 1120, 1.15, a, t, walk=1.0 - 0.9 * alarm)
        c.restore()
        kin = clamp(self._kk(t, "walk14", 0.45))
        if kin > 0.02:
            self._pill(c, "u_in", 250, 700, CYAN, kin, a, w=280)
        kf = clamp(self._kk(t, "forgot14", 0.45))
        if kf > 0.02:
            self.q(c, t, T["forgot14"], 250, 900, 120)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["another14"] - 0.2, CYAN, 42)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 1871), -10), (0.1, sfx.pop(1872), -6), (T["gate1"], sfx.pop(1873), -6),
              (T["beeps1"], sfx.alarm(3, 1500.0), -12), (T["tag1"], sfx.pop(1874), -6), (T["bell1"], sfx.ding(), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 1875), -6), (T["nobody2"], sfx.pop(1876), -6), (T["item2"], sfx.pop(1877), -6),
               (T["pay2"], sfx.pop(1878), -6), (T["pay2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 1879), -6), (T["tag3"], sfx.pop(1880), -6), (T["coil3"], sfx.pop(1881), -6),
               (T["plate3"], sfx.pop(1882), -6), (T["bat3"], sfx.buzz(0.3), -14), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 1883), -6), (T["shout4"], sfx.pop(1884), -6), (T["hear4"], sfx.womp(), -10)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 1885), -6), (T["radio5"], sfx.pop(1886), -6), (T["rings5"], sfx.ding(), -8),
               (T["glass5"], sfx.chime(), -6), (T["f2end"], sfx.ding(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 1887), -6), (T["paid6"], sfx.pop(1888), -6), (T["beep6"], sfx.alarm(3, 1500.0), -12),
               (T["beep6"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 1889), -6), (T["pad7"], sfx.pop(1890), -6), (T["wave7"], sfx.buzz(0.4), -14),
               (T["burns7"], sfx.click(1891), -4), (T["quiet7"], sfx.pop(1892), -6), (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 1893), -6), (T["clothes8"], sfx.pop(1894), -6), (T["peel8"], sfx.womp(), -10)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 1895), -6), (T["hard9"], sfx.pop(1896), -6), (T["clips9"], sfx.click(1897), -4),
               (T["tool9"], sfx.pop(1898), -6), (T["go9"], sfx.click(1899), -4), (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(1900), 0), (T["follow"] - 0.15, sfx.pop(1901), -4), (T["car10"], sfx.pop(1902), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 1903), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 1904), -6), (min(T["gate11"], s("reveal") + 0.2) + 0.05, sfx.pop(1905), -6),
               (T["note11"], sfx.ding(), -8), (T["silences11"], sfx.pop(1906), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 1907), -6), (T["s1"], sfx.pop(1908), -3), (T["s2"], sfx.pop(1909), -3),
               (T["s1"] + 0.3, sfx.riser(1.8, 1910), -14), (T["s2"] + 0.2, sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(1911), -2), (T["cong2"], sfx.sparkle(1.4, 18, 1912), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 1913), -6), (T["beeps14"], sfx.alarm(3, 1500.0), -12), (T["walk14"], sfx.pop(1914), -6),
               (T["forgot14"], sfx.womp(), -10)]
        return ev


NAME = "shopgate"
EPISODE = ShopGate
