// A skit: people on screen talk to each other, each with their own voice. No narrator.
// A line: [who, text, {shot, gap, react, sfx, tag}]
//   who   the cast name that speaks (lips)
//   shot  starts a new shot with this line       gap   silent seconds before the line (the pause before a punchline)
//   react shot shown during that pause           sfx   sound at the start of the line
//   tag   voice direction for the voice only, such as [deadpan]
// {y:word} colours a whole word. skit.py reads the same lines to build the voice and the word timings.
const plain = t => t.replace(/\{[rygob]:([^}]*)\}/g, '$1');
// a colour tag over several words becomes one tag a word, so a caption cut never splits it
const caption = t => t.replace(/\{([rygob]):([^}]*)\}/g, (m, c, w) => w.split(' ').map(x => `{${c}:${x}}`).join(' ')).replace(/(?<!\{[rygob])[.,!?:…،؟\u064b-\u0652]/g, '');
const size = c => plain(c).length;
const cut = c => { const w = c.split(' ');
  if(size(c) <= (/[\u0600-\u06ff]/.test(c) ? 19 : 22) || w.length < 2) return [c];
  let best = 1; for(let i=2;i<w.length;i++) if(Math.abs(size(w.slice(0,i).join(' '))-size(c)/2) < Math.abs(size(w.slice(0,best).join(' '))-size(c)/2)) best = i;
  return [...cut(w.slice(0,best).join(' ')), ...cut(w.slice(best).join(' '))]; };
export function skit({en, ar, stage}){
  const build = L => { const {lines, ...rest} = L, shots = [], sfx = [], captions = [], says = [];
    lines.forEach(([who, t, o = {}]) => { const from = captions.length; captions.push(...cut(caption(t)));
      if(o.react) shots.push([from, o.react, o.gap || 0]);
      if(o.shot) shots.push([from, o.shot]); if(o.sfx) sfx.push([from, o.sfx]); says.push([who, from, captions.length]); });
    return {...rest, shots, sfx, captions, says}; };
  // a skit may be written for one language only: each audience has its own jokes
  const E = en && build(en), A = ar && build(ar);
  const voice = L => L && L.lines.map(([who, t, o = {}]) => ({who, text: plain(t), tag: o.tag || '', gap: o.gap || 0}));
  return {en: E, ar: A, lines: {en: voice(en), ar: voice(ar)},
    async stage(api){
      const made = await stage(api);
      for(const [who, from, to] of (api.LANG === 'ar' ? A : E).says) api.speak(made.cast[who], from, to);
      return made.shots; }};
}
