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
    mass(L.cw, rect(x, y - h, w, h), (X.tone ?? .78) * am, 1.5, sd);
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
    S(L, qpts(x - r, y, x, y - r * 1.33, x + r, y, 8), { w: 2.4, tone: .8, dry: .5, prof: 'even', seed: sd });
    S(L, qpts(x + r, y, x, y + r * 1.33, x - r, y, 8), { w: 2.4, tone: .8, dry: .5, prof: 'even', seed: sd + 1 });
    if (k > .01) blot(L.cw, x, y, r * .95, .9 * k, 0, 1, sd + 2);
  }

  // ---------- Kundak: sarılı küçük bohça, yüz yok; beşik (alçak sepet) içinde ----------
  function besik(L, x, y, w, X = {}) {   // örgü sepet: yuvarlak alt, açık ağız (sanduka/sandık okunmasın: köşe yok)
    const am = X.am ?? 1, alt = INK.qpts(x - w / 2, y - 30, x, y + 190, x + w / 2, y - 30, 16);
    mass(L.cw, [...alt], .6 * am, 3, 51, [0, y - 30, 0, y + 150, .7, 1.1]);
    S(L, [[x - w / 2 - 10, y - 34], [x, y - 44], [x + w / 2 + 10, y - 34]], { w: 14, tone: .95, dry: .4, prof: 'even', seed: 52, am });
    for (let k = 1; k < 4; k++) S(L, INK.qpts(x - w / 2 + k * 20, y - 30 + k * 32, x, y - 10 + k * 50, x + w / 2 - k * 20, y - 30 + k * 32, 10), { w: 3, tone: .85, dry: .75, prof: 'even', seed: 53 + k, am });   // örgü sıraları
  }
  function kundak(L, x, y, s = 1, t = 0, X = {}) {   // y: battaniye hizası; nefesle hafif kabarır; açık tonlu bohça, koyu yuvarlak baş, yüz yok
    const am = X.am ?? 1, nf = 1 + .03 * Math.sin(t * 2.2 + x * .01);
    const g = []; for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; g.push([x + 20 * s + Math.cos(a) * 80 * s, y - 34 * s + Math.sin(a) * 36 * s * nf]); }
    mass(L.cw, g, .32 * am, 2 * s, 61);
    S(L, DC.yumusat(g, 1).slice(0, 12), { w: 3 * s, tone: .7, dry: .5, prof: 'even', seed: 60, am });
    blot(L.cw, x - 66 * s, y - 42 * s, 26 * s, .85 * am, 0, 1.05, 62);    // baş: yuvarlak, yüz yok
    for (let k = 0; k < 2; k++) S(L, [[x - 10 * s + k * 50 * s, y - 66 * s], [x + 6 * s + k * 50 * s, y - 4 * s]], { w: 3 * s, tone: .6, dry: .6, prof: 'tip', seed: 63 + k, am });   // sargı kıvrımı (paralel; çapraz değil)
  }

  // ---------- Kılıç kını: kapalı, eğri, yatay; bebeklerden ayrı, beşiğin kenarında ----------
  function kin(L, x, y, len, X = {}) {
    const am = X.am ?? 1, p = qpts(x, y, x + len * .5, y - 26, x + len, y - 6, 10);
    S(L, p, { w: 22, tone: .9, dry: .15, wet: .4, prof: 'even', seed: 71, am });
    S(L, [[x - 8, y - 20], [x - 8, y + 20]], { w: 10, tone: .95, dry: .3, prof: 'even', seed: 72, am });   // ağız kısmı (kabza yok: haç okunmasın)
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
  return { yol2D, rect, delikli, isik, sil, saray, ev, kapi, masa, kitap, sayfa, el, gezegen, besik, kundak, kin, satirlar, satranc, piyon };
})();
window.DE = DE;
