// Aristoteles kapak hunisi: gerçek film karesinden 8–10 aday kapak.
// Kullanım (depo kökünden ya da herhangi bir yerden):
//   node /home/user/Animasyon-kahve-/filozoflar/aristoteles/kapak/kod/huni.js <ana_klasör> [aday_id …]
// Film film.html?render=1&notext=1&rs=2 ile açılır (3840×2160 kare; ekran yazısı yok), kare tuvalde
// ölçeklenip kaydırılır (yazı solda ve üstte, figür sağda kalsın diye), açıkta kalan kenar karenin kendi
// kenar pikseliyle uzatılır, istenirse yazının altına karenin zemin renginde yumuşak bir perde (scrim) konur
// ve Bebas Neue yazı çizilir. Çıktı: <ana>/<id>_1920.png, <id>_yazisiz_1920.png, <id>.json (yazı kutusu, ölçüler).
// Film kodu (lib/, film.html) değişmez; yalnız okunur.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { serve } = require('../../tools/sunucu');
const ADAYLAR = require('./adaylar.js');

(async () => {
  const out = process.argv[2]; const only = process.argv.slice(3);
  fs.mkdirSync(out, { recursive: true });
  const srv = await serve(), port = srv.address().port;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 3840, height: 2160 } });
  page.on('pageerror', e => console.log('[hata]', e.message));
  await page.goto(`http://127.0.0.1:${port}/film.html?render=1&notext=1&rs=2`);
  await page.waitForFunction(() => window.READY, null, { timeout: 120000 });
  await page.evaluate(() => document.fonts.load('300px "Bebas Neue"', 'İŞĞÜÖÇ'));
  const shots = await page.evaluate(() => window.shotList());
  for (const a of ADAYLAR) {
    if (only.length && !only.includes(a.id)) continue;
    const m = a.kare.match(/^(P\d{3}):([\d.]+)$/);
    const s = shots.find(x => x.id === m[1]);
    const t = s.at + (s.end - s.at) * +m[2];
    const res = await page.evaluate(({ a, t }) => {
      const src = window.renderAt(t, a.mb || 4);
      const K = src.width / 1920;
      const mk = () => { const c = document.createElement('canvas'); c.width = 1920; c.height = 1080; return c; };
      // 1) görüntü katmanı: out = (src − c)·z + p
      const img = mk(), g = img.getContext('2d');
      const z = a.z, [cx, cy] = a.c, [px, py] = a.p;
      const dx = px - cx * z, dy = py - cy * z, dw = 1920 * z, dh = 1080 * z;
      // kenar uzatma: açıkta kalan şeritler karenin kenar pikseliyle
      g.imageSmoothingQuality = 'high';
      const E = 2; // kaynak piksel (1920 ölçeği) kalınlığında kenar şeridi
      if (dx > 0) g.drawImage(src, 0, 0, E * K, src.height, 0, dy, dx + 1, dh);
      if (dx + dw < 1920) g.drawImage(src, src.width - E * K, 0, E * K, src.height, dx + dw - 1, dy, 1920 - dx - dw + 1, dh);
      if (dy > 0) g.drawImage(src, 0, 0, src.width, E * K, Math.min(dx, 0) - 1, 0, Math.max(dw, 1920) + 2, dy + 1);
      if (dy + dh < 1080) g.drawImage(src, 0, src.height - E * K, src.width, E * K, Math.min(dx, 0) - 1, dy + dh - 1, Math.max(dw, 1920) + 2, 1080 - dy - dh + 1);
      // köşeler (ikisi birden açıksa): köşe pikseli
      g.drawImage(src, dx, dy, dw, dh);
      if (dx > 0 && dy > 0) g.drawImage(src, 0, 0, E * K, E * K, 0, 0, dx + 1, dy + 1);
      if (dx > 0 && dy + dh < 1080) g.drawImage(src, 0, src.height - E * K, E * K, E * K, 0, dy + dh - 1, dx + 1, 1080 - dy - dh + 1);
      // 2) yazı perdesi (isteğe bağlı): zemin renginde, soldan sağa sönen
      if (a.scrim) {
        const { renk, x0, x1, y0, y1, alfa } = a.scrim;
        const gr = g.createLinearGradient(x0, 0, x1, 0);
        gr.addColorStop(0, `rgba(${renk},${alfa})`); gr.addColorStop(0.55, `rgba(${renk},${alfa})`); gr.addColorStop(1, `rgba(${renk},0)`);
        g.save(); g.fillStyle = gr;
        // dikeyde de yumuşak: üst/alt 60 px geçiş
        const gv = g.createLinearGradient(0, y0, 0, y1);
        g.fillRect(0, y0, x1, y1 - y0); g.restore();
        if (a.scrim.alt) { // alt kenar yumuşatması: perdenin altını karenin kendisiyle yeniden harmanla
          const h = 80, band = document.createElement('canvas'); band.width = 1920; band.height = h;
        }
      }
      const yazisiz = img.toDataURL('image/png').split(',')[1];
      // 3) yazı
      const fs = a.fs || 300;
      g.font = `400 ${fs}px "Bebas Neue"`; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
      let minX = 1e9, maxX = -1e9, minY = 1e9, maxY = -1e9;
      a.satirlar.forEach((satir, i) => {
        let x = a.x, y = a.y[i];
        for (const [metin, vurgu] of satir) {
          g.fillStyle = vurgu ? a.vurgu : a.renk;
          g.fillText(metin, x, y);
          const mt = g.measureText(metin);
          minX = Math.min(minX, x - mt.actualBoundingBoxLeft); maxX = Math.max(maxX, x + mt.actualBoundingBoxRight);
          minY = Math.min(minY, y - mt.actualBoundingBoxAscent); maxY = Math.max(maxY, y + mt.actualBoundingBoxDescent);
          x += mt.width;
        }
      });
      const capH = g.measureText('H').actualBoundingBoxAscent;
      return { yazili: img.toDataURL('image/png').split(',')[1], yazisiz, kutu: [minX, minY, maxX, maxY].map(Math.round), capH: Math.round(capH) };
    }, { a, t });
    fs.writeFileSync(path.join(out, `${a.id}_1920.png`), Buffer.from(res.yazili, 'base64'));
    fs.writeFileSync(path.join(out, `${a.id}_yazisiz_1920.png`), Buffer.from(res.yazisiz, 'base64'));
    fs.writeFileSync(path.join(out, `${a.id}.json`), JSON.stringify({ id: a.id, kare: a.kare, t: +t.toFixed(2), kutu: res.kutu, capH: res.capH, capYuzde: +(res.capH / 10.8).toFixed(1), metin: a.satirlar.map(s => s.map(x => x[0]).join('')).join(' / ') }, null, 1));
    console.log(a.id, a.kare, 't=' + t.toFixed(2), 'kutu', res.kutu.join(','), 'H', res.capH);
  }
  await browser.close(); srv.close();
})();
