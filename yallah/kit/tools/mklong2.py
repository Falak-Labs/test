"""Yallah Say long YouTube video (16:9, 8 to 12 minutes): a numbered compilation of finished Shorts, each centred on a
blurred copy of itself, after a 4-second drawn intro that names this compilation's lessons. Ahmad's pace of Dec 15
2026: every YouTube channel posts 2 long videos a day. Each long gets its own number, set and order of lessons.

usage: python3 mklong2.py <ma|pa> <work_dir> --pick [--no-wheel] choose the next lessons (least used first), build, record
       python3 mklong2.py <ma|pa> <work_dir> <no> <ep> ...    build exactly these (e.g. 23 05 41 70)
The Shorts come from the yallah-media branch. Writes <work_dir>/yallah-say-<d>-long<no>.mp4 and long<no>.json
(title, description with chapters, lessons). --pick records the long in yallah/state/longs.json (commit it)."""
import json
import os
import subprocess
import sys
import urllib.request

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
YS = os.path.dirname(os.path.dirname(HERE))
STATE = os.path.join(YS, "state", "longs.json")
RAW = "https://raw.githubusercontent.com/Falak-Labs/test/yallah-media/"
VF = ("[0:v]split=2[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=40[bg];"
      "[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]")
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-r", "30", "-g", "60", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2"]
MIN_S, MAX_S = 8 * 60, 12 * 60

d, W = sys.argv[1], sys.argv[2]
assert d in ("ma", "pa")
os.makedirs(W, exist_ok=True)
state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {"ma": [], "pa": []}


def name(ep):
    j = json.load(open(os.path.join(YS, "lessons", ep + ".json"), encoding="utf-8"))
    if j.get("kind") == "wheel":
        return ("الروضة" if d == "ma" else "العجلة") + f" #{j.get('no', ep)}: " + ", ".join(r["a"].rstrip(".!?") for r in j["rounds"][:2]) + "..."
    return j["word"]["full"]


def length(ep):
    r = os.path.join(YS, "episodes", d + ep, "report.json")
    if os.path.exists(r):
        return float(json.load(open(r)).get("duration") or 0)
    return 0.0


def fetch(ep):
    p = os.path.join(W, f"s_{d}{ep}.mp4")
    if not os.path.exists(p):
        urllib.request.urlretrieve(RAW + f"yallah-say-{d}-ep{ep}.mp4", p)
    return p


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


if "--pick" in sys.argv:
    have = sorted(f[:-5] for f in os.listdir(os.path.join(YS, "lessons")) if f[:-5].isdigit() and f.endswith(".json"))
    uses = {}
    for L in state[d]:
        for e in L["lessons"]:
            uses[e] = uses.get(e, 0) + 1
    if "--no-wheel" in sys.argv:      # Ahmad retired the wheel style on Dec 18: longs use the old-style lessons only
        have = [e for e in have if json.load(open(os.path.join(YS, "lessons", e + ".json"), encoding="utf-8")).get("kind") != "wheel"]
    pool = sorted(have, key=lambda e: (uses.get(e, 0), int(e)))
    pick, total, prev = [], 0.0, {tuple(sorted(L["lessons"])) for L in state[d]}
    for e in pool:
        try:
            s = length(e) or dur(fetch(e))
        except Exception:
            continue
        if total + s > MAX_S - 10:
            continue
        pick.append(e); total += s
        if total >= MIN_S + 60:
            break
    assert total >= MIN_S - 10, f"not enough lessons for a long video ({total:.0f} s)"
    assert tuple(sorted(pick)) not in prev, "the same set of lessons as an earlier long"
    no = max([L["no"] for L in state[d]] + [22]) + 1
    lessons = pick if no % 2 else pick[::-1]          # order changes from one long to the next
else:
    no, lessons = int(sys.argv[3]), sys.argv[4:]

# the intro card
fd = os.path.join(YS, "kit", "fonts")
fT = ImageFont.truetype(os.path.join(fd, "Tajawal-ExtraBold.ttf"), 84, layout_engine=ImageFont.Layout.RAQM)
fL = ImageFont.truetype(os.path.join(fd, "Tajawal-ExtraBold.ttf"), 46, layout_engine=ImageFont.Layout.RAQM)
fB = ImageFont.truetype(os.path.join(fd, "Poppins-Black.ttf"), 72)
bgc = {"ma": (10, 52, 56), "pa": (16, 56, 36)}[d]
im = Image.new("RGB", (1920, 1080), bgc); dr = ImageDraw.Draw(im)
def ct(y, t, f, c):
    w = dr.textlength(t, font=f); dr.text(((1920 - w) / 2, y), t, font=f, fill=c, stroke_width=4, stroke_fill=(0, 0, 0))
ct(70, f"YALLAH SAY  #{no}", fB, (255, 214, 0))
mins = round(sum(length(e) or dur(fetch(e)) for e in lessons) / 60)
ct(200, (f"{len(lessons)} دروس ديال النجليزية فـ{mins} دقايق" if d == "ma" else f"{len(lessons)} دروس إنجليزي بـ{mins} دقايق"), fT, (255, 255, 255))
for i, e in enumerate(lessons[:8]):
    ct(340 + i * 70, name(e), fL, (220, 240, 235))
card = os.path.join(W, f"card_{d}{no}.png"); im.save(card)
parts = [os.path.join(W, f"i_{d}{no}.mp4")]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "4", "-i", card, "-f", "lavfi", "-t", "4", "-i", "anullsrc=r=44100:cl=stereo",
                "-vf", "format=yuv420p", "-map", "0:v", "-map", "1:a", *ENC, parts[0]], check=True)
chap, t = [], 4.0  # first chapter at 0:00 covers the 4 s intro (YouTube needs chapters of 10 s+)
for e in lessons:
    out = os.path.join(W, f"m_{d}{e}.mp4")
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", fetch(e), "-filter_complex", VF, "-map", "[v]", "-map", "0:a", *ENC, out + ".part.mp4"], check=True)
        os.replace(out + ".part.mp4", out)
    chap.append(f"{int(t // 60)}:{int(t % 60):02d} {name(e)}" if chap else f"0:00 {name(e)}"); t += dur(out); parts.append(out)
lst = os.path.join(W, f"list_{d}{no}.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
final = os.path.join(W, f"yallah-say-{d}-long{no}.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", final], check=True)
total = dur(final)
assert MIN_S - 20 <= total <= MAX_S + 20, f"long video is {total:.0f} s"
if d == "ma":
    title = f"تعلم النجليزية بالدارجة: {len(lessons)} دروس فـ{round(total / 60)} دقايق #{no} 🇲🇦"
    desc = "دروس النجليزية بالدارجة المغربية، كل نهار جديد. تابعنا!\n\n" + "\n".join(chap) + "\n\n#LearnEnglish #Darija #تعلم_الانجليزية"
else:
    title = f"تعلم الإنجليزي باللهجة الفلسطينية: {len(lessons)} دروس بـ{round(total / 60)} دقايق #{no} 🇵🇸"
    desc = "دروس إنجليزي باللهجة الفلسطينية، كل يوم جديد. تابعنا!\n\n" + "\n".join(chap) + "\n\n#LearnEnglish #Palestine #تعلم_انجليزي"
info = {"no": no, "dialect": d, "lessons": lessons, "seconds": round(total, 1), "size": os.path.getsize(final), "title": title, "desc": desc}
json.dump(info, open(os.path.join(W, f"long{no}_{d}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if "--pick" in sys.argv:
    state[d].append({"no": no, "lessons": lessons, "seconds": round(total, 1)})
    json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: info[k] for k in ("no", "lessons", "seconds", "size", "title")}, ensure_ascii=False))
