"""Write state/status.md: every post this repo created, with Buffer's current status (scheduled / sent / error).

    python scripts/status.py [--wait-now MINUTES] [--reserve N]

--wait-now keeps checking posts that were sent "now" (tests) until they are sent or failed, up to MINUTES.
--reserve: skip an account whose 30-day Buffer API allowance (state/buffer-quota.json) is under N requests, so its
last requests go to new posts (default buffer.READ_RESERVE; 0 always reads). A skipped or failed read leaves that
account's targets as they were in state/ (before Nov 28 2026 they were all marked "not listed").
"""
import datetime as dt
import json
import os
import sys
import time

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buffer as bufmod  # noqa: E402
from buffer import Buffer, BufferError  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def flat(node):
    out = {}
    for k, v in node.items():
        if isinstance(v, dict):
            for k2, v2 in v.items():
                out[f"{k}.{k2}"] = v2
        else:
            out[k] = v
    return out


def snapshot(accounts):
    """Buffer's posts by id, and the languages whose listing came back whole."""
    by_id, ok = {}, set()
    for lang, buf in accounts.items():
        try:
            for org in buf.organizations():
                for node in buf.posts(org["id"], ["scheduled", "sending", "sent", "error", "failed"]):
                    by_id[node["id"]] = (lang, flat(node))
            ok.add(lang)
        except BufferError as e:
            print(f"{lang}: Buffer error: {e}")
    return by_id, ok


def main():
    wait = 0
    if "--wait-now" in sys.argv:
        wait = float(sys.argv[sys.argv.index("--wait-now") + 1])
    reserve = bufmod.READ_RESERVE
    if "--reserve" in sys.argv:
        reserve = int(sys.argv[sys.argv.index("--reserve") + 1])
    cfg = yaml.safe_load(open(os.path.join(ROOT, "config.yml"), encoding="utf-8"))
    states = {}
    for fn in sorted(os.listdir(os.path.join(ROOT, "state"))):
        if fn.endswith(".json"):
            d = json.load(open(os.path.join(ROOT, "state", fn), encoding="utf-8"))
            if isinstance(d, dict) and "targets" in d:           # (state/ also holds the Buffer schema cache)
                states[fn[:-5]] = d
    # only ask Buffer about languages that still have a post whose outcome is unknown (saves API requests)
    open_langs = {tgt.split(".")[0] for st in states.values() for tgt, t in st["targets"].items()
                  if t.get("id") and not (t.get("status") == "sent" and t.get("link"))}
    accounts = {}
    for lang, var in cfg["keys"].items():
        if not (os.environ.get(var, "").strip() and lang in open_langs):
            continue
        low, left = bufmod.low_allowance(lang, reserve)
        if low:
            print(f"{lang}: not read: {left} Buffer API requests left in this 30-day window (under {reserve}), "
                  "kept for new posts; its targets stay as they were in state/")
            continue
        accounts[lang] = Buffer(os.environ[var].strip(), lang)
    deadline = time.time() + wait * 60
    while True:
        by_id, ok_langs = snapshot(accounts)
        pending_now = [t for st in states.values() for tgt, t in st["targets"].items()
                       if tgt.split(".")[0] in ok_langs and
                       (t.get("mode") == "shareNow" or (t.get("mode") == "customScheduled" and t.get("dueAt") and
                       t["dueAt"] <= (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M:%S")))]
        unsettled = [t for t in pending_now if t.get("id") and by_id.get(t["id"], (None, {}))[1].get("status")
                     not in ("sent", "error", "failed")]
        if not unsettled or time.time() > deadline:
            break
        print(f"waiting for {len(unsettled)} post(s) going out now...")
        time.sleep(30)
    rows = []
    for slug, st in states.items():
        for tgt, t in sorted(st["targets"].items()):
            if not t.get("id"):
                rows.append((slug, tgt, "not created", t.get("error", "")[:160], ""))
                continue
            if tgt.split(".")[0] not in ok_langs:
                # this account was not read (allowance kept for posts, or Buffer refused): keep what we know
                when = t.get("sentAt") or t.get("dueAt") or ""
                shown = "sent" if t.get("status") == "sent" and t.get("link") else f"{t.get('status') or 'unknown'} (not re-read)"
                rows.append((slug, tgt, shown, "", f"{when} {t.get('link') or ''}".strip()))
                continue
            lang, node = by_id.get(t["id"], (None, {}))
            if node:
                status = node.get("status") or "not listed"
                t["status"] = status
                err = node.get("error") or node.get("errorMessage") or node.get("error.message") or ""
                link = node.get("externalLink") or node.get("serviceLink") or ""
                when = node.get("sentAt") or node.get("dueAt") or t.get("dueAt") or ""
                if link:
                    t["link"] = link
                if node.get("sentAt"):
                    t["sentAt"] = node["sentAt"]
            elif t.get("status") == "sent" and t.get("link"):
                # published earlier; Buffer no longer lists it (e.g. the channel was reconnected): keep what we know
                status, err, link, when = "sent", "", t["link"], t.get("sentAt") or t.get("dueAt") or ""
            else:
                status, err, link, when = "not listed", "", "", t.get("dueAt") or ""
                t["status"] = status
            rows.append((slug, tgt, status, str(err)[:160], f"{when} {link}".strip()))
        with open(os.path.join(ROOT, "state", slug + ".json"), "w", encoding="utf-8") as f:
            json.dump(st, f, ensure_ascii=False, indent=1)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    lines = [f"# Post status {now}", "", "| Episode | Target | Status | Error | When / link |", "|---|---|---|---|---|"]
    lines += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in rows]
    with open(os.path.join(ROOT, "state", "status.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    for lang, buf in accounts.items():
        print(f"{lang}: {buf.calls} Buffer API requests; allowance left: {Buffer.quota.get(lang, 'not reported')}")
    bufmod.save_left()


if __name__ == "__main__":
    main()
