'use strict';
// Laistrygon limanı (Od. 10.80–132): dar ağızlı liman, on bir gemi içeride, kaptanın gemisi dışarıda bağlı; kayalıkların üstü devlerle dolar, kaya yağar.
// Devler Kiklop değil (iki göz): "insana değil devlere benziyorlardı" (10.120). Kaya her zaman iki elde ve ele değerek kalkar (kalkık yumruk / göğe açık kol okuması: 17 Aralık).
// Düzensiz yerleşim ve farklı evreler: eşit aralıklı özdeş figür sırası yok.
const LAI_LK = { hair: 'long', dalgaliSac: true, noCurls: true, beard: 'long', eyeS: .8, smooth: true, anat: true, noInner: false, garment: 'short', khiton: { col: '#3B2116', edge: 1.1 }, jaw: false, noBand: false };
function laiKaya(c, x, y, r, sd = 3) { c.fillStyle = '#3B2116'; c.strokeStyle = '#0E0907'; c.lineWidth = Math.max(2, r * .07); c.lineJoin = 'round'; c.beginPath();
  for (let i = 0; i < 9; i++) { const a = i / 9 * TAU, q = r * (.8 + noise1(i * 2.1, sd) * .34), px = x + Math.cos(a) * q * 1.1, py = y + Math.sin(a) * q * .78; i ? c.lineTo(px, py) : c.moveTo(px, py); } c.closePath(); c.fill(); c.stroke(); }
// dzLaiDev(c, x, y, s, dir, t, {kal, at, son}): kör dev çiziminden (kordev.js) türetilir, göz sıradan; (x, y) omuz ortası; dir 1 sağa bakar.
// kal: kaya göğüsten başın üstüne (iki elde), at: elden çıkış, son: kolların inişi. Kaya uçuşunu sahne çizer.
function dzLaiDev(c, x, y, s, dir, t, o = {}) { c.save(); c.translate(x, y); c.scale(-dir, 1); dzKorDev(c, 0, 0, s, t + (o.seed || 0), { kal: o.kal ?? 0, at: o.at ?? 0, son: o.son ?? 0, goz: false }); c.restore(); }
