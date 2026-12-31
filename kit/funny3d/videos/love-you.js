// "He said love you. You said love you too. He was talking to his mum." IDEAS row 39, slot C, skit. Dec 31 2026.
import {skit} from './_skit.js';
export default skit({
 en: {set:'mall', hero:'Male_Adult_13', extra:'Male_Adult_01', tail:.9, lines:[
  ['F', "Okay. {r:Love you.}", {shot:'open', sfx:'pop', tag:'[warmly]'}],
  ['H', "...Love you {y:too.}", {shot:'h1', gap:.7, react:'hstare', tag:'[shyly]'}],
  ['F', "Uh. I'm on the {b:phone.}", {shot:'show', sfx:'thud', tag:'[confused]'}],
  ['H', "I know! I meant your {y:mom.}", {shot:'h2', tag:'[panicked]'}],
  ['F', "You love my {r:mom?}", {shot:'f4', tag:'[confused]'}],
  ['H', "As a {y:concept.}", {shot:'h4', tag:'[nervously]'}],
  ['M', "Who is that? Is that {r:love?}", {shot:'mum', gap:.3, react:'fstare', sfx:'whoa', tag:'[excited]'}],
  ['F', "Nobody, Mom! A guy from {o:accounting.}", {shot:'f1', tag:'[annoyed]'}],
  ['M', "Bring him to {y:dinner.} Tonight.", {shot:'mum2', sfx:'pop', tag:'[firmly]'}],
  ['F', "Dad's already firing up the {o:grill.}", {shot:'f5', sfx:'pop', tag:'[resigned]'}],
  ['H', "I'm so busy, ma'am.", {shot:'h3', tag:'[nervously]'}],
  ['M', "Call me {r:Mom.} You started it.", {shot:'mum3', gap:1.1, react:'two', tag:'[sweetly]'}]]},
 ar: {set:'mall', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:.9, lines:[
  ['F', "يَا {r:حَبِيبِي}، وَحَشْتِنِي.", {shot:'open', sfx:'pop', tag:'[warmly]'}],
  ['H', "وِإِنْت {y:أَكْثَر} وَالله.", {shot:'h1', gap:.7, react:'hstare', tag:'[shyly]'}],
  ['F', "أَنَا أَكَلِّم {b:بِالجَوَّال.}", {shot:'show', sfx:'thud', tag:'[confused]'}],
  ['H', "أَدْرِي! أَقْصِد {y:الوَالْدَة.}", {shot:'h2', tag:'[panicked]'}],
  ['F', "تِحِبّ {r:أُمِّي؟}", {shot:'f4', tag:'[confused]'}],
  ['H', "مِثْل أُمِّي، {y:يَعْنِي!}", {shot:'h4', tag:'[nervously]'}],
  ['M', "مِين هَذَا اللي {r:وَحَشْتَه؟}", {shot:'mum', gap:.3, react:'fstare', sfx:'whoa', tag:'[excited]'}],
  ['F', "وَلَا أَحَد يُمَّه، {o:مُحَاسِب} عِنْدَنَا.", {shot:'f1', tag:'[annoyed]'}],
  ['M', "جِيبَه عَلَى {y:العَشَا.} اللَّيْلَة.", {shot:'mum2', sfx:'pop', tag:'[firmly]'}],
  ['F', "أَبْشِرَك، أَبُوي ذَبَح {o:الخَرُوف.}", {shot:'f5', sfx:'pop', tag:'[resigned]'}],
  ['H', "وَالله مَشْغُول يَا خَالَة.", {shot:'h3', tag:'[nervously]'}],
  ['M', "مَشْغُول؟ وَأَنْت {r:تْقُول} وَحَشْتِنِي!", {shot:'mum3', gap:1.1, react:'two', tag:'[sharply]'}]]},
 async stage(api){
  const {T, V, LANG, scene, look, face, put, person, headOf, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), F = await person(V.extra);
  const ar = LANG === 'ar';
  const phone = api.phone('call'), big = api.phone('call');
  // Mum is heard on the speaker: her words come from the phone, held up for both to see
  const canvasTex = (w,h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return [c.getContext('2d'), t]; };
  const [g, tex] = canvasTex(400,640);
  const card = new T.Group(); scene.add(card);
  mesh(box(.33,.52,.03), mat(0x15161c), 0,0,0, card);
  const lcd = new T.Mesh(new T.PlaneGeometry(.3,.49), new T.MeshBasicMaterial({map:tex, color:0xd8d8d8})); lcd.position.z = .017; card.add(lcd);
  const ring = n => { const grad = g.createLinearGradient(0,0,0,640); grad.addColorStop(0,'#3d6fd0'); grad.addColorStop(1,'#132447'); g.fillStyle = grad; g.fillRect(0,0,400,640);
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = ar?'rtl':'ltr'; g.fillStyle = '#fff'; g.font = `800 ${ar?110:96}px ${ar?'Tajawal':'Poppins'}`; g.fillText(ar?'أمي':'MOM', 200, 110);
    g.font = `800 ${ar?44:36}px ${ar?'Tajawal':'Poppins'}`; g.fillText(ar?'مكبر الصوت':'SPEAKER ON', 200, 200);
    g.fillStyle = '#7cdf6b'; for(let i=0;i<9;i++){ const h = 30 + 120*Math.abs(Math.sin(n*11+i*1.3)); g.fillRect(52+i*34, 390-h/2, 20, h); }
    g.fillStyle = '#ff3b30'; g.beginPath(); g.arc(200,560,46,0,7); g.fill(); tex.needsUpdate = true; };
  const clear = () => { phone.visible = big.visible = card.visible = false; };
  // the friend faces the hero and talks into the phone at the FAR ear, so the hero cannot see it
  const friend = (o={}) => { put(F,{x:.3, z:0, ry:-.7, ...o}); };
  const hero = (o={}) => put(H,{x:-.3, z:0, ry:.7, ...o});
  const two = (h, f, y=1.42, d=3.5) => { clear(); hero(h); friend(f); look(.02, y+.3, d, 0, y, 0, 36); };
  const one = (a, o, dist, side=0, fov=31) => { clear(); put(a, o); face(a, dist, fov, side); };
  const mum = (u, d) => { clear(); card.visible = true; ring(u); card.position.set(0,1.5,.35); hero({face:'shock', x:-.34, z:-.25, ry:.4}); friend({face:'worried', x:.34, z:-.25, ry:-.4}); look(0, 1.72, d+.9, 0, 1.5, 0, 36); };
  const shots = {
   f4(u){ one(F, {ry:-.45, face:'shock'}, 1.0-Math.min(.2,u*.15), .08); api.ear(F, phone, 'L'); },
   h4(u){ one(H, {ry:.3, face:'duck', clip:'gestic_shrug_01', t:u+.8}, 1.1-Math.min(.2,u*.12), -.05); },
   f5(u){ one(F, {ry:-.15, face:'flat', clip:'gestic_shrug_01', t:u+.7}, 1.1-Math.min(.2,u*.1), .08); },
   open(u){ two({face:'shock'}, {face:'happy', ry:-.6}, 1.45, 3.6-u*.25); api.ear(F, phone, 'L'); },
   hstare(u){ one(H, {ry:.55, face:'worried'}, .95-Math.min(.2,u*.25), 0, 29); },
   h1(u){ one(H, {ry:.55, face:'happy', clip:'gestic_talk_relaxed_01', t:u+.3}, .9-Math.min(.14,u*.08), 0, 29); },
   show(u){ clear(); put(F,{ry:-.2, face:'shock'}); api.ear(F, phone, 'L'); face(F, 1.3-Math.min(.2,u*.1), 32, .05); },
   h2(u){ one(H, {ry:.4, face:'worried', clip:'gestic_talk_nervous_01', t:u+.5}, 1.05-Math.min(.16,u*.09), -.06); },
   fstare(u){ two({face:'shock'}, {face:'shock'}, 1.45, 3.3-u*.5); api.view(F, phone, 'R', {x:.14, y:1.3, z:.3, show:true}); },
   mum(u){ mum(u, 2.9-u*.2); },
   f1(u){ one(F, {ry:-.3, face:'angry', clip:'gestic_talk_excited_01', t:u+.6}, 1.1-Math.min(.2,u*.1), .08); },
   mum2(u){ mum(u, 2.4-u*.15); },
   h3(u){ one(H, {ry:.3, face:'worried', clip:'idle_nervous_01', t:u}, 1.0-Math.min(.16,u*.09), -.05); },
   two(u){ two({face:'shock'}, {face:'flat'}, 1.45, 3.2-u*.4); api.view(F, phone, 'R', {x:.14, y:1.3, z:.3, show:true}); },
   mum3(u){ mum(u, 2.2-u*.2); }
  };
  const M = F;   // mum has no body: no lips to move
  return {shots, cast:{H, F, M:{}}};
 }});
