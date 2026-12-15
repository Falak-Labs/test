#!/usr/bin/env python3
"""TEMPORARY, on this branch only (it is taken out again before the merge).

What does YouTube answer when the hub asks for a channel's subscriber count from a GitHub runner? The dashboard's
numbers (hub/build_status.py, youtube_subscribers) come back empty for 3 to 4 of the 6 channels in each build, a
different set each time. This asks each channel in several ways, several times, and prints what came back.
No secret is used and nothing is written: it reads public pages of the hub's own public channels.
"""
import os
import re
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_status as bs  # noqa: E402

CHROME = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
LANG = {"Accept-Language": "en-US,en;q=0.9"}
PATTERNS = [("countText", r'"subscriberCountText":\{.{0,300}?"simpleText":"([^"]+)"'),
            ("content", r'"content":"([0-9.,KMB]+ subscribers?)"'),
            ("loose", r'"([0-9.,]+[KMB]? subscribers?)"')]
ROUNDS = int(os.environ.get("PROBE_ROUNDS", "3"))


def channels():
    reg = bs.load_yaml(os.path.join(ROOT, "projects.yml"))
    for e in reg.get("projects", []):                 # the projects the build reads, in its order
        f = os.path.join(ROOT, "projects", e["name"], "project.yml")
        p = bs.load_yaml(f) if os.path.exists(f) else {}
        for a in p.get("accounts") or []:
            if a.get("platform") == "youtube" and a.get("id"):
                yield f"{e['name']}.{a.get('lang')}", a["id"]


def page(cid, ua="Mozilla/5.0", query="", cookies=None):
    return requests.get(f"https://www.youtube.com/channel/{cid}{query}", headers={"User-Agent": ua, **LANG},
                        cookies=cookies, timeout=20)


def api(cid):
    body = {"context": {"client": {"clientName": "WEB", "clientVersion": "2.20261201.00.00", "hl": "en", "gl": "US"}},
            "browseId": cid}
    return requests.post("https://www.youtube.com/youtubei/v1/browse?prettyPrint=false", json=body,
                         headers={"User-Agent": CHROME, **LANG}, timeout=20)


WAYS = [("plain   ", lambda c: page(c)),                                   # the hub's way today
        ("chrome  ", lambda c: page(c, CHROME)),
        ("cookie  ", lambda c: page(c, CHROME, cookies={"SOCS": "CAI", "CONSENT": "YES+1"})),
        ("hl+gl   ", lambda c: page(c, query="?hl=en&gl=US")),
        ("about   ", lambda c: page(c, CHROME, query="/about")),
        ("api     ", api)]


def describe(r):
    """(count or None, facts) of one answer."""
    text = r.text
    facts = [f"HTTP {r.status_code}", f"{len(text):,} chars", re.sub(r"\?.*", "", r.url).replace("https://", "")]
    if r.history:
        facts.append(f"{len(r.history)} redirect(s)")
    head = max(text.find('"pageHeaderRenderer"'), text.find('"c4TabbedHeaderRenderer"'))
    for name, pat in PATTERNS:
        every = [m for m in re.finditer(pat, text, re.S)]
        if every:
            m = every[0]
            seen = sorted({x.group(1) for x in every})[:6]
            return bs.parse_count(m.group(1)), facts + [f"{name} {m.group(1)!r} at {m.start():,}, header at {head:,}, "
                                                        f"{len(every)} match(es): {seen}"]
    title = re.search(r"<title>(.*?)</title>", text, re.S)
    facts.append(f"title {title.group(1)[:70]!r}" if title else "no title")
    facts.append("ytInitialData " + ("yes" if "ytInitialData" in text else "NO") + f", header at {head:,}")
    facts.append(f"'ubscriber' x {text.count('ubscriber')}")
    for m in list(re.finditer(r"ubscriber", text))[:5]:
        facts.append("    near: " + ascii(text[max(0, m.start() - 90): m.start() + 60]))
    if head >= 0:
        facts.append("    header: " + ascii(text[head: head + 700]))
    return None, facts


def main():
    chans = list(channels())
    print(f"{len(chans)} channels, {ROUNDS} rounds, {len(WAYS)} ways of asking\n", flush=True)
    score = {name: [0, 0] for name, _ in WAYS}
    print("== round 0: as the build does it (5 feed reads, then the channel page with build_status's own function)")
    got = 0
    for label, cid in chans:
        feeds = [bs.youtube_feed(cid)] + [bs.youtube_feed(playlist=pre + cid[2:]) for lists in bs.YT_LISTS.values()
                                          for pre in lists]
        n = bs.youtube_subscribers(cid)
        got += n is not None
        print(f"  {label:<18} feeds read {sum(f is not None for f in feeds)} of {len(feeds)}, subscribers {n}", flush=True)
    print(f"  the build's own way: {got} of {len(chans)}\n", flush=True)
    for rnd in range(1, ROUNDS + 1):
        print(f"== round {rnd}")
        for label, cid in chans:
            for name, ask in WAYS:
                try:
                    count, facts = describe(ask(cid))
                except Exception as e:                # a network fault is an answer too
                    count, facts = None, [f"{type(e).__name__}: {str(e)[:160]}"]
                score[name][0] += count is not None
                score[name][1] += 1
                print(f"  {label:<18} {name} {'ok ' + str(count) if count is not None else 'NONE'}  | " + "\n".join(
                    f if f.startswith("    ") else f for f in ["; ".join(x for x in facts if not x.startswith("    "))]
                    + [x for x in facts if x.startswith("    ")]), flush=True)
                time.sleep(0.4)
        print(flush=True)
    print("== counts read, by way of asking")
    for name, (ok, n) in score.items():
        print(f"  {name} {ok} of {n}")


if __name__ == "__main__":
    main()
