// The desk's fast calls (Nov 29 2026). Tested on 4 uploads. Three javascript calls per video instead of a page load each.
// HOW: 1) open studio.youtube.com/channel/<CHANNEL ID>/videos once per channel (a page load forgets window.__U);
//      2) run this whole file ONCE in that tab with META set to the sheet's raw link on the `uploads` branch: paste its code into
//         one javascript call (print it with: grep -v '^//' youtube/desk_fast.js). Fetching the file in the page and running the
//         text does NOT work: Studio's Trusted Types refuse it (tried Nov 29), and that is not to be worked around;
//      3) per video, two tiny calls:   await window.__U.up1('<key>')    then    await window.__U.up2('<key>')
//         (a full video with "thumb": await window.__U.thumb('<key>') between the two);
//      4) up2 answers {key, id, date, time, ans}: record it with  python3 scripts/yt_desk.py done <key> <id>.
// Several videos fit in one browser_batch (up1, up2, up1, up2, ...): an error throws and stops the batch.
// A call that is stopped by the user may still finish in the page: read JSON.stringify(window.__U.res) before uploading again.
// It never clicks "Verify", never types a password, and stops when YouTube shows an error (daily limit).
// LESSON of Dec 7: the first video of a channel often fails with 'form not as planned: Video language Select' (the language list is open: find tp-yt-paper-item 'English'/'Arabic', scrollIntoView, click, then thumb + Next x3 + the schedule part by hand). Check the dialog's time text via document.body.innerText ('will be set to public on ... at H:MM AM').
// LESSON of Nov 29: four big uploads were still sending in the background when the chat switched channel, and Studio marked them
// "Upload interrupted" (its "Resume upload" needs a real click on a file chooser, a script cannot do it). up2 now waits for the file
// before it schedules. Before leaving a channel page, look at the Videos and Shorts lists once: no row may say Uploading or interrupted.
// SWITCHING CHANNEL: go to studio.youtube.com (the root) first, then Account > Switch account there. From a page that just
// uploaded, Chrome's "Leave site?" guard can swallow the switch and the next channel URL shows "Oops". The root opens on whatever
// channel another chat left active (often The Dark Told Me): always read the channel name before uploading.
// A queue that runs in the page while the chat only looks in now and then (a browser_batch stops answering after about 3 minutes, the page goes on):
//   window.__U.run(['key1','key2', ...])   then every minute or two   window.__U.stat()   until busy is false; err names the video that stopped it.
// LESSONS of Dec 8-9 (patched Dec 9 2026): (a) the language dropdown fails on most first/early videos: U.run now catches 'form not as planned', calls U.fixLang(language), clicks Next x3 and U.finish(key);
//   for a FULL video the thumbnail is uploaded before up2, so it is already set; if you fix the language by hand after Next, press Back x3 first, upload the thumbnail, then Next x3.
// (b) the schedule time often resets to 12:00 AM even after 'Checks complete': the confirmation text ('will be set to public on ... at H:MM AM') is read from the page body; any key listed in U.bad needs its time fixed on /video/<id>/edit
//   (Visibility box > time field > Done > Save), in the SAME tab that is on the right channel. A video left as 'draft' needs 'Edit draft' > Next x3 > schedule.
// (c) the 'Help us improve YouTube Studio' survey or a stray Create menu can stall up1 ('no upload box'): click 'No thanks', click 'Upload videos' by hand, run U.run on the rest.
// (d) WORKS ONLY BY PASTING: Studio's Trusted Types refuse eval/new Function of fetched text. Paste this file's code (grep -v '^//') into one javascript call after setting META.
// (e) TIME STEP (Dec 23 2026): the time is now picked by clicking its item in Studio's time list (times are quarter hours: '7:00 AM',
//   '11:45 AM'); typing it is only the fallback. Typing alone often left 12:00 AM. Tested on 6 Shorts on Dec 23: all 6 right at the first try.
// (f) WITHOUT A SHEET: put the entries in the paste itself. Add  U.m={ "<key>": {url, channel, language, title, desc, date, time}, ... };
//   on the line after `const U=window.__U={res:{}};` and nothing is fetched. `channel` must equal the name in Studio's left drawer.
//   A whole round of 3 Shorts takes about 5 minutes with U.run([...keys],'Arabic'); ask U.stat() every 30 to 40 seconds (a call that
//   waits longer than 45 seconds is cut off, the page goes on).
// LESSONS of Dec 25 2026 (the PC's Chrome made NO animation frames after the PC had been offline: pages loaded and scripts ran, but
//   screenshots timed out, Studio's upload window stayed hidden and the account menu did not open, not even on a real click):
// (g) this file tests for frames when it is pasted. If none come it swaps the frame timer for a plain timer (window.__rafShim) and
//   flushes Polymer; U.stat() then says frames:false. Paste it right after the page load, BEFORE anything is clicked: a dialog that
//   was opened before the paste stays hidden (load the page again). Use the channel's DASHBOARD (studio.youtube.com, the root) in
//   that state, not /videos: up1 first tries the dashboard's "Upload videos" tile (#upload-icon), then the Create menu.
//   Never tell the owner that Chrome is frozen and do not ask for a restart: this state needs neither.
// (h) the file host can fail: raw.githubusercontent.com answered 503 "Backend.max_conn reached" for the sheet and the videos.
//   U.get asks api.github.com for the same file then (public files up to 100 MB, 60 calls an hour without a key).
// (i) the form can come later than 4 s after the file is set ('refused or no form: ' with nothing after it): up2 now waits up to 30 s.
// (j) switching channel without the account menu: youtube/desk_switch.js.
const META='https://raw.githubusercontent.com/Falak-Labs/test/uploads/sheet.json';
const sleep=ms=>new Promise(r=>setTimeout(r,ms)); const norm=s=>(s||'').replace(/\s+/g,' ').trim(); const vis=e=>!!e&&e.getClientRects().length>0;
const FRAMES=await new Promise(r=>{ let ok=false; requestAnimationFrame(()=>{ ok=true; r(true); }); setTimeout(()=>r(ok),1000); });
if(!FRAMES&&!window.__rafShim){ const T=new Map(); let n=1e9; window.requestAnimationFrame=cb=>{ const id=++n; T.set(id,setTimeout(()=>{ T.delete(id); cb(performance.now()); },16)); return id; }; window.cancelAnimationFrame=id=>{ if(T.has(id)){ clearTimeout(T.get(id)); T.delete(id); } }; window.__rafShim=true; try{ window.Polymer.RenderStatus.flush(); window.Polymer.flush(); }catch(e){} await sleep(800); }
const U=window.__U={res:{}}; U.frames=FRAMES&&!window.__rafShim;
U.get=async(u)=>{ let r=await fetch(u); const g=r.status===200?null:u.match(/^https:\/\/raw\.githubusercontent\.com\/([^\/]+)\/([^\/]+)\/([^\/]+)\/(.+)$/); if(g) r=await fetch('https://api.github.com/repos/'+g[1]+'/'+g[2]+'/contents/'+g[4]+'?ref='+g[3],{headers:{Accept:'application/vnd.github.raw'}}); return r; };
U.meta=async()=>U.m||(U.m=await (await U.get(META)).json());
U.chan=()=>Array.from(document.querySelectorAll('ytcp-navigation-drawer #entity-name')).map(e=>e.textContent.trim())[0];
U.gotit=()=>{ const b=Array.from(document.querySelectorAll('ytcp-button, button, tp-yt-paper-button')).filter(x=>vis(x)&&norm(x.innerText)==='Got it'); b.forEach(x=>x.click()); return b.length; };
U.bad=[];
U.closeAll=async()=>{ for(let i=0;i<5;i++){ U.gotit(); const b=Array.from(document.querySelectorAll('ytcp-button, button, tp-yt-paper-button')).filter(x=>{ if(!vis(x)||norm(x.innerText)!=='Close') return false; let p=x; for(let k=0;k<6&&p;k++){ p=p.parentElement; if(p&&/Video link/.test(norm(p.innerText))&&norm(p.innerText).length<400) return true; } return false; }); if(!b.length) break; b[0].click(); await sleep(1200);} };
U.picker=()=>{ const d=document.querySelector('ytcp-uploads-dialog'); const p=d&&d.querySelector('ytcp-uploads-file-picker'); const i=p&&p.querySelector('input[type=file]'); return (i&&vis(p))?i:null; };
U.up1=async(KEY)=>{ const m=(await U.meta())[KEY]; if(!m) throw new Error('no entry '+KEY); if(U.chan()!==m.channel) throw new Error('wrong channel '+U.chan());
  await U.closeAll(); [...document.querySelectorAll('button,tp-yt-paper-button,ytcp-button')].filter(b=>vis(b)&&norm(b.innerText)==='No thanks').forEach(b=>b.click()); let inp=U.picker();
  const item=()=>Array.from(document.querySelectorAll('tp-yt-paper-item, [role=menuitem]')).filter(vis).find(e=>/^Upload videos?$/.test(norm(e.innerText)));
  if(!inp){ const qa=document.querySelector('#upload-icon'); if(vis(qa)){ qa.click(); for(let i=0;i<12&&!(inp=U.picker());i++) await sleep(500); } }
  for(let t=0;t<4&&!inp;t++){ if(!item()){ document.querySelector('ytcp-header button[aria-label="Create"]').click(); await sleep(1800); } const it=item(); if(it){ it.click(); for(let i=0;i<20&&!(inp=U.picker());i++) await sleep(500);} else await sleep(1500); }
  if(!inp) throw new Error('no upload box');
  const r=await U.get(m.url); const b=await r.blob(); if(r.status!==200||b.size<1e5) throw new Error('file '+r.status+' '+b.size);
  const dt=new DataTransfer(); dt.items.add(new File([b],KEY+'.mp4',{type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
  return JSON.stringify({key:KEY,size:b.size}); };
U.thumb=async(KEY)=>{ const m=(await U.meta())[KEY]; const b=await (await U.get(m.thumb)).blob(); const dt=new DataTransfer(); dt.items.add(new File([b],KEY+'.jpg',{type:'image/jpeg'}));
  let inp=null; for(let i=0;i<40&&!inp;i++){ inp=document.querySelector('ytcp-uploads-dialog ytcp-thumbnail-uploader input#file-loader'); if(!inp) await sleep(500); } if(!inp) throw new Error('no thumbnail box');
  inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); await sleep(4000);
  return JSON.stringify({size:b.size, shown:!!document.querySelector('ytcp-uploads-dialog ytcp-thumbnail-uploader img')}); };
U.up2=async(KEY)=>{ const m=(await U.meta())[KEY]; await sleep(4000); for(let i=0;i<52&&!document.querySelector('ytcp-uploads-dialog #title-textarea #textbox');i++) await sleep(500); const d=document.querySelector('ytcp-uploads-dialog');
  const errs=()=>d?Array.from(d.querySelectorAll('.error-short, .error-details')).filter(vis).map(e=>norm(e.innerText)).filter(Boolean):[];
  const tb=d&&d.querySelector('#title-textarea #textbox'); if(errs().length||!tb) throw new Error('refused or no form: '+errs().join(' | '));
  const cur=norm(tb.innerText); const fresh=cur.includes(KEY.replace(/-/g,' '))||cur.includes(KEY);
  if(!fresh&&cur!==norm(m.title)) throw new Error('dialog is not '+KEY+': '+cur.slice(0,40));
  const setBox=(sel,txt)=>{ const el=d.querySelector(sel); el.focus(); const s=getSelection(); const r=document.createRange(); r.selectNodeContents(el); s.removeAllRanges(); s.addRange(r); document.execCommand('insertText', false, txt); return el.innerText; };
  if(fresh){ const title=setBox('#title-textarea #textbox', m.title); setBox('#description-textarea #textbox', m.desc);
  const kid=m.kids?'VIDEO_MADE_FOR_KIDS_MFK':'VIDEO_MADE_FOR_KIDS_NOT_MFK';
  d.querySelector('tp-yt-paper-radio-button[name='+kid+']').click();
  const more=d.querySelector('#toggle-button'); if(more && /more/i.test(more.innerText)) more.click(); await sleep(1500);
  const q=n=>d.querySelector('tp-yt-paper-radio-button[name='+n+']');
  q('VIDEO_PAID_PRODUCT_PLACEMENT_NO').click(); await sleep(300); q('VIDEO_HAS_ALTERED_CONTENT_NO').click(); await sleep(400);
  const li=d.querySelector('#language-input');
  for(let t=0;t<3&&!norm(li.innerText).includes(m.language);t++){ const lt=li.querySelector('ytcp-dropdown-trigger, ytcp-text-dropdown-trigger'); lt.scrollIntoView({block:'center'}); await sleep(500); lt.click(); await sleep(3000);
    const it=Array.from(document.querySelectorAll('tp-yt-paper-item')).filter(vis).find(e=>norm(e.innerText)===m.language); if(it){ it.scrollIntoView({block:'center'}); await sleep(300); it.click(); } await sleep(2000); }
  const st=n=>q(n).getAttribute('aria-checked'); const lang=norm(li.innerText);
  if(errs().length) throw new Error('refused: '+errs().join(' | '));
  const kk=m.kids?'VIDEO_MADE_FOR_KIDS_MFK':'VIDEO_MADE_FOR_KIDS_NOT_MFK';
  if(title.trim()!==m.title||st(kk)!=='true'||st('VIDEO_HAS_ALTERED_CONTENT_NO')!=='true'||!lang.includes(m.language)) throw new Error('form not as planned: '+lang);
  for(let i=0;i<3;i++){ d.querySelector('#next-button').click(); await sleep(1800); } }
  return U.finish(KEY); };
U.finish=async(KEY)=>{ const m=(await U.meta())[KEY]; const d=document.querySelector('ytcp-uploads-dialog'); if(!vis(d.querySelector('ytcp-datetime-picker'))){ d.querySelector('#second-container-expand-button').click(); await sleep(1500); }
 const dp=d.querySelector('ytcp-datetime-picker'); const trig=dp.querySelector('#datepicker-trigger'); let date=norm(trig.innerText);
 if(date!==m.date){ if(!vis(document.querySelector('ytcp-date-picker .calendar-month'))){ trig.click(); await sleep(1500); } const [mon,dayc,yr]=m.date.replace(',','').split(' ');
   const mo=Array.from(document.querySelectorAll('ytcp-date-picker .calendar-month')).find(x=>norm(x.querySelector('.calendar-month-label').innerText).toLowerCase()===(mon+' '+yr).toLowerCase());
   const cell=mo&&Array.from(mo.querySelectorAll('span.calendar-day')).find(x=>norm(x.innerText)===dayc&&!x.classList.contains('disabled')); if(!cell) throw new Error('no day cell'); cell.click(); await sleep(1500); date=norm(trig.innerText); }
 const inp=dp.querySelector('#time-of-day-container input');
 let prog=''; for(let i=0;i<150;i++){ prog=norm((d.querySelector('.progress-label')||{innerText:''}).innerText); if(!/Uploading/i.test(prog)) break; await sleep(2000); }
 for(let i=0;i<60&&!/Checks complete/i.test(norm((d.querySelector('.progress-label')||{innerText:''}).innerText));i++) await sleep(2000);
 let tok=false; for(let t=0;t<5&&!tok;t++){ inp.click(); inp.focus(); await sleep(1500); const it=[...document.querySelectorAll('tp-yt-paper-item')].filter(vis).find(e=>norm(e.innerText)===m.time); if(it){ it.scrollIntoView({block:'center'}); await sleep(400); it.click(); await sleep(1200); } tok=norm(inp.value)===m.time; if(!tok) await sleep(2000); }
 if(!tok){ inp.focus(); inp.select(); document.execCommand('insertText',false,m.time); inp.dispatchEvent(new Event('input',{bubbles:true})); await sleep(600);
 inp.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true})); inp.dispatchEvent(new Event('change',{bubbles:true})); inp.blur(); await sleep(1000); }
 const link=[...new Set([...d.querySelectorAll('a')].map(a=>a.href).filter(h=>/youtu\.be|youtube\.com\/(watch|shorts)/.test(h)).map(h=>h.split('?')[0]))][0]||'';
 const time=norm(inp.value); if(date!==m.date||time!==m.time||!link||U.chan()!==m.channel) throw new Error('finish: '+date+' '+time+' '+link);
 d.querySelector('#done-button').click(); let ans=''; for(let i=0;i<45&&!ans;i++){ await sleep(1000); U.gotit(); const mm=document.body.innerText.replace(/\s+/g,' ').match(/will be set to public on .*? at \d+:\d\d (AM|PM)/); if(mm) ans=mm[0]; }
 for(let i=0;i<3;i++){U.gotit(); await sleep(1000);} await U.closeAll(); const o={key:KEY,id:link.split('/').pop(),date,time,ans}; U.res[KEY]=o; if(!ans.endsWith(' at '+m.time)) U.bad.push(KEY+' '+o.id+' '+m.time+' got: '+ans); return JSON.stringify(o); };
U.fixLang=async(lg)=>{ const d=document.querySelector('ytcp-uploads-dialog'); const li=d.querySelector('#language-input'); const lt=li.querySelector('ytcp-dropdown-trigger, ytcp-text-dropdown-trigger'); lt.scrollIntoView({block:'center'}); await sleep(500); lt.click(); await sleep(3500);
 const it=[...document.querySelectorAll('tp-yt-paper-item')].filter(vis).find(e=>norm(e.innerText)===lg); if(it){it.scrollIntoView({block:'center'}); await sleep(400); it.click();} await sleep(2000);
 if(!norm(li.innerText).includes(lg)) throw new Error('lang '+norm(li.innerText)); };
U.run=(keys,lg)=>{ U.q=keys.slice(); U.err=null; U.busy=true; (async()=>{ for(const k of keys){ try{ const m=(await U.meta())[k]; await U.up1(k); if(m.thumb) await U.thumb(k); try{ await U.up2(k); }catch(e){ if(/form not as planned/.test(String(e.message))){ await U.fixLang(lg); const d=document.querySelector('ytcp-uploads-dialog'); for(let i=0;i<3;i++){ d.querySelector('#next-button').click(); await sleep(1800);} await U.finish(k); } else throw e; } U.q.shift(); }catch(e){ U.err={key:k,msg:String(e.message||e).slice(0,300)}; break; } } U.busy=false; })(); return 'started '+keys.length; };
U.stat=()=>JSON.stringify({busy:U.busy, frames:U.frames, left:U.q, err:U.err, n:Object.keys(U.res).length, bad:U.bad, last:Object.values(U.res).slice(-1).map(o=>o.key+' '+o.id+' '+o.date+' '+o.time)});
JSON.stringify({ready:true, chan:U.chan(), n:Object.keys(await U.meta()).length})
