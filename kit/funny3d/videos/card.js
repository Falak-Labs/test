// "You shouted I'll pay and the card is declined" (EN and AR, same staging). Dec 28 2026.
const ease = x => x<0?0:x>1?1:x*x*(3-2*x);
export default {
  en: {set:'park', hero:'Male_Adult_13', friend:'Male_Adult_01', no:'DECLINED',
    captions:["if you shout","{g:I'll} pay","and your card","gets {r:declined}","most people say","the machine is {b:broken}","{r:wrong}","the machine says","you're {r:broke}","and it shows {o:everyone}","fix it in {y:three} moves","{y:one}","don't lower your voice","{o:raise} it","{y:two}","grab your friend's hand","while he's holding his {b:card}","{y:three}","yell","you are {r:not} paying","and push his hand","onto the {b:reader}","now act {r:offended}","he apologizes","and buys you {g:dessert}","you're not broke","you're {g:generous}","never stop","saying it","because"],
    shots:[[0,'shout'],[2,'beep'],[4,'blame'],[6,'stern'],[7,'screen'],[9,'watchers'],[10,'three'],[11,'loud'],[14,'grab'],[17,'yell'],[20,'push'],[22,'offended'],[23,'sorry'],[25,'feast'],[27,'loop']],
    sfx:[[1,'pop'],[3,'horn'],[9,'whoa'],[13,'whistle'],[15,'thud'],[21,'coin'],[24,'pop']]},
  ar: {set:'mall', hero:'Male_Adult_21', friend:'Male_Adult_19', no:'مرفوضة',
    captions:["إذا صحت","الحساب {g:علي}","والبطاقة {r:انرفضت}","أغلب الناس يقولون","الجهاز {b:خربان}","{r:غلط}","الجهاز كتب","الرصيد ما {r:يكفي}","عندك {y:ثلاث} خطوات","{y:أولاً}","لا توطي صوتك","{o:ارفعه}","{y:ثانياً}","امسك يد خويك","وهو ماسك {b:بطاقته}","وصيح","ما {r:تدفع}","وإنت تدف يده","على {b:الجهاز}","{y:ثالثاً}","لما يطلع الإيصال","{r:ازعل}","قول","كسرت {o:كلمتي}","بيعتذر","ويعزمك على عشا {g:ثاني}","الحين أكلت {g:مرتين}","وصرت أكرم واحد","في {g:الشلة}","بس لا تبطل تقول","الحساب {o:علي}","لأن"],
    shots:[[0,'shout'],[2,'beep'],[3,'blame'],[5,'stern'],[6,'screen'],[8,'three'],[9,'loud'],[12,'grab'],[15,'yell'],[17,'push'],[19,'offended'],[24,'sorry'],[26,'feast'],[27,'watchers'],[29,'loop']],
    sfx:[[1,'pop'],[2,'horn'],[7,'whoa'],[11,'whistle'],[13,'thud'],[18,'coin'],[25,'pop']]},
  async stage(api){
    const {T, V, LANG, scene, look, face, put, person, crowdOf, mat, mesh, box, cyl} = api;
    const H = await person(V.hero), F = await person(V.friend), W = await person('Business_Male_04');
    const crowd = await crowdOf(8, V.extra);
    // the counter with the card reader on it
    mesh(box(2.6,.95,.45), mat(0x7a4a2e), 0,.475,.55, scene); mesh(box(2.75,.07,.55), mat(0xe9d9bd), 0,.985,.55, scene);
    const reader = new T.Group(); reader.position.set(0,1.02,.62); reader.rotation.x = -.35; reader.scale.setScalar(.65); scene.add(reader);
    mesh(box(.26,.36,.09), mat(0x23262b), 0,.18,0, reader);
    const c = document.createElement('canvas'); c.width = 256; c.height = 160; const q = c.getContext('2d'); q.fillStyle = '#d63031'; q.fillRect(0,0,256,160);
    q.fillStyle = '#fff'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.direction = LANG==='ar'?'rtl':'ltr'; q.font = LANG==='ar' ? '800 58px Tajawal' : '800 44px Poppins'; q.fillText(V.no,128,84);
    const tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace; mesh(new T.PlaneGeometry(.22,.14), new T.MeshBasicMaterial({map:tex}), 0,.25,.047, reader, false);
    const plates = new T.Group(); scene.add(plates);
    for(const x of [-.55,-.15,.25,.65]){ mesh(cyl(.17,.17,.03), mat(0xffffff), x,1.04,.55, plates); mesh(cyl(.09,.11,.09), mat([0xd98032,0x7cae4a,0xc0392b,0xe8c15a][Math.round((x+.55)/.4)]), x,1.1,.55, plates); }
    const show = (r,p) => { reader.visible = r; plates.visible = p; };
    const F1 = o => put(F,{x:.55, z:0, ry:-.35, ...o});
    return {
      shout(u){ show(true,false); put(H,{x:-.4, ry:.25, clip:'cheer_01', face:'duck'}); F1({face:'happy'}); look(0, 1.75, 3.4-u*.14, 0, 1.25, .2, 38); },
      beep(u){ show(true,false); put(H,{x:-.4, ry:.25, face:'shock'}); F1({face:'shock'}); look(.1, 1.6, 2.9-u*.12, -.18, 1.32, .3, 34); },
      blame(u){ show(true,false); put(H,{x:-.3, ry:.15, clip:'gestic_shrug_01', face:'smug', t:u+.5}); F1({face:'side'}); look(-.1, 1.65, 2.9-u*.1, -.1, 1.3, 0, 36); },
      stern(u){ show(false,false); put(H,{face:'flat'}); face(H, 1.0-Math.min(.15,u*.3), 28); },
      screen(u){ show(true,false); put(W,{x:.25, ry:-.2, clip:'gestic_presentation_left_01', face:'flat', t:u+.5}); put(H,{x:-.65, ry:.45, face:'shock'}); look(0, 1.7, 3.1-u*.15, 0, 1.2, .3, 36); },
      watchers(u){ show(true,false); crowd.forEach((a,i) => put(a,{x:((i%4)-1.5)*.85, z:-.2-Math.floor(i/4)*.8, off:i*.3, face:i%2?'flat':'shock'})); look(0, 1.9, 4.2-u*.3, 0, 1.25, -.2, 38); },
      three(u){ show(false,false); put(H,{clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(0, 1.5, 2.4-u*.15, 0, 1.3, 0, 36); },
      loud(u){ show(true,false); put(H,{x:-.3, y:.35+ease(u/.4)*.2, clip:'cheer_01', face:'duck'}); F1({x:.75, face:'shock', ry:-.7}); look(.2, 1.7, 4.0-u*.15, 0, 1.55, 0, 40); },
      grab(u){ show(true,false); put(H,{x:-.3, ry:.8, rx:.08, clip:'idle_neutral_01', arm:'wave_01', face:'smug'}); F1({x:.4, ry:-.75, clip:'cell_phone_textmessage', face:'shock'}); look(.1, 1.6, 2.7-u*.12, 0, 1.3, 0, 38); },
      yell(u){ show(false,false); put(H,{clip:'cheer_01', face:'duck'}); face(H, 1.25, 34, .15, .05); },
      push(u){ show(true,false); put(H,{x:-.35, ry:.55, rx:.22, clip:'gestic_presentation_left_01', face:'duck', t:u*2}); F1({x:.4, ry:-.6, rx:.15, clip:'idle_nervous_01', face:'shock'}); look(.9, 1.75, 2.6-u*.12, 0, 1.15, .35, 38); },
      offended(u){ show(false,false); put(H,{ry:-.5, clip:'idle_look_around_01', t:.4, face:'duck'}); face(H, 1.2-u*.05, 30, .1); },
      sorry(u){ show(false,true); put(H,{x:-.4, ry:.2, face:'flat'}); F1({x:.45, ry:-.8, rx:.25+ease(u/.6)*.15, clip:'gestic_talk_neutral_01', face:'shock'}); look(0, 1.65, 3.0-u*.1, 0, 1.25, .2, 38); },
      feast(u){ show(false,true); put(H,{x:-.2, ry:.1, clip:'gestic_presentation_left_01', face:'happy', t:u+.3}); F1({x:.65, face:'happy'}); look(0, 2.0, 3.1-u*.14, 0, 1.15, .3, 38); },
    };
  }};
