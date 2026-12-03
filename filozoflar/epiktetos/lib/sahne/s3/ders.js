// DERS seti, SAHİP-3: P063, P064, P065, P066, P067. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar window.S3 (kaynak.js) ve epk.js'ten (sceneC, longDrape, stool, clayLamp…).
// Görüntü kuralı: Epiktetos'un kendi cümlelerinde (G10–G15) bacak görünmez: himation ayak bileğine dek örter, kadraj ayakları keser; yalnız yüz ve kandil.
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  // yaşlı Epiktetos oturur (sceneB'nin pozu): o = {x, fl, s, dir, talk, hand(kn, sh) → el hedefi, head, neck, lean, handN}
  S3.epk = (ctx, t, o) => {
    const s = o.s, dir = o.dir || 1, ex = o.x, fl = o.fl, ey = fl - 27 * s;
    const fE = { x: ex, y: ey, s, dir, sty: STY_EPK, lk: LK_EPK, seed: 3, idle: .5, extra: longDrape(LK_EPK.himCol), alpha: o.alpha,
      p: { torso: .06 + (o.lean || 0), neck: .08 + (o.neck || 0), head: .1 + (o.head || 0), hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: o.handN || 'flat', handF: 'flat', mouthOpen: o.talk || 0, mouthFlat: !(o.talk > 0), blink: o.blink },
      ik: { fN: [ex + 26 * s * dir, fl - 3, 0], fF: [ex + 25.4 * s * dir, fl - 3, 0] } };
    const { J, M } = joints(ctx, fE); const kn = jointPt(ctx, M, J.LN.knee), sh = jointPt(ctx, M, J.shoulder);
    fE.ik.hN = o.hand ? o.hand(kn, sh) : [kn[0] - 30 * dir * s / 6.6, kn[1] - 18 * s / 6.6];
    fE.ik.hF = [kn[0] - 52 * dir * s / 6.6, kn[1] - 10 * s / 6.6]; // uzak el kucakta (taburenin altına sarkmaz)
    if (o.stool !== false) stool(ctx, ex - 10 * dir, fl, 150 * s / 6.6, 27 * s - 10);
    figure(ctx, fE);
    // Fable [7]: himation yere dek iner; diz önünden zemine etek, alt bacak ve ayaklar görünmez (G10–G15 görüntü kuralı)
    const X = d => kn[0] + d * s * dir, flY = fl + 12;
    ctx.save(); ctx.beginPath(); ctx.moveTo(X(-7), kn[1] + 1.5 * s); ctx.quadraticCurveTo(X(-1), kn[1] - 3.4 * s, X(4.8), kn[1] - 1.2 * s);
    ctx.quadraticCurveTo(X(9.5), lerp(kn[1], flY, .5), X(17.5), flY + 3); ctx.lineTo(X(-12), flY + 3); ctx.quadraticCurveTo(X(-11), lerp(kn[1], flY, .5), X(-7), kn[1] + 1.5 * s); ctx.closePath();
    ctx.fillStyle = LK_EPK.himCol; ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.stroke(); ctx.clip();
    ctx.strokeStyle = 'rgba(201,112,63,.45)'; ctx.lineWidth = 2.4; for (let i = 0; i < 5; i++) { const x0 = X(-4 + i * 3.2); ctx.beginPath(); ctx.moveTo(x0, kn[1] + 1 * s); ctx.quadraticCurveTo(x0 + dir * (1 + i) * s * .4, lerp(kn[1], flY, .55), x0 + dir * (1.5 + i * 1.1) * s, flY); ctx.stroke(); }
    ctx.restore();
    return { kn, sh, head: headPt(ctx, J, M, [2, -6]) };
  };
  S3.cane = (ctx, a, b, w = 9, hi = 0) => { ctx.save(); ctx.lineCap = 'round'; for (const [lw, col] of [[w + 3, SK.ink], [w, '#5A2C16']]) { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); }
    if (hi > 0) { ctx.strokeStyle = `rgba(255,214,150,${(.7 * hi).toFixed(3)})`; ctx.lineWidth = w * .35; ctx.beginPath(); ctx.moveTo(...lerp2(a, b, .2)); ctx.lineTo(...lerp2(a, b, .95)); ctx.stroke(); } ctx.restore(); };
  const talkAt = (t, a, b) => (t > a && t < b ? Math.max(0, .18 + .14 * Math.sin(t * 7.3) * Math.sin(t * 2.1)) : 0);
  // öğrenci (oturan, dik): x, fl, s, dir, i
  S3.genc = (ctx, t, x, fl, s, dir, i, o = {}) => {
    const f = { x, y: fl - 27 * s, s, dir, sty: STY_EPK, lk: { ...lkGenc(i), noBand: true }, seed: 20 + i, idle: .6, extra: drape(lkGenc(i).himCol), alpha: o.alpha,
      p: { torso: o.torso ?? .04, neck: .06, head: o.head ?? 0, hipN: 1.5, knN: 1.55, hipF: 1.45, knF: 1.5, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [x + 25 * s * dir, fl - 3, 0], fF: [x + 24 * s * dir, fl - 3, 0] } };
    const { J, M } = joints(ctx, f); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
    f.ik.hN = lerp2(hip, kn, .7).map((v, k) => v - (k ? 14 * s / 5.6 : 0)); f.ik.hF = lerp2(hip, kn, .5);
    if (o.stool !== false) stool(ctx, x - 6 * dir, fl, 130 * s / 6, 27 * s - 10);
    figure(ctx, f);
  };

  // P063 · orta · G10 · Yaşlı Epiktetos ders odasında; bacak görünmez (khiton/himation + kadraj)
  //   G10@birkaç: Epiktetos konuşur, eli kalkar · G10@söylemeden: susar, el iner, baş hafif eğilir
  plan('P063', (ctx, st) => {
    const t = st.t, tB = PE('P063', 0), tS = PE('P063', 1), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(920, 960, u), 430, lerp(1.3, 1.36, u));
    epkGlaze(ctx, { x: 820, y: 460, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, 900);
    ctx.fillStyle = 'rgba(214,170,120,.30)'; ctx.fillRect(1120, 250, 150, 120); ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(1120, 250, 150, 120); // pencere (tek dikmesiz)
    const g = ramp(t, tB - .2, tB + .6, E.io2) * (1 - ramp(t, tS - .1, tS + .7, E.io2)), hd = ramp(t, tS, tS + .9, E.io2);
    S3.cane(ctx, [460, 896], [520, 430]);
    S3.epk(ctx, t, { x: 640, fl: 900, s: 8.2, talk: talkAt(t, tB - .3, tS + .1), head: .12 * hd, neck: .05 * hd, handN: g > .5 ? 'open' : 'flat',
      hand: (kn, sh) => lerp2([kn[0] - 36, kn[1] - 22], [sh[0] + 150, sh[1] + 90], g) });
    // öğrenciler sağda dinler (biri oturur, biri sırada); saf değil: yükseklik ve duruş farklı
    S3.genc(ctx, t, 1420, 900, 7.2, -1, 1, { head: -.04 });
    S3.genc(ctx, t, 1700, 900, 6.6, -1, 2, { torso: .12, head: .08 });
  }, { mb: 4 });

  // P064 · geniş · G11 · Duvardaki Sokrates frizi aydınlanır
  //   G11@Sokrates: friz aydınlanır · G11@isteyerek: frizdeki hücre kapısı açık (Sokrates oturmaya devam eder) · ara: G11@anıyor Epiktetos başını frize kaldırır
  const LK_SOK = { rf: true, smooth: true, noBand: true, beard: 'long', old: true, hairPts: HAIR_BALD, hairCol: '#4A3A32', noCurls: true, garment: 'robe', himation: true, robeCol: '#C9703F', himCol: '#A24E2B', noHemBand: true };
  plan('P064', (ctx, st) => {
    const t = st.t, tS = PE('P064', 0), tI = PE('P064', 1), tA = Wd('G11', 'anıyor'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(960, 940, u), lerp(540, 500, u), lerp(1.0, 1.06, u));
    epkGlaze(ctx, { x: 960, y: 420, r: 1400 }); epkFloor(ctx, 900);
    // friz: koyu sır zeminde kırmızı figür (vazo frizi), meander çerçeve; 'Sokrates'te aydınlanır
    const fx = 520, fy = 120, fw = 880, fh = 380, lit = ramp(t, tS - .1, tS + .7, E.io2), open = ramp(t, tI - .15, tI + .7, E.io2);
    S3.panel(ctx, fx, fy, fw, fh, 960, 560, 1.85, c => {
      c.fillStyle = SK.glazeL; c.fillRect(-400, -400, 2800, 2000);
      meander(c, 380, 1540, 300, 34, 'rgba(201,112,63,.85)'); c.fillStyle = SK.clayD; c.fillRect(380, 820, 1160, 30);
      // hücre: kapı kasası sağda; kapı kanadı 'isteyerek'te açılır (dışarısı açık krem)
      const dx = 1180, dy = 430, dw = 200, dh = 390;
      c.fillStyle = SK.groundL; c.fillRect(dx, dy, dw, dh);
      const lw = dw * Math.cos(open * PI * .46); c.fillStyle = SK.clayD; c.fillRect(dx, dy, lw, dh); c.strokeStyle = SK.ink; c.lineWidth = 3; c.strokeRect(dx, dy, lw, dh);
      for (let k = 1; k < 3; k++) { c.beginPath(); c.moveTo(dx + lw * k / 3, dy + 8); c.lineTo(dx + lw * k / 3, dy + dh - 8); c.stroke(); }
      c.strokeStyle = SK.clay; c.lineWidth = 12; c.strokeRect(dx - 6, dy - 6, dw + 12, dh + 6);
      // Sokrates: kel, uzun sakallı, oturur; kapıya bakar ama kalkmaz
      stool(c, 760, 820, 130, 160, SK.clay, SK.clayD);
      figure(c, { x: 770, y: 820 - 27 * 5.8, s: 5.8, dir: 1, sty: STY_EPK, lk: LK_SOK, seed: 44, idle: .5, extra: drape('#A24E2B'),
        p: { torso: .04, neck: .04, head: -.04 + .06 * open, hipN: 1.5, knN: 1.55, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', mouthFlat: true },
        ik: { fN: [770 + 25 * 5.8, 817, 0], fF: [770 + 24 * 5.8, 817, 0] } });
    }, { dim: .5 * (1 - lit), dimRGB: '60,36,24' });
    if (lit > 0) { ctx.save(); ctx.globalAlpha = lit * (.8 + .2 * Math.sin(t * 2.3)); glow(ctx, fx + fw / 2, fy + fh + 40, 420, 'rgba(255,190,120,.16)'); ctx.restore(); }
    // oda: Epiktetos solda oturur, 'anıyor'da başını frize kaldırır; öğrenciler sağda, kandil yerde
    const up = ramp(t, tA - .2, tA + .8, E.io2);
    S3.cane(ctx, [190, 896], [240, 560], 7);
    S3.epk(ctx, t, { x: 330, fl: 900, s: 5.6, head: -.38 * up, neck: -.16 * up, talk: talkAt(t, tA + .3, Se('G11')) * .8 });
    clayLamp(ctx, 760, 892, 1.5, t);
    S3.genc(ctx, t, 1380, 900, 5.4, -1, 1, { head: -.18 * up });
    S3.genc(ctx, t, 1620, 900, 5.2, -1, 3, { head: -.1, torso: .1 });
  }, { mb: 4 });

  // P065 · yakın · G12 · Kapı C: Epiktetos'un yüzü ve toprak kandil (epk.js sceneC; planın kendi aralığıyla)
  //   G12@yakınıyor: bir öğrencinin sesi (görünmez): duvarda kadraj dışından bir başın gölgesi kıpırdar · G12@köle: baş hafif kalkar, alev kıpırdar · G12@kızacaksın: sakin bakış
  plan('P065', (ctx, st) => {
    const t = st.t, tY = PE('P065', 0);
    S3.zaman(st.at, st.end, () => sceneC(ctx, t));
    // kadraj dışındaki öğrencinin gölgesi (sağ kenar, duvarda; yüz değil, yumuşak siluet)
    const a = ramp(t, tY - .4, tY + .3, E.io2) * (1 - ramp(t, tY + 1.6, tY + 2.6, E.io2)); if (a > 0) {
      baseView(ctx); ctx.save(); ctx.globalAlpha = a * .2; ctx.fillStyle = '#5A3420'; ctx.filter = `blur(${(18 * RS).toFixed(1)}px)`;
      const bx = 1960 - 70 * a + Math.sin(t * 3) * 5; ctx.beginPath(); ctx.moveTo(bx + 200, 1100); ctx.lineTo(bx - 150, 1100); ctx.quadraticCurveTo(bx - 160, 760, bx - 60, 700); ctx.quadraticCurveTo(bx - 120, 600, bx - 110, 480);
      ctx.quadraticCurveTo(bx - 90, 330, bx + 20, 330); ctx.lineTo(bx + 200, 330); ctx.closePath(); ctx.fill(); ctx.restore(); ctx.filter = 'none'; }
  }, { mb: 4 });

  // P066 · ayrıntı · G13 · Kandil alevi ve gölgesi duvarda
  //   G13@iradenin: alev sabitlenir (titreme yavaşlar, gölge durur) · ara: G13@topallık alev bir kez eğilir
  const lampSil = (ctx, x, y, s) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.ellipse(0, 0, 26, 11, 0, 0, TAU); ctx.moveTo(18, -6); ctx.quadraticCurveTo(34, -6, 38, -2); ctx.quadraticCurveTo(34, 3, 18, 5);
    ctx.moveTo(-24, -4); ctx.quadraticCurveTo(-38, -10, -36, 2); ctx.quadraticCurveTo(-30, 8, -22, 5); ctx.fill(); ctx.restore(); };
  plan('P066', (ctx, st) => {
    const t = st.t, tI = PE('P066', 0), tT = Wd('G13', 'topallık'), u = E.sine(st.p);
    const te = t < tI ? t : tI + (t - tI) * .12, fl = (1 - ramp(t, tI - .2, tI + .8, E.io2)) * (.35 + .35 * Math.max(0, noise1(t * 2.2, 5))) + .9 * ramp(t, tT - .05, tT + .2, E.out3) * (1 - ramp(t, tT + .35, tT + 1.1, E.io2));
    baseView(ctx); camAt(ctx, lerp(960, 940, u), lerp(560, 540, u), lerp(1.0, 1.05, u));
    epkGlaze(ctx, { x: 980, y: 520, r: 1100, warm: 'rgba(150,88,50,.45)' });
    // gölge: duvarda büyük, sağa ve yukarı düşer; alevle kıpırdar, 'iradenin'de durulur
    const lean = Math.sin(te * 9.1) * (1.2 + fl * 4), wob = Math.sin(te * 11) * fl;
    ctx.save(); ctx.fillStyle = 'rgba(92,52,30,.22)'; ctx.filter = `blur(${(10 * RS).toFixed(1)}px)`; ctx.translate(-lean * 3, -6); lampSil(ctx, 820, 712, 9.5 * (1.06 + wob * .01)); ctx.restore(); ctx.filter = 'none'; // gölge: kandilin hemen arkasında, kısa ve yumuşak; alevle hafifçe kıpırdar
    ctx.fillStyle = '#5A2C16'; ctx.fillRect(300, 760, 1400, 46); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(300, 760, 1400, 46); // taş raf
    clayLamp(ctx, 860, 716, 9.5, te, { flick: fl });
  }, { mb: 4 });

  // P067 · orta · G14 · Epiktetos yalnız, öğrenciler gitmiş; değneğine bakar
  //   G14@köleydi: değnek (ışık değneğe düşer, baş ona döner) · G14@bacağıyla: eli dizine konar (diz himation altında)
  plan('P067', (ctx, st) => {
    const t = st.t, tK = PE('P067', 0), tB = PE('P067', 1), tTo = Wd('G14', 'topaldı'), u = E.sine(st.p);
    const look = ramp(t, tK - .1, tK + .8, E.io2), knee = ramp(t, tB - .3, tB + .6, E.io2), push = ramp(t, tK - .1, tTo + .6, E.io2);
    baseView(ctx); camAt(ctx, lerp(980, 900, push), lerp(450, 470, push), lerp(1.22, 1.34, push) + .02 * u);
    epkGlaze(ctx, { x: 980, y: 480, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, 900);
    // boş sıra ve boş tabureler (öğrenciler gitmiş)
    ctx.fillStyle = SK.clay; ctx.fillRect(1240, 900 - 160, 460, 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(1240, 900 - 160, 460, 16); ctx.fillStyle = SK.clayD; ctx.fillRect(1258, 756, 14, 144); ctx.fillRect(1666, 756, 14, 144);
    stool(ctx, 1080, 900, 120, 150);
    clayLamp(ctx, 1110, 900 - 158, 1.5, t);
    // değnek: Epiktetos'un önünde tabureye dayalı; 'köleydi'de üstüne kandil ışığı düşer
    S3.cane(ctx, [930, 896], [860, 420], 10, ramp(t, tK - .1, tK + .5, E.out3) * (1 - .5 * ramp(t, tB, tB + 1, E.io2)));
    S3.epk(ctx, t, { x: 620, fl: 900, s: 8.2, head: .3 * look - .05 * knee, neck: .14 * look, lean: .06 * knee, handN: 'flat',
      hand: (kn, sh) => lerp2([kn[0] - 40, kn[1] - 30], [kn[0] - 6, kn[1] - 14], knee) });
  }, { mb: 4 });
})();
