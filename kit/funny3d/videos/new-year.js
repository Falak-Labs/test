// "New year, new me. For forty seconds." IDEAS row 48, slot C, skit. Jan 1 2027. No spoken follow (control).
import {skit} from './_skit.js';
import {gag} from './_gag.js';
export default skit({
 en: {set:'room', hero:'Male_Adult_13', extra:'Male_Adult_01', tail:1.3, lines:[
  ['H', "{y:New year.} New me!", {shot:'open', sfx:'pop', tag:'[excited]'}],
  ['F', "Nice! For how {b:long?}", {shot:'f1', tag:'[cheerfully]'}],
  ['H', "{g:Forever.} I've changed.", {shot:'h1', tag:'[proudly]'}],
  ['H', "Okay. Forever is {r:over.}", {shot:'h2', gap:1.5, react:'fall', sfx:'thud', tag:'[exhausted]'}],
  ['F', "It's been {o:forty seconds.}", {shot:'f2', tag:'[deadpan]'}],
  ['H', "I met the {y:new me.}", {shot:'h3', tag:'[seriously]'}],
  ['F', "And?", {shot:'f3', tag:'[curious]'}],
  ['H', "Didn't {r:like} him.", {shot:'h4', gap:1.0, react:'pizza', tag:'[deadpan]'}],
  ['F', "You paid for a {o:whole year} of gym!", {shot:'f4', sfx:'whoa', tag:'[shouting]'}],
  ['H', "That was {b:him.}", {shot:'h5', tag:'[calmly]'}],
  ['F', "The gym just {y:called.} They miss you.", {shot:'f5', sfx:'coin', tag:'[teasingly]'}],
  ['H', "Tell them the new guy {r:quit.}", {shot:'end', gap:1.4, react:'stare', sfx:'pop', tag:'[deadpan]'}]]},
 ar: {set:'room', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:.9, lines:[
  ['H', "مِن اليُوم.. {y:رِيجِيم!}", {shot:'open', sfx:'pop', tag:'[excited]'}],
  ['M', "مِن بُكْرَة يَا وَلَدِي.. اليُوم {b:كَبْسَة.}", {shot:'m1', tag:'[sweetly]'}],
  ['H', "لَا يُبَه، أَنَا {g:إِنْسَان جَدِيد.}", {shot:'h1', tag:'[proudly]'}],
  ['M', "وِالإِنْسَان الجَدِيد مَا {o:يْجُوع؟}", {shot:'m2', tag:'[teasingly]'}],
  ['H', "طَيِّب.. {r:لُقْمَة} وَحْدَة.", {shot:'h2', gap:1.0, react:'fall', sfx:'thud', tag:'[whispers]'}],
  ['M', "هَذِي {o:الصَّحْن} كِلَّه!", {shot:'m3', sfx:'whoa', tag:'[shouting]'}],
  ['H', "مُو أَنَا.. هَذَا {y:القَدِيم.}", {shot:'h3', tag:'[seriously]'}],
  ['M', "وْمِين اللِّي أَكَل {b:الثَّانِي؟}", {shot:'m4', tag:'[curious]'}],
  ['H', "هَذَا الجَدِيد.. طِلَع {r:جُوعَان.}", {shot:'h4', gap:.6, react:'pizza', tag:'[deadpan]'}],
  ['H', "طَيِّب.. {g:وْبُكْرَة؟}", {shot:'h5', tag:'[curious]'}],
  ['M', "بُكْرَة {y:مَنْدِي.}", {shot:'m5', sfx:'coin', tag:'[sweetly]'}],
  ['H', "أَشُوفَك {r:السَّنَة الجَايَة} يَا رِيجِيم.", {shot:'end', gap:.9, react:'stare', sfx:'pop', tag:'[deadpan]'}]]},
 async stage(api){
  const {V, look, face, put, person, mat, mesh, box, cyl, scene, T, ball} = api, {ar, sign} = gag(api);
  const H = await person(V.hero), F = await person(V.extra);
  const board = sign(.86, .7, .05, 2.07, -.45);
  const jan = () => board.write('#fbf8f0', [[ar?'يناير':'JANUARY', ar?110:100, '#d42a20'], ['1', 210, '#15161a']]);
  const next = () => board.write('#fbf8f0', [[ar?'الريجيم':'NEW ME', ar?120:120, '#15161a'], [ar?'السنة الجاية':'NEXT YEAR', ar?110:100, '#d42a20']]);
  // a treadmill, and then a plate of food
  const mill = new T.Group(); scene.add(mill); const dark = mat(0x22252b, {metalness:.5, roughness:.4});
  mesh(box(.62,.1,1.3), dark, 0,.05,0, mill); mesh(box(.48,.02,1.2), mat(0x0d0e10), 0,.11,0, mill); for(const s of [-1,1]) mesh(cyl(.02,.02,1.05), dark, s*.3,.58,.55, mill); mesh(box(.68,.12,.08), dark, 0,1.12,.55, mill); mesh(box(.2,.07,.02), new T.MeshBasicMaterial({color:0x7cdf6b}), 0,1.13,.595, mill);
  const food = new T.Group(); scene.add(food);
  const wood = mat(0x6e4a32); mesh(cyl(.3,.3,.04), wood, 0,-.05,0, food); mesh(cyl(.035,.035,.78), mat(0x33261c), 0,-.45,0, food); mesh(cyl(.2,.15,.04), mat(0xffffff), 0,0,0, food);
  if(ar){ mesh(ball(.15), mat(0xe8b23a), 0,.04,0, food).scale.y = .55; mesh(ball(.07), mat(0xa0522d), .02,.13,0, food).scale.set(1.3,.7,.9); }
  else { mesh(cyl(.16,.16,.025), mat(0xd9a05a), 0,.035,0, food); mesh(cyl(.14,.14,.012), mat(0xe8c15a), 0,.055,0, food); for(let i=0;i<6;i++) mesh(cyl(.022,.022,.012), mat(0xb23a28), .08*Math.cos(i),.064,.08*Math.sin(i*1.9), food); }
  const clear = () => { board.visible = mill.visible = food.visible = false; };
  const one = (a, o, dist, side=0, fov=31) => { clear(); put(a, o); face(a, dist, fov, side); };
  const plate = (x) => { food.visible = true; food.position.set(x,.88,.5); };
  const pair = (h, f, z=3.8) => { clear(); jan(); put(H,{x:-.38, ry:.4, ...h}); put(F,{x:.42, z:-.1, ry:-.45, ...f}); look(0, 1.75, z, 0, 1.48, 0, 37); };
  const shots = {
   open(u){ clear(); jan(); mill.visible = true; mill.position.set(-.1,0,0); put(H,{x:-.1, y:.11, ry:.15, face:'happy', clip:'run_fast_01', t:u}); look(.9-u*.2, 1.7, 3.9, -.02, 1.45, 0, 37); },
   f1(u){ one(F, {ry:-.25, face:'happy', clip:'gestic_talk_relaxed_01', t:u+.4}, 1.1-Math.min(.18,u*.1), .06); },
   h1(u){ one(H, {ry:.2, face:'smug', clip:'gestic_talk_neutral_01', t:u+.4}, 1.05-Math.min(.16,u*.09), -.05); },
   fall(u){ clear(); jan(); mill.visible = true; mill.position.set(0,0,0); put(H,{x:0, y:.11, ry:.1, face:'worried', clip:'walk_bruised', t:u*.5}); look(.6, 1.7, 3.5-u*.4, 0, 1.35, 0, 37); },
   h2(u){ one(H, {ry:.15, face:'worried', clip:'idle_nervous_01', t:u}, 1.0-Math.min(.16,u*.09), -.04); },
   f2(u){ one(F, {ry:-.15, face:'flat'}, 1.0-Math.min(.16,u*.09), .06); },
   h3(u){ one(H, {ry:.35, face:'flat', clip:'gestic_talk_neutral_02', t:u+.4}, 1.05-Math.min(.14,u*.08), -.06); plate(-.1); },
   f3(u){ one(F, {ry:-.4, face:'side'}, .92-Math.min(.12,u*.1), .07); },
   pizza(u){ pair({face:'flat'}, {face:'shock'}, 3.2-u*.4); plate(-.28); },
   h4(u){ one(H, {ry:.1, face:'flat'}, .95-Math.min(.14,u*.08), 0, 29); },
   f4(u){ one(F, {ry:-.25, face:'angry', clip:'gestic_talk_excited_01', t:u+.6}, 1.15-Math.min(.25,u*.12), .07); },
   h5(u){ one(H, {ry:.3, face: ar?'worried':'smug', clip:'gestic_shrug_01', t:u+.6}, 1.1-Math.min(.16,u*.1), -.05); },
   m1(u){ pair({face:'happy'}, {face:'happy', clip:'gestic_presentation_left_01', t:u+.5}, 3.6-u*.2); plate(.22); },
   m2(u){ one(F, {ry:-.3, face:'smug', clip:'gestic_talk_relaxed_01', t:u+.5}, 1.05-Math.min(.16,u*.09), .06); },
   m3(u){ pair({face:'shock'}, {face:'angry', clip:'gestic_talk_excited_01', t:u+.5}, 3.4-u*.2); plate(-.28); },
   m4(u){ one(F, {ry:-.35, face:'side'}, 1.0-Math.min(.14,u*.09), .07); },
   m5(u){ one(F, {ry:-.15, face:'happy', clip:'gestic_talk_neutral_01', t:u+.5}, .95-Math.min(.14,u*.08), .05); },
   f5(u){ one(F, {ry:-.2, face:'smug', clip:'gestic_talk_relaxed_01', t:u+.3}, 1.0-Math.min(.16,u*.09), .06); },
   stare(u){ one(H, {ry:0, face:'flat'}, .8-u*.1, 0, 28); },
   end(u){ pair({face:'smug', clip:'gestic_shrug_01', t:u+.4}, {face:'flat'}, 3.7-u*.2); next(); plate(-.28); }
  };
  const cast = {H}; cast[ar?'M':'F'] = F;
  return {shots, cast};
 }});
