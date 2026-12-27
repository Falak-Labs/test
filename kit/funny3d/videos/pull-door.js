// "You pushed a pull door" (EN and AR, same staging). Dec 27 2026.
export default {
  en: {set:'park', hero:'Male_Adult_13', sign:'PULL',
    captions:["if you {o:push} a door","that says {b:pull}","in front of","a full {r:cafe}","most people laugh","and pull it","{r:weak}","now they all know","you can't {r:read}","you need {y:three} moves","{y:one}","push {o:harder}","you never make {g:mistakes}","{y:two}","inspect the {b:hinges}","look {r:disappointed}","{y:three}","hold it {o:shut}","and tell the next person","it's {r:broken}","soon {y:twelve} people","are {g:pushing} with you","you're not {r:wrong}","the door {g:is}","just leave before","someone {o:walks} in","because"],
    shots:[[0,'push'],[4,'normal'],[6,'stern'],[7,'watchers'],[9,'three'],[10,'harder'],[13,'hinges'],[16,'hold'],[20,'mob'],[22,'proud'],[24,'leave'],[26,'loop']],
    sfx:[[1,'thud'],[6,'pop'],[11,'thud'],[12,'thud'],[19,'pop'],[21,'whoa'],[25,'coin']]},
  ar: {set:'mall', hero:'Male_Adult_21', extra:'Male_Adult_19', sign:'اسحب',
    captions:["إذا {o:دفيت} باب","مكتوب عليه {b:اسحب}","والمقهى كله {r:يشوفك}","أغلب الناس","يضحكون ويسحبون","{r:غلط}","الحين يدرون","إنك ما {r:تقرا}","عندك {y:ثلاث} خطوات","{y:أولاً}","دف {o:أقوى}","إنت ما {g:تغلط}","{y:ثانياً}","افحص الباب","وهز راسك {r:بأسف}","{y:ثالثاً}","قل للي بعدك","إنه {r:خربان}","وبعد شوي","{y:عشرة} يدفون معك","الحين إنت مو غلطان","الباب هو {r:الغلطان}","بس اطلع","قبل لا {o:يدخل} واحد","لأن"],
    shots:[[0,'push'],[3,'normal'],[5,'stern'],[6,'watchers'],[8,'three'],[9,'harder'],[12,'hinges'],[15,'hold'],[18,'mob'],[20,'proud'],[22,'leave'],[24,'loop']],
    sfx:[[1,'thud'],[5,'pop'],[10,'thud'],[11,'thud'],[17,'pop'],[19,'whoa'],[23,'coin']]},
  async stage(api){
    const {T, V, LANG, scene, look, face, put, person, crowdOf, mat, mesh, box} = api;
    const H = await person(V.hero), M = await person('Male_Adult_08'), W = await person('Female_Adult_01','female'), B = await person('Business_Male_04');
    const crowd = await crowdOf(11, V.extra);
    // the cafe front with its door: the wall is at z = -1, people stand in front of it
    const cafe = new T.Group(); cafe.position.z = -1; scene.add(cafe);
    mesh(box(1.5,3.4,.2), mat(0xb8553f), -1.5,1.7,0, cafe); mesh(box(1.5,3.4,.2), mat(0xb8553f), 1.5,1.7,0, cafe); mesh(box(1.5,1.1,.2), mat(0xb8553f), 0,2.85,0, cafe);
    for(const x of [-1.5,1.5]) mesh(box(1.0,1.3,.05), mat(0x9fd4ef,{roughness:.15}), x,1.5,.12, cafe, false);
    const door = new T.Group(); door.position.x = -.72; cafe.add(door);
    mesh(box(1.42,2.28,.08), mat(0x2f6b58), .72,1.14,0, door); mesh(box(1.1,1.2,.02), mat(0xbfe4f5,{roughness:.1}), .72,1.45,.05, door, false);
    mesh(box(.08,.34,.08), mat(0xd9b45a,{metalness:.6,roughness:.3}), 1.24,1.05,.1, door);
    const c = document.createElement('canvas'); c.width = 512; c.height = 192; const q = c.getContext('2d'); q.fillStyle = '#fff'; q.fillRect(0,0,512,192);
    q.fillStyle = '#c0392b'; q.font = LANG==='ar' ? '800 130px Tajawal' : '800 120px Poppins'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.direction = LANG==='ar'?'rtl':'ltr'; q.fillText(V.sign,256,104);
    const tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace; mesh(new T.PlaneGeometry(.66,.25), new T.MeshBasicMaterial({map:tex}), .72,1.93,.07, door, false);
    const shake = (u,a) => door.position.z = Math.max(0,Math.sin(u*13))*-a;
    const pusher = (a, o, u) => put(a, {ry:Math.PI, rx:.16+Math.max(0,Math.sin(u*13))*.08, clip:'walk_neutral_01', t:u, ...o});
    const watchers = () => { put(M,{x:-1.25, z:.5, ry:.9, clip:'idle_neutral_01', face:'side'}); put(W,{x:1.2, z:.6, ry:-.9, clip:'idle_nervous_01', face:'shock'}); };
    return {
      push(u){ shake(u,.05); pusher(H,{z:-.55}, u); watchers(); look(1.3, 1.6, 3.7-u*.12, -.1, 1.25, -.8, 40); },
      normal(u){ door.position.z = 0; put(M,{x:.45, z:-.45, ry:-2.4, clip:'gestic_laugh_loud', face:'happy'}); put(B,{x:-.5, z:-.3, ry:.5, clip:'gestic_laugh_loud', off:.6, face:'happy'}); look(.2, 1.6, 2.9-u*.1, 0, 1.25, -.5, 40); },
      stern(u){ put(H,{z:-.3, face:'flat'}); face(H, 1.0-Math.min(.15,u*.3), 28); },
      watchers(u){ crowd.slice(0,8).forEach((a,i) => put(a,{x:((i%4)-1.5)*.8, z:-Math.floor(i/4)*.7+.4, off:i*.3, face:i%2?'flat':'shock'})); look(0, 1.75, 4.2-u*.3, 0, 1.3, 0, 36); },
      three(u){ put(H,{z:-.2, clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(0, 1.5, 2.2-u*.12, 0, 1.3, -.2, 36); },
      harder(u){ shake(u*1.8,.09); pusher(H,{z:-.25, rx:.3, t:u*2.2, face:'duck'}, u); look(-2.3, 1.5, .4, 0, 1.2, -.5, 40); },
      hinges(u){ door.position.z = 0; put(H,{x:-.6, z:-.35, ry:.55, rx:.3, clip:'idle_nervous_01', face:'side'}); look(.7, 1.6, 2.0-u*.1, -.55, 1.25, -.4, 38); },
      hold(u){ shake(u,.02); put(H,{x:-.3, z:-.55, ry:.3, clip:'idle_neutral_01', face:'smug'}); put(B,{x:.75, z:.3, ry:-1.1, clip:'gestic_shrug_01', face:'shock'}); look(.5, 1.6, 2.9-u*.08, .1, 1.2, -.5, 40); },
      mob(u){ shake(u,.07); pusher(H,{z:-.55}, u); crowd.forEach((a,i) => pusher(a,{x:((i%3)-1)*.62+(i%2)*.1, z:.05+Math.floor(i/3)*.62, off:i*.13}, u+i*.1)); look(2.6, 2.6+u*.15, 4.2, -.1, 1.0, -.1, 42); },
      proud(u){ put(H,{z:-.2, face:'smug'}); face(H, 1.0-u*.05, 30, -.1); },
      leave(u){ door.position.z = 0; put(H,{x:-.1+u*.35, z:.2+u*.3, ry:.7, clip:'walk_cool_01', face:'smug'}); put(W,{x:-.9, z:.3, ry:.8, face:'side'}); look(.6, 1.55, 3.8, 0, 1.15, -.2, 40); },
    };
  }};
