// CARSI seti, SAHİP-2: P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ayna kompozisyon: iki vazo metopu yan yana (meander çerçeveli), tek plan.
'use strict';
(() => {
  const w = (id, s, n = 0, e = false) => Wd(id, s, n, e);
  const r = (t, a, b, e = E.io2) => ramp(t, a, b, e);
  // P052 · orta · D19 · Ayna kompozisyon: solda çarşıda Otuzlar'a sırtını dönen Sokrates (yürüyerek uzaklaşır), sağda hücrede oturan Sokrates
  //   D19@boyun: sol yarı söner · ara: D19@öldüren sağda baş kalkar; D19@eğiyor baş öne eğilir (boyun eğer)
  plan('P052', (ctx, st) => {
    const t = st.t, tB = w('D19', 'boyun'), tO = w('D19', 'öldüren'), tE = w('D19', 'eğiyor');
    S2.cam(ctx, st, [960, 540, 1.0], [960, 545, 1.04]);
    ctx.fillStyle = SK.glaze; ctx.fillRect(-400, -400, 2800, 1900);
    const panel = (x0, x1, draw, dim) => {
      ctx.save(); ctx.beginPath(); ctx.rect(x0, 170, x1 - x0, 720); ctx.clip(); draw(); 
      if (dim > 0) { ctx.fillStyle = `rgba(8,7,8,${(.82 * dim).toFixed(3)})`; ctx.fillRect(x0, 170, x1 - x0, 720); }
      ctx.restore();
      ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.strokeRect(x0, 170, x1 - x0, 720);
    };
    meander(ctx, 120, 1800, 120, 34, SK.clay, SK.glaze); meander(ctx, 120, 1800, 924, 34, SK.clay, SK.glaze);
    const fade = r(t, tB - .1, tB + 1.4, E.sine);
    // sol: çarşı (stoa sütunları); Otuzlar sağda bir arada (biri buyurur gibi eli yarı açık, kalkık kol yok), Sokrates sola yürür, onlara sırtı dönük
    panel(140, 940, () => {
      nightGlaze(ctx, { x: 540, y: 300, r: 900, cool: 'rgba(60,72,96,.40)' });
      for (let i = 0; i < 5; i++) column(ctx, 190 + i * 170, 250, 760, 46, SK.ink, SK.clayD);
      ctx.fillStyle = SK.clayD; ctx.fillRect(140, 220, 800, 34);
      ctx.fillStyle = '#1C0F09'; ctx.fillRect(140, 820, 800, 80); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(140, 820); ctx.lineTo(940, 820); ctx.stroke();
      [[720, 4.6, 131, .02], [800, 4.9, 132, -.02], [870, 4.4, 133, .06]].forEach(([x, s, sd, hd], i) => shadedFigure(ctx, S2.standing({ x, s, dir: -1, lk: S2.LK_OGR[(i + 2) % 5], seed: sd, floor: 820, p: { neck: .02 + hd, head: hd, shN: i === 0 ? .55 : .1, elN: i === 0 ? .7 : .35, handN: i === 0 ? 'open' : 'flat' } }), { tint: 'rgba(16,14,20,.35)' }));
      const wx = lerp(520, 330, clamp((t - st.at) / (tB + .5 - st.at)));
      S2.walker(ctx, t, wx, { lk: LK_SOK, s: 5.0, dir: -1, floor: 820, stride: 24, stand: r(t, tB - .2, tB + .4), p: { neck: .06, head: .04 } });
    }, fade);
    // sağ: hücre; Sokrates yatağın kenarında oturur (P036'nın aynası); 'öldüren'de baş kalkar, 'eğiyor'da öne eğilir
    panel(980, 1780, () => {
      nightGlaze(ctx, { x: 1600, y: 260, r: 900, cool: 'rgba(52,66,92,.36)' });
      ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2; for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(980, 300 + k * 120); ctx.lineTo(1780, 300 + k * 120); ctx.stroke(); }
      ctx.fillStyle = 'rgba(150,165,185,.55)'; ctx.fillRect(1600, 250, 80, 70); ctx.fillStyle = SK.glaze; for (const bx of [1618, 1638, 1658]) ctx.fillRect(bx, 250, 6, 70);
      ctx.fillStyle = '#140B07'; ctx.fillRect(980, 820, 800, 80); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(980, 820); ctx.lineTo(1780, 820); ctx.stroke();
      ctx.save(); ctx.translate(0, -60); klineBed(ctx, 1240, 1800, 690, { leg: 164 }); ctx.restore();
      const up = r(t, tO - .2, tO + .5) * (1 - r(t, tE - .1, tE + .6)), bow = r(t, tE - .1, tE + .7);
      const f = S2.seated({ x: 1440, seat: 630 - 8 + 2, s: 5.4, dir: -1, lk: LK_SOK, seed: 3, idle: .5, feet: [23, 18], floor: 820, p: { neck: .1 - .14 * up + .3 * bow, head: .12 - .1 * up + .2 * bow } });
      Object.assign(f.ik, S2.lapHands(ctx, f, .3)); figure(ctx, f);
    }, 0);
  });
})();
