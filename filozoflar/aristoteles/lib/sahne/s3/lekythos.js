// LEKYTHOS seti, SAHİP-3: P051. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Sokrates'e ait an beyaz zeminli lekythos dilinde (whiteGround + STY_LEK; sepya çizgi, soluk boya).
// Sokrates bölümünden önekle kopyalananlar (filozoflar/sokrates/lib/sok.js): LK_SOK (kel, dolu sakal, basık burun), LK_PLA_W (Platon, beyaz zemin),
// lapDrape (oturan figürün kucağındaki himation), kylix (mat pişmiş toprak kâse; parlak altın kupa değil), stool (diphros).
// Yardımcılar S3.lek altında; son.js (P053, P054) de kullanır.
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;
  const WASH = '#C98E72';
  const LK_SOK_W = { rf: true, beard: 'full', old: true, hairCol: '#4A3A32', hairPts: HAIR_BALD, bald: true, noCurls: true, snub: true, garment: 'robe', himation: true, robeCol: '#AEB6B2', himCol: WASH, noHemBand: true, noBelt: true, noBand: true };
  const LK_PLA_W = { rf: true, beard: 'short', hair: 'nape', hairPts: HAIR_RF_N, garment: 'robe', himation: true, robeCol: '#AEB6B2', himCol: WASH, noHemBand: true, noBelt: true, noBand: true }; // saç bandı yok (kırmızı bant kan çizgisi okunur)
  const LK_PLA_WG = { ...LK_PLA_W, robeCol: '#B8B0A0', himCol: '#B8846A' }; // genç Platon: bir ton ayrı giysi (Sokrates'ten ayrışsın)
  // kucak örtüsü (sok.js lapDrape kopyası)
  function lapDrape(G, J) {
    const T = J.T, kn = J.LN.knee[0] > J.LF.knee[0] ? J.LN.knee : J.LF.knee, hip = J.hip, R = q => rot(q, T);
    const pts = [R([-9.6, -10.5]), R([7.6, -10.5]), R([8.2, -4]), [kn[0] + 3.6, kn[1] - 3.4], [kn[0] + 4.4, kn[1] + 2.4], [kn[0] + 1.2, kn[1] + 7.2], [lerp(hip[0], kn[0], .45), kn[1] + 4.8], [hip[0] - 7, hip[1] + 5.2], [hip[0] - 10.5, hip[1] - 2]];
    G.part(c => spline(c, pts, true, .85), { fill: G.drapeCol });
    for (let i = 0; i < 4; i++) { const u = (i + .6) / 4.6, a = lerp2(R([-7, -9]), R([6, -9.5]), u), b = lerp2([hip[0] - 6, hip[1] + 4.6], [kn[0] + 2.6, kn[1] + 5.6], u);
      G.cut(c => { c.moveTo(a[0], a[1]); c.quadraticCurveTo(lerp(a[0], b[0], .5) + 1.4, lerp(a[1], b[1], .5) - 1, b[0], b[1]); }, i % 2 ? .22 : .3); }
    G.paint(c => { c.moveTo(...R([-9.4, -10.2])); c.quadraticCurveTo(...R([0, -11.4]), ...R([7.4, -10.2])); }, G.sty.line, .9, false);
  }
  // tabure (diphros), beyaz zemin: açık ahşap + sepya çizgi
  function stool(ctx, x, fl, w = 150, h = 186) {
    ctx.fillStyle = '#D8C29C'; ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 2; ctx.fillRect(x - w / 2, fl - h, w, 15); ctx.strokeRect(x - w / 2, fl - h, w, 15);
    ctx.fillStyle = '#CDB48C'; for (const lx of [x - w / 2 + 14, x + w / 2 - 27]) { ctx.fillRect(lx, fl - h + 15, 13, h - 15); ctx.strokeRect(lx, fl - h + 15, 13, h - 15); }
  }
  // kylix (sok.js kopyası; beyaz zeminde soluk): x, y ayak tabanı, w genişlik
  function kylix(ctx, x, y, w, o = {}) {
    const KYL = { body: o.body || '#D9A27A', low: o.low || '#C98E6A', glaze: o.glaze || '#4A3020', line: '#4A3020' };
    const k = w / 200, ln = 2.2 / k, ry = 5 + 13 * (o.tilt || 0);
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    for (const sg of [-1, 1]) { const path = () => { ctx.beginPath(); ctx.moveTo(sg * 86, -30); ctx.bezierCurveTo(sg * 112, -28, sg * 134, -30, sg * 128, -42); ctx.bezierCurveTo(sg * 124, -48, sg * 104, -44, sg * 92, -38); };
      path(); ctx.strokeStyle = KYL.line; ctx.lineWidth = 11; ctx.stroke(); path(); ctx.strokeStyle = KYL.body; ctx.lineWidth = 7; ctx.stroke(); }
    ctx.fillStyle = KYL.body; ctx.beginPath(); ctx.moveTo(-16, -14); ctx.lineTo(16, -14); ctx.lineTo(13, 2); ctx.quadraticCurveTo(40, 6, 46, 14); ctx.lineTo(46, 19); ctx.lineTo(-46, 19); ctx.lineTo(-46, 14); ctx.quadraticCurveTo(-40, 6, -13, 2); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = KYL.line; ctx.lineWidth = ln; ctx.stroke();
    const bowl = () => { ctx.beginPath(); ctx.moveTo(-102, -46); ctx.quadraticCurveTo(-96, -18, -16, -14); ctx.lineTo(16, -14); ctx.quadraticCurveTo(96, -18, 102, -46); ctx.closePath(); };
    bowl(); ctx.fillStyle = KYL.body; ctx.fill(); ctx.save(); bowl(); ctx.clip(); ctx.fillStyle = KYL.low; ctx.beginPath(); ctx.ellipse(0, -10, 96, 16, 0, 0, TAU); ctx.fill(); ctx.restore();
    bowl(); ctx.strokeStyle = KYL.line; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = KYL.glaze; ctx.beginPath(); ctx.ellipse(0, -46, 102, ry, 0, 0, TAU); ctx.fill();
    ctx.restore();
  }
  // lekythos zemini: krem, sepya zemin çizgisi, üstte soluk meander (omuz bandı)
  function lekZemin(ctx, fl, o = {}) {
    whiteGround(ctx, { x: o.x ?? 900, y: o.y ?? 420, r: 1300 });
    if (o.band !== false) meander(ctx, -600, 2600, o.bandY ?? 70, 34, 'rgba(142,106,78,.55)');
    ctx.strokeStyle = 'rgba(74,48,32,.7)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-600, fl); ctx.lineTo(2600, fl); ctx.stroke();
  }
  // oturan figür: pelvis (x, y), ayaklar zeminde (IK). sit 0..1: ayakta → oturmuş (pelvis iner ve geri gider; dizler bükülür)
  function seat(o) {
    const s = o.s, d = o.dir, fl = o.fl, sit = o.sit ?? 1;
    const seatY = fl - 25 * s, standY = fl - 45 * s + .5 * s;   // oturuşta baldır dik, uyluk yatay (tabure yüksekliği ≈ 21 s)
    const x = o.x + d * 4 * s * (1 - sit), y = lerp(standY, seatY, sit);
    const fx = o.x + d * 21 * s;                                 // ayak dizin altında
    return { x, y, s, dir: d, sty: STY_LEK, lk: o.lk, seed: o.seed, idle: o.idle ?? .5, noFarArm: o.noFarArm,
      p: { torso: .06 * sit + (o.torso || 0), neck: .06, head: 0, handN: 'flat', handF: 'flat', mouthFlat: true, ankN: 0, ankF: 0, ...(o.p || {}) },
      ik: { fN: [lerp(o.x + d * 6 * s, fx, sit), fl - 3, 0], fF: [lerp(o.x - d * 2 * s, fx - d * 4 * s, sit), fl - 3, 0], ...(o.ik || {}) },
      preArm: sit > .5 ? (G, J) => { G.drapeCol = o.lk.himCol; lapDrape(G, J); if (o.preArm) o.preArm(G, J); } : o.preArm };
  }
  const stoolOf = (ctx, o) => stool(ctx, o.x - o.dir * 2 * o.s, o.fl, 15 * o.s, 21 * o.s); // tabure pelvisin altında
  S3.lek = { LK_SOK_W, LK_PLA_W, LK_PLA_WG, lapDrape, stool, stoolOf, kylix, lekZemin, seat, WASH };

  // ---------- P051 · orta · G02 · Lekythos: Sokrates ve yanında rulo yazan genç Platon ----------
  //   G02@Kaldı: Sokrates (ayakta, elleri boş) tabureye oturur. G02@Platon: Platon yazar (kucağındaki ruloya kalemle).
  //   Ara eylemler: 'yazmadı'da Sokrates'in boş eli iner; 'Onu'da Platon başını kaldırıp Sokrates'e bakar, sonra yazar.
  //   Yüzler ayrık (aralarında ≥ 300 px), burun buruna değil.
  plan('P051', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tK = PE('P051', 0), tP = PE('P051', 1), tY = Wd('G02', 'yazmadı'), tO = Wd('G02', 'onu');
    const FL = 900, sitS = ramp(t, tK - .1, tK + .9, io), look = ramp(t, tO, tO + .4, io) * (1 - ramp(t, tP - .1, tP + .3, io));
    baseT(ctx); camAt(ctx, lerp(990, 1005, u), lerp(640, 634, u), lerp(1.14, 1.18, u));
    lekZemin(ctx, FL + 60, { x: 900, y: 460, bandY: 110 });
    const s = 7.0, sP = 6.8, oS = { x: 600, fl: FL + 60, s, dir: 1 }, oP = { x: 1400, fl: FL + 60, s: sP, dir: -1 };
    stoolOf(ctx, oS); stoolOf(ctx, oP);
    // Sokrates (solda, sağa bakar): ayakta başlar, 'Kaldı'da oturur. Elleri boş (yazmadı)
    const dn = ramp(t, tY, tY + .5, io);
    figure(ctx, seat({ ...oS, sit: sitS, lk: LK_SOK_W, seed: 9, p: { shN: .12 - .1 * dn, elN: .45 - .3 * dn, shF: .05, elF: .25, head: .04 - .06 * sitS, neck: .05, handN: 'flat' } }));
    // Platon (sağda, sola bakar; genç, kısa sakal): kucağında açık rulo, yakın eli kalemle yazar
    const wr = t > tP ? (t - tP) : 0, pen = Math.sin(wr * 9) * 6 * (t > tP ? 1 : 0), adv = (wr * 14) % 70;
    const fP = seat({ ...oP, sit: 1, lk: LK_PLA_WG, seed: 23, torso: .16, p: { neck: .2 - .28 * look, head: .3 - .36 * look } });
    const Wm = ctx.getTransform();
    { const { J, M } = joints(ctx, fP); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); const rc = lerp2(hip, kn, .7); rc[1] -= 26;
      const tip = [rc[0] + 30 - adv + pen, rc[1] - 4];
      fP.ik.hN = [tip[0] + 14, tip[1] - 30 - 14 * look]; fP.ik.hF = [rc[0] - 52, rc[1] + 4];
      const prev = fP.preArm;
      fP.preArm = (G, J2) => { prev && prev(G, J2); const g = G.g; g.save(); g.setTransform(Wm);
        // Tur 3: açık yaprak geniş ve yüksek (sayfa okunur; kucakta yatay ince silindir fallik okunmasın), izleyiciye eğik
        G.part(c => { c.moveTo(rc[0] - 60, rc[1] - 34); c.lineTo(rc[0] + 60, rc[1] - 40); c.lineTo(rc[0] + 60, rc[1] + 14); c.lineTo(rc[0] - 60, rc[1] + 18); c.closePath(); }, { fill: '#F2E6CC', cutW: 1.6 / sP / G.LWK });
        for (const dx of [-66, 66]) G.part(c => c.roundRect(rc[0] + dx - 8, rc[1] - 44, 16, 64, 7), { fill: '#D9C49A', cutW: 1.6 / sP / G.LWK });
        if (G.pass === 'fig') { g.strokeStyle = 'rgba(74,48,32,.7)'; g.lineWidth = 1.4; const n = 3 + Math.floor(wr * 1.6); for (let i = 0; i < Math.min(n, 9); i++) { const yy = rc[1] - 10 + (i % 3) * 8, xx = rc[0] + 48 - Math.floor(i / 3) * 34; g.beginPath(); g.moveTo(xx, yy); g.lineTo(xx - 26, yy); g.stroke(); } // yazı izleri (okunur harf değil)
          g.strokeStyle = '#4A3020'; g.lineWidth = 2.2; g.lineCap = 'round'; g.beginPath(); g.moveTo(tip[0], tip[1]); g.lineTo(tip[0] + 22, tip[1] - 40 - 14 * look); g.stroke(); }
        g.restore(); }; }
    figure(ctx, fP);
  });
})();
