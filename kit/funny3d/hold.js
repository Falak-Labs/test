// Things people hold, made to look like themselves and put into the hand. Red team, Dec 30: a plain blue slab behind the
// ear and cups beside the wrists read as a broken render. Rule: a thing a person holds is in the hand and looks like itself.
// Poses are solved every frame from the clip's own pose (two-bone reach, hand aim, finger curl), so they work with any clip.
// Actor space: +x is the actor's left, +y up, +z where they face. Call these AFTER put() in the same shot.
import * as T from 'three';

export function holding({scene, mat, mesh, cyl, headOf}){
  const V3 = (x,y,z) => new T.Vector3(x,y,z);
  const wp = b => b.getWorldPosition(new T.Vector3());
  const bone = (a, s, n) => a.bones[`Bip01_${s}_${n}`];
  const side = s => s === 'L' ? 1 : -1;
  const at = (a, x,y,z) => { a.g.updateMatrixWorld(true); return a.g.localToWorld(V3(x,y,z)); };
  const dir = (a, x,y,z) => V3(x,y,z).normalize().applyQuaternion(a.g.getWorldQuaternion(new T.Quaternion()));
  // rotate a bone by a world-space rotation
  function spin(b, q){ const p = b.parent.getWorldQuaternion(new T.Quaternion()), w = b.getWorldQuaternion(new T.Quaternion());
    b.quaternion.copy(p.invert().multiply(q).multiply(w)); b.updateMatrixWorld(true); }
  const turn = (b, from, to) => spin(b, new T.Quaternion().setFromUnitVectors(from.clone().normalize(), to.clone().normalize()));

  // put the wrist on `target`, the elbow toward `pole`
  function reach(a, s, target, pole){
    a.g.updateMatrixWorld(true);
    const up = bone(a,s,'UpperArm'), fo = bone(a,s,'Forearm'), hand = bone(a,s,'Hand');
    const S = wp(up), E = wp(fo), l1 = S.distanceTo(E), l2 = E.distanceTo(wp(hand));
    const to = target.clone().sub(S), d = Math.min(l1+l2-.002, Math.max(Math.abs(l1-l2)+.002, to.length())); to.normalize();
    const x = (l1*l1 - l2*l2 + d*d)/(2*d), h = Math.sqrt(Math.max(0, l1*l1 - x*x));
    const out = pole.clone().addScaledVector(to, -pole.dot(to)).normalize();
    turn(up, E.sub(S), S.clone().addScaledVector(to, x).addScaledVector(out, h).sub(S));
    const E2 = wp(fo); turn(fo, wp(hand).sub(E2), S.clone().addScaledVector(to, d).sub(E2)); }

  // the hand's wrist, finger direction and palm normal (the thumb sits on the palm side)
  function frame(a, s){ const W = wp(bone(a,s,'Hand')), d = wp(bone(a,s,'Finger2')).sub(W).normalize();
    const n = wp(bone(a,s,'Finger1')).sub(W).cross(wp(bone(a,s,'Finger4')).sub(W)).normalize();
    if(n.dot(wp(bone(a,s,'Finger02')).sub(W)) < 0) n.negate();
    n.addScaledVector(d, -n.dot(d)).normalize(); return {W, d, n}; }
  const basis = (d, n) => { const x = d.clone().normalize(), z = x.clone().cross(n).normalize(), y = z.clone().cross(x);
    return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z)); };
  // turn the hand so the fingers point along d and the palm faces n
  function aim(a, s, d, n){ const f = frame(a, s); spin(bone(a,s,'Hand'), basis(d, n).multiply(basis(f.d, f.n).invert())); }
  // bend the fingers toward the palm (radians per joint); `open` names fingers that stay straight
  function curl(a, s, k=.6, thumb=.25, open=[]){ const n = frame(a, s).n;
    for(const f of ['1','2','3','4','0']){ if(open.includes(f)) continue; const amt = f === '0' ? thumb : k;
      for(const j of ['','1','2']){ const b = bone(a,s,'Finger'+f+j);
        const v = j === '2' ? wp(b).sub(wp(b.parent)) : wp(bone(a,s,'Finger'+f+(j === '' ? '1' : '2'))).sub(wp(b));
        spin(b, new T.Quaternion().setFromAxisAngle(v.cross(n).normalize(), amt)); } } }

  // ---------- the things ----------
  function tex(w, h, draw){ const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; }
  const outline = (w,h,r) => { const s = new T.Shape(); s.moveTo(-w/2+r,-h/2); s.lineTo(w/2-r,-h/2); s.quadraticCurveTo(w/2,-h/2,w/2,-h/2+r);
    s.lineTo(w/2,h/2-r); s.quadraticCurveTo(w/2,h/2,w/2-r,h/2); s.lineTo(-w/2+r,h/2); s.quadraticCurveTo(-w/2,h/2,-w/2,h/2-r);
    s.lineTo(-w/2,-h/2+r); s.quadraticCurveTo(-w/2,-h/2,-w/2+r,-h/2); return s; };
  const slab = (w,h,r,t) => { const g = new T.ExtrudeGeometry(outline(w,h,r), {depth:t, bevelEnabled:false, curveSegments:6}); g.translate(0,0,-t/2); return g; };
  const round = (x, a,b,w,h,r, c) => { x.fillStyle = c; x.beginPath(); x.roundRect(a,b,w,h,r); x.fill(); };
  const dot = (x, a,b,r, c) => { x.fillStyle = c; x.beginPath(); x.arc(a,b,r,0,7); x.fill(); };
  const SCREENS = {
    call(x,w,h){ const l = x.createLinearGradient(0,0,0,h); l.addColorStop(0,'#3d6fd0'); l.addColorStop(1,'#132447'); x.fillStyle = l; x.fillRect(0,0,w,h);
      dot(x, w/2, 130, 52, '#e9eef7'); dot(x, w/2, 116, 19, '#7d8aa6'); x.fillStyle = '#7d8aa6'; x.beginPath(); x.arc(w/2, 178, 36, Math.PI, 0); x.fill();
      round(x, 52, 208, 100, 18, 9, '#fff'); round(x, 72, 238, 60, 10, 5, '#c5d3f5'); dot(x, 58, 366, 30, '#ff3b30'); dot(x, 146, 366, 30, '#34c759');
      for(const a of [58,146]) round(x, a-15, 361, 30, 10, 5, '#fff'); },
    video(x,w,h){ const l = x.createLinearGradient(0,0,0,h); l.addColorStop(0,'#ffb347'); l.addColorStop(1,'#e0457b'); x.fillStyle = l; x.fillRect(0,0,w,h);
      dot(x, w/2, h/2, 56, 'rgba(0,0,0,.45)'); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(w/2-18, h/2-32); x.lineTo(w/2+34, h/2); x.lineTo(w/2-18, h/2+32); x.fill();
      round(x, 16, h-44, w-32, 8, 4, 'rgba(255,255,255,.55)'); round(x, 16, h-44, (w-32)*.35, 8, 4, '#ff2d20'); dot(x, 16+(w-32)*.35, h-40, 10, '#fff');
      x.fillStyle = '#fff'; x.beginPath(); x.moveTo(30,50); x.lineTo(46,50); x.lineTo(66,32); x.lineTo(66,92); x.lineTo(46,74); x.lineTo(30,74); x.fill();
      x.strokeStyle = '#fff'; x.lineWidth = 7; x.lineCap = 'round'; for(const r of [18,34,50]){ x.beginPath(); x.arc(72, 62, r, -.8, .8); x.stroke(); } },
    chat(x,w,h){ x.fillStyle = '#eef1f6'; x.fillRect(0,0,w,h); round(x,0,0,w,56,0,'#1f7a5c'); dot(x,30,28,16,'#fff');
      for(const [a,b,c,d,col] of [[14,80,130,44,'#fff'],[62,140,128,44,'#c8f7b5'],[14,200,100,36,'#fff'],[48,252,142,56,'#c8f7b5'],[14,324,120,40,'#fff']]) round(x,a,b,c,d,14,col);
      round(x,12,380,w-70,36,18,'#fff'); dot(x,w-30,398,20,'#1f7a5c'); }
  };
  // a phone: metal rim, dark body, a lit screen in front (+z) and a camera island on the back
  function phone(screen='call', rim=0x59616e){ const g = new T.Group();
    mesh(slab(.082,.164,.015,.009), mat(rim, {roughness:.38, metalness:.45}), 0,0,0, g);
    mesh(slab(.075,.157,.012,.0106), mat(0x15161c, {roughness:.35, metalness:.3}), 0,0,0, g);
    const lcd = new T.Mesh(new T.PlaneGeometry(.068,.147), new T.MeshBasicMaterial({map:tex(204,441,SCREENS[screen]), color:0xb4b4b4})); lcd.position.z = .0058; g.add(lcd);
    mesh(slab(.036,.036,.009,.004), mat(0x454954, {roughness:.2, metalness:.6}), .015,.052,-.0062, g);
    for(const y of [.0605,.0435]){ const rim2 = mesh(cyl(.0078,.0078,.004), mat(0xaeb6c1, {roughness:.2, metalness:.9}), .015,y,-.0088, g);
      const glass = mesh(cyl(.0056,.0056,.005), mat(0x0a1020, {roughness:.05, metalness:.8}), .015,y,-.0092, g); rim2.rotation.x = glass.rotation.x = Math.PI/2; }
    g.visible = false; scene.add(g); return g; }
  // a takeaway coffee: white paper cup, kraft sleeve, dark lid; height .15, centre of the sleeve at the origin
  function cup(){ const g = new T.Group();
    mesh(cyl(.047,.036,.128), mat(0xf7f2e8, {emissive:0x262626}), 0,0,0, g);
    mesh(cyl(.0458,.0418,.056), mat(0xb0773f, {roughness:.9}), 0,-.004,0, g);
    mesh(cyl(.051,.051,.015), mat(0x3b2a20, {roughness:.4}), 0,.07,0, g);
    mesh(cyl(.034,.04,.012), mat(0x3b2a20, {roughness:.4}), 0,.083,0, g);
    g.visible = false; scene.add(g); return g; }
  const face = (p, from, to) => { const z = to.clone().sub(from).normalize(), y = V3(0,1,0).addScaledVector(z, -z.y).normalize(), x = y.clone().cross(z);
    p.visible = true; p.position.copy(from); p.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z)); };

  // ---------- holds ----------
  // a phone at the ear: the screen against the head, the hand round its lower half
  function ear(a, p, s='L'){ const k = side(s); a.g.updateMatrixWorld(true);
    const ctr = headOf(a).addScaledVector(dir(a,k,0,0), .097).addScaledVector(dir(a,0,1,0), .03).addScaledVector(dir(a,0,0,1), .03);
    const y = dir(a, 0, 1, -.38), z = dir(a, -k, 0, .3), x = y.clone().cross(z).normalize(); z.crossVectors(x, y).normalize();
    p.visible = true; p.position.copy(ctr); p.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));
    reach(a, s, ctr.clone().addScaledVector(dir(a,k,0,0), .034).addScaledVector(y, -.11).addScaledVector(dir(a,0,0,1), -.012), dir(a, k*.55, -1, .45));
    aim(a, s, y.clone().addScaledVector(dir(a,0,0,1), .12), dir(a, -k, 0, .25));
    curl(a, s, .3, .15); }
  // a phone held in front in one hand; the screen looks at `to` (default: the holder's own eyes).
  // `show`: held up to be seen by others, the hand behind it
  function view(a, p, s='R', {x=.1, y=1.22, z=.28, to, show=false}={}){ const k = side(s);
    reach(a, s, at(a, k*x, y-.075, show ? z-.05 : z-.04), dir(a, k, -.8, -.2));
    if(show) aim(a, s, dir(a, -k*.5, 1, .1), dir(a, -k*.15, 0, 1)); else aim(a, s, dir(a, -k*.45, .55, 1), dir(a, -k*.2, .9, -.6));
    const f = frame(a, s), ctr = f.W.clone().addScaledVector(f.d, .075).addScaledVector(f.n, .022);
    face(p, ctr, to || headOf(a).addScaledVector(V3(0,1,0), .06));
    curl(a, s, .5, .2); }
  // the other hand's index finger pressing the phone
  function tap(a, p, s='L'){ const k = side(s);
    reach(a, s, p.position.clone().addScaledVector(dir(a,k,0,0), .1).addScaledVector(dir(a,0,1,0), -.04).addScaledVector(dir(a,0,0,1), -.03), dir(a, k, -.7, -.3));
    aim(a, s, p.position.clone().sub(wp(bone(a,s,'Hand'))), dir(a, -k*.3, -.6, .5));
    curl(a, s, 1.1, .4, ['1']); }
  // a cup in the palm, upright
  function grip(a, s, c){ const f = frame(a, s); c.visible = true; c.quaternion.identity();
    c.position.copy(f.W).addScaledVector(f.d, .072).addScaledVector(f.n, .058); curl(a, s, .55, .2); }
  // one cup, offered in front
  function offer(a, s, c, {x=.14, y=1.1, z=.3}={}){ const k = side(s);
    reach(a, s, at(a, k*x, y, z), dir(a, k, -.6, -.5)); aim(a, s, dir(a, -k*.1, .05, 1), dir(a, -k, 0, .05)); grip(a, s, c); }
  // a coffee in each hand
  function twoCups(a, right, left){ offer(a, 'R', right, {x:.2, y:1.19, z:.24}); offer(a, 'L', left, {x:.2, y:1.19, z:.24}); }

  return {phone, cup, ear, view, tap, grip, offer, twoCups, reach, aim, curl};
}
