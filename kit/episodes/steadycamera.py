"""Episode 182 - the steady camera (STYLE v4, look 3).  A shake too small to feel can ruin a photo.  The camera feels the shake with a tiny gyro
chip that senses turning, but something must move to cancel it, fast: one piece of the lens floats on magnets and slides against the shake
(the way a loudspeaker moves its cone) but fixes only tilts, not a twist around the lens; so a second kind moves the chip that catches the
light in up to five ways, even a twist; video needs a steady picture and magnets can only move so far, so video also crops the picture and
slides the crop against the shake, for a narrower view.  A tenth of a degree is too small to feel; on a long lens it slides the picture about
a millimeter (the researched entry 182 of kit/series/LINEUP.md and higgsfield/ideas.md section CM).
Made-up phone and pictures: no brand, no logo, no gyro rate for lenses, no crop figure, "one of the first" never claimed.

Sets: front (hook: a shaking phone and a photo that smears; break1: the same with the hand's arrows and a "?"; reveal: the phone, a gyro and a
lens piece that moves against the shake; closer: the whole phone with sparkles), sense (fix1: the phone and a gyro chip; break2: a signal
that has nothing to move), lens (fix2: a lens barrel, the floating piece, magnets and a loudspeaker; break3: it slides but cannot twist),
sensor (fix3: an image sensor with five ways to move; break4: the sensor hits the wall of its cage), crop (fix4: a window that slides over
the picture), teaser (cta: a railway), stat (a long lens, a tiny angle and a millimeter), tag (a waiter on a bumpy floor).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from moonlander import chip_icon, restart_arrow
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
SKY = "#7DD3FC"


class SteadyCamera(Room5, Mix, EpisodeV2):
    BUILD_NO = 182
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "STEADY CAMERA", "ar_sa": "كاميرا ثابتة"}
    EMPH = {"en": ["SHAKE", "SMALL", "RUIN", "HAND", "SMEARS", "STILL", "FEELS", "GYRO", "TURNING", "ENOUGH", "MOVE", "FAST", "LENS",
                   "MAGNETS", "LOUDSPEAKER", "TILTS", "TWIST", "CANNOT", "SECOND", "CHIP", "FIVE", "VIDEO", "FAR", "CROPS", "SLIDES",
                   "NARROWER", "FOLLOW", "RAILWAY", "STOP", "MOVES", "DEGREE", "MILLIMETER", "CONGRATS", "YOURSELF", "WAITER", "BUMPY",
                   "SPILLS"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["اهتزاز", "صغير", "يخرّب", "إيدك", "تتشوّش", "تثبّت", "جايرو", "بالدوران", "يكفي", "يتحرك",
                                                    "بسرعة", "العدسة", "مغناطيس", "السماعة", "الميلان", "اللفّة", "الشريحة", "بخمس",
                                                    "الفيديو", "لمسافة", "يقصّ", "ويحرك", "أضيق", "تابعنا", "قطار", "توقف", "وتحرك", "درجة",
                                                    "مليمتر", "مبروك", "ومبروك", "بنفسك", "نادل", "مطبات", "ينسكب"]]}
    KEYS = {"ar_sa": {
        ("hook", "SHAKE"): "اهتزاز", ("hook", "SMALL"): "صغير", ("hook", "RUIN"): "يخرب",
        ("break1", "HAND"): "ايدك", ("break1", "SMEARS"): "تتشوش", ("break1", "STILL"): "تثبت",
        ("fix1", "FEELS"): "تحس", ("fix1", "GYRO"): "جايرو", ("fix1", "TURNING"): "بالدوران",
        ("break2", "ENOUGH"): "يكفي", ("break2", "MOVE"): "يتحرك", ("break2", "FAST"): "بسرعه",
        ("fix2", "LENS"): "العدسه", ("fix2", "MAGNETS"): "مغناطيس", ("fix2", "LOUDSPEAKER"): "السماعه",
        ("break3", "TILTS"): "الميلان", ("break3", "CANNOT"): "وما", ("break3", "TWIST"): "اللفه",
        ("fix3", "SECOND"): "ثاني", ("fix3", "CHIP"): "الشريحه", ("fix3", "FIVE"): "بخمس",
        ("break4", "VIDEO"): "الفيديو", ("break4", "MAGNETS"): "والمغناطيس", ("break4", "FAR"): "لمسافه",
        ("fix4", "CROPS"): "يقص", ("fix4", "SLIDES"): "ويحرك", ("fix4", "NARROWER"): "اضيق",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "RAILWAY"): "قطار",
        ("reveal", "STOP"): "توقف", ("reveal", "FEELS"): "تحس", ("reveal", "MOVES"): "وتحرك",
        ("stat", "DEGREE"): "درجه", ("stat", "MILLIMETER"): "مليمتر",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "WAITER"): "نادل", ("tag", "BUMPY"): "مطبات", ("tag", "SPILLS"): "ينسكب"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a railway"),
                   "stat": [("0.1°", "TOO SMALL TO FEEL"), ("1 mm", "ON A LONG LENS")],
                   "L": {"name": "STEADY CAMERA", "hookc": "A TINY SHAKE CAN RUIN A PHOTO", "smearc": "YOUR HAND MOVES, THE PICTURE SMEARS",
                         "whyc": "HOW DOES IT HOLD STILL?", "feelc": "THE CAMERA FEELS THE SHAKE", "gyroc": "A GYRO CHIP SENSES TURNING",
                         "enoughc": "FEELING IS NOT ENOUGH", "movec": "SOMETHING MUST MOVE, FAST", "lensc": "A LENS PIECE FLOATS ON MAGNETS",
                         "spkc": "LIKE A LOUDSPEAKER CONE", "tiltc": "IT FIXES ONLY TILTS", "twistc": "IT CANNOT FIX A TWIST",
                         "secc": "A SECOND KIND MOVES THE CHIP", "fivec": "IN UP TO FIVE WAYS", "vidc": "VIDEO NEEDS A STEADY PICTURE",
                         "farc": "MAGNETS MOVE ONLY SO FAR", "cropc": "VIDEO CROPS THE PICTURE", "slidec": "AND SLIDES THE CROP AGAINST THE SHAKE",
                         "rv1": "IT CANNOT STOP YOUR HAND", "rv2": "IT MOVES SOMETHING AGAINST IT", "tag1": "A STEADY CAMERA IS A WAITER",
                         "tag2": "WHO NEVER SPILLS A DROP",
                         "u_shake": "SHAKE", "u_smear": "SMEARED", "u_hand": "HAND MOVES", "u_gyro": "GYRO CHIP", "u_turn": "TURNING",
                         "u_lens": "LENS PIECE", "u_mag": "MAGNETS", "u_spk": "LOUDSPEAKER", "u_tilt": "TILT", "u_twist": "TWIST",
                         "u_chip": "IMAGE SENSOR", "u_five": "5 WAYS", "u_limit": "LIMIT", "u_video": "VIDEO", "u_wide": "WHOLE PICTURE",
                         "u_narrow": "NARROWER VIEW", "u_next": "NEXT", "u_deg": "0.1°", "u_mm": "1 mm", "u_nospill": "NO SPILL",
                         "u_sig": "SHAKE SIGNAL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: سكة قطار"),
                      "stat": [("0.1°", "ما تحس فيها"), ("1 ملم", "في عدسة طويلة")],
                      "L": {"name": "كاميرا ثابتة", "hookc": "اهتزاز صغير يخرّب الصورة", "smearc": "إيدك تهتز، والصورة تتشوّش",
                            "whyc": "كيف تثبّت؟", "feelc": "الكاميرا تحس بالاهتزاز", "gyroc": "شريحة جايرو تحس بالدوران",
                            "enoughc": "الإحساس ما يكفي", "movec": "لازم شي يتحرك بسرعة", "lensc": "قطعة عدسة تطفو على مغناطيس",
                            "spkc": "مثل غشاء السماعة", "tiltc": "تصلح الميلان بس", "twistc": "وما تصلح اللفّة",
                            "secc": "نوع ثاني يحرك الشريحة", "fivec": "بخمس اتجاهات", "vidc": "الفيديو يحتاج صورة ثابتة",
                            "farc": "المغناطيس يتحرك لمسافة قصيرة", "cropc": "الفيديو يقصّ الصورة", "slidec": "ويحرك القصّة عكس الاهتزاز",
                            "rv1": "ما توقف يدك", "rv2": "تحرك شي عكسها", "tag1": "الكاميرا الثابتة مثل نادل",
                            "tag2": "ما ينسكب منه شي",
                            "u_shake": "اهتزاز", "u_smear": "متشوّشة", "u_hand": "اليد تهتز", "u_gyro": "شريحة جايرو", "u_turn": "الدوران",
                            "u_lens": "قطعة العدسة", "u_mag": "مغناطيس", "u_spk": "سماعة", "u_tilt": "ميلان", "u_twist": "لفّة",
                            "u_chip": "الشريحة", "u_five": "5 اتجاهات", "u_limit": "الحد", "u_video": "فيديو", "u_wide": "الصورة كاملة",
                            "u_narrow": "زاوية أضيق", "u_next": "الجاي", "u_deg": "0.1°", "u_mm": "1 ملم", "u_nospill": "ما ينسكب",
                            "u_sig": "إشارة الاهتزاز"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "shake1": ("hook", "SHAKE", 0.15), "small1": ("hook", "SMALL", 0.4), "ruin1": ("hook", "RUIN", 0.85),
            "hand2": ("break1", "HAND", 0.15), "smears2": ("break1", "SMEARS", 0.45), "still2": ("break1", "STILL", 0.9),
            "feels3": ("fix1", "FEELS", 0.2), "gyro3": ("fix1", "GYRO", 0.55), "turning3": ("fix1", "TURNING", 0.9),
            "enough4": ("break2", "ENOUGH", 0.3), "move4": ("break2", "MOVE", 0.55), "fast4": ("break2", "FAST", 0.92),
            "lens5": ("fix2", "LENS", 0.12), "magnets5": ("fix2", "MAGNETS", 0.3), "loud5": ("fix2", "LOUDSPEAKER", 0.78),
            "tilts6": ("break3", "TILTS", 0.3), "cannot6": ("break3", "CANNOT", 0.5), "twist6": ("break3", "TWIST", 0.85),
            "second7": ("fix3", "SECOND", 0.15), "chip7": ("fix3", "CHIP", 0.4), "five7": ("fix3", "FIVE", 0.7),
            "video8": ("break4", "VIDEO", 0.15), "magnets8": ("break4", "MAGNETS", 0.5), "far8": ("break4", "FAR", 0.92),
            "crops9": ("fix4", "CROPS", 0.25), "slides9": ("fix4", "SLIDES", 0.55), "narrow9": ("fix4", "NARROWER", 0.88),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "RAILWAY", 0.85),
            "stop11": ("reveal", "STOP", 0.25), "feels11": ("reveal", "FEELS", 0.5), "moves11": ("reveal", "MOVES", 0.8),
            "deg12": ("stat", "DEGREE", 0.3), "mm12": ("stat", "MILLIMETER", 0.85),
            "cong13": ("closer", "CONGRATS", 0.16),
            "waiter14": ("tag", "WAITER", 0.3), "bumpy14": ("tag", "BUMPY", 0.5), "spills14": ("tag", "SPILLS", 0.8)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["shake1", "small1", "ruin1"], 0.5)
        chain(T, ["hand2", "smears2", "still2"], 0.6)
        chain(T, ["feels3", "gyro3", "turning3"], 0.6)
        chain(T, ["enough4", "move4", "fast4"], 0.6)
        chain(T, ["lens5", "magnets5", "loud5"], 0.6)
        chain(T, ["tilts6", "cannot6", "twist6"], 0.6)
        chain(T, ["second7", "chip7", "five7"], 0.6)
        chain(T, ["video8", "magnets8", "far8"], 0.6)
        chain(T, ["crops9", "slides9", "narrow9"], 0.6)
        chain(T, ["stop11", "feels11", "moves11"], 0.6)
        chain(T, ["waiter14", "bumpy14", "spills14"], 0.6)
        T["f1end"] = min(T["turning3"] + 1.2, s("break2") - 0.5)
        T["f2end"] = min(T["loud5"] + 1.5, s("break3") - 0.5)
        T["f3end"] = min(T["five7"] + 1.8, s("break4") - 0.5)
        T["f4end"] = min(T["narrow9"] + 1.4, s("cta") - 0.5)
        T["s1"] = max(T["deg12"], s("stat") + 0.9)
        T["s2"] = max(T["mm12"], T["s1"] + 1.8)
        for lab, ph, d in (("fix1", "sense", 1), ("fix2", "lens", -1), ("fix3", "sensor", 1), ("fix4", "crop", -1), ("cta", "teaser", 1),
                           ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["still2"], T["f1end"]), (T["fast4"], T["f2end"]), (T["twist6"], T["f3end"]), (T["far8"], T["f4end"])]
        self.shakes = [(T["still2"] - 0.1, 0.25, 3), (T["f1end"], 0.3, 4), (T["fast4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["twist6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["far8"], 0.4, 6), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ small helpers
    @staticmethod
    def wob(t, amp, f1=23.0, f2=37.0):
        return amp * math.sin(t * f1) + 0.55 * amp * math.sin(t * f2 + 1.0)

    # ------------------------------------------------------------------ set: front (hook, break1, reveal, closer)
    def draw_front(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "reveal", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph in ("hook", "reveal", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph in ("hook", "break1"):
            self._front_shake(c, t, ph, k, a, kk)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a, kk)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_shake(self, c, t, ph, k, a, kk):
        T = self.T
        ks = clamp(kk("shake1", 0.4)) if ph == "hook" else 1.0
        amp = 2.2 * ks if ph == "hook" else 2.2 + 2.6 * prog(t, T["hand2"] - 0.1, T["hand2"] + 0.8)
        ang = self.wob(t, amp)
        jx = 0.9 * ang
        if ph == "hook":
            blur = 24.0 * prog(t, T["small1"], T["ruin1"] + 0.7)
        else:
            blur = 24.0 + 3.0 * math.sin(t * 20.0)
        phone_back(c, 300 + jx, 880, 0.62 * clamp(k), a, ang=ang)
        if ks > 0.3:
            for i in (1, 2):
                rad = 210.0 + 38.0 * i
                al = a * (0.85 - 0.3 * i) * (0.6 + 0.4 * math.sin(t * 20.0 + i)) * ks
                c.drawArc(R(300 - rad, 880 - rad, 2 * rad, 2 * rad), -18.0, 36.0, False, P("#E2E8F0", al, stroke=7))
                c.drawArc(R(300 - rad, 880 - rad, 2 * rad, 2 * rad), 162.0, 36.0, False, P("#E2E8F0", al, stroke=7))
        arrow(c, 430, 880, 600, 880, GOLD, 0.85 * a * clamp(k), w=6, head=18)
        photo(c, 790, 880, 300, 380, a * clamp(k), blur=blur)
        if ph == "hook":
            if ks > 0.3:
                self.say(c, "u_shake", 300, 1160, 34, "#E2E8F0", a=clamp(ks * 1.5) * a)
            if blur > 8:
                self.say(c, "u_smear", 790, 1160, 34, WARN, a=clamp(blur / 14.0) * a)
        else:
            kh = clamp(kk("hand2", 0.4))
            if kh > 0.02:
                for sg in (-1, 1):
                    arrow(c, 300 + sg * 20, 1108, 300 + sg * (20 + 90 * kh), 1108, ORG, 0.95 * a * clamp(kh), w=8, head=22)
                self.say(c, "u_hand", 300, 1170, 32, ORG, a=clamp(kh * 1.5) * a)
            self.say(c, "u_smear", 790, 1160, 34, WARN, a=a)
            self.q(c, t, T["still2"], 545, 700, 140)

    def _front_reveal(self, c, t, k, a, kk):
        T = self.T
        kg = clamp(kk("feels11", 0.45))
        kl = clamp(kk("moves11", 0.45))
        ksw = clamp(kk("stop11", 0.4))
        sh = self.wob(t, 7.0, 11.0, 17.0)
        ang = 0.5 * self.wob(t, 4.0)
        phone_back(c, 215, 880, 0.55 * clamp(k), a, ang=ang)
        if ksw > 0.02:
            for sg in (-1, 1):
                arrow(c, 215 + sg * 18, 1090, 215 + sg * (18 + 70 * ksw), 1090, ORG, 0.95 * a * clamp(ksw), w=8, head=20)
            no_sign(c, 215, 1090, 54 * ksw, a * clamp(ksw * 1.5))
        if kg > 0.02:
            arrow(c, 340, 880, 430, 880, GOLD, 0.85 * a * clamp(kg), w=6, head=18)
            gyro(c, 520, 880, 0.78 * kg, a * clamp(kg * 1.5), t=t, spin=1.0)
            self.say(c, "u_gyro", 520, 1060, 30, "#E2E8F0", a=clamp(kg * 1.5) * a)
        if kl > 0.02:
            arrow(c, 620, 880, 700, 880, GOLD, 0.85 * a * clamp(kl), w=6, head=18)
            bx, by = 840, 880
            c.save()
            c.translate(0, sh * clamp(kl))
            barrel(c, bx, by, 290 * clamp(kl), 190 * clamp(kl), a * clamp(kl * 1.5))
            c.restore()
            lens_piece(c, bx, by, 120 * clamp(kl), 36, a * clamp(kl * 1.5), tint="#FBBF24")
            if kl > 0.6:
                dirn = -1.0 if math.cos(t * 11.0) > 0 else 1.0
                arrow(c, bx + 150, by, bx + 150, by + dirn * 70, GL, 0.95 * a * clamp(kl), w=8, head=20)
                self.say(c, "u_lens", bx, 1060, 30, GL, a=clamp(kl * 1.5) * a)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        phone_back(c, 390.0, 880.0, 0.92 * clamp(k), a, ang=0.0, glow=0.6 + 0.4 * math.sin(t * 4.0))
        kp = e_back(prog(t, s("closer") + 0.1, s("closer") + 0.6))
        arrow(c, 560, 880, 640, 880, GOLD, 0.85 * a * clamp(kp), w=6, head=18)
        photo(c, 820, 880, 270 * clamp(kp), 340 * clamp(kp), a * clamp(kp * 1.5), blur=0.0)
        check_mark(c, 940, 700, clamp(kp), 1.0, size=30, lw=12)
        for dx, dy, ss_, ph_ in ((-420, -330, 1.0, 0.0), (400, -350, 0.8, 1.7), (-380, 40, 0.7, 3.1), (420, 20, 0.9, 2.2)):
            star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("smearc", s("break1") + 0.1, ORG, 42), ("whyc", T["still2"] - 0.3, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["still2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["still2"] + 0.1, 1.0)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["feels11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: sense (fix1: a gyro chip; break2: a signal and nothing to move)
    def draw_sense(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix1", "break2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "fix1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        ang = self.wob(t, 4.5)
        if ph == "fix1":
            kf = clamp(kk("feels3", 0.4))
            kc = clamp(kk("gyro3", 0.45))
            kt = clamp(kk("turning3", 0.4))
            phone_back(c, 270 + 0.9 * ang, 880, 0.55 * clamp(k), a, ang=ang)
            if kf > 0.02:
                wave(c, 400, 600, 880, 18.0, 46.0, ph=t * 14.0, col=GOLD, a=0.9 * a * clamp(kf), w=7, env=None)
            if kc > 0.02:
                chip_icon(c, 770, 880, 1.0 * kc, a * clamp(kc * 1.5), t=t)
                gyro(c, 770, 880, 0.46 * kc, a * clamp(kc * 1.5), t=t, spin=1.0 + 2.0 * kt)
                self.say(c, "u_gyro", 770, 1100, 32, "#E2E8F0", a=clamp(kc * 1.5) * a)
            if kt > 0.02:
                restart_arrow(c, 770, 880, 176 * kt, a * clamp(kt * 1.5), ang=t * 140.0, col=CYAN, w=12)
                self.say(c, "u_turn", 770, 690, 32, CYAN, a=clamp(kt * 1.5) * a)
        else:
            ke = clamp(kk("enough4", 0.4))
            km = clamp(kk("move4", 0.45))
            kf_ = clamp(kk("fast4", 0.4))
            phone_back(c, 200, 880, 0.5 * clamp(k), a, ang=ang)
            chip_icon(c, 830, 880, 0.7, a, t=t)
            gyro(c, 830, 880, 0.32, a, t=t, spin=1.0)
            wave(c, 430, 740, 880, 20.0, 50.0, ph=t * 14.0, col=GOLD, a=0.9 * a, w=7, env=None)
            if ke > 0.02:
                self.say(c, "u_sig", 640, 772, 26, GOLD, a=clamp(ke * 1.5) * a)
            if km > 0.02:
                dy = 40.0 * math.sin(t * 9.0) * (1.0 if kf_ > 0.3 else 0.5) * clamp(km)
                lens_piece(c, 520, 880 + dy, 190 * clamp(km), 52, a * clamp(km * 1.5), tint=CYAN)
                for sg in (-1, 1):
                    arrow(c, 520, 880 + sg * 120, 520, 880 + sg * 180, GOLD, 0.95 * a * clamp(km), w=8, head=20)
                self.say(c, "u_lens", 520, 1130, 30, "#E2E8F0", a=clamp(km * 1.5) * a)
            if kf_ > 0.02:
                bolt(c, 520, 720, 1.5 * kf_, col="#FACC15", a=a * clamp(kf_ * 1.5))
            self.q(c, t, T["enough4"], 380, 740, 120)
        self._end(c)

    def ui_sense(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("feelc", s("fix1") + 0.1, CYAN, 44), ("gyroc", T["gyro3"] - 0.3, GOOD, 42)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("enoughc", s("break2") + 0.1, CYAN, 46), ("movec", T["move4"] - 0.3, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["fast4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["fast4"] + 0.1, 1.0)

    # ------------------------------------------------------------------ set: lens (fix2: a floating piece on magnets; break3: it cannot twist)
    def draw_lens(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix2", "break3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "fix2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        by = 880.0
        sh = self.wob(t, 11.0, 9.0, 15.0)
        kl = clamp(k) if ph == "fix2" else 1.0                  # the barrel and the lens piece come in with the beat, not with the word
        km = clamp(kk("magnets5", 0.45)) if ph == "fix2" else 1.0
        slide = e_io(prog(t, T["loud5"] - 0.3, T["loud5"] + 0.4)) if ph == "fix2" else e_io(prog(t, T["cannot6"] - 0.35, T["cannot6"] + 0.35))
        bx = lerp(540.0, 345.0, slide)
        c.save()
        c.translate(0, sh * clamp(kl))
        barrel(c, bx, by, 480 * clamp(kl), 250 * clamp(kl), a * clamp(kl * 1.5))
        for my in (by - 158, by + 158):
            bar_magnet(c, bx, my, 170 * km, 46 * km, a * clamp(km * 1.5), glow=0.6 * km)
        c.restore()
        lens_piece(c, bx, by, 190 * clamp(kl), 48, a * clamp(kl * 1.5), tint="#FBBF24")
        add_glow(c, bx, by, 140 * clamp(kl), "#FBBF24", 0.28 * a * clamp(kl))
        if kl > 0.6:
            dirn = -1.0 if math.cos(t * 9.0) > 0 else 1.0
            arrow(c, bx + 84, by, bx + 84, by + dirn * 70, GL, 0.95 * a * clamp(kl), w=8, head=20)
        if ph == "fix2":
            if kl > 0.5:
                self.say(c, "u_lens", bx, by - 205, 30, GOLD, a=clamp(kl * 1.5) * a)
            if km > 0.5:
                self.say(c, "u_mag", bx, by + 250, 30, "#E2E8F0", a=clamp(km * 1.5) * a)
            ksp = clamp(kk("loud5", 0.45))
            if ksp > 0.02:
                arrow(c, 620, 880, 690, 880, GOLD, 0.85 * a * clamp(ksp), w=6, head=18)
                speaker(c, 850, 880, 110 * ksp, a * clamp(ksp * 1.5), k=math.sin(t * 12.0), t=t)
                self.say(c, "u_spk", 850, 1050, 30, "#E2E8F0", a=clamp(ksp * 1.5) * a)
        else:
            kt = clamp(kk("tilts6", 0.4))
            kc = clamp(kk("cannot6", 0.45))
            kw = clamp(kk("twist6", 0.4))
            if kt > 0.02:
                check_mark(c, bx + 255, by - 150, clamp(kt), 1.0, size=28, lw=12)
                self.say(c, "u_tilt", bx + 255, by - 200, 30, GL, a=clamp(kt * 1.5) * a)
            if kc > 0.02:
                lens_cam(c, 830, 880, 95 * kc, a * clamp(kc * 1.5))
            if kw > 0.02:
                no_sign(c, 830, 880, 172 * kw, a * clamp(kw * 1.5) * 0.6)
                arc_arrow(c, 830, 880, 132 * kw, -40.0 + 40.0 * math.sin(t * 5.0), 200.0 + 40.0 * math.sin(t * 5.0), PINK, a * clamp(kw * 1.5), w=12)
                self.say(c, "u_twist", 830, 1128, 32, PINK, a=clamp(kw * 1.5) * a)
        self._end(c)

    def ui_lens(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.seq([("lensc", s("fix2") + 0.1, CYAN, 42), ("spkc", T["loud5"] - 0.3, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.seq([("tiltc", s("break3") + 0.1, CYAN, 46), ("twistc", T["cannot6"] - 0.3, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["twist6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["twist6"] + 0.1, 1.0)

    # ------------------------------------------------------------------ set: sensor (fix3: five ways to move; break4: the wall of the cage)
    def draw_sensor(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix3", "break4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "fix3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "fix3":
            self._sensor_fix(c, t, a, kk)
        else:
            self._sensor_break(c, t, a, kk)
        self._end(c)

    def _sensor_fix(self, c, t, a, kk):
        T = self.T
        cx, cy = 540.0, 880.0
        k2 = clamp(kk("second7", 0.45))
        kc = clamp(kk("chip7", 0.4))
        n5 = 5.0 * prog(t, T["five7"] - 0.1, T["five7"] + 1.6)
        mv = prog(t, T["five7"] + 0.2, T["five7"] + 2.0)
        ox = 18.0 * mv * math.sin(t * 7.0)
        oy = 14.0 * mv * math.sin(t * 9.0 + 1.0)
        roll = 9.0 * mv * math.sin(t * 6.0)
        if kc > 0.02:
            for i in range(3):
                c.drawLine(110, cy - 130 + 130 * i, cx - 150 + ox, cy - 60 + 60 * i + oy, P(CYAN, 0.55 * a * clamp(kc), stroke=6))
        sensor_icon(c, cx + ox, cy + oy, 0.85 * k2, a * clamp(k2 * 1.5), ang=roll, glow=clamp(kc) * 0.8)
        if kc > 0.5:
            self.say(c, "u_chip", cx + 235, cy + 175, 30, "#E2E8F0", a=clamp(kc * 1.5) * a)
        r = 150.0
        shown = [clamp(n5 - i) for i in range(5)]
        if shown[0] > 0.02:
            arrow(c, cx + r, cy, cx + r + 95 * shown[0], cy, GOLD, 0.95 * a * shown[0], w=9, head=24)
            arrow(c, cx - r, cy, cx - r - 95 * shown[0], cy, GOLD, 0.95 * a * shown[0], w=9, head=24)
        if shown[1] > 0.02:
            arrow(c, cx, cy - r, cx, cy - r - 95 * shown[1], GOLD, 0.95 * a * shown[1], w=9, head=24)
            arrow(c, cx, cy + r, cx, cy + r + 95 * shown[1], GOLD, 0.95 * a * shown[1], w=9, head=24)
        if shown[2] > 0.02:
            arc_arrow(c, cx, cy, 225.0, -75.0, -75.0 + 50.0 * shown[2], CYAN, a * clamp(shown[2] * 1.5), w=10)
        if shown[3] > 0.02:
            arc_arrow(c, cx, cy, 225.0, 105.0, 105.0 + 50.0 * shown[3], CYAN, a * clamp(shown[3] * 1.5), w=10)
        if shown[4] > 0.02:
            arc_arrow(c, cx, cy, 262.0, 20.0, 20.0 + 56.0 * shown[4], PINK, a * clamp(shown[4] * 1.5), w=11)
        kf = clamp(kk("five7", 0.45))
        if kf > 0.02:
            c.drawCircle(925, 690, 52 * kf, P(GOLD, a))
            c.drawCircle(925, 690, 52 * kf, P("#0B1220", 0.85 * a, stroke=5))
            text(c, "5", 925, 690 + 24 * kf, 70 * kf, "#0B1220", "Poppins-Black", a=a)
            self.say(c, "u_five", 925, 790, 28, GOLD, a=clamp(kf * 1.5) * a)

    def _sensor_break(self, c, t, a, kk):
        T = self.T
        cx, cy = 540.0, 860.0
        half = 235.0
        sh = 0.7
        lim = half - 130.0 * sh - 10.0
        kv = clamp(kk("video8", 0.45))
        km = clamp(kk("magnets8", 0.45))
        kf = clamp(kk("far8", 0.45))
        amp = 90.0 + 190.0 * prog(t, T["magnets8"], T["far8"] + 0.4)
        raw = amp * math.sin(t * 5.5)
        x = cx + max(-lim, min(lim, raw))
        hit = max(0.0, abs(raw) - lim) / 60.0
        c.drawRRect(rr(cx - half, cy - half, 2 * half, 2 * half, 26), P("#0F172A", 0.7 * a))
        for wsg in (-1, 1):
            c.drawRRect(rr(cx + wsg * half - 8, cy - half, 16, 2 * half, 8), P(mix("#64748B", "#EF4444", clamp(hit * 2.0) if (raw * wsg > 0) else 0.0), a))
        c.drawRRect(rr(cx - half, cy - half, 2 * half, 2 * half, 26), P("#CBD5E1", 0.8 * a, stroke=5))
        sensor_icon(c, x, cy, sh, a, glow=0.0)
        if km > 0.02:
            for sg in (-1, 1):
                bar_magnet_v(c, cx + sg * (half + 60), cy, 52 * km, 170 * km, a * clamp(km * 1.5), glow=0.5 * km, flip=(sg > 0))
        if kv > 0.02:
            c.save()
            c.translate(150, 690)
            c.scale(kv, kv)
            c.drawRRect(rr(-70, -48, 140, 96, 16), P("#0B1220", 0.85 * a))
            c.drawRRect(rr(-70, -48, 140, 96, 16), P("#E2E8F0", a, stroke=5))
            poly(c, [(-18, -26), (-18, 26), (28, 0)], "#E2E8F0", a)
            c.restore()
            self.say(c, "u_video", 150, 790, 28, "#E2E8F0", a=clamp(kv * 1.5) * a)
        if kf > 0.02:
            self.say(c, "u_limit", cx, cy + half + 46, 34, WARN, a=clamp(kf * 1.5) * a)

    def ui_sensor(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix3":
            self.seq([("secc", s("fix3") + 0.1, CYAN, 44), ("fivec", T["five7"] - 0.3, GOOD, 46)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)
        else:
            self.seq([("vidc", s("break4") + 0.1, CYAN, 44), ("farc", T["magnets8"] - 0.3, WARN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["far8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["far8"] + 0.1, 1.0)

    # ------------------------------------------------------------------ set: crop (fix4: a window slides over the picture)
    def draw_crop(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix4",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("fix4") - 0.1, s("fix4") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        cx, cy = 540.0, 800.0
        OW, OH = 706.0, 420.0
        CW, CH = 505.0, 301.0
        kc = e_io(prog(t, T["crops9"] - 0.1, T["crops9"] + 0.7))
        ksl = prog(t, T["slides9"] - 0.1, T["slides9"] + 0.8)
        ox = 40.0 * ksl * math.sin(t * 8.0)
        oy = 16.0 * ksl * math.sin(t * 11.0 + 1.0)
        c.save()
        c.clipRRect(rr(cx - OW / 2, cy - OH / 2, OW, OH, 14), doAntiAlias=True)
        landscape(c, cx + ox, cy + oy, OW + 160, OH + 100, a * lerp(1.0, 0.35, kc))
        c.restore()
        c.drawRRect(rr(cx - OW / 2, cy - OH / 2, OW, OH, 14), P("#CBD5E1", 0.8 * a, stroke=4))
        w_ = lerp(OW, CW, kc)
        h_ = lerp(OH, CH, kc)
        wx, wy = cx + ox * kc, cy + oy * kc
        if kc > 0.02:
            c.save()
            c.clipRRect(rr(wx - w_ / 2, wy - h_ / 2, w_, h_, 10), doAntiAlias=True)
            landscape(c, cx + ox, cy + oy, OW + 160, OH + 100, a)
            c.restore()
            crop_frame(c, wx, wy, w_, h_, a * clamp(kc * 1.5), col=GOLD, lw=9.0)
        kn = clamp(kk("narrow9", 0.45))
        if kn > 0.02:
            for yy, w2, col, key in ((cy + OH / 2 + 36, OW, "#E2E8F0", "u_wide"), (cy + OH / 2 + 90, CW, GOLD, "u_narrow")):
                arrow(c, cx, yy, cx - w2 / 2, yy, col, 0.9 * a * clamp(kn), w=6, head=16)
                arrow(c, cx, yy, cx + w2 / 2, yy, col, 0.9 * a * clamp(kn), w=6, head=16)
            self.say(c, "u_narrow", cx, cy + OH / 2 + 142, 32, GOLD, a=clamp(kn * 1.5) * a)
        self._end(c)

    def ui_crop(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("cropc", s("fix4") + 0.1, CYAN, 44), ("slidec", T["slides9"] - 0.3, GOOD, 40)], s("cta") - 0.1)
        self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: the railway is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        track_run(c, 540.0, 700.0, 1180.0, 330.0 * clamp(k), a=a, t=t)
        add_glow(c, 540, 700, 220 * clamp(g), "#FDE68A", 0.6 * clamp(g))
        for i in range(3):
            u = prog(t, T["next10"] - 0.1 + 0.28 * i, T["next10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(540, 700, lerp(40, 380, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1160, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (a long lens, a tiny angle, a millimeter)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kd = clamp(kk("deg12"))
        km = clamp(kk("mm12"))
        mir = self.rtl                       # the first card sits on the right in Arabic: mirror the pictures, not the words
        mx = (lambda x: 1080.0 - x) if mir else (lambda x: x)
        c.save()
        if mir:
            c.translate(1080.0, 0.0)
            c.scale(-1.0, 1.0)
        # a long lens on the left, its front at x = 440
        c.drawRRect(rr(110, 810, 320, 140, 22), lin_paint(0, 810, 0, 950, ["#64748B", "#1E293B"], None, a * clamp(k)))
        c.drawRRect(rr(110, 810, 320, 140, 22), P("#0B1220", 0.9 * a, stroke=5))
        c.drawRRect(rr(80, 790, 64, 180, 14), P("#334155", a * clamp(k)))
        c.drawRRect(rr(404, 790, 36, 180, 12), P("#94A3B8", a * clamp(k)))
        c.drawRRect(rr(404, 790, 36, 180, 12), P("#0B1220", 0.9 * a, stroke=4))
        c.drawRRect(rr(250, 830, 36, 100, 8), P("#94A3B8", 0.7 * a * clamp(k)))
        if kd > 0.02:
            ln = 520.0 * kd
            for sg in (-1, 1):
                c.drawLine(440, 880, 440 + ln, 880 + sg * ln * math.tan(math.radians(4.0)), P("#7DD3FC", 0.9 * a, stroke=5))
            c.drawArc(R(440 - 100, 880 - 100, 200, 200), -4.0, 8.0, True, P(GOLD, 0.8 * a))
        if km > 0.02:
            c.drawRRect(rr(940, 790, 26, 180, 8), P("#475569", a * clamp(km)))
            c.drawRRect(rr(940, 790, 26, 180, 8), P("#CBD5E1", a * clamp(km), stroke=4))
            c.drawCircle(953, 880, 12, P("#7DD3FC", a * clamp(km)))
            c.drawCircle(953, 880 + 40 * km, 12, P(GOLD, a * clamp(km)))
            c.drawLine(990, 880, 990, 880 + 40 * km, P("#E2E8F0", a * clamp(km), stroke=5))
        c.restore()
        if kd > 0.02:
            self.say(c, "u_deg", mx(590.0), 800, 44, GOLD, a=clamp(kd * 1.5) * a)
        if km > 0.02:
            self.say(c, "u_mm", mx(880.0), 1010, 40, GOLD, a=clamp(km * 1.5) * a)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a waiter on a bumpy floor)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kb = clamp(kk("bumpy14", 0.45))
        ks = clamp(kk("spills14", 0.45))
        sc = 1.3
        y0 = 1160.0
        bob = 12.0 * abs(math.sin(t * 3.5)) * clamp(kb)
        # the bumpy floor
        pts = [(50.0, 1200.0)]
        for i in range(0, 50):
            xx = 50.0 + i * 20.0
            hh = 22.0 * kb * max(0.0, math.sin((xx + t * 240.0) / 46.0)) ** 2
            pts.append((xx, y0 + 4 - hh))
        pts.append((1030.0, 1200.0))
        poly(c, pts, "#334155", a)
        poly(c, pts[1:-1], "#94A3B8", a, stroke=5, close=False)
        wx = 540.0 + (1.0 - clamp(k)) * 300.0
        staff_icon(c, wx, y0 - bob, sc * clamp(k), a, t, walk=1.0 if kb > 0.05 else 0.0)
        hx = wx + 52 * sc
        ty = y0 - 134 * sc
        c.drawRRect(rr(hx - 90 * sc, ty, 180 * sc, 12 * sc, 6), P("#E2E8F0", a))
        c.drawRRect(rr(hx - 90 * sc, ty, 180 * sc, 12 * sc, 6), P("#0B1220", 0.85 * a, stroke=3))
        gx = hx - 20 * sc
        c.drawRRect(rr(gx - 17 * sc, ty - 62 * sc, 34 * sc, 62 * sc, 6), P("#BAE6FD", 0.35 * a))
        c.drawRRect(rr(gx - 15 * sc, ty - 50 * sc, 30 * sc, 48 * sc, 5), P("#38BDF8", 0.9 * a))
        c.drawRRect(rr(gx - 17 * sc, ty - 62 * sc, 34 * sc, 62 * sc, 6), P("#E0F2FE", a, stroke=3))
        c.drawCircle(hx + 40 * sc, ty - 14 * sc, 14 * sc, P("#F8FAFC", 0.9 * a))
        if ks > 0.02:
            check_mark(c, hx + 150, ty - 120, clamp(ks), 1.0, size=30, lw=12)
            self.say(c, "u_nospill", hx + 150, ty - 175, 30, GL, a=clamp(ks * 1.5) * a)
            for dx, dy, ss_ in ((-300, -230, 1.0), (300, -250, 0.8), (-250, 40, 0.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * clamp(ks) * (0.8 + 0.2 * math.sin(t * 5 + dx)), 0.9)
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["bumpy14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 401), -10), (0.1, sfx.pop(402), -6), (T["shake1"], sfx.buzz(0.3), -16), (T["small1"], sfx.pop(403), -6),
              (T["ruin1"], sfx.womp(), -10), (T["ruin1"] + 0.1, sfx.pop(404), -6)]
        ev += [(T["hand2"], sfx.pop(405), -6), (T["smears2"], sfx.pop(406), -6), (T["still2"], sfx.pop(407), -6), (T["still2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 408), -6), (T["feels3"], sfx.pop(409), -6), (T["gyro3"], sfx.pop(410), -6),
               (T["gyro3"] + 0.15, sfx.whirr(0.7, 150.0, 260.0, 411), -18), (T["turning3"], sfx.pop(412), -6), (T["f1end"], sfx.ding(), -8),
               (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 413), -6), (T["enough4"], sfx.pop(414), -6), (T["move4"], sfx.pop(415), -6),
               (T["fast4"], sfx.pop(416), -6), (T["fast4"] + 0.1, sfx.womp(), -10), (T["fast4"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 417), -6), (s("fix2") + 0.05, sfx.pop(418), -6), (T["magnets5"], sfx.thunk(419), -8),
               (T["loud5"], sfx.pop(420), -6), (T["loud5"] + 0.1, sfx.hum(0.8, 110.0), -16), (T["f2end"], sfx.ding(), -8),
               (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 421), -6), (T["tilts6"], sfx.pop(422), -6), (T["cannot6"], sfx.pop(423), -6),
               (T["twist6"], sfx.buzz(0.4), -12), (T["twist6"] + 0.1, sfx.womp(), -10), (T["twist6"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 424), -6), (T["second7"], sfx.pop(425), -6), (T["chip7"], sfx.pop(426), -6),
               (T["five7"], sfx.click(427), -4), (T["five7"] + 0.5, sfx.click(428), -6), (T["five7"] + 1.0, sfx.click(429), -6),
               (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 430), -6), (T["video8"], sfx.pop(431), -6), (T["magnets8"], sfx.pop(432), -6),
               (T["far8"], sfx.thud(0.3), -10), (T["far8"] + 0.1, sfx.womp(), -10), (T["far8"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 433), -6), (T["crops9"], sfx.click(434), -4), (T["slides9"], sfx.whoosh(0.5, True, 435), -10),
               (T["narrow9"], sfx.pop(436), -6), (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(437), 0), (T["follow"] - 0.15, sfx.pop(438), -4), (T["next10"], sfx.click(439), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 440), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 441), -6), (T["stop11"], sfx.pop(442), -6), (T["feels11"], sfx.pop(443), -6),
               (T["moves11"], sfx.pop(444), -6), (T["moves11"] + 0.2, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 445), -6), (T["s1"], sfx.pop(446), -3), (T["s2"], sfx.pop(447), -3),
               (T["deg12"], sfx.pop(448), -8), (T["mm12"], sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(449), -2), (T["cong2"], sfx.sparkle(1.4, 18, 450), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 451), -6), (T["waiter14"], sfx.pop(452), -6), (T["bumpy14"], sfx.thud(0.2), -12),
               (T["bumpy14"] + 0.4, sfx.thud(0.2), -14), (T["spills14"], sfx.sparkle(0.9, 8, 453), -6), (T["spills14"] + 0.15, sfx.ding(), -8)]
        return ev


NAME = "steadycamera"
EPISODE = SteadyCamera
