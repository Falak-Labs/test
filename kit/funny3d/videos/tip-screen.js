// "The tip screen." A skit: the customer, the cashier and Kevin talk. American daily life. Dec 31 2026.
import {skit} from './_skit.js';
export default skit({
 en: {set:'mall', hero:'Male_Adult_13', tail:.9, lines:[
  ['C', "It's just gonna ask you a {y:quick} question.", {shot:'turn', tag:'[cheerfully]'}],
  ['H', "{r:Twenty-five} percent? I got the water {y:myself}.", {shot:'hero1', gap:.25, react:'screen', tag:'[confused]'}],
  ['C', "And I watched {o:really} hard.", {shot:'cash1', gap:.2, tag:'[sincerely]'}],
  ['H', "Okay. Where's {y:no} tip?", {shot:'hero2', gap:.25, tag:'[whispers]'}],
  ['C', "{r:Kevin!} Come here. He's {y:looking} for it.", {shot:'call', sfx:'horn', tag:'[shouting]'}],
  ['K', "It's okay, man. I didn't {b:need} to eat.", {shot:'kevin', gap:.55, react:'arrive', sfx:'pop', tag:'[sadly]'}],
  ['H', "{r:Fine!} Twenty-five!", {shot:'hero3', tag:'[exasperated]'}],
  ['C', "Yay! You want a {y:receipt?}", {shot:'cash2', sfx:'coin', tag:'[excited]'}],
  ['H', "No.", {shot:'hero4', gap:.3, tag:'[deadpan]'}],
  ['K', "Wow. He doesn't even want to {r:remember} us.", {shot:'kevin2', gap:.9, react:'stare', tag:'[hurt, quietly]'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), C = await person('Female_Adult_01','female'), K = await person('Male_Adult_08');
  // the counter, the water and the screen that asks
  const desk = new T.Group(); scene.add(desk); desk.position.set(.46,0,.32);
  mesh(box(.92,.95,.34), mat(0x6e4a32, {roughness:.45}), 0,.475,0, desk); mesh(box(1.0,.06,.44), mat(0xe9d9bd, {roughness:.25}), 0,.98,0, desk);
  mesh(cyl(.042,.042,.2), mat(0x8fd0ff, {roughness:.1, metalness:.3}), -.34,1.11,.08, desk); mesh(cyl(.02,.02,.035), mat(0x2a6fb0), -.34,1.23,.08, desk);
  const cv = document.createElement('canvas'); cv.width = 400; cv.height = 300; const g = cv.getContext('2d');
  g.fillStyle = '#f7f5ef'; g.fillRect(0,0,400,300); g.fillStyle = '#17151c'; g.textAlign = 'center'; g.font = '800 40px Poppins'; g.fillText('Add a tip?', 200, 58);
  [['25%',20],['30%',145],['40%',270]].forEach(([t,x]) => { g.fillStyle = '#2f7d4f'; g.beginPath(); g.roundRect(x,90,110,120,18); g.fill(); g.fillStyle = '#fff'; g.font = '800 42px Poppins'; g.fillText(t, x+55, 166); });
  g.fillStyle = '#b9b5ad'; g.font = '800 17px Poppins'; g.fillText('no tip', 200, 272);
  const map = new T.CanvasTexture(cv); map.colorSpace = T.SRGBColorSpace;
  const pad = new T.Group(); desk.add(pad); pad.position.set(-.08,1.2,.1);
  mesh(box(.38,.29,.025), mat(0x15161a, {roughness:.3}), 0,0,0, pad);
  const glass = new T.Mesh(new T.PlaneGeometry(.35,.26), new T.MeshBasicMaterial({map, color:0xd8d8d8})); glass.position.z = .0135; pad.add(glass);
  mesh(cyl(.02,.03,.1), mat(0x33343a), -.08,1.06,.08, desk);
  const cash = (o={}) => put(C,{x:.4, z:-.12, ry:-.5, ...o});
  const hero = (o={}) => put(H,{x:-.32, z:.22, ry:.75, ...o});
  const kev = (o={}) => put(K,{x:.02, z:-.8, ry:.05, ...o});
  const both = (h, c) => { desk.visible = true; hero(h); cash(c); };
  const one = (a, o, dist, side=0, fov=31) => { desk.visible = false; put(a, o); face(a, dist, fov, side); };
  const shots = {
   turn(u){ both({face:'flat'}, {face:'happy', clip:'gestic_presentation_left_01', t:u+.4}); pad.rotation.y = -.55*(1-Math.min(1,u*2.2));
     look(-.05, 1.66, 3.9-u*.22, .03, 1.28, 0, 36); },
   screen(u){ desk.visible = true; cash({face:'happy'}); pad.rotation.y = 0; look(.38, 1.38, 2.35-u*.2, .38, 1.22, .4, 34); },
   hero1(u){ one(H, {ry:.35, face:'shock', clip:'gestic_talk_neutral_01', t:u+.6}, 1.0-Math.min(.12,u*.05), -.1); },
   cash1(u){ one(C, {ry:-.3, face:'happy'}, 1.0-Math.min(.2,u*.12), .12); },
   hero2(u){ one(H, {ry:.55, rz:.05, face:'side'}, .82-Math.min(.1,u*.04), .05, 29); },
   call(u){ both({face:'worried'}, {ry:-1.9, face:'happy', clip:'wave_01', t:u+.6}); look(.05, 1.68, 3.8-u*.1, .04, 1.34, 0, 36); },
   arrive(u){ both({face:'worried'}, {face:'happy'}); kev({z:-1.9+u*1.8, clip:'walk_neutral_01', face:'worried', t:u}); look(0, 1.74, 3.9, 0, 1.34, -.3, 36); },
   kevin(u){ one(K, {ry:-.12, rz:-.04, face:'worried', clip:'idle_nervous_01', t:u}, 1.05-Math.min(.2,u*.08)); },
   hero3(u){ one(H, {ry:.3, face:'angry', clip:'gestic_shrug_01', t:u+.8}, 1.1-Math.min(.25,u*.2)); },
   cash2(u){ both({face:'flat'}, {face:'happy', clip:'cheer_01', t:u+.4}); kev({face:'happy'}); look(.05, 1.7, 3.9-u*.15, .03, 1.34, -.2, 36); },
   hero4(u){ one(H, {ry:0, face:'flat'}, .78, 0, 28); },
   stare(u){ both({face:'flat'}, {face:'shock'}); kev({face:'worried'}); look(.02, 1.72, 3.9-u*.25, .02, 1.36, -.25, 34); },
   kevin2(u){ one(K, {ry:0, face:'worried'}, .95-Math.min(.22,u*.07), 0, 29); }
  };
  return {shots, cast:{H, C, K}};
 }});
