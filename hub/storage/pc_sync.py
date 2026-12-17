#!/usr/bin/env python3
"""Keep this computer the home copy of every video, voice and picture of the Video Hub.

GitHub (Falak-Labs/test) is where the work runs. This computer is where everything is kept.

    python3 pc_sync.py first-copy --home FOLDER   the first full copy, every file checked byte for byte
    python3 pc_sync.py sync       --home FOLDER   the hourly job: pull the code, save what is new, log it
    python3 pc_sync.py verify     --home FOLDER   read every saved file again and compare it with its record
    python3 pc_sync.py status     --home FOLDER   what is here, in a few lines

Rules this tool keeps:
  * It never deletes or overwrites a file. When a file changes on GitHub, the older copy moves to _versions/.
    A file it did not put there itself is left alone and the new one goes to _conflicts/.
  * It needs no password, token or key (the repo, its releases and the video links are public) and it stores none.
  * It writes only inside FOLDER and never writes to GitHub.

What it saves: every video, voice and picture of every branch (from git), the finished videos that are not in git
and live on the Higgsfield CDN (small JSON files on main name them, see CDN_SOURCES), and the files of GitHub
releases.

Needs: Python 3.8 or newer and git. Nothing else.
"""
import argparse
import datetime as dt
import fnmatch
import hashlib
import http.client
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

REPO_URL = os.environ.get("VIDEOS_HUB_REPO") or "https://github.com/Falak-Labs/test.git"   # public: no sign-in
VERSION = 4                    # goes up when what the tool does changes; every run names it in the log
AGENT = f"videos-hub-sync/{VERSION}"
LINK_LIMIT = 20 << 30          # one downloaded file is never larger than this (a sign that a link is wrong)

VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi"}
AUDIO = {".wav", ".mp3", ".m4a", ".ogg", ".flac", ".aac", ".opus"}
PICTURE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff", ".psd"}
MEDIA = VIDEO | AUDIO | PICTURE

# Branches that hold only code or generated status: the code copy and the backup already have them.
SKIP_BRANCHES = ("hub-status", "fix/*", "hub/*", "claude/*", "dependabot/*")
# On these branches only videos, voices and pictures are copied out; code and text stay in the code copy.
MEDIA_ONLY_BRANCHES = ("main",)

# Where a file from GitHub lives on this computer: (branch, pattern of its path, place). First match wins.
# One folder per project, inside it one folder per channel, and _project for what both channels share.
RULES = [
    # Build-It: finished videos
    ("main", r"^media/(?P<f>ep[^/]*-en\.[^/.]+)$", "build-it/congrats-engineer-en/episodes/{f}"),
    ("main", r"^media/(?P<f>ep[^/]*-ar\.[^/.]+)$", "build-it/kef-tenbeni-ar/episodes/{f}"),
    ("main", r"^media/(?P<f>sm[^/]*-en\.[^/.]+)$", "build-it/congrats-engineer-en/show/{f}"),
    ("main", r"^media/(?P<f>sm[^/]*-ar\.[^/.]+)$", "build-it/kef-tenbeni-ar/show/{f}"),
    ("main", r"^media/(?P<p>.+)$", "build-it/_project/media/{p}"),
    ("show*", r"^(?P<f>[^/]*-en-(full|thumb)\.[^/.]+)$", "build-it/congrats-engineer-en/show/{f}"),
    ("show*", r"^(?P<f>[^/]*-ar-(full|thumb)\.[^/.]+)$", "build-it/kef-tenbeni-ar/show/{f}"),
    ("show*", r"^(?P<p>.+)$", "build-it/_project/show/{branch}/{p}"),
    # Build-It: voices, review pictures and other work files
    ("main", r"^(?P<p>(kit|review|higgsfield|posts|youtube)/.+)$", "build-it/_project/{p}"),
    # The Dark Told Me (its finished videos come from the Higgsfield CDN, see cdn_plan)
    ("main", r"^(?P<p>scary/.+)$", "dark-told-me/_project/{p}"),
    # Yallah Say
    ("yallah-media", r"^(?P<f>yallah-say-ma-[^/]+)$", "yallah-say/yallah-say-ma/videos/{f}"),
    ("yallah-media", r"^(?P<f>yallah-say-pa-[^/]+)$", "yallah-say/yallah-say-pa/videos/{f}"),
    ("yallah-media", r"^(?P<p>.+)$", "yallah-say/_project/yallah-media/{p}"),
    ("yallah-lab", r"^(?P<p>.+)$", "yallah-say/_project/yallah-lab/{p}"),
    ("main", r"^(?P<p>(yallah|darija)/.+)$", "yallah-say/_project/{p}"),
    # Islamic videos
    ("isl-*", r"^(?P<p>.+)$", "islamic/_project/{branch}/{p}"),
    ("main", r"^(?P<p>(islamic|islamic-post)/.+)$", "islamic/_project/{p}"),
    # Anything else
    ("main", r"^(?P<p>.+)$", "_shared/{p}"),
    # A branch that no rule above names is somebody's work branch: only what the branch itself changed or added is
    # copied (git_plan). Before version 4 such a branch was copied whole, 20,000 files that main already had.
    ("*", r"^(?P<p>.+)$", "_unsorted/{branch}/{p}"),
]

# Finished videos that are not in git: they live on the Higgsfield CDN, and small JSON files on main name them. Such
# a file holds one part per language, like {"slug": "...", "en": {"video": LINK, "thumb": LINK}, "ar": {...}}; LINK is
# a full https link, or a bare file name that is looked up under the CDN folder named in CDN_CONFIG (raw_base).
# (folder of JSON files on main, project folder, channel folder per language, folder inside the channel, keys that
# name a file). A language without a channel goes to <project>/_project/lang-<language>/.
#   The Dark Told Me: the short videos come from the posting queue, the long videos and their thumbnails from one
#                     file per long video.
#   Build-It: one file per long video (its daily long videos, made since Dec 17 2026, are not in git).
#   Yallah Say: the same, for the day its long videos leave git (today they are on branch yallah-media).
CDN_CONFIG = "scary/config.json"
DARK_CHANNELS = {"en": "the-dark-told-me-en", "ar": "the-dark-told-me-ar"}
CDN_SOURCES = [
    ("scary/queue/", "dark-told-me", DARK_CHANNELS, "videos", ("video",)),
    ("scary/long/", "dark-told-me", DARK_CHANNELS, "long", ("video", "thumb")),
    ("youtube/long/", "build-it", {"en": "congrats-engineer-en", "ar": "kef-tenbeni-ar"}, "long", ("video", "thumb")),
    ("yallah/long/", "yallah-say", {"ma": "yallah-say-ma", "pa": "yallah-say-pa"}, "long", ("video", "thumb")),
]

# GitHub releases hold files that are not in git: AI footage today, finished videos once the builds stop committing
# them. (pattern of the release tag, pattern of the file name, place). First match wins.
RELEASE_RULES = [
    ("ai-media", r"^(?P<f>.+)$", "build-it/_project/ai-media/{f}"),
    ("*", r"^(?P<f>.+)$", "_releases/{tag}/{f}"),
]
# The hub's media store (hub/storage/media_store.py): releases named hub-media-<project>-<year>-<month>. A file there
# is named after the branch and path it had in git, joined with two underscores, so it goes to the very place the
# same file would have gone from git: "main__media__ep131-velcro-en.mp4" is media/ep131-velcro-en.mp4 of main.
STORE_TAG = re.compile(r"^hub-media-[a-z0-9][a-z0-9-]*-\d{4}-\d{2}$")
STORE_PART = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
TEST_TAG = re.compile(r"^hub-media-selftest-")   # the store's own self-test: made-up files, removed within minutes
STORE_WAITING = ".hub-part"                      # a new version that waits to take the old one's place (media_store.py)

README = """Videos Hub: the home copy of everything

GitHub (Falak-Labs/test) is only where the work runs. This folder keeps everything.

build-it/        congrats-engineer-en, kef-tenbeni-ar: finished videos, long/ (long videos). _project: voices, review
                 pictures, AI footage.
dark-told-me/    the-dark-told-me-en, the-dark-told-me-ar: videos/ (short), long/ (long videos). _project: work files.
yallah-say/      yallah-say-ma, yallah-say-pa: finished videos, long/ (long videos). _project: voices, art, tests.
_unsorted/       what a work branch changed or added (main's own files are not copied twice).
islamic/         _project: takes, music, finished tests.
_releases/       files from GitHub releases that have no project folder yet.
_code/test/      the code, settings and state files, exactly as on GitHub (updated every hour).
_backup/         a full copy of the GitHub repo with every branch and all history, as it was on the first copy.
_versions/       older versions of files that changed later. Nothing is ever deleted.
_conflicts/      new files whose place was already taken by a file this tool did not put there.
_manifest/       the record of every saved file: where it came from, its size and its fingerprint.
_logs/           what every run saved.

Made and kept up to date by _code/pc_sync.py (python3 _code/pc_sync.py status).
"""


class Fail(Exception):
    pass


def local_now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def human(n):
    n = float(n)
    for unit in ("bytes", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{int(n)} {unit}" if unit == "bytes" else f"{n:.1f} {unit}"
        n /= 1024


class Log:
    def __init__(self, home, quiet=False):
        self.dir = os.path.join(home, "_logs")
        os.makedirs(self.dir, exist_ok=True)
        self.path = os.path.join(self.dir, "pc-sync-" + dt.datetime.now().strftime("%Y-%m") + ".log")
        self.quiet = quiet

    def __call__(self, msg, show=True):
        line = f"{local_now()} {msg}"
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
        if show and not self.quiet:
            print(msg, flush=True)


# ---------------------------------------------------------------- git

def git(repo, *args, check=True, binary=False):
    try:
        r = subprocess.run(["git", "-C", repo, *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except FileNotFoundError:
        raise Fail("git is not installed on this computer")
    if check and r.returncode != 0:
        raise Fail(f"git {' '.join(args[:3])} failed: {r.stderr.decode('utf-8', 'replace').strip()[-400:]}")
    if binary:
        return r.stdout
    out = r.stdout.decode("utf-8", "replace")
    return out if check else (r.returncode, out, r.stderr.decode("utf-8", "replace"))


def branches(repo):
    """{branch: commit} for every branch GitHub has (as this clone last saw it)."""
    out = git(repo, "for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/origin")
    found = {}
    for line in out.splitlines():
        ref, sha = line.split()
        name = ref[len("refs/remotes/origin/"):]
        if name != "HEAD":
            found[name] = sha
    return found


def ls_tree(repo, commit):
    """Every file of a commit: (path, blob id, size, mode)."""
    raw = git(repo, "ls-tree", "-r", "-l", "-z", commit, binary=True)
    files = []
    for rec in raw.split(b"\0"):
        if not rec:
            continue
        meta, path = rec.split(b"\t", 1)
        mode, kind, sha, size = meta.decode().split()
        if kind != "blob":
            continue                                  # a submodule: nothing to copy
        files.append((path.decode("utf-8", "surrogateescape"), sha, int(size), mode))
    return files


class Cat:
    """One long-running `git cat-file --batch`: hands out file contents by blob id."""

    def __init__(self, repo):
        self.p = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def _head(self, sha):
        self.p.stdin.write(sha.encode() + b"\n")
        self.p.stdin.flush()
        head = self.p.stdout.readline().split()
        if len(head) != 3 or head[1] != b"blob":
            raise Fail(f"git does not have file {sha} ({b' '.join(head).decode('utf-8', 'replace')})")
        return int(head[2])

    def read(self, sha):
        size = self._head(sha)
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)
        if len(data) != size:
            raise Fail(f"git stopped early on {sha}")
        return data

    def copy(self, sha, tmp):
        """Write blob `sha` to file `tmp`; return (bytes written, git id of what was written)."""
        size = self._head(sha)
        h = hashlib.sha1(b"blob %d\0" % size)
        left = size
        with open(tmp, "wb") as f:
            while left:
                chunk = self.p.stdout.read(min(left, 1 << 20))
                if not chunk:
                    raise Fail(f"git stopped early on {sha}")
                f.write(chunk)
                h.update(chunk)
                left -= len(chunk)
            f.flush()
            os.fsync(f.fileno())
        self.p.stdout.read(1)
        return size, h.hexdigest()

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=10)
        except Exception:
            self.p.kill()


def git_id_of_file(path):
    """The id git gives this file's bytes (sha1 of 'blob <size>\\0' + content)."""
    h = hashlib.sha1(b"blob %d\0" % os.path.getsize(path))
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_of_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- where things go

BAD_ON_WINDOWS = re.compile(r'[<>:"|?*\x00-\x1f]')


def safe_place(to):
    """A place inside the home folder, or None when the name could step outside it."""
    parts = to.replace("\\", "/").split("/")
    if any(p in ("", ".", "..") for p in parts):
        return None
    if os.name == "nt":
        parts = [BAD_ON_WINDOWS.sub("_", p).rstrip(". ") or "_" for p in parts]
    return "/".join(parts)


def route(branch, path):
    """Where a file of a branch lives in the home folder; None when it is not copied out."""
    if any(fnmatch.fnmatch(branch, pat) for pat in SKIP_BRANCHES):
        return None
    if any(fnmatch.fnmatch(branch, pat) for pat in MEDIA_ONLY_BRANCHES):
        if os.path.splitext(path)[1].lower() not in MEDIA:
            return None
    for pat, rx, place in RULES:
        if not fnmatch.fnmatch(branch, pat):
            continue
        m = re.match(rx, path)
        if m:
            to = safe_place(place.format(branch=branch.replace("/", "_"), **m.groupdict()))
            return to or f"_unsorted/_odd-names/{hashlib.sha1(path.encode('utf-8', 'replace')).hexdigest()[:12]}"
    return None


def has_own_place(branch):
    """True when a rule names this branch or its family, and not only the catch-all rule at the end."""
    return any(pat != "*" and fnmatch.fnmatch(branch, pat) for pat, _rx, _place in RULES)


def git_plan(repo):
    """What GitHub's branches hold and where each file goes: (wanted, per-branch numbers)."""
    wanted, numbers = {}, {}
    heads = branches(repo)
    main, trees = heads.get("main"), {}

    def tree_of(commit):
        if commit not in trees:
            trees[commit] = {path: sha for path, sha, _size, _mode in ls_tree(repo, commit)}
        return trees[commit]

    for branch, commit in sorted(heads.items()):
        if any(fnmatch.fnmatch(branch, pat) for pat in SKIP_BRANCHES):
            numbers[branch] = {"commit": commit, "skipped": True}
            continue
        n = {"commit": commit, "files": 0, "bytes": 0, "copy_files": 0, "copy_bytes": 0, "links": 0, "as_on_main": 0}
        # A work branch (no rule names it) is mostly a copy of main. What main holds now, and what main held when the
        # branch left it, is main's own and is not copied a second time. What the branch changed or added is copied.
        mains = []
        if main and not has_own_place(branch):
            mains.append(tree_of(main))
            rc, left_at, _err = git(repo, "merge-base", main, commit, check=False)
            if rc == 0 and left_at.strip() not in ("", main):
                mains.append(tree_of(left_at.strip()))
        for path, sha, size, mode in ls_tree(repo, commit):
            n["files"] += 1
            n["bytes"] += size
            if mode == "120000":
                n["links"] += 1
                continue
            if any(tree.get(path) == sha for tree in mains):
                n["as_on_main"] += 1
                continue
            to = route(branch, path)
            if not to:
                continue
            if to in wanted and wanted[to]["id"] != sha:   # two different files want one place: keep both
                stem, ext = os.path.splitext(to)
                to = f"{stem}.{branch.replace('/', '_')}-{sha[:8]}{ext}"
            wanted[to] = {"to": to, "id": sha, "bytes": size, "from": f"git:{branch}:{path}", "branch": branch}
            n["copy_files"] += 1
            n["copy_bytes"] += size
        numbers[branch] = n
    return wanted, numbers


def cdn_plan(repo, cat, log):
    """The finished videos on the Higgsfield CDN, named by JSON files on main (CDN_SOURCES)."""
    heads = branches(repo)
    if "main" not in heads:
        return {}
    tree = {path: sha for path, sha, _size, _mode in ls_tree(repo, heads["main"])}
    listed = [(path, sha, source) for path, sha in sorted(tree.items())
              for source in [next((x for x in CDN_SOURCES if path.startswith(x[0]) and path.endswith(".json")), None)]
              if source]
    if not listed:
        return {}
    base = None                               # the CDN folder that a bare file name is looked up in
    if CDN_CONFIG in tree:
        try:
            base = json.loads(cat.read(tree[CDN_CONFIG]))["raw_base"].rstrip("/")
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            log(f"WARNING: {CDN_CONFIG} could not be read ({e!r}); only files named by a full link are planned")
    names, bare = {}, 0                       # (channel folder, folder inside it, key, link) -> every name that uses it
    for path, sha, (_from, project, channels, sub, keys) in listed:
        try:
            item = json.loads(cat.read(sha))
        except ValueError:
            log(f"WARNING: {path} is not valid JSON, skipped")
            continue
        if not isinstance(item, dict):
            continue
        slug = str(item.get("slug") or os.path.basename(path)[:-5])
        for lang, part in item.items():
            if not isinstance(part, dict):
                continue
            for key in keys:
                if not (part.get(key) and isinstance(part[key], str)):
                    continue
                link = part[key]
                if not link.startswith("http") and not base:
                    bare += 1
                    continue
                url = link if link.startswith("http") else base + "/" + link.lstrip("/")
                if not url.startswith("https://"):
                    log(f"WARNING: {path} names a link that is not https, skipped")
                    continue
                folder = f"{project}/{channels[lang]}" if lang in channels else f"{project}/_project/lang-{lang}"
                names.setdefault((folder, sub, key, url), []).append(slug)
    if bare:
        log(f"WARNING: {bare} files are named without a full link and {CDN_CONFIG} gives no CDN folder; not planned")
    wanted = {}
    for (folder, sub, key, url), slugs in sorted(names.items()):
        # one video is often queued several times (ep01-ar, ep01-ar-yt, ep01-ar-tt): save it once, shortest name
        slugs = sorted(set(slugs), key=lambda x: (len(x), x))
        ext = os.path.splitext(url.split("?")[0])[1].lower() or ".mp4"
        stem = slugs[0] if key == "video" else f"{slugs[0]}-{key}"
        to = safe_place(f"{folder}/{sub}/{stem}{ext}")
        if not to:
            continue
        if to in wanted:                                  # two different files under one name: keep both
            to = safe_place(f"{folder}/{sub}/{stem}-{hashlib.sha1(url.encode()).hexdigest()[:8]}{ext}")
        wanted[to] = {"to": to, "id": url, "from": url, "branch": "cdn", "also": slugs[1:]}
    return wanted


def api_pages(url):
    """Every entry of a GitHub list, read page by page without sign-in."""
    out = []
    for page in range(1, 11):
        req = urllib.request.Request(f"{url}?per_page=100&page={page}",
                                     headers={"User-Agent": AGENT, "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            batch = json.loads(r.read().decode("utf-8"))
        if not isinstance(batch, list):
            raise ValueError("unexpected answer")
        out += batch
        if len(batch) < 100:
            break
    return out


def release_plan(log):
    """Every file attached to a GitHub release of the repo (public, read without sign-in)."""
    m = re.search(r"github\.com[/:]([^/]+)/([^/]+?)(?:\.git)?/?$", REPO_URL)
    if not m:
        return {}
    api = os.environ.get("VIDEOS_HUB_API") or f"https://api.github.com/repos/{m.group(1)}/{m.group(2)}"
    try:
        releases = api_pages(f"{api}/releases")
        for rel in releases:
            tag = str(rel.get("tag_name") or "")
            if not tag or rel.get("draft") or TEST_TAG.match(tag):
                continue
            # the list of files inside a release's own record may be cut short when it is long: read it in full
            if len(rel.get("assets") or []) >= 30 and rel.get("id"):
                rel["assets"] = api_pages(f"{api}/releases/{rel['id']}/assets")
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as e:
        log(f"WARNING: the list of GitHub releases could not be read ({str(e)[:120]}); no release files planned this run")
        return None
    wanted = {}
    for rel in releases:
        tag = str(rel.get("tag_name") or "")
        if not tag or rel.get("draft") or TEST_TAG.match(tag):
            continue
        for a in rel.get("assets") or []:
            name, url = str(a.get("name") or ""), str(a.get("browser_download_url") or "")
            if not name or not url.startswith("https://") or a.get("state") not in (None, "uploaded"):
                continue
            if name.endswith(STORE_WAITING):
                continue
            to, store = None, False
            parts = name.split("__")
            if STORE_TAG.match(tag) and len(parts) >= 2 and all(STORE_PART.match(x) for x in parts):
                to = route(parts[0], "/".join(parts[1:]))     # the place the same file had when it came from git
                store = bool(to)
            for tag_pat, pattern, place in RELEASE_RULES if not to else []:
                hit = fnmatch.fnmatch(tag, tag_pat) and re.match(pattern, name)
                if hit:
                    to = safe_place(place.format(tag=tag.replace("/", "_"), **hit.groupdict()))
                    break
            if not to:
                continue
            if to in wanted:                              # two releases with the same file name in one place
                stem, ext = os.path.splitext(to)
                to = f"{stem}.asset-{a.get('id')}{ext}"
            digest = str(a.get("digest") or "")
            # the link names this version of the file: right after a file is replaced, GitHub can still serve the
            # old bytes for the bare link
            wanted[to] = {"to": to, "id": f"release:{tag}:{a.get('id')}", "url": f"{url}?v={a.get('id')}",
                          "bytes": a.get("size"), "sha256": digest[7:] if digest.startswith("sha256:") else None,
                          "branch": "release", "release": tag, "name": name, "store": store}
    return wanted


# ---------------------------------------------------------------- the record

class Manifest:
    def __init__(self, home):
        self.path = os.path.join(home, "_manifest", "library.json")
        self.files = {}
        self.dirty = 0
        self.saved_at = time.time()
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8") as f:
                self.files = json.load(f).get("files", {})

    def put(self, to, rec):
        self.files[to] = rec
        self.dirty += 1
        if self.dirty >= 500 or time.time() - self.saved_at > 120:
            self.save()

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        tmp = self.path + ".part"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"written": local_now(), "repo": REPO_URL, "files": self.files}, f,
                      ensure_ascii=False, indent=0, sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, self.path)
        self.dirty = 0
        self.saved_at = time.time()


def matches_record(dest, rec):
    """True when the file on disk is exactly the one the record describes."""
    if not rec or not os.path.isfile(dest) or os.path.getsize(dest) != rec.get("bytes"):
        return False
    if rec.get("git"):
        return git_id_of_file(dest) == rec["git"]
    return sha256_of_file(dest) == rec.get("sha256")


def free_name(path):
    """`path`, or `path` with a number before its ending when something is already there."""
    if not os.path.lexists(path):
        return path
    stem, ext = os.path.splitext(path)
    for i in range(2, 10000):
        cand = f"{stem}.{i}{ext}"
        if not os.path.lexists(cand):
            return cand
    raise Fail(f"no free name next to {path}")


def make_room(home, to, man, log, counts, same=None):
    """Before a new version is written at `to`: returns the place to write to, or None when nothing is to be written.

    Our own older version moves to _versions/. A file this tool did not put there stays untouched,
    and the new file goes to _conflicts/ instead (once: `same(path)` tells whether a copy there is already it)."""
    dest = os.path.join(home, *to.split("/"))
    if not os.path.lexists(dest):
        return dest
    rec = man.files.get(to)
    if rec and matches_record(dest, rec):
        stem, ext = os.path.splitext(to)
        mark = (rec.get("git") or rec.get("sha256") or "old")[:8]
        old = free_name(os.path.join(home, "_versions", *f"{stem}.{mark}{ext}".split("/")))
        os.makedirs(os.path.dirname(old), exist_ok=True)
        os.replace(dest, old)
        counts["versions"] += 1
        log(f"older version kept: {os.path.relpath(old, home)}", show=False)
        return dest
    counts["conflicts"].append(to)
    base = os.path.join(home, "_conflicts", *to.split("/"))
    stem, ext = os.path.splitext(base)
    for cand in [base] + [f"{stem}.{i}{ext}" for i in range(2, 100)]:
        if not os.path.lexists(cand):
            break
        if same and os.path.isfile(cand) and same(cand):
            log(f"CONFLICT: {to} still holds a file this tool did not put there; the new file is already in "
                f"{os.path.relpath(cand, home)}")
            return None
    other = free_name(base)
    log(f"CONFLICT: {to} already holds a file this tool did not put there; it stays untouched and the new file "
        f"goes to {os.path.relpath(other, home)}")
    return other


# ---------------------------------------------------------------- copying

def save_from_git(home, cat, e, man, log, counts, deep):
    to, dest = e["to"], os.path.join(home, *e["to"].split("/"))
    rec = man.files.get(to)
    if os.path.isfile(dest) and os.path.getsize(dest) == e["bytes"]:
        if rec and rec.get("git") == e["id"] and not deep:
            counts["kept"] += 1
            return
        if git_id_of_file(dest) == e["id"]:               # already here and identical: note it down
            if not rec or rec.get("git") != e["id"]:
                man.put(to, {"bytes": e["bytes"], "git": e["id"], "from": e["from"], "saved": local_now()})
            counts["kept"] += 1
            return
    target = make_room(home, to, man, log, counts,
                       same=lambda p: os.path.getsize(p) == e["bytes"] and git_id_of_file(p) == e["id"])
    if target is None:
        return
    os.makedirs(os.path.dirname(target), exist_ok=True)
    tmp = target + ".part"
    size, sha = cat.copy(e["id"], tmp)
    if size != e["bytes"] or sha != e["id"] or os.path.getsize(tmp) != size:
        os.remove(tmp)                                    # our own unfinished temp file, never a saved one
        raise Fail(f"{to}: the copy does not match GitHub's file ({size} bytes, id {sha})")
    os.replace(tmp, target)
    if target == dest:
        man.put(to, {"bytes": size, "git": sha, "from": e["from"], "saved": local_now()})
    counts["saved"] += 1
    counts["saved_bytes"] += size
    log(f"saved {to} ({human(size)}) from {e['from']}", show=False)


def download(url, tmp, tries=4):
    """Fetch url into tmp; return (bytes, sha256, headers). Raises Fail when it cannot be fetched whole."""
    last = ""
    for attempt in range(tries):
        if attempt:
            time.sleep(5 * attempt)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(req, timeout=120) as r:
                want = r.headers.get("Content-Length")
                kind = (r.headers.get("Content-Type") or "").lower()
                if kind.startswith("text/") or "html" in kind or "xml" in kind:
                    raise Fail(f"the link answers with a page ({kind}), not a file")
                if want is not None and int(want) > LINK_LIMIT:
                    raise Fail(f"the file is {human(int(want))}, over the {human(LINK_LIMIT)} limit for one download")
                h, n = hashlib.sha256(), 0
                with open(tmp, "wb") as f:
                    for chunk in iter(lambda: r.read(1 << 20), b""):
                        f.write(chunk)
                        h.update(chunk)
                        n += len(chunk)
                        if n > LINK_LIMIT:
                            raise Fail(f"more than {human(LINK_LIMIT)} arrived for one file; stopped")
                        if n % (256 << 20) == 0 and shutil.disk_usage(os.path.dirname(tmp)).free < (2 << 30):
                            raise Fail("less than 2 GB free on the disk; stopped")
                    f.flush()
                    os.fsync(f.fileno())
                if want is not None and int(want) != n:
                    raise OSError(f"cut off after {n} of {want} bytes")
                if n == 0:
                    raise OSError("empty file")
                return n, h.hexdigest(), {"etag": r.headers.get("ETag"), "modified": r.headers.get("Last-Modified"),
                                          "type": kind}
        except Fail:
            if os.path.exists(tmp):
                os.remove(tmp)                             # our own unfinished temp file
            raise
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code in (401, 403, 404, 410):
                break                                      # asking again will not help
        except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as e:
            last = str(e)[:200] or type(e).__name__     # also a download that breaks off in the middle
    if os.path.exists(tmp):
        os.remove(tmp)                                     # our own unfinished temp file
    raise Fail(last or "could not be fetched")


def save_from_link(home, e, man, log, counts, deep, tries=4):
    to, dest = e["to"], os.path.join(home, *e["to"].split("/"))
    link = e.get("url") or e["id"]                         # where to fetch it; "id" says which version it is
    rec = man.files.get(to)
    if rec and rec.get("from") == e["id"] and os.path.isfile(dest) and os.path.getsize(dest) == rec.get("bytes"):
        if not deep or sha256_of_file(dest) == rec.get("sha256"):
            counts["kept"] += 1
            return
    if e.get("sha256") and e.get("bytes") and os.path.isfile(dest) and os.path.getsize(dest) == e["bytes"] \
            and sha256_of_file(dest) == e["sha256"]:
        # the same bytes are here already (saved earlier from git, or by an older run): note where GitHub keeps
        # them now, download nothing
        new = {"bytes": e["bytes"], "sha256": e["sha256"], "from": e["id"], "saved": (rec or {}).get("saved") or local_now(),
               "link": link, "release": e.get("release"), "name": e.get("name"), "listed_sha256": True, "adopted": local_now()}
        if rec and rec.get("git"):
            new["git"] = rec["git"]
        man.put(to, new)
        counts["kept"] += 1
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    try:
        size, sha, head = download(link, tmp, tries=tries)
        if e.get("bytes") is not None and size != e["bytes"]:
            os.remove(tmp)
            raise Fail(f"{size} bytes arrived, GitHub lists {e['bytes']}")
        if e.get("sha256") and sha != e["sha256"]:
            os.remove(tmp)
            raise Fail("the fingerprint differs from the one GitHub lists")
    except Fail as err:
        counts["failed"].append(f"{to}: {err} ({link})")
        log(f"FAILED {to}: {err} ({link})")
        return
    if os.path.isfile(dest) and os.path.getsize(dest) == size and sha256_of_file(dest) == sha:
        os.remove(tmp)                                    # the same bytes are already here; drop our temp copy
        target = dest
    else:
        target = make_room(home, to, man, log, counts,
                           same=lambda p: os.path.getsize(p) == size and sha256_of_file(p) == sha)
        if target is None:
            os.remove(tmp)                                # the same bytes are already in _conflicts/
            return
        os.makedirs(os.path.dirname(target), exist_ok=True)
        os.replace(tmp, target)
        counts["saved"] += 1
        counts["saved_bytes"] += size
        log(f"saved {to} ({human(size)}) from {link}", show=False)
    if target == dest:
        rec = {"bytes": size, "sha256": sha, "from": e["id"], "saved": local_now(),
               **{k: v for k, v in head.items() if v}}
        if e.get("also"):
            rec["also_queued_as"] = e["also"]
        if e.get("release"):
            rec.update({"link": link, "release": e["release"], "name": e["name"],
                        "listed_sha256": bool(e.get("sha256"))})
        man.put(to, rec)


def copy_everything(home, repo, log, deep=False, only=None):
    """Bring the home folder up to date with GitHub's branches and the CDN. Returns the numbers."""
    man = Manifest(home)
    counts = {"saved": 0, "saved_bytes": 0, "kept": 0, "versions": 0, "conflicts": [], "failed": []}
    cat = Cat(repo)
    try:
        wanted, numbers = git_plan(repo)
        cdn = cdn_plan(repo, cat, log)
        rel = release_plan(log)
        counts["releases_read"] = rel is not None
        rel = rel or {}
        for to in [t for t in rel if t in wanted or t in cdn]:       # never two sources for one place
            if rel[to].get("store") and to not in cdn:
                del wanted[to]                            # the media store is the newer home of a file than git
                counts["store_over_git"] = counts.get("store_over_git", 0) + 1
                continue
            log(f"WARNING: release file {rel[to]['name']} would land on {to}, which is taken; skipped")
            del rel[to]
        # A place the media store filled stays as the store delivered it: git may still hold an older version of
        # that file (builds stopped committing videos), and it must not come back once the store copy is removed.
        for to in [t for t, e in wanted.items() if t not in rel]:
            rec = man.files.get(to) or {}
            dest = os.path.join(home, *to.split("/"))
            if STORE_TAG.match(str(rec.get("release") or "")) and rec.get("git") != wanted[to]["id"] \
                    and os.path.isfile(dest) and os.path.getsize(dest) == rec.get("bytes"):
                del wanted[to]
                counts["store_kept"] = counts.get("store_kept", 0) + 1
        if counts.get("store_kept"):
            log(f"{counts['store_kept']} files stay as the media store delivered them (git holds other bytes for them)",
                show=False)
        if only:
            wanted = {k: v for k, v in wanted.items() if k.startswith(only)}
            cdn = {k: v for k, v in cdn.items() if k.startswith(only)}
            rel = {k: v for k, v in rel.items() if k.startswith(only)}
        links = {**cdn, **rel}
        need = sum(e["bytes"] or 0 for to, e in list(wanted.items()) + list(rel.items())
                   if not os.path.isfile(os.path.join(home, *to.split("/"))))
        free = shutil.disk_usage(home).free
        if need + (2 << 30) > free:
            raise Fail(f"not enough free space: {human(need)} to copy, {human(free)} free")
        log(f"plan: {len(wanted)} files from GitHub ({human(sum(e['bytes'] for e in wanted.values()))}), "
            f"{len(cdn)} files from the Higgsfield CDN, {len(rel)} files from GitHub releases; "
            f"{human(need)} still to copy (CDN sizes are not known ahead)")
        done, last = 0, time.time()
        for to in sorted(wanted):
            try:
                save_from_git(home, cat, wanted[to], man, log, counts, deep)
            except Fail as err:
                counts["failed"].append(str(err))
                log(f"FAILED {err}")
                cat.close()
                cat = Cat(repo)                           # the stream may be out of step after a failure
            done += 1
            if time.time() - last > 30:
                last = time.time()
                log(f"  {done} of {len(wanted)} GitHub files done, {human(counts['saved_bytes'])} written")
        counts["not_tried"] = []
        for what, group in (("CDN", cdn), ("release", rel)):
            streak = 0                                    # failed downloads in a row, counted per source
            for i, to in enumerate(sorted(group), 1):
                before = len(counts["failed"])
                save_from_link(home, group[to], man, log, counts, deep, tries=1 if streak else 4)
                streak = streak + 1 if len(counts["failed"]) > before else 0
                if streak >= 5:
                    left = len(group) - i
                    counts["failed"].append(f"stopped after 5 failed downloads in a row: {left} more {what} files "
                                            "were not tried and stay on the list for the next run")
                    log(f"STOPPED the {what} downloads after 5 failures in a row; {left} files not tried")
                    counts["not_tried"] += sorted(group)[i:]
                    break
                if time.time() - last > 30:
                    last = time.time()
                    log(f"  {i} of {len(group)} {what} files done")
    finally:
        cat.close()
        man.save()
    # every planned file must now be on record with the id GitHub has
    missing = [to for to, e in wanted.items() if man.files.get(to, {}).get("git") != e["id"]
               and to not in counts["conflicts"]]
    missing += [to for to, e in links.items() if man.files.get(to, {}).get("from") != e["id"]
                and to not in counts["conflicts"] and to not in counts.get("not_tried", ())
                and not any(f.startswith(to + ":") for f in counts["failed"])]
    counts["missing"] = missing
    counts["planned_git"] = len(wanted)
    counts["planned_cdn"] = len(cdn)
    counts["planned_release"] = len(rel)
    # what this computer holds of each release, for the job that later removes the temporary copies on GitHub
    held = [{"release": r["release"], "name": r["name"], "id": r["from"], "bytes": r["bytes"], "sha256": r["sha256"],
             "saved": r["saved"], "place": to} for to, r in sorted(man.files.items()) if r.get("release")]
    with open(os.path.join(home, "_manifest", "saved-from-releases.json"), "w", encoding="utf-8") as f:
        json.dump({"written": local_now(), "files": held}, f, ensure_ascii=False, indent=0)
    counts["branches"] = numbers
    with open(os.path.join(home, "_manifest", "branches.json"), "w", encoding="utf-8") as f:
        json.dump({"written": local_now(), "branches": numbers}, f, indent=1, sort_keys=True)
    return counts, man


# ---------------------------------------------------------------- the code copy

def code_dir(home):
    return os.path.join(home, "_code", "test")


def setup_code_copy(home, log):
    """The working copy of the repo. Made from the local backup, so nothing is downloaded twice."""
    code = code_dir(home)
    if os.path.isdir(os.path.join(code, ".git")):
        return code
    backup = os.path.join(home, "_backup", "test-full.git")
    if not os.path.isdir(backup):
        raise Fail(f"the backup clone is missing: first run\n  git clone --mirror {REPO_URL} {backup}")
    if os.path.lexists(code):
        raise Fail(f"{code} exists but is not a git copy; it is left untouched")
    log("making the code copy from the backup (no second download)")
    os.makedirs(os.path.dirname(code), exist_ok=True)
    git(home, "clone", "--quiet", "--branch", "main", backup, code)
    git(code, "remote", "set-url", "origin", REPO_URL)
    return code


def update_code_copy(code, log):
    """Fetch what is new on GitHub and fast-forward the code. Never resets, never prunes, never pushes."""
    rc, _out, err = git(code, "fetch", "--quiet", "--no-tags", "origin", check=False)
    if rc != 0:
        log(f"WARNING: could not reach GitHub, working with what is already here ({err.strip()[-160:]})")
        return False
    rc, head, _ = git(code, "symbolic-ref", "--short", "-q", "HEAD", check=False)
    if rc != 0 or head.strip() != "main":
        log("WARNING: the code copy is not on main; its files were not updated")
        return True
    if git(code, "status", "--porcelain", "--untracked-files=no").strip():
        log("WARNING: files in the code copy were edited here; the code was not updated (nothing is overwritten)")
        return True
    before = git(code, "rev-parse", "--short", "HEAD").strip()
    rc, _out, err = git(code, "merge", "--quiet", "--ff-only", "origin/main", check=False)
    after = git(code, "rev-parse", "--short", "HEAD").strip()
    if rc != 0:
        log(f"WARNING: the code copy could not follow GitHub's main ({err.strip()[-160:]})")
    elif before != after:
        log(f"code updated: {before} to {after}")
    return True


# ---------------------------------------------------------------- checks and reports

def verify_all(home, log, only=None):
    """Read every recorded file again from disk and compare size and fingerprint. Returns the problems."""
    man = Manifest(home)
    problems, n, size, last = [], 0, 0, time.time()
    for to in sorted(man.files):
        if only and not to.startswith(only):
            continue
        rec, dest = man.files[to], os.path.join(home, *to.split("/"))
        if not os.path.isfile(dest):
            problems.append(f"{to}: missing")
        elif os.path.getsize(dest) != rec.get("bytes"):
            problems.append(f"{to}: {os.path.getsize(dest)} bytes on disk, {rec.get('bytes')} on record")
        elif not matches_record(dest, rec):
            problems.append(f"{to}: content differs from its record")
        n += 1
        size += rec.get("bytes") or 0
        if time.time() - last > 30:
            last = time.time()
            log(f"  checked {n} of {len(man.files)} files")
    return n, size, problems


def folder_totals(man, depth=2):
    totals = {}
    for to, rec in man.files.items():
        key = "/".join(to.split("/")[:depth]) if to.count("/") >= depth else to.rsplit("/", 1)[0]
        t = totals.setdefault(key, [0, 0])
        t[0] += 1
        t[1] += rec.get("bytes") or 0
    return totals


def report(home, counts, man, log, checked=None):
    lines = []
    total_files, total_bytes = len(man.files), sum(r.get("bytes") or 0 for r in man.files.values())
    lines.append(f"Home folder: {home}")
    lines.append(f"Saved here: {total_files} files, {human(total_bytes)} (this run: {counts['saved']} new, "
                 f"{human(counts['saved_bytes'])}; {counts['kept']} already here)")
    for key, (n, size) in sorted(folder_totals(man).items()):
        lines.append(f"  {key:44} {n:6} files {human(size):>10}")
    lines.append("From GitHub's branches:")
    for branch, n in sorted(counts["branches"].items()):
        if n.get("skipped"):
            lines.append(f"  {branch:18} code or status only; it is in the backup and the code copy")
            continue
        rest = n["files"] - n["copy_files"]
        same = n.get("as_on_main", 0)
        lines.append(f"  {branch:18} {n['files']:6} files {human(n['bytes']):>10}: {n['copy_files']} copied out "
                     f"({human(n['copy_bytes'])})"
                     + (f", {same} are main's own files and are not copied twice" if same else "")
                     + (f", {rest - same} code and text files stay in the code copy" if rest - same else ""))
    got = sum(1 for r in man.files.values() if str(r.get("from", "")).startswith("http"))
    lines.append(f"From the Higgsfield CDN: {got} files saved, {counts['planned_cdn']} named in the repo now")
    got = sum(1 for r in man.files.values() if r.get("release"))
    lines.append(f"From GitHub releases: {got} files saved, {counts.get('planned_release', 0)} listed now"
                 + ("" if counts.get("releases_read", True) else " (the list could not be read this run)"))
    if checked:
        n, size, problems = checked
        lines.append(f"Read again from disk: {n} files, {human(size)}, {len(problems)} problems")
    bad = False
    for title, items in (("Not saved", counts["failed"]), ("Missing from the record", counts["missing"]),
                         ("Place already taken (see _conflicts/)", counts["conflicts"]),
                         ("Check problems", checked[2] if checked else [])):
        if items:
            bad = True
            lines.append(f"{title}: {len(items)}")
            lines += [f"  {x}" for x in items[:40]]
            if len(items) > 40:
                lines.append(f"  and {len(items) - 40} more (see {log.path})")
    if counts["versions"]:
        lines.append(f"Older versions moved to _versions/: {counts['versions']}")
    lines.append("RESULT: " + ("PROBLEMS, see above" if bad else "everything matches"))
    for line in lines:
        log(line)
    with open(os.path.join(home, "_manifest", "last-report.txt"), "w", encoding="utf-8") as f:
        f.write(local_now() + "\n" + "\n".join(lines) + "\n")
    return not bad


class Lock:
    """One run at a time. A lock left by a run that died is taken over."""

    def __init__(self, home):
        self.path = os.path.join(home, "_logs", "pc-sync.lock")

    def __enter__(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        for _ in range(2):
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, str(os.getpid()).encode())
                os.close(fd)
                return self
            except FileExistsError:
                try:
                    pid = int(open(self.path).read().strip() or 0)
                except (OSError, ValueError):
                    pid = 0
                if pid and pid_alive(pid):
                    raise Fail(f"another run is still working (process {pid})")
                os.remove(self.path)                      # our own stale lock file
        raise Fail("could not take the lock")

    def __exit__(self, *exc):
        try:
            os.remove(self.path)
        except OSError:
            pass


def pid_alive(pid):
    if os.name == "nt":
        out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}"], stdout=subprocess.PIPE).stdout
        return str(pid).encode() in out
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


# ---------------------------------------------------------------- commands

def cmd_first_copy(home, log, args):
    for name in ("_backup", "_code", "_logs", "_manifest"):
        os.makedirs(os.path.join(home, name), exist_ok=True)
    code = setup_code_copy(home, log)
    update_code_copy(code, log)
    counts, man = copy_everything(home, code, log, deep=True, only=args.only)
    log("reading every saved file again from disk")
    checked = verify_all(home, log, only=args.only)
    readme = os.path.join(home, "README-VideosHub.txt")
    if not os.path.lexists(readme):
        with open(readme, "w", encoding="utf-8") as f:
            f.write(README)
    return report(home, counts, man, log, checked)


def cmd_sync(home, log, args):
    code = code_dir(home)
    if not os.path.isdir(os.path.join(code, ".git")):
        raise Fail("the first copy has not been made yet: run first-copy")
    update_code_copy(code, log)
    counts, man = copy_everything(home, code, log, deep=False, only=args.only)
    ok = not (counts["failed"] or counts["missing"] or counts["conflicts"])
    log(f"sync: {counts['saved']} new files ({human(counts['saved_bytes'])}), {counts['kept']} already here, "
        f"{len(counts['failed'])} failed, {len(counts['conflicts'])} conflicts"
        + ("" if ok else " - PROBLEMS, see the lines above"))
    return ok


def cmd_verify(home, log, args):
    n, size, problems = verify_all(home, log, only=args.only)
    for p in problems[:200]:
        log(f"PROBLEM {p}")
    log(f"verify: {n} files, {human(size)}, {len(problems)} problems")
    return not problems


def cmd_status(home, log, args):
    man = Manifest(home)
    print(f"Home folder: {home}")
    print(f"Tool: pc_sync version {VERSION}")
    print(f"Saved here: {len(man.files)} files, {human(sum(r.get('bytes') or 0 for r in man.files.values()))}")
    for key, (n, size) in sorted(folder_totals(man).items()):
        print(f"  {key:44} {n:6} files {human(size):>10}")
    code = code_dir(home)
    if os.path.isdir(os.path.join(code, ".git")):
        print("Code copy: " + git(code, "log", "-1", "--format=%h %cI %s").strip()[:120])
    free = shutil.disk_usage(home).free
    print(f"Free space: {human(free)}")
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["first-copy", "sync", "verify", "status"])
    ap.add_argument("--home", help="the home folder (default: the folder that holds _code/)")
    ap.add_argument("--only", help="work on places that start with this text (for tests)")
    ap.add_argument("--quiet", action="store_true", help="write to the log only")
    args = ap.parse_args()
    home = os.path.abspath(args.home or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if not os.path.isdir(home):
        print(f"{home} is not a folder", file=sys.stderr)
        return 2
    log = Log(home, quiet=args.quiet)
    run = {"first-copy": cmd_first_copy, "sync": cmd_sync, "verify": cmd_verify, "status": cmd_status}[args.command]
    try:
        if args.command == "status":
            return 0 if run(home, log, args) else 1
        with Lock(home):
            log(f"{args.command} started (pc_sync version {VERSION})", show=False)
            ok = run(home, log, args)
            return 0 if ok else 1
    except Fail as e:
        log(f"STOPPED: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
