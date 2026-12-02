// PLATON seti, SAHİP-3: P082, P083, P084, P097. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S3 (s3/hucre.js).
// Kapı D (sok.js dScene/dScroll/sceneD) burada kendi yazım takvimiyle yeniden kuruldu: sok.js'teki dTimes() kapının 1 tabanlı Wd'sini
// varsayıyor (Wd(F,'yazar.',1,…), Wd(F,'Platon',2)); film.js'te Wd 0 tabanlı olduğundan bu çapalar bulunamıyor ve S(F02)'ye düşüyordu.
// Rulo düzlemi ve satırlar sok.js'ten (D_PL, dPl, D_LINES, D_X0, D_H, D_LS, D_NL, D_LW, dipX). Yazı yalnız Platon'un elinden çıkar.
'use strict';
(() => {
  const S3 = window.S3, FL = D_FL;
  const LEK_INK = '#4A3020';

  // ── yazım takvimi (F01–F02): satır D_LW 'anlattırır'ın sonunda biter; 'mahkemede'de iki satır parlar; 'Üçüncüsü'nde kalem alt satıra iner;
  //    ΠΛΑΤΩΝ ikinci 'Platon'un sonunda, ΔΕ / ΟΙΜΑΙ ΗΣΘΕΝΕΙ 'sanırım'ın sonunda biter; sonra kalem kalkar, satır açıkta kalır ──
  function T() {
    return { y0: S('F01') - 1.0, an: Wd('F01', 'anlattırır', 0, true), yaz: Wd('F02', 'yazar', 0, true), mah: Wd('F02', 'mahkemede'), ora: Wd('F02', 'oradaydım', 0, true),
      uc: Wd('F02', 'üçüncüsü'), plE: Wd('F02', 'platon', 1, true), has: Wd('F02', 'hastaydı'), sanE: Wd('F02', 'sanırım', 0, true) };
  }
  function wSched(t) {
    const K = T();
    const LW = ramp(t, K.y0, K.an, E.lin) * .999;
    const L4s = K.uc + .5;
    const nA = [...D_LINES[D_NL - 2].s].length, nB = [...D_LINES[D_NL - 1].s].length, N = nA + nB, k1 = 6 / N;
    const q = t < L4s ? 0 : t < K.plE ? k1 * ramp(t, L4s, K.plE, E.lin) : k1 + (1 - k1) * ramp(t, K.plE, K.sanE + .2, E.lin);
    const pA = clamp(q * N / nA), pB = clamp((q * N - nA) / nB);
    const prog = D_LINES.map((_, k) => k < D_LW ? 1 : k === D_LW ? LW : k === D_NL - 2 ? pA : pB);
    const tipOn = (li, p) => { const L = D_LINES[li], x = D_X0 + dipX(L.s, D_H, p), n = [...L.s].length; return [x, L.y - D_H * .5 + Math.sin(p * n * PI * 2) * D_H * .28]; };
    const a = tipOn(D_LW, LW), b = tipOn(D_NL - 2, 0), cA = tipOn(D_NL - 2, pA), cB = tipOn(D_NL - 1, pB), rest = [a[0] - 30, a[1] - 34];
    let tip, lift = 0;
    if (t < K.an + .05) tip = a;
    else if (t < K.uc - .2) { const u = ramp(t, K.an + .05, K.an + .8, E.io2); tip = lerp2(a, rest, u); lift = u * (1 - .15 * Math.sin((t - K.an) * 1.3)); }
    else if (t < L4s) { const u = ramp(t, K.uc - .2, L4s, E.io2); tip = lerp2(rest, b, u); lift = 1 - u; }
    else if (t < K.sanE + .25) { if (pA < 1) tip = cA; else { const k = smooth(clamp(pB * nB / 1.6)); tip = lerp2(cA, cB, k); lift = Math.sin(k * PI) * .6; } }
    else { const u = ramp(t, K.sanE + .25, K.sanE + 1.1, E.io2); tip = lerp2(cB, [170, 150], u); lift = .35 * u; }
    // 'mahkemede': rulonun üstünde iki satır parlar (Platon'un adını yazdığı iki yer; işaretli canlandırma)
    const gl = ramp(t, K.mah - .1, K.mah + .4, E.io2) * (1 - ramp(t, K.uc, K.uc + .8, E.io2));
    return { prog, tip, lift, glow: gl > 0 ? [{ i: 1, a: gl }, { i: 3, a: gl * .9 }] : null };
  }

  // ── rulo (dizlerde): sok.js dScroll'un kopyası + satır parlaması ve hazır içerik (o.img: aynı dönüşümle çizilmiş katman) ──
  function s3Scroll(G, Wm, w, W2, s, o) {
    const g = G.g; g.save(); g.setTransform(Wm);
    const RW = 222, RH = 252, P0 = dPl(-14, 0), P1 = dPl(RW, 0), P2 = dPl(RW, RH), P3 = dPl(-14, RH);
    const sheet = W2 ? '#F2E6CC' : SK.clayL, roll = W2 ? '#D9C49A' : SK.clay, tcl = W2 ? SK.sepia : SK.ink;
    G.part(c => poly(c, [P0, P1, P2, P3]), { fill: sheet, cutW: 2.2 / G.LWK });
    for (const [a, b, sg] of [[P0, P3, -1], [P1, P2, 1]]) {
      const oo = sg * 13, r = [[a[0] + oo - 13, a[1] - 8], [a[0] + oo + 13, a[1] - 8], [b[0] + oo + 13, b[1] + 8], [b[0] + oo - 13, b[1] + 8]];
      G.part(c => { c.moveTo(...r[0]); c.lineTo(...r[1]); c.lineTo(...r[2]); c.lineTo(...r[3]); c.closePath(); }, { fill: roll, cutW: 2.2 / G.LWK });
    }
    if (G.pass === 'fig') {
      g.setTransform(Wm.multiply(new DOMMatrix([D_PL.sx, 0, D_PL.sh, D_PL.sy, D_PL.ox, D_PL.oy])));
      if (w.glow) for (const { i, a } of w.glow) { const L = D_LINES[i], wd = dipX(L.s, D_H, 1); g.fillStyle = W2 ? `rgba(150,110,60,${.25 * a})` : `rgba(255,196,120,${.42 * a})`; g.beginPath(); g.roundRect(D_X0 - 6, L.y - D_H - 5, wd + 12, D_H + 10, 6); g.fill(); }
      if (w.prog) D_LINES.forEach((L, i) => { if (w.prog[i] > 0) dipinto(g, L.s, D_X0, L.y - D_H / 2, D_H, { col: tcl, align: 'left', p: w.prog[i], w: .11, ls: D_LS, seed: 5 + i }); });
      if (o.img) { g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(o.img, 0, 0); }
      g.setTransform(Wm);
    }
    const hp = dPl(-27, 130);
    g.translate(hp[0], hp[1]); g.rotate(-.35); g.scale(s, s);
    G.part(c => spline(c, HAND.fist), { cutW: .5 });
    g.restore();
  }

  // ── Platon yazar (sok.js dScene'in kopyası): w = {prog, tip, lift, glow}; o.arm: yakın planda tek konturlu kol; o.img; o.noFloor ──
  function s3D(ctx, t, W2, w, o = {}) {
    if (W2) whiteGround(ctx, { x: 820, y: 480 }); else nightGlaze(ctx, { x: 820, y: 480, r: 1200, cool: 'rgba(46,60,86,.36)' });
    ctx.strokeStyle = W2 ? SK.sepiaL : SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    const tw = dPl(w.tip[0], w.tip[1]), hand = [tw[0] - 26, tw[1] - 54 - 22 * w.lift];
    const s = 8.4, pel = [600, FL - 192], Wm = ctx.getTransform();
    let J0 = null, M0 = null;
    const f = { x: pel[0], y: pel[1], s, dir: 1, sty: W2 ? STY_LEK : STY.red, lk: W2 ? LK_PLA_W : LK_PLA, seed: 23, idle: .45,
      preArm: (G, J) => { G.drapeCol = W2 ? LK_PLA_W.himCol : LK_PLA.himCol; lapDrape(G, J); s3Scroll(G, Wm, w, W2, s, o); },
      onJoints: (J, M) => { J0 = J; M0 = M; },
      p: { torso: .26 + .04 * Math.sin(t * .6), neck: .22, head: .55, handN: 'fist', ankN: 0, ankF: 0, mouthFlat: true, blink: o.blink },
      ik: { fN: [800, FL - 3, 0], fF: [760, FL - 3, 0], hN: hand, hF: dPl(-20, 130) } };
    ctx.fillStyle = W2 ? '#D8C29C' : SK.clay; ctx.fillRect(500, FL - 186, 150, 15); ctx.fillStyle = W2 ? '#CDB48C' : SK.clayD; ctx.fillRect(514, FL - 171, 13, 171); ctx.fillRect(622, FL - 171, 13, 171);
    if (W2) { ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2; ctx.strokeRect(500, FL - 186, 150, 15); }
    figure(ctx, f);
    if (o.arm && J0) { const sh = jointPt(ctx, M0, J0.shoulder), wr = jointPt(ctx, M0, J0.AN.wr);
      S3.arm(ctx, sh, wr, s, { bend: -1, hand: 'fist', flip: 1, k: 1.12, fill: W2 ? STY_LEK.fill : SK.clay, ink: W2 ? LEK_INK : SK.ink, lw: W2 ? 2.4 : 3, sleeve: { col: W2 ? LK_PLA_W.robeCol : LK_PLA.robeCol, to: .48 }, shoulder: { r: 5 } }); }
    ctx.strokeStyle = W2 ? SK.sepia : '#2A1A10'; ctx.lineWidth = 3.4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hand[0] - 4, hand[1] + 10); ctx.lineTo(tw[0], tw[1]); ctx.stroke();
    return tw;
  }
  S3.platonYazar = s3D;

  // P082 · orta · F01 · Kapı D planı: Platon rulo dizlerinde yazar (kırmızı figür); 'anlattırır' kalem satır sonuna
  plan('P082', (ctx, st) => {
    S3.cam(ctx, [770, 650, 1.42], [776, 640, 1.52], st);
    s3D(ctx, st.t, false, wSched(st.t));
  }, { mb: 4 });

  // P083 · yakın · F02 · Rulo ve el; 'mahkemede' iki satır parlar; 'hastaydı'da plan içinde beyaz zemine geçiş (sır kalem ucundan dışa kazınır)
  let NZ = null;
  const nz = () => { if (NZ) return NZ; const w = 320, h = 180, a = new Float32Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) a[y * w + x] = .7 * noise2(x * .012, y * .24, 3) + .3 * noise2(x * .045, y * .6, 8); return (NZ = { w, h, a, cv: makeCanvas(w, h) }); };
  const P083post = { white: 0 };
  plan('P083', (ctx, st) => {
    const t = st.t, K = T(), w = wSched(t);
    P083post.white = ramp(t, K.has, K.has + .8, E.lin);
    const DC = () => camMix([800, 615, 2.3], [806, 622, 2.5], st.p, E.sine);
    const cam = c => { baseT(c); camAt(c, ...DC()); };
    const m = ramp(t, K.has, K.has + .8, E.lin);
    if (m <= 0) { cam(ctx); s3D(ctx, t, false, w, { arm: true }); return; }
    if (m >= 1) { cam(ctx); s3D(ctx, t, true, w, { arm: true }); return; }
    cam(ctx); const tw = s3D(ctx, t, false, w, { arm: true });
    const sp = ctx.getTransform().transformPoint(new DOMPoint(tw[0], tw[1]));
    const wx = layer('s3white'); cam(wx); s3D(wx, t, true, w, { arm: true });
    const N = nz(), mx = N.cv.getContext('2d'), im = mx.createImageData(N.w, N.h), d = im.data;
    const cx = sp.x / CW * N.w, cy = sp.y / CH * N.h, R = Math.hypot(N.w, N.h) * .82, thr = E.io2(m) * 1.45;
    for (let y = 0; y < N.h; y++) for (let x = 0; x < N.w; x++) { const v = Math.hypot(x - cx, (y - cy) * 1.25) / R + (N.a[y * N.w + x] - .5) * .55; d[(y * N.w + x) * 4 + 3] = clamp((thr - v) / .012) * 255; }
    mx.putImageData(im, 0, 0);
    wx.setTransform(1, 0, 0, 1, 0, 0); wx.globalCompositeOperation = 'destination-in'; wx.imageSmoothingEnabled = true; wx.drawImage(N.cv, 0, 0, CW, CH); wx.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3white, 0, 0); ctx.restore();
  }, { mb: 4, post: P083post }); // son işlem (sok.js post): geçişle birlikte kil dokusu ve vinyet beyaz zemin ayarına iner

  // ── ayrıntı: rulo düzleminde ΟΙΜΑΙ ve kalem (figürsüz; el ve kalem tek kontur) ──
  // satır son: 'ΟΙΜΑΙΗΣΘΕΝΕΙ'; ΟΙΜΑΙ ilk 5 harf
  const LAST = D_LINES[D_NL - 1], nLast = [...LAST.s].length;
  const planeM = () => new DOMMatrix([D_PL.sx, 0, D_PL.sh, D_PL.sy, D_PL.ox, D_PL.oy]);
  function sheetPlane(ctx, o = {}) {
    const RW = 222, RH = 252, P = [dPl(-14, 0), dPl(RW, 0), dPl(RW, RH), dPl(-14, RH)];
    ctx.fillStyle = '#F2E6CC'; ctx.beginPath(); poly(ctx, P); ctx.fill(); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 1.2; ctx.stroke();
    for (const [a, b, sg] of [[P[0], P[3], -1], [P[1], P[2], 1]]) { const oo = sg * 13; ctx.fillStyle = '#D9C49A'; ctx.beginPath(); poly(ctx, [[a[0] + oo - 13, a[1] - 8], [a[0] + oo + 13, a[1] - 8], [b[0] + oo + 13, b[1] + 8], [b[0] + oo - 13, b[1] + 8]]); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.4; ctx.stroke(); }
    ctx.save(); ctx.transform(D_PL.sx, 0, D_PL.sh, D_PL.sy, D_PL.ox, D_PL.oy);
    D_LINES.forEach((L, i) => dipinto(ctx, L.s, D_X0, L.y - D_H / 2, D_H, { col: SK.sepia, align: 'left', p: 1, w: .11, ls: D_LS, seed: 5 + i }));
    if (o.retrace > 0) dipinto(ctx, LAST.s.slice(0, 5), D_X0, LAST.y - D_H / 2, D_H, { col: '#2A1A10', align: 'left', p: o.retrace, w: .15, ls: D_LS, seed: 91 });
    ctx.restore();
  }
  // P084 · ayrıntı · F03 · Rulodaki 'ΟΙΜΑΙ' (sanırım); kalem havada durur; 'sanırım'da kelimenin üstünden bir daha geçer; 'susar' kalem iner
  plan('P084', (ctx, st) => {
    const t = st.t, W = (w, n, e) => Wd('F03', w, n, e), tSa = W('sanırım'), tSaE = W('sanırım', 0, true), tY = W('yazdı'), tSu = W('susar');
    const xO = D_X0 + dipX(LAST.s, D_H, 5 / nLast) * .5, wO = dPl(xO, LAST.y - D_H * .5);
    S3.cam(ctx, [wO[0] + 40, wO[1] - 4, 4.6], [wO[0] + 34, wO[1] + 2, 5.0], st);
    whiteGround(ctx, { x: wO[0], y: wO[1] });
    // kucaktaki himation (rulonun altında): soluk kırmızı kıvrımlar
    ctx.fillStyle = SK.wash; ctx.beginPath(); ctx.moveTo(wO[0] - 400, wO[1] + 60); ctx.quadraticCurveTo(wO[0], wO[1] + 40, wO[0] + 400, wO[1] + 70); ctx.lineTo(wO[0] + 400, wO[1] + 400); ctx.lineTo(wO[0] - 400, wO[1] + 400); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.4; for (let k = 0; k < 6; k++) { const x0 = wO[0] - 300 + k * 110; ctx.beginPath(); ctx.moveTo(x0, wO[1] + 60); ctx.quadraticCurveTo(x0 + 30, wO[1] + 110, x0 + 10, wO[1] + 200); ctx.stroke(); }
    sheetPlane(ctx, { retrace: ramp(t, tSa - .1, tSaE + .2, E.lin) });
    // kalem: 'sanırım'a kadar kelimenin üstünde havada (hafif titrer), 'sanırım'da harfleri izler, 'yazdı'da kalkar, 'susar'da ruloya iner ve yatar
    const xs = k => D_X0 + dipX(LAST.s, D_H, k * 5 / nLast);
    const tr = ramp(t, tSa - .1, tSaE + .2, E.lin);
    let tip = tr > 0 && tr < 1 ? [xs(tr), LAST.y - D_H * .5 + Math.sin(tr * 5 * PI * 2) * D_H * .28] : [xs(.55), LAST.y + 5 + 1.2 * Math.sin(t * 6)];
    const up = ramp(t, tY - .1, tY + .5, E.io2) * (1 - ramp(t, tSu - .15, tSu + .5, E.io2)), down = ramp(t, tSu - .15, tSu + .6, E.io2);
    tip = [lerp(tip[0], xs(1) + 60, down), lerp(tip[1] + 10 * up, LAST.y + 60, down)];
    // kalem sağ üstten gelir (sağ el): gövdesi yazının üstüne düşmez; inişte satırın sağında, yazıdan uzağa yatar (karalama okunmasın)
    const tw = dPl(tip[0], tip[1]), ang = lerp(.85, .35, down), L = 120; // kalem aşağı-sağa uzanır: gövdesi satırların üstüne düşmez
    const back = [tw[0] + Math.cos(ang) * L, tw[1] + Math.sin(ang) * L];
    // el (tek kontur, beyaz zemin rengi) kalemin arka ucunu tutar; omuz kadraj dışında
    const hw = lerp2(tw, back, .62);
    S3.arm(ctx, [hw[0] + 160, hw[1] + 70], [hw[0] + 6, hw[1] + 4], 4.2, { bend: -1, hand: 'fist', flip: 1, wr: .3, fill: STY_LEK.fill, ink: LEK_INK, lw: 1.6 });
    ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...back); ctx.lineTo(...tw); ctx.stroke();
  }, { mb: 4, post: { white: 1 } });

  // P097 · yakın · F16 · Platon yazar (beyaz zemin); rulodaki Sokrates figürü kalemin altında; 'öğrencinin'de kalem durur
  // Rulodaki figür: aynı rulo düzleminde (eğik), sepya çizgi; kalem figürün çizgilerini izler. Figür ayrı katmanda önceden çizilir (iç içe figure() yok).
  plan('P097', (ctx, st) => {
    const t = st.t, W = (w, n, e) => Wd('F16', w, n, e), tSes = W('ses'), tSo = W('sokratesin'), tOg = W('öğrencinin');
    S3.cam(ctx, [812, 626, 2.0], [818, 630, 2.12], st);
    // rulo figürü: düzlemde (x 40..200, y 30..230)
    const lx = layer('s3scrfig'); { baseT(lx); camAt(lx, ...camMix([812, 626, 2.0], [818, 630, 2.12], st.p, E.sine)); lx.transform(D_PL.sx, 0, D_PL.sh, D_PL.sy, D_PL.ox, D_PL.oy);
      figure(lx, { x: 108, y: 128, s: 2.15, dir: 1, sty: STY_LEK, lk: { ...LK_SOK, robeCol: '#AEB6B2', himCol: SK.wash }, seed: 9, still: true,
        p: { torso: .05, neck: .05, head: .02, shN: .55 + .2 * ramp(t, tSo - .2, tSo + .5, E.io2), elN: .9, handN: 'open', ankN: 0, ankF: 0, mouthFlat: true } });
      lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-atop'; lx.fillStyle = 'rgba(242,230,204,.25)'; lx.fillRect(0, 0, CW, CH); lx.globalCompositeOperation = 'source-over'; }
    // kalem: figürün sakalı ve kolu boyunca çizer gibi; 'öğrencinin'de durur
    const stop = ramp(t, tOg - .1, tOg + .3, E.io2), u = (t - st.at) * .9 * (1 - stop) + stop * (tOg - st.at) * .9;
    const tip = [128 + 22 * Math.sin(u * 1.7), 92 + 30 * Math.sin(u * 1.1 + .6) + 6 * Math.sin(u * 7)];
    s3D(ctx, t, true, { prog: null, tip, lift: .1 * stop, glow: null }, { arm: true, img: LY.s3scrfig });
  }, { mb: 4, post: { white: 1 } });
})();
