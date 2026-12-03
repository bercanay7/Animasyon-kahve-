// SARAY seti, SAHİP-2: P018, P019, P020, P021, P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js). Her olay PE()/Wd() çapasına bağlı; sabit saniye yok.
'use strict';
(() => {
  const K = () => S2K;
  // saray zemini: gök, deniz şeridi, kıyı, açık taş saray (Assos/Atarneus)
  function kiyi(ctx, t, o = {}) {
    lightGround(ctx, { x: 900, y: 500, r: 1500 }); skyLight(ctx, o.hz ?? 600);
    const hz = o.hz ?? 600;
    ctx.fillStyle = '#D9BE96'; ctx.beginPath(); spline(ctx, [[-400, hz + 4], [200, hz - 26], [600, hz - 12], [900, hz - 30], [1300, hz - 8]], false, .8); ctx.lineTo(1300, hz + 8); ctx.lineTo(-400, hz + 8); ctx.closePath(); ctx.fill(); // karşı kıyı (Midilli)
    ctx.strokeStyle = 'rgba(90,62,42,.3)'; ctx.lineWidth = 2; ctx.beginPath(); spline(ctx, [[-400, hz + 4], [200, hz - 26], [600, hz - 12], [900, hz - 30], [1300, hz - 8]], false, .8); ctx.stroke();
    K().sea(ctx, -400, 2400, hz + 4, o.shore ?? 790, t, { n: 30 });
  }
  function basamak(ctx, x0, x1, y, n, h, dx) { // saray basamakları (açık taş)
    for (let i = 0; i < n; i++) { const yy = y - i * h, xx = x0 + i * dx; ctx.fillStyle = i % 2 ? ST.stone : ST.stoneD; ctx.fillRect(xx, yy - h, x1 - xx, h); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.2; ctx.strokeRect(xx, yy - h, x1 - xx, h); }
  }

  // P018 · geniş · C02 · Tekneyle Ege kıyısına varış; Hermias sarayın basamaklarında karşılar
  //   C02@Hermias: Hermias kollarını açmaz, elini uzatır (göğüs altında, avuç aşağı)
  //   Ara eylemler: plan başından C02@gitti'ye tekne kıyıya süzülür (kürekler iner kalkar); C02@gitti'de karaya oturur, sarsılır;
  //   C02@ege'de Aristoteles tekneden iner, basamaklara yürür (araclar/hareket); 'Hermias'tan hemen önce durur.
  plan('P018', (ctx, st) => {
    const t = st.t, tG = Wd('C02', 'gitti'), tE = Wd('C02', 'ege'), tH = PE('P018', 0);
    baseT(ctx); K().cam(ctx, st, [930, 560, 1.0], [990, 575, 1.07]);
    kiyi(ctx, t, { hz: 560, shore: 812 });
    // kumsal
    ctx.fillStyle = '#E2C8A0'; ctx.beginPath(); ctx.moveTo(-400, 812); ctx.quadraticCurveTo(500, 798, 1100, 806); ctx.lineTo(2400, 806); ctx.lineTo(2400, 1400); ctx.lineTo(-400, 1400); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, 812); ctx.quadraticCurveTo(500, 798, 1100, 806); ctx.stroke();
    // saray: sağda, basamaklar ve sütunlu cephe
    const FL = 900;
    ctx.fillStyle = ST.inner; ctx.fillRect(1240, 300, 900, 420);
    for (let i = 0; i < 5; i++) stoaColumn(ctx, 1290 + i * 170, 330, 720, 54);
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.fillRect(1220, 278, 1000, 52); ctx.strokeRect(1220, 278, 1000, 52);
    ctx.fillStyle = ST.roof; ctx.beginPath(); ctx.moveTo(1190, 278); ctx.lineTo(1240, 236); ctx.lineTo(2240, 236); ctx.lineTo(2260, 278); ctx.closePath(); ctx.fill(); ctx.stroke();
    basamak(ctx, 1120, 2300, FL, 4, 45, 28);
    // tekne: kıyıya süzülür ('gitti'de oturur)
    const arr = ramp(t, st.at - .4, tG, E.out3), bump = settle(t, tG, .03, 1.6, 2.2);
    const bx = lerp(260, 640, arr) + bump * 40, by = lerp(812, 846, arr) + Math.sin(t * 1.7) * 3 * (1 - arr);
    // Aristoteles: teknede ayakta (ayakları teknenin içinde), 'ege'de iner ve kumda yürür; 'Hermias'tan hemen önce durur
    const s = 3.1, gyA = 848, x0 = 640 + 60;
    const go = t2 => ramp(t2, tE, tE + .4) * (1 - ramp(t2, tH - .55, tH - .1));
    const yol = K().yol('P018' + st.at, { t0: tE - .2, t1: st.end + 1, x0, dir: 1, s, tip: 'yuru', go });
    const hold = { N: K().rollUp };
    const fA = t < tE ? K().standing(bx + 60, by - 6, s, 1, { sty: STY_ARI, lk: K().LK_GAR, seed: 18, idle: .5, hold }, { ...K().chest })
      : walkerFig(yol(t), gyA, s, 1, { sty: STY_ARI, lk: K().LK_GAR, seed: 18, idle: .5, hold, p: { ...K().chest } });
    const inBoat = t < tE + .35; // iner inmez teknenin önüne geçer
    if (!inBoat) K().boat(ctx, bx, by, 1.0, 1);
    figure(ctx, fA);
    if (inBoat) K().boat(ctx, bx, by, 1.0, 1, { oars: arr < 1, oar: Math.sin(t * 3.2) * .25 });
    // Hermias: en üst basamakta, sola bakar; 'Hermias'ta yakın elini öne uzatır (göğüs altında, avuç aşağı; kollar açılmaz)
    const ext = ramp(t, tH - .15, tH + .55, E.io2);
    const sH = 3.25, fH = K().standing(1340, FL - 4 * 45 + 2, sH, -1, { sty: STY_ARI, lk: K().LK_HER, seed: 19, idle: .45 },
      { shN: .1 + .7 * ext, elN: .2 + .25 * ext, handN: 'flat', shF: .05, elF: .3, head: -.04 + .06 * ext });
    figure(ctx, fH);
  });

  // P019 · yakın · C03 · Hermias'ın yüzü (¾); geçmişi duvarda gölge gibi beliren soluk resim: tezgâhta para sayan genç
  //   C03@kölesiydi: resim belirir (ten serinin kili, saydam; siyah siluet insan yok)
  //   C03@yerine: aynı genç tahtta oturan figüre döner (tezgâh söner, taht belirir; efendinin ölümü gösterilmez)
  //   Ara eylem: C03@bankacının'da Hermias'ın başı duvara döner (göz duvara).
  plan('P019', (ctx, st) => {
    const t = st.t, tK = PE('P019', 0), tY = PE('P019', 1), tB = Wd('C03', 'bankacının');
    baseT(ctx); K().cam(ctx, st, [960, 520, 1.0], [930, 510, 1.06]);
    lightGround(ctx, { x: 700, y: 420, r: 1300 });
    // sıvalı duvar (açık taş) ve alt kuşak
    ctx.fillStyle = '#EADBBE'; ctx.fillRect(-400, -300, 2800, 1100);
    ctx.fillStyle = 'rgba(160,110,70,.14)'; ctx.fillRect(-400, 800, 2800, 600);
    meander(ctx, -400, 2400, 760, 40, 'rgba(122,58,34,.5)');
    // duvardaki geçmiş: soluk kil resim (alfa), 'kölesiydi'de belirir
    const aK = ramp(t, tK - .25, tK + .9, E.io2), aY = ramp(t, tY - .2, tY + .9, E.io2);
    if (aK > 0) {
      const lx = layer('s2mem'); lx.setTransform(ctx.getTransform());
      const s = 6.2, fl = 720;
      // tezgâh (banka masası, trapeza) ve sikkeler: 'yerine'de söner
      const aT = 1 - aY;
      if (aT > 0) {
        lx.globalAlpha = aT; lx.fillStyle = '#A86A3E'; lx.strokeStyle = SK.ink; lx.lineWidth = 2.4;
        lx.fillRect(470, 560, 260, 26); lx.strokeRect(470, 560, 260, 26); lx.fillRect(490, 586, 18, fl - 586); lx.strokeRect(490, 586, 18, fl - 586); lx.fillRect(692, 586, 18, fl - 586); lx.strokeRect(692, 586, 18, fl - 586);
        const cnt = Math.floor((t - tK) * 2.2); // sayılan sikke yığını büyür (yassı elips; halka yok)
        for (let i = 0; i < 3; i++) for (let k = 0; k < 4 + (i === 1 ? Math.max(0, Math.min(5, cnt)) : 0); k++) { lx.fillStyle = '#C89A52'; lx.beginPath(); lx.ellipse(560 + i * 48, 554 - k * 6, 16, 5, 0, 0, TAU); lx.fill(); lx.lineWidth = 1.4; lx.stroke(); }
        lx.globalAlpha = 1;
      }
      // taht ('yerine'de belirir): dolu arkalık, kavisli bacaklar; kimse ölmez, yalnız oturan değişir
      if (aY > 0) { lx.globalAlpha = aY; lx.fillStyle = '#B07848'; lx.strokeStyle = SK.ink; lx.lineWidth = 2.4;
        lx.beginPath(); lx.roundRect(286, 470, 40, 250, 10); lx.fill(); lx.stroke(); lx.fillRect(300, 590, 170, 22); lx.strokeRect(300, 590, 170, 22);
        lx.beginPath(); lx.moveTo(310, 612); lx.quadraticCurveTo(300, 670, 318, fl); lx.lineTo(334, fl); lx.quadraticCurveTo(320, 670, 330, 612); lx.closePath(); lx.fill(); lx.stroke();
        lx.beginPath(); lx.moveTo(450, 612); lx.quadraticCurveTo(470, 670, 452, fl); lx.lineTo(468, fl); lx.quadraticCurveTo(488, 670, 466, 612); lx.closePath(); lx.fill(); lx.stroke(); lx.globalAlpha = 1; }
      // genç: önce kısa iş khitonuyla tabureye oturur, sikke sayar (el yığından tezgâha gider gelir); 'yerine'de himationlu, dik oturan figür
      const sway = Math.sin((t - tK) * 4.2);
      const fSl = K().seated(400, fl, s, 1, { sty: STY_ARI, lk: LK_AZT, seed: 31, idle: .3, ik: { hN: [585 + 22 * sway, 548 - 6 * Math.abs(sway)], hF: [520, 552] } }, { torso: .22, neck: .25, head: .2, handN: 'flat', handF: 'flat' });
      fSl.preArm = (G, J) => { G.drapeCol = '#7A3A22'; lapDrapeY(G, J); };
      const fTh = K().seated(400, fl, s, 1, { sty: STY_ARI, lk: { ...LK_AZT, garment: 'robe', robeCol: '#B26A40', himation: true, himCol: '#E2D0AA' }, seed: 31, idle: .3 }, { torso: -.04, neck: .02, head: 0, shN: .4, elN: 1.0, shF: .3, elF: .9, handN: 'flat', handF: 'flat' });
      fTh.preArm = K().skirt('#B26A40');
      if (aT > 0) figure(lx, { ...fSl, alpha: aT });
      if (aY > 0) figure(lx, { ...fTh, alpha: aY });
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = .62 * aK; ctx.drawImage(LY.s2mem, 0, 0); ctx.restore();
    }
    // Hermias ¾ (yakın): sağda, sola (duvara) bakar; 'bankacının'da baş duvara döner, gözler duvarda kalır. Düz ağız
    const s = 17, x = 1420, look = ramp(t, tB - .2, tB + .7, E.io2);
    const fH = { x, y: 1210, s, dir: -1, sty: STY_ARI, lk: K().LK_HER, seed: 33, idle: .25,
      p: { torso: .02, neck: .06 + .06 * look, head: -.04 + .1 * look, shN: .15, elN: .4, shF: .1, elF: .3, mouthFlat: true, breath: Math.sin((t - st.at) * 1.1) * .6 },
      ik: { fN: [x - 3 * s, 2100, 0], fF: [x + 3 * s, 2100, 0] } };
    fH.head34 = K().h34(K().PAL_HER, { wide: 1.06 });
    figure(ctx, fH);
  });

  // P020 · orta · C04 · Bahçede Aristoteles ve genç bir kadın; iki el, bir çelenk
  //   C04@evlendi: çelenk kadının saçına konur (saçın üst konturu boyunca yatar; başın arkasında halka yok)
  //   Kadın tabureye dik oturur, sola bakar; Aristoteles arkasında ayakta: başının tepesi onun göğüs hizasında, çelengi iki eliyle göğüs hizasında koyar
  //   (kol omuza kalkmaz; karşı karşıya diz dize değme, önünde diz çökme okunmaz).
  //   Ara eylem: C04@kadınla'da kadın başını geriye, ona çevirir; Aristoteles yarım adım yaklaşır.
  plan('P020', (ctx, st) => {
    const t = st.t, tE = PE('P020', 0), tKd = Wd('C04', 'kadınla');
    baseT(ctx); K().cam(ctx, st, [960, 560, 1.0], [975, 560, 1.08]);
    lightGround(ctx, { x: 960, y: 300, r: 1500 }); skyLight(ctx, 640);
    ctx.fillStyle = '#D9BC92'; ctx.fillRect(-400, 640, 2800, 900);
    K().sea(ctx, -400, 2400, 600, 640, t, { n: 10 });
    const FL = 940; K().floor(ctx, FL, '#D2AE82');
    vaseTree(ctx, 330, FL - 4, 1.9, 11, t, { fill: '#B27A4A', reach: 120 });
    vaseTree(ctx, 1660, FL - 4, 2.1, 12, t, { fill: '#B27A4A', reach: 110 });
    const s = 7.0, sW = s * .92, xW = 880, seat = FL - 140;
    ctx.fillStyle = '#9A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
    ctx.fillRect(xW - 70, seat, 170, 16); ctx.strokeRect(xW - 70, seat, 170, 16);
    for (const lx of [xW - 58, xW + 76]) { ctx.fillRect(lx, seat + 16, 12, FL - seat - 16); ctx.strokeRect(lx, seat + 16, 12, FL - seat - 16); }
    const look = ramp(t, tKd - .3, tKd + .4, E.io2) * (1 - ramp(t, tE - .7, tE - .3, E.io2)), put = ramp(t, tE - .55, tE + .3, E.io2), step = ramp(t, tKd - .2, tKd + .6, E.io2);
    const fW = { x: xW, y: seat - 2, s: sW, dir: -1, sty: K().STY_FEM, lk: K().LK_PYT, seed: 21, idle: .35,
      p: { torso: -.02, neck: .02, head: -.04, hipN: 1.5, knN: 1.6, hipF: 1.42, knF: 1.52, handN: 'flat', handF: 'flat', headBack: look > .5, headBackA: .05 },
      ik: { fN: [xW - 20 * sW, FL - 3, 0], fF: [xW - 16 * sW, FL - 3, 0], hN: [xW - 14 * sW, seat - 3 * sW], hF: [xW - 11 * sW, seat - 4 * sW] } };
    fW.preArm = K().skirt(K().LK_PYT.robeCol);
    const { J: JW, M: MW } = joints(ctx, fW);
    const crown = headPt(ctx, JW, MW, [-.8, -14.6]);
    const xA = 1120 - 30 * step;
    const c0 = [xA - 95, FL - 350], c1 = [crown[0], crown[1] + 2], cw = lerp2(c0, c1, put);
    const fA = K().standing(xA, FL, s, -1, { sty: STY_ARI, lk: K().LK_GAR, seed: 22, idle: .4, ik: { hN: [cw[0] - 30, cw[1] + 22], hF: [cw[0] + 32, cw[1] + 24] } },
      { torso: .04 * step + .04 * put, head: .16 + .08 * put, neck: .06, handN: 'fist', handF: 'fist' });
    figure(ctx, fA);
    figure(ctx, fW);
    if (put < 1) s2Wreath(ctx, cw, null, put); else s2Wreath(ctx, null, { J: JW, M: MW });
    // Aristoteles'in elleri çelengin üstünde kalsın (yakın kol kadının başının önünden geçmez: kollar onun arkasında)
  });
  // çelenk (zeytin): kil-okra yapraklar, koyu kontur. Elde: iki el arasında yassı yay; başta: saçın üst konturunu izler (dışa ışınsal açılmaz, başın arkasına taşmaz)
  function s2Wreath(ctx, at, head, put = 0) {
    const leaf = (x, y, a, L) => { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.beginPath(); ctx.ellipse(L / 2, 0, L / 2, L * .2, 0, 0, TAU); ctx.fillStyle = '#8C8240'; ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.3; ctx.stroke(); ctx.restore(); };
    let P;
    if (at) { const w = lerp(64, 46, put); P = []; for (let i = 0; i < 10; i++) { const u = i / 9; P.push([at[0] - w + 2 * w * u, at[1] + 6 - Math.sin(u * PI) * lerp(14, 10, put)]); } }
    else { const { J, M } = head; P = []; for (let i = 0; i < 10; i++) { const u = i / 9; P.push(headPt(ctx, J, M, [lerp(4.0, -6.4, u), lerp(-12.2, -11.0, u) - Math.sin(u * PI) * 2.7])); } }
    ctx.save(); ctx.strokeStyle = '#5A4A22'; ctx.lineWidth = 2.4; ctx.beginPath(); P.forEach((q, i) => i ? ctx.lineTo(...q) : ctx.moveTo(...q)); ctx.stroke(); ctx.restore();
    P.forEach((q, i) => { if (i === 0) return; const d = Math.atan2(q[1] - P[i - 1][1], q[0] - P[i - 1][0]); leaf(q[0], q[1], d + (i % 2 ? .4 : -.4) + (head ? PI : 0), 16); });
  }

  // P021 · ters açı · C05 · Makedon sarayı: genç İskender rulo başında, Aristoteles yanında ayakta
  //   C05@İskender: İskender başını rulodan kaldırır, hocasına bakar (tarafsız: silah, at, harita, fetih imgesi yok)
  //   Ara eylem: C05@çağırdı'da Aristoteles masaya bir rulo daha bırakır, eli iner.
  plan('P021', (ctx, st) => {
    const t = st.t, tI = PE('P021', 0), tC = Wd('C05', 'çağırdı');
    // ters açı: alçak kamera, tavan kirişleri görünür (paralel, kesişmez)
    baseT(ctx); K().cam(ctx, st, [980, 520, 1.0], [960, 540, 1.07]);
    lightGround(ctx, { x: 1100, y: 500, r: 1400 });
    ctx.fillStyle = '#E6D4B2'; ctx.fillRect(-400, -300, 2800, 1200);
    ctx.fillStyle = '#B88A5C'; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4;
    for (let i = 0; i < 6; i++) { const x = -200 + i * 420; ctx.beginPath(); ctx.moveTo(x, -300); ctx.lineTo(x + 120, -300); ctx.lineTo(x + 170, 90); ctx.lineTo(x + 60, 90); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = ST.stoneD; ctx.fillRect(-400, 90, 2800, 46); ctx.strokeRect(-400, 90, 2800, 46);
    for (const x of [380, 1560]) stoaColumn(ctx, x, 140, 900, 70);
    // iki sütun arasında kornişe bütün boyunca tutturulmuş perde (ip yok); etek yumuşak dalga
    const hem = i => 560 + Math.sin(i * 1.7) * 10 + Math.sin(t * .9 + i * 1.3) * 6;
    ctx.fillStyle = '#A8583A'; ctx.beginPath(); ctx.moveTo(440, 150); ctx.lineTo(1500, 150);
    const HP = []; for (let i = 24; i >= 0; i--) HP.push([lerp(440, 1500, i / 24) + Math.sin(t * .9 + i * .65) * 6, hem(i / 2)]);
    HP.forEach(q => ctx.lineTo(...q)); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.3)'; ctx.lineWidth = 1.6; for (let i = 1; i < 12; i++) { const x = lerp(440, 1500, i / 12); ctx.beginPath(); ctx.moveTo(x, 160); ctx.quadraticCurveTo(x + Math.sin(t + i) * 6, 360, x + Math.sin(t * .9 + i * 1.3) * 6, hem(i) - 6); ctx.stroke(); }
    const FL = 930; K().floor(ctx, FL, '#C9A27A');
    const s = 7.2, xI = 1250;
    ctx.fillStyle = '#9A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.fillRect(820, FL - 186, 300, 20); ctx.strokeRect(820, FL - 186, 300, 20);
    for (const lx of [840, 1090]) { ctx.fillRect(lx, FL - 166, 16, 166); ctx.strokeRect(lx, FL - 166, 16, 166); }
    ctx.fillRect(xI - 60, FL - 150, 130, 16); ctx.strokeRect(xI - 60, FL - 150, 130, 16); for (const lx of [xI - 50, xI + 48]) { ctx.fillRect(lx, FL - 134, 12, 134); ctx.strokeRect(lx, FL - 134, 12, 134); }
    K().scrollFlat(ctx, 1000, FL - 196, 190, 34, { n: 3, seed: 21, lw: 2 });
    const add2 = ramp(t, tC - .3, tC + .5, E.io2), back = ramp(t, tC + .7, tC + 1.4, E.io2);
    if (add2 >= .95) K().scrollFlat(ctx, 905, FL - 194, 70, 14, { lines: false, lw: 1.6 });
    // İskender: sağda tabureye oturur, sola (masaya) bakar; 'İskender'de başını kaldırır
    const up = ramp(t, tI - .15, tI + .55, E.io2);
    const sI = s * .9, fI = { x: xI, y: FL - 152, s: sI, dir: -1, sty: STY_ARI, lk: { ...K().LK_ISK, hairPts: HAIR_KAT, hair: null }, seed: 24, idle: .35,
      p: { torso: .3 - .22 * up, neck: .35 - .3 * up, head: .3 - .38 * up, hipN: 1.55, knN: 1.62, hipF: 1.45, knF: 1.55, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [xI - 21 * sI, FL - 3, 0], fF: [xI - 17 * sI, FL - 3, 0], hN: [1072, FL - 200], hF: [1100, FL - 204] } };
    fI.preArm = K().skirt(K().LK_ISK.robeCol);
    // Aristoteles: solda ayakta, sağa bakar; 'çağırdı'da masaya bir rulo bırakır, sonra kol yanına iner
    const xA = 640, pA = { ...K().chest, shF: .05, elF: .3, head: .08 };
    const fA = K().standing(xA, FL, s, 1, { sty: STY_ARI, lk: K().LK_GAR, seed: 25, idle: .45, hold: { N: add2 < .95 ? K().rollUp : null } }, back < 1 ? pA : { ...pA, shN: .05, elN: .25, handN: 'flat' });
    if (add2 > 0 && back < 1) fA.ik.hN = lerp2(lerp2([xA + 60, FL - 400], [900, FL - 200], add2), [xA + 40, FL - 300], back); // göğüsten masaya
    figure(ctx, fA); figure(ctx, fI);
  });

  // P022 · geniş · C06 · Ulak; Atarneus'ta boş taht, rüzgârda perde
  //   C06@öldürülmüştü: tahtın gölgesi zeminde uzar (ölüm gösterilmez; devrilmiş kupa yok)
  //   Ara eylem: C06@haber'de ulak durur ve başını öne eğer (eğilme yok: yalnız baş); C06@hermias'ta perdeler rüzgârla şişer.
  //   Haç/darağacı yok: tahtın arkalığı dolu pano; perdeler bütün korniş boyunca; asılı ip, tek direk + kiriş yok.
  plan('P022', (ctx, st) => {
    const t = st.t, tH = Wd('C06', 'haber'), tHe = Wd('C06', 'hermias'), tO = PE('P022', 0);
    baseT(ctx); K().cam(ctx, st, [960, 540, 1.0], [1000, 560, 1.06]);
    lightGround(ctx, { x: 1200, y: 400, r: 1500 });
    ctx.fillStyle = ST.inner; ctx.fillRect(-400, 120, 2800, 760);
    const FL = 880;
    for (let i = 0; i < 6; i++) stoaColumn(ctx, 80 + i * 360, 180, FL, 66);
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.fillRect(-400, 120, 2800, 62); ctx.strokeRect(-400, 120, 2800, 62);
    const gust = ramp(t, tHe - .3, tHe + 1.2, E.io2);
    for (const [x0, x1, ph] of [[1170, 1480, 0], [1530, 1840, 1.7]]) {
      const bl = (v, i) => (Math.sin(t * 1.3 + i * .8 + ph) * 12 + 30 * gust * Math.sin(t * 2.1 + i + ph)) * v - 40 * gust * v;
      const HP = []; for (let i = 20; i >= 0; i--) HP.push([lerp(x0, x1, i / 20) + bl(1, i / 2), 700 + Math.sin(i * 1.05 + ph) * 8]);
      ctx.fillStyle = '#B86848'; ctx.beginPath(); ctx.moveTo(x0, 182); ctx.lineTo(x1, 182); HP.forEach(q => ctx.lineTo(...q)); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.stroke();
      ctx.strokeStyle = 'rgba(14,9,7,.28)'; ctx.lineWidth = 1.6; for (let i = 1; i < 10; i++) { const x = lerp(x0, x1, i / 10); ctx.beginPath(); ctx.moveTo(x, 190); ctx.quadraticCurveTo(x + bl(.5, i), 450, x + bl(1, i), 692); ctx.stroke(); }
    }
    K().floor(ctx, FL, '#D2AE82');
    // boş taht zeminde: dolu arkalık pano, kavisli bacak, ayak taburesi. Gölge zeminde sola uzar ('öldürülmüştü')
    const tx = 860, ty = FL, L = lerp(140, 560, ramp(t, tO - .2, tO + 1.6, E.io2));
    ctx.fillStyle = 'rgba(90,50,26,.3)'; ctx.beginPath(); ctx.moveTo(tx - 124, ty + 2); ctx.lineTo(tx + 112, ty + 2); ctx.lineTo(tx + 60 - L * .7, ty + 70); ctx.lineTo(tx - 170 - L, ty + 70); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#A86A3E'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(tx - 120, ty - 150); ctx.lineTo(tx - 126, ty - 380); ctx.quadraticCurveTo(tx - 110, ty - 420, tx - 60, ty - 410); ctx.lineTo(tx - 54, ty - 150); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(tx - 130, ty - 170, 260, 34, 8); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(tx - 54, ty - 250); ctx.quadraticCurveTo(tx + 40, ty - 262, tx + 110, ty - 236); ctx.lineTo(tx + 116, ty - 170); ctx.lineTo(tx + 96, ty - 170); ctx.lineTo(tx + 92, ty - 222); ctx.quadraticCurveTo(tx + 20, ty - 238, tx - 54, ty - 228); ctx.closePath(); ctx.fill(); ctx.stroke();
    for (const lx of [tx - 110, tx + 92]) { ctx.beginPath(); ctx.moveTo(lx, ty - 136); ctx.quadraticCurveTo(lx - 14, ty - 70, lx + 4, ty); ctx.lineTo(lx + 22, ty); ctx.quadraticCurveTo(lx + 8, ty - 70, lx + 20, ty - 136); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = '#7A3A22'; ctx.fillRect(tx - 112, ty - 160, 224, 10);
    ctx.fillStyle = '#A86A3E'; ctx.fillRect(tx + 140, ty - 28, 110, 28); ctx.strokeRect(tx + 140, ty - 28, 110, 28);
    // ulak: soldan yürüyerek gelir, 'haber'de durur, başını öne eğer; tahttan uzakta kalır
    const s = 3.6, gy = FL + 70;
    const yol = K().yol('P022' + st.at, { t0: st.at - 1.2, t1: st.end + 1, x0: 30, dir: 1, s, tip: 'yuru', go: t2 => 1 - ramp(t2, tH - .35, tH + .15) });
    const bow = ramp(t, tH + .1, tH + .8, E.io2);
    figure(ctx, walkerFig(yol(t), gy, s, 1, { sty: STY_ARI, lk: K().LK_ULK, seed: 27, idle: .4, p: { head: .22 * bow, neck: .1 * bow, mouthFlat: true } }));
  });
})();
