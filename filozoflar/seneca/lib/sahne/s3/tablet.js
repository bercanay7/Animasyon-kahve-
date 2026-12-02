// TABLET seti, SAHİP-3: P055, P062, P064, P069. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.*; SAHİP-3 ortakları: window.s3_ortak (banyo.js).
// Okunur yazı yalnız Seneca'nın elinden (SEN.tablet). Kâtiplerin ve Tacitus'un yazısı okunmaz çizgidir.
// Bu dosya ortaklara iki pano ressamı ekler (P068 TACITUS ve P069 kullanır): s3_ortak.pairLeft (zorba için yazan el), s3_ortak.pairRight (buhar).
'use strict';
(() => {
  // şapkalı harfli sözcük (Wd sorguyu düzleştirir, listeyi düzleştirmez): sözcük listesinde doğrudan önek araması
  const wHat = (id, pre) => { const x = (window.WORDS || []).find(w => w.id === id && w.w.startsWith(pre)); return x ? x.s : S(id); };
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR, STY = SEN.STY_FR;
  // SEN.writingHand'in yerel kopyası (önekli): kolluk rengi parametre. Tacitus'un eli mavi kolluklu (izleyici okuması: Seneca'nın eliyle karışıyordu).
  const s3tablet_writingHand = (ctx, tip, a, k, sleeve = '#4E3426') => {
    const TIP = [130, -9]; // tur 2: kalemin parmaktan taşan ucu kısa (gösterme çubuğu okunmasın)
    ctx.save(); ctx.translate(tip[0], tip[1]); ctx.rotate(a); ctx.scale(k, k);
    const flipY = Math.cos(a) < 0 ? -1 : 1; ctx.scale(1, flipY); ctx.translate(-TIP[0], -TIP[1]);
    const fill = SEN.STY_FR.fill, ol = '#120C09', ln = SEN.STY_FR.cut;
    const shape = (pts, f = fill) => { ctx.beginPath(); spline(ctx, pts, true, .8); ctx.fillStyle = f; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = ol; ctx.stroke(); };
    // ön kol (bilekten -x yönüne, kadraj dışına) ve üstüne sarkan toga kıvrımı
    shape([[6, -20], [-60, -26], [-420, -40], [-420, 46], [-60, 26], [6, 20]]);
    shape([[-150, -36], [-110, -44], [-70, -30], [-60, 6], [-90, 40], [-420, 60], [-420, -52], [-250, -50]], sleeve);
    ctx.strokeStyle = ln; ctx.lineWidth = 2; ctx.lineCap = 'round';
    for (const y0 of [-30, -8, 18]) { ctx.beginPath(); ctx.moveTo(-80, y0 * .7); ctx.quadraticCurveTo(-200, y0 + 6, -420, y0 * 1.3); ctx.stroke(); }
    // kalem (önce: parmaklar üstüne biner); arka ucu düz (silme ucu)
    ctx.strokeStyle = '#3E3A36'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-30, -44); ctx.lineTo(TIP[0], TIP[1]); ctx.stroke();
    ctx.save(); ctx.translate(-30, -44); ctx.rotate(Math.atan2(TIP[1] + 44, TIP[0] + 30)); ctx.fillStyle = '#3E3A36'; ctx.fillRect(-20, -8, 20, 16); ctx.restore();
    // kıvrık parmaklar (alt), avuç, işaret parmağı kalem boyunca, başparmak üstte
    for (const [x, y, r] of [[66, 14, 11], [54, 24, 11], [38, 28, 10]]) { ctx.beginPath(); ctx.ellipse(x, y, r * 1.25, r, .3, 0, TAU); ctx.fillStyle = fill; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = ol; ctx.stroke(); }
    shape([[0, -22], [30, -28], [58, -22], [70, -8], [66, 8], [44, 20], [12, 22], [-4, 8]]);
    // işaret parmağı kalemin üstüne kıvrılır (uzanıp göstermez: 'çubukla gösteren öğretmen' okunmasın); başparmak kalemin altında, kısa
    shape([[54, -24], [84, -26], [104, -20], [112, -12], [106, -6], [90, -10], [60, -8]]);
    shape([[34, -12], [64, -4], [92, -2], [100, 4], [90, 8], [62, 6], [36, 2]]);
    ctx.strokeStyle = ln; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(86, -24); ctx.quadraticCurveTo(90, -18, 88, -11); ctx.stroke();       // işaret parmağı eklemi
    ctx.beginPath(); ctx.moveTo(4, -10); ctx.quadraticCurveTo(10, 0, 4, 12); ctx.stroke();          // bilek
    ctx.beginPath(); ctx.moveTo(70, -2); ctx.quadraticCurveTo(74, 2, 72, 6); ctx.stroke();     // başparmak eklemi
    ctx.restore();
  };
  // ── iki pano (H04): sol, Seneca'nın kalemi (SEN.tablet bir katmana çizilir, panoya yerleşir); sağ, buhar ve içinde oturan yaşlı adamın gölgesi ──
  const pairLeft = (ctx, x, y, w, h, t, u, o = {}) => O.panel(ctx, x, y, w, h, c => O.memory(c, x, y, w, h, lx => SEN.tablet(lx, t, u, { times: o.times, t0: o.t0, cam: 'kanat', z: [1.55, 1.62], left: [] }), { sepia: false }));
  const pairRight = (ctx, x, y, w, h, t, k = .5) => O.panel(ctx, x, y, w, h, c => {
    SEN.brushRect(c, x - 10, y - 10, w + 20, h + 20, '#B9B2A0', 691, { dens: .5 });
    const s = h / 110, f = { x: x + w * .45, y: y + h * .52, s, dir: 1, lk: SEN.LK_SEN, seed: 72, still: true, extra: SEN.drape(SEN.LK_SEN.himCol), p: O.flat({ torso: .1, neck: .22, head: .18, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const { J, M } = joints(c, f), th = jointPt(c, M, lerp2(J.hip, J.LN.knee, .6)); f.ik = { hN: [th[0] + 4, th[1] - 10], hF: [th[0] - 14, th[1] - 6] }; }
    O.shadow(c, f, { a: .4 * (1 - .4 * k), blur: 4, col: '#2E1A10' });
    steam(c, t, x - 60, x + w + 60, y, y + h + 80, .4 + .9 * k, 69); steam(c, t * .7 + 5, x - 60, x + w + 60, y + 20, y + h + 120, .3 + .7 * k, 70);
  });
  Object.assign(window.s3_ortak, { pairLeft, pairRight });

  // ── kâtip (oturur, kucağında açık tablet; okunmaz çizgiler). sit 0..1 oturma, fill 0..1 satırlar, wr yazma kıpırtısı ──
  const scribe = (ctx, x, yFl, s, dir, sd, t, sit, fill) => {
    const hipY = lerp(yFl - 38 * s, yFl - 22 * s, E.io2(sit));
    const f = { x, y: hipY, s, dir, sty: STY, lk: { ...SEN.LK_DO2, garment: 'short', khiton: { col: sd % 2 ? '#4A4034' : '#3E3A30', edge: 1.1 }, himation: false }, seed: sd, idle: .4,
      p: O.flat({ torso: .22, neck: .35, head: .2 }), ik: { fN: [x + 20 * s * dir, yFl - 3, 0], fF: [x + 16 * s * dir, yFl - 3, 0] } };
    const sy = yFl - 22 * s + 2 * s; SEN.brushRect(ctx, x - 9 * s, sy, 15 * s, 3 * s, '#4A3426', sd, { strokes: false }); ctx.fillStyle = '#3A281C'; ctx.fillRect(x - 7 * s, sy + 3 * s, 2.4 * s, yFl - sy - 3 * s); ctx.fillRect(x + 3 * s, sy + 3 * s, 2.4 * s, yFl - sy - 3 * s);
    const { J, M } = joints(ctx, f), kn = jointPt(ctx, M, J.LN.knee), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .75));
    // tablet: dizin üstünde, okuyucuya hafif eğik
    const tx = th[0] - 4 * s * dir, ty = th[1] - 3 * s, tw = 16 * s, tt = 7 * s;
    const wob = Math.sin(t * 17 + sd) * s * .8 * clamp(sit * 2 - 1), pen = [tx + dir * (lerp(-.35, .35, (t * .9 + sd) % 1) * tw) + wob, ty - tt * .2 + Math.cos(t * 13) * s * .5];
    f.ik.hN = [pen[0] + 2 * dir * s, pen[1] + 3 * s]; f.ik.hF = [tx - dir * tw * .45, ty + 1 * s];
    figure(ctx, f);
    ctx.save(); ctx.translate(tx, ty); ctx.rotate(-.12 * dir);
    ctx.fillStyle = '#7A5A3A'; ctx.fillRect(-tw / 2 - 4, -tt / 2 - 4, tw + 8, tt + 8); ctx.fillStyle = '#6A4A22'; ctx.fillRect(-tw / 2, -tt / 2, tw, tt);
    ctx.strokeStyle = 'rgba(230,200,140,.8)'; ctx.lineWidth = Math.max(1.4, s * .25);
    const n = 5, r = rng(sd); for (let i = 0; i < n; i++) { const a = clamp(fill * n - i); if (a <= 0) break; const yy = -tt / 2 + (i + .7) * tt / (n + .4); ctx.beginPath(); for (let k = 0; k < 7 * a; k++) { const xx = -tw / 2 + 6 + k * (tw - 12) / 7; ctx.moveTo(xx, yy); ctx.lineTo(xx + (tw - 12) / 7 * (.4 + r() * .4), yy + (r() - .5) * 2); } ctx.stroke(); }
    ctx.restore();
    // kalem (elden tablete)
    ctx.strokeStyle = '#3E3A36'; ctx.lineWidth = Math.max(2, s * .5); ctx.beginPath(); ctx.moveTo(pen[0], pen[1]); ctx.lineTo(pen[0] + 5 * s * dir, pen[1] - 4 * s); ctx.stroke();
  };

  // P055 · yakın · F12 · Kâtipler hızla yazar; Seneca konuşur (duvarda gölge)
  //   F12@kâtip: ikinci kâtip oturur (ilki zaten yazıyor; farklı derinlik ve ölçek: sıra yok). F12@yazdırıyor: tabletler dolar.
  plan('P055', (ctx, st) => {
    const t = st.t, tK = wHat('F12', 'kât'), tY = PE('P055', 1); // planlar.json çapası 'F12@kâtip' Wd'de bulunmuyor (â düzleşiyor, sözcük listesi düzleşmemiş): doğrudan arandı
    baseT(ctx); camAt(ctx, lerp(960, 990, E.sine(st.p)), lerp(560, 555, E.sine(st.p)), lerp(1.22, 1.28, E.sine(st.p)));
    O.wallB(ctx, 'S3B'); O.floor(ctx, O.B_FL);
    // Seneca'nın gölgesi (sağda, duvarda): yarı yaslı, başı konuşurken hafif oynar
    const talk = Math.sin(t * 6.2) * .04 + Math.sin(t * 3.1) * .03;
    const fS = { x: 1460, y: 470, s: 6.6, dir: -1, lk: SEN.LK_SEN, seed: 72, still: true, extra: SEN.drape(SEN.LK_SEN.himCol), p: O.flat({ torso: -.15, neck: .1 + talk, head: .05 + talk, hipN: 1.5, knN: 1.4, hipF: 1.45, knF: 1.4 }) };
    { const { J, M } = joints(ctx, fS), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); fS.ik = { hN: [th[0] - 30, th[1] - 50], hF: [th[0] + 14, th[1] - 6] }; }
    O.shadow(ctx, fS, { a: .45, blur: 4, col: '#2E140A' });
    const fill = ramp(t, tY - .3, st.end, E.lin) * .8 + .2 * ramp(t, st.at, tY, E.lin);
    scribe(ctx, 600, 860, 4.6, -1, 553, t, ramp(t, tK - .1, tK + .7, E.io2), fill * .9);
    scribe(ctx, 1040, 980, 5.8, -1, 554, t, 1, fill);
    O.lamp(ctx, 1260, 980, 1.5, t, .8);
  });

  // P062 · ayrıntı · F19 · Boş mumlu tablet; kalem yanında yatar (kurye 'ben' 2)
  //   Kehribar masa (Seneca'nın masası). Mumda eski yazının izleri; F19@inandı: mumun yüzeyi yavaşça düzleşir (izler söner).
  //   F19@faturası: kalem yuvarlanıp durur.
  const YM = new DOMMatrix().translate(470, 520).scale(1, .58).rotate(-9);
  plan('P062', (ctx, st) => {
    const t = st.t, tI = PE('P062', 0), tF = PE('P062', 1);
    baseT(ctx); camAt(ctx, lerp(960, 1000, E.sine(st.p)), lerp(640, 660, E.sine(st.p)), lerp(1.35, 1.45, E.sine(st.p)));
    SEN.brushRect(ctx, -300, -300, 2600, 1800, F.amber, 621, { dens: .8 });
    { const r = rng(62); ctx.strokeStyle = 'rgba(110,56,18,.4)'; ctx.lineWidth = 3; for (let i = 0; i < 20; i++) { const y = -100 + i * 70 + r() * 20; ctx.beginPath(); ctx.moveTo(-300, y); ctx.bezierCurveTo(400, y + 20, 1200, y - 30, 2300, y + 15); ctx.stroke(); } }
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 600 + 30 * Math.sin(t * .7), 420, 900, `rgba(255,214,150,${(.55 + .05 * Math.sin(t * 9)).toFixed(3)})`); ctx.restore();
    SEN.waxTablet(ctx, SEN.Y_RIGHT.map(() => 0), { left: [] });
    // eski yazının izleri (sönük kazıma), 'inandı'da düzleşir; üstünden ılık bir parıltı geçer (mum yumuşar)
    const flat = ramp(t, tI - .2, tI + 2.2, E.io2), ghost = .3 * (1 - flat);
    if (ghost > .01) { ctx.save(); ctx.setTransform(ctx.getTransform().multiply(YM)); ctx.globalAlpha = ghost;
      SEN.Y_RIGHT.forEach((s, i) => dipinto(ctx, SEN.latin(s), 520 + 30, 40 + i * 66 + 20, 40, { col: '#4A2C08', align: 'left', p: 1, w: .06, ls: .3, seed: 3 + i }));
      SEN.Y_LEFT.forEach((s, i) => dipinto(ctx, SEN.latin(s), 30, 40 + i * 66 + 20, 40, { col: '#4A2C08', align: 'left', p: 1, w: .06, ls: .3, seed: 9 + i })); ctx.restore(); }
    if (flat > 0 && flat < 1) { ctx.save(); ctx.setTransform(ctx.getTransform().multiply(YM)); const sx = lerp(-100, 1100, flat), g = ctx.createLinearGradient(sx - 200, 0, sx + 200, 0);
      g.addColorStop(0, 'rgba(255,230,180,0)'); g.addColorStop(.5, `rgba(255,230,180,${(.22 * Math.sin(PI * flat)).toFixed(3)})`); g.addColorStop(1, 'rgba(255,230,180,0)'); ctx.fillStyle = g; ctx.fillRect(26, 26, 968, 398); ctx.restore(); }
    // kalem: tabletin altında yatar; 'faturası'nda yuvarlanır, yavaşlayıp durur (sönümlü)
    const rl = ramp(t, tF - .05, tF + 1.4, E.out3), x0 = 620 + 150 * rl, y0 = 860 + 18 * rl, ang = .06 + rl * 0;
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(ang); ctx.fillStyle = 'rgba(60,30,8,.35)'; ctx.fillRect(-170, 10, 360, 10);
    ctx.fillStyle = '#3E3A36'; ctx.fillRect(-180, -6, 340, 12); ctx.beginPath(); ctx.moveTo(160, -6); ctx.lineTo(196, 0); ctx.lineTo(160, 6); ctx.fill();
    ctx.fillRect(-206, -11, 30, 22); ctx.strokeStyle = 'rgba(200,190,170,.5)'; ctx.lineWidth = 2; const ph = rl * 9; for (let k = 0; k < 3; k++) { const xx = -150 + ((k * 110 + ph * 40) % 320); ctx.beginPath(); ctx.moveTo(xx, -4); ctx.lineTo(xx + 10, -4); ctx.stroke(); }
    ctx.restore();
  });

  // P064 · ayrıntı · G02 · Tacitus'un rulosunda bir not (yazı okunmaz: kısa çizgi satırları)
  //   G02@halk: kalem bir satırın altını çizer. Ara (eylemsiz 7 sn): 'Söz'de kalem kalkar ve yandaki sütuna geçer; 'yapılan'da rulo bir sütun ilerler.
  //   G02@kocasına: köşede bir panoda D03 masa dizisi kısa görünür.
  plan('P064', (ctx, st) => {
    const t = st.t, tH = PE('P064', 0), tK = PE('P064', 1), tS = Wd('G02', 'söz'), tY = Wd('G02', 'yapılan');
    baseT(ctx); camAt(ctx, lerp(940, 980, E.sine(st.p)), lerp(560, 570, E.sine(st.p)), lerp(1.2, 1.26, E.sine(st.p)));
    SEN.brushRect(ctx, -300, -300, 2600, 1800, '#5A4030', 641, { dens: .8 });
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 700, 400, 1000, 'rgba(255,214,150,.55)'); ctx.restore();
    // rulo: açık papirüs, iki uçta sarılı silindir; sütunlar halinde okunmaz satırlar
    const adv = ramp(t, tY - .1, tY + 1.0, E.io2) * 380, X0 = 300, X1 = 1640, Y0 = 330, Y1 = 830;
    ctx.fillStyle = 'rgba(20,10,4,.35)'; ctx.fillRect(X0 + 14, Y0 + 16, X1 - X0, Y1 - Y0);
    SEN.brushRect(ctx, X0, Y0, X1 - X0, Y1 - Y0, '#D9C8A0', 642, { dens: .3, jit: 1 });
    ctx.save(); ctx.beginPath(); ctx.rect(X0 + 30, Y0, X1 - X0 - 60, Y1 - Y0); ctx.clip();
    const r = rng(64), lines = [];
    for (let c = 0; c < 6; c++) { const cx = X0 + 70 + c * 380 - adv; for (let i = 0; i < 13; i++) { const y = Y0 + 50 + i * 34, wl = 260 + (r() - .5) * 40; lines.push([cx, y, wl, c, i]); ctx.strokeStyle = 'rgba(50,34,20,.75)'; ctx.lineWidth = 3; ctx.beginPath();
      for (let x = cx; x < cx + wl; x += 12 + r() * 10) { const L = 6 + r() * 14; ctx.moveTo(x, y + (r() - .5) * 2); ctx.lineTo(x + L, y + (r() - .5) * 2); } ctx.stroke(); } }
    // altı çizilen satır (sütun 1, satır 5) ve 'Söz'de ikinci sütundaki işaret
    const ul = ramp(t, tH - .05, tH + 1.0, E.lin), ux0 = X0 + 70 + 380 - adv, uy = Y0 + 50 + 5 * 34 + 12;
    ctx.strokeStyle = 'rgba(40,20,10,.85)'; ctx.lineWidth = 3.4; if (ul > 0) { ctx.beginPath(); ctx.moveTo(ux0, uy); ctx.lineTo(ux0 + 250 * ul, uy + 2); ctx.stroke(); }
    const mk = ramp(t, tS + .3, tS + .9, E.lin), mx = X0 + 70 + 760 - adv - 26, my = Y0 + 50 + 3 * 34;
    if (mk > 0) { ctx.beginPath(); ctx.moveTo(mx, my - 12); ctx.lineTo(mx, my - 12 + 70 * mk); ctx.stroke(); }
    ctx.restore();
    for (const xx of [X0, X1]) { ctx.fillStyle = '#B89A6A'; ctx.fillRect(xx - 22, Y0 - 20, 44, Y1 - Y0 + 40); ctx.fillStyle = '#8A6A44'; ctx.fillRect(xx - 22, Y0 - 20, 10, Y1 - Y0 + 40); ctx.strokeStyle = '#4A3420'; ctx.lineWidth = 2; ctx.strokeRect(xx - 22, Y0 - 20, 44, Y1 - Y0 + 40); }
    // kalem: önce altını çizer, 'Söz'de kalkıp ikinci sütuna geçer
    // ara: 'aktarırken'den 'halk'a kadar kalem bir satır yazar (yazının ucu sağa ilerler), sonra altını çizeceği satıra iner
    const tAk = Wd('G02', 'aktarırken'), wl = ramp(t, tAk - .2, tH - .7, E.lin), wy = Y0 + 50 + 3 * 34 - 4, wTip = [ux0 + 20 + 230 * wl + Math.sin(t * 18) * 4, wy + Math.cos(t * 14) * 2];
    const tip0 = t < tH - .6 ? wTip : lerp2(wTip, [ux0, uy - 2], ramp(t, tH - .6, tH - .05, E.io2));
    const tip = t < tS ? (t < tH ? tip0 : [ux0 + 250 * ul, uy - 2]) : lerp2([ux0 + 250, uy - 30], [mx, my - 12 + 70 * mk], ramp(t, tS, tS + .3, E.io2));
    s3tablet_writingHand(ctx, tip, Math.atan2(-.5, -.86), 1.5, '#36404A');
    // 'kocasına'da köşede küçük pano: D03 masa dizisi (fildişi ayaklı masalar uzaklaşır)
    const pa = ramp(t, tK - .15, tK + .35, E.io2) * (1 - ramp(t, st.end - .6, st.end - .1, E.lin));
    if (pa > 0) { ctx.save(); ctx.globalAlpha = pa; O.panel(ctx, 1180, 120, 420, 260, c => {
      SEN.brushRect(c, 1170, 110, 440, 280, F.creamD, 645, { dens: .4 }); c.fillStyle = F.floor; c.fillRect(1180, 250, 420, 130);
      for (let i = 0; i < 9; i++) { const k = Math.pow(.8, i), x = 1250 + i * 42, y = 330 - i * 11, rr = 40 * k; c.fillStyle = i === 0 ? F.amber : '#7A5A40'; c.beginPath(); c.ellipse(x, y, rr, rr * .3, 0, 0, TAU); c.fill(); c.fillStyle = F.ivory; c.fillRect(x - 3 * k, y + 2, 6 * k, 34 * k); }
    }); ctx.restore(); }
  });

  // P069 · ayrıntı · H04 · Sol pano: zorba için yazan el (C06 mektubu: Seneca'nın kalemi); sağ pano: buhar
  //   H04@yazan: el yazar (satır sözcüklere bağlı). H04@buharın: sağ panoda buhar yoğunlaşır.
  plan('P069', (ctx, st) => {
    const t = st.t, tY = PE('P069', 0), tB = PE('P069', 1);
    const pan = ramp(t, tB - .5, tB + .9, E.io2); // ayrıntı: önce sol pano (el), 'buharın'da sağ panoya kayar
    baseT(ctx); camAt(ctx, lerp(lerp(560, 600, E.sine(st.p)), 1350, pan), lerp(480, 485, E.sine(st.p)), lerp(2.3, 2.4, E.sine(st.p)));
    ctx.fillStyle = F.red; ctx.fillRect(-300, -300, 2600, 1800); SEN.brushRect(ctx, -300, -300, 2600, 1800, F.red, 691, { dens: .7 });
    const times = [[tY, Wd('H04', 'el', 0, true)], [Wd('H04', 'el', 0, true) + .05, Wd('H04', 'buharın')]];
    pairLeft(ctx, 250, 300, 640, 360, t, st.p, { times, t0: st.at });
    pairRight(ctx, 1030, 300, 640, 360, t, ramp(t, tB - .2, tB + 1.2, E.io2));
  });
})();
