// YOLCULUK seti, SAHİP-3: P066, P067, P068, P069, P070, P071. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
// Defterin yolculuğu. Yazılar okunmaz (künye düzeyinde iz). Bizans masası: haç, hale, ikon yok (kandil sade, başın arkasında değil).
// Baskı presi: vida kutunun içinde görünmez, kol çapraz (yatay kol + dikey vida artısı yok); kirişler П biçiminde.
// Vatikan: anahtar, haç yok; yalnız el yazması. Raf nişi: kemer + yatay raflar (dikey bölme yok: ızgara/haç oluşmasın).
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const F = MAR.FR, STY = MAR.STY_FR;
  const LK_HAT = () => ({ ...O.LK_T[0], himCol: '#5A3A2A', robeCol: '#33302A' });
  const LK_BYZ = () => ({ ...O.EYE, hair: 'nape', hairPts: HAIR_RF_N, beard: 'long', old: true, garment: 'robe', himation: true, robeCol: '#2F3640', himCol: '#4A3A2C', noHemBand: true });
  const LK_PRN = k => ({ ...O.EYE, hairPts: HAIR_MOD, beard: k ? 'short' : undefined, garment: 'short', khiton: { col: k ? '#3E3A30' : '#4A3A2C', edge: 1.1 }, noBelt: true });

  // ── raf nişi: kemerli oyuk, yatay raflar; gap: boş yer (kaybolan); rolls: raflardaki rulolar ──
  const NICHE = { x: 260, y: 240, w: 520, h: 600 };
  const niche = (ctx, t, o = {}) => {
    const { x, y, w, h } = NICHE, r = w / 2;
    ctx.fillStyle = '#B79D6E'; ctx.beginPath(); ctx.moveTo(x - 24, y + h + 20); ctx.lineTo(x - 24, y + r); ctx.arc(x + r, y + r, r + 24, PI, 0); ctx.lineTo(x + w + 24, y + h + 20); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#7A6448'; ctx.beginPath(); ctx.moveTo(x, y + h); ctx.lineTo(x, y + r); ctx.arc(x + r, y + r, r, PI, 0); ctx.lineTo(x + w, y + h); ctx.closePath(); ctx.fill();
    const rr = rng(o.seed || 66);
    for (let i = 0; i < 4; i++) {
      const sy = y + r + 20 + i * 100; ctx.fillStyle = '#5A4030'; ctx.fillRect(x, sy, w, 14); ctx.fillStyle = 'rgba(40,24,12,.3)'; ctx.fillRect(x, sy + 14, w, 10);
      if (o.empty) continue;
      // rulolar yatık, yan yana yığın; 'gap' rafında ortada boş yer
      for (let k = 0; k < 6; k++) { const cx = x + 50 + k * 76 + rr() * 10; if (i === 1 && k >= 2 && k <= 3) continue; if (rr() < .2) continue;
        MAR.rollSide(ctx, cx, sy - 16, 66, 15, (rr() - .5) * .06, ['#D6BC86', '#DDC390', '#C9AF78'][k % 3]); if (rr() < .5) MAR.rollSide(ctx, cx + 4, sy - 44, 60, 13, (rr() - .5) * .06, '#D2B47C'); }
    }
    if (!o.empty) { ctx.fillStyle = 'rgba(160,140,110,.35)'; ctx.fillRect(x + 50 + 2 * 76 - 40, y + r + 20 + 100 - 6, 152, 6); } // boş yer: rafta tozsuz açık iz (rulo eksik)
  };
  const hallWall = (ctx, key) => O.room(ctx, key, { dado: 840, base: 920, top: 80, mod: [['green', 420], ['vista', 120], ['ochre', 360], ['vista', 120]], phase: -200, seed: 11 });

  // P066 · geniş · G02 · 4. yy: bir hatip kürsüde (adsız); kalabalık; defter yok
  //   Açılış: kamera raf nişinde. G02@hiç: raflar (onun rulosu yok: boş yer). (ara) 'ilk'te kamera sağa, salona kayar.
  //   G02@hatibin: hatip konuşur (kol bükük, avuç aşağı; düz kol yok). Dinleyiciler dağınık, farklı yön.
  plan('P066', (ctx, st) => {
    const t = st.t, tHi = PE('P066', 0), tHa = PE('P066', 1), tI = Wd('G02', 'ilk');
    const k = ramp(t, tI - .2, tHa + .3, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(560, 540, ramp(t, st.at, tHi + 1, E.sine)), 1150, k), lerp(560, 560, k), lerp(1.55, 1.0, k) + .02 * E.sine(st.p));
    hallWall(ctx, 'S3HAT');
    niche(ctx, t, {});
    O.warm(ctx, 1300, 500, 1000, .35);
    // bema: alçak kürsü
    MAR.brushRect(ctx, 1430, 800, 400, 120, '#CDBB95', 661, { dens: .4 }); MAR.brushRect(ctx, 1420, 788, 420, 18, '#E3D6B8', 662, { strokes: false });
    const talk = ramp(t, tHa - .2, tHa + .5, E.io2), wv = Math.sin(t * 2.4) * talk;
    const fh = O.stand(1600, 790, 4.4, -1, LK_HAT(), 663, { torso: .03, head: .02 * wv, handN: 'flat' }, { idle: .4 });
    O.hands(ctx, fh, [lerp(3, 7, talk), lerp(10, 2 + 2 * wv, talk)], [-2, 10]); figure(ctx, fh);
    // dinleyiciler: oturan ve ayakta, dağınık
    const L = [[960, 4.1, 1, 'seat'], [1110, 4.3, 1, 'stand'], [1260, 4.0, 1, 'seat'], [1380, 4.2, 1, 'stand'], [850, 4.4, 1, 'stand']];
    L.forEach(([x, s, d, m], i) => {
      const lk = i % 2 ? O.LK_Y(i) : O.LK_T[(i + 1) % 4];
      if (m === 'seat') { MAR.stool(ctx, x - 5, 920, 90, 96); const f = O.seat(x, 920, s, d, lk, 670 + i, { neck: .05, head: .05 }); O.hands(ctx, f, [7, 5], [4, 7]); figure(ctx, f); }
      else { const f = O.stand(x, 920, s, d, lk, 670 + i, { head: .03 * Math.sin(t * .7 + i) }); O.hands(ctx, f, [2, 9], [-1, 10]); figure(ctx, f); }
    });
  }, { over: (ctx, st) => kunye(ctx, 'Themistios, Söylev VI (364)', st.lt - Math.max(0, PE('P066', 1) - st.at - .5), st.d) });

  // P067 · orta · G03 · Yüzyıllar: toz, rafta boşluk; ışık değişir
  //   İlk saniyeden pencere ışığı nişin üstünde kayar ve renk değiştirir (sabah → akşam → sabah: yüzyıllar). G03@sessizlik: toz zerreleri yoğunlaşır.
  plan('P067', (ctx, st) => {
    const t = st.t, tS = PE('P067', 0), u = st.p;
    baseT(ctx); camAt(ctx, 520, lerp(600, 580, E.sine(u)), lerp(1.7, 1.78, E.sine(u)));
    hallWall(ctx, 'S3HAT');
    niche(ctx, t, {});
    const ph = (t - st.at) * .9, col = `rgba(${Math.round(255 - 30 * Math.sin(ph))},${Math.round(220 - 50 * Math.max(0, Math.sin(ph)))},${Math.round(160 - 40 * Math.sin(ph))},`;
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = col + '.75)'; const bx = 200 + ((t - st.at) * 160) % 700;
    ctx.beginPath(); ctx.moveTo(bx, 200); ctx.lineTo(bx + 220, 200); ctx.lineTo(bx + 520, 980); ctx.lineTo(bx + 300, 980); ctx.closePath(); ctx.fill(); ctx.restore();
    motesN(ctx, t, Math.round(20 + 50 * ramp(t, tS - .4, tS + .8, E.io2)), 671, 520, 560, 300, 300, .7);
  });

  // ── Bizans masası ──
  const BFL = 900, BD = { x0: 700, x1: 1260, y: 660 };
  // kodeks yandan (masada yatık): kalın, kenarları yıpranık; wear 0..1
  const codexSide = (ctx, x, y, w, h, o = {}) => {
    ctx.fillStyle = o.cover || '#6A3A22'; ctx.fillRect(x, y - h, w, h);
    ctx.fillStyle = '#E2CFA0'; ctx.fillRect(x + 6, y - h + 6, w - 10, h - 12);
    ctx.strokeStyle = 'rgba(110,80,40,.6)'; ctx.lineWidth = 1.4; for (let i = 1; i < 6; i++) { ctx.beginPath(); ctx.moveTo(x + 6, y - h + 6 + i * (h - 12) / 6); ctx.lineTo(x + w - 4, y - h + 6 + i * (h - 12) / 6 + (o.wear ? (i % 2 ? 2 : -2) : 0)); ctx.stroke(); }
    if (o.wear) { ctx.fillStyle = 'rgba(70,40,20,.45)'; ctx.fillRect(x, y - h, 10, h); ctx.fillStyle = '#E2CFA0'; for (let i = 0; i < 4; i++) ctx.fillRect(x + w - 6 + (i % 2) * 5, y - h + 8 + i * (h / 5), 8, 3); }
  };
  // açık sayfa (yandan masada; mektup kâğıdı) ve kopan yaprak
  const scholar = (ctx, t, o = {}) => {
    MAR.stool(ctx, 600, BFL, 170, 176);
    const f = O.seat(610, BFL, 6.4, 1, LK_BYZ(), 681, { torso: .22, neck: .2 - .12 * (o.look || 0), head: .14 - .08 * (o.look || 0), handN: 'fist', handF: 'flat' }, { idle: .4, extra: MAR.drape(LK_BYZ().himCol) });
    const wob = (o.write || 0) * (Math.sin(t * 9) * 4 + Math.sin(t * 3.1) * 5);
    f.ik.hN = [lerp(BD.x0 + 20, BD.x0 + 90 + wob, o.write || 0), BD.y - 26 + Math.abs(Math.sin(t * 9)) * 3 * (o.write || 0)];
    f.ik.hF = lerp2([BD.x0 - 10, BD.y - 16], [BD.x0 + 120, BD.y - 56], o.reach || 0);
    MAR.deskSide(ctx, BD.x0, BD.x1, BD.y, BFL - BD.y);
    // mektup kâğıdı (masanın önünde) ve eski nüsha (sağda), kandil en sağda (başın arkasında değil)
    ctx.fillStyle = '#EBDCB0'; ctx.beginPath(); ctx.moveTo(BD.x0 + 30, BD.y - 4); ctx.lineTo(BD.x0 + 260, BD.y - 4); ctx.lineTo(BD.x0 + 246, BD.y - 24); ctx.lineTo(BD.x0 + 16, BD.y - 24); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(42,26,16,.55)'; ctx.lineWidth = 1.4; for (let i = 0; i < 3; i++) { const L = 200 * (i < 2 ? 1 : clamp(o.lines ?? .3)); ctx.beginPath(); ctx.moveTo(BD.x0 + 34 - i * 4, BD.y - 8 - i * 5); ctx.lineTo(BD.x0 + 34 - i * 4 + L, BD.y - 8 - i * 5); ctx.stroke(); }
    codexSide(ctx, BD.x0 + 120, BD.y - 26, 190, 62, { wear: 1, cover: '#5E3420' });
    if (o.lid > 0) { ctx.save(); ctx.translate(BD.x0 + 120, BD.y - 88); ctx.rotate(-.16 * o.lid); ctx.fillStyle = "#5E3420"; ctx.fillRect(0, -8, 190, 8); ctx.restore(); } // 'kitabının'da üst kapak hafifçe kalkar
    figure(ctx, f);
    const h = f.ik.hN; ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(h[0] - 18, h[1] - 32); ctx.lineTo(h[0] + 10, h[1] + 10); ctx.stroke();
    O.lamp(ctx, BD.x1 - 70, BD.y - 26, 1.3, t, 1, { R: 220 });
    // kopan yaprak: nüshanın üstünden kalkar, döne döne masanın önüne iner
    const lf = o.leaf || 0; if (lf > 0) { const lx = BD.x0 + 290 + 60 * lf, ly = BD.y - 90 + 260 * E.in2(lf) - 40 * Math.sin(lf * PI);
      ctx.save(); ctx.translate(lx, ly); ctx.rotate(-.3 + lf * 2.2 + Math.sin(t * 3) * .2); ctx.fillStyle = '#E2CFA0'; ctx.strokeStyle = 'rgba(110,80,40,.7)'; ctx.lineWidth = 1.5; ctx.fillRect(-40, -28, 80, 56); ctx.strokeRect(-40, -28, 80, 56);
      for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(-32, -18 + i * 9); ctx.lineTo(26, -18 + i * 9); ctx.stroke(); } ctx.restore(); }
  };
  // P068 · yakın · G04 · Bizanslı kitap meraklısı masada (adsız; dinî simge yok): dağılmak üzere eski nüsha, kandil
  //   (ara) 'Bizanslı'da başını kaldırır. G04@mektup: kalem mektuba yazar. (ara) 'elinde'de öteki el eski nüshaya uzanır (masada, dirsek bükük); 'kitabının'da nüshanın kapağı hafifçe kalkar.
  //   G04@dağılmak: eski nüshanın bir yaprağı kopar, masanın önüne düşer.
  plan('P068', (ctx, st) => {
    const t = st.t, tM = PE('P068', 0), tD = PE('P068', 1), tE = Wd('G04', 'elinde');
    const wr = ramp(t, tM - .2, tM + .4, E.io2) * (1 - ramp(t, tE - .3, tE + .3, E.io2) * .9), reach = ramp(t, tE - .2, tE + 1, E.io2);
    baseT(ctx); camAt(ctx, lerp(860, 900, E.sine(st.p)), lerp(580, 600, E.sine(st.p)), lerp(1.5, 1.6, E.sine(st.p)));
    O.room(ctx, 'S3BYZ', { dado: 820, base: BFL, top: 90, mod: [['ochre', 380], ['vista', 120], ['green', 300], ['vista', 120]], phase: -60, seed: 12 });
    O.warm(ctx, BD.x1 - 60, BD.y - 120, 800, .5);
    const tK = Wd('G04', 'kitabının'), tBz = Wd('G04', 'bizanslı');
    scholar(ctx, t, { write: wr, reach, lines: ramp(t, st.at, tE, E.lin), leaf: ramp(t, tD - .1, tD + 1.6, E.lin), lid: ramp(t, tK - .2, tK + .6, E.io2) * (1 - ramp(t, tD - .4, tD, E.io2)), look: ramp(t, tBz - .3, tBz + .6, E.io2) * (1 - ramp(t, tM - .4, tM, E.io2)) });
  }, { over: (ctx, st) => kunye(ctx, "Arethas'ın Demetrios'a mektubu (~900)", st.lt, st.d) });

  // ── yukarıdan masa: kodeksler ve eller ──
  const tableTop = (ctx, key) => { MAR.brushRect(ctx, -400, -300, 2800, 1700, '#A9845A', 691, { dens: .5 }); const r = rng(69); ctx.strokeStyle = 'rgba(110,76,42,.25)'; ctx.lineWidth = 3; for (let i = 0; i < 30; i++) { const y = -250 + i * 46 + r() * 10; ctx.beginPath(); ctx.moveTo(-400, y); ctx.bezierCurveTo(300, y + 16, 1100, y - 14, 2400, y + 6); ctx.stroke(); } };
  // kodeks yukarıdan: open 0..1 (1 açık, 0 kapalı: kapak sağ yaprağın üstüne kapanır)
  const codexTop = (ctx, x, y, w, h, open, o = {}) => {
    ctx.fillStyle = 'rgba(50,30,14,.3)'; ctx.fillRect(x + 10, y + 12, w, h); ctx.fillRect(x + 10 - w * Math.max(0, Math.cos(PI * (1 - open))), y + 12, w * Math.max(0, Math.cos(PI * (1 - open))), h);
    // sağ yaprak (ya da kapalıyken kapak)
    ctx.fillStyle = o.cover || '#6A3A22'; ctx.fillRect(x - 4, y - 4, w + 8, h + 8);
    ctx.fillStyle = '#EBDCB0'; ctx.fillRect(x, y, w, h);
    for (let i = 0; i < 12; i++) O.glyphRow(ctx, x + 24, y + 28 + i * (h - 50) / 11, 9, 14, (o.seed || 1) * 100 + i, o.ink || 'rgba(42,26,16,.6)', 1, .12);
    // sol kapak: açıkken sol yaprak, kapanırken sağa döner (ölçeklenen x)
    const k = Math.cos(PI * (1 - open)); // 1 açık (sola), -1 kapalı (sağ yaprağın üstünde)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, 1);
    ctx.fillStyle = o.cover || '#6A3A22'; ctx.fillRect(-w - 4, -4, w + 8, h + 8);
    if (k > 0) { ctx.fillStyle = '#EBDCB0'; ctx.fillRect(-w, 0, w, h); for (let i = 0; i < 12; i++) O.glyphRow(ctx, -w + 24, 28 + i * (h - 50) / 11, 9, 14, (o.seed || 1) * 100 + 50 + i, o.ink || 'rgba(42,26,16,.6)', 1, .12); }
    else { ctx.strokeStyle = 'rgba(240,210,150,.5)'; ctx.lineWidth = 3; ctx.strokeRect(-w + 20, 20, w - 40, h - 40); } // kapak: tek çerçeve çizgisi (simge yok)
    ctx.restore();
  };
  // yıpranmış eski nüsha (kapalı, kordonla bağlı) yukarıdan
  const oldBound = (ctx, x, y, w, h, rotA) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rotA);
    ctx.fillStyle = 'rgba(50,30,14,.3)'; ctx.fillRect(-w / 2 + 10, -h / 2 + 12, w, h);
    ctx.fillStyle = '#E2CFA0'; for (let i = 0; i < 5; i++) ctx.fillRect(-w / 2 + 4 + (i % 2) * 6, -h / 2 + 10 + i * h / 5, w - 4, 6); // taşan yapraklar
    ctx.fillStyle = '#5A3420'; ctx.fillRect(-w / 2, -h / 2, w - 10, h);
    ctx.fillStyle = 'rgba(30,16,8,.35)'; for (let i = 0; i < 9; i++) ctx.fillRect(-w / 2 + 20 + (i * 53) % (w - 60), -h / 2 + 18 + (i * 71) % (h - 40), 26, 8); // aşınma
    ctx.strokeStyle = '#B08A52'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-w / 2 - 6, -12); ctx.lineTo(w / 2 - 4, -12); ctx.moveTo(-w / 2 - 6, 14); ctx.lineTo(w / 2 - 4, 14); ctx.stroke(); // kordon (iki yatay sargı; dikey bağ yok: artı oluşmasın)
    ctx.fillStyle = '#B08A52'; ctx.beginPath(); ctx.ellipse(w / 2 - 4, 1, 12, 18, 0, 0, TAU); ctx.fill();
    ctx.restore();
  };
  // ön kol + el (yukarıdan; kol kumaşlı, el kapalı): from: kolun kadraj dışındaki ucu, to: el
  const arm = (ctx, from, to, col = '#3A3428', k = 1) => {
    const a = Math.atan2(to[1] - from[1], to[0] - from[0]);
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = '#120C09'; ctx.lineWidth = 70 * k + 4; ctx.beginPath(); ctx.moveTo(...from); ctx.lineTo(to[0] - Math.cos(a) * 40 * k, to[1] - Math.sin(a) * 40 * k); ctx.stroke();
    ctx.strokeStyle = col; ctx.lineWidth = 70 * k; ctx.stroke();
    ctx.strokeStyle = STY.cut; ctx.lineWidth = 2; ctx.globalAlpha *= .6; for (const o of [-14, 12]) { ctx.beginPath(); ctx.moveTo(from[0] + Math.sin(a) * o, from[1] - Math.cos(a) * o); ctx.lineTo(to[0] - Math.cos(a) * 60 + Math.sin(a) * o, to[1] - Math.sin(a) * 60 - Math.cos(a) * o); ctx.stroke(); }
    ctx.restore();
    ctx.save(); ctx.translate(...to); ctx.rotate(a); ctx.scale(k, k); ctx.fillStyle = STY.fill; ctx.strokeStyle = '#120C09'; ctx.lineWidth = 2;
    ctx.beginPath(); spline(ctx, [[-40, -26], [0, -30], [30, -22], [42, 0], [30, 24], [0, 30], [-40, 26]], true, .8); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = STY.cut; ctx.beginPath(); ctx.moveTo(10, -16); ctx.quadraticCurveTo(26, 0, 10, 16); ctx.stroke(); ctx.restore();
  };
  // P069 · ayrıntı · G05 · İki nüsha yan yana; eski olan bağlanıp haberciye
  //   G05@Yenisini: yeni nüsha kapanır. (ara) 'eskisini'nde sahibinin eli bağlı eski nüshayı iter.
  //   G05@gönderiyor: haberci eli (üstten) nüshayı alır, kadraj dışına çeker (eller değmez: nüshanın iki ucu).
  plan('P069', (ctx, st) => {
    const t = st.t, tY = PE('P069', 0), tG = PE('P069', 1), tE = Wd('G05', 'eskisini');
    const close = ramp(t, tY - .1, tY + .8, E.io2), push = ramp(t, tE - .2, tE + .7, E.io2), take = ramp(t, tG + .5, st.end + .4, E.in2);
    baseT(ctx); camAt(ctx, lerp(960, 980, E.sine(st.p)), lerp(540, 520, E.sine(st.p)), lerp(1.12, 1.18, E.sine(st.p)));
    tableTop(ctx);
    O.warm(ctx, 1500, 200, 1000, .5);
    codexTop(ctx, 640, 380, 320, 440, 1 - close, { seed: 7, cover: '#7A4A2A' });
    const bx = lerp(1340, 1260, push) + 120 * take, by = 600 - 900 * take;
    oldBound(ctx, bx, by, 360, 470, .05 - .2 * take);
    // sahibinin eli (alttan): nüshayı iter, 'gönderiyor'da bırakır ve geri çekilir
    const own = ramp(t, tE - .6, tE, E.io2) * (1 - ramp(t, tG, tG + .8, E.io2));
    arm(ctx, [1500, 1300], lerp2([1600, 1300], [bx + 20, by + 290], own), '#2F3640', 1.1);
    // haberci eli (üstten): nüshanın üst ucunu tutar
    const msg = ramp(t, tG - .9, tG - .1, E.io2);
    arm(ctx, [1500 + 120 * take, -400 - 900 * take], lerp2([1500, -300], [bx + 40, by - 270], msg), '#4A3A2C', 1.1);
  });

  // ── 1559 Zürih baskı atölyesi ──
  const PFL = 920;
  const press = (ctx, t, down, pull) => {
    // iki dikme ve başlık kirişi (П); kutu (vida içinde, görünmez); tabla kutudan iner; yatak bel hizasında sağa uzanır; kol çapraz
    ctx.fillStyle = '#4A3426';
    ctx.fillRect(700, 340, 56, PFL - 340); ctx.fillRect(1000, 340, 56, PFL - 340); ctx.fillRect(680, 330, 396, 70);
    ctx.fillStyle = '#5A4030'; ctx.fillRect(812, 400, 132, 130); ctx.fillStyle = '#3A281C'; ctx.fillRect(822, 410, 112, 6);
    const py = 560 + 104 * down; ctx.fillStyle = '#4A3426'; ctx.fillRect(864, 530, 28, py - 530 + 2); ctx.fillStyle = '#6A4C34'; ctx.fillRect(796, py, 164, 26);
    ctx.fillStyle = '#5A4030'; ctx.fillRect(640, 700, 820, 34); ctx.fillRect(1380, 734, 30, PFL - 734); ctx.fillRect(660, 734, 30, PFL - 734);
    ctx.fillStyle = '#EBDCB0'; ctx.fillRect(806, 686, 144, 14);
    const a = lerp(.5, .95, pull), cx = 944, cy = 480;
    ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 16; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a) * 270, cy + Math.sin(a) * 270); ctx.stroke();
    return [cx + Math.cos(a) * 258, cy + Math.sin(a) * 258];
  };
  const sheets = (ctx, t) => { // ip üstünde kuruyan sayfalar
    ctx.strokeStyle = '#6A5038'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-100, 170); ctx.quadraticCurveTo(960, 200, 2100, 170); ctx.stroke();
    for (let i = 0; i < 14; i++) { const x = -40 + i * 150, y = 178 + Math.sin((x + 100) / 2200 * PI) * 14, sw = Math.sin(t * 1.3 + i) * .04;
      ctx.save(); ctx.translate(x, y); ctx.rotate(sw); ctx.fillStyle = '#EFE4C8'; ctx.fillRect(-46, 0, 92, 124); ctx.strokeStyle = 'rgba(110,80,40,.5)'; ctx.lineWidth = 1.2; ctx.strokeRect(-46, 0, 92, 124);
      for (let j = 0; j < 9; j++) { ctx.fillStyle = 'rgba(40,30,20,.38)'; ctx.fillRect(-36, 14 + j * 11, 72, 4); } ctx.restore(); }
  };
  const beret = (ctx, f, col = '#2A1E18') => { const { J, M } = joints(ctx, f), P = q => headPt(ctx, J, M, q, 1); const c = P([-1.2, -13.6]); ctx.fillStyle = col; ctx.beginPath(); ctx.ellipse(c[0], c[1], 8.6 * f.s, 2.8 * f.s, (J.headA) * f.dir * .6 - .1 * f.dir, 0, TAU); ctx.fill(); };
  // P070 · geniş · G06 · 1559 Zürih baskı atölyesi: pres, mürekkep, asılı kurumakta sayfalar
  //   İlk saniyeden sayfalar ipte sallanır, mürekkepçi topları vurur. G06@basılıyor: işçi kolu çeker, tabla iner.
  //   (ara) 'el yazması'nda kamera sağdaki okuma sehpasına kayar. G06@kayboluyor: sehpadaki el yazması silinir (sıva tozu), yer boş kalır.
  plan('P070', (ctx, st) => {
    const t = st.t, tB = PE('P070', 0), tK = PE('P070', 1), tEl = Wd('G06', 'el');
    const pull = ramp(t, tB - .3, tB + .6, E.io2) * (1 - ramp(t, tB + 1.2, tB + 2, E.io2)), pan = ramp(t, tEl - .3, tK + .3, E.io2), gone = ramp(t, tK - .1, tK + 1.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(940, 960, E.sine(st.p)), 1470, pan), lerp(560, 600, pan), lerp(1.0, 1.5, pan));
    MAR.brushRect(ctx, -400, -300, 2800, PFL + 300, '#E4D6B4', 701, { dens: .5 }); // sıvalı duvar (ahşap çatkı yok)
    ctx.fillStyle = '#B89A6A'; ctx.fillRect(-400, PFL - 80, 2800, 80); MAR.brushRect(ctx, -400, PFL, 2800, 500, '#C9B48A', 702, { dens: .4 });
    // pencere (tek açıklık, kemerli; kayıtsız)
    ctx.fillStyle = '#B9C6C6'; ctx.beginPath(); ctx.moveTo(1560, 560); ctx.lineTo(1560, 380); ctx.arc(1660, 380, 100, PI, 0); ctx.lineTo(1760, 560); ctx.closePath(); ctx.fill(); ctx.strokeStyle = '#8A6A48'; ctx.lineWidth = 10; ctx.stroke();
    O.warm(ctx, 1660, 500, 900, .4);
    sheets(ctx, t);
    const hd = press(ctx, t, pull, pull);
    // basımcı (kolu çeker): sağda, sola bakar; iki eli kolda, dirsekler bükük
    const fP = O.stand(1260, PFL, 4.6, -1, LK_PRN(1), 711, { torso: .08 + .14 * pull, neck: .05, head: .04, handN: 'fist', handF: 'fist' }, { idle: .5 });
    fP.ik.hN = hd; fP.ik.hF = [hd[0] + 26, hd[1] + 10]; figure(ctx, fP); beret(ctx, fP);
    // mürekkepçi (solda, sağa bakar): iki top yatağa vurur
    const dab = Math.abs(Math.sin(t * 3.2));
    const fI = O.stand(560, PFL, 4.4, 1, LK_PRN(0), 712, { torso: .12, neck: .1, head: .05, handN: 'fist', handF: 'fist' }, { idle: .5 });
    const b1 = [700, 690 - 26 * dab], b2 = [660, 694 - 26 * (1 - dab)]; fI.ik.hN = [b1[0] - 4, b1[1] - 34]; fI.ik.hF = [b2[0] - 4, b2[1] - 34]; figure(ctx, fI); beret(ctx, fI, '#3A2A20');
    for (const b of [b1, b2]) { ctx.fillStyle = '#3A281C'; ctx.fillRect(b[0] - 5, b[1] - 46, 10, 30); ctx.fillStyle = '#2A1E18'; ctx.beginPath(); ctx.ellipse(b[0], b[1] - 14, 26, 16, 0, 0, TAU); ctx.fill(); }
    // okuma sehpası: üstünde el yazması (açık kodeks); 'kayboluyor'da tozla silinir
    ctx.fillStyle = '#4A3426'; ctx.fillRect(1560, 640, 22, PFL - 640); ctx.fillRect(1510, PFL - 16, 122, 16); ctx.save(); ctx.translate(1570, 640); ctx.rotate(-.12); ctx.fillStyle = '#5A4030'; ctx.fillRect(-110, -20, 220, 22); ctx.restore();
    if (gone < 1) { ctx.save(); ctx.globalAlpha *= 1 - gone; ctx.translate(1570, 610); ctx.rotate(-.12);
      ctx.fillStyle = '#6A3A22'; ctx.fillRect(-104, -26, 208, 30); ctx.fillStyle = '#E2CFA0'; ctx.fillRect(-98, -34, 94, 32); ctx.fillRect(4, -34, 94, 32);
      for (let i = 0; i < 3; i++) { O.glyphRow(ctx, -90, -26 + i * 8, 4, 12, 720 + i, 'rgba(42,26,16,.6)'); O.glyphRow(ctx, 12, -26 + i * 8, 4, 12, 730 + i, 'rgba(42,26,16,.6)'); } ctx.restore(); }
    if (gone > 0 && gone < 1) { const r = rng(73); ctx.fillStyle = `rgba(225,212,184,${(.8 * Math.sin(gone * PI)).toFixed(3)})`; for (let i = 0; i < 40; i++) { const a = r() * TAU, d = 20 + gone * 140 * r(); ctx.beginPath(); ctx.arc(1570 + Math.cos(a) * d, 590 + Math.sin(a) * d * .5 - gone * 40 * r(), 3 + r() * 5, 0, TAU); ctx.fill(); } }
  });

  // P071 · orta · G07 · İki kaynak: basılı sayfa ve bir el yazması, yan yana; aralarında boş yer
  //   İlk saniyeden kamera iki kaynağın üstünde yavaş kayar, aradaki boş yerde toz. G07@baskıya: soldaki basılı sayfa ışık alır.
  //   G07@Vatikan: sağdaki el yazması ışık alır (simge yok: anahtar, haç yok). Boş yer karanlıkta kalır.
  plan('P071', (ctx, st) => {
    const t = st.t, tB = PE('P071', 0), tV = PE('P071', 1);
    const lb = ramp(t, tB - .3, tB + .6, E.io2), lv = ramp(t, tV - .3, tV + .6, E.io2);
    baseT(ctx); camAt(ctx, lerp(900, 1020, E.sine(st.p)), 540, lerp(1.05, 1.12, E.sine(st.p)));
    tableTop(ctx);
    // basılı sayfa (sol): düzgün, sık, eşit satırlar; iki sütun yok, tek blok; üstte başlık bandı (okunmaz)
    ctx.save(); ctx.translate(470, 540); ctx.rotate(-.04);
    ctx.fillStyle = 'rgba(50,30,14,.3)'; ctx.fillRect(-250, -300, 520, 640); ctx.fillStyle = '#6A4A30'; ctx.fillRect(-262, -322, 524, 640);
    ctx.fillStyle = '#EFE4C8'; ctx.fillRect(-250, -310, 248, 616); ctx.fillRect(2, -310, 248, 616);
    for (const sx of [-226, 26]) { ctx.fillStyle = 'rgba(30,22,16,.75)'; ctx.fillRect(sx + 30, -272, 140, 10); for (let j = 0; j < 30; j++) ctx.fillRect(sx, -236 + j * 17, 200 - (j % 9 === 8 ? 80 : 0), 5); }
    ctx.restore();
    // el yazması (sağ): eğri, düzensiz kahve satırlar, kenarda not izleri
    ctx.save(); ctx.translate(1450, 560); ctx.rotate(.05);
    ctx.fillStyle = 'rgba(50,30,14,.3)'; ctx.fillRect(-240, -280, 510, 620); ctx.fillStyle = '#5A3420'; ctx.fillRect(-252, -300, 504, 620);
    ctx.fillStyle = '#E2CFA0'; ctx.fillRect(-240, -290, 236, 596); ctx.fillRect(4, -290, 236, 596);
    for (let j = 0; j < 22; j++) { O.glyphRow(ctx, -220, -250 + j * 25, 9, 15, 740 + j, 'rgba(90,50,24,.7)'); O.glyphRow(ctx, 24, -250 + j * 25, 9, 15, 770 + j, 'rgba(90,50,24,.7)'); }
    ctx.restore();
    // ışık: söz anında her kaynağın üstüne yumuşak kandil ışığı; aradaki boş yer koyu kalır
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = 'rgba(40,24,12,.18)'; ctx.fillRect(0, 0, CW, CH); ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 470, 540, 520, `rgba(255,220,160,${(.2 + .6 * lb).toFixed(3)})`); glow(ctx, 1450, 560, 520, `rgba(255,220,160,${(.2 + .6 * lv).toFixed(3)})`); ctx.restore();
    ctx.save(); ctx.fillStyle = 'rgba(190,160,120,.22)'; ctx.fillRect(835, 335, 240, 410); ctx.restore(); // boş yer: tozun altında kalmış açık iz (kayıp el yazması)
    motesN(ctx, t, 24, 781, 955, 540, 140, 240, .5);
  });
})();
