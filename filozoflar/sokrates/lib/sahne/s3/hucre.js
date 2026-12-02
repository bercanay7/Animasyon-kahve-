// HUCRE seti, SAHİP-3: P066–P079, P081. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Bu dosya ayrıca SAHİP-3'ün ortak yardımcılarını (window.S3) tanımlar:
// kâse (S3.kase), tek konturlu kol (S3.arm), hücre zemini (S3.cell), uzanan Sokrates ve örtü (S3.lie).
// Kapı sahneleri (sok.js sceneA/C/D) ZAMAN.planId okuduğu için doğrudan çağrılmaz; mantıkları s3 dosyalarına kopyalanıp çekim çapalarına bağlandı.
// Yardımcılar yükleme anında kullanılmaz, yalnız çizimde (dosya sırası önemsiz).
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};

  S3.u = st => clamp(st.p);
  S3.cam = (ctx, a, b, st, e = E.sine) => { baseT(ctx); camAt(ctx, ...camMix(a, b, st.p, e)); };

  // ── tek konturlu birleşik çizim: parçalar ayrı dolgu, dış hat birleşimin çevresinde tek çizgi (eklem halkası, dikiş yok) ──
  // shapes: [{path(c), fill}] ; o: {ink, lw (px), detail(c), tint, a}
  S3.union = (ctx, shapes, o = {}) => {
    const T = ctx.getTransform(), ink = o.ink || SK.ink, r = (o.lw ?? 3) * RS;
    const a = layer('s3ua'); a.setTransform(T); a.fillStyle = ink;
    for (const s of shapes) { a.beginPath(); s.path(a); a.fill(); }
    const b = layer('s3ub');
    // o.bb: dünya kutusu [x0, y0, x1, y1] verilirse kopyalar yalnız o bölgede (hız)
    let R = [0, 0, CW, CH];
    if (o.bb) { const P = [[o.bb[0], o.bb[1]], [o.bb[2], o.bb[1]], [o.bb[0], o.bb[3]], [o.bb[2], o.bb[3]]].map(q => T.transformPoint(new DOMPoint(q[0], q[1])));
      const xs = P.map(q => q.x), ys = P.map(q => q.y), m = r + 4; R = [Math.max(0, Math.floor(Math.min(...xs) - m)), Math.max(0, Math.floor(Math.min(...ys) - m)), Math.min(CW, Math.ceil(Math.max(...xs) + m)), Math.min(CH, Math.ceil(Math.max(...ys) + m))]; }
    const [rx0, ry0, rx1, ry1] = R, rw = rx1 - rx0, rh = ry1 - ry0;
    if (rw <= 0 || rh <= 0) return;
    for (let k = 0; k < 12; k++) { const an = k * TAU / 12; b.drawImage(LY.s3ua, rx0, ry0, rw, rh, rx0 + Math.cos(an) * r, ry0 + Math.sin(an) * r, rw, rh); }
    b.setTransform(T);
    for (const s of shapes) { b.fillStyle = s.fill; b.beginPath(); s.path(b); b.fill(); }
    if (o.detail) { b.save(); o.detail(b); b.restore(); }
    if (o.tint) { b.setTransform(1, 0, 0, 1, 0, 0); b.globalCompositeOperation = 'source-atop'; b.fillStyle = o.tint; b.fillRect(0, 0, CW, CH); b.globalCompositeOperation = 'source-over'; }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= o.a ?? 1; ctx.drawImage(LY.s3ub, rx0 - r, ry0 - r, rw + 2 * r, rh + 2 * r, rx0 - r, ry0 - r, rw + 2 * r, rh + 2 * r); ctx.restore();
  };
  // uzuv çokgeni: a'dan b'ye profil (PROF), s ölçek, k kalınlık çarpanı
  const limbW = (a, b, prof, s, k = 1) => {
    const d = sub(b, a), L = len(d), u = scl(d, 1 / L), n = [-u[1], u[0]];
    return limbPts(prof, L / s, k).map(([x, y]) => add(a, add(scl(n, x * s), scl(u, y * s))));
  };
  const handW = (wr, ang, hs, s, flip = 1, k = 1) => {
    const u = [Math.cos(ang), Math.sin(ang)], n = [-u[1] * flip, u[0] * flip];
    const P = q => add(wr, add(scl(n, q[0] * s * k), scl(u, q[1] * s * k)));
    return { hand: (HAND[hs] || HAND.open).map(P), thumb: THUMB.map(P), P };
  };
  // kol: omuz sh, bilek hedefi wr (dünya), s ölçek. o: {bend ±1, hand, wr (el açısı ek), flip, fill, sleeve: {col, to}, k, ink, lw, tint, a}
  S3.armGeo = (sh, wr, s, o = {}) => {
    const r = ik2(sh, wr, BL.up * s, BL.fo * s, o.bend ?? -1), el = r.j, w = r.e;
    const fa = Math.atan2(w[1] - el[1], w[0] - el[0]) + (o.wr || 0);
    return { el, w, fa };
  };
  S3.arm = (ctx, sh, wr, s, o = {}) => {
    const { el, w, fa } = S3.armGeo(sh, wr, s, o), k = o.k || 1, fill = o.fill || SK.clay, hs = o.hand || 'open';
    const H = handW(w, fa - PI / 2 + PI / 2, hs, s, o.flip ?? 1, k); // el ön kol doğrultusunda
    const up = limbW(sh, el, PROF.up, s, k * 1.02), fo = limbW(el, w, PROF.fo, s, k);
    const shapes = [
      { path: c => spline(c, up), fill },
      { path: c => { c.arc(el[0], el[1], 2.5 * s * k, 0, TAU); }, fill }, // dirsek: yalnız dolgu (dış hat birleşimde)
      { path: c => spline(c, fo), fill },
      { path: c => spline(c, H.hand), fill },
    ];
    if (hs === 'open' || hs === 'flat' || hs === 'point') shapes.push({ path: c => spline(c, H.thumb), fill });
    if (o.sleeve) { const to = o.sleeve.to ?? .5, m = lerp2(sh, el, to), sl = limbW(sh, m, PROF.up.filter(q => q[0] <= to).map(q => [q[0] / to, q[1] * 1.14, q[2] * 1.14]).concat([[1, 3.5, 3.4]]), s, k);
      shapes.push({ path: c => spline(c, sl), fill: o.sleeve.col }); }
    if (o.preShapes) shapes.unshift(...o.preShapes);
    const shC = o.shoulder ? { col: o.shoulder.col || (o.sleeve ? o.sleeve.col : fill), r: (o.shoulder.r ?? 4.6) * s * k } : null; // omuz ucu gövdeye karışır (dış hat yok)
    const mg = 12 * s * k, bb = [Math.min(sh[0], el[0], w[0]) - mg, Math.min(sh[1], el[1], w[1]) - mg, Math.max(sh[0], el[0], w[0]) + mg, Math.max(sh[1], el[1], w[1]) + mg];
    S3.union(ctx, shapes, { bb, ink: o.ink, lw: o.lw ?? Math.max(1.6, .3 * s * k), tint: o.tint, a: o.a,
      detail: c => { c.strokeStyle = o.ink || SK.ink; c.lineCap = 'round'; c.lineWidth = Math.max(1, .24 * s * k);
        const L = (q0, q1) => { c.beginPath(); c.moveTo(...H.P(q0)); c.lineTo(...H.P(q1)); c.stroke(); };
        if (hs === 'open' || hs === 'flat') { L([1.4, 3.2], [.2, 6.4]); L([.2, 3.0], [-.7, 6.2]); }
        if (hs === 'fist') { L([1.6, 2.4], [-.6, 2.6]); L([1.8, 3.6], [-.4, 3.8]); }
        if (o.sleeve) { const to = o.sleeve.to ?? .5, m = lerp2(sh, el, to), d = sub(el, sh), n = scl([-d[1], d[0]], 3.4 * s * k / len(d)); c.lineWidth = Math.max(1.2, .4 * s * k); c.beginPath(); c.moveTo(...add(m, n)); c.quadraticCurveTo(...add(lerp2(sh, el, to + .04), [0, 0]), ...sub(m, n)); c.stroke(); }
        if (shC) { c.fillStyle = shC.col; c.beginPath(); c.arc(sh[0], sh[1], shC.r, 0, TAU); c.fill(); }
        if (o.detail) o.detail(c, { el, w, fa, H }); } });
    return { el, w, fa };
  };

  // yalnız ön kol ve el (tek kontur): from (kadraj dışı) → bilek wr; s ölçek; o: {hand, flip, wr, fill, ink, lw, tint}
  S3.foreHand = (ctx, from, wr, s, o = {}) => {
    const fa = Math.atan2(wr[1] - from[1], wr[0] - from[0]) + (o.wr || 0), hs = o.hand || 'flat', fill = o.fill || SK.clay;
    const H = handW(wr, fa, hs, s, o.flip ?? 1), L = len(sub(wr, from)) / s;
    const prof = [[0, 2.7, 2.6], [.6, 2.4, 2.3], [.85, 2.0, 2.05], [1, 1.6, 1.7]];
    const fo = limbW(from, wr, prof, s);
    const shapes = [{ path: c => spline(c, fo), fill }, { path: c => spline(c, H.hand), fill }];
    if (o.sleeve) { const m = lerp2(from, wr, o.sleeve.to ?? .35), sl = limbW(from, m, [[0, 3.1, 3.0], [1, 3.0, 2.9]], s); shapes.push({ path: c => poly(c, sl), fill: o.sleeve.col }); }
    const mg = 12 * s, bb = [Math.min(from[0], wr[0]) - mg, Math.min(from[1], wr[1]) - mg, Math.max(from[0], wr[0]) + mg, Math.max(from[1], wr[1]) + mg];
    S3.union(ctx, shapes, { bb, ink: o.ink, lw: o.lw ?? Math.max(1.4, .3 * s), tint: o.tint, detail: c => { c.strokeStyle = o.ink || SK.ink; c.lineCap = 'round'; c.lineWidth = Math.max(1, .22 * s);
      if (hs === 'press') { c.beginPath(); c.moveTo(...H.P([.9, 3.4])); c.lineTo(...H.P([.6, 6.0])); c.stroke(); } } });
  };

  // ── kâse (kylix): elips ağız + koyu iç + kenar kalınlığı; hafif yukarıdan bakış; mat pişmiş toprak, parlama ve hale yok ──
  // (x, y): sapın ortası; w: ağız genişliği; o: {view (ağız elipsi yassılığı .2–.5), rot, a, empty (iç boş: dip görünür), dim}
  const KS = { body: '#D97A3E', low: '#B9612F', rim: '#E89A5C', glaze: '#140B07', inner: '#2A170E', line: '#1C0E08' };
  S3.KS = KS;
  S3.kase = (ctx, x, y, w, o = {}) => {
    const k = w / 200, v = o.view ?? .34, ry = 100 * v, my = -54; // ağız merkezi
    ctx.save(); ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); ctx.scale(k, k); ctx.globalAlpha *= o.a ?? 1;
    ctx.lineJoin = 'round'; ctx.lineCap = 'round'; const ln = Math.max(2.2, 2.4 / k);
    // kulplar (çanağın dudağının biraz altından yatay çıkan halka; arka yarısı çanağın arkasında)
    for (const sg of [-1, 1]) {
      const hp = () => { ctx.beginPath(); ctx.moveTo(sg * 92, my + 12); ctx.bezierCurveTo(sg * 118, my + 16, sg * 140, my + 10, sg * 134, my - 6); ctx.bezierCurveTo(sg * 128, my - 14, sg * 108, my - 6, sg * 96, my + 2); };
      hp(); ctx.strokeStyle = KS.line; ctx.lineWidth = 12; ctx.stroke(); hp(); ctx.strokeStyle = KS.body; ctx.lineWidth = 7; ctx.stroke();
    }
    // ayak: kısa kalın sap + yayvan disk (disk de üstten hafif elips)
    ctx.fillStyle = KS.low; ctx.beginPath(); ctx.ellipse(0, 18, 48, 6 + 14 * v, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = KS.line; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = KS.body; ctx.beginPath(); ctx.moveTo(-15, -12); ctx.lineTo(15, -12); ctx.lineTo(12, 4); ctx.quadraticCurveTo(30, 10, 34, 16); ctx.lineTo(-34, 16); ctx.quadraticCurveTo(-30, 10, -12, 4); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = KS.glaze; ctx.fillRect(-14, -8, 28, 6);
    // çanak dış yüzü: ağız elipsinin alt yarısından dibe derin kavis (tava değil); alt yarı bir ton koyu, ortada ince sır bant
    const bowl = () => { ctx.beginPath(); ctx.moveTo(-100, my); ctx.bezierCurveTo(-100, my + 34, -60, -10, -16, -12); ctx.lineTo(16, -12); ctx.bezierCurveTo(60, -10, 100, my + 34, 100, my); ctx.ellipse(0, my, 100, ry, 0, 0, PI, false); ctx.closePath(); };
    bowl(); ctx.fillStyle = KS.body; ctx.fill();
    ctx.save(); bowl(); ctx.clip(); ctx.fillStyle = KS.low; ctx.beginPath(); ctx.ellipse(0, -4, 104, 30, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = KS.glaze; ctx.lineWidth = 5; ctx.beginPath(); ctx.ellipse(0, my + 2, 99, ry + 14, 0, .12, PI - .12); ctx.stroke(); ctx.restore();
    bowl(); ctx.strokeStyle = KS.line; ctx.lineWidth = ln; ctx.stroke();
    // ağız: dış elips (kenar), iç elips (koyu iç); aradaki bant kenar kalınlığı (önde kalın, arkada ince)
    ctx.fillStyle = KS.rim; ctx.beginPath(); ctx.ellipse(0, my, 100, ry, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = KS.line; ctx.lineWidth = ln; ctx.stroke();
    const iy = my - ry * .05, irx = 91, iry = ry * .84;
    ctx.save(); ctx.beginPath(); ctx.ellipse(0, iy, irx, iry, 0, 0, TAU); ctx.clip();
    ctx.fillStyle = KS.glaze; ctx.fillRect(-120, my - ry - 10, 240, 2 * ry + 20);
    // iç duvar: arka yarı biraz açık (derinlik), dip koyu; boşsa dipte ince kil halka (iç yüzün dibi)
    ctx.fillStyle = KS.inner; ctx.beginPath(); ctx.ellipse(0, iy - iry * .35, irx * .98, iry * .75, 0, PI, TAU); ctx.ellipse(0, iy + iry * .15, irx * .72, iry * .5, 0, TAU, PI, true); ctx.fill();
    if (o.empty) { ctx.strokeStyle = 'rgba(201,112,63,.35)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.ellipse(0, iy + iry * .3, 30, 30 * v * 1.2, 0, 0, TAU); ctx.stroke(); }
    ctx.restore();
    ctx.strokeStyle = KS.line; ctx.lineWidth = ln * .8; ctx.beginPath(); ctx.ellipse(0, iy, irx, iry, 0, 0, TAU); ctx.stroke();
    if (o.dim) { ctx.globalCompositeOperation = 'source-atop'; ctx.fillStyle = `rgba(10,12,18,${o.dim})`; ctx.fillRect(-160, -140, 320, 200); }
    ctx.restore();
  };

  // ── hücre: taş duvar, yüksek parmaklıklı pencere (gün batımı), kapı (solda), zemin, kandil ──
  // o: {sun 0..1 (pencerede gün batımı), door 0..1 (açık), doorLight, lamp 0..1, patch (duvardaki pencere ışığı), cool}
  const FL = 880, BY = 690, BED = [880, 1660], DOOR = [1770, 1910, 548], WIN = [1490, 200, 100, 86];
  S3.CELL = { FL, BY, BED, DOOR, WIN };
  S3.cell = (ctx, t, o = {}) => {
    const sun = o.sun ?? 0;
    nightGlaze(ctx, { x: 1400, y: 260, r: 1300, cool: o.coolCol || 'rgba(46,60,86,.36)' });
    ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2;
    for (let k = 0; k < 7; k++) { const y = 160 + k * 120 - 120; ctx.beginPath(); ctx.moveTo(-600, y); ctx.lineTo(2600, y); ctx.stroke(); for (let i = 0; i < 12; i++) { const x = (k % 2) * 140 + i * 280 - 520; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 120); ctx.stroke(); } }
    // pencere: gün batımında sıcak gök + tepe; parmaklık yalnız dikey (haç yok)
    const [wx, wy, ww, wh] = WIN;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, wx + ww / 2, wy + wh / 2, 420, `rgba(${Math.round(lerp(70, 190, sun))},${Math.round(lerp(90, 92, sun))},${Math.round(lerp(120, 46, sun))},${(.28 * (o.winA ?? 1)).toFixed(3)})`); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, ww, wh); ctx.clip();
    const sky = ctx.createLinearGradient(0, wy, 0, wy + wh); sky.addColorStop(0, mixCol('#2A3650', '#B85A2C', sun)); sky.addColorStop(1, mixCol('#4A5A72', '#E8A060', sun));
    ctx.fillStyle = sky; ctx.fillRect(wx, wy, ww, wh);
    if (sun > 0) { ctx.fillStyle = `rgba(255,214,140,${sun})`; ctx.beginPath(); ctx.arc(wx + ww * .62, wy + wh * .66 + (o.sunDrop || 0), 11, 0, TAU); ctx.fill(); }
    ctx.fillStyle = '#2A140B'; ctx.beginPath(); ctx.moveTo(wx - 4, wy + wh); ctx.lineTo(wx - 4, wy + wh * .72); ctx.quadraticCurveTo(wx + ww * .4, wy + wh * .6, wx + ww + 4, wy + wh * .76); ctx.lineTo(wx + ww + 4, wy + wh); ctx.fill();
    ctx.restore();
    ctx.fillStyle = SK.glaze; for (const bx of [wx + 23, wx + 47, wx + 71]) ctx.fillRect(bx, wy, 7, wh);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(wx, wy, ww, wh);
    // duvarda pencerenin ışık lekesi (alçak güneş): parmaklık gölgeli soluk sıcak dikdörtgen
    const pa = (o.patch ?? 0) * .22;
    if (pa > .005) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(200,110,50,${pa})`; ctx.beginPath(); ctx.moveTo(1010, 330); ctx.lineTo(1140, 318); ctx.lineTo(1150, 430); ctx.lineTo(1020, 444); ctx.closePath(); ctx.fill(); ctx.restore();
      ctx.fillStyle = `rgba(11,10,12,${pa * 2.6})`; for (const k of [.24, .48, .72]) { const x0 = lerp(1010, 1140, k), x1 = lerp(1020, 1150, k); ctx.beginPath(); ctx.moveTo(x0 - 4, 330 - k * 12); ctx.lineTo(x0 + 4, 330 - k * 12); ctx.lineTo(x1 + 4, 444 - k * 14); ctx.lineTo(x1 - 4, 444 - k * 14); ctx.fill(); } }
    // kapı (sol duvar): koyu açıklık, kalın kil çerçeve; açılınca dışarıdan soluk alacakaranlık ışığı
    const [d0, d1, dt] = DOOR, door = o.door || 0;
    ctx.fillStyle = '#060404'; ctx.fillRect(d0, dt, d1 - d0, FL - dt);
    if (door > .01) { const dl = o.doorLight || 'rgba(150,110,80,A)'; ctx.fillStyle = dl.replace('A', (.55 * door).toFixed(3)); ctx.fillRect(d1 - 6 - (d1 - d0 - 12) * door, dt + 6, (d1 - d0 - 12) * door, FL - dt - 6);
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, d0 + (d1 - d0) * .5, FL - 120, 260, dl.replace('A', (.18 * door).toFixed(3))); ctx.restore(); }
    // kapı kanadı (ahşap, kil): açıldıkça daralır
    const leaf = (d1 - d0) * (1 - door);
    if (leaf > 2) { ctx.fillStyle = SK.clayD; ctx.fillRect(d0, dt + 4, leaf, FL - dt - 4); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; for (let i = 1; i < 4; i++) { const x = d0 + leaf * i / 4; ctx.beginPath(); ctx.moveTo(x, dt + 8); ctx.lineTo(x, FL - 4); ctx.stroke(); } }
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(d0 - 6, FL); ctx.lineTo(d0 - 6, dt - 6); ctx.lineTo(d1 + 6, dt - 6); ctx.lineTo(d1 + 6, FL); ctx.stroke();
    // zemin
    ctx.fillStyle = '#140B07'; ctx.fillRect(-600, FL, 3200, 500);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-600, FL); ctx.lineTo(2600, FL); ctx.stroke();
  };
  S3.lamp = (ctx, t, x, y, s = 1.3, a = 1) => {
    if (a <= .01) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.ellipse(0, 0, 18, 6, 0, 0, TAU); ctx.fill(); ctx.fillRect(14, -3, 10, 4); ctx.restore(); return; }
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, x + 20, y - 20, 300, `rgba(255,170,90,${(a * (.18 + .03 * Math.sin(t * 9) + .02 * Math.sin(t * 5.3))).toFixed(3)})`); ctx.restore();
    ctx.save(); ctx.globalAlpha *= a; oilLamp(ctx, x, y, s, t); ctx.restore();
  };
  // genel karartma (sahnenin üstünde, yazıdan önce)
  S3.dark = (ctx, a, col = '5,7,12') => { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(${col},${a})`; ctx.fillRect(0, 0, CW, CH); ctx.restore(); };

  // ── kişiler ──
  const lkStu = (i) => ({ rf: true, beard: ['short', 'short', 'short', 'long', null][i % 5]  /* K4: öğrenci 1 sakallı (P073'te sakalsız uzun etekli figür 'Kadınları…' cümlesinde kadın okunuyordu) */ || undefined, hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true,
    robeCol: ['#A85A33', '#9C5230', '#A0583A', '#94502E', '#A65C36'][i % 5], himCol: ['#5E2C18', '#4E2414', '#6A3420', '#3E1F12', '#58301A'][i % 5], noHemBand: true });
  S3.LK = {
    SOK: LK_SOK, KRI: LK_KRI,
    GOR: { rf: true, beard: 'short', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#8E4A2C', himCol: '#3A1C10', noHemBand: true }, // görevli
    ZEH: { rf: true, hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#8A4628', himCol: '#33180E', noHemBand: true }, // zehri veren (sakalsız)
    stu: lkStu,
  };
  // oturan figür (yatak kenarında ya da taburede): pelvis (x, y), ayaklar yerde (fx), dir yön
  S3.seated = (x, y, s, dir, lk, p = {}, o = {}) => ({ x, y, s, dir, sty: o.sty || STY.red, lk, seed: o.seed ?? 7, idle: o.idle ?? .5, noFarArm: o.noFarArm ?? true, extra: o.extra ?? drape(lk.himCol), faceW: o.faceW,
    p: { torso: .05, neck: .05, head: .1, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p },
    ik: { fN: [x + dir * (o.fd ?? 26) * s, FL - 3, 0], fF: [x + dir * ((o.fd ?? 26) - 5) * s, FL - 3, 0], ...(o.ik || {}) } });
  // duran figür (ayakta, ayaklar yerde sabit)
  S3.standing = (x, s, dir, lk, p = {}, o = {}) => ({ x, y: (o.fl ?? FL) - 3 - 44.2 * s, s, dir, sty: o.sty || STY.red, lk, seed: o.seed ?? 11, idle: o.idle ?? .6, noFarArm: o.noFarArm,
    p: { torso: .03, neck: .04, head: .05, shN: .05, elN: .25, shF: -.05, elF: .3, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p },
    ik: { fN: [x + dir * 6 * s, (o.fl ?? FL) - 3, 0], fF: [x - dir * 5 * s, (o.fl ?? FL) - 3, 0], ...(o.ik || {}) } });
  const ground = groundOf(() => FL);
  // yürüyen figür (araclar/hareket yürüyüşü: walk.js, ayak kaymaz); ayrı katmanda, o.tint ile soğuk gölge (null: gölgesiz)
  S3.walk = (ctx, t, x, s, dir, lk, o = {}) => {
    const T = ctx.getTransform(), lx = layer('s3w'); lx.setTransform(T);
    const J = walkScene(lx, null, x, s, t, dir, { noCam: true, ground: o.ground || ground, sty: STY.red, lk, ...o });
    const tint = o.tint === undefined ? 'rgba(16,22,34,.42)' : o.tint;
    if (tint) { lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-atop'; lx.fillStyle = tint; lx.fillRect(0, 0, CW, CH); lx.globalCompositeOperation = 'source-over'; }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= o.a ?? 1; ctx.drawImage(LY.s3w, 0, 0); ctx.restore();
    return J;
  };
  S3.FLOOR = ground;

  // ── uzanan Sokrates (sırtüstü, baş solda) ve örtüsü ──
  // o: {px, py, s, cover (1: yüz örtülü … 0: örtü göğüste), coverA (örtü var mı), cold 0..1 (ayaktan göğse soğuk), p (poz ekleri), tint, armOut}
  // K4 (Fable izleyici B): yatan başta kulağın 'c' çizgisi gözün altına düşüp gülümseme okunuyordu → yatan figürde kulak çizilmez
  const LK_SOK_LIE = { ...LK_SOK, earHidden: true };
  S3.lieFig = (o = {}) => ({ x: 0, y: 0, s: o.s ?? 6.6, dir: 1, sty: STY.red, lk: LK_SOK_LIE, seed: 3, idle: o.idle ?? .05, noFarArm: true, faceW: o.faceW,
    p: { torso: .02, neck: .1, head: .08, hipN: .04, knN: .06, hipF: .08, knF: .1, ankN: -.05, ankF: -.1, shN: -.05, elN: .1, handN: 'flat', mouthFlat: true, blink: 0, ...(o.p || {}) } });
  S3.lie = (ctx, t, o = {}) => {
    const PX = o.px ?? 1290, PY = o.py ?? BY - 60, f = S3.lieFig(o);
    const Wt = ctx.getTransform();
    // katmanda çiz (soğuk ve ışık yalnız beden ve örtünün üstünde)
    const lx = layer('s3lie'); lx.setTransform(Wt);
    lx.save(); lx.translate(PX, PY); lx.rotate(-PI / 2);
    const { J, M } = joints(lx, f);
    figure(lx, f);
    const L = q => jointPt(lx, M, q);
    const hl = q => add(J.neckT, rot(q, J.headA)); // baş yereli → figür yereli
    const kn = J.LN.knee, an = J.LN.ank, cv = o.cover ?? 0;
    if (o.coverA !== 0) {
      // örtünün üst kenarı: cover=1 başın üstünden yüzü örter; cover=0 boyundan göğse
      // örtü başın üstünden (cover=1) ya da boyundan (cover=0) kalçaya kadar; bacaklar (khiton) ve ayaklar açıkta: baştan ayağa sargı değil
      const top1 = [hl([-6.5, -14.6]), hl([.5, -15.0]), hl([6.0, -11.6]), hl([8.2, -7]), hl([8.4, -2.5]), hl([7.6, 3.5]), [10.4, -24], [9.2, -16], [7.6, -8], [6.6, 0], [6.0, 6], [5.2, 9.5]];
      const top0 = [[-6.5, -33], [-2, -33.5], [2.6, -33], [6.4, -31.6], [9.0, -29.6], [10.2, -27.4], [10.4, -24], [9.2, -16], [7.6, -8], [6.6, 0], [6.0, 6], [5.2, 9.5]];
      const ease = smooth(clamp(cv)), b = .4 * Math.sin(t * 1.3) * (o.breath ?? 0);
      const top = top0.map((q, i) => lerp2(q, top1[i], ease)).map((q, i) => i >= 6 && i <= 8 ? [q[0] + b, q[1]] : q);
      const yEnd = 13, yTop = top[0][1], HEM = -16, nS = 9, hem = [[1.6, 12.2], [-5, 13.4]];
      for (let k = 0; k <= nS; k++) { const yy = lerp(yEnd, yTop, k / nS); hem.push([HEM + (k % 2 ? 1.2 : -.5) + (k === 0 || k === nS ? 3 : 0), yy]); }
      const cw = top.concat(hem).map(L);
      lx.save(); lx.beginPath(); spline(lx, cw, true, .8); lx.fillStyle = o.clothCol || '#6E331B'; lx.fill(); lx.lineWidth = 3; lx.strokeStyle = SK.ink; lx.stroke(); lx.clip();
      // kıvrımlar: beden üstünden yatağa, sarkan kısımda dikey
      lx.strokeStyle = 'rgba(201,112,63,.55)'; lx.lineCap = 'round';
      const fl = [[9.6, -22, -7, -18], [8.6, -13, -7, -10], [7.2, -5, -7, -2], [6.2, 3, -6, 6], [5.4, 8.5, -5, 11]];
      fl.forEach(([ax, ay, cx2, cy2], i) => { const A = L([ax, ay]), Cc = L([cx2, cy2]), m = L([(ax + cx2) / 2 + 2.5, (ay + cy2) / 2 + (i % 2 ? 2 : -1.5)]); lx.lineWidth = i % 2 ? 2 : 2.8; lx.beginPath(); lx.moveTo(...A); lx.quadraticCurveTo(...m, ...Cc); lx.stroke(); });
      for (let k = 1; k < nS; k++) { const yy = lerp(yEnd, yTop, k / nS) + 1.2, A = L([-9.4, yy]), Cc = L([HEM + .6, yy + .8]); lx.lineWidth = 2; lx.beginPath(); lx.moveTo(...A); lx.lineTo(...Cc); lx.stroke(); }
      if (ease > .05) { const hA = L(hl([1, -15.2])), hB = L(hl([8.4, -6])), hC = L(hl([8.6, 2])); lx.lineWidth = 2; lx.beginPath(); lx.moveTo(...hA); lx.quadraticCurveTo(...hB, ...hC); lx.globalAlpha = ease; lx.stroke(); lx.globalAlpha = 1; }
      lx.restore();
      // renkli kenar (himation bordürü): alt etek boyunca koyu sır bant + kil nokta dizisi; ucunda (diz altı) ikinci bant
      const band = (pts, w) => { lx.beginPath(); spline(lx, pts.map(L), false, .8); lx.lineWidth = w; lx.strokeStyle = o.bandCol || '#1A0D08'; lx.stroke(); };
      const hemPts = hem.slice(1).map(q => [q[0] + 2.4, q[1]]);
      band(hemPts, 7); const r = rng(3); lx.fillStyle = SK.clayL; for (let k = 1; k < 18; k++) { const q = L([HEM + 2.4 + (k % 2 ? .6 : 0), lerp(yEnd - 1, yTop + 2, k / 18)]); lx.beginPath(); lx.arc(q[0], q[1], 2.2, 0, TAU); lx.fill(); }
      band([top[top.length - 1], [1.6, 12.2], [-5, 13.4], [HEM + 2.4, yEnd + .6]], 6);
      // üst kenar ince kil çizgi
      lx.beginPath(); spline(lx, top.slice(0, 11).map(L), false, .8); lx.lineWidth = 2.2; lx.strokeStyle = SK.clay; lx.stroke();
    }
    if (o.after) o.after(lx, { J, M, L, hl });
    lx.restore();
    // soğuk: ayaktan başa doğru ilerleyen soluk mavi (yalnız beden ve örtüde)
    if (o.cold > 0) { const a0 = L([0, J.LN.ank[1] + 6]), a1 = L([0, -30]), fr = lerp2(a0, a1, clamp(o.cold));
      lx.setTransform(Wt); lx.globalCompositeOperation = 'source-atop';
      const g = lx.createLinearGradient(a0[0], a0[1], fr[0] + (a1[0] - a0[0]) * .12, fr[1] + (a1[1] - a0[1]) * .12);
      g.addColorStop(0, 'rgba(40,48,64,.5)'); g.addColorStop(.86, 'rgba(40,48,64,.32)'); g.addColorStop(1, 'rgba(40,48,64,0)'); // sönük-soğuk ton (mavi çizgi değil)
      lx.fillStyle = g; lx.fillRect(-3000, -3000, 9000, 9000); lx.globalCompositeOperation = 'source-over'; }
    if (o.tint) { lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-atop'; lx.fillStyle = o.tint; lx.fillRect(0, 0, CW, CH); lx.globalCompositeOperation = 'source-over'; }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3lie, 0, 0); ctx.restore();
    // dünya koordinatında baş ve ayak noktaları (kamera ve el hedefleri için)
    const toW = q => { const sp = Wt.multiply(new DOMMatrix().translate(PX, PY).rotate(-90)).multiply(M.multiply(new DOMMatrix())).transformPoint(new DOMPoint(q[0], q[1])); return [sp.x, sp.y]; };
    return { J, M, PX, PY };
  };
  // uzanan figürün yerel noktasını dünyaya çevir (ctx dönüşümü baseT+kamera iken)
  S3.lieW = (ctx, R, q) => { ctx.save(); ctx.translate(R.PX, R.PY); ctx.rotate(-PI / 2); const r = jointPt(ctx, R.M, q); const T = ctx.getTransform(); ctx.restore(); const sp = T.transformPoint(new DOMPoint(r[0], r[1])); const w = ctx.getTransform().inverse().transformPoint(sp); return [w.x, w.y]; };
  S3.lieHead = (ctx, R, q) => S3.lieW(ctx, R, add(R.J.neckT, rot(q, R.J.headA)));
  S3.bed = (ctx) => klineBed(ctx, BED[0], BED[1], BY, { leg: FL - BY - 26 });
  S3.pillow = (ctx, x) => { ctx.fillStyle = '#6A3119'; ctx.beginPath(); ctx.ellipse(x, BY - 30, 78, 32, -.05, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(201,112,63,.7)'; ctx.lineWidth = 2; ctx.stroke(); };
})();


// ===================== HÜCRE planları (E14–E29) =====================
// Hücre düzeni (bütün planlarda aynı): kapı sağda (x 1770–1910), pencere sağ üstte, yatak ortada (baş ucu solda),
// Kriton'un taburesi solda (x 650), öğrenciler solda dağınık (ayakta / taburede, sırasız), zehri veren sağdan girer.
(() => {
  const S3 = window.S3, { FL, BY } = S3.CELL, SS = 6.6;
  const W = (id, w, n, e) => Wd(id, w, n, e);
  const TINT = 'rgba(16,22,34,.42)';
  // konuşma: ağız kıpırtısı (a..b arası)
  const talk = (t, a, b, k = .55) => t > a && t < b ? k * Math.abs(Math.sin((t - a) * 9.5)) * clamp((t - a) / .15) * clamp((b - t) / .15) : 0;
  // gün batımı: E13–E16 güneş tepede; E17'den sonra alçalır; E24@örtülmüştü'de soğur; E29'da söner
  const sunAt = t => lerp(1, .55, ramp(t, S('E17'), S('E22'), E.lin)) * (1 - .85 * ramp(t, A('E24@örtülmüştü'), A('E24@örtülmüştü') + 1.6, E.io2));
  const coolAt = t => ramp(t, A('E24@örtülmüştü'), A('E24@örtülmüştü') + 1.6, E.io2);
  const bg = (ctx, t, o = {}) => { const sun = o.sun ?? sunAt(t), cool = o.cool ?? coolAt(t);
    S3.cell(ctx, t, { sun, door: o.door || 0, patch: 0, coolCol: `rgba(${Math.round(lerp(46, 40, cool))},${Math.round(lerp(60, 62, cool))},${Math.round(lerp(86, 104, cool))},${lerp(.36, .5, cool).toFixed(2)})`, winA: o.winA, sunDrop: o.sunDrop }); };
  const fig = (ctx, f, tint = TINT) => shadedFigure(ctx, f, { tint });
  // ağlama: avuç gözlerin üstünde, parmaklar kulağa doğru (dua ya da düşünme jesti okunmasın); k 0..1
  const weep = (ctx, f, k = 1) => { if (k <= 0) return f; const { J, M } = joints(ctx, f), hp = headPt(ctx, J, M, [8.6, -5.4]), w0 = jointPt(ctx, M, J.AN.wr);
    return { ...f, ik: { ...(f.ik || {}), hN: lerp2(w0, hp, E.io2(k)) }, p: { ...f.p, wrN: 1.45 * k, handN: 'flat', neck: (f.p.neck || 0) + .22 * k, head: (f.p.head || 0) + .18 * k, blink: k > .5 ? 1 : f.p.blink } }; };
  const KX = 560, PHX = 800, SOX = 1190; // K4 (Fable hassasiyet [1]): Sokrates yatakta sağa, Phaidon araya; dizler birbirine değmez // Kriton'un taburesi, Phaidon'un alçak taburesi, Sokrates'in yatak kenarındaki yeri
  const kriStool = (ctx) => stool(ctx, KX, FL, 120, 160);
  const kriton = (p = {}, o = {}) => S3.seated(KX + 12, FL - 172, 6.4, 1, LK_KRI, p, { seed: 17, fd: 25, ...o });
  const sokSeat = (x, dir, p = {}, o = {}) => S3.seated(x, BY - 8 - 4 * SS, SS, dir, LK_SOK, p, { seed: 3, fd: 15, ...o }); // K4: fd 24→15, bacak yataktan aşağı iner, Phaidon'un kucağına uzanmaz
  // öğrenciler (solda, sırasız): [x, tür, yön, ölçek]; tür 'a' ayakta, 'o' alçak taburede
  const STU = [[1590, 'a', -1, 6.2, 2], [330, 'a', 1, 6.55, 1], [800, 'o', 1, 6.3, 0]]; // dağınık: biri sağda kapının yanında, biri solda ayakta, Phaidon alçak taburede
  const lowStool = (ctx, x) => stool(ctx, x, FL, 90, 100);
  const student = (i, p = {}, o = {}) => { const [x0, k, dir, s, li] = STU[i], lk = S3.LK.stu(li), x = x0 + (o.dx || 0); // o.dx: plan başına kaydırma (K4)
    return k === 'a' ? S3.standing(x, s, dir, lk, p, { seed: 31 + i, ...o }) : S3.seated(x + 10, FL - 112, s, dir, lk, p, { seed: 31 + i, fd: 15, ...o }); };
  const holdCup = (ctx, M, J, w, o = {}) => { const wr = jointPt(ctx, M, J.AN.wr); S3.kase(ctx, wr[0] + (o.dx || 0), wr[1] - w * .02 + (o.dy || 0), w, { view: .36, ...o }); return wr; };
  const zehWalk = (ctx, t, x, dir, o = {}) => { let J0, M0; const J = S3.walk(ctx, t, x, SS, dir, S3.LK.ZEH, { seed: 61, onJoints: (j, m) => { J0 = j; M0 = m; }, ...o, p: { mouthFlat: true, ...(o.p || {}) } }); /* K4 (Fable hassasiyet [10]): zehri sunan adam gülümsemesin */ return { J: J0, M: M0 }; };

  // P066 · orta · E14 · Görevli ağlar, döner, çıkar
  plan('P066', (ctx, st) => {
    const t = st.t, tB = W('E14', 'başkaları'), tSo = W('E14', 'soylu'), tAg = W('E14', 'ağlayarak'), tD = W('E14', 'döndü'), tC = W('E14', 'çıktı');
    S3.cam(ctx, [1180, 590, 1.36], [1215, 585, 1.42], st);
    bg(ctx, t, { door: ramp(t, tC - .2, tC + .5, E.io2) });
    kriStool(ctx); S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4);
    fig(ctx, kriton({ neck: .1 + .12 * ramp(t, tAg, tAg + .8), head: .12 }));
    // Sokrates yatağın kenarında, görevliye bakar; 'soylu'da başını hafifçe kaldırır
    const up = ramp(t, tSo - .2, tSo + .6, E.io2);
    fig(ctx, sokSeat(1010, 1, { neck: .12 - .08 * up, head: .1 - .08 * up }, { ik: { hN: [1010 + 9 * SS, BY + 4], hF: [1010 + 6 * SS, BY + 6] } }));
    // görevli: başı önde konuşur; 'soylu'da gözünü kaldırır; 'ağlayarak' eli yüzüne; 'döndü' döner, kapıya yürür
    const turn = t >= tD + .15, cry = ramp(t, tAg - .1, tAg + .45, E.io2), mo = talk(t, tB, Se('E14') - 1.6);
    const raise = ramp(t, tSo - .3, tSo + .5, E.io2) * (1 - cry);
    if (!turn) {
      const p = { neck: .28 - .2 * raise, head: .2 - .14 * raise, mouthOpen: mo * (1 - cry), mouthFlat: false, torso: .03 + .08 * cry };
      fig(ctx, weep(ctx, S3.standing(1390, SS, -1, S3.LK.GOR, p, { seed: 41 }), cry));
    } else {
      const x = lerp(1400, 1840, ramp(t, tD + .15, Se('E14') + 1.6, E.lin));
      S3.walk(ctx, t, x, SS, 1, S3.LK.GOR, { seed: 41, stride: 30, neck: .5, head: .3, p: { blink: .8 } });
    }
  }, { mb: 4 });

  // P067 · yakın · E15 · Kriton pencereyi gösterir: tepelerde güneş; 'acele' eli iner
  plan('P067', (ctx, st) => {
    const t = st.t, tK = W('E15', 'bekletmek'), tG = W('E15', 'güneş'), tAc = W('E15', 'acele');
    S3.cam(ctx, [1395, 405, 2.15], [1405, 398, 2.24], st);
    bg(ctx, t, { sunDrop: 6 * ramp(t, st.at, st.end, E.lin) });
    const s = SS, f = S3.standing(1215, s, 1, LK_KRI, { neck: -.05, head: -.12 + .06 * ramp(t, tAc, tAc + .6), mouthOpen: talk(t, tG, Se('E15')), mouthFlat: false, shN: .05, elN: .2 }, { seed: 17, noFarArm: true });
    const { J, M } = joints(ctx, f);
    fig(ctx, f, 'rgba(16,22,34,.3)');
    // yakın kol tek kontur: 'bekletmek'te kalkar, 'güneş'te pencereyi gösterir (dirsek bükük, kol düz kalkmaz), 'acele'de iner
    const sh = jointPt(ctx, M, J.shoulder), rest = jointPt(ctx, M, J.AN.wr);
    const pt = [sh[0] + 150, sh[1] - 50], lift = ramp(t, tK, tG + .1, E.io2) * (1 - ramp(t, tAc, tAc + .7, E.io2));
    const pnt = ramp(t, tG - .3, tG + .2) * (1 - ramp(t, tAc - .1, tAc + .3));
    S3.arm(ctx, sh, lerp2(rest, pt, lift), s, { bend: -1, hand: pnt > .5 ? 'point' : 'flat', wr: .05 * lift, flip: 1, k: 1.08, fill: SK.clay, sleeve: { col: LK_KRI.robeCol, to: .5 }, shoulder: {}, tint: 'rgba(16,22,34,.3)' });
  }, { mb: 4 });

  // P068 · orta · E16 · Sokrates başını iki yana sallar; 'gülünç' ellerini dizine koyar
  plan('P068', (ctx, st) => {
    const t = st.t, tE = W('E16', 'etmedi'), tH = W('E16', 'hayata'), tG = W('E16', 'gülünç');
    S3.cam(ctx, [850, 575, 1.48], [870, 570, 1.55], st);
    bg(ctx, t); kriStool(ctx); S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4);
    const shake = t > tE - .2 && t < tE + 1.0 ? .07 * Math.sin((t - tE + .2) * 15) * Math.sin(clamp((t - tE + .2) / 1.2) * PI) : 0;
    fig(ctx, kriton({ neck: .08 + .14 * ramp(t, tG + .2, tG + 1), head: .12 }));
    // eller: kucakta → 'hayata'da açık el öne (konuşma) → 'gülünç'te dizlerde
    const knee = [SOX - 40 - 15.5 * SS, BY - 8], lap = [SOX - 6 * SS, BY + 4], fw = [SOX - 16 * SS, BY - 60];
    const g1 = ramp(t, tH - .2, tH + .4, E.io2) * (1 - ramp(t, tG - .3, tG + .2, E.io2)), g2 = ramp(t, tG - .1, tG + .5, E.io2);
    const hN = lerp2(lerp2(lap, fw, g1), knee, g2), hF = lerp2([lap[0] + 10, lap[1] + 2], [knee[0] + 30, knee[1] + 2], g2);
    fig(ctx, sokSeat(SOX, -1, { head: .1 + shake, neck: .1, mouthOpen: talk(t, W('E16', 'bir'), Se('E16')), mouthFlat: false, blink: t > tE && t < tE + .5 ? .8 : undefined, handN: 'flat' }, { ik: { hN, hF }, noFarArm: false }));
  }, { mb: 4 });

  // P069 · geniş · E17 · BEDEL: bir adam elinde kâseyle girer; 'zehir'de kâse tek sıcak nokta
  plan('P069', (ctx, st) => {
    const t = st.t, tG = W('E17', 'girdi'), tZ = W('E17', 'zehir'), tV = W('E17', 'vardı');
    S3.cam(ctx, [1000, 580, .93], [1040, 585, .97], st);
    bg(ctx, t, { door: ramp(t, st.at - .4, st.at + .3, E.io2) * (1 - ramp(t, tV + .4, tV + 1.2, E.io2)) });
    kriStool(ctx); S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4); lowStool(ctx, PHX);
    // öğrenciler ve Kriton: kapıya döner ('girdi')
    const lookD = ramp(t, tG - .2, tG + .6, E.io2);
    STU.forEach((_, i) => fig(ctx, student(i, { neck: .1 - .05 * lookD, head: .05 - .05 * lookD * (i % 2) })));
    fig(ctx, kriton({ neck: .06, head: .12 - .1 * lookD }));
    // Sokrates: kapıya döner ('girdi'), oturur
    fig(ctx, sokSeat(SOX, 1, { neck: .05, head: .05 }, { ik: { hN: [SOX + 8 * SS, BY + 2], hF: [SOX + 5 * SS, BY + 4] } }));
    // zehri veren: kapıdan girer, Sokrates'in önünde durur; kâse elinde, önde
    const wk = ramp(t, st.at - .2, tV + .2, E.lin), x = lerp(1850, 1420, wk), stand = ramp(t, tV - .3, tV + .4, E.io2);
    const R = zehWalk(ctx, t, x, -1, { stand, stride: 30, p: { shN: .95 + .25 * stand, elN: .45, handN: 'fist', neck: .05, head: .05 } });
    const dim = ramp(t, tZ - .15, tZ + .7, E.io2) * .52;
    S3.dark(ctx, dim, '6,8,14');
    holdCup(ctx, R.M, R.J, 118, { dy: -8 });
  }, { mb: 4 });

  // P070 · yakın · E18 · Sokrates kâseyi alır (kapı C: S3.kase + tek konturlu kollar); el sabit, 'baktı' göz adama
  plan('P070', (ctx, st) => {
    const t = st.t, tK = W('E18', 'kâseyi'), tA = W('E18', 'aldı'), tD = W('E18', 'dik'), tBa = W('E18', 'baktı');
    S3.cam(ctx, [1000, 560, 1.0], [1030, 548, 1.07], st);
    nightGlaze(ctx, { x: 1250, y: 520, r: 1100, cool: 'rgba(44,60,88,.5)' });
    const cup = [1190, 660], cw = 390;
    const give = ramp(t, st.at - .4, tK + .1, E.out3), leave = ramp(t, tA + .25, tA + 1.1, E.io2);
    const cupX = lerp(cup[0] + 260, cup[0], give), cupY = lerp(cup[1] + 30, cup[1], give);
    const s = 22, grip = ramp(t, tK - .35, tA + .05, E.io2), look = ramp(t, tD - .25, tD + .35, E.io2) , eyeA = ramp(t, tBa - .2, tBa + .3, E.io2);
    const fS = { x: 520, y: 1220, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 5, idle: .3, noFarArm: true, faceW: 1.1, extra: drape(LK_SOK.himCol),
      p: { torso: .12, neck: .1 - .05 * look, head: .18 - .14 * look, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: 'flat', eyeWide: .25 * look + .1 * eyeA, scowl: .2 * look, mouthFlat: true, blink: 0 } };
    const hand0 = [cup[0] - 330, cup[1] + 300], hand1 = [cupX - 22, cupY + 2];
    fS.ik = { hN: lerp2(hand0, hand1, grip) };
    if (leave < 1) S3.arm(ctx, [2010 + 200 * leave, 430], [cupX + 34 + 420 * E.in2(leave), cupY + 26 + 160 * leave], 22, { bend: 1, hand: 'flat', flip: -1, fill: SK.clay, sleeve: { col: '#33180E', to: .62 }, tint: 'rgba(16,22,34,.5)' });
    S3.kase(ctx, cupX, cupY, cw, { view: .38 });
    const { J, M } = joints(ctx, fS);
    shadedFigure(ctx, fS, { tint: 'rgba(16,22,34,.46)' });
    const sh = jointPt(ctx, M, J.shoulder), wr = jointPt(ctx, M, J.AN.wr);
    S3.arm(ctx, sh, wr, s, { bend: -1, hand: grip > .8 ? 'fist' : 'flat', flip: 1, k: 1.1, fill: SK.clay, sleeve: { col: LK_SOK.robeCol, to: .5 }, shoulder: {}, tint: 'rgba(16,22,34,.46)' });
  }, { mb: 4 });

  // P071 · orta · E19 · Arkadan: Sokrates kâseyi kaldırır ve içer (siluet; dudağa yakın plan yok); 'içti' kâse iner, boş
  // Motor yalnız profil çizer: sırttan görünüş burada çizilir (kel baş, ense saçı, kulaklar, omuzlar, himation, kollar). Tek figür, ters ışık.
  plan('P071', (ctx, st) => {
    const t = st.t, tK = W('E19', 'kâseyi'), tDu = W('E19', 'dudaklarına'), tSa = W('E19', 'sakin'), tI = W('E19', 'içti');
    S3.cam(ctx, [960, 560, 1.0], [960, 545, 1.05], st);
    nightGlaze(ctx, { x: 1240, y: 330, r: 1000, cool: 'rgba(46,60,86,.4)' });
    ctx.strokeStyle = 'rgba(201,112,63,.1)'; ctx.lineWidth = 2;
    for (let k = 0; k < 8; k++) { const y = 40 + k * 130; ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(2200, y); ctx.stroke(); for (let i = 0; i < 9; i++) { const x = (k % 2) * 150 + i * 300 - 120; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 130); ctx.stroke(); } }
    // pencere (önde, sıcak): figür ters ışıkta koyu siluet
    const wx = 1240, wy = 170, ww = 230, wh = 196;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, wx + ww / 2, wy + wh / 2, 720, `rgba(190,92,40,${(.3 + .03 * Math.sin(t * .7)).toFixed(3)})`); ctx.restore();
    const sky = ctx.createLinearGradient(0, wy, 0, wy + wh); sky.addColorStop(0, '#9A4A24'); sky.addColorStop(1, '#D88A50');
    ctx.fillStyle = sky; ctx.fillRect(wx, wy, ww, wh); ctx.fillStyle = '#2A140B'; ctx.beginPath(); ctx.moveTo(wx, wy + wh); ctx.lineTo(wx, wy + wh * .7); ctx.quadraticCurveTo(wx + ww * .5, wy + wh * .58, wx + ww, wy + wh * .74); ctx.lineTo(wx + ww, wy + wh); ctx.fill();
    ctx.fillStyle = SK.glaze; for (const k of [.24, .5, .76]) ctx.fillRect(wx + ww * k - 8, wy, 16, wh);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 8; ctx.strokeRect(wx, wy, ww, wh);
    ctx.fillStyle = '#140B07'; ctx.fillRect(-200, 960, 2400, 300); ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-200, 960); ctx.lineTo(2200, 960); ctx.stroke();
    // zaman: 'kâseyi' kaldırır → 'dudaklarına' baş hizasında → 'sakin sakin' içer (baş hafif geriye) → 'içti' iner, sağ elde boş kâse
    const up = ramp(t, tK - .3, tDu + .6, E.sine), down = ramp(t, tI + .05, tI + 1.0, E.io2), drink = ramp(t, tSa - .3, tI, E.io2) * (1 - down);
    const bx = 880, by = 520 + 10 * drink; // başın merkezi
    const body = '#3A1F14', skin = '#4A2A1A', him = '#2A140C', ink = '#0A0705';
    const shL = [bx - 150, 690], shR = [bx + 150, 690];
    // dirsekler: kaldırınca yana ve yukarı açılır; ön kollar başın önüne gider (görünmez)
    const elL = lerp2(lerp2([bx - 200, 860], [bx - 225, 640], up), [bx - 205, 860], down), elR = lerp2(lerp2([bx + 200, 860], [bx + 225, 640], up), [bx + 212, 850], down);
    const limb = (a, b, w0, w1) => { const d = sub(b, a), n = scl([-d[1], d[0]], 1 / len(d)); return [add(a, scl(n, w0)), add(lerp2(a, b, .5), scl(n, (w0 + w1) * .55)), add(b, scl(n, w1)), sub(b, scl(n, w1)), sub(lerp2(a, b, .5), scl(n, (w0 + w1) * .55)), sub(a, scl(n, w0))]; };
    // kâse (başın önünde): kalkıkken kulplar ve çanağın kenarı başın iki yanından görünür
    const cupA = clamp(up * 4) * (1 - clamp(down * 2.5)); // yarı saydam 'hayalet' kâse olmasın
    // tur 2: kâse başın üstüne çıkmaz; ağız hizasına kalkar, başın arkasında kaybolur; kulplar yalnız kulak hizasında az görünür (kısa yay: alt karelerde kopya yok)
    if (cupA > .01) { const cy = lerp(by + 250, by + 128, up), cw = 150; // K4 (Fable hassasiyet [4]): kâse başın arkasında kalır, kulplar başın çevresinde halka yapmaz
      ctx.save(); ctx.globalAlpha *= cupA; S3.kase(ctx, bx, cy, cw, { view: .16, rot: -.04 * drink }); ctx.restore(); }
    const fo = lerp2(elR, [elR[0] + 6, 1010], down); // inişte sağ ön kol
    const shapes = [
      { path: c => { c.moveTo(bx - 170, 1220); c.bezierCurveTo(bx - 200, 980, bx - 215, 760, bx - 150, 700); c.quadraticCurveTo(bx - 80, 650, bx, 650); c.quadraticCurveTo(bx + 80, 650, bx + 150, 700); c.bezierCurveTo(bx + 215, 760, bx + 200, 980, bx + 170, 1220); c.closePath(); }, fill: body },
      { path: c => spline(c, limb(shL, elL, 46, 34)), fill: body }, { path: c => spline(c, limb(shR, elR, 46, 34)), fill: body },
      { path: c => c.arc(elL[0], elL[1], 30, 0, TAU), fill: body }, { path: c => c.arc(elR[0], elR[1], 30, 0, TAU), fill: body },
      { path: c => { c.moveTo(bx - 52, 600); c.lineTo(bx + 52, 600); c.lineTo(bx + 66, 680); c.lineTo(bx - 66, 680); c.closePath(); }, fill: skin }, // ense
      { path: c => { c.moveTo(bx, by - 120); c.bezierCurveTo(bx + 70, by - 120, bx + 92, by - 60, bx + 90, by + 4); c.bezierCurveTo(bx + 88, by + 70, bx + 50, by + 108, bx, by + 110); c.bezierCurveTo(bx - 50, by + 108, bx - 88, by + 70, bx - 90, by + 4); c.bezierCurveTo(bx - 92, by - 60, bx - 70, by - 120, bx, by - 120); }, fill: skin }, // baş (arkadan)
      { path: c => { for (const sg of [-1, 1]) { c.moveTo(bx + sg * 84, by - 14); c.quadraticCurveTo(bx + sg * 112, by - 10, bx + sg * 106, by + 22); c.quadraticCurveTo(bx + sg * 100, by + 44, bx + sg * 82, by + 40); c.closePath(); } }, fill: skin }, // kulaklar
    ];
    if (down > .02) shapes.push({ path: c => spline(c, limb(elR, fo, 32, 26)), fill: body });
    // K4 (Fable hassasiyet [4]): ön kollar başa doğru içe kıvrılır; dirsek yuvarlağı tek başına yumruk okunuyordu
    else if (up > .05) { const k = clamp(up * 1.4), hL = lerp2(elL, [bx - 40, by + 18], k), hR = lerp2(elR, [bx + 40, by + 18], k); // ön kol başın yanından öne (yüze) gider, başın arkasında kaybolur
      shapes.push({ path: c => spline(c, limb(elL, hL, 30, 22)), fill: body }, { path: c => spline(c, limb(elR, hR, 30, 22)), fill: body }); }
    S3.union(ctx, shapes, { ink, lw: 3.2, detail: c => {
      // ense saçı: kulaktan kulağa koyu, alt kenarı bukleli (kırçıl birkaç tel); kel tepe kil tonunda
      c.fillStyle = '#1C110B'; c.beginPath(); c.moveTo(bx - 88, by - 6); c.bezierCurveTo(bx - 60, by + 4, bx + 60, by + 4, bx + 88, by - 6);
      c.bezierCurveTo(bx + 90, by + 50, bx + 60, by + 100, bx + 28, by + 108);
      for (let i = 0; i <= 6; i++) { const x = bx + 28 - i * 56 / 6; c.quadraticCurveTo(x - 4, by + 122, x - 9.3, by + 108); }
      c.bezierCurveTo(bx - 60, by + 100, bx - 90, by + 50, bx - 88, by - 6); c.fill();
      c.strokeStyle = 'rgba(170,150,130,.22)'; c.lineWidth = 2; c.lineCap = 'round';
      for (let i = 0; i < 5; i++) { const x = bx - 62 + i * 31 + (i % 2) * 6, y = by + 26 + (i % 3) * 14; c.beginPath(); c.moveTo(x, y); c.bezierCurveTo(x + 10, y + 8, x - 8, y + 18, x + 4, y + 30); c.stroke(); }
      c.strokeStyle = ink; c.lineWidth = 2.4; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(bx + sg * 92, by - 2); c.quadraticCurveTo(bx + sg * 104, by + 10, bx + sg * 96, by + 28); c.stroke(); }
      // himation: sol omuzdan sağ kalçaya çapraz, kıvrımlı; kenar bandı
      c.fillStyle = him; c.beginPath(); c.moveTo(bx - 205, 780); c.quadraticCurveTo(bx - 160, 700, bx - 70, 690); c.lineTo(bx + 205, 990); c.lineTo(bx + 180, 1220); c.lineTo(bx - 180, 1220); c.closePath(); c.fill();
      c.strokeStyle = 'rgba(201,112,63,.26)'; c.lineWidth = 3; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(bx - 185 + i * 32, 800 + i * 26); c.quadraticCurveTo(bx - 60 + i * 42, 920 + i * 10, bx - 120 + i * 60, 1220); c.stroke(); }
      c.strokeStyle = 'rgba(201,112,63,.5)'; c.lineWidth = 6; c.beginPath(); c.moveTo(bx - 70, 690); c.lineTo(bx + 205, 990); c.stroke();
      // pencereden ışık kenarı (sağ üst): kel tepede ve sağ omuzda ince sıcak çizgi
      c.strokeStyle = 'rgba(232,146,84,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(bx + 8, by - 118); c.bezierCurveTo(bx + 66, by - 116, bx + 88, by - 64, bx + 88, by - 8); c.stroke();
      c.beginPath(); c.moveTo(bx + 150, 702); c.bezierCurveTo(bx + 196, 730, bx + 206, 770, bx + 204, 820); c.stroke();
    } });
    // inişte: sağ elde kâse eğik, iç yüzü görünür (boş)
    if (down > .02) S3.kase(ctx, fo[0] + 24, fo[1] - 36, 190, { view: .55, rot: -.55 * down, empty: true, a: clamp(down * 2) });
  }, { mb: 4 });

  // P072 · geniş · E20 · Öğrenciler ağlar; Kriton kalkıp çıkar; bir öğrenci başını eğer
  plan('P072', (ctx, st) => {
    const t = st.t, tGz = W('E20', 'gözyaşlarını'), tK = W('E20', 'kriton'), tKa = W('E20', 'kalkıp'), tC = W('E20', 'çıktı'), tAg = W('E20', 'ağlamaya');
    S3.cam(ctx, [900, 575, .93], [880, 575, .96], st);
    bg(ctx, t); kriStool(ctx); S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4); lowStool(ctx, PHX);
    // Phaidon (taburede) yüzünü himation'la örter ('gözyaşlarını'); ayaktaki öğrenci başını eğer ('ağlamaya'); diğeri eli yüzünde
    const cov = ramp(t, tGz - .1, tGz + .6, E.io2), bow = ramp(t, tAg - .1, tAg + .6, E.io2);
    // K4 (Fable hassasiyet [8]): Kriton çıkarken öğrenciyle yüz yüze bitişikti → Kriton önce (arkada) çizilir, öğrenci sırtını döner
    const up = ramp(t, tK, tKa + .4, E.io2), go = ramp(t, tKa + .3, st.end, E.lin);
    if (go <= 0) fig(ctx, kriton({ torso: .04 + .2 * up, neck: .1, head: .15 }, { }));
    else S3.walk(ctx, t, lerp(KX + 40, -160, go), 6.4, -1, LK_KRI, { seed: 17, stride: 30, neck: .25, head: .15, tint: 'rgba(8,10,16,.55)' });
    fig(ctx, weep(ctx, student(0, { neck: .1, head: .1 }), cov));
    fig(ctx, S3.standing(300, 6.55, -1, S3.LK.stu(1), { neck: lerp(.05, .55, bow), head: lerp(.05, .35, bow), torso: .03 + .12 * bow, blink: bow > .4 ? 1 : undefined }, { seed: 32 }));
    fig(ctx, student(2, { torso: .05 + .25 * cov, neck: .2 + .3 * cov, head: .2 + .2 * cov, blink: cov > .3 ? 1 : undefined }, { ik: { hN: [PHX + 50 + 6 * 6.3, FL - 112 - 50 * cov], hF: [PHX + 50 + 2 * 6.3, FL - 112 - 44 * cov] } }));
    // (Kriton yukarıda, öğrencilerin arkasında çizildi)
    // Sokrates oturur, öğrencilere döner ('ağlamaya')
    fig(ctx, sokSeat(SOX, -1, { neck: .08, head: .1 - .05 * bow }, { ik: { hN: [SOX - 8 * SS, BY + 2], hF: [SOX - 5 * SS, BY + 4] } }));
    // zehri veren: sağda, kapının yanında bekler; kâseyi geri almış (elinde, aşağıda)
    fig(ctx, S3.standing(1430, SS, -1, S3.LK.ZEH, { neck: .15, head: .1 }, { seed: 61 }));
  }, { mb: 4 });

  // P073 · orta · E21 · Sokrates azarlar; öğrenciler susar
  plan('P073', (ctx, st) => {
    const t = st.t, tAz = W('E21', 'azarladı'), tKa = W('E21', 'kadınları'), tI = W('E21', 'insan'), tO = W('E21', 'ölmeli'), tU = W('E21', 'utandılar'), tSu = W('E21', 'sustular');
    S3.cam(ctx, [900, 590, 1.42], [915, 585, 1.48], st);
    bg(ctx, t); S3.bed(ctx); lowStool(ctx, PHX - 80);
    // 'azarladı': ön kol öne, avuç aşağı (yumruk ya da kalkık kol değil); 'insan'da el iner; 'ölmeli' baş dik
    const g = ramp(t, tAz - .2, tAz + .4, E.io2) * (1 - ramp(t, tI - .1, tI + .5, E.io2)), firm = ramp(t, tO - .2, tO + .4, E.io2);
    fig(ctx, sokSeat(SOX, -1, { neck: .02 - .04 * firm, head: .02 - .06 * firm, scowl: .3 * g, mouthOpen: talk(t, tKa, Se('E21') - 2.4), mouthFlat: false, handN: 'flat' },
      { ik: { hN: lerp2([SOX - 7 * SS, BY + 4], [SOX - 15 * SS, BY - 34], g), hF: [SOX - 5 * SS, BY + 4] }, noFarArm: false }));
    // öğrenciler: 'utandılar' başlar eğilir (biri, ötekiler yüzü yana), 'sustular' herkes başını kaldırır
    const sh = ramp(t, tU - .1, tU + .5, E.io2) * (1 - ramp(t, tSu, tSu + .6, E.io2)), lift = ramp(t, tSu, tSu + .6, E.io2);
    fig(ctx, student(2, { torso: .08 + .14 * sh, neck: .1 + .4 * sh - .05 * lift, head: .1 + .25 * sh, blink: sh > .5 ? 1 : undefined }, { dx: -80, ik: { hN: [PHX + -30 + 6 * 6.3, FL - 120], hF: [PHX + -30 + 2 * 6.3, FL - 116] } }));
    fig(ctx, student(1, { neck: .3 - .25 * lift + .15 * sh, head: .2 - .15 * lift, torso: .05 }));
  }, { mb: 4 });

  // P074 · geniş · E22 · Sokrates hücrede yürür; 'ağırlaşınca' yavaşlar; yatağa oturur ve 'uzandı'da sırtüstü uzanır
  plan('P074', (ctx, st) => {
    const t = st.t, tY = W('E22', 'yürüdü'), tAg = W('E22', 'ağırlaşınca'), tSi = W('E22', 'sırtüstü'), tU = W('E22', 'uzandı');
    S3.cam(ctx, [980, 575, .94], [1000, 580, .98], st);
    bg(ctx, t); kriStool(ctx); S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4); lowStool(ctx, PHX);
    fig(ctx, kriton({ neck: .2, head: .15 }));
    STU.forEach((_, i) => fig(ctx, student(i, { neck: .12, head: .05 })));
    S3.pillow(ctx, 1013);
    const PX = 1290, xs = 1330; // yürüyüşün sonu (yatağın önünde)
    const sit = ramp(t, tAg + .15, tSi + .25, E.io2), lie = ramp(t, tU - .35, tU + .55, E.io2);
    if (sit <= 0) {
      const wk = ramp(t, st.at - .4, tAg + .3, E.out2), x = lerp(1560, xs, wk), stand = ramp(t, tAg - .2, tAg + .2, E.io2);
      S3.walk(ctx, t, x, SS, -1, LK_SOK, { seed: 3, stride: 26, stand, neck: .12, head: .08, lean: .1 });
    } else if (lie <= 0) {
      // ayakta → yatağın kenarına oturuş (ayaklar yerde sabit; pelvis iner ve geri gider)
      const st0 = S3.standing(xs, SS, 1, LK_SOK, {}, {}), sp = [PX - 40, BY - 8 - 4 * SS];
      const f = { ...st0, x: lerp(xs, sp[0], sit), y: lerp(st0.y, sp[1], sit), extra: sit > .5 ? drape(LK_SOK.himCol) : undefined, noFarArm: true,
        p: { torso: lerp(.03, .12, Math.sin(sit * PI)) , neck: .12, head: .08, handN: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
        ik: { fN: [xs + 8 * SS, FL - 3, 0], fF: [xs - 2 * SS, FL - 3, 0], hN: [lerp(xs + 5 * SS, sp[0] - 4 * SS, sit), lerp(FL - 300, BY + 4, sit)] } };
      fig(ctx, f);
    } else {
      // oturuştan sırtüstü uzanmaya: beden pelvis çevresinde döner, bacaklar yatağa uzanır
      const sp = [PX - 40, BY - 8 - 4 * SS], lp = [PX, BY - 60];
      ctx.save(); ctx.translate(...lerp2(sp, lp, lie)); ctx.rotate(-PI / 2 * E.io2(lie));
      fig(ctx, { x: 0, y: 0, s: SS, dir: 1, sty: STY.red, lk: LK_SOK, seed: 3, idle: .1, noFarArm: true, extra: lie < .5 ? drape(LK_SOK.himCol) : undefined,
        p: { torso: lerp(.1, .02, lie), neck: .12 - .02 * lie, head: .08, hipN: lerp(1.5, .04, lie), knN: lerp(1.5, .06, lie), hipF: lerp(1.4, .08, lie), knF: lerp(1.4, .1, lie), ankN: -.05, ankF: -.1, shN: -.05, elN: .1, handN: 'flat', mouthFlat: true } });
      ctx.restore();
    }
  }, { mb: 4 });

  // P075 · ayrıntı · E23 · Zehri veren adamın eli Sokrates'in ayağına; 'Hissetmiyordu' el çekilir. Yalnız ayak ve el; gerçekçi ayrıntı yok.
  plan('P075', (ctx, st) => {
    const t = st.t, tZ = W('E23', 'zehri'), tSi = W('E23', 'sıktı'), tSo = W('E23', 'sordu'), tH = W('E23', 'hissetmiyordu');
    S3.cam(ctx, [960, 560, 1.0], [975, 556, 1.05], st);
    nightGlaze(ctx, { x: 1300, y: 300, r: 1200, cool: 'rgba(44,60,88,.42)' });
    // şilte (yatay, koyu) ve himation'ın ucu (bordürlü) baldırın üstünde
    ctx.fillStyle = '#5A2A16'; ctx.beginPath(); ctx.roundRect(-200, 720, 2400, 120, 30); ctx.fill(); ctx.strokeStyle = 'rgba(201,112,63,.55)'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = SK.clay; ctx.fillRect(-200, 846, 2400, 46); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-200, 868); ctx.lineTo(2200, 868); ctx.stroke();
    const sc = 20, cold = ramp(t, tH - .3, tH + 1.2, E.io2);
    // baldır (yatay, sağa) + ayak (topuk şiltede, parmaklar yukarı): tek kontur
    const kneeX = -100, an = [1010, 700];
    const shin = limbPts(PROF.shin, BL.sh, 1).map(([x, y]) => [an[0] - (BL.sh - y) * sc, an[1] - x * sc]);
    const foot = FOOT.map(([x, y]) => [an[0] + y * sc, an[1] - x * sc]); // ayak bileğinden yukarı (parmaklar yukarı), taban sağda
    const press = ramp(t, tSi - .25, tSi + .2, E.io2) * (1 - ramp(t, tH - .1, tH + .6, E.io2));
    S3.union(ctx, [{ path: c => { c.moveTo(-300, an[1] - 3.2 * sc); c.lineTo(an[0] - BL.sh * sc + 40, an[1] - 3.3 * sc); c.lineTo(an[0] - BL.sh * sc + 40, an[1] + 3.3 * sc); c.lineTo(-300, an[1] + 3.3 * sc); c.closePath(); }, fill: SK.clay },
      { path: c => spline(c, shin), fill: SK.clay }, { path: c => spline(c, foot), fill: SK.clay }], { lw: 3,
      tint: cold > 0 ? `rgba(70,100,150,${(.35 * cold).toFixed(3)})` : null,
      detail: c => { c.strokeStyle = SK.ink; c.lineWidth = 3; c.lineCap = 'round'; // bilek kemiği ve parmak çizgileri (kısa, vazo uylaşımı)
        c.beginPath(); c.arc(an[0] + .2 * sc, an[1] + .2 * sc, .7 * sc, PI * .65, PI * 1.55); c.stroke();
        for (const k of [6.4, 7.7, 9.0]) { c.beginPath(); c.moveTo(an[0] + 3.0 * sc, an[1] - k * sc); c.lineTo(an[0] + 2.2 * sc, an[1] - (k + .4) * sc); c.stroke(); } } });
    // himation ucu baldırın üstünde (bordür)
    ctx.fillStyle = '#6E331B'; ctx.beginPath(); ctx.moveTo(-300, 560); ctx.quadraticCurveTo(200, 600, 380, 630); ctx.quadraticCurveTo(430, 700, 400, 780); ctx.lineTo(-300, 800); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.stroke();
    ctx.strokeStyle = '#1A0D08'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(360, 628); ctx.quadraticCurveTo(410, 700, 382, 782); ctx.stroke();
    ctx.fillStyle = SK.clayL; for (let k = 0; k < 6; k++) { ctx.beginPath(); ctx.arc(lerp(372, 392, Math.sin(k)), lerp(640, 770, k / 5), 3, 0, TAU); ctx.fill(); }
    ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 3; for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-200 + k * 120, 600 + k * 6); ctx.quadraticCurveTo(-120 + k * 130, 700, -160 + k * 140, 790); ctx.stroke(); }
    // el: sağ üstten (omuz kadraj dışında); 'sıktı'da ayağın üstünü kavrar, 'Hissetmiyordu'da çekilir
    const come = ramp(t, st.at - .3, tZ + 1.0, E.out3), away = ramp(t, tH + .05, tH + 1.0, E.io2);
    const grip = [an[0] + 1.0 * sc, an[1] - 6.6 * sc + press * 10];
    const wr = lerp2(lerp2([1420, 260], grip, come), [1460, 200], away);
    S3.arm(ctx, [1230, 0], wr, 21, { bend: 1, hand: press > .5 ? 'press' : 'flat', flip: -1, wr: .25, k: 1, fill: SK.clay, sleeve: { col: '#33180E', to: .65 }, tint: 'rgba(16,22,34,.4)' });
  }, { mb: 4 });

  // P076 · orta · E24 · Yatakta Sokrates; örtü yüzüne çekili (himation, kıvrımlı, renkli kenar); soğuk ayaktan yukarı; 'örtülmüştü' ışık soğur
  plan('P076', (ctx, st) => {
    const t = st.t, tS = W('E24', 'soğuk'), tC = W('E24', 'çıkıyordu', 0, true);
    S3.cam(ctx, [1240, 615, 1.42], [1225, 610, 1.5], st);
    bg(ctx, t); S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4, 1.3, 1 - .3 * coolAt(t)); S3.pillow(ctx, 1013);
    S3.lie(ctx, t, { cover: 1, cold: ramp(t, tS - .2, tC + .3, E.io2) * .78, tint: 'rgba(16,22,34,.36)' });
  }, { mb: 4 });

  // P077 · yakın · E25 · Örtü açılır; son söz (profil): 'horoz' dudaklar kıpırdar, 'unutma' baş yastığa döner
  plan('P077', (ctx, st) => {
    const t = st.t, tO = W('E25', 'örtüyü'), tAc = W('E25', 'açtı'), tK = W('E25', 'kriton'), tUn = W('E25', 'unutma');
    S3.cam(ctx, [1060, 600, 2.7], [1045, 605, 2.85], st);
    bg(ctx, t, { sun: .1, cool: 1, patch: 0 }); S3.bed(ctx); S3.pillow(ctx, 1013);
    const op = ramp(t, tO - .1, tAc + .5, E.io2), turn = ramp(t, tUn + .2, tUn + 1.3, E.io2);
    S3.lie(ctx, t, { cover: 1 - op, cold: 0, faceW: 1.3, tint: 'rgba(16,22,34,.36)',
      p: { neck: .1 - .12 * turn, head: .08 - .1 * turn, mouthOpen: talk(t, tK, Se('E25') - .1, .7), mouthFlat: false, blink: lerp(0, .55, turn) } });
    // (örtüyü indiren el çizilmez: yakın planda gövdeden kopuk el okunuyordu; örtü kendiliğinden göğse kayar)
  }, { mb: 4 });

  // P078 · orta · E26 · Kriton eğilir, sorar; cevap yok ('gelmedi': sessizlik)
  plan('P078', (ctx, st) => {
    const t = st.t, tO = W('E26', 'ödenecek'), tB = W('E26', 'başka'), tG = W('E26', 'gelmedi');
    S3.cam(ctx, [1000, 610, 1.6], [1010, 612, 1.66], st); // tur 2: ayaklar kadrajda (bacak çizgileri kenara akmasın)
    bg(ctx, t, { sun: .1, cool: 1, patch: 0 }); S3.bed(ctx); S3.pillow(ctx, 1013); S3.lamp(ctx, t, 1690, FL - 4, 1.3, .7);
    S3.lie(ctx, t, { cover: 0, cold: 0, tint: 'rgba(16,22,34,.38)', p: { neck: -.02, head: -.02, blink: .55 } });
    stool(ctx, 720, FL, 120, 160);
    const lean = ramp(t, tO - .3, tO + .5, E.io2), still = ramp(t, tG, tG + 1.2, E.io2);
    fig(ctx, S3.seated(732, FL - 172, 6.4, 1, LK_KRI, { torso: .1 + .32 * lean - .06 * still, neck: .15 + .1 * lean, head: .15 + .1 * lean, mouthOpen: talk(t, tO, tG - .4), mouthFlat: false },
      { seed: 17, fd: 25, ik: { hN: lerp2([800, FL - 150], [930, BY - 6], lean * (1 - .6 * still)), hF: [780, FL - 140] } }), 'rgba(16,22,34,.4)');
  }, { mb: 4 });

  // P079 · ayrıntı · E27 · Kriton'un eli gözleri kapar (Kriton'un yüzü kadraj dışında); 'kapadı' el iner
  plan('P079', (ctx, st) => {
    const t = st.t, tG = W('E27', 'gözlerini'), tAg = W('E27', 'ağzını'), tK = W('E27', 'kapadı');
    // baş noktası (dünya): uzanan figürün göz noktası
    const lo = { cover: 0, cold: 0, faceW: 1.5, tint: 'rgba(16,22,34,.38)' };
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.translate(1290, BY - 60); ctx.rotate(-PI / 2);
    const fj = S3.lieFig(lo), { J, M } = joints(ctx, fj); ctx.restore();
    const eyeL = add(J.neckT, rot([3.6, -7], J.headA)), eyeP = M.transformPoint(new DOMPoint(eyeL[0], eyeL[1])), eye = [eyeP.x, eyeP.y];
    S3.cam(ctx, [eye[0] + 20, eye[1] + 26, 4.4], [eye[0] + 14, eye[1] + 24, 4.6], st);
    bg(ctx, t, { sun: .05, cool: 1, patch: 0 }); S3.bed(ctx); S3.pillow(ctx, 1013);
    const close = ramp(t, tG + .05, tG + .5, E.io2);
    S3.lie(ctx, t, { ...lo, p: { neck: -.02, head: -.02, blink: lerp(.55, 1, close), mouthFlat: true } });
    // tur 2: Kriton'un eli başın tepesi yönünden (sol üst) ve küçük gelir; yalnız iki parmak ucu göz kapağına değer, avuç yüzden uzak,
    //   el hemen kalkar. Ağıza ve boyna hiçbir şey değmez (boğma okunmasın). 'kapadı'da kadrajda yalnız kapalı göz ve sessizlik.
    const from = [eye[0] - 330, eye[1] - 40], far = [eye[0] - 240, eye[1] - 30], touch = [eye[0] - 30, eye[1] - 7];
    const inn = ramp(t, tG - .75, tG + .1, E.io2), out = ramp(t, tG + .65, tG + 1.5, E.io2), k = inn * (1 - out);
    if (k > .001) S3.foreHand(ctx, from, lerp2(far, touch, k), 5.0, { hand: 'press', flip: -1, wr: .12, fill: SK.clay, sleeve: { col: LK_KRI.robeCol, to: .3 }, tint: 'rgba(16,22,34,.36)', lw: 1.6 });
  }, { mb: 4 });

  // P081 · geniş · E29 · Hücre kararır; öğrenciler kapıda; 'iyisi', 'bilgesi', 'adili'de üç ışık söner (pencere, kapı, kandil)
  plan('P081', (ctx, st) => {
    const t = st.t, tO = W('E29', 'öğrenci'), tI = W('E29', 'iyisi'), tB = W('E29', 'bilgesi'), tA2 = W('E29', 'adili');
    S3.cam(ctx, [1120, 570, .98], [1100, 568, .93], st);
    const w1 = 1 - ramp(t, tI, tI + .7, E.io2), w2 = 1 - ramp(t, tB, tB + .7, E.io2), w3 = 1 - ramp(t, tA2, tA2 + .9, E.io2);
    bg(ctx, t, { sun: .0, cool: 1, patch: 0, winA: w1, door: .9 });
    S3.bed(ctx); S3.pillow(ctx, 1013);
    S3.lie(ctx, t, { cover: 0, cold: 0, tint: 'rgba(10,14,24,.5)', p: { blink: 1, neck: -.02, head: -.02 } });
    // kapıda üç öğrenci (sırasız): biri 'öğrenci'de geri dönüp bakar
    const back = ramp(t, tO - .2, tO + .6, E.io2);
    // K4 (Fable hassasiyet [2]): yüz yüze gelen iki profil öpüşme okunuyordu → ilk ikisi yatağa (sola) bakar, üçüncü dönünce aynı yöne bakar; aralar açık
    fig(ctx, S3.standing(1660, 6.3, -1, S3.LK.stu(1), { neck: .3, head: .2 }, { seed: 72 }), 'rgba(8,10,16,.62)');
    fig(ctx, S3.standing(1850, 6.5, back > .5 ? -1 : 1, S3.LK.stu(3), { neck: .2 - .15 * back, head: .1 }, { seed: 73 }), 'rgba(8,10,16,.62)');
    fig(ctx, weep(ctx, S3.standing(1480, 6.1, -1, S3.LK.stu(0), { neck: .25, head: .2 }, { seed: 74 }), 1), 'rgba(8,10,16,.62)');
    S3.lamp(ctx, t, 1690, FL - 4, 1.3, w3 * .9);
    S3.dark(ctx, .1 + .25 * (1 - w2) + .22 * (1 - w3));
  }, { mb: 4 });
})();
