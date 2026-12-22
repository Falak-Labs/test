#!/usr/bin/env python3
"""Self-test of store_links.py and of the poster that asks it (Build-It's scripts/post.py), on this machine only.

    python3 hub/storage/store_links_selftest.py

A made-up GitHub on 127.0.0.1 lists a media store, forwards a store link to a signed address the way the real one
does (302, then the bytes; a HEAD there answers 401) and serves the old Pages and raw links. A made-up Buffer takes
the posts of whole posting runs. Both can be told to misbehave. No network, no real token or key, and nothing is
written outside a temporary folder. Needs requests and pyyaml, like the poster it tests.
"""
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
from urllib.parse import parse_qs, urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TOKEN = "ghs_selftest0123456789SECRET"
KEYS = {"BUFFER_KEY_EN": "bufkey-en-0123456789-SECRET", "BUFFER_KEY_AR": "bufkey-ar-0123456789-SECRET"}
TAG, OLDER, OTHER = "hub-media-build-it-2026-12", "hub-media-build-it-2026-11", "hub-media-yallah-say-2026-12"
EN1, AR1, EN2, AR2 = ("media/epT1-thing-en.mp4", "media/epT1-thing-ar.mp4", "media/epT2-other-en.mp4",
                      "media/epT2-other-ar.mp4")
MODE, HITS, POSTS, RELEASES, BLOBS, SITE, BASE, TMP = {}, [], [], [], {}, {}, [""], [None]
RESULTS = []


def video(n, more=0):
    return b"\x00\x00\x00\x18ftypmp42" + bytes([n]) * (5000 + more)


# ---- what the made-up Buffer says about itself (scripts/buffer.py asks through __type; shapes as of Dec 11 2026)
def ref(kind, name=None, of=None):
    return {"kind": kind, "name": name, "ofType": of}


def must(t):
    return ref("NON_NULL", None, t)


def val(name="String"):
    return ref("SCALAR", name)


def shape(kind, name, fields=None, inputs=None, values=None, members=None):
    return {"kind": kind, "name": name,
            "fields": [{"name": k, "type": t, "args": [{"name": a, "type": at} for a, at in args.items()]}
                       for k, (t, args) in (fields or {}).items()] or None,
            "inputFields": [{"name": k, "type": v} for k, v in (inputs or {}).items()] or None,
            "enumValues": [{"name": v} for v in values or []] or None,
            "possibleTypes": [{"name": m} for m in members or []] or None}


TYPES = {t["name"]: t for t in (
    shape("OBJECT", "Mutation", {"createPost": (must(ref("UNION", "PostActionPayload")),
                                                {"input": must(ref("INPUT_OBJECT", "CreatePostInput"))})}),
    shape("INPUT_OBJECT", "CreatePostInput", inputs={
        "assets": must(ref("LIST", None, must(ref("INPUT_OBJECT", "AssetInput")))), "channelId": must(val("ChannelId")),
        "dueAt": val("DateTime"), "metadata": ref("INPUT_OBJECT", "PostInputMetaData"), "mode": must(ref("ENUM", "ShareMode")),
        "saveToDraft": val("Boolean"), "schedulingType": must(ref("ENUM", "SchedulingType")), "text": val()}),
    shape("INPUT_OBJECT", "AssetInput", inputs={"document": ref("INPUT_OBJECT", "DocumentAssetInput"),
                                                "image": ref("INPUT_OBJECT", "ImageAssetInput"),
                                                "video": ref("INPUT_OBJECT", "VideoAssetInput")}),
    shape("INPUT_OBJECT", "VideoAssetInput", inputs={"id": val("AssetId"), "metadata": ref("INPUT_OBJECT", "VideoMetadataInput"),
                                                     "thumbnailUrl": val(), "url": val()}),
    shape("ENUM", "ShareMode", values=["addToQueue", "customScheduled", "shareNext", "shareNow"]),
    shape("ENUM", "PostType", values=["carousel", "post", "reel", "short", "story"]),
    shape("UNION", "PostActionPayload", members=["PostActionSuccess", "InvalidInputError"]),
    shape("OBJECT", "PostActionSuccess", {"post": (must(ref("OBJECT", "Post")), {})}),
    shape("OBJECT", "InvalidInputError", {"message": (must(val()), {})}),
    shape("OBJECT", "Post", {"id": (must(val("PostId")), {}), "status": (must(ref("ENUM", "PostStatus")), {}),
                             "dueAt": (val("DateTime"), {}), "sentAt": (val("DateTime"), {}), "externalLink": (val(), {}),
                             "text": (must(val()), {})}),
)}


class Fake(BaseHTTPRequestHandler):
    """GitHub's API, a release link and its signed address, the old Pages and raw links, and Buffer, in one."""

    def log_message(self, *a):
        pass

    def send(self, code, body=b"", ctype="application/json", headers=(), length=True):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        if length:
            self.send_header("Content-Length", str(len(data)))
        for k, v in headers:
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def route(self):
        u = urlsplit(self.path)
        path, q, auth = u.path, parse_qs(u.query), self.headers.get("Authorization")
        if path.startswith("/repos/"):
            HITS.append(("api", path, auth))
            if MODE.get("api") in ("500", "403"):
                return self.send(int(MODE["api"]), {"message": "API rate limit exceeded " + TOKEN})
            page, per = int((q.get("page") or ["1"])[0]), int((q.get("per_page") or ["30"])[0])
            m = re.match(r"/repos/o/r/releases/(\d+)/assets$", path)
            rel = next((r for r in RELEASES if m and r["id"] == int(m.group(1))), None)
            if path == "/repos/o/r/releases":
                rows = [{k: v for k, v in r.items() if k != "assets"} for r in RELEASES]
            elif rel:
                rows = rel["assets"]
            else:
                return self.send(404, {"message": "Not Found"})
            return self.send(200, rows[(page - 1) * per: page * per])
        if path.startswith("/o/r/releases/download/"):
            HITS.append(("link", path, auth))
            if MODE.get("link") in ("404", "500"):
                return self.send(int(MODE["link"]), b"no", "text/plain")
            tag, name = path.split("/")[5:7]
            return self.send(302, headers=[("Location", f"/signed/{tag}/{name}?sig=SIGNED-SHORT-LIVED")])
        if path.startswith("/signed/"):
            HITS.append(("signed", path, auth))
            data = BLOBS.get(tuple(path.split("/")[2:4]))
            if self.command == "HEAD" or data is None:
                return self.send(401 if self.command == "HEAD" else 404, b"no", "text/plain")
            how = MODE.get("signed", "ok")
            if how == "nolength":
                return self.send(200, data, "application/octet-stream", length=False)
            if self.headers.get("Range") == "bytes=0-0" and how != "norange":
                total = len(data) + (7 if how == "othersize" else 0)
                return self.send(206, data[:1], "application/octet-stream", [("Content-Range", f"bytes 0-0/{total}")])
            return self.send(200, data, "application/octet-stream")
        if path.startswith("/pages/"):                       # the old link: Pages forwards to the site's own address
            HITS.append(("pages", path, auth))
            return self.send(301, headers=[("Location", "/site/" + path[len("/pages/"):])])
        if path.startswith(("/site/", "/raw/")):
            HITS.append((path.split("/")[1], path, auth))
            data = SITE.get(path.split("/", 2)[2])
            return self.send(200, data, "video/mp4") if data is not None else self.send(404, b"no", "text/plain")
        self.send(404, b"no", "text/plain")

    do_GET = do_HEAD = route

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        key = str(self.headers.get("Authorization") or "").replace("Bearer ", "")
        if self.path != "/buffer" or key not in KEYS.values():
            return self.send(401, {"error": "bad key"})
        lang = "en" if key == KEYS["BUFFER_KEY_EN"] else "ar"
        q = json.loads(raw)
        query, var = q["query"], q.get("variables") or {}
        if "__type(" in query:
            data = {"__type": TYPES.get(var.get("n"))}
        elif "createPost(" in query:
            POSTS.append(dict(var["input"], lang=lang))
            data = {"createPost": {"__typename": "PostActionSuccess", "post": {
                "id": f"post{len(POSTS):04d}", "status": "scheduled", "dueAt": var["input"].get("dueAt"), "sentAt": None,
                "externalLink": None, "text": "x"}}}
        elif "channels(" in query:
            data = {"channels": [{"id": f"ch-{lang}-{s}", "name": f"{lang} {s}", "displayName": f"Made-up {lang} {s}",
                                  "service": s, "isQueuePaused": False} for s in ("youtube", "instagram", "tiktok")]}
        elif "organizations" in query:
            data = {"account": {"organizations": [{"id": "org-" + lang, "name": "Made-up"}]}}
        else:
            return self.send(200, {"errors": [{"message": "unknown query"}]})
        self.send(200, {"data": data}, headers=[("RateLimit", '"30d";r=2400;t=1000')])


def stored(aid, rel, data, tag=TAG, digest=True, state="uploaded"):
    """One file as the made-up GitHub lists it, with its bytes behind the link."""
    name = "main__" + rel.replace("/", "__")
    BLOBS[(tag, name)] = data
    a = {"id": aid, "name": name, "size": len(data), "state": state, "created_at": "2026-12-13T20:41:01Z",
         "browser_download_url": f"{BASE[0]}/o/r/releases/download/{tag}/{name}"}
    if digest:
        a["digest"] = "sha256:" + hashlib.sha256(data).hexdigest()
    return a


def store(*files, older=(), filler=0):
    """Fill the made-up GitHub: the project's store of this month (and of last month), another project's, and a
    release that is no store at all."""
    fill = [stored(100 + i, f"media/filler{i:03d}.mp4", b"x") for i in range(filler)]
    RELEASES[:] = [{"id": 77, "tag_name": "ai-media", "assets": [stored(1, EN1, SITE[EN1], tag="ai-media")]},
                   {"id": 501, "tag_name": TAG, "assets": fill + list(files)},
                   {"id": 502, "tag_name": OTHER, "assets": [stored(8001, "media/only-there.mp4", video(9), tag=OTHER)]}]
    if older:
        RELEASES.append({"id": 499, "tag_name": OLDER, "assets": list(older)})


def good_store():
    store(stored(9001, EN1, SITE[EN1]), stored(9002, AR1, SITE[AR1]), stored(9003, EN2, SITE[EN2]),
          stored(9004, AR2, SITE[AR2]))


def link_of(aid, rel, tag=TAG):
    return f"{BASE[0]}/o/r/releases/download/{tag}/main__{rel.replace('/', '__')}?v={aid}"


def make_root(rules=""):
    """A made-up checkout: the videos, the rules file, a config and two posts files with times a month ahead."""
    root = tempfile.mkdtemp(dir=TMP[0])
    for sub in ("media", "posts", "state", os.path.join("hub", "storage")):
        os.makedirs(os.path.join(root, sub))
    for rel, data in SITE.items():
        with open(os.path.join(root, rel), "wb") as f:
            f.write(data)
    with open(os.path.join(root, "hub", "storage", "store-links.txt"), "w", encoding="utf-8") as f:
        f.write("# made-up rules of the self-test\n" + rules)
    with open(os.path.join(root, "config.yml"), "w", encoding="utf-8") as f:
        f.write("keys: {en: BUFFER_KEY_EN, ar: BUFFER_KEY_AR}\n"
                'times: {en: {zone: America/New_York, at: "19:00"}, ar: {zone: Asia/Riyadh, at: "21:00"}}\n'
                "every_days: 1\nqueue_limit: 10\nyoutube: {categoryId: \"27\", madeForKids: false}\n"
                f"pages_base: {BASE[0]}/pages\nraw_base: {BASE[0]}/raw\nig: {{direct: true}}\n")
    at = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=30)).strftime("%Y-%m-%dT%H:00:00Z")
    for slug, en, ar in (("epT1-thing", EN1, AR1), ("epT2-other", EN2, AR2)):
        with open(os.path.join(root, "posts", slug + ".yml"), "w", encoding="utf-8") as f:
            f.write(f'date: {at[:10]}\nat: "{at}"\ncover_ms: 0\nvideo: {{en: {en}, ar: {ar}}}\n'
                    'en: {title: "A made-up build", text: "A made-up caption.", tags: "#made #up"}\n'
                    'ar: {title: "A made-up build", text: "A made-up caption.", tags: "#made #up"}\n')
    return root


def check(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(("ok   " if ok else "FAIL ") + name + ("" if ok or detail == "" else f"   [{str(detail)[:300]}]"), flush=True)


def kinds(only=None):
    return [k for k, _p, _a in HITS if only is None or k in only]


def load_poster(path, name="post"):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def setup():
    """Start the made-up services and load the code under test against them. Returns (store_links, media_store)."""
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    BASE[0] = f"http://127.0.0.1:{srv.server_address[1]}"
    for k in ("GH_TOKEN", "GITHUB_TOKEN", "GITHUB_API_URL", "HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy",
              "ALL_PROXY", "all_proxy"):
        os.environ.pop(k, None)                     # nothing of this machine's own goes to the made-up services
    os.environ.update({"MEDIA_STORE_API": BASE[0], "GITHUB_REPOSITORY": "o/r", "MEDIA_STORE_RETRY_SECONDS": "0.01",
                       "NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost", "GH_TOKEN": TOKEN}, **KEYS)
    SITE.update({EN1: video(1), AR1: video(2), EN2: video(3), AR2: video(4)})
    sys.path.insert(0, HERE)
    import media_store
    import store_links
    return store_links, media_store


def fresh(SL, rules="", **mode):
    """A new run: a new checkout, empty memories, the made-up services behaving unless told otherwise."""
    MODE.clear()
    MODE.update(mode)
    del HITS[:]
    for memory in (SL._RULES, SL._FILES, SL._LOOKED):
        memory.clear()
    return make_root(rules), []


def run_pass(poster, SL, root):
    """One whole posting run of the poster in this checkout: (posts the made-up Buffer took, the state files, its
    printed lines, state/last-run.md)."""
    import buffer
    poster.ROOT = root
    poster._URLS.clear()
    del poster.LOG[:]
    buffer.API, buffer.Buffer._schema = BASE[0] + "/buffer", None
    buffer.CACHE = os.path.join(root, "state", "buffer-schema.json")
    buffer.QUOTA = os.path.join(root, "state", "buffer-quota.json")
    for memory in (SL._RULES, SL._FILES, SL._LOOKED):
        memory.clear()
    del POSTS[:], HITS[:]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        poster.main()
    state = {}
    for fn in sorted(os.listdir(os.path.join(root, "state"))):
        if fn.startswith("ep") and fn.endswith(".json"):
            with open(os.path.join(root, "state", fn), encoding="utf-8") as f:
                state[fn[:-5]] = json.load(f)["targets"]
    with open(os.path.join(root, "state", "last-run.md"), encoding="utf-8") as f:
        return list(POSTS), state, out.getvalue(), f.read()


def links(posts):
    """{(language, service): [video link, ...]} of the posts the made-up Buffer took, in the order they came."""
    out = {}
    for p in posts:
        out.setdefault((p["lang"], p["channelId"].split("-")[2]), []).append(p["assets"][0]["video"]["url"])
    return out


def rules_tests(SL):
    d = tempfile.mkdtemp(dir=TMP[0])
    p = os.path.join(d, "rules.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("﻿# a comment\n\nbuild-it ep131-velcro en.tiktok   # one post\nbuild-it * ar.tiktok\nyallah-say * *\n"
                "build-it ep131-velcro\nbuild-it ep131-velcro en.tiktok extra\nBuild-It ep1 en.tiktok\n"
                "build-it ep1 en-tiktok\n#build-it ep9 en.tiktok\n")
    rules, odd = SL.read_rules(p)
    check("rules: three words a line are a rule, comments and empty lines are not",
          rules == [("build-it", "ep131-velcro", "en.tiktok"), ("build-it", "*", "ar.tiktok"), ("yallah-say", "*", "*")], rules)
    check("rules: a line with two or four words, an odd project or an odd target is no rule and is reported",
          odd == ["build-it ep131-velcro", "build-it ep131-velcro en.tiktok extra", "Build-It ep1 en.tiktok",
                  "build-it ep1 en-tiktok"], odd)
    check("rules: a missing file holds no rule", SL.read_rules(os.path.join(d, "none.txt")) == ([], []))
    n = SL.named
    check("rules: a post is named by its own line only",
          n(rules, "build-it", "ep131-velcro", "en.tiktok") and not n(rules, "build-it", "ep131-velcro", "en.youtube")
          and not n(rules, "build-it", "ep132-x", "en.tiktok") and not n(rules, "the-dark", "ep131-velcro", "en.tiktok"))
    check("rules: a star stands for every posts file, or every target",
          n(rules, "build-it", "ep999", "ar.tiktok") and n(rules, "yallah-say", "x", "ma.youtube")
          and not n(rules, "build-it", "ep999", "ar.youtube"))
    check("rules: a star never names a caller that does not say which post it asks for",
          not n(rules, "yallah-say", None, None) and not n(rules, "yallah-say", "", "ma.youtube") and not n(rules, "yallah-say", "x", None))
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = SL.main(["rules"])
    check("rules: the repository's own rules file holds no line that is not a rule", code == 0, out.getvalue())


def pick_tests(SL, MS):
    said_all = []

    def pick(root, said, rel=EN1, post="epT1-thing", target="en.tiktok"):
        link = SL.pick(root, "build-it", rel, post, target, say=said.append)
        said_all.extend(said)
        return link

    one = "build-it epT1-thing en.tiktok\n"
    good_store()
    root, said = fresh(SL)
    check("no rule: no store link, no request, no word", pick(root, said) is None and HITS == [] and said == [])
    root, said = fresh(SL, "build-it epT2-other en.tiktok\nbuild-it epT1-thing ar.tiktok\nyallah-say * *\n")
    check("rules for other posts: no store link and no request", pick(root, said) is None and HITS == [] and said == [])

    root, said = fresh(SL, one)
    link = pick(root, said)
    check("named post, same file in the store: the store's link", link == link_of(9001, EN1), link)
    check("it is the plain release address with its version mark, never the signed one",
          bool(link) and "/signed/" not in link and "sig=" not in link and link.endswith("?v=9001") and SL.is_store(link))
    check("the store was listed once and the link asked once", kinds() == ["api", "api", "link", "signed"], kinds())
    check("the listing carried the token, the public link did not",
          all(a == "Bearer " + TOKEN for k, _p, a in HITS if k == "api") and all(a is None for k, _p, a in HITS if k != "api"))
    check("one line says so", said == ["  note: epT1-thing en.tiktok: the video goes out by its media store link"], said)
    check("a link that is not the store's is not taken for one",
          not SL.is_store(BASE[0] + "/site/" + EN1) and not SL.is_store(None) and not SL.is_store(""))

    root, said = fresh(SL, "build-it * *\n")
    a, n1 = pick(root, said), len(HITS)
    b, n2 = pick(root, said, target="en.youtube"), len(HITS)
    c = pick(root, said, rel=EN2, post="epT2-other")
    check("the same video for a second target costs no request", a == b == link_of(9001, EN1) and n1 == n2 == 4, (n1, n2))
    check("a second video costs no second listing", c == link_of(9003, EN2) and kinds()[4:] == ["link", "signed"], kinds())

    store(stored(9001, EN1, video(7)))
    root, said = fresh(SL, one)
    check("other bytes of the same size in the store: old link, and the link is not even asked",
          pick(root, said) is None and kinds() == ["api", "api"] and "other bytes" in said[0], said)
    store(stored(9001, EN1, video(1, more=3)))
    root, said = fresh(SL, one)
    check("another size in the store: old link", pick(root, said) is None and "other bytes" in said[0], said)
    store(stored(9001, EN1, SITE[EN1], digest=False))
    root, said = fresh(SL, one)
    check("no sha256 listed by GitHub: old link", pick(root, said) is None and "no sha256" in said[0], said)
    store(stored(9001, EN1, SITE[EN1], state="open"))
    root, said = fresh(SL, one)
    check("a half-finished upload: old link", pick(root, said) is None and "does not hold it" in said[0], said)
    store(stored(9002, AR1, SITE[AR1]))
    root, said = fresh(SL, one)
    check("not in the store: old link", pick(root, said) is None and "does not hold it" in said[0], said)
    store(stored(9001, EN1, SITE[EN1], tag=OTHER))
    RELEASES[1]["assets"], RELEASES[2]["assets"] = [], RELEASES[1]["assets"]
    root, said = fresh(SL, one)
    check("only another project's store holds that name: old link", pick(root, said) is None and "does not hold it" in said[0], said)

    store(stored(9001, EN1, video(7)), older=[stored(7001, EN1, SITE[EN1], tag=OLDER)])
    root, said = fresh(SL, one)
    link = pick(root, said)
    check("two months hold the name: the one with the checkout's bytes is taken", link == link_of(7001, EN1, OLDER), link)
    store(stored(9001, EN1, SITE[EN1]), filler=150)
    root, said = fresh(SL, one)
    check("a store of more than 100 files is read to its end", pick(root, said) == link_of(9001, EN1) and kinds().count("api") == 3, kinds())

    good_store()
    for how, word in (("500", "HTTP 500"), ("403", "HTTP 403")):
        root, said = fresh(SL, "build-it * *\n", api=how)
        a, n1 = pick(root, said), len(HITS)
        b = pick(root, said, rel=EN2, post="epT2-other")
        check(f"the listing answers {how}: old link, said once why, and the next video does not ask again",
              a is None and b is None and len(HITS) == n1 and word in said[0] and kinds(("link", "signed")) == [], (said, kinds()))
    root, said = fresh(SL, one)
    real, MS.API = MS.API, "http://127.0.0.1:9"
    try:
        check("GitHub's API does not answer at all: old link", pick(root, said) is None and "could not be listed" in said[0], said)
    finally:
        MS.API = real

    for mode, word, asked in (({"link": "404"}, "HTTP 404", ["link"]), ({"link": "500"}, "HTTP 500", ["link", "link"]),
                              ({"signed": "othersize"}, "bytes, not the", ["link", "signed"]),
                              ({"signed": "nolength"}, "does not say how big", ["link", "signed"])):
        root, said = fresh(SL, one, **mode)
        check(f"the store's link misbehaves ({word}): old link",
              pick(root, said) is None and word in said[0] and kinds(("link", "signed")) == asked, (said, kinds()))
    root, said = fresh(SL, one, signed="norange")
    check("a signed address that sends the whole file with its length is fine too", pick(root, said) == link_of(9001, EN1))
    del BLOBS[(TAG, "main__media__epT1-thing-en.mp4")]
    root, said = fresh(SL, one)
    check("the file is listed but its bytes are gone (404 behind the link): old link", pick(root, said) is None and "HTTP 404" in said[0], said)

    good_store()
    root, said = fresh(SL, one)
    os.remove(os.path.join(root, EN1))
    check("the video is not in the checkout: old link and no request",
          pick(root, said) is None and HITS == [] and "not in the checkout" in said[0], said)
    for rel in ("media/ep bad.mp4", "media/a__b.mp4", "media/../config.yml", "/etc/hostname", ""):
        root, said = fresh(SL, one)
        check(f"a path the store cannot hold ({rel!r}): old link and no request", pick(root, said, rel=rel) is None and HITS == [], said)

    os.environ.pop("GH_TOKEN")
    root, said = fresh(SL, one)
    check("without any token the listing is asked without a sign-in and still works",
          pick(root, said) == link_of(9001, EN1) and all(a is None for _k, _p, a in HITS), HITS)
    os.environ["GITHUB_TOKEN"] = TOKEN
    root, said = fresh(SL, one)
    check("GITHUB_TOKEN is used like GH_TOKEN", pick(root, said) == link_of(9001, EN1) and HITS[0][2] == "Bearer " + TOKEN)
    os.environ.pop("GITHUB_TOKEN")
    os.environ["GH_TOKEN"] = TOKEN

    root, said = fresh(SL, one)
    api = os.environ.pop("MEDIA_STORE_API")
    try:
        check("a store link that is not https is never handed on (outside this test)",
              pick(root, said) is None and "not an https address" in said[0] and kinds(("link", "signed")) == [], said)
    finally:
        os.environ["MEDIA_STORE_API"] = api

    booms = []

    def boom(*a, **k):
        booms.append(1)
        raise RuntimeError("boom " + TOKEN)

    root, said = fresh(SL, "build-it * *\n")
    real, MS.releases = MS.releases, boom
    try:
        a, b = pick(root, said), pick(root, said, rel=EN2, post="epT2-other")
        check("an error while listing: old link, no error passed on, and the next video does not try again",
              a is None and b is None and "could not be listed, RuntimeError" in said[0] and len(booms) == 1, (said, len(booms)))
    finally:
        MS.releases = real
    root, said = fresh(SL, one)
    real, SL.look = SL.look, boom
    try:
        check("an error in the store's own code: old link, no error passed on", pick(root, said) is None and "error in the store" in said[0], said)
    finally:
        SL.look = real
    root, said = fresh(SL, one)
    check("a note that cannot be written does not stop the answer",
          SL.pick(root, "build-it", EN1, "epT1-thing", "en.tiktok", say=boom) == link_of(9001, EN1))
    root, said = fresh(SL, one, api="403")
    pick(root, said)
    check("no line that was said holds the token or the signed address",
          said_all and not any(TOKEN in s or "sig=" in s or "SIGNED" in s for s in said_all + said), said)


def poster_tests(SL):
    poster = os.path.join(REPO, "scripts", "post.py")
    post = load_poster(poster)
    check("the poster found the hub's store code", getattr(post, "store_links", None) is SL)
    good_store()
    one = "build-it epT1-thing en.tiktok\n"
    old = {rel: f"{BASE[0]}/site/{rel}" for rel in SITE}

    # ---- the poster's own function
    root, _ = fresh(SL, one)
    post.ROOT, cfg = root, post.load_yaml(os.path.join(root, "config.yml"))
    post._URLS.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        a = post.media_url(cfg, EN1, "epT1-thing", "en.tiktok")
        n = kinds()
        b = post.media_url(cfg, EN1, "epT1-thing", "en.youtube")
        c = post.media_url(cfg, EN1)
    check("media_url: the named post gets the store's link, and the old link is not even asked",
          a == link_of(9001, EN1) and n == ["api", "api", "link", "signed"], (a, n))
    check("media_url: another target of the same video keeps the old link (the address the site forwards to)", b == old[EN1], b)
    check("media_url: asked the old way, without a post (ig.py, requeue.py, move_up.py), it answers the old way", c == old[EN1], c)

    def boom(*a, **k):
        raise RuntimeError("boom")

    post._URLS.clear()
    real, SL.pick = SL.pick, boom
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            d = post.media_url(cfg, EN1, "epT1-thing", "en.tiktok")
    finally:
        SL.pick = real
    post._URLS.clear()
    real, post.store_links = post.store_links, None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            e = post.media_url(cfg, EN1, "epT1-thing", "en.tiktok")
    finally:
        post.store_links = real
    check("media_url: a failing or missing store code leaves the old link", d == old[EN1] and e == old[EN1], (d, e))
    root, _ = fresh(SL, "build-it * *\n")
    post.ROOT, cfg = root, post.load_yaml(os.path.join(root, "config.yml"))
    post._URLS.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        f = post.media_url(cfg, EN1)
        g = post.media_url(cfg, EN1, "epT1-thing")
    check("media_url: even with a rule for every post, a caller that names no post keeps the old link and the store is not asked",
          f == old[EN1] and g == old[EN1] and kinds(("api", "link", "signed")) == [], (f, g, kinds()))

    # ---- whole posting runs against the made-up Buffer
    want = {(lang, s): [old[EN1 if lang == "en" else AR1], old[EN2 if lang == "en" else AR2]]
            for lang in ("en", "ar") for s in ("youtube", "tiktok")}
    root, _ = fresh(SL)
    posts, state, out, last = run_pass(post, SL, root)
    check("a run with no rule: all 8 posts go to Buffer with the old link", links(posts) == want, links(posts))
    check("a run with no rule: the store is not asked at all and no post is marked",
          kinds(("api", "link", "signed")) == [] and not any("media" in t for s in state.values() for t in s.values()), kinds())
    check("a run with no rule: every target got its Buffer id", sorted(len(s) for s in state.values()) == [4, 4]
          and all(t.get("id") for s in state.values() for t in s.values()), state)

    root, _ = fresh(SL, one)
    posts, state, out, last = run_pass(post, SL, root)
    got = links(posts)
    check("a run with one rule: exactly that post carries the store's link",
          got == {**want, ("en", "tiktok"): [link_of(9001, EN1), old[EN2]]}, got)
    marked = sorted((slug, tgt) for slug, s in state.items() for tgt, t in s.items() if t.get("media") == "store")
    check("a run with one rule: only that post is marked in the state file", marked == [("epT1-thing", "en.tiktok")], marked)
    note = "  note: epT1-thing en.tiktok: the video goes out by its media store link"
    check("a run with one rule: the run's log and last-run.md say so once", out.count(note) == 1 and last.count(note) == 1, out[-600:])
    check("a run with one rule: the store was listed once", kinds(("api",)) == ["api", "api"], kinds())
    tt = next(p for p in posts if p["lang"] == "en" and "tiktok" in p["channelId"] and is_store_post(SL, p))
    check("a run with one rule: the post is otherwise the same (cover, time, text)",
          tt["assets"][0]["video"].get("metadata") == {"thumbnailOffset": 0} and tt["mode"] == "customScheduled" and tt.get("dueAt")
          and tt["text"].startswith("A made-up caption."), tt)
    posts2, state2, _out, _last = run_pass(post, SL, root)
    check("a second run posts nothing twice and keeps the mark", posts2 == [] and state2 == state, (posts2, state2 == state))

    for mode, why in (({"api": "500"}, "HTTP 500"), ({"link": "404"}, "HTTP 404")):
        root, _ = fresh(SL, "build-it * *\n")
        MODE.update(mode)
        posts, state, out, last = run_pass(post, SL, root)
        MODE.clear()
        check(f"a run with every post named while the store fails ({why}): all 8 posts still go out, by the old link",
              links(posts) == want and why in last and not any("media" in t for s in state.values() for t in s.values()), links(posts))

    store(stored(9001, EN1, SITE[EN1]), stored(9002, AR1, video(8)), stored(9004, AR2, SITE[AR2]))
    root, _ = fresh(SL, "build-it * en.tiktok\nbuild-it * ar.tiktok\n")
    posts, state, out, last = run_pass(post, SL, root)
    got = links(posts)
    check("a run with a star rule: each TikTok post takes the store's link only where the store holds its very file",
          got == {**want, ("en", "tiktok"): [link_of(9001, EN1), old[EN2]], ("ar", "tiktok"): [old[AR1], link_of(9004, AR2)]}, got)
    everything = out + last + json.dumps(state)
    check("nothing printed or saved holds the token, a Buffer key or a signed address",
          not any(x in everything for x in (TOKEN, "sig=", "SIGNED") + tuple(KEYS.values())))


def is_store_post(SL, p):
    return SL.is_store(p["assets"][0]["video"]["url"])


def main():
    with tempfile.TemporaryDirectory(prefix="store-links-selftest-") as TMP[0]:     # every made-up checkout lives in here
        SL, MS = setup()
        rules_tests(SL)
        pick_tests(SL, MS)
        poster_tests(SL)
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks passed")
    return 0 if all(RESULTS) and RESULTS else 1


if __name__ == "__main__":
    sys.exit(main())
