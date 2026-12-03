// node dune-mesihi/kapi/tools/kare_cek.js <çıktı.png> "v=G&t=3" [--olc N]
// ran/tools/kare_cek.js'ten uyarlandı: sunucu kökü depo kökü (araclar/hareket/hareket.js de yüklensin); file:// WebGL'i kirletir.
// --olc N: aynı karede N kez çizip çizim / birleştirme sürelerini (ms) basar.
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs');
const ROOT = path.resolve(__dirname, '../../..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.json': 'application/json' };
(async () => {
  const a = process.argv.slice(2), out = a[0], qs = a[1] || '', olc = a.includes('--olc') ? +a[a.indexOf('--olc') + 1] : 0;
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/^\[[GOYK]|^\[klip|kelime|HATA/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/dune-mesihi/kapi/kapi.html?${qs}`);
  await p.waitForFunction(() => window.READY, null, { timeout: 90000 });
  if (olc) {
    const r = await p.evaluate(n => { const t = +(new URLSearchParams(location.search).get('t') || 0); const c = [], m = []; for (let i = 0; i < n; i++) { renderFrame(t + i / 30); c.push(OLC.cizim); m.push(OLC.birlestir); } const med = x => x.sort((a, b) => a - b)[x.length >> 1]; return { cizim: med(c), birlestir: med(m) }; }, olc);
    console.log('ölçüm ms (medyan)', JSON.stringify(r));
    await p.evaluate(() => renderFrame(+(new URLSearchParams(location.search).get('t') || 0)));
  }
  const w = await p.evaluate(() => window.YAZI_GENISLIK); if (w) console.log('yazı genişliği', w.map(Math.round));
  await p.screenshot({ path: out }); await b.close(); srv.close();
})();
