#!/usr/bin/env python3
"""Build status/dashboard.json: every project, every account, in one file. No model, no secrets needed.

Reads projects.yml and each projects/<name>/project.yml, then each project's existing queue and state files (through
small adapters, so nothing has to move), YouTube's public channel feeds (latest uploads and their views), the last run
of every workflow the projects use, the ElevenLabs budget and usage log, and each project's state/runs.jsonl.
It also reads how many views the newest videos of every account got (YouTube's public lists of Shorts and long videos,
TikTok's public page, Instagram's own media list), so the dashboard can say what a new video gets and notice videos
that went out and were shown to almost nobody.

    python hub/build_status.py            write status/dashboard.json
    python hub/build_status.py --print    also print a short summary

Runs in GitHub Actions every 30 minutes (.github/workflows/hub-status.yml). The dashboard page reads the JSON from
GitHub Pages / raw.githubusercontent.com, so "live" means up to about 30 minutes old.
"""
import datetime as dt
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "status", "dashboard.json")
NOW = dt.datetime.now(dt.timezone.utc)
REPO = os.environ.get("GITHUB_REPOSITORY", "Falak-Labs/test")
PLATFORMS = ("youtube", "instagram", "tiktok")
SENT = {"sent", "published"}
WAITING = {"scheduled", "publishing", "pending", "queued"}
# YouTube keeps ready-made lists of every channel; their ids are the channel's id with "UC" replaced. Each list has a
# public feed with the views of 15 videos: the newest Shorts and long videos, and the most viewed of each.
YT_LISTS = {"shorts": ("UUSH", "UUPS"), "long": ("UULF", "UULP")}
# How long a new video gets before its views are compared with the ones before it (TikTok shows a video to its
# first viewers within the hour, YouTube and Instagram take a day), and how far back "new" reaches.
SETTLED_HOURS = {"tiktok": 3, "instagram": 24, "youtube": 24}
REACH_DAYS = 14
# The day's count of videos that went out and were hardly shown: this old, with fewer views than this.
UNSEEN_AFTER_HOURS, UNSEEN_VIEWS = 3, 10
# Buffer sends only so many posts on one channel in any 24 hours and refuses the rest at their time ("The daily posting
# limit for this channel has been reached!"). These are Buffer's own numbers for its free plan
# (https://support.buffer.com/article/646-daily-posting-limits, read Dec 15 2026: that day YouTube went from 2 to 1),
# and that page says they may change. A project on another plan names its own in its project.yml:
# buffer_daily_limit: {youtube: 15}.
BUFFER_DAILY_LIMIT = {"youtube": 1, "tiktok": 15, "instagram": 50}
# Buffer counts from the minute a post really went out, a few minutes after its time at most. So a post whose time is
# this long after an earlier one's is clear of it (seen Dec 14 2026: sent 24 h 8 min after the one before).
BUFFER_DAY = dt.timedelta(hours=24, minutes=5)
# The pace that every account is asked to keep is in projects.yml (hub: pace, in posts a day). It is counted over an
# account's last 48 hours, on the platform's own list of what is out: two days of posts whatever the hour and the time
# zone, so one slow morning does not flip it. One post short in those hours is not said: a post that goes out a minute
# later than the one two days before it leaves the window first, and a poster that takes a turn every 8 hours and a
# bit (Build-It's Instagram) sends 5 reels in some 48 hours.
PACE_HOURS = 48
PACE_SHORT_OK = 1
# YouTube's feed of a list holds this many videos (Instagram is asked for IG_MEDIA_LIMIT posts): a list that is full
# may have left out older posts of those 48 hours, and then the count is "at least".
YT_FEED_LIMIT = 15


# ---------------------------------------------------------------- helpers

def load_yaml(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def load_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def parse_time(v):
    """ISO time (with Z, offset or none = UTC) -> aware datetime, or None."""
    if not v:
        return None
    if isinstance(v, dt.datetime):
        return v if v.tzinfo else v.replace(tzinfo=dt.timezone.utc)
    if isinstance(v, dt.date):
        return dt.datetime.combine(v, dt.time(0), dt.timezone.utc)
    s = str(v).strip().replace("Z", "+00:00")
    s = re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", s)            # Meta writes +0000
    if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d\+00:00", s):
        s = s.replace("+00:00", ":00+00:00")
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def iso(t):
    return t.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z") if t else None


_ERR_FIELD = r"""['"]%s['"]\s*:\s*(?:'((?:[^'\\]|\\.)*)|"((?:[^"\\]|\\.)*))"""


def error_parts(text):
    """(message, detail) of a poster's saved error. Buffer's errors are saved as a Python dict in text form, often cut
    off in the middle: {'message': '...', 'rawError': '...'. Anything else comes back whole as the message."""
    s = str(text or "").strip()
    found = {}
    for key in ("message", "rawError"):
        m = re.search(_ERR_FIELD % key, s, re.S)
        if m:
            v = m.group(1) if m.group(1) is not None else m.group(2)
            found[key] = re.sub(r"\\(.)", r"\1", v).strip()
    if not found.get("message"):
        return s, ""
    return found["message"], found.get("rawError", "")


def first_sentence(text, limit=90):
    """The first sentence of an error message: the part that is the same for every post with that error."""
    m = re.match(r"(.+?[.!?])(\s|$)", text, re.S)
    return (m.group(1) if m else text)[:limit]


_TIME_IN_TEXT = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:?\d{2})?")


def earlier_refusal(t):
    """(reason, when) of a try that a requeue left behind in a state target, or None. Build-It's requeue replaces a
    refused Buffer post by {previous_id, previous_error: "<reason> (Buffer, due <time>)", reset}: the post is
    waiting again, but the refusal happened and stays a failure of the time it was due."""
    text = t.get("previous_error")
    if not text:
        return None
    text = str(text).strip()
    m = _TIME_IN_TEXT.search(text)
    when = parse_time(t.get("previous_dueAt") or t.get("previous_due")) or (parse_time(m.group(0)) if m else None)
    return re.sub(r"\s*\([^()]*\)\s*$", "", text) or text, when


_REASONS = {}


def table_reasons(path):
    """{(slug, target): reason} from a poster's status table (Build-It's state/status.md, which scripts/status.py
    writes at each look at Buffer: | Episode | Target | Status | Error | When / link |). When Buffer refuses a post at
    its time, that table is the only place that keeps Buffer's reason: the state file gets the status alone."""
    full = os.path.join(ROOT, path)
    if full not in _REASONS:
        rows = {}
        try:
            with open(full, encoding="utf-8") as fh:
                for line in fh:
                    cells = [c.strip() for c in line.strip().strip("|").split("|")]
                    reason = " | ".join(cells[3:-1]).strip() if len(cells) >= 5 else ""
                    if reason:                       # asked for only when the state file says the post failed
                        rows[(cells[0], cells[1])] = reason
        except OSError:                              # no table (yet): the failures stay without a reason
            pass
        _REASONS[full] = rows
    return _REASONS[full]


def http_get(url, headers=None, timeout=20):
    try:
        import requests
        r = requests.get(url, headers=headers or {}, timeout=timeout)
        return r.status_code, r.text
    except Exception as e:                       # network is best effort: the dashboard still builds without it
        return 0, str(e)[:200]


# ---------------------------------------------------------------- per-post events from state and queue files

def events_from_state(src):
    """Yield (slug, lang, platform, event) from state files. event = {status, at, link, error}."""
    fmt = src.get("format")
    for path in sorted(glob.glob(os.path.join(ROOT, src["glob"]))):
        slug = os.path.splitext(os.path.basename(path))[0]
        j = load_json(path)
        if not isinstance(j, dict):                # a list or a bare value is some other tool's file, not a post's
            continue
        if fmt == "targets-json":
            reasons = table_reasons(src["reasons"]) if src.get("reasons") else {}
            for key, t in (j.get("targets") or {}).items():
                if "." not in key or not isinstance(t, dict):
                    continue
                lang, platform = key.split(".", 1)
                before = earlier_refusal(t)
                if before:                         # first the refused try, then the target as it stands now
                    yield slug, lang, platform, {
                        "status": "error", "at": before[1], "link": None, "error": before[0],
                        "via": t.get("via") or "buffer", "tried": before[1], "requeued": True,
                        "raw": "error", "id": None, "sent": None}
                status = t.get("status") or ("error" if t.get("error") or t.get("lastError") else
                                             "publishing" if t.get("container") else "")
                when = t.get("sentAt") or t.get("planned") or t.get("dueAt") or t.get("at") or t.get("triedAt") \
                    or t.get("created")
                # when a failure happened: the poster's own try, else the time Buffer was to publish (a post handed
                # over a day ahead fails at its time, not when it was handed over), else the handover
                due = parse_time(t.get("dueAt") or t.get("planned"))
                tried = parse_time(t.get("triedAt") or t.get("at")) or (due if due and due <= NOW else None) \
                    or parse_time(t.get("created"))
                yield slug, lang, platform, {
                    "status": status, "at": parse_time(when), "link": t.get("link"),
                    # the poster's own words, else what its status table kept for a post refused at its time
                    "error": t.get("error") or t.get("lastError")
                    or (reasons.get((slug, key)) if status == "error" else None),
                    "via": t.get("via") or "buffer", "tried": tried,
                    # the file's own words, for posters that decide by them (count_backlog)
                    "raw": t.get("status"), "id": t.get("id"), "sent": parse_time(t.get("sentAt"))}
        elif fmt == "lang-json":                 # scary/ig_state: {lang: {container, media_id, link, published, error}}
            for lang, t in j.items():
                if not isinstance(t, dict):
                    continue
                status = "sent" if t.get("published") else "error" if t.get("error") else "publishing"
                yield slug, lang, src.get("platform", "instagram"), {
                    "status": status, "at": parse_time(t.get("published")), "link": t.get("link"),
                    "error": t.get("error"), "via": "meta-api", "tried": None}


def fixed_time(ep, platform, lang):
    """A post file's own time for one platform, by the poster's rule (scripts/post.py fixed_time): the language
    block's at: wins over the episode's, and each is one time or {default: ..., <platform>: ...}. None if neither."""
    block = ep.get(lang)
    for at in (block.get("at") if isinstance(block, dict) else None, ep.get("at")):
        if isinstance(at, dict):
            at = at.get(platform) or at.get("default")
        if at:
            return parse_time(at)
    return None


def queue_items(src, langs):
    """Yield (slug, lang, platform, at, held, how) for every queued post. how is "direct" when the project's own
    poster sends this one straight to the platform, so that no handover to Buffer will ever show in a state file;
    "trial" for an Instagram Trial Reel (the entry says "ig_trial"); else ""."""
    fmt = src.get("format")
    for path in sorted(glob.glob(os.path.join(ROOT, src["glob"]))):
        slug = os.path.splitext(os.path.basename(path))[0]
        if fmt == "posts-yml":
            try:
                ep = load_yaml(path)
            except yaml.YAMLError:
                continue
            if not isinstance(ep, dict):
                continue
            hold = set(ep.get("hold") or [])
            for lang in langs:
                d = ep.get(lang)
                if not isinstance(d, dict):
                    continue
                for platform in PLATFORMS:
                    t = fixed_time(ep, platform, lang) or parse_time(ep.get("date"))
                    yield slug, lang, platform, t, f"{lang}.{platform}" in hold or platform in hold, ""
        elif fmt in ("json-queue", "hub-queue"):
            try:
                j = load_yaml(path) if path.endswith((".yml", ".yaml")) else load_json(path)
            except yaml.YAMLError:
                continue
            if not isinstance(j, dict):
                continue
            slug = j.get("slug") or j.get("id") or slug
            for lang in langs:
                d = j.get(lang)
                if not isinstance(d, dict):
                    continue
                at = d.get("at")
                # platforms is the item's list for Buffer: an empty one means nothing goes through Buffer
                # (yallah/post_due.py), only a missing one means the usual two
                listed = d.get("platforms")
                platforms = list(listed) if isinstance(listed, (list, tuple)) else ["instagram", "tiktok"]
                # The Dark Told Me's reels go straight to Instagram (scary/ig_post.py): such an item says
                # "ig_direct": true and leaves Instagram out of that list
                direct = bool(d.get("ig_direct"))
                if direct and "instagram" not in platforms:
                    platforms.append("instagram")
                for platform in platforms:
                    own = direct and platform == "instagram"
                    # a platform may keep a time of its own, at_<platform> (post_due.py) or at: {<platform>: ...};
                    # the direct poster reads the item's at: only
                    t = at if own else d.get("at_" + platform) or (at.get(platform) if isinstance(at, dict) else at)
                    how = "direct" if own else "trial" if d.get("ig_trial") and platform == "instagram" else ""
                    yield slug, lang, platform, parse_time(t), platform in (d.get("hold") or []), how


_REPO_FILES = {}


def repo_files(top):
    """Every file under one top folder of this commit, or None when git cannot say. The hub job's checkout is sparse:
    a video is in the commit without being on disk, so "does the file exist" is asked of the commit."""
    if top not in _REPO_FILES:
        try:
            r = subprocess.run(["git", "-C", ROOT, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", top],
                               capture_output=True, text=True, timeout=60)
            _REPO_FILES[top] = set(filter(None, r.stdout.split("\0"))) if r.returncode == 0 else None
        except (OSError, subprocess.SubprocessError):
            _REPO_FILES[top] = None
    return _REPO_FILES[top]


def in_repo(path):
    """True if the file is on disk or in this commit. Unknown (git cannot say) counts as there."""
    if not path:
        return False
    path = str(path).lstrip("/")
    if os.path.exists(os.path.join(ROOT, path)):
        return True
    files = repo_files(path.split("/", 1)[0])
    return files is None or path in files


def enqueue(acc, t, slug, via):
    """One more post waiting on this account."""
    acc["waiting"] += 1
    acc.setdefault("queue_times", []).append((t, slug, via))
    if not acc["next_post"] or t < parse_time(acc["next_post"]["at"]):
        acc["next_post"] = {"slug": slug, "at": iso(t), "via": via}


def note_failure(acc, slug, ev, when):
    """One failed post on the account, if it failed in the last 24 hours: the count, the reason, the newest error."""
    if not when or NOW - when > dt.timedelta(hours=24):
        return
    acc["failed_24h"] += 1
    if ev.get("requeued"):                         # refused, and already given a new time by its project
        acc["requeued_24h"] = acc.get("requeued_24h", 0) + 1
    msg, detail = error_parts(ev.get("error"))
    if not acc["last_error"] or when >= parse_time(acc["last_error"]["at"]):
        acc["last_error"] = {"slug": slug, "at": iso(when), "error": msg[:200]}
        if detail:                                 # the platform's own words, where the poster kept them
            acc["last_error"]["detail"] = detail[:300]
        if ev.get("requeued"):
            acc["last_error"]["requeued"] = True
    why = first_sentence(msg) or "no reason recorded"
    acc.setdefault("fail_reasons", {})
    acc["fail_reasons"][why] = acc["fail_reasons"].get(why, 0) + 1


def buffer_forecast(out, waiting, limit):
    """Which waiting posts Buffer will refuse for its daily limit, by Buffer's own rule: a post goes out only while
    fewer than `limit` posts went out on that channel in the 24 hours before it, and a refused post does not count.
    out and waiting are lists of (time, slug). Returns (refused, most): refused = one row for every waiting post that
    will not go out, with the post that takes its place; most = the largest number of posts in any 24 hours."""
    done, refused, most = sorted(out), [], 0
    for t, slug in sorted(waiting):
        inside = [o for o in done if dt.timedelta(0) <= t - o[0] < BUFFER_DAY]
        if len(inside) >= limit:
            refused.append({"slug": slug, "at": iso(t), "after": inside[-1][1], "after_at": iso(inside[-1][0])})
            continue
        done.append((t, slug))
        done.sort()
        most = max(most, len(inside) + 1)
    return refused, most


def refusal_words(r):
    """One row of buffer_forecast for a warning: the post, its time, and how long after which post it comes."""
    gap = (parse_time(r["at"]) - parse_time(r["after_at"])).total_seconds() / 60
    after = f"{gap:.0f} min" if gap < 60 else f"{gap / 60:.0f} h"
    return f"{r['slug']} (due {parse_time(r['at']):%b %-d %H:%M} UTC, {after} after {r['after']})"


def note_buffer_limit(acc, limit):
    """Put the forecast on an account whose posts go through Buffer: its limit, the fullest 24 hours ahead, and the
    posts that will be refused if nothing changes."""
    out, waiting = acc.pop("buffer_out", []), acc.pop("buffer_wait", [])
    if not waiting or not limit:
        return
    refused, most = buffer_forecast(out, waiting, limit)
    acc["buffer_limit"] = {"per_24h": limit, "fullest_24h": most, "refused": refused}


def note_out(a, kind, times, full=False, since=None):
    """Keep what the platform's own list says is out on an account, for the pace (add_pace): the upload times, and
    from when that list is complete. A list that is `full` (as long as the platform ever makes it) may have left older
    posts out, so it is complete only from its oldest entry; `since` names another start (TikTok's page); with
    neither, the list is the whole account. A time that could not be read is left out."""
    times = [t for t in times if t]
    a.setdefault("out_lists", {})[kind] = (times, min(times, default=None) if full else since)


def settle(acc, proofs):
    """Take the posts that are out already off the waiting list. The state files learn that a post went live only
    at the poster's next status read, so for up to 2 hours a post that is on the account would still show as the
    next one, already late. The platform's own list of what is on the account (proofs: the upload times) settles
    it: a due post with an upload from 15 minutes before its time to 2 hours after it is out."""
    queue, free, out = sorted(acc.get("queue_times") or []), sorted(proofs), 0
    while queue and queue[0][0] <= NOW:
        t = queue[0][0]
        hit = next((v for v in free if -900 <= (v - t).total_seconds() <= 7200), None)
        if hit is None:
            break                              # due and not there: it stays the next post and shows as late
        free.remove(hit)
        queue.pop(0)
        out += 1
    if out:
        acc["waiting"] -= out
        acc["queue_times"] = queue
        acc["next_post"] = {"slug": queue[0][1], "at": iso(queue[0][0]), "via": queue[0][2]} if queue else None


def backlog_settings(b):
    """The poster's own settings for a backlog platform (a block of the project's config file), or None when that
    poster is switched off or cannot be read; then the platform is counted like any other."""
    path = os.path.join(ROOT, b.get("settings") or "")
    if not b.get("settings") or not os.path.exists(path):
        return None
    try:
        cfg = load_yaml(path)
    except yaml.YAMLError:
        return None
    cfg = cfg.get(b["key"]) if b.get("key") else cfg
    if not isinstance(cfg, dict) or cfg.get("direct") is False:
        return None
    return cfg


def count_backlog(b, cfg, langs, accounts, evs):
    """A platform whose poster takes the oldest post that is not out yet, one per account per gap, whatever time the
    post file names (Build-It's Instagram, scripts/ig.py). Counted by that poster's own rules (ig.py pending and
    last_direct): holds do not apply, a time in the past means due now, and the next post goes out one gap after
    the last one. So the count is the real backlog, not only the posts with a time still ahead.
    turn_minutes in the entry says how often that poster takes a turn where this is not the gap (Build-It's Instagram
    since Dec 15 2026: one reel every 8 hours, but its workflow looks about every 2.5 hours): a post may wait that
    long past its time before it is called late (warnings)."""
    platform = b.get("platform") or "instagram"
    first = int(cfg.get("first_episode") or 0)
    gap = dt.timedelta(minutes=int(cfg.get("gap_minutes") or 120))
    turn = int(b.get("turn_minutes") or 0)         # how often its poster takes a turn, where that is not the gap
    via = b.get("via")
    for lang in langs:
        acc = accounts.get(f"{lang}.{platform}")
        if acc is None:
            continue
        last = max((e["sent"] for (_, l, pf), e in evs.items()
                    if l == lang and pf == platform and e.get("sent") and (not via or e.get("via") == via)),
                   default=None)
        due_now, later = [], []
        for path in sorted(glob.glob(os.path.join(ROOT, b["glob"]))):
            slug = os.path.splitext(os.path.basename(path))[0]
            try:
                ep = load_yaml(path)
            except yaml.YAMLError:
                continue
            if not isinstance(ep, dict):
                continue
            try:
                number = int(ep.get("episode") or 0)
            except (TypeError, ValueError):
                number = 0
            if lang not in ep or number < first:
                continue
            e = evs.get((slug, lang, platform)) or {}
            if e.get("raw") in ("sent", "scheduled", "publishing", "skipped") or e.get("id"):
                # out already, or still with Buffer (the poster never posts it twice), or skipped by hand: ig.py's
                # pending() leaves such a reel out since Dec 25 2026, and removing the entry puts it back
                continue
            if not in_repo((ep.get("video") or {}).get(lang) if isinstance(ep.get("video"), dict) else None):
                continue
            due = fixed_time(ep, platform, lang) or parse_time(ep.get("date")) or NOW
            (due_now if due <= NOW else later).append((due, slug))
        if not due_now and not later:
            continue
        due, slug = min(due_now) if due_now else min(later)
        if last:
            at = max(last + gap, due)          # the account's next turn; in the past = the poster is late
        else:
            at = NOW if due_now else due       # never posted this way yet: the first one goes at the next run
        acc["waiting"] += len(due_now) + len(later)
        acc["backlog"] = {"due_now": len(due_now), "later": len(later), "gap_minutes": int(gap.total_seconds() // 60),
                          "last": iso(last), "next": iso(at), **({"turn_minutes": turn} if turn else {})}
        if not acc["next_post"] or at < parse_time(acc["next_post"]["at"]):
            acc["next_post"] = {"slug": slug, "at": iso(at), "via": via or "queue"}


# ---------------------------------------------------------------- YouTube public data (no sign-in, no key)

def youtube_feed(channel_id=None, playlist=None):
    """Latest uploads from YouTube's public feed: [{title, link, published, views}]. None if unreachable.
    With `playlist`, the same for one of the channel's ready-made lists (YT_LISTS)."""
    query = f"playlist_id={playlist}" if playlist else f"channel_id={channel_id}"
    code, text = http_get(f"https://www.youtube.com/feeds/videos.xml?{query}")
    if code != 200:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/",
          "yt": "http://www.youtube.com/xml/schemas/2015"}
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        return None
    out = []
    for e in root.findall("a:entry", ns):
        stats = e.find("m:group/m:community/m:statistics", ns)
        link = e.find("a:link", ns)
        out.append({"id": e.findtext("yt:videoId", None, ns), "title": (e.findtext("a:title", "", ns) or "").strip(),
                    "link": link.get("href") if link is not None else None,
                    "published": e.findtext("a:published", None, ns),
                    "views": int(stats.get("views")) if stats is not None and stats.get("views") else None})
    return out


# What can hide a count on a channel page from the reader below: data written in hex codes (a quote is \x22), and
# around the words the marks for the reading direction and the spaces that are not the plain one, as characters or
# spelled \uXXXX. The reader looks at the page as it came first, and then with these taken away (page_forms).
# Whether YouTube writes a count in one of these ways was not known when this was written (Dec 17 2026).
# What was seen that day, in the page notes of the first build that had them, on all six channels: the page names
# the count only in a label for screen readers, beside the number of videos ("76 subscribers, 218 videos"), and the
# word "subscriber" stands nowhere else on it. So a label that starts with a count is read (label_count). A count of
# a thousand or more was not seen yet: it is read with K, M or B and with the word thousand, million or billion.
YT_LABEL = re.compile(r'"accessibilityLabel":"([0-9][0-9.,]*) ?(K|M|B|thousand|million|billion)? subscribers?[,"]')
YT_WORDS = {"thousand": "K", "million": "M", "billion": "B"}
YT_MARKS = "\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"
YT_SPACES = "\u00a0\u2009\u202f"
YT_SPELLED = re.compile(r"\\u(%s)" % "|".join(f"{ord(c):04x}" for c in YT_MARKS + YT_SPACES), re.I)
YT_PLAIN = {**{ord(c): None for c in YT_MARKS}, **{ord(c): " " for c in YT_SPACES}}
YT_PARTS = ("ytInitialData", "pageHeaderViewModel", "c4TabbedHeaderRenderer", "metadataRows", "consent.youtube.com",
            "unusual traffic")                     # what a channel page, a consent page and a refusal are known by
YT_NEAR, YT_BEFORE, YT_AFTER, YT_HEAD = 6, 40, 60, 240   # places of the word in the log, and the text around them
_YT_PAGE = {}                                      # channel id -> a word on its page, for the build's log only


def unhex(text):
    """The text with its hex codes (a backslash, an x and two digits) written out as the characters they stand
    for."""
    return re.sub(r"\\x([0-9a-fA-F]{2})", lambda m: chr(int(m.group(1), 16)), text)


def unmark(text):
    """The text without the marks for the reading direction and with plain spaces, however they were written."""
    return YT_SPELLED.sub(lambda m: chr(int(m.group(1), 16)), text).translate(YT_PLAIN)


def page_forms(text):
    """(what was taken away, the text): the page as it came; then without the hidden marks and with plain spaces;
    then, when its data is written in hex codes, with the codes written out; then that without the marks. A step
    that changes nothing is left out. So a count is found in the first form that shows it, and the note for the
    log names only what had to go."""
    yield [], text
    plain = unmark(text)
    if plain != text:
        yield ["hidden marks or spaces"], plain
    if "\\x22" in text:
        text = unhex(text)
        yield ["hex codes"], text
        plain = unmark(text)
        if plain != text:
            yield ["hex codes", "hidden marks or spaces"], plain


def label_count(page):
    """The count that a page names in its labels for screen readers, or None: when it has no such label, and when
    its labels do not all name one count (a page that lists other channels too, or a number that cannot be read),
    because nothing says which of them is this channel's."""
    found = {parse_count(number + YT_WORDS.get(unit, unit)) for number, unit in YT_LABEL.findall(page)}
    return found.pop() if len(found) == 1 else None


def page_hint(text):
    """A word for the build's log on a channel page that gave no count: how often it holds the word "subscriber",
    which of the parts that a page is known by it has, up to six different places of the word (of its first 400;
    those with a number just before the word come first) and what follows the first "metadataRows", where a
    channel's line of numbers stands. Each piece is written as JSON, so a character that the eye does not see shows
    as its \\uXXXX. So the next change of YouTube's page can be read from the log. Page text stays out of the
    numbers file."""
    coded = "\\x22" in text
    if coded:
        text = unhex(text)
    spots = [m.start() for m in re.finditer("subscriber", text, re.I)]
    near = []
    for i in spots[:400]:
        piece = (text[max(0, i - YT_BEFORE):i], text[i:i + YT_AFTER])
        if piece not in near:
            near.append(piece)
    near.sort(key=lambda piece: not re.search(r"\d\D{0,12}$", piece[0]))
    parts = [w for w in YT_PARTS if w in text] + (["hex codes"] if coded else [])
    said = [f'"subscriber" {len(spots)} time{"" if len(spots) == 1 else "s"}', "parts: " + (", ".join(parts) or "none")]
    if near:
        said.append("near the word: " + " | ".join(json.dumps(before + after) for before, after in near[:YT_NEAR]))
    at = text.find("metadataRows")
    if at >= 0:
        said.append("after metadataRows: " + json.dumps(text[at:at + YT_HEAD]))
    return "; ".join(said)


def youtube_subscribers(channel_id):
    """(count, None) from the channel's public page, or (None, why) when the page gave no count.
    YouTube does not give the count on every read: in four builds of Dec 15 2026, three, four, one and three of
    the six channels came back without one, a different set each time. So the caller keeps the last good reading
    (keep_subscribers), and the reason goes into the numbers file instead of being lost. From Dec 16 2026, about
    15:40 UTC, no read of any of the six channels gave a count for more than a day: the page named it only in a
    label for screen readers (label_count), which is read when the three older forms find nothing. The page is also
    read with what may hide a count taken away (page_forms). A page that still gives none is described in the
    build's log (page_hint), and so is a count that was found in a label or only with something taken away."""
    _YT_PAGE.pop(channel_id, None)
    code, text = http_get(f"https://www.youtube.com/channel/{channel_id}",
                          headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en;q=0.9"})
    if code != 200:
        return None, f"HTTP {code}" if code else "no answer"
    for away, page in page_forms(text):
        m = re.search(r'"subscriberCountText":\{.{0,300}?"simpleText":"([^"]+)"', page, re.S) or \
            re.search(r'"content":"([0-9.,KMB]+ subscribers?)"', page) or \
            re.search(r'"([0-9.,]+[KMB]? subscribers?)"', page)
        count, label = parse_count(m.group(1)) if m else None, False
        if count is None:
            count, label = label_count(page), True
        if count is not None:
            said = ["is in a label for screen readers"] if label else []
            if away:
                said.append("stood behind " + " and ".join(away))
            if said:
                _YT_PAGE[channel_id] = "the count " + " and ".join(said)
            return count, None
    _YT_PAGE[channel_id] = page_hint(text)
    title = re.search(r"<title[^>]*>(.*?)</title>", text, re.S)
    words = " ".join(title.group(1).split())[:60] if title else ""
    return None, f"no count on the page ({len(text) // 1000} KB, title: {words or 'none'})"


def parse_count(text):
    """'69 subscribers' -> 69, '1,234 subscribers' -> 1234, '1.2K subscribers' -> 1200. None if it is not a count."""
    m = re.match(r"\s*([\d.,]+)\s*([KMB]?)", str(text).replace("\u00a0", " "))
    if not m:
        return None
    num, unit = m.group(1), m.group(2)
    try:
        if unit:
            return int(round(float(num.replace(",", "")) * {"K": 1e3, "M": 1e6, "B": 1e9}[unit]))
        return int(re.sub(r"[.,]", "", num))
    except ValueError:
        return None


# ---------------------------------------------------------------- Instagram numbers from Meta (needs IG_ACCOUNTS)

IG_MEDIA_LIMIT = 12                                # how many of an account's newest posts are read
# How a reel was watched, in Meta's own names, asked for in a call of its own (see instagram_stats). The first list is
# tried first; the second leaves out what Meta still marks as "in development", for an account that is refused it.
IG_WATCHED = (("saves", "saved"), ("shares", "shares"), ("watch_avg", "ig_reels_avg_watch_time"),
              ("skip_rate", "reels_skip_rate"))
IG_WATCHED_SURE = IG_WATCHED[:3]
# Instagram's AI label. Since Dec 2 2026 Instagram does not recommend a reel with a realistic AI voice or AI-made
# pictures that carries no label, and a profile that keeps posting them loses recommendations for all its content.
# Our posters declare the label on every reel since the time below (PR 122); Meta says which posts carry it
# (is_ai_generated, readable since June 2026). A reel posted after that time without it gets a warning line.
IG_LABEL_SINCE = "2026-12-24T20:46:00+00:00"
IG_LABEL_PAGES = 10                                # an account's whole list is read, 100 posts a call
IG_LABEL_LIST = 40                                 # how many posts each of the two lists names at most


def instagram_recent(media):
    """An account's listed posts as the numbers file shows them. How a reel was watched (IG_WATCHED: saves, shares,
    watch_avg as Meta gives the average watch time, skip_rate) is there only where Meta gave it, so a reader can tell
    "not given" from zero."""
    return [{"at": iso(parse_time(m["at"])), "link": m.get("link"), "views": m.get("views"), "reach": m.get("reach"),
             "likes": m.get("likes"), "comments": m.get("comments"), "title": m.get("title") or "",
             **{key: m[key] for key, _ in IG_WATCHED if m.get(key) is not None},
             **({"ai_label": m["ai_label"]} if isinstance(m.get("ai_label"), bool) else {})}
            for m in media]


def instagram_labels(read, by_id):
    """Which of an account's posts carry Instagram's AI label. `read(**params)` asks Meta for one page of the account's
    posts. Returns the account's count, the posts from before IG_LABEL_SINCE that carry the label now (put on by hand
    in the app, or by Instagram) and the posts since then that went out without it, both newest first; and it writes
    ai_label into the listed posts (by_id: Meta's id -> the post's row) that Meta told it for."""
    since, posts, after = parse_time(IG_LABEL_SINCE), [], None
    for _ in range(IG_LABEL_PAGES):
        page = read(fields="id,timestamp,permalink,is_ai_generated", limit=100, **({"after": after} if after else {}))
        posts += page.get("data") or []
        paging = page.get("paging") or {}
        after = (paging.get("cursors") or {}).get("after")
        if not after or not paging.get("next"):
            break
    out = {"posts": len(posts), "with_label": 0, "without_label": 0, "not_told": 0, "since": iso(since),
           "old_with_label": [], "new_without_label": []}
    for m in posts:
        raw, at = m.get("is_ai_generated"), parse_time(m.get("timestamp"))
        told = raw if isinstance(raw, bool) else {"true": True, "false": False}.get(str(raw).lower())
        if told is None:
            out["not_told"] += 1
            continue
        out["with_label" if told else "without_label"] += 1
        if str(m.get("id")) in by_id:
            by_id[str(m.get("id"))]["ai_label"] = told
        name = "old_with_label" if told and at and at < since else \
            "new_without_label" if not told and at and at >= since else None
        if name and len(out[name]) < IG_LABEL_LIST:
            out[name].append({"at": iso(at), "link": m.get("permalink")})
    return out


def instagram_stats(handles):
    """Per handle: followers, number of posts, today's publishing quota and the latest posts with their links.
    Only when the secret IG_ACCOUNTS is in the environment (GitHub Actions) and scripts/ig_secret.py exists.
    The token is never printed; error texts come back masked."""
    if not os.environ.get("IG_ACCOUNTS"):
        return {}
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    try:
        import ig_secret
    except ImportError:
        return {}
    creds = ig_secret.load()
    if not creds.any_token():
        return {}
    ids = ig_secret.resolve_ids(creds, handles, save=False)
    out = {}
    for h in handles:
        i = ids.get(h.lower())
        if not i:
            out[h.lower()] = {"error": "account id not found"}
            continue
        tok, row = creds.token_for(h), {}
        try:
            a = ig_secret.graph(creds, "GET", i, token=tok, fields="followers_count,media_count")
            row["followers"], row["media_count"] = a.get("followers_count"), a.get("media_count")
        except RuntimeError as e:
            row["error"] = str(e)[:160]
        try:
            q = ig_secret.graph(creds, "GET", f"{i}/content_publishing_limit", token=tok, fields="quota_usage,config")
            q = (q.get("data") or [{}])[0]
            row["quota_used"], row["quota_total"] = q.get("quota_usage"), (q.get("config") or {}).get("quota_total")
        except RuntimeError as e:
            row.setdefault("error", str(e)[:160])
        base = "id,permalink,timestamp,media_product_type,like_count,comments_count"
        media, by_id = None, {}
        # views need insights and the title is the caption: fall back without the caption, then without both
        for fields in (base + ",caption,insights.metric(views,reach)", base + ",insights.metric(views,reach)", base):
            try:
                media = ig_secret.graph(creds, "GET", f"{i}/media", token=tok, fields=fields,
                                        limit=IG_MEDIA_LIMIT).get("data", [])
                break
            except RuntimeError as e:
                row["media_note"] = str(e)[:160]
        if media is not None:
            row["media"] = []
            for m in media:
                ins = {d.get("name"): (d.get("values") or [{}])[0].get("value")
                       for d in ((m.get("insights") or {}).get("data") or [])}
                row["media"].append({"link": m.get("permalink"), "at": m.get("timestamp"), "kind": m.get("media_product_type"),
                                     "likes": m.get("like_count"), "comments": m.get("comments_count"),
                                     "views": ins.get("views"), "reach": ins.get("reach"),
                                     "title": " ".join(str(m.get("caption") or "").split())[:80]})
                if m.get("id") is not None:
                    by_id[str(m["id"])] = row["media"][-1]
            # How each reel was watched (saves, shares, average watch time, the share that skipped in the first 3
            # seconds). Asked for apart from the list above, and only when that list came with its views: a metric
            # that Meta refuses here can then never cost the views, the reach or the proof that a due post went out.
            if any(m.get("views") is not None for m in row["media"]):
                for wanted in (IG_WATCHED, IG_WATCHED_SURE):
                    try:
                        more = ig_secret.graph(creds, "GET", f"{i}/media", token=tok, limit=IG_MEDIA_LIMIT,
                                               fields="id,insights.metric(" + ",".join(n for _, n in wanted) + ")"
                                               ).get("data", [])
                    except RuntimeError as e:
                        row["watched_note"] = str(e)[:160]
                        continue
                    for m in more:
                        ins = {d.get("name"): (d.get("values") or [{}])[0].get("value")
                               for d in ((m.get("insights") or {}).get("data") or [])}
                        post = by_id.get(str(m.get("id")))
                        if post is None:
                            continue
                        for key, name in wanted:
                            if isinstance(ins.get(name), (int, float)):
                                post[key] = ins[name]
                    break                          # a note left by the first try says why the short list was used
        # Which posts carry Instagram's AI label: the whole account, in calls of their own like the watch numbers,
        # so that a refusal here can never cost the views or the proof that a due post went out.
        try:
            row["ai_labels"] = instagram_labels(
                lambda **kw: ig_secret.graph(creds, "GET", f"{i}/media", token=tok, **kw), by_id)
        except RuntimeError as e:
            row["ai_note"] = str(e)[:160]
        out[h.lower()] = row
    return out


# ---------------------------------------------------------------- views (is anybody seeing the videos)

def video_row(at, views, link=None, title=None):
    """One video as the dashboard keeps it."""
    t = parse_time(at)
    return {"at": iso(t) if t else None, "views": views, "link": link, "title": " ".join(str(title or "").split())[:80]}


def reach_row(kind, videos, settled_hours, top=None):
    """How far one kind of video gets on one account, from the platform's own list of its newest videos
    ([{at, views, link, title}]). `top` is the platform's list of the most viewed ones, where it has one.

    typical: the median views of the newest videos (up to 10) that had `settled_hours` to be seen and are not older
    than REACH_DAYS. A video that is too new says nothing yet, and a pinned old hit is not what a new video gets.
    drop: set when the 3 newest of those all stayed at a tenth (or 5 views) of the 4 to 5 before them, which had at
    least 30. That is a video that went out and was shown to almost nobody."""
    seen = []
    for v in videos or []:
        t = parse_time(v.get("at"))
        if t and isinstance(v.get("views"), int):
            seen.append((t, v))
    seen.sort(key=lambda x: x[0], reverse=True)
    old = [(t, v) for t, v in seen if dt.timedelta(hours=settled_hours) <= NOW - t <= dt.timedelta(days=REACH_DAYS)][:10]
    best = max([v for _, v in seen] + [v for v in top or [] if isinstance(v.get("views"), int)],
               key=lambda v: v["views"], default=None)
    if not seen and not best:
        return None
    row = {"kind": kind, "listed": len(seen), "videos": len(old), "typical": None,
           "views": [v["views"] for _, v in old], "best": best}
    if len(old) >= 3:
        row["typical"] = int(statistics.median(row["views"]))
    tops = [v["views"] for v in top or [] if isinstance(v.get("views"), int)]
    if len(tops) >= 3:
        row["top_typical"] = int(statistics.median(tops))
    new, before = old[:3], old[3:8]
    if len(new) == 3 and len(before) >= 4:
        usual = statistics.median(v["views"] for _, v in before)
        got = [v["views"] for _, v in new]
        if usual >= 30 and max(got) <= max(5, usual / 10):
            ages = [int((NOW - t).total_seconds() // 3600) for t, _ in new]
            row["drop"] = {"views": [min(got), max(got)], "hours": [min(ages), max(ages)],
                           "before": int(usual), "videos_before": len(before)}
    return row


def add_reach(a, row):
    if row:
        a.setdefault("reach", []).append(row)


def views_summary(projects):
    """Posted is not seen. From the platforms' own lists of each account's newest videos:
      videos_24h, views_24h   the videos of the last 24 hours that have a view count, and their views so far
      top4_views_24h          how many of those views the 4 most viewed took
      settled_24h, unseen_24h how many of them are at least UNSEEN_AFTER_HOURS old, and how many of those have
                              fewer than UNSEEN_VIEWS views (they went out and were shown to almost nobody)
      top                     the 5 most viewed videos of the last REACH_DAYS, so the page can say what worked
    A platform lists 8 to 15 videos per account, so an account that posts more than that in a day is counted short.
    A switched-off project is left out. None when no platform gave a view count."""
    vids, listed = [], set()
    for p in projects:
        if not p.get("enabled", True):
            continue
        for a in p["accounts"]:
            if a["platform"] == "youtube" and any(a.get(k) for k in YT_LISTS):
                lists = [(k, a[k].get("recent")) for k in YT_LISTS if a.get(k)]     # Shorts and long videos apart
            else:
                lists = [(None, a.get("recent"))]       # TikTok, Instagram, or only the channel's plain feed
            for kind, lst in lists:
                for v in lst or []:
                    t = parse_time(v.get("at"))
                    key = (a["platform"], v.get("link") or id(v))
                    if not t or t > NOW or not isinstance(v.get("views"), int) or key in listed:
                        continue
                    listed.add(key)
                    vids.append((t, v, p, a, kind))
    if not vids:
        return None
    day = sorted(((v["views"], NOW - t) for t, v, *_ in vids if NOW - t <= dt.timedelta(hours=24)),
                 key=lambda x: -x[0])
    settled = [views for views, age in day if age >= dt.timedelta(hours=UNSEEN_AFTER_HOURS)]
    recent = sorted((x for x in vids if NOW - x[0] <= dt.timedelta(days=REACH_DAYS)),
                    key=lambda x: (-x[1]["views"], x[0]))[:5]
    return {"videos_24h": len(day), "views_24h": sum(views for views, _ in day),
            "top4_views_24h": sum(views for views, _ in day[:4]),
            "settled_24h": len(settled), "unseen_24h": sum(1 for views in settled if views < UNSEEN_VIEWS),
            "top": [{"project": p.get("title") or p.get("name"), "platform": a["platform"], "lang": a.get("lang"),
                     "kind": kind, "at": iso(t), "views": v["views"], "link": v.get("link"),
                     "title": " ".join(str(v.get("title") or "").split())[:80]}
                    for t, v, p, a, kind in recent]}


# ---------------------------------------------------------------- history (one snapshot a day, for growth)

def hub_zone():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("America/Los_Angeles")
    except Exception:
        return dt.timezone.utc


def hub_today():
    return NOW.astimezone(hub_zone()).date().isoformat()


def load_history():
    path = os.path.join(ROOT, "status", "history.json")
    return load_json(path) if os.path.exists(path) else {}


# A channel whose last saved subscriber count is this old gets a warning: the page then shows an old reading.
SUBSCRIBERS_LATE_HOURS = 48
_DAY = re.compile(r"\d{4}-\d\d-\d\d")


def reading_time(when):
    """When a saved reading was made. A reading saved before Dec 15 2026 is known by its day alone: it counts as made
    at the end of that day in the hub's time zone, because the day's last build wrote it."""
    if isinstance(when, str) and _DAY.fullmatch(when):
        try:
            end = dt.datetime.combine(dt.date.fromisoformat(when) + dt.timedelta(days=1), dt.time(0), hub_zone())
        except ValueError:
            return None
        return end.astimezone(dt.timezone.utc)
    return parse_time(when)


def reading_day(when):
    """The day of a saved reading in the hub's time zone, as history names its days."""
    if isinstance(when, str) and _DAY.fullmatch(when):
        return when
    t = parse_time(when)
    return t.astimezone(hub_zone()).date().isoformat() if t else None


def keep_subscribers(projects, hist):
    """A channel whose page gave no subscriber count in this build keeps its newest saved reading, with the time that
    reading was made (subscribers_at) and the mark subscribers_stale, so an old reading is never taken for a fresh
    one. Without it the count fell out of the numbers at random, and the dashboard's audience total jumped by the
    subscribers of whichever channels were not read."""
    today = hub_today()
    days = sorted((d for d in hist if d <= today and isinstance(hist[d], dict)), reverse=True)
    for p in projects:
        for a in p["accounts"]:
            if a["platform"] != "youtube" or a.get("subscribers") is not None or not a.get("subscribers_error"):
                continue                           # read in this build, or never asked (offline, no channel id)
            key = f"{p['name']}.{a['lang']}.{a['platform']}"
            for day in days:
                row = hist[day].get(key)
                n = row.get("subscribers") if isinstance(row, dict) else None
                if isinstance(n, int) and not isinstance(n, bool):
                    a["subscribers"], a["subscribers_at"] = n, row.get("subscribers_at") or day
                    a["subscribers_stale"] = True
                    break


def update_history(projects, credits=None, tiktok=None):
    """status/history.json: {date: {account key: {subs|followers, views}}} in the hub's time zone, 120 days kept.
    The workflow fetches the last copy from the hub-status branch before the build, so the file grows day by day.
    A day keeps the newest reading of each number that a build of that day made: a build that could not read one
    leaves the earlier reading in place, and a reading kept from before (keep_subscribers) is never saved as today's.
    The key "_elevenlabs" keeps the day's first reading of the month's used credits with its time, and the latest.
    The key "_tiktok" keeps the latest good reading of each TikTok account (TikTok does not always answer).
    The key "_alerts" is keep_alerts' own: since when each warning line stands."""
    path = os.path.join(ROOT, "status", "history.json")
    hist = load_history()
    today = hub_today()
    snap = hist.get(today, {})
    kept = {}                                      # one copy of the TikTok readings, carried into today's snapshot
    for day in sorted(hist):
        if isinstance(hist[day], dict) and isinstance(hist[day].get("_tiktok"), dict):
            kept.update(hist[day].pop("_tiktok"))
    kept.update(tiktok or {})
    if kept:
        snap["_tiktok"] = kept
    for p in projects:
        for a in p["accounts"]:
            key = f"{p['name']}.{a['lang']}.{a['platform']}"
            v = {k: a[k] for k in ("subscribers", "followers", "recent_views", "media_count") if a.get(k) is not None}
            if a.get("subscribers_stale"):
                v.pop("subscribers", None)         # kept from an earlier build: the day's own reading stays as it is
            elif "subscribers" in v and a.get("subscribers_at"):
                v["subscribers_at"] = a["subscribers_at"]
            typical = {r["kind"]: r["typical"] for r in a.get("reach") or [] if r.get("typical") is not None}
            if typical:                            # what a new video gets, kept by day to see it move
                v["typical"] = typical
            if v:                                  # added to what an earlier build of the day read, not in its place
                snap[key] = {**(snap[key] if isinstance(snap.get(key), dict) else {}), **v}
    for day, v in hist.items():                    # a first reading without its time cannot give a daily pace
        e = v.get("_elevenlabs") if isinstance(v, dict) else None
        if day != today and isinstance(e, dict) and "first" in e and not e.get("first_at"):
            e["first_time_unknown"] = e.pop("first")
    if credits and isinstance(credits.get("used"), int):
        e = dict(snap.get("_elevenlabs") or {})
        if not e.get("first_at"):                  # the day's first timed reading
            e["first"], e["first_at"] = credits["used"], iso(NOW)
        if credits["used"] < e["first"]:           # the month's counter started again during this day
            e["first"], e["first_at"], e["reset_today"] = 0, iso(NOW), True
        e["used"], e["used_at"] = credits["used"], iso(NOW)
        snap["_elevenlabs"] = e
    if snap:
        hist[today] = snap
    for day in sorted(hist)[:-120]:
        del hist[day]
    days = sorted(d for d in hist if d < today)
    for p in projects:
        for a in p["accounts"]:
            key = f"{p['name']}.{a['lang']}.{a['platform']}"
            metric = "subscribers" if a["platform"] == "youtube" else "followers"
            now_v = a.get(metric)
            if now_v is None:
                continue
            if metric == "subscribers" and a.get("subscribers_stale") and reading_day(a.get("subscribers_at")) != today:
                continue                           # no reading of today: how it moved since then is not known
            for label, back in (("change_1d", 1), ("change_7d", 7)):
                target = (dt.date.fromisoformat(today) - dt.timedelta(days=back)).isoformat()
                older = [d for d in days if d <= target]
                if older and hist[older[-1]].get(key, {}).get(metric) is not None:
                    a[label] = now_v - hist[older[-1]][key][metric]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(hist, fh, ensure_ascii=False, indent=0, sort_keys=True)
    return len(hist)


# ---------------------------------------------------------------- workflows (GitHub Actions)

def workflow_runs(names, deep=()):
    """The newest runs of each workflow, as GitHub lists them. A name in deep is a workflow that only its own run
    starts again: its list is read further back, so the run that waits is still found behind short runs that someone
    started by hand in between. Every other number comes from the newest RUNS_LISTED runs, for all workflows alike."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    hdr = {"Accept": "application/vnd.github+json"}
    if token:
        hdr["Authorization"] = f"Bearer {token}"
    out = {}
    for wf in names:
        n = RUNS_DEEP if wf in deep else RUNS_LISTED
        code, text = http_get(f"https://api.github.com/repos/{REPO}/actions/workflows/{wf}/runs?per_page={n}"
                              "&exclude_pull_requests=true", headers=hdr)
        if code != 200:
            out[wf] = {"error": f"HTTP {code}"}
            continue
        listed = json.loads(text).get("workflow_runs", [])
        every = listed[:RUNS_LISTED]
        runs = [r for r in every if r.get("status") == "completed"]
        row = {"last": None}
        if runs:
            r = runs[0]
            row = {"last": r.get("updated_at"), "conclusion": r.get("conclusion"), "url": r.get("html_url"),
                   "event": r.get("event"), "failures_of_last5": sum(x.get("conclusion") == "failure" for x in runs)}
        if every and every[0].get("status") != "completed":
            # the newest run is still going (some jobs wait for hours between posts): it replaces an older failure
            row["running"] = {"since": every[0].get("run_started_at") or every[0].get("created_at"),
                              "url": every[0].get("html_url")}
        # how many of the listed runs are not finished: a run that waits for hours to start its workflow again
        # (restarts_itself) can be older than a short run that someone started by hand in between
        row["active"] = sum(1 for r in listed if r.get("status") != "completed")
        out[wf] = row
    return out


# ---------------------------------------------------------------- TikTok (what is really on each account)

TIKTOK_ID = re.compile(r'"id":"(\d{18,20})"')
CLOCK_WORKFLOW = "hub-clock.yml"                   # the hub's own clock; GitHub's timer is not dependable here
BACKLOG_LATE_MIN = 45                              # a backlog post this late means its poster has not run (a normal
                                                   # turn is about 15 minutes late: two repo downloads and the upload)
OVERDUE_MIN = 30                                   # a queued post this long past its time without any state file:
OVERDUE_HOURS = 72                                 # no poster has taken it (looked for this far back)
CHAIN_GRACE_MIN = 10                               # a workflow that starts itself again shows its next run within
                                                   # seconds; with none this long after the last one ended, none comes
ALERT_GAP_MIN = 90                                 # a warning line that was away no longer than this is the same
                                                   # trouble when it comes back (a platform's page that gave no answer
                                                   # for a build or two takes its lines away with it); see keep_alerts
RUNS_LISTED, RUNS_DEEP = 5, 20                     # how many of a workflow's newest runs are read; the larger number
                                                   # is for a workflow that starts itself again (workflow_runs)


TIKTOK_STATE = re.compile(r'<script id="__FRONTITY_CONNECT_STATE__"[^>]*>(.*?)</script>', re.S)


def tiktok_plays(text):
    """What TikTok's public page says about each listed video: ({video id: {views, title}}, the account's likes).
    Read from the page's own data block; empty when TikTok changes the page, and the ids are still found without it."""
    m = TIKTOK_STATE.search(text or "")
    try:
        pages = json.loads(m.group(1))["source"]["data"] if m else {}
    except (ValueError, KeyError, TypeError):
        return {}, None
    for page in pages.values() if isinstance(pages, dict) else ():
        if isinstance(page, dict) and isinstance(page.get("videoList"), list):
            plays = {str(v["id"]): {"views": v["playCount"], "title": " ".join(str(v.get("desc") or "").split())[:80]}
                     for v in page["videoList"]
                     if isinstance(v, dict) and v.get("id") and isinstance(v.get("playCount"), int)
                     and not isinstance(v.get("playCount"), bool)}
            likes = (page.get("userInfo") or {}).get("heartCount") if isinstance(page.get("userInfo"), dict) else None
            return plays, likes if isinstance(likes, int) else None
    return {}, None


def tiktok_public(handles, cache=None):
    """Per handle: followers and the newest videos, read from TikTok's public embed page (no sign-in, no key).
    A video's id holds its upload time. When TikTok does not answer, the last good reading from history is used
    and keeps its own "seen_at" time, so an old reading is never shown as a fresh one."""
    out = {}
    ua = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
          "Accept-Language": "en-US,en;q=0.9"}
    for h in handles:
        key = h.lower()
        code, text = http_get(f"https://www.tiktok.com/embed/@{h}", headers=ua)
        ids = sorted(set(TIKTOK_ID.findall(text)), reverse=True) if code == 200 else []
        m = re.search(r'"followerCount":(\d+)', text) if code == 200 else None
        if ids or m:
            plays, likes = tiktok_plays(text)
            vids = [{"id": i, "at": iso(dt.datetime.fromtimestamp(int(i) >> 32, dt.timezone.utc)), **plays.get(i, {})}
                    for i in ids]
            vids.sort(key=lambda v: v["at"], reverse=True)
            out[key] = {"seen_at": iso(NOW), "followers": int(m.group(1)) if m else None, "videos": vids[:12]}
            if likes is not None:
                out[key]["likes"] = likes
        elif cache and cache.get(key):
            out[key] = {**cache[key], "stale": True, "error": f"HTTP {code}" if code != 200 else "no videos listed"}
        else:
            out[key] = {"error": f"HTTP {code}" if code != 200 else "no videos listed"}
        time.sleep(1)
    return out


def apply_tiktok(a, r):
    """Put TikTok's own numbers on the account row. They win over the state files, which only know what was
    handed to Buffer."""
    if not r or not r.get("seen_at"):
        if r and r.get("error"):
            a["tiktok_error"] = r["error"]
        return
    seen = parse_time(r["seen_at"])
    if r.get("followers") is not None:
        a["followers"] = r["followers"]
    vids = r.get("videos") or []
    a["on_tiktok"] = {"seen_at": r["seen_at"], "newest": [v["at"] for v in vids[:8]]}
    if r.get("stale"):
        a["on_tiktok"]["stale"], a["tiktok_error"] = True, r.get("error")
    if not vids:
        return
    top, old = vids[0], parse_time((a.get("last_post") or {}).get("at"))
    if not old or parse_time(top["at"]) >= old - dt.timedelta(minutes=15):
        a["last_post"] = {"slug": "video", "at": top["at"], "via": "tiktok",
                          "link": f"https://www.tiktok.com/@{a.get('handle')}/video/{top['id']}"}
    in_24h = sum(1 for v in vids if NOW - parse_time(v["at"]) <= dt.timedelta(hours=24))
    if r.get("stale") or not seen or NOW - seen > dt.timedelta(hours=3):
        a["posted_24h"] = max(a.get("posted_24h") or 0, in_24h)      # an old reading still proves these posts
        return
    a["posted_24h"] = in_24h
    if r.get("likes") is not None:
        a["likes"] = r["likes"]
    rows = [video_row(v["at"], v["views"], f"https://www.tiktok.com/@{a.get('handle')}/video/{v['id']}", v.get("title"))
            for v in vids if isinstance(v.get("views"), int)]
    if rows:                                        # a fresh reading only: old view counts would look like a drop
        a["recent"] = rows
        add_reach(a, reach_row("videos", rows, SETTLED_HOURS["tiktok"]))
    settle(a, [parse_time(v["at"]) for v in vids])
    # Which posts that were due are really there? The page lists 8 to 11 ids: the newest videos, up to 3 pinned
    # ones and sometimes the account's own id. So the four oldest entries are left out and only the time since the
    # fifth oldest is judged: every video newer than that one is on the list for sure. A due post counts as there
    # when a video of its own appeared from 15 minutes before its time to 2 hours after it (Buffer adds minutes).
    times = sorted(parse_time(v["at"]) for v in vids)
    if len(times) < 5:
        return
    note_out(a, "short", times, since=times[4])    # for the pace (add_pace), by the same rule
    judge(a, "on_tiktok", times, max(NOW - dt.timedelta(hours=72), times[4]))


def judge(a, field, times, start):
    """Which posts that were due are really on the account? `times` are the upload times the platform itself lists,
    complete from `start` on. A due post counts as there when an upload of its own appeared from 15 minutes before
    its time to 2 hours after it (Buffer adds minutes); one upload stands for one post only.
    A post is judged only when its whole window lies inside the list, so from 15 minutes after `start`: the upload
    of a post due right after the list begins may be just before it. (Dec 10 2026: six English Build-It TikToks went
    out in one minute; when a newer video pushed the first of them off TikTok's short list, its post, stamped two
    minutes later than its upload, was reported as missing although it was live.)"""
    edge = start + dt.timedelta(minutes=15)
    due = sorted((t, slug) for slug, t in ((s, parse_time(x)) for s, x in (a.get("due_recent") or {}).items())
                 if t and t > edge)
    free, missing = [v for v in sorted(times) if v >= start], []
    for t, slug in due:
        hit = next((v for v in free if -900 <= (v - t).total_seconds() <= 7200), None)
        if hit is None:
            missing.append({"slug": slug, "at": iso(t)})
        else:
            free.remove(hit)
    a[field]["judged_since"] = iso(edge)
    a[field]["due"] = len(due)
    a[field]["missing"] = missing


def apply_instagram_media(a, times, listed_all):
    """The same proof for Instagram, from the account's own media list (read with IG_ACCOUNTS): a reel that was due
    and is not on the account did not go out, whatever the state file says. The list is exact and newest first, so
    everything since its oldest entry is on it; a list shorter than what was asked for is the whole account."""
    times = sorted(times)
    a["on_instagram"] = {"seen_at": iso(NOW), "newest": [iso(t) for t in times[::-1][:8]]}
    note_out(a, "short", times, full=not listed_all)    # for the pace (add_pace)
    start = NOW - dt.timedelta(hours=72)
    judge(a, "on_instagram", times, start if listed_all else max(start, times[0]))


# ---------------------------------------------------------------- budgets

def elevenlabs_live():
    """The month's credits straight from ElevenLabs (the call costs nothing). The key comes from ELEVENLABS_API_KEY,
    is sent only to api.elevenlabs.io and is never printed or written; an error keeps only its kind."""
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key:
        return {"error": "ELEVENLABS_API_KEY is not set for this run"}
    try:
        import requests
        r = requests.get("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": key}, timeout=20)
    except Exception as e:
        return {"error": type(e).__name__}
    if r.status_code != 200:
        return {"error": f"ElevenLabs answered HTTP {r.status_code}"}
    try:
        sub = r.json()
    except ValueError:
        return {"error": "the answer was not JSON"}
    used, limit, reset = sub.get("character_count"), sub.get("character_limit"), sub.get("next_character_count_reset_unix")
    if not isinstance(used, int) or not isinstance(limit, int):
        return {"error": "the answer had no credit numbers"}
    return {"used": used, "limit": limit, "left": limit - used, "plan": sub.get("tier"),
            "resets_at": iso(dt.datetime.fromtimestamp(reset, dt.timezone.utc)) if isinstance(reset, int) else None}


def credit_pace(hist, today):
    """Credits used per day, measured between the first timed readings of consecutive days (up to the last 7).
    A step counts only when the two readings are 18 to 54 hours apart, so a half day never passes for a day."""
    rows = []
    for d, v in sorted(hist.items()):
        e = (v.get("_elevenlabs") or {}) if isinstance(v, dict) else {}
        t = parse_time(e.get("first_at"))
        if d <= today and isinstance(e.get("first"), int) and t:
            rows.append((t, e["first"], bool(e.get("reset_today"))))
    steps = []
    for (ta, fa, _ra), (tb, fb, rb) in zip(rows, rows[1:]):
        hours = (tb - ta).total_seconds() / 3600
        if 18 <= hours <= 54 and fb >= fa and not rb:      # a lower reading is the monthly reset: skip it
            steps.append((fb - fa) / hours * 24)
    steps = steps[-7:]
    return (round(sum(steps) / len(steps)) if steps else None), len(steps)


def elevenlabs(live=None):
    b = load_yaml(os.path.join(ROOT, "budgets", "elevenlabs.yml"))
    live = live or {}
    used_today, last = {}, None
    log = os.path.join(ROOT, "budgets", "elevenlabs-usage.jsonl")
    if os.path.exists(log):
        for line in open(log, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            t = parse_time(r.get("at"))
            if t and t.date() == NOW.date():
                used_today[r.get("project", "?")] = used_today.get(r.get("project", "?"), 0) + int(r.get("chars", 0))
            if r.get("left") is not None:
                last = r
    lines = {k: v for k, v in (b.get("projects") or {}).items() if isinstance(v, (int, float))}
    out = {"plan": b.get("plan"), "monthly": b.get("monthly_characters"), "reset_day": b.get("reset_day"),
           "allowance_per_day": b.get("projects", {}), "budget_per_day": sum(lines.values()),
           "used_today": used_today,
           "left": last.get("left") if last else None, "left_at": last.get("at") if last else None,
           "warn_below_month": b.get("warn_below_month"), "until_reset": b.get("until_reset") or {}}
    if live.get("left") is not None:
        out.update({"left": live["left"], "left_at": iso(NOW), "used": live["used"], "monthly": live["limit"],
                    "resets_at": live.get("resets_at")})
    elif live.get("error"):
        out["live_error"] = live["error"]
    policy = out["until_reset"]
    hist = load_history()
    today = hub_today()
    measured, n = credit_pace(hist, today)
    first_today = ((hist.get(today) or {}).get("_elevenlabs") or {}).get("first")
    if isinstance(first_today, int) and isinstance(out.get("used"), int):
        out["used_today_total"] = max(0, out["used"] - first_today)      # since the first reading of the day
    out["pace_per_day"] = measured if measured is not None else policy.get("recent_pace_per_day")
    out["pace_days_measured"] = n
    reset = parse_time(out.get("resets_at"))
    if out.get("left") is not None and reset and reset > NOW:
        days_left = (reset - NOW).total_seconds() / 86400
        out["days_to_reset"] = round(days_left, 1)
        out["fits_per_day"] = int(out["left"] / days_left)                # a pace that needs no top-up
        price = policy.get("topup_usd_per_10k")
        for name, pace in (("at_budget", out["budget_per_day"]), ("at_pace", out["pace_per_day"])):
            if not pace:
                continue
            empty = NOW + dt.timedelta(days=out["left"] / pace)
            short = max(0, int(pace * days_left - out["left"]))
            row = {"per_day": pace, "runs_out": iso(empty) if empty < reset else None, "short": short}
            if price is not None:
                row["topup_usd"] = round(short / 10000 * price, 2)
            out[name] = row
    return out


def buffer_quota():
    q = load_json(os.path.join(ROOT, "state", "buffer-quota.json"))
    return q or None


# ---------------------------------------------------------------- one project

def runs_log(name, limit=20):
    path = os.path.join(ROOT, "projects", name, "state", "runs.jsonl")
    if not os.path.exists(path):
        return []
    rows = []
    for line in open(path, encoding="utf-8"):
        try:
            rows.append(json.loads(line))
        except ValueError:
            pass
    return rows[-limit:]


def build_project(entry, online=True):
    name = entry["name"]
    pfile = os.path.join(ROOT, "projects", name, "project.yml")
    p = load_yaml(pfile) if os.path.exists(pfile) else {}
    langs = list((p.get("langs") or {}).keys())
    accounts = {}
    for a in p.get("accounts") or []:
        key = f"{a['lang']}.{a['platform']}"
        accounts[key] = {"lang": a["lang"], "platform": a["platform"], "handle": a.get("handle"),
                         "id": a.get("id"), "last_post": None, "next_post": None, "posted_24h": 0,
                         "failed_24h": 0, "last_error": None, "waiting": 0}
    src = p.get("sources") or {}
    states = src.get("state") or []
    states = states if isinstance(states, list) else [states]
    seen = {}                                     # (slug, lang, platform) -> status, to avoid queue double counting
    evs = {}                                      # (slug, lang, platform) -> what the state file says
    queued = list(queue_items(src["queue"], langs)) if src.get("queue") else []
    # A Trial Reel (yallah/post_due.py sends "ig_trial" entries through Meta's API with trial_params) is shown to
    # people who do not follow the account and stays off its profile until it is shared to everyone. Meta does not
    # say whether the account's media list holds it before that, so its state file's word stands and it is not
    # asked of that list (judge). The same entry sent through Buffer is a plain reel.
    trial = {(slug, lang, platform) for slug, lang, platform, _, _, how in queued if how == "trial"}
    for s in states:
        for slug, lang, platform, ev in events_from_state(s):
            acc = accounts.get(f"{lang}.{platform}")
            if acc is None:
                continue
            prev = seen.get((slug, lang, platform))
            if prev in SENT:
                continue
            seen[(slug, lang, platform)] = ev["status"]
            evs[(slug, lang, platform)] = ev
            t = ev["at"]
            unlisted = (slug, lang, platform) in trial and ev["status"] in SENT and ev.get("via") == "meta-api"
            if platform in ("tiktok", "instagram") and t and ev["status"] in SENT | WAITING and not unlisted \
                    and dt.timedelta(hours=2) <= NOW - t <= dt.timedelta(hours=72):
                acc.setdefault("due_recent", {})[slug] = iso(t)
            if t and ev.get("via") == "buffer" and ev.get("id") and ev["status"] in SENT | WAITING:
                # Buffer has this post: it went out, or it waits there for its time (buffer_forecast)
                acc.setdefault("buffer_out" if ev["status"] in SENT else "buffer_wait", []).append((t, slug))
            if ev["status"] in SENT and t:
                if not acc["last_post"] or t > parse_time(acc["last_post"]["at"]):
                    acc["last_post"] = {"slug": slug, "at": iso(t), "link": ev["link"], "via": ev["via"]}
                if NOW - t <= dt.timedelta(hours=24):
                    acc["posted_24h"] += 1
            elif ev["status"] in WAITING and t and t <= NOW - dt.timedelta(hours=2):
                # handed to Buffer for a time that has passed, but no run has written back "sent" yet
                lu = acc.get("last_unconfirmed")
                if not lu or t > parse_time(lu["at"]):
                    acc["last_unconfirmed"] = {"slug": slug, "at": iso(t), "via": ev["via"]}
            elif ev["status"] in WAITING and t:
                enqueue(acc, t, slug, ev["via"])
            elif ev["status"] == "error":
                note_failure(acc, slug, ev, ev["tried"] or t)
    ledger = src.get("youtube_ledger")
    if ledger:                                    # Build-It's own record of Studio uploads
        by_name = {(v or {}).get("account_name", "").lower(): k for k, v in (p.get("langs") or {}).items()}
        for u in load_json(os.path.join(ROOT, ledger)).get("uploads", []):
            lang = by_name.get(str(u.get("channel", "")).lower())
            acc = accounts.get(f"{lang}.youtube")
            t = parse_time(u.get("at"))
            if not acc or not t:
                continue
            if not acc["last_post"] or t > parse_time(acc["last_post"]["at"]):
                acc["last_post"] = {"slug": u.get("key"), "at": iso(t), "link": f"https://youtu.be/{u.get('id')}",
                                    "via": "studio"}
            if NOW - t <= dt.timedelta(hours=24):
                acc["posted_24h"] += 1
    backlogs = src.get("backlog") or []
    backlogs = [(b, backlog_settings(b)) for b in (backlogs if isinstance(backlogs, list) else [backlogs])]
    backlogs = [(b, cfg) for b, cfg in backlogs if cfg is not None]
    oldest_first = {b.get("platform") or "instagram" for b, _ in backlogs}
    if queued:
        for slug, lang, platform, t, held, how in queued:
            direct = how == "direct"
            if platform in oldest_first:
                continue                          # counted below, by its own poster's rules
            acc = accounts.get(f"{lang}.{platform}")
            if acc is None or held or not t:
                continue
            status = seen.get((slug, lang, platform))
            ev = evs.get((slug, lang, platform)) or {}
            # A state entry that keeps no time of its own could not be placed by the loop above (The Dark Told Me's
            # Instagram state has a time only once the reel is published): the queue's time stands for it
            undated = bool(ev) and not ev.get("at") and not ev.get("tried")
            if undated and status == "error" and t <= NOW:
                note_failure(acc, slug, ev, t)    # it failed at its time, and it is not the next post
                continue
            if status in SENT or (status in WAITING and not undated):
                continue                          # counted above
            # Past its time, and no state file says that a poster took this post: it was not sent, however its
            # poster's runs ended. A poster writes the state when it hands a post to Buffer or publishes it; a post
            # that was refused and given a new time keeps an entry that says nothing until it is handed over again.
            # (Dec 17 2026: Yallah Say's poster refused every post of the day over a hashtag count, for 8 hours; each
            # run ended green and nothing here said so, because a post that is 2 hours past its time is no longer
            # "the next post".) Not for a reel that its project posts straight to Instagram: that poster keeps no
            # state until the reel is out, and the account's own list judges it (just below). Not for YouTube: a
            # Short may go up in Studio, which no state file records.
            if not status and not ev.get("id") and not direct and platform in ("tiktok", "instagram") \
                    and dt.timedelta(minutes=OVERDUE_MIN) <= NOW - t <= dt.timedelta(hours=OVERDUE_HOURS):
                acc.setdefault("overdue", []).append({"slug": slug, "at": iso(t)})
            if t < NOW - dt.timedelta(hours=2):
                # Due, and no state file says that it went out or failed: where the poster would have written exactly
                # that (a direct post, or one it had started on), the platform's own list decides (judge)
                unknown = (direct and status is None) or (undated and status in WAITING)
                if unknown and platform in ("tiktok", "instagram") and NOW - t <= dt.timedelta(hours=72):
                    acc.setdefault("due_recent", {}).setdefault(slug, iso(t))
                continue
            if ev.get("status") == "error" and ev.get("id"):
                continue                          # refused after the handover: it is a failure, not the next post
            started = undated and status in WAITING     # in its poster's hands already, waiting for its time
            enqueue(acc, t, slug, ev.get("via") or "queue" if started else "queue")
            if not how and not started:                 # not handed over yet: its poster gives it to Buffer later
                acc.setdefault("buffer_wait", []).append((t, slug))
    for acc in accounts.values():
        if acc.get("overdue"):
            acc["overdue"].sort(key=lambda o: (parse_time(o["at"]), o["slug"]))
    for b, cfg in backlogs:
        count_backlog(b, cfg, langs, accounts, evs)
    limits = {**BUFFER_DAILY_LIMIT, **(p.get("buffer_daily_limit") or {})}
    for acc in accounts.values():
        note_buffer_limit(acc, limits.get(acc["platform"]))
    # YouTube: public feed of each channel (covers Studio uploads that no state file records)
    if online:
        for acc in accounts.values():
            if acc["platform"] != "youtube" or not acc.get("id"):
                continue
            feed = youtube_feed(acc["id"])
            if feed is None:
                acc["youtube_feed"] = "unreachable"
                acc["subscribers"], acc["subscribers_error"] = None, "not asked: the channel's feed gave no answer"
                continue
            if feed:
                top = feed[0]
                acc["last_post"] = {"slug": top["title"], "at": iso(parse_time(top["published"])), "link": top["link"],
                                    "via": "youtube"}
                acc["recent"] = [{"at": iso(parse_time(v["published"])), "link": v["link"], "title": v["title"],
                                  "views": v["views"]} for v in feed[:8]]
                acc["posted_24h"] = sum(1 for v in feed if (t := parse_time(v["published"])) and NOW - t <= dt.timedelta(hours=24))
                acc["recent_views"] = sum(v["views"] or 0 for v in feed)
                acc["recent_videos"] = len(feed)
                best = max(feed, key=lambda v: v["views"] or 0)
                acc["best_recent"] = {"title": best["title"], "link": best["link"], "views": best["views"]}
            if str(acc["id"]).startswith("UC"):     # Shorts and long videos apart: they are seen very differently
                for kind, lists in YT_LISTS.items():
                    newest, top = (youtube_feed(playlist=pre + acc["id"][2:]) for pre in lists)
                    if newest is not None:          # the list was read: what is out lately, for the pace (add_pace)
                        note_out(acc, "short" if kind == "shorts" else "long",
                                 [parse_time(v["published"]) for v in newest], full=len(newest) >= YT_FEED_LIMIT)
                    rows = [[video_row(v["published"], v["views"], v["link"], v["title"]) for v in lst or []]
                            for lst in (newest, top)]
                    rows[1] = sorted(rows[1], key=lambda v: -(v["views"] or 0))[:5]
                    if rows[0] or rows[1]:
                        acc[kind] = {"recent": rows[0], "top": rows[1]}
                        add_reach(acc, reach_row(kind, rows[0], SETTLED_HOURS["youtube"], rows[1]))
            acc["subscribers"], why = youtube_subscribers(acc["id"])
            if acc["subscribers"] is not None:
                acc["subscribers_at"] = iso(NOW)
            else:                                   # main() puts the last good reading here (keep_subscribers)
                acc["subscribers_error"] = why
    return {
        "name": name, "title": p.get("title") or entry.get("title"), "enabled": entry.get("enabled", True),
        "series": p.get("series"), "daily_output": p.get("daily_output"), "youtube_slot": p.get("youtube_slot"),
        "pace_from": p.get("pace_from"),          # the first whole day on the hub's pace (add_pace)
        "routines": p.get("routines") or [], "workflows": p.get("workflows") or [],
        # workflows that only their own run starts again, with a few words on what stops with them (warnings)
        "restarts_itself": p["restarts_itself"] if isinstance(p.get("restarts_itself"), dict) else {},
        "elevenlabs_per_day": (p.get("budget") or {}).get("elevenlabs_per_day"),
        "accounts": list(accounts.values()), "runs": runs_log(name),
    }


# ---------------------------------------------------------------- pace (does every account put out what is asked)

def pace_start(starts, platform):
    """When an account's pace begins: midnight, in the hub's time zone, of the first whole day that its project names
    (pace_from in its project.yml: one day for all its accounts, or one for each platform). None when the project
    names none for this platform, or something that is no day."""
    day = starts.get(platform) if isinstance(starts, dict) else starts
    if not isinstance(day, dt.date):
        try:
            day = dt.date.fromisoformat(str(day))
        except ValueError:
            return None
    return dt.datetime.combine(day, dt.time(0), hub_zone())


def add_pace(projects, pace):
    """Put on every account how it stands against the pace that the hub asks for (projects.yml, hub: pace, in posts a
    day: `short` for Shorts, reels and TikTok videos on every account, `long` for long videos on a YouTube channel),
    for the projects that name the day their accounts are on it (pace_from).

    Counted on what is really out, by the platform's own list as this build read it (note_out), over the last
    PACE_HOURS: `got`, of `want`. A list that does not reach back that far gives `at_least`. An account is `under`
    when it is more than PACE_SHORT_OK short, the list is complete for those hours, and its pace began at least that
    long ago (`judged`); before that the numbers are given and nothing is said. A list that was not read in this build
    (the platform gave no answer, or an old reading was kept) gives no count and no judgment.
    The working lists are taken off every account here, so they never reach the numbers file."""
    want = {k: v for k, v in (pace if isinstance(pace, dict) else {}).items()
            if k in ("short", "long") and isinstance(v, int) and not isinstance(v, bool) and v > 0}
    edge = NOW - dt.timedelta(hours=PACE_HOURS)
    for p in projects:
        for a in p["accounts"]:
            lists = a.pop("out_lists", {})
            start = pace_start(p.get("pace_from"), a["platform"]) if want and p.get("enabled", True) else None
            if not start:
                continue
            row = {"from": start.date().isoformat(), "hours": PACE_HOURS, "judged": start <= edge}
            for kind in ("short", "long"):
                if kind not in want or (kind == "long" and a["platform"] != "youtube"):
                    continue
                r = {"per_day": want[kind], "want": want[kind] * PACE_HOURS // 24}
                if kind in lists:
                    times, since = lists[kind]
                    r["got"] = sum(1 for t in times if t > edge)
                    if since and since > edge:
                        r["at_least"] = True       # the list starts inside those hours: there may be more
                    elif row["judged"] and r["got"] < r["want"] - PACE_SHORT_OK:
                        r["under"] = True
                row[kind] = r
            a["pace"] = row


# ---------------------------------------------------------------- warnings

def warnings(projects, wf, budget):
    """Everything that needs a look, one line each: level, project, text, and for some a link. Each line also has a
    kind and a key (project/what it is about/kind) that stays the same from build to build while the trouble lasts,
    whatever numbers its text holds, and an owner: the project whose poster or routine the line is about (for a
    line that is filed under the hub, the one project that names the workflow; else the hub)."""
    out = []
    unread = []                                    # channels whose subscribers YouTube has not given for a long time
    for p in projects:
        if not p["enabled"]:
            continue
        for a in p["accounts"]:
            label = f"{p['title']} {a['lang']} {a['platform']}"
            about = f"{a['lang']}.{a['platform']}"
            read_at = reading_time(a.get("subscribers_at")) if a.get("subscribers_stale") else None
            if read_at and NOW - read_at > dt.timedelta(hours=SUBSCRIBERS_LATE_HOURS):
                unread.append((read_at, f"{p['title']} {a['lang']}", a.get("subscribers_error") or "no reason kept"))
            if a["failed_24h"]:
                reasons = sorted((a.get("fail_reasons") or {}).items(), key=lambda kv: -kv[1])
                why = "; ".join(f"{n} x {r}" for r, n in reasons[:3]) or "no reason recorded"
                again = f" ({a['requeued_24h']} already moved to a new time)" if a.get("requeued_24h") else ""
                out.append({"level": "error", "project": p["name"], "kind": "failed", "about": about,
                            "text": f"{label}: {a['failed_24h']} failed post(s) in 24 h: {why}"[:300] + again})
            bare = (a.get("ai_labels") or {}).get("new_without_label") or []
            if bare:                               # see IG_LABEL_SINCE: the poster's log says why the label was left off
                out.append({"level": "warn", "project": p["name"], "kind": "no_ai_label", "about": about,
                            "link": bare[0].get("link"),
                            "text": f"{label}: {len(bare)} reel{'s' if len(bare) != 1 else ''} posted since "
                                    f"{IG_LABEL_SINCE[:10]} without Instagram's AI label (unlabelled AI content is not "
                                    f"recommended); the newest went out {bare[0].get('at')}"})
            cap = a.get("buffer_limit") or {}
            ahead = [r for r in cap.get("refused") or [] if parse_time(r["at"]) > NOW]
            if ahead:                              # still time to move it: Buffer refuses it only at its time
                n = cap["per_24h"]
                out.append({"level": "error", "project": p["name"], "kind": "buffer_full", "about": about,
                            "text": f"{label}: Buffer sends {n} post{'s' if n != 1 else ''} on this channel in 24 "
                                    f"hours and will refuse {len(ahead)} that wait{'s' if len(ahead) == 1 else ''}: "
                                    f"{', '.join(refusal_words(r) for r in ahead[:3])}"
                                    f"{' and more' if len(ahead) > 3 else ''}"})
            last = parse_time((a["last_post"] or {}).get("at"))
            lu = parse_time((a.get("last_unconfirmed") or {}).get("at"))
            live = False
            for field, site in (("on_tiktok", "TikTok"), ("on_instagram", "Instagram")):
                seen = a.get(field) or {}
                if not seen or seen.get("stale"):
                    continue
                # the platform itself was read: a post that was due and is not on the account did not go out
                live = True
                gone = seen.get("missing") or []
                if gone:
                    when = ", ".join(f"{parse_time(g['at']):%b %-d %H:%M}" for g in gone[:4])
                    out.append({"level": "error", "project": p["name"], "kind": "missing", "about": about,
                                "text": f"{label}: {len(gone)} of the {seen.get('due')} posts due lately did not "
                                        f"appear on {site} within 2 hours of their time (due {when}"
                                        f"{' and more' if len(gone) > 4 else ''} UTC)"})
            if not live and lu and (not last or lu > last):
                last = lu
            if not last or NOW - last > dt.timedelta(hours=36):
                out.append({"level": "warn", "project": p["name"], "kind": "silent", "about": about,
                            "text": f"{label}: nothing posted for {'ever' if not last else str((NOW - last).days) + ' d ' + str((NOW - last).seconds // 3600) + ' h'}"})
            late = a.get("overdue") or []
            if late:                               # due, and no state file says that any poster took it
                n, mins = len(late), int((NOW - parse_time(late[0]["at"])).total_seconds() // 60)
                by = f"{mins // 60} h {mins % 60} min" if mins >= 60 else f"{mins} min"
                names = ", ".join(f"{o['slug']} due {parse_time(o['at']):%b %-d %H:%M}" for o in late[:3])
                out.append({"level": "error", "project": p["name"], "kind": "overdue", "about": about,
                            "text": f"{label}: {n} post{'s' if n != 1 else ''} past {'their' if n != 1 else 'its'} "
                                    f"time that no poster has taken ({names}{' and more' if n > 3 else ''} UTC); "
                                    f"the oldest is {by} late"})
            if a["platform"] != "youtube" and not a["next_post"] and not late:
                out.append({"level": "warn", "project": p["name"], "kind": "empty_queue", "about": about,
                            "text": f"{label}: nothing queued"})
            pace = a.get("pace") or {}
            for kind in ("short", "long"):
                r = pace.get(kind) or {}
                if r.get("under"):                 # the platform's own list, complete for those hours, holds fewer
                    one = "long video" if kind == "long" else \
                        {"youtube": "Short", "instagram": "reel"}.get(a["platform"], "video")
                    out.append({"level": "warn", "project": p["name"], "kind": "pace_" + kind, "about": about,
                                "text": f"{label}: {r['got'] or 'no'} {one}{'' if r['got'] == 1 else 's'} in the last "
                                        f"{pace['hours']} hours; the pace is {r['want']} ({r['per_day']} a day)"})
            for r in a.get("reach") or []:
                d = r.get("drop")
                if d:
                    noun = {"shorts": "Shorts", "long": "long videos", "reels": "reels"}.get(r["kind"], "videos")
                    lo, hi = d["views"]
                    got = "no views" if hi == 0 else f"{lo} to {hi} views" if lo != hi else f"{hi} view{'s' if hi != 1 else ''}"
                    out.append({"level": "warn", "project": p["name"], "kind": "reach_" + r["kind"], "about": about,
                                "text": f"{label}: the last 3 {noun} got {got} in their first {d['hours'][0]} to "
                                        f"{d['hours'][1]} hours; the {d['videos_before']} before them got about "
                                        f"{d['before']:,}"})
            bl = a.get("backlog") or {}
            nxt = parse_time(bl.get("next"))
            # A poster that takes a turn only every turn_minutes lets a post wait that long past its time: no delay.
            turn = int(bl.get("turn_minutes") or 0)
            if bl.get("due_now") and nxt and NOW - nxt > dt.timedelta(minutes=turn + BACKLOG_LATE_MIN):
                late = int((NOW - nxt).total_seconds() // 60)
                missed = late >= turn + (turn or bl["gap_minutes"])    # a whole turn went by without a post
                by = f"{late // 60} h {late % 60} min" if late >= 60 else f"{late} min"
                why = (f"its poster takes a turn about every {turn} min): no turn has posted it" if turn
                       else f"one is due every {bl['gap_minutes']} min): its poster has not run")
                n = bl["due_now"]
                out.append({"level": "error" if missed else "warn", "project": p["name"], "kind": "backlog_late",
                            "about": about,
                            "text": f"{label}: {n} post{' waits' if n == 1 else 's wait'} in the backlog and the next "
                                    f"one is {by} late ({why}"})
    if unread:                                     # one line for the hub: the cause is YouTube's page, not a project
        unread.sort()
        age = NOW - unread[0][0]
        out.append({"level": "warn", "project": "hub", "kind": "subscribers_old", "about": "youtube",
                    "text": f"YouTube subscribers of {len(unread)} channel{'s' if len(unread) != 1 else ''} "
                            f"({', '.join(name for _, name, _ in unread[:6])}): the last saved reading is "
                            f"{age.days} d {age.seconds // 3600} h old, so an old count is shown "
                            f"({unread[0][2]})"[:300]})
    # A workflow that only its own run starts again (a project's restarts_itself): with no run of it going, nothing
    # starts it any more, and what it posts stops without a failed run to show for it.
    chained = {name: (p["name"], str(what or "its posts")) for p in projects if p["enabled"]
               for name, what in (p.get("restarts_itself") or {}).items()}
    users = {}                                     # whose routine a workflow is: the one project that names it
    for p in projects:
        if p["enabled"]:
            for name in {*(p.get("workflows") or []), *(p.get("restarts_itself") or {})}:
                users.setdefault(name, set()).add(p["name"])
    used_by = {name: min(who) for name, who in users.items() if len(who) == 1}
    for name, r in wf.items():
        going = parse_time((r.get("running") or {}).get("since"))
        ended = parse_time(r.get("last"))
        if name == CLOCK_WORKFLOW:
            if not r.get("error") and not r.get("running"):
                out.append({"level": "error", "project": "hub", "kind": "clock_stopped", "about": name,
                            "link": r.get("url"),
                            "text": "the hub clock is not running: timed jobs start only when GitHub's own timer fires "
                                    f"(last clock run ended {r.get('last') or 'never'})"})
        elif name in chained and not r.get("error") and not r.get("active") \
                and (not ended or NOW - ended > dt.timedelta(minutes=CHAIN_GRACE_MIN)):
            proj, what = chained[name]
            how = "failed" if r.get("conclusion") == "failure" else "ended"
            last = f"its last run {how} {r['last']}" if r.get("last") else "it has never run"
            out.append({"level": "error", "project": proj, "kind": "chain_stopped", "about": name,
                        "link": r.get("url"),
                        "text": f"workflow {name} is not running, and only its own run starts the next one. Stopped "
                                f"with it: {what} ({last})"})
        elif r.get("conclusion") == "failure" and not r.get("running"):
            out.append({"level": "error", "project": "hub", "kind": "workflow_failed", "about": name,
                        "owner": used_by.get(name, "hub"),
                        "text": f"workflow {name}: last run failed ({r.get('last')})", "link": r.get("url")})
        elif going and NOW - going > dt.timedelta(hours=7):   # GitHub ends a job after 6 hours
            out.append({"level": "warn", "project": "hub", "kind": "workflow_long", "about": name,
                        "owner": used_by.get(name, "hub"), "link": r["running"].get("url"),
                        "text": f"workflow {name}: a run has been going for {int((NOW - going).total_seconds() // 3600)} h"})
    left = budget.get("left")
    if left is not None and budget.get("warn_below_month") and left < budget["warn_below_month"]:
        out.append({"level": "error", "project": "hub", "kind": "credits_low", "about": "elevenlabs",
                    "text": f"ElevenLabs: only {left} characters left this month"})
    if budget.get("live_error"):
        out.append({"level": "warn", "project": "hub", "kind": "credits_unread", "about": "elevenlabs",
                    "text": f"ElevenLabs credits could not be read: {budget['live_error']}"})
    fc = budget.get("at_pace") or budget.get("at_budget") or {}
    empty = parse_time(fc.get("runs_out"))
    if empty:                                       # the credits end before the month starts again
        days = (empty - NOW).total_seconds() / 86400
        near = days <= float((budget.get("until_reset") or {}).get("warn_days_before_empty") or 2)
        cost = f", about ${fc['topup_usd']:.2f}" if fc.get("topup_usd") is not None else ""
        out.append({"level": "error" if near else "warn", "project": "hub", "kind": "credits_end",
                    "about": "elevenlabs",
                    "text": f"ElevenLabs: at {fc['per_day']:,} a day the credits run out in {days:.1f} days, before the reset. "
                            f"To reach the reset add about {fc['short']:,} credits{cost}"})
    for proj, used in budget.get("used_today", {}).items():
        allow = (budget.get("allowance_per_day") or {}).get(proj)
        if allow and used > allow:
            out.append({"level": "warn", "project": proj, "kind": "credits_over", "about": "elevenlabs",
                        "text": f"ElevenLabs: {used} used today, over its {allow} line"})
    for w in out:                                  # the line's own name: see the head of this function
        w["key"] = f"{w['project']}/{w.pop('about')}/{w['kind']}"
        w.setdefault("owner", w["project"])
    return out


def keep_alerts(lines):
    """Say since when each warning line stands. `since` is the build that first raised a line with that key, kept for
    as long as builds go on raising it: status/history.json holds, in the key "_alerts" of its newest day, for each
    key the build that first raised it and the last one that did. A line that was away no longer than ALERT_GAP_MIN
    is the same trouble when it comes back; after that it is a new one. By a line's key and since, whoever passes
    new errors on knows which ones were passed on already."""
    path = os.path.join(ROOT, "status", "history.json")
    hist = load_history()
    before = None
    for day in sorted(hist):                       # one copy, carried into today's snapshot
        if isinstance(hist[day], dict) and "_alerts" in hist[day]:
            before = hist[day].pop("_alerts")
    edge, kept = NOW - dt.timedelta(minutes=ALERT_GAP_MIN), {}
    for key, row in (before if isinstance(before, dict) else {}).items():
        since, seen = [parse_time(row.get(k)) for k in ("since", "seen")] if isinstance(row, dict) else (None, None)
        if since and seen and since <= seen <= NOW and seen >= edge:
            kept[key] = {"since": iso(since), "seen": iso(seen)}
    for w in lines:
        row = kept.setdefault(w["key"], {"since": iso(NOW)})
        row["seen"], w["since"] = iso(NOW), row["since"]
    if kept:
        today = hub_today()
        hist[today] = {**(hist[today] if isinstance(hist.get(today), dict) else {}), "_alerts": kept}
    if kept or before is not None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(hist, fh, ensure_ascii=False, indent=0, sort_keys=True)


def main():
    online = os.environ.get("HUB_OFFLINE") != "1"
    _YT_PAGE.clear()                               # a note on a channel's page belongs to this build's read of it
    reg = load_yaml(os.path.join(ROOT, "projects.yml"))
    projects = [build_project(e, online) for e in reg.get("projects", [])]
    ig_handles = [a["handle"] for p in projects if p["enabled"] for a in p["accounts"] if a["platform"] == "instagram"]
    ig = instagram_stats(ig_handles) if online else {}
    for p in projects:
        for a in p["accounts"]:
            row = ig.get(str(a.get("handle", "")).lower()) if a["platform"] == "instagram" else None
            if not row:
                continue
            for k in ("followers", "media_count", "quota_used", "quota_total"):
                if row.get(k) is not None:
                    a[k] = row[k]
            if row.get("error"):
                a["api_error"] = row["error"]
            for k in ("ai_labels", "ai_note"):     # Instagram's AI label on the account's posts, or why it was not read
                if row.get(k):
                    a[k] = row[k]
            media = [m for m in row.get("media") or [] if parse_time(m.get("at"))]
            if media:                              # what is really on the account, whichever route posted it
                media.sort(key=lambda m: parse_time(m["at"]), reverse=True)
                a["last_post"] = {"slug": media[0].get("kind") or "post", "at": iso(parse_time(media[0]["at"])),
                                  "link": media[0].get("link"), "via": "instagram"}
                a["posted_24h"] = sum(1 for m in media if NOW - parse_time(m["at"]) <= dt.timedelta(hours=24))
                settle(a, [parse_time(m["at"]) for m in media])
                apply_instagram_media(a, [parse_time(m["at"]) for m in media],
                                      len(row.get("media") or []) < IG_MEDIA_LIMIT)
                # every listed post, not only a few: the day's numbers (views_summary) are counted from this list
                a["recent"] = instagram_recent(media)
                if row.get("watched_note"):        # why a watch number is missing (Meta's answer, masked)
                    a["watched_note"] = row["watched_note"]
                views = [m["views"] for m in media if m.get("views") is not None]
                if views:
                    a["recent_views"], a["recent_videos"] = sum(views), len(views)
                add_reach(a, reach_row("reels", [video_row(m["at"], m.get("views"), m.get("link")) for m in media],
                                       SETTLED_HOURS["instagram"]))
    tt_handles = [a["handle"] for p in projects if p["enabled"] for a in p["accounts"]
                  if a["platform"] == "tiktok" and a.get("handle")]
    tt = {}
    if online and tt_handles and os.environ.get("HUB_TIKTOK", "1") != "0":
        cache, hist0 = {}, load_history()
        for day in sorted(hist0):
            cache.update((hist0[day].get("_tiktok") or {}) if isinstance(hist0[day], dict) else {})
        tt = tiktok_public(tt_handles, cache)
        for p in projects:
            for a in p["accounts"]:
                if a["platform"] == "tiktok" and a.get("handle"):
                    apply_tiktok(a, tt.get(a["handle"].lower()))
    add_pace(projects, (reg.get("hub") or {}).get("pace"))
    for p in projects:
        for a in p["accounts"]:
            a.pop("due_recent", None)              # working data, not for the published file
            a.pop("queue_times", None)
    live = elevenlabs_live() if online else {}
    fresh = {h: {k: v for k, v in r.items() if k not in ("stale", "error")}
             for h, r in tt.items() if r.get("seen_at") and not r.get("stale")}
    if online:
        keep_subscribers(projects, load_history())
    history_days = update_history(projects, live, fresh) if online else 0
    wf_names = sorted({w for p in projects if p["enabled"] for w in [*p["workflows"], *p["restarts_itself"]]}
                      | {CLOCK_WORKFLOW})
    wf = workflow_runs(wf_names, {w for p in projects if p["enabled"] for w in p["restarts_itself"]}) if online else {}
    clock = wf.get(CLOCK_WORKFLOW) or {}
    if clock.get("error"):
        wf.pop(CLOCK_WORKFLOW, None)               # not readable (or not on main yet): no row in the jobs table
    budget = elevenlabs(live)
    data = {
        "generated": iso(NOW), "timezone": (reg.get("hub") or {}).get("timezone", "America/Los_Angeles"),
        "history_days": history_days,
        # the hub's own clock (hub/clock.py). "on": None means it could not be read or does not exist yet
        "clock": {"on": None if clock.get("error") or not clock else bool(clock.get("running")),
                  "since": (clock.get("running") or {}).get("since"), "last_end": clock.get("last")},
        "projects": projects, "workflows": wf, "elevenlabs": budget, "buffer_quota": buffer_quota(),
        "youtube_timetable": load_yaml(os.path.join(ROOT, "hub", "youtube-timetable.yml")).get("slots", []),
        "youtube_partner_bar": {"until_2027_02_01": "1,000 subscribers + 4,000 watch hours in 12 months",
                                "from_2027_02_01": "8,000 watch hours in 365 days, or 20M Shorts views in 90 days"},
    }
    seen = views_summary(projects)
    if seen:
        data["views"] = seen
    data["warnings"] = warnings(projects, wf, budget)
    if online:
        keep_alerts(data["warnings"])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1, default=str)
    if "--print" in sys.argv:
        for p in projects:
            print(f"== {p['title']} ({'on' if p['enabled'] else 'off'})")
            for a in p["accounts"]:
                lp, np = a["last_post"] or {}, a["next_post"] or {}
                print(f"  {a['lang']:>2} {a['platform']:<9} last {lp.get('at') or '-':<22} next {np.get('at') or '-':<22}"
                      f" 24h ok {a['posted_24h']} failed {a['failed_24h']}")
                if a.get("subscribers") is not None or a.get("subscribers_error"):
                    print(f"       subscribers {a['subscribers'] if a.get('subscribers') is not None else '-'}"
                          f"{' (kept from ' + str(a.get('subscribers_at')) + ')' if a.get('subscribers_stale') else ''}"
                          f"{': ' + a['subscribers_error'] if a.get('subscribers_error') else ''}")
                    if _YT_PAGE.get(a.get("id")):
                        print(f"       page note: {_YT_PAGE[a['id']]}")
                lab = a.get("ai_labels")
                if lab:
                    print(f"       AI label on {lab['with_label']} of {lab['posts']} posts"
                          f"{', not told for ' + str(lab['not_told']) if lab['not_told'] else ''}; from before "
                          f"{IG_LABEL_SINCE[:10]} {len(lab['old_with_label'])}, since then without it "
                          f"{len(lab['new_without_label'])}")
                elif a.get("ai_note"):
                    print(f"       AI label not read: {a['ai_note']}")
                pace = a.get("pace") or {}
                said = [f"{k} {'at least ' if r.get('at_least') else ''}{r.get('got', '-')} of {r['want']}"
                        f"{' UNDER' if r.get('under') else ''}" for k in ("short", "long") if (r := pace.get(k))]
                if said:
                    print(f"       pace, last {pace['hours']} h: {', '.join(said)}"
                          f"{'' if pace['judged'] else ' (on the pace from ' + pace['from'] + ', not judged yet)'}")
                for r in a.get("reach") or []:
                    print(f"       {r['kind']:<7} a new one gets {r['typical'] if r['typical'] is not None else '-'}"
                          f" views (last {r['videos']}: {r['views']}), best {(r['best'] or {}).get('views')}"
                          f"{', DROP ' + str(r['drop']) if r.get('drop') else ''}")
        if seen:
            print(f"views: {seen['videos_24h']} videos in 24 h got {seen['views_24h']} views, {seen['top4_views_24h']} "
                  f"of them on the 4 most viewed; {seen['unseen_24h']} of {seen['settled_24h']} that are "
                  f"{UNSEEN_AFTER_HOURS} h old have under {UNSEEN_VIEWS}")
            for v in seen["top"]:
                print(f"  {v['views']:>7} {v['project']} {v['lang']} {v['platform']} {v['kind'] or ''} {v['at']} {v['link']}")
        print(f"warnings: {len(data['warnings'])}")
        for w in data["warnings"][:30]:
            print(f"  [{w['level']}] {w['text']}{' (since ' + w['since'] + ')' if w.get('since') else ''}")


if __name__ == "__main__":
    main()
