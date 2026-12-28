// Shorts written as one list of lines per language, so captions, shots, lips, sounds and the voice text come from one place.
// A line: [text, {shot, sfx, say}]. `shot` starts a new shot, `say` names who speaks this line on screen (lips).
// {y:word} colours a whole word. The voice text is the same words with the punctuation kept.
const plain = t => t.replace(/\{[rygob]:([^}]*)\}/g, '$1');
const caption = t => t.replace(/(?<!\{[rygob])[.,!?:…،؟\u064b-\u0652]/g, '');
// a caption longer than 22 letters shrinks too small to read on a phone, so it is cut at the middle word
const size = c => plain(c).length;
const cut = c => { const w = c.split(' ');
  if(size(c) <= 22 || w.length < 2) return [c];
  let best = 1; for(let i=2;i<w.length;i++) if(Math.abs(size(w.slice(0,i).join(' '))-size(c)/2) < Math.abs(size(w.slice(0,best).join(' '))-size(c)/2)) best = i;
  return [...cut(w.slice(0,best).join(' ')), ...cut(w.slice(best).join(' '))]; };
export function short({en, ar, stage}){
  const build = L => { const {lines, ...rest} = L, shots = [], sfx = [], captions = [], says = [];
    lines.forEach(([t, o = {}]) => { const from = captions.length; captions.push(...cut(caption(t)));
      if(o.shot) shots.push([from, o.shot]); if(o.sfx) sfx.push([from, o.sfx]); if(o.say) says.push([o.say, from, captions.length]); });
    return {...rest, shots, sfx, captions, says}; };
  const E = build(en), A = build(ar);
  const text = L => [L.lines.map(([t]) => plain(t)).join(' ')];
  return {en: E, ar: A, text: {en: text(en), ar: text(ar)},
    async stage(api){
      const made = await stage(api);
      for(const [who, from, to] of (api.LANG === 'ar' ? A : E).says) api.speak(made.cast[who], from, to);
      return made.shots; }};
}
