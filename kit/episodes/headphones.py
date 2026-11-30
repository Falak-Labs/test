"""Episode 122 - noise-cancelling headphones (HowStuffWorks, MakeTechEasier 2026, the Broadcast Bridge, AOPA 2014: a
microphone listens to the noise, the electronics make the same wave turned upside down (180 degrees out of phase) and
the speaker plays it, so crest meets trough: destructive interference; it must come within a fraction of a
millisecond, so it works best on low, steady sounds with long waves (a 100 Hz hum is about 3.4 m long), while the ear
cushions block the higher sounds passively; an engineer sketched the idea on a 1978 flight from Zurich to Boston and the
first headsets were for pilots.)  v2 look, look-3 finish. Plain headphones, no brand or logo, no faces.

Sets: cabin (hook: a passenger in a window seat, the engine's red wave meets a blue flipped wave at the ear cup and the
inside goes flat; break1: the hum soaks through the pad; cta; closer, for the cover), cup (fix1: air pushing and pulling,
a microphone on the cup; break2: the hum changing; fix2: a chip copies and flips the wave, the speaker plays it), timing
(break3: a copy a little late adds noise; fix3: a long slow wave barely minds the same delay), cushion (break4: fast
high sounds outrun the chip; fix4: the soft cushions block them like earmuffs), sum (reveal: push meets pull, the air
stays still; stat: the 1978 sketch and the pilots), tag (a jet hushed, mom's dinner call still gets through).
"""
from v2_base import *  # noqa: F401,F403

NOISE = "#F87171"
ANTI = "#60A5FA"
CALM = "#A7F3D0"
CUP = ("#334155", "#1E293B", "#475569")
FOAM = "#64748B"
SKIN = "#D9A77E"
HAIR = "#2B2118"


def wave_path(x0, x1, y, amp, wl, phase=0.0, step=4.0, env=None):
    """A sine wave from x0 to x1 around y; env(x) -> 0..1 scales the height along the way."""
    pth = skia.Path()
    n = max(2, int(abs(x1 - x0) / step))
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        k = env(x) if env else 1.0
        yy = y - amp * k * math.sin((x - x0) / wl * math.tau + phase)
        if i == 0:
            pth.moveTo(x, yy)
        else:
            pth.lineTo(x, yy)
    return pth


def draw_wave(c, x0, x1, y, amp, wl, phase, col, w=8, a=1.0, env=None, glow=True):
    if a <= 0 or x1 <= x0:
        return
    pth = wave_path(x0, x1, y, amp, wl, phase, env=env)
    if glow:
        c.drawPath(pth, P(col, 0.3 * a, stroke=w * 3, blur=6))
    c.drawPath(pth, P(col, a, stroke=w))


def headphones_on(c, x, y, s, a=1.0, glow=0.0):
    """A head from the side (looking right) wearing big over-ear headphones; (x, y) = the ear cup's centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawCircle(10, 0, 150, P(SKIN, a))                                  # the head
    c.drawCircle(-10, -40, 146, P(HAIR, a))
    c.drawCircle(40, 20, 122, P(SKIN, a))
    c.drawRect(R(-40, 120, 110, 120), P(SKIN, a))                          # the neck
    band = skia.Path()
    band.addArc(R(-150, -200, 300, 330), 200, 140)
    c.drawPath(band, P(CUP[1], a, stroke=34))
    c.drawPath(band, P(CUP[2], a, stroke=14))
    c.drawRRect(rr(-70, -95, 140, 190, 60), P(FOAM, a))                    # the cushion
    c.drawRRect(rr(-58, -82, 116, 164, 52), lin_paint(-58, -82, 58, 82, [CUP[2], CUP[0], CUP[1]], a=a))
    c.drawCircle(-30, -50, 9, P("#94A3B8", a))                             # the microphone hole
    if glow > 0:
        add_glow(c, 0, 0, 160, CALM, 0.5 * glow * a)
    c.restore()


def cabin(c, t, warm=0.0):
    """An airliner's cabin from the aisle: the curved wall, two oval windows with a wing and an engine outside, a seat."""
    vrect(c, 0, 0, W, 1260, [mix("#3B4658", "#3B2F2A", warm), mix("#2B3445", "#2A211D", warm), mix("#1B2230", "#1C1714", warm)],
          [0.0, 0.5, 1.0])
    c.drawRect(R(0, 0, W, 180), P(mix("#4B5568", "#4A3C34", warm)))
    for j in range(6):                                     # reading lights
        add_glow(c, 90 + j * 180, 150, 30, "#FFF1C9", 0.6)
    for wx in (300, 760):                                  # windows with the sky, the wing and the engine
        win = skia.Path()
        win.addRRect(rr(wx - 110, 300, 220, 300, 100))
        c.save()
        c.clipPath(win, skia.ClipOp.kIntersect, True)
        vrect(c, wx - 110, 300, 220, 300, [mix("#4F86C6", "#E0864F", warm), mix("#A9C8EA", "#F2B98A", warm)])
        if wx == 760:
            c.drawRect(R(wx - 110, 470, 220, 40), P("#CBD5E1"))
            c.drawRRect(rr(wx - 70, 500, 150, 70, 34), P("#94A3B8"))
            c.drawCircle(wx - 60, 535, 30, P("#334155"))
            for j in range(3):
                ang = t * 30 + j * 2.1
                c.drawLine(wx - 60, 535, wx - 60 + math.cos(ang) * 26, 535 + math.sin(ang) * 26, P("#64748B", 1, stroke=5))
        c.restore()
        c.drawPath(win, P("#94A3B8", 1, stroke=18))
    c.drawRRect(rr(80, 760, 300, 480, 60), P("#1E3A8A"))                     # the seat back in front
    c.drawRRect(rr(120, 800, 220, 60, 20), P("#2B4BA8"))
    c.drawRect(R(0, 1180, W, 80), P(mix("#273142", "#2A211D", warm)))


class Headphones(EpisodeV2):
    BUILD_NO = 122
    LOOK = 3
    FIRST_SET = "cabin"
    CLEAR = "#0B1120"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    TITLE = {"en": "HEADPHONES", "ar_sa": "سماعات إلغاء الضجيج"}
    EMPH = {"en": ["QUIET", "SOUND", "HUM", "PADS", "STOP", "PUSHING", "PULLING", "MICROPHONE", "CHANGING", "CHIP",
                   "FLIPS", "THOUSANDS", "LATE", "NOISE", "DEEP", "LONG", "HIGH", "FAST", "CUSHIONS", "EARMUFFS",
                   "FOLLOW", "POPCORN", "OPPOSITE", "PUSHES", "PULLS", "CANCEL", "ENGINEER", "1978", "PILOTS",
                   "CONGRATS", "YOURSELF", "HUSH", "MOM", "DINNER"],
            "ar_sa": ["الهدوء", "صوت", "طنين", "وسائد", "توقفه", "يدفع", "ويسحب", "ميكروفون", "يتغير", "شريحة",
                      "وتقلبها", "آلاف", "تأخرت", "الضجيج", "العميق", "طويلة", "الحادة", "سريعة", "تحجبها", "غطاء",
                      "تابعنا", "الفشار", "عكسه", "تسحبه", "فيلغي", "مهندس", "خمسين", "الطيارون", "مبروك", "بنفسك",
                      "تُسكت", "أمك", "للغداء"]}
    KEYS = {"ar_sa": {
        ("hook", "QUIET"): "الهدوء", ("hook", "HEADPHONES"): "سماعات", ("hook", "SOUND"): "صوت",
        ("break1", "HUM"): "طنين", ("break1", "PADS"): "وسايد", ("break1", "STOP"): "توقفه",
        ("fix1", "PUSHING"): "يدفع", ("fix1", "PULLING"): "ويسحب", ("fix1", "MICROPHONE"): "ميكروفون",
        ("fix1", "HUM"): "الطنين",
        ("break2", "CHANGING"): "يتغير", ("break2", "ENGINES"): "المحرك", ("break2", "WIND"): "الريح",
        ("fix2", "CHIP"): "شريحه", ("fix2", "FLIPS"): "وتقلبها", ("fix2", "THOUSANDS"): "الاف",
        ("break3", "FLIPPED"): "المقلوبه", ("break3", "LATE"): "تاخرت", ("break3", "NOISE"): "الضجيج",
        ("fix3", "DEEP"): "العميق", ("fix3", "LONG"): "طويله", ("fix3", "DELAY"): "وبطييه",
        ("break4", "HIGH"): "الاصوات", ("break4", "FAST"): "سريعه", ("break4", "CHIP"): "الشريحه",
        ("fix4", "CUSHIONS"): "وسايد", ("fix4", "EARMUFFS"): "غطاء",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "POPCORN"): "الفشار",
        ("reveal", "OPPOSITE"): "عكسه", ("reveal", "PUSHES"): "يدفع", ("reveal", "PULLS"): "تسحبه",
        ("reveal", "CANCEL"): "فيلغي",
        ("stat", "ENGINEER"): "مهندس", ("stat", "1978"): "خمسين", ("stat", "PILOTS"): "الطيارون",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "HUSH"): "تسكت", ("tag", "MOM"): "امك", ("tag", "DINNER"): "للغداء"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: popcorn, a seed that bursts"),
                   "stat": [("1", "ENGINEER"), ("1978", "A NOISY FLIGHT"), ("1st", "FOR PILOTS")],
                   "L": {"quiet": "QUIET, MADE OF SOUND", "hum": "THE ENGINE'S HUM", "pads": "IT SOAKS THROUGH",
                         "stop": "HOW DO YOU STOP IT?", "push": "PUSH", "pull": "PULL", "air": "SOUND = AIR PUSHING AND PULLING",
                         "mic": "A TINY MICROPHONE", "changing": "THE HUM KEEPS CHANGING", "chip": "A CHIP",
                         "copy": "COPY", "flip": "FLIP IT UPSIDE DOWN", "fast": "1000s OF TIMES A SECOND",
                         "late": "A LITTLE LATE...", "more": "...MORE NOISE", "long": "A LONG, SLOW WAVE",
                         "ok": "THE DELAY HARDLY MATTERS", "high": "HIGH, SHARP SOUNDS", "outrun": "TOO FAST FOR THE CHIP",
                         "cushion": "SOFT CUSHIONS BLOCK THEM", "muffs": "LIKE EARMUFFS", "opposite": "ADD ITS OPPOSITE",
                         "pushes": "THE HUM PUSHES", "pulls": "THE SPEAKER PULLS", "cancel": "THEY CANCEL",
                         "name": "NOISE-CANCELLING HEADPHONES", "hushed": "JET ENGINE: HUSHED", "mom": "MOM: GETS THROUGH",
                         "sum": "= 0", "rowhum": "THE HUM", "rowcopy": "THE FLIPPED COPY", "rowhear": "WHAT YOU HEAR"}},
            "ar_sa": {"follow": ("تابعنا", "القادم: حبة الفشار"),
                      "stat": [("1", "مهندس"), ("1978", "رحلة طيران مزعجة"), ("1", "أولها للطيارين")],
                      "L": {"quiet": "هدوء مصنوع من صوت", "hum": "طنين المحرك", "pads": "يعبر الوسائد",
                            "stop": "كيف توقفه؟", "push": "دفع", "pull": "سحب", "air": "الصوت هواء يدفع ويسحب",
                            "mic": "ميكروفون صغير", "changing": "الطنين يتغير", "chip": "شريحة",
                            "copy": "نسخ", "flip": "ثم قلب الموجة", "fast": "آلاف المرات في الثانية",
                            "late": "تأخير صغير...", "more": "...ضجيج أكثر", "long": "موجة طويلة بطيئة",
                            "ok": "التأخير لا يضر كثيرًا", "high": "أصوات حادة", "outrun": "أسرع من الشريحة",
                            "cushion": "الوسائد تحجبها", "muffs": "مثل غطاء الأذنين", "opposite": "أضف العكس",
                            "pushes": "الطنين يدفع", "pulls": "السماعة تسحب", "cancel": "يلغي أحدهما الآخر",
                            "name": "سماعات إلغاء الضجيج", "hushed": "المحرك: هادئ", "mom": "أمك: صوتها يصل",
                            "sum": "= 0", "rowhum": "الطنين", "rowcopy": "النسخة المقلوبة", "rowhear": "ما تسمعه"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "quiet": ("hook", "QUIET", 0.1), "hp": ("hook", "HEADPHONES", 0.5), "sound": ("hook", "SOUND", 0.9),
            "hum": ("break1", "HUM", 0.2), "pads": ("break1", "PADS", 0.45), "stop": ("break1", "STOP", 0.85),
            "pushing": ("fix1", "PUSHING", 0.2), "pulling": ("fix1", "PULLING", 0.35), "mic": ("fix1", "MICROPHONE", 0.7),
            "hum1": ("fix1", "HUM", 0.9),
            "changing": ("break2", "CHANGING", 0.3), "engines": ("break2", "ENGINES", 0.6), "wind": ("break2", "WIND", 0.9),
            "chip": ("fix2", "CHIP", 0.1), "flips": ("fix2", "FLIPS", 0.4), "thousands": ("fix2", "THOUSANDS", 0.75),
            "flipped": ("break3", "FLIPPED", 0.2), "late": ("break3", "LATE", 0.6), "noise": ("break3", "NOISE", 0.9),
            "deep": ("fix3", "DEEP", 0.25), "long": ("fix3", "LONG", 0.5), "delay": ("fix3", "DELAY", 0.8),
            "high": ("break4", "HIGH", 0.1), "fast": ("break4", "FAST", 0.4), "chip4": ("break4", "CHIP", 0.75),
            "cushions": ("fix4", "CUSHIONS", 0.25), "muffs": ("fix4", "EARMUFFS", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "popcorn": ("cta", "POPCORN", 0.9),
            "opposite": ("reveal", "OPPOSITE", 0.15), "pushes": ("reveal", "PUSHES", 0.45), "pulls": ("reveal", "PULLS", 0.7),
            "cancel": ("reveal", "CANCEL", 0.9),
            "s1": ("stat", "ENGINEER", 0.1), "s2": ("stat", "1978", 0.45), "s3": ("stat", "PILOTS", 0.9),
            "cong2": ("closer", "CONGRATS", 0.16),
            "hush": ("tag", "HUSH", 0.1), "mom": ("tag", "MOM", 0.6), "dinner": ("tag", "DINNER", 0.85)})
        T["stop1"] = max(T["stop"], T["pads"] + 0.5)
        T["mic1"] = max(T["mic"], T["pushing"] + 0.6)
        T["chg1"] = max(T["changing"], s("break2") + 0.3)
        T["flips1"] = max(T["flips"], T["chip"] + 0.5)
        T["late1"] = max(T["late"], T["flipped"] + 0.3)
        T["noise1"] = max(T["noise"], T["late1"] + 0.4)
        T["long1"] = max(T["long"], T["deep"] + 0.4)
        T["delay1"] = max(T["delay"], T["long1"] + 0.4)
        T["fast1"] = max(T["fast"], T["high"] + 0.4)
        T["muffs1"] = max(T["muffs"], T["cushions"] + 0.5)
        T["pulls1"] = max(T["pulls"], T["pushes"] + 0.4)
        T["cancel1"] = max(T["cancel"], T["pulls1"] + 0.4)
        T["s2"] = max(T["s2"], T["s1"] + 0.5)
        T["s3"] = max(T["s3"], T["s2"] + 0.5)
        T["mom1"] = max(T["mom"], T["hush"] + 0.6)
        self.cut(s("fix1") - 0.12, "cup", 1)
        self.cut(s("break3") - 0.12, "timing", -1)
        self.cut(s("break4") - 0.12, "cushion", 1)
        self.cut(s("cta") - 0.12, "cabin", -1)
        self.cut(s("reveal") - 0.12, "sum", 1)
        self.cut(s("closer") - 0.12, "cabin", -1)
        self.cut(s("tag") - 0.2, "tag", 1)
        self.spans = [(T["stop1"], T["mic1"]), (T["chg1"], T["flips1"]), (T["noise1"], T["delay1"]),
                      (T["fast1"], T["muffs1"])]
        self.shakes = [(T["quiet"], 0.3, 4), (T["stop1"], 0.3, 5), (T["mic1"], 0.25, 4), (T["flips1"], 0.3, 5),
                       (T["noise1"], 0.35, 7), (T["delay1"], 0.25, 4), (T["fast1"], 0.3, 5), (T["muffs1"], 0.25, 4),
                       (T["cancel1"], 0.35, 6), (s("closer") + 0.2, 0.3, 5), (T["mom1"], 0.35, 6)]

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1",
                    "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1E293B", "#0B1120"])

    # ------------------------------------------------------------------ set: cabin (hook, break1, cta, closer)
    def draw_cabin(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        warm = 1.0 if ph == "closer" else 0.0
        self.post.light, self.post.rays, self.post.dust = ((700, 420), 0.45, 0.25) if not warm else ((760, 420), 0.6, 0.35)
        cabin(c, t, warm=warm)
        hx, hy = 470, 880
        if ph == "hook":
            k = prog(t, 0.0, T["sound"] + 0.4)
            draw_wave(c, 650, 900, 600, 34, 110, -t * 9, NOISE, w=8)            # from the engine, in the air
            draw_wave(c, hx + 80, 650, 760, 46, 150, -t * 9, NOISE, w=9, env=lambda x: clamp((650 - x) / 60 + 0.4))
            flip = prog(t, T["quiet"] - 0.3, T["hp"])
            draw_wave(c, hx + 80, 650, 760, 46, 150, -t * 9 + math.pi, ANTI, w=7, a=flip,
                      env=lambda x: clamp((650 - x) / 60 + 0.4))
            headphones_on(c, hx, hy, 1.0, glow=prog(t, T["sound"] - 0.3, T["sound"] + 0.3))
            if flip > 0:                                     # inside the cup: flat
                c.drawLine(hx - 46, hy, hx + 46, hy, P(CALM, flip, stroke=8))
            self.ui["cup"] = (hx, hy)
        elif ph == "break1":
            draw_wave(c, 650, 1000, 600, 40, 260, -t * 6, NOISE, w=9)
            draw_wave(c, 120, 1000, 880, 90, 380, -t * 6, NOISE, w=12, a=prog(t, T["hum"] - 0.2, T["hum"] + 0.3))
            headphones_on(c, hx, hy, 1.0)
            soak = prog(t, T["pads"] - 0.2, T["pads"] + 0.4)
            if soak > 0:                                     # the hum passes the cushion into the ear
                add_glow(c, hx, hy, 140, NOISE, 0.45 * soak)
            self.ui["cup"] = (hx, hy)
        elif ph == "cta":
            draw_wave(c, 650, 1000, 600, 20, 260, -t * 6, NOISE, w=6, a=0.5)
            headphones_on(c, hx, hy, 1.0, glow=0.3)
        else:                                                # closer: calm, warm, a flat line in the cup
            draw_wave(c, 650, 1000, 600, 30, 200, -t * 6, NOISE, w=7, a=0.7)
            draw_wave(c, 560, 650, 760, 30, 200, -t * 6, NOISE, w=7, a=0.6)
            draw_wave(c, 560, 650, 760, 30, 200, -t * 6 + math.pi, ANTI, w=6, a=0.6)
            headphones_on(c, hx, hy, 1.05, glow=0.8)
            c.drawLine(hx - 50, hy, hx + 50, hy, P(CALM, 1, stroke=9))
            for j in range(3):                               # a calm passenger
                u = (t * 0.5 + j / 3) % 1.0
                text(c, "z", hx - 60 - u * 60, hy - 200 - u * 120, 40 + 20 * u, "#E0F2FE", "Poppins-Black", a=1 - u)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, [mix("#475569", "#2A211D", warm), "#05070F"]))

    def ui_cabin(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        hx, hy = self.ui.get("cup", (470, 880))
        if ph == "hook":
            self.chip(540, 300, "quiet", T["quiet"] + 0.2, s("break1") + 0.1, accent=CALM, size=52)
        elif ph == "break1":
            self.label(800, 600, 760, 300, "hum", T["hum"] - 0.1, s("fix1") - 0.12, accent=NOISE, size=40)
            self.chip(300, 640, "pads", T["pads"], s("fix1") - 0.12, accent=WARN, size=40)
            self.chip(540, 470, "stop", T["stop1"] - 0.2, s("fix1") - 0.12, accent=HILITE, size=50)
            self.badge("alert", T["stop1"], s("fix1") - 0.2, x=920, y=600)
            self.red(T["stop1"], 1.0)
        elif ph == "closer":
            self.chip(540, 300, "name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=50)

    # ------------------------------------------------------------------ set: cup (fix1, break2, fix2)
    def cup_cut(self, c, x, y, s_, mic=0.0, chipk=0.0, spk=0.0):
        """The ear cup cut open: shell, foam cushion, a speaker cone inside, the microphone outside, a chip, the ear."""
        c.save()
        c.translate(x, y)
        c.scale(s_, s_)
        c.drawRRect(rr(-210, -260, 260, 520, 120), P(CUP[0]))
        c.drawRRect(rr(-190, -240, 220, 480, 100), P("#0F172A"))
        c.drawRRect(rr(30, -230, 90, 460, 40), P(FOAM))                   # the cushion
        for j in range(10):
            c.drawCircle(75, -200 + j * 44, 10, P("#475569"))
        cone = skia.Path()                                     # the speaker
        cone.moveTo(-60, -120)
        cone.lineTo(10, -170)
        cone.lineTo(10, 170)
        cone.lineTo(-60, 120)
        cone.close()
        c.drawPath(cone, P(mix("#94A3B8", ANTI, spk)))
        c.drawRect(R(-110, -60, 50, 120), P("#475569"))
        if spk > 0:
            add_glow(c, 10, 0, 160, ANTI, 0.5 * spk)
        c.drawCircle(-215, -150, 22, P(mix("#94A3B8", NOISE, mic)))         # the microphone, outside
        if mic > 0:
            add_glow(c, -215, -150, 70, NOISE, 0.6 * mic)
        c.drawRRect(rr(-160, 80, 80, 60, 10), P(mix("#334155", "#10B981", chipk)))   # the chip
        for j in range(4):
            c.drawLine(-150 + j * 20, 140, -150 + j * 20, 156, P("#94A3B8", 1, stroke=4))
        if chipk > 0:
            add_glow(c, -120, 110, 80, "#34D399", 0.6 * chipk)
            c.drawLine(-215, -128, -150, 80, P("#34D399", chipk, stroke=4))
            c.drawLine(-80, 110, -60, 60, P("#34D399", chipk, stroke=4))
        ear = skia.Path()                                       # the ear, on the right
        ear.moveTo(130, -150)
        ear.cubicTo(230, -170, 250, 90, 150, 140)
        c.drawPath(ear, P(SKIN, 1, stroke=50))
        c.restore()

    def draw_cup(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.35, 0.25
        vrect(c, 0, 0, W, 1260, ["#0F172A", "#16223A", "#0F172A"], [0.0, 0.5, 1.0])
        cx, cy = 640, 820
        if ph == "fix1":
            ka = prog(t, s("fix1"), T["pushing"] + 0.2)          # air molecules bunching and spreading
            for i in range(36):
                x0 = 60 + i * 26
                dx = 12 * math.sin(x0 / 260 * math.tau - t * 6)
                for j in range(5):
                    c.drawCircle(x0 + dx, 360 + j * 34 + (i * 7 % 11), 7, P("#CBD5E1", 0.85 * ka))
            draw_wave(c, 60, 1020, 300, 26, 260, -t * 6, NOISE, w=6, a=ka)
            mk = prog(t, T["mic1"] - 0.3, T["mic1"] + 0.2)
            self.cup_cut(c, cx, cy, 1.0, mic=mk)
            draw_wave(c, 60, cx - 215, cy - 150, 30, 160, -t * 6, NOISE, w=7, a=mk)
            self.ui["mic"] = (cx - 215, cy - 150)
        elif ph == "break2":
            wob = prog(t, T["chg1"] - 0.2, T["chg1"] + 0.3)
            amp = 40 * (1 + 0.5 * math.sin(t * 2.3) * wob)
            wl = 200 * (1 + 0.35 * math.sin(t * 1.7) * wob)
            draw_wave(c, 60, 1020, 380, amp, wl, -t * 6, NOISE, w=9)
            draw_wave(c, 60, 1020, 380, 40, 200, -t * 6 + math.pi + 0.8 * wob, ANTI, w=6, a=0.6 * wob)   # an old copy: wrong
            self.cup_cut(c, cx, cy, 1.0, mic=1.0)
        else:                                                  # fix2: copy, flip, play
            kc = prog(t, T["chip"] - 0.2, T["chip"] + 0.3)
            kf = prog(t, T["flips"] - 0.2, T["flips1"])
            self.cup_cut(c, cx, cy, 1.0, mic=1.0, chipk=kc, spk=kf)
            draw_wave(c, 80, 1000, 330, 40, 220, -t * 6, NOISE, w=8)
            draw_wave(c, 80, 1000, 330, 40, 220, -t * 6 + math.pi * e_io(kf), ANTI, w=7, a=kc)
            tk = prog(t, T["thousands"] - 0.2, T["thousands"] + 0.4)
            if tk > 0:
                for j in range(40):
                    xx = 120 + j * 21
                    c.drawLine(xx, 470, xx, 470 + 18 * (1 if (j + int(t * 30)) % 2 else 0.5), P("#34D399", tk, stroke=3))
            self.ui["chip"] = (cx - 120, cy + 110)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0F172A", "#05070F"]))

    def ui_cup(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.chip(540, 560, "air", T["pushing"] - 0.2, T["mic1"] - 0.1, accent="#CBD5E1", size=38)
            mx, my = self.ui.get("mic", (425, 670))
            self.label(mx, my, 330, 560, "mic", T["mic1"] - 0.1, s("break2") - 0.12, accent=NOISE, size=40)
            self.badge("check", T["mic1"] + 0.3, s("break2") - 0.15, x=920, y=560)
        elif ph == "break2":
            self.chip(540, 520, "changing", T["chg1"] - 0.2, s("fix2") - 0.12, accent=WARN, size=48)
            self.badge("alert", T["chg1"], s("fix2") - 0.2, x=920, y=560)
            self.red(T["chg1"], 1.0)
        else:
            chx, chy = self.ui.get("chip", (520, 930))
            self.label(chx, chy, 300, 1120, "chip", T["chip"] - 0.1, s("break3") - 0.12, accent="#34D399", size=40)
            self.chip(540, 560, "flip", T["flips"] - 0.1, T["thousands"] - 0.2, accent=ANTI, size=46)
            self.chip(540, 560, "fast", T["thousands"] - 0.2, s("break3") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["flips1"], s("break3") - 0.15, x=920, y=420)

    # ------------------------------------------------------------------ set: timing (break3, fix3)
    def draw_timing(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.3, 0.25
        vrect(c, 0, 0, W, 1260, ["#111827", "#1F2937", "#111827"], [0.0, 0.5, 1.0])
        for j in range(3):                                      # graph rows: noise, copy, what you hear
            c.drawLine(80, 520 + j * 220, 1000, 520 + j * 220, P("#334155", 1, stroke=2))
        if ph == "break3":
            wl, lag = 150.0, 0.42 * math.pi * prog(t, T["flipped"], T["late1"])
        else:
            wl = lerp(150.0, 600.0, e_io(prog(t, s("fix3"), T["long1"])))
            lag = 0.42 * math.pi * 150.0 / wl
        ph0 = -t * 5
        draw_wave(c, 80, 1000, 520, 60, wl, ph0, NOISE, w=8)
        draw_wave(c, 80, 1000, 740, 60, wl, ph0 + math.pi - lag, ANTI, w=8)
        amp = 2 * 60 * abs(math.sin(lag / 2))                     # what is left after the two add up
        draw_wave(c, 80, 1000, 960, amp, wl, ph0 + math.pi / 2 - lag / 2, WARN if ph == "break3" else CALM, w=9)
        if ph == "break3":
            mk = prog(t, T["noise1"] - 0.2, T["noise1"] + 0.3)
            if mk > 0:
                add_glow(c, 540, 960, 300, WARN, 0.4 * mk)
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#111827", "#05070F"]))

    def ui_timing(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        for j, (key, col) in enumerate((("rowhum", NOISE), ("rowcopy", ANTI), ("rowhear", "#E2E8F0"))):
            self.chip(230, 405 + j * 220, key, s("break3") + 0.1, s("break4") - 0.12, accent=col, size=30)
        if ph == "break3":
            self.chip(540, 300, "late", T["late1"] - 0.3, s("fix3") - 0.12, accent=ANTI, size=48)
            self.chip(540, 1120, "more", T["noise1"] - 0.2, s("fix3") - 0.12, accent=WARN, size=44)
            self.badge("alert", T["noise1"], s("fix3") - 0.2, x=920, y=420)
            self.red(T["noise1"], 1.0)
        else:
            self.chip(540, 300, "long", T["long1"] - 0.3, s("break4") - 0.12, accent=CALM, size=48)
            self.chip(540, 1120, "ok", T["delay1"] - 0.2, s("break4") - 0.12, accent=GOOD, size=44)
            self.badge("check", T["delay1"], s("break4") - 0.15, x=920, y=420)

    # ------------------------------------------------------------------ set: cushion (break4, fix4)
    def draw_cushion(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.35, 0.25
        vrect(c, 0, 0, W, 1260, ["#0F172A", "#1A2742", "#0F172A"], [0.0, 0.5, 1.0])
        cx, cy = 640, 820
        self.cup_cut(c, cx, cy, 1.0, mic=1.0, chipk=1.0, spk=0.6)
        blk = prog(t, T["cushions"] - 0.2, T["cushions"] + 0.4) if ph == "fix4" else 0.0
        x_end = lerp(1000, cx + 40, blk)
        for j in range(3):                                       # fast zigzags: high, sharp sounds
            y = 640 + j * 120
            draw_wave(c, 60, x_end, y, 26, 34, -t * 30 + j, HILITE, w=6)
            if blk > 0:
                for q in range(4):
                    u = (t * 2 + q / 4 + j * 0.3) % 1.0
                    c.drawCircle(cx + 30 - u * 120, y - 20 + u * 40, 6 * (1 - u), P(HILITE, blk * (1 - u)))
        if ph == "break4":
            ck = prog(t, T["chip4"] - 0.3, T["chip4"] + 0.2)
            if ck > 0:
                text(c, "?", cx - 120, cy + 60, 80, WARN, "Poppins-Black", a=ck)
        else:
            mk = prog(t, T["muffs1"] - 0.3, T["muffs1"] + 0.2)      # earmuffs, the old way
            if mk > 0:
                c.save()
                c.translate(250, 420)
                c.scale(mk, mk)
                arc = skia.Path()
                arc.addArc(R(-110, -120, 220, 200), 180, 180)
                c.drawPath(arc, P("#E5484D", 1, stroke=18))
                c.drawCircle(-110, 10, 58, P("#F8FAFC"))
                c.drawCircle(110, 10, 58, P("#F8FAFC"))
                c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0F172A", "#05070F"]))

    def ui_cushion(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.chip(540, 300, "high", T["high"] - 0.2, T["fast1"] - 0.1, accent=HILITE, size=50)
            self.chip(540, 300, "outrun", T["fast1"] - 0.1, s("fix4") - 0.12, accent=WARN, size=48)
            self.badge("alert", T["fast1"], s("fix4") - 0.2, x=920, y=470)
            self.red(T["fast1"], 1.0)
        else:
            self.label(715, 600, 700, 300, "cushion", T["cushions"] - 0.1, s("cta") - 0.12, accent=GOOD, size=42)
            self.chip(250, 560, "muffs", T["muffs1"] - 0.2, s("cta") - 0.12, accent="#E5484D", size=36)
            self.badge("check", T["muffs1"], s("cta") - 0.15, x=920, y=470)

    # ------------------------------------------------------------------ set: sum (reveal, stat)
    def draw_sum(self, c, t):
        T, s = self.T, self.tl.s
        ph = self.phase(t)
        self.post.light, self.post.rays, self.post.dust = (540, 200), 0.4, 0.3
        vrect(c, 0, 0, W, 1260, ["#0B1736", "#14285A", "#0B1736"], [0.0, 0.55, 1.0])
        if ph == "reveal":
            k1 = prog(t, s("reveal"), T["opposite"] + 0.3)
            k2 = prog(t, T["pulls1"] - 0.2, T["pulls1"] + 0.3)
            kc = prog(t, T["cancel1"] - 0.3, T["cancel1"] + 0.4)
            ph0 = -t * 5
            draw_wave(c, 80, 1000, 420 + 200 * kc, 80 * (1 - kc), 300, ph0, NOISE, w=9, a=k1)
            draw_wave(c, 80, 1000, 820 - 200 * kc, 80 * (1 - kc), 300, ph0 + math.pi, ANTI, w=9, a=k2)
            if kc > 0:
                c.drawLine(80, 620, 1000, 620, P(CALM, kc, stroke=10))
                add_glow(c, 540, 620, 260, CALM, 0.4 * kc)
            for i in range(30):                                  # air molecules: bunched, then even
                x0 = 90 + i * 31
                dx = 12 * math.sin(x0 / 300 * math.tau + ph0) * (1 - kc)
                c.drawCircle(x0 + dx, 1060, 8, P("#CBD5E1", 0.8 * k1))
        else:                                                    # stat: a sketch on a tray table, then pilots
            c.drawRect(R(0, 700, W, 560), P("#5B4636"))
            c.drawRRect(rr(220, 560, 640, 420, 16), P("#FEF3C7"))
            for j in range(9):
                c.drawLine(240, 610 + j * 42, 840, 610 + j * 42, P("#93C5FD", 0.6, stroke=2))
            ks = prog(t, s("stat"), T["s2"] + 0.4)
            pth = wave_path(260, lerp(260, 820, ks), 700, 50, 180, 0.0)
            c.drawPath(pth, P("#1F2937", 1, stroke=5))
            pth = wave_path(260, lerp(260, 820, ks), 700, 50, 180, math.pi)
            c.drawPath(pth, P("#2563EB", 1, stroke=5))
            c.drawLine(260, 880, lerp(260, 820, ks), 880, P("#1F2937", 1, stroke=5))
            kp = prog(t, T["s3"] - 0.3, T["s3"] + 0.3)
            if kp > 0:                                           # a pilot's headset
                c.save()
                c.translate(860, 360)
                c.scale(0.55 * kp, 0.55 * kp)
                headphones_on(c, 0, 0, 1.0)
                c.drawLine(40, 60, 160, 150, P("#111827", 1, stroke=14))
                c.drawCircle(170, 160, 18, P("#111827"))
                c.restore()
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#14285A", "#05070F"]))

    def ui_sum(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "reveal":
            self.chip(540, 300, "opposite", T["opposite"] - 0.1, T["pushes"], accent=HILITE, size=52)
            self.chip(300, 300, "pushes", T["pushes"], T["cancel1"] - 0.1, accent=NOISE, size=40)
            self.chip(780, 300, "pulls", T["pulls1"] - 0.1, T["cancel1"] - 0.1, accent=ANTI, size=40)
            self.chip(540, 300, "cancel", T["cancel1"] - 0.1, s("stat") - 0.1, accent=CALM, size=52)

    # ------------------------------------------------------------------ set: tag
    def draw_tag(self, c, t):
        T, s = self.T, self.tl.s
        self.post.light, self.post.rays, self.post.dust = (300, 300), 0.45, 0.3
        room(c, 0, 0, W, 1260, wall="#3B3550", floor="#5A4A3E", t=t, lamp=True)
        c.drawRRect(rr(120, 860, 520, 200, 40), P("#7C3AED"))                    # the couch
        c.drawRRect(rr(120, 780, 120, 280, 40), P("#6D28D9"))
        headphones_on(c, 420, 760, 0.6, glow=0.4)
        c.drawRect(R(330, 840, 160, 220), P("#0EA5E9"))                          # the body on the couch
        hk = prog(t, T["hush"] - 0.2, T["hush"] + 0.3)
        if hk > 0:                                                               # a jet, crossed out
            c.save()
            c.translate(260, 520)
            c.scale(hk, hk)
            c.drawRRect(rr(-120, -26, 240, 52, 26), P("#CBD5E1"))
            c.drawLine(-30, 0, -90, -70, P("#94A3B8", 1, stroke=20))
            c.drawLine(-30, 0, -90, 70, P("#94A3B8", 1, stroke=20))
            c.drawLine(-140, -110, 140, 110, P(GOOD, 1, stroke=14))
            c.restore()
        mk = prog(t, T["mom1"] - 0.3, T["mom1"] + 0.3)
        if mk > 0:                                                               # mom's call, straight through
            person(c, 900, 1150, 330, "#F472B6", t, pose="point", face=-1, skin=SKIN, hair="#3B2A20")
            for j in range(4):
                u = (t * 1.2 + j / 4) % 1.0
                x = lerp(820, 470, u)
                c.drawArc(R(x - 40, 700, 80, 140), -60, 120, False, P(HILITE, mk * (1 - 0.3 * u), stroke=8))
            c.drawRRect(rr(700, 470, 260, 150, 40), P("#F8FAFC", mk))
            c.drawCircle(790, 545, 40, P("#F59E0B", mk))                           # a plate of dinner
            c.drawCircle(790, 545, 22, P("#FDE68A", mk))
            c.drawLine(860, 500, 860, 590, P("#94A3B8", mk, stroke=8))
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#5A4A3E", "#0C0A06"]))

    def ui_tag(self, c, t, tw):
        T = self.T
        self.chip(540, 300, "hushed", T["hush"] - 0.1, T["mom1"] - 0.2, accent=GOOD, size=48)
        self.chip(540, 300, "mom", T["mom1"] - 0.2, self.duration + 1, accent=HILITE, size=48)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.hum(2.2, 80.0), -14), (T["quiet"], sfx.whoosh(0.5, False, 61), -10), (T["sound"], sfx.ding(), -10)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 62), -6), (T["hum"], sfx.hum(1.6, 70.0), -14),
               (T["stop1"], sfx.alarm(2, 820.0), -14)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 63), -6), (T["mic1"], sfx.click(64), -8),
               (T["mic1"] + 0.3, sfx.chime(), -8)]
        ev += [(T["chg1"], sfx.womp(), -10), (T["chip"], sfx.beep(1500.0, 0.08), -12), (T["flips1"], sfx.ding(), -8),
               (T["flips1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 65), -6), (T["noise1"], sfx.alarm(2, 760.0), -14)]
        ev += [(T["long1"], sfx.whoosh(0.4, False, 66), -10), (T["delay1"], sfx.ding(), -8), (T["delay1"] + 0.2, sfx.chime(), -8)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, False, 67), -6), (T["fast1"], sfx.tick(), -8),
               (T["fast1"] + 0.3, sfx.alarm(2, 820.0), -14)]
        ev += [(T["cushions"], sfx.thud(0.4, 68), -10), (T["muffs1"], sfx.ding(), -8), (T["muffs1"] + 0.2, sfx.chime(), -8)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 94), -6), (T["cancel1"], sfx.ding(), -6),
               (T["cancel1"] + 0.2, sfx.sparkle(1.0, 12, 95), -10)]
        ev += [(T["s1"], sfx.pop(98), -3), (T["s2"], sfx.pop(99), -3), (T["s3"], sfx.pop(100), -3)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["hush"], sfx.pop(105), -6), (T["mom1"], sfx.womp(), -8)]
        return ev


NAME = "headphones"
EPISODE = Headphones
