// "The automatic door did not see you." IDEAS row 8, slot B, spoken follow (promises the auction). Dec 30 2026.
import {short} from './_short.js';
export default short({
 en: {set:'mall', hero:'Male_Adult_13', lines:[
  ["The automatic door {r:ignores} you.", {shot:'open', sfx:'thud'}],
  ["You walk right {y:up} to it.", {shot:'walk'}],
  ["It stays {r:closed}.", {shot:'closed'}],
  ["Most people just wave.", {shot:'wave'}],
  ["{r:Wrong}.", {shot:'weak', sfx:'thud'}],
  ["Now you're {o:dancing} for a door.", {shot:'dance', sfx:'whoa'}],
  ["Use {y:three} moves.", {shot:'three'}],
  ["{y:One}. Step back and say,", {shot:'back', sfx:'pop'}],
  ["no, after {b:you}.", {say:'H', shot:'sayone'}],
  ["{y:Two}. Knock and ask,", {shot:'knock', sfx:'pop'}],
  ["are you {y:busy} right now?", {say:'H', shot:'saytwo'}],
  ["{y:Three}. Sneak in behind a {g:child}.", {shot:'child', sfx:'pop'}],
  ["The door opens for the child.", {shot:'opens', sfx:'slide'}],
  ["And closes on your {r:face}.", {shot:'shut', sfx:'thud'}],
  ["Now a whole {b:queue} is dancing with you.", {shot:'queue', sfx:'whoa'}],
  ["Follow me. Tomorrow you scratch your head, and buy a {o:car}.", {say:'H', shot:'follow', sfx:'coin'}],
  ["The door still won't open,", {shot:'all'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'mall', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["البَاب الأُوتُومَاتِيك {r:مَا شَافَك}.", {shot:'open', sfx:'thud'}],
  ["تِمْشِي لَيْن {y:عِنْدَه}.", {shot:'walk'}],
  ["وْيِظَل {r:مْسَكَّر}.", {shot:'closed'}],
  ["أَغْلَب النَّاس يْلَوِّحُون لَه.", {shot:'wave'}],
  ["{r:غَلَط}.", {shot:'weak', sfx:'thud'}],
  ["كِذَا صِرْت {o:تِرْقُص} لِبَاب.", {shot:'dance', sfx:'whoa'}],
  ["طَبِّق {y:ثَلَاث} خَطَوَات.", {shot:'three'}],
  ["{y:أَوَّلًا}، اِرْجَع وَرَا وْقُول:", {shot:'back', sfx:'pop'}],
  ["لَا وَالله، {b:قَبْلِي} تْفَضَّل.", {say:'H', shot:'sayone'}],
  ["{y:ثَانْيًا}، دِق البَاب وْاِسْأَلَه:", {shot:'knock', sfx:'pop'}],
  ["إِنْت {y:مَشْغُول} الحِين؟", {say:'H', shot:'saytwo'}],
  ["{y:ثَالْثًا}، اِدْخُل وَرَا {g:بَزِر}.", {shot:'child', sfx:'pop'}],
  ["البَاب انْفَتَح لِلْبَزِر.", {shot:'opens', sfx:'slide'}],
  ["وْتْسَكَّر عَلَى {r:وَجْهَك}.", {shot:'shut', sfx:'thud'}],
  ["وِالحِين {b:طَابُور} كَامِل يِرْقُص مَعَك.", {shot:'queue', sfx:'whoa'}],
  ["تَابِعْنِي. بُكْرَة تْحِك رَاسَك.. وْتِشْتِرِي {o:سَيَّارَة}.", {say:'H', shot:'follow', sfx:'coin'}],
  ["وِالبَاب لِلْحِين مَا انْفَتَح،", {shot:'all'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {T, V, scene, look, face, put, person, crowdOf, mat, mesh, box, ball, cyl} = api;
  const H = await person(V.hero), K = await person('Male_Adult_08');
  const crowd = await crowdOf(8, V.extra);
  // the sliding door stands between the camera and the hero: we watch from inside, through the glass
  const Z = .55, door = new T.Group(); scene.add(door); const steel = mat(0x8f98a5, {metalness:.8, roughness:.3});
  const glass = new T.MeshPhysicalMaterial({color:0xbfe4ff, transparent:true, opacity:.14, roughness:.08, depthWrite:false});
  const leaf = s => { const g = new T.Group(); door.add(g); mesh(box(.86,2.3,.015), glass, 0,1.17,0, g, false);
    for(const x of [-.43,.43]) mesh(box(.035,2.34,.05), steel, x,1.17,0, g, false); for(const y of [.04,2.32]) mesh(box(.9,.07,.05), steel, 0,y,0, g, false);
    for(let i=0;i<2;i++){ const st = mesh(box(.035,.7,.004), new T.MeshBasicMaterial({color:0xffffff, transparent:true, opacity:.22}), s*(.05+i*.12),1.75,.012, g, false); st.rotation.z = -.6; }
    return g; };
  const L = leaf(-1), R = leaf(1);
  for(const x of [-.93,.93]) mesh(box(.1,2.55,.12), steel, x,1.27,0, door);
  mesh(box(1.96,.24,.14), steel, 0,2.47,0, door); const eye = mesh(box(.16,.08,.05), mat(0x14161c), 0,2.33,.09, door);
  const dot = mesh(ball(.022), new T.MeshBasicMaterial({color:0xff2b20}), 0,2.33,.125, door, false);
  const open = k => { door.position.z = Z; L.position.x = -.45-k*.82; R.position.x = .45+k*.82; L.position.z = -.03; R.position.z = -.03; dot.material.color.set(k>.3 ? 0x35e06a : 0xff2b20); };
  const hero = (o={}) => put(H,{x:-.42, z:.1, face:'worried', ...o});
  const kid = (o={}) => put(K,{s:.62, face:'happy', ...o});
  const clear = () => { door.visible = true; open(0); };
  const wide = (u, d=4.6, y=1.2) => look(0, 1.6, d-u*.14, 0, y, 0, 38);
  const shots = {
   open(u){ clear(); hero({z:.3, face:'shock', clip:'idle_neutral_01'}); look(-.3, 1.66, 2.3-Math.min(.35,u*.25), -.42, 1.5, .3, 36); },
   walk(u){ clear(); hero({z:-1.1+Math.min(u,1.4)*.95, clip:'walk_neutral_01', face:'happy', t:u}); wide(u, 4.8); },
   closed(u){ clear(); hero({z:.3, face:'flat'}); look(1.4, 1.8, 4.2-u*.14, 0, 1.35, .3, 40); },
   wave(u){ clear(); hero({clip:'wave_01', face:'smug', t:u*1.6}); wide(u, 4.4, 1.3); },
   weak(u){ clear(); door.visible = false; hero({clip:'idle_neutral_01', face:'flat'}); face(H, .95-Math.min(.12,u*.4), 30); },
   dance(u){ clear(); hero({clip:'dancing_silly', face:'duck', t:u+1.2}); wide(u, 4.4, 1.15); },
   three(u){ clear(); hero({clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(-.3, 1.65, 3.6-u*.14, 0, 1.35, 0, 36); },
   back(u){ clear(); hero({z:-.1-Math.min(u,1)*.7, clip:'gestic_presentation_left_01', face:'happy', t:u+.5}); wide(u, 4.6); },
   sayone(u){ clear(); hero({z:.3, clip:'gestic_talk_relaxed_01', face:'happy'}); face(H, 1.35-u*.06, 34, .15); },
   knock(u){ clear(); hero({z:.2, ry:.12, face:'worried'}); api.reach(H, 'R', new T.Vector3(-.62, 1.42, .45-Math.abs(Math.sin(u*10))*.09), new T.Vector3(-1,-.6,0)); api.curl(H,'R',1.2,.6); look(-1.1, 1.65, 3.3-u*.14, -.42, 1.35, .3, 36); },
   saytwo(u){ clear(); hero({z:.3, clip:'idle_nervous_01', face:'duck'}); face(H, 1.25-u*.05, 34, -.2, .03); },
   child(u){ clear(); kid({x:.36, z:.15, clip:'idle_neutral_01'}); hero({x:-.42, z:-.5, face:'smug', clip:'idle_neutral_01'}); wide(u, 4.3, 1.1); },
   opens(u){ clear(); const k = Math.min(1,u*2.2); open(k); kid({x:.05, z:.3+Math.min(u,1.4)*.8, clip:'walk_neutral_01', t:u}); hero({x:-.42, z:-.55, face:'shock'}); wide(u, 4.9, 1.1); },
   shut(u){ clear(); const k = Math.max(0,1-u*4); open(k); hero({z:.38-Math.max(0,.3-u)*1.0, face:u<.3?'worried':'shock'}); look(-.3, 1.66, 2.5-Math.min(.2,u*.2), -.42, 1.5, .4, 36); },
   queue(u){ clear(); hero({z:.1, clip:'dancing_silly', face:'duck', t:u+.6}); crowd.forEach((c,i) => put(c,{x:((i%3)-1)*.85+(i%2)*.15, z:-.8-Math.floor(i/3)*.95, off:i*.31, clip:'dancing_silly', face:i%2?'happy':'worried'})); look(.6, 2.5, 5.6-u*.2, 0, 1.05, -.4, 40); },
   follow(u){ clear(); door.visible = false; hero({clip:'gestic_talk_excited_01', face:'happy', t:u+.3}); face(H, 1.35-Math.min(.2,u*.06), 34); },
   all(u){ clear(); hero({z:.3, face:'shock'}); crowd.slice(0,4).forEach((c,i) => put(c,{x:[-.6,.6,-.35,.4][i], z:[-.6,-.7,-1.5,-1.6][i], off:i*.3, face:'angry', clip:i%2?'gestic_talk_nervous_01':'idle_angry_01'})); wide(u, 4.4, 1.25); }
  };
  return {shots, cast:{H}};
 }});
