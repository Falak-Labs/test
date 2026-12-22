#!/usr/bin/env python3
"""The hub's clock: starts the workflows listed in hub/clock.json when they are due.

Why: GitHub's own timer ("schedule") is not dependable in this repo. On Dec 8-9 2026 a job that asked for a run every
10 minutes got 3 to 4 runs a day. So one run of the workflow "Hub clock" stays on, looks at the table once a minute,
starts what is due with workflow_dispatch, and after about 5.5 hours hands over to a fresh run of itself (GitHub ends
any job after 6 hours).

Rules:
- A job started by the clock must be safe to start twice (the clock may repeat a start around a handover).
- The table is read from main every 5 minutes, so a change there needs no restart.
- Stop: set "enabled": false in hub/clock.json on main (the run ends within 5 minutes and starts no new one), or
  cancel the run. Start: run the workflow "Hub clock" once (Actions page, or the hub does it).
- Only the run's own GitHub token is used (permission "actions: write"). It is never printed. No other secret.

Python standard library only, so the run starts in seconds.
"""
import base64
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "")
TOKEN = os.environ.get("GH_TOKEN", "")
RUN_ID = os.environ.get("GITHUB_RUN_ID", "")
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")
SELF = "hub-clock.yml"
TABLE = "hub/clock.json"
LIFE_MINUTES = int(os.environ.get("CLOCK_LIFE_MINUTES", "330"))
HANDOVER = os.environ.get("CLOCK_HANDOVER", "").strip()   # unix time of the last look of the run before this one
DRY = os.environ.get("CLOCK_DRY_RUN", "") == "1"          # tests: say what would start, start nothing
TICK = int(os.environ.get("CLOCK_TICK_SECONDS", "60"))    # tests only; the clock looks once a minute


def now():
    return dt.datetime.now(dt.timezone.utc)


def say(text):
    print(f"{now():%Y-%m-%d %H:%M:%S}Z  {text}", flush=True)


def api(method, path, body=None, tries=4):
    """One GitHub API call. Returns (status, parsed JSON or None). Network trouble is retried, then reported as 0."""
    data = json.dumps(body).encode() if body is not None else None
    last = 0
    for n in range(tries):
        req = urllib.request.Request(f"{API}/repos/{REPO}/{path}", data=data, method=method, headers={
            "Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "videos-hub-clock/1"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
                return r.status, (json.loads(raw) if raw else None)
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code < 500 and e.code not in (403, 429):
                return e.code, None
        except Exception:
            last = 0
        time.sleep(5 * (n + 1))
    return last, None


def read_table():
    """hub/clock.json from main, or None when it cannot be read (the caller keeps the last good one)."""
    code, j = api("GET", f"contents/{TABLE}?ref=main")
    if code != 200 or not isinstance(j, dict) or "content" not in j:
        say(f"table not read (HTTP {code}); keeping the last one")
        return None
    try:
        t = json.loads(base64.b64decode(j["content"]).decode("utf-8"))
    except Exception as e:
        say(f"table is not valid JSON ({type(e).__name__}); keeping the last one")
        return None
    return check_table(t)


def check_table(t):
    """Keep only well-formed jobs, so a typing mistake in the table can stop one job but never the clock."""
    jobs = []
    for j in t.get("jobs") or []:
        try:
            wf, every = str(j["workflow"]), int(j["every_minutes"])
            at = int(j.get("at_minute", 0))
        except (KeyError, TypeError, ValueError):
            say(f"skipped a job that is not well formed: {json.dumps(j)[:120]}")
            continue
        if not wf.endswith((".yml", ".yaml")) or "/" in wf or wf == SELF or not 5 <= every <= 1440:
            say(f"skipped job {j.get('name') or wf}: needs a workflow file name and every_minutes from 5 to 1440")
            continue
        if j.get("enabled", True) is False:
            continue
        inputs = j.get("inputs") if isinstance(j.get("inputs"), dict) else {}
        jobs.append({"name": str(j.get("name") or wf), "workflow": wf, "every": every, "at": at,
                     "ref": str(j.get("ref") or "main"), "inputs": {str(k): str(v) for k, v in inputs.items()}})
    return {"enabled": t.get("enabled", True) is not False, "jobs": jobs}


def slot(job, t):
    """Number of the job's current time slot. A new number means the job is due again."""
    return (int(t.timestamp() // 60) - job["at"]) // job["every"]


def start(job):
    if DRY:
        say(f"would start {job['name']} ({job['workflow']})")
        return True
    body = {"ref": job["ref"]}
    if job["inputs"]:
        body["inputs"] = job["inputs"]
    code, _ = api("POST", f"actions/workflows/{job['workflow']}/dispatches", body)
    say(f"started {job['name']} ({job['workflow']})" if code == 204 else
        f"COULD NOT start {job['name']} ({job['workflow']}): HTTP {code}")
    return code == 204


def another_clock_waits():
    """True when a newer clock run is already waiting for this one to end (GitHub's timer started it)."""
    code, j = api("GET", f"actions/workflows/{SELF}/runs?per_page=20")
    if code != 200 or not j:
        return False
    return any(str(r.get("id")) != RUN_ID and r.get("status") in ("queued", "pending", "waiting", "requested")
               for r in j.get("workflow_runs", []))


def hand_over(last_look):
    if DRY:
        say("would hand over to a new clock run")
        return
    if another_clock_waits():
        say("a clock run is already waiting; it takes over")
        return
    for n in range(10):                                  # a clock that is not handed over stops: try for ~10 minutes
        code, _ = api("POST", f"actions/workflows/{SELF}/dispatches",
                      {"ref": "main", "inputs": {"handover": str(int(last_look.timestamp()))}})
        if code == 204:
            say("handed over to a new clock run")
            return
        say(f"handover not accepted (HTTP {code}), trying again")
        time.sleep(60)
    say("HANDOVER FAILED: the clock stops here. GitHub's own timer starts it again within hours, or start it by hand.")
    sys.exit(1)


def main():
    if not REPO or (not TOKEN and not DRY):
        sys.exit("GITHUB_REPOSITORY and GH_TOKEN are needed")
    born = now()
    table = read_table() or {"enabled": True, "jobs": []}
    read_at = now()
    # After a handover the run before this one served every slot up to its last look, so only what became due since
    # then is started (a new run can take minutes to begin). On a fresh start (by hand or by GitHub's timer) nothing
    # was served, so every job is started once right away.
    before = None
    if HANDOVER.isdigit() and 0 <= born.timestamp() - int(HANDOVER) <= 6 * 3600:
        before = dt.datetime.fromtimestamp(int(HANDOVER), dt.timezone.utc)
    done = {j["workflow"]: slot(j, before) for j in table["jobs"]} if before else {}
    fails = {}
    say(f"clock on ({f'handover, last look {before:%H:%M:%S}Z' if before else 'fresh start'}), "
        f"{len(table['jobs'])} job(s), hands over after {LIFE_MINUTES} min")
    while True:
        t = now()
        if (t - read_at).total_seconds() >= 5 * TICK:
            table, read_at = (read_table() or table), t
        if not table["enabled"]:
            say('"enabled" is false in the table: the clock stops and starts no new run')
            return
        for j in table["jobs"]:
            wf, s = j["workflow"], slot(j, t)
            if done.get(wf) == s:
                continue
            if start(j):
                done[wf] = s
                continue
            n = fails[wf][1] + 1 if fails.get(wf, (None, 0))[0] == s else 1
            fails[wf] = (s, n)
            if n >= 3:                                   # tried in three minutes: leave this slot, try the next one
                say(f"giving up on {j['name']} until its next time")
                done[wf] = s
        if (now() - born).total_seconds() >= LIFE_MINUTES * 60:
            hand_over(t)
            return
        time.sleep(TICK - time.time() % TICK + min(5, TICK / 4))   # wake 5 seconds into each minute


if __name__ == "__main__":
    main()
