"""Long video 02 and its two shorts: from the (checked) voice take to three packed render jobs.

  python3 episodes/long02_build.py [long] [parents] [worker]        (no names = all three)

Needs work/long02/take_all.wav/json (tools/merge_takes.py, then any tools/replace_line.py fixes) and episodes/long02.yml
(episodes/long02_make.py). Writes work/long02/ (long video) and work/shorts/parents|worker/, and packs the jobs
long02, s_parents and s_worker for the cloud render.
"""
import json, re, subprocess, sys, unicodedata, os
import yaml

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
story = yaml.safe_load(open("episodes/long02.yml", encoding="utf-8"))
subs, S, NM = story["subs"], story["short_lines"], story["main_lines"]
TAKE = ("work/long02/take_all.wav", "work/long02/take_all.json")
BED = "work/long02/bed.wav"
want = sys.argv[1:] or ["long", "parents", "worker"]


def bare(x):
    x = unicodedata.normalize("NFKD", x)
    x = "".join(c for c in x if not unicodedata.combining(c))
    x = re.sub("[إأآا]", "ا", x).replace("ة", "ه").replace("ى", "ي")
    return re.sub("[^ء-ي ]", "", x)


def L(snip, nth=1):
    k = bare(snip)
    h = [i + 1 for i, l in enumerate(subs) if k in bare(l)]
    assert len(h) >= nth, snip
    return h[nth - 1]


def run(*c):
    r = subprocess.run([str(x) for x in c], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")


# pauses after key lines (seconds), by a few words of the line
PAUSE = {"ولا واسطة": 0.9, "وكل ما دعا واحد منهم": 0.9, "خلك معي للآخر": 1.2, "انطلق ثلاثة رهط": 1.0, "ناس عاديين": 1.1,
         "صار مثل القبر": 1.2, "إنه لا ينجيكم": 1.0, "بقى شي واحد": 1.3, "واسمع وش قال الأول": 1.2,
         "والصبية يتضاغون": 1.0, "سوّاها لله وبس": 1.0, "عشان ما يقطع نومهم": 1.1, "اللهم إن كنت فعلت": 1.1, "وفكّنا من هالصخرة": 1.0,
         "وتحركت الصخرة.. شوي": 1.2, "بس الفتحة صغيرة": 1.4,
         "اتَّقِ اللَّهَ": 1.5, "ودخلت الكلمة قلبه": 1.0, "وترك لها الذهب": 1.0, "تتركه.. لأن الله يشوفك": 1.2, "وتقفل الجوال": 1.1,
         "وتحركت الصخرة مرة ثانية": 1.0, "بس للحين": 1.4,
         "وش بتسوي فيها": 1.2, "أدِّ إليَّ أجري": 0.8, "كل ما ترى من أجرك": 0.9, "وكان قدامه": 1.0, "لا تستهزئ بي": 0.8, "ما أضحك عليك": 0.9,
         "وما ترك منها شي": 1.2, "وحق الناس أمانة": 1.1, "صاحبه ساكت": 1.3, "وهالرجل.. قال: يا رب": 1.2,
         "وانفتح باب الغار كله": 1.0, "فانفرجت الصخرة": 1.3, "صار وراهم": 3.0,
         "مين اللي فتح الصخرة": 1.3, "سوّوها له وحده": 1.2, "وش اللي يجمع الثلاثة": 0.9, "عشانك انت يا رب": 1.1, "وهذا هو السر": 1.4,
         "ما ينفعك عند الله": 1.1, "ومو معناه تترك الخير": 1.4,
         "وتحس الباب مسدود": 1.1, "قول: يا رب.. إن كنت سوّيتها": 1.3, "يا يحفظها لك في الآخرة": 1.2, "وابدأ الليلة": 1.2, "واحد منها يكفي": 1.5,
         "بس ربك ما ينسى": 1.2, "وطلعوا يمشون": 1.5}
pause_at = {L(k): v for k, v in PAUSE.items()}
pause_at.update({S["S1"]: 0.9, S["S3"]: 1.1, S["S5"]: 0.9, S["S6"]: 0.7, S["S2"]: 0.7, L("قصة صحيحة"): 0.9})

if "long" in want:
    gaps = ",".join(f"{n}:{v}" for n, v in sorted(pause_at.items()) if n <= NM)
    run("python3", "tools/assemble.py", *TAKE, "work/long02", "--keep", NM, "--min-gap", 0.55, "--lead", 0.4, "--tail", 1.0,
        "--bed", BED, "--bed-end", 0.5, "--gaps", gaps)
    run("python3", "tools/build_story.py", "work/long02/timeline.json", "episodes/long02.yml", "work/long02/episode.json")
    run("python3", "tools/pack_job.py", "long02", "Long", "work/long02/episode.json", "work/long02/mix.wav")

A1, A2 = L("كان عندي أبوي وأمي"), L("وتحركت الصخرة.. شوي")
C1, C2 = L("كان عندي عمّال"), L("وهالرجل.. قال: يا رب")
HOOK7 = L("قصة صحيحة")
REF = "من حديث أصحاب الغار، متفق عليه: البخاري 2272، مسلم 2743\nالقصة كاملة على القناة"
SHORTS = {
    "parents": dict(
        pick=[S["S1"], HOOK7, S["S2"], S["S3"], *range(A1, A2 + 1), S["S4"]],
        hook=[["الحليب بيده..", "w"], ["وما عطاهم", "r"]],
        card={"lines": ["اللَّهُمَّ إِنْ كُنْتُ فَعَلْتُ ذَلِكَ ابْتِغَاءَ وَجْهِكَ", "فَفَرِّجْ عَنَّا مَا نَحْنُ فِيهِ"], "ref": REF, "hold": 4.0},
        scenes=[
            dict(id="Parents", lines=[S["S1"]], cues={"home": [S["S1"], "عياله"], "kids": [S["S1"], "عياله"]}),
            dict(id="Book", lines=[HOOK7]),
            dict(id="CaveHook", lines=[S["S2"], S["S3"]], cues={"rock": [S["S3"], "صخرة"], "t1": [S["S3"], "فدعا"]}),
            dict(id="Parents", lines=list(range(A1, A2)),
                 cues={"home": [L("ورجعت بالليل"), "ورجعت"], "kids": [L("وعياله؟"), "وعياله"], "dawn": [L("لين طلع الفجر"), "الفجر"],
                       "wake": [L("لين طلع الفجر"), "وقاموا"], "dua": [L("اللهم إن كنت فعلت"), "اللهم"]}),
            dict(id="CaveInside", lines=[A2], cues={"open1": [A2, "وتحركت"]}),
            dict(id="CaveOut", lines=[S["S4"]], cues={"you": [S["S4"], "وانت"]}),
        ]),
    "worker": dict(
        pick=[S["S5"], HOOK7, S["S6"], S["S3"], *range(C1, C2 + 1), S["S7"]],
        hook=[["أجرة عامل..", "w"], ["صارت إبل وغنم", "g"]],
        card={"lines": ["كُلُّ مَا تَرَى مِنْ أَجْرِكَ"], "ref": REF, "hold": 4.0},
        scenes=[
            dict(id="Worker", lines=[S["S5"]], cues={"pay": [S["S5"], "أجرة"], "grow": [S["S5"], "صارت"], "back": [S["S5"], "رجع"], "all": [S["S5"], "كلها"]}),
            dict(id="Book", lines=[HOOK7]),
            dict(id="CaveHook", lines=[S["S6"], S["S3"]], cues={"rock": [S["S3"], "صخرة"], "t1": [S["S3"], "فدعا"]}),
            dict(id="Worker", lines=list(range(C1, C2 + 1)),
                 cues={"pay": [C1, "وعطيت"], "gone": [L("إلا واحد.. ترك"), "وراح"], "grow": [L("وكبرت.. وكبرت"), "وكبرت"],
                       "back": [L("وبعد مدة"), "رجع"], "all": [L("كل ما ترى من أجرك"), "كل"], "take": [L("وأخذها العامل"), "وأخذها"], "dua": [C2, "رب"]}),
            dict(id="CaveInside", lines=[S["S7"]],
                 cues={"open1": [S["S7"], "حق"], "open2": [S["S7"], "ودعا"], "open3": [S["S7"], "ففرج"], "walk": [S["S7"], "وطلعوا"]}),
        ]),
}
for name, sp in SHORTS.items():
    if name not in want:
        continue
    d = f"work/shorts/{name}"
    os.makedirs(d, exist_ok=True)
    pick = sp["pick"]
    run("python3", "tools/cut_lines.py", *TAKE, ",".join(map(str, pick)), f"{d}/take.wav", f"{d}/take.json")
    gaps = ",".join(f"{k + 1}:{pause_at[n]}" for k, n in enumerate(pick[:-1]) if n in pause_at)
    run("python3", "tools/assemble.py", f"{d}/take.wav", f"{d}/take.json", d, "--min-gap", 0.5, "--lead", 0.3, "--tail", 0.6, "--bed", BED, "--gaps", gaps)
    run("python3", "tools/build_story.py", f"{d}/timeline.json", "episodes/long02.yml", f"{d}/episode.json", "--picked", f"{d}/take.json",
        "--hook", json.dumps(sp["hook"], ensure_ascii=False), "--card", json.dumps(sp["card"], ensure_ascii=False),
        "--scenes", json.dumps(sp["scenes"], ensure_ascii=False))
    run("python3", "tools/pack_job.py", f"s_{name}", "Short", f"{d}/episode.json", f"{d}/mix.wav")
