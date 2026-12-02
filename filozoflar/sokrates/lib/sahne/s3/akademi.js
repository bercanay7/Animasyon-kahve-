// AKADEMI seti, SAHİP-3: P085, P086, P087, P088, P089, P090, P091, P092, P096. Bu dosyayı yalnız bu sahip değiştirir.
// Beyaz zemin (lekythos): krem zemin, sepya çizgi, soluk renk lekeleri (STY_LEK). Ortak yardımcılar: window.S3 (s3/hucre.js).
// Yazı yalnız Platon'un elinden çıkar (P088'de elin altında satır satır); P090'daki mektup Platon'a atfedilen metin (künyeli).
'use strict';
(() => {
  const FLW = 880, INK = '#4A3020', INK2 = '#5A3E2A', WASH = '#D9C6A4', WASHD = '#CDB48C';
  const POSTW = { white: 1 };
  const lkW = {
    PLA: LK_PLA_W,
    SOK: { ...LK_SOK, robeCol: '#AEB6B2', himCol: SK.wash },
    STU: i => ({ ...S3.LK.stu(i), robeCol: ['#AEB6B2', '#B8B0A0', '#A9B4B8', '#C0B49C', '#B2AEA4', '#B6AA9A'][i % 6], himCol: ['#C98E72', '#B8846A', '#C29A7C', '#A8806A', '#C9A086', '#B98C70'][i % 6] }),
  };
  const ground = y => groundOf(() => y);
  const wbg = (ctx, o = {}) => { whiteGround(ctx, { x: o.x ?? 960, y: o.y ?? 420 });
    if (o.floor !== false) { ctx.fillStyle = 'rgba(205,180,140,.28)'; ctx.fillRect(-2000, o.fl ?? FLW, 6000, 800); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-2000, o.fl ?? FLW); ctx.lineTo(4000, o.fl ?? FLW); ctx.stroke(); } };
  const lekStand = (x, s, dir, lk, p = {}, o = {}) => S3.standing(x, s, dir, lk, p, { sty: STY_LEK, fl: o.fl ?? FLW, ...o });
  const lekSeat = (x, y, s, dir, lk, p = {}, o = {}) => S3.seated(x, y, s, dir, lk, p, { sty: STY_LEK, extra: drape(lk.himCol), ...o });
  const lekWalk = (ctx, t, x, s, dir, lk, o = {}) => S3.walk(ctx, t, x, s, dir, lk, { sty: STY_LEK, tint: null, ground: ground(o.fl ?? FLW), ...o });
  const olive = (ctx, x, y, s, seed, t) => vaseTree(ctx, x, y, s, seed, t, { fill: '#C8B48C', ink: SK.sepia, branches: 6, reach: 100 });
  // kent (beyaz zemin): kaya, tapınak, damlar; soluk yıkama + sepya çizgi
  function cityW(ctx, x, y, k, a = 1) {
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(k, k);
    crag(ctx, [[-420, 0], [-300, -150], [-160, -190], [160, -194], [300, -150], [420, 0]], { fill: WASH, line: SK.sepia, seed: 21, wob: 5, strata: 2, lobes: 3, lw: 2 });
    temple(ctx, 0, -186, .62, 8, WASHD, SK.sepia);
    const r = rng(8); for (let i = 0; i < 14; i++) { const hx = -700 + i * 100 + r() * 30, hw = 46 + r() * 30, hh = 20 + r() * 20; if (Math.abs(hx) < 420) continue; ctx.fillStyle = r() < .5 ? '#DCCBA8' : '#D2BE98'; ctx.fillRect(hx, -hh, hw, hh); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 1.5; ctx.strokeRect(hx, -hh, hw, hh); }
    ctx.restore();
  }
  // açık rulo (önden): x0..x1, y0..y1; kâğıt ve iki sarılı uç
  function scrollFront(ctx, x0, x1, y0, y1, o = {}) {
    ctx.fillStyle = o.sheet || '#F2E6CC'; ctx.fillRect(x0, y0, x1 - x0, y1 - y0); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 2; ctx.strokeRect(x0, y0, x1 - x0, y1 - y0);
    for (const x of [x0, x1]) { ctx.fillStyle = '#D9C49A'; ctx.beginPath(); ctx.roundRect(x - 22, y0 - 16, 44, y1 - y0 + 32, 18); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.stroke();
      ctx.strokeStyle = 'rgba(74,48,32,.35)'; ctx.lineWidth = 1.4; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(x - 22 + k * 11, y0 - 12); ctx.lineTo(x - 22 + k * 11, y1 + 12); ctx.stroke(); } }
  }
  // sepetteki rulolar (kiste): n rulo
  function basket(ctx, x, y, s, n, t, seed) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const r = rng(seed);
    for (let i = 0; i < n; i++) { const a = r(), dx = -28 + (i % 5) * 14 + (r() - .5) * 6, hh = 34 + r() * 18, pop = clamp(n - i); ctx.save(); ctx.translate(dx, -40); ctx.rotate((a - .5) * .5); ctx.scale(1, pop);
      ctx.fillStyle = '#EFE2C4'; ctx.fillRect(-5, -hh, 10, hh); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.4; ctx.strokeRect(-5, -hh, 10, hh); ctx.beginPath(); ctx.ellipse(0, -hh, 5, 2, 0, 0, TAU); ctx.fillStyle = '#C9A877'; ctx.fill(); ctx.stroke(); ctx.restore(); }
    ctx.fillStyle = '#C9AE82'; ctx.beginPath(); ctx.moveTo(-40, -44); ctx.lineTo(40, -44); ctx.lineTo(34, 0); ctx.lineTo(-34, 0); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2; ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.5)'; ctx.lineWidth = 1.2; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-40 + k * 2, -44 + k * 11); ctx.lineTo(40 - k * 2, -44 + k * 11); ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(0, -44, 40, 7, 0, 0, TAU); ctx.fillStyle = '#B89C70'; ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  // P085 · geniş · F04 · Platon Atina'dan yolla çıkar (beyaz zemin; walk.js); 'hocasının'da geriye bakar; 'ayrıldı' kent arkada kalır
  plan('P085', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F04', w, n), tH = W('hocasının'), tY = W('yirmi'), tA = W('ayrıldı');
    const u = st.p, camX = lerp(860, 1280, E.sine(u));
    baseT(ctx); camAt(ctx, camX, 560, 1.0);
    wbg(ctx);
    // kent: yarım hızla kayar (parallax) ve 'ayrıldı'da küçülüp solar
    const rec = ramp(t, tA - .3, st.end + .5, E.io2);
    cityW(ctx, 420 + (camX - 860) * .55 - 80 * rec, FLW - 120, lerp(1, .82, rec), lerp(1, .7, rec));
    ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-600, FLW - 120); ctx.quadraticCurveTo(900, FLW - 150, 2600, FLW - 110); ctx.stroke();
    // yol: zemin üstünde iki ince kenar çizgisi
    ctx.strokeStyle = 'rgba(122,90,64,.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-600, FLW + 30); ctx.lineTo(2800, FLW + 30); ctx.stroke();
    for (const [x, s2, sd] of [[1500, 1.1, 3], [1820, 1.25, 5], [2260, 1.0, 7]]) olive(ctx, x, FLW, s2, sd, t);
    const x = lerp(650, 1600, ramp(t, st.at - .5, st.end + .3, E.lin)), back = ramp(t, tH - .1, tH + .3) * (1 - ramp(t, tY, tY + .35));
    lekWalk(ctx, t, x, 5.0, 1, lkW.PLA, { seed: 23, stride: 30, neck: .1, head: .05, p: { headBack: back > .5, headBackA: .12 } });
  }, { mb: 4, post: POSTW });

  // P086 · orta · F05 · Boş bir kürsü (Pnyx); Platon önünden geçer, durmaz; 'söndüğünü' kürsünün gölgesi uzar
  plan('P086', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F05', w, n), tS = W('siyasete'), tYi = W('yıllar'), tSo = W('söndüğünü'), tAn = W('anlatır');
    S3.cam(ctx, [1000, 610, 1.22], [1010, 615, 1.27], st);
    wbg(ctx);
    // Pnyx sırtı: alçak tepe ve kaya; kürsü (bema): kayaya oyulmuş üç basamaklı blok
    ctx.fillStyle = 'rgba(217,198,164,.6)'; ctx.beginPath(); ctx.moveTo(-200, FLW); ctx.quadraticCurveTo(700, FLW - 260, 1800, FLW - 180); ctx.lineTo(2400, FLW); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 2; ctx.stroke();
    // gölge (güneş sağda, alçaldıkça uzar): 'yıllar'da başlar, 'söndüğünü'de en uzun
    // kürsü yolun gerisinde (Platon önünden geçer); gölgesi zeminde sola uzar
    const BG = FLW - 70, sh = lerp(120, 260, ramp(t, tYi - .2, tSo, E.io2)) + 300 * ramp(t, tSo - .1, tSo + 1.2, E.io2);
    ctx.fillStyle = 'rgba(74,48,32,.16)'; ctx.beginPath(); ctx.moveTo(1140, BG); ctx.lineTo(1140 - sh, BG + 14); ctx.lineTo(1140 - sh - 30, BG + 40); ctx.lineTo(1140, BG + 40); ctx.closePath(); ctx.fill();
    const bx = 1260; ctx.fillStyle = WASH; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4;
    for (const [w, h, y] of [[260, 46, BG], [190, 46, BG - 46], [120, 54, BG - 92]]) { ctx.fillRect(bx - w / 2, y - h, w, h); ctx.strokeRect(bx - w / 2, y - h, w, h); }
    ctx.strokeStyle = 'rgba(74,48,32,.35)'; ctx.lineWidth = 1.4; for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(bx - 120 + k * 60, BG - 4); ctx.lineTo(bx - 112 + k * 56, BG - 40); ctx.stroke(); }
    // Platon: soldan girer, kürsünün önünden geçer ('siyasete'de bakar, 'ama'da yüzünü çevirir), 'anlatır'da sağdan çıkar
    const x = lerp(160, 1880, ramp(t, st.at - .3, tAn + .6, E.lin));
    const look = ramp(t, tS - .2, tS + .4) * (1 - ramp(t, W('ama') - .1, W('ama') + .4)), lookBack = ramp(t, tYi, tYi + .4) * (1 - ramp(t, tSo, tSo + .5));
    lekWalk(ctx, t, x, 6.0, 1, lkW.PLA, { seed: 23, stride: 30, neck: .12 - .14 * look, head: .06 - .1 * look, p: { headBack: lookBack > .5, headBackA: .1 } });
  }, { mb: 4, post: POSTW });

  // P087 · geniş · F06 · Akademi korusu: zeytin ağaçları, öğrenciler; sepetlerde rulolar; 'Akademi' öğrenciler oturur, 'yazdı' rulolar çoğalır
  plan('P087', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F06', w, n), tK = W('korulukta'), tAk = W('akademi'), tYa = W('yazdı'), tEl = W('elli');
    S3.cam(ctx, [960, 560, .96], [975, 565, 1.0], st);
    wbg(ctx);
    for (const [x, s2, sd] of [[160, 1.5, 11], [520, 1.25, 12], [1260, 1.4, 13], [1640, 1.6, 14], [1900, 1.2, 15]]) olive(ctx, x, FLW, s2, sd, t + (t > tK ? (t - tK) * .3 : 0));
    // öğrenciler: 'Akademi'de taburelere oturur (ayaklar yerde sabit, pelvis iner); dağınık, yüzleri Platon'a ve birbirine
    const sit = ramp(t, tAk - .1, tAk + .8, E.io2);
    const seats = [[420, 1, 0], [700, 1, 1], [1240, -1, 2], [1480, -1, 3]];
    for (const [x, dir, i] of seats) { stool(ctx, x - dir * 6, FLW, 96, 120); }
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = '#E6D6B6'; ctx.fillRect(-500, FLW - 130, 3000, 0); ctx.restore();
    for (const [x, dir, i] of seats) {
      const s = 5.0, st0 = lekStand(x, s, dir, lkW.STU(i), {}), sp = [x, FLW - 120 - 4 * s];
      const f = { ...st0, y: lerp(st0.y, sp[1], sit), extra: sit > .5 ? drape(lkW.STU(i).himCol) : undefined, noFarArm: true,
        p: { ...st0.p, torso: lerp(.03, .1, sit), neck: .06 + .04 * (i % 2), head: .05, hipN: 0, knN: 0 },
        ik: { fN: [x + dir * 18 * s, FLW - 3, 0], fF: [x + dir * 13 * s, FLW - 3, 0], hN: [x + dir * 9 * s, lerp(FLW - 200, sp[1] + 24, sit)] } };
      figure(ctx, f);
    }
    // Platon ortada, ayakta, elinde rulo (konuşur gibi)
    const fP = lekStand(960, 5.3, i => 1, lkW.PLA, { neck: .02, head: -.02 + .04 * Math.sin(t * .8), shN: .7, elN: .9, handN: 'fist', mouthOpen: .2 * Math.abs(Math.sin(t * 3)), mouthFlat: false }, { seed: 23 });
    fP.dir = Math.sin(t * .35) > 0 ? 1 : -1; fP.ik = { fN: [960 + 6 * 5.3, FLW - 3, 0], fF: [960 - 5 * 5.3, FLW - 3, 0] };
    figure(ctx, fP);
    // sepetler: 'yazdı'dan sonra rulolar tek tek çoğalır (elli yıl)
    const n = k => 2 + Math.floor(6 * ramp(t, tYa - .2 + k * .2, st.end + .2, E.lin) + 1e-6) + ramp(t, tYa + k * .2 + .1, tYa + k * .2 + .4, E.lin) * 0;
    basket(ctx, 600, FLW + 60, 1.3, n(0), t, 3); basket(ctx, 1090, FLW + 70, 1.4, n(1), t, 4); basket(ctx, 1730, FLW + 54, 1.2, n(2), t, 5);
  }, { mb: 4, post: POSTW });

  // ── rulodaki bilge Sokrates (beyaz zemin figürü, satırlardan çizilmiş): katmanda çizilir ──
  const SOK_TXT = ['ΟΔΕΑΝΕΞΕΤΑΣΤΟΣΒΙΟΣ', 'ΟΥΒΙΩΤΟΣΑΝΘΡΩΠΩΙ', 'ΑΝΔΡΟΣΤΩΝΤΟΤΕ', 'ΑΡΙΣΤΟΥΚΑΙΑΛΛΩΣ', 'ΦΡΟΝΙΜΩΤΑΤΟΥΚΑΙ', 'ΔΙΚΑΙΟΤΑΤΟΥ', 'ΣΩΚΡΑΤΗΣΕΦΗ', 'ΟΥΚΟΙΔΑΟΥΔΕ', 'ΟΙΟΜΑΙΕΙΔΕΝΑΙ']; // Apol. 38a; Phd. 118a; Apol. 21d (kamu malı, büyük harf, bitişik)
  function wiseSok(ctx, x, y, s, t, o = {}) {
    return figure(ctx, { x, y, s, dir: o.dir ?? 1, sty: STY_LEK, lk: lkW.SOK, seed: 9, still: true,
      p: { torso: .04, neck: .04, head: .02, shN: o.open ? lerp(.05, .95, o.open) : .05, elN: o.open ? lerp(.3, .7, o.open) : .3, handN: o.open > .5 ? 'open' : 'flat', shF: -.05, elF: .3, ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [x + 6 * s, y + 44.2 * s, 0], fF: [x - 5 * s, y + 44.2 * s, 0] } });
  }
  // P088 · orta · F07 · Rulodan Sokrates figürü yazı satırlarından yeniden çizilir (yazı Platon'un elinden); 'Sokrates' figür tamamlanır, 'devam' el açar
  plan('P088', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F07', w, n), tSo = W('sokrates'), tKi = W('kitap'), tDe = W('devam');
    S3.cam(ctx, [960, 545, 1.0], [960, 540, 1.05], st);
    wbg(ctx, { floor: false });
    const x0 = 330, x1 = 1590, y0 = 150, y1 = 900; scrollFront(ctx, x0, x1, y0, y1);
    const N = SOK_TXT.length, rowY = k => 210 + k * 76, H0 = 34, t0 = st.at - .3, t1 = tKi;
    const prog = k => clamp((ramp(t, t0, t1, E.lin) * N) - k);
    // figür katmanı: satır bantlarında, kalemin geçtiği yere kadar açılır
    const fx = 960, fy = 548, fs = 6.0;
    const lx = layer('s3f88'); lx.setTransform(ctx.getTransform());
    wiseSok(lx, fx, fy, fs, t, { open: ramp(t, tDe - .2, tDe + .6, E.io2) });
    lx.setTransform(ctx.getTransform()); lx.globalCompositeOperation = 'destination-in'; lx.fillStyle = '#000'; lx.beginPath();
    for (let k = 0; k < N; k++) { const p = prog(k); if (p <= 0) continue; lx.rect(x0, rowY(k) - 38, (x1 - x0) * p, 76); }
    lx.rect(x0, 0, x1 - x0, rowY(0) - 38 > 0 && prog(0) > 0 ? rowY(0) - 38 : 0); lx.fill(); lx.globalCompositeOperation = 'source-over';
    // satırlar: figürün dışında yazı; figürün üstünde ince satır çizgileri (yazıdan çizilmiş okunsun)
    ctx.save(); ctx.beginPath(); ctx.rect(x0 + 10, y0, x1 - x0 - 20, y1 - y0); ctx.clip();
    for (let k = 0; k < N; k++) { const p = prog(k); if (p <= 0) continue;
      const s = SOK_TXT[k], wdt = dipX(s, H0, 1, .25); dipinto(ctx, s, x0 + 40, rowY(k), H0, { col: SK.sepia, align: 'left', p: clamp(p * (x1 - x0 - 80) / wdt), w: .1, ls: .25, seed: 30 + k });
      dipinto(ctx, SOK_TXT[(k + 4) % N], x0 + 40 + wdt + 60, rowY(k), H0, { col: SK.sepia, align: 'left', p: clamp((p * (x1 - x0 - 80) - wdt - 60) / wdt), w: .1, ls: .25, seed: 50 + k }); }
    ctx.restore();
    // figürün arkası boşalır (yazı figürün altında kalmaz): krem zemin figür siluetinde
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3f88, 0, 0); ctx.restore();
    ctx.strokeStyle = 'rgba(74,48,32,.22)'; ctx.lineWidth = 1.2; for (let k = 0; k < N; k++) if (prog(k) > 0) { ctx.beginPath(); ctx.moveTo(fx - 150, rowY(k) + 20); ctx.lineTo(fx - 150 + 300 * prog(k), rowY(k) + 20); ctx.stroke(); }
    // Platon'un eli ve kalemi: yazılan satırın ucunda; bitince sağ alta çekilir
    const k = Math.min(N - 1, Math.floor(ramp(t, t0, t1, E.lin) * N)), pk = prog(k), done = ramp(t, t1, t1 + .9, E.io2);
    const tip = lerp2([x0 + 40 + (x1 - x0 - 80) * pk, rowY(k) + 4 + 6 * Math.sin(t * 30)], [x1 - 60, y1 + 60], done);
    const back = add(tip, [90, 120]);
    S3.arm(ctx, [back[0] + 260, back[1] + 260], [back[0] + 10, back[1] + 8], 7.2, { bend: 1, hand: 'fist', flip: -1, wr: .2, fill: STY_LEK.fill, ink: INK2, lw: 2.2, sleeve: { col: LK_PLA_W.robeCol, to: .5 } });
    ctx.strokeStyle = SK.sepia; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...back); ctx.lineTo(...tip); ctx.stroke();
  }, { mb: 4, post: POSTW });

  // P089 · geniş · F08 · İki tanık yan yana: solda tiyatroda sepetteki gülünç Sokrates (Aristophanes, Bulutlar), sağda rulodaki bilge Sokrates
  //   'Aristophanes' sol yarı aydınlanır; 'havada' sepet sallanır; 'gülünç' seyirciler güler; 'bilge' sağ yarı aydınlanır
  //   Sepet ipi yukarıdan, kıvrımlı; kiriş ve vinç yok (darağacı okunmasın).
  plan('P089', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F08', w, n), tAr = W('aristophanes'), tHa = W('havada'), tGu = W('gülünç'), tPl = W('platon', 1), tBi = W('bilge');
    S3.cam(ctx, [960, 540, 1.0], [960, 545, 1.03], st);
    wbg(ctx, { fl: 900 });
    // SOL: skene cephesi, sepette Sokrates
    ctx.fillStyle = '#DCCBA8'; ctx.fillRect(90, 300, 780, 600); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.strokeRect(90, 300, 780, 600);
    for (const dx of [190, 430, 670]) { ctx.fillStyle = '#C9B28A'; ctx.fillRect(dx, 640, 100, 260); ctx.strokeRect(dx, 640, 100, 260); }
    ctx.fillStyle = WASHD; ctx.fillRect(70, 270, 820, 34); ctx.strokeRect(70, 270, 820, 34);
    const sw = Math.sin((t - st.at) * 2.1) * (.05 + .07 * ramp(t, tHa - .2, tHa + .5)), top = [480, -60];
    ctx.save(); ctx.translate(...top); ctx.rotate(sw);
    ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); for (let k = 1; k <= 12; k++) ctx.lineTo(Math.sin(k * 1.3) * 4, k * 30); ctx.stroke(); // tek ip, hafif kıvrımlı
    ctx.beginPath(); ctx.moveTo(0, 360); ctx.quadraticCurveTo(-60, 400, -90, 470); ctx.moveTo(0, 360); ctx.quadraticCurveTo(60, 400, 90, 470); ctx.stroke();
    // sepetteki figür (yalnız göğüs üstü), yüzünde komedi maskesi
    ctx.save(); ctx.beginPath(); ctx.rect(-300, 0, 600, 500); ctx.clip(); // yalnız sepetin üstü (bacaklar sepette)
    figure(ctx, { x: 0, y: 560, s: 4.4, dir: 1, sty: STY_LEK, lk: lkW.SOK, seed: 4, still: true, noFarArm: true, p: { torso: .08, neck: .1, head: -.05, shN: 2.0, elN: 1.1, handN: 'point', mouthFlat: true } });
    ctx.restore();
    // maske: büyük kaşlı, ağzı açık (sepya çizgi, krem); karikatür sınırında, beyaz göz yok
    { const hx = 4, hy = 560 - 35.2 * 4.4 - 6 * 4.4; ctx.fillStyle = '#E8D7B4'; ctx.beginPath(); ctx.ellipse(hx + 14, hy, 34, 40, .1, 0, TAU); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(hx - 4, hy - 16); ctx.quadraticCurveTo(hx + 10, hy - 30, hx + 26, hy - 18); ctx.moveTo(hx + 18, hy - 14); ctx.quadraticCurveTo(hx + 34, hy - 28, hx + 46, hy - 12); ctx.stroke();
      ctx.fillStyle = SK.sepia; ctx.beginPath(); ctx.ellipse(hx + 8, hy - 8, 4, 3, 0, 0, TAU); ctx.ellipse(hx + 30, hy - 6, 4, 3, 0, 0, TAU); ctx.fill();
      ctx.beginPath(); ctx.ellipse(hx + 22, hy + 18, 14, 9 + 3 * Math.abs(Math.sin(t * 4)), 0, 0, TAU); ctx.fillStyle = '#5A3E2A'; ctx.fill(); }
    // sepet
    ctx.fillStyle = '#C9AE82'; ctx.beginPath(); ctx.moveTo(-100, 470); ctx.lineTo(100, 470); ctx.lineTo(80, 620); ctx.lineTo(-80, 620); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.5)'; ctx.lineWidth = 1.4; for (let k = 1; k < 6; k++) { ctx.beginPath(); ctx.moveTo(-100 + k * 3.5, 470 + k * 25); ctx.lineTo(100 - k * 3.5, 470 + k * 25); ctx.stroke(); } for (let k = -3; k <= 3; k++) { ctx.beginPath(); ctx.moveTo(k * 28, 470); ctx.lineTo(k * 22, 620); ctx.stroke(); }
    ctx.restore();
    // seyirciler (önde, alt köşe): başlar farklı boy ve aralıkta; 'gülünç'te sallanır
    const lau = ramp(t, tGu - .1, tGu + .3) * (1 - ramp(t, tGu + 1.5, tGu + 2.2));
    [[150, 1010, 1.0], [270, 990, 1.12], [395, 1015, .95], [540, 995, 1.08], [700, 1008, 1.0], [810, 990, 1.1]].forEach(([x, y, k], i) => {
      const b = lau * 8 * Math.sin(t * 14 + i * 1.7); ctx.fillStyle = 'rgba(122,90,64,.55)'; ctx.beginPath(); ctx.ellipse(x, y + b, 34 * k, 40 * k, 0, 0, TAU); ctx.fill(); ctx.fillRect(x - 46 * k, y + 30 * k + b, 92 * k, 80); });
    // orta ayraç: dikey meander bandı
    ctx.save(); ctx.translate(960, -100); ctx.rotate(PI / 2); meander(ctx, 0, 1400, 0, 46, SK.sepiaL, '#EADCC0'); ctx.restore();
    // SAĞ: rulo ve bilge Sokrates
    scrollFront(ctx, 1110, 1760, 210, 880);
    for (let k = 0; k < 8; k++) { dipinto(ctx, SOK_TXT[k].slice(0, 7), 1150, 260 + k * 82, 26, { col: SK.sepia, align: 'left', w: .1, ls: .25, seed: 70 + k, a: .8 }); dipinto(ctx, SOK_TXT[k].slice(7, 13), 1600, 260 + k * 82, 26, { col: SK.sepia, align: 'left', w: .1, ls: .25, seed: 80 + k, a: .8 }); }
    wiseSok(ctx, 1440, 540, 5.6, t, { open: .6 + .1 * Math.sin(t * .7) });
    // ışık: başta iki yarı loş; 'Aristophanes' sol, 'bilge' sağ aydınlanır (çarpma ile karartma)
    const L = 1 - ramp(t, tAr - .2, tAr + .5, E.io2) * (1 - .45 * ramp(t, tBi - .2, tBi + .5)), R = 1 - ramp(t, tPl, tBi + .4, E.io2);
    ctx.save(); baseT(ctx); ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = `rgba(${Math.round(255 - 70 * L)},${Math.round(255 - 75 * L)},${Math.round(255 - 70 * L)},1)`; ctx.fillRect(0, 0, 940, H);
    ctx.fillStyle = `rgba(${Math.round(255 - 70 * R)},${Math.round(255 - 75 * R)},${Math.round(255 - 70 * R)},1)`; ctx.fillRect(980, 0, 940, H); ctx.restore();
  }, { mb: 4, post: POSTW });

  // P090 · ayrıntı · F09 · Bir mektup rulosu; bir satır parlar (künye: İkinci Mektup 314c, sahteliği tartışmalı)
  //   'ulaşan' bağ çözülür; 'mektup' rulo açılır; 'yoktur' satır yazılır gibi belirir; 'taşıyanlar' ikinci satır; 'gençleşmiş' son satır, satırlar sepya renge döner
  const L314 = ['ΟΥΔΕΣΤΙΝΣΥΓΓΡΑΜΜΑ', 'ΠΛΑΤΩΝΟΣΟΥΔΕΝΟΥΔΕΣΤΑΙ', 'ΤΑΔΕΝΥΝΛΕΓΟΜΕΝΑ', 'ΣΩΚΡΑΤΟΥΣΕΣΤΙΝΚΑΛΟΥ', 'ΚΑΙΝΕΟΥΓΕΓΟΝΟΤΟΣ']; // Ep. II 314c (kamu malı)
  plan('P090', (ctx, st) => {
    const t = st.t, W = (w, n, e) => Wd('F09', w, n, e), tUl = W('ulaşan'), tMe = W('mektup'), tIc = W('içinde'), tYo = W('yoktur'), tTa = W('taşıyanlar'), tGe = W('gençleşmiş'), tAi = W('aittir', 0, true);
    S3.cam(ctx, [960, 560, 1.18], [960, 548, 1.28], st);
    wbg(ctx, { floor: false });
    // masa yüzeyi (soluk yıkama) ve rulo: açılma 'mektup'ta
    ctx.fillStyle = 'rgba(205,180,140,.3)'; ctx.fillRect(-300, 760, 2600, 600);
    const op = ramp(t, st.at + .5, tUl + .4, E.io3) /* K4: rulo planın başında açılır (önce 7 sn kapalı duruyordu) */, xL = 380, wMax = 1160, xR = xL + 40 + wMax * op, y0 = 300, y1 = 760;
    if (op > .01) { ctx.fillStyle = '#F2E6CC'; ctx.fillRect(xL, y0, xR - xL, y1 - y0); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 2; ctx.strokeRect(xL, y0, xR - xL, y1 - y0); }
    for (const [x, big] of [[xL, 0], [xR, 1]]) { const r = big ? lerp(46, 26, op) : 24; ctx.fillStyle = '#D9C49A'; ctx.beginPath(); ctx.roundRect(x - r, y0 - 18, 2 * r, y1 - y0 + 36, r); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.stroke();
      ctx.strokeStyle = 'rgba(74,48,32,.35)'; ctx.lineWidth = 1.4; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(x - r + k * r / 2, y0 - 14); ctx.lineTo(x - r + k * r / 2, y1 + 14); ctx.stroke(); } }
    // bağ (ip): 'ulaşan'da çözülüp düşer
    const un = ramp(t, st.at, st.at + .7, E.io2), cx = xR + 4;
    if (op < .2) { ctx.strokeStyle = '#8A6A48'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(cx - 46, 520); ctx.quadraticCurveTo(cx, 530 + 6 * Math.sin(t * 2), cx + 46, 520); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx + 40, 524); ctx.quadraticCurveTo(cx + 80, 560 + 140 * un, cx + 60 + 50 * un, 620 + 150 * un); ctx.stroke(); }
    // önceki satırlar (soluk), sonra 314c satırları yazılır gibi belirir, 'gençleşmiş'ten sonra sepyaya döner
    ctx.save(); ctx.beginPath(); ctx.rect(xL + 20, y0, xR - xL - 40, y1 - y0); ctx.clip();
    const pre = ramp(t, tUl, tMe + .4);
    for (let k = 0; k < 2; k++) dipinto(ctx, ['ΠΛΑΤΩΝΔΙΟΝΥΣΙΩΙΕΥΠΡΑΤΤΕΙΝ', 'ΠΕΡΙΤΟΥΠΡΩΤΟΥ'][k], xL + 60, 340 + k * 60, 26, { col: SK.sepiaL, align: 'left', w: .09, ls: .25, seed: 90 + k, a: .55 * pre });
    const wr = [ramp(t, tYo - .4, tYo + .6, E.lin), ramp(t, tYo + .5, W('onun', 1) + .3, E.lin), ramp(t, W('onun', 1), tTa + .5, E.lin), ramp(t, tTa + .4, tGe + .2, E.lin), ramp(t, tGe, tAi, E.lin)];
    const sep = ramp(t, tAi - .2, tAi + 1.2, E.io2);
    const glowA = (1 - sep) * ramp(t, tYo - .4, tYo + .3);
    L314.forEach((s, k) => { if (wr[k] <= 0) return; const y = 480 + k * 56, wd = dipX(s, 30, 1, .25);
      if (glowA > 0) { ctx.fillStyle = `rgba(200,140,80,${(.22 * glowA * Math.min(1, wr[k] * 3)).toFixed(3)})`; ctx.beginPath(); ctx.roundRect(xL + 50, y - 28, wd * wr[k] + 24, 56, 10); ctx.fill(); }
      dipinto(ctx, s, xL + 60, y, 30, { col: mixCol('#7A2E1A', '#4A3020', sep), align: 'left', p: wr[k], w: .11, ls: .25, seed: 100 + k }); });
    ctx.restore();
  }, { mb: 4, post: POSTW, over: (ctx, st) => { const a0 = Wd('F09', 'mektup') - st.at; kunye(ctx, 'Platon’a atfedilen İkinci Mektup, 314c (sahteliği tartışmalı)', st.lt - a0, st.d - a0, { col: YAZI.sepya, panelRGB: '236,226,206' }); } });

  // P091 · orta · F10 · Ilissos kıyısı (Phaidros): Sokrates konuşur, yanında genç (elinde rulo); 'güvenmez' eli yazıyı değil ağzını gösterir
  plan('P091', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F10', w, n), tTu = W('tuhafı'), tDi = W('diyalogda'), tYa = W('yazıya'), tGu = W('güvenmez');
    S3.cam(ctx, [930, 600, 1.3], [940, 596, 1.36], st);
    wbg(ctx, { fl: 820 });
    // ırmak: alt bantta yatay sepya dalga çizgileri (akar)
    ctx.fillStyle = 'rgba(154,167,174,.35)'; ctx.fillRect(-400, 830, 2800, 400);
    ctx.strokeStyle = 'rgba(90,110,120,.6)'; ctx.lineWidth = 2.2; for (let k = 0; k < 9; k++) { const y = 860 + k * 26, ph = (t * 40 + k * 70) % 240; ctx.beginPath(); for (let x = -400 - ph; x < 2400; x += 60) { ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 15, y - 6, x + 30, y); } ctx.stroke(); }
    // çınar (solda), kayalar (oturak)
    vaseTree(ctx, 300, 820, 2.1, 21, t, { fill: '#C8B48C', ink: SK.sepia, branches: 7, reach: 140 });
    for (const [x, w] of [[720, 150], [1110, 160]]) { ctx.fillStyle = WASH; ctx.beginPath(); ctx.ellipse(x, 820 - 40, w / 2, 48, 0, PI, TAU); ctx.lineTo(x + w / 2, 822); ctx.lineTo(x - w / 2, 822); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.stroke(); }
    // Phaidros (genç, sakalsız): rulo elinde; 'tuhafı'da ruloyu kaldırır
    const lift = ramp(t, tTu - .1, tTu + .6, E.io2) * (1 - .4 * ramp(t, tGu, tGu + .6)), sPh = 5.6;
    const fPh = lekSeat(720, 820 - 80 - 4 * sPh, sPh, 1, { ...lkW.STU(1), beard: undefined }, { neck: .02, head: -.04, handN: 'fist' }, { seed: 44, fd: 24, ik: { hN: [720 + lerp(10, 22, lift) * sPh, 820 - 90 - lerp(10, 40, lift) * sPh] } });
    fPh.ik.fN[1] = fPh.ik.fF[1] = 860; let JP, MP; fPh.onJoints = (j, m) => { JP = j; MP = m; };
    figure(ctx, fPh);
    { const wr = jointPt(ctx, MP, JP.AN.wr); ctx.save(); ctx.translate(wr[0] + 6, wr[1] - 4); ctx.rotate(-.5); ctx.fillStyle = '#EFE2C4'; ctx.fillRect(-9, -50, 18, 100); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2; ctx.strokeRect(-9, -50, 18, 100); ctx.restore(); }
    // Sokrates: konuşur ('diyalogda' başı ruloya döner, 'güvenmez' eli ağzına: işaret parmağı dudakta değil, önünde)
    const sS = 6.0, turn = ramp(t, tDi - .2, tDi + .4) * (1 - ramp(t, tGu - .3, tGu + .2)), mouth = ramp(t, tGu - .25, tGu + .35, E.io2);
    const fS = lekSeat(1110, 820 - 80 - 4 * sS, sS, -1, lkW.SOK, { neck: .06 + .12 * turn, head: .05 + .1 * turn, mouthOpen: .3 * Math.abs(Math.sin(t * 7)) * (1 - turn), mouthFlat: false, handN: mouth > .5 ? 'point' : 'flat', noFarArm: false }, { seed: 3, fd: 22 });
    fS.ik.fN[1] = fS.ik.fF[1] = 860;
    { const { J, M } = joints(ctx, fS), mp = headPt(ctx, J, M, [9.6, -3.4]); fS.ik.hN = lerp2([1110 - 10 * sS, 820 - 100], mp, mouth); fS.p.wrN = .4 * mouth; }
    figure(ctx, fS);
  }, { mb: 4, post: POSTW });

  // P092 · yakın · F11 · Bir duvar resmindeki figür: soru sorulur, resim susar; 'savunamaz' resim solar
  //   Soran: önde, profil (beyaz zemin). Resim: duvarda pano (kırmızı figür, siyah zemin); resimdeki figür hiç kıpırdamaz (her soruda aynı).
  plan('P092', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F11', w, n), tSo = W('sorarsan'), tSu = W('susar'), tYa = W('yazı'), tSo2 = W('sorarsan', 1), tHe = W('hep'), tKe = W('kendini'), tSa = W('savunamaz');
    S3.cam(ctx, [1000, 520, 1.55], [985, 515, 1.62], st);
    wbg(ctx, { floor: false });
    // duvar: taş sıraları (soluk)
    ctx.strokeStyle = 'rgba(122,90,64,.18)'; ctx.lineWidth = 2; for (let k = 0; k < 8; k++) { const y = 120 + k * 120; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1920, y); ctx.stroke(); for (let i = 0; i < 8; i++) { const x = (k % 2) * 130 + i * 260; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 120); ctx.stroke(); } }
    // pano (pinax): kırmızı figür; 'savunamaz'da solar (renk kaçar, zemine karışır)
    const fade = ramp(t, tSa - .1, tSa + 1.2, E.io2), px = 1080, py = 250, pw = 600, ph = 500;
    ctx.save(); ctx.globalAlpha *= 1 - .78 * fade;
    ctx.fillStyle = '#8A6A48'; ctx.fillRect(px - 16, py - 16, pw + 32, ph + 32); ctx.fillStyle = '#16100C'; ctx.fillRect(px, py, pw, ph);
    ctx.save(); ctx.beginPath(); ctx.rect(px, py, pw, ph); ctx.clip();
    figure(ctx, { x: px + 330, y: py + 250, s: 4.8, dir: -1, sty: STY.red, lk: { ...LK_PLA, beard: 'long', old: true }, seed: 77, still: true,
      p: { torso: .02, neck: .02, head: 0, shN: .9, elN: .5, handN: 'open', shF: -.1, elF: .3, ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [px + 330 - 6 * 4.8, py + 250 + 44.2 * 4.8, 0], fF: [px + 330 + 5 * 4.8, py + 250 + 44.2 * 4.8, 0] } });
    meander(ctx, px, px + pw, py + ph - 30, 30, SK.clay, '#16100C');
    ctx.restore(); ctx.restore();
    // soran (önde, sol): baş ve omuz, profil sağa; 'sorarsan'da ağzı açılır, 'yazı'da öne eğilir, 'kendini'de başı yana eğilir
    const ask = Math.max(0, Math.sin(clamp((t - tSo + .1) / .9) * PI)) + Math.max(0, Math.sin(clamp((t - tSo2 + .1) / .9) * PI)) * .9;
    const lean = ramp(t, tYa - .2, tYa + .6, E.io2), tilt = ramp(t, tKe - .2, tKe + .5, E.io2);
    figure(ctx, { x: 470 + 40 * lean, y: 1060, s: 13, dir: 1, sty: STY_LEK, lk: lkW.STU(4), seed: 45, idle: .5,
      p: { torso: .06 + .08 * lean, neck: .04 + .05 * lean, head: -.06 + .08 * tilt, shN: .1, elN: .3, mouthOpen: .55 * ask, mouthFlat: false, browUp: .4 * ask } });
  }, { mb: 4, post: POSTW });

  // P096 · geniş · F15 · Beyaz zemin: Akademi'den çıkan öğrenciler, ellerinde rulolar, farklı yönlere dağılır; 'çoğaldı' figürler çoğalır
  //   Dağınık: farklı derinlik, yön, boy ve hız; dizi ya da saf yok.
  const WALKERS = [ // [çıkış çapası, yön, derinlik zemini, ölçek, hız (px/sn), lk]
    ['F15@vazgeçmedi', 1, 860, 4.4, 120, 0], ['F15@ödedi', -1, 905, 4.8, 115, 1], ['F15@mahkemede', 1, 950, 5.2, 140, 2],
    ['F15@dediği', -1, 835, 4.0, 100, 3], ['F15@hesap', 1, 925, 4.9, 130, 4], ['F15@soranlar', -1, 975, 5.4, 150, 5],
    ['F15@gerçekten', 1, 815, 3.7, 95, 0], ['F15@çoğaldı', -1, 880, 4.6, 125, 2], ['F15@çoğaldı+0.3', 1, 995, 5.6, 160, 1], ['F15@çoğaldı+0.6', -1, 845, 4.2, 140, 4],
  ];
  plan('P096', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F15', w, n), tV = W('vazgeçmedi'), tB = W('bedelini');
    S3.cam(ctx, [960, 560, .98], [960, 570, 1.02], st);
    wbg(ctx, { fl: 800 });
    ctx.fillStyle = 'rgba(205,180,140,.22)'; ctx.fillRect(-400, 800, 2800, 400);
    for (const [x, s2, sd] of [[120, 1.4, 31], [400, 1.1, 32], [1520, 1.2, 33], [1820, 1.5, 34]]) olive(ctx, x, 800, s2, sd, t);
    // Akademi kapısı (propylon): iki sütun, alınlık; 'vazgeçmedi' kapı kanatları açılır
    const op = ramp(t, tV - .2, tV + 1.0, E.io2);
    ctx.fillStyle = '#F0E4CA'; ctx.fillRect(840, 520, 240, 280);
    ctx.fillStyle = '#C9B28A'; ctx.fillRect(850, 530, 110 * (1 - op), 270); ctx.fillRect(1070 - 110 * (1 - op), 530, 110 * (1 - op), 270);
    column(ctx, 820, 470, 800, 46, WASHD, SK.sepia); column(ctx, 1100, 470, 800, 46, WASHD, SK.sepia);
    ctx.fillStyle = WASHD; ctx.fillRect(780, 440, 360, 36); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.strokeRect(780, 440, 360, 36);
    ctx.beginPath(); ctx.moveTo(770, 440); ctx.lineTo(960, 380); ctx.lineTo(1150, 440); ctx.closePath(); ctx.fillStyle = '#D9C6A4'; ctx.fill(); ctx.stroke();
    // yürüyenler (arkadan öne doğru sıralı çizim), kapıdan çıkar ve dağılır; elde rulo
    const list = WALKERS.map(w => ({ w, t0: A(w[0]) })).filter(o => t > o.t0).sort((a, b) => a.w[2] - b.w[2]);
    for (const { w: [, dir, gy, s, v, li], t0 } of list) {
      const x = 960 + dir * (v * 1.5 * (t - t0) + 60 + (li * 53) % 160), lk = lkW.STU(li); let J0, M0;
      const app = clamp((t - t0) / .4);
      lekWalk(ctx, t, x, s, dir, lk, { seed: 80 + li, fl: gy, stride: 30, a: app, onJoints: (j, m) => { J0 = j; M0 = m; }, p: { shN: .15, elN: 1.2, handN: 'fist' } });
      if (J0) { const wr = jointPt(ctx, M0, J0.AN.wr); ctx.save(); ctx.globalAlpha *= app; ctx.translate(wr[0], wr[1]); ctx.scale(dir, 1); ctx.rotate(-.12);
        // K4 (Fable hassasiyet [3]): dik rulo + önünden geçen kol haç okunuyordu → yatay silindir, el ucundan tutar (kesişim yok)
        ctx.fillStyle = '#EFE2C4'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.roundRect(-1 * s, -1.8 * s, 15 * s, 3.6 * s, 1.8 * s); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(14 * s, 0, .9 * s, 1.8 * s, 0, 0, TAU); ctx.stroke();
        ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.1; for (const k of [4.5, 9]) { ctx.beginPath(); ctx.moveTo(k * s, -1.8 * s); ctx.lineTo(k * s, 1.8 * s); ctx.stroke(); } ctx.restore(); }
    }
  }, { mb: 4, post: POSTW });
})();
