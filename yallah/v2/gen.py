#!/usr/bin/env python3
"""Yallah Say, new style (v2): the script of one Short, from its lesson file.

usage:
  gen.py <lesson> <ma|pa> <page_dir> [--quiz N]
                                         writes <page_dir>/script.js (what the page shows and which take each beat plays);
                                         --quiz N keeps only the last N quiz questions (make.py uses it when a Short runs long)
  gen.py --lines <lesson>                writes the voice scripts: darija/lines/v2ma<lesson>.txt, v2pa<lesson>.txt (the
                                         host's own lines), v2en<lesson>.txt (the English friend's lines, shared by both
                                         dialects) and v2macommon.txt / v2pacommon.txt (the host's lines every lesson uses)
  gen.py --takes <lesson> <ma|pa>        prints, as JSON, every take the Short needs: [folder, speaker, id, text]

The cast: Y is the local host (speaks the dialect only), E is the English-speaking friend (says all the English).
A lesson is yallah/v2/lessons/<lesson>.json; yallah/v2/common.json holds the cast and the lines that never change.
A beat is one thing said (a take) or one silence (the viewer's turn); the page draws from the beat's "mode"."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
COMMON = json.load(open(os.path.join(HERE, "common.json"), encoding="utf-8"))


def lesson(lid):
    return json.load(open(os.path.join(HERE, "lessons", lid + ".json"), encoding="utf-8"))


def situation(L, loc, quiz=None):
    """A real situation: cold open, hook, three sentences (meaning, model, your turn, again), the hard word (not this, slowly in
    parts, your turn, the whole word, well done, then in a sentence with its meaning), the cold open again at full speed, two quiz questions, follow."""
    E, D, C, LB = L["en"], L[loc], COMMON["lines"][loc], COMMON["labels"][loc]
    B = []

    def y(tid, src, mode, common=False, **kw):
        B.append(dict(id=tid, sp="Y", mode=mode, ar=src["ar"], lat=src.get("lat", ""), say=src.get("say", src["ar"]), common=common, **kw))

    def e(tid, text, mode, **kw):
        B.append(dict(id=tid, sp="E", mode=mode, en=text, **kw))

    def gap(mode, of, **kw):
        B.append(dict(sil="auto", of=of, mode=mode, **kw))

    e("c0", E["cold"], "cold", scene="talk", seg=-1, pre=0.2, banner=LB["understood"])
    y("h1", D["hook"], "hook", scene="talk", seg=-1, pre=0.3, banner=D["hook"].get("banner"))
    for k, (le, ld) in enumerate(zip(E["lines"], D["lines"])):
        y(f"p{k + 1}", ld, "say", scene="talk", seg=k, k=k, pre=0.5, fx="whoosh")
        e(f"e{k + 1}", le["en"], "en", scene="talk", seg=k, k=k, tr=ld["ar"], hot=le.get("hot", []), pre=0.3)
        y(f"turn{k + 1}", C[f"turn{k % 3 + 1}"], "tprompt", common=True, scene="talk", seg=k, k=k, en=le["en"], tr=ld["ar"], pre=0.2)
        gap("turn", f"e{k + 1}", scene="talk", seg=k, k=k, en=le["en"], tr=ld["ar"], hot=le.get("hot", []), fx="ticks")
        e(f"e{k + 1}", le["en"], "again", scene="talk", seg=k, k=k, tr=ld["ar"], hot=le.get("hot", []), pre=0.12, fx="ding")
        if "mid" in D and le.get("hot"):
            y("mid", D["mid"], "mid", scene="talk", seg=k, k=k, en=le["en"], hot=le.get("hot", []), pre=0.3, banner=LB["careful"])
    W, n = E["word"], len(E["lines"])
    word = dict(full=W["full"], parts=W["parts"], say=W["say"], ar=D.get("word_ar", []), mean=D.get("word_mean", ""), trap=W.get("trap"))
    y("wi", C["wi"], "wintro", common=True, scene="word", seg=n, pre=0.55, fx="whoosh")
    if W.get("not"):
        e("wn", W["not"], "wnot", scene="word", seg=n, pre=0.25)
    e("ww", W["full"] + ".", "wslow", scene="word", seg=n, pre=0.35, parts=len(W["parts"]), slow=True, cuts=W.get("cuts"))
    y("rep", C["rep"], "wrep", common=True, scene="word", seg=n, pre=0.25)
    gap("wturn", "slow", scene="word", seg=n, fx="ticks")
    e("ww", W["full"] + ".", "wwhole", scene="word", seg=n, pre=0.12, fx="ding")
    if "good" in C:
        y("good", C["good"], "wgood", common=True, scene="word", seg=n, pre=0.2)
    e("es", E["sent"]["en"], "wsent", scene="word", seg=n, tr=D["sent"]["ar"], hot=E["sent"].get("hot", []), pre=0.45)
    y("st", D["sent"], "wtr", scene="word", seg=n, en=E["sent"]["en"], hot=E["sent"].get("hot", []), pre=0.25)
    y("ls", C["ls"], "listen", common=True, scene="talk", seg=n + 1, pre=0.55, fx="whoosh")
    e("c0", E["cold"], "replay", scene="talk", seg=n + 1, tr=D.get("cold_tr", ""), pre=0.3)
    y("bravo", C["bravo"], "bravo", common=True, scene="talk", seg=n + 1, pre=0.3, fx="tada0", banner=LB["bravo"])
    ans = {f"l{k + 1}": (f"e{k + 1}", E["lines"][k]["en"]) for k in range(n)}
    ans["sent"] = ("es", E["sent"]["en"])
    qs = list(enumerate(D["quiz"]))
    if quiz:
        qs = qs[-quiz:]                 # when one must go, the question on the hard word's sentence stays
    for j, (j0, q) in enumerate(qs):    # j0 names the take (it was recorded as question j0 + 1), j is what the viewer counts
        tid, text = ans[q["answer"]]
        y(f"q{j0 + 1}", q, "q", scene="quiz", seg=n + 2, j=j, show=q["show"], pre=0.55 if j == 0 else 0.45, fx="whoosh" if j == 0 else None)
        B.append(dict(sil=2.6, mode="qwait", scene="quiz", seg=n + 2, j=j, show=q["show"], fx="ticks"))
        e(tid, text, "qa", scene="quiz", seg=n + 2, j=j, show=q["show"], pre=0.1, fx="ding")
    y("cta", C["cta"], "cta", common=True, scene="end", seg=n + 3, pre=0.5, post=1.1, fx="jingle")
    segs = [str(k + 1) for k in range(n)] + ["word", "listen", "quiz"]
    return B, word, segs


KINDS = {"situation": situation}


def script(lid, loc, quiz=None):
    L = lesson(lid)
    B, word, segs = KINDS[L["kind"]](L, loc, quiz=quiz)
    for b in B:
        for k in [k for k, v in b.items() if v is None]:
            del b[k]
    return {"id": lid, "kind": L["kind"], "theme": loc, "title": {"ar": L[loc]["title"], "en": L["title_en"]}, "icon": L.get("icon"),
            "cast": COMMON["cast"][loc], "bg": COMMON["bg"][loc][L["place"]], "labels": COMMON["labels"][loc],
            "word": word, "segs": segs, "beats": B}


def takes(lid, loc):
    """[folder, speaker, id, text to say, settings] of every take, once each, in the order they are first heard."""
    seen, out = set(), []
    for b in script(lid, loc)["beats"]:
        if "id" not in b:
            continue
        folder = (f"v2{loc}common" if b.get("common") else f"v2{loc}{lid}") if b["sp"] == "Y" else f"v2en{lid}"
        if (folder, b["id"]) in seen:
            continue
        seen.add((folder, b["id"]))
        out.append([folder, b["sp"], b["id"], b.get("say") or b.get("en"), b.get("opts", "")])
    return out


def write_lines(lid):
    L = lesson(lid)
    files = {}
    for loc in ("ma", "pa"):
        for folder, sp, tid, text, opts in takes(lid, loc):
            files.setdefault(folder, {})[tid] = (sp, text, opts)
    head = {"en": f"# Yallah Say v2, lesson {lid} ({L['title_en']}): the English friend's lines, shared by both dialects.",
            "common": "# Yallah Say v2: the host's lines every lesson uses."}
    for folder, rows in files.items():
        p = os.path.join(ROOT, "darija", "lines", folder + ".txt")
        if folder.endswith("common") and os.path.exists(p):      # keep the lines already there, add the new ones
            old = {}
            for ln in open(p, encoding="utf-8"):
                parts = [x.strip() for x in ln.split("|")]
                if len(parts) >= 3 and not ln.startswith("#"):
                    old[parts[1]] = (parts[0], parts[2], " ".join(parts[3:]))
            old.update(rows); rows = old
        top = head["common"] if folder.endswith("common") else head["en"] if folder.startswith("v2en") else f"# Yallah Say v2, lesson {lid} ({L['title_en']}, {folder[2:4]}): the host's own lines."
        with open(p, "w", encoding="utf-8") as f:
            f.write(top + "\n# SPEAKER | id | text to say      (Y the local host, E the English-speaking friend)\n")
            for tid, (sp, text, opts) in rows.items():
                f.write(f"{sp} | {tid} | {text}" + (f" | {opts}" if opts else "") + "\n")
        print(f"{folder}: {len(rows)} lines, {sum(len(r[1]) for r in rows.values())} characters")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--lines":
        write_lines(a[1])
    elif a and a[0] == "--takes":
        print(json.dumps(takes(a[1], a[2]), ensure_ascii=False))
    elif len(a) in (3, 5):
        quiz = int(a[4]) if len(a) == 5 and a[3] == "--quiz" else None
        os.makedirs(a[2], exist_ok=True)
        s = script(a[0], a[1], quiz=quiz)
        open(os.path.join(a[2], "script.js"), "w", encoding="utf-8").write("window.SCRIPT=" + json.dumps(s, ensure_ascii=False, separators=(",", ":")) + ";\n")
        print(f"script {a[0]} {a[1]}: {len(s['beats'])} beats, hard word {s['word']['full']}")
    else:
        sys.exit(__doc__)
