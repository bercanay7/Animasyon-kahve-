// lib/gece.js: "Uyku İçin Mitoloji" geçişlerinin sade gece motoru (Canvas 2D).
// Dil: lacivert gök, tohumlu yıldızlar (yalnız nokta; dört kollu yıldız = haç), tek sıcak ışık, koyu siluet figür.
// Figür uzayı araclar/hareket ile aynı: ayaklar y=120, kalça x=40, figür +x'e bakar, boy ≈ 95 birim.
// Bütün rastgelelik tohumlu (Math.random yok): her işçi aynı kareyi çizer.
(function (kok) {
  'use strict';
  const W = 1920, H = 1080;
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const ease = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
  const ramp = (t, a, b) => ease((t - a) / (b - a));
  const lerp = (a, b, u) => a + (b - a) * u;
  const lerpP = (p, q, u) => [lerp(p[0], q[0], u), lerp(p[1], q[1], u)];
  function hash(n) { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); }
  function nz(x, seed = 0) { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i + seed * 101.3), hash(i + 1 + seed * 101.3), u); }
  function rng(seed) { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const kipir = (t, k = 1) => Math.sin(t * 1.3 * k) * 0.6 + Math.sin(t * 2.7 * k + 1.7) * 0.3 + Math.sin(t * 5.1 * k + 4.1) * 0.1;

  const R = {
    siluet: '#020309', uzak: '#0a1122', zemin: '#03060d', sicak: '255,168,92', ay: '#f1c98c',
  };

  // ---------------------------------------------------------------- gök
  const YILDIZ = (() => { const r = rng(1907), a = []; for (let i = 0; i < 420; i++) { const z = r(); a.push({ x: r() * W, y: -1500 + r() * (H + 1500), r: .55 + 1.5 * z * z * z, a: .25 + .65 * r(), f: .15 + .35 * r(), s: r() * 100, sic: r() < .25 }); } return a; })();
  // o: { ufukY, pan (dikey kayma, px), isik:{x,y,r,a}, yildiz (0..1), t, ust (renk çarpanı) }
  function gok(ctx, o) {
    const pan = o.pan || 0, uy = o.ufukY + pan;
    const g = ctx.createLinearGradient(0, uy - 1300, 0, uy);
    g.addColorStop(0, '#02050c'); g.addColorStop(.6, '#081229'); g.addColorStop(.9, '#12224a'); g.addColorStop(1, '#1b2d57');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    if (o.isik) {                                     // tek sıcak ışık: gökte geniş yumuşak parıltı
      const L = o.isik, rg = ctx.createRadialGradient(L.x, L.y + pan, 0, L.x, L.y + pan, L.r);
      rg.addColorStop(0, `rgba(${R.sicak},${.34 * L.a})`); rg.addColorStop(.35, `rgba(${R.sicak},${.12 * L.a})`); rg.addColorStop(1, `rgba(${R.sicak},0)`);
      ctx.fillStyle = rg; ctx.fillRect(0, 0, W, H);
    }
    const ya = o.yildiz ?? 1;
    if (ya > 0) for (const s of YILDIZ) {
      const y = s.y + pan * .6; if (y < -4 || y > uy - 8 || y > H) continue;
      const tw = .7 + .3 * Math.sin(o.t * s.f * 2 + s.s);
      ctx.fillStyle = s.sic ? `rgba(255,226,190,${s.a * tw * ya})` : `rgba(214,226,255,${s.a * tw * ya})`;
      ctx.beginPath(); ctx.arc(s.x, y, s.r, 0, 7); ctx.fill();
    }
  }
  // Ay: sıcak, alçak; figürün başının arkasına gelmez (hale), sahneler bunu yerleşimle sağlar.
  function ay(ctx, x, y, r, a = 1) {
    const h = ctx.createRadialGradient(x, y, r * .8, x, y, r * 5);
    h.addColorStop(0, `rgba(${R.sicak},${.22 * a})`); h.addColorStop(1, `rgba(${R.sicak},0)`);
    ctx.fillStyle = h; ctx.beginPath(); ctx.arc(x, y, r * 5, 0, 7); ctx.fill();
    const d = ctx.createRadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r);
    d.addColorStop(0, `rgba(250,222,170,${a})`); d.addColorStop(1, `rgba(226,170,104,${a})`);
    ctx.fillStyle = d; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
  }
  // Tepe/yamaç: noktalardan yumuşak dolgu + üst kenarda ince sıcak kenar ışığı
  function yamac(ctx, pts, renk, kenar = 0, altY = H + 400) {
    ctx.beginPath(); ctx.moveTo(pts[0][0], altY); ctx.lineTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length - 1; i++) { const m = lerpP(pts[i], pts[i + 1], .5); ctx.quadraticCurveTo(pts[i][0], pts[i][1], m[0], m[1]); }
    const s = pts[pts.length - 1]; ctx.lineTo(s[0], s[1]); ctx.lineTo(s[0], altY); ctx.closePath();
    ctx.fillStyle = renk; ctx.fill();
    if (kenar > 0) {
      ctx.save(); ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < pts.length - 1; i++) { const m = lerpP(pts[i], pts[i + 1], .5); ctx.quadraticCurveTo(pts[i][0], pts[i][1], m[0], m[1]); }
      ctx.lineTo(s[0], s[1]); ctx.strokeStyle = `rgba(${R.sicak},${kenar})`; ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
    }
  }
  // yamaç çizgisi üzerinde y (doğrusal parçalar; figür ve kaya yerleşimi için)
  function yamacY(pts, x) {
    if (x <= pts[0][0]) return pts[0][1];
    for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) { const u = (x - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0]); return lerp(pts[i - 1][1], pts[i][1], u); }
    return pts[pts.length - 1][1];
  }

  // ---------------------------------------------------------------- kaya
  const KAYA = (() => { const r = rng(77), a = []; const n = 14; for (let i = 0; i < n; i++) a.push(.86 + .2 * r()); return a; })();
  function kayaYol(ctx, x, y, r, aci) {
    const n = KAYA.length, p = [];
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + aci; const q = [Math.cos(a) * r * KAYA[i], Math.sin(a) * r * KAYA[i] * .92]; const c = Math.cos(aci * 0), s = 0; p.push([x + q[0], y + q[1]]); }
    ctx.beginPath();
    for (let i = 0; i <= n; i++) { const a = p[i % n], b = p[(i + 1) % n], m = lerpP(a, b, .5); if (i === 0) ctx.moveTo(m[0], m[1]); else ctx.quadraticCurveTo(a[0], a[1], m[0], m[1]); }
    ctx.closePath();
  }
  function kaya(ctx, x, y, r, aci, isik = 0, isikX = 1) {
    kayaYol(ctx, x, y, r, aci); ctx.fillStyle = '#05080f'; ctx.fill();
    if (isik > 0) {                                   // ışık tarafında kenar parıltısı (kaya döner, ışık sabit)
      ctx.save(); kayaYol(ctx, x, y, r, aci); ctx.clip();
      const g = ctx.createRadialGradient(x + isikX * r * 1.5, y - r * .9, r * .5, x + isikX * r * 1.5, y - r * .9, r * 1.6);
      g.addColorStop(0, `rgba(${R.sicak},${.22 * isik})`); g.addColorStop(1, `rgba(${R.sicak},0)`);
      ctx.fillStyle = g; ctx.fillRect(x - r * 1.3, y - r * 1.3, r * 2.6, r * 2.6); ctx.restore();
    }
  }

  // ---------------------------------------------------------------- figür
  const dn = (p, a, L) => [p[0] + Math.sin(a) * L, p[1] + Math.cos(a) * L];   // aşağıdan açı, + ileri
  const up = (p, a, L) => [p[0] + Math.sin(a) * L, p[1] - Math.cos(a) * L];   // yukarıdan açı, + ileri
  // Açılarla poz: { kalca, govde, bas, kol:[[a1,a2],[a1,a2]], bacak:[[a1,a2],[a1,a2]], yuz }   (0: uzak, 1: yakın)
  function poz(o) {
    const k = o.kalca || [40, 74];
    const omuz = up(k, o.govde || 0, 27), boyun = up(k, o.govde || 0, 30);
    const basAci = (o.govde || 0) + (o.bas || 0);
    const bas = up(boyun, basAci, 7.5);
    const kollar = (o.kol || [[-.15, -.05], [.15, .25]]).map(([a1, a2]) => { const d = dn(omuz, a1, 15); return [omuz, d, dn(d, a2, 14)]; });
    const bacaklar = (o.bacak || [[-.12, -.12], [.12, .12]]).map(([a1, a2, eg]) => { const d = dn(k, a1, 23); const b = dn(d, a2, 23); return { kalca: k, diz: d, bilek: b, egim: eg || 0, ayakAci: o.ayakAci }; });
    return { kalca: k, omuz, boyun, bas, basAci, kollar, bacaklar, yuz: o.yuz ?? 1, govde: o.govde || 0 };
  }
  // HAREKET yürüyüş pozundan iskelet (kollar zıt salınır)
  function yuruPoz(hp, faz, go, o = {}) {
    const k = hp.kalca, g = o.govde ?? .06;
    const sal = Math.sin(2 * Math.PI * faz) * .32 * go;
    const bacaklar = hp.ayaklar.map(a => ({ kalca: k, diz: a.diz, bilek: a.bilek, egim: a.egim }));
    const sira = hp.on === 0 ? [bacaklar[1], bacaklar[0]] : [bacaklar[0], bacaklar[1]];   // [uzak, yakın]
    const p = poz({ kalca: k, govde: g, bas: o.bas || 0, yuz: o.yuz, kol: o.kol || [[sal, sal + .25], [-sal, -sal + .25]] });
    p.bacaklar = sira; return p;
  }
  // iki pozu eklem eklem karıştır
  function karistir(A, B, u) {
    if (u <= 0) return A; if (u >= 1) return B;
    const L = (p, q) => lerpP(p, q, u);
    return {
      kalca: L(A.kalca, B.kalca), omuz: L(A.omuz, B.omuz), boyun: L(A.boyun, B.boyun), bas: L(A.bas, B.bas), basAci: lerp(A.basAci, B.basAci, u), govde: lerp(A.govde, B.govde, u),
      kollar: A.kollar.map((k, i) => k.map((p, j) => L(p, B.kollar[i][j]))),
      bacaklar: A.bacaklar.map((b, i) => ({ kalca: L(b.kalca, B.bacaklar[i].kalca), diz: L(b.diz, B.bacaklar[i].diz), bilek: L(b.bilek, B.bacaklar[i].bilek), egim: lerp(b.egim || 0, B.bacaklar[i].egim || 0, u) })),
      yuz: lerp(A.yuz, B.yuz, u),
    };
  }
  // pozu dikey kaydır: en alçak bilek zemine (118.4) otursun
  function yereBas(p, zemin = 118.4) {
    const dy = zemin - Math.max(...p.bacaklar.map(b => b.bilek[1]));
    const s = q => [q[0], q[1] + dy];
    return Object.assign({}, p, { kalca: s(p.kalca), omuz: s(p.omuz), boyun: s(p.boyun), bas: s(p.bas), kollar: p.kollar.map(k => k.map(s)), bacaklar: p.bacaklar.map(b => ({ kalca: s(b.kalca), diz: s(b.diz), bilek: s(b.bilek), egim: b.egim })) });
  }
  function uzuv(ctx, pts, w1, w2) {
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.lineWidth = w1; ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); ctx.lineTo(pts[1][0], pts[1][1]); ctx.stroke();
    ctx.lineWidth = w2; ctx.beginPath(); ctx.moveTo(pts[1][0], pts[1][1]); ctx.lineTo(pts[2][0], pts[2][1]); ctx.stroke();
  }
  function ayak(ctx, b, yon = 1) {
    const a = (b.egim || 0) * Math.PI / 180 + (b.ayakAci || 0);
    ctx.lineWidth = 3.6; ctx.beginPath(); ctx.moveTo(b.bilek[0] - 1, b.bilek[1]);
    ctx.lineTo(b.bilek[0] + Math.cos(a) * 6.5, b.bilek[1] + Math.sin(a) * 6.5); ctx.stroke();
  }
  // gövde: omurga çevresinde sivrilen şekil (kutu değil); ön taraf göğüs, arka taraf sırt
  function govde(ctx, p) {
    const k = p.kalca, o = p.omuz, ux = o[0] - k[0], uy = o[1] - k[1], L = Math.hypot(ux, uy), u = [ux / L, uy / L], n = [-u[1], u[0]];
    const at = (s, w) => [k[0] + u[0] * L * s + n[0] * w, k[1] + u[1] * L * s + n[1] * w];
    const f = [at(-.05, 5.6), at(.35, 5.0), at(.72, 7.4), at(1.02, 4.8)];         // ön
    const b = [at(1.04, -4.2), at(.7, -6.0), at(.35, -5.0), at(-.05, -6.6)];      // arka
    ctx.beginPath(); ctx.moveTo(f[0][0], f[0][1]);
    ctx.bezierCurveTo(f[1][0], f[1][1], f[2][0], f[2][1], f[3][0], f[3][1]);
    ctx.quadraticCurveTo(o[0] + u[0] * 2.5, o[1] + u[1] * 2.5, b[0][0], b[0][1]);
    ctx.bezierCurveTo(b[1][0], b[1][1], b[2][0], b[2][1], b[3][0], b[3][1]);
    ctx.quadraticCurveTo(k[0] - u[0] * 4, k[1] - u[1] * 4, f[0][0], f[0][1]);
    ctx.fill();
  }
  function kafa(ctx, p, renk) {
    const c = p.bas, a = p.basAci, yz = p.yuz;
    ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(a);
    ctx.beginPath(); ctx.ellipse(0, 0, 5.6, 6.8, 0, 0, 7); ctx.fill();
    // ense ve kısa saç (top gibi kıvırcık değil): başın arkasında hafif dolgunluk
    ctx.beginPath(); ctx.ellipse(-1.6 * Math.sign(yz || 1), -1.4, 5.2, 5.6, 0, 0, 7); ctx.fill();
    if (Math.abs(yz) > .25) {                         // burun ve çene: bakış yönü okunur
      const s = yz;
      ctx.beginPath(); ctx.moveTo(4.8 * s, -2.2); ctx.lineTo(7.3 * s, 1.0); ctx.lineTo(4.9 * s, 1.8); ctx.closePath(); ctx.fill();
      ctx.beginPath(); ctx.ellipse(2.6 * s, 4.6, 3.2, 2.4, 0, 0, 7); ctx.fill();
    }
    ctx.restore();
  }
  // insan(ctx, p, {renk, uzakRenk, alfa, etek, kolOnce}) ; çağıran yerlestir() dönüşümünü kurar
  function insan(ctx, p, o = {}) {
    const renk = o.renk || R.siluet, uzak = o.uzakRenk || o.renk || '#05070f';
    ctx.save(); if (o.alfa != null) ctx.globalAlpha *= o.alfa;
    ctx.strokeStyle = uzak; ctx.fillStyle = uzak;
    uzuv(ctx, [p.bacaklar[0].kalca, p.bacaklar[0].diz, p.bacaklar[0].bilek], 7.2, 5.4); ayak(ctx, p.bacaklar[0]);
    if (!o.kolGizle0) { uzuv(ctx, p.kollar[0], 4.8, 3.9); ctx.beginPath(); ctx.arc(p.kollar[0][2][0], p.kollar[0][2][1], 2.5, 0, 7); ctx.fill(); }
    ctx.strokeStyle = renk; ctx.fillStyle = renk;
    if (o.etek) {                                     // diz altına inen chiton: dizlerle açılıp kapanır
      const k = p.kalca, d0 = p.bacaklar[0].diz, d1 = p.bacaklar[1].diz, a = d0[0] < d1[0] ? d0 : d1, b = d0[0] < d1[0] ? d1 : d0;
      ctx.beginPath(); ctx.moveTo(k[0] - 6, k[1] - 10); ctx.lineTo(k[0] + 6, k[1] - 10);
      ctx.quadraticCurveTo(b[0] + 7, (k[1] + b[1]) / 2, b[0] + 5.5, b[1] + 6); ctx.lineTo(a[0] - 5.5, a[1] + 6);
      ctx.quadraticCurveTo(a[0] - 7, (k[1] + a[1]) / 2, k[0] - 6, k[1] - 10); ctx.fill();
    }
    govde(ctx, p);
    ctx.lineCap = 'round'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(p.omuz[0], p.omuz[1]); ctx.lineTo(p.bas[0], p.bas[1]); ctx.stroke();
    kafa(ctx, p, renk);
    uzuv(ctx, [p.bacaklar[1].kalca, p.bacaklar[1].diz, p.bacaklar[1].bilek], 7.6, 5.6); ayak(ctx, p.bacaklar[1]);
    if (o.onceYakinKol) o.onceYakinKol(ctx);
    uzuv(ctx, p.kollar[1], 5.0, 4.1); ctx.beginPath(); ctx.arc(p.kollar[1][2][0], p.kollar[1][2][1], 2.6, 0, 7); ctx.fill();
    ctx.restore();
  }
  // figür uzayından sahneye
  function yerlestir(ctx, x, zeminY, yon = 1, olcek = 1) { ctx.translate(x, zeminY); ctx.scale(yon * olcek, olcek); ctx.translate(-40, -120); }

  // ---------------------------------------------------------------- ateş
  // guc: alev boyu (0..1), koz: köz parıltısı (0..1); x,y: ateşin dibi; s: ölçek (px)
  function ates(ctx, x, y, s, t, guc, koz = 1, kivilcim = 1) {
    // ışık halkası zemine
    const isik = Math.max(guc, koz * .35);
    if (isik > 0.001) {
      const g = ctx.createRadialGradient(x, y - s * .3, 0, x, y - s * .3, s * 9);
      g.addColorStop(0, `rgba(255,150,64,${.30 * isik})`); g.addColorStop(.3, `rgba(255,120,50,${.10 * isik})`); g.addColorStop(1, 'rgba(255,120,50,0)');
      ctx.fillStyle = g; ctx.fillRect(x - s * 9, y - s * 9, s * 18, s * 18);
    }
    // odunlar (çadır biçiminde; çapraz iki çubuk = haç okunmasın diye üç kısa kütük, eğik)
    ctx.save(); ctx.lineCap = 'round';
    const od = [[-1.1, .15, .5, -.35], [1.1, .12, -.45, -.38], [-.2, .2, .9, .05]];
    for (const [x0, y0, x1, y1] of od) {
      ctx.strokeStyle = '#0b0705'; ctx.lineWidth = s * .16; ctx.beginPath(); ctx.moveTo(x + x0 * s, y + y0 * s); ctx.lineTo(x + x1 * s, y + y1 * s); ctx.stroke();
    }
    // köz yatağı
    if (koz > 0.001) {
      for (let i = 0; i < 16; i++) {
        const px = x + (hash(i * 3.1) - .5) * s * 1.9, py = y + (hash(i * 7.7) - .3) * s * .22, r = s * (.06 + .07 * hash(i * 1.9));
        const fl = .55 + .45 * nz(t * (.4 + hash(i) * .5) + i * 3, 4);
        ctx.fillStyle = `rgba(255,${Math.round(90 + 70 * fl)},40,${koz * fl * .9})`; ctx.beginPath(); ctx.ellipse(px, py, r * 1.4, r * .8, 0, 0, 7); ctx.fill();
      }
      const kg = ctx.createRadialGradient(x, y, 0, x, y, s * 1.3);
      kg.addColorStop(0, `rgba(255,120,40,${.45 * koz})`); kg.addColorStop(1, 'rgba(255,90,30,0)');
      ctx.fillStyle = kg; ctx.beginPath(); ctx.ellipse(x, y, s * 1.3, s * .5, 0, 0, 7); ctx.fill();
    }
    // alevler (katmanlı dil; yavaş titreme)
    if (guc > 0.005) {
      ctx.globalCompositeOperation = 'lighter';
      for (let i = 0; i < 7; i++) {
        const ox = (i - 3) * s * .2 * (1 + .1 * Math.sin(i)), hh = s * guc * (1.9 - Math.abs(i - 3) * .32) * (.75 + .35 * nz(t * 1.1 + i * 5.3, 2));
        const sw = (nz(t * .7 + i * 2.1, 9) - .5) * s * .5 * guc, w = s * (.32 - Math.abs(i - 3) * .03);
        const g = ctx.createLinearGradient(0, y, 0, y - hh);
        g.addColorStop(0, `rgba(255,214,140,${.55})`); g.addColorStop(.4, `rgba(255,150,60,${.45})`); g.addColorStop(1, 'rgba(220,70,20,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x + ox - w, y);
        ctx.bezierCurveTo(x + ox - w * 1.1, y - hh * .45, x + ox + sw - w * .3, y - hh * .7, x + ox + sw, y - hh);
        ctx.bezierCurveTo(x + ox + sw + w * .3, y - hh * .7, x + ox + w * 1.1, y - hh * .45, x + ox + w, y);
        ctx.closePath(); ctx.fill();
      }
      ctx.globalCompositeOperation = 'source-over';
    }
    // kıvılcımlar: doğum zamanı tohumlu, t'nin saf fonksiyonu
    if (kivilcim > 0) {
      for (let k = Math.floor((t - 4) / .9); k <= Math.floor(t / .9); k++) {
        if (k < 0) continue; const b = k * .9 + hash(k) * .6, a = t - b; if (a < 0 || a > 3.6) continue;
        const px = x + (hash(k * 2.3) - .5) * s * .8 + Math.sin(a * 1.3 + k) * s * .25, py = y - s * .8 - a * s * .55 * (.7 + hash(k * 5.1) * .6);
        const al = (1 - a / 3.6) * kivilcim * (.5 + .5 * hash(k * 9.7));
        ctx.fillStyle = `rgba(255,190,110,${al})`; ctx.beginPath(); ctx.arc(px, py, s * .035, 0, 7); ctx.fill();
      }
    }
    ctx.restore();
  }

  kok.GECE = { W, H, R, clamp, ease, ramp, lerp, lerpP, hash, nz, rng, kipir, gok, ay, yamac, yamacY, kayaYol, kaya, dn, up, poz, yuruPoz, karistir, yereBas, insan, yerlestir, ates, uzuv };
})(typeof window !== 'undefined' ? window : globalThis);
