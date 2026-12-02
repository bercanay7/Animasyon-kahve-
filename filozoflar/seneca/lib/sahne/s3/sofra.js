// SOFRA seti, SAHİP-3: P047, P048, P049, P050, P051, P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js); SAHİP-3 ortakları: window.s3_ortak (banyo.js).
// Son Akşam Yemeği dizilimi yok (uzun masa, sıra, merkez figür yok); el omuzda, başta değil; Pietà yok (yan yana oturur); herkesin ağzı düz.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR, STY = SEN.STY_FR, FL = SEN.D_FL;
  const MOD_D2 = [['red', 430], ['vista', 120], ['red', 430], ['ochre', 260], ['vista', 120]];
  const room = (ctx, key = 'D2', mod = MOD_D2, phase = 40) => {
    SEN.frescoWall(ctx, key, { dado: SEN.D_DADO, base: FL, top: 90, phase, mod });
    O.floor(ctx, FL, 6);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1000, 800, 900, 'rgba(255,214,150,.45)'); ctx.restore();
  };
  const seat = (ctx, f, k = .6) => { const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, k)); return th; };
  // yüzbaşı (SEN.dinnerOrder'ın yerel kopyası, düzeltilmiş): kol BÜKÜK, tablet göğsün önünde yakın (omuz hizasının çok altında; düz yatay kol selam okunuyordu).
  // o: {op kapı, step 0..1 içeri adım (ayak kaymaz: adım yayı), give 0..1 tableti uzatır (yine bükük), back 0..1 geri çekilir, tablet}
  const centurion = (t, o) => c => {
    if (o.op < .3) return;
    const sC = 4.5, st = o.step || 0, bk = o.back || 0, x = 1645 - 60 * E.io2(st) + 50 * E.io2(bk);
    const a = clamp(st * 1.6), b = clamp(st * 1.6 - .6), lift = q => Math.sin(PI * q) * 14;
    const fNx = lerp(1631, 1571, E.io2(a)) + 50 * E.io2(clamp(bk * 1.6 - .6)), fFx = lerp(1657, 1597, E.io2(b)) + 50 * E.io2(clamp(bk * 1.6));
    const fC = { x, y: FL - 48 * sC + 4, s: sC, dir: -1, sty: STY, lk: SEN.LK_CEN, seed: 81, idle: .3, p: O.flat({ torso: .02 + .05 * Math.sin(PI * st), neck: .02, head: 0, handN: 'fist' }),
      ik: { fN: [fNx, FL - 3 - lift(a) - lift(clamp(bk * 1.6 - .6)), 0], fF: [fFx, FL - 3 - lift(b) - lift(clamp(bk * 1.6)), 0] } };
    const { J, M } = joints(c, fC), sh = jointPt(c, M, J.shoulder), hip = jointPt(c, M, J.hip);
    const g = o.give || 0;
    fC.ik.hN = lerp2([sh[0] - 38, sh[1] + 78], [sh[0] - 62, sh[1] + 76], g);   // dirsek bükük: üst kol aşağı, ön kol öne; el göğüs hizasının altında
    fC.ik.hF = [hip[0] + 6, hip[1] - 8];
    figure(c, fC); { const q = joints(c, fC); O.plume(c, q.J, q.M); }
    if (o.tablet === false) return;
    const h = fC.ik.hN; c.save(); c.translate(h[0] - 8, h[1] - 8); c.rotate(-.12);
    c.fillStyle = '#9C7A52'; c.strokeStyle = F.black; c.lineWidth = 2; c.beginPath(); c.rect(-26, -30, 30, 40); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(-26, -10); c.lineTo(4, -10); c.stroke(); c.restore();
    // yumruk tabletin önünde
    c.fillStyle = STY.fill; c.beginPath(); c.ellipse(h[0] - 6, h[1] - 2, 7, 6, 0, 0, TAU); c.fill();
  };

  // ── SAHİP-1'in düzelttiği yaslanma pozu (lib/sahne/s1/sofra.js, P003), aynı kişiler aynı görünsün diye yerel kopya (önekli) ──
  //   göğüs dirseğin üstünde DİK (gövde .5), uzak dirsek yastıkta, yakın diz kalkık, bacaklar ayrı, ayaklar aşağıda.
  // Roma ziyafet pozu (başkan, 3 Aralık; SAHİP-1'in P003 hedefiyle aynı): göğüs ~65–70° dik, sol (uzak) dirsek yastıkta, kalça sedirde,
  // üstteki (yakın) bacak dizden bükük ve kalkık, alttaki düz; yakın el bükük dizin üstünde dinlenir. Yüzüstü/emekleme okunmasın.
  function s3sofra_recliner(f0, o = {}) {
    const lk = { ...f0.lk, garment: 'short', khiton: { col: f0.lk.robeCol || '#3A2A22', edge: 1.1 }, himation: false };
    return { ...f0, lk, p: { torso: (o.lean ?? .5) - .22, neck: -.02 - (o.up || 0), head: -.04 + (o.nod || 0), hipN: -2.15, knN: -.85, hipF: -1.6, knF: .05, ankN: -.6, ankF: -1.3,
      handN: o.handN || 'flat', handF: 'flat', mouthFlat: true, ...(o.p || {}) } };
  }
  function s3sofra_leanArms(ctx, f, sp = 0, gst = 0) {
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), kn = jointPt(ctx, M, J.LN.knee), d = f.dir, s = f.s;
    const rest = [kn[0] + 1.5 * s * d, kn[1] - 3 * s];                     // yakın el dizin üstünde
    f.ik = { hF: [sh[0] + 9 * s * d, sh[1] + 25 * s],                      // uzak dirsek omzun altında, yastıkta; ön kol öne
      hN: lerp2(lerp2(rest, [sh[0] + 16 * s * d, sh[1] + 8 * s], sp), [sh[0] + 9 * s * d, sh[1] + 10 * s], gst) };
    return f;
  }
  // ölüm gecesi sofrası (s1 dinner kopyası + yüzbaşı, dost 1 kapıya döner, dostların başı düşer, Seneca başını dik tutar)
  function s3sofra_dinner(ctx, t, o) {
    room(ctx);
    SEN.door(ctx, 1560, 240, FL, 170, o.door || 0);
    if (o.centurion) o.centurion(ctx);
    const yB = 760, sB = 5.6, drop = o.drop || 0;
    SEN.couch(ctx, 1200, 1780, yB, { dx: -70, dy: -40, leg: 80, pillow: 1240, k: .85 });
    const f1 = s3sofra_leanArms(ctx, s3sofra_recliner({ x: 1330, y: yB - 18, s: sB, dir: -1, sty: STY, lk: SEN.LK_DO1, seed: 61, idle: .6 }, { lean: .55, nod: .12 * drop, p: o.turn ? { neck: -.37, head: -.16 + .12 * drop } : {} }), 0, 0);
    const f2 = { x: 1735, y: yB - 30, s: sB, dir: -1, sty: STY, lk: SEN.LK_DO2, seed: 62, idle: .6, extra: SEN.drape(SEN.LK_DO2.himCol),
      p: O.flat({ torso: .06, neck: .06 + .2 * drop, head: .04 + .12 * drop }), ik: { fN: [1620, yB + 108, 0], fF: [1650, yB + 108, 0] } };
    { const th = seat(ctx, f2); f2.ik.hN = [th[0] - 10, th[1] - 12]; f2.ik.hF = [th[0] + 12, th[1] - 6]; }
    figure(ctx, f2); figure(ctx, f1); SEN.legCover(ctx, f1, '#4A3C2C');
    SEN.roundTable(ctx, 1010, 905, 92, t);
    const yA = 930, sA = 6.8;
    SEN.couch(ctx, 170, 930, yA, { dx: 80, dy: -50, leg: 100, pillow: 880 });
    const fP = { x: 236, y: yA - 40, s: sA * .92, dir: 1, sty: O.STY_PB, lk: SEN.LK_PAU, seed: 71, idle: .5, extra: SEN.drape(SEN.LK_PAU.himCol),
      p: O.flat({ torso: .06, neck: .08 + .2 * drop, head: .12 + .1 * drop }), ik: { fN: [376, yA + 128, 0], fF: [346, yA + 128, 0] } };
    { const th = seat(ctx, fP); fP.ik.hN = [th[0] + 10, th[1] - 12]; fP.ik.hF = [th[0] - 12, th[1] - 6]; }
    const fS = s3sofra_leanArms(ctx, s3sofra_recliner({ x: 770, y: yA - 26, s: sA, dir: 1, sty: STY, lk: SEN.LK_SEN, seed: 72, idle: .5 }, { lean: .5, up: o.sUp || 0 }), 0);
    figure(ctx, fS); SEN.legCover(ctx, fS, SEN.LK_SEN.himCol);
    figure(ctx, fP);
  }

  // P047 · geniş · F04 · Kır evi gece: subay kapıda soru sorar; Seneca sedirde (kapı U1)
  //   'subay'da kapı açılır; F04@soru: subay içeri adım atar (ayak kaymaz); dost 1 kapıya döner; F04@açık: Seneca başını dik tutar.
  plan('P047', (ctx, st) => {
    const t = st.t, tS = Wd('F04', 'subay'), tQ = PE('P047', 0), tA = PE('P047', 1), dr = ramp(t, tS - .3, tS + .6, E.io2);
    // başkan (izleyici okuması): P048 ile aynı geniş kadraj olmasın: orta plan, kapı ve Seneca'nın kalkan başı arasında, sağdan; kapıya doğru yavaş iter
    baseT(ctx); camAt(ctx, lerp(1110, 1190, E.sine(st.p)), lerp(600, 565, E.sine(st.p)), lerp(1.55, 1.66, E.sine(st.p)));
    s3sofra_dinner(ctx, t, { door: dr, turn: dr > .5, drop: 0, sUp: .12 * ramp(t, tA - .1, tA + .7, E.io2), centurion: centurion(t, { op: dr, step: ramp(t, tQ - .2, tQ + 1.0, E.lin), tablet: false }) });
  });
  // P048 · orta · F05 · Yüzbaşı emri bildirir (kapı U2)
  //   F05@ölecek: yüzbaşı tableti uzatır (kol bükük, tablet yakın); dostların başı düşer. F05@eliyle: yüzbaşı geri çekilir, kapıda kalır.
  plan('P048', (ctx, st) => {
    const t = st.t, tO = PE('P048', 0), tE = PE('P048', 1);
    baseT(ctx); camAt(ctx, lerp(1060, 1120, E.sine(st.p)), lerp(570, 580, E.sine(st.p)), lerp(1.0, 1.07, E.sine(st.p)));
    const give = ramp(t, tO - .1, tO + .7, E.io2) * (1 - ramp(t, tE, tE + .8, E.io2));
    s3sofra_dinner(ctx, t, { door: 1, turn: true, drop: ramp(t, tO - .2, tO + .8, E.io2), sUp: .12, centurion: centurion(t, { op: 1, step: 1, give, back: ramp(t, tE, tE + 1.2, E.lin) }) });
  });

  // P049 · yakın · F06 · Seneca sakin, dostlar ağlar
  //   F06@öğütleri: Seneca elini dostunun omzuna koyar (dost ona sırtını dönmüş, ağlar; el omzun üstünde, başta değil)
  //   F06@hazırlık: dost başını kaldırır. Arka planda ikinci dost ayakta, başı eğik.
  plan('P049', (ctx, st) => {
    const t = st.t, tO = PE('P049', 0), tH = PE('P049', 1), tA = Wd('F06', 'ağlayan');
    baseT(ctx); camAt(ctx, lerp(930, 960, E.sine(st.p)), lerp(730, 720, E.sine(st.p)), lerp(1.55, 1.62, E.sine(st.p)));
    room(ctx);
    // arka: ikinci dost ayakta (başı eğik, eli kendi göğsünün önünde)
    const fD2 = { x: 1450, y: FL - 22 * 3.8, s: 3.8, dir: -1, sty: STY, lk: SEN.LK_DO2, seed: 62, idle: .5, extra: SEN.drape(SEN.LK_DO2.himCol), p: O.flat({ torso: .1, neck: .35, head: .18 }), ik: { fN: [1375, FL + 2, 0], fF: [1395, FL + 2, 0] } };
    { const th = seat(ctx, fD2); fD2.ik.hN = [th[0] - 8, th[1] - 10]; fD2.ik.hF = [th[0] + 10, th[1] - 6]; }
    SEN.brushRect(ctx, 1400, FL - 82, 90, 20, '#4A3426', 492, { strokes: false });
    figure(ctx, fD2);
    SEN.couch(ctx, 170, 930, 930, { dx: 80, dy: -50, leg: 100, pillow: 880 });
    // dost 1: sedirin önünde taburede, Seneca'ya sırtını dönmüş (sağa bakar), başı eğik; 'hazırlık'ta başını kaldırır
    const up = ramp(t, tH - .1, tH + .8, E.io2), sob = Math.sin(t * 5.5) * .025 * (1 - up) * ramp(t, tA, tA + .5);
    SEN.brushRect(ctx, 935, 930, 120, 26, '#4A3426', 491, { strokes: false });
    const fD1 = { x: 985, y: 930 - 18, s: 6.4, dir: 1, sty: STY, lk: SEN.LK_DO1, seed: 61, idle: .5, extra: SEN.drape(SEN.LK_DO1.himCol),
      p: O.flat({ torso: .18 - .1 * up + sob, neck: .4 - .38 * up, head: .2 - .2 * up }), ik: { fN: [1125, 1060, 0], fF: [1095, 1060, 0] } };
    { const th = seat(ctx, fD1); fD1.ik.hN = [th[0] + 8, th[1] - 12]; fD1.ik.hF = [th[0] - 12, th[1] - 6]; }
    // Seneca: sedirde yaslanır (göğüs dik, başı dik, sakin); 'öğütleri'nde eli dostun omzuna iner
    const fS = s3sofra_recliner({ x: 770, y: 904, s: 6.8, dir: 1, sty: STY, lk: SEN.LK_SEN, seed: 72, idle: .4 }, { lean: .5, up: .12 });
    const hand = ramp(t, tO - .3, tO + .8, E.io2);
    { const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder), d1 = joints(ctx, fD1), shD = jointPt(ctx, d1.M, add(d1.J.shoulder, [-3.2, 3.0]));
      fS.ik = { hF: [sh[0] + 13 * fS.s, sh[1] + 17 * fS.s], hN: lerp2([sh[0] + 8 * fS.s, sh[1] + 22 * fS.s], [shD[0] - 6, shD[1] - 2], hand) }; }
    figure(ctx, fD1);
    figure(ctx, fS); SEN.legCover(ctx, fS, SEN.LK_SEN.himCol);
  });

  // P050 · ters açı · F07 · Dostların yüzleri; ön planda Seneca'nın omzu (odak dışı koyu siluet)
  //   Ara (eylemsiz 6 sn): 'Annesini'nde dost 2 başını eğer; 'kardeşini'nde dost 1 gözlerini kapar, başı düşer.
  //   F07@hocasını: kandil alevi eğilir (gölgeler duvarda kayar).
  plan('P050', (ctx, st) => {
    const t = st.t, tH = PE('P050', 0), tAn = Wd('F07', 'annesini'), tK = Wd('F07', 'kardeşini');
    baseT(ctx); camAt(ctx, lerp(1020, 1050, E.sine(st.p)), lerp(600, 590, E.sine(st.p)), lerp(1.35, 1.42, E.sine(st.p)));
    room(ctx, 'D3', [['ochre', 300], ['vista', 120], ['red', 470], ['vista', 120]], -80);
    const lean = Math.sin(clamp((t - tH) / 1.6) * PI) * .9 * ramp(t, tH - .1, tH + .2, E.lin);
    // dostların duvardaki gölgeleri (alev eğilince kayar)
    const a2 = ramp(t, tAn - .1, tAn + .7, E.io2), a1 = ramp(t, tK - .1, tK + .7, E.io2);
    SEN.couch(ctx, 920, 1720, 860, { dx: -70, dy: -40, leg: 80, pillow: 1680, k: .9 });
    // izleyici okuması: yaslanan dost secde gibi okunuyordu: sedirin ucunda oturur, başı ellerinde ('kardeşini'de daha da eğilir)
    const fD1 = { x: 1500, y: 860 - 30, s: 6.0, dir: -1, sty: STY, lk: SEN.LK_DO1, seed: 61, idle: .5, extra: SEN.drape(SEN.LK_DO1.himCol),
      p: O.flat({ torso: .3 + .08 * a1, neck: .45 + .1 * a1, head: .25, blink: a1 > .5 ? 1 : undefined }), ik: { fN: [1400, 990, 0], fF: [1430, 990, 0] } };
    { const { J, M } = joints(ctx, fD1), f1 = headPt(ctx, J, M, [4.6, -2.6]), f2 = headPt(ctx, J, M, [2.6, -1.2]); fD1.ik.hN = [f1[0] + 6, f1[1] + 10]; fD1.ik.hF = [f2[0] + 4, f2[1] + 12]; }
    const fD2 = { x: 1180, y: 860 - 30, s: 6.0, dir: -1, sty: STY, lk: SEN.LK_DO2, seed: 62, idle: .6, extra: SEN.drape(SEN.LK_DO2.himCol),
      p: O.flat({ torso: .06, neck: .12 + .25 * a2, head: .06 + .12 * a2 }), ik: { fN: [1080, 990, 0], fF: [1110, 990, 0] } };
    { const th = seat(ctx, fD2); fD2.ik.hN = [th[0] - 10, th[1] - 12]; fD2.ik.hF = [th[0] + 12, th[1] - 6]; }
    O.shadow(ctx, [fD2, fD1].map(f => ({ ...f, x: f.x + 60 + 90 * lean, y: f.y - 40 })), { a: .22, blur: 6, col: '#3A1A0E' });
    figure(ctx, fD2); figure(ctx, fD1);
    // kandil (küçük masada), alev 'hocasını'nda eğilir
    SEN.brushRect(ctx, 820, 900, 170, 20, '#7A5A40', 501, { strokes: false });
    ctx.fillStyle = '#4A3426'; ctx.fillRect(860, 918, 14, 90); ctx.fillRect(936, 918, 14, 90);
    O.lamp(ctx, 880, 900, 1.6, t, 1, { lean });
    // ön plan: Seneca'nın omzu ve başının arkası (sol alt, odak dışı)
    O.blurFig(ctx, { x: 330, y: 1110, s: 15, dir: 1, sty: STY, lk: SEN.LK_SEN, seed: 72, idle: .4, extra: SEN.drape(SEN.LK_SEN.himCol), p: O.flat({ torso: .2, neck: .1, head: .05 }) }, { blur: 7 });
  });

  // P051 · orta · F08 · Seneca Paulina'ya sarılır (oturur hâlde, yan yana; ikisi de aynı yöne bakar)
  //   'sarılıyor'da kolu Paulina'nın omzuna (sırtından) gelir. F08@erdemle: Paulina'nın başı onun omzunda. Pietà yok: kucak yok.
  plan('P051', (ctx, st) => {
    const t = st.t, tS = Wd('F08', 'sarılıyor'), tE = PE('P051', 0);
    baseT(ctx); camAt(ctx, lerp(860, 890, E.sine(st.p)), lerp(700, 690, E.sine(st.p)), lerp(1.4, 1.46, E.sine(st.p)));
    room(ctx);
    SEN.couch(ctx, 480, 1240, 930, { dx: 80, dy: -50, leg: 100 });
    SEN.brushRect(ctx, 1300, 960, 160, 18, '#7A5A40', 511, { strokes: false }); ctx.fillStyle = '#4A3426'; ctx.fillRect(1330, 976, 12, 80); ctx.fillRect(1418, 976, 12, 80);
    O.lamp(ctx, 1360, 960, 1.4, t, 1);
    const arm = ramp(t, tS - .3, tS + .8, E.io2), lean = ramp(t, tE - .2, tE + 1.0, E.io2);
    const fS = { x: 820, y: 930 - 22, s: 6.8, dir: 1, sty: STY, lk: SEN.LK_SEN, seed: 72, idle: .4, extra: SEN.drape(SEN.LK_SEN.himCol),
      p: O.flat({ torso: .04, neck: .06, head: .1 }), ik: { fN: [960, 1060, 0], fF: [930, 1060, 0] } };
    const fP = { x: 962, y: 930 - 26, s: 6.3, dir: 1, sty: O.STY_PB, lk: SEN.LK_PAU, seed: 71, idle: .4, extra: SEN.drape(SEN.LK_PAU.himCol),
      p: O.flat({ torso: .02 - .2 * lean, neck: .1 + .12 * lean, head: .08 + .12 * lean }), ik: { fN: [1100, 1060, 0], fF: [1070, 1060, 0] } };
    { const th = seat(ctx, fP); fP.ik.hN = [th[0] + 10, th[1] - 12]; fP.ik.hF = [th[0] - 12, th[1] - 6]; }
    { const { J, M } = joints(ctx, fS), th = seat(ctx, fS), p = joints(ctx, fP), shP = jointPt(ctx, p.M, add(p.J.shoulder, [-2.2, 1.6]));
      fS.ik.hN = lerp2([th[0] + 10, th[1] - 12], [shP[0] + 4, shP[1] + 4], arm); fS.ik.hF = [th[0] - 12, th[1] - 6]; void J; void M; }
    figure(ctx, fP); figure(ctx, fS);
  });

  // P052 · yakın · F09 · Paulina'nın profili; başını kaldırır
  //   F09@ölecek: gözleri (başı) Seneca'ya döner. F09@çıkmıyor: Seneca başını eğer. İkisinin de ağzı düz; yüzler arası geniş boşluk.
  plan('P052', (ctx, st) => {
    const t = st.t, tO = PE('P052', 0), tC = PE('P052', 1);
    baseT(ctx); camAt(ctx, lerp(930, 960, E.sine(st.p)), lerp(520, 515, E.sine(st.p)), lerp(1.0, 1.04, E.sine(st.p)));
    SEN.frescoWall(ctx, 'S3P52', { dado: 980, base: 1200, top: 40, phase: -260, mod: MOD_D2 });
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 900, 700, 900, 'rgba(255,214,150,.5)'); ctx.restore();
    const lift = ramp(t, st.at, st.at + 1.2, E.io2), look = ramp(t, tO - .1, tO + .6, E.io2), nod = ramp(t, tC - .1, tC + .7, E.io2);
    const fP = { x: 560, y: 1080, s: 15, dir: 1, sty: O.STY_PB, lk: SEN.LK_PAU, seed: 71, idle: .35, extra: SEN.drape(SEN.LK_PAU.himCol),
      p: O.flat({ torso: .04, neck: .3 - .25 * lift - .12 * look, head: .2 - .15 * lift - .12 * look, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const th = seat(ctx, fP); fP.ik = { hN: [th[0] + 10, th[1] - 12], hF: [th[0] - 12, th[1] - 6] }; }
    const fS = { x: 1480, y: 1030, s: 16.5, dir: -1, sty: STY, lk: SEN.LK_SEN, seed: 72, idle: .35, extra: SEN.drape(SEN.LK_SEN.himCol),
      p: O.flat({ torso: .02, neck: .02 + .2 * nod, head: .02 + .14 * nod, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const th = seat(ctx, fS); fS.ik = { hN: [th[0] - 10, th[1] - 12], hF: [th[0] + 12, th[1] - 6] }; }
    figure(ctx, fS); figure(ctx, fP);
  });
})();
