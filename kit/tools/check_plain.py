"""STYLE v4 plain-talk check (Nov 29 2026, NIGHT_NOTES "STYLE v4"). From the kit folder:
    python3 -I tools/check_plain.py <kit>
Reads series/<kit>_lines.txt and series/<kit>_lines_ar_sa.txt (either may be missing). Prints FAIL / aim lines and
exits 1 when a FAIL is found. It checks the wording only: no audio tags, no slang, short full sentences, the reason said.
Arabic since Nov 30 2026: the narrator's white Saudi dialect with easy words: no formal-only words, no other dialect,
no heavy local words."""
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN_BAN = ["y'all", "yall", "gonna", "wanna", "'cause", "cuz", "kinda", "lemme", "buckle up", "guess what", "wait for it"]
# Arabic (owner, Nov 30 2026: "no fusha; keep the voice's original dialect, but easy words people understand"):
# the narrator's own WHITE SAUDI dialect. Three lists, all FAIL: formal-only words (it must not sound like fusha),
# words of other dialects (one narrator, one dialect), and heavy local words (what listeners did not understand before
# Nov 29). NIGHT_NOTES "Nov 30 2026: ARABIC = the narrator's white Saudi dialect" has the rule and the word choices.
AR_FUSHA = ["لماذا", "ماذا", "هكذا", "الذي", "التي", "الذين", "لذلك", "لقد", "سوف", "ليس", "ليست", "أيضا", "حيث", "ثم",
            "نحن", "هؤلاء", "أين", "عندما", "حينما", "كلما", "لم", "لن", "فقط", "هذه", "أما", "إذ", "مازال"]
AR_OTHER = ["ده", "دي", "دلوقتي", "كده", "عايز", "عاوز", "ازاي", "إزاي", "أوي", "بتاع", "مش", "هيك", "هلأ", "هلق", "شو",
            "كتير", "منيح", "بدي", "بدو", "بدنا", "هاد", "بزاف", "دابا", "علاش", "واش"]
AR_HEAVY = ["لين", "وايد", "حيل", "دحين", "ذحين", "زين", "دريشة", "القايلة", "يا جماعة", "يا رجال", "ياخي", "طال عمرك",
            "خالك", "ما عاد", "ما زال"]
AR_OWN = ["اللي", "عشان", "مو", "ليش", "كذا", "بس", "لسا", "فيه", "لحد", "راح", "بنبني", "وين", "مين", "كمان", "شوي",
          "شوية", "موية", "ايش", "إيش", "وش", "لما", "طيب", "زمان", "بعدين", "كويس", "هذي", "شوف", "الجاي", "الجاية",
          "باقي", "ورا", "ياخذ", "يصير", "تصير", "كورة", "الكورة", "طيارة", "الطيارة", "شباك", "الشباك"]
STRIP = re.compile(r"[ً-ْٰـ]")      # Arabic diacritics and tatweel


def sentences(line):
    return [s.strip() for s in re.split(r"[.!?؟]+", line) if s.strip()]


def check(path, lang):
    if not os.path.exists(path):
        return 0
    lines = [ln.strip() for ln in open(path, encoding="utf-8") if ln.strip()]
    fails, text = [], " ".join(lines)
    words = len(text.split())
    show = bool(re.match(r"(sm\d+|survivalpromo)", os.path.basename(path)))     # the 4-minute show's own lines: wording only
    if len(lines) != 14 and not show:
        fails.append(f"{len(lines)} lines, the scene needs 14")
    for i, ln in enumerate(lines, 1):
        if "[" in ln or "]" in ln:
            fails.append(f"line {i}: audio tag or bracket (v4 has none)")
        if "..." in ln or "…" in ln:
            fails.append(f"line {i}: '...' for effect")
        for s in sentences(ln):
            n = len(s.split())
            if n > (22 if lang == "en" else 14):
                fails.append(f"line {i}: a sentence of {n} words (max {22 if lang == 'en' else 14}): {s[:60]}")
    if text.count("!") > 2:
        fails.append(f"{text.count('!')} exclamation marks (max 2)")
    if lang == "en":
        low = text.lower()
        fails += [f"slang: {w}" for w in EN_BAN if w in low]
        why = len(re.findall(r"\b(because|so|that is why|that's why)\b", low))
        lo, hi = 180, 205
        if "congrats" in lines[0].lower():
            fails.append("line 1 carries 'congrats' (it belongs to line 13 only)")
    else:
        plain = STRIP.sub("", text)
        toks = set(re.findall(r"[ء-ي]+", plain))
        bare = toks | {t[1:] for t in toks if t[0] in "وف" and len(t) > 2}

        def hit(w):
            w = STRIP.sub("", w)
            return (w in plain) if " " in w else (w in bare)
        fails += [f"formal word: {w} (no fusha: say it the way the narrator would say it to a friend)" for w in AR_FUSHA if hit(w)]
        fails += [f"another dialect's word: {w} (the narrator is Saudi)" for w in AR_OTHER if hit(w)]
        fails += [f"heavy local word: {w} (use the easy word every Arab understands)" for w in AR_HEAVY if hit(w)]
        if sum(1 for t in toks if t.startswith("هال") and len(t) > 4) > 1:
            fails.append("هالـ more than once (say هذا / هذي)")
        own = sorted(w for w in AR_OWN if hit(w))
        if len(own) < (1 if show else 4):
            fails.append(f"reads like fusha: only {len(own)} dialect words ({' '.join(own)}); write it in the white Saudi dialect")
        why = len(re.findall(r"لأن|لان|عشان", plain))
        lo, hi = 122, 138
    if show:
        print(f"== {lang}: {words} words, {len(lines)} lines (the show's own lines: wording checked, no length or reason rule)")
        for f in fails:
            print("   FAIL " + f)
        return len(fails)
    if why < 3:
        fails.append(f"the reason is said only {why} times (at least 3: because / so, لأن / عشان / عشان كذا)")
    print(f"== {lang}: {words} words, {len(lines)} lines, reasons said {why} times")
    if not lo <= words <= hi:
        print(f"   aim: {lo}-{hi} words (voice 61-70 s in English, 64-75 s in Arabic, at normal speed)")
    for f in fails:
        print("   FAIL " + f)
    return len(fails)


def main():
    kit = sys.argv[1]
    n = check(os.path.join(KIT, "series", f"{kit}_lines.txt"), "en")
    n += check(os.path.join(KIT, "series", f"{kit}_lines_ar_sa.txt"), "ar")
    print("check_plain: " + ("OK" if not n else f"{n} FAIL"))
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
