#!/usr/bin/env python3
"""Post Build-It reels straight to Instagram through Meta's API (no Buffer).

The token comes from the GitHub Actions secret IG_ACCOUNTS (a never-expiring system-user token of the Meta app
"Falak Poster", portfolio Ultra Baaz), read by scripts/ig_secret.py. It is never printed.

Each run posts at most ONE reel per account, and only if that account's last direct post is at least
ig.gap_minutes old (config.yml). Targets go oldest first; a target is due once its time (the post file's at:,
or the episode date) has passed. Instagram holds in posts/*.yml are ignored: they were only there because
Buffer's allowance ran out.  State goes to state/<slug>.json under en.instagram / ar.instagram with via: ig-direct.

    python scripts/ig.py            post what is due (one per account)
    python scripts/ig.py check      list the accounts, their IDs and today's publishing quota; post nothing
"""
import datetime as dt
import glob
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post as P  # noqa: E402  (caption_for, media_url, load_yaml, load_state, save_state, fixed_time)
import ig_secret  # noqa: E402

ROOT = P.ROOT
CFG = P.load_yaml(os.path.join(ROOT, "config.yml"))
IG = CFG.get("ig") or {}
VER = IG.get("version", "v24.0")
GRAPH = f"https://graph.facebook.com/{VER}"
CREDS = ig_secret.load()
TOKEN = CREDS.token_for()
ACC_FILE = os.path.join(ROOT, "state", "ig-accounts.json")
NOW = dt.datetime.now(dt.timezone.utc)


def log(msg):
    print(msg, flush=True)


def api(method, path, _token=None, **params):
    url = path if path.startswith("http") else f"{GRAPH}/{path.lstrip('/')}"
    for attempt in range(3):
        r = requests.request(method, url, params=params if method == "GET" else None,
                             data=params if method != "GET" else None, timeout=60,
                             headers={"Authorization": f"Bearer {_token or TOKEN}"})
        if r.status_code < 500:
            break
        time.sleep(5 * (attempt + 1))
    try:
        j = r.json()
    except ValueError:
        j = {"error": {"message": r.text[:300]}}
    if "error" in j:
        e = j["error"]
        raise RuntimeError(CREDS.mask(f"{e.get('code')}/{e.get('error_subcode')} {e.get('message')}"))
    return j


def accounts(refresh=False):
    """username -> ig user id, by every route the token allows (scripts/ig_secret.py); cached in state/ig-accounts.json."""
    want = set((IG.get("accounts") or {}).values())
    return ig_secret.resolve_ids(CREDS, want, business_id=IG.get("business_id"), refresh=refresh, log=log)


def due_of(ep, lang):
    t = P.fixed_time(ep, "instagram", lang)
    if t:
        return t
    d = ep.get("date")
    if d:
        return dt.datetime.combine(dt.date.fromisoformat(str(d)), dt.time(0), dt.timezone.utc)
    return NOW


def last_direct(lang):
    """Latest sentAt of a direct post in this language (from state), or None."""
    best = None
    for p in glob.glob(os.path.join(ROOT, "state", "ep*.json")) + glob.glob(os.path.join(ROOT, "state", "clip-*.json")):
        t = json.load(open(p, encoding="utf-8")).get("targets", {}).get(f"{lang}.instagram") or {}
        if t.get("via") == "ig-direct" and t.get("sentAt"):
            s = P.parse_utc(t["sentAt"])
            best = s if best is None or s > best else best
    return best


def pending(lang):
    """(due, slug, ep) of targets not yet on Instagram, oldest first."""
    out = []
    first = int(IG.get("first_episode", 0))
    # posts/clip-*.yml: our own game clips (the clip inbox); they have no episode number and take the same turns
    for p in glob.glob(os.path.join(ROOT, "posts", "ep*.yml")) + glob.glob(os.path.join(ROOT, "posts", "clip-*.yml")):
        ep = P.load_yaml(p)
        slug = os.path.basename(p)[:-4]
        if lang not in ep or (not slug.startswith("clip-") and int(ep.get("episode") or 0) < first):
            continue
        t = P.load_state(slug)["targets"].get(f"{lang}.instagram") or {}
        if t.get("status") in ("sent", "scheduled", "publishing", "skipped") or t.get("id"):
            continue                       # done directly, or still with Buffer (do not double-post)
        if ep.get("long") and IG.get("skip_long"):
            continue                       # long stories are not posted as reels (see skip_longs)
        video = (ep.get("video") or {}).get(lang)
        if not video or not os.path.exists(os.path.join(ROOT, video)):
            continue
        due = due_of(ep, lang)
        if due <= NOW:
            out.append((due, slug, ep))
    return sorted(out, key=lambda x: (x[0], x[1]))


def publish(ig_id, video_url, caption, cover_ms, tok=None, label=True):
    body = dict(media_type="REELS", video_url=video_url, caption=caption, share_to_feed="true",
                thumb_offset=str(int(cover_ms or 0)))
    # Instagram's AI label (Meta's is_ai_generated, in the publishing API since June 2026). Since Dec 2 2026 Instagram
    # does not recommend a reel with a realistic AI voice that has no label, and a profile that keeps posting them
    # loses recommendations for everything. Every Build-It video has an AI voice, so every reel declares it
    # (config.yml `ig.ai_label: false` turns it off). A refusal of the label must never cost the post: the container
    # is then made once more without it.
    labelled = bool(IG.get("ai_label", True)) and label       # a posts file's `ai_label: false` (screen recordings)
    try:
        c = api("POST", f"{ig_id}/media", _token=tok, **body, **({"is_ai_generated": "true"} if labelled else {}))
    except RuntimeError as e:
        if not labelled:
            raise
        log(f"Instagram refused the container with the AI label ({e}); making it without the label")
        labelled = False
        c = api("POST", f"{ig_id}/media", _token=tok, **body)
    log("container made, " + ("with the AI label" if labelled else "WITHOUT the AI label"))
    cid = c["id"]
    for _ in range(40):                    # up to ~10 min
        time.sleep(15)
        s = api("GET", cid, _token=tok, fields="status_code,status")
        code = s.get("status_code")
        if code == "FINISHED":
            break
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {code}: {s.get('status')}")
    else:
        raise RuntimeError("container not ready after 10 min")
    m = api("POST", f"{ig_id}/media_publish", _token=tok, creation_id=cid)
    mid = m["id"]
    link = api("GET", mid, _token=tok, fields="permalink").get("permalink")
    return mid, link


def send(ig_id, user, lang, due, slug, ep):
    """Publish one reel and record it in state/<slug>.json. False when Instagram refused it."""
    tgt = f"{lang}.instagram"
    caption = P.caption_for(CFG, ep, lang, "instagram")
    url = P.media_url(CFG, ep["video"][lang])
    st = P.load_state(slug)
    try:
        mid, link = publish(ig_id, url, caption, ep.get("cover_ms", 0), CREDS.token_for(user),
                            label=bool(ep.get("ai_label", True)))
    except RuntimeError as e:
        log(f"{slug} {tgt}: FAILED {e}")
        st["targets"].setdefault(tgt, {}).update({"via": "ig-direct", "lastError": str(e)[:300],
                                                   "triedAt": NOW.isoformat(timespec="seconds")})
        P.save_state(slug, st)
        return False
    st["targets"][tgt] = {"via": "ig-direct", "service": "instagram", "status": "sent", "media_id": mid,
                          "link": link, "sentAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                          "dueAt": due.isoformat(timespec="seconds")}
    P.save_state(slug, st)
    log(f"{slug} {tgt}: sent {link}")
    return True


def skip_longs(lang):
    """config.yml ig.skip_long: a long story that has come due is recorded as skipped, so nothing reads it as missing."""
    if not IG.get("skip_long"):
        return
    for p in glob.glob(os.path.join(ROOT, "posts", "ep*.yml")):
        ep = P.load_yaml(p)
        slug = os.path.basename(p)[:-4]
        if not ep.get("long") or lang not in ep or int(ep.get("episode") or 0) < int(IG.get("first_episode", 0)):
            continue
        st = P.load_state(slug)
        t = st["targets"].get(f"{lang}.instagram") or {}
        if t.get("status") or t.get("id") or due_of(ep, lang) > NOW:
            continue
        st["targets"][f"{lang}.instagram"] = dict(t, service="instagram", status="skipped", via="long story, not a reel",
                                                  skipped=NOW.isoformat(timespec="seconds"))
        P.save_state(slug, st)
        log(f"{slug} {lang}.instagram: long story, not posted as a reel")


def rushed(lang):
    """Reels asked for at once (config.yml ig.now.<lang>: [slugs]) that are not on Instagram yet, in the list's order.
    They go in one run, a few minutes apart, whatever their own times and the gap."""
    out = []
    for slug in (IG.get("now") or {}).get(lang) or []:
        ep = P.load_yaml(os.path.join(ROOT, "posts", slug + ".yml"))
        t = P.load_state(slug)["targets"].get(f"{lang}.instagram") or {}
        if t.get("status") in ("sent", "scheduled", "publishing", "skipped") or t.get("id"):
            continue
        out.append((due_of(ep, lang), slug, ep))
    return out


def main():
    if not TOKEN:
        sys.exit("IG_ACCOUNTS holds no token (shape: %s)" % json.dumps(ig_secret.describe(CREDS)))
    check = len(sys.argv) > 1 and sys.argv[1] == "check"
    accs = accounts(refresh=check)
    names = IG.get("accounts") or {}
    if check:
        log("IG_ACCOUNTS shape: " + json.dumps(ig_secret.describe(CREDS)))
        try:
            me = api("GET", "me", fields="id,name")
            log(f"token belongs to: {me.get('name')} ({me.get('id')})")
        except RuntimeError as e:
            log(f"token check: {e}")
        for u, i in sorted(accs.items()):
            try:
                q = api("GET", f"{i}/content_publishing_limit", _token=CREDS.token_for(u), fields="quota_usage,config")
                q = (q.get("data") or [{}])[0]
            except RuntimeError as e:
                q = {"error": str(e)}
            log(f"@{u} {i} quota {q}")
        for lang in names:
            log(f"{lang}: {len(pending(lang))} reels due")
        return
    gap = dt.timedelta(minutes=int(IG.get("gap_minutes", 120)))
    fails = 0
    for lang, user in names.items():
        ig_id = accs.get(user)
        if not ig_id:
            log(f"{lang}: @{user} not found among the token's accounts")
            fails += 1
            continue
        skip_longs(lang)
        now_list = rushed(lang)
        if now_list:
            for i, item in enumerate(now_list):
                if i:
                    time.sleep(int(IG.get("now_pause_seconds", 180)))
                fails += not send(ig_id, user, lang, *item)
            continue                        # nothing else for this account in this run; the gap starts again here
        last = last_direct(lang)
        if last and NOW - last < gap:
            log(f"{lang}: last direct post {last:%H:%MZ}, next after {(last + gap):%H:%MZ}")
            continue
        todo = pending(lang)
        log(f"{lang}: {len(todo)} reels due")
        if not todo:
            continue
        fails += not send(ig_id, user, lang, *todo[0])
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
