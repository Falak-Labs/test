// Funny 3D maker (Build-It, Ahmad Dec 27 2026). Every frame is a pure function of time.
// A video is one file in videos/<slug>.js (captions, shot list, staging); this file holds sets, people, camera and captions.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import * as SU from 'three/addons/utils/SkeletonUtils.js';
import {Sky} from 'three/addons/objects/Sky.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {holding} from '/hold.js';

const Q = new URLSearchParams(location.search);
const LANG = Q.get('lang') || 'en', SLUG = Q.get('video'), FPS = 30, SPEED = 1.12;
// a long story renders without glow, motion blur and the extra smoothing pass, so that 5 minutes stays on schedule
const LONG = SLUG.startsWith('long-');
const VIDEO = (await import(`/videos/${SLUG}.js`)).default, V = VIDEO[LANG];
const WORDS = await (await fetch(`/videos/${SLUG}.words.json`)).json();
const r = new T.WebGLRenderer({antialias:true, preserveDrawingBuffer:true});
r.setSize(720, 1280, false); r.shadowMap.enabled = true; r.shadowMap.type = T.PCFSoftShadowMap;
r.toneMapping = T.ACESFilmicToneMapping; r.toneMappingExposure = .72;
const scene = new T.Scene();
const cam = new T.PerspectiveCamera(40, 9/16, .05, 2000);
const out = document.getElementById('o').getContext('2d');

// ---------- light ----------
const hemi = new T.HemisphereLight(0xcfe4ff, 0x7a6248, 1.35); scene.add(hemi);
const sun = new T.DirectionalLight(0xffe2b8, 2.3); sun.position.set(4, 7, 5); sun.castShadow = true;
sun.shadow.mapSize.set(1024, 1024); sun.shadow.radius = 3; Object.assign(sun.shadow.camera, {left:-7, right:7, top:7, bottom:-7}); sun.shadow.bias = -.0005;
scene.add(sun, sun.target);
const fill = new T.DirectionalLight(0x9fc0ff, .7); fill.position.set(-5, 3, 2); scene.add(fill);

// ---------- sets ----------
const mat = (c, o={}) => new T.MeshStandardMaterial({color:c, roughness:.85, ...o});
const lit = c => new T.MeshBasicMaterial({color:c});
function mesh(g, m, x, y, z, p, cast=true){ const o = new T.Mesh(g, m); o.position.set(x,y,z); o.castShadow = cast; o.receiveShadow = true; p.add(o); return o; }
const box = (w,h,d) => new T.BoxGeometry(w,h,d), ball = (R) => new T.SphereGeometry(R, 20, 14), cyl = (a,b,h) => new T.CylinderGeometry(a,b,h,16);
function sky(top, bottom){ const c = document.createElement('canvas'); c.width = 4; c.height = 256; const g = c.getContext('2d');
  const l = g.createLinearGradient(0,0,0,256); l.addColorStop(0, top); l.addColorStop(.62, bottom); l.addColorStop(1, bottom); g.fillStyle = l; g.fillRect(0,0,4,256);
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; }
const rnd = i => (Math.sin(i*127.1+11.7)*43758.5453) % 1 * .5 + .5;
const glow = (c,k) => new T.MeshStandardMaterial({color:0x222222, emissive:c, emissiveIntensity:k});
function towers(g){ const win = box(1,1,.06), dummy = new T.Object3D();
  const sets = [[glow(0xffc36b,1.8), []], [new T.MeshStandardMaterial({color:0x6f8fb0, metalness:.9, roughness:.08}), []]];
  const walls = [0xc9a27e,0x9fb3c2,0xd9c3a0,0xa99bb8].map(c => new T.MeshStandardMaterial({color:c, roughness:.9}));
  const glass = new T.MeshStandardMaterial({color:0x35566f, metalness:.85, roughness:.12});
  const tower = (x,z,w,h,i) => { const isGlass = i%3===1; mesh(new RoundedBoxGeometry(w,h,3,2,.08), isGlass?glass:walls[i%4], x,h/2,z, g, false);
    mesh(box(w+.2,.18,3.2), walls[(i+1)%4], x,h+.09,z, g, false); mesh(box(w*.4,.6,1), walls[(i+2)%4], x+w*.15,h+.45,z, g, false);
    const cols = Math.max(2,Math.round(w/.95));
    for(let a=0;a<cols;a++) for(let b=1.1;b<h-.7;b+=.95) sets[rnd(i*13+a*7+b*3)>.62?0:1][1].push([x-w/2+(a+.5)*w/cols, b, z+1.52, w/cols*.62, .6]); };
  for(let i=0;i<9;i++) tower((i-4)*5.4, -36, 4.4, 5+rnd(i*3)*5, i);
  for(let i=0;i<12;i++) tower((i-5.5)*6.3+2, -52-rnd(i)*8, 4, 7+rnd(i*5)*9, i+3);
  for(const [m,list] of sets){ const im = new T.InstancedMesh(win, m, list.length); list.forEach(([x,y,z,w,h],k) => { dummy.position.set(x,y,z); dummy.scale.set(w,h,1); dummy.updateMatrix(); im.setMatrixAt(k, dummy.matrix); }); g.add(im); } }
// a soft cone of light under a lamp
function shaft(g,x,z,k=.16){ const c = document.createElement('canvas'); c.width = 4; c.height = 128; const q = c.getContext('2d'); const l = q.createLinearGradient(0,0,0,128);
  l.addColorStop(0,'rgba(255,214,150,.9)'); l.addColorStop(1,'rgba(255,214,150,0)'); q.fillStyle = l; q.fillRect(0,0,4,128); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace;
  const o = new T.Mesh(new T.ConeGeometry(.85,3,24,1,true), new T.MeshBasicMaterial({map:t, transparent:true, opacity:k, blending:T.AdditiveBlending, depthWrite:false, side:T.DoubleSide})); o.position.set(x,1.55,z); g.add(o); }
// indoor lamps: a hanging or standing lamp with a soft cone and a warm pool of light on the floor
const POOL = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const q = c.getContext('2d'); const l = q.createRadialGradient(64,64,0,64,64,64);
  l.addColorStop(0,'rgba(255,190,110,.55)'); l.addColorStop(1,'rgba(255,190,110,0)'); q.fillStyle = l; q.fillRect(0,0,128,128); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; })();
function lamp(g,x,z,y=3.4,cord=2.4){ const dark = mat(0x2a2320, {metalness:.7, roughness:.3});
  if(cord) mesh(cyl(.012,.012,cord), dark, x,y+.2+cord/2,z, g, false); else mesh(cyl(.025,.035,y), dark, x,y/2,z, g, false);
  mesh(new T.CylinderGeometry(.1,.3,.28,24,1,true), mat(0x8a5a2c, {metalness:.8, roughness:.25, side:T.DoubleSide}), x,y+.08,z, g, false);
  mesh(ball(.11), glow(0xffc37a,3.2), x,y-.04,z, g, false); shaft(g,x,z,.05);
  const p = new T.Mesh(new T.PlaneGeometry(2.6,2.6), new T.MeshBasicMaterial({map:POOL, transparent:true, blending:T.AdditiveBlending, depthWrite:false})); p.rotation.x = -Math.PI/2; p.position.set(x,.012,z); g.add(p); }
function park(){ const g = new T.Group();
  mesh(box(120,.1,120), mat(0x5e9b4a), 0,-.07,0, g, false);
  for(let x=-3;x<3;x++) for(let z=-30;z<14;z++) mesh(box(.98,.04,.98), mat((x+z&1)?0xd9bd97:0xceb08a), x+.5,-.02,z+.5, g, false);
  for(const s of [-1,1]) for(let z=-30;z<10;z+=1.1){ mesh(ball(.55), mat(0x3f7d37), s*3.8, .3, z, g).scale.set(1,.85+.2*rnd(z*s),1.1); }
  for(let i=0;i<22;i++){ const s = i%2?1:-1, x = s*(5.2+rnd(i)*3), z = 4-i*1.7; mesh(cyl(.14,.18,1.8), mat(0x6b4a2f), x,.9,z, g);
    for(let k=0;k<3;k++) mesh(ball(.95-k*.15), mat([0x4f9440,0x62a84a,0x77ba52][k]), x+(rnd(i+k)-.5), 2+k*.55, z, g); }
  for(const [x,z] of [[-2.7,-3],[2.7,-9],[-2.7,-15],[2.7,-21]]){ mesh(cyl(.05,.07,3), mat(0x333a44), x,1.5,z, g); mesh(ball(.2), glow(0xffd58a,3.5), x,3.1,z, g, false); }
  towers(g);
  for(const [x,z] of [[-2.7,-3],[2.7,-9],[-2.7,-15],[2.7,-21]]) shaft(g,x,z);
  mesh(box(1.8,.08,.5), mat(0x9a6434), -2.45,.48,-1.2, g); mesh(box(1.8,.5,.06), mat(0x9a6434), -2.45,.8,-1.47, g);
  for(const x of [-3.2,-1.7]) mesh(box(.08,.48,.45), mat(0x333a44), x,.24,-1.2, g);
  return g; }
function mall(){ const g = new T.Group(); const floorA = [0xd3c4aa,0xb6a488].map(c => mat(c, {roughness:.16, metalness:.15}));
  const pane = new T.MeshPhysicalMaterial({color:0xcfe6ff, transparent:true, opacity:.1, roughness:.25, metalness:0});
  for(let x=-7;x<7;x++) for(let z=-26;z<14;z++) mesh(box(.995,.04,.995), floorA[(x+z&1)?0:1], x+.5,-.02,z+.5, g, false);
  const signCols = [0x8a4b2a,0x6b3fa0,0x1f6f8b,0xb23a48,0x2f7d4f,0x333a55];   // shop signs speak the video's language
  const signs = (LANG === 'ar' ? ['قهوة','عطور','أحذية','جوالات','ملابس','ساعات'] : ['COFFEE','PERFUME','SHOES','PHONES','CLOTHES','WATCHES']).map((t,i) => [t, signCols[i]]);
  const sign = (txt,col) => { const c = document.createElement('canvas'); c.width=512; c.height=128; const q=c.getContext('2d'); q.fillStyle='#'+col.toString(16).padStart(6,'0'); q.fillRect(0,0,512,128);
    q.fillStyle='#fff'; q.font = LANG==='ar' ? '800 84px Tajawal' : '800 70px Poppins'; q.textAlign='center'; q.textBaseline='middle'; q.direction = LANG==='ar' ? 'rtl' : 'ltr'; q.fillText(txt,256,70,480); const t=new T.CanvasTexture(c); t.colorSpace=T.SRGBColorSpace; return new T.MeshBasicMaterial({map:t}); };
  for(const s of [-1,1]) for(let i=0;i<8;i++){ const z=6-i*4, [txt,col]=signs[(i+(s>0?3:0))%6], sh=new T.Group(); sh.position.set(s*4.6,0,z); sh.rotation.y = -s*Math.PI/2; g.add(sh);
    mesh(box(3.9,4.2,.2), mat(0xf4efe6), 0,2.1,-.15, sh); mesh(box(3.2,2.3,.05), lit(0xe9bd7e), 0,1.25,0, sh, false); mesh(box(3.2,2.3,.01), pane, 0,1.25,.13, sh, false); mesh(box(3.3,.06,.05), glow(0xffc37a,.8), 0,2.47,.14, sh, false); mesh(new T.PlaneGeometry(2.8,.7), sign(txt,col), 0,2.95,.03, sh, false);
    for(let k=-1;k<=1;k++){ mesh(box(.04,2.3,.06), mat(0x55504a), k*1.55,1.25,.02, sh); mesh(box(.45,.5+rnd(i+k*9)*.6,.3), mat(signs[(i+k+7)%6][1]), k*.9+.4,.55,.06, sh); } }
  for(let z=4;z>-26;z-=6) for(const x of [-2,2]) mesh(box(1.1,.05,.5), lit(0xfff7e0), x,4.6,z, g, false);
  for(const z of [-3.5,-9.5,-15.5,-21.5]) for(const x of [-2.6,2.6]) lamp(g,x,z);
  for(const z of [-6,-12,-18]) mesh(box(9.4,.22,.3), mat(0x6e5138), 0,5.7,z, g, false);
  for(let i=0;i<9;i++){ mesh(box(1.6,3.6+rnd(i),.3), mat([0xd8c8ae,0xc9b594][i%2]), (i-4)*1.7,1.9,-24, g, false); }
  for(const [x,z] of [[-3.4,-3],[3.4,-7],[-3.4,-11],[3.4,1]]){ mesh(cyl(.35,.28,.6), mat(0xb8683f), x,.3,z, g); mesh(ball(.55), mat(0x3f8f45), x,1,z, g); }
  return g; }
function harbour(){ const g = new T.Group();
  mesh(box(200,.1,200), mat(0x2b86b8, {roughness:.25}), 0,-.55,0, g, false);
  for(let x=-2;x<2;x++) for(let z=-2;z<4;z++) mesh(box(.96,.2,.96), mat(0x9a6b42), x+.5,-.1,z+.5, g);
  for(const x of [-2,2]) for(const z of [-2,1,4]) mesh(cyl(.14,.14,1), mat(0x6b4a2f), x,0,z, g);
  const s = new T.Group(); s.position.set(1.1,0,-14); g.add(s); mesh(box(6,1.3,2), mat(0x20303f), 0,.3,0, s); mesh(box(6.1,.3,2.1), mat(0xc0392b), 0,-.3,0, s);
  mesh(box(3,1,1.6), mat(0xf4f4f4), -.5,1.45,0, s); for(const x of [-1.2,.2]){ mesh(cyl(.35,.4,1.4), mat(0xc0392b), x,2.6,0, s); mesh(cyl(.37,.37,.25), mat(0x222222), x,3.35,0, s); }
  for(let i=0;i<7;i++) mesh(ball(.3+i*.09), mat(0xdfe6ee), -1.2-i*.55, 3.9+i*.35, 0, s, false);
  return g; }
function bus(){ const g = new T.Group(); mesh(box(5.2,2.1,1.9), mat(0xf2b42c), 0,1.45,0, g);
  for(let i=0;i<5;i++) mesh(box(.75,.75,.05), lit(0x9fd4ef), -1.9+i*.95,1.85,.97, g, false); mesh(box(5.22,.18,1.92), mat(0x2d3b55), 0,.95,0, g);
  for(const x of [-1.7,1.7]) for(const z of [-.9,.9]) mesh(cyl(.45,.45,.25), mat(0x15161a), x,.45,z, g).rotation.x = Math.PI/2; return g; }
function pigeon(){ const g = new T.Group(); mesh(ball(.17), mat(0x8c93a3), 0,.24,0, g).scale.set(.95,.85,1.35);
  const h = mesh(ball(.09), mat(0x66708a), 0,.45,.16, g); for(const s of [-1,1]){ mesh(ball(.022), lit(0x111111), s*.06,.47,.22, g, false); mesh(cyl(.012,.012,.14), mat(0xd0663c), s*.06,.07,0, g); }
  mesh(new T.ConeGeometry(.03,.09,8), mat(0xe2a33a), 0,.44,.27, g).rotation.x = Math.PI/2;
  const wing = new T.Group(); wing.position.set(.14,.3,0); g.add(wing); mesh(ball(.13), mat(0x737b8e), .09,0,-.03, wing).scale.set(1.2,.22,.9); g.userData.wing = wing; return g; }
function paper(){ return mesh(box(.21,.29,.005), mat(0xffffff, {emissive:0x555555}), 0,0,0, scene); }

// ---------- people ----------
const loader = new GLTFLoader();
const anims = {};
for(const k of ['male','female']){ const a = await loader.loadAsync(`/assets/anims/${k}.glb`); anims[k] = {};
  for(const c of a.animations){ // keep the walker in place: remove the clip's linear drift
    for(const t of c.tracks) if(/^Bip01\.position$/.test(t.name)){ const v = t.values, n = t.times.length, d = [0,1,2].map(i => v[(n-1)*3+i]-v[i]);
      for(let j=0;j<n;j++) for(let i=0;i<3;i++) v[j*3+i] -= d[i]*t.times[j]/c.duration; }
    anims[k][c.name] = c; } }
// more Rocketbox motions (ASSETS/more/<m|f>_<name>.glb, MIT)
const MORE = ['gestic_talk_excited_01','gestic_talk_nervous_01','gestic_talk_neutral_02','gestic_talk_relaxed_01','idle_angry_01','gestic_listen_angry_01','gestic_listen_nervous_01'];
for(const k of ['male','female']) for(const n of MORE){ const c = (await loader.loadAsync(`/assets/more/${k[0]}_${n}.glb`)).animations[0]; c.name = n;
  for(const t of c.tracks) if(/^Bip01\.position$/.test(t.name)){ const v = t.values, q = t.times.length, d = [0,1,2].map(i => v[(q-1)*3+i]-v[i]);
    for(let j=0;j<q;j++) for(let i=0;i<3;i++) v[j*3+i] -= d[i]*t.times[j]/c.duration; }
  anims[k][n] = c; }
// ---------- speaking ----------  letters of each spoken word drive the mouth shapes
const VIS = {};
for(const [v, letters] of [['10_aa','a h ا أ إ آ ى ة ه ح ع ء \u064E \u064B'],['11_E','e'],['12_I','i y ي ئ \u0650 \u064D'],['13_O','o'],['14_U','u w و ؤ \u064F \u064C'],
  ['01_PP','m b p م ب'],['02_FF','f v ف'],['03_TH','T ث ذ ظ'],['04_DD','d t د ت ط ض'],['05_KK','k g c q ك ق غ خ'],['06_CH','j C ج ش'],['07_SS','s z x س ز ص'],['08_nn','n l ن ل'],['09_RR','r ر']])
  for(const l of letters.split(' ')) VIS[l] = v;
const shapes = w => [...w.toLowerCase().replace(/th/g,'T').replace(/ch|sh/g,'C')].map(c => VIS[c]).filter(Boolean);
const talks = [];
function speak(a, from, to){ talks.push({a, from, to}); }
function mouth(a, t){ const o = {}; let open = 0;
  for(const k of talks){ if(k.a !== a) continue; for(let c=k.from;c<k.to;c++) for(const [w,s,e] of CHUNKS[c].words){ const s0 = s/SPEED, e0 = Math.max(e/SPEED, s0+.12);
    if(t < s0-.04 || t > e0+.05) continue; const sh = shapes(w); if(!sh.length) continue; const x = Math.min(sh.length-.001, Math.max(0,(t-s0)/(e0-s0)*sh.length)), i = Math.floor(x), f = x-i;
    const env = Math.min(1,(t-s0+.04)/.07, (e0+.05-t)/.09); const add = (n,v) => o['AA_VI_'+n] = Math.max(o['AA_VI_'+n]||0, v*env);
    add(sh[i], 1-.35*f); if(sh[i+1]) add(sh[i+1], .65*f);
    open = Math.max(open, env*({'10_aa':.55,'13_O':.4,'11_E':.3,'14_U':.16,'01_PP':0}[sh[i]] ?? .16)); } }
  return {o, open}; }
const bases = {};
async function base(n){ return bases[n] ??= (await loader.loadAsync(`/assets/characters/${n}.glb`)).scene; }
async function actor(name, sex='male'){ const g = SU.clone(await base(name)); const morphs = [], bones = {};
  g.traverse(o => { if(o.isMesh){ o.castShadow = true; o.frustumCulled = false; if(o.morphTargetDictionary) morphs.push(o);
      if(o.material.name.endsWith('glasses')){ o.material.transparent = true; o.material.opacity = .18; } } if(o.name) bones[o.name] = o; });
  const rest = Object.values(bones).filter(b => /^Bip01_[LR]_(Clavicle|UpperArm|Forearm|Hand|Finger\w*)$/.test(b.name)).map(b => [b, b.quaternion.clone()]);
  const mixer = new T.AnimationMixer(g); scene.add(g); return {g, sex, mixer, morphs, bones, rest, actions:{}}; }
const ARM = s => new RegExp(`^Bip01_${s}_(Clavicle|UpperArm|Forearm|Hand|Finger\\w*)\\.quaternion$`);
const interp = new Map();
function borrowArm(a, clip, t, side){ const c = anims[a.sex][clip], re = ARM(side);
  for(const tr of c.tracks) if(re.test(tr.name)){ const bone = a.bones[tr.name.split('.')[0]]; if(!bone) continue;
    let ip = interp.get(tr); if(!ip){ ip = tr.createInterpolant(); interp.set(tr, ip); } bone.quaternion.fromArray(ip.evaluate(((t % c.duration)+c.duration)%c.duration)); } }
const FACE = {
  happy:{AK_44_MouthSmileLeft:1, AK_45_MouthSmileRight:1, AK_07_CheekSquintLeft:.7, AK_08_CheekSquintRight:.7, AK_19_EyeSquintLeft:.5, AK_20_EyeSquintRight:.5, AK_04_BrowOuterUpLeft:.6, AK_05_BrowOuterUpRight:.6, AK_25_JawOpen:.3},
  laugh:{AK_44_MouthSmileLeft:1, AK_45_MouthSmileRight:1, AK_07_CheekSquintLeft:1, AK_08_CheekSquintRight:1, AK_19_EyeSquintLeft:1, AK_20_EyeSquintRight:1, AK_03_BrowInnerUp:.6, AK_25_JawOpen:.9},
  side:{AK_15_EyeLookOutLeft:1, AK_14_EyeLookInRight:1, AK_02_BrowDownRight:1, AK_04_BrowOuterUpLeft:.8, AK_39_MouthRight:.6, AK_19_EyeSquintLeft:.5},
  shock:{AK_25_JawOpen:.8, AK_03_BrowInnerUp:1, AK_04_BrowOuterUpLeft:1, AK_05_BrowOuterUpRight:1, AK_21_EyeWideLeft:1, AK_22_EyeWideRight:1, AK_46_MouthStretchLeft:.35, AK_47_MouthStretchRight:.35},
  flat:{AK_01_BrowDownLeft:.8, AK_02_BrowDownRight:.8, AK_36_MouthPressLeft:1, AK_37_MouthPressRight:1, AK_19_EyeSquintLeft:.6, AK_20_EyeSquintRight:.6, AK_30_MouthFrownLeft:.5, AK_31_MouthFrownRight:.5},
  smug:{AK_44_MouthSmileLeft:1, AK_45_MouthSmileRight:.2, AK_04_BrowOuterUpLeft:1, AK_02_BrowDownRight:.8, AK_09_EyeBlinkLeft:.35, AK_10_EyeBlinkRight:.35, AK_07_CheekSquintLeft:.6},
  duck:{AK_38_MouthPucker:1, AK_03_BrowInnerUp:1, AK_21_EyeWideLeft:.8, AK_22_EyeWideRight:.8},
  angry:{AK_01_BrowDownLeft:1, AK_02_BrowDownRight:1, AK_50_NoseSneerLeft:.9, AK_51_NoseSneerRight:.9, AK_21_EyeWideLeft:.6, AK_22_EyeWideRight:.6, AK_30_MouthFrownLeft:.5, AK_31_MouthFrownRight:.5, AK_34_MouthLowerDownLeft:.5, AK_35_MouthLowerDownRight:.5},
  worried:{AK_03_BrowInnerUp:1, AK_30_MouthFrownLeft:.8, AK_31_MouthFrownRight:.8, AK_21_EyeWideLeft:.5, AK_22_EyeWideRight:.5, AK_46_MouthStretchLeft:.4, AK_47_MouthStretchRight:.4}};
// put(actor, options): place, pose and give a face. clip time runs on the global clock plus an offset.
function put(a, o){ a.g.visible = true; a.g.position.set(o.x||0, o.y||0, o.z||0); a.g.rotation.set(o.rx||0, o.ry||0, o.rz||0, 'YXZ'); a.g.scale.setScalar(o.s||1);
  const name = o.clip || 'idle_neutral_01'; const act = a.actions[name] ??= a.mixer.clipAction(anims[a.sex][name]);
  for(const x of Object.values(a.actions)) x.stop(); for(const [b,q] of a.rest) b.quaternion.copy(q);   /* arms start clean: hold.js may have moved them */ act.reset().play(); a.mixer.setTime(Math.max(0,(o.t ?? NOW) + (o.off||0)) % anims[a.sex][name].duration);
  if(o.arm) borrowArm(a, o.arm, (o.armT ?? NOW) + (o.off||0), o.side || 'R');
  const f = {...(FACE[o.face] || {})}; const sp = mouth(a, NOW); const talking = Object.keys(sp.o).length > 0;
  if(talking){ for(const k of Object.keys(f)) if(/Mouth|Jaw/.test(k)) f[k] *= .3; Object.assign(f, sp.o); f.AK_25_JawOpen = sp.open;
    const h = a.bones.Bip01_Head; h.rotateZ(Math.sin(NOW*9)*.045); h.rotateY(Math.sin(NOW*5.3)*.04); }
  const ph = (NOW + (a.sex==='male'?a.g.position.x*1.7:0.4)) % 2.6; if(NOW > .5 && ph > 0 && ph < .16){ const b = Math.sin(ph/.16*Math.PI); f.AK_09_EyeBlinkLeft = Math.max(f.AK_09_EyeBlinkLeft||0,b); f.AK_10_EyeBlinkRight = Math.max(f.AK_10_EyeBlinkRight||0,b); }
  for(const m of a.morphs){ m.morphTargetInfluences.fill(0); for(const k in f){ const i = m.morphTargetDictionary[k]; if(i !== undefined) m.morphTargetInfluences[i] = f[k]; } }
  a.g.updateMatrixWorld(true); return a; }
const P = new T.Vector3();
const headOf = a => a.bones.Bip01_Head.getWorldPosition(new T.Vector3());
const handOf = (a,s='R') => a.bones[`Bip01_${s}_Hand`].getWorldPosition(new T.Vector3());

// ---------- camera ----------
function look(px,py,pz, tx,ty,tz, fov=40){ cam.position.set(px,py,pz); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tx,ty,tz); }
function face(a, dist=.95, fov=30, side=0, up=.02){ const h = headOf(a); look(h.x+side, h.y+.06+up, h.z+dist, h.x, h.y+.02, h.z, fov); }

// ---------- cast, props, staging ----------
for(const f of [new FontFace('Poppins','url(/fonts/Poppins-ExtraBold.ttf)',{weight:'800'}), new FontFace('Tajawal','url(/fonts/ar/Tajawal-ExtraBold.ttf)',{weight:'800'})]){ await f.load(); document.fonts.add(f); }
function room(){ const g = new T.Group(); const floorW = [0xa9744a,0x96653f].map(c => mat(c, {roughness:.3, metalness:.1}));
  for(let x=-6;x<6;x++) for(let z=-4;z<14;z++) mesh(box(.995,.04,.995), floorW[(x+z&1)?0:1], x+.5,-.02,z+.5, g, false);
  mesh(box(14,6,.3), mat(0xb58a66), 0,3,-4.2, g, false); mesh(box(14,1.05,.08), mat(0x6e4a32, {roughness:.5}), 0,.52,-4.03, g, false); mesh(box(14,.07,.12), mat(0xd9b48a), 0,1.08,-4.02, g, false);
  for(const x of [-1.15,1.15]){ mesh(ball(.09), glow(0xffc37a,2.6), x,2.2,-3.9, g, false); mesh(cyl(.05,.11,.14), mat(0x8a5a2c, {metalness:.8, roughness:.25}), x,2.08,-3.93, g, false);
    const h = new T.Mesh(new T.PlaneGeometry(1.7,2.6), new T.MeshBasicMaterial({map:POOL, transparent:true, blending:T.AdditiveBlending, depthWrite:false})); h.position.set(x,2.25,-4.0); g.add(h); }
  for(const [x,y] of [[-3.9,2.0],[3.6,2.0],[3.6,1.5]]){ mesh(box(1.5,.06,.3), mat(0x5a3a26), x,y,-3.9, g, false);
    for(let i=0;i<9;i++) mesh(box(.11,.26+rnd(i+x)*.16,.22), mat([0x8c3b32,0x2f6b58,0x35507a,0xd9a441][i%4]), x-.6+i*.15, y+.19, -3.9, g, false); } for(const s of [-1,1]) mesh(box(.3,6,16), mat(0xdcc6a4), s*5.6,3,3.8, g, false);
  for(const x of [-2.4,2.4]){ mesh(box(1.7,1.6,.08), mat(0x7a5236), x,2.4,-4.02, g, false); mesh(box(1.5,1.4,.06), lit(0xf0925a), x,2.4,-3.96, g, false); mesh(box(.05,1.4,.03), mat(0x7a5236), x,2.4,-3.92, g, false); mesh(box(1.5,.05,.03), mat(0x7a5236), x,2.4,-3.92, g, false); }
  lamp(g,-1.3,-2.6,3.6,2); lamp(g,1.3,-2.6,3.6,2); lamp(g,3.0,-2.9,1.9,0);
  mesh(box(14,.16,.06), mat(0x6e4a32), 0,.08,-4.02, g, false); mesh(box(2.8,.02,2), mat(0x8c3b32), 0,.012,-1.6, g, false);
  mesh(box(.95,.72,.05), mat(0xd9a441, {metalness:.7, roughness:.3}), 0,2.5,-4.02, g, false); mesh(box(.82,.59,.05), mat(0x35507a), 0,2.5,-3.99, g, false); mesh(ball(.13), mat(0xf0b36a), .18,2.58,-3.99, g, false).scale.z = .15; mesh(box(1.9,.55,.8), mat(0x2f6b58), -3.6,.35,-2.8, g); mesh(box(1.9,.7,.22), mat(0x2f6b58), -3.6,.85,-3.2, g);
  mesh(cyl(.3,.24,.55), mat(0xb8683f), 3.7,.28,-3.3, g); mesh(ball(.5), mat(0x3f8f45), 3.7,.95,-3.3, g); return g; }
const SETS = {park: park(), mall: mall(), harbour: harbour(), room: room()};
scene.add(...Object.values(SETS));
const theBus = bus(); scene.add(theBus); const bird = pigeon(); scene.add(bird); const cv = paper();
const everyone = []; let NOW = 0;
const sky2 = new Sky(); sky2.scale.setScalar(900); const U = sky2.material.uniforms;
U.turbidity.value = 8; U.rayleigh.value = 3.4; U.mieCoefficient.value = .004; U.mieDirectionalG.value = .8;
U.sunPosition.value.setFromSphericalCoords(1, T.MathUtils.degToRad(87.5), T.MathUtils.degToRad(152));
const envScene = new T.Scene(); envScene.add(sky2); const floor = new T.Mesh(new T.PlaneGeometry(2000,2000), new T.MeshBasicMaterial({color:0x6b5a45})); floor.rotation.x = -Math.PI/2; floor.position.y = -2; envScene.add(floor);
const ENV = new T.PMREMGenerator(r).fromScene(envScene, 0, .1, 2000).texture;
envScene.remove(sky2); sky2.material.uniforms.showSunDisc && (sky2.material.uniforms.showSunDisc.value = 0); scene.add(sky2);
// an indoor mirror: a dim warm box with bright lamp panels, for glossy floors, glass and metal
const roomEnv = new T.Scene(); roomEnv.add(new T.Mesh(box(20,12,20), new T.MeshBasicMaterial({color:0x4a382a, side:T.BackSide})));
for(const x of [-5,0,5]) for(const z of [-6,0,6]){ const o = new T.Mesh(box(1.8,.1,1.2), new T.MeshBasicMaterial({color:new T.Color(0xffd9a0).multiplyScalar(5)})); o.position.set(x,5.8,z); roomEnv.add(o); }
for(const x of [-9.8,9.8]) for(const z of [-6,0,6]){ const o = new T.Mesh(box(.1,3,3), new T.MeshBasicMaterial({color:new T.Color(0xffe3b8).multiplyScalar(2)})); o.position.set(x,-1,z); roomEnv.add(o); }
const INDOOR = new T.PMREMGenerator(r).fromScene(roomEnv, .02).texture;
const MALLFOG = new T.Fog(0x8a6648, 12, 46);
// outdoors is the warm evening; rooms and the mall are lit by warm lamps with a cool rim
const FOG = new T.Fog(0xc98d7a, 24, 110); sky2.material.fog = false;
function light(where){ const o = where === 'park' || where === 'harbour'; sky2.visible = o;
  r.toneMappingExposure = o ? .72 : .92; hemi.intensity = o ? 1.3 : 1.05; hemi.color.set(o ? 0xc9c4ff : 0xffe6c8); hemi.groundColor.set(o ? 0x7a6248 : 0x5c3f2c);
  sun.color.set(o ? 0xffb468 : 0xffdcb6); sun.intensity = o ? 4.1 : 2.5; sun.position.set(...(o ? [5,4.5,4.5] : [3.5,5,4.5])); fill.intensity = o ? 1.1 : 1.0;
  scene.fog = o ? FOG : where === 'mall' ? MALLFOG : null; }
// shiny things (car paint, glass, metal) mirror the evening sky
const paint = (color, o={}) => new T.MeshPhysicalMaterial({color, roughness:.28, metalness:.35, clearcoat:1, clearcoatRoughness:.06, envMap:ENV, envMapIntensity:.6, ...o});
const rbox = (w,h,d) => new RoundedBoxGeometry(w,h,d,3,Math.min(w,h,d)*.42);
for(const [n,g] of Object.entries(SETS)) g.traverse(o => { const m = o.material, indoor = n === 'mall' || n === 'room';
  if(m && m.isMeshStandardMaterial && m.metalness > (indoor ? .05 : .5)){ m.envMap = indoor ? INDOOR : ENV; m.envMapIntensity = indoor ? .9 : .7; } });
const composer = new EffectComposer(r, new T.WebGLRenderTarget(720, 1280, {type:T.HalfFloatType, samples:4}));
composer.addPass(new RenderPass(scene, cam)); composer.addPass(new UnrealBloomPass(new T.Vector2(720,1280), .28, .45, 1.05)); composer.addPass(new OutputPass());
// shots that move fast are blurred (a video may name its own in V.fast)
const FAST = new Set(['jump','runaway','chauffeur', ...(V.fast || [])]);
async function person(name, sex='male'){ const a = await actor(name, sex); everyone.push(a); return a; }
const CROWD = [['Female_Adult_01','female'],['Male_Adult_08','male'],['Business_Female_02','female'],['Construction_Male_07','male'],['Male_Adult_01','male'],['Business_Male_04','male']];
async function crowdOf(n, extra){ const kinds = extra ? [...CROWD, [extra,'male']] : CROWD, out = [];
  for(let i=0;i<n;i++) out.push(await person(...kinds[i%kinds.length])); return out; }
const api = {T, V, LANG, scene, look, face, put, person, crowdOf, headOf, handOf, mat, mesh, box, ball, cyl,
  theBus, bird, cv, speak, rbox, paint, now:()=>NOW, ...holding({scene, mat, mesh, cyl, headOf})};
const SHOTS = await VIDEO.stage(api);

// ---------- captions ----------  one chunk per line, the coloured word tagged: 'the {r:wrong} way'
const COL = {r:'#f64542', y:'#faca33', g:'#7cdf6b', o:'#f79c48', b:'#74c6fa'};
const font = () => LANG === 'ar' ? '800 80px Tajawal' : '800 68px Poppins';
const words = WORDS[LANG]; let used = 0;
const CHUNKS = V.captions.map(line => { const parts = [], re = /\{([rygob]):([^}]*)\}|([^\s{}]+)/g; let m;
  while((m = re.exec(line))) m[1] ? m[2].split(' ').forEach(w => parts.push([w, COL[m[1]]])) : parts.push([m[3], '#fff']);
  if(used >= words.length) throw new Error('captions have more words than the voice: ' + line);
  const start = words[used][1] / SPEED, w = words.slice(used, used+parts.length); used += parts.length; return {start, parts, words:w}; });
if(used !== words.length) throw new Error(`captions have ${used} words, the voice has ${words.length}: they must match one to one`);
const DURATION = words[words.length-1][2] / SPEED + .1 + (V.tail||0);
function caption(t){ let c = CHUNKS[0]; for(const x of CHUNKS) if(x.start <= t+.05) c = x;
  out.font = font(); out.direction = LANG==='ar'?'rtl':'ltr'; out.textBaseline = 'alphabetic'; out.lineJoin = 'round';
  const sp = out.measureText(' ').width, ws = c.parts.map(p => out.measureText(p[0]).width), total = ws.reduce((a,b)=>a+b,0) + sp*(ws.length-1);
  const sc = Math.min(1, 660/total); out.save(); out.translate(470, 1325); out.scale(sc,sc);
  let x = LANG==='ar' ? total/2 : -total/2;
  c.parts.forEach(([w,col],i) => { out.textAlign = LANG==='ar'?'right':'left'; out.shadowColor='rgba(0,0,0,.55)'; out.shadowBlur=8; out.shadowOffsetY=6;
    out.strokeStyle='#0f0c14'; out.lineWidth=13; out.strokeText(w,x,0); out.shadowColor='transparent';
    out.fillStyle = col; out.fillText(w,x,0); x += (LANG==='ar'?-1:1)*(ws[i]+sp); });
  out.restore(); }

// optional headline, pinned at the top for the whole video (inside x 60-940, y 220-420): headline:'...' in the language block
function headline(){ if(!V.headline) return; out.save(); out.font = LANG==='ar' ? '800 72px Tajawal' : '800 62px Poppins';
  out.direction = LANG==='ar'?'rtl':'ltr'; out.textAlign = 'center'; out.textBaseline = 'middle';
  const w = out.measureText(V.headline).width, sc = Math.min(1, 800/w), bw = w*sc + 64;
  out.fillStyle = '#fff'; out.shadowColor = 'rgba(0,0,0,.4)'; out.shadowBlur = 14; out.shadowOffsetY = 6;
  out.beginPath(); out.roundRect(500 - bw/2, 250, bw, 120, 30); out.fill(); out.shadowColor = 'transparent';
  out.translate(500, LANG==='ar' ? 314 : 312); out.scale(sc, sc); out.fillStyle = '#111016'; out.fillText(V.headline, 0, 0); out.restore(); }
// shots: [[first caption index, shot name], ...]; the last one may be 'loop' (the first picture again)
// a third number starts the shot that many seconds early, in the pause before the line (a reaction shot)
const SHOT_LIST = V.shots.map(([i,n,lead]) => [Math.max(0, CHUNKS[i].start - (lead||0)), n]);
const bg = {park: sky('#4c8fe0','#ffd9a8'), mall: sky('#3a2a22','#b08862'), room: sky('#6e5440','#b99a78'), harbour: sky('#4c8fe0','#ffd9a8')};
function pose(t){ NOW = t; let k = 0; while(k+1 < SHOT_LIST.length && SHOT_LIST[k+1][0] - .06 <= t) k++;
  let [start, name] = SHOT_LIST[k], u = Math.max(0, t - start);
  if(name === 'loop'){ NOW = t - DURATION; u = NOW; name = SHOT_LIST[0][1]; }
  for(const a of everyone) a.g.visible = false; theBus.visible = bird.visible = cv.visible = false;
  const where = (V.sets || {})[name] || V.set;
  for(const [n,g] of Object.entries(SETS)) g.visible = n === where;
  scene.background = bg[where]; light(where);
  SHOTS[name](u, NOW); scene.updateMatrixWorld(true); cam.updateMatrixWorld(true); return {k, name}; }
window.frame = n => { const t = n/FPS, at = pose(t); const fast = !LONG && FAST.has(at.name), N = fast ? 3 : 1;
  for(let k=0;k<N;k++){ if(fast) pose(t + (k/(N-1) - .5)/FPS*.6); if(LONG) r.render(scene, cam); else composer.render(); out.globalAlpha = 1/(k+1); out.drawImage(r.domElement, 0, 0, 1080, 1920); }
  out.globalAlpha = 1; caption(t); headline();
  return document.getElementById('o').toDataURL('image/jpeg', .9); };
// framing check: in the middle of every shot at least one head is on screen, above the captions
window.info = () => { const bad = []; SHOT_LIST.forEach(([start,name],k) => { const end = k+1 < SHOT_LIST.length ? SHOT_LIST[k+1][0] : DURATION;
    pose((start+end)/2);
    const seen = everyone.some(a => { if(!a.g.visible) return false; const p = headOf(a).project(cam); const x = (p.x+1)*540, y = (1-p.y)*960; return p.z < 1 && x > 60 && x < 1020 && y > (V.headline ? 450 : 80) && y < 1230; });
    if(!seen) bad.push(`shot ${k} "${name}" at ${start.toFixed(1)} s: no face in the picture above the captions`); });
  const mids = SHOT_LIST.map(([s],k) => (s + (k+1 < SHOT_LIST.length ? SHOT_LIST[k+1][0] : DURATION))/2);
  return {talks: talks.length, headline: !!V.headline, duration: DURATION, frames: Math.round(DURATION*FPS), shots: SHOT_LIST.length, bad, mids, sfx: (V.sfx || []).map(([i,k]) => [CHUNKS[i].start, k])}; };
window.ready = true;
