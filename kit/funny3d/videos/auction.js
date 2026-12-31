// "You scratched your head at the auction. Now the car is yours." IDEAS row 29, slot B, skit. Dec 31 2026.
// New touch of this run: a money board in the scene that jumps every time the hero moves.
import {skit} from './_skit.js';
export default skit({
 en: {set:'park', hero:'Male_Adult_13', extra:'Male_Adult_01', tail:.9, lines:[
  ['A', "{y:Five hundred!} The man scratching!", {shot:'open', sfx:'thud', tag:'[shouting]'}],
  ['H', "No, I had an {b:itch!}", {shot:'h1', tag:'[panicked]'}],
  ['A', "{y:Six hundred!} He's itching again!", {shot:'a1', sfx:'coin', tag:'[excited]'}],
  ['F', "Dude. Put your hand {o:down.}", {shot:'f1', tag:'[calmly]'}],
  ['H', "It's down! {r:Look!} Down!", {shot:'point', sfx:'slide', tag:'[exasperated]'}],
  ['A', "{y:Sold!} To Itchy Guy!", {shot:'car', gap:.3, react:'astare', sfx:'thud', tag:'[shouting]'}],
  ['F', "Nice! I call {b:shotgun!}", {shot:'f3', sfx:'pop', tag:'[excited]'}],
  ['H', "That car has no {r:engine!}", {shot:'h2', sfx:'whoa', tag:'[crying]'}],
  ['F', "Relax. Just {b:auction} it again.", {shot:'f2', tag:'[casually]'}],
  ['H', "Fine. Who wants this {o:junk?}", {shot:'sell', gap:.3, tag:'[annoyed]'}],
  ['A', "{y:Nine hundred!} From the owner!", {shot:'a2', gap:1.1, react:'scratch', sfx:'coin', tag:'[shouting]'}]]},
 ar: {set:'park', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:.9, lines:[
  ['A', "{y:خَمْس مِيَّة!} لْأَبُو حَكَّة!", {shot:'open', sfx:'thud', tag:'[shouting]'}],
  ['H', "أَنَا بَس أَحِكّ {b:رَاسِي!}", {shot:'h1', tag:'[panicked]'}],
  ['A', "{y:أَلْف!} حَكّ مَرَّة ثَانْيَة!", {shot:'a1', sfx:'coin', tag:'[excited]'}],
  ['F', "نَزِّل إِيدَك يَا {o:رَجَّال.}", {shot:'f1', tag:'[calmly]'}],
  ['H', "هَذِي إِيدِي! {r:نَزَّلْتَهَا!}", {shot:'point', sfx:'slide', tag:'[exasperated]'}],
  ['A', "{y:بِيعَت!} مَبْرُوك يَا أَبُو حَكَّة!", {shot:'car', gap:.3, react:'astare', sfx:'thud', tag:'[shouting]'}],
  ['F', "مَبْرُوك! أَنَا أَرْكَب {b:قِدَّام.}", {shot:'f3', sfx:'pop', tag:'[excited]'}],
  ['H', "السَّيَّارَة مَا فِيهَا {r:مَكِينَة!}", {shot:'h2', sfx:'whoa', tag:'[crying]'}],
  ['F', "عَادِي، {b:حَرِّج} عَلَيْهَا مَرَّة ثَانْيَة.", {shot:'f2', tag:'[casually]'}],
  ['H', "طَيِّب، مِين يِبِي {o:هَالخُرْدَة؟}", {shot:'sell', gap:.3, tag:'[annoyed]'}],
  ['A', "{y:أَلْفِين!} مِن صَاحِبْهَا نَفْسَه!", {shot:'a2', gap:1.6, react:'scratch', sfx:'coin', tag:'[shouting]'}]]},
 async stage(api){
  const {T, V, LANG, scene, look, face, put, person, crowdOf, headOf, mat, mesh, box, ball, cyl, rbox, paint} = api;
  const H = await person(V.hero), F = await person(V.extra), A = await person('Business_Male_04');
  const crowd = await crowdOf(5, V.extra);
  const ar = LANG === 'ar';
  const canvasTex = (w,h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return [c.getContext('2d'), t]; };
  const text = (g, s, x, y, size, col) => { g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = ar?'rtl':'ltr'; g.font = `800 ${size}px ${ar?'Tajawal':'Poppins'}`; g.fillText(s, x, y, 500); };
  const [bg, btex] = canvasTex(512,256);
  const board = new T.Group(); scene.add(board);
  mesh(box(.82,.43,.04), mat(0x6e4a32), 0,0,0, board);
  const screen = new T.Mesh(new T.PlaneGeometry(.76,.38), new T.MeshBasicMaterial({map:btex, color:0xd4d4d4})); screen.position.z = .022; board.add(screen);
  const money = n => { bg.fillStyle = '#10130f'; bg.fillRect(0,0,512,256); text(bg, ar?'مزاد السيارات':'CAR AUCTION', 256, 62, 60, '#ffffff');
    text(bg, ar ? n.toLocaleString('en-US')+' ريال' : '$'+n.toLocaleString('en-US'), 256, 174, 104, '#ffd23c'); btex.needsUpdate = true; board.visible = true; };
  // the wreck: a rusty old car with a roof, windows and lamps, a lifted bonnet and one wheel replaced by a block
  const car = new T.Group(); scene.add(car); const rust = mat(0x2f8f9a, {roughness:.55, metalness:.25}), patch = mat(0x9a5b34, {roughness:.9}), dk = mat(0x22242a), glass = mat(0xbfe4f5, {roughness:.1, metalness:.4}), chrome = mat(0xc9ced6, {roughness:.3, metalness:.8});
  mesh(rbox(2.05,.4,.88), rust, 0,.52,0, car); mesh(rbox(1.05,.42,.82), rust, .18,.92,0, car);
  for(const x of [-.08,.45]) mesh(box(.42,.27,.02), glass, x,.95,.42, car); mesh(box(.05,.3,.02), dk, .185,.95,.425, car);
  mesh(box(.3,.2,.02), patch, .62,.55,.45, car); mesh(box(.22,.14,.02), patch, -.2,.46,.45, car);
  const hood = mesh(box(.6,.05,.84), rust, -.86,.96,0, car); hood.rotation.z = -.65;
  mesh(ball(.085), mat(0xfff1b0, {emissive:0x776622}), -1.02,.56,.36, car); for(const x of [-1.05,1.05]) mesh(box(.08,.1,.92), chrome, x,.38,0, car);
  for(const [x,z] of [[-.66,.46],[.66,-.46],[-.66,-.46]]){ const w = mesh(cyl(.27,.27,.16), mat(0x17171a), x,.29,z, car); w.rotation.x = Math.PI/2; const h = mesh(cyl(.12,.12,.18), chrome, x,.29,z, car); h.rotation.x = Math.PI/2; }
  mesh(box(.34,.26,.3), mat(0xb5482f), .68,.13,.45, car);
  // the auctioneer's stand and gavel
  const stand = new T.Group(); scene.add(stand); mesh(box(.5,1.0,.35), mat(0x5a3a26), 0,.5,0, stand); mesh(box(.6,.06,.45), mat(0xe9d9bd), 0,1.03,0, stand);
  mesh(cyl(.06,.06,.16), mat(0x3b2a20), .05,1.12,0, stand).rotation.z = Math.PI/2; mesh(cyl(.02,.02,.22), mat(0x8a5a34), .05,1.09,.1, stand).rotation.x = Math.PI/2;
  const clear = () => { car.visible = board.visible = stand.visible = false; car.position.set(.25,0,-2.1); car.rotation.y = .25; };
  const scratch = (u, a=H) => { const h = headOf(a), q = a.g.quaternion; const t = new T.Vector3(-.13, .11+Math.sin(u*11)*.02, .07).applyQuaternion(q).add(h);
    api.reach(a, 'R', t, new T.Vector3(-1,-.6,.1).applyQuaternion(q)); api.aim(a, 'R', new T.Vector3(.55,.8,.05).applyQuaternion(q), new T.Vector3(1,-.2,0).applyQuaternion(q)); api.curl(a, 'R', .5, .2); };
  const people = () => crowd.forEach((c,i) => put(c,{x:[-1.5,1.5,-.9,1.1,.1][i], z:[-.9,-1.0,-3.3,-3.4,-3.6][i], ry:[.5,-.5,.2,-.2,0][i], off:i*.4, face:i%2?'flat':'happy'}));
  const one = (a, o, dist, side=0, fov=31) => { clear(); car.visible = true; put(a, o); face(a, dist, fov, side); };
  const yard = (n) => { clear(); car.visible = true; if(n){ money(n); board.position.set(0,2.15,-.9); } };
  const P = ar ? [500,1000,1500,2000] : [500,600,700,900];
  const shots = {
   f3(u){ one(F, {ry:-.2, face:'happy', clip:'cheer_01', t:u+.4}, 1.45-Math.min(.2,u*.1), .08); },
   open(u){ yard(P[0]); put(H,{x:-.22, z:.2, ry:.25, face:'flat'}); scratch(u); put(A,{x:.55, z:-.5, ry:-.55, face:'happy', clip:'gestic_presentation_left_01', t:u+.5}); stand.visible = true; stand.position.set(.62,0,-.22); people();
     look(.02, 1.75, 4.2-u*.22, .02, 1.42, -.2, 38); },
   h1(u){ one(H, {ry:.3, face:'shock', clip:'idle_neutral_01'}, 1.05-Math.min(.14,u*.08), -.06); scratch(u); },
   a1(u){ yard(); stand.visible = true; stand.position.set(.05,0,.32); put(A,{x:0, z:0, ry:0, face:'happy', clip:'gestic_talk_excited_01', t:u+.4}); money(P[1]); board.position.set(0,2.2,-.5); look(0, 1.8, 2.9-u*.18, 0, 1.6, 0, 36); },
   f1(u){ one(F, {ry:-.3, face:'flat', clip:'gestic_talk_neutral_01', t:u+.4}, 1.05-Math.min(.16,u*.09), .08); },
   point(u){ yard(P[2]); put(H,{x:-.3, z:.2, ry:.55, face:'angry', clip:'gestic_presentation_left_01', t:u+.7}); put(F,{x:.45, z:0, ry:-.6, face:'shock'}); people(); look(.05, 1.75, 3.9-u*.2, .02, 1.45, -.2, 38); },
   car(u){ yard(); put(A,{x:-.55, z:.2, ry:.35, face:'happy', clip:'cheer_01', t:u+.4}); car.position.set(.35,0,-.6); car.rotation.y = .2; money(P[2]); board.position.set(0,2.15,-.9); look(.1, 1.8, 4.2-u*.2, .05, 1.15, -.4, 40); },
   astare(u){ yard(P[2]); put(H,{x:-.32, z:.3, ry:.15, face:'shock'}); put(F,{x:.42, z:.1, ry:-.3, face:'flat'}); look(0, 1.75, 3.6-u*.4, 0, 1.45, 0, 36); },
   h2(u){ one(H, {ry:.35, face:'worried', clip:'gestic_talk_excited_01', t:u+.8}, 1.1-Math.min(.2,u*.12)); },
   f2(u){ one(F, {ry:-.25, face:'smug', clip:'gestic_shrug_01', t:u+.7}, 1.05-Math.min(.16,u*.08), .08); },
   sell(u){ yard(P[2]); car.position.set(.45,0,-.55); put(H,{x:-.35, z:.35, ry:.1, face:'angry', clip:'gestic_presentation_left_01', t:u+.5}); put(A,{x:-.9, z:-.9, ry:.5, face:'side'}); people(); look(.05, 1.8, 3.9-u*.2, 0, 1.35, -.2, 39); },
   scratch(u){ one(H, {ry:.15, face:'flat', clip:'idle_neutral_01'}, .95-Math.min(.14,u*.12), 0, 30); scratch(u); },
   a2(u){ yard(P[3]); put(A,{x:.45, z:-.1, ry:-.35, face:'happy', clip:'cheer_01', t:u+.4}); put(H,{x:-.22, z:.25, ry:.2, face:'shock'}); scratch(0); people(); look(0, 1.75, 4.2-u*.2, 0, 1.45, -.2, 38); }
  };
  return {shots, cast:{H, F, A}};
 }});
