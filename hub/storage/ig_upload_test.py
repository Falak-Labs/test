#!/usr/bin/env python3
"""Can Instagram take a video straight from the GitHub runner, with no public link at all?

Creates a Reel container, hands Instagram the video, waits until Instagram has processed it, and stops.
It NEVER publishes: the container is left alone and Instagram drops it after 24 hours.

    python hub/storage/ig_upload_test.py <handle> <video file>            direct upload of the file's bytes
    python hub/storage/ig_upload_test.py <handle> <video file> --url URL  Instagram fetches URL instead

The second form checks whether a temporary public link (for example a GitHub release file) is accepted.
Prints facts only, never the token.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "scripts"))
import ig_secret  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    url = sys.argv[sys.argv.index("--url") + 1] if "--url" in sys.argv else ""
    handle, path = args[0], args[1]
    creds = ig_secret.load()
    tok = creds.token_for(handle)
    if not tok:
        print("no Instagram token in IG_ACCOUNTS")
        return 2
    ids = ig_secret.resolve_ids(creds, [handle], business_id=os.environ.get("IG_BUSINESS_ID"), save=False)
    ig_id = ids.get(handle)
    if not ig_id:
        print(f"@{handle}: account id not found")
        return 2
    print(f"@{handle}: account id {ig_id}")
    import requests
    try:
        if url:
            print(f"way tested: Instagram fetches the public link {url}")
            box = ig_secret.graph(creds, "POST", f"{ig_id}/media", token=tok, media_type="REELS", video_url=url,
                                  share_to_feed="false")
        else:
            size = os.path.getsize(path)
            print(f"way tested: direct upload of {path} ({size} bytes), no public link")
            box = ig_secret.graph(creds, "POST", f"{ig_id}/media", token=tok, media_type="REELS",
                                  upload_type="resumable", share_to_feed="false")
            uri = box.get("uri")
            print(f"container {box.get('id')} created; upload address given: {'yes' if uri else 'NO'}"
                  + (f" ({uri.split('/')[2]})" if uri else ""))
            if not uri:
                print(creds.mask(str(box))[:300])
                return 1
            with open(path, "rb") as f:
                r = requests.post(uri, data=f, timeout=600,
                                  headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(size)})
            print(f"upload answered HTTP {r.status_code}: {creds.mask(r.text)[:300]}")
            if r.status_code >= 400:
                return 1
    except RuntimeError as e:
        print(f"REFUSED: {creds.mask(str(e))[:400]}")
        return 1
    box_id = box["id"]
    last = ""
    for _ in range(40):                                   # up to about 7 minutes
        time.sleep(10)
        try:
            st = ig_secret.graph(creds, "GET", box_id, token=tok, fields="status_code,status")
        except RuntimeError as e:
            print(f"status check failed: {creds.mask(str(e))[:300]}")
            continue
        now = f"{st.get('status_code')} {st.get('status') or ''}".strip()
        if now != last:
            print(f"Instagram says: {now}")
            last = now
        if st.get("status_code") in ("FINISHED", "ERROR", "EXPIRED"):
            break
    ok = last.startswith("FINISHED")
    print("RESULT: " + ("Instagram accepted the video this way. It was NOT published (the container just expires)."
                        if ok else "Instagram did not accept the video this way."))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
