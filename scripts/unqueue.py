"""Take chosen posts out of Buffer's queue before they go out. The video files and posts files stay, so a post can be
queued again (remove its entry from state/<slug>.json). A post Buffer already sent is left alone.

    python scripts/unqueue.py <lang> <platform> <slug> [<slug> ...]
    python scripts/unqueue.py en tiktok ep239-tap
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post  # noqa: E402
from buffer import BufferError, unwrap  # noqa: E402


def delete_post(buf, post_id):
    mf = buf.field("Mutation", "deletePost")
    if not mf:
        raise BufferError("Buffer's API has no deletePost")
    in_type = unwrap(next(a for a in mf["args"] if a["name"] == "input")["type"])["name"]
    ret = unwrap(mf["type"])["name"]
    members = [p["name"] for p in buf.type(ret).get("possibleTypes") or []] or [ret]
    frags = " ".join("... on %s { message }" % m for m in members
                     if any(f["name"] == "message" for f in buf.type(m).get("fields") or []))
    key = "id" if buf.input_field(in_type, "id") else "postId"
    d = buf.q("mutation($input: %s!) { deletePost(input: $input) { __typename %s } }" % (in_type, frags),
              {"input": {key: post_id}})["deletePost"]
    if d.get("message"):
        raise BufferError(d["message"])
    return d.get("__typename")


def main():
    lang, platform, slugs = sys.argv[1], sys.argv[2], sys.argv[3:]
    cfg = post.load_yaml(os.path.join(post.ROOT, "config.yml"))
    key = os.environ.get(cfg["keys"][lang], "").strip()
    if not key:
        sys.exit(f"no Buffer key for {lang}")
    acc = post.Account(key, lang)
    sent = set()
    for org in {ch["organizationId"] for ch in acc.all_channels}:
        sent |= {n.get("id") for n in acc.buf.posts(org, ["sent"])}
    tgt = f"{lang}.{platform}"
    fails = 0
    for slug in slugs:
        st = post.load_state(slug)
        rec = st["targets"].get(tgt) or {}
        if not rec.get("id"):
            post.log(f"{slug} {tgt}: no Buffer post to take out")
            continue
        if rec["id"] in sent:
            post.log(f"{slug} {tgt}: already sent, left alone")
            continue
        try:
            answer = delete_post(acc.buf, rec["id"])
        except (BufferError, RuntimeError) as e:
            post.log(f"{slug} {tgt}: NOT taken out: {str(e)[:300]}")
            fails += 1
            continue
        # the id stays, so no later run hands this post to Buffer again
        rec.update({"status": "skipped", "skipped": post.NOW.isoformat(timespec="seconds")})
        st["targets"][tgt] = rec
        post.save_state(slug, st)
        post.log(f"{slug} {tgt}: taken out of the queue ({answer})")
    with open(os.path.join(post.ROOT, "state", "last-run.md"), "w", encoding="utf-8") as f:
        f.write(f"# Unqueue run {post.NOW.isoformat(timespec='seconds')}\n\n" + "\n".join(f"- {m}" for m in post.LOG) + "\n")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
