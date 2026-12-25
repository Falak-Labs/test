"""Write state/status.md: every post this repo created, with Buffer's current status (scheduled / sent / error).

    python scripts/status.py [--all] [--wait-now MINUTES] [--reserve N]

An account is asked only when one of its posts is DUE_HOURS past its time and state/ does not hold its outcome yet
(see awaited). --all asks every account that has a post without an outcome, as every run did until Dec 25 2026.
--wait-now keeps checking posts that were sent "now" (tests) until they are sent or failed, up to MINUTES (it asks
like --all).
--reserve: skip an account whose 30-day Buffer API allowance (state/buffer-quota.json) is under N requests, so its
last requests go to new posts (0 always reads). The default leaves what posting needs for each day until the
allowance resets (buffer.reads_leave). A skipped or failed read leaves that account's targets as they were in state/
(before Nov 28 2026 they were all marked "not listed"), and a refused post keeps Buffer's reason in the table.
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
TABLE = os.path.join(ROOT, "state", "status.md")
SETTLED = ("error", "failed", "not listed")     # Buffer gave these posts their outcome: nothing to wait for
DUE_HOURS = (6, 12)                             # a post asks for a look when its time passed this many hours ago


def post_time(t):
    """When a handed-over post was due (a post sent "now": when it was created), or None."""
    for key in ("dueAt", "created"):
        try:
            when = dt.datetime.fromisoformat(str(t.get(key) or "").replace("Z", "+00:00"))
        except ValueError:
            continue
        return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)
    return None


def awaited(states, now, hours=DUE_HOURS):
    """The languages with a post worth asking Buffer about now: it was handed over (it has an id), its time passed
    hours[0] to hours[1] hours ago, and state/ does not hold its outcome (sent with its link, or refused).
    Why the wait: one look lists EVERY post of the account, 9 API requests on Dec 25 2026 and one more with each 100
    posts, and until then a look followed each of the 11 posting runs a day: 100 of the 100 requests a day that
    Buffer gives an account. A day's posts go out within 5 hours, so after 6 hours ONE look settles them all. Until
    then the hub reads TikTok itself and says so when a due post is not there.
    Why the end: a post that Buffer never settles would ask for a look at every run for good. A later look, asked
    for by a newer post, still brings its outcome."""
    first, last = dt.timedelta(hours=hours[0]), dt.timedelta(hours=hours[1])
    out = set()
    for st in states.values():
        for tgt, t in st["targets"].items():
            if not t.get("id") or (t.get("status") == "sent" and t.get("link")) or t.get("status") in SETTLED:
                continue
            when = post_time(t)
            if when and first <= now - when <= last:
                out.add(tgt.split(".")[0])
    return out


def table_reasons():
    """{(episode, target): Buffer's reason} from the table of the last run. The state files keep a refused post's
    status alone, so an account that is not read now would lose every reason (the hub shows them: hub/build_status.py
    reads this column the same way)."""
    out = {}
    try:
        with open(TABLE, encoding="utf-8") as fh:
            for line in fh:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                reason = " | ".join(cells[3:-1]).strip() if len(cells) >= 5 else ""
                if reason and cells[0] not in ("Episode", "---"):
                    out[(cells[0], cells[1])] = reason
    except OSError:
        pass
    return out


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
    reserve = None                                    # None: what posting needs until the allowance resets
    if "--reserve" in sys.argv:
        reserve = int(sys.argv[sys.argv.index("--reserve") + 1])
    everything = "--all" in sys.argv or wait > 0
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
    due_langs = awaited(states, dt.datetime.now(dt.timezone.utc))
    reasons = table_reasons()
    accounts = {}
    for lang, var in cfg["keys"].items():
        if not (os.environ.get(var, "").strip() and lang in open_langs):
            continue
        if not everything and lang not in due_langs:
            print(f"{lang}: not read: none of its posts is {DUE_HOURS[0]} to {DUE_HOURS[1]} hours past its time "
                  "without an outcome (one look settles a whole day's posts; --all reads now); its targets stay as "
                  "they were in state/")
            continue
        low, left = bufmod.low_allowance(lang, reserve)
        if low:
            print(f"{lang}: not read: {left} Buffer API requests left in this 30-day window, kept for new posts "
                  f"until it resets ({'--reserve ' + str(reserve) if reserve is not None else 'buffer.reads_leave'}); "
                  "its targets stay as they were in state/")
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
                final = (t.get("status") == "sent" and t.get("link")) or t.get("status") in SETTLED
                shown = t["status"] if final else f"{t.get('status') or 'unknown'} (not re-read)"
                # a refused post keeps Buffer's reason from the last look (the state file holds the status alone)
                kept = reasons.get((slug, tgt), "") if t.get("status") in ("error", "failed") else ""
                rows.append((slug, tgt, shown, kept, f"{when} {t.get('link') or ''}".strip()))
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
    with open(TABLE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    for lang, buf in accounts.items():
        print(f"{lang}: {buf.calls} Buffer API requests; allowance left: {Buffer.quota.get(lang, 'not reported')}")
    bufmod.save_left()


if __name__ == "__main__":
    main()
