// SON seti, SAHİP-1: P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js: LK_SOK_W; s1/kacis.js: bag).
'use strict';
(() => {
  // ══════════ P005 · orta · A04 · İkiye bölünmüş kare: solda lekythos Sokrates (oturan, kalır), sağda kırmızı figür Aristoteles (yürür, çıkar) ══════════
  //   plan başından: sağda Aristoteles yürür, başı geriye (Sokrates'e) dönük; solda Sokrates oturur, nefes alır
  //   A04@kalmıştı: Sokrates başını hafifçe eğer; Aristoteles'in başı öne döner
  //   A04@Aristoteles: sağdaki figür çerçeveden çıkar (sağ kenarı 'Aristoteles'te geçer, 'gitti'nin sonunda kadrajda yok)
  const FL5 = 880, MID = 960;
  plan('P005', (ctx, st) => {
    const t = st.t, tK = Wd('A04', 'kalmıştı'), tA = PE('P005', 0), tEnd = Se('A04') + .2;
    S1.camK(ctx, [[st.at, 960, 540, 1.0], [st.end, 960, 540, 1.035]], t);
    // sol yarı: beyaz zemin (lekythos)
    ctx.save(); ctx.beginPath(); ctx.rect(-400, -400, MID + 400, 2000); ctx.clip();
    whiteGround(ctx, { x: 520, y: 520, r: 900 });
    meander(ctx, -400, MID, 150, 32, 'rgba(74,48,32,.45)');
    ctx.strokeStyle = S1.LEK_INK; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(-400, FL5); ctx.lineTo(MID, FL5); ctx.stroke();
    // tabure (diphros): sepya çizgi, soluk dolgu
    const kx = 470, s = 5.6, ky = FL5 - 23 * s;
    ctx.fillStyle = '#E4D2B2'; ctx.strokeStyle = S1.LEK_INK; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.roundRect(kx - 70, ky + 22, 140, 14, 4); ctx.fill(); ctx.stroke();
    for (const lx of [kx - 56, kx + 50]) { ctx.beginPath(); ctx.moveTo(lx, ky + 36); ctx.lineTo(lx + (lx < kx ? -6 : 6), FL5); ctx.stroke(); }
    const bow = ramp(t, tK, tK + .9, E.io2);
    const fS = { x: kx, y: ky, s, dir: 1, sty: STY_LEK, lk: S1.LK_SOK_W, seed: 9, idle: .5,
      p: { torso: .1 + .04 * bow, neck: .12 + .14 * bow, head: .04 + .06 * bow, hipN: 1.55, knN: 1.62, hipF: 1.45, knF: 1.58, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [kx + 21 * s, FL5 - 3, 0], fF: [kx + 17 * s, FL5 - 3, 0], hN: [kx + 19 * s, ky - 3 * s], hF: [kx + 16 * s, ky - 4 * s] } };
    fS.preArm = (G, J) => { G.drapeCol = S1.LK_SOK_W.himCol; lapDrapeY(G, J); };
    figure(ctx, fS);
    ctx.restore();
    // sağ yarı: açık pişmiş toprak zemin (kırmızı figür)
    ctx.save(); ctx.beginPath(); ctx.rect(MID, -400, 2000, 2000); ctx.clip();
    lightGround(ctx, { x: 1440, y: 480, r: 900 });
    meander(ctx, MID, 2400, 150, 32, 'rgba(122,58,34,.55)');
    ctx.strokeStyle = 'rgba(122,58,34,.6)'; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(MID, FL5); ctx.lineTo(2400, FL5); ctx.stroke();
    const sA = 5.4, yol = S1.once('P005' + st.at, () => S1.pinned(xx => yurur({ t0: st.at - 1, t1: st.end + 1, x0: xx, dir: 1, s: sA, tip: 'yuru' }), tEnd, 1990 + 18 * sA));
    const look = t < tK + .35;
    const f = walkerFig(yol(t), FL5 - 2, sA, 1, { sty: STY_ARI, lk: LK_ARI, seed: 47, idle: .4, hold: null, // rulo torbada (tur 3: elde kalça hizasında yatay rulo yok)
      p: { headBack: look, headBackA: .1 } });
    f.extra = S1.bag;
    figure(ctx, f);
    ctx.restore();
    // bölme: iki ince sepya çizgi arasında nokta dizisi (vazo bandı)
    ctx.fillStyle = '#E8D8B8'; ctx.fillRect(MID - 9, -400, 18, 2000);
    ctx.strokeStyle = S1.LEK_INK; ctx.lineWidth = 2.2; for (const dx of [-9, 9]) { ctx.beginPath(); ctx.moveTo(MID + dx, -400); ctx.lineTo(MID + dx, 1600); ctx.stroke(); }
    ctx.fillStyle = 'rgba(74,48,32,.7)'; for (let y = 40; y < 1100; y += 36) { ctx.beginPath(); ctx.arc(MID, y, 2.6, 0, TAU); ctx.fill(); }
  }, { mb: 4 });
})();
