// "You waved goodbye to the bus. It stopped." The follow-up of the "waved back" winner. Dec 28 2026.
import {short} from './_short.js';
export default short({
 en: {set:'park', hero:'Male_Adult_13', lines:[
  ["You wave goodbye to your friend's {b:bus}.", {shot:'open'}],
  ["And the bus {r:stops}.", {shot:'stops', sfx:'horn'}],
  ["The driver thinks you want to get {y:on}.", {shot:'driver'}],
  ["Most people just get on.", {shot:'climb'}],
  ["{r:Wrong}.", {shot:'weak', sfx:'thud'}],
  ["Now you're going to the {b:airport}.", {shot:'ride', sfx:'whoa'}],
  ["Use {y:three} moves.", {shot:'three'}],
  ["{y:One}.", {sfx:'pop'}],
  ["Keep waving and say,", {shot:'keep'}],
  ["not {o:you}, my friend!", {say:'H', shot:'sayone'}],
  ["{y:Two}.", {shot:'doors', sfx:'slide'}],
  ["The doors {r:open}.", {}],
  ["Look at the sky and say,", {shot:'sky'}],
  ["nice {b:weather}, for a bus.", {say:'H', shot:'saytwo'}],
  ["{y:Three}.", {shot:'nextbus', sfx:'pop'}],
  ["Wave at the next bus.", {}],
  ["And the {o:next} one.", {shot:'another', sfx:'horn'}],
  ["Now the whole city has {r:stopped}.", {shot:'city'}],
  ["A driver asks,", {shot:'ask'}],
  ["so who are you {y:waiting} for?", {say:'D', shot:'askface'}],
  ["You say,", {shot:'shrug'}],
  ["honestly, {r:nobody}.", {say:'H', shot:'nobody'}],
  ["And you can't go home,", {shot:'crowd', sfx:'whoa'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'mall', sets:{open:'park', stops:'park', driver:'park', climb:'park', ride:'park', keep:'park', sayone:'park', doors:'park', sky:'park', saytwo:'park', nextbus:'park', another:'park', city:'park', ask:'park', askface:'park', shrug:'park', nobody:'park', crowd:'park'}, hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["لَوَّحْت لِصَاحْبَك وْهُو {b:بِالبَاص}.", {shot:'open'}],
  ["وِالبَاص {r:وَقَّف}.", {shot:'stops', sfx:'horn'}],
  ["السَّوَّاق يِحْسِبَك تِبِي {y:تِرْكَب}.", {shot:'driver'}],
  ["أَغْلَب النَّاس يِرْكَبُون.", {shot:'climb'}],
  ["{r:غَلَط}.", {shot:'weak', sfx:'thud'}],
  ["الحِين إِنْت رَايِح {b:المَطَار}.", {shot:'ride', sfx:'whoa'}],
  ["طَبِّق {y:ثَلَاث} خَطَوَات.", {shot:'three'}],
  ["{y:أَوَّلًا}.", {sfx:'pop'}],
  ["كَمِّل تَلْوِيح وْقُول:", {shot:'keep'}],
  ["مُو {o:لَك}، لِصَاحْبِي!", {say:'H', shot:'sayone'}],
  ["{y:ثَانْيًا}.", {shot:'doors', sfx:'slide'}],
  ["البَاب {r:انْفَتَح}.", {}],
  ["طَالِع السَّمَا وْقُول:", {shot:'sky'}],
  ["{b:الجَو} حِلُو لِلْبَاصَات.", {say:'H', shot:'saytwo'}],
  ["{y:ثَالْثًا}.", {shot:'nextbus', sfx:'pop'}],
  ["لَوِّح لِلْبَاص اللِّي بَعْدَه.", {}],
  ["وِاللِّي {o:بَعْدَه}.", {shot:'another', sfx:'horn'}],
  ["الحِين المَدِينَة كِلَّهَا {r:وَاقْفَة}.", {shot:'city'}],
  ["يِسْأَلَك سَوَّاق:", {shot:'ask'}],
  ["طَيِّب مِين {y:تِنْتِظِر}؟", {say:'D', shot:'askface'}],
  ["تْقُول:", {shot:'shrug'}],
  ["بِصَرَاحَة، وَلَا {r:أَحَد}.", {say:'H', shot:'nobody'}],
  ["وْمَا تِقْدَر تِرْجَع بِيتَك،", {shot:'crowd', sfx:'whoa'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, crowdOf, mat, mesh, box, cyl, theBus} = api;
  const H = await person(V.hero), F = await person('Female_Adult_01','female'), D = await person('Business_Male_04');
  const crowd = await crowdOf(9, V.extra);
  // more buses for the traffic jam
  const fleet = [0xd2443a, 0x2f86c9, 0x3a9d55].map(c => { const g = theBus.clone(true); g.children[0].material = mat(c); scene.add(g); return g; });
  const bus = (x, z=-1.6) => { theBus.visible = true; theBus.position.set(x, 0, z); };
  const clear = () => { fleet.forEach(b => b.visible = false); panel.visible = false; };
  const jam = u => { panel.visible = false; bus(-.6, -2.6); fleet.forEach((b,i) => { b.visible = true; b.position.set([4.6,-3.2,2.4][i], 0, [-3.4,-6.2,-7.4][i]); }); };
  // a face at a bus window: the person stands just in front of the pane, and a yellow panel hides everything below the sill
  const panel = mesh(box(1.0,1.1,.06), mat(0xf2b42c), 0,.93,0, scene);
  mesh(box(1.0,.18,.02), mat(0x2d3b55), 0,.02,.035, panel);
  const rider = (a, x, o) => { put(a,{x, y:.32, z:theBus.position.z+1.08, face:'happy', ...o}); panel.visible = true; panel.position.set(x, .93, theBus.position.z+1.28); };
  const driver = o => put(D,{x:-1.0, z:-.35, ry:.35, ...o});
  const shots = {
   open(u){ clear(); bus(1.35+Math.min(u,1.5)*.2, -2.0); rider(F, -.35+Math.min(u,1.5)*.2, {clip:'wave_01'}); put(H,{x:.45, z:.6, ry:3.6, clip:'wave_01', face:'happy'});
     look(1.0, 1.85, 4.9-u*.15, -.1, 1.35, -.8, 40); },
   stops(u){ clear(); const k = Math.max(0,1-u*2); bus(1.4+k*.5, -2.0); rider(F, -.3+k*.5, {clip:'idle_neutral_01', face:'shock'}); put(H,{x:.35, z:.7, ry:-.25, clip:'wave_01', face:'shock'}); look(.15, 1.7, 4.8-u*.2, 0, 1.35, -.6, 40); },
   driver(u){ clear(); bus(1.4, -2.2); driver({clip:'gestic_presentation_left_01', face:'happy', x:-.55, t:u+.5}); put(H,{x:.6, z:.1, ry:-.6, face:'side'}); look(.1, 1.6, 3.2-u*.12, 0, 1.3, -.2, 38); },
   climb(u){ clear(); bus(0, -1.4); put(H,{x:.5-u*.2, z:.5-u*.45, ry:Math.PI+.35, clip:'walk_neutral_01', face:'flat'}); put(D,{x:-.9, z:-.2, ry:.6, face:'happy'}); look(1.5, 1.75, 3.6, -.1, 1.15, -.4, 40); },
   weak(u){ clear(); put(H,{clip:'idle_neutral_01', face:'flat'}); face(H, .85-Math.min(.12,u*.4), 28); },
   ride(u){ clear(); const x = .15-u*.35; bus(x+.95, -1.8); rider(H, x, {clip:'idle_nervous_01', face:'shock'}); look(x*.5, 1.75, 4.0, x*.6, 1.5, -1.0, 38); },
   three(u){ clear(); bus(.8, -3.0); put(H,{clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(0, 1.55, 2.5-u*.15, 0, 1.33, 0, 36); },
   keep(u){ clear(); bus(.9, -2.2); put(H,{clip:'wave_01', face:'happy', t:u*1.4}); driver({clip:'idle_scratch_head_01', face:'side'}); look(.4, 1.65, 3.6-u*.12, -.35, 1.25, -.2, 40); },
   sayone(u){ clear(); bus(.9, -3.4); put(H,{clip:'idle_neutral_01', arm:'wave_01', armT:.55, face:'happy'}); face(H, 1.25-u*.06, 34, -.2, .05); },
   doors(u){ clear(); bus(.2, -1.3); put(D,{x:-.8, z:-.15, ry:.5, face:'flat', clip:'idle_neutral_01'}); put(H,{x:.55, z:.5, ry:-.4, face:'shock'}); look(.3, 1.65, 4.9-u*.2, -.05, 1.15, -.3, 40); },
   sky(u){ clear(); bus(.4, -2.0); put(H,{clip:'idle_look_around_01', face:'smug', t:u+1}); look(.2, .9, 2.8, 0, 1.55, 0, 40); },
   saytwo(u){ clear(); bus(.6, -3.0); put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.15-u*.05, 34, .25, -.08); },
   nextbus(u){ clear(); bus(-3.6+Math.min(u,1.4)*2.6, -2.2); put(H,{x:-.2, z:.4, ry:.2, clip:'wave_01', face:'happy', t:u*1.6}); look(.3, 1.7, 4.3, 0, 1.25, -1.2, 40); },
   another(u){ clear(); bus(-1.6, -2.4); fleet[0].visible = true; fleet[0].position.set(4.6-Math.min(u,1)*1.6, 0, -4.6);
     put(H,{clip:'wave_01', face:'smug', t:u*1.8}); look(.2, 2.1, 5.0-u*.2, .2, 1.1, -1.8, 40); },
   city(u){ jam(u); put(H,{z:.9, clip:'wave_01', face:'smug'}); put(F,{x:1.4, z:-.6, clip:'idle_look_around_01', face:'shock'}); look(.6, 3.6+u*.25, 6.6+u*.3, 0, .9, -2.0, 42); },
   ask(u){ jam(u); put(D,{x:-.45, z:0, ry:.6, clip:'gestic_talk_neutral_01', face:'angry'}); put(H,{x:.45, z:0, ry:-.6, face:'flat'}); look(0, 1.65, 3.0-u*.1, 0, 1.35, 0, 36); },
   askface(u){ jam(u); put(D,{clip:'idle_neutral_01', face:'angry'}); face(D, 1.15-Math.min(.1,u*.08), 32); },
   shrug(u){ jam(u); put(H,{x:.1, clip:'gestic_shrug_01', face:'duck', t:u+.5}); look(-.3, 1.55, 2.6, 0, 1.3, 0, 38); },
   nobody(u){ jam(u); put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.0-u*.05, 30); },
   crowd(u){ clear(); bus(.2, -5.2); put(H,{z:1.0, clip:'idle_nervous_01', face:'shock'});
     crowd.forEach((c,i) => put(c,{x:((i%3)-1)*1.1+(i%2)*.2, z:-.6-Math.floor(i/3)*1.2, off:i*.2, clip:i%2?'gestic_talk_nervous_01':'idle_angry_01', face:'angry'}));
     look(.7, 2.6, 5.4+u*.3, 0, 1.0, -.8, 40); }
  };
  return {shots, cast:{H, D}};
 }});
