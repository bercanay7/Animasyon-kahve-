// cekim.js: biyografi görsel dil denemesinin çekim sistemi + kamera modülü + ressam (painter) sözleşmesi.
// Kaynak: lale-cilginligi/lib/film.js ve stanford/lib/film.js'teki S/Wd/A çapaları (kopya; ortak dosyalar değişmedi).
// Yenilik (eklenti kanıtı): (1) her plan kendi EYLEM listesini taşır (sözcüğe bağlı eylem anı + ölçüm bölgesi): senkron ve "eylemsiz en uzun süre"
// ölçümü araçlarla yapılır; (2) KAMERA modülü: anahtar kareli kamera + katman başına paralaks payı (2.5B); (3) RESSAM sözleşmesi: sahne bir kez
// yazılır, üç ayrı motor (kolaj / baskı / sessiz film) kendi boyasıyla basar. Böylece üslup karşılaştırması sahneden bağımsız olur.
'use strict';
// ── zaman çapaları (timeline.js: window.CUES, window.WORDS, window.DUR) ──
const S = id => (window.CUES && CUES[id] ? CUES[id].s : 0);
const Se = id => (window.CUES && CUES[id] ? CUES[id].e : 0);
function Wd(id, w, n = 0, end = false) {
  const nw = w.toLocaleLowerCase('tr').replace(/â/g, 'a').replace(/î/g, 'i').replace(/û/g, 'u').replace(/[^\wçğıöşü]/g, '');
  // önce tam eşleşme ("E." → 'e', 'elina'ya takılmasın), yoksa önek
  for (const tam of [true, false]) { let k = 0; for (const x of (window.WORDS || [])) if (x.id === id && (tam ? x.w === nw : x.w.startsWith(nw))) { if (k++ === n) return end ? x.e : x.s; } }
  console.log('kelime yok: ' + id + '@' + w); return S(id);
}
// 'B06' | 'B06@kelime' | 'B06@kelime#1' | ... '+0.3' | sayı
function A(at) {
  if (typeof at === 'number') return at;
  const m = String(at).match(/^([A-Z]\d+[a-z]?)(?:@([^#+-]+)(?:#(\d+))?)?([+-][\d.]+)?$/);
  if (!m) { console.log('çapa bozuk: ' + at); return 0; }
  return (m[2] ? Wd(m[1], m[2], +(m[3] || 0)) : S(m[1])) + (m[4] ? +m[4] : 0);
}
// ── planlar ──
// plan(id, at, olcek, ciz(R, st), { tr: {type:'cut'|'cozul'|'zaman', dur}, eylem: [{at, ad, roi:[x,y,w,h]}], kam: [[at, {x,y,z,r}], ...] })
// olcek: 'genis' | 'orta' | 'yakin' | 'ayrinti' | 'levha' (ardışık iki plan aynı ölçekte olmaz)
const SHOTS = []; let SORTED = false;
function plan(id, at, olcek, ciz, o = {}) {
  const tr = o.tr || { type: 'cut' };
  let t0 = A(at); if (tr.type !== 'cut' && tr.end) t0 -= tr.dur;
  SHOTS.push({ id, at: t0, olcek, ciz, tr, eylem: (o.eylem || []).map(e => ({ ...e, t: A(e.at) })), kam: o.kam, ust: o.ust });
  SORTED = false;
}
function hazirla() { if (!SORTED) { SHOTS.sort((a, b) => a.at - b.at); SORTED = true; } }
function shotAt(t) { hazirla(); let i = 0; for (let k = 0; k < SHOTS.length; k++) if (SHOTS[k].at <= t) i = k; return i; }
function shotState(i, t) { const sh = SHOTS[i], end = SHOTS[i + 1] ? SHOTS[i + 1].at : (window.DUR || sh.at + 10); return { id: sh.id, t, at: sh.at, lt: t - sh.at, d: end - sh.at, p: clamp((t - sh.at) / Math.max(.01, end - sh.at)), end, sh }; }
// eylem zamanı (plan içinden): E(st, 'ad') → mutlak sn
const E_ = (st, ad) => { const e = st.sh.eylem.find(x => x.ad === ad); return e ? e.t : st.at; };
// eylem ilerlemesi: dur sn içinde 0→1; kolay(ease) varsayılan: hızlı başlayan (eylem anı kelimeyle görünür başlar; io3 yavaş başlar, gecikmiş görünür)
const EY = (st, ad, dur = .5, e = E.out3) => e(clamp((st.t - E_(st, ad)) / dur));
// ── KAMERA modülü ──
// kam: [[at, {x, y, z, r}], ...] anahtar kareleri (at: çapa ya da plan içi sn 'lt:1.2'); aralarda io3; yoksa varsayılan yavaş yaklaşma (z 1 → 1.05)
const OLCUM = typeof location !== 'undefined' && new URLSearchParams(location.search).has('olcum');   // ölçüm kipi: gren/titreme yok, kamera sabitlenebilir
function kamera(st) {
  if (window.KAM_SABIT) return window.KAM_SABIT;
  const sh = st.sh;
  if (!sh.kam) return { x: W / 2, y: H / 2, z: 1 + .05 * E.sine(st.p), r: 0 };
  // anahtar kare: [at, {x,y,z,r}, eğri?] (Tur 4: eğri verilebilir; varsayılan io3 yavaş başlar, eylem olan kamera hareketinde out3 verilir)
  const ks = sh.kam.map(([at, v, e]) => [typeof at === 'string' && at.startsWith('lt:') ? sh.at + +at.slice(3) : A(at), { x: W / 2, y: H / 2, z: 1, r: 0, ...v }, e]);
  return kf(st.t, ks);
}
// katman dönüşümü: paralaks payı p (0 = ekrana sabit, 1 = kamerayla tam). Uzak zemin p ≈ .3, figür 1, ön plan 1.3.
function katDonusum(g, cam, p = 1, ox = 0) {
  const zk = 1 + (cam.z - 1) * p, xk = W / 2 + (cam.x - W / 2) * p, yk = H / 2 + (cam.y - H / 2) * p;
  g.translate(W / 2 + ox, H / 2); if (cam.r) g.rotate(cam.r * p); g.scale(zk, zk); g.translate(-xk, -yk);
}
// ── yol yardımcıları ──
const YOL = {
  P: fn => { const P = new Path2D(); fn(P); return P; },
  poly: (pts, closed = true) => { const P = new Path2D(); P.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) P.lineTo(p[0], p[1]); if (closed) P.closePath(); return P; },
  sp: (pts, closed = true, k = 1) => { const P = new Path2D(); spline(P, pts, closed, k); return P; },
  rect: (x, y, w, h) => { const P = new Path2D(); P.rect(x, y, w, h); return P; },
  ell: (x, y, rx, ry, a = 0) => { const P = new Path2D(); P.ellipse(x, y, rx, ry, a, 0, TAU); return P; },
};
// ── çizim: plan → ressam. Motor bir RESSAM nesnesi verir: R.basla(st, cam), R.kat(k, p), R.ton/koyu/vurgu/acik/cizgi/kisi, R.bitir(ctx)
let RESSAM = null;
function planCiz(ctx, i, t) {
  const sh = SHOTS[i]; if (!sh) return; const st = shotState(i, t); const cam = kamera(st);
  window.FIG_T = t; RESSAM.basla(st, cam);
  try { sh.ciz(RESSAM, st); } catch (e) { console.log('[plan ' + sh.id + '] ' + e.stack); }
  RESSAM.bitir(ctx, st);
}
// ── geçişler ──
const tamp = makeCanvas(DW, DH), tampx = tamp.getContext('2d');
function filmCiz(ctx, t) {
  const i = shotAt(t), sh = SHOTS[i], tr = sh.tr;
  if (tr && tr.type !== 'cut' && i > 0 && t < sh.at + tr.dur) {
    const p = clamp((t - sh.at) / tr.dur);
    tampx.setTransform(1, 0, 0, 1, 0, 0); tampx.clearRect(0, 0, DW, DH);
    planCiz(tampx, i - 1, t); planCiz(ctx, i, t);
    if (RESSAM.gecis && RESSAM.gecis[tr.type]) RESSAM.gecis[tr.type](ctx, tamp, p, tr, t);
    else { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1 - E.io2(p); ctx.drawImage(tamp, 0, 0); ctx.restore(); }
  } else planCiz(ctx, i, t);
  if (RESSAM.son) RESSAM.son(ctx, t, sh);
}
// ── üst katman: ekran yazıları (kamera yok; y ≤ 880, telefon: etiket ≥ 40 px) ──
const NOTEXT = typeof location !== 'undefined' && new URLSearchParams(location.search).has('notext');
const YAZI = { font: px => `400 ${px}px "Bebas Neue"`, renk: '#efe6d2', panel: 'rgba(20,16,12,.0)', ymax: 880 };
function etiket(ctx, s, x, y, a = 1, o = {}) {
  if (NOTEXT || !s || a <= 0) return; if (!o.font) s = String(s).toLocaleUpperCase('tr');   // Bebas yalnız büyük harf: Türkçe büyük harf dönüşümü (ş → Ş, i → İ)
  const px = o.px || 56; ctx.save(); ctx.globalAlpha = clamp(a); ctx.font = o.font || YAZI.font(px); ctx.textAlign = o.align || 'left'; ctx.textBaseline = 'middle';
  if (o.ls != null) ctx.letterSpacing = o.ls + 'px'; else ctx.letterSpacing = '4px';
  y = Math.min(y, YAZI.ymax - px / 2);
  if (o.zemin) { const w = ctx.measureText(s).width, x0 = o.align === 'center' ? x - w / 2 : o.align === 'right' ? x - w : x; ctx.fillStyle = o.zemin; ctx.fillRect(x0 - px * .45, y - px * .72, w + px * .9, px * 1.38); }
  if (o.golge) { ctx.shadowColor = o.golge; ctx.shadowBlur = px * .25; }
  ctx.fillStyle = o.renk || YAZI.renk; ctx.fillText(s, x, y); ctx.restore();
}
function ustCiz(ctx, t) { const i = shotAt(t), sh = SHOTS[i]; if (!sh || !sh.ust) return; const st = shotState(i, t); ctx.save(); baseT(ctx); sh.ust(ctx, st); ctx.restore(); }
// ── ana döngü sözleşmesi (render, kare ve ölçüm araçları) ──
function kurCekim(cv) {
  const ctx = cv.getContext('2d'); cv.width = DW; cv.height = DH;
  window.renderAt = t => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none'; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, DW, DH);
    filmCiz(ctx, t); ustCiz(ctx, t); return cv; };
  window.renderFrame = window.renderAt;
  // eylem ölçüm bölgesi: roiW (dünya, katman payı p) eylem anındaki kamerayla ekrana çevrilir; roi verilmişse ekran koordinatıdır (üst katman yazısı)
  window.kamAt = (i, t) => kamera(shotState(i, t));
  const ekranRoi = (i, e) => { if (!e.roiW) return e.roi || null; const c = kamera(shotState(i, e.t)), p = e.p ?? 1, zk = 1 + (c.z - 1) * p, xk = W / 2 + (c.x - W / 2) * p, yk = H / 2 + (c.y - H / 2) * p;
    const [x, y, w, h] = e.roiW; return [Math.round(W / 2 + (x - xk) * zk + (e.ox || 0)), Math.round(H / 2 + (y - yk) * zk), Math.round(w * zk), Math.round(h * zk)]; };
  window.shotList = () => { hazirla(); return SHOTS.map((s, i) => ({ id: s.id, at: +s.at.toFixed(3), end: +(SHOTS[i + 1] ? SHOTS[i + 1].at : DUR).toFixed(3), olcek: s.olcek, tr: s.tr.type, eylem: s.eylem.map(e => ({ ad: e.ad, at: e.at, t: +e.t.toFixed(3), roi: ekranRoi(i, e), sabitKam: !e.kamera })) })); };
}
