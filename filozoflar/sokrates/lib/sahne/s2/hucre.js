// HUCRE seti, SAHİP-2: P036, P037, P040, P041, P042, P043, P045, P047, P050, P051, P055, P056, P057, P058, P059, P060, P061, P062, P063, P064. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar window.S2'de (öteki s2 dosyaları da çizim anında kullanır).
// Hücre düzeni (dünya 1920×1080): zemin y 880; solda kapı (x 150–330), sağ üstte yüksek parmaklıklı pencere (dikey üç demir, yatay yok: haç okunmasın),
// ortada kline (880–1660, şilte y 690), solda Kriton'un taburesi (x 650), yerde kandil. Sokrates'in sahnelerinde okunur yazı yok.
'use strict';
(() => {
  const S2 = window.S2 = window.S2 || {};
  const FL = S2.FL = 880, BY = S2.BY = 690;
  S2.DOOR = { x: 150, w: 190, top: 372 };
  // ── kamera: st.p boyunca a → b ([fx, fy, z]) ──
  S2.cam = (ctx, st, a, b, e = E.sine) => { const k = e(clamp(st.p)); camAt(ctx, lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)); };
  S2.camK = (ctx, c) => camAt(ctx, c[0], c[1], c[2]);
  const mixRGB = (a, b, u) => a.map((v, i) => Math.round(lerp(v, b[i], clamp(u))));
  // ışık rengi: sun 0 soğuk şafak, 1 gün (sıcak sarı), 2 akşam turuncusu
  S2.sunRGB = sun => sun <= 1 ? mixRGB([150, 165, 185], [236, 204, 150], sun) : mixRGB([236, 204, 150], [240, 138, 70], sun - 1);
  // ── kapı: x, genişlik w, üst y; open 0 kapalı .. 1 açık; light: [r,g,b] koridor ışığı; a ışık gücü ──
  S2.door = (ctx, t, open, o = {}) => {
    const { x, w, top } = { ...S2.DOOR, ...o }, light = o.light || [255, 190, 120], la = o.la ?? .9, h = FL - top;
    // kasa (taş söve, kil)
    ctx.fillStyle = SK.clayD; ctx.fillRect(x - 22, top - 26, w + 44, h + 26);
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.5; ctx.strokeRect(x - 22, top - 26, w + 44, h + 26);
    ctx.fillStyle = '#050403'; ctx.fillRect(x, top, w, h);
    const op = clamp(open), lw = w * (1 - .86 * op);
    if (op > .005) { // aralıktan ışık: koridor duvarı soluk, zemine ışık kaması
      const fl = .72 + .06 * Math.sin(t * 7.1) + .04 * Math.sin(t * 12.7);
      ctx.fillStyle = `rgba(${light[0]},${light[1]},${light[2]},${(la * .75 * fl).toFixed(3)})`; ctx.fillRect(x + lw, top, w - lw, h);
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      const g = ctx.createLinearGradient(x + w, FL, x + w + 900 * op, FL + 120);
      g.addColorStop(0, `rgba(${light[0]},${light[1]},${light[2]},${(la * .32 * fl * op).toFixed(3)})`); g.addColorStop(1, `rgba(${light[0]},${light[1]},${light[2]},0)`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x + lw, FL); ctx.lineTo(x + w, FL); ctx.lineTo(x + w + 980 * op, FL + 200); ctx.lineTo(x + lw + 520 * op, FL + 200); ctx.closePath(); ctx.fill();
      glow(ctx, x + w * .75, top + h * .55, 260, `rgba(${light[0]},${light[1]},${light[2]},${(.16 * la * op).toFixed(3)})`);
      ctx.restore();
    }
    if (o.inDoor) { ctx.save(); ctx.beginPath(); ctx.rect(x, top - 4, w, h + 4); ctx.clip(); o.inDoor(ctx); ctx.restore(); }
    // kanat: menteşe solda, içeri açılır (genişlik daralır, ön kenar koyulaşır); düz tahta, dikey derz, demir yok
    ctx.fillStyle = '#6A3119'; ctx.fillRect(x, top, lw, h);
    ctx.strokeStyle = 'rgba(14,9,7,.75)'; ctx.lineWidth = 2;
    for (let k = 1; k < 4; k++) { const xx = x + lw * k / 4; ctx.beginPath(); ctx.moveTo(xx, top + 6); ctx.lineTo(xx, FL - 6); ctx.stroke(); }
    ctx.fillStyle = 'rgba(201,112,63,.35)'; ctx.fillRect(x, top + h * .3, lw, 5); ctx.fillRect(x, top + h * .72, lw, 5);
    if (op > .005) { ctx.fillStyle = SK.ink; ctx.fillRect(x + lw - 6, top, 6, h); }
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(x, top, w, h);
  };
  // ── oda: o = {day (0..1 pencere gücü), sun (renk 0..2), patch (güneş lekesinin yeri 0..1, null: yok), door, doorLight, lamp (0..1), cool} ──
  S2.room = (ctx, t, o = {}) => {
    const day = o.day ?? .5, sun = o.sun ?? 0, rgb = S2.sunRGB(sun);
    nightGlaze(ctx, { x: 1500, y: 200, r: 1150, cool: o.cool || `rgba(${Math.round(lerp(52, 90, clamp(sun)))},${Math.round(lerp(66, 70, clamp(sun)))},${Math.round(lerp(92, 60, clamp(sun)))},${(.30 + .12 * day).toFixed(3)})` });
    ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2;
    for (let k = 0; k < 6; k++) { const y = 160 + k * 120; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(2400, y); ctx.stroke(); for (let i = 0; i < 10; i++) { const x = (k % 2) * 140 + i * 280 - 240; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 120); ctx.stroke(); } }
    // gündüz: duvara yayılan genel ışık (gün ilerledikçe ısınır)
    if (day > .5) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${(.07 * (day - .5) * 2).toFixed(3)})`; ctx.fillRect(-400, -400, 2800, FL + 400); glow(ctx, 1300, 520, 1100, `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${(.10 * (day - .5) * 2).toFixed(3)})`); ctx.restore(); }
    // pencere ışığı
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1540, 250, 420, `rgba(${rgb[0] >> 1},${rgb[1] >> 1},${rgb[2] >> 1},${(.42 * day).toFixed(3)})`); ctx.restore();
    // güneş lekesi: pencereden düşen eğik dörtgen; demir gölgeleri dikey çizgi
    if (o.patch != null && day > .05) {
      const px = lerp(1380, 760, o.patch), py = lerp(520, 640, o.patch), sk = lerp(-160, -380, o.patch), pw = 150, ph = 140;
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.fillStyle = `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${(.30 * day * (o.patchA ?? 1)).toFixed(3)})`;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + pw, py); ctx.lineTo(px + pw + sk * .25, py + ph); ctx.lineTo(px + sk * .25, py + ph); ctx.closePath(); ctx.fill();
      ctx.restore();
      ctx.fillStyle = 'rgba(11,10,12,.10)'; for (const k of [.23, .47, .71]) { const bx = px + pw * k; ctx.beginPath(); ctx.moveTo(bx, py); ctx.lineTo(bx + 8, py); ctx.lineTo(bx + 8 + sk * .25, py + ph); ctx.lineTo(bx + sk * .25, py + ph); ctx.fill(); }
    }
    ctx.fillStyle = `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${(.25 + .6 * day).toFixed(3)})`; ctx.fillRect(1490, 200, 100, 86);
    ctx.fillStyle = SK.glaze; for (const bx of [1513, 1537, 1561]) ctx.fillRect(bx, 200, 7, 86);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(1490, 200, 100, 86);
    // zemin
    ctx.fillStyle = '#140B07'; ctx.fillRect(-400, FL, 2800, 500);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    if (o.door != null) S2.door(ctx, t, o.door, { light: o.doorLight, la: o.doorA, inDoor: o.inDoor });
    if (o.lamp) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1740, FL - 24, 300, `rgba(255,170,90,${(o.lamp * (.20 + .03 * Math.sin(t * 9) + .02 * Math.sin(t * 5.3))).toFixed(3)})`); ctx.restore(); oilLamp(ctx, 1720, FL - 4, 1.3, t); }
  };
  S2.bed = (ctx, o = {}) => klineBed(ctx, o.x0 ?? 880, o.x1 ?? 1660, o.y ?? BY, { leg: FL - (o.y ?? BY) - 26 });
  S2.stool = (ctx, x = 650, h = 160, w = 120) => stool(ctx, x, FL, w, h);

  // ── figürler ──
  // oturan figür: pelvis koltuğun 2 birim üstünde; ayaklar yerde (IK); o.feet: [yakın, uzak] ayak uzaklığı (birim)
  S2.seated = o => {
    const s = o.s, dir = o.dir || 1, ft = o.feet || [25, 20], fy = o.floor ?? FL;
    const f = { x: o.x, y: o.seat - 2 * s, s, dir, sty: o.sty || STY.red, lk: o.lk, seed: o.seed ?? 3, idle: o.idle ?? .5, noFarArm: o.noFarArm,
      faceW: o.faceW, extra: o.extra ?? (o.sleeve !== false ? S2.sleeve(o.lk.himCol || '#5E2C18') : null), preArm: o.preArm, hold: o.hold, alpha: o.alpha,
      p: { torso: .04, neck: .06, head: .1, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...(o.p || {}) },
      ik: { fN: [o.x + dir * ft[0] * s, fy - 3, 0], fF: [o.x + dir * ft[1] * s, fy - 3, 0], ...(o.ik || {}) } };
    if (!f.preArm && o.drape !== false) f.preArm = (G, J) => { G.drapeCol = o.lk.himCol || '#5E2C18'; lapDrape(G, J); }; // kucak örtüsü yakın koldan önce: eller örtünün üstünde
    return f;
  };
  // ayakta figür (pelvis yerden 47,6 birim yukarıda)
  S2.standing = o => ({ x: o.x, y: (o.floor ?? FL) - 47.6 * o.s, s: o.s, dir: o.dir || 1, sty: o.sty || STY.red, lk: o.lk, seed: o.seed ?? 5, idle: o.idle ?? .7,
    noFarArm: o.noFarArm, extra: o.extra ?? (o.sleeve !== false ? S2.sleeve(o.lk.himCol || '#5E2C18') : null), hold: o.hold, alpha: o.alpha,
    preArm: o.preArm ?? (o.wrap !== false ? S2.wrap(o.lk) : null),
    p: { torso: .02, neck: .04, head: .06, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...(o.p || {}) }, ik: o.ik });
  // eller kucakta (uyluğun ortası; c: 0 ayrı .. 1 dizde birleşik)
  S2.lapHands = (ctx, f, c = 0, k = .5) => {
    const { J, M } = joints(ctx, { ...f, ik: { fN: f.ik.fN, fF: f.ik.fF } });
    const kN = jointPt(ctx, M, J.LN.knee), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, k)), d = f.dir || 1;
    const ck = [kN[0] - 10 * d, kN[1] - 22];
    return { hN: lerp2([th[0] + 4 * d, th[1] - 12], ck, c), hF: lerp2([th[0] - 14 * d, th[1] - 10], [ck[0] - 12 * d, ck[1] + 2], c) };
  };
  // yakın planlarda omuz ve üst kol kumaşın altında (eklem diski/dikiş görünmesin: kol tek kontur, kumaştan ön kol çıkar)
  S2.sleeve = (col = '#6E331B') => (G, J) => {
    const A = J.AN, sh = J.shoulder, el = A.elb, d = sub(el, sh), L = len(d), u = scl(d, 1 / L), n = [-u[1], u[0]];
    const P = (a, w) => add(add(sh, scl(u, a)), scl(n, w));
    const pts = [P(-4.6, 3.6), P(-1.2, 5.6), P(L * .5, 5.2), P(L + 2.9, 4.6), P(L + 3.5, .4), P(L + 2.6, -4.3), P(L * .5, -5.0), P(-1.4, -5.4), P(-5.0, -2.6), P(-5.6, .8)];
    G.part(c => spline(c, pts, true, .8), { fill: col });
    G.cut(c => { const a = P(L * .2, 3.6), b = P(L + 1.8, 2.6); c.moveTo(...a); c.quadraticCurveTo(...P(L * .6, 4.4), ...b); }, .3);
    G.cut(c => { const a = P(L * .1, -2.8), b = P(L + 1.6, -1.6); c.moveTo(...a); c.quadraticCurveTo(...P(L * .55, -3.6), ...b); }, .26);
    G.paint(c => { c.moveTo(...P(L + 2.9, 4.4)); c.quadraticCurveTo(...P(L + 3.6, .3), ...P(L + 2.6, -4.2)); }, SK.ink, .5, false);
  };
  // ayakta ve yürüyen figürde uzun khiton boru gibi daralıp iki bacağı ayrı gösteriyordu (pantolon): üstüne A biçimli etek ve dizlere kadar sarılı himation.
  //  yakın koldan önce çizilir (preArm): sarkan el kumaşın önünde kalır
  S2.wrap = lk => (G, J) => {
    const T = J.T, R = q => rot(q, T), aN = J.LN.ank, aF = J.LF.ank, kN = J.LN.knee, kF = J.LF.knee;
    const fr = Math.max(aN[0], aF[0]), bk = Math.min(aN[0], aF[0]), hem = Math.max(aN[1], aF[1]) - 2.2;
    const kFr = Math.max(kN[0], kF[0]), kBk = Math.min(kN[0], kF[0]), ky = Math.max(kN[1], kF[1]);
    const robe = lk.robeCol || '#A85A33', him = lk.himCol || '#5E2C18', line = SK.ink;
    // etek: kalçadan bileğe genişleyen tek parça (ortada yarık yok)
    const sk = [R([7.6, -12]), [kFr + 6.4, ky], [fr + 8.5, hem], [(fr + bk) / 2, hem + .9], [bk - 8.5, hem], [kBk - 7.6, ky], R([-8.8, -12])];
    G.part(c => spline(c, sk, true, .85), { fill: robe, cutW: .4 });
    for (let i = 0; i < 4; i++) { const u = (i + .7) / 4.4, a = lerp2(R([6, -8]), R([-7, -8]), u), b = [lerp(fr + 6, bk - 6, u), hem - 1.2];
      G.cut(c => { c.moveTo(...a); c.quadraticCurveTo(lerp(a[0], b[0], .5) + (i % 2 ? 1.2 : -1), lerp(a[1], b[1], .5), b[0], b[1]); }, .26); }
    G.paint(c => { c.moveTo(bk - 7.8, hem - .6); c.quadraticCurveTo((fr + bk) / 2, hem + .4, fr + 7.8, hem - .6); }, line, .5, false);
    // himation: göğüs altından çapraz iner, dizlerin hemen altında biter
    const hm = [R([9.0, -19]), R([8.2, -10]), [kFr + 5.6, ky + 3.5], [(kFr + kBk) / 2, ky + 6.5], [kBk - 6.8, ky + 3], R([-9.2, -6]), R([-8.6, -24])];
    G.part(c => spline(c, hm, true, .8), { fill: him, cutW: .4 });
    for (let i = 0; i < 4; i++) { const u = (i + .5) / 4, a = lerp2(R([8.4, -18]), R([-8.2, -22]), u), b = lerp2([kFr + 4.4, ky + 3.6], [kBk - 5.4, ky + 3], u);
      G.cut(c => { c.moveTo(...a); c.quadraticCurveTo(lerp(a[0], b[0], .5) - 1.4, lerp(a[1], b[1], .5) + .6, b[0], b[1]); }, i % 2 ? .22 : .3); }
    G.paint(c => { c.moveTo(kFr + 5.4, ky + 3.6); c.quadraticCurveTo((kFr + kBk) / 2, ky + 7.2, kBk - 6.6, ky + 3.1); }, SK.clay, .45, false);
  };
  // walk.js walkScene'in kopyası (preArm geçirir; ayak kayması yok: d = x * dir)
  S2.walk = (ctx, x, s, t, dir, o = {}) => {
    const hillY = () => o.floor ?? FL, S2_ = (o.stride || 34) * s, d = x * dir;
    const fN = gait(d, S2_, 6 * s, 0), fF = gait(d, S2_, 6 * s, .5);
    const footPos = f => { const fx = x + (f.x - d) * dir; return [fx, hillY() - 3 * s - f.lift - Math.max(0, Math.sin(f.heel)) * 9 * s, -f.heel]; };
    let PF = [footPos(fN), footPos(fF)];
    const sd = o.stand || 0;
    if (sd > 0) { const fs = [x + 6 * s * dir, x - 5 * s * dir]; PF = PF.map((q, i) => [lerp(q[0], fs[i], sd), lerp(q[1], hillY() - 3 * s, sd), lerp(q[2], 0, sd)]); }
    const L = 43.4 * s * lerp(.968, .99, sd); let py = -1e9;
    for (const [fx, fy] of PF) { const dx = Math.min(Math.abs(fx - x), L * .97); py = Math.max(py, fy - Math.sqrt(L * L - dx * dx)); }
    const ph = d / S2_;
    return figure(ctx, { x, y: py, s, dir, sty: o.sty || STY.red, lk: o.lk, seed: o.seed ?? 9, idle: .5, alpha: o.alpha, preArm: o.preArm ?? S2.wrap(o.lk), extra: o.extra ?? S2.sleeve(o.lk.himCol || '#5E2C18'),
      p: { torso: (o.lean ?? .08) + Math.sin(ph * TAU * 2 - .6) * .02, neck: -Math.sin(ph * TAU * 2 - .9) * .035, head: 0,
        shN: Math.sin(ph * TAU - .35) * .3, elN: .3 + Math.max(0, Math.sin(ph * TAU - .6)) * .3, shF: -Math.sin(ph * TAU - .35) * .3, elF: .3,
        handN: 'flat', handF: 'flat', breath: Math.sin(t * 2) * .6, mouthFlat: true, ...(o.p || {}) },
      ik: { fN: PF[0], fF: PF[1], ...(o.ik || {}) } });
  };
  S2.extras = (...fs) => (G, J) => fs.forEach(fn => fn && fn(G, J));
  // Sokrates ve Kriton görünüşleri (sok.js) ve Ksanthippe (kırmızı figürde kadın teni de kil: beyaz ten siyah figürün uylaşımı)
  S2.STY_F = { ...STY.red, white: SK.clay };
  S2.LK_KSA = { fem: true, rf: true, garment: 'robe', robeCol: '#8E3F22', himation: true, himCol: '#5A2616', noHemBand: true };
  // öğrenci görünüşleri (yaş, sakal ve saç karışık; Platon yok)
  S2.LK_OGR = [
    { rf: true, beard: 'short', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#5E2C18', noHemBand: true },
    { rf: true, hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#93492A', himCol: '#6E331B', noHemBand: true },
    { rf: true, beard: 'long', old: true, hairCol: '#3E312A', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#4E2414', noHemBand: true },
    { rf: true, beard: 'pointed', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#8A4426', himCol: '#6E331B', noHemBand: true },
    { rf: true, hair: 'short', hairPts: HAIR_RF, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#5E2C18', noHemBand: true },
  ];
  // soğuk gölgeli figür (sok.js shadedFigure) ya da düz
  S2.fig = (ctx, f, tint) => tint ? shadedFigure(ctx, f, { tint }) : figure(ctx, f);
  // baş yerelinde noktanın dünyası (headPt) için kısayol
  S2.head = (ctx, f, q = [0, -6]) => { const { J, M } = joints(ctx, f); return headPt(ctx, J, M, q); };
  // ayak bileğinde belirsiz halka (yalnız P036): ince koyu bant, yarısı eteğin gölgesinde; zincir zeminin karanlığında kaybolur
  S2.ankleRing = (ctx, f, a = 1) => {
    const { J, M } = joints(ctx, f), an = jointPt(ctx, M, J.LN.ank), up = jointPt(ctx, M, add(J.LN.ank, [0, -2.2])), s = f.s;
    ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = 'rgba(14,9,7,.8)'; ctx.lineWidth = 1.1 * s;
    ctx.beginPath(); ctx.ellipse(up[0], up[1], 3.3 * s, 1.0 * s, -.08, 0, PI); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.45)'; ctx.lineWidth = .7 * s; ctx.setLineDash([1.6 * s, 1.4 * s]);
    ctx.beginPath(); ctx.moveTo(up[0] - 2 * s, up[1] + 1 * s); ctx.quadraticCurveTo(an[0] - 9 * s, FL + 6, an[0] - 22 * s, FL + 10); ctx.stroke(); ctx.setLineDash([]);
    ctx.restore();
  };
  // eşikli çözülme (plan içi geçiş; iki levha saydamlıkla karışmaz): drawB, m (0..1) ilerledikçe gürültü eşiğiyle açılır
  let NZ = null;
  S2.dissolve = (ctx, drawA, drawB, m, o = {}) => {
    if (m <= 0) return drawA(ctx); if (m >= 1) return drawB(ctx);
    const T = ctx.getTransform(); ctx.save(); drawA(ctx); ctx.restore();
    const bx = layer('s2b'); bx.setTransform(T); drawB(bx);
    if (!NZ) { const w = 320, h = 180, a = new Float32Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) a[y * w + x] = .65 * noise2(x * .02, y * .02, 11) + .35 * noise2(x * .07, y * .07, 17); NZ = { w, h, a, cv: makeCanvas(w, h) }; }
    const mx = NZ.cv.getContext('2d'), im = mx.createImageData(NZ.w, NZ.h), d = im.data, cx = (o.cx ?? .5) * NZ.w, cy = (o.cy ?? .5) * NZ.h, R = Math.hypot(NZ.w, NZ.h) * .7, thr = E.io2(m) * 1.5;
    for (let y = 0; y < NZ.h; y++) for (let x = 0; x < NZ.w; x++) { const v = Math.hypot(x - cx, y - cy) / R * (o.radial ?? .6) + NZ.a[y * NZ.w + x] * (1 - (o.radial ?? .6)) * 1.6; d[(y * NZ.w + x) * 4 + 3] = clamp((thr - v) / .02) * 255; }
    mx.putImageData(im, 0, 0);
    bx.setTransform(1, 0, 0, 1, 0, 0); bx.globalCompositeOperation = 'destination-in'; bx.drawImage(NZ.cv, 0, 0, CW, CH); bx.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s2b, 0, 0); ctx.restore();
  };

  // ── uyuyan Sokrates (sceneB'nin film uyarlaması; merkez notu 3): örtü göğüste (omuz ve yakın kol dışarıda), yakın kol örtünün üstünde gövde boyunca,
  //    avuç karnın üstünde; göğüs ve örtü kenarı nefesle iner kalkar. E24'teki ölüm örtüsü (yüze çekili) ile karışmaz. ──
  S2.sleeper = (ctx, t, o = {}) => {
    const s = o.s || 6.6, br = Math.sin(t * 1.25 + .4), awake = o.awake || 0, armUp = 0;
    // tur 2 (yönetmen): klasik uyku işareti. Kol dirsekten bükük, el başın altında yastıkta (uzak kol: başın ardından geçer, dirsek tepenin ötesinde);
    // baş hafif öne, göğse doğru; dizler belirgin kırık (örtü dizlerde tümsek); öbür kol örtünün altında. (yerel: +x göğüs yüzü = ekranda yukarı, +y ayak)
        const fS = { x: 0, y: 0, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 3, idle: .2, noFarArm: true,
      p: { torso: .04 + .02 * br, neck: (o.neck ?? .3) - .1 * awake, head: (o.head ?? .2) - .1 * awake, hipN: o.hipN ?? .7, knN: o.knN ?? 1.15, hipF: (o.hipN ?? .7) - .1, knF: (o.knN ?? 1.15) - .15, ankN: 0, ankF: 0, blink: 1 - awake, breath: br * 1.6,
        handN: 'flat', handF: 'flat', mouthFlat: true, shN: o.shA ?? PI + .7, elN: o.elA ?? -1.6, wrN: o.wrA ?? 1.2 }, ik: {} }; // yakın kol: dirsek yastıkta, ön kol başın altına katlanır, avuç yastıkta başın ardında
    const Wt = ctx.getTransform(), PX = o.px ?? 1290, PY = (o.by ?? BY) - 46;
    const enter = () => { ctx.save(); ctx.translate(PX, PY); ctx.rotate(-PI / 2); };
    enter(); const { J: JS, M: MS } = joints(ctx, fS); const R0 = ctx.getTransform(); const hpR = headPt(ctx, JS, MS, [0, -6]); ctx.restore();
    const hw = Wt.inverse().multiply(R0).transformPoint(new DOMPoint(hpR[0], hpR[1]));
    // yastık: yassı, şiltenin üstünde (başın ardında yuvarlak biçim yok: hale okunmasın)
    ctx.fillStyle = '#6A3119'; ctx.beginPath(); ctx.ellipse(hw.x - 10, (o.by ?? BY) - 24, 92, 24, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(201,112,63,.7)'; ctx.lineWidth = 2; ctx.stroke();
    enter();
    // önce beden (kol örtünün altında kalmasın diye kolu sonra ayrıca çizmiyoruz: figure kolu çizer, örtü kolun altından geçer)
    figure(ctx, { ...fS, extra: null });
    const L = q => jointPt(ctx, MS, q), kn = JS.LN.knee, kf = JS.LF.knee, an = JS.LN.ank, af = JS.LF.ank;
    const kT = kn[0] > kf[0] ? kn : kf, aT = an[1] > af[1] ? an : af, b = br * .7;
    // örtünün üst kenarı göğüs altından başlar (koltuk altı, y −20): omuz, göğüs ve kol açıkta
    const top = [[9.6 + b * .5, -19.6], [12.6 + b, -16.0], [11.6 + b * .6, -10], [10.4, -3], [kT[0] + 5.0, kT[1] - 4], [kT[0] + 5.6, kT[1] + 2.4], [aT[0] + 8.0, aT[1] - 4.5], [aT[0] + 11.5, aT[1] + 1.5], [aT[0] + 9.0, aT[1] + 8.5]];
    const HEM = -15.2, y0 = -19.2, y1 = aT[1] + 11, nS = 8, hem = [];
    for (let k = 0; k <= nS; k++) { const yy = lerp(y1, y0, k / nS); hem.push([HEM + (k % 2 ? 1.1 : -.4) + (k === 0 || k === nS ? 3 : 0), yy]); }
    const cw = top.concat(hem).map(L);
    ctx.save(); ctx.beginPath(); spline(ctx, cw, true, .8); ctx.fillStyle = '#6E331B'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = SK.ink; ctx.stroke();
    ctx.clip(); ctx.strokeStyle = 'rgba(201,112,63,.55)'; ctx.lineCap = 'round';
    const folds = [[[10, -12], [-6, -9]], [[10, -4], [-6, -1]], [[kT[0] + 3, kT[1] - 5], [-5, kT[1] - 7]], [[kT[0] + 4, kT[1] + 2], [-4, kT[1] + 7]], [[aT[0] + 3, aT[1] - 4], [-5, aT[1] - 1]], [[aT[0] + 9, aT[1] + 4], [-2, aT[1] + 8]]];
    folds.forEach(([a, c], i) => { const A_ = L(a), C_ = L(c), m = L([(a[0] + c[0]) / 2 + 2.5, (a[1] + c[1]) / 2 + (i % 2 ? 2 : -1.5)]); ctx.lineWidth = i % 2 ? 2 : 2.8; ctx.beginPath(); ctx.moveTo(...A_); ctx.quadraticCurveTo(...m, ...C_); ctx.stroke(); });
    for (let k = 1; k < nS; k++) { const yy = lerp(y1, y0, k / nS) + 1.2; const A_ = L([-9.2, yy]), C_ = L([HEM + .6, yy + .8]); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(...A_); ctx.lineTo(...C_); ctx.stroke(); }
    ctx.restore();
    // örtünün göğüsteki kenarı: kalın kıvrık bant (kenar bandı kil), nefesle kalkar
    const e0 = L([9.6 + b * .5, -19.4]), e1 = L([4, -20.6]), e2 = L([-8.8, -19.6]);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(...e2); ctx.quadraticCurveTo(...e1, ...e0); ctx.stroke();
    // yakın kol örtünün üstünde: omuzdan dirseğe gövde boyunca, ön kol karnın üstünde, avuç örtüde (kalkık değil)
    ctx.restore();
    return { head: [hw.x, hw.y] };
  };
  // tek konturlu kol (yatan figür ve yakın plan için): omuz → dirsek → bilek tek yol; el avuç aşağı, parmaklar birleşik
  S2.flatArm = (ctx, sh, el, wr, s, o = {}) => {
    const w0 = 3.7 * s, w1 = 2.5 * s, w2 = 1.7 * s, off = (a, b, w) => { const d = sub(b, a), l = len(d) || 1; return [-d[1] / l * w, d[0] / l * w]; };
    const n0 = off(sh, el, w0), n1 = off(sh, wr, w1), n2 = off(el, wr, w2), hd = sub(wr, el), hl = len(hd) || 1, hu = scl(hd, 1 / hl);
    const tip = add(wr, scl(hu, 6.5 * s)), side = [-hu[1], hu[0]];
    const pts = [add(sh, n0), add(el, n1), add(wr, n2), add(add(wr, scl(hu, 3.5 * s)), scl(side, 1.9 * s)), tip, add(add(wr, scl(hu, 3.6 * s)), scl(side, -1.6 * s)), sub(wr, n2), sub(el, scl(n1, .9)), sub(sh, n0)];
    ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .7); ctx.fillStyle = o.col || SK.clay; ctx.fill(); ctx.lineWidth = o.lw || .42 * s; ctx.strokeStyle = SK.ink; ctx.lineJoin = 'round'; ctx.stroke();
    // iki kısa kazıma: dirsek kıvrımı ve parmak ayrımı (eklem diski yok)
    ctx.lineWidth = .26 * s; ctx.beginPath(); const ec = add(el, scl(n1, -.2)); ctx.moveTo(...add(ec, scl(hu, -1.2 * s))); ctx.quadraticCurveTo(...add(ec, scl(side, .8 * s)), ...add(ec, scl(hu, 1.2 * s))); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(...add(wr, scl(hu, 3.4 * s))); ctx.lineTo(...add(wr, scl(hu, 5.6 * s))); ctx.stroke();
    ctx.restore();
  };

  // ── zaman kısaltmaları ──
  const w = (id, s, n = 0, e = false) => Wd(id, s, n, e);
  const r = (t, a, b, e = E.io2) => ramp(t, a, b, e);

  // P036 · orta · D03 · Hücre: Sokrates oturur, ayak bileğinde belirsiz bir halka
  //   D03@bekledi: pencereden ışık kayar
  plan('P036', (ctx, st) => {
    const t = st.t, tB = w('D03', 'bekledi'), tZ = w('D03', 'zincir');
    S2.cam(ctx, st, [1060, 600, 1.12], [1010, 610, 1.2]);
    S2.room(ctx, t, { day: .35, sun: .2, patch: lerp(.05, .25, r(t, tB - .2, tB + 2.2)), door: 0, lamp: .6 });
    S2.bed(ctx);
    const f = S2.seated({ x: 1150, seat: BY - 8, s: 6.6, dir: -1, lk: LK_SOK, seed: 3, idle: .6, feet: [24, 19], p: { torso: .06, neck: .1, head: .16 + .06 * r(t, tB, tB + 1) } });
    Object.assign(f.ik, S2.lapHands(ctx, f, .35));
    figure(ctx, f);
    S2.ankleRing(ctx, f, .55 + .35 * r(t, tZ - .2, tZ + .5));
  });
  // P042 · orta · D09 · Kapı B planı (merkez notu 3): örtü göğüste, bir kol dışarıda, nefes; Kriton taburede, elleri dizinde
  //   D09@kıyamadı: Kriton elini uzatır, geri çeker · D09@bekledi: pencere ağarır · ara: D09@oturup elleri dizde birleşir
  plan('P042', (ctx, st) => {
    const t = st.t, tK = w('D09', 'kıyamadı'), tO = w('D09', 'oturup'), tBk = w('D09', 'bekledi');
    S2.cam(ctx, st, [1000, 560, 1.0], [1060, 600, 1.08]);
    S2.room(ctx, t, { day: .35 + .5 * r(t, tBk - .2, tBk + 1.6, E.sine), sun: 0, door: 0, lamp: 1 });
    S2.bed(ctx);
    S2.sleeper(ctx, t);
    S2.stool(ctx);
    const reach = r(t, tK - .25, tK + .45) * (1 - r(t, tK + .75, tK + 1.5)), clasp = r(t, tO - .1, tO + .7), look = r(t, tBk - .1, tBk + .8);
    const f = S2.seated({ x: 662, seat: FL - 160, s: 6.4, lk: LK_KRI, seed: 17, idle: .5, feet: [25.6, 20], p: { torso: .04 + .1 * reach, neck: .06 + .05 * look + .06 * reach, head: .12 + .1 * look } });
    const h = S2.lapHands(ctx, f, clasp);
    h.hN = lerp2(h.hN, [830, 560], reach * .9); // uyuyana doğru havada, değmeden (yatağa tutunmaz)
    Object.assign(f.ik, h);
    figure(ctx, f);
  });
  // ── ortak yerleşim ──
  const SOK = { x: 1240, seat: BY - 8, s: 6.6 }, KRI = { x: 662, seat: FL - 160, s: 6.4 };
  S2.SOK = SOK; S2.KRI = KRI;
  const sok = (o = {}) => S2.seated({ x: SOK.x, seat: SOK.seat, s: SOK.s, dir: -1, lk: LK_SOK, seed: 3, idle: .6, feet: [24, 19], ...o });
  const kri = (o = {}) => S2.seated({ x: KRI.x, seat: KRI.seat, s: KRI.s, dir: 1, lk: LK_KRI, seed: 17, idle: .5, feet: [25.6, 20], ...o });
  S2.sok = sok; S2.kri = kri;
  // yürüyen figür (walk.js; ayak kaymaz): x konumu, o: {lk, s, dir, sty, stand, ik, p, tint}
  S2.walker = (ctx, t, x, o) => {
    const go = () => S2.walk(ctx, x, o.s, t, o.dir, o);
    if (!o.tint) return go();
    const T = ctx.getTransform(), lx = layer('fig2'); lx.setTransform(T); const c0 = ctx; ctx = lx; go(); ctx = c0;
    lx.globalCompositeOperation = 'source-atop'; lx.setTransform(1, 0, 0, 1, 0, 0); lx.fillStyle = o.tint; lx.fillRect(0, 0, CW, CH); lx.globalCompositeOperation = 'source-over';
    c0.save(); c0.setTransform(1, 0, 0, 1, 0, 0); c0.drawImage(LY.fig2, 0, 0); c0.restore();
  };
  // kundaklı bebek: kumaş kozası + küçük baş (saç başlığı koyu); (x, y) kozanın ortası, a açı, s ölçek. Başın çevresinde halka ya da ışık yok.
  // K4 (Fable hassasiyet [5]): çizgili koza bohça/somun okunuyordu → kundaksız küçük çocuk: tunik, sarkan bacaklar, anneye uzanan kol, büyük kıvırcık baş
  S2.baby = (ctx, x, y, s, a, t) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s);
    const br = Math.sin(t * 2.4) * .15, kick = Math.sin(t * 1.7) * .25;
    ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    // bacaklar (gövdenin kuyruk ucundan sarkar)
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = .4;
    for (const [dx, k] of [[-5.6, 0], [-4.2, 1]]) { ctx.save(); ctx.translate(dx, 2.6); ctx.rotate(.9 + .25 * k + kick * (k ? -1 : 1));
      ctx.beginPath(); ctx.roundRect(-1.1, 0, 2.2, 6.4, 1.1); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.ellipse(.6, 6.6, 1.6, .9, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); }
    // gövde: kısa tunik
    ctx.fillStyle = '#8E4A2C'; ctx.beginPath(); spline(ctx, [[-7, -.6], [-3, -3.6 - br], [3.2, -3.9 - br], [6.6, -2.4], [7.0, 1.2], [3.6, 3.6], [-3, 3.8], [-7.2, 2.4]], true, .8); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.5)'; ctx.lineWidth = .3; ctx.beginPath(); ctx.moveTo(-6.6, 2.0); ctx.quadraticCurveTo(-3, 3.2, 1, 3.4); ctx.stroke();
    // kol: omuzdan anneye doğru yukarı uzanır
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = .4;
    ctx.save(); ctx.translate(4.2, -2.6); ctx.rotate(-1.15 + .1 * Math.sin(t * 1.3)); ctx.beginPath(); ctx.roundRect(-1, -1, 7.2, 2, 1); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.arc(7.2, 0, 1.25, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore();
    // baş: büyük, kıvırcık saçlı, profil (açık göz)
    ctx.save(); ctx.translate(10.2, -3.0); ctx.rotate(-a - .15); ctx.scale(1.35, 1.35); // baş ekrana göre dik, yüz sağa (anneye)
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = .32;
    ctx.beginPath(); spline(ctx, [[-3.6, -.4], [-2.6, -3.4], [.6, -4.2], [3.2, -2.6], [4.0, -.6], [4.6, .2], [3.9, .7], [3.6, 1.9], [2.4, 3.2], [-.6, 3.6], [-3.0, 2.4]], true, .8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.moveTo(-3.6, .2); ctx.quadraticCurveTo(-3.4, -3.9, .9, -4.2); ctx.quadraticCurveTo(-.2, -2.6, -1.6, .8); ctx.closePath(); ctx.fill();
    for (const [cx, cy] of [[-3.2, -2.4], [-2.2, -3.6], [-.8, -4.3], [-3.7, -.9]]) { ctx.beginPath(); ctx.arc(cx, cy, .75, 0, TAU); ctx.fill(); }
    ctx.beginPath(); ctx.arc(2.2, -1.0, .38, 0, TAU); ctx.fill();
    ctx.restore();
    ctx.restore();
  };
  // ağız açık (kadın başında motor ağız açmıyor): baş yerelinde dudak noktasına koyu kesik
  S2.mouth = (ctx, f, mo) => {
    if (mo <= .02) return;
    const { J, M } = joints(ctx, f), a = headPt(ctx, J, M, [6.0, -4.1]), b = headPt(ctx, J, M, [4.4, -3.7]), c = headPt(ctx, J, M, [5.4, -3.6 + 1.7 * mo]);
    ctx.save(); ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo(...headPt(ctx, J, M, [5.1, -4.15]), ...b); ctx.quadraticCurveTo(...c, ...a); ctx.closePath(); ctx.fill(); ctx.restore();
  };
  // gövde yerel noktasının dünyası (el hedefi için)
  S2.bodyPt = (ctx, f, q) => { const { J, M } = joints(ctx, f); return jointPt(ctx, M, rot(q, J.T)); };

  // P037 · yakın · D04 · Sokrates balmumu tableti dizine koyar; tablet arkadan görünür, yazı görünmez
  //   D04@şiir: kalem tablete değer · ara: D04@hayatında tablet dize iner
  S2.tablet = (ctx, x, y, w, h, a, o = {}) => { // arka yüz: düz ahşap, sapında delik yok; üst kenarda balmumunun ince koyu çizgisi; yazı yok
    ctx.save(); ctx.translate(x, y); ctx.rotate(a);
    ctx.fillStyle = '#8E4826'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#1C120D'; ctx.fillRect(-w / 2 + 4, -h / 2 + 2, w - 8, 5);
    ctx.strokeStyle = 'rgba(14,9,7,.35)'; ctx.lineWidth = 1.3; for (const k of [-.22, .18]) { ctx.beginPath(); ctx.moveTo(k * w, -h / 2 + 12); ctx.bezierCurveTo(k * w + 6, -h / 6, k * w - 6, h / 6, k * w + 2, h / 2 - 10); ctx.stroke(); }
    ctx.restore();
  };
  plan('P037', (ctx, st) => {
    const t = st.t, tH = w('D04', 'hayatında'), tS = w('D04', 'şiir'), tB = w('D04', 'başladı');
    S2.cam(ctx, st, [1170, 520, 2.0], [1150, 525, 2.12]);
    S2.room(ctx, t, { day: .4, sun: .3, lamp: .8 });
    S2.bed(ctx);
    const f = sok({ p: { torso: .16, neck: .24, head: .34, handN: 'fist', handF: 'flat' } });
    const { J, M } = joints(ctx, f), kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
    // tablet uzak elde, dizin üstünde dik tutulur; ön yüzü (balmumu) Sokrates'e, izleyiciye arka yüzü (ahşap) döner
    const down = r(t, st.at - .2, tH + .4, E.out3), touch = r(t, tS - .3, tS + .05) * (1 - .4 * r(t, tB, tB + .5)) + .25 * Math.max(0, Math.sin((t - tS) * 6)) * r(t, tS, tS + .3) * (1 - r(t, tB - .3, tB));
    const tb = [lerp(kn[0], hip[0], .45) - 20, kn[1] - 70 - 40 * (1 - down)], ta = .12;
    const top = tb[1] - 60, hand = [tb[0] + 34, top - 52 + 22 * touch], tip = [tb[0] + 4, top + 16];
    f.ik.hN = hand; f.ik.hF = [tb[0] + 10, tb[1] + 40];
    figure(ctx, f);
    S2.tablet(ctx, tb[0], tb[1], 86, 120, ta);
    // kamış kalem yumruktan tabletin üst kenarının arkasına iner (uç tabletin arkasında: yazı görünmez)
    ctx.save(); ctx.beginPath(); ctx.rect(-400, -400, 3000, top + 400 - 1); ctx.clip();
    ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hand[0] + 8, hand[1] - 6); ctx.lineTo(tip[0], tip[1]); ctx.stroke(); ctx.restore();
  });
  // P040 · ayrıntı · D07 · Tablet: balmumu güneşte yumuşar, iz silinir (izler harf değil: kıvrık çentikler)
  //   D07@şüpheli: tablet boşalır · ara: D07@ulaşmadı güneş tablete varır; D07@aktarır izlerin yarısı silinmiş
  plan('P040', (ctx, st) => {
    const t = st.t, tU = w('D07', 'ulaşmadı'), tA = w('D07', 'aktarır'), tSu = w('D07', 'şüpheli');
    S2.cam(ctx, st, [960, 540, 1.0], [960, 560, 1.12]);
    ctx.fillStyle = '#5A2A16'; ctx.fillRect(-400, -400, 2800, 1900);
    ctx.strokeStyle = 'rgba(201,112,63,.28)'; ctx.lineWidth = 3; for (let k = 0; k < 9; k++) { ctx.beginPath(); ctx.moveTo(-400, 80 + k * 130 + Math.sin(k) * 20); ctx.bezierCurveTo(500, 40 + k * 130, 1300, 120 + k * 130, 2400, 70 + k * 130); ctx.stroke(); }
    // tablet (ön yüz): ahşap çerçeve + koyu balmumu
    const X = 960, Y = 560, Wt = 820, Ht = 560;
    ctx.save(); ctx.translate(X, Y); ctx.rotate(-.07); ctx.translate(-X, -Y);
    ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(X + Wt / 2 + 40, Y - 200); ctx.lineTo(X + Wt / 2 + 90, Y + 260); ctx.stroke();
    ctx.fillStyle = '#B9653A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(X - Wt / 2, Y - Ht / 2, Wt, Ht, 14); ctx.fill(); ctx.stroke();
    const melt = r(t, tU, tSu + .3, E.sine), sun = r(t, st.at, tU + .4, E.out2);
    ctx.fillStyle = `rgb(${Math.round(lerp(28, 52, melt))},${Math.round(lerp(18, 30, melt))},${Math.round(lerp(12, 20, melt))})`; ctx.fillRect(X - Wt / 2 + 40, Y - Ht / 2 + 40, Wt - 80, Ht - 80);
    // izler: kısa kıvrık çentik dizileri (okunur harf yok); güneşle yumuşar, sırayla silinir
    const R = rng(41);
    ctx.save(); ctx.beginPath(); ctx.rect(X - Wt / 2 + 40, Y - Ht / 2 + 40, Wt - 80, Ht - 80); ctx.clip(); ctx.lineCap = 'round';
    for (let row = 0; row < 7; row++) for (let k = 0; k < 9; k++) {
      const x0 = X - Wt / 2 + 80 + k * 76 + R() * 14, y0 = Y - Ht / 2 + 90 + row * 62, seg = 3 + Math.floor(R() * 3), order = (row * 9 + k) / 63;
      const fade = clamp(1 - (melt * 1.4 - order * .4)); if (fade <= 0) continue;
      ctx.strokeStyle = `rgba(201,112,63,${(.75 * fade).toFixed(3)})`; ctx.lineWidth = 3.2 * (.5 + .5 * fade);
      ctx.beginPath(); ctx.moveTo(x0, y0); for (let i = 1; i <= seg; i++) ctx.quadraticCurveTo(x0 + i * 16 - 8, y0 + (i % 2 ? -12 : 10) * fade, x0 + i * 16, y0 + (R() - .5) * 6 * fade); ctx.stroke();
    }
    ctx.restore(); ctx.restore();
    // güneş lekesi (pencere demirlerinin dikey gölgeleriyle) sağdan kayar
    const px = lerp(1500, 520, sun * .6 + melt * .4);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = 'rgba(236,204,150,.16)';
    ctx.beginPath(); ctx.moveTo(px, -200); ctx.lineTo(px + 900, -200); ctx.lineTo(px + 700, 1300); ctx.lineTo(px - 200, 1300); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.fillStyle = 'rgba(11,10,12,.32)'; for (const k of [.22, .48, .74]) { const bx = px + 900 * k; ctx.beginPath(); ctx.moveTo(bx, -200); ctx.lineTo(bx + 36, -200); ctx.lineTo(bx + 36 - 200, 1300); ctx.lineTo(bx - 200, 1300); ctx.fill(); }
  });
  // P041 · geniş · D08 · Şafak öncesi: gardiyan kapıyı açar, Kriton girer; Sokrates arkada uyur
  //   D08@iyilik: gardiyan başını eğip geri çekilir · ara: D08@şafaktan kapı aralanır; D08@girdi Kriton içeri adım atar
  plan('P041', (ctx, st) => {
    const t = st.t, tSf = w('D08', 'şafaktan'), tKr = w('D08', 'kriton'), tG = w('D08', 'girdi'), tI = w('D08', 'iyilik'), tY = w('D08', 'yapmıştı');
    S2.cam(ctx, st, [900, 560, .92], [860, 580, .98]);
    const open = r(t, tSf - .2, tSf + 1.2) * (1 - .55 * r(t, tI + .6, tI + 2.0));
    const back = r(t, tI + .35, tI + 1.6), bow = r(t, tI - .2, tI + .35) * (1 - .5 * back);
    S2.room(ctx, t, { day: .25, sun: 0, door: open, doorLight: [255, 180, 110], doorA: .8, lamp: .7,
      inDoor: c => shadedFigure(c, S2.standing({ x: 262 - 70 * back, s: 4.9, dir: 1, lk: S2.LK_OGR[3], seed: 61, p: { torso: .02 + .25 * bow, neck: .1 + .35 * bow, head: .1 + .2 * bow, shN: .2, elN: .3 } }), { tint: 'rgba(10,8,8,.62)' }) });
    S2.bed(ctx); S2.sleeper(ctx, t); S2.stool(ctx);
    // Kriton: kapıdan içeri yürür (walk.js), taburenin önünde durur
    const kx = lerp(250, 560, r(t, tKr - .1, tY, E.lin)), stand = r(t, tY - .5, tY + .3);
    if (t > tKr - .1) {
      const clipX = S2.DOOR.x;
      ctx.save(); ctx.beginPath(); ctx.rect(clipX, -400, 3000, 2000); ctx.clip();
      S2.walker(ctx, t, kx, { lk: LK_KRI, s: 6.0, dir: 1, stand, stride: 24, p: { neck: .08, head: .1 } });
      ctx.restore();
    }
  });
  // P043 · yakın · D10 · Kriton'un yüzü: endişe; D10@Sokrates: yatay kayma, Sokrates uyanmış ve sakin (yatağın kenarında oturur)
  //   ara: D10@görülmüştü kaş çatılır, baş öne; D10@limana pencereye bakar; D10@olsun Sokrates başını hafifçe eğer
  plan('P043', (ctx, st) => {
    const t = st.t, tG = w('D10', 'görülmüştü'), tL = w('D10', 'limana'), tS = w('D10', 'sokrates'), tO = w('D10', 'olsun');
    const pan = r(t, tS - .3, tS + 1.1, E.io3);
    const kriHead = [712, 445], sokHead = [1195, 410];
    camAt(ctx, lerp(kriHead[0] + 10, sokHead[0] - 10, pan), lerp(kriHead[1] + 30, sokHead[1] + 30, pan), 2.6 + .05 * st.p);
    S2.room(ctx, t, { day: .45, sun: .1, lamp: .8 });
    S2.bed(ctx);
    const glance = r(t, tL - .2, tL + .4) * (1 - r(t, tL + 1.4, tL + 2.0)), worry = r(t, tG - .2, tG + .5);
    const fs = S2.seated({ x: SOK.x, seat: SOK.seat, s: SOK.s, dir: -1, lk: LK_SOK, seed: 3, idle: .5, feet: [24, 19], p: { torso: .04, neck: .04 + .08 * r(t, tO - .2, tO + .4), head: .08, mouthFlat: true } });
    Object.assign(fs.ik, S2.lapHands(ctx, fs, .2));
    figure(ctx, fs);
    S2.stool(ctx);
    const fk = kri({ sleeve: true, p: { torso: .1 + .06 * worry, neck: .1 + .12 * worry - .3 * glance, head: .1 + .1 * worry - .2 * glance, scowl: .2 + .5 * worry, brow: .3 * worry } });
    Object.assign(fk.ik, S2.lapHands(ctx, fk, 1));
    figure(ctx, fk);
  });
  // P045 · orta · D12 · Kriton ayakta, kapıyı gösterir (başı Sokrates'e dönük); D12@büyütecektin: oturur, başı önde
  //   ara: D12@Ya kolu iner, avucu Sokrates'e açılır
  plan('P045', (ctx, st) => {
    const t = st.t, tYa = w('D12', 'ya'), tB = w('D12', 'büyütecektin');
    S2.cam(ctx, st, [840, 560, 1.12], [860, 600, 1.2]);
    S2.room(ctx, t, { day: .55, sun: .2, door: .35, doorLight: [200, 205, 215], doorA: .5, lamp: .6 });
    S2.bed(ctx);
    const fs = sok({ x: 1180, p: { neck: .12, head: .14 } }); Object.assign(fs.ik, S2.lapHands(ctx, fs, .6)); figure(ctx, fs);
    S2.stool(ctx);
    // Kriton: ayaklar yerde sabit (IK), leğen geriye ve aşağı tabureye iner
    const sit = r(t, tB - .15, tB + 1.0), s = KRI.s, d = -1, feet = [[KRI.x + d * 22 * s, FL - 3, 0], [KRI.x + d * 15 * s, FL - 3, 0]];
    const px = lerp(KRI.x + d * 18 * s, KRI.x, sit), py = lerp(FL - 46.4 * s, KRI.seat - 2 * s, sit) - 10 * Math.sin(sit * PI);
    const lower = r(t, tYa - .2, tYa + .6);
    const f = { x: px, y: py, s, dir: d, sty: STY.red, lk: LK_KRI, seed: 17, idle: .5,
      p: { torso: .05 + .22 * Math.sin(sit * PI) + .1 * sit, neck: .1 + .3 * sit, head: .12 + .25 * sit, headBack: sit < .5, headBackA: .12, handN: lower > .5 ? 'open' : 'point', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, scowl: .3 },
      ik: { fN: feet[0], fF: feet[1] } };
    if (sit > .02) f.preArm = (G, J) => { G.drapeCol = LK_KRI.himCol; lapDrape(G, J); };
    const sh = S2.bodyPt(ctx, f, [.6, -26.6]);
    const point = [sh[0] - 28 * s, sh[1] + 7 * s], openP = [sh[0] + 200, sh[1] + 120]; // kol omuz hizasının altında (kalkık kol/selam okunmasın)
    const lap = S2.lapHands(ctx, { ...f, x: KRI.x, y: KRI.seat - 2 * s, ik: { fN: feet[0], fF: feet[1] } }, 1);
    f.ik.hN = sit > 0 ? lerp2(lerp2(point, openP, lower), lap.hN, sit) : lerp2(point, openP, lower);
    f.ik.hF = lerp2([px + 4 * s * d, py + 4 * s], lap.hF, sit);
    figure(ctx, f);
  });
  // P047 · yakın · D14 · Sokrates kapıya bakar (kapı aralığından ışık yüzünde); D14@şehir: gözleri kısılır
  //   ara: D14@Mahkemelerin baş kapıya kalkar
  plan('P047', (ctx, st) => {
    const t = st.t, tM = w('D14', 'mahkemelerin'), tS = w('D14', 'şehir');
    S2.cam(ctx, st, [1150, 420, 2.4], [1140, 425, 2.55]);
    S2.room(ctx, t, { day: .3, sun: 0, lamp: .5 });
    S2.bed(ctx);
    const up = r(t, tM - .2, tM + .8), sq = r(t, tS - .1, tS + .35);
    const f = sok({ p: { torso: .02, neck: .1 - .12 * up, head: .12 - .1 * up, blink: .45 * sq, scowl: .45 * sq, mouthFlat: true } });
    Object.assign(f.ik, S2.lapHands(ctx, f, .5));
    // kapı aralığından gelen sıcak ışık yalnız figürün kapıya bakan yüzünde (duvarda ışık sütunu yok: hale/ilahi ışık okunmasın)
    const fl = .8 + .1 * Math.sin(t * 6.3) + .06 * Math.sin(t * 11.1), hx = S2.head(ctx, f, [6, -6]);
    shadedFigure(ctx, f, { light: { x: hx[0] - 40, y: hx[1] + 20, r: 260, c: 'rgba(255,176,100,A)', a: .9 * fl } });
  });
  // P050 · yakın · D17 · Sokrates Kriton'a döner (baş kapıdan aşağı Kriton'a iner); D17@duyamıyorum: gözlerini kapar
  //   ara: D17@döndü baş iner; D17@yankılanıyor baş hafifçe yana eğilir (dinler)
  plan('P050', (ctx, st) => {
    const t = st.t, tD = w('D17', 'döndü'), tY = w('D17', 'yankılanıyor'), tDu = w('D17', 'duyamıyorum');
    S2.cam(ctx, st, [1110, 440, 2.1], [1130, 450, 2.25]);
    S2.room(ctx, t, { day: .4, sun: .1, lamp: .6 });
    S2.bed(ctx);
    const turn = r(t, tD - .3, tD + .7), lis = r(t, tY - .2, tY + .6), cl = r(t, tDu - .1, tDu + .5);
    const f = sok({ p: { torso: .04 + .06 * turn, neck: -.04 + .22 * turn + .05 * lis, head: -.02 + .2 * turn - .08 * lis, blink: cl, mouthFlat: true } });
    Object.assign(f.ik, S2.lapHands(ctx, f, .5));
    figure(ctx, f);
  });
  // P051 · geniş · D18 · Kriton başı önde; Sokrates yerinde oturur; D18@kaçmadı: kapı yavaşça kapanır; D18@yerinde: kamera durur
  //   ara: D18@kalmadı Kriton'un başı iner
  plan('P051', (ctx, st) => {
    const t = st.t, tK = w('D18', 'kalmadı'), tKc = w('D18', 'kaçmadı'), tY = w('D18', 'yerinde');
    const u = clamp((t - st.at) / (tY - st.at)), c = camMix([900, 560, .9], [980, 580, 1.0], u, E.out2);
    S2.camK(ctx, c);
    const shut = r(t, tKc - .1, tKc + 2.4, E.sine);
    S2.room(ctx, t, { day: .5, sun: .1, door: .55 * (1 - shut), doorLight: [205, 210, 220], doorA: .55, lamp: .5 });
    S2.bed(ctx);
    const fs = sok({ p: { torso: -.02, neck: .02, head: .06 } }); Object.assign(fs.ik, S2.lapHands(ctx, fs, .2)); figure(ctx, fs);
    S2.stool(ctx);
    const dn = r(t, tK - .2, tK + .9);
    const fk = kri({ p: { torso: .14 + .12 * dn, neck: .2 + .25 * dn, head: .2 + .2 * dn } }); Object.assign(fk.ik, S2.lapHands(ctx, fk, 1)); figure(ctx, fk);
  });
  // P055 · orta-yakın · E03 · İçeride Ksanthippe, kucağında küçük oğul, Sokrates'in yanında; E03@oturuyordu: başını kaldırır
  //   ara: E03@kucağında bebek kıpırdar
  const ksa = (o = {}) => S2.seated({ x: 1400, seat: SOK.seat, s: 6.2, dir: -1, lk: S2.LK_KSA, sty: S2.STY_F, seed: 29, idle: .5, feet: [23, 18], ...o });
  const holdBaby = (ctx, f, t, wig = 0) => {
    const c = S2.bodyPt(ctx, f, [10.5, -17]); f.ik.hN = [c[0] + 4 * f.dir, c[1] + 38]; f.ik.hF = [c[0] - 26 * f.dir, c[1] - 30];
    figure(ctx, f);
    S2.baby(ctx, c[0] + 16 * f.dir, c[1] + 4, 5.3, (f.dir < 0 ? PI + .75 : -.75) + .05 * wig, t);
  };
  plan('P055', (ctx, st) => {
    const t = st.t, tKu = w('E03', 'kucağında'), tO = w('E03', 'oturuyordu');
    S2.cam(ctx, st, [1250, 470, 1.55], [1260, 480, 1.65]);
    S2.room(ctx, t, { day: .8, sun: .7, patch: .1 + .05 * st.p, lamp: 0, door: 0 });
    S2.bed(ctx);
    const fs = sok({ x: 1110, p: { neck: .14, head: .1 } }); Object.assign(fs.ik, S2.lapHands(ctx, fs, .3)); figure(ctx, fs);
    const up = r(t, tO - .1, tO + .7), wig = Math.sin((t - tKu) * 5) * r(t, tKu, tKu + .4) * (1 - r(t, tKu + 1.4, tKu + 2));
    holdBaby(ctx, ksa({ p: { torso: .12 - .06 * up, neck: .38 - .4 * up, head: .3 - .3 * up } }), t, wig);
  });
  // P056 · yakın · E04 · Ksanthippe haykırır (profil, ağız açık); E04@son: eli göğsüne
  //   ara: E04@haykırdı ağız açılır, baş kalkar
  plan('P056', (ctx, st) => {
    const t = st.t, tH = w('E04', 'haykırdı'), tS = w('E04', 'son'), tK = w('E04', 'konuşuyorsun', 0, true);
    // tur 2: haykırış bedenle: baş geriye ve yukarı, gövde geri, serbest el göğse; bebek öbür kolla göğse bastırılmış; çene açık profil
    S2.cam(ctx, st, [1345, 470, 1.95], [1335, 462, 2.08]);
    S2.room(ctx, t, { day: .8, sun: .7, patch: .15, lamp: 0 });
    S2.bed(ctx);
    const cry = r(t, tH - .2, tH + .25, E.out3) * (1 - .35 * r(t, tK, tK + .6)), hand = r(t, tS - .25, tS + .3), sob = Math.sin(t * 7.5) * .5 + .5;
    const f = ksa({ p: { torso: .1 - .2 * cry + .02 * sob * cry, neck: .2 - .62 * cry, head: .1 - .42 * cry, mouthFlat: false, breath: 1.4 * sob * cry } });
    const c = S2.bodyPt(ctx, f, [9.6, -13]), chest = S2.bodyPt(ctx, f, [5.6, -25]);
    f.ik.hN = lerp2([c[0] - 4, c[1] + 30], [chest[0] - 2, chest[1] + 6], Math.max(hand, .35 * cry)); f.p.wrN = -1.3 * Math.max(hand, .35 * cry); f.p.handN = 'flat';
    f.ik.hF = [c[0] + 10, c[1] + 4]; // bebeği göğse bastıran kol (gövdenin ardında)
    f.extra = S2.sleeve(S2.LK_KSA.himCol);
    figure(ctx, f);
    S2.baby(ctx, c[0] - 8, c[1] + 4, 5.3, PI + .55, t);
    S2.mouth(ctx, f, cry * (1.15 + .2 * sob));
  });
  // P057 · orta · E05 · Sokrates Kriton'a bakar; Kriton'un adamları Ksanthippe'yi götürür (göğsünü döver: kol bükük, avuç göğse); E05@götürdü: kapı kapanır
  //   ara: E05@baktı baş Kriton'a döner; E05@götürsün kapıda iki adam belirir; E05@ağlıyor Sokrates'in başı iner
  plan('P057', (ctx, st) => {
    const t = st.t, tB = w('E05', 'baktı'), tGs = w('E05', 'götürsün'), tA = w('E05', 'adamları'), tG = w('E05', 'götürdü'), tAg = w('E05', 'ağlıyor');
    S2.cam(ctx, st, [860, 560, 1.12], [900, 580, 1.2]);
    const open = r(t, tGs - .6, tGs + .3) * (1 - r(t, tG + .15, tG + 1.4, E.sine));
    const walkU = r(t, tGs + .2, tG + .2, E.lin);
    S2.room(ctx, t, { day: .8, sun: .8, patch: .25, door: open, doorLight: [236, 204, 150], doorA: .6, lamp: 0,
      inDoor: c => { for (const [k, x] of [[0, 215], [1, 300]]) shadedFigure(c, S2.standing({ x: x - 80 * walkU, s: k ? 5.0 : 4.8, dir: k ? 1 : -1, lk: S2.LK_OGR[k ? 0 : 3], seed: 70 + k, p: { shN: .1, elN: .4, neck: k ? .1 : .02 } }), { tint: 'rgba(12,10,10,.45)' }); } });
    S2.bed(ctx);
    const look = r(t, tB - .2, tB + .5), dn = r(t, tAg - .2, tAg + .8);
    const fs = sok({ x: 1290, p: { neck: .08 + .1 * look + .12 * dn, head: .1 + .1 * look + .1 * dn } }); Object.assign(fs.ik, S2.lapHands(ctx, fs, .4)); figure(ctx, fs);
    // Kriton ayakta, kapıya yakın (kapıyı tutar gibi değil; yana çekilmiş)
    const fk = S2.standing({ x: 880, s: 6.2, dir: 1, lk: LK_KRI, seed: 17, p: { torso: .04, neck: .1, head: .1, shN: .15, elN: .5, shF: .1, elF: .4 } });
    figure(ctx, fk);
    // Ksanthippe yürür: yataktan kapıya (sola); kol bükük, avuç göğse vurur (ritimli), bebek öbür kolda
    const kx = lerp(800, S2.DOOR.x + 10, walkU), beat = Math.max(0, Math.sin((t - tA) * 9));
    ctx.save(); ctx.beginPath(); ctx.rect(S2.DOOR.x + 6, -400, 3000, 2000); ctx.clip();
    if (walkU < 1) {
      const fF = S2.LK_KSA, s = 5.9;
      S2.walk(ctx, kx, s, t, -1, { sty: S2.STY_F, lk: fF, stand: walkU <= 0 ? 1 : 0, lean: .12, stride: 26, seed: 29,
        p: { neck: .3, head: .2, handN: 'fist', handF: 'flat', mouthFlat: false },
        ik: (() => { const c = [kx - 9 * s, FL - 47.6 * s - 20 * s]; return { hN: [c[0] - 2 * s + 1.2 * s * beat, c[1] + 2 * s], hF: [kx - 6 * s, FL - 47.6 * s - 8 * s] }; })() });
      S2.baby(ctx, kx - 10 * s, FL - 47.6 * s - 9 * s, 5.1, PI + .5, t);
    }
    ctx.restore();
  });
  // öğrenciler (dağınık: taburede, ayakta, duvara dayanmış; aynı yöne eğilen dizi ya da halka yok)
  const OGR = [ // [x, tür ('t' tabure, 'a' ayakta), yön, ölçek, lk, tohum, baş (eksi: yukarı)]
    [300, 'a', 1, 5.7, 0, 81, -.06], [520, 't', -1, 5.6, 1, 82, .02], // K4 (Fable hassasiyet [6]): ayaktaki kapıya kayar (395→300); oturan gencin yüzü onun karnına gömülü okunuyordu [1760, 't', -1, 5.8, 2, 83, .1], [1885, 'a', -1, 6.0, 3, 84, -.02], [2000, 't', 1, 5.5, 4, 85, -.16],
  ];
  const students = (ctx, t, o = {}) => OGR.forEach(([x0, k, d, s, li, sd, hd], i) => {
    const x = x0 + (o.dx || 0), lift = o.lift && o.lift[i] ? o.lift[i] : 0;
    if (o.only && !o.only.includes(i)) return;
    if (k === 't') { stool(ctx, x, FL, 100, 150); const f = S2.seated({ x, seat: FL - 150, s, dir: d, lk: S2.LK_OGR[li], seed: sd, idle: .7, feet: [24, 18], p: { torso: .06, neck: .04 + hd - .2 * lift, head: .06 + hd - .15 * lift } }); Object.assign(f.ik, S2.lapHands(ctx, f, (i % 2) * .7)); S2.fig(ctx, f, o.tint); }
    else S2.fig(ctx, S2.standing({ x, s, dir: d, lk: S2.LK_OGR[li], seed: sd, idle: .8, p: { torso: i === 3 ? -.04 : .02, neck: .02 + hd - .2 * lift, head: hd - .1 * lift, shN: .1, elN: .3 + .2 * (i % 2), shF: .05, elF: .5 } }), o.tint);
  });
  S2.students = students;
  // P058 · geniş · E06 · Öğrenciler hücrede dağınık oturur, gün ışığı kayar; E06@ruha: ışık turuncuya döner
  //   ara: E06@ölümdü bir öğrenci başını kaldırır
  plan('P058', (ctx, st) => {
    const t = st.t, tO = w('E06', 'ölümdü'), tR = w('E06', 'ruha');
    S2.cam(ctx, st, [1060, 560, .86], [1060, 570, .9]);
    const sun = lerp(.8, 1.0, st.p) + r(t, tR - .2, tR + 1.2, E.sine) * 1.0;
    S2.room(ctx, t, { day: .9, sun, patch: lerp(0, .8, st.p), door: 0, lamp: 0 });
    S2.bed(ctx);
    const fs = sok({ x: 1170, dir: 1, feet: [24, 19], p: { neck: .02, head: .04, smile: .3 } });
    fs.ik.fN = [1170 + 24 * SOK.s, FL - 3, 0]; fs.ik.fF = [1170 + 19 * SOK.s, FL - 3, 0];
    Object.assign(fs.ik, S2.lapHands(ctx, fs, .2)); fs.ik.hN = [fs.ik.hN[0] + 40, fs.ik.hN[1] - 40 - 20 * Math.sin(t * .9)]; figure(ctx, fs);
    S2.stool(ctx); const fk = kri({ p: { neck: .1, head: .1 } }); Object.assign(fk.ik, S2.lapHands(ctx, fk, .8)); figure(ctx, fk);
    students(ctx, t, { lift: [0, 0, r(t, tO - .2, tO + .6), 0, 0] });
  });
  // P059 · orta · E07 · Kriton sorar; E07@isteğin: öne eğilir · ara: E07@sordu başı kalkar
  plan('P059', (ctx, st) => {
    const t = st.t, tS = w('E07', 'sordu'), tI = w('E07', 'isteğin');
    S2.cam(ctx, st, [820, 520, 1.45], [840, 530, 1.55]);
    S2.room(ctx, t, { day: .9, sun: 1.6, patch: .85, lamp: 0 });
    S2.bed(ctx);
    const fs = sok({ x: 1150, p: { neck: .12, head: .1 } }); Object.assign(fs.ik, S2.lapHands(ctx, fs, .3)); figure(ctx, fs);
    S2.stool(ctx);
    const up = r(t, tS - .2, tS + .5), lean = r(t, tI - .25, tI + .5);
    const fk = kri({ sleeve: true, p: { torso: .06 + .22 * lean, neck: .12 - .1 * up + .1 * lean, head: .12 - .08 * up, browUp: .3 * up } });
    Object.assign(fk.ik, S2.lapHands(ctx, fk, .3 + .7 * lean, .75));
    figure(ctx, fk);
  });
  // P060 · yakın · E08 · Sokrates cevap verir (sağa, öğrencilere dönük); E08@yolu: eli kapıyı değil öğrencileri gösterir
  //   ara: E08@dedi baş kalkar; E08@değil baş hafifçe iki yana
  plan('P060', (ctx, st) => {
    const t = st.t, tD = w('E08', 'dedi'), tDe = w('E08', 'değil'), tY = w('E08', 'yolu');
    S2.cam(ctx, st, [1250, 470, 1.85], [1270, 475, 1.95]);
    S2.room(ctx, t, { day: .9, sun: 1.6, patch: .9, lamp: 0 });
    S2.bed(ctx);
    const up = r(t, tD - .2, tD + .5), shk = Math.sin((t - tDe) * 9) * r(t, tDe - .1, tDe + .2) * (1 - r(t, tDe + .6, tDe + 1.0)), g = r(t, tY - .35, tY + .45, E.out3);
    const f = S2.seated({ x: 1060, seat: SOK.seat, s: SOK.s, dir: 1, lk: LK_SOK, seed: 3, idle: .5, feet: [24, 19], sleeve: true, p: { torso: .06 - .04 * up, neck: .14 - .12 * up + .06 * shk, head: .1 - .06 * up, handN: g > .4 ? 'open' : 'flat', mouthFlat: true } });
    const lap = S2.lapHands(ctx, f, .3), sh = S2.bodyPt(ctx, f, [.6, -26.6]);
    f.ik.hN = lerp2(lap.hN, [sh[0] + 26 * SOK.s, sh[1] + 10 * SOK.s], g); f.ik.hF = lap.hF; f.p.wrN = -.6 * g;
    figure(ctx, f);
    // sağ kenarda öğrencilerin başları (kırpılmış, soğuk gölgede)
    students(ctx, t, { dx: -230, only: [2, 3], tint: 'rgba(16,14,20,.45)' });
  });
  // P061 · orta · E09 · Sokrates güler; E09@kaçmayayım: omuzları sarsılır
  //   ara: E09@gömelim Kriton'un başı iner; E09@güldü gülümseme açılır
  plan('P061', (ctx, st) => {
    const t = st.t, tG = w('E09', 'gömelim'), tGu = w('E09', 'güldü'), tK = w('E09', 'kaçmayayım');
    S2.cam(ctx, st, [930, 540, 1.28], [950, 545, 1.36]);
    S2.room(ctx, t, { day: .9, sun: 1.7, patch: .95, lamp: 0 });
    S2.bed(ctx);
    const sm = r(t, tGu - .2, tGu + .5), sh = r(t, tK - .1, tK + .2) * (1 - r(t, tK + 1.3, tK + 2.0)), shake = Math.sin((t - tK) * 16) * sh;
    const fs = sok({ x: 1130, p: { torso: .04 + .03 * shake, neck: .06 - .08 * sm + .04 * shake, head: .06 - .06 * sm, smile: 2.0 * sm, mouthOpen: .5 * sm * (1 + .5 * shake), mouthFlat: false, breath: 1.5 * shake } });
    Object.assign(fs.ik, S2.lapHands(ctx, fs, .4)); fs.ik.hN[1] -= 6 * shake; figure(ctx, fs);
    S2.stool(ctx);
    const dn = r(t, tG - .2, tG + .6) * (1 - .6 * sm);
    const fk = kri({ p: { torso: .1 + .08 * dn, neck: .12 + .25 * dn, head: .12 + .15 * dn } }); Object.assign(fk.ik, S2.lapHands(ctx, fk, .9)); figure(ctx, fk);
  });
  // P062 · yakın · E10 · Sokrates kendi göğsüne dokunur; E10@cesedi: plan içinde geçiş: boş yatak (örtü buruşuk, yastık)
  //   ara: E10@konuşan baş kalkar; E10@benim el göğse
  S2.emptyBed = (ctx, t) => {
    S2.room(ctx, t, { day: .8, sun: 1.8, patch: .95, lamp: 0 });
    S2.bed(ctx);
    ctx.fillStyle = '#6A3119'; ctx.beginPath(); ctx.ellipse(990, BY - 30, 78, 32, -.05, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(201,112,63,.7)'; ctx.lineWidth = 2; ctx.stroke();
    // örtü katlanmış, yatağın ayak ucundan öne sarkar (kıvrımlı etek; beden biçimi yok)
    ctx.fillStyle = '#6E331B'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    const hem = []; for (let k = 0; k <= 8; k++) hem.push([lerp(1640, 1380, k / 8), BY + 120 + (k % 2 ? 10 : -4)]);
    ctx.beginPath(); spline(ctx, [[1370, BY - 14], [1460, BY - 26], [1560, BY - 20], [1650, BY - 12], [1660, BY + 30]].concat(hem).concat([[1372, BY + 40]]), true, .7); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(201,112,63,.55)'; ctx.lineWidth = 2.2; for (let k = 1; k < 8; k++) { const x = lerp(1640, 1380, k / 8); ctx.beginPath(); ctx.moveTo(x + 6, BY + 4); ctx.quadraticCurveTo(x - 4, BY + 60, x + 2, BY + 118); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(1380, BY - 10); ctx.quadraticCurveTo(1510, BY - 4, 1652, BY - 6); ctx.stroke();
  };
  plan('P062', (ctx, st) => {
    const t = st.t, tK = w('E10', 'konuşan'), tB = w('E10', 'benim'), tC = w('E10', 'cesedi');
    const m = r(t, tC - .1, tC + 1.0, E.lin);
    const c0 = [1110, 440, 2.15], c1 = [1300, 600, 1.35], cc = camMix(c0, c1, m, E.io2);
    camAt(ctx, cc[0], cc[1], cc[2] + .05 * st.p);
    S2.dissolve(ctx, c => {
      S2.room(c, t, { day: .8, sun: 1.8, patch: .95, lamp: 0 }); S2.bed(c);
      const up = r(t, tK - .2, tK + .6), hd = r(t, tB - .35, tB + .25);
      const f = S2.seated({ x: 1080, seat: SOK.seat, s: SOK.s, dir: 1, lk: LK_SOK, seed: 3, idle: .5, feet: [24, 19], sleeve: true, p: { torso: .06 - .03 * up, neck: .12 - .1 * up + .06 * hd, head: .1 - .05 * up + .06 * hd, handN: 'flat', mouthFlat: true } });
      const lap = S2.lapHands(c, f, .3), ch = S2.bodyPt(c, f, [5.2, -19]);
      f.ik.hN = lerp2(lap.hN, ch, hd); f.ik.hF = lap.hF; f.p.wrN = -1.9 * hd; // avuç göğsün üstünde, parmaklar geriye-yukarı
      figure(c, f);
    }, c => S2.emptyBed(c, t), m, { cx: .6, cy: .55 });
  });
  // P063 · geniş · E11 · Öğrenciler dinler; konuşan Sokrates; E11@konuşması: kamera öğrencilerin yüzlerine kayar
  //   ara: E11@demekti Sokrates'in eli açılır; E11@duyuyorum bir öğrenci başını çevirir
  plan('P063', (ctx, st) => {
    const t = st.t, tD = w('E11', 'demekti'), tDu = w('E11', 'duyuyorum'), tK = w('E11', 'konuşması');
    const pan = r(t, tK - .4, tK + 1.6, E.io3), drift = clamp((t - st.at) / (tK - st.at));
    camAt(ctx, lerp(lerp(1000, 1060, drift), 1820, pan), lerp(560, 430, pan), lerp(lerp(.9, .95, drift), 2.0, pan));
    S2.room(ctx, t, { day: .85, sun: 1.85, patch: 1.0, door: 0, lamp: .3 });
    S2.bed(ctx);
    const op = r(t, tD - .2, tD + .6) * (1 - .5 * r(t, tD + 2.5, tD + 3.5));
    const fs = sok({ x: 1170, dir: 1, p: { neck: .02 + .02 * Math.sin(t * 2.1), head: .04, mouthOpen: .25 * Math.max(0, Math.sin(t * 7.3)) * (t < tK ? 1 : 0), mouthFlat: false, handN: op > .4 ? 'open' : 'flat' } });
    fs.ik.fN = [1170 + 24 * SOK.s, FL - 3, 0]; fs.ik.fF = [1170 + 19 * SOK.s, FL - 3, 0];
    Object.assign(fs.ik, S2.lapHands(ctx, fs, .2)); const sh = S2.bodyPt(ctx, fs, [.6, -26.6]); fs.ik.hN = lerp2(fs.ik.hN, [sh[0] + 20 * SOK.s, sh[1] + 14 * SOK.s], op); figure(ctx, fs);
    S2.stool(ctx); const fk = kri({ p: { neck: .14, head: .14 } }); Object.assign(fk.ik, S2.lapHands(ctx, fk, 1)); figure(ctx, fk);
    students(ctx, t, { lift: [0, 0, 0, r(t, tDu - .2, tDu + .6), .5 * pan] });
  });
  // P064 · orta · E12 · Çocuklar ve ailenin kadınları gelir; Sokrates konuşur; giderler; E12@gönderdi: kapı kapanır
  //   ara: E12@getirildi kapı açılır, çocuklar kapıda; E12@kadınları kadınlar arkada belirir; E12@konuştu Sokrates öne eğilir; E12@söyledi çocuklar kapıya döner
  plan('P064', (ctx, st) => {
    const t = st.t, tG = w('E12', 'getirildi'), tKa = w('E12', 'kadınları'), tKo = w('E12', 'konuştu'), tS = w('E12', 'söyledi'), tGo = w('E12', 'gönderdi');
    S2.cam(ctx, st, [700, 560, 1.1], [680, 570, 1.16]);
    const open = r(t, tG - .9, tG + .2) * (1 - r(t, tGo - .1, tGo + 1.3, E.sine));
    const turn = r(t, tS - .1, tS + .3), back = r(t, tS + .2, tGo + .2);
    // iki küçük ve bir büyük oğul: sıra değil (biri babasının dizinin dibinde, biri kapıya yakın, büyük olan ortada); kısa bukleli çocuk başı
    // 'söyledi'den sonra kapı aralığına döner; aralığa girince kapının kanadı önlerinden kapanır (kapı aralığına kırpılı çizilir)
    const kids = [[905, 3.4, 111, 1, -.05], [470, 3.9, 112, 1, .15], [660, 5.3, 113, 1, .08]], inside = back > .55;
    const drawKids = c => kids.forEach(([x, s, sd, d0, hd], i) => {
      const ap = r(t, tG - .4 + i * .3, tG + .5 + i * .3); if (ap <= 0) return;
      const xx = lerp(lerp(S2.DOOR.x + 120, x, ap), S2.DOOR.x + 60 + i * 40, back);
      figure(c, S2.standing({ x: xx, s, dir: turn > .5 && i !== 0 ? -1 : (turn > .8 ? -1 : d0), lk: { rf: true, efeb: true, hair: 'short', hairPts: HAIR_EF, garment: 'robe', robeCol: ['#A85A33', '#93492A', '#8A4426'][i], himCol: '#6E331B', noHemBand: true, headS: i < 2 ? 1.28 : 1.08 }, seed: sd, alpha: Math.min(ap * 3, 1),
        p: { neck: .04 + hd, head: hd, shN: .1 + .1 * i, elN: .3 + .2 * i } }));
    });
    S2.room(ctx, t, { day: .8, sun: 1.9, patch: 1.0, door: open, doorLight: [240, 150, 90], doorA: .45, lamp: .4,
      inDoor: c => { // kadınlar kapı aralığında (arkada), soğuk gölgede
        const a = r(t, tKa - .3, tKa + .6);
        if (a > 0) for (const [x, sd] of [[200, 101], [280, 102]]) shadedFigure(c, S2.standing({ x: x - 60 * back, s: 4.7, /* K4 (Fable hassasiyet [7]): baş kapı kirişinin altında kalsın (başsız asılı beden okunuyordu) */ dir: 1, sty: S2.STY_F, lk: { ...S2.LK_KSA, robeCol: sd % 2 ? '#7E3920' : '#8E3F22' }, seed: sd, p: { neck: .14, head: .1, shN: .1, elN: .6, shF: .1, elF: .5 } }), { tint: 'rgba(12,10,10,.5)', a });
        if (inside) drawKids(c);
      } });
    S2.bed(ctx);
    if (!inside) { ctx.save(); ctx.beginPath(); ctx.rect(S2.DOOR.x + 4, -400, 3000, 2000); ctx.clip(); drawKids(ctx); ctx.restore(); }
    const lean = r(t, tKo - .3, tKo + .6) * (1 - r(t, tS, tS + .8));
    const fs = sok({ x: 1060, p: { torso: .06 + .16 * lean, neck: .16 + .1 * lean, head: .14 } }); Object.assign(fs.ik, S2.lapHands(ctx, fs, .2));
    const sh = S2.bodyPt(ctx, fs, [.6, -26.6]); fs.ik.hN = lerp2(fs.ik.hN, [sh[0] - 22 * SOK.s, sh[1] + 16 * SOK.s], lean); figure(ctx, fs);
  });
})();
