// node dune-mesihi/kapi/tools/klip_cek.js <çıktı.mp4> "v=klip" <süre sn> [fps] [kare_dizini] [her_n]
// ran/tools/klip_cek.js'ten uyarlandı: sunucu kökü depo kökü; 960×540 deneme klibi (ses yok); istenirse her n. kare PNG.
// mp4 depoya girmez (.gitignore *.mp4): çıktıyı scratchpad'e yaz.
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs'), { spawn } = require('child_process');
const ROOT = path.resolve(__dirname, '../../..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.woff2': 'font/woff2' };
(async () => {
  const [out, qs, dur, fpsA, kdir, herA] = process.argv.slice(2); const fps = +(fpsA || 30), N = Math.round(+dur * fps), her = +(herA || 0);
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/dune-mesihi/kapi/kapi.html?${qs}`); await p.waitForFunction(() => window.READY, null, { timeout: 90000 });
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-vf', 'scale=960:540:flags=lanczos', '-c:v', 'libx264', '-crf', '22', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out]);
  if (kdir) fs.mkdirSync(kdir, { recursive: true });
  const t0 = Date.now(); let ciz = 0, bir = 0;
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.render(t), i / fps);
    const o = await p.evaluate(() => window.OLC); ciz += o.cizim; bir += o.birlestir;
    const buf = Buffer.from(await p.evaluate(() => document.getElementById('c').toDataURL('image/png').split(',')[1]), 'base64');
    if (kdir && her && i % her === 0) fs.writeFileSync(path.join(kdir, `k${String(i).padStart(4, '0')}.png`), buf);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 90 === 0) console.log(i, '/', N, ((Date.now() - t0) / (i + 1)).toFixed(0), 'ms/kare');
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); srv.close();
  console.log('bitti', out, 'ortalama çizim', (ciz / N).toFixed(1), 'ms, birleştirme', (bir / N).toFixed(1), 'ms, toplam', ((Date.now() - t0) / N).toFixed(0), 'ms/kare');
})();
