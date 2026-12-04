"""Find Arabic words sent to the Latin text path: Latin fonts have no Arabic glyphs, so such a word draws as empty boxes.

    python3 -I tools/check_arabic_font.py <kit> [lang=ar_sa] [step=0.5]

Draws a frame every `step` seconds through the whole episode (as v2_check.py sweep=... does) and lists every string that
contains Arabic letters and went through bik.draw.text() (the Poppins path).  Arabic belongs in text_ar().  The usual
culprit is a stat card: v2.stat_card draws its BIG value with Poppins-Black, so an Arabic big value ("ثقيل", "أصفر") shows
as boxes; write digits or a short Latin value there ("1898", "1ST", "XL", "6 V") and keep the Arabic in the small label.
The QA sheet shows one frame per beat and misses it (builds 145 and 146 went to the renderer with it, Dec 3 2026).
Exit code 1 when something is found.  About 50 s per kit and language.
"""
import importlib.util
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)
sys.path.insert(0, os.path.join(KIT, "episodes"))
sys.path.insert(0, os.path.join(KIT, "tools"))

ARABIC = re.compile("[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]")


def main():
    kit = sys.argv[1]
    opts = {a.split("=", 1)[0]: a.split("=", 1)[1] for a in sys.argv[2:] if "=" in a}
    lang = opts.get("lang", "ar_sa")
    step = float(opts.get("step", "0.5"))
    suffix = "" if lang == "en" else "_" + lang

    import bik.draw as bd
    import skia

    original = [bd.text]            # kept in a list: a bare name here would be patched along with the modules below
    hits = {}

    def watching(c, s, *a, **k):
        if s and ARABIC.search(s):
            key = (s, a[4] if len(a) > 4 else k.get("fontname", "Poppins-Bold"))
            hits[key] = hits.get(key, 0) + 1
        return original[0](c, s, *a, **k)

    spec = importlib.util.spec_from_file_location("episode", os.path.join(KIT, "episodes", kit + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for m in list(sys.modules.values()):          # every module that imported text() by name gets the watcher
        try:
            items = list(vars(m).items())
        except TypeError:
            continue
        for name, val in items:
            if name == "text" and val is original[0]:
                setattr(m, name, watching)

    vo = os.path.join(KIT, "series", "voice", kit + suffix)
    ep = mod.EPISODE(vo + ".json", vo + ".wav", lang=lang)
    surf = skia.Surface(1080, 1920)
    c = surf.getCanvas()
    t, n = 0.0, 0
    while t < ep.duration:
        c.save()
        ep.draw(c, t)
        c.restore()
        n += 1
        t += step
    print(f"{kit} [{lang}] {n} frames; Arabic text sent to the Latin text path: {len(hits)}")
    for (s, f), cnt in sorted(hits.items(), key=lambda kv: -kv[1]):
        print(f"  {cnt:4d}x  font={f}  {s!r}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
