// "You were singing. The earphones were not connected." Test 15: the hero says a reason to follow before the last line. Dec 28 2026.
import {short} from './_short.js';
export default short({
 en: {set:'mall', hero:'Male_Adult_13', lines:[
  ["You're {y:singing} with your eyes closed.", {shot:'open'}],
  ["Very {r:loud}.", {shot:'loud', sfx:'horn'}],
  ["Then you hear it.", {shot:'stop'}],
  ["Your earphones are {r:not} connected.", {shot:'phone', sfx:'thud'}],
  ["Most people stop.", {shot:'stare'}],
  ["{r:Wrong}.", {shot:'weak'}],
  ["Now you're the {o:guy} who sang.", {shot:'point'}],
  ["Use {y:three} moves.", {shot:'three'}],
  ["{y:One}.", {sfx:'pop'}],
  ["Keep singing and take a {b:call}.", {shot:'call'}],
  ["Say, yes, I sang it for {o:you}.", {say:'H', shot:'sayone'}],
  ["{y:Two}.", {shot:'rings', sfx:'whistle'}],
  ["The phone rings in your hand.", {}],
  ["Answer it and say,", {shot:'answer'}],
  ["I'm on the {b:other} line.", {say:'H', shot:'saytwo'}],
  ["{y:Three}.", {shot:'pick', sfx:'pop'}],
  ["Point at one stranger and say,", {}],
  ["your {r:turn}.", {say:'H', shot:'saythree'}],
  ["Now he's singing.", {shot:'him'}],
  ["The whole mall is {g:singing}.", {shot:'mallsing', sfx:'whoa'}],
  ["A lady asks,", {shot:'lady'}],
  ["is this a {y:wedding}?", {say:'L', shot:'ladyface'}],
  ["Follow me. Tomorrow: you answer his {b:phone} call.", {say:'H', shot:'follow', sfx:'coin'}],
  ["And nobody can stop,", {shot:'all'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'mall', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["{y:تْغَنِّي} وْعِيُونَك مْغَمَّضَة.", {shot:'open'}],
  ["وْبِأَعْلَى {r:صُوت}.", {shot:'loud', sfx:'horn'}],
  ["وْفَجْأَة تِسْمَعْهَا.", {shot:'stop'}],
  ["السَّمَّاعَة {r:مُو} شَابْكَة.", {shot:'phone', sfx:'thud'}],
  ["أَغْلَب النَّاس يِسْكِتُون.", {shot:'stare'}],
  ["{r:غَلَط}.", {shot:'weak'}],
  ["كِذَا صِرْت {o:اللِّي} غَنَّى.", {shot:'point'}],
  ["طَبِّق {y:ثَلَاث} خَطَوَات.", {shot:'three'}],
  ["{y:أَوَّلًا}.", {sfx:'pop'}],
  ["كَمِّل غْنَا وْسَوِّ {b:مُكَالَمَة}.", {shot:'call'}],
  ["قُول: إِي، غَنِّيتْهَا {o:لَك}.", {say:'H', shot:'sayone'}],
  ["{y:ثَانْيًا}.", {shot:'rings', sfx:'whistle'}],
  ["الجَوَّال رَن بْيَدَّك.", {}],
  ["رُد وْقُول:", {shot:'answer'}],
  ["مَعِي خَط {b:ثَانِي}.", {say:'H', shot:'saytwo'}],
  ["{y:ثَالْثًا}.", {shot:'pick', sfx:'pop'}],
  ["أَشِّر عَلَى وَاحِد وْقُول:", {}],
  ["{r:دُورَك}.", {say:'H', shot:'saythree'}],
  ["الحِين هُو يْغَنِّي.", {shot:'him'}],
  ["المُول كِلَّه {g:يْغَنِّي}.", {shot:'mallsing', sfx:'whoa'}],
  ["تِسْأَلَك وَحْدَة:", {shot:'lady'}],
  ["هَذَا {y:عِرْس}؟", {say:'L', shot:'ladyface'}],
  ["تَابِعْنِي. بُكْرَة تْرُد عَلَى {b:مُكَالَمَة} غِيرَك.", {say:'H', shot:'follow', sfx:'coin'}],
  ["وْمَحَد يِقْدَر يِسْكِت،", {shot:'all'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, crowdOf, handOf, mat, mesh, box} = api;
  const H = await person(V.hero), L = await person('Female_Adult_01','female'), M = await person('Male_Adult_08');
  const crowd = await crowdOf(10, V.extra);
  // earphones on the hero's head, a cable that hangs loose, and the phone
  const ears = [mesh(box(.035,.05,.035), mat(0xffffff), 0,0,0, scene), mesh(box(.035,.05,.035), mat(0xffffff), 0,0,0, scene)];
  const cable = mesh(box(.009,.42,.009), mat(0xffffff, {emissive:0x777777}), 0,0,0, scene);
  const plug = mesh(box(.045,.08,.03), mat(0xf5c518, {emissive:0xf5c518, emissiveIntensity:.5}), 0,0,0, scene);
  const phone = mesh(box(.1,.19,.018), mat(0x15161a, {emissive:0x2a6fb0, emissiveIntensity:.5}), 0,0,0, scene);
  const P = new T.Vector3();
  const kit = () => { const h = api.headOf(H), ry = H.g.rotation.y, side = new T.Vector3(Math.cos(ry), 0, -Math.sin(ry)), front = new T.Vector3(Math.sin(ry), 0, Math.cos(ry));
    ears.forEach((e,i) => { e.visible = true; e.position.copy(h).addScaledVector(side, i?.095:-.095).add(P.set(0,.06,0)); });
    cable.visible = plug.visible = true; cable.position.copy(h).addScaledVector(side, .11).addScaledVector(front, .16).add(P.set(0,-.17,0));
    plug.position.copy(cable.position).add(P.set(0,-.23,0)); };
  const hide = () => { ears.forEach(e => e.visible = false); cable.visible = plug.visible = phone.visible = false; };
  const hold = a => { phone.visible = true; phone.position.copy(handOf(a,'R')).add(P.set(0,.06,.04)); };
  const sing = (u, o={}) => put(H,{clip:'dancing_silly', face:'happy', t:u+.3, ...o});
  const watchers = u => { const spots = [[M,-1.15,-1.0],[L,1.1,-1.2],[crowd[0],-.35,-2.0],[crowd[1],.6,-2.3]];
    spots.forEach(([a,x,z],i) => put(a,{x, z, ry:-x*.3, off:i*.4, face:i%2?'shock':'flat'})); };
  const shots = {
   open(u){ hide(); sing(u); kit(); watchers(u); look(.25, 1.55, 3.0-u*.2, 0, 1.3, 0, 38); },
   loud(u){ hide(); sing(u+1, {face:'duck'}); kit(); face(H, 1.25-u*.1, 34, -.2); },
   stop(u){ hide(); put(H,{clip:'idle_neutral_01', face:'shock'}); kit(); face(H, .9-Math.min(.15,u*.2), 28); },
   phone(u){ hide(); put(H,{clip:'cell_phone_textmessage', face:'worried', t:u+1}); kit(); hold(H); look(.35, 1.45, 2.2-u*.1, .03, 1.35, 0, 36); },
   stare(u){ hide(); put(H,{z:.7, clip:'idle_nervous_01', face:'shock'}); crowd.forEach((c,i) => put(c,{x:((i%3)-1)*1.0+(i%2)*.18, z:-.6-Math.floor(i/3)*1.1, off:i*.3, face:i%3?'flat':'shock'}));
     look(0, 1.9, 4.9-u*.3, 0, 1.2, -.5, 38); },
   weak(u){ hide(); put(H,{clip:'idle_neutral_01', face:'flat'}); face(H, .8-Math.min(.1,u*.3), 28); },
   point(u){ hide(); put(H,{x:.45, ry:-.4, clip:'idle_nervous_01', face:'worried'}); put(M,{x:-.5, z:-.2, ry:.7, clip:'gestic_presentation_left_01', face:'happy', t:u+.5});
     put(L,{x:-1.2, z:-1.0, ry:.5, clip:'gestic_laugh_loud', face:'happy'}); look(0, 1.65, 3.6-u*.12, -.15, 1.2, -.2, 38); },
   three(u){ hide(); put(H,{clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(0, 1.55, 2.5-u*.15, 0, 1.33, 0, 36); watchers(u); },
   call(u){ hide(); put(H,{clip:'cell_phone_textmessage', face:'happy', t:u+1}); hold(H); watchers(u); look(-.5, 1.55, 2.7, 0, 1.25, 0, 38); },
   sayone(u){ hide(); put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.1-u*.04, 33, .2); },
   rings(u){ hide(); put(H,{x:.05, rz:Math.sin(u*30)*(u<.6?.04:0), clip:'cell_phone_textmessage', face:'shock', t:u+1}); hold(H); look(.3, 1.45, 2.1-u*.08, 0, 1.22, 0, 36); },
   answer(u){ hide(); put(H,{ry:.3, clip:'cell_phone_textmessage', face:'flat', t:u+2}); hold(H); watchers(u); look(.6, 1.6, 2.9-u*.1, 0, 1.25, 0, 38); },
   saytwo(u){ hide(); put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.15-u*.05, 34, -.25); },
   pick(u){ hide(); put(H,{x:-.45, ry:.8, clip:'gestic_presentation_left_01', face:'smug', t:u+.5}); put(M,{x:.5, ry:-.8, face:'shock'}); look(0, 1.65, 3.1-u*.12, 0, 1.3, 0, 36); },
   saythree(u){ hide(); put(H,{ry:.2, clip:'idle_neutral_01', face:'smug'}); face(H, 1.0-u*.05, 30); },
   him(u){ hide(); put(M,{clip:'dancing_silly', face:'happy', t:u+.5}); put(H,{x:-.95, z:-.5, ry:.5, clip:'cheer_01', face:'happy'}); look(.2, 1.55, 3.3-u*.15, -.2, 1.2, -.2, 38); },
   mallsing(u){ hide(); put(H,{z:.8, clip:'dancing_silly', face:'happy'}); crowd.forEach((c,i) => put(c,{x:((i%3)-1)*1.05+(i%2)*.2, z:-.6-Math.floor(i/3)*1.15, off:i*.23, clip:i%2?'dancing_silly':'cheer_01', face:'happy'}));
     look(.7, 2.6+u*.2, 5.2+u*.25, 0, 1.0, -.7, 40); },
   lady(u){ hide(); put(L,{x:-.45, ry:.65, clip:'gestic_talk_nervous_01', face:'worried'}); put(H,{x:.45, ry:-.65, clip:'dancing_silly', face:'happy'}); look(0, 1.65, 3.2-u*.1, 0, 1.3, 0, 36); },
   ladyface(u){ hide(); put(L,{clip:'idle_neutral_01', face:'worried'}); face(L, 1.1-Math.min(.1,u*.08), 32); },
   follow(u){ hide(); put(H,{clip:'gestic_talk_excited_01', face:'happy', t:u+.3}); face(H, 1.25-Math.min(.2,u*.06), 34); },
   all(u){ hide(); crowd.forEach((c,i) => put(c,{x:((i%3)-1)*1.0+(i%2)*.2, z:-1.2-Math.floor(i/3)*1.1, off:i*.23, clip:'dancing_silly', face:'happy'}));
     put(H,{z:.5, clip:'idle_nervous_01', face:'worried'}); look(.3, 2.0, 4.6-u*.2, 0, 1.15, -.5, 40); }
  };
  return {shots, cast:{H, L}};
 }});
