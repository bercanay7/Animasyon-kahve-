// CADIR seti, SAHİP-2: P032, P040, P042, P043, P044. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: MAR.* (lib/marcus.js).
// Bu dosya SAHİP-2'nin ortak takımını da kurar: window.s2cadir_K (öbür s2 dosyaları çizim anında kullanır; yükleme sırası önemsiz).
//   Figür görünümleri (Cassius, haberci, asker, senatörler, Dio), ayakta / oturan figür, at, örtülü sepet, sandık, sedir, toz, Doğu panosu,
//   masa sahnesi (MAR.marcusDesk kopyası: rulo sarma, ayağa kalkma, el rulonun üstünde), kalemsiz yumruk, mühürlü demet (mühür koyu toprak, kırmızı değil).
'use strict';
(() => {
  const FR = MAR.FR, STY = MAR.STY_FR, TN = MAR.TN, C_FL = MAR.C_FL;
  const EYE = { eyeS: .7, eyeLine: '#B8833F', noBand: true, noCurls: true };
  // ---- görünümler (merkezin notu: göz küçük ve sıcak, beyaz akı yok; saç kısa bukle ya da düz) ----
  // Cassius: kısa düz saç, kısa sakal (Marcus'un dolgun kıvırcık sakalından ayrı), kısa askerî tunik, sırtta pelerin
  const LK_CAS = { ...EYE, beard: 'short', bfHair: '#17100C', hairPts: HAIR_MOD, garment: 'short', khiton: { col: '#4A2E22', edge: 1.1 }, noBelt: true, cape: true, hemT: .62 };
  const LK_HAB = { ...EYE, bfHair: '#17100C', hairPts: HAIR_MOD, garment: 'short', khiton: { col: '#5A4030', edge: 1.1 }, noBelt: true, cape: true };
  // asker: açık yüzlü miğfer (attic; göz deliği yok, göz okra çizgi), kısa tunik, pelerin
  const LK_SOL = { ...EYE, headgear: 'attic', garment: 'short', khiton: { col: '#3A2620', edge: 1.1 }, noBelt: true, cape: true };
  const LK_KOM = { ...EYE, bfHair: '#17100C', hairPts: HAIR_MOD, garment: 'short', khiton: { col: '#3E3226', edge: 1.1 }, noBelt: true, cape: true }; // Suriye'deki komutan: sakalsız
  const LK_DIO = { ...EYE, beard: 'long', old: true, bald: true, bfHair: '#4A3C34', hairPts: HAIR_BALD, garment: 'robe', himation: true, robeCol: '#3A3028', himCol: '#5A4632', noHemBand: true };
  const LK_SNT = [
    { ...EYE, beard: 'short', bfHair: '#17100C', hairPts: HAIR_MOD, garment: 'robe', himation: true, robeCol: '#3C2E24', himCol: '#5E4A38', noHemBand: true },
    { ...EYE, bald: true, bfHair: '#3A2E26', hairPts: HAIR_BALD, garment: 'robe', himation: true, robeCol: '#40322A', himCol: '#6A5440', noHemBand: true },
    { ...EYE, beard: 'full', bfHair: '#17100C', hairPts: HAIR_MOD, garment: 'robe', himation: true, robeCol: '#382A22', himCol: '#584434', noHemBand: true },
    { ...EYE, bfHair: '#17100C', hairPts: HAIR_MOD, garment: 'robe', himation: true, robeCol: '#3E3028', himCol: '#644E3C', noHemBand: true },
  ];
  const PURPLE = '#5A3150', PURPLE_D = '#43233B';

  // ---- ayakta figür: gy zemin; hands(sh, f) → [hN, hF] (sahne koordinatı) ----
  function stand(ctx, o) {
    const s = o.s, d = o.dir || 1, x = o.x, gy = o.gy, sp = o.spread ?? 1;
    const f = { x, y: gy - 48 * s + (o.dy || 0), s, dir: d, sty: o.sty || STY, lk: o.lk, seed: o.seed ?? 3, idle: o.idle ?? .6, extra: o.extra, alpha: o.alpha, still: o.still,
      p: { handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, shN: .06, elN: .28, shF: -.04, elF: .22, ...(o.p || {}) },
      ik: { fN: [x + 5 * s * d * sp, gy - 3 * s, 0], fF: [x - 4 * s * d * sp, gy - 3 * s, 0] } };
    if (o.hands) { const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), h = o.hands(sh, f); if (h[0]) f.ik.hN = h[0]; if (h[1]) f.ik.hF = h[1]; }
    f.J = figure(ctx, f);
    return f;
  }
  // yürüyen figür (araclar/hareket: walkScene; ayak kaymaz: x = mesafe)
  const walk = (ctx, x, gy, s, t, dir, lk, o = {}) => {
    const sd = o.stand || 0, d = o.dist ?? x * dir, ph = (d / (34 * s)) * TAU; // durunca kollar iner (selam / uzanan el okunmasın)
    const arms = { shN: lerp(Math.sin(ph - .35) * .36, .06, sd), elN: lerp(.3 + Math.max(0, Math.sin(ph - .6)) * .3, .28, sd), shF: lerp(-Math.sin(ph - .35) * .36, -.04, sd), elF: lerp(.3 + Math.max(0, -Math.sin(ph - .6)) * .3, .22, sd) };
    return walkScene(ctx, null, x, s, t, dir, { ground: groundOf(() => gy), noCam: true, sty: STY, stripe: 0, lk, ...o, p: { handN: o.ik ? 'fist' : 'flat', handF: o.ik ? 'fist' : 'flat', mouthFlat: true, ...arms, ...(o.p || {}) } }); };

  // ---- pelerin (mor, Cassius): omuzdan sırta; k 0 (katlı, elde) .. 1 (omuzda) ----
  const purpleCape = k => (G, J) => {
    if (k <= 0) return;
    const T = J.T, R = q => rot(q, T), n = J.neckB;
    G.part(c => spline(c, [add(n, R([2.5, 1])), add(n, R([-3, -.5])), add(n, R([-9.5, 4])), add(n, R([-11.5, lerp(8, 30, k)])), add(n, R([-6, lerp(8, 33, k)])), add(n, R([-3.5, lerp(6, 20, k)])), add(n, R([1.5, 5]))], true, .85), { fill: PURPLE, cutW: .3 });
    G.cut(c => { const a = add(n, R([-6, 4])), b = add(n, R([-8.5, lerp(8, 28, k)])); c.moveTo(...a); c.quadraticCurveTo(a[0] - 2, (a[1] + b[1]) / 2, b[0], b[1]); }, .22);
  };

  // ---- at (profil, koyu toprak siluet). y: toynak hizası; ph: adım fazı; wk: yürüyüş genliği 0..1; head: baş eğimi ----
  function horse(ctx, x, y, k, dir, ph, wk = 1, o = {}) {
    const col = o.col || '#46321F', ln = STY.cut;
    ctx.save(); ctx.translate(x, y); ctx.scale(dir * k, k);
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const leg = (hx, hy, off, front, far) => {
      const a = Math.sin(ph + off) * .38 * wk, lift = Math.max(0, Math.sin(ph + off + 1.2)) * wk;
      const L1 = 58, L2 = -hy - 58 - 4;
      const kn = [hx + Math.sin(a) * L1, hy + Math.cos(a) * L1];
      const b = a + (front ? -1 : 1) * lift * .9;
      const hf = [kn[0] + Math.sin(b) * L2, kn[1] + Math.cos(b) * L2 - lift * 10];
      ctx.strokeStyle = far ? mixCol(col, '#1E140E', .35) : col;
      ctx.lineWidth = 19; ctx.beginPath(); ctx.moveTo(hx, hy - 10); ctx.lineTo(kn[0], kn[1]); ctx.stroke();
      ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(kn[0], kn[1]); ctx.lineTo(hf[0], hf[1]); ctx.stroke();
      ctx.fillStyle = ctx.strokeStyle; ctx.beginPath(); ctx.ellipse(hf[0] + 3, hf[1] - 2, 9, 6, 0, 0, TAU); ctx.fill();
    };
    leg(70, -118, PI, true, true); leg(-82, -124, 0, false, true);
    // gövde, boyun, baş (tek siluet)
    const hd = o.head || 0, hx = 162 + hd * 10, hy = -270 + hd * 46;
    ctx.fillStyle = col; ctx.beginPath();
    spline(ctx, [[-122, -150], [-112, -190], [-60, -200], [20, -196], [70, -206], [100, -238], [128, -270], [hx - 18, hy - 12], [hx + 4, hy - 6], [hx + 36, hy + 30], [hx + 32, hy + 44], [hx + 8, hy + 40], [118, -212], [104, -150], [70, -112], [0, -104], [-70, -108], [-110, -122]], true, .8);
    ctx.fill();
    // kulak, yele, kuyruk
    ctx.beginPath(); ctx.moveTo(hx - 6, hy - 4); ctx.lineTo(hx - 2, hy - 26); ctx.lineTo(hx + 6, hy - 2); ctx.fill();
    ctx.strokeStyle = mixCol(col, '#1A110C', .5); ctx.lineWidth = 9;
    ctx.beginPath(); ctx.moveTo(hx - 12, hy - 4); ctx.quadraticCurveTo(110, -232, 86, -194); ctx.stroke();
    ctx.lineWidth = 12; const sw = Math.sin(ph * .5 + 1) * 6 * (.4 + wk);
    ctx.beginPath(); ctx.moveTo(-112, -170); ctx.quadraticCurveTo(-140, -130 + sw * .3, -132 + sw, -70); ctx.stroke();
    // kazıma: kas çizgileri (sıva rengi), göz küçük ve sıcak
    ctx.strokeStyle = ln; ctx.lineWidth = 2.2; ctx.globalAlpha = .7;
    ctx.beginPath(); ctx.moveTo(80, -170); ctx.quadraticCurveTo(66, -140, 78, -122); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-70, -172); ctx.quadraticCurveTo(-96, -150, -84, -126); ctx.stroke();
    ctx.globalAlpha = 1; ctx.fillStyle = '#B8833F'; ctx.beginPath(); ctx.ellipse(hx + 10, hy + 6, 2.6, 1.6, .4, 0, TAU); ctx.fill();
    leg(80, -118, 0, true, false); leg(-72, -124, PI, false, false);
    ctx.restore();
    // eyer noktası (binicinin leğeni) ve dizgin ucu (ağız), sahne koordinatında
    return { seat: [x + dir * 22 * k, y - 206 * k], mouth: [x + dir * (hx + 26) * k, y + (hy + 36) * k], withers: [x + dir * 90 * k, y - 200 * k] };
  }
  // atlı: binici at üstünde oturur, eller dizginde (dirsek bükük, kol öne uzanmaz)
  function rider(ctx, x, y, k, dir, ph, wk, lk, o = {}) {
    const H = horse(ctx, x, y, k, dir, ph, wk, o), s = 1.9 * k, bob = Math.abs(Math.sin(ph)) * 4 * k * wk;
    const px = H.seat[0], py = H.seat[1] - bob;
    const f = { x: px, y: py, s, dir, sty: STY, lk, seed: o.seed ?? 21, idle: .5, alpha: o.alpha,
      p: { torso: .12 + (o.bow || 0) * .25, neck: .1 + (o.bow || 0) * .3, head: .05 + (o.bow || 0) * .25, handN: 'fist', handF: 'fist', ankN: .3, ankF: .3, mouthFlat: true },
      ik: { fN: [px + dir * 12 * k, y - 96 * k, .3], fF: [px + dir * 6 * k, y - 100 * k, .3] } };
    const hd = [px + dir * 48 * k, py - 14 * k]; f.ik.hN = hd; f.ik.hF = [hd[0] - dir * 6 * k, hd[1] - 2 * k];
    figure(ctx, f);
    ctx.strokeStyle = '#2A1C14'; ctx.lineWidth = 2.2 * k; ctx.beginPath(); ctx.moveTo(hd[0], hd[1]); ctx.quadraticCurveTo((hd[0] + H.mouth[0]) / 2, Math.max(hd[1], H.mouth[1]) + 12 * k, H.mouth[0], H.mouth[1]); ctx.stroke();
    return H;
  }

  // ---- eşyalar ----
  // örtülü sepet (hasır, üstü keten örtü; kırmızı yok, içi görünmez)
  function basket(ctx, x, y, k) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    ctx.fillStyle = '#8A6A40'; ctx.beginPath(); ctx.moveTo(-46, -50); ctx.lineTo(46, -50); ctx.lineTo(38, 0); ctx.quadraticCurveTo(0, 8, -38, 0); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(70,48,24,.65)'; ctx.lineWidth = 2.4; for (let i = 1; i < 5; i++) { const yy = -50 + i * 10; ctx.beginPath(); ctx.moveTo(-46 + i * 1.6, yy); ctx.lineTo(46 - i * 1.6, yy); ctx.stroke(); }
    ctx.fillStyle = '#D8C49A'; ctx.beginPath(); ctx.moveTo(-52, -48); ctx.quadraticCurveTo(-30, -74, 0, -76); ctx.quadraticCurveTo(30, -74, 52, -48); ctx.quadraticCurveTo(46, -38, 30, -44); ctx.quadraticCurveTo(0, -36, -30, -44); ctx.quadraticCurveTo(-46, -38, -52, -48); ctx.fill();
    ctx.strokeStyle = 'rgba(140,110,70,.6)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-30, -60); ctx.quadraticCurveTo(-8, -52, 18, -66); ctx.stroke();
    ctx.restore();
  }
  // sandık (yandan, hafif yukarıdan): lid 0 kapalı .. 1 açık; inside: bağlı tomarlar (n); lift: üstteki demetin kalkışı
  function chest(ctx, x, y, k, lid = 0, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    const w = 150, h = 78, dp = 34;
    if (lid > 0 && o.inside !== false) { // iç: koyu, bağlı tomarlar yatık
      ctx.fillStyle = '#3A2618'; ctx.beginPath(); ctx.moveTo(-w / 2, -h); ctx.lineTo(w / 2, -h); ctx.lineTo(w / 2 - 14, -h - dp); ctx.lineTo(-w / 2 - 14, -h - dp); ctx.fill();
      for (let i = 0; i < 4; i++) { if (o.taken && i === 3) continue; const yy = -h - 8 - i * 6, xx = -54 + i * 26; ctx.fillStyle = ['#D6BC86', '#DDC390', '#D2B47C', '#D9C08A'][i]; ctx.beginPath(); ctx.ellipse(xx, yy, 24, 8, -.08, 0, TAU); ctx.fill(); ctx.strokeStyle = '#5A3324'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(xx, yy - 8); ctx.lineTo(xx + 1, yy + 8); ctx.stroke(); }
    }
    ctx.fillStyle = '#6E4A2C'; ctx.fillRect(-w / 2, -h, w, h);
    ctx.fillStyle = '#5A3A22'; ctx.beginPath(); ctx.moveTo(w / 2, -h); ctx.lineTo(w / 2 - 14, -h - dp); ctx.lineTo(w / 2 - 14, -dp); ctx.lineTo(w / 2, 0); ctx.fill();
    ctx.strokeStyle = '#3E2A18'; ctx.lineWidth = 3; ctx.strokeRect(-w / 2, -h, w, h);
    ctx.fillStyle = '#8C6A3E'; for (const yy of [-h + 10, -14]) ctx.fillRect(-w / 2, yy, w, 6); // yatay demir bantlar (dikey bant yok: artı oluşmasın)
    // kapak: arka kenardan menteşeli; açılınca arkada dik duran levha (alt yüzü koyu)
    ctx.fillStyle = '#7A5232'; ctx.strokeStyle = '#3E2A18'; ctx.lineWidth = 2.5;
    if (lid <= .02) { ctx.beginPath(); ctx.moveTo(-w / 2 - 14, -h - dp); ctx.lineTo(w / 2 - 14, -h - dp); ctx.lineTo(w / 2, -h); ctx.lineTo(-w / 2, -h); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    else { const L = lerp(dp, 74, lid), sk = lerp(14, -6, lid); ctx.fillStyle = lid > .5 ? '#5E3E24' : '#7A5232';
      ctx.beginPath(); ctx.moveTo(-w / 2 - 14, -h - dp); ctx.lineTo(w / 2 - 14, -h - dp); ctx.lineTo(w / 2 - 14 + sk, -h - dp - L * Math.sin(lid * PI / 2) + (1 - lid) * dp); ctx.lineTo(-w / 2 - 14 + sk, -h - dp - L * Math.sin(lid * PI / 2) + (1 - lid) * dp); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.restore();
    return { top: [x, y - (h + dp * .5) * k], hL: [x - w / 2 * k, y - h * .55 * k], hR: [x + w / 2 * k, y - h * .55 * k] };
  }
  // bağlı tomar demeti (taşınan, yan): 3 tomar, iki kordon; mühür koyu pişmiş toprak (kırmızı değil)
  function bundle(ctx, x, y, k, a = 0, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(k, k);
    for (const [dy, L, r, c] of [[8, 150, 11, '#D6BC86'], [-8, 140, 10, '#DDC390'], [-22, 128, 9, '#D2B47C']]) {
      ctx.fillStyle = c; ctx.fillRect(-L / 2, dy - r, L, 2 * r);
      ctx.fillStyle = 'rgba(70,40,15,.28)'; ctx.fillRect(-L / 2, dy + r * .3, L, r * .7);
      ctx.fillStyle = mixCol(c, '#6A4A26', .35); ctx.beginPath(); ctx.ellipse(L / 2, dy, r * .32, r, 0, 0, TAU); ctx.fill();
    }
    ctx.strokeStyle = '#5A3324'; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
    for (const cx of [-40, 36]) { ctx.beginPath(); ctx.moveTo(cx - 3, -34); ctx.bezierCurveTo(cx + 3, -16, cx - 3, 6, cx + 3, 22); ctx.stroke(); }
    ctx.fillStyle = '#5E4532'; ctx.beginPath(); ctx.ellipse(40, 26, 8, 7, .2, 0, TAU); ctx.fill();
    if (o.char > 0) { ctx.globalAlpha = clamp(o.char); ctx.fillStyle = 'rgba(40,22,12,.85)'; ctx.fillRect(-80, -34, 160, 60); }
    ctx.restore();
  }
  // mühürlü demet (MAR.sealedBundle kopyası): mühür ve kordon koyu toprak/kahve (kırmızı değil: kan damlası okunmasın)
  function sealedBundle(ctx, x, y, k, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-.05);
    ctx.fillStyle = '#8A6640'; ctx.fillRect(-170, 14, 330, 34); ctx.fillStyle = '#6E4E2E'; ctx.fillRect(-170, 30, 330, 4); ctx.strokeStyle = '#4A3018'; ctx.lineWidth = 2; ctx.strokeRect(-170, 14, 330, 34);
    for (const [x0, y0, L, r, a, c] of [[-10, 2, 360, 20, .02, '#D6BC86'], [10, -30, 340, 18, -.03, '#DDC390'], [-4, -60, 310, 16, .015, '#D2B47C']]) {
      ctx.save(); ctx.translate(x0, y0); ctx.rotate(a);
      ctx.fillStyle = c; ctx.fillRect(-L / 2, -r, L, 2 * r);
      const g = ctx.createLinearGradient(0, -r, 0, r); g.addColorStop(0, 'rgba(255,245,215,.35)'); g.addColorStop(.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(70,40,15,.35)'); ctx.fillStyle = g; ctx.fillRect(-L / 2, -r, L, 2 * r);
      ctx.fillStyle = mixCol(c, '#6A4A26', .35); ctx.beginPath(); ctx.ellipse(L / 2, 0, r * .32, r, 0, 0, TAU); ctx.fill();
      ctx.restore();
    }
    ctx.strokeStyle = '#4E3020'; ctx.lineWidth = 5; ctx.lineCap = 'round';
    for (const cx of [-90, 80]) { ctx.beginPath(); ctx.moveTo(cx - 6, -80); ctx.bezierCurveTo(cx + 4, -40, cx - 4, 10, cx + 6, 50); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(80, 12); ctx.quadraticCurveTo(110, 34, 104, 62); ctx.stroke();
    ctx.fillStyle = '#4E3A2A'; ctx.beginPath(); ctx.ellipse(104, 70, 17, 14, .2, 0, TAU); ctx.fill();
    ctx.fillStyle = '#6A5038'; ctx.beginPath(); ctx.ellipse(101, 67, 10, 8, .2, 0, TAU); ctx.fill();
    if (o.char > 0) { ctx.globalAlpha = clamp(o.char); ctx.fillStyle = 'rgba(40,22,12,.85)'; ctx.beginPath(); ctx.ellipse(-150 + 120 * o.char, 0, 60 + 150 * o.char, 30 + 40 * o.char, 0, 0, TAU); ctx.fill(); ctx.globalAlpha = 1; }
    ctx.restore();
  }
  // boş sedir (kline): yatak, yastık, ayak ucunda KATLI örtü (yayılmış örtü yok: kefen okunmasın)
  function couch(ctx, x0, x1, y, t) {
    ctx.fillStyle = '#4A3426';
    for (const lx of [x0 + 20, x1 - 40]) { ctx.beginPath(); ctx.moveTo(lx, y); ctx.lineTo(lx + 22, y); ctx.lineTo(lx + 18, y + 110); ctx.lineTo(lx + 4, y + 110); ctx.fill(); }
    ctx.fillStyle = '#5A4030'; ctx.fillRect(x0, y - 14, x1 - x0, 22);
    ctx.fillStyle = '#7F8C63'; ctx.beginPath(); ctx.moveTo(x0 + 6, y - 14); ctx.lineTo(x1 - 6, y - 14); ctx.lineTo(x1 - 16, y - 40); ctx.lineTo(x0 + 16, y - 40); ctx.fill(); // yün döşek
    ctx.fillStyle = '#5A4030'; ctx.beginPath(); ctx.moveTo(x0 - 4, y - 14); ctx.quadraticCurveTo(x0 - 30, y - 70, x0 + 10, y - 104); ctx.lineTo(x0 + 26, y - 96); ctx.quadraticCurveTo(x0 + 6, y - 60, x0 + 22, y - 30); ctx.fill(); // baş ucu kıvrımı
    ctx.fillStyle = '#C9B48A'; ctx.beginPath(); ctx.ellipse(x0 + 70, y - 50, 46, 16, -.1, 0, TAU); ctx.fill(); // yastık
    // katlı örtü: üç katlı dikdörtgen yığın, keskin köşeli (beden biçimi yok)
    const fx = x1 - 190;
    for (let i = 0; i < 3; i++) { ctx.fillStyle = ['#B9A37A', '#C8B288', '#D4C098'][i]; ctx.fillRect(fx + i * 3, y - 46 - i * 11, 130 - i * 6, 12); ctx.fillStyle = 'rgba(90,70,40,.35)'; ctx.fillRect(fx + i * 3, y - 36 - i * 11, 130 - i * 6, 2); }
    void t;
  }
  // toz bulutu: zemin boyunca kabaran yumuşak toprak bulutu (a 0..1)
  function dust(ctx, t, x, y, w, a, seed = 5) {
    if (a <= 0) return;
    const r = rng(seed);
    ctx.save();
    for (let i = 0; i < 26; i++) { const cx = x + (r() - .5) * w * (.6 + .4 * a), cy = y - r() * w * .35 * a - 10, rr = (30 + r() * 70) * (.5 + a) * w / 300, dx = Math.sin(t * .6 + i) * 8;
      const g = ctx.createRadialGradient(cx + dx, cy, 0, cx + dx, cy, rr); const al = (.55 * a * (.6 + .4 * r())).toFixed(3);
      g.addColorStop(0, `rgba(214,188,140,${al})`); g.addColorStop(1, 'rgba(214,188,140,0)'); ctx.fillStyle = g; ctx.fillRect(cx + dx - rr, cy - rr, rr * 2, rr * 2); }
    ctx.restore();
  }
  // ---- Doğu panosu (çöl paleti): duvarda çerçeveli fresk; o.figs(ctx) çerçevenin içinde çizilir; o.road ----
  const RP = { x0: 70, y0: 50, x1: 1850, y1: 1000 };
  function eastPanel(ctx, t, o = {}) {
    const { x0, y0, x1, y1 } = RP;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const g = ctx.createLinearGradient(0, y0, 0, 600); g.addColorStop(0, '#C8CBBE'); g.addColorStop(.6, '#E6D9B8'); g.addColorStop(1, '#EEDDB2'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    const r = rng(81); ctx.fillStyle = 'rgba(248,242,226,.5)';
    for (let i = 0; i < 6; i++) { const cx = ((r() * 2200 + t * (5 + r() * 4)) % 2200) - 140, cy = 110 + r() * 180; ctx.beginPath(); ctx.ellipse(cx, cy, 130 + r() * 110, 11 + r() * 8, 0, 0, TAU); ctx.fill(); }
    // uzak kum tepeleri: iki kat
    ctx.fillStyle = '#D9BE8C'; ctx.beginPath(); spline(ctx, [[0, 470], [260, 420], [560, 450], [900, 400], [1240, 440], [1560, 410], [1950, 450]], false, .8); ctx.lineTo(1950, 620); ctx.lineTo(0, 620); ctx.fill();
    ctx.fillStyle = '#CFAE76'; ctx.beginPath(); spline(ctx, [[0, 540], [380, 505], [760, 540], [1150, 500], [1500, 535], [1950, 510]], false, .8); ctx.lineTo(1950, 700); ctx.lineTo(0, 700); ctx.fill();
    // ova
    ctx.fillStyle = '#DCC08A'; ctx.beginPath(); ctx.moveTo(0, 600); ctx.bezierCurveTo(600, 590, 1300, 610, 1960, 596); ctx.lineTo(1960, 1100); ctx.lineTo(0, 1100); ctx.fill();
    ctx.strokeStyle = 'rgba(170,130,80,.25)'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    for (let i = 0; i < 9; i++) { const yy = 640 + i * 42, x = (i * 271) % 1500; ctx.beginPath(); ctx.moveTo(x, yy); ctx.quadraticCurveTo(x + 150, yy - 6, x + 320, yy + 2); ctx.stroke(); }
    if (o.road) { ctx.fillStyle = '#E8D2A2'; ctx.beginPath(); ctx.moveTo(880, 600); ctx.lineTo(940, 600); ctx.lineTo(1500, 1010); ctx.lineTo(1080, 1010); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(150,110,60,.35)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(905, 600); ctx.lineTo(1290, 1010); ctx.stroke(); }
    if (o.camp !== false) {
      const tents = [[300, 660, 60, 44], [430, 690, 72, 52], [620, 650, 54, 40], [760, 700, 80, 58], [1440, 660, 58, 42], [1580, 700, 74, 54], [1700, 650, 56, 40], [520, 760, 92, 66]];
      tents.sort((a, b) => a[1] - b[1]).forEach(([x, y, w, h], i) => MAR.rTent(ctx, x, y, w, h, ((i * 37) % 10) / 40));
      ctx.strokeStyle = 'rgba(240,232,214,.38)'; ctx.lineWidth = 14;
      for (const [sx, sy] of [[700, 690], [1520, 680]]) { ctx.beginPath(); for (let i = 0; i < 22; i++) { const yy = sy - i * 12, xx = sx - i * 2.6 + Math.sin(t * 1.2 - i * .35) * (2 + i * .7); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
    }
    if (o.figs) o.figs(ctx);
    MAR.dabs(ctx, 150, 990, 200, 70, '#8A8656', 40, 51); MAR.dabs(ctx, 1790, 995, 200, 64, '#7E7A4C', 40, 52);
    ctx.restore();
    ctx.save(); ctx.fillStyle = FR.red; ctx.beginPath(); ctx.rect(-1200, -1200, 4400, 3600); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
    MAR.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, FR.cream, 3, 301);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, 305);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, FR.ochre, 3, 309);
  }

  // ---- masa sahnesi (MAR.marcusDesk + MAR.cadir kopyası, eklerle) ----
  // o: br, gust, write, up, nod, lines, roll (rulo sarılır 0..1), rise (ayağa kalkış 0..1), hand (rulonun üstüne el 0..1), lk, door, figs (kapı önü figürleri, figürden önce)
  function seatedAt(ctx, t, o) {
    const x = o.x ?? 700, sS = 7.2, w = o.write || 0, up = o.up || 0, rise = o.rise || 0, lk = o.lk || MAR.LK_MAR;
    const D0 = x + 120, D1 = x + 500, DY = C_FL - 236;
    MAR.stool(ctx, x + 10, C_FL, 170, 176);
    const rr = E.io2(clamp(rise)), lean = Math.sin(clamp(rise) * PI) * .35;
    const px = lerp(x, x + 40, rr), py = lerp(C_FL - 196, C_FL - 48 * sS + 6, rr);
    const fM = { x: px, y: py, s: sS, dir: 1, sty: STY, lk, seed: 17, idle: .55, extra: rr < .5 ? MAR.drape(lk.himCol) : null,
      p: { torso: lerp(.3, .08, up) * (1 - rr) + lean + .04 * rr, neck: lerp(.22, -.02, up) * (1 - rr) + (o.nod || 0) * .5, head: lerp(.26, -.06, up) * (1 - rr) + (o.nod || 0), handN: o.handShape || 'fist', handF: 'fist', ankN: 0, ankF: 0, mouthFlat: true, ...(o.blink != null ? { blink: o.blink } : {}) },
      ik: { fN: [lerp(x + 170, x + 80, rr), C_FL - 3, 0], fF: [lerp(x + 130, x + 10, rr), C_FL - 3, 0] } };
    const wob = w * (Math.sin(t * 9.0) * 4 + Math.sin(t * 3.1) * 6); let pen = [lerp(x + 150, x + 205 + wob, w) - 40 * up, lerp(DY - 60, DY - 22 + Math.abs(Math.sin(t * 9)) * 3 * w, w) + 6 * up];
    if (o.penTo) pen = lerp2(pen, o.penTo[0], o.penTo[1]);
    let hN = pen, hF = [x + 140 - 10 * up, DY - 20];
    const rl = clamp(o.roll || 0), sx0 = x + 145, sx1 = o.closed ? x + 171 : lerp(x + 345, x + 170, E.io2(rl));
    if (o.hand != null) hN = lerp2(pen, [sx1 - 10, DY - 34], E.io2(clamp(o.hand)));
    if (o.rollHands) { hN = [Math.min(sx1 + 6, x + 250), DY - 30]; }
    if (rr > 0) { const { J, M } = joints(ctx, { ...fM, ik: { fN: fM.ik.fN, fF: fM.ik.fF } }), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip);
      hN = lerp2(hN, [hip[0] + 14, hip[1] + 20], rr); hF = lerp2(hF, [hip[0] - 4, hip[1] + 26], rr); void sh; }
    fM.ik.hN = hN; fM.ik.hF = hF;
    MAR.deskSide(ctx, D0, D1, DY, 236);
    // papirüs: açık kısım rl ile sarılır (sağ uç sola yuvarlanır)
    if (o.closed) MAR.scrollOnDesk(ctx, sx0, sx0 + 26, DY - 2, 0); else MAR.scrollOnDesk(ctx, sx0, sx1, DY - 2, clamp(o.lines ?? .5) * (1 - rl));
    if (o.onDesk) o.onDesk(ctx, D0, D1, DY);
    figure(ctx, fM);
    if (!o.noPen && rr < .3 && o.hand == null && !o.rollHands) { const tipY = pen[1] + lerp(10, 26, w); ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(pen[0] - 20, pen[1] - 34); ctx.lineTo(pen[0] + 10, tipY); ctx.stroke(); }
    ctx.fillStyle = '#3A2A20'; ctx.beginPath(); ctx.ellipse(D1 - 92, DY - 16, 16, 7, 0, 0, TAU); ctx.fill(); ctx.fillRect(D1 - 108, DY - 30, 32, 16); ctx.beginPath(); ctx.ellipse(D1 - 92, DY - 30, 16, 6, 0, 0, TAU); ctx.fillStyle = '#5A4434'; ctx.fill();
    return { D0, D1, DY, f: fM };
  }
  function tentScene(ctx, t, o = {}) {
    MAR.tentInterior(ctx, t, { FL: C_FL, eave: 360, door: o.door === false ? null : [1380, 1780], gust: o.gust || 0, mat: [520, 1300] });
    const lampX = 1150, lampY = C_FL - 236 - 30, br = o.br ?? 1;
    if (o.inDoor) o.inDoor(ctx);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lampX + 60, lampY - 40, 760, `rgba(255,214,150,${(.18 + .32 * br).toFixed(3)})`); ctx.restore();
    if (o.behind) o.behind(ctx);
    const R = seatedAt(ctx, t, o);
    MAR.oilLamp(ctx, lampX, lampY, 1.25, t, { br, gust: o.gust || 0, R: 200 });
    if (o.front) o.front(ctx, R);
    return R;
  }
  // kalemsiz kapalı yumruk ve yen (MAR.fistPen kopyası, kalem yok): uç orijinde, +x yene doğru
  function fist(ctx, p, a, k, o = {}) {
    ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(a); ctx.scale(k, k);
    const fill = STY.fill, ol = '#120C09', ln = STY.cut;
    const shape = (pts, f = fill, sm = .8) => { ctx.beginPath(); spline(ctx, pts, true, sm); ctx.fillStyle = f; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = ol; ctx.stroke(); };
    shape([[150, -16], [196, -16], [196, 40], [150, 44]]);
    if (o.open) shape([[40, 6], [52, -10], [90, -20], [130, -20], [158, -8], [166, 14], [160, 34], [140, 44], [100, 46], [60, 40], [20, 36], [-6, 28], [-4, 18], [30, 18]], fill, .7);
    else shape([[48, 10], [60, -14], [90, -28], [128, -26], [156, -12], [166, 12], [160, 38], [144, 54], [128, 50], [114, 60], [98, 56], [82, 60], [64, 50], [50, 32]], fill, .7);
    if (!o.open) { shape([[66, -12], [88, -30], [118, -32], [130, -22], [110, -12], [86, -4]]); ctx.strokeStyle = ln; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(70, 28); ctx.quadraticCurveTo(100, 38, 140, 30); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(1100, -96); ctx.lineTo(206, -40); ctx.quadraticCurveTo(186, -40, 184, -26);
    for (let i = 1; i <= 12; i++) { const u = i / 12; ctx.lineTo(184 + Math.sin(u * PI * 3) * 7 + u * 6, -26 + u * 98); }
    ctx.quadraticCurveTo(192, 84, 210, 84); ctx.lineTo(1100, 170); ctx.closePath();
    ctx.fillStyle = o.sleeve || '#4E3426'; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = ol; ctx.stroke();
    ctx.strokeStyle = ln; ctx.lineWidth = 2.4; ctx.lineCap = 'round';
    for (const [y0, y1] of [[-14, -50], [24, 30], [56, 110]]) { ctx.beginPath(); ctx.moveTo(214, y0); ctx.bezierCurveTo(360, y0 + 14, 600, y1 - 8, 1100, y1); ctx.stroke(); }
    ctx.restore();
  }
  window.s2cadir_K = { LK_CAS, LK_HAB, LK_SOL, LK_KOM, LK_DIO, LK_SNT, PURPLE, stand, walk, purpleCape, horse, rider, basket, chest, bundle, sealedBundle, couch, dust, eastPanel, RP, seatedAt, tentScene, fist };
  const K = window.s2cadir_K;

  // P032 · orta · D01 · Çadır: Marcus rulosunu sarar; kapı aralığına bakar
  //   'Peki'de el ruloya gider, 'yazan'da rulo sarılır; 'karşılaşınca'da baş kapıya kalkar; D01@ihanetle: kapı kanadı açılır, haberci gölgesi
  plan('P032', (ctx, st) => {
    const t = st.t, u = st.p, tI = PE('P032', 0), tY = Wd('D01', 'yazan'), tK = Wd('D01', 'karşılaşınca');
    baseT(ctx); camAt(ctx, lerp(1020, 1060, E.sine(u)), lerp(570, 555, E.sine(u)), lerp(1.04, 1.12, E.sine(u)));
    const gust = ramp(t, tI - .2, tI + .5, E.io2) * (1 - .5 * ramp(t, tI + .9, tI + 2.4, E.io2));
    const sh = ramp(t, tI, tI + .8, E.io2);
    K.tentScene(ctx, t, { gust, roll: lerp(.5, 1, ramp(t, tY - .3, tY + 1.4, E.io2)), rollHands: true, up: ramp(t, tK - .4, tK + .7, E.io2), lines: 1,
      inDoor: c => { if (sh <= 0) return; c.save(); c.beginPath(); c.rect(1400, 340, 360, 560); c.clip();
        MAR.castShadow(c, { x: 1600 - 40 * (1 - sh), y: 900 - 48 * 6.4, s: 6.4, dir: -1, lk: K.LK_HAB, p: { handN: 'flat', handF: 'flat' }, ik: { fN: [1570, 897, 0], fF: [1625, 897, 0] } }, { col: '#3A2418', a: .55 * sh, blur: 3 }); c.restore(); } });
  });

  // P040 · orta · E01 · Çadır: haberci kapıda; Marcus ayağa kalkar
  //   E01@haber: haberci içeri bir adım; 'Kısa'da Marcus kalemi bırakır, 'geliyor'da ayağa kalkar
  plan('P040', (ctx, st) => {
    const t = st.t, u = st.p, tH = PE('P040', 0), tG = Wd('E01', 'geliyor');
    baseT(ctx); camAt(ctx, lerp(1080, 1110, E.sine(u)), lerp(540, 520, E.sine(u)), lerp(1.06, 1.12, E.sine(u)));
    const step = ramp(t, tH - .1, tH + 1.0, E.io2), d = lerp(0, 120, step);
    K.tentScene(ctx, t, { up: ramp(t, st.at, st.at + .8, E.io2), rise: ramp(t, tG - .2, tG + 1.4, E.io2), lines: .8, write: 0,
      front: c => { K.walk(c, 1640 - d, C_FL, 6.6, t, -1, K.LK_HAB, { dist: d, stand: 1 - Math.sin(step * PI) * .9, p: { neck: .05, head: .06 } }); } });
  });

  // P042 · orta · E03 · Çadırın önü: iki asker örtülü bir sepetle gelir; Marcus kapıda başını çevirir
  //   E03@götürüyorlar: askerler yaklaşır; E03@dayanamıyor: Marcus başını çevirir; E03@gömülmesini: el işareti (kol bükük, avuç aşağı); askerler geri döner
  function frontOfTent(ctx, t) {
    const g = ctx.createLinearGradient(0, -200, 0, 620); g.addColorStop(0, '#B9C6C6'); g.addColorStop(1, '#E6DAB8'); ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1100);
    ctx.fillStyle = '#A9AE94'; ctx.beginPath(); spline(ctx, [[-400, 470], [300, 430], [900, 455], [1500, 425], [2400, 450]], false, .8); ctx.lineTo(2400, 560); ctx.lineTo(-400, 560); ctx.fill();
    ctx.fillStyle = '#A9B9BA'; ctx.fillRect(-400, 520, 2800, 70);
    ctx.strokeStyle = 'rgba(244,240,226,.7)'; ctx.lineWidth = 3; for (let i = 0; i < 12; i++) { const yy = 530 + (i % 4) * 14, xx = ((i * 233 + t * 30) % 2700) - 400; ctx.beginPath(); ctx.moveTo(xx, yy); ctx.lineTo(xx + 70, yy); ctx.stroke(); }
    ctx.fillStyle = '#CDB47E'; ctx.fillRect(-400, 588, 2800, 900);
    ctx.fillStyle = '#6A5038'; for (let x = -380; x < 2400; x += 18) { const hh = 52 + noise1(x * .2, 9) * 6; ctx.beginPath(); ctx.moveTo(x - 7, 640); ctx.lineTo(x - 7, 640 - hh); ctx.lineTo(x, 630 - hh); ctx.lineTo(x + 7, 640 - hh); ctx.lineTo(x + 7, 640); ctx.fill(); }
    MAR.rTent(ctx, 1180, 690, 120, 84, .1); MAR.rTent(ctx, 1560, 660, 90, 62, .2);
    MAR.pennant(ctx, 1460, 700, 260, t);
    ctx.fillStyle = '#C6AA74'; ctx.fillRect(-400, 860, 2800, 600);
    // Marcus'un çadırı (solda, büyük): alın üçgeni, açık kapı (içi gölge, kırmızı değil)
    ctx.fillStyle = TN.cD; ctx.beginPath(); ctx.moveTo(-300, 900); ctx.lineTo(260, 160); ctx.lineTo(820, 900); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = TN.seam; ctx.lineWidth = 3; for (const u of [.3, .6]) { ctx.beginPath(); ctx.moveTo(260, 160); ctx.lineTo(lerp(-300, 820, u), 900); ctx.stroke(); }
    ctx.fillStyle = '#8A6E4A'; ctx.beginPath(); ctx.moveTo(140, 900); ctx.lineTo(260, 430); ctx.lineTo(420, 900); ctx.closePath(); ctx.fill();
    ctx.fillStyle = TN.c; ctx.beginPath(); ctx.moveTo(120, 900); ctx.quadraticCurveTo(170, 640, 262, 420); ctx.lineTo(220, 900); ctx.fill();
    ctx.beginPath(); ctx.moveTo(440, 900); ctx.quadraticCurveTo(360, 640, 262, 420); ctx.lineTo(360, 900); ctx.fill();
  }
  plan('P042', (ctx, st) => {
    const t = st.t, u = st.p, tG = PE('P042', 0), tD = PE('P042', 1), tM = PE('P042', 2), tB = Wd('E03', 'Başını');
    baseT(ctx); camAt(ctx, lerp(900, 940, E.sine(u)), lerp(560, 575, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
    frontOfTent(ctx, t);
    const GY = 960;
    // askerler: sağdan gelir, Marcus'tan uzakta durur (yaklaşmadan), işaretle geri döner
    const ap = ramp(t, tB - .2, tM + .6, E.lin), back = ramp(t, tM + .6, st.end, E.lin);
    const turnBack = t > tM + .6;
    const dA = lerp(0, 620, ap) - (turnBack ? lerp(0, 0, 0) : 0), stopA = clamp((t - (tM)) / .6);
    [[0, 1760, 31, true], [1, 2010, 33, false]].forEach(([i, x0, sd, carry]) => {
      const dist = turnBack ? 620 - back * 700 : dA, x = x0 - dist + (turnBack ? 0 : 0);
      const xx = turnBack ? x0 - 620 + back * 320 : x;
      const dir = turnBack ? 1 : -1, s = 4.4;
      const st0 = turnBack ? 0 : (t > tM - .2 ? clamp((t - tM + .2) / .5) : 0);
      const hold = carry ? { hands: true } : null;
      let hp = null;
      K.walk(ctx, xx, GY, s, t, dir, K.LK_SOL, { dist: turnBack ? back * 320 : dist, stand: st0, seed: sd, onJoints: (J, M) => { hp = jointPt(ctx, M, J.shoulder); },
        ik: hold ? { hN: [xx + dir * 15 * s, GY - 64 * s], hF: [xx + dir * 12 * s, GY - 62 * s] } : undefined, p: { neck: .04 } });
      if (carry) K.basket(ctx, xx + dir * 17 * s, GY - 52 * s, 1.0);
      void hp; void i;
    });
    // Marcus kapıda (ayakta, sağa bakar): 'dayanamıyor'da başını öbür yana çevirir; 'gömülmesini'de el işareti: dirsek bükük, avuç aşağı, bel hizasında
    const turn = ramp(t, tD - .2, tD + .7, E.io2), sig = ramp(t, tM - .2, tM + .5, E.io2) * (1 - ramp(t, tM + 2.2, tM + 3, E.io2));
    K.stand(ctx, { x: 300, gy: GY, s: 5.6, dir: 1, lk: MAR.LK_MAR, seed: 17, p: { handN: sig > .3 ? 'press' : 'flat', wrN: lerp(0, -.5, sig), headBack: turn > .5, headBackA: .25, neck: .08 + .18 * Math.sin(turn * PI) + .1 * turn, head: .06 + .1 * turn },
      hands: (sh) => [lerp2([sh[0] + 3 * 5.6, sh[1] + 30 * 5.6], [sh[0] + 12 * 5.6, sh[1] + 19 * 5.6], sig), [sh[0] - 2 * 5.6, sh[1] + 29 * 5.6]] });
  }, { mb: 4 });

  // P043 · yakın · E04 · Marcus masada, yalnız; kandil; defter kapalı (bedel anı)
  //   'Bence'de baş eğik durur; E04@bedeli: kandil alevi küçülür; 'hazırlanan'da baş daha da iner; E04@alındı: el kapalı rulonun üstüne; 'bilmemek'te gözler kapanır
  plan('P043', (ctx, st) => {
    const t = st.t, u = st.p, tB = PE('P043', 0), tA = PE('P043', 1), tH = Wd('E04', 'hazırlanan'), tBm = Wd('E04', 'bilmemek');
    baseT(ctx); camAt(ctx, lerp(900, 930, E.sine(u)), lerp(560, 575, E.sine(u)), lerp(1.75, 1.85, E.sine(u)));
    const br = 1 - .55 * ramp(t, tB - .1, tB + 1.4, E.io2);
    const nod = .05 + .1 * ramp(t, tH - .2, tH + 1.5, E.io2);
    const R = K.tentScene(ctx, t, { door: false, br, closed: true, noPen: true, write: 0, up: 0, nod, hand: ramp(t, tA - .3, tA + .9, E.io2) * 1, handShape: 'press', blink: ramp(t, tBm - .1, tBm + .5, E.io2) });
    void R;
  });

  // P044 · geniş · E05 · Askerler bir sandık getirir; sandık açılır: bağlı yazılar
  //   'Sonra'da iki asker sandığı kapıdan getirir, sehpaya koyar; E05@sandıklarında: kapak açılır; 'yazılar'da asker bir demet alır; E05@getiriliyor: demet masaya konur
  plan('P044', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P044', 0), tG = PE('P044', 1), tY = Wd('E05', 'yazılar');
    baseT(ctx); camAt(ctx, lerp(980, 1000, E.sine(u)), lerp(560, 580, E.sine(u)), lerp(.94, .98, E.sine(u)));
    const cin = ramp(t, st.at, tS - .4, E.lin), lid = ramp(t, tS - .1, tS + .8, E.io2), pick = ramp(t, tY - .4, tY + .5, E.io2), put = ramp(t, tY + .5, tG + .4, E.io2);
    const s = 6.2, CY = C_FL + 40, cx = lerp(1780, 1330, cin), K2 = 1.6, cyB = CY - 190, HB = 1.0;
    K.tentScene(ctx, t, { up: ramp(t, tS - .5, tS + .4, E.io2), write: 0, lines: .7,
      onDesk: (c, D0, D1, DY) => { if (put >= 1) K.bundle(c, 1110, DY - 22, HB, 0); },
      front: c => {
        // sehpa (iki ayak, düz tabla; çapraz yok)
        c.fillStyle = '#5A4030'; c.fillRect(1330 - 130, cyB, 260, 16); for (const lx of [1330 - 118, 1330 + 98]) c.fillRect(lx, cyB + 14, 20, CY - cyB - 14);
        const walking = cin < 1, d = cin * 450, bob = walking ? Math.abs(Math.sin(d / (34 * s) * PI)) * 4 : 0;
        const ch = K.chest(c, cx, cyB - bob, K2, lid, { taken: pick > .5 });
        // B (sağ uç): taşır, sonra kapağı açar (eli kapağın ön kenarında, kol bükük)
        const bx = cx + 150;
        K.walk(c, bx, CY, s, t, -1, K.LK_SOL, { dist: d, stand: walking ? 0 : 1, seed: 41, p: { neck: .05 },
          ik: walking || lid <= 0 ? { hN: ch.hR, hF: add(ch.hR, [6, -4]) } : { hN: lerp2(ch.hR, [cx + 90, cyB - 160], Math.sin(lid * PI)), hF: add(ch.hR, [6, -4]) } });
        // A (sol uç): taşır; sonra döner, demeti alıp masaya koyar
        const ax = cx - 150, face = pick > 0 && put < .5 ? 1 : -1;
        let hA = ch.hL;
        if (!walking && pick > 0) { const inC = [cx - 40, cyB - 130], desk = [1150, C_FL - 290]; hA = put > 0 ? lerp2(inC, desk, E.io2(put)) : lerp2(ch.hL, inC, pick); }
        K.walk(c, ax, CY, s, t, face, K.LK_SOL, { dist: face > 0 ? 0 : d, stand: walking ? 0 : 1, seed: 43, p: { neck: .05 }, ik: { hN: hA, hF: add(hA, [-face * 8, 4]) } });
        if (!walking && pick > .5 && put < 1) K.bundle(c, hA[0], hA[1] + 6, HB, 0);
      } });
  }, { mb: 4 });
})();
