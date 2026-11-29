# Language review: long02 script_v1

**Verdict: PASS WITH FIXES.** Clean Najdi/Gulf dialect; nothing Egyptian or Levantine. Blockers: length under the 8:30 floor, likely TTS misreads that change the meaning, and lines that contradict the story.

## Findings

**Must fix** (Whisper read-back cannot catch 1–4 or 13: a misread homograph transcribes the same)

1. L122 → TTS can read «دين» as "religion", «هم» as "they" → «يمكن ديون.. يمكن مرض.. يمكن همّ ما يدري عنه أحد.»
2. L58, L62 → «ورفضت» / «ووافقت» can be voiced as "I refused / I agreed"; «شدة» is Fusha → «وهي ما رضت.» / «ورضت.. من كثر ما هي محتاجة.»
3. L41, L46 «القدح» → hard word; TTS may say القَدْح → «وطاسة الحليب بيده» / «والحليب بيده».
4. L59 «سنة» → may be read "sunnah" → «سَنة».
5. L70 → by ear: "he did not leave the haram" → «شوف. هو كان يقدر.. ومحد مانعه. بس تركه.. وهو قادر عليه.»
6. L71 → 17 words; «بس» sounds like "but" → end at «ولا أحد يدري.», then a new line «تتركه.. لأن الله يشوفك.»
7. L93 → two «قال:» in a row; the only quote with no gloss → open with «وردّ عليه الرجل:» instead, and add «يعني: لا.. ما أضحك عليك.»
8. L108 → the story's only «مال كثير» went to the worker (L94) → «ومو الفلوس. لو معهم مال الدنيا كله.. ما نفعهم داخل الغار.»
9. L48, L109 «ما شافها أحد» → his children, the cousin and the worker saw → «ما درى عنها أحد من الناس» / «ما سوّوها عشان الناس». Also L13 (see Hook).
10. L31 gloss → the quote says "righteous deeds", not "best deed" → «يعني: ما ينجّيكم من هالصخرة.. إلا إنكم تدعون الله.. بأعمالكم الصالحة.»
11. L51 gloss → repeats «فرّج» unexplained → add «.. وفكّنا من هالصخرة.» L126 → should echo the refrain of L72 and L97 → «قول: يا رب.. إذا كنت سوّيتها عشانك.. فرّج عني.»
12. L125 → Fusha → «وادعِ ربك بهالعمل.»
13. L110, L130 «برّ» → ambiguous for TTS → «بارّ بأمه وأبوه» / «بِرّ بأمك وأبوك».
14. L133 → gender clash with «عمل واحد» → «واحد منها يكفي.. تبدأ فيه.»

**Smaller**

15. L26 «وصاحوا» → "wept" in Najd → «وصرخوا».
16. Fusha forms → L11, L63 «محد» for «لا أحد»; L77 «وما بقى إلا الثالث»; L100 «ثالث مرة»; L20 «أساميهم»; L116 «وهنا اللي يخوّف»; L129 «اختار لك».
17. L47 «وصحوا» → TTS risk; who woke? → «وقاموا أمه وأبوه».
18. L94 «وساقه» → can be read "his leg" → «وساقها كلها قدامه.. وما ترك منها شي.»
19. L45 «رجليه» → «رجلينه». L46 → unmarked imagination → «تخيّل قلب الأب.. يتقطع.»
20. TTS spelling → «موية», «شِيبان», «تنسدّ», «أُجرته», L123 «وتدعي ربك». Split L14 and L48 in two. L136 → add pauses; end with «في يوم من الأيام.»
21. Hadith (flag only): keep the marks on «أَوَوُا», «يَتَضَاغَوْن», «قدمَيَّ», «أَدِّ إليَّ», above all «كنتُ فعلتُ» (else "You did"). L30: 12 words without a pause; add one after «الصخرة». L89's gloss lists animals from outside the quote.

**Fine:** واسطة، يدفّونها، عند روسهم، يصحّيهم، قول، للحين، شغّلها له، هالأعمال، رجولهم، شيبان كبار في السن. «يباتون» is real Saudi; «ينامون» is simpler. Every other gloss is correct.

## Hook

All six checklist points pass, but it opens on calm setup. Sharper (trapped by second 3, open loop by second 16):

ثلاثة رجال.. انحبسوا في غار.. وصخرة كبيرة سدّت عليهم الباب.
محد يدري عنهم.. ولا أحد يسمع صوتهم.
وما طلّعهم لا قوة.. ولا فلوس.. ولا واسطة.
طلّعهم ثلاثة أسرار. كل واحد منهم عنده سرّ.. بينه وبين الله.
وكل ما دعا واحد بسرّه.. تحركت الصخرة.
قصة صحيحة.. في البخاري ومسلم.
خلك معي للآخر.. لأن آخر سؤال فيها.. لك انت.

## Shorts

- S1 → the shock comes late → «عياله يبكون من الجوع.. والحليب بيده.. وما عطاهم. ليلة كاملة. ليش؟»
- S2 → no object after «وسدّت»; 19 words in one line → «هذا رجل من الأمم اللي قبلنا.. انحبس في غار.. هو واثنين معه.» / «صخرة كبيرة سدّت عليهم الباب.. فدعا الله بأحسن عمل سوّاه.»
- S3 → «وش ليلتك؟» is unclear by ear → «وانت.. وش عندك بينك وبين الله؟» Cut L53 here, or the short ends with them still trapped.
- S4 → no tension in the first 2 seconds → «أُجرة عامل واحد.. صارت إبل وبقر وغنم. تركها وراح.. ولمّا رجع.. لقاها كلها له. وش القصة؟»
- S5 → after S4, «هذا رجل» is heard as the worker → open with «واللي حفظها له.. رجل من الأمم اللي قبلنا..», then as the new S2.
- S6 → repeats L96 word for word → «وانفتحت الصخرة.. وطلعوا الثلاثة يمشون. وانت.. وش الحق اللي عليك؟»

With these, both join their block cleanly; each runs about 1:50–2:10.

## Length

- v1 voiced narration: **887 words**. At 105–115 wpm: **7:43–8:27**, under the 8:30 floor at every pace.
- Measured: long01's final cut is 1,038 words in 9:03 (114.8 wpm, same voice): plan on the fast end.
- **Missing: about 150 words** (148 to reach 9:00 at 115 wpm; 91 to clear 8:30).
- The fixes above add 25 words (912). The 16 core lines below add 133 → **1,045 words: 9:05 at 115 wpm, 9:30 at 110, 9:57 at 105**.

## Added lines (Saudi dialect; nothing added to any hadith)

**Core: 16 lines, 133 words.** If the take runs past 9:45, drop lines 13–15 first.

The trap, after L31 (pays off the hook's قوة / فلوس / واسطة):
1. شوف وش بقى معهم في الظلام. لا فلوس تنفع.. ولا اسم.. ولا أحد يعرفونه.
2. بقى شي واحد: أعمالهم.

Block A, after L48 (L49 «وبعدين قال:» stays):
3. وحنّا اليوم.. الأم تتصل.. ونقول: بعدين. والأب يبي مشوار.. ونقول: مشغولين.
4. وهذا.. وقف ليلة كاملة.. عشان ما يقطع نومهم.

Block B, after L71 (then L72 opens «وهالرجل.. قال نفس الدعاء:» in place of «وبعدين قال نفس الدعاء:»):
5. واليوم.. الحرام أقرب من كذا. في جوالك.. والباب مقفل.. ومحد يدري.
6. وتقدر. بس تتذكر كلمتين: «اتَّقِ اللَّهَ».. وتقفل الجوال.

Block C, after L96 (then L97 opens «وهالرجل.. قال نفس الدعاء:» in place of «وبعدين قال:»):
7. واليوم.. يمكن عندك حق لأحد.
8. راتب عامل متأخر.. ولّا سلف من صاحبك.. ولّا باقي حساب نسيته.
9. صاحبه ساكت.. بس الحق.. باقي عليك.

The rock opens, after L103 (the payoff is only 18 words in v1):
10. تخيّل أول ما طلعوا من الغار. هواء.. ونور.. وسماء مفتوحة فوقهم.
11. تخيّل كل واحد.. يطالع في الثاني. دخلوا ثلاثة.. وطلعوا ثلاثة.
12. والغار اللي كان مثل القبر.. صار وراهم.

Your rock, one line after each of L130, L131, L132:
13. اتصل عليهم الليلة.. بدون سبب.
14. اقفل بابه الليلة.. ولا تقول لأحد.
15. حوّله له.. قبل لا يطلبه.

Close, after L139 (before the last question):
16. وإذا ضاقت عليك الدنيا.. تذكّر: ثلاثة كانوا ورا صخرة.. وطلعوا يمشون.

**Reserve: 8 lines, 81 words (only if the take runs short)**

The trap, after L26:
- تخيّل السكوت اللي جا بعدها. ثلاثة رجال.. ولا واحد فيهم عنده كلمة.

The trap, after L27:
- تخيّل كل واحد فيهم.. يفكر في أهله. ينتظرونه.. وهو ما يدري بيرجع لهم ولّا لا.

Block A, after L46:
- تخيّل لو انت مكانه. تعبان من الطريق.. والنوم في عيونك.. وعيالك يبكون عند رجلينك.
- تخيّل. كان يقدر يحط الحليب جنبهم.. ويروح ينام. ومحد بيلومه.
- بس هو ما تحرّك.

Reflection, after L115 (needs the hadith reviewer's approval first):
- ولاحظ.. ولا واحد فيهم قال: أنا رجل صالح.
- كل واحد قال: يا رب.. إذا كنت سوّيتها عشانك.
- ما مدح نفسه.. ولا كبّر عمله. خلّى الحكم لله.
