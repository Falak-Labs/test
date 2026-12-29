// "You sat in his chair." Slot B, test 15: spoken follow that promises the automatic door. Dec 29 2026.
import {short} from './_short.js';
export default short({
 en: {set:'room', hero:'Male_Adult_13', lines:[
  ["He's standing there with {y:two} coffees.", {shot:'open', sfx:'thud'}],
  ["Looking at your {r:chair}.", {shot:'chair'}],
  ["Your chair is {r:his} chair.", {shot:'both'}],
  ["Most people get up.", {shot:'stare'}],
  ["{r:Wrong}.", {shot:'weak'}],
  ["Now you're the chair {o:thief}.", {shot:'point'}],
  ["{y:One}. Take a coffee.", {shot:'take', sfx:'pop'}],
  ["Say, you {g:remembered}!", {say:'H', shot:'sayone'}],
  ["{y:Two}. Ask about his family.", {shot:'ask', sfx:'pop'}],
  ["Say, how's your {b:mom}?", {say:'H', shot:'saytwo'}],
  ["{y:Three}. Point at the other chair.", {shot:'other', sfx:'pop'}],
  ["Say, sit, you look {o:tired}.", {say:'H', shot:'saythree'}],
  ["He sits. Now you're {g:friends}.", {shot:'sits', sfx:'coin'}],
  ["He's telling you about his {r:divorce}.", {shot:'story', sfx:'whoa'}],
  ["Follow me. Tomorrow: the door {b:ignores} you.", {say:'H', shot:'follow', sfx:'coin'}],
  ["Send this to your chair thief.", {shot:'send'}],
  ["You can never leave,", {shot:'all'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'room', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["وَاقِف قِدَّامَك وْمَعَه {y:قَهْوَتِين}.", {shot:'open', sfx:'thud'}],
  ["وْيِطَالِع {r:كُرْسِيَّك}.", {shot:'chair'}],
  ["كُرْسِيَّك هُو {r:كُرْسِيَّه}.", {shot:'both'}],
  ["أَغْلَب النَّاس يِقُومُون.", {shot:'stare'}],
  ["{r:غَلَط}.", {shot:'weak'}],
  ["كِذَا صِرْت {o:حَرَامِي} الكَرَاسِي.", {shot:'point'}],
  ["{y:أَوَّلًا}، خُذ قَهْوَة.", {shot:'take', sfx:'pop'}],
  ["قُول: {g:تِذَكَّرْتِنِي}!", {say:'H', shot:'sayone'}],
  ["{y:ثَانْيًا}، اِسْأَل عَن أَهْلَه.", {shot:'ask', sfx:'pop'}],
  ["قُول: كِيف {b:الوَالْدَة}؟", {say:'H', shot:'saytwo'}],
  ["{y:ثَالْثًا}، أَشِّر عَلَى الكُرْسِي الثَّانِي.", {shot:'other', sfx:'pop'}],
  ["قُول: اِقْعِد، شَكْلَك {o:تَعْبَان}.", {say:'H', shot:'saythree'}],
  ["قَعَد. وِالحِين إِنْتُو {g:أَصْحَاب}.", {shot:'sits', sfx:'coin'}],
  ["وْبَدَا يِحْكِي لَك عَن {r:طَلَاقَه}.", {shot:'story', sfx:'whoa'}],
  ["تَابِعْنِي. بُكْرَة البَاب {b:ما يْشُوفَك}.", {say:'H', shot:'follow', sfx:'coin'}],
  ["اِرْسِلْهَا لِحَرَامِي كُرْسِيَّك.", {shot:'send'}],
  ["وْمَا تِقْدَر تِمْشِي أَبَد،", {shot:'all'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, crowdOf, handOf, mat, mesh, box, cyl} = api;
  const H = await person(V.hero), M = await person('Male_Adult_08'), L = await person('Female_Adult_01','female');
  const P = new T.Vector3(), wood = mat(0x8a5a34), red = mat(0xc0392b);
  const table = new T.Group(); scene.add(table);
  mesh(cyl(.2,.2,.05), wood, 0,.82,.2, table); mesh(cyl(.035,.05,.82), mat(0x333a44), 0,.41,.2, table);
  const chair = x => { const g = new T.Group(); g.position.x = x; scene.add(g); mesh(box(.55,.07,.5), red, 0,.55,0, g); mesh(box(.55,.75,.07), red, 0,.95,-.27, g);
    for(const a of [-.23,.23]) for(const b of [-.2,.2]) mesh(box(.05,.55,.05), mat(0x333a44), a,.27,b, g); mesh(box(.66,.6,.1), red, 0,.3,.27, g); for(const a of [-.33,.33]) mesh(box(.12,.24,.56), red, a,.7,0, g); return g; };
  const mineChair = chair(-.48), otherChair = chair(.5);
  const cup = () => { const g = new T.Group(); g.scale.setScalar(.75); mesh(cyl(.065,.05,.17), mat(0xffffff, {emissive:0x333333}), 0,0,0, g); mesh(cyl(.07,.07,.03), mat(0x6b4a2f), 0,.095,0, g); scene.add(g); return g; };
  const c1 = cup(), c2 = cup();
  const hands = () => { c1.visible = c2.visible = true; c1.position.copy(handOf(M,'R')).add(P.set(0,.04,.04)); c2.position.copy(handOf(M,'L')).add(P.set(0,.04,.04)); };
  const clear = () => { table.visible = mineChair.visible = otherChair.visible = true; c1.visible = c2.visible = false; };
  // the hero sits: lowered into the red chair
  const sit = (o={}) => put(H,{x:-.48, y:-.36, z:0, ry:.25, ...o});
  const him = (o={}) => { put(M,{x:.42, z:.1, ry:-.5, clip:'idle_neutral_01', face:'flat', ...o}); hands(); };
  const wide = (u, d=4.3) => look(0, 1.75, d-u*.1, 0, 1.0, 0, 37);
  const onTable = () => { c1.visible = c2.visible = true; c1.position.set(-.08,.95,.22); c2.position.set(.08,.95,.22); };
  const shots = {
   open(u){ clear(); him({x:0, z:0, ry:0, face:'angry'}); table.visible = mineChair.visible = false; look(0, 1.5, 2.1-Math.min(.3,u*.12), 0, 1.3, 0, 38); },
   chair(u){ clear(); sit({face:'shock'}); look(-.3, 1.55, 3.0-u*.15, -.48, 1.05, 0, 36); },
   both(u){ clear(); sit({face:'worried'}); him({face:'angry'}); wide(u); },
   stare(u){ clear(); sit({clip:'idle_nervous_01', face:'worried'}); him(); wide(u, 4.3); },
   weak(u){ clear(); c1.visible = c2.visible = false; put(H,{clip:'idle_neutral_01', face:'flat'}); face(H, .8-Math.min(.1,u*.3), 28); },
   point(u){ clear(); sit({face:'duck'}); him(); put(L,{x:0, z:-1.0, ry:0, clip:'gestic_presentation_left_01', face:'shock', t:u+.5}); wide(u, 4.3); },
   take(u){ clear(); sit({clip:'gestic_presentation_left_01', face:'happy', t:u+.5}); him({face:'shock'}); c1.position.copy(handOf(H,'R')).add(P.set(0,.08,.05)); wide(u, 4.3); },
   sayone(u){ clear(); table.visible = false; put(H,{clip:'idle_neutral_01', face:'happy'}); face(H, 1.1-u*.05, 32, .2); },
   ask(u){ clear(); sit({clip:'gestic_talk_relaxed_01', face:'smug'}); him({face:'side'}); wide(u, 4.3); },
   saytwo(u){ clear(); table.visible = false; put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.15-u*.05, 34, -.2); },
   other(u){ clear(); sit({clip:'gestic_presentation_left_01', face:'happy', t:u+.4}); him({face:'side'}); wide(u, 4.3); },
   saythree(u){ clear(); table.visible = false; put(H,{ry:.2, clip:'idle_neutral_01', face:'worried'}); face(H, 1.0-u*.05, 30); },
   sits(u){ clear(); sit({face:'happy'}); put(M,{x:.5, y:-.36, z:0, ry:-.5, face:'happy'}); onTable(); wide(u, 4.3); },
   story(u){ clear(); put(M,{x:.5, y:-.36, ry:-.3, clip:'gestic_talk_nervous_01', face:'worried'}); onTable(); look(.4, 1.4, 2.4-u*.1, .5, 1.05, 0, 36); },
   follow(u){ clear(); table.visible = false; put(H,{clip:'gestic_talk_excited_01', face:'happy', t:u+.3}); face(H, 1.25-Math.min(.2,u*.06), 34); },
   send(u){ clear(); sit({face:'smug'}); put(M,{x:.5, y:-.36, ry:-.5, clip:'gestic_talk_neutral_01', face:'worried'}); onTable(); wide(u, 4.3); },
   all(u){ clear(); sit({face:'shock'}); put(M,{x:.5, y:-.36, ry:-.5, clip:'gestic_talk_excited_01', face:'happy'}); onTable(); put(L,{x:0, z:-.9, clip:'idle_look_around_01', face:'flat'}); wide(u, 4.3); }
  };
  return {shots, cast:{H, M}};
 }});
