"""Shared frame for the hub's STYLE v4 builds (190 on): the beat machinery of dollyzoom.py made generic, so a scene only
lists its word anchors (ANCH), its chips (CAP) and draws one picture per beat in pic().

  class Scene(Build4):
      ANCH = {"hook": ["DESERT", "GREEN"], ...}        # English keys per beat; T names are "<beat>_<i>"
      KEYS = {"ar_sa": {("hook", "DESERT"): "صحرا"}}  # one Saudi word per anchor (matched inside the word)
      CAP = {"hook": [("hookc", None)], "fix1": [("c1", None), ("c2", 1)]}   # chip key, anchor index (None = beat start)
      def pic(self, c, t, ph, a): ...                  # draw the picture of beat ph inside the panel (50..1030 x 560..1200)

Sets: front (hook, reveal, closer), p1..p4 (break/fix pairs), teaser (cta), stat, tag.  Also shared drawings for 190-193:
the concrete mixer truck, the popcorn bag, a phone with a battery.
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b9util import INK9  # noqa: F401
from rustspray import chain

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
SAND = ("#E9C98B", "#C99A5B")

BEATS = ["hook", "break1", "fix1", "break2", "fix2", "break3", "fix3", "break4", "fix4", "cta", "reveal", "stat", "closer", "tag"]
SETS = {"front": ("hook", "reveal", "closer"), "p1": ("break1", "fix1"), "p2": ("break2", "fix2"), "p3": ("break3", "fix3"),
        "p4": ("break4", "fix4"), "teaser": ("cta",), "stat": ("stat",), "tag": ("tag",)}


class Build4(Room5, Mix, EpisodeV2):
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    WALL = ("#1E2A4A", "#121A36")
    ANCH = {}
    CAP = {}
    SEED = 0
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    STAT_XS = ((300, 780), (780, 300))

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, T = self.tl.s, self.T
        spec = {}
        for beat, keys in self.ANCH.items():
            for i, k in enumerate(keys):
                spec[f"{beat}_{i}"] = (beat, k, (i + 1.0) / (len(keys) + 1.0))
        spec["follow"] = ("cta", "FOLLOW", 0.1)
        spec["cong13"] = ("closer", "CONGRATS", 0.16)
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        for beat, keys in self.ANCH.items():
            chain(T, [f"{beat}_{i}" for i in range(len(keys))], 0.3)
        nxt = {1: "break2", 2: "break3", 3: "break4", 4: "cta"}
        for n in range(1, 5):
            b, f = f"break{n}", f"fix{n}"
            T[f"b{n}"] = self.last(b)
            T[f"f{n}end"] = max(min(self.last(f) + 1.3, s(nxt[n]) - 0.5), s(f) + 0.6)
        T["s1"] = max(self.first("stat"), s("stat") + 0.9)
        T["s2"] = max(self.last("stat"), T["s1"] + 1.8)
        for lab, ph, d in (("break1", "p1", 1), ("break2", "p2", -1), ("break3", "p3", 1), ("break4", "p4", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T[f"b{n}"], T[f"f{n}end"]) for n in range(1, 5)]
        self.shakes = [(T["hook_0"] if "hook_0" in T else 0.5, 0.3, 3)]
        for n in range(1, 5):
            self.shakes += [(T[f"b{n}"], 0.3, 4), (T[f"f{n}end"], 0.3, 4)]
        self.shakes += [(T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    def first(self, beat):
        return self.T.get(f"{beat}_0", self.tl.s(beat) + 0.3)

    def last(self, beat):
        n = len(self.ANCH.get(beat, []))
        return self.T[f"{beat}_{n - 1}"] if n else lerp(self.tl.s(beat), self.tl.e(beat), 0.8)

    def at(self, beat, i):
        """Time of anchor i of a beat, never earlier than the beat's start + 0.2 s."""
        return max(self.T.get(f"{beat}_{i}", self.tl.s(beat) + 0.3), self.tl.s(beat) + 0.2)

    def kk(self, t, beat, i, d=0.45):
        """0..1 pop-in at anchor i of a beat."""
        t0 = self.at(beat, i)
        return clamp(e_back(prog(t, t0 - 0.1, t0 + d)))

    def u(self, t, beat, i0=0, i1=None, pad=0.6):
        """0..1 eased progress from anchor i0 to anchor i1 (default: the beat's last anchor) + pad."""
        n = len(self.ANCH.get(beat, [])) or 1
        i1 = n - 1 if i1 is None else i1
        return e_io(prog(t, self.at(beat, i0) - 0.2, self.at(beat, i1) + pad))

    def bt(self, t, beat):
        """0..1 progress through a whole beat."""
        return prog(t, self.tl.s(beat), self.tl.e(beat))

    # ------------------------------------------------------------------ drawing
    def _set(self, c, t, name):
        allowed = SETS[name]
        ph = self.phase(t)
        if ph not in allowed:
            ph = allowed[0]
        s = self.tl.s
        if name in ("teaser", "stat", "tag"):
            self._plain(c, t, ph, light=(540, 860), stars=0.8)
        else:
            self._begin(c, t, ph, allowed)
            self._room(c, t, floor=False, wall=self.WALL)
            self._clip(c)
        first = ph == allowed[0] or name == "front"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        self.pic(c, t, ph, clamp(k * 1.5))
        self._end(c)

    def draw_front(self, c, t):
        self._set(c, t, "front")

    def draw_p1(self, c, t):
        self._set(c, t, "p1")

    def draw_p2(self, c, t):
        self._set(c, t, "p2")

    def draw_p3(self, c, t):
        self._set(c, t, "p3")

    def draw_p4(self, c, t):
        self._set(c, t, "p4")

    def draw_teaser(self, c, t):
        self._set(c, t, "teaser")

    def draw_stat(self, c, t):
        self._set(c, t, "stat")

    def draw_tag(self, c, t):
        self._set(c, t, "tag")

    def pic(self, c, t, ph, a):
        pass

    # ------------------------------------------------------------------ small pieces
    def pill(self, c, key, x, y, col, k, a, w=260, size=36):
        if k <= 0.02:
            return
        s_ = self.L.get(key, key)
        tw = arabic.width_ar(s_, size * 1.08, "Tajawal-Bold") if arabic.is_ar(s_) else text_width(s_, size, "Poppins-Bold")
        w = max(w, tw + 50)
        x = clamp(x, 60 + w / 2, 1020 - w / 2)
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-w / 2, -38, w, 76, 38), P(col, a))
        c.drawRRect(rr(-w / 2, -38, w, 76, 38), P("#0B1220", 0.85 * a, stroke=4))
        self.say(c, key, 0, 13, size, "#0B1220", a=a)
        c.restore()

    def xmark_at(self, c, x, y, r, k, a):
        if k <= 0.02:
            return
        c.drawCircle(x, y, r * k, P(RL, 0.9 * a))
        d = r * 0.45 * k
        c.drawLine(x - d, y - d, x + d, y + d, P("#FFFFFF", a, stroke=10))
        c.drawLine(x - d, y + d, x + d, y - d, P("#FFFFFF", a, stroke=10))

    def tick_at(self, c, x, y, r, k, a):
        if k <= 0.02:
            return
        c.drawCircle(x, y, r * k, P(GL, 0.9 * a))
        pth = skia.Path()
        pth.moveTo(x - 0.45 * r * k, y)
        pth.lineTo(x - 0.1 * r * k, y + 0.35 * r * k)
        pth.lineTo(x + 0.5 * r * k, y - 0.35 * r * k)
        c.drawPath(pth, P("#FFFFFF", a, stroke=10))

    # ------------------------------------------------------------------ UI
    def _caps(self, beat):
        out = []
        for key, i in self.CAP.get(beat, []):
            t0 = self.tl.s(beat) + 0.1 if i is None else self.at(beat, i) - 0.3
            out.append((key, t0))
        return out

    def _ui(self, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        nxt = BEATS[BEATS.index(ph) + 1] if ph != "tag" else None
        t_end = s(nxt) - 0.1 if nxt else self.duration + 1
        if ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)
            return
        cols = {"break": WARN, "fix": CYAN}
        acc = next((v for k_, v in cols.items() if ph.startswith(k_)), GOLD)
        items = [(key, t0, acc if j == 0 else (GOOD if ph.startswith("fix") else acc), 42) for j, (key, t0) in enumerate(self._caps(ph))]
        if items:
            self.seq(items, t_end)
        if ph.startswith("break"):
            n = ph[-1]
            self.badge("alert", T["b" + n] + 0.1, s("fix" + n) - 0.2, x=950, y=520)
            self.red(T["b" + n] + 0.1, 1.0)
        elif ph.startswith("fix"):
            n = ph[-1]
            self.badge("check", T["f" + n + "end"], s(nxt) - 0.15, x=950, y=520)

    def ui_front(self, c, t, tw):
        self._ui(t, tw)

    ui_p1 = ui_p2 = ui_p3 = ui_p4 = ui_tag = ui_front

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        n = [self.SEED]

        def sd():
            n[0] += 1
            return n[0]

        ev = [(0.05, sfx.sparkle(1.0, 9, sd()), -10), (0.1, sfx.pop(sd()), -6)]
        for beat in BEATS:
            if beat in ("hook", "cta", "closer"):
                pass
            else:
                ev.append((s(beat) - 0.12, sfx.whoosh(0.45, beat.startswith("break") or beat == "reveal", sd()), -6))
            for i in range(len(self.ANCH.get(beat, []))):
                tt = self.at(beat, i)
                if beat.startswith("break") and i == len(self.ANCH[beat]) - 1:
                    ev.append((tt, sfx.womp(), -10))
                else:
                    ev.append((tt, sfx.pop(sd()) if i % 2 == 0 else sfx.click(sd()), -6 if i % 2 == 0 else -4))
        for k in range(1, 5):
            ev += [(T[f"f{k}end"], sfx.ding(), -8), (T[f"f{k}end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(sd()), 0), (T["follow"] - 0.15, sfx.pop(sd()), -4), (e("cta") - 0.3, sfx.sparkle(0.8, 8, sd()), -8)]
        ev += [(T["s1"], sfx.pop(sd()), -3), (T["s2"], sfx.pop(sd()), -3)]
        ev += [(T["cong2"], sfx.pop(sd()), -2), (T["cong2"], sfx.sparkle(1.4, 18, sd()), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(e("tag") - 0.6, sfx.sparkle(0.9, 8, sd()), -6)]
        return ev


# ---------------------------------------------------------------------------------------------- shared drawings
def mixer_truck(c, x, y, s=1.0, a=1.0, drum=0.0, wheel=0.0, chute=0.0, col="#F97316", drum_col="#E2E8F0", flow=0.0, t=0.0):
    """A cartoon concrete mixer truck seen from the side, (x, y) = the road under its middle, 560 wide at s = 1, cab to the
    right.  drum = the drum's turning angle (the spiral stripes slide), chute 0..1 swings the chute down, flow 0..1 pours."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-280, -4, 560, 12, 6), P("#000000", 0.3 * a, blur=8))
    c.drawRRect(rr(-270, -86, 500, 30, 8), P("#334155", a))
    # cab
    c.drawRRect(rr(150, -220, 130, 150, 16), lin_paint(0, -220, 0, -70, [shade(col, 0.15), shade(col, -0.2)], None, a))
    c.drawRRect(rr(150, -220, 130, 150, 16), P(INK9, 0.8 * a, stroke=4))
    c.drawRRect(rr(196, -206, 70, 54, 8), P("#BAE6FD", 0.92 * a))
    c.drawRect(R(270, -110, 14, 30), P("#FDE68A", a))
    # drum: an egg lying at a tilt, its spiral stripes move with "drum"
    c.save()
    c.translate(-40, -170)
    c.rotate(-12)
    pth = skia.Path()
    pth.addOval(R(-190, -82, 360, 164))
    c.drawPath(pth, lin_paint(0, -82, 0, 82, [shade(drum_col, 0.1), shade(drum_col, -0.35)], None, a))
    c.save()
    c.clipPath(pth, doAntiAlias=True)
    ph = (drum / (2 * math.pi)) % 1.0
    for i in range(-2, 8):
        xx = -200 + (i + ph) * 70
        stripe = skia.Path()
        stripe.moveTo(xx, -90)
        stripe.cubicTo(xx + 30, -30, xx - 10, 30, xx + 20, 90)
        c.drawPath(stripe, P(col, 0.85 * a, stroke=16))
    c.restore()
    c.drawPath(pth, P(INK9, 0.8 * a, stroke=5))
    c.drawRRect(rr(-218, -26, 36, 52, 10), P("#64748B", a))
    c.restore()
    c.drawLine(-60, -96, -100, -150, P("#475569", a, stroke=14))
    c.drawLine(100, -96, 120, -160, P("#475569", a, stroke=14))
    # chute at the back
    c.save()
    c.translate(-255, -150)
    c.rotate(40 + 35 * clamp(chute))
    c.drawRRect(rr(-10, -12, 130, 24, 10), P("#94A3B8", a))
    c.drawRRect(rr(-10, -12, 130, 24, 10), P(INK9, 0.7 * a, stroke=3))
    c.restore()
    if flow > 0.02:
        ex = -255 + 130 * math.cos(math.radians(40 + 35 * clamp(chute)))
        ey = -150 + 130 * math.sin(math.radians(40 + 35 * clamp(chute)))
        for j in range(6):
            fy = ey + ((t * 260 + j * 30) % 160)
            c.drawCircle(ex - 6 + 4 * math.sin(j + t * 6), fy, 14 * flow, P("#9CA3AF", 0.95 * a))
    for wx in (-200, -120, 200):
        c.drawCircle(wx, -30, 34, P("#0B0F1A", a))
        c.drawCircle(wx, -30, 16, P("#94A3B8", a))
        for k in range(3):
            an = wheel + k * math.pi / 3
            c.drawLine(wx - math.cos(an) * 14, -30 - math.sin(an) * 14, wx + math.cos(an) * 14, -30 + math.sin(an) * 14, P("#475569", a, stroke=3))
    c.restore()


def popbag(c, x, y, s=1.0, a=1.0, puff=0.0, film=0.0, glow=0.0, kernels=0.0, t=0.0):
    """A plain paper popcorn bag lying flat, (x, y) = its middle, 420 wide at s = 1.  puff 0..1 swells it into a pillow,
    film 0..1 shows the silver film patch inside, glow 0..1 makes the film hot."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    hh = 70 + 90 * puff
    pth = skia.Path()
    pth.moveTo(-210, 0)
    pth.cubicTo(-210, -hh, 210, -hh, 210, 0)
    pth.cubicTo(210, hh, -210, hh, -210, 0)
    c.drawPath(pth, P("#000000", 0.25 * a, blur=10))
    c.drawPath(pth, lin_paint(0, -hh, 0, hh, ["#FFF7E6", "#E7D3AE"], None, a))
    c.drawPath(pth, P("#8B6B4F", 0.9 * a, stroke=5))
    for fx_ in (-120, 120):
        c.drawLine(fx_, -hh * 0.7, fx_, hh * 0.7, P("#C9B28B", 0.6 * a * (1 - puff), stroke=4))
    for i in range(5):
        c.drawLine(-200, -hh * 0.2 + i * 12 * (1 - puff), -170, -hh * 0.2 + i * 12 * (1 - puff), P("#EF4444", 0.6 * a, stroke=6))
    if film > 0.02:
        c.drawRRect(rr(-110, -40, 220, 80, 14), P(mix("#CBD5E1", "#FB923C", glow), 0.9 * a * film))
        c.drawRRect(rr(-110, -40, 220, 80, 14), P("#64748B", 0.9 * a * film, stroke=4))
        for i in range(5):
            c.drawLine(-100 + 45 * i, -36, -80 + 45 * i, 36, P("#FFFFFF", 0.35 * a * film, stroke=4))
        if glow > 0.02:
            add_glow(c, 0, 0, 170 * glow, "#FB923C", 0.6 * a * glow)
    if kernels > 0.02:
        for i in range(9):
            kx = -80 + (i % 5) * 40 + (20 if i >= 5 else 0)
            ky = -12 + (i // 5) * 24
            c.drawOval(R(kx - 11, ky - 9, 22, 18), P("#FACC15", a * kernels))
            c.drawOval(R(kx - 11, ky - 9, 22, 18), P("#92400E", 0.7 * a * kernels, stroke=2))
    c.restore()


def micro_box(c, x, y, s=1.0, a=1.0, on=1.0, t=0.0, door_a=0.55):
    """A plain microwave seen from the front, (x, y) = its middle, 560 x 340 at s = 1. Returns the window rect in local units."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-280, -170, 560, 340, 26), lin_paint(0, -170, 0, 170, ["#E2E8F0", "#94A3B8"], None, a))
    c.drawRRect(rr(-280, -170, 560, 340, 26), P(INK9, 0.8 * a, stroke=5))
    c.drawRRect(rr(-250, -140, 380, 280, 18), P("#0F172A", door_a * a))
    if on > 0.02:
        c.drawRRect(rr(-250, -140, 380, 280, 18), P("#FDE68A", 0.18 * on * a))
    c.drawRRect(rr(-250, -140, 380, 280, 18), P("#334155", a, stroke=6))
    c.drawRRect(rr(160, -130, 90, 50, 8), P("#0B1220", a))
    text(c, "2:30", 205, -95, 28, "#34D399", "Poppins-Bold", a=a * (0.6 + 0.4 * on))
    for i in range(3):
        for j in range(3):
            c.drawCircle(180 + 25 * j, -40 + 32 * i, 9, P("#475569", a))
    c.drawRRect(rr(170, 80, 70, 40, 10), P("#475569", a))
    c.restore()


def phone_batt(c, x, y, s=1.0, a=1.0, level=0.6, t=0.0, pct=None):
    """A cartoon phone with a battery icon and its percentage."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-120, -230, 240, 460, 36), P("#0B1220", a))
    c.drawRRect(rr(-120, -230, 240, 460, 36), P("#94A3B8", a, stroke=6))
    c.drawRRect(rr(-104, -200, 208, 400, 22), lin_paint(0, -200, 0, 200, ["#1E3A8A", "#0F172A"], None, a))
    c.drawRRect(rr(-60, -60, 110, 60, 10), P("#E2E8F0", a, stroke=6))
    c.drawRect(R(52, -42, 12, 24), P("#E2E8F0", a))
    lv = clamp(level)
    c.drawRect(R(-52, -52, 94 * lv, 44), P(GL if lv > 0.3 else RL, a))
    text(c, f"{int(round(100 * lv)) if pct is None else pct}%", 0, 70, 56, "#F8FAFC", "Poppins-Black", a=a)
    c.restore()
