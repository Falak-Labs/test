#!/usr/bin/env python3
"""Proves the tool that keeps Ahmad's computer the home copy of everything (pc_sync.py). No network, no real file.

In a temp folder it builds a made-up GitHub repo with branches, a made-up home folder, a made-up video host and
made-up GitHub releases, and runs the tool's real commands on them (first-copy, sync, verify, status). It looks at
where every file landed, byte for byte, and at what the tool does when a video is remade, a place is taken, a link
is dead, too many links are dead, or a second run starts. At the end the tool's own download is tried against a
small server on this machine. Run by the workflow "Media store test", or by hand:

    python3 hub/storage/pc_sync_selftest.py
"""
import contextlib
import glob
import hashlib
import http.server
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["VIDEOS_HUB_REPO"] = "/made-up/not-the-real-repo"                         # read when pc_sync is imported
os.environ["VIDEOS_HUB_API"] = "https://api.github.invalid/repos/made-up/videos"     # a host that cannot exist
sys.path.insert(0, HERE)
import pc_sync as pc  # noqa: E402

CDN = "https://cdn.videos.invalid/user_made-up"                  # the made-up video host (.invalid never resolves)
ASSETS = "https://github.invalid/made-up/videos/releases/download"
INSIDE = ("_code", "_backup", "_logs", "_manifest")              # the tool's own folders, not part of the library
checks = []


def check(name, ok, note=""):
    checks.append((name, bool(ok)))
    print(f"{'ok  ' if ok else 'FAIL'} {name}{': ' + str(note)[:600] if note and not ok else ''}", flush=True)


def body(name, size=None):
    """The made-up content of a file. Its name decides every byte, so any copy can be compared with it."""
    size = size or 300 + 7 * len(name)
    out, seed = b"", hashlib.sha256(name.encode()).digest()
    while len(out) < size:
        out += seed
        seed = hashlib.sha256(seed).digest()
    return out[:size]


def as_json(value):
    return json.dumps(value, indent=1).encode()


class Repo:
    """A made-up repo on "GitHub": a bare git folder whose branches are written without a checkout."""

    def __init__(self, path):
        self.path, self.n = path, 0
        self.env = dict(os.environ, GIT_AUTHOR_NAME="Selftest", GIT_AUTHOR_EMAIL="selftest@example.invalid",
                        GIT_COMMITTER_NAME="Selftest", GIT_COMMITTER_EMAIL="selftest@example.invalid")
        subprocess.run(["git", "init", "--quiet", "--bare", "--initial-branch=main", path], check=True)

    def git(self, *args, data=None, index=None, check=True):
        env = dict(self.env, GIT_INDEX_FILE=index) if index else self.env
        r = subprocess.run(["git", "-C", self.path, *args], input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, env=env)
        if check and r.returncode != 0:
            raise RuntimeError(f"git {' '.join(args[:2])}: {r.stderr.decode('utf-8', 'replace').strip()[-300:]}")
        return r.stdout.decode().strip()

    def head(self, branch):
        return self.git("rev-parse", "--verify", "--quiet", f"refs/heads/{branch}", check=False) or None

    def push(self, branch, files=None, drop=(), links=None, start=None):
        """One new commit on `branch`: write `files` ({path: bytes}), add `links` (symlinks), take `drop` out.
        A branch that does not exist yet starts empty, or as a copy of branch `start`."""
        self.n += 1
        index = f"{self.path}.index-{self.n}"                       # a new, empty index for every commit
        parent = self.head(branch) or (self.head(start) if start else None)
        if parent:
            self.git("read-tree", parent, index=index)
        for mode, group in (("100644", files or {}), ("120000", {k: v.encode() for k, v in (links or {}).items()})):
            for path, data in group.items():
                blob = self.git("hash-object", "-w", "--stdin", data=data)
                self.git("update-index", "--add", "--cacheinfo", f"{mode},{blob},{path}", index=index)
        if drop:                                                    # mode 0 takes a path out of the index
            self.git("update-index", "--index-info", index=index,
                     data="".join(f"0 {'0' * 40}\t{path}\n" for path in drop).encode())
        tree = self.git("write-tree", index=index)
        commit = self.git("commit-tree", tree, *(["-p", parent] if parent else []), "-m", f"made-up commit {self.n}")
        self.git("update-ref", f"refs/heads/{branch}", commit)

    def plain_files(self, branch):
        """The paths of a branch that are files (no symlinks)."""
        return [line.split("\t", 1)[1] for line in self.git("ls-tree", "-r", branch).splitlines()
                if line.split()[0] == "100644"]


class Host:
    """The made-up video host and the made-up release downloads: link -> bytes. Stands in for pc_sync.download."""

    def __init__(self):
        self.files, self.asked = {}, []

    def download(self, url, tmp, tries=4):
        self.asked.append(url)
        data = self.files.get(url)
        if data is None:
            raise pc.Fail("HTTP 404")
        with open(tmp, "wb") as f:
            f.write(data)
        return len(data), hashlib.sha256(data).hexdigest(), {"etag": None, "modified": None, "type": "video/mp4"}

    def times(self, url):
        return self.asked.count(url)


def new_home(work, name, repo):
    """An empty home folder that holds only the frozen backup of the made-up repo, as on the real computer."""
    home = os.path.join(work, name)
    os.makedirs(os.path.join(home, "_backup"))
    subprocess.run(["git", "clone", "--quiet", "--mirror", repo.path, os.path.join(home, "_backup", "test-full.git")],
                   check=True)
    return home


def log_text(home):
    return "".join(open(p, encoding="utf-8").read() for p in sorted(glob.glob(os.path.join(home, "_logs", "*.log"))))


def run(command, home):
    """Run the tool as cron does. Returns (exit code, what this run wrote to the log and printed)."""
    before, old_argv, out = len(log_text(home)), sys.argv, io.StringIO()
    sys.argv = ["pc_sync.py", command, "--home", home, "--quiet"]
    try:
        with contextlib.redirect_stdout(out):
            code = pc.main()
    finally:
        sys.argv = old_argv
    return code, log_text(home)[before:] + out.getvalue()


def library(home):
    """Every file of the home folder outside the tool's own folders: {place: bytes}."""
    found = {}
    for top, dirs, names in os.walk(home):
        if top == home:
            dirs[:] = [d for d in dirs if d not in INSIDE]
            names = [n for n in names if n != "README-VideosHub.txt"]
        for n in names:
            full = os.path.join(top, n)
            with open(full, "rb") as f:
                found[os.path.relpath(full, home).replace(os.sep, "/")] = f.read()
    return found


def differs(have, want):
    """In words, how the home folder differs from what it must hold ('' when it does not)."""
    out = [f"missing {p}" for p in sorted(set(want) - set(have))]
    out += [f"not expected {p}" for p in sorted(set(have) - set(want))]
    out += [f"other bytes in {p}" for p in sorted(set(have) & set(want)) if have[p] != want[p]]
    return "; ".join(out)


def record(home, place):
    with open(os.path.join(home, "_manifest", "library.json"), encoding="utf-8") as f:
        return json.load(f)["files"].get(place) or {}


def write(home, place, data):
    full = os.path.join(home, *place.split("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb") as f:
        f.write(data)


# ---------------------------------------------------------------- the made-up world

MAIN = {   # a file on main -> the place it must have at home (None: code or text, it stays in the code copy)
    "media/ep300-kettle-en.mp4": "build-it/congrats-engineer-en/episodes/ep300-kettle-en.mp4",
    "media/ep300-kettle-ar.mp4": "build-it/kef-tenbeni-ar/episodes/ep300-kettle-ar.mp4",
    "media/sm30-show-en.mp4": "build-it/congrats-engineer-en/show/sm30-show-en.mp4",
    "media/other.png": "build-it/_project/media/other.png",
    "kit/voice/line.wav": "build-it/_project/kit/voice/line.wav",
    "scary/art/pic.png": "dark-told-me/_project/scary/art/pic.png",
    "yallah/art/a.png": "yallah-say/_project/yallah/art/a.png",
    "islamic/take.wav": "islamic/_project/islamic/take.wav",
    "docs/logo.png": "_shared/docs/logo.png",
    "README.md": None,
    "scripts/post.py": None,
    "youtube/long/notes.txt": None,
    "scary/long/README.md": None,
}
LISTS = {  # the small JSON files on main that name the videos on the video host
    "scary/config.json": {"raw_base": CDN + "/", "note": "made up"},
    # The Dark Told Me: short videos from the posting queue, one video queued under two names (file names only)
    "scary/queue/tale-en.json": {"slug": "tale-en", "platforms": ["tiktok"], "ig_direct": True,
                                 "en": {"video": "tale-en.mp4", "caption": "made up"}},
    "scary/queue/t-en-youtube.json": {"slug": "t-en-youtube", "en": {"video": "tale-en.mp4"}},
    "scary/queue/tale-ar.json": {"slug": "tale-ar", "ar": {"video": CDN + "/tale-ar.mp4"}},
    "scary/long/tale.json": {"slug": "tale-long",
                             "en": {"video": "tale-long-en.mp4", "thumb": "tale-long-en.jpg", "title": "A tale"},
                             "ar": {"video": "tale-long-ar.mp4", "thumb": "tale-long-ar.jpg"}},
    # Build-It: one file per long video (full links, one with a question mark part; one file name only, no slug)
    "youtube/long/long-2026-12-18-1-machines.json": {
        "slug": "long-2026-12-18-1-machines",
        "en": {"video": CDN + "/machines-en.mp4", "thumb": CDN + "/machines-en.png", "title": "10 machines",
               "youtube": "made-up-id"},
        "ar": {"video": CDN + "/machines-ar.mp4?download=1"}},
    "youtube/long/bare.json": {"ar": {"video": "bare-ar.mp4"}},
    "youtube/long/other-language.json": {"slug": "french", "fr": {"video": CDN + "/french.mp4"}},
    # ... and what must be passed over without stopping the run
    "youtube/long/plain-http.json": {"slug": "plain-http", "en": {"video": "http://cdn.videos.invalid/plain.mp4"}},
    "youtube/long/a-list.json": [1, 2],
    "youtube/long/odd-values.json": {"slug": "odd", "en": {"video": 7, "thumb": ""}, "ar": "not a part", "count": 3},
    "youtube/ledger.json": {"en": {"video": CDN + "/never.mp4"}},          # JSON, but not in a list folder
    # Yallah Say
    "yallah/long/lesson-12.json": {"slug": "lesson-12", "ma": {"video": CDN + "/lesson-12-ma.mp4"},
                                   "pa": {"video": CDN + "/lesson-12-pa.mp4", "thumb": CDN + "/lesson-12-pa.webp"}},
}
ON_HOST = {  # the place a video of the video host must have at home -> its name on the host
    "dark-told-me/the-dark-told-me-en/videos/tale-en.mp4": "tale-en.mp4",
    "dark-told-me/the-dark-told-me-ar/videos/tale-ar.mp4": "tale-ar.mp4",
    "dark-told-me/the-dark-told-me-en/long/tale-long.mp4": "tale-long-en.mp4",
    "dark-told-me/the-dark-told-me-en/long/tale-long-thumb.jpg": "tale-long-en.jpg",
    "dark-told-me/the-dark-told-me-ar/long/tale-long.mp4": "tale-long-ar.mp4",
    "dark-told-me/the-dark-told-me-ar/long/tale-long-thumb.jpg": "tale-long-ar.jpg",
    "build-it/congrats-engineer-en/long/long-2026-12-18-1-machines.mp4": "machines-en.mp4",
    "build-it/congrats-engineer-en/long/long-2026-12-18-1-machines-thumb.png": "machines-en.png",
    "build-it/kef-tenbeni-ar/long/long-2026-12-18-1-machines.mp4": "machines-ar.mp4?download=1",
    "build-it/kef-tenbeni-ar/long/bare.mp4": "bare-ar.mp4",
    "build-it/_project/lang-fr/long/french.mp4": "french.mp4",
    "yallah-say/yallah-say-ma/long/lesson-12.mp4": "lesson-12-ma.mp4",
    "yallah-say/yallah-say-pa/long/lesson-12.mp4": "lesson-12-pa.mp4",
    "yallah-say/yallah-say-pa/long/lesson-12-thumb.webp": "lesson-12-pa.webp",
}
BRANCHES = {  # branch -> (a copy of main first?, {path: its place at home, or None when it is not copied out})
    # a branch the tool knows: all of it is copied, also a file that main holds too (yallah/art/a.png)
    "yallah-media": (False, {
        "yallah-say-ma-lesson1.mp4": "yallah-say/yallah-say-ma/videos/yallah-say-ma-lesson1.mp4",
        "yallah-say-pa-lesson1.mp4": "yallah-say/yallah-say-pa/videos/yallah-say-pa-lesson1.mp4",
        "notes/plan.txt": "yallah-say/_project/yallah-media/notes/plan.txt",
        "yallah/art/a.png": "yallah-say/_project/yallah-media/yallah/art/a.png"}),
    "show-sm31": (False, {
        "sm31-en-full.mp4": "build-it/congrats-engineer-en/show/sm31-en-full.mp4",
        "sm31-ar-thumb.jpg": "build-it/kef-tenbeni-ar/show/sm31-ar-thumb.jpg",
        "work/cut.wav": "build-it/_project/show/show-sm31/work/cut.wav"}),
    "isl-out": (False, {"out/x.mp4": "islamic/_project/isl-out/out/x.mp4"}),
    # somebody's work branch, a copy of main with three changes: only those three are copied
    "feature/try-new-voice": (True, {
        "scripts/post.py": "_unsorted/feature_try-new-voice/scripts/post.py",
        "media/ep301-draft-en.mp4": "_unsorted/feature_try-new-voice/media/ep301-draft-en.mp4",
        "media/copy-of-other.png": "_unsorted/feature_try-new-voice/media/copy-of-other.png"}),
    # a work branch whose one new video main holds too by now (its pull request was merged): nothing is copied
    "feature/merged-idea": (True, {"media/ep305-idea-en.mp4": None}),
    # a branch no rule names that shares nothing with main: all of it is copied, as before
    "uploads": (False, {"SHEET.json": "_unsorted/uploads/SHEET.json",
                        "ep300-kettle-en.mp4": "_unsorted/uploads/ep300-kettle-en.mp4"}),
    # code and status branches: never copied out
    "hub/some-change": (True, {"media/only-on-a-hub-branch.mp4": None}),
    "claude/fix-thing": (True, {"media/only-on-a-claude-branch.mp4": None}),
    "hub-status": (False, {"dashboard.json": None}),
}
OTHER_BYTES = {  # (branch, path) -> the name that decides the file's bytes, where that is not its own path
    ("feature/try-new-voice", "scripts/post.py"): "post.py as changed on the work branch",
    ("feature/try-new-voice", "media/copy-of-other.png"): "media/other.png",       # main's picture under a new name
}


def build_world(repo, host):
    """Fill the made-up repo and video host; return what the home folder must hold after the first copy."""
    files = {path: body(path) for path in MAIN}
    files.update({path: as_json(value) for path, value in LISTS.items()})
    files["youtube/long/broken.json"] = b"{not json"
    files["youtube/long/old-list.json.bak"] = as_json({"slug": "kept-aside", "en": {"video": CDN + "/never.mp4"}})
    repo.push("main", files, links={"media/latest.mp4": "ep300-kettle-en.mp4"})
    want = {place: body(path) for path, place in MAIN.items() if place}
    for branch, (from_main, entries) in BRANCHES.items():
        data = {path: body(OTHER_BYTES.get((branch, path), path)) for path in entries}
        repo.push(branch, data, start="main" if from_main else None)
        want.update({place: data[path] for path, place in entries.items() if place})
    merged = "media/ep305-idea-en.mp4"                            # main gets the work branch's video (a merge)
    repo.push("main", {merged: body(merged)})
    want["build-it/congrats-engineer-en/episodes/ep305-idea-en.mp4"] = body(merged)
    for place, name in ON_HOST.items():
        host.files[f"{CDN}/{name}"] = body("host:" + name)
        want[place] = body("host:" + name)
    host.files[f"{CDN}/never.mp4"] = body("host:never.mp4")      # on the host, but no list file names it
    return want


def asset(number, tag, name, data, digest=None):
    return {"id": number, "name": name, "state": "uploaded", "size": len(data),
            "browser_download_url": f"{ASSETS}/{tag}/{name}",
            "digest": "sha256:" + (digest or hashlib.sha256(data).hexdigest())}


# ---------------------------------------------------------------- the checks

def first_copy_and_sync(home, repo, host, want):
    code, said = run("first-copy", home)
    have = library(home)
    check("first copy: it ends without a problem", code == 0 and "RESULT: everything matches" in said, said[-600:])
    check("first copy: every file is in its place, byte for byte, and nothing else is there",
          have == want, differs(have, want))
    for project, channel in (("build-it", "congrats-engineer-en"), ("build-it", "kef-tenbeni-ar"),
                             ("dark-told-me", "the-dark-told-me-en"), ("dark-told-me", "the-dark-told-me-ar"),
                             ("yallah-say", "yallah-say-ma"), ("yallah-say", "yallah-say-pa")):
        place = f"{project}/{channel}/long/"
        check(f"first copy: the long videos of {channel} are in {place}", any(p.startswith(place) for p in have))
    check("a video that the queue names twice is fetched once and takes the shortest name",
          host.times(f"{CDN}/tale-en.mp4") == 1 and record(
              home, "dark-told-me/the-dark-told-me-en/videos/tale-en.mp4").get("also_queued_as") == ["t-en-youtube"])
    check("every video of the video host is fetched exactly once",
          sorted(host.asked) == sorted(f"{CDN}/{name}" for name in ON_HOST.values()),
          sorted(set(host.asked) ^ {f"{CDN}/{name}" for name in ON_HOST.values()}))
    check("a JSON file outside the list folders, and a file in one whose name does not end in .json, is not read",
          host.times(f"{CDN}/never.mp4") == 0)
    check("a list file that is not valid JSON is named and passed over",
          "youtube/long/broken.json is not valid JSON, skipped" in said)
    check("a link that is not https is named and passed over",
          "youtube/long/plain-http.json names a link that is not https, skipped" in said)
    with open(os.path.join(home, "_manifest", "branches.json"), encoding="utf-8") as f:
        numbers = json.load(f)["branches"]
    work = numbers.get("feature/try-new-voice", {})
    same = len(repo.plain_files("feature/try-new-voice")) - 3      # everything but what the branch changed or added
    check("a work branch: only what it changed or added is copied (3 files), main's own files are not copied twice",
          work.get("copy_files") == 3 and work.get("as_on_main") == same, work)
    check("a work branch whose new video main holds too by now: nothing is copied a second time",
          numbers.get("feature/merged-idea", {}).get("copy_files") == 0, numbers.get("feature/merged-idea"))
    known = numbers.get("yallah-media", {})
    check("a branch the tool knows is copied whole, also a file that main holds too",
          known.get("copy_files") == 4 and not known.get("as_on_main"), known)
    check("code and status branches are not copied out",
          all(numbers.get(b, {}).get("skipped") for b in ("hub/some-change", "claude/fix-thing", "hub-status")))
    check("a symlink is counted and not copied", numbers.get("main", {}).get("links") == 1)
    check("the run names the tool's version in the log",
          f"first-copy started (pc_sync version {pc.VERSION})" in said and pc.AGENT.endswith(f"/{pc.VERSION}"))
    with open(os.path.join(home, "README-VideosHub.txt"), encoding="utf-8") as f:
        check("the home folder gets its README", "long/" in f.read())

    asked = len(host.asked)
    code, said = run("sync", home)
    check("the next hourly run finds nothing new, fetches nothing and changes nothing",
          code == 0 and "sync: 0 new files" in said and len(host.asked) == asked and library(home) == want,
          said[-300:] + differs(library(home), want))

    code, said = run("verify", home)
    check("verify: every saved file matches its record", code == 0 and "0 problems" in said, said[-300:])
    place = "build-it/kef-tenbeni-ar/long/bare.mp4"
    good = want[place]
    write(home, place, bytes([good[0] ^ 1]) + good[1:])            # the test damages its own made-up file
    code, said = run("verify", home)
    check("verify: a saved file whose bytes changed is named",
          code == 1 and f"PROBLEM {place}: content differs" in said, said[-300:])
    write(home, place, good)
    code, said = run("status", home)
    check("status names the tool's version and what is saved",
          code == 0 and f"Tool: pc_sync version {pc.VERSION}" in said and f"Saved here: {len(want)} files" in said,
          said)


def a_new_day(home, repo, host, want, seen):
    """A new long video, a remade one, a changed video in git, a place that is taken and a dead link, in one run."""
    machines = "build-it/congrats-engineer-en/long/long-2026-12-18-1-machines.mp4"
    kettle = "build-it/congrats-engineer-en/episodes/ep300-kettle-en.mp4"
    taken = "build-it/kef-tenbeni-ar/long/long-2026-12-19-1-bridges.mp4"
    gone = "build-it/congrats-engineer-en/long/gone.mp4"
    first = dict(LISTS["youtube/long/long-2026-12-18-1-machines.json"])
    first["en"] = dict(first["en"], video=CDN + "/machines-en-take2.mp4")
    remade = body("kettle, made again", size=len(want[kettle]))    # other bytes, the very same size
    repo.push("main", {
        "youtube/long/long-2026-12-19-1-bridges.json": as_json({"slug": "long-2026-12-19-1-bridges",
                                                                "en": {"video": CDN + "/bridges-en.mp4"},
                                                                "ar": {"video": CDN + "/bridges-ar.mp4"}}),
        "youtube/long/long-2026-12-18-1-machines.json": as_json(first),
        "youtube/long/gone.json": as_json({"slug": "gone", "en": {"video": CDN + "/gone-en.mp4"}}),
        "media/ep300-kettle-en.mp4": remade,
    })
    for name in ("bridges-en.mp4", "bridges-ar.mp4", "machines-en-take2.mp4"):
        host.files[f"{CDN}/{name}"] = body("host:" + name)
    mine = body("a file somebody put there by hand")
    write(home, taken, mine)
    old_machines, old_kettle = want[machines], want[kettle]
    want.update({
        "build-it/congrats-engineer-en/long/long-2026-12-19-1-bridges.mp4": body("host:bridges-en.mp4"),
        taken: mine,
        "_conflicts/" + taken: body("host:bridges-ar.mp4"),
        machines: body("host:machines-en-take2.mp4"),
        f"_versions/{machines[:-4]}.{hashlib.sha256(old_machines).hexdigest()[:8]}.mp4": old_machines,
        kettle: remade,
        f"_versions/{kettle[:-4]}.{record(home, kettle).get('git', '?')[:8]}.mp4": old_kettle,
    })
    code, said = run("sync", home)
    have = library(home)
    check("a new day: the run reports a problem (a place is taken, a link is dead)", code == 1, said[-400:])
    check("a new day: new long video saved, remade ones replaced, their older versions kept in _versions/",
          have == want, differs(have, want))
    check("when main moves on, an older work branch does not get main's older files copied",
          sum(1 for p in have if p.startswith("_unsorted/feature_")) == 3,
          sorted(p for p in have if p.startswith("_unsorted/feature_")))
    check("a place taken by a file the tool did not put there: that file stays, the new one goes to _conflicts/",
          have.get(taken) == mine and have.get("_conflicts/" + taken) == body("host:bridges-ar.mp4")
          and f"CONFLICT: {taken} already holds a file this tool did not put there" in said)
    check("a dead link is named, and the rest of the run is still done",
          f"FAILED {gone}: HTTP 404" in said and gone not in have and taken in have)
    seen.update(have.values())

    # an hour later the link works, and the place is still taken
    host.files[f"{CDN}/gone-en.mp4"] = body("host:gone-en.mp4")
    want[gone] = body("host:gone-en.mp4")
    code, said = run("sync", home)
    have = library(home)
    check("an hour later: the link that works now is saved, and a place that is still taken is still a problem",
          code == 1 and have == want and "0 failed, 1 conflicts" in said, differs(have, want) or said[-300:])
    check("an hour later: no second copy in _conflicts/", "the new file is already in" in said and have == want)
    seen.update(have.values())

    aside = "_mine/bridges-by-hand.mp4"
    os.makedirs(os.path.join(home, "_mine"))
    os.replace(os.path.join(home, *taken.split("/")), os.path.join(home, *aside.split("/")))   # the test's own file
    del want[taken]
    want.update({aside: mine, taken: body("host:bridges-ar.mp4")})
    code, said = run("sync", home)
    have = library(home)
    check("once the place is free the file is saved there and the run is clean again",
          code == 0 and have == want, differs(have, want) or said[-300:])
    seen.update(have.values())


def many_dead_links(home, repo, host, want):
    dead = {f"youtube/long/dead-{i}.json": as_json({"slug": f"dead-{i}", "en": {"video": f"{CDN}/dead-{i}.mp4"}})
            for i in range(1, 8)}
    repo.push("main", dead)
    code, said = run("sync", home)
    tried = sum(host.times(f"{CDN}/dead-{i}.mp4") for i in range(1, 8))
    check("seven dead links in a row: the downloads stop after five and say how many were not tried",
          code == 1 and tried == 5 and "STOPPED the CDN downloads after 5 failures in a row" in said
          and library(home) == want, f"tried {tried}; {said[-300:]}")
    repo.push("main", drop=list(dead))
    code, said = run("sync", home)
    check("when the dead links leave the lists, the run is clean again",
          code == 0 and library(home) == want, said[-300:])


def one_run_at_a_time(home, want):
    lock = pc.Lock(home).path
    with open(lock, "w") as f:
        f.write(str(os.getpid()))                                   # a run that is alive: this test itself
    code, said = run("sync", home)
    check("a second run while one is working stops at once and leaves the first one's lock alone",
          code == 1 and "another run is still working" in said and os.path.exists(lock) and library(home) == want,
          said[-300:])
    child = subprocess.Popen([sys.executable, "-c", "pass"])
    child.wait()
    with open(lock, "w") as f:
        f.write(str(child.pid))                                     # a run that died without cleaning up
    code, said = run("sync", home)
    check("a lock left by a run that died is taken over", code == 0 and not os.path.exists(lock), said[-300:])


def releases(home, host, want):
    """GitHub releases: AI footage, the hub's media store, another release, and what must be left out."""
    clips = {f"clip{i:02}.mp4": body(f"clip{i:02}") for i in range(1, 32)}
    lamp, lesson, notes = body("store:ep302-lamp-en"), body("store:lesson2"), body("release notes")
    kettle_ar = want["build-it/kef-tenbeni-ar/episodes/ep300-kettle-ar.mp4"]      # the bytes git has for it
    wrong = asset(205, "hub-media-build-it-2026-12", "main__media__ep304-wrong-en.mp4", body("store:ep304"),
                  digest=hashlib.sha256(b"other bytes").hexdigest())
    store = [asset(201, "hub-media-build-it-2026-12", "main__media__ep302-lamp-en.mp4", lamp),
             asset(202, "hub-media-build-it-2026-12", "main__media__ep300-kettle-ar.mp4", kettle_ar),
             asset(203, "hub-media-build-it-2026-12", "main__media__ep303-fan-en.mp4.hub-part", body("half a file")),
             asset(204, "hub-media-build-it-2026-12", "yallah-media__yallah-say-ma-lesson2.mp4", lesson),
             wrong]
    footage = [asset(100 + i, "ai-media", name, data) for i, (name, data) in enumerate(sorted(clips.items()), 1)]
    listed = [
        {"id": 1, "tag_name": "ai-media", "assets": footage[:30]},     # GitHub cuts a long list short in this record
        {"id": 2, "tag_name": "hub-media-build-it-2026-12", "assets": store},
        {"id": 3, "tag_name": "hub-media-selftest-2026-12",
         "assets": [asset(301, "hub-media-selftest-2026-12", "selftest__x.bin", body("store test"))]},
        {"id": 4, "tag_name": "v1.0", "assets": [asset(401, "v1.0", "notes.pdf", notes)]},
        {"id": 5, "tag_name": "not-out-yet", "draft": True,
         "assets": [asset(501, "not-out-yet", "draft.mp4", body("draft"))]},
    ]
    state = {"down": False}

    def lists(url):                                                 # stands in for pc_sync.api_pages
        if state["down"]:
            raise urllib.error.URLError("made-up outage")
        if url.endswith("/releases"):
            return listed
        if url.endswith("/releases/1/assets"):
            return footage
        raise ValueError(f"a list the test did not expect: {url}")

    for rel in listed:
        for a in rel["assets"] if rel["id"] != 1 else footage:
            data = {**clips, "main__media__ep302-lamp-en.mp4": lamp, "main__media__ep300-kettle-ar.mp4": kettle_ar,
                    "yallah-media__yallah-say-ma-lesson2.mp4": lesson, "notes.pdf": notes,
                    "main__media__ep304-wrong-en.mp4": body("store:ep304")}.get(a["name"], body("must not be fetched"))
            host.files[f"{a['browser_download_url']}?v={a['id']}"] = data
    pc.api_pages = lists
    pc.REPO_URL = "https://github.com/made-up/videos.git"          # only now does the tool look for releases at all
    want.update({f"build-it/_project/ai-media/{name}": data for name, data in clips.items()})
    want.update({"build-it/congrats-engineer-en/episodes/ep302-lamp-en.mp4": lamp,
                 "yallah-say/yallah-say-ma/videos/yallah-say-ma-lesson2.mp4": lesson,
                 "_releases/v1.0/notes.pdf": notes})
    code, said = run("sync", home)
    have = library(home)
    check("releases: AI footage, the media store's videos and another release each land in their place",
          have == want, differs(have, want))
    check("releases: a list that GitHub cut short is read in full (31 of 31 files)",
          "build-it/_project/ai-media/clip31.mp4" in have)
    check("releases: a store video goes to the very place it had when it came from git",
          have.get("build-it/congrats-engineer-en/episodes/ep302-lamp-en.mp4") == lamp)
    rec = record(home, "build-it/kef-tenbeni-ar/episodes/ep300-kettle-ar.mp4")
    check("releases: a store video whose bytes are here already (from git) is noted, not fetched again",
          host.times(f"{ASSETS}/hub-media-build-it-2026-12/main__media__ep300-kettle-ar.mp4?v=202") == 0
          and rec.get("release") == "hub-media-build-it-2026-12" and rec.get("git"), rec)
    check("releases: a half-uploaded file, the store's own test release and a draft are left out",
          not any(host.times(f"{a['browser_download_url']}?v={a['id']}") for a in (store[2], listed[2]["assets"][0],
                                                                                   listed[4]["assets"][0])))
    check("releases: a file whose fingerprint differs from the one GitHub lists is not saved, and the run says so",
          code == 1 and "ep304-wrong-en.mp4: the fingerprint differs" in said
          and "build-it/congrats-engineer-en/episodes/ep304-wrong-en.mp4" not in have, said[-400:])
    wrong["digest"] = "sha256:" + hashlib.sha256(body("store:ep304")).hexdigest()
    want["build-it/congrats-engineer-en/episodes/ep304-wrong-en.mp4"] = body("store:ep304")
    code, said = run("sync", home)
    with open(os.path.join(home, "_manifest", "saved-from-releases.json"), encoding="utf-8") as f:
        held = {(x["release"], x["name"]) for x in json.load(f)["files"]}
    check("releases: with the right fingerprint it is saved, and the list of what is held from releases is written",
          code == 0 and library(home) == want and len(held) == 31 + 4 + 1
          and ("hub-media-build-it-2026-12", "main__media__ep304-wrong-en.mp4") in held,
          f"{len(held)} held; {said[-300:]}")
    state["down"] = True
    code, said = run("sync", home)
    check("releases: when GitHub's list cannot be read the run says so, keeps everything and goes on",
          code == 0 and "the list of GitHub releases could not be read" in said and library(home) == want, said[-300:])
    state["down"] = False


def no_host_folder(work, host):
    """A repo without the file that names the video host's folder: full links still work, bare names wait."""
    repo = Repo(os.path.join(work, "github-2.git"))
    repo.push("main", {"media/ep1-a-en.mp4": body("ep1"),
                       "youtube/long/x.json": as_json({"slug": "x", "en": {"video": CDN + "/x-en.mp4"},
                                                       "ar": {"video": "x-ar.mp4", "thumb": "x-ar.jpg"}})})
    for name in ("x-en.mp4", "x-ar.mp4", "x-ar.jpg"):
        host.files[f"{CDN}/{name}"] = body("host:" + name)
    pc.REPO_URL = repo.path
    home = new_home(work, "home-2", repo)
    want = {"build-it/congrats-engineer-en/episodes/ep1-a-en.mp4": body("ep1"),
            "build-it/congrats-engineer-en/long/x.mp4": body("host:x-en.mp4")}
    code, said = run("first-copy", home)
    check("no host folder named: a full link is saved, file names without a link are counted in one warning",
          code == 0 and library(home) == want and "2 files are named without a full link" in said,
          differs(library(home), want) or said[-400:])
    repo.push("main", {"scary/config.json": as_json({"raw_base": None})})
    code, said = run("sync", home)
    check("a host folder file that cannot be read: the run says so and still does not stop",
          code == 0 and library(home) == want and "scary/config.json could not be read" in said, said[-400:])
    repo.push("main", {"scary/config.json": as_json({"raw_base": CDN})})
    want.update({"build-it/kef-tenbeni-ar/long/x.mp4": body("host:x-ar.mp4"),
                 "build-it/kef-tenbeni-ar/long/x-thumb.jpg": body("host:x-ar.jpg")})
    code, said = run("sync", home)
    check("once the host folder is named, the waiting files are saved", code == 0 and library(home) == want,
          differs(library(home), want) or said[-400:])


def two_under_one_name(work):
    """Two different videos listed under one name: both are kept."""
    repo = Repo(os.path.join(work, "github-3.git"))
    repo.push("main", {"youtube/long/a.json": as_json({"slug": "same", "en": {"video": CDN + "/one.mp4"}}),
                       "youtube/long/b.json": as_json({"slug": "same", "en": {"video": CDN + "/two.mp4"}})})
    clone = os.path.join(work, "clone-3")
    subprocess.run(["git", "clone", "--quiet", repo.path, clone], check=True)
    cat = pc.Cat(clone)
    try:
        plan = pc.cdn_plan(clone, cat, lambda *a, **k: None)
    finally:
        cat.close()
    second = f"build-it/congrats-engineer-en/long/same-{hashlib.sha1((CDN + '/two.mp4').encode()).hexdigest()[:8]}.mp4"
    check("two different videos listed under one name: both get a place",
          {to: e["id"] for to, e in plan.items()} == {"build-it/congrats-engineer-en/long/same.mp4": CDN + "/one.mp4",
                                                      second: CDN + "/two.mp4"}, sorted(plan))


class Answers(http.server.BaseHTTPRequestHandler):
    """A small server on this machine that answers the way a video host can."""
    protocol_version = "HTTP/1.1"
    whole = body("a whole file", 300_000)

    def log_message(self, *args):
        pass

    def do_GET(self):
        self.close_connection = True
        what = self.path.split("?")[0]
        if what == "/missing.mp4":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8" if what == "/page.mp4" else "video/mp4")
        if what == "/chunked-cut.mp4":                    # an answer in pieces that ends in the middle of a piece
            self.send_header("Transfer-Encoding", "chunked")
            self.end_headers()
            self.wfile.write(b"400\r\n" + self.whole[:1024] + b"\r\n400\r\n" + self.whole[:100])
            return
        sent = {"/whole.mp4": self.whole, "/page.mp4": b"<html>sign in</html>", "/empty.mp4": b"",
                "/cut.mp4": self.whole[:1000]}[what]
        self.send_header("Content-Length", str(5000 if what == "/cut.mp4" else len(sent)))
        self.end_headers()
        self.wfile.write(sent)


def the_real_download(work, download):
    """pc_sync's own download against a server on this machine (no outside network)."""
    for name in ("NO_PROXY", "no_proxy"):
        os.environ[name] = ",".join(x for x in (os.environ.get(name), "127.0.0.1", "localhost") if x)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Answers)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base, tmp = f"http://127.0.0.1:{server.server_address[1]}", os.path.join(work, "download.part")
    try:
        size, sha, head = download(f"{base}/whole.mp4", tmp, tries=1)
        with open(tmp, "rb") as f:
            got = f.read()
        check("download: a whole file arrives byte for byte, with its size and fingerprint",
              got == Answers.whole and size == len(got) and sha == hashlib.sha256(got).hexdigest()
              and head.get("type") == "video/mp4")
        for what, link, why in (("a page instead of a file", "page", "answers with a page"),
                                ("no such file", "missing", "HTTP 404"),
                                ("fewer bytes than it announced", "cut", ""),      # the words differ by Python version
                                ("an empty file", "empty", "empty file"),
                                ("an answer in pieces that breaks off", "chunked-cut", "")):
            said = None
            try:
                download(f"{base}/{link}.mp4", tmp, tries=1)
            except pc.Fail as e:
                said = str(e)
            check(f"download: a link that gives {what} is refused and leaves no half file behind",
                  said is not None and why in said and not os.path.exists(tmp), said)
    finally:
        server.shutdown()
        server.server_close()


def main():
    host, real_download, real_lists, real_repo = Host(), pc.download, pc.api_pages, pc.REPO_URL
    pc.download = host.download
    seen, lost = set(), []
    try:
        with tempfile.TemporaryDirectory(prefix="pc-sync-selftest-") as work:
            repo = Repo(os.path.join(work, "github.git"))
            pc.REPO_URL = repo.path
            want = build_world(repo, host)

            empty = os.path.join(work, "home-0")
            os.makedirs(empty)
            code, said = run("sync", empty)
            check("sync before the first copy stops and says so", code == 1 and "run first-copy" in said, said)
            code, said = run("first-copy", empty)
            check("first copy without the backup stops and says so",
                  code == 1 and "the backup clone is missing" in said, said)

            home = new_home(work, "home", repo)
            steps = (lambda: first_copy_and_sync(home, repo, host, want),
                     lambda: a_new_day(home, repo, host, want, seen),
                     lambda: many_dead_links(home, repo, host, want),
                     lambda: one_run_at_a_time(home, want),
                     lambda: releases(home, host, want))
            for step in steps:
                step()
                now = set(library(home).values())
                lost += [hashlib.sha256(x).hexdigest()[:12] for x in seen - now]
                seen |= now
            check("across all runs nothing that was once saved has gone (older versions and taken places included)",
                  not lost and len(seen) > 60, f"{len(lost)} lost of {len(seen)}")
            no_host_folder(work, host)
            two_under_one_name(work)
            the_real_download(work, real_download)
    finally:
        pc.download, pc.api_pages, pc.REPO_URL = real_download, real_lists, real_repo
    bad = [name for name, ok in checks if not ok]
    print(f"\n{len(checks) - len(bad)} of {len(checks)} checks passed")
    return 1 if bad or not checks else 0


if __name__ == "__main__":
    sys.exit(main())
