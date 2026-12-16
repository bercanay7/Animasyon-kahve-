// node bas.js <ad> "<yazı html>"  → <ad>_1920.png ; yerel http sunucusu gerekir (font ve görsel)
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const KOK = path.resolve(__dirname, '../../../..');
(async () => {
  const s = http.createServer((q, r) => { const f = path.join(KOK, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else r.end(d); }); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto(`http://localhost:${s.address().port}/biyografi/theodora/kapak/mozaik/kapak_M.html#${encodeURIComponent(process.argv[3] || 'KAÇMADI')}`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(__dirname, process.argv[2] + '_1920.png') }); await b.close(); s.close();
})();
