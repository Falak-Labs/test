#!/usr/bin/env python3
"""Proves the media store on GitHub itself. Posts nothing and touches no project's files.

It stores two made-up files in a release of its own ("hub-media-selftest-<month>"), fetches them through their
public links without any sign-in, compares every byte, replaces one, runs the cleanup rules, cuts an upload off in
the middle to see that the name is not blocked afterwards, and at the end removes its own test release and tag
whatever happened before. Run by the workflow "Media store test".
"""
import datetime as dt
import hashlib
import http.client
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import media_store as ms  # noqa: E402

PROJECT = "selftest"
MONTH = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")
TAG = ms.TAG.format(project=PROJECT, month=MONTH)
RUN = os.environ.get("GITHUB_RUN_ID", "local")
PROBE_AT = (120, 240, 330, 420)   # a measurement: seconds after a replace at which a link is asked for the first time
checks = []


def check(name, ok, note=""):
    checks.append((name, bool(ok)))
    print(f"{'ok  ' if ok else 'FAIL'} {name}{': ' + note if note else ''}", flush=True)


def tool(*args):
    r = subprocess.run([sys.executable, os.path.join(HERE, "media_store.py"), *args], capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def fetch(url):
    """Download a public link with no sign-in at all; returns (sha256, bytes, final host)."""
    req = urllib.request.Request(url, headers={"User-Agent": "videos-hub-selftest/1"})
    h, n = hashlib.sha256(), 0
    with urllib.request.urlopen(req, timeout=120) as r:
        host = urllib.request.urlparse(r.geturl()).netloc
        for chunk in iter(lambda: r.read(1 << 20), b""):
            h.update(chunk)
            n += len(chunk)
    return h.hexdigest(), n, host


def cut_off_upload(rel, name, size=2 * 1024 * 1024):
    """Start an upload and drop the line in the middle, as a cancelled run would. Returns what happened, in words."""
    base = str(rel.get("upload_url") or "").split("{")[0]
    u = urllib.parse.urlparse(f"{base}?name={urllib.parse.quote(name)}")
    conn = (http.client.HTTPSConnection if u.scheme == "https" else http.client.HTTPConnection)(u.netloc, timeout=60)
    try:
        conn.putrequest("POST", f"{u.path}?{u.query}")
        for k, v in (("Authorization", f"Bearer {ms.token()}"), ("Accept", "application/vnd.github+json"),
                     ("User-Agent", "videos-hub-selftest/1"), ("Content-Type", "application/octet-stream"),
                     ("Content-Length", str(size))):
            conn.putheader(k, v)
        conn.endheaders()
        conn.send(os.urandom(size // 8))
        return "line dropped after an eighth of the file"
    except OSError as e:
        return f"the line broke by itself ({type(e).__name__})"
    finally:
        try:
            conn.sock.close()
        except (OSError, AttributeError):
            pass


def remove_test_release():
    """Only ever the release and tag of this test."""
    assert TAG.startswith("hub-media-selftest-")
    code, rel = ms.call("GET", ms.repo_api(f"releases/tags/{TAG}"))
    if code == 200:
        c, _ = ms.call("DELETE", ms.repo_api(f"releases/{rel['id']}"))
        print(f"test release removed: HTTP {c}")
    c, _ = ms.call("DELETE", ms.repo_api(f"git/refs/tags/{TAG}"))
    print(f"test tag removed: HTTP {c}")


def main():
    work = tempfile.mkdtemp(prefix="store-selftest-")
    os.makedirs(os.path.join(work, "selftest"))
    a, b = f"selftest/run{RUN}-en.mp4", f"selftest/run{RUN}-ar.mp4"
    for name, size in ((a, 3 * 1024 * 1024 + 17), (b, 64 * 1024)):
        with open(os.path.join(work, name), "wb") as f:
            f.write(os.urandom(size))
    sha = {n: ms.sha256_of(os.path.join(work, n)) for n in (a, b)}
    try:
        code, out, err = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, a, b)
        rows = json.loads(out) if out.strip().startswith("[") else []
        check("two files stored", code == 0 and [r.get("result") for r in rows] == ["stored", "stored"], err.strip()[:200])
        urls = {r["path"]: r["url"] for r in rows if r.get("url")}
        for n in (a, b):
            got, size, host = fetch(urls[n])
            check(f"public link gives the same bytes ({size:,} bytes, served by {host})", got == sha[n])
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, a)
        check("the same file again is not uploaded twice", code == 0 and '"already there"' in out)
        with open(os.path.join(work, b), "wb") as f:
            f.write(os.urandom(70 * 1024))
        old_b, sha[b] = sha[b], ms.sha256_of(os.path.join(work, b))
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, b)
        check("other bytes under the same name are refused without --replace", code == 1 and "FAILED" in out)
        probes = {k: f"{urls[b]}&probe={k}" for k in PROBE_AT}      # each is asked once now and once after the replace
        for u in probes.values():
            fetch(u)
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, "--replace", b)
        check("--replace puts the new version in place", code == 0 and '"replaced"' in out)
        replaced_at = time.time()
        code, out, _ = tool("url", "--project", PROJECT, b)
        link = out.strip()
        got, size, _host = fetch(link)
        check("the link now gives the new version", code == 0 and got == sha[b], link.split("/")[-1])
        rel = next((r for t, r in ms.releases(PROJECT) if t == TAG), {})
        names = sorted(str(x.get("name")) for x in ms.assets_of(rel))
        check("after the replace the release holds just the two files, no waiting copy",
              names == sorted(ms.asset_name("main", n) for n in (a, b)), json.dumps(names))
        # the bare link (no version mark) right after a replace: GitHub's edge may still serve the old bytes for a
        # while (first seen Dec 10 2026), which is why every link the store hands out carries the version
        fresh = fetch(link.split("?")[0])[0] == sha[b]
        print("note: right after the replace the bare link gave the " + ("new bytes" if fresh else "OLD bytes"), flush=True)
        # a link that went out before the replace (a post that waits at Buffer has it): its address is the release
        # and the name, so it leads to the new version. But GitHub remembers for some seconds what it answered for a
        # link it was asked before, mark and all. Seen on Dec 15 2026: right after the replace that link gave
        # nothing (HTTP 404) in one run and the old bytes in the next, and the new bytes 20 seconds later.
        check("the link that went out before the replace and the new one differ only in their mark",
              urls[b].split("?")[0] == link.split("?")[0] and urls[b] != link, link.split("/")[-1])

        def old_link():
            try:
                return fetch(urls[b])[0]
            except OSError as e:
                return f"nothing (HTTP {getattr(e, 'code', '?')})"

        def in_words(g):
            return "the new bytes" if g == sha[b] else "the OLD bytes" if g == old_b else g

        def ask(u):
            try:
                return in_words(fetch(u)[0])
            except OSError as e:
                return f"nothing (HTTP {getattr(e, 'code', '?')})"

        left = dict(probes)
        while left:
            now = int(time.time() - replaced_at)
            line = f"measure: +{now} s: the link asked all along gives {in_words(old_link())}"
            for k in sorted(left):
                if now >= k:
                    line += f"; the link asked once before and now for the first time since (+{k}) gives {ask(left.pop(k))}"
            print(line, flush=True)
            if left:
                time.sleep(15)
        code, out, _ = tool("list", "--project", PROJECT, "--json")
        listed = json.loads(out)
        check("list shows both files with GitHub's sha256", code == 0 and
              {r["path"]: r["sha256"] for r in listed} == sha, json.dumps([r["path"] for r in listed]))
        rel = next((r for t, r in ms.releases(PROJECT) if t == TAG), {})
        check("the release is a prerelease whose tag sits on the small hub-status branch",
              rel.get("prerelease") is True and rel.get("target_commitish") == ms.TARGET, str(rel.get("target_commitish")))
        # cleanup: the receipt holds only the first file, the project lists both as posted
        receipt, done = os.path.join(work, "receipt.json"), os.path.join(work, "done.txt")
        json.dump({"files": [{"release": r["release"], "name": r["name"], "sha256": r["sha256"]}
                             for r in listed if r["path"] == a]}, open(receipt, "w"))
        open(done, "w").write(a + "\n" + b + "\n")
        code, out, _ = tool("cleanup", "--project", PROJECT, "--receipts", receipt, "--done", done)
        check("young files are kept (3 days by default)", code == 0 and json.loads(out)["would_remove"] == [])
        code, out, _ = tool("cleanup", "--project", PROJECT, "--receipts", receipt, "--done", done, "--min-age-days", "0")
        check("dry run names only the file the computer holds", [g["path"] for g in json.loads(out)["would_remove"]] == [a])
        code, out, _ = tool("list", "--project", PROJECT, "--json")
        check("a dry run removes nothing", len(json.loads(out)) == 2)
        code, out, _ = tool("cleanup", "--project", PROJECT, "--receipts", receipt, "--done", done,
                            "--min-age-days", "0", "--apply")
        check("--apply removes exactly that file", [g["path"] for g in json.loads(out)["removed"]] == [a])
        code, out, _ = tool("list", "--project", PROJECT, "--json")
        check("the other file is still stored", [r["path"] for r in json.loads(out)] == [b])
        # an upload that is cut off in the middle (a cancelled run) must not block the name for the next run
        c = f"selftest/run{RUN}-cut.mp4"
        with open(os.path.join(work, c), "wb") as f:
            f.write(os.urandom(300 * 1024))
        how = cut_off_upload(rel, ms.asset_name("main", c))
        time.sleep(5)
        left = [x for x in ms.assets_of(rel) if x.get("name") == ms.asset_name("main", c)]
        print(f"note: {how}; GitHub then lists {len(left)} file(s) under the name"
              + (f", state {[x.get('state') for x in left]}, {[x.get('size') for x in left]} bytes" if left else ""), flush=True)
        code, out, err = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, c)
        got = [x for x in ms.assets_of(rel) if x.get("name") == ms.asset_name("main", c)]
        check("after a cut-off upload the next put stores the file whole",
              code == 0 and '"stored"' in out and len(got) == 1 and got[0].get("state") == "uploaded"
              and ms.digest(got[0]) == ms.sha256_of(os.path.join(work, c)), "" if code == 0 else (err or out).strip()[:200])
        # the usual case: a link went out, nobody asked it for a while, then the video is remade
        d = f"selftest/run{RUN}-remade.mp4"
        with open(os.path.join(work, d), "wb") as f:
            f.write(os.urandom(48 * 1024))
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, d)
        d_old = (json.loads(out)[0].get("url") or "") if code == 0 else ""
        with open(os.path.join(work, d), "wb") as f:
            f.write(os.urandom(52 * 1024))
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, "--replace", d)
        d_new = (json.loads(out)[0].get("url") or "") if code == 0 else ""
        try:
            got_d = fetch(d_old)[0] if d_old else "no link"
        except OSError as e:
            got_d = f"nothing (HTTP {getattr(e, 'code', '?')})"
        check("a link that went out before a replace and was never asked gives the new version at once",
              d_old and d_new and d_old != d_new and got_d == ms.sha256_of(os.path.join(work, d)),
              "" if got_d == ms.sha256_of(os.path.join(work, d)) else got_d[:40])
    finally:
        remove_test_release()
    bad = [n for n, ok in checks if not ok]
    print(f"\n{len(checks) - len(bad)} of {len(checks)} checks passed")
    return 1 if bad or not checks else 0


if __name__ == "__main__":
    sys.exit(main())
