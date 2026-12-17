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
  // v4 (merkez, 17 Aralık): menteşe levhası ve açık dolgu "maske / kukla çenesi" okundu. Ağız siluetin DIŞ HATTINDAN oyulan V:
  // üst dudak ve burun sabit; alt çene sakalla tek parça olarak ağız köşesi çevresinde aşağı-geri döner; boşluktan zemin görünür (dolgu ve iç kenar yok).
  const a = o.agiz ?? 1, ac = a * .6, cs = Math.cos(ac), sn = Math.sin(ac), R = (x, y) => [30 + (x - 30) * cs - (y - 58) * sn, 58 + (x - 30) * sn + (y - 58) * cs];
  const L = (x, y) => { const q = R(x, y); c.lineTo(q[0], q[1]); };
  _hyBlk(c, () => {
    c.moveTo(-108, -20); c.bezierCurveTo(-120, -110, -50, -150, 20, -140); c.bezierCurveTo(70, -134, 98, -100, 100, -62);
    c.lineTo(110, -40); c.lineTo(108, -22); c.lineTo(146, 22); c.lineTo(112, 30); c.lineTo(120, 46);   // alın, kaş, burun, üst dudak
    c.lineTo(30, 57);                                                                                 // ağız köşesi (V'nin dibi)
    L(114, 60); L(112, 82);                                                                           // alt dudak, çene ucu
    if (o.sakal === 'kisa') { L(100, 114); L(40, 128); } else { L(150, 152); L(70, 150); }            // sakal
    const q = R(-20, 110); c.quadraticCurveTo(q[0] - 20, q[1], -60, 66);                              // çene altı → ense
    c.bezierCurveTo(-90, 46, -104, 20, -108, -20);
  });
  _hyKaz(c, () => { for (const [x0, y0, x1, y1] of [[62, 76, 90, 122], [38, 82, 60, 126], [14, 84, 28, 116]]) { const p = R(x0, y0), q = R(x1, y1); c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]); } }, 3); // sakal kazımaları
  if (o.pilos) { _hyBlk(c, () => { c.moveTo(-122, -40); c.bezierCurveTo(-122, -130, -64, -180, -4, -186); c.bezierCurveTo(56, -180, 98, -130, 108, -70); c.bezierCurveTo(40, -92, -60, -80, -122, -40); });
    _hyKaz(c, () => { c.moveTo(-118, -44); c.bezierCurveTo(-60, -84, 40, -96, 106, -74); }, 9, HY.bant); }
  else _hyKaz(c, () => { for (let i = 0; i < 6; i++) { c.moveTo(-96 + i * 26, -92 - Math.sin(i * 1.3) * 16); c.quadraticCurveTo(-88 + i * 26, -112, -70 + i * 26, -104 - Math.sin(i * 1.3) * 12); } }, 3);
  // göz: kazıma badem + kaş; ağız içi kil
  const k = (o.kas ?? 1) * 8;
  _hyKaz(c, () => { c.moveTo(52, -34); c.quadraticCurveTo(70, -48, 90, -32); c.quadraticCurveTo(70, -24, 52, -34); c.moveTo(46, -52 - k); c.quadraticCurveTo(70, -68 - k, 98, -52 - k * .5); }, 4);
  c.fillStyle = HY.kaz; c.beginPath(); c.arc(73, -34, 4.5, 0, TAU); c.fill();
  _hyKaz(c, () => { c.moveTo(-34, -20); c.quadraticCurveTo(-52, -4, -34, 18); }, 3); // kulak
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
  _hyBlk(c, () => { c.moveTo(-60, -80); c.lineTo(-30, -235); c.lineTo(50, -225); c.lineTo(90, -80); });
  _hyKaz(c, () => { c.moveTo(40, -110); c.quadraticCurveTo(64, -150, 58, -195); }, 3);
  c.save(); c.translate(70, -240); c.rotate(-.5 - .12 * a + tit * 2); c.scale(1.12, 1.12); hyBas(c, { agiz: .6 + .4 * a, pilos: true, kas: .6 + .4 * a }); c.restore();
  c.restore();
  _hyKol(c, [[-130, 0], [-270, 10], [bx, by]], 100, 66);                         // arka kol: dümdüz geriye, bilekten ve dirsekten kavranmış
  if (n > 0) { _hyKol(c, [[-650 - cek * 34, 70], [-590, 200 + cek * 10], [bx - 20, by + 14]], 74, 58); hyEl(c, bx, by, 1.5, 1.2);          // üst kol aşağı, dirsek kırık, ön kol bileğe çıkar
    _hyKol(c, [[-690 - cek * 34, 200], [-520, 300], [-330, 96]], 72, 56); hyEl(c, -305, 70, 1.3, 1.15); }        // ikinci kol alttan dolanır, dirseği kavrar
  const ex = 250 + a * 14, ey = ray - 26;                                         // ön el küpeştede
  _hyKol(c, [[150, 40], [300, 190], [ex, ey - 40]], 94, 64); hyEl(c, ex, ey, .1, 1.15);
  c.restore();
}
