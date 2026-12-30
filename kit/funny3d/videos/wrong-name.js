// "You answered for the wrong name." IDEAS row 15, slot C, test 14: one moment, pinned headline. Dec 30 2026.
import {short} from './_short.js';
export default short({
 en: {set:'room', headline:'That was not your name', hero:'Male_Adult_13', lines:[
  ["A quiet {b:waiting} room.", {shot:'open'}],
  ["The nurse calls, {y:Michael}.", {shot:'call'}],
  ["You jump up and shout, {r:here}!", {say:'H', shot:'here', sfx:'horn'}],
  ["You walk to her desk.", {shot:'walk'}],
  ["Then the real {o:Michael} stands up.", {shot:'real', sfx:'thud'}],
  ["Your name is {r:Kevin}.", {shot:'kevin'}],
  ["So you act like you're {g:stretching},", {shot:'stretch', sfx:'slide'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'room', headline:'هذا مو اسمك!', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["صَالَة اِنْتِظَار {b:هَادْيَة}.", {shot:'open'}],
  ["المُمَرِّضَة تْنَادِي: {y:مْحَمَّد}.", {shot:'call'}],
  ["تْنُط وْتْقُول بْكُل ثِقَة: {r:نَعَم}!", {say:'H', shot:'here', sfx:'horn'}],
  ["وْتِمْشِي لَيْن مَكْتَبْهَا.", {shot:'walk'}],
  ["وْيِقُوم {o:مْحَمَّد} الأَصْلِي.", {shot:'real', sfx:'thud'}],
  ["وْإِنْتَ اِسْمَك {r:فَهَد}.", {shot:'kevin'}],
  ["فَتْسَوِّي نَفْسَك {g:تِتْمَغَّط}،", {shot:'stretch', sfx:'slide'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), N = await person('Female_Adult_01','female'), M = await person('Male_Adult_08'), B = await person('Business_Female_02','female');
  const blue = mat(0x2f6b8b), wood = mat(0x8a5a34);
  const chair = (x,z) => { const g = new T.Group(); g.position.set(x,0,z); scene.add(g); mesh(box(.55,.07,.45), blue, 0,.55,0, g); mesh(box(.55,.6,.07), blue, 0,.9,-.25, g);
    for(const a of [-.23,.23]) for(const b of [-.18,.18]) mesh(box(.05,.55,.05), mat(0x333a44), a,.27,b, g); return g; };
  const chairs = [chair(0,0), chair(-.75,-.5), chair(.75,-.5)];
  const desk = new T.Group(); scene.add(desk); mesh(box(.9,.95,.45), wood, 0,.475,0, desk); mesh(box(1.0,.07,.55), mat(0xe9d9bd), 0,.985,0, desk); mesh(box(.3,.22,.04), mat(0x23262d), -.2,1.13,0, desk);
  const clear = () => { desk.visible = false; chairs.forEach(c => c.visible = true); };
  // a real sitting pose: thighs forward, shins down
  const bend = (b, axis, ang) => { const par = b.parent.getWorldQuaternion(new T.Quaternion()), w = b.getWorldQuaternion(new T.Quaternion());
    b.quaternion.copy(par.invert().multiply(new T.Quaternion().setFromAxisAngle(axis, ang)).multiply(w)); b.updateMatrixWorld(true); };
  const sit = (a,x,z,o) => { put(a,{x, y:-.34, z, clip:'idle_neutral_01', ...o}); const right = new T.Vector3(1,0,0).applyQuaternion(a.g.quaternion);
    for(const s of ['L','R']){ bend(a.bones[`Bip01_${s}_Thigh`], right, -1.5); bend(a.bones[`Bip01_${s}_Calf`], right, 1.5); } };
  const others = (f, fb) => { sit(M,-.75,-.5,{face:f, ry:.25, off:.6}); sit(B,.75,-.5,{face:fb||f, ry:-.25, off:1.4}); };
  const counter = () => { desk.visible = true; desk.position.set(.75,0,.35); put(N,{x:.78, z:-.15, ry:-.6, face:'side'}); };
  const shots = {
   open(u){ clear(); sit(H,0,0,{face:'worried'}); others('flat'); look(1.25-Math.min(.3,u*.15), 1.6, 2.6-Math.min(.3,u*.2), 0, 1.08, .1, 36); },
   call(u){ clear(); chairs.forEach(c => c.visible = false); desk.visible = true; desk.position.set(0,0,.4); put(N,{z:0, clip:'gestic_talk_neutral_01', face:'happy', t:u+.5}); look(.3, 1.65, 2.9-u*.12, 0, 1.35, 0, 36); },
   here(u){ clear(); put(H,{z:.15, clip:'cheer_01', face:'happy', t:u+.5}); others('shock'); look(0, 1.7, 3.6-u*.2, 0, 1.3, 0, 38); },
   walk(u){ clear(); chairs.forEach(c => c.visible = false); counter(); put(H,{x:-.6+Math.min(u,1.2)*.5, z:.35, ry:1.0, clip:'walk_neutral_01', face:'smug', t:u}); look(-.2, 1.7, 3.7-u*.1, .1, 1.2, 0, 38); },
   real(u){ clear(); chairs.forEach(c => c.visible = false); counter(); put(H,{x:.12, z:.3, ry:-.35, face:'shock'}); put(M,{x:-.62, z:.25, ry:.7, clip:'gestic_talk_neutral_01', face:'angry'}); look(0, 1.75, 3.5-u*.12, 0, 1.3, 0, 36); },
   kevin(u){ clear(); chairs.forEach(c => c.visible = false); put(H,{clip:'idle_neutral_01', face:'worried'}); face(H, 1.35-Math.min(.2,u*.12), 30); },
   stretch(u){ clear(); chairs.forEach(c => c.visible = false); counter(); put(H,{x:-.1, z:.35, clip:'idle_neutral_01', face:'duck'});
     const k = Math.min(1,u*2.4); for(const [s,sg] of [['R',-1],['L',1]]){ api.reach(H, s, new T.Vector3(-.1+sg*(.26+.1*k), 1.3+.6*k, .42), new T.Vector3(sg,-.2,0)); api.curl(H,s,.1,.1); }
     put(M,{x:-.95, z:-.1, ry:.7, face:'flat'}); look(0, 1.9, 4.1-u*.14, 0, 1.3, 0, 38); }
  };
  return {shots, cast:{H}};
 }});
