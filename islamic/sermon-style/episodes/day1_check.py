"""Day one (Nov 29 2026): every hadith line of the seven videos, with its fully vowelled text, for the vowel check.
Vowelled text: the approved scripts (islamic/review/long01, long02) and, for the two older shorts, Sahih al-Bukhari
6514 and 660 as printed with vowel marks on sunnah.com and dorar.net.  python3 episodes/day1_check.py > spec.json"""
import json, yaml
SAL = "صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ"
spec = []


def add(tag, wav, js, items, control=False):
    for line, ref, note in items:
        spec.append({"id": f"{tag}_L{line:03d}", "wav": wav, "json": js, "line": line, "ref": ref, "note": note, "control": control})


B6514, B660 = "Bukhari 6514", "Bukhari 660"
three = [(4, f"رسول الله {SAL} قال", "salawat"),
         (5, "يَتْبَعُ الْمَيِّتَ ثَلَاثَةٌ، فَيَرْجِعُ اثْنَانِ وَيَبْقَى مَعَهُ وَاحِدٌ", B6514),
         (6, "يَتْبَعُهُ أَهْلُهُ وَمَالُهُ وَعَمَلُهُ", B6514),
         (7, "فَيَرْجِعُ أَهْلُهُ وَمَالُهُ وَيَبْقَى عَمَلُهُ", B6514)]
add("three", "work/saq/take.wav", "work/saq/take.json", three)
seven = [(3, f"رسول الله {SAL} قال", "salawat"),
         (4, "سَبْعَةٌ يُظِلُّهُمُ اللَّهُ فِي ظِلِّهِ يَوْمَ لَا ظِلَّ إِلَّا ظِلُّهُ", B660),
         (5, "الْإِمَامُ الْعَادِلُ", B660),
         (6, "وَشَابٌّ نَشَأَ فِي عِبَادَةِ رَبِّهِ", B660),
         (7, "وَرَجُلٌ قَلْبُهُ مُعَلَّقٌ فِي الْمَسَاجِدِ", B660),
         (8, "وَرَجُلَانِ تَحَابَّا فِي اللَّهِ اجْتَمَعَا عَلَيْهِ وَتَفَرَّقَا عَلَيْهِ", B660),
         (9, "وَرَجُلٌ طَلَبَتْهُ امْرَأَةٌ ذَاتُ مَنْصِبٍ وَجَمَالٍ فَقَالَ إِنِّي أَخَافُ اللَّهَ", B660),
         (10, "وَرَجُلٌ تَصَدَّقَ أَخْفَى حَتَّى لَا تَعْلَمَ شِمَالُهُ مَا تُنْفِقُ يَمِينُهُ", B660),
         (11, "وَرَجُلٌ ذَكَرَ اللَّهَ خَالِيًا فَفَاضَتْ عَيْنَاهُ", B660)]
add("seven", "work/seven2/take.wav", "work/seven2/take.json", seven)
long01 = [(5, f"النبي {SAL} هو اللي حكى هذي القصة لأصحابه قال", "salawat"),
          (6, "كَانَ فِيمَنْ كَانَ قَبْلَكُمْ رَجُلٌ قَتَلَ تِسْعَةً وَتِسْعِينَ نَفْسًا", "Bukhari 3470 / Muslim 2766"),
          (43, "نَعَمْ، وَمَنْ يَحُولُ بَيْنَهُ وَبَيْنَ التَّوْبَةِ", "Muslim 2766"),
          (48, "انْطَلِقْ إِلَى أَرْضِ كَذَا وَكَذَا، فَإِنَّ بِهَا أُنَاسًا يَعْبُدُونَ اللَّهَ، فَاعْبُدِ اللَّهَ مَعَهُمْ، وَلَا تَرْجِعْ إِلَى أَرْضِكَ، فَإِنَّهَا أَرْضُ سَوْءٍ", "Muslim 2766"),
          (76, "جَاءَ تَائِبًا مُقْبِلًا بِقَلْبِهِ إِلَى اللَّهِ", "Muslim 2766"),
          (78, "إِنَّهُ لَمْ يَعْمَلْ خَيْرًا قَطُّ", "Muslim 2766"),
          (90, f"وصلوا أسرى للنبي {SAL} وفيهم امرأة تدوّر", "salawat"),
          (93, f"فقال النبي {SAL} لأصحابه", "salawat"),
          (94, "أَتُرَوْنَ هَذِهِ طَارِحَةً وَلَدَهَا فِي النَّارِ", "Bukhari 5999"),
          (95, "قالوا: لَا، وَهِيَ تَقْدِرُ عَلَى أَلَّا تَطْرَحَهُ", "Bukhari 5999"),
          (97, "لَلَّهُ أَرْحَمُ بِعِبَادِهِ مِنْ هَذِهِ بِوَلَدِهَا", "Bukhari 5999")]
add("long01", "work/long01/take.wav", "work/long01/take.json", long01)
subs = yaml.safe_load(open("episodes/long02.yml", encoding="utf-8"))["subs"]
sal2 = [i + 1 for i, s in enumerate(subs) if "صلى الله عليه وسلم" in s]
long02 = [(n, subs[n - 1].replace("صلى الله عليه وسلم", SAL).rstrip("."), "salawat") for n in sal2]
long02 += [(n, subs[n - 1].rstrip("."), "Bukhari 2272 (and 5974, 2215)") for n in (10, 20, 34, 45, 58, 80, 83, 87, 90, 102, 116)]
long02 += [(68, "وتقدر. بس تتذكر: اتَّقِ اللَّهَ.. وتقفل الجوال", "the quote «اتق الله» inside the narration")]
add("long02", "work/long02/take_all.wav", "work/long02/take_all.json", sorted(long02))
# known wrong readings (before they were re-recorded): the check must flag these
T = "/home/claude/test/islamic/takes/seven_shade_sa/5HAezIQAaoSgJypcI0NP"
add("ctl_seven_old", T + ".wav", T + ".json", [seven[5]], control=True)
add("ctl_long02_old", "work/long02/take_raw.wav", "work/long02/take_raw.json", [x for x in long02 if x[0] in (34, 102)], control=True)
print(json.dumps(spec, ensure_ascii=False, indent=1))
