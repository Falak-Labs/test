// Shared bits of the Jan 1 2027 skits: a sign with words that can flip on the punchline, and two framing helpers.
export function gag(api){
  const {T, LANG, scene, mat, mesh, box, put, face, look} = api, ar = LANG === 'ar';
  const sign = (w, h, x=0, y=2.05, z=-.35) => { const c = document.createElement('canvas'); c.width = 640; c.height = Math.round(640*h/w);
    const g = c.getContext('2d'), tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace;
    const group = new T.Group(); scene.add(group); group.position.set(x,y,z);
    mesh(box(w+.07,h+.07,.04), mat(0x2a211c), 0,0,0, group);
    const p = new T.Mesh(new T.PlaneGeometry(w,h), new T.MeshBasicMaterial({map:tex, color:0xd8d8d8})); p.position.z = .022; group.add(p);
    // lines: [text, size, colour]
    group.write = (back, lines) => { g.fillStyle = back; g.fillRect(0,0,c.width,c.height); g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = ar?'rtl':'ltr';
      lines.forEach(([t,size,col],i) => { g.direction = /[\u0600-\u06ff]/.test(t) ? 'rtl' : 'ltr'; g.font = `800 ${size}px ${ar?'Tajawal':'Poppins'}`; g.fillStyle = col; g.fillText(t, c.width/2, c.height*(i+.5)/lines.length, c.width-30); }); tex.needsUpdate = true; group.visible = true; };
    return group; };
  return {ar, sign};
}
