"""Shared helpers for the STYLE v4 scenes of builds 155 and 156 (the same methods freezerburn.py keeps inline): the beat phase,
the per-beat camera, the background and foot, one-line text in either language, the "?" mark, chips that follow each other in
time order, and labels kept inside the frame.  Use as  class Scene(Mix, EpisodeV2)."""
from v2_base import *  # noqa: F401,F403


class Mix:
    BG = ["#0B1030", "#141C48", "#0B1030"]
    CAM_DEFAULT = ((540, 960, 1.0), (540, 955, 1.03))
    CAMS = {}

    def phase(self, t):
        s = self.tl.s
        for lab in ("tag", "closer", "stat", "reveal", "cta", "fix4", "break4", "fix3", "break3", "fix2", "break2", "fix1", "break1"):
            if t >= s(lab) - 0.12:
                return lab
        return "hook"

    def whip_backdrop(self, c, t, m):
        vrect(c, 0, 0, W, H, ["#1B2036", "#070B1F"])

    def cam_for(self, ph, t):
        c0, c1 = self.CAMS.get(ph, self.CAM_DEFAULT)
        k = e_io(prog(t, self.tl.s(ph), self.tl.e(ph)))
        return tuple(lerp(u, v, k) for u, v in zip(c0, c1))

    def bg(self, c, t, stars=0.5):
        vrect(c, 0, 0, W, 1260, self.BG, [0.0, 0.5, 1.0])
        v2.stars(c, W, H, t, stars, dx=-t * 5)

    def foot(self, c, col="#05070F"):
        c.drawRect(R(0, 1250, W, H - 1250), lin_paint(0, 1250, 0, 1560, ["#0B1030", col]))

    def say(self, c, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        s_ = self.L.get(key, key)
        if self.rtl and arabic.is_ar(s_):
            arabic.text_ar(c, s_, x, y, size * 1.05, col, "Tajawal-Bold", align=align, a=a)
        else:
            text(c, s_, x, y, size, col, "Poppins-Bold", align=align, a=a)

    def q(self, c, t, t0, x, y, size=170):
        k = prog(t, t0 - 0.2, t0 + 0.2)
        text(c, "?", x, y - 12 * math.sin(t * 4), size, HILITE, "Poppins-Black", a=k, stroke_color="#0B0B0B", stroke_w=12)

    def sc(self, tw, x, y):
        return self.to_screen(self.cam_for(self.phase(tw), tw), x, y)

    def chipf(self, key, t0, t1, accent=None, size=48, x=540, y=330):
        s_ = self.L.get(key, key)
        tw = arabic.width_ar(s_, size * 1.08, "Tajawal-Black") if arabic.is_ar(s_) else text_width(s_, size, "Poppins-Black")
        if tw + 52 > 960:
            size *= (960 - 52) / tw
        self.chip(x, y, key, t0, t1, accent=accent, size=size)

    def seq(self, items, t_end):
        """items: [(key, time, accent, size)]: chips that follow each other in time order, each until the next one starts."""
        its = sorted(items, key=lambda it: it[1])
        for i in range(1, len(its)):                                   # every chip stays up at least 0.8 s
            if its[i][1] < its[i - 1][1] + 0.8:
                its[i] = (its[i][0], its[i - 1][1] + 0.8, its[i][2], its[i][3])
        for i, (key, t0, acc, size) in enumerate(its):
            t1 = its[i + 1][1] - 0.2 if i + 1 < len(its) else t_end
            self.chipf(key, t0 - (0.2 if i else 0.0), max(t1, t0 + 0.6), acc, size)

    def lab(self, ax, ay, lx, ly, key, t0, t1, accent=ACCENT, size=34):
        s_ = self.L.get(key, key)
        tw = arabic.width_ar(s_, size * 1.08, "Tajawal-Bold") if arabic.is_ar(s_) else text_width(s_, size, "Poppins-Bold")
        w = tw + 62
        self.label(ax, ay, clamp(lx, 30 + w / 2, 1050 - w / 2), ly, key, t0, t1, accent=accent, size=size)

    def cards(self, c, t, xs_en, xs_ar, key_pairs=("s1", "s2"), w=290):
        """Stat cards over their pictures: xs_en / xs_ar are the card centres for each language."""
        T, tl = self.T, self.tl
        bt = 1 - prog(t, tl.s("closer") - 0.1, tl.s("closer") + 0.3)
        xs = xs_ar if self.rtl else xs_en
        for (big, small), x, key, col in zip(self.tx["stat"], xs, key_pairs, self.STAT_COLORS):
            if key in T:
                v2.stat_card(c, x, self.STAT_Y, big, small, prog(t, T[key], T[key] + 0.3) * bt, col, w=w)

    def ui_common(self, c, t, tw):
        T, tl = self.T, self.tl
        self.cards(c, t, *self.STAT_XS, key_pairs=self.STAT_KEYS, w=self.STAT_W)
        if "cong2" in T:
            fx.confetti(c, W, H, t, T["cong2"], 2.6)
        pz = prog(t, T["pause"], T["pause"] + 0.25) * (1 - prog(t, tl.s("cta") + 0.55, tl.s("cta") + 0.85))
        v2.pause_overlay(c, W, H, pz)
        if "follow" in T:
            pill = prog(t, T["follow"] - 0.15, T["follow"] + 0.2) * (1 - prog(t, tl.e("cta") + 0.1, tl.e("cta") + 0.4))
            v2.follow_pill(c, W, self.tx["follow"][0], self.tx["follow"][1], pill, rtl=self.rtl)
