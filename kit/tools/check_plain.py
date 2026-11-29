"""STYLE v4 plain-talk check (Nov 29 2026, NIGHT_NOTES "STYLE v4"). From the kit folder:
    python3 -I tools/check_plain.py <kit>
Reads series/<kit>_lines.txt and series/<kit>_lines_ar_sa.txt (either may be missing). Prints FAIL / aim lines and
exits 1 when a FAIL is found. It checks the wording only: no audio tags, no slang, short full sentences, the reason said."""
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN_BAN = ["y'all", "yall", "gonna", "wanna", "'cause", "cuz", "kinda", "lemme", "buckle up", "guess what", "wait for it"]
AR_BAN = ["وش", "ليش", "كذا", "الحين", "دحين", "يبي", "يبغى", "أبغى", "شوي", "شوية", "زين", "وايد", "اللي", "عشان",
          "علشان", "إيش", "ايش", "ليه", "ده", "دي", "دلوقتي", "كده", "هيك", "هلأ", "شو", "كتير", "منيح", "مو", "لحاله",
          "يا جماعة", "خالك", "بنبني", "سويت"]
STRIP = re.compile(r"[ً-ْٰـ]")      # Arabic diacritics and tatweel


def sentences(line):
    return [s.strip() for s in re.split(r"[.!?؟]+", line) if s.strip()]


def check(path, lang):
    if not os.path.exists(path):
        return 0
    lines = [ln.strip() for ln in open(path, encoding="utf-8") if ln.strip()]
    fails, text = [], " ".join(lines)
    words = len(text.split())
    if len(lines) != 14:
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
        lo, hi = 180, 210
        if "congrats" in lines[0].lower():
            fails.append("line 1 carries 'congrats' (it belongs to line 13 only)")
    else:
        plain = STRIP.sub("", text)
        toks = set(re.findall(r"[ء-ي]+", plain))
        for w in AR_BAN:
            hit = (w in plain) if " " in w else (w in toks or any(t in ("و" + w, "ف" + w) for t in toks))
            if hit:
                fails.append(f"dialect word: {w} (simple Arabic everyone understands; see STYLE v4 rule 4)")
        if any(t.startswith("هال") and len(t) > 4 for t in toks):
            fails.append("dialect: هالـ")
        why = len(re.findall(r"لأن|لذلك|ولهذا|لهذا", plain))
        lo, hi = 120, 140
    if why < 3:
        fails.append(f"the reason is said only {why} times (at least 3: because / so, لأن / لذلك)")
    print(f"== {lang}: {words} words, {len(lines)} lines, reasons said {why} times")
    if not lo <= words <= hi:
        print(f"   aim: {lo}-{hi} words (voice 60-78 s in English, 66-82 s in Arabic, at normal speed)")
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
