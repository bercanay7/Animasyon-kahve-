// Tam film animatiği: ortak yardımcı (13 Aralık). Planlar zaman/film.js'ten (window.FILM: birleşmiş liste, gerçek sözcük zamanları).
/* Bitiş beklemesi (merkez kararı, 13 Aralık): kapanış sorusu 631,63'te biter; son kare sorudan sonra ≥ 12 sn kalır (bitiş ekranı). Ses çizelgesi değişmez, yalnız film sonu uzar. */
window.DUR = Math.max(window.DUR, 644.0);
// Kanca (P001-P010) ../kanca/sahne.js'ten gelir (pa(), ZAMAN). Oradaki küresel adlar burada da geçerli: ey, fT, katla, KIZ, KUMELER, ORTA, ORTA_IZ, IZ, celenk.
// pf(id, çiz, {eylem adı: roi [x, y, w, h]}, kam, o)
//   eylem adı: FILM'deki çapa sözcüğüyle eşlenir (ilk 4 harf, Türkçe katlanmış); çapada yoksa plan aralığındaki WORDS'ten (seyreltilmiş çapalar kamera hareketinin içinde kalır).
//   Elle zaman: {ad: [roi, 'sn']} ile plan başından saniye verilir (sözcüksüz eylem).
//   kam: [[an, {x, y, z}, eğri]]; an: 0..1 kesir (plan süresinin) | '@ad' (eylem anı) | '@ad+0.4' | '@ad-0.3'.
//   o: { tr: geçiş, ust: (ctx, st) => yazı katmanı }. Planın süresi ve bilgisi çizimde st.F ile okunur (F.sure, F.olcek, F.gecisler).
'use strict';
const OLCEK = { 'geniş': 'genis', 'orta': 'orta', 'yakın': 'yakin', 'ayrıntı': 'ayrinti', 'ters açı': 'ters' };
// sınır kaydırma (merkez kararı, Neon B–D v6): P043 `taç`tan sonra kesmeye ≥ 1,5 sn kalsın; P044'ün başından 0,3 sn alınır
const KAYDIR = { P044: .3 };
(() => { const L = window.FILM || []; for (let i = 1; i < L.length; i++) { const d = KAYDIR[L[i].id]; if (!d) continue; const a = L[i - 1], b = L[i]; a.sure = +(a.sure + d).toFixed(3); b.bas = +(b.bas + d).toFixed(3); b.sure = +(b.sure - d).toFixed(3); b.capa = b.capa.map(([w, r, k]) => [w, +(r - d).toFixed(3), k]); } })();
const FILMI = Object.fromEntries((window.FILM || []).map(f => [f.id, f]));
function pf(id, ciz, ey = {}, kam, o = {}) {
  const F = FILMI[id]; if (!F) { console.log('FILM\'de yok: ' + id); return; }
  const tr = o.tr, at = F.bas - (tr ? tr.dur : 0), off = tr ? tr.dur : 0, T = {};
  for (const [ad, v] of Object.entries(ey)) {
    const roi = Array.isArray(v[0]) ? v[0] : v, elle = Array.isArray(v[0]) ? v[1] : undefined; let s;
    if (elle !== undefined) s = +elle;
    else { const k = katla(ad), ort = w => { const a = katla(w); let i = 0; while (i < a.length && i < k.length && a[i] === k[i]) i++; return i; };   // en uzun ortak önek (ilk 4 harf çakışması: kitapta/kitabı)
      const c = F.capa.find(([w]) => katla(w) === k) || F.capa.filter(([w]) => ort(w) >= 4).sort((x, y) => ort(y[0]) - ort(x[0]))[0];
      if (c) s = c[1]; else { const w = (window.WORDS || []).find(x => x.s >= F.bas && x.s < F.bas + F.sure && katla(x.w).startsWith(k.slice(0, 4))); if (w) s = w.s - F.bas; } }
    if (s === undefined) { console.log('çapa yok ' + id + '@' + ad); s = F.sure / 2; }
    T[ad] = { s: s + off, roi }; }
  const an = a => { if (typeof a === 'number') return off + a * F.sure; const m = /^@([^+-]+)([+-][\d.]+)?$/.exec(a); return T[m[1]].s + (m[2] ? +m[2] : 0); };
  plan(id, at, OLCEK[F.olcek.split('→')[0].trim()] || 'orta', (R, st) => { st.F = F; ciz(R, st); },
    { eylem: Object.entries(T).map(([ad, x]) => ({ at: at + x.s, ad, roiW: x.roi })), kam: kam && kam.map(([a, v, e]) => ['lt:' + an(a), v, e]), tr, ust: o.ust });
}
// planın kendi süresi içinde kesir (kamera dışı yavaş akışlar için)
const pk = st => clamp((st.t - st.at) / (st.F ? st.F.sure + (st.F.bas - st.at) : 1));
