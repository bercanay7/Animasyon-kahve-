// MANGAL seti, SAHİP-1: P004, P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Kapı E sahnesi (MAR.mangal) kopyası s1ortak.mangal: demette kırmızı mühür yok, koyu kordon düğümü (P005 hassasiyeti).
'use strict';
(() => {
  const O = window.s1ortak;
  // P004 · ayrıntı · A03@mektuplarını-0.3 · Mangal: mühürlü demet korların üstünde. Kamera demete yakın (ayrıntı), el yok.
  //   A03@mektuplarını: korlar kızarır · A03@okumadan: duman yükselir · A03@yok: alev tutuşur
  plan('P004', (ctx, st) => {
    const t = st.t, u = st.p, tMk = Wd('A03', 'mektuplarını'), tOk = PE('P004', 0), tYo = PE('P004', 1);
    baseT(ctx); camAt(ctx, lerp(985, 1000, E.sine(u)), lerp(585, 570, E.sine(u)), lerp(1.55, 1.68, E.io2(u)));
    const fire = ramp(t, tYo - .1, tYo + 1.2, E.io2);
    O.mangal(ctx, t, { heat: .45 + .45 * ramp(t, tMk - .1, tMk + .4, E.io2) - .1 * ramp(t, tMk + .4, tMk + 1.2, E.io2), smoke: ramp(t, tOk - .2, tOk + 1, E.io2), fire, char: fire * .6 });
  });
  // P005 · yakın · A04 · Alev demeti sarar; kordon düğümü (kırmızı yok) kararır, açılmaz.
  //   A04@Adlarını: düğüm kararır · A04@istemeyecek: kamera alevden yukarı kalkar, duman
  plan('P005', (ctx, st) => {
    const t = st.t, u = st.p, tA = PE('P005', 0), tI = PE('P005', 1);
    const up = ramp(t, tI - .2, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(1000, 980, u), lerp(560, 330, up) + 10 * E.sine(u), lerp(1.22, 1.12, up));
    O.mangal(ctx, t, { heat: .9, smoke: .4 + .6 * up, fire: 1, fire2: .5 + .4 * ramp(t, tA - .2, tA + 1, E.io2), char: .6 + .35 * ramp(t, st.at, st.end, E.lin), knot: ramp(t, tA - .1, tA + .9, E.io2) });
    // yükselen duman: kamera kalkınca kadrajı dolduran ikinci, geniş sütun
    MAR.smoke(ctx, 980, 420, t + 2, .5 * up, 5);
  });
})();
