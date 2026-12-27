// node kare.js sahne t1,t2,... çıktı_öneki [en] : tek kareler (png) + süre ölçümü
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf', '.txt': 'text/plain; charset=utf-8', '.json': 'application/json' };
const sunucu = () => new Promise(r => { const s = http.createServer((q, c) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(__dirname) || !fs.existsSync(f)) { c.writeHead(404); return c.end(); } c.writeHead(200, { 'content-type': TIP[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(c); }).listen(0, '127.0.0.1', () => r(s)); });
const ARG = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
module.exports = { sunucu, ARG };
if (require.main === module) (async () => {
  const [sahne, zs, on, en = '1920'] = process.argv.slice(2), s = await sunucu(), b = await chromium.launch({ args: ARG }), W = +en, H = Math.round(W * 9 / 16), p = await b.newPage({ viewport: { width: W, height: H } });
  p.on('console', m => { if (m.type() === 'error') console.log('[konsol]', m.text()); }); p.on('pageerror', e => console.log('[hata]', e.message));
  const t0 = Date.now(); await p.goto(`http://127.0.0.1:${s.address().port}/film.html?en=${W}&boy=${H}`); await p.waitForFunction(() => window.HAZIR || window.HATA, null, { timeout: 100000 }); const h = await p.evaluate(() => window.HATA); if (h) { console.log(h); await b.close(); s.close(); process.exit(1); } console.log('kurulum', ((Date.now() - t0) / 1000).toFixed(1), 'sn');
  for (const ad of sahne.split('+')) for (const z of zs.split(',').map(Number)) { const t1 = Date.now(), n = await p.evaluate(([a, z]) => window.kare(a, z, true), [ad, z]), t2 = Date.now(); const d = await p.evaluate(() => document.getElementById('t').toDataURL('image/png').split(',')[1]); fs.writeFileSync(`${on}_${ad}_${z}.png`, Buffer.from(d, 'base64')); console.log(ad, z, 'parça', n, (t2 - t1) + ' ms'); }
  await b.close(); s.close();
})();
