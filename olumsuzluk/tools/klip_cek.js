// node tools/klip_cek.js <v> <süre sn> <çıktı klasörü> — tek sayfada 15 kare/sn kare üretir (film.js görüntüyü 15 kare/sn günceller)
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs');
const ROOT = path.resolve(__dirname, '..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.woff2': 'font/woff2' };
(async () => {
  const [v, dur, out] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/deneme.html?render=1&v=${v}`); await p.waitForFunction(() => window.READY, null, { timeout: 60000 });
  const n = Math.round(+dur * 15), t0 = Date.now();
  for (let i = 0; i < n; i++) { const d = await p.evaluate(t => renderFrame(t).toDataURL('image/png'), i / 15); fs.writeFileSync(path.join(out, String(i).padStart(4, '0') + '.png'), Buffer.from(d.split(',')[1], 'base64')); }
  console.log(`${n} kare, ${((Date.now() - t0) / n).toFixed(0)} ms/kare`); await b.close(); srv.close();
})();
