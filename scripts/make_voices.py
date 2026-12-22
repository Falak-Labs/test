"""Make the narration for one kit on the runner, without rendering (the Make voices workflow runs this).

    KIT=nuclear LANGS=en,ar FORCE=false python scripts/make_voices.py

English uses Phonon (free, voices.yml engine: phonon), Arabic uses ElevenLabs (engine: eleven, secret
ELEVENLABS_API_KEY). Files already in kit/series/voice are kept unless FORCE=true. Prints each voice's length;
the finished video is about 3 s longer (lead, the pause before "follow", tail).
"""
import json
import os
import subprocess
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT_DIR = os.path.join(ROOT, "kit")
VOICES = yaml.safe_load(open(os.path.join(ROOT, "voices.yml"), encoding="utf-8")) or {}
kit = os.environ["KIT"].strip()
langs = [x.strip() for x in os.environ.get("LANGS", "en,ar").split(",") if x.strip()]
force = os.environ.get("FORCE", "false").lower() == "true"


def run(cmd):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=KIT_DIR, check=True)


def show_tempo(kit):
    """Arabic lines of the 4-minute show (kit/show/specs/<kit>.yml, or its closing lines survivalpromo*): they sit between
    four builds whose Arabic voice was sped up to fit 66 s (Mansour: x1.04 to x1.12), while the length window would slow
    an 8-line script down to x0.92. So they get the mean tempo of the episode's builds; the closing lines get x1.12."""
    spec = os.path.join(KIT_DIR, "show", "specs", kit + ".yml")
    if os.path.exists(spec):
        tempos = []
        for lv in (yaml.safe_load(open(spec, encoding="utf-8")) or {}).get("levels") or []:
            p = os.path.join(KIT_DIR, "series/voice", f"{lv['kit']}_ar_sa.json")
            if os.path.exists(p):
                tempos.append(float(json.load(open(p, encoding="utf-8")).get("tempo", 1.0)))
        return sum(tempos) / len(tempos) if tempos else None
    return 1.12 if kit.startswith("survivalpromo") else None


for lang in langs:
    suffix = "_ar_sa" if lang == "ar" else ""
    vo, lines = f"series/voice/{kit}{suffix}", f"series/{kit}_lines{suffix}.txt"
    if not os.path.exists(os.path.join(KIT_DIR, lines)):
        sys.exit(f"{lang}: {lines} is missing")
    if all(os.path.exists(os.path.join(KIT_DIR, vo + e)) for e in (".json", ".wav")) and not force:
        print(f"{lang}: {vo} already exists, kept (FORCE=true to make it again)")
        continue
    eng = dict(VOICES.get(lang) or {})
    alt = VOICES.get("ar_alt") or {}                       # A/B test: these kits use the Gulf voice (voices.yml ar_alt)
    if lang == "ar" and kit in (alt.get("kits") or []):
        eng.update({k: v for k, v in alt.items() if k != "kits"})
    override = os.environ.get("VOICE_OVERRIDE", "").strip()
    if override and (lang == "ar" or kit.startswith("sample")):       # try another ElevenLabs voice (samples);
        eng.update(engine="eleven", voice=override)                    # English only for sample kits
    mo = os.environ.get("MODEL_OVERRIDE", "").strip()              # try another model (v4 audio tags) the same way
    if mo and (lang == "ar" or kit.startswith("sample")):
        eng.update(model=mo)
    if eng.get("engine") == "eleven":
        if not os.environ.get("ELEVENLABS_API_KEY"):
            sys.exit("voices.yml asks for ElevenLabs but the ELEVENLABS_API_KEY secret is not set")
        try:                                                  # who is this voice? (name, accent labels; never the key)
            import requests
            r = requests.get(f"https://api.elevenlabs.io/v1/voices/{eng['voice']}",
                             headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}, timeout=30)
            if r.ok:
                v = r.json()
                print(f"== {lang} voice {eng['voice']}: {v.get('name')!r}, category {v.get('category')}, "
                      f"labels {v.get('labels')}, description {(v.get('description') or '')[:200]!r}", flush=True)
            else:
                print(f"== {lang} voice {eng['voice']}: lookup answered {r.status_code}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"== voice lookup failed: {type(e).__name__}", flush=True)
        fit = ["--min", "0", "--max", "9999"] if kit.startswith("sample") else []      # samples keep natural speed
        if not fit and ("min" in eng or "max" in eng):                                 # STYLE v4 (Nov 29): normal speed up to `max` seconds
            fit = ["--min", str(eng.get("min", 0)), "--max", str(eng.get("max", 9999))]
        pace = show_tempo(kit)                              # the 4-minute show: the pace of the builds around the lines
        if pace and ("min" in eng or "max" in eng):         # STYLE v4 (Nov 29): the show's own lines and its closing lines are read
            pace = 1.0                                      # at normal speed too (kit/show/README.md), whatever the pace of its builds
        if pace:
            fit = ["--tempo", f"{pace:.4f}"]
        run([sys.executable, "-I", "-u", "tools/make_vo_eleven.py", lines, vo, "--voice", str(eng["voice"]),
             "--model", eng.get("model", "eleven_multilingual_v2"), "--speed", str(eng.get("speed", 1.0)),
             "--pause", str(eng.get("pause", 0.22))] + fit
            + (["--stability", str(eng["stability"])] if "stability" in eng else []))
    elif eng.get("engine") == "phonon":
        run([sys.executable, "-I", "-u", "tools/make_vo.py", lines, vo, "--verify", "--voice", str(eng.get("voice", "Easton"))])
        run([sys.executable, "-I", "-u", "tools/align_words.py", vo])
    else:
        sys.exit(f"{lang}: voices.yml names no engine this script knows ({eng})")
    d = json.load(open(os.path.join(KIT_DIR, vo + ".json"), encoding="utf-8"))
    print(f"== {lang}: {d.get('duration')} s of voice, {d.get('words')} words, tempo {d.get('tempo')} "
          f"-> video about {round(float(d.get('duration', 0)) + 3.1, 1)} s", flush=True)
