// Switch the active YouTube channel WITHOUT Studio's account menu (Dec 25 2026).
// For the day the PC's Chrome draws no frames (the menu does not open then, by script or by a real click). Works on a normal day too.
// HOW: 1) navigate the tab to https://www.youtube.com/channel_switcher ;
//      2) paste this file's code (grep -v '^//' youtube/desk_switch.js) into one javascript call, with WANT set to the channel's
//         exact name and ID to its channel id. It reads YouTube's own list of this account's channels and follows the link that
//         YouTube gives for that row (the link a click on the row follows). It types nothing and signs in nowhere.
//         It answers {frames, names, res}: res is 'switching to <name>', '<name> is already active', or what was wrong.
//      3) the tab lands on Studio's page for that channel. Read the channel name (`ytcp-navigation-drawer #entity-name`,
//         by textContent: innerText is empty while Chrome draws nothing). What the tab's TITLE says tells the next step:
//         "Oops": navigate to https://studio.youtube.com/ (the root) and read the name there;
//         "YouTube Creator Studio" with no name, or a name that is still the OLD channel: navigate to
//         https://studio.youtube.com/channel/<ID> and read again; a navigate that "ended without loading a page" (the tab
//         stayed on youtube.com/account): navigate once more to the channel's address.
//         Dec 25: all eleven switches ended on the right channel with these steps. Only then paste desk_fast.js: a page
//         load forgets it, so never paste before the name is right. Do not put an analytics address into `next`: it
//         lands on "Oops". Open the channel first, check the name, then go on from there with location.assign.
// The list holds the six project channels (Yallah Say 🇲🇦 UC_c7QhlukkSAR-qHKeSvkPA, Congrats Engineer UCDkfxHa7q5Ea0OoiSSi8DHA,
// The Dark Told Me AR UCzwjwEz-9pso6UiPg9-6QSA, Yallah Say 🇵🇸 UCXJLd8EVa_XOLnQwnfxtoxw, Kef Tenbeni UC8qDuZpMDQXRrowaNp29vow,
// The Dark Told Me UCXm0SVD8jw0hv7dhL2KsjXA). Never pick anything else. The list can take 20 s to arrive: the code waits 35 s.
const WANT='Kef Tenbeni'; const ID='UC8qDuZpMDQXRrowaNp29vow';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const FRAMES=await new Promise(r=>{ let ok=false; requestAnimationFrame(()=>{ ok=true; r(true); }); setTimeout(()=>r(ok),1000); });
if(!FRAMES&&!window.__rafShim){ const T=new Map(); let n=1e9; window.requestAnimationFrame=cb=>{ const id=++n; T.set(id,setTimeout(()=>{ T.delete(id); cb(performance.now()); },16)); return id; }; window.cancelAnimationFrame=id=>{ if(T.has(id)){ clearTimeout(T.get(id)); T.delete(id); } }; window.__rafShim=true;
  try{ Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'hidden'}); Object.defineProperty(document,'hidden',{configurable:true,get:()=>true}); document.dispatchEvent(new Event('visibilitychange')); }catch(e){} }
const txt=t=>t?(t.simpleText||(t.runs||[]).map(r=>r.text).join('')):'';
let items=[]; for(let i=0;i<70&&!items.length;i++){ const sw=document.querySelector('ytd-channel-switcher-page-renderer'); const data=sw&&(sw.data||(sw.polymerController&&sw.polymerController.data)); items=data&&data.contents?data.contents.map(c=>c.accountItemRenderer).filter(Boolean):[]; if(!items.length) await sleep(500); }
const names=items.map(a=>txt(a.accountName)+(a.isSelected?' (active)':'')); const hit=items.filter(a=>txt(a.accountName)===WANT); let res;
if(hit.length!==1) res='not exactly one '+WANT+': '+hit.length;
else if(hit[0].isSelected) res=WANT+' is already active';
else{ const tok=hit[0].serviceEndpoint.selectActiveIdentityEndpoint.supportedTokens.find(t=>t.accountSigninToken); const u=new URL(tok.accountSigninToken.signinUrl,location.origin);
  if(u.origin!=='https://www.youtube.com'||u.pathname!=='/signin') res='unexpected link '+u.origin+u.pathname;
  else{ u.searchParams.set('next','https://studio.youtube.com/channel/'+ID); setTimeout(()=>{ location.href=u.toString(); },50); res='switching to '+WANT; } }
JSON.stringify({frames:FRAMES&&!window.__rafShim,names,res})
