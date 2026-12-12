// Tek ya da birkaç kare: node tools/kare.js <sayfa (depo köküne göre)> <çıktı önek> t1 [t2 ...]   → önek_t.jpg (1920×1080)
// Sayfa sözleşmesi: window.READY, window.renderAt(t) → tuval.
const { chromium } = require('playwright'); const fs = require('fs');
const { serve } = require('./sunucu');
(async () => {
  const [page, out, ...ts] = process.argv.slice(2);
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/HATA|yok|bozuk|\[/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/${page}${page.includes('?') ? '&' : '?'}render=1`);
  await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  for (const t of ts) { const d = await p.evaluate(t => window.renderAt(t).toDataURL('image/jpeg', .92), +t); fs.writeFileSync(`${out}_${t}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
  await b.close(); srv.close();
})();
