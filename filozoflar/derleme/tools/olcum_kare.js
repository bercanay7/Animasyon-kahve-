// K2 ölçümü: tek karede çizim ve kodlama sürelerini ayrı ölçer (CLAUDE.md render 10: uzun render'dan önce).
// node olcum_kare.js <bölüm_kopyası_klasörü> [t1,t2,...] [kare_sayısı=30]
// Çizim: renderAt(t, MB=4) + JPEG; kodlama: aynı JPEG'ler libx264 slow CRF 18 (render.js ile aynı ayar).
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const dir = path.resolve(process.argv[2]);
const { serve } = require(path.join(dir, 'tools', 'sunucu'));
const ts = (process.argv[3] || '10,200,500').split(',').map(Number), N = +(process.argv[4] || 30);
(async () => {
  const srv = await serve(), port = srv.address().port;
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  let t0 = Date.now();
  await p.goto(`http://127.0.0.1:${port}/film.html?render=1`);
  await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  console.log(`sayfa yükleme ${(Date.now() - t0) / 1000} sn`);
  const tmp = fs.mkdtempSync('/tmp/claude-0/olcum_');
  let k = 0; const sure = [];
  for (const t of ts) {
    const a = Date.now();
    for (let i = 0; i < N; i++) {
      const b64 = await p.evaluate(({ t }) => window.renderAt(t, 4).toDataURL('image/jpeg', .96).split(',')[1], { t: t + i / 30 });
      fs.writeFileSync(path.join(tmp, `f${String(k++).padStart(5, '0')}.jpg`), Buffer.from(b64, 'base64'));
    }
    sure.push((Date.now() - a) / N); console.log(`t=${t}: çizim+JPEG ${(sure.at(-1) / 1000).toFixed(3)} sn/kare`);
  }
  await b.close(); srv.close();
  t0 = Date.now();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', '30', '-i', path.join(tmp, 'f%05d.jpg'), '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', path.join(tmp, 'o.mp4')]);
  const enc = (Date.now() - t0) / 1000 / k;
  console.log(`kodlama (x264 slow CRF 18, tek süreç) ${enc.toFixed(3)} sn/kare`);
  const draw = sure.reduce((s, v) => s + v, 0) / sure.length / 1000;
  console.log(`özet: çizim ${draw.toFixed(3)} sn/kare, kodlama ${enc.toFixed(3)} sn/kare`);
  fs.rmSync(tmp, { recursive: true });
})();
