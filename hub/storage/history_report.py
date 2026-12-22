#!/usr/bin/env python3
"""What the repo's history weighs, and what it would weigh without media. It only reads; nothing is changed.

usage:  python3 history_report.py /path/to/_backup/test-full.git [--out DIR]

Every object that any branch or tag can still reach is listed once, with its size as it sits compressed in the
backup (that is what GitHub stores and what a clone downloads). Files are sorted into media (video, audio,
pictures: the same list pc_sync.py uses) and everything else. A file is "live" when a branch still holds it today;
the others exist only in old history. The last block is the estimate for the history shrink: what is left when media
leaves the history, with and without the small pictures and sounds a render needs.

Writes history-report.txt and history-report.json into DIR (default: the current folder). Python 3.8+, git only.
"""
import argparse
import collections
import json
import os
import subprocess
import sys
import time

try:                                             # one list of media types for the copy tool and this report
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pc_sync import MEDIA
except Exception:                                # the report still works when it is run on its own
    MEDIA = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v", ".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac",
             ".opus", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tiff", ".psd", ".heic", ".avif"}

SMALL = 200 * 1024                               # media under this size could stay in git (fonts are not media)


def git(repo, *args, stdin=None):
    p = subprocess.run(["git", "-C", repo, *args], input=stdin, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit(f"git {' '.join(args[:3])} failed: {p.stderr.decode('utf-8', 'replace').strip()[-300:]}")
    return p.stdout


def human(n):
    n = float(n)
    for unit in ("bytes", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit in ("bytes", "KB") else f"{n:.1f} {unit}" if unit == "MB" else f"{n:.2f} {unit}"
        n /= 1024


def is_media(path):
    return os.path.splitext(path)[1].lower() in MEDIA


def refs(repo):
    out = {}
    for line in git(repo, "for-each-ref", "--format=%(refname) %(objectname)").decode().splitlines():
        ref, sha = line.split(" ", 1)
        for prefix in ("refs/heads/", "refs/remotes/origin/"):
            if ref.startswith(prefix) and not ref.endswith("/HEAD"):
                out[ref[len(prefix):]] = sha
    return out


def live_blobs(repo, branches):
    """{blob id: (branch, path)} for every file some branch holds today; {branch: {"media": [n, raw], "other": ...}}."""
    live, per = {}, {}
    for name, sha in sorted(branches.items()):
        n = {"media": [0, 0], "other": [0, 0]}
        for rec in git(repo, "ls-tree", "-r", "-l", "-z", sha).split(b"\0"):
            if not rec:
                continue
            meta, path = rec.split(b"\t", 1)
            mode, kind, blob, size = meta.split()
            if kind != b"blob":
                continue
            path = path.decode("utf-8", "replace")
            k = "media" if is_media(path) else "other"
            n[k][0] += 1
            n[k][1] += int(size) if size != b"-" else 0
            live.setdefault(blob.decode(), (name, path))
        per[name] = n
    return live, per


def main():
    ap = argparse.ArgumentParser(description="Sizes of the repo history, media against the rest. Read only.")
    ap.add_argument("repo")
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    t0 = time.time()

    branches = refs(repo)
    live, per_branch = live_blobs(repo, branches)

    # every reachable object once, with the first path it was seen at
    listing = git(repo, "rev-list", "--objects", "--all")
    paths = {}
    for line in listing.split(b"\n"):
        if line:
            sha, _, path = line.partition(b" ")
            paths[sha.decode()] = path.decode("utf-8", "replace")
    check = git(repo, "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize) %(objectsize:disk)",
                stdin=("\n".join(paths) + "\n").encode())

    groups = collections.defaultdict(lambda: [0, 0, 0])              # name -> [objects, raw bytes, stored bytes]
    by_folder = collections.defaultdict(lambda: [0, 0, 0])           # top folder of media -> same
    small_live = [0, 0, 0]                                            # live media under SMALL
    biggest = []
    for line in check.decode().splitlines():
        sha, kind, raw, disk = line.split()
        raw, disk = int(raw), int(disk)
        if kind != "blob":
            name = kind + "s"
        else:
            path = paths.get(sha, "")
            where = "live" if sha in live else "history-only"
            if sha in live:
                path = live[sha][1]
            name = ("media, " if is_media(path) else "other files, ") + where
            if is_media(path):
                top = path.split("/", 1)[0] if "/" in path else "(top folder)"
                f = by_folder[top]
                f[0] += 1; f[1] += raw; f[2] += disk
                if sha in live and raw < SMALL:
                    small_live[0] += 1; small_live[1] += raw; small_live[2] += disk
                biggest.append((disk, raw, where, path))
        g = groups[name]
        g[0] += 1; g[1] += raw; g[2] += disk
    biggest.sort(reverse=True)

    pack = {}
    for line in git(repo, "count-objects", "-v").decode().splitlines():
        k, _, v = line.partition(": ")
        pack[k] = int(v) if v.strip().isdigit() else v
    stored_total = sum(g[2] for g in groups.values())
    media_total = sum(g[2] for n, g in groups.items() if n.startswith("media"))
    rest = stored_total - media_total
    result = {
        "repo": repo, "made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "branches": len(branches), "commits": groups["commits"][0],
        "pack_kb": pack.get("size-pack"), "loose_kb": pack.get("size"), "garbage_kb": pack.get("size-garbage"),
        "groups": {n: {"objects": g[0], "raw": g[1], "stored": g[2]} for n, g in sorted(groups.items())},
        "stored_total": stored_total, "media_stored": media_total,
        "after_shrink_no_media": rest, "after_shrink_keeping_small_live_media": rest + small_live[2],
        "small_live_media": {"under_bytes": SMALL, "objects": small_live[0], "raw": small_live[1], "stored": small_live[2]},
        "media_by_top_folder": {k: {"objects": v[0], "raw": v[1], "stored": v[2]}
                                for k, v in sorted(by_folder.items(), key=lambda kv: -kv[1][2])},
        "per_branch_today": {b: {"media_files": n["media"][0], "media_raw": n["media"][1],
                                 "other_files": n["other"][0], "other_raw": n["other"][1]}
                             for b, n in per_branch.items()},
        "biggest_media": [{"stored": d, "raw": r, "where": w, "path": p} for d, r, w, p in biggest[:40]],
        "seconds": round(time.time() - t0, 1),
    }

    lines = [f"History report for {repo}", f"made {result['made']} (read only, nothing was changed)", "",
             f"{len(branches)} branches, {result['commits']:,} commits, {len(paths):,} objects",
             f"stored on disk by git: {human((pack.get('size-pack') or 0) * 1024)} in packs"
             + (f", {human((pack.get('size') or 0) * 1024)} loose" if pack.get("size") else ""), "",
             f"{'what':<28}{'objects':>10}{'stored':>12}{'unpacked':>12}"]
    for n, g in sorted(groups.items(), key=lambda kv: -kv[1][2]):
        lines.append(f"{n:<28}{g[0]:>10,}{human(g[2]):>12}{human(g[1]):>12}")
    lines += [f"{'all reachable objects':<28}{len(paths):>10,}{human(stored_total):>12}", "",
              "Media by top folder (stored size, all history):"]
    for k, v in list(result["media_by_top_folder"].items())[:25]:
        lines.append(f"  {k:<26}{v['objects']:>10,}{human(v['stored']):>12}")
    lines += ["", "Branches today (files a clone checks out):"]
    for b, n in sorted(per_branch.items(), key=lambda kv: -(kv[1]["media"][1] + kv[1]["other"][1])):
        lines.append(f"  {b:<26} media {n['media'][0]:>6,} files {human(n['media'][1]):>10}   "
                     f"other {n['other'][0]:>6,} files {human(n['other'][1]):>10}")
    lines += ["", "Biggest media files in history (stored size):"]
    for d, r, w, p in biggest[:25]:
        lines.append(f"  {human(d):>10}  {w:<12}  {p}")
    lines += ["", "If media leaves the history:",
              f"  today                                   {human(stored_total)}",
              f"  media of all kinds, all history         {human(media_total)}",
              f"  left with no media at all               {human(rest)}",
              f"  left when live media under {SMALL // 1024} KB stays     {human(rest + small_live[2])}"
              f"   ({small_live[0]:,} small files, {human(small_live[2])})",
              "  These are estimates: a rewritten history is packed again, so the real number moves a little.", ""]
    text = "\n".join(lines)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "history-report.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(os.path.join(a.out, "history-report.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    print(text)


if __name__ == "__main__":
    main()
