// Long story (Dec 30 2026): you stand behind a man who is only reading a sign, and the whole city queues behind you.
import {story} from './_story.js';
const BEATS = [
 ["You are queuing. / Very *politely.* / Behind a man reading a *sign.*", "وَاقِف بِالطَّابُور. / بْكُل *أَدَب.* / وَرَا رِجَّال يِقْرَا *لَوْحَة.*", "close H smug", "out"],
 ["It is not a *queue.*", "وْهُو أَصْلًا مُو *طَابُور.*", "pair N flat H smug", "out"],
 ["But you do not know *that.*", "بَس إِنْتَ ما *تِدْرِي.*", "close H happy", "out"],
 ["You saw one man standing *still.*", "شِفْت رِجَّال وَاقِف ما *يِتْحَرَّك.*", "solo N look flat", "out"],
 ["And your legs did the *rest.*", "وْرِجِلَيْنَك سَوَّت *البَاقِي.*", "walk H smug", "out"],
 ["A lady stops behind *you.*", "وَقَّفَت وَرَاك *وَحْدَة.*", "pair L flat H happy", "out"],
 ["She asks, / is this the *line?*", "تِسْأَل: / هَذَا *الطَّابُور؟*", "close L side say=L:1", "out"],
 ["You could say, I do not *know.*", "كَان تِقْدَر تْقُول: ما *أَدْرِي.*", "close H worried", "out"],
 ["You say, / yes, it is moving *fast* today.", "بَس قِلْت: / إِيه، وِاليُوم يِمْشِي *بْسُرْعَة.*", "close H smug say=H:1", "out"],
 ["It has not moved *once.*", "وْهُو ما تْحَرَّك وَلَا *مَرَّة.*", "close N flat", "out"],
 ["Now there are *two* of you.", "وِالحِين صِرْتُوا *اِثْنَيْن.*", "pair H smug L happy", "out"],
 ["Two people is not a *queue.*", "وَاثْنَيْن مُو *طَابُور.*", "close H flat", "out"],
 ["Then a third one *comes.*", "بَعْدِين جَا *الثَّالِث.*", "walk W flat", "out"],
 ["Three people is an *event.*", "وِالثَّلَاثَة صَارُوا *حَدَث.*", "crowd stare", "out"],
 // the queue grows
 ["By the tenth minute, there are *forty.*", "بَعْد عَشِر دَقَايِق صَارُوا *أَرْبَعِين.*", "above stare", "out"],
 ["Nobody asks what it is *for.*", "وْمَا أَحَد سَأَل الطَّابُور حَق *إِيش.*", "crowd stare", "out"],
 ["Because you look like you *know.*", "لأَن شَكْلَك *فَاهِم.*", "close H smug", "out"],
 ["You have the face of a man who checked *online.*", "وَجْهَك وَجْه وَاحِد *مِتْأَكِّد* مِن الإِنْتَرْنِت.", "close H smug", "out"],
 ["The lady tells the man behind *her.*", "الحَرْمَة قَالَت لِلِّي *وَرَاهَا.*", "pair L happy W flat", "out"],
 ["She says, / I hear they are *limited.*", "تْقُول: / سِمِعْت إِن الكِمِّيَّة *مَحْدُودَة.*", "close L worried say=L:1", "out"],
 ["He says, / limited *what?*", "يْقُول: / كِمِّيَّة *إِيش؟*", "close W side say=W:1", "out"],
 ["She says, / *exactly.*", "تْقُول: / *بِالضَّبْط.*", "close L smug say=L:1", "out"],
 ["He calls his *wife.*", "دَق عَلَى *زَوْجْتَه.*", "phone W shock", "out"],
 ["He says, / come now, and bring a *chair.*", "يْقُول: / تَعَالِي الحِين، وْجِيبِي *كُرْسِي.*", "close W worried say=W:1", "out"],
 ["His wife comes with a chair and a *blanket.*", "وْجَت زَوْجْتَه وْمَعْهَا كُرْسِي *وْبَطَّانِيَّة.*", "pair W happy L worried", "out"],
 ["She brings her sister, and her sister brings the whole *family.*", "وْجَابَت مَعْهَا أُخْتَهَا، وْأُخْتَهَا جَابَت العَائِلَة *كِلَّهَا.*", "crowd walk", "out"],
 // trying to leave
 ["You want to go *home.*", "تِبِي تِرْجَع *البِيت.*", "close H worried", "out"],
 ["But if you leave, you are the man who left the *front.*", "بَس لَو طِلِعْت، إِنْت اللِّي تَرَك *أَوَّل* الطَّابُور.", "close H shock", "out"],
 ["People would remember *that.*", "وِالنَّاس ما *تِنْسَاهَا.*", "crowd stare", "out"],
 ["So you use three *moves.*", "فَطَبِّق ثَلَاث *خَطَوَات.*", "solo H show smug", "out"],
 ["Step one. / Look at your *watch.*", "الأُولَى: / طَالِع *السَّاعَة.*", "close H flat", "out"],
 ["The whole line looks at *theirs.*", "الطَّابُور كِلَّه طَالَع *سَاعَاتَه.*", "crowd stare", "out"],
 ["Step two. / Say, this is taking *forever.*", "الثَّانْيَة: / قُول: طَوَّلُوا *مَرَّة.*", "close H angry say=H:1", "out"],
 ["The man behind shouts, / *disgrace!*", "وَاحِد وَرَا صَارَخ: / *فَضِيحَة!*", "close W angry say=W:1", "out"],
 ["Now they are *angry.* / And you are their *leader.*", "وِالحِين *مْعَصِّبِين.* / وْإِنْتَ *كَبِيرْهُم.*", "crowd cheer", "out"],
 ["Step three. / Walk away for a *coffee.*", "الثَّالْثَة: / رُوح جِيب *قَهْوَة.*", "leave H smug", "out"],
 ["The lady says, / I will hold your *place.*", "الحَرْمَة تْقُول: / أَنَا أَحْفَظ لَك *مَكَانَك.*", "close L happy say=L:1", "out"],
 ["There is no way *out.*", "مَا فِيه *مَهْرَب.*", "close H shock", "out"],
 // the man with the sign
 ["The man in front finally turns *around.*", "الرِّجَّال اللِّي قِدَّامَك أَخِيرًا *لَف.*", "pair N side H worried", "out"],
 ["He sees two hundred *people.*", "وْشَاف مِيتِين *وَاحِد.*", "above stare", "out"],
 ["He asks, / what are you all waiting *for?*", "يِسْأَل: / إِنْتُو تِنْتِظْرُون *إِيش؟*", "close N worried say=N:1", "out"],
 ["This is your chance to tell the *truth.*", "وْهَذِي فُرْصَتَك تْقُول *الصِّدِق.*", "close H worried", "out"],
 ["You say, / sir, no *cutting.*", "قِلْت: / يَا أَخِي، لَا *تِتْخَطَّى.*", "close H angry say=H:1", "out"],
 ["He was here *first.*", "وْهُو أَصْلًا جَا *قَبْلَك.*", "close N shock", "out"],
 ["He was here before *everyone.*", "وْقَبْل *الكِل.*", "crowd stare", "out"],
 ["Now he has to go to the *back.*", "وِالحِين لَازِم يِرْجَع *لِلْآخِر.*", "leave N flat", "out"],
 ["And he *goes.*", "وْرَاح *فِعْلًا.*", "close H shock", "out"],
 ["He asks the last lady, / what is it *for?*", "وْسَأَل آخِر وَحْدَة: / حَق *إِيش؟*", "pair N worried L happy say=N:1", "out"],
 ["She says, / I am not sure, but it is *worth* it.", "تْقُول: / ما أَدْرِي، بَس *يِسْتَاهِل.*", "close L smug say=L:1", "out"],
 // business arrives
 ["By noon, a man is selling *water.*", "عَلَى الظُّهْر، طِلِع وَاحِد يِبِيع *مُوَيَة.*", "counter C happy H worried", "out"],
 ["He says, / cold water for the *heroes.*", "يْقُول: / مُوَيَة بَارْدَة *لِلْأَبْطَال.*", "close C happy say=C:1", "out"],
 ["Then a tent. / Then a second *tent.*", "وْبَعْدِين خِيمَة. / وْخِيمَة *ثَانْيَة.*", "above walk", "out"],
 ["A man is giving out *numbers.*", "وْوَاحِد يْوَزِّع *أَرْقَام.*", "solo B show smug", "out"],
 ["He does not work *anywhere.*", "وْهُو ما يِشْتِغِل عِنْد *أَحَد.*", "close B smug", "out"],
 ["You get number *one.*", "وْإِنْتَ أَخَذْت رَقَم *وَاحِد.*", "close H happy", "out"],
 ["You feel something *new.*", "وْحَسِّيت بْشَي *جَدِيد.*", "close H smug", "out"],
 ["For the first time in your life, you are *winning.*", "أَوَّل مَرَّة فِي حَيَاتَك تِكُون *الأَوَّل.*", "solo H cheer happy", "out"],
 ["You did not even have to *try.*", "وْمِن غِير *تَعَب.*", "close H laugh", "out"],
 // family
 ["Your mother calls *you.*", "أُمَّك *دَقَّت* عَلَيْك.", "phone H worried", "out"],
 ["She says, / where have you been all *day?*", "تْقُول: / وِينَك مِن *الصُّبْح؟*", "phone L angry say=L:1", "room"],
 ["You say, / I am number *one.*", "قِلْت: / أَنَا رَقَم *وَاحِد.*", "close H smug say=H:1", "out"],
 ["There is a long *silence.*", "سَكَتَت *شْوَي.*", "close L side", "room"],
 ["Then she says, / save me number *two.*", "وْبَعْدِين قَالَت: / اِحْجِز لِي رَقَم *اِثْنَيْن.*", "close L happy say=L:1", "room"],
 ["She arrives with your *aunts.*", "وْجَتْك وْمَعْهَا *خَالَاتَك.*", "pair L happy H worried", "out"],
 ["Now you cannot leave for *legal* reasons.", "وِالحِين مُسْتَحِيل *تِطْلَع.*", "close H duck", "out"],
 // night
 ["Night *falls.*", "وْجَا *اللِّيل.*", "above lie", "out"],
 ["People are sleeping on the *pavement.*", "النَّاس نَامَت عَلَى *الرَّصِيف.*", "above lie", "out"],
 ["The man with the sign sleeps next to *you.*", "وْرَاعِي اللُّوحَة نَايِم *جَنْبَك.*", "pair N flat H flat", "out"],
 ["He whispers, / I was only *reading.*", "يِهْمِس: / أَنَا كِنْت بَس *أَقْرَا.*", "close N worried say=N:1", "out"],
 ["You whisper, / do you think I do not *know?*", "وْقِلْت لَه: / تَحْسِبْنِي ما *أَدْرِي؟*", "close H flat say=H:1", "out"],
 ["He says, / then why are you *here?*", "يْقُول: / أَجَل لِيش *قَاعِد؟*", "close N side say=N:1", "out"],
 ["You say, / I have number *one.*", "قِلْت: / مَعِي رَقَم *وَاحِد.*", "close H smug say=H:1", "out"],
 ["He thinks about *it.* / Then he asks for your *number.*", "فَكَّر *شْوَي.* / وْبَعْدِين طَلَب *رَقَمَك.*", "close N smug", "out"],
 ["He offers you a lot of *money.*", "وْعَرَض عَلَيْك فْلُوس *كْثِيرَة.*", "table N happy H shock", "out"],
 ["You say, / it is not for *sale.*", "قِلْت: / الرَّقَم مُو *لِلْبِيع.*", "close H angry say=H:1", "out"],
 // television
 ["In the morning, the news *arrives.*", "الصُّبْح، وَصْلَت *الأَخْبَار.*", "pair L happy H shock", "out"],
 ["The reporter says, / thousands are here for something very *special.*", "المُذِيعَة تْقُول: / آلَاف جَايِين لِشَي *مِمَيَّز.*", "close L happy say=L:1", "out"],
 ["She holds the microphone to *you.*", "وْحَطَّت المَايْك *قِدَّامَك.*", "pair L happy H worried", "out"],
 ["She asks, / what made you come so *early?*", "تِسْأَل: / وِش خَلَّاك تِجِي *بَدْرِي؟*", "close L smug say=L:1", "out"],
 ["You look into the *camera.*", "طَالَعْت فِي *الكَامِيرَا.*", "close H worried", "out"],
 ["You say, / when you know, you *know.*", "وْقِلْت: / اللِّي يِعْرِف، *يِعْرِف.*", "close H smug say=H:1", "out"],
 ["The crowd goes *wild.*", "النَّاس *اِنْجَنَّت.*", "crowd cheer", "out"],
 ["Someone at home sees you and runs out the door in his *slippers.*", "وْوَاحِد شَافَك فِي التِّلْفِزْيُون وْطِلِع يِرْكِض *بِالشِّبْشِب.*", "run W happy", "out"],
 ["Three more cities start *queuing.*", "وْثَلَاث مُدُن ثَانْيَة بَدَت *تُطَابِر.*", "above cheer", "out"],
 ["They do not know for *what.*", "وْمَا يِدْرُون عَلَى *إِيش.*", "crowd stare", "out"],
 ["A man queues at a closed *door.*", "وَاحِد وَاقِف عِنْد بَاب *مْسَكَّر.*", "solo W idle flat", "room"],
 ["Behind him there are six *hundred.*", "وْوَرَاه سِت *مِيَّة.*", "above stare", "room"],
 // the company
 ["Then a company calls the man with *numbers.*", "بَعْدِين شَرِكَة دَقَّت عَلَى أَبُو *الأَرْقَام.*", "phone B shock", "room"],
 ["They want to sell something to the *queue.*", "يَبُون يْبِيعُون شَي *لِلطَّابُور.*", "close B happy", "room"],
 ["The problem is they have nothing to *sell.*", "المُشْكِلَة ما عِنْدْهُم شَي *يْبِيعُونَه.*", "close B worried", "room"],
 ["So the boss comes to see *you.*", "فَجَاك المُدِير *بْنَفْسَه.*", "walk B smug", "out"],
 ["He says, you started this. / What do they *want?*", "يْقُول: إِنْت اللِّي بَدِيتْهَا. / وِش *يَبُون؟*", "close B worried say=B", "out"],
 ["You have been here for two *days.*", "وْإِنْتَ لَك يُومَيْن *وَاقِف.*", "close H flat", "out"],
 ["You know exactly what people *want.*", "وْعَارِف بِالضَّبْط وِش *يَبُون.*", "close H smug", "out"],
 ["You say, / a place to *sit.*", "قِلْت: / مَكَان *يِقْعِدُون* فِيه.", "close H duck say=H:1", "out"],
 ["He writes it down like it is *gold.*", "كَتَبْهَا كَأَنَّهَا *ذَهَب.*", "close B happy", "out"],
 ["By evening, they sell ten thousand small *chairs.*", "عَلَى المَغْرِب بَاعُوا عَشَرَة آلَاف *كُرْسِي.*", "above cheer", "out"],
 ["The chairs have your *face* on them.", "وْكُل كُرْسِي عَلِيه *صُورَتَك.*", "close H shock", "out"],
 ["A baby in the line is learning to walk, and he walks to the back and *waits.*", "وْفِيه بَزِر فِي الطَّابُور تْعَلَّم يِمْشِي، وْأَوَّل ما مِشَى رَاح *لِلْآخِر.*", "pair L happy H shock", "out"],
 ["Your neighbour is *jealous.*", "وْجَارَك مِن القَهَر بِيِنْفِجِر.", "close N angry", "out"],
 ["So he starts his own *queue.*", "فَسَوَّى لَه طَابُور *لِحَالَه.*", "solo N show smug", "out"],
 ["Nobody *comes.*", "بَس مَا أَحَد *جَاه.*", "close N worried", "out"],
 ["He waves at people. / They think he is *crazy.*", "يْلَوِّح لِلنَّاس. / وْيِحْسِبُونَه *مَجْنُون.*", "solo N wave worried", "out"],
 ["Then he comes and stands in *yours.*", "وْآخِر شَي جَا وْوَقَف فِي *طَابُورَك.*", "pair N flat H smug", "out"],
 // the mayor
 ["On the third day, the mayor *comes.*", "وْفِي اليُوم الثَّالِث جَا *العُمْدَة.*", "walk B happy", "out"],
 ["He says, / the city is proud of this *queue.*", "يْقُول: / المَدِينَة فَخُورَة بْهَذَا *الطَّابُور.*", "close B happy say=B:1", "out"],
 ["He brings giant *scissors.*", "وْمَعَه مَقَص *كِبِير.*", "close H shock", "out"],
 ["He says, / the first in line will open *it.*", "يْقُول: / أَوَّل وَاحِد هُو اللِّي *يِفْتِتِحَه.*", "pair B happy H worried say=B:1", "out"],
 ["Open *what?*", "يِفْتِتِح *إِيش؟*", "close H shock", "out"],
 ["There is nothing at the *front.*", "قِدَّام الطَّابُور *ما فِيه شَي.*", "close H worried", "out"],
 ["There is only the *sign.*", "مَا فِيه إِلَّا *اللُّوحَة.*", "close H shock", "out"],
 ["The same sign the man was *reading.*", "نَفْس اللُّوحَة اللِّي كَان *يِقْرَاهَا.*", "close N side", "out"],
 ["You finally read *it.*", "وْأَخِيرًا *قِرِيتْهَا.*", "close H flat", "out"],
 ["It says, wet *paint.*", "مَكْتُوب: اِنْتِبِه، البُويَة *ما نِشْفَت.*", "close H duck", "out"],
 ["Three days. / Forty *thousand* people.", "ثَلَاث أَيَّام. / وْأَرْبَعِين *أَلْف* وَاحِد.", "above stare", "out"],
 ["For wet *paint.*", "عَشَان *بُويَة.*", "close H shock", "out"],
 // the ending
 ["The mayor says, / tell them what is *inside.*", "العُمْدَة يْقُول: / قُول لَهُم وِش *جُوَّا.*", "close B smug say=B:1", "out"],
 ["The whole city holds its *breath.*", "المَدِينَة كِلَّهَا حَبَسَت *نَفَسْهَا.*", "crowd stare", "out"],
 ["You could tell the truth and go *home.*", "تِقْدَر تْقُول الصِّدِق وْتِرْجَع *البِيت.*", "close H worried", "out"],
 ["You say, / it is for the second *floor.*", "قِلْت: / هَذَا بَس الدُّور *الأَوَّل.*", "close H smug say=H:1", "out"],
 ["The people *cheer.*", "النَّاس *صَفَّقَت.*", "crowd cheer", "out"],
 ["They pick up their chairs and move two steps to the *left.*", "شَالُوا كَرَاسِيهُم وْتْحَرَّكُوا خَطْوَتِين *يِسَار.*", "above walk", "out"],
 ["And they sit down *again.*", "وْقَعَدُوا مَرَّة *ثَانْيَة.*", "above stare", "out"],
 ["Your mother says she has never been so *proud.*", "أُمَّك تْقُول: عُمْرِي ما *اِفْتَخَرْت* فِيك كِذَا.", "close L happy say=L", "out"],
 ["That evening, you slip away through the *crowd.*", "وْفِي اللِّيل اِنْسَلِّيت مِن *الزَّحْمَة.*", "leave H smug", "out"],
 ["Nobody *notices.*", "وْمَا أَحَد *اِنْتِبَه.*", "close H happy", "out"],
 ["You walk into a quiet *street.*", "وْدَخَلْت شَارِع *هَادِي.*", "walk H happy", "out"],
 ["You stop to tie your *shoe.*", "وْوَقَّفْت تِرْبُط *جَزْمَتَك.*", "solo H look smug", "out"],
 ["Someone stops behind *you.*", "وْوَاحِد وَقَّف *وَرَاك.*", "pair W flat H worried", "out"],
 ["He asks, / is this the *line?*", "وْيِسْأَل: / هَذَا *الطَّابُور؟*", "close W side say=W:1", "out"],
 ["Do not say *yes.*", "لَا تْقُول *إِيه.*", "close H shock", "out"],
 ["You say, / *yes.*", "قِلْت: / *إِيه.*", "close H smug say=H:1", "out"],
];
const video = story(BEATS);
// the sign itself: in the first picture (the man reads it, you stand behind him) and in the reveal near the end
const base = video.stage;
video.stage = async api => {
  const shots = await base(api);
  const {T, V, LANG, scene, look, face, put, person, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), N = await person(V.extra || 'Male_Adult_01'), Q = await person('Female_Adult_01','female');
  const c = document.createElement('canvas'); c.width = 512; c.height = 360; const q = c.getContext('2d');
  q.fillStyle = '#ffd21f'; q.fillRect(0,0,512,360); q.strokeStyle = '#111016'; q.lineWidth = 18; q.strokeRect(20,20,472,320);
  q.fillStyle = '#111016'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.direction = LANG==='ar' ? 'rtl' : 'ltr';
  q.font = LANG==='ar' ? '800 130px Tajawal' : '800 112px Poppins';
  (LANG==='ar' ? ['انتبه','بوية!'] : ['WET','PAINT']).forEach((t,i) => q.fillText(t, 256, 118+i*140, 440));
  const tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace;
  // in the first picture the writing is too small to read, so the end is not given away
  const c2 = document.createElement('canvas'); c2.width = 512; c2.height = 360; const g = c2.getContext('2d');
  g.fillStyle = '#ffd21f'; g.fillRect(0,0,512,360); g.strokeStyle = '#111016'; g.lineWidth = 18; g.strokeRect(20,20,472,320); g.fillStyle = '#4a4636';
  for(let i=0;i<7;i++) for(let x=60;x<430;x+=70+(i*31+x)%23) g.fillRect(x, 58+i*38, 46+(i*17+x)%20, 11);
  const fine = new T.CanvasTexture(c2); fine.colorSpace = T.SRGBColorSpace;
  const sign = new T.Group(); scene.add(sign);
  mesh(box(.9,.64,.05), mat(0x333a44), 0,1.75,0, sign); const face2 = mesh(new T.PlaneGeometry(.86,.6), new T.MeshBasicMaterial({map:tex, color:0xd0d0d0}), 0,1.75,.03, sign, false);
  mesh(cyl(.035,.035,1.45), mat(0x333a44), 0,.72,0, sign);
  for(const k of Object.keys(shots)){ const f = shots[k]; shots[k] = u => { sign.visible = false; f(u); }; }
  const at = t => 'b' + BEATS.findIndex(b => b[0] === t);
  // hide the story's own table, counter and phone by drawing an empty beat first, then stage this picture
  const own = (t, draw) => { const k = at(t), f = shots[k]; shots[k] = u => { f(u); scene.children.forEach(o => { if(o.getObjectByName('Bip01_Head')) o.visible = false; }); for(const a of [H,N,Q]) a.g.visible = false; sign.visible = true; draw(u); }; };
  own(BEATS[0][0], u => { face2.material.map = fine; sign.position.set(-.5,.5,-1.5); sign.rotation.y = .25;
    put(N,{x:-.55, z:-.75, ry:Math.PI+.5, face:'flat', clip:'idle_scratch_head_01', t:u+1});
    put(H,{x:.27, z:.65, ry:-.12, face:'smug'}); put(Q,{x:.95, z:-.55, ry:-.4, face:'flat', off:.8});
    look(.1, 1.72, 2.85-Math.min(u,3)*.1, -.08, 1.5, -.3, 40); });
  for(const t of ['There is only the *sign.*','It says, wet *paint.*']) own(t, u => { face2.material.map = tex; sign.position.set(0,.34,0); sign.rotation.y = 0;
    put(H,{x:-.22, z:.3, ry:.15, face:'shock'}); look(0, 1.8, 2.9-Math.min(u,2)*.12, 0, 1.75, 0, 36); });
  return shots; };
export default video;
