// dune_ek.js: Dune Mesihi gövde için ek çizim ilkelleri (dune_cizim.js'in üstüne). Hepsi mürekkep; mavi yalnız DC.B / DC.iz(mavi).
// Hassasiyet notları her ilkelin yanında (kanal/HASSASIYET.md).
'use strict';
const DE = (() => {
  const { mass, blot, mk, draw, TONE, qpts } = INK;
  const { clamp, lerp, vnoise } = LIB;
  const S = DC.S;
  const yol2D = poly => { const p = new Path2D(); poly.forEach((q, i) => i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1])); p.closePath(); return p; };
  const rect = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  // evenodd dolgu: dış çokgen eksi delikler (pencere, sayfa)
  function delikli(c, dis, delikler, a, g = null) {
    c.save(); c.globalAlpha = 1;
    if (g) { const gr = c.createLinearGradient(g[0], g[1], g[2], g[3]); gr.addColorStop(0, `rgba(0,0,0,${a * g[4]})`); gr.addColorStop(1, `rgba(0,0,0,${a * g[5]})`); c.fillStyle = gr; }
    else c.fillStyle = `rgba(0,0,0,${a})`;
    const p = new Path2D(); for (const poly of [dis, ...delikler]) { poly.forEach((q, i) => i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1])); p.closePath(); }
    c.fill(p, 'evenodd'); c.restore();
  }
  // ıslak katmandan delik açar (ışık: kâğıt görünür). a: 0..1 ne kadar açık
  function isik(L, x, y, r, a = 1) { if (a <= .01) return; const c = L.cw; c.save(); c.globalCompositeOperation = 'destination-out'; const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(.6, `rgba(0,0,0,${a * .6})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); c.restore(); }
  function sil(L, poly, a = 1) { const c = L.cw; c.save(); c.globalCompositeOperation = 'destination-out'; c.fillStyle = `rgba(0,0,0,${a})`; c.fill(yol2D(poly)); c.restore(); }

  // ---------- Saray (merkez K3): alçak, geniş, basamaklı taş kütle; kalın duvar, dar yarık pencereler; kubbe, kule, kemer yok ----------
  // x orta, y taban, s ölçek (1 → genişlik ~900 px, yükseklik ~300)
  function saray(L, x, y, s = 1, X = {}) {
    const am = X.am ?? 1, sd = X.seed ?? 31, kat = [[900, 110], [700, 95], [480, 80]];
    let yb = y; const out = [];
    kat.forEach(([w, h], i) => {
      const off = (i === 1 ? 30 : i === 2 ? -40 : 0) * s, x0 = x - w * s / 2 + off, yy = yb - h * s;
      mass(L.cw, rect(x0, yy, w * s, h * s), (.72 + i * .06) * am, 1.5 * s, sd + i);
      S(L, [[x0 - 4 * s, yy], [x0 + w * s + 4 * s, yy]], { w: 6 * s, tone: TONE.jiao, dry: .4, prof: 'even', seed: sd * 3 + i, am });
      S(L, [[x0 + w * s, yy], [x0 + w * s + 2, yb]], { w: 4 * s, tone: .9, dry: .55, prof: 'even', seed: sd * 5 + i, am });
      for (let k = 0; k < Math.floor(w / 70); k++) {   // dar yarık pencereler: dikey, kısa, düz üstlü
        const wx = x0 + (35 + k * 70 + (i % 2) * 20) * s, wy = yy + h * s * .3;
        if (wx < x0 + w * s - 20 * s) mass(L.cw, rect(wx, wy, 7 * s, h * s * .42), .62 * am, 0, sd + k + i * 9);
      }
      out.push({ x0, y: yy, w: w * s, h: h * s }); yb = yy;
    });
    return { kat: out, kapi: [x + 60 * s, y], ust: yb };
  }

  // ---------- Alçak ev (gece şehri): düz dam, kalın duvar; pencere ışığı delikle ----------
  function ev(L, x, y, w, h, X = {}) {
    const am = X.am ?? 1, sd = X.seed ?? 3;
    if (am > .5) sil(L, rect(x, y - h, w, h), 1);   // göğü örter (yoksa ton gökle toplanıp kararıyor)
    mass(L.cw, rect(x, y - h, w, h), (X.tone ?? .78) * am, 1.5, sd);
    for (let r = 1; r < h / 70; r++) S(L, [[x, y - h + r * 70], [x + w, y - h + r * 70 + 2]], { w: 2.4, tone: .55, dry: .85, prof: 'even', seed: sd * 13 + r, am });
    S(L, [[x - 3, y - h], [x + w + 3, y - h]], { w: 5, tone: .95, dry: .4, prof: 'even', seed: sd * 7, am });
    return { pencere: [x + w * .3, y - h * .62], kapi: [x + w * .68, y] };
  }

  // ---------- Kapı: koyu dikdörtgen; altında ışık şeridi (delik) ----------
  function kapi(L, x, y, w, h, isikA = 1, X = {}) {
    const am = X.am ?? 1;
    mass(L.cw, rect(x, y - h, w, h), .9 * am, 1, X.seed ?? 5);
    S(L, [[x - 10, y - h - 6], [x + w + 10, y - h - 6]], { w: 10, tone: .95, dry: .4, prof: 'even', seed: 6, am });
    if (isikA > .01) { sil(L, rect(x + 4, y - 9, w - 8, 9), isikA); const c = L.cw; c.save(); c.globalCompositeOperation = 'destination-out'; const g = c.createLinearGradient(0, y, 0, y + 70); g.addColorStop(0, `rgba(0,0,0,${.55 * isikA})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x + 4, y); c.lineTo(x + w - 4, y); c.lineTo(x + w + 50, y + 70); c.lineTo(x - 50, y + 70); c.closePath(); c.fill(); c.restore(); }
  }

  // ---------- Masa / ahşap zemin (ayrıntı planları): koyu yıkama, kâğıt nesneler delikle ----------
  function masa(L, a = .72, sd = 9) { mass(L.cw, rect(-200, -200, 2400, 1500), a, 0, sd, [0, 0, 1920, 1080, 1.05, .8]); DC.yikama(L, -100, -100, 2000, 1100, 26, .05, sd); }

  // ---------- Kitap (kapalı): kapak bizim çizimimiz (kumul + tek iz), yazısız ----------
  function kitap(L, x, y, w, h, ang = 0, X = {}) {
    const c = L.cw, ca = Math.cos(ang), sa = Math.sin(ang), T = ([u, v]) => [x + u * ca - v * sa, y + u * sa + v * ca];
    const kapak = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(T);
    sil(L, kapak, 1);
    mass(c, kapak, .38, 1, 11, null);
    // sırt
    mass(c, [[-w / 2, -h / 2], [-w / 2 + 26, -h / 2], [-w / 2 + 26, h / 2], [-w / 2, h / 2]].map(T), .6, .5, 12);
    // kapak resmi: iki kumul, ufuk, tek iz (mürekkep; mavi yok)
    const pts = []; for (let i = 0; i <= 12; i++) { const u = -w / 2 + 50 + i * (w - 100) / 12; pts.push([u, h * .12 - Math.abs(Math.sin(i * .9)) * 30]); }
    S(L, pts.map(T), { w: 4, tone: .85, dry: .5, prof: 'even', seed: 13 });
    mass(c, [...pts, [w / 2 - 50, h / 2 - 40], [-w / 2 + 50, h / 2 - 40]].map(T), .3, 1, 14);
    for (let k = 0; k < 7; k++) blot(c, ...T([-w * .05 + k * 16, h * .3 - k * 14]), 4, .6, ang, .5, k);
    return T;
  }

  // ---------- Açık sayfa (kâğıt delik) ----------
  function sayfa(L, poly, a = .1) { sil(L, poly, 1); mass(L.cw, poly, a, 1, 21); }

  // ---------- El (kurye / imparatoriçe): yen + avuç + kapalı parmaklar; çizgi el değil koyu siluet ----------
  // x,y bilek; ang yön (0 sağa); s ölçek (1 → el boyu ~120 px)
  function el(L, x, y, s = 1, ang = 0, X = {}) {
    // yandan el: geniş yen, avuç, aralıklı dört parmak (uçları aşağı kıvrık, tutar gibi), ayrı başparmak. Tek uzun çıkıntı yok (fallik okuma).
    const am = X.am ?? 1, ca = Math.cos(ang), sa = Math.sin(ang), T = ([u, v]) => [x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s];
    mass(L.cw, [[-420, -70], [-10, -52], [0, 52], [-420, 80]].map(T), .9 * am, 3 * s, 41);    // yen (geniş)
    S(L, [[-12, -56], [-4, 54]].map(T), { w: 10 * s, tone: .95, dry: .5, prof: 'even', seed: 44, am });   // yen ağzı
    mass(L.cw, DC.yumusat([[0, -34], [58, -36], [76, -22], [74, 20], [40, 34], [4, 30]], 4).map(T), .88 * am, .5 * s, 42);   // avuç
    for (let k = 0; k < 4; k++) {   // parmaklar: aralıklı, kısa, aşağı kıvrık
      const v0 = -26 + k * 15;
      S(L, [[70, v0], [104, v0 + 2 + k], [118, v0 + 16 + k * 2]].map(T), { w: 11 * s, tone: .88, dry: .1, wet: .5, prof: 'robe', seed: 45 + k, am });
    }
    S(L, [[40, 26], [70, 48], [92, 50]].map(T), { w: 12 * s, tone: .88, dry: .1, wet: .5, prof: 'robe', seed: 43, am });   // başparmak
    return T;
  }

  // ---------- Gezegen dairesi: tek kontur + kararan dolgu (eş merkezli halka yok) ----------
  function gezegen(L, x, y, r, k = 0, sd = 1) {
    const c = []; for (let i = 0; i <= 28; i++) { const q = i / 28 * Math.PI * 2; c.push([x + Math.cos(q) * r, y + Math.sin(q) * r]); }   // tam daire (iki yay göz biçimi veriyordu)
    S(L, c, { w: 2.4, tone: .8, dry: .5, prof: 'even', seed: sd, per: 3 });
    if (k > .01) blot(L.cw, x, y, r * .95, .9 * k, 0, 1, sd + 2);
  }

  // ---------- Kundak: sarılı küçük bohça, yüz yok; beşik (alçak sepet) içinde ----------
  // Sepet beşik, yukarıdan (ayrıntı): yuvarlak örgü kenar, açık battaniye; içinde iki kundak farklı açılarda (yatay sıra yok),
  // kundak = sarılı damla biçimli bohça + açık tonlu küçük baş (koyu "göz" lekesi yok, yüz yok), sargı kıvrımları paralel (çapraz yok).
  function besik(L, x, y, r, t = 0, X = {}) {
    const am = X.am ?? 1, el = []; for (let i = 0; i <= 36; i++) { const q = i / 36 * Math.PI * 2; el.push([x + Math.cos(q) * r * 1.08, y + Math.sin(q) * r * .86]); }
    mass(L.cw, el, .7 * am, 3, 51);
    const ic = el.map(([u, v]) => [x + (u - x) * .82, y + (v - y) * .8]);
    sil(L, ic, 1); mass(L.cw, ic, .16 * am, 3, 54);
    for (let k = 0; k < 28; k++) { const q = k / 28 * Math.PI * 2, c1 = [x + Math.cos(q) * r * .9, y + Math.sin(q) * r * .7], c2 = [x + Math.cos(q + .08) * r * 1.05, y + Math.sin(q + .08) * r * .84]; S(L, [c1, c2], { w: 5, tone: .9, dry: .6, prof: 'even', seed: 300 + k, am }); }   // örgü
    S(L, ic, { w: 6, tone: .85, dry: .5, prof: 'even', seed: 52, am, per: 3 });
    const kun = (cx, cy, ang, sd) => {
      const ca = Math.cos(ang), sa = Math.sin(ang), T = ([u, v]) => [cx + u * ca - v * sa, cy + u * sa + v * ca], nf = 1 + .03 * Math.sin(t * 2.2 + sd);
      const g = [[-150, 0], [-120, -62 * nf], [-20, -76 * nf], [90, -58 * nf], [150, 0], [90, 58 * nf], [-20, 76 * nf], [-120, 62 * nf]];
      mass(L.cw, DC.yumusat(g, 4).map(T), .42 * am, 2, sd);
      for (let k = 0; k < 3; k++) S(L, [[-60 + k * 50, -66], [-40 + k * 50, 66]].map(T), { w: 3.5, tone: .7, dry: .6, prof: 'tip', seed: sd + 10 + k, am });
      const bas = []; for (let i = 0; i < 20; i++) { const q = i / 20 * Math.PI * 2; bas.push([160 + Math.cos(q) * 48, Math.sin(q) * 44]); }
      const B = bas.map(T); sil(L, B, 1); mass(L.cw, B, .2 * am, 1, sd + 20); S(L, [...B, B[0]], { w: 3, tone: .7, dry: .5, prof: 'even', seed: sd + 21, am });
    };
    kun(x - r * .32, y - r * .12, -.5, 61); kun(x + r * .3, y + r * .2, 2.4, 71);
  }
  // Yandan beşik (tur 2): alçak, uzun, düz kenarlı; kısa ayaklar ve dikme çubuklar; içindeki iki küçük yuvarlak kütle yalnız üst kenardan görünür (yüz yok, açık ton baş yok).
  // flu: ıslak katmana soluk çizilir (arka plan).
  function besikYan(L, x, y, w, t = 0, X = {}) {
    // alçak, düz kenarlı yan görünüş; iki ucu biraz yüksek (baş ve ayak tahtası), kısa ayaklar; içte battaniye kabarıklığı ve iki küçük yuvarlak kütle (yalnız tepeleri)
    const am = X.am ?? 1, h = w * .28, ust = y - h - 40, cw = L.cw, nf = 2 * Math.sin(t * 2.2);
    mass(cw, DC.yumusat([[x - w * .42, ust + 4], [x - w * .3, ust - 22 - nf], [x - w * .08, ust - 14], [x + w * .12, ust - 26 + nf], [x + w * .36, ust - 12], [x + w * .44, ust + 4]], 4), .42 * am, 2, 79);   // battaniye
    [[x - w * .24, 44], [x + w * .1, 50]].forEach(([kx, r], i) => INK.blot(cw, kx, ust - 16 - (i ? nf : -nf), r * w / 760, .7 * am, 0, .8, 80 + i));
    if (!X.flu) sil(L, rect(x - w / 2, ust, w, h), 1);
    mass(cw, rect(x - w / 2, ust, w, h), .72 * am, 2, 81);
    for (const sx of [-1, 1]) mass(cw, rect(x + sx * w / 2 - (sx > 0 ? 26 : 0), ust - 50, 26, h + 50), .8 * am, 1, 85 + sx);   // uç tahtaları
    if (!X.flu) {
      S(L, [[x - w / 2 - 8, ust], [x + w / 2 + 8, ust]], { w: 10, tone: .95, dry: .4, prof: 'even', seed: 82, am });
      for (let k = 1; k < 8; k++) S(L, [[x - w / 2 + k * w / 8, ust + 10], [x - w / 2 + k * w / 8, ust + h - 10]], { w: 4, tone: .9, dry: .6, prof: 'even', seed: 83 + k, am });
      for (const sx of [-.47, .47]) S(L, [[x + sx * w, ust + h], [x + sx * w, y]], { w: 12, tone: .95, dry: .3, prof: 'even', seed: 95 + sx * 10, am });
    }
  }

  // ---------- Kılıç kını: kapalı, eğri, yatay; bebeklerden ayrı, beşiğin kenarında ----------
  function kin(L, x, y, len, X = {}) {   // kalın, hafif eğri; iki deri bant (paralel, çapraz değil); kabza yok (haç okunmasın)
    const am = X.am ?? 1, k = X.kalin ?? 1, p = qpts(x, y, x + len * .5, y - 40 * k, x + len, y - 14 * k, 14);
    S(L, p, { w: 26 * k, tone: X.ton ?? .9, dry: .12, wet: .4, prof: s => s > .9 ? (1 - s) / .1 * .7 + .3 : 1, seed: 71, am });
    S(L, p.slice(12), { w: 30 * k, tone: .97, dry: .2, prof: 'cone', seed: 72, am });   // uç kapağı
    S(L, p.slice(0, 12), { w: 6 * k, tone: .5, dry: .7, prof: 'even', seed: 73, am });   // sırt parıltısı yerine kuru doku
    for (const u of [.12, .2]) { const i = Math.round(u * 14), [bx, by] = p[i]; S(L, [[bx - 4, by - 18 * k], [bx + 4, by + 18 * k]], { w: 8 * k, tone: .95, dry: .3, prof: 'even', seed: 74 + i, am }); }
  }

  // ---------- Okunmaz yazı satırları (mektup, dergi) ----------
  function satirlar(L, x, y, w, n, lh = 22, X = {}) {
    for (let k = 0; k < n; k++) { const ww = w * (k === n - 1 ? .55 : .85 + vnoise(k * 3.1 + (X.seed || 0)) * .15); S(L, [[x, y + k * lh], [x + ww * .5, y + k * lh + (vnoise(k) - .5) * 2], [x + ww, y + k * lh]], { w: X.w ?? 3, tone: X.tone ?? .55, dry: .75, prof: 'even', seed: (X.seed || 0) * 40 + k }); }
  }

  // ---------- Satranç tahtası (perspektif) ve tek piyon ----------
  function satranc(L, cx, cy, w, h, X = {}) {
    const P = (u, v) => [cx + (u - .5) * lerp(w * .62, w, v), cy - h / 2 + v * h];   // u,v ∈ 0..1
    for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if ((i + j) % 2) mass(L.cw, [P(i / 8, j / 8), P((i + 1) / 8, j / 8), P((i + 1) / 8, (j + 1) / 8), P(i / 8, (j + 1) / 8)], .42, .6, i * 8 + j);
    [[P(0, 0), P(1, 0)], [P(1, 0), P(1, 1)], [P(1, 1), P(0, 1)], [P(0, 1), P(0, 0)]].forEach((e, i) => S(L, e, { w: 5, tone: .9, dry: .4, prof: 'even', seed: 81 + i }));
    return P;
  }
  function piyon(L, x, y, s = 1, X = {}) {   // kısa, geniş taban; tepede küçük top
    const am = X.am ?? 1;
    mass(L.cw, [[x - 40 * s, y], [x + 40 * s, y], [x + 32 * s, y - 16 * s], [x + 14 * s, y - 26 * s], [x + 10 * s, y - 70 * s], [x + 20 * s, y - 78 * s], [x - 20 * s, y - 78 * s], [x - 10 * s, y - 70 * s], [x - 14 * s, y - 26 * s], [x - 32 * s, y - 16 * s]], .95 * am, .5 * s, 91);
    blot(L.cw, x, y - 98 * s, 21 * s, .96 * am, 0, 1, 92);
  }
  return { yol2D, rect, delikli, isik, sil, saray, ev, kapi, masa, kitap, sayfa, el, gezegen, besik, besikYan, kin, satirlar, satranc, piyon };
})();
window.DE = DE;
