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


if __name__ == "__main__":
    # Shape only. Never the value.
    print(json.dumps(describe(), indent=1))
    sys.exit(0 if load().any_token() else 1)
