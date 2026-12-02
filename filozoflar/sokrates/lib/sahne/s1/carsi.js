// CARSI seti, SAHİP-1: P007, P008, P009, P010, P011, P012, P013, P014, P016. Bu dosyayı yalnız bu sahip değiştirir.
// Agora: stoa, tezgâhlar, dağınık kalabalık (sıra yok), Dionysos tiyatrosunun önü, Tholos. Yalınayak Sokrates (LK_SOK).
// Hassasiyet: kalabalık sırasız; eğilen dizi yok; kalkık düz kol yok (işaret eden kol bükük); kalkan başın yanında değil (hale okunmasın).
'use strict';
(() => {
  const GY = 800; // çarşı zemini
  const TINT = 'rgba(10,12,20,.4)';
  // çarşı arka planı: gün ışığı sıcak ama vazo zemini koyu; stoa, tezgâhlar, uzak kalabalık (önbellekli)
  function agora(ctx, t, z, o = {}) {
    nightGlaze(ctx, { x: 960, y: 260, r: 1400, cool: 'rgba(60,64,80,.34)' });
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 960, 200, 1100, 'rgba(150,80,40,.16)'); ctx.restore();
    S1.stoa(ctx, o.sx0 ?? -100, o.sx1 ?? 2000, 300, 700, o.n ?? 12, { a: .85 });
    ctx.fillStyle = '#1A0E09'; ctx.fillRect(-1000, 714, 4000, 1000);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-1000, 714); ctx.lineTo(3000, 714); ctx.stroke();
    // uzak kalabalık: ayakta, dağınık, farklı boy ve yön (sprite)
    if (o.crowd !== false) { const r = rng(o.seed || 21), q = S1.q(z);
      for (let i = 0; i < (o.nc ?? 14); i++) { const x = -60 + r() * 2040, y = 720 + r() * 60, s = 1.9 + (y - 720) / 60 * .5, v = Math.floor(r() * 14), dir = r() < .5 ? 1 : -1, ph = r() * 9;
        if (o.avoid && o.avoid.some(([a, b]) => x > a && x < b)) continue;
        const lk = v % 5 === 4 ? S1.youth(v) : S1.man(v), f = S1.F(0, 0, s, dir, lk, { shN: .05 + (v % 3) * .1, elN: .25 + (v % 4) * .25 }, { seed: v }); f.tint = 'rgba(10,12,20,.64)';
        S1.stamp(ctx, S1.spr(`ag2_${v}_${dir}_${s.toFixed(2)}`, f, q), x + Math.sin(t * .3 + ph) * 3, y - 48 * s + Math.sin(t * 1.4 + ph) * .5); } }
  }
  // at (kırmızı figür; dörtnala 'uçan galop': ön bacaklar öne, arka bacaklar arkaya, ph ile salınır). (x, y): karın ortası, k ölçek, dir yön
  function horse(ctx, x, y, k, dir, ph, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k * dir, k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const lw = 2.2 / k, ink = SK.ink, cl = o.col || SK.clay;
    const leg = (hx, hy, a1, a2, L1, L2, far) => { // iki parçalı bacak, toynak
      const kx = hx + Math.sin(a1) * L1, ky = hy + Math.cos(a1) * L1, fx = kx + Math.sin(a2) * L2, fy = ky + Math.cos(a2) * L2;
      ctx.strokeStyle = ink; ctx.lineWidth = 11 + 2 * lw; ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(kx, ky); ctx.lineTo(fx, fy); ctx.stroke();
      ctx.strokeStyle = far ? SK.clayD : cl; ctx.lineWidth = 11; ctx.stroke();
      ctx.fillStyle = ink; ctx.beginPath(); ctx.ellipse(fx + Math.sin(a2) * 3, fy + 2, 6, 4, a2, 0, TAU); ctx.fill();
    };
    const g = Math.sin(ph), g2 = Math.sin(ph + 1.1);
    // uzak bacaklar (koyu)
    leg(48, 4, 1.2 + .35 * g, .6 + .5 * g2, 36, 40, true); leg(-50, 2, -1.0 - .3 * g, -.3 - .4 * g2, 36, 40, true);
    // kuyruk (siyah sır, dalgalı)
    ctx.fillStyle = ink; ctx.beginPath(); ctx.moveTo(-66, -22); ctx.bezierCurveTo(-92, -24 + 4 * g, -108, -6 + 6 * g, -116, 8 + 8 * g); ctx.bezierCurveTo(-104, 0 + 6 * g, -90, -10, -66, -12); ctx.closePath(); ctx.fill();
    // gövde, boyun, baş (tek kontur)
    const B = [[58, -12], [64, -34], [74, -58], [84, -76], [90, -84], [96, -90], [99, -82], [108, -72], [120, -56], [130, -42], [131, -34], [124, -30], [110, -36], [98, -46], [90, -38], [82, -18], [74, 2], [58, 14], [30, 18], [0, 16], [-38, 16], [-62, 8], [-72, -8], [-66, -24], [-40, -30], [0, -28], [36, -24]];
    ctx.beginPath(); spline(ctx, B, true, .9); ctx.fillStyle = cl; ctx.fill(); ctx.strokeStyle = ink; ctx.lineWidth = lw; ctx.stroke();
    // yele (siyah sır), kulak, göz, burun deliği, ağız, kas kazımaları
    ctx.fillStyle = ink; ctx.beginPath(); ctx.moveTo(92, -82); ctx.quadraticCurveTo(76, -70, 64, -40); ctx.lineTo(56, -26); ctx.quadraticCurveTo(64, -58, 84, -86); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(94, -86); ctx.lineTo(92, -100); ctx.lineTo(100, -88); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.ellipse(104, -70, 2.4, 1.8, .6, 0, TAU); ctx.fill();
    ctx.lineWidth = 1.4 / k * 1.4; ctx.beginPath(); ctx.moveTo(126, -40); ctx.lineTo(122, -38); ctx.moveTo(130, -34); ctx.lineTo(120, -34); ctx.moveTo(106, -64); ctx.quadraticCurveTo(112, -50, 104, -42);
    ctx.moveTo(40, -20); ctx.quadraticCurveTo(50, -4, 44, 12); ctx.moveTo(-40, -22); ctx.quadraticCurveTo(-30, -4, -42, 12); ctx.stroke();
    // dizgin (kırmızı figür ince sır çizgisi)
    ctx.strokeStyle = '#7A3A22'; ctx.lineWidth = 2.2 / k * 1.4; ctx.beginPath(); ctx.moveTo(118, -38); ctx.quadraticCurveTo(90, -30, 62, -44); ctx.stroke();
    // yakın bacaklar
    leg(54, 6, .9 + .35 * g, .4 + .5 * g2, 36, 40, false); leg(-46, 4, -.7 - .3 * g, -.1 - .4 * g2, 36, 40, false);
    ctx.restore();
  }
  // İskit başlığı (sivri, enseyi örten; motorun baş dönüşümüyle, geriye bakışta aynalı)
  const capExtra = (G, J) => G.at(J.neckT, J.headA, () => { const g = G.g, p = G.p || {}; if (G.hb) { g.scale(-1, 1); g.rotate(G.hbA ?? .15); }
    G.part(c => spline(c, [[5.2, -9.4], [3.6, -13.4], [-.6, -15.8], [-3.8, -18.6], [-2.2, -21.4], [-7.4, -16.6], [-8.8, -10], [-9.0, -2.4], [-7.6, 3.2], [-3.4, 3.6], [-2.6, -3], [.6, -8.4]], true, .85), { fill: '#7A3A22', outline: SK.ink, olW: .3 });
    G.paint(c => { for (let i = 0; i < 4; i++) { c.moveTo(-7.6 + i * .3, -12 + i * 4); c.lineTo(-3 + i * .4, -12.6 + i * 4); } }, SK.clay, .35, false); });

  // P007 · geniş · B01 · Çarşı: stoa, tezgâhlar, dağınık kalabalık; yalınayak Sokrates yürür (adım aracı: lib/vazo/walk.js)
  //   (ara) 'yalınayak': kamera Sokrates'i izler · B01@durduruyor: bir tezgâhçının önünde durur, adam dönüp bakar
  plan('P007', (ctx, st) => {
    const t = st.t, tD = S1.ev('P007', 0), tI = Wd('B01', 'insanları');
    const s = 3.3, x0 = 330, d = 560 * ramp(t, st.at - .4, tD, t => t < .85 ? t / .85 * .93 : .93 + (t - .85) / .15 * .07), stand = ramp(t, tD - .35, tD + .15, E.io2);
    const cz = lerp(1.0, 1.06, E.sine(st.p));
    S1.cam(ctx, lerp(880, 1000, E.sine(ramp(t, st.at, tD + 1))), 610, cz + .1);
    agora(ctx, t, cz, { avoid: [[820, 1260]] });
    // tezgâhlar ve tezgâhçılar
    S1.stall(ctx, 1500, GY, 1.5, 4);
    const turn = ramp(t, tD - .1, tD + .5, E.io2);
    S1.fig(ctx, S1.F(1110, GY - 10, 3.2, turn > .5 ? -1 : 1, S1.man(2), { torso: .12 * (1 - turn), neck: .1, head: .1 - .25 * turn + .04 * Math.sin(t * 3) * (1 - turn), shN: .7 * (1 - turn) + .15, elN: 1.2 * (1 - turn) + .3, shF: .6 * (1 - turn), elF: 1.0 }, { seed: 12 }), TINT);
    S1.stall(ctx, 1080, GY + 6, 1.55, 9);
    S1.fig(ctx, S1.F(1660, GY - 6, 3.0, -1, S1.man(6), { shN: .4, elN: 1.0, head: -.05 }, { seed: 14 }), TINT);
    // önde dağınık iki kişi (konuşur; araları açık)
    S1.fig(ctx, S1.F(180, GY + 120, 3.8, 1, S1.man(4), { shN: .25, elN: .9 + .2 * Math.sin(t * 2.2), handN: 'open' }, { seed: 15 }), TINT);
    S1.fig(ctx, S1.F(1820, GY + 140, 3.9, -1, S1.youth(3), { shN: .1, elN: .4 }, { seed: 16 }), TINT);
    // Sokrates yürür; 'insanları'nda başını tezgâha çevirir, 'durduruyor'da durur, eli açılır
    const ask = ramp(t, tD, tD + .6, E.outBack);
    S1.walk(ctx, x0, GY, s, 1, d, LK_SOK, { tint: 'rgba(10,12,20,.15)', stand, seed: 3, p: { head: .06 * ramp(t, tI, tI + .5), ...(stand > .5 ? { shN: .35 + .25 * ask, elN: .9 - .2 * ask, handN: 'open' } : {}) } });
  }, { over: () => {} });

  // P008 · orta · B02 · Sokrates ve komutan (Lakhes, ad yok) karşılıklı ama yan yana (masa yok); komutan kalkanına dayanır, miğferi elinde
  //   (ara) 'komutana': Sokrates başını çevirir, eli açılır · 'emin': komutan çenesini kaldırır
  //   B02@kalır: komutan kalkanı yere sağlam basar · B02@kaçmaz: başını iki yana sallar
  plan('P008', (ctx, st) => {
    const t = st.t, tKo = Wd('B02', 'komutana'), tEm = Wd('B02', 'emin'), tKa = S1.ev('P008', 0), tKc = S1.ev('P008', 1);
    const cz = lerp(1.22, 1.3, E.sine(st.p));
    S1.cam(ctx, lerp(980, 1010, E.sine(st.p)), 600, cz);
    agora(ctx, t, cz, { nc: 8, seed: 31, avoid: [[600, 1400]] });
    const s = 5.4;
    // Sokrates (solda, sağa bakar)
    const tl = ramp(t, tKo - .2, tKo + .5, E.io2);
    const fS = S1.F(700, GY + 40, s, 1, LK_SOK, { head: .05 * tl, shN: .2 + .25 * tl, elN: .9 + .3 * tl, handN: 'open' }, { seed: 3 });
    S1.fig(ctx, fS, TINT);
    // komutan (sağda, sola bakar): kalkan önünde yere dayalı, yakın el kalkanın kenarında; uzak elde miğfer
    const chin = ramp(t, tEm - .1, tEm + .5, E.io2), plant = ramp(t, tKa - .15, tKa + .2, E.in2), shake = ramp(t, tKc - .05, tKc + .1) * (1 - ramp(t, tKc + 1.1, tKc + 1.5)) * Math.sin((t - tKc) * 15);
    const shY = lerp(GY + 40 - 28, GY + 40 - 8, plant) + settle(t, tKa + .2, 4, 3, 7), shX = 1150;
    const fK = S1.F(1290, GY + 40, s * 1.03, -1, S1.man(1, { beard: 'short', robeCol: '#8E4826', himCol: '#5E2C18' }),
      { neck: -.06 * chin, head: -.08 * chin + .18 * shake, torso: .04, mouthFlat: true }, { seed: 41,
        ik: { hN: [shX + 40, shY - 145 + 6 * plant] },
        });
    fK.p.shF = .1; fK.p.elF = .55; fK.p.handF = 'fist';
    S1.fig(ctx, fK, TINT);
    // kalkan (aspis): önden görünür yuvarlak, yere dayalı, kalça hizasında; kenar bandı ve içte boş (arma/simge yok)
    ctx.save(); ctx.translate(shX, shY - 100);
    ctx.fillStyle = SK.clayD; ctx.beginPath(); ctx.ellipse(0, 0, 92, 100, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.stroke();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(0, 0, 76, 84, 0, 0, TAU); ctx.stroke();
    ctx.fillStyle = 'rgba(14,9,7,.18)'; ctx.beginPath(); ctx.ellipse(10, 6, 76, 84, 0, 0, TAU); ctx.fill();
    ctx.restore();
    // miğfer: komutanın ayağının dibinde, yerde (Korinth tipi; tepelik kırmızı)
    ctx.save(); ctx.translate(1420, GY + 40 - 4); ctx.scale(5.2, 5.2); ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = .5; ctx.beginPath(); spline(ctx, HELMET.map(([x, y]) => [x, y - 2]), true, .9); ctx.fill(); ctx.stroke();
    ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.moveTo(2, -8.4); ctx.quadraticCurveTo(4.6, -10.4, 6.2, -8.6); ctx.quadraticCurveTo(4, -8, 2, -8.4); ctx.fill();
    ctx.fillStyle = '#7A3A22'; ctx.beginPath(); spline(ctx, [[4.6, -16.6], [2, -19.4], [-2.4, -20.6], [-7, -19.4], [-10.4, -16], [-11.8, -11.4], [-10.4, -11], [-9.6, -14.4], [-6, -16.8], [-1.4, -17.2], [2, -16.6]], true, .9); ctx.fill(); ctx.stroke(); ctx.restore();
    if (plant > .9 && t < tKa + .7) { const u = (t - tKa - .15) / .55; dustBurst(ctx, t, tKa + .15, shX, GY + 40, 14, `rgba(150,90,50,${(.4 * (1 - u)).toFixed(3)})`, 90, 7); }
    // komutanın kalkan tutan eli kalkanın önünde
    S1.arm(ctx, fK, { tint: TINT, sleeve: false });
  }, { over: () => {} });

  // P009 · yakın · B03 · Sokrates sorar (profil, el açık); arkada stoa sütunları
  //   (ara) B03@Peki: el kalkar (dirsek bükük, avuç yukarı) · B03@savaşanlar: avuç döner, baş hafif eğilir
  plan('P009', (ctx, st) => {
    const t = st.t, tP = Wd('B03', 'Peki'), tSv = Wd('B03', 'savaşanlar'), tSo = Wd('B03', 'soruyor');
    const cz = lerp(1.0, 1.05, E.sine(st.p));
    S1.cam(ctx, 960, 540, cz);
    nightGlaze(ctx, { x: 1300, y: 300, r: 1300, cool: 'rgba(60,64,80,.34)' });
    ctx.save(); ctx.globalAlpha = .55; for (let i = 0; i < 5; i++) column(ctx, 1000 + i * 260, 60, 1080, 120, '#4A2414', SK.ink); ctx.restore();
    const up = ramp(t, tP - .2, tP + .5, E.outBack), turn = ramp(t, tSv - .1, tSv + .6, E.io2), nod = ramp(t, tSo - .2, tSo + .4) * (1 - ramp(t, tP, tP + .5));
    const s = 19, px = 520, py = 1330;
    const f = { x: px, y: py, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 9, idle: .5, faceW: 1.1,
      p: { torso: .05, neck: .05 + .08 * nod - .04 * up, head: .04 + .1 * nod + .06 * turn, handN: 'open', wrN: -.6 - .5 * turn, mouthFlat: false, mouthOpen: .25 * Math.max(0, Math.sin((t - st.at) * 9)) * ramp(t, tP, tP + .2) * (1 - ramp(t, Wd('B03', 'İskitler') - .3, Wd('B03', 'İskitler'))) },
      ik: { hN: [px + lerp(14, 24, up) * s, py - lerp(14, 30, up) * s] }, noFarArm: true };
    const tint = 'rgba(16,22,34,.3)';
    shadedFigure(ctx, f, { tint }); S1.arm(ctx, f, { tint });
  }, { over: () => {} });

  // P010 · geniş · B03@İskitler · Vazo frizi gibi: İskit atlı okçular geri çekilirken dönüp ok atar
  //   (ara) 'geri': ilk ok bırakılır · 'savaşır': ikinci atlı oku bırakır · B03@korkak: atlılar çerçeveden çıkar
  //   Hassasiyet: yay gergin, kollar bükük (selam okunmasın); ok kimseye saplanmaz (hedef kadrajda yok)
  plan('P010', (ctx, st) => {
    const t = st.t, tG = Wd('B03', 'geri'), tSa = Wd('B03', 'savaşır'), tKo = S1.ev('P010', 0);
    S1.cam(ctx, 960, 540, lerp(1.0, 1.04, st.p));
    nightGlaze(ctx, { x: 960, y: 540, r: 1200, cool: 'rgba(48,40,36,.3)' });
    // friz çerçevesi: üstte meander, altta dil frizi (vazo kuşağı)
    meander(ctx, -100, 2020, 150, 54, SK.clay, SK.glaze); ctx.fillStyle = SK.clay; ctx.fillRect(-100, 820, 2120, 8);
    tongues(ctx, -100, 2020, 840, 40, SK.clay);
    const R = [[1100, 0, 0], [1560, 1.3, .4], [650, 2.4, 1.05]]; // [başlangıç x, faz, atış gecikmesi]
    const tShot = [tG - .1, tSa - .1, tSa + .5];
    R.forEach(([x0, ph0, del], i) => {
      const run = (t - st.at) * 160 + 900 * E.in2(ramp(t, tKo - .2, st.end + .3, E.lin)); // sola dörtnala; 'korkak'ta hızlanıp çıkar
      const x = x0 - run, ph = (t - st.at) * 11 + ph0, by = 680 + Math.sin(ph * 2) * 5, k = 1.75;
      horse(ctx, x, by, k, -1, ph);
      // atlı: atın sırtında, at yönüne (sola) dönük; baş geriye (sağa) döner, oku sağa bırakır
      const tsI = tShot[i], draw = ramp(t, tsI - 1.0, tsI - .1, E.io2) * (1 - ramp(t, tsI, tsI + .12)) + ramp(t, tsI + .7, tsI + 1.6, E.io2) * (i === 0 ? 1 : 0);
      const s = 3.2, px = x - 4, py = by - 30 * k - 6;
      const sh = [px + 3 * s, py - 27 * s], bowH = [sh[0] + 30 * s, sh[1] + 2 * s], strH = [lerp(bowH[0] - 8 * s, sh[0] + 6 * s, draw), sh[1] + 1 * s];
      const f = { x: px, y: py, s, dir: -1, sty: STY.red, seed: 80 + i, idle: .3,
        lk: { rf: true, beard: i === 1 ? 'pointed' : 'short', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'short', khiton: { col: '#7A3A22', edge: 1.2, sleeve: false }, noBelt: true },
        p: { torso: -.12, neck: -.05, head: .05, headBack: true, headBackA: .1, hipN: 1.2, knN: 1.9, hipF: 1.05, knF: 1.7, handN: 'fist', handF: 'fist', mouthFlat: true },
        ik: { hF: bowH, hN: strH }, extra: (G, J) => { G.hb = true; G.hbA = .1; capExtra(G, J); } };
      figure(ctx, f);
      // yay (iskit yayı: çift kıvrım) ve kiriş, ok
      ctx.save(); ctx.translate(bowH[0], bowH[1]); ctx.strokeStyle = SK.ink; ctx.lineWidth = 5; ctx.lineCap = 'round';
      const bend = 1 + .5 * draw, L = 13 * s;
      ctx.beginPath(); ctx.moveTo(-2 * s * bend, -L); ctx.bezierCurveTo(3 * s * bend, -L * .7, 4 * s * bend, -L * .25, 1 * s, 0); ctx.bezierCurveTo(4 * s * bend, L * .25, 3 * s * bend, L * .7, -2 * s * bend, L); ctx.stroke();
      ctx.strokeStyle = SK.clayL; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(-2 * s * bend, -L); ctx.lineTo(strH[0] - bowH[0], strH[1] - bowH[1]); ctx.lineTo(-2 * s * bend, L); ctx.stroke();
      ctx.restore();
      const loaded = t < tsI || t > tsI + .7;
      if (loaded && draw > .05) { ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(strH[0], strH[1]); ctx.lineTo(bowH[0] + 6 * s, bowH[1]); ctx.stroke(); }
      if (t >= tsI && t < tsI + 1.2) { const u = (t - tsI) / 1.2, ax = bowH[0] + 6 * s + u * 900, ay = bowH[1] - 20 * Math.sin(u * PI) * 3; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(ax - 60, ay + 4 * u); ctx.lineTo(ax, ay); ctx.stroke(); }
    });
  }, { over: () => {} });

  // P011 · ters açı · B04 · Komutanın yüzü: kaşları çatılır, susar (ters açı: P008'de sola bakıyordu, burada sağa)
  //   (ara) 'tanımı': kaş iner · 'dağılıyor': bakış aşağı kayar, ağız kapalı
  plan('P011', (ctx, st) => {
    const t = st.t, tT = Wd('B04', 'tanımı'), tD = Wd('B04', 'dağılıyor');
    S1.cam(ctx, lerp(960, 940, st.p), 540, lerp(1.0, 1.06, E.sine(st.p)));
    nightGlaze(ctx, { x: 700, y: 300, r: 1300, cool: 'rgba(60,64,80,.34)' });
    ctx.save(); ctx.globalAlpha = .5; for (let i = 0; i < 4; i++) column(ctx, 120 + i * 300, 60, 1080, 120, '#4A2414', SK.ink); ctx.restore();
    const sc = ramp(t, tT - .1, tT + .4, E.io2), dn = ramp(t, tD, tD + .5, E.io2), s = 24;
    const f = { x: 1060, y: 1500, s, dir: 1, sty: STY.red, seed: 41, idle: .3, faceW: 1.15, noFarArm: true,
      lk: S1.man(1, { beard: 'short', robeCol: '#8E4826', himCol: '#5E2C18' }),
      p: { torso: 0, neck: .02 + .06 * dn, head: .02 + .08 * dn, scowl: .8 * sc, brow: .4 * sc, mouthFlat: true, shN: .05, elN: .2, handN: 'flat', blink: dn > .5 ? .35 : undefined } };
    shadedFigure(ctx, f, { tint: 'rgba(16,22,34,.32)' });
  }, { over: () => {} });

  // P012 · orta · B04@Devlet · Bir devlet adamı Sokrates'ten öfkeyle uzaklaşır; çevredekiler fısıldaşır
  //   (ara) 'sorduğunda': Sokrates eli açık sorar · B04@nefret: adam elini savurur (geriye, dirsek bükük), döner gider · 'ediyor': fısıldaşanlar başlarını yaklaştırır
  plan('P012', (ctx, st) => {
    const t = st.t, tSo = Wd('B04', 'sorduğunda'), tN = S1.ev('P012', 0), tEd = Wd('B04', 'ediyor');
    const cz = lerp(1.18, 1.26, E.sine(st.p));
    S1.cam(ctx, lerp(960, 1010, E.sine(st.p)), 620, cz);
    agora(ctx, t, cz, { nc: 7, seed: 44, avoid: [[500, 1500]] });
    const s = 4.8;
    const ask = ramp(t, tSo - .2, tSo + .5, E.io2);
    S1.fig(ctx, S1.F(640, GY + 30, s, 1, LK_SOK, { shN: .25 + .3 * ask, elN: .9 + .3 * ask, handN: 'open', head: .04 }, { seed: 3 }), TINT);
    // devlet adamı: zengin himation; 'nefret'te kolunu geriye savurur ve döner, sonra sağa yürür
    const fl = ramp(t, tN - .25, tN + .15, E.out3) * (1 - ramp(t, tN + .4, tN + .9, E.io2)), turned = t > tN + .3;
    const lkD = S1.man(3, { beard: 'full', robeCol: '#B0603A', himCol: '#4A2414', old: false, hairCol: undefined });
    if (!turned) S1.fig(ctx, S1.F(1010, GY + 30, s * 1.02, -1, lkD, { torso: -.04 - .06 * ramp(t, tSo, tN), head: -.12 * ramp(t, tSo, tN), scowl: .7, shN: -1.0 * fl + .05, elN: .5 - .3 * fl, handN: 'flat', shF: .1, elF: .5 }, { seed: 50 }), TINT);
    else { const d = 380 * ramp(t, tN + .3, st.end + .4, E.lin);
      S1.walk(ctx, 1010, GY + 30, s * 1.02, 1, d, lkD, { tint: TINT, seed: 50, lean: .14, p: { scowl: .7, head: .05 } }); }
    // fısıldaşanlar (sağ önde ve solda): biri ötekinin kulağına eğilir (araları açık); 'ediyor'da yaklaşır
    const w = ramp(t, tEd - .3, tEd + .4, E.io2);
    S1.fig(ctx, S1.F(1470, GY + 70, 4.2, 1, S1.man(5), { torso: .08 + .1 * w, neck: .12 + .1 * w, head: .1, shN: .5, elN: 2.75, handN: 'flat' }, { seed: 52 }) /* K4: el ağız yanında (fısıltı), göğüste avuç avuca dua eli okunmasın */, TINT);
    S1.fig(ctx, S1.F(1640, GY + 70, 4.1, -1, S1.youth(2), { head: -.05, shN: .02, elN: .25 }, { seed: 53 }), TINT);
    S1.fig(ctx, S1.F(260, GY + 90, 4.3, 1, S1.man(9), { torso: .1 * w, neck: .1 + .08 * w, head: .08, shN: .5, elN: 2.75, handN: 'flat' }, { seed: 54 }), TINT);
    S1.fig(ctx, S1.F(440, GY + 90, 4.2, -1, S1.man(8), { head: -.04, shN: .02, elN: .3 }, { seed: 55 }), TINT);
  }, { over: () => {} });

  // P013 · geniş · B06 · Sokrates'in peşinde gençler (dağınık, adımları farklı); içlerinden biri öne çıkar
  //   (ara) B06@soru: bir genç işaret parmağıyla göğüs hizasında soru sorar · B06@Bunlardan: Platon gruptan öne çıkar · B06@Platon: başını kaldırır (yüzü ilk kez)
  plan('P013', (ctx, st) => {
    const t = st.t, tSo = Wd('B06', 'soru'), tBu = Wd('B06', 'Bunlardan'), tPl = S1.ev('P013', 0);
    const v = 105, lt = t - st.at, sx = 520 + v * lt; // Sokrates'in konumu (kamera izler)
    const cz = 1.1 + .06 * E.sine(st.p);
    S1.cam(ctx, sx + 200, 600, cz);
    agora(ctx, t, cz, { sx0: -200, sx1: 2800, n: 16, nc: 18, seed: 61 });
    const s = 3.2;
    S1.walk(ctx, 520 + 30, GY, s, 1, v * lt, LK_SOK, { tint: 'rgba(10,12,20,.15)', seed: 3, p: { head: .04 } });
    // gençler: farklı aralık, boy ve adım; biri 'soru'da işaret eder; Platon 'Bunlardan'da hızlanır, 'Platon'da başını kaldırır
    const Y = [[-190, GY + 46, 3.15, 1], [-330, GY - 22, 2.85, 2], [-450, GY + 70, 3.25, 3], [-590, GY - 4, 2.95, 4]];
    Y.forEach(([off, gy, sc, i]) => {
      const isP = i === 2, ahead = isP ? 150 * ramp(t, tBu, tPl, E.io2) : 0;
      const pt = i === 1 ? ramp(t, tSo - .2, tSo + .3, E.io2) * (1 - ramp(t, tSo + 1.4, tSo + 1.9)) : 0;
      const lk = isP ? S1.PLA : S1.youth(i);
      const hx = 550 + off + v * lt + ahead + 4 * sc, hy = gy - 88 * sc, Lp = isP ? .3 + .3 * ramp(t, tPl - .15, tPl + .5) : 0;
      S1.walk(ctx, 550 + off, gy, sc, 1, v * lt + ahead, lk, { tint: isP ? 'rgba(10,12,20,.15)' : TINT, light: isP ? S1.faceLight(hx, hy, 22 * sc, Lp) : null, seed: 90 + i, lean: .06,
        p: { head: isP ? lerp(.32, -.08, ramp(t, tPl - .15, tPl + .5, E.io2)) : .02 * i, neck: isP ? lerp(.2, 0, ramp(t, tPl - .15, tPl + .5)) : 0, ...(pt > .02 ? { shN: lerp(.1, .55, pt), elN: lerp(.3, 1.35, pt), handN: 'point' } : {}) } });
    });
  }, { over: () => {} });

  // P014 · orta · B07 · Dionysos tiyatrosunun önünde Platon, kolunda rulolar; Sokrates konuşur, Platon dinler
  //   (ara) 'tiyatronun': kamera tiyatro basamaklarından aşağı iner · 'dinledi': Platon başını Sokrates'e çevirir
  //   'yazdığı': ruloları mangalın üstüne uzatır · B07@ateşe: ruloları bırakır; alev yükselir (tek sıcak nokta, mangalda)
  plan('P014', (ctx, st) => {
    const t = st.t, tTi = Wd('B07', 'tiyatronun'), tDi = Wd('B07', 'dinledi'), tYa = Wd('B07', 'yazdığı'), tAt = S1.ev('P014', 0), tAtt = Wd('B07', 'attı');
    const dn = ramp(t, st.at, tTi + .8, E.io3), cz = lerp(1.0, 1.08, dn);
    S1.cam(ctx, 960, lerp(430, 560, dn), cz);
    nightGlaze(ctx, { x: 960, y: 200, r: 1400, cool: 'rgba(54,60,80,.36)' });
    // tiyatro: yamaca oyulmuş taş oturma sıraları (yay), önde orkestra zemini
    for (let k = 0; k < 9; k++) { const y = 120 + k * 58, rx = 1300 - k * 40;
      ctx.fillStyle = k % 2 ? '#2A150C' : '#33190E'; ctx.beginPath(); ctx.ellipse(960, y + 520, rx, 520, 0, PI, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(201,112,63,.45)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(960, y + 520, rx, 520, 0, PI * 1.04, PI * 1.96); ctx.stroke(); }
    for (let a = -3; a <= 3; a++) { ctx.strokeStyle = 'rgba(201,112,63,.3)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(960 + a * 120, 640); ctx.lineTo(960 + a * 260, 120); ctx.stroke(); }
    S1.floor(ctx, 640, { fill: '#1A0E09' });
    const s = 6.0;
    // Sokrates (solda, sağa bakar), konuşur
    const talk = Math.max(0, Math.sin((t - st.at) * 7)) * .3;
    S1.fig(ctx, S1.F(700, GY + 90, s, 1, LK_SOK, { shN: .35 + .1 * Math.sin((t - st.at) * 1.7), elN: 1.1, handN: 'open', mouthFlat: false, mouthOpen: talk * (1 - ramp(t, tYa - .3, tYa)) }, { seed: 3 }), TINT);
    // mangal Platon'un önünde (sağda); 'ateşe'de alev büyür
    const fire = .12 + .88 * ramp(t, tAt + .15, tAtt + .4, E.out3) + .05 * Math.sin(t * 7);
    const bx = 1120, by = GY + 90;
    // Platon: rulolar yakın kolunda; 'dinledi'de baş Sokrates'e döner (yön değişir), 'yazdığı'da kollar mangala uzanır, 'ateşe'de bırakır
    const lis = ramp(t, tDi - .2, tDi + .4, E.io2), reach = ramp(t, tYa - .1, tAt, E.io2) * (1 - ramp(t, tAt + .5, tAt + 1.2, E.io2) * .6), drop = t > tAt;
    const fP = S1.F(1330, GY + 90, s * .98, -1, S1.PLA, { head: .1 - .1 * lis, neck: .05, torso: .05 + .12 * reach, shN: .3 + .5 * reach, elN: 1.5 - .9 * reach, handN: drop ? 'open' : 'fist', shF: .3 + .4 * reach, elF: 1.3 - .7 * reach }, { seed: 23,
      hold: drop ? undefined : { N: G => { for (let k = 0; k < 3; k++) G.part(c => c.roundRect(-6 + k * 2.2, 2 + k * 1.6, 12, 3.2, 1.5), { fill: SK.clayL, cutW: .3 }); } } });
    S1.fig(ctx, fP, TINT);
    // düşen rulolar
    if (drop) { const u = clamp((t - tAt) / .45); for (let k = 0; k < 3; k++) { const x = lerp(bx + 70 - k * 18, bx - 10 + k * 18, u), y = lerp(GY - 140 + k * 6, by - 115, E.in2(u)); if (u < 1) S1.roll(ctx, x, y, 60, .3 + k * .4 + u * 2, 1); } }
    S1.brazier(ctx, bx, by, 1.6, t, clamp(fire));
  }, { over: () => {} });

  // P016 · orta · B09 · Tholos (yuvarlak yapı, alçak eğimli kiremit dam, sütunlu) önünde beş adam; görevli bir yönü gösterir
  //   (ara) B09@çağırdı: görevli işaret eder (kol bükük, göğüs hizası) · B09@idam: ışık soğur
  //   B09@Dördü: dördü sola yürür · B09@evine: Sokrates ters yöne (sağa), tek başına yürür
  function tholos(ctx, x, gy, s) {
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s);
    ctx.fillStyle = '#3A1D10'; ctx.fillRect(-360, -330, 720, 330);
    for (let i = 0; i < 9; i++) { const u = i / 8, cx = -330 + u * 660, w = 30 + 10 * Math.sin(u * PI); column(ctx, cx, -310, -10, w, SK.clayD, SK.ink); }
    ctx.fillStyle = SK.clayD; ctx.beginPath(); ctx.moveTo(-380, -350); ctx.lineTo(380, -350); ctx.lineTo(380, -312); ctx.quadraticCurveTo(0, -282, -380, -312); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.stroke();
    // alçak eğimli kiremit dam (kubbe değil; tepede küçük kiremit süs)
    ctx.fillStyle = '#6E331B'; ctx.beginPath(); ctx.moveTo(-410, -350); ctx.lineTo(-20, -440); ctx.lineTo(20, -440); ctx.lineTo(410, -350); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.5)'; for (let k = -7; k <= 7; k++) { ctx.beginPath(); ctx.moveTo(k * 52, -352); ctx.lineTo(k * 3, -436); ctx.stroke(); }
    // yuvarlaklık: basamak ve arşitrav kavisli (önden bakışta yay), dam saçağı elips
    ctx.fillStyle = SK.clay; ctx.beginPath(); ctx.moveTo(-390, -18); ctx.quadraticCurveTo(0, 22, 390, -18); ctx.lineTo(390, 0); ctx.quadraticCurveTo(0, 40, -390, 0); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.stroke();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-380, -312); ctx.quadraticCurveTo(0, -282, 380, -312); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0, -350, 410, 26, 0, 0, PI); ctx.fillStyle = '#5A2A16'; ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  plan('P016', (ctx, st) => {
    const t = st.t, tC = Wd('B09', 'çağırdı'), tI = Wd('B09', 'idam'), tDo = S1.ev('P016', 0), tEv = S1.ev('P016', 1);
    const cz = lerp(1.0, 1.06, E.sine(st.p));
    S1.cam(ctx, lerp(940, 1000, E.sine(st.p)), 540, cz);
    nightGlaze(ctx, { x: 960, y: 260, r: 1400, cool: 'rgba(60,64,80,.34)' });
    tholos(ctx, 960, 720, 1.0);
    ctx.fillStyle = '#1A0E09'; ctx.fillRect(-1000, 720, 4000, 1000); ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-1000, 720); ctx.lineTo(3000, 720); ctx.stroke();
    const cold = ramp(t, tI - .2, tI + 1, E.sine), tint = `rgba(10,14,26,${(.38 + .18 * cold).toFixed(3)})`;
    const s = 3.6;
    // görevli (solda, sağa bakar): 'çağırdı'da işaret eder (sola, kendi arkası değil: gidilecek yön sol); kol bükük, göğüs hizası
    const pt = ramp(t, tC - .2, tC + .4, E.io2) * (1 - ramp(t, tDo + .3, tDo + .9));
    S1.fig(ctx, S1.F(420, GY + 10, s, 1, S1.man(0, { beard: 'long', robeCol: '#8E4826', himCol: '#4A2414' }), { shF: -.5 * pt - .05, elF: .5 + .3 * pt, handF: pt > .5 ? 'point' : 'flat', shN: .15, elN: .6, head: -.03 }, { seed: 62 }), tint);
    // dördü: 'Dördü'de sola yürür (farklı gecikme ve adım)
    const four = [[740, 1, 0, 0], [880, 6, .15, 38], [1060, 4, .05, -12], [1170, 9, .25, 52]];
    four.forEach(([x, v, dl, dy], i) => { const lk = S1.man(v); const go = t > tDo + dl;
      if (!go) S1.fig(ctx, S1.F(x, GY + 10 + dy, s * (1 + dy / 900), -1, lk, { shN: .05, elN: .3 + .2 * (i % 2), head: .04 * Math.sin(t * .7 + i) }, { seed: 63 + i }), tint);
      else S1.walk(ctx, x, GY + 10 + dy, s * (1 + dy / 900), -1, 120 * (t - tDo - dl), lk, { tint: TINT, seed: 63 + i, p: { head: .02 } }); });
    // Sokrates: 'evine'de döner, sağa tek başına yürür
    const goS = t > tEv;
    if (!goS) S1.fig(ctx, S1.F(1380, GY + 24, s, -1, LK_SOK, { shN: .05, elN: .4, head: .06 * ramp(t, tDo, tDo + .5) }, { seed: 3 }), tint);
    else S1.walk(ctx, 1380, GY + 24, s, 1, 115 * (t - tEv), LK_SOK, { tint: TINT, seed: 3 });
  }, { over: () => {} });
})();
