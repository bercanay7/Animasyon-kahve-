// Tek kareler: node kare.js <çıktı_klasörü> ad=ifade[|mb] ... | ad=kapak:yazili
// ifade sayfada değerlendirilir (çapa kullanılabilir): C_aldi="Wd('E18','aldı.')+0.3|4"  D_mid="ZAMAN.planId('D').t0+5"
// Yerel http sunucusu (kök filozoflar/epiktetos: ../../timeline.js erişilir; file:// görselleri tuvali kirletir).
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg' };
function serve() { return new Promise(r => { const s = http.createServer((q, res) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res); }).listen(0, '127.0.0.1', () => r(s)); }); }
(async () => {
  const [out, ...jobs] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const srv = await serve(), port = srv.address().port;
  const browser = await chromium.launch();
  const pages = {};
  const get = async (q) => {
    if (pages[q]) return pages[q];
    const p = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    p.on('pageerror', e => console.log('[hata]', e.message)); p.on('console', m => { if (m.type() === 'error' || m.type() === 'log') console.log('[konsol]', m.text()); });
    await p.goto(`http://127.0.0.1:${port}/kapi/vazo/index.html?render=1${q}`);
    await p.waitForFunction(() => window.READY, null, { timeout: 60000 });
    return (pages[q] = p);
  };
  for (const j of jobs) {
    const i = j.indexOf('='), ad = j.slice(0, i), spec = j.slice(i + 1);
    let q = '', expr = '0', mb = 1;
    if (spec.startsWith('kapak:')) q = '&kapak=' + spec.slice(6);
    else { const [e, m] = spec.split('|'); expr = e; mb = +m || 1; }
    const p = await get(q);
    const t0 = Date.now();
    const r = await p.evaluate(({ expr, mb, fmt }) => { const t = eval(expr); const a = performance.now(); const c = window.renderAt(t, mb); const ms = performance.now() - a; return { b64: c.toDataURL(fmt, fmt === 'image/jpeg' ? .88 : .95).split(',')[1], t, ms }; },
      { expr, mb, fmt: ad.endsWith('.jpg') ? 'image/jpeg' : 'image/png' });
    const fn2 = path.join(out, ad.includes('.') ? ad : ad + '.png');
    fs.writeFileSync(fn2, Buffer.from(r.b64, 'base64'));
    console.log(fn2, 't=' + (+r.t).toFixed(2), 'çizim ' + (r.ms / 1000).toFixed(2) + ' sn (mb=' + mb + ')', 'toplam ' + ((Date.now() - t0) / 1000).toFixed(2) + ' sn');
  }
  await browser.close(); srv.close();
})();
