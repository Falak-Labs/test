// "You waved back at the wrong person" (the approved pilot, Dec 27 2026). The model for new videos.
export default {
  en: {set:'park', sfx:[[3,'pop'],[5,'thud'],[7,'ship'],[14,'horn'],[16,'coo'],[21,'whoa'],[25,'slide']], hero:'Male_Adult_13', sets:{ship:'harbour'},
    captions:["if you {o:wave} back","at someone waving","{r:behind} you","most people pretend","they're fixing {b:hair}","{r:weak}","nobody fixes hair","with a {r:full} wave","that was a wave","for a {b:ship}","leaving the harbour","you need {y:three} moves","{y:one}","that arm stays {g:up}","it lives there","{y:two}","wave at a {b:bus}","then a {b:pigeon}","{y:three}","{o:wave} until strangers","feel {r:rude}","now {y:thirty} people","are waving {g:back}","you're not {r:wrong}","you're a {g:parade}","your arm will","{r:die} tonight","that still beats","what happens"],
    shots:[[0,'open'],[3,'fix'],[5,'weak'],[6,'bigwave'],[8,'ship'],[11,'three'],[12,'stays'],[14,'lives'],[15,'bus'],[17,'pigeon'],[18,'rude'],[21,'crowd'],[23,'parade'],[25,'die'],[27,'beats'],[28,'loop']]},
  ar: {set:'mall', sfx:[[4,'pop'],[7,'thud'],[18,'pop'],[22,'whoa'],[24,'pop'],[27,'thud']], hero:'Male_Adult_21', extra:'Male_Adult_19',
    captions:["إذا {o:لوحت}","لواحد بكل حماس","وطلع يسلم","على اللي {r:وراك}","أغلب الناس","يسوون نفسهم","يعدلون {b:الشماغ}","{r:غلط}","المول كله {r:شافك}","اتبع {y:ثلاث} خطوات","{y:أولاً}","لا تنزل {b:يدك}","{r:أبداً}","اللي ينزل يده","{o:يعترف}","{y:ثانياً}","{o:سلم} على الكل","حتى {b:المانيكان}","{y:ثالثاً}","امش ببطء","وكأنك {g:عريس}","لين المول كله","{g:يلوح} لك","ويجيك واحد","يطلب منك {b:وظيفة}","الحين إنت","مو {r:محرج}","إنت {g:مسؤول}","بس لا ترد","على {o:آخر} واحد","لأن"],
    shots:[[0,'open'],[2,'friend'],[4,'fix'],[7,'weak'],[8,'stare'],[9,'three'],[10,'stays'],[13,'lives'],[15,'bigwave'],[17,'dummy'],[18,'parade'],[21,'crowd'],[23,'cv'],[25,'beats'],[28,'loop']]},
  async stage(api){
    const {V, look, face, put, person, crowdOf, handOf, theBus, bird, cv, mat, T} = api;
    const H = await person(V.hero), W = await person('Female_Adult_01','female'), F = await person('Male_Adult_01'), M = await person('Male_Adult_08'), B = await person('Business_Male_04');
    const crowd = await crowdOf(14, V.extra);
    const dummy = await person('Business_Female_02','female'); dummy.g.traverse(o => { if(o.isMesh) o.material = mat(0xf2f0ec, {roughness:.3}); });
    const P = new T.Vector3();
    const SHOTS = {
  // someone waves (back to us), hero waves back hard, the real friend stands behind hero
  open(u){ put(W,{x:-.62, z:1.35, ry:Math.PI-.15, clip:'wave_01'}); put(H,{x:.14, z:-.35, ry:-.12, clip:'wave_01', face:'happy', off:.3}); put(F,{x:-.22, z:-2.5, clip:'wave_01', face:'happy', off:1.1});
    look(.12, 1.62, 4.1-u*.12, -.04, 1.12, -.5, 38); },
  // the wave was for the person behind
  friend(u){ put(H,{x:.55, z:.5, ry:-.35, clip:'wave_01', face:u>.6?'shock':'happy'}); const k = Math.min(1,u/1.4);
    put(W,{x:-.9+k*.55, z:.9-k*2.3, ry:Math.PI, clip:k<1?'walk_neutral_01':'gestic_laugh_loud'}); put(F,{x:-.5, z:-2.0, clip:'wave_01', face:'happy'});
    look(.9, 1.6, 4.0, -.15, 1.1, -1.0, 37); },
  // "most people pretend they are fixing their hair"
  fix(u){ put(M,{x:0, z:0, ry:.3, clip:'idle_scratch_head_01', off:2.6, face:'side'}); look(.45, 1.62, 2.1-u*.1, 0, 1.46, 0, 36); },
  weak(u){ put(H,{clip:'idle_neutral_01', face:'flat'}); face(H, .8-Math.min(.12,u*.4), 28); },
  bigwave(u){ put(H,{clip:'wave_01', face:'happy', t:u*1.5}); look(-.5, .7, 2.5, 0, 1.45, 0, 42); },
  ship(u){ put(H,{x:-.35, z:.6, ry:-.15, clip:'wave_01', face:'happy', t:u*1.6}); look(.2, 1.5, 4.4-u*.2, .1, 1.25, -3, 46); },
  three(u){ put(H,{clip:'gestic_presentation_left_01', arm:'wave_01', face:'smug', t:u+.4}); look(0, 1.5, 2.3-u*.18, 0, 1.35, 0, 36); },
  stays(u){ put(H,{clip:'idle_look_around_01', arm:'wave_01', armT:.55, face:'flat'}); look(1.1, 1.35, 2.3, 0, 1.3, 0, 38); },
  lives(u){ put(H,{clip:'idle_neutral_01', arm:'wave_01', armT:.55, face:'smug'}); face(H, 1.25, 34, -.25, .1); },
  bus(u){ put(H,{x:.3, z:.6, ry:-.7, clip:'wave_01', face:'happy'}); theBus.visible = true; theBus.position.set(-3.4+u*3.4, 0, -3.2);
    look(1.0, 1.75, 4.3, 0, 1.25, -1.5, 40); },
  pigeon(u){ bird.visible = true; bird.position.set(.22,0,.6); bird.rotation.y = -.6; bird.userData.wing.rotation.z = u>.35 ? .9+Math.sin(u*14)*.45 : -.3;
    put(H,{x:-.45, z:-.3, ry:.35, clip:'wave_01', face:'duck'}); look(.6, .8, 2.7, -.05, .72, 0, 38); },
  rude(u){ put(H,{x:-.34, z:0, ry:Math.PI/2-.25, arm:'wave_01', face:'happy'}); const k = Math.max(0,u-1.4);
    put(M,{x:.34, z:0, ry:-Math.PI/2+.25, clip:'idle_nervous_01', arm:k>0?'wave_01':null, face:k>0?'flat':'shock'}); look(0, 1.6, 2.35-u*.12, 0, 1.5, 0, 36); },
  crowd(u){ put(H,{z:1.2, clip:'wave_01', face:'smug'});
    crowd.forEach((c,i) => put(c,{x:((i%4)-1.5)*1.05+(Math.floor(i/4)%2)*.45, z:-.4-Math.floor(i/4)*1.35, clip:'wave_01', off:i*.07, face:'happy'}));
    look(.6, 3.4+u*.2, 6.4+u*.3, 0, .8, -1.2, 40); },
  stare(u){ crowd.slice(0,11).forEach((c,i) => put(c,{x:((i%4)-1.5)*.9+(Math.floor(i/4)%2)*.4, z:-Math.floor(i/4)*1.1, clip:'idle_neutral_01', off:i*.3, face:i%3?'flat':'shock'}));
    look(0, 1.75, 4.6-u*.6, 0, 1.3, -.6, 36); },
  dummy(u){ put(dummy,{x:.5, z:-.1, ry:-.5, clip:'idle_neutral_01', t:0}); put(H,{x:-.45, z:.15, ry:.75, clip:'wave_01', face:u>.9?'duck':'happy'}); look(.05, 1.5, 3.0-u*.1, 0, 1.15, 0, 38); },
  parade(u){ const step = (a,o) => put(a,{clip:'walk_funny_01', arm:'wave_01', ...o}); step(H,{z:.6, face:'smug'});
    crowd.slice(0,9).forEach((c,i) => step(c,{x:((i%3)-1)*1.0+(i%2)*.15, z:-.9-Math.floor(i/3)*1.2, off:.33*(i%3)})); look(.25, .75+u*.05, 3.6, 0, 1.25, -.4, 44); },
  cv(u){ put(H,{x:-.3, ry:.5, clip:'walk_cool_01', t:u*.5, face:'smug'}); put(B,{x:.42, z:.1, ry:-1.1, clip:'gestic_presentation_left_01', face:'happy'});
    cv.visible = true; const h = handOf(B,'L'); cv.position.copy(h).add(P.set(-.05,.08,.05)); cv.rotation.set(-.2,-.4,.1); look(.1, 1.55, 2.6-u*.12, .02, 1.25, 0, 38); },
  die(u){ const k = Math.min(1,Math.max(0,u-.5)*1.4); put(H,{clip:'idle_nervous_01', arm: k<.5?'wave_01':null, armT:.55+Math.sin(u*38)*.03, face:'duck'}); look(.3, 1.5, 2.0, 0, 1.38, 0, 38); },
  beats(u){ put(H,{clip:'idle_neutral_01', arm:'wave_01', armT:.55, face:'smug'}); face(H, 1.0-u*.05, 30); }
    };
    return SHOTS;
  }};
