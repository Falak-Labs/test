#!/usr/bin/env python3
"""Can Buffer take a video from the media store? Creates no post, no draft and no idea, and publishes nothing.

Buffer keeps every video it posts on its own servers. Since November 2026 a file can be handed to its upload
service ahead of the post (https://developers.buffer.com/guides/hosting-media), and a post then names the stored
file instead of a link. This test asks that service two questions:

  link    Buffer downloads the file from a public link (POST https://uploads.buffer.com/uploads/url).
          The question for the media store: a GitHub release link answers 302, and the bytes then come as
          application/octet-stream from a signed address that refuses a HEAD request.
  bytes   the runner hands Buffer the file's bytes itself (POST https://uploads.buffer.com/uploads), so that
          no public link is needed at all. Asked only with --bytes.

Each "yes" leaves one stored file at Buffer that belongs to no post; Buffer removes such a file by itself after
seven days. A key made before uploads existed lacks the "assets:write" right: Buffer then answers 403 and the test
says so (the Build-It English key on Dec 13 2026: "insufficient_scope" for both).

Two more parts need no such right, because they use what the posters use every day:

  posts   only reads: where is the video of the posts that wait at Buffer now (they were handed over with a link
          inside the post), and has Buffer already looked inside the file (its size, its length, a cover picture)?
          A waiting video that came by a media store link is marked with the store's file name, and gets an
          answer of its own ("store": has Buffer read each of them?).
  draft   hands Buffer a DRAFT with the link inside the post, reads what Buffer makes of the file, and removes
          the draft again. A draft is never sent. It is dated four weeks ahead as well, so that even a draft
          that Buffer took as a normal post could not go out before the test has removed it.

    BUFFER_KEY=... python hub/storage/buffer_link_test.py --url URL [--ask link,bytes,posts,draft] [--service tiktok]

Prints facts only: never the key, no captions, and of an address only its host (of a media store link also the
store's own file name, which is the public path of the video). It ends with one "ANSWER" line per question and
exits 1 when a question got no clear answer or a draft could not be removed.
"""
import argparse
import base64
import datetime as dt
import hashlib
import os
import re
import sys
import tempfile
import time
import urllib.parse

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "scripts"))
from buffer import Buffer, BufferError, unwrap  # noqa: E402

UPLOADS = "https://uploads.buffer.com"
VIDEO_NAME = re.compile(r"\.(mp4|mov|m4v|avi|webm)$", re.I)
SAFE_ID = re.compile(r"[0-9A-Za-z_-]{6,80}")
STORE_FILE = re.compile(r"/releases/download/hub-media-[a-z0-9-]+/([0-9A-Za-z._-]{1,200})$")    # hub/storage/media_store.py
WAITS = (5, 10, 20, 40, 60)             # seconds between looks at a file Buffer is still working on
DRAFT_TEXT = "Hub link test. Not for posting."
KEY = ""


def say(text=""):
    text = str(text)
    print(text.replace(KEY, "***") if KEY else text, flush=True)


def host_of(url):
    try:
        return urllib.parse.urlsplit(str(url)).hostname or "?"
    except ValueError:
        return "?"


def store_file(url):
    """The store's file name when the address is a media store link (hub/storage/media_store.py), else None."""
    try:
        m = STORE_FILE.search(urllib.parse.urlsplit(str(url or "")).path)
    except ValueError:
        return None
    return m.group(1) if m else None


def at_buffer(host):
    """Buffer's own storage (buffer-media-uploads.s3.amazonaws.com, *.buffer.com), not the link a post was given."""
    return "buffer" in host.lower()


class Reader(Buffer):
    """The posters' own client (scripts/buffer.py); it also reads where the media of a listed post is kept."""

    def plain(self, type_name, wanted):
        """The wanted fields of a type that are plain values and need no argument."""
        return [g["name"] for g in self.type(type_name).get("fields") or []
                if g["name"] in wanted and unwrap(g["type"])["kind"] in ("SCALAR", "ENUM")
                and not any(a["type"]["kind"] == "NON_NULL" for a in g.get("args") or [])]

    def media_part(self, type_name):
        f = self.field(type_name, "assets")
        t = unwrap(f["type"]) if f else None
        if not t or t.get("kind") not in ("OBJECT", "INTERFACE"):
            return ""
        part = " ".join(self.plain(t["name"], ("mimeType", "source", "status", "thumbnail")))
        for member in [m["name"] for m in self.type(t["name"]).get("possibleTypes") or []] or [t["name"]]:
            vf = self.field(member, "video") if "video" in member.lower() else None
            vt = unwrap(vf["type"]) if vf else None
            inner = self.plain(vt["name"], ("width", "height", "durationMs")) if vt and vt.get("kind") == "OBJECT" else []
            if inner:
                part += " ... on %s { video { %s } }" % (member, " ".join(inner))
        return "assets { __typename %s }" % part

    def removal_field(self):
        """The name of the one value deletePost wants (the post's id), read from Buffer's own description of it."""
        mf = self.field("Mutation", "deletePost")
        arg = next((a for a in (mf or {}).get("args") or [] if a["name"] == "input"), None)
        fields = (self.type(unwrap(arg["type"])["name"]).get("inputFields") or []) if arg else []
        names = [f["name"] for f in fields]
        if "id" in names:
            return "id"
        if len(names) == 1:
            return names[0]
        raise BufferError(f"deletePost takes {names or 'no input this test knows'}: not removing by guesswork")

    def selection(self, type_name, wanted, depth=0):
        sel = super().selection(type_name, wanted, depth)
        if depth == 0 and wanted and "assets" in wanted:
            sel = (sel + " " + self.media_part(type_name)).strip()
        return sel


def link_facts(url):
    """What the runner itself gets from the link: the hosts on the way, the status, the type and size announced."""
    try:
        with requests.get(url, stream=True, allow_redirects=True, timeout=60) as r:
            hosts = [host_of(h.url) for h in r.history] + [host_of(r.url)]
            say(f"the link, read from the runner: HTTP {r.status_code} by way of {' > '.join(hosts)}, "
                f"type {r.headers.get('content-type')}, {r.headers.get('content-length')} bytes announced")
    except requests.RequestException as e:
        say(f"the link, read from the runner: no answer ({type(e).__name__})")


def fetch(url, folder):
    """The file behind the link, saved on the runner: (path, bytes, sha256)."""
    path = os.path.join(folder, "video.bin")
    digest, size = hashlib.sha256(), 0
    with requests.get(url, stream=True, allow_redirects=True, timeout=120) as r:
        r.raise_for_status()
        with open(path, "wb") as f:
            for part in r.iter_content(1 << 20):
                size += len(part)
                if size > 300 * 1024 * 1024:
                    raise RuntimeError("the file is larger than 300 MB: not a test video")
                digest.update(part)
                f.write(part)
    return path, size, digest.hexdigest()


def body_of(r):
    try:
        body = r.json()
    except ValueError:
        body = None
    return body if isinstance(body, dict) else {"message": (r.text or "").strip()[:300]}


def facts(body):
    """The few facts of an upload answer that are useful and safe to print."""
    out = [f"{k} {body[k]}" for k in ("type", "mimeType", "size", "status") if body.get(k) is not None]
    video = body.get("video")
    if isinstance(video, dict):
        out.append(f"{video.get('width')}x{video.get('height')}, {video.get('durationMs')} ms")
    if body.get("source"):
        out.append("kept on " + host_of(body["source"]))
    out += [f"{k}: {str(body[k])[:300]}" for k in ("error", "message") if body.get(k)]
    return ", ".join(out) or "an empty answer"


def wait_ready(buf, org, asset_id):
    """Look at a file Buffer is still working on until it is ready or failed: the last state seen, or None."""
    if not SAFE_ID.fullmatch(str(asset_id)) or not SAFE_ID.fullmatch(str(org)):
        say("  Buffer gave no usable id for the file, so its state cannot be read")
        return None
    status = "processing"
    for pause in WAITS:
        time.sleep(pause)
        try:
            d = buf.q('query { assets(input: { organizationId: "%s", ids: ["%s"] }) '
                      "{ edges { node { id status type } } } }" % (org, asset_id))
        except (BufferError, requests.RequestException) as e:
            say(f"  the file's state could not be read: {str(e)[:200]}")
            return None
        nodes = [e.get("node") or {} for e in (d.get("assets") or {}).get("edges") or []]
        status = (nodes[0].get("status") if nodes else None) or "not listed"
        say(f"  {pause} s later: {status}")
        if status in ("ready", "failed"):
            break
    return status


def judge(buf, org, r, what):
    """One upload answer as (answer, why): answer is yes, no, no right or unclear."""
    body = body_of(r)
    seen = facts(body)
    say(f"{what}: Buffer answered HTTP {r.status_code} ({seen})")
    if r.status_code in (401, 403):
        why = ("Buffer does not accept this key for uploads (401)" if r.status_code == 401 else
               "this key may not upload (403: it lacks the assets:write right, or its account may not upload here)")
        return "no right", why
    if r.status_code == 422:
        return "no", f"Buffer could not take the file (422: {body.get('error') or body.get('message') or 'no reason given'})"
    if r.status_code in (200, 201, 202):
        status = body.get("status")
        if status != "ready" and (status in ("processing", None) and body.get("id")):
            status = wait_ready(buf, org, body["id"])
        if status == "ready":
            return "yes", f"Buffer holds the file ({seen})"
        if status == "failed":
            return "no", "Buffer took the request, then marked the file as failed"
        return "unclear", f"Buffer took the request, but the file's last known state is {status or 'unknown'}"
    return "unclear", f"HTTP {r.status_code} from Buffer's upload service ({seen})"


def ask_link(buf, org, url, name, wait=60):
    try:
        r = requests.post(UPLOADS + "/uploads/url", timeout=wait + 60,
                          headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
                                   "Prefer": f"wait={wait}"},
                          json={"url": url, "metadata": {"name": name, "organizationId": org}})
    except requests.RequestException as e:
        return "unclear", f"no answer from Buffer's upload service ({type(e).__name__})"
    return judge(buf, org, r, "link")


def ask_bytes(buf, org, path, name):
    size = os.path.getsize(path)
    meta = ",".join(f"{k} {base64.b64encode(v.encode()).decode()}" for k, v in (("filename", name), ("organizationId", org)))
    try:
        with open(path, "rb") as f:
            r = requests.post(UPLOADS + "/uploads", data=f, timeout=600,
                              headers={"Authorization": f"Bearer {KEY}", "Tus-Resumable": "1.0.0",
                                       "Content-Type": "application/offset+octet-stream",
                                       "Upload-Length": str(size), "Upload-Metadata": meta})
    except requests.RequestException as e:
        return "unclear", f"no answer from Buffer's upload service ({type(e).__name__})"
    return judge(buf, org, r, "bytes")


def media_facts(a):
    """One media file of a post as Buffer shows it: (words, host of the file, has Buffer looked inside it)."""
    video = a.get("video") if isinstance(a.get("video"), dict) else {}
    known = [video.get(k) for k in ("width", "height", "durationMs")]
    host = host_of(a.get("source") or "")
    cover = host_of(a["thumbnail"]) if a.get("thumbnail") else None
    looked = any(isinstance(v, (int, float)) and v > 0 for v in known) or bool(cover and at_buffer(cover))
    words = (f"{a.get('__typename')} {a.get('mimeType')} {a.get('status') or 'no state'}, file on {host}, "
             f"size {known[0]}x{known[1]}, length {known[2]} ms, cover picture on {cover}")
    return words, host, looked


def read_posts(buf, org, most=40):
    """Where the media of the waiting posts is, and whether Buffer has looked inside it: two answers. A third,
    "store", when a waiting video came by a media store link: has Buffer read each of those?"""
    try:
        posts = buf.posts(org, ["scheduled"], extra=("assets",))
    except (BufferError, requests.RequestException, KeyError, TypeError, StopIteration) as e:
        return {"posts": ("unclear", f"the waiting posts could not be read ({str(e)[:200]})")}
    media = [(p, a) for p in posts for a in p.get("assets") or []]
    say(f"posts: {len(posts)} wait at Buffer, with {len(media)} media files")
    hosts, looked, stored = set(), [], []
    for p, a in media[:most]:
        words, host, seen = media_facts(a)
        hosts.add(host)
        looked.append(seen)
        name = store_file(a.get("source"))
        if name:
            stored.append(seen)
            words += f", a media store link ({name})"
        say(f"  {p.get('channelService')} due {p.get('dueAt')}: {words}")
    if len(media) > most:
        say(f"  ({len(media) - most} more media files are not shown)")
    if not hosts:
        return {"posts": ("unclear", "no waiting post with media to look at right now")}
    given = sorted(h for h in hosts if not at_buffer(h))
    if given:
        where = "link", f"a waiting post names the link it was given as its file ({', '.join(given)}): Buffer reads it again to send"
    else:
        where = "buffer", f"waiting posts keep their video on Buffer's side ({', '.join(sorted(hosts))})"
    if all(looked):
        inside = "yes", "Buffer knows the size, the length or a cover picture of a waiting video: it read the file at the handover"
    elif not any(looked):
        inside = "no", "Buffer shows no size, length or cover picture of its own for a waiting video: no sign that it read the file"
    else:
        inside = "unclear", "Buffer has looked inside some waiting videos and not others"
    answers = {"posts": where, "looked": inside}
    if stored:
        n, unread = len(stored), stored.count(False)
        answers["store"] = (("yes", f"{n} waiting video(s) came by a media store link, and Buffer has read each of them") if not unread else
                            ("no", f"{n} waiting video(s) came by a media store link, and Buffer shows no size, length or cover "
                                   f"picture of its own for {unread} of them"))
    return answers


def listed(buf, org, post_id):
    """The post as Buffer lists it among drafts and waiting posts, or None."""
    for p in buf.posts(org, ["draft", "scheduled"], extra=("assets",)):
        if p.get("id") == post_id:
            return p
    return None


def remove_draft(buf, org, post_id, field):
    """Remove the test's own draft and look that it is gone: True, or False with the draft still listed."""
    try:
        d = buf.q('mutation { deletePost(input: { %s: "%s" }) { __typename } }' % (field, post_id))
        say(f"draft: Buffer answered the removal with {(d.get('deletePost') or {}).get('__typename')}")
    except (BufferError, requests.RequestException) as e:
        say(f"draft: the removal was refused ({str(e)[:300]})")
    try:
        return listed(buf, org, post_id) is None
    except (BufferError, requests.RequestException, KeyError, TypeError, StopIteration) as e:
        say(f"draft: the list could not be read after the removal ({str(e)[:200]})")
        return False


def ask_draft(buf, org, url, service):
    """A draft with the link inside the post, read back and removed: {"draft": (answer, why)}."""
    try:
        channel = next((c for c in buf.channels() if c.get("organizationId") == org
                        and str(c.get("service")).lower() == service), None)
    except (BufferError, requests.RequestException) as e:
        return {"draft": ("unclear", f"the channels could not be read ({str(e)[:200]})")}
    if not channel:
        return {"draft": ("unclear", f"this Buffer account has no {service} channel")}
    try:
        field = buf.removal_field()          # before any draft exists: no draft that could not be removed again
    except (BufferError, requests.RequestException, KeyError, TypeError) as e:
        return {"draft": ("unclear", f"no draft was made, because its removal is not understood ({str(e)[:200]})")}
    due = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=28)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    inp = {"channelId": channel["id"], "text": DRAFT_TEXT, "schedulingType": "automatic", "mode": "customScheduled",
           "dueAt": due, "saveToDraft": True, "assets": [{"video": {"url": url}}]}
    try:
        post = buf.create_post(inp)
    except (BufferError, requests.RequestException) as e:
        return {"draft": ("refused", f"Buffer made no draft with this link ({str(e)[:300]})")}
    post_id = str(post.get("id") or "")
    say(f"draft: Buffer made it on the {service} channel, state {post.get('status')}, dated {post.get('dueAt')}")
    if not SAFE_ID.fullmatch(post_id):
        return {"draft": ("unclear", "Buffer made a draft but gave no usable id: LOOK FOR IT IN BUFFER AND REMOVE IT BY HAND")}
    answer = ("unclear", "the draft could not be read back")
    try:
        for pause in WAITS[:4]:
            time.sleep(pause)
            p = listed(buf, org, post_id)
            media = (p or {}).get("assets") or []
            if not p or not media:
                say(f"  {pause} s later: {'no media on the draft' if p else 'the draft is not listed'}")
                continue
            words, host, looked = media_facts(media[0])
            state = media[0].get("status")
            say(f"  {pause} s later: post state {p.get('status')}; {words}")
            if state == "failed":
                answer = ("no", "Buffer took the draft, then marked its video as failed")
                break
            if looked:
                answer = ("yes", f"Buffer read the video behind the link ({words})")
                break
            answer = ("unclear", f"Buffer took the draft and shows no sign that it read the file ({words})")
    except (BufferError, requests.RequestException, KeyError, TypeError, StopIteration) as e:
        answer = ("unclear", f"the draft could not be read back ({str(e)[:200]})")
    finally:
        gone = remove_draft(buf, org, post_id, field)
        say("draft: removed again" if gone else "draft: STILL AT BUFFER, remove it by hand (it is a draft and is never sent)")
    return {"draft": answer} if gone else {"draft": answer, "cleanup": ("unclear", "the test's draft is still at Buffer")}


def run(url, name, ask, service="tiktok"):
    buf = Reader(KEY, "test")
    try:
        orgs = buf.organizations()
    except (BufferError, requests.RequestException) as e:
        say(f"Buffer did not list the account's organizations: {str(e)[:200]}")
        return 1
    if not orgs:
        say("the Buffer account has no organization")
        return 1
    org = orgs[0]["id"]
    say(f"Buffer account: {len(orgs)} organization(s), testing in the first")
    say(f"link tested: {url}")
    link_facts(url)
    answers = {}
    if "link" in ask:
        answers["link"] = ask_link(buf, org, url, name)
    if "bytes" in ask:
        try:
            with tempfile.TemporaryDirectory() as folder:
                path, size, sha = fetch(url, folder)
                say(f"bytes: the runner downloaded {size} bytes, sha256 {sha}")
                answers["bytes"] = ask_bytes(buf, org, path, name)
        except (requests.RequestException, RuntimeError, OSError) as e:
            answers["bytes"] = ("unclear", f"the runner could not get the file itself ({type(e).__name__})")
    if "posts" in ask:
        answers.update(read_posts(buf, org))
    if "draft" in ask:
        answers.update(ask_draft(buf, org, url, service))
    say()
    for question, (answer, why) in answers.items():
        say(f"ANSWER {question}: {answer.upper()} - {why}")
    say(f"Buffer API requests used by this test: {buf.calls}; allowance left: {Buffer.quota.get('test', 'not reported')}")
    return 1 if any(answer == "unclear" for answer, _ in answers.values()) else 0


def main():
    global KEY
    ap = argparse.ArgumentParser(description="Can Buffer take a video from the media store? Creates no post.")
    ap.add_argument("--url", required=True, help="the public link to test, for example a media store link")
    ap.add_argument("--name", help="the file name given to Buffer (default: the link's own file name)")
    ap.add_argument("--ask", default="link,bytes,posts", help="what to ask, of: link, bytes, posts, draft")
    ap.add_argument("--service", default="tiktok", help="the channel a draft is made on (tiktok, youtube, instagram)")
    a = ap.parse_args()
    ask = [w for w in re.split(r"[,\s]+", a.ask.strip().lower()) if w]
    if not ask or set(ask) - {"link", "bytes", "posts", "draft"}:
        print("--ask takes a list of: link, bytes, posts, draft")
        return 2
    if a.service.lower() not in ("tiktok", "youtube", "instagram"):
        print("--service is one of: tiktok, youtube, instagram")
        return 2
    KEY = (os.environ.get("BUFFER_KEY") or "").strip()
    if not KEY:
        print("no Buffer key (BUFFER_KEY)")
        return 2
    if not a.url.startswith("https://"):
        print("--url must be an https link")
        return 2
    name = a.name or os.path.basename(urllib.parse.urlsplit(a.url).path)
    if not VIDEO_NAME.search(name):
        print(f"the file name {name!r} has no video ending (mp4, mov, m4v, avi, webm): pass --name")
        return 2
    return run(a.url, name, ask, a.service.lower())


if __name__ == "__main__":
    sys.exit(main())
