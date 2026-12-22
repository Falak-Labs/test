"""Write Yallah Say wheel lessons (yallah/wheel.py): python3 yallah/kit/tools/wheel_mk.py NN [NN ...]. Add each new lesson's 3 rounds to BANK first: new places and answers every time (checked), Palestinian wording for pa."""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "lessons") + "/"
SEG = {"ma": ["ريسطو", "مطار", "طاكسي", "أوطيل", "سبيطار", "حانوت", "بنك", "خدمة"],
       "pa": ["مطعم", "مطار", "تاكسي", "فندق", "مستشفى", "دكان", "بنك", "شغل"]}
COMMON = {"ma": {"header": "دور الروضة وجاوب بالنجليزية", "hook": "عندك 3 ثواني!", "end": ["شحال جبتي من 3؟", "كتبها فالكومنتير"],
                 "cta": "جاوب قبل 3! وكتبها فالكومنتير", "follow": "تابعنا: روضة جديدة كل نهار!"},
          "pa": {"header": "لف العجلة وجاوب بالإنجليزي", "hook": "معك 3 ثواني!", "end": ["قديش جبت من 3؟", "اكتبها بالتعليقات"],
                 "cta": "جاوب قبل الـ3! واكتبها بالتعليقات", "follow": "تابعنا: عجلة جديدة كل يوم!"}}
def rnd(seg, a, ma, pa): return {"a": a, "ma": {"seg": seg, "q": ma}, "pa": {"seg": seg, "q": pa}}
BANK = {
 "79": [rnd(0, "Can I have the bill, please?", ["بغيتي الحساب فالريسطو", "كيفاش تقولها بالنجليزية؟"], ["بدك الحساب بالمطعم", "كيف بتحكيها بالإنجليزي؟"]),
        rnd(1, "Excuse me, where is my gate?", ["كتقلب على الباب ديال", "الطيارة فالمطار"], ["بتدوّر على البوابة تبعت", "الطيارة بالمطار"]),
        rnd(3, "Sorry, there's no hot water in my room.", ["الما السخون ما خدامش", "فالأوطيل"], ["المي السخنة مش شغالة", "بالفندق"])],
 "80": [rnd(2, "To the train station, please.", ["ركبتي فالطاكسي", "وبغيتي تمشي لمحطة التران"], ["ركبت بالتاكسي", "وبدك تروح على محطة القطار"]),
        rnd(4, "I have a headache.", ["راسك كيضرك", "وكتهضر مع الطبيب"], ["راسك بوجعك", "وبتحكي مع الدكتور"]),
        rnd(6, "I want to open an account.", ["بغيتي تحل حساب", "فالبنك"], ["بدك تفتح حساب", "بالبنك"])],
 "81": [rnd(5, "Do you have a bigger size?", ["الحوايج صغار عليك", "وبغيتي قياس كبر"], ["الأواعي زغيرة عليك", "وبدك قياس أكبر"]),
        rnd(7, "Nice to meet you!", ["أول نهار فالخدمة", "وكتسلم على المدير"], ["أول يوم بالشغل", "وبتسلم على المدير"]),
        rnd(0, "A table for two, please.", ["دخلتي للريسطو", "وبغيتي طابلة لجوج"], ["فتت على المطعم", "وبدك طاولة لاتنين"])],
 "82": [rnd(1, "Where can I get a taxi?", ["خرجتي من المطار", "وبغيتي طاكسي"], ["طلعت من المطار", "وبدك تاكسي"]),
        rnd(5, "How much is the water?", ["بغيتي تشري الما", "فالحانوت"], ["بدك تشتري مي", "من الدكان"]),
        rnd(3, "I have a reservation.", ["وصلتي للأوطيل", "وعندك حجز"], ["وصلت على الفندق", "وعندك حجز"])],
 "83": [rnd(0, "No sugar, please.", ["طلبتي أتاي فالريسطو", "وما بغيتيش السكر"], ["طلبت شاي بالمطعم", "وما بدك سكر"]),
        rnd(7, "I'm running late, sorry!", ["غادي توصل معطل", "للخدمة"], ["رح توصل متأخر", "على الشغل"]),
        rnd(4, "Where is the pharmacy?", ["فالسبيطار وكتقلب", "على الفرمسيان"], ["بالمستشفى وبتدوّر", "على الصيدلية"])],
 "84": [rnd(2, "Stop here, please.", ["فالطاكسي وبغيتي", "تهبط هنا"], ["بالتاكسي وبدك", "تنزل هون"]),
        rnd(6, "I lost my card.", ["ضاعت ليك الكارطة", "ومشيتي للبنك"], ["ضاعت منك البطاقة", "ورحت على البنك"]),
        rnd(1, "My bag is missing.", ["الباليزة ديالك ما جاتش", "فالمطار"], ["الشنطة تبعتك ما إجت", "بالمطار"])],
}
import glob, os
def used(skip):
    """Answers of every other wheel lesson already written: a round is never used twice (YouTube's template rule)."""
    out = {}
    for f in glob.glob(R + "*.json"):
        n = os.path.basename(f)[:-5]
        j = json.load(open(f, encoding="utf-8"))
        if n != skip and j.get("kind") == "wheel":
            for r in j["rounds"]:
                out[r["a"].lower()] = n
    return out
def title(loc, places, no):
    if loc == "ma":
        return (f"الروضة #{no}: جاوب بالنجليزية فـ3 ثواني! 🎡🇲🇦", f"🎡 الروضة #{no}: دور الروضة وجاوب بالنجليزية فـ3 ثواني!\n{places}... شحال جبتي من 3؟ كتبها فالكومنتير!\nتابعنا: روضة جديدة كل نهار")
    return (f"العجلة #{no}: جاوب بالإنجليزي بـ3 ثواني! 🎡🇵🇸", f"🎡 العجلة #{no}: لف العجلة وجاوب بالإنجليزي بـ3 ثواني!\n{places}... قديش جبت من 3؟ اكتبها بالتعليقات!\nتابعنا: عجلة جديدة كل يوم")
for NN in sys.argv[1:]:
    rounds = BANK[NN]
    seen = used(NN)
    for r in rounds:
        assert r["a"].lower() not in seen, f"{r['a']} was already used in lesson {seen[r['a'].lower()]}"
    assert len({r["ma"]["seg"] for r in rounds}) == 3, "three different places"
    no = int(NN) - 78
    L = {"kind": "wheel", "no": no, "title": "Wheel: " + " / ".join(r["a"] for r in rounds), "rounds": rounds}
    for loc in ("ma", "pa"):
        places = "، ".join(SEG[loc][r[loc]["seg"]] for r in rounds)
        t, x = title(loc, places, no)
        L[loc] = dict(COMMON[loc], segs=SEG[loc], title=t, text=x)
    json.dump(L, open(R + NN + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", NN)
