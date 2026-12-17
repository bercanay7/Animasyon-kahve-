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
// dzHaykir(c, x, y, s, t, o): (x, y) kaptanın omuz ortası. o.a: bağırma 0..1 (ağız, baş geriye, gövde öne), o.cek: çekilme 0..1 (tayfa asılır), o.tayfa: 0|1|2
function dzHaykir(c, x, y, s, t, o = {}) {
  const a = o.a ?? 1, cek = o.cek ?? .5, n = o.tayfa ?? 2, tit = Math.sin(t * 9) * .012 * a;
  c.save(); c.translate(x, y); c.scale(s, s);
  // tayfa (solda, kaptanın arkasında; yüzü görünür, ağzı açık: yalvarır): iki eliyle kaptanın arka kolunu kavrar
  if (n > 0) { c.save(); c.translate(-560 - cek * 22, 150); c.rotate(.16 + cek * .05); _hyGovde(c, 330, 800, -30);
    c.save(); c.translate(70, -190); c.rotate(-.12); c.scale(.82, .82); hyBas(c, { agiz: .75, sakal: 'kisa', kas: 1 }); c.restore(); c.restore(); }
  if (n > 1) { c.save(); c.translate(-860 - cek * 16, 330); c.rotate(.2); _hyGovde(c, 300, 700, -30);
    c.save(); c.translate(60, -175); c.rotate(-.2); c.scale(.74, .74); hyBas(c, { agiz: .5, sakal: 'kisa', kas: 1 }); c.restore(); c.restore(); }
  // kaptan: gövde öne, baş geriye
  c.save(); c.rotate(.1 * a - cek * .05 + tit);
  _hyKol(c, [[-120, -10], [-270, 120 + cek * 12], [-250, 300]], 104);        // arka kol: geriye çekilmiş, kavranmış (serbest değil)
  _hyGovde(c, 420, 900, 30);
  _hyBlk(c, () => { c.moveTo(-70, -80); c.lineTo(-50, -230); c.lineTo(70, -210); c.lineTo(110, -80); });                     // boyun
  _hyKaz(c, () => { c.moveTo(20, -110); c.quadraticCurveTo(40, -150, 30, -190); }, 3);                                         // boyun kirişi
  c.save(); c.translate(40, -235); c.rotate(-.34 * a + tit * 2); c.scale(1.12, 1.12); hyBas(c, { agiz: a, pilos: true, kas: a }); c.restore();
  _hyKol(c, [[140, 10], [310, 130], [286, -70 - a * 10]], 92);                // ön kol: dirsek aşağıda, ön kol dik
  hyAcikEl(c, 262, -150 - a * 12, -.28, 1.2);                                  // açık el ağzın yanında siper
  c.restore();
  // kavrayan eller: tayfanın iki eli kaptanın arka kolunda (üst kol ve bilek); ikinci tayfanın eli tayfanın omzunda değil, küpeştede (kadraj dışı)
  if (n > 0) { _hyKol(c, [[-470 - cek * 22, 120], [-360, 90], [-265, 96]], 74); hyEl(c, -240, 96, 1.45, 1.2);
    _hyKol(c, [[-520 - cek * 22, 250], [-400, 290], [-296, 262]], 70); hyEl(c, -268, 258, 1.5, 1.12); }
  c.restore();
}
