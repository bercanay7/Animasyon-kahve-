// motor_baski.js: ADAY C "tek renk baskı + tek vurgu" ressamı. Motor: cernobil/lib/baski.js (BASKI: ton plakası 45° tram, çizgi plakası düz mürekkep,
// renk plakası 15° tram; kâğıt gölgelendiricisi). Dosya içe aktarılır, DEĞİŞTİRİLMEZ. Bu dosya yalnız ressam sözleşmesini BASKI plakalarına eşler.
// Ton: v (0 mürekkep .. 1 kâğıt) → ton plakası (tram); siluet → çizgi plakası; vurgu → renk plakası (ton .58: bakır-kehribar).
'use strict';
const BASKIR = (() => {
  let cam = { x: W / 2, y: H / 2, z: 1 }, p = 1, hazir = false;
  const VT = .5;   // renk plakasının tonu (0 yeşil .. .5 bakır .. 1 kırmızımsı kehribar)
  const tumu = fn => { fn(BASKI.k); fn(BASKI.l); fn(BASKI.c); };
  const R = {
    ad: 'baski',
    basla(st, c) { if (!hazir) { BASKI.init(); hazir = true; } cam = c; BASKI.begin({ per: 6.5, kay: [3, 2] }); R.kat(0, 1); },
    kat(k, pp = 1) { p = pp; tumu(g => { baseT(g); katDonusum(g, cam, p); }); },
    ton(P, v, a = 1) { const g = BASKI.k; g.save(); g.globalAlpha = a; g.fillStyle = BASKI.ton(1 - v); g.fill(P); g.restore(); if (a > .9) R._ort(P); },
    tonGrad(P, v0, v1, y0, y1) { const g = BASKI.k, gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, BASKI.ton(1 - v0)); gr.addColorStop(1, BASKI.ton(1 - v1)); g.fillStyle = gr; g.fill(P); },
    koyu(P) { for (const q of (P.l || [P])) { BASKI.l.fillStyle = '#000'; BASKI.l.fill(q); R._ort(q); } },
    vurgu(P, a = 1) { for (const q of (P.l || [P])) { BASKI.l.save(); BASKI.l.globalAlpha = a; BASKI.l.fillStyle = '#fff'; BASKI.l.fill(q); BASKI.l.restore(); BASKI.k.save(); BASKI.k.globalAlpha = a; BASKI.k.fillStyle = '#fff'; BASKI.k.fill(q); BASKI.k.restore(); }   // vurgu siyahın üstünde kalsın (çarpma boyası)
      const g = BASKI.c; g.save(); g.globalAlpha = a; g.fillStyle = BASKI.cay(1, VT); for (const q of (P.l || [P])) g.fill(q); g.restore(); },
    acik(P, w = 3) { for (const q of (P.l || [P])) { BASKI.k.fillStyle = '#fff'; BASKI.k.fill(q); BASKI.l.strokeStyle = '#000'; BASKI.l.lineWidth = w; BASKI.l.stroke(q); R._ort(q); } },
    cizgi(P, w = 3, v = 0, a = 1) { const g = v < .2 ? BASKI.l : BASKI.k; g.save(); g.globalAlpha = a; g.strokeStyle = v < .2 ? '#000' : BASKI.ton(1 - v); g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(P); g.restore(); },
    isik(x, y, r, a = .5) { const g = BASKI.k, gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(255,255,255,${a})`); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); },
    _ort(P) { BASKI.c.save(); BASKI.c.fillStyle = '#000'; BASKI.c.fill(P); BASKI.c.restore(); },   // önündeki nesne renk plakasını örter
    kisi(o) { const k = KISI.yap(o); if (k.arka && k.arka.l.length) R.vurgu(k.arka); R.koyu(k.koyu); if (k.acik.l.length) R.acik(k.acik, Math.max(2, k.boy * .005)); if (k.vurgu.l.length) R.vurgu(k.vurgu); return k; },
    yazi(s, x, y, px, v = 0, o = {}) { const g = o.vurgu ? BASKI.c : (v < .3 ? BASKI.l : BASKI.k); g.save(); g.font = o.font || `600 ${px}px "Cormorant Garamond"`; g.fillStyle = o.vurgu ? BASKI.cay(1, VT) : (v < .3 ? '#000' : BASKI.ton(1 - v)); g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
      if (o.rot) { g.translate(x, y); g.rotate(o.rot); g.fillText(s, 0, 0); } else g.fillText(s, x, y); g.restore(); },
    klip(xb) { tumu(g => { g.save(); baseT(g); g.beginPath(); g.rect(xb, -20, W - xb + 40, H + 40); g.clip(); katDonusum(g, cam, p); }); },
    klipBitir() { tumu(g => g.restore()); },
    bitir(ctx) { BASKI.compose(ctx); },
    son(ctx) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createRadialGradient(DW / 2, DH * .5, DH * .45, DW / 2, DH / 2, DW * .64); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(40,28,14,.22)'); ctx.fillStyle = g; ctx.fillRect(0, 0, DW, DH); ctx.restore(); },
    gecis: {
      // zaman sıçraması: matbaa merdanesi (çernobil'in geçişi): yeni kare soldan sağa basılır, sınırda mürekkep bandı
      zaman(ctx, eski, pp) { const e = E.io2(pp), xs = DW * e, bant = 22 * RS; const yeni = R._tamp || (R._tamp = makeCanvas(DW, DH)), yx = yeni.getContext('2d');
        yx.setTransform(1, 0, 0, 1, 0, 0); yx.clearRect(0, 0, DW, DH); yx.drawImage(ctx.canvas, 0, 0);
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(eski, 0, 0); ctx.drawImage(yeni, 0, 0, xs, DH, 0, 0, xs, DH);
        const g = ctx.createLinearGradient(xs - bant, 0, xs + bant * .4, 0); g.addColorStop(0, 'rgba(34,28,23,0)'); g.addColorStop(.7, 'rgba(34,28,23,.6)'); g.addColorStop(1, 'rgba(34,28,23,0)'); ctx.fillStyle = g; ctx.fillRect(xs - bant, 0, bant * 1.4, DH); ctx.restore(); },
    },
    pozT: t => Math.floor(t * 15 + 1e-6) / 15,
  };
  return R;
})();
