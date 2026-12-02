// YOL seti, SAHİP-2: P032, P034, P036, P037, P041. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Vazo dili (açık zemin). Topal yürüyüş S2E.limp (ders.js; walk.js adım çözücüsü, değnek aksak bacakla basar, ayak ve değnek ucu yerde sabit).
// Zincir ve pranga yok. P041: iki yarı, sözcüğe bağlı palet değişimi plan içinde; iki levha saydamlıkla karışmaz (her yarı kendi kırpımında).
'use strict';
(() => {
  const W_ = (id, w, n = 0) => Wd(id, w, n);
  const P = () => window.S2E.POST;

  // vazo dilinde ev duvarı ve kapı (sağdan görünüş): x0..x1 duvar, kapı dx..dx+dw, open 0 kapalı .. 1 açık
  const houseDoor = (ctx, t, x0, x1, top, fl, dx, dw, open) => {
    ctx.fillStyle = SK.clay; ctx.fillRect(x0, top, x1 - x0, fl - top); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(x0, top, x1 - x0, fl - top);
    meander(ctx, x0, x1, top + 10, 30, 'rgba(14,9,7,.5)');
    ctx.fillStyle = SK.clayD; ctx.fillRect(x0 - 16, top - 16, x1 - x0 + 32, 18); ctx.strokeRect(x0 - 16, top - 16, x1 - x0 + 32, 18);
    const dh = fl - (top + 120);
    ctx.fillStyle = '#7A3A22'; ctx.fillRect(dx, fl - dh, dw, dh); // içerisi: koyu kil (siyah değil)
    const lw = dw * (1 - .86 * clamp(open));
    ctx.fillStyle = '#5E2C18'; ctx.fillRect(dx, fl - dh, lw, dh); ctx.strokeStyle = 'rgba(14,9,7,.7)'; ctx.lineWidth = 2;
    for (let k = 1; k < 4; k++) { const xx = dx + lw * k / 4; ctx.beginPath(); ctx.moveTo(xx, fl - dh + 6); ctx.lineTo(xx, fl - 6); ctx.stroke(); }
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(dx, fl - dh, dw, dh);
  };

  // ── P032 · orta · D05 · Vazoya dönüş: Epiktetos (genç yetişkin) bir kapıdan çıkar, değnekle ──
  // baştan topal adımla kapıdan çıkar (walk.js); D05@özgürlüğüne: kapı arkasında kapanır; @kaynaklar: durur, geriye bakar; D05@söylemiyor: omuz silker (boş el yana açılır, baş eğilir)
  plan('P032', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tO = W_('D05', 'özgürlüğüne'), tS = W_('D05', 'söylemiyor'), tK = W_('D05', 'kaynaklar'), FL = S2E.FL;
    S2E.cam(ctx, st, [900, 560, 1.12], [960, 556, 1.18]);
    epkGlaze(ctx, { x: 1200, y: 460, r: 1300 });
    epkFloor(ctx, FL);
    const shut = ramp(t, tO - .05, tO + .6, E.io2);
    houseDoor(ctx, t, -300, 700, 260, FL, 470, 150, 1 - shut);
    vaseTree(ctx, 1640, FL, 1.5, 32, t, { branches: 6, reach: 95, fill: SK.clay, ink: SK.ink });
    // yol: kapının önünden sağa; adım hızı yavaşlar, '…kaynaklar'dan önce durur
    const T0 = st.at, T1 = tK - .2, u = clamp((t - T0) / (T1 - T0)), x = 560 + 470 * (2 * u - u * u);
    const stand = ramp(t, T1 - .5, T1, E.io2);
    const shr = ramp(t, tS - .15, tS + .35, E.io2) * (1 - ramp(t, tS + 1.0, tS + 1.6, E.io2)), back = ramp(t, tK - .1, tK + .5, E.io2) * (1 - ramp(t, tS - .3, tS + .1, E.io2));
    const R = S2E.limp(ctx, x, 6.0, t, 1, { stand, lk: S2E.LK_WALK, seed: 12, p: { head: -.04 - .12 * shr - .06 * back, neck: -.02 + .12 * shr, handF: shr > .3 ? 'open' : 'flat', mouthFlat: true },
      ik: shr > 0 || back > 0 ? { hF: [x + (40 + 40 * shr) - 10 * back, S2E.FL - 46.5 * 6 + 10 - 30 * shr] } : {} });
  }, { post: P() });

  // ── P034 · ayrıntı · E01 · Bir tomar: ferman, mühür (Roma kartalı yok, yazısız). E01@mal: mühür basılır ──
  // baştan el ve mühür yüzüğü yukarıdan iner; @mal: balmumuna basar (kısa sarsıntı), @oldu: el kalkar, iz kalır (iki defne yaprağı, yuvarlak çerçeve; kartal yok)
  plan('P034', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tM = W_('E01', 'mal'), tOl = W_('E01', 'oldu');
    const jolt = settle(t, tM, 1, 3, 6);
    S2E.cam(ctx, st, [960, 560, 1.0], [960, 548, 1.06]); ctx.translate(0, jolt * 4);
    epkGlaze(ctx, { x: 960, y: 520, r: 1100 });
    ctx.fillStyle = '#B4835A'; ctx.fillRect(-300, 320, 2600, 900);
    S2E.scroll(ctx, 380, 360, 1160, 420, 1, { rows: 8, lw2: 3, lw: 4, cols: 1, paper: '#ECDDBA' });
    // balmumu ve mühür izi (koyu okra, kırmızı değil: kan okunmasın)
    const wx = 1180, wy = 700, pr = ramp(t, tM - .05, tM + .1, E.out3);
    ctx.fillStyle = '#9A6430'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.5; ctx.beginPath(); spline(ctx, [[-64, -10], [-40, -50], [10, -60], [56, -36], [66, 10], [40, 52], [-10, 60], [-56, 40]].map(q => [wx + q[0] * (1 + .12 * pr), wy + q[1] * (1 + .12 * pr)])); ctx.fill(); ctx.stroke();
    if (t > tM) { ctx.strokeStyle = '#6A4018'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(wx, wy, 36, 34, 0, 0, TAU); ctx.stroke();
      ctx.fillStyle = '#6A4018'; for (const sg of [-1, 1]) { ctx.save(); ctx.translate(wx + sg * 9, wy + 4); ctx.rotate(sg * .5); ctx.beginPath(); ctx.ellipse(0, -10, 6, 16, 0, 0, TAU); ctx.fill(); ctx.restore(); } }
    // el: yukarıdan iner (figür motoru, kol tek kontur), avuç aşağı; mühür yüzüğü işaret parmağında
    const dn = ramp(t, st.at, tM, E.io2), lift = ramp(t, tM + .45, tOl + .4, E.io2), hy = wy - 40 - lerp(300, 0, dn) - 260 * lift;
    const fH = { x: 2100, y: 158, s: 24, dir: -1, sty: STY_EPK, lk: { ...LK_EPA, rf: true, smooth: true, robeCol: '#7A3A22', himCol: '#5E2C18' }, seed: 15, idle: .1, noFarArm: true, still: true,
      p: { torso: 1.2, neck: 0, head: 0, handN: 'press', wrN: 0 }, ik: { fN: [3000, 400, 0], fF: [3000, 400, 0], hN: [wx + 30, hy - 60] } };
    figure(ctx, fH);
  }, { post: P() });

  // ── P036 · yakın · E03 · Epiktetos'un yüzü, kapı eşiğinde. E03@filozof: başını kaldırır, yürür (kadrajdan sağa çıkar) ──
  // ara: @suçu: göz kırpar, baş hafif yana
  plan('P036', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tF = W_('E03', 'filozof'), tSu = W_('E03', 'suçu'), tOl = W_('E03', 'olmak');
    S2E.cam(ctx, st, [960, 540, 1.0], [975, 545, 1.04]);
    epkGlaze(ctx, { x: 1300, y: 420, r: 1100 });
    // kapı eşiği: solda kil söve ve kanat (yarı açık), dışarısı açık
    ctx.fillStyle = SK.clayD; ctx.fillRect(220, -100, 170, 1300); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(220, -100, 170, 1300);
    ctx.fillStyle = '#5E2C18'; ctx.fillRect(80, -100, 140, 1300); ctx.strokeStyle = 'rgba(14,9,7,.6)'; for (let k = 1; k < 3; k++) { ctx.beginPath(); ctx.moveTo(80 + k * 46, -80); ctx.lineTo(80 + k * 46, 1180); ctx.stroke(); }
    epkFloor(ctx, 1010);
    const lift = ramp(t, tF - .2, tF + .5, E.io2), go = clamp((t - tF - .3) / 1.3);
    const step = go > 0 ? go * 360 : 0, bob = go > 0 ? Math.abs(Math.sin(go * PI * 2.4)) * 10 : 0;
    const tilt = ramp(t, tSu - .1, tSu + .4) * (1 - ramp(t, tF - .3, tF + .1));
    const s = 21, fx = 620 + step;
    const f = { x: fx, y: 1420 - bob, s, dir: 1, sty: STY_EPK, lk: S2E.LK_MID, seed: 6, idle: .35, faceW: 1.05, noFarArm: true, extra: shoulderCloak(S2E.LK_MID.himCol),
      p: { torso: .06, neck: .22 - .24 * lift, head: .26 - .3 * lift + .06 * tilt, handN: 'flat', mouthFlat: true, blink: tilt > .5 && tilt < .9 ? .8 : undefined } };
    f.ik = { hN: [fx + 160, 1500] };
    shadedFigure(ctx, f, { light: { x: 1500, y: 300, r: 900, c: 'rgba(255,220,170,A)', a: .1 } });
  }, { post: P() });

  // ── P037 · geniş · E04 · Deniz ve küçük gemi; sonra Nikopolis kıyısı, topal adam değnekle iner ──
  // E04@denizi: gemi ilerler; E04@Nikopolis: kamera kıyıya kayar, gemi yanaşır, adam iskeleden kıyıya topal adımla iner (ayak ve değnek ucu iskelede sabit)
  plan('P037', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tD = W_('E04', 'denizi'), tN = W_('E04', 'nikopolise'), tY = W_('E04', 'yunanistanın');
    const pan = ramp(t, tY - .2, tN + .5, E.io2);
    S2E.camK(ctx, S2E.mixC([820, 540, 1.0], [1380, 540, 1.08], pan));
    epkGlaze(ctx, { x: 1100, y: 380, r: 1500 });
    // uzak dağlar (Epir kıyısı), açık kil
    ctx.fillStyle = 'rgba(162,78,43,.25)'; ctx.beginPath(); spline(ctx, [[-400, 700], [300, 560], [800, 620], [1300, 520], [1900, 590], [2600, 540], [2600, 760], [-400, 760]], true, .6); ctx.fill();
    const shX = 1560, shY = 760;
    const sx = lerp(360, 1230, ramp(t, st.at - 2, tN, E.io2) * .35 + ramp(t, tD - .3, tN + .2, E.io2) * .65);
    sea(ctx, -600, shX + 200, 790, 5, 46, t, '#A24E2B', '#8E4826');
    // kıyı (sağda): toprak, Nikopolis'in alçak yapıları ve zeytin
    ctx.fillStyle = SK.floor; ctx.beginPath(); ctx.moveTo(shX - 60, 1400); ctx.lineTo(shX - 60, shY + 40); ctx.quadraticCurveTo(shX - 20, shY, shX + 60, shY); ctx.lineTo(2800, shY); ctx.lineTo(2800, 1400); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.dil; ctx.lineWidth = 4; ctx.stroke();
    const r = rng(37); for (let i = 0; i < 7; i++) { const bx = 1780 + i * 120 + r() * 30, bw = 80 + r() * 40, bh = 60 + r() * 80; ctx.fillStyle = i % 2 ? SK.clayL : SK.clay; ctx.fillRect(bx, shY - bh, bw, bh); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(bx, shY - bh, bw, bh); ctx.fillStyle = SK.clayD; ctx.fillRect(bx - 6, shY - bh - 10, bw + 12, 12); }
    vaseTree(ctx, 2000, shY, 1.1, 41, t, { branches: 5, reach: 70, fill: SK.clay, ink: SK.ink });
    // gemi
    ship(ctx, sx, 790, 1.5, t, SK.ink, SK.clay, '#EFDDBE');
    // dalgaların önü (geminin alt kısmı suda)
    ctx.save(); ctx.beginPath(); ctx.rect(-600, 0, shX - 40 + 600, 2000); ctx.clip(); waveBand(ctx, -600, shX + 100, 812, 50, t * .3 + .5, '#8E4826'); ctx.restore();
    // iskele: geminin güvertesinden kıyıya eğik tahta ('Nikopolis'te uzanır)
    const deck = 790 - 24 * 1.5 - 8, plank = ramp(t, tN - .4, tN + .1, E.io2), px0 = sx + 110, px1 = shX + 30;
    if (plank > 0) { ctx.strokeStyle = SK.ink; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(px0, deck); ctx.lineTo(lerp(px0, px1, plank), lerp(deck, shY, plank)); ctx.stroke(); ctx.strokeStyle = SK.clayL; ctx.lineWidth = 6; ctx.stroke(); }
    // topal adam: güvertede durur; iskele uzanınca iner ve kıyıda yürür (walk.js adımı, değnek)
    const gy = x => x < px0 ? deck : x < px1 ? lerp(deck, shY, (x - px0) / (px1 - px0)) : shY;
    const go = clamp((t - tN + .05) / (st.end - tN + .05)), mx = (go > 0 ? lerp(sx + 60, px1 + 60, go) : sx + 60);
    if (go <= 0) { const f = S2E.stand({ x: sx + 60, s: 3.2, dir: 1, lk: S2E.LK_MID, fl: deck + Math.sin(t * 1.6) * 2.5 * 1.5, seed: 12, feet: [3, -3] }); figure(ctx, f); S2E.cane(ctx, [sx + 60 + 13 * 3.2, deck + Math.sin(t * 1.6) * 3.7], [sx + 60 + 9 * 3.2, f.y - 6], 5); }
    else S2E.limp(ctx, mx, 3.2, t, 1, { ground: groundOf(gy), lk: S2E.LK_WALK, seed: 12, stride: 24 });
  }, { post: P(), mb: 4 });

  // ── P041 · geniş · E08 · İki yarım: solda fresk koridoru (Epaphroditos uzaklaşır), sağda vazo ders odası ──
  // E08@saraydan: sol yarı söner (kandiller söner, gri örtü); E08@sürgünden: sağ yarı aydınlanır; @odasına: sağda bir genç içeri girer. Arada sert kenar; saydam karışım yok.
  plan('P041', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tSa = W_('E08', 'saraydan'), tSu = W_('E08', 'sürgünden'), tOd = W_('E08', 'odasına'), tKo = W_('E08', 'köle');
    const T = ctx.getTransform();
    const offL = ramp(t, tSa - .1, tSa + .9, E.io2), onR = ramp(t, tSu - .1, tSu + .8, E.io2);
    // sol yarı: fresk koridoru
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, 956, H); ctx.clip();
    camAt(ctx, lerp(980, 940, st.p), 560, 1.0, 478, 540);
    const fl = S2E.corridor(ctx, t, { key: 'S2KOR3', phase: -140 });
    const wx = 1100 - (t - st.at) * 70;
    S2E.frWalk(ctx, wx, 3.6, t, -1, { gy: fl - 2, lk: LK_EPA, ring: true, lean: .05, p: { head: .1 } });
    S2E.columns(ctx, [700, 1260]);
    if (offL < 1) { ctx.save(); ctx.globalAlpha = 1 - offL; lampStand(ctx, 1380, fl + 10, 300, t, 1); ctx.restore(); }
    ctx.restore();
    if (offL > 0) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(62,56,54,${(.55 * offL).toFixed(3)})`; ctx.fillRect(0, 0, 956 * RS, CH); ctx.restore(); }
    // sağ yarı: vazo ders odası
    ctx.setTransform(T); ctx.save(); ctx.beginPath(); ctx.rect(964, 0, 956, H); ctx.clip();
    camAt(ctx, lerp(760, 790, st.p), 560, .92, 1442, 540);
    S2E.room(ctx, t, { win: 1080, lamp: [640, S2E.FL - 6, 1.6] });
    S2E.oldSeat(ctx, t, { x: 380, s: 6.6, talk: S2E.talk(t, t > tOd), g: .4 * ramp(t, tOd, tOd + .6) });
    stool(ctx, 980, S2E.FL, 120, 23 * 6 - 10);
    S2E.student(ctx, { x: 970, s: 6.0, i: 1, sh: 25, feet: [20, 15], tor: .05, hd: .02 * Math.sin(t) });
    const go = ramp(t, tOd - .3, tOd + 1.6, E.lin), stn = ramp(t, tOd + 1.3, tOd + 1.9, E.io2);
    if (t > tOd - .3) walkScene(ctx, null, lerp(1500, 1260, E.out2(go)), 5.6, t, -1, { noCam: true, ground: groundOf(() => S2E.FL), sty: STY_EPK, lk: S2E.lkG(3), stand: stn, lean: .04, p: { mouthFlat: true } });
    ctx.restore();
    if (onR < 1) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(96,70,54,${(.5 * (1 - onR)).toFixed(3)})`; ctx.fillRect(964 * RS, 0, 956 * RS, CH); ctx.restore(); }
    // ayraç: koyu kil şerit
    ctx.save(); ctx.setTransform(RS, 0, 0, RS, 0, 0); ctx.fillStyle = SK.dil; ctx.fillRect(956, 0, 8, H); ctx.restore();
  }, { post: P() });
})();
