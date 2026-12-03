// ROMA seti, SAHİP-1: P008, P009, P010, P011, P013, P014, P015, P016, P018, P031. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk dünyası: MAR.frescoWall / mosaicFloor / brushRect / frameLines; ortak görünümler ve figür yardımcıları: window.s1ortak (cadir.js).
// Seneca'nın oda düzeni örnek alındı (sofra.js: duvar modülü + açık mozaik zemin + sıcak yumuşak ışık; figürler değmez, kollar bükük).
'use strict';
(() => {
  const O = window.s1ortak, FR = MAR.FR, STY = MAR.STY_FR, LK = O.LK;
  const CLOAK = '#6A5238'; // kaba filozof pelerini (açık kahve yün; koyu kırmızı değil)
  // oda: fresk duvar + mozaik zemin + sıcak ışık
  function room(ctx, key, o = {}) {
    MAR.frescoWall(ctx, key, { dado: o.dado ?? 760, base: o.base ?? 880, top: o.top ?? 110, phase: o.phase ?? -40, mod: o.mod });
    MAR.mosaicFloor(ctx, o.base ?? 880, 1300, o.seed ?? 5);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, o.gx ?? 1000, o.gy ?? 600, o.gr ?? 1000, `rgba(255,214,150,${o.ga ?? .4})`); ctx.restore();
  }
  // kapı aralığı (arka duvarda, koyu kahve-gri iç; siyah değil)
  function doorway(ctx, x, y0, y1, w) {
    MAR.brushRect(ctx, x - 16, y0 - 16, w + 32, y1 - y0 + 16, FR.cream, 77, { dens: .3 });
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#6E5A48'); g.addColorStop(1, '#8A745C'); ctx.fillStyle = g; ctx.fillRect(x, y0, w, y1 - y0);
    MAR.brushLine(ctx, [x - 16, y0 - 16], [x + w + 16, y0 - 16], FR.redD, 4, 78);
  }
  // sandalye (yandan): oturak, iki düz ayak, arkalık (X ayak yok)
  function chair(ctx, x, fl, w, h, dir = 1, back = 150) {
    ctx.fillStyle = '#4A3426'; ctx.fillRect(x - w / 2, fl - h, w, 18);
    for (const lx of [x - w / 2 + 8, x + w / 2 - 24]) ctx.fillRect(lx, fl - h + 14, 16, h - 14);
    const bx = dir > 0 ? x - w / 2 : x + w / 2 - 16; ctx.fillRect(bx, fl - h - back, 16, back + 4);
    ctx.fillStyle = '#7F8C63'; ctx.fillRect(x - w / 2 - 4, fl - h - 10, w + 8, 12);
  }
  // oturan figür (sandalyede): kalça oturakta, ayaklar zeminde; kollar bükük
  function seat(ctx, x, fl, h, s, dir, lk, o = {}) {
    const y = fl - h - 4 * s;
    const f = { x, y, s, dir, sty: STY, lk, seed: o.seed ?? 31, idle: .5, extra: o.extra ?? MAR.drape(lk.himCol || '#4E2A22'), hold: o.hold,
      p: { torso: o.torso ?? .06, neck: o.neck ?? .04, head: o.head ?? 0, handN: o.handN || 'flat', handF: o.handF || 'flat', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [x + 22 * s * dir, fl - 3, 0], fF: [x + 18 * s * dir, fl - 3, 0] } };
    const { J, M } = joints(ctx, f), kn = jointPt(ctx, M, J.LN.knee), sh = jointPt(ctx, M, J.shoulder);
    f.ik.hN = o.hN ? o.hN(sh, kn) : [kn[0] - 6 * s * dir, kn[1] - 4 * s]; f.ik.hF = o.hF ? o.hF(sh, kn) : [kn[0] - 10 * s * dir, kn[1] - 2 * s];
    f._kn = kn; f._sh = sh;
    return f;
  }
  // defne çelengi (yeşil kavis + yapraklar); a: eğim
  function wreath(ctx, x, y, s, a = 0) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s);
    ctx.strokeStyle = FR.greenD; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(0, 0, 8.5, 2.6, 0, PI * .05, PI * .95, true); ctx.stroke();
    ctx.fillStyle = FR.green; for (let i = 0; i < 9; i++) { const u = .1 + i / 10 * .8, ang = PI + u * PI, px = Math.cos(ang) * 8.5, py = Math.sin(ang) * 2.6; ctx.beginPath(); ctx.ellipse(px, py - .6, 1.5, .7, (u - .5) * 1.4 + (i % 2 ? .5 : -.5), 0, TAU); ctx.fill(); }
    ctx.restore();
  }
  // katlı kaba pelerin (yerde): üst üste kıvrımlar
  function foldedCloak(ctx, x, y, k = 1) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    ctx.fillStyle = 'rgba(80,50,30,.25)'; ctx.beginPath(); ctx.ellipse(0, 4, 130, 14, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#5A4430'; ctx.beginPath(); spline(ctx, [[-120, 0], [-118, -30], [-90, -40], [90, -42], [122, -30], [120, 0]], true, .7); ctx.fill();
    ctx.fillStyle = CLOAK; ctx.beginPath(); spline(ctx, [[-112, -28], [-100, -56], [-60, -64], [80, -62], [110, -50], [108, -28]], true, .7); ctx.fill();
    ctx.strokeStyle = '#8A6E4E'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-96, -40); ctx.quadraticCurveTo(0, -48, 98, -38); ctx.moveTo(-104, -14); ctx.quadraticCurveTo(0, -22, 106, -12); ctx.stroke();
    ctx.restore();
  }
  // pelerin örtüsü (yatan/oturan çocuğun bacakları üstünde): kalçadan ayaklara
  function legCloak(ctx, f, a = 1) {
    if (a <= 0) return;
    const { J, M } = joints(ctx, f), P = q => jointPt(ctx, M, q), hip = P(J.hip), kn = P(J.LN.knee), ank = P(J.LN.ank), ank2 = P(J.LF.ank), s = f.s;
    ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = CLOAK; ctx.beginPath();
    spline(ctx, [[hip[0] - 8 * s * f.dir, hip[1] - 7 * s], [kn[0], kn[1] - 4.5 * s], [ank[0] + 3 * s * f.dir, ank[1] - 2 * s], [ank[0] + 4 * s * f.dir, ank[1] + 3 * s], [ank2[0], ank2[1] + 3.5 * s], [hip[0] - 9 * s * f.dir, hip[1] + 5 * s]], true, .8);
    ctx.fill(); ctx.strokeStyle = '#8A6E4E'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(hip[0], hip[1] - 2 * s); ctx.quadraticCurveTo(kn[0], kn[1] - 1 * s, ank[0], ank[1]); ctx.stroke(); ctx.restore();
  }
  const rollHold = (L = 14, r = 1.6, col = '#E2CC94') => G => G.part(c => c.rect(-L / 2, 3.2, L, r * 2), { fill: col, cut: false });

  // P008 · geniş · B01 · Roma, Caelius tepesinde bir ev (fresk panosu): revaklı avlu; açık kapıdan oda.
  //   B01@çocuk: kamera kapıdan odaya girer · B01@pelerini: çocuk kaba pelerini omzuna alır. Künye: HA, Marcus 2.6
  const HOUSE = { door: [880, 560, 170, 330] };
  function houseScene(ctx, t, cl) {
    const g = ctx.createLinearGradient(0, 60, 0, 700); g.addColorStop(0, '#BFCBC6'); g.addColorStop(1, '#EADBB4'); ctx.fillStyle = g; ctx.fillRect(0, 0, 1920, 1080);
    MAR.dabs(ctx, 300, 600, 380, 60, '#8C9A74', 70, 81, .7); MAR.dabs(ctx, 1600, 590, 380, 60, '#8C9A74', 70, 82, .7);
    // ev cephesi: krem sıva, kırmızı kiremit saçak (alçak eğim), dört sütunlu revak
    MAR.brushRect(ctx, 330, 420, 1260, 480, '#E6D6B2', 83, { dens: .5 });
    ctx.fillStyle = FR.redD; ctx.beginPath(); ctx.moveTo(290, 430); ctx.lineTo(960, 330); ctx.lineTo(1630, 430); ctx.lineTo(1630, 452); ctx.lineTo(290, 452); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = FR.red; ctx.lineWidth = 3; for (let x = 330; x < 1620; x += 34) { const yy = 430 - (1 - Math.abs(x - 960) / 670) * 100; ctx.beginPath(); ctx.moveTo(x, yy + 4); ctx.lineTo(x + 6, 448); ctx.stroke(); }
    const [dx, dy, dw, dh] = HOUSE.door;
    // oda (kapının içi): kırmızı pano duvar, siyah dado, okra zemin; çocuk
    ctx.save(); ctx.beginPath(); ctx.rect(dx, dy, dw, dh); ctx.clip();
    MAR.brushRect(ctx, dx - 10, dy - 10, dw + 20, dh, FR.red, 84, { dens: .5 }); MAR.frameLines(ctx, dx + 14, dy + 20, dw - 28, dh - 110, 0, FR.cream, 2, 85);
    ctx.fillStyle = FR.black; ctx.fillRect(dx, dy + dh - 70, dw, 26); ctx.fillStyle = FR.floor; ctx.fillRect(dx, dy + dh - 44, dw, 60);
    cl(ctx);
    ctx.restore();
    MAR.brushLine(ctx, [dx - 8, dy - 6], [dx + dw + 8, dy - 6], FR.redD, 6, 86);
    // pencereler yok; revak sütunları (kapının iki yanında ikişer; yatay kiriş saçakla bütün)
    for (const cx of [420, 640, 1280, 1500]) { MAR.brushRect(ctx, cx - 16, 470, 32, 430, FR.cream, 90 + cx, { dens: .3 }); ctx.fillStyle = FR.ochreD; ctx.fillRect(cx - 24, 462, 48, 14); ctx.fillRect(cx - 22, 888, 44, 12); }
    MAR.brushLine(ctx, [380, 466], [1540, 466], FR.ochreD, 5, 96);
    // avlu zemini, saksı ve servi
    MAR.brushRect(ctx, -100, 900, 2200, 300, FR.floor, 97, { dens: .4 });
    MAR.cypressF(ctx, 200, 905, 420, '#46523A'); MAR.cypressF(ctx, 1730, 905, 380, '#4E5A3E');
    MAR.dabs(ctx, 1100, 930, 160, 30, '#5A6646', 40, 98);
  }
  plan('P008', (ctx, st) => {
    const t = st.t, u = st.p, tC = PE('P008', 0), tP = PE('P008', 1);
    const push = ramp(t, tC - .4, tC + 2.4, E.io2), [dx, dy, dw, dh] = HOUSE.door;
    baseT(ctx); camAt(ctx, lerp(960, dx + dw / 2, push), lerp(560, dy + dh * .55, push), lerp(.98, 2.9, push) + .03 * E.sine(u));
    const pk = ramp(t, tP - .2, tP + .9, E.io2);
    O.panel(ctx, 70, 50, 1850, 1000, c => houseScene(c, t, cc => {
      const s = 2.0, fl = dy + dh - 20, x = dx + dw * .45;
      const f = O.stand(cc, x, fl, s, 1, LK.CHILD, { seed: 41, hN: pk < .7 ? [5, 20] : [3, 25], hF: [-2, 24], head: -.05 + .1 * Math.sin(pk * PI),
        hold: pk < .7 ? { N: G => G.part(c => spline(c, [[-2.4, 2], [2.4, 2], [3.4, 12], [1, 16], [-3, 14]], true, .8), { fill: CLOAK }) } : null,
        // omuzdaki kaba pelerin (açık kahve yün; kırmızı duvarda okunur): sırttan dizlere
        preArm: pk >= .7 ? (G, J) => G.at([0, 0], J.T, () => G.part(c => spline(c, [[3.6, -32.6], [-3.4, -33.6], [-9.4, -26], [-11, -8], [-10, 12], [-4, 14], [1, 4], [5.4, -10], [7.4, -26]], true, .85), { fill: CLOAK })) : null });
      if (pk > 0 && pk < .7) { const sh = f._sh; f.ik.hN = lerp2(f.ik.hN, [sh[0] + 2 * s, sh[1] + 2 * s], Math.sin(pk / .7 * PI * .5)); }
      figure(cc, f);
    }));
  }, { over: (ctx, st) => kunye(ctx, 'Historia Augusta, Marcus 2.6', st.lt, st.d) });

  // P009 · orta · B01@yerde · Oda: çocuk yerde, pelerinine sarılı, rulolarıyla; ÖLÜ OKUNMASIN: baş kalkık, göz açık, rulo elinde, dirseğine dayanır.
  //   B01@yatıyor: çocuk oturuştan dirseğine yaslanarak uzanır, pelerini bacaklarına çeker
  function childRecline(ctx, x, fl, s, k, o = {}) {
    // k 0: yerde oturur (gövde dik) → 1: dirseğine dayanıp uzanır (gövde ~50° geride), baş kalkık, ruloya bakar
    const f = { x, y: fl - 4.5 * s, s, dir: 1, sty: STY, lk: LK.CHILD, seed: 43, idle: .5,
      p: { torso: lerp(.05, -.95, k), neck: lerp(.1, .75, k), head: lerp(.12, .3, k), hipN: lerp(1.5, 1.75, k), knN: lerp(.5, .9, k), hipF: lerp(1.45, 1.62, k), knF: lerp(.25, .08, k), ankN: .4, ankF: .9, handN: 'fist', handF: 'flat', mouthFlat: true },
      hold: { N: rollHold(12) } };
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder);
    f.ik = { hF: [sh[0] - lerp(-6, 1, k) * s, lerp(sh[1] + 20 * s, fl - 3 * s, k)], hN: [sh[0] + lerp(10, 13, k) * s, sh[1] + lerp(16, 2, k) * s] };
    return f;
  }
  plan('P009', (ctx, st) => {
    const t = st.t, u = st.p, tY = PE('P009', 0);
    baseT(ctx); camAt(ctx, lerp(900, 930, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.25, 1.3, E.sine(u)));
    room(ctx, 'R9', { dado: 700, base: 820, top: 100, phase: 120, mod: [['red', 520], ['vista', 150], ['ochre', 300], ['vista', 150]], gx: 1300, gy: 500, ga: .45 });
    doorway(ctx, 1500, 380, 820, 190);
    // duvar dibinde ruloların durduğu alçak sandık; yerde iki rulo
    ctx.fillStyle = '#6A4A32'; ctx.fillRect(280, 700, 260, 120); ctx.fillStyle = '#8A6A4A'; ctx.fillRect(272, 690, 276, 16);
    for (let i = 0; i < 3; i++) MAR.rollSide(ctx, 330 + i * 70, 676, 70, 11, 0, '#E2CC94');
    MAR.rollSide(ctx, 1210, 836, 110, 12, .05, '#DDC390'); MAR.rollSide(ctx, 1240, 812, 90, 10, -.08, '#E2CC94');
    const k = ramp(t, tY - .3, tY + 1.6, E.io2);
    const f = childRecline(ctx, 820, 840, 4.6, k);
    // dirseğin altında katlı yün (yastık)
    if (k > .4) { const { J, M } = joints(ctx, f), el = jointPt(ctx, M, J.AF.elb); ctx.fillStyle = '#5A4430'; ctx.beginPath(); ctx.ellipse(el[0], el[1] + 8, 34, 11, 0, 0, TAU); ctx.fill(); }
    figure(ctx, f);
    legCloak(ctx, f, .35 + .65 * ramp(t, tY + .6, tY + 1.8, E.io2));
  });

  // P010 · yakın · B02 · Anne kapıda (sıcak tenli), elinde post. B02@yalvarınca: anne eğilir · B02@post: küçük yatağa post serilir, çocuk oturur. Figürler değmez.
  plan('P010', (ctx, st) => {
    const t = st.t, u = st.p, tY = PE('P010', 0), tP = PE('P010', 1);
    baseT(ctx); camAt(ctx, lerp(990, 1010, E.sine(u)), lerp(515, 525, E.sine(u)), lerp(1.5, 1.56, E.sine(u)));
    room(ctx, 'R9', { dado: 700, base: 820, top: 100, phase: 120, mod: [['red', 520], ['vista', 150], ['ochre', 300], ['vista', 150]], gx: 900, gy: 500, ga: .45 });
    doorway(ctx, 420, 300, 820, 260);
    const bend = ramp(t, tY - .2, tY + .9, E.io2), lay = ramp(t, tP - .3, tP + 1, E.io2), sit = ramp(t, tP + .4, tP + 1.6, E.io2);
    // küçük yatak (alçak tahta çerçeve)
    const BX0 = 1080, BX1 = 1480, BY = 730;
    ctx.fillStyle = '#5A4030'; ctx.fillRect(BX0, BY, BX1 - BX0, 26); ctx.fillStyle = '#4A3426'; for (const lx of [BX0 + 6, BX1 - 26]) ctx.fillRect(lx, BY + 20, 20, 820 - BY - 20);
    ctx.fillStyle = '#8A6A4A'; ctx.fillRect(BX0 - 4, BY - 6, BX1 - BX0 + 8, 10);
    // post: annenin elinde → yatakta (kabarık krem yün; yuvarlak kenarlar)
    const fleece = (c, x, y, w, h) => { c.fillStyle = '#E6D8B8'; c.beginPath(); spline(c, [[x - w / 2, y], [x - w / 2 + 10, y - h], [x - w / 4, y - h - 6], [x, y - h + 2], [x + w / 4, y - h - 5], [x + w / 2 - 8, y - h], [x + w / 2, y]], true, .8); c.fill(); c.strokeStyle = '#C8B68E'; c.lineWidth = 2; for (let i = 0; i < 6; i++) { const px = x - w / 2 + 20 + i * (w - 40) / 5; c.beginPath(); c.moveTo(px, y - h + 6); c.quadraticCurveTo(px + 6, y - h / 2, px, y - 4); c.stroke(); } };
    const fM = O.stand(ctx, 600, 820, 7.2, 1, LK.MOTHER, { seed: 51, torso: .05 + .32 * bend, neck: .1 + .2 * bend, head: .1 + .1 * bend, hN: [10, 16], hF: [8, 17] });
    figure(ctx, fM);
    // post annenin kollarında (lay < .5) ya da yatakta
    const held = lerp2([fM.ik.hN[0] + 10, fM.ik.hN[1] + 10], [(BX0 + BX1) / 2 + 60, BY - 2], E.io2(lay));
    fleece(ctx, held[0], held[1], lerp(150, 300, lay), lerp(30, 22, lay));
    // çocuk: yatağın yanında ayakta → postun üstüne oturur (bacaklar yataktan sarkar)
    const cs = 4.4, cx = lerp(1460, 1330, sit);
    const fC = { x: cx, y: lerp(820 - 3 - 44.6 * cs, BY - 26 - 4 * cs, sit), s: cs, dir: -1, sty: STY, lk: LK.CHILD, seed: 44, idle: .6,
      p: { torso: lerp(.04, .1, sit), neck: .1, head: .08, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [lerp(cx - 5 * cs, cx - 21 * cs, sit), 817, 0], fF: [lerp(cx + 5 * cs, cx - 17 * cs, sit), 817, 0] } };
    { const sh = O.shoulderOf(ctx, fC); fC.ik.hN = [sh[0] - 4 * cs, sh[1] + 24 * cs - 6 * cs * sit]; fC.ik.hF = [sh[0] + 3 * cs, sh[1] + 22 * cs - 4 * cs * sit]; }
    figure(ctx, fC);
  });

  // P011 · orta · B03 · Yıllar sonra: genç Marcus (ince sakal) ve yaşlı hoca (adsız), arkada rulo dolabı.
  //   B03@armağan: rulo el değiştirir (iki el rulonun iki ucunda; eller değmez) · B03@Epiktetos: rulo Marcus'un ellerinde açılır (okunmaz Yunanca satır izleri). Kollar bükük.
  plan('P011', (ctx, st) => {
    const t = st.t, u = st.p, tA = PE('P011', 0), tE = PE('P011', 1);
    baseT(ctx); camAt(ctx, lerp(950, 980, E.sine(u)), lerp(560, 545, E.sine(u)), lerp(1.12, 1.18, E.sine(u)));
    room(ctx, 'R11', { dado: 720, base: 860, top: 100, phase: 300, mod: [['ochre', 420], ['vista', 140], ['red', 420], ['vista', 140]], gx: 900, gy: 500, ga: .4 });
    // rulo dolabı (armarium): yalnız yatay raflar, rulolar yığın (ızgara gözü yok: haç okunmasın)
    ctx.fillStyle = '#5A4030'; ctx.fillRect(230, 330, 330, 530); ctx.fillStyle = '#7A5A40'; ctx.fillRect(218, 318, 354, 20);
    for (let sh = 0; sh < 4; sh++) { const yy = 400 + sh * 120; ctx.fillStyle = '#3E2C20'; ctx.fillRect(244, yy + 52, 302, 10); const r = rng(110 + sh);
      for (let i = 0; i < 7; i++) MAR.rollSide(ctx, 290 + i * 38 + r() * 6, yy + 34 - (i % 2) * 14 - r() * 6, 74 + r() * 20, 9 + r() * 3, (r() - .5) * .15 + PI / 2 * 0, r() < .5 ? '#E2CC94' : '#D6BC86'); }
    const give = ramp(t, tA - .3, tA + 1, E.io2), back = ramp(t, tA + 1.1, tA + 2.2, E.io2), open = ramp(t, tE - .2, tE + 1.2, E.io2);
    const s = 6.6;
    const fH = O.stand(ctx, 700, 860, s, 1, LK.HOCA, { seed: 61, torso: .08 + .06 * give * (1 - back), neck: .1, head: .12, hN: [lerp(9, 15, give * (1 - back)), lerp(18, 16, give)], hF: [lerp(7, 4, back), lerp(19, 24, back)] });
    // Marcus: elleri önce aşağıda, 'armağan'da rulonun öbür ucuna; sonra iki eliyle tutar ve açar
    const fM = O.stand(ctx, 1170, 860, s, -1, LK.YOUNG, { seed: 62, torso: .06, neck: .12, head: .18 + .08 * open, hN: [lerp(3, 14, give), lerp(25, 16, give)], hF: [lerp(-2, 9, back), lerp(25, 17, back)] });
    // rulo: hocanın göğsünde → iki elin arasında → Marcus'ta (iki uç ayrılıp açılır)
    const hH = fH.ik.hN, hM = fM.ik.hN, hM2 = fM.ik.hF;
    figure(ctx, fH); figure(ctx, fM);
    let a, b;
    if (back < 1) { a = [hH[0] + 10, hH[1] - 2]; b = [lerp(hH[0] + 150, hM[0] - 10, give), lerp(hH[1] - 2, hM[1] - 2, give)]; if (back > 0) { a = lerp2(a, [hM2[0] + 10, hM2[1]], back); } }
    else { const mid = lerp2(hM, hM2, .5), half = lerp(60, 170, open); a = [mid[0] - half, mid[1]]; b = [mid[0] + half, mid[1]]; }
    // açık yaprak + iki sarılı uç
    const wpx = Math.abs(b[0] - a[0]);
    if (back >= 1 && open > 0) { ctx.fillStyle = '#EBDCB0'; ctx.fillRect(Math.min(a[0], b[0]), a[1] - 26, wpx, 52); ctx.strokeStyle = 'rgba(60,40,22,.45)'; ctx.lineWidth = 1.4;
      for (let i = 0; i < 7; i++) { const yy = a[1] - 18 + i * 6; ctx.beginPath(); ctx.moveTo(Math.min(a[0], b[0]) + 14, yy); ctx.lineTo(Math.min(a[0], b[0]) + 14 + (wpx - 28) * (.6 + .4 * hash(i)), yy); ctx.stroke(); } }
    for (const q of (back >= 1 ? [a, b] : [lerp2(a, b, .5)])) { ctx.save(); ctx.translate(q[0], q[1]); if (back < 1) { ctx.rotate(Math.atan2(b[1] - a[1], b[0] - a[0])); ctx.fillStyle = '#E2CC94'; ctx.fillRect(-wpx / 2 - 8, -11, wpx + 16, 22); ctx.fillStyle = 'rgba(110,80,40,.35)'; ctx.fillRect(-wpx / 2 - 8, 4, wpx + 16, 7); } else { ctx.fillStyle = '#D6BC86'; ctx.fillRect(-11, -34, 22, 68); ctx.fillStyle = 'rgba(110,80,40,.35)'; ctx.fillRect(4, -34, 7, 68); } ctx.restore(); }
  });

  // P013 · geniş · B05 · Saray: yaşlı imparator (adsız, sakallı) sandalyede; önünde genç Marcus; arkada fresk duvar. Taç koyma ve kutsama jesti yok.
  //   B05@varisleri: imparator başını Marcus'a çevirir (bakışı yerden Marcus'a kalkar) · B05@korkuyor: Marcus bir adım geri çekilir, başını eğer. Künye HA 5.3–6
  plan('P013', (ctx, st) => {
    const t = st.t, u = st.p, tV = PE('P013', 0), tK = PE('P013', 1);
    baseT(ctx); camAt(ctx, lerp(960, 990, E.sine(u)), lerp(540, 550, E.sine(u)), lerp(.98, 1.03, E.sine(u)));
    room(ctx, 'R13', { dado: 760, base: 880, top: 110, phase: -200, mod: [['red', 560], ['vista', 170], ['red', 560], ['ochre', 220]], gx: 1100, gy: 600, ga: .4 });
    const look = ramp(t, tV - .2, tV + .9, E.io2), step = ramp(t, tK - .2, tK + .9, E.io2);
    chair(ctx, 1320, 880, 200, 190, -1, 200);
    const fE = seat(ctx, 1300, 880, 190, 6.4, -1, LK.EMP, { seed: 71, torso: .08, neck: .2 - .22 * look, head: .22 - .2 * look });
    figure(ctx, fE);
    const s = 6.4, x = lerp(860, 770, step);
    const fM = O.stand(ctx, x, 880, s, 1, LK.YOUNG, { seed: 62, torso: .05 + .06 * step, neck: .05 + .22 * step, head: .02 + .25 * step, fN: 5 - 9 * Math.sin(step * PI), fF: 5 + 6 * Math.sin(step * PI), hN: [2, 25], hF: [-1, 26] });
    figure(ctx, fM);
    // arka planda uzak bir görevli (dağınık, değmez)
    const fG = O.stand(ctx, 1720, 880, 5.2, -1, LK.MAN2, { seed: 73, idle: .8, hN: [2, 26], hF: [-2, 26] });
    figure(ctx, fG);
  }, { over: (ctx, st) => kunye(ctx, 'HA, Marcus 5.3–6', st.lt, st.d) });

  // P014 · orta · B06 · 161: Marcus (dolgun sakal) sandalyede; defne çelengi kendi elinde, başına koyar; yerde kaba pelerin katlı.
  //   B06@161: el çelengi başına götürür (kol bükük, dirsek yanda; düz uzanmaz) · B06@çocuk: kamera yerdeki katlı pelerine iner
  plan('P014', (ctx, st) => {
    const t = st.t, u = st.p, t1 = PE('P014', 0), tC = PE('P014', 1);
    const down = ramp(t, tC - .4, tC + 2.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(930, 1180, down), lerp(520, 790, down), lerp(1.15, 1.8, down) + .02 * E.sine(u));
    room(ctx, 'R13', { dado: 760, base: 880, top: 110, phase: -200, mod: [['red', 560], ['vista', 170], ['red', 560], ['ochre', 220]], gx: 1000, gy: 600, ga: .45 });
    chair(ctx, 860, 880, 210, 190, 1, 210);
    const put = ramp(t, t1 - .3, t1 + 1.4, E.io2), off = ramp(t, t1 + 1.6, t1 + 2.4, E.io2);
    // K4 (Fable ortak düşüş 1:02–1:19): 'güçlü'de baş yerdeki pelerine eğilir; plan ortasındaki 6 sn'lik durgunluk kırılır
    const tG = Wd('B06', 'güçlü'), look = ramp(t, tG - .2, tG + 1.1, E.io2);
    const s = 6.6;
    const fM = seat(ctx, 880, 880, 190, s, 1, MAR.LK_MAR, { seed: 17, torso: .04 + .02 * look, neck: .04 + .05 * put * (1 - off) + .14 * look, head: .22 * look });
    const head = (() => { const { J, M } = joints(ctx, fM); return headPt(ctx, J, M, [0, -12.4]); })();
    const lap = [fM._kn[0] - 6 * s, fM._kn[1] - 6 * s];
    const wPos = put < 1 ? lerp2(lap, head, E.io2(put)) : head;
    // yakın el çelengi tutar: kucaktan başa (dirsek dışarı), sonra kucağa iner
    fM.ik.hN = lerp2(lerp2([lap[0] + 4 * s, lap[1] + 2 * s], [head[0] - 2 * s, head[1] + 3 * s], E.io2(Math.min(1, put * 1.05))), [lap[0] + 2 * s, lap[1] + 4 * s], off);
    figure(ctx, fM);
    wreath(ctx, wPos[0] - 1.5 * s * (put >= 1 ? 1 : 0), wPos[1] + (put >= 1 ? 1.5 * s : 0), s * lerp(.9, 1, put), lerp(.5, -.08, put));
    foldedCloak(ctx, 1260, 900, 1);
  });

  // P015 · yakın · C01 · Saray terası: Marcus (profil, yakın), elinde rulo; arkada kent. C01@felsefe: rüzgâr ruloyu elinden kaydırır, Marcus başını kaldırıp kente döner.
  function city(ctx, t) {
    const g = ctx.createLinearGradient(0, 0, 0, 760); g.addColorStop(0, '#B8C6C6'); g.addColorStop(1, '#E8D8B4'); ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1300);
    const r = rng(131); ctx.fillStyle = 'rgba(246,240,226,.55)'; for (let i = 0; i < 6; i++) { const cx = ((r() * 2400 + t * 10) % 2400) - 300; ctx.beginPath(); ctx.ellipse(cx, 120 + r() * 200, 160, 14, 0, 0, TAU); ctx.fill(); }
    ctx.fillStyle = '#A9AE94'; ctx.beginPath(); spline(ctx, [[-400, 560], [200, 470], [700, 520], [1200, 450], [1700, 500], [2300, 470]], false, .8); ctx.lineTo(2300, 800); ctx.lineTo(-400, 800); ctx.fill();
    // damlar ve tapınaklar: krem duvar, kırmızı dam üçgenleri (alçak), sütun çizgileri
    for (let i = 0; i < 40; i++) { const x = -300 + r() * 2500, y = 560 + r() * 160, w = 60 + r() * 120, h = 40 + r() * 60;
      ctx.fillStyle = mixCol('#E6D6B2', '#C9B48C', r()); ctx.fillRect(x, y - h, w, h + 200);
      ctx.fillStyle = mixCol(FR.redD, FR.red, r()); ctx.beginPath(); ctx.moveTo(x - 6, y - h); ctx.lineTo(x + w / 2, y - h - 18); ctx.lineTo(x + w + 6, y - h); ctx.fill(); }
    for (const [x, y, w] of [[260, 600, 230], [1300, 590, 280]]) { ctx.fillStyle = '#EDE1C6'; ctx.fillRect(x, y - 120, w, 120); ctx.fillStyle = FR.ochreD; for (let k = 0; k < 6; k++) ctx.fillRect(x + 12 + k * (w - 30) / 5, y - 112, 8, 106); ctx.fillStyle = '#EDE1C6'; ctx.beginPath(); ctx.moveTo(x - 10, y - 120); ctx.lineTo(x + w / 2, y - 160); ctx.lineTo(x + w + 10, y - 120); ctx.fill(); }
  }
  plan('P015', (ctx, st) => {
    const t = st.t, u = st.p, tF = PE('P015', 0);
    baseT(ctx); camAt(ctx, lerp(900, 920, E.sine(u)), lerp(470, 460, E.sine(u)), lerp(1.55, 1.62, E.sine(u)));
    city(ctx, t);
    // teras korkuluğu: dolu alçak duvar (parmaklık ızgarası yok)
    MAR.brushRect(ctx, -400, 760, 2800, 500, '#E2D2AC', 141, { dens: .5 }); MAR.brushLine(ctx, [-400, 760], [2400, 760], FR.ochreD, 8, 142);
    const slip = ramp(t, tF - .1, tF + 1.6, E.in2), look = ramp(t, tF + .1, tF + 1.4, E.io2);
    const s = 10.5, fM = O.stand(ctx, 740, 1260, s, 1, MAR.LK_MAR, { seed: 17, torso: .04, neck: lerp(.22, -.04, look), head: lerp(.25, -.08, look), hN: [lerp(12, 10, look), lerp(15, 20, look)], hF: [lerp(8, 3, look), lerp(16, 24, look)], handN: 'fist' });
    // rüzgâr: pelerin kenarı dalgalanır (figür canlılığı) + savrulan iki yaprak
    figure(ctx, fM);
    const h = fM.ik.hN, rp = [lerp(h[0] + 40, h[0] + 900, slip), lerp(h[1] - 4, h[1] + 240, slip * slip) + Math.sin(slip * 9) * 20 * slip];
    if (slip < 1) { ctx.save(); ctx.translate(rp[0], rp[1]); ctx.rotate(slip * 4.5 + .1); ctx.fillStyle = '#E2CC94'; ctx.fillRect(-90, -13, 180, 26); ctx.fillStyle = 'rgba(110,80,40,.35)'; ctx.fillRect(-90, 5, 180, 8); ctx.restore(); }
    ctx.fillStyle = FR.greenD; for (let i = 0; i < 3; i++) { const k = ((t - tF) * .5 + i * .33) % 1; if (t < tF - .5) continue; const lx = lerp(500, 1900, k), ly = 300 + i * 120 + Math.sin(k * 12 + i) * 40; ctx.beginPath(); ctx.ellipse(lx, ly, 10, 4, k * 8, 0, TAU); ctx.fill(); }
  });

  // P016 · orta · C02 · Roma sokağı uzaktan (fresk panosu): kapılar birer birer kapanır; örtülü yük taşıyan araba yavaşça geçer (beden görünmez, örtü düz). Künye HA 13.3
  //   C02@salgın: kapılar sırayla kapanır · C02@arabalarla: araba (dolu tekerlek, parmaksız) bir adamın çekişiyle geçer
  const STREET_G = groundOf(x => 860);
  plan('P016', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P016', 0), tA = PE('P016', 1);
    baseT(ctx); camAt(ctx, lerp(940, 980, E.sine(u)), lerp(540, 550, E.sine(u)), lerp(1.04, 1.1, E.sine(u)));
    O.panel(ctx, 70, 50, 1850, 1000, c => {
      const g = c.createLinearGradient(0, 50, 0, 400); g.addColorStop(0, '#BCC6C0'); g.addColorStop(1, '#E4D6B4'); c.fillStyle = g; c.fillRect(0, 0, 1920, 1080);
      // ev cepheleri (krem/okra), kapılar
      const fronts = [[60, 300, 330], [390, 250, 300], [690, 320, 320], [1010, 270, 300], [1310, 300, 340], [1650, 260, 300]];
      fronts.forEach(([x, y, w], i) => { MAR.brushRect(c, x, y, w, 900 - y, i % 2 ? '#E6D6B2' : '#DCC496', 160 + i, { dens: .4 }); c.fillStyle = FR.redD; c.beginPath(); c.moveTo(x - 8, y); c.lineTo(x + w / 2, y - 40); c.lineTo(x + w + 8, y); c.fill(); });
      fronts.forEach(([x, y, w], i) => { const dx = x + w / 2 - 50, close = ramp(t, tS - .2 + i * .45, tS + .4 + i * .45, E.io2);
        c.fillStyle = '#6E5A48'; c.fillRect(dx, 720, 100, 140); // içerisi
        c.fillStyle = '#7A5638'; c.fillRect(dx, 720, 100 * lerp(.15, 1, close), 140); c.strokeStyle = '#4A3426'; c.lineWidth = 3; c.strokeRect(dx, 720, 100 * lerp(.15, 1, close), 140);
        c.fillStyle = FR.ochreD; c.fillRect(dx - 8, 712, 116, 10); });
      // sokak taşı
      MAR.brushRect(c, -50, 860, 2100, 300, '#CDB58A', 170, { dens: .5 });
      // araba: düz örtülü sandık (kenarları dik, üstü düz), dolu tekerlek; çeken adam önde yürür
      const ax = lerp(-200, 1500, ramp(t, tA - 1.2, st.end + 3, E.lin));
      c.fillStyle = '#4A3426'; c.fillRect(ax - 150, 790, 300, 40); // kasa
      c.fillStyle = '#8E8070'; c.beginPath(); c.moveTo(ax - 160, 792); c.lineTo(ax - 150, 742); c.lineTo(ax + 150, 742); c.lineTo(ax + 160, 792); c.closePath(); c.fill(); // örtü: düz
      c.strokeStyle = '#6A5E50'; c.lineWidth = 3; c.beginPath(); c.moveTo(ax - 80, 744); c.lineTo(ax - 84, 792); c.moveTo(ax + 70, 744); c.lineTo(ax + 74, 792); c.stroke(); // bağ ipleri
      const wr = ax * .02; c.fillStyle = '#3A2A20'; c.beginPath(); c.arc(ax, 828, 34, 0, TAU); c.fill(); c.fillStyle = '#5A4434'; c.beginPath(); c.arc(ax + Math.cos(wr) * 14, 828 + Math.sin(wr) * 14, 5, 0, TAU); c.fill(); // tek göbek izi (dönüyor; parmak yok)
      c.strokeStyle = '#4A3426'; c.lineWidth = 6; c.beginPath(); c.moveTo(ax + 150, 806); c.lineTo(ax + 250, 800); c.stroke(); // ok
      walkScene(c, null, ax + 275, 2.0, t, 1, { ground: STREET_G, noCam: true, sty: STY, stripe: 0, lk: LK.MAN1, lean: .2, ik: { hN: [ax + 252, 800], hF: [ax + 248, 802] }, p: { handN: 'fist', handF: 'fist', head: .15 } });
    });
  }, { over: (ctx, st) => kunye(ctx, 'HA, Marcus 13.3', st.lt, st.d) });

  // P018 · orta · C04 · Meydan: masalarda saray eşyaları (vazo, sönük kandil, süs kutusu); alıcılar sırasız; Marcus kenarda. Künye HA 17.4
  //   C04@vergi: hazine sandığı açılır, boş · C04@süslerini: bir alıcı kolyeyi kaldırır (kol bükük) · C04@satışa: Marcus başını çevirir (geri döner)
  plan('P018', (ctx, st) => {
    const t = st.t, u = st.p, tV = PE('P018', 0), tS = PE('P018', 1), tSa = PE('P018', 2);
    baseT(ctx); camAt(ctx, lerp(960, 1000, E.sine(u)), lerp(550, 560, E.sine(u)), lerp(1.06, 1.12, E.sine(u)));
    // revak: krem gök, okra sütunlar, kırmızı saçak
    const g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, '#BCC6C0'); g.addColorStop(1, '#E8D8B4'); ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1300);
    MAR.brushRect(ctx, -300, 120, 2600, 60, FR.redD, 181, { dens: .4 }); MAR.vineFrieze(ctx, -300, 2300, 180, 46, 182);
    for (let x = -120; x < 2200; x += 260) { MAR.brushRect(ctx, x - 22, 226, 44, 640, '#E6D6B2', 183 + x, { dens: .3 }); ctx.fillStyle = FR.ochreD; ctx.fillRect(x - 30, 220, 60, 14); }
    MAR.brushRect(ctx, -400, 860, 2800, 400, FR.floor, 184, { dens: .4 });
    // hazine sandığı (sol, Marcus'un önünde): kapak açılır, içi boş
    const op = ramp(t, tV - .2, tV + .8, E.io2), CX = 560, CY = 860;
    ctx.fillStyle = '#5A3E2A'; ctx.fillRect(CX - 90, CY - 90, 180, 90); ctx.fillStyle = '#3A2A1E'; ctx.fillRect(CX - 80, CY - 92, 160, 10 + 6 * op);
    ctx.strokeStyle = '#8C6418'; ctx.lineWidth = 4; ctx.strokeRect(CX - 90, CY - 90, 180, 90);
    ctx.save(); ctx.translate(CX - 90, CY - 90); ctx.rotate(-op * 1.9); ctx.fillStyle = '#6A4A32'; ctx.fillRect(0, -16, 180, 16); ctx.restore();
    // masalar ve eşyalar
    const table = (x0, x1, y) => { ctx.fillStyle = '#8A6A4A'; ctx.fillRect(x0, y, x1 - x0, 14); ctx.fillStyle = '#5A4030'; ctx.fillRect(x0 + 10, y + 14, 14, 860 - y - 14); ctx.fillRect(x1 - 24, y + 14, 14, 860 - y - 14); };
    table(900, 1260, 700); table(1380, 1760, 690);
    // vazo (amfora), sönük kandil, kutu, ayna; ikinci masada kumaş ve küçük kutular
    ctx.fillStyle = '#8A5634'; ctx.beginPath(); spline(ctx, [[950, 700], [935, 650], [948, 600], [962, 580], [976, 600], [990, 650], [975, 700]], true, .8); ctx.fill();
    MAR.oilLamp(ctx, 1060, 692, .8, t, { br: 0 });
    ctx.fillStyle = '#6A4A32'; ctx.fillRect(1150, 664, 80, 36); ctx.fillStyle = '#8C6418'; ctx.fillRect(1150, 664, 80, 6);
    ctx.fillStyle = '#7F8C63'; ctx.beginPath(); ctx.moveTo(1400, 690); ctx.quadraticCurveTo(1480, 640, 1560, 690); ctx.fill();
    ctx.fillStyle = '#5A3E2A'; ctx.fillRect(1600, 660, 60, 30); ctx.fillRect(1680, 668, 50, 22);
    // alıcılar: dağınık, farklı yönler
    const lift = ramp(t, tS - .2, tS + .8, E.io2);
    const fB1 = O.stand(ctx, 1300, 880, 5.6, -1, LK.WOMAN, { seed: 81, neck: .1 - .2 * lift, head: .12 - .15 * lift, hN: [lerp(10, 8, lift), lerp(16, -2, lift)], hF: [6, 20], handN: 'fist' });
    figure(ctx, fB1);
    { const h = fB1.ik.hN; ctx.strokeStyle = '#8C6418'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(h[0], h[1] + 4); ctx.quadraticCurveTo(h[0] - 8, h[1] + lerp(10, 40, lift), h[0] + 2, h[1] + lerp(14, 52, lift)); ctx.quadraticCurveTo(h[0] + 12, h[1] + lerp(10, 40, lift), h[0] + 4, h[1] + 4); ctx.stroke(); }
    figure(ctx, O.stand(ctx, 1840, 880, 5.4, -1, LK.MAN2, { seed: 82, idle: .8, hN: [4, 24], hF: [-1, 26] }));
    figure(ctx, O.stand(ctx, 990, 880, 5.0, 1, LK.MAN1, { seed: 83, idle: .8, neck: .15, head: .2, hN: [9, 15], hF: [6, 18] }));
    // Marcus kenarda (sol): satışa bakar, 'satışa'da başını çevirir (dönüp sola bakar: yön değişimi kısa bir daralmayla)
    const turn = ramp(t, tSa - .1, tSa + .45, E.io2), sx = Math.cos(turn * PI);
    ctx.save(); ctx.translate(330, 0); ctx.scale(Math.abs(sx) < .12 ? .12 * Math.sign(sx || 1) : sx, 1); ctx.translate(-330, 0);
    figure(ctx, O.stand(ctx, 330, 880, 6.0, 1, MAR.LK_MAR, { seed: 17, neck: .08 + .1 * turn, head: .05 + .1 * turn, hN: [3, 24], hF: [-1, 25] }));
    ctx.restore();
  }, { over: (ctx, st) => kunye(ctx, 'HA, Marcus 17.4', st.lt, st.d) });

  // P031 · geniş · C16 · Saray bahçesi (bahçe freski): küçük çocuk siluetleri birer birer solar (mezar, tabut yok); biri kalır ve büyür: genç Commodus.
  //   C16@kaybetti: siluetler solar · C16@Commodus: kalan çocuk büyür (sakalsız, kısa düz saç)
  plan('P031', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P031', 0), tC = PE('P031', 1);
    baseT(ctx); camAt(ctx, lerp(950, 990, E.sine(u)), lerp(540, 530, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
    // bahçe freski: soluk mavi gök, çit, ağaçlar, kuşlar yok; yeşil-okra
    const g = ctx.createLinearGradient(0, 0, 0, 800); g.addColorStop(0, '#B4C2BC'); g.addColorStop(1, '#D8D4B4'); ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1600);
    for (const [x, h, c] of [[160, 520, '#46523A'], [520, 420, '#55603F'], [1420, 480, '#4E5A3E'], [1780, 540, '#46523A']]) MAR.cypressF(ctx, x, 800, h, c);
    MAR.dabs(ctx, 980, 640, 520, 120, '#7F8C63', 120, 191, .9); MAR.dabs(ctx, 980, 700, 700, 60, '#6E7A55', 90, 192);
    // alçak kafes çit: yalnız çapraz değil, dikey çıtalar + tek üst kuşak değil: kalın kemerli dal örgüsü
    ctx.strokeStyle = '#A88C5A'; ctx.lineWidth = 5; for (let x = -200; x < 2200; x += 90) { ctx.beginPath(); ctx.moveTo(x, 800); ctx.quadraticCurveTo(x + 45, 730, x + 90, 800); ctx.stroke(); }
    MAR.brushRect(ctx, -400, 800, 2800, 500, '#C8B888', 193, { dens: .4 });
    MAR.dabs(ctx, 980, 830, 900, 20, 'rgba(110,122,85,.5)', 80, 194);
    // çocuklar: farklı boy, yön ve aralık; biri oturur (sıra yok)
    const kids = [[420, 3.0, 1, 0], [640, 3.3, -1, 1], [860, 2.6, 1, 2], [1200, 3.4, -1, 3], [1420, 2.8, 1, 4], [1620, 3.1, -1, 5]];
    const keep = 3; // kalan: 1200
    kids.forEach(([x, s, d, i]) => {
      const fade = i === keep ? 0 : ramp(t, tK - .4 + [0, 2, 4, 0, 1, 3][i] * .35, tK + .5 + [0, 2, 4, 0, 1, 3][i] * .35, E.io2);
      if (fade >= 1) return;
      if (i === keep) return;
      ctx.save(); ctx.globalAlpha = 1 - fade;
      figure(ctx, O.stand(ctx, x, 860 + (i % 2) * 14, s, d, { ...LK.CHILD, headS: 1.2 }, { seed: 100 + i, idle: .9, neck: .08, head: (i % 3) * .08, hN: [3 + (i % 2) * 5, 22], hF: [-1, 24], alpha: 1 - fade }));
      ctx.restore();
    });
    // kalan çocuk büyür: ölçek ve oran (headS) genç adama, görünüm 'Commodus'ta değişir
    const gr = ramp(t, tC - .3, tC + 2.2, E.io2), s = lerp(3.4, 6.4, gr);
    const lk = gr < .55 ? { ...LK.CHILD, headS: lerp(1.2, 1.05, gr / .55) } : LK.COMM;
    figure(ctx, O.stand(ctx, 1200, 874, s, -1, lk, { seed: 103, idle: .6, neck: .06, head: .04, hN: [3, 24], hF: [-1, 25] }));
  });
})();
