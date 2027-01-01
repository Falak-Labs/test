// "Dad set the Wi-Fi to family hours." IDEAS row 50, slot B, skit. Jan 1 2027.
import {skit} from './_skit.js';
import {gag} from './_gag.js';
export default skit({
 en: {set:'room', hero:'Male_Adult_13', extra:'Male_Adult_08', tail:.9, lines:[
  ['D', "{y:Ding ding!} Wi-Fi is closed.", {shot:'open', sfx:'coin', tag:'[cheerfully]'}],
  ['H', "Dad, it's the {b:last round!}", {shot:'h1', tag:'[panicked]'}],
  ['D', "Come back at {o:seven.}", {shot:'d1', tag:'[deadpan]'}],
  ['H', "I'm your {r:son!}", {shot:'h2', tag:'[shouting]'}],
  ['D', "Sons wait in {y:line.}", {shot:'d2', sfx:'pop', tag:'[calmly]'}],
  ['M', "I have a {b:video call!}", {shot:'m1', sfx:'whoa', tag:'[annoyed]'}],
  ['D', "Do you have an {o:appointment?}", {shot:'d3', gap:.5, react:'mstare', tag:'[politely]'}],
  ['H', "What if I wash the {y:dishes?}", {shot:'h3', tag:'[pleading]'}],
  ['D', "Gold plan. {g:Three} minutes.", {shot:'two', sfx:'coin', tag:'[delighted]'}],
  ['D', "Wait. My data just {r:died.}", {shot:'dphone', gap:.8, react:'dlook', sfx:'thud', tag:'[worried]'}],
  ['M', "Follow. Tomorrow, no {b:plumber.}", {shot:'m2', tag:'[whispers]'}],
  ['D', "Son... when do we {y:open?}", {shot:'end', gap:.9, react:'hsmug', sfx:'pop', tag:'[sweetly]'}]]},
 ar: {set:'room', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:1.3, lines:[
  ['D', "{y:تِنْ تِنْ!} الوَاي فَاي سَكَّر.", {shot:'open', sfx:'coin', tag:'[cheerfully]'}],
  ['H', "يُبَه، {b:آخِر قِيم!}", {shot:'h1', tag:'[panicked]'}],
  ['D', "رَاجِعْنَا {o:بُكْرَة.}", {shot:'d1', tag:'[deadpan]'}],
  ['H', "أَنَا {r:وَلَدَك!}", {shot:'h2', tag:'[shouting]'}],
  ['D', "خُذ {y:رَقَم} وِانْتَظِر.", {shot:'d2', sfx:'pop', tag:'[calmly]'}],
  ['M', "أَنَا عِنْدِي {b:مُكَالْمَة!}", {shot:'m1', sfx:'whoa', tag:'[annoyed]'}],
  ['D', "حَاجِز {o:مَوْعِد؟}", {shot:'d3', gap:.9, react:'mstare', tag:'[politely]'}],
  ['H', "طَيِّب أَغْسِل {y:المَوَاعِين؟}", {shot:'h3', tag:'[pleading]'}],
  ['D', "بَاقَة الذَّهَب.. {g:ثَلَاث دَقَايِق.}", {shot:'two', sfx:'coin', tag:'[delighted]'}],
  ['D', "لَحْظَة.. بَاقَتِي {r:خِلْصَت.}", {shot:'dphone', gap:.8, react:'dlook', sfx:'thud', tag:'[worried]'}],
  ['M', "تَابِعُونَا.. بُكْرَة: لَا {b:سَبَّاك.}", {shot:'m2', tag:'[whispers]'}],
  ['D', "يَا وَلَدِي.. مَتَى {y:الدَّوَام؟}", {shot:'end', gap:1.4, react:'hsmug', sfx:'pop', tag:'[sweetly]'}]]},
 async stage(api){
  const {V, look, face, put, person, mat, mesh, box, cyl, scene, T, ball} = api, {ar, sign} = gag(api);
  const H = await person(V.hero), D = await person(V.extra), M = ar ? await person('Male_Adult_01') : await person('Female_Adult_01','female');
  const board = sign(1.15, .56, .1, 2.17, -.45);
  const shut = () => board.write('#b23a48', [[ar?'واي فاي العائلة':'FAMILY WI-FI', ar?78:70, '#ffffff'], [ar?'مغلق ٩ م':'CLOSED 9 PM', ar?96:86, '#faca33']]);
  const open = () => board.write('#2f7d4f', [[ar?'عميل جديد':'NEW CUSTOMER', ar?86:66, '#ffffff'], [ar?'أبوي':'DAD', ar?110:100, '#faca33']]);
  const stand = new T.Group(); scene.add(stand); mesh(box(.5,.05,.36), mat(0x8a5a34), 0,.9,.4, stand); mesh(box(.06,.9,.06), mat(0x33261c), 0,.45,.4, stand);
  mesh(box(.3,.07,.18), mat(0xf4efe4), 0,.96,.4, stand); for(const s of [-1,1]) mesh(cyl(.012,.012,.2), mat(0x15161a), s*.12,1.08,.34, stand);
  for(let i=0;i<3;i++) mesh(ball(.012), new T.MeshBasicMaterial({color:0xff3b30}), -.06+i*.06,.965,.495, stand);
  const gold = mat(0xe8b23a, {metalness:.8, roughness:.25}); mesh(cyl(.03,.075,.1), gold, .19,.98,.42, stand); mesh(ball(.02), gold, .19,1.04,.42, stand);
  stand.position.x = .12;
  const phone = api.phone('chat');
  const clear = () => { board.visible = stand.visible = phone.visible = false; };
  const one = (a, o, dist, side=0, fov=31) => { clear(); put(a, o); face(a, dist, fov, side); };
  const hero = (o={}) => put(H,{x:-.38, z:0, ry:.45, ...o}), dad = (o={}) => put(D,{x:.44, z:-.05, ry:-.4, ...o});
  const wide = (h, d, z=3.9) => { clear(); shut(); stand.visible = true; hero(h); dad(d); look(0, 1.75, z, 0, 1.48, 0, 37); };
  const shots = {
   open(u){ wide({face:'shock', clip:'gestic_talk_nervous_01', t:u+.4}, {face:'happy', clip:'wave_01', t:u*1.6+.4}, 4.0-u*.25); api.view(H, phone, 'R', {x:-.12, y:1.2, z:.28}); },
   h1(u){ one(H, {ry:.25, face:'shock', clip:'gestic_talk_excited_01', t:u+.5}, 1.05-Math.min(.16,u*.09), -.06); },
   d1(u){ one(D, {ry:-.2, face:'flat'}, 1.05-Math.min(.2,u*.12), .06); },
   h2(u){ one(H, {ry:.25, face:'angry', clip:'gestic_talk_excited_01', t:u+1.1}, 1.15-Math.min(.25,u*.14)); },
   d2(u){ one(D, {ry:0, face:'smug', clip:'gestic_presentation_left_01', t:u+.5}, 1.2-Math.min(.2,u*.1), .06); },
   m1(u){ one(M, {ry:.2, face:'angry', clip:'gestic_talk_excited_01', t:u+.4}, 1.1-Math.min(.2,u*.12), -.06); api.ear(M, phone, 'L'); },
   mstare(u){ clear(); shut(); stand.visible = true; put(M,{x:-.38, ry:.5, face:'flat'}); dad({face:'happy'}); look(0, 1.75, 3.5-u*.4, 0, 1.52, 0, 36); },
   d3(u){ one(D, {ry:-.35, face:'happy', clip:'gestic_talk_relaxed_01', t:u+.3}, 1.0-Math.min(.16,u*.09), .07); },
   h3(u){ one(H, {ry:.4, face:'worried', clip:'gestic_talk_nervous_01', t:u+1.3}, 1.0-Math.min(.14,u*.08), -.06); },
   two(u){ wide({face:'worried'}, {face:'happy', clip:'cheer_01', t:u+.4}, 3.6-u*.2); },
   dlook(u){ clear(); dad({x:0, ry:0, face:'shock'}); api.view(D, phone, 'R', {x:-.06, y:1.38, z:.3}); look(0, 1.7, 2.3-u*.4, 0, 1.52, 0, 36); },
   dphone(u){ one(D, {ry:0, face:'shock'}, 1.1-Math.min(.2,u*.12), .03); },
   m2(u){ one(M, {ry:.3, face:'smug', clip:'gestic_talk_relaxed_01', t:u+.5}, .95-Math.min(.14,u*.08), -.07); },
   hsmug(u){ one(H, {ry:.35, face:'smug'}, .9-u*.12, -.03, 29); },
   end(u){ clear(); open(); stand.visible = true; hero({face:'smug', clip:'gestic_shrug_01', t:u+.4}); dad({face:'worried', clip:'gestic_talk_nervous_01', t:u+.4}); look(0, 1.75, 3.6-u*.2, 0, 1.55, 0, 36); }
  };
  return {shots, cast:{H, D, M}};
 }});
