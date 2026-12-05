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
    const zaman = k => { const m = k.match(/^(P\d{3}):([\d.]+)$/); const s = shots.find(x => x.id === m[1]); return s.at + (s.end - s.at) * +m[2]; };
    // parçalar: tek kare ya da (o zaman ve şimdi gibi) birden çok karenin çıktıda kırpılmış parçaları
    const parcalar = (a.parcalar || [{ ...a, hedef: null }]).map(q => ({ ...q, t: zaman(q.kare) }));
    const t = parcalar[0].t;
    const res = await page.evaluate(({ a, parcalar }) => {
      const mk = () => { const c = document.createElement('canvas'); c.width = 1920; c.height = 1080; return c; };
      const img = mk(), g = img.getContext('2d');
      g.imageSmoothingQuality = 'high';
      for (const q of parcalar) {
        const src = window.renderAt(q.t, q.mb || a.mb || 4);
        const K = src.width / 1920;
        // görüntü: out = (kaynak − c)·z + p
        const z = q.z, [cx, cy] = q.c, [px, py] = q.p;
        const dx = px - cx * z, dy = py - cy * z, dw = 1920 * z, dh = 1080 * z;
        g.save();
        if (q.hedef) { const [X0, Y0, X1, Y1] = q.hedef; g.beginPath(); g.rect(X0, Y0, X1 - X0, Y1 - Y0); g.clip(); }
        if (q.dolgu) {
          // düz dolgu + karenin yalnız seçilen bölgeleri (kaynak 1920 ölçeğinde [x0,y0,x1,y1])
          g.fillStyle = q.dolgu; g.fillRect(0, 0, 1920, 1080);
          for (const [x0, y0, x1, y1] of q.kirp) {
            const X = dx + x0 * z, Y = dy + y0 * z, W = (x1 - x0) * z, H = (y1 - y0) * z;
            if (!q.yumusak) { g.drawImage(src, x0 * K, y0 * K, (x1 - x0) * K, (y1 - y0) * K, X, Y, W, H); continue; }
            // yumuşak kenar: bölge bulanık bir maskeyle dolguya karışır (dikdörtgen izi kalmasın)
            const f = q.yumusak, tc = mk(), tg = tc.getContext('2d');
            tg.drawImage(src, x0 * K, y0 * K, (x1 - x0) * K, (y1 - y0) * K, X, Y, W, H);
            const mc = mk(), mg = mc.getContext('2d'); mg.filter = `blur(${f / 2}px)`; mg.fillStyle = '#000'; mg.fillRect(X + f, Y + f, W - 2 * f, H - 2 * f);
            tg.globalCompositeOperation = 'destination-in'; tg.drawImage(mc, 0, 0); g.drawImage(tc, 0, 0);
          }
        } else {
          // kenar uzatma: açıkta kalan şeritler karenin kenar şeridiyle. kenar: sol şerit için kaynak sütunu (varsayılan 0);
          // solKirp: kaynağın bu x'inden solu hiç çizilmez, o sütun sola uzatılır (yazının altını temizlemek için)
          const E = 2, sx = q.solKirp || 0, kx = (q.solKirp || q.kenar || 0) * K;
          const lx = dx + sx * z, lw = dw - sx * z, sW = src.width - sx * K; // çizilen kaynak bölgesi ve çıktıdaki yeri
          if (lx > 0) g.drawImage(src, kx, 0, E * K, src.height, 0, dy, lx + 1, dh);
          if (lx + lw < 1920) g.drawImage(src, src.width - E * K, 0, E * K, src.height, lx + lw - 1, dy, 1920 - lx - lw + 1, dh);
          if (dy > 0) g.drawImage(src, sx * K, 0, sW, E * K, lx, 0, lw, dy + 1);
          if (dy + dh < 1080) g.drawImage(src, sx * K, src.height - E * K, sW, E * K, lx, dy + dh - 1, lw, 1080 - dy - dh + 1);
          if (lx > 0 && dy > 0) g.drawImage(src, kx, 0, E * K, E * K, 0, 0, lx + 1, dy + 1);
          if (lx > 0 && dy + dh < 1080) g.drawImage(src, kx, src.height - E * K, E * K, E * K, 0, dy + dh - 1, lx + 1, 1080 - dy - dh + 1);
          const rx = lx + lw - 1;
          if (rx < 1920 && dy > 0) g.drawImage(src, src.width - E * K, 0, E * K, E * K, rx, 0, 1920 - rx, dy + 1);
          if (rx < 1920 && dy + dh < 1080) g.drawImage(src, src.width - E * K, src.height - E * K, E * K, E * K, rx, dy + dh - 1, 1920 - rx, 1080 - dy - dh + 1);
          g.drawImage(src, sx * K, 0, sW, src.height, lx, dy, lw, dh);
        }
        g.restore();
      }
      if (a.ayrac) { const { x, renk, w } = a.ayrac; g.fillStyle = renk; g.fillRect(x - w / 2, 0, w, 1080); }
      // 2) yazı perdesi (isteğe bağlı): karenin zemin renginde, soldan sağa ve yukarıdan aşağı sönen
      if (a.perde) {
        const { renk, x1, y1, alfa } = a.perde;
        const pc = mk(), pg = pc.getContext('2d');
        const gr = pg.createLinearGradient(0, 0, x1, 0);
        gr.addColorStop(0, `rgba(${renk},${alfa})`); gr.addColorStop(0.6, `rgba(${renk},${alfa})`); gr.addColorStop(1, `rgba(${renk},0)`);
        pg.fillStyle = gr; pg.fillRect(0, 0, x1, y1);
        pg.globalCompositeOperation = 'destination-in';
        const gv = pg.createLinearGradient(0, 0, 0, y1);
        gv.addColorStop(0, 'rgba(0,0,0,1)'); gv.addColorStop(0.7, 'rgba(0,0,0,1)'); gv.addColorStop(1, 'rgba(0,0,0,0)');
        pg.fillStyle = gv; pg.fillRect(0, 0, x1, y1);
        g.drawImage(pc, 0, 0);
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
    }, { a, parcalar });
    fs.writeFileSync(path.join(out, `${a.id}_1920.png`), Buffer.from(res.yazili, 'base64'));
    fs.writeFileSync(path.join(out, `${a.id}_yazisiz_1920.png`), Buffer.from(res.yazisiz, 'base64'));
    fs.writeFileSync(path.join(out, `${a.id}.json`), JSON.stringify({ id: a.id, kare: a.kare, t: +t.toFixed(2), kutu: res.kutu, capH: res.capH, capYuzde: +(res.capH / 10.8).toFixed(1), metin: a.satirlar.map(s => s.map(x => x[0]).join('')).join(' / ') }, null, 1));
    console.log(a.id, a.kare, 't=' + t.toFixed(2), 'kutu', res.kutu.join(','), 'H', res.capH);
  }
  await browser.close(); srv.close();
})();
