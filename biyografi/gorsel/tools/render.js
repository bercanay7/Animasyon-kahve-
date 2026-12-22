// Render: node /mutlak/yol/biyografi/gorsel/tools/render.js <sayfa (depo köküne göre)> <çıktı.mp4> [ses.wav]
// olumsuzluk/render.js'ten uyarlandı (kopya): yerel http sunucusu, işçiler arası parça, 1920×1080 30 fps, H.264 CRF 18 + AAC, BT.709 etiketleri, ses dili 'tur'.
// Ortam: WORKERS=4, CHUNK=6 (sn), CRF=18, PARTS=<parça klasörü> (varsayılan: /tmp/biyo_parts/<sayfa adı>; iş bitince SİLİNİR, KEEP=1 ile kalır), ONLY=0,3
const { chromium } = require('playwright');
const { spawn, fork } = require('child_process');
const path = require('path'), fs = require('fs');
const { serve } = require('./sunucu');
const FPS = +(process.env.FPS || 30);
const X264 = ['-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', process.env.PRESET || 'medium', '-crf', process.env.CRF || '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', String(2 * +(process.env.FPS || 30))];
const ffwait = p => new Promise((res, rej) => p.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
const PAGE = process.argv[2];
async function worker() {
  const srv = await serve(); const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  page.on('pageerror', e => console.log('[err]', e.message));
  await page.goto(`http://127.0.0.1:${srv.address().port}/${PAGE}${PAGE.includes('?') ? '&' : '?'}render=1`);
  await page.waitForFunction(() => window.READY, null, { timeout: 120000 });
  process.on('message', async job => {
    if (job.quit) { await browser.close(); srv.close(); process.exit(0); }
    const tmp = job.out + '.tmp.mp4';
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', ...X264, '-r', String(FPS), tmp], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = job.a; i < job.b; i++) {
      const b64 = await page.evaluate(t => window.renderAt(t).toDataURL('image/jpeg', .95).split(',')[1], i / FPS);
      if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if ((i - job.a) % 15 === 0) process.send({ prog: job.k, done: i - job.a });
    }
    ff.stdin.end(); await ffwait(ff); fs.renameSync(tmp, job.out); process.send({ fin: job.k });
  });
  process.send({ ready: true });
}
async function master() {
  const out = path.resolve(process.argv[3]), ses = process.argv[4] ? path.resolve(process.argv[4]) : null;
  // süre sayfadan
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(`http://127.0.0.1:${srv.address().port}/${PAGE}${PAGE.includes('?') ? '&' : '?'}render=1`); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const DUR = await p.evaluate(() => window.DUR); await b.close(); srv.close();
  const total = Math.round(DUR * FPS), CH = Math.round((+process.env.CHUNK || 6) * FPS);
  const dir = process.env.PARTS || path.join('/tmp/biyo_parts', PAGE.replace(/[^\w]+/g, '_'));
  fs.mkdirSync(dir, { recursive: true });
  const chunks = []; for (let a = 0, k = 0; a < total; a += CH, k++) chunks.push({ k, a, b: Math.min(total, a + CH), out: path.join(dir, `c${String(k).padStart(3, '0')}.mp4`) });
  const only = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
  const todo = chunks.filter(c => only ? only.includes(c.k) : true);
  const nW = Math.min(+(process.env.WORKERS || 4), todo.length), t0 = Date.now(), prog = {}; let done = 0; const need = todo.reduce((s, c) => s + c.b - c.a, 0);
  await Promise.all(Array.from({ length: nW }, () => new Promise((res, rej) => {
    const w = fork(__filename, [PAGE, '--worker']);
    const next = () => { const j = todo.shift(); w.send(j || { quit: true }); };
    w.on('message', m => { if (m.ready) next(); if (m.prog !== undefined) prog[m.prog] = m.done; if (m.fin !== undefined) { done += chunks[m.fin].b - chunks[m.fin].a; delete prog[m.fin]; next(); }
      const d = done + Object.values(prog).reduce((s, v) => s + v, 0), el = (Date.now() - t0) / 1000; process.stdout.write(`\r${d}/${need} kare ${el.toFixed(0)} sn (${(el / Math.max(d, 1) * 1000).toFixed(0)} ms/kare/4 işçi)   `); });
    w.on('exit', c => c === 0 ? res() : rej(new Error('işçi çıktı: ' + c)));
  })));
  const list = path.join(dir, 'list.txt'); fs.writeFileSync(list, chunks.map(c => `file '${c.out}'`).join('\n'));
  const audio = ses && fs.existsSync(ses) ? ['-i', ses, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-metadata:s:a:0', 'language=tur'] : [];
  await ffwait(spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, ...audio, '-c:v', 'copy', '-movflags', '+faststart', '-shortest', out], { stdio: ['ignore', 'ignore', 'inherit'] }));
  const sure = (Date.now() - t0) / 1000;
  console.log(`\nHazır: ${out} (${(fs.statSync(out).size / 1e6).toFixed(1)} MB, ${(sure / 60).toFixed(1)} dk, ${(sure * 4 / total * 1000).toFixed(0)} ms/kare tek işçi eşdeğeri)`);
  if (!process.env.KEEP) fs.rmSync(dir, { recursive: true, force: true });
}
if (process.argv[3] === '--worker') worker().catch(e => { console.error(e); process.exit(1); });
else master().catch(e => { console.error(e); process.exit(1); });
