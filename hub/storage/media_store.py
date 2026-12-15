#!/usr/bin/env python3
"""The hub's media store: finished videos and other big files live as files of a GitHub release, not in git.

Why: every video, voice take and picture used to be committed, and the repo grew by about 0.6 GB a day. A release
file is outside git, has a public link at once (Buffer, Instagram and YouTube tools can fetch it), has no size or
traffic limit below 2 GiB a file, and can be deleted for good. Ahmad's computer saves every release file within the
hour (hub/storage/pc_sync.py), so GitHub only holds a temporary copy.

    python3 hub/storage/media_store.py put   --project build-it media/ep131-velcro-en.mp4 [more files]
    python3 hub/storage/media_store.py url   --project build-it media/ep131-velcro-en.mp4
    python3 hub/storage/media_store.py list  --project build-it [--json]
    python3 hub/storage/media_store.py cleanup --project build-it --receipts FILE --done FILE [--apply]

How a file is named: its path in the repo stays its name, so every tool keeps finding it where it always was.
"media/ep131-velcro-en.mp4" on branch main becomes the release file "main__media__ep131-velcro-en.mp4" of the
release "hub-media-<project>-<year>-<month>". --branch names another branch (for example yallah-media).

Rules this tool keeps:
  * put never replaces a file with different bytes unless --replace is given, and it checks what GitHub stored
    (size and sha256) against the local file before it reports success.
  * A new version first waits next to the old one ("<name>.hub-part") and takes its place only once it is stored and
    checked, so a failed upload never leaves the store without the file. A half-finished upload of an earlier run
    is cleared away, and an upload whose answer got lost is recognised by its bytes.
  * A new version stays in the release that holds the old one, also when the month has changed since. A link's
    address is the release and the name (GitHub gives the same file whatever "?v=" says), so a link that is
    already out, at Buffer for a waiting post, leads to the new version. Only a link that was asked in the
    minutes before the swap is still answered the old way for a while: the old bytes or nothing, for up to a
    little over 2 minutes when measured on Dec 15 2026.
  * cleanup deletes nothing without --apply, and with it only a file that the computer's receipt lists with the
    same sha256 AND that the project's own list says is posted AND that is older than --min-age-days.
  * The token comes from the environment (GH_TOKEN or GITHUB_TOKEN) and is never printed. In GitHub Actions use the
    run's own token with "permissions: contents: write".

Python standard library only.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY") or "Falak-Labs/test"
API = (os.environ.get("MEDIA_STORE_API") or os.environ.get("GITHUB_API_URL") or "https://api.github.com").rstrip("/")
AGENT = "videos-hub-media-store/1"
TAG = "hub-media-{project}-{month}"                     # one release a project a month (a release holds 1,000 files)
TAG_RX = re.compile(r"^hub-media-(?P<project>[a-z0-9][a-z0-9-]*)-(?P<month>\d{4}-\d{2})$")
NAME_OK = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")   # GitHub rewrites any other character in a file name
SEP = "__"
PART = ".hub-part"                                      # a new version waits under <name>.hub-part until it is checked
TARGET = "hub-status"                                   # the release's tag points at this small branch, never at main
MAX_BYTES = 2 * 1024 ** 3 - 1                           # GitHub's limit for one release file
PAUSE = float(os.environ.get("MEDIA_STORE_RETRY_SECONDS") or 4)   # wait before a retry, longer each time


class Fail(Exception):
    pass


def token():
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
    if not t:
        raise Fail("no token: set GH_TOKEN (in GitHub Actions: env GH_TOKEN: ${{ github.token }})")
    return t


def call(method, url, body=None, headers=None, auth=True, tries=4, timeout=120, raw=False):
    """One GitHub API call. Returns (status, JSON or None). 5xx, 403 rate limits and network trouble are retried."""
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": AGENT}
    if auth:
        h["Authorization"] = f"Bearer {token()}"
    h.update(headers or {})
    data = body
    if body is not None and not raw:
        data = json.dumps(body).encode("utf-8")
        h["Content-Type"] = "application/json"
    last = (0, None)
    for n in range(tries):
        if hasattr(data, "seek"):
            data.seek(0)
        req = urllib.request.Request(url, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                text = r.read()
                return r.status, (json.loads(text) if text else None)
        except urllib.error.HTTPError as e:
            text = e.read()
            try:
                j = json.loads(text) if text else None
            except ValueError:
                j = None
            last = (e.code, j)
            if e.code < 500 and e.code not in (403, 429):
                return last
        except (urllib.error.URLError, OSError) as e:
            last = (0, {"message": str(e)[:200]})
        time.sleep(PAUSE * (n + 1))
    return last


def repo_api(path):
    return f"{API}/repos/{REPO}/{path}"


def asset_name(branch, path):
    """The release file name of a repo path. Reversible: branch and every folder are joined with two underscores."""
    parts = [branch] + path.replace("\\", "/").strip("/").split("/")
    for p in parts:
        if not NAME_OK.match(p) or SEP in p or p in (".", "..") or p.endswith(PART):
            raise Fail(f"'{p}' cannot be stored: names may hold only letters, digits, dot, dash and single underscores")
    return SEP.join(parts)


def split_name(name):
    """(branch, path) of a release file name made by asset_name, or None for any other file."""
    parts = name.split(SEP)
    if len(parts) < 2 or name.endswith(PART) or not all(NAME_OK.match(p) and p not in (".", "..") for p in parts):
        return None
    return parts[0], "/".join(parts[1:])


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def releases(project=None, auth=True):
    """The store's releases, newest month first: [(tag, release)]."""
    out = []
    for page in range(1, 11):
        code, j = call("GET", repo_api(f"releases?per_page=100&page={page}"), auth=auth)
        if code != 200 or not isinstance(j, list):
            raise Fail(f"the releases could not be listed (HTTP {code})")
        for rel in j:
            m = TAG_RX.match(str(rel.get("tag_name") or ""))
            if m and (project is None or m.group("project") == project):
                out.append((rel["tag_name"], rel))
        if len(j) < 100:
            break
    return sorted(out, key=lambda x: x[0], reverse=True)


def assets_of(rel):
    """Every file of a release (the release object lists them all only up to a point, so they are paged)."""
    out = []
    for page in range(1, 11):
        code, j = call("GET", repo_api(f"releases/{rel['id']}/assets?per_page=100&page={page}"),
                       auth=bool(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")))
        if code != 200 or not isinstance(j, list):
            raise Fail(f"the files of {rel.get('tag_name')} could not be listed (HTTP {code})")
        out += j
        if len(j) < 100:
            break
    return out


def link_of(asset):
    """The public link of a stored file, marked with the id of this version. Right after a file is replaced,
    GitHub can still serve the old bytes for the bare link; a link with another mark is fetched fresh."""
    return f"{asset['browser_download_url']}?v={asset['id']}"


def digest(asset):
    d = str(asset.get("digest") or "")
    return d[7:] if d.startswith("sha256:") else None


def find(project, name):
    """(release, asset) of a stored file, newest month first, or (None, None)."""
    for _tag, rel in releases(project, auth=bool(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))):
        for a in assets_of(rel):
            if a.get("name") == name and a.get("state") in (None, "uploaded"):
                return rel, a
    return None, None


def release_for(project, month):
    tag = TAG.format(project=project, month=month)
    if not TAG_RX.match(tag):
        raise Fail(f"'{project}' is not a project name (small letters, digits and dashes)")
    code, rel = call("GET", repo_api(f"releases/tags/{tag}"))
    if code == 200:
        return rel
    if code != 404:
        raise Fail(f"release {tag} could not be read (HTTP {code})")
    body = (f"Temporary copies of the {project} files of {month} (Video Hub media store, hub/storage/media_store.py). "
            "The lasting copy of every file is on Ahmad's computer. A file is removed here once it is posted and "
            "saved there.")
    code, made = call("POST", repo_api("releases"), {
        "tag_name": tag, "name": f"Video Hub media: {project} {month} (temporary copies)", "body": body,
        "prerelease": True, "target_commitish": TARGET, "make_latest": "false"})
    if code in (200, 201) and made:
        return made
    again, rel = call("GET", repo_api(f"releases/tags/{tag}"))     # 422: another job made it a moment ago
    if again == 200:
        return rel
    raise Fail(f"release {tag} could not be created (HTTP {code}: {str((made or {}).get('message', ''))[:160]})")


def is_whole(asset):
    return asset.get("state") in (None, "uploaded")


def same_bytes(asset, size, sha):
    return is_whole(asset) and asset.get("size") == size and digest(asset) == sha


def remove(asset, what):
    code, _ = call("DELETE", repo_api(f"releases/assets/{asset['id']}"))
    if code not in (204, 404):
        raise Fail(f"{what} could not be removed (HTTP {code})")


def upload(rel, name, path, size, sha):
    """Store one file under this name in the release and return it, checked against the local bytes.
    Before every try it looks at what the name holds: the wanted bytes (an earlier try whose answer got lost) are
    taken as they are, a half-finished upload is cleared away, and a waiting copy with other bytes is replaced.
    Whole files with other bytes under a real name are never touched here."""
    base = str(rel.get("upload_url") or "").split("{")[0]
    if not base.startswith("https://") and not os.environ.get("MEDIA_STORE_API"):
        raise Fail("the release has no upload address")
    url = f"{base}?name={urllib.parse.quote(name)}"
    why, tried = "", False
    for n in range(4):
        for a in [a for a in assets_of(rel) if a.get("name") == name]:
            if same_bytes(a, size, sha):
                return a
            if is_whole(a) and not tried and not name.endswith(PART):
                raise Fail(f"{name} is already stored with other bytes in {rel.get('tag_name')}")
            remove(a, f"a broken copy of {name}")
        if n == 3:
            break
        with open(path, "rb") as f:
            code, a = call("POST", url, body=f, raw=True, timeout=1800, tries=1,
                           headers={"Content-Type": "application/octet-stream", "Content-Length": str(size)})
        tried = True
        if code == 201 and a and a.get("size") == size and digest(a) in (None, sha) and is_whole(a):
            return a
        why = ("GitHub stored other bytes than were sent" if code == 201
               else f"HTTP {code}: {str((a or {}).get('message', ''))[:160]}")
        time.sleep(PAUSE * 1.5 * (n + 1))
    raise Fail(f"upload of {name} failed after 3 tries ({why}); nothing broken was left behind")


def rename(asset, name):
    code, a = call("PATCH", repo_api(f"releases/assets/{asset['id']}"), {"name": name})
    if code != 200 or not a or a.get("name") != name:
        raise Fail(f"{asset.get('name')} is stored and checked but could not take the name {name} "
                   f"(HTTP {code}); run put again and it takes its place without a new upload")
    return a


def index_of(project):
    """name -> [(release, file)] for every file of the project's releases, whole or half-finished."""
    idx = {}
    for _tag, rel in releases(project):
        for a in assets_of(rel):
            idx.setdefault(str(a.get("name") or ""), []).append((rel, a))
    return idx


def put_one(args, idx, box, local, repo_path):
    name = asset_name(args.branch, repo_path)
    part = name + PART
    if not os.path.isfile(local):
        raise Fail(f"{local} is not a file")
    size = os.path.getsize(local)
    if size == 0 or size > MAX_BYTES:
        raise Fail(f"{local} is {size} bytes; a release file must be between 1 byte and 2 GiB")
    sha = sha256_of(local)
    row = {"path": repo_path, "name": name, "bytes": size, "sha256": sha}
    for _r, a in [x for x in idx.get(name, []) if not is_whole(x[1])]:
        remove(a, f"a half-finished upload of {name}")              # an earlier run was cut off in the middle
    good = [x for x in idx.get(name, []) if is_whole(x[1])]
    waiting = idx.get(part, [])
    # a new version stays in the release of the old one: the address of a link that is already out must not change
    old_home = good[0][0] if good else None
    ready = next((x for x in waiting if same_bytes(x[1], size, sha)
                  and (old_home is None or x[0].get("id") == old_home.get("id"))), None)

    def clear_waiting(keep=None):
        for _r, a in waiting:
            if keep is None or a["id"] != keep["id"]:
                remove(a, f"a waiting copy of {name}")
        idx.pop(part, None)

    same = next((x for x in good if same_bytes(x[1], size, sha)), None)
    if same:
        clear_waiting()
        idx[name] = good
        return dict(row, url=link_of(same[1]), release=same[0]["tag_name"], result="already there")
    if good and not args.replace:
        idx[name] = good
        raise Fail(f"{name} is already stored with other bytes in {good[0][0]['tag_name']}; "
                   "use --replace to put the new version in its place")
    if old_home or ready:
        rel = old_home or ready[0]
    else:
        if not box.get("rel"):
            box["rel"] = release_for(args.project, box["month"])
        rel = box["rel"]
    if not good and not ready:
        clear_waiting()
        new, home = upload(rel, name, local, size, sha), rel
    else:
        # the old version stays where it is until the new one is stored and checked
        new, home = (ready[1], ready[0]) if ready else (upload(rel, part, local, size, sha), rel)
        for _r, a in good:
            remove(a, f"the old {name}")
        idx[name] = []
        new = rename(new, name)
        clear_waiting(keep=new)
    idx[name] = [(home, new)]
    return dict(row, url=link_of(new), release=home["tag_name"], result="replaced" if good else "stored")


def cmd_put(args):
    if args.as_path and len(args.files) != 1:
        raise Fail("--as names one file: give exactly one file with it")
    box = {"month": args.month or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m"), "rel": None}
    idx, out, bad = index_of(args.project), [], 0
    for path in args.files:
        local = path if not args.root else os.path.join(args.root, path)
        try:
            out.append(put_one(args, idx, box, local, (args.as_path or path).replace("\\", "/")))
        except Fail as e:
            bad += 1
            out.append({"path": path, "result": "FAILED", "why": str(e)})
    print(json.dumps(out, indent=1))
    return 1 if bad else 0


def cmd_url(args):
    name = asset_name(args.branch, args.path)
    _rel, a = find(args.project, name)
    if a:
        print(link_of(a))
        return 0
    if args.fallback:
        print(args.fallback)
        return 0
    print(f"{args.path} is not in the store of {args.project}", file=sys.stderr)
    return 3


def stored(project):
    rows = []
    for tag, rel in releases(project, auth=bool(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))):
        for a in assets_of(rel):
            where = split_name(str(a.get("name") or ""))
            rows.append({"release": tag, "name": a.get("name"), "id": a.get("id"), "bytes": a.get("size"),
                         "sha256": digest(a), "created": a.get("created_at"), "url": link_of(a),
                         "branch": where[0] if where else None, "path": where[1] if where else None})
    return rows


def cmd_list(args):
    rows = stored(args.project)
    if args.json:
        print(json.dumps(rows, indent=1))
        return 0
    for r in rows:
        print(f"{r['release']:32} {r['bytes'] or 0:>12,}  {r['created']}  {r['branch']}:{r['path']}")
    print(f"{len(rows)} files, {sum(r['bytes'] or 0 for r in rows):,} bytes")
    return 0


def load_done(path):
    """The project's own list of repo paths whose posting is finished: a JSON list, or one path a line."""
    text = open(path, encoding="utf-8").read()
    try:
        j = json.loads(text)
        return {str(x) for x in j} if isinstance(j, list) else set()
    except ValueError:
        return {line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")}


def cmd_cleanup(args):
    rec = json.load(open(args.receipts, encoding="utf-8"))
    held = {(str(f.get("release")), str(f.get("name"))): str(f.get("sha256") or "") for f in rec.get("files", [])}
    done = load_done(args.done)
    now, gone, kept = dt.datetime.now(dt.timezone.utc), [], []
    for r in stored(args.project):
        why = None
        made = None
        try:
            made = dt.datetime.fromisoformat(str(r["created"]).replace("Z", "+00:00"))
        except ValueError:
            pass
        if not r["path"]:
            why = "not a file this tool stored"
        elif not r["sha256"]:
            why = "GitHub lists no sha256 for it"
        elif held.get((r["release"], r["name"])) != r["sha256"]:
            why = "the computer's receipt does not list these bytes"
        elif r["path"] not in done:
            why = "the project has not listed it as posted"
        elif not made or (now - made).total_seconds() < args.min_age_days * 86400:
            why = f"younger than {args.min_age_days} days"
        if why:
            kept.append({"path": r["path"] or r["name"], "why": why})
            continue
        if args.apply:
            code, _ = call("DELETE", repo_api(f"releases/assets/{r['id']}"))
            if code != 204:
                kept.append({"path": r["path"], "why": f"delete refused (HTTP {code})"})
                continue
        gone.append({"path": r["path"], "release": r["release"], "bytes": r["bytes"], "sha256": r["sha256"]})
    print(json.dumps({"applied": bool(args.apply), "removed" if args.apply else "would_remove": gone,
                      "kept": len(kept), "kept_why": sorted({k["why"] for k in kept}),
                      "bytes": sum(g["bytes"] or 0 for g in gone)}, indent=1))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("put", help="store files and print their public links")
    p.add_argument("--project", required=True)
    p.add_argument("--branch", default="main", help="the branch the path belonged to (default main)")
    p.add_argument("--root", help="folder the paths are relative to (default: the current folder)")
    p.add_argument("--as", dest="as_path", help="store one file under this repo path instead of its own")
    p.add_argument("--month", help="YYYY-MM of the release (default: this month, UTC)")
    p.add_argument("--replace", action="store_true", help="put new bytes in the place of a stored file")
    p.add_argument("files", nargs="+")
    p.set_defaults(fn=cmd_put)
    p = sub.add_parser("url", help="print the public link of a stored file")
    p.add_argument("--project", required=True)
    p.add_argument("--branch", default="main")
    p.add_argument("--fallback", help="print this link when the file is not in the store (side by side with git)")
    p.add_argument("path")
    p.set_defaults(fn=cmd_url)
    p = sub.add_parser("list", help="what is stored")
    p.add_argument("--project", required=True)
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser("cleanup", help="remove files that are posted and saved on the computer (dry run without --apply)")
    p.add_argument("--project", required=True)
    p.add_argument("--receipts", required=True, help="the computer's saved-from-releases.json")
    p.add_argument("--done", required=True, help="the project's list of repo paths whose posting is finished")
    p.add_argument("--min-age-days", type=float, default=3)
    p.add_argument("--apply", action="store_true")
    p.set_defaults(fn=cmd_cleanup)
    args = ap.parse_args()
    try:
        return args.fn(args)
    except Fail as e:
        print(f"FAILED: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
