"""Episode 181 - the chess clock (STYLE v4, look 3).  A chess clock has two faces and only one runs at a time.  Without a limit a game could last
forever, so games were timed with sandglasses (a sandglass cannot stop for one player and start for the other), then each player got a clock
(a mechanical one), but if both clocks run a player loses time while the other thinks, so in 1883 a tournament used the first double-sided clock
(press your button and yours stops while theirs starts); when time runs low players rush and one slip can lose the game, so modern clocks add a
few seconds after every move.  This year's world title match: two hours for the first forty moves, then thirty more minutes plus thirty seconds
a move (the researched entry 181 of kit/series/LINEUP.md and higgsfield/ideas.md section DJ).
Made-up pictures only: no player, sponsor, city, country, prize or real face, no 1992 match.

Sets: front (hook: the clock with two faces and one runs; reveal: a pawn each side and the clock; closer: the whole clock with sparkles),
board (break1: a board, an infinity sign and a wobbling balance; fix1: a sandglass on the board), glass (break2: the sandglass cannot be
paused; fix2: a mechanical clock for each player), both (break3: both clocks run and one loses time; fix3: 1883 and a finger on the buttons),
rush (break4: the digits fall, a pawn tips over; fix4: +3 after every move), teaser (cta: a phone with a camera), stat (a big digital time and
forty dots), tag (a smug clock with a crown).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from bigben import gear
from moonlander import pawn_icon
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WHITE_P, BLACK_P = "#F8FAFC", "#64748B"


def dip(t, t0, d=0.22):
    """1 at t0, falling to 0 within d seconds either side (a button press)."""
    return max(0.0, 1.0 - abs(t - t0) / d)


class ChessClock(Room5, Mix, EpisodeV2):
    BUILD_NO = 181
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "CHESS CLOCK", "ar_sa": "ساعة شطرنج"}
    EMPH = {"en": ["CHESS", "CLOCK", "FACES", "RUNS", "LIMIT", "FOREVER", "FAIRLY", "SANDGLASSES", "SANDGLASS", "SAND", "KEEPS", "STOP",
                   "START", "MECHANICAL", "BOTH", "LOSES", "THINKS", "EIGHTEEN", "DOUBLE", "PRESS", "BUTTON", "STOPS", "STARTS", "LOW",
                   "RUSH", "SLIP", "MODERN", "SECONDS", "MOVE", "FOLLOW", "HOURS", "MINUTES", "CONGRATS", "YOURSELF", "NEVER", "ARGUMENT",
                   "CAMERA", "STEADY", "TURN"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["الشطرنج", "ساعة", "وجهين", "يشتغل", "للأبد", "بالعدل", "رملية", "الرمل", "يتوقف",
                                                    "ميكانيكية", "الساعتين", "يخسر", "يفكر", "بوجهين", "تضغط", "يستعجل", "وغلطة", "الحديثة",
                                                    "ثانية", "تابعنا", "دقيقة", "مبروك", "ومبروك", "بنفسك", "تكسب", "نقاش", "كاميرا", "دورك"]]}
    KEYS = {"ar_sa": {
        ("hook", "CLOCK"): "ساعه", ("hook", "FACES"): "وجهين", ("hook", "RUNS"): "يشتغل",
        ("break1", "LIMIT"): "حد", ("break1", "FOREVER"): "للابد", ("break1", "FAIRLY"): "بالعدل",
        ("fix1", "TIMED"): "يقيسون", ("fix1", "SANDGLASSES"): "ساعه", ("fix1", "RUNS"): "رمليه",
        ("break2", "KEEPS"): "الرمل", ("break2", "STOP"): "توقفه", ("break2", "START"): "تشغله",
        ("fix2", "EACH"): "لكل", ("fix2", "CLOCK"): "ساعه", ("fix2", "MECHANICAL"): "ميكانيكيه",
        ("break3", "BOTH"): "الساعتين", ("break3", "LOSES"): "يخسر", ("break3", "THINKS"): "يفكر",
        ("fix3", "EIGHTEEN"): "الف", ("fix3", "DOUBLE"): "بوجهين", ("fix3", "PRESS"): "تضغط", ("fix3", "STOPS"): "فتوقف",
        ("break4", "LOW"): "يقل", ("break4", "RUSH"): "يستعجل", ("break4", "SLIP"): "وغلطه",
        ("fix4", "MODERN"): "الحديثه", ("fix4", "ADD"): "تزيد", ("fix4", "MOVE"): "نقله",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CAMERA"): "كاميرا",
        ("reveal", "EACH"): "كل", ("reveal", "ONE"): "وواحده", ("reveal", "TURN"): "دورك",
        ("stat", "HOURS"): "دقيقه", ("stat", "SECONDS"): "ثانيه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "NEVER"): "تلعب", ("tag", "WINS"): "تكسب", ("tag", "ARGUMENT"): "نقاش"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a steady camera"),
                   "stat": [("2 HOURS", "FIRST 40 MOVES"), ("+30 SEC", "EVERY MOVE AFTER")],
                   "L": {"name": "CHESS CLOCK", "hookc": "TWO FACES, ONE RUNS", "limc": "NO TIME LIMIT?", "whyc": "HOW TO SHARE TIME FAIRLY?",
                         "sandc": "SANDGLASSES TIMED GAMES", "runc": "THE SAND RUNS DOWN", "keepc": "A SANDGLASS KEEPS RUNNING",
                         "stopc": "IT CANNOT STOP FOR ONE PLAYER", "eachc": "EACH PLAYER GETS A CLOCK", "mechc": "MECHANICAL ONES AT TOURNAMENTS",
                         "bothc": "BOTH CLOCKS RUN", "losec": "ONE LOSES TIME WHILE THE OTHER THINKS", "yearc": "1883: THE FIRST DOUBLE-SIDED CLOCK",
                         "pressc": "PRESS: YOURS STOPS, THEIRS STARTS", "lowc": "TIME RUNS LOW", "slipc": "PLAYERS RUSH, ONE SLIP LOSES",
                         "modc": "MODERN CLOCKS ADD SECONDS", "movec": "AFTER EVERY MOVE", "rv1": "EACH PLAYER HAS A CLOCK",
                         "rv2": "ONLY ONE RUNS AT A TIME", "tag1": "THE CLOCK NEVER PLAYS A MOVE", "tag2": "YET IT WINS EVERY ARGUMENT",
                         "u_runs": "RUNS", "u_still": "STOPPED", "u_glass": "SANDGLASS", "u_nopause": "NO PAUSE", "u_lost": "LOSING TIME",
                         "u_think": "THINKING", "u_stop": "STOPS", "u_start": "STARTS", "u_turn": "YOUR TURN", "u_next": "NEXT",
                         "u_year": "1883", "u_moves": "40 MOVES"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: كاميرا ثابتة"),
                      "stat": [("120 دقيقة", "لأول 40 نقلة"), ("+30 ثانية", "لكل نقلة بعدها")],
                      "L": {"name": "ساعة شطرنج", "hookc": "وجهين، وواحد بس يشتغل", "limc": "بدون حد للوقت؟", "whyc": "كيف نقسم الوقت بالعدل؟",
                            "sandc": "ساعة رملية تقيس اللعبة", "runc": "الرمل ينزل", "keepc": "الرمل ما يتوقف",
                            "stopc": "ما تقدر توقفه لواحد", "eachc": "لكل لاعب ساعة", "mechc": "ساعات ميكانيكية في البطولات",
                            "bothc": "الساعتين شغالتين", "losec": "واحد يخسر وقته والثاني يفكر", "yearc": "أول ساعة بوجهين في 1883",
                            "pressc": "تضغط، فتوقف ساعتك وتشتغل ساعته", "lowc": "الوقت يقل", "slipc": "يستعجل، وغلطة وحدة تخسره",
                            "modc": "الساعات الحديثة تزيد ثواني", "movec": "بعد كل نقلة", "rv1": "لكل لاعب ساعة",
                            "rv2": "وواحدة بس تمشي", "tag1": "الساعة ما تلعب نقلة", "tag2": "ومع كذا تكسب كل نقاش",
                            "u_runs": "تشتغل", "u_still": "واقفة", "u_glass": "ساعة رملية", "u_nopause": "ما تتوقف", "u_lost": "وقت ضايع",
                            "u_think": "يفكر", "u_stop": "توقف", "u_start": "تبدأ", "u_turn": "دورك", "u_next": "الجاي",
                            "u_year": "1883", "u_moves": "40 نقلة"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "clock1": ("hook", "CLOCK", 0.2), "faces1": ("hook", "FACES", 0.5), "runs1": ("hook", "RUNS", 0.9),
            "limit2": ("break1", "LIMIT", 0.2), "forever2": ("break1", "FOREVER", 0.5), "fair2": ("break1", "FAIRLY", 0.9),
            "timed3": ("fix1", "TIMED", 0.2), "glass3": ("fix1", "SANDGLASSES", 0.45), "runs3": ("fix1", "RUNS", 0.85),
            "keeps4": ("break2", "KEEPS", 0.2), "stop4": ("break2", "STOP", 0.5), "start4": ("break2", "START", 0.85),
            "each5": ("fix2", "EACH", 0.2), "clock5": ("fix2", "CLOCK", 0.45), "mech5": ("fix2", "MECHANICAL", 0.8),
            "both6": ("break3", "BOTH", 0.2), "lose6": ("break3", "LOSES", 0.5), "think6": ("break3", "THINKS", 0.88),
            "year7": ("fix3", "EIGHTEEN", 0.1), "double7": ("fix3", "DOUBLE", 0.35), "press7": ("fix3", "PRESS", 0.6), "stops7": ("fix3", "STOPS", 0.8),
            "low8": ("break4", "LOW", 0.25), "rush8": ("break4", "RUSH", 0.5), "slip8": ("break4", "SLIP", 0.88),
            "modern9": ("fix4", "MODERN", 0.15), "add9": ("fix4", "ADD", 0.5), "move9": ("fix4", "MOVE", 0.85),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "CAMERA", 0.85),
            "each11": ("reveal", "EACH", 0.15), "one11": ("reveal", "ONE", 0.5), "turn11": ("reveal", "TURN", 0.9),
            "hours12": ("stat", "HOURS", 0.3), "sec12": ("stat", "SECONDS", 0.85),
            "cong13": ("closer", "CONGRATS", 0.16),
            "never14": ("tag", "NEVER", 0.2), "wins14": ("tag", "WINS", 0.5), "arg14": ("tag", "ARGUMENT", 0.85)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["clock1", "faces1", "runs1"], 0.5)
        chain(T, ["limit2", "forever2", "fair2"], 0.6)
        chain(T, ["timed3", "glass3", "runs3"], 0.6)
        chain(T, ["keeps4", "stop4", "start4"], 0.6)
        chain(T, ["each5", "clock5", "mech5"], 0.6)
        chain(T, ["both6", "lose6", "think6"], 0.6)
        chain(T, ["year7", "double7", "press7", "stops7"], 0.8)
        chain(T, ["low8", "rush8", "slip8"], 0.6)
        chain(T, ["modern9", "add9", "move9"], 0.9)
        chain(T, ["each11", "one11", "turn11"], 0.8)
        chain(T, ["never14", "wins14", "arg14"], 0.6)
        T["f1end"] = min(T["runs3"] + 1.4, s("break2") - 0.5)
        T["f2end"] = min(T["mech5"] + 1.5, s("break3") - 0.5)
        T["f3end"] = min(T["stops7"] + 1.8, s("break4") - 0.5)
        T["f4end"] = min(T["move9"] + 1.6, s("cta") - 0.5)
        T["p1"] = T["press7"]                                     # the two button presses of fix3
        T["p2"] = min(T["stops7"] + 1.0, T["f3end"] - 0.3)
        T["s1"] = max(T["hours12"], s("stat") + 0.9)
        T["s2"] = max(T["sec12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "board", 1), ("break2", "glass", -1), ("break3", "both", 1), ("break4", "rush", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["fair2"], T["f1end"]), (T["start4"], T["f2end"]), (T["think6"], T["f3end"]), (T["slip8"], T["f4end"])]
        self.shakes = [(T["fair2"] - 0.1, 0.25, 3), (T["f1end"], 0.3, 4), (T["start4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["think6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["slip8"], 0.4, 7), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]
        # who runs on the clock when (fix3 and the reveal): the hands are kept continuous
        self.segs3 = [(s("fix3") - 1.0, T["p1"], -1), (T["p1"], T["p2"], 1), (T["p2"], s("break4"), -1)]
        self.segs11 = [(T["one11"], T["turn11"], 1)] + [(T["turn11"] + 1.1 * i, T["turn11"] + 1.1 * (i + 1), -1 if i % 2 == 0 else 1)
                                                       for i in range(8)]

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "reveal", "closer"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "hook":
            self._front_hook(c, t, k, a, kk)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a, kk)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a, kk):
        T = self.T
        kf = clamp(kk("faces1", 0.45))
        tr = T["runs1"] - 0.1
        run = 1 if t > tr else 0
        gl = clamp(kk("runs1", 0.4)) if run else 0.0
        cx, cy, sc = 540.0, 1120.0, 1.9
        chess_clock(c, cx, cy, sc * clamp(k), a, run=run, glow=gl, ph=(0.0, 48.0 * max(0.0, t - tr)))
        if kf > 0.02:
            for i, bx in enumerate((cx - 105 * sc, cx + 105 * sc)):
                c.drawCircle(bx, 640, 38 * clamp(kf), P(GOLD, a))
                c.drawCircle(bx, 640, 38 * clamp(kf), P("#0B1220", 0.85 * a, stroke=4))
                text(c, str(i + 1), bx, 640 + 17 * clamp(kf), 52 * clamp(kf), "#0B1220", "Poppins-Black", a=a)
        if run:
            self.say(c, "u_runs", cx + 105 * sc, 1175, 34, GL, a=clamp(gl * 1.5) * a)
            self.say(c, "u_still", cx - 105 * sc, 1175, 34, "#E2E8F0", a=clamp(gl * 1.5) * a)

    def _front_reveal(self, c, t, k, a, kk):
        T = self.T
        kp = clamp(kk("each11", 0.45))
        run, ml, mr = run_state(t, self.segs11)
        cx, cy, sc = 540.0, 1150.0, 1.45
        pawn_icon(c, 128, 1165, 1.0 * kp, a * clamp(kp * 1.5), col=WHITE_P)
        pawn_icon(c, 952, 1165, 1.0 * kp, a * clamp(kp * 1.5), col=BLACK_P)
        chess_clock(c, cx, cy, sc * clamp(k), a, run=run, glow=1.0 if run else 0.0, ph=(ml, mr))
        if kp > 0.5:
            arrow(c, 178, 1090, 262, 1050, GOLD, 0.9 * a * clamp(kp), w=6, head=18)
            arrow(c, 902, 1090, 818, 1050, GOLD, 0.9 * a * clamp(kp), w=6, head=18)
        kt = clamp(kk("turn11", 0.4))
        if kt > 0.02 and run:
            bx = cx + run * 105 * sc
            self.say(c, "u_turn", bx, 770, 34, GOLD, a=clamp(kt * 1.5) * a)
            check_mark(c, bx + 100, 800, clamp(kt), 1.0, size=26, lw=11)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        tr = s("closer") + 0.1
        chess_clock(c, 540.0, 1130.0, 1.75 * clamp(k), a, run=1, glow=1.0, ph=(0.0, 48.0 * max(0.0, t - tr)))
        for dx, dy, ss_, ph_ in ((-420, -330, 1.0, 0.0), (400, -350, 0.8, 1.7), (-380, 40, 0.7, 3.1), (420, 20, 0.9, 2.2)):
            star4(c, 540 + dx, 880 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["one11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: board (break1: no limit, a fair share?; fix1: a sandglass)
    def draw_board(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break1", "fix1"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break1":
            board_flat(c, 540.0, 1140.0, 720.0 * clamp(k), a)
            ki = prog(t, T["limit2"] - 0.1, T["forever2"] + 1.0)
            if ki > 0.01:
                infinity(c, 300.0, 720.0, 340.0, a, k=ki, t=t)
            kb = clamp(kk("fair2", 0.45))
            if kb > 0.02:
                balance(c, 770.0, 905.0, 0.72 * kb, a * clamp(kb * 1.5), tilt=11.0 * math.sin(t * 3.2))
            for px, py, ps_, col in ((340, 1085, 0.75, WHITE_P), (470, 1010, 0.7, BLACK_P), (640, 1085, 0.75, WHITE_P), (750, 1012, 0.7, BLACK_P)):
                pawn_icon(c, px, py, ps_ * clamp(k), a, col=col)
            self.q(c, t, T["fair2"], 545, 740, 130)
        else:
            board_flat(c, 540.0, 1190.0, 640.0, a)
            for px, col in ((300, WHITE_P), (780, BLACK_P)):
                pawn_icon(c, px, 1150, 0.75, a, col=col)
            kg = clamp(kk("timed3", 0.45))
            fs = clamp((t - (T["runs3"] - 0.2)) / 4.5) * 0.55
            sandglass(c, 540.0, 880.0, 1.0 * kg, a * clamp(kg * 1.5), f=fs, t=t)
            kl = clamp(kk("glass3", 0.4))
            if kl > 0.02:
                self.say(c, "u_glass", 840, 760, 34, GOLD, a=clamp(kl * 1.5) * a)
                arrow(c, 780, 780, 650, 830, GOLD, 0.9 * a * clamp(kl), w=6, head=18)
        self._end(c)

    def ui_board(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("limc", s("break1") + 0.1, CYAN, 46), ("whyc", T["fair2"] - 0.3, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["fair2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["fair2"] + 0.1, 1.0)
        else:
            self.seq([("sandc", s("fix1") + 0.1, CYAN, 44), ("runc", T["runs3"] - 0.3, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: glass (break2: a sandglass cannot pause; fix2: a clock each)
    def draw_glass(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break2":
            fs = 0.12 + 0.7 * prog(t, s("break2"), e("break2") + 0.5)
            sandglass(c, 540.0, 880.0, 1.0 * clamp(k), a, f=fs, t=t)
            pawn_icon(c, 170, 1160, 0.95 * clamp(k), a, col=WHITE_P)
            pawn_icon(c, 910, 1160, 0.95 * clamp(k), a, col=BLACK_P)
            ks = clamp(kk("stop4", 0.45))
            if ks > 0.02:
                pause_icon(c, 200, 830, 58 * ks, a * clamp(ks * 1.5))
                no_sign(c, 200, 830, 82 * ks, a * clamp(ks * 1.5))
            kt = clamp(kk("start4", 0.45))
            if kt > 0.02:
                play_icon(c, 880, 830, 58 * kt, a * clamp(kt * 1.5))
                no_sign(c, 880, 830, 82 * kt, a * clamp(kt * 1.5))
            if clamp(kk("keeps4", 0.4)) > 0.3:
                self.say(c, "u_nopause", 540, 1170, 34, WARN, a=clamp(kk("keeps4", 0.4) * 1.5) * a)
        else:
            self._glass_fix(c, t, a, kk)
        self._end(c)

    def _glass_fix(self, c, t, a, kk):
        T = self.T
        kp = clamp(kk("each5", 0.45))
        kc1 = clamp(kk("clock5", 0.45))
        kc2 = clamp(e_back(prog(t, T["clock5"] + 0.15, T["clock5"] + 0.6)))
        km = clamp(kk("mech5", 0.45))
        t0 = T["clock5"]
        for cx, kc, col, sgn in ((290.0, kc1, WHITE_P, 1.0), (790.0, kc2, BLACK_P, -1.0)):
            pawn_icon(c, cx, 1170, 0.8 * kp, a * clamp(kp * 1.5), col=col)
            if km > 0.02:
                gear(c, cx, 840.0, 178.0 * clamp(km), sgn * (t - T["mech5"]) * 40.0, teeth=16, col="#94A3B8", a=a * clamp(km * 1.5))
            if kc > 0.02:
                run = clamp(km)
                analog(c, cx, 840.0, 130.0 * clamp(kc), a * clamp(kc * 1.5), m=60.0 + 70.0 * max(0.0, t - t0) * (1.0 if km > 0.3 else 0.0), h=300.0,
                       glow=0.0)

    def ui_glass(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("keepc", s("break2") + 0.1, CYAN, 46), ("stopc", T["stop4"] - 0.3, WARN, 42)], s("fix2") - 0.1)
            self.badge("alert", T["start4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["start4"] + 0.1, 1.0)
        else:
            self.seq([("eachc", s("fix2") + 0.1, CYAN, 44), ("mechc", T["mech5"] - 0.3, GOOD, 42)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: both (break3: both clocks run; fix3: 1883 and the buttons)
    def draw_both(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break3":
            kb = clamp(kk("both6", 0.45))
            tb = max(0.0, t - T["both6"])
            lost = prog(t, T["lose6"] - 0.1, T["lose6"] + 1.6)
            for cx, col, sgn in ((290.0, WHITE_P, 1), (790.0, BLACK_P, -1)):
                analog(c, cx, 840.0, 130.0 * clamp(k), a, m=60.0 + 70.0 * tb, h=300.0, glow=(0.9 if tb > 0 else 0.0),
                       hot=(clamp(lost) if sgn > 0 else 0.0), lost=(lost if sgn > 0 else 0.0))
                pawn_icon(c, cx, 1170, 0.8 * clamp(k), a, col=col)
            kl = clamp(kk("lose6", 0.4))
            if kl > 0.02:
                self.say(c, "u_lost", 290, 1030, 32, WARN, a=clamp(kl * 1.5) * a)
            kt = clamp(kk("think6", 0.45))
            if kt > 0.02:
                think_cloud(c, 925.0, 1020.0, 0.8 * kt, a * clamp(kt * 1.5), t=t, tail_from=(840.0, 1110.0))
                for i in range(3):
                    c.drawCircle(895 + 30 * i, 1022 - 7 * abs(math.sin(t * 5 + i)), 8 * clamp(kt), P("#475569", a))
        else:
            self._both_fix(c, t, a, kk)
        self._end(c)

    def _both_fix(self, c, t, a, kk):
        T, s = self.T, self.tl.s
        run, ml, mr = run_state(t, self.segs3)
        cx, cy, sc = 540.0, 1130.0, 1.6
        chess_clock(c, cx, cy, sc, a, run=run, glow=1.0 if run else 0.0, ph=(ml, mr))
        ky = clamp(kk("year7", 0.45))
        if ky > 0.02:
            c.save()
            c.translate(540, 655)
            c.scale(ky, ky)
            c.drawRRect(rr(-132, -52, 264, 104, 22), P("#0B1220", 0.5 * a))
            c.drawRRect(rr(-128, -56, 256, 104, 22), lin_paint(0, -56, 0, 48, ["#FDE68A", "#F59E0B"], None, a))
            c.drawRRect(rr(-128, -56, 256, 104, 22), P("#0B1220", 0.85 * a, stroke=5))
            text(c, "1883", 0, 24, 76, "#0B1220", "Poppins-Black", a=a)
            c.restore()
        # a finger presses the buttons
        for pt, sd in ((T["p1"], -1), (T["p2"], 1)):
            if pt - 0.7 < t < pt + 0.9:
                kin = e_out(prog(t, pt - 0.7, pt - 0.2)) * (1.0 - e_in(prog(t, pt + 0.4, pt + 0.9)))
                by = cy - 224 * sc + 14 * sc * dip(t, pt, 0.12)
                tipy = by - 60 + 60 * dip(t, pt, 0.2) - 160 * (1.0 - kin)
                finger(c, cx + sd * 105 * sc, tipy, 1.0, a * clamp(kin * 2))
        if t > T["p1"] + 0.1:
            sd = run
            if sd:
                self.say(c, "u_stop", cx - sd * 105 * sc, 1180, 32, WARN, a=a)
                self.say(c, "u_start", cx + sd * 105 * sc, 1180, 32, GL, a=a)

    def ui_both(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("bothc", s("break3") + 0.1, CYAN, 46), ("losec", T["lose6"] - 0.3, WARN, 38)], s("fix3") - 0.1)
            self.badge("alert", T["think6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["think6"] + 0.1, 1.0)
        else:
            self.seq([("yearc", s("fix3") + 0.1, CYAN, 40), ("pressc", T["press7"] - 0.3, GOOD, 40)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: rush (break4: the digits fall, a slip; fix4: +3 after every move)
    def draw_rush(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        cx, cy, sc = 610.0, 1130.0, 1.45
        if ph == "break4":
            secs = max(0.0, 9.0 - 8.0 * prog(t, T["low8"] - 0.2, T["slip8"] + 0.3))
            kr = clamp(kk("low8", 0.4))
            red = kr * (0.55 + 0.45 * abs(math.sin(t * 6.0)))
            kj = e_out(prog(t, T["rush8"] - 0.1, T["rush8"] + 0.3)) * (1.0 - prog(t, T["slip8"] + 0.2, T["slip8"] + 0.6))
            jx, jy = 5.0 * kj * math.sin(t * 60.0), 4.0 * kj * math.cos(t * 47.0)
            chess_clock(c, cx + jx, cy + jy, sc * clamp(k), a, run=-1, digital=("0:%02d" % int(secs), "0:48"), glow=1.0, red=red)
            fall = e_in(prog(t, T["slip8"], T["slip8"] + 0.35))
            c.save()
            c.translate(118, 1170)
            c.rotate(80.0 * fall)
            pawn_icon(c, 0, 0, 0.95 * clamp(k), a, col=WHITE_P)
            c.restore()
            if fall > 0.5:
                text(c, "!", 150, 1000, 120 * fall, RL, "Poppins-Black", a=a, stroke_color="#0B0B0B", stroke_w=10)
        else:
            e1, e2 = T["add9"], T["move9"]
            run = -1 if t < e1 else (1 if t < e2 else -1)
            lt = "0:09" if t < e1 else "0:12"
            rt = "0:48" if t < e2 else "0:51"
            pop = None
            for ee, sd, tx in ((e1, -1, "+3"), (e2, 1, "+3")):
                kp = e_back(prog(t, ee, ee + 0.3)) * (1.0 - prog(t, ee + 1.2, ee + 1.6))
                if kp > 0.02:
                    pop = (sd, kp, tx)
            chess_clock(c, cx, cy, sc, a, run=run, digital=(lt, rt), glow=1.0, red=0.0, pop=pop)
            pawn_icon(c, 118, 1170, 0.95, a, col=WHITE_P)
        self._end(c)

    def ui_rush(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("lowc", s("break4") + 0.1, CYAN, 46), ("slipc", T["slip8"] - 0.3, WARN, 42)], s("fix4") - 0.1)
            self.badge("alert", T["slip8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["slip8"] + 0.1, 1.0)
        else:
            self.seq([("modc", s("fix4") + 0.1, CYAN, 44), ("movec", T["move9"] - 0.4, GOOD, 44)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: the steady camera is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        wob = (1.0 - g) * 3.5 * math.sin(t * 17.0)
        phone_back(c, 540.0, 880.0, 0.9 * clamp(k), a, ang=wob, glow=clamp(g))
        for i in range(3):
            u = prog(t, T["next10"] - 0.1 + 0.28 * i, T["next10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(540 - 0.9 * 92, 880 - 0.9 * 230, lerp(40, 300, e_out(u)), P("#7DD3FC", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1160, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (a big time and forty dots)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kh = clamp(kk("hours12"))
        if kh > 0.02:
            c.save()
            c.translate(540, 760)
            c.scale(kh, kh)
            lcd(c, 0, 0, 560, 190, "2:00:00", a, on=1.0)
            c.restore()
        n_on = int(40 * prog(t, T["hours12"] + 0.2, T["hours12"] + 2.4))
        for i in range(40):
            col_, row_ = i % 10, i // 10
            on = i < n_on
            c.drawCircle(285 + 54 * col_, 925 + 54 * row_, 18, P(GOLD if on else "#334155", a * (1.0 if on else 0.8)))
        if n_on > 3:
            self.say(c, "u_moves", 540, 1160, 36, GOLD, a=a)
        k2 = clamp(e_back(prog(t, T["sec12"] - 0.1, T["sec12"] + 0.4)))
        if k2 > 0.02:
            px = 540 - 150 if self.rtl else 540 + 150               # under the second card
            c.drawRRect(rr(px - 90 * k2, 680 - 36 * k2, 180 * k2, 72 * k2, 22 * k2), P("#34D399", a))
            c.drawRRect(rr(px - 90 * k2, 680 - 36 * k2, 180 * k2, 72 * k2, 22 * k2), P("#0B1220", 0.85 * a, stroke=4))
            text(c, "+30", px, 680 + 18 * k2, 52 * k2, "#052E1B", "Poppins-Black", a=a)
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a smug clock with a crown)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kw = clamp(kk("wins14", 0.45))
        ka = clamp(kk("arg14", 0.45))
        lk = (math.sin(t * 2.2) if ka > 0.3 else 0.0, 0.2)
        chess_clock(c, 540.0, 1140.0, 1.6 * clamp(k), a, run=1, digital=None, glow=0.0, ph=(0.0, 0.0), eyes=clamp(k), look=lk, lid=0.6 * clamp(k))
        if kw > 0.02:
            crown(c, 540.0, 1140 - 224 * 1.6 - 6, 1.5 * kw, a)
            for dx, dy, ss_ in ((-300, -230, 1.0), (300, -250, 0.8), (-250, 40, 0.7)):
                star4(c, 540 + dx, 860 + dy, ss_ * clamp(kw) * (0.8 + 0.2 * math.sin(t * 5 + dx)), 0.9)
        if ka > 0.02:
            for bx, by, sd in ((190.0, 820.0, -1), (890.0, 820.0, 1)):
                c.save()
                c.translate(bx, by)
                c.scale(clamp(ka), clamp(ka))
                c.drawRRect(rr(-70, -50, 140, 100, 30), P("#E2E8F0", a))
                poly(c, [(-sd * 24, 48), (-sd * 56, 86), (sd * 10, 48)], "#E2E8F0", a)
                text(c, "!?", 0, 26, 70, "#B91C1C", "Poppins-Black", a=a)
                c.restore()
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["wins14"] - 0.3, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 301), -10), (0.1, sfx.pop(302), -6), (T["clock1"], sfx.pop(303), -6), (T["faces1"], sfx.pop(304), -6),
              (T["runs1"], sfx.click(305), -6), (T["runs1"] + 0.3, sfx.tick(), -14), (T["runs1"] + 0.8, sfx.tick(), -14)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 306), -6), (T["limit2"], sfx.pop(307), -6), (T["forever2"], sfx.riser(0.8, 308), -14),
               (T["fair2"], sfx.pop(309), -6), (T["fair2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 310), -6), (T["timed3"], sfx.pop(311), -6), (T["glass3"], sfx.pop(312), -6),
               (T["runs3"], sfx.hiss(0.6, 313), -16), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 314), -6), (T["keeps4"], sfx.pop(315), -6), (T["stop4"], sfx.pop(316), -6),
               (T["stop4"] + 0.1, sfx.buzz(0.3), -14), (T["start4"], sfx.pop(317), -6), (T["start4"] + 0.1, sfx.womp(), -10),
               (T["start4"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 318), -6), (T["each5"], sfx.pop(319), -6), (T["clock5"], sfx.pop(320), -6),
               (T["clock5"] + 0.2, sfx.pop(321), -8), (T["mech5"], sfx.clank(380.0, 0.4, 322), -12), (T["mech5"] + 0.3, sfx.tick(), -14),
               (T["f2end"], sfx.ding(), -8), (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 323), -6), (T["both6"], sfx.pop(324), -6), (T["lose6"], sfx.buzz(0.4), -14),
               (T["think6"], sfx.pop(325), -6), (T["think6"] + 0.1, sfx.womp(), -10), (T["think6"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 326), -6), (T["year7"], sfx.pop(327), -6), (T["double7"], sfx.pop(328), -6),
               (T["p1"], sfx.click(329), -4), (T["p2"], sfx.click(330), -4), (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 331), -6), (T["low8"], sfx.alarm(3, 900.0), -14), (T["rush8"], sfx.pop(332), -6),
               (T["slip8"], sfx.thud(0.3), -10), (T["slip8"] + 0.1, sfx.womp(), -10), (T["slip8"] + 0.2, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 333), -6), (T["modern9"], sfx.pop(334), -6), (T["add9"], sfx.click(335), -4),
               (T["add9"] + 0.1, sfx.beep(1700.0, 0.09), -8), (T["move9"], sfx.click(336), -4), (T["move9"] + 0.1, sfx.beep(1900.0, 0.09), -8),
               (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(337), 0), (T["follow"] - 0.15, sfx.pop(338), -4), (T["next10"], sfx.click(339), -6),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 340), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 341), -6), (T["each11"], sfx.pop(342), -6), (T["one11"], sfx.click(343), -6),
               (T["turn11"], sfx.pop(344), -6), (T["turn11"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 345), -6), (T["s1"], sfx.pop(346), -3), (T["s2"], sfx.pop(347), -3),
               (T["hours12"] + 0.3, sfx.tick(), -14), (T["sec12"], sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(348), -2), (T["cong2"], sfx.sparkle(1.4, 18, 349), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 350), -6), (T["never14"], sfx.pop(351), -6), (T["wins14"], sfx.sparkle(0.9, 8, 352), -6),
               (T["arg14"], sfx.pop(353), -6), (T["arg14"] + 0.15, sfx.ding(), -8)]
        return ev


NAME = "chessclock"
EPISODE = ChessClock
