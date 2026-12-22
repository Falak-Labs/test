// The Dark Told Me: YouTube Studio upload queue (paste into javascript_tool on a Studio page of the right channel).
// Written and used Nov 29 2026 for the Arabic backlog (28 uploads). It runs inside the page, one video after another,
// so the chat only has to start it and read window._q / window._res now and then.
//
// How to use (one browser tab = one queue; three tabs side by side worked):
//   1. Switch Studio to the channel (Account > Switch account > the item with the handle). Check #entity-name.
//   2. Open https://studio.youtube.com/channel/<CHANNEL ID>/videos/upload in a new tab, wait 6 s.
//   3. Paste this file's code, then call:
//        window.RUNQ([ {k, v, t, d, th?, lk?, ll?}, ... ], {chan:'The Dark Told Me AR', lang:'Arabic'});
//      k  = short key, v = file name on the Higgsfield CDN (<uuid>.mp4), t = title, d = description,
//      th = thumbnail file on the CDN (long videos only), lk = key of the long video uploaded earlier in the SAME
//      queue (its link replaces {LONG} in d), ll = the long video's link when it was uploaded somewhere else.
//   4. Poll (calls under 40 s):  JSON.stringify({q:window._q, r:window._res}).replace(/\?[^\s"]*/g,'')
//      A result has link, ok:true when published, or error. The queue stops at the first error.
//   5. More videos in the same tab: window._items.push({...}) while the queue runs, or after window._q.done call
//      window.RUNQ([...], opt) again.
//
// THE TAB MUST BE IN FRONT at the start of every video. Chrome stops drawing a tab that is not the selected one, and
// then the Create menu and the language list never open (Nov 29: "no Upload videos item", language "not found").
// Running javascript_tool on a tab selects it. So the queue waits (window._q.wait === 'front') until its tab is
// selected, and window._q.ui is true from the Create click until the language is set (about 25 s). Poll like this and
// the tab stays in front for exactly that time:
//   for(let i=0;i<40;i++){const q=window._q||{};if(q.done||q.error||!q.ui)break;await new Promise(r=>setTimeout(r,1000))}
// Upload, checks and publishing go on in a tab that is not in front, so several tabs can run side by side if each
// one is polled in turn. Do not work in another tab (Higgsfield pictures) while window._q.ui is true.
//
// What it does per video: Create > Upload videos, fetch the file from the CDN into the file box, title, description,
// thumbnail, "not made for kids", altered content = YES, language, Next x3, PUBLIC, then waits for the upload and for
// YouTube's checks. The label under the video reads "Upload complete ... Processing will begin shortly", then
// "Checking 51% ... 3 minutes left", then "Checks complete. No issues found." (a Short about 2 minutes, a 4-minute
// video 4 to 10 minutes, longer when several upload at once). It clicks Done when the checks are complete, or after
// opt.wait loops of 8 s (default 45, about 6 minutes; the Nov 29 backlog ran with a short wait). Done during the checks
// answers "We're still checking your content": it clicks "Got it", never "Publish anyway". Seen Nov 29: after one or
// more "Got it" a later Done did publish while the label still read "Checking 27%", so a short wait can mean
// publishing before the checks end; look at the Restrictions column afterwards. It stops when the checks report a
// claim or issue, when the channel name is not opt.chan, or when YouTube says "Daily upload limit".
// After "published" it closes the "Video published" box (never "Promote"); if that box stays open the next Create
// click finds no menu ("no Upload videos item"), which is why the box is closed again before each upload.
// Leaving the page while a queue runs is blocked by a "Leave site?" box: wait for done first.
window.RUNQ=async(items,opt)=>{window._items=items;const CH=opt.chan,LG=opt.lang;const R=window._res=window._res||{};const Q=window._q={i:0,n:items.length,cur:'',step:'',done:false,ui:false,wait:''};
const sl=ms=>new Promise(r=>setTimeout(r,ms));const vis=e=>!!(e&&(e.offsetWidth||e.offsetHeight||e.getClientRects().length));
const ch=()=>([...document.querySelectorAll('ytcp-navigation-drawer #entity-name')].map(e=>e.textContent.trim())[0]||'');
const C='https://d2ol7oe51mr4n9.cloudfront.net/user_3JVoPmIx9s2blaONPVU7QOaTPpM/';
const fg=async()=>{while(document.visibilityState!=='visible'){Q.wait='front';await sl(500)}Q.wait=''};
const one=async o=>{const S=R[o.k]={};const st=s=>{Q.step=s};
 if(ch()!==CH)throw 'wrong channel '+ch();
 st('open');Q.ui=true;await fg();let inp=[...document.querySelectorAll('ytcp-uploads-file-picker input[type=file]')].find(e=>vis(e.closest('ytcp-uploads-file-picker')));
 if(!inp){const up=()=>[...document.querySelectorAll('tp-yt-paper-item')].find(e=>vis(e)&&/^Upload videos$/i.test(e.innerText.trim()));let it=up();
  for(let t=0;t<3&&!it;t++){for(let k=0;k<10;k++){const s0=[...document.querySelectorAll('ytcp-video-share-dialog')].find(vis);if(!s0)break;const cb=s0.querySelector('#close-button');if(cb)cb.click();await sl(1000)}
   const cr=[...document.querySelectorAll('ytcp-button')].find(e=>vis(e)&&/^Create$/i.test((e.innerText||'').trim()));if(!cr)throw 'no Create';cr.click();
   for(let j=0;j<8&&!it;j++){await sl(500);it=up()}
   if(!it){document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',keyCode:27,bubbles:true}));await sl(1500);it=up()}}
  if(!it)throw 'no Upload videos item';it.click();
  for(let i=0;i<25;i++){await sl(700);inp=[...document.querySelectorAll('ytcp-uploads-file-picker input[type=file]')].find(e=>vis(e.closest('ytcp-uploads-file-picker')));if(inp)break}}
 if(!inp)throw 'no upload box';
 st('fetch');const r=await fetch(C+o.v);const b=await r.blob();S.size=b.size;if(r.status!==200||b.size<200000)throw 'fetch failed '+r.status;
 const dt=new DataTransfer();dt.items.add(new File([b],o.k+'.mp4',{type:'video/mp4'}));inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));st('loaded');
 let d;for(let i=0;i<90;i++){await sl(1000);if(/Daily upload limit/i.test(document.body.innerText))throw 'daily limit';d=document.querySelector('ytcp-uploads-dialog');if(d&&vis(d.querySelector('#title-textarea #textbox')))break}
 await sl(2500);
 const prev=window._prevLink||'';let link='';for(let i=0;i<40;i++){const lk=[...d.querySelectorAll('a')].map(a=>a.href||'').filter(h=>/youtu\.be\/|\/shorts\//.test(h)).map(h=>h.split('?')[0]);link=lk[0]||'';if(link&&link!==prev)break;await sl(1000)}
 if(!link||link===prev)throw 'no new link';S.link=link;window._prevLink=link;
 const set=async(sel,text)=>{const el=d.querySelector(sel);el.focus();const rg=document.createRange();rg.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(rg);document.execCommand('insertText',false,text);await sl(500)};
 let desc=o.d;if(o.lk||o.ll){const L=(R[o.lk]||{}).link||o.ll;if(!L)throw 'no long link';desc=desc.replace('{LONG}',L)}
 st('title');await set('#title-textarea #textbox',o.t);st('desc');await set('#description-textarea #textbox',desc);
 if(o.th){st('thumb');const tb=await(await fetch(C+o.th)).blob();const d2=new DataTransfer();d2.items.add(new File([tb],'thumb.jpg',{type:'image/jpeg'}));const ti=d.querySelector('ytcp-thumbnail-uploader input#file-loader')||d.querySelector('input#file-loader');if(ti){ti.files=d2.files;ti.dispatchEvent(new Event('change',{bubbles:true}));await sl(4000);S.thumb=tb.size}else S.thumb='no input'}
 const ck=n=>{const e=d.querySelector('tp-yt-paper-radio-button[name='+n+']');if(e){e.click();return true}return false};
 const rd=n=>{const e=d.querySelector('tp-yt-paper-radio-button[name='+n+']');return e?e.getAttribute('aria-checked'):'none'};
 st('radios');ck('VIDEO_MADE_FOR_KIDS_NOT_MFK');await sl(600);
 if(!d.querySelector('tp-yt-paper-radio-button[name=VIDEO_HAS_ALTERED_CONTENT_YES]')){const tg=d.querySelector('#toggle-button');if(tg){tg.click();await sl(1800)}}
 ck('VIDEO_PAID_PRODUCT_PLACEMENT_NO');ck('VIDEO_HAS_ALTERED_CONTENT_YES');await sl(600);
 st('lang');const lt=d.querySelector('#language-input ytcp-dropdown-trigger');if(lt){await fg();lt.click();let it2;for(let j=0;j<16&&!it2;j++){await sl(500);it2=[...document.querySelectorAll('tp-yt-paper-item')].filter(vis).find(e=>e.innerText.trim()===LG)}if(it2){it2.click();S.lang=LG}else{S.lang='not found';document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',keyCode:27,bubbles:true}))}await sl(800)}else S.lang='no dropdown';
 Q.ui=false;
 S.kids=rd('VIDEO_MADE_FOR_KIDS_NOT_MFK');S.alt=rd('VIDEO_HAS_ALTERED_CONTENT_YES');S.title=d.querySelector('#title-textarea #textbox').innerText.trim().slice(0,40);
 if(S.kids!=='true'||S.alt!=='true')throw 'radios not set';
 st('next');for(let i=0;i<3;i++){const n=d.querySelector('#next-button');if(n)n.click();await sl(2300)}
 if(ch()!==CH)throw 'wrong channel before publish '+ch();
 st('public');ck('PUBLIC');await sl(1200);if(rd('PUBLIC')!=='true')throw 'PUBLIC not selected';
 st('uploading');for(let i=0;i<1500;i++){const p=(d.querySelector('.progress-label')||{}).textContent||'';S.prog=p.trim().slice(0,60);if(p&&!/Uploading/i.test(p))break;await sl(1000)}
 const conf=()=>[...document.querySelectorAll('ytcp-dialog#confirmation-dialog, ytcp-confirmation-dialog')].find(e=>vis(e)&&/still checking/i.test(e.innerText));
 const got=c=>{const x=[...c.querySelectorAll('ytcp-button, button')].find(e=>/^got it$/i.test((e.innerText||'').trim()));if(x)x.click()};
 st('checks');
 const WAIT=opt.wait===undefined?45:opt.wait;
 for(let i=0;i<240;i++){const p=((d.querySelector('.progress-label')||{}).textContent||'').trim();S.prog=p.slice(0,60);
  if(/claim|issues? found|restrict/i.test(p)&&!/No issues found/i.test(p))throw 'checks: '+p;
  if((/complete/i.test(p)&&!/Upload complete/i.test(p))||i>=WAIT){d.querySelector('#done-button').click();await sl(5000);const c=conf();if(c){got(c);await sl(1500)}else{const sh=[...document.querySelectorAll('ytcp-video-share-dialog')].find(vis);const open=vis(document.querySelector('ytcp-uploads-dialog #done-button'));if(sh||!open){S.share=sh?'published':'closed';for(let k=0;k<10;k++){const s2=[...document.querySelectorAll('ytcp-video-share-dialog')].find(vis);if(!s2)break;const cb=s2.querySelector('#close-button');if(cb)cb.click();await sl(1000)}S.ok=true;return}}}
  await sl(8000)}
 throw 'timeout waiting for checks'};
for(let i=0;i<items.length;i++){Q.i=i;Q.cur=items[i].k;try{await one(items[i])}catch(e){(R[items[i].k]=R[items[i].k]||{}).error=String(e);Q.error=items[i].k+': '+String(e);break}await sl(3000)}
Q.ui=false;Q.done=true};

// A video left as a draft ("Saved as private") because a queue stopped during the checks: open its upload dialog
// again (Content > the draft's "Edit draft"), go to Visibility, choose Public, and run the same Done / "Got it" loop.
