'use strict';
// Skylla ve girdap (Od. 12.85–100, 12.234–259). Skylla: oyuktan uzanan altı uzun boyun, her birinde bir baş; altı adamı kapar, yukarı çeker.
// Teknik: siyah figür + kil rezerve kenar. Boyunlar düzensiz uzunluk ve kavisle (yelpaze ya da simetrik çelenk değil); baş uçlarında nokta yok (Medusa okuması).
// Girdap: Kharybdis; figür değil, suyun kendisi: dönen eliptik halkalar, ortada koyu boğaz.
function _skNokta(p0, p1, p2, p3, u) { const v = 1 - u; return [v * v * v * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u * u * u * p3[0], v * v * v * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u * u * u * p3[1]]; }
// Tek boyun: kök → uç, uz 0..1 ne kadar uzandığı; uçta baş (çene açık: kap 0..1 kapanır), adam: kaptığı adamın silueti (kap > .6)
function skBoyun(c, kok, uc, kav, uz, t, o = {}) {
  const i = o.i || 0, sal = Math.sin(t * 2.2 + i * 1.7) * 22 * uz, p1 = [kok[0] + kav[0], kok[1] + kav[1] + sal], p2 = [uc[0] - kav[0] * .5 + sal, uc[1] - 160], N = 26, m = Math.max(2, Math.round(N * uz));
  const pts = []; for (let k = 0; k <= m; k++) pts.push(_skNokta(kok, p1, p2, uc, k / N));
  c.lineCap = 'round'; c.lineJoin = 'round';
  for (const [col, d] of [[o.kil || '#E2A870', 9], ['#0E0907', 0]]) for (let k = 0; k < pts.length - 1; k++) { const w = (o.w || 46) * (1 - .55 * k / N) + d; c.strokeStyle = col; c.lineWidth = w; c.beginPath(); c.moveTo(pts[k][0], pts[k][1]); c.lineTo(pts[k + 1][0], pts[k + 1][1]); c.stroke(); }
  c.strokeStyle = '#C9703F'; c.lineWidth = 2.5; for (let k = 2; k < pts.length - 1; k += 2) { const a = Math.atan2(pts[k + 1][1] - pts[k][1], pts[k + 1][0] - pts[k][0]) + PI / 2, w = (o.w || 46) * (1 - .55 * k / N) * .32; c.beginPath(); c.moveTo(pts[k][0] - Math.cos(a) * w, pts[k][1] - Math.sin(a) * w); c.lineTo(pts[k][0] + Math.cos(a) * w, pts[k][1] + Math.sin(a) * w); c.stroke(); } // pul kazımaları
  const e = pts[pts.length - 1], q = pts[pts.length - 2], a = Math.atan2(e[1] - q[1], e[0] - q[0]), kap = o.kap ?? 0, ag = .55 * (1 - kap) + .12;
  c.save(); c.translate(e[0], e[1]); c.rotate(a); const hs = (o.w || 46) / 46;
  c.scale(hs, hs);
  for (const sg of [-1, 1]) { c.save(); c.rotate(sg * ag); c.beginPath(); c.moveTo(-18, 0); c.quadraticCurveTo(10, sg * 26, 64, sg * 6); c.lineTo(58, 0); c.closePath(); c.strokeStyle = o.kil || '#E2A870'; c.lineWidth = 5; c.stroke(); c.fillStyle = '#0E0907'; c.fill();
    c.strokeStyle = '#C9703F'; c.lineWidth = 2.2; c.beginPath(); for (let k = 0; k < 4; k++) { c.moveTo(18 + k * 10, sg * 2); c.lineTo(22 + k * 10, sg * -5); } c.stroke(); c.restore(); } // çene + diş kazımaları
  c.strokeStyle = '#C9703F'; c.lineWidth = 2.6; c.beginPath(); c.moveTo(2, -10); c.quadraticCurveTo(12, -17, 22, -10); c.stroke(); // göz: kısık kazıma (nokta yok)
  if (o.adam && kap > .6) { c.fillStyle = '#0E0907'; c.strokeStyle = o.kil || '#E2A870'; c.lineWidth = 3; c.save(); c.translate(40, 0); c.rotate(PI / 2 + Math.sin(t * 9 + i * 2) * .45); // kapılan adam çenede ENİNE durur ve çırpınır (uçtan dikey sarkan beden asılma okundu: Neon, 17 Aralık)
    c.beginPath(); c.ellipse(0, 6, 9, 20, 0, 0, TAU); c.fill(); c.stroke(); c.beginPath(); c.arc(0, -20, 8, 0, TAU); c.fill(); c.stroke();
    c.lineWidth = 6; c.strokeStyle = '#0E0907'; c.beginPath(); c.moveTo(-6, 22); c.lineTo(-14 + Math.sin(t * 7 + i) * 6, 46); c.moveTo(6, 22); c.lineTo(14 + Math.cos(t * 7 + i) * 6, 46); c.moveTo(-7, -4); c.lineTo(-22, 8 + Math.sin(t * 8 + i) * 8); c.moveTo(7, -4); c.lineTo(22, 4 + Math.cos(t * 8 + i) * 8); c.stroke(); c.restore(); }
  c.restore(); return e;
}
// dzSkylla(c, kok, hedefler, t, {uz, kap, cek}): kok [x, y] oyuk; hedefler: altı [x, y] (gemideki adamlar). uz: iniş 0..1, kap: kapma 0..1, cek: yukarı çekme 0..1
function dzSkylla(c, kok, hedefler, t, o = {}) {
  const uz = o.uz ?? 1, kap = o.kap ?? 0, cek = o.cek ?? 0;
  const KAV = [[520, -150], [150, 220], [640, 40], [40, 330], [420, 260], [330, -60]], GEC = [0, .12, .05, .2, .09, .16]; // kavisler birbirinden uzak: tek demet (dokunaç, el) okunmasın
  hedefler.forEach((h, i) => { const u = Math.max(0, Math.min(1, (uz - GEC[i]) / (1 - GEC[i]))), kk = [kok[0] + (i % 3 - 1) * 44, kok[1] + (i % 2) * 54 - 20];
    if (cek > .96) return;                                                     // oyuğun içine çekildi: görünmez (12.256–257)
    const uc = [h[0] + (kk[0] - h[0]) * cek, h[1] + (kk[1] - h[1]) * cek - Math.sin(cek * PI) * 60], kv = [KAV[i][0] * (1 - cek * .8), KAV[i][1] * (1 - cek * .8)];
    skBoyun(c, kk, uc, kv, u, t, { i, kap, adam: true, w: 62 - i * 3, kil: o.kil }); });
}
// dzGirdap(c, x, y, rx, ry, t): Kharybdis
function dzGirdap(c, x, y, rx, ry, t, o = {}) {
  c.save(); c.translate(x, y);
  c.fillStyle = o.dip || '#150906'; c.beginPath(); c.ellipse(0, 0, rx, ry, 0, 0, TAU); c.fill();
  c.lineCap = 'round'; for (let k = 0; k < 6; k++) { const u = k / 6, r = 1 - u * .82, a0 = t * (1.2 + u * 2.4) + k * 1.3; c.strokeStyle = k % 2 ? '#C9703F' : '#E2A870'; c.lineWidth = 7 - k * .7; c.globalAlpha = .9 - u * .3;
    c.beginPath(); c.ellipse(0, u * ry * .5, rx * r, ry * r, 0, a0, a0 + PI * 1.35); c.stroke(); }
  c.globalAlpha = 1; c.fillStyle = '#0E0907'; c.beginPath(); c.ellipse(0, ry * .42, rx * .16, ry * .14, 0, 0, TAU); c.fill(); // boğaz: dipteki kara kum (12.242–243)
  c.restore();
}
