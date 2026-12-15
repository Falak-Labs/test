#!/usr/bin/env python3
"""Checks the dashboard's counting rules (hub/build_status.py) on a made-up project in a temporary folder.

It reads no real project, needs no network and no secret, and posts nothing. Run by the workflow "Hub numbers test".

What it proves: a platform that is posted oldest first from a backlog (Build-It's Instagram, scripts/ig.py) is counted
by its poster's own rules, and the other platforms are counted as before.
  - a hold does not apply, a time in the past means "due now", an episode below first_episode is left out
  - a post that is out, or Buffer's (it has an id there, even a failed one), is left out; a failed try of the
    poster itself is still in the backlog
  - a video that is not in the repository is left out; one that is in the commit but not on disk counts
    (the hub job's checkout is sparse)
  - the next post is one gap after the last one; a late backlog raises a warning, a missed turn an error
  - with the poster switched off (ig.direct false) the platform is counted like any other
  - a saved Buffer error (a cut-off dict in text form) shows as its message, not as a data dump, and it is dated
    by the time the post was to go out
  - a post that is on the account already (the platform's own list of uploads) is not shown as the next post
  - a refused post that its project gave a new time (Build-It's requeue leaves previous_error behind) stays a
    failure of the time it was due, and waits again at its new time
  - a post that was due and is not on the account (TikTok's public page, Instagram's media list) is reported as
    missing, and only for the time the platform's list really covers: not in the first 15 minutes of the list
  - what a new video gets is the median views of the newest ones that had time to be seen; three new videos in a
    row that stayed at a tenth of the ones before them raise a warning (they went out and nobody was shown them)
  - the day in numbers: the videos of the last 24 hours with their views, the share of the 4 most viewed, how many
    of the ones that are 3 hours old stayed under 10 views, and the 5 most viewed of the last 14 days. No video is
    counted twice, a switched-off project is left out, and a video without a view count is not counted
  - Instagram is asked for each post's caption (its title on the page) together with its views; when it refuses the
    caption, the views are still read, and when it refuses both, the posts are still listed
  - a reel that its project posts straight to Instagram (The Dark Told Me: "ig_direct": true in the queue entry, with
    Instagram left out of the entry's list for Buffer) is a queued Instagram post: it waits until its time, also
    once its container is made; a failed try counts for the time the reel was due, and only once that time has
    passed; a reel that was due with no word from its poster is left to the account's own list. An empty list for
    Buffer means no Buffer post, and a platform's own time (at_<platform>) is read
  - a Trial Reel that Meta's API published ("ig_trial" in the queue entry) is not asked of the account's list, which
    may not hold it before it is shared to everyone; the same entry sent through Buffer is a plain reel
  - a post that Buffer refused at its time has its reason only in the poster's status table (Build-It's
    state/status.md): the reason is read there when the state file keeps none, the state file's own words win, a row
    of a post that is not failed is ignored, and a missing table changes nothing
  - Buffer sends only so many posts on one channel in 24 hours (one on YouTube, fifteen on TikTok on its free plan):
    a waiting post that will find the channel full at its time is named before it fails, with the post that takes
    its place. A refused post does not count, a post that its project sends straight to the platform does not count,
    a held post does not count, a post not handed to Buffer yet does, and a project can name its own limit
"""
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_status as bs  # noqa: E402

NOW = bs.NOW
checks = []
# how yallah/post_due.py and scripts/post.py save a Buffer error: a Python dict as text, cut off in the middle
REFUSED = ("{'message': 'TikTok flagged this post as potential spam and blocked it from publishing. Please review your "
           "content and try again.', 'rawError': 'Failed to create media container for tiktok: Tiktok updat")


def check(name, ok, note=""):
    checks.append((name, bool(ok)))
    print(f"{'ok  ' if ok else 'FAIL'} {name}{': ' + str(note) if note != '' else ''}", flush=True)


def ago(**kw):
    return (NOW - dt.timedelta(**kw)).isoformat(timespec="seconds")


def ahead(**kw):
    return (NOW + dt.timedelta(**kw)).isoformat(timespec="seconds")


def day(days_back):
    return (NOW - dt.timedelta(days=days_back)).date().isoformat()


def write(root, path, data):
    full = os.path.join(root, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        if path.endswith(".json"):
            json.dump(data, fh)
        elif isinstance(data, str):
            fh.write(data)
        else:
            yaml.safe_dump(data, fh, allow_unicode=True, sort_keys=False)


def post(root, slug, number, state=None, **fields):
    """One post file, its two videos, and (if given) its state file."""
    ep = {"episode": number, "video": {"en": f"media/{slug}-en.mp4", "ar": f"media/{slug}-ar.mp4"}}
    ep.update(fields)
    write(root, f"posts/{slug}.yml", ep)
    for lang in ("en", "ar"):
        if lang in ep:
            write(root, f"media/{slug}-{lang}.mp4", "video")
    if state:
        write(root, f"state/{slug}.json", {"targets": state})


def git(root, *args):
    subprocess.run(["git", "-c", "user.name=selftest", "-c", "user.email=selftest@example.invalid",
                    "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
                   cwd=root, check=True, capture_output=True)


def fixture(root, last_sent_minutes_ago=30, direct=True):
    """A made-up project: one sent reel, and one post for every rule named at the top of this file."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    write(root, "config.yml", {"ig": {"direct": direct, "gap_minutes": 120, "first_episode": 3}})
    write(root, "projects/demo/project.yml", {
        "name": "demo", "title": "Demo", "langs": {"en": {}, "ar": {}},
        "accounts": [{"lang": "en", "platform": "instagram", "handle": "demo.en"},
                     {"lang": "ar", "platform": "instagram", "handle": "demo.ar"},
                     {"lang": "en", "platform": "tiktok", "handle": "demo.en"},
                     {"lang": "ar", "platform": "tiktok", "handle": "demo.ar"}],
        "sources": {"queue": {"format": "posts-yml", "glob": "posts/*.yml"},
                    "state": [{"format": "targets-json", "glob": "state/ep*.json"}],
                    "backlog": {"platform": "instagram", "glob": "posts/ep*.yml", "settings": "config.yml",
                                "key": "ig", "via": "ig-direct"}}})
    post(root, "ep01-old", 1, date=day(9), en={})                                  # below first_episode
    post(root, "ep03-sent", 3, date=day(1), en={}, state={"en.instagram": {
        "via": "ig-direct", "status": "sent", "sentAt": ago(minutes=last_sent_minutes_ago), "link": "https://x/1"}})
    post(root, "ep04-held", 4, date=day(1), hold=["instagram"], en={}, ar={})      # the hold does not apply
    post(root, "ep05-later", 5, date=day(0), en={"at": ahead(hours=5)})            # its time is still ahead
    post(root, "ep06-buffer", 6, date=day(2), en={}, state={"en.instagram": {      # still with Buffer
        "id": "b1", "status": "scheduled", "dueAt": ago(days=1)}})
    post(root, "ep06b-buffer-error", 6, date=day(4), en={}, state={"en.instagram": {   # Buffer's, though it failed
        "id": "b2", "status": "error", "error": "refused", "dueAt": ago(days=4)}})
    post(root, "ep07-failed", 7, date=day(3), en={}, state={"en.instagram": {      # a failed try: still to post
        "via": "ig-direct", "lastError": "container ERROR", "triedAt": ago(hours=3)}})
    post(root, "ep08-novideo", 8, date=day(1), en={})                              # its video is not in the repo
    post(root, "ep09-sparse", 9, date=day(0),                                      # in the commit, not on disk
         en={"at": {"default": ahead(hours=9), "instagram": ahead(hours=2)}})
    post(root, "ep10-episode-time", 10, date=day(0), at=ago(hours=1), en={})       # the episode's own at:
    post(root, "ep12-refused", 12, date=day(0), en={"at": ago(hours=3)}, state={   # Buffer's error, cut off as saved
        "en.instagram": {"via": "ig-direct", "status": "sent", "sentAt": ago(hours=5), "link": "https://x/12"},
        "en.tiktok": {"id": "b3", "status": "error", "dueAt": ago(hours=3), "created": ago(hours=30),
                      "error": REFUSED}})
    post(root, "ep02-refused-lately", 2, date=day(0), en={"at": ago(hours=1)}, state={   # refused an hour ago
        "en.instagram": {"via": "ig-direct", "status": "sent", "sentAt": ago(hours=6), "link": "https://x/2"},
        "en.tiktok": {"id": "b4", "status": "error", "dueAt": ago(hours=1), "created": ago(hours=20),
                      "error": REFUSED}})
    was_due = (NOW - dt.timedelta(hours=4)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    post(root, "ep11-requeued", 11, date=day(2),                                   # refused, then given a new time
         ar={"at": {"default": ago(days=2), "tiktok": ahead(hours=7)}}, state={
        "ar.instagram": {"id": "b5", "status": "sent", "sentAt": ago(days=2), "link": "https://x/11"},
        "ar.tiktok": {"previous_id": "b6", "reset": "requeue between the slots",
                      "previous_error": f"TikTok flagged this post as potential spam (Buffer, due {was_due})"}})
    os.remove(os.path.join(root, "media", "ep08-novideo-en.mp4"))
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "fixture")
    os.remove(os.path.join(root, "media", "ep09-sparse-en.mp4"))
    bs.ROOT = root
    bs._REPO_FILES.clear()
    bs._REASONS.clear()


def direct_fixture(root):
    """A second made-up project, queued like The Dark Told Me: one json file per post, the reel straight to Instagram
    ("ig_direct": true, Instagram left out of platforms, the list for Buffer), and an Instagram state file that keeps
    a time only for a published reel."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    write(root, "projects/reels/project.yml", {
        "name": "reels", "title": "Reels", "langs": {"en": {}, "ar": {}},
        "accounts": [{"lang": "en", "platform": "instagram", "handle": "reels.en"},
                     {"lang": "ar", "platform": "instagram", "handle": "reels.ar"},
                     {"lang": "en", "platform": "tiktok", "handle": "reels.en"}],
        "sources": {"queue": {"format": "json-queue", "glob": "rq/queue/*.json"},
                    "state": [{"format": "targets-json", "glob": "rq/state/*.json"},
                              {"format": "lang-json", "glob": "rq/ig_state/*.json", "platform": "instagram"}]}})

    def reel(slug, at, state=None, lang="en", platforms=("tiktok",), direct=True, targets=None, **more):
        block = {"video": f"{slug}.mp4", "at": at, "platforms": list(platforms), **more}
        if direct:
            block["ig_direct"] = True
        write(root, f"rq/queue/{slug}.json", {"slug": slug, lang: block})
        if state is not None:
            write(root, f"rq/ig_state/{slug}.json", {lang: state})
        if targets is not None:
            write(root, f"rq/state/{slug}.json", {"targets": targets})
    reel("ahead", ahead(hours=3))                                            # no word from the poster yet: it waits
    reel("both-lists", ahead(hours=5), platforms=("instagram", "tiktok"))    # named twice, counted once
    reel("out", ago(hours=3), {"container": "c1", "media_id": "m1", "link": "https://x/out", "published": ago(hours=3)})
    reel("started", ahead(minutes=40), {"container": "c2"})                  # container made, waiting for its time
    reel("failed", ago(minutes=30), {"container": "c3", "tries": 2,          # a failed try: the state keeps no time
                                     "error": "container ERROR: the video could not be fetched"})
    reel("failed-long-ago", ago(hours=30), {"tries": 3, "error": "given up"})
    reel("failed-early", ahead(minutes=50), {"tries": 1, "error": "media -> HTTP 400"})   # the next run tries again
    reel("late", ago(hours=1))                                               # due, no word yet: the next post, late
    reel("silent", ago(hours=20))                                            # due long ago and never a word
    reel("stuck", ago(hours=16), {"container": "c4"})                        # started on and never finished
    reel("ancient", ago(hours=80))                                           # older than the proof looks back
    reel("buffer-only", ahead(hours=2), direct=False)                        # no reel: TikTok through Buffer only
    reel("reel-only", ahead(hours=6), platforms=(), at_instagram=ahead(hours=20))   # nothing through Buffer
    reel("own-time", ahead(hours=1), direct=False, platforms=("instagram", "tiktok"), at_tiktok=ahead(hours=9))
    reel("ar-ahead", ahead(hours=2), lang="ar")
    # the way yallah/post_due.py posts: Instagram through Meta's API or Buffer, with a state file of targets
    both = {"direct": False, "platforms": ("instagram", "tiktok")}

    def by_meta(hours, **more):
        return {"en.instagram": {"service": "instagram", "via": "meta-api", "planned": ago(hours=hours),
                                 "created": ago(hours=hours), **more}}
    reel("plain-by-meta", ago(hours=12), targets=by_meta(12, id="m3", status="published", link="https://x/3"), **both)
    reel("trial-out", ago(hours=5), targets=by_meta(5, id="m4", status="published", link="https://x/4"),
         ig_trial="MANUAL", **both)                                           # a Trial Reel that Meta published
    reel("trial-by-buffer", ago(hours=7), ig_trial="MANUAL", targets={"en.instagram": {   # the mark, but Buffer sent it
        "id": "b7", "status": "sent", "sentAt": ago(hours=7), "dueAt": ago(hours=7), "link": "https://x/7"}}, **both)
    reel("trial-stuck", ago(hours=10), targets=by_meta(10, container="c9", tries=0),     # container made, never out
         ig_trial="SS_PERFORMANCE", **both)
    bs.ROOT = root
    bs._REPO_FILES.clear()
    bs._REASONS.clear()


LIMIT_WORDS = ("The daily posting limit for this channel has been reached! Please try reducing the amount of times per "
               "day in your schedule and try again later.")


def limit_fixture(root, own_limit=None, table=True):
    """A third made-up project, posted through Buffer alone: YouTube (Buffer sends one post in 24 hours) and TikTok
    (fifteen), with the status table that scripts/status.py writes beside the state files."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    project = {
        "name": "cap", "title": "Cap", "langs": {"en": {}},
        "accounts": [{"lang": "en", "platform": "youtube", "handle": "cap.en"},
                     {"lang": "en", "platform": "tiktok", "handle": "cap.en"}],
        "sources": {"queue": {"format": "posts-yml", "glob": "posts/*.yml"},
                    "state": [{"format": "targets-json", "glob": "state/ep*.json", "reasons": "state/status.md"}]}}
    if own_limit:
        project["buffer_daily_limit"] = own_limit
    write(root, "projects/cap/project.yml", project)

    def short(slug, number, at, state=None):           # a YouTube post, held off TikTok
        post(root, slug, number, en={"at": at}, hold=["en.tiktok"], state={"en.youtube": state} if state else None)

    def clip(slug, number, at, state=None):            # a TikTok post, held off YouTube
        post(root, slug, number, en={"at": at}, hold=["en.youtube"], state={"en.tiktok": state} if state else None)

    def sent(n, hours):
        return {"id": f"b{n}", "status": "sent", "sentAt": ago(hours=hours), "dueAt": ago(hours=hours),
                "link": f"https://x/{n}"}

    def waits_at(n, at):
        return {"id": f"b{n}", "status": "scheduled", "dueAt": at, "created": ago(hours=30)}

    def refused(n, hours, **more):                      # as scripts/status.py leaves it: the status, no reason
        return {"id": f"b{n}", "status": "error", "dueAt": ago(hours=hours), "created": ago(hours=30), **more}
    short("ep20-out", 20, ago(hours=20), sent(20, 20))                          # the one post of these 24 hours
    short("ep26-late", 26, ago(minutes=30), waits_at(26, ago(minutes=30)))      # due, no word yet: it met a full day
    short("ep21-a", 21, ahead(hours=2), waits_at(21, ahead(hours=2)))           # 22 h after ep20-out: no room
    short("ep22-b", 22, ahead(hours=5), waits_at(22, ahead(hours=5)))           # 25 h after it: goes out
    short("ep23-c", 23, ahead(hours=20))                                        # not at Buffer yet, 15 h after ep22-b
    short("ep24-d", 24, ahead(hours=30))                                        # 25 h after ep22-b: goes out
    post(root, "ep25-held", 25, en={"at": ahead(hours=6)}, hold=["youtube", "tiktok"])     # held: never Buffer's
    short("ep27-refused", 27, ago(hours=3), refused(27, 3))                     # its reason is in the table alone
    for k in range(1, 15):                                                      # 14 TikTok posts in 14 hours
        clip(f"ep{40 + k}-sent", 40 + k, ago(hours=k), sent(40 + k, k))
    clip("ep60-next", 60, ahead(hours=1), waits_at(60, ahead(hours=1)))         # the fifteenth: goes out
    clip("ep61-over", 61, ahead(hours=2))                                       # the sixteenth in 24 hours
    clip("ep62-clear", 62, ahead(hours=11))                                     # by then one has left the 24 hours
    clip("ep28-own-words", 28, ago(hours=2), refused(28, 2, error=REFUSED))     # the state file kept the reason
    clip("ep29-no-row", 29, ago(hours=4), refused(29, 4))                       # no reason anywhere
    clip("ep30-bar", 30, ago(hours=5), refused(30, 5))                          # a reason with a bar in it
    if table:
        write(root, "state/status.md", "\n".join([
            "# Post status " + ago(minutes=40), "", "| Episode | Target | Status | Error | When / link |",
            "|---|---|---|---|---|",
            "| ep20-out | en.youtube | error | a stale row: the state file says it went out |  |",
            "| ep21-a | en.youtube | scheduled | a word in the wrong cell | " + ahead(hours=2) + " |",
            "| ep27-refused | en.youtube | error | " + LIMIT_WORDS + " | " + ago(hours=3) + " |",
            "| ep28-own-words | en.tiktok | error | the table's words | " + ago(hours=2) + " |",
            "| ep30-bar | en.tiktok | error | Refused twice | once by the platform. | " + ago(hours=5) + " |"]) + "\n")
    bs.ROOT = root
    bs._REPO_FILES.clear()
    bs._REASONS.clear()


def build(name="demo"):
    p = bs.build_project({"name": name, "title": name.title(), "enabled": True}, online=False)
    return p, {f"{a['lang']}.{a['platform']}": a for a in p["accounts"]}


def minutes_from_now(iso_time):
    return round((bs.parse_time(iso_time) - NOW).total_seconds() / 60)


def backlog_warnings(p):
    return [w for w in bs.warnings([p], {}, {}) if "backlog" in w["text"]]


def main():
    tmp = tempfile.mkdtemp(prefix="hub-selftest-")
    root = os.path.join(tmp, "repo")
    try:
        # 1. the poster is on time: last reel 30 minutes ago, one every 120 minutes
        fixture(root)
        p, acc = build()
        en, ar, tt = acc["en.instagram"], acc["ar.instagram"], acc["en.tiktok"]
        bl = en.get("backlog") or {}
        check("backlog: 3 due now (held, failed, episode time), 2 later", (bl.get("due_now"), bl.get("later")) == (3, 2),
              bl)
        check("backlog: waiting is the whole backlog", en["waiting"] == 5, en["waiting"])
        check("backlog: the oldest goes first", (en["next_post"] or {}).get("slug") == "ep07-failed", en["next_post"])
        check("backlog: next post is one gap after the last one", minutes_from_now(en["next_post"]["at"]) == 90,
              en["next_post"])
        check("backlog: next post names its poster", en["next_post"].get("via") == "ig-direct")
        check("backlog: a failed try also counts as failed", en["failed_24h"] == 1, en["failed_24h"])
        check("backlog: second language, never posted this way, goes at the next run",
              (ar.get("backlog") or {}).get("due_now") == 1 and ar["waiting"] == 1
              and minutes_from_now(ar["next_post"]["at"]) == 0, ar.get("backlog"))
        check("other platforms keep the plain rule (time ahead or under 2 h old, holds apply)",
              tt["waiting"] == 3 and "backlog" not in tt and tt["next_post"]["slug"] == "ep10-episode-time",
              (tt["waiting"], tt["next_post"]))
        check("on time: no backlog warning", backlog_warnings(p) == [], backlog_warnings(p))
        texts = [w["text"] for w in bs.warnings([p], {}, {})]
        check("no 'nothing queued' for the backlog accounts", not any("instagram: nothing queued" in t for t in texts),
              texts)

        le = tt.get("last_error") or {}
        check("a saved Buffer error shows as its message, with the platform's words beside it",
              le.get("error", "").startswith("TikTok flagged this post") and "{" not in le.get("error", "")
              and le.get("detail", "").startswith("Failed to create media container"), le)
        check("a post handed to Buffer a day ahead fails at its time, not at the handover; the last error is the "
              "latest one, whatever the file order",
              tt["failed_24h"] == 2 and le.get("slug") == "ep02-refused-lately"
              and minutes_from_now(le.get("at")) == -60, (tt["failed_24h"], le))
        check("a post refused after the handover is a failure, not the next post",
              tt["waiting"] == 3 and tt["next_post"]["slug"] == "ep10-episode-time", (tt["waiting"], tt["next_post"]))
        check("the warning names the reason in one sentence",
              "Demo en tiktok: 2 failed post(s) in 24 h: 2 x TikTok flagged this post as potential spam and blocked it "
              "from publishing." in texts, texts)
        check("an error that is plain text stays as it is",
              bs.error_parts("container ERROR: not ready") == ("container ERROR: not ready", "")
              and bs.error_parts(None) == ("", ""))
        check("posts due in the last 72 hours are kept for the proof on the platform, for Instagram too (sent or "
              "handed over, at least 2 hours ago)",
              set(en.get("due_recent") or {}) == {"ep12-refused", "ep02-refused-lately", "ep06-buffer"}
              and set(tt.get("due_recent") or {}) == set(), (en.get("due_recent"), tt.get("due_recent")))
        rq = acc["ar.tiktok"]
        le = rq.get("last_error") or {}
        check("a refused post that got a new time stays a failure of the time it was due",
              rq["failed_24h"] == 1 and rq.get("requeued_24h") == 1 and le.get("requeued") is True
              and le.get("error") == "TikTok flagged this post as potential spam"
              and minutes_from_now(le.get("at")) == -240, (rq["failed_24h"], le))
        check("and it waits again at its new time", rq["waiting"] == 1 and rq["next_post"]["slug"] == "ep11-requeued"
              and minutes_from_now(rq["next_post"]["at"]) == 420, (rq["waiting"], rq["next_post"]))
        check("its warning says that it already has a new time",
              "Demo ar tiktok: 1 failed post(s) in 24 h: 1 x TikTok flagged this post as potential spam "
              "(1 already moved to a new time)" in texts, texts)
        check("a requeue note without a time is no failure (nothing to date it by)",
              bs.earlier_refusal({"previous_error": "refused"}) == ("refused", None)
              and bs.earlier_refusal({"status": "error", "error": "x"}) is None)

        # 2. git cannot say which videos exist: unknown counts as there (never an empty queue by mistake)
        bs._REPO_FILES["media"] = None
        _, acc = build()
        check("no git answer: the video without a file counts too", acc["en.instagram"]["backlog"]["due_now"] == 4,
              acc["en.instagram"]["backlog"])

        # 3. the poster is 30 minutes late: normal, no warning
        fixture(root, last_sent_minutes_ago=150)
        p, _ = build()
        check("30 minutes late: no warning", backlog_warnings(p) == [], backlog_warnings(p))

        # 4. 50 minutes late: a warning
        fixture(root, last_sent_minutes_ago=170)
        p, _ = build()
        w = backlog_warnings(p)
        check("50 minutes late: one warning for the account that posts", len(w) == 1 and w[0]["level"] == "warn"
              and "is 50 min late" in w[0]["text"] and "Demo en instagram: 3 posts wait" in w[0]["text"], w)

        # 5. a whole turn missed: an error
        fixture(root, last_sent_minutes_ago=250)
        p, _ = build()
        w = backlog_warnings(p)
        check("a missed turn: an error", len(w) == 1 and w[0]["level"] == "error" and "2 h 10 min late" in w[0]["text"],
              w)

        # 6. the poster is switched off: the platform is counted like any other
        fixture(root, direct=False)
        _, acc = build()
        en = acc["en.instagram"]
        check("poster off: plain rule again", "backlog" not in en and en["waiting"] == 3
              and en["next_post"]["slug"] == "ep10-episode-time", (en["waiting"], en["next_post"]))

        # 7. the platform's own list of uploads takes a finished post off the waiting list
        def account(*posts):
            acc = {"waiting": 0, "next_post": None}
            for slug, minutes in posts:
                bs.enqueue(acc, NOW + dt.timedelta(minutes=minutes), slug, "buffer")
            return acc
        acc = account(("due-50-min-ago", -50), ("in-2-hours", 120))
        bs.settle(acc, [NOW - dt.timedelta(minutes=48)])
        check("a due post that is on the account is out: the next post is the one after it",
              acc["waiting"] == 1 and acc["next_post"]["slug"] == "in-2-hours", acc)
        acc = account(("due-50-min-ago", -50), ("in-2-hours", 120))
        bs.settle(acc, [NOW - dt.timedelta(hours=5)])
        check("a due post that is not on the account stays the next post (and shows as late)",
              acc["waiting"] == 2 and acc["next_post"]["slug"] == "due-50-min-ago", acc)
        acc = account(("due-50-min-ago", -50))
        bs.settle(acc, [NOW - dt.timedelta(minutes=55)])
        check("the last waiting post went out: nothing is queued", acc["waiting"] == 0 and acc["next_post"] is None,
              acc)
        acc = account(("first", -100), ("second", -20), ("third", 200))
        bs.settle(acc, [NOW - dt.timedelta(minutes=97)])
        check("one upload settles one post only", acc["waiting"] == 2 and acc["next_post"]["slug"] == "second", acc)

        # 8. the platform's own list proves that a due post went out (TikTok's page, Instagram's media list)
        def t(**kw):
            return NOW - dt.timedelta(**kw)

        def due(*posts):
            return {"due_recent": {slug: bs.iso(t(minutes=m)) for slug, m in posts}, "on_x": {}}

        def gone(a, field="on_x"):
            return [m["slug"] for m in a[field]["missing"]]
        a = due(("there", 300), ("gone", 540))
        bs.judge(a, "on_x", [t(minutes=295), t(hours=30)], t(hours=72))
        check("a due post with an upload of its own is there, one without is missing",
              a["on_x"]["due"] == 2 and gone(a) == ["gone"], a["on_x"])
        a = due(("first", 300), ("second", 295))
        bs.judge(a, "on_x", [t(minutes=290)], t(hours=72))
        check("one upload stands for one due post only", gone(a) == ["second"], a["on_x"])
        a = due(("early", 300), ("late", 300))
        bs.judge(a, "on_x", [t(minutes=316), t(minutes=179)], t(hours=72))
        check("an upload counts from 15 minutes before the time to 2 hours after it", sorted(gone(a)) == ["early", "late"],
              a["on_x"])
        a = due(("just-before", 300), ("just-after", 300))
        bs.judge(a, "on_x", [t(minutes=314), t(minutes=181)], t(hours=72))
        check("14 minutes before and 119 minutes after both count", gone(a) == [], a["on_x"])
        a = due(("ten-minutes-into-the-list", 350), ("twenty-minutes-into-the-list", 340))
        bs.judge(a, "on_x", [], t(minutes=360))
        check("a post due in the first 15 minutes of the list is not judged (its upload may be just before the list)",
              a["on_x"]["due"] == 1 and gone(a) == ["twenty-minutes-into-the-list"]
              and minutes_from_now(a["on_x"]["judged_since"]) == -345, a["on_x"])
        a = due(("before-the-list", 1800), ("judged", 300))
        bs.judge(a, "on_x", [], t(hours=20))
        check("a post that was due before the list begins is not judged",
              a["on_x"]["due"] == 1 and gone(a) == ["judged"], a["on_x"])
        a = due(("three-days-back", 3600), ("recent", 300))
        bs.apply_instagram_media(a, [t(minutes=298), t(hours=10)], listed_all=True)
        check("Instagram, the whole account is listed: every post due in the last 72 hours is judged",
              a["on_instagram"]["due"] == 2 and gone(a, "on_instagram") == ["three-days-back"], a["on_instagram"])
        a = due(("before-the-oldest-listed", 3600), ("recent", 300))
        bs.apply_instagram_media(a, [t(minutes=298), t(hours=10)], listed_all=False)
        check("Instagram, only the newest posts are listed: nothing before the oldest of them is judged",
              a["on_instagram"]["due"] == 1 and gone(a, "on_instagram") == [], a["on_instagram"])
        row = {"lang": "ma", "platform": "instagram", "failed_24h": 0, "last_post": {"at": bs.iso(t(hours=1))},
               "next_post": {"at": bs.iso(NOW)},
               "on_instagram": {"due": 3, "missing": [{"slug": "ep1", "at": "2026-12-10T13:00:00Z"}]}}
        texts = [w["text"] for w in bs.warnings([{"name": "demo", "title": "Demo", "enabled": True, "accounts": [row]}],
                                                {}, {})]
        check("a post missing on Instagram is an error that names its time",
              texts == ["Demo ma instagram: 1 of the 3 posts due lately did not appear on Instagram within 2 hours of "
                        "their time (due Dec 10 13:00 UTC)"], texts)
        quiet = {"lang": "en", "platform": "tiktok", "failed_24h": 0, "last_post": {"at": bs.iso(t(hours=40))},
                 "next_post": {"at": bs.iso(NOW)}, "last_unconfirmed": {"at": bs.iso(t(hours=3))}}

        def silent(row):
            return [w["text"] for w in bs.warnings([{"name": "demo", "title": "Demo", "enabled": True,
                                                     "accounts": [row]}], {}, {})]
        check("a handed-over post counts as the last post only while the platform itself was not read",
              silent(quiet) == [] and silent({**quiet, "on_tiktok": {"seen_at": bs.iso(NOW), "missing": []}})
              == ["Demo en tiktok: nothing posted for 1 d 16 h"]
              and silent({**quiet, "on_tiktok": {"seen_at": bs.iso(NOW), "stale": True}}) == [],
              (silent(quiet), silent({**quiet, "on_tiktok": {"seen_at": bs.iso(NOW), "missing": []}})))
        vids = [{"id": str(i), "at": bs.iso(t(hours=h))} for i, h in enumerate((1, 5, 9, 20, 30, 50, 60))]

        def tiktok(reading):
            a = {"handle": "demo", "last_post": None, "posted_24h": 0, "waiting": 0, "next_post": None,
                 "due_recent": {"there": bs.iso(t(minutes=303)), "gone": bs.iso(t(hours=8)),
                                "before": bs.iso(t(hours=14))}}
            bs.apply_tiktok(a, {"seen_at": bs.iso(NOW), "followers": 10, **reading})
            return a["on_tiktok"]
        seen = tiktok({"videos": vids})
        check("TikTok: judged only since the fifth oldest listed video (pinned ones may be old)",
              seen.get("due") == 2 and [m["slug"] for m in seen.get("missing") or []] == ["gone"], seen)
        # what TikTok's page listed for Build-It English on Dec 10 2026 at 18:04:15 UTC, as seconds before that time:
        # ten videos and the account's own id. Six posts had gone out within one minute at 06:34; the newest upload
        # pushed one of those six off the list, and not the oldest of them
        listed = [106, 7286, 14565, 21734, 29056, 41352, 41383, 41384, 41388, 41392, 35400000]
        sent = {"ep134": 41314, "ep133": 41313, "ep138": 41299, "ep140": 41299.5, "ep141": 41298, "ep135": 41239,
                "ep131": 28999, "ep132": 21647, "ep136": 14495, "ep137": 7455}
        a = {"handle": "demo", "last_post": None, "posted_24h": 0, "waiting": 0, "next_post": None,
             "due_recent": {slug: bs.iso(t(seconds=sec)) for slug, sec in sent.items()}}
        bs.apply_tiktok(a, {"seen_at": bs.iso(NOW), "followers": 288,
                            "videos": [{"id": str(i), "at": bs.iso(t(seconds=sec))} for i, sec in enumerate(listed)]})
        check("six posts in one minute at the edge of TikTok's list raise no false alarm (the real case of Dec 10)",
              a["on_tiktok"]["due"] == 4 and a["on_tiktok"]["missing"] == [], a["on_tiktok"])
        check("TikTok: an old reading or a short list judges nothing",
              "missing" not in tiktok({"videos": vids, "stale": True}) and "missing" not in tiktok({"videos": vids[:4]}))

        # 9. views: what a new video gets, and videos that went out and were shown to almost nobody
        def vid(hours, views, title="a video"):
            return {"at": bs.iso(t(hours=hours)), "views": views, "link": f"https://example.com/{hours}", "title": title}
        # TikTok's page for Build-It English on Dec 10 2026 at 18:26 UTC: five videos, one every two hours, with 0 to 2
        # plays, and before them five of the six that went out in one minute, with about 106 each
        real = [vid(0.4, 1), vid(2.4, 0), vid(4.4, 0), vid(6.4, 2), vid(8.5, 0),
                vid(11.86, 119), vid(11.86, 110), vid(11.87, 103), vid(11.85, 102), vid(11.88, 106)]
        row = bs.reach_row("videos", real, 3)
        check("videos that went out and got no views are noticed (Build-It's English TikToks of Dec 10)",
              row.get("drop") == {"views": [0, 2], "hours": [4, 8], "before": 106, "videos_before": 5}, row.get("drop"))
        check("what a new video gets is the median of the newest ones that had time to be seen",
              row["videos"] == 8 and row["typical"] == 102 and row["views"][:3] == [0, 2, 0], row)
        fine = [vid(0.4, 0), vid(1, 0), vid(2, 1), vid(4, 60), vid(6, 0), vid(8, 2), vid(11, 119), vid(12, 110),
                vid(13, 103), vid(14, 102), vid(15, 106)]
        check("a video that is too new is not counted, and one of three with views is no drop",
              "drop" not in bs.reach_row("videos", fine, 3) and bs.reach_row("videos", fine, 3)["views"][0] == 60)
        small = [vid(4, 0), vid(6, 1), vid(8, 0), vid(11, 20), vid(12, 25), vid(13, 12), vid(14, 29)]
        check("no drop is called on an account whose videos never got 30 views", "drop" not in bs.reach_row("videos", small, 3))
        check("no drop is called with fewer than 4 videos to compare with",
              "drop" not in bs.reach_row("videos", real[2:5] + real[5:8], 3))
        pinned = [vid(30, 70), vid(54, 140), vid(78, 100), vid(24 * 18, 52500, "an old hit"), vid(24 * 19, 73400)]
        row = bs.reach_row("videos", pinned, 3)
        check("a pinned old hit is not what a new video gets, but it is the best one",
              row["typical"] == 100 and row["videos"] == 3 and row["best"]["views"] == 73400, row)
        # Yallah Say Morocco's Shorts on YouTube, Dec 10 2026: none of the three of Dec 9 was seen
        shorts = [vid(5, 70), vid(26, 0), vid(30, 0), vid(35, 0), vid(50, 0), vid(53, 0), vid(59, 132), vid(74, 79),
                  vid(77, 279), vid(83, 518)]
        top = [vid(24 * 18, 1424, "best ever"), vid(24 * 17, 1308), vid(24 * 16, 1305), vid(24 * 15, 1243)]
        row = bs.reach_row("shorts", shorts, 24, top)
        check("YouTube: a day's Shorts that nobody saw, against the ones before and the channel's best",
              (row.get("drop") or {}).get("views") == [0, 0] and (row.get("drop") or {}).get("before") == 79
              and row["typical"] == 0 and row.get("top_typical") == 1306 and row["best"]["title"] == "best ever", row)
        check("an account without view counts has no reach row", bs.reach_row("reels", [{"at": bs.iso(NOW)}], 24) is None)
        two = bs.reach_row("videos", [vid(5, 10), vid(9, 20), vid(1, 500)], 3)
        check("two videos are too few to say what a new one gets", two["typical"] is None and two["videos"] == 2, two)
        acc_row = {"lang": "en", "platform": "tiktok", "failed_24h": 0, "last_post": {"at": bs.iso(t(hours=1))},
                   "next_post": {"at": bs.iso(NOW)}, "reach": [bs.reach_row("videos", real, 3)]}
        check("the warning says how many views, how old, and what the ones before got",
              silent(acc_row) == ["Demo en tiktok: the last 3 videos got 0 to 2 views in their first 4 to 8 hours; "
                                  "the 5 before them got about 106"], silent(acc_row))
        acc_row["reach"] = [row]
        acc_row["platform"] = "youtube"
        check("three Shorts without a single view read as no views",
              silent(acc_row) == ["Demo en youtube: the last 3 Shorts got no views in their first 26 to 35 hours; "
                                  "the 5 before them got about 79"], silent(acc_row))
        page = ('<html><script id="__FRONTITY_CONNECT_STATE__" type="application/json">' + json.dumps({"source": {"data": {
            "/embed/@demo": {"userInfo": {"id": "7000000000000000001", "followerCount": 288, "heartCount": 1472},
                             "videoList": [{"id": "7717737329485434126", "desc": "A ceiling fan\n does not cool", "playCount": 1},
                                           {"id": "7717560045382257934", "desc": "", "playCount": 119},
                                           {"id": "7717560045382257935", "playCount": None}]}}}}) + "</script></html>")
        plays, likes = bs.tiktok_plays(page)
        check("TikTok: the plays of each listed video and the account's likes are read from the page's data block",
              plays == {"7717737329485434126": {"views": 1, "title": "A ceiling fan does not cool"},
                        "7717560045382257934": {"views": 119, "title": ""}} and likes == 1472, (plays, likes))
        check("TikTok: a page without that block, or with a broken one, gives no plays and no error",
              bs.tiktok_plays("<html>no data</html>") == ({}, None)
              and bs.tiktok_plays('<script id="__FRONTITY_CONNECT_STATE__">{"source": 5</script>') == ({}, None)
              and bs.tiktok_plays(None) == ({}, None))
        listed = [{"id": str(7717000000000000000 + i), "at": bs.iso(t(hours=h)), "views": v, "title": "x"}
                  for i, (h, v) in enumerate(((0.4, 1), (2.4, 0), (4.4, 0), (6.4, 2), (8.5, 0), (11.8, 119), (11.8, 110),
                                              (11.8, 103), (11.8, 102), (11.8, 106)))]

        def tiktok_account(reading):
            a = {"handle": "demo", "last_post": None, "posted_24h": 0, "waiting": 0, "next_post": None}
            bs.apply_tiktok(a, {"seen_at": bs.iso(NOW), "followers": 288, "likes": 1472, **reading})
            return a
        a = tiktok_account({"videos": listed})
        check("TikTok: a fresh reading puts the videos, their views and the drop on the account",
              len(a["recent"]) == 10 and a["recent"][0]["link"] == "https://www.tiktok.com/@demo/video/7717000000000000000"
              and a.get("likes") == 1472 and (a["reach"][0].get("drop") or {}).get("before") == 106, a.get("reach"))
        a = tiktok_account({"videos": listed, "stale": True})
        check("TikTok: an old reading gives no views (old counts would look like a drop)",
              "recent" not in a and "reach" not in a, a)
        a = tiktok_account({"videos": [{k: v[k] for k in ("id", "at")} for v in listed]})
        check("TikTok: without plays on the page the account is read as before", "recent" not in a and "on_tiktok" in a, a)

        # 10. the day in numbers: posted is not seen
        def ig(hours, views):
            return {"at": bs.iso(t(hours=hours)), "link": f"https://example.com/ig/{hours}", "views": views,
                    "reach": 0, "likes": 1, "comments": 0}
        old_hit = vid(24 * 13, 5000, "a hit of two weeks ago")
        demo = {"name": "demo", "title": "Demo", "enabled": True, "accounts": [
            # a channel: its Shorts and long videos apart, and its plain feed, which lists the same videos again
            {"lang": "en", "platform": "youtube",
             "shorts": {"recent": [vid(2, 3, "new short"), vid(5, 0), {**vid(20, 900, "a day's best"), "at": ago(hours=20)},
                                   vid(30, 70), old_hit,
                                   vid(24 * 15, 99999, "older than 14 days")],
                        "top": [vid(24 * 40, 123456, "the best ever, long ago")]},
             "long": {"recent": [vid(6, 7, "long one"), vid(48, 64)], "top": []},
             "recent": [vid(2, 3, "new short"), vid(6, 7, "long one")]},
            {"lang": "en", "platform": "tiktok",
             "recent": [vid(1, 1), vid(2.9, 2), vid(4, 9), vid(4.5, 10), vid(23.9, 400),
                        vid(23.9, 400, "pinned: listed twice"),
                        vid(24.1, 800), vid(-1, 77777, "tomorrow"),
                        {"at": bs.iso(t(hours=3)), "views": None, "link": "https://example.com/none", "title": "no count"},
                        {"at": None, "views": 50, "link": "https://example.com/undated", "title": "no time"}]},
            {"lang": "ar", "platform": "instagram", "recent": [ig(3.1, 1200), ig(10, 150), ig(26, 1800), ig(100, 2000)]},
            # a channel whose two lists could not be read: its plain feed stands in
            {"lang": "ar", "platform": "youtube", "recent": [vid(7, 40, "from the plain feed"), vid(50, 20)]}]}
        off = {"name": "off", "title": "Off", "enabled": False, "accounts": [
            {"lang": "en", "platform": "tiktok", "recent": [vid(2, 1000000, "switched off")]}]}
        day = bs.views_summary([demo, off])
        # last 24 hours: Shorts 3, 0, 900; long 7; TikTok 1, 2, 9, 10, 400; Instagram 1200, 150; plain feed 40
        check("the day: every video of the last 24 hours once, with its views so far",
              (day["videos_24h"], day["views_24h"]) == (12, 2722), (day["videos_24h"], day["views_24h"]))
        check("the day: the views that the 4 most viewed took", day["top4_views_24h"] == 1200 + 900 + 400 + 150,
              day["top4_views_24h"])
        # at least 3 hours old: 0, 900, 7, 9, 10, 400, 1200 (3.1 hours), 150, 40, and not the one of 2.9 hours;
        # under 10 views: 0, 7, 9
        check("the day: of the videos that are 3 hours old, the ones that stayed under 10 views",
              (day["settled_24h"], day["unseen_24h"]) == (9, 3), (day["settled_24h"], day["unseen_24h"]))
        check("the 5 most viewed of the last 14 days, the best first, each with its project, platform and kind",
              [(v["views"], v["platform"], v["lang"], v["kind"]) for v in day["top"]]
              == [(5000, "youtube", "en", "shorts"), (2000, "instagram", "ar", None), (1800, "instagram", "ar", None),
                  (1200, "instagram", "ar", None), (900, "youtube", "en", "shorts")]
              and day["top"][0] == {"project": "Demo", "platform": "youtube", "lang": "en", "kind": "shorts",
                                    "at": old_hit["at"], "views": 5000, "link": old_hit["link"],
                                    "title": "a hit of two weeks ago"}
              and day["top"][1]["title"] == "" and day["top"][4]["at"] == bs.iso(t(hours=20)), day["top"])
        check("no view counts anywhere: no day in numbers",
              bs.views_summary([off]) is None and bs.views_summary([]) is None
              and bs.views_summary([{"name": "x", "accounts": [{"lang": "en", "platform": "tiktok"},
                                                                {"lang": "en", "platform": "instagram",
                                                                 "recent": [{"at": bs.iso(NOW), "views": None}]}]}]) is None)
        quiet_day = bs.views_summary([{"name": "x", "accounts": [{"lang": "en", "platform": "tiktok",
                                                                 "recent": [vid(30, 12), vid(31, 12)]}]}])
        check("nothing new in 24 hours: zeros, and equal views list the older video first",
              (quiet_day["videos_24h"], quiet_day["views_24h"], quiet_day["top4_views_24h"], quiet_day["settled_24h"],
               quiet_day["unseen_24h"]) == (0, 0, 0, 0, 0) and [v["link"] for v in quiet_day["top"]]
              == ["https://example.com/31", "https://example.com/30"] and quiet_day["top"][0]["project"] == "x", quiet_day)

        # 11. Instagram: the caption is asked for with the views, and a refusal of either costs only that part.
        # A stand-in for scripts/ig_secret.py answers; no request leaves this machine and no secret is read
        asked = []

        def fake_graph(refuse):
            def graph(creds, method, path, token=None, **params):
                fields = params.get("fields", "")
                asked.append(fields)
                if path.endswith("/media"):
                    if any(word in fields for word in refuse):
                        raise RuntimeError("100/None (#100) a field that this token may not read")
                    post = {"id": "1", "permalink": "https://example.com/reel/1", "timestamp": bs.iso(t(hours=5)),
                            "media_product_type": "REELS", "like_count": 3, "comments_count": 0}
                    if "caption" in fields:
                        post["caption"] = "Lesson 7:\n  how to say   you are hungry " + "#darija " * 20
                    if "insights" in fields:
                        post["insights"] = {"data": [{"name": "views", "values": [{"value": 1200}]},
                                                     {"name": "reach", "values": [{"value": 0}]}]}
                    return {"data": [post]}
                if path.endswith("/content_publishing_limit"):
                    return {"data": [{"quota_usage": 1, "config": {"quota_total": 100}}]}
                return {"followers_count": 5, "media_count": 1}
            return graph

        class Creds:
            any_token = staticmethod(lambda: True)
            token_for = staticmethod(lambda handle=None: "not-a-token")

        def instagram(*refuse):
            fake = types.ModuleType("ig_secret")
            fake.load, fake.graph = Creds, fake_graph(refuse)
            fake.resolve_ids = lambda creds, handles, save=False: {h.lower(): "17" for h in handles}
            before, had = sys.modules.get("ig_secret"), os.environ.get("IG_ACCOUNTS")
            sys.modules["ig_secret"], os.environ["IG_ACCOUNTS"] = fake, "selftest"
            del asked[:]
            try:
                return bs.instagram_stats(["Demo"])["demo"]
            finally:
                sys.modules.pop("ig_secret", None)
                if before is not None:
                    sys.modules["ig_secret"] = before
                if had is None:
                    os.environ.pop("IG_ACCOUNTS", None)
                else:
                    os.environ["IG_ACCOUNTS"] = had
        row = instagram()
        check("Instagram: a post's title is its caption on one line, cut to 80 characters, beside its views",
              row["media"][0]["title"] == ("Lesson 7: how to say you are hungry " + "#darija " * 20)[:80]
              and row["media"][0]["views"] == 1200 and row["followers"] == 5
              and len([f for f in asked if "permalink" in f]) == 1, (row, asked))
        row = instagram("caption")
        check("Instagram: no caption allowed: the views are still read, the title is empty",
              row["media"][0]["title"] == "" and row["media"][0]["views"] == 1200
              and [("caption" in f, "insights" in f) for f in asked if "permalink" in f] == [(True, True), (False, True)],
              (row, asked))
        row = instagram("caption", "insights")
        check("Instagram: neither allowed: the posts are still listed, for the proof that a due post went out",
              row["media"][0]["title"] == "" and row["media"][0]["views"] is None
              and row["media"][0]["link"] == "https://example.com/reel/1" and len([f for f in asked if "permalink" in f]) == 3,
              (row, asked))

        # 12. reels that their project posts straight to Instagram (The Dark Told Me, "ig_direct": true)
        direct_fixture(root)
        p, acc = build("reels")
        en, ar, tt = acc["en.instagram"], acc["ar.instagram"], acc["en.tiktok"]

        def waits(a):
            return {slug: (round((when - NOW).total_seconds() / 60), via) for when, slug, via in a.get("queue_times") or []}
        check("direct reels wait on Instagram at their own time, each once, though Instagram is not in the list for "
              "Buffer; a reel named in both is counted once",
              waits(en) == {"late": (-60, "queue"), "started": (40, "meta-api"), "failed-early": (50, "queue"),
                            "own-time": (60, "queue"), "ahead": (180, "queue"), "both-lists": (300, "queue"),
                            "reel-only": (360, "queue")} and en["waiting"] == 7, (en["waiting"], waits(en)))
        check("a reel whose container is made waits for its time, in its poster's hands",
              waits(en).get("started") == (40, "meta-api"), waits(en).get("started"))
        check("a reel that is due with no word from its poster yet is the next post, and late",
              en["next_post"] == {"slug": "late", "at": bs.iso(t(hours=1)), "via": "queue"}, en["next_post"])
        check("a published reel is the last post and does not wait",
              (en["last_post"] or {}).get("slug") == "out" and en["posted_24h"] == 4 and "out" not in waits(en),
              (en["last_post"], en["posted_24h"]))
        le = en.get("last_error") or {}
        check("a failed try whose time has passed is a failure of that time, with the poster's own words, and not "
              "the next post",
              en["failed_24h"] == 1 and le == {"slug": "failed", "at": bs.iso(t(minutes=30)),
                                               "error": "container ERROR: the video could not be fetched"}
              and en.get("fail_reasons") == {"container ERROR: the video could not be fetched": 1}
              and "failed" not in waits(en), (en["failed_24h"], le, en.get("fail_reasons")))
        check("a failed try before the reel's time is no failure yet: the reel still waits",
              waits(en).get("failed-early") == (50, "queue"), waits(en).get("failed-early"))
        check("a failure of more than 24 hours ago is not counted", "failed-long-ago" not in waits(en)
              and en["failed_24h"] == 1, en["failed_24h"])
        check("reels that were due more than 2 hours ago with no word that they went out or failed are kept for "
              "the proof on the account, not older than 72 hours",
              {k: v for k, v in (en.get("due_recent") or {}).items() if "-by-" not in k and "trial" not in k}
              == {"out": bs.iso(t(hours=3)), "silent": bs.iso(t(hours=20)), "stuck": bs.iso(t(hours=16))},
              en.get("due_recent"))
        check("a Trial Reel that Meta's API published is not asked of the account's list; a plain reel published that "
              "way, the same mark sent through Buffer and a Trial Reel that never got out are",
              {k: v for k, v in en["due_recent"].items() if "-by-" in k or "trial" in k}
              == {"plain-by-meta": bs.iso(t(hours=12)), "trial-by-buffer": bs.iso(t(hours=7)),
                  "trial-stuck": bs.iso(t(hours=10))} and not {"trial-out", "trial-stuck"} & set(waits(en)),
              en.get("due_recent"))
        check("the other platforms of the same entries keep the plain rule: Buffer's list, nothing kept for the proof "
              "without a handover, no failure of the reel",
              set(waits(tt)) == {"late", "failed", "started", "failed-early", "buffer-only", "ahead", "both-lists",
                                 "own-time"} and tt["waiting"] == 8 and not tt.get("due_recent")
              and tt["failed_24h"] == 0, (tt["waiting"], waits(tt), tt.get("due_recent"), tt["failed_24h"]))
        check("an entry without the direct mark is not on Instagram, and an empty list for Buffer means no Buffer post",
              "buffer-only" not in waits(en) and "buffer-only" in waits(tt) and "reel-only" not in waits(tt)
              and "reel-only" in waits(en), (waits(en), waits(tt)))
        check("a platform's own time is read (at_tiktok), and the direct reel goes by the entry's time alone",
              waits(tt).get("own-time") == (540, "queue") and waits(en).get("own-time") == (60, "queue")
              and waits(en).get("reel-only") == (360, "queue"), (waits(tt).get("own-time"), waits(en).get("reel-only")))
        check("the second language is counted the same way", waits(ar) == {"ar-ahead": (120, "queue")}, waits(ar))
        texts = [w["text"] for w in bs.warnings([p], {}, {})]
        check("no 'nothing queued' while direct reels wait, and the failed reel is named with its reason",
              not any("instagram: nothing queued" in x for x in texts)
              and "Reels en instagram: 1 failed post(s) in 24 h: 1 x container ERROR: the video could not be fetched"
              in texts, texts)
        bs.settle(en, [t(minutes=58)])
        check("a due reel that is on the account already is out: the next post is the one that waits for its time",
              en["waiting"] == 6 and en["next_post"] == {"slug": "started", "at": bs.iso(NOW + dt.timedelta(minutes=40)),
                                                         "via": "meta-api"}, (en["waiting"], en["next_post"]))
        # the account's list as Meta might give it: every plain reel, and not the Trial Reel of 5 hours ago
        bs.apply_instagram_media(en, [t(minutes=58), t(hours=3), t(hours=7), t(hours=12)], listed_all=True)
        missing = [m["slug"] for m in en["on_instagram"]["missing"]]
        check("the account's own list decides: the published reels are there, the two without a word and the Trial "
              "Reel that never got out are missing, and the published Trial Reel that the list does not hold is no "
              "alarm",
              en["on_instagram"]["due"] == 6 and missing == ["silent", "stuck", "trial-stuck"], en["on_instagram"])
        texts = [w["text"] for w in bs.warnings([p], {}, {})]
        check("and they are reported as missing on Instagram",
              any(x.startswith("Reels en instagram: 3 of the 6 posts due lately did not appear on Instagram within "
                               "2 hours of their time") for x in texts), texts)
        check("Buffer's limit on that project: the reels that go straight to Instagram are not Buffer's, the reel that "
              "Buffer sent and the one it will get are, and the working lists stay out of the numbers file",
              acc["en.instagram"].get("buffer_limit") == {"per_24h": 50, "fullest_24h": 2, "refused": []}
              and acc["en.tiktok"].get("buffer_limit") == {"per_24h": 15, "fullest_24h": 8, "refused": []}
              and "buffer_limit" not in acc["ar.instagram"]
              and not any(k in a for a in acc.values() for k in ("buffer_out", "buffer_wait")),
              [a.get("buffer_limit") for a in acc.values()])

        # 9. a project that posts through Buffer alone: Buffer's reason for a refused post, and its daily limit
        limit_fixture(root)
        p, acc = build("cap")
        yt, tt = acc["en.youtube"], acc["en.tiktok"]
        texts = [w["text"] for w in bs.warnings([p], {}, {})]
        check("a post that Buffer refused at its time takes its reason from the poster's status table",
              yt["failed_24h"] == 1 and (yt.get("last_error") or {}).get("error") == LIMIT_WORDS
              and yt.get("fail_reasons") == {"The daily posting limit for this channel has been reached!": 1}
              and "Cap en youtube: 1 failed post(s) in 24 h: 1 x The daily posting limit for this channel has been "
                  "reached!" in texts, (yt["failed_24h"], yt.get("last_error"), yt.get("fail_reasons")))
        check("the state file's own words win over the table, a reason with a bar in it is read whole, a post with no "
              "reason anywhere says so, and the row of a post that went out is not a failure",
              tt["failed_24h"] == 3 and tt.get("fail_reasons") == {
                  "TikTok flagged this post as potential spam and blocked it from publishing.": 1,
                  "Refused twice | once by the platform.": 1, "no reason recorded": 1}
              and yt["last_post"]["slug"] == "ep20-out", (tt["failed_24h"], tt.get("fail_reasons"), yt["last_post"]))

        said = {(slug, lang, platform): ev["error"] for slug, lang, platform, ev in bs.events_from_state(
            {"format": "targets-json", "glob": "state/ep*.json", "reasons": "state/status.md"})}
        check("the table speaks only for a post that its state file calls failed: not for one that went out, and not "
              "for one that waits",
              said[("ep20-out", "en", "youtube")] is None and said[("ep21-a", "en", "youtube")] is None
              and said[("ep27-refused", "en", "youtube")] == LIMIT_WORDS, said)

        def turned_away(a):
            return [(r["slug"], r["after"]) for r in (a.get("buffer_limit") or {}).get("refused") or []]
        check("YouTube, one post in 24 hours: a post 22 h after the last one will be refused and one 25 h after it "
              "goes out; a refused post does not count, so the next one is judged by the last that went out; a post "
              "that is not at Buffer yet counts and a held one does not",
              yt["buffer_limit"]["per_24h"] == 1 and yt["buffer_limit"]["fullest_24h"] == 1
              and turned_away(yt) == [("ep26-late", "ep20-out"), ("ep21-a", "ep20-out"), ("ep23-c", "ep22-b")],
              yt.get("buffer_limit"))

        def due(hours):
            return f"{NOW + dt.timedelta(hours=hours):%b %-d %H:%M}"
        check("the warning names the posts that can still be moved, each with the post that takes its place, and "
              "leaves out the one whose time has passed",
              f"Cap en youtube: Buffer sends 1 post on this channel in 24 hours and will refuse 2 that wait: ep21-a "
              f"(due {due(2)} UTC, 22 h after ep20-out), ep23-c (due {due(20)} UTC, 15 h after ep22-b)" in texts,
              [x for x in texts if "Buffer sends" in x])
        check("TikTok, fifteen posts in 24 hours: the fifteenth goes out, the sixteenth will be refused, and a later "
              "one goes out because an old one has left its 24 hours",
              tt["buffer_limit"] == {"per_24h": 15, "fullest_24h": 15, "refused": [
                  {"slug": "ep61-over", "at": bs.iso(NOW + dt.timedelta(hours=2)), "after": "ep60-next",
                   "after_at": bs.iso(NOW + dt.timedelta(hours=1))}]}
              and f"Cap en tiktok: Buffer sends 15 posts on this channel in 24 hours and will refuse 1 that waits: "
                  f"ep61-over (due {due(2)} UTC, 1 h after ep60-next)" in texts, tt.get("buffer_limit"))
        t0 = NOW.replace(microsecond=0)
        cut = bs.buffer_forecast([(t0, "out")], [(t0 + dt.timedelta(hours=24, minutes=4), "close"),
                                                 (t0 + dt.timedelta(hours=24, minutes=6), "clear"),
                                                 (t0, "same-minute")], 1)
        check("the 24 hours are counted with five minutes to spare: 24 h 4 min after a post is too close, 24 h 6 min "
              "is clear, and a post in the same minute as one that went out is refused",
              ([r["slug"] for r in cut[0]], cut[1]) == (["same-minute", "close"], 1), cut)
        check("nothing waits: nothing to say; two posts fit a limit of two; and a post whose time has passed is not "
              "judged by one that went out after it",
              bs.buffer_forecast([(t0, "out")], [], 1) == ([], 0)
              and bs.buffer_forecast([], [(t0, "a"), (t0 + dt.timedelta(hours=1), "b")], 2) == ([], 2)
              and bs.buffer_forecast([(t0, "out")], [(t0 - dt.timedelta(hours=1), "late")], 1) == ([], 1))
        near = bs.buffer_forecast([(t0, "out")], [(t0 + dt.timedelta(minutes=40), "soon")], 1)[0]
        check("a post that comes less than an hour after the one in its way is described in minutes",
              [bs.refusal_words(r) for r in near]
              == [f"soon (due {t0 + dt.timedelta(minutes=40):%b %-d %H:%M} UTC, 40 min after out)"], near)

        limit_fixture(root, own_limit={"youtube": 2})
        p, acc = build("cap")
        yt = acc["en.youtube"]
        check("a project's own limit is used (two on YouTube): the late post went out, so it is the one in the way",
              yt["buffer_limit"]["per_24h"] == 2 and yt["buffer_limit"]["fullest_24h"] == 2
              and turned_away(yt) == [("ep21-a", "ep26-late"), ("ep23-c", "ep22-b")]
              and acc["en.tiktok"]["buffer_limit"]["per_24h"] == 15, yt.get("buffer_limit"))

        limit_fixture(root, table=False)
        p, acc = build("cap")
        check("without a status table the refused post is still counted, with no reason",
              acc["en.youtube"]["failed_24h"] == 1
              and acc["en.youtube"].get("fail_reasons") == {"no reason recorded": 1},
              acc["en.youtube"].get("fail_reasons"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    bad = [n for n, ok in checks if not ok]
    print(f"\n{len(checks) - len(bad)} of {len(checks)} checks passed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
