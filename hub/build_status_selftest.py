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
  - YouTube does not give a channel's subscriber count on every read (whole builds of a made-up hub, with a stand-in
    for the network): a channel that gave none keeps its last saved reading, with the time of that reading, a mark
    and the reason, so the audience total does not jump; a day keeps the reading that one of its builds made, and a
    reading kept from an earlier day is never saved as today's or used to say how the count moved; a channel whose
    last saved reading is two days old raises one line
  - a count that a channel page hides from the reader is still read: one wrapped in marks for the reading direction
    or written with a space that does not break (as characters or spelled out), one in data that is written in hex
    codes, and one that is both. Taking these away never makes a count out of other words. The build's log says what
    such a count stood behind, and for a page that gives no count it says how often the page holds the word
    "subscriber", which known parts it has and the text around the word, with unseen characters made visible, so
    that a change of YouTube's page can be read there. None of the page's text goes into the numbers file
  - the form that those notes showed on Dec 17 2026 is read: a count that the page names only in a label for screen
    readers, beside the number of videos ("76 subscribers, 218 videos"), also a large count written with a letter
    or a word, and also behind hex codes or hidden marks. Only a label that starts with a count is read, labels
    that name different counts give none, and one of the older forms on the same page is read as before. The
    build's log says that the count stood in a label
  - a backlog poster that takes a turn only every so often (turn_minutes in the project's backlog entry: Build-It's
    Instagram sends one reel every 8 hours, but its workflow looks about every 2.5 hours) is not called late while a
    reel only waits for that turn: the warning comes a turn and 45 minutes after the reel's time, the error after two
    turns, a reel's own time counts when it is the later one, and a project that names no turn keeps the plain rule
  - a workflow that only its own run starts again (restarts_itself in the project file) raises one line as soon as no
    run of it is going, because nothing starts it any more. A run that is going or waiting, an older run that still
    sleeps behind a short one started by hand, the ten minutes after the last run ended, a list that could not be
    read and a switched-off project raise none, and a failed last run gives this one line, not two. Its list of runs
    is read 20 back, not 5, so that six short runs started by hand do not hide the run that waits
  - a queue or state folder may hold files that are not a post's (another tool's notes without targets, a list, a
    bare value): they are skipped, the build goes on and no count changes. So a project's state glob can name every
    file of the folder, and a post whose file has another name (a pilot) is read like the rest
  - a queued TikTok or Instagram post that is 30 minutes past its time, and that no state file says a poster took,
    is named in an error with its time and how late the oldest one is, for 72 hours (Dec 17 2026: a poster refused
    a whole day's posts over a hashtag count, its runs ended green, and nothing said so). Not before 30 minutes, not
    a held post, not one with any word from its poster (waiting, sent, refused, a container made, an id at Buffer),
    not a platform that is posted from a backlog by its own rules, not YouTube, not a reel that its project posts
    straight to Instagram, not a post whose own time on that platform is still ahead. A post that was refused and
    given a new time counts again once that time has passed without a new handover. While such a post waits, the
    account is not said to have "nothing queued"
  - the pace that the hub asks of every account (projects.yml, hub: pace, in posts a day) is counted on what the
    platform itself lists as out in the account's last 48 hours: an upload 2 minutes inside those hours counts, one
    2 minutes outside does not. One post short is not said, two are (a line that names the count and the pace), and a
    channel's long videos are judged apart from its Shorts. A list that starts inside those hours (a full list, or
    TikTok's page from its fifth oldest entry on) gives "at least" and no line; a list that was not read in this build
    gives no count and no line. Nothing is said before an account's pace is two days old (pace_from in its project's
    file: a day for all its accounts or one per platform), nor for a switched-off project, a platform that names no
    day, or a hub that asks no pace. Whole builds of the made-up hub read the lists of Shorts and long videos through
    the stand-in network; the working lists never reach the numbers file
  - every warning line has a kind, an owner (the project whose poster or routine it is about: for a workflow's line
    under the hub, the one switched-on project that names the workflow, else the hub) and a key made of its project,
    what it is about and its kind. The key stays the same while the text's numbers change, and no two lines of a
    build share one. An online build also says since when each line stands: the build that first raised it, kept
    while builds go on raising it, also when it was away for up to 90 minutes (a page that gave no answer); after
    that it is a new line. What is kept lives in one place in the saved history, moves into the newest day, and
    leaves the day's other numbers alone; saved rows that cannot be read count as never seen; a build without the
    network dates nothing and leaves the saved history as it is
"""
import contextlib
import datetime as dt
import io
import json
import os
import re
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


# A made-up channel page for each of the two forms of the count that the hub's reader looks for, and one without it
YT_OLD_PAGE = ('<html><head><title>En - YouTube</title></head><script>var ytInitialData = {"header":'
               '{"c4TabbedHeaderRenderer":{"subscriberCountText":{"accessibility":{"accessibilityData":{"label":'
               '"76 subscribers"}},"simpleText":"76 subscribers"}}}};</script></html>')
YT_NEW_PAGE = ('<html><head><title>Ar - YouTube</title></head><script>var ytInitialData = {"header":'
               '{"pageHeaderRenderer":{"metadataParts":[{"text":{"content":"%s subscribers"}},{"text":{"content":'
               '"54 videos"}}]}}};</script></html>')
YT_NO_COUNT = "<html><head><title>Before you continue\n to YouTube</title></head>" + "x" * 3000 + "</html>"
NO_COUNT_WORDS = "no count on the page (3 KB, title: Before you continue to YouTube)"
NOT_ASKED = "not asked: the channel's feed gave no answer"
# Channel pages whose count the reader does not see as the page comes, in each of the ways that it takes away: marks
# for the reading direction and a space that does not break (as characters, and spelled out), and through hex_coded
# data written in hex codes. And a page that says a lot about subscribers and names no count that can be read.
YT_MARKED_PAGE = YT_NEW_PAGE.replace("%s subscribers", "\u200e%s\u00a0subscribers\u200f")
YT_SPELLED_PAGE = YT_NEW_PAGE.replace("%s subscribers", "\\u2068%s\\u202Fsubscribers\\u2069")
YT_TALK_PAGE = ('<html><head><title>Ma - YouTube</title></head><script>var ytInitialData = {"header":'
                '{"pageHeaderViewModel":{"metadataRows":[{"metadataParts":[{"text":{"content":'
                '"@ma \u2022 57\u00a0abonn\u00e9s"}}]}]}},"tabs":[{"title":"Road to 1000 subscribers"},{"title":'
                '"Join 5,000 subscribers today"},{"note":"subscriberCountZEBRA"},{"label":"Subscribe"},{"k":'
                '"12 Subscribers joined, SUBSCRIBER wall"}]};</script></html>')
TALK_WORDS = "no count on the page (0 KB, title: Ma - YouTube)"


# The form of Dec 17 2026: the count stands only in a label for screen readers, beside the number of videos and after
# the label of a video's views; the word "subscriber" stands nowhere else on the page
YT_LABEL_PAGE = ('<html><head><title>Pa - YouTube</title></head><script>var ytInitialData = {"contents":'
                 '{"metadataRows":[{"metadataParts":[{"text":{"content":"1"},"accessibilityLabel":"1 view"}]}]},'
                 '"header":{"pageHeaderViewModel":{"metadataParts":[{"text":{"content":"x","attachmentRuns":'
                 '[{"alignment":"ALIGNMENT_VERTICAL_CENTER"}]},"accessibilityLabel":"%s, 218 videos","leadingIcon":'
                 '{"height":12}}]}}};</script></html>')
LABEL_NOTE = "the count is in a label for screen readers"


def page_read(page):
    """What the reader gives for a channel whose page is this text, and its note for the log."""
    real, bs.http_get = bs.http_get, (lambda url, headers=None, timeout=20: (200, page))
    try:
        return bs.youtube_subscribers("UCx"), bs._YT_PAGE.get("UCx")
    finally:
        bs.http_get = real


def page_notes(said):
    """language -> the page note that a build printed under that channel's line (None when it printed none)."""
    out, lang = {}, None
    for line in said.splitlines():
        m = re.match(r"\s+(\w\w) youtube\s", line)
        if m:
            lang = m.group(1)
            out[lang] = None
        elif lang and line.strip().startswith("page note: "):
            out[lang] = line.strip()[len("page note: "):]
    return out


def hex_coded(page):
    """The page with every brace, quote and backslash written as a hex code, the way a page carries data as text."""
    return re.sub(r'[{}"\\]', lambda m: "\\x%02x" % ord(m.group(0)), page)
YT_FEED = ('<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015" '
           'xmlns:media="http://search.yahoo.com/mrss/"><entry><yt:videoId>v1</yt:videoId><title>One</title>'
           '<link rel="alternate" href="https://www.youtube.com/watch?v=v1"/><published>%s</published><media:group>'
           '<media:community><media:statistics views="5"/></media:community></media:group></entry></feed>')
YT_ENTRY = ('<entry><yt:videoId>v%d</yt:videoId><title>Video %d</title><link rel="alternate" href="https://www.youtube.'
            'com/watch?v=v%d"/><published>%s</published><media:group><media:community><media:statistics views="5"/>'
            '</media:community></media:group></entry>')
CHANNELS = {"en": "UCen", "ar": "UCar", "ma": "UCma", "pa": "UCpa"}


def feed_of(times):
    """A feed as YouTube gives it, with one video for each of the given times."""
    return YT_FEED.split("<entry>")[0] + "".join(YT_ENTRY % (i, i, i, at) for i, at in enumerate(times)) + "</feed>"


class Web:
    """Stands in for bs.http_get, so nothing leaves the machine: each made-up channel's page as given, a feed of one
    video for every channel and list (none for a channel named in no_feed; for a list named in `feeds` the videos
    of the times given there, or no answer where it gives None), GitHub's list of runs for a workflow named in `runs`
    (as many as the address asks for), and nothing at any other address. It keeps the addresses that were asked,
    never the headers."""

    def __init__(self, pages, no_feed=(), runs=None, feeds=None):
        self.pages, self.no_feed, self.runs, self.feeds, self.asked = pages, no_feed, runs or {}, feeds or {}, []

    def __call__(self, url, headers=None, timeout=20):
        self.asked.append(url)
        if "/actions/workflows/" in url:
            name = url.split("/actions/workflows/")[1].split("/")[0]
            if name not in self.runs:
                return 404, ""
            return 200, json.dumps({"workflow_runs": page_of(self.runs[name], url)})
        if "/feeds/videos.xml" in url and url.rsplit("=", 1)[-1] in self.feeds:
            times = self.feeds[url.rsplit("=", 1)[-1]]
            return (0, "timed out") if times is None else (200, feed_of(times))
        if "/feeds/videos.xml" in url:
            down = any(url.endswith("channel_id=" + CHANNELS[lang]) for lang in self.no_feed)
            return (0, "timed out") if down else (200, YT_FEED % ago(days=2))
        for lang, answer in self.pages.items():
            if url.endswith("/channel/" + CHANNELS[lang]):
                return answer
        return 404, ""


def page_of(runs, url):
    """The first page of a list of runs as GitHub gives it: as many as per_page in the address says (30 without)."""
    asked = re.search(r"[?&]per_page=(\d+)", url)
    return runs[:int(asked.group(1)) if asked else 30]


def hub_fixture(root, history=None, extra=None, hub=None):
    """A made-up hub as bs.main() reads it: one project with four YouTube channels (and the settings in `extra`),
    the saved history, and the hub's own settings in `hub`."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    write(root, "projects.yml", {**({"hub": hub} if hub else {}),
                                 "projects": [{"name": "yt", "title": "Yt", "enabled": True}]})
    write(root, "projects/yt/project.yml", {
        "name": "yt", "title": "Yt", "langs": {lang: {} for lang in CHANNELS},
        "accounts": [{"lang": lang, "platform": "youtube", "handle": f"yt.{lang}", "id": cid}
                     for lang, cid in CHANNELS.items()], **(extra or {})})
    write(root, "budgets/elevenlabs.yml", {"plan": "none"})
    write(root, "hub/youtube-timetable.yml", {"slots": []})
    if history is not None:
        write(root, "status/history.json", history)
    bs.ROOT, bs.OUT = root, os.path.join(root, "status", "dashboard.json")
    bs._REPO_FILES.clear()
    bs._REASONS.clear()


def hub_build(pages, no_feed=(), show=False, runs=None, feeds=None, offline=False):
    """One whole build of the made-up hub (bs.main, as the workflow "Hub status" runs it) with no key in its
    environment: (the numbers file, its accounts by language, the saved history, the stand-in network), and with
    `show` also what the build printed. `runs` is what GitHub lists for each workflow that it knows, `feeds` what
    YouTube lists in the feeds named there. With `offline` the build is told not to use the network at all."""
    web, real, argv, said = Web(pages, no_feed, runs, feeds), bs.http_get, sys.argv, io.StringIO()
    env = {k: os.environ.pop(k, None) for k in ("HUB_OFFLINE", "HUB_TIKTOK", "IG_ACCOUNTS", "ELEVENLABS_API_KEY")}
    os.environ["HUB_TIKTOK"], bs.http_get, sys.argv = "0", web, argv[:1] + ["--print"]
    if offline:
        os.environ["HUB_OFFLINE"] = "1"
    try:
        with contextlib.redirect_stdout(said):
            bs.main()
    finally:
        bs.http_get, sys.argv = real, argv
        os.environ.pop("HUB_TIKTOK", None)
        os.environ.pop("HUB_OFFLINE", None)
        os.environ.update({k: v for k, v in env.items() if v is not None})
    data = bs.load_json(bs.OUT)
    out = data, {a["lang"]: a for a in data["projects"][0]["accounts"]}, bs.load_history(), web
    return (*out, said.getvalue()) if show else out


def hub_day(days_back, hour=None):
    """A day of the hub's own calendar, as history names it; with an hour, that time of that day."""
    d = dt.date.fromisoformat(bs.hub_today()) - dt.timedelta(days=days_back)
    return d.isoformat() if hour is None else bs.iso(dt.datetime.combine(d, dt.time(hour), bs.hub_zone()))


def subscriber_checks(root):
    """YouTube's subscriber counts, through whole builds of a made-up hub."""
    utc, key = dt.timezone.utc, "yt.%s.youtube"
    today, now = bs.hub_today(), bs.iso(NOW)

    def reading(a):
        return a.get("subscribers"), a.get("subscribers_at"), a.get("subscribers_stale"), a.get("subscribers_error")

    def saved(hist, lang, day=today):
        row = (hist.get(day) or {}).get(key % lang) or {}
        return row.get("subscribers"), row.get("subscribers_at")
    # the day's first build: two channels give their count, one page has none, one channel's feed is down
    hub_fixture(root)
    data, acc, hist, web = hub_build({"en": (200, YT_OLD_PAGE), "ar": (200, YT_NEW_PAGE % "1.2K"),
                                      "ma": (200, YT_NO_COUNT), "pa": (200, YT_NEW_PAGE % "64")}, no_feed=("pa",))
    check("a count that YouTube gave is published with the time of its reading and no mark, in both forms of the "
          "count that the reader looks for",
          reading(acc["en"]) == (76, now, None, None) and reading(acc["ar"]) == (1200, now, None, None),
          (reading(acc["en"]), reading(acc["ar"])))
    check("a channel that was never read stays empty and says why: a page without a count is named by its size and "
          "title, and a channel whose feed gave no answer is not asked for its page",
          reading(acc["ma"]) == (None, None, None, NO_COUNT_WORDS)
          and reading(acc["pa"]) == (None, None, None, NOT_ASKED)
          and not any(u.endswith("/channel/UCpa") for u in web.asked), (reading(acc["ma"]), reading(acc["pa"])))
    check("the day's history keeps each count that was read with its time, and none for a channel that gave none",
          saved(hist, "en") == (76, now) and saved(hist, "ar") == (1200, now)
          and saved(hist, "ma") == (None, None) and key % "ma" in hist[today], hist.get(today))
    # the next build of the same day: the two that were read give nothing now, the other two give their count
    data, acc, hist, web = hub_build({"en": (200, YT_NO_COUNT), "ar": (429, "slow down"),
                                      "ma": (200, YT_NEW_PAGE % "57"), "pa": (200, YT_NEW_PAGE % "64")})
    check("a channel that gives no count in this build keeps its last reading, with the time of that reading, the "
          "mark and the reason of this build",
          reading(acc["en"]) == (76, now, True, NO_COUNT_WORDS) and reading(acc["ar"]) == (1200, now, True, "HTTP 429"),
          (reading(acc["en"]), reading(acc["ar"])))
    check("so the audience does not jump: every channel that was read once has its count in the numbers file",
          sum(a["subscribers"] or 0 for a in acc.values()) == 76 + 1200 + 57 + 64,
          [reading(a)[0] for a in acc.values()])
    check("a build that could not read a count leaves the day's earlier reading in the history, beside the numbers "
          "that it did read",
          saved(hist, "en") == (76, now) and saved(hist, "ar") == (1200, now) and saved(hist, "ma") == (57, now)
          and hist[today][key % "en"].get("recent_views") == 5, hist.get(today))
    # a day later. The readings above are yesterday's now; the first one is known by its day alone, as the history
    # that was saved before Dec 15 2026 is
    old = {**hist[today], key % "en": {"subscribers": 76, "recent_views": 5}}
    for lang in ("ar", "ma", "pa"):
        old[key % lang] = {**old[key % lang], "subscribers_at": hub_day(1, hour=12)}
    hub_fixture(root, {hub_day(7): {key % "en": {"subscribers": 70}, key % "ar": {"subscribers": 1000}},
                       hub_day(1): old})
    data, acc, hist, web = hub_build({"en": (200, YT_NO_COUNT), "ar": (200, YT_NEW_PAGE % "1.3K"),
                                      "ma": (500, "broken"), "pa": (200, YT_NEW_PAGE % "65")}, no_feed=("pa",))
    check("a reading kept from an earlier day shows that day (the time when the history has it), also for a channel "
          "that was not asked",
          reading(acc["en"]) == (76, hub_day(1), True, NO_COUNT_WORDS)
          and reading(acc["ma"]) == (57, hub_day(1, hour=12), True, "HTTP 500")
          and reading(acc["pa"]) == (64, hub_day(1, hour=12), True, NOT_ASKED), [reading(a) for a in acc.values()])
    check("a reading kept from an earlier day is never saved as today's: the day's history holds only what was read "
          "today",
          saved(hist, "ar") == (1300, now) and all(saved(hist, lang) == (None, None) for lang in ("en", "ma", "pa"))
          and hist[today][key % "en"].get("recent_views") == 5 and saved(hist, "en", hub_day(1)) == (76, None),
          hist.get(today))
    check("how a count moved is said only from a reading of today: a channel read today against yesterday and "
          "seven days ago, and nothing for a reading kept from yesterday",
          (acc["ar"].get("change_1d"), acc["ar"].get("change_7d")) == (100, 300)
          and not any(k in acc[lang] for lang in ("en", "ma", "pa") for k in ("change_1d", "change_7d")),
          [(a.get("change_1d"), a.get("change_7d")) for a in acc.values()])
    check("a reading of yesterday raises no warning", not [w for w in data["warnings"] if "subscribers" in w["text"]],
          data["warnings"])
    # later that day the first channel gives its count again, and the one that was read this morning gives none
    data, acc, hist, web = hub_build({"en": (200, YT_NEW_PAGE % "80"), "ar": (0, "timed out"),
                                      "ma": (200, YT_NEW_PAGE % "57"), "pa": (200, YT_NEW_PAGE % "65")})
    check("when YouTube gives the count again, the mark and the reason are gone and the day has its reading",
          reading(acc["en"]) == (80, now, None, None) and saved(hist, "en") == (80, now)
          and (acc["en"].get("change_1d"), acc["en"].get("change_7d")) == (4, 10),
          (reading(acc["en"]), hist.get(today)))
    check("a count kept from an earlier build of today still says how it moved, and a read with no answer at all "
          "says so",
          reading(acc["ar"]) == (1300, now, True, "no answer")
          and (acc["ar"].get("change_1d"), acc["ar"].get("change_7d")) == (100, 300), reading(acc["ar"]))
    # channels that YouTube has not given for days: two last read four days ago, one yesterday
    hub_fixture(root, {hub_day(4): {key % "en": {"subscribers": 70}, key % "ma": {"subscribers": 50}},
                       hub_day(1): {key % "ar": {"subscribers": 40}}})
    data, acc, hist, web, said = hub_build({"en": (429, "slow down"), "ar": (200, YT_NO_COUNT),
                                            "ma": (429, "slow down"), "pa": (200, YT_NEW_PAGE % "64")}, show=True)
    age = NOW - bs.reading_time(hub_day(4))
    lines = [w for w in data["warnings"] if "subscribers" in w["text"]]
    check("channels whose count was not read for days raise one line for the hub, with their names, the age of the "
          "oldest reading and its reason; a channel read yesterday is not in it",
          [(w["level"], w["project"], w["text"]) for w in lines] == [
              ("warn", "hub", f"YouTube subscribers of 2 channels (Yt en, Yt ma): the last saved reading is "
                              f"{age.days} d {age.seconds // 3600} h old, so an old count is shown (HTTP 429)")]
          and reading(acc["ar"]) == (40, hub_day(1), True, NO_COUNT_WORDS), lines)
    check("the build's own log names each channel's count, the reading it was kept from and the reason",
          f"subscribers 70 (kept from {hub_day(4)}): HTTP 429" in said and "subscribers 64\n" in said
          and f"subscribers 40 (kept from {hub_day(1)}): {NO_COUNT_WORDS}" in said,
          [x.strip() for x in said.splitlines() if "subscribers" in x])

    def channel(lang, hours, why="HTTP 429"):          # a row as the build leaves it, read that many hours ago
        return {"lang": lang, "platform": "youtube", "failed_24h": 0, "last_post": {"at": now}, "next_post": None,
                "subscribers": 5, "subscribers_at": ago(hours=hours), "subscribers_stale": True,
                "subscribers_error": why}
    rows = [channel("en", 47, "HTTP 500"), channel("ar", 49), {**channel("ma", 49), "subscribers_stale": None}]
    hub = {"name": "yt", "title": "Yt", "enabled": True, "accounts": rows}
    lines = [w["text"] for w in bs.warnings([hub], {}, {})]
    check("the line is drawn at 48 hours since the reading, and a count that was read in this build is never in it",
          lines == ["YouTube subscribers of 1 channel (Yt ar): the last saved reading is 2 d 1 h old, so an old count "
                    "is shown (HTTP 429)"], lines)
    rows.append(channel("pa", 75, "no answer"))
    lines = [w["text"] for w in bs.warnings([hub], {}, {})]
    check("the line starts with the channel that was not read for the longest time, and gives that age and reason",
          lines == ["YouTube subscribers of 2 channels (Yt pa, Yt ar): the last saved reading is 3 d 3 h old, so an "
                    "old count is shown (no answer)"], lines)
    # the rules themselves, on plain data
    en = {"lang": "en", "platform": "youtube", "subscribers": None, "subscribers_error": "HTTP 500"}
    tiktok = {"lang": "en", "platform": "tiktok", "subscribers": None, "subscribers_error": "HTTP 500"}
    idle = {"lang": "ar", "platform": "youtube", "subscribers": None}
    read = {"lang": "pa", "platform": "youtube", "subscribers": 5, "subscribers_at": now, "subscribers_error": "?"}
    bs.keep_subscribers([{"name": "yt", "accounts": [en, tiktok, idle, read]}], {
        hub_day(-1): {key % "en": {"subscribers": 99}},                      # a day that has not come: not a reading
        today: {key % "en": {"subscribers": True}, "yt.en.tiktok": {"subscribers": 9}, key % "ar": {"subscribers": 9},
                key % "pa": {"subscribers": 9}},
        hub_day(1): {key % "en": {"subscribers": "76"}}, hub_day(2): "not a day's numbers",
        hub_day(4): {key % "en": {"subscribers": 70}}, hub_day(9): {key % "en": {"subscribers": 60}}})
    check("the kept reading is the newest saved number of that channel: text, a yes or no, a day that has not come "
          "and another account's numbers are passed over; an account that was not asked and a count that was read "
          "in this build are left alone",
          reading(en) == (70, hub_day(4), True, "HTTP 500") and reading(tiktok) == (None, None, None, "HTTP 500")
          and reading(idle) == (None, None, None, None) and reading(read) == (5, now, None, "?"),
          (reading(en), reading(tiktok), reading(idle), reading(read)))
    check("a reading known by its day alone counts as made at the end of that day in the hub's time zone, winter and "
          "summer, and a reading with its time counts from that time",
          bs.reading_time("2026-12-10") == dt.datetime(2026, 12, 11, 8, tzinfo=utc)
          and bs.reading_time("2026-07-01") == dt.datetime(2026, 7, 2, 7, tzinfo=utc)
          and bs.reading_time("2026-12-15T07:30:00Z") == dt.datetime(2026, 12, 15, 7, 30, tzinfo=utc)
          and bs.reading_time("2026-13-45") is None and bs.reading_time(None) is None,
          (bs.reading_time("2026-12-10"), bs.reading_time("2026-07-01")))
    try:                                                # half past eleven in the evening in the hub's time zone
        bs.NOW = dt.datetime(2026, 12, 15, 7, 30, tzinfo=utc)
        evening = bs.hub_today()
    finally:
        bs.NOW = NOW
    check("the day of a reading, and the day that history files a build under, is the hub's day, not the day in UTC",
          bs.reading_day("2026-12-15T07:30:00Z") == "2026-12-14"
          and bs.reading_day("2026-12-15T08:30:00Z") == "2026-12-15"
          and bs.reading_day("2026-12-10") == "2026-12-10" and bs.reading_day(None) is None
          and evening == "2026-12-14" and bs.hub_today() == today,
          (bs.reading_day("2026-12-15T07:30:00Z"), bs.reading_day("2026-12-15T08:30:00Z"), evening))


def hidden_count_checks(root):
    """A subscriber count that the channel page hides, and what the build's log says about a page."""
    read, notes = page_read, page_notes
    marks, codes = "hidden marks or spaces", "hex codes"
    marked, spelled = read(YT_MARKED_PAGE % "77"), read(YT_SPELLED_PAGE % "1.2K")
    check("a count wrapped in marks for the reading direction and written with a space that does not break is read, "
          "whether those stand in the page as characters or spelled out",
          marked[0] == (77, None) and spelled[0] == (1200, None), (marked, spelled))
    coded, both, old = (read(hex_coded(page)) for page in (YT_NEW_PAGE % "64", YT_SPELLED_PAGE % "2,345", YT_OLD_PAGE))
    check("a count in a page whose data is written in hex codes is read, in both forms of the count, and also when "
          "it is wrapped in spelled-out marks as well",
          coded[0] == (64, None) and both[0] == (2345, None) and old[0] == (76, None), (coded, both, old))
    alone = [read(hex_coded(page))[0] for page in ('{"subscriberCountText":{"simpleText":"76"}}',
                                                   '{"content":"1.2K subscribers"}', '{"label":"64 subscribers"}')]
    check("each form of the count is looked for in the page as the steps leave it, not in the page as it came",
          alone == [(76, None), (1200, None), (64, None)], alone)
    plain = read(YT_NEW_PAGE % "64"), read(YT_OLD_PAGE)
    check("the note for the log says what such a count stood behind, and a count that is read from the page as it "
          "came leaves no note",
          (marked[1], spelled[1]) == (f"the count stood behind {marks}",) * 2
          and (coded[1], old[1]) == (f"the count stood behind {codes}",) * 2
          and both[1] == f"the count stood behind {codes} and {marks}"
          and plain == (((64, None), None), ((76, None), None)), (marked[1], spelled[1], coded[1], both[1], plain))
    busy = read(YT_NEW_PAGE % "64" + "<p>a\u00a0b \u200e c</p><script>var q = '\\x22'</script>")
    check("a count that stands in plain sight is read from the page as it came, with no note, also when the page "
          "holds hidden marks and hex codes somewhere else", busy == ((64, None), None), busy)
    mixed = YT_MARKED_PAGE % "64" + "<script>var q = '\\x22'</script>"
    apart = read(mixed), read(hex_coded(YT_NEW_PAGE % "64") + "<p>a\u00a0b</p>")
    check("the note names only what had to go: a count behind marks on a page with hex codes elsewhere stood behind "
          "the marks, and a count in coded data on a page with an odd space elsewhere stood behind the codes",
          apart == (((64, None), f"the count stood behind {marks}"), ((64, None), f"the count stood behind {codes}"))
          and [away for away, _ in bs.page_forms(mixed)] == [[], [marks], [codes], [codes, marks]], apart)
    talk = ['{"title":"Road to 1000 subscribers"}', '{"content":"Join 5,000 subscribers today"}',
            '{"content":"57\u00a0abonn\u00e9s"}', '{"content":"\u200esubscribers"}', '{"content":"12 subscribed"}',
            '{"content":"\\u200e 9 subscribers"}', '{"content":"9 \u200fsubscribers of 12"}', YT_TALK_PAGE]
    got = [read(wrap(page))[0][0] for page in talk for wrap in (str, hex_coded)]
    check("taking these away never makes a count out of other words: a title that names a number of subscribers, a "
          "line that starts or ends with other words, a count in another language, the word alone",
          got == [None] * (2 * len(talk)), got)
    forms = {name: list(bs.page_forms(page)) for name, page in (
        ("plain", YT_NEW_PAGE % "64"), ("marked", YT_MARKED_PAGE % "64"), ("coded", hex_coded(YT_NEW_PAGE % "64")),
        ("both", hex_coded(YT_SPELLED_PAGE % "64")))}
    check("the page is read again only when a step changes it, and what comes out of the steps is the plain page",
          {name: [away for away, _ in rows] for name, rows in forms.items()} == {
              "plain": [[]], "marked": [[], [marks]], "coded": [[], [codes]], "both": [[], [codes], [codes, marks]]}
          and all(rows[-1][1] == YT_NEW_PAGE % "64" for rows in forms.values())
          and forms["both"][1][1] == YT_SPELLED_PAGE % "64",
          {name: [away for away, _ in rows] for name, rows in forms.items()})
    check("a hex code is a backslash, an x and two hex digits: nothing else is written out",
          bs.unhex("\\x41\\x4a\\x4A \\x4 \\xZZ x41 \\\\x \\u0041") == "AJJ \\x4 \\xZZ x41 \\\\x \\u0041",
          bs.unhex("\\x41\\x4a\\x4A \\x4 \\xZZ x41 \\\\x \\u0041"))
    every = ("a\u200eb\u200fc\u202ad\u202be\u202cf\u202dg\u202eh\u2066i\u2067j\u2068k\u2069l\u00a0m\u2009n\u202fo"
             "|\\u200E|\\u2069|\\u00A0|\\u202f|\\u0026|\\u2022|\u2022|\u00e9")
    check("every mark for the reading direction goes and every odd space becomes a plain one, as a character and "
          "spelled out in either case; any other character stays, spelled or not",
          list(bs.page_forms(every))[-1] == ([marks], "abcdefghijkl m n o||| | |\\u0026|\\u2022|\u2022|\u00e9"),
          list(bs.page_forms(every))[-1])
    # what the log says about a page that gave no count
    check("a page that gave no count is described by how often it holds the word, and the place of the word is shown "
          "with the text around it; a page without the word says so and shows no place",
          bs.page_hint('ab "5 subscribers!" cd') == '"subscriber" 1 time; parts: none; near the word: '
                                                      '"ab \\"5 subscribers!\\" cd"'
          and bs.page_hint("nothing here, only a Subscribe button") == '"subscriber" 0 times; parts: none',
          (bs.page_hint('ab "5 subscribers!" cd'), bs.page_hint("nothing here, only a Subscribe button")))
    check("at the word itself a character that the eye does not see shows as its code, and one that the page spells "
          "out shows with a doubled backslash",
          bs.page_hint('"\u200e77\u00a0subscribers"') == '"subscriber" 1 time; parts: none; near the word: '
                                                         '"\\"\\u200e77\\u00a0subscribers\\""'
          and bs.page_hint('"\\u200e77 subscribers"') == '"subscriber" 1 time; parts: none; near the word: '
                                                        '"\\"\\\\u200e77 subscribers\\""',
          (bs.page_hint('"\u200e77\u00a0subscribers"'), bs.page_hint('"\\u200e77 subscribers"')))
    block = "x" * 45 + "subscriberKEY" + "y" * 55          # a place whose surroundings are the same each time
    many = block * 3 + "".join(f"<{n} Subscribers>" + "-" * 70 for n in range(1, 9))
    first = '"' + "y" * 37 + "<1 Subscribers>" + "-" * 48 + '"'
    later = ['"' + "-" * 37 + f"<{n} Subscribers>" + "-" * 48 + '"' for n in range(2, 7)]
    check("the word is counted in any case of its letters; a place is shown with 40 characters before the word and "
          "60 from it on, the places with a number just before the word come first, and no more than six are shown",
          bs.page_hint(many) == '"subscriber" 11 times; parts: none; near the word: ' + " | ".join([first] + later),
          bs.page_hint(many))
    few = block * 3 + "<1 subscribers>"
    check("a place whose text repeats is shown once, after the places that have a number",
          bs.page_hint(few) == '"subscriber" 4 times; parts: none; near the word: "' + "y" * 37 + '<1 subscribers>" | "'
          + "x" * 40 + "subscriberKEY" + "y" * 47 + '"', bs.page_hint(few))
    rows = 'metadataRows":[{"content":"\u200e57\u00a0subs"},{"spelled":"\\u00a0"}]}}'
    said = bs.page_hint('{"ytInitialData":1,"pageHeaderViewModel":{"' + rows + "z" * 300 + "metadataRows again")
    check("the parts that a page is known by are named, and what follows the first metadataRows is shown, 240 "
          "characters of it; a character that the eye does not see shows as its code, and one that the page itself "
          "spells out shows with a doubled backslash, so the two cannot be mixed up",
          said == '"subscriber" 0 times; parts: ytInitialData, pageHeaderViewModel, metadataRows; after metadataRows: '
                  '"metadataRows\\":[{\\"content\\":\\"\\u200e57\\u00a0subs\\"},{\\"spelled\\":\\"\\\\u00a0\\"}]}}'
                  + "z" * (240 - len(rows)) + '"' and len(rows) == 61 and said.isascii()
          and bs.page_hint("metadataRows!") == '"subscriber" 0 times; parts: metadataRows; after metadataRows: '
                                               '"metadataRows!"', said)
    said = bs.page_hint("c4TabbedHeaderRenderer consent.youtube.com says unusual traffic "
                        + hex_coded('{"a":"12 subscribers left"}'))
    check("a page whose data is written in hex codes is described with the codes written out, and says that it was "
          "coded; the old header, a consent page and a refusal are named as parts too",
          said == '"subscriber" 1 time; parts: c4TabbedHeaderRenderer, consent.youtube.com, unusual traffic, hex '
                  'codes; near the word: "utube.com says unusual traffic {\\"a\\":\\"12 subscribers left\\"}"',
          said)
    far = "9" + "." * 13 + "subscribers" + " " * 80 + "8" + "." * 12 + "subscribers"
    check("a number counts as just before the word when at most 12 other characters stand between them",
          bs.page_hint(far).split("near the word: ")[1].startswith('"' + " " * 27 + "8" + "." * 12 + "subscribers"),
          bs.page_hint(far))
    crowd = "".join(f"[{'abcdefghij'[n // 10 % 10]}{'abcdefghij'[n % 10]}{'abcdefghij'[n // 100]} subscriber]"
                    + "-" * 90 for n in range(399)) + "<7 subscribers>" + "-" * 90 + "<8 subscribers>"
    said = bs.page_hint(crowd)
    check("every place of the word is counted, and the first 400 are looked at for the places to show: a number at "
          "the 400th place is shown first, one at the 401st is not shown",
          said.startswith('"subscriber" 401 times; parts: none; near the word: "' + "-" * 37 + "<7 subscribers>"
                          + "-" * 48 + '" | "[aaa subscriber]' + "-" * 49 + '" | "')
          and "<8 subscribers>" not in said and said.count(" | ") == 5, said[:260])
    # whole builds: the notes are in the build's log, under the channel's line, and nowhere in the numbers file
    hub_fixture(root)
    data, acc, hist, web, said = hub_build({"en": (200, YT_OLD_PAGE), "ar": (200, YT_MARKED_PAGE % "1.2K"),
                                            "ma": (200, YT_TALK_PAGE),
                                            "pa": (200, hex_coded(YT_NEW_PAGE % "64"))}, show=True)
    told = notes(said)
    check("a build reads the hidden counts like the plain one, and a page that names no count gives the same reason "
          "in the numbers file as before",
          [acc[lang].get("subscribers") for lang in CHANNELS] == [76, 1200, None, 64]
          and acc["ma"].get("subscribers_error") == TALK_WORDS and not acc["ar"].get("subscribers_error"),
          [(acc[lang].get("subscribers"), acc[lang].get("subscribers_error")) for lang in CHANNELS])
    check("the build's log has a page note under each channel whose count was hidden or missing, and none under a "
          "channel that was read plainly",
          (told["en"], told["ar"], told["pa"]) == (None, f"the count stood behind {marks}",
                                                   f"the count stood behind {codes}")
          and told["ma"] == bs.page_hint(YT_TALK_PAGE) and said.count("page note: ") == 3, told)
    check("the note on the page without a count names the word five times, the page's parts, the places with a number "
          "first, and the channel's line of numbers with its unseen space made visible",
          told["ma"].startswith('"subscriber" 5 times; parts: ytInitialData, pageHeaderViewModel, metadataRows; near '
                                'the word: "\\"}}]}]}},\\"tabs\\":[{\\"title\\":\\"Road to 1000 subscribers\\"}')
          and "ZEBRA" in told["ma"] and '57\\u00a0abonn\\u00e9s' in told["ma"].split("after metadataRows: ")[1],
          told["ma"])
    kept = json.dumps([data, hist], ensure_ascii=False)
    check("none of a page's text goes into the numbers file or the saved history: not the note, not a word of it",
          not any(word in kept for word in ("ZEBRA", "page note", "stood behind", "abonn", "near the word")),
          [word for word in ("ZEBRA", "page note", "stood behind", "abonn", "near the word") if word in kept])
    data, acc, hist, web, said = hub_build({"en": (200, YT_TALK_PAGE), "ar": (200, YT_MARKED_PAGE % "1.2K"),
                                            "ma": (200, YT_NEW_PAGE % "57"), "pa": (429, "slow down")},
                                           no_feed=("ar",), show=True)
    told = notes(said)
    check("a note belongs to one build's read: a channel that is not asked in the next build, one that gives its "
          "count plainly now and one whose page did not come have none, and the one that gives no count now has it",
          (told["ar"], told["ma"], told["pa"]) == (None, None, None) and told["en"] == bs.page_hint(YT_TALK_PAGE)
          and (acc["ar"].get("subscribers"), acc["ar"].get("subscribers_stale")) == (1200, True)
          and acc["en"].get("subscribers") == 76 and acc["ma"].get("subscribers") == 57, told)


def label_checks(root):
    """The form of Dec 17 2026: a subscriber count that the page names only in a label for screen readers."""
    read, notes = page_read, page_notes
    got = [read(YT_LABEL_PAGE % words) for words in ("76 subscribers", "1 subscriber")]
    check("a count that the page names only in a label for screen readers, beside the number of videos, is read, one "
          "subscriber too, and the note for the log says that it stood in a label",
          got == [((76, None), LABEL_NOTE), ((1, None), LABEL_NOTE)], got)
    large = {words: read(YT_LABEL_PAGE % words)[0][0] for words in (
        "1.2K subscribers", "1.02 thousand subscribers", "2 million subscribers", "1.5 billion subscribers",
        "3M subscribers", "4B subscribers", "12,345 subscribers")}
    check("a large count in such a label is read whether it is written with a letter or with a word",
          list(large.values()) == [1200, 1020, 2000000, 1500000000, 3000000, 4000000000, 12345], large)
    hidden = YT_LABEL_PAGE % "\u200e76\u00a0subscribers"
    coded, marked, mixed = read(hex_coded(YT_LABEL_PAGE % "76 subscribers")), read(hidden), read(hex_coded(hidden))
    check("a label in data that is written in hex codes, or with hidden marks around its count, or both, is read "
          "too, and the note names both the label and what it stood behind",
          coded == ((76, None), LABEL_NOTE + " and stood behind hex codes")
          and marked == ((76, None), LABEL_NOTE + " and stood behind hidden marks or spaces")
          and mixed == ((76, None), LABEL_NOTE + " and stood behind hex codes and hidden marks or spaces"),
          (coded, marked, mixed))
    other = ['"About 76 subscribers, 218 videos"', '"76 subscribers and 218 videos"', '"76 subscribed, 218 videos"',
             '"76 thousands subscribers, 218 videos"', '"76 views"', '"subscribers, 218 videos"',
             '"7 6 subscribers, 2 videos"', '"1.2.3K subscribers, 2 videos"']
    got = [read('{"accessibilityLabel":' + words + "}")[0][0] for words in other]
    got += [read(page)[0][0] for page in ('{"title":"76 subscribers, 218 videos"}',
                                          '{"label":"76 subscribers, 218 videos"}',
                                          '{"ariaLabel":"76 subscribers, 218 videos"}')]
    check("only a label that starts with a count and then ends or goes on with a comma is read, and only under the "
          "label's own name: other words before or after the count, a number that is no count, or the same words "
          "under another name give none", got == [None] * (len(other) + 3), got)
    ends = read('{"accessibilityLabel":"1.02 thousand subscribers"}')
    check("a label that ends with the count is read", ends == ((1020, None), LABEL_NOTE), ends)
    two = '{"a":{"accessibilityLabel":"%s, 9 videos"},"b":{"accessibilityLabel":"%s, 218 videos"}}'
    same, differ = read(two % ("76 subscribers", "76 subscribers")), read(two % ("1.2M subscribers", "76 subscribers"))
    check("labels that name the same count give it; labels that name different counts give none, because nothing "
          "says which one is this channel's, and the note for the log shows both places",
          same == ((76, None), LABEL_NOTE) and differ[0] == (None, "no count on the page (0 KB, title: none)")
          and differ[1].startswith('"subscriber" 2 times; parts: none; near the word: "{\\"a\\":{\\"accessibilityLabel'
                                   '\\":\\"1.2M subscribers, 9 videos\\"}')
          and "76 subscribers, 218 videos" in differ[1], (same, differ))
    odd = read(two % ("1.2.3K subscribers", "76 subscribers"))
    check("a label whose number cannot be read counts as a different one: the page gives no count",
          odd[0] == (None, "no count on the page (0 KB, title: none)") and odd[1].startswith('"subscriber" 2 times; '),
          odd)
    both = read('{"content":"80 subscribers"},' + YT_LABEL_PAGE % "76 subscribers")
    words = read('{"subscriberCountText":{"simpleText":"many subscribers"}},' + YT_LABEL_PAGE % "76 subscribers")
    check("where the page still has one of the older forms, that one is read as before and no note is left; where "
          "the older form holds words that are no count, the label is read",
          both == ((80, None), None) and words == ((76, None), LABEL_NOTE), (both, words))
    hub_fixture(root)
    data, acc, hist, web, said = hub_build({"en": (200, YT_OLD_PAGE), "ar": (200, YT_LABEL_PAGE % "1.2K subscribers"),
                                            "ma": (200, hex_coded(YT_LABEL_PAGE % "57 subscribers")),
                                            "pa": (200, two % ("1.2M subscribers", "64 subscribers"))}, show=True)
    told, today, now = notes(said), bs.hub_today(), bs.iso(NOW)
    check("a build reads the label's count like any other: it is in the numbers file with the time of its reading "
          "and no mark, the day's history keeps it, and a channel whose labels disagree stays empty with the usual "
          "reason",
          [acc[lang].get("subscribers") for lang in CHANNELS] == [76, 1200, 57, None]
          and [acc["ar"].get(k) for k in ("subscribers_at", "subscribers_stale", "subscribers_error")] == [
              now, None, None]
          and [(hist[today]["yt.%s.youtube" % lang].get("subscribers"), hist[today]["yt.%s.youtube" % lang].get(
              "subscribers_at")) for lang in ("ar", "ma", "pa")] == [(1200, now), (57, now), (None, None)]
          and acc["pa"].get("subscribers_error") == "no count on the page (0 KB, title: none)",
          [(acc[lang].get("subscribers"), acc[lang].get("subscribers_error")) for lang in CHANNELS])
    check("the build's log says under each channel where its count stood: nothing for an older form, the label, the "
          "label behind hex codes, and the places of the word for the channel whose labels disagree",
          (told["en"], told["ar"], told["ma"]) == (None, LABEL_NOTE, LABEL_NOTE + " and stood behind hex codes")
          and told["pa"].startswith('"subscriber" 2 times; ') and said.count("page note: ") == 3, told)


def turn_fixture(root, late, turn=None, gap=480, own_time=False):
    """A made-up project that sends one reel per gap from a backlog. The last reel went out one gap and `late` minutes
    ago and a reel waits whose time passed long before, so that reel is `late` minutes late. With own_time the last
    reel went out long ago and the waiting reel's own time was `late` minutes ago. `turn` is how often the poster
    takes a turn (turn_minutes). Its workflow ig.yml is one that only its own run starts again."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    write(root, "config.yml", {"ig": {"direct": True, "gap_minutes": gap, "first_episode": 1}})
    backlog = {"platform": "instagram", "glob": "posts/ep*.yml", "settings": "config.yml", "key": "ig",
               "via": "ig-direct", **({"turn_minutes": turn} if turn else {})}
    write(root, "projects/turn/project.yml", {
        "name": "turn", "title": "Turn", "langs": {"en": {}},
        "accounts": [{"lang": "en", "platform": "instagram", "handle": "turn.en"}],
        "workflows": ["ig.yml"], "restarts_itself": {"ig.yml": "the reels"},
        "sources": {"queue": {"format": "posts-yml", "glob": "posts/*.yml"},
                    "state": [{"format": "targets-json", "glob": "state/ep*.json"}], "backlog": backlog}})
    long_ago = 3000
    post(root, "ep01-sent", 1, date=day(9), en={}, state={"en.instagram": {
        "via": "ig-direct", "status": "sent", "link": "https://x/1",
        "sentAt": ago(minutes=gap + (long_ago if own_time else late))}})
    post(root, "ep02-waits", 2, date=day(9), en={"at": ago(minutes=late if own_time else late + long_ago)})
    bs.ROOT = root
    bs._REPO_FILES.clear()
    bs._REASONS.clear()


def listed(*runs):
    """GitHub's list of a workflow's runs, newest first, from (status, conclusion, minutes since it last changed)."""
    return [{"status": status, "conclusion": conclusion, "updated_at": ago(minutes=m), "created_at": ago(minutes=m + 9),
             "run_started_at": ago(minutes=m + 8), "html_url": f"https://x/run/{i}", "event": "workflow_dispatch"}
            for i, (status, conclusion, m) in enumerate(runs)]


def poster_checks(root):
    """A poster that takes a turn only every so often, and a workflow that only its own run starts again."""
    def late_line(late, **how):
        turn_fixture(root, late, **how)
        p, acc = build("turn")
        w = backlog_warnings(p)
        return (w[0]["level"], w[0]["text"]) if len(w) == 1 else (None, w), acc["en.instagram"]
    start = "Turn en instagram: 1 post waits in the backlog and the next one is "
    turned = " late (its poster takes a turn about every 150 min): no turn has posted it"
    (level, text), en = late_line(190, turn=150)
    check("a reel that only waits for its poster's next turn is not late: no line 3 h 10 min after its time, with a "
          "turn every 2.5 hours", level is None and text == [] and en["backlog"].get("turn_minutes") == 150
          and (en["backlog"]["due_now"], minutes_from_now(en["backlog"]["next"])) == (1, -190), (text, en["backlog"]))
    (level, text), _ = late_line(200, turn=150)
    check("a turn and 45 minutes after its time: a warning that names the turn",
          (level, text) == ("warn", start + "3 h 20 min" + turned), (level, text))
    (level, text), _ = late_line(295, turn=150)
    (level2, text2), _ = late_line(305, turn=150)
    check("just under two turns it is still a warning, after two turns an error",
          (level, text) == ("warn", start + "4 h 55 min" + turned)
          and (level2, text2) == ("error", start + "5 h 5 min" + turned), (level, text, level2, text2))
    (level, text), en = late_line(200, turn=150, own_time=True)
    (level2, text2), en2 = late_line(100, turn=150, own_time=True)
    check("a reel whose own time comes later than one gap after the last reel is judged by its own time",
          (level, text) == ("warn", start + "3 h 20 min" + turned) and minutes_from_now(en["backlog"]["next"]) == -200
          and level2 is None and text2 == [] and minutes_from_now(en2["backlog"]["next"]) == -100,
          (level, text, en["backlog"], text2))
    (level, text), en = late_line(50)
    (level2, _), _ = late_line(475)
    (level3, text3), _ = late_line(485)
    check("a project that names no turn keeps the plain rule: 45 minutes late is a warning, a whole gap an error",
          (level, text) == ("warn", start + "50 min late (one is due every 480 min): its poster has not run")
          and "turn_minutes" not in en["backlog"] and level2 == "warn"
          and (level3, text3) == ("error", start + "8 h 5 min late (one is due every 480 min): its poster has not run"),
          (level, text, en["backlog"], level2, level3, text3))

    # a reel that was skipped by hand: its poster leaves it out (scripts/ig.py pending()), so it is no backlog
    turn_fixture(root, 10, turn=150)
    post(root, "ep03-skipped", 3, date=day(9), en={"at": ago(days=2)}, state={"en.instagram": {
        "via": "skipped-by-hand", "status": "skipped", "note": "skipped by hand; removing this entry puts it back"}})
    bs._REPO_FILES.clear()
    p, acc = build("turn")
    en = acc["en.instagram"]
    check("a reel marked skipped in its state file is left out of the backlog, as its poster leaves it out: one reel "
          "waits, not two, and no line is raised for the skipped one",
          (en["backlog"]["due_now"], en["backlog"]["later"], en["waiting"]) == (1, 0, 1)
          and (en["next_post"] or {}).get("slug") == "ep02-waits" and en["failed_24h"] == 0
          and backlog_warnings(p) == [], (en["backlog"], en["waiting"], en["next_post"], backlog_warnings(p)))

    # the workflow that only its own run starts again: the reels are on time here, so every line is about the workflow
    turn_fixture(root, 10, turn=150)
    p, _ = build("turn")
    ended, url = bs.iso(NOW - dt.timedelta(minutes=40)), "https://x/last"
    done = {"last": ended, "conclusion": "success", "url": url, "event": "workflow_dispatch", "failures_of_last5": 0}
    going = {"since": bs.iso(NOW - dt.timedelta(minutes=30)), "url": "https://x/now"}

    def chain(row, project=p):
        return [w for w in bs.warnings([project], {} if row is None else {"ig.yml": row}, {}) if "ig.yml" in w["text"]]
    w = chain({**done, "active": 0})
    check("a workflow that only its own run starts again has no run going: one error for its project, with what "
          "stops and when its last run ended",
          p["restarts_itself"] == {"ig.yml": "the reels"} and len(w) == 1
          and (w[0]["level"], w[0]["project"], w[0].get("link")) == ("error", "turn", url)
          and w[0]["text"] == "workflow ig.yml is not running, and only its own run starts the next one. Stopped "
                              f"with it: the reels (its last run ended {ended})", w)
    check("a run that is going, and a first run that has not finished: no line",
          chain({**done, "active": 1, "running": going}) == []
          and chain({"last": None, "active": 1, "running": going}) == [])
    check("an older run that still waits behind a short run started by hand: no line",
          chain({**done, "active": 1}) == [], chain({**done, "active": 1}))
    w = chain({**done, "conclusion": "failure", "failures_of_last5": 1, "active": 0})
    check("its last run failed and none is going: this one line, not a second one about the failure",
          len(w) == 1 and w[0]["text"].endswith(f"Stopped with it: the reels (its last run failed {ended})"), w)
    w = chain({**done, "last": bs.iso(NOW - dt.timedelta(minutes=15)), "active": 0})
    check("the last run ended five minutes ago: the next one may not be listed yet, so no line; after a quarter of an "
          "hour there is one",
          chain({**done, "last": bs.iso(NOW - dt.timedelta(minutes=5)), "active": 0}) == [] and len(w) == 1, w)
    w = chain({"last": None, "active": 0})
    check("a workflow that never ran is named too, and a list that could not be read or was not asked (a build "
          "without the network) raises no line",
          len(w) == 1 and w[0]["text"].endswith("Stopped with it: the reels (it has never run)")
          and chain({"error": "HTTP 502"}) == [] and chain(None) == [], w)
    plain = {**p, "restarts_itself": {}}
    w = chain({**done, "conclusion": "failure", "failures_of_last5": 1, "active": 0}, plain)
    check("a switched-off project raises none, and a workflow that is not named keeps the plain rules: no line when "
          "its last run was fine, the failure line when it failed",
          chain({**done, "active": 0}, {**p, "enabled": False}) == [] and chain({**done, "active": 0}, plain) == []
          and len(w) == 1 and w[0]["text"] == f"workflow ig.yml: last run failed ({ended})", w)

    # GitHub's list of runs, as the build reads it
    def read(code, runs=None, deep=()):
        real = bs.http_get
        bs.http_get = lambda url, headers=None, timeout=20: (
            code, json.dumps({"workflow_runs": page_of(runs or [], url)}))
        try:
            return bs.workflow_runs(["ig.yml"], deep)["ig.yml"]
        finally:
            bs.http_get = real
    a = read(200, listed(("in_progress", None, 1), ("completed", "success", 130)))
    b = read(200, listed(("completed", "success", 3), ("in_progress", None, 60)))
    c = read(200, listed(("queued", None, 0), ("completed", "failure", 1)))
    check("the list of a workflow's runs: a run that is going or waiting counts as active, and it is 'running' only "
          "when it is the newest one",
          (a["active"], "running" in a, a["conclusion"]) == (1, True, "success")
          and (b["active"], "running" in b) == (1, False) and (c["active"], "running" in c) == (1, True), (a, b, c))
    d = read(200, listed(("completed", "cancelled", 5), ("completed", "success", 140)))
    check("no run going: none active; a workflow without runs has none; a list that could not be read says so",
          (d["active"], d["conclusion"]) == (0, "cancelled") and read(200) == {"last": None, "active": 0}
          and read(500) == {"error": "HTTP 500"}, (d, read(200), read(500)))
    # six short runs that someone started by hand since the run that waits began; the third and the sixth failed
    hidden = listed(*[("completed", "failure" if m in (4, 7) else "success", m) for m in range(2, 8)],
                    ("in_progress", None, 100), ("completed", "success", 130))
    e, f = read(200, hidden, deep=["ig.yml"]), read(200, hidden)
    check("a workflow that restarts itself is read 20 runs back: the run that waits counts behind six short runs, "
          "which five runs would not show; every other number still comes from the newest five (one failure, not two)",
          e["active"] == 1 and f["active"] == 0 and "running" not in e
          and {k: v for k, v in e.items() if k != "active"} == {k: v for k, v in f.items() if k != "active"}
          and (e["failures_of_last5"], e["last"], e["url"]) == (1, hidden[0]["updated_at"], "https://x/run/0"), (e, f))

    # whole builds of a made-up hub: the project's list of workflows leaves the one that restarts itself out
    hub = root + "-hub"
    hub_fixture(hub, extra={"workflows": ["other.yml"], "restarts_itself": {"ig.yml": "the reels"}})
    pages = {lang: (200, YT_NEW_PAGE % "5") for lang in CHANNELS}
    fine = listed(("completed", "success", 40))
    data, _, _, web = hub_build(pages, runs={"ig.yml": fine, "other.yml": fine})
    lines = [w["text"] for w in data["warnings"] if "yml" in w["text"]]
    asked = [u for u in web.asked if "/actions/workflows/ig.yml/runs" in u]
    plain_asked = [u for u in web.asked if "/actions/workflows/other.yml/runs" in u]

    def active(data, name):
        return (data["workflows"].get(name) or {}).get("active")
    check("a whole build: the workflow is read although the project's list leaves it out (20 runs back, a plain one "
          "5), its line is in the numbers file with the project's hint, and a plain workflow that is not running "
          "raises none",
          len(asked) == 1 and "per_page=20&" in asked[0] and len(plain_asked) == 1 and "per_page=5&" in plain_asked[0]
          and len(lines) == 1 and lines[0].startswith("workflow ig.yml is not running")
          and active(data, "ig.yml") == 0 and active(data, "other.yml") == 0
          and data["projects"][0]["restarts_itself"] == {"ig.yml": "the reels"}, (asked, lines))
    data, _, _, _ = hub_build(pages, runs={"ig.yml": listed(("in_progress", None, 1), ("completed", "success", 130))})
    check("a whole build with its run going: no line",
          not any("yml" in w["text"] for w in data["warnings"]) and active(data, "ig.yml") == 1,
          [w["text"] for w in data["warnings"]])
    data, _, _, _ = hub_build(pages, runs={"ig.yml": hidden, "other.yml": hidden})
    check("a whole build with its run waiting behind six short runs: no line, although two of the short runs failed "
          "(the newest one was fine); the plain workflow is read 5 runs back and shows none going",
          not any("yml" in w["text"] for w in data["warnings"]) and active(data, "ig.yml") == 1
          and active(data, "other.yml") == 0, [w["text"] for w in data["warnings"]])


def odd_file_checks(root):
    """Files in a queue or state folder that are not a post's, and a post whose files have another name."""
    def rows(name):
        try:
            return json.dumps(build(name)[0]["accounts"], sort_keys=True, default=str)
        except Exception as e:                       # the whole dashboard build would stop here
            return f"the build stopped: {type(e).__name__}: {e}"

    # one json file per post (The Dark Told Me, Yallah Say): the state glob names every file of the folder
    direct_fixture(root)
    before = rows("reels")
    write(root, "rq/state/longs.json", {"en": [{"no": 23, "lessons": ["01", "02"], "seconds": 552.5}], "ar": []})
    write(root, "rq/state/list.json", [1, 2, 3])
    write(root, "rq/state/word.json", "notes")
    write(root, "rq/ig_state/list.json", [{"en": {"published": ago(hours=1)}}])
    write(root, "rq/queue/list.json", [{"slug": "list", "en": {"at": ahead(hours=1)}}])
    write(root, "rq/queue/number.json", 7)
    after = rows("reels")
    check("one json file per post: another tool's notes without targets, a list and a bare value in the queue and "
          "state folders are skipped, and every count stays as it was", before == after and "stopped" not in after,
          after[:300])
    # a post whose files are not named like the rest (a pilot): read like any other when the glob names its state
    write(root, "rq/queue/pilot1.json", {"slug": "pilot1", "en": {"at": ago(hours=2), "platforms": ["tiktok"]}})
    write(root, "rq/state/pilot1.json", {"targets": {"en.tiktok": {
        "id": "p1", "status": "error", "dueAt": ago(hours=2), "planned": ago(hours=2), "created": ago(hours=9),
        "error": "{'message': 'TikTok flagged this post as potential spam and blocked it from publishing.'}"}}})

    def tiktok(text):
        try:
            return next(a for a in json.loads(text) if (a["lang"], a["platform"]) == ("en", "tiktok"))
        except ValueError:                           # the build stopped: no rows to read
            return {"failed_24h": None}
    tt0, tt1 = tiktok(before), tiktok(rows("reels"))
    check("a post with another file name: its refusal counts, with the platform's reason",
          None not in (tt0["failed_24h"], tt1["failed_24h"]) and tt1["failed_24h"] == tt0["failed_24h"] + 1
          and any(r.startswith("TikTok flagged this post") for r in tt1.get("fail_reasons") or {}),
          (tt0["failed_24h"], tt1["failed_24h"], tt1.get("fail_reasons")))

    # one post file per episode (Build-It), with its backlog
    fixture(root)
    before = rows("demo")
    write(root, "posts/ep98-list.yml", "- not\n- a post\n")
    write(root, "posts/ep99-word.yml", "notes\n")
    write(root, "state/ep98-list.json", [1])
    after = rows("demo")
    check("one post file per episode: a post file and a state file that hold a list or a bare value are skipped, "
          "in the queue and in the backlog, and every count stays as it was",
          before == after and "stopped" not in after, after[:300])


def overdue_fixture(root):
    """A made-up project queued like Yallah Say: one json file per post, and a poster that writes a state file of
    targets when it hands a post to Buffer or publishes it."""
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    write(root, "projects/due/project.yml", {
        "name": "due", "title": "Due", "langs": {"en": {}, "ar": {}},
        "accounts": [{"lang": "en", "platform": "tiktok", "handle": "due.en"},
                     {"lang": "en", "platform": "instagram", "handle": "due.en"},
                     {"lang": "en", "platform": "youtube", "handle": "due.en"},
                     {"lang": "ar", "platform": "tiktok", "handle": "due.ar"},
                     {"lang": "ar", "platform": "instagram", "handle": "due.ar"}],
        "sources": {"queue": {"format": "json-queue", "glob": "dq/queue/*.json"},
                    "state": [{"format": "targets-json", "glob": "dq/state/*.json"}]}})
    bs.ROOT = root
    bs._REPO_FILES.clear()
    bs._REASONS.clear()


def overdue_checks(root):
    """A post that is past its time and that no poster has taken (hub/build_status.py, "overdue")."""
    def item(slug, at, targets=None, lang="en", platforms=("tiktok",), **more):
        write(root, f"dq/queue/{slug}.json", {"slug": slug, lang: {"at": at, "platforms": list(platforms), **more}})
        if targets is not None:
            write(root, f"dq/state/{slug}.json", {"targets": targets})

    def late(acc, key):
        return [o["slug"] for o in acc[key].get("overdue") or []]

    def lines(p, key=""):
        return [w for w in bs.warnings([p], {}, {}) if "no poster has taken" in w["text"] and key in w["text"]]

    # the edges of the time, on one account
    overdue_fixture(root)
    item("soon", ahead(hours=2))
    item("just", ago(minutes=29))
    item("late", ago(minutes=31))
    item("old", ago(hours=71, minutes=58))
    item("ancient", ago(hours=72, minutes=2))
    p, acc = build("due")
    tt = acc["en.tiktok"]
    check("a post 31 minutes past its time with no state file is named, one that is 29 minutes past is not; it is "
          "looked for 72 hours back, oldest first", late(acc, "en.tiktok") == ["old", "late"], tt.get("overdue"))
    due = (NOW - dt.timedelta(minutes=31)).astimezone(dt.timezone.utc)
    check("each one keeps its slug and its time, in UTC",
          (tt.get("overdue") or [{}])[-1] == {"slug": "late", "at": due.strftime("%Y-%m-%dT%H:%M:%SZ")},
          tt.get("overdue"))
    check("a post that is less than 2 hours late is still the next post, as before: the count of waiting posts and "
          "the next post do not change", tt["waiting"] == 3 and (tt["next_post"] or {}).get("slug") == "late",
          (tt["waiting"], tt["next_post"]))
    got = lines(p)
    old_due = NOW - dt.timedelta(hours=71, minutes=58)
    want = (f"Due en tiktok: 2 posts past their time that no poster has taken (old due {old_due:%b %-d %H:%M}, "
            f"late due {due:%b %-d %H:%M} UTC); the oldest is 71 h 58 min late")
    check("the error names the account, how many, each post with its time, and how late the oldest is",
          [(w["level"], w["project"], w["text"]) for w in got] == [("error", "due", want)], got)
    check("an account with no such post has no list and no line",
          all("overdue" not in acc[k] for k in ("en.instagram", "en.youtube", "ar.tiktok", "ar.instagram"))
          and len(got) == 1, [k for k in acc if "overdue" in acc[k]])

    # what its poster has said about a post
    overdue_fixture(root)
    item("silent", ago(hours=5))
    item("quiet", ago(hours=12))
    item("at-buffer", ago(hours=3), {"en.tiktok": {"id": "b1", "status": "scheduled", "dueAt": ago(hours=3),
                                                   "created": ago(hours=20)}})
    item("out", ago(hours=4), {"en.tiktok": {"id": "b2", "status": "sent", "sentAt": ago(hours=4),
                                             "dueAt": ago(hours=4), "link": "https://x/out"}})
    item("refused", ago(hours=6), {"en.tiktok": {"id": "b3", "status": "error", "dueAt": ago(hours=6),
                                                 "created": ago(hours=20), "error": REFUSED}})
    item("container", ago(hours=7), {"en.tiktok": {"via": "meta-api", "container": "c1", "planned": ago(hours=7)}})
    item("own-try-failed", ago(hours=8), {"en.tiktok": {"via": "meta-api", "lastError": "HTTP 400",
                                                        "triedAt": ago(hours=8)}})
    item("id-only", ago(hours=2, minutes=30), {"en.tiktok": {"id": "b9", "created": ago(hours=20)}})
    was_due = (NOW - dt.timedelta(hours=9)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    again = {"previous_id": "b6", "reset": "a new time", "previous_error": f"refused (Buffer, due {was_due})"}
    item("moved-and-left", ago(hours=1), {"en.tiktok": dict(again)})
    item("moved-ahead", ahead(hours=3), {"en.tiktok": dict(again)})
    item("moved-and-taken", ago(hours=2), {"en.tiktok": {**again, "id": "b7", "status": "scheduled",
                                                         "dueAt": ago(hours=2), "created": ago(hours=5)}})
    item("other-target", ago(hours=10), {"en.instagram": {"id": "b8", "status": "sent", "sentAt": ago(hours=10),
                                                          "dueAt": ago(hours=10), "link": "https://x/8"}},
         platforms=("tiktok", "instagram"))
    p, acc = build("due")
    check("a post with any word from its poster is left out: waiting at Buffer, sent, refused, a container made, a "
          "failed try of its own, an id at Buffer with no status yet; a post with no word at all is named",
          set(late(acc, "en.tiktok")) & {"silent", "quiet", "at-buffer", "out", "refused", "container",
                                         "own-try-failed", "id-only"} == {"silent", "quiet"}, late(acc, "en.tiktok"))
    check("a refused post that was given a new time counts once that time has passed without a new handover, and "
          "not while the new time is ahead or after it was handed over again",
          set(late(acc, "en.tiktok")) & {"moved-and-left", "moved-ahead", "moved-and-taken"} == {"moved-and-left"},
          late(acc, "en.tiktok"))
    check("each platform of a post is judged on its own: the state names Instagram only, so the TikTok post is "
          "named and the Instagram post is not",
          "other-target" in late(acc, "en.tiktok") and late(acc, "en.instagram") == [],
          (late(acc, "en.tiktok"), late(acc, "en.instagram")))
    check("the failures of the day are counted as before: the refused post, the failed try, and the first refusal "
          "of each of the three that were given a new time", acc["en.tiktok"]["failed_24h"] == 5,
          acc["en.tiktok"]["failed_24h"])
    got = lines(p, "Due en tiktok")
    check("more than three are named as the three oldest and more",
          len(got) == 1 and got[0]["text"].startswith("Due en tiktok: 4 posts past their time that no poster has "
                                                      "taken (quiet due ")
          and ", other-target due " in got[0]["text"] and ", silent due " in got[0]["text"]
          and "moved-and-left" not in got[0]["text"]
          and got[0]["text"].endswith(" and more UTC); the oldest is 12 h 0 min late"), got)

    # which posts are not this rule's
    overdue_fixture(root)
    item("held", ago(hours=3), platforms=("tiktok", "instagram"), hold=["tiktok"])
    item("own-time", ago(hours=4), platforms=("tiktok", "instagram"), at_tiktok=ahead(hours=2))
    item("reel", ago(hours=5), ig_direct=True)
    item("short", ago(hours=6), platforms=("youtube", "tiktok"))
    item("arabic", ago(hours=7), lang="ar", platforms=("instagram",))
    item("off-list", ago(hours=9), platforms=())
    item("third", ago(hours=11), platforms=("instagram",))
    p, acc = build("due")
    check("a held post is left out, and the other platform of the same post is named",
          "held" not in late(acc, "en.tiktok") and "held" in late(acc, "en.instagram"),
          (late(acc, "en.tiktok"), late(acc, "en.instagram")))
    check("a platform's own time counts: ahead on TikTok, past on Instagram",
          "own-time" not in late(acc, "en.tiktok") and "own-time" in late(acc, "en.instagram"),
          (late(acc, "en.tiktok"), late(acc, "en.instagram")))
    check("a reel that its project posts straight to Instagram is left to the account's own list; the TikTok post "
          "of the same entry is named", "reel" not in late(acc, "en.instagram") and "reel" in late(acc, "en.tiktok"),
          (late(acc, "en.tiktok"), late(acc, "en.instagram")))
    check("YouTube is left out (a Short may go up in Studio), TikTok of the same post is named",
          "overdue" not in acc["en.youtube"] and "short" in late(acc, "en.tiktok"), acc["en.youtube"].get("overdue"))
    check("each account has its own list, and a platform that the post does not name has none",
          late(acc, "ar.instagram") == ["arabic"] and "overdue" not in acc["ar.tiktok"]
          and not any("off-list" in late(acc, k) for k in acc), late(acc, "ar.instagram"))
    one = lines(p, "Due ar instagram")
    check("one post reads as one post, with hours and minutes",
          [w["text"] for w in one] == [f"Due ar instagram: 1 post past its time that no poster has taken (arabic "
                                       f"due {NOW - dt.timedelta(hours=7):%b %-d %H:%M} UTC); the oldest is 7 h 0 "
                                       f"min late"], one)
    three = [w["text"] for w in lines(p, "Due en instagram")]
    check("exactly three are all named, oldest first, with no more to come",
          len(three) == 1 and three[0].startswith("Due en instagram: 3 posts past their time that no poster has taken "
                                                  "(third due ")
          and three[0].index(", own-time due ") < three[0].index(", held due ") and "and more" not in three[0]
          and three[0].endswith(" UTC); the oldest is 11 h 0 min late"), three)
    quiet = [w["text"] for w in bs.warnings([p], {}, {}) if "nothing queued" in w["text"]]
    check("an account whose posts wait past their time is not said to have nothing queued; one with no post at "
          "all still is", quiet == ["Due ar tiktok: nothing queued"], quiet)
    off = dict(p, enabled=False)
    check("a switched-off project raises no such line", lines(off) == [] and len(lines(p)) == 3, lines(off))

    # a platform that is posted oldest first from a backlog keeps its own rules (Build-It's Instagram)
    fixture(root)
    post(root, "ep20-untaken", 20, date=day(0), en={"at": ago(hours=3)}, ar={"at": ago(hours=3)})
    p, acc = build()
    check("posted from a backlog (Instagram here): counted by the backlog's rules only, with no such list; TikTok "
          "of the same post file is named, in both languages",
          "overdue" not in acc["en.instagram"] and "overdue" not in acc["ar.instagram"]
          and "ep20-untaken" in late(acc, "en.tiktok") and "ep20-untaken" in late(acc, "ar.tiktok"),
          {k: late(acc, k) for k in acc})


def pace_checks(root):
    """Each account against the pace that the hub asks for (hub/build_status.py: note_out, add_pace, pace_start)."""
    asked, long_ago = {"short": 3, "long": 2}, hub_day(10)

    def t(hours):
        return NOW - dt.timedelta(hours=hours)

    def account(platform="tiktok"):
        return {"lang": "en", "platform": platform, "handle": "p.en", "failed_24h": 0, "waiting": 1, "last_error": None,
                "last_post": {"at": bs.iso(NOW)}, "next_post": {"at": ahead(hours=1)}}

    def lines(p):
        return [(w["level"], w["project"], w["text"]) for w in bs.warnings([p], {}, {}) if "the pace is" in w["text"]]

    def paced(a, start=long_ago, pace=asked, enabled=True):
        """The account after add_pace, in a project that is on the pace since `start`, and the lines it raises."""
        p = {"name": "pace", "title": "Pace", "enabled": enabled, "pace_from": start, "accounts": [a]}
        bs.add_pace([p], pace)
        return a, lines(p)

    def listed(platform, start=long_ago, pace=asked, enabled=True, **lists):
        """An account whose platform listed uploads so many hours ago: short=[hours], long=[hours], or
        short=([hours], {"full": True}) for how the list was read (note_out)."""
        a = account(platform)
        for kind, hours in lists.items():
            hours, how = hours if isinstance(hours, tuple) else (hours, {})
            bs.note_out(a, kind, [t(h) for h in hours], **how)
        return paced(a, start, pace, enabled)

    # the hours that are counted, and what is asked
    a, said = listed("tiktok", short=[0.01, 10, 20, 30, 40, 47.97, 48.03, 60])
    check("the pace is counted over the account's last 48 hours: an upload 2 minutes inside them counts, one 2 minutes "
          "outside does not", a["pace"]["short"].get("got") == 6, a.get("pace"))
    check("3 a day asks for 6 in those hours; an account that has them is not under, and nothing is said",
          a["pace"]["short"] == {"per_day": 3, "want": 6, "got": 6} and said == [], (a["pace"], said))
    check("the row says since which day the account is on the pace, over how many hours it is counted, and that it "
          "is judged", (a["pace"]["from"], a["pace"]["hours"], a["pace"]["judged"]) == (long_ago, 48, True), a["pace"])
    a, said = listed("tiktok", short=[1, 10, 20, 30, 40, 60])
    check("one post short of the pace is not said (5 of 6)",
          a["pace"]["short"].get("got") == 5 and "under" not in a["pace"]["short"] and said == [], (a["pace"], said))
    a, said = listed("tiktok", short=[1, 10, 20, 30, 60])
    check("two posts short is under the pace: one line that names the count, the pace and what a day asks",
          a["pace"]["short"].get("under") is True
          and said == [("warn", "pace", "Pace en tiktok: 4 videos in the last 48 hours; the pace is 6 (3 a day)")],
          (a["pace"], said))
    check("a TikTok or Instagram account is asked for no long videos",
          "long" not in a["pace"] and "long" not in listed("instagram", short=[1])[0]["pace"], a["pace"])

    # a YouTube channel: its Shorts and its long videos are judged apart
    a, said = listed("youtube", short=[1, 10, 20, 30, 40, 45], long=[5, 29, 60])
    check("a YouTube channel is asked for long videos too, 2 a day: 4 in those hours, counted apart from its Shorts",
          a["pace"]["long"] == {"per_day": 2, "want": 4, "got": 2, "under": True} and a["pace"]["short"].get("got") == 6
          and said == [("warn", "pace",
                        "Pace en youtube: 2 long videos in the last 48 hours; the pace is 4 (2 a day)")],
          (a["pace"], said))
    a, said = listed("youtube", short=[1, 10, 20, 30, 60], long=[5, 29, 40])
    check("one long video short is not said (3 of 4), while the same channel's Shorts are (4 of 6)",
          "under" not in a["pace"]["long"]
          and said == [("warn", "pace", "Pace en youtube: 4 Shorts in the last 48 hours; the pace is 6 (3 a day)")],
          (a["pace"], said))
    words = [listed(platform, **{kind: hours})[1][0][2].split(": ")[1].split(" in the last")[0]
             for platform, kind, hours in (("youtube", "short", [1]), ("youtube", "long", [1]),
                                           ("instagram", "short", [1]), ("tiktok", "short", [1]),
                                           ("instagram", "short", [1, 2]), ("instagram", "short", [50]),
                                           ("youtube", "long", [50]))]
    check("the line names what the platform calls it, one or many, and says when there is none",
          words == ["1 Short", "1 long video", "1 reel", "1 video", "2 reels", "no reels", "no long videos"], words)

    # a list that does not reach back the whole 48 hours, and a list that was not read
    a, said = listed("instagram", short=([1, 5, 9, 13], {"full": True}))
    check("a full list whose oldest entry is inside those hours may have left posts out: the count is at least that, "
          "and nothing is said",
          a["pace"]["short"] == {"per_day": 3, "want": 6, "got": 4, "at_least": True} and said == [], (a["pace"], said))
    a, said = listed("instagram", short=([1, 5, 9, 60], {"full": True}))
    check("a full list that reaches back further is complete for those hours and is judged (3 of 6)",
          a["pace"]["short"].get("got") == 3 and a["pace"]["short"].get("under") is True
          and "at_least" not in a["pace"]["short"] and len(said) == 1, (a["pace"], said))
    a, said = listed("instagram", short=[1, 5])
    check("a list that is not full is the whole account, and is judged (2 of 6)",
          a["pace"]["short"].get("under") is True and "at_least" not in a["pace"]["short"], a["pace"])
    a, said = listed("tiktok", short=([1, 5, 9, 60], {"since": t(20)}))
    b, _ = listed("tiktok", short=([1, 5, 9, 60], {"since": t(49)}))
    check("a list that is complete only from a time inside those hours gives at least, one that is complete from "
          "before them is judged", a["pace"]["short"].get("at_least") is True and "under" not in a["pace"]["short"]
          and said == [] and b["pace"]["short"].get("under") is True and "at_least" not in b["pace"]["short"],
          (a["pace"], b["pace"]))
    a, said = listed("instagram", short=([1, 2, 3, 4, 5, 6, 7], {"full": True}))
    check("a full list that already holds the pace is counted as at least that many (7), and nothing is said",
          a["pace"]["short"].get("got") == 7 and a["pace"]["short"].get("at_least") is True and said == [], a["pace"])
    a, said = listed("youtube", short=[1, 2])
    check("a list that was not read in this build gives no count and no line: what is asked is still shown",
          a["pace"]["long"] == {"per_day": 2, "want": 4} and len(said) == 1 and "Shorts" in said[0][2],
          (a["pace"], said))
    a, said = paced(account("tiktok"))
    check("an account with no list at all is not judged",
          a["pace"]["short"] == {"per_day": 3, "want": 6} and said == [], (a["pace"], said))
    a = account("tiktok")
    bs.note_out(a, "short", [t(1), None, t(2), None])
    a, _ = paced(a)
    check("an upload whose time could not be read is left out of the count", a["pace"]["short"].get("got") == 2,
          a["pace"])

    # from when an account is judged
    a, said = listed("tiktok", start=hub_day(2), short=[1])
    b, said_b = listed("tiktok", start=hub_day(1), short=[1])
    check("an account is judged once its pace is two days old: the day before yesterday yes, yesterday not yet",
          a["pace"]["judged"] is True and len(said) == 1 and b["pace"]["judged"] is False and said_b == []
          and b["pace"]["short"] == {"per_day": 3, "want": 6, "got": 1} and b["pace"]["from"] == hub_day(1),
          (a["pace"], b["pace"], said_b))
    edge = bs.pace_start(hub_day(2), "tiktok")
    check("the pace starts at midnight of that day in the hub's time zone",
          edge == bs.parse_time(hub_day(2, 0)) and bs.pace_start({"tiktok": hub_day(2)}, "tiktok") == edge
          and NOW - dt.timedelta(hours=72) < edge <= NOW - dt.timedelta(hours=48), edge)
    b, said_b = listed("tiktok", start=hub_day(-3), short=[1])
    check("a pace that starts on a day still ahead judges nothing and still shows the count",
          b["pace"]["judged"] is False and b["pace"]["short"].get("got") == 1 and said_b == [], b["pace"])
    day = dt.date.fromisoformat(long_ago)
    forms = {"a date, as the project file gives it": day, "a day as text": long_ago,
             "a date with a time": dt.datetime.combine(day, dt.time(15)),
             "one day for each platform": {"tiktok": day, "youtube": hub_day(1)}}
    got = {name: listed("tiktok", start=start, short=[1])[0].get("pace", {}).get("from")
           for name, start in forms.items()}
    check("the day may be written as a date, as text, with a time, or as one day for each platform",
          set(got.values()) == {long_ago}, got)
    none = {name: "pace" in listed("tiktok", start=start, short=[1])[0]
            for name, start in {"no day": None, "a word": "soon", "a number": 5, "yes": True, "an empty text": "",
                                "a platform that is not named": {"youtube": day}, "a list": [long_ago]}.items()}
    check("a project that names no day for the platform, or something that is no day, is not on the pace: no row",
          not any(none.values()), none)

    # who is asked at all
    a, said = listed("tiktok", enabled=False, short=[1])
    check("a switched-off project is not on the pace", "pace" not in a and said == [], a)
    asks = {name: "pace" in listed("tiktok", pace=pace, short=[1])[0]
            for name, pace in {"nothing": None, "an empty table": {}, "zero": {"short": 0}, "a word": {"short": "3"},
                               "yes": {"short": True}, "a list": [3], "a kind that the hub does not know": {"reels": 3},
                               "only long videos": {"long": 2}}.items()}
    check("a hub that asks no pace, or asks it in a way that is no number, puts no pace on a TikTok account",
          asks == {**{k: False for k in asks}, "only long videos": True}, asks)
    a, _ = listed("tiktok", pace={"long": 2}, short=[1])
    b, said = listed("youtube", pace={"short": 3}, short=[1], long=[])
    check("only what the hub asks is judged: with no pace for long videos a channel with none raises nothing for them",
          "short" not in a["pace"] and "long" not in b["pace"] and len(said) == 1 and "Short" in said[0][2],
          (a["pace"], b["pace"], said))
    rows = [listed("tiktok", short=[1])[0], listed("tiktok", enabled=False, short=[1])[0],
            listed("tiktok", start=None, short=[1])[0], listed("tiktok", pace=None, short=[1])[0]]
    check("the working lists are taken off every account, on the pace or not",
          not any("out_lists" in row for row in rows), [sorted(row) for row in rows])

    # the platforms' own readers keep the right list
    def tiktok(hours, **reading):
        a = account("tiktok")
        a.update(last_post=None, posted_24h=0, next_post=None)
        bs.apply_tiktok(a, {"seen_at": bs.iso(NOW), "followers": 10,
                            "videos": [{"id": str(i), "at": bs.iso(t(h))} for i, h in enumerate(hours)], **reading})
        return paced(a)
    a, said = tiktok([2, 26, 40, 100, 200, 300, 400, 500])
    check("TikTok's page: with its fifth oldest entry older than those hours, the account is judged (3 of 6), also "
          "when the sixth oldest is inside them",
          a["pace"]["short"] == {"per_day": 3, "want": 6, "got": 3, "under": True} and len(said) == 1,
          (a["pace"], said))
    a, said = tiktok([1, 5, 9, 20, 50, 60, 70, 80])
    check("TikTok's page: with its fifth oldest entry inside those hours, the count is at least what is listed there, "
          "also when the fourth oldest is outside them",
          a["pace"]["short"] == {"per_day": 3, "want": 6, "got": 4, "at_least": True} and said == [], (a["pace"], said))
    a, said = tiktok([2, 26, 40, 100, 200, 300, 400, 500], stale=True)
    b, said_b = tiktok([2, 26, 100, 200])
    check("TikTok's page: an old reading, or a page with fewer than five entries, gives no count and no line",
          "got" not in a["pace"]["short"] and "got" not in b["pace"]["short"] and said == [] and said_b == [],
          (a["pace"], b["pace"]))

    def instagram(hours, listed_all):
        a = account("instagram")
        bs.apply_instagram_media(a, [t(h) for h in hours], listed_all)
        return paced(a)
    a, said = instagram([1, 30], True)
    b, said_b = instagram([1, 20, 30, 40], False)
    check("Instagram's media list: the whole account is judged (2 of 6), a list cut at its limit inside those hours "
          "gives at least", a["pace"]["short"] == {"per_day": 3, "want": 6, "got": 2, "under": True} and len(said) == 1
          and b["pace"]["short"] == {"per_day": 3, "want": 6, "got": 4, "at_least": True} and said_b == [],
          (a["pace"], b["pace"]))

    # whole builds: the lists of Shorts and long videos, read through the stand-in network
    def hours_ago(*hours):
        return [ago(hours=h) for h in hours]
    full = hours_ago(*range(1, 16))
    feeds = {"UUSHen": hours_ago(2, 10, 18, 26, 34, 42, 70, 90), "UULFen": hours_ago(3, 20, 30, 44, 300),
             "UUSHar": hours_ago(2, 10, 18, 26, 70), "UULFar": hours_ago(3, 20, 30, 80),
             "UUSHma": None, "UULFma": full, "UUSHpa": [], "UULFpa": full[:14]}
    pages = {lang: (200, YT_NEW_PAGE % "5") for lang in CHANNELS}
    hub_fixture(root, extra={"pace_from": {"youtube": dt.date.fromisoformat(long_ago)}}, hub={"pace": asked})
    data, acc, _, _, printed = hub_build(pages, feeds=feeds, show=True)
    check("a whole build: a channel with 6 Shorts and 4 long videos in those hours is on the pace",
          acc["en"]["pace"] == {"from": long_ago, "hours": 48, "judged": True,
                                "short": {"per_day": 3, "want": 6, "got": 6},
                                "long": {"per_day": 2, "want": 4, "got": 4}}, acc["en"].get("pace"))
    check("a whole build: 4 Shorts are under the pace, 3 long videos are not",
          acc["ar"]["pace"]["short"] == {"per_day": 3, "want": 6, "got": 4, "under": True}
          and acc["ar"]["pace"]["long"] == {"per_day": 2, "want": 4, "got": 3}, acc["ar"].get("pace"))
    check("a whole build: a list that gave no answer has no count, and a feed that is full inside those hours gives "
          "at least its 15", acc["ma"]["pace"]["short"] == {"per_day": 3, "want": 6}
          and acc["ma"]["pace"]["long"] == {"per_day": 2, "want": 4, "got": 15, "at_least": True},
          acc["ma"].get("pace"))
    check("a whole build: a list that was read and is empty counts as none, and a list one short of full is the "
          "whole channel", acc["pa"]["pace"]["short"] == {"per_day": 3, "want": 6, "got": 0, "under": True}
          and acc["pa"]["pace"]["long"] == {"per_day": 2, "want": 4, "got": 14}, acc["pa"].get("pace"))
    said = sorted(w["text"] for w in data["warnings"] if "the pace is" in w["text"])
    check("a whole build: the numbers file names each account that is under, and no other",
          said == ["Yt ar youtube: 4 Shorts in the last 48 hours; the pace is 6 (3 a day)",
                   "Yt pa youtube: no Shorts in the last 48 hours; the pace is 6 (3 a day)"], said)
    check("a whole build: the working lists are not in the numbers file, and the project row keeps its day",
          not any("out_lists" in a for a in acc.values())
          and data["projects"][0].get("pace_from") == {"youtube": long_ago}, data["projects"][0].get("pace_from"))
    summary = [line.strip() for line in printed.splitlines() if "pace," in line]
    check("a whole build: the printed summary gives each channel's pace",
          summary == ["pace, last 48 h: short 6 of 6, long 4 of 4", "pace, last 48 h: short 4 of 6 UNDER, long 3 of 4",
                      "pace, last 48 h: short - of 6, long at least 15 of 4",
                      "pace, last 48 h: short 0 of 6 UNDER, long 14 of 4"], summary)
    hub_fixture(root, extra={"pace_from": hub_day(1)}, hub={"pace": asked})
    data, acc, _, _, printed = hub_build(pages, feeds=feeds, show=True)
    check("a whole build: a project whose pace began yesterday shows its counts and raises no line yet",
          acc["ar"]["pace"]["short"] == {"per_day": 3, "want": 6, "got": 4} and acc["ar"]["pace"]["judged"] is False
          and not any("the pace is" in w["text"] for w in data["warnings"])
          and f"short 4 of 6, long 3 of 4 (on the pace from {hub_day(1)}, not judged yet)" in printed,
          acc["ar"].get("pace"))
    hub_fixture(root, extra={"pace_from": long_ago})
    data, acc, _, _ = hub_build(pages, feeds=feeds)
    check("a whole build: a hub that asks no pace puts none on any account",
          not any("pace" in a or "out_lists" in a for a in acc.values()), sorted(acc["en"]))


def alert_checks(root):
    """What each warning line is called (kind, key, owner), and since when it stands (keep_alerts)."""
    gap = bs.ALERT_GAP_MIN

    def acc(platform="tiktok", lang="en", **more):      # an account with nothing to say about it
        return {"lang": lang, "platform": platform, "failed_24h": 0, "last_post": {"at": ago(hours=1)},
                "next_post": {"at": ahead(hours=1)}, **more}

    def project(*accounts, name="demo", **more):
        return {"name": name, "title": name.title(), "enabled": True, "accounts": list(accounts), **more}

    def named(projects, wf=None, budget=None):
        return [(w["kind"], w["key"], w["owner"]) for w in bs.warnings(projects, wf or {}, budget or {})]

    def one(**more):                                    # the lines of one TikTok account with this trouble
        return named([project(acc(**more))])

    def z(**kw):                                        # a time before now, as the builder writes times
        return bs.iso(NOW - dt.timedelta(**kw))
    under = {"under": True, "got": 1, "want": 6, "per_day": 3}
    drop = {"kind": "shorts", "drop": {"views": [0, 2], "hours": [5, 20], "videos_before": 8, "before": 1200}}
    refused = {"per_24h": 1, "refused": [{"slug": "ep2", "at": ahead(hours=3), "after": "ep1",
                                          "after_at": ahead(hours=1)}]}
    gone = {"seen_at": bs.iso(NOW), "due": 4, "missing": [{"slug": "ep1", "at": ago(hours=3)}]}
    late = [{"slug": "ep1", "at": ago(hours=1)}]
    check("a quiet account raises no line", one() == [], one())
    got = [one(failed_24h=2, fail_reasons={"spam": 2}), one(buffer_limit=refused), one(on_tiktok=gone),
           one(last_post=None), one(overdue=late), one(next_post=None), one(pace={"hours": 48, "short": under}),
           one(reach=[drop]), one(backlog={"due_now": 2, "next": ago(hours=1), "gap_minutes": 480})]
    kinds = ["failed", "buffer_full", "missing", "silent", "overdue", "empty_queue", "pace_short", "reach_shorts",
             "backlog_late"]
    check("each trouble of an account has its own kind, a key of project, account and kind, and the project as owner",
          got == [[(k, f"demo/en.tiktok/{k}", "demo")] for k in kinds], got)
    yt = named([project(acc("youtube", pace={"hours": 48, "short": under, "long": under},
                            reach=[{**drop, "kind": "long"}]))])
    check("a channel's Shorts and long videos are named apart, for the pace and for what a new video gets",
          yt == [("pace_short", "demo/en.youtube/pace_short", "demo"),
                 ("pace_long", "demo/en.youtube/pace_long", "demo"),
                 ("reach_long", "demo/en.youtube/reach_long", "demo")], yt)
    everything = acc(failed_24h=2, fail_reasons={"spam": 2}, buffer_limit=refused, on_tiktok=gone, last_post=None,
                     overdue=late, pace={"hours": 48, "short": under}, reach=[drop],
                     backlog={"due_now": 2, "next": ago(hours=1), "gap_minutes": 480})
    lines = bs.warnings([project(everything, acc(lang="ar", next_post=None), acc("instagram", next_post=None)),
                         project(acc(next_post=None), name="other")], {}, {})
    keys = [w["key"] for w in lines]
    check("no two lines of a build share a key: the account's language, its platform and its project are in it",
          len(keys) == 11 and len(set(keys)) == 11 and {"demo/ar.tiktok/empty_queue", "demo/en.instagram/empty_queue",
                                                         "other/en.tiktok/empty_queue"} <= set(keys), keys)
    check("a line holds its level, project, kind, key, owner and text, a link where it has one, and nothing else",
          all(set(w) == {"level", "project", "kind", "key", "owner", "text"} for w in lines),
          [sorted(w) for w in lines])
    a = bs.warnings([project(acc(failed_24h=2, fail_reasons={"spam": 2}, overdue=late))], {}, {})
    b = bs.warnings([project(acc(failed_24h=5, fail_reasons={"no video": 5},
                                 overdue=late + [{"slug": "ep2", "at": ago(minutes=50)}]))], {}, {})
    check("the key stays the same while the numbers and names in the text change",
          [w["key"] for w in a] == [w["key"] for w in b] and all(x["text"] != y["text"] for x, y in zip(a, b)),
          [(w["key"], w["text"]) for w in a + b])
    warn = bs.warnings([project(acc(backlog={"due_now": 2, "next": ago(hours=1), "gap_minutes": 480}))], {}, {})
    err = bs.warnings([project(acc(backlog={"due_now": 2, "next": ago(hours=9), "gap_minutes": 480}))], {}, {})
    check("a warning that grows into an error keeps its key",
          [(w["level"], w["key"]) for w in warn + err] == [("warn", "demo/en.tiktok/backlog_late"),
                                                           ("error", "demo/en.tiktok/backlog_late")], warn + err)
    # the hub's own lines, and whose routine a workflow is
    stale = acc("youtube", subscribers=5, subscribers_at=ago(hours=49), subscribers_stale=True,
                subscribers_error="HTTP 429")
    ended = {"last": ago(minutes=40), "conclusion": "success", "url": "https://x/last"}
    failed = {**ended, "conclusion": "failure"}
    going = {**ended, "running": {"since": ago(hours=8), "url": "https://x/now"}}
    hub = [named([project(stale)]), named([project()], {bs.CLOCK_WORKFLOW: ended}),
           named([project()], {}, {"left": 5, "warn_below_month": 100}),
           named([project()], {}, {"live_error": "no key"}),
           named([project()], {}, {"at_pace": {"runs_out": ahead(days=1), "per_day": 1000, "short": 500}}),
           named([project()], {}, {"used_today": {"demo": 9}, "allowance_per_day": {"demo": 5}})]
    check("the hub's own lines: old subscriber counts, the clock, and the four about ElevenLabs credits (the one about "
          "a project's daily line is that project's)",
          hub == [[("subscribers_old", "hub/youtube/subscribers_old", "hub")],
                  [("clock_stopped", f"hub/{bs.CLOCK_WORKFLOW}/clock_stopped", "hub")],
                  [("credits_low", "hub/elevenlabs/credits_low", "hub")],
                  [("credits_unread", "hub/elevenlabs/credits_unread", "hub")],
                  [("credits_end", "hub/elevenlabs/credits_end", "hub")],
                  [("credits_over", "demo/elevenlabs/credits_over", "demo")]], hub)
    chain = named([project(restarts_itself={"ig.yml": "the reels"})], {"ig.yml": {**ended, "active": 0}})
    check("a workflow that only its own run starts and that stopped: its project's line, named by the workflow",
          chain == [("chain_stopped", "demo/ig.yml/chain_stopped", "demo")], chain)
    mine, also, off = project(workflows=["post.yml"]), project(name="other", workflows=["post.yml"]), \
        {**project(workflows=["post.yml"]), "enabled": False}
    owners = [named(ps, {"post.yml": row}) for row in (failed, going)
              for ps in ([mine], [mine, also], [project()], [off])]
    check("a failed or endless run is filed under the hub; its owner is the one switched-on project that names the "
          "workflow, and the hub when two name it, none does, or only a switched-off one",
          owners == [[(k, f"hub/post.yml/{k}", who)] for k in ("workflow_failed", "workflow_long")
                     for who in ("demo", "hub", "hub", "hub")], owners)
    own = named([project(restarts_itself={"ig.yml": "the reels"})], {"ig.yml": {**failed, "active": 1}})
    check("a workflow that a project names only as one that starts itself again is that project's too",
          own == [("workflow_failed", "hub/ig.yml/workflow_failed", "demo")], own)
    linked = bs.warnings([mine], {"post.yml": failed, bs.CLOCK_WORKFLOW: ended}, {})
    check("the hub's lines about a workflow keep their link",
          [(w["kind"], w["link"]) for w in linked] == [("workflow_failed", "https://x/last"),
                                                        ("clock_stopped", "https://x/last")]
          and all(set(w) == {"level", "project", "kind", "key", "owner", "text", "link"} for w in linked), linked)

    # since when a line stands: keep_alerts on the saved history
    def kept():                                         # what the saved history keeps, wherever it keeps it
        found = [v["_alerts"] for v in bs.load_history().values() if isinstance(v, dict) and "_alerts" in v]
        return found[0] if len(found) == 1 else found

    def raised(*keys, minutes=0):                       # a build that many minutes from now raises these lines
        bs.NOW = NOW + dt.timedelta(minutes=minutes)
        rows = [{"key": k} for k in keys]
        bs.keep_alerts(rows)
        return [r["since"] for r in rows]

    def t(minutes):
        return bs.iso(NOW + dt.timedelta(minutes=minutes))
    path = os.path.join(root, "status", "history.json")
    try:
        hub_fixture(root)
        first = raised("a", "b")
        check("a line that is raised for the first time stands since this build, and the history keeps it so",
              first == [t(0), t(0)] and kept() == {k: {"since": t(0), "seen": t(0)} for k in "ab"}, (first, kept()))
        again = raised("a", "b", minutes=30)
        check("the next build raises it again: it stands since the first build, and was last seen now",
              again == [t(0), t(0)] and kept() == {k: {"since": t(0), "seen": t(30)} for k in "ab"}, (again, kept()))
        without = raised("b", minutes=60)
        mid = kept()
        back = raised("a", "b", minutes=90)
        check("a line that was away for one build is the same trouble when it comes back, and the history kept it "
              "meanwhile", without == [t(0)] and mid == {"a": {"since": t(0), "seen": t(30)},
                                                         "b": {"since": t(0), "seen": t(60)}}
              and back == [t(0), t(0)] and kept()["a"] == {"since": t(0), "seen": t(90)}, (without, mid, back))
        hub_fixture(root, {hub_day(0): {"_alerts": {"a": {"since": z(hours=5), "seen": z(minutes=gap - 1)},
                                                    "b": {"since": z(hours=5), "seen": z(minutes=gap + 1)}}}})
        edge = raised("a", "b")
        check(f"away for {gap - 1} minutes: still the same line; away for {gap + 1}: a new one",
              gap == 90 and edge == [z(hours=5), t(0)], edge)
        hub_fixture(root, {hub_day(0): {"_alerts": {"old": {"since": z(hours=9), "seen": z(minutes=gap + 1)},
                                                    "near": {"since": z(hours=9), "seen": z(minutes=gap - 1)}}}})
        raised("x")
        check("a line that no build has raised for longer than that is dropped from the history, a nearer one stays",
              kept() == {"near": {"since": z(hours=9), "seen": z(minutes=gap - 1)},
                         "x": {"since": t(0), "seen": t(0)}}, kept())
        bad = {"text": "since yesterday", "half": {"since": z(hours=1)}, "other": {"seen": z(minutes=5)},
               "words": {"since": "soon", "seen": z(minutes=5)}, "seen-words": {"since": z(hours=1), "seen": "now"},
               "backwards": {"since": z(minutes=10), "seen": z(minutes=20)},
               "ahead": {"since": z(hours=1), "seen": t(5)}, "list": [z(hours=1), z(minutes=5)]}
        hub_fixture(root, {hub_day(0): {"_alerts": bad}})
        fresh = raised(*bad)
        check("a saved row that cannot be read (no time, half a row, words, a row that ends before it starts or was "
              "seen in the future) counts as never seen: the line is new and its row is written again",
              fresh == [t(0)] * len(bad) and kept() == {k: {"since": t(0), "seen": t(0)} for k in bad}, (fresh, kept()))
        hub_fixture(root, {hub_day(0): {"_alerts": bad}})
        raised("x")
        check("and such a row is not kept for a line that is not raised",
              kept() == {"x": {"since": t(0), "seen": t(0)}}, kept())
        hub_fixture(root, {hub_day(0): {"_alerts": ["a"], "yt.en.youtube": {"subscribers": 7}}})
        listed = raised("a")
        check("saved alerts that are no table at all are replaced, beside the day's other numbers",
              listed == [t(0)] and bs.load_history()[hub_day(0)] == {
                  "_alerts": {"a": {"since": t(0), "seen": t(0)}}, "yt.en.youtube": {"subscribers": 7}},
              bs.load_history())
        row = {"since": z(hours=20), "seen": z(minutes=30)}
        hub_fixture(root, {hub_day(5): ["_alerts"], hub_day(3): {"yt.en.youtube": {"subscribers": 5}},
                           hub_day(1): {"_alerts": {"a": row}, "yt.en.youtube": {"subscribers": 7},
                                        "_tiktok": {"x": 1}}})
        moved, hist = raised("a"), bs.load_history()
        check("the first build of a day: the line still stands since yesterday, and what is kept moves into today's "
              "snapshot; the older days keep their other numbers, also a day that is no table",
              moved == [z(hours=20)] and hist == {
                  hub_day(5): ["_alerts"], hub_day(3): {"yt.en.youtube": {"subscribers": 5}},
                  hub_day(1): {"yt.en.youtube": {"subscribers": 7}, "_tiktok": {"x": 1}},
                  hub_day(0): {"_alerts": {"a": {"since": z(hours=20), "seen": t(0)}}}}, (moved, hist))
        hub_fixture(root, {hub_day(0): "none"})
        raised("a")
        check("today's snapshot is no table: it is made anew with what is kept",
              bs.load_history() == {hub_day(0): {"_alerts": {"a": {"since": t(0), "seen": t(0)}}}}, bs.load_history())
        other = {"since": ago(hours=3), "seen": ago(minutes=30), "note": "x"}      # another way to write a time
        hub_fixture(root, {hub_day(0): {"_alerts": {"a": other, "near": other}}})
        plain = raised("a")
        check("a kept row is read whatever way its times are written, and written back plain",
              plain == [z(hours=3)] and kept() == {"a": {"since": z(hours=3), "seen": t(0)},
                                                   "near": {"since": z(hours=3), "seen": z(minutes=30)}},
              (plain, kept()))
        hub_fixture(root, {hub_day(1): {"_alerts": {"a": row}},
                           hub_day(0): {"_alerts": {"a": {**row, "since": z(hours=2)}},
                                        "yt.en.youtube": {"subscribers": 7}}})
        newest, hist = raised("a"), bs.load_history()
        check("kept in two days by mistake: the newest day's counts, one copy is left, and today's numbers stay",
              newest == [z(hours=2)] and hist == {hub_day(1): {}, hub_day(0): {
                  "_alerts": {"a": {"since": z(hours=2), "seen": t(0)}}, "yt.en.youtube": {"subscribers": 7}}},
              (newest, hist))
        hub_fixture(root, {hub_day(0): {"yt.en.youtube": {"subscribers": 7}}})
        saved = open(path, "rb").read()
        nothing = raised()
        check("no line and nothing kept: the saved history is not written again",
              nothing == [] and open(path, "rb").read() == saved, bs.load_history())
        hub_fixture(root)
        raised()
        check("and none is made where there was none", not os.path.exists(path), os.path.exists(path))
        hub_fixture(root, {hub_day(0): {"_alerts": {"old": {"since": z(hours=9), "seen": z(minutes=gap + 1)}},
                                        "yt.en.youtube": {"subscribers": 7}}})
        raised()
        check("no line now and the kept one too old: the history lets go of it and keeps the day's numbers",
              bs.load_history() == {hub_day(0): {"yt.en.youtube": {"subscribers": 7}}}, bs.load_history())
        hub_fixture(root)
        twice = raised("a", "a")
        check("two lines of one key stand since the same build", twice == [t(0), t(0)] and list(kept()) == ["a"], twice)

        # whole builds of the made-up hub: every channel's newest video is two days old, so each has a line
        bs.NOW = NOW
        hub_fixture(root)
        pages = {lang: (200, YT_NEW_PAGE % "64") for lang in CHANNELS}
        data, _, hist, _ = hub_build(pages)
        w = data["warnings"]
        check("a whole build dates every line by its own time and keeps as many rows as it raised lines",
              len(w) == 5 and all(x["since"] == t(0) and x["kind"] and x["owner"] for x in w)
              and sorted(hist[hub_day(0)]["_alerts"]) == sorted(x["key"] for x in w), w)
        bs.NOW = NOW + dt.timedelta(minutes=30)
        data, _, _, _, said = hub_build(pages, show=True)
        check("the next build, half an hour later: every line still stands since the first one, and the build's own "
              "log says so",
              [x["since"] for x in data["warnings"]] == [t(0)] * 5
              and said.count(f"(since {t(0)})") == 5 and f"nothing posted for 2 d 0 h (since {t(0)})" in said,
              [x for x in said.splitlines() if "since" in x])
        bs.NOW = NOW + dt.timedelta(minutes=60)
        data, _, _, _ = hub_build(pages, feeds={CHANNELS["en"]: [t(50)]})
        keys = [x["key"] for x in data["warnings"]]
        bs.NOW = NOW + dt.timedelta(minutes=90)
        data, _, _, _ = hub_build(pages)
        en = [x["since"] for x in data["warnings"] if x["key"] == "yt/en.youtube/silent"]
        check("a channel that posted has no line in that build, and its line is the old one when it is back",
              "yt/en.youtube/silent" not in keys and len(keys) == 4 and en == [t(0)], (keys, en))
        saved = open(path, "rb").read()
        bs.NOW = NOW + dt.timedelta(minutes=120)
        data, _, _, web = hub_build(pages, offline=True)
        w = data["warnings"]
        check("a build without the network names its lines and dates none, asks nothing, and leaves the saved "
              "history as it is",
              w and all("since" not in x and x["key"] and x["kind"] and x["owner"] for x in w)
              and web.asked == [] and open(path, "rb").read() == saved, w)
    finally:
        bs.NOW = NOW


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
                    if "is_ai_generated" in fields:        # the account's whole list, in two pages (see 11c)
                        since = bs.parse_time(bs.IG_LABEL_SINCE)
                        new, old = bs.iso(since + dt.timedelta(hours=1)), bs.iso(since - dt.timedelta(days=20))

                        def reel(n, when, **more):
                            return {"id": str(n), "timestamp": when, "permalink": f"https://example.com/reel/{n}", **more}
                        if not params.get("after"):
                            return {"data": [reel(1, new, is_ai_generated=True), reel(2, new, is_ai_generated=False)],
                                    "paging": {"cursors": {"after": "page-2"}, "next": "https://example.com/next"}}
                        return {"data": [reel(3, old, is_ai_generated=True), reel(4, old, is_ai_generated=False),
                                         reel(5, old)], "paging": {"cursors": {"after": "the-end"}}}
                    post = {"id": "1", "permalink": "https://example.com/reel/1", "timestamp": bs.iso(t(hours=5)),
                            "media_product_type": "REELS", "like_count": 3, "comments_count": 0}
                    if "caption" in fields:
                        post["caption"] = "Lesson 7:\n  how to say   you are hungry " + "#darija " * 20
                    if "insights" in fields:
                        given = {"views": 1200, "reach": 0, "saved": 4, "shares": 2, "ig_reels_avg_watch_time": 8300,
                                 "reels_skip_rate": 41.5}
                        wanted = re.search(r"insights\.metric\(([^)]*)\)", fields).group(1).split(",")
                        post["insights"] = {"data": [{"name": n, "values": [{"value": given[n]}]} for n in wanted]}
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
              and len([f for f in asked if "like_count" in f]) == 1, (row, asked))
        row = instagram("caption")
        check("Instagram: no caption allowed: the views are still read, the title is empty",
              row["media"][0]["title"] == "" and row["media"][0]["views"] == 1200
              and [("caption" in f, "insights" in f) for f in asked if "like_count" in f] == [(True, True), (False, True)],
              (row, asked))
        row = instagram("caption", "insights")
        check("Instagram: neither allowed: the posts are still listed, for the proof that a due post went out",
              row["media"][0]["title"] == "" and row["media"][0]["views"] is None
              and row["media"][0]["link"] == "https://example.com/reel/1" and len([f for f in asked if "like_count" in f]) == 3,
              (row, asked))
        check("Instagram: a list that came without its views is asked nothing more",
              not any("saved" in f for f in asked) and "watched_note" not in row, (row, asked))

        # 11b. how a reel was watched (saves, shares, average watch time, skipped in the first 3 seconds): a call of
        # its own, so that a metric Meta refuses can never cost the views
        watched = ("saves", "shares", "watch_avg", "skip_rate")
        row = instagram()
        check("Instagram: how a reel was watched is asked for in a call of its own and lands beside its views",
              [row["media"][0].get(k) for k in watched] == [4, 2, 8300, 41.5] and row["media"][0]["views"] == 1200
              and [f for f in asked if "saved" in f]
              == ["id,insights.metric(saved,shares,ig_reels_avg_watch_time,reels_skip_rate)"]
              and "watched_note" not in row, (row, asked))
        row = instagram("reels_skip_rate")
        check("Instagram: Meta refuses the skip rate: the other three are still read, and a note says why",
              [row["media"][0].get(k) for k in watched] == [4, 2, 8300, None] and row["media"][0]["views"] == 1200
              and [f for f in asked if "saved" in f][1:] == ["id,insights.metric(saved,shares,ig_reels_avg_watch_time)"]
              and "#100" in row.get("watched_note", ""), (row, asked))
        row = instagram("saved")
        check("Instagram: Meta refuses all of them: views, title and link are as before, and a note says why",
              not any(k in row["media"][0] for k in watched) and row["media"][0]["views"] == 1200
              and row["media"][0]["title"].startswith("Lesson 7") and row["media"][0]["link"] == "https://example.com/reel/1"
              and len([f for f in asked if "saved" in f]) == 2 and "#100" in row.get("watched_note", ""), (row, asked))
        rows = bs.instagram_recent([{"at": bs.iso(t(hours=5)), "link": "https://example.com/reel/1", "views": 1200,
                                     "reach": 900, "likes": 3, "comments": 0, "title": "one", "saves": 4,
                                     "watch_avg": 8300, "skip_rate": 0},
                                    {"at": bs.iso(t(hours=9)), "link": "https://example.com/reel/2", "views": 7}])
        check("Instagram: the numbers file shows how a reel was watched only where Meta gave it, and keeps a zero",
              [rows[0].get(k) for k in watched] == [4, None, 8300, 0] and "shares" not in rows[0]
              and set(rows[1]) == {"at", "link", "views", "reach", "likes", "comments", "title"} and rows[1]["title"] == "",
              rows)

        # 11c. Instagram's AI label: the account's whole list, in calls of their own
        row = instagram()
        lab = row.get("ai_labels") or {}
        check("Instagram: the AI label is read for the whole account, page after page, and lands on the listed post",
              (lab.get("posts"), lab.get("with_label"), lab.get("without_label"), lab.get("not_told")) == (5, 2, 2, 1)
              and [x["link"] for x in lab["old_with_label"]] == ["https://example.com/reel/3"]
              and [x["link"] for x in lab["new_without_label"]] == ["https://example.com/reel/2"]
              and row["media"][0].get("ai_label") is True and len([f for f in asked if "is_ai_generated" in f]) == 2
              and "ai_note" not in row, (lab, asked))
        row = instagram("is_ai_generated")
        check("Instagram: Meta refuses the AI label: views, title and watch numbers are as before, and a note says why",
              "ai_labels" not in row and "#100" in row.get("ai_note", "") and row["media"][0]["views"] == 1200
              and [row["media"][0].get(k) for k in watched] == [4, 2, 8300, 41.5] and "ai_label" not in row["media"][0]
              and row["media"][0]["title"].startswith("Lesson 7"), (row, asked))
        row = instagram("caption", "insights")
        check("Instagram: the AI label is still read when the views are refused",
              (row.get("ai_labels") or {}).get("posts") == 5 and row["media"][0].get("ai_label") is True
              and row["media"][0]["views"] is None, row)
        rows = bs.instagram_recent([{"at": bs.iso(t(hours=5)), "link": "https://example.com/reel/1", "views": 1,
                                     "ai_label": False},
                                    {"at": bs.iso(t(hours=9)), "link": "https://example.com/reel/2", "views": 7}])
        check("Instagram: the numbers file says whether a reel carries the AI label only where Meta told it",
              rows[0].get("ai_label") is False and "ai_label" not in rows[1], rows)

        # 12. reels that their project posts straight to Instagram (The Dark Told Me, "ig_direct": true)
        direct_fixture(root)
        p, acc = build("reels")
        en, ar, tt = acc["en.instagram"], acc["ar.instagram"], acc["en.tiktok"]
        en["ai_labels"] = {"new_without_label": [{"at": bs.iso(t(hours=2)), "link": "https://example.com/reel/9"}]}
        bare = [w for w in bs.warnings([p], {}, {}) if w["kind"] == "no_ai_label"]
        del en["ai_labels"]
        check("a reel that went out without Instagram's AI label gets a warning line with its link",
              len(bare) == 1 and bare[0]["level"] == "warn" and bare[0]["link"] == "https://example.com/reel/9"
              and bare[0]["key"] == "reels/en.instagram/no_ai_label" and "1 reel posted since" in bare[0]["text"], bare)
        check("no such line for an account whose new reels all carry the label",
              not [w for w in bs.warnings([p], {}, {}) if w["kind"] == "no_ai_label"])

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

        subscriber_checks(os.path.join(tmp, "hub"))
        hidden_count_checks(os.path.join(tmp, "page"))
        label_checks(os.path.join(tmp, "label"))
        poster_checks(os.path.join(tmp, "turn"))
        odd_file_checks(os.path.join(tmp, "odd"))
        overdue_checks(os.path.join(tmp, "due"))
        pace_checks(os.path.join(tmp, "pace"))
        alert_checks(os.path.join(tmp, "alerts"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    bad = [n for n, ok in checks if not ok]
    print(f"\n{len(checks) - len(bad)} of {len(checks)} checks passed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
