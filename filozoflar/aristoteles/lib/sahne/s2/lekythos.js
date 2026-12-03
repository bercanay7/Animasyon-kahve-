// LEKYTHOS seti, SAHİP-2: P030. Bu dosyayı yalnız bu sahip değiştirir.
// Sokrates'e ait an: beyaz zeminli lekythos (whiteGround + STY_LEK). Kâse kylix (filozoflar/sokrates/lib/sok.js'ten önekle kopyalandı: donuk pişmiş toprak, metal parlaması ve hale yok).
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js). Her olay PE()/Wd() çapasına bağlı.
'use strict';
(() => {
  const K = () => S2K;
  // kylix (sok.js kylix kopyası; lekythos tonları: soluk kil, seyreltik koyu sır). (x, y): sapın ortası; w çanak genişliği; o.fade 0..1: renk söner, yalnız sepya çizgi kalır
  function s2Kylix(ctx, x, y, w, o = {}) {
    const fd = o.fade || 0, mixc = (a, b) => mixCol(a, b, fd);
    const KY = { body: mixc('#D99A6A', '#EFE4CC'), low: mixc('#C4855A', '#EFE4CC'), glaze: mixc('#3A2A20', '#EFE4CC'), line: '#4A3020' };
    const k = w / 200, ln = 2.2 / k, ry = 5 + 13 * (o.tilt || 0);
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    for (const sg of [-1, 1]) { const path = () => { ctx.beginPath(); ctx.moveTo(sg * 86, -30); ctx.bezierCurveTo(sg * 112, -28, sg * 134, -30, sg * 128, -42); ctx.bezierCurveTo(sg * 124, -48, sg * 104, -44, sg * 92, -38); };
      path(); ctx.strokeStyle = KY.line; ctx.lineWidth = 11; ctx.stroke(); path(); ctx.strokeStyle = KY.body; ctx.lineWidth = 7; ctx.stroke(); }
    ctx.fillStyle = KY.body; ctx.beginPath(); ctx.moveTo(-16, -14); ctx.lineTo(16, -14); ctx.lineTo(13, 2); ctx.quadraticCurveTo(40, 6, 46, 14); ctx.lineTo(46, 19); ctx.lineTo(-46, 19); ctx.lineTo(-46, 14); ctx.quadraticCurveTo(-40, 6, -13, 2); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = KY.line; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = KY.glaze; ctx.fillRect(-15, -10, 30, 7);
    const bowl = () => { ctx.beginPath(); ctx.moveTo(-102, -46); ctx.quadraticCurveTo(-96, -18, -16, -14); ctx.lineTo(16, -14); ctx.quadraticCurveTo(96, -18, 102, -46); ctx.closePath(); };
    bowl(); ctx.fillStyle = KY.body; ctx.fill();
    ctx.save(); bowl(); ctx.clip(); ctx.fillStyle = KY.low; ctx.beginPath(); ctx.ellipse(0, -10, 96, 16, 0, 0, TAU); ctx.fill(); ctx.restore();
    bowl(); ctx.strokeStyle = KY.line; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = KY.glaze; ctx.beginPath(); ctx.ellipse(0, -46, 102, ry, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = KY.line; ctx.stroke();
    ctx.restore();
  }
  S2K.kylix = s2Kylix; // P035 (son.js) da kullanır
  // görevlinin tek kolu (omuz kadraj dışında; sok.js loneArm'ın lekythos sürümü): krem ten, sepya çizgi, soluk mavi-gri kolluk, avuç yukarı
  function s2Arm(ctx0, sh, wr, s) {
    const T = ctx0.getTransform(), ctx = layer('s2arm'); ctx.setTransform(T);
    const r = ik2(sh, wr, BL.up * s, BL.fo * s, 1), el = r.j, lw = .3, SKIN = STY_LEK.fill, LN = STY_LEK.line;
    const at = (a, b, fn) => { ctx.save(); ctx.translate(a[0], a[1]); ctx.rotate(Math.atan2(b[1] - a[1], b[0] - a[0]) - PI / 2); ctx.scale(s, s); fn(); ctx.restore(); };
    const limb = (prof, L, col) => () => { ctx.beginPath(); spline(ctx, limbPts(prof, L)); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = LN; ctx.stroke(); };
    at(sh, el, limb(PROF.up, BL.up, '#AEB6B2'));
    ctx.save(); ctx.translate(el[0], el[1]); ctx.scale(s, s); ctx.beginPath(); ctx.arc(0, 0, 2.45, 0, TAU); ctx.fillStyle = SKIN; ctx.fill(); ctx.restore();
    at(el, r.e, limb(PROF.fo, BL.fo, SKIN));
    ctx.save(); ctx.translate(r.e[0], r.e[1]); ctx.rotate(Math.atan2(r.e[1] - el[1], r.e[0] - el[0]) - PI / 2 + .25); ctx.scale(s, s);
    ctx.beginPath(); spline(ctx, THUMB); ctx.fillStyle = SKIN; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = LN; ctx.stroke();
    ctx.beginPath(); spline(ctx, HAND.flat); ctx.fill(); ctx.stroke(); ctx.restore();
    ctx0.save(); ctx0.setTransform(1, 0, 0, 1, 0, 0); ctx0.drawImage(LY.s2arm, 0, 0); ctx0.restore();
  }
  // Sokrates (lekythos): kel, dolu sakal (kadraj dışında), khiton + himation soluk renkler (sok.js LK_SOK'un beyaz zemin sürümü)
  const LK_SOK_W = { rf: true, smooth: true, beard: 'full', old: true, hairCol: '#4A3A32', hairPts: HAIR_BALD, bald: true, noCurls: true, snub: true, garment: 'robe', himation: true, robeCol: '#CFC4AE', himCol: '#B87A62', noHemBand: true, noBelt: true };

  // P030 · yakın · D02 · Lekythos: Sokrates'in eli kâseyi alır (Sokrates bölümündeki C planının aynası)
  //   D02@sokrates: görevlinin eli kâseyi sağdan getirir (ara eylem). D02@kaldı: Sokrates'in eli kâsenin sapını kavrar, görevlinin eli çekilir.
  //   D02@içti: kâse göğüs hizasında sola, Sokrates'in gövdesine doğru gider; kamera sağa, boş ele kayar: kâse kadrajdan çıkar. Kâse dudağa gitmez (baş kadraj dışında).
  plan('P030', (ctx, st) => {
    const t = st.t, tK = PE('P030', 0), tI = PE('P030', 1), tS = Wd('D02', 'sokrates');
    const pan = ramp(t, tI - .1, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(1000, 1960, pan), 560, lerp(1.0, 1.05, clamp(st.p)));
    whiteGround(ctx, { x: 1100, y: 420, r: 1300 });
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 990); ctx.lineTo(4200, 990); ctx.stroke(); // hücrenin zemin çizgisi
    // kâse yolu: görevli getirir ('sokrates'), Sokrates kavrar ('kaldı'), 'içti'de sola gider ve kadrajdan çıkar
    const give = ramp(t, tS - .3, tK - .2, E.out3), take = ramp(t, tI - .1, tI + 1.4, E.io2);
    const cupA = [1760, 640], cupB = [1230, 640], cupC = [930, 780];
    const cup = lerp2(lerp2(cupA, cupB, give), cupC, take), cw = 330;
    // Sokrates: solda oturur, sağa bakar; baş kadrajın üstünde (yalnız göğüs, kucak, kol)
    const s = 21, x = 640, grip = ramp(t, tK - .45, tK + .05, E.io2);
    const hand0 = [x + 300, 900], hand1 = [cup[0] - 14, cup[1] + 4];
    const f = { x, y: 870, s, dir: 1, sty: STY_LEK, lk: LK_SOK_W, seed: 30, idle: .3, noFarArm: true,
      p: { torso: .25, neck: .1, head: .1, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: grip > .8 ? 'fist' : 'flat', mouthFlat: true },
      ik: { fN: [x + 22 * s, 1260, 0], fF: [x + 18 * s, 1260, 0], hN: grip > 0 ? lerp2(hand0, hand1, grip) : hand0 } };
    f.preArm = K().skirt(LK_SOK_W.himCol);
    // görevlinin kolu: 'kaldı'dan sonra çekilir; kamera 'içti'de ona kayar (boş el)
    const leave = ramp(t, tK + .2, tK + 1.2, E.io2);
    if (leave < 1) s2Arm(ctx, [2150 + 300 * leave, 380], lerp2([cup[0] + 30, cup[1] + 50], [cupB[0] + 1000, cupB[1] + 200], leave), 28); // avuç yukarı, kâsenin ayağının altında; sonra kadraj dışına
    s2Kylix(ctx, cup[0], cup[1], cw, { tilt: .45 });
    figure(ctx, f);
  });
})();
