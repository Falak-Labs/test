// node run.js <slug> <en|ar> stills|video <outdir>   (called by make.py)
const {chromium} = require(require.resolve('playwright', {paths:[__dirname, '/opt/node22/lib/node_modules', '/opt/node-tools/node_modules']}));
const fs = require('fs'), http = require('http'), path = require('path'), cp = require('child_process'), os = require('os');
const D = __dirname, [slug, lang, mode, OUT] = process.argv.slice(2);
const ASSETS = process.env.ASSETS || '/mnt/project-files/growth/funny3d';
const types = {'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.ttf':'font/ttf','.glb':'model/gltf-binary'};
const srv = http.createServer((q,s) => { const u = path.normalize(decodeURIComponent(q.url.split('?')[0]));
  const f = u.startsWith('/fonts/') ? path.join(D, '..', u) : u.startsWith('/assets/') ? path.join(ASSETS, u.slice(8)) : path.join(D, u);
  fs.readFile(f, (e,d) => { if(e){ s.writeHead(404); return s.end(); } s.setHeader('content-type', types[path.extname(f)] || 'application/octet-stream'); s.end(d); }); });
srv.listen(0, '127.0.0.1', async () => {
  const fail = e => { console.log('ERR', e.message || e); process.exit(1); };
  const open = async () => { const b = await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}); const p = await b.newPage();
    p.on('pageerror', fail);
    // nothing outside this machine is ever requested
    await p.route('**/*', r => r.request().url().startsWith('http://127.0.0.1') ? r.continue() : r.abort());
    await p.goto(`http://127.0.0.1:${srv.address().port}/page.html?video=${slug}&lang=${lang}`); await p.waitForFunction('window.ready', null, {timeout:180000}); return [b,p]; };
  const jpg = async (p,n) => Buffer.from((await p.evaluate(n => window.frame(n), n)).split(',')[1], 'base64');
  const base = `${OUT}/${slug}-${lang}`;
  const [b0,p0] = await open(); const info = await p0.evaluate(() => window.info()); fs.writeFileSync(`${base}.json`, JSON.stringify(info));
  if(mode === 'stills'){ const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'stills-')); let i = 0;
    for(const t of info.mids) fs.writeFileSync(`${tmp}/s${String(i++).padStart(2,'0')}.jpg`, await jpg(p0, Math.round(t*30)));
    cp.execFileSync('ffmpeg', ['-v','error','-y','-framerate','1','-i',`${tmp}/s%02d.jpg`,'-vf',`scale=270:-1,tile=6x${Math.ceil(i/6)}`,'-frames:v','1','-q:v','4',`${base}-shots.jpg`]); await b0.close(); }
  else { await b0.close(); const K = Math.min(4, os.cpus().length), N = info.frames;
    await Promise.all([...Array(K).keys()].map(async k => { const [b,p] = await open(), a = Math.floor(N*k/K), z = Math.floor(N*(k+1)/K);
      const ff = cp.spawn('ffmpeg', ['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','20','-preset','fast', ...(slug.startsWith('long-') ? ['-maxrate','1900k','-bufsize','4M'] : []),'-pix_fmt','yuv420p', `${base}-part${k}.mp4`], {stdio:['pipe','inherit','inherit']});
      for(let n=a;n<z;n++) if(!ff.stdin.write(await jpg(p,n))) await new Promise(r => ff.stdin.once('drain', r));
      ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); }));
    fs.writeFileSync(`${base}.txt`, [...Array(K).keys()].map(k => `file '${slug}-${lang}-part${k}.mp4'`).join('\n'));
    cp.execFileSync('ffmpeg', ['-v','error','-y','-f','concat','-safe','0','-i',`${base}.txt`,'-c','copy',`${base}-silent.mp4`]); }
  srv.close(); });
