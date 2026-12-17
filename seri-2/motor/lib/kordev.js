'use strict';
// Kör dev yakın planı (Od. 9.481–486, 9.526–542): Polyphemos tepe doruğunu İKİ ELİYLE başının üstünde tutar, sonra fırlatır; alnında kör tek göz.
// Üretim bulguları (Neon, 17 Aralık): kol kayasız kalkmaz, kaya ele değer (kalkık yumruk ya da göğe açık iki kol selam/dua okundu); kör göz ilk bakışta okunur.
// Elle çizim, haykir.js ile aynı teknik (siyah figür, kil kazıma, rezerve kenar). Sola bakar (denize). Tanrı figürü yok; beddua bu planın sesidir.
function kdBas(c, o = {}) { // profil, SOLA bakar; alında tek göz çukuru: kapalı, üstünde verev yarık ve iki iz (üslupla; gerçekçi yara yok)
  const a = o.agiz ?? .6, ac = a * .5, cs = Math.cos(-ac), sn = Math.sin(-ac), R = (x, y) => [-30 + (x + 30) * cs - (y - 70) * sn, 70 + (x + 30) * sn + (y - 70) * cs], L = (x, y) => { const q = R(x, y); c.lineTo(q[0], q[1]); };
  // saç: arkaya ve omuza dökülen dalgalı kütle (kıvırcık top değil)
  _hyBlk(c, () => { c.moveTo(-60, -150); c.bezierCurveTo(60, -190, 170, -120, 170, -10); c.bezierCurveTo(175, 80, 150, 170, 190, 250); c.lineTo(60, 250); c.bezierCurveTo(40, 150, 60, 60, 20, 20); });
  _hyKaz(c, () => { for (let i = 0; i < 5; i++) { c.moveTo(60 + i * 22, -110 + i * 14); c.bezierCurveTo(100 + i * 18, -20, 70 + i * 22, 90, 100 + i * 20, 230); } }, 3.2);
  _hyBlk(c, () => { // yüz
    c.moveTo(110, -30); c.bezierCurveTo(110, -130, 30, -170, -50, -150); c.bezierCurveTo(-96, -138, -112, -100, -112, -62);
    c.lineTo(-124, -34); c.lineTo(-118, -16); c.lineTo(-160, 30); c.lineTo(-122, 40); c.lineTo(-130, 58);                 // kaş, burun, üst dudak
    c.lineTo(-30, 68); L(-124, 74); L(-120, 98); L(-150, 230); L(-40, 250);                                              // ağız V'si, alt dudak, uzun sakal
    const q = R(40, 150); c.quadraticCurveTo(q[0] + 30, q[1] - 30, 70, 80); c.bezierCurveTo(100, 50, 112, 10, 110, -30);
  });
  _hyKaz(c, () => { for (const [x0, y0, x1, y1] of [[-90, 100, -120, 215], [-62, 104, -84, 232], [-34, 104, -44, 238], [-6, 104, -6, 226]]) { const p = R(x0, y0), q = R(x1, y1); c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]); } }, 3.2); // sakal
  _hyKaz(c, () => { c.moveTo(44, -24); c.quadraticCurveTo(64, -6, 44, 18); }, 3.2); // kulak
  if (o.goz === false) { _hyKaz(c, () => { c.moveTo(-96, -40); c.quadraticCurveTo(-76, -54, -54, -38); c.quadraticCurveTo(-76, -30, -96, -40); c.moveTo(-104, -62); c.quadraticCurveTo(-76, -78, -46, -60); }, 5); return; } // Laistrygon: sıradan kazıma göz (kör tek göz değil)
  // tek göz: alnın ortasında (iki göz hizasının üstünde), büyük badem çukur; kapalı kapak çizgisi; kırmızı verev yarık ve aşağı iki iz
  _hyKaz(c, () => { c.moveTo(-104, -86); c.quadraticCurveTo(-64, -120, -18, -86); c.quadraticCurveTo(-62, -62, -104, -86); c.moveTo(-98, -86); c.quadraticCurveTo(-62, -74, -24, -86); }, 5, HY.kil);
  _hyKaz(c, () => { c.moveTo(-100, -108); c.lineTo(-26, -66); }, 9, HY.bant);
  _hyKaz(c, () => { c.moveTo(-74, -68); c.quadraticCurveTo(-80, -30, -72, 6); c.moveTo(-48, -66); c.quadraticCurveTo(-44, -40, -50, -18); }, 7, HY.bant);
  _hyKaz(c, () => { c.moveTo(-112, -128); c.quadraticCurveTo(-60, -150, -8, -122); }, 5);                                // tek kaş, çatık
}
function kdKaya(c, x, y, r, sd = 7) { c.fillStyle = '#3B2116'; c.strokeStyle = HY.ink; c.lineWidth = 6; c.lineJoin = 'round'; c.beginPath();
  for (let i = 0; i < 11; i++) { const a = i / 11 * TAU, q = r * (.8 + noise1(i * 2.1, sd) * .34), px = x + Math.cos(a) * q * 1.15, py = y + Math.sin(a) * q * .72; i ? c.lineTo(px, py) : c.moveTo(px, py); } c.closePath(); c.fill(); c.stroke();
  _hyKaz(c, () => { c.moveTo(x - r * .6, y - r * .1); c.lineTo(x - r * .1, y + r * .15); c.lineTo(x + r * .5, y - r * .05); c.moveTo(x - r * .2, y - r * .4); c.lineTo(x + r * .2, y - r * .25); }, 4, 'rgba(226,168,112,.55)'); // katman çizgileri; üstte birkaç ağaç yok (kaba okunur)
}
// dzKorDev(c, x, y, s, t, o): (x, y) omuz ortası. o.kal 0..1: kayanın kaldırılışı (0: kaya göğüste, iki elde; 1: başın üstünde), o.at 0..1: fırlatış (kaya elden ileri-sola çıkar), o.agiz
function dzKorDev(c, x, y, s, t, o = {}) {
  const kal = o.kal ?? 1, at = o.at ?? 0, son = o.son ?? 0, tit = Math.sin(t * 7) * .01 * kal;
  c.save(); c.translate(x, y); c.scale(s, s); c.rotate(.06 - at * .16 + tit);
  // kaya: ellerin tam üstünde/arasında; atışta sola-yukarı uçar
  const kx = -60 - Math.sin(PI * kal) * 330 - kal * 70 - at * 620, ky = 150 - kal * 790 - at * 60 + at * at * 420, kr = 210; // kaldırırken yüzün önünden (solundan) dolanır, başın üstünde durur
  const elL = [kx - 150, ky + 130], elR = [kx + 150, ky + 135];                                                 // eller kayanın altında iki yanda
  const lr = (p, q, u) => [p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u];
  const hL = at > .05 ? lr([-470 - at * 30, -220 + at * 470], [-360, 230], son) : elL, hR = at > .05 ? lr([-330 - at * 20, -280 + at * 600], [-190, 330], son) : elR; // atışta kollar öne-AŞAĞI savrulur ve farklı yüksekliklerde iner: omuz hizasında yatay ve paralel durmaz (düz kollu selam okuması: Neon/merkez, liman_v1) // atıştan sonra kollar ileri savrulur, sonra iner (havada kalmaz) // atıştan sonra kollar ileri savrulmuş (düz yukarı değil)
  _hyKol(c, [[90, -10], [130 - kal * 10, -120 - kal * 200], hR], 130, 84);                                         // arka kol: dirsek gövdenin ve başın ardında (sırttan taşan çıkıntı kambur/kopuk uzuv okundu)                                          // arka kol: dirsek dışarıda (yüzü kesmez)                                          // arka kol
  _hyGovde(c, 560, 900, 0);
  _hyBlk(c, () => { c.moveTo(-90, -80); c.lineTo(-60, -230); c.lineTo(80, -230); c.lineTo(110, -80); });
  c.save(); c.translate(-10, -260); c.rotate(-.12 + kal * .1 - at * .1); c.scale(1.25, 1.25); kdBas(c, { agiz: o.agiz ?? (.5 + at * .6), goz: o.goz }); c.restore();
  if (at < .3) kdKaya(c, kx, ky, kr);                                                                             // elden çıkınca kayayı sahne çizer (ekran uzayında uçuş)
  _hyKol(c, [[-170, 10], at > .05 ? [(-170 + hL[0]) / 2 - 10, (10 + hL[1]) / 2 - 50 * (1 - son)] : [-360 + kal * 10, -40 - kal * 250], hL], 130, 84); // atıştan sonra kol uzun ve açık (dar ters-V yok)                                       // ön kol (kayanın önünde biter)
  hyEl(c, hL[0], hL[1], -1.2, 1.5, at < .05); hyEl(c, hR[0], hR[1], -1.9, 1.5, at < .05);                           // iki el kayada
  c.restore();
}
