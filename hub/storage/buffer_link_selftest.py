#!/usr/bin/env python3
"""Self-test of buffer_link_test.py against a made-up Buffer on this machine (127.0.0.1): no network, no real key.

    python hub/storage/buffer_link_selftest.py

The made-up Buffer answers the way the real one did on Dec 13 2026 (its own description of posts, media and
removal; the upload service's status codes), and can be told to misbehave: a key without the upload right, a
link it cannot download, a file that fails, a draft it will not remove. "Media link test" runs this before it
asks the real Buffer anything. Needs requests, like the script it tests.
"""
import base64
import contextlib
import datetime as dt
import hashlib
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = "testkey-0123456789-SECRET"
ORG = "org1234567890"
VIDEO = (b"\x00\x00\x00\x18ftypmp42" + bytes(range(256)) * 40)
MODE = {}
SEEN = {}
DRAFTS = {}


# ---- the made-up Buffer's description of itself (what scripts/buffer.py asks through __type)
def ref(kind, name=None, of=None):
    return {"kind": kind, "name": name, "ofType": of}


def must(t):
    return ref("NON_NULL", None, t)


def many(t):
    return ref("LIST", None, must(t))


def val(name="String"):
    return ref("SCALAR", name)


def field(name, t, **args):
    return {"name": name, "type": t, "args": [{"name": k, "type": v} for k, v in args.items()]}


def shape(kind, name, fields=None, inputs=None, values=None, members=None):
    return {"kind": kind, "name": name, "fields": fields,
            "inputFields": [{"name": k, "type": v} for k, v in (inputs or {}).items()] or None,
            "enumValues": [{"name": v} for v in values or []] or None,
            "possibleTypes": [{"name": m} for m in members or []] or None}


TYPES = {t["name"]: t for t in (
    shape("OBJECT", "Query", [field("posts", must(ref("OBJECT", "PostsResults")), input=must(ref("INPUT_OBJECT", "PostsInput")),
                                    first=val("Int"), after=val())]),
    shape("INPUT_OBJECT", "PostsInput", inputs={"organizationId": must(val("OrganizationId")), "filter": ref("INPUT_OBJECT", "PostsFiltersInput")}),
    shape("INPUT_OBJECT", "PostsFiltersInput", inputs={"status": many(ref("ENUM", "PostStatus")), "channelIds": many(val("ChannelId"))}),
    shape("ENUM", "PostStatus", values=["draft", "error", "needs_approval", "scheduled", "sending", "sent"]),
    shape("OBJECT", "PostsResults", [field("edges", many(ref("OBJECT", "PostsEdge"))), field("pageInfo", must(ref("OBJECT", "PaginationPageInfo")))]),
    shape("OBJECT", "PostsEdge", [field("cursor", must(val())), field("node", must(ref("OBJECT", "Post")))]),
    shape("OBJECT", "PaginationPageInfo", [field("hasNextPage", must(val("Boolean"))), field("endCursor", val())]),
    shape("OBJECT", "Post", [field("id", must(val("PostId"))), field("status", must(ref("ENUM", "PostStatus"))), field("dueAt", val("DateTime")),
                             field("sentAt", val("DateTime")), field("createdAt", must(val("DateTime"))), field("channelId", must(val("ChannelId"))),
                             field("channelService", must(ref("ENUM", "Service"))), field("text", must(val())), field("externalLink", val()),
                             field("error", ref("OBJECT", "PostPublishingError")), field("channel", must(ref("OBJECT", "Channel"))),
                             field("assets", must(many(ref("INTERFACE", "Asset"))))]),
    shape("OBJECT", "PostPublishingError", [field("message", val()), field("supportUrl", val())]),
    shape("OBJECT", "Channel", [field("id", must(val("ChannelId"))), field("name", must(val())), field("displayName", val()),
                                field("service", must(ref("ENUM", "Service")))]),
    shape("OBJECT", "Mutation", [field("createPost", must(ref("UNION", "PostActionPayload")), input=must(ref("INPUT_OBJECT", "CreatePostInput"))),
                                 field("deletePost", must(ref("UNION", "DeletePostPayload")), input=must(ref("INPUT_OBJECT", "DeletePostInput")))]),
    shape("UNION", "PostActionPayload", members=["PostActionSuccess", "InvalidInputError"]),
    shape("OBJECT", "PostActionSuccess", [field("post", must(ref("OBJECT", "Post")))]),
    shape("OBJECT", "InvalidInputError", [field("message", must(val()))]),
    shape("INPUT_OBJECT", "DeletePostInput", inputs={"id": must(val("PostId"))}),
    shape("INTERFACE", "Asset", [field("id", must(val("AssetId"))), field("mimeType", must(val())), field("source", must(val())),
                                 field("status", ref("ENUM", "AssetStatus")), field("thumbnail", val())], members=["ImageAsset", "VideoAsset"]),
    shape("OBJECT", "VideoAsset", [field("id", must(val("AssetId"))), field("mimeType", must(val())), field("source", must(val())),
                                   field("video", must(ref("OBJECT", "VideoDetails")))]),
    shape("OBJECT", "VideoDetails", [field("width", val("Int")), field("height", val("Int")), field("durationMs", val("Int")),
                                     field("isTranscodingRequired", val("Boolean"))]),
)}


STORE_LINK = "https://github.com/o/r/releases/download/hub-media-build-it-2026-12/main__media__ep1-test-en.mp4?v=7&sig=PRIVATE"


def asset(host, dims=True, cover="buffer-media-uploads.s3.amazonaws.com", status="ready", source=None):
    return {"__typename": "VideoAsset", "mimeType": "video/mp4", "status": status, "source": source or f"https://{host}/a/b.mp4?sig=PRIVATE",
            "thumbnail": f"https://{cover}/t.jpg" if cover else None,
            "video": {"width": 1080, "height": 1920, "durationMs": 66000} if dims else {"width": None, "height": None, "durationMs": None}}


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json", headers=()):
        data = body if isinstance(body, bytes) else (json.dumps(body) if not isinstance(body, str) else body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        for k, v in headers:
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def do_HEAD(self):
        self.send(401 if self.path.startswith("/signed/") else 404, "no")

    def do_GET(self):
        if self.path.startswith("/release/"):
            self.send_response(302)
            self.send_header("Location", "/signed/blob?sig=abc")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if self.path.startswith("/signed/"):
            return self.send(200, VIDEO, "application/octet-stream")
        self.send(404, "no")

    def graphql(self, query, var):
        SEEN.setdefault("graphql", []).append(query)
        if "__type(" in query:
            t = TYPES.get(var.get("n"))
            if var.get("n") == "DeletePostInput" and MODE.get("delete_input") == "odd":
                t = dict(t, inputFields=[{"name": "postRef", "type": {"kind": "SCALAR", "name": "String"}},
                                         {"name": "reason", "type": {"kind": "SCALAR", "name": "String"}}])
            return {"data": {"__type": t}}
        if "createPost(" in query:
            SEEN["create"] = var.get("input")
            if MODE.get("create") == "refuse":
                return {"data": {"createPost": {"__typename": "InvalidInputError", "message": "The video URL could not be fetched."}}}
            status = "scheduled" if MODE.get("create") == "not_a_draft" else "draft"
            DRAFTS["post7654321"] = {"id": "post7654321", "status": status, "dueAt": var["input"].get("dueAt"),
                                     "channelService": "tiktok", "text": "SECRET CAPTION", "looks": 0}
            return {"data": {"createPost": {"__typename": "PostActionSuccess",
                                            "post": {"id": "post7654321", "status": status, "dueAt": var["input"].get("dueAt")}}}}
        if "deletePost(" in query:
            m = re.search(r'deletePost\(input: \{ (\w+): "([^"]+)" \}\)', query)
            SEEN["delete"] = m.groups() if m else query
            if MODE.get("delete") == "fails":
                return {"data": {"deletePost": {"__typename": "UnexpectedError"}}}
            DRAFTS.pop(m.group(2), None)
            return {"data": {"deletePost": {"__typename": "DeletePostSuccess"}}}
        if "posts(" in query:
            if MODE.get("posts") == "error":
                return {"errors": [{"message": "posts are closed"}]}
            statuses = re.search(r"status: \[([^\]]*)\]", query).group(1).replace(" ", "").split(",")
            SEEN.setdefault("statuses", []).append(statuses)
            nodes = []
            if "scheduled" in statuses and MODE.get("posts") != "none":
                a = asset(MODE.get("posts", "falaklabs.com"), dims=MODE.get("dims", False), cover=MODE.get("cover"))
                nodes += [{"id": "p1", "status": "scheduled", "dueAt": "2026-12-14T00:00:00.000Z", "channelService": "youtube",
                           "text": "SECRET CAPTION", "assets": [a]},
                          {"id": "p2", "status": "scheduled", "dueAt": "2026-12-14T01:00:00.000Z", "channelService": "tiktok",
                           "text": "SECRET CAPTION", "assets": []}]
                for i, read in enumerate(MODE.get("stored", ())):       # waiting posts that came by a media store link
                    nodes.append({"id": f"s{i}", "status": "scheduled", "dueAt": f"2026-12-15T1{i}:00:00.000Z",
                                  "channelService": "tiktok", "text": "SECRET CAPTION",
                                  "assets": [asset("github.com", dims=read, cover=None, source=STORE_LINK)]})
                for i in range(MODE.get("more", 0)):                    # a long queue
                    nodes.append({"id": f"m{i}", "status": "scheduled", "dueAt": "2026-12-16T00:00:00.000Z", "channelService": "tiktok",
                                  "text": "SECRET CAPTION", "assets": [a]})
            for d in DRAFTS.values():
                if d["status"] in statuses:
                    d["looks"] += 1
                    how = MODE.get("draft", "reads")
                    if how == "reads":
                        a = asset("github.com", dims=d["looks"] >= 2, cover=None)
                    elif how == "cover":
                        a = asset("github.com", dims=False, cover="buffer-media-uploads.s3.amazonaws.com" if d["looks"] >= 2 else None)
                    elif how == "failed":
                        a = asset("github.com", dims=False, cover=None, status="failed" if d["looks"] >= 2 else "processing")
                    else:
                        a = asset("github.com", dims=False, cover=None)
                    nodes.append(dict({k: v for k, v in d.items() if k != "looks"}, assets=[] if how == "nomedia" else [a]))
            return {"data": {"posts": {"edges": [{"node": n} for n in nodes], "pageInfo": {"hasNextPage": False, "endCursor": None}}}}
        if "assets(" in query:
            if MODE.get("poll") == "forbidden":
                return {"errors": [{"message": "missing scope assets:read"}]}
            steps = MODE.setdefault("poll_steps", ["processing", "ready"])
            status = steps.pop(0) if len(steps) > 1 else steps[0]
            return {"data": {"assets": {"edges": [{"node": {"id": "asset123456", "status": status, "type": "video"}}]}}}
        if "channels(" in query:
            chans = [{"id": "chanYT000001", "name": "yt", "displayName": "Private Channel", "service": "youtube", "isQueuePaused": False},
                     {"id": "chanTT000002", "name": "tt", "displayName": "Private Channel", "service": "tiktok", "isQueuePaused": False}]
            return {"data": {"channels": [c for c in chans if MODE.get("channels") != "no_tiktok" or c["service"] != "tiktok"]}}
        if "account {" in query and "organizations" in query:
            return {"data": {"account": {"organizations": [{"id": ORG, "name": "Private Name"}]}}}
        return {"errors": [{"message": "unknown query"}]}

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if self.headers.get("Authorization") != "Bearer " + KEY:
            return self.send(401, {"error": "bad key"})
        if self.path == "/api":
            q = json.loads(raw)
            return self.send(200, self.graphql(q["query"], q.get("variables") or {}), headers=[("RateLimit", '"30d";r=2400;t=1000')])
        if self.path == "/uploads/url":
            SEEN["url_body"] = json.loads(raw)
            SEEN["prefer"] = self.headers.get("Prefer")
            m = MODE.get("link", "200")
            a = {"id": "asset123456", "type": "video", "mimeType": "video/mp4", "size": len(VIDEO), "status": "ready",
                 "source": "https://buffer-media-uploads.s3.amazonaws.com/x/y.mp4?sig=PRIVATE",
                 "video": {"width": 1080, "height": 1920, "durationMs": 66000}}
            answers = {"200": (200, a), "202": (202, {"id": "asset123456", "status": "processing"}),
                       "403": (403, {"error": "insufficient_scope"}),
                       "422": (422, {"error": "This site doesn't allow downloading this file (it answered 401)."}),
                       "failed": (200, dict(a, status="failed"))}
            if m == "500":
                return self.send(500, "upstream exploded " + KEY, "text/plain")
            return self.send(*answers[m])
        if self.path == "/uploads":
            SEEN["tus"] = {k: self.headers.get(k) for k in ("Tus-Resumable", "Content-Type", "Upload-Length", "Upload-Metadata")}
            SEEN["tus_same"] = raw == VIDEO
            if MODE.get("bytes", "201") == "403":
                return self.send(403, "Forbidden", "text/plain")
            return self.send(201, {"id": "asset654321", "type": "video", "mimeType": "video/mp4", "size": len(raw), "status": "ready",
                                   "source": "https://buffer-media-uploads.s3.amazonaws.com/x/z.mp4"})
        self.send(404, "no")


def load():
    spec = importlib.util.spec_from_file_location("buffer_link_test", os.path.join(HERE, "buffer_link_test.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def setup():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    mod = load()
    import buffer as bufferlib
    cache = os.path.join(tempfile.mkdtemp(prefix="buffer-link-selftest-"), "buffer-schema.json")
    bufferlib.API, bufferlib.CACHE = base + "/api", cache      # nothing real is called, nothing in state/ is written
    mod.UPLOADS, mod.KEY = base, KEY
    mod.time.sleep = lambda s: None                            # the waits between looks are not waited out
    return srv, base, mod, bufferlib, cache


def main():
    srv, base, mod, bufferlib, cache = setup()
    link = base + "/release/main__media__test-video.mp4?v=1"
    fails, count = [], [0]

    def check(title, ok, text=""):
        count[0] += 1
        print(("ok   " if ok else "FAIL ") + title)
        if not ok:
            fails.append(title)
            if text:
                print(text)

    def case(title, mode, ask, want, code, also=(), never=()):
        MODE.clear()
        MODE.update(mode)
        SEEN.clear()
        DRAFTS.clear()
        if os.path.exists(cache):                                  # every case reads Buffer's description afresh
            os.remove(cache)
        bufferlib.Buffer._schema = None
        bufferlib.Buffer.quota.clear()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = mod.run(link, "main__media__test-video.mp4", ask.split(","))
        text = out.getvalue()
        got = {ln.split(":")[0].replace("ANSWER ", ""): ln.split(": ", 1)[1].split(" - ")[0]
               for ln in text.splitlines() if ln.startswith("ANSWER ")}
        problems = []
        if got != want:
            problems.append(f"answers {got} != {want}")
        if rc != code:
            problems.append(f"exit {rc} != {code}")
        for bad in (KEY, "SECRET CAPTION", "Private Name", "Private Channel", "sig=PRIVATE", "sig=abc") + tuple(never):
            if bad in text:
                problems.append(f"output shows {bad!r}")
        for needle in also:
            if needle not in text:
                problems.append(f"output lacks {needle!r}")
        check(title + ("" if not problems else " :: " + "; ".join(problems)), not problems, text)
        return text

    # --- the upload service
    t = case("uploads: all yes", {}, "link,bytes", {"link": "YES", "bytes": "YES"}, 0,
             also=("by way of 127.0.0.1 > 127.0.0.1", "type application/octet-stream", "kept on buffer-media-uploads.s3.amazonaws.com",
                   "1080x1920, 66000 ms", "allowance left: RateLimit="))
    body = SEEN.get("url_body") or {}
    meta = dict(p.split(" ", 1) for p in (SEEN.get("tus") or {}).get("Upload-Metadata", "").split(","))
    check("the link request names url, name and organization",
          body == {"url": link, "metadata": {"name": "main__media__test-video.mp4", "organizationId": ORG}})
    check("the link request asks Buffer to wait 60 s", SEEN.get("prefer") == "wait=60")
    check("the bytes request is one tus request", (SEEN.get("tus") or {}).get("Tus-Resumable") == "1.0.0"
          and SEEN["tus"]["Content-Type"] == "application/offset+octet-stream" and SEEN["tus"]["Upload-Length"] == str(len(VIDEO)))
    check("the bytes that reached Buffer are the file", SEEN.get("tus_same") is True)
    check("the upload names file and organization in base64", base64.b64decode(meta.get("filename", "")).decode() == "main__media__test-video.mp4"
          and base64.b64decode(meta.get("organizationId", "")).decode() == ORG)
    check("the sha256 of the downloaded file is printed", hashlib.sha256(VIDEO).hexdigest() in t)
    check("an upload-only run makes no post, reads no posts", not any(("createPost(" in q or "posts(" in q) for q in SEEN.get("graphql", [])))
    case("link is worked on, then ready", {"link": "202"}, "link", {"link": "YES"}, 0, also=("5 s later: processing", "10 s later: ready"))
    case("link is worked on, then failed", {"link": "202", "poll_steps": ["processing", "failed"]}, "link", {"link": "NO"}, 0)
    case("link never gets ready", {"link": "202", "poll_steps": ["processing"]}, "link", {"link": "UNCLEAR"}, 1, also=("60 s later: processing",))
    case("link state cannot be read", {"link": "202", "poll": "forbidden"}, "link", {"link": "UNCLEAR"}, 1, also=("could not be read",))
    case("link answer says failed", {"link": "failed"}, "link", {"link": "NO"}, 0)
    case("the key has no upload right", {"link": "403", "bytes": "403"}, "link,bytes", {"link": "NO RIGHT", "bytes": "NO RIGHT"}, 0,
         also=("insufficient_scope", "assets:write"))
    case("Buffer cannot download the link", {"link": "422"}, "link", {"link": "NO"}, 0, also=("it answered 401",))
    case("upload service breaks", {"link": "500"}, "link", {"link": "UNCLEAR"}, 1, also=("HTTP 500", "upstream exploded ***"))
    # --- the waiting posts
    t = case("posts: the link as given, file not read", {}, "posts", {"posts": "LINK", "looked": "NO"}, 0,
             also=("file on falaklabs.com", "size NonexNone", "cover picture on None", "2 wait at Buffer, with 1 media files"))
    check("the posts query asks for the file, its state, its cover and the video's size and length",
          any("assets { __typename mimeType source status thumbnail ... on VideoAsset { video { width height durationMs } } }" in q
              for q in SEEN.get("graphql", [])), "\n".join(SEEN.get("graphql", [])))
    check("only waiting posts are read", SEEN.get("statuses") == [["scheduled"]])
    case("posts: the link as given, file read (size known)", {"dims": True}, "posts", {"posts": "LINK", "looked": "YES"}, 0,
         also=("size 1080x1920, length 66000 ms",))
    case("posts: the link as given, file read (cover at Buffer)", {"cover": "buffer-media-uploads.s3.amazonaws.com"}, "posts",
         {"posts": "LINK", "looked": "YES"}, 0)
    case("posts: a cover on the link's own host is no sign", {"cover": "falaklabs.com"}, "posts", {"posts": "LINK", "looked": "NO"}, 0)
    case("posts: kept at Buffer", {"posts": "buffer-media-uploads.s3.amazonaws.com", "dims": True}, "posts", {"posts": "BUFFER", "looked": "YES"}, 0)
    check("no store link among them: no word of the store and no third answer", "media store link" not in t)
    case("posts: one came by a media store link and Buffer has read it", {"dims": True, "stored": [True]}, "posts",
         {"posts": "LINK", "looked": "YES", "store": "YES"}, 0,
         also=("tiktok due 2026-12-15T10:00:00.000Z: VideoAsset video/mp4 ready, file on github.com, size 1080x1920, length 66000 ms, "
               "cover picture on None, a media store link (main__media__ep1-test-en.mp4)", "3 wait at Buffer, with 2 media files",
               "1 waiting video(s) came by a media store link, and Buffer has read each of them"), never=("v=7",))
    case("posts: two came by a media store link and Buffer has not read one", {"dims": True, "stored": [True, False]}, "posts",
         {"posts": "LINK", "looked": "UNCLEAR", "store": "NO"}, 1, also=("for 1 of them",))
    t = case("posts: a long queue is shown up to 40 videos", {"dims": True, "more": 44, "stored": [True]}, "posts",
             {"posts": "LINK", "looked": "YES", "store": "YES"}, 0,
             also=("47 wait at Buffer, with 46 media files", "(6 more media files are not shown)"))
    check("40 lines of videos, the store link among them", t.count(": VideoAsset ") == 40 and t.count("a media store link (") == 1)
    check("only the store's own file name counts as a store link",
          mod.store_file(STORE_LINK) == "main__media__ep1-test-en.mp4"
          and mod.store_file("https://github.com/o/r/releases/download/v1.0/app.mp4") is None
          and mod.store_file("https://github.com/o/r/releases/download/hub-media-build-it-2026-12/a/b.mp4") is None
          and mod.store_file("https://falaklabs.com/media/ep1.mp4") is None and mod.store_file(None) is None
          and mod.store_file("http://[bad") is None)
    case("posts: none waiting", {"posts": "none"}, "posts", {"posts": "UNCLEAR"}, 1)
    case("posts: cannot be read", {"posts": "error"}, "posts", {"posts": "UNCLEAR"}, 1)
    # --- the draft
    t = case("draft: Buffer reads the file", {}, "draft", {"draft": "YES"}, 0,
             also=("state draft", "5 s later: post state draft", "10 s later: post state draft", "size 1080x1920", "draft: removed again",
                   "DeletePostSuccess"))
    inp = SEEN.get("create") or {}
    due = dt.datetime.strptime(inp.get("dueAt", "2000-01-01T00:00:00.000Z"), "%Y-%m-%dT%H:%M:%S.000Z").replace(tzinfo=dt.timezone.utc)
    days = (due - dt.datetime.now(dt.timezone.utc)).total_seconds() / 86400
    check("the draft is a draft, on the TikTok channel, with the link inside, dated four weeks ahead",
          inp.get("saveToDraft") is True and inp.get("channelId") == "chanTT000002" and inp.get("mode") == "customScheduled"
          and inp.get("assets") == [{"video": {"url": link}}] and 27.9 < days < 28.1 and inp.get("schedulingType") == "automatic"
          and inp.get("text") == "Hub link test. Not for posting.", json.dumps(inp))
    check("the draft is removed by its id and is gone", SEEN.get("delete") == ("id", "post7654321") and not DRAFTS)
    case("draft: Buffer makes a cover of its own", {"draft": "cover"}, "draft", {"draft": "YES"}, 0, also=("draft: removed again",))
    case("draft: no sign that Buffer read the file", {"draft": "blind"}, "draft", {"draft": "UNCLEAR"}, 1,
         also=("40 s later", "draft: removed again", "no sign that it read the file"))
    check("a draft without an answer is removed too", not DRAFTS)
    case("draft: the video fails at Buffer", {"draft": "failed"}, "draft", {"draft": "NO"}, 0, also=("marked its video as failed", "draft: removed again"))
    check("a failed draft is removed too", not DRAFTS)
    case("draft: no media shown on it", {"draft": "nomedia"}, "draft", {"draft": "UNCLEAR"}, 1, also=("no media on the draft", "draft: removed again"))
    case("draft: Buffer makes none", {"create": "refuse"}, "draft", {"draft": "REFUSED"}, 0, also=("could not be fetched",), never=("removed again",))
    check("a refused draft leaves nothing and nothing is removed", not DRAFTS and "delete" not in SEEN)
    case("draft: Buffer takes it as a normal post", {"create": "not_a_draft"}, "draft", {"draft": "YES"}, 0,
         also=("state scheduled", "draft: removed again"))
    check("a draft that became a normal post is removed too", not DRAFTS and SEEN.get("statuses", [])[:1] == [["draft", "scheduled"]])
    case("draft: the removal fails", {"delete": "fails"}, "draft", {"draft": "YES", "cleanup": "UNCLEAR"}, 1,
         also=("STILL AT BUFFER", "UnexpectedError"))
    check("the draft that could not be removed is the only thing left", list(DRAFTS) == ["post7654321"])
    case("draft: no channel of that kind", {"channels": "no_tiktok"}, "draft", {"draft": "UNCLEAR"}, 1, also=("no tiktok channel",))
    check("without a channel no draft is made", "create" not in SEEN and not DRAFTS)
    case("draft: the removal is not understood", {"delete_input": "odd"}, "draft", {"draft": "UNCLEAR"}, 1, also=("no draft was made",))
    check("without a known removal no draft is made", "create" not in SEEN and not DRAFTS)
    case("everything at once", {"link": "403", "bytes": "403"}, "link,bytes,posts,draft",
         {"link": "NO RIGHT", "bytes": "NO RIGHT", "posts": "LINK", "looked": "NO", "draft": "YES"}, 0)
    # --- a wrong key: Buffer's API refuses it before anything else
    mod.KEY = "another-key-that-is-wrong"
    MODE.clear()
    DRAFTS.clear()
    bufferlib.Buffer._schema = None
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = mod.run(link, "x.mp4", ["link", "bytes", "posts", "draft"])
    check("a refused key ends the test at once", rc == 1 and "did not list" in out.getvalue() and "another-key" not in out.getvalue()
          and not DRAFTS, out.getvalue())
    # --- the command line
    for argv, env, code, words in ((["--url", link], {}, 2, "no Buffer key"),
                                   (["--url", "http://x/y.mp4"], {"BUFFER_KEY": KEY}, 2, "https"),
                                   (["--url", "https://x/y"], {"BUFFER_KEY": KEY}, 2, "video ending"),
                                   (["--url", "https://x/y.mp4", "--ask", "link,post"], {"BUFFER_KEY": KEY}, 2, "--ask takes"),
                                   (["--url", "https://x/y.mp4", "--ask", ""], {"BUFFER_KEY": KEY}, 2, "--ask takes"),
                                   (["--url", "https://x/y.mp4", "--ask", "draft", "--service", "facebook"], {"BUFFER_KEY": KEY}, 2, "--service")):
        old_argv = sys.argv
        sys.argv = ["buffer_link_test.py"] + argv
        os.environ.pop("BUFFER_KEY", None)
        os.environ.update(env)
        mod.KEY = ""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = mod.main()
        sys.argv = old_argv
        os.environ.pop("BUFFER_KEY", None)
        check(f"command line {' '.join(argv[2:]) or '(no key)'}: exit {code}", rc == code and words in out.getvalue(), out.getvalue())
    srv.shutdown()
    print(f"\n{count[0] - len(fails)} of {count[0]} checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
