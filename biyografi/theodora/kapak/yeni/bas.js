// Yeni kapak adaylarını basar: node biyografi/theodora/kapak/yeni/bas.js [çıktı klasörü] [adlar: N1,N2,N3,N2b]
//   → <klasör>/kapak_N1_1920.png … ; JPG'ye çevirme ve tabaka: python3 tabaka.py
// Yerel http sunucusu (file:// tuvali kirletir). Kredi, ağ ve yeni görsel yok: levha/*.jpg + kapak_M.jpg'den kesilen yuz.png.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const { serve } = require('../../../gorsel/tools/sunucu');
(async () => {
  const out = process.argv[2] || path.join(__dirname, 'ara'); fs.mkdirSync(out, { recursive: true });
  const adlar = (process.argv[3] || 'N1,N2,N3').split(',');
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/HATA|yok|bozuk|\[|Error/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/biyografi/theodora/kapak/yeni/kapak_yeni.html?render=1`);
  await p.waitForFunction(() => window.READY_N && window.READY_P && window.READY_R && window.READY_F, null, { timeout: 120000 });
  for (const ad of adlar) for (const yz of (process.argv[4] === 'yazisiz' ? [true, false] : [true])) {
    const d = await p.evaluate(([a, y]) => window.kapakN(a, y), [ad, yz]);
    fs.writeFileSync(path.join(out, `kapak_${ad}${yz ? '' : '_yazisiz'}_1920.png`), Buffer.from(d.split(',')[1], 'base64')); }
  await b.close(); srv.close();
})();
