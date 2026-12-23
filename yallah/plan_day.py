#!/usr/bin/env python3
"""Yallah Say: give one day's videos their posting times.

usage: python3 yallah/plan_day.py <YYYY-MM-DD> <short> [<short> <short>] [--long <slug>] [--write] [--force]

  YYYY-MM-DD   the day, as people in each country see it (each dialect posts on its own local day)
  short        queue slugs of that day's Shorts in posting order (yallah/queue/<slug>.json); up to one per slot
  --long       queue slug of the day's long lesson (YouTube only)
  --write      save the times into the queue files (without it, only the plan is printed)
  --force      also move a video whose posts were already handed to Buffer

For every dialect a queue file holds, this sets
  at          the local slot from yallah/config.json with its UTC offset, worked out from the country's time zone
              (Morocco is on GMT all year since 20 Sep 2026; Palestine is +02:00 in winter and +03:00 in summer)
  platforms   what Buffer posts (post_due.py hands these over just before `at`)
  studio      what goes up through YouTube Studio, scheduled for the same time (YOUTUBE_STUDIO_UPLOAD.md)
A platform's methods are config.json's accounts.<dialect>.routes, in the order they are tried: the first one is planned
here, the next ones are what to try when it fails (the owner's rule: always try every method). Buffer's free plan sends
2 YouTube posts per channel in any 24 hours: with "buffer_limits": {"youtube": 2} only the first and the last Short of
the day use Buffer for YouTube and the others go up through YouTube Studio. With "only_lessons": {"tiktok": [3]} a
platform gets only those lessons of the day (counted from 1) and is left out of the others."""
import datetime as dt
import json
import os
import sys
import zoneinfo

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
PLATFORMS = ("youtube", "instagram", "tiktok")
STUDIO_ZONE = zoneinfo.ZoneInfo("America/Los_Angeles")      # the owner's browser: Studio shows and takes Pacific time

args = sys.argv[1:]
write, force = "--write" in args, "--force" in args
long_slug = args[args.index("--long") + 1] if "--long" in args else None
pos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--long")]
if not pos:
    sys.exit(__doc__)
try:
    day = dt.date.fromisoformat(pos[0])
except ValueError:
    sys.exit(__doc__)
shorts = pos[1:]
NOW = dt.datetime.now(dt.timezone.utc)
problems, changed = [], {}


def load(slug):
    p = os.path.join(HERE, "queue", slug + ".json")
    if not os.path.exists(p):
        problems.append(f"{slug}: yallah/queue/{slug}.json does not exist")
        return None
    ep = json.load(open(p, encoding="utf-8"))
    if ep.setdefault("slug", slug) != slug:
        problems.append(f"{slug}: the file says its slug is {ep['slug']}; post_due.py keeps its records under that name")
    return ep


def handed(slug, lang):
    p = os.path.join(HERE, "state", slug + ".json")
    if not os.path.exists(p):
        return []
    return [t for t, v in json.load(open(p, encoding="utf-8")).get("targets", {}).items() if t.startswith(lang + ".") and v.get("id")]


def stamp(slug, ep, lang, hhmm, buffer_platforms, studio_platforms):
    ac, d = CFG["accounts"][lang], ep[lang]
    zone = zoneinfo.ZoneInfo(ac["zone"])
    h, m = (int(x) for x in hhmm.split(":"))
    at = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=zone)
    iso = at.isoformat(timespec="seconds")
    was = handed(slug, lang)
    note = ""
    if was and not force:
        problems.append(f"{slug} {lang}: already handed to Buffer ({', '.join(was)}); left as it is")
        return
    if at < NOW:
        note = "  (this time has passed: it would go out at once)"
    print(f"{slug:8s} {lang}: {at.strftime('%a %d %b %H:%M')} {ac['zone'].split('/')[1]} ({iso[-6:]}) = {at.astimezone(dt.timezone.utc).strftime('%H:%M')} UTC"
          f" = {at.astimezone(STUDIO_ZONE).strftime('%a %I:%M %p')} Pacific | Buffer: {', '.join(buffer_platforms) or 'nothing'}"
          f" | Studio: {', '.join(studio_platforms) or 'nothing'}{note}")
    d["at"], d["platforms"] = iso, list(buffer_platforms)
    if studio_platforms:
        d["studio"] = list(studio_platforms)
    else:
        d.pop("studio", None)
    changed[slug] = ep


for lang, ac in CFG["accounts"].items():
    slots, routes, limits = ac.get("slots", []), ac.get("routes", {}), ac.get("buffer_limits", {})
    if len(shorts) > len(slots):
        problems.append(f"{lang}: {len(shorts)} Shorts for {len(slots)} slots a day; the extra ones get no time")
    todo = shorts[:len(slots)]
    for k, slug in enumerate(todo):
        ep = changed.get(slug) or load(slug)
        if not ep or not ep.get(lang):
            continue
        buf, stu = [], []
        for p in PLATFORMS:
            order = routes.get(p, ["buffer"])
            order = [order] if isinstance(order, str) else order        # the methods for this platform, in the order they are tried
            r = order[0]
            if r == "buffer" and p in limits and limits[p] < len(todo):
                # keep Buffer's daily allowance for the first and the last Short, as far apart as the day allows
                keep = sorted({0, len(todo) - 1})[:limits[p]] if limits[p] >= 2 else [len(todo) - 1][:limits[p]]
                r = "buffer" if k in keep else next((x for x in order if x != "buffer"), "studio")
            if p == "youtube" and k >= ac.get("youtube_per_day", len(todo)):
                continue        # test 4 (Dec 13): only the first lesson of the day goes to YouTube
            only = ac.get("only_lessons", {}).get(p)
            if only and (k + 1) not in only:
                continue        # test 10 (Dec 23): a platform that takes only some of the day's lessons, e.g. Morocco TikTok the third
            (buf if r in ("buffer", "meta-api") else stu).append(p)       # meta-api: post_due.py publishes it at its time
        stamp(slug, ep, lang, slots[k], buf, stu)
        own = ac.get("platform_slots", {})        # test 6 (Dec 13): a platform may post at its own time, e.g. Morocco TikTok late in the evening
        for p, times in own.items():
            if k < len(times) and times[k] != slots[k] and p in ep[lang].get("platforms", []):
                h, m = (int(x) for x in times[k].split(":"))
                ep[lang]["at_" + p] = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=zoneinfo.ZoneInfo(ac["zone"])).isoformat(timespec="seconds")
                print(f"{'':8s} {lang}: {p} at {times[k]} {ac['zone'].split('/')[1]} instead")
            else:
                ep[lang].pop("at_" + p, None)
    if long_slug:
        ep = changed.get(long_slug) or load(long_slug)
        if ep and ep.get(lang):
            if not ac.get("long_slot"):
                problems.append(f"{lang}: no long_slot in config.json")
            else:
                ep["kind"] = "long"
                stamp(long_slug, ep, lang, ac["long_slot"], [], ["youtube"])      # a long lesson never goes through Buffer

for p in problems:
    print("NOTE: " + p)
if write:
    for slug, ep in changed.items():
        with open(os.path.join(HERE, "queue", slug + ".json"), "w", encoding="utf-8") as f:
            json.dump(ep, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(f"saved {len(changed)} queue file(s)")
else:
    print("nothing saved (add --write)")
