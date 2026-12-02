// CADIR seti, SAHİP-3: P065. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const FL = MAR.C_FL, D0 = 820, D1 = 1200, DY = FL - 236;
  // P065 · orta · G01 · Boş çadır: masada sarılı defter, kandil sönük (ince duman)
  //   İlk saniyeden kapı kanatları rüzgârla kıpırdar, kandilden duman. G01@defter: kamera deftere iter.
  plan('P065', (ctx, st) => {
    const t = st.t, tD = PE('P065', 0), k = ramp(t, tD - .4, st.end + .3, E.io2);
    baseT(ctx); camAt(ctx, lerp(1000, 1010, k), lerp(580, 630, k), lerp(1.0, 1.9, k));
    MAR.tentInterior(ctx, t, { FL, eave: 360, door: [1380, 1780], gust: .25, mat: [520, 1300] });
    MAR.stool(ctx, 710, FL, 170, 176);
    MAR.deskSide(ctx, D0, D1, DY, 236);
    MAR.rollSide(ctx, 990, DY - 22, 210, 17, -.03, '#DCC28C'); // sarılı defter (yatık rulo)
    ctx.strokeStyle = '#6A2E1E'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(960, DY - 40); ctx.quadraticCurveTo(964, DY - 22, 958, DY - 4); ctx.stroke(); // bağ
    ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(1050, DY - 6); ctx.lineTo(1120, DY - 14); ctx.stroke(); // bırakılmış kalem
    O.lamp(ctx, 1150, DY - 30, 1.25, t, 0, { smoke: .7 });
  });
})();
