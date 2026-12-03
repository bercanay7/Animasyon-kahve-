// SIIR seti, SAHİP-3: P045. Bu dosyayı yalnız bu sahip değiştirir.
// Başkan kararı (3 Aralık): P045, C09 frizinin (SAHİP-2'nin P025'i, lib/sahne/s2/siir.js) dönüşüdür. Kurulum oradan KOPYALANDI (s2 dosyası değiştirilmedi):
// friz zemini, aslan postlu Herakles, oturan Akhilleus (Attika miğferi + kalkan), Aias (Boiotia kalkanı), aralarında Hermias (S2K.LK_HER).
// Fark: Hermias frize inmiş durumda (P025'in sonu); Aias biraz sağda, Hermias'ın ardındaki duvarda P019'un soluk resmi için yer açılsın.
// 'köleydi'de duvarda soluk tezgâh resmi belirir (P019'daki gibi: tezgâh, sikke yığını, sayan genç; ten kil, saydam; siyah siluet yok). Değnek, sopa, mızrak yok.
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const K = () => S2K; // SAHİP-2'nin ortak takımı (s2/atina.js; çizim anında)
  const OK = 'rgba(176,120,40,.8)', OKL = '#B07828';
  const STY_SIIR = { ...STY_ARI, cut: '#6E4614' };
  function friz(ctx, o = {}) {
    ctx.fillStyle = '#EADBBE'; ctx.fillRect(-1000, -1000, 4000, 3200);
    const g = ctx.createRadialGradient(o.x ?? 960, 500, 0, o.x ?? 960, 500, 1300); g.addColorStop(0, 'rgba(255,248,232,.55)'); g.addColorStop(1, 'rgba(190,150,100,.25)'); ctx.fillStyle = g; ctx.fillRect(-1000, -1000, 4000, 3200);
    meander(ctx, -1000, 3000, o.top ?? 70, 44, OK); meander(ctx, -1000, 3000, o.bot ?? 900, 44, OK);
    ctx.strokeStyle = OK; ctx.lineWidth = 3; for (const y of [(o.top ?? 70) + 56, (o.bot ?? 900) - 12]) { ctx.beginPath(); ctx.moveTo(-1000, y); ctx.lineTo(3000, y); ctx.stroke(); }
  }
  // aslan postu (figür yereli): başta aslan başı başlık (kulaklar, alında yele kenarı), sırtta post, göğüste iki ön ayak düğümü
  function pelt(G, J) {
    const T = J.T, R = q => rot(q, T), col = '#C8963E';
    G.part(c => spline(c, [R([-4, -30]), R([-9.6, -24]), R([-10.4, -8]), R([-11, 4]), R([-8, 10]), R([-6.6, 0]), R([-6.4, -14]), R([-3, -28])], true, .8), { fill: col, cutW: .3 });
    for (let i = 0; i < 4; i++) G.paint(c => { const a = R([-9.4, -20 + i * 6]), b = R([-7.4, -17 + i * 6]); c.moveTo(...a); c.lineTo(...b); }, '#6E4614', .3, false);
    G.at(J.neckT, J.headA, () => {
      G.part(c => spline(c, [[6.6, -9.4], [5.6, -12.8], [2.6, -15.6], [-1.4, -16.4], [-5.6, -15.2], [-8.4, -11.6], [-8.8, -6.4], [-8.2, -1.2], [-6.4, 1.2], [-6.0, -4], [-4.8, -9.6], [-1.6, -12.2], [2.4, -11.6], [5.2, -9.2]], true, .8), { fill: col, cutW: .3 });
      G.part(c => spline(c, [[-1.6, -15.8], [-2.6, -18.0], [-.4, -17.6], [.2, -15.8]], true, .8), { fill: col, cutW: .25 }); // kulak
      G.paint(c => { c.moveTo(6.2, -9.6); c.quadraticCurveTo(3.6, -10.6, 1.4, -11.6); }, '#6E4614', .35, false); // alın kenarı (dişsiz)
      G.paint(c => c.arc(2.2, -13.6, .45, 0, TAU), '#2A1A12'); // postun gözü (küçük, koyu)
      for (let i = 0; i < 5; i++) G.paint(c => { const u = i / 4; c.moveTo(lerp(-3, -8.2, u), lerp(-14.6, -3, u)); c.lineTo(lerp(-4.6, -9.4, u), lerp(-13.4, -2.2, u)); }, '#6E4614', .28, false);
    });
    G.part(c => { const p = R([3.2, -27.4]); c.ellipse(p[0], p[1], 2.4, 1.5, T, 0, TAU); }, { fill: col, cutW: .25 }); // ön ayak düğümü
  }
  // yuvarlak kalkan (aspis) ¾: içi koyu sır, tek kenar bandı (eş merkezli halka yok)
  function shield(ctx, x, y, rx, ry, a) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = '#C9703F'; ctx.strokeStyle = '#6E4614'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#2A1A12'; ctx.beginPath(); ctx.ellipse(-4, 0, rx * .84, ry * .84, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#C9703F'; ctx.beginPath(); ctx.moveTo(-30, 18); ctx.quadraticCurveTo(-6, -30, 26, -10); ctx.quadraticCurveTo(4, -8, -30, 18); ctx.fill(); ctx.restore(); } // arma: tek kavisli yaprak (hedef okunmasın)
  // Boiotia kalkanı: uzun oval, iki yanında oyuk; içi koyu sır
  function boeotian(ctx, x, y, s) { const w = 26 * s, h = 34 * s; ctx.save(); ctx.translate(x, y); ctx.fillStyle = '#C9703F'; ctx.strokeStyle = '#6E4614'; ctx.lineWidth = 3;
    const path = k => { ctx.beginPath(); ctx.moveTo(0, -h * k / 2); ctx.bezierCurveTo(w * k * .7, -h * k / 2, w * k * .62, -h * k * .12, w * k * .36, -h * k * .04); ctx.quadraticCurveTo(w * k * .26, 0, w * k * .36, h * k * .06); ctx.bezierCurveTo(w * k * .62, h * k * .14, w * k * .7, h * k / 2, 0, h * k / 2);
      ctx.bezierCurveTo(-w * k * .7, h * k / 2, -w * k * .62, h * k * .14, -w * k * .36, h * k * .06); ctx.quadraticCurveTo(-w * k * .26, 0, -w * k * .36, -h * k * .04); ctx.bezierCurveTo(-w * k * .62, -h * k * .12, -w * k * .7, -h * k / 2, 0, -h * k / 2); ctx.closePath(); };
    path(1); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#2A1A12'; path(.86); ctx.fill(); ctx.restore(); }


  // P045 · orta · E10 · Frizdeki Hermias'a dönüş (C09 karesi), gölgesinde tezgâh. E10@köleydi: duvarda soluk tezgâh resmi belirir.
  //   Ara eylemler: 'Erdemin'de kenar ışığı (sağdan, arkadan değil) frize gelir; 'dostu'nda Hermias başını kaldırır; resimde sayılan sikke yığını büyür.
  plan('P045', (ctx, st) => {
    const t = st.t, tK = PE('P045', 0), tE = Wd('E10', 'erdemin'), tD = Wd('E10', 'dostu');
    baseT(ctx); K().cam(ctx, st, [1000, 520, 1.04], [1040, 515, 1.09]);
    friz(ctx);
    const FL = 860, s = 5.6;
    ctx.strokeStyle = OK; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    // duvardaki geçmiş (P019 resmi, küçültülmüş): Hermias'ın ardında, omzunun sağında; soluk kil, saydam
    const aK = ramp(t, tK - .25, tK + .9, E.io2);
    if (aK > 0) {
      const lx = layer('s3mem'); lx.setTransform(ctx.getTransform()); lx.translate(1300, 250); lx.scale(.62, .62); lx.translate(-440, -440);
      const sm = 6.2, fl = 720;
      lx.fillStyle = '#A86A3E'; lx.strokeStyle = SK.ink; lx.lineWidth = 2.4;
      lx.fillRect(470, 560, 260, 26); lx.strokeRect(470, 560, 260, 26); lx.fillRect(490, 586, 18, fl - 586); lx.strokeRect(490, 586, 18, fl - 586); lx.fillRect(692, 586, 18, fl - 586); lx.strokeRect(692, 586, 18, fl - 586);
      const cnt = Math.floor(Math.max(0, t - tK) * 2.2); // yassı elips sikke yığını (halka tarama yok)
      for (let i = 0; i < 3; i++) for (let k = 0; k < 4 + (i === 1 ? Math.min(5, cnt) : 0); k++) { lx.fillStyle = '#C89A52'; lx.beginPath(); lx.ellipse(560 + i * 48, 554 - k * 6, 16, 5, 0, 0, TAU); lx.fill(); lx.lineWidth = 1.4; lx.stroke(); }
      const sway = Math.sin(Math.max(0, t - tK) * 4.2);
      const fSl = K().seated(400, fl, sm, 1, { sty: STY_ARI, lk: LK_AZT, seed: 31, idle: .3, ik: { hN: [585 + 22 * sway, 548 - 6 * Math.abs(sway)], hF: [520, 552] } }, { torso: .22, neck: .25, head: .2, handN: 'flat', handF: 'flat' });
      fSl.preArm = (G, J) => { G.drapeCol = '#7A3A22'; lapDrapeY(G, J); };
      lx.fillStyle = '#B07848'; lx.strokeStyle = SK.ink; lx.fillRect(330, fl - 150, 120, 16); lx.strokeRect(330, fl - 150, 120, 16); // tabure
      figure(lx, fSl);
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = .55 * aK; ctx.drawImage(LY.s3mem, 0, 0); ctx.restore();
      // duvar resmi çerçevesi (ince okra pano): resim duvarda boyalı okunsun, havada değil
      ctx.save(); ctx.globalAlpha = .7 * aK; ctx.strokeStyle = OK; ctx.lineWidth = 3; ctx.strokeRect(1150, 136, 340, 330); ctx.restore();
    }
    // Herakles (sağa bakar): aslan postu başta ve sırtta; sopa yok
    const fHe = K().standing(330, FL, s * 1.04, 1, { sty: STY_SIIR, lk: { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, beardJut: .8, hairPts: HAIR_RF, hairCol: '#2A1A12', noCurls: true, garment: 'short', khiton: { col: '#8A4628', edge: 1.1 }, noBelt: true }, seed: 51, idle: .3 }, { shN: .15, elN: .4, shF: .2, elF: .5, handN: 'fist', handF: 'flat' });
    fHe.extra = pelt;
    figure(ctx, fHe);
    // Akhilleus: kayaya oturur, sola bakar (düşünceli); kalkan dizinin yanında yere dayalı
    ctx.fillStyle = '#D9C098'; ctx.strokeStyle = OKL; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(700, FL); ctx.quadraticCurveTo(700, FL - 120, 790, FL - 128); ctx.quadraticCurveTo(900, FL - 130, 910, FL); ctx.closePath(); ctx.fill(); ctx.stroke();
    const fAk = K().seated(820, FL - 3, s, -1, { sty: STY_SIIR, lk: { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, hairPts: HAIR_RF_N, hair: 'nape', hairCol: '#3A2418', noCurls: true, headgear: 'attic', garment: 'short', khiton: { col: '#7A3A22', edge: 1.1 }, noBelt: true }, seed: 52, idle: .3 }, { torso: .22, neck: .2, head: .22, handN: 'flat', handF: 'flat', shN: .6, elN: 1.4 });
    fAk.y = FL - 128 - 2;
    fAk.preArm = (G, J) => { G.drapeCol = '#7A3A22'; lapDrapeY(G, J); };
    figure(ctx, fAk);
    shield(ctx, 640, FL - 92, 92, 76, -.12);
    // Aias: sağda, sola bakar; önünde Boiotia kalkanı
    const fAi = K().standing(1740, FL, s * 1.06, -1, { sty: STY_SIIR, lk: { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, beardJut: .5, hairPts: HAIR_RF_N, hair: 'nape', hairCol: '#2A1A12', noCurls: true, headgear: 'attic', garment: 'short', khiton: { col: '#6A3018', edge: 1.1 }, noBelt: true }, seed: 53, idle: .3 }, { shN: .3, elN: .9, handN: 'fist', shF: .1, elF: .3 });
    figure(ctx, fAi);
    boeotian(ctx, 1655, FL - 250, s * 1.06);
    // Hermias: Akhilleus ile Aias arasında (P025'in son hâli), sola bakar; 'dostu'nda başını kaldırır
    const up = ramp(t, tD, tD + .6, E.io2);
    const fH = K().standing(1130, FL, s, 1, { sty: STY_SIIR, lk: K().LK_HER, seed: 54, idle: .3 }, { shN: .1, elN: .35, shF: .05, elF: .3, handN: 'flat', head: .14 - .18 * up, neck: .06 - .06 * up });
    fH.dir = -1; fH.ik = { fN: [1130 - 3.4 * s, FL - 3, 0], fF: [1130 + 3.2 * s, FL - 3, 0] };
    figure(ctx, fH);
    // 'Erdemin'de kenar ışığı (sağdan; başın arkasında halka yok)
    const L = ramp(t, tE - .2, tE + .9, E.io2);
    if (L > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; const g = ctx.createLinearGradient(2100, 0, 1000, 0); g.addColorStop(0, `rgba(255,236,196,${(.45 * L).toFixed(3)})`); g.addColorStop(1, 'rgba(255,236,196,0)'); ctx.fillStyle = g; ctx.fillRect(1000, 126, 1400, FL - 126); ctx.restore(); }
  });
})();
