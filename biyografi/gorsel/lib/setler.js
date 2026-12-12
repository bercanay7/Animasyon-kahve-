// setler.js: biyografi kolaj seti kitaplığı (Tur 2). Ressamdan bağımsız: R.ton / R.koyu / R.vurgu / R.acik / R.cizgi / R.yazi.
// Kolaj kimliği: belge zemini (silik el yazısı satırları), damga (yer/yıl: zaman ve yer kimliği tek kısa ekran yazısı), pencere gün/gece döngüsü (kısa zaman sıçraması).
'use strict';
const BSET = (() => {
  const P = YOL;
  // kişi parçalarını çiz (dönüştürülmüş figür için)
  function parca(R, k) { if (k.arka && k.arka.l.length) (R.vurguAlt || R.vurgu)(k.arka); R.koyu(k.koyu); if (k.acik.l.length) R.acik(k.acik, Math.max(2, (k.boy || 400) * .005)); if (k.vurgu.l.length) R.vurgu(k.vurgu); }
  // belge zemini: silik satırlar + el yazısı karalaması (okunmaz; uydurma metin yok). a: görünürlük
  function belge(R, x, y, w, h, o = {}) { const r = rng(o.tohum || 3), lh = o.lh || 46, a = o.a ?? .22;
    for (let yy = y + lh; yy < y + h; yy += lh) { R.cizgi(P.poly([[x, yy], [x + w, yy]], false), 1.5, o.v ?? .3, a * .6);
      const pts = []; let xx = x + 30 + r() * 40; const son = x + w - 40 - r() * w * .3; while (xx < son) { pts.push([xx, yy - 10 + Math.sin(xx * .07 + yy) * 7 + (r() - .5) * 6]); xx += 10 + r() * 8; } if (pts.length > 2) R.cizgi(P.sp(pts, false, .6), 2.2, o.v ?? .3, a); } }
  // damga: yer/yıl (ör. "PRAG · 1600'LER"). t: plan içi ilerleme; vurma anı ta (mutlak). Basılırken büyükten oturur (0,18 sn), mürekkep düzensiz, hafif eğik.
  function damga(R, s, x, y, t, ta, o = {}) {
    const u = clamp((t - ta) / .18); if (u <= 0) return; const sc = lerp(1.35, 1, E.out2(u)), px = o.px || 64, rot = o.rot ?? -.05, v = o.v ?? .12;
    const w = s.length * px * .52 + px * 1.2, h = px * 1.55;
    const kx = x, ky = y; const R2 = ([a, b]) => [kx + (a * Math.cos(rot) - b * Math.sin(rot)) * sc, ky + (a * Math.sin(rot) + b * Math.cos(rot)) * sc];
    const cer = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(R2);
    R.cizgi(P.poly(cer), 5 * sc, v, .9 * u); R.cizgi(P.poly([[-w / 2 + 10, -h / 2 + 10], [w / 2 - 10, -h / 2 + 10], [w / 2 - 10, h / 2 - 10], [-w / 2 + 10, h / 2 - 10]].map(R2)), 2 * sc, v, .7 * u);
    R.yazi(s, x, y + 2, px * sc, v, { font: `400 ${Math.round(px * sc)}px "Bebas Neue"`, rot, a: u, vurgu: o.vurgu });
  }
  // gökyüzü kâğıdı + bulut (kâğıt kenarlı)
  function gok(R, t, v0 = .62, v1 = .84) { R.tonGrad(P.rect(-600, -600, 3200, 1500), v0, v1, -100, 800); }
  // saray iç: taş duvar bloğu, iki yüksek kemerli pencere (ışık), duvar halısı (desensiz: hale/haç okunmasın)
  function sarayIc(R, t, o = {}) {
    R.ton(P.rect(-400, -400, 2800, 1800), .5, 1, { kenar: false });
    for (let i = 0; i < 9; i++) for (let j = 0; j < 7; j++) R.ton(P.rect(-200 + i * 280 + (j % 2) * 140, -60 + j * 150, 264, 138), .46 + ((i * 7 + j * 3) % 5) * .012);
    for (const x of [380, 1340]) { R.ton(P.P(q => { q.moveTo(x, 640); q.lineTo(x, 260); q.arc(x + 100, 260, 100, Math.PI, 0); q.lineTo(x + 200, 640); q.closePath(); }), .8);
      R.cizgi(P.poly([[x + 100, 170], [x + 100, 640]], false), 8, .3); }
    R.ton(P.rect(-400, 860, 2800, 600), .34);
    if (o.hali) { R.ton(P.rect(760, 160, 380, 520), .26); R.ton(P.rect(780, 180, 340, 480), .34); }
  }
  // taht: yüksek sırtlık (düz, hilal/haç yok), oturak, iki yan kol
  function taht(R, x, y, s = 1) { R.ton(P.poly([[x - 140 * s, y], [x - 140 * s, y - 560 * s], [x - 100 * s, y - 600 * s], [x + 20 * s, y - 600 * s], [x + 40 * s, y - 560 * s], [x + 40 * s, y]]), .2);
    R.ton(P.rect(x - 150 * s, y - 280 * s, 330 * s, 50 * s), .16); R.ton(P.rect(x + 150 * s, y - 280 * s, 26 * s, 280 * s), .16); }
  // masa + kâğıt + mürekkep hokkası
  function masa(R, x, y, w = 520) { R.ton(P.rect(x - w / 2, y, w, 30), .22); R.ton(P.rect(x - w / 2 + 20, y + 30, 26, 260), .22); R.ton(P.rect(x + w / 2 - 46, y + 30, 26, 260), .22); }
  // pencere: gün/gece döngüsü. gece 0..1; dışarıda gök tonu
  function pencere(R, x, y, w, h, gece) { R.ton(P.rect(x - 14, y - 14, w + 28, h + 28), .2); R.ton(P.rect(x, y, w, h), lerp(.86, .14, gece), 1, { kenar: false });
    R.cizgi(P.poly([[x + w / 2, y], [x + w / 2, y + h]], false), 8, .2); R.cizgi(P.poly([[x, y + h * .45], [x + w, y + h * .45]], false), 8, .2); }
  // yatak: başlık + şilte + yorgan; yorgan figürün alt yarısını örter (uzanan beden ceset okunmasın: figür yastığa yarı oturur)
  function yatak(R, x, y, w = 640) { R.ton(P.rect(x - w / 2 - 30, y - 330, 40, 430), .18); R.ton(P.rect(x - w / 2, y - 60, w, 80), .3); R.ton(P.rect(x - w / 2, y + 20, 30, 80), .18); R.ton(P.rect(x + w / 2 - 30, y + 20, 30, 80), .18); }
  // yorgan kalçadan ayak ucuna kadar örter ve yatak eteğiyle yere iner (yorgan altındaki bacak görünmez)
  function yorgan(R, x, y, w = 640, kab = 0) { R.ton(P.sp([[x - w / 2 - 10, y - 60 - kab * 30], [x - w / 2 + 240, y - 120 - kab * 20], [x + w / 2 - 40, y - 96], [x + w / 2 + 14, y - 50], [x + w / 2 + 10, y + 40], [x - w / 2 - 20, y + 40]], true, .7), .74);
    R.ton(P.rect(x - w / 2 - 20, y + 30, w + 30, 60), .62); }   // kısa etek, ayaklar görünür (yere inen etek sanduka okundu)
  return { parca, belge, damga, gok, sarayIc, taht, masa, pencere, yatak, yorgan };
})();

// Tur 1 setleri (sahne_tur1.js'ten taşındı): bulutlar, Prag tepesi, oda, masa, mum, el yazısı satırı, çağ zeminleri
const SET = (() => {
  const P = YOL;
  const r0 = rng(7);
  // bulut şeridi: yumuşak, uzun; zamanla kayar
  function bulutlar(R, t, y, n, v, hiz = 8, tohum = 3) { const r = rng(tohum); for (let i = 0; i < n; i++) { const x = ((r() * 2600 + t * hiz * (.6 + r() * .6)) % 2600) - 340, w = 260 + r() * 340, h = 30 + r() * 30, yy = y + r() * 160;
    R.ton(P.sp([[x, yy], [x + w * .3, yy - h], [x + w * .65, yy - h * .7], [x + w, yy], [x + w * .5, yy + h * .3]]), v); } }
  // Prag tepesi: sur, saray kanadı, sivri kuleler (haçsız), sağda hapis kulesi (dikdörtgen, mazgallı, tek yüksek pencere)
  function prag(R, o = {}) {
    const zy = o.zy ?? 700;
    R.ton(P.sp([[-300, zy + 60], [200, zy - 40], [700, zy - 90], [1200, zy - 70], [1700, zy - 30], [2300, zy + 40], [2300, 1400], [-300, 1400]]), .26);   // tepe
    // saray kanadı: uzun yatay blok, pencere sırası
    R.ton(P.rect(380, zy - 260, 760, 190), .2); for (let i = 0; i < 16; i++) R.ton(P.rect(410 + i * 46, zy - 220, 14, 26), .62);
    R.ton(P.poly([[360, zy - 258], [1160, zy - 258], [1110, zy - 300], [410, zy - 300]]), .16);
    // katedral sivrileri (haçsız)
    for (const [x, h, w] of [[720, 330, 70], [830, 300, 62]]) { R.ton(P.rect(x - w / 2, zy - 260 - h * .55, w, h * .55), .14); R.ton(P.poly([[x - w / 2 - 6, zy - 260 - h * .55], [x, zy - 260 - h], [x + w / 2 + 6, zy - 260 - h * .55]]), .12); }
    // hapis kulesi (Daliborka gibi yuvarlak değil; dik dikdörtgen + mazgal)
    const kx = o.kx ?? 1420, kw = 150, kh = 420;
    R.ton(P.rect(kx - kw / 2, zy - kh - 40, kw, kh + 60), .12);
    for (let i = 0; i < 5; i++) R.ton(P.rect(kx - kw / 2 + i * 33, zy - kh - 70, 20, 34), .12);
    return { kx, kw, kh, zy, pencere: [kx - 24, zy - kh + 30, 48, 84], kapi: [kx - 30, zy - 40, 60, 80] };
  }
  // oda: arka duvar, sol kapı, sağ masa + mum + kâğıtlar, yüksek pencere
  function oda(R, t) {
    R.ton(P.rect(-200, -200, 2400, 1500), .62);
    R.ton(P.rect(-200, 820, 2400, 600), .44);                         // döşeme
    R.ton(P.rect(1240, 170, 230, 330), .2); R.ton(P.rect(1252, 182, 206, 306), .36);   // pencere (gece)
    R.cizgi(P.poly([[1355, 182], [1355, 488]], false), 8, .2); R.cizgi(P.poly([[1252, 335], [1458, 335]], false), 8, .2);
    R.ton(P.rect(130, 260, 250, 570), .3); R.ton(P.rect(150, 280, 210, 550), .18);    // kapı (açık, karanlık koridor)
    // raf ve kitaplar
    R.ton(P.rect(1560, 300, 300, 18), .3); for (let i = 0; i < 9; i++) R.ton(P.rect(1572 + i * 30, 300 - 60 - (i % 3) * 14, 22, 60 + (i % 3) * 14), .2 + (i % 2) * .1);
  }
  function masa(R, x, y) { R.ton(P.rect(x - 230, y, 460, 26), .24); R.ton(P.rect(x - 210, y + 26, 24, 250), .24); R.ton(P.rect(x + 186, y + 26, 24, 250), .24); }
  function mum(R, x, y, t) { R.ton(P.rect(x - 9, y - 70, 18, 70), .92); const fl = Math.sin(t * 13) * 2 + Math.sin(t * 7.3) * 1.5; R.vurgu(P.sp([[x, y - 112 + fl], [x + 9, y - 84], [x, y - 72], [x - 9, y - 84]])); R.isik && R.isik(x, y - 90, 240, .35); }
  // el yazısı satırları (okunmaz karalama; uydurma metin yok)
  function yaziSatir(R, x, y, w, n, v = .25, tohum = 1, lh = 34) { const r = rng(tohum); for (let k = 0; k < n; k++) { const pts = []; let xx = x; const ww = w * (.7 + r() * .3);
    while (xx < x + ww) { pts.push([xx, y + k * lh + Math.sin(xx * .09 + k) * 5 + (r() - .5) * 4]); xx += 9 + r() * 6; } R.cizgi(P.sp(pts, false, .6), 3, v); } }
  // çağ zeminleri (P5 zaman şeridi): genişlik 1920'lik pano, x0 kaydırma
  function cag(R, ad, x0) {
    const zy = 860;
    if (ad === '1601') { R.ton(P.rect(x0, -100, 1920, 1300), .7); for (let i = 0; i < 7; i++) { const x = x0 + 60 + i * 270, h = 300 + (i * 97 % 160); R.ton(P.rect(x, zy - h, 200, h), .42 - (i % 2) * .08); R.ton(P.poly([[x - 10, zy - h], [x + 100, zy - h - 140], [x + 210, zy - h]]), .3); for (let j = 0; j < 3; j++) R.ton(P.rect(x + 40 + j * 50, zy - h + 60, 18, 40), .78); } }
    if (ad === '1816') { R.ton(P.rect(x0, -100, 1920, 1300), .66); R.ton(P.rect(x0, 210, 1920, 60), .4); R.ton(P.poly([[x0 + 260, 210], [x0 + 960, 60], [x0 + 1660, 210]]), .46);
      for (let i = 0; i < 9; i++) { const x = x0 + 150 + i * 205; R.ton(P.rect(x, 270, 64, zy - 270), .5); R.ton(P.rect(x - 12, 270, 88, 24), .38); R.ton(P.rect(x - 12, zy - 30, 88, 30), .38); } }
    if (ad === '1870') { R.ton(P.rect(x0, -100, 1920, 1300), .58); for (let i = 0; i < 4; i++) { const x = x0 + 120 + i * 480; R.ton(P.rect(x, 120, 380, zy - 120), .46); for (let j = 0; j < 3; j++) for (let k = 0; k < 2; k++) R.ton(P.rect(x + 50 + k * 170, 180 + j * 190, 110, 130), .7);
      R.cizgi(P.poly([[x - 20, 330], [x + 400, 330]], false), 6, .2); }
      for (let i = 0; i < 4; i++) { const x = x0 + 360 + i * 480; R.ton(P.rect(x - 6, 420, 12, zy - 420), .14); R.ton(P.poly([[x - 26, 420], [x + 26, 420], [x + 18, 370], [x - 18, 370]]), .14); } }
    R.ton(P.rect(x0, zy, 1920, 400), .3);
  }
  return { bulutlar, prag, oda, masa, mum, yaziSatir, cag };
})();

// ── Tur 3: 6. yüzyıl Konstantinopolis (Theodora sınaması) ve 1920'ler sahnesi ──
// Doğru bilgi: 532'de bugünkü kubbeli Ayasofya YOK (537'de tamamlandı; eskisi ahşap çatılı bazilikaydı ve Nika isyanında yandı).
// Bu yüzden siluette büyük kubbe çizilmez: Hipodrom (kavisli uç, kemerler, Theodosius dikilitaşı, 390), bazilika çatıları, Konstantin sütunu.
// Hassasiyet: binalarda haç yok; alevler biçim oluşturmaz (yüz, el, hilal); duman koyu ama kan rengi değil (tek vurgu rengi dışında renk yok).
const BIZ = (() => {
  const P = YOL;
  // alev: açık kâğıttan kesilmiş dil (vurgu değil, ton .92); t ile kıpırdar; tohumlu
  function alev(R, x, y, s, t, tohum = 1, v = .93) {
    const r = rng(tohum), n = 3 + Math.floor(r() * 2);
    for (let i = 0; i < n; i++) { const dx = (i - (n - 1) / 2) * 34 * s, h = (110 + r() * 90) * s * (1 + .18 * Math.sin(t * (6 + r() * 4) + i * 2)), sw = Math.sin(t * 5 + i + tohum) * 14 * s;
      R.ton(P.sp([[x + dx - 26 * s, y], [x + dx - 18 * s, y - h * .45], [x + dx + sw, y - h], [x + dx + 16 * s, y - h * .5], [x + dx + 26 * s, y]], true, .9), v - i % 2 * .05); }
  }
  // duman sütunu: koyu kâğıt şeritleri yukarı akar
  function duman(R, x, y, s, t, tohum = 2) { const r = rng(tohum); for (let i = 0; i < 6; i++) { const u = ((t * .18 + i / 6 + r() * .1) % 1), yy = y - u * 620 * s, ww = (80 + u * 220) * s, xx = x + Math.sin(u * 4 + i) * 40 * s + u * 120 * s;
    const rr = rng(tohum * 7 + i); R.ton(P.sp(Array.from({ length: 9 }, (_, j) => { const a = j / 9 * TAU, q = .7 + rr() * .5; return [xx + Math.cos(a) * ww * q, yy + Math.sin(a) * ww * .45 * q]; }), true, .9), .22 + u * .12, 1 - u * .6, { kenar: u < .7 }); } }   // düzensiz bulut (yumurta yığını okunmasın)
  // şehir: Hipodrom (sağda, kavisli uç + kemer sırası), dikilitaş, bazilikalar (yanan), sütun; deniz şeridi
  function sehir(R, t, o = {}) {
    const zy = o.zy ?? 720;
    R.ton(P.rect(-400, zy - 10, 2800, 40), .36);   // deniz/sur hattı
    // bazilika çatıları (üçgen alınlık + uzun gövde)
    for (const [x, w, h] of [[180, 380, 150], [640, 300, 120], [1020, 420, 170]]) { R.ton(P.rect(x, zy - h, w, h), .22); R.ton(P.poly([[x - 16, zy - h], [x + w / 2, zy - h - 70], [x + w + 16, zy - h]]), .18);
      for (let i = 0; i < Math.floor(w / 46); i++) R.ton(P.P(q => { const xx = x + 20 + i * 46; q.moveTo(xx, zy - h + 90); q.lineTo(xx, zy - h + 50); q.arc(xx + 12, zy - h + 50, 12, Math.PI, 0); q.lineTo(xx + 24, zy - h + 90); q.closePath(); }), .5); }
    // Hipodrom: uzun kemerli duvar + sağda kavisli uç (sphendone)
    const hx = 1440; R.ton(P.rect(hx, zy - 150, 560, 150), .26); for (let i = 0; i < 11; i++) R.ton(P.P(q => { const xx = hx + 18 + i * 50; q.moveTo(xx, zy - 20); q.lineTo(xx, zy - 100); q.arc(xx + 16, zy - 100, 16, Math.PI, 0); q.lineTo(xx + 32, zy - 20); q.closePath(); }), .56);
    // dikilitaş (Theodosius, 390) ve sütun
    R.ton(P.poly([[1598, zy - 150], [1606, zy - 360], [1614, zy - 392], [1622, zy - 360], [1630, zy - 150]]), .16);   // dikilitaş: ince, sivri uçlu (baca okunmasın)
    R.ton(P.rect(898, zy - 360, 34, 360), .2); R.ton(P.poly([[884, zy - 360], [946, zy - 360], [936, zy - 380], [894, zy - 380]]), .2);   // sütun + başlık
    R.ton(P.sp([[905, zy - 380], [903, zy - 420], [912, zy - 440], [922, zy - 420], [926, zy - 380]], true, .8), .16);   // tepede heykel (küçük dik siluet; kol kalkık değil)
  }
  // 532 saray kapısı: kemerli geçit; iki yanda muhafız yeri
  function kapi(R, x, y, w = 360, h = 560) { R.ton(P.rect(x - w / 2 - 120, y - h - 140, w + 240, h + 140), .34); R.ton(P.P(q => { q.moveTo(x - w / 2, y); q.lineTo(x - w / 2, y - h + w / 2); q.arc(x, y - h + w / 2, w / 2, Math.PI, 0); q.lineTo(x + w / 2, y); q.closePath(); }), .1); }
  return { alev, duman, sehir, kapi };
})();
// 1920'ler sahne ve afiş
const SAHNE = (() => {
  const P = YOL;
  function sahne(R, t, perde = 0) {   // perde: 0 açık .. 1 kapalı
    R.ton(P.rect(-400, -400, 2800, 1800), .14, 1, { kenar: false });
    R.ton(P.rect(160, 80, 1600, 760), .3);                           // sahne boşluğu (arka perde)
    R.ton(P.rect(-400, 840, 2800, 60), .5);                          // sahne kenarı
    for (let i = 0; i < 16; i++) R.ton(P.ell(220 + i * 100, 862, 26, 10), .92, 1, { kenar: false });   // ışık sırası (rampa)
    const w = 820 * perde; R.ton(P.rect(160, 40, w, 820), .22); R.ton(P.rect(1760 - w, 40, w, 820), .22);   // perde kanatları
    for (let i = 0; i < 8; i++) { R.cizgi(P.poly([[160 + w * i / 8, 40], [160 + w * i / 8, 860]], false), 3, .14); R.cizgi(P.poly([[1760 - w * i / 8, 40], [1760 - w * i / 8, 860]], false), 3, .14); }
    R.ton(P.rect(100, 0, 1720, 70), .18);                            // üst saçak
  }
  function afis(R, x, y, w, h, ad, u, o = {}) {   // u: yapıştırılma ilerlemesi (0..1); ad yazısı o.adU ile belirir
    if (u <= 0) return; const sc = lerp(1.12, 1, E.out3(u)), rot = o.rot ?? -.03;
    const c = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(([a, b]) => [x + (a * Math.cos(rot) - b * Math.sin(rot)) * sc, y + (a * Math.sin(rot) + b * Math.cos(rot)) * sc]);
    R.ton(P.poly(c), .9); R.ton(P.poly([[c[0][0] + 30, c[0][1] + 30], [c[1][0] - 30, c[1][1] + 30], [c[1][0] - 30, c[1][1] + h * .45], [c[0][0] + 30, c[0][1] + h * .45]]), .25);
    R.yazi('OPERA', x, y - h * .32, 54 * sc, .85, { font: `400 ${Math.round(54 * sc)}px "Bebas Neue"`, rot });
    if ((o.adU ?? 1) > 0) R.yazi(ad, x, y + h * .14, 92 * sc, .1, { font: `400 ${Math.round(92 * sc)}px "Bebas Neue"`, rot, a: o.adU ?? 1 });
  }
  return { sahne, afis };
})();
