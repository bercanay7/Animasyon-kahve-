// KACIS seti, SAHİP-2: P033, P034. Bu dosyayı yalnız bu sahip değiştirir.
// Atina'dan kaçış: gece değil alacakaranlık (açık zemin, sıcak alçak ışık); Lykeion kapısı; duvarların arasında rulolar; kıyı ve tekne.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js). Her olay PE()/Wd() çapasına bağlı. Omuzda torba (kayış), sopa yok.
'use strict';
(() => {
  const K = () => S2K;
  // alacakaranlık göğü: açık krem → sıcak pembe-okra (karanlık değil)
  function dusk(ctx, y1) { const g = ctx.createLinearGradient(0, -300, 0, y1); g.addColorStop(0, '#F2E2C6'); g.addColorStop(1, '#E8BE96'); ctx.fillStyle = g; ctx.fillRect(-1000, -500, 4000, y1 + 500); }

  // P033 · geniş · D05 · Aristoteles kapıdan çıkar; arkasında okul ve rulolar; yol denize iner (BEDEL)
  //   D05@okulunu: kapıdan çıkar (ara eylem: plan başında eşikte). D05@bırakıyor: durur, başını kapıya, geriye çevirir (önce baş).
  //   'bırakıyor'dan 0,7 sn sonra yürümeye devam eder (D05@ayrılıyor'da yolda), teknenin içine geçer. D05@halkis: tekne kıyıdan ayrılır.
  plan('P033', (ctx, st) => {
    const t = st.t, tB = PE('P033', 0), tH = PE('P033', 1), tA = Wd('D05', 'ayrılıyor');
    baseT(ctx); K().cam(ctx, st, [900, 560, 1.0], [1020, 580, 1.06]);
    lightGround(ctx, { x: 1200, y: 400, r: 1500 }); dusk(ctx, 700);
    const FL = 860, HZ = 700;
    // deniz (sağda) ve uzak Euboia kıyısı
    ctx.fillStyle = '#D6B48E'; ctx.beginPath(); spline(ctx, [[1000, HZ], [1300, HZ - 34], [1700, HZ - 20], [2100, HZ - 40], [2600, HZ - 6]], false, .8); ctx.lineTo(2600, HZ + 4); ctx.lineTo(1000, HZ + 4); ctx.closePath(); ctx.fill();
    K().sea(ctx, 900, 2800, HZ, 1200, t, { n: 40, col: '#A7B0A4' });
    // kıyı: soldan sağa inen toprak yol, kumsal
    ctx.fillStyle = '#D2AC80'; ctx.beginPath(); ctx.moveTo(-600, FL - 200); ctx.lineTo(820, FL - 200); ctx.quadraticCurveTo(1040, FL - 196, 1120, FL + 40); ctx.lineTo(1180, 1400); ctx.lineTo(-600, 1400); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.stroke();
    ctx.fillStyle = '#E2C8A0'; ctx.beginPath(); ctx.moveTo(-600, FL - 20); ctx.lineTo(1080, FL - 20); ctx.quadraticCurveTo(1110, FL + 20, 1120, FL + 60); ctx.lineTo(-600, FL + 60); ctx.closePath(); ctx.fill(); // kıyı yolu (düz şerit)
    // okulun duvarı ve kapısı (solda): duvar nişlerinde yatık rulolar; arkada stoanın damı
    ctx.fillStyle = ST.roof; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-600, 210); ctx.lineTo(-560, 150); ctx.lineTo(1040, 150); ctx.lineTo(1080, 210); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = ST.stone; ctx.fillRect(-600, 210, 1620, FL - 230); ctx.strokeRect(-600, 210, 1620, FL - 230);
    // Tur 4: okul okunsun (Khalkis evinden ayrışsın): cephede stoa, dört sütun + arşitrav + kiremitli saçak; duvar sütunların gerisinde gölgede
    ctx.fillStyle = ST.inner; ctx.fillRect(-600, 300, 1620, FL - 320);

    const D = { x0: 640, x1: 860, y0: 380, y1: FL - 20 };
    // kapının içi: oda, duvarlar arasında raf değil niş; nişlerde yatık rulolar (uçları dolu daire değil, yan görünüş)
    ctx.fillStyle = ST.inner; ctx.fillRect(D.x0, D.y0, D.x1 - D.x0, D.y1 - D.y0);
    for (let r = 0; r < 3; r++) { const y = D.y0 + 50 + r * 120; ctx.fillStyle = 'rgba(122,82,52,.28)'; ctx.fillRect(D.x0 + 14, y, D.x1 - D.x0 - 28, 70);
      for (let k = 0; k < 3; k++) { const yy = y + 58 - k * 17, x0 = D.x0 + 26 + (k % 2) * 14; ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.roundRect(x0, yy - 7, D.x1 - D.x0 - 60, 14, 6); ctx.fill(); ctx.stroke();
        ctx.fillStyle = SK.papyrusD; ctx.fillRect(x0 + 2, yy - 6, 8, 12); } } // nişte üst üste yatık rulolar (paralel, birbirine geçmez: zincir okunmasın)
    ctx.fillStyle = ST.stoneD; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.fillRect(D.x0 - 30, D.y0 - 36, D.x1 - D.x0 + 60, 36); ctx.strokeRect(D.x0 - 30, D.y0 - 36, D.x1 - D.x0 + 60, 36);
    ctx.fillRect(D.x0 - 30, D.y0, 30, D.y1 - D.y0); ctx.strokeRect(D.x0 - 30, D.y0, 30, D.y1 - D.y0); ctx.fillRect(D.x1, D.y0, 30, D.y1 - D.y0); ctx.strokeRect(D.x1, D.y0, 30, D.y1 - D.y0);
    ctx.fillStyle = '#6E331B'; ctx.fillRect(D.x0, D.y0, 36, D.y1 - D.y0); ctx.strokeStyle = SK.ink; ctx.strokeRect(D.x0, D.y0, 36, D.y1 - D.y0); // açık kanat (içeri)
    for (const cx of [-260, 120, 440, 1000]) stoaColumn(ctx, cx, 300, FL - 20, 62); // kapının iki yanında sütunlar (kapı sütun aralığında)
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.fillRect(-600, 250, 1660, 50); ctx.strokeRect(-600, 250, 1660, 50);
    ctx.fillStyle = ST.stoneD; ctx.fillRect(-600, 210, 1660, 40); ctx.strokeRect(-600, 210, 1660, 40);
    ctx.strokeStyle = 'rgba(90,62,42,.6)'; ctx.lineWidth = 1.6; for (let gx = -600; gx < 1060; gx += 54) { ctx.beginPath(); ctx.moveTo(gx, 213); ctx.lineTo(gx, 247); ctx.moveTo(gx + 8, 213); ctx.lineTo(gx + 8, 247); ctx.stroke(); } // triglif
    ctx.strokeStyle = 'rgba(90,62,42,.45)'; ctx.lineWidth = 1.6; for (let gx = -560; gx < 1020; gx += 34) { ctx.beginPath(); ctx.moveTo(gx, 206); ctx.lineTo(gx + 14, 156); ctx.stroke(); } // kiremit sıraları
    // tekne: kıyıda (sağda); 'halkis'te ayrılır
    const away = ramp(t, tH - .1, st.end + 1.5, E.in2);
    const s = 3.7, gy = FL + 30;
    const walk = t2 => ramp(t2, st.at - .2, st.at + .2) * (1 - ramp(t2, st.at + .9, st.at + 1.3)) + ramp(t2, tB + .7, tB + 1.0) * (1 - ramp(t2, tH - .75, tH - .35)); // eşikten çıkar, durur; 'bırakıyor'da geri bakar; sonra kıyıya yürür
    const yol = K().yol('P033' + st.at, { t0: st.at - .4, t1: st.end + 1, x0: 0, dir: 1, s, tip: 'yuru', go: walk });
    const xOff = 1170 - yol(tH - .3).x; // yürüyüş kıyının ucunda (x 1170) biter
    const xEnd = 1170; // yürüyüşün bittiği yer: teknenin kıçı orada, biniş sıçramasız
    const bx = xEnd + 110 + 520 * away, by = FL + 30 - 30 * away, bs = 1.25 - .35 * away;
    // Aristoteles: eşikten çıkar, 'bırakıyor'da durur ve kapıya bakar, 'ayrılıyor'da yürür, tekneye biner
    const look = t > tB - .15 && t < tB + .6;
    const w = { ...yol(t) }; w.x += xOff; const boarded = t > tH - .4;
    const LKB = { ...LK_ARI };
    let f;
    if (!boarded) f = walkerFig(w, gy, s, 1, { sty: STY_ARI, lk: LKB, seed: 33, idle: .4, hold: { N: K().rollUp }, p: { ...K().chest, headBack: look, headBackA: .1 } });
    else { const xb = bx - 110 * bs / 1.25; f = K().standing(xb, by - 6, s, 1, { sty: STY_ARI, lk: LKB, seed: 33, idle: .4, hold: { N: K().rollUp } }, { ...K().chest }); }
    f.extra = K().bag;
    if (!boarded) { K().boat(ctx, bx, by, bs, 1); figure(ctx, f); }
    else { figure(ctx, f); K().boat(ctx, bx, by, bs, 1, { oars: true, oar: Math.sin(t * 3) * .3 }); }
    // alacakaranlığın alçak sıcak ışığı (sağdan, denizden)
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; const g = ctx.createLinearGradient(-200, 0, 2400, 0); g.addColorStop(0, 'rgba(214,180,150,.35)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(-1000, -500, 4000, 2000); ctx.restore();
  });

  // P034 · yakın · D06 · Teknede Aristoteles'in yüzü (¾), arkada uzaklaşan Atina (kurye 'ben' 2)
  //   Plan başında baş geriye, Atina'ya dönük (¾ ters). D06@kahramanlık: tekne bir dalgaya kalkar, Akropolis ufkun altına biraz daha iner (ara eylem).
  //   D06@aklını: bakışı ileri, gidilen yöne döner. Yüz sakin, düz ağız; kahramanlık pozu yok (eller kucakta, omuzlar düşük).
  plan('P034', (ctx, st) => {
    const t = st.t, tA = PE('P034', 0), tK = Wd('D06', 'kahramanlık');
    const swell = ramp(t, tK - .2, tK + 1.0, E.io2), bob = Math.sin(t * 1.1) * 6 + 14 * Math.sin(swell * PI);
    baseT(ctx); camAt(ctx, 960, 540 - bob * .5, lerp(1.0, 1.05, E.sine(clamp(st.p)))); ctx.translate(960, 540); ctx.rotate(Math.sin(t * .9) * .008); ctx.translate(-960, -540);
    dusk(ctx, 640);
    // uzaklaşan Atina: Akropolis küçülür ve ufka iner
    const rec = clamp(st.p) * .5 + .5 * swell, HZ = 620;
    ctx.save(); ctx.beginPath(); ctx.rect(-400, -400, 2800, HZ + 400); ctx.clip();
    acropolis(ctx, 420, HZ + 10 + 50 * rec, lerp(.95, .7, rec));
    ctx.restore();
    K().sea(ctx, -400, 2400, HZ, 1400, t * 1.6, { n: 46, col: '#A7B0A4' });
    // Aristoteles: teknede oturur (sağa, gidilen yöne bakan gövde); baş önce geriye (sola) ¾, 'aklını'da ileri döner
    const s = 17, x = 1150, turn = ramp(t, tA - .15, tA + .35, E.io2), sx = Math.cos(PI * (1 - turn));
    const f = { x, y: 1120, s, dir: 1, sty: STY_ARI, lk: LK_ARI, seed: 34, idle: .3,
      p: { torso: .04, neck: .04, head: 0, shN: .3, elN: 1.1, shF: .25, elF: 1.1, handN: 'flat', handF: 'flat', mouthFlat: true, breath: Math.sin((t - st.at) * 1.0) * .6 },
      ik: { fN: [x + 20 * s, 1900, 0], fF: [x + 16 * s, 1900, 0] } };
    f.head34 = (G, J) => G.at(J.neckT, J.headA, () => { G.g.scale(Math.sign(sx) * Math.max(.28, Math.abs(sx)), 1); head34(G, { pal: PAL_ARI, blink: f.p.blink }); });
    figure(ctx, f);
    // teknenin küpeştesi (ön planda), dalgayla iner kalkar
    ctx.fillStyle = '#8E4A2A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 930 + bob * .6); ctx.quadraticCurveTo(960, 900 + bob * .6, 2400, 940 + bob * .6); ctx.lineTo(2400, 1500); ctx.lineTo(-400, 1500); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(239,224,188,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 960 + bob * .6); ctx.quadraticCurveTo(960, 930 + bob * .6, 2400, 970 + bob * .6); ctx.stroke();
  });
})();
