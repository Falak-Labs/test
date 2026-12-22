"""Make the ARABIC one-question cut of a build (upgrade-plan test 2, builds that post Dec 13-19 2026).

    python3 -I tools/qcut.py <kit> <slug> "<question>" [beats=fix1,fix2,fix3,fix4,reveal] [open=0.8]

Cuts the produced Arabic video (media/<slug>-ar.mp4) into the listed beats, in that order, each from its start to the
start of the next beat in the full video (a clean cut on a sentence end), puts the title question on screen for the
whole cut (a plate in the foot band, under the captions), and mixes to -14 LUFS.  No new voice, no credits.
Writes media/<slug>-q-ar.mp4 and prints its length (aim 30-35 s).
"""
import json
import os
import subprocess
import sys
import tempfile

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(KIT)
sys.path.insert(0, KIT)
sys.path.insert(0, os.path.join(KIT, "episodes"))

import skia  # noqa: E402

from bik import arabic  # noqa: E402
from bik.core import Timeline  # noqa: E402
from v2_base import LABELS, W, H  # noqa: E402


def plate(question, path):
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    size = 66
    while arabic.width_ar(question, size * 1.05, "Tajawal-Black") > 940 and size > 30:
        size -= 2
    w = arabic.width_ar(question, size * 1.05, "Tajawal-Black") + 80
    p = skia.Paint(AntiAlias=True, Color=skia.Color(251, 191, 36))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH((W - w) / 2, 1465, w, 120), 60, 60), p)
    arabic.text_ar(c, question, W / 2, 1546, size * 1.05, "#0B1220", "Tajawal-Black")
    surf.makeImageSnapshot().save(path, skia.kPNG)


def main():
    kit, slug, question = sys.argv[1], sys.argv[2], sys.argv[3]
    opts = dict(a.split("=", 1) for a in sys.argv[4:] if "=" in a)
    beats = opts.get("beats", "fix1,fix2,fix3,fix4,reveal").split(",")
    tl = Timeline(os.path.join(KIT, "series", "voice", f"{kit}_ar_sa.json"), LABELS, lead=0.5, pause=0.6, tail=2.0)
    src = os.path.join(ROOT, "media", f"{slug}-ar.mp4")
    out = os.path.join(ROOT, "media", f"{slug}-q-ar.mp4")
    segs = []
    for b in beats:
        i = LABELS.index(b)
        t0 = tl.s(b) - (0.1 if b == "hook" else 0.05)        # (frame 0 of the full video is its cover: skipped)
        t1 = tl.s(LABELS[i + 1]) - 0.15 if i + 1 < len(LABELS) else tl.duration
        segs.append((round(t0, 3), round(t1, 3)))
    tmp = tempfile.mkdtemp()
    png = os.path.join(tmp, "q.png")
    plate(question, png)
    parts, n = [], len(segs)
    op = float(opts.get("open", "0.8"))            # frame one: the finished build working (the closer's picture), no voice
    if op > 0:
        o0 = tl.s("closer") + 0.6
        parts.append(f"[0:v]trim={o0:.3f}:{o0 + op:.3f},setpts=PTS-STARTPTS[vo0];"
                     f"anullsrc=r=48000:cl=stereo,atrim=0:{op},asetpts=PTS-STARTPTS[ao0];")
    for k, (t0, t1) in enumerate(segs):
        d = t1 - t0
        parts.append(f"[0:v]trim={t0}:{t1},setpts=PTS-STARTPTS[v{k}];"
                     f"[0:a]atrim={t0}:{t1},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,afade=t=out:st={d - 0.08:.3f}:d=0.08[a{k}];")
    cat = ("[vo0][ao0]" if op > 0 else "") + "".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n + (1 if op > 0 else 0)}:v=1:a=1[vc][ac];"
    flt = "".join(parts) + cat + "[vc][1:v]overlay=0:0:shortest=1[vo];[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-loop", "1", "-i", png, "-filter_complex", flt, "-map", "[vo]", "-map", "[ao]",
           "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
                               capture_output=True, text=True).stdout)
    print(json.dumps({"out": os.path.relpath(out, ROOT), "segments": segs, "duration": round(dur, 2)}))


if __name__ == "__main__":
    main()
