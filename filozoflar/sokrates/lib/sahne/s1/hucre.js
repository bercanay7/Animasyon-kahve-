// HUCRE seti, SAHİP-1: P004. Bu dosyayı yalnız bu sahip değiştirir.
// Hücre: taş duvar, küçük parmaklıklı pencere (yalnız dikey çubuk: haç okunmasın), kandil ışığı. Sokrates'in sahnesinde okunur yazı yok.
'use strict';
(() => {
  // P004 · yakın · A04 · Sokrates profil (kel, kırçıl sakal), elleri boş ve açık önünde; yazı yok
  //   (ara) 'hayatında': baş hafifçe eğilir, ellere bakar · A04@kitap: boş eller hafifçe açılır (avuçlar yukarı) · 'yazmadı': baş kalkar
  plan('P004', (ctx, st) => {
    const t = st.t, tH = Wd('A04', 'hayatında'), tK = S1.ev('P004', 0), tY = Wd('A04', 'yazmadı');
    S1.cam(ctx, lerp(960, 975, E.sine(st.p)), lerp(560, 548, E.sine(st.p)), lerp(1.0, 1.06, E.sine(st.p)));
    nightGlaze(ctx, { x: 1400, y: 300, r: 1200, cool: 'rgba(52,66,92,.34)' });
    // taş duvar derzleri
    ctx.strokeStyle = 'rgba(201,112,63,.13)'; ctx.lineWidth = 2.4;
    for (let k = 0; k < 7; k++) { const y = 60 + k * 150; ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(2200, y); ctx.stroke(); for (let i = 0; i < 8; i++) { const x = (k % 2) * 170 + i * 340 - 100; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 150); ctx.stroke(); } }
    // yüksek küçük pencere (sağ üst): soğuk ışık, üç dikey çubuk
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1560, 230, 380, 'rgba(70,90,120,.28)'); ctx.restore();
    ctx.fillStyle = 'rgba(150,165,185,.5)'; ctx.fillRect(1480, 170, 160, 120); ctx.fillStyle = SK.glaze; for (const bx of [1516, 1554, 1592]) ctx.fillRect(bx, 170, 9, 120);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 5; ctx.strokeRect(1480, 170, 160, 120);
    // kandil ışığı (önden, aşağıdan): figürün ellerine sıcak değer
    const fl = .18 + .03 * Math.sin(t * 8.7) + .02 * Math.sin(t * 5.3);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1260, 1020, 520, `rgba(255,160,80,${fl.toFixed(3)})`); ctx.restore();
    const look = ramp(t, tH - .2, tH + .6, E.io2) * (1 - ramp(t, tY, tY + .7, E.io2)), op = ramp(t, tK - .15, tK + .55, E.outBack);
    const s = 20, px = 560, py = 1340;
    const hN = [px + 26 * s + 18 * op, py - 25 * s - 10 * op], hF = [px + 22 * s + 10 * op, py - 23 * s - 6 * op];
    const f = { x: px, y: py, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 8, idle: .5, faceW: 1.1,
      p: { torso: .06, neck: .08 + .1 * look, head: .06 + .16 * look, handN: 'open', handF: 'open', wrN: -.5 - .5 * op, wrF: -.4 - .4 * op, mouthFlat: true },
      ik: { hN, hF } };
    const tint = 'rgba(16,22,34,.34)';
    shadedFigure(ctx, f, { tint });
    S1.arm(ctx, f, { tint });
  }, { over: () => {} });
})();
