"""Yallah Say, lesson script (v2 format, 75-95 s): hook, five phrases with time to think, quiz, hard word in a sentence, end.
One lesson in every dialect.

usage: python3 gen2.py <lesson> <locale> <page_dir> <lines.txt>     script.js for the page + the lesson's own voice lines
       python3 gen2.py --groups <lesson> <locale>                   the lesson's voice lines as JSON, by where they are recorded

The lesson is yallah/lessons/<lesson>.json (YS_LESSONS points somewhere else): the hard word, the four English phrases
both dialects share, and for each dialect the hook, the five phrases, the fifth English phrase and the home sentence.

Where a line is recorded (so credits are spent once):
  own         this lesson, this dialect: the teacher's lines and the pupils' lines that differ between the dialects
  kids        this lesson, both dialects: the pupils' English lines that are word for word the same in both
  common      every lesson of this dialect: the teacher's lines that never change ("And now, today's hard word!")
  kidscommon  every lesson, both dialects: "See you next time!" and "Bye!"
A lesson with "own_lines": true keeps everything in its own file, spare takes included (lesson 01 was recorded so).
Spare takes (all the word's parts in one take, a second spelling of the home sentence) are only written when the
lesson says "spare": true."""
import json, os, sys

LESSONS = os.environ.get("YS_LESSONS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lessons")
# what never changes from one episode to the next, in each dialect
LOCALES = {
    "ma": {
        "L": {"lang": "Darija", "TAB": "DARIJA", "think": "شنو هي بالإنجليزية؟", "quizAr": "نعاودو!", "quizSub": "N3awdou!  ·  Quick quiz", "hardAr": "الكلمة الصعيبة", "turnAr": "دورك! قولها بصوت عالي",
              "endQ": "عجبك الدرس؟", "endWord": "الكلمة الصعيبة ديال اليوم", "cta": "كتبها فالتعليقات!", "ctaEn": "Write the hard word in the comments!", "follow": "تابعنا", "sub": "باش تتعلم كل نهار", "handle": "@YallahSayMa"},
        "kids": [("Adam", "boy"), ("Lina", "girl"), ("Yassine", "boy2"), ("Imane", "girl2"), ("Mehdi", "boy3"), ("Kenza", "girl3")],
        "quiz": ("N3awdou!", "نعاودو!", "Quick quiz!"),
        "w0": ("Wdaba, lkelma s3iba dyal lyoum!", "ودابا، الكلمة الصعيبة ديال اليوم!", "And now, today's hard word!"),
        "w2": ("Chwiya b-chwiya.", "شوية بشوية.", "Little by little."), "w3": ("Daba b-zzerba!", "دابا بالزربة!", "Now faster!"),
        "w4": ("Daba kamla!", "دابا كاملة!", "Now the whole word!"), "v0": ("Wdaba f-jumla!", "ودابا فجملة!", "And now in a sentence!"),
        "o1": "عجبك الدرس؟ كتب الكلمة فالتعليقات! وباش تشوف فيديوهات كثر، تابعنا هنا وفاليوتيوب!",
    },
    "pa": {
        "L": {"lang": "Palestinian", "TAB": "PALESTINIAN", "think": "شو يعني بالإنجليزي؟", "quizAr": "تعالوا نعيد!", "quizSub": "Ta3alu n3id!  ·  Quick quiz", "hardAr": "كلمة اليوم الصعبة", "turnAr": "دورك! احكيها بصوت عالي",
              "endQ": "عجبك الدرس؟", "endWord": "كلمة اليوم الصعبة", "cta": "اكتبها بالتعليقات!", "ctaEn": "Write the hard word in the comments!", "follow": "تابعنا", "sub": "عشان تتعلم كل يوم", "handle": "@YallahSayPa"},
        "kids": [("Adam", "boy"), ("Lina", "girl"), ("Omar", "boy2"), ("Yara", "girl2"), ("Kareem", "boy3"), ("Tala", "girl3")],
        "quiz": ("Ta3alu n3id!", "تعالوا نعيد!", "Quick quiz!"),
        "w0": ("Hassa, kilmet el-yom es-sa3beh!", "هسا، كلمة اليوم الصعبة!", "And now, today's hard word!"),
        "w2": ("Shwayy shwayy.", "شوي شوي.", "Little by little."), "w3": ("Hassa b-sur3a!", "هسا بسرعة!", "Now faster!"),
        "w4": ("Hassa el-kilmeh kamleh!", "هسا الكلمة كاملة!", "Now the whole word!"), "v0": ("W-hassa b-jumleh!", "وهسا بجملة!", "And now in a sentence!"),
        "o1": "عجبك الدرس؟ اكتب الكلمة بالتعليقات! ولفيديوهات أكثر، تابعنا هون وعلى اليوتيوب!",
        "tts": {"مبروك": "مَبْروك"},      # vowel marks where this voice was heard wrong (the page shows the plain spelling)
    },
}

FIXED_T = ("r0", "w0", "w2", "w3", "w4", "v0", "o1")       # the teacher's lines that never change
FIXED_K = ("o2", "o3")                                    # the pupils' goodbye
SPARE = ("sT", "sA", "sL", "v1b")


# Dialect check (Dec 24 2026), for lessons 100 and later. The words a viewer READS in one dialect (board, mean, title) may
# not be the other dialect's words. Lesson 99 showed "ممكن تحكي أبطأ؟" in big letters on the Morocco card, under the word
# DARIJA: the phrase had been copied from the Palestinian side (lessons 95 to 97 had the same drift). The voiced lines
# (hook, cues) were right every time, so the hook of a lesson shows which words its dialect uses.
# Each entry: a word that gives the wrong dialect away -> what this dialect says instead.
NOT_DARIJA = {"هل": "واش", "تحكي": "تهضر (speak) or تقول (tell)","احكي": "هضر", "بتحكي": "كتهضر", "أبطأ": "بشوية", "ابطأ": "بشوية", "بدي": "بغيت", "بدك": "بغيتي",
              "وين": "فين", "سمحت": "عافاك (not لو سمحت)", "هلأ": "دابا", "كتير": "بزاف", "منيح": "مزيان", "ليش": "علاش", "قديش": "شحال / بشحال",
              "إيصال": "الوصل", "أدفع": "نخلص", "ادفع": "نخلص"}
NOT_PALESTINIAN = {"هل": "(leave it out)", "عافاك": "لو سمحت", "فين": "وين", "كيفاش": "كيف", "بغيت": "بدي", "بغيتي": "بدك", "دابا": "هلأ", "واش": "(leave it out)", "بزاف": "كتير",
                   "ديال": "تبع", "شحال": "قديش", "بشحال": "قديش", "تهضر": "تحكي", "هضر": "احكي", "بشوية": "شوي شوي"}


def _words(text):          # Arabic text as plain words: no tashkeel, no tatweel, no punctuation
    text = "".join(c for c in text if not ("\u064b" <= c <= "\u0652" or c in "\u0670\u0640"))
    return "".join(c if c.isalnum() else " " for c in text).split()


def dialect_problems(EP):
    """What is wrong with the words on screen, as a list of sentences (empty = fine)."""
    out = []
    for loc, banned, name in (("ma", NOT_DARIJA, "Darija"), ("pa", NOT_PALESTINIAN, "Palestinian")):
        X = EP.get(loc) or {}
        for field in ("board", "mean", "title", "ask"):
            v = X.get(field)
            text = v[0] if isinstance(v, list) and v else v if isinstance(v, str) else ""
            out += [f'{loc}.{field}: "{w}" is not {name}. Use: {banned[w]}' for w in _words(text) if w in banned]
    m, p = (EP.get("ma") or {}).get("board"), (EP.get("pa") or {}).get("board")
    if (isinstance(m, list) and isinstance(p, list) and m and p and len(_words(m[0])) > 1 and _words(m[0]) == _words(p[0])
            and not EP.get("same_board")):
        out.append("ma.board and pa.board are the same words, so one was copied from the other. Write each in its own dialect. "
                   "Only when Moroccans and Palestinians really say it with the very same words (like صباح الخير), "
                   'add  "same_board": "<why>"  to the lesson file.')
    return out


def tashkeel_problems(EP):
    """The Arabic lines the VOICE reads (hook, the five cues, the goodbye) with no tashkeel mark at all (Ahmad's rule,
    Dec 20 2026: mark every word a voice can read two ways). Lessons 91 to 99 had 2 such lines in 126."""
    out = []
    for loc in ("ma", "pa"):
        X = EP.get(loc) or {}
        said = [("hook", h[1]) for h in X.get("hook") or [] if isinstance(h, list) and len(h) > 1]
        said += [(f"ph[{i}]", c[1]) for i, c in enumerate(X.get("ph") or []) if isinstance(c, list) and len(c) > 1]
        said += [("o1", X["o1"])] if isinstance(X.get("o1"), str) else []
        for field, text in said:
            letters = any("\u0621" <= c <= "\u064a" for c in text)
            marks = any("\u064b" <= c <= "\u0652" or c == "\u0670" for c in text)
            if letters and not marks:
                out.append(f'{loc}.{field}: "{text}" has no tashkeel. Mark the words the voice can read two ways (المَخْرَج, not المخرج).')
    return out


def _english(text):      # an English sentence as plain words, without "please": "Can I pay by card, please?" = "can i pay by card"
    text = "".join(c if c.isalnum() else " " for c in text.lower())
    return " ".join(w for w in text.split() if w != "please")


def repeat_problems(EP, ep):
    """A phrase or a reply that an earlier situation lesson (from 91 on) already has (playbook rule 9, "never a phrase twice").
    Lessons 103 to 105 all answered "Right over there.", and 103 was lesson 95's phrase again.  A list of sentences (empty = fine)."""
    out = []
    word, reply = _english(EP["word"]["full"]), _english(EP["en"][4][0])
    for n in range(91, int(ep)):
        try:
            old = json.load(open(os.path.join(LESSONS, f"{n}.json"), encoding="utf-8"))
        except FileNotFoundError:
            continue
        if old.get("kind") != "situation":
            continue
        if _english(old["word"]["full"]) == word:
            out.append(f'word.full: "{EP["word"]["full"]}" is the phrase of lesson {n}. Take the next phrase of the PHRASE BANK (playbook section 5).')
        if _english(old["en"][4][0]) == reply:
            out.append(f'en[4]: the reply "{EP["en"][4][0]}" is the reply of lesson {n}. Write the reply a real person gives to THIS phrase.')
    return out


def lesson(ep):
    EP = json.load(open(os.path.join(LESSONS, ep + ".json"), encoding="utf-8"))
    if str(ep).isdigit() and int(ep) >= 100:
        bad, bare = dialect_problems(EP), tashkeel_problems(EP)
        msg = []
        if int(ep) >= FIRST_SEND and EP.get("kind") == "situation":
            again = repeat_problems(EP, ep)
            if again:
                msg.append(f"REPEAT CHECK FAILED, lesson {ep}:\n  " + "\n  ".join(again) + f"\nChange yallah/lessons/{ep}.json, then run this step again. "
                           "Nothing has been recorded yet.")
        if bad:
            msg.append(f"DIALECT CHECK FAILED, lesson {ep}:\n  " + "\n  ".join(bad) + f"\nChange these words in yallah/lessons/{ep}.json "
                       "(board, mean and title are what the viewer reads; the lesson's own hook line shows the dialect's words), then run this step again.")
        if bare:
            msg.append(f"TASHKEEL CHECK FAILED, lesson {ep}:\n  " + "\n  ".join(bare) + f"\nAdd the marks in yallah/lessons/{ep}.json, then run this step again. "
                       "Nothing has been recorded yet.")
        if msg:
            sys.exit("\n".join(msg))
    return EP


def sayer(LC):          # what the teacher's voice reads: no quote marks, and this dialect's spelling fixes
    def say(s):
        s = s.replace("«", "").replace("»", "")
        for a, b in LC.get("tts", {}).items():
            s = s.replace(a, b)
        return s
    return say


def common(loc):
    """The teacher's fixed lines in one dialect, as they are recorded once."""
    LC = LOCALES[loc]
    say = sayer(LC)
    return [("T", "r0", say(LC["quiz"][1]))] + [("T", k, say(LC[k][1])) for k in ("w0", "w2", "w3", "w4", "v0")] + [("T", "o1", say(LC["o1"]))]


KIDSCOMMON = [("L", "o2", "See you next time!"), ("A", "o3", "Bye!")]


SIT = {     # what a situation lesson (test 5, Dec 13 2026) says on its end card, in each dialect; "ask" is the question on the quiz opening
    "ma": {"endWord": "جملة اليوم", "cta": "كتبها فالتعليقات!", "endQ": "عجباتك؟", "ask": "كيفاش تقول بالإنجليزية؟"},
    "pa": {"endWord": "جملة اليوم", "cta": "اكتبها بالتعليقات!", "endQ": "عجبتك؟", "ask": "كيف بتحكي بالإنجليزي؟"},
}

# The send line (Dec 27 2026, from lesson 109): the closing card names who to send the lesson to, in place of the comment call.
# Sends are what carry a reel past its first audience, and our phrase lessons are the ones people send most.
SEND = {
    "ma": {"send": "صيفطها لصاحبك!", "sendSub": "اللي كيتعلم الإنجليزية"},
    "pa": {"send": "ابعتها لصاحبك!", "sendSub": "اللي بيتعلّم إنجليزي"},
}
FIRST_SEND = 109
FIRST_QUIZ = 109      # test 11 was read Dec 27: the quiz opening held more viewers on both channels, so every lesson opens so from here


def opening(EP, ep, loc):
    """How a situation lesson opens (test 11, Dec 23 2026; read Dec 27: the quiz wins).  "quiz": the first seconds ask before they
    tell: a big card with the phrase in the dialect, the question, the English as blank boxes and a 3-2-1 count; the English appears
    when the hook's sentence ends, with a ding.  "board": the English is on the board from the first frame (the look until Dec 23).
    The lesson file may say "open"; without it every lesson from FIRST_QUIZ on opens as a quiz, and the lessons before it render as
    they were made (odd numbers as a quiz, even numbers with the board).  A lesson whose board has no English line cannot open
    as a quiz."""
    n = int(ep) if str(ep).isdigit() else None
    o = EP.get("open") or ("quiz" if n is not None and (n >= FIRST_QUIZ or n % 2 == 1) else "board")
    assert o in ("quiz", "board"), o
    return o if any(c.isascii() and c.isalpha() for c in EP[loc]["board"][1]) else "board"


def build_situation(EP, loc, ep=""):
    """A situation lesson (25-35 s): one English phrase for one everyday moment.
    hook (the situation as a question, in the dialect) -> five turns, each the teacher's cue in the dialect, then a pupil:
    the phrase said slowly, at speed, at speed again, the casual way, and the reply you will hear -> end card.
    The lesson file: "kind": "situation", "word" (the phrase: full, parts, say, tts, mean; parts are drawn on the end card),
    "en": the five pupils' turns [english, who, sticker, {"tts": what the voice reads, if not the english}],
    and per dialect: hook, board, ph (the teacher's five cues [dz, ar]), mean (the phrase in the dialect), o1 (the goodbye)."""
    LC, X = LOCALES[loc], EP[loc]
    W = EP["word"]
    WORD = {"full": W["full"], "parts": W["parts"], "say": W.get("say", W["parts"]), "tts": W.get("tts", W["parts"]), "ah": X.get("ah", [""] * len(W["parts"])), "joint": " ",
            "sent": {"en": W["full"], "hot": [], "dz": X["mean"], "ar": X["mean"]}}
    L = dict(LC["L"], **SIT[loc], meanAr="المعنى: " + X["mean"], endEq=X["mean"], ctaEn="Write the phrase in the comments!")
    if X.get("endQ"):           # a numbered series puts the next number on the end card (Dec 21 2026)
        L["endQ"] = X["endQ"]
    if X.get("ask"):            # the red question of the quiz card, when the lesson has its own (a trap lesson names the mistake)
        L["ask"] = X["ask"]
    if str(ep).isdigit() and int(ep) >= FIRST_SEND:      # older lessons render as they were made
        L.update(SEND[loc])
    PH = [(dz, ar, en, who, icon, {k: v for k, v in fl.items() if k != "tts"}) for (dz, ar), (en, who, icon, fl) in zip(X["ph"], EP["en"])]
    SAY = [fl.get("tts", en) for (en, who, icon, fl) in EP["en"]]
    assert len(PH) == 5 and len(SAY) == 5
    B, LINES = [], []
    add = lambda **k: B.append(k)
    say = sayer(LC)
    line = lambda sp, tid, text: LINES.append((sp, tid, say(text) if sp == "T" else text))
    OPEN = opening(EP, ep, loc)
    for n, (dz, ar, gl) in enumerate(X["hook"]):
        ding = {"fx": "ding"} if OPEN == "quiz" and n == len(X["hook"]) - 1 else {}       # the sound of the answer appearing
        add(id=f"h{n + 1}", sp="T", shot="T", p=-1, dz=dz, ar=ar, gl=gl, board=X["board"], pre=0.25 if n == 0 else 0.3, **ding); line("T", f"h{n + 1}", say(ar))
    for i, (dz, ar, en, who, icon, fl) in enumerate(PH):
        n = i + 1
        add(id=f"p{n:02d}t", sp="T", shot="T", p=i, dz=dz, ar=ar, pre=0.3)
        add(id=f"p{n:02d}k", sp=who, shot="K", p=i, en=en, fx="ding", pre=0.3, lead=0.22, post=0.5 if n == 5 else 0.25)
        line("T", f"p{n:02d}t", ar); line(who, f"p{n:02d}k", SAY[i])
    O1 = X["o1"]
    add(id="o1", sp="T", shot="C", ar=O1, pre=0.4, fx="whoosh"); line("T", "o1", O1)
    add(id="o2", sp="L", shot="C", en="See you next time!", pre=0.3); line("L", "o2", "See you next time!")
    add(id="o3", sp="A", shot="C", en="Bye!", pre=0.2, post=0.9); line("A", "o3", "Bye!")
    for b in B:
        if b.get("dz"):
            assert len(b["dz"].split(" ")) == len(b["ar"].split(" ")), b["id"]
    for b, t in zip([b for b in B if b["shot"] == "K"], SAY):        # the voice may read the phrase slowly ("Can I... have")
        assert len(b["en"].split(" ")) == len(t.split(" ")), (b["id"], "the words shown and the words read must match one to one")
    ids = [l[1] for l in LINES]; assert len(ids) == len(set(ids)), ids
    kids = [{"name": n, "look": k} for n, k in LC["kids"]]
    return {"EP": EP, "X": X, "L": L, "WORD": WORD, "PH": PH, "B": B, "LINES": LINES, "kids": kids, "open": OPEN}


def build(ep, loc):
    """Everything one lesson needs in one dialect: what the page draws and every voice line, in order."""
    EP = lesson(ep)
    if EP.get("kind") == "situation":
        return build_situation(EP, loc, ep)
    LC, X = LOCALES[loc], EP[loc]
    WORD = dict({k: EP["word"][k] for k in ("full", "parts", "say", "tts", "slow", "teacher_says", "teacher_slow") if k in EP["word"]}, ah=X["ah"], sent={k: X["sent"][k] for k in ("en", "hot", "dz", "ar")})
    mean, tr = X.get("mean") or EP["word"]["mean"], EP["word"]["ar"]          # what the word means (a dialect may have its own word for it), and how it sounds in Arabic letters
    L = dict(LC["L"], meanAr="المعنى: " + mean, endEq=tr[loc] + " = " + mean.rstrip("!"))
    if X.get("sub"):
        L["sub"] = X["sub"]
    O1 = X.get("o1") or LC["o1"]
    PH = [(dz, ar, en, who, icon, fl) for (dz, ar), (en, who, icon, fl) in zip(X["ph"], EP["en"] + [X["ph5"]])]
    assert len(PH) == 5
    B, LINES = [], []
    add = lambda **k: B.append(k)
    say = sayer(LC)
    line = lambda sp, tid, text: LINES.append((sp, tid, say(text) if sp == "T" else text))
    SY = []
    for i, s in enumerate(WORD["tts"]):       # one name per part of the word; a part that comes twice gets its place added
        k = s.lower()
        SY.append(k + str(i) if k in SY else k)

    for n, (dz, ar, gl) in enumerate(X["hook"]):     # the hook: a question, and a promise for the end
        add(id=f"h{n + 1}", sp="T", shot="T", p=-1, dz=dz, ar=ar, gl=gl, board=X["board"], pre=0.25 if n == 0 else 0.3); line("T", f"h{n + 1}", say(ar))
    for i, (dz, ar, en, who, icon, fl) in enumerate(PH):
        n = i + 1
        add(id=f"p{n:02d}t", sp="T", shot="T", p=i, dz=dz, ar=ar, pre=0.4)
        add(id=f"p{n:02d}k", sp=who, shot="K", p=i, en=en, fx="ding", pre=1.12, lead=1.0, post=0.7)     # the pupil thinks for a second first
        line("T", f"p{n:02d}t", ar); line(who, f"p{n:02d}k", en)
    # quiz: the five answers again, each hidden until it is heard
    qd, qa, qg = LC["quiz"]
    add(id="rb0", shot="R", round=0, sil=0.7, fx="jingle", pre=0.25)
    add(id="rc0", clip="r0", sp="T", shot="R", round=0, dz=qd, ar=qa, gl=qg, pre=0.05); line("T", "r0", qa)
    for k in range(5):
        add(id=f"rc0_{k}", clip=f"p{k + 1:02d}k", sp=PH[k][3], shot="R", round=0, row=k, p=k, en=PH[k][2], fx="ding2", pre=0.8, post=0.45 if k == 4 else 0.12)
    # the hard word
    T3 = lambda key: dict(dz=LC[key][0], ar=LC[key][1], gl=LC[key][2])
    add(id="hb", shot="H", sil=0.7, fx="drum", pre=0.2)
    add(id="w0", sp="T", shot="H", pre=0.1, **T3("w0")); line("T", "w0", LC["w0"][1])
    add(id="tw", sp="T", shot="H", en=WORD["full"] + ".", pre=0.4); line("T", "tw", WORD.get("teacher_says", WORD["full"]) + ".")
    add(id="w2", sp="T", shot="H", pre=0.4, **T3("w2")); line("T", "w2", LC["w2"][1])
    for i, s in enumerate(SY):       # slowly: the teacher, then the class
        add(id=f"s{i}t", clip=f"T_{s}", sp="T", shot="H", syl=i, pre=0.32)
        add(id=f"s{i}a", clip=f"A_{s}", cho=f"L_{s}", sp="AL", shot="H", syl=i, pre=0.14)
    add(id="w3", sp="T", shot="H", pre=0.4, **T3("w3")); line("T", "w3", LC["w3"][1])
    for i, s in enumerate(SY):       # faster: the class says the parts in a row
        add(id=f"f{i}k", clip=f"A_{s}", cho=f"L_{s}", sp="AL", shot="H", syl=i, fast=1, pre=0.34 if i == 0 else 0.03)
    add(id="w4", sp="T", shot="H", pre=0.42, **T3("w4")); line("T", "w4", LC["w4"][1])
    add(id="w5", sp="A", shot="H", en=WORD["full"] + "!", st="ok", pre=0.4, fx="ding"); line("A", "w5", WORD["full"] + "!")
    add(id="w6", sp="T", shot="H", en="Good job! " + WORD["full"] + "!", pre=0.5, post=0.2); line("T", "w6", "Good job! " + WORD.get("teacher_says", WORD["full"]) + "!")
    # the word in a sentence close to home, what it means, then the viewer's turn
    S = X["sent"]
    add(id="v0", sp="T", shot="H", pre=0.4, **T3("v0")); line("T", "v0", LC["v0"][1])
    add(id="v1", sp="L", shot="H", en=S["en"], hot=S["hot"], pre=0.4); line("L", "v1", S["en"])
    if S.get("alt"):
        line("L", "v1b", S["alt"])           # a spare take with the local word spelled the way it sounds
    add(id="v2", sp="T", shot="H", dz=S["dz"], ar=S["ar"], pre=0.45); line("T", "v2", S["ar"])
    add(id="v3", shot="H", sil=2.1, en=S["en"], hot=S["hot"], fx="ticks", pre=0.3)
    add(id="v4", clip="w5", cho="Lw", sp="AL", shot="H", en=WORD["full"] + "!", fx="tada0", pre=0.25, post=0.8); line("L", "Lw", WORD["full"] + "!")
    add(id="o1", sp="T", shot="C", ar=O1, pre=0.5, fx="whoosh"); line("T", "o1", O1)
    add(id="o2", sp="L", shot="C", en="See you next time!", pre=0.4); line("L", "o2", "See you next time!")
    add(id="o3", sp="A", shot="C", en="Bye!", pre=0.25, post=1.1); line("A", "o3", "Bye!")
    if EP.get("slow_take"):          # each voice says the word slowly in one take; make.py cuts it at the pauses into the parts
        for sp in "TAL":             # (parts recorded one by one came out wrong: "Thur" was read as "Thursday", Nov 23)
            line(sp, f"{sp}sl", X["teacher_slow"] if sp == "T" and X.get("teacher_slow") else slow_text(WORD))
    else:
        for sp in "TAL":                 # the parts of the word, one take each, and one spare take with all of them
            for s, w in zip(SY, WORD["tts"]):
                line(sp, f"{sp}_{s}", w + ".")
            line(sp, f"s{sp}", " [long pause] ".join(w + "." for w in WORD["tts"]))
    for b in B:
        if b.get("dz"):
            assert len(b["dz"].split(" ")) == len(b["ar"].split(" ")), b["id"]
    ids = [l[1] for l in LINES]; assert len(ids) == len(set(ids)), ids
    kids = [{"name": n, "look": k} for n, k in LC["kids"]]
    return {"EP": EP, "X": X, "L": L, "WORD": WORD, "PH": PH, "B": B, "LINES": LINES, "kids": kids}


def slow_text(word):
    """The word said slowly, its parts apart: the lesson's own "slow" text, else the parts as spelled ("Grand... moth... er.")."""
    return word.get("slow") or "... ".join(word["parts"]) + "."


def groups(ep, loc):
    """The lesson's voice lines by where they are recorded: own, kids, common, kidscommon (see the top of this file)."""
    me = build(ep, loc)
    EP, X = me["EP"], me["X"]
    if EP.get("own_lines"):
        return {"own": me["LINES"], "kids": [], "common": [], "kidscommon": []}
    other = set(build(ep, "pa" if loc == "ma" else "ma")["LINES"])
    spare = EP.get("spare") or X.get("spare")
    g = {"own": [], "kids": [], "common": [], "kidscommon": []}
    for l in me["LINES"]:
        sp, tid, text = l
        if tid in SPARE and not spare:
            continue
        if tid in FIXED_T and not (tid == "o1" and X.get("o1")):
            g["common"].append(l)
        elif tid in FIXED_K:
            g["kidscommon"].append(l)
        elif sp in "AL" and l in other:
            g["kids"].append(l)
        else:
            g["own"].append(l)
    assert all(l in common(loc) for l in g["common"]), "a fixed line of this lesson is not the dialect's fixed line"
    assert g["kidscommon"] == KIDSCOMMON
    return g


def lines_text(title, rows):
    return "\n".join([title, "# SPEAKER | id | text to say      (T teacher, A Adam, L Lina)"] + [f"{sp} | {tid} | {text}" for sp, tid, text in rows]) + "\n"


if __name__ == "__main__":
    if sys.argv[1] == "--groups":
        print(json.dumps(groups(sys.argv[2], sys.argv[3]), ensure_ascii=False))
        sys.exit(0)
    ep, loc, page, lines_path = sys.argv[1:5]
    me = build(ep, loc)
    L, WORD, PH, B = me["L"], me["WORD"], me["PH"], me["B"]
    EP, X = me["EP"], me["X"]
    LINES = groups(ep, loc)["own"]
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    # "ma": {"scene": "fe:<slug>"}: the lesson's own object, big, in the teacher's shots from the first frame (Jan 1 2027)
    scene = str(X.get("scene") or "")
    if scene and not (scene.startswith("fe:") and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stickers", scene[3:] + ".png"))):
        print("SCENE skipped: no sticker for", scene)
        scene = ""
    out = ['window.SCRIPT={"theme":' + J(loc) + ',"ep":' + J(ep) + ',"L":' + J(L) + ',', '"kids":' + J(me["kids"]) + ',', *(['"open":' + J(me["open"]) + ','] if me.get("open") else []), *(['"scene":' + J({"icon": scene}) + ','] if scene else []), '"word":' + J(WORD) + ',', *(['"hookcard":' + J({"word": EP["hookword"]["word"], "mark": EP["hookword"]["mark"], "q": X["hookq"], "stay": X["stay"]}) + ','] if EP.get("hookword") else []), '"phrases":[',
           *[J({"dz": p[0], "ar": p[1], "en": p[2], "who": p[3], "icon": p[4], **p[5]}) + ("," if i < len(PH) - 1 else "") for i, p in enumerate(PH)], '],', '"beats":[',
           *[J(b) + ("," if i < len(B) - 1 else "") for i, b in enumerate(B)], ']};']
    open(f"{page}/script.js", "w", encoding="utf-8").write("\n".join(out) + "\n")
    open(lines_path, "w", encoding="utf-8").write(lines_text(f"# Yallah Say, episode {ep} ({loc}): five phrases, quiz, hard word ({WORD['full']}) in a sentence.", LINES))
    print(len(B), "beats,", len(LINES), "voice lines,", sum(len(l[2]) for l in LINES), "characters")
