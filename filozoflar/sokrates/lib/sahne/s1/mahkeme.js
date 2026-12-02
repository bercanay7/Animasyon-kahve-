// MAHKEME seti, SAHİP-1: P018, P019, P020, P021, P023, P024, P026, P027, P028, P030, P031, P032, P033. Bu dosyayı yalnız bu sahip değiştirir.
// Halk mahkemesi: basamaklı tahta sıralarda yüzlerce yargıç (düzensiz: boşluklu, farklı ölçek, yön ve kol duruşu; namaz safı yok), kürsü (taş bema), oy taşları ve iki kap.
// Yargıçlar önbellekli figürlerdir (S1.crowdFig); yakın planlarda gerçek figür.
'use strict';
(() => {
  const TINT = 'rgba(10,12,20,.42)', DIM = 'rgba(8,10,18,.6)';
  const FY = 860; // mahkeme zemini
  const ROWS = [300, 352, 404, 456, 508, 560, 612, 664]; // sıraların üst kenarı (oturma yeri)
  const JUDGES = S1.crowdSeats(399, ROWS.map((y, i) => [y, -260, 2180, 1.62 + i * .07, 58 + i * 3]), { skip: .16, dirFn: (x, r) => (r() < .82 ? (x < 960 ? 1 : -1) : (x < 960 ? -1 : 1)) });
  const BX = 960;
  // kürsü (bema): iki basamaklı taş
  function bema(ctx, x, fy, s = 1) { ctx.save(); ctx.translate(x, fy); ctx.scale(s, s);
    ctx.fillStyle = SK.clayD; ctx.fillRect(-130, -34, 260, 34); ctx.fillRect(-90, -64, 180, 30);
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(-130, -34, 260, 34); ctx.strokeRect(-90, -64, 180, 30);
    ctx.strokeStyle = 'rgba(14,9,7,.4)'; for (const xx of [-70, -10, 50]) { ctx.beginPath(); ctx.moveTo(xx, -64); ctx.lineTo(xx, -34); ctx.stroke(); }
    ctx.restore(); return fy - 64 * s; }
  // mahkeme arka planı: sıralar ve yargıçlar. o: {silence (yargıçların susup kürsüye döndüğü an), look (bakışın döndüğü an, yön lookDir), gapX: [x0,x1] boş bırakılacak bölge, rows}
  function court(ctx, t, cz, o = {}) {
    nightGlaze(ctx, { x: 960, y: 200, r: 1500, cool: 'rgba(44,56,82,.36)' });
    S1.terraces(ctx, -600, 2600, ROWS.concat([716]), { last: 160 });
    S1.floor(ctx, FY - 140, { fill: '#160C08', w: 3 });
    const q = S1.q(cz), sil = o.silence ?? -1e9;
    for (const c of JUDGES) {
      if (o.gap && c.x > o.gap[0] && c.x < o.gap[1] && c.row >= (o.gapRow ?? 0)) continue;
      const k = hash(c.ph * 13.1), quiet = clamp((t - sil - k * .8) / .3);
      // susmadan önce: bir kısmı yan dönmüş, konuşur gibi kıpırdar; sustuktan sonra herkes kürsüye döner, kıpırtı söner
      let dir = c.dir; const toward = c.x < BX ? 1 : -1;
      if (quiet > .5) dir = toward;
      if (o.look != null && t > o.look + k * .7) dir = o.lookDir;
      const cc = dir === c.dir ? c : { ...c, dir };
      const { sp } = S1.crowdFig(cc, 0, q, o.tint || TINT);
      const bob = (1 - quiet) * (Math.sin(t * 2.1 + c.ph) * 1.4) + Math.sin(t * .9 + c.ph) * .5;
      S1.stamp(ctx, sp, c.x, c.y - 4 * c.s + bob, o.a ?? 1);
    }
  }
  // kap (oy kabı, kados): geniş ağızlı küp; ağızdan taşan taş yığını. (x, y) taban ortası, s ölçek, fill 0..1 (yığın yüksekliği)
  function urn(ctx, x, y, s, fill, seed, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = o.col || '#8E4826'; ctx.beginPath(); ctx.moveTo(-60, 0); ctx.quadraticCurveTo(-116, -120, -86, -210); ctx.lineTo(86, -210); ctx.quadraticCurveTo(116, -120, 60, 0); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = SK.ink; ctx.fillRect(-96, -120, 192, 10); // sır bandı
    // ağız: elips; iç koyu
    ctx.fillStyle = '#0B0605'; ctx.beginPath(); ctx.ellipse(0, -214, 92, 22, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = SK.clay; ctx.lineWidth = 6; ctx.stroke();
    // taş yığını: ağız içinde ve üstünde kubbe (taşlar tek tek)
    const r = rng(seed), n = Math.round(70 * fill), hh = 70 * fill;
    for (let i = 0; i < n; i++) { const u = r() * 2 - 1, v = r(), px = u * 80 * (1 - .5 * v), py = -214 + 10 * Math.abs(u) - v * hh * (1 - u * u);
      ctx.fillStyle = (i % 3) ? '#D8B08A' : '#C99B72'; ctx.beginPath(); ctx.ellipse(px, py, 8, 5.5, (r() - .5), 0, TAU); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.2; ctx.stroke(); }
    ctx.restore();
  }
  S1.court = court; S1.bema = bema; // ev.js'teki kesme (P025 'getirmedi') aynı mahkemeyi kullanır
  const pebble = (ctx, x, y, a = 1) => { ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = '#D8B08A'; ctx.beginPath(); ctx.ellipse(x, y, 9, 6, .3, 0, TAU); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.4; ctx.stroke(); ctx.restore(); };

  // P018 · geniş · C01 · Halk mahkemesi: basamaklarda yüzlerce yargıç, ortada kürsü; kamera yaklaşır. Yazı: MÖ 399
  //   (ara) 'Bir adam': kürsüye Sokrates çıkar (yürür) · C01@mahkemeye: kalabalık susar (kıpırtı söner, herkes kürsüye döner)
  plan('P018', (ctx, st) => {
    const t = st.t, tB = Wd('C01', 'adam'), tM = S1.ev('P018', 0);
    const cz = lerp(1.0, 1.16, E.sine(st.p));
    S1.cam(ctx, BX, lerp(560, 640, E.sine(st.p)), cz);
    court(ctx, t, cz, { silence: tM - .2, gap: [BX - 220, BX + 220], gapRow: 6 });
    const top = bema(ctx, BX, FY, 1.0);
    const d = 150 * ramp(t, tB - 1.6, tB + .2, E.lin);
    S1.walk(ctx, BX - 160, top, 2.6, 1, d, LK_SOK, { tint: TINT, stand: ramp(t, tB - .1, tB + .3, E.io2), seed: 3 });
  }, { over: (ctx, st) => etiket(ctx, 'MÖ 399', W / 2, 140, st.lt - .3, st.d - .2, { px: 56 }) });

  // P019 · orta · C02 · Suçlayan konuşur; yargıçlar başlarını çevirir
  //   C02@tanrıları: suçlayanın eli göğe değil kürsüye (aşağı) · C02@gençleri: bakışlar sağdaki gençlere döner
  plan('P019', (ctx, st) => {
    const t = st.t, tSu = Wd('C02', 'şuydu'), tT = S1.ev('P019', 0), tG = S1.ev('P019', 1);
    const cz = lerp(1.0, 1.06, E.sine(st.p));
    S1.cam(ctx, 960, 560, cz);
    nightGlaze(ctx, { x: 960, y: 200, r: 1500, cool: 'rgba(44,56,82,.36)' });
    S1.terraces(ctx, -400, 2400, [600, 700], { last: 400 });
    // suçlayan (solda, kürsüde, sağa bakar): konuşur; 'tanrıları'nda eli aşağı, kürsüye
    const top = bema(ctx, 520, 860, 1.3);
    const down = ramp(t, tT - .15, tT + .4, E.io2) * (1 - ramp(t, tG + .8, tG + 1.4)), talk = Math.max(0, Math.sin((t - st.at) * 8)) * .35;
    S1.fig(ctx, S1.F(520, top, 4.4, 1, S1.man(3, { beard: 'pointed', robeCol: '#B0603A', himCol: '#4A2414', old: false, hairCol: undefined }),
      { shN: lerp(.5 + .15 * Math.sin((t - st.at) * 2.2), .55, down), elN: lerp(1.2, .2, down), wrN: .2 * down, handN: down > .5 ? 'point' : 'open', mouthFlat: false, mouthOpen: talk, head: .08 * ramp(t, tSu, tSu + .4) }, { seed: 71 }), TINT);
    // yargıçlar: iki sırada oturur (yarı gerçek figür), sola bakar; 'gençleri'nde sırayla sağa döner
    const J = [[960, 700, 0], [1140, 700, 1], [1330, 700, 2], [1500, 700, 3], [1050, 800, 4], [1240, 800, 5], [1430, 800, 6]];
    // iki tahta sıra (yargıçlar havada oturmasın)
    for (const [fy, sc] of [[800, 3.0], [940, 3.4]]) { const y = fy - S1.seatH(sc); ctx.fillStyle = SK.clayD; ctx.fillRect(880, y, 760, 12); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(880, y, 760, 12); ctx.fillStyle = '#5A2A16'; for (const lx of [900, 1250, 1600]) ctx.fillRect(lx, y + 12, 12, fy - y - 12); }
    J.forEach(([x, fy, i]) => { const turn = t > tG + i * .09 + .1, s = fy > 750 ? 3.4 : 3.0;
      S1.fig(ctx, S1.seat(x + (i % 2) * 14, fy > 750 ? 940 : 800, s, turn ? 1 : -1, i % 3 === 2 ? S1.youth(i) : S1.man(i + 3), { head: .03 * Math.sin(t + i), shN: .3, elN: .5 + (i % 3) * .3 }, { seed: 72 + i }), TINT); });
    // gençler (sağda, ayakta, dağınık)
    [[1720, 6], [1830, 7], [1900, 8]].forEach(([x, i], k) => S1.fig(ctx, S1.F(x, 900 + k * 16, 3.6 - k * .1, k === 1 ? 1 : -1, S1.youth(i), { shN: .05, elN: .3 + .2 * k, head: -.03 }, { seed: 80 + k }), TINT));
  }, { over: () => {} });

  // P020 · ters açı · C03 · Dinleyenler arasında genç Platon (kürsünün arkasından, Sokrates'in omzunun üstünden)
  //   (ara) 'yargıç': kamera dinleyenlere yaklaşır · C03@Platon: Platon öne eğilir (hafif ışık)
  plan('P020', (ctx, st) => {
    const t = st.t, tY = Wd('C03', 'yargıç'), tP = S1.ev('P020', 0);
    const push = ramp(t, tY, tP + .6, E.io2), cz = lerp(1.05, 1.5, push);
    S1.cam(ctx, lerp(980, 1100, push), lerp(520, 500, push), cz);
    court(ctx, t, cz, { silence: -1e9, gap: [1060, 1260], gapRow: 3 });
    // Platon (sıranın içinde, sola bakar): 'Platon'da öne eğilir
    const lean = ramp(t, tP - .1, tP + .6, E.io2), row = 3, py = ROWS[row];
    const fP = S1.seat(1160, py + 4 + S1.seatH(2.1), 2.1, -1, S1.PLA, { torso: .06 + .3 * lean, neck: .1 + .1 * lean, head: .05, shN: .4, elN: 1.2 }, { seed: 23 });
    S1.fig(ctx, fP, `rgba(10,12,20,${(.42 - .22 * lean).toFixed(3)})`);
    // ön plan: Sokrates'in sırtı ve omzu (koyu siluet; kürsüden yargıçlara bakar)
    const fS = { x: 260, y: 1300, s: 16, dir: 1, sty: STY.red, lk: LK_SOK, seed: 3, idle: .4, noFarArm: true, p: { torso: .04, head: .04, shN: .1, elN: .4, handN: 'flat', mouthFlat: true } };
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); baseT(ctx); shadedFigure(ctx, fS, { tint: 'rgba(12,8,6,.6)' }); ctx.restore();
  }, { over: () => {} });

  // P021 · orta · C04 · Sokrates kürsüde konuşur
  //   (ara) 'yargıçlara': eli yargıçlara açılır · 'hatırlattı': başını hafif yana eğer, gülümser (komedi anısı)
  plan('P021', (ctx, st) => {
    const t = st.t, tY = Wd('C04', 'yargıçlara'), tH = Wd('C04', 'hatırlattı');
    const cz = lerp(1.0, 1.08, E.sine(st.p));
    S1.cam(ctx, lerp(760, 820, E.sine(st.p)), 560, cz);
    court(ctx, t, cz, { silence: -1e9, gap: [300, 900] });
    const top = bema(ctx, 600, 920, 1.5);
    const op = ramp(t, tY - .1, tY + .5, E.io2), sm = ramp(t, tH - .1, tH + .6, E.io2), talk = Math.max(0, Math.sin((t - st.at) * 8.5)) * .3;
    const f = S1.F(600, top, 5.2, 1, LK_SOK, { shN: .2 + .45 * op, elN: 1.0 - .2 * op, handN: 'open', wrN: -.3 * op, head: .06 * sm, smile: .7 * sm, mouthFlat: false, mouthOpen: talk * (1 - sm * .6) }, { seed: 3 });
    S1.fig(ctx, f, TINT);
  }, { over: () => {} });

  // P023 · yakın · C05 · Yaşlı bir yargıç: gülümser, hatırlar
  //   (ara) 'ilk kez': gülümseme yayılır · C05@çocukken: bakışı aşağı kayar · 'tanımıştı': göz yarı kapanır
  plan('P023', (ctx, st) => {
    const t = st.t, tI = Wd('C05', 'ilk'), tC = S1.ev('P023', 0), tT = Wd('C05', 'tanımıştı');
    S1.cam(ctx, 960, 540, lerp(1.0, 1.06, E.sine(st.p)));
    court(ctx, t, 1.6, { silence: -1e9, a: .45, tint: DIM });
    const sm = ramp(t, st.at, tI + .6, E.sine), dn = ramp(t, tC - .1, tC + .6, E.io2), hl = ramp(t, tT, tT + .5);
    const f = { x: 1180, y: 1460, s: 24, dir: -1, sty: STY.red, seed: 91, idle: .35, faceW: 1.15, noFarArm: true,
      lk: S1.man(0, { beard: 'long', old: true, hairCol: '#5A4A42', himCol: '#4A2414' }),
      p: { torso: .02, neck: .04 + .08 * dn, head: .04 + .16 * dn, smile: 1.4 * sm, shN: .05, elN: .2, blink: .35 * hl + .15 * dn, mouthFlat: false } };
    shadedFigure(ctx, f, { tint: 'rgba(16,22,34,.3)' });
  }, { over: () => {} });

  // P024 · orta · C06 · Başka bir sanık çocuklarını öne iter, yalvarır (geçmişten bir sahne: daha soğuk, sönük)
  //   (ara) 'ağlar': sanık uzak elini yüzüne götürür · 'çocuklarını': çocuklar birer adım öne · 'merhamet': yakın el avuç yukarı yargıçlara (kol bükük; diz çökme yok)
  plan('P024', (ctx, st) => {
    const t = st.t, tAg = Wd('C06', 'ağlar'), tCo = Wd('C06', 'çocuklarını'), tMe = Wd('C06', 'merhamet');
    const cz = lerp(1.0, 1.06, E.sine(st.p));
    S1.cam(ctx, lerp(860, 900, E.sine(st.p)), 560, cz);
    court(ctx, t, cz, { silence: -1e9, gap: [200, 1000], tint: DIM });
    const PT = 'rgba(14,18,30,.5)';
    const top = bema(ctx, 560, 930, 1.5);
    const cry = ramp(t, tAg - .1, tAg + .5, E.io2) * (1 - ramp(t, tMe - .3, tMe + .2)), beg = ramp(t, tMe - .2, tMe + .5, E.io2), step = ramp(t, tCo - .1, tCo + .9, E.lin);
    // çocuklar (önde): iki küçük figür, sağa (yargıçlara) bakar; 'çocuklarını'da bir adım öne (yürüme aracıyla, ayak kaymaz)
    const kids = [[625, 3, 2.3], [700, 5, 2.6]];
    kids.forEach(([x, i, s], k) => S1.walk(ctx, x, top, s, 1, 34 * s * .45 * step, S1.youth(i, { headS: 1.25 }), { tint: PT, stand: 1 - Math.sin(step * PI) * .8, seed: 95 + k, p: { shN: .05, elN: .3 } }));
    // sanık: arkadan çocukları iter, başı önde; ağlar, sonra avucunu açar
    const fD = S1.F(470 + 30 * step, top, 4.2, 1, S1.man(4, { beard: 'short' }), { torso: .14 + .08 * cry, neck: .22 + .1 * cry, head: .2 + .1 * cry,
      shF: lerp(.3, 1.2, cry), elF: lerp(.6, 2.4, cry), handF: 'flat', shN: lerp(.5, .75, beg), elN: lerp(.7, 1.1, beg), handN: 'open', wrN: -.5 * beg, mouthFlat: false, mouthOpen: .25 * cry }, { seed: 97 });
    S1.fig(ctx, fD, PT);
  }, { over: () => {} });

  // P026 · yakın · C07 · Sokrates yargıçlara konuşur (profil)
  //   (ara) 'Diyelim': başını hafif yana eğer · C07@felsefeyi: eli açık, avuç yukarı · 'öleceğim': el iner, yüz sakin
  plan('P026', (ctx, st) => {
    const t = st.t, tD = Wd('C07', 'Diyelim'), tF = S1.ev('P026', 0), tO = Wd('C07', 'öleceğim');
    S1.cam(ctx, 960, 540, lerp(1.0, 1.05, E.sine(st.p)));
    court(ctx, t, 1.6, { silence: -1e9, a: .4, tint: DIM });
    const tl = ramp(t, tD - .1, tD + .5, E.io2), op = ramp(t, tF - .15, tF + .5, E.outBack) * (1 - ramp(t, tO + .3, tO + 1.1, E.io2)), talk = Math.max(0, Math.sin((t - st.at) * 8.5)) * .3;
    const s = 19, px = 560, py = 1330;
    const f = { x: px, y: py, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 26, idle: .45, faceW: 1.1, noFarArm: true,
      p: { torso: .04, neck: .04 + .04 * tl, head: .05 * tl - .04 * op, handN: 'open', wrN: -.4 - .7 * op, mouthFlat: false, mouthOpen: talk },
      ik: { hN: [px + lerp(12, 25, op) * s, py - lerp(10, 27, op) * s] } };
    const tint = 'rgba(16,22,34,.3)'; shadedFigure(ctx, f, { tint }); S1.arm(ctx, f, { tint });
  }, { over: () => {} });

  // P027 · geniş · C08 · Sokrates kürsüde, karşısında basamaklar dolusu yargıç; tek başına
  //   (ara) 'Atinalılar': eli yargıçlara açılır · C08@tanrıya: gökten tek ışık şeridi, önündeki zemine düşer (başın çevresinde değil; tanrı figürle çizilmez) · C08@Nefes: kamera Sokrates'e yaklaşır
  plan('P027', (ctx, st) => {
    const t = st.t, tA = Wd('C08', 'Atinalılar'), tT = S1.ev('P027', 0), tN = S1.ev('P027', 1);
    const push = ramp(t, tN - .2, st.end, E.io3), cz = lerp(1.0, 1.75, push) + .03 * E.sine(st.p);
    S1.cam(ctx, lerp(BX, BX - 60, push), lerp(560, 700, push), cz);
    court(ctx, t, cz, { silence: -1e9, gap: [BX - 260, BX + 260], gapRow: 5 });
    const top = bema(ctx, BX, FY, 1.0);
    const L = ramp(t, tT - .1, tT + .9, E.sine);
    S1.shaft(ctx, BX - 520, -200, BX - 190, FY - 20, 26, 80, L);
    if (L > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(255,214,150,${(.18 * L).toFixed(3)})`; ctx.beginPath(); ctx.ellipse(BX - 190, FY - 22, 110, 18, 0, 0, TAU); ctx.fill(); ctx.restore(); }
    const op = ramp(t, tA - .1, tA + .5, E.io2) * (1 - .5 * ramp(t, tN, tN + 1));
    S1.fig(ctx, S1.F(BX + 10, top, 2.7, 1, LK_SOK, { shN: .2 + .4 * op, elN: 1.0 - .2 * op, handN: 'open', head: -.04 * L }, { seed: 3 }), TINT);
  }, { over: () => {} });

  // P028 · ayrıntı · C09 · Oy taşları iki kaba düşer; soldaki (suçlu) kenarına kadar dolar
  //   (ara) 'sayıldı': taşlar düşmeye devam eder · C09@Suçlu: son taş düşer
  //   C09@otuz (tur 2): yığının tepesinden otuz taşlık bir öbek kabın dudağına (öbür kaba bakan kenara) kayar, orada durur, sallanır;
  //   'aklanacaktı'nın sonunda geri, yığına yuvarlanır (öbür tarafa düşmez)
  plan('P028', (ctx, st) => {
    const t = st.t, tS = S1.ev('P028', 0), tO = S1.ev('P028', 1), tAk = Wd('C09', 'aklanacaktı', 0, true);
    S1.cam(ctx, lerp(960, 930, E.sine(st.p)), lerp(560, 540, st.p), lerp(1.05, 1.16, E.sine(st.p)));
    nightGlaze(ctx, { x: 960, y: 400, r: 1200, cool: 'rgba(44,56,82,.36)' });
    S1.floor(ctx, 880, { fill: '#1A0E09' });
    const UL = 740, UR = 1200, K = 1.6, RIM = 880 - 214 * K;
    const fillL = .5 + .5 * ramp(t, st.at - 1, tS, E.out2), fillR = .2 + .18 * ramp(t, st.at - 1, tS, E.out2);
    urn(ctx, UR, 880, K, fillR, 12); urn(ctx, UL, 880, K, fillL, 11);
    const r = rng(28);
    for (let i = 0; i < 14; i++) { const tL = st.at + i * (tS - st.at) / 14 + r() * .15, right = r() < .28, u = (t - tL) / .55; if (u < 0 || u > 1) continue;
      const x = (right ? UR : UL) + (r() - .5) * 90, y = lerp(-40, RIM - (right ? fillR : fillL) * 60, E.in2(u)); pebble(ctx, x, y); }
    { const u = (t - tS + .45) / .5; if (u > 0 && u < 1) pebble(ctx, UL + 10, lerp(-40, RIM - 70, E.in2(u))); }
    // otuz taş: yığının sağ yamacından dudağa kayar (go), dudakta sallanır, geri yuvarlanır (back)
    const go = ramp(t, tO - .1, tO + .8, E.io2), back = ramp(t, tAk - .1, tAk + .7, E.in2);
    if (go > 0 && back < 1) { const rr = rng(30), lip = [UL + 92 * K - 14, RIM - 4], top = [UL + 30, RIM - 60], wob = Math.sin((t - tO) * 9) * 3 * go * (1 - back);
      for (let i = 0; i < 30; i++) { const ox = (rr() - .5) * 50, oy = -Math.abs(rr() - .5) * 46 * (1 - Math.abs(ox) / 40), roll = back * (1 + rr() * .4);
        const p0 = lerp2(top, lip, go), p1 = lerp2(p0, [UL + 20 + ox * .6, RIM - 40], clamp(roll));
        pebble(ctx, p1[0] + ox + wob, p1[1] + oy - Math.sin(clamp(roll) * PI) * 26, 1 - clamp(roll - .8) * 5); } }
  }, { over: () => {} });

  // P030 · yakın · C11 · Sokrates başını kaldırır
  //   (ara) 'yaşasa': baş yavaşça kalkar · C11@Delfi: arka planda (sağ üstte, uzakta) tapınağın ışığı · C11@Sorgulanmamış: ışık söner, bakış yargıçlara iner
  plan('P030', (ctx, st) => {
    const t = st.t, tY = Wd('C11', 'yaşasa'), tD = S1.ev('P030', 0), tS = S1.ev('P030', 1);
    S1.cam(ctx, 960, 540, lerp(1.0, 1.06, E.sine(st.p)));
    nightGlaze(ctx, { x: 1400, y: 300, r: 1400, cool: 'rgba(44,56,82,.36)' });
    // uzak dağ ve tapınak (Delfi): figürün başından uzak, sağ üstte
    const L = ramp(t, tD - .1, tD + .8, E.sine) * (1 - ramp(t, tS - .2, tS + .8, E.sine));
    ctx.fillStyle = '#24120A'; ctx.beginPath(); spline(ctx, [[1000, 760], [1300, 470], [1500, 420], [1700, 500], [2100, 760]], false, .8); ctx.lineTo(2100, 1200); ctx.lineTo(1000, 1200); ctx.fill();
    if (L > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1530, 380, 260, `rgba(255,200,120,${(.4 * L).toFixed(3)})`); ctx.restore(); }
    ctx.save(); ctx.globalAlpha = .55 + .45 * L; temple(ctx, 1530, 430, .55, 6, L > .3 ? '#C9703F' : '#5A2A16', SK.ink); ctx.restore();
    ctx.fillStyle = '#160C08'; ctx.fillRect(-400, 760, 2800, 600); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 760); ctx.lineTo(2400, 760); ctx.stroke();
    const up = ramp(t, tY - .4, tD, E.io2) * (1 - .8 * ramp(t, tS - .1, tS + .6, E.io2));
    const s = 19, f = { x: 540, y: 1330, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 30, idle: .4, faceW: 1.1, noFarArm: true,
      p: { torso: .06 - .04 * up, neck: .2 - .3 * up, head: .28 - .4 * up, shN: .1, elN: .5, handN: 'flat', mouthFlat: true } };
    shadedFigure(ctx, f, { tint: 'rgba(16,22,34,.32)' });
  }, { over: () => {} });

  // P031 · orta · C12 · İki kefil ayağa kalkar: yaşlı Kriton ve genç Platon
  //   (ara) 'para': Sokrates (solda, kürsüde) eli açık önerir · 'arkadaşları': kamera sağa, sıraya kayar · C12@Kriton: Kriton kalkar · C12@Platon: Platon kalkar
  function riser(x, fy, s, dir, lk, u, seed) { // oturuştan ayağa (ayaklar yerde sabit)
    const e = E.io2(clamp(u)), feet = x + 22 * s * dir, px = lerp(x, feet - 2 * s * dir, e), py = lerp(fy - 27.8 * s, fy - 47 * s, e);
    const f = { x: px, y: py, s, dir, sty: STY.red, lk, seed, idle: .5,
      p: { torso: .05 + .35 * Math.sin(e * PI), neck: .05, head: .05 - .1 * Math.sin(e * PI), shN: .3 - .2 * e, elN: .6 - .3 * e, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [feet, fy - 3 * s, 0], fF: [feet - 4 * s * dir, fy - 3 * s, 0] } };
    if (e < .4) f.extra = drape(lk.himCol);
    return f;
  }
  plan('P031', (ctx, st) => {
    const t = st.t, tPa = Wd('C12', 'para'), tAr = Wd('C12', 'arkadaşları'), tK = S1.ev('P031', 0), tP = S1.ev('P031', 1);
    const pan = ramp(t, tAr - .3, tK, E.io3), cz = lerp(1.0, 1.12, pan);
    S1.cam(ctx, lerp(820, 1180, pan), lerp(560, 600, pan), cz);
    court(ctx, t, cz, { silence: -1e9, gap: [300, 2100], gapRow: 5, a: .8 });
    const top = bema(ctx, 420, 900, 1.4), op = ramp(t, tPa - .1, tPa + .5, E.io2);
    S1.fig(ctx, S1.F(420, top, 4.2, 1, LK_SOK, { shN: .2 + .4 * op, elN: 1.0, handN: 'open', head: .06 * pan }, { seed: 3 }), TINT);
    // sıra (tahta): dört kişi oturur, sola bakar; Kriton ve Platon kalkar
    const BY = 900, s = 4.0;
    ctx.fillStyle = SK.clayD; ctx.fillRect(900, BY - S1.seatH(s) - 4, 900, 18); ctx.fillRect(930, BY - S1.seatH(s) + 14, 16, S1.seatH(s) - 14); ctx.fillRect(1760, BY - S1.seatH(s) + 14, 16, S1.seatH(s) - 14);
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(900, BY - S1.seatH(s) - 4, 900, 18);
    S1.fig(ctx, S1.seat(1000, BY, s, -1, S1.man(6), { shN: .3, elN: .6, head: .03 }, { seed: 101 }), TINT);
    S1.fig(ctx, riser(1240, BY, s, -1, LK_KRI, ramp(t, tK - .15, tK + .8), 17), TINT);
    S1.fig(ctx, riser(1470, BY, s * .98, -1, S1.PLA, ramp(t, tP - .15, tP + .8), 23), TINT);
    S1.fig(ctx, S1.seat(1700, BY, s, -1, S1.youth(4), { shN: .3, elN: .9, head: .1 * ramp(t, tP, tP + .5) }, { seed: 102 }), TINT);
  }, { over: () => {} });

  // P032 · ayrıntı · C13 · Oy kapları yeniden: taşlar tek kaba (yakın: tek kap, öbürü kadrajın kenarında boş kalır)
  //   (ara) plan başı: taşlar yağar · C13@ölümü: kap dolar, taşar
  plan('P032', (ctx, st) => {
    const t = st.t, tO = S1.ev('P032', 0);
    S1.cam(ctx, 900, lerp(520, 540, st.p), lerp(1.25, 1.32, E.sine(st.p)));
    nightGlaze(ctx, { x: 900, y: 400, r: 1100, cool: 'rgba(44,56,82,.36)' });
    S1.floor(ctx, 880, { fill: '#1A0E09' });
    const fl = .35 + .75 * ramp(t, st.at, tO + .5, E.out2);
    urn(ctx, 1560, 880, 1.6, .05, 14, { col: '#5A2A16' });
    urn(ctx, 860, 880, 1.6, fl, 13);
    const r = rng(32);
    for (let i = 0; i < 22; i++) { const tL = st.at - .3 + i * .12 + r() * .1, u = (t - tL) / .5; if (u < 0 || u > 1) continue;
      pebble(ctx, 860 + (r() - .5) * 120, lerp(-40, 880 - 214 * 1.6 - fl * 60, E.in2(u))); }
    // taşan taşlar zemine yuvarlanır
    const ov = ramp(t, tO + .1, tO + .9, E.out2);
    for (let i = 0; i < 6; i++) { const sx = i % 2 ? 1 : -1; pebble(ctx, 860 + sx * (120 + i * 22 * ov), lerp(880 - 214 * 1.6 - 40, 872, ov) - Math.sin(ov * PI) * 30, ov); }
  }, { over: () => {} });

  // P033 · orta · C14 · Sokrates yargıçlara son sözünü söyler; ön planda gençlerin başları
  //   (ara) 'öldürerek': Sokrates eli açık · 'Sizden': başını gençlere çevirir · C14@çoğalacak: gençler başını kaldırır · C14@sert: kamera genç Platon'a
  plan('P033', (ctx, st) => {
    const t = st.t, tOl = Wd('C14', 'öldürerek'), tSi = Wd('C14', 'Sizden'), tC = S1.ev('P033', 0), tS = S1.ev('P033', 1);
    const push = ramp(t, tS - .3, st.end, E.io3), cz = lerp(1.0, 1.6, push) + .03 * E.sine(st.p);
    S1.cam(ctx, lerp(900, 1350, push), lerp(560, 820, push), cz);
    court(ctx, t, cz, { silence: -1e9, gap: [200, 900], a: .9 });
    const top = bema(ctx, 520, 860, 1.4), op = ramp(t, tOl - .1, tOl + .5, E.io2), turn = ramp(t, tSi - .1, tSi + .5, E.io2), talk = Math.max(0, Math.sin((t - st.at) * 8.5)) * .3;
    S1.fig(ctx, S1.F(520, top, 4.2, 1, LK_SOK, { shN: .2 + .4 * op, elN: 1.0, handN: 'open', neck: .06 * turn, head: .14 * turn, mouthFlat: false, mouthOpen: talk }, { seed: 3 }), TINT);
    // ön plan gençler (göğüsten yukarısı kadrajda, sola bakar); 'çoğalacak'ta başlar kalkar; ortadaki Platon
    const up = ramp(t, tC - .1, tC + .7, E.io2);
    // düzensiz: farklı boy, aralık ve yön (ikisi birbirine döner); yalnız baş ve omuzlar kadrajda (sıra okunmasın)
    const Yn = [[980, 1, 6.2, -1, 40], [1150, 3, 7.4, -1, 130], [1350, -1, 7.0, -1, 70], [1560, 5, 6.5, -1, 150], [1790, 7, 7.6, 1, 20]];
    Yn.forEach(([x, i, s, dir, dy], k) => { const lk = i < 0 ? S1.PLA : S1.youth(i), del = [0, .12, .05, .2, .09][k], u = ramp(t, tC - .1 + del, tC + .6 + del, E.io2);
      const f = S1.seat(x, 1080 + 240 + dy, s, dir, lk, { torso: .04 - .05 * u, neck: .08 - .16 * u, head: .1 - .22 * u + (dir > 0 ? .05 : 0), shN: .1, elN: .4 } /* başlar hafif önde (eğilen dizi okunmasın), 'çoğalacak'ta kalkar */, { seed: 110 + k, noDrape: true });
      S1.fig(ctx, f, `rgba(10,12,20,${(.5 - (i < 0 ? .2 * push : 0)).toFixed(3)})`); });
  }, { over: () => {} });
})();
