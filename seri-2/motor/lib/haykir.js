'use strict';
// Haykırış yakın planı (Od. 9.491–505): pruvada bağıran kaptan, büyük üst gövde; arkasında onu omzundan ve kolundan kavrayan tayfa.
// Motorun figure() iskeleti yakın planda yetmedi (17 Aralık, kapak D+ ve Neon ikinci tur): bu plan elle çizilir.
// Teknik aynı: siyah figür + kil kazıma; uzuv ve gövde arasında kil rezerve kenar; göz kazıma badem (dolu açık nokta yok).
// Hassasiyet: el şakakta değil (asker selamı), kol öne-yukarı düz değil (selam), serbest kol havada kalmıyor (kavga): bir el ağzın önünde siper, öteki kol kavranmış.
const HY = { ink: '#0E0907', kil: '#E2A870', kaz: '#C9703F', bant: '#B3261A' };
function _hyBlk(c, fn, lw = 6) { c.beginPath(); fn(); c.closePath(); c.lineJoin = 'round'; c.strokeStyle = HY.kil; c.lineWidth = lw; c.stroke(); c.fillStyle = HY.ink; c.fill(); }
function _hyKaz(c, fn, lw = 3.2, col = HY.kaz) { c.beginPath(); fn(); c.strokeStyle = col; c.lineWidth = lw; c.lineCap = 'round'; c.lineJoin = 'round'; c.stroke(); }
// Profil baş (sağa bakar). o.agiz 0..1, o.pilos, o.sakal 'sivri'|'kisa', o.kas (kaş kalkıklığı 0..1)
function hyBas(c, o = {}) {
  const a = o.agiz ?? 1, alt = a * 46; // çene açılır
  _hyBlk(c, () => { // kafatası + yüz profili + sakal
    c.moveTo(-108, -20); c.bezierCurveTo(-120, -110, -50, -150, 20, -140); c.bezierCurveTo(70, -134, 98, -100, 100, -62); // kafa tası → alın
    c.lineTo(110, -40); c.lineTo(108, -22); c.lineTo(146, 22); c.lineTo(112, 30); c.lineTo(118, 44);                      // kaş çıkıntısı, burun, burun altı, üst dudak
    c.lineTo(68, 55); c.lineTo(112, 62 + alt); c.lineTo(108, 80 + alt);                                                    // ağız (içeri), alt dudak
    if (o.sakal === 'kisa') { c.lineTo(100, 112 + alt); c.bezierCurveTo(60, 130 + alt, 10, 110 + alt * .6, -20, 70); }
    else { c.lineTo(150, 150 + alt); c.bezierCurveTo(90, 150 + alt, 30, 120 + alt * .6, -20, 70); }                         // sivri sakal öne
    c.bezierCurveTo(-60, 60, -100, 30, -108, -20);
  });
  if (o.pilos) { _hyBlk(c, () => { c.moveTo(-122, -40); c.bezierCurveTo(-122, -130, -64, -180, -4, -186); c.bezierCurveTo(56, -180, 98, -130, 108, -70); c.bezierCurveTo(40, -92, -60, -80, -122, -40); });
    _hyKaz(c, () => { c.moveTo(-118, -44); c.bezierCurveTo(-60, -84, 40, -96, 106, -74); }, 9, HY.bant); }
  else _hyKaz(c, () => { for (let i = 0; i < 6; i++) { c.moveTo(-96 + i * 26, -92 - Math.sin(i * 1.3) * 16); c.quadraticCurveTo(-88 + i * 26, -112, -70 + i * 26, -104 - Math.sin(i * 1.3) * 12); } }, 3);
  // göz: kazıma badem + kaş; ağız içi kil
  const k = (o.kas ?? 1) * 8;
  _hyKaz(c, () => { c.moveTo(52, -34); c.quadraticCurveTo(70, -48, 90, -32); c.quadraticCurveTo(70, -24, 52, -34); c.moveTo(46, -52 - k); c.quadraticCurveTo(70, -68 - k, 98, -52 - k * .5); }, 4);
  c.fillStyle = HY.kaz; c.beginPath(); c.arc(73, -34, 4.5, 0, TAU); c.fill();
  if (a > .05) { c.fillStyle = '#C9703F'; c.beginPath(); c.moveTo(117, 45); c.lineTo(70, 56); c.lineTo(111, 62 + alt); c.closePath(); c.fill(); }
  _hyKaz(c, () => { c.moveTo(-34, -20); c.quadraticCurveTo(-52, -4, -34, 18); c.moveTo(60, 70 + alt * .5); c.lineTo(88, 120 + alt); c.moveTo(36, 78 + alt * .4); c.lineTo(58, 124 + alt * .8); c.moveTo(12, 78); c.lineTo(26, 112 + alt * .5); }, 3); // kulak, sakal kazımaları
}
// El: avuç + dört parmak kazıması. (x, y) merkez, r açı, k ölçek, kavra: parmaklar bir uzvu sarar
function hyEl(c, x, y, r, k = 1, kavra = true) {
  c.save(); c.translate(x, y); c.rotate(r); c.scale(k, k);
  _hyBlk(c, () => { c.moveTo(-46, -30); c.bezierCurveTo(-10, -44, 40, -40, 52, -18); c.bezierCurveTo(60, 6, 44, 34, 10, 36); c.bezierCurveTo(-24, 38, -50, 20, -46, -30); }, 6 / k);
  _hyKaz(c, () => { for (let i = 0; i < 4; i++) { c.moveTo(-22 + i * 20, -34 + i * 2); c.lineTo(-18 + i * 20, kavra ? 30 - i * 3 : 6); } }, 3.2 / k);
  c.restore();
}
function hyAcikEl(c, x, y, r, k = 1) { c.save(); c.translate(x, y); c.rotate(r); c.scale(k, k);
  _hyBlk(c, () => { c.moveTo(-26, 60); c.bezierCurveTo(-34, 10, -30, -70, -18, -96); c.bezierCurveTo(-6, -112, 22, -108, 28, -90); c.bezierCurveTo(36, -40, 34, 20, 26, 60); }, 6 / k);
  _hyKaz(c, () => { for (let i = 0; i < 3; i++) { c.moveTo(-12 + i * 13, -96); c.lineTo(-13 + i * 13, -30); } c.moveTo(-28, 20); c.quadraticCurveTo(-52, 0, -40, -34); }, 3 / k); // parmak araları, başparmak
  c.restore(); }
function _hyKol(c, pts, w, w2 = w * .68) { c.lineCap = 'round'; c.lineJoin = 'round'; // omuzdan bileğe incelir: önce kil kenar, sonra mürekkep
  const seg = (col, d) => { for (let i = 0; i < pts.length - 1; i++) { const n = 10; for (let j = 0; j < n; j++) { const u0 = (i + j / n) / (pts.length - 1), lw = w + (w2 - w) * u0 + d; c.beginPath(); c.moveTo(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * j / n, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * j / n); c.lineTo(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * (j + 1) / n, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (j + 1) / n); c.strokeStyle = col; c.lineWidth = lw; c.stroke(); } } };
  seg(HY.kil, 12); seg(HY.ink, 0); }
function _hyGovde(c, w, h, egim = 0) { // omuzdan aşağı gövde; kadrajın altına taşar. Kazıma: giysi kıvrımları
  _hyBlk(c, () => { c.moveTo(-w * .5, 0); c.bezierCurveTo(-w * .5, -70, -w * .2, -110, 0, -110); c.bezierCurveTo(w * .3, -110, w * .5, -60, w * .52, 10); c.lineTo(w * .42 + egim, h); c.lineTo(-w * .46 + egim, h); });
  _hyKaz(c, () => { for (let i = 0; i < 7; i++) { const x = -w * .36 + i * w * .12; c.moveTo(x, -40 + Math.abs(i - 3) * 12); c.lineTo(x + egim * .8 + (i - 3) * 6, h); } }, 3);
}
// dzHaykir(c, x, y, s, t, o): (x, y) kaptanın omuz ortası. o.a: bağırma 0..1 (ağız hep açık; a ile daha da açılır, baş geriye, gövde öne),
// o.cek: çekilme 0..1 (tayfa geriye yaslanıp asılır), o.tayfa: 0|1, o.ray: küpeştenin yerel y'si (ön el oraya tutunur).
// v2 (Neon, 17 Aralık): el ağzın yanında siper yok (yanağa/kulağa giden el dua-tekbir jesti okundu): kaptan küpeşteye tutunup dışarı uzanır;
// tayfa geriye yaslanır, iki eli kaptanın geriye uzanan bileğinde ve dirseğinde, kollar gergin; başka kol yok.
function dzHaykir(c, x, y, s, t, o = {}) {
  const a = o.a ?? 1, cek = o.cek ?? .5, n = o.tayfa ?? 1, ray = o.ray ?? 330, tit = Math.sin(t * 9) * .012 * a;
  c.save(); c.translate(x, y); c.scale(s, s);
  const bx = -430 + cek * 26, by = 95 - cek * 10;                               // kaptanın bileği (tayfa çektikçe geriye gider)
  if (n > 0) { c.save(); c.translate(-760 - cek * 34, 170); c.rotate(-.2 - cek * .12); _hyGovde(c, 330, 800, 60);   // geriye yaslanmış gövde
    c.save(); c.translate(40, -190); c.rotate(-.1 - cek * .05); c.scale(.82, .82); hyBas(c, { agiz: .6 + cek * .3, sakal: 'kisa', kas: 1 }); c.restore(); c.restore(); }
  c.save(); c.rotate(.2 + .08 * a - cek * .09 + tit);                            // kaptan: gövde öne-dışarı
  _hyGovde(c, 420, 900, -40);
  _hyBlk(c, () => { c.moveTo(-60, -80); c.lineTo(-20, -235); c.lineTo(100, -215); c.lineTo(120, -80); });
  _hyKaz(c, () => { c.moveTo(40, -110); c.quadraticCurveTo(64, -150, 58, -195); }, 3);
  c.save(); c.translate(70, -240); c.rotate(-.5 - .12 * a + tit * 2); c.scale(1.12, 1.12); hyBas(c, { agiz: .6 + .4 * a, pilos: true, kas: .6 + .4 * a }); c.restore();
  c.restore();
  _hyKol(c, [[-130, 0], [-290, 50], [bx, by]], 100, 66);                         // arka kol: dümdüz geriye, bilekten ve dirsekten kavranmış
  if (n > 0) { _hyKol(c, [[-640 - cek * 34, 60], [bx - 30, by - 6]], 72, 60); hyEl(c, bx - 4, by, 1.5, 1.15);
    _hyKol(c, [[-660 - cek * 34, 190], [-330, 78]], 70, 58); hyEl(c, -300, 66, 1.35, 1.1); }
  const ex = 250 + a * 14, ey = ray - 26;                                         // ön el küpeştede
  _hyKol(c, [[150, 40], [300, 190], [ex, ey - 40]], 94, 64); hyEl(c, ex, ey, .1, 1.15);
  c.restore();
}
