// KONUSMA seti, SAHİP-1: P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ordugâh mahkemesi: çadır içi (açık krem bez), Marcus taburede oturur, iki davacı dağınık, katip; kollar bükük, figürler değmez.
'use strict';
(() => {
  const O = window.s1ortak, FR = MAR.FR, STY = MAR.STY_FR, LK = O.LK;
  // P022 · orta · C07 · C07@davaları: davacı tablet uzatır (kol bükük, el göğüs önünde) · C07@gün: kandil yanar, kapı aralığında gün kararır
  plan('P022', (ctx, st) => {
    const t = st.t, u = st.p, tD = PE('P022', 0), tG = PE('P022', 1), fl = 900;
    baseT(ctx); camAt(ctx, lerp(950, 980, E.sine(u)), lerp(560, 570, E.sine(u)), lerp(1.08, 1.13, E.sine(u)));
    const door = [1440, 1800];
    MAR.tentInterior(ctx, t, { FL: fl, eave: 360, door, mat: [300, 1200] });
    const dusk = ramp(t, tG - .3, tG + 2.4, E.io2), lit = ramp(t, tG - .2, tG + .8, E.io2);
    ctx.save(); ctx.beginPath(); ctx.moveTo(door[0], fl); ctx.lineTo(door[0] + 40, 350); ctx.lineTo(door[1] - 40, 350); ctx.lineTo(door[1], fl); ctx.closePath(); ctx.clip();
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(110,110,160,${(.1 + .55 * dusk).toFixed(3)})`; ctx.fillRect(door[0], 340, door[1] - door[0], fl - 340); ctx.restore();
    // akşam: çadır bezi biraz koyulaşır (sıcak kahve, siyah değil)
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(200,180,150,${(.35 * dusk).toFixed(3)})`; ctx.fillRect(-400, -400, 2800, 1900); ctx.restore();
    // katip: sağda alçak masada, tabletine yazar (başı eğik)
    const kx = 1290;
    MAR.deskSide(ctx, 1080, 1250, fl - 150, 150);
    MAR.stool(ctx, kx, fl, 130, 130);
    const fK = { x: kx - 10, y: fl - 150, s: 5.4, dir: -1, sty: STY, lk: LK.MAN3, seed: 95, idle: .5, extra: MAR.drape(LK.MAN3.himCol),
      p: { torso: .25, neck: .2, head: .2, handN: 'fist', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [kx - 120, fl - 3, 0], fF: [kx - 95, fl - 3, 0] } };
    const wob = Math.sin(t * 8) * 3; fK.ik.hN = [1180 + wob, fl - 166]; fK.ik.hF = [1215, fl - 162];
    ctx.fillStyle = '#8A6A4A'; ctx.fillRect(1150, fl - 166, 80, 8);
    figure(ctx, fK);
    // kandil katibin masasında: 'gün'de yakılır (tek sıcak odak)
    if (lit > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1120, fl - 200, 700, `rgba(255,214,150,${(.5 * lit).toFixed(3)})`); ctx.restore(); }
    MAR.oilLamp(ctx, 1110, fl - 162, .9, t, { br: lit, R: 220 });
    // Marcus: solda taburede, davacılara dönük (sağa); eller dizde
    MAR.stool(ctx, 430, fl, 170, 176);
    const fM = { x: 420, y: fl - 196, s: 7.0, dir: 1, sty: STY, lk: MAR.LK_MAR, seed: 17, idle: .5, extra: MAR.drape(MAR.LK_MAR.himCol),
      p: { torso: .06, neck: .06, head: .04 + .06 * ramp(t, tD, tD + 1, E.io2), handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [580, fl - 3, 0], fF: [550, fl - 3, 0] } };
    { const { J, M } = joints(ctx, fM), kn = jointPt(ctx, M, J.LN.knee); fM.ik.hN = [kn[0] - 20, kn[1] - 14]; fM.ik.hF = [kn[0] - 50, kn[1] - 8]; }
    figure(ctx, fM);
    // davacılar: biri yakın (tablet uzatır), öteki geride ve yana dönük (dağınık)
    const give = ramp(t, tD - .2, tD + .8, E.io2);
    const fD1 = O.stand(ctx, 790, fl, 6.4, -1, LK.MAN2, { seed: 96, torso: .06 + .08 * give, neck: .1, head: .06, hN: [lerp(5, 13, give), lerp(22, 14, give)], hF: [3, 24], handN: 'fist' });
    figure(ctx, fD1);
    { const h = fD1.ik.hN; ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(-.25); ctx.fillStyle = '#8A6640'; ctx.fillRect(-46, -10, 50, 34); ctx.fillStyle = '#5A4030'; ctx.fillRect(-42, -6, 42, 26); ctx.restore(); }
    figure(ctx, O.stand(ctx, 1000, fl - 8, 5.8, -1, LK.MAN1, { seed: 97, idle: .8, neck: .15, head: .1, hN: [4, 24], hF: [-1, 25] }));
  });
})();
