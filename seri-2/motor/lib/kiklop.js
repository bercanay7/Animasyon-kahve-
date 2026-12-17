// Kiklop bölümünün ilkelleri (K0, 14 Aralık 2026): mağara, Kiklop figürü, koç (altında tutunan adamla).
// Seri üslubu (seri-2/USLUP.md): siyah figür + açık kil kazıma, düz zemin, bulanıklık ve hale yok.
// Hassasiyet (USLUP.md "Hassasiyet notları"):
// - Kiklop'ta top kıvırcık saç ve iri beyaz göz yok; saç dalgalı, tek göz küçük ve sıcak tonda.
// - Kiklop'un başı mağara kemerinin lento hizasına denk gelmez (boyun kesme okuması).
// - Koçun altındaki adam yüzüstü değil: elleri yünü kavrar, yüzü yukarı bakar.
// Bağımlılık: core.js, style.js, env.js, world.js (crag, flame), figure.js, deniz.js (DZ).
'use strict';

// Mağara içi: koyu kaya çerçeve (kemer), ağız açıklığından dışarının açık kili, zemin çizgisi, ocak.
// o: { agiz: [cx, cy, rx, ry] ağız açıklığı, tas: 0..1 ağzı kapatan taşın konumu, ocak: [x, y, s], ates: 0..1 }
function dzMagara(c, t, o = {}) {
  let [ax, ay, arx, ary] = o.agiz || [1480, 640, 260, 330];
  const gy = o.zemin ?? 930;
  if (o.levha) { // Banana arka plan levhası (kanal/BANANA.md): iç duvar, kemer, ağız; taş, zemin ve ocak yine motorda
    const L = o.levhaBilgi || {}, map = dzLevha(c, o.levha, t, { ...(o.levhaPan || {}), kirp: L.kirp });
    if (map && L.agiz) { // taş levhanın kendi ağzını örtsün (taşın ardında açık şerit kalmasın)
      const [ix, iy, irx, iry] = L.agiz, [px, py, k] = map(ix, iy); ax = px; ay = py; arx = irx * k * 1.15; ary = iry * k * 1.12; // taş ağızdan biraz geniş: köşelerde açık şerit kalmasın
    }
  } else {
  // mağaranın içi: kil zemin (vazo kuralı: figür siyah, zemin kil; koyu zemin siyah figürü yutar)
  c.fillStyle = '#B86A3E'; c.fillRect(-800, -400, W + 1600, H + 800);
  // ağızdan görünen dışarısı: açık kil
  c.fillStyle = '#E9CFA4'; c.beginPath(); c.ellipse(ax, ay, arx, ary, 0, 0, TAU); c.fill();
  // kaya kemeri: kadrajın üst ve yan kenarlarında koyu kaya bandı + ağzı çevreleyen kaya; kil kazımalı
  const kemer = [[-800, -400], [W + 800, -400], [W + 800, H + 400], [W + 40, H + 400], [W + 30, 300], [W - 60, 150], [W / 2 + 200, 120], [300, 150], [90, 260], [40, H + 400], [-800, H + 400]];
  crag(c, kemer, { seed: 21, fill: '#1E120D', strataCol: 'rgba(201,112,63,.6)', strata: 6, lobes: 6, line: DZ.ink });
  c.save(); c.beginPath(); c.ellipse(ax, ay, arx + 70, ary + 70, 0, 0, TAU); c.ellipse(ax, ay, arx, ary, 0, 0, TAU); c.clip('evenodd');
  c.fillStyle = '#1E120D'; c.beginPath(); c.ellipse(ax, ay, arx + 70, ary + 70, 0, 0, TAU); c.fill(); c.restore(); // ağız çevresi kaya halkası
  c.save(); c.lineWidth = 3; c.strokeStyle = DZ.ink; c.beginPath(); c.ellipse(ax, ay, arx, ary, 0, 0, TAU); c.stroke();
  c.strokeStyle = 'rgba(226,176,128,.7)'; c.lineWidth = 2; for (let i = 0; i < 9; i++) { const a = -PI * .9 + i * .25; c.beginPath(); c.arc(ax, ay, arx + 30 + (i % 3) * 12, a, a + .14); c.stroke(); } c.restore();
  }
  // ağzı kapatan taş: o.tas 0 = açık, 1 = kapalı
  if (o.tas) {
    const tx = lerp(ax + arx * 1.9, ax, o.tas);
    crag(c, [[tx - arx * 1.05, gy], [tx - arx * 1.1, ay - ary * .3], [tx - arx * .5, ay - ary * 1.05], [tx + arx * .6, ay - ary * 1.0], [tx + arx * 1.1, ay - ary * .2], [tx + arx * 1.05, gy]],
      { seed: 33, fill: '#3B2116', strataCol: 'rgba(226,176,128,.6)', strata: 5, lobes: 5, line: DZ.ink, flat: [5] });
  }
  // tek zemin çizgisi; altı koyu kil
  c.fillStyle = '#8E4826'; c.fillRect(-800, gy, W + 1600, H);
  c.strokeStyle = DZ.ink; c.lineWidth = 3.5; c.beginPath(); c.moveTo(-800, gy); c.lineTo(W + 800, gy); c.stroke();
  if (o.ocak) {
    const [fx, fy, fs] = o.ocak;
    c.fillStyle = DZ.ink; c.strokeStyle = DZ.kaz; c.lineWidth = 2;
    for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(fx - 60 * fs + i * 30 * fs, fy, 16 * fs, 10 * fs, 0, 0, TAU); c.fill(); c.stroke(); }
    if ((o.ates ?? 1) > 0) flame(c, fx, fy - 6 * fs, 2.2 * fs, t, { halo: false, k: o.ates ?? 1 });
  }
  return gy;
}

// Kiklop (Polyphemos): dev siyah figür; dalgalı uzun saç (kıvırcık top değil), uzun sakal, alında tek küçük sıcak göz.
// x, y: leğen (figure() kökü), s ölçek; o.kor: 0..1 körlük (göz kapanır, yerine koyu kazıma), o.p: duruş
function dzKiklop(c, x, y, s, dir, t, o = {}) {
  const lk = { hair: 'long', dalgaliSac: true, noCurls: true, beard: 'long', eyeY: -8.3, eyeS: .85, blind: (o.kor || 0) > .5, korIz: (o.kor || 0) > .5, smooth: true, anat: true, noInner: false,
    garment: 'short', khiton: { col: '#3B2116', edge: 1.1 }, jaw: false, noBand: false }; // hipwrap'in sarkan kuşak ucu kılıç okunuyor (14 Aralık)
  const sty = { ...STY.black, eye: '#C9703F' };
  window.FIG_T = t;
  figure(c, { x, y, s, dir, sty, lk, seed: 51, idle: .4, lineK: 1.15, cutCol: '#C9703F', faceW: .8,
    p: { torso: .05, neck: .08, head: .05, handN: 'fist', handF: 'flat', mouthFlat: true, ...(o.p || {}) }, ik: o.ik });
}

// Koç: iri yünlü gövde (kil kazımalı bukleler), dört ince bacak, kıvrık boynuz.
// o.adam: karnının altında tutunan adam (kırmızı figür, sakallı profil yukarı bakar, elleri iki yan tutamda, bacakları arka bacağa sarılı), o.yuru: yürüyüş fazı
function dzKoc(c, x, y, s, dir, t, o = {}) {
  const ph = (o.yuru ?? 0), sw = k => Math.sin(TAU * (ph + k)) * 5;
  c.save(); c.translate(x, y); c.scale(s * dir, s);
  c.fillStyle = DZ.ink; c.strokeStyle = DZ.ink; c.lineCap = 'round';
  // bacaklar: diz ya da bilek kırığıyla (düz masa ayağı okunmasın), yürüyüşte ileri-geri
  c.lineWidth = 5; c.lineJoin = 'round';
  for (const [lx, k, on] of [[-30, 0, -1], [-22, .5, -1], [22, .25, 1], [30, .75, 1]]) { c.beginPath(); c.moveTo(lx, -34); c.lineTo(lx + sw(k) * .5 + on * 5, -17); c.lineTo(lx + sw(k) - on * 1, -3); c.lineTo(lx + sw(k) + 3, 0); c.stroke(); }
  // gövde: yünlü kabarık kontur
  c.beginPath(); spline(c, [[-46, -40], [-38, -62], [-10, -70], [20, -68], [44, -58], [50, -40], [38, -28], [0, -26], [-36, -28]]); c.fill();
  // baş ve kıvrık boynuz: boynuz başın dışına taşar, içinde kil kazıma sarmalı (siyah üstüne siyah görünmüyordu)
  c.save(); c.translate(46, -58); c.rotate(o.bas || 0);
  c.beginPath(); spline(c, [[-6, -8], [8, -12], [22, -4], [24, 6], [12, 8], [-2, 6]]); c.fill();
  c.beginPath(); for (let a = 0; a <= TAU * 1.15; a += .15) { const r = 13 - a * 1.45; const px = 0 + Math.cos(a - PI * .6) * r, py = -2 + Math.sin(a - PI * .6) * r; a ? c.lineTo(px, py) : c.moveTo(px, py); }
  c.lineWidth = 7.5; c.strokeStyle = DZ.ink; c.stroke();
  c.beginPath(); for (let a = .3; a <= TAU * 1.05; a += .15) { const r = 12.4 - a * 1.45; const px = 0 + Math.cos(a - PI * .6) * r, py = -2 + Math.sin(a - PI * .6) * r; a > .3 ? c.lineTo(px, py) : c.moveTo(px, py); }
  c.lineWidth = 1.4; c.strokeStyle = DZ.kaz; c.stroke(); // boynuz halkaları kazıması
  // (boynuzda enine çentik yok: sarmalla birlikte küçük boyda nişangâh okunuyordu)
  c.fillStyle = '#C9703F'; c.beginPath(); c.arc(15, -2, 1.3, 0, TAU); c.fill(); // göz: küçük, sıcak
  c.restore();
  c.strokeStyle = DZ.ink;
  // yün: kısa dalgalı tutamlar (yukarı açık yay "gülen yüz" okunuyordu), sıra sıra
  c.strokeStyle = DZ.kaz; c.lineWidth = 1.4;
  for (let r = 0; r < 3; r++) for (let i = 0; i < 7 - (r === 2 ? 1 : 0); i++) {
    const px = -38 + i * 12 + (r % 2) * 6, py = -64 + r * 11;
    c.beginPath(); c.moveTo(px, py); c.bezierCurveTo(px + 3, py + 2, px - 3, py + 5, px, py + 7); c.stroke();
  }
  // altında tutunan adam (merkezin notları, 14 Aralık). ESNEMEZ: sahnedeki bütün insanlar tek teknikle (siyah figür + kazıma);
  // kırmızı figür adam siyah Odysseus ve Kiklop'un yanında ten farkı okunur. Siyah koçtan ayrım: geniş açık kil ayırıcı kontur
  // (rezerve kenar) ve kil kazımalar. Sırtüstü: tepe koçun başına, yüz yukarı, göz açık (kazıma badem + halka, içi dolu açık nokta yok).
  // Göğüs, omuz, kalça çıkıntısı; dizler bükülü, baldırlar koçun arka bacağının ardından dolanır. Eller iki yan tutamda.
  if (o.adam) {
    const sal = Math.sin(TAU * (o.yuru ?? 0) * 2) * .7; // koçla birlikte taşınır: adımla salınır
    // karnına yapışık, yerden yüksekte (sırtla zemin arasında gövde kalınlığından fazla boşluk: yerde yatan beden okunmasın),
    // öne kaydırılmış (baş ön bacakların önünde), hafif kavisli (göğüs ve kalça yukarı, bel aşağı değil: asılı)
    c.save(); c.translate(7, 2.2 + sal); c.rotate(.03 + sal * .01);
    const INK = DZ.ink, K = INK, R = '#D99A68'; // R: rezerve kenar ve kazıma (açık kil)
    const ci = (fn, lw = 1.1) => { c.fillStyle = INK; c.strokeStyle = R; c.lineWidth = lw * 1.9; c.lineJoin = 'round'; c.beginPath(); fn(); c.stroke(); c.fill(); };
    const kz = (fn, lw = .6) => { c.strokeStyle = R; c.lineWidth = lw; c.lineCap = 'round'; c.beginPath(); fn(); c.stroke(); };
    const uzuv = (pts, w) => { // kalın uzuv: açık kil rezerve kenar + siyah dolgu
      c.lineCap = 'round'; c.lineJoin = 'round';
      c.beginPath(); pts.forEach(([px, py], i) => i ? c.lineTo(px, py) : c.moveTo(px, py));
      c.strokeStyle = R; c.lineWidth = w + 2.4; c.stroke(); c.strokeStyle = INK; c.lineWidth = w; c.stroke(); };
    // tutunduğu yün tutamları: karnın altından sarkan iki kıvrım
    c.fillStyle = INK;
    for (const tx of [36, 8]) { c.beginPath(); c.moveTo(tx - 4.5, -34); c.quadraticCurveTo(tx - 3.5, -24, tx, -24.5); c.quadraticCurveTo(tx + 3.5, -24, tx + 4.5, -34); c.fill(); }
    // uzak bacak: diz yukarı, baldır arka bacağın ardından
    const leg = (hx, kx, ky, ax, ay, fx, fy, col) => { uzuv([[hx, -19], [kx, ky], [ax, ay]], 4.2); if (col) { c.strokeStyle = col; c.lineWidth = 4.2; c.beginPath(); c.moveTo(hx, -19); c.lineTo(kx, ky); c.lineTo(ax, ay); c.stroke(); } };
    leg(-3, -15, -27, -24, -17);
    leg(-5, -19, -27.5, -28, -16.5);
    // koçun arka bacağını yeniden çiz: baldırın önünden geçer (sarılı okunur)
    { const M = c.getTransform(); c.rotate(-(.03 + sal * .01)); c.translate(-7, -(2.2 + sal)); const sw = Math.sin(TAU * ((o.yuru ?? 0) + .5)) * 5; c.strokeStyle = INK; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(-22, -34); c.lineTo(-22 + sw * .5 - 5, -17); c.lineTo(-22 + sw + 1, -3); c.stroke(); c.setTransform(M); }
    // ayaklar: bacağın önünde, bileği kavrar
    ci(() => { c.ellipse(-31.5, -17.5, 3.2, 1.7, -.5, 0, TAU); }, 1);
    // gövde: göğüs yukarı kabarık, omuz ve kalça çıkıntılı
    ci(() => { c.moveTo(29, -23); c.quadraticCurveTo(24, -27, 17, -25.5); c.quadraticCurveTo(9, -23.5, 2, -24.5); c.quadraticCurveTo(-6, -25.5, -8, -20);
      c.quadraticCurveTo(-8, -14.5, -1, -14.5); c.quadraticCurveTo(10, -16, 20, -15); c.quadraticCurveTo(26, -14, 29, -17.5); c.closePath(); });
    kz(() => { c.moveTo(24, -24.5); c.quadraticCurveTo(21, -21, 23, -17); }, .8); // omuz kıvrımı
    kz(() => { c.moveTo(18, -24.6); c.quadraticCurveTo(15, -22, 16, -19); }, .6); // göğüs
    // kısa khiton: belden kalçaya siyah, içinde kil kıvrım çizgileri
    kz(() => { c.moveTo(8, -24); c.quadraticCurveTo(10, -19.5, 8, -15.4); }, .9); // khiton kenarı (belde kazıma)
    c.strokeStyle = R; c.lineWidth = .7; c.beginPath();
    c.moveTo(7, -21.5); c.quadraticCurveTo(0, -22.8, -6, -20.5); c.moveTo(7, -18); c.quadraticCurveTo(1, -17, -5.5, -17.5); c.stroke(); // kıvrımlar gövde boyunca
    // kollar: dirsek bükülü, eller iki yan tutamda
    // kollar: yukarı ve iki yana açılır (öne göğüs tutamına, geriye böğür tutamına); göğüste yumruk mumya okunuyordu
    uzuv([[25, -22], [31, -26], [36, -27.6]], 3.2);
    uzuv([[19, -22], [13, -27], [8, -27.8]], 3.2);
    for (const hx of [36, 8]) { ci(() => c.ellipse(hx, -28, 2.4, 1.8, 0, 0, TAU), .9); kz(() => { c.moveTo(hx - 1.6, -29.2); c.lineTo(hx + 1.6, -29.2); }, .4); } // eller yünü kavrar (parmak kazıması)
    // baş: kil profil. Yüz yukarı; burun, dudak, sakal kenarı; kısa siyah saç yalnız tepe ve ensede
    ci(() => { c.moveTo(30, -24); c.quadraticCurveTo(31, -26, 33.5, -25.8); c.lineTo(34.4, -29.6); c.quadraticCurveTo(35.6, -29.4, 36.6, -25.6);   // alın-burun
      c.quadraticCurveTo(40.5, -25, 41.5, -21); c.quadraticCurveTo(42, -16.5, 38, -15); c.quadraticCurveTo(33, -14, 30, -17.5); c.closePath(); });
    kz(() => { c.moveTo(36.6, -25.6); c.quadraticCurveTo(39.2, -22.5, 38.6, -15.4); }, .7);       // saç sınırı (tepe ve ense siyah, kazımayla ayrılır)
    kz(() => { c.moveTo(39.8, -23); c.quadraticCurveTo(41, -20, 40.2, -17); }, .45);              // saç dalgası
    c.fillStyle = INK; c.beginPath(); c.moveTo(33, -25.6); c.quadraticCurveTo(29, -27.5, 26, -25); c.quadraticCurveTo(28.5, -21.8, 31.6, -22.6); c.closePath(); c.fill(); // sakal: çeneden göğse
    kz(() => { c.moveTo(32.6, -25.4); c.quadraticCurveTo(30, -26.8, 26.6, -25); c.moveTo(31.5, -24.2); c.quadraticCurveTo(29.5, -24.8, 28, -24); c.moveTo(31.8, -22.8); c.quadraticCurveTo(31, -24, 32.4, -25.2); }, .5);
    // göz: açık, yukarı bakar; kazıma badem + üst kenarda halka (içi dolu açık nokta yok)
    kz(() => { c.ellipse(36.2, -24.2, 1.6, .9, .1, 0, TAU); }, .55);
    kz(() => { c.arc(36.3, -24.6, .5, 0, TAU); }, .45);
    kz(() => { c.moveTo(33.2, -25.9); c.lineTo(33.9, -26.6); }, .5);                             // dudak
    kz(() => { c.moveTo(37.4, -21); c.quadraticCurveTo(36.4, -19.5, 37.6, -18.6); }, .5);         // kulak
    c.restore();
  }
  c.restore();
}

// Banana arka plan levhası (kanal/BANANA.md, kullanıcının kararı 15 Aralık): görüntü figürlerin altına, kadrajı örterek ve
// yavaş kaydırılarak çizilir (donuk plan yok). Üslup birliği için üstüne ince kil dokusu motorda bindirilir (applyTexture).
// img: yüklenmiş Image; pan: {x0, x1, y0, y1, z0, z1, T, kirp:[sx0, sy0, sx1, sy1]} (kaydırma px, yakınlaştırma, T saniyede;
// kirp: görüntünün kullanılacak kısmı, ör. levhanın kendi üst bandı friz altında açık şerit bırakmasın).
// Döndürür: görüntü koordinatını ekrana çeviren fonksiyon (ağız gibi levhaya bağlı motor öğeleri için).
function dzLevha(c, img, t, pan = {}) {
  if (!img || !img.width) return null;
  const [sx0, sy0, sx1, sy1] = pan.kirp || [0, 0, img.width, img.height], sw = sx1 - sx0, sh = sy1 - sy0;
  const T = pan.T ?? 15, u = Math.min(1, Math.max(0, t / T)), e = u * u * (3 - 2 * u);
  const z = lerp(pan.z0 ?? 1.04, pan.z1 ?? 1.08, e), dx = lerp(pan.x0 ?? 0, pan.x1 ?? -30, e), dy = lerp(pan.y0 ?? 0, pan.y1 ?? 0, e);
  const k = Math.max(W / sw, H / sh) * z, w = sw * k, h = sh * k, ox = (W - w) / 2 + dx, oy = (H - h) / 2 + dy;
  c.drawImage(img, sx0, sy0, sw, sh, ox, oy, w, h);
  if (pan.ac) { // pan.ac: koyu levhayı bir ton açar; bu tondan koyu her piksel bu tona çekilir (siyah yar ve deniz siyah figürle yarışmasın), açık çizgiler korunur
    c.save(); c.globalCompositeOperation = 'lighten'; c.fillStyle = pan.ac; c.fillRect(Math.max(0, ox), Math.max(0, oy), Math.min(W, w), Math.min(H, h)); c.restore();
  }
  return (ix, iy) => [ox + (ix - sx0) * k, oy + (iy - sy0) * k, k];
}
// L4 mağara içi (Banana L4_v2, merkez 15 Aralık; varsayılan levha): üst bandı kırpılır, ağız görüntüde x 1015–1190, y 312–555.
const DZ_L4 = { yol: '../levha/L4.jpg', kirp: [0, 75, 1344, 756], agiz: [1102, 450, 92, 128] };
// L1 kıyı (Banana, 15 Aralık): bant yok; ufuk y 378, deniz bandı y 378–525, kum 525'ten aşağı.
const DZ_L1 = { yol: '../levha/L1.jpg', kirp: [0, 0, 1344, 756], ufuk: 378, kiyi: 525 };
// L5 mağara ağzı dıştan (Banana, 15 Aralık): üst bant 0–30 kırpılır; alt bant (650–) zemin şeridi olarak kalır, figürler y 650'ye basar;
// koyu ağız x 808–1120, y 248–650. Alt bandı da kırpmak kadrajı fazla yakınlaştırıyor, figürler alt frizin altında kalıyordu.
const DZ_L5 = { yol: '../levha/L5.jpg', kirp: [0, 32, 1344, 756], agiz: [964, 452, 160, 205], zemin: 650 };
// Pencere 4 (Banana, merkez 15 Aralık). L5b mağara ağzı v2 (dev boyunda ağız, bitki tek yanda); "boş mezar" kuralı bölümde uygulanır.
const DZ_L5b = { yol: '../levha/L5b.jpg', kirp: [0, 0, 1344, 756], agiz: [684, 418, 382, 236], zemin: 652 };
// L3 mağara önü (Banana; merkez önce reddetti, kullanıcı çok beğenince 15 Aralık'ta geri aldı): ayrıntılı ağaçlar ve yamaç.
// Üst bant 0–34 ve alt dil frizi 716'dan aşağı kırpılır; figürler açık zeminde y ~560–640. Mağara uzakta ve küçük: KURULUŞ planı,
// dev bu levhada görünmez (ölçek). Ayrıntılı zeminde siyah figür dzKontur rezerve kenarla ayrılır.
const DZ_L3 = { yol: '../levha/L3.jpg', kirp: [0, 34, 1344, 716], zemin: 610, serbestX: [180, 1000] };
// L8 Laistrygon limanı (Banana, merkez 16 Aralık): iki yar arasında dar ağız; açık su y ~540'tan aşağı, liman içi x 480–870.
const DZ_L8 = { yol: '../levha/L8.jpg', kirp: [0, 30, 1344, 728], su: 545, agizX: [578, 753], icX: [480, 870] };
// L9 Skylla–Kharybdis (şartlı kabul): yarlar ve deniz siyah, `ac` ile bir ton açılır. Skylla'nın oyuğu sol yarda (376, 240);
// girdap sağda (~1130, 590). Oyuk kemerli niş biçiminde: tek başına boş gösterilmez, Skylla oradan çıkarken görünür.
const DZ_L9 = { yol: '../levha/L9.jpg', kirp: [0, 28, 1344, 676], ac: '#55291A', oyuk: [376, 240], girdap: [1130, 590], su: 520 };
// L6 kaçış kıyısı: ufuk y ~503; sağdaki kıyı kayaları siyah (x > 820): gemi ve figür bu bölgeye girmez (siyah figür siyah kayaya karışır).
const DZ_L6 = { yol: '../levha/L6.jpg', kirp: [0, 0, 1344, 756], ufuk: 503, serbestX: [0, 800] };
// L2 sisli gece varışı: üst bant 0–32 ve alt bantlar 723'ten aşağı kırpılır; koyu deniz y ~568'den aşağı.
const DZ_L2 = { yol: '../levha/L2.jpg', kirp: [0, 32, 1344, 722], deniz: 568 };
// L7 okuyucu odası (1944): pencere kayıtları artı biçiminde (küçük boyda haç okunur, merkez): pencere motorda duvar rengiyle örtülür
// ve tek bölmeli yeniden çizilir (dzPencere). Üst bant 0–30 ve alt bant 705'ten aşağı kırpılır; zemin çizgisi y ~647.
const DZ_L7 = { yol: '../levha/L7.jpg', kirp: [0, 30, 1344, 705], pencere: [939, 111, 1259, 520], duvar: '#B26134', zemin: 647 };
// Tek bölmeli pencere: çerçeve + tek cam + dışarıda iki palmiye silueti (kayıt yok, haç oluşmaz). map: dzLevha'nın döndürdüğü fonksiyon.
function dzPencere(c, map, L, t) {
  const [x0, y0, x1, y1] = L.pencere, [ax, ay, k] = map(x0, y0), [bx, by] = map(x1, y1);
  c.fillStyle = L.duvar; c.fillRect(ax - 6 * k, ay - 6 * k, bx - ax + 12 * k, by - ay + 12 * k);   // eski pencereyi örter
  const fx = ax + (bx - ax) * .06, fy = ay + (by - ay) * .04, fw = (bx - ax) * .88, fh = (by - ay) * .92;
  c.fillStyle = DZ.ink; c.fillRect(fx, fy, fw, fh);                                                // çerçeve
  const cam = 12 * k; c.fillStyle = '#E9CFA4'; c.fillRect(fx + cam, fy + cam, fw - 2 * cam, fh - 2 * cam); // tek cam
  c.save(); c.beginPath(); c.rect(fx + cam, fy + cam, fw - 2 * cam, fh - 2 * cam); c.clip();
  c.fillStyle = DZ.ink; c.strokeStyle = DZ.ink; c.lineCap = 'round';
  for (const [px, ph, eg] of [[.3, .85, -.06], [.72, .65, .05]]) {                                // palmiye: eğri gövde, tepede yapraklar (yelpaze, simetrik değil)
    const gx = fx + fw * px, gy = fy + fh, tx = gx + fw * eg * 2, ty = fy + fh * (1 - ph), sw = Math.sin(t * .8 + px * 5) * 2 * k;
    c.lineWidth = 9 * k; c.beginPath(); c.moveTo(gx, gy); c.quadraticCurveTo(gx + fw * eg, (gy + ty) / 2, tx, ty); c.stroke();
    for (const [a, L2] of [[-2.7, 1], [-2.2, .8], [-1.6, .9], [-.9, .85], [-.4, 1.05], [.3, .7]]) {
      const ex = tx + Math.cos(a) * fw * .2 * L2 + sw, ey = ty + Math.sin(a) * fw * .16 * L2 + fw * .05;
      c.lineWidth = 7 * k; c.beginPath(); c.moveTo(tx, ty); c.quadraticCurveTo((tx + ex) / 2, ty - fw * .05, ex, ey); c.stroke();
    }
  }
  c.restore();
  c.fillStyle = DZ.ink; c.fillRect(fx - 6 * k, fy + fh - 2 * k, fw + 12 * k, 10 * k);               // pervaz
}
