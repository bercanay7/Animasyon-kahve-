// KIREVI seti, SAHİP-1: P002, P004. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
// Yerel kopyalar: SEN.villaEvening / villaFromClass / villaSoldiers'ın set kopyaları; SEN.landscape'in o.soldiers kancası ek çizim için kullanılır
// (teras masaları, Roma'nın ışıkları). Sıva maskesinin A yüzü: window.s1derslik_p001 (derslik.js; P001'in son karesiyle aynı).
'use strict';
(() => {
  const VILLA = SEN.VILLA, ROAD = SEN.ROAD, STY_FR = SEN.STY_FR;
  // teras: villanın önünde, yolun sağında; sıra sıra küçük yuvarlak masalar (limon ağacı tabla, fildişi üç ayak) — kapak B'nin vaadi
  function terrace(ctx, t) {
    SEN.brushRect(ctx, 1235, 676, 470, 96, '#E2D2AA', 231, { dens: .4, strokes: false });
    SEN.brushLine(ctx, [1235, 772], [1705, 772], '#B79B6E', 3, 232);
    for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) {
      const x = 1268 + c * 64 + (r % 2) * 22, y = 694 + r * 22, k = .7 + r * .1;
      ctx.fillStyle = '#EFE6D2'; for (const dx of [-.6, 0, .6]) { ctx.beginPath(); ctx.moveTo(x + dx * 11 * k, y + 2); ctx.quadraticCurveTo(x + dx * 16 * k, y + 8 * k, x + dx * 12 * k, y + 13 * k); ctx.lineTo(x + dx * 12 * k + 2, y + 13 * k); ctx.quadraticCurveTo(x + dx * 14 * k + 1, y + 7 * k, x + dx * 9 * k + 2, y + 2); ctx.fill(); }
      ctx.fillStyle = '#9C5E2C'; ctx.beginPath(); ctx.ellipse(x, y, 15 * k, 4.6 * k, 0, 0, TAU); ctx.fill();
      ctx.fillStyle = '#C0803E'; ctx.beginPath(); ctx.ellipse(x, y - 1.6 * k, 15 * k, 4.2 * k, 0, 0, TAU); ctx.fill();
    }
  }
  function evening(ctx, t, u) {
    const tZ = PE('P002', 0), tB = Wd('A02', 'biri');
    const slide = ramp(t, tZ - .2, tZ + 1.8, E.io2);
    baseT(ctx); ctx.fillStyle = SEN.FR.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(960, 1080, E.sine(u)) + 130 * slide, lerp(525, 600, E.sine(u)) + 95 * slide, lerp(.97, 1.22, E.io2(u)) + .28 * slide);
    SEN.landscape(ctx, t, { ev: 0, lit: ramp(t, tB - .1, tB + 1.0, E.lin), birds: true, soldiers: c => terrace(c, t) });
  }
  // P002 · geniş · A02 · Sıva yırtığıyla geçiş (ilk SEN.WIPE_D sn; maske çizimde, geçiş 'cut') → kır evi, akşam
  //   A02@zengin: kamera bahçe terasına kayar, sıra sıra masa · 'biri'de pencereler sırayla yanar ('akşam' kelimesi P003'te; ışık bu planın içinde kalsın diye 'biri')
  plan('P002', (ctx, st) => {
    const t = st.t;
    if (st.lt < SEN.WIPE_D) { SEN.plasterWipe(ctx, c => { c.save(); (window.s1derslik_p001 || ((x, tt, uu) => SEN.classroom(x, tt, uu, SEN.kPose(tt))))(c, t, 1); c.restore(); }, c => { c.save(); evening(c, t, st.p); c.restore(); }, ramp(st.lt, 0, SEN.WIPE_D, E.lin), .5, .48); return; }
    evening(ctx, t, st.p);
  }, { tr: { type: 'cut' } });

  // P004 · geniş · A03 · Meşaleli askerler yoldan eve yürür (walkScene, ayak kaymaz), evi sarar
  //   A03@sarıyor: askerler evin çevresine dağılır · 'ölüm'de kamera eve yaklaşır · A03@öğrenci: uzakta Roma'nın ışıkları yanar (tepelerin ardında)
  plan('P004', (ctx, st) => {
    const t = st.t, u = st.p, tA = Wd('A03', 'Askerler'), tSa = PE('P004', 0), tO = PE('P004', 1), tL = Wd('A03', 'ölüm');
    baseT(ctx); ctx.fillStyle = SEN.FR.red; ctx.fillRect(0, 0, W, H);
    const push = ramp(t, tL - .3, tL + 2.2, E.io2) * (1 - ramp(t, tO - .4, tO + .8, E.io2));
    camAt(ctx, lerp(980, 1010, E.sine(u)) + 120 * push - 160 * ramp(t, tO - .4, tO + .8, E.io2), lerp(640, 660, E.sine(u)) - 30 * ramp(t, tO - .4, tO + .8, E.io2), lerp(1.22, 1.3, E.sine(u)) + .2 * push);
    const SOL = [[0, 1.05, 0], [.9, .95, 1], [1.7, 1.0, 2], [2.6, .9, 3], [3.3, .95, 4], [4.1, .88, 5]];
    const lights = ramp(t, tO - .1, tO + .9, E.lin);
    const hook = c => {
      // Roma'nın ışıkları: uzak tepe sırtında küçük sıcak noktalar (ateş topu değil)
      if (lights > 0) { const r = rng(404); c.save(); c.globalCompositeOperation = 'lighter';
        for (let i = 0; i < 26; i++) { const x = 470 + r() * 300, y = 552 + r() * 18 + (x - 470) * -.02, a = clamp(lights * 26 - i) * (.7 + .3 * Math.sin(t * 5 + i)); glow(c, x, y, 9, `rgba(255,200,120,${(.55 * a).toFixed(3)})`); c.fillStyle = `rgba(255,226,160,${(.9 * a).toFixed(3)})`; c.fillRect(x - 1.2, y - 1.2, 2.4, 2.4); }
        c.restore(); }
      for (const [lag, sc, i] of SOL) {
        const go = clamp((t - tA - lag * .35) / 6.5), x = lerp(-60 - lag * 70, VILLA.x - 140 - lag * 70, E.out2(go)) + (i % 2 && t > tSa ? (i < 3 ? -1 : 1) * 140 * ramp(t, tSa + i * .2, tSa + 2.5 + i * .2, E.io2) : 0);
        const persp = lerp(1.2, .62, clamp((x - 120) / (VILLA.x - 120))) * sc;
        if (x < -40) continue;
        let hand = null;
        walkScene(c, null, x, persp, t, 1, { ground: ROAD, noCam: true, sty: STY_FR, stripe: 0, lk: SEN.LK_CEN, p: { shN: .55, elN: 1.15, handN: 'fist' }, onJoints: (J, M) => { hand = jointPt(c, M, J.AN.wr); } });
        if (hand) { c.strokeStyle = '#3B2E22'; c.lineWidth = 3 * persp; c.beginPath(); c.moveTo(hand[0] - 2 * persp, hand[1] + 10 * persp); c.lineTo(hand[0] + 4 * persp, hand[1] - 18 * persp); c.stroke(); SEN.torch(c, hand[0] + 4 * persp, hand[1] - 18 * persp, persp * .9, t, i); }
      }
    };
    SEN.landscape(ctx, t, { ev: lerp(.65, 1, clamp(u)), lit: 1, soldiers: hook });
  });
})();
