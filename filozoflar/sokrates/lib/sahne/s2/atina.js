// ATINA seti, SAHİP-2: P034, P035, P044, P053, P054. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Kırmızı figür, soğuk lacivert alacakaranlık; kutsal gemi (kıçında yaprak çelengi), Pire limanı, kaçış yolu, gece hapishane.
'use strict';
(() => {
  const w = (id, s, n = 0, e = false) => Wd(id, s, n, e);
  const r = (t, a, b, e = E.io2) => ramp(t, a, b, e);
  // ── kutsal gemi (kırmızı figür): kil gövde, siyah kontur, pruvada göz, kıçta kıvrık aphlaston ve ondan sarkan yaprak çelengi (halka değil, sarkık dizi)
  //    sail: 0 sarılı/boş, 1 rüzgârla dolu; back: ters rüzgâr (yelken geriye şişer, kıpırdar); oar: kürek fazı
  function holyShip(ctx, x, y, s, t, o = {}) {
    const sail = o.sail ?? 1, back = o.back || 0, ink = SK.ink, clay = SK.clay;
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const bob = Math.sin(t * 1.4) * 2.2, rl = Math.sin(t * 1.1) * .015; ctx.translate(0, bob); ctx.rotate(rl);
    ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    // kürekler (gövdenin arkasında)
    ctx.strokeStyle = ink; ctx.lineWidth = 3;
    for (let i = 0; i < 11; i++) { const ox = -96 + i * 19, a = Math.sin((o.oar ?? t * 2.6) + i * .12) * .28; ctx.beginPath(); ctx.moveTo(ox, -6); ctx.lineTo(ox - 16 + Math.sin(a) * 26, 34); ctx.stroke(); }
    // gövde
    ctx.fillStyle = clay; ctx.strokeStyle = ink; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(-132, -26); ctx.quadraticCurveTo(-150, -64, -128, -92); ctx.quadraticCurveTo(-112, -104, -104, -88); ctx.quadraticCurveTo(-118, -76, -116, -58);
    ctx.quadraticCurveTo(-112, -34, -96, -28); ctx.lineTo(112, -28); ctx.quadraticCurveTo(132, -30, 146, -50); ctx.lineTo(154, -46); ctx.quadraticCurveTo(150, -10, 124, 4); ctx.lineTo(-108, 4); ctx.quadraticCurveTo(-128, -4, -132, -26); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-104, -14); ctx.lineTo(118, -14); ctx.stroke();
    ctx.fillStyle = ink; for (let i = 0; i < 11; i++) ctx.fillRect(-98 + i * 19, -24, 7, 6);
    // pruva gözü
    ctx.fillStyle = '#E8C9A0'; ctx.beginPath(); ctx.ellipse(124, -16, 8, 4.5, 0, 0, TAU); ctx.fill(); ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(125, -16, 2.6, 0, TAU); ctx.fill();
    // kıç çelengi: aphlastondan sarkan yaprak dizisi (iki salkım), rüzgârla sallanır
    const sw = Math.sin(t * 2.1) * 3;
    for (const [a0, a1, n] of [[[-112, -86], [-84, -40], 7], [[-120, -70], [-104, -30], 5]]) {
      ctx.strokeStyle = ink; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(...a0); ctx.quadraticCurveTo((a0[0] + a1[0]) / 2 + sw, (a0[1] + a1[1]) / 2 + 14, a1[0] + sw, a1[1]); ctx.stroke();
      for (let k = 0; k < n; k++) { const u = (k + .5) / n, px = lerp(a0[0], a1[0], u) + sw * u + Math.sin(u * PI) * 6, py = lerp(a0[1], a1[1], u) + Math.sin(u * PI) * 14; ctx.save(); ctx.translate(px, py); ctx.rotate(.6 + (k % 2) * 1.6); ctx.beginPath(); ctx.ellipse(4, 0, 5, 2, 0, 0, TAU); ctx.fillStyle = '#7E8A4A'; ctx.fill(); ctx.lineWidth = .9; ctx.strokeStyle = ink; ctx.stroke(); ctx.restore(); }
    }
    // direk, seren
    ctx.fillStyle = ink; ctx.fillRect(-3, -196, 6, 170);
    ctx.save(); ctx.translate(0, -190); ctx.rotate(.04 * back * Math.sin(t * 5)); ctx.fillRect(-84, -3, 168, 6); ctx.restore();
    // yelken: dolu (öne şişer) ↔ boş (sarkık, kırışık); ters rüzgârda geriye şişer ve kıpırdar
    const full = sail * (1 - back), bk = back * (1 + .25 * Math.sin(t * 7.3) + .15 * Math.sin(t * 11.1));
    const H_ = lerp(40, 112, sail), bul = 26 * full - 20 * bk, top = -187, bot = top + H_;
    ctx.fillStyle = '#E9DCC0'; ctx.strokeStyle = ink; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(-80, top); ctx.lineTo(80, top); ctx.quadraticCurveTo(84 + bul, (top + bot) / 2, 74 + bul * .4, bot); ctx.quadraticCurveTo(0, bot + 10 * full - 6 * (1 - sail), -74 + bul * .4, bot); ctx.quadraticCurveTo(-84 + bul, (top + bot) / 2, -80, top); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 1.2; for (let k = -3; k <= 3; k++) { const xx = k * 22; ctx.beginPath(); ctx.moveTo(xx, top); ctx.quadraticCurveTo(xx + bul * .6 + (1 - sail) * Math.sin(k * 2.1) * 6, (top + bot) / 2, xx + bul * .35, bot + 4 * full); ctx.stroke(); }
    // halatlar
    ctx.beginPath(); ctx.moveTo(-74, bot); ctx.lineTo(-124, -36); ctx.moveTo(74, bot); ctx.lineTo(128, -36); ctx.moveTo(0, -196); ctx.lineTo(150, -48); ctx.moveTo(0, -196); ctx.lineTo(-124, -90); ctx.stroke();
    ctx.restore();
  }
  // vazo dalgaları: koşan spiral (dalga frizi) — y: dalga tabanı, h: yükseklik, ph: kayma
  function waveFrieze(ctx, x0, x1, y, h, ph, col = SK.clay) {
    ctx.save(); ctx.fillStyle = '#0B0807'; ctx.strokeStyle = col; ctx.lineWidth = 3.2;
    const step = h * 1.6; ctx.beginPath(); ctx.moveTo(x0, y);
    for (let x = x0 - ((ph % step) + step) % step; x < x1 + step; x += step) {
      ctx.lineTo(x, y); ctx.bezierCurveTo(x + step * .2, y - h * .3, x + step * .25, y - h, x + step * .6, y - h); ctx.bezierCurveTo(x + step * .95, y - h, x + step * .95, y - h * .35, x + step * .7, y - h * .35);
      ctx.bezierCurveTo(x + step * .55, y - h * .35, x + step * .55, y - h * .6, x + step * .68, y - h * .6); ctx.bezierCurveTo(x + step * .8, y - h * .5, x + step * .9, y - h * .1, x + step, y);
    }
    ctx.lineTo(x1 + step, y + 400); ctx.lineTo(x0 - step, y + 400); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
  }
  function sky(ctx, o = {}) { nightGlaze(ctx, { x: o.x ?? 1300, y: o.y ?? 260, r: 1300, cool: o.cool || 'rgba(46,62,90,.42)' }); }

  // P034 · geniş · D01 · Pire limanı: kıçı çelenkli kutsal gemi açılır; D01@sefer: yelken dolar
  //   ara: D01@Delos kürekler işler, gemi mendireğin ağzından açığa çıkar
  plan('P034', (ctx, st) => {
    const t = st.t, tD = w('D01', 'delos'), tS = w('D01', 'sefer');
    S2.cam(ctx, st, [900, 560, .96], [1020, 560, 1.02]);
    sky(ctx, { x: 1500, y: 300, cool: 'rgba(70,74,96,.42)' });
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1560, 520, 520, 'rgba(170,96,52,.16)'); ctx.restore();
    // uzak kıyı: Mounikhia tepesi ve şehir damları
    crag(ctx, [[-300, 600], [100, 520], [420, 470], [640, 520], [900, 600]], { fill: '#3A1C10', seed: 5, wob: 6, strata: 2 });
    ctx.fillStyle = '#1F120C'; for (let i = 0; i < 9; i++) ctx.fillRect(60 + i * 70, 560 - (i % 3) * 14, 52, 50 + (i % 3) * 14);
    // deniz
    ctx.fillStyle = '#0A0807'; ctx.fillRect(-400, 600, 2800, 700);
    waterBody(ctx, c => c.rect(-400, 600, 2800, 700), 600, t, { a: .26, seed: 8, n: 46, depth: 420 });
    ctx.strokeStyle = 'rgba(232,160,104,.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 600); ctx.lineTo(2400, 600); ctx.stroke();
    // mendirek (sol) ve ağzında küçük kule
    crag(ctx, [[-300, 720], [300, 690], [560, 700], [600, 760], [-300, 780]], { fill: '#5A2C16', seed: 9, wob: 4, strata: 2, flat: [0, 1, 2] });
    ctx.fillStyle = SK.clayD; ctx.fillRect(520, 616, 46, 84); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(520, 616, 46, 84);
    // gemi: mendireğin ağzından açığa (sağa) kayar
    const go = r(t, tD - .6, st.end + .5, E.lin), sx = lerp(720, 1200, go);
    holyShip(ctx, sx, 690, 1.55, t, { sail: r(t, tS - .2, tS + 1.0, E.out3), oar: t * (1.2 + 1.6 * r(t, tD - .4, tD + .5)) });
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = 'rgba(232,160,104,.25)'; ctx.lineWidth = 2;
    for (let k = 0; k < 5; k++) { const xx = sx - 220 - k * 70 - (t * 40) % 70; ctx.beginPath(); ctx.moveTo(xx, 700 + k * 6); ctx.lineTo(xx - 60, 702 + k * 6); ctx.stroke(); } ctx.restore();
  });
  // P035 · ayrıntı · D02 · Ufukta gemi; rüzgâr ters, dalgalar; D02@ters: yelken boşalır (geriye şişer, kıpırdar)
  //   ara: D02@kimse dalgalar kabarır
  plan('P035', (ctx, st) => {
    const t = st.t, tK = w('D02', 'kimse'), tT = w('D02', 'ters');
    S2.cam(ctx, st, [960, 470, 1.9], [960, 480, 2.05]);
    sky(ctx, { x: 960, y: 260, cool: 'rgba(60,70,96,.46)' });
    ctx.fillStyle = '#0A0807'; ctx.fillRect(-400, 560, 2800, 700);
    ctx.strokeStyle = 'rgba(232,160,104,.7)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-400, 560); ctx.lineTo(2400, 560); ctx.stroke();
    const swell = r(t, tK - .3, tK + 1.2), back = r(t, tT - .15, tT + .6);
    holyShip(ctx, 960, 552 + 6 * Math.sin(t * 1.9) * (1 + swell), .62, t, { sail: 1 - .55 * back, back, oar: t * .8 });
    // dalga frizleri (önde büyük, arkada küçük); ters rüzgârla geriye (sola) akar
    waveFrieze(ctx, 300, 1620, 600, 18 + 10 * swell, -t * (30 + 30 * back) + 40, '#8E4826');
    waveFrieze(ctx, 300, 1620, 640, 26 + 14 * swell, -t * (44 + 40 * back), SK.clayD);
    waveFrieze(ctx, 300, 1620, 690, 34 + 18 * swell, -t * (60 + 50 * back) + 90, SK.clay);
  });
  // P044 · geniş · D11 · Kaçış yolu: dağlar arasından kuzeye giden yol; bir kese para (ayrıntı aynı planda büyür)
  //   D11@Para: kese parlar · D11@Tesalya: yol aydınlanır · ara: D11@dostları ikinci kese belirir
  function purse(ctx, x, y, s, glowA, t) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.lineJoin = 'round';
    if (glowA > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 0, -20, 150, `rgba(232,170,100,${(.28 * glowA).toFixed(3)})`); ctx.restore(); }
    ctx.fillStyle = '#7E3920'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    ctx.beginPath(); spline(ctx, [[-14, -52], [14, -52], [22, -38], [48, -10], [50, 22], [30, 40], [-30, 40], [-50, 22], [-48, -10], [-22, -38]], true, .8); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-24, -38); ctx.quadraticCurveTo(0, -30, 24, -38); ctx.stroke(); // bağ ipi
    ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 2; for (const k of [-20, 0, 20]) { ctx.beginPath(); ctx.moveTo(k * .6, -30); ctx.quadraticCurveTo(k, 0, k * 1.2, 34); ctx.stroke(); }
    // ağzından görünen birkaç sikke (kil, kenarı koyu)
    for (const [cx, cy] of [[-10, -56], [8, -58], [0, -62]]) { ctx.fillStyle = '#E0A060'; ctx.beginPath(); ctx.ellipse(cx, cy, 9, 4, 0, 0, TAU); ctx.fill(); ctx.lineWidth = 1.6; ctx.strokeStyle = SK.ink; ctx.stroke(); }
    ctx.restore();
  }
  plan('P044', (ctx, st) => {
    const t = st.t, tP = w('D11', 'para'), tD = w('D11', 'dostları'), tT = w('D11', 'tesalyada');
    S2.cam(ctx, st, [960, 520, .96], [960, 500, 1.04]);
    sky(ctx, { x: 960, y: 140, cool: 'rgba(56,70,100,.46)' });
    // kuzey: üç sıra dağ (uzak soluk, yakın koyu), arada kıvrılarak yükselen yol
    crag(ctx, [[-300, 520], [200, 330], [520, 400], [860, 260], [1180, 380], [1500, 280], [1900, 420], [2300, 520], [2300, 700], [-300, 700]], { fill: '#2E160C', seed: 41, wob: 8, strata: 2 });
    crag(ctx, [[-300, 700], [120, 520], [480, 600], [760, 480], [900, 620], [1100, 640], [1300, 500], [1700, 560], [2300, 700], [2300, 900], [-300, 900]], { fill: '#4A2414', seed: 42, wob: 7, strata: 3 });
    ctx.fillStyle = '#1C0F09'; ctx.fillRect(-400, 860, 2800, 400);
    const road = [[860, 1120], [980, 960], [900, 860], [1010, 760], [960, 680], [1040, 610], [1000, 560]];
    const strip = (u0, u1) => { // yol şeridi: u (0 alt .. 1 üst) aralığı; genişlik 150 → 14
      const L = [], R = [], N = 40;
      for (let i = 0; i <= N; i++) { const u = lerp(u0, u1, i / N), f = u * (road.length - 1), k = Math.min(road.length - 2, Math.floor(f)), v = f - k;
        const p0 = road[Math.max(0, k - 1)], p1 = road[k], p2 = road[k + 1], p3 = road[Math.min(road.length - 1, k + 2)];
        const cr = (a, b, c, d) => .5 * (2 * b + (-a + c) * v + (2 * a - 5 * b + 4 * c - d) * v * v + (-a + 3 * b - 3 * c + d) * v * v * v);
        const x = cr(p0[0], p1[0], p2[0], p3[0]), y = cr(p0[1], p1[1], p2[1], p3[1]), wd = lerp(75, 7, u); L.push([x - wd, y]); R.push([x + wd, y]); }
      return L.concat(R.reverse());
    };
    ctx.fillStyle = '#2A150C'; ctx.beginPath(); poly(ctx, strip(0, 1)); ctx.fill(); ctx.strokeStyle = 'rgba(201,112,63,.35)'; ctx.lineWidth = 2.5; ctx.stroke();
    // 'Tesalya'da yol aşağıdan yukarı aydınlanır
    const lit = r(t, tT - .2, tT + 1.6, E.sine);
    if (lit > .01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = 'rgba(236,180,110,.30)'; ctx.beginPath(); poly(ctx, strip(0, lit)); ctx.fill(); glow(ctx, 1000, 560, 260, `rgba(236,180,110,${(.22 * lit).toFixed(3)})`); ctx.restore(); }
    // kese: ön planda, plan boyunca büyür; 'Para'da parlar; 'dostları'nda ikinci kese
    const g1 = r(t, tP - .2, tP + .6) * (1 - .5 * r(t, tT, tT + 1)), grow = lerp(1.0, 1.5, clamp((t - st.at) / (tT - st.at)));
    const a2 = r(t, tD - .2, tD + .5);
    if (a2 > 0) { ctx.save(); ctx.globalAlpha *= a2; purse(ctx, 560, 890, 1.3 * grow, .4 * g1, t); ctx.restore(); }
    purse(ctx, 400, 900, 1.6 * grow, g1, t);
  });
  // P053 · geniş · E01 · Gece hapishane; kapı aralığında ışık; E01@son: ışık titrer · ara: E01@adamın kamera kapıya yaklaşır
  plan('P053', (ctx, st) => {
    const t = st.t, tA = w('E01', 'adamın'), tS = w('E01', 'son');
    const c = camMix([1100, 560, .95], [1260, 620, 1.25], r(t, st.at, st.end, E.sine));
    S2.camK(ctx, c);
    sky(ctx, { x: 900, y: 200, cool: 'rgba(38,50,80,.40)' });
    vaseStars(ctx, t, 40, 7, [0, 60, 1920, 380], [], .3);
    crag(ctx, [[180, 760], [300, 610], [420, 575], [760, 568], [880, 600], [980, 760]], { fill: '#2A140B', seed: 21, wob: 6, strata: 3, lobes: 3, lw: 3 });
    temple(ctx, 600, 578, .62, 8, '#4A2414', SK.ink);
    ctx.fillStyle = '#120A07'; ctx.fillRect(-400, 712, 2800, 600);
    ctx.strokeStyle = 'rgba(201,112,63,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, 712); ctx.lineTo(2400, 712); ctx.stroke();
    for (const [cx, ch] of [[1050, 120], [1080, 96], [1640, 130], [1680, 104], [260, 110]]) cypress(ctx, cx, 716, ch, '#1A0D08');
    const fl = .7 + .08 * Math.sin(t * 7.3) + .05 * Math.sin(t * 13.1) - .35 * Math.max(0, Math.sin((t - tS) * 9)) * r(t, tS - .05, tS + .1) * (1 - r(t, tS + .9, tS + 1.4));
    { const L = layer('s2pr'); L.setTransform(ctx.getTransform()); prison(L, 1320, 760, 1.15, t, 0); // gece: yapı soğuk gölgede (yalnız yapının üstüne)
      L.setTransform(1, 0, 0, 1, 0, 0); L.globalCompositeOperation = 'source-atop'; L.fillStyle = 'rgba(10,12,20,.62)'; L.fillRect(0, 0, CW, CH); L.globalCompositeOperation = 'source-over';
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s2pr, 0, 0); ctx.restore(); }
    // kapı aralığında ışık (dar şerit), titrer
    ctx.fillStyle = `rgba(255,196,120,${(.85 * fl).toFixed(3)})`; ctx.fillRect(1320 + 2, 760 - 56 * 1.15, 9 * 1.15, 56 * 1.15);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1326, 760 - 28 * 1.15, 180, `rgba(255,170,90,${(.24 * fl).toFixed(3)})`);
    ctx.fillStyle = `rgba(255,170,90,${(.14 * fl).toFixed(3)})`; ctx.beginPath(); ctx.moveTo(1322, 760); ctx.lineTo(1333, 760); ctx.lineTo(1420, 900); ctx.lineTo(1300, 900); ctx.closePath(); ctx.fill(); ctx.restore();
  });
  // P054 · orta · E02 · Limana giren gemi (akşam); E02@Ertesi: plan içinde geçiş: sabah hapishane kapısında öğrenciler; E02@Platon: öğrencilerin arasında bir boşluk
  //   ara: E02@toplandı bir öğrenci boşluğa bakar
  plan('P054', (ctx, st) => {
    const t = st.t, tE = w('E02', 'ertesi'), tTo = w('E02', 'toplandı'), tP = w('E02', 'platon');
    const m = r(t, tE - .1, tE + .9, E.lin);
    const harbor = c => {
      S2.cam(c, st, [1000, 560, 1.15], [960, 560, 1.2]);
      nightGlaze(c, { x: 1400, y: 420, r: 1200, cool: 'rgba(80,60,70,.40)' });
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 1500, 560, 600, 'rgba(190,96,48,.22)'); c.restore();
      c.fillStyle = '#0A0807'; c.fillRect(-400, 600, 2800, 700); waterBody(c, cc => cc.rect(-400, 600, 2800, 700), 600, t, { a: .26, seed: 8, n: 40, depth: 420 });
      c.strokeStyle = 'rgba(232,160,104,.85)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-400, 600); c.lineTo(2400, 600); c.stroke();
      crag(c, [[1100, 720], [1700, 690], [2300, 700], [2300, 780], [1060, 780]], { fill: '#5A2C16', seed: 9, wob: 4, strata: 2 });
      holyShip(c, lerp(560, 860, clamp((t - st.at) / 3)), 690, 1.4, t, { sail: .25, oar: t * 1.2 });
    };
    const door = c => {
      S2.camK(c, camMix([1200, 640, 1.05], [1130, 600, 1.2], r(t, tE, tP + .8, E.sine)));
      nightGlaze(c, { x: 1300, y: 200, r: 1300, cool: 'rgba(110,104,110,.40)' });
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 900, 300, 900, 'rgba(200,170,140,.10)'); c.restore();
      c.fillStyle = '#1C0F09'; c.fillRect(-400, 860, 2800, 400); c.strokeStyle = SK.clay; c.lineWidth = 4; c.beginPath(); c.moveTo(-400, 860); c.lineTo(2400, 860); c.stroke();
      // hapishane duvarı ve kapalı kapı (yakın)
      c.fillStyle = '#3A1C10'; c.fillRect(560, 240, 1500, 620); c.strokeStyle = 'rgba(201,112,63,.35)'; c.lineWidth = 2;
      for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(560, 300 + k * 80); c.lineTo(2060, 300 + k * 80); c.stroke(); }
      c.fillStyle = SK.ink; c.fillRect(1590, 500, 180, 360); c.fillStyle = '#6A3119'; c.fillRect(1598, 508, 164, 352);
      c.strokeStyle = 'rgba(14,9,7,.7)'; for (let k = 1; k < 4; k++) { c.beginPath(); c.moveTo(1598 + k * 41, 512); c.lineTo(1598 + k * 41, 856); c.stroke(); }
      // öğrenciler: dağınık (farklı boy, yön, aralık); ortada bir boşluk (Platon'un yeri) — sıra yok
      const look = r(t, tTo - .2, tTo + .6), gapA = r(t, tP - .1, tP + .6);
      const S = [[720, 5.4, 1, 0, 121, .04], [860, 5.8, -1, 1, 122, -.02], [1000, 5.2, 1, 2, 123, .1], [1400, 5.6, -1, 3, 124, .02], [1500, 5.9, 1, 4, 125, -.08], [1840, 5.3, -1, 0, 126, .08]];
      const ARM = [[.5, 1.1, 'open'], [.35, .9, 'flat'], [.1, .3, 'flat'], [.25, 1.3, 'open'], [-.15, .4, 'flat'], [.05, .6, 'flat']]; // konuşan ikili el açar; biri duvara yaslanır (kol geride)
      S.forEach(([x, s, d, li, sd, hd], i) => figure(c, S2.standing({ x, s, dir: i === 2 ? (look > .5 ? 1 : -1) : d, lk: S2.LK_OGR[li], seed: sd, floor: 860, idle: .8,
        p: { torso: i === 4 ? -.06 : .02 + .02 * (i % 2), neck: .04 + hd + (i === 2 ? .12 * look : 0), head: hd, shN: ARM[i][0] + .05 * Math.sin(t * 1.3 + i), elN: ARM[i][1], handN: ARM[i][2], shF: .05, elF: .45 } })));
      // boşluk: iki öğrencinin arasında yerde kapıdan sızan soluk ışık (kimse yok)
      c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = `rgba(236,204,150,${(.06 + .16 * gapA).toFixed(3)})`; c.beginPath(); c.ellipse(1200, 866, 110, 14, 0, 0, TAU); c.fill(); c.restore();
    };
    S2.dissolve(ctx, harbor, door, m, { cx: .55, cy: .5 });
  });
})();
