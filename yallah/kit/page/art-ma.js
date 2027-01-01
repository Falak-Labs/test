/* art.js: backgrounds, props and icons, all drawn as SVG markup */
(function () {
  const P = {
    cream: '#F9EDD6', cream2: '#F0DBB6', plaster: '#E6CC9F', plaster2: '#D2B07C',
    cobalt: '#1F4BA8', navy: '#14306E', teal: '#1FA79E', saffron: '#F2B134', gold: '#E9B949',
    terra: '#C8623B', terra2: '#9E4425', wood: '#B0733A', wood2: '#7A4520', brass: '#E0A93E',
    brass2: '#9C6B1B', red: '#C1272D', white: '#FFFDF6', ink: '#2A1B14'
  };
  const f = n => Math.round(n * 10) / 10;
  const A = { P };

  function star(cx, cy, R, rot, ratio) {
    const p = [];
    for (let k = 0; k < 16; k++) {
      const a = (k * 22.5 + (rot || 0) - 90) * Math.PI / 180, r = k % 2 ? R * (ratio || 0.7654) : R;
      p.push(f(cx + r * Math.cos(a)) + ',' + f(cy + r * Math.sin(a)));
    }
    return p.join(' ');
  }
  A.star = star;

  // classic star-and-cross zellige tile
  function zellige(id, s, c) {
    c = c || {};
    const h = s / 2, a = c.a || P.cobalt, b = c.b || P.teal, w = c.w || P.white, d = c.d || P.saffron, g = f(s * 0.03);
    const dia = (x, y, r) => `<polygon points="${x},${y - r} ${x + r},${y} ${x},${y + r} ${x - r},${y}" fill="${d}" stroke="${w}" stroke-width="${g}"/>`;
    return `<pattern id="${id}" width="${s}" height="${s}" patternUnits="userSpaceOnUse">
<rect width="${s}" height="${s}" fill="${b}"/>
<polygon points="${star(h, h, h, 0)}" fill="${a}" stroke="${w}" stroke-width="${g}" stroke-linejoin="round"/>
<polygon points="${star(h, h, h * 0.56, 22.5)}" fill="${w}"/>
<polygon points="${star(h, h, h * 0.3, 0)}" fill="${d}"/>
${dia(0, 0, s * 0.13)}${dia(s, 0, s * 0.13)}${dia(0, s, s * 0.13)}${dia(s, s, s * 0.13)}
</pattern>`;
  }

  function band(id, s) {
    return `<pattern id="${id}" width="${s}" height="${s}" patternUnits="userSpaceOnUse">
<rect width="${s}" height="${s}" fill="${P.terra}"/>
<polygon points="${s / 2},${s * 0.14} ${s * 0.86},${s / 2} ${s / 2},${s * 0.86} ${s * 0.14},${s / 2}" fill="${P.white}"/>
<polygon points="${s / 2},${s * 0.32} ${s * 0.68},${s / 2} ${s / 2},${s * 0.68} ${s * 0.32},${s / 2}" fill="${P.cobalt}"/>
</pattern>`;
  }

  const commonDefs = `
<linearGradient id="gWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF1DD"/><stop offset="1" stop-color="#EFD9B2"/></linearGradient>
<linearGradient id="gWallU" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1000"><stop offset="0" stop-color="#FCF3E0"/><stop offset="1" stop-color="#F1DDB8"/></linearGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C58A4A"/><stop offset="1" stop-color="#8A5226"/></linearGradient>
<linearGradient id="gBoard" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A7460"/><stop offset="1" stop-color="#184D3E"/></linearGradient>
<linearGradient id="gFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9683F"/><stop offset="1" stop-color="#7E3F22"/></linearGradient>
<linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD0FF"/><stop offset="1" stop-color="#E9F7FF"/></linearGradient>
<radialGradient id="gPool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6D6" stop-opacity=".85"/><stop offset="1" stop-color="#FFF6D6" stop-opacity="0"/></radialGradient>
<radialGradient id="gVig" cx=".5" cy=".46" r=".75"><stop offset=".55" stop-color="#3A1E00" stop-opacity="0"/><stop offset="1" stop-color="#3A1E00" stop-opacity=".34"/></radialGradient>
<filter id="fSoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter>`;

  const wrap = (w, h, defs, body) =>
    `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 1080 1920"><defs>${commonDefs}${defs}</defs>${body}</svg>`;

  function board(x, y, w, h) {
    return `<g>
<rect x="${x - 34}" y="${y + h + 18}" width="${w + 68}" height="26" rx="9" fill="${P.wood2}"/>
<rect x="${x - 24}" y="${y - 24}" width="${w + 48}" height="${h + 48}" rx="24" fill="url(#gWood)"/>
<rect x="${x - 24}" y="${y - 24}" width="${w + 48}" height="${h + 48}" rx="24" fill="none" stroke="#5E3413" stroke-opacity=".45" stroke-width="4"/>
<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="url(#gBoard)"/>
<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="none" stroke="#0C2A20" stroke-opacity=".55" stroke-width="7"/>
<ellipse cx="${x + w * 0.3}" cy="${y + h * 0.8}" rx="${w * 0.26}" ry="${h * 0.09}" fill="#fff" opacity=".05"/>
<ellipse cx="${x + w * 0.72}" cy="${y + h * 0.22}" rx="${w * 0.2}" ry="${h * 0.08}" fill="#fff" opacity=".045"/>
<rect x="${x + 46}" y="${y + h + 8}" width="52" height="13" rx="6" fill="#FFFDF6"/>
<rect x="${x + 110}" y="${y + h + 8}" width="40" height="13" rx="6" fill="#FFD45C"/>
<rect x="${x + 162}" y="${y + h + 8}" width="46" height="13" rx="6" fill="#F59AA6"/>
<rect x="${x + w - 150}" y="${y + h - 8}" width="96" height="16" rx="5" fill="#D9C7A8"/>
<rect x="${x + w - 150}" y="${y + h + 4}" width="96" height="18" rx="5" fill="#5B4636"/>
</g>`;
  }

  // sample a cubic bezier
  function cubic(p0, p1, p2, p3, n) {
    const out = [];
    for (let i = 0; i <= n; i++) {
      const t = i / n, u = 1 - t;
      out.push([u * u * u * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t * t * t * p3[0],
        u * u * u * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t * t * t * p3[1]]);
    }
    return out;
  }

  // ---- MOROCCO'S OWN LOOK (Jan 1 2027): a medina street instead of the classroom, so the channel does not look like
  // Palestine's twin. Same places for the sign (the old board), the teacher, the card and the pupils.
  const OCHRE = ['#F4C36C', '#DC8F3D'], BLUE = '#1E5AA8', NIGHTBLUE = '#123E77', TRIM = '#FFF8EC';
  const streetDefs = () => `<linearGradient id="gSkyM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#79C2F6"/><stop offset="1" stop-color="#DDF2FF"/></linearGradient>
<linearGradient id="gOchre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${OCHRE[0]}"/><stop offset="1" stop-color="${OCHRE[1]}"/></linearGradient>
<linearGradient id="gDoor" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2C73C9"/><stop offset="1" stop-color="${NIGHTBLUE}"/></linearGradient>
<linearGradient id="gSign" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#86281F"/><stop offset="1" stop-color="#4B100C"/></linearGradient>
<linearGradient id="gRim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE3A0"/><stop offset="1" stop-color="#B9791F"/></linearGradient>`;

  // a keyhole (horseshoe) arch: centre cx, spring line sy, radius r, floor fy
  const keyhole = (cx, sy, r, fy) => `M${cx - r * 0.86} ${fy}V${sy + r * 0.5}C${cx - r * 1.08} ${sy + r * 0.25} ${cx - r} ${sy - r} ${cx} ${sy - r}C${cx + r} ${sy - r} ${cx + r * 1.08} ${sy + r * 0.25} ${cx + r * 0.86} ${sy + r * 0.5}V${fy}Z`;

  function door(cx, sy, r, fy) {
    let studs = '';
    for (let row = 0; row < 4; row++) for (let k = -2; k <= 2; k++) studs += `<circle cx="${cx + k * r * 0.28}" cy="${sy + r * 0.55 + row * (fy - sy - r * 0.7) / 4}" r="7" fill="#F4CE6A"/>`;
    return `<path d="${keyhole(cx, sy, r + 30, fy)}" fill="${TRIM}"/><path d="${keyhole(cx, sy, r + 14, fy)}" fill="${BLUE}"/>
<path d="${keyhole(cx, sy, r, fy)}" fill="url(#gDoor)"/><path d="M${cx} ${sy - r}V${fy}" stroke="${NIGHTBLUE}" stroke-width="6"/>${studs}`;
  }

  function merlons(y) {
    let m = '';
    for (let x = -30; x < 1110; x += 92) m += `<path d="M${x} ${y + 40}V${y}H${x + 14}V${y - 22}H${x + 48}V${y}H${x + 62}V${y + 40}Z" fill="url(#gOchre)"/>`;
    return m;
  }

  function cobbles(y0) {
    const tones = ['#D8C6AC', '#C9B497', '#E2D2BA', '#BFA98C'];
    let s = `<rect x="-60" y="${y0}" width="1200" height="${1990 - y0}" fill="#8E7B64"/>`, y = y0 + 6, row = 0;
    while (y < 1930) {
      const h = 40 + row * 7, w = h * 1.75;
      for (let x = -w + (row % 2 ? w / 2 : 0), k = 0; x < 1100; x += w + 7, k++) s += `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${h}" rx="${f(h * 0.42)}" fill="${tones[(row * 3 + k * 7) % 4]}"/>`;
      y += h + 7; row++;
    }
    return s;
  }

  function pot(x, y, k) {
    let leaves = '';
    [[-46, -70, -28], [-20, -104, -8], [12, -108, 14], [44, -74, 34], [0, -66, 0]].forEach(p => { leaves += `<ellipse cx="${p[0]}" cy="${p[1]}" rx="17" ry="46" transform="rotate(${p[2]} ${p[0]} ${p[1]})" fill="${p[2] % 2 ? '#3BA36B' : '#2E8B57'}"/>`; });
    return `<g transform="translate(${x},${y}) scale(${k})">${leaves}<path d="M-52 -34H52L36 62Q0 78 -36 62Z" fill="${P.terra}"/><rect x="-60" y="-48" width="120" height="22" rx="8" fill="${P.terra2}"/>
<path d="M-40 -4L-24 14L-8 -4L8 14L24 -4L40 14" fill="none" stroke="${TRIM}" stroke-width="6" stroke-linejoin="round"/></g>`;
  }

  function flowers(x, y, n, spread) {
    let s = '';
    for (let i = 0; i < n; i++) {
      const a = i * 2.39996, r = spread * Math.sqrt((i + 0.5) / n), cx = f(x + r * Math.cos(a)), cy = f(y + r * Math.sin(a) * 0.75);
      s += `<circle cx="${cx}" cy="${cy}" r="${16 + (i % 3) * 4}" fill="${i % 4 === 0 ? '#2E8B57' : i % 3 ? '#D9367B' : '#F05A9A'}"/>`;
      if (i % 4) s += `<circle cx="${cx}" cy="${cy}" r="4" fill="#FFE9A6"/>`;
    }
    return s;
  }

  // the hanging shop sign, where the chalkboard was (the renderer writes on it at the same places)
  function sign(x, y, w, h) {
    const chain = cx => { let c = `<path d="M${cx} ${y - 170}V${y - 20}" stroke="#7A5A22" stroke-width="7"/>`; for (let i = 0; i < 6; i++) c += `<ellipse cx="${cx}" cy="${y - 156 + i * 26}" rx="9" ry="14" fill="none" stroke="#E0A93E" stroke-width="5"/>`; return c; };
    const gem = (cx, cy) => `<polygon points="${star(cx, cy, 20, 0)}" fill="url(#gRim)" stroke="#5E3413" stroke-width="2"/><circle cx="${cx}" cy="${cy}" r="6" fill="${BLUE}"/>`;
    return `<g>${chain(x + 60)}${chain(x + w - 60)}
<rect x="${x - 24}" y="${y - 24}" width="${w + 48}" height="${h + 48}" rx="54" fill="url(#gRim)"/>
<rect x="${x - 24}" y="${y - 24}" width="${w + 48}" height="${h + 48}" rx="54" fill="none" stroke="#5E3413" stroke-opacity=".5" stroke-width="5"/>
<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="36" fill="url(#gSign)"/>
<rect x="${x + 16}" y="${y + 16}" width="${w - 32}" height="${h - 32}" rx="24" fill="none" stroke="#F4CE6A" stroke-opacity=".55" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>
${gem(x, y)}${gem(x + w, y)}${gem(x, y + h)}${gem(x + w, y + h)}</g>`;
  }

  // ---- the street behind the teacher (wide shot)
  A.bgTeacher = function (w, h) {
    const body = `<rect width="1080" height="1920" fill="url(#gSkyM)"/>
${merlons(262)}<rect x="-60" y="296" width="1200" height="716" fill="url(#gOchre)"/>
<rect x="-60" y="300" width="1200" height="12" fill="#B96F28" opacity=".45"/>
${door(380, 640, 290, 1012)}
<path d="${keyhole(930, 520, 92, 660)}" fill="${TRIM}"/><path d="${keyhole(930, 520, 74, 646)}" fill="url(#gDoor)"/>
<path d="M930 446V646M862 560H998" stroke="${TRIM}" stroke-width="8"/>
<rect x="828" y="660" width="204" height="24" rx="8" fill="${BLUE}"/>
${pot(880, 632, 0.5)}${pot(982, 632, 0.5)}
${flowers(1040, 330, 30, 150)}${flowers(28, 350, 14, 90)}
<rect x="-60" y="940" width="1200" height="72" fill="${TRIM}"/><rect x="-60" y="940" width="1200" height="14" fill="${BLUE}"/>
${sign(110, 480, 540, 410)}
${cobbles(1012)}
<rect x="-60" y="1012" width="1200" height="34" fill="#000" opacity=".16"/>
${pot(1012, 1060, 1.15)}
<rect width="1080" height="1920" fill="url(#gVig)"/>`;
    return wrap(w, h, streetDefs(), body);
  };

  // ---- the same street, soft, behind the pupils (close-up)
  A.bgKid = function (w, h, flip) {
    const carpet = `<g transform="translate(720,360)"><rect x="-14" y="-18" width="318" height="20" rx="8" fill="#7A4520"/>
<rect width="290" height="460" fill="#B3262C"/><rect x="18" y="18" width="254" height="424" fill="none" stroke="${TRIM}" stroke-width="10"/>
${[0, 1, 2].map(i => `<polygon points="145,${62 + i * 132} 225,${130 + i * 132} 145,${198 + i * 132} 65,${130 + i * 132}" fill="#F2B134" stroke="${TRIM}" stroke-width="8"/><polygon points="145,${100 + i * 132} 180,${130 + i * 132} 145,${160 + i * 132} 110,${130 + i * 132}" fill="${BLUE}"/>`).join('')}
${[0, 1, 2, 3, 4, 5, 6, 7].map(i => `<rect x="${12 + i * 36}" y="460" width="8" height="34" fill="${TRIM}"/>`).join('')}</g>`;
    const body = `<g ${flip ? 'transform="translate(1080,0) scale(-1,1)"' : ''}>
<rect x="-60" y="-60" width="1200" height="2040" fill="url(#gOchre)"/>
<rect x="-60" y="-60" width="1200" height="300" fill="url(#gSkyM)"/>${merlons(228)}
${door(190, 530, 170, 890)}
${carpet}
${flowers(620, 270, 26, 150)}${pot(630, 850, 1.2)}
<rect x="-60" y="870" width="1200" height="80" fill="${TRIM}"/><rect x="-60" y="870" width="1200" height="16" fill="${BLUE}"/>
${cobbles(950)}</g>`;
    return wrap(w, h, streetDefs(), body);
  };

  // ---- end card background
  A.bgEnd = function (w, h) {
    const s = 180, hh = s / 2;
    const defs = `<linearGradient id="gEnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A52C9"/><stop offset=".6" stop-color="#1B3A9C"/><stop offset="1" stop-color="#11246A"/></linearGradient>
<radialGradient id="gTop" cx=".5" cy="0" r=".8"><stop offset="0" stop-color="#9DB8FF" stop-opacity=".55"/><stop offset="1" stop-color="#9DB8FF" stop-opacity="0"/></radialGradient>
<pattern id="zO" width="${s}" height="${s}" patternUnits="userSpaceOnUse">
<polygon points="${star(hh, hh, hh, 0)}" fill="none" stroke="#fff" stroke-opacity=".11" stroke-width="4" stroke-linejoin="round"/>
<polygon points="${star(hh, hh, hh * 0.5, 22.5)}" fill="#fff" fill-opacity=".05"/>
<polygon points="0,${-s * 0.13} ${s * 0.13},0 0,${s * 0.13} ${-s * 0.13},0" fill="#fff" fill-opacity=".09"/>
<polygon points="${s},${s - s * 0.13} ${s + s * 0.13},${s} ${s},${s + s * 0.13} ${s - s * 0.13},${s}" fill="#fff" fill-opacity=".09"/>
<polygon points="${s},${-s * 0.13} ${s + s * 0.13},0 ${s},${s * 0.13} ${s - s * 0.13},0" fill="#fff" fill-opacity=".09"/>
<polygon points="0,${s - s * 0.13} ${s * 0.13},${s} 0,${s + s * 0.13} ${-s * 0.13},${s}" fill="#fff" fill-opacity=".09"/>
</pattern>`;
    const body = `<rect width="1080" height="1920" fill="url(#gEnd)"/><rect width="1080" height="1920" fill="url(#zO)"/>
<rect width="1080" height="1920" fill="url(#gTop)"/><rect width="1080" height="1920" fill="url(#gVig)" opacity=".7"/>`;
    return wrap(w, h, defs, body);
  };

  // ---- hanging brass lantern, origin at the ceiling hook
  A.lantern = function (id, len, k) {
    return `<g id="${id}"><line x1="0" y1="-60" x2="0" y2="${len}" stroke="${P.brass2}" stroke-width="5"/>
<g transform="translate(0,${len}) scale(${k})">
<circle id="${id}g" cx="0" cy="96" r="190" fill="url(#gGlow)"/>
<path d="M-9 0H9L14 16H-14Z" fill="${P.brass2}"/>
<path d="M-38 34Q0 -8 38 34Z" fill="${P.brass}"/>
<rect x="-44" y="30" width="88" height="12" rx="5" fill="${P.brass2}"/>
<path d="M-38 42L-58 100L-32 164H32L58 100L38 42Z" fill="url(#gLamp)"/>
<path d="M-38 42L-58 100L-32 164M38 42L58 100L32 164M0 42V164M-58 100H58M-19 42L-29 100L-16 164M19 42L29 100L16 164" fill="none" stroke="${P.brass2}" stroke-width="5.5" stroke-linejoin="round"/>
<path d="M-38 42L-58 100L-32 164H32L58 100L38 42Z" fill="none" stroke="${P.brass2}" stroke-width="7" stroke-linejoin="round"/>
<rect x="-38" y="160" width="76" height="12" rx="5" fill="${P.brass2}"/>
<path d="M-22 172Q0 204 22 172Z" fill="${P.brass}"/><circle cx="0" cy="198" r="7" fill="${P.brass2}"/>
</g></g>`;
  };

  // ---- meaning stickers (one per phrase), centred on 0,0, about 210 px wide
  A.icon = function (n) {
    const ring = c => `<circle r="108" fill="#fff"/><circle r="95" fill="${c}"/>`;
    const T = 'font-family="Noto Sans,DejaVu Sans,sans-serif" font-weight="700" text-anchor="middle"';
    if (n === 'tag') return ring('#DDF4F1') + `<g transform="rotate(-16)">
<path d="M-66 -40H26L70 0L26 40H-66Q-78 40 -78 28V-28Q-78 -40 -66 -40Z" fill="${P.saffron}"/>
<path d="M-66 -40H26L70 0L26 40H-66Q-78 40 -78 28V-28Q-78 -40 -66 -40Z" fill="none" stroke="#C98A12" stroke-width="5" stroke-linejoin="round"/>
<circle cx="40" cy="0" r="10" fill="#fff" stroke="#C98A12" stroke-width="4"/>
<text x="-24" y="22" font-size="64" fill="${P.ink}" ${T}>?</text></g>
<path d="M36 -12Q64 -52 44 -84" fill="none" stroke="${P.ink}" stroke-width="5" stroke-linecap="round"/>`;
    if (n === 'clock') return ring('#FFEFD9') + `<circle cx="-40" cy="-56" r="21" fill="${P.red}"/><circle cx="40" cy="-56" r="21" fill="${P.red}"/>
<path d="M-44 50L-58 70M44 50L58 70" stroke="${P.ink}" stroke-width="9" stroke-linecap="round"/>
<circle cx="0" cy="2" r="62" fill="#E4572E"/><circle cx="0" cy="2" r="48" fill="#FFFDF6"/>
<path d="M0 -36V-28M0 32V40M-38 2H-30M30 2H38" stroke="#B9AFA0" stroke-width="5" stroke-linecap="round"/>
<path d="M0 2V-28M0 2L22 14" stroke="${P.ink}" stroke-width="8" stroke-linecap="round"/><circle cx="0" cy="2" r="6" fill="${P.ink}"/>
<path d="M-10 -74H10" stroke="${P.ink}" stroke-width="9" stroke-linecap="round"/>`;
    if (n === 'tajine') return ring('#FFEFD9') + `<g transform="translate(0,12)">
<path d="M-30 -66Q-40 -78 -30 -90M0 -72Q-10 -84 0 -96M30 -66Q20 -78 30 -90" fill="none" stroke="#BBAA94" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="0" cy="48" rx="88" ry="22" fill="#8E3F1E"/><ellipse cx="0" cy="42" rx="88" ry="20" fill="#B5532E"/><ellipse cx="0" cy="40" rx="70" ry="13" fill="#7A3418"/>
<path d="M-62 40L-12 -44Q0 -58 12 -44L62 40Q0 56 -62 40Z" fill="${P.terra}"/>
<path d="M-62 40L-12 -44Q0 -58 12 -44L20 -30Q-14 -12 -34 46Q-50 44 -62 40Z" fill="#E28E60" opacity=".85"/>
<path d="M-46 24L-34 12L-22 24L-10 12L2 24L14 12L26 24L38 12L48 24" fill="none" stroke="#FFFDF6" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M-24 -12H24" stroke="#FFFDF6" stroke-width="5" stroke-linecap="round"/>
<circle cx="0" cy="-54" r="12" fill="#8E3F1E"/></g>`;
    if (n === 'what') return ring('#ECE5FF') + `<path d="M-70 -64H70Q88 -64 88 -46V26Q88 44 70 44H2L-34 78V44H-70Q-88 44 -88 26V-46Q-88 -64 -70 -64Z" fill="#7B5CD6"/>
<text x="-34" y="20" font-size="80" fill="#fff" ${T}>?</text><text x="30" y="20" font-size="80" fill="#FFD45C" ${T}>?</text>`;
    return ring('#DDF1FF') + `<g stroke="${P.saffron}" stroke-width="10" stroke-linecap="round"><path d="M-14 -78V-62M-14 46V62M-84 -8H-68M-64 -58L-52 -46M-64 42L-52 30M36 -58L24 -46"/></g>
<circle cx="-14" cy="-8" r="42" fill="#FFC83D"/><circle cx="-26" cy="-20" r="14" fill="#FFE08A"/>
<g fill="#fff" stroke="#B9D3EA" stroke-width="4"><ellipse cx="34" cy="38" rx="50" ry="26"/></g>
<circle cx="10" cy="26" r="24" fill="#fff"/><circle cx="42" cy="16" r="30" fill="#fff"/><ellipse cx="34" cy="40" rx="48" ry="23" fill="#fff"/>`;
  };

  window.A = A;
})();
