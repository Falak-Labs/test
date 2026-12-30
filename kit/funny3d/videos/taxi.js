// "You fixed your hair / shemagh. The taxi stopped." IDEAS row 27, slot A, spoken follow. Dec 30 2026.
import {short} from './_short.js';
export default short({
 en: {set:'park', hero:'Male_Adult_13', lines:[
  ["You fix your {b:hair}.", {shot:'open'}],
  ["And a taxi {r:stops}.", {shot:'stops', sfx:'horn'}],
  ["The driver thinks you {y:waved}.", {shot:'driver'}],
  ["Most people just get in.", {shot:'climb'}],
  ["{r:Wrong}.", {shot:'weak', sfx:'thud'}],
  ["Now you're going to another {b:city}.", {shot:'ride', sfx:'whoa'}],
  ["Use {y:three} moves.", {shot:'three'}],
  ["{y:One}. Touch your head again and say,", {shot:'keep', sfx:'pop'}],
  ["I was only fixing my {o:hair}.", {say:'H', shot:'sayone'}],
  ["{y:Two}. Look at the {r:meter} and say,", {shot:'meter', sfx:'coin'}],
  ["wow, nice {b:numbers}.", {say:'H', shot:'saytwo'}],
  ["{y:Three}. Raise your hand and shout,", {shot:'raise', sfx:'pop'}],
  ["please {o:stop} here!", {say:'H', shot:'saythree'}],
  ["Now three more taxis {r:stop}.", {shot:'city', sfx:'horn'}],
  ["Follow me. Tomorrow you wave, and pay for {y:everyone}.", {say:'H', shot:'follow', sfx:'coin'}],
  ["You can never go home,", {shot:'crowd', sfx:'whoa'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'park', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["تْعَدِّل {b:شْمَاغَك}.", {shot:'open'}],
  ["وْيُوَقِّف لَك {r:تَكْسِي}.", {shot:'stops', sfx:'horn'}],
  ["السَّوَّاق يِحْسِبَك {y:أَشَّرْت} لَه.", {shot:'driver'}],
  ["أَغْلَب النَّاس يِرْكَبُون.", {shot:'climb'}],
  ["{r:غَلَط}.", {shot:'weak', sfx:'thud'}],
  ["الحِين إِنْت رَايِح {b:مَدِينَة} ثَانْيَة.", {shot:'ride', sfx:'whoa'}],
  ["طَبِّق {y:ثَلَاث} خَطَوَات.", {shot:'three'}],
  ["{y:أَوَّلًا}، المِس رَاسَك مَرَّة ثَانْيَة وْقُول:", {shot:'keep', sfx:'pop'}],
  ["كِنْت بَس أَعَدِّل {o:الشِّمَاغ}.", {say:'H', shot:'sayone'}],
  ["{y:ثَانْيًا}، طَالِع {r:العَدَّاد} وْقُول:", {shot:'meter', sfx:'coin'}],
  ["مَا شَاء الله، {b:أَرْقَام} حِلْوَة.", {say:'H', shot:'saytwo'}],
  ["{y:ثَالْثًا}، اِرْفَع إِيدَك وْصَارِخ:", {shot:'raise', sfx:'pop'}],
  ["{o:وَقَّف} هِنَا لَو سَمَحْت!", {say:'H', shot:'saythree'}],
  ["وِالحِين وَقَّف لَك {r:ثَلَاث} تَكَاسِي.", {shot:'city', sfx:'horn'}],
  ["تَابِعْنِي. بُكْرَة تْأَشِّر.. وْتِدْفَع عَن {y:الكِل}.", {say:'H', shot:'follow', sfx:'coin'}],
  ["وْمَا تِقْدَر تِرْجَع بِيتَك،", {shot:'crowd', sfx:'whoa'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, LANG, scene, look, face, put, person, crowdOf, headOf, mat, mesh, box, cyl, rbox, paint} = api;
  const H = await person(V.hero), D = await person('Business_Male_04');
  const crowd = await crowdOf(8, V.extra);
  // an open taxi, nose to the left, so both people stay in view
  const taxi = () => { const car = new T.Group(); scene.add(car); const body = paint(LANG==='ar' ? 0xe9edf2 : 0xf2b416), dark = mat(0x22242a);
    for(const z of [-.62,.62]) mesh(rbox(2.15,.52,.14), body, 0,.55,z, car);
    mesh(rbox(.55,.54,1.32), body, -1.02,.56,0, car); mesh(rbox(.34,.54,1.32), body, 1.07,.56,0, car); mesh(box(2.1,.1,1.3), dark, 0,.33,0, car);
    for(const z of [-.6,.6]) mesh(box(.05,.62,.05), dark, -.84,1.1,z, car); mesh(box(.05,.05,1.25), dark, -.84,1.41,0, car);
    for(let i=0;i<14;i++) mesh(box(.14,.09,.02), mat(i%2?0x15161a:(LANG==='ar'?0x1f8a5c:0xffffff)), -.91+i*.14,.6,.7, car, false);
    mesh(rbox(.36,.17,.2), mat(LANG==='ar'?0x1f8a5c:0xffffff, {emissive:LANG==='ar'?0x14603f:0x777766}), .95,.93,.35, car);
    for(const x of [-.78,.8]) for(const z of [-.68,.68]){ const w = mesh(cyl(.3,.3,.18), mat(0x1b1b1b), x,.3,z, car); w.rotation.x = Math.PI/2; const h = mesh(cyl(.13,.13,.2), mat(0xdddddd), x,.3,z, car); h.rotation.x = Math.PI/2; }
    return car; };
  const car = taxi(), more = [taxi(), taxi(), taxi()];
  // the meter on the dashboard
  const mc = document.createElement('canvas'); mc.width = 256; mc.height = 128; const mq = mc.getContext('2d'); const mtex = new T.CanvasTexture(mc); mtex.colorSpace = T.SRGBColorSpace;
  const meter = new T.Group(); scene.add(meter); mesh(rbox(.5,.3,.1), mat(0x1b1d22), 0,0,0, meter);
  mesh(new T.PlaneGeometry(.42,.21), new T.MeshBasicMaterial({map:mtex}), 0,0,.056, meter, false);
  const show = n => { mq.fillStyle = '#10130f'; mq.fillRect(0,0,256,128); mq.fillStyle = '#ff5a3c'; mq.font = '800 78px Poppins'; mq.textAlign = 'center'; mq.textBaseline = 'middle'; mq.fillText(n.toFixed(2), 128, 70); mtex.needsUpdate = true; };
  // the shemagh (Arabic hero): a checked cloth with a black agal, following the head
  const sh = new T.Group(); scene.add(sh);
  if(LANG === 'ar'){ const c = document.createElement('canvas'); c.width = c.height = 128; const q = c.getContext('2d'); q.fillStyle = '#f4f1ea'; q.fillRect(0,0,128,128); q.fillStyle = '#c4242b';
    for(let a=0;a<128;a+=16) for(let b=0;b<128;b+=16) q.fillRect(a+((b/16)%2)*8, b, 7, 7);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(3,2);
    const cloth = new T.MeshStandardMaterial({map:t, roughness:.95, side:T.DoubleSide});
    const top = mesh(new T.SphereGeometry(.128, 28, 14, 0, Math.PI*2, 0, Math.PI*.40), cloth, 0,.075,-.012, sh); top.scale.set(1,1.05,1.1);
    // drapes: sides and back, open at the face
    const drape = mesh(new T.CylinderGeometry(.128,.19,.27,32,1,true, Math.PI*.36, Math.PI*1.28), cloth, 0,-.028,-.012, sh); drape.scale.z = 1.05;
    for(const y of [.128,.148]){ const ring = mesh(new T.TorusGeometry(.103,.012,8,32), mat(0x0e0e10), 0,y,-.012, sh); ring.rotation.x = Math.PI/2; ring.scale.y = 1.1; } }
  const wear = () => { sh.visible = LANG === 'ar' && H.g.visible; if(!sh.visible) return; const h = headOf(H); sh.position.copy(h); sh.quaternion.copy(H.g.quaternion); };
  const touch = u => { const h = headOf(H), q = H.g.quaternion; const t = new T.Vector3(-.14, .1+Math.sin(u*9)*.018, .08).applyQuaternion(q).add(h);
    api.reach(H, 'R', t, new T.Vector3(-1,-.6,.1).applyQuaternion(q)); api.aim(H, 'R', new T.Vector3(.55,.8,.05).applyQuaternion(q), new T.Vector3(1,-.2,0).applyQuaternion(q)); api.curl(H, 'R', .25, .2); };
  const clear = () => { car.visible = true; car.position.set(0,0,0); more.forEach(c => c.visible = false); meter.visible = false; sh.visible = false; };
  const drive = (o={}) => put(D,{x:car.position.x-.38, y:-.3, z:car.position.z, ry:-.4, face:'happy', ...o});
  const ride = (o={}) => put(H,{x:car.position.x+.38, y:-.3, z:car.position.z, ry:-.35, face:'shock', ...o});
  const jam = () => { car.position.set(0,0,-1.3); drive({face:'side'}); more.forEach((c,i) => { c.visible = true; c.position.set([2.0,-2.0,.4][i], 0, [-3.6,-4.2,-6.4][i]); }); };
  const shots = {
   open(u){ clear(); car.visible = false; put(H,{clip:'idle_neutral_01', face:'smug', ry:.12}); touch(u); wear(); face(H, 1.75-Math.min(.18,u*.12), 32, .1, .02); },
   stops(u){ clear(); const k = Math.max(0,1-u*2.2); car.position.set(k*2.4,0,-.9); drive(); put(H,{x:-.1, z:.75, ry:-.15, face:'shock'}); touch(0); wear(); look(.1, 1.75, 4.9-u*.2, 0, 1.2, -.3, 40); },
   driver(u){ clear(); drive({ry:.35, clip:'gestic_presentation_left_01', t:u+.5}); look(-.55, 1.6, 3.0-u*.14, -.38, 1.12, 0, 36); },
   climb(u){ clear(); car.position.z = -.9; drive({ry:.4}); put(H,{x:.55-u*.1, z:.55-u*.35, ry:Math.PI+.7, clip:'walk_neutral_01', face:'flat'}); wear(); look(1.6, 1.75, 3.7, .1, 1.1, -.4, 40); },
   weak(u){ clear(); car.visible = false; put(H,{clip:'idle_neutral_01', face:'flat'}); wear(); face(H, 1.25-Math.min(.14,u*.4), 30); },
   ride(u){ clear(); car.position.x = .3-u*.35; drive({ry:.1}); ride({clip:'idle_nervous_01'}); wear(); look(0, 2.1, 5.2-u*.15, 0, .95, 0, 40); },
   three(u){ clear(); drive({face:'side'}); ride({ry:-.1, face:'smug', clip:'gestic_presentation_left_01', t:u+.4}); wear(); look(.6, 1.75, 3.5-u*.14, .3, 1.25, 0, 34); },
   keep(u){ clear(); drive({ry:.6, face:'happy'}); ride({ry:-.3, face:'worried'}); touch(u); wear(); look(.1, 1.75, 4.0-u*.14, 0, 1.2, 0, 36); },
   sayone(u){ clear(); car.visible = false; put(H,{clip:'idle_neutral_01', face:'worried'}); touch(u); wear(); face(H, 1.6-u*.06, 32, .12); },
   meter(u){ clear(); drive({ry:.3}); ride({face:'worried'}); meter.visible = true; show(18+u*31); meter.position.set(.02,1.02,.85); wear(); look(.1, 1.6, 3.4-u*.1, .08, 1.12, .2, 36); },
   saytwo(u){ clear(); car.visible = false; put(H,{clip:'idle_neutral_01', face:'duck'}); wear(); face(H, 1.6-u*.05, 34, -.12, -.06); },
   raise(u){ clear(); drive({face:'side'}); ride({ry:-.15, face:'angry', clip:'wave_01', t:u*1.5}); wear(); look(.2, 1.9, 4.6-u*.15, .1, 1.2, 0, 38); },
   saythree(u){ clear(); car.visible = false; put(H,{clip:'idle_neutral_01', arm:'wave_01', armT:.55, face:'shock'}); wear(); face(H, 1.5-u*.06, 34, -.15, .02); },
   city(u){ clear(); jam(); put(H,{x:.2, z:.9, ry:.1, clip:'wave_01', face:'shock'}); wear(); look(.6, 3.4+u*.2, 6.4+u*.25, 0, .9, -1.8, 42); },
   follow(u){ clear(); car.visible = false; put(H,{clip:'gestic_talk_excited_01', face:'happy', t:u+.3}); wear(); face(H, 1.55-Math.min(.2,u*.06), 34); },
   crowd(u){ clear(); jam(); put(H,{z:1.0, clip:'idle_nervous_01', face:'worried'}); wear();
     crowd.forEach((c,i) => put(c,{x:((i%3)-1)*1.15+(i%2)*.2, z:-.2-Math.floor(i/3)*1.0, off:i*.2, clip:i%2?'gestic_talk_excited_01':'wave_01', face:i%2?'angry':'happy'}));
     look(.7, 2.7, 5.6+u*.3, 0, 1.0, -.8, 40); }
  };
  return {shots, cast:{H, D}};
 }});
