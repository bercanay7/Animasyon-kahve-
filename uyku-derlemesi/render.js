// Geçiş klipleri render: node /home/user/Animasyon-kahve-/uyku-derlemesi/render.js [G0,G3,...]   (mutlak yolla başlat: depo kökünde ilgisiz bir render.js var)
// Önce ses: python3 uyku-derlemesi/tools/ses.py  (cikti/ses/G*.wav; yoksa klip sessiz çıkar ve uyarı yazılır)
// Ortam: WORKERS=4  CRF=18  PRESET=slow  CHUNK=8 (sn)
// Çıktı: uyku-derlemesi/cikti/gecis/G*.mp4 — 1920×1080, 30 fps, H.264 High CRF 18, yuv420p, BT.709 etiketleri, AAC 256k 48 kHz, ses dili 'tur'.
// Parça önbelleği: anahtar = sayfanın yüklediği kod + ayarlar; değişmeyen parça yeniden çizilmez (.parts/).
const { chromium } = require('playwright');
const { spawn, fork } = require('child_process');
const path = require('path'), fs = require('fs'), crypto = require('crypto');
const { serve, ROOT } = require('./tools/sunucu');

const KOK = __dirname, FPS = 30, CRF = process.env.CRF || '18', PRESET = process.env.PRESET || 'slow';
const X264 = ['-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
  '-c:v', 'libx264', '-preset', PRESET, '-crf', CRF, '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-bf', '3'];
const ffwait = p => new Promise((res, rej) => p.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));

async function worker() {
  const port = +process.env._PORT, browser = await chromium.launch();
  const sayfalar = {};
  const sayfa = async g => {
    if (sayfalar[g]) return sayfalar[g];
    const p = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    p.on('pageerror', e => console.log('[hata]', e.message));
    await p.goto(`http://127.0.0.1:${port}/uyku-derlemesi/gecis.html?g=${g}`);
    await p.waitForFunction(() => window.READY || window.HATA, null, { timeout: 120000 });
    const h = await p.evaluate(() => window.HATA); if (h) throw new Error(h);
    return (sayfalar[g] = p);
  };
  process.on('message', async job => {
    if (job.quit) { await browser.close(); process.exit(0); }
    const page = await sayfa(job.g), tmp = job.out + '.tmp.mp4';
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', ...X264, '-r', String(FPS), tmp], { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = job.a; i < job.b; i++) {
      const b64 = await page.evaluate(t => window.renderAt(t).toDataURL('image/jpeg', .96).split(',')[1], i / FPS);
      if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if ((i - job.a) % 15 === 0) process.send({ prog: job.id, done: i - job.a });
    }
    ff.stdin.end(); await ffwait(ff);
    fs.renameSync(tmp, job.out); fs.writeFileSync(job.out + '.key', job.key);
    process.send({ fin: job.id });
  });
  process.send({ ready: true });
}

function anahtar() {
  const h = crypto.createHash('sha1');
  for (const f of ['gecis.html', 'lib/zaman.js', 'lib/gece.js', 'lib/sahneler.js', '../araclar/hareket/hareket.js', '../orfeus/fonts.css']) { h.update(f); h.update(fs.readFileSync(path.join(KOK, f))); }
  h.update(JSON.stringify({ FPS, CRF, PRESET }));
  return h.digest('hex').slice(0, 16);
}

async function master() {
  const Z = JSON.parse(fs.readFileSync(path.join(KOK, 'zaman.json'), 'utf8'));
  const secim = (process.argv[2] || Object.keys(Z.gecisler).join(',')).split(',');
  const outDir = path.join(KOK, 'cikti', 'gecis'), parts = path.join(KOK, 'cikti', '.parts');
  fs.mkdirSync(outDir, { recursive: true }); fs.mkdirSync(parts, { recursive: true });
  const key = anahtar(), CH = Math.round((+process.env.CHUNK || 8) * FPS);
  const isler = [], parcalar = {};
  for (const g of secim) {
    const n = Math.round(Z.gecisler[g].klip_suresi * FPS); parcalar[g] = [];
    for (let a = 0, k = 0; a < n; a += CH, k++) {
      const j = { id: isler.length, g, a, b: Math.min(n, a + CH), key, out: path.join(parts, `${g}_${String(k).padStart(3, '0')}.mp4`) };
      parcalar[g].push(j); isler.push(j);
    }
  }
  const gecerli = j => fs.existsSync(j.out) && fs.existsSync(j.out + '.key') && fs.readFileSync(j.out + '.key', 'utf8') === key;
  const todo = isler.filter(j => !gecerli(j)), need = todo.reduce((s, j) => s + j.b - j.a, 0);
  console.log(`anahtar ${key} | ${secim.join(' ')} | ${isler.length} parça, ${todo.length} çizilecek (${need} kare)`);
  const srv = await serve(), port = srv.address().port, t0 = Date.now(), prog = {};
  let bitti = 0;
  const nW = Math.min(+(process.env.WORKERS || 4), todo.length);
  await Promise.all(Array.from({ length: nW }, () => new Promise((res, rej) => {
    const w = fork(__filename, ['--worker'], { env: { ...process.env, _PORT: String(port) } });
    const next = () => { const j = todo.shift(); w.send(j || { quit: true }); };
    w.on('message', m => {
      if (m.ready) next();
      if (m.prog !== undefined) prog[m.prog] = m.done;
      if (m.fin !== undefined) { const j = isler[m.fin]; bitti += j.b - j.a; delete prog[m.fin]; next(); }
      const d = bitti + Object.values(prog).reduce((s, v) => s + v, 0), el = (Date.now() - t0) / 1000;
      process.stdout.write(`\r${d}/${need} kare  ${el.toFixed(0)} sn  kalan ~${(el / Math.max(d, 1) * (need - d) / 60).toFixed(1)} dk   `);
    });
    w.on('exit', c => c === 0 ? res() : rej(new Error('işçi çıktı: ' + c)));
  })));
  srv.close(); console.log('');
  for (const g of secim) {
    const list = path.join(parts, `${g}_list.txt`), out = path.join(outDir, `${g}.mp4`), wav = path.join(KOK, 'cikti', 'ses', `${g}.wav`);
    fs.writeFileSync(list, parcalar[g].map(j => `file '${j.out}'`).join('\n'));
    const ses = fs.existsSync(wav) ? ['-i', wav, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-metadata:s:a:0', 'language=tur'] : [];
    if (!ses.length) console.log(`UYARI: ${g} için ses yok (${path.relative(ROOT, wav)}); sessiz klip`);
    await ffwait(spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, ...ses, '-c:v', 'copy', '-movflags', '+faststart', '-t', String(Z.gecisler[g].klip_suresi), out], { stdio: ['ignore', 'ignore', 'inherit'] }));
    console.log(`Hazır: ${path.relative(ROOT, out)}  ${(fs.statSync(out).size / 1e6).toFixed(1)} MB`);
  }
}

if (process.argv[2] === '--worker') worker().catch(e => { console.error(e); process.exit(1); });
else master().catch(e => { console.error(e); process.exit(1); });
