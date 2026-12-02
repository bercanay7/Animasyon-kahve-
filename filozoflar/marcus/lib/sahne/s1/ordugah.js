// ORDUGAH seti, SAHİP-1: P017, P019, P024, P026, P028, P029. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Kapı R düzeni: duvarda çerçeveli fresk panosu (s1ortak.panel = MAR.campLandscape çerçevesi), Tuna gri-mavi, açık gök.
// Askerler dağınık (saf yok), silah kalkık değil; vexillum MAR.pennant (kumaş çubuğu örter: haç yok). Yürüyenler walkScene (ayak kaymaz).
'use strict';
(() => {
  const O = window.s1ortak, FR = MAR.FR, STY = MAR.STY_FR, LK_SOL = MAR.LK_SOL;
  // ortak manzara parçaları (panonun içi)
  function sky(c, t, y1 = 520) { const g = c.createLinearGradient(0, 50, 0, y1); g.addColorStop(0, '#B9C6C6'); g.addColorStop(.6, '#E0D8BE'); g.addColorStop(1, '#EADBB4'); c.fillStyle = g; c.fillRect(-200, -200, 2400, 1500);
    const r = rng(71); c.fillStyle = 'rgba(246,240,226,.55)'; for (let i = 0; i < 8; i++) { const cx = ((r() * 2200 + t * (6 + r() * 5)) % 2200) - 140, cy = 120 + r() * 200; c.beginPath(); c.ellipse(cx, cy, 120 + r() * 120, 12 + r() * 9, 0, 0, TAU); c.fill(); } }
  function farShore(c, y, seed = 5) {
    c.fillStyle = '#A9AE94'; c.beginPath(); spline(c, [[0, y - 90], [300, y - 140], [640, y - 110], [980, y - 160], [1300, y - 120], [1640, y - 150], [1950, y - 120]], false, .8); c.lineTo(1950, y + 40); c.lineTo(0, y + 40); c.fill();
    c.fillStyle = '#6E7A58'; c.beginPath(); c.moveTo(0, y + 10); for (let x = 0; x <= 1960; x += 16) c.lineTo(x, y - 40 - Math.abs(noise1(x * .04, seed)) * 34 - Math.abs(noise1(x * .13, seed + 1)) * 14); c.lineTo(1960, y + 20); c.lineTo(0, y + 20); c.fill();
    MAR.dabs(c, 980, y - 20, 1000, 30, '#5A6646', 140, 72, .8);
  }
  function river(c, t, y0, y1) {
    c.fillStyle = '#A9B9BA'; c.beginPath(); c.moveTo(0, y0); c.bezierCurveTo(600, y0 - 10, 1300, y0 + 15, 1960, y0 - 2); c.lineTo(1960, y1); c.bezierCurveTo(1300, y1 - 10, 600, y1 + 15, 0, y1); c.closePath(); c.fill();
    const r2 = rng(33); c.lineCap = 'round'; for (let i = 0; i < 46; i++) { const yy = y0 + 10 + r2() * (y1 - y0 - 20), L = 40 + r2() * 110, sp = 22 + (yy - y0) * .25, xx = ((r2() * 2300 + t * sp) % 2300) - 180;
      c.strokeStyle = r2() < .6 ? 'rgba(244,240,226,.75)' : 'rgba(110,130,135,.45)'; c.lineWidth = 2 + r2() * 3; c.beginPath(); c.moveTo(xx, yy); c.quadraticCurveTo(xx + L / 2, yy - 2, xx + L, yy); c.stroke(); }
  }
  function nearBank(c, y) { c.fillStyle = '#CDB47E'; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(600, y - 10, 1300, y + 12, 1960, y - 12); c.lineTo(1960, 1200); c.lineTo(0, 1200); c.fill();
    c.fillStyle = 'rgba(127,140,99,.35)'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(160 + i * 330, y + 60 + (i % 2) * 40, 240, 22, 0, 0, TAU); c.fill(); } }
  const P0 = [70, 50, 1850, 1000];

  // P017 · geniş · C03 · Tuna panosu: karşı kıyıdan küçük siluetler sallarla geçer (sırıklar suya eğik; silah kalkık değil).
  //   C03@kuzeyden: sallar kıyıdan suya iner · C03@geçiyor: sallar ırmağın ortasında
  function raft(c, x, y, k, t, seed) {
    c.fillStyle = '#5A4030'; c.beginPath(); c.moveTo(x - 90 * k, y); c.lineTo(x + 90 * k, y); c.lineTo(x + 80 * k, y + 12 * k); c.lineTo(x - 80 * k, y + 12 * k); c.closePath(); c.fill();
    c.strokeStyle = '#3E2C20'; c.lineWidth = 1.5; for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(x + i * 24 * k, y + 1); c.lineTo(x + i * 22 * k, y + 11 * k); c.stroke(); }
    c.strokeStyle = 'rgba(244,240,226,.7)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x - 100 * k, y + 12 * k); c.quadraticCurveTo(x - 120 * k, y + 16 * k, x - 140 * k, y + 13 * k); c.stroke();
    const r = rng(seed);
    for (let i = 0; i < 3; i++) { const fx = x + (-55 + i * 50 + r() * 12) * k, s = 1.25 * k, d = r() < .5 ? 1 : -1;
      const f = O.stand(c, fx, y + 2, s, d, LK_SOL.headgear ? { ...O.LK.MAN2, garment: 'short' } : O.LK.MAN2, { seed: seed + i, idle: .9, torso: i === 1 ? .25 : .06, hN: [8, 14], hF: [5, 18] });
      figure(c, f);
      if (i === 1) { const h = f.ik.hN; c.strokeStyle = '#3B2E22'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(h[0] - d * 30 * k, h[1] - 40 * k); c.lineTo(h[0] + d * 26 * k, y + 30 * k); c.stroke(); } // sırık: aşağı, suya
    }
  }
  plan('P017', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P017', 0), tG = PE('P017', 1);
    baseT(ctx); camAt(ctx, lerp(950, 980, E.sine(u)), lerp(530, 545, E.sine(u)), lerp(1.0, 1.05, E.sine(u)));
    const go = ramp(t, tK - .4, tG + 1.5, E.io2);
    O.panel(ctx, ...P0, c => {
      sky(c, t, 420); farShore(c, 420, 9); river(c, t, 420, 820); nearBank(c, 820);
      // sazlar (bu kıyı)
      c.strokeStyle = '#6E7A55'; c.lineWidth = 3; for (let x = 100; x < 1850; x += 37) { const h = 30 + 20 * hash(x); c.beginPath(); c.moveTo(x, 830); c.quadraticCurveTo(x + 4, 830 - h * .6, x + 8 + Math.sin(t + x) * 3, 830 - h); c.stroke(); }
      [[520, 0], [1060, .12], [1480, .06]].forEach(([x, dl], i) => { const k = .9 + i * .08, g = clamp((go - dl) / (1 - dl)); raft(c, x + 40 * g, lerp(440, 640 + i * 30, E.io2(g)), k * lerp(.85, 1.05, g), t, 300 + i * 7); });
    });
  });

  // P019 · geniş · C05 · Ordugâh panosu (kapı R): C05@Tuna kamera panodan ırmağa iter · C05@ordugâhlarda: vexillum dalgalanır, yeni ocak dumanı yükselir
  plan('P019', (ctx, st) => {
    const t = st.t, tO = PE('P019', 1);
    MAR.sceneR(ctx, t, st.p, st.at);
    const sm = ramp(t, tO - .2, tO + 2.5, E.io2), RP = MAR.RP;
    ctx.save(); ctx.beginPath(); ctx.rect(RP.x0, RP.y0, RP.x1 - RP.x0, RP.y1 - RP.y0); ctx.clip();
    ctx.strokeStyle = `rgba(236,230,214,${(.42 * sm).toFixed(3)})`; ctx.lineWidth = 18; ctx.lineCap = 'round'; ctx.beginPath();
    const n = Math.round(4 + 24 * sm); for (let i = 0; i < n; i++) { const yy = 930 - i * 14, xx = 820 + i * 3 + Math.sin(t * 1.3 - i * .35) * (2 + i * .8); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke();
    // ikinci vexillum (sol çadırların arasında): 'ordugâhlarda' rüzgârla dalgalanır
    MAR.pennant(ctx, 640, 860, 170, t * (1 + 1.2 * sm), '#9A3426');
    ctx.restore();
  });

  // P024 · geniş · C09 · Pano: Carnuntum (taş kale duvarı, ırmak); harita işareti yok. C09@Carnuntum: kamera kaleye kayar · C09@Viyana: geri çekilir, ırmak boyunca uzak tepeler
  function fort(c, x0, y, w, t) {
    // taş duvar: okra-gri bloklar; kuleler düz tepeli, yuvarlak köşeli; dişler seyrek ve geniş (haç okunmasın)
    c.fillStyle = '#B8A684'; c.fillRect(x0, y - 120, w, 130);
    c.strokeStyle = 'rgba(110,90,60,.45)'; c.lineWidth = 2; for (let r = 0; r < 5; r++) { const yy = y - 110 + r * 24; c.beginPath(); c.moveTo(x0, yy); c.lineTo(x0 + w, yy); c.stroke(); for (let k = 0; k < w / 60; k++) { const xx = x0 + k * 60 + (r % 2) * 30; c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx, yy + 24); c.stroke(); } }
    c.fillStyle = '#B8A684'; for (let k = 0; k < w / 70; k++) c.fillRect(x0 + k * 70 + 10, y - 142, 40, 24);
    for (const tx of [x0 - 30, x0 + w * .5 - 40, x0 + w - 50]) { c.fillStyle = '#A8967A'; c.fillRect(tx, y - 200, 80, 210); c.fillStyle = FR.redD; c.beginPath(); c.moveTo(tx - 8, y - 200); c.lineTo(tx + 40, y - 236); c.lineTo(tx + 88, y - 200); c.fill(); c.fillStyle = '#6E5A48'; c.fillRect(tx + 30, y - 160, 20, 30); }
    c.fillStyle = '#5A4434'; c.beginPath(); c.moveTo(x0 + w * .3, y + 10); c.lineTo(x0 + w * .3, y - 60); c.quadraticCurveTo(x0 + w * .3 + 35, y - 92, x0 + w * .3 + 70, y - 60); c.lineTo(x0 + w * .3 + 70, y + 10); c.fill(); // kapı kemeri
    MAR.pennant(c, x0 + w * .5, y - 200, 90, t, '#9A3426');
  }
  plan('P024', (ctx, st) => {
    const t = st.t, u = st.p, tC = PE('P024', 0), tV = PE('P024', 1);
    const k1 = ramp(t, tC - .3, tC + 1.8, E.io2), k2 = ramp(t, tV - .2, tV + 2.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(700, 1300, k1), 960, k2), lerp(lerp(560, 640, k1), 530, k2), lerp(lerp(1.35, 1.6, k1), 1.0, k2) + .02 * E.sine(u));
    O.panel(ctx, ...P0, c => {
      sky(c, t, 420);
      // uzak tepeler: ırmak boyunca batıya (sola) sıra sıra solan tepe çizgileri
      for (let i = 0; i < 3; i++) { c.fillStyle = mixCol('#A9AE94', '#D6D2BA', .25 + i * .25); c.beginPath(); c.moveTo(0, 420); for (let x = 0; x <= 1960; x += 40) c.lineTo(x, 400 - i * 26 - (1 - x / 1960) * 90 + noise1(x * .01 + i, 40 + i) * 26); c.lineTo(1960, 460); c.lineTo(0, 460); c.fill(); }
      river(c, t, 440, 600); nearBank(c, 600);
      fort(c, 1020, 760, 520, t);
      MAR.dabs(c, 600, 760, 300, 40, '#6E7A55', 50, 241); MAR.dabs(c, 1750, 780, 160, 40, '#6E7A55', 40, 242);
      MAR.cypressF(c, 860, 790, 220, '#46523A');
    });
  });

  // P026 · orta · C11 · Fresk panosu dörtlü: örümcek ve sinek; avcı ve tavşan; avcı ve yaban domuzu; Tuna kıyısında esir Sarmatlar (uzak; zincir yok, şiddet yok).
  //   C11@sinek: ilk pano · C11@tavşan: ikinci pano aydınlanır · C11@domuzu: üçüncü · C11@Sarmatları: son pano (ordunun önünde Sarmatlar). Kamera panoların boyunca kayar.
  const PANS = [[150, 260, 360, 300], [600, 260, 360, 300], [1050, 260, 360, 300], [1500, 260, 380, 300]];
  const pcol = '#6A4A36', psty = { ...STY, fill: '#6A4A36', cut: '#E4D3AE' };
  function hare(c, x, y, k, t) { c.save(); c.translate(x, y); c.scale(k, k); c.fillStyle = pcol; const st = Math.sin(t * 9) * .3;
    c.beginPath(); c.ellipse(0, -10, 18, 9, -.1 + st * .2, 0, TAU); c.fill(); c.beginPath(); c.ellipse(17, -18, 7, 5, .2, 0, TAU); c.fill();
    c.beginPath(); c.ellipse(13, -28, 2.4, 9, -.5, 0, TAU); c.fill(); c.beginPath(); c.ellipse(9, -27, 2.2, 8, -.8, 0, TAU); c.fill();
    c.strokeStyle = pcol; c.lineWidth = 3; c.lineCap = 'round'; c.beginPath(); c.moveTo(-10, -6); c.lineTo(-24 - st * 10, 0); c.moveTo(10, -4); c.lineTo(20 + st * 10, 0); c.stroke(); c.restore(); }
  function boar(c, x, y, k, t) { c.save(); c.translate(x, y); c.scale(k, k); c.fillStyle = pcol; const st = Math.sin(t * 7) * .25;
    c.beginPath(); spline(c, [[-34, -10], [-30, -30], [-6, -38], [20, -34], [34, -24], [46, -18], [48, -12], [36, -8], [20, -4], [-20, -4]], true, .8); c.fill();
    c.strokeStyle = '#E4D3AE'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(44, -14); c.quadraticCurveTo(48, -20, 44, -22); c.stroke(); // diş (küçük)
    c.strokeStyle = pcol; c.lineWidth = 4; c.lineCap = 'round'; for (const [lx, ph] of [[-22, 0], [-14, PI], [18, PI], [26, 0]]) { const a = Math.sin(t * 7 + ph) * .3; c.beginPath(); c.moveTo(lx, -8); c.lineTo(lx + Math.sin(a) * 12, 6); c.stroke(); }
    c.lineWidth = 2; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-20 + i * 7, -36 + Math.abs(i - 2.5) * 1.2); c.lineTo(-22 + i * 7, -42 + Math.abs(i - 2.5)); c.stroke(); } c.restore(); }
  function panelArt(c, i, x, y, w, h, t) {
    const fl = y + h * .84, k = h / 300;
    c.fillStyle = pcol; c.fillRect(x, fl, w, 4);
    if (i === 0) { // köşede asimetrik ağ, ağda sinek; örümcek kenarda
      const hub = [x + w * .66, y + h * .36], an = [[x + w * .3, y], [x + w * .62, y], [x + w, y + h * .05], [x + w, y + h * .42], [x + w * .9, y + h * .74], [x + w * .44, y + h * .62]];
      c.strokeStyle = 'rgba(106,74,54,.7)'; c.lineWidth = 1.4; c.beginPath(); an.forEach(a => { c.moveTo(...hub); c.lineTo(...a); }); c.stroke();
      const r = rng(261); c.lineWidth = 1; for (let ring = 1; ring < 7; ring++) { c.beginPath(); for (let j = 0; j < an.length - 1; j++) { if (r() < .25) continue; const q = .12 * ring + r() * .03, a = lerp2(hub, an[j], q), b = lerp2(hub, an[j + 1], q); c.moveTo(...a); c.lineTo(...b); } c.stroke(); }
      const fly = lerp2(hub, an[4], .45); c.fillStyle = pcol; c.beginPath(); c.ellipse(fly[0], fly[1], 5, 3, .5, 0, TAU); c.fill(); c.fillStyle = 'rgba(106,74,54,.4)'; c.beginPath(); c.ellipse(fly[0] - 3, fly[1] - 4, 4, 2, -.6, 0, TAU); c.fill();
      const sp = lerp2(hub, an[2], .3 + .05 * Math.sin(t * 2)); c.fillStyle = pcol; c.beginPath(); c.ellipse(sp[0], sp[1], 5, 6, 0, 0, TAU); c.fill(); c.strokeStyle = pcol; c.lineWidth = 1.4; for (let j = 0; j < 4; j++) for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(...sp); c.lineTo(sp[0] + sg * 10, sp[1] - 6 + j * 4); c.stroke(); }
    } else if (i === 1 || i === 2) { // koşan avcı (kısa tunik, mızrak aşağı eğik) ve av
      const run = (t * .8) % 1, hx = x + w * .3 + Math.sin(t) * 6;
      walkScene(c, null, hx + t * 30 % 1 * 0, 2.0 * k, t, 1, { ground: groundOf(() => fl), noCam: true, sty: psty, stripe: 0, lk: { ...O.LK.MAN1, eyeLine: '#E4D3AE' }, dist: t * 60, lean: .22, p: { handN: 'fist', handF: 'fist' } });
      const hh = [hx + 16 * k, fl - 70 * k]; c.strokeStyle = pcol; c.lineWidth = 2.5; c.beginPath(); c.moveTo(hh[0] - 40 * k, hh[1] - 18 * k); c.lineTo(hh[0] + 70 * k, hh[1] + 24 * k); c.stroke();
      if (i === 1) hare(c, x + w * .72, fl, 1.3 * k, t); else boar(c, x + w * .7, fl, 1.4 * k, t);
      MAR.dabs(c, x + w * .5, fl - 4, w * .5, 8, 'rgba(106,74,54,.35)', 20, 262 + i);
    } else { // Tuna kıyısı: uzakta esir Sarmatlar (dağınık durur, elleri önde ya da yanda; zincir yok), yanında iki Roma askeri
      c.fillStyle = 'rgba(126,140,138,.45)'; c.fillRect(x, y + h * .46, w, h * .2);
      c.fillStyle = 'rgba(106,74,54,.5)'; c.beginPath(); c.moveTo(x, y + h * .46); for (let xx = x; xx <= x + w; xx += 20) c.lineTo(xx, y + h * .4 - Math.abs(noise1(xx * .05, 3)) * 14); c.lineTo(x + w, y + h * .46); c.fill();
      const LKS = { ...O.LK.MAN2, eyeLine: '#E4D3AE', hairPts: HAIR_RF_N, beard: 'pointed', garment: 'short', khiton: { col: pcol, edge: 1.1 } };
      [[.18, 1.7, 1], [.3, 1.8, -1], [.42, 1.6, 1], [.52, 1.75, 1], [.64, 1.65, -1]].forEach(([ux, s, d], j) => figure(c, O.stand(c, x + w * ux, fl + (j % 2) * 4, s * k, d, LKS, { sty: psty, seed: 270 + j, idle: .9, neck: .2, head: .15, hN: [4, 22], hF: [6, 20] })));
      [[.8, -1], [.9, -1]].forEach(([ux, d], j) => figure(c, O.stand(c, x + w * ux, fl, 1.8 * k, d, { ...LK_SOL, eyeLine: '#E4D3AE', eyeS: .74 }, { sty: psty, seed: 280 + j, idle: .9, hN: [3, 24], hF: [-2, 25] })));
    }
  }
  plan('P026', (ctx, st) => {
    const t = st.t, u = st.p;
    const T = [Wd('C11', 'sinek'), PE('P026', 0), PE('P026', 1), PE('P026', 2)];
    const k = ramp(t, T[0], T[3] + 1.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(560, 1450, k), 440, 1.32 + .02 * E.sine(u));
    MAR.frescoWall(ctx, 'O26', { dado: 700, base: 820, top: 110, phase: 0, mod: [['red', 2600]] });
    MAR.mosaicFloor(ctx, 820, 1300, 7);
    PANS.forEach(([x, y, w, h], i) => {
      const gl = ramp(t, T[i] - .2, T[i] + .6, E.io2) * (1 - .55 * ramp(t, (T[i + 1] ?? 1e9) + .2, (T[i + 1] ?? 1e9) + 1, E.io2));
      MAR.brushRect(ctx, x - 14, y - 14, w + 28, h + 28, FR.redD, 700 + i, { strokes: false });
      MAR.brushRect(ctx, x, y, w, h, '#E4D3AE', 710 + i, { dens: .5 });
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ctx.globalAlpha = .4 + .6 * gl; panelArt(ctx, i, x, y, w, h, gl > .05 ? t : T[i]); ctx.restore();
      if (gl > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = `rgba(255,206,130,${(.35 * gl).toFixed(3)})`; ctx.fillRect(x - 14, y - 14, w + 28, h + 28); ctx.restore(); }
      MAR.frameLines(ctx, x - 14, y - 14, w + 28, h + 28, 5, FR.cream, 2.5, 720 + i);
    });
  });

  // ---- yürüyen ordu: atlı Marcus önde, askerler dağınık arkada (aralık ve boy farklı), bir vexillum taşıyıcı ----
  const PLAIN_Y = 860, PLAIN = groundOf(x => PLAIN_Y + Math.sin(x * .002) * 6);
  function plain(c, t) { sky(c, t, 540); farShore(c, 540, 13); river(c, t, 540, 640); nearBank(c, 640); }
  function army(c, t, xm, go, o = {}) {
    const ss = o.ss ?? 2.4, lead = o.lead ?? 1;
    // askerler (atın arkasında; her biri kendi hızında: dizi değil)
    const sold = [[-400, 34, 1.06], [-540, -30, .92], [-680, 12, 1.0], [-830, -26, .93], [-960, 30, 1.05], [-1110, -6, .97]];
    sold.map((q, i) => [...q, i]).sort((a, b) => a[1] - b[1]).forEach(([dx, dy, sc, i]) => {
      const x = o.sx(i, dx);
      const J = walkScene(c, null, x, ss * sc, t + i * .37, 1, { ground: groundOf(xx => PLAIN.y(xx) + dy), noCam: true, sty: STY, stripe: 0, lk: LK_SOL, p: { handN: 'flat', handF: 'flat' }, stand: o.stand ? o.stand(i) : 0 });
    });
    // vexillum taşıyıcı (atın hemen arkasında)
    const vx = o.sx(7, -250);
    let hd = null; walkScene(c, null, vx, ss, t + .2, 1, { ground: PLAIN, noCam: true, sty: STY, stripe: 0, lk: LK_SOL, onJoints: (J, M) => { hd = jointPt(c, M, J.AN.wr); }, p: { handN: 'fist', handF: 'flat', shN: .5, elN: -1.6 }, stand: o.stand ? o.stand(7) : 0 });
    if (hd) MAR.pennant(c, hd[0] + 4, hd[1] + 30, 34 * ss * 2.2, t);
    // atlı Marcus
    const hs = ss * .78, hr = O.horse(c, xm, PLAIN.y(xm) + 10, hs, 1, xm / (110 * hs), go);
    O.rider(c, hr, ss * .98, 1, MAR.LK_MAR, { seed: 17, neck: o.neck ?? 0, head: o.head ?? 0, extra: MAR.drape(MAR.LK_MAR.himCol) });
  }
  // P028 · geniş · C13 · Ordunun başında atlı Marcus (yandan, profil; kol aşağıda dizginde). Atlı heykel kompozisyonu yok (at yürür, şahlanmaz).
  //   C13@başında: ordu yürür · C13@kendini: Marcus durur, kamera yakınlaşır
  plan('P028', (ctx, st) => {
    const t = st.t, u = st.p, tB = PE('P028', 0), tK = PE('P028', 1);
    const stopK = ramp(t, tK - .4, tK + .8, E.io2);
    // at konumu: yürür, 'kendini'de durur (konumun türevi sıfıra iner: ayak kaymaz)
    const v = 34, tStop = tK + .2, xm = 700 + v * (Math.min(t, tStop) - st.at) + (t > tStop ? v * .5 * (1 - Math.exp(-(t - tStop) * 2)) : 0) - (t > tStop ? 0 : 0);
    const zoom = ramp(t, tK - .2, tK + 2.4, E.io2);
    baseT(ctx); camAt(ctx, lerp(960, xm + 20, zoom), lerp(540, PLAIN_Y - 150, zoom), lerp(1.0, 2.3, zoom) + .02 * E.sine(u));
    O.panel(ctx, ...P0, c => { plain(c, t); army(c, t, xm, 1 - stopK, { sx: (i, dx) => 700 + dx + v * (t - st.at) * (1 - .0 * i), ss: 2.4, stand: () => 0, neck: .04 * stopK, head: .12 * stopK }); });
  });
  // P029 · orta · C14 · Ordu ırmağa doğru ilerler; vexillum. C14@bırakmıyor: Marcus atı yeniden yürütür (durmuş at kalkar)
  plan('P029', (ctx, st) => {
    const t = st.t, u = st.p, tB = PE('P029', 0);
    const goK = ramp(t, tB - .2, tB + .8, E.io2), t0 = tB - .2;
    const xm = 1000 + (t > t0 ? 34 * ((t - t0) - .5 * (1 - Math.exp(-(t - t0) * 2)) * 1) : 0);
    baseT(ctx); camAt(ctx, lerp(1000, xm, .7) + 30, PLAIN_Y - 170, lerp(1.75, 1.7, E.sine(u)));
    O.panel(ctx, ...P0, c => { plain(c, t); army(c, t, xm, goK, { sx: (i, dx) => 1000 + dx + 30 * (t - st.at) + 60, ss: 2.4, neck: .04 * (1 - goK), head: .1 * (1 - goK) }); });
  });
})();
