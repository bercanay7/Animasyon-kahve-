// ORDUGAH seti, SAHİP-3: P058. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
// Commodus: genç, sakalsız, kısa düz saç (O.LK_COM_S); film benzerliği yok. Askerler dağınık, aynı adımda saf okunmaz.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const F = MAR.FR, R = { x0: 70, y0: 50, x1: 3800, y1: 1110 };
  // at (fresk: koyu kestane gövde, sıva rengi kazıma; adım yürüyüşü: dört bacak çeyrek faz arayla). (x, y): karın ortası, k ölçek, ph adım fazı
  function horse(ctx, x, y, k, ph, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const body = o.col || '#4A2E22', far = '#2E1C14', ink = '#1A0E08', cut = MAR.STY_FR.cut;
    const leg = (hx, hy, ph0, fwd, farLeg) => {
      const s = Math.sin(ph + ph0), lift = Math.max(0, Math.cos(ph + ph0));
      const a1 = fwd ? .08 + .32 * s : -.1 + .3 * s, a2 = a1 - (fwd ? .15 + .7 * lift : -.5 * lift - .05);
      const kx = hx + Math.sin(a1) * 38, ky = hy + Math.cos(a1) * 38, fx = kx + Math.sin(a2) * 42, fy = ky + Math.cos(a2) * 42;
      ctx.strokeStyle = farLeg ? far : body; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(kx, ky); ctx.lineTo(fx, fy); ctx.stroke();
      ctx.fillStyle = ink; ctx.beginPath(); ctx.ellipse(fx + 2, fy + 2, 7, 4.5, 0, 0, TAU); ctx.fill();
    };
    leg(46, 4, PI, true, true); leg(-50, 2, PI * 1.5, false, true);
    // kuyruk
    ctx.fillStyle = far; ctx.beginPath(); ctx.moveTo(-66, -22); ctx.bezierCurveTo(-90, -18, -98, 10 + 3 * Math.sin(ph), -92, 38); ctx.bezierCurveTo(-84, 10, -80, -6, -66, -10); ctx.closePath(); ctx.fill();
    const B = [[58, -12], [64, -34], [74, -58], [84, -76], [90, -84], [96, -90], [99, -82], [108, -72], [120, -56], [130, -42], [131, -34], [124, -30], [110, -36], [98, -46], [90, -38], [82, -18], [74, 2], [58, 14], [30, 18], [0, 16], [-38, 16], [-62, 8], [-72, -8], [-66, -24], [-40, -30], [0, -28], [36, -24]];
    ctx.save(); ctx.translate(0, Math.sin(ph * 2) * 1.2); // baş ve gövde adımla hafifçe iner kalkar
    ctx.beginPath(); spline(ctx, B, true, .9); ctx.fillStyle = body; ctx.fill(); ctx.strokeStyle = ink; ctx.lineWidth = 2.2 / k; ctx.stroke();
    ctx.fillStyle = far; ctx.beginPath(); ctx.moveTo(92, -82); ctx.quadraticCurveTo(76, -70, 64, -40); ctx.lineTo(56, -26); ctx.quadraticCurveTo(64, -58, 84, -86); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(94, -86); ctx.lineTo(92, -98); ctx.lineTo(100, -88); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = cut; ctx.lineWidth = 1.8 / k * 1.6; ctx.beginPath(); ctx.moveTo(40, -20); ctx.quadraticCurveTo(50, -4, 44, 12); ctx.moveTo(-40, -22); ctx.quadraticCurveTo(-30, -4, -42, 12); ctx.moveTo(106, -64); ctx.quadraticCurveTo(112, -50, 104, -42); ctx.stroke();
    ctx.fillStyle = '#C08A4A'; ctx.beginPath(); ctx.ellipse(104, -71, 1.8, 1.4, .6, 0, TAU); ctx.fill(); // göz küçük, sıcak
    // eyer örtüsü (koyu kırmızı-kahve; parlak kırmızı değil) ve dizgin
    ctx.fillStyle = o.saddle || '#5E2A1E'; ctx.beginPath(); ctx.moveTo(-26, -30); ctx.lineTo(30, -28); ctx.lineTo(34, 6); ctx.quadraticCurveTo(2, 12, -30, 4); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = F.ochre; ctx.lineWidth = 2.4 / k * 1.4; ctx.beginPath(); ctx.moveTo(-28, 2); ctx.quadraticCurveTo(2, 10, 32, 4); ctx.stroke();
    ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 2 / k * 1.4; ctx.beginPath(); ctx.moveTo(124, -38); ctx.quadraticCurveTo(100, -34, o.rein ? o.rein[0] : 40, o.rein ? o.rein[1] : -40); ctx.stroke();
    ctx.restore();
    leg(54, 6, 0, true, false); leg(-46, 4, PI * .5, false, false);
    ctx.restore();
  }
  // atlı: figür eyerde oturur (bacak atın yanında aşağı, diz hafif bükük); eller dizginde (aşağıda, gövdenin önünde: kol bükük)
  function rider(ctx, x, y, k, t, ph, lk, seed, o = {}) {
    horse(ctx, x, y, k, ph, { col: o.hcol, saddle: o.saddle, rein: [64, -40] });
    const s = k * 1.55, by = y - 30 * k + Math.sin(ph * 2) * 1.2 * k;
    const f = { x: x + 4 * k, y: by - 2 * s, s, dir: 1, sty: MAR.STY_FR, lk, seed, idle: .5, p: O.flat({ torso: .04 + (o.lean || 0), neck: o.neck || 0, head: o.head || 0, hipN: .95, knN: 1.0, hipF: .9, knF: .95, ankN: -.25, ankF: -.25, handN: 'fist', handF: 'fist' }) };
    const { J, M } = joints(ctx, f), hip = jointPt(ctx, M, J.hip);
    f.ik = { hN: [hip[0] + 13 * s, hip[1] - 6 * s], hF: [hip[0] + 11 * s, hip[1] - 4 * s] };
    figure(ctx, f);
  }
  // Tuna boyu yol (fresk panosu, geniş): gök, karşı kıyı ormanı, ırmak, bu kıyıda yol; kadraj kaydıkça devam eder
  function tunaRoad(ctx, t) {
    const { x0, y0, x1, y1 } = R;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const g = ctx.createLinearGradient(0, y0, 0, 520); g.addColorStop(0, '#B9C6C6'); g.addColorStop(.6, '#E0D8BE'); g.addColorStop(1, '#EADBB4'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    const r = rng(58); ctx.fillStyle = 'rgba(246,240,226,.55)'; for (let i = 0; i < 12; i++) { const cx = r() * 3900 + t * 5, cy = 110 + r() * 200; ctx.beginPath(); ctx.ellipse(cx % 3900, cy, 130, 12, 0, 0, TAU); ctx.fill(); }
    ctx.fillStyle = '#A9AE94'; ctx.beginPath(); ctx.moveTo(0, 430); for (let x = 0; x <= 3900; x += 60) ctx.lineTo(x, 400 + Math.sin(x * .002) * 30 + noise1(x * .004, 3) * 30); ctx.lineTo(3900, 560); ctx.lineTo(0, 560); ctx.fill();
    ctx.fillStyle = '#6E7A58'; ctx.beginPath(); ctx.moveTo(0, 520); for (let x = 0; x <= 3900; x += 16) ctx.lineTo(x, 470 - Math.abs(noise1(x * .04, 5)) * 34 - Math.abs(noise1(x * .13, 6)) * 14); ctx.lineTo(3900, 540); ctx.lineTo(0, 540); ctx.fill();
    ctx.fillStyle = '#A9B9BA'; ctx.fillRect(0, 528, 3900, 150);
    { const r2 = rng(33); ctx.lineCap = 'round'; for (let i = 0; i < 80; i++) { const yy = 540 + r2() * 130, L = 40 + r2() * 110, xx = ((r2() * 4100 + t * (22 + (yy - 540) * .25)) % 4100) - 180;
      ctx.strokeStyle = r2() < .6 ? 'rgba(244,240,226,.75)' : 'rgba(110,130,135,.45)'; ctx.lineWidth = 2 + r2() * 3; ctx.beginPath(); ctx.moveTo(xx, yy); ctx.quadraticCurveTo(xx + L / 2, yy - 2, xx + L, yy); ctx.stroke(); } }
    ctx.fillStyle = '#CDB47E'; ctx.fillRect(0, 676, 3900, 500);
    ctx.fillStyle = '#D9C69A'; ctx.fillRect(0, 800, 3900, 400); // yol
    ctx.strokeStyle = 'rgba(120,96,64,.3)'; ctx.lineWidth = 3; for (const yy of [812, 1080]) { ctx.beginPath(); ctx.moveTo(0, yy); ctx.lineTo(3900, yy); ctx.stroke(); }
    ctx.fillStyle = 'rgba(127,140,99,.4)'; for (let i = 0; i < 12; i++) { ctx.beginPath(); ctx.ellipse(160 + i * 330, 730 + (i % 2) * 30, 200, 18, 0, 0, TAU); ctx.fill(); }
    for (const [x, h] of [[420, 260], [1500, 300], [2600, 240], [3300, 280]]) MAR.cypressF(ctx, x, 790, h, '#46523A');
    ctx.restore();
  }
  // P058 · geniş · F05 · Tuna yolu: Marcus ve yanında genç Commodus at üstünde
  //   F05@Tuna: ordu yürür (askerler ve atlılar sağa). (ara) 'savaşa'da sancak dalgalanır, kamera atlıları izler.
  //   (ara) 'yanında'da Commodus'un atı Marcus'unkine yetişir. F05@Commodus: kamera Commodus'a kayar.
  plan('P058', (ctx, st) => {
    const t = st.t, tT = PE('P058', 0), tC = PE('P058', 1), tY = Wd('F05', 'yanında');
    const go = Math.max(0, t - (tT - .6)), dx = 46 * go, ph = dx / 46 * 2.2;
    const xM = 1150 + dx, xC = 800 + dx + 150 * ramp(t, tY - .5, tC + .5, E.io2);
    const k = ramp(t, tC - .3, tC + 1.2, E.io2);
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(xM - 60, xC + 60, k), lerp(600, 700, k), lerp(1.0, 1.45, k));
    tunaRoad(ctx, t);
    // arka sıra: yaya askerler (dağınık aralık, farklı faz), biri sancak taşır
    ctx.save(); ctx.beginPath(); ctx.rect(R.x0, R.y0, R.x1 - R.x0, R.y1 - R.y0); ctx.clip();
    const sol = [[-260, .0], [-150, .37], [60, .71], [190, .19], [360, .55], [600, .9], [690, .3], [930, .62], [1180, .11], [1290, .45]];
    sol.forEach(([ox, p0], i) => { const x = 300 + ox + dx * .95; O.walk(ctx, x, 812 + [0, 22, 9, 30, 4][i % 5], 2.0 + (i % 5) * .04, t + p0 * 3, 1, { lk: MAR.LK_SOL, seed: 600 + i, p: { handN: 'fist' } });
      if (i === 4) MAR.pennant(ctx, x + 34, 816, 200, t); });
    rider(ctx, xM, 880, 2.3, t, ph, O.LK_MAR_S, 611, { neck: .02 });
    rider(ctx, xC, 960, 2.4, t, ph + 1.3, O.LK_COM_S, 612, { hcol: '#5A3A28', saddle: '#4A2E3A', head: -.02 });
    ctx.restore();
    ctx.save(); ctx.fillStyle = F.red; ctx.beginPath(); ctx.rect(-900, -900, 6000, 2900); ctx.rect(R.x1, R.y0, -(R.x1 - R.x0), R.y1 - R.y0); ctx.fill('evenodd'); ctx.restore();
    MAR.frameLines(ctx, R.x0, R.y0, R.x1 - R.x0, R.y1 - R.y0, 0, F.blackL, 5, 305); MAR.frameLines(ctx, R.x0, R.y0, R.x1 - R.x0, R.y1 - R.y0, 10, F.ochre, 3, 309);
  });
})();
