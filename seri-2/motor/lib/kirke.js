'use strict';
// Kirke (Od. 10.135–136 "güzel örgülü"; 12.127–141 uyarı): ilk kadın figürü. Elle çizim, haykir.js ile aynı teknik (siyah figür, kil kazıma, rezerve kenar).
// Vazo geleneğinde kadın teni beyaz boyanır; burada ESNEMEZ kural geçerli: karedeki bütün insanlar tek teknik (ten rengi farkı yok).
// Hassasiyet (üslup karesinde başlar): baş açık, saç örgülü ve bantlı (başörtüsü okuması yok); uzun peplos, omuzda iki iğne, bel kuşaklı; kollar çıplak.
// Elinde ince düz değnek (rhabdos, 10.238), ucu yere dönük: haç, asa-hilal ya da kırbaç biçimi yok. Kadeh ve dönüşüm bu videoda yok (senaryo yalnız uyarıyı alır).
// Duruş: ayakta, dik; bir kol ufku gösterir ama açık avuç değil: işaret parmağı, kol omuzdan aşağıda. Eğilme, diz çökme yok.
function krBas(c, o = {}) { // profil, SOLA bakar
  _hyBlk(c, () => { c.moveTo(96, -20); c.bezierCurveTo(100, -110, 30, -150, -40, -138); c.bezierCurveTo(-84, -130, -100, -98, -100, -64);   // kafa → alın
    c.lineTo(-106, -40); c.lineTo(-102, -24); c.lineTo(-132, 14); c.lineTo(-106, 22); c.lineTo(-112, 36); c.lineTo(-96, 44); c.lineTo(-104, 56);  // burun, dudaklar (kapalı)
    c.bezierCurveTo(-100, 84, -70, 98, -34, 92); c.bezierCurveTo(10, 84, 60, 60, 96, -20); });                                               // çene (sakalsız), boyun kökü
  _hyBlk(c, () => { c.moveTo(60, -92); c.bezierCurveTo(140, -110, 176, -50, 150, 0); c.bezierCurveTo(128, 34, 84, 22, 76, -20); });           // ensede topuz
  _hyKaz(c, () => { for (let i = 0; i < 5; i++) { c.moveTo(-70 + i * 34, -128 + Math.abs(i - 1.5) * 8); c.quadraticCurveTo(-50 + i * 34, -100, -64 + i * 36, -70); } c.moveTo(96, -70); c.quadraticCurveTo(126, -60, 120, -20); c.moveTo(112, -84); c.quadraticCurveTo(150, -56, 136, -6); }, 3); // örgü kazımaları
  _hyKaz(c, () => { c.moveTo(-98, -74); c.bezierCurveTo(-40, -96, 30, -92, 86, -58); }, 8, HY.bant);                                        // saç bandı
  _hyKaz(c, () => { c.moveTo(-88, -34); c.quadraticCurveTo(-68, -48, -48, -32); c.quadraticCurveTo(-68, -24, -88, -34); c.moveTo(-94, -54); c.quadraticCurveTo(-68, -66, -42, -52); }, 4); // göz (kazıma badem), kaş
  c.fillStyle = HY.kaz; c.beginPath(); c.arc(-70, -34, 4, 0, TAU); c.fill();
  _hyKaz(c, () => { c.moveTo(30, -22); c.quadraticCurveTo(46, -6, 30, 16); c.moveTo(34, 26); c.lineTo(34, 44); }, 3);                       // kulak, küpe
}
// dzKirke(c, x, y, s, t, {isaret 0..1}): (x, y) ayak tabanı; sola bakar. isaret: ufku gösteren kolun kalkışı.
function dzKirke(c, x, y, s, t, o = {}) {
  const is = o.isaret ?? 1, sal = Math.sin(t * 1.2) * .01;
  c.save(); c.translate(x, y); c.scale(s, s); c.rotate(sal);
  // değnek: arka elde, dik, ucu yerde
  _hyKaz(c, () => { c.moveTo(150, -640); c.lineTo(160, 0); }, 16, HY.kil); _hyKaz(c, () => { c.moveTo(150, -640); c.lineTo(160, 0); }, 9, HY.ink);
  _hyKol(c, [[70, -690], [130, -560], [152, -470]], 64, 48); hyEl(c, 154, -452, 1.6, .8);                                                  // arka kol değneği tutar
  // peplos: omuzdan yere düz sütun, etek ucunda hafif açılma; bel kuşağı; kıvrım kazımaları
  _hyBlk(c, () => { c.moveTo(-120, -700); c.bezierCurveTo(-60, -740, 60, -740, 110, -700); c.lineTo(120, -420); c.bezierCurveTo(140, -200, 150, -60, 170, 0); c.lineTo(-170, 0); c.bezierCurveTo(-150, -60, -130, -200, -124, -420); });
  _hyKaz(c, () => { for (let i = 0; i < 8; i++) { const u = i / 7, x0 = -100 + u * 200; c.moveTo(x0, -400); c.quadraticCurveTo(x0 * 1.15, -200, x0 * 1.42, -8); } }, 3.2);
  _hyKaz(c, () => { for (let i = 0; i < 6; i++) { const u = i / 5, x0 = -90 + u * 180; c.moveTo(x0, -690 + Math.abs(u - .5) * 40); c.lineTo(x0 * .96, -470); } }, 3);
  _hyKaz(c, () => { c.moveTo(-124, -440); c.quadraticCurveTo(0, -420, 120, -440); }, 10, HY.bant);                                          // kuşak
  _hyKaz(c, () => { c.moveTo(-170, -22); c.lineTo(170, -22); }, 5);                                                                          // etek kenarı
  c.fillStyle = HY.kil; for (const px of [-78, 70]) { c.beginPath(); c.arc(px, -706, 9, 0, TAU); c.fill(); }                                 // omuz iğneleri
  _hyBlk(c, () => { c.moveTo(-40, -700); c.lineTo(-30, -790); c.lineTo(40, -790); c.lineTo(50, -700); });                                    // boyun
  c.save(); c.translate(-6, -870); c.scale(.92, .92); krBas(c); c.restore();
  // ön kol: ufku gösterir; dirsek bükük, el omuz hizasının ALTINDA, işaret parmağı uzun (açık avuç ya da düz kol değil)
  const ex = -250 - is * 60, ey = -520 - is * 70;
  _hyKol(c, [[-96, -680], [-170, -520], [ex, ey]], 64, 44);
  c.save(); c.translate(ex, ey); c.rotate(-.25); _hyBlk(c, () => { c.moveTo(20, -22); c.bezierCurveTo(-10, -32, -40, -24, -46, -8); c.lineTo(-120, -14); c.lineTo(-120, 0); c.lineTo(-50, 8); c.bezierCurveTo(-40, 26, -6, 30, 20, 22); }, 5); // yumuk el + uzun işaret parmağı
  _hyKaz(c, () => { c.moveTo(-30, 4); c.lineTo(-8, 8); c.moveTo(-30, 14); c.lineTo(-10, 18); }, 2.6); c.restore();
  c.restore();
}
