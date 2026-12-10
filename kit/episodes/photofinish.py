"""Episode 184 - the photo finish camera (STYLE v4, look 3).  A photo finish picture is not taken at one moment: runners cross the line at
different moments, so the camera watches only the finish line, in slices as thin as one dot; one slice is not a picture, so the slices are
laid side by side and sideways means time (anything standing still turns into a streak); a few slices a second would miss a runner, so the
camera takes thousands every second; a picture of time needs a clock, so the starting device starts the clock and every slice gets a time
stamp.  The first torso over the line wins (not the head, arms or legs).  A camera at a big final in 2024 took up to 40,000 slices a second
and first and second were 0.005 s apart (the researched brief claude/build-it-photo-finish-and-shop-gate-dec-8.md).
Made-up pictures only: no athlete, brand, venue, country or flag.

Sets: front (hook: the picture grows from the left; reveal: the winner lane lights up; closer: the camera and sparkles), race (break1: three
runners cross the line one after the other; fix1: the camera sees only the glowing line, one dot wide), strip (break2: one slice next to an
empty frame; fix2: slices side by side, a time ruler, streaks), fast (break3: a few slices miss the runners; fix3: thousands of slices a second),
clock (break4: a ruler of question marks; fix4: the start sound starts a clock and every slice is stamped), teaser (cta: a phone tower on a small
planet), stat (a counter to 40,000 and two torsos 0.005 s apart), tag (a kid and a dog race for a cookie jar; the dog wins by a nose).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from b9util import *  # noqa: F401,F403
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WALL = ("#1E2A4A", "#121A36")
RACE = (70, 700, 940, 420)        # the track: x, y, width, height (three lanes)
LINE_X = 640                      # the finish line
PIC = (110, 740, 860, 330)        # the finish-line picture


class PhotoFinish(Room5, Mix, EpisodeV2):
    BUILD_NO = 184
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "PHOTO FINISH CAMERA", "ar_sa": "كاميرا خط النهاية"}
    EMPH = {"en": ["PHOTO", "FINISH", "PICTURE", "MOMENT", "CAMERA", "WINNER", "LINE", "SLICES", "SLICE", "THIN", "DOT", "TIME", "STREAK",
                   "SIDEWAYS", "CLOCK", "STAMP", "TORSO", "THOUSANDS", "FOLLOW", "CONGRATS", "YOURSELF", "COOKIE", "DOG", "NOSE", "STARTING",
                   "FAST", "MISS", "FORTY", "FIVE", "SPACE"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["كاميرا", "النهاية", "لحظة", "الفايز", "الخط", "الشرايح", "شريحة", "رفيعة", "نقطة",
                                                    "الوقت", "خط", "ساعة", "ختم", "جذع", "آلاف", "تابعنا", "ومبروك", "بنفسك", "بسكوتة",
                                                    "الكلب", "أكيد", "سريعين", "أربعين", "خمسة", "الفضاء"]]}
    KEYS = {"ar_sa": {
        ("hook", "PHOTO"): "كاميرا", ("hook", "PICTURE"): "تصور", ("hook", "MOMENT"): "لحظه",
        ("break1", "RUNNERS"): "العدائين", ("break1", "CROSS"): "يقطعون", ("break1", "DIFFERENT"): "مختلفه", ("break1", "WINNER"): "الفايز",
        ("fix1", "CAMERA"): "الكاميرا", ("fix1", "ONLY"): "بس", ("fix1", "LINE"): "خط", ("fix1", "THIN"): "رفيعه", ("fix1", "DOT"): "نقطه",
        ("break2", "SLICE"): "الشريحه", ("break2", "PICTURE"): "صوره", ("break2", "ONLY"): "تبين", ("break2", "MOMENT"): "لحظه",
        ("fix2", "LAYS"): "ترص", ("fix2", "SIDE"): "جنب", ("fix2", "TIME"): "الوقت", ("fix2", "STILL"): "واقف", ("fix2", "STREAK"): "خط",
        ("break3", "FAST"): "سريعين", ("break3", "FEW"): "كم", ("break3", "MISS"): "تكفي",
        ("fix3", "CAMERA"): "الكاميرا", ("fix3", "THOUSANDS"): "لاف", ("fix3", "SECOND"): "الثانيه",
        ("break4", "PICTURE"): "صوره", ("break4", "TIME"): "الوقت", ("break4", "CLOCK"): "ساعه",
        ("fix4", "STARTING"): "البدايه", ("fix4", "CLOCK"): "الساعه", ("fix4", "ITSELF"): "لحاله", ("fix4", "EVERY"): "وكل", ("fix4", "STAMP"): "ختم",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "SPACE"): "الفضاء",
        ("reveal", "PICKS"): "تعرف", ("reveal", "LINE"): "الخط", ("reveal", "AGAIN"): "تصور", ("reveal", "TORSO"): "جذع", ("reveal", "HEAD"): "الراس",
        ("stat", "FORTY"): "اربعين", ("stat", "FIVE"): "خمسه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "COOKIE"): "بسكوته", ("tag", "DOG"): "الكلب", ("tag", "NOSE"): "اكيد"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a phone tower in space"),
                   "stat": [("40,000", "SLICES A SECOND"), ("0.005 SEC", "FIRST TO SECOND")],
                   "L": {"name": "PHOTO FINISH CAMERA", "hookc": "NOT TAKEN AT ONE MOMENT", "diffc": "RUNNERS CROSS AT DIFFERENT MOMENTS",
                         "pickc": "HOW TO PICK THE WINNER?", "thinc": "WATCH ONLY THE FINISH LINE", "dotc": "SLICES ONE DOT WIDE",
                         "onec": "ONE SLICE IS NOT A PICTURE", "momc": "IT SHOWS ONE MOMENT", "sidec": "LAY THE SLICES SIDE BY SIDE",
                         "timec": "SIDEWAYS MEANS TIME", "stkc": "STANDING STILL BECOMES A STREAK", "fastc": "RUNNERS ARE FAST",
                         "missc": "A FEW SLICES A SECOND MISS THEM", "thouc": "THOUSANDS OF SLICES A SECOND", "clkc": "A PICTURE OF TIME NEEDS A CLOCK",
                         "startc": "THE START STARTS THE CLOCK", "stampc": "EVERY SLICE GETS A TIME STAMP", "rv1": "FILM ONLY THE LINE",
                         "rv2": "THE FIRST TORSO WINS", "tag1": "WHO GOT THE LAST COOKIE?", "tag2": "THE DOG WON, BY A NOSE",
                         "u_line": "FINISH LINE", "u_slice": "ONE SLICE", "u_time": "TIME", "u_streak": "STREAK", "u_missed": "MISSED!",
                         "u_torso": "TORSO", "u_arm": "NOT THE ARM", "u_nose": "BY A NOSE", "u_first": "FIRST", "u_second": "SECOND",
                         "u_stamp": "TIME STAMPS", "u_gap": "0.005 SEC", "u_sps": "SLICES / SEC", "u_dot": "ONE DOT"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: برج جوال في الفضاء"),
                      "stat": [("40,000", "شريحة في الثانية"), ("0.005 ثانية", "بين الأول والثاني")],
                      "L": {"name": "كاميرا خط النهاية", "hookc": "مو لحظة وحدة", "diffc": "العدّائين يقطعون الخط بلحظات مختلفة",
                            "pickc": "كيف نعرف الفايز؟", "thinc": "تراقب خط النهاية بس", "dotc": "شرايح بعرض نقطة",
                            "onec": "الشريحة الوحدة مو صورة", "momc": "تبيّن لحظة وحدة", "sidec": "الشرايح جنب بعض",
                            "timec": "الجنب يعني الوقت", "stkc": "اللي واقف يصير خط", "fastc": "العدّائين سريعين",
                            "missc": "كم شريحة في الثانية ما تكفي", "thouc": "آلاف الشرايح في الثانية", "clkc": "صورة الوقت تحتاج ساعة",
                            "startc": "جهاز البداية يشغّل الساعة", "stampc": "كل شريحة تاخذ ختم وقتها", "rv1": "نصوّر الخط بس",
                            "rv2": "أول جذع يفوز", "tag1": "مين أخذ آخر بسكوتة؟", "tag2": "الكلب فاز، بأنفه",
                            "u_line": "خط النهاية", "u_slice": "شريحة وحدة", "u_time": "الوقت", "u_streak": "خط", "u_missed": "فاتتنا!",
                            "u_torso": "الجذع", "u_arm": "مو الإيد", "u_nose": "بأنفه", "u_first": "الأول", "u_second": "الثاني",
                            "u_stamp": "ختم الوقت", "u_gap": "0.005 ثانية", "u_sps": "شريحة / ثانية", "u_dot": "نقطة وحدة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "photo1": ("hook", "PHOTO", 0.25), "pic1": ("hook", "PICTURE", 0.5), "moment1": ("hook", "MOMENT", 0.9),
            "runners2": ("break1", "RUNNERS", 0.1), "cross2": ("break1", "CROSS", 0.3), "diff2": ("break1", "DIFFERENT", 0.5),
            "winner2": ("break1", "WINNER", 0.9),
            "camera3": ("fix1", "CAMERA", 0.2), "only3": ("fix1", "ONLY", 0.35), "line3": ("fix1", "LINE", 0.5), "thin3": ("fix1", "THIN", 0.75),
            "dot3": ("fix1", "DOT", 0.92),
            "slice4": ("break2", "SLICE", 0.2), "pic4": ("break2", "PICTURE", 0.5), "only4": ("break2", "ONLY", 0.65),
            "moment4": ("break2", "MOMENT", 0.9),
            "lays5": ("fix2", "LAYS", 0.2), "side5": ("fix2", "SIDE", 0.35), "time5": ("fix2", "TIME", 0.6), "still5": ("fix2", "STILL", 0.75),
            "streak5": ("fix2", "STREAK", 0.92),
            "fast6": ("break3", "FAST", 0.3), "few6": ("break3", "FEW", 0.55), "miss6": ("break3", "MISS", 0.9),
            "cam7": ("fix3", "CAMERA", 0.15), "thou7": ("fix3", "THOUSANDS", 0.45), "sec7": ("fix3", "SECOND", 0.9),
            "pic8": ("break4", "PICTURE", 0.2), "time8": ("break4", "TIME", 0.5), "clock8": ("break4", "CLOCK", 0.9),
            "start9": ("fix4", "STARTING", 0.2), "clock9": ("fix4", "CLOCK", 0.4), "itself9": ("fix4", "ITSELF", 0.55),
            "every9": ("fix4", "EVERY", 0.7), "stamp9": ("fix4", "STAMP", 0.9),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "SPACE", 0.85),
            "picks11": ("reveal", "PICKS", 0.15), "line11": ("reveal", "LINE", 0.35), "again11": ("reveal", "AGAIN", 0.5),
            "torso11": ("reveal", "TORSO", 0.62), "head11": ("reveal", "HEAD", 0.8),
            "forty12": ("stat", "FORTY", 0.3), "five12": ("stat", "FIVE", 0.85),
            "cong13": ("closer", "CONGRATS", 0.16),
            "cookie14": ("tag", "COOKIE", 0.3), "dog14": ("tag", "DOG", 0.6), "nose14": ("tag", "NOSE", 0.9)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["photo1", "pic1", "moment1"], 0.5)
        chain(T, ["runners2", "cross2", "diff2", "winner2"], 0.6)
        chain(T, ["camera3", "only3", "line3", "thin3", "dot3"], 0.5)
        chain(T, ["slice4", "pic4", "only4", "moment4"], 0.5)
        chain(T, ["lays5", "side5", "time5", "still5", "streak5"], 0.6)
        chain(T, ["fast6", "few6", "miss6"], 0.6)
        chain(T, ["cam7", "thou7", "sec7"], 0.6)
        chain(T, ["pic8", "time8", "clock8"], 0.6)
        chain(T, ["start9", "clock9", "itself9", "every9", "stamp9"], 0.5)
        chain(T, ["picks11", "line11", "again11", "torso11", "head11"], 0.7)
        chain(T, ["cookie14", "dog14", "nose14"], 0.6)
        T["f1end"] = min(T["dot3"] + 1.4, s("break2") - 0.5)
        T["f2end"] = min(T["streak5"] + 1.5, s("break3") - 0.5)
        T["f3end"] = min(T["sec7"] + 1.4, s("break4") - 0.5)
        T["f4end"] = min(T["stamp9"] + 1.6, s("cta") - 0.5)
        T["s1"] = max(T["forty12"], s("stat") + 0.9)
        T["s2"] = max(T["five12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "race", 1), ("break2", "strip", -1), ("break3", "fast", 1), ("break4", "clock", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["winner2"], T["f1end"]), (T["moment4"], T["f2end"]), (T["miss6"], T["f3end"]), (T["clock8"], T["f4end"])]
        self.shakes = [(T["winner2"] - 0.1, 0.25, 3), (T["f1end"], 0.3, 4), (T["moment4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["miss6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["clock8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]
        # the three runners cross the finish line at these moments (break1, fix1)
        self.tc1 = (T["cross2"], T["cross2"] + 1.0, T["cross2"] + 2.0)
        self.tc2 = (T["line3"] - 0.1, T["line3"] + 0.9, T["line3"] + 1.8)

    # ------------------------------------------------------------------ small pieces
    def _kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def _track(self, c, a, glow=0.0, t=0.0):
        x0, y0, w, h = RACE
        lh = h / 3.0
        for i in range(3):
            c.drawRect(R(x0, y0 + i * lh, w, lh), lin_paint(0, y0 + i * lh, 0, y0 + (i + 1) * lh, ["#B45F3C", "#9A4B2E"], None, a))
        for k in (1, 2):
            c.drawRect(R(x0, y0 + k * lh - 3, w, 6), P("#F8FAFC", 0.9 * a))
        c.drawRect(R(x0, y0, w, 5), P("#F8FAFC", 0.6 * a))
        c.drawRect(R(x0, y0 + h - 5, w, 5), P("#F8FAFC", 0.6 * a))
        for i in range(int(h / 14)):
            for j in range(2):
                c.drawRect(R(LINE_X - 7 + 7 * j, y0 + 14 * i, 7, 14), P("#F8FAFC" if (i + j) % 2 == 0 else "#0B1220", a))
        if glow > 0.01:
            c.drawRect(R(LINE_X - 6, y0 - 8, 12, h + 16), P("#FFFFFF", 0.95 * glow * a))
            add_glow(c, LINE_X, y0 + h / 2, 280, "#7DD3FC", 0.45 * glow * a)

    def _runners(self, c, t, tcs, a, flash=0.0):
        x0, y0, w, h = RACE
        lh = h / 3.0
        for i, (tc, v, col, sc_) in enumerate(zip(tcs, (270.0, 250.0, 236.0), (PINK, CYAN, GOLD), (0.74, 0.82, 0.9))):
            x = LINE_X + v * (t - tc) - 17 * sc_
            runner_side(c, x, y0 + lh * (i + 1) - 14, sc_, a, col=col, t=t + 0.3 * i)
            if flash > 0.01:
                f = max(0.0, 1.0 - abs(t - tc) / 0.14)
                if f > 0.01:
                    c.drawRect(R(LINE_X - 9, y0 - 8, 18, h + 16), P("#FFFFFF", 0.95 * f * flash * a))

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "reveal", "closer"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if ph == "hook":
            self._front_hook(c, t, k, a, kk)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a, kk)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a, kk):
        T, e = self.T, self.tl.e
        kc = clamp(kk("photo1", 0.45))
        finish_cam(c, 830, 655, 0.62 * kc, a * clamp(kc * 1.5), glow=0.0)
        kp = clamp(kk("pic1", 0.45))
        u = prog(t, T["pic1"] - 0.2, e("hook") + 0.2)
        if kp > 0.02:
            c.save()
            c.translate(540, 925)
            c.scale(kp, kp)
            c.translate(-540, -925)
            photo_scene(c, PIC[0], PIC[1], PIC[2], PIC[3], a, u=u, ticks=clamp(kk("moment1", 0.4)))
            c.restore()

    def _front_reveal(self, c, t, k, a, kk):
        T = self.T
        t0p = min(T["picks11"], self.tl.s("reveal") + 0.2)    # with the beat, not 1.2 s later with the word
        kp = clamp(e_back(prog(t, t0p - 0.1, t0p + 0.45)))
        x0, y0, w, h = PIC
        lh = h / 3.0
        hot = 0 if t > T["torso11"] else None
        if t < T["torso11"]:                              # the line is filmed again and again: the picture is drawn over and over
            u = clamp(((t - T["picks11"]) * 0.45) % 1.0 * 1.15)
        else:
            u = 1.0
        c.save()
        c.translate(540, 905)
        c.scale(clamp(kp), clamp(kp))
        c.translate(-540, -905)
        photo_scene(c, x0, y0, w, h, a, u=u, hot=hot)
        c.restore()
        kt = clamp(kk("torso11", 0.45))
        if kt > 0.02:
            tx = x0 + 0.40 * w
            self.say(c, "u_torso", tx, y0 - 38, 36, PINK, a=clamp(kt * 1.5) * a)
            arrow(c, tx, y0 - 22, tx, y0 + lh * 0.38, PINK, 0.9 * a * clamp(kt), w=6, head=16)
        kh = clamp(kk("head11", 0.45))
        if kh > 0.02:
            ax = x0 + (0.50 - 0.0525 - 0.12) * w
            ay = y0 + lh + lh * 0.30 + lh * 0.7 * 0.18 + lh * 0.07
            xmark(c, ax, ay, clamp(kh), a, size=22, lw=9)
            self.say(c, "u_arm", ax + 60, y0 + h + 52, 34, RL, a=clamp(kh * 1.5) * a)
            arrow(c, ax, y0 + h + 30, ax, ay + 26, RL, 0.9 * a * clamp(kh), w=5, head=14)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        flash = 0.55 + 0.45 * abs(math.sin((t - s("closer")) * 4.0))
        finish_cam(c, 540.0, 850.0, 1.7 * clamp(k), a, glow=flash)
        for dx, dy, ss_, ph_ in ((-400, -250, 1.0, 0.0), (390, -270, 0.8, 1.7), (-380, 120, 0.7, 3.1), (400, 140, 0.9, 2.2)):
            star4(c, 540 + dx, 850 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["torso11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: race (break1: runners cross at different moments; fix1: only the line)
    def draw_race(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break1", "fix1"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            self._track(c, a)
            self._runners(c, t, self.tc1, a)
            kq = clamp(kk("winner2", 0.4))
            if kq > 0.02:
                self.q(c, t, T["winner2"], LINE_X, 665, 120)
            kl = clamp(kk("diff2", 0.4))
            if kl > 0.02:
                self.say(c, "u_line", LINE_X, 1160, 34, "#E2E8F0", a=clamp(kl * 1.5) * a)
        else:
            x0, y0, w, h = RACE
            kg = clamp(kk("line3", 0.45))
            self._track(c, a, glow=kg)
            self._runners(c, t, self.tc2, a, flash=kg)
            kc = clamp(kk("camera3", 0.45))
            if kc > 0.02:
                if kg > 0.02:                                 # what the camera sees: only the line
                    wedge = skia.Path()
                    wedge.moveTo(300, 1010)
                    wedge.lineTo(LINE_X - 6, y0 - 4)
                    wedge.lineTo(LINE_X - 6, y0 + h + 4)
                    wedge.close()
                    c.drawPath(wedge, P("#7DD3FC", 0.2 * kg * a))
                    c.drawPath(wedge, P("#BAE6FD", 0.6 * kg * a, stroke=3))
                finish_cam(c, 170, 1010, 0.85 * clamp(kc), a * clamp(kc * 1.5), glow=kg * (0.6 + 0.4 * abs(math.sin(t * 9.0))))
            kd = clamp(kk("thin3", 0.45))
            if kd > 0.02:                                     # a zoom on the line: a grid of dots with one bright column
                gx, gy, cs = 728, 590, 17
                c.save()
                c.translate(gx + 8 * cs, gy + 2 * cs)
                c.scale(clamp(kd), clamp(kd))
                c.translate(-(gx + 8 * cs), -(gy + 2 * cs))
                c.drawRRect(rr(gx - 10, gy - 10, 16 * cs + 20, 4 * cs + 20, 10), P("#0B1220", 0.85 * a))
                for i in range(16):
                    for j in range(4):
                        hot = i == 8
                        c.drawRect(R(gx + i * cs + 1.5, gy + j * cs + 1.5, cs - 3, cs - 3), P("#FFFFFF" if hot else "#475569", a))
                c.drawRRect(rr(gx - 10, gy - 10, 16 * cs + 20, 4 * cs + 20, 10), P("#7DD3FC", 0.9 * a, stroke=3))
                c.restore()
                if kd > 0.6:
                    self.say(c, "u_dot", gx + 8 * cs, gy + 4 * cs + 50, 30, GOLD, a=clamp(kd * 1.5) * a)
        self._end(c)

    def ui_race(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("diffc", s("break1") + 0.1, CYAN, 40), ("pickc", T["winner2"] - 0.3, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["winner2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["winner2"] + 0.1, 1.0)
        else:
            self.seq([("thinc", s("fix1") + 0.1, CYAN, 44), ("dotc", T["thin3"] - 0.3, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: strip (break2: one slice is not a picture; fix2: side by side)
    def draw_strip(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            t0s = min(T["slice4"], s("break2") + 0.2)             # with the beat, not 0.6 s later with the word
            ks = clamp(e_back(prog(t, t0s - 0.1, t0s + 0.45)))
            sx, sy, sw_, sh_ = 230, 720, 64, 330                 # the slice, magnified
            if ks > 0.02:
                c.save()
                c.translate(sx + sw_ / 2, sy + sh_ / 2)
                c.scale(ks, ks)
                c.translate(-(sx + sw_ / 2), -(sy + sh_ / 2))
                c.drawRRect(rr(sx - 14, sy - 14, sw_ + 28, sh_ + 28, 12), P("#F8FAFC", a))
                for i in range(3):
                    c.drawRect(R(sx, sy + i * sh_ / 3, sw_, sh_ / 3), lin_paint(0, sy + i * sh_ / 3, 0, sy + (i + 1) * sh_ / 3, ["#B45F3C", "#9A4B2E"], None, a))
                for kx in (1, 2):
                    c.drawRect(R(sx, sy + kx * sh_ / 3 - 3, sw_, 6), P("#F8FAFC", 0.9 * a))
                c.drawRRect(rr(sx, sy + sh_ / 3 + 34, sw_, 74, 18), P(CYAN, a))
                c.drawRRect(rr(sx, sy + sh_ / 3 + 34, sw_, 74, 18), P("#0B1220", 0.55 * a, stroke=3))
                c.restore()
                self.say(c, "u_slice", sx + sw_ / 2, sy + sh_ + 56, 32, CYAN, a=clamp(ks * 1.5) * a)
            kp = clamp(kk("pic4", 0.45))
            if kp > 0.02:
                c.save()
                c.translate(710, 885)
                c.scale(kp, kp)
                c.translate(-710, -885)
                c.drawRRect(rr(470, 710, 480, 350, 16), P("#F8FAFC", a))
                c.drawRRect(rr(486, 726, 448, 318, 10), P("#0B1220", a))
                c.drawRRect(rr(470, 710, 480, 350, 16), P("#0B1220", 0.85 * a, stroke=4))
                c.restore()
                for yy in (872, 900):                          # a "not equal" sign between the slice and the empty frame
                    c.drawLine(352, yy, 412, yy, P("#F8FAFC", a * clamp(kp), stroke=8))
                c.drawLine(404, 846, 360, 926, P(RL, a * clamp(kp), stroke=8))
                if kp > 0.5:
                    text(c, "?", 710, 930, 220, HILITE, "Poppins-Black", a=clamp(kp * 1.4) * a, stroke_color="#0B0B0B", stroke_w=12)
        else:
            x0, y0, w, h = 110, 730, 860, 330
            lh = h / 3.0
            u = e_io(prog(t, T["lays5"] - 0.2, T["side5"] + 1.7))
            kt = clamp(kk("time5", 0.45))
            photo_scene(c, x0, y0, w, h, a, u=u, ticks=kt if u > 0.02 else 0.0)
            if kt > 0.5:
                self.say(c, "u_time", x0 + w - 30, y0 + h + 100, 34, GOLD, a=clamp(kt * 1.5) * a)
            ks = clamp(kk("still5", 0.45))
            if ks > 0.02:
                pul = 0.65 + 0.35 * math.sin(t * 7.0)
                for kx in (1, 2):
                    yy = y0 + kx * lh
                    c.drawRect(R(x0, yy - 5, w, 10), P("#FBBF24", 0.55 * ks * pul * a))
                    add_glow(c, x0 + w / 2, yy, 240, "#FBBF24", 0.12 * ks * pul * a)
            kz = clamp(kk("streak5", 0.45))
            if kz > 0.02:
                self.say(c, "u_streak", 540, y0 - 46, 36, GOLD, a=clamp(kz * 1.5) * a)
                arrow(c, 540, y0 - 28, 540, y0 + lh - 12, GOLD, 0.9 * a * clamp(kz), w=6, head=16)
        self._end(c)

    def ui_strip(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("onec", s("break2") + 0.1, CYAN, 44), ("momc", T["only4"] - 0.3, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["moment4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["moment4"] + 0.1, 1.0)
        else:
            self.seq([("sidec", s("fix2") + 0.1, CYAN, 44), ("timec", T["time5"] - 0.3, GOLD, 44), ("stkc", T["still5"] - 0.3, GOOD, 40)],
                     s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: fast (break3: a few slices miss them; fix3: thousands a second)
    def draw_fast(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        x0, y0, w, h = PIC[0], 760, PIC[2], 300
        if first:
            kf = clamp(kk("fast6", 0.45))
            if kf > 0.02:                                     # a runner dashes across above the picture
                ux = prog(t, T["fast6"] - 0.1, T["miss6"] + 0.6)
                runner_side(c, lerp(90, 960, ux), 712, 0.85 * clamp(kf), a, col=PINK, t=t, pace=1.6)
            photo_scene(c, x0, y0, w, h, a, u=1.0, step=84.0)
            km = clamp(kk("miss6", 0.45))
            if km > 0.02:
                for i in range(1, 10):
                    xx = x0 + 84 * i - 38
                    xmark(c, xx, y0 + h / 2 + 24 * math.sin(i * 2.1), clamp(km), a * 0.9, size=15, lw=7)
                self.say(c, "u_missed", 540, y0 + h + 78, 40, RL, a=clamp(km * 1.5) * a)
        else:
            kd = e_io(prog(t, T["thou7"] - 0.2, T["sec7"] + 0.8))
            step = lerp(84.0, 6.0, kd)
            kc = clamp(kk("cam7", 0.45))
            fl = (0.5 + 0.5 * abs(math.sin(t * 19.0))) * clamp(kd * 3)
            finish_cam(c, 190, 655, 0.6 * clamp(kc), a * clamp(kc * 1.5), glow=fl)
            photo_scene(c, x0, y0, w, h, a, u=1.0, step=step if step > 6.5 else 0.0)
            kn = clamp(kk("thou7", 0.45))
            if kn > 0.02:
                n = int(100 + 9899 * kd)
                lcd(c, 700, 655, 360 * clamp(kn), 96 * clamp(kn), "%04d" % n, a, on=1.0)
                self.say(c, "u_sps", 700, y0 + h + 78, 34, GL, a=clamp(kn * 1.5) * a)
        self._end(c)

    def ui_fast(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("fastc", s("break3") + 0.1, CYAN, 46), ("missc", T["few6"] - 0.3, WARN, 42)], s("fix3") - 0.1)
            self.badge("alert", T["miss6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["miss6"] + 0.1, 1.0)
        else:
            self.seq([("thouc", s("fix3") + 0.1, GOOD, 44)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: clock (break4: question marks on the ruler; fix4: the start starts a clock)
    def draw_clock(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        x0, y0, w, h = 110, 700, 860, 290
        photo_scene(c, x0, y0, w, h, a, u=1.0, ticks=1.0)
        tick_x = [x0 + 14 + (w - 28) * i / 8.0 for i in range(9)]
        if first:
            n = int(9 * prog(t, T["time8"] - 0.4, T["clock8"] + 0.3))
            for i in range(min(n, 9)):
                text(c, "?", tick_x[i], y0 + h + 130, 56, HILITE, "Poppins-Black", a=a, stroke_color="#0B0B0B", stroke_w=7)
            kc = clamp(kk("clock8", 0.45))
            if kc > 0.02:
                analog(c, 540, 626, 58 * clamp(kc), a * clamp(kc * 1.5), m=30.0, h=200.0, glow=0.0)
                text(c, "?", 650, 650, 90 * clamp(kc), HILITE, "Poppins-Black", a=a, stroke_color="#0B0B0B", stroke_w=9)
        else:
            ks = clamp(kk("start9", 0.45))
            if ks > 0.02:
                speaker(c, 150, 630, 52 * clamp(ks), a * clamp(ks * 1.5), k=clamp(1.0 - prog(t, T["start9"], T["start9"] + 1.2)), t=t)
            kb = e_out(prog(t, T["start9"] + 0.05, T["start9"] + 0.5))
            if 0.01 < kb < 0.99:
                star4(c, 150, 630, 2.4 * kb, 1.0 - kb)
            kcl = clamp(kk("clock9", 0.45))
            if kcl > 0.02:
                arrow(c, 250, 630, 380, 630, GOLD, 0.9 * a * clamp(kcl), w=6, head=16)
                run_t = max(0.0, t - T["itself9"]) if t > T["itself9"] else 0.0
                lcd(c, 650, 630, 400 * clamp(kcl), 84 * clamp(kcl), "%6.3f" % (run_t * 0.9), a, on=1.0)
            kst = prog(t, T["every9"] - 0.1, T["stamp9"] + 0.6)
            n = int(9 * kst)
            for i in range(min(n + (1 if kst > 0 else 0), 9)):
                text(c, "%.3f" % (0.004 * (i + 1)), tick_x[i], y0 + h + 126, 22, GOLD, "Poppins-Bold", a=a)
            if kst > 0.1:
                self.say(c, "u_stamp", 540, y0 + h + 176, 32, GOLD, a=a * clamp(kst * 2))
        self._end(c)

    def ui_clock(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("clkc", s("break4") + 0.1, CYAN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["clock8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["clock8"] + 0.1, 1.0)
        else:
            self.seq([("startc", s("fix4") + 0.1, CYAN, 44), ("stampc", T["every9"] - 0.3, GOOD, 42)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: a phone tower in space is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        planet(c, 540, 1500 + 80 * (1 - clamp(k)), 400, a)
        phone_mast(c, 540, 1118 + 80 * (1 - clamp(k)), 0.95 * clamp(k), a, t=t, arcs=clamp(g))
        for dx, dy, ss_, ph_ in ((-360, -250, 0.8, 0.0), (350, -330, 0.7, 1.7), (-300, -90, 0.6, 3.1)):
            star4(c, 540 + dx, 900 + dy, ss_ * clamp(g) * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    # ------------------------------------------------------------------ set: stat (a counter to 40,000; two torsos 0.005 s apart)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        k1 = clamp(kk("s1"))
        k0 = clamp(k) * (1.0 - clamp(k1 * 1.6))                  # the camera while the sentence starts, until the number comes
        if k0 > 0.02:
            finish_cam(c, 540, 880, 1.45 * k0, a * clamp(k0 * 1.5), glow=0.55 + 0.35 * abs(math.sin(t * 5.0)))
        if k1 > 0.02:
            photo_scene(c, 150, 625, 780, 170, a * clamp(k1 * 1.5), u=1.0, border=True)
            n = int(40000 * e_out(prog(t, T["s1"] + 0.1, T["s1"] + 2.2)))
            lcd(c, 540, 872, 480, 84, "%05d" % n, a * clamp(k1 * 1.5), on=1.0)
            self.say(c, "u_sps", 540, 944, 28, GL, a=clamp(k1 * 1.5) * a)
        k2 = clamp(kk("s2"))
        if k2 > 0.02:
            ty = 1070
            c.drawLine(150, ty, 930, ty, P("#475569", a * k2, stroke=6))
            ax, bx = 470, 580
            for xx, col, key in ((ax, PINK, "u_first"), (bx, CYAN, "u_second")):
                c.drawRRect(rr(xx - 22, ty - 96, 44, 78, 16), P(col, a * k2))
                c.drawRRect(rr(xx - 22, ty - 96, 44, 78, 16), P("#0B1220", 0.6 * a * k2, stroke=3))
                c.drawLine(xx, ty - 12, xx, ty + 14, P("#E2E8F0", a * k2, stroke=3))
                self.say(c, key, xx + (-1 if xx == ax else 1) * 100, ty - 57, 28, col, a=clamp(k2 * 1.5) * a)
            c.drawLine(ax, ty + 34, bx, ty + 34, P(GOLD, a * k2, stroke=5))
            c.drawLine(ax, ty + 22, ax, ty + 46, P(GOLD, a * k2, stroke=5))
            c.drawLine(bx, ty + 22, bx, ty + 46, P(GOLD, a * k2, stroke=5))
            self.say(c, "u_gap", (ax + bx) / 2, ty + 80, 30, GOLD, a=clamp(k2 * 1.5) * a)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a kid and a dog race for the last cookie)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        gy = 1110
        c.drawRect(R(50, gy, 980, 90), lin_paint(0, gy, 0, gy + 90, ["#5A4636", "#3A2C22"]))
        c.drawRect(R(50, gy - 6, 980, 10), P("#8B6B4F"))
        kj = clamp(kk("cookie14", 0.45))
        line_x = 690
        SC = 1.9
        gk = gy - 92                                          # the kid runs in the lane behind the dog
        if kj > 0.02:
            kid_dog_cookie(c, "jar", 880, gy - 14, 1.55 * kj, a * clamp(kj * 1.5))
            c.drawRect(R(line_x - 4, gk - 190, 8, gy - gk + 200), P("#F8FAFC", a * clamp(kj)))
        tf = T["nose14"] + 0.45                               # the freeze: the photo is taken
        run = 1.0 if t < tf else 0.0
        tt = min(t, tf)
        p = clamp(prog(tt, s("tag") + 0.1, tf))
        dog_nose = line_x - 4 - 560 * (1.0 - p)
        lead = e_io(prog(tt, T["cookie14"], tf - 0.1))        # the kid is ahead at first, the dog wins by a nose
        kid_front = dog_nose - lerp(-60.0, 22.0, lead)
        kid_dog_cookie(c, "kid", kid_front - 28 * 0.62 * SC * 0.85, gk, SC * 0.85 * clamp(k), a, t=tt, run=run)
        kid_dog_cookie(c, "dog", dog_nose - 118.5 * SC, gy, SC * clamp(k), a, t=tt, run=run)
        if t >= tf:
            f = max(0.0, 1.0 - (t - tf) / 0.35)
            if f > 0.01:
                c.drawRect(R(50, 560, 980, 640), P("#FFFFFF", 0.85 * f))
            kn = clamp(e_back(prog(t, tf, tf + 0.4)))
            nx, ny = dog_nose - 6, gy - 72 * SC
            c.drawCircle(nx, ny, 44 * kn, P("#FBBF24", a * kn, stroke=7))
            self.say(c, "u_nose", nx - 90, gy - 340, 40, GOLD, a=clamp(kn * 1.5) * a)
            arrow(c, nx - 90, gy - 314, nx - 24, ny - 44, GOLD, 0.9 * a * clamp(kn), w=6, head=16)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["dog14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 1841), -10), (0.1, sfx.pop(1842), -6), (T["photo1"], sfx.pop(1843), -6), (T["pic1"], sfx.riser(0.8, 1844), -14),
              (T["moment1"], sfx.pop(1845), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 1846), -6)] + [(tc, sfx.click(1847 + i), -8) for i, tc in enumerate(self.tc1)]
        ev += [(T["winner2"], sfx.pop(1850), -6), (T["winner2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 1851), -6), (T["camera3"], sfx.pop(1852), -6), (T["line3"], sfx.click(1853), -4),
               (T["thin3"], sfx.pop(1854), -6), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 1855), -6), (min(T["slice4"], s("break2") + 0.2) + 0.05, sfx.pop(1856), -6), (T["pic4"], sfx.pop(1857), -6),
               (T["moment4"], sfx.womp(), -10), (T["moment4"] + 0.15, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 1858), -6), (T["lays5"], sfx.riser(1.2, 1859), -12), (T["time5"], sfx.pop(1860), -6),
               (T["streak5"], sfx.pop(1861), -6), (T["f2end"], sfx.ding(), -8), (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 1862), -6), (T["fast6"], sfx.pop(1863), -6), (T["miss6"], sfx.buzz(0.4), -14),
               (T["miss6"] + 0.1, sfx.womp(), -10), (T["miss6"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 1864), -6), (T["cam7"], sfx.pop(1865), -6), (T["thou7"], sfx.riser(1.4, 1866), -12),
               (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 1867), -6), (T["time8"], sfx.pop(1868), -6), (T["clock8"], sfx.pop(1869), -6),
               (T["clock8"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 1870), -6), (T["start9"], sfx.pop(1871), -6), (T["start9"] + 0.1, sfx.thud(0.3), -8),
               (T["itself9"], sfx.click(1872), -4), (T["every9"], sfx.tick(), -12), (T["stamp9"], sfx.pop(1873), -6),
               (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(1874), 0), (T["follow"] - 0.15, sfx.pop(1875), -4), (T["next10"], sfx.pop(1876), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 1877), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 1878), -6), (min(T["picks11"], s("reveal") + 0.2) + 0.05, sfx.pop(1879), -6), (T["torso11"], sfx.pop(1880), -6),
               (T["torso11"] + 0.1, sfx.ding(), -8), (T["head11"], sfx.pop(1881), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 1882), -6), (T["s1"], sfx.pop(1883), -3), (T["s2"], sfx.pop(1884), -3),
               (T["s1"] + 0.3, sfx.riser(1.8, 1885), -14), (T["s2"] + 0.2, sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(1886), -2), (T["cong2"], sfx.sparkle(1.4, 18, 1887), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 1888), -6), (T["cookie14"], sfx.pop(1889), -6), (T["dog14"], sfx.pop(1890), -6),
               (T["nose14"] + 0.45, sfx.click(1891), -2), (T["nose14"] + 0.5, sfx.sparkle(0.9, 8, 1892), -6)]
        return ev


NAME = "photofinish"
EPISODE = PhotoFinish
