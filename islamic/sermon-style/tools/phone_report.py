"""Second vowel check, by sound only: a phoneme recogniser with no language model against the vowelled hadith text.

  python3 tools/phone_report.py set_dir [--ids a,b] [--quiet] [--json out.json] [--listener xlsr_espeak]

The recogniser (wav2vec2 xlsr-53 espeak, run by the workflow "Islamic hadith check") writes the sounds it hears as IPA
with no dictionary and no grammar, so it cannot "correct" a wrong vowel into the expected word. This script turns the
vowelled reference into the sounds it should have, lines the two up, and reports per word:
  VOWEL   a short or long vowel was heard as a clearly different vowel (a / i / u)
  CONS    a consonant of the word is missing or different
It is a coarse instrument (it mishears single sounds now and then): a flag means "check this word", not "wrong".
"""
import argparse, glob, json, sys

ap = argparse.ArgumentParser()
ap.add_argument("set"); ap.add_argument("--ids", default=""); ap.add_argument("--quiet", action="store_true")
ap.add_argument("--json", default=""); ap.add_argument("--listener", default="xlsr_espeak")
a = ap.parse_args()

MARK = {"َ": "a", "ُ": "u", "ِ": "i", "ْ": "o", "ً": "an", "ٌ": "un", "ٍ": "in", "ۡ": "o"}
SHADDA = "ّ"
CONS = {"ب": "b", "ت": "t", "ث": "θ", "ج": "dʒ", "ح": "ħ", "خ": "x", "د": "d", "ذ": "ð", "ر": "r", "ز": "z", "س": "s", "ش": "ʃ",
        "ص": "sˤ", "ض": "dˤ", "ط": "tˤ", "ظ": "ðˤ", "ع": "ʕ", "غ": "ɣ", "ف": "f", "ق": "q", "ك": "k", "ل": "l", "م": "m", "ن": "n",
        "ه": "h", "و": "w", "ي": "j", "ء": "ʔ", "أ": "ʔ", "إ": "ʔ", "ؤ": "ʔ", "ئ": "ʔ", "ة": "t"}
SUN = set("تثدذرزسشصضطظلن")


def units(text):
    words, cur = [], []
    for ch in text:
        if ch in MARK:
            if cur: cur[-1][2] = MARK[ch]
        elif ch == SHADDA:
            if cur: cur[-1][1] = True
        elif "ء" <= ch <= "غ" or "ف" <= ch <= "ي" or ch == "ٱ":
            cur.append([ch, False, None])
        elif ch == "ٰ":
            if cur: cur.append(["ا", False, None])          # dagger alif: a long a
        elif ch in "ـٕٓٔ‌‍‎‏" or "ۖ" <= ch <= "ۭ":
            pass
        else:
            if cur: words.append(cur); cur = []
    if cur: words.append(cur)
    return words


def wasl_after_prefix(w):
    """و ف ب ك ل + alif that is not a long vowel: the article (وَالْ…, بِالصَّ…) or a verb's joining alif (فَانْفَرَجَتْ, فَاعْبُدْ)"""
    if len(w) < 3 or w[0][0] not in "وفبكل" or w[1][0] not in "اٱ" or w[0][1]:
        return False
    c = w[2]
    if c[2] == "o":
        return True
    return c[0] == "ل" and c[2] is None and not c[1] and len(w) > 3 and w[3][1]


LONG_A_WORDS = {"هذا": 1, "هذه": 1, "ذلك": 1, "لكن": 1, "هؤلاء": 1, "أولئك": 0, "هذان": 1, "الله": None, "اللهم": None}


def g2p(words):
    """-> [{"p": phone, "k": "C"|"V", "w": word index, "opt": bool, "long": bool, "gem": bool}]"""
    out = []
    for wi, w in enumerate(words):
        bare = "".join(u[0] for u in w)
        marked = any(u[2] is not None or u[1] for u in w)
        n, i = len(w), 0
        while i < n:
            ch, sh, v = w[i]
            nxt = w[i + 1] if i + 1 < n else None
            last = i == n - 1 or (i == n - 2 and w[n - 1][0] == "ا" and w[n - 1][2] is None and v in ("an",))
            # ---- plain alif
            if ch in "اٱ":
                if i == 0:
                    # hamzat wasl: its vowel is only said at the start of speech
                    if nxt and nxt[0] == "ل" and i + 2 < n and nxt[2] in (None, "o") and not (bare.startswith("الله") or bare.startswith("اللهم")):
                        out.append({"p": "a", "k": "V", "w": wi, "opt": True})
                        if nxt[2] is None and w[i + 2][1] and w[i + 2][0] in SUN:
                            i += 2; continue                      # sun letter: the lam is not said
                        out.append({"p": "l", "k": "C", "w": wi}); i += 2; continue
                    if bare.startswith("الله"):
                        out.append({"p": "a", "k": "V", "w": wi, "opt": True}); i += 1; continue
                    out.append({"p": v if v in ("a", "i", "u") else "i", "k": "V", "w": wi, "opt": True, "any": v is None}); i += 1; continue
                if i == 1 and wasl_after_prefix(w):
                    if nxt and nxt[0] == "ل" and nxt[2] is None and i + 2 < n and w[i + 2][1] and w[i + 2][0] in SUN:
                        i += 2; continue                          # prefix + sun-letter article: neither alif nor lam is said
                    i += 1; continue
                # alif inside a word: lengthens the fatha before it (already written as long below), or tanwin seat
                i += 1; continue
            if ch == "آ":
                out.append({"p": "ʔ", "k": "C", "w": wi, "soft": True}); out.append({"p": "a", "k": "V", "w": wi, "long": True}); i += 1; continue
            if ch == "ى":
                i += 1; continue                                    # alif maqsura: lengthens the fatha before it
            # ---- long vowels written with waw / ya
            prev_v = w[i - 1][2] if i > 0 else None
            if ch == "و" and not sh and v in (None, "o") and prev_v == "u":
                i += 1; continue
            if ch == "ي" and not sh and v in (None, "o") and prev_v == "i":
                i += 1; continue
            # ---- consonant
            p = CONS.get(ch)
            if p is None:
                i += 1; continue
            if ch == "ل" and v is None and not sh and nxt is not None and nxt[0] == "ل" and nxt[1]:
                i += 1; continue                                    # the first lam of «الله / لله»: one doubled lam is said
            if ch == "ة" and (v is None or last):
                c = {"p": "t", "k": "C", "w": wi, "opt": True}       # ta marbuta: t when joined, h or nothing at a pause
            else:
                c = {"p": p, "k": "C", "w": wi, "gem": sh, "soft": p in ("ʔ", "h", "ʕ")}
            out.append(c)
            if not marked:
                i += 1; continue
            # ---- its vowel
            if v in ("a", "i", "u", "an", "in", "un"):
                q = v[0]
                long = False
                if nxt is not None:
                    n2 = nxt
                    if q == "a" and n2[0] in "اى" and n2[2] is None and not n2[1] and v == "a" and not (i == 0 and wasl_after_prefix(w)): long = True
                    if q == "a" and ch == "ل" and sh and n2[0] == "ه" and bare.replace("ا", "").endswith(("لله", "للهم")): long = True
                    if q == "u" and n2[0] == "و" and n2[2] in (None, "o") and not n2[1]: long = True
                    if q == "i" and n2[0] == "ي" and n2[2] in (None, "o") and not n2[1]: long = True
                out.append({"p": q, "k": "V", "w": wi, "long": long, "opt": last and not long, "end": last})
                if len(v) == 2:
                    out.append({"p": "n", "k": "C", "w": wi, "opt": True})
            i += 1
        # words with a long a that is not written (هذا، ذلك، الله …)
    return out


VCLASS = {}
for s in "a aː æ æː ɐ ɑ ɑː ʌ ä".split(): VCLASS[s] = "a"
for s in "i iː ɪ ɨ y".split(): VCLASS[s] = "i"
for s in "u uː ʊ ɯ".split(): VCLASS[s] = "u"
for s in "e eː ɛ ɛː".split(): VCLASS[s] = "e"
for s in "o oː ɔ ɔː".split(): VCLASS[s] = "o"
for s in "ə ɚ ɜ ɜː ᵻ ɵ".split(): VCLASS[s] = "ə"
DIPH = {"aɪ": ["a", "j"], "aʊ": ["a", "w"], "eɪ": ["e", "j"], "oʊ": ["o", "w"], "ɔɪ": ["o", "j"], "əʊ": ["o", "w"], "aɪə": ["a", "j", "ə"],
        "iə": ["i", "ə"], "eə": ["e", "ə"], "ʊə": ["u", "ə"]}
OKV = {"a": {"a", "e", "ə", "o"}, "i": {"i", "e", "ə"}, "u": {"u", "o", "ə"}}
NEAR = [set("b p".split()), set("t tˤ t̪ tʰ θ".split()), set("d dˤ d̪ ð ðˤ z v".split()), set("s sˤ z θ ʃ".split()), set("dʒ ʒ ɡ j".split()),
        set("ħ h x χ".split()), set("ʕ ʔ ɣ".split()), set("ɣ ʁ ɡ q r".split()), set("q k ɡ ʔ".split()), set("r ɹ ɾ l".split()),
        set("l ɫ ɭ".split()), set("n ŋ m ɲ".split()), set("f v".split()), set("w v ʋ".split()), set("j ʝ".split()), set("ʃ tʃ ɕ".split())]


def ccost(e, h):
    if e == h or e.replace("ˤ", "") == h.replace("ˤ", ""):
        return 0.0
    return 0.35 if any(e in s and h in s for s in NEAR) else 1.0


def heard_seq(tokens):
    seq = []
    for t in tokens:
        for p in DIPH.get(t, [t]):
            k = "V" if p in VCLASS else "C"
            if k == "C" and seq and seq[-1]["k"] == "C" and seq[-1]["p"] == p:
                seq[-1]["gem"] = True; continue
            seq.append({"p": p, "k": k})
    return seq


def cost(e, h):
    if e["k"] != h["k"]:
        # a glide heard as a vowel or the other way (w ~ u, j ~ i) is a small matter
        pair = {e["p"], VCLASS.get(h["p"], h["p"])} if h["k"] == "V" else {VCLASS.get(e["p"], e["p"]), h["p"]}
        return 0.6 if pair in ({"w", "u"}, {"j", "i"}, {"w", "o"}, {"j", "e"}) else 1.6
    if e["k"] == "V":
        return 0.0 if VCLASS[h["p"]] in OKV[e["p"]] else 0.7
    return ccost(e["p"], h["p"])


def align(E, H):
    n, m = len(E), len(H)
    INF = 1e9
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] >= INF: continue
            if i < n:
                e = E[i]
                d = 0.15 if e.get("opt") else 0.45 if e.get("soft") else 0.8 if e["k"] == "V" else 1.0
                if D[i][j] + d < D[i + 1][j]: D[i + 1][j], B[i + 1][j] = D[i][j] + d, "d"
            if j < m:
                h = H[j]
                d = 0.5 if h["p"] in ("ʔ", "h", "ə") else 0.9
                if D[i][j] + d < D[i][j + 1]: D[i][j + 1], B[i][j + 1] = D[i][j] + d, "i"
            if i < n and j < m:
                c = cost(E[i], H[j])
                if D[i][j] + c < D[i + 1][j + 1]: D[i + 1][j + 1], B[i + 1][j + 1] = D[i][j] + c, "m"
    pairs, i, j = [], n, m
    while i > 0 or j > 0:
        b = B[i][j]
        if b == "m": pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif b == "d": pairs.append((i - 1, None)); i -= 1
        else: pairs.append((None, j - 1)); j -= 1
    return pairs[::-1], D[n][m]


refs = json.load(open(f"{a.set}/refs.json", encoding="utf-8"))
heard, detail = {}, {}
for p in sorted(glob.glob(f"{a.set}/heard/*.json")):
    d = json.load(open(p, encoding="utf-8"))
    if a.listener in d.get("heard", {}):
        heard = d["heard"][a.listener]; detail = d.get("notes", {}).get(a.listener + "_detail", {})
if not heard:
    sys.exit(f"no listener {a.listener} in {a.set}/heard")
want = set(a.ids.split(",")) if a.ids else None
summary = []
for r in refs:
    if want and r["id"] not in want:
        continue
    W = units(r["ref"])
    E = g2p(W)
    toks = heard.get(r["id"], "").split()
    H = heard_seq(toks)
    pairs, total = align(E, H)
    flags = {}
    for ei, hj in pairs:
        if ei is None:
            continue
        e = E[ei]
        wtxt = e["w"]
        marked = any(u[2] is not None or u[1] for u in W[e["w"]])
        if not marked:
            continue
        if hj is None:
            if e["k"] == "V" and not e.get("opt"):
                flags.setdefault(wtxt, []).append(("vowel", f"{e['p']}{'ː' if e.get('long') else ''} not heard"))
            elif e["k"] == "C" and not e.get("opt") and not e.get("soft"):
                flags.setdefault(wtxt, []).append(("cons", f"{e['p']} not heard"))
            continue
        h = H[hj]
        if e["k"] == "V" and h["k"] == "V":
            if VCLASS[h["p"]] not in OKV[e["p"]]:
                flags.setdefault(wtxt, []).append(("VOWEL" if not e.get("end") else "ending", f"{e['p']}{'ː' if e.get('long') else ''} heard as {h['p']}"))
        elif e["k"] == "C" and h["k"] == "C":
            c = ccost(e["p"], h["p"])
            if c >= 1.0:
                flags.setdefault(wtxt, []).append(("CONS", f"{e['p']} heard as {h['p']}"))
        else:
            flags.setdefault(wtxt, []).append(("VOWEL" if e["k"] == "V" and not e.get("end") else "cons" if e["k"] == "C" else "ending", f"{e['p']} heard as {h['p']}"))
    strong = {w: f for w, f in flags.items() if any(x[0] in ("VOWEL", "CONS") for x in f)}
    verdict = "PASS" if not strong else "CHECK"
    summary.append({"id": r["id"], "verdict": verdict, "control": r.get("control", False), "cost": round(total, 2),
                    "flags": [{"word": "".join(u[0] for u in W[w]), "n": w, "what": f} for w, f in flags.items()]})
    if a.quiet and verdict == "PASS":
        continue
    exp = " ".join((("(" if e.get("opt") else "") + e["p"] + ("ː" if e.get("long") else "") + (")" if e.get("opt") else "")) for e in E)
    print(f"\n{r['id']}  {verdict}{'  (control)' if r.get('control') else ''}  cost {total:.1f}")
    print("  ref     :", r["ref"])
    print("  expected:", exp)
    print("  heard   :", " ".join(toks))
    for w, f in flags.items():
        word = "".join(u[0] for u in W[w])
        print(f"   {'!!' if w in strong else ' .'} {word}: " + "; ".join(f"{k}: {t}" for k, t in f))
real = [s for s in summary if not s["control"]]
print(f"\n{sum(s['verdict'] == 'PASS' for s in real)} of {len(real)} lines with no strong flag; controls flagged: "
      f"{sum(s['verdict'] != 'PASS' for s in summary if s['control'])} of {sum(1 for s in summary if s['control'])}")
if a.json:
    json.dump(summary, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
