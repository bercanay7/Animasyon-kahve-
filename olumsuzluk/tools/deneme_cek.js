// node tools/deneme_cek.js <v> <t> <çıktı.png>  (deneme.html)
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs');
const ROOT = path.resolve(__dirname, '..'); const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
(async () => { const [v, t, out] = process.argv.slice(2); const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/plan|HATA/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/deneme.html?render=1&v=${v}`); await p.waitForFunction(() => window.READY, null, { timeout: 60000 });
  const d = await p.evaluate(t => renderFrame(t).toDataURL('image/png'), +t); fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64')); await b.close(); srv.close(); })();
