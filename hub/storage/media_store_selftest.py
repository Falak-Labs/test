#!/usr/bin/env python3
"""Proves the media store on GitHub itself. Posts nothing and touches no project's files.

It stores two made-up files in a release of its own ("hub-media-selftest-<month>"), fetches them through their
public links without any sign-in, compares every byte, replaces one, runs the cleanup rules, and at the end removes
its own test release and tag whatever happened before. Run by the workflow "Media store test".
"""
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import media_store as ms  # noqa: E402

PROJECT = "selftest"
MONTH = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")
TAG = ms.TAG.format(project=PROJECT, month=MONTH)
RUN = os.environ.get("GITHUB_RUN_ID", "local")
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
        sha[b] = ms.sha256_of(os.path.join(work, b))
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, b)
        check("other bytes under the same name are refused without --replace", code == 1 and "FAILED" in out)
        code, out, _ = tool("put", "--project", PROJECT, "--month", MONTH, "--root", work, "--replace", b)
        check("--replace puts the new version in place", code == 0 and '"replaced"' in out)
        code, out, _ = tool("url", "--project", PROJECT, b)
        link = out.strip()
        got, size, _host = fetch(link)
        check("the link now gives the new version", code == 0 and got == sha[b], link.split("/")[-1])
        # how the bare link (no version mark) behaves right after a replace: GitHub's edge may serve the old bytes
        bare = link.split("?")[0]
        start = time.time()
        while True:
            fresh = fetch(bare)[0] == sha[b]
            waited = int(time.time() - start)
            if fresh or waited > 420:
                break
            time.sleep(20)
        print(f"note: the bare link gave the new bytes after {waited} s" if fresh else
              f"note: the bare link still gave OLD bytes after {waited} s", flush=True)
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
    finally:
        remove_test_release()
    bad = [n for n, ok in checks if not ok]
    print(f"\n{len(checks) - len(bad)} of {len(checks)} checks passed")
    return 1 if bad or not checks else 0


if __name__ == "__main__":
    sys.exit(main())
