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
  const [ax, ay, arx, ary] = o.agiz || [1480, 640, 260, 330];
  const gy = o.zemin ?? 930;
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
  const lk = { hair: 'long', dalgaliSac: true, noCurls: true, beard: 'long', eyeY: -8.3, eyeS: .85, blind: (o.kor || 0) > .5, smooth: true, anat: true, noInner: false,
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
  // altında tutunan adam (merkezin notu, 14 Aralık): kırmızı figür, siyah koçtan ayrışır; vazo geleneğindeki gibi net:
  // gövde koçla paralel ve koçtan kısa, yüz profilde sakallı ve yukarı bakar, eller iki yandaki yün tutamlarında
  // (karnın ortasında değil), bacaklar koçun arka bacağına sarılı.
  if (o.adam) {
    const K = '#C9703F', ci = (fn, lw = 1.3) => { c.fillStyle = K; c.strokeStyle = DZ.ink; c.lineWidth = lw; c.beginPath(); fn(); c.fill(); c.stroke(); };
    // tutunduğu yün tutamları: karnın iki ucunda aşağı sarkan kıvrımlar (ön göğüs ve arka böğür)
    c.fillStyle = DZ.ink;
    for (const tx of [33, -40]) { c.beginPath(); c.moveTo(tx - 5, -29); c.quadraticCurveTo(tx - 4, -21, tx, -22); c.quadraticCurveTo(tx + 4, -21, tx + 5, -29); c.fill(); }
    // gövde: göğüsten kalçaya, karnın altında yatay (kısa khiton siyah, belinde)
    ci(() => { c.ellipse(8, -19.5, 17, 5.8, 0, 0, TAU); });
    c.fillStyle = DZ.ink; c.beginPath(); c.ellipse(-4, -19.5, 7, 6, 0, 0, TAU); c.fill();
    // bacaklar: kalçadan arka bacaklara, baldır bacağa dolanır; koçun bacağı baldırın önünden geçer (sarılı okunur)
    ci(() => { c.moveTo(-9, -23); c.lineTo(-18, -26); c.lineTo(-25, -19); c.lineTo(-23, -16.5); c.lineTo(-18, -21); c.lineTo(-9, -16); c.closePath(); }, 1.1);
    c.strokeStyle = DZ.ink; c.lineWidth = 5; c.beginPath(); c.moveTo(-22, -26); c.lineTo(-22.5, -15); c.stroke();
    // kollar: biri öne göğüs tutamına, biri geriye böğür tutamına uzanır
    c.lineCap = 'round';
    for (const [x0, xm, ym, x1] of [[20, 28, -27, 33], [2, -20, -26, -40]]) {
      c.strokeStyle = DZ.ink; c.lineWidth = 3.6; c.beginPath(); c.moveTo(x0, -21); c.lineTo(xm, ym); c.lineTo(x1, -24); c.stroke();
      c.strokeStyle = K; c.lineWidth = 2; c.stroke();
      ci(() => c.arc(x1, -24.5, 2.1, 0, TAU), 1);   // yünü kavrayan el
    }
    // baş: sırtüstü yatan adam; tepe öne (koçun başına), ense yere, yüz yukarı. Saç tepe ve ensede siyah,
    // burun yukarı, sakal çeneden göğse doğru (öne uzanan sakal gaga ya da balık ağzı okunuyordu).
    c.fillStyle = DZ.ink; c.beginPath(); c.ellipse(37.8, -17.6, 6.8, 6.2, 0, 0, TAU); c.fill();       // saç
    ci(() => { c.ellipse(35, -20, 6, 5.4, 0, 0, TAU); });                                               // yüz
    ci(() => { c.moveTo(33.4, -25.2); c.quadraticCurveTo(34.6, -28.6, 36.6, -25.3); }, 1);             // burun
    c.fillStyle = DZ.ink; c.beginPath(); c.moveTo(31, -23.5); c.quadraticCurveTo(25, -26.5, 23.5, -23); c.quadraticCurveTo(27, -18.5, 30.5, -18.5); c.closePath(); c.fill(); // sakal göğse
    c.strokeStyle = DZ.kaz; c.lineWidth = .7; c.beginPath(); c.moveTo(29.5, -22.5); c.quadraticCurveTo(27, -23.5, 25.5, -22.5); c.moveTo(29.5, -20.5); c.quadraticCurveTo(27.5, -21, 26.5, -20); c.stroke();
    c.fillStyle = DZ.ink; c.beginPath(); c.arc(36.6, -22, 1, 0, TAU); c.fill();                      // göz
  }
  c.restore();
}
