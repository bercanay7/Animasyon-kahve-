// Plan listesi + eylem çapaları + plan başına kare: node tools/planlar.js <sayfa> <çıktı klasörü> [K=0.6 plan içi oran]
// Çıktı: planlar.json (id, at, end, olcek, tr, eylem[{ad, t, roi}]) ve her plandan bir kare: <id>.jpg (1920) + <id>_480.jpg. Eylem anı kareleri: <id>_<ad>.jpg (eylem + 0,35 sn).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { serve } = require('./sunucu');
(async () => {
  const [page, out] = process.argv.slice(2), K = +(process.env.K || .6); fs.mkdirSync(out, { recursive: true });
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/${page}${page.includes('?') ? '&' : '?'}render=1`); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const L = await p.evaluate(() => ({ DUR: window.DUR, shots: window.shotList() }));
  fs.writeFileSync(path.join(out, 'planlar.json'), JSON.stringify(L, null, 1));
  const kare = async (t, f) => { const d = await p.evaluate(t => { const c = window.renderAt(t), s = document.createElement('canvas'); s.width = 480; s.height = 270; s.getContext('2d').drawImage(c, 0, 0, 480, 270); return [c.toDataURL('image/jpeg', .9), s.toDataURL('image/jpeg', .9)]; }, t);
    fs.writeFileSync(path.join(out, f + '.jpg'), Buffer.from(d[0].split(',')[1], 'base64')); fs.writeFileSync(path.join(out, f + '_480.jpg'), Buffer.from(d[1].split(',')[1], 'base64')); };
  for (const s of L.shots) { await kare(s.at + (s.end - s.at) * K, s.id); if (!process.env.EYLEMSIZ) for (const e of s.eylem) if (e.t < s.end) await kare(Math.min(s.end - .05, e.t + .35), `${s.id}_${e.ad}`); }
  await b.close(); srv.close(); console.log(L.shots.length + ' plan');
})();
