// "The video played at full volume." Slot C, test 14: one moment, pinned headline. Dec 29 2026.
import {short} from './_short.js';
export default short({
 en: {set:'room', headline:'Your video. Full volume.', hero:'Male_Adult_13', lines:[
  ["Dead {b:silent} waiting room.", {shot:'open'}],
  ["Your video starts. {r:Full} volume.", {shot:'blast', sfx:'horn'}],
  ["Everyone turns to you.", {shot:'turn'}],
  ["You press the wrong button.", {shot:'press', sfx:'pop'}],
  ["And it gets even {o:louder}.", {shot:'all', sfx:'whoa'}],
  ["You sit on it.", {shot:'sit', sfx:'thud'}],
  ["Now your chair is {g:singing}.", {shot:'sing', sfx:'coo'}],
  ["Send this to your loudest friend,", {say:'H', shot:'send'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'room', headline:'الفيديو على أعلى صوت', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["صَالَة {b:هَادْيَة} مَرَّة.", {shot:'open'}],
  ["وْيِشْتِغِل الفِيدْيُو عَلَى {r:الآخِر}.", {shot:'blast', sfx:'horn'}],
  ["الكِل يِلْتِفِت عَلِيك.", {shot:'turn'}],
  ["مِن التَّوَتُّر تِضْغَط الزِّر الغَلَط.", {shot:'press', sfx:'pop'}],
  ["وِالصُّوت صَار {o:أَعْلَى} بْعَد.", {shot:'all', sfx:'whoa'}],
  ["تِقْعِد عَلِيه.", {shot:'sit', sfx:'thud'}],
  ["وِالحِين الكُرْسِي {g:يْغَنِّي}.", {shot:'sing', sfx:'coo'}],
  ["اِرْسِلْهَا لِأَزْعَج وَاحِد،", {say:'H', shot:'send'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, handOf, mat, mesh, box} = api;
  const H = await person(V.hero), M = await person('Male_Adult_08'), L = await person('Female_Adult_01','female'), B = await person('Business_Male_04');
  const P = new T.Vector3(), red = mat(0xc0392b);
  const phone = mesh(box(.072,.15,.016), mat(0x15161a, {emissive:0x2a8fd0, emissiveIntensity:1}), 0,0,0, scene);
  const chair = new T.Group(); scene.add(chair); mesh(box(.55,.07,.5), red, 0,.55,0, chair); mesh(box(.55,.75,.07), red, 0,.95,-.27, chair);
  mesh(box(.7,.62,.1), red, 0,.31,.27, chair); for(const a of [-.34,.34]) mesh(box(.12,.24,.56), red, a,.72,0, chair);
  for(const a of [-.23,.23]) for(const b of [-.2,.2]) mesh(box(.05,.55,.05), mat(0x333a44), a,.27,b, chair);
  const notes = [0,1,2].map(i => { const g = new T.Group(); mesh(box(.09,.07,.05), mat(0xf5c518, {emissive:0xf5c518, emissiveIntensity:.8}), 0,0,0, g); mesh(box(.015,.2,.015), mat(0xf5c518, {emissive:0xf5c518, emissiveIntensity:.8}), .04,.1,0, g); scene.add(g); return g; });
  const hide = () => { phone.visible = false; chair.visible = false; notes.forEach(n => n.visible = false); };
  const hold = () => { phone.visible = true; phone.position.copy(handOf(H,'R')).add(P.set(0,.08,.05)); };
  const float = (u, x, y) => notes.forEach((n,i) => { n.visible = true; n.position.set(x + [-.42,.4,.52][i], y + ((u*.6+i*.33)%1)*.5, .25); });
  const others = (f, u=0) => { put(M,{x:-.68, z:-1.3, ry:.5, face:f}); put(L,{x:.68, z:-1.4, ry:-.5, face:f, off:.7}); put(B,{x:.05, z:-1.9, face:f, off:1.3}); };
  const shots = {
   open(u){ hide(); put(H,{clip:'idle_neutral_01', face:'shock'}); face(H, .95-Math.min(.12,u*.08), 32); },
   blast(u){ hide(); put(H,{clip:'cell_phone_textmessage', face:'shock', t:u+1}); hold(); float(u, 0, 1.55); look(.25, 1.55, 2.2-u*.1, 0, 1.4, 0, 36); },
   press(u){ hide(); put(H,{clip:'cell_phone_textmessage', face:'worried', t:u+2}); hold(); others('flat'); look(-.4, 1.65, 3.0-u*.1, 0, 1.25, -.2, 38); },
   turn(u){ hide(); put(H,{clip:'idle_nervous_01', face:'worried'}); others('angry'); look(0, 1.75, 3.6-u*.2, 0, 1.3, -.4, 38); },
   all(u){ hide(); put(H,{z:.5, clip:'idle_nervous_01', face:'worried'}); hold(); others('angry', u); float(u, 0, 1.7); look(0, 2.0, 4.4-u*.2, 0, 1.15, -.5, 40); },
   sit(u){ hide(); chair.visible = true; put(H,{y:-.38, clip:'idle_neutral_01', face:'duck'}); others('shock'); look(.5, 1.6, 3.4-u*.15, 0, 1.0, -.2, 38); },
   sing(u){ hide(); chair.visible = true; put(H,{y:-.38+Math.abs(Math.sin(u*8))*.04, face:'flat'}); float(u, 0, .9); look(0, 1.35, 2.5-u*.1, 0, 1.05, 0, 36); },
   send(u){ hide(); put(H,{clip:'gestic_talk_excited_01', face:'happy', t:u+.3}); face(H, 1.2-Math.min(.15,u*.06), 34); }
  };
  return {shots, cast:{H}};
 }});
