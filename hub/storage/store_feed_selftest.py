#!/usr/bin/env python3
"""Self-test of store_feed.py, on this machine only.

    python3 hub/storage/store_feed_selftest.py

A made-up GitHub on 127.0.0.1 holds a branch with a few commits (folders, files, a link, a folder inside the
folder), a media store with releases, and the public link of every stored file (302, then a signed address, as the
real one). It can be told to misbehave. No network, no real token, and nothing is written outside a temporary
folder. Python standard library only.
"""
import contextlib
import datetime as dt
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN = "ghs_selftest0123456789SECRET"
NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
MONTH = NOW.strftime("%Y-%m")
TAG, OTHER = f"hub-media-build-it-{MONTH}", f"hub-media-yallah-say-{MONTH}"
LAST = "hub-media-build-it-" + (NOW.replace(day=1) - dt.timedelta(days=1)).strftime("%Y-%m")
GIT, TREES, COMMITS, RELEASES, FILES = {}, {}, [], [], {}
MODE, HITS, BASE, IDS, RESULTS, WORK, LYING = {}, [], [""], [9000], [], [None], []


def video(n, size=3000):
    return b"\x00\x00\x00\x18ftypmp42" + bytes([n]) * size


def blob(data, algo="sha1"):
    git = hashlib.new(algo, b"blob %d\0" % len(data) + data).hexdigest()
    GIT[git] = data
    return git


def tree(files):
    """The git id of a made-up folder: {name: bytes, or a dict for a folder inside, or ("link", bytes)}."""
    rows = []
    for name, what in sorted(files.items(), reverse=True):      # the tool must not lean on the order
        if isinstance(what, dict):
            rows.append({"path": name, "mode": "040000", "type": "tree", "sha": tree(what)})
        elif isinstance(what, tuple):
            rows.append({"path": name, "mode": "120000", "type": "blob", "sha": blob(what[1]), "size": len(what[1])})
        else:
            rows.append({"path": name, "mode": "100644", "type": "blob", "sha": blob(what), "size": len(what)})
    tid = hashlib.sha1(json.dumps(rows, sort_keys=True).encode()).hexdigest()
    TREES[tid] = rows
    return tid


def commit(ago_hours, files):
    """One more commit of the branch main: the whole made-up repo as it is then."""
    when = NOW - dt.timedelta(hours=ago_hours)
    top = tree(files)
    cid = hashlib.sha1(f"{top} {when}".encode()).hexdigest()
    COMMITS.append({"sha": cid, "date": when, "tree": top})
    return cid


def asset(tag, name, data, state="uploaded"):
    IDS[0] += 1
    FILES[IDS[0]] = data
    return {"id": IDS[0], "name": name, "size": len(data), "state": state,
            "created_at": (NOW - dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "digest": "sha256:" + hashlib.sha256(data).hexdigest(),
            "browser_download_url": f"{BASE[0]}/o/r/releases/download/{tag}/{name}"}


def release(rid, tag, assets):
    return {"id": rid, "tag_name": tag, "assets": list(assets), "upload_url": f"{BASE[0]}/upload/{rid}{{?name,label}}"}


class Fake(BaseHTTPRequestHandler):
    """GitHub's API for a branch, its folders and files, the releases of the store, and a stored file's link."""

    def log_message(self, *a):
        pass

    def send(self, code, body=b"", ctype="application/json", headers=()):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        for k, v in headers:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def rel_of(self, aid):
        return next(((r, a) for r in RELEASES for a in r["assets"] if a["id"] == aid), (None, None))

    def api(self, method, path, q, raw):
        m = re.match(r"/repos/o/r/branches/(.+)$", path)
        if m and method == "GET":
            if m.group(1) != "main" or not COMMITS:
                return self.send(404, {"message": "Branch not found"})
            c = COMMITS[-1]
            return self.send(200, {"name": "main", "commit": {"sha": c["sha"], "commit": {"tree": {"sha": c["tree"]}}}})
        if path == "/repos/o/r/commits" and method == "GET":
            until = dt.datetime.strptime(q["until"][0], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
            old = [c for c in COMMITS if c["date"] <= until]
            return self.send(200, [{"sha": c["sha"], "commit": {"tree": {"sha": c["tree"]}}} for c in old[-1:]])
        m = re.match(r"/repos/o/r/git/trees/([0-9a-f]+)$", path)
        if m and method == "GET":
            if m.group(1) not in TREES:
                return self.send(404, {"message": "Not Found"})
            return self.send(200, {"sha": m.group(1), "tree": TREES[m.group(1)],
                                   "truncated": MODE.get("tree") == "truncated"})
        m = re.match(r"/repos/o/r/git/blobs/([0-9a-f]+)$", path)
        if m and method == "GET":
            git, how = m.group(1), MODE.get("blob", {})
            how = how.get(git) if isinstance(how, dict) else how
            if how == "500once":
                MODE["blob"] = {k: v for k, v in MODE["blob"].items() if k != git}
                return self.send(500, {"message": "Server Error"})
            if how in ("404", "500"):
                return self.send(int(how), {"message": "no"})
            if how == "elsewhere":
                port = BASE[0].rsplit(":", 1)[1]
                return self.send(302, headers=[("Location", f"http://localhost:{port}/elsewhere/{git}")])
            data = GIT.get(git)
            if data is None or "raw" not in str(self.headers.get("Accept")):
                return self.send(404, {"message": "Not Found"})
            if how == "other":
                data = data[:-1] + bytes([data[-1] ^ 1])
            if how == "longer":
                data = data + b"more"
            if how == "shorter":
                data = data[:-5]
            return self.send(200, data, "application/octet-stream")
        if path == "/repos/o/r/releases" and method == "GET":
            page, per = int((q.get("page") or ["1"])[0]), int((q.get("per_page") or ["30"])[0])
            rows = [{k: v for k, v in r.items() if k != "assets"} for r in RELEASES]
            return self.send(200, rows[(page - 1) * per: page * per])
        if path == "/repos/o/r/releases" and method == "POST":
            j = json.loads(raw)
            RELEASES.append(release(max([r["id"] for r in RELEASES] + [500]) + 1, j["tag_name"], []))
            return self.send(201, {k: v for k, v in RELEASES[-1].items() if k != "assets"})
        m = re.match(r"/repos/o/r/releases/tags/(.+)$", path)
        if m and method == "GET":
            r = next((r for r in RELEASES if r["tag_name"] == m.group(1)), None)
            if not r:
                return self.send(404, {"message": "Not Found"})
            return self.send(200, {k: v for k, v in r.items() if k != "assets"})
        m = re.match(r"/repos/o/r/releases/(\d+)/assets$", path)
        if m and method == "GET":
            r = next((r for r in RELEASES if r["id"] == int(m.group(1))), None)
            page, per = int((q.get("page") or ["1"])[0]), int((q.get("per_page") or ["30"])[0])
            if not r:
                return self.send(404, {"message": "Not Found"})
            return self.send(200, r["assets"][(page - 1) * per: page * per])
        m = re.match(r"/repos/o/r/releases/assets/(\d+)$", path)
        if m and method in ("PATCH", "DELETE"):
            r, a = self.rel_of(int(m.group(1)))
            if not a:
                return self.send(404, {"message": "Not Found"})
            if method == "DELETE":
                r["assets"].remove(a)
                FILES.pop(a["id"], None)
                return self.send(204)
            name = json.loads(raw)["name"]
            if any(x["name"] == name for x in r["assets"] if x is not a):
                return self.send(422, {"message": "Validation Failed"})
            a["name"] = name
            a["browser_download_url"] = f"{BASE[0]}/o/r/releases/download/{r['tag_name']}/{name}"
            return self.send(200, a)
        return self.send(404, {"message": "Not Found"})

    def route(self):
        u = urlsplit(self.path)
        path, q, auth = u.path, parse_qs(u.query), self.headers.get("Authorization")
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if path.startswith("/repos/"):
            HITS.append(("api", self.command, path, auth))
            if auth != f"Bearer {TOKEN}":
                return self.send(401, {"message": "Bad credentials"})
            if MODE.get("api") == "403":
                return self.send(403, {"message": "API rate limit exceeded for " + TOKEN})
            return self.api(self.command, path, q, raw)
        if path.startswith("/upload/") and self.command == "POST":
            HITS.append(("upload", self.command, path, auth))
            if WORK[0]:                # how many videos lie in the tool's work folder while one is uploaded
                LYING.append(sum(f.endswith(".mp4") for _d, _s, fs in os.walk(WORK[0]) for f in fs))
            r = next((r for r in RELEASES if r["id"] == int(path.split("/")[2])), None)
            name = (q.get("name") or [""])[0]
            if MODE.get("upload") == "500" or not r or auth != f"Bearer {TOKEN}":
                return self.send(500, {"message": "upload broke"})
            if MODE.get("upload") == "nonsense once":
                MODE.pop("upload")
                return self.send(201, b"<html>not what was asked</html>", "text/html")
            if any(a["name"] == name for a in r["assets"]):
                return self.send(422, {"message": "Validation Failed", "errors": [{"code": "already_exists"}]})
            r["assets"].append(asset(r["tag_name"], name, raw))
            r["assets"][-1]["created_at"] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
            return self.send(201, r["assets"][-1])
        if path.startswith("/o/r/releases/download/") and self.command == "GET":
            HITS.append(("link", self.command, path, auth))
            if MODE.get("link") == "404":
                return self.send(404, b"no", "text/plain")
            tag, name = path.split("/")[5:7]
            a = next((a for r in RELEASES if r["tag_name"] == tag for a in r["assets"] if a["name"] == name), None)
            if not a:
                return self.send(404, b"no", "text/plain")
            return self.send(302, headers=[("Location", f"/signed/{a['id']}?sig=SHORT-LIVED")])
        if path.startswith("/signed/") and self.command == "GET":
            HITS.append(("signed", self.command, path, auth))
            data = FILES.get(int(path.split("/")[2]))
            if data is None:
                return self.send(404, b"no", "text/plain")
            if self.headers.get("Range") == "bytes=0-0":
                return self.send(206, data[:1], "application/octet-stream",
                                 [("Content-Range", f"bytes 0-0/{len(data)}")])
            return self.send(200, data, "application/octet-stream")
        if path.startswith("/elsewhere/") and self.command == "GET":
            HITS.append(("elsewhere", self.command, path, auth))
            return self.send(200, GIT[path.split("/")[2]], "application/octet-stream")
        self.send(404, b"no", "text/plain")

    do_GET = do_POST = do_PATCH = do_DELETE = route


def check(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(("ok   " if ok else "FAIL ") + name + ("" if ok or detail == "" else f"   [{str(detail)[:400]}]"), flush=True)


# ---- the made-up branch: what the folder media holds at four moments
A, K, K2, S, N1, N2, N3, T, Q, MOV = (video(1), video(2), video(3, 3500), video(4), video(5), video(6, 2500), video(7),
                                      video(8), video(9, 1200), video(10))
DAY10 = {"media": {"old1-en.mp4": A, "keep-en.mp4": K}, "kit": {"notes.txt": b"x"}}
DAY4 = {"media": dict(DAY10["media"], **{"stored-en.mp4": S}), "kit": {"notes.txt": b"x"}}
DAY2 = {"media": dict(DAY4["media"], **{"keep-en.mp4": K2, "new1-en.mp4": N1, "new1-ar.mp4": N2, "there-en.mp4": T,
                                         "notes.txt": b"not a video", "bad name.mp4": video(11), "empty-en.mp4": b"",
                                         "link.mp4": ("link", b"new1-en.mp4"), "clip.mov": MOV,
                                         "sub": {"inner.mp4": video(12)}}),
        "kit": {"notes.txt": b"x", "out": {"x.mp4": Q}}}
HOUR1 = {"media": dict(DAY2["media"], **{"new2-en.mp4": N3}), "kit": DAY2["kit"]}


def name_of(path):
    return "main__" + path.replace("/", "__")


def world():
    """The branch and the store as every test finds them."""
    GIT.clear(), TREES.clear(), FILES.clear(), MODE.clear()
    COMMITS[:] = []
    for hours, files in ((240, DAY10), (96, DAY4), (48, DAY2), (1, HOUR1)):
        commit(hours, files)
    RELEASES[:] = [
        release(77, "ai-media", [asset("ai-media", name_of("media/new1-en.mp4"), N1)]),      # no store at all
        release(501, TAG, [asset(TAG, name_of("media/keep-en.mp4"), K), asset(TAG, name_of("media/there-en.mp4"), T),
                           asset(TAG, name_of("media/stored-en.mp4"), S),
                           dict(asset(TAG, name_of("media/new1-ar.mp4"), b""), state="starter")]),
        release(502, OTHER, [asset(OTHER, name_of("media/new2-en.mp4"), N3)])]             # another project's
    HITS[:] = []


def month_ago():
    """The same world one month on: everything the project stored lies in last month's release, and this month has
    none yet. Returns that release."""
    world()
    r = next(r for r in RELEASES if r["tag_name"] == TAG)
    r["tag_name"] = LAST
    for a in r["assets"]:
        a["browser_download_url"] = f"{BASE[0]}/o/r/releases/download/{LAST}/{a['name']}"
    return r


def stored_now(tag=TAG):
    r = next(r for r in RELEASES if r["tag_name"] == tag)
    return {a["name"]: FILES[a["id"]] for a in r["assets"] if a["state"] == "uploaded"}


def ids(tag=TAG):
    return {a["name"]: a["id"] for r in RELEASES if r["tag_name"] == tag for a in r["assets"]}


def writes():
    return [h for h in HITS if h[1] != "GET"]


def blob_hits():
    return [h for h in HITS if "/git/blobs/" in h[2]]


def run(SF, *argv, env=None):
    """One call of the tool as a command: (exit code, its JSON or None, everything it printed)."""
    HITS[:] = []
    LYING[:] = []
    out, err = io.StringIO(), io.StringIO()
    old = dict(os.environ)
    os.environ.update(env or {})
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = SF.main(list(argv))
    finally:
        os.environ.clear()
        os.environ.update(old)
    try:
        j = json.loads(out.getvalue())
    except ValueError:
        j = None
    return code, j, out.getvalue() + err.getvalue()


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    BASE[0] = f"http://127.0.0.1:{server.server_address[1]}"
    os.environ.update({"MEDIA_STORE_API": BASE[0], "GITHUB_REPOSITORY": "o/r", "GH_TOKEN": TOKEN,
                       "MEDIA_STORE_RETRY_SECONDS": "0"})
    os.environ.pop("GITHUB_TOKEN", None)
    os.environ.pop("GITHUB_STEP_SUMMARY", None)
    sys.path.insert(0, HERE)
    import store_feed as SF
    printed = []
    with tempfile.TemporaryDirectory(prefix="store-feed-selftest-") as tmp:
        base = ("--project", "build-it", "--work", tmp)
        WORK[0] = tmp
        need_all = ["media/keep-en.mp4", "media/new1-ar.mp4", "media/new1-en.mp4", "media/new2-en.mp4"]

        # ---- plan: reads only
        world()
        code, j, text = run(SF, "plan", "--project", "build-it")
        printed.append(text)
        check("plan names the four videos that came in three days and are not in the store, in name order",
              code == 0 and j and [f["path"] for f in j["need"]] == need_all, text)
        why = {f["path"]: f["why"] for f in (j or {}).get("need", [])}
        check("plan says why: another version, a half-finished upload, not in the store",
              why.get("media/keep-en.mp4") == f"the store holds another version ({len(K):,} bytes)"
              and why.get("media/new1-ar.mp4") == "the store holds only a half-finished upload of it"
              and why.get("media/new1-en.mp4") == why.get("media/new2-en.mp4") == "not in the store", why)
        check("a video that came and is in the store with its size is counted, not fetched",
              j and j["came"] == 7 and j["already_stored"] == 1, j and (j["came"], j["already_stored"]))
        check("a name the store cannot hold and an empty file are left alone and said",
              j and j["odd"] == [
                  {"path": "media/bad name.mp4", "why": "its name cannot be a file name of the store"},
                  {"path": "media/empty-en.mp4", "why": "it is 0 bytes; a stored file has 1 byte to 2 GiB"}],
              j and j["odd"])
        check("a link, a text file, another ending and a folder inside the folder are not videos of the folder",
              j and not any(x in json.dumps(j) for x in ("link.mp4", "notes.txt", "clip.mov", "inner.mp4")))
        check("a video that came before the three days is not asked about", j and "stored-en" not in json.dumps(j)
              and "old1-en" not in json.dumps(j))
        check("plan writes nothing and fetches no file", not writes() and not blob_hits(), writes() + blob_hits())
        check("every read of the repo carries the token",
              HITS and all(h[3] == f"Bearer {TOKEN}" for h in HITS if h[0] == "api"))
        check("plan says so in words", "a run would store `media/new1-en.mp4`" in text
              and "left alone: `media/bad name.mp4`" in text, text)

        # ---- run: the four are stored, the branch's bytes
        world()
        before_ids = ids()
        page = os.path.join(tmp, "summary.md")
        code, j, text = run(SF, "run", *base, env={"GITHUB_STEP_SUMMARY": page})
        printed.append(text)
        now = stored_now()
        check("run stores the four videos and ends with exit code 0",
              code == 0 and j and [(r["path"], r["result"]) for r in j["rows"]] ==
              [("media/keep-en.mp4", "replaced"), ("media/new1-ar.mp4", "stored"), ("media/new1-en.mp4", "stored"),
               ("media/new2-en.mp4", "stored")], text)
        check("the store then holds the branch's bytes of each",
              all(now.get(name_of(p)) == d for p, d in (("media/keep-en.mp4", K2), ("media/new1-ar.mp4", N2),
                                                         ("media/new1-en.mp4", N1), ("media/new2-en.mp4", N3))))
        check("the run names the sha256 of what it stored",
              j and {r["path"]: r["sha256"] for r in j["rows"]}.get("media/new1-en.mp4")
              == hashlib.sha256(N1).hexdigest())
        check("no waiting copy and no half-finished upload is left", sorted(now) == sorted(ids()) and
              not any(n.endswith(".hub-part") for n in ids()), sorted(ids()))
        check("files it had no reason to touch keep their place (same id)",
              all(ids().get(name_of(p)) == before_ids[name_of(p)]
                  for p in ("media/there-en.mp4", "media/stored-en.mp4")))
        check("only the four files were fetched from git", len(blob_hits()) == 4, len(blob_hits()))
        check("another project's store and a release that is no store are not touched",
              stored_now(OTHER) == {name_of("media/new2-en.mp4"): N3} and len(stored_now("ai-media")) == 1)
        links = [h for h in HITS if h[0] in ("link", "signed")]
        check("each new link is asked once without the token", len([h for h in links if h[0] == "link"]) == 4
              and all(h[3] is None for h in links), links[:3])
        check("the links carry the id of the stored version", j and all(
            re.search(r"/releases/download/%s/%s\?v=%d$" % (TAG, name_of(r["path"]), ids()[name_of(r["path"])]),
                      r["url"])
            for r in j["rows"]), j and [r["url"] for r in j["rows"]])
        summary = open(page, encoding="utf-8").read() if os.path.exists(page) else ""
        check("the run's summary page gets the result in words",
              "### Media store feed (media on main, project build-it)" in summary
              and "- replaced: `media/keep-en.mp4`" in summary
              and "- stored: `media/new2-en.mp4`" in summary and "7 file(s) came or changed" in summary, summary)
        check("nothing is left in the work folder", os.listdir(tmp) == ["summary.md"], os.listdir(tmp))
        check("and never more than the one video that is being stored lay there", LYING and max(LYING) == 1, LYING)

        # ---- the same run again
        code, j, text = run(SF, "run", *base)
        printed.append(text)
        check("the same run again stores nothing, fetches nothing, writes nothing",
              code == 0 and j and j["rows"] == [] and j["need"] == [] and j["already_stored"] == 5
              and not blob_hits() and not writes(), text)

        # ---- nothing came: the store is not even asked
        world()
        commit(0.1, {"media": HOUR1["media"], "kit": {"notes.txt": b"another folder changed"}})
        code, j, text = run(SF, "run", *base, "--days", "0.02")
        check("when the folder is as it was, four reads are all a run costs",
              code == 0 and j and j["came"] == 0 and j["rows"] == [] and len(HITS) == 4
              and not any("/releases" in h[2] for h in HITS), [h[2] for h in HITS])
        check("and it says so", "Nothing came to the folder since" in text, text)

        # ---- no commit as old as the window: every video of the folder counts
        world()
        code, j, text = run(SF, "plan", "--project", "build-it", "--days", "30")
        check("with no commit that old, every video of the folder is looked at",
              code == 0 and j and j["compared_with"] is None and j["came"] == 9 and j["already_stored"] == 2
              and "media/old1-en.mp4" in [f["path"] for f in j["need"]], j and (j["came"], j["already_stored"]))

        # ---- limits
        world()
        code, j, text = run(SF, "run", *base, "--max-files", "2")
        check("--max-files: two now, two wait", code == 0 and j and [r["path"] for r in j["rows"]] == need_all[:2]
              and j["later"] == need_all[2:] and "2 more wait for the next run" in text, text)
        code, j, text = run(SF, "run", *base, "--max-files", "2")
        check("the next run takes the two that waited", code == 0 and j
              and [r["path"] for r in j["rows"]] == need_all[2:] and j["later"] == [], text)
        world()
        code, j, text = run(SF, "run", *base, "--max-mb", "0.0001")
        check("--max-mb: a file bigger than the limit still goes, one a run",
              code == 0 and j and [r["path"] for r in j["rows"]] == need_all[:1] and j["later"] == need_all[1:], text)
        check("take keeps the order and the limits",
              SF.take([{"bytes": 5}, {"bytes": 5}, {"bytes": 5}], 5, 10)
              == ([{"bytes": 5}, {"bytes": 5}], [{"bytes": 5}])
              and SF.take([{"bytes": 50}], 5, 10) == ([{"bytes": 50}], []) and SF.take([], 5, 10) == ([], []))

        # ---- GitHub misbehaves
        world()
        k2 = hashlib.sha1(b"blob %d\0" % len(K2) + K2).hexdigest()
        n1 = hashlib.sha1(b"blob %d\0" % len(N1) + N1).hexdigest()
        MODE["blob"] = {k2: "other"}
        code, j, text = run(SF, "run", *base)
        printed.append(text)
        rows = {r["path"]: r for r in (j or {}).get("rows", [])}
        check("bytes that do not match the file's git id are not stored, and the run fails",
              code == 1 and rows.get("media/keep-en.mp4", {}).get("result") == "FAILED"
              and "other bytes than the file's git id names" in rows["media/keep-en.mp4"]["why"], text)
        check("the old version then stays in the store", stored_now().get(name_of("media/keep-en.mp4")) == K)
        check("and the other three are stored all the same",
              [rows[p]["result"] for p in need_all[1:]] == ["stored"] * 3, rows)
        for how in ("longer", "shorter"):
            world()
            MODE["blob"] = {n1: how}
            code, j, text = run(SF, "run", *base)
            rows = {r["path"]: r for r in (j or {}).get("rows", [])}
            check(f"a {how} file than git lists is not stored", code == 1
                  and rows["media/new1-en.mp4"]["result"] == "FAILED"
                  and name_of("media/new1-en.mp4") not in stored_now(), text)
        world()
        MODE["blob"] = {n1: "500once"}
        code, j, text = run(SF, "run", *base)
        check("a file GitHub fails to send once is asked for again and stored",
              code == 0 and stored_now().get(name_of("media/new1-en.mp4")) == N1
              and len([h for h in blob_hits() if h[2].endswith(n1)]) == 2, text)
        world()
        MODE["blob"] = {n1: "404"}
        code, j, text = run(SF, "run", *base)
        check("a file GitHub does not have is asked for once and said",
              code == 1 and len([h for h in blob_hits() if h[2].endswith(n1)]) == 1
              and "it could not be fetched from git (HTTP 404)" in text, text)
        world()
        MODE["blob"] = {n1: "elsewhere"}
        code, j, text = run(SF, "run", *base)
        far = [h for h in HITS if h[0] == "elsewhere"]
        check("a fetch that is forwarded to another host does not carry the token there",
              code == 0 and len(far) == 1 and far[0][3] is None
              and stored_now().get(name_of("media/new1-en.mp4")) == N1, far)
        world()
        MODE["upload"] = "500"
        code, j, text = run(SF, "run", *base, "--max-files", "1")
        printed.append(text)
        check("an upload GitHub refuses fails the file and leaves the old version",
              code == 1 and j and j["rows"][0]["result"] == "FAILED" and "upload of" in j["rows"][0]["why"]
              and stored_now().get(name_of("media/keep-en.mp4")) == K, text)
        MODE.clear()
        code, j, text = run(SF, "run", *base)
        check("the next run then stores everything", code == 0 and j and [r["result"] for r in j["rows"]] ==
              ["replaced", "stored", "stored", "stored"], text)
        world()
        MODE["upload"] = "nonsense once"
        code, j, text = run(SF, "run", *base)
        rows = [(r["result"], r.get("why")) for r in (j or {}).get("rows", [])]
        check("an error nobody planned for fails that one file, and the others are stored",
              code == 1 and rows[0] == ("FAILED", "an unexpected error, JSONDecodeError")
              and [r[0] for r in rows[1:]] == ["stored"] * 3, text)
        world()
        MODE["link"] = "404"
        code, j, text = run(SF, "run", *base, "--max-files", "1")
        check("a stored file whose link does not answer fails the run and says so",
              code == 1 and j
              and j["rows"][0]["why"] == "it is stored, but its link in the store answers HTTP 404", text)
        world()
        MODE["api"] = "403"
        code, j, text = run(SF, "run", *base)
        printed.append(text)
        check("when GitHub refuses the reads the run fails in one line and writes nothing",
              code == 1 and j is None and "FAILED: GitHub did not answer for branches/main (HTTP 403)" in text
              and not writes(), text)
        world()
        MODE["tree"] = "truncated"
        code, j, text = run(SF, "plan", "--project", "build-it")
        check("a folder GitHub cannot list in one piece fails the run",
              code == 1 and "too big for GitHub to list" in text, text)

        # ---- a video is remade after the month has changed: its link's address must stay as it is
        keep = name_of("media/keep-en.mp4")
        r = month_ago()
        old = next(a for a in r["assets"] if a["name"] == keep)
        old_link = f"{old['browser_download_url']}?v={old['id']}"       # what a waiting post at Buffer was given
        code, j, text = run(SF, "run", *base, "--max-files", "1")
        printed.append(text)
        row = ((j or {}).get("rows") or [{}])[0]
        check("a remade video takes its place in the release of its old version, also in a new month",
              code == 0 and row.get("path") == "media/keep-en.mp4" and row.get("result") == "replaced"
              and row.get("release") == LAST and stored_now(LAST).get(keep) == K2, text)
        check("and no release of the new month is made for it",
              [x["tag_name"] for x in RELEASES] == ["ai-media", LAST, OTHER]
              and not any(h[1] == "POST" and h[2] == "/repos/o/r/releases" for h in HITS),
              [x["tag_name"] for x in RELEASES])
        check("its new link has the address of the old one, only the mark is new",
              str(row.get("url")).split("?")[0] == old_link.split("?")[0] and row.get("url") != old_link,
              (old_link, row.get("url")))
        try:
            with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(old_link, timeout=20) as got:
                gave = got.read()
        except OSError as e:
            gave = f"no file ({type(e).__name__} {getattr(e, 'code', '')})"
        check("so the link that went out before the remake leads to the new version", gave == K2,
              gave if isinstance(gave, str) else f"{len(gave)} bytes")
        code, j, text = run(SF, "run", *base)
        check("videos that are new in the new month go to the new month's release, which is made then",
              code == 0 and j and [(x["path"], x["result"], x["release"]) for x in j["rows"]]
              == [(p, "stored", TAG) for p in need_all[1:]]
              and sorted(stored_now(TAG)) == sorted(name_of(p) for p in need_all[1:])
              and sorted(stored_now(LAST)) == sorted(name_of(p) for p in (
                  "media/keep-en.mp4", "media/there-en.mp4", "media/stored-en.mp4")), text)
        r = month_ago()
        RELEASES.append(release(503, TAG, [asset(TAG, keep + ".hub-part", K2)]))     # left by a run that was cut off
        code, j, text = run(SF, "run", *base, "--max-files", "1")
        row = ((j or {}).get("rows") or [{}])[0]
        check("a waiting copy in another release is not taken for it: the new version goes next to the old one",
              code == 0 and row.get("result") == "replaced" and row.get("release") == LAST
              and stored_now(LAST).get(keep) == K2 and len([h for h in HITS if h[0] == "upload"]) == 1
              and not any(n.endswith(".hub-part") for t in (TAG, LAST) for n in ids(t)), text)
        r = month_ago()
        r["assets"].append(asset(LAST, keep + ".hub-part", K2))
        code, j, text = run(SF, "run", *base, "--max-files", "1")
        row = ((j or {}).get("rows") or [{}])[0]
        check("a waiting copy with the new bytes next to the old version takes its place with no second upload",
              code == 0 and row.get("result") == "replaced" and row.get("release") == LAST
              and stored_now(LAST).get(keep) == K2 and not [h for h in HITS if h[0] == "upload"]
              and not any(n.endswith(".hub-part") for n in ids(LAST)), text)

        # ---- other folders, endings, wrong words
        world()
        code, j, text = run(SF, "run", "--project", "build-it", "--work", tmp, "--folder", "kit/out")
        check("a folder below a folder works and keeps its path in the name",
              code == 0 and stored_now().get("main__kit__out__x.mp4") == Q, text)
        world()
        code, j, text = run(SF, "plan", "--project", "build-it", "--ext", ".mov", "--ext", ".MP4")
        check("--ext may be given again, and capitals do not matter",
              code == 0 and j and "media/clip.mov" in [f["path"] for f in j["need"]] and len(j["need"]) == 5, text)
        world()
        code, j, text = run(SF, "plan", "--project", "build-it", "--folder", "nope")
        check("a folder that is not on the branch fails the run",
              code == 1 and "FAILED: nope is not a folder of the branch main" in text, text)
        code, j, text = run(SF, "plan", "--project", "build-it", "--folder", "kit/notes.txt")
        check("a file is not taken for a folder",
              code == 1 and "FAILED: kit/notes.txt is not a folder of the branch main" in text, text)
        code, j, text = run(SF, "plan", "--project", "build-it", "--branch", "gone")
        check("a branch that is not there fails the run", code == 1 and "HTTP 404" in text, text)
        for words, argv in (("a project name", ("--project", "Build It")),
                            ("a folder path", ("--project", "x", "--folder", "../up")),
                            ("a file ending", ("--project", "x", "--ext", "mp4")),
                            ("--days is between", ("--project", "x", "--days", "0"))):
            code, j, text = run(SF, "plan", *argv)
            check(f"wrong words are refused before any request ({words})",
                  code == 1 and words in text and not HITS, text)
        git256 = blob(N1, "sha256")
        dest = os.path.join(tmp, "by256.bin")
        SF.fetch(git256, len(N1), dest)
        check("a repo with sha256 ids is read the same way", open(dest, "rb").read() == N1)
        os.remove(dest)
        check("the token is in nothing that was printed", TOKEN not in "".join(printed))
    server.shutdown()
    bad = RESULTS.count(False)
    print(f"\n{len(RESULTS) - bad} of {len(RESULTS)} checks passed")
    return 1 if bad or not RESULTS else 0


if __name__ == "__main__":
    sys.exit(main())
