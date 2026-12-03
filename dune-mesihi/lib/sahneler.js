// sahneler.js (Dune Mesihi gövde): 44 plan, PLANLAR.md ile aynı numaralar. Her plan cümleye (S) ya da kelimeye (Wd / "B04@kelime") bağlı.
// Üslup K3: mürekkep + tek mavi (DC.BLUE) yalnız görü. Her plan ilk saniyeden hareket eder (yavaş yaklaşma + sözcüğe bağlı eylem).
// ◆ işaretli planlarda dar koridor (DC.koridor). Hassasiyet notları plan başında.
'use strict';
const { ss, seg, lerp, clamp, vnoise, eio, eo } = LIB;
const G1 = HAREKET.yuruyus({ tip: 'yuru' });
const NIGHT = { bleed: 8, rim: 1.15, vig: .34, warm: .45 }, ICERI = { bleed: 7, rim: 1, vig: .42, warm: .55 }, AYR = { bleed: 6, rim: 1, vig: .3, warm: .5 };
const K = (t, a, d = .8) => ss(seg(t, a, a + d));
const W = (id, w, n = 0) => Wd(id, w, n);

// ---------------- ortak yardımcılar ----------------
// figür: duran ya da yerinde yürüyen (x ve faz aynı hızdan: ayak kaymaz). o: DC.paul seçenekleri + yuru, hiz, dir
function figur(L, x, gy, s, t, o = {}) {
  const dir = o.dir ?? 1;
  if (o.yuru) { const h = o.hiz ?? 1, faz = t * h / G1.tur + (o.faz0 || 0); return DC.paul(L, { x: x + dir * G1.hiz * s * t * h, faz, go: 1, poz: G1.poz(faz, 1) }, gy, s, o); }
  return DC.paul(L, { x, faz: .25, go: 0, poz: G1.poz(.25, 0) }, gy, s, { ...o, kolEk: o.kolEk || [.06, .1 + .03 * Math.sin(t * 1.3 + x)] });
}
const figX = (x, s, t, o = {}) => x + (o.dir ?? 1) * G1.hiz * s * t * (o.hiz ?? 1);
// çöl zemini: gök + uzak + orta kumul (parallaks) + düz yürüme zemini gy
function col(L, cx, z, t, o = {}) {
  DC.camK(L, cx, 540, z, .08); DC.gok(L, o.gok ?? .86, o.alt ?? .48);
  const uz = { y: o.uy ?? 600, amp: 38, f: .0042, ph: o.ph ?? 1.1, skew: 50, tone: .72, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .5, seed: o.sd ?? 3, fall: 260, x0: -1800, x1: 4400 };
  if (o.ufuk) { const u = []; for (let x = o.ufuk[0]; x <= o.ufuk[1]; x += 40) u.push([x, DC.sirt(x, uz) - 4]); DC.B(L, u, { w: 3.4, tone: .95, dry: .25, prof: 'tip', seed: 7, p: o.ufukP ?? 1 }); }
  DC.kumul(L, uz);
  if (o.saray) DE.saray(L, o.saray[0], DC.sirt(o.saray[0], uz) + 18, o.saray[1]);
  DC.camK(L, cx, 540, z, .4);
  if (o.orta !== false) DC.kumul(L, { y: o.my ?? 740, amp: 110, f: .0024, ph: (o.ph ?? 1.1) + 1.2, skew: 140, tone: .78, g0: .62, g1: 1.2, lee: .5, lw: 4, ltone: .75, seed: (o.sd ?? 3) + 2, fall: 420, x0: -1800, x1: 4800 });
  DC.camK(L, cx, 540, z, 1);
  if (o.gy) { const c = L.cw, zp = [[-3000, o.gy - 20], [6000, o.gy - 26], [6000, 2000], [-3000, 2000]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 4, 6); c.restore(); INK.mass(c, zp, o.zt ?? .9, 4, 6, [0, o.gy, 0, o.gy + 400, .72, 1.12]); DC.yikama(L, -1500, o.gy, 3500, o.gy + 300, 20, .05, 61); }
}
// iç mekân: taş duvar (pencere delikli), zemin, gece; pen: [x,y,w,h] ya da null
function oda(L, t, o = {}) {
  const c = L.cw, pen = o.pen ? DE.rect(...o.pen) : null;
  if (pen) { INK.mass(c, pen, .5, 0, 2, [0, o.pen[1], 0, o.pen[1] + o.pen[3], 1, .45]); const k = { y: o.pen[1] + o.pen[3] * .8, amp: 26, f: .004, ph: .3, skew: 20, tone: .55, g0: .8, g1: 1, lw: 2, ltone: .6, seed: 4, x0: o.pen[0], x1: o.pen[0] + o.pen[2], fall: 40, ort: false, doku: false }; c.save(); c.clip(DE.yol2D(pen)); DC.kumul(L, k); c.restore(); }
  DE.delikli(c, DE.rect(-400, -300, 2800, 1300), pen ? [pen] : [], o.duvar ?? .6, [300, 900, 1700, 0, .7, 1.15]);
  let y = 60;
  for (let r = 0; y < (o.zy ?? 930) - 40; r++) {
    DC.S(L, [[-300, y], [700, y + 4], [1400, y - 3], [2300, y + 2]], { w: 3, tone: .6, dry: .85, prof: 'even', seed: 300 + r });
    const h = 120 + vnoise(r * 2.7) * 60;
    for (let k = 0; k < 6; k++) { const x = (r % 2 ? 200 : 20) + k * 410 + vnoise(r * 7 + k) * 90 - 200; if (pen && x > o.pen[0] - 20 && x < o.pen[0] + o.pen[2] + 20 && y > o.pen[1] - 20 && y < o.pen[1] + o.pen[3]) continue; DC.S(L, [[x, y + 10], [x + 3, y + h - 12]], { w: 2.4, tone: .5, dry: .9, prof: 'even', seed: 400 + r * 9 + k }); }
    y += h;
  }
  if (pen) { DC.S(L, [[o.pen[0] - 12, o.pen[1] - 6], [o.pen[0] + o.pen[2] + 12, o.pen[1] - 6]], { w: 7, tone: .9, dry: .35, prof: 'even', seed: 9 }); DC.S(L, [[o.pen[0] - 12, o.pen[1] + o.pen[3] + 6], [o.pen[0] + o.pen[2] + 12, o.pen[1] + o.pen[3] + 6]], { w: 10, tone: .9, dry: .35, prof: 'even', seed: 10 }); }
  const zy = o.zy ?? 930;
  INK.mass(c, [[-400, zy], [2400, zy - 10], [2400, 1400], [-400, 1400]], .5, 3, 11, [0, zy, 0, zy + 200, .8, 1]);
  DC.S(L, [[-300, zy], [900, zy - 6], [2300, zy - 2]], { w: 6, tone: .85, dry: .4, prof: 'even', seed: 12 });
}
// kurye eli ve masası olan ayrıntı planı zemini
const yazi = (L, s, x, y, px = 34, a = 1, o = {}) => { const c = L.cd; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = a * (o.tone ?? .85); c.fillStyle = '#000'; c.font = (o.font || 'italic 500 ') + px + 'px "Cormorant Garamond", serif'; c.textAlign = o.align || 'left'; c.fillText(s, x, y); c.restore(); };
// görü: Paul'ün başı (¾) ve kafatası içinde oval görü penceresi (K kapağının dili). icerik(L) pencerenin içine çizer
function basGoru(L, cx, cy, s, icerik, o = {}) {
  const c = L.cw, bas = DC.basPts(cx, cy, s);
  for (const cc of [L.cw, L.cd, L.cc]) { cc.save(); cc.clip(DE.yol2D(bas)); }
  if (icerik) icerik(L);
  const EX = cx + .07 * s, EY = cy - .36 * s, RX = .42 * s, RY = .26 * s, ac = o.ac ?? 1;
  c.save(); c.translate(EX, EY); c.scale(1, RY / RX); const g = c.createRadialGradient(0, 0, 0, 0, 0, RX);
  g.addColorStop(0, `rgba(0,0,0,${.985 * (1 - ac)})`); g.addColorStop(.66, `rgba(0,0,0,${.985 * (1 - ac)})`); g.addColorStop(.84, `rgba(0,0,0,${.55 + .43 * (1 - ac)})`); g.addColorStop(1, 'rgba(0,0,0,.985)');
  c.fillStyle = g; c.fillRect(-4 * RX, -8 * RX, 8 * RX, 16 * RX); c.restore();
  for (const cc of [L.cw, L.cd, L.cc]) cc.restore();
  return { EX, EY, RX, RY };
}

// görüdeki kız: mavi kontur; önce baş, sonra A biçimli elbise, iki kısa bacak (kemer/mezar taşı biçimi okunmasın: üstü yuvarlak dikdörtgen yok)
function kizMavi(L, x, y, s, p) {
  const yuv = []; for (let i = 0; i <= 18; i++) { const a = i / 18 * Math.PI * 2; yuv.push([x + Math.cos(a) * 11 * s, y - 74 * s + Math.sin(a) * 12 * s]); }
  DC.B(L, yuv, { w: 3.6, tone: .95, dry: .2, prof: 'even', seed: 901, p: clamp(p * 3) });
  DC.B(L, [[x - 6 * s, y - 60 * s], [x - 24 * s, y - 14 * s], [x + 24 * s, y - 14 * s], [x + 6 * s, y - 60 * s]], { w: 3.6, tone: .95, dry: .2, prof: 'even', seed: 902, p: clamp(p * 3 - 1) });
  DC.B(L, [[x - 8 * s, y - 14 * s], [x - 9 * s, y]], { w: 3.4, tone: .95, dry: .2, prof: 'even', seed: 903, p: clamp(p * 3 - 2) });
  DC.B(L, [[x + 8 * s, y - 14 * s], [x + 9 * s, y]], { w: 3.4, tone: .95, dry: .2, prof: 'even', seed: 904, p: clamp(p * 3 - 2) });
  DC.B(L, [[x - 8 * s, y - 52 * s], [x - 18 * s, y - 34 * s]], { w: 3, tone: .95, dry: .2, prof: 'even', seed: 905, p: clamp(p * 3 - 1.5) });   // kısa kollar (piktogram/piyon okunmasın)
  DC.B(L, [[x + 8 * s, y - 52 * s], [x + 18 * s, y - 34 * s]], { w: 3, tone: .95, dry: .2, prof: 'even', seed: 906, p: clamp(p * 3 - 1.5) });
  DC.B(L, [[x - 10 * s, y - 80 * s], [x - 13 * s, y - 64 * s]], { w: 2.6, tone: .95, dry: .2, prof: 'even', seed: 907, p: clamp(p * 3 - .5) });   // saç çizgisi
}

// görü penceresi (tur 2): Paul'ün koyu başı ¾ kadrajın solunda, sağa bakar; görü başın DIŞINDA, önünde, göz hizasının altında
// karanlıkta mürekkep yıkamasıyla açılan yumuşak kenarlı ayrı bir pencere (başla teması yok; başın üstünde ışık yok: hale/nur okunmasın).
function goruPencere(L, t, ac, icerik, o = {}) {
  const c = L.cw, EX = o.ex ?? 1300, EY = o.ey ?? 660, RX = o.rx ?? 400, RY = o.ry ?? 230;
  INK.mass(c, DE.rect(-200, -200, 2400, 1500), .72, 0, 3, [0, 0, 0, 1080, 1.05, .9]); DC.yikama(L, -200, -100, 2100, 1100, 26, .04, 93);   // zemin orta koyu: baş silueti seçilsin
  if (ac > .01) {
    c.save(); c.globalCompositeOperation = 'destination-out'; c.translate(EX, EY); c.scale(1, RY / RX);
    const g = c.createRadialGradient(0, 0, 0, 0, 0, RX); g.addColorStop(0, `rgba(0,0,0,${.75 * ac})`); g.addColorStop(.55, `rgba(0,0,0,${.6 * ac})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.fillRect(-RX, -RX, 2 * RX, 2 * RX); c.restore();
    for (const cc of [L.cw, L.cd, L.cc]) { cc.save(); cc.beginPath(); cc.ellipse(EX, EY, RX * .78, RY * .78, 0, 0, Math.PI * 2); cc.clip(); }
    DC.kumul(L, { y: EY + RY * .35, amp: 26, f: .006, ph: .9, skew: 30, tone: .5 * ac, g0: .6, g1: 1.1, lw: 2.5, ltone: .6 * ac, seed: 95, x0: EX - RX, x1: EX + RX, fall: 120, ort: false, doku: false });
    if (icerik) icerik(L, EX, EY, RX, RY);
    for (const cc of [L.cw, L.cd, L.cc]) cc.restore();
  }
  const H = DC.bas34(L, o.bx ?? 470, o.by ?? 500, o.bs ?? 600, { dir: -1 });
  DC.S(L, [[.36, .62], [.70, .74 + .004 * Math.sin(t * 1.3)], [.86, .92]].map(H.P), { w: 14, tone: .95, dry: .3, prof: 'robe', seed: 41 });
}

// insan ayak izi (kumda, mürekkep; mavi değil): topuk, daralan orta, geniş taban, beş küçük parmak. sc ölçek, sol: sol ayak
function ayakIzi(L, x, y, ang, sc, a, sol, sd) {
  if (a <= 0) return; const ca = Math.cos(ang), sa = Math.sin(ang), T = ([u, v]) => [x + (u * ca - v * sa) * sc, y + (u * sa + v * ca) * sc], m = sol ? -1 : 1;
  const g = [[-150, -50], [-90, -62], [10, -50], [110, -70], [170, -50], [190, 0], [170, 46], [100, 56], [10, 34], [-90, 52], [-150, 46], [-175, 0]].map(([u, v]) => [u, v * m]);
  INK.mass(L.cw, DC.yumusat(g, 4).map(T), .5 * a, 2 * sc, sd);
  if (sc > .4) DC.S(L, DC.yumusat(g, 4).slice(0, 26).map(T), { w: 4 * sc, tone: .65 * a, dry: .6, prof: 'even', seed: sd + 1 });
  [[226, -46, 22], [222, -12, 15], [212, 14, 13], [198, 36, 12], [180, 54, 11]].forEach(([u, v, r], i) => INK.blot(L.cw, ...T([u, v * m]), r * sc, .5 * a, 0, 1, sd + 5 + i));
}

// ================= A: Kanca =================
// P01 A01 Y→O: kumda tek dik figür, önünde soluk mavi izler; "kör"de kamera yüze yaklaşır, göz yeri koyu
plan('P01', 'A01', (L, st) => {
  const t = st.lt, kk = K(st.t, W('A01', 'kör'), 1.6), s = 6.2, gy = 900, x0 = 700;
  const fx = figX(x0, s, t, { hiz: .35 }), z = lerp(1.0, 1.9, eio(kk)), cy = lerp(560, 300, eio(kk));
  col(L, fx + 120, z, t, { gy, my: 760 });
  cam(L, fx + 120 + 60 * kk, cy, z);
  for (let k = 1; k <= 8; k++) DC.iz(L, fx + 40 + k * 140, gy + (k % 2 ? 8 : -4), 4, .7 * Math.pow(.84, k) * clamp(t / 1.2), 0, true);
  figur(L, x0, gy, s, t, { yuru: true, hiz: .35 });
  return NIGHT;
});
// P02 A02 G ◆: yukarıdan; ayrılan birçok iz tek dar geçitte birleşir; "bir tek şeyi"nde geçidin sonunda bir iz eksik kalır
plan('P02', 'A02', (L, st) => {
  const t = st.lt, z = 1 + .06 * eio(st.p);
  cam(L, 960, 540, z);
  INK.mass(L.cw, DE.rect(-200, -200, 2400, 1500), .5, 0, 3, [0, 0, 1920, 1080, .8, 1.1]); DC.yikama(L, -100, -100, 2000, 1100, 30, .06, 5);
  // kuşbakışı kumullar: hilal değil, uzun eğri sırtlar
  for (let k = 0; k < 6; k++) { const y = 90 + k * 180, p = []; for (let i = 0; i <= 10; i++) p.push([-100 + i * 210, y + Math.sin(i * .8 + k) * 40]); DC.S(L, p, { w: 30, tone: .5, dry: .85, prof: 'lens', seed: 120 + k }); }
  // geçit: iki koyu kaya kütlesi, aralarında dar boşluk (x≈1180)
  // geçidin iki yanı: kadrajın dışına taşan uzun, düzensiz kaya sırtları (kapalı oval çift değil)
  INK.mass(L.cw, [[700, -100], [1150, -100], [1130, 200], [1172, 420], [1166, 700], [1120, 1200], [760, 1200], [820, 700], [740, 300]], .64, 8, 31);
  INK.mass(L.cw, [[1216, -100], [1700, -100], [1640, 400], [1720, 800], [1680, 1200], [1236, 1200], [1212, 820], [1224, 520], [1200, 240]], .6, 8, 32);
  // izler: soldan dağınık gelir, geçitte birleşir
  const gx = 1190, gy = 560, ap = clamp(t / 3);
  for (let k = 0; k < 7; k++) { const sx = 60 + vnoise(k) * 200, sy = 80 + k * 150; DC.S(L, INK.qpts(sx, sy, lerp(sx, gx, .6), lerp(sy, gy, .2), gx - 20, gy, 10), { w: 3, tone: .7, dry: .85, prof: 'even', seed: 140 + k, p: ap }); }
  // geçitten sonra tek mavi iz dizisi; "tek"te sondaki bir iz eksik
  const eksik = st.t > W('A02', 'tek');
  for (let k = 0; k < 9; k++) { if (eksik && k === 7) continue; DC.iz(L, gx + 30 + k * 70, gy + (k % 2 ? 8 : -8), 3, .85 * clamp(t / 2 - k * .1), 0, true); }
  { const fx = 1000 + t * 22, fy = gy + 4 + Math.sin(t * 6) * 2;   // kuşbakışı figür: omuz ovali + baş
    INK.mass(L.cw, DC.yumusat([[fx - 14, fy - 22], [fx + 10, fy - 20], [fx + 14, fy], [fx + 10, fy + 20], [fx - 14, fy + 22], [fx - 18, fy]], 4), .95, .5, 35); INK.blot(L.cw, fx + 4, fy, 11, .98, 0, 1, 36); }
  DC.koridor(L, .45 + .25 * eio(st.p), t, { cx: 1100, w: 760 });
  return NIGHT;
});
// P03 A03 A (son okuma): kitap kameraya yaklaşır ve kapak açılır (sayfa çevrilme hareketi); kapak bizim çizimimiz, yazısız; köşede 1969; büyük not
plan('P03', 'A03', (L, st) => {
  const t = st.lt, z = 1 + .35 * eio(st.p);
  cam(L, 1010, 540, z);
  DE.masa(L, .74, 9);
  const ac = eio(clamp((st.t - W('A03', 'romanı')) / 1.4)), f = Math.cos(Math.PI * ac);   // kapak menteşe (sırt) etrafında döner: genişlik çarpanı
  const x0 = 750, y0 = 170, w = 520, h = 700;
  // sağ sayfa (kapak açılınca görünür): kâğıt, okunmaz satırlar, küçük çizim (kumul + tek iz)
  DE.sayfa(L, DE.rect(x0, y0, w, h), .05);
  DE.satirlar(L, x0 + 50, y0 + 70, w - 110, 9, 34, { seed: 31, tone: .45 });
  DC.S(L, [[x0 + 60, y0 + 560], [x0 + 200, y0 + 520], [x0 + 320, y0 + 550], [x0 + 460, y0 + 515]], { w: 4, tone: .8, dry: .5, prof: 'even', seed: 32 });
  if (f > 0) {   // kapak sağ sayfanın üstünde, menteşeden kısalarak döner
    const ww = w * f, kap = [[x0, y0], [x0 + ww, y0 - 18 * (1 - f)], [x0 + ww, y0 + h + 18 * (1 - f)], [x0, y0 + h]];
    DE.silHepsi(L, kap); INK.mass(L.cw, kap, .38, 1, 11);
    if (f > .6) { const pts = []; for (let i = 0; i <= 10; i++) { const u = x0 + 40 + i * (ww - 80) / 10; pts.push([u, y0 + h * .62 - Math.abs(Math.sin(i * .9 + t * .5)) * 30]); } DC.S(L, pts, { w: 4, tone: .85, dry: .5, prof: 'even', seed: 13 }); for (let k = 0; k < 6; k++) INK.blot(L.cw, x0 + ww * (.4 + k * .07 + .02 * t), y0 + h * .8 - k * 14, 4, .6, 0, .5, k); }
    const y1969 = K(st.t, W('A03', 'bin'), .6); if (y1969 > 0 && f > .5) yazi(L, '1969', x0 + ww - 30, y0 + h - 40, 40, y1969, { font: '600 ', align: 'right' });
  } else {   // açılan kapağın iç yüzü solda
    const ww = w * -f, ic = [[x0 - ww, y0 - 18 * (1 + f)], [x0, y0], [x0, y0 + h], [x0 - ww, y0 + h + 18 * (1 + f)]];
    DE.sil(L, ic, 1); INK.mass(L.cw, ic, .14, 1, 12);
  }
  DC.S(L, [[x0, y0 - 6], [x0, y0 + h + 6]], { w: 14, tone: .9, dry: .4, prof: 'even', seed: 14 });   // sırt
  const not = K(st.t, W('A03', 'kitabın'), .6);
  if (not > 0) { const c = L.cd; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.restore(); yazi(L, 'Kitabın sonu anlatılıyor', 90, 130, 52, not, { tone: .95 }); }
  return AYR;
});
// P04 A04 O (son okuma): kurye eli sayfayı çevirir; sayfada mürekkeple çizilmiş Paul YÜRÜR; "soruya"da yol açıkça ikiye ayrılır
plan('P04', 'A04', (L, st) => {
  const t = st.lt, z = 1 + .06 * eio(st.p);
  cam(L, 960, 540, z);
  DE.masa(L, .74, 10);
  const sol = [[260, 160], [940, 190], [950, 960], [270, 990]], sag = [[980, 190], [1660, 160], [1650, 990], [970, 960]];
  DE.sayfa(L, sol, .06); DE.sayfa(L, sag, .06);
  DC.S(L, [[960, 180], [960, 970]], { w: 6, tone: .6, dry: .5, prof: 'even', seed: 15 });
  DE.satirlar(L, 330, 260, 540, 12, 46, { seed: 3, tone: .4 });
  const ay = K(st.t, W('A04', 'soruya'), 1.2), gy = 760, s = 2.4, yuru = clamp((st.t - st.at - .8) / (W('A04', 'soruya') - st.at - .8));
  DC.S(L, [[1040, gy], [1200, gy - 4], [1340, gy - 2]], { w: 7, tone: .8, dry: .55, prof: 'even', seed: 16 });   // önündeki yol
  if (ay > 0) { DC.S(L, INK.qpts(1340, gy - 2, 1450, gy - 20, 1600, 520, 10), { w: 7, tone: .85, dry: .5, prof: 'even', seed: 17, p: ay }); DC.S(L, INK.qpts(1340, gy - 2, 1450, gy + 20, 1600, 930, 10), { w: 7, tone: .85, dry: .5, prof: 'even', seed: 18, p: ay }); }
  const hiz = .5, fx = lerp(1040, 1300, yuru);
  DC.paul(L, { x: fx, faz: (fx - 1040) / (G1.hiz * s * G1.tur), go: yuru < 1 && st.t > st.at + .8 ? 1 : 0, poz: G1.poz((fx - 1040) / (G1.hiz * s * G1.tur), yuru < 1 && st.t > st.at + .8 ? 1 : 0) }, gy, s, { dir: 1, seed: 41 });
  const cev = K(st.t, st.at + .2, 1.6), cek = K(st.t, st.at + 2.4, 1.2);  if (cev < 1) { const kx = lerp(1650, 980, eio(cev)); DE.sayfa(L, [[980, 190], [kx, 170 + 30 * Math.sin(cev * Math.PI)], [kx - 30 * Math.sin(cev * Math.PI), 990], [970, 960]], .1); }   // sayfa kendiliğinden çevrilir; el yok (pençe/kukla okunuyordu)
  return AYR;
});

// ================= B: İmparator =================
// P05 B01 G: gece çölü; kumulun arkasında saklanan küçük figürler (dik, dağınık; eğilen sıra yok), arasında genç Paul
plan('P05', 'B01', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p), cx = 960 + t * 8;
  col(L, cx, z, t, { my: 700, orta: false });
  const sirt = { y: 820, amp: 90, f: .003, ph: .8, skew: 80, tone: .82, g0: .6, g1: 1.2, lee: .5, lw: 5, ltone: .85, seed: 41, fall: 300, x0: -400, x1: 2600 };
  // figürler sırtın arkasında: yalnız baş ve omuz görünür (dik), aralıklar düzensiz
  const xs = [[470, 2.0, 0], [610, 2.6, 40], [930, 2.2, 10], [1290, 2.9, 60], [1480, 2.1, 20]];   // farklı boy, farklı derinlik: sıra okunmasın
  xs.forEach(([x, sc, dy], i) => figur(L, x, DC.sirt(x, sirt) + 175 * sc / 2.3 + dy, sc, t + i, { dir: i % 2 ? 1 : -1, seed: 40 + i, kolEk: [.05, .08] }));
  const pk = K(st.t, W('B01', 'saklamış'), 1);
  figur(L, 1100, DC.sirt(1100, sirt) + 170 - 30 * pk, 2.4, t, { seed: 49, kolEk: [.05, .08] });   // genç Paul: "saklamış"tan sonra bir an başını kaldırır
  DC.kumul(L, sirt);
  DC.kumAkisi(L, t, 860, 1060, cx - 1100, cx + 1100, 20, .8);
  return NIGHT;
});
// P06 B02 O: taş saray (alçak, basamaklı), kapısında küçük Paul; "mesih"te aşağıda dik duran kalabalık başlarını kaldırır (secde yok)
plan('P06', 'B02', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  DC.camK(L, 960, 540, z, .1); DC.gok(L, .86, .5);
  cam(L, 960, 540 - 20 * st.p, z);
  const S0 = DE.saray(L, 980, 700, 1.15);
  const [kx, ky] = S0.kapi; DE.kapi(L, kx - 40, ky, 80, 120, .6);
  figur(L, kx, ky - 2, 1.25, t, { seed: 61 });
  // zemin + kalabalık: dik, dağınık, farklı yönlerde; "mesih"te baş kalkar (eğilme yok)
  const c = L.cw, zp = [[-300, 700], [2300, 700], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .55, 3, 1, [0, 700, 0, 1100, .6, 1.2]);
  const kal = K(st.t, W('B02', 'mesih'), 1.2);
  for (let i = 0; i < 22; i++) { const y = 780 + vnoise(i * 1.7) * 280, x = 100 + vnoise(i * 3.3 + 1) * 1720, sc = .9 + (y - 780) / 280 * 1.4; figur(L, x, y, sc, t + i, { dir: vnoise(i * 9.1) > .5 ? 1 : -1, seed: 70 + i, kolEk: [.04, .06 + .05 * kal] }); }
  return NIGHT;
});
// P07 B03 Y: iki figür yan yana: Chani (uzun saç), Stilgar (sakal, yuvarlak baş); "Çani"de o, "Stilgar"da öteki öne çıkar
plan('P07', 'B03', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  oda(L, t, { duvar: .55, zy: 2000 });
  cam(L, 960, 540, z);
  const kc = K(st.t, W('B03', 'çani'), .8), ks = K(st.t, W('B03', 'stilgar'), .8), on = ks;   // 0: Chani önde, 1: Stilgar önde
  const ch = { x: 760 - 40 * (1 - on) * kc, s: 10.5 + 1 * kc * (1 - on), am: 1 }, sg = { x: 1220 + 40 * on, s: 10.5 + 1 * on, am: 1 };   // öne çıkma yalnız boy ve konumla (soluk figür iskelet gibi okunuyordu)
  const ciz = [[sg, () => figur(L, sg.x, 1420, sg.s, t, { dir: -1, bas: 'yuvarlak', sakal: true, seed: 81, am: sg.am })], [ch, () => figur(L, ch.x, 1420, ch.s, t, { dir: 1, sac: 'uzun', t, seed: 82, am: ch.am })]];
  if (on > .5) ciz.reverse();
  ciz.forEach(([_, f]) => f());
  return ICERI;
});
// P08 B04 O: uzun elbiseli imparatoriçe tek başına yüksek, geniş pencerenin yanında (önünde değil: dikey açık şerit + koyu giysi haç okunmasın); Paul uzakta
plan('P08', 'B04', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960 + 30 * st.p, 540, z);
  oda(L, t, { pen: [900, 120, 520, 520] });
  figur(L, 640, 950, 6.6, t, { dir: 1, etek: .82, etekTon: .62, sac: 'topuz', t, seed: 91, kolEk: [.28, .22] });   // son okuma: topuz, görünür boyun, bel, ayrı kollar, bilek üstünde biten açık tonlu etek (siyah sütun değil)
  const uz = K(st.t, W('B04', 'antlaşma'), 1.4);
  figur(L, 1700 - 30 * uz, 940, 3.4, t, { dir: -1, seed: 92 });
  return ICERI;
});

// ================= C: Altmış bir milyar =================
// P09 C01 G: gece çölünde dağınık yürüyen sütunlar; gökte üç küçük gezegen dairesi sırayla kararır (sancak, hilal yok)
plan('P09', 'C01', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p), cx = 960 + t * 14;
  col(L, cx, z, t, { gy: 760, my: 690 });
  DC.camK(L, cx, 540, z, .05);
  [[620, 190, 34], [1010, 140, 26], [1390, 220, 40]].forEach(([x, y, r], i) => DE.gezegen(L, x, y, r, K(st.t, W('C01', 'gezegenden') + i * .9, 1.2), 100 + i * 3));
  cam(L, cx, 540, z);
  for (let col_ = 0; col_ < 3; col_++) for (let i = 0; i < 9; i++) { const sc = 1 + col_ * .45, y = 790 + col_ * 90 + (vnoise(i + col_ * 9) - .5) * 20, x = 100 + i * 200 + col_ * 70 + vnoise(i * 3.1 + col_) * 60; figur(L, x, y, sc, t, { yuru: true, hiz: .8, faz0: vnoise(i * 7 + col_), seed: 200 + col_ * 10 + i }); }
  DC.kumAkisi(L, t, 760, 1060, cx - 1100, cx + 1100, 18, .7);
  return NIGHT;
});
// P10 C02 O: K3 O karesi; Stilgar sekide, Paul ayakta; Stilgar'ın elinde kayıt rulosu; "efendim"de başını eğer
plan('P10', 'C02', (L, st) => {
  const t = st.lt, z = 1.02 + .04 * eio(st.p);
  cam(L, 960 + t * 3, 540, z);
  oda(L, t, { pen: [130, 110, 600, 240] });
  INK.mass(L.cw, DE.rect(240, 735, 480, 200), .5, 2, 13, [0, 735, 0, 935, .7, 1]);
  DC.S(L, [[235, 735], [725, 733]], { w: 6, tone: .9, dry: .35, prof: 'even', seed: 14 });
  const eg = K(st.t, W('C02', 'efendim'), .6);
  DC.stilgar(L, 450, 735, 6.2, { dir: 1, t, egik: eg });
  figur(L, 1400, 965, 7.4, t, { dir: -1, kolEk: [.05, .35 + .03 * Math.sin(t * 2)], seed: 41 });
  return ICERI;
});
// P11 C03 A: rulo üstünde mürekkep çetele; "milyonlarla"da çoğalır
plan('P11', 'C03', (L, st) => {
  const t = st.lt, z = 1 + .06 * eio(st.p);
  cam(L, 960, 540, z);
  DE.masa(L, .76, 11);
  const rulo = [[160, 300], [1760, 280], [1770, 780], [150, 800]];
  DE.sayfa(L, rulo, .12);
  DC.S(L, [[140, 290], [140, 810]], { w: 40, tone: .7, dry: .3, prof: 'even', seed: 21 }); DC.S(L, [[1780, 270], [1780, 790]], { w: 40, tone: .7, dry: .3, prof: 'even', seed: 22 });
  const n = Math.floor(lerp(3, 46, ss(seg(st.t, W('C03', 'milyonlarla'), W('C03', 'milyonlarla') + 3.5))) + Math.min(3, t * 2));
  for (let k = 0; k < n; k++) { const g = Math.floor(k / 5), j = k % 5, x = 260 + (g % 9) * 160 + j * 22, y = 360 + Math.floor(g / 9) * 120;
    if (j < 4) DC.S(L, [[x, y], [x + 2, y + 80]], { w: 6, tone: .9, dry: .4, prof: 'nail', seed: 500 + k }); else DC.S(L, [[x - 92, y + 66], [x - 6, y + 14]], { w: 5, tone: .9, dry: .4, prof: 'nail', seed: 500 + k }); }
  return AYR;
});
// P12 C04 Y ◆: Paul'ün başı; "altmış bir milyar"da kadraj iki yandan daralır
plan('P12', 'C04', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  DC.gok(L, .86, .5);
  DC.kumul(L, { y: 680, amp: 30, f: .005, ph: 2.1, skew: 30, tone: .72, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .5, seed: 21, fall: 240 });
  const H = DC.bas34(L, 1000, 520, 640);
  DC.S(L, [[.36, .62], [.70, .74 + .004 * Math.sin(t * 1.3)], [.86, .92]].map(H.P), { w: 14, tone: .95, dry: .3, prof: 'robe', seed: 41 });
  DC.koridor(L, K(st.t, W('C04', 'altmış'), 1.5), t, { cx: 1000, w: 900 });
  return NIGHT;
});
// P13 C05 G: gökte küçük ışıklar söner: önce doksan, sonra beş yüz, sonra kırk (yalnız noktalar, simge yok)
plan('P13', 'C05', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  cam(L, 960, 540, z);
  DC.gok(L, .95, .8);
  DC.kumul(L, { y: 900, amp: 50, f: .003, ph: .5, skew: 40, tone: .9, g0: .8, g1: 1.1, lw: 3, ltone: .7, seed: 23, fall: 200 });
  const t1 = W('C05', 'doksan'), t2 = W('C05', 'beş'), t3 = W('C05', 'kırk');
  const grup = [[90, t1], [500, t2], [40, t3]];
  let id = 0;
  grup.forEach(([n, ts], gi) => { for (let i = 0; i < n; i++, id++) { const x = 60 + vnoise(id * 1.37) * 1800, y = 50 + vnoise(id * 2.71 + 5) * 760, son = 1 - K(st.t, ts + .3 + vnoise(id * 4.1) * 1.6, .25); DE.isik(L, x, y, gi === 1 ? 3.5 : 6, .9 * son * (.85 + .15 * Math.sin(t * 3 + id))); } });
  return NIGHT;
});
// P14 C06 T: Stilgar'ın arkasından Paul'e bakış; Stilgar'ın gölgesi Paul'ünkinden küçük; "efendim"de baş eğilir
plan('P14', 'C06', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  oda(L, t, { zy: 860 });
  // gölgeler zeminde: Paul'ünkü uzun, Stilgar'ınki kısa
  INK.mass(L.cw, [[1240, 860], [1300, 860], [1900, 1040], [1700, 1060]], .4, 4, 3);
  INK.mass(L.cw, [[520, 1080], [700, 1080], [760, 1180], [500, 1180]], .3, 4, 4);
  figur(L, 1270, 860, 5.2, t, { dir: -1, kolEk: [.05, .25], seed: 41 });
  // Stilgar ön planda sırtı dönük (koyu büyük omuz ve yuvarlak baş); "efendim"de baş öne eğilir
  const eg = K(st.t, W('C06', 'efendim'), .6), bx = 560, by = 640 + 40 * eg;
  INK.mass(L.cw, DC.yumusat([[260, 1100], [300, 820], [420, 740], [700, 730], [820, 820], [880, 1100]], 4), .96, 3, 7);
  const yuv = []; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; yuv.push([bx + Math.cos(a) * 110, by + Math.sin(a) * 122]); }
  INK.mass(L.cw, yuv, .97, 2, 8);
  return ICERI;
});

// ================= D: Dar geçit =================
// P15 D01 G ◆: önünde yerde perspektifle açılan onlarca mavi yol (yalnız ufkun altında; başın çevresinde ışın yok); "görü"de hepsi parlar
plan('P15', 'D01', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  col(L, 960, z, t, { gy: 880, my: 720, uy: 560 });
  const par = K(st.t, W('D01', 'görü'), .6), ac = clamp(t / 4);
  // yollar figürden değil, önündeki kumdan (sağda, yerde) çıkar ve ufka yayılır; figürün çevresinde ışın yok (nur/hale okunmasın)
  for (let k = 0; k < 22; k++) { const u = k / 21, ex = lerp(900, 2300, u), ey = 610 + Math.abs(u - .5) * 30; DC.B(L, INK.qpts(1000, 1040, lerp(1000, ex, .5) + (vnoise(k) - .5) * 80, lerp(1040, ey, .55), ex, ey, 10), { w: lerp(5, 1.6, u), tone: .5 + .45 * par, dry: .35, prof: 'cone', seed: 600 + k, p: ac }); }
  figur(L, 560, 960, 3.4, t, { dir: 1, seed: 41, kolEk: [.04, .06] });
  DC.koridor(L, .3 + .3 * K(st.t, W('D01', 'yolları'), 1.2), t, { cx: 960, w: 1300 });
  return NIGHT;
});
// P16 D02 O: Paul saray kapısından çıkmaya yeltenir; arkasında gölgesinden uzayan koyu iz (mavi değil) peşinden gelir; "hayaletinin"de gölge iki katına çıkar
plan('P16', 'D02', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  DC.camK(L, 960, 540, z, .1); DC.gok(L, .86, .5);
  cam(L, 960, 540, z);
  DE.sil(L, DE.rect(-200, 100, 1300, 750), 1); INK.mass(L.cw, DE.rect(-200, 100, 1300, 750), .58, 2, 5);   // saray duvarı (sol), taş sıraları
  for (let r = 0; r < 6; r++) DC.S(L, [[-200, 220 + r * 110], [1100, 224 + r * 110]], { w: 3, tone: .7, dry: .85, prof: 'even', seed: 160 + r });
  DE.sil(L, DE.rect(760, 250, 250, 600), 1); INK.mass(L.cw, DE.rect(760, 250, 250, 600), .22, 1, 7);   // açık kapı: içerisi aydınlık; figürden ≥%40 yüksek (lento başın çok üstünde)
  DC.S(L, [[748, 242], [1022, 242]], { w: 12, tone: .95, dry: .4, prof: 'even', seed: 8 });
  const c = L.cw, zp = [[-300, 850], [2300, 850], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .5, 3, 1, [0, 850, 0, 1100, .6, 1.2]);
  const yel = K(st.t, W('D02', 'kaçmayı'), 2), dur = K(st.t, W('D02', 'faydasız'), 1), fx = 1110 + 240 * yel - 60 * dur;   // kapının dışında, sağ yanında başlar (kapı önünde değil)
  const hk = K(st.t, W('D02', 'hayaletinin'), 1.2), boy = lerp(260, 640, hk);
  INK.mass(c, [[fx - 20, 855], [fx + 30, 855], [fx - 60 - boy, 1010], [fx - 110 - boy, 975]], .55 + .2 * hk, 6, 9);   // gölge/iz: geriye, kapıya doğru uzar
  figur(L, fx, 852, 4.2, t, { dir: 1, seed: 41, kolEk: [.05, .12] });
  return NIGHT;
});
// P17 D03 A (tur 4): yakın kum yüzeyi; üstüne düşen küçük insan gölgesi (Paul: baş + omuz, düz kenarlı) "büyümüştü"ye kadar YATAY uzayıp kadrajı doldurur.
// Çizgi, halka, kıvrım yok (ilmik/darağacı ve yılan okunuyordu); gölge yerde yatay, asılı ya da dikey değil.
plan('P17', 'D03', (L, st) => {
  const t = st.lt, z = 1 + .03 * eio(st.p);
  cam(L, 960, 540, z);
  INK.mass(L.cw, DE.rect(-200, -200, 2400, 1500), .4, 0, 3, [0, 0, 0, 1080, .7, 1.1]); DC.yikama(L, -100, -100, 2000, 1100, 24, .06, 17);
  for (let k = 0; k < 14; k++) { const y = 120 + k * 70; DC.S(L, [[-100, y], [700, y + 12], [1400, y - 8], [2100, y + 6]], { w: 8, tone: .2, dry: .9, prof: 'tip', seed: 700 + k }); }
  // solda Paul'ün bacakları ve ayakları görünür (ayakta), gölgesi ayaklardan kumda sağa uzar; "büyümüştü"de kadrajı doldurur, baş yuvarlak
  const tb = W('D03', 'büyümüştü'), u = eio(clamp((st.t - st.at) / (tb + .6 - st.at))), boy = lerp(1300, 4200, u);
  const x0 = 250, y0 = 760;
  const q = ([uu, v]) => [x0 + uu * boy, y0 + v * boy * .5];
  for (const sy of [-1, 1]) INK.mass(L.cw, [[0, sy * .012], [0, sy * .042], [.47, sy * .04], [.47, sy * .006]].map(q), .34, 6, 171 + sy);
  INK.mass(L.cw, [[.45, -.05], [.78, -.07], [.82, -.11], [.86, -.105], [.86, .105], [.82, .11], [.78, .07], [.45, .05]].map(q), .34, 6, 173);
  for (const sy of [-1, 1]) INK.mass(L.cw, [[.52, sy * .05], [.8, sy * .09], [.8, sy * .118], [.52, sy * .075]].map(q), .34, 6, 175 + sy);
  const bas = []; for (let i = 0; i < 24; i++) { const a2 = i / 24 * Math.PI * 2; bas.push(q([.935 + Math.cos(a2) * .065, Math.sin(a2) * .1])); }
  INK.mass(L.cw, bas, .34, 6, 172);
  figur(L, x0 - 10, y0 + 6, 13, t, { dir: 1, seed: 41, kolEk: [.04, .06] });   // ayakta Paul: yalnız bacakları kadrajda (gövde üstte, dışarıda)
  DC.kumAkisi(L, t, 100, 1000, 0, 1920, 26, .9);
  return AYR;
});
// P18 D04 G ◆: kuşbakışı dar geçit; bütün yollar aynı yere; Paul geçidin içinde yürür
plan('P18', 'D04', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  cam(L, 960, 540, z);
  INK.mass(L.cw, DE.rect(-200, -200, 2400, 1500), .5, 0, 3, [0, 0, 1920, 1080, .8, 1.1]); DC.yikama(L, -100, -100, 2000, 1100, 30, .06, 18);
  for (let k = 0; k < 9; k++) { const sx = -100 + k * 120, sy = k % 2 ? -50 : 1130; DC.S(L, INK.qpts(sx, sy, 600, 540 + (k - 4) * 40, 900, 540, 10), { w: 3.4, tone: .7, dry: .85, prof: 'even', seed: 800 + k }); }
  INK.mass(L.cw, [[880, -100], [2100, -100], [2100, 420], [1500, 470], [1200, 500], [930, 496]], .64, 8, 33);   // kadraj dışına taşan iki uzun sırt
  INK.mass(L.cw, [[930, 590], [1200, 596], [1500, 640], [2100, 700], [2100, 1200], [880, 1200]], .64, 8, 34);
  // kuşbakışı figür: omuz ovali + baş, yürürken hafif sallanır
  const fx = 900 + t * 40, fy = 542 + Math.sin(t * 6) * 2;
  INK.mass(L.cw, DC.yumusat([[fx - 14, fy - 22], [fx + 10, fy - 20], [fx + 14, fy], [fx + 10, fy + 20], [fx - 14, fy + 22], [fx - 18, fy]], 4), .95, .5, 35); INK.blot(L.cw, fx + 4, fy, 11, .98, 0, 1, 36);
  DC.koridor(L, .6 + .2 * eio(st.p), t, { cx: 1000, w: 900 });
  return NIGHT;
});

// ================= E: Görüdeki kız =================
// P19 E01 O: Chani ile Paul, pencereden uzak çöl; "dönecek"te Chani pencereye döner; "bedelini"de Paul'ün gölgesi uzar
plan('P19', 'E01', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  oda(L, t, { pen: [700, 130, 560, 300] });
  const dn = K(st.t, W('E01', 'dönecek'), .8), bd = K(st.t, W('E01', 'bedelini'), 1.2);
  INK.mass(L.cw, [[1330, 940], [1400, 940], [1900 + 300 * bd, 1040 + 30 * bd], [1700 + 300 * bd, 1070 + 30 * bd]], .35 + .2 * bd, 4, 5);
  figur(L, 760, 950, 6.4, t, { dir: dn > .5 ? 1 : -1, sac: 'uzun', t, seed: 82, kolEk: [.04, .1] });
  figur(L, 1360, 945, 6.8, t, { dir: -1, seed: 41, kolEk: [.05, .08] });
  return ICERI;
});
// P20 E02 A: mat kil kupa (ayaksız, parıltısız: kutsal kâse okunmasın) ve üstünde el toz serper; tek koyu tane (kan değil, toz: düzensiz, damla değil)
plan('P20', 'E02', (L, st) => {
  const t = st.lt, z = 1 + .06 * eio(st.p);
  cam(L, 960, 560, z);
  DE.masa(L, .7, 20);
  // kupa: geniş, alçak, iç yüzü görünür (elips ağız); halka tarama yok
  const cx = 960, cy = 720;
  INK.mass(L.cw, [[cx - 230, cy], [cx + 230, cy], [cx + 170, cy + 200], [cx - 170, cy + 200]], .62, 3, 1);
  const e = []; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; e.push([cx + Math.cos(a) * 230, cy + Math.sin(a) * 46]); }
  DE.sil(L, e, 1); INK.mass(L.cw, e, .45, 1, 2, [0, cy - 46, 0, cy + 46, 1.3, .5]);
  DC.S(L, INK.qpts(cx - 230, cy, cx, cy - 64, cx + 230, cy, 10), { w: 5, tone: .9, dry: .4, prof: 'even', seed: 3 });
  // el: üstten, parmaklar kupanın üstünde; toz serpilir
  const ser = K(st.t, W('E02', 'ilaç'), 1.5);
  DE.el(L, 1240 + 14 * Math.sin(t * .8), 400, 1.7, Math.PI + .12);
  for (let k = 0; k < 40; k++) { const u = ((t * .7 + vnoise(k * 3.1)) % 1), x = cx + 40 + (vnoise(k * 1.7) - .5) * 70 + u * 10, y = lerp(430, cy - 10, u); INK.blot(L.cw, x, y, 2 + vnoise(k) * 2, .55 * ser * (1 - u * .3), 0, 1, k); }
  const tane = K(st.t, W('E02', 'gizlice'), .6);
  if (tane > 0) INK.blot(L.cw, cx + 30, lerp(450, cy - 6, clamp((st.t - W('E02', 'gizlice')) / 2)), 10, .9 * tane, .7, .7, 99);
  return AYR;
});
// P21 E03 Y ◆ (tur 2): görü başın dışında, önündeki karanlıkta açılan pencerede; "görüsü"nde pencere açılır, "kız"da mavi tek kız silueti tamamlanır
plan('P21', 'E03', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  const ac = K(st.t, st.at + .4, 1.6), kz = K(st.t, W('E03', 'görüsü'), 1.8);
  goruPencere(L, t, ac, (L2, EX, EY) => kizMavi(L2, EX, EY + 90, 2.2, kz));
  DC.koridor(L, .45 + .2 * eio(st.p), t, { cx: 960, w: 1500 });
  return NIGHT;
});
// P22 E04 O ◆: aynı görüde Chani'nin silueti soluklaşır
plan('P22', 'E04', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  col(L, 960, z, t, { gy: 900, my: 740 });
  const sol = 1 - K(st.t, W('E04', 'öleceğini'), 1.4) * .8;
  figur(L, 960, 905, 6.6, t, { dir: -1, sac: 'uzun', t, seed: 82, am: sol, kolEk: [.04, .08] });
  DC.koridor(L, .75, t, { cx: 960, w: 820 });
  return NIGHT;
});

// ================= F: Taş yakıcı =================
// P23 F01 G: gece şehir; alçak evler, birinde ışık; görüde o ev önce mavi çizgiyle çizilir, sonra gerçeğiyle örtüşür; Paul o kapıya yürür
plan('P23', 'F01', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  DC.camK(L, 960, 540, z, .1); DC.gok(L, .9, .55);
  cam(L, 960, 540, z);
  const evs = [[80, 260, 220], [360, 300, 180], [700, 340, 240], [1080, 280, 200], [1390, 360, 230], [1760, 260, 190]];
  const gor = K(st.t, W('F01', 'görmüş'), 1), ger = K(st.t, W('F01', 'gidiyor'), 1.2);
  const hx = 1080, hw = 280, hh = 200, gy = 800;
  [[[hx, gy], [hx, gy - hh]], [[hx, gy - hh], [hx + hw, gy - hh]], [[hx + hw, gy - hh], [hx + hw, gy]]].forEach((e, i) => DC.B(L, e, { w: 5, tone: .95 * (1 - ger * .5), dry: .15, prof: 'even', seed: 951 + i, p: clamp(gor * 3 - i) }));   // görüdeki ev: gerçek evle aynı dikdörtgen, köşeli (kemer değil)
  evs.forEach(([x, w, h], i) => { if (x === hx) { if (ger > 0) DE.ev(L, x, gy, hw, hh, { am: ger, seed: 30 + i, tone: .52 }); } else DE.ev(L, x, gy, w, h, { seed: 30 + i, tone: .52 + (i % 2) * .08 }); });
  if (ger > 0) DE.isik(L, hx + hw * .3, gy - hh * .62, 26, .9 * ger);
  const c = L.cw, zp = [[-300, gy], [2300, gy], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .6, 3, 1, [0, gy, 0, 1100, .6, 1.2]);
  figur(L, 520, 960, 3.6, t, { yuru: true, hiz: .9, dir: 1, seed: 41 });
  return NIGHT;
});
// P24 F02 A→G: "patlama"da beyaz ışık kadrajı yutar; "taş yakıcı"da her şey kararır (yara yok, silah tarifi yok)
plan('P24', 'F02', (L, st) => {
  const t = st.lt, tp = W('F02', 'patlama'), tk = W('F02', 'taş');
  const fl = K(st.t, tp, .25) * (1 - K(st.t, tp + 1.2, 2)), kr = K(st.t, tk, 1.2);
  cam(L, 960, 540, 1 + .3 * K(st.t, tp, 3));
  oda(L, t, { pen: [700, 160, 520, 260] });
  figur(L, 960, 940, 6.4, t, { dir: 1, seed: 41 });
  return { ...ICERI, flash: fl, fade: kr * .97 };
});
// P25 F03 Y: Paul'ün başı, göz yeri koyu; arkada kör askerlerin siluetleri (dik, dağınık, farklı yönlere; sıra ya da eğilme yok)
plan('P25', 'F03', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  oda(L, t, { zy: 900, duvar: .66 });
  const asx = [[220, 2.4, 1, -30], [450, 3.4, -1, 60], [700, 2.2, 1, -50], [1640, 3.6, -1, 90], [1840, 2.6, 1, 0]];
  const gr = K(st.t, W('F03', 'askerler'), 1);
  asx.forEach(([x, s, d, dy], i) => figur(L, x, 900 + dy, s, t + i, { dir: d, seed: 140 + i, am: .55 + .4 * gr, kolEk: [.1 * i, .12] }));
  const H = DC.bas34(L, 1080, 520, 620);
  DC.S(L, [[.36, .62], [.70, .74 + .004 * Math.sin(t * 1.3)], [.86, .92]].map(H.P), { w: 14, tone: .95, dry: .3, prof: 'robe', seed: 41 });
  const kor = 1 - ss(seg(t, .9, 2.3));   // körlük: patlamadan sonra ~1 sn neredeyse karanlık, sonra yalnız siluetler soluk geri gelir
  return { ...ICERI, fade: .94 * kor + .28 * (1 - kor) };
});
// P26 F04 G: çölün kenarına bırakılmış figür: AYAKTA, zeminde, üstünde hiçbir şey yok (ölü/asılı okunmasın); rüzgâr kumu ayaklarına taşır
plan('P26', 'F04', (L, st) => {
  const t = st.lt, z = 1 + .03 * eio(st.p);
  col(L, 960, z, t, { gy: 820, my: 700 });
  figur(L, 1150, 822, 2.4, t, { dir: -1, seed: 41, kolEk: [.02, .05 + .02 * Math.sin(t)] });
  DC.kumAkisi(L, t, 760, 900, 400, 1900, 30, 1);
  for (let k = 0; k < 5; k++) DC.S(L, [[1060 + k * 30, 826], [1120 + k * 30, 822]], { w: 4, tone: .4, dry: .85, prof: 'tip', seed: 960 + k, p: clamp(t / 3 - k * .1) });
  return NIGHT;
});
// P27 F05 O: gözsüz Paul odada yürür; mavi izler adımlarını önceden çizer; "kör değilim"de durur, başı kalkar
plan('P27', 'F05', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  oda(L, t, { pen: [1300, 140, 420, 240] });
  const td = W('F05', 'kör', 1) - st.at, s = 5.6;
  const go = tt => ss(seg(tt, td - 3.6, td - 3.1)) * (1 - ss(seg(tt, td - .3, td + .3)));   // "kör değilim"den 3 sn önce yürür, sözcükte durur
  const Y = HAREKET.yuruyusYolu(G1, { t0: 0, t1: st.d + .5, x0: 420, yon: 1, olcek: s, go });
  const y = Y(Math.max(0, t)), adim = G1.hiz * G1.tur / 2 * s;
  for (let k = 1; k <= 6; k++) DC.iz(L, y.x + k * adim + 40, 945 + (k % 2 ? 6 : -4), 3.5, .75 * Math.pow(.85, k), 0, true);
  DC.paul(L, { x: y.x, faz: y.faz, go: y.go, poz: y.poz }, 940, s, { dir: 1, seed: 41 });
  return ICERI;
});
// P28 F06 Y ◆: K3 Y karesi; baş siluetinin arkasında mavi yol; "hapsini"de kadraj daralır
plan('P28', 'F06', (L, st) => {
  const t = st.lt, z = 1 + .035 * eio(st.p);
  cam(L, 960, 540, z);
  DC.gok(L, .86, .5);
  DC.kumul(L, { y: 640, amp: 30, f: .005, ph: 2.1, skew: 30, tone: .72, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .5, seed: 21, fall: 240 });
  DC.kumul(L, { y: 860, amp: 110, f: .003, ph: 1.4, skew: 90, tone: .8, g0: .6, g1: 1.15, lee: .5, lw: 4, ltone: .75, seed: 23, fall: 380 });
  DC.B(L, [[-40, 1040], [240, 960], [470, 860], [640, 770], [780, 690], [900, 646], [960, 634]], { w: 11, tone: .95, dry: .3, prof: 'cone', seed: 31, p: clamp(.6 + t * .1) });
  const H = DC.bas34(L, 1330, 470, 610);
  DC.S(L, [[.36, .62], [.70, .74 + .004 * Math.sin(t * 1.3)], [.86, .92]].map(H.P), { w: 14, tone: .95, dry: .3, prof: 'robe', seed: 41 });
  DC.koridor(L, K(st.t, W('F06', 'hapsini'), 1.2), t, { cx: 1000, w: 1000 });
  return NIGHT;
});

// ================= G: Görünün sonu =================
// P29 G01 G: gece, kapalı kapının önünde bekleyen Paul (dışarıda); kapının altından ışık
plan('P29', 'G01', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  DC.camK(L, 960, 540, z, .1); DC.gok(L, .9, .55);
  cam(L, 960, 540, z);
  DE.ev(L, 380, 820, 820, 420, { seed: 91, tone: .45 });
  DE.kapi(L, 880, 820, 160, 280, .85 + .1 * Math.sin(t * 2));
  const c = L.cw, zp = [[-300, 820], [2300, 820], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .6, 3, 1, [0, 820, 0, 1100, .6, 1.2]);
  DE.isik(L, 960, 840, 90, .5);
  figur(L, 1280, 840, 3.8, t, { dir: -1, seed: 41, kolEk: [.03, .06 + .03 * Math.sin(t * .9)] });
  return NIGHT;
});
// P30 G02 O: bir asker gelir; "öldü"de kapının altındaki ışık söner (beden yok)
plan('P30', 'G02', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  DC.camK(L, 960, 540, z, .1); DC.gok(L, .9, .55);
  cam(L, 960, 540, z);
  DE.ev(L, 120, 900, 1000, 640, { seed: 91, tone: .45 });
  const ol = K(st.t, W('G02', 'öldü'), .8);
  DE.kapi(L, 640, 900, 200, 380, .9 * (1 - ol));
  const c = L.cw, zp = [[-300, 900], [2300, 900], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .6, 3, 1, [0, 900, 0, 1100, .6, 1.2]);
  if (ol < 1) DE.isik(L, 740, 920, 120, .5 * (1 - ol));
  const ge = K(st.t, st.at, 2.2);
  figur(L, lerp(300, 520, eio(ge)), 930, 5.4, t, { dir: 1, seed: 150 });   // asker
  figur(L, 1280, 930, 6, t, { dir: -1, seed: 41, kolEk: [.03, .08] });
  return NIGHT;
});
// P31 G03 A (tur 2): yandan alçak, uzun, düz kenarlı beşik; içindeki iki küçük yuvarlak kütle yalnız üst kenardan görünür (yüz yok, açık ton baş yok);
// P31 G03 A (tur 4): iki AYRI küçük beşik yan yana (kısa, derin, kavisli kenarlı, sallanma kızaklı; yan görünüş), içlerinde birer battaniye kabarığı; aralarında boşluk.
// P31 G03 A (son okuma): iki ayrı küçük beşik; battaniye kabarığının üstünde küçük koyu yuvarlak baş (yüzsüz).
// "içeri"de tek beşik yakın; "iki"de kamera ikinci beşiğe kayar. Mavi kız G03'ün başında belirir: büyük, tek (soldaki) beşiğin önünde, kadrajın içinde.
plan('P31', 'G03', (L, st) => {
  const t = st.lt, ik = eio(clamp((st.t - W('G03', 'iki')) / 1.2));
  cam(L, lerp(640, 930, ik), lerp(700, 660, ik), lerp(1.75, 1.3, ik) * (1 + .03 * st.p));
  oda(L, t, { zy: 870, duvar: .62 });
  DE.besikKucuk(L, 620, 870, 1, t, 0, { bas: true });
  DE.besikKucuk(L, 1250, 870, 1, t + 1.3, 1, { bas: true });
  kizMavi(L, 640, 905, 3.6, K(st.t, st.at + .4, 1.6));
  return ICERI;
});
// P32 G04 Y ◆ (tur 2): aynı pencerede mavi görü çizgileri titreyip söner, sonra pencere kararır (görünün yanılması)
plan('P32', 'G04', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  cam(L, 960, 540, z);
  const son = K(st.t, W('G04', 'oğluydu'), 1.2), tit = (1 - son) * (.6 + .4 * Math.sin(t * 23)), ac = 1 - K(st.t, W('G04', 'oğluydu') + .6, 1.4);
  goruPencere(L, t, ac, (L2, EX, EY) => { for (let k = 0; k < 5; k++) DC.B(L2, INK.qpts(EX - 260, EY + 40 - k * 14, EX, EY - 40 - k * 16, EX + 260, EY - 10 + k * 18, 8), { w: 3, tone: .9 * tit, dry: .3, prof: 'cone', seed: 980 + k }); });
  DC.koridor(L, .65, t, { cx: 960, w: 1500 });
  return NIGHT;
});
// P33 G05 G ◆: dar koridor bir an kırılır: mürekkep duvarlar çatlar (açılmaz)
plan('P33', 'G05', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  col(L, 960, z, t, { gy: 880, my: 740 });
  figur(L, 940, 885, 3.4, t, { dir: 1, seed: 41 });
  DC.koridor(L, .85, t, { cx: 960, w: 700 });
  const ck = K(st.t, W('G05', 'yarı'), .6);
  // çatlak: koyu mürekkep, ince, asimetrik, dallanan (beyaz/simetrik zikzak yok: şimşek okunuyordu); yalnız duvarın iç (açık) yıkamasında
  if (ck > 0) { L.xf(1, 0, 0);
    DC.S(L, [[600, 140], [628, 260], [612, 330], [650, 470], [640, 560]], { w: 3.4, tone: .95, dry: .3, prof: 'tip', seed: 331, p: ck });
    DC.S(L, [[628, 260], [672, 300], [690, 360]], { w: 2.4, tone: .95, dry: .3, prof: 'tip', seed: 332, p: clamp(ck * 1.5 - .4) });
    DC.S(L, [[650, 470], [606, 520]], { w: 2.2, tone: .95, dry: .3, prof: 'tip', seed: 333, p: clamp(ck * 1.5 - .5) });
    DC.S(L, [[1318, 620], [1300, 700], [1330, 790]], { w: 2.8, tone: .95, dry: .3, prof: 'tip', seed: 334, p: clamp(ck * 1.4 - .3) }); }
  return NIGHT;
});
// P34 G06 O: Paul kapıdan uzaklaşır, kendine söyler; arka planda kafes gölgesi (yalnız dikey parmaklıklar + üst/alt ray; kubbe yok) belirip kaybolur
plan('P34', 'G06', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  DC.camK(L, 960, 540, z, .1); DC.gok(L, .9, .55);
  cam(L, 960, 540, z);
  DE.ev(L, -100, 880, 900, 560, { seed: 91, tone: .45 });
  DE.kapi(L, 300, 880, 180, 340, 0);
  const kf = K(st.t, W('G06', 'kafeste'), .6) * (1 - K(st.t, W('G06', 'kafeste') + 1.6, .8));
  if (kf > 0) { for (let k = 0; k < 6; k++) DC.S(L, [[40 + k * 56, 400], [40 + k * 56, 780]], { w: 10, tone: .5 * kf, dry: .3, prof: 'even', seed: 990 + k }); DC.S(L, [[20, 392], [340, 392]], { w: 12, tone: .5 * kf, dry: .3, prof: 'even', seed: 998 }); DC.S(L, [[20, 788], [340, 788]], { w: 12, tone: .5 * kf, dry: .3, prof: 'even', seed: 999 }); }   // evin duvarına düşen gölge; Paul'den uzakta (onu hapseder gibi değil)
  const c = L.cw, zp = [[-300, 880], [2300, 880], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .6, 3, 1, [0, 880, 0, 1100, .6, 1.2]);
  figur(L, 620, 895, 5.4, t, { yuru: true, hiz: .4, dir: 1, seed: 41 });
  return NIGHT;
});

// ================= H: Çöl =================
// P35 H01 A (tur 3): beşiğin üst kenarına yakın plan; Paul'ün büyük koyu eli kenarda (avuç aşağı, parmaklar ayrı, kenara dayalı: dua/kutsama pozu değil);
// P35 H01 A (son okuma): el yakın planı kaldırıldı. Kamera iki küçük beşik ve yanında ayakta duran Paul'ün bel-aşağısını alır (A ölçek);
// Baş kadraj dışında (A ölçek); "babasının"da eli beşiğe doğru hafifçe kalkar, dokunmaz.
plan('P35', 'H01', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p), eg = K(st.t, W('H01', 'babasının'), 1);
  cam(L, 960, 540, z);
  oda(L, t, { zy: 900, duvar: .5 });
  DE.besikKucuk(L, 380, 900, 1.05, t, 0, { bas: true });
  DE.besikKucuk(L, 900, 900, 1.05, t + 1.3, 1, { bas: true });
  figur(L, 1400, 905, 13, t, { dir: -1, seed: 41, kolEk: [.03, .06 + .14 * eg] });   // ayakta Paul, beşiklerin yanında; kadrajda bel-aşağısı; "babasının"da beşiğe doğru eli hafifçe kalkar (dokunmaz, avuç görünmez)
  // duvar gölgesi denendi ve kaldırıldı: dik soluk gövde kefen/mumya okunuyordu
  return ICERI;
});
// P36 H02 G: koridor tamamen açılır: uçsuz çöl, tek dik figür yürür (K3 klibi), mavi yok
plan('P36', 'H02', (L, st) => {
  const t = st.lt, s = 3.1, gy = 820, x = figX(300, s, t), z = 1 + .04 * st.p;
  col(L, x + 170, z, t, { gy, my: 720, zt: .5 });
  for (let k = 0; k < 40; k++) { const fx = 300 - k * 58 + figX(0, s, t) - figX(0, s, t) % 58; if (fx < x - 10) DC.iz(L, fx, gy + (k % 2 ? 5 : -3), s * .9, .5, 200 + k); }
  figur(L, 300, gy, s, t, { yuru: true, seed: 41 });
  DC.kumAkisi(L, t, gy - 10, 1060, x - 1300, x + 1300, 24, .9);
  DC.koridor(L, .5 * (1 - K(st.t, W('H02', 'çöle', 1), 2.5)), t, { cx: 960, w: 1400 });
  return NIGHT;
});
// P37 H03 O: geri dönen rehber asker yakında, Paul uzakta küçülür; "artık özgürüm"de rüzgâr izleri siler
plan('P37', 'H03', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p);
  col(L, 960, z, t, { gy: 880, my: 740 });
  const sil = K(st.t, W('H03', 'artık'), 2);
  for (let k = 0; k < 10; k++) DC.iz(L, 1300 + k * 50, 760 - k * 6 + (k % 2 ? 4 : -3), 1.5, .5 * (1 - sil * clamp(1.6 - k * .1)), 300 + k);
  figur(L, 1840, 760, 1.2 * (1 - .25 * st.p), t, { yuru: true, hiz: .4, dir: 1, seed: 41 });
  figur(L, 1100, 1000, 6.2, t, { yuru: true, hiz: .35, dir: -1, seed: 160 });
  DC.kumAkisi(L, t, 700, 1060, -100, 2100, 40 * (.4 + sil), 1);
  return NIGHT;
});

// ================= I: Kitabı reddeden editör =================
// P38 I01 A: 1968 tarihli daktilo mektubu (okunmaz satırlar), kenarı kıvrık zarf
plan('P38', 'I01', (L, st) => {
  const t = st.lt, z = 1 + .06 * eio(st.p);
  cam(L, 960, 540, z);
  DE.masa(L, .74, 38);
  const mk = [[420, 140], [1180, 120], [1210, 1000], [440, 1020]];
  DE.sayfa(L, mk, .05);
  yazi(L, '1968', 1100, 210, 34, 1, { font: '500 ', align: 'right' });
  DE.satirlar(L, 500, 300, 620, Math.min(22, Math.floor(4 + t * 3)), 30, { seed: 38, tone: .6, w: 2.6 });
  const zf = K(st.t, W('I01', 'reddetti'), 1);
  const zx = lerp(1900, 1300, eio(zf)); DE.sayfa(L, [[zx, 520], [zx + 520, 500], [zx + 540, 860], [zx + 10, 880]], .14); DC.S(L, [[zx, 520], [zx + 270, 700], [zx + 520, 500]], { w: 3, tone: .6, dry: .6, prof: 'even', seed: 381 });
  return AYR;
});
// P39 I02 O: satranç tahtası, tek koyu piyon, üstünde büyük bir elin gölgesi (parmaklar açık, yumuşak; selam/uygunsuz biçim yok)
plan('P39', 'I02', (L, st) => {
  const t = st.lt, z = 1 + .05 * eio(st.p);
  cam(L, 960, 560, z);
  DE.masa(L, .55, 39);
  DE.satranc(L, 960, 700, 1300, 520);
  DE.piyon(L, 1010, 760, 1.6);
  const gl = K(st.t, W('I02', 'kaderin'), 1.5);
  const gx = 1020, gy = lerp(200, 560, gl);
  INK.mass(L.cw, DC.yumusat([[gx - 260, gy - 120], [gx + 220, gy - 140], [gx + 300, gy + 60], [gx + 100, gy + 220], [gx - 240, gy + 200], [gx - 330, gy + 40]], 5), .35 * gl, 20, 40);
  return AYR;
});
// P40 I03 (son okuma): hiçbir alt görüntü 6 sn'yi geçmez. Sayfa (geniş) → "bilerek"te figüre yakın → "süper"de çöl yürüyüşü (küçük figür, mavi yok)
// → "felakete"de sayfaya geri; siluet koyu bir çatlakla iki parçaya ayrılıp hafifçe kayar (beyaz zikzak yok)
plan('P40', 'I03', (L, st) => {
  const t = st.lt, tb = W('I03', 'bilerek'), ts = W('I03', 'süper'), tf = W('I03', 'felakete');
  if (st.t >= ts && st.t < tf) {   // çöl yürüyüşü
    const lt = st.t - ts, s = 2.4, x = figX(500, s, lt * .8);
    col(L, x + 200, 1 + .02 * lt, lt, { gy: 800, my: 700 });
    for (let k = 1; k < 30; k++) { const fx = x - k * 50; DC.iz(L, fx, 800 + (k % 2 ? 4 : -3), s * .8, .5, 300 + k); }
    figur(L, 500, 800, s, lt * .8, { yuru: true, seed: 41 });
    DC.kumAkisi(L, lt, 780, 1060, x - 1300, x + 1300, 20, .8);
    return NIGHT;
  }
  const yak = st.t >= tb && st.t < ts, z = yak ? 1.55 + .05 * (st.t - tb) : 1 + .04 * clamp((st.t - st.at) / 5);
  cam(L, yak ? 1180 : 960, yak ? 560 : 540, z);
  DE.masa(L, .72, 40);
  DE.sayfa(L, [[380, 60], [1540, 50], [1560, 1040], [370, 1050]], .05);
  yazi(L, '1980', 460, 150, 46, 1, { font: '600 ' });
  DE.satirlar(L, 460, 230, 460, 22, 34, { seed: 40, tone: .5 });
  const ct = st.t >= tf ? K(st.t, tf, .5) : 0;
  if (ct <= 0) figur(L, 1200, 900, 6.4, t, { dir: -1, seed: 401, kolEk: [.05, .08] });
  else {   // iki parça: çatlak hattının üstü sağa-yukarı, altı sola kayar
    const hat = [[900, 300], [1215, 450], [1170, 560], [1230, 690], [1500, 820]];
    const ust = [[900, -100], [1700, -100], [1700, 820], ...hat.slice().reverse()], alt = [...hat, [1700, 820], [1700, 1200], [900, 1200]];
    for (const [poly, dx, dy] of [[ust, 30 * ct, -30 * ct], [alt, -20 * ct, 22 * ct]]) { for (const cc of [L.cw, L.cd, L.cc]) { cc.save(); cc.beginPath(); poly.forEach((q2, i) => i ? cc.lineTo(q2[0], q2[1]) : cc.moveTo(q2[0], q2[1])); cc.closePath(); cc.clip(); } L.xf(z, 960 - 960 * z + dx * z, 540 - 540 * z + dy * z); figur(L, 1200, 900, 6.4, t, { dir: -1, seed: 401, kolEk: [.05, .08] }); for (const cc of [L.cw, L.cd, L.cc]) cc.restore(); }
    cam(L, 960, 540, z);
    DC.S(L, hat.slice(1, 4), { w: 3, tone: .95, dry: .4, prof: 'tip', seed: 405, p: ct });   // koyu ince çatlak
  }
  return AYR;
});

// ================= J: Kapanış =================
// P41 J01 G: çöl, izler; ufukta yürüyen küçük figür
plan('P41', 'J01', (L, st) => {
  const t = st.lt, z = 1 + .04 * eio(st.p), cx = 960 + t * 4;
  col(L, cx, z, t, { gy: 900, my: 700 });
  for (let k = 0; k < 24; k++) DC.iz(L, 300 + k * 52, 960 - k * 7 + (k % 2 ? 4 : -3), 1.8 - k * .04, .5, 500 + k);
  figur(L, 1520, 760, 1.1, t, { yuru: true, hiz: .4, dir: 1, seed: 41 });
  return NIGHT;
});
// P42 J02 A (tur 2): kumda açık bir insan ayak izi (topuk, taban, küçük düz parmak sırası), mavi değil; "başkasına"da yanında ikinci iz
plan('P42', 'J02', (L, st) => {
  const t = st.lt, z = 1 + .06 * eio(st.p);
  cam(L, 960, 540, z);
  INK.mass(L.cw, DE.rect(-200, -200, 2400, 1500), .4, 0, 3, [0, 0, 0, 1080, .7, 1.1]); DC.yikama(L, -100, -100, 2000, 1100, 24, .06, 42);
  for (let k = 0; k < 12; k++) { const y = 120 + k * 80; DC.S(L, [[-100, y], [700, y + 12], [1400, y - 8], [2100, y + 6]], { w: 8, tone: .22, dry: .9, prof: 'tip', seed: 420 + k }); }
  const ayak = (x, y, ang, a, sol, sd) => ayakIzi(L, x, y, ang, 1, a, sol, sd);
  ayak(780, 640, -.12, K(st.t, st.at + .2, .8), false, 1);
  ayak(1120, 480, -.12, K(st.t, W('J02', 'başkasına'), .8), true, 31);
  DC.kumAkisi(L, t, 200, 1000, 0, 1920, 22, .8);
  return AYR;
});
// P43 J03 O (tur 4): kamera alçakta; önünden iki ayak izi sırası (P42'deki iz biçimi, küçük) iki yöne ayrılıp ufka gider; şerit/bant yok
plan('P43', 'J03', (L, st) => {
  const t = st.lt, z = 1 + .03 * eio(st.p);
  col(L, 960, z, t, { gy: 712, my: 640, uy: 560, zt: .55 });
  const bez = (p0, p1, p2, p3, u) => { const a = (1 - u) ** 3, b = 3 * u * (1 - u) ** 2, cc = 3 * u * u * (1 - u), d = u ** 3; return [a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]]; };
  const sira = (p0, p1, p2, p3, sd) => { const ap = clamp(t / 1.5); let u = .04, k = 0;   // izler yay uzunluğuna göre aralıklı: üst üste binmez (zincir okunmasın)
    while (u < .97 && k < 30) { const [x, y] = bez(p0, p1, p2, p3, u), [x2, y2] = bez(p0, p1, p2, p3, Math.min(1, u + .01)), sc = lerp(.2, .035, Math.pow(u, .6)), ang = Math.atan2(y2 - y, x2 - x), sol = k % 2, d = Math.hypot(x2 - x, y2 - y) / .01;
      ayakIzi(L, x + Math.cos(ang + Math.PI / 2) * (sol ? -70 : 70) * sc, y + Math.sin(ang + Math.PI / 2) * (sol ? -70 : 70) * sc, ang, sc, .7 * clamp(ap * 14 - k), !!sol, sd + k * 20);
      u += sc * 420 * 1.7 / d; k++; } };
  sira([760, 1180], [560, 980], [380, 820], [340, 716], 4300);
  sira([1160, 1180], [1360, 980], [1560, 830], [1600, 716], 4700);
  DC.kumAkisi(L, t, 700, 1060, 0, 1920, 20, .8);
  return NIGHT;
});
// P44 J04 G: bitiş ekranı zemini; ufukta kaybolan figür; sol üst ve sağ bitiş öğelerine boş
plan('P44', 'J04', (L, st) => {
  // başkan (render sonrası donma ölçümü: 6:01–6:27 durgun okundu): yaklaşma 2% → 9%, hafif yatay kayma, figür daha hızlı yürür
  const t = st.lt, z = 1 + .09 * eio(st.p);
  col(L, 960 + 60 * eio(st.p), z, t, { gy: 860, my: 720 });
  const kay = 1 - K(st.t, st.at + 16, 6);
  figur(L, 640, 700, .9, t, { yuru: true, hiz: .5, dir: 1, seed: 41, am: kay });
  DC.kumAkisi(L, t, 820, 1060, 0, 1920, 18, .7);
  return NIGHT;
});
