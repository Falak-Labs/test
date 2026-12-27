// "A stranger hugs you: remember me?" (EN and AR, same staging). Dec 28 2026.
const ease = x => x<0?0:x>1?1:x*x*(3-2*x);
export default {
  en: {set:'park', hero:'Male_Adult_13', other:'Male_Adult_08',
    captions:["if a stranger {o:hugs} you","and says","{b:remember} me","and you have","{r:never} seen him","most people say","of {g:course}","{r:bad} idea","now he asks","so what's my {b:name}","survive it in {y:three} moves","{y:one}","call him {g:big} guy","if he's hurt","be {r:more} hurt","{y:two}","ask","do you remember {b:me}","stare until","he {o:doubts} it","{y:three}","make him call his {o:mom}","and ask who he is","soon he {r:forgets}","his own name","you're not {r:rude}","you're his only {g:friend}","just never hug","anyone","because"],
    shots:[[0,'hug'],[3,'stare'],[5,'nod'],[7,'stern'],[8,'ask'],[10,'three'],[11,'bigguy'],[13,'hurt'],[15,'nose'],[18,'doubt'],[20,'phone'],[23,'lost'],[25,'friends'],[27,'loop']],
    sfx:[[0,'thud'],[6,'pop'],[9,'whoa'],[11,'pop'],[15,'pop'],[20,'slide'],[23,'whistle']]},
  ar: {set:'mall', hero:'Male_Adult_21', other:'Male_Adult_19',
    captions:["إذا واحد {o:حضنك}","وقال","{b:عرفتني}","وإنت ما عمرك {r:شفته}","أغلب الناس يقولون","أفا عليك","{g:أكيد}","وهنا {r:انتهيت}","لأنه بيقول","طيب وش {b:اسمي}","الحل {y:ثلاث} خطوات","{y:أولاً}","لا تخمن","ناده يا {g:غالي}","وإذا زعل","صير إنت {r:أزعل} منه","{y:ثانياً}","اسأله","إنت {b:عرفتني}","وطالعه لين","{o:يشك} إنه يعرفك","{y:ثالثاً}","خله يدق على أهله","يسألهم هو {b:مين}","الحين هو اللي","ما يعرف {r:نفسه}","وإنت صرت","صاحبه {g:الوحيد}","بس لا تحضن","أحد {o:أبد}","لأن"],
    shots:[[0,'hug'],[3,'stare'],[4,'nod'],[7,'stern'],[8,'ask'],[10,'three'],[11,'bigguy'],[14,'hurt'],[16,'nose'],[19,'doubt'],[21,'phone'],[24,'lost'],[26,'friends'],[28,'loop']],
    sfx:[[0,'thud'],[6,'pop'],[9,'whoa'],[11,'pop'],[16,'pop'],[21,'slide'],[24,'whistle']]},
  async stage(api){
    const {V, look, face, put, person, crowdOf} = api;
    const H = await person(V.hero), S = await person(V.other), W = await person('Female_Adult_01','female'), B = await person('Business_Male_04');
    const watch = () => { put(W,{x:-1.5, z:-1.6, ry:.6, clip:'idle_nervous_01', face:'side'}); put(B,{x:1.5, z:-2, ry:-.6, face:'flat'}); };
    return {
      hug(u){ const k = ease(u/.5); put(H,{x:.18, ry:-.45, y:k*.12, clip:'idle_nervous_01', face:'shock'}); put(S,{x:-.9+k*.62, z:.05, ry:1.15, rx:k*.14, clip:'gestic_presentation_left_01', face:'happy'}); watch(); look(.3, 1.6, 3.2-u*.12, 0, 1.3, 0, 36); },
      stare(u){ put(S,{x:-.4, z:-.35, ry:.9, face:'happy'}); put(H,{face:'shock'}); face(H, 1.05-u*.05, 30); },
      nod(u){ put(H,{x:.35, ry:-.3, clip:'cheer_01', face:'happy'}); put(S,{x:-.45, ry:.6, clip:'gestic_laugh_loud', face:'happy'}); look(0, 1.55, 3.0-u*.1, 0, 1.3, 0, 38); },
      stern(u){ put(H,{face:'flat'}); face(H, 1.0-Math.min(.15,u*.3), 28); },
      ask(u){ put(S,{face:'smug'}); face(S, 1.1-u*.08, 30); },
      three(u){ put(H,{clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); watch(); look(0, 1.5, 2.4-u*.15, 0, 1.3, 0, 36); },
      bigguy(u){ put(H,{x:-.38, ry:.75, clip:'idle_neutral_01', arm:'wave_01', armT:u+.6, face:'happy'}); put(S,{x:.4, ry:-.75, face:'shock'}); watch(); look(.1, 1.55, 3.5-u*.12, 0, 1.3, 0, 38); },
      hurt(u){ put(H,{x:-.2, z:.35, ry:-.35, clip:'idle_look_around_01', t:.3, face:'duck'}); put(S,{x:.45, z:-.55, ry:-.5, clip:'gestic_shrug_01', face:'shock'}); look(.1, 1.55, 3.4-u*.1, 0, 1.3, 0, 36); },
      nose(u){ const k = ease(u/1.2); put(H,{x:-.5+k*.22, ry:1.35, rx:.1*k, face:'flat'}); put(S,{x:.45, ry:-1.35, face:'shock'}); look(0, 1.65, 3.4-u*.15, 0, 1.45, 0, 34); },
      doubt(u){ put(S,{clip:'idle_scratch_head_01', face:'side', t:u+1}); face(S, 1.35-u*.08, 34); },
      phone(u){ put(S,{x:.3, ry:-.25, clip:'cell_phone_textmessage', face:'duck'}); put(H,{x:-.55, z:-.15, ry:.55, clip:'idle_look_around_01', face:'smug'}); look(.1, 1.55, 3.5-u*.1, 0, 1.25, 0, 38); },
      lost(u){ put(S,{x:.15, ry:u*1.6, rx:.18, clip:'idle_scratch_head_01', face:'shock'}); put(H,{x:-1.0, z:-.8, ry:.8, face:'side'}); watch(); look(.6, 1.9, 3.4, 0, 1.1, 0, 38); },
      friends(u){ put(H,{x:-.3, ry:.15, face:'happy', arm:'wave_01'}); put(S,{x:.32, ry:-.2, rz:.12, clip:'idle_neutral_01', face:'happy'}); watch(); look(0, 1.55, 3.0-u*.12, 0, 1.3, 0, 38); },
    };
  }};
