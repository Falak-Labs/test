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


class Maker:
    """The beats of one Short, built from blocks every kind of Short shares: sentence (meaning, model, your turn,
    again), hard word, listen again, quiz, follow. A kind is a function that calls the blocks in its own order."""

    def __init__(self, L, loc):
        self.L, self.loc = L, loc
        self.E, self.D, self.C, self.LB = L["en"], L[loc], COMMON["lines"][loc], COMMON["labels"][loc]
        self.B, self.segs = [], []

    def y(self, tid, src, mode, common=False, **kw):
        self.B.append(dict(id=tid, sp="Y", mode=mode, ar=src["ar"], lat=src.get("lat", ""), say=src.get("say", src["ar"]), common=common, **kw))

    def e(self, tid, text, mode, **kw):
        self.B.append(dict(id=tid, sp="E", mode=mode, en=text, **kw))

    def gap(self, mode, of, **kw):
        self.B.append(dict(sil="auto", of=of, mode=mode, **kw))

    def seg(self, name):
        """Open the next part of the Short (one pill in the progress row); returns its number."""
        self.segs.append(name)
        return len(self.segs) - 1

    # ---- blocks ----
    def cold(self):
        E, D, LB = self.E, self.D, self.LB
        self.e("c0", E["cold"], "cold", scene="talk", seg=-1, pre=0.2, banner=LB["understood"])
        self.y("h1", D["hook"], "hook", scene="talk", seg=-1, pre=0.3, banner=D["hook"].get("banner"))

    def sentence(self, k, le, ld):
        """One phrase: the host gives the meaning, Emma says it, the viewer's turn, Emma again."""
        C, D, LB = self.C, self.D, self.LB
        g = self.seg(str(k + 1))
        self.y(f"p{k + 1}", ld, "say", scene="talk", seg=g, k=k, pre=0.5, fx="whoosh")
        self.e(f"e{k + 1}", le["en"], "en", scene="talk", seg=g, k=k, tr=ld["ar"], hot=le.get("hot", []), pre=0.3)
        self.y(f"turn{k + 1}", C[f"turn{k % 3 + 1}"], "tprompt", common=True, scene="talk", seg=g, k=k, en=le["en"], tr=ld["ar"], pre=0.2)
        self.gap("turn", f"e{k + 1}", scene="talk", seg=g, k=k, en=le["en"], tr=ld["ar"], hot=le.get("hot", []), fx="ticks")
        self.e(f"e{k + 1}", le["en"], "again", scene="talk", seg=g, k=k, tr=ld["ar"], hot=le.get("hot", []), pre=0.12, fx="ding")
        if "mid" in D and le.get("hot"):
            self.y("mid", D["mid"], "mid", scene="talk", seg=g, k=k, en=le["en"], hot=le.get("hot", []), pre=0.3, banner=LB["careful"])

    def word(self):
        """The hard word: not like this, slowly in parts, your turn, the whole word, well done, then in a sentence
        close to the viewer's life, with its meaning."""
        E, D, C = self.E, self.D, self.C
        W, n = E["word"], self.seg("word")
        self.y("wi", C["wi"], "wintro", common=True, scene="word", seg=n, pre=0.55, fx="whoosh")
        if W.get("not"):
            self.e("wn", W["not"], "wnot", scene="word", seg=n, pre=0.25)
        self.e("ww", W["full"] + ".", "wslow", scene="word", seg=n, pre=0.35, parts=len(W["parts"]), slow=True, cuts=W.get("cuts"))
        self.y("rep", C["rep"], "wrep", common=True, scene="word", seg=n, pre=0.25)
        self.gap("wturn", "slow", scene="word", seg=n, fx="ticks")
        self.e("ww", W["full"] + ".", "wwhole", scene="word", seg=n, pre=0.12, fx="ding")
        if "good" in C:
            self.y("good", C["good"], "wgood", common=True, scene="word", seg=n, pre=0.2)
        self.e("es", E["sent"]["en"], "wsent", scene="word", seg=n, tr=D["sent"]["ar"], hot=E["sent"].get("hot", []), pre=0.45)
        self.y("st", D["sent"], "wtr", scene="word", seg=n, en=E["sent"]["en"], hot=E["sent"].get("hot", []), pre=0.25)
        return dict(full=W["full"], parts=W["parts"], say=W["say"], ar=D.get("word_ar", []), mean=D.get("word_mean", ""), trap=W.get("trap"))

    def listen(self):
        """The first line again at full speed, now with its meaning: the open loop closes."""
        E, D, C, LB = self.E, self.D, self.C, self.LB
        n = self.seg("listen")
        self.y("ls", C["ls"], "listen", common=True, scene="talk", seg=n, pre=0.55, fx="whoosh")
        self.e("c0", E["cold"], "replay", scene="talk", seg=n, tr=D.get("cold_tr", ""), pre=0.3)
        self.y("bravo", C["bravo"], "bravo", common=True, scene="talk", seg=n, pre=0.3, fx="tada0", banner=LB["bravo"])

    def quiz(self, keep=None):
        """How do you say ...? The phrase in the dialect on the board, a few seconds to answer, Emma says it."""
        E, D = self.E, self.D
        n = self.seg("quiz")
        ans = {f"l{k + 1}": (f"e{k + 1}", le["en"]) for k, le in enumerate(E.get("lines", []))}
        if "sent" in E:
            ans["sent"] = ("es", E["sent"]["en"])
        qs = list(enumerate(D["quiz"]))
        if keep:
            qs = qs[-keep:]                 # when one must go, the question on the hard word's sentence stays
        for j, (j0, q) in enumerate(qs):    # j0 names the take (it was recorded as question j0 + 1), j is what the viewer counts
            tid, text = ans[q["answer"]]
            self.y(f"q{j0 + 1}", q, "q", scene="quiz", seg=n, j=j, show=q["show"], pre=0.55 if j == 0 else 0.45, fx="whoosh" if j == 0 else None)
            self.B.append(dict(sil=2.6, mode="qwait", scene="quiz", seg=n, j=j, show=q["show"], fx="ticks"))
            self.e(tid, text, "qa", scene="quiz", seg=n, j=j, show=q["show"], pre=0.1, fx="ding")

    def cta(self):
        self.y("cta", self.C["cta"], "cta", common=True, scene="end", seg=len(self.segs), pre=0.5, post=1.1, fx="jingle")


def situation(L, loc, quiz=None):
    """A real situation: a line of real English first, a hook, three phrases, the hard word, the first line again at
    full speed, two quiz questions, follow."""
    m = Maker(L, loc)
    m.cold()
    for k, (le, ld) in enumerate(zip(m.E["lines"], m.D["lines"])):
        m.sentence(k, le, ld)
    word = m.word()
    m.listen()
    m.quiz(keep=quiz)
    m.cta()
    return m.B, word, m.segs


def hardword(L, loc, quiz=None):
    """The hard word of the day: a real line with the word in it, a hook, the word itself straight away (the answer
    comes early), then the word in phrases the viewer can use, the first line again, a quiz, follow."""
    m = Maker(L, loc)
    m.cold()
    word = m.word()
    for k, (le, ld) in enumerate(zip(m.E["lines"], m.D["lines"])):
        m.sentence(k, le, ld)
    m.listen()
    m.quiz(keep=quiz)
    m.cta()
    return m.B, word, m.segs


def expression(L, loc, quiz=None):
    """The expression of the day: it is heard in a real line, the host says what it does NOT mean and then what it
    means (with the expression kept on screen), phrases with it, the hard word, the first line again, a quiz, follow."""
    m = Maker(L, loc)
    m.cold()
    x = m.E["expr"]
    for tid, banner in (("x1", m.LB.get("literal")), ("x2", m.D.get("means_banner") or m.LB.get("meaning"))):
        if tid in m.D:
            m.y(tid, m.D[tid], "note", scene="talk", seg=-1, en=x["en"], hot=x.get("hot", []), pre=0.35, banner=banner)
    for k, (le, ld) in enumerate(zip(m.E["lines"], m.D["lines"])):
        m.sentence(k, le, ld)
    word = m.word()
    m.listen()
    m.quiz(keep=quiz)
    m.cta()
    return m.B, word, m.segs


def _drill(m, items_en, items_loc, wrong=False):
    """Question after question on the board: the host says it in the dialect, a few seconds to answer, Emma says it,
    the viewer's turn, Emma again. With wrong=True the board shows a wrong English sentence to fix."""
    LB = m.LB
    for j, (ie, il) in enumerate(zip(items_en, items_loc)):
        g = m.seg(str(j + 1))
        show = ie["wrong"] if wrong else il.get("show", il["ar"].rstrip(".!؟?"))
        en = ie["right"] if wrong else ie["en"]
        extra = dict(wrong=True, qlabel=LB.get("fix", LB["quiz"])) if wrong else {}
        m.y(f"p{j + 1}", il, "q", scene="quiz", seg=g, j=j, show=show, pre=0.55 if j == 0 else 0.45, fx="whoosh", **extra)
        m.B.append(dict(sil=2.6, mode="qwait", scene="quiz", seg=g, j=j, show=show, fx="ticks", prompt=LB.get("fix_it") if wrong else None, **extra))
        m.e(f"e{j + 1}", en, "qa", scene="quiz", seg=g, j=j, show=show, tr=il["ar"], hot=ie.get("hot", []), pre=0.1, fx="ding", **extra)
        if il.get("why"):
            m.y(f"y{j + 1}", il["why"], "qwhy", scene="quiz", seg=g, j=j, en=en, hot=ie.get("hot", []), pre=0.25, **extra)
        m.gap("qturn", f"e{j + 1}", scene="quiz", seg=g, j=j, en=en, tr=il["ar"], hot=ie.get("hot", []), fx="ticks", **extra)
        m.e(f"e{j + 1}", en, "qagain", scene="quiz", seg=g, j=j, tr=il["ar"], hot=ie.get("hot", []), pre=0.12, fx="ding", **extra)


def quickquiz(L, loc, quiz=None):
    """A quick quiz: the host opens with how many questions, then each one on the board (how do you say it?), the
    hard word, follow. --quiz N keeps the first N questions when the Short runs long."""
    m = Maker(L, loc)
    m.y("h1", m.D["hook"], "hook", scene="talk", seg=-1, pre=0.25, banner=m.D["hook"].get("banner"))
    n = quiz or len(m.E["items"])
    _drill(m, m.E["items"][:n], m.D["items"][:n])
    word = m.word()
    m.cta()
    return m.B, word, m.segs


def mistake(L, loc, quiz=None):
    """Fix a common mistake: a wrong sentence on the board (never said out loud), the host gives what is meant, a
    few seconds to fix it, Emma says it right, the viewer's turn, Emma again; then the hard word, follow."""
    m = Maker(L, loc)
    m.y("h1", m.D["hook"], "hook", scene="talk", seg=-1, pre=0.25, banner=m.D["hook"].get("banner"))
    n = quiz or len(m.E["items"])
    _drill(m, m.E["items"][:n], m.D["items"][:n], wrong=True)
    word = m.word()
    m.cta()
    return m.B, word, m.segs


KINDS = {"situation": situation, "word": hardword, "expression": expression, "quiz": quickquiz, "mistake": mistake}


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
