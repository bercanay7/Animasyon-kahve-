// Ortak çizim ilkelleri (Seneca; filozoflar/sokrates/lib/ilkel.js'in fresk sürümü). ORTAK DOSYA: yalnız başkan değiştirir.
// Bağımlılık: lib/fresk/* (core, style, anim, figure, dipinto, walk, env, world). Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
// Koordinatlar mantıksal 1920×1080 (sahne/dünya); cihaz tuvali DW×DH (RS ölçeği: ?rs=0.5 animatik, ?rs=2 4K).
// Fresk dünyasına özgü her şey (palet, duvar, kişiler, kapı sahneleri) lib/sen.js'te, tek SEN nesnesinde.
// Sokrates'teki vazo ilkelleri (su, nergis, vazo ağacı) burada YOK: Seneca'nın dünyası fresk.
'use strict';
const CW = DW, CH = DH; // çıktı tuvali (cihaz pikseli)

// ---- kamera ----
// camAt: sahne noktası (fx, fy) ekranda (sx, sy)'ye, z yakınlaşmayla. Çağırmadan önce baseT(ctx).
function camAt(ctx, fx, fy, z = 1, sx = W / 2, sy = H / 2) { ctx.translate(sx, sy); ctx.scale(z, z); ctx.translate(-fx, -fy); }
// iki kamera durumu arasında yumuşak geçiş: c = [fx, fy, z]
function camMix(a, b, u, e = E.io2) { const k = e(clamp(u)); return [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)]; }
// varsayılan yavaş hareket (donuk plan yok): st.p (0..1) boyunca z0 → z1, merkez sabit
function slowZoom(ctx, st, fx = W / 2, fy = H / 2, z0 = 1, z1 = 1.05) { camAt(ctx, fx, fy, lerp(z0, z1, E.sine(clamp(st.p)))); }

// ---- ara katmanlar (çıktı tuvali boyunda; her çağrıda temizlenir) ----
const LY = {};
function layer(n) {
  if (!LY[n]) LY[n] = makeCanvas(CW, CH);
  const x = LY[n].getContext('2d');
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.filter = 'none';
  x.clearRect(0, 0, CW, CH);
  return x;
}

// ---- figür eklemleri ----
function jointPt(ctx, M, q) { const sp = M.transformPoint(new DOMPoint(q[0], q[1])); const r = ctx.getTransform().inverse().transformPoint(sp); return [r.x, r.y]; }
// figür eklemleri (çizmeden): {J, M}
function joints(ctx, f) { let J = null, M = null; figure(ctx, { ...f, alpha: 0, jointsOnly: true, onJoints: (j, m) => { J = j; M = m; } }); return { J, M }; }
// baş yerelinde bir nokta (hs: lk.headS baş ölçeği)
function headPt(ctx, J, M, q, hs = 1) { return jointPt(ctx, M, add(J.neckT, rot(scl(q, hs), J.headA))); }
const EYE_Q = [3.7, -6.75]; // baş yerelinde göz noktası (headPt ile)
// figürü boyun noktası target'a gelecek biçimde taşır (IK hedefleri de kayar)
function placeNeck(ctx, f, target) {
  const { J, M } = joints(ctx, f); const q = jointPt(ctx, M, J.neckT), dx = target[0] - q[0], dy = target[1] - q[1];
  const ik = f.ik ? Object.fromEntries(Object.entries(f.ik).map(([k, v]) => [k, [v[0] + dx, v[1] + dy, ...v.slice(2)]])) : f.ik;
  return { ...f, x: f.x + dx, y: f.y + dy, ik };
}
// figür ayrı katmanda: tint (gölge/soğuk ışık, yalnız figürün üstüne), light {x, y, r, c: 'rgba(..,A)', a}; a: katman saydamlığı
function shadedFigure(ctx, f, o = {}) {
  const T = ctx.getTransform(), lx = layer('fig');
  lx.setTransform(T); const J = figure(lx, f);
  lx.globalCompositeOperation = 'source-atop';
  if (o.tint) { lx.fillStyle = o.tint; lx.fillRect(-4000, -4000, 12000, 12000); }
  if (o.light && o.light.a > 0) { const L = o.light, g = lx.createRadialGradient(L.x, L.y, 0, L.x, L.y, L.r); g.addColorStop(0, L.c.replace('A', L.a.toFixed(3))); g.addColorStop(1, L.c.replace('A', '0')); lx.fillStyle = g; lx.fillRect(-4000, -4000, 12000, 12000); }
  lx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= o.a ?? 1; ctx.drawImage(LY.fig, 0, 0); ctx.restore();
  return J;
}

// ---- ışık ve hava ----
// buhar (BANYO): yavaş yükselen, yumuşak kenarlı açık bulutlar; belirlenimci. a: yoğunluk 0..1
function steam(ctx, t, x0, x1, y0, y1, a = .5, seed = 3) {
  const r = rng(seed), n = Math.round((x1 - x0) / 60);
  ctx.save();
  for (let i = 0; i < n; i++) {
    const sp = 10 + r() * 16, ph = r() * 100, cx = x0 + r() * (x1 - x0) + Math.sin(t * .3 + i) * 30, rise = ((t * sp + ph * 7) % (y1 - y0));
    const cy = y1 - rise, rr = 80 + r() * 140 + rise * .25, k = Math.sin(PI * rise / (y1 - y0));
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, rr); g.addColorStop(0, `rgba(240,234,222,${(a * .35 * k).toFixed(3)})`); g.addColorStop(1, 'rgba(240,234,222,0)');
    ctx.fillStyle = g; ctx.fillRect(cx - rr, cy - rr, rr * 2, rr * 2);
  }
  ctx.restore();
}
// ışık noktaları (toz): belirlenimci, t ile yavaş süzülür
function motesN(ctx, t, n, seed, cx, cy, rx, ry, a = .8, col = '255,226,170') {
  const r = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const x = cx + (r() * 2 - 1) * rx + Math.sin(t * .4 + i) * 8, y = cy + (r() * 2 - 1) * ry - ((t * (6 + r() * 10)) % (ry * 2)) * .3, s = 1.5 + r() * 2.5, k = .5 + .5 * Math.sin(t * 1.7 + i * 2.1);
    ctx.fillStyle = `rgba(${col},${(a * k).toFixed(3)})`; ctx.beginPath(); ctx.arc(x, y, s, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
