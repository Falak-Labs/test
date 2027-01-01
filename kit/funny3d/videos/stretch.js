// "You stretched in class. The teacher picked you." IDEAS row 32, slot A, skit. Jan 1 2027.
// New touch of this run: a sign in the scene that flips its words on the punchline.
import {skit} from './_skit.js';
import {gag} from './_gag.js';
export default skit({
 en: {set:'room', hero:'Male_Adult_13', extra:'Male_Adult_01', tail:.9, lines:[
  ['T', "{y:Excellent!} A volunteer.", {shot:'open', sfx:'pop', tag:'[delighted]'}],
  ['H', "I was {b:stretching!}", {shot:'h1', tag:'[panicked]'}],
  ['T', "Then stretch to the {o:board.}", {shot:'t1', tag:'[firmly]'}],
  ['F', "Finally. A {y:hero.}", {shot:'f1', sfx:'pop', tag:'[relieved]'}],
  ['H', "Um. Is that a {r:letter?}", {shot:'hboard', gap:.4, react:'hstare', tag:'[nervously]'}],
  ['T', "Oh, you want a {o:harder} one?", {shot:'t2', sfx:'coin', tag:'[excited]'}],
  ['H', "No! That was an {r:itch!}", {shot:'h2', tag:'[shouting]'}],
  ['T', "Very advanced. Very {y:brave.}", {shot:'t3', tag:'[approvingly]'}],
  ['H', "Sir, I'm the {b:window} guy.", {shot:'h3', gap:1.0, react:'stare', sfx:'thud', tag:'[deadpan]'}],
  ['F', "Follow. Tomorrow he wants your {b:dad.}", {shot:'f2', tag:'[whispers]'}],
  ['T', "Not anymore. You're {r:enrolled.}", {shot:'end', gap:.6, react:'t4', sfx:'coin', tag:'[cheerfully]'}]]},
 ar: {set:'room', hero:'Male_Adult_21', extra:'Male_Adult_19', tail:1.3, lines:[
  ['T', "مَا شَاء الله! {y:مْتَطَوِّع}.", {shot:'open', sfx:'pop', tag:'[delighted]'}],
  ['H', "كِنْت {b:أَتْمَغَّط} يَا أُسْتَاذ!", {shot:'h1', tag:'[panicked]'}],
  ['T', "تْمَغَّط لِين {o:السَّبُّورَة.}", {shot:'t1', tag:'[firmly]'}],
  ['F', "أَخِيرًا.. {y:بَطَل.}", {shot:'f1', sfx:'pop', tag:'[relieved]'}],
  ['H', "هَذَا.. {r:حَرْف؟}", {shot:'hboard', gap:.4, react:'hstare', tag:'[nervously]'}],
  ['T', "تِبِي سُؤَال {o:أَصْعَب؟} أَبْشِر!", {shot:'t2', sfx:'coin', tag:'[excited]'}],
  ['H', "لَا! هَذِي {r:حَكَّة!}", {shot:'h2', tag:'[shouting]'}],
  ['T', "حَكَّة {y:دُكْتُورَاه} مَا شَاء الله.", {shot:'t3', tag:'[approvingly]'}],
  ['H', "يَا أُسْتَاذ.. أَنَا رَاعِي {b:المُكَيِّف.}", {shot:'h3', gap:1.0, react:'stare', sfx:'thud', tag:'[deadpan]'}],
  ['F', "تَابِعُونَا.. بُكْرَة يَبِي {b:أَبُوك.}", {shot:'f2', tag:'[whispers]'}],
  ['T', "خَلَاص.. صِرْت {r:طَالِب} عِنْدِي.", {shot:'end', gap:1.2, react:'t4', sfx:'coin', tag:'[cheerfully]'}]]},
 async stage(api){
  const {V, look, face, put, person, mat, mesh, box, cyl, scene, T} = api, {ar, sign} = gag(api);
  const H = await person(V.hero), F = await person(V.extra), Tc = await person('Business_Male_04');
  const board = sign(1.3, .6, 0, 2.18, -.45);
  const math = () => board.write('#1f4d3a', [[ar?'مين يحلّها؟':'WHO CAN SOLVE IT?', ar?60:46, '#faca33'], ['7x² + ∫ y = ?', 88, '#ffffff']]);
  const won = () => board.write('#b23a48', [[ar?'طالب جديد':'NEW STUDENT', ar?92:76, '#ffffff'], [ar?'إنت':'YOU', ar?110:100, '#faca33']]);
  const desk = new T.Group(); scene.add(desk); mesh(box(.6,.05,.4), mat(0x8a5a34), 0,.82,.45, desk); mesh(box(.5,.8,.04), mat(0x5a3a26), 0,.4,.45, desk); mesh(box(.2,.02,.14), mat(0xffffff), .05,.855,.45, desk); desk.position.x = -.4;
  const clear = () => { board.visible = desk.visible = false; };
  const one = (a, o, dist, side=0, fov=31) => { clear(); put(a, o); face(a, dist, fov, side); };
  const hero = (o={}) => put(H,{x:-.36, z:0, ry:.35, ...o}), teach = (o={}) => put(Tc,{x:.4, z:-.1, ry:-.5, ...o});
  const wide = (h, t, d=3.9, y=1.5) => { clear(); math(); hero(h); teach(t); look(0, 1.75, d, 0, y, 0, 37); };
  const shots = {
   open(u){ wide({face:'shock', arm:'wave_01', armT:.55+Math.sin(u*6)*.1}, {face:'happy', clip:'gestic_presentation_left_01', t:u+.5}, 4.0-u*.25); desk.visible = true; },
   h1(u){ one(H, {ry:.25, face:'shock', clip:'gestic_talk_nervous_01', t:u+.5}, 1.05-Math.min(.16,u*.09), -.06); },
   t1(u){ one(Tc, {ry:-.15, face:'happy', clip:'gestic_presentation_left_01', t:u+.6}, 1.15-Math.min(.2,u*.1), .06); },
   f1(u){ one(F, {ry:-.2, face:'happy', clip:'gestic_talk_relaxed_01', t:u+.4}, 1.1-Math.min(.18,u*.1), .06); },
   hstare(u){ wide({face:'worried', clip:'idle_scratch_head_01', t:u+1}, {face:'happy'}, 3.4-u*.3, 1.65); },
   hboard(u){ one(H, {ry:.15, face:'worried', clip:'idle_scratch_head_01', t:u+1.4}, 1.1-Math.min(.16,u*.09), -.04); },
   t2(u){ wide({face:'shock', clip:'idle_scratch_head_01', t:u+1.8}, {face:'happy', clip:'cheer_01', t:u+.4}, 3.6-u*.25); },
   h2(u){ one(H, {ry:.25, face:'angry', clip:'gestic_talk_excited_01', t:u+1}, 1.15-Math.min(.25,u*.14)); },
   t3(u){ one(Tc, {ry:0, face:'smug', clip:'gestic_talk_neutral_01', t:u+.3}, 1.0-Math.min(.16,u*.09), .06); },
   stare(u){ one(H, {ry:0, face:'flat'}, .82-Math.min(.1,u*.08), 0, 28); },
   h3(u){ one(H, {ry:0, face:'flat'}, .95-Math.min(.14,u*.08), 0, 29); },
   f2(u){ one(F, {ry:-.35, face:'smug', clip:'gestic_talk_relaxed_01', t:u+.8}, .95-Math.min(.14,u*.08), .08); },
   t4(u){ one(Tc, {ry:-.1, face:'happy'}, .95-u*.15, .04); },
   end(u){ clear(); won(); hero({x:-.34, face:'shock'}); teach({x:.36, face:'laugh', clip:'cheer_01', t:u+.4}); look(0, 1.75, 3.7-u*.2, 0, 1.58, 0, 36); }
  };
  return {shots, cast:{H, F, T:Tc}};
 }});
