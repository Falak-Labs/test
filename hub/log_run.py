#!/usr/bin/env python3
"""Append one line to projects/<project>/state/runs.jsonl. Every worker ends its run with this (runbook rule).

    python hub/log_run.py <project> <job> ok|failed "what happened" [link ...]

The dashboard shows the last runs of each project and warns about a missed or failed round.
Never pass a secret: the line is committed to a public repo.
"""
import datetime as dt
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv):
    if len(argv) < 4 or argv[2] not in ("ok", "failed", "skipped"):
        sys.exit(__doc__)
    project, job, result, what, *links = argv
    if not os.path.isfile(os.path.join(ROOT, "projects", project, "project.yml")):
        sys.exit(f"unknown project {project}: see projects.yml")
    row = {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
           "job": job, "result": result, "what": what[:300], "links": links}
    path = os.path.join(ROOT, "projects", project, "state", "runs.jsonl")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(json.dumps(row, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
