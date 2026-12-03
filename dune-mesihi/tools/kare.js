// node dune-mesihi/tools/kare.js özet [genislik]  → kurgu/kareler/Pxx.jpg (her planın ortası) + kurgu/ozet.png + kurgu/donma.json
// node dune-mesihi/tools/kare.js tek <t> <çıktı.png>  → tek kare 1920×1080 · coklu "t@a.jpg,t@b.jpg"
// node dune-mesihi/tools/kare.js donma [adım]  → her planı 'adım' sn arayla örnekler, yerel değişimi ölçer, 5 sn'yi aşan eylemsiz aralıkları yazar
// Sunucu kökü depo kökü (araclar/hareket yüklensin); file:// WebGL'i kirletir (ran/tools/kare_cek.js'ten uyarlandı).
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs'), { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '../..'), PROJ = path.resolve(__dirname, '..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.json': 'application/json' };
(async () => {
  const [kip, a1, a2] = process.argv.slice(2);
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/^\[plan|kelime yok|görsel yok/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/dune-mesihi/film.html?render=1`);
  await p.waitForFunction(() => window.READY, null, { timeout: 90000 });
  const kare = async (t, out, q = .85) => { await p.evaluate(t => renderFrame(t), t); const d = await p.evaluate(q => document.getElementById('c').toDataURL(q ? 'image/jpeg' : 'image/png', q || undefined).split(',')[1], q); if (out) fs.writeFileSync(out, Buffer.from(d, 'base64')); return p.evaluate(() => window.OLC); };
  if (kip === 'coklu') { for (const it of a1.split(',')) { const [t, out] = it.split('@'); await kare(+t, out, .9); } }   // "t@yol.jpg,t@yol.jpg"
  else if (kip === 'tek') { const o = await kare(+a1, a2, 0); console.log(JSON.stringify(o)); }
  else if (kip === 'ozet') {
    const P = await p.evaluate(() => PLANLAR()), dir = path.join(PROJ, 'kurgu/kareler'); fs.mkdirSync(dir, { recursive: true });
    const olc = [];
    for (const s of P) { const t = (s.at + s.end) / 2, f = path.join(dir, s.id + '.jpg'); const o = await kare(t, f, .82); olc.push({ ...s, t: +t.toFixed(2), cizim: +o.cizim.toFixed(1), birlestir: +o.birlestir.toFixed(1) }); console.log(s.id, t.toFixed(1), o.cizim.toFixed(0), o.birlestir.toFixed(0)); }
    fs.writeFileSync(path.join(PROJ, 'kurgu/planlar_olcum.json'), JSON.stringify(olc, null, 1));
  } else if (kip === 'donma') {
    const adim = +(a1 || 1), sec = process.env.PLAN ? process.env.PLAN.split(',') : null, P = (await p.evaluate(() => PLANLAR())).filter(x => !sec || sec.includes(x.id)), out = [];   // PLAN=P03,P04 ile yalnız seçilenler
    for (const s of P) {
      const r = await p.evaluate(async ({ at, end, adim }) => {
        const w = 240, h = 135, cv = document.createElement('canvas'); cv.width = w; cv.height = h; const cx = cv.getContext('2d', { willReadFrequently: true });
        const al = t => { renderFrame(t); cx.drawImage(document.getElementById('c'), 0, 0, w, h); return cx.getImageData(0, 0, w, h).data; };
        let onceki = al(at + .05), son = at + .05, enUzun = 0, bas = at + .05; const seri = [];
        for (let t = at + .05 + adim; t < end - .02; t += adim) {
          const d = al(t); let deg = 0, mx = 0;
          for (let i = 0; i < d.length; i += 4) { const x = Math.abs(d[i] - onceki[i]) + Math.abs(d[i + 1] - onceki[i + 1]); if (x > 6) deg++; if (x > mx) mx = x; }
          const oran = deg / (w * h); seri.push([+t.toFixed(2), +oran.toFixed(4), mx]);
          if (oran > .002 || mx > 40) { bas = t; } else enUzun = Math.max(enUzun, t - bas);
          onceki = d;
        }
        return { enUzun, seri };
      }, { at: s.at, end: s.end, adim });
      out.push({ id: s.id, sure: +(s.end - s.at).toFixed(2), enUzunDurgun: +r.enUzun.toFixed(2), seri: r.seri });
      console.log(s.id, 'süre', (s.end - s.at).toFixed(1), 'en uzun durgun', r.enUzun.toFixed(1));
    }
    if (!sec) fs.writeFileSync(path.join(PROJ, 'kurgu/donma.json'), JSON.stringify(out)); else console.log('(seçili planlar; donma.json yazılmadı)');
  }
  await b.close(); srv.close();
})();
