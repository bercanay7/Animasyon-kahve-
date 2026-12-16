// Senkron ölçümü (piksel): node tools/senkron.js <sayfa> [çıktı.json]
// Her eylem için [t-0,8, t+0,8] aralığında 15 kare/sn kare çizilir. Ölçüm kipi (?olcum): gren/titreme kapalı; kamera eylem anındaki konumunda SABİT
// (kamera hareketi eylemi örtmesin; eylem 'kamera: true' ise kamera serbest). Bölge (roi) eylem anındaki ekran konumu; 4× küçültülmüş gri.
// Enerji = ardışık iki kare arası ortalama mutlak fark (0–255). Taban: [t-0,8, t-0,2] (plan başı sonrası) medyan + max(4×MAD, 1,5).
// Görünür başlangıç = t-0,4'ten sonra enerjinin tabanı ilk aştığı karenin ÖNCEKİ karesi (değişim o aralıkta başladı). Kesme t'den ≤ 0,25 sn önceyse kesme sayılır.
const { chromium } = require('playwright'); const fs = require('fs'); const { serve } = require('./sunucu');
(async () => {
  const [page, out] = process.argv.slice(2);
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('HATA', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/${page}${page.includes('?') ? '&' : '?'}render=1&olcum=1`); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const L = await p.evaluate(() => window.shotList());
  const sonuc = [];
  for (let i = 0; i < L.length; i++) for (const e of L[i].eylem) {
    if (!e.roi) continue;
    const ts = []; for (let k = -12; k <= 12; k++) ts.push(+(e.t + k / 15).toFixed(4));
    const fr = await p.evaluate(({ i, e, ts, id }) => {
      /* ?bas= ile kısmi aralıkta: indeks plan kimliğinden, zaman tam filmden */
      window.KAM_SABIT = e.sabitKam ? window.kamAt(SHOTS.findIndex(s => s.id === id), e.t + (+new URLSearchParams(location.search).get('bas') || 0)) : null;
      const [x, y, w, h] = e.roi, sw = Math.max(4, Math.round(w / 4)), sh = Math.max(4, Math.round(h / 4)), c = document.createElement('canvas'); c.width = sw; c.height = sh; const g = c.getContext('2d', { willReadFrequently: true });
      const r = []; for (const t of ts) { const cv = window.renderAt(t); g.clearRect(0, 0, sw, sh); g.drawImage(cv, x, y, w, h, 0, 0, sw, sh); const d = g.getImageData(0, 0, sw, sh).data, a = new Array(sw * sh); for (let k = 0; k < a.length; k++) a[k] = .299 * d[k * 4] + .587 * d[k * 4 + 1] + .114 * d[k * 4 + 2]; r.push(a); }
      window.KAM_SABIT = null; return r; }, { i, e, ts, id: L[i].id });
    const en = [0]; for (let k = 1; k < fr.length; k++) { let s = 0; for (let j = 0; j < fr[k].length; j++) s += Math.abs(fr[k][j] - fr[k - 1][j]); en.push(s / fr[k].length); }
    const cut = L[i].at; const tb0 = Math.max(e.t - .8, cut + .04), base = [];
    ts.forEach((t, k) => { if (k > 0 && t >= tb0 && t <= e.t - .2 && ts[k - 1] >= cut) base.push(en[k]); });
    const med = base.length ? base.slice().sort((a, b) => a - b)[base.length >> 1] : 0, mad = base.length ? base.map(v => Math.abs(v - med)).sort((a, b) => a - b)[base.length >> 1] * 1.4826 : 0;
    const th = med + Math.max(4 * mad, 1.5);
    let on = null; for (let k = 1; k < ts.length; k++) if (ts[k] >= e.t - .4 && ts[k - 1] >= cut - 1e-6 && en[k] > th) { on = ts[k - 1]; break; }
    let not = ''; if (e.t - cut <= .25 && e.t >= cut) { on = cut; not = 'kesme'; }
    const fark = on == null ? null : +(on - e.t).toFixed(2);
    sonuc.push({ plan: L[i].id, eylem: e.ad, t: e.t, baslangic: on, fark, tepe: +Math.max(...en.slice(12)).toFixed(2), taban: +th.toFixed(2), not, sonuc: fark == null ? 'görünmedi' : (Math.abs(fark) <= .2 || (not === 'kesme' && Math.abs(fark) <= .25)) ? 'tamam' : fark < 0 ? 'ERKEN' : 'GEÇ' });
    console.log(`${L[i].id}\t${e.ad}\t${e.t.toFixed(2)}\t${on == null ? '—' : on.toFixed(2)}\t${fark == null ? '—' : (fark >= 0 ? '+' : '') + fark.toFixed(2)}\ttepe ${Math.max(...en.slice(12)).toFixed(1)} / eşik ${th.toFixed(1)}\t${sonuc[sonuc.length - 1].sonuc} ${not}`);   // kesme sözcükten ≤ 0,25 sn önce: tamam (iyi kurgu)
  }
  const ok = sonuc.filter(s => s.sonuc === 'tamam').length, ab = sonuc.filter(s => s.fark != null).map(s => Math.abs(s.fark));
  console.log(`±0,2 içinde ${ok}/${sonuc.length}; ortalama mutlak fark ${(ab.reduce((a, b) => a + b, 0) / Math.max(1, ab.length)).toFixed(2)} sn`);
  if (out) fs.writeFileSync(out, JSON.stringify(sonuc, null, 1));
  await b.close(); srv.close();
})();
