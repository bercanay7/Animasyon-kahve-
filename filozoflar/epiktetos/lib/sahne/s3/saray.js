// SARAY seti, SAHİP-3: P074. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk: fresk.js (frescoWall, mosaicFloor, STY_FR); vazo: epk.js. İki yarı yan yana, dikiş keskin (saydam karışma yok).
'use strict';
(() => {
  // P074 · orta · H06 · Epaphroditos'un iki hâli: kil renkli köle profili (vazo, sol) ve fresk siluet saray adamı (sağ) yan yana; birbirlerine bakarlar
  //   H06@köle: sol belirir · H06@Nero: sağ belirir · ara: H06@adamı saray adamı tomarları kaldırır, H06@bacağı kamera dikişe yaklaşır · H06@söylemiyor: ikisi de soluklaşır
  const LK_EPA_KOLE = { ...LK_KOLE, hairPts: HAIR_RF_N, khiton: { col: '#6E331B', edge: 1.1 } };
  plan('P074', (ctx, st) => {
    const S3 = window.S3, t = st.t, tK = PE('P074', 0), tN = PE('P074', 1), tS = PE('P074', 2), tA = Wd('H06', 'adamı'), tB = Wd('H06', 'bacağı'), u = E.sine(st.p);
    const push = ramp(t, tB - .2, tS + .6, E.io2), fade = ramp(t, tS - .1, tS + 1.6, E.io2), fl = 900, s = 6.6;
    baseView(ctx); camAt(ctx, 960, lerp(520, 500, push), lerp(1.0, 1.12, push) + .02 * u);
    // sol yarı: vazo dünyası (açık zemin, meander)
    ctx.save(); ctx.beginPath(); ctx.rect(-400, -400, 1360, 2000); ctx.clip();
    epkGlaze(ctx, { x: 560, y: 460, r: 1100 }); wallBand(ctx, 150); epkFloor(ctx, fl);
    S3.reveal(ctx, ramp(t, tK - .25, tK + .6, E.lin), c => figure(c, { x: 640, y: fl - 46.2 * s, s, dir: 1, sty: STY_EPK, lk: LK_EPA_KOLE, seed: 91, idle: .5, alpha: 1 - .75 * fade,
      p: { torso: .05, neck: .08, head: .1, hipN: .02, knN: .04, hipF: -.03, knF: .04, shN: .05, elN: .2, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [640 + 4 * s, fl - 3, 0], fF: [640 - 4 * s, fl - 3, 0] } }), { seed: 93 });
    ctx.restore();
    // sağ yarı: Seneca freski (Pompei kırmızısı, okra pano, mozaik zemin), saray adamı koyu siluet, kolunda dilekçe tomarları
    ctx.save(); ctx.beginPath(); ctx.rect(960, -400, 1600, 2000); ctx.clip();
    ctx.fillStyle = FR.floor; ctx.fillRect(960, -400, 1600, 2000);
    frescoWall(ctx, 'S3EPA', { dado: 800, base: 900, top: 150, phase: 20, mod: [['red', 500], ['vista', 140], ['ochre', 330], ['vista', 140]] });
    mosaicFloor(ctx, 900, 1300, 23);
    const lift = ramp(t, tA - .2, tA + .6, E.io2);
    const scrolls = (G, J) => { const w = J.AN.wr;
      for (let k = 0; k < 3; k++) { const c = add(w, [-1.2 + k * 1.1, -3.4 + k * .7]), a = -1.15, L = 7.5, d = [Math.cos(a) * L, Math.sin(a) * L];
        G.part(g => { g.moveTo(c[0] - d[0] - .9, c[1] - d[1]); g.lineTo(c[0] + d[0] - .9, c[1] + d[1]); g.lineTo(c[0] + d[0] + .9, c[1] + d[1]); g.lineTo(c[0] - d[0] + .9, c[1] - d[1]); g.closePath(); }, { fill: FR.cream, outline: FR.ochreD, olW: .25 });
        G.paint(g => g.ellipse(c[0] + d[0], c[1] + d[1], .95, .45, a, 0, TAU), FR.ochreD); } };
    S3.reveal(ctx, ramp(t, tN - .25, tN + .6, E.lin), c => figure(c, { x: 1280, y: fl - 46.2 * s, s, dir: -1, sty: STY_FR, lk: LK_EPA, seed: 13, idle: .5, alpha: 1 - .75 * fade, extra: scrolls,
      p: { torso: .02, neck: .02 - .06 * lift, head: -.04 - .08 * lift, hipN: .02, knN: .04, hipF: -.03, knF: .04, shN: lerp(.55, .9, lift), elN: lerp(1.75, 1.5, lift), handN: 'fist', mouthFlat: true },
      ik: { fN: [1280 - 4 * s, fl - 3, 0], fF: [1280 + 4 * s, fl - 3, 0] } }), { seed: 95 });
    ctx.restore();
    // dikiş: ince koyu çizgi (iki levha yan yana)
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(960, -400); ctx.lineTo(960, 1600); ctx.stroke();
  }, { mb: 4 });
})();
