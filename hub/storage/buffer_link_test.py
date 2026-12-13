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
seven days. A key made before uploads existed may lack the "assets:write" right: Buffer then answers 403 and the
test says so. With --read-posts a third part only reads: where Buffer keeps the video of the posts that wait there
now and were handed over the old way, with a link inside the post.

    BUFFER_KEY=... python hub/storage/buffer_link_test.py --url URL [--bytes] [--read-posts]

Prints facts only: never the key, no captions, and of an address at Buffer only its host. It ends with one
"ANSWER" line per question and exits 1 when a question got no clear answer.
"""
import argparse
import base64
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
WAITS = (5, 10, 20, 40, 60)             # seconds between looks at a file Buffer is still working on
GITHUB_HOSTS = ("github.com", "githubusercontent.com", "github.io")
KEY = ""


def say(text=""):
    text = str(text)
    print(text.replace(KEY, "***") if KEY else text, flush=True)


def host_of(url):
    try:
        return urllib.parse.urlsplit(str(url)).hostname or "?"
    except ValueError:
        return "?"


def on_github(host):
    return any(host == h or host.endswith("." + h) for h in GITHUB_HOSTS)


class Reader(Buffer):
    """The posters' own client (scripts/buffer.py); it also reads where the media of a listed post is kept."""

    def media_part(self, type_name):
        f = self.field(type_name, "assets")
        t = unwrap(f["type"]) if f else None
        if not t or t.get("kind") not in ("OBJECT", "INTERFACE"):
            return ""
        names = [g["name"] for g in self.type(t["name"]).get("fields") or []
                 if g["name"] in ("mimeType", "source", "status") and unwrap(g["type"])["kind"] in ("SCALAR", "ENUM")
                 and not any(a["type"]["kind"] == "NON_NULL" for a in g.get("args") or [])]
        return "assets { __typename %s }" % " ".join(names)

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


def read_posts(buf, org, most=8):
    """Where Buffer keeps the media of the posts that wait there now (they were handed over with a link)."""
    try:
        posts = buf.posts(org, ["scheduled"], extra=("assets",))
    except (BufferError, requests.RequestException, KeyError, TypeError, StopIteration) as e:
        return "unclear", f"the waiting posts could not be read ({str(e)[:200]})"
    media = [(p, a) for p in posts for a in p.get("assets") or []]
    say(f"posts: {len(posts)} wait at Buffer, with {len(media)} media files")
    hosts = set()
    for p, a in media[:most]:
        host = host_of(a.get("source") or "")
        hosts.add(host)
        say(f"  {p.get('channelService')} due {p.get('dueAt')}: {a.get('__typename')} {a.get('mimeType')} "
            f"{a.get('status') or ''} kept on {host}")
    if not hosts:
        return "unclear", "no waiting post with media to look at right now"
    ours = sorted(h for h in hosts if on_github(h))
    if ours:
        return "link", f"a waiting post still points at the link it was given ({', '.join(ours)})"
    return "buffer", f"waiting posts keep their video on Buffer's side ({', '.join(sorted(hosts))})"


def run(url, name, with_bytes, with_posts):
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
    answers = {"link": ask_link(buf, org, url, name)}
    if with_bytes:
        try:
            with tempfile.TemporaryDirectory() as folder:
                path, size, sha = fetch(url, folder)
                say(f"bytes: the runner downloaded {size} bytes, sha256 {sha}")
                answers["bytes"] = ask_bytes(buf, org, path, name)
        except (requests.RequestException, RuntimeError, OSError) as e:
            answers["bytes"] = ("unclear", f"the runner could not get the file itself ({type(e).__name__})")
    if with_posts:
        answers["posts"] = read_posts(buf, org)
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
    ap.add_argument("--bytes", action="store_true", help="also hand Buffer the file's bytes from the runner")
    ap.add_argument("--read-posts", action="store_true", help="also read where Buffer keeps the media of waiting posts")
    a = ap.parse_args()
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
    return run(a.url, name, a.bytes, a.read_posts)


if __name__ == "__main__":
    sys.exit(main())
