// Kapakları basar: node biyografi/theodora/kapak/kapak_bas.js <çıktı klasörü>
//   → <klasör>/kapak_A_1920.png, kapak_A_yazisiz_1920.png, kapak_B_1920.png, kapak_B_yazisiz_1920.png
// 1280×720 JPG'ye çevirme ffmpeg ile (kapak_bas.sh). Yerel http sunucusu (file:// tuvali kirletir).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const { serve } = require('../../gorsel/tools/sunucu');
(async () => {
  const out = process.argv[2] || '.'; fs.mkdirSync(out, { recursive: true });
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/HATA|yok|bozuk|\[|Error/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/biyografi/theodora/kapak/kapak.html?render=1`);
  await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  for (const ad of (process.argv[3] || 'AB').split('')) for (const yz of [true, false]) {
    const d = await p.evaluate(([a, y]) => window.kapak(a, y), [ad, yz]);
    fs.writeFileSync(path.join(out, `kapak_${ad}${yz ? '' : '_yazisiz'}_1920.png`), Buffer.from(d.split(',')[1], 'base64')); }
  await b.close(); srv.close();
})();
