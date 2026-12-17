// node cek.js : altı adayı 1280×720 jpg olarak yazar (yerel http sunucusu, depo kökünden)
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../..'), M = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
(async () => { const s = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': M[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1');
  await new Promise(r => s.on('listening', r)); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => console.log('[hata]', e.message));
  for (const k of (process.argv[2] || 'A,A0,B,D,E,F').split(',')) { await p.goto(`http://127.0.0.1:${s.address().port}/seri-2/odysseia/kapak/kapak.html?k=${k}`); await p.waitForFunction(() => window.READY);
    const d = await p.evaluate(() => { const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(document.getElementById('c'), 0, 0, 1280, 720); return c.toDataURL('image/jpeg', .92).split(',')[1]; });
    fs.writeFileSync(path.join(__dirname, `kapak_${k}.jpg`), Buffer.from(d, 'base64')); }
  await b.close(); s.close(); })();
