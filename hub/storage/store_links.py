#!/usr/bin/env python3
"""Which link a poster hands over for a video: the media store's, or the one it always used.

The media store (media_store.py) keeps a temporary public copy of every new video. A poster moves to it one post
at a time, and asks here for each post:

    link = store_links.pick(root, "build-it", "media/ep131-velcro-en.mp4", "ep131-velcro", "en.tiktok", say=log)

The answer is the store's link only when all of this holds:
  1. store-links.txt (next to this file) names the post: project, posts file, target.
  2. The store holds a whole file under the path's name that has the size and the sha256 of the file in the
     checkout.
  3. That link, asked without a sign-in the way a platform asks, leads to a file of that size.
In every other case the answer is None and the poster goes on with the link it always used: no rule, a file that
is not stored or has other bytes, GitHub not answering, or any error in here. pick never raises. A post that no
rule names costs no request and no reading of the file.

The link is the plain release address with ?v=<id of this version>. The signed address that it forwards to is
never handed on: it is short-lived, and a platform reads a link again when the post is due.

    python3 hub/storage/store_links.py rules
    python3 hub/storage/store_links.py pick build-it media/ep131-velcro-en.mp4 ep131-velcro en.tiktok

Python standard library only. A token (GH_TOKEN or GITHUB_TOKEN) is used for the store's listing when there is one
and is never printed; the public link is always asked without it.
"""
import os
import re
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.append(HERE)
import media_store  # noqa: E402

RULES = ("hub", "storage", "store-links.txt")
RULE = (re.compile(r"^[a-z0-9][a-z0-9-]*$"),            # project, as in the store's release names
        re.compile(r"^(\*|[A-Za-z0-9][A-Za-z0-9._-]*)$"),     # posts file without .yml, or every one
        re.compile(r"^(\*|[a-z]{2,3}\.[a-z]+)$"))             # target like en.tiktok, or every one
AGENT = "videos-hub-store-links/1"
MARK = "/releases/download/hub-media-"                  # every link of the store holds this
_RULES, _FILES, _LOOKED = {}, {}, {}                    # one reading of the rules and one listing of the store a run


def read_rules(path):
    """([(project, post, target)], [lines that are not a rule]) of a rules file. A missing file holds no rule."""
    rules, odd = [], []
    try:
        with open(path, encoding="utf-8-sig") as f:
            for line in f:
                words = line.split("#", 1)[0].split()
                if len(words) == 3 and all(rx.match(w) for rx, w in zip(RULE, words)):
                    rules.append(tuple(words))
                elif words:
                    odd.append(line.strip())
    except (OSError, ValueError):
        return [], odd
    return rules, odd


def rules_of(root):
    path = os.path.join(root, *RULES)
    if path not in _RULES:
        _RULES[path] = read_rules(path)[0]
    return _RULES[path]


def named(rules, project, post, target):
    """True when a rule names this post. A star stands for every posts file, or for every target, but never for a
    caller that does not say which post it asks for."""
    return bool(post and target) and any(p == project and q in ("*", post) and t in ("*", target) for p, q, t in rules)


def is_store(link):
    return MARK in str(link or "")


def stored_files(project):
    """({name: [file]}, "") of the project's store, newest month first, or (None, why). Asked once a run: a
    listing that failed is remembered too, so one bad answer does not slow down every post of the run."""
    if project not in _FILES:
        try:
            files, signed_in = {}, bool(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))
            for _tag, rel in media_store.releases(project, auth=signed_in):
                for a in media_store.assets_of(rel):
                    files.setdefault(str(a.get("name") or ""), []).append(a)
            _FILES[project] = (files, "")
        except media_store.Fail as e:
            _FILES[project] = (None, str(e))
        except Exception as e:  # noqa: BLE001 - whatever went wrong, the poster keeps its old link
            _FILES[project] = (None, f"the store could not be listed, {type(e).__name__}")
    return _FILES[project]


def answers(link, size):
    """"" when the link, asked without a sign-in, leads to a file of this size; else a few words on why not.
    Only the first byte is asked for, so nothing is downloaded. GitHub forwards to a signed address that serves it."""
    why = "its link in the store does not answer"
    for n in range(2):
        req = urllib.request.Request(link, headers={"Range": "bytes=0-0", "User-Agent": AGENT})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                part = re.match(r"bytes \d+-\d+/(\d+)$", str(r.headers.get("Content-Range") or "").strip())
                if r.status == 206 and part:
                    total = int(part.group(1))
                elif r.status == 200:
                    total = int(r.headers.get("Content-Length") or -1)
                else:
                    total = -1
            if total == size:
                return ""
            if total < 0:
                return "its link in the store does not say how big the file is"
            return f"its link in the store leads to {total:,} bytes, not the {size:,} of the checkout"
        except urllib.error.HTTPError as e:
            why = f"its link in the store answers HTTP {e.code}"
            if e.code < 500 and e.code != 429:
                return why
        except (urllib.error.URLError, OSError, ValueError):
            pass
        if n == 0:
            time.sleep(media_store.PAUSE)
    return why


def look(root, project, rel, branch="main"):
    """(link, "") when the store holds exactly the checkout's file and its link answers, else (None, why)."""
    rel = str(rel or "")
    if not rel or rel.startswith("/") or "\\" in rel:
        return None, "that is not a path inside the checkout"
    try:
        name = media_store.asset_name(branch, rel)
    except media_store.Fail:
        return None, f"{rel} has a name the store cannot hold"
    local = os.path.join(root, rel)
    if not os.path.isfile(local):
        return None, f"{rel} is not in the checkout"
    files, why = stored_files(project)
    if files is None:
        return None, why
    whole = [a for a in files.get(name, []) if media_store.is_whole(a)]
    if not whole:
        return None, "the store does not hold it"
    size, sha = os.path.getsize(local), media_store.sha256_of(local)
    same = next((a for a in whole if media_store.same_bytes(a, size, sha)), None)
    if not same:
        if not any(media_store.digest(a) for a in whole):
            return None, "GitHub lists no sha256 for the stored file"
        return None, "the store holds other bytes under its name"
    link = media_store.link_of(same)
    if not link.startswith("https://") and not os.environ.get("MEDIA_STORE_API"):
        return None, "the store's link is not an https address"
    why = answers(link, size)
    return (None, why) if why else (link, "")


def pick(root, project, rel, post, target, say=None, branch="main"):
    """The media store's link for this post's video, or None: then the poster uses the link it always used.
    Never raises. `say` gets one line when a rule names the post: the store link goes out, or why it does not."""
    try:
        if not named(rules_of(root), project, post, target):
            return None
        key = (os.path.abspath(root), project, branch, rel)
        if key not in _LOOKED:
            _LOOKED[key] = look(root, project, rel, branch)
        link, why = _LOOKED[key]
    except Exception as e:  # noqa: BLE001 - the store must never stop a post
        link, why = None, f"an error in the store's own code, {type(e).__name__}"
    try:
        if say:
            say(f"  note: {post} {target}: the video goes out by its media store link" if link else
                f"  note: {post} {target}: no media store link ({why}); the old link is used")
    except Exception:  # noqa: BLE001
        pass
    return link


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    root = os.path.dirname(os.path.dirname(HERE))
    if args == ["rules"]:
        rules, odd = read_rules(os.path.join(root, *RULES))
        for r in rules:
            print("rule: " + " ".join(r))
        for line in odd:
            print("NOT A RULE (project, posts file or *, target like en.tiktok or *): " + line)
        print(f"{len(rules)} rules")
        return 1 if odd else 0
    if args[:1] == ["pick"] and len(args) == 5:
        if not named(rules_of(root), args[1], args[3], args[4]):
            print("no rule names this post: the old link is used")
            return 3
        link = pick(root, args[1], args[2], args[3], args[4], say=print)
        if link:
            print(link)
        return 0 if link else 3
    print("usage: store_links.py rules\n"
          "       store_links.py pick <project> <path> <posts file> <target>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
