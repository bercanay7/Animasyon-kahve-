// DERS seti, SAHİP-2: P033, P038, P042, P043, P044, P045, P046, P047, P049, P050, P053. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-2'nin ortak yardımcıları burada, window.S2E'de (öteki s2 dosyaları çizim anında kullanır; bu dosya s2'de ilk yüklenir).
// Ders odası (vazo, kapı B'nin onaylı görünümü): açık krem zemin, meander bandı, yüksek pencere (dikmesiz), terrakotta döşeme y 900.
// Öğrenciler dik ve dağınık oturur (tabure / sıra / ayakta), kimsede kırmızı saç bandı yok (noBand). Kandil yerde ya da önde; başın arkasında ışık yok.
'use strict';
(() => {
  const S2E = window.S2E = window.S2E || {};
  const FL = S2E.FL = 900;
  // ── zaman ve kamera ──
  S2E.cam = (ctx, st, a, b, e = E.sine) => { const k = e(clamp(st.p)); camAt(ctx, lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)); };
  S2E.camK = (ctx, c) => camAt(ctx, c[0], c[1], c[2]);
  S2E.mixC = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];
  // konuşma ağzı (t ile kıpırdar); k: güç
  S2E.talk = (t, on, k = 1) => on ? Math.max(0, (.16 + .14 * Math.sin(t * 7.3) * Math.sin(t * 2.1)) * k) : 0;
  // ── kişiler (vazo) ──
  S2E.lkG = i => ({ ...lkGenc(i), noBand: true });                        // öğrenci: kırmızı saç bandı yok
  S2E.LK_OLD = LK_EPK;                                                   // yaşlı Epiktetos (Nikopolis)
  S2E.LK_MID = { ...LK_EPK, old: false, beard: 'short', hairCol: '#2E1E16', robeCol: '#9A5230', himCol: '#5E2C18' }; // kırk yaşlarında (Roma, sürgün)
  S2E.LK_WALK = { ...S2E.LK_MID, garment: 'short', himation: false, khiton: { col: '#9A5230', edge: 1.1 }, noBelt: true }; // yürürken bacak görünür (topal adım okunsun)
  S2E.LK_ARR2 = { ...lkGenc(0), noBand: true, beard: 'long', jaw: false, hairCol: '#3A2A20', robeCol: '#8E4A2C', himCol: '#4E2414' }; // olgun Arrianos
  // oturan figür: pelvis taburenin üstünde (sh birim), ayaklar yerde (IK)
  S2E.seat = o => {
    const s = o.s, dir = o.dir || 1, fl = o.fl ?? FL, sh = o.sh ?? 27, ft = o.feet || [26, 25.4];
    return { x: o.x, y: fl - sh * s, s, dir, sty: o.sty || STY_EPK, lk: o.lk, seed: o.seed ?? 3, idle: o.idle ?? .5, extra: o.extra, preArm: o.preArm, noFarArm: o.noFarArm, faceW: o.faceW, still: o.still, hold: o.hold,
      p: { torso: .06, neck: .08, head: .08, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', mouthFlat: true, ...(o.p || {}) },
      ik: { fN: [o.x + ft[0] * s * dir, fl - 3, 0], fF: [o.x + ft[1] * s * dir, fl - 3, 0], ...(o.ik || {}) } };
  };
  // ayakta duran figür: ayaklar yerde, kalça hafif dizle
  S2E.stand = o => {
    const s = o.s, dir = o.dir || 1, fl = o.fl ?? FL, fx = o.feet || [4, -4], L = 43.4 * s * .985;
    const F = fx.map(k => [o.x + k * s * dir, fl - 3 * s, 0]), dx = Math.max(...fx.map(k => Math.abs(k))) * s;
    return { x: o.x, y: fl - 3 * s - Math.sqrt(L * L - dx * dx) + (o.dy || 0), s, dir, sty: o.sty || STY_EPK, lk: o.lk, seed: o.seed ?? 5, idle: o.idle ?? .5, extra: o.extra, preArm: o.preArm, noFarArm: o.noFarArm, faceW: o.faceW, still: o.still, hold: o.hold, alpha: o.alpha,
      p: { torso: .02, neck: .04, head: .04, handN: 'flat', handF: 'flat', mouthFlat: true, ...(o.p || {}) }, ik: { fN: F[0], fF: F[1], ...(o.ik || {}) } };
  };
  S2E.J = (ctx, f) => joints(ctx, f);
  S2E.pt = (ctx, f, key) => { const { J, M } = joints(ctx, f); const q = key.split('.').reduce((a, k) => a[k], J); return jointPt(ctx, M, q); };
  // değnek: tek düz çubuk (yatay parça yok: darağacı/haç okunmasın); a dip, b tepe
  S2E.cane = (ctx, a, b, w = 9) => { ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = SK.ink; ctx.lineWidth = w + 3; ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke();
    ctx.strokeStyle = '#5A2C16'; ctx.lineWidth = w; ctx.stroke(); ctx.restore(); };
  // ── topal yürüyüş (walk.js'in adım çözücüsü; ayak x'i yol integralinden gelir: ayak kaymaz) ──
  // Yakın bacak aksak: kısa ve alçak adım, diz düz kalır; uzak bacak normal. Değnek yakın elde, aksak bacakla birlikte basar (ucu yerde sabit).
  // x: kalça x (go ile yol x'i), dir yön; o: {ground, sty, lk, stand, p, lean, dist, stride, alpha}
  S2E.limp = (ctx, x, s, t, dir, o = {}) => {
    const gr = o.ground || groundOf(() => FL), hy = gr.y, ha = gr.a, S2 = (o.stride || 26) * s, d = o.dist ?? x * dir;
    const fN = gait(d, S2, 2.2 * s, 0), fF = gait(d, S2, 6 * s, .42), fC = gait(d, S2, 5 * s, .06);
    const fp = (f, h0 = 1) => { const fx = x + (f.x - d) * dir; return [fx, hy(fx) - 3 * s - f.lift - Math.max(0, Math.sin(f.heel)) * 9 * s * h0, -(ha(fx) * dir + f.heel * h0)]; };
    let PF = [fp(fN, .3), fp(fF)];
    const sd = o.stand || 0;
    if (sd > 0) { const fs = [x + 5 * s * dir, x - 5 * s * dir]; PF = PF.map((q, i) => [lerp(q[0], fs[i], sd), lerp(q[1], hy(fs[i]) - 3 * s, sd), lerp(q[2], -ha(fs[i]) * dir, sd)]); }
    const L = 43.4 * s * lerp(.968, .99, sd);
    let py = -1e9; for (const [fx, fy] of PF) { const dx = Math.min(Math.abs(fx - x), L * .97); py = Math.max(py, fy - Math.sqrt(L * L - dx * dx)); }
    // değnek ucu: aksak bacağın önünde, onunla birlikte kalkar ve basar
    const cx0 = x + (fC.x - d) * dir + 11 * s * dir, tipX = lerp(cx0, x + 13 * s * dir, sd), tip = [tipX, hy(tipX) - fC.lift * (1 - sd)];
    const top = [tip[0] - 4 * s * dir, py - 2 * s];
    // aksaklık: aksak bacak basarken (uzak bacak havada) gövde değneğe doğru eğilir, kalça iner
    const limpK = (1 - sd) * (fF.u >= .6 ? Math.sin((fF.u - .6) / .4 * PI) : 0);
    py += limpK * 1.6 * s;
    const J = figure(ctx, { x, y: py, s, dir, sty: o.sty || STY_EPK, lk: o.lk || S2E.LK_MID, seed: o.seed ?? 9, idle: .3, extra: o.extra, alpha: o.alpha, margin: o.margin,
      p: { torso: (o.lean ?? .06) + .07 * limpK, neck: (o.neck || 0) - .03 * limpK, head: o.head || 0, shF: -Math.sin((d / S2) * TAU - .35) * .3 * (1 - sd), elF: .3, handN: 'fist', handF: 'open', mouthFlat: true, ...(o.p || {}) },
      ik: { fN: PF[0], fF: PF[1], hN: top, ...(o.ik || {}) } });
    S2E.cane(ctx, tip, [top[0] + 1.5 * s * dir, top[1] - 2.5 * s], Math.max(5, 1.3 * s));
    return { J, py, tip, top };
  };
  // ── ders odası (vazo, açık zemin) ──
  // o: {win (pencere x), lamp: [x, y, s] yerdeki kandil, band, light (zemin ışığının yeri)}
  S2E.room = (ctx, t, o = {}) => {
    epkGlaze(ctx, { x: o.lx ?? 760, y: o.ly ?? 520, r: 1300 });
    wallBand(ctx, o.band ?? 120);
    const wx = o.win ?? 1180;
    if (wx != null && o.win !== false) { ctx.fillStyle = 'rgba(214,170,120,.30)'; ctx.fillRect(wx, 230, 150, 120); ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(wx, 230, 150, 120); }
    epkFloor(ctx, FL);
    if (o.lamp) clayLamp(ctx, o.lamp[0], o.lamp[1] ?? FL - 6, o.lamp[2] || 1.6, t, { flick: o.flick || 0 });
  };
  // yaşlı Epiktetos (oturur, sağa bakar): bacaklar himationla bileğe kadar örtülü; g (0..1) el açma jesti; talk ağız
  S2E.oldSeat = (ctx, t, o = {}) => {
    const s = o.s || 6.6, x = o.x ?? 420, dir = o.dir || 1;
    stool(ctx, x - 10 * dir, FL, 150 * s / 6.6, 27 * s - 10);
    if (o.cane !== false) S2E.cane(ctx, [x - 170 * dir * s / 6.6, FL - 4], [x - 120 * dir * s / 6.6, FL - 430 * s / 6.6]);
    const f = S2E.seat({ x, s, dir, lk: o.lk || LK_EPK, seed: 3, feet: [26, 26], extra: longDrape((o.lk || LK_EPK).himCol), p: { torso: .06, neck: .08, head: .1 + (o.head || 0), handN: (o.g || 0) > .5 ? 'open' : 'flat', mouthOpen: o.talk || 0, mouthFlat: !(o.smile > 0), smile: o.smile || 0, brow: o.brow || 0, ...(o.p || {}) } });
    const { J, M } = joints(ctx, f); const kn = jointPt(ctx, M, J.LN.knee), sh = jointPt(ctx, M, J.shoulder);
    f.ik.hN = o.hN || lerp2(lerp2([kn[0] - 30 * dir, kn[1] - 18], [sh[0] + 120 * dir * s / 6.6, sh[1] + 70 * s / 6.6], o.g || 0), [sh[0] + 150 * dir * s / 6.6, sh[1] + 125 * s / 6.6], o.way || 0);
    if (o.hF) f.ik.hF = o.hF;
    figure(ctx, f);
    return { f, J, M, sh, kn };
  };
  // oturan öğrenci (tabure ya da sıra); o.hn: el hedefi; o.tor/hd duruş
  S2E.student = (ctx, o) => {
    const s = o.s || 5.6, i = o.i ?? 1, lk = o.lk || S2E.lkG(i);
    const f = S2E.seat({ x: o.x, s, dir: o.dir || -1, lk, seed: 20 + i, sh: o.sh ?? 27, fl: o.fl, feet: o.feet || [20, 15], extra: o.extra ?? drape(lk.himCol), idle: .6,
      p: { torso: o.tor ?? .04, neck: .06 + (o.nk || 0), head: o.hd ?? 0, handN: o.handN || 'flat', handF: 'flat', mouthFlat: !(o.smile), smile: o.smile || 0, ...(o.p || {}) } });
    const { J, M } = joints(ctx, f); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
    f.ik.hN = o.hN || lerp2(hip, kn, .7).map((v, k) => v - (k ? 14 : 0)); f.ik.hF = o.hF || lerp2(hip, kn, .5);
    figure(ctx, f);
    return { f, kn, hip };
  };
  S2E.bench = (ctx, x0, x1, h = 160) => { ctx.fillStyle = SK.clay; ctx.fillRect(x0, FL - h, x1 - x0, 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(x0, FL - h, x1 - x0, 16);
    ctx.fillStyle = SK.clayD; ctx.fillRect(x0 + 18, FL - h + 16, 14, h - 16); ctx.fillRect(x1 - 32, FL - h + 16, 14, h - 16); };
  // mumlu tablet (sahne koordinatı): c merkez, a açı, open 0..1 yazılan satır oranı
  S2E.tab = (ctx, c, a, w, h, open, o = {}) => {
    ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(a);
    ctx.fillStyle = '#8A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = o.lw || 2; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#4A2E1C'; ctx.fillRect(-w / 2 + w * .06, -h / 2 + h * .08, w * .88, h * .84);
    const n = o.rows || 4, k = open * n; ctx.strokeStyle = 'rgba(214,170,120,.85)'; ctx.lineWidth = o.lw2 || 1.4;
    for (let i = 0; i < Math.ceil(k - 1e-6); i++) { const u = Math.min(1, k - i), y = -h / 2 + h * .08 + (i + .7) * h * .84 / (n + .4), x0 = -w / 2 + w * .12;
      ctx.beginPath(); for (let q = 0; q <= 1.0001; q += .02) { if (q > u) break; const x = x0 + q * w * .76; ctx.lineTo(x, y + Math.sin(q * 70 + i * 3) * h * .012); } ctx.stroke(); }
    ctx.restore();
  };
  // papirüs rulo (sahne koordinatı): x0..x1 açık kısım, y üst, h yükseklik; rows: satır sayısı (okunmaz kıvrık çizgiler); p 0..1 açıklık
  S2E.scroll = (ctx, x, y, w, h, p, o = {}) => {
    const ow = Math.max(0, w * p), rr = h * .07;
    ctx.save();
    if (ow > 2) {
      ctx.fillStyle = o.paper || '#EBD9B4'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = o.lw || 2;
      ctx.beginPath(); ctx.rect(x, y, ow, h); ctx.fill(); ctx.stroke();
      const cols = o.cols || 1, n = o.rows ?? 9, cw = (w - rr * 4) / cols;
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, ow, h); ctx.clip();
      ctx.strokeStyle = o.ink || 'rgba(74,48,32,.55)'; ctx.lineWidth = o.lw2 || 2;
      for (let c = 0; c < cols; c++) for (let i = 0; i < n; i++) {
        const yy = y + h * .12 + (i + .5) * (h * .76) / n, x0 = x + rr * 2 + c * cw + cw * .08, L = cw * (.72 + .2 * hash(i * 3.1 + c * 7 + (o.seed || 0)));
        ctx.beginPath(); for (let q = 0; q <= 1; q += .015) ctx.lineTo(x0 + q * L, yy + Math.sin(q * 60 + i * 2.3 + c) * h * .006 + (hash(Math.floor(q * 30) + i * 17 + c * 5) - .5) * h * .006); ctx.stroke(); }
      ctx.restore();
    }
    // sarılı uç (silindir): rulonun açılan ucu
    const ex = x + ow;
    ctx.fillStyle = o.roll || '#D9C094'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = o.lw || 2;
    ctx.beginPath(); ctx.roundRect(ex - rr, y - rr * .6, rr * 2.2, h + rr * 1.2, rr); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(120,80,50,.6)'; ctx.lineWidth = 1.2; for (let k = 1; k < 3; k++) { ctx.beginPath(); ctx.moveTo(ex - rr + k * rr * .7, y - rr * .3); ctx.lineTo(ex - rr + k * rr * .7, y + h + rr * .3); ctx.stroke(); }
    if (o.left !== false) { ctx.fillStyle = o.roll || '#D9C094'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = o.lw || 2; ctx.beginPath(); ctx.roundRect(x - rr * 1.2, y - rr * .6, rr * 2.2, h + rr * 1.2, rr); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  };
  // vazo frizi paneli (açık zemin, üstte ve altta meander): x, y, w, h
  S2E.friezePanel = (ctx, x, y, w, h, o = {}) => {
    ctx.save(); ctx.fillStyle = o.bg || '#EAD6B4'; ctx.fillRect(x, y, w, h);
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    meander(ctx, x - 40, x + w + 40, y + 8, 30, 'rgba(122,58,34,.75)');
    meander(ctx, x - 40, x + w + 40, y + h - 38, 30, 'rgba(122,58,34,.75)');
    ctx.restore();
    ctx.strokeStyle = SK.dil; ctx.lineWidth = 4; ctx.strokeRect(x, y, w, h);
  };
  const POST = S2E.POST = { tex: .3, vig: .5, grain: .05 };
  const W_ = (id, w, n = 0) => Wd(id, w, n);

  // ── P033 · geniş · D06 · Roma'da küçük bir ders: Epiktetos ve birkaç öğrenci bir revakta. D06@felsefe: öğrenciler oturur ──
  // Revak: vazo dilinde iki dorik sütun ve arşitrav (yatay kiriş sütunların tepesinde: haç değil), arkada açık gök. Epiktetos (kırk yaşlarında) ayakta, değnekle; iki genç ayaktan basamağa oturur.
  plan('P033', (ctx, st) => {
    const t = st.t, tF = W_('D06', 'felsefe'), tD = W_('D06', 'dersleri'), tB = W_('D06', 'bildiğimiz');
    S2E.cam(ctx, st, [960, 560, .96], [990, 545, 1.02]);
    epkGlaze(ctx, { x: 1100, y: 420, r: 1400 });
    // uzakta kent: alçak kil damlar (Roma)
    ctx.fillStyle = 'rgba(162,78,43,.22)'; ctx.beginPath(); spline(ctx, [[-300, 900], [-300, 760], [200, 690], [640, 655], [1100, 700], [1500, 645], [2300, 740], [2300, 900]], true, .6); ctx.fill();
    // revak: basamak + sütunlar + arşitrav
    ctx.fillStyle = SK.clay; ctx.fillRect(-300, 160, 2600, 46); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(-300, 160, 2600, 46);
    meander(ctx, -300, 2300, 168, 30, 'rgba(14,9,7,.55)');
    for (const cx of [140, 760, 1380, 2000]) { ctx.fillStyle = SK.clayL; ctx.fillRect(cx - 44, 206, 88, FL - 206 - 60); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(cx - 44, 206, 88, FL - 206 - 60);
      ctx.strokeStyle = 'rgba(122,58,34,.6)'; ctx.lineWidth = 2; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(cx - 44 + k * 22, 216); ctx.lineTo(cx - 44 + k * 22, FL - 70); ctx.stroke(); }
      ctx.fillStyle = SK.clay; ctx.fillRect(cx - 60, 206, 120, 22); ctx.strokeStyle = SK.ink; ctx.strokeRect(cx - 60, 206, 120, 22); }
    epkFloor(ctx, FL - 60); ctx.fillStyle = SK.clayD; ctx.fillRect(-400, FL - 60, 2800, 12);
    const fl2 = FL - 60;
    // Epiktetos: ayakta, değnek yakın elde; 'dersleri'nde uzak el açılır (anlatır)
    const g = ramp(t, tD - .2, tD + .6, E.io2), s = 6.2, ex = 560;
    const fE = S2E.stand({ x: ex, s, dir: 1, lk: S2E.LK_MID, seed: 4, fl: fl2, feet: [5, -3], p: { handN: 'fist', handF: g > .5 ? 'open' : 'flat', mouthOpen: S2E.talk(t, t > tB - .2, .9), neck: .05, head: .02 } });
    const sh = S2E.pt(ctx, fE, 'shoulder'); const caneTip = [ex + 15 * s, fl2 - 2];
    fE.ik.hN = [caneTip[0] - 4 * s, fE.y - 1 * s]; fE.ik.hF = lerp2([sh[0] + 10, sh[1] + 150], [sh[0] + 115, sh[1] + 60], g);
    figure(ctx, fE); S2E.cane(ctx, caneTip, [caneTip[0] - 2.5 * s, fE.y - 4 * s], 8);
    // basamak (oturma yeri)
    ctx.fillStyle = SK.clayD; ctx.fillRect(1020, fl2 - 120, 760, 120); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.5; ctx.strokeRect(1020, fl2 - 120, 760, 120);
    // iki genç: 'felsefe'de ayaktan basamağa oturur (ayaklar yerde sabit, kalça iner; IK); üçüncüsü zaten oturuyor (dağınık)
    const sS = 5.4;
    [[1180, 1, 0, 1.0], [1560, 3, .35, .9]].forEach(([x, i, dl, k]) => {
      const u = ramp(t, tF - .3 + dl, tF + .9 + dl, E.io2), lk = S2E.lkG(i);
      const ySt = fl2 - 3 * sS - 42.4 * sS, ySe = fl2 - 120 - 2 * sS;
      const f = { x: x + 4 * sS * u, y: lerp(ySt, ySe, u), s: sS, dir: -1, sty: STY_EPK, lk, seed: 40 + i, idle: .5, extra: u > .5 ? drape(lk.himCol) : null,
        p: { torso: .02 + .22 * Math.sin(u * PI) * k, neck: .05, head: .03 * i, handN: 'flat', handF: 'flat', mouthFlat: true },
        ik: { fN: [x - (4 + 16 * u) * sS, fl2 - 3 * sS, 0], fF: [x - (-3 + 13 * u) * sS, fl2 - 3 * sS, 0] } };
      const { J, M } = joints(ctx, f); const hip = jointPt(ctx, M, J.hip), kn = jointPt(ctx, M, J.LN.knee);
      f.ik.hN = lerp2([hip[0] - 10, hip[1] + 120], lerp2(hip, kn, .7), u); f.ik.hF = lerp2([hip[0] + 6, hip[1] + 110], lerp2(hip, kn, .5), u);
      figure(ctx, f);
    });
    // üçüncü genç: sütuna yakın ayakta kalır (dizi saf okunmasın)
    figure(ctx, S2E.stand({ x: 1880, s: sS, dir: -1, lk: S2E.lkG(2), seed: 47, fl: fl2, feet: [3, -5], p: { head: -.06 + .03 * Math.sin(t * .7), neck: .03 } }));
  }, { post: POST });

  // ── P038 · orta · E05 · Yaşlı Epiktetos derste, gülümseyerek anlatır. E05@sürgüne: el yolu gösterir (açık el, göğüs hizasının altında, aşağı doğru; selam değil); E05@gülerek: kapalı ağızlı gülümseme ──
  plan('P038', (ctx, st) => {
    const t = st.t, tS = W_('E05', 'sürgüne'), tG = W_('E05', 'gülerek'), tN = W_('E05', 'neşeyle'), tD = W_('E05', 'derste');
    S2E.cam(ctx, st, [640, 560, 1.42], [670, 548, 1.5]);
    S2E.room(ctx, t, { win: 1180, lamp: [760, FL - 6, 1.6] });
    const way = ramp(t, tS - .25, tS + .5, E.io2) * (1 - ramp(t, tG + .2, tG + 1.2, E.io2));
    const sm = ramp(t, tG - .2, tG + .6, E.io2) * .55, tk = S2E.talk(t, t > tD - .2 && !(t > tG - .1 && t < tN), .85);
    // 'sürgüne': yakın el sağa, yola (pencereye) doğru uzanır: göğüs hizasının altında, avuç açık (selam değil)
    S2E.oldSeat(ctx, t, { x: 420, s: 6.6, talk: sm > .3 ? tk * .4 : tk, smile: sm, g: .3 + .2 * ramp(t, tN, tN + .6, E.io2), way,
      p: { handN: way > .4 || t > tN ? 'open' : 'flat' }, head: -.06 * way });
    // karşıda dinleyen bir genç (kadrajın sağ kenarı, tabure)
    stool(ctx, 1110, FL, 120, 23 * 6 - 10);
    S2E.student(ctx, { x: 1100, s: 6.0, i: 1, sh: 23 + 2, feet: [20, 15], tor: .06, hd: -.04 + .05 * Math.sin(t * .6), smile: ramp(t, tG + .3, tG + 1.1) * .3 });
  }, { post: POST });

  // ── P042 · ayrıntı · F01 · Boş tablet ve kalem. F01@ulaştı: kalem tablete değer, ilk çizik ──
  plan('P042', (ctx, st) => {
    const t = st.t, tU = W_('F01', 'ulaştı'), tS = W_('F01', 'sözleri'), tK = W_('F01', 'kitap');
    S2E.cam(ctx, st, [960, 560, 1.0], [960, 540, 1.08]);
    epkGlaze(ctx, { x: 960, y: 520, r: 1100 });
    // dizin üstündeki khiton (kıvrımlar) zemini: tabletin altında kumaş
    ctx.fillStyle = '#7A3A22'; ctx.beginPath(); ctx.moveTo(-200, 760); ctx.quadraticCurveTo(960, 690, 2200, 780); ctx.lineTo(2200, 1300); ctx.lineTo(-200, 1300); ctx.fill();
    ctx.strokeStyle = 'rgba(14,9,7,.55)'; ctx.lineWidth = 3; for (let k = 0; k < 7; k++) { const x0 = 120 + k * 260; ctx.beginPath(); ctx.moveTo(x0, 740); ctx.quadraticCurveTo(x0 + 40, 900, x0 - 20, 1100); ctx.stroke(); }
    // tablet: iki kanatlı (diptikh), açık; 'ulaştı'dan sonra kalemin izi
    const wr = clamp((t - tU) / 1.6);
    S2E.tab(ctx, [700, 560], -.04, 520, 360, 0, { lw: 4 });
    S2E.tab(ctx, [1240, 560], .03, 520, 360, wr * .25, { lw: 4, rows: 5, lw2: 4 });
    ctx.fillStyle = SK.ink; for (const y of [450, 660]) { ctx.beginPath(); ctx.ellipse(970, y, 14, 8, 0, 0, TAU); ctx.fill(); } // kanatları bağlayan ip düğümleri
    // kalem (stylus) ve tutan el: yukarı sağdan iner, 'ulaştı'da tablete değer; sonra ilk satırı çizer
    const dn = ramp(t, st.at, tU, E.io2), hov = Math.sin(t * 2.2) * 6 * (1 - dn);
    const wu = Math.min(1, 1.25 * wr), tip = t < tU ? [lerp(1300, 1042, dn), lerp(230, 448, dn) + hov] : [1042 + 395 * wu, 448 + Math.sin(wu * 70) * 4];
    const ang = -.62;
    // el ve kol: figür motoruyla (tek kontur kol), gövde kadrajın sağ üstünde dışarıda; el kalemi tutar (işaret parmağı kalem boyunca: 'point' değil 'fist' + kalem)
    // kalem önce, el sonra (yumruk kalemin üst ucunu sarar); gövde kadrajın sağ altında dışarıda, baş kadraj dışı
    const grip = [tip[0] + Math.cos(ang) * 250, tip[1] + Math.sin(ang) * 250];
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 15; ctx.beginPath(); ctx.moveTo(...tip); ctx.lineTo(tip[0] + Math.cos(ang) * 230, tip[1] + Math.sin(ang) * 230); ctx.stroke();
    ctx.strokeStyle = '#B88A4A'; ctx.lineWidth = 10; ctx.stroke(); ctx.restore();
    const fH = { x: 2250, y: 520, s: 22, dir: -1, sty: STY_EPK, lk: S2E.lkG(0), seed: 11, idle: .2, noFarArm: true, still: true,
      p: { torso: .5, neck: 0, head: 0, handN: 'fist', mouthFlat: true }, ik: { fN: [2900, 1600, 0], fF: [2900, 1600, 0], hN: grip } };
    figure(ctx, fH);
  }, { post: POST });

  // ── ders odası geniş (P043, P050): Epiktetos solda, Arrianos tabureli, sıra ve gençler ──
  const wideRoom = (ctx, t, o) => {
    S2E.room(ctx, t, { win: 1180, lamp: [700, FL - 6, 1.6], flick: o.flick });
    const R = S2E.oldSeat(ctx, t, { x: 420, s: 6.6, talk: o.talk || 0, g: o.g || 0, head: o.head || 0, smile: o.smile || 0 });
    // Arrianos: tabureye oturmuş, dizinde tablet; wr: yazma
    const sA = 6.0, axp = 1020;
    stool(ctx, axp + 8, FL, 120, 23 * sA - 10);
    const lk = S2E.lkG(0), wrA = o.wr || 0, Wm = ctx.getTransform();
    const fA = S2E.seat({ x: axp, s: sA, dir: -1, lk, seed: 11, sh: 23, feet: [22, 18], idle: .4,
      p: { torso: .2 - (o.look || 0) * .12, neck: .18 - (o.look || 0) * .1, head: .28 - (o.look || 0) * .3, handN: 'fist', hipN: 1.55, knN: 1.65 } });
    { const { J, M } = joints(ctx, fA); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); const tc = lerp2(hip, kn, .62); tc[1] -= 22;
      const wob = wrA > 0 && wrA < 1 ? Math.sin(t * 9) * 6 : 0;
      fA.ik.hN = [tc[0] + 30 - 50 * (wrA % 1) + wob, tc[1] - 26]; fA.ik.hF = [tc[0] + 38, tc[1] + 6];
      fA.preArm = (G, J2) => { G.drapeCol = lk.himCol; lapDrape(G, J2); tablet(G, Wm, tc, .05, 74, 42, clamp(o.tab ?? wrA)); };
      fA.extra = (G) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fA.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 4, h[1] - 14); g.lineTo(h[0] - 20, h[1] + 14); g.stroke(); g.restore(); }; }
    figure(ctx, fA);
    S2E.bench(ctx, 1250, 1670);
    return R;
  };

  // ── P043 · geniş · F02 · Nikopolis ders odası (kapı B): gençler gelir, topal ihtiyar konuşur ──
  // F02@gençler: iki genç sağdan girer (walk.js), biri sıraya oturur, biri ayakta kalır; F02@konuşuyor: Epiktetos el açar
  plan('P043', (ctx, st) => {
    const t = st.t, tG = W_('F02', 'gençler'), tK = W_('F02', 'konuşuyor'), tO = W_('F02', 'odası');
    S2E.cam(ctx, st, [990, 540, .94], [1000, 545, .98]);
    const g = ramp(t, tK - .2, tK + .6, E.io2);
    wideRoom(ctx, t, { g, talk: S2E.talk(t, t > tK - .3), wr: ramp(t, st.at, tO + .4, E.lin) * .6, head: -.03 * ramp(t, tG, tG + .8) });
    // sırada oturan bir genç (dik, baş hafif başka açıda)
    S2E.student(ctx, { x: 1360, s: 5.6, i: 1, sh: (166 - 22) / 5.6 + 4, feet: [20, 15], tor: .02, hd: .05 - .12 * ramp(t, tG - .2, tG + .6, E.io2) });
    // iki genç: 'gençler'de sağdan girer; biri sıranın ucunda durur, öbürü ayakta arkada kalır (farklı yükseklik, farklı an)
    [[0, 2, 1520, 3], [.55, 3, 1800, 2]].forEach(([dl, i, x1, sd]) => {
      const go = ramp(t, tG - .3 + dl, tG + 1.9 + dl, E.lin), stn = ramp(t, tG + 1.6 + dl, tG + 2.2 + dl, E.io2), wx = lerp(2120, x1, E.out2(go));
      walkScene(ctx, null, wx, 5.4, t, -1, { noCam: true, ground: groundOf(() => FL), sty: STY_EPK, lk: S2E.lkG(i), stand: stn, lean: .04, p: { mouthFlat: true, head: -.04 * stn }, seed: 30 + i });
    });
  }, { post: POST });

  // ── P044 · yakın · F03 · Arrianos tablete yazar (genç, profil). F03@Arrianos: başını kaldırır; F03@tarihçi: yeniden yazar ──
  plan('P044', (ctx, st) => {
    const t = st.t, tA = W_('F03', 'arrianos'), tT = W_('F03', 'tarihçi'), tY = W_('F03', 'yazıyor');
    const look = ramp(t, tA - .2, tA + .5, E.io2) * (1 - ramp(t, tT - .4, tT + .2, E.io2));
    S2E.cam(ctx, st, [1010, 650, 2.1], [995, 638, 2.2]);
    epkGlaze(ctx, { x: 760, y: 420, r: 900 });
    wallBand(ctx, 120); epkFloor(ctx, FL);
    const sA = 6.0, axp = 1060, lk = S2E.lkG(0), Wm = ctx.getTransform();
    stool(ctx, axp + 8, FL, 120, 23 * sA - 10);
    const writing = (t < tA - .2 || t > tT - .1) ? 1 : 0, wrP = ramp(t, st.at, tA, E.lin) * .5 + ramp(t, tT, st.end, E.lin) * .45;
    const fA = S2E.seat({ x: axp, s: sA, dir: -1, lk, seed: 11, sh: 23, feet: [22, 18], idle: .4, faceW: 1.1,
      p: { torso: .2 - look * .14, neck: .18 - look * .14, head: .28 - look * .34, handN: 'fist', hipN: 1.55, knN: 1.65, blink: look > .9 ? undefined : undefined } });
    const { J, M } = joints(ctx, fA); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); const tc = lerp2(hip, kn, .62); tc[1] -= 22;
    const wob = writing ? Math.sin(t * 9) * 5 : 0, xw = (t * .7) % 1;
    fA.ik.hN = [tc[0] + 30 - 50 * (writing ? xw : .3) + wob, tc[1] - 26 - look * 10]; fA.ik.hF = [tc[0] + 38, tc[1] + 6];
    fA.preArm = (G, J2) => { G.drapeCol = lk.himCol; lapDrape(G, J2); tablet(G, Wm, tc, .05, 74, 42, clamp(.35 + wrP)); };
    fA.extra = (G) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fA.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 4, h[1] - 14); g.lineTo(h[0] - 20, h[1] + 14); g.stroke(); g.restore(); };
    figure(ctx, fA);
  }, { post: POST });

  // ── P045 · orta · F04 · Yıllar sonra Arrianos (sakallı, olgun) mektup yazar; masada eski tabletler ──
  // F04@mektupta: mektup (rulo) açılır; F04@söylediyse: başını tabletlere çevirir (ara eylem); F04@elimden: yeniden yazar; F04@kelimeleriyle: kalem durur
  plan('P045', (ctx, st) => {
    const t = st.t, tM = W_('F04', 'mektupta'), tS = W_('F04', 'söylediyse'), tE = W_('F04', 'elimden'), tK = W_('F04', 'kelimeleriyle');
    S2E.cam(ctx, st, [900, 560, 1.32], [915, 552, 1.4]);
    epkGlaze(ctx, { x: 640, y: 460, r: 1200 }); wallBand(ctx, 120);
    // raf ve eski tabletler (yığın)
    epkFloor(ctx, FL);
    // alçak masa (trapeza): üstünde eski tabletler ve kandil (önde, başın arkasında değil)
    const tx0 = 330, tx1 = 760, ty = 690;
    ctx.fillStyle = SK.clay; ctx.fillRect(tx0, ty, tx1 - tx0, 18); ctx.strokeStyle = SK.ink; ctx.strokeRect(tx0, ty, tx1 - tx0, 18);
    ctx.fillStyle = SK.clayD; for (const lx of [tx0 + 20, tx1 - 36]) ctx.fillRect(lx, ty + 18, 16, FL - ty - 18);
    for (let k = 0; k < 4; k++) S2E.tab(ctx, [430 + k * 9, ty - 9 - k * 15], -.03 + k * .02, 150, 16, 0, { lw: 1.5 });
    S2E.tab(ctx, [620, ty - 30], .02, 120, 72, 1, { lw: 1.5, rows: 3 });
    clayLamp(ctx, 720, ty - 6, 1.3, t);
    // Arrianos (olgun, sakallı): tabureye oturmuş, sola (masaya) bakar; kucağında mektup rulosu
    const s = 6.2, ax = 1060, lk = S2E.LK_ARR2, Wm = ctx.getTransform();
    stool(ctx, ax + 8, FL, 120, 25 * s - 10);
    const lookT = ramp(t, tS - .2, tS + .5, E.io2) * (1 - ramp(t, tE - .1, tE + .5, E.io2));
    const op = ramp(t, tM - .1, tM + 1.2, E.out2), writing = t > tM + .8 && t < tK && !(t > tS - .2 && t < tE);
    const fA = S2E.seat({ x: ax, s, dir: -1, lk, seed: 61, sh: 25, feet: [22, 18], idle: .4,
      p: { torso: .16, neck: .14 + lookT * .1, head: .22 - lookT * .3, handN: 'fist', hipN: 1.55, knN: 1.65 } });
    const { J, M } = joints(ctx, fA); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); const tc = lerp2(hip, kn, .55); tc[1] -= 26;
    const xw = writing ? (t * .5) % 1 : (t > tK ? .55 : .2);
    fA.ik.hN = [tc[0] + 50 - 90 * xw + (writing ? Math.sin(t * 9) * 4 : 0), tc[1] - 18 - (t > tK ? 8 * ramp(t, tK, tK + .4) : 0)]; fA.ik.hF = [tc[0] + 70, tc[1] + 4];
    fA.preArm = (G, J2) => { G.drapeCol = lk.himCol; lapDrape(G, J2); const g = G.g; g.save(); g.setTransform(Wm);
      const w = 170 * op; if (G.pass === 'fig') S2E.scroll(g, tc[0] - 70, tc[1] - 22, 170, 40, op, { rows: 4, lw2: 1.4, lw: 1.5 }); else { g.fillStyle = '#000'; g.fillRect(tc[0] - 74, tc[1] - 26, w + 14, 48); }
      g.restore(); };
    fA.extra = (G) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fA.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 2, h[1] - 16); g.lineTo(h[0] - 20, h[1] + 12); g.stroke(); g.restore(); };
    figure(ctx, fA);
  }, { post: POST });

  // ── P046 · ayrıntı · F05 · El kitabının ilk sayfası (rulo): satırlar okunmaz. F05@elimizde: rulo açılır (ikinci sütun görünür) ──
  plan('P046', (ctx, st) => {
    const t = st.t, tE = W_('F05', 'elimizde'), tC = W_('F05', 'cümleyle'), tB = W_('F05', 'bazıları');
    S2E.cam(ctx, st, [960, 550, 1.18], [990, 548, 1.3]);
    epkGlaze(ctx, { x: 960, y: 500, r: 1100 });
    // masa yüzü (açık ahşap)
    ctx.fillStyle = '#B4835A'; ctx.fillRect(-300, 300, 2600, 900); ctx.strokeStyle = 'rgba(122,58,34,.35)'; ctx.lineWidth = 2;
    for (let k = 0; k < 10; k++) { ctx.beginPath(); ctx.moveTo(-300, 330 + k * 72); ctx.bezierCurveTo(500, 320 + k * 72, 1300, 350 + k * 72, 2300, 326 + k * 72); ctx.stroke(); }
    // rulo: baştan biraz açık, 'cümleyle' ilk sütun, 'elimizde' ikinci sütun; satırlar mürekkep gibi belirir
    const p0 = .18 + .27 * ramp(t, st.at, tC + .6, E.io2) + .55 * ramp(t, tE - .1, tE + 1.1, E.out2);
    S2E.scroll(ctx, 300, 330, 1320, 440, p0, { cols: 2, rows: 11, lw2: 3.2, lw: 4 });
    // 'bazıları': ikinci sütunun başında kısa bir boşluk satırı belirginleşir (okuma işareti yerine kalem değmez) — ince sepya çizgi sütunları ayırır
    if (p0 > .6) { ctx.save(); ctx.globalAlpha = ramp(t, tB - .1, tB + .5); ctx.strokeStyle = 'rgba(74,48,32,.6)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(960, 372); ctx.lineTo(960, 730); ctx.stroke(); ctx.restore(); }
  }, { post: POST });

  // ── P047 · geniş · F06 · Simge sahnesi (vazo frizi): solda düşünen figür, sağda beden, mal ve ün nesneleri uzaklaşır ──
  // F06@düşündüğümüz: sol figür belirir (frize boyanır); @istediğimiz: el çeneden açılır; @kaçındığımız: baş çevrilir; @elimizde: sol pano ısınır
  // F06@bedenimiz / @malımız / @ünümüz: sağdaki üç nesne sırayla sağa kayar ve küçülür (beden: boş himation ve sandaletler; mal: kese; ün: defne tacı)
  plan('P047', (ctx, st) => {
    const t = st.t, tD = W_('F06', 'düşündüğümüz'), tI = W_('F06', 'istediğimiz'), tKa = W_('F06', 'kaçındığımız'), tEl = W_('F06', 'elimizde'),
      tB = W_('F06', 'bedenimiz'), tM = W_('F06', 'malımız'), tU = W_('F06', 'ünümüz'), tDe = W_('F06', 'değil');
    S2E.cam(ctx, st, [960, 540, .98], [960, 540, 1.03]);
    epkGlaze(ctx, { x: 960, y: 520, r: 1300 });
    S2E.friezePanel(ctx, 140, 170, 1640, 640);
    // orta ayraç: dikey iki çizgi (frizi iki alana böler)
    ctx.strokeStyle = SK.dil; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(900, 208); ctx.lineTo(900, 772); ctx.moveTo(912, 208); ctx.lineTo(912, 772); ctx.stroke();
    // sol: düşünen figür (tabureye oturmuş, el çenede → açılır)
    const warm = ramp(t, tEl - .2, tEl + .6, E.io2);
    if (warm > 0) { ctx.save(); ctx.globalAlpha = .35 * warm; ctx.fillStyle = '#F6E7CA'; ctx.fillRect(160, 210, 730, 560); ctx.restore(); }
    const rev = ramp(t, tD - .3, tD + .6, E.io2);
    if (rev > 0) {
      ctx.save(); ctx.beginPath(); ctx.rect(150, 200, 760 * rev + 10, 600); ctx.clip();
      const s = 6.4, x = 440, fl = 772;
      stool(ctx, x - 10, fl, 120, 27 * s - 10);
      const op = ramp(t, tI - .2, tI + .5, E.io2), turn = ramp(t, tKa - .2, tKa + .5, E.io2) * (1 - ramp(t, tEl - .1, tEl + .5, E.io2));
      const f = S2E.seat({ x, s, dir: 1, lk: S2E.LK_MID, fl, seed: 70, extra: longDrape(S2E.LK_MID.himCol), p: { torso: .18 - .1 * op, neck: .16, head: .18 - .1 * op + .2 * turn, handN: op > .5 ? 'open' : 'flat' } });
      const { J, M } = joints(ctx, f); const sh = jointPt(ctx, M, J.shoulder), kn = jointPt(ctx, M, J.LN.knee), hp = headPt(ctx, J, M, [5, -3]);
      f.ik.hN = lerp2([hp[0] - 6, hp[1] + 26], [kn[0] - 10, kn[1] - 16], op); f.ik.hF = [kn[0] - 30, kn[1] - 10]; // el çeneden dizine iner (göğüste açık avuç yok: dua okunmasın)
      figure(ctx, f);
      // üç küçük işaret yüzün ÖNÜNDE (başın arkasında değil): düşündüğümüz / istediğimiz / kaçındığımız sırayla yanar (kısa fırça vuruşları)
      [tD, tI, tKa].forEach((tk, k) => { const a = ramp(t, tk - .05, tk + .3, E.out3); if (a <= 0) return; const mx = hp[0] + 70 + k * 34, my = hp[1] - 30 + k * 10;
        ctx.save(); ctx.strokeStyle = SK.dil; ctx.lineCap = 'round'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(mx, my); ctx.lineTo(mx + 22 * a, my - 8 * a); ctx.stroke(); ctx.restore(); });
      ctx.restore();
    }
    // sağ: üç nesne zeminde; sırayla sağa kayar, küçülür, frizin kenarında kaybolur (klip)
    ctx.save(); ctx.beginPath(); ctx.rect(916, 200, 860, 580); ctx.clip();
    const go = (t0) => E.in2(clamp((t - t0 + .05) / 1.6));
    const obj = (x0, y0, t0, fn) => { const u = go(t0), k = 1.5; ctx.save(); ctx.translate(x0 + u * 900, y0 + u * 20); ctx.scale(k * (1 - .3 * u), k * (1 - .3 * u)); fn(); ctx.restore(); }; // Fable: nesneler büyük, her biri kendi sözcüğünde tek tek çıkar
    // beden: Epiktetos'un değneği (filmin motifi) ve bir çift sandalet; @bedenimiz kayar
    obj(1040, 690, tB, () => { S2E.cane(ctx, [-40, 50], [70, -300], 12);
      ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; for (const dx of [-10, 70]) { ctx.beginPath(); ctx.ellipse(dx, 52, 34, 8, 0, 0, TAU); ctx.fill(); ctx.stroke(); } });
    // mal: bağlı kese ve üç sikke (yassı, yan görünüş)
    obj(1260, 650, tM, () => { ctx.scale(.8, .8); ctx.fillStyle = '#B0643A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); spline(ctx, [[-30, -120], [-6, -96], [20, -126], [22, -88], [66, -40], [84, 26], [46, 62], [-44, 60], [-82, 20], [-64, -46], [-24, -88]], true, .8); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = 'rgba(14,9,7,.6)'; ctx.lineWidth = 2.4; for (const [a0, b0] of [[-40, -60], [0, -64], [36, -56]]) { ctx.beginPath(); ctx.moveTo(a0 * .4, -84); ctx.quadraticCurveTo(a0, b0 + 40, a0 * 1.2, 40); ctx.stroke(); }
      ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(-26, -84); ctx.quadraticCurveTo(0, -74, 30, -84); ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = SK.gold; for (const [dx, dy] of [[96, 50], [130, 56], [112, 40]]) { ctx.beginPath(); ctx.ellipse(dx, dy, 20, 6, 0, 0, TAU); ctx.fill(); ctx.lineWidth = 2; ctx.stroke(); } });
    // ün: defne tacı (açık çelenk, iki dal; yerde yatık, baş yok)
    obj(1580, 620, tU, () => { ctx.strokeStyle = '#55603F'; ctx.lineWidth = 5; ctx.beginPath(); ctx.ellipse(0, 0, 110, 40, 0, PI * .15, PI * .85, true); ctx.stroke();
      ctx.fillStyle = '#7F8C63'; for (let k = 0; k < 16; k++) { const a = PI * .15 - (k / 15) * PI * 1.7 * .5 * 2 * .5 - k * .0; const aa = PI * .85 + (k / 15) * (PI * 1.3); const px = Math.cos(aa) * 110, py = Math.sin(aa) * 40;
        ctx.save(); ctx.translate(px, py); ctx.rotate(aa + PI / 2 + (k % 2 ? .5 : -.5)); ctx.beginPath(); ctx.ellipse(0, -14, 7, 16, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.6; ctx.stroke(); ctx.restore(); } });
    ctx.restore();
    // 'değil': sağ alan bir ton solar
    const fade = ramp(t, tDe - .1, tDe + .6, E.io2); if (fade > 0) { ctx.save(); ctx.globalAlpha = .3 * fade; ctx.fillStyle = '#D9C3A0'; ctx.fillRect(916, 208, 856, 564); ctx.restore(); }
  }, { post: POST });

  // ── P049 · yakın · F08 · Epiktetos anlatır, elinde toprak kandil. F08@hırsız#1: kandili kaldırır (yüzün önüne, çene altına; başın arkasında ışık yok) ──
  // ara eylemler: @hırsız (ilk): kaş kalkar, dudakta gülümseme; @benden: baş hafif yana; @ama: alev kıpırdar
  plan('P049', (ctx, st) => {
    const t = st.t, tH0 = W_('F08', 'hırsız'), tH = W_('F08', 'hırsız', 1), tBe = W_('F08', 'benden'), tAm = W_('F08', 'ama'), tAn = W_('F08', 'anlatıyor');
    S2E.cam(ctx, st, [990, 560, 1.0], [1005, 548, 1.05]);
    epkGlaze(ctx, { x: 1300, y: 640, r: 1100, warm: 'rgba(150,88,50,.45)' });
    const up = ramp(t, tH - .3, tH + .7, E.io2), br = ramp(t, tH0 - .1, tH0 + .4, E.io2) * (1 - ramp(t, tBe + .2, tBe + .8)), sm = ramp(t, tH0, tH0 + .6) * .4 * (1 - .5 * ramp(t, tAm, tAm + .5));
    const tilt = ramp(t, tBe - .1, tBe + .5, E.io2) * (1 - ramp(t, tAm - .2, tAm + .4, E.io2));
    const flick = ramp(t, tAm - .05, tAm + .25, E.out3) * (1 - ramp(t, tAm + .4, tAm + 1.2, E.io2)) + .4 * up * (1 - ramp(t, tH + .6, tH + 1.4));
    const lamp = lerp2([1150, 900], [1090, 700], up);
    const s = 24;
    const fS = { x: 520, y: 1480, s, dir: 1, sty: STY_EPK, lk: LK_EPK, seed: 5, idle: .3, faceW: 1.1, extra: shoulderCloak(LK_EPK.himCol),
      p: { torso: .12, neck: .14 - .04 * up, head: .2 - .06 * up + .05 * tilt, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: 'fist', brow: .25 * br, browUp: .4 * br, smile: sm, mouthFlat: sm < .05, mouthOpen: S2E.talk(t, t > tAn - .2 && t < tAm - .1, .6) * (1 - up * .6) } };
    // kandil açık avucun üstünde: el ileri bakar (avuç yukarı), kandilin tabanı avuçta
    fS.ik = { hN: [lamp[0] - 150, lamp[1] + 40] };
    { const { J } = joints(ctx, fS); fS.p.wrN = 1.5 - J.AN.foA; }
    fS.p.handN = 'flat';
    shadedFigure(ctx, fS, { tint: 'rgba(70,40,26,.12)', light: { x: lamp[0] - 40, y: lamp[1] - 80, r: 520, c: 'rgba(255,170,96,A)', a: .2 + .08 * flick + .08 * up } });
    clayLamp(ctx, lamp[0], lamp[1], 2.6, t, { flick });
  }, { post: POST, mb: 4 });

  // ── P050 · geniş · F09 · Ders odası, öğrenciler dinler. F09@bastırmak: bir öğrenci elini yumruktan açar (diz hizasında); F09@ayırmak: Epiktetos başını sallar ──
  plan('P050', (ctx, st) => {
    const t = st.t, tB = W_('F09', 'bastırmak'), tA = W_('F09', 'ayırmak'), tD = W_('F09', 'duyguyu'), tN = W_('F09', 'nereye');
    S2E.cam(ctx, st, [1060, 545, .94], [1040, 540, .98]);
    const nod = t > tA ? Math.sin(clamp((t - tA) / 1.2) * PI * 3) * .07 * (1 - clamp((t - tA) / 1.2)) : 0;
    wideRoom(ctx, t, { g: .35 * ramp(t, tN - .2, tN + .5, E.io2), talk: S2E.talk(t, t < tA + .4), head: nod, wr: ramp(t, st.at, st.end, E.lin) * .8, tab: .6 + .4 * ramp(t, st.at, st.end, E.lin), look: ramp(t, tD - .2, tD + .5) * (1 - ramp(t, tN, tN + .6)) });
    // sıradaki öğrenci: diz hizasında kapalı el (gergin) → 'bastırmak'ta açılır; omuzları gevşer
    const op = ramp(t, tB - .1, tB + .45, E.io2);
    S2E.student(ctx, { x: 1360, s: 5.6, i: 1, sh: (166 - 22) / 5.6 + 4, feet: [20, 15], tor: .1 - .08 * op, hd: .08 - .1 * op, handN: op > .5 ? 'open' : 'fist',
      hN: null });
    S2E.student(ctx, { x: 1600, s: 5.6, i: 2, sh: (166 - 22) / 5.6 + 4, feet: [19, 15], tor: .04, hd: -.06 + .04 * Math.sin(t * .7), smile: .15 * ramp(t, tA, tA + .6) });
    // ayakta duran genç (arkada): kollar göğüste değil, yanda
    const fS = S2E.stand({ x: 1800, s: 5.4, dir: -1, lk: S2E.lkG(3), seed: 33, feet: [4, -5], p: { head: -.04 + .05 * ramp(t, tA, tA + .5) } });
    figure(ctx, fS);
  }, { post: POST });

  // ── P053 · orta · F12 · Ders odası duvarında Sokrates'in (kel, basık burun) vazo frizi; Epiktetos ona bakar ──
  // ara eylemler (6,4 sn boşluk): @anıyor: Epiktetos başını duvara çevirir; @beş: kamera duvara kayar; @yazmamış: el duvara doğru kalkar (göğüs hizası, avuç açık); @Sokrates: friz boyanarak belirir
  plan('P053', (ctx, st) => {
    const t = st.t, tAn = W_('F12', 'anıyor'), tB = W_('F12', 'beş'), tY = W_('F12', 'yazmamış'), tS = W_('F12', 'sokrates'), tD = W_('F12', 'derslerinde');
    const pan = ramp(t, tAn - .4, tB + 1.2, E.io2);
    S2E.camK(ctx, S2E.mixC([700, 560, 1.32], [900, 520, 1.36], pan));
    S2E.room(ctx, t, { win: false, lamp: [690, FL - 6, 1.5] });
    // friz paneli duvarda (boş çerçeve baştan var; figür 'Sokrates'te soldan sağa boyanır)
    const px = 900, py = 250, pw = 560, ph = 400;
    S2E.friezePanel(ctx, px, py, pw, ph, { bg: '#E8D2AE' });
    // Fable düzeltmesi: friz 'anıyor'da başlar, dört aşamada dolar. 1 @anıyor: kel, basık burunlu profilin düz silueti boyanır;
    // 2 @beş: iç çizgiler (kırmızı figür, soluk); 3 @yazmamış: yanında boş, açık bir rulo; 4 @sokrates: tam renk, zemin ısınır.
    const r1 = ramp(t, tAn - .1, tAn + .8, E.io2), r2 = ramp(t, tB - .1, tB + .7, E.io2), r3 = ramp(t, tY - .1, tY + .5, E.io2), r4 = ramp(t, tS - .2, tS + .5, E.io2);
    if (r4 > 0) { ctx.save(); ctx.globalAlpha = .4 * r4; ctx.fillStyle = '#F4E2BE'; ctx.fillRect(px + 4, py + 40, pw - 8, ph - 80); ctx.restore(); }
    const s = 3.9, x = px + 230, fl = py + ph - 46;
    const LKS = { rf: true, smooth: true, noBand: true, bald: true, snub: true, beard: 'short', hairPts: HAIR_BALD, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#6E331B', noHemBand: true };
    const sok = sty => { const f = S2E.seat({ x, s, dir: 1, sty, lk: LKS, fl, seed: 77, still: true, extra: longDrape(sty === STY_EPK ? '#6E331B' : sty.fill), p: { torso: .08, neck: .06, head: .02, handN: 'open' } });
      const { J, M } = joints(ctx, f); const sh = jointPt(ctx, M, J.shoulder), kn = jointPt(ctx, M, J.LN.knee); f.ik.hN = [sh[0] + 60, sh[1] + 60]; f.ik.hF = [kn[0] - 20, kn[1] - 6]; figure(ctx, f); };
    const SIL = { fill: '#9A6A48', cut: '#9A6A48', red: '#9A6A48', white: '#9A6A48', line: '#9A6A48', hair: '#9A6A48', eye: '#9A6A48', dilute: '#9A6A48' };
    const wipe = (u, fn) => { if (u <= 0) return; ctx.save(); ctx.beginPath(); ctx.rect(px + 4, py + 40, (pw - 8) * u, ph - 80); ctx.clip(); fn(); ctx.restore();
      if (u < 1) { const ex = px + 4 + (pw - 8) * u; ctx.strokeStyle = 'rgba(122,58,34,.7)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(ex, py + 44); ctx.lineTo(ex, py + ph - 44); ctx.stroke(); } };
    wipe(r1, () => { stool(ctx, x - 10, fl, 90, 27 * s - 8, '#9A6A48', '#9A6A48'); if (r2 < 1) sok(SIL); });
    wipe(r2, () => { stool(ctx, x - 10, fl, 90, 27 * s - 8); sok(STY_EPK);
      if (r4 < 1) { ctx.save(); ctx.globalAlpha = .38 * (1 - r4); ctx.fillStyle = '#E8D2AE'; ctx.fillRect(px + 4, py + 40, pw - 8, ph - 80); ctx.restore(); } });
    // boş rulo: frizdeki figürün yanında (yazısız)
    wipe(r3, () => S2E.scroll(ctx, x + 70, fl - 46, 130, 30, 1, { rows: 0, lw: 2, left: true }));
    // Epiktetos: solda oturur; @anıyor başını duvara (sağ üste) çevirir; @yazmamış el kalkar
    const look = ramp(t, tAn - .2, tAn + .6, E.io2), hand = ramp(t, tY - .2, tY + .6, E.io2);
    S2E.oldSeat(ctx, t, { x: 420, s: 6.6, talk: S2E.talk(t, t > tD - .2 && t < tAn + .4, .8), g: .25, way: .8 * hand, head: -.16 * look, p: { neck: .08 - .1 * look, handN: hand > .5 ? 'open' : 'flat' } });
  }, { post: POST });
})();
