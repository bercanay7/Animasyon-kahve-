// Kare süresi: node tools/hiz.js <sayfa> t1 t2 ...  (her t için 3 ölçüm, ms; ilk ısınma atılır)
const { chromium } = require('playwright'); const { serve } = require('./sunucu');
(async () => { const [page, ...ts] = process.argv.slice(2); const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto(`http://127.0.0.1:${srv.address().port}/${page}${page.includes('?') ? '&' : '?'}render=1`); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  for (const t of ts) { const r = await p.evaluate(t => { window.renderAt(t); const o = []; for (let k = 0; k < 3; k++) { const a = performance.now(); window.renderAt(t + k / 30).getContext('2d').getImageData(0, 0, 1, 1); o.push(performance.now() - a); } return o.map(x => x.toFixed(0)).join(' '); }, +t); console.log('t=' + t + ': ' + r + ' ms'); }
  await b.close(); srv.close(); })();
