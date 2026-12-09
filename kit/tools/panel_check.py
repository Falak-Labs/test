"""Check what the sweep cannot see: labels that overlap, labels the caption band hides, empty panels, lost restores.

    python3 -I tools/panel_check.py <kit> [lang=en|ar_sa] [step=0.25]

Draws the scene every `step` seconds with the real voice and looks at four things:
  1. overlap   two labels drawn with ep.say (both at least 30% visible) cover more than 8% of the smaller one
               (build 183's "4 ft 8.5 in" and "7 ft" were drawn on top of each other for a second);
  2. band      a label that touches the caption band (y 1240..1420) or lies outside x 30..1050 (the foot band paints over
               it: build 182's "NARROWER VIEW" at y 1290 was never seen);
  3. empty     the picture panel (y 640..1160) holds almost nothing for 0.7 s or more after the first 0.6 s (a warning:
               a beat whose first picture waits for a word is the series' habit, but not for 1.5 s);
  4. save      a canvas save without its restore (the same test as save_check.py).
Single-frame hits are whip-cut frames (the whole picture is moving) and are ignored.  Exit status 1 for 1, 2 and 4.
Labels drawn with text() or plates are not seen; look at the contact sheet for those.
"""
import importlib.util
import itertools
import os
import sys

import numpy as np

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)
sys.path.insert(0, os.path.join(KIT, "episodes"))

import skia  # noqa: E402
import b3mix  # noqa: E402


def inter(a, b):
    w = min(a[4], b[4]) - max(a[2], b[2])
    h = min(a[5], b[5]) - max(a[3], b[3])
    if w <= 0 or h <= 0:
        return 0.0
    area = lambda r: max(1.0, (r[4] - r[2]) * (r[5] - r[3]))
    return w * h / min(area(a), area(b))


def main():
    kit = sys.argv[1]
    opts = {a.split("=", 1)[0]: a.split("=", 1)[1] for a in sys.argv[2:] if "=" in a}
    lang, step = opts.get("lang", "en"), float(opts.get("step", 0.25))
    suffix = "" if lang == "en" else "_" + lang
    spec = importlib.util.spec_from_file_location("episode", os.path.join(KIT, "episodes", kit + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    vo = os.path.join(KIT, "series", "voice", kit + suffix)
    ep = mod.EPISODE(vo + ".json", vo + ".wav", lang)
    surf = skia.Surface(1080, 1920)
    c = surf.getCanvas()
    log = []
    cls = type(ep)
    orig = cls.say

    def say_wrap(self, cv, key, x, y, size, col="#E2E8F0", align="center", a=1.0):
        s_ = self.L.get(key, key)
        if a > 0.3 and size > 4:
            if self.rtl and b3mix.arabic.is_ar(s_):
                w = b3mix.arabic.width_ar(s_, size * 1.05, "Tajawal-Bold")
            else:
                w = b3mix.text_width(s_, size, "Poppins-Bold")
            x0 = x - w / 2 if align == "center" else (x if align == "left" else x - w)
            m = cv.getTotalMatrix()
            pts = [m.mapXY(px, py) for px, py in ((x0, y - 0.8 * size), (x0 + w, y - 0.8 * size), (x0, y + 0.25 * size), (x0 + w, y + 0.25 * size))]
            xs, ys = [p.x() for p in pts], [p.y() for p in pts]
            log.append((key, s_, min(xs), min(ys), max(xs), max(ys), a))
        return orig(self, cv, key, x, y, size, col, align, a)

    cls.say = say_wrap
    bad, unbal, rows = {}, [], []
    t = 0.0
    while t < ep.duration:
        log.clear()
        ep.draw(c, t)
        nb = ep.buf.getCanvas().getSaveCount() if ep.buf is not None else 1
        if nb != 1 or c.getSaveCount() != 1:
            unbal.append(round(t, 2))
        if ep.buf is not None:
            ep.buf.getCanvas().restoreToCount(1)
        c.restoreToCount(1)
        arr = surf.makeImageSnapshot().toarray()[640:1160, 90:990, :3].astype(np.float32)
        lum = arr @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
        rows.append((round(t, 2), float(np.percentile(lum, 97) - np.median(lum))))
        seen = []
        for e in log:
            if not any(e[0] == s_[0] and abs(e[2] - s_[2]) < 1 and abs(e[3] - s_[3]) < 1 for s_ in seen):
                seen.append(e)
        for e1, e2 in itertools.combinations(seen, 2):
            f = inter(e1, e2)
            if f > 0.08:
                bad.setdefault(("overlap", e1[0], e2[0]), []).append((round(t, 2), f"{f:.0%}", e1[1], e2[1]))
        for e in seen:
            if e[5] > 1240 and e[3] < 1420:
                bad.setdefault(("band", e[0], ""), []).append((round(t, 2), "", e[1], f"y {e[3]:.0f}-{e[5]:.0f}"))
            if e[2] < 30 or e[4] > 1050:
                bad.setdefault(("band", e[0], "x"), []).append((round(t, 2), "", e[1], f"x {e[2]:.0f}-{e[4]:.0f}"))
        t += step
    fail = bool(unbal)
    print(f"{kit} [{lang}] every {step}s up to {ep.duration:.1f}s: save/restore " + ("balanced" if not unbal else f"UNBALANCED at {unbal[:12]}"))
    for k, v in bad.items():
        if len(v) >= 2 or k[0] == "overlap":
            fail = True
            print(f"  {k[0].upper():8s} {k[1]} {k[2]} {v[0][0]}-{v[-1][0]} s ({len(v)} frames): {v[0][1:]}")
    run = None
    for tt, s in rows + [(None, 99.0)]:
        if s < 20.0 and tt is not None:
            run = [tt, tt] if run is None else [run[0], tt]
        elif run is not None:
            if run[1] - run[0] + step >= 0.7 and run[0] > 0.6:
                print(f"  empty (warning) the panel holds almost nothing {run[0]:.2f}-{run[1]:.2f} s ({run[1] - run[0] + step:.2f} s)")
            run = None
    if not fail:
        print("  no overlapping labels, none under the caption band, none outside the panel")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
