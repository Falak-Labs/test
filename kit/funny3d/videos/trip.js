// "You tripped over nothing" (EN) / "you fell and made it a site inspection" (AR). Dec 27 2026.
const ease = x => x<0?0:x>1?1:x*x*(3-2*x);
export default {
  en: {set:'park', hero:'Male_Adult_13',
    captions:["if you {o:trip}","over nothing","in front of {r:strangers}","most people","glare at the {b:floor}","{r:don't}","the floor is {g:innocent}","and they all checked","save it in {y:three} moves","{y:one}","turn the stumble","into a {g:jog}","{y:two}","trip again","with better form","{y:three}","yell knees {g:up}","soon the whole sidewalk","is {o:tripping} behind you","you're not {r:clumsy}","you're a {g:class}","charge five dollars","no {o:refunds}","not even"],
    shots:[[0,'fall'],[3,'glare'],[5,'stern'],[6,'inspect'],[8,'three'],[9,'jog'],[12,'again'],[15,'yell'],[17,'domino'],[19,'proud'],[20,'conduct'],[21,'coins'],[23,'loop']],
    sfx:[[1,'thud'],[5,'pop'],[11,'whoa'],[14,'thud'],[16,'whistle'],[18,'thud'],[21,'coin']]},
  ar: {set:'mall', hero:'Male_Adult_21', extra:'Male_Adult_19',
    captions:["إذا {o:تكعبلت}","{r:وطحت} قدام الناس","أغلب الناس","يقومون بسرعة","ويطالعون {b:البلاط}","{r:غلط}","البلاط ما سوى شي","عندك {y:ثلاث} خطوات","{y:أولاً}","لا تقوم","إنت الحين {g:مرتاح}","{y:ثانياً}","دق على البلاط","وهز راسك {o:بأسف}","وقول","مين {b:ركب} هذا؟","{y:ثالثاً}","اطلب {b:متر}","وبعده عشرة","ومقاول","وراعي {g:شاي}","الحين ما أحد طاح","هذي {g:معاينة}","وإنت المهندس {g:المسؤول}","بس انتبه","وإنت {o:قايم}","لأن"],
    shots:[[0,'fall'],[2,'glare'],[5,'stern'],[6,'inspect'],[7,'three'],[8,'sofa'],[11,'tap'],[14,'stern'],[16,'coins'],[18,'domino'],[21,'lying'],[23,'proud'],[24,'conduct'],[26,'loop']],
    sfx:[[1,'thud'],[5,'pop'],[12,'thud'],[17,'pop'],[19,'whoa'],[23,'coin']]},
  async stage(api){
    const {V, look, face, put, person, crowdOf, mat, mesh, box, scene} = api;
    const H = await person(V.hero), M = await person('Male_Adult_08'), W = await person('Female_Adult_01','female'), B = await person('Business_Male_04'), C = await person('Construction_Male_07');
    const crowd = await crowdOf(10, V.extra);
    // a person lying face down, head towards the camera side
    const lie = (a, o) => put(a, {rx:1.5, y:.14, clip:'idle_neutral_01', ...o});
    return {
      fall(u){ const k = ease((u-.25)/.7); put(H,{z:-.2+k*.1, rx:k*1.45, y:k*.14, clip:k<1?'cheer_01':'idle_neutral_01', face:'shock'});
        put(W,{x:-.85, z:-1.6, ry:.35, clip:'idle_nervous_01', face:'shock'}); put(M,{x:.9, z:-2.2, ry:-.3, face:'side'});
        look(.9, 1.5-k*.2, 4.2-u*.1, 0, .95-k*.3, 0, 38); },
      glare(u){ put(M,{ry:.35, clip:'gestic_presentation_left_01', face:'flat', t:u+.5}); look(.5, 1.55, 2.2-u*.1, 0, 1.25, 0, 38); },
      stern(u){ put(H,{face:'flat'}); face(H, 1.0-Math.min(.15,u*.3), 28); },
      inspect(u){ const bow = ease(u/.5)*.75; [[-.7,.1,.6],[.0,-.7,0],[.75,.15,-.6]].forEach(([x,z,ry],i) => put([M,W,B][i],{x, z, ry, rx:bow, clip:'idle_look_around_01', off:i*.7, face:i===1?'side':'flat'}));
        look(.2, 2.0, 3.3-u*.1, 0, .9, -.1, 38); },
      three(u){ put(H,{clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(0, 1.5, 2.4-u*.15, 0, 1.3, 0, 36); },
      jog(u){ put(H,{ry:.15, z:-.8+u*.35, clip:'run_fast_01', t:u*.75, face:'smug'}); put(W,{x:-1.0, z:-1.2, ry:.8, clip:'idle_look_around_01'}); look(.4, 1.0, 3.4, 0, 1.15, -.1, 40); },
      again(u){ const k = ease((u-.4)/1.6); put(H,{rz:k*1.3, ry:u*3.4, y:k*.35, clip:'dancing_silly', face:'duck'}); put(B,{x:.95, z:-1.1, ry:-.6, clip:'gestic_presentation_left_01', face:'flat'});
        look(0, 1.4, 4.0-u*.2, .05, .95, 0, 40); },
      yell(u){ put(H,{clip:'cheer_01', face:'duck'}); face(H, 1.25, 34, .15, .05); },
      domino(u){ put(H,{z:1.3, clip:'run_fast_01', t:u*.6, face:'smug'});
        crowd.forEach((c,i) => { const k = ease((u - .15*i)/.5); put(c,{x:((i%3)-1)*1.15+(i%2)*.2, z:-.3-Math.floor(i/3)*1.3, rx:k*1.45, y:k*.14, clip:k<1?'cheer_01':'idle_neutral_01', off:i*.2, face:'shock'}); });
        look(.7, 3.2+u*.2, 6.0, 0, .5, -1.2, 40); },
      proud(u){ put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.05-u*.06, 30, .12); },
      conduct(u){ put(H,{ry:-.35, clip:'gestic_presentation_left_01', face:'happy', t:u*1.4});
        crowd.slice(0,8).forEach((c,i) => put(c,{x:((i%4)-1.5)*1.0, z:-1.6-Math.floor(i/4)*1.2, rx:.5+Math.sin(u*5+i)*.35, clip:'walk_funny_02', off:i*.2}));
        look(.3, 1.6, 3.6, 0, 1.0, -.6, 42); },
      coins(u){ put(H,{x:-.35, ry:.55, clip:'gestic_presentation_left_01', face:'smug', t:u+.3}); put(C,{x:.45, z:.05, ry:-.9, clip:'gestic_shrug_01', face:'side'});
        look(.1, 1.55, 2.8-u*.12, 0, 1.2, 0, 38); },
      sofa(u){ put(H,{x:1.05, ry:-.25, rz:1.42, y:.25, clip:'idle_look_around_01', face:'smug'}); put(W,{x:-.9, z:-1.2, ry:.5, clip:'idle_nervous_01', face:'side'});
        look(-.2, 1.5, 4.2-u*.15, 0, .5, 0, 46); },
      tap(u){ put(H,{x:.3, rx:.6+Math.sin(u*9)*.07, y:.05, clip:'idle_neutral_01', face:'side'}); put(M,{x:-.8, z:-.8, ry:.6, clip:'idle_look_around_01'});
        look(1.3, 1.5, 3.4-u*.1, .15, 1.0, .1, 42); },
      lying(u){ lie(H,{z:.5, face:'smug'}); lie(B,{x:-.95, z:-.4, off:.4}); lie(C,{x:.95, z:-.7, off:.8});
        crowd.slice(0,6).forEach((c,i) => lie(c,{x:((i%3)-1)*1.1, z:-2.2-Math.floor(i/3)*1.9, off:i*.2}));
        look(.2, 4.6-u*.25, 4.2, 0, 0, -.6, 42); },
    };
  }};
