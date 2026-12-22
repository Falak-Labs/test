#!/usr/bin/env python3
"""Feeds the hub's media store from a branch: every new video gets its copy there, whoever made it.

Why: the store was fed by one step of one production job. A video that reaches the branch any other way (a new
production line, a pull request, a commit by hand) got no copy, and nothing noticed. This tool asks the branch
itself instead of a job:

    python3 hub/storage/store_feed.py plan --project build-it     # reads only: what a run would store
    python3 hub/storage/store_feed.py run  --project build-it     # stores it

What it stores: a file right in --folder on --branch (default: media on main) whose name ends in --ext (default
.mp4) and that came to the folder, or changed there, within the last --days (default 3), when the store holds no
whole file of that name and size. It compares the folder as it is now with the folder as it was --days ago, so how
a file came (which job, which commit message) plays no part.

How: the bytes are fetched from GitHub by the file's git id and checked against that id, so they are the branch's
bytes. media_store.py stores them and checks the size and sha256 of what GitHub then holds. Last, the new public
link is asked once without a sign-in, the way a platform asks.

Rules this tool keeps:
  * It reads git and writes only the store. It changes no branch, post or state file. The only thing it removes is
    an older version of the very file it puts in place (the branch is the truth, as with "put --replace").
  * A file the store already holds with the same size is left alone and costs no download. A new version of
    exactly the same size is therefore not noticed here; a poster is safe all the same, because store_links.py
    compares the sha256 before it hands a store link over.
  * One run takes at most --max-files files and --max-mb megabytes. The rest waits for the next run.
  * One file that fails does not stop the others. The run then ends with exit code 1.
  * The token comes from the environment (GH_TOKEN or GITHUB_TOKEN) and is never printed.

Python standard library only.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import types
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.append(HERE)
import media_store as ms  # noqa: E402
import store_links  # noqa: E402

AGENT = "videos-hub-store-feed/1"
FILE_MODES = ("100644", "100755")                  # a plain file; a link or a submodule is never fetched
FOLDER_OK = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)*$")
EXT_OK = re.compile(r"^\.[A-Za-z0-9]{1,8}$")
MB = 1024 * 1024


def say(text):
    print(text, file=sys.stderr, flush=True)


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def get(path):
    """One read of the repo through GitHub's API (media_store's call: retries, and the token is never printed)."""
    code, j = ms.call("GET", ms.repo_api(path))
    if code != 200 or j is None:
        raise ms.Fail(f"GitHub did not answer for {path.split('?')[0]} (HTTP {code})")
    return j


def head_of(branch):
    """(commit, its top folder) of the branch as it is now, as git ids."""
    j = get("branches/" + urllib.parse.quote(branch, safe="/"))
    try:
        return str(j["commit"]["sha"]), str(j["commit"]["commit"]["tree"]["sha"])
    except (KeyError, TypeError):
        raise ms.Fail(f"GitHub's answer for the branch {branch} names no commit") from None


def before(branch, when):
    """(commit, its top folder) of the branch's newest commit made up to `when`, or (None, None): no commit is
    that old, so every file of the folder counts as new."""
    q = urllib.parse.urlencode({"sha": branch, "until": iso(when), "per_page": 1})
    j = get(f"commits?{q}")
    if not isinstance(j, list):
        raise ms.Fail(f"GitHub's answer for the older commits of {branch} is not a list")
    if not j:
        return None, None
    try:
        return str(j[0]["sha"]), str(j[0]["commit"]["tree"]["sha"])
    except (KeyError, TypeError):
        raise ms.Fail(f"GitHub's answer for the older commits of {branch} names no folder") from None


def listing(tree, seen):
    """What a folder holds, by the folder's git id. Asked once a run."""
    if tree not in seen:
        j = get(f"git/trees/{tree}")
        if not isinstance(j, dict) or j.get("truncated"):
            raise ms.Fail("a folder is too big for GitHub to list in one piece")
        seen[tree] = [e for e in j.get("tree") or [] if isinstance(e, dict)]
    return seen[tree]


def folder_id(top, folder, seen):
    """The git id of a folder below a top folder, or None when it is not there."""
    tree = top
    for part in folder.split("/"):
        tree = next((e.get("sha") for e in listing(tree, seen)
                     if e.get("path") == part and e.get("type") == "tree"), None)
        if not tree:
            return None
    return tree


def files_of(tree, seen):
    """{name: (git id, bytes)} of the plain files right in a folder."""
    if not tree:
        return {}
    return {str(e.get("path")): (str(e.get("sha")), e.get("size")) for e in listing(tree, seen)
            if e.get("type") == "blob" and e.get("mode") in FILE_MODES}


def plan(project, branch="main", folder="media", exts=(".mp4",), days=3.0, now=None):
    """What a run would do, and the store's listing when it was needed: (plan, index or None). Reads only."""
    now = now or dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(days=days)
    seen = {}
    head, top = head_of(branch)
    old, old_top = before(branch, since)
    out = {"project": project, "branch": branch, "folder": folder, "head": head, "since": iso(since),
           "compared_with": old, "came": 0, "already_stored": 0, "need": [], "odd": []}
    here = folder_id(top, folder, seen)
    if not here:
        raise ms.Fail(f"{folder} is not a folder of the branch {branch}")
    there = folder_id(old_top, folder, seen) if old_top else None
    if here == there:
        return out, None                           # the folder is as it was: nothing to ask the store
    files, were = files_of(here, seen), files_of(there, seen)
    ends = tuple(e.lower() for e in exts)
    came = sorted(n for n, (git, _size) in files.items()
                  if n.lower().endswith(ends) and were.get(n, (None, None))[0] != git)
    out["came"] = len(came)
    if not came:
        return out, None
    idx = ms.index_of(project)
    for n in came:
        git, size = files[n]
        path = f"{folder}/{n}"
        try:
            name = ms.asset_name(branch, path)
        except ms.Fail:
            out["odd"].append({"path": path, "why": "its name cannot be a file name of the store"})
            continue
        if not isinstance(size, int) or size < 1 or size > ms.MAX_BYTES:
            out["odd"].append({"path": path, "why": f"it is {size} bytes; a stored file has 1 byte to 2 GiB"})
            continue
        held = [a for _rel, a in idx.get(name, [])]
        whole = [a for a in held if ms.is_whole(a)]
        if any(a.get("size") == size for a in whole):
            out["already_stored"] += 1
            continue
        why = (f"the store holds another version ({int(whole[0].get('size') or 0):,} bytes)" if whole
               else "the store holds only a half-finished upload of it" if held else "not in the store")
        out["need"].append({"path": path, "bytes": size, "git": git, "why": why})
    return out, idx


class _SameHostOnly(urllib.request.HTTPRedirectHandler):
    """A forwarded request keeps the sign-in only on the host it was meant for."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None and urllib.parse.urlsplit(newurl).netloc != urllib.parse.urlsplit(req.full_url).netloc:
            new.remove_header("Authorization")
        return new


def fetch(git, size, dest, tries=3):
    """Write the file with this git id to dest. The bytes are checked against the id, so they are the branch's."""
    url = ms.repo_api(f"git/blobs/{git}")
    opener = urllib.request.build_opener(_SameHostOnly)
    why = ""
    for n in range(tries):
        if n:
            time.sleep(ms.PAUSE * n)
        h = hashlib.new("sha256" if len(git) == 64 else "sha1", b"blob %d\0" % size)
        got = 0
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github.raw+json", "Authorization": f"Bearer {ms.token()}",
            "X-GitHub-Api-Version": "2022-11-28", "User-Agent": AGENT})
        try:
            with opener.open(req, timeout=300) as r, open(dest, "wb") as f:
                for chunk in iter(lambda: r.read(1 << 20), b""):
                    got += len(chunk)
                    if got > size:
                        break
                    f.write(chunk)
                    h.update(chunk)
            if got == size and h.hexdigest() == git:
                return
            why = "GitHub sent other bytes than the file's git id names"
        except urllib.error.HTTPError as e:
            why = f"HTTP {e.code}"
            if e.code < 500 and e.code not in (403, 429):
                break
        except (urllib.error.URLError, OSError) as e:
            why = f"the line broke, {type(e).__name__}"
    raise ms.Fail(f"it could not be fetched from git ({why})")


def take(need, max_files, max_bytes):
    """(the files of this run, the files that wait): at most max_files and max_bytes, but always one file."""
    now, later, total = [], [], 0
    for f in need:
        if len(now) < max_files and (not now or total + f["bytes"] <= max_bytes):
            now.append(f)
            total += f["bytes"]
        else:
            later.append(f)
    return now, later


def feed(args, now=None):
    """plan, then fetch and store each file of this run. Returns the plan with what happened to every file."""
    now = now or dt.datetime.now(dt.timezone.utc)
    out, idx = plan(args.project, args.branch, args.folder, tuple(args.ext), args.days, now)
    todo, later = take(out["need"], args.max_files, int(args.max_mb * MB))
    out["rows"], out["later"] = [], [f["path"] for f in later]
    if not todo:
        return out
    box = {"month": now.strftime("%Y-%m"), "rel": None}
    put = types.SimpleNamespace(project=args.project, branch=args.branch, replace=True)
    work = tempfile.mkdtemp(prefix="store-feed-", dir=args.work or None)
    for f in todo:
        local = os.path.join(work, *f["path"].split("/"))
        row = {"path": f["path"], "bytes": f["bytes"]}
        try:
            os.makedirs(os.path.dirname(local), exist_ok=True)
            fetch(f["git"], f["bytes"], local)
            done = ms.put_one(put, idx, box, local, f["path"])
            row.update(result=done["result"], sha256=done["sha256"], url=done["url"], release=done["release"])
            why = store_links.answers(done["url"], f["bytes"])
            if why:
                row.update(result="FAILED", why=f"it is stored, but {why}")
        except ms.Fail as e:
            row.update(result="FAILED", why=str(e))
        except Exception as e:  # noqa: BLE001 - one file must not stop the others
            row.update(result="FAILED", why=f"an unexpected error, {type(e).__name__}")
        finally:
            try:
                os.remove(local)
            except OSError:
                pass
        out["rows"].append(row)
        say(f"{row['result']:14} {row['path']}" + (f": {row['why']}" if row.get("why") else ""))
    shutil.rmtree(work, ignore_errors=True)        # the folder this run made for itself, empty by now
    return out


def words(out, ran):
    """The result in a few lines for a person (the run's summary page and the log)."""
    where = f"{out['folder']} on {out['branch']}, project {out['project']}"
    lines = [f"### Media store feed ({where})"]
    good = [r for r in out.get("rows", []) if r["result"] != "FAILED"]
    bad = [r for r in out.get("rows", []) if r["result"] == "FAILED"]
    if not out["came"]:
        lines.append(f"- Nothing came to the folder since {out['since']}. Nothing to store.")
    else:
        lines.append(f"- {out['came']} file(s) came or changed since {out['since']}; "
                     f"{out['already_stored']} of them were already in the store.")
    if ran:
        for r in good:
            lines.append(f"- {r['result']}: `{r['path']}` ({r['bytes']:,} bytes), {r['url']}")
        for r in bad:
            lines.append(f"- FAILED: `{r['path']}`: {r['why']}")
        if out.get("later"):
            lines.append(f"- {len(out['later'])} more wait for the next run: " + ", ".join(out["later"][:10]))
    else:
        for f in out["need"]:
            lines.append(f"- a run would store `{f['path']}` ({f['bytes']:,} bytes): {f['why']}")
    for o in out["odd"]:
        lines.append(f"- left alone: `{o['path']}`: {o['why']}")
    return lines


def report(out, ran):
    lines = words(out, ran)
    for line in lines:
        say(line)
    page = os.environ.get("GITHUB_STEP_SUMMARY")
    if page:
        try:
            with open(page, "a", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
        except OSError:
            pass
    print(json.dumps(out, indent=1))


def cmd_plan(args):
    out, _idx = plan(args.project, args.branch, args.folder, tuple(args.ext), args.days)
    report(out, ran=False)
    return 0


def cmd_run(args):
    out = feed(args)
    report(out, ran=True)
    return 1 if any(r["result"] == "FAILED" for r in out["rows"]) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn, text in (("plan", cmd_plan, "say what a run would store (reads only)"),
                           ("run", cmd_run, "store the new files of the folder")):
        p = sub.add_parser(name, help=text)
        p.add_argument("--project", required=True, help="project name as in projects.yml")
        p.add_argument("--branch", default="main")
        p.add_argument("--folder", default="media", help="folder on the branch (default media)")
        p.add_argument("--ext", action="append", help="file ending to store, may be given again (default .mp4)")
        p.add_argument("--days", type=float, default=3.0, help="how far back a file may have come (default 3)")
        if name == "run":
            p.add_argument("--max-files", type=int, default=40)
            p.add_argument("--max-mb", type=float, default=1500)
            p.add_argument("--work", help="folder for the files in between (default: a temporary one)")
        p.set_defaults(fn=fn)
    args = ap.parse_args(argv)
    args.ext = args.ext or [".mp4"]
    args.folder = args.folder.strip("/")
    try:
        if not ms.TAG_RX.match(ms.TAG.format(project=args.project, month="2000-01")):
            raise ms.Fail(f"'{args.project}' is not a project name (small letters, digits and dashes)")
        if not FOLDER_OK.match(args.folder) or ".." in args.folder:
            raise ms.Fail(f"'{args.folder}' is not a folder path this tool takes")
        if not all(EXT_OK.match(e) for e in args.ext):
            raise ms.Fail("a file ending looks like .mp4")
        if not 0 < args.days <= 60:
            raise ms.Fail("--days is between 0 and 60")
        if args.cmd == "run" and (args.max_files < 1 or args.max_mb <= 0):
            raise ms.Fail("--max-files and --max-mb are above 0")
        return args.fn(args)
    except ms.Fail as e:
        print(f"FAILED: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
