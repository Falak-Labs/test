"""Add finished videos to the yallah-media branch without a full clone:
python3 put_media.py <file.mp4> [...]   -> yallah-media/<basename>, one commit, pushed.
Fetches only the branch head's trees (no file contents), so it is quick. Files must stay under 95 MB.
(The gh git data API is refused from Claude's sandbox, so this uses plain git push.)"""
import os, subprocess, sys

WORK = "/tmp/yallah-media-push"
HERE = os.path.dirname(os.path.abspath(__file__))

def git(*a, env=None, cwd=WORK):
    r = subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, env=env)
    if r.returncode:
        sys.exit(f"git {a[0]}: {r.stderr.strip()[-400:]}")
    return r.stdout.strip()

files = sys.argv[1:]
for p in files:
    assert os.path.getsize(p) < 95e6, f"{p} is too big for git"
url = git("remote", "get-url", "origin", cwd=HERE)
os.makedirs(WORK, exist_ok=True)
if not os.path.isdir(os.path.join(WORK, ".git")):
    git("init", "-q"); git("remote", "add", "origin", url)
for attempt in range(3):
    git("fetch", "-q", "--depth=1", "--filter=blob:none", "origin", "yallah-media")
    env = dict(os.environ, GIT_INDEX_FILE=os.path.join(WORK, "idx"))
    if os.path.exists(env["GIT_INDEX_FILE"]):
        os.remove(env["GIT_INDEX_FILE"])
    git("read-tree", "FETCH_HEAD", env=env)
    for p in files:
        h = git("hash-object", "-w", p)
        git("update-index", "--add", "--cacheinfo", f"100644,{h},{os.path.basename(p)}", env=env)
    tree = git("write-tree", env=env)
    msg = "yallah long videos: " + ", ".join(os.path.basename(p) for p in files) + " [skip ci]"
    c = git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit-tree", tree, "-p", "FETCH_HEAD", "-m", msg)
    r = subprocess.run(["git", "push", "origin", f"{c}:refs/heads/yallah-media"], cwd=WORK, capture_output=True, text=True)
    if r.returncode == 0:
        print("yallah-media", c[:10]); break
    print("push refused, retrying:", r.stderr.strip()[-200:])
else:
    sys.exit("push failed 3 times")
