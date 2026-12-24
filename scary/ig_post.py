#!/usr/bin/env python3
"""Posts the scary-stories Reels straight to Instagram through Meta's Graph API (no Buffer).
Reads scary/queue/*.json entries that carry "ig_direct": true, publishes each at its "at" time, and records the result
in scary/ig_state/<slug>.json (media id and link only). The token comes from the Actions secret IG_ACCOUNTS (read by scripts/ig_secret.py)
and is never printed or written anywhere. TikTok stays on Buffer (yallah/post_due.py)."""
import datetime as dt, glob, json, os, sys, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import ig_secret  # noqa: E402
CREDS = ig_secret.load()
TOKEN = CREDS.token_for()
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
        raise RuntimeError(CREDS.mask(f"{path.split('?')[0]} -> HTTP {r.status_code}: {e.get('message', '')[:300]} (code {e.get('code')}, sub {e.get('error_subcode')})"))
    return j


def account_ids():
    """Handle -> Instagram user id, by every route the token allows (scripts/ig_secret.py): ids already known,
    the token's Pages, the portfolio lists, then discovery by username. The secret is never printed."""
    return ig_secret.resolve_ids(CREDS, HANDLES.values(), business_id=PORTFOLIO, log=log)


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
    global TOKEN
    if not TOKEN:
        sys.exit("IG_ACCOUNTS holds no token (shape: %s)" % json.dumps(ig_secret.describe(CREDS)))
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
        TOKEN = CREDS.token_for(HANDLES[lang])     # the account's own token, if IG_ACCOUNTS holds one per account
        try:
            uid = ids.get(HANDLES[lang])
            if not uid:
                raise RuntimeError(f"no Instagram user id found for @{HANDLES[lang]} (pages, portfolio and discovery all tried)")
            if not s.get("container"):
                body = {"media_type": "REELS", "video_url": video_url(d["video"]), "caption": caption(d), "share_to_feed": "true"}
                if d.get("cover_url"):
                    body["cover_url"] = d["cover_url"]
                else:
                    body["thumb_offset"] = str(int(d.get("cover_ms", 1000)))
                # Instagram's AI label (Meta's is_ai_generated, in the publishing API since June 2026). Since Dec 2 2026
                # Instagram does not recommend a reel with a realistic AI voice or AI-made pictures that has no label,
                # and a profile that keeps posting them loses recommendations for everything. Every story here has an
                # AI voice, so every reel declares it, unless its queue entry says "ai_label": false. A refusal of
                # the label must never cost the post: the container is then made once more without it.
                labelled = bool(d.get("ai_label", True))
                try:
                    s["container"] = api("POST", f"{uid}/media", data={**body, "is_ai_generated": "true"} if labelled else body)["id"]
                except RuntimeError as e:
                    if not labelled:
                        raise
                    log(f"{slug} {lang}: Instagram refused the container with the AI label ({e}); making it without the label")
                    labelled = False
                    s["container"] = api("POST", f"{uid}/media", data=body)["id"]
                s["ai_label"] = labelled
                save(slug, st)
                log(f"{slug} {lang}: container made, " + ("with the AI label" if labelled else "WITHOUT the AI label"))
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
