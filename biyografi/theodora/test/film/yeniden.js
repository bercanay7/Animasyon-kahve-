// Yeniden kurgu (16 Aralık; YENIDEN_KURGU.md, tools/yeniden_diz.py): yeni sıradaki T anı, kilitli filmin τ(T) anı olarak çizilir.
// Kilitli filmin bütün verisi zaman/eski/ altında (timeline, planlar, film); planlar, kamera ve sözcüğe bağlı eylemler değişmez.
// ?eski=1: kilitli film (eşleme yok). Geçiş kuralı: yeni kesmede eski planın geçişi, yeni sıradaki önceki bloğun son karesinden yapılır;
// blok sonunu aşan eski geçiş (sonraki plan yeni sırada gelmiyorsa) yapılmaz, önceki plan sürer.
'use strict';
(() => {
  const ESKI = typeof location !== 'undefined' && new URLSearchParams(location.search).has('eski');
  if (ESKI || !window.WARP) return;
  const P = window.WARP;
  // blok: eski zamanda sürekli ardışık parçalar. c/d: bloğun eski başı/sonu; prev: önceki bloğun eski son anı; next: sonraki bloğun eski başı
  const B = []; let b0 = 0;
  for (let k = 0; k <= P.length; k++) if (k === P.length || (k > 0 && Math.abs(P[k][2] - P[k - 1][3]) > .01)) {
    const blk = { k0: b0, k1: k - 1, c: P[b0][2], d: P[k - 1][3] }; for (let j = b0; j < k; j++) B[j] = blk; b0 = k; }
  const bloklar = [...new Set(B)];
  bloklar.forEach((b, i) => { b.prev = i ? bloklar[i - 1].d - .001 : null; b.next = i + 1 < bloklar.length ? bloklar[i + 1].c + .001 : null; });
  const parca = T => { let lo = 0, hi = P.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (P[m][0] <= T) lo = m; else hi = m - 1; } return lo; };
  const tau = (T, k) => { const p = P[k]; return p[2] + (T - p[0]) * (p[3] - p[2]) / Math.max(1e-6, p[1] - p[0]); };
  window.WARP_TAU = T => tau(T, parca(T));
  // geçiş kuralı (cekim.js filmCiz'in yerine; aynı çizim, blok sınırında önceki/sonraki plan yeni sıradan)
  filmCiz = function (ctx, t) {
    const W_ = window.WARP_AN, i = shotAt(t), sh = SHOTS[i], tr = sh.tr;
    // cümle sonrası boşlukta (ya da bitişte) eski filmin bir sonraki planı erken başlıyorsa ve o plan yeni sırada hemen gelmiyorsa: boşluğun başındaki plan sürer
    if (W_ && W_.p && / (boşluk|son)$/.test(W_.p[4])) { const j = shotAt(W_.p[2] + 1e-3); if (i !== j && (W_.next == null || shotAt(W_.next) !== i)) { planCiz(ctx, j, t); if (RESSAM.son) RESSAM.son(ctx, t, SHOTS[j]); window.WARP_ETKIN = j; return; } }
    let once = i - 1, onceT = t, gecis = tr && tr.type !== 'cut' && i > 0 && t < sh.at + tr.dur;
    if (gecis && W_) {
      if (sh.at < W_.c - 1e-3) { if (W_.prev == null) gecis = false; else { onceT = W_.prev; once = shotAt(onceT); } }
      else if (W_.next != null && sh.at + tr.dur > W_.d - .05 && shotAt(W_.next) !== i) { planCiz(ctx, i - 1, t); if (RESSAM.son) RESSAM.son(ctx, t, SHOTS[i - 1]); window.WARP_ETKIN = i - 1; return; }
    }
    if (gecis) {
      const p = clamp((t - sh.at) / tr.dur);
      tampx.setTransform(1, 0, 0, 1, 0, 0); tampx.clearRect(0, 0, DW, DH);
      planCiz(tampx, once, onceT); planCiz(ctx, i, t);
      if (RESSAM.gecis && RESSAM.gecis[tr.type]) RESSAM.gecis[tr.type](ctx, tamp, p, tr, t);
      else { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1 - E.io2(p); ctx.drawImage(tamp, 0, 0); ctx.restore(); }
    } else planCiz(ctx, i, t);
    if (RESSAM.son) RESSAM.son(ctx, t, sh);
  };
  // üst katman (ekran yazıları) çizimde kullanılan planınkini izler: blok sınırında başka plan sürdürüldüyse o planın yazısı
  ustCiz = function (ctx, t) { const i = window.WARP_ETKIN ?? shotAt(t), sh = SHOTS[i]; window.WARP_ETKIN = null; if (!sh || !sh.ust) return; const st = shotState(i, t); ctx.save(); baseT(ctx); sh.ust(ctx, st); ctx.restore(); };
  // ekran etiketi (yeni zaman): ad Bebas (trBuyuk: yabancı ad noktasız I), altında unvan italik; alt bandın üstünde (y < 880)
  function etiketCiz(ctx, T) {
    for (const e of (window.WARP_ETIKET || [])) {
      if (T < e.t0 || T > e.t1) continue;
      const a = clamp((T - e.t0) / .25) * clamp((e.t1 - T) / .3);
      ctx.save(); baseT(ctx);
      if (e.tip === 'damga') { E_damga(ctx, e.metin, e.x, e.y, T, e.t0, e.t1); ctx.restore(); continue; }
      etiket(ctx, e.metin, e.x, e.y, a, { px: 64, align: e.align, golge: 'rgba(0,0,0,.9)' });
      if (e.alt) etiket(ctx, e.alt, e.x + (e.align === 'left' ? 2 : 0), e.y + 56, a, { font: 'italic 700 44px "Cormorant Garamond"', px: 44, ls: 1, align: e.align, golge: 'rgba(0,0,0,.95)', zemin: 'rgba(24,17,11,.55)', renk: '#f6eedc' });   /* Neon: telefonda silik; koyu zemin */
      ctx.restore(); }
  }
  window.WARP_KUR = () => {
    const asil = window.renderAt, asilL = window.shotList;
    window.renderAt = T => { const k = parca(T), t = tau(T, k); window.WARP_AN = { ...B[k], p: P[k] }; window.WARP_AD = P[k][4]; const cv = asil(t); window.WARP_AN = null; window.WARP_AD = null; etiketCiz(cv.getContext('2d'), T); return cv; };
    window.renderFrame = window.renderAt;
    window.DUR = window.WARP_DUR;
    // ölçüm araçları yeni zamanı görür: her eski plan, düştüğü her blokta ayrı bir plan olarak (eylemler de eşlenerek)
    window.shotList = () => { const L = asilL(), out = [];
      for (const b of bloklar) { const n0 = P[b.k0][0], n1 = P[b.k1][1];
        const ters = t => { for (let k = b.k0; k <= b.k1; k++) { const p = P[k]; if (t >= p[2] - 1e-6 && t <= p[3] + 1e-6) return p[0] + (t - p[2]) * (p[1] - p[0]) / Math.max(1e-6, p[3] - p[2]); } return null; };
        for (const s of L) { const a = Math.max(s.at, b.c), e = Math.min(s.end, b.d); if (e - a < .05) continue;
          const na = ters(a), ne = ters(e); if (na == null || ne == null) continue;
          const kopya = out.some(x => x.id === s.id);
          out.push({ ...s, id: kopya ? s.id + '~' + out.filter(x => x.id.split('~')[0] === s.id).length : s.id, at: +na.toFixed(3), end: +ne.toFixed(3),
            eylem: s.eylem.filter(x => x.t >= a && x.t < e).map(x => ({ ...x, t: +ters(x.t).toFixed(3) })) }); } }
      return out.sort((x, y) => x.at - y.at); };
  };
})();
