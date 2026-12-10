#!/usr/bin/env python3
"""The one reader of the Instagram secret, shared by every Instagram script in this repo.

The real secret is the GitHub Actions secret IG_ACCOUNTS (Ahmad, Dec 10 2026). IG_SYSTEM_TOKEN was a wrong guess;
it is still read as a fallback for the token only, so nothing breaks if it is ever added.

IG_ACCOUNTS may hold any of these shapes, and all are understood:
  - the token alone                                   EAAB...
  - JSON with a token and handle -> id                {"token": "EAAB...", "accounts": {"thedarktoldme": "1784..."}}
  - JSON handle -> id (token elsewhere)               {"thedarktoldme": "1784...", ...}
  - JSON handle -> {id, token}                        {"thedarktoldme": {"id": "1784...", "token": "EAAB..."}}
  - JSON list of {username|handle, id, token?}
  - plain lines                                       token: EAAB...  /  thedarktoldme: 1784...

The value is never printed, logged or written anywhere. `describe()` reports only its shape (length, JSON or not,
key names, how many entries, whether a token and ids were found), which is what
`python scripts/ig_secret.py` prints in the workflows.
"""
import json
import os
import re
import sys

TOKEN_KEYS = {"token", "access_token", "accesstoken", "system_token", "system_user_token", "ig_system_token",
              "ig_token", "user_access_token", "page_access_token", "bearer"}
ID_KEYS = ("id", "ig_user_id", "ig_id", "instagram_id", "user_id", "account_id")
NAME_KEYS = ("username", "handle", "name", "account", "ig_username")
CONTAINER_KEYS = {"accounts", "ids", "instagram", "ig", "ig_accounts", "users", "data"}


def _looks_token(v):
    return isinstance(v, str) and len(v) >= 40 and not v.isdigit() and not re.search(r"\s", v)


def _looks_id(v):
    return (isinstance(v, int) and v > 10 ** 9) or (isinstance(v, str) and v.strip().isdigit() and len(v.strip()) >= 10)


def _norm(handle):
    return str(handle).strip().lower().lstrip("@")


class Creds:
    def __init__(self):
        self.token = ""          # shared token (system user)
        self.ids = {}            # handle -> ig user id
        self.tokens = {}         # handle -> its own token, when the secret holds one per account
        self.shape = {}

    def token_for(self, handle=None):
        """The account's own token if the secret has one, else the shared token."""
        if handle and self.tokens.get(_norm(handle)):
            return self.tokens[_norm(handle)]
        return self.token or next(iter(self.tokens.values()), "")

    def any_token(self):
        return self.token or next(iter(self.tokens.values()), "")

    def secrets(self):
        """Every secret value, so callers can mask them in error text."""
        return [t for t in [self.token, *self.tokens.values()] if t]

    def mask(self, text):
        text = str(text)
        for t in self.secrets():
            text = text.replace(t, "***")
        return text


def _account(c, handle, v):
    """One entry: v is an id, a token, or a dict with id/token."""
    if isinstance(v, dict):
        handle = next((v[k] for k in NAME_KEYS if v.get(k)), handle)
        i = next((v[k] for k in ID_KEYS if v.get(k)), None)
        t = next((v[k] for k in v if str(k).lower() in TOKEN_KEYS and v[k]), None)
        if handle and i:
            c.ids[_norm(handle)] = str(i)
        if handle and t:
            c.tokens[_norm(handle)] = str(t)
        elif t and not c.token:
            c.token = str(t)
    elif handle and _looks_id(v):
        c.ids[_norm(handle)] = str(v).strip()
    elif handle and _looks_token(v):
        c.tokens[_norm(handle)] = v


def _walk(c, j):
    if isinstance(j, list):
        for a in j:
            _account(c, None, a)
        return
    for k, v in j.items():
        kl = str(k).lower()
        if kl in TOKEN_KEYS and isinstance(v, str):
            c.token = v.strip()
        elif kl in CONTAINER_KEYS and isinstance(v, (dict, list)):
            _walk(c, v)
        else:
            _account(c, k, v)


def load(env=None):
    env = os.environ if env is None else env
    c = Creds()
    raw = (env.get("IG_ACCOUNTS") or "").strip()
    c.shape = {"set": bool(raw), "length": len(raw), "json": False}
    if raw:
        try:
            j = json.loads(raw)
        except ValueError:
            j = None
        if isinstance(j, (dict, list)):
            c.shape.update(json=True, type=type(j).__name__, entries=len(j),
                           keys=sorted(str(k) for k in j) if isinstance(j, dict) else
                           sorted({str(k) for a in j if isinstance(a, dict) for k in a}))
            _walk(c, j)
        elif isinstance(j, str) and _looks_token(j.strip()):
            c.shape.update(json=True, type="string")
            c.token = j.strip()
        else:
            pairs = re.findall(r"^\s*@?([A-Za-z0-9._]+)\s*[:=,]\s*\"?([^\s\"]+)\"?\s*$", raw, re.M)
            if pairs:
                c.shape.update(type="lines", entries=len(pairs))
                for k, v in pairs:
                    if k.lower() in TOKEN_KEYS:
                        c.token = v
                    else:
                        _account(c, k, v)
            elif _looks_token(raw):
                c.shape.update(type="token")
                c.token = raw
            else:
                c.shape.update(type="unknown")
    if not c.token:
        fallback = (env.get("IG_SYSTEM_TOKEN") or "").strip()
        if fallback:
            c.token = fallback
            c.shape["token_from"] = "IG_SYSTEM_TOKEN"
    return c


def describe(c=None):
    c = c or load()
    s = dict(c.shape)
    s.update(token_found=bool(c.token), per_account_tokens=len(c.tokens), ids_found=len(c.ids),
             handles=sorted(set(c.ids) | set(c.tokens)))
    return s


# ---------------------------------------------------------------- Graph API and account ids (shared by every poster)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "state", "ig-accounts.json")      # handle -> Instagram user id (ids are not secret)
GRAPH_VERSION = "v24.0"


def graph(creds, method, path, token=None, version=GRAPH_VERSION, **params):
    """One Graph API call. The token goes in a header; any token in an error text is masked."""
    import time

    import requests
    url = path if path.startswith("http") else f"https://graph.facebook.com/{version}/{path.lstrip('/')}"
    tok = token or creds.token_for()
    r = None
    for attempt in range(3):
        try:
            r = requests.request(method, url, params=params if method == "GET" else None,
                                 data=params if method != "GET" else None, timeout=60,
                                 headers={"Authorization": f"Bearer {tok}"})
        except requests.RequestException as e:
            if attempt == 2:
                raise RuntimeError(creds.mask(f"network: {e}"))
            time.sleep(5 * (attempt + 1))
            continue
        if r.status_code < 500:
            break
        time.sleep(5 * (attempt + 1))
    try:
        j = r.json()
    except ValueError:
        j = {"error": {"message": r.text[:300]}}
    if isinstance(j, dict) and "error" in j:
        e = j["error"]
        raise RuntimeError(creds.mask(f"{e.get('code')}/{e.get('error_subcode')} {e.get('message')}"))
    return j


def known_ids(creds=None):
    """Ids we already hold without asking Meta: the secret, the committed cache, and yallah/config.json."""
    ids = {}
    try:
        with open(os.path.join(ROOT, "yallah", "config.json"), encoding="utf-8") as fh:
            for acc in (json.load(fh).get("accounts") or {}).values():
                handle = ((acc.get("channels") or {}).get("instagram") or [None])[0]
                if handle and acc.get("ig_user_id"):
                    ids[_norm(handle)] = str(acc["ig_user_id"])
    except (OSError, ValueError):
        pass
    try:
        with open(CACHE, encoding="utf-8") as fh:
            ids.update({_norm(k): str(v) for k, v in json.load(fh).items() if v})
    except (OSError, ValueError):
        pass
    if creds:
        ids.update(creds.ids)
    return ids


def resolve_ids(creds, handles, business_id=None, refresh=False, log=None, save=True):
    """handle -> Instagram user id for every handle asked for, trying every route the token allows:
    1. ids we already hold (secret, state/ig-accounts.json, yallah/config.json);
    2. the Facebook Pages the token can see (me/accounts -> instagram_business_account);
    3. the business portfolio's lists (needs business_management, which the system-user token may lack);
    4. business discovery by username from any account we already know (needs only instagram_basic).
    New ids are written to state/ig-accounts.json. Returns whatever was found; a missing handle is simply absent."""
    _log = log or (lambda m: None)
    log = lambda m: _log(creds.mask(m))          # belt and braces: nothing logged here can carry a token
    want = {_norm(h) for h in handles}
    ids = known_ids(creds)
    before = dict(ids)
    if refresh or not want <= set(ids):
        try:
            j = graph(creds, "GET", "me/accounts", fields="name,instagram_business_account{id,username}", limit=100)
            for page in j.get("data", []):
                a = page.get("instagram_business_account") or {}
                if a.get("username") and a.get("id"):
                    ids[_norm(a["username"])] = str(a["id"])
        except RuntimeError as e:
            log(f"pages list: {e}")
    if business_id and not want <= set(ids):
        for edge in ("owned_instagram_accounts", "client_instagram_accounts"):
            try:
                j = graph(creds, "GET", f"{business_id}/{edge}", fields="id,username", limit=100)
                for a in j.get("data", []):
                    if a.get("username") and a.get("id"):
                        ids[_norm(a["username"])] = str(a["id"])
            except RuntimeError as e:
                log(f"{edge}: {e}")
    seed = next(iter(ids.values()), None)
    for h in sorted(want - set(ids)):
        if not seed:
            break
        try:
            j = graph(creds, "GET", seed, fields=f"business_discovery.username({h}){{id,username}}")
            a = j.get("business_discovery") or {}
            if a.get("id"):
                ids[_norm(a.get("username") or h)] = str(a["id"])
        except RuntimeError as e:
            log(f"discovery @{h}: {e}")
    if save and ids != before:
        try:
            os.makedirs(os.path.dirname(CACHE), exist_ok=True)
            with open(CACHE, "w", encoding="utf-8") as fh:
                json.dump(ids, fh, indent=1, sort_keys=True)
        except OSError:
            pass
    return ids


def check(handles, business_id=None, out=print):
    """Report on the token and each account. Prints names, ids, permissions and quotas; never the token.
    Returns the number of accounts that cannot be posted to."""
    c = load()
    _out = out
    out = lambda m: _out(c.mask(m))              # belt and braces: nothing printed here can carry a token
    out("IG_ACCOUNTS shape: " + json.dumps(describe(c)))
    if not c.any_token():
        out("no token found")
        return len(handles) or 1
    try:
        me = graph(c, "GET", "me", fields="id,name")
        out(f"token belongs to: {me.get('name')} ({me.get('id')})")
    except RuntimeError as e:
        out(f"token check failed: {e}")
        return len(handles) or 1
    try:
        perms = graph(c, "GET", "me/permissions").get("data", [])
        out("permissions granted: " + ", ".join(sorted(p["permission"] for p in perms if p.get("status") == "granted")))
        declined = sorted(p["permission"] for p in perms if p.get("status") != "granted")
        if declined:
            out("permissions not granted: " + ", ".join(declined))
    except RuntimeError as e:
        out(f"permissions: {e}")
    ids = resolve_ids(c, handles, business_id=business_id, refresh=True, log=out)
    bad = 0
    for h in sorted({_norm(x) for x in handles}):
        i = ids.get(h)
        if not i:
            out(f"@{h}: NOT FOUND by any route")
            bad += 1
            continue
        line = f"@{h} id {i}"
        try:
            a = graph(c, "GET", i, token=c.token_for(h), fields="username,followers_count,media_count")
            line += f" | followers {a.get('followers_count')} | posts {a.get('media_count')}"
        except RuntimeError as e:
            line += f" | profile: {e}"
        try:
            q = graph(c, "GET", f"{i}/content_publishing_limit", token=c.token_for(h), fields="quota_usage,config")
            q = (q.get("data") or [{}])[0]
            line += f" | posted in 24 h: {q.get('quota_usage')} of {(q.get('config') or {}).get('quota_total')} | CAN POST"
        except RuntimeError as e:
            line += f" | CANNOT POST: {e}"
            bad += 1
        out(line)
    return bad


if __name__ == "__main__":
    #   python scripts/ig_secret.py                      shape of the secret only (never the value)
    #   python scripts/ig_secret.py check <handle> ...   token owner, permissions, and each account's id and quota
    if len(sys.argv) > 2 and sys.argv[1] == "check":
        sys.exit(1 if check(sys.argv[2:], business_id=os.environ.get("IG_BUSINESS_ID")) else 0)
    print(json.dumps(describe(), indent=1))
    sys.exit(0 if load().any_token() else 1)
