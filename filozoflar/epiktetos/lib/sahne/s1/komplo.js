// KOMPLO seti, SAHİP-1: P019, P020, P021, P022, P023, P024. Bu dosyayı yalnız bu sahip değiştirir.
// Komplo ve idam (Seneca freski, Epiktetos'un anlatısı olarak). Nero siluet (defne tacı; oyuncu benzeri yok).
// Hassasiyet: idam (P022) yalnız duvardaki gölge; kan, kesik, başsız beden, darağacı yok. P023'te masa yok, tepe ışığı yok (sorgu odası birleşimi yok).
'use strict';
(() => {
  const S1 = window.S1EPK;
  const FL = 900;
  const epa = (x, fl, s, dir, p, o = {}) => S1.standF(x, fl, s, dir, LK_EPA, { shN: .55, elN: 1.75, handN: 'fist', mouthFlat: true, ...p }, { sty: STY_FR, seed: 31, extra: o.noScroll ? null : S1.scrolls(), idle: .5, ...o });
  const frF = (x, fl, s, dir, v, p, o = {}) => S1.standF(x, fl, s, dir, S1.frLK(v, o.lk), { mouthFlat: true, ...p }, { sty: STY_FR, seed: 40 + v, idle: .5, ...o });
  const frWalk = (ctx, t, x, s, dir, lk, o = {}) => walkScene(ctx, null, x, s, t, dir, { noCam: true, ground: groundOf(() => o.fl ?? FL), sty: STY_FR, lk, margin: 40, ...o, p: { mouthFlat: true, ...(o.p || {}) } });
  // defne tacı (altın, tek vurgu): baş yerelinde, ensenin üstünden alna yaprak dizisi
  const laurel = (G, J) => G.at(J.neckT, J.headA, () => {
    const pts = [[-6.6, -8.6], [-6.2, -11], [-4.8, -12.9], [-2.6, -14.2], [0, -14.6], [2.4, -14], [4.2, -12.6]];
    pts.forEach(([x, y], i) => { const a = Math.atan2(y + 7, x) + PI / 2 + (i % 2 ? .5 : -.5);
      G.part(c => { c.ellipse(x, y, .65, 1.5, a, 0, TAU); }, { fill: FR.gold, outline: FR.goldD, olW: .12 }); });
  });
  const LK_NERO = S1.frLK(0, { beard: 'short', himCol: '#6A2A22', robeCol: '#3A2420' });
  // taht: yüksek arkalık (tek dikey pano; haç okunmasın: yatay kiriş yok), oturak, ayak taburesi
  function throne(ctx, x, fl, s, dir) {
    const sw = 22 * s, sh = 27 * s;
    ctx.save(); ctx.translate(x, fl); ctx.scale(dir, 1);
    brushRect(ctx, -14 * s, -sh - 34 * s, 8 * s, sh + 34 * s, FR.ochreD, 61, { strokes: false });
    brushRect(ctx, -14 * s, -sh - 2 * s, sw + 4 * s, 4 * s, FR.ochre, 62, { strokes: false });
    for (const lx of [-12 * s, sw - 14 * s]) brushRect(ctx, lx, -sh + 2 * s, 3 * s, sh - 2 * s, FR.ochreD, 63 + lx, { strokes: false });
    brushRect(ctx, 6 * s, -3 * s, 16 * s, 3 * s, FR.ochreD, 65, { strokes: false });
    ctx.restore();
  }

  // P019 · orta · C02 · Epaphroditos bir adamı kolundan tutup tahttaki Nero'ya getirir (Nero siluet, defne tacı)
  //   C02@komplo: kapı açılır · (ara) C02@komployu: ikisi kapıdan girer · C02@getiren: ihbarcı Nero'nun önünde durur (diz çökmez) · (ara) Nero başını çevirir
  plan('P019', (ctx, st) => {
    const t = st.t, tK = PE('P019', 0), tG = PE('P019', 1), tKy = Wd('C02', 'komployu');
    S1.cam(ctx, lerp(940, 980, E.sine(st.p)), 560, lerp(1.08, 1.12, E.sine(st.p)));
    S1.fresco(ctx, 'S1TAHT', { top: 150, dado: 800, base: 900, phase: -260, mod: [['red', 560], ['vista', 150], ['red', 560], ['vista', 150]] });
    // kapı solda
    const op = ramp(t, tK - .1, tK + .8, E.io2);
    brushRect(ctx, 156, 404, 268, 500, FR.ochreD, 81, { strokes: false });
    ctx.fillStyle = '#E3B262'; ctx.fillRect(180, 420, 220, 480);
    S1.doorLeaf(ctx, 180, 420, 110, 480, op, 1); S1.doorLeaf(ctx, 400, 420, 110, 480, op, -1);
    // Nero tahtta (sağda, sola bakar); 'getiren'de başını ihbarcıya çevirir
    const s = 4.6, nx = 1480, look = ramp(t, tG - .1, tG + .6, E.io2);
    throne(ctx, nx + 2 * s, FL, s, -1);
    const fN = S1.sitF(nx, FL, s, -1, LK_NERO, { torso: -.04, neck: .02 + .1 * look, head: .04 + .08 * look, shN: .35 + .35 * look, elN: 1.2 - .2 * look, handN: 'flat', mouthFlat: true }, { sty: STY_FR, seed: 51, extra: laurel, fx: 22 });
    S1.fig(ctx, fN);
    // ihbarcı ve Epaphroditos: kapıdan girer, 'getiren'de durur. Epaphroditos'un eli adamın dirseğinde
    const go = ramp(t, tKy - .6, tG, E.lin), stn = ramp(t, tG - .45, tG + .1, E.io2), xm = lerp(330, 1080, go), xe = xm - 33 * s;
    if (t > tK + .2) {
      frWalk(ctx, t, xe, s, 1, LK_EPA, { stand: Math.max(stn, go <= 0 ? 1 : 0), lean: .04, extra: null, ik: { hN: [xm - 5 * s, FL - 58 * s] }, p: { handN: 'fist', head: .05, shF: .1, elF: .4 } });
      frWalk(ctx, t, xm, s * .98, 1, S1.frLK(1), { stand: Math.max(stn, go <= 0 ? 1 : 0), lean: .02, head: -.04, p: { shF: -.1, elF: .3 } });
    }
    S1.post(ctx, 1);
  }, S1.O());

  // P020 · geniş · C03 · Sarayın dışında kapılar birer birer kapanır; sonra bir mektup tomarı bir ulağa verilir
  //   C03@birer, C03@birer#1, C03@öldürülüyor: üç kapı sırayla kapanır · (ara) C03@emrini: görevli tomarla gelir · (ara) C03@gönderiyor: tomar ulağa geçer
  //   C03@Seneca: ulak yola çıkar; uzakta yaşlı bir figür bir yazı masasında
  plan('P020', (ctx, st) => {
    const t = st.t, tO = PE('P020', 0), tS = PE('P020', 1), tB0 = Wd('C03', 'birer'), tB1 = Wd('C03', 'birer', 1), tEm = Wd('C03', 'emrini'), tGo = Wd('C03', 'gönderiyor');
    // Fable D2: kapılar 'öldürülüyor', 'Nero', 'ölüm' sözcüklerine yayılır; 'Seneca'da kamera uzaktaki masaya kayar, yaşlı figür ≥ 250 px olur
    const tN = Wd('C03', 'Nero'), tOl = Wd('C03', 'ölüm'), zs = ramp(t, tS - .15, tS + 1.1, E.io2);
    const c0 = [lerp(960, 1010, E.sine(clamp((t - st.at) / (tS - st.at)))), 540, lerp(.9, .95, E.sine(clamp((t - st.at) / (tS - st.at))))];
    const cc = camMix(c0, [2250, 690, 3.5], zs, E.lin);
    S1.cam(ctx, cc[0], cc[1], cc[2]);
    ctx.fillStyle = FR.cream; ctx.fillRect(-4000, -4000, 12000, 12000);
    // uzak ova ve küçük ev (sağda): yaşlı figür yazı masasında
    ctx.fillStyle = '#D8C29A'; ctx.beginPath(); ctx.moveTo(1300, 760); for (let x = 1300; x <= 3200; x += 40) ctx.lineTo(x, 700 - 30 * noise1(x * .004, 7)); ctx.lineTo(3200, 900); ctx.lineTo(1300, 900); ctx.closePath(); ctx.fill();
    const DX = 550; // ev ve masa sağda: 'Seneca'daki yakın kadrajda ulak görünmez
    brushRect(ctx, 1760 + DX, 650, 170, 90, FR.creamD, 71, { strokes: false }); ctx.fillStyle = FR.redD; ctx.beginPath(); ctx.moveTo(1748 + DX, 652); ctx.lineTo(1845 + DX, 612); ctx.lineTo(1942 + DX, 652); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#6A4A2E'; ctx.fillRect(1700 + DX, 712, 46, 6); ctx.fillRect(1704 + DX, 718, 4, 22); ctx.fillRect(1738 + DX, 718, 4, 22); // yazı masası (açık hava, tek figür; tepe ışığı yok)
    ctx.fillStyle = FR.cream; ctx.fillRect(1712 + DX, 707, 22, 5); // masada açık tomar
    const wr = ramp(t, tS + .3, tS + 1.2, E.io2); // yakın kadrajda yazar, sonra başını kaldırır
    S1.fig(ctx, S1.sitF(1676 + DX, 740, 1.05, 1, S1.frLK(2, { beard: 'long' }), { torso: .25 - .1 * wr, neck: .2 - .12 * wr, head: .25 - .2 * wr + .03 * Math.sin(t * 2), handN: 'fist' }, { sty: STY_FR, seed: 77, fx: 20, ik: { hN: [1718 + DX + 5 * Math.sin(t * 6) * (1 - wr), 704] } }));
    // saray cephesi (solda): üç kapı
    frescoWall(ctx, 'S1DIS', { x0: -400, x1: 1320, top: 160, dado: 800, base: 900, phase: 0, mod: [['ochre', 320], ['red', 250], ['ochre', 320], ['red', 250]] }); mosaicFloor(ctx, 900, 1400, 23);
    brushLine(ctx, [1318, 100], [1318, 900], FR.blackL, 5, 9);
    const TD = [tO, tN, tOl], cl = TD.map(a => 1 - ramp(t, a - .05, a + .35, E.in2));
    [200, 650, 1100].forEach((cx, i) => { brushRect(ctx, cx - 110, 434, 220, 470, FR.ochreD, 100 + i, { strokes: false }); ctx.fillStyle = '#2E2219'; ctx.fillRect(cx - 90, 450, 180, 450);
      S1.doorLeaf(ctx, cx - 90, 450, 90, 450, cl[i], 1); S1.doorLeaf(ctx, cx + 90, 450, 90, 450, cl[i], -1);
      if (cl[i] > 0 && cl[i] < 1) { const j = settle(t, TD[i] + .3, 2, 4, 8); ctx.fillStyle = 'rgba(30,20,14,.15)'; ctx.fillRect(cx - 90, 450 + j, 180, 4); }
      // kapının üstündeki kandil: 'birer'/'birer#1'de (ilk ikisi) parlar, kapı kapanınca söner
      const fl = [tB0, tB1, tB1 + .3][i], on = 1 - ramp(t, TD[i] + .2, TD[i] + .6, E.io2), fla = 1 + .8 * ramp(t, fl - .1, fl + .2) * (1 - ramp(t, fl + .4, fl + 1, E.io2));
      ctx.fillStyle = '#7A4A2A'; ctx.beginPath(); ctx.ellipse(cx, 428, 18, 6, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.moveTo(cx + 12, 424); ctx.lineTo(cx + 26, 424); ctx.lineTo(cx + 12, 430); ctx.fill(); // lentoda yatan toprak kandil (dikme/çubuk yok: haç okunmasın)
      if (on > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, cx + 22, 410, 70 * fla, `rgba(255,180,90,${(.35 * on).toFixed(3)})`); ctx.restore(); ctx.fillStyle = `rgba(246,198,110,${on.toFixed(3)})`; ctx.beginPath(); ctx.ellipse(cx + 24, 414 - 4 * fla, 4, 9 * Math.min(fla, 1.4), 0, 0, TAU); ctx.fill(); } });
    // ulak (sağda bekler) ve görevli (tomarla gelir); 'gönderiyor'da tomar el değiştirir; 'Seneca'da ulak yola çıkar
    const s = 3.8, give = ramp(t, tGo - .2, tGo + .5, E.io2) * (1 - ramp(t, tGo + .7, tGo + 1.4, E.io2)), hand = t > tGo + .3;
    const go = ramp(t, tEm - .5, tGo - .3, E.lin), xo = lerp(1000, 1270, go);
    const scr = (G) => { G.part(g => g.rect(-.8, -1, 1.6, 9), { fill: FR.cream, outline: FR.ochreD, olW: .25 }); };
    if (t > tEm - .6) frWalk(ctx, t, xo, s, 1, S1.frLK(3), { stand: Math.max(ramp(t, tGo - .5, tGo - .3, E.io2), go <= 0 ? 1 : 0), lean: .03, hold: hand ? null : { N: scr }, p: { shN: .3 + .45 * give, elN: 1.0 - .55 * give, handN: 'fist' } });
    const gu = ramp(t, tS - .1, st.end + .5, E.lin), xu = lerp(1430, 1980, gu);
    frWalk(ctx, t, xu, s * .96, gu > 0 ? 1 : -1, S1.frLK(1, { garment: 'short', himation: false }), { stand: gu > 0 ? 0 : 1, lean: .05, dist: gu > 0 ? xu : -xu, hold: hand ? { N: scr } : null, p: { shN: hand ? .4 : .1 + .6 * give, elN: hand ? 1.2 : .4, handN: 'fist' } });
    S1.post(ctx, 1);
  }, S1.O());

  // P021 · yakın · C04 · Senatörün profili, dik, togalı
  //   (ara) C04@ölenlerden: göz kırpar, baş hafif eğik · C04@konsül: başını kaldırır · (ara) C04@senatör: çene sabit, bakış ileri
  plan('P021', (ctx, st) => {
    const t = st.t, tK = PE('P021', 0);
    S1.cam(ctx, lerp(920, 950, E.sine(st.p)), lerp(610, 590, E.sine(st.p)), lerp(1.0, 1.06, E.sine(st.p)));
    S1.fresco(ctx, 'S1P21', { top: 120, dado: 1300, base: 1400, phase: -500, mod: [['ochre', 800], ['vista', 220], ['red', 700]] });
    const up = ramp(t, tK - .15, tK + .6, E.io2);
    const f = frF(900, 1720, 12, 1, 2, { neck: .1 - .14 * up, head: .1 - .14 * up, shN: .05, elN: .5, blink: t < st.at + .4 ? .9 * Math.sin((t - st.at) / .4 * PI) : undefined }, { lk: { himCol: '#E7DCC3', robeCol: '#CDBF9F', beard: undefined }, seed: 61 });
    S1.fig(ctx, f);
    S1.post(ctx, 1);
  }, S1.O());

  // P022 · orta · C05 · İdam yeri: YALNIZ GÖLGELER duvarda (figürler kadraj dışında, ışık yerdeki kandil)
  //   (ara) C05@anlatır: cellat kılıcı yavaşça kaldırır · C05@vuruyor: kesme: gölgede kısa hareket + sarsıntı
  //   C05@çekiyor: gölge baş geri çekilir · C05@uzatıyor: gölge baş yeniden uzanır; ışık söner
  plan('P022', (ctx, st) => {
    const t = st.t, tV = PE('P022', 0), tC = PE('P022', 1), tU = PE('P022', 2), tA = Wd('C05', 'anlatır');
    const after = t >= tV, jolt = after ? settle(t, tV + .04, 1, 3.4, 5) : 0;
    S1.cam(ctx, 960 + jolt * 12, 520 + jolt * 18, lerp(1.0, 1.05, E.sine(st.p)));
    S1.fresco(ctx, 'S1IDAM', { top: -200, dado: 860, base: 960, phase: -100, mod: [['ochre', 700], ['vista', 160], ['ochre', 700], ['vista', 160]] });
    const out = ramp(t, tU + .4, tU + 1.8, E.io2);
    // gölgeler: figürler ayrı katmanda koyu düz siluet, duvara büyüyüp eğik düşer (kandil yerde, önde)
    const fl = 980, s = 5.2, sh = 'rgba(40,22,14,1)';
    const neck = after ? (.55 - .45 * ramp(t, tC - .1, tC + .3, E.out3) + .45 * ramp(t, tU - .1, tU + .5, E.io2)) : .55;
    const fK = { ...S1.sitF(760, fl, s, 1, S1.frLK(2), {}, { sty: STY_FR, still: true }), still: true };
    const yK = fl - 26 * s;
    fK.y = yK; fK.p = { torso: .1, neck: neck + .15, head: -.38, hipN: 0, knN: PI / 2 - .05, hipF: 0, knF: PI / 2 - .08, ankN: -PI * .93, ankF: -PI * .93, shN: -.3, elN: .2, shF: -.35, elF: .25, handN: 'flat', handF: 'flat', mouthFlat: true };
    fK.ik = undefined;
    // cellat: kılıç önce aşağıda, 'anlatır'dan yavaşça kalkar; 'vuruyor'da kesme: vuruş sonrası duruş
    const raise = ramp(t, tA, tV - .15, E.io2);
    const blade = (G) => { G.part(g => { g.moveTo(-.5, 1); g.lineTo(.5, 1); g.lineTo(.35, 13); g.lineTo(0, 14.2); g.lineTo(-.35, 13); g.closePath(); }, { fill: sh }); G.part(g => g.rect(-2, .4, 4, 1), { fill: sh }); };
    const fC = { ...S1.standF(1260, fl, s * 1.05, -1, S1.frLK(0), after ? { torso: .18, neck: .1, head: .1, shN: .45, elN: .15, handN: 'fist' } : { torso: -.05, neck: 0, head: -.05, shN: lerp(.3, 2.7, raise), elN: lerp(.5, .5, raise), handN: 'fist' }, { sty: STY_FR, still: true }), still: true, hold: { N: blade } };
    const a = (1 - out) * .62;
    if (a > 0) {
      ctx.save(); ctx.translate(980, 980); ctx.transform(1.18, 0, -.22, 1.18, 0, 0); ctx.translate(-980, -980);
      shadedFigure(ctx, fK, { tint: sh, a, ly: 's1g1' });
      shadedFigure(ctx, fC, { tint: sh, a, ly: 's1g2' });
      ctx.restore();
    }
    // kandil ışığı (önde, kadraj altında): titrer; 'uzatıyor'dan sonra söner, duvar kararır
    const fk = .8 + .2 * Math.sin(t * 9) * Math.sin(t * 3.7);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 980, 1180, 900, `rgba(255,170,90,${(.14 * fk * (1 - out)).toFixed(3)})`); ctx.restore();
    S1.night(ctx, .25 + .35 * out);
    S1.post(ctx, 1);
  }, S1.O());

  // P023 · geniş · C06 · Epaphroditos bir adama yaklaşır; ikisi ayakta, aralarında masa yok (sorgu odası değil: gün ışığı, sütunlu revak)
  //   (ara) C06@Epaphroditos: soldan yürür · C06@soruyor: eğilir · (ara) C06@diyor: adam konuşur · C06@efendine: adam başını çevirir, sırtını döner
  plan('P023', (ctx, st) => {
    const t = st.t, tS = PE('P023', 0), tE = PE('P023', 1), tEp = Wd('C06', 'Epaphroditos'), tD = Wd('C06', 'diyor');
    // Fable D2: ölçek orta ölçeğe yaklaşır: giriş genişte, 'yaklaşıp'tan sonra kamera ikiliye yaklaşır (figürler kadrajın ~yarısı)
    const tY = Wd('C06', 'yaklaşıp'), zin = ramp(t, tY - .2, tY + 1.6, E.io2);
    S1.cam(ctx, lerp(lerp(940, 980, E.sine(st.p)), 1150, zin), lerp(540, 600, zin), lerp(1.0, 1.42, zin) + .04 * E.sine(st.p));
    S1.fresco(ctx, 'S1REVAK', { top: 150, dado: 800, base: 900, phase: 80, mod: [['ochre', 460], ['vista', 140], ['red', 460], ['vista', 140]] });
    const s = 4.6;
    // adam: sağda, sola bakar; 'efendine'de başını çevirir ve sırtını döner (profil dönüşü)
    const tk = S1.turnK(t, tE - .05, .35), xm = 1300;
    ctx.save(); S1.flipAt(ctx, xm, tk);
    S1.fig(ctx, frF(xm, FL, s, -1, 5, { lk: undefined, neck: tk < 0 ? .04 : 0, head: tk < 0 ? -.06 : 0, mouthOpen: S1.talk(t, tD, tE + .6) * .6, shN: .05, elN: .4, shF: .05, elF: .3 }, { lk: { himCol: '#E7DCC3', robeCol: '#CDBF9F', beard: 'short' } })); // 'birine': açık renk toga (senatörlerin sınıfı)
    ctx.restore();
    // Epaphroditos: 'Epaphroditos'ta soldan girer, 'yaklaşıp'ta durur, 'soruyor'da eğilir (baş ve gövde; diz değil)
    const go = ramp(t, tEp - .6, Wd('C06', 'yaklaşıp') + .6, E.lin), xe = lerp(300, 1000, go), lean = ramp(t, tS - .2, tS + .5, E.io2) * (1 - .6 * ramp(t, tE, tE + 1, E.io2));
    const stn = ramp(t, Wd('C06', 'yaklaşıp') + .1, Wd('C06', 'yaklaşıp') + .6, E.io2);
    walkScene(ctx, null, xe, s, t, 1, { noCam: true, ground: groundOf(() => FL), sty: STY_FR, lk: LK_EPA, stand: go <= 0 ? 1 : stn, lean: .04 + .16 * lean, neck: .12 * lean, head: .08 * lean, extra: S1.scrolls(), margin: 40,
      p: { mouthFlat: true, shN: .55, elN: 1.75, handN: 'fist', mouthOpen: S1.talk(t, Wd('C06', 'suçunun'), tS + .4) * .5 } });
    for (const cx of [140, 1780]) frColumn(ctx, cx, 120, FL + 30, 70);
    S1.post(ctx, 1);
  }, S1.O());

  // P024 · yakın · C07 · Epaphroditos'un siluet profili donakalır
  //   (ara) C07@diyor: donar (kıpırtı durur, göz açılır) · (ara) C07@güçlü: tomarlı el aşağı iner · C07@efendin (2. geçiş): halka parlar, sonra söner
  // Fable D2: iki eylem ve yavaş yaklaşma. C07@efendine: tomarlı el aşağı iner · C07@senin: arkadaki panoda defne taçlı, tahtta oturan bir gölge belirir (Nero'yu göstermeden "efendi")
  //   C07@efendin#1: halka parlar, sonra söner. (ara) C07@diyor: donar.
  plan('P024', (ctx, st) => {
    const t = st.t, tE0 = Wd('C07', 'efendine'), tD = Wd('C07', 'diyor'), tSe = Wd('C07', 'senin'), tEf = Wd('C07', 'efendin', 1);
    S1.cam(ctx, lerp(880, 930, E.sine(st.p)), lerp(720, 640, E.sine(st.p)), lerp(.95, 1.22, E.sine(st.p)));
    S1.fresco(ctx, 'S1P8', { top: 120, dado: 1300, base: 1400, phase: -120, mod: [['red', 900], ['vista', 220], ['ochre', 600]] });
    // gölge: solda kırmızı panoda, tahtta oturan defne taçlı siluet (düz koyu, yarı saydam); sözcükte belirir, büyüyerek yaklaşır
    const sh = ramp(t, tSe - .15, tSe + .8, E.io2);
    if (sh > 0) { const k = lerp(.92, 1, sh);
      ctx.save(); ctx.translate(380, 1300); ctx.scale(k, k); ctx.translate(-380, -1300);
      ctx.save(); ctx.globalAlpha = .4 * sh; ctx.fillStyle = 'rgba(60,18,12,1)'; ctx.fillRect(380 - 14 * 9, 1300 - 61 * 9, 8 * 9, 61 * 9); ctx.fillRect(380 - 14 * 9, 1300 - 29 * 9, 26 * 9, 4 * 9); ctx.restore(); // tahtın gölgesi
      shadedFigure(ctx, S1.sitF(380, 1300, 9, 1, LK_NERO, { torso: -.04, neck: .04, head: .02, shN: .35, elN: 1.0, mouthFlat: true }, { sty: STY_FR, seed: 51, extra: laurel, fx: 22, still: true }), { tint: 'rgba(60,18,12,1)', a: .46 * sh, ly: 's1g1' });
      ctx.restore(); }
    const fr = ramp(t, tD - .05, tD + .25, E.out3), dn = ramp(t, tE0 - .1, tE0 + .9, E.io2);
    const f = epa(900, 1720, 12, 1, { eyeWide: .35 * fr, head: -.02 * fr + .05 * sh, neck: .03 * sh, shN: .55 - .3 * dn, elN: 1.75 - .8 * dn }, { idle: .5 * (1 - fr) + .04 });
    S1.fig(ctx, f);
    S1.ring(ctx, f, ramp(t, tEf - .1, tEf + .35, E.out2) * (1 - ramp(t, tEf + .7, tEf + 1.6, E.io2)));
    S1.post(ctx, 1);
  }, S1.O());
})();
