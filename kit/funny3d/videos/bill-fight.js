// "والله ما تدفع". A skit in Saudi dialect: two friends fight over the bill until they hear it. Arabic only. Dec 31 2026.
import {skit} from './_skit.js';
export default skit({
 ar: {set:'room', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:.9, lines:[
  ['H', "{r:وَالله} مَا تِدْفَع!", {shot:'open', sfx:'thud'}],
  ['M', "أَنَا {y:حَلَفْت} قَبْلَك!", {shot:'m1'}],
  ['H', "تِدْفَع وْأَنَا وَاقِف؟ {r:عَيْب!}", {shot:'h1'}],
  ['M', "اِقْعِد! لَو تِطَلِّع {y:بِطَاقْتَك} أَزْعَل!", {shot:'m2'}],
  ['H', "وَأَنَا أَزْعَل، وْأُمِّي تَزْعَل، {y:وْجِيرَانَّا} يَزْعَلُون!", {shot:'h4'}],
  ['W', "تَفَضَّلُوا. الحِسَاب {o:أَلْف وْمِيتَيْن} رِيَال.", {shot:'bill', gap:.3, react:'arrive', sfx:'coin'}],
  ['H', "خَلَاص. مَا أَقْدَر {y:أَكْسِر} حَلْفَك.", {shot:'h2', gap:1.1, react:'stare'}],
  ['M', "لَا عَادِي، {r:اِكْسِرَه!}", {shot:'m3'}],
  ['H', "أَبَد! أَنْت {y:حَلَفْت} قَبْلِي.", {shot:'h3'}],
  ['M', "طَيِّب، عِنْدَكُم {b:تَقْسِيط؟}", {shot:'ask', gap:1.0, react:'mstare'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), M = await person(V.extra), W = await person('Male_Adult_08');
  // a small round table with coffee and the bill
  const table = new T.Group(); scene.add(table); table.position.set(0,0,.42);
  const wood = mat(0x6e4a32, {roughness:.35});
  mesh(cyl(.34,.34,.04), wood, 0,.86,0, table); mesh(cyl(.035,.035,.86), mat(0x33261c), 0,.43,0, table); mesh(cyl(.2,.22,.03), mat(0x33261c), 0,.015,0, table);
  for(const [x,z] of [[-.19,.04],[.2,-.02]]){ mesh(cyl(.062,.062,.008), mat(0xf4efe4), x,.885,z, table); mesh(cyl(.034,.026,.052), mat(0xf4efe4), x,.915,z, table); }
  const folder = mesh(box(.15,.022,.21), mat(0x17151c, {roughness:.4}), .01,.892,.1, table);
  mesh(box(.11,.004,.15), mat(0xffffff, {emissive:0x555555}), 0,.014,0, folder);
  const hero = (o={}) => put(H,{x:-.34, z:0, ry:.7, ...o});
  const pal = (o={}) => put(M,{x:.34, z:0, ry:-.7, ...o});
  const waiter = (o={}) => put(W,{x:0, z:-.62, ry:0, ...o});
  const two = (h, m, y=1.3, d=3.9) => { table.visible = true; hero(h); pal(m); look(.02, y+.38, d, 0, y, 0, 36); };
  const one = (a, o, dist, side=0, fov=31) => { table.visible = false; put(a, o); face(a, dist, fov, side); };
  const shots = {
   open(u){ two({face:'angry', clip:'gestic_talk_excited_01', t:u+.6}, {face:'shock'}, 1.3, 3.6-u*.3); },
   m1(u){ one(M, {ry:-.35, face:'angry', clip:'gestic_talk_excited_01', t:u+.5}, 1.05-Math.min(.2,u*.12), .1); },
   h1(u){ one(H, {ry:.35, face:'shock', clip:'gestic_shrug_01', t:u+.7}, 1.0-Math.min(.14,u*.08), -.1); },
   m2(u){ two({face:'side'}, {face:'angry', clip:'gestic_presentation_left_01', t:u+.5}, 1.3, 3.7-u*.14); },
   h4(u){ one(H, {ry:.2, face:'angry', clip:'gestic_talk_excited_01', t:u+1.2}, 1.25-Math.min(.45,u*.18), 0); },
   arrive(u){ two({face:'happy'}, {face:'happy'}, 1.32, 3.9); waiter({z:-1.7+Math.min(1,u*3)*1.0, clip:'walk_neutral_01', face:'happy', t:u}); },
   bill(u){ one(W, {ry:0, face:'happy', clip:'gestic_talk_relaxed_01', t:u+.3}, 1.1-Math.min(.2,u*.06)); },
   stare(u){ two({face:'shock'}, {face:'shock'}, 1.34, 3.7-u*.35); waiter({face:'happy'}); },
   h2(u){ one(H, {ry:.3, rz:-.03, face:'worried', clip:'idle_nervous_01', t:u}, .98-Math.min(.16,u*.05), -.05); },
   m3(u){ one(M, {ry:-.3, face:'worried', clip:'gestic_talk_nervous_01', t:u+.4}, 1.0-Math.min(.14,u*.08), .08); },
   h3(u){ one(H, {ry:.25, face:'smug', clip:'gestic_talk_neutral_01', t:u+.6}, 1.05-Math.min(.2,u*.1), -.08); },
   mstare(u){ one(M, {ry:-.1, face:'flat'}, .9-Math.min(.2,u*.18), 0, 29); },
   ask(u){ const k = Math.min(1,u*1.6); one(M, {ry:-.1+k*.7, rz:k*.05, face:'worried'}, .82, 0, 29); }
  };
  return {shots, cast:{H, M, W}};
 }});
