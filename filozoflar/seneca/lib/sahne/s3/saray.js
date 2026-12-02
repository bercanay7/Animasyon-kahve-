// SARAY seti, SAHİP-3: P044, P045, P046, P063. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.*; SAHİP-3 ortakları: window.s3_ortak (banyo.js).
// Yetişkin Neron yalnız gölgede ya da elinde (yüz yok, gülümseme yok). Sorgu: masa yok, tepeden ışık konisi yok, zincir belirsiz. Kalabalık sırasız.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR, STY = SEN.STY_FR;
  const night = (ctx, a) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(28,24,40,${a})`; ctx.globalCompositeOperation = 'multiply'; ctx.fillRect(0, 0, CW, CH); ctx.restore(); };

  // P044 · geniş · F01 · Saray gece: Neron'un penceresinde ışık (duvar panosu olarak açılır)
  //   F01@nasıl: ışık söner. İlk saniyeden: kamera içeri iter, bulutlar kayar, pencere ışığı titrer.
  const P44 = { x0: 120, y0: 90, x1: 1800, y1: 990 };
  plan('P044', (ctx, st) => {
    const t = st.t, tN = PE('P044', 0), off = ramp(t, tN - .05, tN + .7, E.io2);
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(960, 1010, E.sine(st.p)), lerp(540, 500, E.sine(st.p)), lerp(1.0, 1.12, E.io2(st.p)));
    const { x0, y0, x1, y1 } = P44;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#3E4658'); g.addColorStop(.7, '#6A6E78'); g.addColorStop(1, '#4C4A4C'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    { const r = rng(44); ctx.fillStyle = 'rgba(150,156,170,.35)'; for (let i = 0; i < 7; i++) { const cx = x0 + ((r() * 2000 + t * (10 + r() * 8)) % 2000) - 100, cy = 150 + r() * 220; ctx.beginPath(); ctx.ellipse(cx, cy, 120 + r() * 120, 12 + r() * 8, 0, 0, TAU); ctx.fill(); } }
    // Palatin: alçak tepe, üstünde iki katlı saray, revak; üst katta tek yanan pencere
    ctx.fillStyle = '#3A3A36'; ctx.beginPath(); spline(ctx, [[x0, 820], [500, 760], [1000, 740], [1500, 770], [x1, 800]], false, .8); ctx.lineTo(x1, y1); ctx.lineTo(x0, y1); ctx.fill();
    SEN.brushRect(ctx, 520, 470, 900, 290, '#8E8676', 441, { dens: .4 }); SEN.brushRect(ctx, 720, 330, 500, 150, '#9A9282', 442, { dens: .4 });
    ctx.fillStyle = '#5A4A3E'; ctx.beginPath(); ctx.moveTo(500, 470); ctx.lineTo(970, 430); ctx.lineTo(1440, 470); ctx.fill(); ctx.beginPath(); ctx.moveTo(705, 330); ctx.lineTo(970, 300); ctx.lineTo(1235, 330); ctx.fill();
    for (let i = 0; i < 16; i++) { ctx.fillStyle = 'rgba(40,36,34,.65)'; ctx.fillRect(545 + i * 54, 620, 30, 140); }
    for (let i = 0; i < 6; i++) { ctx.fillStyle = '#3E3A36'; ctx.fillRect(760 + i * 76, 380, 22, 36); }
    const wx = 1140, wy = 378, fl = (1 - off) * (.85 + .15 * Math.sin(t * 9) * Math.sin(t * 5.3));
    ctx.fillStyle = mixCol('#3E3A36', '#F4C46A', fl); ctx.fillRect(wx, wy, 26, 40);
    if (fl > .02) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, wx + 13, wy + 20, 90, `rgba(255,180,90,${(.35 * fl).toFixed(3)})`); ctx.restore(); }
    ctx.restore();
    ctx.save(); ctx.fillStyle = F.red; ctx.beginPath(); ctx.rect(-600, -600, 3200, 2400); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
    SEN.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, F.cream, 3, 301);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, F.blackL, 5, 305); SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, F.ochre, 3, 309);
  });

  // P045 · orta · F02 · Sorgu: sanık konuşur (yüzü görünmez: gözü kapalı, başı eğik), muhafızlar
  //   F02@komplo: muhafızlar bir adım yaklaşır (walkScene; ayak kaymaz). F02@adını: sanık başını kaldırır.
  //   Sorgulayan yok; duvarda tahttaki Neron'un gölgesi (gölge, yüz yok). Masa yok, tepeden ışık konisi yok; bilekler arası zincir ince ve belirsiz.
  const S_FL = 860, S_DADO = 760;
  plan('P045', (ctx, st) => {
    const t = st.t, tK = PE('P045', 0), tA = PE('P045', 1);
    baseT(ctx); camAt(ctx, lerp(960, 1000, E.sine(st.p)), lerp(560, 555, E.sine(st.p)), lerp(1.08, 1.14, E.sine(st.p)));
    SEN.frescoWall(ctx, 'S3S', { dado: S_DADO, base: S_FL, top: 120, phase: -150, mod: [['red', 560], ['vista', 160], ['red', 560], ['ochre', 220]] });
    O.floor(ctx, S_FL, 9);
    // tahttaki Neron'un gölgesi (sağda, duvarda): oturur, kollar kucakta
    const fN = { x: 1500, y: 540, s: 7.2, dir: -1, lk: SEN.LK_NER_A, still: true, p: O.flat({ torso: .04, neck: .06, head: .02, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const { J, M } = joints(ctx, fN), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .7)); fN.ik = { hN: [th[0] - 6, th[1] - 10], hF: [th[0] + 12, th[1] - 8] }; }
    O.shadow(ctx, fN, { a: .42, blur: 4, col: '#2A0E08', extra: c => { c.fillStyle = '#000'; c.fillRect(1430, 560, 150, 24); c.fillRect(1560, 440, 22, 250); c.fillRect(1440, 584, 14, 120); c.fillRect(1560, 584, 14, 120); } });
    night(ctx, .25);
    SEN.lampStand(ctx, 260, S_FL + 10, 340, t, 1.15);
    // sanık: ortada, sağa (gölgeye) bakar; başı eğik, gözü kapalı; bilekler önde bir arada
    const up = ramp(t, tA - .1, tA + .7, E.io2), talk = Math.sin(t * 7) * .02 * ramp(t, tA, tA + .3);
    const fD = { x: 960, y: S_FL - 48 * 5.6 + 4, s: 5.6, dir: 1, sty: STY, lk: { ...SEN.LK_DO2, garment: 'short', khiton: { col: '#3E3628', edge: 1.1 }, himation: false }, seed: 451, idle: .5,
      p: O.flat({ torso: .1 - .06 * up, neck: .4 - .38 * up + talk, head: .25 - .22 * up, blink: 1 }), ik: { fN: [972, S_FL - 3, 0], fF: [944, S_FL - 3, 0] } };
    { const { J, M } = joints(ctx, fD), hip = jointPt(ctx, M, J.hip); fD.ik.hN = [hip[0] + 34, hip[1] - 22]; fD.ik.hF = [hip[0] + 28, hip[1] - 18]; }
    figure(ctx, fD);
    { const { J, M } = joints(ctx, fD), a = jointPt(ctx, M, J.AN.wr), b = jointPt(ctx, M, J.AF.wr); ctx.strokeStyle = 'rgba(60,56,50,.7)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo((a[0] + b[0]) / 2, Math.max(a[1], b[1]) + 22, ...b); ctx.stroke(); }
    // muhafızlar: arkada solda iki asker; 'komplo'da bir adım yaklaşır
    const go = ramp(t, tK - .1, tK + 1.3, E.lin);
    for (const [x0, sd, sc, lag] of [[560, 452, 5.4, 0], [700, 453, 5.7, .25]]) {
      const g = clamp(go * 1.3 - lag), x = x0 + 110 * E.io2(g);
      let gj = null; O.walk(ctx, x, S_FL, sc, t, 1, { lk: SEN.LK_CEN, seed: sd, stand: 1 - Math.sin(PI * g), dist: x, p: { handN: 'fist', shN: .05, elN: .25, shF: .05, elF: .25 }, onJoints: (J, M) => { gj = [J, M]; } });
      if (gj) O.plume(ctx, gj[0], gj[1]); // dolu sorguç (ışınsal kazıma 'taç/hale' okunuyordu)
    }
  });

  // P046 · yakın · F03 · Neron'un eli bir mührü kaldırır
  //   El ilk saniyeden yavaş kalkar; F03@kılıçla: mühür basılır (hızlı iniş), kalkınca iz koyu (kan gibi değil: koyu kahve, köşeli).
  plan('P046', (ctx, st) => {
    const t = st.t, tK = PE('P046', 0);
    baseT(ctx); camAt(ctx, lerp(940, 960, E.sine(st.p)), lerp(560, 550, E.sine(st.p)), lerp(1.0, 1.05, E.sine(st.p)));
    // masa: koyu ceviz (kehribar değil: Seneca'nın masası değil); üstünde kapalı emir tableti
    SEN.brushRect(ctx, -200, -200, 2400, 1500, '#4A3426', 461, { dens: .8 });
    { const r = rng(46); ctx.strokeStyle = 'rgba(30,18,10,.35)'; ctx.lineWidth = 3; for (let i = 0; i < 16; i++) { const y = -100 + i * 80 + r() * 30; ctx.beginPath(); ctx.moveTo(-200, y); ctx.bezierCurveTo(500, y + 30, 1300, y - 30, 2200, y + 10); ctx.stroke(); } }
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 700, 450, 900, 'rgba(255,214,150,.6)'); ctx.restore();
    ctx.fillStyle = 'rgba(20,10,4,.4)'; ctx.fillRect(560, 470, 760, 470);
    ctx.fillStyle = '#9C7A52'; ctx.fillRect(540, 450, 760, 460); ctx.strokeStyle = '#3A2614'; ctx.lineWidth = 4; ctx.strokeRect(540, 450, 760, 460);
    ctx.fillStyle = '#6E5236'; ctx.fillRect(540, 900, 760, 22);
    ctx.strokeStyle = '#5A3E26'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(560, 680); ctx.lineTo(1280, 680); ctx.stroke(); // bağ ipi
    // mühür balmumu (koyu kahve) ve iz
    const down = ramp(t, tK - .18, tK + .05, E.in2), upA = ramp(t, tK + .6, tK + 1.6, E.io2), pressed = t > tK;
    ctx.fillStyle = '#3A2418'; ctx.beginPath(); ctx.ellipse(920, 680, 74, 60, 0, 0, TAU); ctx.fill();
    if (pressed) { ctx.strokeStyle = 'rgba(20,10,6,.9)'; ctx.lineWidth = 4; ctx.strokeRect(886, 652, 68, 56); ctx.fillStyle = '#2A1810'; ctx.fillRect(898, 664, 44, 32); ctx.fillStyle = '#4A3020'; ctx.fillRect(906, 668, 10, 24); ctx.fillRect(922, 674, 14, 14); }
    // el: ön kol sağ üstten (koyu toga), yumruk mühürlüğü tutar. Yavaş kalkar, 'kılıçla'da basar, sonra kalkar
    const hover = ramp(t, st.at, tK - .25, E.io2), y = 680 - 60 - lerp(120, 260, hover) * (1 - down) - 220 * upA, x = 920 + 30 * (1 - down) + 40 * upA;
    ctx.fillStyle = 'rgba(20,10,4,.35)'; ctx.beginPath(); ctx.ellipse(x + 40, 690 + (680 - y) * .1, 90 - (680 - y) * .1, 40, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#5A4A3A'; ctx.strokeStyle = '#1C120C'; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(x - 30, y + 2, 60, 58); ctx.fill(); ctx.stroke();
    // ön kol (sağ üstten, kadraj dışına; koyu ten, üstte toga kolluğu) ve yumruk (dört parmak boğumu, üstte başparmak)
    { const ang = Math.atan2(-1, 1.5), ux = [Math.cos(ang), Math.sin(ang)], nx = [-ux[1], ux[0]], w0 = [x + 30, y - 40], P = (d, w) => [w0[0] + ux[0] * d + nx[0] * w, w0[1] + ux[1] * d + nx[1] * w];
      ctx.fillStyle = STY.fill; ctx.strokeStyle = '#120C09'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(...P(0, -40)); ctx.lineTo(...P(900, -70)); ctx.lineTo(...P(900, 70)); ctx.lineTo(...P(0, 40)); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#2E2430'; ctx.beginPath(); ctx.moveTo(...P(260, -62)); ctx.lineTo(...P(900, -86)); ctx.lineTo(...P(900, 86)); ctx.lineTo(...P(260, 62)); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = STY.cut; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(...P(30, -30)); ctx.quadraticCurveTo(...P(40, 0), ...P(30, 30)); ctx.stroke(); }
    ctx.fillStyle = STY.fill; ctx.strokeStyle = '#120C09'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x - 52, y - 50, 104, 86, 30); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = STY.cut; ctx.lineWidth = 2.6; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(x - 50 + k * 30 + 26, y + 34); ctx.lineTo(x - 50 + k * 30 + 26, y + 10); ctx.stroke(); }
    ctx.fillStyle = STY.fill; ctx.strokeStyle = '#120C09'; ctx.beginPath(); ctx.ellipse(x - 30, y - 50, 34, 16, -.3, 0, TAU); ctx.fill(); ctx.stroke();
  });

  // P063 · orta · G01 · Roma sokağı: kadınlar ve adamlar fısıldaşır; uzakta Paulina'nın evi
  //   Fısıltı sözcük sözcük yayılır: 'söylenti' (öbek 1 eğilir) → G01@korktuğu (öbek 2 döner) → 'şanını' (öbek 3) → 'hayatın' (biri uzaktaki eve bakar).
  //   G01@yenildi: uzaktaki evin kapısı kapanır. Öbekler arası boşluk; iki yüz değmez (aralık ≥ bir baş).
  plan('P063', (ctx, st) => {
    const t = st.t, tS = Wd('G01', 'söylenti'), tK = PE('P063', 0), tSa = Wd('G01', 'şanını'), tH = Wd('G01', 'hayatın'), tY = PE('P063', 1);
    baseT(ctx); camAt(ctx, lerp(920, 1000, E.sine(st.p)), lerp(560, 550, E.sine(st.p)), lerp(1.0, 1.05, E.sine(st.p)));
    // gök ve cepheler (fresk sokak manzarası, açık)
    ctx.fillStyle = '#C8CCC0'; ctx.fillRect(-300, -300, 2600, 900);
    const blds = [[-200, 180, 420, F.creamD], [210, 120, 360, F.ochreL], [560, 220, 300, F.cream], [850, 150, 380, F.creamD], [1220, 260, 260, F.ochreL], [1470, 300, 600, F.cream]];
    blds.forEach(([x, y, w, c], i) => { SEN.brushRect(ctx, x, y, w, 820 - y, c, 630 + i, { dens: .4 }); ctx.fillStyle = '#8E5538'; ctx.fillRect(x - 10, y - 16, w + 20, 18);
      for (let k = 0; k < Math.floor(w / 90); k++) { ctx.fillStyle = '#5A4A3A'; ctx.fillRect(x + 30 + k * 90, y + 50, 26, 40); } });
    // Paulina'nın evi (uzakta, sağda): kapı 'yenildi'de kapanır
    const dc = ramp(t, tY - .2, tY + .6, E.io2), dX = 1700, dY = 560;
    ctx.fillStyle = '#2E3236'; ctx.fillRect(dX, dY, 90, 260); ctx.fillStyle = '#5A4030'; const lw = 45 * (.25 + .75 * dc); ctx.fillRect(dX, dY, lw, 260); ctx.fillRect(dX + 90 - lw, dY, lw, 260);
    brushLineSafe(ctx, dX - 14, dY - 16, 118);
    O.floor(ctx, 820, 63);
    // öbekler (farklı derinlik ve ölçek; sıra yok)
    const lean = (t0) => ramp(t, t0 - .1, t0 + .8, E.io2);
    const L1 = lean(tS) * 1.4, L2 = lean(tK) * 1.4, L3 = lean(tSa) * 1.4, L4 = lean(tH);
    const tD = Wd('G01', 'dolaşıyor'), tKo = Wd('G01', 'kocasıyla'), tI = Wd('G01', 'istedi'), tT = Wd('G01', 'tatlılığına');
    const fem = (robe, him) => ({ ...SEN.LK_PAU, robeCol: robe, himCol: him });
    const man = (lk, col) => ({ ...lk, garment: 'robe', himation: true, robeCol: col, himCol: '#3E3A30' });
    const P = [
      // [x, s, dir, lk, sty, seed, neck, head]. Öbek içi aralık ≥ iki baş; bir kişi eğilip fısıldar, öteki önüne bakar (yüz yüze yapışma yok)
      [230, 5.9, 1, fem('#4A5236', '#6A4632'), STY, 631, .26 * L1, .12 * L1],
      [470, 5.6, -1, fem('#5A3A2A', '#7A6A4A'), STY, 632, -.05 * L1, -.04 * L1],
      [800, 4.2, 1, man(SEN.LK_DO1, '#3A3228'), STY, 633, .04 + .14 * L2, .05 * L2],
      [990, 4.0, -1, fem('#3F4434', '#7A5A3A'), STY, 634, .24 * L2, .1 * L2],
      [1260, 5.1, 1, man(SEN.LK_DO2, '#33302A'), STY, 635, .22 * L3, .08 * L3],
      [1470, 4.9, -1, man(SEN.LK_DO1, '#423628'), STY, 636, .02 - .1 * L3, 0],
      [1640, 3.5, 1, fem('#4E4436', '#5A3A2A'), STY, 637, -.08 * L4, -.06 * L4], // 'hayatın'da başını kaldırıp eve bakar
    ];
    const y0 = 940;
    P.sort((a, b) => a[1] - b[1]);
    for (const [x, s, dir, lk, sty, sd, nk, hd] of P) {
      const yy = y0 - (5.9 - s) * 75, f = { x, y: yy - 48 * s + 4, s, dir, sty, lk, seed: sd, idle: .7, p: O.flat({ torso: .03 + nk * .3, neck: .04 + nk, head: hd }), ik: { fN: [x + 10 * dir, yy - 3, 0], fF: [x - 12 * dir, yy - 3, 0] } };
      { const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), q = sd % 3; f.ik.hN = q ? [sh[0] + 22 * dir, sh[1] + 58] : [sh[0] + 6 * dir, sh[1] + 92]; f.ik.hF = [sh[0] + (q === 1 ? 14 : 2) * dir, sh[1] + 88]; }
      // (el çeneye kaldırılınca iki el birleşip 'dua eden eller' okundu: el kaldırma yok, fısıltı eğilme ve yürüyüşle)
      figure(ctx, f);
    }
    // söylentiyi taşıyanlar (izleyici okuması: plan durağandı): öbekten öbeğe yürürler (walkScene, ayak kaymaz)
    const W1 = ramp(t, tD, tK - .3, E.io2), W2 = ramp(t, tKo, tI + .3, E.io2), W3 = ramp(t, tT - .6, tY - .1, E.io2);
    const st1 = 1 - Math.sin(PI * W1), st2 = 1 - Math.sin(PI * W2), st3 = 1 - Math.sin(PI * W3);
    O.walk(ctx, lerp(90, 650, W1), 945, 5.5, t, 1, { lk: fem('#6A5A3A', '#4A3A2A'), seed: 638, stand: st1, dist: lerp(90, 650, W1) });
    O.walk(ctx, lerp(900, 1150, W2), 905, 4.5, t, 1, { lk: man(SEN.LK_DO2, '#4A3C30'), seed: 639, stand: st2, dist: lerp(900, 1150, W2) });
    // 'tatlılığına'da tek kadın eve yürür; 'yenildi'de kapı arkasından kapanır
    void st3;
  });
  function brushLineSafe(ctx, x, y, w) { SEN.brushRect(ctx, x, y, w, 16, F.ochre, 641, { strokes: false }); }
})();
