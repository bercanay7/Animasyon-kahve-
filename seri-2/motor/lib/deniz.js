// Odysseia deniz ilkelleri (K0, 14 Aralık 2026; seri-2/USLUP.md, üslup denemesi F2'den damıtıldı).
// Vazo dili kuralları (Neon + Carbon + merkez, 14 Aralık):
// - bulanıklık ve hale yok;
// - siyah kütle = açık kil iç kazıma + ince açık kontur;
// - zemin düz.
// Bağımlılık: core.js, style.js, env.js (waveBand, ship), figure.js (figure, STY).
'use strict';
const DZ = { kaz: '#E2B080', kazA: 'rgba(226,176,128,.95)', kil: '#C9703F', ink: '#0E0907' };

// İnce açık kontur: çizimi dört yönde d px kaydırılmış açık gölgeyle çerçeveler (bulanıklık yok)
function dzKontur(c, fn, col = DZ.kaz, d = 2.2) {
  for (const [dx, dy] of [[d, 0], [-d, 0], [0, d], [0, -d]]) { c.save(); c.shadowColor = col; c.shadowBlur = 0; c.shadowOffsetX = dx; c.shadowOffsetY = dy; fn(c); c.restore(); }
  fn(c);
}

// Kazımalı dalga bandı: waveBand + açık kontur + tepe içinde kazıma çizgisi; büyük boyda (h ≥ 300) gövdeye açık sarmallar.
// Ayrı tuvalde çizilir (kazıma yalnız dalganın içine düşer), sonra çağıranın dönüşümüyle basılır.
let _DZ_CV = null;
function dzDalga(c0, x0, x1, y, h, ph, o = {}) {
  const col = o.col || DZ.ink, kaz = o.kaz || DZ.kazA;
  if (!_DZ_CV) _DZ_CV = makeCanvas(W, H);
  const c = _DZ_CV.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H);
  if (o.kontur !== false) waveBand(c, x0, x1, y - Math.max(3, h * .012), h, ph, DZ.kaz);
  waveBand(c, x0, x1, y, h, ph, col);
  c.save(); c.globalCompositeOperation = 'source-atop'; c.translate(0, h * .16);
  const w = h * 1.6, off = ((ph * w) % w + w) % w;
  c.strokeStyle = kaz; c.lineWidth = Math.max(3, h * .018); c.lineCap = 'round';
  for (let x = x0 - w * 2 + off; x < x1 + w; x += w) {
    c.beginPath(); c.moveTo(x + w * .1, y + h * .9);
    c.bezierCurveTo(x + w * .2, y + h * .35, x + w * .55, y + h * .1, x + w * .56, y + h * .42);
    c.bezierCurveTo(x + w * .56, y + h * .62, x + w * .42, y + h * .62, x + w * .44, y + h * .5);
    c.stroke();
  }
  c.restore();
  if (h >= 300 && o.sarmal !== false) {
    // gövde sarmalları: akış boyunca, düzensiz boyda; her dalga tepesinin altında tek büyük sarmal, gövdede küçükleri
    // (iki düzenli sıra duvar kâğıdı okunuyordu, merkezin G notu)
    c.save(); c.globalCompositeOperation = 'source-atop'; c.strokeStyle = 'rgba(226,176,128,.9)'; c.lineCap = 'round';
    const sx = h * 1.6, off2 = ((ph * sx) % sx + sx) % sx, r = rng(7);
    const sarmal = (cx, cy, R, lw, don) => { c.lineWidth = lw; c.beginPath(); for (let a = 0; a <= TAU * don; a += .12) { const rr = R * (1 - a / (TAU * (don + .3))); const px = cx + Math.cos(a + PI) * rr, py = cy + Math.sin(a + PI) * rr; a ? c.lineTo(px, py) : c.moveTo(px, py); } c.stroke(); };
    for (let k = 0, xx = x0 - sx * 2 + off2; xx < x1 + sx; xx += sx, k++) {
      sarmal(xx + sx * .52, y + h * 1.25, h * .46, h * .05, 1.9); // tepede tek büyük sarmal
      for (let j = 0; j < 3; j++) { // akış boyunca aşağı ve geriye kayan küçükler
        const u = (j + 1) / 4, R = h * (.12 + r() * .14);
        sarmal(xx + sx * (.52 - u * .55) + (r() - .5) * h * .3, y + h * (1.25 + u * 1.9) + (r() - .5) * h * .25, R, Math.max(3, R * .12), 1.2 + r() * .6);
      }
    }
    c.restore();
  }
  c0.drawImage(_DZ_CV, 0, 0);
}

// Kazımalı deniz: dzDalga satırları (arkadan öne koyulaşır)
function dzDeniz(c, x0, x1, y, rows, h, t, cols = ['#3B1B12', '#2A140E', '#1E0D09']) {
  for (let i = 0; i < rows; i++) dzDalga(c, x0, x1, y + i * h * .85, h * (1 + i * .12), t * (i % 2 ? .25 : -.2) + i * .37, { col: cols[i % cols.length], kontur: i === rows - 1 });
}

// Kürekli Odysseus gemisi: env.js ship() + kaplama kazıması + küpeşte üstünde kürekçi büstleri; açık konturla zeminden ayrılır.
// o.kurekci: kürekçi sayısı (0–6; seri boyunca azalır: tayfanın eksilmesi görünür), o.dumen: kıçta dümenci (Odysseus) büstü
function dzGemi(c, x, y, s, t, o = {}) {
  const n = o.kurekci ?? 4;
  dzKontur(c, cc => {
    ship(cc, x, y, s, t, DZ.ink, DZ.kaz, o.yelken || '#C9A27A');
    // kürekçiler: küpeşte üstünde baş ve omuz, kürek çekiş ritmiyle öne-arkaya
    cc.save(); cc.translate(x, y); cc.scale(s, s);
    const bob = Math.sin(t * 1.6) * 2.5, rl = Math.sin(t * 1.3) * .02; cc.translate(0, bob); cc.rotate(rl);
    cc.fillStyle = DZ.ink;
    for (let i = 0; i < n; i++) {
      // profil kürekçi: yüzü kıça (sola) dönük, kürek çekerken gövde öne-arkaya eğilir; omuz kamburu + kol + burunlu baş (kardan adam okunmasın)
      const bx = 70 - i * (130 / Math.max(1, n - 1)), ph = Math.sin(t * 3 + i * .1), lean = ph * .28;
      cc.save(); cc.translate(bx, -24); cc.rotate(lean);
      cc.beginPath(); cc.moveTo(-8, 0); cc.quadraticCurveTo(-11, -16, -4, -22); cc.quadraticCurveTo(5, -25, 9, -16); cc.lineTo(8, 0); cc.closePath(); cc.fill(); // gövde
      cc.beginPath(); cc.arc(-2, -28, 5, 0, TAU); cc.fill(); cc.beginPath(); cc.moveTo(-6.5, -29); cc.lineTo(-9.5, -27); cc.lineTo(-6.5, -25.5); cc.fill(); // baş + burun
      cc.restore();
      cc.strokeStyle = DZ.ink; cc.lineWidth = 2.6; cc.lineCap = 'round'; // kol: omuzdan küreğin sapına
      cc.beginPath(); cc.moveTo(bx - 4 + lean * 12, -40); cc.lineTo(bx - 14 + ph * 8, -14); cc.stroke();
    }
    if (o.dumen) { cc.beginPath(); cc.ellipse(-104, -40, 7, 10, -.2, 0, TAU); cc.fill(); cc.beginPath(); cc.arc(-102, -54, 5.6, 0, TAU); cc.fill(); }
    cc.restore();
  });
  // kaplama: gövdede iki yatay kil kazıması (konturdan sonra, gövdenin içinde)
  c.save(); c.translate(x, y); c.scale(s, s);
  const bob = Math.sin(t * 1.6) * 2.5, rl = Math.sin(t * 1.3) * .02; c.translate(0, bob); c.rotate(rl);
  c.strokeStyle = DZ.kaz; c.lineWidth = 1.3; c.lineCap = 'round';
  for (const yy of [-18, -4]) { c.beginPath(); c.moveTo(-100, yy); c.quadraticCurveTo(0, yy + 3, 100, yy - 2); c.stroke(); }
  c.restore();
}

// Stilize Zeus şimşeği: env.js bolt(), halesiz (vazo dilinde hale yok)
function dzSimsek(c, x, y, s, a) {
  // Zeus şimşeği: kırık zikzak gövde, iki ucu çatallı (düz çift uç küçük boyda mızrak okunuyordu, merkezin G notu); halesiz, koyu konturlu
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s);
  const yari = sg => { // tek yarı: merkezden uca zikzak + uçta üç çatal
    c.beginPath(); c.moveTo(-5, 0); c.lineTo(-7, 18 * sg); c.lineTo(3, 22 * sg); c.lineTo(-2, 44 * sg); c.lineTo(8, 48 * sg); c.lineTo(2, 72 * sg);
    c.lineTo(-6, 86 * sg); c.lineTo(4, 76 * sg); c.lineTo(6, 92 * sg); c.lineTo(10, 74 * sg); c.lineTo(18, 84 * sg); c.lineTo(12, 66 * sg);
    c.lineTo(16, 46 * sg); c.lineTo(6, 42 * sg); c.lineTo(11, 20 * sg); c.lineTo(1, 16 * sg); c.lineTo(5, 0); c.closePath(); c.fill(); c.stroke(); };
  c.fillStyle = '#E7B85E'; c.strokeStyle = DZ.ink; c.lineWidth = 2.4; c.lineJoin = 'miter';
  yari(-1); yari(1);
  c.fillStyle = DZ.ink; c.fillRect(-8, -5, 16, 10); // tutamak
  c.restore();
}
// Sarmal friz bulutu: pofuduk bulut yerine gökte düz bir sarmal şerit (vazodaki dalga ya da sarmal frizi gibi)
function dzBulutFriz(c, x0, x1, y, h, ph, col = '#2A140E', kaz = 'rgba(201,112,63,.7)') {
  c.save(); c.fillStyle = col; c.fillRect(x0, y, x1 - x0, h);
  c.strokeStyle = kaz; c.lineWidth = Math.max(2, h * .07); c.lineCap = 'round';
  const w = h * 1.4, off = ((ph * w) % w + w) % w;
  for (let x = x0 - w + off; x < x1 + w; x += w) { c.beginPath(); for (let a = 0; a <= TAU * 1.6; a += .15) { const rr = h * .36 * (1 - a / (TAU * 1.9)); const px = x + Math.cos(a + PI) * rr, py = y + h / 2 + Math.sin(a + PI) * rr; a ? c.lineTo(px, py) : c.moveTo(px, py); } c.stroke(); }
  c.strokeStyle = DZ.ink; c.lineWidth = 3; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.moveTo(x0, y + h); c.lineTo(x1, y + h); c.stroke();
  c.restore();
}

// Keskin kenarlı düz disk (güneş/ay): açık zeminde kil, koyu zeminde açık; koyu kontur
function dzDisk(c, x, y, r, col = DZ.kil) { c.save(); c.fillStyle = col; c.strokeStyle = DZ.ink; c.lineWidth = 3; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); c.stroke(); c.restore(); }

// Sayaç frizi (FILM_ISKELETI: sayılan kayıp, 12 gemi → 1 → yok): on iki küçük gemi silueti bir şeritte. Rakam yazısı yok;
// sayı gemilerin kendisi. kalan: 0..12 (kesirli olabilir: sönmekte olan gemi solar ve batar). Sönen gemi ince kontur izi olarak kalır.
function dzSayac(c, x, y, w, kalan, t, o = {}) {
  const n = o.n ?? 12, ad = w / n, s = ad / 300;
  c.save(); c.lineJoin = 'round';
  for (let i = 0; i < n; i++) {
    const a = Math.max(0, Math.min(1, kalan - i)), gx = x + ad * (i + .5), gy = y + (1 - a) * ad * .12 + Math.sin(t * 1.4 + i) * 1.2 * a;
    const govde = () => { c.beginPath(); c.moveTo(-120, -20); c.quadraticCurveTo(-130, -46, -112, -58); c.lineTo(-104, -50); c.quadraticCurveTo(-104, -30, -90, -24); c.lineTo(96, -24);
      c.quadraticCurveTo(116, -26, 128, -46); c.lineTo(136, -44); c.quadraticCurveTo(130, -10, 108, 4); c.lineTo(-100, 4); c.quadraticCurveTo(-116, -2, -120, -20); c.closePath(); };
    c.save(); c.translate(gx, gy); c.scale(s, s);
    govde(); c.strokeStyle = 'rgba(30,13,9,.45)'; c.lineWidth = 5; c.stroke();            // sönmüş geminin izi
    if (a > 0) { c.globalAlpha = a; govde(); c.fillStyle = DZ.ink; c.fill(); c.fillRect(-4, -110, 8, 90); c.fillStyle = '#C9A27A'; c.fillRect(-52, -106, 104, 52); c.strokeStyle = DZ.ink; c.lineWidth = 4; c.strokeRect(-52, -106, 104, 52); }
    c.restore();
  }
  c.restore();
}
