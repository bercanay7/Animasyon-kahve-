// Sokrates, bedel Shorts'u: dikey için yazılmış planlar (dünya 1080×1920; filmin vazo motoru ve S3 yardımcıları).
// Her plan bir kesitle ya da kesit içindeki bir kelimeyle başlar; içteki olaylar kelimelere bağlı (W('D11','para')): ses değişirse görüntü kayar.
// P1, P6, P8 filmin onaylı planlarından (P070, P071, P077) gövdesiyle alındı, kamera dikeye kuruldu; öbürleri dikey için yazıldı.
// Ölçek sırası: yakın → orta → geniş → yakın → orta → yakın → orta → yakın → ayrıntı (ardışık iki plan aynı ölçekte değil).
// Dikey kuralı: yükseklik anlam taşır (yol tepeye çıkar, yasaların gölgesi duvarı doldurur, güneş pencerede alçalır).
'use strict';
(() => {
  const S3 = window.S3, { FL, BY } = S3.CELL, SS = 6.6;
  const W = (id, w, n, e) => Wd(id, w, n, e);
  const KS = i => SZ.KESIT[i].t0;
  const TINT = 'rgba(16,22,34,.42)';
  const talk = (t, a, b, k = .55) => t > a && t < b ? k * Math.abs(Math.sin((t - a) * 9.5)) * clamp((t - a) / .15) * clamp((b - t) / .15) : 0;
  const bg = (ctx, t, o = {}) => { const cool = o.cool ?? 0;
    S3.cell(ctx, t, { sun: o.sun ?? .8, door: o.door || 0, patch: 0, coolCol: `rgba(${Math.round(lerp(46, 40, cool))},${Math.round(lerp(60, 62, cool))},${Math.round(lerp(86, 104, cool))},${lerp(.36, .5, cool).toFixed(2)})`, winA: o.winA, sunDrop: o.sunDrop }); };
  // dikey kadrajda zemin aşağı uzar (filmin zemini FL+500'de biter)
  const floor = ctx => { ctx.fillStyle = '#140B07'; ctx.fillRect(-600, FL + 2, 3200, 2400); };
  const fig = (ctx, f, tint = TINT) => shadedFigure(ctx, f, { tint });
  const KAYIT = (t0, id, olcek, ne, draw, o = {}) => { PLAN[id] = { at: 'A01', set: 'SHORTS', olcek, ne }; shot(t0, draw, { id, tr: { type: 'cut' }, mb: 4, ...o }); };

  // ── P1 · yakın · A01 · ilk kare: kâse verenin elinde, Sokrates elini uzatır; 'kâse' kâse ele gelir; 'Kaçabilirdi' veren el çekilir; 'Kaçmadı' bakış ──
  KAYIT(KS(0), 'P1', 'yakın', 'Kâse ele geliyor (filmin P070\'i, dikey)', (ctx, st) => {
    const t = st.t, tK = W('A01', 'kâse'), tA = W('A01', 'kaçabilirdi'), tD = W('A01', 'kaçmadı'), tBa = W('A01', 'kaçmadı');
    S3.cam(ctx, [860, 430, 1.0], [880, 415, 1.05], st);
    nightGlaze(ctx, { x: 1250, y: 520, r: 1100, cool: 'rgba(44,60,88,.5)' });
    const cup = [1190, 660], cw = 390;
    const give = ramp(t, st.at - 1.6, tK + .1, E.out3) /* ilk karede kâse kadrajda, verenin elinde */, leave = ramp(t, tA + .25, tA + 1.1, E.io2);
    const cupX = lerp(cup[0] + 260, cup[0], give), cupY = lerp(cup[1] + 30, cup[1], give);
    const s = 22, grip = ramp(t, tK - .35, tA + .05, E.io2), look = ramp(t, tD - .25, tD + .35, E.io2) , eyeA = ramp(t, tBa - .2, tBa + .3, E.io2);
    const fS = { x: 520, y: 1220, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 5, idle: .3, noFarArm: true, faceW: 1.1, extra: drape(LK_SOK.himCol),
      p: { torso: .12, neck: .1 - .05 * look, head: .18 - .14 * look, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: 'flat', eyeWide: .25 * look + .1 * eyeA, scowl: .2 * look, mouthFlat: true, blink: 0 } };
    const hand0 = [cup[0] - 330, cup[1] + 300], hand1 = [cupX - 22, cupY + 2];
    fS.ik = { hN: lerp2(hand0, hand1, grip) };
    if (leave < 1) S3.arm(ctx, [2010 + 200 * leave, 430], [cupX + 34 + 420 * E.in2(leave), cupY + 26 + 160 * leave], 22, { bend: 1, hand: 'flat', flip: -1, fill: SK.clay, sleeve: { col: '#33180E', to: .62 }, tint: 'rgba(16,22,34,.5)' });
    S3.kase(ctx, cupX, cupY, cw, { view: .38 });
    const { J, M } = joints(ctx, fS);
    shadedFigure(ctx, fS, { tint: 'rgba(16,22,34,.46)' });
    const sh = jointPt(ctx, M, J.shoulder), wr = jointPt(ctx, M, J.AN.wr);
    S3.arm(ctx, sh, wr, s, { bend: -1, hand: grip > .8 ? 'fist' : 'flat', flip: 1, k: 1.1, fill: SK.clay, sleeve: { col: LK_SOK.robeCol, to: .5 }, shoulder: {}, tint: 'rgba(16,22,34,.46)' });
  });

  // ── P2 · orta · D11 · hücre kapısında Kriton, yatağın kenarında oturan Sokrates'e eğilir; 'para' avucunda kese açılır, sikkeler parlar ──
  KAYIT(KS(1), 'P2', 'orta', "Kriton'un planı: kapıda kese", (ctx, st) => {
    const t = st.t, tPl = W('D11', 'planı'), tPa = W('D11', 'para'), tH = W('D11', 'hazırdı');
    S3.cam(ctx, [1470, 520, 1.5], [1485, 510, 1.56], st);
    bg(ctx, t, { sun: .75, door: .55, doorLight: 'rgba(120,96,80,A)' }); floor(ctx);
    S3.bed(ctx); S3.lamp(ctx, t, 1180, FL - 4, 1.3, .9);
    fig(ctx, S3.seated(1290, BY - 8 - 4 * SS, SS, 1, LK_SOK, { neck: .06, head: .06 }, { seed: 3, fd: 15 }));
    const lean = ramp(t, tPl - .3, tPl + .5, E.io2), open = ramp(t, tPa - .25, tPa + .3, E.out3);
    const fk = S3.standing(1640, 6.5, -1, LK_KRI, { torso: .05 + .18 * lean, neck: .12 + .12 * lean, head: .1 + .08 * lean, shN: .55 + .35 * open, elN: .5 - .3 * open, handN: 'flat' }, { seed: 17 });
    let J0, M0; fk.onJoints = (j, m) => { J0 = j; M0 = m; }; fig(ctx, fk);
    if (J0) { const wr = jointPt(ctx, M0, J0.AN.wr), x = wr[0] - 14, y = wr[1] - 6;
      // kese: deri torba, ağzı ipli; 'para'da ağzı açılır, sikkeler görünür; 'hazırdı'da bir sikke avuca kayar
      ctx.save(); ctx.translate(x, y); ctx.fillStyle = '#5E2C18'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2;
      ctx.beginPath(); ctx.moveTo(-26, -6); ctx.quadraticCurveTo(-34, 30, 0, 34); ctx.quadraticCurveTo(34, 30, 26, -6); ctx.quadraticCurveTo(0, -14 - 6 * open, -26, -6); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = '#C9A877'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-20, -8); ctx.lineTo(20, -8); ctx.stroke();
      if (open > 0) for (let i = 0; i < 4; i++) { const cx = -14 + i * 9, cy = -12 - 5 * open - (i % 2) * 4;
        ctx.fillStyle = `rgba(232,${190 - i * 6},104,${open})`; ctx.beginPath(); ctx.ellipse(cx, cy, 7, 4, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = `rgba(90,50,20,${open})`; ctx.lineWidth = 1; ctx.stroke(); }
      const slide = ramp(t, tH, tH + .5, E.out2);
      if (slide > 0) { ctx.fillStyle = 'rgba(240,198,110,.95)'; ctx.beginPath(); ctx.ellipse(-30 - 30 * slide, 6 + 26 * E.in2(slide), 7, 4, .3 * slide, 0, TAU); ctx.fill(); }
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 0, -14, 90, `rgba(255,190,100,${(.25 * open).toFixed(3)})`); ctx.restore();
      ctx.restore(); }
  });

  // ── P3 · geniş · D11 'yabancı'dan · gece yolu tepeye çıkar: yolda fenerli iki üç yabancı dost bekler; 'Tesalya' uzak tepeler ağarır ──
  KAYIT(W('D11', 'yabancı') - .12, 'P3', 'geniş', 'Tesalya yolu: tepeye çıkan gece yolu, fenerli dostlar', (ctx, st) => {
    const t = st.t, tY = W('D11', 'yabancı'), tTe = W('D11', 'tesalya'), tK = W('D11', 'koruyacak');
    S3.cam(ctx, [540, 960, 1.0], [540, 920, 1.05], st);
    nightGlaze(ctx, { x: 540, y: 300, r: 1400, cool: 'rgba(46,60,96,.5)' });
    // yıldızsız gök; uzak tepeler (Tesalya): 'Tesalya'da kenarlarına soluk sıcak ışık
    const dawn = ramp(t, tTe - .2, tTe + 1.2, E.sine);
    const hill = (pts, col) => { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(-200, 2200); for (const p of pts) ctx.lineTo(p[0], p[1]); ctx.lineTo(1300, 2200); ctx.fill(); };
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 760, 520, 620, `rgba(200,120,60,${(.28 * dawn).toFixed(3)})`); ctx.restore();
    hill([[-200, 600], [160, 520], [420, 560], [700, 470], [980, 540], [1300, 500]], '#2A1A16');
    hill([[-200, 780], [240, 700], [560, 760], [860, 690], [1300, 760]], '#3A2014');
    ctx.strokeStyle = `rgba(232,146,84,${(.5 * dawn).toFixed(3)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-200, 600); ctx.lineTo(160, 520); ctx.lineTo(420, 560); ctx.lineTo(700, 470); ctx.lineTo(980, 540); ctx.lineTo(1300, 500); ctx.stroke();
    hill([[-200, 1100], [300, 980], [700, 1040], [1300, 960]], '#4A2414');
    // yol: alttan (hapishane duvarının kapısı) tepeye kıvrılarak çıkar; kenar çizgisi kil
    ctx.fillStyle = '#5E3A26'; ctx.beginPath(); ctx.moveTo(380, 2000); ctx.bezierCurveTo(460, 1500, 820, 1300, 600, 1060); ctx.bezierCurveTo(470, 920, 640, 800, 690, 720);
    ctx.lineTo(706, 722); ctx.bezierCurveTo(680, 820, 540, 930, 660, 1070); ctx.bezierCurveTo(900, 1320, 640, 1520, 700, 2000); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(201,112,63,.35)'; ctx.lineWidth = 2.5; ctx.stroke();
    // önde hapishane duvarı ve kapı aralığı (alt kenar): Sokrates'in kalacağı yer
    ctx.fillStyle = '#24120A'; ctx.fillRect(-200, 1640, 1500, 600); ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-200, 1640); ctx.lineTo(1300, 1640); ctx.stroke();
    ctx.strokeStyle = 'rgba(201,112,63,.14)'; ctx.lineWidth = 2; for (let k = 0; k < 3; k++) { const y = 1700 + k * 90; ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(1300, y); ctx.stroke(); }
    ctx.fillStyle = '#080505'; ctx.fillRect(470, 1650, 150, 300); ctx.strokeStyle = SK.clay; ctx.lineWidth = 6; ctx.strokeRect(470, 1650, 150, 300);
    // yabancı dostlar: yol boyunca dağınık (sıra değil), fenerli; 'yabancı'da belirir, 'koruyacak'ta fenerler yükselir
    const D = [[640, 1270, 2.6, -1, 0], [575, 1010, 1.8, 1, .35], [690, 790, 1.2, -1, .7]];
    D.forEach(([x, y, s, dir, k], i) => { const a = ramp(t, tY - .2 + k, tY + .3 + k, E.out2); if (a <= 0) return;
      const up = ramp(t, tK - .2, tK + .5, E.io2);
      ctx.save(); ctx.globalAlpha *= a;
      fig(ctx, { x, y: y - 44.2 * s, s, dir, sty: STY.red, lk: S3.LK.GOR, seed: 90 + i, idle: .6, p: { torso: .03, neck: .05, head: .05, shN: .4 + .5 * up, elN: .9, handN: 'fist', ankN: 0, ankF: 0, mouthFlat: true } }, 'rgba(10,14,26,.55)');
      const lx = x + dir * 13 * s, ly = y - (30 + 10 * up) * s;
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, lx, ly, 46 * s, `rgba(255,170,90,${(.45 * a).toFixed(3)})`); ctx.restore();
      ctx.fillStyle = '#F2B060'; ctx.beginPath(); ctx.ellipse(lx, ly, 2.4 * s, 3 * s, 0, 0, TAU); ctx.fill();
      ctx.restore(); });
  });

  // ── P4 · yakın · D14 · alt üçte birde oturan Sokrates'in profili; duvarı yasaların gölgesi doldurur: 'Yasalar' sütun gölgeleri yükselir,
  //    'bozarsa' bir sütun eğilir, 'şehir' gölgede kent duvarı ve çatılar belirir, 'kalabilir' gölgeler titrer (hayalet ya da kanat yok: yalnız mimari) ──
  KAYIT(KS(2), 'P4', 'yakın', 'Yasaların gölgesi duvarda: sütunlar ve kent', (ctx, st) => {
    const t = st.t, tY = W('D14', 'yasalar'), tB = W('D14', 'bozarsa'), tS = W('D14', 'şehir'), tK = W('D14', 'kalabilir');
    S3.cam(ctx, [1180, 470, 1.32], [1180, 450, 1.38], st);
    bg(ctx, t, { sun: .6 }); floor(ctx);
    S3.bed(ctx);
    // gölgeler: duvarın üstünde, kandil ışığının karşısında (soğuk, yarı saydam koyu)
    const rise = ramp(t, tY - .2, tY + .9, E.out3), tilt = ramp(t, tB - .1, tB + .5, E.io2) * (1 - ramp(t, tK, tK + .8, E.io2) * .5), city = ramp(t, tS - .2, tS + .6, E.out2);
    const tr = ramp(t, tK - .1, tK + .3) * (1 - ramp(t, tK + .6, tK + 1.2)) * Math.sin(t * 40) * 3;
    ctx.save(); ctx.globalAlpha = .55; ctx.fillStyle = '#05070C';
    for (let i = 0; i < 5; i++) { const x = 930 + i * 120 + tr, h = 520 * rise, w = 54;
      ctx.save(); ctx.translate(x, 600); if (i === 3) ctx.rotate(.16 * tilt);
      ctx.fillRect(-w / 2, -h, w, h); ctx.fillRect(-w / 2 - 12, -h - 18, w + 24, 18); ctx.restore(); }
    // sütunların üstünde düz saçak (revak: kent ve mahkeme). Üçgen alınlık tapınak okunuyordu (dinî çağrışım) → yok
    if (rise > .6) { const a = clamp((rise - .6) / .4); ctx.globalAlpha = .55 * a; ctx.fillRect(880, 54 + 520 * (1 - rise), 580, 26); }
    if (city > 0) { ctx.globalAlpha = .5 * city; ctx.beginPath(); ctx.moveTo(820, 600); const r = rng(14); let x = 820; while (x < 1560) { const w = 40 + r() * 70, h = 60 + r() * 90; ctx.lineTo(x, 600 - h); ctx.lineTo(x + w * .5, 600 - h - 26); ctx.lineTo(x + w, 600 - h); x += w; } ctx.lineTo(1560, 600); ctx.closePath(); ctx.fill(); }
    ctx.restore();
    // Sokrates: yatağın kenarında oturur, başı gölgelere doğru kalkar
    const look = ramp(t, tY, tY + .8, E.io2);
    fig(ctx, S3.seated(1210, BY - 8 - 4 * 7.6, 7.6, -1, LK_SOK, { neck: .06 - .2 * look, head: .04 - .22 * look, handN: 'flat' }, { seed: 3, fd: 15 }));
    S3.lamp(ctx, t, 1430, FL - 4, 1.4, 1);
  });

  // ── P5 · orta · E16 · pencerede güneş dağa değer; Sokrates pencereye bakar; 'hayata' güneş tepeye iner, 'gülünç' başını çevirir ──
  KAYIT(KS(3), 'P5', 'orta', 'Pencerede batan güneş; bir saat kazanmak', (ctx, st) => {
    const t = st.t, tH = W('E16', 'hayata'), tG = W('E16', 'gülünç');
    S3.cam(ctx, [1520, 360, 2.0], [1528, 350, 2.08], st);
    const drop = 22 * ramp(t, tH - .3, tH + 1.4, E.io2);
    bg(ctx, t, { sun: 1, sunDrop: drop }); floor(ctx);
    S3.bed(ctx);
    const turn = ramp(t, tG - .1, tG + .5, E.io2);
    fig(ctx, S3.seated(1450, BY - 8 - 4 * SS, SS, 1, LK_SOK, { neck: -.16 + .2 * turn, head: -.18 + .2 * turn, handN: 'flat' }, { seed: 3, fd: 15 }));
  });

  // ── P6 · yakın · E19 · arkadan: Sokrates kâseyi kaldırır ve içer (filmin P071'i, dikey; dudağa yakın plan yok); 'içti' kâse iner, boş ──
  KAYIT(KS(4), 'P6', 'yakın', 'Arkadan içiş (filmin P071\'i, dikey)', (ctx, st) => {
    const t = st.t, tK = W('E19', 'kâseyi'), tDu = W('E19', 'dudaklarına'), tSa = W('E19', 'sakin'), tI = W('E19', 'içti');
    S3.cam(ctx, [990, 690, 1.08], [990, 670, 1.13], st);
    nightGlaze(ctx, { x: 1240, y: 330, r: 1000, cool: 'rgba(46,60,86,.4)' });
    ctx.strokeStyle = 'rgba(201,112,63,.1)'; ctx.lineWidth = 2;
    for (let k = 0; k < 8; k++) { const y = 40 + k * 130; ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(2200, y); ctx.stroke(); for (let i = 0; i < 9; i++) { const x = (k % 2) * 150 + i * 300 - 120; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 130); ctx.stroke(); } }
    // pencere (önde, sıcak): figür ters ışıkta koyu siluet
    const wx = 1240, wy = 170, ww = 230, wh = 196;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, wx + ww / 2, wy + wh / 2, 720, `rgba(190,92,40,${(.3 + .03 * Math.sin(t * .7)).toFixed(3)})`); ctx.restore();
    const sky = ctx.createLinearGradient(0, wy, 0, wy + wh); sky.addColorStop(0, '#9A4A24'); sky.addColorStop(1, '#D88A50');
    ctx.fillStyle = sky; ctx.fillRect(wx, wy, ww, wh); ctx.fillStyle = '#2A140B'; ctx.beginPath(); ctx.moveTo(wx, wy + wh); ctx.lineTo(wx, wy + wh * .7); ctx.quadraticCurveTo(wx + ww * .5, wy + wh * .58, wx + ww, wy + wh * .74); ctx.lineTo(wx + ww, wy + wh); ctx.fill();
    ctx.fillStyle = SK.glaze; for (const k of [.24, .5, .76]) ctx.fillRect(wx + ww * k - 8, wy, 16, wh);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 8; ctx.strokeRect(wx, wy, ww, wh);
    ctx.fillStyle = '#140B07'; ctx.fillRect(-200, 960, 2400, 1200); ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-200, 960); ctx.lineTo(2200, 960); ctx.stroke();
    // zaman: 'kâseyi' kaldırır → 'dudaklarına' baş hizasında → 'sakin sakin' içer (baş hafif geriye) → 'içti' iner, sağ elde boş kâse
    const up = ramp(t, tK - .3, tDu + .6, E.sine), down = ramp(t, tI + .05, tI + 1.0, E.io2), drink = ramp(t, tSa - .3, tI, E.io2) * (1 - down);
    const bx = 880, by = 520 + 10 * drink; // başın merkezi
    const body = '#3A1F14', skin = '#4A2A1A', him = '#2A140C', ink = '#0A0705';
    const shL = [bx - 150, 690], shR = [bx + 150, 690];
    // dirsekler: kaldırınca yana ve yukarı açılır; ön kollar başın önüne gider (görünmez)
    const elL = lerp2(lerp2([bx - 200, 860], [bx - 225, 640], up), [bx - 205, 860], down), elR = lerp2(lerp2([bx + 200, 860], [bx + 225, 640], up), [bx + 212, 850], down);
    const limb = (a, b, w0, w1) => { const d = sub(b, a), n = scl([-d[1], d[0]], 1 / len(d)); return [add(a, scl(n, w0)), add(lerp2(a, b, .5), scl(n, (w0 + w1) * .55)), add(b, scl(n, w1)), sub(b, scl(n, w1)), sub(lerp2(a, b, .5), scl(n, (w0 + w1) * .55)), sub(a, scl(n, w0))]; };
    // kâse (başın önünde): kalkıkken kulplar ve çanağın kenarı başın iki yanından görünür
    const cupA = clamp(up * 4) * (1 - clamp(down * 2.5)); // yarı saydam 'hayalet' kâse olmasın
    // tur 2: kâse başın üstüne çıkmaz; ağız hizasına kalkar, başın arkasında kaybolur; kulplar yalnız kulak hizasında az görünür (kısa yay: alt karelerde kopya yok)
    if (cupA > .01) { const cy = lerp(by + 250, by + 128, up), cw = 150; // K4 (Fable hassasiyet [4]): kâse başın arkasında kalır, kulplar başın çevresinde halka yapmaz
      ctx.save(); ctx.globalAlpha *= cupA; S3.kase(ctx, bx, cy, cw, { view: .16, rot: -.04 * drink }); ctx.restore(); }
    const fo = lerp2(elR, [elR[0] + 6, 1010], down); // inişte sağ ön kol
    const shapes = [
      { path: c => { c.moveTo(bx - 170, 1220); c.bezierCurveTo(bx - 200, 980, bx - 215, 760, bx - 150, 700); c.quadraticCurveTo(bx - 80, 650, bx, 650); c.quadraticCurveTo(bx + 80, 650, bx + 150, 700); c.bezierCurveTo(bx + 215, 760, bx + 200, 980, bx + 170, 1220); c.closePath(); }, fill: body },
      { path: c => spline(c, limb(shL, elL, 46, 34)), fill: body }, { path: c => spline(c, limb(shR, elR, 46, 34)), fill: body },
      { path: c => c.arc(elL[0], elL[1], 30, 0, TAU), fill: body }, { path: c => c.arc(elR[0], elR[1], 30, 0, TAU), fill: body },
      { path: c => { c.moveTo(bx - 52, 600); c.lineTo(bx + 52, 600); c.lineTo(bx + 66, 680); c.lineTo(bx - 66, 680); c.closePath(); }, fill: skin }, // ense
      { path: c => { c.moveTo(bx, by - 120); c.bezierCurveTo(bx + 70, by - 120, bx + 92, by - 60, bx + 90, by + 4); c.bezierCurveTo(bx + 88, by + 70, bx + 50, by + 108, bx, by + 110); c.bezierCurveTo(bx - 50, by + 108, bx - 88, by + 70, bx - 90, by + 4); c.bezierCurveTo(bx - 92, by - 60, bx - 70, by - 120, bx, by - 120); }, fill: skin }, // baş (arkadan)
      { path: c => { for (const sg of [-1, 1]) { c.moveTo(bx + sg * 84, by - 14); c.quadraticCurveTo(bx + sg * 112, by - 10, bx + sg * 106, by + 22); c.quadraticCurveTo(bx + sg * 100, by + 44, bx + sg * 82, by + 40); c.closePath(); } }, fill: skin }, // kulaklar
    ];
    if (down > .02) shapes.push({ path: c => spline(c, limb(elR, fo, 32, 26)), fill: body });
    // K4 (Fable hassasiyet [4]): ön kollar başa doğru içe kıvrılır; dirsek yuvarlağı tek başına yumruk okunuyordu
    else if (up > .05) { const k = clamp(up * 1.4), hL = lerp2(elL, [bx - 40, by + 18], k), hR = lerp2(elR, [bx + 40, by + 18], k); // ön kol başın yanından öne (yüze) gider, başın arkasında kaybolur
      shapes.push({ path: c => spline(c, limb(elL, hL, 30, 22)), fill: body }, { path: c => spline(c, limb(elR, hR, 30, 22)), fill: body }); }
    S3.union(ctx, shapes, { ink, lw: 3.2, detail: c => {
      // ense saçı: kulaktan kulağa koyu, alt kenarı bukleli (kırçıl birkaç tel); kel tepe kil tonunda
      c.fillStyle = '#1C110B'; c.beginPath(); c.moveTo(bx - 88, by - 6); c.bezierCurveTo(bx - 60, by + 4, bx + 60, by + 4, bx + 88, by - 6);
      c.bezierCurveTo(bx + 90, by + 50, bx + 60, by + 100, bx + 28, by + 108);
      for (let i = 0; i <= 6; i++) { const x = bx + 28 - i * 56 / 6; c.quadraticCurveTo(x - 4, by + 122, x - 9.3, by + 108); }
      c.bezierCurveTo(bx - 60, by + 100, bx - 90, by + 50, bx - 88, by - 6); c.fill();
      c.strokeStyle = 'rgba(170,150,130,.22)'; c.lineWidth = 2; c.lineCap = 'round';
      for (let i = 0; i < 5; i++) { const x = bx - 62 + i * 31 + (i % 2) * 6, y = by + 26 + (i % 3) * 14; c.beginPath(); c.moveTo(x, y); c.bezierCurveTo(x + 10, y + 8, x - 8, y + 18, x + 4, y + 30); c.stroke(); }
      c.strokeStyle = ink; c.lineWidth = 2.4; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(bx + sg * 92, by - 2); c.quadraticCurveTo(bx + sg * 104, by + 10, bx + sg * 96, by + 28); c.stroke(); }
      // himation: sol omuzdan sağ kalçaya çapraz, kıvrımlı; kenar bandı
      c.fillStyle = him; c.beginPath(); c.moveTo(bx - 205, 780); c.quadraticCurveTo(bx - 160, 700, bx - 70, 690); c.lineTo(bx + 205, 990); c.lineTo(bx + 180, 1220); c.lineTo(bx - 180, 1220); c.closePath(); c.fill();
      c.strokeStyle = 'rgba(201,112,63,.26)'; c.lineWidth = 3; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(bx - 185 + i * 32, 800 + i * 26); c.quadraticCurveTo(bx - 60 + i * 42, 920 + i * 10, bx - 120 + i * 60, 1220); c.stroke(); }
      c.strokeStyle = 'rgba(201,112,63,.5)'; c.lineWidth = 6; c.beginPath(); c.moveTo(bx - 70, 690); c.lineTo(bx + 205, 990); c.stroke();
      // pencereden ışık kenarı (sağ üst): kel tepede ve sağ omuzda ince sıcak çizgi
      c.strokeStyle = 'rgba(232,146,84,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(bx + 8, by - 118); c.bezierCurveTo(bx + 66, by - 116, bx + 88, by - 64, bx + 88, by - 8); c.stroke();
      c.beginPath(); c.moveTo(bx + 150, 702); c.bezierCurveTo(bx + 196, 730, bx + 206, 770, bx + 204, 820); c.stroke();
    } });
    // inişte: sağ elde kâse eğik, iç yüzü görünür (boş)
    if (down > .02) S3.kase(ctx, fo[0] + 24, fo[1] - 36, 190, { view: .55, rot: -.55 * down, empty: true, a: clamp(down * 2) });
  });

  // ── P7 · orta · E25 'Örtüyü açtı ve son sözünü söyledi' · yatakta örtülü beden; Kriton başucunda; 'örtüyü' örtü yüzden iner ──
  KAYIT(KS(5), 'P7', 'orta', 'Yatak: örtü yüzden iner, Kriton başucunda', (ctx, st) => {
    const t = st.t, tO = W('E25', 'örtüyü'), tAc = W('E25', 'açtı'), tSo = W('E25', 'son');
    S3.cam(ctx, [1085, 600, 1.15], [1078, 592, 1.2], st);
    bg(ctx, t, { sun: .1, cool: 1 }); floor(ctx);
    S3.bed(ctx); S3.lamp(ctx, t, 1690, FL - 4, 1.3, .7); S3.pillow(ctx, 1013);
    const op = ramp(t, tO - .1, tAc + .5, E.io2);
    S3.lie(ctx, t, { cover: 1 - op, cold: .5, tint: 'rgba(16,22,34,.38)', p: { neck: .1, head: .08, blink: 0 } });
    stool(ctx, 700, FL, 120, 160);
    const lean = ramp(t, tSo - .3, tSo + .6, E.io2);
    fig(ctx, S3.seated(712, FL - 172, 6.4, 1, LK_KRI, { torso: .1 + .25 * lean, neck: .15 + .1 * lean, head: .15 + .08 * lean, handN: 'flat' }, { seed: 17, fd: 15 }), 'rgba(16,22,34,.4)');
  });

  // ── P8 · yakın · E25 'Kriton, Asklepios'a…' · son söz (filmin P077'i, dikey); 'unutma' baş yastığa döner ──
  KAYIT(W('E25', 'kriton') - .15, 'P8', 'yakın', 'Son söz (filmin P077\'i, dikey)', (ctx, st) => {
    const t = st.t, tO = W('E25', 'örtüyü'), tAc = W('E25', 'açtı'), tK = W('E25', 'kriton'), tUn = W('E25', 'unutma');
    S3.cam(ctx, [1075, 600, 2.15], [1060, 606, 2.3], st);
    bg(ctx, t, { sun: .1, cool: 1 }); floor(ctx); S3.bed(ctx); S3.pillow(ctx, 1013);
    const op = ramp(t, tO - .1, tAc + .5, E.io2), turn = ramp(t, tUn + .2, tUn + 1.3, E.io2);
    S3.lie(ctx, t, { cover: 1 - op, cold: 0, faceW: 1.3, tint: 'rgba(16,22,34,.36)',
      p: { neck: .1 - .12 * turn, head: .08 - .1 * turn, mouthOpen: talk(t, tK, Se('E25') - .1, .7), mouthFlat: false, blink: lerp(0, .55, turn) } });
    // (örtüyü indiren el çizilmez: yakın planda gövdeden kopuk el okunuyordu; örtü kendiliğinden göğse kayar)
  });

  // ── P9 · ayrıntı · kuyruk · tabure üstünde boş kâse, kandil titrer; ilk kareye (dolu kâse) döner ──
  KAYIT(KS(5) + (SZ.KESIT[5].t1 - SZ.KESIT[5].t0), 'P9', 'ayrıntı', 'Boş kâse (döngü: ilk karedeki kâseye)', (ctx, st) => {
    const t = st.t;
    S3.cam(ctx, [1180, 640, 1.9], [1180, 640, 2.0], st);
    nightGlaze(ctx, { x: 1250, y: 520, r: 1100, cool: 'rgba(44,60,88,.5)' });
    ctx.fillStyle = '#140B07'; ctx.fillRect(-600, 830, 3200, 1600); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-600, 830); ctx.lineTo(2600, 830); ctx.stroke();
    stool(ctx, 1180, 830, 230, 150);
    S3.kase(ctx, 1180, 650, 300, { view: .38 }); // halkasız iç (boş kâse dibindeki halka büyük boyda hedef okunuyordu); ilk karedeki kâseyle aynı
    S3.lamp(ctx, t, 1350, 826, 1.2, 1);
  });
})();
