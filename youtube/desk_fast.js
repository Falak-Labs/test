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
const META='https://raw.githubusercontent.com/Falak-Labs/test/uploads/SHEET.json';
const sleep=ms=>new Promise(r=>setTimeout(r,ms)); const norm=s=>(s||'').replace(/\s+/g,' ').trim(); const vis=e=>!!e&&e.getClientRects().length>0;
const U=window.__U={res:{}};
U.meta=async()=>U.m||(U.m=await (await fetch(META)).json());
U.chan=()=>Array.from(document.querySelectorAll('ytcp-navigation-drawer #entity-name')).map(e=>e.textContent.trim())[0];
U.gotit=()=>{ const b=Array.from(document.querySelectorAll('ytcp-button, button, tp-yt-paper-button')).filter(x=>vis(x)&&norm(x.innerText)==='Got it'); b.forEach(x=>x.click()); return b.length; };   // Dec 6: the "We're still checking your content" popup (it can reset the time to 12:00 AM and blocks the Create menu) is cleared here
U.bad=[];
U.closeAll=async()=>{ for(let i=0;i<5;i++){ U.gotit(); const b=Array.from(document.querySelectorAll('ytcp-button, button, tp-yt-paper-button')).filter(x=>{ if(!vis(x)||norm(x.innerText)!=='Close') return false; let p=x; for(let k=0;k<6&&p;k++){ p=p.parentElement; if(p&&/Video scheduled|Video published/.test(norm(p.innerText))&&norm(p.innerText).length<400) return true; } return false; }); if(!b.length) break; b[0].click(); await sleep(1200);} };   // Dec 7: the "Video scheduled" box sits inside the upload dialog and stays open until closed; an open box blocks the next upload
U.picker=()=>{ const d=document.querySelector('ytcp-uploads-dialog'); const p=d&&d.querySelector('ytcp-uploads-file-picker'); const i=p&&p.querySelector('input[type=file]'); return (i&&vis(p))?i:null; };
U.up1=async(KEY)=>{ const m=(await U.meta())[KEY]; if(!m) throw new Error('no entry '+KEY); if(U.chan()!==m.channel) throw new Error('wrong channel '+U.chan());
  await U.closeAll(); let inp=U.picker();
  const item=()=>Array.from(document.querySelectorAll('tp-yt-paper-item, [role=menuitem]')).filter(vis).find(e=>/^Upload videos?$/.test(norm(e.innerText)));
  for(let t=0;t<4&&!inp;t++){ if(!item()){ document.querySelector('ytcp-header button[aria-label="Create"]').click(); await sleep(1800); } const it=item(); if(it){ it.click(); for(let i=0;i<20&&!(inp=U.picker());i++) await sleep(500);} else await sleep(1500); }   // never click Create while its menu is open: that closes it
  if(!inp) throw new Error('no upload box');
  const r=await fetch(m.url); const b=await r.blob(); if(r.status!==200||b.size<1e6) throw new Error('file '+r.status+' '+b.size);
  const dt=new DataTransfer(); dt.items.add(new File([b],KEY+'.mp4',{type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
  return JSON.stringify({key:KEY,size:b.size}); };
U.thumb=async(KEY)=>{ const m=(await U.meta())[KEY]; const b=await (await fetch(m.thumb)).blob(); const dt=new DataTransfer(); dt.items.add(new File([b],KEY+'.jpg',{type:'image/jpeg'}));
  let inp=null; for(let i=0;i<40&&!inp;i++){ inp=document.querySelector('ytcp-uploads-dialog ytcp-thumbnail-uploader input#file-loader'); if(!inp) await sleep(500); } if(!inp) throw new Error('no thumbnail box');
  inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); await sleep(4000);
  return JSON.stringify({size:b.size, shown:!!document.querySelector('ytcp-uploads-dialog ytcp-thumbnail-uploader img')}); };
U.up2=async(KEY)=>{ const m=(await U.meta())[KEY]; await sleep(4000); const d=document.querySelector('ytcp-uploads-dialog');
  const errs=()=>d?Array.from(d.querySelectorAll('.error-short, .error-details')).filter(vis).map(e=>norm(e.innerText)).filter(Boolean):[];
  const tb=d&&d.querySelector('#title-textarea #textbox'); if(errs().length||!tb) throw new Error('refused or no form: '+errs().join(' | '));
  const cur=norm(tb.innerText); const fresh=cur.includes(KEY.replace(/-/g,' '))||cur.includes(KEY);   // Studio titles a new upload after its file name, dashes as spaces
  if(!fresh&&cur!==norm(m.title)) throw new Error('dialog is not '+KEY+': '+cur.slice(0,40));   // already titled = a second try of up2 on the same dialog: the form is not filled again
  const setBox=(sel,txt)=>{ const el=d.querySelector(sel); el.focus(); const s=getSelection(); const r=document.createRange(); r.selectNodeContents(el); s.removeAllRanges(); s.addRange(r); document.execCommand('insertText', false, txt); return el.innerText; };
  if(fresh){ const title=setBox('#title-textarea #textbox', m.title); setBox('#description-textarea #textbox', m.desc);
  d.querySelector('tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]').click();
  const more=d.querySelector('#toggle-button'); if(more && /more/i.test(more.innerText)) more.click(); await sleep(1500);
  const q=n=>d.querySelector('tp-yt-paper-radio-button[name='+n+']');
  q('VIDEO_PAID_PRODUCT_PLACEMENT_NO').click(); await sleep(300); q('VIDEO_HAS_ALTERED_CONTENT_NO').click(); await sleep(400);
  const li=d.querySelector('#language-input');   // 239 languages: the list needs about 3 s to draw (Nov 29: "Video language Select" after 1.5 s), so wait and try twice
  for(let t=0;t<3&&!norm(li.innerText).includes(m.language);t++){ const lt=li.querySelector('ytcp-dropdown-trigger, ytcp-text-dropdown-trigger'); lt.scrollIntoView({block:'center'}); await sleep(500); lt.click(); await sleep(3000);
    const it=Array.from(document.querySelectorAll('tp-yt-paper-item')).filter(vis).find(e=>norm(e.innerText)===m.language); if(it){ it.scrollIntoView({block:'center'}); await sleep(300); it.click(); } await sleep(2000); }
  const st=n=>q(n).getAttribute('aria-checked'); const lang=norm(li.innerText);
  if(errs().length) throw new Error('refused: '+errs().join(' | '));
  if(title.trim()!==m.title||st('VIDEO_MADE_FOR_KIDS_NOT_MFK')!=='true'||st('VIDEO_HAS_ALTERED_CONTENT_NO')!=='true'||!lang.includes(m.language)) throw new Error('form not as planned: '+lang);
  for(let i=0;i<3;i++){ d.querySelector('#next-button').click(); await sleep(1800); } }
  if(!vis(d.querySelector('ytcp-datetime-picker'))){ d.querySelector('#second-container-expand-button').click(); await sleep(1500); }
  const dp=d.querySelector('ytcp-datetime-picker'); const trig=dp.querySelector('#datepicker-trigger'); let date=norm(trig.innerText);
  if(date!==m.date){ if(!vis(document.querySelector('ytcp-date-picker .calendar-month'))){ trig.click(); await sleep(1500); }   // another day than the picker's own (catch-up uploads): click the day in the calendar (typing the date does not take)
    const [mon,dayc,yr]=m.date.replace(',','').split(' ');
    const mo=Array.from(document.querySelectorAll('ytcp-date-picker .calendar-month')).find(x=>norm(x.querySelector('.calendar-month-label').innerText).toLowerCase()===(mon+' '+yr).toLowerCase());
    const cell=mo&&Array.from(mo.querySelectorAll('span.calendar-day')).find(x=>norm(x.innerText)===dayc&&!x.classList.contains('disabled'));
    if(!cell) throw new Error('no day cell for '+m.date);
    cell.click(); await sleep(1500); date=norm(trig.innerText); }
  if(date!==m.date||U.chan()!==m.channel) throw new Error('date or channel: '+date);
  const inp=dp.querySelector('#time-of-day-container input'); inp.focus(); inp.select(); document.execCommand('insertText', false, m.time); inp.dispatchEvent(new Event('input',{bubbles:true})); await sleep(600);
  inp.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true})); inp.dispatchEvent(new KeyboardEvent('keyup',{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true}));
  inp.dispatchEvent(new Event('change',{bubbles:true})); inp.blur(); await sleep(1000); const time=norm(inp.value);
  let prog=''; for(let i=0;i<150;i++){ prog=norm((d.querySelector('.progress-label')||{innerText:''}).innerText); if(!/Uploading/i.test(prog)) break; await sleep(2000); }   // wait for the file itself (up to 5 minutes): a video scheduled while its file still uploads is lost when the page is left
  if(/Uploading/i.test(prog)) throw new Error('still uploading after 5 minutes: '+prog);
  const link=[...new Set(Array.from(d.querySelectorAll('a')).map(a=>a.href).filter(h=>/youtu\.be|youtube\.com\/(watch|shorts)/.test(h)).map(h=>h.split('?')[0]))][0]||'';
  const btn=d.querySelector('#done-button'); if(time!==m.time||norm(btn.innerText)!=='Schedule'||!link) throw new Error('time/button/link: '+time+' '+norm(btn.innerText)+' '+link);
  btn.click(); let ans='';
  for(let i=0;i<25&&!ans;i++){ await sleep(1000); U.gotit(); const t=Array.from(document.querySelectorAll('ytcp-dialog, ytcp-video-share-dialog')).filter(vis).map(e=>norm(e.innerText)).join(' || '); const mm=t.match(/will be set to public on .*? (AM|PM)/); if(mm) ans=mm[0]; }
  for(let i=0;i<6;i++){ U.gotit(); await sleep(1000); }
  await U.closeAll(); const o={key:KEY,id:link.split('/').pop(),date,time,ans}; U.res[KEY]=o; if(!ans.endsWith(' at '+m.time)) U.bad.push(KEY+' '+o.id+' '+m.time+' got: '+ans); return JSON.stringify(o); };   // bad = confirmation text without the planned time: check /video/<id>/edit
// A queue that runs in the page while the chat only looks in now and then (a browser_batch stops answering after about 3 minutes, the page goes on):
//   window.__U.run(['key1','key2', ...])   then every minute or two   window.__U.stat()   until busy is false; err names the video that stopped it.
U.run=(keys)=>{ U.q=keys.slice(); U.err=null; U.busy=true; (async()=>{ for(const k of keys){ try{ const m=(await U.meta())[k]; await U.up1(k); if(m.thumb) await U.thumb(k); await U.up2(k); U.q.shift(); }catch(e){ U.err={key:k,msg:String(e.message||e).slice(0,300)}; break; } } U.busy=false; })(); return 'started '+keys.length; };
U.stat=()=>JSON.stringify({busy:U.busy, left:U.q, err:U.err, n:Object.keys(U.res).length, bad:U.bad, last:Object.values(U.res).slice(-1).map(o=>o.key+' '+o.id+' '+o.date+' '+o.time)});
JSON.stringify({ready:true, chan:U.chan(), n:Object.keys(await U.meta()).length})
