"""Yallah Say: send each queued video to Buffer only a few minutes before it should go out.

The schedule lives here, in yallah/queue/<slug>.json, not in Buffer: Buffer's free plan holds at most 10 scheduled posts
per channel and 3,000 API requests a month, so a post is handed over when its time is near and is published a few
(random) minutes later.  One Buffer account per dialect; its key is an Actions secret named in yallah/config.json.

  python3 yallah/post_due.py --check      is anything due? (standard library only; sets the step output "due")
  python3 yallah/post_due.py --preview    every queued post, its time and caption, without touching Buffer
  python3 yallah/post_due.py              send what is due (needs requests and pyyaml, and the keys in the environment)

queue file:  {"slug": "ep01", "cover_ms": 2000,
              "ma": {"video": "<https url, or a path in this repo>", "at": "2026-11-21T13:00:00+01:00",
                     "title": "<YouTube title>", "text": "<caption>", "tags": {"default": "#a #b", "youtube": "#c"}},
              "pa": {...}}
Nothing is sent while "enabled" is false in yallah/config.json."""
import datetime as dt
import json
import os
import random
import re
import sys

HERE = os.environ.get("YALLAH_DIR") or os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
PLATFORMS = ("youtube", "instagram", "tiktok")
HASHTAG = re.compile(r"#(?!\d)[^\s#]+")   # "#1:" in a numbered title (الروضة #1) is no hashtag (fixed Dec 17)
TAG_LIMIT = {"instagram": 5, "tiktok": 5, "youtube": 15}
TEXT_LIMIT = {"instagram": 2200, "tiktok": 2200, "youtube": 5000}
NOW = dt.datetime.now(dt.timezone.utc)
LOG = []


OTHER = []          # (slug, target, why): posts Buffer did not get out, for yallah/state/other-route.md


def log(msg):
    print(msg, flush=True)
    LOG.append(msg)


def load_state(slug):
    p = os.path.join(HERE, "state", slug + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"targets": {}}


def save_state(slug, st):
    os.makedirs(os.path.join(HERE, "state"), exist_ok=True)
    with open(os.path.join(HERE, "state", slug + ".json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)


def queue():
    d = os.path.join(HERE, "queue")
    for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if fn.endswith(".json"):
            ep = json.load(open(os.path.join(d, fn), encoding="utf-8"))
            ep.setdefault("slug", fn[:-5])
            yield ep


def caption(d, platform):
    tags = d.get("tags") or {}
    tags = tags if isinstance(tags, dict) else {"default": tags}
    t = (tags.get(platform) or tags.get("default") or "").strip()
    if platform == "youtube":
        t = (t + " #Shorts").strip()
    return d["text"].strip() + ("\n\n" + t if t else "")


def problems(platform, title, text):
    out, n = [], len(HASHTAG.findall(text))
    if n > TAG_LIMIT[platform]:
        out.append(f"{n} hashtags (limit {TAG_LIMIT[platform]})")
    if len(text) > TEXT_LIMIT[platform]:
        out.append(f"caption is {len(text)} characters (limit {TEXT_LIMIT[platform]})")
    if platform == "youtube" and (not title or len(title) > 100 or "<" in title or ">" in title):
        out.append("YouTube title must be 1-100 characters without < or >")
    return out


def video_url(v):
    return v if v.startswith("http") else CFG["raw_base"].rstrip("/") + "/" + v.lstrip("/")


def go_time(slug, tgt, at):
    """When Buffer should publish: the planned time, never sooner than the shortest delay from now, plus a few random
    minutes (the same for a given post on every run, different for each platform)."""
    lo, hi = CFG.get("delay_minutes", [4, 11])
    base = max(at, NOW + dt.timedelta(minutes=lo))
    return base + dt.timedelta(seconds=random.Random(slug + tgt).randrange(0, max(1, (hi - lo) * 60)))


def items(all_of_them=False):
    """(episode, lang, platform, target, planned time, state) for every post not yet on Buffer; only the due ones unless asked."""
    lead = dt.timedelta(minutes=CFG.get("lead_minutes", 20))
    for ep in queue():
        st = load_state(ep["slug"])
        for lang in CFG["accounts"]:
            d = ep.get(lang)
            if not d or not d.get("at") or not d.get("video"):
                continue
            at = dt.datetime.fromisoformat(d["at"])
            if at.tzinfo is None:
                raise SystemExit(f"{ep['slug']} {lang}: 'at' needs a UTC offset, like 2026-11-21T13:00:00+01:00")
            if ep.get("kind") == "long":
                continue        # a long lesson goes up through YouTube Studio, never through Buffer
            for platform in (d["platforms"] if "platforms" in d else PLATFORMS):      # an empty list means nothing through Buffer
                tgt = f"{lang}.{platform}"
                done = st["targets"].get(tgt, {})
                if done.get("id") or done.get("tries", 0) >= 3:
                    continue
                if done.get("error") and done.get("at"):       # a failed try waits 15 min, then 35, before the next one
                    last = dt.datetime.fromisoformat(done["at"])
                    if NOW < last + dt.timedelta(minutes=20 * done.get("tries", 1) - 5):     # 15, 35 min: off the clock's 10-min slots
                        continue
                when = dt.datetime.fromisoformat(d["at_" + platform]) if d.get("at_" + platform) else at     # a platform may keep its own time (test 6, Dec 13)
                if all_of_them or NOW >= when - lead:
                    yield ep, lang, platform, tgt, when, st


def check():
    n = sum(1 for _ in items()) if CFG.get("enabled") else 0
    print(f"{n} post(s) due" + ("" if CFG.get("enabled") else " (posting is switched off in yallah/config.json)"))
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"due={'true' if n else 'false'}\n")


def preview():
    n = 0
    for ep, lang, platform, tgt, at, st in items(all_of_them=True):
        d, n = ep[lang], n + 1
        text, when = caption(d, platform), go_time(ep["slug"], tgt, at)
        bad = problems(platform, d.get("title", ""), text)
        print(f"== {ep['slug']} {tgt}: planned {at.isoformat()} -> Buffer would publish about {when.astimezone(at.tzinfo).strftime('%a %d %b %H:%M')}"
              f" | handed over from {(at - dt.timedelta(minutes=CFG.get('lead_minutes', 20))).astimezone(dt.timezone.utc).strftime('%H:%M UTC')}"
              + (f"  PROBLEM: {'; '.join(bad)}" if bad else ""))
        if platform == "youtube":
            print("title: " + d.get("title", ""))
        print(f"video: {video_url(d['video'])}\n{text}\n")
    print(f"{n} post(s) waiting; posting is {'ON' if CFG.get('enabled') else 'OFF'}")


GRAPH = "https://graph.facebook.com/v23.0"


def ig_post(lang, ep, d, text, at, st, tgt):
    """Instagram reel straight through Meta's API (owner's rule from 9 Dec 2026). The system-user token only exists as the
    Actions secret IG_ACCOUNTS (read by scripts/ig_secret.py): it is sent in a header and never printed, logged or saved. Publishes at the planned
    time (the API has no schedule), so nothing happens before `at`. A container that is not FINISHED yet is kept in the
    post's state and finished by the next run."""
    import time
    import requests
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import ig_secret
    creds = ig_secret.load()
    handle = (CFG["accounts"][lang].get("channels", {}).get("instagram") or [""])[0]
    tok = creds.token_for(handle)
    uid = CFG["accounts"][lang].get("ig_user_id") or creds.ids.get(handle)
    if not tok or not uid:
        return log(f"{ep['slug']} {tgt}: no Instagram token in IG_ACCOUNTS / no ig_user_id for @{handle}: waits")
    if NOW < at:
        return None
    hdr = {"Authorization": "Bearer " + tok}
    done = st["targets"].get(tgt, {})
    clean = lambda m: creds.mask(m)[:300]

    def call(method, path, **kw):
        r = requests.request(method, GRAPH + path, headers=hdr, timeout=60, **kw)
        try:
            j = r.json()
        except ValueError:
            j = {}
        if r.status_code >= 400 or "error" in j:
            e = j.get("error") or {}
            parts = [e.get("message") or f"HTTP {r.status_code}"] + [f"{k}={e[k]}" for k in
                     ("code", "error_subcode", "error_user_title", "error_user_msg", "fbtrace_id") if e.get(k)]
            raise RuntimeError(clean(" | ".join(str(x) for x in parts)))
        return j
    try:
        cid = done.get("container")
        if not cid:
            body = {"media_type": "REELS", "video_url": video_url(d["video"]), "caption": text,
                    "thumb_offset": str(int(ep.get("cover_ms", 0))), "share_to_feed": "true"}
            if d.get("ig_trial"):       # a Trial Reel: shown to non-followers first (Meta's trial_params, test 7)
                body["trial_params"] = json.dumps({"graduation_strategy": d["ig_trial"]})
                body.pop("share_to_feed")
            # Instagram's AI label (Meta's is_ai_generated, in the publishing API since June 2026). Since Dec 2 2026
            # Instagram does not recommend a reel with a realistic AI voice that has no label, and a profile that keeps
            # posting them loses recommendations for everything. Every lesson has AI voices, so every reel declares
            # it, unless its queue entry says "ai_label": false. A refusal of the label must never cost the post:
            # the container is then made once more without it.
            labelled = bool(d.get("ai_label", True))
            try:
                cid = call("POST", f"/{uid}/media", data={**body, "is_ai_generated": "true"} if labelled else body)["id"]
            except RuntimeError as e:
                if not labelled:
                    raise
                log(f"{ep['slug']} {tgt}: Instagram refused the container with the AI label ({str(e)[:300]}); making it without the label")
                labelled = False
                cid = call("POST", f"/{uid}/media", data=body)["id"]
            st["targets"][tgt] = {"container": cid, "service": "instagram", "via": "meta-api", "planned": at.isoformat(),
                                  "created": NOW.isoformat(timespec="seconds"), "tries": done.get("tries", 0)}
            log(f"{ep['slug']} {tgt}: Instagram container made, " + ("with the AI label" if labelled else "WITHOUT the AI label"))
        status = ""
        for i in range(6):
            status = call("GET", f"/{cid}", params={"fields": "status_code,status"}).get("status_code", "")
            if status in ("FINISHED", "ERROR", "EXPIRED"):
                break
            if i < 5:
                time.sleep(60)
        if status != "FINISHED":
            if status in ("ERROR", "EXPIRED"):
                raise RuntimeError("container " + status)
            return log(f"{ep['slug']} {tgt}: Instagram still processing ({status}); the next run finishes it")
        mid = call("POST", f"/{uid}/media_publish", data={"creation_id": cid})["id"]
        try:
            link = call("GET", f"/{mid}", params={"fields": "permalink"}).get("permalink", "")
        except RuntimeError:
            link = ""
        st["targets"][tgt] = {"id": mid, "service": "instagram", "via": "meta-api", "link": link, "planned": at.isoformat(),
                              "created": NOW.isoformat(timespec="seconds"), "status": "published"}
        log(f"{ep['slug']} {tgt}: PUBLISHED on Instagram {link or mid}")
    except (RuntimeError, requests.RequestException) as e:
        st["targets"][tgt] = {"error": clean(e), "tries": done.get("tries", 0) + 1, "at": NOW.isoformat(timespec="seconds"),
                              "service": "instagram", "via": "meta-api"}
        log(f"{ep['slug']} {tgt}: Instagram FAILED: {clean(e)}")
    return True


def buffer_ai_label(acc):
    """True when Buffer's own schema lets an Instagram post say that it holds AI-made content (isAiGenerated on
    InstagramPostMetadataInput, read Dec 24 2026). Any trouble reading the schema means no label, never a lost post."""
    try:
        return bool(acc.buf.input_field("InstagramPostMetadataInput", "isAiGenerated"))
    except Exception:
        return False


def send():
    if not CFG.get("enabled"):
        return log("posting is switched off in yallah/config.json: nothing sent")
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import requests
    from buffer import Buffer, BufferError
    from post import Account            # the same Buffer input shapes the other series posts with every day

    accounts, touched = {}, {}
    for ep, lang, platform, tgt, at, st in items():
        slug, d, ac = ep["slug"], ep[lang], CFG["accounts"][lang]
        # Instagram: Meta's API first; after two failed tries there the next method in config.json routes (Buffer) posts it
        ig_first = ([*ac.get("routes", {}).get("instagram", ["meta-api"])] or ["meta-api"])[0] if (ac := CFG["accounts"][lang]) else "meta-api"
        if platform == "instagram" and CFG.get("instagram_api") and ig_first == "meta-api" and st["targets"].get(tgt, {}).get("tries", 0) < 2:
            text = caption(d, platform)
            bad = problems(platform, d.get("title", ""), text)
            if bad:
                log(f"{slug} {tgt}: not posted, fix yallah/queue/{slug}.json: " + "; ".join(bad))
            elif ig_post(lang, ep, d, text, at, st, tgt):
                touched[slug] = st
                save_state(slug, st)        # at once: a run cut off later must not publish this reel again
            continue
        if lang not in accounts:
            key = os.environ.get(ac["secret"], "").strip()
            if not key:
                log(f"{lang}: no Buffer key yet (secret {ac['secret']}): its posts wait")
                accounts[lang] = None
            else:
                try:
                    accounts[lang] = Account(key, lang)
                    log(f"{lang}: Buffer channels: " + ", ".join(f"{c['service']} ({c.get('displayName') or c.get('name')})" for c in accounts[lang].all_channels))
                except (BufferError, requests.RequestException) as e:
                    log(f"{lang}: Buffer error: {str(e)[:300]}")
                    accounts[lang] = None
        acc = accounts[lang]
        if not acc:
            continue
        done = st["targets"].get(tgt, {})
        ch, problem = acc.pick({"channels": {lang: ac["channels"]}}, lang, platform)
        if not ch:
            log(f"{slug} {tgt}: {problem}: skipped")
            continue
        text = caption(d, platform)
        bad = problems(platform, d.get("title", ""), text)
        if bad:
            log(f"{slug} {tgt}: not posted, fix yallah/queue/{slug}.json: " + "; ".join(bad))
            continue
        when = go_time(slug, tgt, at)
        inp = {"channelId": ch["id"], "text": text, "schedulingType": "automatic", "mode": "customScheduled",
               "dueAt": when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
               "assets": acc.video_assets(video_url(d["video"]), platform, ep.get("cover_ms", 0))}
        if platform == "youtube":
            inp["metadata"] = {"youtube": {"title": d["title"][:100], "categoryId": str(CFG["youtube"]["categoryId"]),
                                           "madeForKids": bool(CFG["youtube"].get("madeForKids", False)), "notifySubscribers": True}}
        elif platform == "instagram":
            inp["metadata"] = {"instagram": {"type": acc.reel(), "shouldShareToFeed": True}}
            if d.get("ai_label", True) and buffer_ai_label(acc):       # Instagram's AI label, see ig_post
                inp["metadata"]["instagram"]["isAiGenerated"] = True
        # TikTok asks for its own AI label on a video with a realistic AI voice (every video of ours) and may remove one
        # without it. Buffer passes the flag on; its name comes from Buffer's schema (Account.ai_field in scripts/post.py).
        tiktok_ai = acc.label_ai(inp, "tiktok") if platform == "tiktok" and d.get("ai_label", True) else None
        try:
            labelled = bool(tiktok_ai or ((inp.get("metadata") or {}).get("instagram") or {}).get("isAiGenerated"))
            try:
                post = acc.buf.create_post(inp)
            except BufferError as e:       # a refusal of the label must never cost the post: once more without it
                if not labelled or not acc.about_the_post(e):
                    raise
                log(f"{slug} {tgt}: Buffer refused the post with the AI label ({str(e)[:200]}); handing it over without the label")
                labelled = False
                if tiktok_ai:
                    acc.unlabel_ai(inp, "tiktok", tiktok_ai)
                else:
                    inp["metadata"]["instagram"].pop("isAiGenerated", None)
                post = acc.buf.create_post(inp)
            st["targets"][tgt] = {"id": post.get("id"), "channel": ch["id"], "service": platform, "status": post.get("status"),
                                  "dueAt": post.get("dueAt") or inp["dueAt"], "planned": at.isoformat(), "created": NOW.isoformat(timespec="seconds")}
            log(f"{slug} {tgt}: handed to Buffer, goes out {when.astimezone(at.tzinfo).strftime('%a %d %b %H:%M')} (id {post.get('id')})"
                + (", with the AI label" if labelled else ", WITHOUT the AI label" if platform in ("instagram", "tiktok") else ""))
        except (BufferError, requests.RequestException, RuntimeError) as e:
            st["targets"][tgt] = {"error": str(e)[:600], "tries": done.get("tries", 0) + 1, "at": NOW.isoformat(timespec="seconds")}
            log(f"{slug} {tgt}: FAILED: {str(e)[:300]}")
        touched[slug] = st
        save_state(slug, st)
    for slug, st in touched.items():
        save_state(slug, st)
    for lang, acc in accounts.items():
        if acc:
            log(f"{lang}: {acc.buf.calls} Buffer API requests this run; allowance left: {Buffer.quota.get(lang, 'not reported')}")
    if touched:
        with open(os.path.join(HERE, "state", "last-run.md"), "w", encoding="utf-8") as f:
            f.write(f"# Last Yallah Say posting run {NOW.isoformat(timespec='seconds')}\n\n" + "\n".join(f"- {m}" for m in LOG) + "\n")


def refresh(slug, tag):
    """A video was made again after its posts were handed to Buffer: give each still-scheduled post of <slug> the new
    file (same time, caption and channel). editPost first; if Buffer refuses, the post is deleted and made again
    (the owner said yes to that for ep12, Nov 23 2026). The url gets ?v=<tag> so Buffer fetches the new file."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import requests
    from buffer import BufferError
    from post import Account
    ep = json.load(open(os.path.join(HERE, "queue", slug + ".json"), encoding="utf-8"))
    st = load_state(slug)
    for lang in ("ma", "pa"):
        ac = CFG["accounts"][lang]; key = os.environ.get(ac["secret"], "").strip()
        if not key:
            log(f"{lang}: no Buffer key"); continue
        acc = Account(key, lang); d = ep[lang]
        for platform in PLATFORMS:
            tgt = f"{lang}.{platform}"; old = st["targets"].get(tgt) or {}
            if old.get("video_tag") == tag:
                log(f"{slug} {tgt}: already has video {tag}"); continue
            if not old.get("id") or old.get("status") not in ("scheduled", "buffer", "draft", None):
                log(f"{slug} {tgt}: nothing scheduled to refresh ({old.get('status')})"); continue
            inp = {"channelId": old["channel"], "text": caption(d, platform), "schedulingType": "automatic", "mode": "customScheduled",
                   "dueAt": old["dueAt"], "assets": acc.video_assets(video_url(d["video"]) + "?v=" + tag, platform, ep.get("cover_ms", 0))}
            if platform == "youtube":
                inp["metadata"] = {"youtube": {"title": d["title"][:100], "categoryId": str(CFG["youtube"]["categoryId"]),
                                               "madeForKids": bool(CFG["youtube"].get("madeForKids", False)), "notifySubscribers": True}}
            elif platform == "instagram":
                inp["metadata"] = {"instagram": {"type": acc.reel(), "shouldShareToFeed": True}}
            try:
                post = acc.buf.edit_post(dict(inp, id=old["id"]))
                old.update(status=post.get("status") or old.get("status"), refreshed=NOW.isoformat(timespec="seconds"), video_tag=tag)
                log(f"{slug} {tgt}: new video given to the scheduled post (editPost, id {old['id']})")
            except (BufferError, requests.RequestException, RuntimeError) as e:
                log(f"{slug} {tgt}: editPost refused ({str(e)[:160]}); deleting and making it again")
                try:
                    acc.buf.q("mutation($input: DeletePostInput!) { deletePost(input: $input) { __typename } }", {"input": {"id": old["id"]}})
                    post = acc.buf.create_post(inp)
                    st["targets"][tgt] = {"id": post.get("id"), "channel": old["channel"], "service": platform, "status": post.get("status"),
                                          "dueAt": post.get("dueAt") or inp["dueAt"], "planned": old.get("planned"), "created": NOW.isoformat(timespec="seconds"),
                                          "replaced": old["id"], "video_tag": tag}
                    log(f"{slug} {tgt}: made again with the new video (id {post.get('id')}, replaces {old['id']})")
                except (BufferError, requests.RequestException, RuntimeError) as e2:
                    log(f"{slug} {tgt}: FAILED to replace: {str(e2)[:300]}")
    save_state(slug, st)
    for lang in ("ma", "pa"):          # what Buffer now holds for the day of these posts: each target once
        key = os.environ.get(CFG["accounts"][lang]["secret"], "").strip()
        if not key:
            continue
        acc = Account(key, lang); org = acc.buf.organizations()[0]["id"]
        mine = {v["id"] for k, v in st["targets"].items() if k.startswith(lang + ".")}
        days = {v.get("dueAt", "")[:10] for k, v in st["targets"].items() if k.startswith(lang + ".")}
        for p in acc.buf.posts(org, ["scheduled", "buffer", "draft", "needs_approval"]):
            if (p.get("dueAt") or "")[:10] in days:
                log(f"{lang} scheduled: {p.get('dueAt')} {p.get('channelService')} {p.get('id')} {'(ep ' + slug + ')' if p.get('id') in mine else '(other)'} {(p.get('text') or '')[:30]}")
    with open(os.path.join(HERE, "state", "last-run.md"), "w", encoding="utf-8") as f:
        f.write(f"# Yallah Say refresh of {slug} {NOW.isoformat(timespec='seconds')}\n\n" + "\n".join(f"- {m}" for m in LOG) + "\n")


def channels():
    """Which channels each Buffer key sees and which one every platform would post to. Posts nothing; works while
    posting is switched off. The answer is saved in yallah/state/channels.md (names only, never a key)."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import requests
    from buffer import BufferError
    from post import Account
    for lang, ac in CFG["accounts"].items():
        key = os.environ.get(ac["secret"], "").strip()
        if not key:
            log(f"{lang}: secret {ac['secret']} is not set yet")
            continue
        try:
            acc = Account(key, lang)
        except (BufferError, requests.RequestException, RuntimeError) as e:
            log(f"{lang}: Buffer error: {str(e)[:300]}")
            continue
        seen = ", ".join(f"{c['service']} ({c.get('displayName') or c.get('name')})" for c in acc.all_channels)
        log(f"{lang}: Buffer sees {seen or 'no channels'}")
        for platform in PLATFORMS:
            ch, problem = acc.pick({"channels": {lang: ac["channels"]}}, lang, platform)
            log(f"{lang}.{platform}: " + (f"will post to {ch.get('displayName') or ch.get('name')}" if ch else f"NOT READY: {problem}"))
        # where every post already handed to this account stands now: scheduled, sent (with its link) or failed
        ids = {}
        for ep in queue():
            for tgt, t in load_state(ep["slug"])["targets"].items():
                if tgt.split(".")[0] != lang:
                    continue
                if t.get("id"):
                    ids[t["id"]] = f"{ep['slug']} {tgt}"
                elif t.get("tries", 0) >= 3:        # Buffer never took it: the next method has to post it
                    OTHER.append((ep["slug"], tgt, "Buffer refused it three times: " + str(t.get("error", ""))[:160]))
        if ids:
            try:
                seen = {}
                for org in sorted({c["organizationId"] for c in acc.all_channels}):
                    for post in acc.buf.posts(org, ["sent", "error", "scheduled", "sending", "draft"]):
                        seen[post.get("id")] = post
                for pid, name in ids.items():
                    post = seen.get(pid)
                    if not post:
                        log(f"{name}: not in Buffer's lists (id {pid})")
                        continue
                    link = str(post.get("externalLink") or post.get("serviceLink") or "").split("?")[0]
                    err = post.get("errorMessage") or post.get("error") or ""
                    log(f"{name}: {post.get('status')}"
                        + (f", sent {post.get('sentAt')}" if post.get("sentAt") else f", due {post.get('dueAt')}")
                        + (f", {link}" if link else "") + (f", ERROR {str(err)[:800]}" if err else ""))
                    slug, tgt = name.split(" ")
                    st = load_state(slug)                    # keep the outcome with the post: where it went out, or why it did not
                    st["targets"][tgt].update({k: v for k, v in (("status", post.get("status")), ("sentAt", post.get("sentAt")), ("link", link), ("error", str(err)[:800])) if v})
                    save_state(slug, st)
                    if post.get("status") == "error" or err:
                        OTHER.append((slug, tgt, "Buffer could not publish it: " + str(err)[:160]))
            except (BufferError, requests.RequestException, RuntimeError, KeyError, TypeError) as e:
                log(f"{lang}: could not read post status: {str(e)[:300]}")
    os.makedirs(os.path.join(HERE, "state"), exist_ok=True)
    with open(os.path.join(HERE, "state", "channels.md"), "w", encoding="utf-8") as f:
        f.write(f"# Yallah Say Buffer channels, checked {NOW.isoformat(timespec='seconds')}\n\n" + "\n".join(f"- {m}" for m in LOG) + "\n")
    # the owner's rule: always try every method. What Buffer did not post is listed here with the method to try next.
    rows = []
    for slug, tgt, why in OTHER:
        lang, platform = tgt.split(".")
        routes = CFG["accounts"][lang].get("routes", {}).get(platform, ["buffer"])
        routes = [routes] if isinstance(routes, str) else routes
        nxt = [r for r in routes if r != "buffer"]
        rows.append(f"- {slug} {tgt}: {why} Next: {nxt[0] if nxt else 'no other method is set up; tell the owner'}.")
    with open(os.path.join(HERE, "state", "other-route.md"), "w", encoding="utf-8") as f:
        f.write(f"# Yallah Say: posts that need another method, checked {NOW.isoformat(timespec='seconds')}\n\n"
                "Buffer did not post these. studio = YouTube Studio in the owner's Chrome (/YOUTUBE_STUDIO_UPLOAD.md); browser = the\n"
                "platform's own site in the owner's Chrome. When one of them goes out, note its link in state/youtube.md or here.\n\n"
                + ("\n".join(rows) if rows else "Nothing: every post handed to Buffer went out or is still waiting for its time.") + "\n")


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        refresh(sys.argv[sys.argv.index("--refresh") + 1], sys.argv[sys.argv.index("--refresh") + 2]); sys.exit(0)
    check() if "--check" in sys.argv else preview() if "--preview" in sys.argv else channels() if "--channels" in sys.argv else send()
