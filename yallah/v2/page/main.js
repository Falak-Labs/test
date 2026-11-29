/* Yallah Say, new style (v2). Draws one frame of the Short for any time t: window.renderFrame(t).
   script.js says what happens (beats), tl.js says when (starts, word times, mouth levels). Nothing here depends on
   the clock: the same t always gives the same picture, so the video can be filmed frame by frame. */
(function () {
  const S = window.SCRIPT, TL = window.TL, B = S.beats, T = TL.beats;
  const $ = id => document.getElementById(id);
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const ease = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
  const out = x => { x = clamp(x, 0, 1); return 1 - Math.pow(1 - x, 3); };
  const back = x => { x = clamp(x, 0, 1); const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  const lerp = (a, b, x) => a + (b - a) * x;
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const stage = $('stage'), L = S.labels;
  const THEME = { ma: { brand: '#D93A45', brand2: '#A81E2C', hi: '#EE5560' }, pa: { brand: '#1E9E57', brand2: '#0E6A38', hi: '#3CC47C' } }[S.theme];
  stage.style.setProperty('--brand', THEME.brand); stage.style.setProperty('--brand2', THEME.brand2); stage.style.setProperty('--hi', THEME.hi);
  $('endbg').style.background = `radial-gradient(circle at 50% 30%,${THEME.hi} 0,${THEME.brand} 38%,${THEME.brand2} 100%)`;

  const MIC = '<svg viewBox="0 0 24 24" width="30" height="30" fill="currentColor"><path d="M12 15a4 4 0 0 0 4-4V6a4 4 0 0 0-8 0v5a4 4 0 0 0 4 4zm7-4a1 1 0 1 0-2 0 5 5 0 0 1-10 0 1 1 0 1 0-2 0 7 7 0 0 0 6 6.92V21H8a1 1 0 1 0 0 2h8a1 1 0 1 0 0-2h-3v-3.08A7 7 0 0 0 19 11z"/></svg>';
  const CHECK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#22A45D"/><path d="M6.5 12.5l3.6 3.6 7.4-7.6" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const STAR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.4 5.9 20.8l1.4-6.8L2.2 9.3l6.9-.8z"/></svg>';
  const PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z"/></svg>';

  /* when each beat takes the screen: a moment before it is heard (the first is there from the very first frame,
     so the frame a platform may use as the cover is a finished picture) */
  const show = B.map((b, i) => i === 0 ? -1 : Math.max(T[i - 1].b + 0.04, T[i].a - 0.22));
  const beatAt = t => { let i = 0; for (let k = 0; k < B.length; k++) { if (show[k] <= t) i = k; else break; } return i; };
  const TURNV = ['tprompt', 'turn', 'wrep', 'wturn', 'qwait', 'qturn'];
  const viewKey = b => TURNV.includes(b.mode) ? 'turn:' + (b.mode[0] === 'w' ? 'w' : b.mode === 'qwait' ? 'q' + b.j : b.mode === 'qturn' ? 'qt' + b.j : 'k' + b.k) : null;

  /* where things stand in each kind of scene */
  const LAY = {
    talk: { yx: 292, ys: 1, ex: 790, es: 1, eo: 1, dim: 0, board: 0, end: 0, rx: 540, ry: 318, rs: 1 },
    word: { yx: 214, ys: .6, ex: 866, es: .6, eo: 1, dim: 1, board: 1, end: 0, rx: 540, ry: 1010, rs: .92 },
    quiz: { yx: 214, ys: .6, ex: 866, es: .6, eo: 1, dim: 1, board: 1, end: 0, rx: 540, ry: 1010, rs: .92 },
    end: { yx: 540, ys: .43, ex: 1260, es: .5, eo: 0, dim: 0, board: 0, end: 1, rx: 540, ry: 318, rs: 1 }
  };
  const BASE = 1218;
  const sceneStart = B.map((b, i) => { let k = i; while (k > 0 && B[k - 1].scene === b.scene) k--; return k; });

  /* ---------- build the page once ---------- */
  const imgs = [];
  const img = (src, cls) => { const e = new Image(); e.className = cls || ''; e.ok = true; imgs.push(new Promise(r => { e.onload = r; e.onerror = () => { e.ok = false; e.style.display = 'none'; r(); }; })); e.src = src; return e; };
  const bgimg = $('bgimg'); imgs.push(new Promise(r => { if (bgimg.complete) r(); else { bgimg.onload = r; bgimg.onerror = r; } }));
  const CH = {};
  for (const k of ['Y', 'E']) {
    const d = document.createElement('div'); d.className = 'ch';
    const t1 = img(`art/${k}_talk1.png`), t2 = img(`art/${k}_talk2.png`), blink = img(`art/${k}_blink.png`);
    d.appendChild(img(`art/${k}_base.png`)); d.appendChild(t1); d.appendChild(t2); d.appendChild(blink);
    t1.style.opacity = 0; t2.style.opacity = 0; blink.style.opacity = 0;
    $('chars').appendChild(d);
    CH[k] = { d, t1, t2, blink };
  }

  // top bar
  const pgs = S.segs.map(s => `<div class="pg">${s === 'word' ? STAR : s === 'listen' ? PLAY : s === 'quiz' ? '?' : esc(s)}</div>`).join('');
  $('top').innerHTML = `<div id="brand"><img class="logo" src="art/logo.png">${S.icon ? `<img class="ico" src="art/icon.png">` : ''}<span class="t1 ar">${esc(S.title.ar)}</span></div><div id="prog">${pgs}</div>`;
  const PG = Array.from(document.querySelectorAll('.pg'));

  // boards
  const W = S.word;
  let wordHTML = '';
  if (W) {
    const f = W.full, tr = W.trap;
    const big = tr ? esc(f.slice(0, tr.from)) + `<span class="trap">${esc(f.slice(tr.from, tr.to))}<span class="reads" id="reads"><bdi class="en">${esc(f.slice(tr.from, tr.to))}</bdi> = <bdi class="ar">${esc(tr.reads)}</bdi></span></span>` + esc(f.slice(tr.to)) : esc(f);
    const parts = W.parts.map((p, k) => `<div class="part"><div class="p1">${esc(p)}</div><div class="p2">${esc(W.say[k] || '')}</div>${W.ar && W.ar[k] ? `<div class="p3">${esc(W.ar[k])}</div>` : ''}</div>`).join('');
    const not = B.find(b => b.mode === 'wnot');
    const wrong = not ? (not.en.match(/not\s+["“]?([^."”]+)/i) || [0, ''])[1] : '';
    wordHTML = `<div class="inner" id="bw"><span class="chip tagc ar lab">${esc(L.word)}</span><div class="mean ar">${esc(W.mean || '')}</div>
      <div id="wordbig" class="en"><span id="wordin" style="display:inline-block">${big}</span></div><div id="wnot" class="en"><span>✗ <b>${esc(wrong)}</b></span></div><div id="parts">${parts}</div></div>`;
  }
  $('board').innerHTML = wordHTML + `<div class="inner" id="bq"><span class="chip tagc ar lab" id="qlab"></span><div id="qshow" class="ar"></div>
      <div id="qbar"><div id="qfill"></div></div><div id="qans" class="en">${CHECK}<span id="qtxt"></span></div></div>`;
  const PARTS = Array.from(document.querySelectorAll('.part'));

  // ring, tick, end card
  $('ring').innerHTML = `<svg viewBox="0 0 200 200" width="200" height="200"><circle cx="100" cy="100" r="92" fill="rgba(42,28,23,.72)"/>
    <circle cx="100" cy="100" r="80" fill="none" stroke="rgba(255,251,239,.25)" stroke-width="14"/>
    <circle id="rarc" cx="100" cy="100" r="80" fill="none" stroke="#FFC233" stroke-width="14" stroke-linecap="round" transform="rotate(-90 100 100)" stroke-dasharray="502.65" stroke-dashoffset="0"/>
    <g transform="translate(58 56) scale(3.5)" fill="#FFFBEF"><path d="M12 15a4 4 0 0 0 4-4V6a4 4 0 0 0-8 0v5a4 4 0 0 0 4 4zm7-4a1 1 0 1 0-2 0 5 5 0 0 1-10 0 1 1 0 1 0-2 0 7 7 0 0 0 6 6.92V21H8a1 1 0 1 0 0 2h8a1 1 0 1 0 0-2h-3v-3.08A7 7 0 0 0 19 11z"/></g></svg>`;
  $('tick').innerHTML = CHECK;
  const handle = { ma: '@YallahSayMa', pa: '@YallahSay-Pa' }[S.theme];
  $('end').innerHTML = `<img class="logo" src="art/logo.png"><div class="f1 ar">${esc(L.follow)}</div><div class="f2 en">${handle}</div><div class="f3 ar">${esc(L.more)}</div>`;

  // the speech bubble: one layer per beat, made once
  const card = $('card'), CC = [];
  const wspans = (text, hot, cls) => text.split(' ').map((w, k) => `<span class="w ${cls}${(hot || []).includes(k) ? ' hot' : ''}">${esc(w)}</span>`).join(' ');
  const NAME = { Y: S.cast.Y.name, E: S.cast.E.name };
  function tagOf(b) {
    if (b.scene === 'word') return L.word;
    if (b.scene === 'quiz') return (b.qlabel || L.quiz) + ' ' + (b.j + 1);
    if (['listen', 'replay', 'bravo'].includes(b.mode)) return L.listen;
    if (b.k !== undefined && b.mode !== 'mid') return L.phrase + ' ' + (b.k + 1);
    return '';
  }
  B.forEach((b, i) => {
    const m = b.mode, tag = tagOf(b), c = document.createElement('div');
    let h;
    if (TURNV.includes(m)) {
      let main, sub;
      if (m === 'qwait') { main = `<div class="main en" style="text-align:center;letter-spacing:16px;color:#C9BFB6">? ? ?</div>`; sub = `<div class="sub ar" style="text-align:center">${esc(b.prompt || L.say_it)}</div>`; }
      else if (m[0] === 'w') { main = `<div class="main en" style="text-align:center">${esc(W.full)}</div>`; sub = `<div class="sub ar" style="text-align:center">${esc(L.say_it)}</div>`; }
      else { main = `<div class="main en">${wspans(b.en, b.hot, 'd')}</div>`; sub = `<div class="sub ar">${esc(b.tr || '')}</div>`; }
      c.className = 'cc turnv';
      h = `<div class="hd"><span class="chip go">${MIC}<span class="ar">${esc(L.turn)}</span></span></div>${main}${sub}`;
    } else if (b.sp === 'E') {
      let main = m === 'wslow' ? W.parts.map(p => `<span class="w f">${esc(p)}</span>`).join('<span style="color:#C9BFB6"> · </span>') : wspans(b.en, b.hot, 'f');
      let sub = m === 'cold' ? '؟؟؟' : m === 'wwhole' || m === 'wslow' ? (W.mean || '') : m === 'qa' ? (b.tr || b.show || '') : (b.tr || '');
      c.className = 'cc';
      h = `<div class="hd"><span class="chip who en">${esc(NAME.E)}</span>${tag ? `<span class="chip tagc ar">${esc(tag)}</span>` : ''}</div>
        <div class="main en"${m === 'wslow' || m === 'wwhole' ? ' style="text-align:center"' : ''}>${main}</div>${sub ? `<div class="sub ar"${m === 'wslow' || m === 'wwhole' ? ' style="text-align:center"' : ''}>${esc(sub)}</div>` : ''}`;
    } else {
      const pin = b.en ? `<div class="pin en">${b.en.split(' ').map((w, k) => (b.hot || []).includes(k) ? `<span class="hot">${esc(w)}</span>` : esc(w)).join(' ')}</div>` : '';
      c.className = 'cc rtl';
      h = `<div class="hd"><span class="chip who ar">${esc(NAME.Y)}</span>${tag ? `<span class="chip tagc ar">${esc(tag)}</span>` : ''}</div>${pin}
        <div class="main ar">${wspans(b.ar, null, 'f')}</div>${b.lat && !pin ? `<div class="sub en">${esc(b.lat)}</div>` : ''}`;
    }
    c.innerHTML = h;
    card.appendChild(c);
    const ws = TURNV.includes(m) ? [] : Array.from(c.querySelectorAll('.main .w'));
    CC.push({ c, ws, st: ws.map(() => 'f'), pinhot: c.querySelector('.pin .hot'), same: i > 0 && viewKey(b) && viewKey(b) === viewKey(B[i - 1]) });
  });

  const QF = {}, QS = {};
  const showHTML = x => x.wrong ? `<span class="x">✗</span><span class="s">${esc(x.show)}</span>` : esc(x.show);
  function fit() {       // every bubble's words must fit inside it: shrink the ones that do not
    for (const o of CC) {
      o.c.style.display = 'block';
      const main = o.c.querySelector('.main'), sub = o.c.querySelector('.sub');
      let fs = parseFloat(getComputedStyle(main).fontSize), ss = sub ? parseFloat(getComputedStyle(sub).fontSize) : 0, n = 0;
      while (o.c.scrollHeight > o.c.clientHeight + 1 && fs > 40 && n++ < 14) {
        fs -= 4; main.style.fontSize = fs + 'px';
        if (sub && ss > 30) { ss -= 2; sub.style.fontSize = ss + 'px'; }
      }
      o.c.style.display = 'none';
    }
    const wb = $('wordbig'), wi = $('wordin');
    if (wb) { $('bw').style.display = 'block'; let fs = 150; while (wi.offsetWidth > 880 && fs > 70) { fs -= 6; wb.style.fontSize = fs + 'px'; } $('bw').style.display = 'none'; }
    // quiz questions: one line each, as large as fits
    const qsh = $('qshow');
    if (qsh) {
      $('bq').style.display = 'block';
      for (const x of B) if (x.mode === 'q') {
        qsh.className = x.wrong ? 'en wrong' : 'ar'; qsh.style.fontSize = '84px'; qsh.innerHTML = showHTML(x);
        QS[x.j] = Math.max(44, Math.min(84, Math.floor(84 * qsh.clientWidth / Math.max(1, qsh.scrollWidth))));
      }
      qsh.innerHTML = ''; $('bq').style.display = 'none';
    }
    // quiz answers: each one must fit inside its pill
    const qt = $('qtxt'), qa = $('qans');
    if (qt && qa) {
      $('bq').style.display = 'block';
      for (const x of B) if (x.mode === 'qa') {
        qt.style.fontSize = '60px'; qt.textContent = x.en;
        const room = qa.clientWidth - 62 - 18 - 64;
        QF[x.j] = Math.max(34, Math.min(60, Math.floor(60 * room / Math.max(1, qt.offsetWidth))));
      }
      qt.textContent = ''; $('bq').style.display = 'none';
    }
  }

  /* ---------- one frame ---------- */
  // paper for the 'well done' moments: always the same pieces, so every render of a Short is identical
  const rnd = k => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const PARTY = ['bravo', 'wgood'];
  const CONF = Array.from({ length: 34 }, (_, j) => {
    const c = document.createElement('i'), w = 20 + Math.round(rnd(j + 3) * 20);
    c.style.width = w + 'px'; c.style.height = Math.round(w * (0.45 + 0.5 * rnd(j + 7))) + 'px';
    c.style.background = ['#FFD76A', '#FFFBEF', THEME.hi, '#22A45D', '#3FB6C9', '#FFC233'][j % 6];
    $('confetti').appendChild(c); return c;
  });
  let confOn = false;
  let lastBeat = -1, lastQ = -1;
  const setCls = (o, k, s) => { if (o.st[k] !== s) { o.st[k] = s; const w = o.ws[k]; w.classList.remove('f', 'c', 'd'); w.classList.add(s); } };
  const blinkAt = (t, per, off) => ((t + off) % per) < 0.13;
  const spk = i => (i >= 0 && !B[i].sil && T[i]) ? B[i].sp : null;

  function renderFrame(t) {
    t = clamp(t, 0, TL.dur);
    const i = beatAt(t), b = B[i], tl = T[i], k = t - show[i], p = t - tl.a;
    const prev = i > 0 ? B[i - 1] : null;

    // scene blend: from the scene before to this one, over the first 0.45 s of the scene
    const s0 = sceneStart[i], A = LAY[b.scene], P = s0 > 0 ? LAY[B[s0 - 1].scene] : A;
    const sx = ease((t - show[s0]) / 0.45);
    const lay = {}; for (const q in A) lay[q] = lerp(P[q], A[q], sx);

    // background
    const z = 1.06 + 0.07 * (t / TL.dur);
    bgimg.style.transform = `scale(${z.toFixed(4)}) translateY(${(-10 * t / TL.dur).toFixed(2)}px)`;
    bgimg.style.filter = lay.dim > 0.01 ? `blur(${(7 * lay.dim).toFixed(2)}px)` : 'none';
    $('dim').style.opacity = (lay.dim * 0.92).toFixed(3);
    $('endbg').style.opacity = lay.end.toFixed(3);

    // who is speaking, and how open the mouth is
    const who = b.sil ? null : b.sp, was = prev ? (prev.sil ? null : prev.sp) : null;
    const f = Math.floor(p * 30), envAt = n => (!b.sil && n >= 0 && n < tl.env.length) ? (+tl.env[n]) / 9 : 0;
    const lvl = envAt(f), big = lvl >= 0.8 && Math.max(envAt(f - 1), envAt(f + 1)) >= 0.8;      // wide only on the loud peaks, never for one frame
    const em = ease(k / 0.22);
    for (const key of ['Y', 'E']) {
      const C = CH[key], x = key === 'Y' ? lay.yx : lay.ex, s = key === 'Y' ? lay.ys : lay.es;
      const e1 = who === key ? 1 : who ? -1 : 0, e0 = was === key ? 1 : was ? -1 : 0, e = lerp(e0, e1, em);
      const talking = who === key && p >= -0.02 && p <= (tl.b - tl.a) + 0.05;
      const bob = Math.sin(t * 1.7 + (key === 'Y' ? 0 : 2.1)) * 3 - (talking ? lvl * 7 : 0);
      const sc = s * (1 + 0.045 * e);
      C.d.style.transform = `translate(${(x - 307.5).toFixed(2)}px,${(BASE - 820 + bob).toFixed(2)}px) scale(${sc.toFixed(4)})`;
      C.d.style.opacity = key === 'E' ? lay.eo.toFixed(3) : 1;
      C.d.style.filter = e < -0.02 ? `brightness(${(1 + 0.2 * e).toFixed(3)}) saturate(${(1 + 0.12 * e).toFixed(3)})` : 'none';
      C.d.style.zIndex = e > 0 ? 3 : 2;
      const wide = talking && big && C.t2.ok, small = talking && lvl >= 0.3 && !wide;      // three mouths: closed, a little open, wide
      C.t1.style.opacity = small && C.t1.ok ? 1 : 0;
      C.t2.style.opacity = wide || (small && !C.t1.ok && C.t2.ok) ? 1 : 0;
      C.blink.style.opacity = blinkAt(t, key === 'Y' ? 3.7 : 4.3, key === 'Y' ? 0.9 : 2.3) ? 1 : 0;
    }

    // the speech bubble
    if (i !== lastBeat) {
      CC.forEach((o, n) => { o.c.style.display = n === i ? 'block' : 'none'; });
      lastBeat = i;
    }
    const o = CC[i];
    if (o.same) { o.c.style.opacity = 1; o.c.style.transform = 'none'; }
    else { o.c.style.opacity = ease(k / 0.16).toFixed(3); o.c.style.transform = `translateY(${((1 - out(k / 0.24)) * 18).toFixed(2)}px)`; }
    if (o.ws.length) {
      if (b.mode === 'wslow') {
        const pr = tl.parts || [];
        o.ws.forEach((w, n) => setCls(o, n, pr[n] ? (p >= pr[n][1] + 0.12 ? 'd' : p >= pr[n][0] - 0.04 ? 'c' : 'f') : 'd'));
      } else {
        o.ws.forEach((w, n) => setCls(o, n, p >= (tl.e[n] !== undefined ? tl.e[n] : 99) - 0.02 ? 'd' : p >= (tl.w[n] !== undefined ? tl.w[n] : 99) - 0.03 ? 'c' : 'f'));
      }
    }
    if (o.pinhot) o.pinhot.style.transform = `scale(${(1 + 0.1 * Math.max(0, Math.sin(t * 7))).toFixed(3)})`;
    const turnNow = TURNV.includes(b.mode), turnWas = prev && TURNV.includes(prev.mode);
    $('mine').style.opacity = lerp(turnWas ? 1 : 0, turnNow ? 1 : 0, em).toFixed(3);
    const tx = who === 'Y' ? lay.yx : who === 'E' ? lay.ex : null, tx0 = was === 'Y' ? lay.yx : was === 'E' ? lay.ex : tx;
    const tail = $('tail');
    if (tx === null || turnNow) tail.style.opacity = lerp(turnWas || was === null ? 0 : 1, 0, em).toFixed(3);
    else { tail.style.opacity = 1; tail.style.left = (lerp(tx0 === null ? tx : tx0, tx, em) - 56 - 31).toFixed(1) + 'px'; }

    // progress
    PG.forEach((e, n) => {
      const st = n < b.seg ? 'done' : n === b.seg ? 'on' : '';
      if (e.dataset.st !== st) { e.dataset.st = st; e.className = 'pg' + (st ? ' ' + st : ''); }
      e.style.transform = n === b.seg ? `scale(${(1.12 + 0.03 * Math.sin(t * 5)).toFixed(3)})` : 'none';
    });

    // the viewer's turn: a ring that empties
    const ring = $('ring'), sil = !!b.sil;
    if (sil) {
      const d = tl.b - tl.a, r = clamp(p / d, 0, 1);
      ring.style.opacity = Math.min(ease(k / 0.18), ease((d - p) / 0.15 + 0.4)).toFixed(3);
      ring.style.transform = `translate(${(lay.rx - 100).toFixed(1)}px,${(lay.ry - 100).toFixed(1)}px) scale(${(lay.rs * (0.9 + 0.1 * back(k / 0.3))).toFixed(4)})`;
      $('rarc').setAttribute('stroke-dashoffset', (502.65 * r).toFixed(2));
    } else ring.style.opacity = 0;

    // a short banner over the heads (the hook in two words)
    const ban = $('banner');
    if (b.banner) {
      if (ban.dataset.t !== b.banner) { ban.dataset.t = b.banner; ban.firstChild.textContent = b.banner; }
      const q = t - show[i] - 0.08, left = (i + 1 < B.length ? show[i + 1] : TL.dur) - t;
      ban.style.opacity = Math.min(ease(q / 0.12), ease(left / 0.15)).toFixed(3);
      ban.style.transform = `rotate(${(-3 + 1.2 * Math.sin(t * 3)).toFixed(2)}deg) scale(${(0.6 + 0.4 * back(q / 0.32)).toFixed(4)})`;
    } else ban.style.opacity = 0;

    // well done, said out loud: a small burst of paper
    let ci = -1;
    for (let n = i; n >= 0 && n >= i - 2; n--) if (PARTY.includes(B[n].mode) && t >= T[n].a && t < T[n].a + 1.7) { ci = n; break; }
    if (ci >= 0) {
      const q = t - T[ci].a, word = B[ci].scene === 'word', ox = 540, oy = word ? 980 : 700;
      CONF.forEach((c, j) => {
        const a = -Math.PI / 2 + (rnd(j) - 0.5) * 2.3, v = 760 + 1100 * rnd(j + 50);
        const x = ox + Math.cos(a) * v * q * (1 - 0.18 * q), y = oy + Math.sin(a) * v * q + 1250 * q * q;
        c.style.opacity = clamp((1.7 - q) / 0.5, 0, 1).toFixed(3);
        c.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${((rnd(j + 9) * 900 - 450) * q).toFixed(1)}deg) scale(${clamp(q / 0.08, 0, 1).toFixed(3)})`;
      });
      confOn = true;
    } else if (confOn) { CONF.forEach(c => { c.style.opacity = 0; }); confOn = false; }

    // well done: a tick after the model says it again
    const tick = $('tick');
    if (b.fx === 'ding' && !b.sil && t >= tl.b - 0.02) {
      const q = t - tl.b;
      tick.style.opacity = 1; tick.style.transform = `translate(850px,1172px) scale(${back(q / 0.3).toFixed(4)})`;
    } else tick.style.opacity = 0;

    // boards
    const board = $('board'), bw = $('bw'), bq = $('bq');
    board.style.opacity = lay.board.toFixed(3);
    board.style.transform = `translateY(${((1 - lay.board) * -40).toFixed(2)}px) scale(${(0.94 + 0.06 * lay.board).toFixed(4)})`;
    const onBoard = b.scene === 'word' || b.scene === 'quiz' ? b.scene : (s0 > 0 ? B[s0 - 1].scene : '');
    if (bw) bw.style.display = onBoard === 'word' ? 'block' : 'none';
    bq.style.display = onBoard === 'quiz' ? 'block' : 'none';
    if (b.scene === 'word' && bw) {
      const iNot = B.findIndex(x => x.mode === 'wnot'), iSlow = B.findIndex(x => x.mode === 'wslow'), iWhole = B.findIndex(x => x.mode === 'wwhole');
      const reads = $('reads'); if (reads) reads.style.transform = `translateX(-50%) scale(${back((t - show[s0] - 0.5) / 0.35).toFixed(4)})`;
      const no = $('wnot'), inNot = i === iNot;
      no.style.opacity = inNot ? ease(k / 0.2).toFixed(3) : (iNot >= 0 && i === iNot + 1 ? (1 - ease(k / 0.2)).toFixed(3) : 0);
      const pv = iSlow >= 0 && i >= iSlow ? ease((t - show[iSlow]) / 0.3) : 0;
      $('parts').style.opacity = pv.toFixed(3);
      const pr = iSlow >= 0 ? (T[iSlow].parts || []) : [], ps = t - (iSlow >= 0 ? T[iSlow].a : 0);
      PARTS.forEach((e, n) => {
        let st = '';
        if (i === iSlow && pr[n]) st = ps >= pr[n][1] + 0.12 ? 'lit' : ps >= pr[n][0] - 0.04 ? 'on' : '';
        else if (i > iSlow) st = 'lit';
        if (e.dataset.st !== st) { e.dataset.st = st; e.className = 'part' + (st ? ' ' + st : ''); }
        e.style.transform = st === 'on' ? `scale(${(1 + 0.1 * back((ps - pr[n][0]) / 0.25)).toFixed(4)})` : 'none';
      });
      const wb = $('wordbig');
      wb.style.transform = i === iWhole && p >= 0 ? `scale(${(1 + 0.07 * Math.sin(clamp(p / 0.5, 0, 1) * Math.PI)).toFixed(4)})` : 'none';
    }
    if (b.scene === 'quiz') {
      const iq = B.findIndex(x => x.mode === 'q' && x.j === b.j), q0 = B[iq] || b;
      if (lastQ !== b.j) {
        lastQ = b.j; $('qlab').textContent = (q0.qlabel || L.quiz) + ' ' + (b.j + 1);
        const qs = $('qshow'); qs.className = q0.wrong ? 'en wrong' : 'ar'; qs.innerHTML = showHTML(q0); qs.style.fontSize = (QS[b.j] || 84) + 'px';
        const a = B.find(x => x.mode === 'qa' && x.j === b.j); $('qtxt').textContent = a ? a.en : ''; $('qtxt').style.fontSize = (QF[b.j] || 60) + 'px';
      }
      $('qshow').style.opacity = ease((t - show[iq]) / 0.25).toFixed(3);
      $('qshow').style.transform = `translateY(${((1 - out((t - show[iq]) / 0.3)) * 24).toFixed(2)}px)`;
      const fill = $('qfill'), bar = $('qbar'), ans = $('qans');
      let answered = false; for (let n = iq; n < i; n++) if (B[n].mode === 'qa' && B[n].j === b.j) answered = true;
      if (b.mode === 'qwait') { const d = tl.b - tl.a; fill.style.transform = `scaleX(${(1 - clamp(p / d, 0, 1)).toFixed(4)})`; bar.style.opacity = 1; ans.style.opacity = 0; }
      else if (b.mode === 'qa') { bar.style.opacity = 0; ans.style.opacity = ease(k / 0.15).toFixed(3); ans.style.transform = `scale(${(0.85 + 0.15 * back(k / 0.3)).toFixed(4)})`; }
      else if (answered) { bar.style.opacity = 0; ans.style.opacity = 1; ans.style.transform = 'none'; }      // the answer stays while it is practised
      else { fill.style.transform = 'scaleX(1)'; bar.style.opacity = ease(k / 0.3).toFixed(3); ans.style.opacity = 0; }
    }

    // the end card
    const end = $('end');
    end.style.opacity = lay.end.toFixed(3);
    if (b.scene === 'end') {
      const q = t - show[s0];
      end.querySelector('.logo').style.transform = `scale(${(0.6 + 0.4 * back((q - 0.1) / 0.45)).toFixed(4)})`;
      end.querySelector('.f1').style.transform = `translateY(${((1 - out((q - 0.25) / 0.4)) * 40).toFixed(2)}px) scale(${(1 + 0.03 * Math.sin(t * 5)).toFixed(4)})`;
      end.querySelector('.f2').style.transform = `translateY(${((1 - out((q - 0.4) / 0.4)) * 40).toFixed(2)}px)`;
      end.querySelector('.f3').style.transform = `translateY(${((1 - out((q - 0.5) / 0.4)) * 40).toFixed(2)}px)`;
    }
    $('top').style.opacity = (1 - lay.end).toFixed(3);
  }

  window.renderFrame = renderFrame;
  window.RENDER_DURATION = TL.dur;
  window.RENDER_READY = Promise.all([document.fonts.ready, ...imgs]).then(() => document.fonts.load('700 40px Fredoka')).then(() => document.fonts.load('800 40px "Baloo Bhaijaan 2"')).then(() => { fit(); renderFrame(0); });
})();
