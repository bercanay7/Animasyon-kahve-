'use strict';
// Sirenler bölümünün ilkelleri (K0, 14 Aralık 2026): yelkensiz gemi ve direk, Siren (kadın başlı kuş), kulağı tıkalı kürekçi,
// iki katlı friz paneli. Kaynak: Od. 12.37–54, 158–200; Siren Vazosu (British Museum 1843,1103.31, MÖ ~480).
// Simge notları (USLUP.md, HASSASIYET):
// - Direk + yatay seren + bağlı adam küçük boyda çarmıh okunur: seren YOK (yelken indirilmiş, rüzgâr kesildi: 12.168–171).
// - İpler gövdeye çapraz sarılır, kollar arkada (iki yana açık kol yok).
// - Koyu yuvarlak baş + açık nokta (göz ya da kulak tıkacı) karikatür okunur: kürekçiler kırmızı figür, balmumu kil yüz üstünde koyu konturlu.
// - Siren hale ve ışık konisi almaz; kanatlar yarı açık, haç biçimi değil.

// Yelkensiz gemi gövdesi: direk var, seren ve yelken yok. Kürekler suda. Döndürür: direğin dibi (güverte) yerel koordinatta.
function dzGemiDirek(c, x, y, s, t, o = {}) {
  const ink = DZ.ink, kaz = DZ.kaz;
  c.save(); c.translate(x, y); c.scale(s, s);
  const bob = Math.sin(t * 1.6) * 2.5, rl = Math.sin(t * 1.3) * .015; c.translate(0, bob); c.rotate(rl);
  // direk: çerçevenin üstünden taşar (tepesi görünmez)
  c.fillStyle = ink; c.fillRect(-3.5, -(o.direkH || 260), 7, (o.direkH || 260) - 22);
  // gövde (env.js ship ile aynı çizgi, yelkensiz)
  c.beginPath(); c.moveTo(-120, -20); c.quadraticCurveTo(-130, -46, -112, -58); c.lineTo(-104, -50);
  c.quadraticCurveTo(-104, -30, -90, -24); c.lineTo(96, -24); c.quadraticCurveTo(116, -26, 128, -46);
  c.lineTo(136, -44); c.quadraticCurveTo(130, -10, 108, 4); c.lineTo(-100, 4); c.quadraticCurveTo(-116, -2, -120, -20); c.fill();
  c.fillStyle = '#E9CFA4'; c.beginPath(); c.ellipse(106, -14, 7, 4, 0, 0, TAU); c.fill();
  c.fillStyle = ink; c.beginPath(); c.arc(107, -14, 2.4, 0, TAU); c.fill();
  c.strokeStyle = kaz; c.lineWidth = 1.6; c.beginPath(); c.moveTo(-96, -12); c.lineTo(92, -12); c.moveTo(-94, -4); c.lineTo(90, -4); c.stroke();
  c.strokeStyle = ink; c.lineWidth = 2.4;
  for (let i = 0; i < 9; i++) { const ox = -78 + i * 19, a = Math.sin(t * 3 + i * .1) * .25; c.beginPath(); c.moveTo(ox, -8); c.lineTo(ox - 14 + Math.sin(a) * 20, 26); c.stroke(); }
  c.restore();
}

// Direğe bağlı adam için ipler: figür çizildikten sonra, gövdeye çapraz ve direğe dolanan üç kuşak.
// (x, y): direğin figürle kesiştiği hizada ayak tabanı; h: figür boyu (px).
function dzIpler(c, x, y, h, t) {
  const gerg = Math.sin(t * 5) * .6; // bağlı adam asılınca ip gerilir
  const kusak = (y0, y1, w) => { // gövdeye sarılı bant: gövde genişliği kadar, aşağı kavisli (sarılış), uçları direğin ardına kaybolur
    const xa = x - h * .1, xb = x + h * .1, sag = h * .022;
    const yol = () => { c.beginPath(); c.moveTo(xa, y0); c.quadraticCurveTo(x, (y0 + y1) / 2 + sag, xb, y1 + gerg); };
    c.lineCap = 'butt';
    yol(); c.strokeStyle = DZ.ink; c.lineWidth = w + 3; c.stroke();
    yol(); c.strokeStyle = '#D9A066'; c.lineWidth = w; c.stroke();
    c.strokeStyle = DZ.ink; c.lineWidth = 1; // burgu çentikleri: ipin boyunca eğik (enine çentik nişangâh okunur)
    for (let k = .15; k < 1; k += .2) { const u = 1 - k, px = u * u * xa + 2 * u * k * x + k * k * xb, py = u * u * y0 + 2 * u * k * ((y0 + y1) / 2 + sag) + k * k * (y1 + gerg); c.beginPath(); c.moveTo(px - 2, py - 1.5); c.lineTo(px + 2, py + 1.5); c.stroke(); }
  };
  kusak(y - h * .70, y - h * .62, 5);   // göğüs: sağa iner
  kusak(y - h * .60, y - h * .68, 5);   // göğüs: sola iner (çapraz X)
  kusak(y - h * .40, y - h * .46, 4.5); // bel
  kusak(y - h * .16, y - h * .20, 4.5); // diz
}

// Siren: kadın başlı kuş (Siren Vazosu). Siyah kuş gövdesi (kil kazımalı tüy), kırmızı figür baş (kil profil, uzun siyah saç, kil saç bandı).
// o.sar: şarkı (ağız açıklığı 0..1), o.kanat: kanat açıklığı 0..1 (yarı açık üstü yok)
function dzSiren(c, x, y, s, dir, t, o = {}) {
  const K = '#C9703F', INK = DZ.ink, kan = Math.min(o.kanat ?? .3, .6);
  c.save(); c.translate(x, y); c.scale(s * dir, s); c.lineCap = 'round'; c.lineJoin = 'round';
  const nefes = Math.sin(t * 2.2 + (o.faz || 0)) * .8;
  // pençeler kayayı kavrar
  c.strokeStyle = INK; c.lineWidth = 2.2;
  for (const lx of [-3, 4]) { c.beginPath(); c.moveTo(lx, -14); c.lineTo(lx + 1, -4); c.lineTo(lx - 3, 0); c.moveTo(lx + 1, -4); c.lineTo(lx + 1, 0); c.moveTo(lx + 1, -4); c.lineTo(lx + 5, 0); c.stroke(); }
  // kuyruk: dar, uzun
  c.fillStyle = INK; c.beginPath(); c.moveTo(-10, -20); c.lineTo(-36, -25); c.lineTo(-37, -20); c.lineTo(-10, -15); c.closePath(); c.fill();
  // gövde: küçük, yumurta (iri gövde hindi ya da tavuk okunuyordu)
  c.beginPath(); c.ellipse(0, -20 + nefes * .3, 11, 7, -.15, 0, TAU); c.fill();
  // kanat: uzun ve ince, kuyruğun ötesine uzanır; kan kadar kalkar (yarı açığın üstü yok: haç okunmasın)
  c.save(); c.translate(7, -25); c.rotate(-.08 - kan * .8);
  c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(-18, -8, -46, -3); c.lineTo(-50, 0); c.quadraticCurveTo(-24, 4, 0, 4); c.closePath(); c.fill();
  c.strokeStyle = DZ.kaz; c.lineWidth = .9;
  c.beginPath(); c.moveTo(-2, 1.6); c.quadraticCurveTo(-22, -2, -44, -1); c.stroke(); // tüy sınırı boyuna
  for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-24 - k * 4.5, -1.6); c.lineTo(-27 - k * 4.5, 2); c.stroke(); } // uç tüyleri
  c.restore();
  // boyun ve baş: kırmızı figür
  const hx = 13, hy = -42 + nefes * .4;
  c.fillStyle = K; c.strokeStyle = INK; c.lineWidth = 1.2;
  c.beginPath(); c.moveTo(6, -24); c.quadraticCurveTo(9, -32, hx - 3, hy + 6); c.lineTo(hx + 3, hy + 7); c.quadraticCurveTo(14, -30, 12, -23); c.closePath(); c.fill(); c.stroke(); // boyun: ince, uzun
  c.save(); c.translate(hx, hy); c.scale(1.6, 1.6); c.translate(-hx, -hy); // baş büyük: kadın başı belirgin
  // saç: uzun, enseden sırta dökülür
  c.fillStyle = INK; c.beginPath(); c.moveTo(hx - 2, hy - 7); c.quadraticCurveTo(hx - 9, hy - 6, hx - 9, hy + 2); c.quadraticCurveTo(hx - 10, hy + 12, hx - 4, hy + 16); c.quadraticCurveTo(hx - 3, hy + 8, hx + 1, hy + 2); c.closePath(); c.fill();
  // yüz profili: alın, burun, dudak, çene
  c.fillStyle = K; c.beginPath();
  c.moveTo(hx - 3, hy - 6.5); c.quadraticCurveTo(hx + 3, hy - 9, hx + 5.5, hy - 4); c.lineTo(hx + 7.6, hy - .6); c.lineTo(hx + 5.6, hy);
  const ag = (o.sar ?? 0) * 1.6;
  c.lineTo(hx + 6, hy + 1.6); c.lineTo(hx + 4.6, hy + 2 + ag * .3); c.lineTo(hx + 5.6, hy + 2.8 + ag); c.quadraticCurveTo(hx + 4, hy + 6 + ag, hx, hy + 5.5); c.lineTo(hx - 2, hy + 2); c.closePath(); c.fill(); c.stroke();
  // saç tepesi ve bant
  c.fillStyle = INK; c.beginPath(); c.moveTo(hx - 3.5, hy - 6); c.quadraticCurveTo(hx + 2, hy - 10.5, hx + 5.2, hy - 5); c.quadraticCurveTo(hx + 1, hy - 7, hx - 2.5, hy - 3.5); c.closePath(); c.fill();
  c.strokeStyle = K; c.lineWidth = 1; c.beginPath(); c.moveTo(hx - 6, hy - 4); c.quadraticCurveTo(hx - 1, hy - 8, hx + 3.5, hy - 7.2); c.stroke();
  // göz: badem, bebek; kulak çizgisi
  c.fillStyle = '#E2B080'; c.strokeStyle = INK; c.lineWidth = .7; c.beginPath(); c.ellipse(hx + 2.8, hy - 2.6, 1.3, .7, 0, 0, TAU); c.fill(); c.stroke();
  c.fillStyle = INK; c.beginPath(); c.arc(hx + 3.2, hy - 2.6, .45, 0, TAU); c.fill();
  c.restore();
  c.restore();
}

// Kulağı tıkalı kürekçi (kırmızı figür, oturur, profil). Gövde çekişle öne-arkaya; gözler ileri, başlar eğik.
// o.faz: çekiş evresi (kürekçiler aynı anda eğilmesin: saf okunur), o.egim: gövde açısı farkı, o.bas: baş açısı farkı, o.kurek: kürek boyu (yerel).
function dzKurekci(c, x, y, s, t, i = 0, o = {}) {
  const K = '#C9703F', INK = DZ.ink, ph = Math.sin(t * 3 + (o.faz ?? i * .12)), lean = ph * .45 + (o.egim || 0);
  c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = 'round'; c.lineJoin = 'round';
  const ci = (fn, lw = 1.1) => { c.fillStyle = K; c.strokeStyle = INK; c.lineWidth = lw; c.beginPath(); fn(); c.fill(); c.stroke(); };
  const uzuv = (pts, w) => { c.beginPath(); pts.forEach(([px, py], k) => k ? c.lineTo(px, py) : c.moveTo(px, py)); c.strokeStyle = INK; c.lineWidth = w + 2.2; c.stroke(); c.strokeStyle = K; c.lineWidth = w; c.stroke(); };
  // oturak
  c.fillStyle = INK; c.fillRect(-14, -2, 24, 4);
  // bacaklar: dizler kalkık, ayak öndeki dayakta
  uzuv([[-4, -4], [10, -16], [20, -2]], 4.6);
  // gövde ve baş (kalçadan döner)
  c.save(); c.translate(-4, -4); c.rotate(-lean);
  ci(() => { c.moveTo(-5, 0); c.quadraticCurveTo(-8, -14, -3, -26); c.quadraticCurveTo(3, -29, 7, -25); c.quadraticCurveTo(8, -12, 5, 0); c.closePath(); });
  c.fillStyle = INK; c.beginPath(); c.moveTo(-5.5, 0); c.quadraticCurveTo(-7, -6, -6, -9); c.lineTo(6.5, -9); c.quadraticCurveTo(7, -4, 5.5, 0); c.closePath(); c.fill(); // perizoma
  // baş: hafif öne eğik, yüz ileri (sağa), kısa siyah saç, kısa sakal
  c.save(); c.translate(1.5, -30); c.rotate(.18 + (o.bas || 0));
  ci(() => { c.moveTo(-4.5, -4); c.quadraticCurveTo(0, -9, 4.5, -5.5); c.lineTo(6.6, -1.8); c.lineTo(4.8, -1.2); c.lineTo(5, 1.5); c.quadraticCurveTo(3, 5.5, -1, 5); c.quadraticCurveTo(-5, 3, -4.5, -4); });
  c.fillStyle = INK; c.beginPath(); c.moveTo(-5, -3.5); c.quadraticCurveTo(0, -9.5, 4.6, -5.4); c.quadraticCurveTo(0, -6, -2.5, -3); c.quadraticCurveTo(-3, 1, -5, 2.5); c.closePath(); c.fill(); // saç
  c.beginPath(); c.moveTo(4.6, 2); c.quadraticCurveTo(3.5, 6.5, -.5, 6); c.quadraticCurveTo(1.5, 4, 2.4, 1.8); c.closePath(); c.fill(); // sakal
  c.fillStyle = '#E2B080'; c.strokeStyle = INK; c.lineWidth = .6; c.beginPath(); c.ellipse(2.6, -2.6, 1.1, .6, 0, 0, TAU); c.fill(); c.stroke();
  c.fillStyle = INK; c.beginPath(); c.arc(3.1, -2.6, .4, 0, TAU); c.fill(); // göz ileri
  // balmumu görüntüde yok (anlatım söyler): kulaktaki topak kulaklık okunuyordu (merkez, 14 Aralık)
  c.restore();
  // kol: omuzdan küreğe uzanır, çekişte dirsek kırılır
  const el = .4 + (ph + 1) * .35;
  uzuv([[2, -21], [8 + Math.cos(el) * 4, -15 - Math.sin(el) * 2], [14, -14]], 3.4);
  c.restore();
  // kürek sapı: elden küpeşteye ve suya
  const hxp = -4 + (14 * Math.cos(lean) - 14 * Math.sin(lean)), hyp = -4 + (-14 * Math.cos(lean) - 14 * Math.sin(lean));
  c.strokeStyle = INK; c.lineWidth = 2.6; c.beginPath(); c.moveTo(hxp, hyp); c.lineTo(hxp + (o.kurek || 40), (o.kurek || 40) * .75); c.stroke();
  ci(() => c.arc(hxp, hyp, 2, 0, TAU), .9); // el
  c.restore();
}
