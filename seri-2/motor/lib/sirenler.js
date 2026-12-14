'use strict';
// Sirenler bölümünün ilkelleri (K0, 14 Aralık 2026): yelkensiz gemi ve direk, Siren (kadın başlı kuş), kulağı tıkalı kürekçi,
// iki katlı friz paneli. Kaynak: Od. 12.37–54, 158–200; Siren Vazosu (British Museum 1843,1103.31, MÖ ~480).
// Simge notları (USLUP.md, HASSASIYET):
// - Direk + yatay seren + bağlı adam küçük boyda çarmıh okunur: seren YOK (yelken indirilmiş, rüzgâr kesildi: 12.168–171).
// - İpler gövdeye çapraz sarılır, kollar arkada (iki yana açık kol yok).
// - ESNEMEZ: aynı karede bütün insanlar tek teknikle (siyah figür + kazıma); ten farkı köle ya da linç okunur (merkez + Carbon, 14 Aralık).
// - Koyu yuvarlak baş + içi dolu açık nokta göz karikatür okunur: göz kazıma badem. Balmumu görüntüde yok.
// - Siren hale ve ışık konisi almaz; kanatlar yarı açık, haç biçimi değil.

// Yelkensiz gemi gövdesi: direk var, seren ve yelken yok. Kürekler suda. Döndürür: direğin dibi (güverte) yerel koordinatta.
function dzGemiDirek(c, x, y, s, t, o = {}) {
  const ink = DZ.ink, kaz = DZ.kaz;
  c.save(); c.translate(x, y); c.scale(s, s);
  const bob = Math.sin(t * 1.6) * 2.5, rl = Math.sin(t * 1.3) * .015; c.translate(0, bob); c.rotate(rl);
  // direk: çerçevenin üstünden taşar (tepesi görünmez)
  c.fillStyle = ink; c.fillRect(-3.5, -(o.direkH || 260), 7, (o.direkH || 260) - 22);
  // ön ve arka istinga: direği pruva ve kıça bağlar (donanımsız direk kazık okunuyordu); seren yok, haç oluşmaz
  c.strokeStyle = ink; c.lineWidth = 1.6; c.beginPath(); c.moveTo(0, -(o.direkH || 260)); c.lineTo(126, -44); c.moveTo(0, -(o.direkH || 260)); c.lineTo(-110, -56); c.stroke();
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

// Siren: kadın başlı kuş (Siren Vazosu). Baştan kuyruğa siyah figür, kil kazımalı tüy, saç ve yüz çizgileri.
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
  // boyun ve baş: siyah figür + kil kazıma (sahnedeki insanlarla aynı teknik); yumuşak profil, dalgalı saç omza dökülür
  // (düz kesik ense + kalın düz saç Mısır ba kuşu, sfenks ya da maske okunuyordu)
  const hx = 13, hy = -42 + nefes * .4, L = '#C9703F';
  c.fillStyle = INK; c.beginPath(); c.moveTo(5, -24); c.quadraticCurveTo(9, -33, hx - 3, hy + 6); c.lineTo(hx + 3, hy + 7); c.quadraticCurveTo(14, -30, 12, -23); c.closePath(); c.fill(); // boyun
  c.save(); c.translate(hx, hy); c.scale(1.5, 1.5); c.translate(-hx, -hy);
  // saç: tepede yuvarlak kütle (küt iniş yok), enseden omza ayrı ayrı dalgalı bukleler (nemes okunmasın)
  c.beginPath(); c.moveTo(hx + 3.5, hy - 7.5); c.quadraticCurveTo(hx - 4, hy - 10, hx - 6.5, hy - 3.5); c.quadraticCurveTo(hx - 6.5, hy + .5, hx - 3.5, hy + 1.5); c.lineTo(hx + 1, hy - 4); c.closePath(); c.fill();
  c.lineCap = 'round';
  for (const [bx, by, uz] of [[-5.2, -1, 11], [-3.6, 0, 9.5], [-6.6, -2, 9]]) { // her bukle: kalın siyah dalgalı şerit, kil kenarla ayrılır
    const yol = () => { c.beginPath(); c.moveTo(hx + bx, hy + by); for (let k = 1; k <= 6; k++) c.lineTo(hx + bx + Math.sin(k * 1.3) * 1.3 - k * .25, hy + by + k * uz / 6); };
    yol(); c.strokeStyle = '#C9703F'; c.lineWidth = 2.3; c.stroke();
    yol(); c.strokeStyle = INK; c.lineWidth = 1.5; c.stroke(); // uçta top yok: bukle sonu yılan başı (Medusa) okunmasın
  }
  // yüz: yumuşak profil (alın, burun, dudak, yuvarlak çene)
  c.beginPath(); c.moveTo(hx - 1.5, hy - 6); c.quadraticCurveTo(hx + 3.5, hy - 8.5, hx + 5.2, hy - 4.2); c.quadraticCurveTo(hx + 6.6, hy - 1.6, hx + 7, hy - .6);
  const ag = (o.sar ?? 0) * 1.4;
  c.quadraticCurveTo(hx + 6, hy, hx + 5.6, hy + .4); c.lineTo(hx + 5.8, hy + 1.4); c.lineTo(hx + 4.9, hy + 1.8 + ag * .4); c.lineTo(hx + 5.6, hy + 2.6 + ag);
  c.quadraticCurveTo(hx + 5, hy + 5.6 + ag, hx + 1.5, hy + 5.4); c.quadraticCurveTo(hx - 1, hy + 4, hx - 1, hy + 1); c.closePath(); c.fill();
  // kazımalar: saç sınırı ve dalgaları, saç bandı, göz bademi, kulak, ağız
  c.strokeStyle = L; c.lineCap = 'round';
  c.lineWidth = .55; c.beginPath(); c.moveTo(hx + 4.2, hy - 6); c.quadraticCurveTo(hx + .5, hy - 5.8, hx - .5, hy - 1.5); c.quadraticCurveTo(hx - 1, hy + 2, hx - 2.5, hy + 4); c.stroke();
  c.lineWidth = .45; c.beginPath(); c.moveTo(hx - 5.2, hy - 4.2); c.quadraticCurveTo(hx - 1, hy - 8.6, hx + 3.6, hy - 7.2); c.stroke(); // ince diadem
  c.beginPath(); c.moveTo(hx - 4.4, hy - 6.2); c.quadraticCurveTo(hx - 5.8, hy - 4, hx - 5, hy - 1.5); c.moveTo(hx - 2, hy - 8); c.quadraticCurveTo(hx - 3.6, hy - 6, hx - 3, hy - 3.6); c.stroke(); // tepe bukle kazıması
  c.lineWidth = .5; c.beginPath(); c.moveTo(hx + 2, hy - 2.7); c.quadraticCurveTo(hx + 3.2, hy - 3.5, hx + 4.3, hy - 2.5); c.quadraticCurveTo(hx + 3.2, hy - 2, hx + 2, hy - 2.7); c.stroke(); // göz
  c.beginPath(); c.moveTo(hx - .2, hy - 1); c.quadraticCurveTo(hx - 1.2, hy + .4, hx, hy + 1.6); c.stroke(); // kulak
  c.beginPath(); c.moveTo(hx + 4.9, hy + 1.8 + ag * .4); c.lineTo(hx + 3.8, hy + 1.9 + ag * .3); c.stroke(); // ağız
  c.restore();
  c.restore();
}

// Kulağı tıkalı kürekçi (siyah figür + kil kazıma, Odysseus'la aynı teknik), oturur, profil; gözler ileri.
// ESNEMEZ (merkez + Carbon, 14 Aralık): aynı karede bütün insanlar tek teknikle çizilir; vazo tekniği ten rengi değildir.
// Uzuvlar ve gövde arasında kil ayırıcı kontur (rezerve kenar); göz kazıma badem, içi dolu açık nokta yok.
// o.faz: çekiş evresi (aynı anda eğilmesin: saf okunur), o.egim / o.bas: gövde ve baş açısı farkı, o.kurek: kürek boyu (yerel).
function dzKurekci(c, x, y, s, t, i = 0, o = {}) {
  const INK = DZ.ink, L = '#C9703F', ph = Math.sin(t * 3 + (o.faz ?? i * .12)), lean = ph * .45 + (o.egim || 0);
  c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = 'round'; c.lineJoin = 'round';
  const ci = (fn, lw = 1.1) => { c.fillStyle = INK; c.strokeStyle = L; c.lineWidth = lw; c.beginPath(); fn(); c.stroke(); c.fill(); };
  const uzuv = (pts, w) => { c.beginPath(); pts.forEach(([px, py], k) => k ? c.lineTo(px, py) : c.moveTo(px, py)); c.strokeStyle = L; c.lineWidth = w + 2.4; c.stroke(); c.strokeStyle = INK; c.lineWidth = w; c.stroke(); };
  const kaz = (fn, lw = .6) => { c.strokeStyle = L; c.lineWidth = lw; c.beginPath(); fn(); c.stroke(); };
  c.fillStyle = INK; c.fillRect(-14, -2, 24, 4); // oturak
  uzuv([[-4, -4], [10, -16], [20, -2]], 4.6);   // bacaklar: dizler kalkık
  kaz(() => { c.moveTo(9, -14); c.quadraticCurveTo(10.5, -13, 11.5, -14.5); });  // diz kapağı
  c.save(); c.translate(-4, -4); c.rotate(-lean);
  ci(() => { c.moveTo(-5, 0); c.quadraticCurveTo(-8, -14, -3, -26); c.quadraticCurveTo(3, -29, 7, -25); c.quadraticCurveTo(8, -12, 5, 0); c.closePath(); });
  kaz(() => { c.moveTo(-5.8, -9); c.lineTo(6.6, -9); });                                    // perizoma beli
  kaz(() => { c.moveTo(4, -22); c.quadraticCurveTo(1, -19, 2.5, -15); c.moveTo(-1, -13); c.quadraticCurveTo(1.5, -11.5, 4.5, -12.5); }); // göğüs ve karın kazıması
  c.save(); c.translate(1.5, -30); c.rotate(.18 + (o.bas || 0));
  ci(() => { c.moveTo(-4.5, -4); c.quadraticCurveTo(0, -9, 4.5, -5.5); c.lineTo(6.6, -1.8); c.lineTo(4.8, -1.2); c.lineTo(5, 1.5); c.quadraticCurveTo(3, 5.5, -1, 5); c.quadraticCurveTo(-5, 3, -4.5, -4); }, .9);
  kaz(() => { c.moveTo(4.4, -5.2); c.quadraticCurveTo(0, -6.2, -2.5, -3); c.quadraticCurveTo(-3, 1, -4.8, 2.4); }, .55);   // saç sınırı
  kaz(() => { c.moveTo(4.8, 1.6); c.quadraticCurveTo(2.6, 2.4, 1.2, 1.2); c.quadraticCurveTo(.4, 3.2, -.6, 5); }, .55);    // sakal sınırı
  kaz(() => { c.moveTo(1.6, -2.7); c.quadraticCurveTo(2.7, -3.5, 3.8, -2.6); c.quadraticCurveTo(2.7, -2, 1.6, -2.7); }, .5); // göz: kazıma badem
  kaz(() => { c.moveTo(-1.8, -1.6); c.quadraticCurveTo(-2.8, -.2, -1.6, 1); }, .5);                                         // kulak
  c.restore();
  const el = .4 + (ph + 1) * .35;
  uzuv([[2, -21], [8 + Math.cos(el) * 4, -15 - Math.sin(el) * 2], [14, -14]], 3.4); // kol
  c.restore();
  const hxp = -4 + (14 * Math.cos(lean) - 14 * Math.sin(lean)), hyp = -4 + (-14 * Math.cos(lean) - 14 * Math.sin(lean));
  c.strokeStyle = INK; c.lineWidth = 2.6; c.beginPath(); c.moveTo(hxp, hyp); c.lineTo(hxp + (o.kurek || 40), (o.kurek || 40) * .75); c.stroke();
  ci(() => c.arc(hxp, hyp, 2, 0, TAU), .9); // el
  c.restore();
}

// Şarkının görünür akışı (kullanıcının referansı, linol baskıda telden yükselen sarmal sürü; 14 Aralık):
// SÜREKLİ KURDELE: birbirine örülen iki ince dalgalı çizgi, üstünde 4–5 büyük sarmal; Odysseus'a yaklaştıkça büyür (akan dalga frizi).
// Ayrık küçük sarmallar sıra hâlinde el yazısı satırı okunuyordu (dua ya da büyü metni çağrışımı, merkez): tek tek harfe benzer kıvrım YOK.
// Kulağı tıkalı tayfaya uzanmaz. Hale ya da ışık konisi değil.
// a: başlangıç (Siren ağzı), b: bitiş (kulak), kv: kavis yüksekliği (px), o.n: büyük sarmal sayısı, o.r: en büyük sarmal yarıçapı, o.g: örgü genliği
function dzSarki(c, a, b, t, kv = -120, o = {}) {
  const n = o.n ?? 5, R = o.r ?? 30, G = o.g ?? 9, cx = (a[0] + b[0]) / 2, cy = Math.min(a[1], b[1]) + kv;
  const P = u => { const v = 1 - u; return [v * v * a[0] + 2 * v * u * cx + u * u * b[0], v * v * a[1] + 2 * v * u * cy + u * u * b[1]]; };
  const N = u => { const e = .002, p0 = P(Math.max(0, u - e)), p1 = P(Math.min(1, u + e)), dx = p1[0] - p0[0], dy = p1[1] - p0[1], l = Math.hypot(dx, dy) || 1; return [-dy / l, dx / l, dx / l, dy / l]; };
  const COL = '#E9CFA4';
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  // iki örgü çizgisi: karşıt evrede dalgalanır, genlik uca doğru biraz artar
  for (const sg of [1, -1]) {
    c.beginPath();
    for (let k = 0; k <= 160; k++) {
      const u = k / 160, [px, py] = P(u), [nx, ny] = N(u), g = G * (.6 + .6 * u) * Math.sin(u * TAU * 5 - t * 4) * sg;
      k ? c.lineTo(px + nx * g, py + ny * g) : c.moveTo(px + nx * g, py + ny * g);
    }
    c.strokeStyle = COL; c.lineWidth = 3.2; c.stroke();
  }
  // büyük sarmallar: kurdelenin üst kenarından kıvrılan dalga tepeleri, akışla ilerler ve uca doğru büyür
  for (let k = 0; k < n; k++) {
    const u = (((k + .5) / n + t * .05) % 1) * .82, [px, py] = P(u), [nx, ny, tx, ty] = N(u), r = R * (.35 + .65 * u / .82); // en büyüğü başın önünde, yüzü örtmez
    const ox = px - nx * r * .9, oy = py - ny * r * .9, ang0 = Math.atan2(ny, nx); // sarmal merkezi kurdelenin üstünde
    c.beginPath(); c.moveTo(px - tx * r * 1.2, py - ty * r * 1.2); // kurdeleden kalkan sap
    for (let q = 0; q <= TAU * 1.6; q += .12) { const rr = r * (1 - q / (TAU * 1.9)), ang = ang0 + q; c.lineTo(ox + Math.cos(ang) * rr, oy + Math.sin(ang) * rr); }
    c.strokeStyle = COL; c.lineWidth = Math.max(2.6, r * .13); c.stroke();
  }
  c.restore();
}
