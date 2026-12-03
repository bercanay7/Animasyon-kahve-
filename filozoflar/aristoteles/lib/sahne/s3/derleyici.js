// DERLEYICI seti, SAHİP-3: P037. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Okuyucu sahnesi: beş yüz yıl sonra bir derleyici (Diogenes Laertios) kandil başında eski ruloyu kendi kitabına geçirir.
// Roma dönemi oda, açık zemin: krem duvarda ince kırmızı-okra çerçeveli pano (Pompeii duvar resmi dili; Yunan meanderli odadan ayrışsın),
// masada pişmiş toprak kandil (ayaklı kandil/şamdan değil: T ve haç okunmasın; kemerde asılı kandil değil: mihrap okunmasın).
// Yazı: DL V.11 "Ἔσται μὲν εὖ· ἐὰν δέ τι συμβαίνῃ, τάδε διέθετο Ἀριστοτέλης" (vasiyetin ilk cümlesi; kaynak/diogenes_laertios_V_1-35_grc.txt, programla, aksansız büyük harf).
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;
  const DL_V11 = 'ΕΣΤΑΙΜΕΝΕΥΕΑΝΔΕΤΙΣΥΜΒΑΙΝΗΤΑΔΕΔΙΕΘΕΤΟΑΡΙΣΤΟΤΕΛΗΣ';
  const OLD = ['ΕΣΤΑΙΜΕΝΕΥΕΑΝ', 'ΔΕΤΙΣΥΜΒΑΙΝΗ', 'ΤΑΔΕΔΙΕΘΕΤΟ', 'ΑΡΙΣΤΟΤΕΛΗΣ']; // birleşimi = DL_V11
  const LK_DIO = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, hairPts: HAIR_RF_N, hairCol: '#2A1C14', noCurls: true,
    garment: 'robe', robeCol: '#B0703E', himation: true, himCol: '#6A5A34', noHemBand: true, noBelt: true }; // Aristoteles'ten ayrışır: ense saçı, zeytin-kahve himation
  function kandil(ctx, x, y, t, a = 1) { // pişmiş toprak yağ kandili + alev + yumuşak ışık (tek sıcak nokta)
    const g = ctx.createRadialGradient(x + 30, y - 30, 0, x + 30, y - 30, 360); g.addColorStop(0, `rgba(255,214,150,${(.45 * a).toFixed(3)})`); g.addColorStop(1, 'rgba(255,214,150,0)');
    ctx.fillStyle = g; ctx.fillRect(x - 400, y - 420, 860, 800);
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.ellipse(x, y - 14, 46, 18, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x + 36, y - 22); ctx.lineTo(x + 72, y - 24); ctx.quadraticCurveTo(x + 82, y - 14, x + 70, y - 8); ctx.lineTo(x + 36, y - 6); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(x - 2, y - 26, 12, 5, 0, 0, TAU); ctx.fillStyle = SK.clayD; ctx.fill();
    const fh = 26 + Math.sin(t * 11) * 3 + Math.sin(t * 6.3) * 2;
    ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(x + 70, y - 24); ctx.quadraticCurveTo(x + 82, y - 24 - fh * .6, x + 74, y - 24 - fh); ctx.quadraticCurveTo(x + 64, y - 24 - fh * .5, x + 70, y - 24); ctx.fill();
  }
  // P037 · orta · E02 · Okuyucu sahnesi
  //   E02@rastladığını: eski rulo açılır. E02@geçirir: kalem yeni sayfaya geçer.
  //   Ara eylemler (6 sn'lik boşluk): 'derleyici'de uzak eli eski ruloya uzanır; 'Diogenes'te başını kaldırıp ruloya bakar; açıldıktan sonra yazar.
  plan('P037', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tR = PE('P037', 0), tG = PE('P037', 1), tDe = Wd('E02', 'derleyici'), tDi = Wd('E02', 'Diogenes');
    baseT(ctx); camAt(ctx, lerp(960, 985, u), lerp(540, 535, u), lerp(1.0, 1.05, u));
    // duvar: krem, iki pano (ince kırmızı-okra çerçeve), alt kuşak bir ton koyu
    whiteGround(ctx, { col: '#EDE0C6', x: 1200, y: 400, r: 1300 });
    ctx.fillStyle = 'rgba(176,120,80,.18)'; ctx.fillRect(-400, 720, 2800, 600);
    ctx.strokeStyle = 'rgba(168,64,31,.55)'; ctx.lineWidth = 4; for (const [x0, x1] of [[180, 760], [1260, 1860]]) ctx.strokeRect(x0, 160, x1 - x0, 480);
    ctx.strokeStyle = 'rgba(168,64,31,.3)'; ctx.lineWidth = 2; for (const [x0, x1] of [[180, 760], [1260, 1860]]) ctx.strokeRect(x0 + 18, 178, x1 - x0 - 36, 444);
    ctx.strokeStyle = 'rgba(122,58,34,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 720); ctx.lineTo(2400, 720); ctx.stroke();
    // masa: kalın ahşap tabla, ayaklar; kandil masanın ucunda
    const TY = 720;
    kandil(ctx, 1500, TY, t);
    ctx.fillStyle = '#9A6038'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
    for (const x of [900, 1600]) { ctx.fillRect(x - 16, TY + 26, 32, 300); ctx.strokeRect(x - 16, TY + 26, 32, 300); }
    ctx.fillStyle = '#B87848'; ctx.beginPath(); ctx.roundRect(840, TY, 840, 28, 6); ctx.fill(); ctx.stroke();
    // derleyici (solda oturur, sağa bakar): uzak eli eski ruloyu göğüs hizasında tutar (okur), yakın eli masadaki yaprağa yazar
    const s = 10, px = 700, fl = 1060, py = fl - 25 * s;
    const reach = ramp(t, tDe, tDe + .7, io), lift = ramp(t, tR - .25, tR + .35, io), look = ramp(t, tDi, tDi + .5, io);
    // eski rulo: 'derleyici'de masadan kaldırılır (uzak elde), 'rastladığını'nda açılır (yaprak sağa uzar)
    const op = ramp(t, tR - .1, tR + .8, io);
    // 'derleyici'de uzak el masada yatan kapalı ruloya uzanır; 'rastladığını'nda kaldırır ve rulo açılır (dik kapalı rulo + yatay kol durmaz: haç okunmasın)
    const rh = lerp2(lerp2([900, TY - 40], [1010, TY - 30], reach), [990, 528], lift), ox0 = rh[0], ox1 = ox0 + lerp(28, 250, op), oy0 = rh[1] - 62, oy1 = rh[1] + 44; // el omuz hizasının altında (kalkık kol yok)
    // yeni yaprak (kitabı): masada, yakın elin önünde; satır satır yazılır. 'geçirir'de yazılı yaprak sağa (kandile doğru) kayar, yerine boş yaprak gelir
    const nx0 = 930, nW = 200, ny0 = TY - 156, ny1 = TY - 4, pg = ramp(t, tG - .1, tG + .7, io);
    const p1 = ramp(t, tR + .6, tG - .2, E.lin);
    const page = (x, pp) => { ctx.fillStyle = '#F6ECD2'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.rect(x, ny0, nW, ny1 - ny0); ctx.fill(); ctx.stroke();
      OLD.forEach((s2, i) => { const q = clamp(pp * OLD.length - i); if (q > 0) dipinto(ctx, s2, x + 14, ny0 + 28 + i * 33, 14, { col: 'rgba(74,48,32,.8)', align: 'left', p: q, w: .1, seed: 41 + i }); }); };
    page(nx0 + 260 * pg, p1);
    if (pg > 0) { ctx.save(); ctx.globalAlpha = clamp(pg * 2); page(nx0 - 120 * (1 - pg), 0); ctx.restore(); }
    // kalem ucu: yazılan satırın ucunda; 'geçirir'de yeni yaprağın başına geçer
    const li = Math.min(OLD.length - 1, Math.floor(p1 * OLD.length)), lq = clamp(p1 * OLD.length - li);
    let tip = [nx0 + 14 + lq * OLD[li].length * 11.6, ny0 + 24 + li * 33];
    if (t < tR + .6) tip = [nx0 + 16 + 30 * (1 - ramp(t, tR, tR + .6, io)), ny0 + 24 + 50 * (1 - ramp(t, tR, tR + .6, io))]; // yazmadan önce kalemli el yaprağın üstünde dinlenir (yüze kalkmaz)
    tip = lerp2(tip, [nx0 + 16, ny0 + 24], pg);
    const rd = look * (1 - ramp(t, tR + .7, tR + 1.3, io)); // 'Diogenes'te başını kaldırıp ruloya bakar, sonra yaprağa döner
    const f = { x: px, y: py, s, dir: 1, sty: STY_ARI, lk: LK_DIO, seed: 52, idle: .4,
      p: { torso: .2, neck: .22 - .2 * rd, head: .3 - .3 * rd, hipN: 1.55, knN: 1.55, hipF: 1.48, knF: 1.5, ankN: 0, ankF: 0, handN: 'fist', handF: 'fist', mouthFlat: true },
      ik: { hN: [tip[0] - 24, tip[1] - 30], hF: lift > 0 ? [rh[0] - 6, rh[1] + 4] : [rh[0], rh[1]], fN: [px + 21 * s, fl - 3, 0], fF: [px + 17 * s, fl - 3, 0] },
      preArm: (G, J) => { G.drapeCol = LK_DIO.himCol; lapDrapeY(G, J); },
      extra: (G) => { const g = G.g; if (G.pass !== 'fig') return; g.save(); g.setTransform(WmD); g.strokeStyle = '#2A1A10'; g.lineWidth = 3.4; g.lineCap = 'round'; g.beginPath(); g.moveTo(tip[0] - 22, tip[1] - 46); g.lineTo(tip[0], tip[1]); g.stroke(); g.restore(); } };
    const WmD = ctx.getTransform();
    // tabure
    ctx.fillStyle = '#B87848'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.fillRect(px - 150, py + 5 * s, 210, 18); ctx.strokeRect(px - 150, py + 5 * s, 210, 18);
    ctx.fillStyle = '#9A6038'; for (const x of [px - 140, px + 40]) { ctx.fillRect(x, py + 5 * s + 18, 16, fl - py - 5 * s - 18); ctx.strokeRect(x, py + 5 * s + 18, 16, fl - py - 5 * s - 18); }
    figure(ctx, f);
    if (lift <= 0) { // masada yatan kapalı rulo (yatay silindir)
      ctx.fillStyle = '#C9B184'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.roundRect(1000, TY - 40, 150, 38, 16); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.4; for (const dx of [1022, 1128]) { ctx.beginPath(); ctx.ellipse(dx, TY - 21, 5, 17, 0, 0, TAU); ctx.stroke(); }
    } else {
    // eski rulo uzak elin önünde (yaşlı yaprak, koyu sarı; kenar yıpranmış): elde tutulan sarılı uç + açılan yaprak
    ctx.save(); ctx.fillStyle = '#E2CFA2'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(ox0, oy0); for (let x = ox0; x <= ox1; x += 20) ctx.lineTo(x, oy0 + Math.sin(x * .09) * 3); ctx.lineTo(ox1, oy1); for (let x = ox1; x >= ox0; x -= 20) ctx.lineTo(x, oy1 + Math.sin(x * .07 + 1) * 3); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.rect(ox0 + 14, oy0, ox1 - ox0 - 20, oy1 - oy0); ctx.clip();
    OLD.forEach((s2, i) => dipinto(ctx, s2, ox0 + 24, oy0 + 22 + i * 30, 15, { col: 'rgba(74,48,32,.75)', align: 'left', w: .1, seed: 31 + i }));
    ctx.restore();
    for (const x of [ox0, ox1]) { ctx.fillStyle = '#C9B184'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.roundRect(x - 13, oy0 - 10, 26, oy1 - oy0 + 20, 11); ctx.fill(); ctx.stroke(); }
    }

  });
})();
