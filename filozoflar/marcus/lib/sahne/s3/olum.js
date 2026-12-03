// OLUM seti, SAHİP-3: P059, P060, P061, P062. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
// Ölüm döşeği: zemin açık, ağızlar düz, ölüm güzellenmez (ışık hüzmesi yok, yüz yakın planda örtülmez); örtü göğüsten dizin altına (kefen okunmasın);
// nöbetçinin kolu bükük, tablet göğsün önünde; kandil başın arkasında değil (hale yok); doğan güneş başın arkasında değil.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const F = MAR.FR, FL = 900, EAVE = 360, DOOR = [1380, 1780], BED = { x0: 250, x1: 1010, y: 792 };
  // çadır, kış: kapı aralığında karlı ova; dawn 0..1 sabah ışığı (soğuk), snow 0..1 kar
  const tent = (ctx, t, o = {}) => {
    MAR.tentInterior(ctx, t, { FL, eave: EAVE, door: DOOR, gust: o.gust || 0, mat: [380, 1240] });
    const top = EAVE - 10, [d0, d1] = DOOR, dw = o.dawn || 0;
    ctx.save(); ctx.beginPath(); ctx.moveTo(d0, FL); ctx.lineTo(d0 + 40, top); ctx.lineTo(d1 - 40, top); ctx.lineTo(d1, FL); ctx.closePath(); ctx.clip();
    const g = ctx.createLinearGradient(0, top, 0, FL); g.addColorStop(0, mixCol('#8E93A6', '#AFC0CF', dw)); g.addColorStop(.5, mixCol('#B4B2B4', '#E8D8CC', dw)); g.addColorStop(1, '#D8D6CE'); ctx.fillStyle = g; ctx.fillRect(d0, top, d1 - d0, FL - top);
    if (dw > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, d0 + 70, top + 300, 300, `rgba(255,236,214,${(.32 * dw).toFixed(3)})`); ctx.restore(); } // ufuk aydınlığı: sol alt köşede, kapı kanadının ardında (figürün başının arkasında değil)
    ctx.fillStyle = '#7E8478'; ctx.beginPath(); ctx.moveTo(d0, top + 250); for (let x = d0; x <= d1; x += 18) ctx.lineTo(x, top + 238 - Math.abs(noise1(x * .05, 7)) * 22); ctx.lineTo(d1, top + 270); ctx.lineTo(d0, top + 270); ctx.fill();
    ctx.fillStyle = '#E6E4DC'; ctx.fillRect(d0, top + 268, d1 - d0, FL - top); // karlı zemin
    ctx.fillStyle = 'rgba(160,165,170,.45)'; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.ellipse(d0 + 60 + i * 110, top + 300 + i * 40, 90, 8, 0, 0, TAU); ctx.fill(); }
    if (o.snow > 0) { const r = rng(59); ctx.fillStyle = `rgba(250,250,246,${(.9 * o.snow).toFixed(3)})`;
      for (let i = 0; i < 60; i++) { const x = d0 + r() * (d1 - d0) + Math.sin(t * 1.3 + i) * 12, y = top + ((r() * 600 + t * (40 + r() * 30)) % (FL - top)); ctx.beginPath(); ctx.arc(x, y, 2.5 + r() * 2.5, 0, TAU); ctx.fill(); } }
    ctx.restore();
    // kapıdan giren soğuk ışık zeminde (dawn): kama
    if (o.beam > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(225,235,245,${(.55 * o.beam).toFixed(3)})`; ctx.beginPath(); ctx.moveTo(d0, FL); ctx.lineTo(d1, FL); ctx.lineTo(d1 - 200, FL + 200); ctx.lineTo(d0 - 520, FL + 200); ctx.closePath(); ctx.fill(); ctx.restore(); }
  };
  // Marcus yatakta: baş solda yastıkta, örtü göğüste, yakın kol örtünün üstünde. o: {up, p}
  const bedMarcus = (ctx, t, o = {}) => {
    O.bed(ctx, BED.x0, BED.x1, BED.y, { pillow: 96, ph: 84, pr: 58, leg: FL - BED.y - 18 });
    const f = O.lying({ x: BED.x0 + 330, y: BED.y - 66, s: 6.2, dir: 1, sty: MAR.STY_FR, lk: { ...MAR.LK_MAR, earHidden: true }, seed: 591, idle: .25 }, { up: (o.up || 0) - .25, sit: -.38, p: { hipF: 1.5, knF: .2, hipN: 1.75, knN: .55, ankN: .1, blink: o.blink, ...(o.p || {}) } });
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder);
    f.ik = { hF: [sh[0] + 70, sh[1] + 40], hN: [sh[0] + 120, sh[1] + 34] }; // yakın el örtünün üstünde, karnın üstünde dinlenir
    figure(ctx, f); O.blanket(ctx, f, '#6A4A32')  /* K4 (Fable [1]): yeşil örtü sanduka örtüsü okunuyordu */; O.armOver(ctx, f, 'N');
    return f;
  };
  // kandil taburesi (yatağın ayak ucunda; başın arkasında değil)
  const lampStool = (ctx, t, k) => { MAR.stool(ctx, 1160, FL, 120, 150); O.lamp(ctx, 1140, FL - 168, 1.2, t, k, { R: 200 }); };
  const warmK = (ctx, k) => { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1200, 700, 760, `rgba(255,214,150,${(.1 + .3 * k).toFixed(3)})`); ctx.restore(); };
  const dimRoom = (ctx, a) => { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(40,34,40,${a.toFixed(3)})`; ctx.fillRect(0, 0, CW, CH); ctx.restore(); };

  // P059 · orta · F06 · Çadır, kış; Marcus yatakta, örtü göğüste
  //   F06@Mart: kar taneleri kapı aralığında. F06@hastalanıyor: kandil kısılır (oda biraz kararır; zemin açık kalır)
  plan('P059', (ctx, st) => {
    const t = st.t, tM = PE('P059', 0), tH = PE('P059', 1), dim = ramp(t, tH - .1, tH + 1.4, E.io2);
    baseT(ctx); camAt(ctx, lerp(940, 900, E.sine(st.p)), lerp(600, 610, E.sine(st.p)), lerp(1.04, 1.1, E.sine(st.p)));
    tent(ctx, t, { snow: ramp(t, tM - .3, tM + 1, E.io2), gust: .15 });
    warmK(ctx, 1 - .6 * dim);
    bedMarcus(ctx, t, { p: { blink: .6 } });
    lampStool(ctx, t, lerp(1, .5, dim));
    dimRoom(ctx, .1 * dim);
  });

  // P060 · geniş · F07 · Nöbetçi subay kapıda tablet ile parola sorar
  //   (ara) 'nöbetçi'de subay kapıda belirir (kanat açılır). F07@parolasını: subay bir adım öne; kol bükük, tablet göğsün önünde.
  const officer = (ctx, t, step, o = {}) => {
    const s = 5.6, a = clamp(step * 1.6), b = clamp(step * 1.6 - .6), lift = q => Math.sin(PI * q) * 16, x = 1600 - 90 * E.io2(step);
    const f = { x, y: FL - 48 * s + 4, s, dir: -1, sty: MAR.STY_FR, lk: O.LK_SOL, seed: 601, idle: .3, p: O.flat({ torso: .03 + .05 * Math.sin(PI * step), handN: 'fist', head: o.head || 0 }),
      ik: { fN: [lerp(1585, 1495, E.io2(a)), FL - 3 - lift(a), 0], fF: [lerp(1615, 1525, E.io2(b)), FL - 3 - lift(b), 0] } };
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip);
    f.ik.hN = [sh[0] - 7 * s, sh[1] + 13 * s]; f.ik.hF = [hip[0] + 2 * s, hip[1] + 8 * s]; // dirsek bükük: el göğüs hizasının altında
    figure(ctx, f); O.plume(ctx, f);
    const h = f.ik.hN; ctx.save(); ctx.translate(h[0] - 10, h[1] - 14); ctx.rotate(-.1);
    ctx.fillStyle = '#9C7A52'; ctx.strokeStyle = F.black; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.rect(-36, -40, 40, 54); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#6E5236'; ctx.fillRect(-31, -35, 30, 44); ctx.restore();
    ctx.fillStyle = MAR.STY_FR.fill; ctx.beginPath(); ctx.ellipse(h[0] - 6, h[1] - 2, 9, 8, 0, 0, TAU); ctx.fill();
  };
  plan('P060', (ctx, st) => {
    const t = st.t, tP = PE('P060', 0), tN = Wd('F07', 'nöbetçi');
    baseT(ctx); camAt(ctx, lerp(980, 1010, E.sine(st.p)), lerp(560, 570, E.sine(st.p)), lerp(.94, .98, E.sine(st.p)));
    tent(ctx, t, { snow: 1, gust: .35 * ramp(t, tN - .4, tN + .6, E.io2) * (1 - ramp(t, tN + .8, tN + 2)) });
    warmK(ctx, .5);
    bedMarcus(ctx, t, { up: .06 * ramp(t, tP, tP + 1, E.io2), p: { blink: .55 } });
    lampStool(ctx, t, .5);
    if (t > tN - .6) officer(ctx, t, ramp(t, tP - .2, tP + .9, E.lin), { head: .04 });
    dimRoom(ctx, .1);
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 72.34', st.lt, st.d) });

  // P061 · yakın · F08 · Marcus'un yüzü yastıkta (profil); konuşur
  //   F08@Doğan: göz kapağı kalkar (yarı). F08@batıyorum: göz kapağı iner; sonrası yarım saniye kıpırtısız (yalnız nefes). Ağız düz.
  plan('P061', (ctx, st) => {
    const t = st.t, tD = PE('P061', 0), tB = PE('P061', 1), tDi = Wd('F08', 'diyor');
    const open = ramp(t, tD - .3, tD + .4, E.io2) * (1 - ramp(t, tB, tB + .7, E.io2));
    baseT(ctx); camAt(ctx, lerp(400, 392, E.sine(st.p)), lerp(660, 664, E.sine(st.p)), lerp(3.6, 3.8, E.sine(st.p)));
    tent(ctx, t, { snow: 1 });
    warmK(ctx, .5);
    bedMarcus(ctx, t, { up: .05 * ramp(t, tDi - .2, tDi + .6, E.io2) * (1 - ramp(t, tB, tB + .9, E.io2)), p: { blink: lerp(.88, .3, open) } });
    dimRoom(ctx, .1);
  });

  // P062 · orta · F09 · Çadırın kapısında genç Commodus, arkasında gün doğuyor (soğuk sabah ışığı)
  //   F09@güneş: kapı aralığından ışık girer (zeminde soğuk kama). F09@Commodus: Commodus içeri adım atar.
  plan('P062', (ctx, st) => {
    const t = st.t, tG = PE('P062', 0), tC = PE('P062', 1), dawn = ramp(t, tG - .6, tG + 1, E.io2);
    baseT(ctx); camAt(ctx, lerp(1420, 1380, E.sine(st.p)), lerp(620, 630, E.sine(st.p)), lerp(1.45, 1.52, E.sine(st.p)));
    tent(ctx, t, { dawn: .3 + .7 * dawn, beam: dawn, snow: .4, gust: .2 });
    const step = ramp(t, tC - .3, tC + 1.3, E.lin), s = 5.4, a = clamp(step * 1.6), b = clamp(step * 1.6 - .6), lift = q => Math.sin(PI * q) * 15, x = 1640 - 110 * E.io2(step);
    const f = { x, y: FL - 48 * s + 4, s, dir: -1, sty: MAR.STY_FR, lk: O.LK_COM, seed: 621, idle: .3, p: O.flat({ torso: .02, neck: .02, head: -.03 }),
      ik: { fN: [lerp(1625, 1515, E.io2(a)), FL - 3 - lift(a), 0], fF: [lerp(1655, 1545, E.io2(b)), FL - 3 - lift(b), 0] } };
    O.hands(ctx, f, [3, 9], [-2, 10]);
    figure(ctx, f);
    // soğuk ışık figürün kenarında değil, zeminde; kandil yok (sönmüş)
  });
})();
