#!/usr/bin/env python3
"""Inventory of everything stored in the repo: every branch, by folder and by kind of file, with sizes.

Reads the git trees through the GitHub API (no clone, no download), so it runs anywhere in seconds:

    python hub/storage/inventory.py                 summary table
    python hub/storage/inventory.py --json out.json full manifest: every file of every branch with size and git blob sha

The manifest is what the PC copy is checked against (same count, same sizes, same blob sha for every file).
Needs GH_TOKEN or GITHUB_TOKEN only to avoid the anonymous rate limit; the repo is public.
"""
import json
import os
import subprocess
import sys
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "Falak-Labs/test")
VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}
AUDIO = {".mp3", ".wav", ".m4a", ".ogg", ".flac", ".aac", ".opus"}
IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}
SKIP_BRANCH_PREFIXES = ("fix/", "hub/", "claude/", "dependabot/")       # code branches: same files as main


def api(path):
    """GET from the GitHub API: through gh when it is there (handles auth), else plain HTTPS."""
    try:
        out = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=300)
        if out.returncode == 0:
            return json.loads(out.stdout)
        if "HTTP 404" in out.stderr:
            raise LookupError(path)
    except (OSError, subprocess.TimeoutExpired):
        pass
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={"Accept": "application/vnd.github+json"})
    tok = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def kind(path):
    ext = os.path.splitext(path)[1].lower()
    return "video" if ext in VIDEO else "audio" if ext in AUDIO else "picture" if ext in IMAGE else "other"


def tree(sha, prefix=""):
    """Every blob under a tree: recursive call first, folder by folder if GitHub truncates the answer."""
    t = api(f"repos/{REPO}/git/trees/{sha}?recursive=1")
    if not t.get("truncated"):
        return [{"path": prefix + e["path"], "size": e.get("size", 0), "sha": e["sha"]} for e in t["tree"] if e["type"] == "blob"]
    files = []
    for e in api(f"repos/{REPO}/git/trees/{sha}")["tree"]:
        if e["type"] == "blob":
            files.append({"path": prefix + e["path"], "size": e.get("size", 0), "sha": e["sha"]})
        elif e["type"] == "tree":
            files.extend(tree(e["sha"], prefix + e["path"] + "/"))
    return files


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:,.0f} {unit}" if unit in ("B", "KB") else f"{n:,.1f} {unit}"
        n /= 1024


def main():
    info = api(f"repos/{REPO}")
    branches, page = [], 1
    while True:
        chunk = api(f"repos/{REPO}/branches?per_page=100&page={page}")
        branches += chunk
        if len(chunk) < 100:
            break
        page += 1
    manifest = {"repo": REPO, "github_size_kb": info.get("size"), "default_branch": info.get("default_branch"), "branches": {}}
    seen = {}
    for b in sorted(branches, key=lambda b: (b["name"] != info.get("default_branch"), b["name"])):
        name = b["name"]
        if name.startswith(SKIP_BRANCH_PREFIXES):
            continue
        try:
            files = tree(b["commit"]["sha"])
        except Exception:                       # an emptied branch has the empty tree, which the API answers with 404
            files = []
        manifest["branches"][name] = {"commit": b["commit"]["sha"], "files": files}
        for f in files:
            seen.setdefault(f["sha"], f["size"])
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, ensure_ascii=False, separators=(",", ":"))
    print(f"{REPO}: GitHub reports {human((info.get('size') or 0) * 1024)} for the whole repo (all history)")
    print(f"unique files across all branches today: {len(seen):,} = {human(sum(seen.values()))}\n")
    for name, b in manifest["branches"].items():
        files = b["files"]
        total = sum(f["size"] for f in files)
        by_kind = {}
        for f in files:
            k = by_kind.setdefault(kind(f["path"]), [0, 0])
            k[0] += 1
            k[1] += f["size"]
        print(f"== branch {name}: {len(files):,} files, {human(total)}")
        print("   " + " | ".join(f"{k}: {c:,} files {human(s)}" for k, (c, s) in sorted(by_kind.items(), key=lambda x: -x[1][1])))
        tops = {}
        for f in files:
            top = f["path"].split("/")[0] if "/" in f["path"] else "(root files)"
            t = tops.setdefault(top, [0, 0])
            t[0] += 1
            t[1] += f["size"]
        for top, (c, s) in sorted(tops.items(), key=lambda x: -x[1][1])[:12]:
            if s >= 5 * 1024 * 1024:
                print(f"     {top + '/':<22} {c:>6,} files  {human(s):>10}")
    return manifest


if __name__ == "__main__":
    main()
