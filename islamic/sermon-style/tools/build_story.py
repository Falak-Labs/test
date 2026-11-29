"""Build an episode (frames) from a voice timeline and a story spec that keeps headlines and subtitles apart.

  python3 tools/build_story.py timeline.json story.yml out_episode.json [--picked cut_take.json]
                               [--hook '[["text","g"],["text","w"]]'] [--card '{"lines":[..],"ref":"..","hold":4}']

story.yml:  palette, subs (one subtitle per recorded line, in order), heads ({line: [[text, style, [line, word]?], ...]}),
            scenes ([{id, lines, cues: {name: [line, word]}, labels?}]), card ({lines, ref, hold}).
A subtitle shows while its line is spoken. A headline stays until the next headline, but never past the end of the line
after its own (at least 2.5 s).
--picked: the json written by cut_lines.py. The story's line numbers are the long video's; only the picked lines are
kept and renumbered, so the same story.yml builds the long video and every short cut from it.
--scenes: other scenes for this cut. --hook: a headline shown from the first frame (replaces the first line's headline). --card: replaces the end card.
"""
import argparse, json, re, unicodedata
import yaml

ap = argparse.ArgumentParser()
ap.add_argument("timeline"); ap.add_argument("spec"); ap.add_argument("out")
ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--head-lead", type=float, default=0.22)
ap.add_argument("--picked", default=""); ap.add_argument("--hook", default=""); ap.add_argument("--card", default="")
ap.add_argument("--palette", default="")
ap.add_argument("--scenes", default="", help="json list that replaces the story's scenes (same format, the story's line numbers)")
a = ap.parse_args()
tl = json.load(open(a.timeline, encoding="utf-8"))
sp = yaml.safe_load(open(a.spec, encoding="utf-8"))
FPS = a.fps
L = {x["line"]: x for x in tl["lines"]}
N = len(L)
if a.picked:
    picked = json.load(open(a.picked, encoding="utf-8"))["picked"]
    new_of = {}
    for k, n in enumerate(picked):
        new_of.setdefault(n, k + 1)
else:
    new_of = {n: n for n in range(1, N + 1)}


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[إأآا]", "ا", s).replace("ة", "ه").replace("ى", "ي")
    return re.sub(r"[^ء-ي]", "", s)


def word_t(line, key):
    k = norm(key)
    for w in L[line]["words"]:
        if k and k in norm(w["w"]):
            return w["start"]
    raise SystemExit(f"cue word {key!r} not found in line {line}: {[w['w'] for w in L[line]['words']]}")


fr = lambda t: int(round(t * FPS))
last_end = max(x["end"] for x in tl["lines"])
card = json.loads(a.card) if a.card else sp.get("card")
total = tl["duration"]
if card:
    total = max(total, last_end + 0.6 + card.get("hold", 4.0))
dur_frames = fr(total)
lead = a.head_lead

# --- headlines
heads = {}
for n, segs in (sp.get("heads") or {}).items():
    if int(n) in new_of:
        keep = []
        for s in segs:
            if len(s) > 2:
                if s[2][0] not in new_of:
                    continue
                keep.append([s[0], s[1], [new_of[s[2][0]], s[2][1]]])
            else:
                keep.append([s[0], s[1]])
        if keep:
            heads[new_of[int(n)]] = keep
if a.hook:
    heads[1] = json.loads(a.hook)
beats = []
hl = sorted(heads)
for i, n in enumerate(hl):
    start = 0 if n == 1 else fr(max(0, L[n]["start"] - lead))
    nxt = fr(L[hl[i + 1]]["start"] - lead) if i + 1 < len(hl) else fr(last_end + 0.45)
    cap = fr(L[min(n + 1, N)]["end"] + 0.3)
    item = {"from": start, "to": min(nxt, max(cap, start + int(2.5 * FPS))), "head": []}
    for s in heads[n]:
        seg = {"t": s[0], "s": s[1]}
        if len(s) > 2:
            seg["at"] = fr(word_t(*s[2]) - 0.05)
        item["head"].append(seg)
    beats.append(item)

# --- subtitles
subs = sp.get("subs") or []
inv = sorted((new, old) for old, new in new_of.items())
for new, old in inv:
    if old - 1 < len(subs) and subs[old - 1]:
        start = 0 if new == 1 else fr(max(0, L[new]["start"] - lead))
        end = fr(L[new + 1]["start"] - lead) if new + 1 in L else fr(last_end + 0.45)
        beats.append({"from": start, "to": end, "sub": subs[old - 1]})

# --- scenes
kept = []
for s in (json.loads(a.scenes) if a.scenes else sp["scenes"]):
    lines = [new_of[n] for n in s["lines"] if n in new_of]
    if lines:
        cues = {k: [new_of[v[0]], v[1]] for k, v in (s.get("cues") or {}).items() if v[0] in new_of}
        kept.append({**s, "lines": sorted(lines), "cues": cues})
kept.sort(key=lambda s: s["lines"][0])
scenes = []
for i, s in enumerate(kept):
    start = -1 if i == 0 else L[s["lines"][0]]["start"] - lead - 0.15
    end = L[kept[i + 1]["lines"][0]]["start"] - lead + 0.1 if i + 1 < len(kept) else total
    span = {"id": s["id"], "from": fr(max(0, start)), "to": fr(end), "cue": {k: fr(word_t(*v)) for k, v in s["cues"].items()}}
    if s.get("labels"):
        span["labels"] = list(s["labels"])
    scenes.append(span)

ep = {"fps": FPS, "durationInFrames": dur_frames, "palette": a.palette or sp.get("palette", "slate"), "beats": beats, "scenes": scenes}
if card:
    ep["card"] = {"from": fr(last_end + 0.6), "to": dur_frames + 30, "lines": card["lines"], "ref": card["ref"]}
json.dump(ep, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{dur_frames / FPS:.1f} s, {len(beats)} beats, {len(scenes)} scenes -> {a.out}")
