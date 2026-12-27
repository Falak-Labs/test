// "You got into a stranger's car" (EN and AR, same staging, open car). Dec 28 2026.
const ease = x => x<0?0:x>1?1:x*x*(3-2*x);
export default {
  en: {set:'park', hero:'Male_Adult_13', driver:'Male_Adult_08',
    captions:["if you jump into a car","and the driver","is a total {r:stranger}","most people","say {o:sorry} and run","{r:wrong}","now you're","a very bad {r:thief}","use {y:three} moves","{y:one}","close the door and ask","why are you {o:late}","{y:two}","get angry","at the {b:air} conditioning","how many times","have I {r:told} you","{y:three}","don't tell him your {b:address}","say","you {g:know}","he thinks","and then he {o:apologizes}","tomorrow at {y:seven}","he's outside your house","you're not lost","you have a {g:driver}","just check the {b:plate} first","because"],
    shots:[[0,'jump'],[1,'both'],[3,'runaway'],[5,'thief'],[8,'three'],[9,'late'],[12,'ac'],[15,'yell'],[17,'addr'],[21,'think'],[22,'sorry'],[23,'morning'],[25,'chauffeur'],[27,'loop']],
    sfx:[[0,'thud'],[2,'whoa'],[4,'slide'],[10,'thud'],[14,'horn'],[20,'pop'],[24,'horn']]},
  ar: {set:'park', hero:'Male_Adult_21', driver:'Male_Adult_19',
    captions:["إذا ركبت سيارة","ولقيت السواق {r:غريب}","أغلب الناس","يقولون {o:آسف}","وينحاشون","{r:غلط}","كذا صرت","{r:حرامي} فاشل","طبق {y:ثلاث} خطوات","{y:أولاً}","سكر الباب وقول","ليش {o:تأخرت}","{y:ثانياً}","ازعل من {b:المكيف}","حر","كم مرة {r:أقول} لك","{y:ثالثاً}","لا تعلمه وين {b:بيتك}","قول","إنت {g:عارف}","بيسكت","ويفكر","{o:ويعتذر}","وبكرة الساعة {y:سبع}","بتلاقيه عند بابك","الحين إنت مو غلطان","إنت عندك {g:سواق}","بس شيك على {b:اللوحة}","قبل لا تركب","لأن"],
    shots:[[0,'jump'],[1,'both'],[2,'runaway'],[5,'thief'],[8,'three'],[9,'late'],[12,'ac'],[14,'yell'],[16,'addr'],[20,'think'],[22,'sorry'],[23,'morning'],[25,'chauffeur'],[27,'loop']],
    sfx:[[0,'thud'],[1,'whoa'],[4,'slide'],[10,'thud'],[14,'horn'],[19,'pop'],[24,'horn']]},
  async stage(api){
    const {T, V, scene, look, face, put, person, mat, mesh, box, cyl} = api;
    const H = await person(V.hero), D = await person(V.driver);
    // an open car, nose to the left, so both people stay in view
    const car = new T.Group(); scene.add(car); const paint = mat(0xe8b21e,{roughness:.35,metalness:.2}), dark = mat(0x222222);
    mesh(box(2.1,.5,.12), paint, 0,.55,.62, car); mesh(box(2.1,.5,.12), paint, 0,.55,-.62, car);
    mesh(box(.5,.52,1.3), paint, -1.0,.56,0, car); mesh(box(.3,.52,1.3), paint, 1.05,.56,0, car); mesh(box(2.1,.1,1.3), dark, 0,.33,0, car);
    for(const z of [-.6,.6]) mesh(box(.06,.62,.06), dark, -.82,1.1,z, car); mesh(box(.06,.06,1.26), dark, -.82,1.41,0, car);
    for(const x of [-.4,.4]) mesh(box(.5,.6,.1), mat(0x6b3b2a), x,.85,-.42, car);
    mesh(box(.04,.14,.3), mat(0xfff4c0), -1.27,.62,.35, car); mesh(box(.04,.14,.3), mat(0xfff4c0), -1.27,.62,-.35, car);
    for(const x of [-.78,.78]) for(const z of [-.66,.66]){ const w = mesh(cyl(.3,.3,.18), mat(0x1b1b1b), x,.3,z, car); w.rotation.x = Math.PI/2; const h = mesh(cyl(.13,.13,.2), mat(0xdddddd), x,.3,z, car); h.rotation.x = Math.PI/2; }
    // the house the driver waits outside of
    const house = new T.Group(); house.position.z = -2.2; scene.add(house);
    mesh(box(5,3.2,.3), mat(0xd9c3a0), 0,1.6,0, house); mesh(box(1.0,2.1,.05), mat(0x6e4326), .9,1.05,.18, house); for(const x of [-1.4,-.2]) mesh(box(.8,.8,.05), mat(0x9fd4ef), x,1.8,.18, house);
    const reset = () => { car.position.set(0,0,0); house.visible = false; };
    const drive = (o={}) => put(D,{x:-.36, y:-.3, ry:-.45, face:'flat', ...o});
    const ride = (o={}) => put(H,{x:.36, y:-.3, ry:-.55, face:'smug', ...o});
    const wide = (u,f=40) => look(.3, 2.2, 5.8-u*.18, 0, .95, 0, f);
    return {
      jump(u){ reset(); const k = ease(u/.55); drive({ry:-.9+k*.2}); ride({y:.55-k*.83, clip:k<1?'cheer_01':'idle_neutral_01', face:'happy', ry:-.3}); wide(u); },
      both(u){ reset(); drive({ry:.75, face:'shock'}); ride({ry:-.75, face:'shock'}); look(0, 1.75, 4.0-u*.14, 0, 1.25, 0, 34); },
      runaway(u){ reset(); drive({ry:.5, face:'side'}); put(H,{x:.3+u*.25, z:1.3+u*.45, ry:.35, clip:'run_fast_01', face:'shock'}); look(.6, 1.9, 6.2, .3, 1.05, .4, 36); },
      thief(u){ reset(); ride({ry:0, face:'shock'}); face(H, 1.15-Math.min(.15,u*.2), 30); },
      three(u){ reset(); drive({face:'side'}); ride({ry:-.15, clip:'gestic_presentation_left_01', t:u+.4}); look(.6, 1.75, 3.4-u*.14, .3, 1.28, 0, 34); },
      late(u){ reset(); drive({ry:.7, face:'shock'}); ride({x:.27, ry:-.9, rz:.12, clip:'gestic_talk_neutral_01', face:'flat'}); look(0, 1.8, 4.1-u*.12, 0, 1.25, 0, 34); },
      ac(u){ reset(); drive({ry:.4, face:'side', clip:'idle_nervous_01'}); ride({ry:-.2, clip:'gestic_shrug_01', face:'duck', t:u+.5}); look(.4, 1.8, 4.0-u*.12, .1, 1.2, 0, 35); },
      yell(u){ reset(); ride({ry:0, clip:'gestic_talk_neutral_01', face:'duck'}); face(H, 1.25, 32, .2); },
      addr(u){ reset(); drive({ry:.55, face:'side'}); ride({x:.45, ry:-.2, rz:-.1, clip:'idle_neutral_01', face:'smug'}); look(.3, 1.85, 4.1-u*.1, .05, 1.22, 0, 35); },
      think(u){ reset(); drive({ry:0, clip:'idle_scratch_head_01', face:'side', t:u+1}); face(D, 1.4-u*.08, 32); },
      sorry(u){ reset(); drive({ry:.85, rx:.22*ease(u/.5), face:'shock'}); ride({ry:-.8, face:'flat'}); look(0, 1.75, 4.0-u*.1, 0, 1.25, 0, 34); },
      morning(u){ reset(); house.visible = true; car.position.set(-1.35,0,-.5); put(D,{x:.2, ry:0, clip:'idle_neutral_01', arm:'wave_01', face:'happy'}); put(H,{x:.75, z:-1.5, ry:-.2, face:'shock'}); look(.3, 1.8, 4.6-u*.18, .05, 1.15, -.6, 40); },
      chauffeur(u){ reset(); const x = .25-u*.2; car.position.x = x; drive({x:x-.36, ry:-.9, face:'happy'}); ride({x:x+.36, ry:.1, clip:'idle_neutral_01', arm:'wave_01', face:'smug'}); look(0, 2.2, 5.8, 0, .95, 0, 40); },
    };
  }};
