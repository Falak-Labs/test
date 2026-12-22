"""Compare what the listeners heard with the vowelled hadith text, letter by letter and vowel by vowel.

  python3 tools/vowel_report.py set_dir [--ids a,b] [--quiet] [--json out.json]

set_dir: refs.json and heard/<engine>.json (the branch isl-check after the workflow "Islamic hadith check").
Listeners that write vowel marks are compared with the reference. For every word of the reference that carries marks:
  =  confirmed: same letters, and the same vowel on every marked letter inside the word
  ~  no contradiction, but the listener left some vowels unwritten (nothing proved)
  e  only the last vowel differs (case ending); a missing ending is a normal pause and is not counted
  V  a vowel inside the word differs, or a letter is doubled that should not be
  L  letters differ (another word was heard)
  -  the word was not heard at all
A line passes when no listener has V or L on a marked word and at least --need listeners confirm every marked word.
The machine only points: a flagged word is re-recorded (or listened to by a person); a passed line is very likely right.
"""
import argparse, glob, json, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("set"); ap.add_argument("--ids", default=""); ap.add_argument("--quiet", action="store_true")
ap.add_argument("--need", type=int, default=2); ap.add_argument("--json", default="")
ap.add_argument("--only", default="", help="comma list of listeners to use")
a = ap.parse_args()

MARK = {"َ": "a", "ُ": "u", "ِ": "i", "ْ": "o", "ً": "an", "ٌ": "un", "ٍ": "in", "ۡ": "o"}
SHADDA = "ّ"
# ض is compared as ظ: this narrator (like most Saudi speakers) says both as the same sound, and a listener that
# spells by habit can write either; the vowels on the letter are still compared
LET = {"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي", "ض": "ظ"}
NAME = {"a": "fatha", "u": "damma", "i": "kasra", "o": "sukun", "an": "fathatan", "un": "dammatan", "in": "kasratan", None: "none"}


def parse(text):
    """words; a word is a list of units [letter, doubled, vowel, written]"""
    words, cur = [], []
    for ch in text:
        if ch in MARK:
            if cur:
                cur[-1][2] = MARK[ch]; cur[-1][3] += ch
        elif ch == SHADDA:
            if cur:
                cur[-1][1] = True; cur[-1][3] += ch
        elif "ء" <= ch <= "غ" or "ف" <= ch <= "ي" or ch == "ٱ":
            cur.append([LET.get(ch, ch), False, None, ch])
        elif ch in "ـٰٕٓٔ‌‍‎‏" or "ۖ" <= ch <= "ۭ":
            if cur and ch == "ٰ":
                cur[-1][3] += ch
        else:
            if cur:
                words.append(cur); cur = []
    if cur:
        words.append(cur)
    return words


def align(r, h):
    """letters of the reference against letters heard: for each reference letter the index heard, or None"""
    n, m = len(r), len(h)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0] = i
    for j in range(1, m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (r[i - 1] != h[j - 1]))
    out, ins, i, j = [None] * n, [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i - 1][j - 1] + (r[i - 1] != h[j - 1]):
            out[i - 1] = j - 1 if r[i - 1] == h[j - 1] else ("sub", j - 1); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i - 1][j] + 1:
            i -= 1
        else:
            ins.append((i, j - 1)); j -= 1
    return out, ins


def word_text(w):
    return "".join(u[3] for u in w)


def judge(ref_words, hyp_text):
    hyp_words = parse(hyp_text)
    R = [(wi, ui, u) for wi, w in enumerate(ref_words) for ui, u in enumerate(w)]
    H = [(wi, ui, u) for wi, w in enumerate(hyp_words) for ui, u in enumerate(w)]
    al, ins = align([x[2][0] for x in R], [x[2][0] for x in H])
    res = []
    for wi, w in enumerate(ref_words):
        marked = [ui for ui, u in enumerate(w) if u[2] is not None or u[1]]
        if not marked:
            res.append(None); continue
        # the ending: the last marked letter, when nothing but an unmarked alif follows it
        last = marked[-1] if all(w[k][0] == "ا" for k in range(marked[-1] + 1, len(w))) and marked[-1] >= len(w) - 2 else None
        idx = [k for k, x in enumerate(R) if x[0] == wi]
        got = [al[k] for k in idx]
        heard_words = sorted({H[g][0] for g in got if isinstance(g, int)} | {H[g[1]][0] for g in got if isinstance(g, tuple)})
        heard = " ".join(word_text(hyp_words[k]) for k in heard_words)
        if all(g is None for g in got):
            res.append({"s": "-", "heard": "", "why": ["not heard"]}); continue
        why, letters_bad, inner_bad, end_bad, unknown = [], False, False, False, False
        for ui, g in zip(range(len(w)), got):
            u = w[ui]
            if g is None or isinstance(g, tuple):
                # a missing alif, waw or ya that only spells a long vowel is still a different word for a hadith: flag it
                letters_bad = True
                why.append(f"letter {u[0]} " + ("missing" if g is None else f"heard as {H[g[1]][2][0]}"))
                continue
            hu = H[g][2]
            sun = ui > 0 and w[ui - 1][0] == "ل" and w[ui - 1][2] is None and not w[ui - 1][1]
            if hu[1] and not u[1] and not sun:
                inner_bad = True; why.append(f"{u[0]} doubled")
            if u[2] is None:
                continue
            rv, hv = u[2], hu[2]
            if hv is None:
                if rv != "o" and ui != last:
                    unknown = True
                continue
            if rv == hv:
                continue
            if rv[0] == hv[0] and "o" not in (rv, hv):       # nunation written or not, same vowel
                continue
            if ui == last:
                if hv == "o":
                    continue                                   # pause
                end_bad = True; why.append(f"ending {u[0]}: {NAME[rv]} -> {NAME[hv]}")
            else:
                inner_bad = True; why.append(f"{u[0]}: {NAME[rv]} -> {NAME[hv]}")
        s = "L" if letters_bad else "V" if inner_bad else "e" if end_bad else "~" if unknown else "="
        res.append({"s": s, "heard": heard, "why": why})
    return res


refs = json.load(open(f"{a.set}/refs.json", encoding="utf-8"))
heard = {}
for p in sorted(glob.glob(f"{a.set}/heard/*.json")):
    d = json.load(open(p, encoding="utf-8"))
    for k, v in d.get("heard", {}).items():
        if not k.startswith(("xlsr", "iqra")):
            heard[k] = v
if a.only:
    heard = {k: v for k, v in heard.items() if k in a.only.split(",")}
names = sorted(heard)
want = set(a.ids.split(",")) if a.ids else None
summary, n_pass = [], 0
print("listeners:", ", ".join(names))
for r in refs:
    if want and r["id"] not in want:
        continue
    rw = parse(r["ref"])
    J = {n: judge(rw, heard[n].get(r["id"], "")) for n in names}
    marked = [i for i, w in enumerate(rw) if any(u[2] is not None or u[1] for u in w)]
    flags, weak = [], []
    for i in marked:
        st = {n: J[n][i] for n in names}
        bad = {n: x for n, x in st.items() if x["s"] in "VL-"}
        conf = [n for n, x in st.items() if x["s"] == "="]
        ends = {n: x for n, x in st.items() if x["s"] == "e"}
        if bad:
            flags.append((i, bad, conf))
        elif len(conf) < a.need:
            weak.append((i, conf, ends))
        elif ends:
            weak.append((i, conf, ends)) if len(ends) >= 2 else None
    verdict = "PASS" if not flags and not [w for w in weak if len(w[1]) < a.need] else "REVIEW"
    n_pass += verdict == "PASS"
    summary.append({"id": r["id"], "verdict": verdict, "control": r.get("control", False),
                    "flags": [{"word": word_text(rw[i]), "by": {n: x for n, x in bad.items()}, "confirmed_by": conf} for i, bad, conf in flags],
                    "weak": [{"word": word_text(rw[i]), "confirmed_by": conf, "endings": ends} for i, conf, ends in weak]})
    if a.quiet and verdict == "PASS":
        continue
    print(f"\n{r['id']}  {verdict}{'  (control: a known wrong reading)' if r.get('control') else ''}   [{r.get('note', '')}]")
    print("  ref   :", r["ref"])
    for n in names:
        print(f"  {n:15s}:", heard[n].get(r["id"], ""))
    print("  words :", "  ".join(word_text(rw[i]) + " " + "".join(J[n][i]["s"] for n in names) for i in marked))
    for i, bad, conf in flags:
        for n, x in bad.items():
            print(f"  !! {word_text(rw[i])}  {n}: heard «{x['heard']}»  ({'; '.join(x['why'])})   confirmed by: {', '.join(conf) or 'nobody'}")
    for i, conf, ends in weak:
        e = "; ".join(f"{n}: «{x['heard']}» {', '.join(x['why'])}" for n, x in ends.items())
        print(f"  ?  {word_text(rw[i])}  confirmed by {len(conf)} ({', '.join(conf) or 'nobody'})" + (f"   endings: {e}" if e else ""))
real = [s for s in summary if not s["control"]]
print(f"\n{sum(s['verdict'] == 'PASS' for s in real)} of {len(real)} lines pass; controls flagged: "
      f"{sum(s['verdict'] != 'PASS' for s in summary if s['control'])} of {sum(1 for s in summary if s['control'])}")
if a.json:
    json.dump(summary, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
