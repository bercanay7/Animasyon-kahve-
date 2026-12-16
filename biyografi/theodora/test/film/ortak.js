// Tam film animatiği: ortak yardımcı (13 Aralık). Planlar zaman/film.js'ten (window.FILM: birleşmiş liste, gerçek sözcük zamanları).
/* Bitiş beklemesi (merkez kararı, 13 Aralık): kapanış sorusu 631,63'te biter; son kare sorudan sonra ≥ 12 sn kalır (bitiş ekranı). Ses çizelgesi değişmez, yalnız film sonu uzar. */
window.DUR = Math.max(window.DUR, 644.0);
// Kanca (P001-P010) ../kanca/sahne.js'ten gelir (pa(), ZAMAN). Oradaki küresel adlar burada da geçerli: ey, fT, katla, KIZ, KUMELER, ORTA, ORTA_IZ, IZ, celenk.
// pf(id, çiz, {eylem adı: roi [x, y, w, h]}, kam, o)
//   eylem adı: FILM'deki çapa sözcüğüyle eşlenir (ilk 4 harf, Türkçe katlanmış); çapada yoksa plan aralığındaki WORDS'ten (seyreltilmiş çapalar kamera hareketinin içinde kalır).
//   Elle zaman: {ad: [roi, 'sn']} ile plan başından saniye verilir (sözcüksüz eylem).
//   kam: [[an, {x, y, z}, eğri]]; an: 0..1 kesir (plan süresinin) | '@ad' (eylem anı) | '@ad+0.4' | '@ad-0.3'.
//   o: { tr: geçiş, ust: (ctx, st) => yazı katmanı }. Planın süresi ve bilgisi çizimde st.F ile okunur (F.sure, F.olcek, F.gecisler).
'use strict';
const OLCEK = { 'geniş': 'genis', 'orta': 'orta', 'yakın': 'yakin', 'ayrıntı': 'ayrinti', 'ters açı': 'ters' };
// sınır kaydırma (merkez kararı, Neon B–D v6): P043 `taç`tan sonra kesmeye ≥ 1,5 sn kalsın; P044'ün başından 0,3 sn alınır
const KAYDIR = { P044: .3 };
(() => { const L = window.FILM || []; for (let i = 1; i < L.length; i++) { const d = KAYDIR[L[i].id]; if (!d) continue; const a = L[i - 1], b = L[i]; a.sure = +(a.sure + d).toFixed(3); b.bas = +(b.bas + d).toFixed(3); b.sure = +(b.sure - d).toFixed(3); b.capa = b.capa.map(([w, r, k]) => [w, +(r - d).toFixed(3), k]); } })();
const FILMI = Object.fromEntries((window.FILM || []).map(f => [f.id, f]));
function pf(id, ciz, ey = {}, kam, o = {}) {
  const F = FILMI[id]; if (!F) { console.log('FILM\'de yok: ' + id); return; }
  const tr = o.tr, at = F.bas - (tr ? tr.dur : 0), off = tr ? tr.dur : 0, T = {};
  for (const [ad, v] of Object.entries(ey)) {
    const roi = Array.isArray(v[0]) ? v[0] : v, elle = Array.isArray(v[0]) ? v[1] : undefined; let s;
    if (elle !== undefined) s = +elle;
    else { const k = katla(ad), ort = w => { const a = katla(w); let i = 0; while (i < a.length && i < k.length && a[i] === k[i]) i++; return i; };   // en uzun ortak önek (ilk 4 harf çakışması: kitapta/kitabı)
      const c = F.capa.find(([w]) => katla(w) === k) || F.capa.filter(([w]) => ort(w) >= 4).sort((x, y) => ort(y[0]) - ort(x[0]))[0];
      if (c) s = c[1]; else { const w = (window.WORDS || []).find(x => x.s >= F.bas && x.s < F.bas + F.sure && katla(x.w).startsWith(k.slice(0, 4))); if (w) s = w.s - F.bas; } }
    if (s === undefined) { console.log('çapa yok ' + id + '@' + ad); s = F.sure / 2; }
    T[ad] = { s: s + off, roi }; }
  const an = a => { if (typeof a === 'number') return off + a * F.sure; const m = /^@([^+-]+)([+-][\d.]+)?$/.exec(a); return T[m[1]].s + (m[2] ? +m[2] : 0); };
  plan(id, at, OLCEK[F.olcek.split('→')[0].trim()] || 'orta', (R, st) => { st.F = F; ciz(R, st); },
    { eylem: Object.entries(T).map(([ad, x]) => ({ at: at + x.s, ad, roiW: x.roi })), kam: kam && kam.map(([a, v, e]) => ['lt:' + an(a), v, e]), tr, ust: o.ust });
}
// planın kendi süresi içinde kesir (kamera dışı yavaş akışlar için)
const pk = st => clamp((st.t - st.at) / (st.F ? st.F.sure + (st.F.bas - st.at) : 1));

// ═══ Banana açılış levhaları (merkez kararı, 15 Aralık; levha/README.md): P001–P014'ün arka planı ═══
// Levha (1344×756) en arka katmana Image olarak girer; figür, kalabalık, duman, alev, iz, vurgu, gemi, kafes motorda kalır ve üstüne çizilir.
// Kamera: levha planın kendi katman dönüşümüyle (paralaks payı p) kayar ve yaklaşır (donuk plan yok). Kâğıt dokusu, ışık havuzu ve vinyet
// motorun bitir()/son() adımında bütün kareye (levha dahil) bindirilir: büyütme yumuşaklığı örtülür, üslup birleşir.
// ?levha=0: eski görünüm (motorun kendi zemini). Ayar: { p, kat, x, y, s } → levha pikseli (u, v) dünyada (x + u·s, y + v·s).
const LEVHA_ACIK = !(typeof location !== 'undefined' && new URLSearchParams(location.search).get('levha') === '0');
const LEVHA_DOSYA = { sehir: 'sehir.jpg', liman: 'liman.jpg', oda: 'oda.jpg', hipodrom: 'hipodrom.jpg', kum: 'kum.jpg' };
const LV_M = 360;   // kenar payı (1344 tabanında levha pikseli): kamera levhanın dışını görürse kenar aynalanıp koyulaşarak uzar (boş zemin yok)
const LV_TUVAL = {};
// uzatılmış levha tuvali (bir kez, belirlenimci). o.ust: [v0, v1] üst kenar yumuşak geçiş (levha pikseli; v0'ın üstü saydam).
// o.yama: üst kenarda [u0, u1] aralıkları komşu satır parçasıyla doldurulur (Hipodrom kathisması yukarı sütun gibi uzamasın)
function lvTuval(ad, o = {}) {
  const im = KOLAJ.GOR['lv_' + ad]; if (!im) return null;
  const key = 'lvx_' + ad + '|' + (o.ust || '') + '|' + (o.yama || '') + '|' + (o.kenar || '');
  if (LV_TUVAL[key]) return key;
  // Neon açılış okuması (15 Aralık): kenar payı aynalanır (bulanık uzatma şeridi görünüyordu); levha x2 (2688×1512, Lanczos + unsharp) ise f = 2
  const f = im.width / 1344, w = im.width, h = im.height, M = Math.round(LV_M * f), c = makeCanvas(w + 2 * M, h + 2 * M), g = c.getContext('2d');
  const ayna = (sx, sy, sw, sh, dx, dy, fx, fy) => { g.save(); g.translate(dx + (fx < 0 ? sw : 0), dy + (fy < 0 ? sh : 0)); g.scale(fx, fy); g.drawImage(im, sx, sy, sw, sh, 0, 0, sw, sh); g.restore(); };
  ayna(0, 0, M, h, 0, M, -1, 1); ayna(w - M, 0, M, h, M + w, M, -1, 1); ayna(0, 0, w, M, M, 0, 1, -1); ayna(0, h - M, w, M, M, M + h, 1, -1);   // sol, sağ, üst, alt
  ayna(0, 0, M, M, 0, 0, -1, -1); ayna(w - M, 0, M, M, M + w, 0, -1, -1); ayna(0, h - M, M, M, 0, M + h, -1, -1); ayna(w - M, h - M, M, M, M + w, M + h, -1, -1);
  for (const [u0, u1] of (o.yama || [])) { const a = u0 * f, d = (u1 - u0) * f; g.drawImage(c, M + a - d, 0, d, M, M + a, 0, d, M); }   // üst payda kathisma ters dönmesin: komşu payla örtülür
  if (o.kenar === 'duz') {   // Hipodrom: aynalı pay ikinci pist okutuyordu; pay levhanın dış halkasının ortalama tonuyla düz doldurulur, levha kenarı ona 40 px'te erir
    const t = makeCanvas(w, h), tg = t.getContext('2d'); tg.drawImage(im, 0, 0); const d = tg.getImageData(0, 0, w, h).data, ort = [0, 0, 0]; let n = 0;
    for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) if (x < 8 * f || y < 8 * f || x > w - 8 * f || y > h - 8 * f) { const i = (y * w + x) * 4; ort[0] += d[i]; ort[1] += d[i + 1]; ort[2] += d[i + 2]; n++; }
    const rgb = ort.map(v => Math.round(v / n)).join(','); g.fillStyle = `rgb(${rgb})`; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, M, M);
    const e = 40 * f; for (const [x0, y0, x1, y1, rx, ry, rw, rh] of [[M + e, 0, M, 0, M, M, e, h], [M + w - e, 0, M + w, 0, M + w - e, M, e, h], [0, M + e, 0, M, M, M, w, e], [0, M + h - e, 0, M + h, M, M + h - e, w, e]]) {
      const gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, `rgba(${rgb},0)`); gr.addColorStop(1, `rgba(${rgb},1)`); g.fillStyle = gr; g.fillRect(rx, ry, rw, rh); } }
  else g.drawImage(im, M, M);
  // dış pay dışa doğru koyulaşır (aynalı yapı uzakta okunmasın; vinyetle birleşir)
  for (const [x0, y0, x1, y1, rx, ry, rw, rh] of [[M, 0, 0, 0, 0, 0, M, c.height], [w + M, 0, c.width, 0, w + M, 0, M, c.height], [0, M, 0, 0, 0, 0, c.width, M], [0, h + M, 0, c.height, 0, h + M, c.width, M]]) {
    const gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, 'rgba(40,28,18,0)'); gr.addColorStop(1, 'rgba(40,28,18,.55)'); g.fillStyle = gr; g.fillRect(rx, ry, rw, rh); }
  if (o.ust) { g.globalCompositeOperation = 'destination-in'; const gr = g.createLinearGradient(0, M + o.ust[0] * f, 0, M + o.ust[1] * f); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(0, 0, c.width, c.height); g.globalCompositeOperation = 'source-over'; }
  c.f = f; c.M = M; LV_TUVAL[key] = c; KOLAJ.GOR[key] = c; return key;
}
// levha pikseli → dünya
const lvXY = (o, u, v) => [o.x + u * o.s, o.y + v * o.s];
const lvPoly = (o, pts) => YOL.poly(pts.map(([u, v]) => lvXY(o, u, v)));
// taşma ölçümü (denetim için): kameranın bu katmanda gördüğü dünya dikdörtgeni levhanın kendi sınırını kaç px aşıyor (uzatma payı görünüyor mu)
window.LV_TASMA = {};
function lvTasma(st, o, im) { const c = kamera(st), p = o.p ?? 1, zk = 1 + (c.z - 1) * p, xk = W / 2 + (c.x - W / 2) * p, yk = H / 2 + (c.y - H / 2) * p;
  const f = im.width / 1344, g = [xk - W / 2 / zk, yk - H / 2 / zk, xk + W / 2 / zk, yk + H / 2 / zk], b = [o.x, o.y, o.x + 1344 * o.s, o.y + im.height / f * o.s];
  window.LV_BUYUTME = window.LV_BUYUTME || {}; window.LV_BUYUTME[st.id] = Math.max(window.LV_BUYUTME[st.id] || 0, +(o.s / f * zk).toFixed(2));   // ekran px / levha px (x2 tabanında)
  const d = [b[0] - g[0], b[1] - g[1], g[2] - b[2], g[3] - b[3]].map(v => Math.max(0, Math.round(v * zk))), e = window.LV_TASMA[st.id] || [0, 0, 0, 0];
  window.LV_TASMA[st.id] = e.map((v, i) => Math.max(v, d[i])); }   // [sol, üst, sağ, alt] ekran px
// levhayı çiz: false dönerse (levha=0 ya da görsel yok) sahne eski zeminini çizer
function levha(R, st, ad, o) {
  if (!LEVHA_ACIK) return false; const key = lvTuval(ad, o); if (!key) return false; const im = KOLAJ.GOR['lv_' + ad], c = KOLAJ.GOR[key];
  R.kat(o.kat ?? 0, o.p ?? 1, 0);
  const k = o.s / c.f, dx = o.x - c.M * k, dy = o.y - c.M * k, dw = c.width * k, dh = c.height * k;   // ayarlar 1344 tabanında; x2 levha yarı ölçekle çizilir
  R.resim(key, null, YOL.rect(dx, dy, dw, dh), [dx, dy, dw, dh]);
  lvTasma(st, o, im); return true;
}
// Levha ayarları: plan → mekân. Dünya koordinatları motorun eski setiyle hizalı (ufuk, zemin, pist ve tribün çizgisi figürlerin bastığı yerde).
const LV = {
  P001: { p: .65, x: -48, y: 0, s: 1.5 },                              // şehir: zemin çizgisi y ≈ 810 (kalabalık kademeleri 840 ve 1010'da önünde)
  P002: { p: 1, x: -60, y: 20, s: 1920 / 1344 },                      // liman: rıhtım üst kenarı ≈ 899, x ≥ 1147 (iskele `hazır`da buraya iner); kıyı ≈ 599
  P008: { p: .35, x: 0, y: 112, s: 1.6, ust: [0, 110] },              // liman yakın: kıyı ≈ 760; rıhtım kadraj altında; üst kenar motorun gökyüzüne yumuşak geçer
  P003: { p: .6, x: 32, y: -135, s: 1.5 },                            // oda: duvar dibi 690 → 900 (figür tabanı 870–905); pencere ≈ 1037–1465
  P005: { p: .5, x: -339, y: -204, s: 1.6 },                          // oda, pencere ortada (≈ 733–1189)
  P006: { p: .5, x: -90, y: -216, s: 1.895 },                         // oda, pencere yakın (≈ 1180–1720)
  HIPO: { x: 83.5, y: 197, s: 1.217, kenar: 'duz' },            // Hipodrom tepeden: pist, spina, dikilitaş, havuz ve kathisma HIPO.G ile çakışık
};
// ── şehir (P001): yangın ve duman çatı hattının ARKASINDA (gök bölgesine kırpılır); `yanıyor`da orta yapının çatısı içe çöker ──
const LV_CATI = [[-400, -400], [1744, -400], [1744, 280], [1344, 280], [1250, 280], [1240, 300], [1200, 300], [1200, 290], [1060, 290], [1050, 248], [740, 248], [735, 296], [770, 292], [640, 298], [540, 298], [530, 300], [330, 300], [320, 288], [200, 288], [180, 300], [175, 284], [0, 284], [-400, 284]];
function LV_sehir(R, t, o, cok) {
  const X = (u, v) => lvXY(o, u, v), yb = X(0, 300)[1];
  R.kat(1, o.p, 0); R.klipYol(lvPoly(o, LV_CATI));
  for (const [u0, u1, h, tt] of [[-160, 260, 200, 1], [500, 900, 250, 2], [1060, 1500, 190, 3]]) yanginY(R, X(u0, 0)[0], X(u1, 0)[0], yb + 10, h, t, tt);
  BIZ.duman(R, X(200, 0)[0], yb + 40, 1.3, t, 11); BIZ.duman(R, X(1100, 0)[0], yb + 20, 1.5, t, 12);
  R.klipBitir();
  // orta yapının alınlığı (levhada tepe 770,292; saçak 625/915,335): `yanıyor`da sırt içe göçer, boşlukta kor, kıvılcım bulutu
  R.kat(2, o.p, .6); if (cok > 0) { const T = X(770, 293), c = cok;
    // göçen çatı: üst kenar levhadaki alınlık hattı, alt kenar kırık ve yamuk (simetrik V, baklava ya da yüz okunmasın); delikten alev dilleri çıkar
    const alt = [X(836, 312), X(826, 313 + 5 * c), X(806, 311 + 12 * c), X(786, 316 + 17 * c), X(764, 312 + 14 * c), X(746, 315 + 8 * c), X(728, 312 + 4 * c), X(712, 309)];
    R.koyu(YOL.poly([T, ...alt]), { pay: 3, payA: .35 });
    R.klipYol(YOL.poly([X(560, -300), X(980, -300), X(980, 340), X(915, 335), ...alt, X(625, 335), X(560, 340)])); yanginY(R, X(722, 0)[0], X(826, 0)[0], X(0, 318)[1], 150 * c, t, 13, .9 * c); R.klipBitir();   // alev yalnız çatının üstünde
    const rk = rng(5); for (let i = 0; i < 40; i++) { const u = clamp(cok * 1.3 - rk() * .3), a = -Math.PI / 2 + (rk() - .5) * 1.8, d = u * (120 + rk() * 260); if (u <= 0) continue;
      R.ates(YOL.ell(T[0] + Math.cos(a) * d, T[1] + Math.sin(a) * d - u * 80, 4 * (1 - u * .5), 4 * (1 - u * .5)), 1, { a: 1 - u * .8 }); } }
  R.kat(3, o.p, 0); BIZ.duman(R, X(900, 0)[0], X(0, 262)[1], .7, t, 4); if (cok > 0) BIZ.duman(R, X(770, 0)[0], X(0, 300)[1], .8 * cok, t, 6);   // eski bazilikanın (kubbesiz) tüten çatısı; çöken yapının dumanı
}
// ── liman (P002, P008): uzak yangın ve duman deniz surlarının arkasında (sur üst hattı levhada ≈ 345) ──
function LV_limanYangin(R, t, o, ates, dumanlar = []) { const yb = lvXY(o, 0, 345)[1];
  R.kat(1, o.p, 0); R.klipYol(YOL.rect(-1200, -1200, 4400, yb + 1200));
  for (const [a, b, hh, tt] of ates) yanginY(R, a, b, yb + 10, hh, t, tt);
  for (const [x, s, tt] of dumanlar) BIZ.duman(R, x, yb + 20, s, t, tt);
  R.klipBitir(); R.sis(o.sis ?? .35, '190,170,140'); }   // uzak yangın eski sahnedeki gibi havayla açılır
// ── oda (P003, P005, P006): levhanın kemerli penceresine solmuş yanan şehir (gri alev), üç küçük gemi, duman; pervaz levhada ──
// pencere iç ağzı levhada u 670–955, kemer tepesi v 130, eşik v 595; içte şehir çatıları v ≈ 335, deniz v ≈ 450–595
function LV_pencere(R, t, o, w = {}) { const [x0, y0] = lvXY(o, 670, 130), [x1, y1] = lvXY(o, 955, 595), ww = x1 - x0, zy = lvXY(o, 0, 338)[1], dz = lvXY(o, 0, 520)[1];
  const kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + ww / 2); q.arc(x0 + ww / 2, y0 + ww / 2, ww / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  // merkez incelemesi (15 Aralık): "konseyde, şehir yanıyor": pencere içindeki levha bir ton koyulur (gök dumanla kararmış), alev opak ve sıcak, çatı hattının ARKASINDAN yükselir
  R.kat(0, o.p, 0); R.klipYol(kl); R.ton(YOL.rect(x0 - 50, y0 - 50, ww + 100, zy - y0 + 50), .18, .45, { kenar: false }); R.ton(YOL.rect(x0 - 50, zy, ww + 100, y1 - zy + 50), .3, .2, { kenar: false }); R.klipBitir();
  R.kat(1, o.p, 0); R.klipYol(YOL.P(q => { q.moveTo(x0, zy + 6); q.lineTo(x0, y0 + ww / 2); q.arc(x0 + ww / 2, y0 + ww / 2, ww / 2, Math.PI, 0); q.lineTo(x1, zy + 6); q.closePath(); }));
  const h = y1 - y0; for (const [a, b, hh, tt] of [[-.05, .38, .3, 4], [.3, .62, .22, 6], [.55, 1.02, .34, 5]]) yanginY(R, x0 + ww * a, x0 + ww * b, zy + 8, h * hh, t, tt);
  if (w.duman !== false) { BIZ.duman(R, x0 + ww * (w.dumanX ?? .2), zy, .32, t, 7); BIZ.duman(R, x0 + ww * .78, zy, .28, t, 8); }
  R.klipBitir();
  if (w.gemi !== false) { R.klipYol(kl); R.ton(YOL.rect(x0 - 20, dz - 6, ww + 40, y1 - dz + 30), .42, .8, { kenar: false }); for (let i = 0; i < 6; i++) okre(R, YOL.ell(x0 + ww * (.15 + i * .14), dz + 14 + (i % 3) * 18, ww * .05, 1.6), .5);   // Neon: gemi su düzleminde dursun (koyu deniz bandı + yansıma çizgileri)
    for (const [u, gs] of [[.25, .16], [.5, .2], [.74, .17]]) GEMI.ciz(R, x0 + ww * u, dz, ww * gs * .5, t, { pay: 2, f: -1, yelkenV: .42, gevsek: .6 }); R.klipBitir(); } }
// ── Hipodrom tepeden (P007a, P007b, P009): levha pist, tribün basamakları, spina, dikilitaş, havuz, kathisma; motor yalnız tribün kalabalığını çizer (HIPO.tepe'nin kalabalık bölümü) ──
function LV_tepe(R, st, t, o = {}) {
  const lo = { ...LV.HIPO, p: o.p1 ? 1 : (o.p ?? .6) }; if (!levha(R, st, 'hipodrom', lo)) { HIPO.tepe(R, t, o); return; }
  if (o.tribun === 'yok') return;   // kapak B: boş tribün
  const g = { ...HIPO.G, ...(o.g || {}) }, kx = o.locaX ?? g.cx + 60;
  R.kat(3, lo.p, o.tribun === 'soluk' ? 0 : .5);
  const fig = [], s0 = o.figS ?? 7;
  for (let k = 0; k < 6; k++) for (const yan of ['arka', 'kavis', 'on']) { if (k >= 4 && (o.ekSira ?? 1) < (k === 4 ? .1 : .55)) continue;
    for (const F of figurSirasi(HIPO.siraPts(k, yan, g), s0 * (yan === 'on' ? 1.15 + k * .06 : 1 - k * .03), 100 + k * 7 + (yan === 'arka' ? 0 : yan === 'on' ? 50 : 90), { sik: 2.0 + ((k * 7 + 3) % 4) * .3, yj: 1.1, bas: true, bosluk: .26, kol: .05 })) { if (yan === 'arka' && Math.abs(F.x - kx) < 90) continue; fig.push(F); } }
  if (o.tribun === 'soluk') { for (const F of fig) R.ton(F.P, .4, 1, { kenar: false }); R.sis(.42, '214,198,170'); }
  else for (const F of fig) R.ton(F.P, o.tribunV != null ? o.tribunV - .08 : .2, 1, { kenar: false });   // levhanın basamakları motorunkinden koyu: soluk kalabalık bir ton koyulaşır (görünür kalsın)
}
// ── Hipodrom kum düzeyi (P010–P013): levha tribün (sütunlu galeri, basamaklar, merdiven), kemer kapılı arena duvarı ve kum; motor yalnız tribündeki baş sıralarını çizer ──
// basamak çizgileri levhada v 128..228 (20 px arayla); merdivenler u ≈ 240–315, 495–555, 790–850, 1025–1100 (orada kimse oturmaz). Kum çizgisi v 325 → zy.
const LV_MERDIVEN = [[240, 315], [495, 555], [790, 850], [1025, 1100]];
const lvKum = zy => ({ p: .3, x: 0, y: zy - 325 * 1920 / 1344, s: 1920 / 1344 });
function lvTribunSira(o, n = 6, v0 = 128, dv = 20) { return Array.from({ length: n }, (_, k) => lvXY(o, 0, v0 + k * dv)[1]); }
const lvMerdivende = (o, x) => LV_MERDIVEN.some(([a, b]) => x > lvXY(o, a, 0)[0] && x < lvXY(o, b, 0)[0]);
function LV_kumDuzey(R, st, t, o = {}) { const zy = o.zy ?? 640, lo = lvKum(zy); if (!levha(R, st, 'kum', lo)) { HIPO.kumDuzey(R, t, o); return false; }
  R.kat(0, lo.p, 0); R.ton(YOL.rect(-1200, zy + 4, 4400, 2000), .6, .3, { kenar: false });   // kum bir ton koyulur: açık iz (Sabit 4) ve temas gölgeleri eski kum kadar okunsun
  const sisB = YOL.rect(-1200, -1200, 4400, zy + 1204); R.dolgu(sisB, 'rgba(214,198,170,.45)');   // C6 #1 (merkez incelemesi): tribün bandı kâğıda doğru %45 sis; kemer ve merdiven arka planda
  if (o.tribun === 'yok') return true;
  const fig = [];   // levhayla aynı katman (katman 1 sahnelerde iz katmanı: sis onu da soldururdu); soluk = saydam ton
  lvTribunSira(lo).forEach((y, k) => { for (const F of figurSirasi([[-700, y], [2700, y]], 8 + k * .6, 300 + k, { sik: 1.8, yj: .3, bas: true, bosluk: .05 })) if (!lvMerdivende(lo, F.x)) fig.push(F); });   // dolu baş-omuz sıraları, her basamakta bir sıra
  if (o.tribun === 'soluk') for (const F of fig) R.ton(F.P, .4, .8, { kenar: false });   // dolu ama soluk ve uzak (eski: ton .36 + sis .5 ≈ açık gri-kahve baş)
  else R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 });
  return true; }
// ── P014 tribün önden: levha (galeri, basamaklar, kapılı duvar, kum) motorun tribün duvarının üstüne; üst kenar şehir siluetine yumuşak geçer ──
LV.P014 = { kat: 1, p: .45, x: 960 - 672 * 2.4, y: 80, s: 2.4, ust: [0, 40] };
