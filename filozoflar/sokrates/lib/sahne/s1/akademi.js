// AKADEMI seti, SAHİP-1: P022. Bu dosyayı yalnız bu sahip değiştirir.
// Ayrıca SAHİP-1'in ortak yardımcıları (window.S1): film.html'de s1 dosyalarının ilki bu dosya. Yalnız SAHİP-1 kullanır.
// Kurallar: lib/sahne/KILAVUZ.md. Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
'use strict';
(() => {
  const S1 = window.S1 = {};
  // kırmızı figür kadın: ten kil (motorun fem dalı sty.white'ı ten sayar)
  const STF = S1.STF = { ...STY.red, white: '#C9703F' };
  S1.cam = (ctx, x, y, z) => { baseT(ctx); camAt(ctx, x, y, z); };
  S1.ev = (id, k = 0, off = 0) => PE(id, k, off); // planlar.json eylemi

  // ---- kişiler ----
  const ROBE = ['#A85A33', '#9A4E2C', '#B0603A', '#8E4826'], HIM = ['#5E2C18', '#6E331B', '#4A2414', '#7A3A22'];
  S1.ROBE = ROBE; S1.HIM = HIM;
  S1.man = (i, o = {}) => ({ rf: true, beard: ['long', 'short', 'full', 'pointed', 'short', 'long', 'full'][i % 7], old: i % 3 === 0, hairCol: i % 3 === 0 ? '#4A3A32' : undefined,
    hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: i % 4 !== 3, robeCol: ROBE[i % 4], himCol: HIM[(i * 3 + 1) % 4], noHemBand: true, ...o });
  S1.youth = (i, o = {}) => ({ rf: true, hair: 'nape', hairPts: i % 2 ? HAIR_EF : HAIR_RF_N, efeb: i % 2 === 1, noCurls: true, garment: 'robe', robeCol: ROBE[(i + 1) % 4],
    himation: i % 2 === 0, himCol: HIM[i % 4], noHemBand: true, ...o });
  // Platon (tur 2, yönetmen): kalabalıkta seçilsin diye tek açık renkli himation (soluk krem); SAHİP-1'in bütün Platon planlarında aynı
  S1.PLA = { ...LK_PLA, himCol: '#D6C3A0' };
  // yüzünü ışığa döndüren figür için yumuşak ön ışık (shadedFigure light)
  S1.faceLight = (x, y, r, a) => ({ x, y, r, c: 'rgba(255,214,160,A)', a });
  S1.woman = (i, o = {}) => ({ fem: true, rf: true, garment: 'robe', robeCol: ['#8E4826', '#A85A33'][i % 2], himation: true, himCol: '#5E2C18', noHemBand: true, ...o });
  // figür tanımı (ayak tabanı zemine: y = zemin − 48·s)
  S1.F = (x, gy, s, dir, lk, p = {}, o = {}) => ({ x, y: gy - 48 * s, s, dir, sty: lk.fem ? STF : STY.red, lk, seed: o.seed ?? 7, idle: o.idle ?? .6,
    p: { handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, shN: .06, elN: .22, shF: -.08, elF: .25, mouthFlat: true, ...p }, ...o });
  // oturan figür: zemin fy; leğen zeminden 27,8·s yukarıda, uyluk yatay, baldır dik; kucakta himation (çıplak uyluk okunmasın)
  S1.seat = (x, fy, s, dir, lk, p = {}, o = {}) => {
    const f = S1.F(x, fy + 48 * s - 27.8 * s, s, dir, lk, { hipN: 1.45, knN: 1.42, hipF: 1.32, knF: 1.3, ...p }, o);
    if (!o.noDrape && !lk.fem) f.extra = o.extra || drape(lk.himCol || '#5E2C18');
    return f;
  };
  S1.seatH = s => 23.8 * s; // oturağın zeminden yüksekliği
  S1.fig = (ctx, f, tint) => tint ? shadedFigure(ctx, f, { tint }) : figure(ctx, f);
  // yakın plan kolu (merkez notu 2): motorun parçalı kolunun üstüne omuz-dirsek-bilek TEK konturlu kol ve el çizer (eklem yuvarlağı, dikiş yok).
  // f: figure() tanımı (aynı kare, aynı poz); o: {far: uzak kolu da, tint, col}
  S1.arm = (ctx, f, o = {}) => {
    const { J, M } = joints(ctx, f); if (!J) return;
    const T = ctx.getTransform(), lx = layer('arm1'), q = Math.hypot(M.a, M.b) / RS, LWK = q > 8.2 ? Math.sqrt(8.2 / q) : 1;
    lx.setTransform(M);
    const p = f.p || {}, col = o.col || (f.sty && f.sty.fill) || SK.clay, ink = SK.ink;
    const one = (A, near) => {
      const sh = J.shoulder, el = A.elb, wr = A.wr, k = 1.07, hs = p['hand' + (near ? 'N' : 'F')] || 'open';
      const shapes = [ // [konum, açı, yol]: motorla aynı uzuv profilleri, %7 geniş (alttaki parçalı kolu örter)
        [sh, -A.upA, c => spline(c, limbPts(PROF.up, BL.up, k))],
        [el, -A.foA, c => spline(c, limbPts(PROF.fo, BL.fo, k))],
        [el, 0, c => c.arc(0, 0, 2.62 * k, 0, TAU)],
        [sh, 0, c => c.arc(0, .3, 3.9 * k, 0, TAU)],
        [wr, -A.haA, c => { c.scale(k, k); spline(c, HAND[hs] || HAND.open); }],
        [wr, -A.haA, c => { c.scale(k, k); c.rect(-1.75, -1.4, 3.5, 2.2); }],
      ];
      if (hs === 'open' || hs === 'flat' || hs === 'press') shapes.push([wr, -A.haA, c => { c.scale(k, k); spline(c, THUMB); }]);
      const at = (pos, ang, fn) => { lx.save(); lx.translate(pos[0], pos[1]); lx.rotate(ang); fn(); lx.restore(); };
      // birleşik kontur: önce hepsinin kalın mürekkep çizgisi, sonra hepsinin dolgusu (iç dikişler dolguyla örtülür)
      for (const [pos, ang, fn] of shapes) at(pos, ang, () => { lx.beginPath(); fn(lx); lx.lineWidth = 1.0 * LWK / k; lx.strokeStyle = ink; lx.lineJoin = 'round'; lx.stroke(); });
      for (const [pos, ang, fn] of shapes) at(pos, ang, () => { lx.beginPath(); fn(lx); lx.fillStyle = col; lx.fill(); });
      // parmak ve dirsek kazımaları (kısa, tek)
      at(wr, -A.haA, () => { lx.scale(k, k); lx.strokeStyle = ink; lx.lineWidth = .26 * LWK; lx.beginPath();
        if (hs === 'fist') { lx.moveTo(1.6, 2.4); lx.lineTo(-.6, 2.6); lx.moveTo(1.8, 3.6); lx.lineTo(-.4, 3.8); }
        else if (hs === 'open' || hs === 'flat') { lx.moveTo(1.4, 3.2); lx.lineTo(.2, 6.4); lx.moveTo(.2, 3.0); lx.lineTo(-.7, 6.2); }
        lx.stroke(); });
      at(el, -A.foA, () => { lx.beginPath(); lx.moveTo(-2.2, -.6); lx.quadraticCurveTo(-.2, 1.4, 1.6, .2); lx.lineWidth = .3 * LWK; lx.strokeStyle = ink; lx.stroke(); });
      // kolluk (giysinin kolu): omuzdan üst kolun üçte birine
      if (o.sleeve !== false) { const sl = o.sleeve || (f.lk && (f.lk.himCol || f.lk.robeCol)) || SK.clayD;
        at(sh, -A.upA, () => { const pr = PROF.up.filter(q => q[0] <= .36).concat([[.36, 3.5, 3.4]]), kk = 1.16;
          const sp = pr.map(([u, a]) => [a * kk, u * BL.up]).concat(pr.slice().reverse().map(([u, , b2]) => [-b2 * kk, u * BL.up]));
          lx.beginPath(); lx.arc(0, .3, 4.4, PI, TAU); poly(lx, sp); lx.fillStyle = sl; lx.fill();
          lx.beginPath(); lx.moveTo(3.5 * kk, .36 * BL.up); lx.lineTo(-3.4 * kk, .36 * BL.up); lx.lineWidth = .5 * LWK; lx.strokeStyle = ink; lx.stroke(); }); }
    };
    if (o.far) one(J.AF, false);
    one(J.AN, true);
    if (o.tint) { lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-atop'; lx.fillStyle = o.tint; lx.fillRect(0, 0, CW, CH); lx.globalCompositeOperation = 'source-over'; }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.arm1, 0, 0); ctx.restore();
  };

  // ---- kalabalık: figür önbelleği (kalabalıkta her kişi bir kez çizilir, sonra basılır) ----
  const SPR = {};
  S1.spr = (key, f, q) => {
    const k = key + '@' + q.toFixed(2); if (SPR[k]) return SPR[k];
    const s = f.s, w = Math.ceil(100 * s * q), h = Math.ceil(120 * s * q), cv = makeCanvas(w, h), c = cv.getContext('2d');
    const ox = 50 * s, oy = 60 * s;
    c.setTransform(q, 0, 0, q, 0, 0);
    figure(c, { ...f, x: ox, y: oy - (f.gyOff || 0), still: true });
    if (f.tint) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-atop'; c.fillStyle = f.tint; c.fillRect(0, 0, w, h); }
    return (SPR[k] = { cv, ox, oy, q });
  };
  // (x, y): figürün leğen noktası (F/seat'in verdiği y)
  S1.stamp = (ctx, sp, x, y, a = 1) => { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(sp.cv, x - sp.ox, y - sp.oy, sp.cv.width / sp.q, sp.cv.height / sp.q); ctx.restore(); };
  S1.q = z => RS * (z <= 1.3 ? 1.3 : z <= 2 ? 2 : 3); // önbellek basamaklı (her yakınlaşmada yeniden çizilmesin)

  // ---- yürüme (araclar/hareket ile aynı adım mantığı: lib/vazo/walk.js; ayak kaymaz: x = x0 + yön·d) ----
  S1.walk = (ctx, x0, gy, s, dir, d, lk, o = {}) => {
    const go = c => walkScene(c, null, x0 + dir * d, s, FIG_T, dir, { noCam: true, ground: groundOf(() => gy), dist: d, sty: lk.fem ? STF : STY.red, lk, ...o,
      p: { mouthFlat: true, ankN: 0, ...(o.p || {}) } });
    if (!o.tint && !o.light) return go(ctx);
    const lx = layer('walk'); lx.setTransform(ctx.getTransform()); const J = go(lx);
    lx.globalCompositeOperation = 'source-atop';
    lx.setTransform(1, 0, 0, 1, 0, 0); if (o.tint) { lx.fillStyle = o.tint; lx.fillRect(0, 0, CW, CH); }
    if (o.light && o.light.a > 0) { const L = o.light; lx.setTransform(ctx.getTransform()); const g = lx.createRadialGradient(L.x, L.y, 0, L.x, L.y, L.r); g.addColorStop(0, L.c.replace('A', L.a.toFixed(3))); g.addColorStop(1, L.c.replace('A', '0')); lx.fillStyle = g; lx.fillRect(-4000, -4000, 12000, 12000); }
    lx.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.walk, 0, 0); ctx.restore();
    return J;
  };

  // ---- mekân ----
  S1.night = (ctx, o = {}) => nightGlaze(ctx, o);
  S1.floor = (ctx, y, o = {}) => { ctx.fillStyle = o.fill || '#140B07'; ctx.fillRect(-3000, y, 9000, 3000); ctx.strokeStyle = o.line || SK.clay; ctx.lineWidth = o.w || 4; ctx.beginPath(); ctx.moveTo(-3000, y); ctx.lineTo(6000, y); ctx.stroke(); };
  // stoa: sütun dizisi + arşitrav (kil, kazıma derz); tint ile arka planda söner
  S1.stoa = (ctx, x0, x1, yT, yB, n, o = {}) => {
    const col = o.col || SK.clayD, inc = o.inc || SK.ink, w = o.w || 46;
    ctx.save(); ctx.globalAlpha *= o.a ?? 1;
    ctx.fillStyle = o.back || '#1A0E09'; ctx.fillRect(x0, yT, x1 - x0, yB - yT);
    for (let i = 0; i < n; i++) column(ctx, lerp(x0 + w, x1 - w, i / (n - 1)), yT + 40, yB, w, col, inc);
    ctx.fillStyle = col; ctx.fillRect(x0 - 20, yT, x1 - x0 + 40, 40); ctx.fillRect(x0 - 30, yT - 26, x1 - x0 + 60, 22);
    ctx.strokeStyle = inc; ctx.lineWidth = 2; ctx.strokeRect(x0 - 20, yT, x1 - x0 + 40, 40);
    for (let gx = x0; gx < x1; gx += 30) { ctx.beginPath(); ctx.moveTo(gx, yT + 6); ctx.lineTo(gx, yT + 34); ctx.moveTo(gx + 5, yT + 6); ctx.lineTo(gx + 5, yT + 34); ctx.stroke(); }
    ctx.fillStyle = col; ctx.fillRect(x0 - 30, yB, x1 - x0 + 60, 14);
    ctx.restore();
  };
  // tezgâh: iki sehpa ayağı, üstte sepet ve küçük amforalar
  S1.stall = (ctx, x, y, s = 1, seed = 1) => {
    const r = rng(seed); ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = SK.clayD; ctx.fillRect(-90, -78, 12, 78); ctx.fillRect(78, -78, 12, 78);
    ctx.fillStyle = SK.clay; ctx.fillRect(-110, -92, 220, 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(-110, -92, 220, 16);
    for (let k = 0; k < 3; k++) { const ax = -70 + k * 62 + r() * 10; amphora(ctx, ax, -92, .32 + r() * .08, SK.clay, SK.ink); }
    ctx.fillStyle = '#8E4826'; ctx.beginPath(); ctx.ellipse(60, -100, 30, 12, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = SK.clayL; for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.arc(44 + k * 8, -110 - (k % 2) * 6, 6, 0, TAU); ctx.fill(); }
    ctx.restore();
  };
  // ışık şeridi (gökten, eğik; başın çevresinde değil, figürün yanına düşer)
  S1.shaft = (ctx, x0, y0, x1, y1, w0, w1, a, col = '255,214,150') => {
    if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const g = ctx.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, `rgba(${col},${(a * .05).toFixed(3)})`); g.addColorStop(1, `rgba(${col},${(a * .28).toFixed(3)})`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x0 - w0, y0); ctx.lineTo(x0 + w0, y0); ctx.lineTo(x1 + w1, y1); ctx.lineTo(x1 - w1, y1); ctx.closePath(); ctx.fill(); ctx.restore();
  };
  // mangal (bronz kap, üç ayak) ve içinde küçük alev (k 0..1)
  S1.brazier = (ctx, x, y, s, t, k) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-30, -60); ctx.lineTo(-40, 0); ctx.moveTo(30, -60); ctx.lineTo(40, 0); ctx.moveTo(0, -60); ctx.lineTo(0, 0); ctx.stroke();
    if (k > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 0, -90, 160 * (.5 + k), `rgba(255,160,70,${(.32 * k).toFixed(3)})`); ctx.restore(); flame(ctx, 0, -68, .9, t, { k: .35 + .65 * k, halo: false }); }
    ctx.fillStyle = SK.clay; ctx.beginPath(); ctx.moveTo(-52, -76); ctx.quadraticCurveTo(0, -40, 52, -76); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.stroke();
    ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.ellipse(0, -76, 52, 7, 0, 0, TAU); ctx.fill();
    ctx.restore();
  };
  // rulo (kapalı, sarılı): (x, y) merkez, L boy, a açı
  S1.roll = (ctx, x, y, L, a, s = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s);
    ctx.fillStyle = SK.clayL; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(-L / 2, -9, L, 18, 8); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(L / 2, 0, 5, 9, 0, 0, TAU); ctx.fillStyle = SK.clay; ctx.fill(); ctx.stroke(); ctx.restore();
  };
  // basamaklı oturma yeri (taş ya da tahta sıra): yatay şeritler
  S1.terraces = (ctx, x0, x1, ys, o = {}) => {
    ys.forEach((y, i) => { ctx.fillStyle = i % 2 ? (o.c1 || '#2A150C') : (o.c0 || '#30180E'); ctx.fillRect(x0, y, x1 - x0, (ys[i + 1] ?? y + (o.last || 60)) - y);
      ctx.strokeStyle = o.line || 'rgba(201,112,63,.55)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke(); });
  };
  // kalabalık yerleşimi: satırlar boyunca düzensiz (boşluklu, farklı ölçek ve yön) oturan figür noktaları
  S1.crowdSeats = (seed, rows, o = {}) => {
    const r = rng(seed), out = [];
    rows.forEach(([y, x0, x1, s, gap], ri) => {
      let x = x0 + r() * gap * .6;
      while (x < x1) { if (r() > (o.skip ?? .14)) out.push({ x: x + (r() - .5) * gap * .3, y: y + (r() - .5) * 6 * s, s: s * (.9 + r() * .2), v: Math.floor(r() * 14), pose: Math.floor(r() * 4), dir: o.dirFn ? o.dirFn(x, r) : (r() < .5 ? 1 : -1), row: ri, ph: r() * 10 });
        x += gap * (.75 + r() * .6); }
    });
    return out;
  };
  // oturan kalabalık kişisi (önbellekli): v çeşit, pose kol duruşu, dir yön
  S1.crowdFig = (c, fy, q, tint, look = 0) => {
    const lk = c.v % 5 === 4 ? S1.youth(c.v) : S1.man(c.v);
    const P = [{ shN: .1, elN: .3 }, { shN: .4, elN: .35 }, { shN: .15, elN: 1.15, handN: 'flat' }, { shN: .25, elN: .85 }][c.pose]; // kol aşağıda / dizde / kucakta (öne uzanan kol yok: dua okunmasın; çenedeki el küçük boyda yumruk okunuyordu, kaldırıldı)
    const p = { shF: .15, elF: .7, head: look * .25 + (c.v % 3 - 1) * .06, neck: (c.v % 2) * .05, ...P };
    const sQ = Math.round(c.s * 10) / 10; // ölçek basamaklı: önbellekte az çeşit
    const f = S1.seat(0, 0, sQ, c.dir * (look < 0 ? -1 : 1), lk, p, { seed: c.v });
    f.tint = tint;
    return { sp: S1.spr(`cr${c.v}_${c.pose}_${f.dir}_${sQ}_${tint || ''}_${look}`, f, q), dy: fy - 27.8 * sQ };
  };

  // P022 · geniş · C04@Aristophanes · Tiyatro sahnesi (kırmızı figür): sepette havada asılı, maskeli bir 'Sokrates'; seyirciler güler
  //   C04@havada: sepet sallanır · C04@saçma: seyirciler el çırpar
  //   Hassasiyet: maske karikatür sınırında (ölçülü), ip kıvrımlı ve kadrajın üstünden iner (vinç ve darağacı okunmasın)
  plan('P022', (ctx, st) => {
    const t = st.t, tH = S1.ev('P022', 0), tS = S1.ev('P022', 1), tY = Wd('C04', 'yürüdüğünü'), tK = Wd('C04', 'konuşan');
    S1.cam(ctx, lerp(980, 1000, E.sine(st.p)), lerp(560, 540, E.sine(st.p)), lerp(1.0, 1.06, E.sine(st.p)));
    S1.night(ctx, { x: 980, y: 380, r: 1100, cool: 'rgba(48,62,90,.36)' });
    // skene: alçak sahne binası (kil), üç kapı; önünde orkestra zemini
    ctx.fillStyle = '#3A1D10'; ctx.fillRect(360, 250, 1200, 470);
    ctx.fillStyle = SK.clayD; ctx.fillRect(340, 226, 1240, 28); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(340, 226, 1240, 28);
    for (const dx of [520, 960, 1400]) { ctx.fillStyle = '#120A07'; ctx.fillRect(dx - 55, 470, 110, 250); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.strokeRect(dx - 55, 470, 110, 250); }
    for (let k = 0; k < 9; k++) { ctx.strokeStyle = 'rgba(201,112,63,.18)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(360, 300 + k * 46); ctx.lineTo(1560, 300 + k * 46); ctx.stroke(); }
    meander(ctx, 360, 1560, 254, 30, SK.clay, '#120A07');
    S1.floor(ctx, 720, { fill: '#1C0F09' });
    // sepet: kadrajın üstünden inen kıvrımlı ip; 'havada'da sallanmaya başlar, 'saçma'da daha çok
    const sw = (.05 + .1 * ramp(t, tH - .2, tH + .6, E.io2) + .05 * ramp(t, tS, tS + .5)) * Math.sin((t - st.at) * 2.1), piv = [960, -40], L = 560;
    const bx = piv[0] + Math.sin(sw) * L, by = piv[1] + Math.cos(sw) * L;
    ctx.save(); ctx.strokeStyle = '#7A3A22'; ctx.lineWidth = 4; ctx.lineCap = 'round';
    for (const ox of [-46, 46]) { ctx.beginPath(); const a = [piv[0] + ox * .15, piv[1]], b = [bx + ox * Math.cos(sw), by - 80 + ox * Math.sin(sw) * -1];
      ctx.moveTo(...a); for (let k = 1; k <= 12; k++) { const u = k / 12, q = lerp2(a, b, u); ctx.lineTo(q[0] + Math.sin(u * 14 + t * 2 + ox) * 4, q[1]); } ctx.stroke(); }
    ctx.restore();
    // maskeli 'Sokrates' sepette: yukarıya (göğe) bakar, el açık (güneşe bakan 'bilge' alayı)
    ctx.save(); ctx.translate(bx, by); ctx.rotate(-sw * .8);
    const look = .25 + .12 * Math.sin((t - st.at) * 1.3) + .15 * ramp(t, tY, tY + .6);
    const gest = Math.sin((t - st.at) * 2.4);
    const fM = { x: -48, y: -30, s: 4.4, dir: 1, sty: STY.red, lk: { ...LK_SOK, robeCol: '#9A4E2C' }, seed: 31, idle: 1.2,
      p: { torso: -.05, neck: -.2 * look, head: -.3 * look, shN: .75 + .15 * gest, elN: .7, handN: 'open', shF: .3, elF: 1.3, handF: 'flat', mouthOpen: .5 + .4 * Math.max(0, Math.sin((t - tK) * 9)) * ramp(t, tK, tK + .2), hipN: 1.25, knN: 2.1, hipF: 1.15, knF: 2.0 },
      extra: (G, J) => G.at(J.neckT, J.headA, () => { // komedi maskesi: iri açık ağız, iri göz deliği, basık burun (yüzün önünde, ölçülü)
        G.part(c => spline(c, [[2.2, -12.6], [6.0, -11.4], [8.0, -8.6], [8.6, -5.6], [9.2, -3.6], [8.2, -1.4], [7.6, 1.6], [5.4, 3.6], [2.4, 3.4], [1.6, -2], [1.4, -8]]), { fill: '#D88A55', outline: SK.ink, olW: .35 });
        G.paint(c => c.ellipse(5.4, -7.2, 1.15, .9, 0, 0, TAU), SK.ink);
        G.paint(c => { c.moveTo(7.8, -1.4); c.quadraticCurveTo(5.2, .2, 4.6, -1.8); c.quadraticCurveTo(6.2, -3.0, 7.8, -1.4); }, SK.ink);
        G.paint(c => { c.moveTo(3.8, -9.2); c.quadraticCurveTo(5.6, -10.6, 7.2, -9.0); }, SK.ink, .4, false);
      }) };
    figure(ctx, fM);
    // sepet: hasır örgü (kil şeritler), ağzı figürün belinde
    ctx.fillStyle = '#7A3A22'; ctx.beginPath(); ctx.moveTo(-96, -86); ctx.lineTo(110, -86); ctx.quadraticCurveTo(108, 104, 6, 116); ctx.quadraticCurveTo(-96, 104, -96, -86); ctx.fill();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.stroke();
    ctx.save(); ctx.clip(); ctx.strokeStyle = 'rgba(201,112,63,.65)'; ctx.lineWidth = 2.2;
    for (let k = 0; k < 10; k++) { ctx.beginPath(); ctx.moveTo(-110, -70 + k * 16); ctx.quadraticCurveTo(0, -60 + k * 16, 120, -70 + k * 16); ctx.stroke(); }
    for (let k = -6; k <= 7; k++) { ctx.beginPath(); ctx.moveTo(k * 15, -86); ctx.lineTo(k * 12, 116); ctx.stroke(); }
    ctx.restore();
    ctx.fillStyle = SK.clay; ctx.fillRect(-102, -94, 218, 12); ctx.strokeRect(-102, -94, 218, 12);
    ctx.restore();
    // seyirciler (önde, taş sıralarda oturur, dağınık): gülerler, başlar birbirine döner; 'saçma'da el çırpar (eller göğüs hizasında, kollar bükük; yukarı uzanan el yok)
    // tur 2: iki avuç göğüs önünde birleşik poz YOK (durağan karede dua okunuyordu). Gülme ve alkış başka pozlarla:
    //   başını geriye atıp eli dizinde gülen, yanındakine dönen (aralık geniş), tek eli havada bükük sallanan, elini dizine vuran, eli karnında öne gülen
    const clap = ramp(t, tS - .1, tS + .3, E.io2), laugh = .3 + .7 * ramp(t, tH, tH + .4), lt = t - st.at;
    const slap = k => clap * Math.max(0, Math.sin(lt * 9 + k * 1.3)); // 'saçma'da dize vurma / el sallama ritmi
    const SEAT = [
      [110, 1, 0, k => ({ torso: -.12 - .1 * laugh, neck: -.25 * laugh, head: -.35 * laugh, shN: .45, elN: .3, shF: .4, elF: .35 })],                  // başı geride, eller dizde
      [420, -1, 1, k => ({ torso: .05, neck: .05, head: .05 + .04 * Math.sin(lt * 7), shN: .35 + .15 * slap(k), elN: .5 - .2 * slap(k), shF: .2, elF: .4 })], // yanındakine (sola) dönmüş
      [700, 1, 4, k => ({ torso: -.05, neck: -.1, head: -.1, shN: 1.3 + .12 * Math.sin(lt * 8) * clap, elN: .6, handN: 'point', shF: .3, elF: .4 })],    // tek el havada, dirsek bükük: sepetteki adamı gösterip güler (açık avuç yüz yanında 'yemin/selam' okunuyordu)
      [1230, -1, 2, k => ({ torso: .15 + .06 * Math.sin(lt * 10) * laugh, neck: .1, head: .05, shN: .1, elN: 1.7, handN: 'flat', shF: .35, elF: .4 })],  // eli karnında, öne güler
      [1510, -1, 3, k => ({ torso: -.04, neck: -.05, head: -.08, shN: .3 + .3 * slap(k), elN: .55 - .35 * slap(k), shF: .4, elF: .3 })],               // dizine vurur
      [1800, 1, 5, k => ({ torso: -.1 - .08 * laugh, neck: -.2 * laugh, head: -.3 * laugh, shN: .4, elN: .35, shF: .35, elF: .3 })],                   // başı geride (yanındakine sırtı dönük)
    ];
    ctx.fillStyle = '#2A150C'; ctx.fillRect(-200, 905, 2400, 300); ctx.strokeStyle = 'rgba(201,112,63,.6)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-200, 905); ctx.lineTo(2400, 905); ctx.stroke();
    SEAT.forEach(([x, dir, i, pose], k) => {
      const lk = i % 3 === 2 ? S1.youth(i) : S1.man(i + 2), s = 4.9 + (k % 2) * .35;
      const f = S1.seat(x, 905 + S1.seatH(s), s, dir, lk, { handN: 'flat', handF: 'flat', smile: 1.4 * laugh, mouthFlat: false, mouthOpen: .3 * laugh, ...pose(k) }, { seed: 40 + k, idle: .8 });
      S1.fig(ctx, f, 'rgba(10,12,20,.42)');
    });
    // ön sıra taşının kenarı (bacaklar sıranın arkasında)
    ctx.fillStyle = '#1C0F09'; ctx.fillRect(-200, 1010, 2400, 200); ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-200, 1010); ctx.lineTo(2400, 1010); ctx.stroke();
  }, { over: () => {} });
})();
