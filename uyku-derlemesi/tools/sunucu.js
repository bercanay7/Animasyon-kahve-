// Yerel http sunucusu (kök: depo). file:// görselleri tuvali kirletir; sayfa ayrıca /orfeus/fonts.css ve /araclar/hareket/hareket.js'i yükler.
// Kullanım: const { serve } = require('./sunucu'); const srv = await serve(); srv.address().port  → http://127.0.0.1:<port>/uyku-derlemesi/gecis.html?g=G0
// Doğrudan: node uyku-derlemesi/tools/sunucu.js [port]
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg' };
function serve(port = 0) {
  return new Promise(r => {
    const s = http.createServer((q, res) => {
      const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
      if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      fs.createReadStream(f).pipe(res);
    }).listen(port, '127.0.0.1', () => r(s));
  });
}
async function sayfa(br, port, q, w = 1920, h = 1080) {
  const p = await br.newPage({ viewport: { width: w, height: h } });
  p.on('pageerror', e => console.log('[sayfa hatası]', e.message));
  p.on('console', m => { if (m.type() === 'error') console.log('[konsol]', m.text()); });
  await p.goto(`http://127.0.0.1:${port}/uyku-derlemesi/gecis.html?${q}`);
  await p.waitForFunction(() => window.READY || window.HATA, null, { timeout: 120000 });
  const hata = await p.evaluate(() => window.HATA); if (hata) throw new Error(hata);
  return p;
}
module.exports = { serve, sayfa, ROOT };
if (require.main === module) serve(+process.argv[2] || 8766).then(s => console.log(`http://127.0.0.1:${s.address().port}/uyku-derlemesi/gecis.html?g=G0`));
