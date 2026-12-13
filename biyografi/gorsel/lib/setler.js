// setler.js: biyografi kolaj seti kitaplığı (Tur 2). Ressamdan bağımsız: R.ton / R.koyu / R.vurgu / R.acik / R.cizgi / R.yazi.
// Kolaj kimliği: belge zemini (silik el yazısı satırları), damga (yer/yıl: zaman ve yer kimliği tek kısa ekran yazısı), pencere gün/gece döngüsü (kısa zaman sıçraması).
'use strict';
const BSET = (() => {
  const P = YOL;
  // kişi parçalarını çiz (dönüştürülmüş figür için)
  function parca(R, k) { if (k.arka && k.arka.l.length) (R.vurguAlt || R.vurgu)(k.arka); R.koyu(k.koyu); if (k.ic && k.ic.l.length && R.ic) R.ic(k.ic, Math.max(1.6, (k.boy || 400) * .0042)); if (k.acik.l.length) R.acik(k.acik, Math.max(2, (k.boy || 400) * .005)); if (k.vurgu.l.length) R.vurgu(k.vurgu);
    if (k.ust && k.ust.l.length) (R.ustKoyu || R.koyu)(k.ust); if (k.ustAcik && k.ustAcik.l.length) R.acik(k.ustAcik, Math.max(1.5, (k.boy || 400) * .003));   // v5: mantonun üstündeki yaka, fibula, çıkan kol
    if (k.ic2 && k.ic2.l.length && R.ic) { const eski = R.IC_RENK; R.IC_RENK = 'rgba(30,16,12,.55)'; R.ic(k.ic2, Math.max(1.4, (k.boy || 400) * .0036)); R.IC_RENK = eski; } }   // v5 (Tur 13): vurgu kumaşın üstündeki koyu kıvrım kesikleri
  // belge zemini: silik satırlar + el yazısı karalaması (okunmaz; uydurma metin yok). a: görünürlük
  function belge(R, x, y, w, h, o = {}) { const r = rng(o.tohum || 3), lh = o.lh || 46, a = o.a ?? .22;
    for (let yy = y + lh; yy < y + h; yy += lh) { R.cizgi(P.poly([[x, yy], [x + w, yy]], false), 1.5, o.v ?? .3, a * .6);
      const pts = []; let xx = x + 30 + r() * 40; const son = x + w - 40 - r() * w * .3; while (xx < son) { pts.push([xx, yy - 10 + Math.sin(xx * .07 + yy) * 7 + (r() - .5) * 6]); xx += 10 + r() * 8; } if (pts.length > 2) R.cizgi(P.sp(pts, false, .6), 2.2, o.v ?? .3, a); } }
  // damga: yer/yıl (ör. "PRAG · 1600'LER"). t: plan içi ilerleme; vurma anı ta (mutlak). Basılırken büyükten oturur (0,18 sn), mürekkep düzensiz, hafif eğik.
  function damga(R, s, x, y, t, ta, o = {}) {
    s = trBuyuk(s);   // Tur 7: Türkçe büyük harf (Bebas); yabancı ad istisnası core.js YABANCI_AD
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
  // v3 (Tur 7) saray içi: kiriş tavan, taş duvar + ahşap lambri (panelli, tramlı), kurşun çerçeveli kemerli pencereler (baklava kafes),
  // pencereden döşemeye düşen ışık kaması, perspektifli döşeme tahtaları; duvarda çerçeveli gerçek harita (kamu malı, VARLIKLAR.md)
  function sarayIc(R, t, o = {}) {
    R.ton(P.rect(-400, -400, 2800, 1800), .5, 1, { kenar: false });
    const r = rng(4); for (let i = 0; i < 10; i++) for (let j = 0; j < 4; j++) R.ton(P.rect(-200 + i * 260 + (j % 2) * 130 + (r() - .5) * 8, 60 + j * 120, 250, 112), .44 + r() * .06, 1, { kw: 4 });
    R.ton(P.rect(-400, 540, 2800, 330), .3, 1, { tram: .25 }); for (let i = 0; i < 12; i++) { R.ton(P.rect(-180 + i * 200, 576, 168, 250), .36, 1, { kw: 4 }); R.ton(P.rect(-164 + i * 200, 592, 136, 218), .32, 1, { kenar: false, tram: .2 }); }
    R.ton(P.rect(-400, 530, 2800, 18), .24);
    for (const x of (o.pencereler || [340, 1360])) { const kem = P.P(q => { q.moveTo(x, 540); q.lineTo(x, 230); q.arc(x + 100, 230, 100, Math.PI, 0); q.lineTo(x + 200, 540); q.closePath(); });
      if (o.manzara) { R.klipYol(kem); R.dolgu(P.rect(x, 120, 200, 420), g => { const gr = g.createLinearGradient(0, 130, 0, 540); gr.addColorStop(0, 'rgb(170,186,196)'); gr.addColorStop(.7, 'rgb(222,218,202)'); gr.addColorStop(1, 'rgb(236,224,196)'); return gr; });   // v5 (Tur 10): pencereden serin gök (sıcak iç mekâna karşı)
        for (const [yy, v, h] of [[390, .64, 30], [430, .5, 44]]) { const r2 = rng(yy); R.ton(P.P(q => { q.moveTo(x - 10, 560); let xx = x - 10; while (xx < x + 220) { const w = 18 + r2() * 26, hh = h * (.5 + r2() * .6); q.lineTo(xx, yy - hh); q.lineTo(xx + w * .5, yy - hh - w * .3); q.lineTo(xx + w, yy - hh); xx += w; } q.lineTo(x + 220, 560); q.closePath(); }), v, 1, { kenar: false }); }   // uzak çatılar (iki kademe, sivri kule yok)
        R.klipBitir(); } else R.ton(kem, .86);
      R.klipYol(kem); for (let k = -6; k < 8; k++) { R.cizgi(P.poly([[x + k * 40, 540], [x + k * 40 + 320, 220]], false), 2.5, .35, .8); R.cizgi(P.poly([[x + k * 40 + 200, 540], [x + k * 40 - 120, 220]], false), 2.5, .35, .8); } R.klipBitir();
      R.ton(P.P(q => { q.rect(x - 40, 120, 280, 440); q.moveTo(x, 540); q.lineTo(x + 200, 540); q.lineTo(x + 200, 230); q.arc(x + 100, 230, 100, 0, Math.PI, true); q.lineTo(x, 540); q.closePath(); }), .26, 1, { kw: 5 });   // pencere kemeri (kafesi saran kâğıt)
      R.dolgu(P.poly([[x, 540], [x + 200, 540], [x + 560, 1100], [x + 120, 1100]]), 'rgba(255,232,180,.16)'); }   // döşemeye düşen ışık kaması
    R.ton(P.rect(-400, 860, 2800, 600), .3, 1, { kenar: false });
    if (o.doseme) for (let j = 0; j < 7; j++) for (let i = -14; i < 15; i++) if ((i + j) % 2) { const y0 = 860 + j * j * 7 + j * 22, y1 = 860 + (j + 1) * (j + 1) * 7 + (j + 1) * 22, k0 = 1 + j * .55, k1 = 1 + (j + 1) * .55;
      R.ton(P.poly([[960 + i * 70 * k0, y0], [960 + (i + 1) * 70 * k0, y0], [960 + (i + 1) * 70 * k1, y1], [960 + i * 70 * k1, y1]]), .38, 1, { kenar: false }); }   // v5: dama taş döşeme, perspektifte
    for (let i = -12; i < 14; i++) R.cizgi(P.poly([[960 + i * 70, 860], [960 + i * 150, 1300]], false), 2, .2, .6);
    for (let k = 0; k < 4; k++) R.cizgi(P.poly([[-400, 880 + k * k * 26], [2400, 880 + k * k * 26]], false), 2, .22, .5);
    for (let i = 0; i < 8; i++) R.ton(P.rect(-300 + i * 340, -60, 56, 110), .16, 1, { tram: .3 }); R.ton(P.rect(-400, 34, 2800, 30), .18);   // kiriş tavan
    if (o.harita) { const [x, y, w, h] = o.harita; R.ton(P.rect(x - 22, y - 22, w + 44, h + 44), .2); R.ton(P.rect(x, y, w, h), .9, 1, { kenar: false }); R.resim('harita', null, P.rect(x, y, w, h), [x, y, w, h], { mod: 'multiply' }); }
  }
  // v4 (Tur 9): enfilad: kapı ya da kemer açıklığından görünen iç içe odalar; uzaktakiler açık ve düşük kontrast (atmosferik açılma), sonda ışıklı pencere
  function enfilad(R, x, y, w, h, o = {}) { const n = o.n || 4, son = o.son ?? .92; R.klipYol(P.rect(x, y, w, h)); R.ton(P.rect(x, y, w, h), son, 1, { kenar: false });
    const cx = x + w / 2, ufuk = y + h * .58;
    for (let i = n; i >= 1; i--) { const k = i / (n + 1), sw = w * (1 - k * .78), sh = h * (1 - k * .74), fx = cx - sw / 2, fy = ufuk - (ufuk - y) * (1 - k * .74), v = lerp(.34, son - .08, Math.pow(k, .8));
      const kal = sw * .16;   // kapı pervazı: iki ayak + lento
      R.ton(P.rect(fx - kal, fy - kal * .6, kal, sh + kal), v, 1, { kenar: false }); R.ton(P.rect(fx + sw, fy - kal * .6, kal, sh + kal), v, 1, { kenar: false }); R.ton(P.rect(fx - kal, fy - kal * .6, sw + 2 * kal, kal * .8), v, 1, { kenar: false });
      R.ton(P.rect(fx - kal, fy + sh, sw + 2 * kal, kal * .3), v - .04, 1, { kenar: false }); }
    for (let i = -3; i <= 3; i++) R.cizgi(P.poly([[cx + i * w * .04, ufuk + h * .12], [cx + i * w * .5, y + h + 10]], false), 1.6, .4, .35);   // döşeme çizgileri ufka koşar
    R.klipBitir(); }
  // v5 (Tur 10): duvar örtüsü: gerçek 16. yy kadifesi (Met 227208, kamu malı; madalyonsuz kırpım), üstte çubuk, altta saçak, kıvrım gölgeleri; ışık soldan
  function kadife(R, x, y, w, h, t = 0) { const yol = P.P(q => { q.moveTo(x, y); q.lineTo(x + w, y); for (let i = 6; i >= 0; i--) q.lineTo(x + w * i / 6, y + h + (i % 2 ? 10 : 0)); q.closePath(); });
    R.ton(yol, .3, 1, { kw: 3 }); const th = w * 577 / 640; for (let yy = y; yy < y + h + 12; yy += th) R.resim('kadife', null, yol, [x, yy, w, th], { a: .85 });   // görsel en boy oranı korunur, gerekirse alta ikinci boy
    R.dolgu(yol, g => { const gr = g.createLinearGradient(x, 0, x + w, 0); for (let i = 0; i <= 6; i++) { gr.addColorStop(i / 6, `rgba(20,8,6,${i % 2 ? .05 : .32})`); } return gr; });   // kıvrımlar
    R.dolgu(yol, g => { const gr = g.createLinearGradient(x, 0, x + w, 0); gr.addColorStop(0, 'rgba(255,220,170,.18)'); gr.addColorStop(1, 'rgba(0,0,0,.25)'); return gr; });   // soldan ışık
    R.koyu({ l: [P.rect(x - 24, y - 16, w + 48, 16), P.ell(x - 28, y - 8, 12, 12), P.ell(x + w + 28, y - 8, 12, 12)] }, { pay: 3, payA: .5 });   // çubuk
    for (let i = 0; i < w / 9; i++) R.cizgi(P.poly([[x + 4 + i * 9, y + h + (Math.floor(i * 9 / (w / 6)) % 2 ? 10 : 0)], [x + 4 + i * 9 + Math.sin(t + i) * 1.5, y + h + 26]], false), 2, .7, .8); }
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
  return { parca, belge, damga, enfilad, kadife, gok, sarayIc, taht, masa, pencere, yatak, yorgan };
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
  // v3 (Tur 7) alev: yırtık kâğıttan katmanlı dil; ikinci sıcak ton (R.ates: koyu kırmızı-kahve dipten sarı öze), içte açık çekirdek; kıvılcımlar.
  // Biçim kuralı: diş ya da servi gibi tek sivri koni yok; geniş taban, eğri ve bölünen dillerle düzensiz taç.
  function alev(R, x, y, s, t, tohum = 1) {
    const r = rng(tohum), n = 5 + Math.floor(r() * 3), dil = (k, sc, ph) => { const dx = (k - (n - 1) / 2) * 34 * s * sc, h = (80 + r() * 70) * s * sc * (1 + .18 * Math.sin(t * (5 + r() * 4) + k * 1.7 + ph)), sw = Math.sin(t * 4.3 + k + ph) * 26 * s * sc, w = (34 + r() * 20) * s * sc;
      return YOL.sp([[x + dx - w, y], [x + dx - w * .95, y - h * .4], [x + dx - w * .45 + sw * .5, y - h * .75], [x + dx - w * .1 + sw, y - h * .97], [x + dx + w * .15 + sw, y - h], [x + dx + w * .5 + sw * .5, y - h * .7], [x + dx + w * .95, y - h * .35], [x + dx + w, y]], true, .9); };   // geniş, yuvarlak uçlu dil (diş değil)
    const tum = new Path2D(), cek = new Path2D(); for (let k = 0; k < n; k++) { tum.addPath(dil(k, 1, 0)); }
    const r2 = rng(tohum + 50); for (let k = 0; k < n - 2; k++) cek.addPath((() => { const dx = (k - (n - 3) / 2) * 30 * s, h = (50 + r2() * 60) * s * (1 + .2 * Math.sin(t * 7 + k)), w = 16 * s; return YOL.sp([[x + dx - w, y], [x + dx + Math.sin(t * 5 + k) * 8 * s, y - h], [x + dx + w, y]], true, .9); })());
    const kutu = [x - n * 30 * s, y - 260 * s, n * 60 * s, 260 * s];
    R.ates({ l: [tum] }, .55, { kutu }); R.ates({ l: [cek] }, 1, { kutu: [kutu[0], y - 120 * s, kutu[2], 120 * s] });
    const rk = rng(tohum + 9); for (let i = 0; i < 14; i++) { const u = ((t * (.35 + rk() * .3) + rk()) % 1), kx = x + (rk() - .5) * 220 * s + Math.sin(t * 2 + i) * 30 * s * u, ky = y - 120 * s - u * 420 * s;   // kıvılcım
      R.ates(YOL.ell(kx, ky, 3.2 * s * (1 - u * .6), 3.2 * s * (1 - u * .6)), 1, { a: 1 - u }); }
  }
  // v5 (Tur 13): yangın BİNANIN İÇİNDEN: binanın arkasındaki katmanda, çatı çizgisinin altından (taban görünmez) yükselen tek düzensiz alev kütlesi;
  // diller farklı boyda, rüzgârla sağa yatar, birbirine karışır (çatıda yan yana koni kümesi okunuyordu). Önde bina siluet olarak örter.
  function yangin(R, x0, x1, y, h, t, tohum = 1) { const r = rng(tohum), n = Math.max(4, Math.round((x1 - x0) / 60)), dis = [], ic = [];
    for (let k = 0; k < n; k++) { const u = (k + .5) / n, cx = x0 + (x1 - x0) * u + (r() - .5) * 30, hh = h * (.35 + .65 * Math.sin(Math.PI * u) * (.6 + r() * .5)) * (1 + .16 * Math.sin(t * (4 + r() * 3) + k * 2.1)), w = (x1 - x0) / n * (.8 + r() * .5), yat = hh * (.18 + .1 * Math.sin(t * 1.7 + k)), sw = Math.sin(t * 3.1 + k) * 12;
      dis.push(YOL.sp([[cx - w, y + 40], [cx - w * .8, y - hh * .35], [cx - w * .3 + yat * .5 + sw, y - hh * .72], [cx + yat + sw - w * .16, y - hh * .97], [cx + yat + sw + w * .1, y - hh], [cx + w * .34 + yat * .6, y - hh * .62], [cx + w * .9, y - hh * .25], [cx + w, y + 40]], true, 1.0));
      if (k % 2 === 0) ic.push(YOL.sp([[cx - w * .45, y + 40], [cx + yat * .5 + sw * .6, y - hh * .58], [cx + w * .45, y + 40]], true, 1.0)); }
    const kutu = [x0 - 60, y - h * 1.2, x1 - x0 + 120, h * 1.2 + 40];
    R.ates({ l: dis }, .5, { kutu }); R.ates({ l: ic }, 1, { kutu: [kutu[0], y - h * .7, kutu[2], h * .7 + 40] });
    const rk = rng(tohum + 9); for (let i = 0; i < 18; i++) { const u = ((t * (.3 + rk() * .3) + rk()) % 1), kx = x0 + rk() * (x1 - x0) + u * u * 160, ky = y - h * .6 - u * 380;
      R.ates(YOL.ell(kx, ky, 3.2 * (1 - u * .6), 3.2 * (1 - u * .6)), 1, { a: 1 - u }); } }
  // pencereden çıkan alev: pencere üstünden cepheyi yalayarak yukarı kıvrılan tek dil (binanın önünde)
  function pencereAlev(R, x, y, w, t, k = 0) { const hh = w * (1.6 + .4 * Math.sin(t * 6 + k * 1.3)), sw = Math.sin(t * 4 + k) * w * .2;
    R.ates(YOL.sp([[x - w * .5, y], [x - w * .45, y - hh * .4], [x - w * .1 + sw, y - hh * .8], [x + w * .25 + sw, y - hh], [x + w * .3, y - hh * .5], [x + w * .5, y]], true, 1.0), .8, { kutu: [x - w, y - hh, w * 2, hh] }); }
  // v3 duman: yukarı açılan sütun; her parça çok köşeli düzensiz bulut (disk değil), alttan ateşle ısınır, yukarıda soğuk ve saydam; rüzgârla sağa yatar
  function duman(R, x, y, s, t, tohum = 2) { const r = rng(tohum);
    for (let i = 0; i < 9; i++) { const u = ((t * .1 + i / 9 + r() * .05) % 1), yy = y - u * 700 * s, ww = (70 + u * 260) * s, xx = x + Math.sin(u * 3 + i) * 30 * s + u * u * 260 * s;
      const rr = rng(tohum * 31 + i), pts = Array.from({ length: 14 }, (_, j) => { const a = j / 14 * TAU, q = .62 + rr() * .55 + .12 * Math.sin(t * .8 + j + i); return [xx + Math.cos(a) * ww * q, yy + Math.sin(a) * ww * .5 * q]; });
      R.ton(YOL.sp(pts, true, .95), .16 + u * .2, .9 - u * .55, { kenar: false }); if (u < .25) R.ates(YOL.sp(pts, true, .95), .3, { a: (.25 - u) * 1.4 }); } }
  // v3 şehir (532, gece): Büyük Saray terasları, Hipodrom (kemerli duvar + kavisli uç, spina'da dikilitaş), yanan eski Ayasofya (ahşap çatılı bazilika),
  // KONSTANTİN SÜTUNU: kalın porfir gövde, bronz halkalar, kaide, başlık ve tepesinde dik heykel (ince şerefeli kule = minare okunuyordu: Tur 7).
  function sehir(R, t, o = {}) {
    const zy = o.zy ?? 720, sil = o.siluet;   // siluet: kütleler siyah kâğıt (arkadan yangınla aydınlanan şehir), pencereler ateş tonu
    const kutle = (P, v, tr) => sil ? R.koyu(P, { pay: 4, payA: .35 }) : R.ton(P, v, 1, { tram: tr });
    const pencere = (P, v) => sil ? R.ates(P, .4 + .3 * Math.sin(t * 3 + P._i || 0), { a: .85 }) : R.ton(P, v, 1, { kenar: false });
    const kemer = (xx, yb, w, h) => P.P(q => { q.moveTo(xx, yb); q.lineTo(xx, yb - h); q.arc(xx + w / 2, yb - h, w / 2, Math.PI, 0); q.lineTo(xx + w, yb); q.closePath(); });
    if (!sil) R.ton(P.rect(-600, zy - 10, 3200, 60), .3, 1, { kenar: false });
    // saray terasları (basamaklı, kemer sıraları)
    for (const [x, y, w, h] of [[-120, zy - 120, 520, 140], [40, zy - 210, 330, 100]]) { kutle(P.rect(x, y, w, h), .14, .35); for (let i = 0; i < Math.floor(w / 40); i++) if ((i * 7 + x) % 3) pencere(kemer(x + 14 + i * 40, y + h - 14, 18, 30), .34); }
    // bazilikalar (biri yanan eski Ayasofya: uzun gövde, alınlık, pencere sırası)
    for (const [x, w, h] of [[560, 300, 130], [930, 440, 180]]) { kutle(P.P(q => { q.moveTo(x, zy + 20); q.lineTo(x, zy - h); q.lineTo(x - 18, zy - h); q.lineTo(x + w / 2, zy - h - 80); q.lineTo(x + w + 18, zy - h); q.lineTo(x + w, zy - h); q.lineTo(x + w, zy + 20); q.closePath(); }), .12, .3);
      for (let i = 0; i < Math.floor(w / 46); i++) pencere(kemer(x + 20 + i * 46, zy - h + 96, 24, 44), .55); }
    // Hipodrom: kemerli uzun duvar + kavisli uç (sphendone); spina'da kaide üstünde kalın tabanlı dikilitaş
    const hx = o.hipX ?? 1440; kutle(P.P(q => { q.rect(hx, zy - 160, 620, 180); q.ellipse(hx + 620, zy - 70, 90, 90, 0, 0, TAU); }), .16, .3);
    for (let j = 0; j < 2; j++) for (let i = 0; i < 12; i++) if (!sil || (i + j) % 2) pencere(kemer(hx + 16 + i * 50, zy - 18 - j * 72, 30, 40), .42 - j * .08);
    { const ox = hx + 148; kutle(P.P(q => { q.rect(ox, zy - 196, 72, 40); q.moveTo(ox + 10, zy - 196); q.lineTo(ox + 22, zy - 420); q.lineTo(ox + 36, zy - 446); q.lineTo(ox + 50, zy - 420); q.lineTo(ox + 62, zy - 196); q.closePath(); }), .1); }
    // Konstantin sütunu (kalın porfir gövde, bronz halkalar, kaide, başlık, heykel; ışın tacı yok)
    const cx = o.sutunX ?? 820, ch = o.sutunH ?? 430, cw = o.sutunW ?? 124;   // v6 (Theodora tur 04): gövde kalın (74 px'te halkalı ince gövde + tepede heykel minare/baca okunuyordu)
    kutle(P.P(q => { q.rect(cx - cw * 1.0, zy - 70, cw * 2.0, 90); q.rect(cx - cw / 2, zy - 70 - ch, cw, ch); q.moveTo(cx - cw * .76, zy - 70 - ch); q.lineTo(cx + cw * .76, zy - 70 - ch); q.lineTo(cx + cw * .6, zy - 92 - ch); q.lineTo(cx - cw * .6, zy - 92 - ch); q.closePath(); }), .1, .25);
    if (!sil) for (const k of [3, 6]) R.ton(P.rect(cx - cw / 2 - 4, zy - 70 - k * ch / 8 - 5, cw + 8, 10), .26, 1, { kenar: false });
    R.koyu({ l: [P.sp([[cx - 12, zy - 92 - ch], [cx - 16, zy - 150 - ch], [cx - 8, zy - 176 - ch], [cx, zy - 190 - ch], [cx + 9, zy - 176 - ch], [cx + 16, zy - 150 - ch], [cx + 12, zy - 92 - ch]], true, .7),
      P.ell(cx, zy - 196 - ch, 9, 11)] }, sil ? { pay: 4, payA: .35 } : {});   // heykel: asasız (başı açık figür + uzun asa = ölüm meleği okuması, HASSASIYET)
  }
  // su ön planı: koyu su, yangının titreşen yansıması (ikinci sıcak ton), kıyı çizgisi
  function su(R, t, y0, kaynaklar) { R.dolgu(P.rect(-600, y0, 3200, 700), g => { const gr = g.createLinearGradient(0, y0, 0, y0 + 400); gr.addColorStop(0, 'rgb(40,26,22)'); gr.addColorStop(1, 'rgb(10,9,12)'); return gr; });
    const r = rng(3); for (const [x, s] of kaynaklar) for (let i = 0; i < 16; i++) { const yy = y0 + 14 + i * 16 + i * i * 1.2, w = (90 - i * 3) * s * (.7 + .3 * Math.sin(t * 3 + i * 1.7 + x)), ox = Math.sin(t * 2 + i) * 14;
      R.ates(P.ell(x + ox + (r() - .5) * 30, yy, Math.max(6, w), 2.6 + i * .15), .5, { a: Math.max(0, .85 - i * .05) }); } }
  // ön plan çerçevesi (koyu kâğıt, yüksek paralaks): 'teras' korkuluk ve kemer kenarı; 'perde' sol perde + üst saçak; 'kitap' masa ucu ve hokka
  function cerceve(R, tip, t = 0) {
    if (tip === 'teras') { const r = rng(5); const cati = P.P(q => { q.moveTo(-200, 1200); q.lineTo(-200, 930); let x = -200; while (x < 2200) { const w = 120 + r() * 160, h = 30 + r() * 70; q.lineTo(x + w * .15, 930 - h); q.lineTo(x + w * .85, 930 - h); q.lineTo(x + w, 930 - h * .2); x += w; } q.lineTo(2200, 1200); q.closePath(); });
      R.koyu({ l: [cati, P.P(q => { q.moveTo(-200, -200); q.lineTo(150, -200); q.lineTo(150, 90); q.quadraticCurveTo(40, 150, -10, 300); q.lineTo(-10, 1100); q.lineTo(-200, 1100); q.closePath(); })] }); }   // ön plan: çatı sırtları + sol kemer ayağı (korkuluk film şeridi okunuyordu)
    if (tip === 'perde') { const sw = Math.sin(t * .7) * 8; R.koyu({ l: [P.sp([[-200, -200], [250 + sw, -200], [220 + sw, 300], [160 + sw, 700], [120, 1100], [-200, 1100]], true, .8), P.sp([[-200, -200], [2200, -200], [2200, 40], [1500, 70], [900, 52], [300, 80], [-200, 60]], true, .8)] }); }
    if (tip === 'kitap') { R.koyu({ l: [P.sp([[1500, 1200], [1560, 960], [1700, 900], [2200, 880], [2200, 1200]], true, .8), P.ell(1660, 880, 70, 26), P.rect(1610, 790, 100, 92), P.poly([[1700, 800], [1850, 470], [1862, 476], [1716, 806]])] }); }
  }
  // 532 saray kapısı: kemerli geçit; iki yanda muhafız yeri
  function kapi(R, x, y, w = 360, h = 560) { R.ton(P.rect(x - w / 2 - 120, y - h - 140, w + 240, h + 140), .34); R.ton(P.P(q => { q.moveTo(x - w / 2, y); q.lineTo(x - w / 2, y - h + w / 2); q.arc(x, y - h + w / 2, w / 2, Math.PI, 0); q.lineTo(x + w / 2, y); q.closePath(); }), .1); }
  // v4 (Tur 9): uzak tepeler: kubbe ve çatı kümeleri (yedi tepe), siyah kâğıt; katmanın sisiyle ufka çekilir
  function uzak(R, t, zy) { const r = rng(9); const yol = P.P(q => { q.moveTo(-600, zy + 80); let x = -600; while (x < 2600) { const w = 60 + r() * 120, h = 30 + r() * 60 + 40 * Math.sin(x / 400);
      if (r() < .3) { q.lineTo(x, zy - h); q.arc(x + w / 2, zy - h, w / 2, Math.PI, 0); } else { q.lineTo(x, zy - h); q.lineTo(x + w * .5, zy - h - w * .25); q.lineTo(x + w, zy - h); } x += w; } q.lineTo(2600, zy + 80); q.closePath(); });
    R.koyu(yol, { pay: 3, payA: .25 }); }
  return { alev, duman, sehir, kapi, cerceve, su, uzak, yangin, pencereAlev };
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

// ── Tur 9: kalabalık ve derinlik modülü ──
// Kesik kâğıt şeritlerden kademeli kalabalık: her şerit bir yükseklikte, bir ölçekte, tek parça siyah kâğıt (baş + omuz + gövde kütleleri birleşir).
// Hassasiyet (HASSASIYET.md): kalkık kol yok (toplu selam), eğilen sıra yok (namaz safı), eş aralıklı özdeş dizi yok (köle pazarı); boylar, aralıklar,
// yönler ve başlıklar değişir; meşale/sopa direği kısa ve eğik tutulur (uzun asa + kukuleta = ölüm meleği). Değmeyen siluet kuralı şeritte geçersiz: şerit tek kütle.
const KALABALIK = (() => {
  const P = YOL;
  // v6: o.dagink = dağınık öbekler (kubbe altı ve iç mekânda KULLAN: düz şerit aynı yöne dönük baş-omuz sırası, saf/cemaat okunuyor; Theodora tur 04).
  // serit(R, { y (zemin), x0, x1, s (baş yarıçapı px), tohum, t, akis (px/sn, şerit sağa/sola akar), dalga (0..1 coşku: başlar kalkar iner), mesale (oran), sis, ton (uzak: ton boyası) })
  function serit(R, o) {
    const r = rng(o.tohum || 1), s = o.s || 18, x0 = o.x0 ?? -200, x1 = o.x1 ?? 2120, x0_ = x0, x1_ = x1, t = o.t || 0, kay = ((o.akis || 0) * t) % 1;
    const parcalar = [], mesaleler = []; let egm = 0, yaB = 0; const yol = { addPath: p => { if (!egm) { parcalar.push(p); return; } const q = new Path2D(); q.addPath(p, new DOMMatrix([1, 0, -egm, 1, egm * yaB, 0])); parcalar.push(q); } };   // v5: öne eğilme (koşan/iten isyancı): figür tabanından makaslanır   // her parça ayrı doldurulur (nonzero: ters yönlü alt yol delik açıyordu)
    let x = o.akis ? x0 - 400 + o.akis * t : x0;
    const r2 = rng((o.tohum || 1) + 977); let gk = 2 + Math.floor(r2() * 4); if (o.dagink && o.yj == null) o = { ...o, yj: 1.6 };   // v6 (Theodora tur 04): dağınık öbek kipi   // v5: şerit sarmadan akar (sarma deseni sıçratıyordu); kısa planlar için
    while (x < x1) {
      const h = s * (5.2 + r() * 1.6), w = s * (1.6 + r() * .5), dal = (o.dalga || 0) * s * .9 * Math.max(0, Math.sin(t * (5 + r() * 3) + r() * 9)), yb = o.y - dal;
      const yj = (o.yj || 0) * s * (r() - .5); const bx = x + (r() - .5) * s * .4, by = yb - h + yj, f = r() < .5 ? -1 : 1;
      const ya = o.y + s * (o.alt || 1); egm = o.egim ? o.egim * (.6 + r() * .7) : 0; yaB = o.y + s; yol.addPath(P.sp([[bx - w, ya], [bx - w * .95, by + s * 2.6], [bx - w * .55, by + s * 1.7], [bx - s * .35, by + s * 1.45], [bx + s * .35, by + s * 1.45], [bx + w * .55, by + s * 1.7], [bx + w * .95, by + s * 2.6], [bx + w, ya]], true, .8));
      yol.addPath(P.ell(bx + f * s * .12, by + s * .6, s * .78, s * .92));
      if (r() < .45) { const nx = bx + f * s * .82, ny = by + s * .62; yol.addPath(P.poly([[nx - f * s * .1, ny - s * .2], [nx + f * s * .18, ny + s * .05], [nx - f * s * .1, ny + s * .18]])); }   // profil burun: başlar farklı yönlere döner (tek yöne bakan sıra okunmaz)
      if (r() < (o.sopa || 0)) { const ex = bx - f * w * .7, ey = by + s * 2.2, a = f * (.5 + r() * .5), L2 = s * (3 + r() * 1.5); yol.addPath(P.poly([[ex - s * .12, ey], [ex + s * .12, ey], [ex + Math.sin(a) * L2 + s * .1, ey - Math.cos(a) * L2], [ex + Math.sin(a) * L2 - s * .1, ey - Math.cos(a) * L2]])); }   // eğik sopa (dikey değil)
      r();   // v5 (Tur 13): siperli/keçe başlık kalktı (kasket: grev/1917 okuması); tohum sırası korunur
      if (r() < (o.mesale || 0)) { const ex = bx + f * w * .8, ey = by + s * 1.8, tx = ex + f * s * .9, ty = ey - s * 3.4; yol.addPath(P.poly([[ex - s * .14, ey], [ex + s * .14, ey], [tx + s * .12, ty], [tx - s * .12, ty]])); mesaleler.push([tx + egm * (yaB - ty), ty]); }   // kısa eğik meşale direği (kol kalkık değil)
      x += w * (1.1 + r() * .9);
      if (o.dagink) { if (--gk <= 0) { x += s * (3 + r2() * 7); gk = 2 + Math.floor(r2() * 4); } }   // v6: öbekler arası boşluk (eşit aralıklı sıra kurmaz)
    }
    if (o.ton != null) for (const p of parcalar) R.ton(p, o.ton, 1, { kenar: false }); else R.koyu({ l: parcalar }, { pay: Math.max(2, s * .18), payA: o.payA ?? .5, renk: o.renk });
    // meşale alevi: rüzgârla yana yatan üç düzensiz dil (koni/mum okunmasın: HASSASIYET, mum alayı)
    for (const [mx, my] of mesaleler) { const rr = rng(Math.round(mx * 7 + my)); for (let k = 0; k < 3; k++) { const fl = 1 + .25 * Math.sin(t * (9 + k * 3) + mx + k), hh = s * (1.3 + rr() * .8) * fl * (k === 1 ? 1 : .65), dx = (k - 1) * s * .3, yat = s * (.25 + rr() * .35);
        R.ates(P.sp([[mx + dx - s * .45, my + s * .1], [mx + dx - s * .3 + yat * .3, my - hh * .5], [mx + dx + yat, my - hh], [mx + dx + s * .1 + yat * .4, my - hh * .45], [mx + dx + s * .45, my + s * .1]], true, 1.15), .75, { kutu: [mx - s * 1.5, my - s * 3, s * 4, s * 3.2] }); } }
    return mesaleler;
  }
  return { serit };
})();

// ── Tur 13: Bizans saray odası (Theodora için; Prag 1601 odası kullanılmaz) ──
// Mermer levhalar (opus sectile), sütun (impost başlık), perde (vela, sütuna bağlı), soluk altın mozaik friz. Hepsi DOYGUNLUKSUZ:
// karede tek doygun renk kişinin vurgusu (manto), tek parlak nokta kişide (havuz parla). Kesim payı ince (mimaride kenar yok ya da 3 px).
const BIZANS = (() => {
  const P = YOL;
  function damar(R, x, y, w, h, tohum, v = .42, a = .3) { const r = rng(tohum); for (let k = 0; k < 3; k++) { let px = x + r() * w, py = y; const pts = [[px, py]]; while (py < y + h) { py += 18 + r() * 30; px += (r() - .5) * 60; pts.push([Math.max(x, Math.min(x + w, px)), Math.min(y + h, py)]); } R.cizgi(P.sp(pts, false, .6), 1.2 + r(), v, a); } }
  function oda(R, t, o = {}) {
    const zy = o.zy ?? 900, r = rng(o.tohum || 7);
    R.ton(P.rect(-500, -400, 2900, 1900), .6, 1, { kenar: false });
    // friz: soluk altın mozaik (gerçek taş dokusu, çarpma; üstüne krem: doygunluk düşer) + baklava zinciri
    const fz = P.rect(-500, 30, 2900, 120); R.ton(fz, .6, 1, { kenar: false });
    for (let i = 0; i < 13; i++) R.resim('tas', null, fz, [-500 + i * 240, 30, 240, 120], { mod: 'multiply', a: .5 });
    R.dolgu(fz, 'rgba(226,212,184,.45)');
    for (let i = -6; i < 30; i++) { const cx = i * 110 + 55; R.cizgi(P.poly([[cx - 50, 90], [cx, 48], [cx + 50, 90], [cx, 132]]), 2, .32, .55); }
    R.ton(P.rect(-500, 150, 2900, 16), .3, 1, { kenar: false }); R.ton(P.rect(-500, 166, 2900, 6), .72, 1, { kenar: false });
    // mermer levhalar: iki sıra büyük levha, koyu çerçeve, damar
    for (let j = 0; j < 2; j++) for (let i = -2; i < 12; i++) { const w = 236, h = j ? 250 : 330, x = i * 250 - 120, y = j ? 540 : 190;
      R.ton(P.rect(x, y, w, h), .36, 1, { kenar: false }); const v = .66 + (r() - .5) * .08; R.ton(P.rect(x + 12, y + 12, w - 24, h - 24), j ? v - .08 : v, 1, { kenar: false });
      damar(R, x + 12, y + 12, w - 24, h - 24, 100 + i * 7 + j, .45, .28);
      if (j === 0) R.cizgi(P.poly([[x + 40, y + 40], [x + w - 40, y + 40], [x + w - 40, y + h - 40], [x + 40, y + h - 40]]), 2, .4, .4); }   // levhada ince iç çerçeve (Tur 13a'daki yuvarlak kakma başın arkasına düşünce hale okunuyordu: kalktı)
    R.ton(P.rect(-500, 520, 2900, 20), .32, 1, { kenar: false });
    // döşeme: perspektifte mermer levhalar
    R.ton(P.rect(-500, zy - 10, 2900, 700), .5, 1, { kenar: false });
    for (let k = 0; k < 6; k++) R.cizgi(P.poly([[-500, zy + k * k * 9 + k * 14], [2400, zy + k * k * 9 + k * 14]], false), 1.6, .36, .5);
    for (let i = -14; i < 16; i++) R.cizgi(P.poly([[960 + i * 90, zy - 10], [960 + i * 200, 1300]], false), 1.6, .36, .45);
    R.ton(P.rect(-500, zy - 16, 2900, 10), .34, 1, { kenar: false });
  }
  // sütun: kaide + gövde (mermer, hafif yuvarlak gölge) + sepet (impost) başlık; v: ton, koyu: ön plan siyah kâğıt
  function sutun(R, x, zy, ust, w = 110, o = {}) {
    const govde = P.P(q => { q.rect(x - w / 2, ust + 70, w, zy - ust - 120); }), kaide = P.P(q => { q.rect(x - w * .72, zy - 50, w * 1.44, 50); q.rect(x - w * .62, zy - 74, w * 1.24, 26); }),
      baslik = P.P(q => { q.moveTo(x - w * .5, ust + 72); q.lineTo(x - w * .78, ust + 18); q.lineTo(x - w * .86, ust); q.lineTo(x + w * .86, ust); q.lineTo(x + w * .78, ust + 18); q.lineTo(x + w * .5, ust + 72); q.closePath(); });
    if (o.koyu) { R.koyu({ l: [govde, kaide, baslik] }, { pay: 3, payA: .3 }); return; }
    const v = o.v ?? .56; R.ton(kaide, v - .08, 1, { kw: 2 }); R.ton(baslik, v - .04, 1, { kw: 2 });
    R.dolgu(govde, g => { const gr = g.createLinearGradient(x - w / 2, 0, x + w / 2, 0); gr.addColorStop(0, 'rgb(150,140,124)'); gr.addColorStop(.35, 'rgb(206,196,176)'); gr.addColorStop(1, 'rgb(112,102,90)'); return gr; });
    damar(R, x - w / 2, ust + 80, w, zy - ust - 140, Math.round(x), .4, .25);
    for (let k = 0; k < 4; k++) R.cizgi(P.poly([[x - w * .7 + k * w * .45, ust + 14], [x - w * .45 + k * w * .3, ust + 66]], false), 1.6, .3, .5);   // başlık oyma kesikleri (yaprak; haç yok)
  }
  // perde (vela): üst çubuktan iner, sütuna bağlanıp toplanır; kıvrımlar; hafif salınım. Ton: soluk krem (doygun değil)
  function perde(R, x0, x1, ust, zy, t, o = {}) {
    const bx = o.bag ?? x0, by = o.bagY ?? (ust + (zy - ust) * .55), sw = Math.sin(t * .8) * 6, w = x1 - x0;
    const yol = P.sp([[x0, ust], [x1, ust], [x1 - w * .15 + sw, ust + (by - ust) * .5], [bx + 30, by - 10], [bx + 50 + sw * .5, by + 30], [x1 - w * .3 + sw, zy - 20], [x1 - w * .2, zy], [bx - 20, zy], [bx - 6, by + 20], [bx, by]], true, .7);
    R.ton(yol, o.v ?? .7, 1, { kw: 2 });
    for (let k = 1; k < 5; k++) { const u = k / 5; R.cizgi(P.sp([[x0 + w * u, ust + 4], [L_(x0 + w * u, bx + 30, .7) + sw * u, by - 6]], false, .8), 2, .5, .5); R.cizgi(P.sp([[bx + 40, by + 26], [L_(bx + 40, x1 - w * .25, u) + sw, zy - 8]], false, .8), 2, .5, .4); }
    R.ton(P.rect(x0 - 20, ust - 14, w + 40, 14), .3, 1, { kenar: false });   // çubuk
    R.ton(P.ell(bx + 20, by + 8, 22, 12), .4, 1, { kw: 2 });   // bağ
  }
  const L_ = (a, b, u) => a + (b - a) * u;
  // taht: alçak geniş arkalık (düz tepeli; başın arkasında yuvarlak YOK: hale), yastıklı oturak, ayak taburesi (suppedaneum). arka: figürden önce; on: figürden sonra (oturak önü + tabure)
  // v5b: taht figürden ÖNCE çizilir, açık tonlu (yaldızlı ahşap, doygunluksuz): koyu figür üstünde okunur; oturak üstü = kalça hizası (oy), ayak taburesi ayakların altında
  function taht(R, x, y, s, oy, f = 1) { const X = v => x + v * s * f, xr = (a, b) => [Math.min(X(a), X(b)), Math.abs(X(b) - X(a))];
    { const [a, w] = xr(-150, 60); R.ton(P.rect(a, oy - 400 * s, w, 410 * s), .4, 1, { kw: 2 }); R.ton(P.rect(a + 18 * s, oy - 380 * s, w - 36 * s, 340 * s), .48, 1, { kw: 2 }); }
    { const [a, w] = xr(-166, 76); R.ton(P.rect(a, oy - 416 * s, w, 22 * s), .34, 1, { kw: 2 }); }
    { const [a, w] = xr(-160, 120); R.ton(P.rect(a, oy, w, y - 40 * s - oy), .36, 1, { kw: 2 }); R.ton(P.rect(a + 14 * s, oy + 30 * s, w - 28 * s, y - 84 * s - oy), .42, 1, { kenar: false }); }
    R.ton(P.ell(X(-30), oy + 2, 140 * s, 14 * s), .5, 1, { kw: 2 });   // yastık
    { const [a, w] = xr(60, 300); R.ton(P.rect(a, y - 40 * s, w, 40 * s), .34, 1, { kw: 2 }); }   // ayak taburesi (suppedaneum)
  }
  return { oda, sutun, perde, taht };
})();
