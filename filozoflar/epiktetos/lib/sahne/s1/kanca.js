// KANCA seti, SAHİP-1: P001, P002, P003, P004, P006. Bu dosyayı yalnız bu sahip değiştirir.
// Kelsos'un anlatısı (vazo, kapı D'nin onaylı görünümü): açık pişmiş toprak zemin; oturan genç köle; soldaki kapı gölgesinden giren efendinin iki kolu,
// altın halka efendinin ön kolunda (kölenin bileğine değmez: pranga okunmasın). Efendinin yüzü ve gövdesi hiç görünmez.
// Kırılma yalnız gölge plakası, kesme ve sarsıntıyla; kırık, kan, yara yok. Kollar gövdeye yakın (çarmıh yok).
'use strict';
(() => {
  const S1 = window.S1EPK;
  // kDraw'un (epk.js) yerel kopyası, kancalarla: reach (kolların karanlıktan girişi 0..1), neck/head (kölenin bakışı), squeeze (kavrama sarsıntısı), ringGlow
  function kScene(ctx, t, P, o = {}) {
    const fS = kSlave(t, P, o);
    fS.preArm = seatPatch('#7A3A22');
    if (o.neck || o.head) fS.p = { ...fS.p, neck: fS.p.neck + (o.neck || 0), head: fS.p.head + (o.head || 0) };
    const { J, M } = joints(ctx, fS);
    const ank = jointPt(ctx, M, J.LN.ank), knee = jointPt(ctx, M, J.LN.knee), shin = lerp2(knee, ank, .5);
    const sA = 13.5, off = 1 - (o.reach ?? 1), dx = 320 * off, dy = 40 * off + (o.squeeze || 0);
    const sh = [[ank[0] - 300 - dx, ank[1] - 230], [ank[0] - 250 - dx, ank[1] - 290]];
    stool(ctx, fS.x + 20, KD.fl, 150, 27 * KD.s - 10, o.shadow ? 'rgba(58,34,22,.88)' : SK.clay, o.shadow ? 'rgba(58,34,22,.88)' : SK.clayD);
    shadedFigure(ctx, fS, { tint: o.shadow ? 'rgba(58,34,22,1)' : null, light: o.lightS, a: o.shadow ? .88 : 1 });
    const tE = o.shadow ? null : 'rgba(70,40,26,.30)';
    const a = grabArm(ctx, sh[1], [shin[0] - 6 - dx, shin[1] - 14 + dy], sA, { wr: -.5, tint: tE, shadow: o.shadow, bend: 1 });
    let ring = null;
    if (!o.shadow) { bracelet(ctx, a.el, a.wr, sA); ring = lerp2(a.el, a.wr, .62);
      if (o.ringGlow > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, ring[0], ring[1], 90, `rgba(255,196,90,${(.5 * o.ringGlow).toFixed(3)})`); ctx.restore(); } }
    grabArm(ctx, sh[0], [ank[0] + 14 - dx, ank[1] - 6 + dy], sA, { wr: -.4, tint: tE, shadow: o.shadow, bend: 1 });
    if (!o.shadow) darkness(ctx, Math.max(sh[0][0], sh[1][0]) + dx * .6, 0, 0);
    return { fS, J, M, ank, knee, shin, sh, ring, a };
  }
  // eklemler ve halka konumu, çizmeden (kamera hedefi için); ctx dünya dönüşümünde olmalı
  function kRig(ctx, t, P) {
    const fS = kSlave(t, P, {}), { J, M } = joints(ctx, fS);
    const ank = jointPt(ctx, M, J.LN.ank), knee = jointPt(ctx, M, J.LN.knee), shin = lerp2(knee, ank, .5), sA = 13.5;
    const sh = [[ank[0] - 300, ank[1] - 230], [ank[0] - 250, ank[1] - 290]], wr = [shin[0] - 6, shin[1] - 14];
    const r = ik2(sh[1], wr, BL.up * sA, BL.fo * sA, 1);
    return { sh, ring: lerp2(r.j, r.e, .62) };
  }
  const room = (ctx, t, o = {}) => { epkGlaze(ctx, { x: o.gx ?? 1300, y: o.gy ?? 420, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, KD.fl); if (o.lamp !== false) clayLamp(ctx, 1760, KD.fl - 8, 2.2, t, { flick: o.flick || 0 }); };

  // P001 · yakın · A01-0.5 · İlk kare: oturan kölenin baldırı ve karanlıktan giren efendinin iki eli, bilekte altın halka (ilk kare: eller ve bacak)
  //   (ilk kare) kollar karanlıktan kayarak girer · A01@tutmuş: eller inciği kavrar (kısa sıkma sarsıntısı)
  //   A01@büküyor: bacak yavaşça bükülmeye başlar ('yavaş'tan beri); kamera geri çekilir
  plan('P001', (ctx, st) => {
    const t = st.t, tT = PE('P001', 0), tB = PE('P001', 1), P = kPose(t);
    const reach = lerp(.6, 1, ramp(t, st.at, tT + .05, E.io2)), sq = settle(t, tT + .05, 7, 3, 6);
    const back = ramp(t, tB - .3, tB + 1.7, E.io2);
    S1.cam(ctx, lerp(lerp(700, 735, E.sine(clamp((t - st.at) / (tB - st.at)))), 880, back), lerp(770, 540, back), lerp(1.95, 1.07, back));
    room(ctx, t);
    kScene(ctx, t, P, { reach, squeeze: sq, ringGlow: .25 * ramp(t, tT, tT + .4) * (1 - ramp(t, tT + .6, tT + 1.6)) });
    S1.post(ctx);
  }, S1.O());

  // P002 · orta · A02 · Kölenin baş ve omzu (kapak A'nın yakın planına doğru): sakin yüz
  //   A02@gülümsüyor: dudak ucunda kapalı ağızlı tek kavis (kPose) · A02@kıracaksın: baş hafif kalkar, bakış efendiye (sol yukarı); dudak hafif aralanır
  plan('P002', (ctx, st) => {
    const t = st.t, tK = PE('P002', 1), tKe = Wd('A02', 'kıracaksın', 0, true), up = ramp(t, tK - .25, tK + .45, E.io2);
    const P = { ...kPose(t), sp: t > tK - .05 && t < tKe + .05 ? .28 * Math.abs(Math.sin((t - tK) * 9)) : 0 }; // epk.js kTimes'taki kirE çapası bulunamıyor (motor isteği)
    const fS = kSlave(t, P, { faceW: 1.1 });
    const { J, M } = joints(ctx, fS), hp = headPt(ctx, J, M, [2, -6]);
    S1.cam(ctx, hp[0] - 60 + 30 * E.sine(st.p), hp[1] + 190 - 10 * up, lerp(1.55, 1.66, E.sine(st.p)));
    room(ctx, t, { gx: hp[0] - 300, gy: hp[1] + 200 });
    kScene(ctx, t, P, { neck: -.08 * up, head: -.12 * up, faceW: 1.1, lightS: { x: hp[0] - 120, y: hp[1] + 60, r: 300, c: 'rgba(255,190,120,A)', a: .12 } });
    S1.post(ctx);
  }, S1.O());

  // P003 · geniş · A03 · Oda geniş: oturan köle, karanlıktan uzanan kollar, yerde kandil
  //   A03@kırılıyor: kesme → duvardaki gölge plakası: dizin gölgesi geriye gider, kamera sarsılır (kırık görünmez)
  //   A03@Köle: kesme → yine geniş oda · A03@söylemiştim: aynı sakin yüz, kamera durur · (ara) A03@kıracaksın: kollar karanlığa geri çekilir
  plan('P003', (ctx, st) => {
    const t = st.t, T = kTimes(), tS = PE('P003', 1), P = kPose(t);
    if (t >= T.kr && t < T.kole - .05) { // gölge plakası (sceneD çekim 2)
      const jolt = settle(t, T.kr + .08, 1, 3.2, 4.5);
      S1.cam(ctx, 880 + jolt * 14, 700 + jolt * 22, 1.5);
      epkGlaze(ctx, { x: 1350, y: 620, r: 1100 });
      ctx.fillStyle = 'rgba(201,112,63,.16)'; ctx.fillRect(-400, 140, 2800, 4); ctx.fillRect(-400, 176, 2800, 2);
      const P2 = { ...P, kn: P.kn - .2 * ramp(t, T.kr, T.kr + .18, E.out3), sp: 0 };
      ctx.save(); ctx.translate(980, 760); ctx.transform(1.12, 0, -.18, 1.12, 0, 0); ctx.translate(-980, -760);
      kScene(ctx, t, P2, { shadow: true, still: true });
      ctx.restore();
      S1.post(ctx);
      return;
    }
    const after = t >= T.kole, u = after ? ramp(t, T.kole, tS + .2, E.out2) : clamp((t - st.at) / (T.kr - st.at));
    S1.cam(ctx, after ? lerp(1000, 980, u) : 960, after ? lerp(560, 540, u) : 545, after ? lerp(.9, .93, u) : lerp(.92, .935, u));
    room(ctx, t, { flick: after ? 0 : 0 });
    const talk = t > T.soy - .05 && t < T.sonE ? .22 * Math.abs(Math.sin((t - T.soy) * 8.5)) : 0;
    const Pk = after ? { ...P, sp: talk, sm: .6 } : P;
    const back = ramp(t, T.son, T.son + 1.8, E.io2);
    kScene(ctx, t, Pk, { reach: 1 - .55 * back });
    S1.post(ctx);
  }, S1.O());

  // ---------- P004: vazolar ----------
  // sahnenin kopyası (kapak pozu, kıpırtısız) bir kez önbelleğe çizilir; vazonun silindirine şerit şerit sarılır
  let FRZ = null;
  const CROP = [380, 60, 1320, 840]; // önbellek tuvalinde (mantıksal) kesit
  function frieze() {
    if (FRZ) return FRZ;
    const c = makeCanvas(CW, CH), x = c.getContext('2d');
    baseView(x); camAt(x, 960, 560, .8);
    epkGlaze(x, { x: 1300, y: 420, r: 1300 }); epkFloor(x, KD.fl);
    clayLamp(x, 1760, KD.fl - 8, 2.2, 0);
    const P = kPose(0, true);
    const keep = window.FIG_T; window.FIG_T = 0; kScene(x, 0, P, { still: true }); window.FIG_T = keep;
    return (FRZ = c);
  }
  // vazo gövdesi (yerel: alt orta 0,0; yükseklik 1)
  const VB = [[.15, 0], [.15, -.025], [.11, -.06], [.2, -.13], [.33, -.25], [.405, -.4], [.42, -.52], [.39, -.65], [.3, -.76], [.15, -.84], [.115, -.88], [.115, -.95], [.185, -.985], [.18, -1]];
  function vasePath(c, cx, by, h) {
    const R = VB.map(([x, y]) => [cx + x * h, by + y * h]), L = VB.slice().reverse().map(([x, y]) => [cx - x * h, by + y * h]);
    c.beginPath(); spline(c, R.concat(L), true, .55);
  }
  // vazo: rot (radyan) sahnenin dönüşü, rv (0..1) panonun boyanması (soldan sağa), gloss
  function vase(ctx, t, cx, by, h, rot, rv = 1, o = {}) {
    const P0 = by - .74 * h, P1 = by - .3 * h, R = .41 * h;
    ctx.save();
    vasePath(ctx, cx, by, h); ctx.fillStyle = SK.clay; ctx.fill();
    ctx.save(); vasePath(ctx, cx, by, h); ctx.clip();
    // sır bantları (koyu) panonun üstünde ve altında; pano krem
    ctx.fillStyle = SK.glaze; ctx.fillRect(cx - h, P0 - .08 * h, 2 * h, .08 * h); ctx.fillRect(cx - h, P1, 2 * h, .09 * h);
    meander(ctx, cx - h, cx + h, P0 - .065 * h, .05 * h, SK.clay);
    ctx.fillStyle = SK.groundL; ctx.fillRect(cx - h, P0, 2 * h, P1 - P0);
    if (rv > 0) {
      const tex = frieze(), N = 64, per = 2600, sc = (P1 - P0) / CROP[3];
      ctx.save(); ctx.beginPath(); ctx.rect(cx - R, P0, 2 * R * rv, P1 - P0); ctx.clip();
      for (let i = 0; i < N; i++) {
        const u0 = -1 + 2 * i / N, u1 = -1 + 2 * (i + 1) / N, a0 = Math.asin(u0), a1 = Math.asin(u1);
        const tx0 = (((a0 + rot) / TAU * per * 2) % per + per) % per, tw = (a1 - a0) / TAU * per * 2;
        if (tx0 + tw > CROP[2]) continue;
        ctx.drawImage(tex, (CROP[0] + tx0) * RS, CROP[1] * RS, Math.max(1, tw * RS), CROP[3] * RS, cx + u0 * R - .5, P0, (u1 - u0) * R + 1, P1 - P0);
      }
      ctx.restore();
    }
    // silindir gölgesi
    const g = ctx.createLinearGradient(cx - R * 1.1, 0, cx + R * 1.1, 0);
    g.addColorStop(0, 'rgba(60,30,16,.5)'); g.addColorStop(.3, 'rgba(60,30,16,0)'); g.addColorStop(.62, 'rgba(255,240,220,.08)'); g.addColorStop(1, 'rgba(60,30,16,.55)');
    ctx.fillStyle = g; ctx.fillRect(cx - h, by - h, 2 * h, h);
    ctx.restore();
    // kulplar (boyundan omza halka) ve dış kontur
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    vasePath(ctx, cx, by, h); ctx.stroke();
    for (const sg of [-1, 1]) { ctx.lineWidth = .028 * h; ctx.strokeStyle = SK.clayD; ctx.beginPath(); ctx.moveTo(cx + sg * .12 * h, by - .9 * h); ctx.bezierCurveTo(cx + sg * .34 * h, by - .95 * h, cx + sg * .4 * h, by - .84 * h, cx + sg * .29 * h, by - .76 * h); ctx.stroke(); }
    ctx.restore();
    return { P0, P1, R };
  }
  // kırık parça: pano içinde düzensiz, dişli (mezar taşı/kalkan okunmasın: yuvarlak tepe ve simetri yok)
  const SHARD = [[-.28, -.69], [-.17, -.71], [-.11, -.685], [.02, -.72], [.09, -.7], [.16, -.665], [.21, -.6], [.195, -.55], [.235, -.47], [.2, -.39], [.13, -.355], [.07, -.37], [-.03, -.34], [-.12, -.365], [-.2, -.4], [-.235, -.47], [-.27, -.53], [-.255, -.6]];
  // P004 · ayrıntı · A04 · Sahne bir vazo yüzeyi gibi dönmeye başlar; aynı sahne farklı vazolarda (herkes anlatıyor)
  //   A04@herkes: kamera geri çekilir, yan yana üç vazoda aynı sahne boyanır · A04@ama: ortadaki vazo durur ve ostrakon gibi çatlar
  //   (ara) A04@kendisi: kamera çatlağa yaklaşır · A04@anlatmıyor: kırık parça düşer, arkada boş krem zemin
  plan('P004', (ctx, st) => {
    const t = st.t, tH = PE('P004', 0), tA = PE('P004', 1), tN = PE('P004', 2), tK = Wd('A04', 'kendisi');
    const sp = .15, rotAt = x => x < tA ? (x - st.at) * sp : (tA - st.at) * sp + sp * (1 - Math.exp(-(x - tA) * 3)) / 3;
    const rot = rotAt(t) + .5;
    const out = ramp(t, tH - .1, tH + 1.2, E.io2), inK = ramp(t, tK - .2, tK + 2.2, E.io2);
    const cx = 960, by = 1000, h = 900;
    S1.cam(ctx, lerp(960, 960, out), lerp(lerp(520, 505, E.sine(st.p)), 560, out) - 40 * inK, lerp(2.35, 1.0, out) + .35 * inK);
    epkGlaze(ctx, { x: 960, y: 420, r: 1400 });
    epkFloor(ctx, by);
    // yan vazolar (aynı sahne, farklı evre); 'herkes'te panoları boyanır
    const rv = ramp(t, tH, tH + .9, E.out2);
    vase(ctx, t, 330, by, 680, rot * 1.15 + .15, rv);
    vase(ctx, t, 1590, by, 680, rot * .9 + .55, ramp(t, tH + .25, tH + 1.15, E.out2));
    // orta vazo: önce katmana çizilir (kırık parça buradan kesilir)
    const T0 = ctx.getTransform(), lx = layer('s1vz'); lx.setTransform(T0);
    vase(lx, t, cx, by, h, rot, 1);
    const crack = ramp(t, tA - .05, tA + .6, E.out2) + .08 * ramp(t, tK, tN, E.lin), fall = t > tN - .02;
    const poly = SHARD.map(([x, y]) => [cx + x * h, by + y * h]);
    if (!fall) {
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s1vz, 0, 0); ctx.restore();
      if (crack > 0) { // çatlak: parçanın çevresi boyunca ilerleyen koyu çizgi + iki kısa dal
        const per = poly.reduce((s, p, i) => s + Math.hypot(...sub(poly[(i + 1) % poly.length], p)), 0);
        ctx.save(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3 + 2 * clamp(crack - 1 + .08); ctx.lineJoin = 'miter';
        ctx.setLineDash([per * Math.min(1, crack), per]); ctx.beginPath(); poly.forEach((p, i) => i ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.closePath(); ctx.stroke();
        ctx.setLineDash([]); ctx.lineWidth = 2.4; const br = clamp(crack * 1.4 - .4);
        if (br > 0) { ctx.beginPath(); ctx.moveTo(...poly[3]); ctx.lineTo(poly[3][0] + 30 * br, poly[3][1] - 70 * br); ctx.moveTo(...poly[12]); ctx.lineTo(poly[12][0] - 20 * br, poly[12][1] + 60 * br); ctx.stroke(); }
        ctx.restore();
      }
    } else {
      const dev = poly.map(q => { const r = T0.transformPoint(new DOMPoint(q[0], q[1])); return [r.x, r.y]; });
      // vazo (parça yerinde değil): delikte boş krem zemin ve kilin kesit kalınlığı
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.beginPath(); ctx.rect(0, 0, CW, CH); dev.forEach((p, i) => i ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.closePath(); ctx.clip('evenodd');
      ctx.drawImage(LY.s1vz, 0, 0); ctx.restore();
      ctx.save(); ctx.beginPath(); poly.forEach((p, i) => i ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.closePath();
      ctx.fillStyle = SK.groundL; ctx.fill(); ctx.strokeStyle = SK.clayD; ctx.lineWidth = 9; ctx.stroke(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.5; ctx.stroke(); ctx.restore();
      // düşen parça: yerçekimiyle iner, döner, kadrajdan çıkar
      const u = t - tN + .02, c0 = dev.reduce((a, p) => [a[0] + p[0] / dev.length, a[1] + p[1] / dev.length], [0, 0]);
      const dy = 1900 * u * u * RS, dx = 60 * u * RS, ang = .9 * u * u + .25 * u;
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.translate(c0[0] + dx, c0[1] + dy); ctx.rotate(ang); ctx.translate(-c0[0], -c0[1]);
      ctx.beginPath(); dev.forEach((p, i) => i ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.closePath(); ctx.save(); ctx.clip(); ctx.drawImage(LY.s1vz, 0, 0); ctx.restore();
      ctx.strokeStyle = SK.ink; ctx.lineWidth = 3 * RS; ctx.stroke(); ctx.restore();
    }
    S1.post(ctx);
  }, S1.O());

  // P006 · orta · A06 · Bacak sahnesine dönüş, ama bu kez kamera efendinin karanlık tarafına bakar: yalnız kolu ve halkası
  //   (ara) A06@bacağı: kamera bükülen bacağa iner · A06@efendisine: kamera karanlığa döner, halka parlar
  //   A06@kırdı: kamera karanlığın içine, efendinin olması gereken yere kalkar: kimse yok, yalnız kol
  plan('P006', (ctx, st) => {
    const t = st.t, tE = PE('P006', 0), tK = PE('P006', 1), tB = Wd('A06', 'bacağı');
    const P0 = kPose(0, true), P = { ...P0, bend: .6, kn: lerp(.5, -.14, .6) + .02 * Math.sin(t * .8), sm: 0, sp: 0 };
    // kamera durakları: köle+bacak → bacak → halka → karanlık
    const c0 = [900, 600, 1.2], c1 = [760, 720, 1.45];
    baseView(ctx);
    const R = kRig(ctx, t, P); // dünya koordinatında eklemler (çizmeden)
    const ring = R.ring, c2 = [ring[0] - 40, ring[1] - 60, 1.85], c3 = [ring[0] - 260, ring[1] - 230, 1.3];
    const k1 = ramp(t, tB - .2, tB + 1.2, E.io2), k2 = ramp(t, tE - .1, tE + 1.1, E.io2), k3 = ramp(t, tK - .15, tK + 1.3, E.io2);
    let c = camMix(c0, c1, k1, E.lin); c = camMix(c, c2, k2, E.lin); c = camMix(c, c3, k3, E.lin);
    S1.cam(ctx, c[0] + 15 * Math.sin(t * .4), c[1], c[2] + .03 * E.sine(st.p));
    room(ctx, t);
    kScene(ctx, t, P, { ringGlow: ramp(t, tE + .2, tE + .8, E.io2) * (1 - .5 * ramp(t, tK + .4, tK + 1.6, E.io2)) });
    S1.post(ctx);
  }, S1.O());
})();
