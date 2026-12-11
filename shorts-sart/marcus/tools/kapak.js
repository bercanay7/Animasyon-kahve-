// Marcus Shorts kapağı A (1080×1920 JPG < 2 MB): ilk kare (t = 0, yazısız) 260 px aşağı kaydırılır; üstte koyu duvar bandı ve
// Bebas Neue "BUNU HİÇ / SÖYLEMEDİ" (fildişi #F3EAD7; vurgu kelimesi kırmızı: filmdeki tek renkli nesne, imzayı çizen kırmızı boya). kanal/KAPAK_SISTEMI.md.
// node shorts-sart/marcus/tools/kapak.js  → shorts-sart/marcus/kapak/kapak_a.jpg (+ küçük boy denetimleri)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const { serve } = require('../../tools/sunucu');
(async () => {
  const out = path.join(__dirname, '..', 'kapak'); fs.mkdirSync(out, { recursive: true });
  const srv = await serve(), br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('[hata]', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/shorts-sart/marcus/index.html?render=1&notext=1`);
  await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const b64 = await p.evaluate(() => {
    window.SART_YAZISIZ = true; const src = renderShort(0, 4);
    const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; const x = c.getContext('2d');
    x.fillStyle = '#1E1915'; x.fillRect(0, 0, 1080, 1920); x.drawImage(src, 0, 260);
    const g = x.createLinearGradient(0, 0, 0, 640); g.addColorStop(0, 'rgba(22,16,12,1)'); g.addColorStop(.72, 'rgba(22,16,12,.92)'); g.addColorStop(1, 'rgba(22,16,12,0)');
    x.fillStyle = g; x.fillRect(0, 0, 1080, 640);
    const yaz = (s, y, col) => { x.font = '400 232px "Bebas Neue"'; x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.lineJoin = 'round';
      x.lineWidth = 18; x.strokeStyle = 'rgba(10,6,4,.85)'; x.strokeText(s, 540, y); x.fillStyle = col; x.fillText(s, 540, y); };
    yaz('BUNU HİÇ', 300, '#F3EAD7'); yaz('SÖYLEMEDİ', 520, '#E2553A');
    return c.toDataURL('image/jpeg', .92).split(',')[1];
  });
  const f = path.join(out, 'kapak_a.jpg'); fs.writeFileSync(f, Buffer.from(b64, 'base64'));
  console.log(f, (fs.statSync(f).size / 1e6).toFixed(2), 'MB');
  await br.close(); srv.close();
})();
