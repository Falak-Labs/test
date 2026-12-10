#!/usr/bin/env python3
"""Build status/dashboard.json: every project, every account, in one file. No model, no secrets needed.

Reads projects.yml and each projects/<name>/project.yml, then each project's existing queue and state files (through
small adapters, so nothing has to move), YouTube's public channel feeds (latest uploads and their views), the last run
of every workflow the projects use, the ElevenLabs budget and usage log, and each project's state/runs.jsonl.

    python hub/build_status.py            write status/dashboard.json
    python hub/build_status.py --print    also print a short summary

Runs in GitHub Actions every 30 minutes (.github/workflows/hub-status.yml). The dashboard page reads the JSON from
GitHub Pages / raw.githubusercontent.com, so "live" means up to about 30 minutes old.
"""
import datetime as dt
import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "status", "dashboard.json")
NOW = dt.datetime.now(dt.timezone.utc)
REPO = os.environ.get("GITHUB_REPOSITORY", "Falak-Labs/test")
PLATFORMS = ("youtube", "instagram", "tiktok")
SENT = {"sent", "published"}
WAITING = {"scheduled", "publishing", "pending", "queued"}


# ---------------------------------------------------------------- helpers

def load_yaml(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def load_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def parse_time(v):
    """ISO time (with Z, offset or none = UTC) -> aware datetime, or None."""
    if not v:
        return None
    if isinstance(v, dt.datetime):
        return v if v.tzinfo else v.replace(tzinfo=dt.timezone.utc)
    if isinstance(v, dt.date):
        return dt.datetime.combine(v, dt.time(0), dt.timezone.utc)
    s = str(v).strip().replace("Z", "+00:00")
    if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d\+00:00", s):
        s = s.replace("+00:00", ":00+00:00")
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def iso(t):
    return t.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z") if t else None


def http_get(url, headers=None, timeout=20):
    try:
        import requests
        r = requests.get(url, headers=headers or {}, timeout=timeout)
        return r.status_code, r.text
    except Exception as e:                       # network is best effort: the dashboard still builds without it
        return 0, str(e)[:200]


# ---------------------------------------------------------------- per-post events from state and queue files

def events_from_state(src):
    """Yield (slug, lang, platform, event) from state files. event = {status, at, link, error}."""
    fmt = src.get("format")
    for path in sorted(glob.glob(os.path.join(ROOT, src["glob"]))):
        slug = os.path.splitext(os.path.basename(path))[0]
        j = load_json(path)
        if fmt == "targets-json":
            for key, t in (j.get("targets") or {}).items():
                if "." not in key or not isinstance(t, dict):
                    continue
                lang, platform = key.split(".", 1)
                status = t.get("status") or ("error" if t.get("error") or t.get("lastError") else
                                             "publishing" if t.get("container") else "")
                when = t.get("sentAt") or t.get("planned") or t.get("dueAt") or t.get("at") or t.get("triedAt") \
                    or t.get("created")
                yield slug, lang, platform, {
                    "status": status, "at": parse_time(when), "link": t.get("link"),
                    "error": t.get("error") or t.get("lastError"), "via": t.get("via") or "buffer",
                    "tried": parse_time(t.get("triedAt") or t.get("at") or t.get("created"))}
        elif fmt == "lang-json":                 # scary/ig_state: {lang: {container, media_id, link, published, error}}
            for lang, t in j.items():
                if not isinstance(t, dict):
                    continue
                status = "sent" if t.get("published") else "error" if t.get("error") else "publishing"
                yield slug, lang, src.get("platform", "instagram"), {
                    "status": status, "at": parse_time(t.get("published")), "link": t.get("link"),
                    "error": t.get("error"), "via": "meta-api", "tried": None}


def queue_items(src, langs):
    """Yield (slug, lang, platform, at, held) for every queued post."""
    fmt = src.get("format")
    for path in sorted(glob.glob(os.path.join(ROOT, src["glob"]))):
        slug = os.path.splitext(os.path.basename(path))[0]
        if fmt == "posts-yml":
            try:
                ep = load_yaml(path)
            except yaml.YAMLError:
                continue
            hold = set(ep.get("hold") or [])
            for lang in langs:
                d = ep.get(lang)
                if not isinstance(d, dict):
                    continue
                at = d.get("at")
                for platform in PLATFORMS:
                    t = at.get(platform) or at.get("default") if isinstance(at, dict) else at
                    t = parse_time(t) or parse_time(ep.get("date"))
                    yield slug, lang, platform, t, f"{lang}.{platform}" in hold or platform in hold
        elif fmt in ("json-queue", "hub-queue"):
            j = load_yaml(path) if path.endswith((".yml", ".yaml")) else load_json(path)
            slug = j.get("slug") or j.get("id") or slug
            for lang in langs:
                d = j.get(lang)
                if not isinstance(d, dict):
                    continue
                at = d.get("at")
                for platform in d.get("platforms") or ("instagram", "tiktok"):
                    t = at.get(platform) if isinstance(at, dict) else at
                    yield slug, lang, platform, parse_time(t), platform in (d.get("hold") or [])


# ---------------------------------------------------------------- YouTube public data (no sign-in, no key)

def youtube_feed(channel_id):
    """Latest uploads from YouTube's public feed: [{title, link, published, views}]. Empty if unreachable."""
    code, text = http_get(f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}")
    if code != 200:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/",
          "yt": "http://www.youtube.com/xml/schemas/2015"}
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        return None
    out = []
    for e in root.findall("a:entry", ns):
        stats = e.find("m:group/m:community/m:statistics", ns)
        link = e.find("a:link", ns)
        out.append({"title": (e.findtext("a:title", "", ns) or "").strip(),
                    "link": link.get("href") if link is not None else None,
                    "published": e.findtext("a:published", None, ns),
                    "views": int(stats.get("views")) if stats is not None and stats.get("views") else None})
    return out


def youtube_subscribers(channel_id):
    """Subscriber count text from the public channel page (best effort; YouTube may change the page)."""
    code, text = http_get(f"https://www.youtube.com/channel/{channel_id}",
                          headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en;q=0.9"})
    if code != 200:
        return None
    m = re.search(r'"subscriberCountText":\{[^}]*?"simpleText":"([^"]+)"', text) or \
        re.search(r'"content":"([0-9.,KMB]+ subscribers?)"', text)
    return m.group(1) if m else None


# ---------------------------------------------------------------- workflows (GitHub Actions)

def workflow_runs(names):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    hdr = {"Accept": "application/vnd.github+json"}
    if token:
        hdr["Authorization"] = f"Bearer {token}"
    out = {}
    for wf in names:
        code, text = http_get(f"https://api.github.com/repos/{REPO}/actions/workflows/{wf}/runs?per_page=5"
                              "&exclude_pull_requests=true", headers=hdr)
        if code != 200:
            out[wf] = {"error": f"HTTP {code}"}
            continue
        runs = [r for r in json.loads(text).get("workflow_runs", []) if r.get("status") == "completed"]
        if not runs:
            out[wf] = {"last": None}
            continue
        r = runs[0]
        out[wf] = {"last": r.get("updated_at"), "conclusion": r.get("conclusion"), "url": r.get("html_url"),
                   "event": r.get("event"), "failures_of_last5": sum(x.get("conclusion") == "failure" for x in runs)}
    return out


# ---------------------------------------------------------------- budgets

def elevenlabs():
    b = load_yaml(os.path.join(ROOT, "budgets", "elevenlabs.yml"))
    used_today, last = {}, None
    log = os.path.join(ROOT, "budgets", "elevenlabs-usage.jsonl")
    if os.path.exists(log):
        for line in open(log, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            t = parse_time(r.get("at"))
            if t and t.date() == NOW.date():
                used_today[r.get("project", "?")] = used_today.get(r.get("project", "?"), 0) + int(r.get("chars", 0))
            if r.get("left") is not None:
                last = r
    return {"plan": b.get("plan"), "monthly": b.get("monthly_characters"), "reset_day": b.get("reset_day"),
            "allowance_per_day": b.get("projects", {}), "used_today": used_today,
            "left": last.get("left") if last else None, "left_at": last.get("at") if last else None,
            "warn_below_month": b.get("warn_below_month")}


def buffer_quota():
    q = load_json(os.path.join(ROOT, "state", "buffer-quota.json"))
    return q or None


# ---------------------------------------------------------------- one project

def runs_log(name, limit=20):
    path = os.path.join(ROOT, "projects", name, "state", "runs.jsonl")
    if not os.path.exists(path):
        return []
    rows = []
    for line in open(path, encoding="utf-8"):
        try:
            rows.append(json.loads(line))
        except ValueError:
            pass
    return rows[-limit:]


def build_project(entry, online=True):
    name = entry["name"]
    pfile = os.path.join(ROOT, "projects", name, "project.yml")
    p = load_yaml(pfile) if os.path.exists(pfile) else {}
    langs = list((p.get("langs") or {}).keys())
    accounts = {}
    for a in p.get("accounts") or []:
        key = f"{a['lang']}.{a['platform']}"
        accounts[key] = {"lang": a["lang"], "platform": a["platform"], "handle": a.get("handle"),
                         "id": a.get("id"), "last_post": None, "next_post": None, "posted_24h": 0,
                         "failed_24h": 0, "last_error": None, "waiting": 0}
    src = p.get("sources") or {}
    states = src.get("state") or []
    states = states if isinstance(states, list) else [states]
    seen = {}                                     # (slug, lang, platform) -> status, to avoid queue double counting
    for s in states:
        for slug, lang, platform, ev in events_from_state(s):
            acc = accounts.get(f"{lang}.{platform}")
            if acc is None:
                continue
            prev = seen.get((slug, lang, platform))
            if prev in SENT:
                continue
            seen[(slug, lang, platform)] = ev["status"]
            t = ev["at"]
            if ev["status"] in SENT and t:
                if not acc["last_post"] or t > parse_time(acc["last_post"]["at"]):
                    acc["last_post"] = {"slug": slug, "at": iso(t), "link": ev["link"], "via": ev["via"]}
                if NOW - t <= dt.timedelta(hours=24):
                    acc["posted_24h"] += 1
            elif ev["status"] in WAITING and t and t <= NOW - dt.timedelta(hours=2):
                # handed to Buffer for a time that has passed, but no run has written back "sent" yet
                lu = acc.get("last_unconfirmed")
                if not lu or t > parse_time(lu["at"]):
                    acc["last_unconfirmed"] = {"slug": slug, "at": iso(t), "via": ev["via"]}
            elif ev["status"] in WAITING and t:
                acc["waiting"] += 1
                if not acc["next_post"] or t < parse_time(acc["next_post"]["at"]):
                    acc["next_post"] = {"slug": slug, "at": iso(t), "via": ev["via"]}
            elif ev["status"] == "error":
                tt = ev["tried"] or t
                if tt and NOW - tt <= dt.timedelta(hours=24):
                    acc["failed_24h"] += 1
                    acc["last_error"] = {"slug": slug, "at": iso(tt), "error": (ev["error"] or "")[:200]}
    ledger = src.get("youtube_ledger")
    if ledger:                                    # Build-It's own record of Studio uploads
        by_name = {(v or {}).get("account_name", "").lower(): k for k, v in (p.get("langs") or {}).items()}
        for u in load_json(os.path.join(ROOT, ledger)).get("uploads", []):
            lang = by_name.get(str(u.get("channel", "")).lower())
            acc = accounts.get(f"{lang}.youtube")
            t = parse_time(u.get("at"))
            if not acc or not t:
                continue
            if not acc["last_post"] or t > parse_time(acc["last_post"]["at"]):
                acc["last_post"] = {"slug": u.get("key"), "at": iso(t), "link": f"https://youtu.be/{u.get('id')}",
                                    "via": "studio"}
            if NOW - t <= dt.timedelta(hours=24):
                acc["posted_24h"] += 1
    q = src.get("queue")
    if q:
        for slug, lang, platform, t, held in queue_items(q, langs):
            acc = accounts.get(f"{lang}.{platform}")
            if acc is None or held or not t or t < NOW - dt.timedelta(hours=2):
                continue
            if seen.get((slug, lang, platform)) in SENT | WAITING:
                continue
            acc["waiting"] += 1
            if not acc["next_post"] or t < parse_time(acc["next_post"]["at"]):
                acc["next_post"] = {"slug": slug, "at": iso(t), "via": "queue"}
    # YouTube: public feed of each channel (covers Studio uploads that no state file records)
    if online:
        for acc in accounts.values():
            if acc["platform"] != "youtube" or not acc.get("id"):
                continue
            feed = youtube_feed(acc["id"])
            if feed is None:
                acc["youtube_feed"] = "unreachable"
                continue
            if feed:
                top = feed[0]
                acc["last_post"] = {"slug": top["title"], "at": top["published"], "link": top["link"], "via": "youtube"}
                acc["posted_24h"] = sum(1 for v in feed if (t := parse_time(v["published"])) and NOW - t <= dt.timedelta(hours=24))
                acc["recent_views"] = sum(v["views"] or 0 for v in feed)
                acc["recent_videos"] = len(feed)
                best = max(feed, key=lambda v: v["views"] or 0)
                acc["best_recent"] = {"title": best["title"], "link": best["link"], "views": best["views"]}
            acc["subscribers"] = youtube_subscribers(acc["id"])
    return {
        "name": name, "title": p.get("title") or entry.get("title"), "enabled": entry.get("enabled", True),
        "series": p.get("series"), "daily_output": p.get("daily_output"), "youtube_slot": p.get("youtube_slot"),
        "routines": p.get("routines") or [], "workflows": p.get("workflows") or [],
        "elevenlabs_per_day": (p.get("budget") or {}).get("elevenlabs_per_day"),
        "accounts": list(accounts.values()), "runs": runs_log(name),
    }


# ---------------------------------------------------------------- warnings

def warnings(projects, wf, budget):
    out = []
    for p in projects:
        if not p["enabled"]:
            continue
        for a in p["accounts"]:
            label = f"{p['title']} {a['lang']} {a['platform']}"
            if a["failed_24h"]:
                out.append({"level": "error", "project": p["name"],
                            "text": f"{label}: {a['failed_24h']} failed post(s) in 24 h: {(a['last_error'] or {}).get('error', '')[:120]}"})
            last = parse_time((a["last_post"] or {}).get("at"))
            lu = parse_time((a.get("last_unconfirmed") or {}).get("at"))
            if lu and (not last or lu > last):
                last = lu
            if not last or NOW - last > dt.timedelta(hours=36):
                out.append({"level": "warn", "project": p["name"],
                            "text": f"{label}: nothing posted for {'ever' if not last else str((NOW - last).days) + ' d ' + str((NOW - last).seconds // 3600) + ' h'}"})
            if a["platform"] != "youtube" and not a["next_post"]:
                out.append({"level": "warn", "project": p["name"], "text": f"{label}: nothing queued"})
    for name, r in wf.items():
        if r.get("conclusion") == "failure":
            out.append({"level": "error", "project": "hub", "text": f"workflow {name}: last run failed ({r.get('last')})",
                        "link": r.get("url")})
    left = budget.get("left")
    if left is not None and budget.get("warn_below_month") and left < budget["warn_below_month"]:
        out.append({"level": "error", "project": "hub", "text": f"ElevenLabs: only {left} characters left this month"})
    for proj, used in budget.get("used_today", {}).items():
        allow = (budget.get("allowance_per_day") or {}).get(proj)
        if allow and used > allow:
            out.append({"level": "warn", "project": proj, "text": f"ElevenLabs: {used} used today, over its {allow} line"})
    return out


def main():
    online = os.environ.get("HUB_OFFLINE") != "1"
    reg = load_yaml(os.path.join(ROOT, "projects.yml"))
    projects = [build_project(e, online) for e in reg.get("projects", [])]
    wf_names = sorted({w for p in projects if p["enabled"] for w in p["workflows"]})
    wf = workflow_runs(wf_names) if online else {}
    budget = elevenlabs()
    data = {
        "generated": iso(NOW), "timezone": (reg.get("hub") or {}).get("timezone", "America/Los_Angeles"),
        "projects": projects, "workflows": wf, "elevenlabs": budget, "buffer_quota": buffer_quota(),
        "youtube_timetable": load_yaml(os.path.join(ROOT, "hub", "youtube-timetable.yml")).get("slots", []),
        "youtube_partner_bar": {"until_2027_02_01": "1,000 subscribers + 4,000 watch hours in 12 months",
                                "from_2027_02_01": "8,000 watch hours in 365 days, or 20M Shorts views in 90 days"},
    }
    data["warnings"] = warnings(projects, wf, budget)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1, default=str)
    if "--print" in sys.argv:
        for p in projects:
            print(f"== {p['title']} ({'on' if p['enabled'] else 'off'})")
            for a in p["accounts"]:
                lp, np = a["last_post"] or {}, a["next_post"] or {}
                print(f"  {a['lang']:>2} {a['platform']:<9} last {lp.get('at') or '-':<22} next {np.get('at') or '-':<22}"
                      f" 24h ok {a['posted_24h']} failed {a['failed_24h']}")
        print(f"warnings: {len(data['warnings'])}")
        for w in data["warnings"][:30]:
            print(f"  [{w['level']}] {w['text']}")


if __name__ == "__main__":
    main()
