// dune_cizim.js: Zaman Kuryesi / Dune Mesihi için çizim ilkelleri (K3 üslup kapısı).
// ran/lib/ran_cizim.js'in yerine yazıldı; LemoLab ink-wash motorunun (lib/ink.bundle.js, MIT) fırça ilkellerini kullanır.
// Üslup: tek renk mürekkep (sumi) + TEK mavi (BLUE): yalnız "görü" (görülen yol, önden gelen izler, ufuktaki ışık çizgisi).
// Filmden hiçbir tasarım yok: damıtıcı giysi, kapüşon, ornitopter, solucan, brütalist gri-turuncu dil yok. Figürler koyu siluet, yüz çizgisi yok.
// Koordinatlar dünya pikseli (1920×1080). L = layerSet() (wet, dry, col).
'use strict';
const DC = (() => {
  const { mk, draw, mass, blot, TONE } = INK;
  const { clamp, lerp, vnoise } = LIB;
  const BLUE = [46, 111, 176];   // #2E6FB0: baharatın mavisi; görüntüdeki tek renk
  const S = (L, pts, o) => draw(L.ink || L, mk(pts, o), o.p ?? 1, o.am ?? 1);
  const B = (L, pts, o) => draw(L.ink || L, mk(pts, { ...o, color: BLUE }), o.p ?? 1, o.am ?? 1);

  // kamera: k = parallaks payı (0 sabit gök, 1 ön plan)
  function camK(L, cx, cy, z = 1, k = 1) { const x = cx * k + 960 * (1 - k); L.xf(z, 960 - x * z, 540 - cy * z); }

  // ---------- Gece göğü: üstte koyu, ufka doğru açılan ıslak yıkama; yıldız yok (yıldız şekli haç okunabilir) ----------
  function gok(L, k = .72, alt = .36) { mass(L.cw, [[-2000, -400], [6000, -400], [6000, 1500], [-2000, 1500]], k, 0, 1, [0, -100, 0, 900, 1, alt]); }

  // ---------- Kumul sırtı: testere dişi (rüzgâr yüzü uzun ve yatık, rüzgâraltı kısa ve dik); her kumulun boyu ayrı ----------
  function sirt(x, o) {
    const w = x * o.f / Math.PI + o.ph + (vnoise(x * .0013 + o.ph * 3) - .5) * 1.1, k = Math.floor(w), u = w - k, r = o.rise ?? .74;
    const h = u < r ? Math.pow(u / r, 1.5) : Math.pow((1 - u) / (1 - r), .65);
    const amp = o.amp * (.55 + .7 * vnoise(k * 3.7 + o.ph));
    return o.y - amp * h - (vnoise(x * .003 + o.ph) - .5) * o.amp * .2;
  }
  // bir kumul katmanı: önce altındaki mürekkebi siler (örtme), sonra kendi dolgusu: sırtta açık, aşağı koyulaşır;
  // her tepenin rüzgâraltı (sağ) yüzü sırta yapışık koyu bant; sırt çizgisi kuru fırça.
  function kumul(L, o) {
    const x0 = o.x0 ?? -800, x1 = o.x1 ?? 4400, n = o.n ?? 120, top = [];
    for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n); top.push([x, sirt(x, o)]); }
    const am = o.am ?? 1, c = L.cw, poly = [...top, [x1, o.y + 1400], [x0, o.y + 1400]];
    if (o.ort !== false) { c.save(); c.globalCompositeOperation = 'destination-out'; mass(c, poly, 1, 0, 0); c.restore(); }
    mass(c, poly, o.tone * am, 2, o.seed || 3, [0, o.y - o.amp, 0, o.y + (o.fall ?? 500), o.g0 ?? .55, o.g1 ?? 1.25]);
    if (o.lee) for (let i = 1; i < n; i++) {
      if (top[i][1] < top[i - 1][1] && top[i][1] <= top[i + 1][1]) {   // tepe: inen yamaç boyunca bant
        let j = i; while (j < n && top[j + 1][1] >= top[j][1] && j - i < n / 3) j++;
        const seg = top.slice(i, j + 1); if (seg.length < 2) continue;
        const ft = seg[seg.length - 1], d = ft[1] - top[i][1]; if (d < 4) continue;
        mass(c, [...seg, [ft[0] - d * .2, ft[1] + d * .25], [top[i][0] - d * .15, ft[1] + d * .1]], o.lee * am, 1.5, (o.seed || 3) * 7 + i, [top[i][0], top[i][1], top[i][0], ft[1] + d * .3, 1, .35]);
      }
    }
    S(L, top, { w: o.lw ?? 5, tone: o.ltone ?? .75, dry: .65, prof: 'even', seed: (o.seed || 3) * 13, am, per: 4, ds: 3 });
    return top;
  }

  // ---------- Taş saray: düz, dikdörtgen kütleler; kubbe, minare, kemer yok ----------
  // x: orta, y: taban, s: ölçek (1 → genişlik ~460 px). En yüksek blok eninden alçak (kule okunmasın).
  function saray(L, X) {
    const x = X.x, y = X.y, s = X.s ?? 1, am = X.am ?? 1, sd = X.seed ?? 17;
    const blok = [[-150, 120, 115, .74], [-40, 190, 160, .82], [130, 150, 125, .76], [255, 80, 85, .7], [-260, 95, 80, .7], [-300, 640, 58, .66]];   // son: önde uzun alçak sur
    const kut = [];
    for (const [dx, w, h, t] of blok) {
      const bx = x + dx * s, by = y, bw = w * s, bh = h * s;
      mass(L.cw, [[bx, by], [bx + bw, by], [bx + bw, by - bh], [bx, by - bh]], t * am, 1.2 * s, sd + dx);
      // üst kenar: düz, kuru fırça
      S(L, [[bx - 2, by - bh], [bx + bw + 2, by - bh]], { w: 4 * s, tone: TONE.jiao, dry: .45, prof: 'even', seed: sd * 3 + dx, am });
      kut.push([bx, by, bw, bh]);
    }
    // dar dikdörtgen pencereler (koyu nokta); kemer yok
    for (const [bx, by, bw, bh] of kut.slice(0, 5)) for (let k = 0; k < Math.floor(bw / (38 * s)); k++) {
      const wx = bx + 14 * s + k * 38 * s, wy = by - bh * .62;
      if (wx + 6 * s < bx + bw - 8 * s) mass(L.cw, [[wx, wy], [wx + 7 * s, wy], [wx + 7 * s, wy + 16 * s], [wx, wy + 16 * s]], .5 * am, 0, sd + k);
    }
    return { top: y - 160 * s, x0: x - 300 * s, x1: x + 340 * s };
  }

  // ---------- Ayak izi ----------
  function iz(L, x, y, s, a, sd, mavi = false) {
    if (a <= .01) return;
    if (mavi) { const c = L.cc; c.save(); c.globalAlpha = clamp(a); c.fillStyle = `rgb(${BLUE})`; c.beginPath(); c.ellipse(x, y, 9 * s, 2.6 * s, -.04, 0, Math.PI * 2); c.fill(); c.restore(); }
    else blot(L.cw, x, y, 8 * s, a, -.04, .3, sd);
  }

  const PB = [[0, -6.6], [3, -6], [4.6, -3.6], [5, -.6], [5.5, 1.1], [4.7, 2.5], [4.5, 4.4], [2.2, 5.9], [-1.4, 4.8], [-4.1, 1.2], [-4.6, -2.6], [-3, -5.8]];   // Paul başı ¾ (+u ön)
  // ---------- Paul: yürüyen koyu siluet (araclar/hareket yürüyüş çözücüsü) ----------
  // Y: HAREKET.yuruyusYolu çıktısı (x, faz, go, poz). gy: zemin. s: figür birimi → px (boy ≈ 95 s). Kapüşonsuz, kısa saç, yüz yok.
  function paul(L, Y, gy, s, X = {}) {
    const dir = X.dir ?? 1, am = X.am ?? 1, sd = X.seed ?? 41, P = ([u, v]) => [Y.x + (u - 40) * s * dir, gy + (v - 120) * s];
    const Po = Y.poz, k = Po.kalca, kY = k[1];
    const bacak = (i, tone) => {
      const f = Po.ayaklar[i];
      S(L, [k, f.diz, f.bilek].map(P), { w: 5.6 * s, tone, dry: .05, wet: .5, bristle: .25, prof: 'even', seed: sd + i, am, per: 6 });
      const e = f.egim * Math.PI / 180, ux = Math.cos(e), uy = Math.sin(e);
      S(L, [f.bilek, [f.bilek[0] + 6.5 * ux, f.bilek[1] + 6.5 * uy + .6]].map(P), { w: 3.6 * s, tone, dry: .2, prof: 'nail', seed: sd + 5 + i, am });
    };
    const kolA = (u, i) => Math.sin(2 * Math.PI * Y.faz + (i ? Math.PI : 0)) * .36 * Y.go;   // kol, karşı bacakla salınır
    const omuz = [41, kY - 33], kol = (i, tone) => {
      const a = kolA(0, i) + (X.kolEk ? X.kolEk[i] : 0), dirsek = [omuz[0] + Math.sin(a) * 15, omuz[1] + Math.cos(a) * 15], a2 = a + .25 + Math.max(0, a) * .4;
      const el = [dirsek[0] + Math.sin(a2) * 13.5, dirsek[1] + Math.cos(a2) * 13.5];
      S(L, [omuz, dirsek, el].map(P), { w: 4.6 * s, tone, dry: .05, wet: .5, bristle: .25, prof: 'robe', seed: sd + 10 + i, am, per: 6 });
      return el;
    };
    const arka = 1 - Po.on;
    kol(arka === 0 ? 0 : 1, .62);
    bacak(arka, .66);
    // gövde: düz, uyluk ortasına inen tunik; kutu değil (omuz eğimi, bel daralması, adımla açılan etek)
    const ea = Po.ayaklar[arka].diz, eo = Po.ayaklar[Po.on].diz, hk = [lerp(k[0], ea[0], .5), lerp(k[1], ea[1], .5)], ho = [lerp(k[0], eo[0], .5), lerp(k[1], eo[1], .5)];
    const govde = [[35.5, kY - 30], [38, kY - 34.5], [45, kY - 33.5], [47.5, kY - 28], [46.4, kY - 16], [45.2, kY - 4], [ho[0] + 4.5, ho[1]], [hk[0] - 4.5, hk[1] + .5], [34, kY - 4], [33.6, kY - 18]];
    mass(L.cw, govde.map(P), .93 * am, 1 * s, sd + 20);
    S(L, [[35.5, kY - 30], [33.6, kY - 18], [34, kY - 4], [hk[0] - 4.5, hk[1]]].map(P), { w: 2.6 * s, tone: TONE.jiao, dry: .3, prof: 'robe', seed: sd + 21, am });
    bacak(Po.on, .95);
    // boyun + baş: ¾ (çene ve burun ucu bakış yönünde); yüz çizgisi yok; kısa saç baş konturunun içinde (ayrı darbe yok: hale okunmasın)
    const hx = 42.4, hy = kY - 43.5;
    mass(L.cw, [[39.6, kY - 33.5], [44.2, kY - 33.5], [44.6, kY - 39], [40, kY - 39.5]].map(P), .93 * am, .3 * s, sd + 30);
    // baş: tek yumuşatılmış kütle (ayrı çene lekesi arada "ağız" boşluğu açıyordu); burun çıkıntısı çok küçük
    mass(L.cw, yumusat(PB.map(([u, v]) => [hx + u, hy + v]), 5).map(P), .96 * am, .15 * s, sd);
    kol(arka === 0 ? 1 : 0, .95);
    return { bas: P([hx, hy]), ayak: P([40, 120]) };
  }

  // ---------- Paul: duran ¾ (iç mekân); kollardan biri hafif öne (sayıyor) ----------
  function paulDur(L, x, gy, s, X = {}) {
    const g = X.g || HAREKET.yuruyus({ tip: 'yuru' });
    const Y = { x, faz: .25, go: 0, poz: g.poz(.25, 0) };
    return paul(L, Y, gy, s, { ...X, kolEk: X.kolEk || [.15, -.55] });
  }

  // ---------- Stilgar: oturan, iri, dinleyen siluet; kısa düz sakal (çene kütlesi, ağız yok) ----------
  // x: kalça, y: oturağın üstü, s: ölçek (Paul ile aynı birim), dir: baktığı yön
  function stilgar(L, x, y, s, X = {}) {
    const d = X.dir ?? 1, am = X.am ?? 1, sd = X.seed ?? 61, t = X.t ?? 0;
    const P = ([u, v]) => [x + u * s * d, y + v * s];
    const nefes = Math.sin(t * 1.4) * .4;
    // arka bacak (soluk), gövde, ön bacak
    S(L, [[2, 0], [17, 1], [18, 26], [21, 27]].map(P), { w: 6.4 * s, tone: .6, dry: .05, wet: .5, bristle: .25, prof: 'even', seed: sd + 1, am, per: 6 });
    const govde = [[-7, -38 + nefes], [0, -42 + nefes], [8, -40 + nefes], [11, -30], [10, -14], [12, 2], [-6, 3], [-9, -12], [-10, -28]];
    mass(L.cw, govde.map(P), .9 * am, 1 * s, sd);
    S(L, [[-7, -38], [-10, -26], [-9, -10], [-6, 3]].map(P), { w: 3 * s, tone: TONE.jiao, dry: .3, prof: 'robe', seed: sd + 2, am });
    S(L, [[0, 1], [15, 2.5], [16, 27], [20, 28]].map(P), { w: 6.8 * s, tone: .93, dry: .05, wet: .5, bristle: .25, prof: 'even', seed: sd + 3, am, per: 6 });
    // kucakta yatay tomar (kayıtlar); dikey değil (haç okunmasın)
    mass(L.cw, [[8, -3], [24, -4], [24, 0], [8, 1]].map(P), .3 * am, .5 * s, sd + 4);
    S(L, [[8, -1.5], [24, -2.5]].map(P), { w: 1.2 * s, tone: .7, dry: .5, prof: 'even', seed: sd + 5, am });
    // kol: omuzdan dize, el tomarın üstünde
    S(L, [[3, -36], [7, -22], [14, -5]].map(P), { w: 5 * s, tone: .9, dry: .05, wet: .5, bristle: .25, prof: 'robe', seed: sd + 6, am, per: 6 });
    // baş: Paul'e doğru hafif kalkık (dinliyor)
    const hx = 3.5, hy = -48 + nefes, tilt = X.tilt ?? -.25;
    S(L, [[2, -40], [3, -44]].map(P), { w: 4.6 * s, tone: .9, dry: .05, wet: .5, bristle: .2, prof: 'even', seed: sd + 7, am });
    blot(L.cw, ...P([hx, hy]), 6.2 * s, .95 * am, tilt * d, 1.1, sd + 8);
    // sakal: kısa, düz, çene altında; ağız çizgisi yok
    mass(L.cw, [[hx + 0, hy + 2.5], [hx + 4.6, hy + 2.5], [hx + 3.6, hy + 8.4], [hx - .5, hy + 8.6]].map(P), .92 * am, .6 * s, sd + 9);
    return { bas: P([hx, hy]) };
  }

  // ---------- ¾ baş ve omuz silueti (sola bakar). Birim: baş yüksekliği ~1,25. ----------
  // Yüz çizgisi yok. Göz bölgesi en koyu gölge (körlük); yanak düzlemi bir ton açık (¾ okunsun).
  const BAS = [[.05, -.62], [.30, -.58], [.46, -.42], [.52, -.18], [.48, .05], [.40, .22], [.34, .40], [.36, .62], [.70, .74], [.86, .92], [.90, 1.25], [-.80, 1.25], [-.70, .96], [-.36, .74], [-.18, .58], [-.16, .42], [-.22, .35], [-.30, .29], [-.31, .21], [-.34, .13], [-.33, .07], [-.39, .01], [-.35, -.11], [-.37, -.19], [-.35, -.32], [-.27, -.50], [-.12, -.60]];
  const YUZ = [[-.35, -.30], [-.37, -.19], [-.35, -.11], [-.39, .01], [-.33, .07], [-.34, .13], [-.31, .21], [-.30, .29], [-.22, .35], [-.05, .32], [.10, .22], [.06, .0], [.02, -.22], [-.12, -.34]];
  function yumusat(P, per = 6) {   // kapalı Catmull-Rom
    const out = [], n = P.length;
    for (let i = 0; i < n; i++) {
      const p0 = P[(i - 1 + n) % n], p1 = P[i], p2 = P[(i + 1) % n], p3 = P[(i + 2) % n];
      for (let k = 0; k < per; k++) { const t = k / per, t2 = t * t, t3 = t2 * t, f = (a, b, c, d) => .5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3); out.push([f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])]); }
    }
    return out;
  }
  const BASY = yumusat(BAS);
  const basPts = (cx, cy, s, d = 1) => BASY.map(([u, v]) => [cx + u * s * d, cy + v * s]);
  function bas34(L, cx, cy, s, X = {}) {
    const am = X.am ?? 1, d = X.dir ?? 1, sd = X.seed ?? 81, P = ([u, v]) => [cx + u * s * d, cy + v * s];
    mass(L.cw, BASY.map(P), (X.tone ?? .97) * am, .004 * s, sd);
    // yanak düzlemi: kuru katmanda değil, ıslakta daha az yoğun: önce başın tamamı koyu çizildiği için burada yalnız kontur ve kuru doku
    S(L, BAS.slice(13, 27).map(P), { w: .018 * s, tone: TONE.jiao, dry: .35, prof: 'even', seed: sd + 1, am, per: 6 });
    // kısa saç: tepe konturuna TEĞET, içte kalan kısa kuru darbeler (dışa taşan ışınsı darbe yok: hale/diken tacı okunmasın)
    for (let j = 0; j < 7; j++) {
      const a0 = BAS[(j % 6)], a1 = BAS[(j % 6) + 1], m = [lerp(a0[0], a1[0], .3) * .93 + .01, lerp(a0[1], a1[1], .3) * .93 + .02], q = [lerp(a0[0], a1[0], .8) * .93 + .01, lerp(a0[1], a1[1], .8) * .93 + .02];
      S(L, [m, q].map(P), { w: .02 * s, tone: .99, dry: .5, prof: 'tip', seed: sd + 10 + j, am });
    }
    return { P, yuz: YUZ.map(P) };
  }

  // ---------- Dar koridor: kehanet anında mürekkep kadrajı iki yandan daraltır (ekran uzayı) ----------
  // n: 0 açık → 1 dar; t: kenarın kaynaması; w: dar hâlde kalan genişlik
  function koridor(L, n, t, X = {}) {
    if (n <= .002) return;
    const c = L.cw, cx = X.cx ?? 960, half = lerp(1100, (X.w ?? 520) / 2, n), tq = Math.floor(t * 12) / 12;
    // kenar: düşük frekanslı, yuvarlak dalgalanma (sivri diş yok: ağız/çene okunmasın); ıslak mürekkep birleştiricide yayılır
    for (const side of [-1, 1]) {
      const pts = [], N = 36;
      for (let i = 0; i <= N; i++) {
        const y = -80 + i / N * 1240, e = (vnoise(i * .16 + side * 7 + tq * .12) - .5) * 110 + (vnoise(i * .45 + side * 3 + tq * .3) - .5) * 26;
        pts.push([cx + side * (half + e * (.3 + .7 * n)), y]);
      }
      const out = side < 0 ? [[-200, 1200], [-200, -100]] : [[2120, 1200], [2120, -100]], poly = [...pts, ...out];
      for (const [cc, op, a] of [[L.cc, 'destination-out', 1], [c, 'source-over', .92 * clamp(n * 1.6)]]) {
        cc.save(); cc.setTransform(1, 0, 0, 1, 0, 0); cc.globalCompositeOperation = op; mass(cc, poly, a, 0, 5 + side); cc.restore();
      }
      // kenara yapışık birkaç yumuşak damla (kenardan kopuk değil)
      c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
      for (let k = 0; k < 4; k++) {
        const i = 4 + k * 8, ex = pts[i][0] - side * (12 + vnoise(k * 3.3 + side) * 18), y = pts[i][1];
        blot(c, ex, y, (14 + vnoise(k * 2.1 + side) * 16) * n, .7 * n, k, .9, k + side * 20);
      }
      c.restore();
    }
  }

  // ---------- Rüzgârla sürüklenen kum: kuru, ince, yatay darbeler (kumun hareketi) ----------
  function kumAkisi(L, t, y0, y1, x0, x1, n = 26, am = 1) {
    for (let i = 0; i < n; i++) {
      const sp = 260 + vnoise(i * 3.1) * 220, span = x1 - x0, x = x0 + ((vnoise(i * 7.7) * span + t * sp) % span), y = lerp(y0, y1, vnoise(i * 5.3 + 2));
      const len = 40 + vnoise(i * 1.3) * 90;
      S(L, [[x, y], [x + len * .5, y - 2], [x + len, y - 1]], { w: 1.6, tone: .5, dry: .8, prof: 'tip', seed: 900 + i, am: am * Math.sin(Math.PI * (((vnoise(i * 7.7) * span + t * sp) % span) / span)) });
    }
  }
  return { BLUE, S, B, camK, gok, sirt, kumul, saray, iz, paul, paulDur, stilgar, bas34, basPts, koridor, kumAkisi };
})();
window.DC = DC;
