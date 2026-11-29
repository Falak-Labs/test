"""Pack one video for the cloud render (workflow "Islamic render"): episode data, sound and a small job file.

  python3 tools/pack_job.py NAME Long|Short episode.json mix.wav [--jobs /home/claude/build/jobs]

Then push every packed job with tools/push_jobs.sh and start the workflow with the job names.
"""
import argparse, json, os, shutil, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("comp", choices=["Long", "Short"]); ap.add_argument("episode"); ap.add_argument("mix")
ap.add_argument("--jobs", default="/home/claude/build/jobs")
a = ap.parse_args()
d = os.path.join(a.jobs, "jobs", a.name)
os.makedirs(d, exist_ok=True)
ep = json.load(open(a.episode, encoding="utf-8"))
shutil.copy(a.episode, os.path.join(d, "episode.json"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.mix, "-c:a", "aac", "-b:a", "192k", os.path.join(d, "mix.m4a")], check=True)
json.dump({"name": a.name, "comp": a.comp, "frames": ep["durationInFrames"], "fps": ep["fps"]}, open(os.path.join(d, "job.json"), "w"))
print(f"{a.name}: {a.comp}, {ep['durationInFrames']} frames ({ep['durationInFrames'] / ep['fps']:.1f} s) -> {d}")
