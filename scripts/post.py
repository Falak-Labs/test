"""Schedule every episode in posts/*.yml on Buffer (one Buffer account per language).

Each target (en.youtube, en.instagram, en.tiktok, ar.youtube, ...) is created once; its Buffer post id goes to
state/<episode>.json so a later run never posts it twice.  A target waits (no error) while its language has no
Buffer key yet, its video is not in media/ yet, or that platform is not connected in that Buffer account.
"""
import datetime as dt
import json
import os
import re
import sys
import time
from zoneinfo import ZoneInfo

import requests
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buffer import Buffer, BufferError, save_left, unwrap  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(ROOT, "hub", "storage"))
try:                             # the hub's media store: hub/storage/store-links.txt names the posts that hand over
    import store_links           # the store's link (hub/README.md, "The media store"). No rule there, no change here.
except Exception:  # noqa: BLE001 - without the hub's file every post keeps the link it always had
    store_links = None
PLATFORMS = ("youtube", "instagram", "tiktok")
HASHTAG = re.compile(r"#[^\s#]+")
TAG_LIMIT = {"instagram": 5, "tiktok": 5, "youtube": 15}      # Instagram allows 5 per post; YouTube ignores all past 15
TEXT_LIMIT = {"instagram": 2200, "tiktok": 2200, "youtube": 5000}
# Platforms whose posts say that they hold AI-made content (every video of ours has a realistic AI voice). TikTok asks
# for its label on realistic AI audio and may remove a video without it; Instagram does not recommend one without it.
# YouTube is left out on purpose: its question is about realistic scenes and real people's voices, and it exempts
# animation, which is what our videos are (the three help pages were read Dec 24 and 25 2026).
AI_LABEL = ("instagram", "tiktok")
PREVIEW = "--preview" in sys.argv
NOW = dt.datetime.now(dt.timezone.utc)
LOG = []


def log(msg):
    print(msg, flush=True)
    LOG.append(msg)


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_state(slug):
    p = os.path.join(ROOT, "state", slug + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"targets": {}}


def save_state(slug, st):
    os.makedirs(os.path.join(ROOT, "state"), exist_ok=True)
    with open(os.path.join(ROOT, "state", slug + ".json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)


_URLS = {}


def media_url(cfg, rel, slug=None, tgt=None):
    """Public URL Buffer can fetch: GitHub Pages (video/mp4) once it serves the file, else raw.githubusercontent.
    A post that hub/storage/store-links.txt names gets the media store's link instead, when the store holds this
    very file; in every other case store_links.pick answers None and nothing changes here."""
    if slug and tgt and store_links:
        try:
            link = store_links.pick(ROOT, "build-it", rel, slug, tgt, say=log)
        except Exception:  # noqa: BLE001 - the store must never stop a post
            link = None
        if link:
            return link
    if rel in _URLS:
        return _URLS[rel]
    size = os.path.getsize(os.path.join(ROOT, rel))
    pages = cfg["pages_base"].rstrip("/") + "/" + rel
    deadline = time.time() + 240
    while True:
        try:
            r = requests.head(pages, allow_redirects=True, timeout=30)
            if r.status_code == 200 and int(r.headers.get("content-length", -1)) == size:
                _URLS[rel] = r.url
                return r.url
        except requests.RequestException:
            pass
        if time.time() > deadline:
            break
        time.sleep(20)
    raw = cfg["raw_base"].rstrip("/") + "/" + rel
    r = requests.head(raw, allow_redirects=False, timeout=30)
    if r.status_code != 200:
        raise RuntimeError(f"{rel} is not reachable on Pages or raw GitHub ({r.status_code})")
    log(f"  note: GitHub Pages is not serving {rel}; using the raw GitHub link")
    _URLS[rel] = raw
    return raw


def refresh_media(acc, cfg, ep, slug, tgt, platform, video, done, tag):
    """Hand a post that still waits in Buffer the remade file (editPost; its time and text stay). The link names the
    commit, so it is a new address and Buffer reads the new file; any failure leaves the post as it was."""
    url = cfg["raw_base"].rstrip("/").rsplit("/", 1)[0] + "/" + os.environ.get("GITHUB_SHA", "main") + "/" + video
    try:
        if requests.head(url, timeout=30).status_code != 200:
            log(f"{slug} {tgt}: the remade video is not reachable yet; the waiting post is unchanged")
            return
        inp = {"id": done["id"], "assets": acc.video_assets(url, platform, ep.get("cover_ms", 0))}
        if platform == "tiktok" and ep.get("brand_organic"):
            inp["metadata"] = {"tiktok": {"isBrandOrganic": True}}
        post = acc.buf.create_post(inp, mutation="editPost")
        done["media_tag"] = tag
        done["status"] = post.get("status") or done.get("status")
        done["dueAt"] = post.get("dueAt") or done.get("dueAt")
        log(f"{slug} {tgt}: the waiting post now has the remade video (still due {done['dueAt']}, {done['status']})")
    except (BufferError, requests.RequestException, KeyError, TypeError, StopIteration) as e:
        log(f"{slug} {tgt}: could not give the waiting post the remade video: {str(e)[:300]}")


def parse_utc(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def due_time(cfg, lang, day, last=None):
    """The episode's day at the language's posting time; never in the past, and at least `every_days` after the
    channel's previous post, so episodes that arrive late queue up one by one instead of all going out at once."""
    t = cfg["times"][lang]
    hh, mm = map(int, t["at"].split(":"))
    d = dt.date.fromisoformat(str(day))
    when = dt.datetime(d.year, d.month, d.day, hh, mm, tzinfo=ZoneInfo(t["zone"]))
    earliest = NOW + dt.timedelta(minutes=15)
    if last is not None:
        earliest = max(earliest, last + dt.timedelta(days=int(cfg.get("every_days", 1))) - dt.timedelta(hours=2))
    while when < earliest:
        when += dt.timedelta(days=1)
    return when


def last_due_times(files):
    """Latest post time per target (en.youtube, ...) across everything already on Buffer."""
    last = {}
    for fn in files:
        for tgt, rec in load_state(fn[:-4])["targets"].items():
            when = parse_utc(rec.get("dueAt")) if rec.get("id") else None
            if when and (tgt not in last or when > last[tgt]):
                last[tgt] = when
    return last


def queued_counts(files):
    """Posts per target (en.youtube, ...) still waiting in Buffer's queue: created, due in the future, not sent."""
    n = {}
    for fn in files:
        for tgt, rec in load_state(fn[:-4])["targets"].items():
            when = parse_utc(rec.get("dueAt")) if rec.get("id") else None
            if when and when > NOW and rec.get("status") not in ("sent", "error"):
                n[tgt] = n.get(tgt, 0) + 1
    return n


def fixed_time(ep, platform=None, lang=None):
    """An episode file's own posting time, or None. at: "2026-11-10T15:50:00Z" (every platform), or
    at: {default: "...", tiktok: "..."} (one platform at another time). A language block may carry its own
    at: in the same two shapes (en: {at: ...}); it wins over the episode's."""
    for at in (((ep.get(lang) or {}).get("at") if lang else None), ep.get("at")):
        if isinstance(at, dict):
            at = at.get(platform) or at.get("default")
        if at:
            return parse_utc(at)
    return None


class Account:
    """One Buffer account (one language): its channels by service, and the post input shape its API wants."""

    def __init__(self, key, lang):
        self.buf = Buffer(key, lang)
        self.all_channels = self.buf.channels()
        self.channels = {}
        for ch in self.all_channels:
            self.channels.setdefault(ch["service"].lower(), ch)
        mf = self.buf.field("Mutation", "createPost")
        self.in_type = unwrap(next(a for a in mf["args"] if a["name"] == "input")["type"])["name"]
        mode = self.buf.input_field(self.in_type, "mode")
        self.modes = self.buf.enum_values(unwrap(mode["type"])["name"]) if mode else []
        assets = self.buf.input_field(self.in_type, "assets")
        t = assets["type"]
        while t["kind"] == "NON_NULL":
            t = t["ofType"]
        self.assets_list = t["kind"] == "LIST"
        self.asset_type = unwrap(assets["type"])["name"]
        self.post_types = self.buf.enum_values("PostType")
        self._ai = {}

    def pick(self, cfg, lang, platform):
        """The connected channel for this platform whose name matches config.yml `channels` (so an English post can
        never go to an Arabic account that happens to be connected to the same Buffer login). (channel, problem)"""
        want = ((cfg.get("channels") or {}).get(lang) or {}).get(platform) or []
        mine = [ch for ch in self.all_channels if ch["service"].lower() == platform]
        if not mine:
            return None, f"{platform} is not connected in the {lang} Buffer account"
        if not want:
            return mine[0], None
        for ch in mine:
            hay = " ".join(str(ch.get(k) or "") for k in ("name", "displayName")).lower()
            if any(w.lower() in hay for w in want):
                return ch, None
        names = ", ".join(str(ch.get("displayName") or ch.get("name")) for ch in mine)
        return None, f"the {platform} account connected to the {lang} Buffer login is '{names}', not the {lang} one"

    def video_assets(self, url, platform=None, cover_ms=0):
        """The video for a post. On TikTok and Instagram the cover is frame cover_ms of the video (our videos carry the
        designed cover as frame 0); Buffer takes it as metadata.thumbnailOffset in milliseconds."""
        fields = self.buf.type(self.asset_type).get("inputFields") or []
        names = {f["name"] for f in fields}
        v = {"url": url}
        if platform in ("tiktok", "instagram") and cover_ms is not None:
            vf = next((f for f in fields if f["name"] in ("video", "videos")), None)
            vt = unwrap(vf["type"])["name"] if vf else None
            if vt and self.buf.input_field(vt, "metadata"):
                v["metadata"] = {"thumbnailOffset": int(cover_ms)}
        one = {"video": v} if "video" in names else {"videos": [v]}
        return [one] if self.assets_list else one

    def reel(self):
        return next((v for v in self.post_types if v.lower() in ("reel", "reels")), "reel")

    def ai_field(self, platform):
        """How a post on this platform tells Buffer that it holds AI-made content: (the field's name in that platform's
        metadata block, the other fields that block demands). (None, []) when Buffer has no such field there. Buffer
        passes the flag on and the network shows its own label (Instagram, TikTok videos, YouTube Shorts: Buffer's
        help page "Flagging posts as AI-generated in Buffer", read Dec 25 2026). The name is read from Buffer's own
        schema, never guessed, and any trouble reading it means no label, never a lost post."""
        if platform not in self._ai:
            name, need = None, []
            try:
                meta = self.buf.input_field(self.in_type, "metadata")
                block = self.buf.input_field(unwrap(meta["type"])["name"], platform) if meta else None
                fields = (self.buf.type(unwrap(block["type"])["name"]).get("inputFields") or []) if block else []
                name = next((f["name"] for f in fields if f["name"].lower() in ("isaigenerated", "aigenerated")), None)
                need = [f["name"] for f in fields if f["type"]["kind"] == "NON_NULL" and f["name"] != name] if name else []
            except Exception:  # noqa: BLE001 - see the docstring
                name, need = None, []
            self._ai[platform] = (name, need)
        return self._ai[platform]

    def label_ai(self, inp, platform):
        """Put the AI flag into a post's input when Buffer takes one for this platform and the platform's block is
        complete without anything we do not send. Returns the field's name (the post carries the flag) or None."""
        name, need = self.ai_field(platform)
        block = (inp.get("metadata") or {}).get(platform) or {}
        if not name or any(n not in block for n in need):
            return None
        inp.setdefault("metadata", {}).setdefault(platform, {})[name] = True
        return name

    @staticmethod
    def unlabel_ai(inp, platform, name):
        """Take the AI flag out again (Buffer refused the post with it), leaving the input as it was before label_ai."""
        block = (inp.get("metadata") or {}).get(platform) or {}
        block.pop(name, None)
        if not block and platform in (inp.get("metadata") or {}):
            inp["metadata"].pop(platform)
        if "metadata" in inp and not inp["metadata"]:
            inp.pop("metadata")

    @staticmethod
    def about_the_post(err):
        """False when Buffer never looked at the post (no allowance left, a bad key, only 429/5xx answers): then a
        second try without the AI flag would change nothing and, after a lost answer, could post the video twice."""
        return not any(w in str(err) for w in ("allowance used up", "refused the API key", "kept answering 429/5xx"))


def caption_for(cfg, ep, lang, platform):
    """text + call to action, then (YouTube only) the keyword line, then this platform's hashtags."""
    d = ep[lang]
    if "caption" in d:                                    # old one-caption format
        c = d["caption"].strip()
        return c + "\n\n#Shorts" if platform == "youtube" else c
    body = d["text"]
    if isinstance(body, dict):                            # text: {default: "...", tiktok: "..."} = one platform says it differently
        body = body.get(platform) or body.get("default") or ""
    body = body.strip()
    cta = (cfg.get("cta") or {}).get(lang) or {}
    line = cta.get(platform) or cta.get("default")
    if line and d.get("next"):
        body += "\n" + line.format(next=d["next"])
    parts = [body]
    if platform == "youtube" and d.get("seo"):
        parts.append(d["seo"].strip())
    tags = d.get("tags") or {}
    tags = tags if isinstance(tags, dict) else {"default": tags}
    t = (tags.get(platform) or tags.get("default") or "").strip()
    if platform == "youtube" and not ep.get("long"):      # long: true = a video over 3 minutes, not a Short
        t = (t + " #Shorts").strip()
    if t:
        parts.append(t)
    return "\n\n".join(parts)


def check_post(platform, title, text):
    """Problems that would make the platform reject the post or drop its hashtags."""
    issues = []
    n = len(HASHTAG.findall(text))
    if n > TAG_LIMIT[platform]:
        issues.append(f"{n} hashtags (limit {TAG_LIMIT[platform]})")
    if len(text) > TEXT_LIMIT[platform]:
        issues.append(f"caption is {len(text)} characters (limit {TEXT_LIMIT[platform]})")
    if platform == "youtube":
        if not title or len(title) > 100:
            issues.append(f"title is {len(title or '')} characters (1-100)")
        if "<" in title or ">" in title:
            issues.append("title contains < or >")
    return issues


def preview(cfg, files):
    """python scripts/post.py --preview : every caption and post time, without touching Buffer."""
    last, queued, limit = last_due_times(files), queued_counts(files), int(cfg.get("queue_limit") or 0)
    for fn in files:
        ep = load_yaml(os.path.join(ROOT, "posts", fn))
        slug, st = fn[:-4], load_state(fn[:-4])
        for lang in ("en", "ar"):
            if lang not in ep:
                continue
            for platform in PLATFORMS:
                tgt = f"{lang}.{platform}"
                if st["targets"].get(tgt, {}).get("id"):
                    print(f"== {slug} {tgt}: already on Buffer ({st['targets'][tgt].get('status')})\n")
                    continue
                if tgt in (ep.get("hold") or []):
                    print(f"== {slug} {tgt}: on hold\n")
                    continue
                if limit and queued.get(tgt, 0) >= limit:
                    print(f"== {slug} {tgt}: waits ({limit} posts already queued on this channel)\n")
                    continue
                when = fixed_time(ep, platform, lang) or due_time(cfg, lang, ep["date"], last.get(tgt))
                last[tgt] = when
                if when > NOW:
                    queued[tgt] = queued.get(tgt, 0) + 1
                text, title = caption_for(cfg, ep, lang, platform), ep[lang].get("title", "")
                issues = check_post(platform, title, text)
                print(f"== {slug} {tgt}: {when.strftime('%a %d %b %H:%M %Z')} ({len(text)} chars, "
                      f"{len(HASHTAG.findall(text))} hashtags)" + (f"  PROBLEM: {'; '.join(issues)}" if issues else ""))
                if platform == "youtube":
                    print("title: " + title)
                print(text + "\n")


def first_due(fn):
    """Sort key for the posting pass: a posts file's earliest fixed time, so the targets that wait for room in Buffer's
    10-post queue get it in posting order, not in file-name order (Nov 24 2026: builds 76-77 post after 78-89).
    Files without fixed times keep their name order, after the others."""
    try:
        ep = load_yaml(os.path.join(ROOT, "posts", fn))
        times = [t for t in (fixed_time(ep, p, l) for l in ("en", "ar") if isinstance(ep.get(l), dict) for p in PLATFORMS) if t]
    except Exception:  # noqa: BLE001 - a broken file is reported by the pass itself
        times = []
    return (0, min(times).isoformat(), fn) if times else (1, "", fn)


def main():
    cfg = load_yaml(os.path.join(ROOT, "config.yml"))
    files = sorted(f for f in os.listdir(os.path.join(ROOT, "posts")) if f.endswith(".yml"))
    if PREVIEW:
        return preview(cfg, files)
    test_only = bool(cfg.get("test_only"))
    last = last_due_times(files)
    queued, limit = queued_counts(files), int(cfg.get("queue_limit") or 0)
    burst_slots = {}
    held = set()
    keys, accounts, refused = {}, {}, set()
    for lang, var in cfg["keys"].items():
        key = os.environ.get(var, "").strip()
        if key:
            keys[lang] = key
        else:
            log(f"{lang}: no Buffer key yet (secret {var}) - its posts wait")

    def account(lang):
        """The language's Buffer account, opened at the first post of this run that is ready to hand over; None when
        Buffer refuses it. Opening costs 2 API requests (the account's channels). Until Dec 25 2026 every run opened
        both accounts first, also the 11 runs a day with nothing new: 22 requests a day per account, of the 100 a
        day that Buffer's allowance (3,000 per 30 days) gives."""
        if lang not in accounts and lang not in refused:
            try:
                accounts[lang] = Account(keys[lang], lang)
                log(f"{lang}: Buffer channels: " + ", ".join(f"{s} ({c['displayName'] or c['name']})"
                                                            for s, c in accounts[lang].channels.items()))
            except (BufferError, requests.RequestException) as e:
                refused.add(lang)
                log(f"{lang}: Buffer error: {str(e)[:300]}")
        return accounts.get(lang)

    for fn in sorted(files, key=first_due):
        ep = load_yaml(os.path.join(ROOT, "posts", fn))
        slug = fn[:-4]
        st = load_state(slug)
        now_targets = set(ep.get("now") or [])
        for lang in ("en", "ar"):
            if lang not in keys or lang not in ep:
                continue
            if (cfg.get("hold") or {}).get(lang) and not set(ep.get("now") or []) & {f"{lang}.{p}" for p in PLATFORMS}:
                if lang not in held:
                    log(f"{lang}: on hold in config.yml - nothing is posted for this language")
                    held.add(lang)
                continue
            video = ep["video"].get(lang)
            for platform in PLATFORMS:
                tgt = f"{lang}.{platform}"
                done = st["targets"].get(tgt, {})
                if done.get("id"):
                    tag, due = ep.get("refresh_media"), parse_utc(done.get("dueAt"))
                    # `refresh_media: <any new word>` in the posts file: the video was remade after it was handed to Buffer
                    if (tag and done.get("media_tag") != tag and done.get("service") == platform and video
                            and os.path.exists(os.path.join(ROOT, video)) and done.get("status") not in ("sent", "error")
                            and due and due > NOW + dt.timedelta(minutes=5) and account(lang)):
                        refresh_media(account(lang), cfg, ep, slug, tgt, platform, video, done, tag)
                    continue
                if platform == "instagram" and (cfg.get("ig") or {}).get("direct"):
                    continue                                # Instagram goes straight to Meta (scripts/ig.py), not Buffer
                if tgt in (ep.get("hold") or []):           # hold: [en.tiktok, ar.tiktok] keeps those targets back
                    log(f"{slug} {tgt}: on hold in posts/{fn}")
                    continue
                if test_only and tgt not in now_targets:
                    continue
                if not video or not os.path.exists(os.path.join(ROOT, video)):
                    log(f"{slug} {tgt}: waiting for the video {video}")
                    break
                if done.get("tries", 0) >= 3:
                    log(f"{slug} {tgt}: failed 3 times, not retrying (last error: {done.get('error')})")
                    continue
                if limit and tgt not in now_targets and queued.get(tgt, 0) >= limit:
                    log(f"{slug} {tgt}: waits - {limit} posts already queued on this channel (Buffer's limit); "
                        "a later run adds it")
                    continue
                acc = account(lang)                         # only now: this target may really go to Buffer
                if not acc:
                    break                                   # Buffer refused the account in this run (logged once)
                ch, problem = acc.pick(cfg, lang, platform)
                if not ch:
                    log(f"{slug} {tgt}: {problem} - skipped")
                    continue
                text = caption_for(cfg, ep, lang, platform)
                issues = check_post(platform, ep[lang].get("title", ""), text)
                if issues:
                    log(f"{slug} {tgt}: not posted, fix posts/{fn}: " + "; ".join(issues))
                    continue
                url = media_url(cfg, video, slug, tgt)
                inp = {"channelId": ch["id"], "text": text, "schedulingType": "automatic",
                       "assets": acc.video_assets(url, platform, ep.get("cover_ms", 0))}
                if tgt in now_targets and "shareNow" in acc.modes:
                    inp["mode"] = "shareNow"
                    when = None
                else:
                    burst = (cfg.get("burst") or {}).get(lang)
                    if tgt in now_targets:
                        when = NOW + dt.timedelta(minutes=3)
                    elif fixed_time(ep, platform, lang):    # the episode's own time; never less than 2 minutes from now
                        when = max(fixed_time(ep, platform, lang), dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=2))
                    elif burst:          # catch-up: one episode every gap minutes, starting first minutes from now
                        slot = burst_slots.setdefault(lang, {}).setdefault(slug, len(burst_slots[lang]))
                        when = max(NOW + dt.timedelta(minutes=burst.get("first", 6) + burst.get("gap", 5) * slot),
                                   dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=2))
                    else:
                        when = due_time(cfg, lang, ep["date"], last.get(tgt))
                    inp["mode"] = "customScheduled"
                    inp["dueAt"] = when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
                if platform == "youtube":
                    inp["metadata"] = {"youtube": {"title": ep[lang]["title"][:100], "categoryId": str(cfg["youtube"]["categoryId"]),
                                                   "madeForKids": bool(cfg["youtube"].get("madeForKids", False)),
                                                   "notifySubscribers": True}}
                elif platform == "instagram":
                    inp["metadata"] = {"instagram": {"type": acc.reel(), "shouldShareToFeed": True}}
                if platform == "tiktok" and ep.get("brand_organic"):
                    # TikTok's "Your brand" disclosure, for posts about our own games (the clip inbox's rule). It is never
                    # dropped: if Buffer refuses the post with it, the post does not go out without it.
                    inp.setdefault("metadata", {}).setdefault("tiktok", {})["isBrandOrganic"] = True
                # the AI label (AI_LABEL above); `ai_label: false` in the posts file turns it off for one episode
                ai = acc.label_ai(inp, platform) if platform in AI_LABEL and ep.get("ai_label", True) else None
                try:
                    try:
                        post = acc.buf.create_post(inp)
                    except BufferError as e:       # a refusal of the label must never cost the post: once more without it
                        if not ai or not acc.about_the_post(e):
                            raise
                        log(f"{slug} {tgt}: Buffer refused the post with the AI label ({str(e)[:200]}); handing it over without the label")
                        acc.unlabel_ai(inp, platform, ai)
                        ai = None
                        post = acc.buf.create_post(inp)
                    st["targets"][tgt] = {"id": post.get("id"), "channel": ch["id"], "service": platform,
                                          "status": post.get("status"), "dueAt": post.get("dueAt") or inp.get("dueAt"),
                                          "mode": inp["mode"], "created": NOW.isoformat(timespec="seconds")}
                    if "/releases/download/hub-media-" in str(url):     # the store must keep this file until the post is out
                        st["targets"][tgt]["media"] = "store"
                    last[tgt] = when or NOW
                    if when and when > dt.datetime.now(dt.timezone.utc):
                        queued[tgt] = queued.get(tgt, 0) + 1
                    shown = when.strftime("%a %d %b %H:%M %Z") if when else "now"
                    log(f"{slug} {tgt}: scheduled ({shown}) id {post.get('id')}"
                        + (", with the AI label" if ai else ", WITHOUT the AI label" if platform in AI_LABEL else ""))
                except (BufferError, requests.RequestException, RuntimeError) as e:
                    st["targets"][tgt] = {"error": str(e)[:600], "tries": done.get("tries", 0) + 1,
                                          "at": NOW.isoformat(timespec="seconds")}
                    log(f"{slug} {tgt}: FAILED: {str(e)[:300]}")
        save_state(slug, st)
    for lang in keys:
        if lang in accounts:
            log(f"{lang}: {accounts[lang].buf.calls} Buffer API requests this run; allowance left: "
                f"{Buffer.quota.get(lang, 'not reported')}")
        elif lang not in refused:
            log(f"{lang}: nothing to hand over in this run, no Buffer API request")
    save_left()
    with open(os.path.join(ROOT, "state", "last-run.md"), "w", encoding="utf-8") as f:
        f.write(f"# Last posting run {NOW.isoformat(timespec='seconds')}\n\n" + "\n".join(f"- {m}" for m in LOG) + "\n")


if __name__ == "__main__":
    main()
