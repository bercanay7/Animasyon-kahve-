// SOFRA seti, SAHİP-1: P003, P006, P007. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
// Yerel kopyalar (başkana istek: SEN'e taşınabilir):
//   s1sofra_recliner: yaslanan poz; göğüs dirseğin üstünde DİK (gövde .5, SEN.recliner .9 yüzüstü okunuyordu), uzak dirsek yastıkta, baş kalkık.
//   s1sofra_dinner: SEN.dinner kopyası, bu pozla; dost 1 de dik.
//   lifePanel: "hayatının görüntüsü" panelleri (P006, P007): duvarda küçük çerçeveli pinakslar, içleri silik.
'use strict';
(() => {
  const FR = SEN.FR, STY_FR = SEN.STY_FR, D_FL = SEN.D_FL, D_DADO = SEN.D_DADO;
  // Klasik Roma ziyafet duruşu (yönetmen tur 2): kalça sedirde, gövde GERİYE yaslanır (yataydan ~60°), uzak dirsek arkadaki yastıkta;
  // bacaklar yüzün yönünde sedir boyunca uzanır, üstteki (yakın) diz kalkık, alttaki bacak düz. Göğüs dik ve açık: yüzüstü/sfenks okunmaz.
  function s1sofra_recliner(f0, o = {}) {
    const lk = { ...f0.lk, garment: 'short', khiton: { col: f0.lk.robeCol || '#3A2A22', edge: 1.1 }, himation: false };
    return { ...f0, lk, p: { torso: -(o.lean ?? .52), neck: .38 + (o.nod || 0) - (o.up || 0), head: .16, hipN: 2.25, knN: 1.4, hipF: 1.6, knF: .06, ankN: .05, ankF: 1.2,
      handN: o.handN || 'flat', handF: 'flat', mouthFlat: true, ...(o.p || {}) } };
  }
  // uzak kol: dirsek arkadaki yastıkta, ön kol öne; yakın kol: kalkık dizde dinlenir, konuşurken göğüs önünde (omuz altı)
  function leanArms(ctx, f, sp = 0, gst = 0) {
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), kn = jointPt(ctx, M, J.LN.knee), d = f.dir, s = f.s;
    f.ik = { hF: [sh[0] + 9 * s * d, sh[1] + 15 * s], hN: lerp2(lerp2([kn[0] - 2 * s * d, kn[1] - 2 * s], [sh[0] + 14 * s * d, sh[1] + 9 * s], sp), [sh[0] + 12 * s * d, sh[1] + 10 * s], gst) };
    f._pillow = [sh[0] - 1 * s * d, sh[1] + 17.5 * s];
    return f;
  }
  const cushion = (ctx, p, s) => { ctx.fillStyle = '#6E7A55'; ctx.beginPath(); ctx.ellipse(p[0], p[1], 9 * s, 3.6 * s, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#4A5638'; ctx.lineWidth = 2; ctx.stroke(); };
  function dinner(ctx, t, o) {
    SEN.frescoWall(ctx, 'D2', { dado: D_DADO, base: D_FL, top: 90, phase: 40, mod: [['red', 430], ['vista', 120], ['red', 430], ['ochre', 260], ['vista', 120]] });
    SEN.brushRect(ctx, -400, D_FL, 2800, 600, FR.floor, 6, { dens: .4 });
    { const r = rng(6); ctx.fillStyle = 'rgba(150,120,80,.16)'; for (let i = 0; i < 900; i++) ctx.fillRect(-300 + r() * 2600, D_FL + 4 + r() * 420, 5, 5);
      ctx.strokeStyle = 'rgba(44,37,32,.55)'; ctx.lineWidth = 3; for (const yy of [D_FL + 24, D_FL + 36]) { ctx.beginPath(); ctx.moveTo(-400, yy); ctx.lineTo(2400, yy); ctx.stroke(); } }
    SEN.door(ctx, 1560, 240, D_FL, 170, o.door || 0);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1000, 800, 900, 'rgba(255,214,150,.45)'); ctx.restore();
    // sağ sedir (geride): dost 1 yaslanır (dik), dost 2 sedirin dış ucunda oturur
    const yB = 760, sB = 5.6, gst = o.gesture || 0;
    SEN.couch(ctx, 1200, 1780, yB, { dx: -70, dy: -40, leg: 80, k: .85 });
    const f1 = leanArms(ctx, s1sofra_recliner({ x: 1455, y: yB - 22, s: sB, dir: -1, sty: STY_FR, lk: SEN.LK_DO1, seed: 61, idle: .6 }, { lean: .5 }), 0, gst);
    cushion(ctx, f1._pillow, sB);
    const f2 = { x: 1735, y: yB - 30, s: sB, dir: -1, sty: STY_FR, lk: SEN.LK_DO2, seed: 62, idle: .6, extra: SEN.drape(SEN.LK_DO2.himCol),
      p: { torso: .06, neck: .06, head: .04, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [1620, yB + 108, 0], fF: [1650, yB + 108, 0] } };
    { const { J, M } = joints(ctx, f2), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); f2.ik.hN = [th[0] - 10, th[1] - 12]; f2.ik.hF = [th[0] + 12, th[1] - 6]; }
    figure(ctx, f2); figure(ctx, f1); SEN.legCover(ctx, f1, '#4A3C2C');
    SEN.roundTable(ctx, 1010, 905, 92, t);
    // sol sedir (önde): Seneca iç uçta dirseğine yaslanır, göğsü dik; Paulina ayak ucunda oturur
    const yA = 930, sA = 6.8;
    SEN.couch(ctx, 170, 930, yA, { dx: 80, dy: -50, leg: 100 });
    const pl = o.pLook || 0;
    const fP = { x: 925, y: yA - 40, s: sA * .92, dir: -1, sty: STY_FR, lk: SEN.LK_PAU, seed: 71, idle: .5, extra: SEN.drape(SEN.LK_PAU.himCol),
      p: { torso: .06, neck: .08 - .1 * pl, head: .12 - .12 * pl, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [800, yA + 128, 0], fF: [830, yA + 128, 0] } };
    { const { J, M } = joints(ctx, fP), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); fP.ik.hN = [th[0] - 10, th[1] - 12]; fP.ik.hF = [th[0] + 12, th[1] - 6]; }
    const fS = leanArms(ctx, s1sofra_recliner({ x: 345, y: yA - 30, s: sA, dir: 1, sty: STY_FR, lk: SEN.LK_SEN, seed: 72, idle: .5 }, { lean: .52, up: o.sUp || 0 }), o.speak || 0);
    cushion(ctx, fS._pillow, sA);
    figure(ctx, fS); SEN.legCover(ctx, fS, SEN.LK_SEN.himCol);
    figure(ctx, fP);
  }
  // P003 · orta · A02@Kır · Triclinium (kapı D1): A02@Paulina: Paulina başını Seneca'ya çevirir; 'dostuyla'da dost 1 konuşur (el kendi göğsünde); 'akşam'da Seneca'nın eli kalkar
  plan('P003', (ctx, st) => {
    const t = st.t, u = st.p;
    baseT(ctx); camAt(ctx, lerp(940, 990, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
    const tP = PE('P003', 0), tD = Wd('A02', 'dostuyla'), tA = Wd('A02', 'akşam');
    dinner(ctx, t, { pLook: ramp(t, tP - .1, tP + .6, E.io2), gesture: ramp(t, tD - .1, tD + .6, E.io2) * (1 - ramp(t, tD + 1.6, tD + 2.3, E.io2)), speak: ramp(t, tA, tA + .7, E.io2) });
  });

  // ---- hayatın panelleri: küçük çerçeveli pinakslar; içleri silik (soluk toprak boya). kind 0..4; glow 0..1 ----
  const LK_CHP = { ...SEN.LK_NER_C, efeb: false };
  function lifePanel(ctx, kind, x, y, w, h, t, gl = 0, fade = .38) {
    ctx.save();
    SEN.brushRect(ctx, x - 14, y - 14, w + 28, h + 28, FR.redD, 700 + kind, { strokes: false });
    SEN.brushRect(ctx, x, y, w, h, '#E4D3AE', 710 + kind, { dens: .5 });
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    ctx.globalAlpha = fade + .35 * gl;
    const cx = x + w / 2, by = y + h * .86, k = h / 300;
    ctx.fillStyle = '#6A4A36'; ctx.strokeStyle = '#6A4A36';
    if (kind === 0) { // derslik: oturan hoca, çocuk
      ctx.fillRect(x, by, w, 4 * k);
      figure(ctx, { x: cx - 30 * k, y: by - 26 * 2.6 * k, s: 2.6 * k, dir: 1, sty: { ...STY_FR, fill: '#6A4A36', cut: '#E4D3AE' }, lk: SEN.LK_SEN, still: true, p: { torso: .06, handN: 'flat', handF: 'flat', mouthFlat: true }, ik: { fN: [cx + 10 * k, by, 0], fF: [cx, by, 0] } });
      figure(ctx, { x: cx + 40 * k, y: by - 48 * 2 * k, s: 2 * k, dir: -1, sty: { ...STY_FR, fill: '#6A4A36', cut: '#E4D3AE' }, lk: LK_CHP, still: true, p: { mouthFlat: true, handN: 'flat', handF: 'flat' } });
    } else if (kind === 1) { // ada: kaya ve deniz
      ctx.fillStyle = '#7E8C8A'; ctx.fillRect(x, y + h * .6, w, h * .4);
      ctx.fillStyle = '#6A4A36'; ctx.beginPath(); ctx.moveTo(x + w * .2, y + h * .62); ctx.lineTo(x + w * .38, y + h * .32); ctx.lineTo(x + w * .5, y + h * .4); ctx.lineTo(x + w * .62, y + h * .28); ctx.lineTo(x + w * .82, y + h * .62); ctx.fill();
    } else if (kind === 2) { // çocuk mumlu tabletle (ders): ayakta, iki eliyle açık tableti tutar (yönetmen tur 3: sütun + tabure darağacı okunuyordu)
      ctx.fillRect(x, by, w, 4 * k);
      const fC = { x: cx, y: by - 48 * 2.4 * k + 2, s: 2.4 * k, dir: 1, sty: { ...STY_FR, fill: '#6A4A36', cut: '#E4D3AE' }, lk: LK_CHP, still: true, p: { neck: .25, head: .15, mouthFlat: true, handN: 'flat', handF: 'flat' } };
      { const { J, M } = joints(ctx, fC), sh = jointPt(ctx, M, J.shoulder); fC.ik = { hN: [sh[0] + 26 * k, sh[1] + 34 * k], hF: [sh[0] + 20 * k, sh[1] + 36 * k] }; fC._t = [sh[0] + 30 * k, sh[1] + 30 * k]; }
      figure(ctx, fC);
      ctx.save(); ctx.translate(fC._t[0], fC._t[1]); ctx.rotate(-.5); ctx.fillRect(-4 * k, -18 * k, 30 * k, 18 * k); ctx.restore();
    } else if (kind === 3) { // kır evi
      ctx.fillRect(x + w * .2, y + h * .5, w * .6, h * .3); ctx.beginPath(); ctx.moveTo(x + w * .16, y + h * .5); ctx.lineTo(cx, y + h * .34); ctx.lineTo(x + w * .84, y + h * .5); ctx.fill();
      ctx.fillStyle = '#7F8C63'; ctx.beginPath(); ctx.ellipse(x + w * .12, y + h * .42, w * .1, h * .06, 0, 0, TAU); ctx.fill();
    } else { // açık mumlu tablet (köşeli diptik, yatık)
      ctx.fillRect(x + w * .14, y + h * .5, w * .34, h * .26); ctx.fillRect(x + w * .52, y + h * .5, w * .34, h * .26);
      ctx.strokeStyle = '#E4D3AE'; ctx.lineWidth = 2 * k; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(x + w * .56, y + h * (.56 + i * .06)); ctx.lineTo(x + w * .82, y + h * (.56 + i * .06)); ctx.stroke(); }
    }
    ctx.restore();
    if (gl > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = `rgba(255,206,130,${(.6 * gl).toFixed(3)})`; ctx.fillRect(x - 14, y - 14, w + 28, h + 28); ctx.restore(); }
    SEN.frameLines(ctx, x - 14, y - 14, w + 28, h + 28, 5, FR.cream, 2.5, 720 + kind);
  }
  // panellerin yeri (duvarın üst bölgesinde, panoların içinde, eşit aralıksız)
  const PANELS = [[0, 140, 190, 230, 170], [1, 520, 170, 250, 180], [3, 930, 200, 230, 165], [2, 1300, 175, 240, 180], [4, 1680, 195, 230, 165]];
  const panelWall = ctx => SEN.frescoWall(ctx, 'S6', { dado: 640, base: 760, top: 100, phase: 10, mod: [['red', 380], ['vista', 110], ['ochre', 380], ['vista', 110]] });

  // P006 · yakın · A05 · Seneca dostlarına döner (profil); arkadaki paneller
  //   ara eylemler: 'dönüyor'da baş kalkar ve döner; 'bırakabileceğim'de yakın el kendi göğsüne; 'güzeli'nde kandil alevi kabarır
  //   A05@görüntüsü: duvardaki paneller birer birer aydınlanır (silik)
  plan('P006', (ctx, st) => {
    const t = st.t, u = st.p, tD = Wd('A05', 'dönüyor'), tB = Wd('A05', 'bırakabileceğim'), tG = Wd('A05', 'güzeli'), tV = PE('P006', 0);
    baseT(ctx); camAt(ctx, lerp(820, 860, E.sine(u)), lerp(470, 455, E.sine(u)), lerp(1.55, 1.62, E.sine(u)));
    panelWall(ctx);
    for (const [kind, x, y, w, h] of PANELS) { const i = PANELS.findIndex(q => q[0] === kind); lifePanel(ctx, kind, x, y, w, h, t, ramp(t, tV - .2 + i * .25, tV + .4 + i * .25, E.io2) * (.6 + .4 * Math.sin(t * 2 + i))); }
    SEN.brushRect(ctx, -400, 760, 2800, 600, FR.floor, 9, { dens: .4 });
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1150, 650, 700, `rgba(255,214,150,${(.45 + .25 * ramp(t, tG - .2, tG + .6, E.io2)).toFixed(3)})`); ctx.restore();
    // yakın plan: Seneca sedirin kenarında DİK oturur (bel altı kadraj dışında); sağda dostun omzu ve başı (kadraj kenarında)
    SEN.couch(ctx, 300, 1000, 900, { dx: 60, dy: -40, leg: 100, pillow: 380 });
    const turn = ramp(t, tD - .1, tD + .8, E.io2), hand = ramp(t, tB - .1, tB + .7, E.io2) * (1 - ramp(t, tV + 1.2, tV + 2, E.io2)), s9 = 9;
    const fS = { x: 700, y: 862, s: s9, dir: 1, sty: STY_FR, lk: SEN.LK_SEN, seed: 72, idle: .5, extra: SEN.drape(SEN.LK_SEN.himCol),
      p: { torso: .08 + .06 * (1 - turn), neck: .1 + .25 * (1 - turn), head: .02 + .2 * (1 - turn), handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [880, 1180, 0], fF: [850, 1180, 0] } };
    { const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .55));
      fS.ik.hN = lerp2([th[0] + 8, th[1] - 14], [sh[0] + 7 * s9, sh[1] + 9 * s9], hand); fS.ik.hF = [th[0] - 18, th[1] - 8]; } // konuşan el kendi göğsünün önünde
    figure(ctx, fS);
    figure(ctx, { x: 1330, y: 880, s: 9.4, dir: -1, sty: STY_FR, lk: SEN.LK_DO1, seed: 61, idle: .7, extra: SEN.drape(SEN.LK_DO1.himCol), p: { torso: .1, neck: .1, head: .05, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [1180, 1200, 0], fF: [1210, 1200, 0], hN: [1220, 860], hF: [1250, 850] } });
    // sağda kandil (masa kenarı)
    SEN.roundTable(ctx, 1010, 930, 80, t + .4 * ramp(t, tG - .2, tG + .6, E.io2));
  });
  // P007 · geniş · A06 · Duvar: hayatın panelleri yan yana, hepsi silik; A06@görüntü: kamera panellerin üstünde kayar
  plan('P007', (ctx, st) => {
    const t = st.t, tG = PE('P007', 0), k = ramp(t, tG - .3, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(760, 1180, k), 430, .98);
    panelWall(ctx);
    PANELS.forEach(([kind, x, y, w, h], i) => lifePanel(ctx, kind, x, y, w, h, t, .15 + .1 * Math.sin(t * 3 + i), .3));
    SEN.brushRect(ctx, -400, 760, 2800, 600, FR.floor, 9, { dens: .4 });
  });
})();
