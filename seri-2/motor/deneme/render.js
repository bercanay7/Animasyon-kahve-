// Odysseia üslup denemesi: node seri-2/motor/deneme/render.js <a|b> <çıktı.mp4>
// Ortam: SAYFA=kanca.html (v=F|B|G), SURE=15, WORKERS=3, MB=4, CRF=18. Sessiz (ses izi boş AAC, dil etiketi tur); 15 sn, 1920×1080, 30 fps, BT.709.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
function serve() { return new Promise(r => { const s = http.createServer((q, res) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res); }).listen(0, '127.0.0.1', () => r(s)); }); }
const FPS = +process.env.FPS || 30, OLCEK = process.env.OLCEK ? process.env.OLCEK + ',' : '', WORKERS = +process.env.WORKERS || 3, MB = +process.env.MB || 4, CRF = process.env.CRF || '18';
const X264 = ['-vf', OLCEK + 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', CRF, '-pix_fmt', 'yuv420p', '-r', String(FPS)];
const run = a => new Promise((r, j) => spawn('ffmpeg', a, { stdio: ['ignore', 'ignore', 'inherit'] }).on('close', c => c ? j(new Error('ffmpeg ' + c)) : r()));
(async () => {
  const v = process.argv[2] || 'a', out = path.resolve(process.argv[3] || `odysseia_deneme_${v}.mp4`);
  const tmp = out + '.parts'; fs.mkdirSync(tmp, { recursive: true });
  const srv = await serve(), url = `http://127.0.0.1:${srv.address().port}/deneme/${process.env.SAYFA || 'index.html'}?v=${v}`;
  const N = (+process.env.SURE || 15) * FPS, per = Math.ceil(N / WORKERS), t0 = Date.now();
  const work = async w => {
    const a = w * per, b = Math.min(N, a + per); if (a >= b) return null;
    const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: 1920, height: 1080 } });
    pg.on('pageerror', e => console.log('[hata]', e.message));
    await pg.goto(url); await pg.waitForFunction(() => window.READY, null, { timeout: 60000 });
    const seg = path.join(tmp, `p${w}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', ...X264, seg], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = a; i < b; i++) {
      const b64 = await pg.evaluate(({ t, mb }) => window.renderAt(t, mb).toDataURL('image/jpeg', .95).split(',')[1], { t: i / FPS, mb: MB });
      if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close(); return seg;
  };
  const segs = (await Promise.all([...Array(WORKERS).keys()].map(work))).filter(Boolean);
  fs.writeFileSync(path.join(tmp, 'list.txt'), segs.map(s => `file '${s}'`).join('\n'));
  await run(['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-metadata:s:a:0', 'language=tur', '-shortest', '-movflags', '+faststart', out]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`bitti: ${out} (${((Date.now() - t0) / 1000).toFixed(0)} sn)`); srv.close();
})();
