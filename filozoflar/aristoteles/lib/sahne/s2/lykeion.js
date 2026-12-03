// LYKEION seti, SAHİP-2: P017, P028, P031, P032. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js). Her olay PE()/Wd() çapasına bağlı; sabit saniye yok.
'use strict';
(() => {
  const K = () => S2K;
  const leafAt = (ctx, x, y, a, L, col = '#A8783E') => { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(L * .5, -L * .32, L, 0); ctx.quadraticCurveTo(L * .5, L * .32, 0, 0); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.5; ctx.stroke(); ctx.restore(); };

  // P017 · orta · C01 · Genç Aristoteles Platon'un Akademi'sinde, korunun altında rulo okur
  //   C01@yirmi: büyük bir yaprak düşer; ardından gölgeler zeminde kayar, ışık ılıktan serine döner (yıllar geçer)
  //   Ara eylem: C01@okulunda'da Aristoteles ruloyu bir sütun ilerletir (eller rulo uçlarında).
  plan('P017', (ctx, st) => {
    const t = st.t, tY = PE('P017', 0), tO = Wd('C01', 'okulunda');
    baseT(ctx); K().cam(ctx, st, [960, 560, 1.0], [940, 560, 1.07]);
    lightGround(ctx, { x: 1100, y: 400, r: 1500 }); skyLight(ctx, 700);
    ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, [[-300, 700], [300, 676], [800, 690], [1300, 668], [1800, 684], [2300, 672]], false, .8); ctx.lineTo(2300, 900); ctx.lineTo(-300, 900); ctx.closePath(); ctx.fill();
    for (const [x, h, sd] of [[1500, 260, 5], [1760, 200, 6]]) planeTree(ctx, x, 720, h, sd, { lw: 1.6, crown: '#B99468', trunk: '#9A7050' });
    const FL = 930; K().floor(ctx, FL - 150, '#D6B286');
    // yıllar: 'yirmi'den sonra gölgeler sağa kayar, ışık serinler
    const yr = ramp(t, tY + .2, st.end, E.io2);
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; const rs = rng(17);
    for (let k = 0; k < 14; k++) { const x = 160 + rs() * 1500 + yr * 380, y = FL - 120 + rs() * 260, rx = 60 + rs() * 110; ctx.fillStyle = 'rgba(150,110,70,.28)'; ctx.beginPath(); ctx.ellipse(x, y, rx, rx * .22, 0, 0, TAU); ctx.fill(); }
    ctx.restore();
    // büyük çınar (sol) ve taş sıra
    planeTree(ctx, 380, FL - 140, 720, 9, { lw: 2.4, crown: '#AE8452', trunk: '#8A5A38' });
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.fillRect(720, FL - 120, 420, 34); ctx.strokeRect(720, FL - 120, 420, 34);
    for (const lx of [750, 1070]) { ctx.fillRect(lx, FL - 86, 40, 86); ctx.strokeRect(lx, FL - 86, 40, 86); }
    K().floor(ctx, FL, 'rgba(0,0,0,0)', 'rgba(122,58,34,.25)');
    // genç Aristoteles: sırada oturur, sağa bakar, kucağında açık rulo okur
    const s = 7.4, x = 880, adv = ramp(t, tO - .1, tO + .7, E.io2);
    const sc = [x + 175, FL - 262], sw = 200 + 18 * Math.sin(adv * PI);
    const f = { x, y: FL - 122, s, dir: 1, sty: STY_ARI, lk: K().LK_GAR, seed: 17, idle: .35,
      p: { torso: .18, neck: .28, head: .3, hipN: 1.55, knN: 1.62, hipF: 1.45, knF: 1.55, handN: 'fist', handF: 'fist', mouthFlat: true },
      ik: { fN: [x + 21 * s, FL - 3, 0], fF: [x + 17 * s, FL - 3, 0], hN: [sc[0] + sw / 2 - 10, sc[1] + 14], hF: [sc[0] - sw / 2 + 4, sc[1] + 12] } };
    f.preArm = K().skirt('#A85A33');
    figure(ctx, f);
    K().scrollFlat(ctx, sc[0], sc[1], sw, 64, { rot: .12, n: 4, seed: 7 + Math.floor(adv * 2) });
    // düşen yapraklar: sürekli birkaç küçük; 'yirmi'de yakın plana büyük bir yaprak
    for (let i = 0; i < 5; i++) { const per = 4.5, u = (((t - st.at) / per + i * .21) % 1 + 1) % 1, xx = 300 + i * 290 + Math.sin(u * 7 + i) * 40, yy = lerp(120, FL + 20, u);
      leafAt(ctx, xx, yy, u * 9 + i, 22, '#B48A52'); }
    const u0 = (t - tY + .1) / 2.4; if (u0 > 0 && u0 < 1) leafAt(ctx, 1260 - u0 * 260 + Math.sin(u0 * 9) * 50, lerp(80, FL - 20, E.in2(u0)), u0 * 11, 52, '#A8703A');
    if (yr > 0) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(214,206,196,${(.35 * yr).toFixed(3)})`; ctx.fillRect(-1000, -1000, 4000, 3000); ctx.restore(); }
  });

  // P028 · geniş · C12 · Atina'ya dönüş: Lykeion'un ilk günü
  //   C12@kurdu: öğrenciler sağdan gelir (üç genç; biri geride basamakta %92, aralıklar ve bakışlar farklı: saf yok)
  //   Ara eylem: C12@döndü'de Aristoteles başını stoaya, geriye çevirir (rulo göğüste dik; sepet yalnız dekor).
  plan('P028', (ctx, st) => {
    const t = st.t, tK = PE('P028', 0), tD = Wd('C12', 'döndü');
    baseT(ctx); K().cam(ctx, st, [960, 560, 1.06], [1000, 575, 1.13]);
    skyLight(ctx, 760);
    ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, [[-300, 700], [200, 672], [700, 688], [1100, 660], [1500, 682], [1900, 656], [2300, 690]], false, .8); ctx.lineTo(2300, 800); ctx.lineTo(-300, 800); ctx.closePath(); ctx.fill();
    acropolis(ctx, 1500, 722, 1.0);
    ctx.fillStyle = '#D9BC92'; ctx.fillRect(-400, 724, 2800, 200);
    const FLs = 830; stoa(ctx, -300, 1180, FLs - 12, 340, 46, 8);
    ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, FLs + 2, 2800, 600);
    ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, FLs + 2); ctx.lineTo(2400, FLs + 2); ctx.stroke();
    // sepet (capsa) sütun dibinde; 'döndü'de içine rulo girer
    ctx.fillStyle = '#B08A5A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.roundRect(800, FLs + 26, 66, 62, 8); ctx.fill(); ctx.stroke();
    for (let i = 0; i < 3; i++) { ctx.save(); ctx.translate(814 + i * 14, FLs + 30); ctx.rotate(-.9 + i * .35); ctx.fillStyle = SK.papyrus; ctx.beginPath(); ctx.roundRect(-30, -6, 60, 12, 5); ctx.fill(); ctx.stroke(); ctx.restore(); } // yatık rulolar (dik çubuk dizisi mum okunur)
    const s = 3.3, gy = FLs + 92;
    // Tur 3: rulo sepete taşınmaz (taşırken ön kol yatay, rulo kalça hizasında öne uzanıyordu); rulo göğüste dik kalır. 'döndü'de başını stoaya, geriye çevirir
    const lookB = t > tD - .1 && t < tD + 1.3;
    const fA = K().standing(760, gy, s, 1, { sty: STY_ARI, lk: LK_ARI, seed: 28, idle: .45, hold: { N: K().rollUp } }, { ...K().chest, head: .05, headBack: lookB, headBackA: .1 });
    figure(ctx, fA);
    // öğrenciler: 'kurdu'da sağdan girer, Aristoteles'e doğru yürür, ayrı ayrı durur
    const D = [ { lk: lkOgr(0), x0: 1880, stop: 1250, dy: 10, k: 1.04, sd: 81, d: 0 }, { lk: lkOgr(1), x0: 1980, stop: 1420, dy: -30, k: .92, sd: 82, d: .35 }, { lk: lkOgr(2), x0: 2070, stop: 1560, dy: 18, k: 1.0, sd: 83, d: .62 } ];
    for (const d of D.slice().sort((a, b) => a.dy - b.dy)) {
      const sk = s * d.k, hz = HAREKET.yuruyus({ tip: 'yuru' }).hiz * sk * 45 / 46, dur = (d.x0 - d.stop) / hz, t0 = tK - .3 + d.d;
      const yol = K().yol('P028' + d.sd + st.at, { t0: t0 - .5, t1: st.end + 1, x0: d.x0 + hz * .5, dir: -1, s: sk, tip: 'yuru', go: t2 => ramp(t2, t0, t0 + .3) * (1 - ramp(t2, t0 + dur - .3, t0 + dur)) });
      if (t < t0 - .2) continue;
      figure(ctx, walkerFig(yol(t), gy + d.dy, sk, -1, { sty: STY_ARI, lk: d.lk, seed: d.sd, idle: .5, p: { head: d.dy < 0 ? .25 : -.04 } }));
    }
  });

  // P031 · ters açı · D03 · Aristoteles stoada durur; iki yol: içeri (kürsü) ve dışarı (kapı)
  //   D03@yol: ışık iki yöne ayrılır (zeminde iki açık şerit: sola kürsüye, sağa kapıya)
  //   Ara eylem: D03@önünde'de baş önce içeriye (kürsüye) döner, 'iki'de dışarıya.
  plan('P031', (ctx, st) => {
    const t = st.t, tY = PE('P031', 0), tO = Wd('D03', 'önünde'), tI = Wd('D03', 'iki');
    baseT(ctx); K().cam(ctx, st, [960, 520, 1.0], [960, 540, 1.06]);
    lightGround(ctx, { x: 960, y: 500, r: 1400 });
    ctx.fillStyle = ST.inner; ctx.fillRect(-400, -200, 2800, 1100);
    // ters açı: içeriden bakış; tavanın kirişleri ve arka duvar, sağda açık kapı (dışarısı gündüz kremi), solda kürsü (taş sıra ve kürsü basamağı)
    ctx.fillStyle = '#C9A87C'; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; for (let i = 0; i < 6; i++) { const x = -150 + i * 420; ctx.beginPath(); ctx.moveTo(x, -200); ctx.lineTo(x + 100, -200); ctx.lineTo(x + 130, 70); ctx.lineTo(x + 40, 70); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = ST.stoneD; ctx.fillRect(-400, 70, 2800, 40); ctx.strokeRect(-400, 70, 2800, 40);
    const FL = 880;
    const D = { x0: 1440, x1: 1760, y0: 260, y1: FL };
    ctx.fillStyle = ST.stoneD; ctx.fillRect(D.x0 - 40, D.y0 - 40, D.x1 - D.x0 + 80, D.y1 - D.y0 + 40); ctx.strokeRect(D.x0 - 40, D.y0 - 40, D.x1 - D.x0 + 80, D.y1 - D.y0 + 40);
    ctx.fillStyle = '#ECDCBC'; ctx.fillRect(D.x0, D.y0, D.x1 - D.x0, D.y1 - D.y0);
    ctx.fillStyle = '#D9C098'; ctx.fillRect(D.x0, D.y0 + 330, D.x1 - D.x0, D.y1 - D.y0 - 330); ctx.strokeStyle = 'rgba(90,62,42,.3)'; ctx.beginPath(); ctx.moveTo(D.x0, D.y0 + 330); ctx.lineTo(D.x1, D.y0 + 330); ctx.stroke();
    for (const x of [-40, 560, 1160]) stoaColumn(ctx, x, 110, FL, 72);
    // kürsü (solda): basamaklı taş oturak, üstünde açık rulo
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.fillRect(130, FL - 200, 320, 200); ctx.strokeRect(130, FL - 200, 320, 200); ctx.fillRect(100, FL - 60, 380, 60); ctx.strokeRect(100, FL - 60, 380, 60);
    K().scrollFlat(ctx, 290, FL - 214, 180, 28, { n: 2, seed: 4, lw: 1.8 });
    K().floor(ctx, FL, '#CDAA7E');
    // ışık: 'yol'da Aristoteles'in ayağından iki açık şerit ayrılır
    const sp = ramp(t, tY - .2, tY + .8, E.out3), xA = 900;
    if (sp > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen';
      for (const [xe, w] of [[300, 1], [1600, 1]]) { const xx = lerp(xA, xe, sp); const g = ctx.createLinearGradient(xA, 0, xx, 0); g.addColorStop(0, 'rgba(255,240,210,.0)'); g.addColorStop(.25, 'rgba(255,240,210,.5)'); g.addColorStop(1, 'rgba(255,240,210,.32)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(xA, FL + 40); ctx.lineTo(xx, FL + (xe < xA ? 10 : 20) * w); ctx.lineTo(xx, FL + 120); ctx.lineTo(xA, FL + 90); ctx.closePath(); ctx.fill(); }
      ctx.restore(); }
    // Aristoteles: ortada durur, ruloyu tutar; 'önünde'de başı kürsüye (geriye) döner, 'iki'de kapıya (öne)
    const back = t > tO + .15 && t < tI + .1;
    const s = 6.0;
    figure(ctx, K().standing(xA, FL + 70, s, 1, { sty: STY_ARI, lk: LK_ARI, seed: 31, idle: .45, hold: { N: K().rollUp } }, { ...K().chest, head: .04, headBack: back, headBackA: .08 }));
  });

  // P032 · ayrıntı · D04 · Masada yazılmış savunma rulosu; el onu bırakır
  //   D04@konuşma: kalem bırakılır (ara eylem); D04@yazdı: rulo sağdan kapanır; D04@beklemedi: el çekilir, rulo masada kalır
  // Yazı: Athenaios XV 697a'daki Savunma parçası (kaynak/athenaios_XV_696a-697b_grc.txt; aksansız büyük harf, programla kesildi):
  //   οὐ γὰρ ἄν ποτε Ἑρμείᾳ θύειν ὡς ἀθανάτῳ προαιρούμενος ὡς θνητῷ μνῆμα κατεσκεύαζον → aşağıdaki satırlar
  const AP = ['ΟΥΓΑΡΑΝΠΟΤΕΕΡΜΕΙΑ', 'ΘΥΕΙΝΩΣΑΘΑΝΑΤΩ', 'ΠΡΟΑΙΡΟΥΜΕΝΟΣ', 'ΩΣΘΝΗΤΩΜΝΗΜΑ', 'ΚΑΤΕΣΚΕΥΑΖΟΝ'];
  plan('P032', (ctx, st) => {
    const t = st.t, tY = PE('P032', 0), tB = PE('P032', 1), tK = Wd('D04', 'konuşma');
    baseT(ctx); K().cam(ctx, st, [960, 540, 1.0], [940, 560, 1.06]);
    // masa yüzü (ahşap) ve kenarı
    ctx.fillStyle = '#9A6A42'; ctx.fillRect(-400, -300, 2800, 1700);
    ctx.strokeStyle = 'rgba(60,34,18,.3)'; ctx.lineWidth = 2; const rg = rng(32); for (let i = 0; i < 24; i++) { const y = -200 + i * 60 + rg() * 20; ctx.beginPath(); ctx.moveTo(-400, y); ctx.bezierCurveTo(400, y + 10, 1200, y - 12, 2400, y + 6); ctx.stroke(); }
    // rulo: sol sarılı uç sabit, sağ uç 'yazdı'da sola sarılır
    const cl = ramp(t, tY - .1, tY + 1.1, E.io2), x0 = 400, wFull = 1060, w = lerp(wFull, 70, cl), y0 = 300, h = 420;
    ctx.save(); ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.fillRect(x0, y0, w, h); ctx.strokeRect(x0, y0, w, h);
    ctx.beginPath(); ctx.rect(x0 + 30, y0, w - 50, h); ctx.clip();
    const wr = ramp(t, st.at - .3, tK, E.lin); // son satır yazılıyor
    AP.forEach((s, i) => dipinto(ctx, s, x0 + 70, y0 + 60 + i * 74, 46, { col: 'rgba(58,36,22,.85)', align: 'left', w: .1, seed: 11 + i, p: i < AP.length - 1 ? 1 : .55 + .45 * wr }));
    ctx.restore();
    for (const xx of [x0, x0 + w]) { ctx.fillStyle = SK.papyrusD; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(xx - 32, y0 - 26, 64, h + 52, 28); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 2; for (const dx of [-14, 0, 14]) { ctx.beginPath(); ctx.moveTo(xx + dx, y0 - 18); ctx.lineTo(xx + dx, y0 + h + 18); ctx.stroke(); } }
    // kamış kalem: yazarken elde, 'konuşma'da rulonun yanına bırakılır
    const pd = ramp(t, tK - .2, tK + .4, E.io2);
    // el: Aristoteles'in yaşlı eli (kil, koyu kontur), koyu himation yeniyle sağ alttan girer. Önce yazar, 'yazdı'da sağ ucu sarar, 'beklemedi'de çekilir
    const lastX = x0 + 70 + 560 * (.55 + .45 * wr), wob = Math.sin(t * 11) * 6 * (1 - pd);
    let hx = lerp(lastX + 40, 1380, pd), hy = lerp(y0 + 360, 640, pd) + wob;
    if (cl > 0) { hx = lerp(hx, x0 + w + 40, Math.min(1, cl * 1.4)); hy = lerp(hy, y0 + h / 2 + 40, Math.min(1, cl * 1.4)); }
    const out = ramp(t, tB - .15, tB + .9, E.in2); hx += out * 700; hy += out * 520;
    const pen = pd < 1 ? [hx - 30, hy - 40] : null;
    if (pd >= 1) { ctx.save(); ctx.translate(1240, 820); ctx.rotate(-.25); ctx.fillStyle = '#C9A060'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.fillRect(-140, -6, 280, 12); ctx.strokeRect(-140, -6, 280, 12); ctx.restore(); }
    s2Hand(ctx, hx, hy, pen);
  });
  // yaşlı el (üstten, avuç aşağı): yen bileğe kadar (koyu himation, kıvrımlı); avuç bilekten geniş, dört ayrık parmak kaleme kıvrılır, başparmak ayrı.
  // (Tur 1: düz uzun kil ön kol + yuvarlak uç fallik okunuyordu; çıplak ön kol kaldırıldı.)
  function s2Hand(ctx, hx, hy, pen) {
    const ex = hx + 640, ey = hy + 520, a = Math.atan2(hy - ey, hx - ex), nx = Math.cos(a + PI / 2), ny = Math.sin(a + PI / 2), ux = Math.cos(a), uy = Math.sin(a);
    const P = (u, v) => [hx + ux * u + nx * v, hy + uy * u + ny * v];
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3.2;
    if (pen) { ctx.save(); ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(...P(30, -70)); ctx.lineTo(...P(150, 30)); ctx.stroke(); ctx.strokeStyle = '#C9A060'; ctx.lineWidth = 7; ctx.stroke(); ctx.restore(); }
    // yen: bileğe kadar geniş kumaş, ağzı hafif bol
    ctx.beginPath(); ctx.moveTo(...P(-40, -78)); ctx.quadraticCurveTo(...P(-30, 0), ...P(-40, 80)); ctx.lineTo(...P(-900, 160)); ctx.lineTo(...P(-900, -160)); ctx.closePath();
    ctx.fillStyle = '#5E2C18'; ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(201,112,63,.4)'; ctx.lineWidth = 3; for (const v of [-40, 10, 50]) { ctx.beginPath(); ctx.moveTo(...P(-70, v)); ctx.quadraticCurveTo(...P(-200, v * 1.3 + 14), ...P(-380, v * 1.6)); ctx.stroke(); }
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3.2;
    // avuç sırtı
    ctx.beginPath(); ctx.moveTo(...P(-44, -54)); ctx.quadraticCurveTo(...P(30, -78), ...P(78, -56)); ctx.lineTo(...P(86, 52)); ctx.quadraticCurveTo(...P(20, 70), ...P(-44, 54)); ctx.closePath(); ctx.fillStyle = SK.clay; ctx.fill(); ctx.stroke();
    // dört parmak: ayrı, kısa, uçları aşağı kıvrık
    for (let i = 0; i < 4; i++) { const v = -46 + i * 31, L = 52 - Math.abs(i - 1.4) * 7;
      ctx.beginPath(); ctx.moveTo(...P(72, v - 13)); ctx.quadraticCurveTo(...P(72 + L, v - 16), ...P(74 + L, v + 2)); ctx.quadraticCurveTo(...P(72 + L * .9, v + 15), ...P(72, v + 13)); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(...P(72 + L * .55, v - 9)); ctx.lineTo(...P(72 + L * .62, v + 9)); ctx.stroke(); ctx.lineWidth = 3.2; }
    // başparmak (altta, kaleme doğru)
    ctx.beginPath(); ctx.moveTo(...P(10, 52)); ctx.quadraticCurveTo(...P(60, 96), ...P(104, 84)); ctx.quadraticCurveTo(...P(112, 70), ...P(90, 62)); ctx.quadraticCurveTo(...P(50, 60), ...P(30, 40)); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.4)'; ctx.lineWidth = 1.8; for (const v of [-24, 8]) { ctx.beginPath(); ctx.moveTo(...P(-10, v)); ctx.quadraticCurveTo(...P(26, v + 6), ...P(56, v - 2)); ctx.stroke(); } // yaşlı elde tendon
    ctx.restore();
  }
  S2K.hand = s2Hand; // P026 (siir.js) da kullanır
})();
