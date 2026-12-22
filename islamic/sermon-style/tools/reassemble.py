"""Assemble a patched take with exactly the pacing of the version that was already built.

  python3 tools/reassemble.py old_take.json old_timeline.json new_take.wav new_take.json out_dir [--keep N] [--bed bed.wav] [--bed-end S]

After a line is re-recorded (tools/replace_line.py keeps the pauses of the take), the video must keep its rhythm. The
old timeline tells how much silence was added after each line when the video was first assembled; the same amounts are
added again (assemble.py --min-gap 0 --extra ...), with the same lead-in and tail.
"""
import argparse, json, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("old_take"); ap.add_argument("old_timeline"); ap.add_argument("wav"); ap.add_argument("json"); ap.add_argument("out")
ap.add_argument("--keep", type=int, default=0); ap.add_argument("--bed", default=""); ap.add_argument("--bed-end", type=float, default=-1.0)
ap.add_argument("--tail", type=float, default=-1.0)
a = ap.parse_args()
T = json.load(open(a.old_take, encoding="utf-8")); T = T["lines"] if isinstance(T, dict) else T
tl = json.load(open(a.old_timeline, encoding="utf-8"))
L = tl["lines"]
n = len(L)
extra = []
for i in range(n - 1):
    d = (L[i + 1]["start"] - L[i]["start"]) - (T[i + 1]["start"] - T[i]["start"])   # start to start: the silence sits at the cut, which can fall before a line's last word time
    if d > 0.005:
        extra.append(f"{i + 1}:{d:.3f}")
tail = a.tail if a.tail >= 0 else tl["duration"] - L[-1]["end"]
cmd = ["python3", "tools/assemble.py", a.wav, a.json, a.out, "--min-gap", "0", "--lead", str(tl.get("lead", 0.3)), "--tail", f"{tail:.3f}",
       "--extra", ",".join(extra)]
if a.keep: cmd += ["--keep", str(a.keep)]
if a.bed: cmd += ["--bed", a.bed]
if a.bed_end >= 0: cmd += ["--bed-end", str(a.bed_end)]
print(" ".join(cmd))
sys.exit(subprocess.call(cmd))
