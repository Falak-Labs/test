#!/usr/bin/env python3
"""Public Instagram numbers of our own accounts, for falaklabs.com/social/.

For each account: followers, posts and the views of all its posts, read through Meta's API with IG_ACCOUNTS
(read-only calls; the token is never printed or written). Writes two files into the folder given:
  instagram.json   what the website reads (public counts only)
  cache.json       views per post, so a run only re-reads the newest posts and the ones read longest ago

    python scripts/ig_public.py <folder>      the folder may hold the two files of the run before
    python scripts/ig_public.py --selftest    no network
"""
import datetime as dt
import json
import os
import sys

import ig_secret

HANDLES = ("congratsengineer", "kef.tenbeni", "thedarktoldme", "thedarktoldmear", "yallahsayma", "yallahsaypa")
NEWEST = 8          # the newest posts of each account are read on every run
OLDEST = 40         # plus this many of the others, those read longest ago, over all accounts
MOST = 450          # upper limit of view readings in one run (the first runs fill the cache)


def pick(posts, cache):
    """posts: {handle: [id, ...] newest first}. The ids whose views this run reads."""
    first = [i for ids in posts.values() for i in ids[:NEWEST]]
    rest = [i for ids in posts.values() for i in ids[NEWEST:]]
    never = [i for i in rest if i not in cache]
    known = sorted((i for i in rest if i in cache), key=lambda i: cache[i][1])
    return (first + never + known[:OLDEST])[:MOST]


def total(ids, cache):
    """(views, posts counted). No views until every post has been read once: never show a part as the whole."""
    counted = [cache[i][0] for i in ids if i in cache and cache[i][0] is not None]
    seen = sum(1 for i in ids if i in cache)
    return (sum(counted) if seen == len(ids) else None), len(counted)


def media(creds, ig_id, token):
    """(ids newest first, whether the list is complete)."""
    ids, after = [], None
    for _ in range(40):
        params = {"fields": "id", "limit": 100}
        if after:
            params["after"] = after
        j = ig_secret.graph(creds, "GET", f"{ig_id}/media", token=token, **params)
        ids += [str(m["id"]) for m in j.get("data", [])]
        paging = j.get("paging") or {}
        after = (paging.get("cursors") or {}).get("after")
        if not paging.get("next") or not after:
            return ids, True
    return ids, False


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def save(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")


def main(folder):
    creds = ig_secret.load()
    if not creds.any_token():
        sys.exit("no Instagram token")
    os.makedirs(folder, exist_ok=True)
    out = load(os.path.join(folder, "instagram.json"), {}).get("accounts", {})
    cache = load(os.path.join(folder, "cache.json"), {})
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    ids = ig_secret.known_ids(creds)

    profiles, posts = {}, {}
    for h in HANDLES:
        if h not in ids:
            print(f"@{h}: no id")
            continue
        token = creds.token_for(h)
        try:
            p = ig_secret.graph(creds, "GET", ids[h], token=token, fields="followers_count,media_count")
            listed, complete = media(creds, ids[h], token)
        except RuntimeError as e:
            print(f"@{h}: {creds.mask(e)}")       # the account keeps its last numbers and their time
            continue
        profiles[h] = (p, complete)
        posts[h] = listed

    owner = {i: h for h, listed in posts.items() for i in listed}
    failed = 0
    for i in pick(posts, cache):
        try:
            j = ig_secret.graph(creds, "GET", f"{i}/insights", token=creds.token_for(owner[i]), metric="views")
            cache[i] = [int(j["data"][0]["values"][0]["value"]), now]
        except RuntimeError as e:
            text = creds.mask(e)
            if any(text.startswith(c) for c in ("4/", "17/", "32/", "613/", "80002/")):
                print(f"Meta says slow down ({text[:80]}); stopping the view readings for this run")
                break
            failed += 1
            cache[i] = [cache.get(i, [None])[0], now]        # a post Meta gives no views for counts as none
        except (KeyError, IndexError, TypeError, ValueError):
            failed += 1
            cache[i] = [cache.get(i, [None])[0], now]

    for h, (p, complete) in profiles.items():
        views, counted = total(posts[h], cache)
        old = out.get(h, {})
        out[h] = {"followers": p.get("followers_count"), "posts": p.get("media_count"),
                  "views": views if complete and views is not None else old.get("views"),
                  "views_of": counted, "checked": now}
        print(f"@{h}: followers {out[h]['followers']}, posts {out[h]['posts']}, views {out[h]['views']} ({counted} of {len(posts[h])} read)")
    if failed:
        print(f"{failed} posts gave no views")
    if not profiles:
        sys.exit("no account could be read")

    save(os.path.join(folder, "instagram.json"), {"generated": now, "accounts": out})
    live = {i for listed in posts.values() for i in listed}
    keep = {i: v for i, v in cache.items() if i in live or len(posts) < len(HANDLES)}
    save(os.path.join(folder, "cache.json"), keep)


def selftest():
    posts = {"a": [str(n) for n in range(20)], "b": ["x", "y"]}
    assert len(pick(posts, {})) == 22
    cache = {str(n): [1, f"2027-01-01T00:{n:02d}:00Z"] for n in range(20)}
    chosen = pick(posts, cache)
    assert chosen == [str(n) for n in range(8)] + ["x", "y"] + [str(n) for n in range(8, 20)], chosen
    assert len(pick({"a": [str(n) for n in range(900)]}, {})) == MOST
    assert total(["1", "2"], {"1": [5, ""]}) == (None, 1)
    assert total(["1", "2"], {"1": [5, ""], "2": [None, ""]}) == (5, 1)
    assert total([], {}) == (0, 0)
    print("selftest: ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else "status/social")
