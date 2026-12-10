#!/usr/bin/env python3
"""Posts the scary-stories Reels straight to Instagram through Meta's Graph API (no Buffer).
Reads scary/queue/*.json entries that carry "ig_direct": true, publishes each at its "at" time, and records the result
in scary/ig_state/<slug>.json (media id and link only). The token is the Actions secret IG_SYSTEM_TOKEN: it is read from
the environment and never printed or written anywhere. TikTok stays on Buffer (yallah/post_due.py)."""
import datetime as dt, glob, json, os, sys, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
TOKEN = os.environ.get("IG_SYSTEM_TOKEN", "")
G = "https://graph.facebook.com/v22.0"
PORTFOLIO = "4319185338171002"
HANDLES = {"en": "thedarktoldme", "ar": "thedarktoldmear"}
WINDOW_MIN = int(os.environ.get("IG_WINDOW_MIN", "65"))     # items due within this many minutes are handled by this run
STATE = os.path.join(HERE, "ig_state")
os.makedirs(STATE, exist_ok=True)


def log(m):
    print(m, flush=True)


def api(method, path, **kw):
    r = requests.request(method, f"{G}/{path}", params=kw.pop("params", {}), headers={"Authorization": "Bearer " + TOKEN}, timeout=60, **kw)
    try:
        j = r.json()
    except Exception:
        j = {"error": {"message": r.text[:200]}}
    if r.status_code >= 400 or "error" in j:
        e = j.get("error", {})
        raise RuntimeError(f"{path.split('?')[0]} -> HTTP {r.status_code}: {e.get('message', '')[:300]} (code {e.get('code')}, sub {e.get('error_subcode')})")
    return j


def secret_ids():
    """Handle -> Instagram user id from the Actions secret IG_ACCOUNTS (JSON object, or lines like `handle: 1784...`).
    The secret is never printed; only the handles that were found are named."""
    import re
    raw = os.environ.get("IG_ACCOUNTS", "").strip()
    out = {}
    if not raw:
        return out
    try:
        j = json.loads(raw)
        items = j.items() if isinstance(j, dict) else [(a.get("username") or a.get("handle") or a.get("name"), a.get("id") or a.get("ig_user_id")) for a in j if isinstance(a, dict)]
        for k, v in items:
            if isinstance(v, dict):
                v = v.get("id") or v.get("ig_user_id")
            if k and v:
                out[str(k).lower().lstrip("@")] = str(v)
    except ValueError:
        for h, i in re.findall(r"@?([A-Za-z0-9._]+)\s*[:=,\s]\s*(\d{10,})", raw):
            out[h.lower()] = i
    return out


def account_ids():
    ids = secret_ids()
    if all(h in ids for h in HANDLES.values()):
        return ids
    for edge in ("owned_instagram_accounts", "client_instagram_accounts"):
        try:
            url = f"{PORTFOLIO}/{edge}"
            params = {"fields": "id,username", "limit": 100}
            while url:
                j = api("GET", url, params=params)
                for a in j.get("data", []):
                    ids[(a.get("username") or "").lower()] = a["id"]
                nxt = j.get("paging", {}).get("next")
                url, params = (None, None)
                if nxt:
                    break  # 100 per page is plenty for six accounts
        except RuntimeError as e:
            log(f"could not list {edge}: {e}")
    return ids


def caption(d):
    tags = d.get("tags") or {}
    tags = tags if isinstance(tags, dict) else {"default": tags}
    t = (tags.get("instagram") or tags.get("default") or "").strip()
    return d["text"].strip() + ("\n\n" + t if t else "")


def video_url(v):
    return v if v.startswith("http") else CFG["raw_base"].rstrip("/") + "/" + v.lstrip("/")


def load(slug):
    p = os.path.join(STATE, slug + ".json")
    return json.load(open(p)) if os.path.exists(p) else {}


def save(slug, st):
    json.dump(st, open(os.path.join(STATE, slug + ".json"), "w"), indent=1)


def due_items(now):
    for f in sorted(glob.glob(os.path.join(HERE, "queue", "*.json"))):
        ep = json.load(open(f, encoding="utf-8"))
        for lang in ("en", "ar"):
            d = ep.get(lang)
            if not d or not d.get("ig_direct") or not d.get("at") or not d.get("video"):
                continue
            st = load(ep["slug"])
            if st.get(lang, {}).get("media_id") or st.get(lang, {}).get("tries", 0) >= 3:
                continue
            at = dt.datetime.fromisoformat(d["at"])
            if at - now <= dt.timedelta(minutes=WINDOW_MIN):
                yield at, ep, lang, d, st


def wait_finished(cid):
    for i in range(6):                                    # once a minute, at most about 5 minutes
        time.sleep(60 if i else 20)
        s = api("GET", cid, params={"fields": "status_code,status"})
        if s.get("status_code") == "FINISHED":
            return
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {s.get('status_code')}: {s.get('status')}")
    raise RuntimeError("container not FINISHED after 5 minutes")


def next_wait():
    """Writes how long the workflow may sleep before it must start again (empty when nothing is left to post)."""
    now, soonest = dt.datetime.now(dt.timezone.utc), None
    for f in glob.glob(os.path.join(HERE, "queue", "*.json")):
        ep = json.load(open(f, encoding="utf-8"))
        for lang in ("en", "ar"):
            d = ep.get(lang)
            if d and d.get("ig_direct") and d.get("at") and d.get("video"):
                st = load(ep["slug"]).get(lang, {})
                if st.get("media_id") or st.get("tries", 0) >= 3:
                    continue
                at = dt.datetime.fromisoformat(d["at"])
                soonest = at if soonest is None or at < soonest else soonest
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as fh:
            if soonest is None:
                fh.write("again=false\n")
            else:
                m = int((soonest - now).total_seconds() / 60) - 55
                fh.write(f"again=true\nminutes={max(5, min(170, m))}\n")


def main():
    if not TOKEN:
        sys.exit("IG_SYSTEM_TOKEN is not set")
    now = dt.datetime.now(dt.timezone.utc)
    todo = sorted(due_items(now), key=lambda x: x[0])
    if not todo:
        log("nothing due for Instagram in the next %d minutes" % WINDOW_MIN)
        next_wait()
        return
    ids = account_ids()
    log("accounts found: " + ", ".join(sorted(ids)))
    failed = 0
    for at, ep, lang, d, st in todo:
        slug = ep["slug"]
        s = st.setdefault(lang, {})
        try:
            uid = ids.get(HANDLES[lang])
            if not uid:
                raise RuntimeError(f"no Instagram account @{HANDLES[lang]} in the portfolio listing")
            if not s.get("container"):
                body = {"media_type": "REELS", "video_url": video_url(d["video"]), "caption": caption(d), "share_to_feed": "true"}
                if d.get("cover_url"):
                    body["cover_url"] = d["cover_url"]
                else:
                    body["thumb_offset"] = str(int(d.get("cover_ms", 1000)))
                s["container"] = api("POST", f"{uid}/media", data=body)["id"]
                save(slug, st)
                log(f"{slug} {lang}: container made")
            wait_finished(s["container"])
            lag = (at - dt.datetime.now(dt.timezone.utc)).total_seconds()
            if lag > 0:
                log(f"{slug} {lang}: waiting {int(lag)} s until its time")
                time.sleep(lag)
            j = api("POST", f"{uid}/media_publish", data={"creation_id": s["container"]})
            s["media_id"] = j["id"]
            try:
                s["link"] = api("GET", j["id"], params={"fields": "permalink"}).get("permalink", "")
            except RuntimeError:
                pass
            s["published"] = dt.datetime.now(dt.timezone.utc).isoformat()
            save(slug, st)
            log(f"{slug} {lang}: PUBLISHED {s.get('link', j['id'])}")
        except Exception as e:
            s["tries"] = s.get("tries", 0) + 1
            s["error"] = str(e)[:300]
            save(slug, st)
            failed += 1
            log(f"{slug} {lang}: FAILED {e}")
    next_wait()
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
