// SIIR seti, SAHİP-3: P045. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SIIR açık zeminde frizdir: meander bantları, figür konturu altın-okra (karanlık zemin yok; Sokrates dersi).
// Kahramanlar frizde (Herakles, Akhilleus); Hermias ortalarında. Işık kenardan (arkadan değil: hale okunmasın). Hermias'ın gölgesi duvara düşer;
// 'köleydi'de gölgede bir tezgâh belirir (P019'daki geçmişin yankısı). Gölge açık toprak tonu, yarı saydam: koyu siluet insan uzvu yok (kölelik karesi kuralı).
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;
  const OKRA = 'rgba(176,120,40,.8)';
  const STY_SIIR = { ...STY_ARI, cut: '#6A4A16', eye: '#3A1E10' }; // dış kontur ve kazıma altın-okra koyusu
  const LK_HER = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, hairPts: HAIR_MOD, noCurls: true, garment: 'robe', robeCol: '#B26A40', himation: true, himCol: '#7A2E22', noHemBand: true, noBelt: true, jaw: true };
  const LK_HRK = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'full', hairPts: HAIR_RF_N, noCurls: true, garment: 'short', khiton: { col: '#8A4424', edge: 1.1 }, noHemBand: true, noBelt: true };
  const LK_AKH = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_RF_N, noCurls: true, garment: 'short', khiton: { col: '#5E2C18', edge: 1.1 }, noHemBand: true, noBelt: true, jaw: true };
  // P045 · orta · E10 · Frizdeki Hermias'a dönüş (C09 karesi), gölgesinde tezgâh. E10@köleydi: gölge belirir.
  //   Ara eylemler: 'Erdemin'de kenar ışığı Hermias'a gelir; 'dostu'nda Hermias başını hafifçe kaldırır.
  plan('P045', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tK = PE('P045', 0), tE = Wd('E10', 'erdemin'), tD = Wd('E10', 'dostu');
    const FL = 830, li = ramp(t, tE - .2, tE + .8, io), up = ramp(t, tD, tD + .6, io), sh = ramp(t, tK - .1, tK + .9, io);
    baseT(ctx); camAt(ctx, lerp(940, 960, u), lerp(520, 516, u), lerp(1.0, 1.05, u));
    lightGround(ctx, { x: 960, y: 440, r: 1300 });
    meander(ctx, -400, 2400, 120, 40, OKRA); meander(ctx, -400, 2400, FL + 20, 40, OKRA);
    ctx.strokeStyle = OKRA; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    // kenar ışığı (soldan, dikey yumuşak bant; başın arkasında daire yok)
    const g = ctx.createLinearGradient(640, 0, 980, 0); g.addColorStop(0, 'rgba(255,236,190,0)'); g.addColorStop(.7, `rgba(255,236,190,${(.42 * li).toFixed(3)})`); g.addColorStop(1, 'rgba(255,236,190,0)');
    ctx.fillStyle = g; ctx.fillRect(640, 170, 340, FL - 170);
    // gölge (duvarda, Hermias'ın sağında): eğik duran figür + tezgâh + sikke yığınları; açık toprak tonu, yarı saydam
    if (sh > 0) {
      const T = 'rgba(150,104,66,1)';
      ctx.save(); ctx.globalAlpha = .42 * sh;
      ctx.fillStyle = T; ctx.fillRect(1180, FL - 210, 330, 26); ctx.fillRect(1196, FL - 184, 22, 184); ctx.fillRect(1470, FL - 184, 22, 184); // tezgâh
      for (const [x, n] of [[1290, 3], [1340, 4], [1392, 2]]) for (let k = 0; k < n; k++) { ctx.beginPath(); ctx.ellipse(x, FL - 218 - k * 9, 18, 5, 0, 0, TAU); ctx.fill(); } // sikke yığını (halka tarama yok)
      ctx.restore();
      const s = 5.6;
      shadedFigure(ctx, { x: 1120, y: FL - 45 * s + .5 * s, s, dir: 1, sty: STY_ARI, lk: { ...LK_AZT }, seed: 81, idle: .3, still: true,
        p: { torso: .42, neck: .1, head: .25, shN: .7, elN: .5, shF: .55, elF: .6, handN: 'flat', handF: 'flat', mouthFlat: true },
        ik: { fN: [1120 + 5 * s, FL - 2, 0], fF: [1120 - 4 * s, FL - 2, 0] } }, { tint: T, a: .42 * sh });
    }
    // Herakles (solda; sağa, ortaya bakar): sopası yere dayalı, eli sopanın başında (kalkık değil). Sopa elin bileğinden yere iner.
    const s = 6.4, kx = 380;
    const fH = { x: kx, y: FL - 45 * s + .5 * s, s, dir: 1, sty: STY_SIIR, lk: LK_HRK, seed: 82, idle: .4,
      p: { handN: 'fist', handF: 'flat', mouthFlat: true, head: .04, shF: -.06, elF: .15 }, ik: { hN: [kx + 120, FL - 250], fN: [kx + 5 * s, FL - 2, 0], fF: [kx - 4 * s, FL - 2, 0] } };
    { const { J, M } = joints(ctx, fH), w = jointPt(ctx, M, J.AN.wr);
      ctx.save(); ctx.fillStyle = '#A85A33'; ctx.strokeStyle = '#6A4A16'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(kx + 158, FL - 2); ctx.lineTo(kx + 140, FL - 4); ctx.lineTo(w[0] - 4, w[1] + 4); ctx.lineTo(w[0] + 24, w[1] + 2); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
    figure(ctx, fH);
    // Akhilleus (sağda; sola, ortaya bakar): mızrak eğik, dip ucu yerde; el göğüs altında (dik değil, haç okunmasın)
    const ax = 1640;
    const fA = { x: ax, y: FL - 45 * s + .5 * s, s, dir: -1, sty: STY_SIIR, lk: LK_AKH, seed: 83, idle: .4,
      p: { handN: 'fist', handF: 'flat', mouthFlat: true, head: .06, shF: .05, elF: .15 }, ik: { hN: [ax - 110, FL - 240], fN: [ax - 5 * s, FL - 2, 0], fF: [ax + 4 * s, FL - 2, 0] } };
    { const { J, M } = joints(ctx, fA), w = jointPt(ctx, M, J.AN.wr), b = [ax - 190, FL - 4], ang = Math.atan2(w[1] - b[1], w[0] - b[0]);
      spear(ctx, b, ang, Math.hypot(w[0] - b[0], w[1] - b[1]) + 200, 1.4, { dip: 0 }); }
    figure(ctx, fA);
    // Hermias (ortada; sola, Herakles'e döner): kısa sakal, yumuşak yüz; 'dostu'nda başını kaldırır
    const hx = 900, sH = 6.8;
    figure(ctx, { x: hx, y: FL - 45 * sH + .5 * sH, s: sH, dir: -1, sty: STY_SIIR, lk: LK_HER, seed: 84, idle: .4,
      p: { handN: 'flat', handF: 'flat', mouthFlat: true, head: .12 - .16 * up, neck: .06 - .06 * up, shN: .12, elN: .45, shF: -.04, elF: .2 },
      ik: { fN: [hx - 5 * sH, FL - 2, 0], fF: [hx + 4 * sH, FL - 2, 0] } });
  });
})();
