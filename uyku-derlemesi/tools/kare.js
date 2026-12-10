// Tek kare ya da kare dizisi: node uyku-derlemesi/tools/kare.js G2 8.5,10,12 [çıktı_klasörü] [--kucuk]
//   --kucuk: ayrıca 480×270 küçük kopya (simge taraması küçük boyda da yapılır)
// Kapak: node uyku-derlemesi/tools/kare.js kapak A [çıktı_klasörü]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const { serve, sayfa } = require('./sunucu');
(async () => {
  const a = process.argv.slice(2).filter(x => !x.startsWith('--')), kucuk = process.argv.includes('--kucuk');
  const [id, ts, out = '/tmp/uyku_kare'] = a; fs.mkdirSync(out, { recursive: true });
  const srv = await serve(), br = await chromium.launch();
  try {
    if (id === 'kapak') {
      const p = await sayfa(br, srv.address().port, 'kapak=' + ts, 1280, 720);
      const b64 = await p.evaluate(() => window.renderAt(0).toDataURL('image/png').split(',')[1]);
      const f = path.join(out, `kapak_${ts}.png`); fs.writeFileSync(f, Buffer.from(b64, 'base64')); console.log(f);
    } else {
      const p = await sayfa(br, srv.address().port, 'g=' + id);
      const sure = await p.evaluate(() => window.SURE);
      for (const t of ts.split(',').map(Number)) {
        const t0 = Date.now();
        const b64 = await p.evaluate(t => window.renderAt(t).toDataURL('image/jpeg', .9).split(',')[1], t);
        const f = path.join(out, `${id}_${t.toFixed(2)}.jpg`); fs.writeFileSync(f, Buffer.from(b64, 'base64'));
        if (kucuk) { const k = await p.evaluate(t => { const c = window.renderAt(t), d = document.createElement('canvas'); d.width = 480; d.height = 270; d.getContext('2d').drawImage(c, 0, 0, 480, 270); return d.toDataURL('image/jpeg', .9).split(',')[1]; }, t); fs.writeFileSync(f.replace('.jpg', '_k.jpg'), Buffer.from(k, 'base64')); }
        console.log(f, `(${Date.now() - t0} ms; klip ${sure.toFixed(2)} sn)`);
      }
    }
  } finally { await br.close(); srv.close(); }
})().catch(e => { console.error(e); process.exit(1); });
