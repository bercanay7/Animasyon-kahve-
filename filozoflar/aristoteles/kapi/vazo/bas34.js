// Aristoteles kapısı: ¾ baş (kırmızı figür ve beyaz zemin). Motor yalnız profil çiziyor (Sokrates K3 açık sorun 1).
// Lysippos tipi büstün yüzü: kısa düzgün sakal, kısa saç (kel değil; alında öne taranmış kısa tutamlar, şakaklar hafif açık),
// düz burun, ince dudak, derin göz, alında iki çizgi. Göz küçük, bebek sıcak koyu kahve (bembeyaz göz akı yok).
// Birim: motorun baş birimi (köken boyun ucu, y aşağı, yüz +x yönüne ¾ döner; tepe y ≈ −14, çene y ≈ +2).
// head34(G, o): G motorun çizim nesnesi (part/paint/at) ya da painter(ctx) ile kurulan bağımsız eşdeğeri.
//   o.pal: { skin, line, hair, hairLine, eye }, o.blink 0..1, o.mouthFlat (her zaman düz ağız; ölüm/hasta sahnesi kuralı), o.talk 0..1, o.lw çizgi çarpanı
'use strict';
const H34 = {
  face: [[2.2, 1.6], [4.4, .6], [5.8, -1.6], [6.35, -4.4], [6.35, -7.4], [5.7, -10.3], [3.9, -12.6], [1.0, -13.7], [-2.2, -13.4], [-4.8, -11.8], [-6.1, -9.0], [-6.4, -6.0], [-5.8, -3.2], [-4.5, -1.1], [-2.3, .8], [.1, 1.6]],
  hair: [[-5.0, -4.3], [-6.7, -6.4], [-6.75, -9.8], [-5.0, -12.5], [-2.0, -14.2], [1.3, -14.4], [4.1, -13.2], [5.8, -11.2], [6.3, -9.5],
    [5.5, -10.2], [4.5, -10.6], [3.4, -10.4], [2.4, -10.9], [1.2, -10.7], [.1, -11.0], [-1.2, -10.4], [-2.3, -9.6], [-3.0, -8.4], [-3.5, -7.2], [-3.4, -5.6], [-4.1, -4.6]],
  beard: [[-3.5, -5.9], [-4.0, -3.4], [-3.3, -.8], [-1.3, 1.3], [1.6, 2.4], [3.8, 1.8], [5.3, .1], [6.0, -1.9], [6.25, -3.5],
    [5.4, -3.0], [4.6, -2.2], [3.9, -1.4], [2.5, -1.05], [1.0, -1.25], [-.1, -2.1], [-1.4, -3.5], [-2.4, -4.9]],
  mous: [[-.4, -2.35], [.8, -3.25], [2.1, -3.55], [3.4, -3.4], [4.6, -2.6], [3.5, -2.95], [2.2, -3.05], [.9, -2.9]],
  ear: [[-4.3, -7.6], [-5.5, -7.9], [-6.1, -6.6], [-5.9, -5.0], [-5.0, -4.3], [-4.4, -4.9]],
  neck: [[-2.7, -1.2], [2.9, -1.2], [3.4, 6.0], [-3.2, 6.0]],
};
function head34(G, o = {}) {
  const P = o.pal, k = o.lw || 1, bl = clamp(1 - (o.blink || 0));
  const ln = (path, w) => G.paint(path, P.line, w * k, false);
  const sp = (pts, cl = true, t = .9) => c => spline(c, pts, cl, t);
  if (o.neck) G.part(sp(H34.neck, true, .6), { fill: P.skin, cut: false, outline: o.outline ? P.line : null, olW: .35 * k });
  // kulak (yakın yanda) yüzün arkasında
  G.part(sp(H34.ear), { fill: P.skin, cut: false, outline: o.outline ? P.line : null, olW: .3 * k });
  G.part(sp(H34.face), { fill: P.skin, cut: false, outline: o.outline ? P.line : null, olW: .4 * k });
  ln(c => { c.moveTo(-4.7, -7.0); c.quadraticCurveTo(-5.4, -6.2, -4.9, -5.3); }, .22);
  // saç: koyu sır kütle, kenarında ince ayrılmış zemin çizgisi; alında öne taranmış kısa tutamlar (açık kır çizgiler)
  // (saçın çevresine ayrılmış açık çizgi çekilmez: başın çevresinde açık halka hale okunabilir)
  G.part(sp(H34.hair), { fill: P.hair, cut: false });
  for (let i = 0; i < 9; i++) { const u = i / 8, x0 = lerp(-5.4, 4.6, u), y0 = lerp(-8.0, -11.6, Math.sin(u * PI * .5)) - Math.sin(u * PI) * 2.2;
    G.paint(c => { c.moveTo(x0 - 1.6, y0 - 1.6); c.quadraticCurveTo(x0 - .2, y0 - 1.1, x0 + .6, y0 + .3); }, P.hairLine, .2 * k, false); }
  for (let i = 0; i < 2; i++) { const x = lerp(-4.4, -3.0, i); G.paint(c => { c.moveTo(x - .4, -12.0 + i * .3); c.quadraticCurveTo(x - 1.1, -9.6, x - .8, -7.4 + i * .4); }, P.hairLine, .16 * k, false); }
  // sakal: kısa, düzgün; çene hattını izler, ağzın çevresini açık bırakır (o.young: sakalsız genç; bıyık, alın ve yaş çizgileri yok)
  if (!o.young) {
  G.paint(sp(H34.beard), P.skin, .5 * k, false);
  G.part(sp(H34.beard), { fill: P.hair, cut: false });
  for (let i = 0; i < 8; i++) { const u = i / 7, a = lerp(PI * .95, PI * .08, u), cx = 1.0, cy = -2.4, x0 = cx + Math.cos(a) * 3.7 * 1.15, y0 = cy + Math.sin(a) * 2.4 + .8 * Math.sin(u * PI);
    G.paint(c => { c.moveTo(x0, y0 - .5); c.quadraticCurveTo(x0 + .25, y0 + .3, x0 - .05, y0 + 1.0); }, P.hairLine, .16 * k, false); } // kır teller sakalın içinde kalır
  G.part(sp(H34.mous), { fill: P.hair, cut: false });
  }
  // ağız: ince dudak, düz (köşe kalkmaz)
  const mo = (o.talk || 0) * .45;
  ln(c => { c.moveTo(.5, -2.35); c.quadraticCurveTo(2.2, -2.45 - mo * .2, 3.9, -2.45); }, .3);
  if (mo > .02) G.paint(c => { c.moveTo(1.0, -2.35); c.quadraticCurveTo(2.2, -2.3 + mo, 3.5, -2.4); c.quadraticCurveTo(2.2, -2.45, 1.0, -2.35); }, P.line, 0, true);
  ln(c => { c.moveTo(1.6, -1.7); c.quadraticCurveTo(2.3, -1.55, 3.0, -1.7); }, .18); // alt dudak gölgesi (ince)
  // burun: düz; köprü çizgisi uzak yanağa doğru, uç ve kanat
  ln(c => { c.moveTo(2.7, -8.3); c.quadraticCurveTo(3.3, -6.6, 4.15, -5.0); c.quadraticCurveTo(4.65, -4.45, 4.25, -4.05); c.quadraticCurveTo(3.7, -3.75, 3.2, -4.0); }, .3);
  ln(c => { c.moveTo(2.95, -4.05); c.quadraticCurveTo(2.35, -4.2, 2.45, -4.75); }, .26);
  // gözler: yakın göz iri, uzak göz dar (kısalma); kapak, küçük sıcak bebek
  const eye = (cx, cy, w, h, pr) => {
    ln(c => { c.moveTo(cx - w, cy); c.quadraticCurveTo(cx, cy - h * bl, cx + w, cy - .1); }, .3);
    ln(c => { c.moveTo(cx - w * .9, cy + .05); c.quadraticCurveTo(cx, cy + h * .55 * bl, cx + w * .95, cy - .05); }, .2);
    if (bl > .35) G.paint(c => c.arc(cx + w * .18, cy - .08, pr, 0, TAU), P.eye);
  };
  eye(.15, -6.95, 1.25, .78, .36);
  eye(4.45, -7.05, .82, .6, .3);
  // kaşlar (hafif çatık: düşünceli), derin göz çukuru, alında iki çizgi, göz altı
  ln(c => { c.moveTo(-1.6, -8.25); c.quadraticCurveTo(.1, -9.05, 1.95, -8.55); }, .34);
  ln(c => { c.moveTo(3.35, -8.6); c.quadraticCurveTo(4.5, -9.0, 5.7, -8.45); }, .3);
  if (!o.young) {
  ln(c => { c.moveTo(-.6, -10.0); c.quadraticCurveTo(1.8, -10.45, 4.2, -10.05); }, .16);
  ln(c => { c.moveTo(.2, -9.55); c.quadraticCurveTo(1.9, -9.85, 3.6, -9.6); }, .14);
  ln(c => { c.moveTo(-.9, -6.05); c.quadraticCurveTo(.2, -5.75, 1.3, -6.0); }, .14);
  ln(c => { c.moveTo(1.9, -4.6); c.quadraticCurveTo(1.0, -3.9, .5, -3.0); }, .16); // yanak-burun kıvrımı (yaş)
  }
}
// bağımsız çizim nesnesi (motorun G'si yerine): part dolgu + isteğe bağlı dış hat, paint dolgu ya da çizgi
function painter(ctx) {
  return {
    g: ctx,
    part(path, o = {}) { ctx.fillStyle = o.fill; ctx.beginPath(); path(ctx); ctx.fill(); if (o.outline) { ctx.strokeStyle = o.outline; ctx.lineWidth = o.olW || .35; ctx.beginPath(); path(ctx); ctx.stroke(); } },
    paint(path, col, w = 0, fill = true) { ctx.beginPath(); path(ctx); if (fill) { ctx.fillStyle = col; ctx.fill(); } else { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); } },
    at(pos, ang, fn) { ctx.save(); ctx.translate(pos[0], pos[1]); ctx.rotate(ang); fn(); ctx.restore(); },
  };
}
