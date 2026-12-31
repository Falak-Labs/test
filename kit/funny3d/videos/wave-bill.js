// "You waved at your friend. The waiter brought the bill." IDEAS row 28, slot A, skit. Dec 31 2026.
// New touch of this run: a money board in the scene that jumps every time the hero moves.
import {skit} from './_skit.js';
export default skit({
 en: {set:'room', hero:'Male_Adult_13', extra:'Male_Adult_01', tail:.9, lines:[
  ['W', "You {y:waved}. Here's your bill.", {shot:'open', sfx:'coin', tag:'[cheerfully]'}],
  ['H', "I waved at my {b:friend}!", {shot:'h1', tag:'[panicked]'}],
  ['W', "Very {o:confident} wave, sir.", {shot:'w0', tag:'[approvingly]'}],
  ['F', "Aww. You're paying for {y:us?}", {shot:'f1', sfx:'pop', tag:'[touched]'}],
  ['H', "No! No, no, {r:no!}", {shot:'hwave', tag:'[shouting]'}],
  ['W', "Another wave. {o:Table six} thanks you.", {shot:'board', gap:.3, react:'w6', sfx:'coin', tag:'[delighted]'}],
  ['F', "Guys! Order the {y:lobster!}", {shot:'f2', sfx:'pop', tag:'[shouting]'}],
  ['H', "You're not my {r:friend} anymore!", {shot:'h4', tag:'[furious]'}],
  ['H', "Okay. I'm not {r:moving.}", {shot:'h2', gap:.3, tag:'[whispers]'}],
  ['F', "Aw, come on. {y:High five!}", {shot:'five', sfx:'pop', tag:'[cheerfully]'}],
  ['W', "He {y:blinked!} Twenty-five percent tip!", {shot:'w1', gap:1.1, react:'stare', sfx:'coin', tag:'[excited]'}]]},
 ar: {set:'room', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:.9, lines:[
  ['W', "سَمّ طَال عُمْرَك.. هَذَا {y:الحِسَاب}.", {shot:'open', sfx:'coin', tag:'[cheerfully]'}],
  ['H', "أَنَا أَأَشِّر {b:لِخْوَيِّي!}", {shot:'h1', tag:'[panicked]'}],
  ['W', "تَلْوِيحَة {o:وَاثْقَة} مَا شَاء الله.", {shot:'w0', tag:'[approvingly]'}],
  ['F', "كَفُو! بِتِدْفَع {y:عَنَّا؟}", {shot:'f1', sfx:'pop', tag:'[touched]'}],
  ['H', "لَا لَا، وَالله {r:لَا!}", {shot:'hwave', tag:'[shouting]'}],
  ['W', "أَبْشِر! وِالطَّاوْلَة {o:الثَّانْيَة} بَعَد.", {shot:'board', gap:.3, react:'w6', sfx:'coin', tag:'[delighted]'}],
  ['F', "يَا عِيَال! اطْلُبُوا {y:مَنْدِي!}", {shot:'f2', sfx:'pop', tag:'[shouting]'}],
  ['H', "مَا عَاد إِنْت {r:خْوَيِّي!}", {shot:'h4', tag:'[furious]'}],
  ['H', "خَلَاص.. مَا رَاح {r:أَتْحَرَّك.}", {shot:'h2', gap:.3, tag:'[whispers]'}],
  ['F', "تَكْفَى، هَات {y:كَفَّك!}", {shot:'five', sfx:'pop', tag:'[cheerfully]'}],
  ['W', "{y:رَمَش!} يَعْنِي مُوَافِق عَلَى الحَلَا!", {shot:'w1', gap:1.6, react:'stare', sfx:'coin', tag:'[excited]'}]]},
 async stage(api){
  const {T, V, LANG, scene, look, face, put, person, headOf, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), F = await person(V.extra), W = await person('Business_Male_04');
  const ar = LANG === 'ar';
  const canvasTex = (w,h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return [c.getContext('2d'), t]; };
  const text = (g, s, x, y, size, col) => { g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = ar?'rtl':'ltr'; g.font = `800 ${size}px ${ar?'Tajawal':'Poppins'}`; g.fillText(s, x, y); };
  // the money board
  const [bg, btex] = canvasTex(512,256);
  const board = new T.Group(); scene.add(board);
  mesh(box(.56,.3,.04), mat(0x15161a), 0,0,0, board);
  const screen = new T.Mesh(new T.PlaneGeometry(.52,.26), new T.MeshBasicMaterial({map:btex, color:0xd0d0d0})); screen.position.z = .022; board.add(screen);
  const money = n => { bg.fillStyle = '#10130f'; bg.fillRect(0,0,512,256); text(bg, ar?'الحساب':'YOUR BILL', 256, 60, 62, '#ffffff');
    text(bg, ar ? n.toLocaleString('en-US')+' ريال' : '$'+n.toLocaleString('en-US'), 256, 172, 100, '#ff5a3c'); btex.needsUpdate = true; board.visible = true; };
  // the bill in the waiter's hand
  const [pg, ptex] = canvasTex(300,420);
  pg.fillStyle = '#fbf8f0'; pg.fillRect(0,0,300,420); text(pg, ar?'الحساب':'BILL', 150, 75, ar?72:104, '#d42a20');
  pg.fillStyle = '#55524c'; for(let i=0;i<6;i++){ pg.fillRect(40, 160+i*36, 150, 12); pg.fillRect(220, 160+i*36, 40, 12); }
  const bill = new T.Group(); scene.add(bill); const paper = new T.Mesh(new T.PlaneGeometry(.2,.28), new T.MeshBasicMaterial({map:ptex, color:0xe8e8e8, side:T.DoubleSide})); paper.position.y = .06; bill.add(paper);
  // two round tables
  const wood = mat(0x6e4a32, {roughness:.35}), dark = mat(0x33261c), white = mat(0xf4efe4);
  const table = x => { const g = new T.Group(); scene.add(g); mesh(cyl(.3,.3,.04), wood, 0,.8,0, g); mesh(cyl(.035,.035,.8), dark, 0,.4,0, g); mesh(cyl(.2,.22,.03), dark, 0,.015,0, g);
    for(const [a,b] of [[-.13,.05],[.14,-.03]]){ mesh(cyl(.1,.1,.012), white, a,.828,b, g); mesh(cyl(.035,.028,.07), mat(0xb0773f), a+.02,.87,b-.1, g); } g.position.set(x,0,.42); return g; };
  const t1 = table(-.36), t2 = table(.62);
  const clear = () => { bill.visible = board.visible = false; t1.visible = t2.visible = false; t2.position.set(.62,0,.42); };
  const hero = (o={}) => put(H,{x:-.34, z:0, ry:.35, ...o});
  const pal = (o={}) => put(F,{x:.55, z:-.55, ry:-.45, ...o});
  const waiter = (o={}) => { put(W,{x:.34, z:.05, ry:-.45, face:'happy', ...o}); api.offer(W,'R',bill,{x:.12, y:1.22, z:.34}); };
  const one = (a, o, dist, side=0, fov=31) => { clear(); put(a, o); face(a, dist, fov, side); };
  const room = (n, h, f, w) => { clear(); t1.visible = t2.visible = true; hero(h); pal(f); if(w) waiter(w); money(n); board.position.set(.02,2.02,-.25); };
  const shots = {
   w0(u){ one(W, {ry:0, face:'happy', clip:'gestic_talk_neutral_01', t:u+.5}, 1.15-Math.min(.2,u*.1), .06); },
   h4(u){ one(H, {ry:.25, face:'angry', clip:'gestic_talk_excited_01', t:u+1}, 1.15-Math.min(.3,u*.15)); },
   five(u){ clear(); t1.visible = true; hero({face:'flat'}); pal({x:.34, z:-.1, ry:-.7, face:'happy', clip:'wave_01', t:u+.55}); look(.05, 1.75, 3.5-u*.2, 0, 1.42, 0, 36); },
   open(u){ clear(); hero({x:-.2, ry:.2, face:'shock', arm:'wave_01', armT:.55+Math.sin(u*7)*.12}); waiter({x:.36}); money(ar?80:40); board.position.set(.02,2.12,-.3);
     look(-.04, 1.72, 3.9-u*.2, -.04, 1.45, 0, 37); },
   h1(u){ one(H, {ry:.3, face:'shock', clip:'gestic_talk_nervous_01', t:u+.5}, 1.05-Math.min(.14,u*.08), -.06); },
   f1(u){ one(F, {ry:-.25, face:'happy', clip:'gestic_talk_relaxed_01', t:u+.4}, 1.1-Math.min(.2,u*.1), .08); },
   hwave(u){ room(ar?640:320, {face:'shock', clip:'wave_01', t:u*1.8+.4}, {face:'happy'}, {}); look(.1, 1.75, 4.3-u*.15, .08, 1.38, 0, 38); },
   w6(u){ room(ar?1900:910, {face:'shock'}, {face:'happy', clip:'cheer_01', t:u+.4}, {}); look(.05, 1.85, 3.9-u*.3, .04, 1.62, -.2, 36); },
   board(u){ one(W, {ry:0, face:'happy', clip:'gestic_presentation_left_01', t:u+.4}, 1.2-Math.min(.2,u*.08)); },
   f2(u){ room(ar?2750:1340, {face:'worried'}, {ry:-.2, face:'laugh', clip:'cheer_01', t:u+.8}, null); look(.3, 1.75, 3.7-u*.14, .2, 1.45, -.3, 38); },
   h2(u){ one(H, {ry:.15, face:'flat'}, .9-Math.min(.14,u*.1), 0, 29); },
   stare(u){ one(H, {ry:0, face: u>.55 && u<.8 ? 'duck' : 'flat'}, .72-Math.min(.1,u*.08), 0, 27);
     const m = u>.55 && u<.8; for(const x of H.morphs){ for(const k of ['AK_09_EyeBlinkLeft','AK_10_EyeBlinkRight']){ const i = x.morphTargetDictionary[k]; if(i!==undefined) x.morphTargetInfluences[i] = m?1:0; } } },
   w1(u){ room(ar?3438:1675, {face:'shock'}, {face:'laugh'}, {clip:'cheer_01', t:u+.4}); look(.05, 1.8, 3.8-u*.2, .05, 1.5, -.1, 36); }
  };
  return {shots, cast:{H, F, W}};
 }});
