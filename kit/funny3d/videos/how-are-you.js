// "He said how are you. He was on his phone." Slot A, follow-up promised by ep249. Dec 29 2026.
import {short} from './_short.js';
export default short({
 en: {set:'park', hero:'Male_Adult_13', lines:[
  ["He looks at you and says, {y:how} are you?", {say:'M', shot:'open', sfx:'pop'}],
  ["You say, {g:good}, how are you?", {say:'H', shot:'good'}],
  ["He says, {o:tired}.", {say:'M', shot:'tired'}],
  ["You say, oh no, what {y:happened}?", {say:'H', shot:'what'}],
  ["Then you see it.", {shot:'see'}],
  ["The {r:phone}.", {shot:'phone', sfx:'thud'}],
  ["Most people stop.", {shot:'stare'}],
  ["{r:Wrong}.", {shot:'weak'}],
  ["Use {y:three} moves.", {shot:'three'}],
  ["{y:One}. Keep talking, but louder.", {shot:'loud', sfx:'pop'}],
  ["Say, have you tried {b:sleeping}?", {say:'H', shot:'sayone'}],
  ["{y:Two}. Take out your own phone.", {shot:'mine', sfx:'whistle'}],
  ["Say, yes Mom, I'm {g:listening}.", {say:'H', shot:'saytwo'}],
  ["{y:Three}. Hand him your phone.", {shot:'hand', sfx:'pop'}],
  ["Say, it's for {o:you}.", {say:'H', shot:'saythree'}],
  ["Now he's talking to your {r:mom}.", {shot:'him', sfx:'whoa'}],
  ["Send this to the friend who answers everyone.", {shot:'send', sfx:'coin'}],
  ["And she never hangs up,", {shot:'all'}],
  ["because", {shot:'loop'}]]},
 ar: {set:'park', hero:'Male_Adult_21', extra:'Male_Adult_19', lines:[
  ["طَالَع فِيك وْقَال: {y:كِيف} حَالَك؟", {say:'M', shot:'open', sfx:'pop'}],
  ["قِلْت: {g:بْخَيْر}، إِنْت كِيفَك؟", {say:'H', shot:'good'}],
  ["قَال: {o:تَعْبَان}.", {say:'M', shot:'tired'}],
  ["قِلْت: أَفَا، وِش {y:صَار}؟", {say:'H', shot:'what'}],
  ["وْفَجْأَة تْشُوف.", {shot:'see'}],
  ["{r:الجَوَّال}.", {shot:'phone', sfx:'thud'}],
  ["أَغْلَب النَّاس يِسْكِتُون.", {shot:'stare'}],
  ["{r:غَلَط}.", {shot:'weak'}],
  ["طَبِّق {y:ثَلَاث} خَطَوَات.", {shot:'three'}],
  ["{y:أَوَّلًا}، كَمِّل بْصُوت أَعْلَى.", {shot:'loud', sfx:'pop'}],
  ["قُول: جَرَّبْت {b:تْنَام}؟", {say:'H', shot:'sayone'}],
  ["{y:ثَانْيًا}، طَلِّع جَوَّالَك.", {shot:'mine', sfx:'whistle'}],
  ["قُول: إِي يُمَّه، {g:أَسْمَعِك}.", {say:'H', shot:'saytwo'}],
  ["{y:ثَالْثًا}، عَطِّه جَوَّالَك.", {shot:'hand', sfx:'pop'}],
  ["قُول: المُكَالَمَة {o:لَك}.", {say:'H', shot:'saythree'}],
  ["وِالحِين يْكَلِّم {r:أُمَّك}.", {shot:'him', sfx:'whoa'}],
  ["اِرْسِلْهَا لِلِّي يْرُد عَلَى الكِل.", {shot:'send', sfx:'coin'}],
  ["وْأُمَّك ما تْسَكِّر أَبَد،", {shot:'all'}],
  ["لأَن", {shot:'loop'}]]},
 async stage(api){
  const {V, look, face, put, person, headOf} = api;
  const H = await person(V.hero), M = await person('Male_Adult_08'), L = await person('Female_Adult_01','female');
  // real phones, in the hand (hold.js)
  const hisPhone = api.phone('call'), mine = api.phone('chat', 0xe0453a);
  const atEar = (a, ph, s='L') => api.ear(a, ph, s);
  const hide = () => { hisPhone.visible = mine.visible = false; };
  const him = (o={}) => { put(M,{x:.34, ry:-.55, face:'flat', ...o}); atEar(M, hisPhone); };
  const me = (o={}) => put(H,{x:-.34, ry:.55, ...o});
  const two = (u, d=3.5) => look(0, 1.65, d-u*.1, 0, 1.32, 0, 36);
  const shots = {
   open(u){ hide(); put(M,{ry:0, face:'worried'}); atEar(M, hisPhone); face(M, 1.15-Math.min(.2,u*.08), 32, .06); },
   good(u){ hide(); put(H,{clip:'wave_01', face:'happy', t:u+.4}); face(H, 1.5-u*.06, 34, -.2); },
   tired(u){ hide(); put(M,{face:'flat'}); atEar(M, hisPhone); face(M, 1.0-u*.05, 30, -.15); },
   what(u){ hide(); me({clip:'gestic_talk_nervous_01', face:'worried'}); him(); two(u); },
   see(u){ hide(); put(H,{clip:'idle_neutral_01', face:'shock'}); face(H, .85-Math.min(.15,u*.2), 28); },
   phone(u){ hide(); put(M,{face:'flat'}); atEar(M, hisPhone); const h = headOf(M); look(h.x+.22, h.y+.05, h.z+.95-u*.1, h.x+.07, h.y+.01, h.z, 28); },
   stare(u){ hide(); me({clip:'idle_nervous_01', face:'worried'}); him(); two(u, 3.7); },
   weak(u){ hide(); put(H,{clip:'idle_neutral_01', face:'flat'}); face(H, .8-Math.min(.1,u*.3), 28); },
   three(u){ hide(); put(H,{clip:'gestic_presentation_left_01', face:'smug', t:u+.4}); look(0, 1.55, 2.5-u*.15, 0, 1.33, 0, 36); },
   loud(u){ hide(); me({clip:'gestic_talk_excited_01', face:'happy'}); him({face:'angry'}); two(u, 3.4); },
   sayone(u){ hide(); put(H,{clip:'idle_neutral_01', face:'smug'}); face(H, 1.1-u*.05, 32, .2); },
   mine(u){ hide(); me({clip:'cell_phone_textmessage', face:'smug', t:u+1}); api.view(H, mine); him({face:'side'}); two(u, 3.4); },
   saytwo(u){ hide(); put(H,{clip:'idle_neutral_01', face:'happy'}); atEar(H, mine, 'R'); face(H, 1.15-u*.05, 34, -.2); },
   hand(u){ hide(); him({face:'shock'}); me({face:'happy'}); api.view(H, mine, 'R', {x:.06, y:1.25, z:.47, to:headOf(M)}); two(u, 3.4); },
   saythree(u){ hide(); put(H,{ry:.2, clip:'idle_neutral_01', face:'smug'}); face(H, 1.0-u*.05, 30); },
   him(u){ hide(); put(M,{x:.1, clip:'gestic_talk_nervous_01', face:'worried'}); atEar(M, hisPhone); atEar(M, mine, 'R');
     put(L,{x:-1.1, z:-.8, ry:.5, clip:'gestic_laugh_loud', face:'happy'}); look(0, 1.65, 3.1-u*.12, -.1, 1.3, -.1, 36); },
   send(u){ hide(); put(H,{clip:'gestic_presentation_left_01', face:'happy', t:u+.4}); face(H, 1.35-Math.min(.2,u*.06), 34); },
   all(u){ hide(); him({face:'worried'}); me({clip:'idle_scratch_head_01', face:'flat'}); put(L,{x:1.35, z:-.7, ry:-.6, clip:'gestic_talk_excited_01', face:'angry'}); two(u, 4.0); }
  };
  return {shots, cast:{H, M, L}};
 }});
