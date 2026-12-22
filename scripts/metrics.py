"""Views, likes, comments and shares of every post this repo made, as Buffer reports them (changes nothing in Buffer).

    python scripts/metrics.py [--reserve N]

An account whose 30-day Buffer API allowance is under N requests (default buffer.READ_RESERVE) is not read; its
posts keep the numbers of the last read (the "kept" key says from when). Writes state/metrics.json ({generated, channels, posts: {slug: {target: {...}}}}) and prints one row per post plus
totals per channel. Buffer refreshes post metrics on its own schedule (metricsUpdatedAt says when).
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post  # noqa: E402
import buffer as bufmod  # noqa: E402
from buffer import Buffer, BufferError, unwrap  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ours():
    """Buffer post id -> (slug, target) from state/."""
    out = {}
    for fn in sorted(os.listdir(os.path.join(ROOT, "state"))):
        if not fn.endswith(".json"):
            continue
        d = json.load(open(os.path.join(ROOT, "state", fn)))
        if isinstance(d, dict) and "targets" in d:               # every posts file's record (ep57-..., sm01-...), not the caches
            for tgt, rec in d["targets"].items():
                if rec.get("id"):
                    out[rec["id"]] = (fn[:-5], tgt)
    return out


def metric_map(node):
    """Buffer's metrics list -> {name: value} (whatever names and value fields the API uses)."""
    m = {}
    for item in node.get("metrics") or []:
        if not isinstance(item, dict):
            continue
        name = item.get("type") or item.get("name") or item.get("key") or item.get("metric")
        val = next((item[k] for k in ("value", "count", "total", "amount") if k in item and item[k] is not None), None)
        if name is not None:
            m[str(name).lower()] = val
    return m


def main():
    cfg = post.load_yaml(os.path.join(ROOT, "config.yml"))
    ids = ours()
    reserve = int(sys.argv[sys.argv.index("--reserve") + 1]) if "--reserve" in sys.argv else bufmod.READ_RESERVE
    try:
        old = json.load(open(os.path.join(ROOT, "state", "metrics.json"), encoding="utf-8"))
    except (OSError, ValueError):
        old = {}
    res = {"generated": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"), "channels": {}, "posts": {}, "metric_fields": None}
    unread = set()
    for lang in ("en", "ar"):
        key = os.environ.get(cfg["keys"][lang], "").strip()
        if not key:
            print(f"{lang}: no key")
            unread.add(lang)
            continue
        low, left = bufmod.low_allowance(lang, reserve)
        if low:
            print(f"{lang}: not read: {left} Buffer API requests left in this 30-day window (under {reserve}), "
                  "kept for new posts; its posts keep the last read's numbers")
            unread.add(lang)
            continue
        buf = Buffer(key, lang)
        try:
            pm = unwrap(buf.field("Post", "metrics")["type"])["name"] if buf.field("Post", "metrics") else None
            if pm and res["metric_fields"] is None:
                res["metric_fields"] = buf.selection(pm, None)
                print("PostMetric fields:", res["metric_fields"])
            for org in buf.organizations():
                sel = buf.selection("Channel", {"id", "service", "name", "displayName", "metadata"})
                try:
                    chans = buf.q('query { channels(input: { organizationId: "%s" }) { %s } }' % (org["id"], sel))["channels"]
                except BufferError as e:
                    print(f"{lang}: channels: {e}")
                    chans = []
                for ch in chans:
                    res["channels"][f"{lang}.{ch.get('service')}"] = ch
                for node in buf.posts(org["id"], ["sent"], extra=("metrics", "metricsUpdatedAt")):
                    slug, tgt = ids.get(node["id"], (None, None))
                    if not slug:
                        continue
                    res["posts"].setdefault(slug, {})[tgt] = {
                        "sentAt": node.get("sentAt"), "metricsUpdatedAt": node.get("metricsUpdatedAt"),
                        "metrics": metric_map(node), "raw": node.get("metrics"), "link": node.get("externalLink")}
        except BufferError as e:
            print(f"{lang}: Buffer error: {e}")
            unread.add(lang)
    # an account that was not read (or not read to the end) keeps the last numbers we had for its posts
    for lang in sorted(unread):
        kept = 0
        for slug, tgts in (old.get("posts") or {}).items():
            for tgt, rec in tgts.items():
                if tgt.split(".")[0] == lang and tgt not in res["posts"].get(slug, {}):
                    res["posts"].setdefault(slug, {})[tgt] = rec
                    kept += 1
        for k, ch in (old.get("channels") or {}).items():
            if k.split(".")[0] == lang:
                res["channels"].setdefault(k, ch)
        if kept:
            res.setdefault("kept", {})[lang] = (old.get("kept") or {}).get(lang) or old.get("generated")
            print(f"{lang}: kept {kept} posts' numbers from {res['kept'][lang]}")
    if res["metric_fields"] is None:
        res["metric_fields"] = old.get("metric_fields")
    json.dump(res, open(os.path.join(ROOT, "state", "metrics.json"), "w"), indent=1, ensure_ascii=False)
    bufmod.save_left()
    names = sorted({k for p in res["posts"].values() for t in p.values() for k in t["metrics"]})
    print("metrics:", names)
    print("| post | target | sent | " + " | ".join(names) + " | updated |")
    tot = {}
    for slug in sorted(res["posts"]):
        for tgt, r in sorted(res["posts"][slug].items()):
            row = [str(r["metrics"].get(n, "")) for n in names]
            print(f"| {slug} | {tgt} | {(r['sentAt'] or '')[:16]} | " + " | ".join(row) + f" | {(r['metricsUpdatedAt'] or '')[:16]} |")
            t = tot.setdefault(tgt, {})
            for n in names:
                v = r["metrics"].get(n)
                if isinstance(v, (int, float)):
                    t[n] = t.get(n, 0) + v
    print("totals:")
    for tgt, t in sorted(tot.items()):
        print(" ", tgt, t)
    print("channels:")
    for k, ch in res["channels"].items():
        print(" ", k, json.dumps(ch.get("metadata"), ensure_ascii=False)[:300])


if __name__ == "__main__":
    main()
