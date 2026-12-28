// "He held the door for you. From very far." Test 14: one moment, 12 to 18 s, a pinned headline. Dec 28 2026.
import {short} from './_short.js';
export default short({
 en: {set:'mall', hero:'Male_Adult_13', headline:'He held the door. Too far.', lines:[
  ["He's holding the door for {o:you}.", {shot:'open'}],
  ["From very {r:far}.", {shot:'far', sfx:'whoa'}],
  ["So you start to {y:jog}.", {shot:'jog', sfx:'slide'}],
  ["You say,", {shot:'hero'}],
  ["oh, you really don't {b:have} to!", {say:'H'}],
  ["He says,", {shot:'holder'}],
  ["I already {r:started}.", {say:'M'}],
  ["Now you're {y:running}.", {shot:'sprint', sfx:'slide'}],
  ["For a door you didn't even {r:want},", {shot:'back', sfx:'thud'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'mall', hero:'Male_Adult_21', driver:'Male_Adult_19', headline:'مسك لك الباب.. من بعيد', lines:[
  ["مَاسِك لَك {o:البَاب}.", {shot:'open'}],
  ["مِن آخِر {r:الدِّنْيَا}.", {shot:'far', sfx:'whoa'}],
  ["فَصِرْت {y:تِهَرْوِل}.", {shot:'jog', sfx:'slide'}],
  ["تْقُول:", {shot:'hero'}],
  ["لَا لَا، وَالله مَا لَه {b:دَاعِي}!", {say:'H'}],
  ["يْقُول:", {shot:'holder'}],
  ["خَلَاص، أَنَا {r:بَدِيت}.", {say:'M'}],
  ["وِالحِين إِنْت {y:تِرْكِض}.", {shot:'sprint', sfx:'slide'}],
  ["عَشَان بَاب مَا {r:تِبِيه} أَصْلًا،", {shot:'back', sfx:'thud'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, mat, mesh, box} = api;
  const H = await person(V.hero), M = await person(V.driver || 'Male_Adult_08');
  // a tall glass door in its frame, standing in the hall; it is hinged on one side and held open
  const door = new T.Group(); door.position.set(-.5, 0, -1.4); scene.add(door);
  const frame = mat(0x7a4a28, {roughness:.5}), gold = mat(0xf0c24a, {metalness:.6, roughness:.25});
  for(const x of [-.62,.62]) mesh(box(.12,2.45,.16), frame, x,1.22,0, door); mesh(box(1.36,.14,.16), frame, 0,2.45,0, door);
  const leaf = new T.Group(); leaf.position.set(-.55,0,0); door.add(leaf);
  mesh(box(.98,2.3,.05), mat(0x9fd4ef, {transparent:true, opacity:.4, roughness:.1}), .49,1.18,0, leaf, false);
  for(const y of [.1,2.3]) mesh(box(1.0,.14,.07), frame, .49,y,0, leaf); mesh(box(.09,2.3,.07), frame, .95,1.18,0, leaf);
  mesh(box(.05,.34,.1), gold, .84,1.1,.02, leaf);
  const swing = k => leaf.rotation.y = -k*1.15;
  const holder = o => { swing(1); put(M,{x:-.02, z:-1.05, ry:.15, clip:'idle_neutral_01', arm:'wave_01', armT:.55, face:'happy', ...o}); };
  const shots = {
   // over the hero's shoulder: the man and his open door are far away
   open(u){ holder({}); put(H,{x:.45, z:2.6, ry:Math.PI+.1, face:'flat'}); look(.75, 1.95, 5.2-u*.5, -.3, 1.15, -1.2, 38); },
   far(u){ holder({}); put(H,{x:.2, z:5.5+u*.5, ry:Math.PI, face:'shock'}); look(.6, 2.7+u*.3, 10.5+u*.6, -.2, .9, 0, 38); },
   jog(u){ holder({}); put(H,{x:.3, z:2.8-u*.8, ry:Math.PI+.1, clip:'run_fast_01', face:'worried', t:u*.6}); look(1.7, 1.8, -.5, .25, 1.2, 2.2, 42); },
   hero(u){ holder({}); put(H,{x:.15, z:1.4-u*.25, ry:.12, clip:'run_fast_01', face:'happy', t:u*.5}); face(H, 1.35, 36, .1, .02); },
   holder(u){ holder({face:'smug'}); face(M, 1.2-Math.min(.12,u*.08), 32, .15); },
   sprint(u){ holder({face:'happy'}); put(H,{x:.3, z:2.4-u*1.1, ry:0, clip:'run_fast_01', face:'shock', t:u*1.3}); look(.3, 1.6, 5.2-u*.8, 0, 1.15, .4, 40); },
   back(u){ holder({face:'smug'}); put(H,{x:.55, z:-.25, ry:-.25, clip:'idle_nervous_01', face:'flat'}); look(1.0, 1.75, 3.6-u*.12, -.05, 1.2, -1.0, 40); }
  };
  return {shots, cast:{H, M}};
 }});
