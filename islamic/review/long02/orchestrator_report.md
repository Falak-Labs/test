# Orchestrator report — long02

**v2: CHANGES REQUIRED.** All 11 «» quotes match review_hadith.md, letters and vowels. Review conflicts were settled correctly («تركه», «إن كنت»). No line credits a deed with opening the rock or says nobody saw the deeds. Gaps: creed fix 2 in S4; language fixes 11 and 12; «كلمتين» returned in a new line (hadith fix 1); the scholars' sentence was reworded; the du'a line lacked the hadith's condition.

## Changes (v2 → v3)
1. «…والعلماء قالوا: يمكن ما كان جوع يضرّهم.» → its own line: «والعلماء قالوا: يمكن كانوا يبون زيادة.. مو جوع يضرّهم.»
2. «وتقدر. بس تتذكر كلمتين: اتق الله.. وتقفل الجوال.» → «وتقدر. بس تتذكر: اتق الله.. وتقفل الجوال.»
3. «وبعدين قال: يا رب.. إن كنت سوّيتها عشانك.. ففرّج عنا.» → «وهالرجل.. قال: يا رب.. إن كنت سوّيتها عشانك.. ففرّج عنا.» (after «صاحبه ساكت», «قال» sounded like the worker)
4. «وادعِ ربك فيه.» → «وادعِ ربك بهالعمل.»
5. «قول: يا رب.. إن كنت سوّيت هذا لوجهك.. ففرّج عني.» → «قول: يا رب.. إن كنت سوّيتها عشانك.. ففرّج عني.»
6. «ولا تستعجل.. دعوتك ما تضيع: يا يعطيك اللي طلبت.. يا يبعد عنك شر.. يا يحفظها لك في الآخرة.» → «ولا تستعجل.. دعوتك ما تضيع.. دام ما فيها ذنب ولا قطيعة رَحِم:» then «يا يعطيك الله اللي طلبت.. يا يبعّد عنك شر مِثلها.. يا يحفظها لك في الآخرة.»
7. S4: «…ودعا ربه بها. وانت..» → «…ودعا ربه بها.. ففرّج الله عنهم. وانت..»
8. No new voice lines: shorts reuse the hook line «قصة صحيحة.. في البخاري ومسلم.» after S1/S5; end card cites Ahmad 11133.

## Web checks
- **3a: kept, fixed.** Musnad Ahmad 11133, graded صحيح (HadeethEnc; al-Albani). v2 lacked its condition «ليس فيها إثم ولا قطيعة رحم». https://hadeethenc.com/ar/browse/hadith/5100 https://hadithprophet.com/hadith-15299.html https://surahquran.com/Hadith-96866.html
- **3b: kept.** Fath al-Bari on Bukhari 3465: «لعلهم كانوا يطلبون زيادة على سد الرمق وهذا أولى». "Not from hunger" is the answer he rejects, so the creed reviewer's wording is back. https://hadithprophet.com/hadith-34159.html
- **3c: no correction.** Letters and vowels equal quran.com; code points equal quranenc.com. Exact string: ﴿إِنَّ ٱلَّذِينَ ءَامَنُواْ وَعَمِلُواْ ٱلصَّٰلِحَٰتِ إِنَّا لَا نُضِيعُ أَجۡرَ مَنۡ أَحۡسَنَ عَمَلًا﴾ https://quran.com/18/30/tafsirs https://quranenc.com/km/browse/english_yacob/18/30

## v3 checklist (long, parents short, worker short)
- ✅✅✅ Authentic sources, quotes exact, imagination marked
- ✅✅✅ Nobody depicted; Quran text only
- ✅✅✅ No fatwa, sect, politics or mockery
- ✅✅✅ No share request
- ✅✅✅ Reviews resolved
- ✅✅✅ Clear hook at once
- ✅✅✅ 3rd-grade words
- ✅✅✅ Names or numbers in the hook
- ✅✅✅ Relatable
- ✅✅✅ Not boring
- ✅✅✅ No fluff
- ✅✅✅ Open loops paid off
- ✅✅ Shorts stand alone

**Length:** 1,154 voiced words: 10:02 at 115 wpm, 10:05 with its extra line breaks. v2 (1,145, 9:57) was already in range, so nothing was cut. Shorts: 2:02 and 2:06.

**Build:** the 09:30 `/home/claude/build/sermon/episodes/long02_make.py` resolves every lookup on v3; its line files and long02.yml equal a fresh build from v3. Its card ref still omits Ibn Umar and «وبعض ألفاظه من البخاري (2215، 2333، 3465، 5974)» (hadith fix 8).

**v3: APPROVED.** `/home/claude/test/islamic/review/long02/script_v3.md`
