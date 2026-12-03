// ATINA seti, SAHİP-3: P054, P055. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: MAR.* (lib/marcus.js).
// Bu dosya s3 dosyalarının ilki (film.html sırası): SAHİP-3'ün ortak yardımcıları burada, tek önekli nesnede: window.s3m.
// Öteki s3 dosyaları ona çizim anında (geç) erişir: const O = new Proxy({}, { get: (_, k) => window.s3m[k] }).
// Bütün figürlerde göz küçük ve sıcak (eyeLine, eyeS .75), beyaz akı yok; saç kısa bukle ya da düz; kollar bükük.
'use strict';
(() => {
  const F = MAR.FR, STY = MAR.STY_FR, O = (window.s3m = {});
  // ── görünümler ──
  const EYE = { eyeS: .75, eyeLine: '#B8833F', bfHair: '#17100C', noBand: true, noCurls: true };
  O.EYE = EYE;
  // Commodus: genç, sakalsız, kısa DÜZ saç (alna inen kısa kâkül; bukle yok). Kendi çizimimiz; oyuncu benzerliği yok.
  const HAIR_COM = [[4.4, -9.8], [5.0, -11.0], [3.8, -12.9], [1.0, -14.1], [-2.4, -14.0], [-5.2, -12.4], [-6.7, -9.8], [-6.9, -6.8], [-6.3, -4.4], [-5.2, -4.0], [-4.3, -5.4], [-3.3, -7.2], [-1.6, -8.5], [.6, -8.7], [1.9, -9.2], [3.2, -9.0]];
  O.LK_COM = { ...EYE, hairPts: HAIR_COM, garment: 'robe', himation: true, robeCol: '#3A2A26', himCol: '#5E3424', noHemBand: true };
  O.LK_COM_S = { ...EYE, hairPts: HAIR_COM, garment: 'short', khiton: { col: '#3E2A22', edge: 1.1 }, noBelt: true, cape: true };
  O.LK_MAR = MAR.LK_MAR;
  O.LK_MAR_S = { ...MAR.LK_MAR, garment: 'short', khiton: { col: '#3A2A22', edge: 1.1 }, himation: false, noBelt: true, cape: true };
  // hocalar / dinleyiciler / tarihçiler: saç ense hizasında (bukleli kenar) ya da kısa düz; sakallar farklı
  O.LK_T = [
    { ...EYE, hair: 'nape', hairPts: HAIR_RF_N, beard: 'pointed', garment: 'robe', himation: true, robeCol: '#33302A', himCol: '#4A3A2C', noHemBand: true },
    { ...EYE, hairPts: HAIR_MOD, beard: 'short', garment: 'robe', himation: true, robeCol: '#3A2C26', himCol: '#3E3A30', noHemBand: true },
    { ...EYE, old: true, hairPts: HAIR_BALD, beard: 'long', garment: 'robe', himation: true, robeCol: '#2E2A26', himCol: '#4E3426', noHemBand: true },
    { ...EYE, hair: 'nape', hairPts: HAIR_RF_N, beard: 'full', garment: 'robe', himation: true, robeCol: '#3A3026', himCol: '#55603F', noHemBand: true },
  ];
  // genç (öğrenci, kalabalıktaki genç): sakalsız, kısa düz saç
  O.LK_Y = (k = 0) => ({ ...EYE, hairPts: k % 2 ? HAIR_MOD : HAIR_COM, garment: 'short', khiton: { col: ['#3E2E24', '#4A4034', '#3A3428'][k % 3], edge: 1.1 }, noBelt: true });
  O.LK_SOL = { ...EYE, ...MAR.LK_SOL };
  O.flat = (p = {}) => ({ handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p });
  // ── ayakta figür: tabanlar zeminde (y = taban çizgisi); el hedefleri sonra (O.hands) ──
  O.stand = (x, y, s, dir, lk, seed, p = {}, o = {}) => ({ x, y: y - 48 * s + 4, s, dir, sty: o.sty || STY, lk, seed, idle: o.idle ?? .5, extra: o.extra, still: o.still,
    p: O.flat(p), ik: { fN: [x + 4 * s * dir, y - 3, 0], fF: [x - 4 * s * dir, y - 3, 0] } });
  // oturan figür (tabure/kürsü): leğen oturak yüksekliğinde, ayaklar dizin önünde yerde. sit 0..1: ayaktan oturuşa
  O.seat = (x, y, s, dir, lk, seed, p = {}, o = {}) => {
    const k = E.io2(clamp(o.sit ?? 1)), py = lerp(y - 48 * s + 4, y - 22 * s, k), px = x + lerp(6, 0, k) * s * dir;
    return { x: px, y: py, s, dir, sty: o.sty || STY, lk, seed, idle: o.idle ?? .5, extra: o.extra,
      p: O.flat({ torso: lerp(0, .12, k), ...p }), ik: { fN: [x + lerp(10, 20, k) * s * dir, y - 3, 0], fF: [x + lerp(2, 15, k) * s * dir, y - 3, 0] } };
  };
  // el hedefleri leğen/omuz göreli (birim = figür ölçeği). hN, hF: [ileri, aşağı]
  O.hands = (ctx, f, hN, hF) => {
    const { J, M } = joints(ctx, f), hip = jointPt(ctx, M, J.hip), sh = jointPt(ctx, M, J.shoulder), s = f.s, d = f.dir;
    const P = q => q.from === 'sh' ? [sh[0] + q[0] * s * d, sh[1] + q[1] * s] : [hip[0] + q[0] * s * d, hip[1] + q[1] * s];
    f.ik = { ...f.ik, hN: P(hN), hF: P(hF) }; return f;
  };
  O.sh = (a, b) => Object.assign([a, b], { from: 'sh' });
  O.fig = (ctx, f) => figure(ctx, f);
  // düz zeminde yürüyen figür (ayak kaymaz)
  O.walk = (ctx, x, y, s, t, dir, o = {}) => walkScene(ctx, null, x, s, t, dir, { ground: groundOf(() => y), noCam: true, sty: STY, stripe: 0, ...o, p: { mouthFlat: true, handN: 'flat', handF: 'flat', ...(o.p || {}) } });
  // miğfer: motorun tepeliğindeki ışınsal kazıma büyük boyda hale okunabilir → üstüne tek parça dolu sorguç (Seneca s3 dersi)
  O.plume = (ctx, f) => {
    const { J, M } = joints(ctx, f), P = q => headPt(ctx, J, M, q, 1);
    const pts = [[4.8, -16.4], [2.0, -19.6], [-2.4, -20.8], [-7.0, -19.6], [-10.6, -16.1], [-12.0, -11.4], [-12.4, -7.2], [-10.4, -7.6], [-9.7, -11.4], [-8.0, -14.6], [-5.0, -16.6], [-1.4, -17.0], [2.2, -16.2]].map(P);
    ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .9); ctx.fillStyle = '#4E1A12'; ctx.fill(); ctx.lineWidth = Math.max(1.2, f.s * .35); ctx.strokeStyle = '#1A0E08'; ctx.stroke(); ctx.restore();
  };
  // ── fresk zemini ──
  O.room = (ctx, key, o = {}) => { MAR.frescoWall(ctx, key, { dado: o.dado ?? 760, base: o.base ?? 860, top: o.top ?? 110, phase: o.phase ?? 0, mod: o.mod }); MAR.mosaicFloor(ctx, o.base ?? 860, 1200, o.seed ?? 5); };
  O.warm = (ctx, x, y, r, a = .4) => { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, x, y, r, `rgba(255,214,150,${a.toFixed(3)})`); ctx.restore(); };
  // çerçeveli pano (pinaks): içini draw çizer (klipli)
  O.panel = (ctx, x, y, w, h, draw, o = {}) => {
    ctx.save(); ctx.fillStyle = 'rgba(40,20,10,.22)'; ctx.fillRect(x + 8, y + 10, w, h); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); draw(ctx); ctx.restore();
    MAR.frameLines(ctx, x, y, w, h, 0, o.frame || F.blackL, o.lw || 5, 31); MAR.frameLines(ctx, x, y, w, h, -9, o.outer || F.cream, 3, 37);
  };
  // ── kandil (MAR.oilLamp gövdesi; alev k 0..1 söner, smoke 0..1 sönünce ince duman) ──
  O.lamp = (ctx, x, y, s, t, k = 1, o = {}) => {
    if (k > .55 && !o.small) { MAR.oilLamp(ctx, x, y, s, t, { br: (k - .55) / .45, gust: o.gust || 0, R: o.R || 220 }); return; }
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = '#7E4E30'; ctx.beginPath(); ctx.ellipse(0, 0, 34, 13, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#9A6440'; ctx.beginPath(); ctx.ellipse(0, -4, 30, 9, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#5A341E'; ctx.beginPath(); ctx.ellipse(-2, -5, 7, 3, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#8A5634'; ctx.beginPath(); ctx.moveTo(24, -8); ctx.quadraticCurveTo(44, -10, 52, -6); ctx.quadraticCurveTo(54, 2, 46, 3); ctx.quadraticCurveTo(34, 4, 24, 6); ctx.fill();
    ctx.beginPath(); ctx.moveTo(-30, -6); ctx.quadraticCurveTo(-46, -12, -44, -2); ctx.quadraticCurveTo(-40, 4, -30, 2); ctx.fill();
    const fx = 50, fy = -8, kk = clamp(k / .55), fh = (22 + Math.sin(t * 11) * 3 + Math.sin(t * 6.7) * 2.4) * .5 * kk;
    if (kk > .02) {
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, fx, fy - fh * .5, (40 + 120 * kk), `rgba(255,196,110,${(.26 * kk).toFixed(3)})`); ctx.restore();
      ctx.fillStyle = MAR.LAMP.flame; ctx.beginPath(); ctx.moveTo(fx - 3.5, fy); ctx.quadraticCurveTo(fx - 5, fy - fh * .55, fx + Math.sin(t * 2.3) * 2, fy - fh); ctx.quadraticCurveTo(fx + 5, fy - fh * .5, fx + 3.5, fy); ctx.fill();
      ctx.fillStyle = MAR.LAMP.core; ctx.beginPath(); ctx.ellipse(fx, fy - fh * .28, 2 * kk + .5, 4 * kk + .6, 0, 0, TAU); ctx.fill();
    } else { ctx.fillStyle = '#5A2A14'; ctx.beginPath(); ctx.ellipse(fx, fy - 1, 2.2, 1.6, 0, 0, TAU); ctx.fill(); }
    const sm = o.smoke ?? (1 - kk) * .8;
    if (sm > 0) { ctx.strokeStyle = `rgba(110,96,84,${(.45 * sm).toFixed(3)})`; ctx.lineWidth = 2.4; ctx.lineCap = 'round'; ctx.beginPath();
      for (let i = 0; i < 22; i++) { const yy = fy - 4 - i * 6, xx = fx + Math.sin(t * 1.4 - i * .45) * (1 + i * .6); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
    ctx.restore();
  };
  // ── okunaksız yazı izi (künye düzeyinde): harf benzeri kısa fırça vuruşları; okunur kelime yok ──
  O.glyphRow = (ctx, x, y, h, n, seed, col = 'rgba(42,26,16,.75)', p = 1, lw = .12) => {
    const r = rng(seed); ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = Math.max(.8, h * lw); ctx.lineCap = 'round'; ctx.beginPath();
    let cx = x; const m = Math.ceil(n * clamp(p));
    for (let i = 0; i < m; i++) {
      if (r() < .16) { cx += h * .7; continue; }
      const w = h * (.45 + r() * .35), k = Math.floor(r() * 6);
      if (k === 0) { ctx.moveTo(cx, y - h / 2); ctx.lineTo(cx, y + h / 2); }
      else if (k === 1) { ctx.moveTo(cx, y + h / 2); ctx.lineTo(cx + w / 2, y - h / 2); ctx.lineTo(cx + w, y + h / 2); }
      else if (k === 2) { ctx.moveTo(cx + w, y - h / 2); ctx.quadraticCurveTo(cx - w * .3, y, cx + w, y + h / 2); }
      else if (k === 3) { ctx.moveTo(cx, y + h / 2); ctx.lineTo(cx, y - h / 2); ctx.lineTo(cx + w, y + h / 2); ctx.lineTo(cx + w, y - h / 2); }
      else if (k === 4) { ctx.moveTo(cx, y - h / 2); ctx.lineTo(cx + w / 2, y + h / 2); ctx.lineTo(cx + w, y - h / 2); }
      else { ctx.moveTo(cx + w * .5, y - h / 2); ctx.lineTo(cx + w * .5, y + h / 2); ctx.moveTo(cx, y - h / 2); ctx.lineTo(cx + w, y - h / 2); ctx.lineTo(cx + w * .2, y + h / 2); }
      cx += w + h * .25;
    }
    ctx.stroke(); ctx.restore(); return cx;
  };
  // ── yatan figür (sırtüstü, baş solda, dir 1; Seneca s3 kalıbı): örtü göğüsten dizin altına (kefen okunmasın); baş, kol, ayak açık ──
  O.lying = (f0, o = {}) => ({ ...f0, lk: { ...f0.lk, garment: 'short', khiton: { col: f0.lk.robeCol || '#3A2A22', edge: 1.1 }, himation: false, cape: false },
    p: O.flat({ torso: -1.05 + (o.sit || 0), neck: .55 + (o.up || 0), head: .25 + (o.nod || 0), hipN: 1.95, knN: 1.15, hipF: 1.62, knF: .1, ankN: -.2, ankF: .3, ...(o.p || {}) }) });
  O.blanket = (ctx, f, col = '#55603F') => {
    const { J, M } = joints(ctx, f), L = q => jointPt(ctx, M, q), T = J.T, tq = q => L(rot(q, T));
    const kn = L(J.LN.knee), kf = L(J.LF.knee), aN = L(J.LN.ank), aF = L(J.LF.ank), u = f.s;
    const sN = lerp2(kn, aN, .42), sF = lerp2(kf, aF, .55);
    const pts = [tq([-7.5, -20.5]), tq([8.5, -20]), tq([9.5, -8]), [kn[0] - 2 * u, kn[1] - 3.2 * u], [kn[0] + 2.4 * u, kn[1] - 2.2 * u], [sN[0] + 3 * u, sN[1] - 1.5 * u], [sN[0] + 3.6 * u, sN[1] + 4 * u], [sF[0] + 3 * u, sF[1] + 2.5 * u], [sF[0] - 1, sF[1] + 5 * u], [lerp(kf[0], L(J.hip)[0], .5), L(J.hip)[1] + 6 * u], tq([-9, 4]), tq([-9, -10])];
    ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .7); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = Math.max(2, .35 * u); ctx.strokeStyle = '#120C09'; ctx.stroke(); ctx.clip();
    ctx.strokeStyle = STY.cut; ctx.globalAlpha *= .7; ctx.lineWidth = Math.max(1.2, .2 * u); ctx.lineCap = 'round';
    for (let i = 0; i < 6; i++) { const a = lerp2(tq([6, -18]), tq([-6, 2]), i / 6), b = lerp2([kn[0], kn[1] - 2 * u], [sF[0], sF[1] + 3 * u], i / 6), m = lerp2(a, b, .5); ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo(m[0] + (i % 2 ? 1 : -1) * u, m[1] + u, ...b); ctx.stroke(); }
    ctx.restore();
  };
  O.armOver = (ctx, f, side = 'N', wU = 8.5) => {
    const T = ctx.getTransform(), lx = layer('s3arm'); lx.setTransform(T); figure(lx, f);
    const { J, M } = joints(ctx, f), A = J['A' + side], sh = jointPt(ctx, M, lerp2(J.shoulder, A.elb, .3)), el = jointPt(ctx, M, A.elb), wr = jointPt(ctx, M, A.wr), hd = jointPt(ctx, M, add(A.wr, scl([Math.sin(A.haA), Math.cos(A.haA)], 8)));
    lx.globalCompositeOperation = 'destination-in'; lx.lineCap = 'round'; lx.lineJoin = 'round'; lx.lineWidth = wU * f.s; lx.strokeStyle = '#000';
    lx.beginPath(); lx.moveTo(...sh); lx.lineTo(...el); lx.lineTo(...wr); lx.lineTo(...hd); lx.stroke();
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3arm, 0, 0); ctx.restore();
  };
  // yatak (kamp yatağı, yandan): çerçeve, iki ayak, yastık, şilte. Kefen/tabut okunmasın: açık ahşap, ayaklar görünür
  O.bed = (ctx, x0, x1, y, o = {}) => {
    ctx.fillStyle = '#5A4030'; ctx.fillRect(x0, y, x1 - x0, 22);
    ctx.fillStyle = '#4A3426'; for (const lx of [x0 + 16, x1 - 40]) ctx.fillRect(lx, y + 18, 24, o.leg ?? 90);
    ctx.fillStyle = '#B9A26C'; ctx.beginPath(); ctx.moveTo(x0 - 6, y + 2); ctx.lineTo(x1 + 6, y + 2); ctx.quadraticCurveTo(x1 + 10, y - 26, x1 - 10, y - 30); ctx.lineTo(x0 + 10, y - 30); ctx.quadraticCurveTo(x0 - 10, y - 26, x0 - 6, y + 2); ctx.fill();
    { const px = x0 + (o.pillow ?? 90), py = y - (o.ph ?? 44), pr = Math.min(o.pr ?? 30, 40); ctx.fillStyle = '#C9B48A'; ctx.beginPath(); ctx.roundRect(px - 100, py - pr * .7, 200, pr * 1.6, 14); ctx.fill(); }  // K4 (Fable [2]): konturlu elips başın arkasında hale okunuyordu; köşeli, konturuz yastık
  };
  // ── Atina panosu (fresk): gök, Hymettos, Akropolis kayası ve Parthenon, önde stoa; yürüyen küçük figürler ──
  O.ATH = { x0: 70, y0: 50, x1: 1850, y1: 1000 };
  O.athens = (ctx, t, o = {}) => {
    const { x0, y0, x1, y1 } = o.R || O.ATH, fade = o.fade || 0;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const g = ctx.createLinearGradient(0, y0, 0, 560); g.addColorStop(0, '#B9C6C6'); g.addColorStop(.7, '#E3D9BE'); g.addColorStop(1, '#EBDCB4'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    const r = rng(81); ctx.fillStyle = 'rgba(246,240,226,.6)';
    for (let i = 0; i < 6; i++) { const cx = ((r() * 2200 + t * (5 + r() * 4)) % 2200) - 140, cy = 130 + r() * 180; ctx.beginPath(); ctx.ellipse(cx, cy, 120 + r() * 110, 11 + r() * 8, 0, 0, TAU); ctx.fill(); }
    // Hymettos (uzak, mavi-gri) ve ova
    ctx.fillStyle = '#A7AE9C'; ctx.beginPath(); spline(ctx, [[0, 520], [260, 450], [520, 420], [820, 470], [1150, 430], [1500, 400], [1960, 470]], false, .8); ctx.lineTo(1960, 700); ctx.lineTo(0, 700); ctx.fill();
    ctx.fillStyle = '#CDBB8A'; ctx.fillRect(x0, 560, x1 - x0, 300);
    MAR.dabs(ctx, 520, 600, 420, 30, '#7F8C63', 90, 82, .8); MAR.dabs(ctx, 1500, 610, 300, 26, '#7F8C63', 60, 83, .8);
    // Akropolis kayası (okra-gri masa), üstünde Parthenon (sütun dizisi + alınlık; tek dikey + tek yatay kesişmesi yok)
    ctx.fillStyle = '#B79D6E'; ctx.beginPath(); ctx.moveTo(1020, 620); ctx.lineTo(1080, 470); ctx.lineTo(1150, 440); ctx.lineTo(1560, 438); ctx.lineTo(1640, 470); ctx.lineTo(1710, 620); ctx.closePath(); ctx.fill();
    ctx.fillStyle = 'rgba(110,84,52,.35)'; ctx.beginPath(); ctx.moveTo(1080, 470); ctx.lineTo(1120, 620); ctx.lineTo(1020, 620); ctx.fill();
    const px = 1220, py = 438, pw = 300;
    ctx.fillStyle = '#E8DCC0'; ctx.fillRect(px - 8, py - 6, pw + 16, 8);
    for (let i = 0; i < 9; i++) ctx.fillRect(px + i * pw / 8 - 5, py - 84, 10, 80);
    ctx.fillRect(px - 10, py - 100, pw + 20, 18);
    ctx.beginPath(); ctx.moveTo(px - 12, py - 100); ctx.lineTo(px + pw / 2, py - 136); ctx.lineTo(px + pw + 12, py - 100); ctx.closePath(); ctx.fill();
    ctx.fillStyle = 'rgba(120,96,64,.4)'; for (let i = 0; i < 8; i++) ctx.fillRect(px + i * pw / 8 + 5, py - 82, pw / 8 - 10, 76);
    // stoa (ön plan, solda): uzun sütun dizisi, dam, arkasında gölge; zemin taş
    const sy = o.stoaY ?? 880, sx0 = 120, sx1 = 1180;
    ctx.fillStyle = '#C9B48A'; ctx.fillRect(x0, sy, x1 - x0, y1 - sy);
    ctx.fillStyle = 'rgba(110,80,50,.28)'; ctx.fillRect(sx0, sy - 300, sx1 - sx0, 300);
    ctx.fillStyle = '#E9DEC4'; ctx.fillRect(sx0 - 20, sy - 330, sx1 - sx0 + 40, 38);
    ctx.fillStyle = F.redD; ctx.beginPath(); ctx.moveTo(sx0 - 30, sy - 330); ctx.lineTo(sx1 + 30, sy - 330); ctx.lineTo(sx1 + 10, sy - 362); ctx.lineTo(sx0 - 10, sy - 362); ctx.closePath(); ctx.fill();
    if (o.walkers) o.walkers(ctx, sy);
    ctx.fillStyle = '#E9DEC4'; for (let i = 0; i <= 12; i++) { const cx = sx0 + i * (sx1 - sx0) / 12; ctx.fillRect(cx - 9, sy - 292, 18, 292); ctx.fillStyle = 'rgba(120,90,60,.35)'; ctx.fillRect(cx + 3, sy - 292, 6, 292); ctx.fillStyle = '#E9DEC4'; }
    ctx.fillRect(sx0 - 24, sy - 6, sx1 - sx0 + 48, 14);
    MAR.cypressF(ctx, 1290, sy + 10, 360, '#46523A'); MAR.cypressF(ctx, 1360, sy + 10, 260, '#55603F'); MAR.dabs(ctx, 1700, sy + 40, 200, 70, '#55603F', 50, 84);
    if (fade > 0) { ctx.fillStyle = `rgba(226,214,186,${(.62 * fade).toFixed(3)})`; ctx.fillRect(x0, y0, x1 - x0, y1 - y0); }
    ctx.restore();
    if (o.frame !== false) {
      ctx.save(); ctx.fillStyle = o.surround || F.ochre; ctx.beginPath(); ctx.rect(-900, -900, 3800, 2900); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
      MAR.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, F.cream, 3, 301);
      MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, F.blackL, 5, 305); MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, F.redD, 3, 309);
    }
  };
  // Peripatos: yürüyen hoca ve iki öğrenci (aynı yöne, aralıklı; değmez)
  O.peripatos = (ctx, x, y, s, t, o = {}) => {
    const lkH = O.LK_T[3];
    O.walk(ctx, x - 62 * s, y, s * .94, t + .37, 1, { lk: O.LK_Y(1), seed: 501, p: { head: -.06 } });
    O.walk(ctx, x - 30 * s, y, s * .96, t + .81, 1, { lk: O.LK_Y(0), seed: 502, p: { head: .04 } });
    O.walk(ctx, x, y, s, t, 1, { lk: lkH, seed: 503, extra: MAR.drape ? undefined : undefined, p: { head: (o.turn || 0) * -.1 } });
  };

  // P054 · geniş · F01 · Atina (fresk panosu): Akropolis silueti, stoa
  //   F01@Atina: kamera stoaya iter. İlk saniyeden bulutlar ve stoada küçük yürüyenler.
  plan('P054', (ctx, st) => {
    const t = st.t, tA = PE('P054', 0), push = ramp(t, tA - .3, st.end + .4, E.io2);
    baseT(ctx); camAt(ctx, lerp(960, 640, push), lerp(530, 690, push), lerp(.96, 1.42, push) + .02 * E.sine(st.p));
    O.athens(ctx, t, { walkers: (c, sy) => { O.walk(c, 260 + (t - st.at) * 34, sy, 1.9, t, 1, { lk: O.LK_T[0], seed: 541 }); O.walk(c, 860 - (t - st.at) * 28, sy, 1.8, t + .5, -1, { lk: O.LK_Y(2), seed: 542 }); } });
  });

  // P055 · orta · F02 · Dört kürsü: biri Peripatos (yürüyen hoca ve öğrenciler)
  //   (ara) 'felsefe'de kamera kürsülerin üstünden kayar. F02@hocalar: üç kürsüye birer hoca oturur (sırayla).
  //   F02@Aristoteles: dördüncü kürsü boş kalır; yürüyen hoca ve iki öğrenci önden geçer.
  const FL5 = 860;
  const cathedra = (ctx, x, y, s, dir) => { // yandan kürsü: oturak, kavisli arkalık (arkada), iki ayak
    const k = s / 6;
    ctx.save(); ctx.translate(x, y); ctx.scale(k * dir, k);
    ctx.fillStyle = '#5A4030'; ctx.beginPath(); ctx.moveTo(-56, -132); ctx.quadraticCurveTo(-92, -230, -70, -300); ctx.lineTo(-52, -298); ctx.quadraticCurveTo(-70, -228, -36, -132); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#4A3426'; ctx.fillRect(-60, -138, 140, 18); ctx.fillRect(-54, -122, 16, 122); ctx.fillRect(58, -122, 16, 122); ctx.fillRect(-50, -40, 120, 8);
    ctx.fillStyle = '#7F8C63'; ctx.fillRect(-64, -150, 148, 14);
    ctx.restore();
  };
  plan('P055', (ctx, st) => {
    const t = st.t, tH = PE('P055', 0), tAr = PE('P055', 1), tF = Wd('F02', 'felsefe');
    const k = ramp(t, tF - .2, tAr + .4, E.io2);
    baseT(ctx); camAt(ctx, lerp(760, 880, k), lerp(640, 660, k), lerp(1.36, 1.28, k) + .02 * E.sine(st.p));
    // stoa içi: arka duvar (fresk), önde sütun dizisi
    O.room(ctx, 'S3ATH', { dado: 720, base: FL5, top: 120, mod: [['ochre', 360], ['vista', 120], ['red', 300], ['vista', 120]], phase: -80, seed: 7 });
    O.warm(ctx, 900, 500, 1100, .35);
    const s = 4.4, X = [250, 580, 910, 1260];
    X.forEach((x, i) => {
      if (i === 3) { // boş kürsü (Aristoteles'in okulu yürüyerek ders verir): kürsü yerine yalnız gölgeli zemin
        ctx.fillStyle = 'rgba(110,80,50,.18)'; ctx.beginPath(); ctx.ellipse(x, FL5 + 6, 110, 14, 0, 0, TAU); ctx.fill(); return; }
      cathedra(ctx, x, FL5, s, 1);
      const sit = ramp(t, tH - .4 + i * .35, tH + .5 + i * .35, E.io2), come = ramp(t, tH - 1.6 + i * .35, tH - .3 + i * .35, E.io2);
      if (come <= 0) return;
      const f = O.seat(x + 30 + 120 * (1 - come), FL5, s, 1, O.LK_T[i], 551 + i, { neck: .08, head: .06 - .1 * (i === 1 ? Math.sin(t * .8) * .5 : 0) }, { sit });
      O.hands(ctx, f, [7, 5], [3, 7]); O.fig(ctx, f);
    });
    // Peripatos: 'Aristoteles'te önden geçer (sağa)
    const wx = lerp(700, 1640, ramp(t, tAr - 1.2, st.end + .5, E.lin));
    if (t > tAr - 1.3) O.peripatos(ctx, wx, FL5 + 90, 5.0, t);
    // ön plan sütunları (stoa): kesmesiz kenar, düz; üstte arşitrav kadraj dışında
    for (const cx of [90, 1840]) { MAR.brushRect(ctx, cx - 34, -200, 68, 1300, '#E3D6B8', 552 + cx, { dens: .4, vert: true }); ctx.fillStyle = 'rgba(120,90,60,.3)'; ctx.fillRect(cx + 14, -200, 20, 1300); }
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 72.31; Philostratos, Sofistlerin Hayatları II.2', st.lt, st.d) });
})();
