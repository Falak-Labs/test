#!/usr/bin/env python3
"""Yallah Say, new style (v2): make one Short for one dialect, start to finish, from what is in the repo.

usage: python3 yallah/v2/make.py <lesson> <ma|pa> <out_dir> [--workers N] [--dry] [--sheet]

  lesson      yallah/v2/lessons/<lesson>.json ("s001")
  out_dir     everything lands here: page/ (what is drawn), vid/ (picture pieces), final.wav, the MP4,
              sheet.jpg (frames to look at) and report.json
  --dry       the voices do not exist yet: soft tones stand in for them
  --sheet     stop after the sound track and the sheet of frames (no video)
  YS_CHROME   a Chrome to film with instead of Playwright's own

Steps: script (gen.py) -> every line must have its take, recorded from the same words -> page folder (mkpage.py) ->
sound track and timeline (build.py) -> picture in pieces (shoot.py) -> join -> add the sound -> checks.
It spends nothing: the voices are the takes already in darija/voice/. Exit code 0 only when every check passed."""
import concurrent.futures as cf
import hashlib, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PER, FPS = 450, 30
SHORTEST, LONGEST = 80.0, 89.5      # the length Alex chose: 1:20 to 1:30

args = sys.argv[1:]
flags = [a for a in args if a.startswith("--")]
pos = [a for a in args if not a.startswith("--")]
workers = os.cpu_count() or 2
if "--workers" in args:
    workers = int(args[args.index("--workers") + 1]); pos.remove(args[args.index("--workers") + 1])
if len(pos) != 3 or pos[1] not in ("ma", "pa") or not re.fullmatch(r"[0-9A-Za-z_-]+", pos[0]):
    sys.exit(__doc__)
LESSON, LOC, OUT = pos[0], pos[1], os.path.abspath(pos[2])
PAGE, VID = os.path.join(OUT, "page"), os.path.join(OUT, "vid")
DRY, SHEET = "--dry" in flags, "--sheet" in flags
NAME = f"yallah-say-{LOC}-{LESSON}{'-dry' if DRY else ''}.mp4"
REPORT = {"lesson": LESSON, "dialect": LOC, "file": NAME, "ok": False, "problems": [], "steps": {}}
T0 = time.monotonic()


def finish(code):
    REPORT["seconds"] = round(time.monotonic() - T0, 1)
    REPORT["ok"] = code == 0 and not REPORT["problems"]
    os.makedirs(OUT, exist_ok=True)
    json.dump(REPORT, open(os.path.join(OUT, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(("DONE " if REPORT["ok"] else "FAILED ") + json.dumps({k: REPORT[k] for k in ("file", "ok", "problems", "seconds")}, ensure_ascii=False), flush=True)
    sys.exit(0 if REPORT["ok"] else 1)


def run(step, cmd, keep=6):
    t = time.monotonic()
    r = subprocess.run(cmd, capture_output=True, text=True)
    tail = [l for l in (r.stdout + r.stderr).strip().splitlines() if l.strip()][-keep:]
    REPORT["steps"][step] = {"seconds": round(time.monotonic() - t, 1), "says": tail}
    print(f"[{step}] {time.monotonic() - t:.1f}s " + (" | ".join(tail[-2:]) if tail else ""), flush=True)
    if r.returncode != 0:
        REPORT["problems"].append(f"{step} failed: " + " | ".join(tail[-3:]))
        finish(1)
    return r.stdout


def probe(path, what):
    r = subprocess.run(["ffprobe", "-v", "error", *what, "-of", "json", path], capture_output=True, text=True)
    return json.loads(r.stdout or "{}")


os.makedirs(PAGE, exist_ok=True); os.makedirs(VID, exist_ok=True)
PY = sys.executable
run("script", [PY, os.path.join(HERE, "gen.py"), LESSON, LOC, PAGE])
TAKES = json.loads(subprocess.run([PY, os.path.join(HERE, "gen.py"), "--takes", LESSON, LOC], capture_output=True, text=True, check=True).stdout)
REPORT["voice_lines"] = {"lines": len(TAKES), "characters": sum(len(t[3]) for t in TAKES)}
if not DRY:
    missing, changed = [], []
    for folder, sp, tid, text, opts in TAKES:
        base = os.path.join(ROOT, "darija", "voice", folder, tid)
        if not (os.path.exists(base + ".mp3") and os.path.exists(base + ".json")):
            missing.append(f"{folder}/{tid}")
        elif json.load(open(base + ".json", encoding="utf-8")).get("text") != text:
            changed.append(f"{folder}/{tid}")
    if missing:
        REPORT["problems"].append(f"{len(missing)} voice takes are missing: " + ", ".join(missing[:8]))
    if changed:
        REPORT["problems"].append(f"{len(changed)} lines changed after they were recorded: " + ", ".join(changed[:8]))
    if missing or changed:
        finish(1)
run("page", [PY, os.path.join(HERE, "mkpage.py"), PAGE])


def sound(step="sound"):
    run(step, [PY, os.path.join(HERE, "build.py"), PAGE, OUT, *(["--dry"] if DRY else [])], keep=8)
    tl = open(os.path.join(PAGE, "tl.js"), encoding="utf-8").read()
    return json.loads(tl[len("window.TL="):].rstrip().rstrip(";"))


TL = sound()
if TL["dur"] > LONGEST:      # too long: keep one quiz question (the one on the hard word's sentence) instead of two
    sc = open(os.path.join(PAGE, "script.js"), encoding="utf-8").read()
    nq = sc.count('"mode":"q"')
    if nq > 1:
        was = TL["dur"]
        run("script, shorter", [PY, os.path.join(HERE, "gen.py"), LESSON, LOC, PAGE, "--quiz", "1"])
        TL = sound("sound, shorter")
        REPORT["fit"] = f"one quiz question instead of {nq}: with {nq} it ran {was:.1f} s, now {TL['dur']:.1f} s"
        print("[fit] " + REPORT["fit"], flush=True)
NF, DUR = TL["nf"], TL["dur"]
REPORT.update(frames=NF, duration=DUR)
if DUR > 90.0:
    REPORT["problems"].append(f"the Short runs {DUR:.1f} s, over 1:30: shorten a line in the lesson")
elif DUR < SHORTEST:
    REPORT["problems"].append(f"the Short runs {DUR:.1f} s, under 1:20: the lesson needs a little more")


def sheet():
    try:
        from PIL import Image
        times = sorted({round(min(DUR - 0.2, b["a"] + (b["b"] - b["a"]) * 0.6), 2) for b in TL["beats"]})
        if len(times) > 24:      # 24 moments spread over the whole Short, the last one included
            times = [times[round(i * (len(times) - 1) / 23)] for i in range(24)]
        run("frames", [PY, os.path.join(HERE, "shoot.py"), "stills", PAGE, os.path.join(OUT, "fr"), *[str(x) for x in times]])
        ims = [Image.open(os.path.join(OUT, "fr", f)).convert("RGB") for f in sorted(os.listdir(os.path.join(OUT, "fr")))]
        cols, cw = 8, 270
        ch, rows = round(cw * 1920 / 1080), (len(ims) + 7) // 8
        img = Image.new("RGB", (cols * cw + (cols + 1) * 6, rows * ch + (rows + 1) * 6), (20, 20, 24))
        for i, im in enumerate(ims):
            img.paste(im.resize((cw, ch), Image.LANCZOS), (6 + (i % cols) * (cw + 6), 6 + (i // cols) * (ch + 6)))
        img.save(os.path.join(OUT, "sheet.jpg"), quality=86)
        return True
    except Exception as e:
        REPORT["steps"]["frames"] = {"says": [f"no sheet: {type(e).__name__}: {str(e)[:120]}"]}
        return False


if SHEET:
    if not sheet():
        REPORT["problems"].append("the sheet of frames could not be made")
    finish(0)

pieces = [(i, a, min(PER, NF - a)) for i, a in enumerate(range(0, NF, PER))]


def piece(job):
    i, a, n = job
    out = os.path.join(VID, f"p{i:02d}.mp4")
    last = ""
    for attempt in (1, 2):
        if os.path.exists(out):
            os.remove(out)
        r = subprocess.run([PY, os.path.join(HERE, "shoot.py"), "video", PAGE, out, repr(a / FPS), repr(n / FPS)], capture_output=True, text=True)
        got = int(probe(out, ["-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames"]).get("streams", [{}])[0].get("nb_read_frames", 0)) if os.path.exists(out) else 0
        if r.returncode == 0 and got == n:
            return i, True, (r.stdout.strip().splitlines() or [""])[-1]
        last = f"piece {i}: {got} of {n} frames; " + (r.stdout + r.stderr).strip()[-300:]
    return i, False, last


t = time.monotonic()
with cf.ThreadPoolExecutor(max(1, workers)) as ex:
    done = list(ex.map(piece, pieces))
sec = time.monotonic() - t
REPORT["steps"]["picture"] = {"seconds": round(sec, 1), "pieces": len(pieces), "at_once": workers, "frames_per_second": round(NF / sec, 1)}
print(f"[picture] {NF} frames in {sec:.0f}s ({NF / sec:.1f} a second, {workers} at once)", flush=True)
for i, ok, msg in done:
    if not ok:
        REPORT["problems"].append("picture " + msg)
if REPORT["problems"]:
    finish(1)
with open(os.path.join(OUT, "list.txt"), "w") as f:
    f.write("".join(f"file 'vid/p{i:02d}.mp4'\n" for i, _, _ in pieces))
run("join", ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "list.txt"), "-c", "copy", os.path.join(OUT, "join.tmp.mp4")])
part, final = os.path.join(OUT, NAME.replace(".mp4", ".part.mp4")), os.path.join(OUT, NAME)
run("mux", ["ffmpeg", "-v", "error", "-y", "-i", os.path.join(OUT, "join.tmp.mp4"), "-i", os.path.join(OUT, "final.wav"), "-map", "0:v", "-map", "1:a",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", part])
os.replace(part, final)
os.remove(os.path.join(OUT, "join.tmp.mp4"))

p = probe(final, ["-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames,duration,sample_rate:format=duration,size"])
v = next((s for s in p.get("streams", []) if s.get("codec_name") == "h264"), {})
a = next((s for s in p.get("streams", []) if s.get("codec_name") == "aac"), {})
REPORT["video"] = {"size": int(p.get("format", {}).get("size", 0)), "frames": int(v.get("nb_frames", 0)), "width": v.get("width"), "height": v.get("height"),
                   "rate": v.get("r_frame_rate"), "audio_seconds": round(float(a.get("duration", 0)), 3)}
REPORT["sha256"] = hashlib.sha256(open(final, "rb").read()).hexdigest()
if REPORT["video"]["frames"] != NF or (v.get("width"), v.get("height")) != (1080, 1920) or v.get("r_frame_rate") != "30/1":
    REPORT["problems"].append(f"picture is not {NF} frames of 1080x1920 at 30 a second: {REPORT['video']}")
if not a or abs(float(a.get("duration", 0)) - DUR) > 0.08:
    REPORT["problems"].append(f"sound is {a.get('duration')} s, the lesson is {DUR} s")
if not 60 <= DUR <= 175:
    REPORT["problems"].append(f"{DUR:.0f} s: a Short that can earn runs over 1 minute and stays under 3")
sheet()
finish(0)
