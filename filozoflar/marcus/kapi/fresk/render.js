// Marcus kapı klibi (ya da herhangi bir aralık): node render.js <çıktı.mp4>
// Ortam: WORKERS=3, MB=4 (hareket bulanıklığı alt kare), CRF=18, ARALIK='t0-t1' (film saniyesi; yoksa sayfadaki KLIP: 'yaşında'dan 15 sn)
// Ses: ../../vo/vo.wav varsa aynı aralık (AAC 192k, dil tur); yoksa (seslendirme henüz yok) sessiz klip, ses izi yok.
// Her işçi ardışık bir kare aralığını kendi parçasına kodlar; parçalar sonda kayıpsız birleştirilir.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const VO = path.join(ROOT, 'vo', 'vo.wav');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.png': 'image/png' };
function serve() { return new Promise(r => { const s = http.createServer((q, res) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res); }).listen(0, '127.0.0.1', () => r(s)); }); }
const FPS = 30, WORKERS = +process.env.WORKERS || 3, MB = +process.env.MB || 4, CRF = process.env.CRF || '18';
const X264 = ['-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', CRF, '-pix_fmt', 'yuv420p', '-r', String(FPS)];
const run = args => new Promise((r, j) => spawn('ffmpeg', args, { stdio: ['ignore', 'ignore', 'inherit'] }).on('close', c => c ? j(new Error('ffmpeg ' + c)) : r()));
(async () => {
  const out = path.resolve(process.argv[2] || 'kapi_D.mp4');
  const tmp = out + '.parts'; fs.mkdirSync(tmp, { recursive: true });
  const srv = await serve(), port = srv.address().port;
  const url = `http://127.0.0.1:${port}/kapi/fresk/index.html?render=1`;
  let T0, T1;
  if (process.env.ARALIK) [T0, T1] = process.env.ARALIK.split('-').map(Number);
  else { const b = await chromium.launch(), p = await b.newPage(); await p.goto(url); await p.waitForFunction(() => window.READY, null, { timeout: 60000 }); [T0, T1] = await p.evaluate(() => window.KLIP); await b.close(); }
  const F0 = Math.round(T0 * FPS), N = Math.round((T1 - T0) * FPS);
  console.log(`aralık ${T0.toFixed(3)}–${T1.toFixed(3)} sn, ${N} kare`);
  const t0 = Date.now(); let done = 0;
  const per = Math.ceil(N / WORKERS);
  const work = async w => {
    const a = w * per, b = Math.min(N, a + per); if (a >= b) return null;
    const browser = await chromium.launch();
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    page.on('pageerror', e => console.log('[hata]', e.message));
    await page.goto(url); await page.waitForFunction(() => window.READY, null, { timeout: 60000 });
    const seg = path.join(tmp, `p${String(w).padStart(2, '0')}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', ...X264, seg], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = a; i < b; i++) {
      const b64 = await page.evaluate(({ t, mb }) => window.renderAt(t, mb).toDataURL('image/jpeg', .96).split(',')[1], { t: (F0 + i) / FPS, mb: MB });
      if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (++done % 60 === 0) console.log(`${done}/${N} kare, ${((Date.now() - t0) / done / 1000 * WORKERS).toFixed(2)} sn/kare/işçi`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    await browser.close();
    return seg;
  };
  const segs = (await Promise.all([...Array(WORKERS).keys()].map(work))).filter(Boolean);
  fs.writeFileSync(path.join(tmp, 'list.txt'), segs.map(s => `file '${s}'`).join('\n'));
  const vid = path.join(tmp, 'v.mp4');
  await run(['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), '-c', 'copy', vid]);
  const d = N / FPS;
  if (fs.existsSync(VO)) await run(['-y', '-loglevel', 'error', '-i', vid, '-ss', String(F0 / FPS), '-t', String(d), '-i', VO, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-af', `afade=t=in:d=0.25,afade=t=out:st=${(d - .3).toFixed(3)}:d=0.3`, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-movflags', '+faststart', '-shortest', out]);
  else await run(['-y', '-loglevel', 'error', '-i', vid, '-c:v', 'copy', '-movflags', '+faststart', out]);
  for (const s of segs) fs.unlinkSync(s); fs.unlinkSync(vid); fs.unlinkSync(path.join(tmp, 'list.txt')); fs.rmdirSync(tmp);
  const sec = (Date.now() - t0) / 1000;
  console.log(`bitti: ${out}  ${sec.toFixed(0)} sn toplam, ${(sec / N * WORKERS).toFixed(2)} sn/kare/işçi (MB=${MB}, ${WORKERS} işçi)`);
  srv.close();
})();
