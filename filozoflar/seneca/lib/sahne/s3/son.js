// SON seti, SAHİP-3: P073. Bu dosyayı yalnız bu sahip değiştirir.
// Bitiş ekranı: son 20 sn'de (DUR − 20'den sonra) orta-sağ ve üst boş kalır (YouTube oynatma listesi + video öğesi). Yalnız sakin hareket.
// "ekranda" sözcüğü DUR − 20'den sonra gelir (ölçüldü: rapor).
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR;
  const SP = { x: 150, y: 400, w: 430, h: 440 }, MP = { x: 650, y: 520, w: 250, h: 260 };
  // P073 · geniş · H08 · Bitiş: fresk duvarında Seneca'nın panosu (zorbanın yanında ayakta duran filozof) ve uzakta tahtta oturan filozofun gölgesi (Marcus)
  //   Açılış: kamera Seneca panosunda; 'yüz yıl'da geri çekilir. H08@Marcus: uzak pano aydınlanır. H08@ekranda: kamera durur; sağ ve üst boş.
  //   Ara: 'notlar'da Marcus'un gölgesi tabletine eğilir. Sonrası yalnız kandil alevi ve gölgenin nefesi.
  plan('P073', (ctx, st) => {
    const t = st.t, tM = PE('P073', 0), tE = PE('P073', 1), tY = Wd('H08', 'yüz'), tN = Wd('H08', 'notlar');
    const k = ramp(t, tY - .2, tE, E.io2), lit = ramp(t, tM - .1, tM + 1.2, E.io2), bend = ramp(t, tN - .1, tN + .9, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(372, 380, E.sine(clamp((t - st.at) / 3))), 960, k), lerp(610, 540, k), lerp(1.55, 1.0, k));
    SEN.frescoWall(ctx, 'S3E', { dado: 920, base: 1000, top: 110, phase: 0, mod: [['red', 620], ['vista', 130], ['red', 1400], ['vista', 130]] });
    O.floor(ctx, 1000, 16);
    // Seneca panosu: tahtta oturan Neron'un gölgesi (koyu, yüzsüz), yanında ayakta Seneca (kollar yanda)
    O.panel(ctx, SP.x, SP.y, SP.w, SP.h, c => {
      SEN.brushRect(c, SP.x - 10, SP.y - 10, SP.w + 20, SP.h + 20, F.ochreL, 731, { dens: .4 }); c.fillStyle = F.floor; c.fillRect(SP.x, SP.y + SP.h - 60, SP.w, 60);
      const yb = SP.y + SP.h - 50, s = 3.6;
      const fN = { x: SP.x + 290, y: yb - 22 * s, s, dir: -1, lk: SEN.LK_NER_A, still: true, p: O.flat({ torso: .04, neck: .04, head: .02, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
      { const { J, M } = joints(c, fN), th = jointPt(c, M, lerp2(J.hip, J.LN.knee, .7)); fN.ik = { hN: [th[0] - 6, th[1] - 10], hF: [th[0] + 12, th[1] - 8] }; }
      O.shadow(c, fN, { a: .55, blur: 2, col: '#2A0E08', extra: x => { x.fillStyle = '#000'; x.fillRect(SP.x + 250, yb - 22 * s, 110, 14); x.fillRect(SP.x + 340, yb - 150, 14, 150); } });
      const fS = { x: SP.x + 130, y: yb - 48 * s + 4, s, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .3, p: O.flat({ torso: .02, neck: .04, head: .06 }), ik: { fN: [SP.x + 140, yb - 3, 0], fF: [SP.x + 118, yb - 3, 0] } };
      { const { J, M } = joints(c, fS), hip = jointPt(c, M, J.hip); fS.ik.hN = [hip[0] + 10, hip[1] + 30]; fS.ik.hF = [hip[0] - 6, hip[1] + 32]; }
      figure(c, fS);
    });
    // uzak pano (Marcus): tahtta oturan, dizinde tablet olan sakallı filozofun gölgesi; 'Marcus'ta aydınlanır
    O.panel(ctx, MP.x, MP.y, MP.w, MP.h, c => {
      SEN.brushRect(c, MP.x - 10, MP.y - 10, MP.w + 20, MP.h + 20, mixCol('#9A8A6A', F.ochreL, lit), 741, { dens: .4 });
      const yb = MP.y + MP.h - 30, s = 2.6;
      const fM = { x: MP.x + 110, y: yb - 22 * s, s, dir: 1, lk: { ...SEN.LK_DO1, beard: 'full' }, still: true, p: O.flat({ torso: .08 + .14 * bend + .01 * Math.sin(t * 1.4), neck: .2 + .15 * bend, head: .12, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
      { const { J, M } = joints(c, fM), th = jointPt(c, M, lerp2(J.hip, J.LN.knee, .8)); fM.ik = { hN: [th[0] + 6, th[1] - 12], hF: [th[0] - 4, th[1] - 8] }; }
      O.shadow(c, fM, { a: .3 + .3 * lit, blur: 2, col: '#2A140A', extra: x => { x.fillStyle = '#000'; x.fillRect(MP.x + 70, yb - 22 * s, 90, 10); x.fillRect(MP.x + 66, yb - 120, 10, 120); x.fillRect(MP.x + 150, yb - 22 * s + 8, 8, 60); } });
      if (lit < 1) { c.fillStyle = `rgba(30,20,14,${(.35 * (1 - lit)).toFixed(3)})`; c.fillRect(MP.x, MP.y, MP.w, MP.h); }
    });
    // kandil ayağı (solda, alçakta): tek sürekli hareket alevde
    // (izleyici okuması 8:08: kırmızı duvardaki kandil parıltısı ve geçişteki kırmızı lekeler kan okunuyordu: kandil kaldırıldı, geçiş kesme)
    motesN(ctx, t, 26, 731, 700, 600, 600, 320, .35);
  }, { tr: { type: 'cut' } });
})();
