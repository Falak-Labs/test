// Long stories: one list of beats drives captions, shots and places for both languages, so a new story is only words.
// A beat: [english, arabic, shot, place?]. Caption chunks are split by ' / '. A shot is words: "<kind> <args>".
//   close <who> <face>            face close-up            pair <who> <face> <who> <face>   two people facing each other
//   solo <who> <clip> <face>      one person, medium       walk <who> <face> | run <who> <face>   coming at the camera
//   laugh <who>                   one person laughing out loud, close
//   leave <who>                   walking away             crowd <cheer|stare|laugh|walk|fall|bow|dance> (hero in front)
//   above <cheer|walk|lie|stare>  high view of everyone    table <who> <face> <who> <face>  at a table with food
//   counter <who> <face> <who> <face>  across a counter    phone <who> <face>               looking at a phone
// add say=<who> to a shot when that person says the words on screen (lips move): "close B smug say=B".
// say=B:1 starts at the second " / " part of the beat, so a narrator's "He says," stays silent.
// who: H hero, W waiter, C chef, B boss, L lady, N neighbour.  face: happy side shock flat smug duck none.
const CAST = {W:['Business_Male_04'], C:['Construction_Male_07'], B:['Male_Adult_08'], L:['Female_Adult_01','female'], N:['Male_Adult_01']};
const CLIP = {idle:'idle_neutral_01', look:'idle_look_around_01', nervous:'idle_nervous_01', scratch:'idle_scratch_head_01', shrug:'gestic_shrug_01',
  show:'gestic_presentation_left_01', talk:'gestic_talk_neutral_01', laugh:'gestic_laugh_loud', cheer:'cheer_01', wave:'wave_01', dance:'dancing_silly',
  photo:'take_picture', cool:'walk_cool_01', hurt:'walk_bruised', funny:'walk_funny_01'};
// captions: no punctuation, no tashkeel, *word* becomes a yellow word
const caption = c => c.replace(/[.,!?:…،؟\u064b-\u0652]/g,'').replace(/\*([^*]+)\*/g,'{y:$1}');
// a caption longer than 22 letters shrinks too small to read on a phone, so it is cut at the middle word
const cut = c => { const w = c.split(' '); const len = s => s.replace(/[*\u064b-\u0652]/g,'').length;
  if(len(c) <= 22 || w.length < 2) return [c];
  let best = 1; for(let i=2;i<w.length;i++) if(Math.abs(len(w.slice(0,i).join(' '))-len(c)/2) < Math.abs(len(w.slice(0,best).join(' '))-len(c)/2)) best = i;
  return [...cut(w.slice(0,best).join(' ')), ...cut(w.slice(best).join(' '))]; };
const chunks = t => t.split(' / ').flatMap(cut);
const spoken = b => b.replace(/ \/ /g,' ').replace(/\*/g,'');
function parts(beats, i, max=1300){ const out = ['']; for(const b of beats){ const s = spoken(b[i]); if(out.at(-1).length + s.length > max) out.push(''); out[out.length-1] += (out.at(-1)?' ':'') + s; } return out; }
export function story(beats, opt={}){
  const lang = i => ({ set: opt.set?.[i] || (i ? 'mall' : 'park'), hero: i ? 'Male_Adult_21' : 'Male_Adult_13', extra: i ? 'Male_Adult_19' : undefined,
    captions: beats.flatMap(b => chunks(b[i]).map(caption)), sfx: [] , shots: [], sets: {} });
  const out = {en: lang(0), ar: lang(1)}, says = {en: [], ar: []};
  const sayOf = shot => shot.match(/ say=([HWCBLN])(?::(\d+))?/);
  for(const [i,L] of [[0,out.en],[1,out.ar]]){ let n = 0;
    beats.forEach((b,k) => { const name = 'b'+k; L.shots.push([n, name]); if(b[3]) L.sets[name] = (b[3]==='out') ? (i?'mall':'park') : b[3];
      const kind = b[2].split(' ')[0]; const fx = {crowd:'whoa', above:'whoa', run:'slide', walk:'pop', table:'pop', counter:'pop', phone:'pop', leave:'slide'}[kind];
      if(fx && k%2) L.sfx.push([n, fx]); else if(/shock/.test(b[2])) L.sfx.push([n,'thud']);
      const said = sayOf(b[2]), end = n + chunks(b[i]).length;
      if(said){ const skip = b[i].split(' / ').slice(0, +(said[2] || 0)).flatMap(cut).length; says[i ? 'ar' : 'en'].push([said[1], n + skip, end]); }
      n = end; }); }
  out.text = {en: parts(beats,0), ar: parts(beats,1)};
  out.stage = async api => {
    const {T, V, scene, look, face, put, person, crowdOf, mat, mesh, box, cyl} = api;
    const P = {H: await person(V.hero)};
    for(const [k,[n,sex]] of Object.entries(CAST)) P[k] = await person(n === 'Male_Adult_01' && V.extra ? V.extra : n, sex);
    const crowd = await crowdOf(9, V.extra);
    const table = new T.Group(); scene.add(table); const wood = mat(0x8a5a34);
    mesh(box(1.7,.08,.8), wood, 0,.98,.55, table); mesh(box(1.6,.9,.06), mat(0xc0392b), 0,.5,.9, table);
    const food = [0xd98032,0x7cae4a,0xc0392b,0xe8c15a];
    for(let j=0;j<4;j++){ const x=-.6+j*.4; mesh(cyl(.13,.13,.025), mat(0xffffff), x,1.035,.6, table); mesh(cyl(.07,.085,.08), mat(food[j]), x,1.085,.6, table); }
    const counter = new T.Group(); scene.add(counter); mesh(box(2.4,.95,.4), mat(0x6e4a32), 0,.475,.55, counter); mesh(box(2.55,.07,.5), mat(0xe9d9bd), 0,.985,.55, counter);
    const f = s => s === 'none' ? undefined : s;
    const held = api.phone('chat');   // the phone in a "phone" shot is in the hand (hold.js)
    const lie = (a,o) => put(a,{rx:1.5, y:.14, ...o});
    const make = (words, k) => { const [kind,...a] = words, s = k%2 ? 1 : -1;   // s mirrors the camera side on every other beat
      return u => { table.visible = counter.visible = held.visible = false; const push = Math.min(u,4)*.07;
        switch(kind){
          case 'laugh': { put(P[a[0]],{clip:CLIP.laugh, face:'laugh', t:u+.6}); face(P[a[0]], 1.5-push*.6, 34); break; }
          case 'close': { put(P[a[0]],{ry:.12*s, face:f(a[1])}); face(P[a[0]], 1.2-push*.6, 30, .12*s); break; }
          case 'pair': { put(P[a[0]],{x:-.42, ry:.7, face:f(a[1]), clip:CLIP.talk, off:k}); put(P[a[2]],{x:.42, ry:-.7, face:f(a[3]), off:k*.7});
            look(.25*s, 1.6, 3.5-push, 0, 1.3, 0, 36); break; }
          case 'solo': { put(P[a[0]],{ry:.15*s, clip:CLIP[a[1]], face:f(a[2]), t:u+.4}); look(.5*s, 1.55, 2.8-push, 0, 1.2, 0, 38); break; }
          case 'walk': case 'run': { const run = kind === 'run'; put(P[a[0]],{z:-1.2+u*(run?.5:.3), clip: run?'run_fast_01':'walk_neutral_01', t:u, face:f(a[1])});
            put(P.N,{x:-1.5, z:-2.6, ry:.7, clip:CLIP.look}); put(P.L,{x:1.6, z:-3, ry:-.7}); look(.4*s, 1.5, 3.6, 0, 1.1, -.4, 40); break; }
          case 'leave': { put(P[a[0]],{ry:Math.PI, z:.8-u*.35, clip:'walk_cool_01', t:u}); put(P.W,{x:-.9, z:-1.2, ry:.3, face:'shock'}); put(P.B,{x:1.0, z:-1.6, ry:-.3, face:'flat'});
            look(.3*s, 1.7, 3.9, 0, 1.15, -.6, 40); break; }
          case 'phone': { put(P[a[0]],{ry:.2*s, clip:'cell_phone_textmessage', face:f(a[1]), t:u+1}); api.view(P[a[0]], held); look(.3*s, 1.55, 2.4-push, 0, 1.28, 0, 36); break; }
          case 'table': case 'counter': { (kind==='table'?table:counter).visible = true;
            put(P[a[0]],{x:-.45, z:0, ry:.45, face:f(a[1]), clip:CLIP.talk, off:k}); put(P[a[2]],{x:.45, z:0, ry:-.45, face:f(a[3]), off:k*.6});
            look(.35*s, 1.95, 3.5-push, 0, 1.18, .2, 36); break; }
          case 'crowd': { const clip = {cheer:CLIP.cheer, stare:CLIP.idle, laugh:CLIP.laugh, walk:'walk_neutral_01', fall:CLIP.nervous, bow:CLIP.idle, dance:CLIP.dance}[a[0]];
            put(P.H,{z:.7, clip: a[0]==='stare'?CLIP.nervous:clip, face: a[0]==='stare'?'shock':'smug', off:.3});
            crowd.forEach((c,j) => { const o = {x:((j%3)-1)*1.05+(j%2)*.18, z:-.7-Math.floor(j/3)*1.15, off:j*.27, clip, face: a[0]==='stare'?'flat':'happy'};
              if(a[0]==='fall') put(c,{...o, rx:Math.min(1,Math.max(0,u-j*.12)*2)*1.45, y:.12});
              else if(a[0]==='bow') put(c,{...o, rx:.55+Math.sin(u*3+j*.2)*.25}); else put(c,o); });
            look(.8*s, 2.3, 4.9-push, 0, 1.0, -.6, 40); break; }
          case 'above': { const lying = a[0]==='lie'; const clip = {cheer:CLIP.cheer, walk:'walk_neutral_01', lie:CLIP.idle, stare:CLIP.idle}[a[0]];
            (lying?lie:put)(P.H,{z:.8, clip, face:'smug'});
            crowd.forEach((c,j) => (lying?lie:put)(c,{x:((j%3)-1)*1.25, z:-.9-Math.floor(j/3)*(lying?1.9:1.3), off:j*.3, clip}));
            look(.6*s, 4.8-push, 5.0, 0, .4, -1.0, 42); break; }
          default: throw new Error('unknown shot kind: '+kind);
        } }; };
    for(const [who,from,to] of says[api.LANG]) if(to > from) api.speak(P[who], from, to);
    return Object.fromEntries(beats.map((b,k) => ['b'+k, make(b[2].replace(/ say=\S+/, '').split(' '), k)]));
  };
  return out; }
