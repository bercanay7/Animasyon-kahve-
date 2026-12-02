// SON seti, SAHİP-3: P098, P099, P100. Bu dosyayı yalnız bu sahip değiştirir.
// Beyaz zemin. Bitiş ekranı (son 20 sn = P100'ün içi, 734,8 sn'den sonra): orta-sağ ve üst YouTube öğelerine boş.
// Önerilen öğe yerleri (1920 ölçeğinde, P099'da 'ekranda'da açılan soluk çerçeveler; yayin.md'deki bitiş ekranı tarifi bunlardan yazılabilir):
//   A (sonraki bölüm, büyük video): x 1010–1770, y 170–597 · B (komşu video / oynatma listesi): x 1010–1410, y 630–855. Sol alt: kâse ve rulo.
'use strict';
(() => {
  const POSTW = { white: 1 }, FLW = 880, INK2 = '#5A3E2A';
  const ZONES = [[1010, 170, 760, 427], [1010, 630, 400, 225]];
  // bölge çerçeveleri ekran koordinatında (kameradan bağımsız: P099 → P100 kesmesinde yerinde kalır); a: açılma 0..1
  function zones(ctx, a) {
    if (a <= 0) return;
    ctx.save(); baseT(ctx);
    for (const [x, y, w, h] of ZONES) { const cx = x + w / 2, cy = y + h / 2, k = E.out3(a), ww = w * k, hh = h * k;
      ctx.fillStyle = `rgba(255,250,238,${.35 * a})`; ctx.fillRect(cx - ww / 2, cy - hh / 2, ww, hh);
      ctx.strokeStyle = `rgba(122,90,64,${.45 * a})`; ctx.lineWidth = 2; ctx.strokeRect(cx - ww / 2, cy - hh / 2, ww, hh);
      ctx.strokeStyle = `rgba(122,90,64,${.22 * a})`; ctx.lineWidth = 1; ctx.strokeRect(cx - ww / 2 + 8, cy - hh / 2 + 8, ww - 16, hh - 16); }
    ctx.restore();
  }
  // kâse (boş, beyaz zeminde tek sıcak nesne) ve sarılı rulo
  function cupScroll(ctx, x, y, k, t) {
    S3.kase(ctx, x, y, 170 * k, { view: .42, empty: true });
    ctx.save(); ctx.translate(x + 190 * k, y + 16 * k); ctx.rotate(-.08); ctx.scale(k, k);
    ctx.fillStyle = '#E8D7B4'; ctx.beginPath(); ctx.roundRect(-110, -22, 220, 44, 22); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(110, 0, 10, 22, 0, 0, TAU); ctx.fillStyle = '#C9A877'; ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.4)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(110, 0, 5, 12, 0, 0, TAU); ctx.stroke();
    ctx.strokeStyle = '#8A6A48'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-20, -22); ctx.lineTo(-24, 22); ctx.stroke();
    ctx.restore();
  }

  // P098 · orta · F17 · Beyaz zemin: yaşlı, değnekli filozof (Epiktetos) küçük bir el kitabını (iki kanatlı tablet) kapatır; arkada boş kâse
  //   'Epiktetos' başını kaldırır; 'el kitabı' tableti okur gibi kaldırır; 'biter' gözünü kaldırır; 'Kriton' kâse belirir; 'öldürebilirler' tablet iner; 'veremezler' tablet kapanır
  plan('P098', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('F17', w, n), tEp = W('epiktetos'), tEl = W('el'), tBi = W('biter'), tKr = W('kriton'), tOl = W('öldürebilirler'), tVe = W('veremezler');
    S3.cam(ctx, [930, 560, 1.22], [945, 556, 1.32], st);
    whiteGround(ctx, { x: 900, y: 420 });
    ctx.fillStyle = 'rgba(205,180,140,.28)'; ctx.fillRect(-500, FLW, 3000, 500); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-500, FLW); ctx.lineTo(2500, FLW); ctx.stroke();
    // arkada alçak sekü (taş sıra) ve üstünde boş kâse ('Kriton'da belirir; beyaz zeminde tek sıcak renk)
    ctx.fillStyle = '#DCCBA8'; ctx.fillRect(1180, FLW - 150, 340, 150); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.strokeRect(1180, FLW - 150, 340, 150);
    const cupA = ramp(t, tKr - .1, tKr + .9, E.io2);
    if (cupA > 0) { ctx.save(); ctx.globalAlpha *= cupA; S3.kase(ctx, 1350, FLW - 172, 150, { view: .42, empty: true }); ctx.restore(); }
    // Epiktetos: yaşlı, uzun sakallı; uzak elde değnek (topal: bir ayak geride, diz hafif bükük); yakın elde tablet
    const s = 6.4, x = 820, lift = ramp(t, tEl - .2, tEl + .6, E.io2) * (1 - ramp(t, tOl - .1, tOl + .7, E.io2)), up = ramp(t, tEp - .1, tEp + .5, E.io2), look = ramp(t, tBi - .1, tBi + .5, E.io2) * (1 - ramp(t, tOl, tOl + .6));
    const lk = { rf: true, beard: 'long', old: true, hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#B8B0A0', himCol: '#B98C70', noHemBand: true };
    const f = S3.standing(x, s, 1, lk, { torso: .1 - .04 * lift, neck: .2 - .12 * up + .12 * lift * (1 - look), head: .14 - .1 * up + .1 * lift * (1 - look) - .1 * look, handN: 'flat', handF: 'fist', mouthFlat: true },
      { sty: STY_LEK, fl: FLW, seed: 66, noFarArm: false, ik: { fN: [x + 7 * s, FLW - 3, 0], fF: [x - 9 * s, FLW - 3, 0], hF: [x + 20 * s, FLW - 250], hN: [x + lerp(13, 17, lift) * s, FLW - lerp(250, 335, lift)] } });
    let J0, M0; f.onJoints = (j, m) => { J0 = j; M0 = m; };
    { const { J, M } = joints(ctx, f), hf = jointPt(ctx, M, J.AF.wr); ctx.strokeStyle = '#8A6A48'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hf[0] + 4, hf[1] - 60); ctx.lineTo(hf[0] + 14, FLW); ctx.stroke(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2; ctx.stroke(); }
    figure(ctx, f);
    // tablet (iki kanat, menteşe solda): açıkken yan yana, 'veremezler'de kapanır; yazı yüzü izleyiciye dönük değil (okunur yazı yok)
    const wr = jointPt(ctx, M0, J0.AN.wr), cl = ramp(t, tVe - .1, tVe + .6, E.io2);
    ctx.save(); ctx.translate(wr[0] + 12, wr[1] - 30); ctx.rotate(-.25 + .15 * lift);
    const lw = 84, lh = 110;
    ctx.fillStyle = '#C9A877'; ctx.fillRect(-4, -lh / 2, lw, lh); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.strokeRect(-4, -lh / 2, lw, lh);
    const k = Math.cos(cl * PI * .5); // ikinci kanat menteşe etrafında katlanır
    ctx.fillStyle = '#D9BC8A'; ctx.fillRect(-4 - lw * k, -lh / 2, lw * k, lh); ctx.strokeRect(-4 - lw * k, -lh / 2, lw * k, lh);
    if (k > .2) { ctx.fillStyle = 'rgba(90,62,42,.35)'; ctx.fillRect(-4 - lw * k + 8, -lh / 2 + 8, lw * k - 16, lh - 16); }
    ctx.restore();
  }, { mb: 4, post: POSTW });

  // P099 · geniş · F18 · Bitiş ekranı: beyaz zemin, sağ üstte boş alanlar ('ekranda' açılır); sol altta küçük kâse ve rulo
  plan('P099', (ctx, st) => {
    const t = st.t, tE = Wd('F18', 'ekranda'), tEp = Wd('F18', 'epiktetosun');
    S3.cam(ctx, [960, 540, 1.0], [960, 540, 1.02], st);
    whiteGround(ctx, { x: 700, y: 520 });
    ctx.fillStyle = 'rgba(205,180,140,.22)'; ctx.fillRect(-300, 900, 2600, 400);
    ctx.save(); ctx.translate(0, 980); meander(ctx, -200, 2200, 0, 34, SK.sepiaL, '#EADCC0'); ctx.restore();
    // sol alt: kâse ve rulo (hafif nefes: rulo kenarı kıpırdar)
    cupScroll(ctx, 330 + 6 * Math.sin(t * .6), 760, 1.15, t);
    // 'Epiktetos'un' ile kâsenin yanında küçük tablet belirir (sonraki bölüm)
    const sa = ramp(t, tEp - .1, tEp + .6, E.io2); ctx.save(); ctx.globalAlpha *= sa; ctx.translate(760, 800); ctx.rotate(-.12); ctx.fillStyle = '#C9A877'; ctx.fillRect(-46, -30, 92, 60); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.strokeRect(-46, -30, 92, 60); ctx.beginPath(); ctx.moveTo(0, -30); ctx.lineTo(0, 30); ctx.stroke(); ctx.restore();
    zones(ctx, ramp(t, tE - .1, tE + .8, E.io2));
  }, { mb: 4, post: POSTW });

  // P100 · ayrıntı · F19 · Boş rulo; kalem havada (izleyiciye soru); 'taşıyacak' kalem ruloya yaklaşır, değmez
  //   Bitiş ekranı bu planın içinde (son 20 sn): çerçeveler P099'daki yerinde; rulo ve el yalnız sol yarıda ve alt bant üstünde.
  //   Sessizlikteki ara eylemler cümlenin sonuna bağlı: Se(F19)+2 rulonun ucu kıvrılır, +6 kalem yine yaklaşır (değmez), +11 ışık ısınır, +16 kalem geri çekilir.
  plan('P100', (ctx, st) => {
    const t = st.t, tSe = Wd('F19', 'senden'), tKa = Wd('F19', 'kalacak'), tTa = Wd('F19', 'taşıyacak'), e = Se('F19');
    S3.cam(ctx, [960, 540, 1.0], [950, 545, 1.04], st);
    whiteGround(ctx, { x: 520, y: 600, r: 1000 });
    const warm = ramp(t, e + 11, e + 15, E.io2);
    if (warm > 0) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(255,${Math.round(255 - 18 * warm)},${Math.round(255 - 40 * warm)},1)`; ctx.fillRect(-1000, -1000, 4000, 4000); ctx.restore(); }
    // boş rulo (önden, yatay): sol yarıda
    const x0 = 110, x1 = 880, y0 = 380, y1 = 800, curl = 6 * ramp(t, e + 2, e + 4, E.io2) + 2 * Math.sin(t * .8);
    ctx.fillStyle = '#F2E6CC'; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y0 - curl * .4); ctx.lineTo(x1, y1 + curl * .2); ctx.lineTo(x0, y1); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.sepiaL; ctx.lineWidth = 1.6; ctx.stroke();
    for (const [x, r] of [[x0, 18], [x1, 18 + curl * .6]]) { ctx.fillStyle = '#D9C49A'; ctx.beginPath(); ctx.roundRect(x - r, y0 - 14, 2 * r, y1 - y0 + 28, r); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2; ctx.stroke(); }
    // kalem: soldan alttan gelen el; 'senden'de girer, 'taşıyacak'ta yaklaşır (değmez), sonra yine yaklaşır ve geri çekilir; titrer
    const enter = ramp(t, tSe - .4, tKa, E.out3), near = ramp(t, tTa - .2, tTa + .9, E.io2) * (1 - ramp(t, e + 3, e + 5, E.io2)) + .8 * ramp(t, e + 6, e + 8, E.io2) * (1 - ramp(t, e + 16, e + 19, E.io2));
    const tip = [520 + 4 * Math.sin(t * 1.3), lerp(lerp(760, 520, enter), 572, near) + 1.5 * Math.sin(t * 7)];
    // gölge rulonun üstünde: kalem yaklaştıkça uca yaklaşır (değmez: aradaki boşluk hep görünür)
    ctx.fillStyle = `rgba(74,48,32,${.1 + .12 * near})`; ctx.beginPath(); ctx.ellipse(tip[0] - 40 + 50 * (1 - near), 596, 44, 6, 0, 0, TAU); ctx.fill();
    const back = [tip[0] - 150, tip[1] + 190];
    S3.arm(ctx, [back[0] - 230, back[1] + 150], [back[0] - 10, back[1] + 12], 9.5, { bend: 1, hand: 'fist', flip: 1, wr: -.2, fill: STY_LEK.fill, ink: INK2, lw: 2.2, sleeve: { col: '#B8B0A0', to: .5 } });
    ctx.strokeStyle = SK.sepia; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...back); ctx.lineTo(...tip); ctx.stroke();
    zones(ctx, 1);
  }, { mb: 4, post: POSTW });
})();
