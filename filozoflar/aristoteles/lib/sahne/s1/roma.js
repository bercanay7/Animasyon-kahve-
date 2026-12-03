// ROMA seti, SAHİP-1: P011. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js: purse, camK, pinned, once).
'use strict';
(() => {
  // ══════════ P011 · orta · B05 · Zaman sıçraması: aynı stoada Roma giysili bir imparator (Marcus) ve dört kürsü ══════════
  //   plan başından: Marcus soldan stoaya girer, birinci kürsünün arkasında durur (elinde iki kese)
  //   B05@markus: bir keseyi birinci kürsünün arkalığına asar (el bel hizasında; kol kalkmaz)
  //   B05@Aurelius: ara eylem: döner ve ikinci kürsüye yürür
  //   B05@maaşlı: ikinci keseyi ikinci kürsüye asar
  //   B05@okul: kamera dördüncü kürsüye (Peripatos) yaklaşır; kürsünün basamağında ΠΕΡΙΠΑΤΗΤΙΚΟΙ
  //     (Plutarkhos, Sulla 26.1: οἱ Περιπατητικοὶ; kaynak/plutarkhos_sulla_26_grc.txt satır 8; aksansız büyük harf)
  // Marcus (seriden tanıdık): kısa kıvırcık saç ve kısa kıvırcık sakal, Roma giysisi (diz boyu tunika + koyu kırmızı-kahve pelerin; parlak kırmızı değil);
  //   vazo dili (kırmızı figür, koyu dış kontur), fresk değil. Kürsüye kalkan avuç açık kol yok.
  const FR = 900, SM = 5.0;
  const LK_MAR_V = { rf: true, smooth: true, noBand: true, noInner: true, efeb: true, hairPts: HAIR_EF, beard: 'short', beardPts: BEARD_ARI, noCurls: true,
    garment: 'short', khiton: { col: '#5A2E26', edge: 1.1 }, hemT: .62, noBelt: true, noHemBand: true, jaw: true };
  const CH = [380, 830, 1250, 1660]; // kürsüler (eşit olmayan aralık)
  const PER = 'ΠΕΡΙΠΑΤΗΤΙΚΟΙ';
  function chair(ctx, x) { // basamak + klismos (yandan, sağa bakar): kıvrık arka ayak arkalığa uzanır, kılıç bacaklar
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.fillRect(x - 120, FR - 46, 240, 46); ctx.strokeRect(x - 120, FR - 46, 240, 46);
    const sy = FR - 46 - 112, W = '#8A5432';
    const leg = (pts) => { ctx.beginPath(); spline(ctx, pts, false, .8); ctx.strokeStyle = SK.ink; ctx.lineWidth = 15; ctx.stroke(); ctx.strokeStyle = W; ctx.lineWidth = 9; ctx.stroke(); };
    leg([[x - 58, sy - 150], [x - 64, sy - 80], [x - 56, sy], [x - 70, sy + 60], [x - 92, FR - 48]]); // arka ayak + arkalık
    leg([[x + 54, sy], [x + 66, sy + 60], [x + 90, FR - 48]]); // ön ayak
    ctx.fillStyle = W; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x - 66, sy - 8, 132, 16, 6); ctx.fill(); ctx.stroke(); // oturak
    ctx.beginPath(); ctx.moveTo(x - 66, sy - 156); ctx.quadraticCurveTo(x - 50, sy - 162, x - 44, sy - 146); ctx.quadraticCurveTo(x - 50, sy - 132, x - 66, sy - 134); ctx.closePath(); ctx.fill(); ctx.stroke(); // arkalık tahtası (yandan kalın kıvrım)
    ctx.restore();
    return [x - 60, sy - 128]; // kesenin asıldığı yer (arkalığın üstü, bel hizası)
  }
  plan('P011', (ctx, st) => {
    const t = st.t, tM = PE('P011', 0), tAu = Wd('B05', 'Aurelius'), tMa = Wd('B05', 'maaşlı'), tO = PE('P011', 1);
    // Marcus: iki durak (kürsü 1 ve 2 arkası); yol plan başına çapalı. İkinci kürsünün yeri yürüyüşün ikinci durağından çıkar (el arkalığa tam erişsin)
    const W = S1.once('P011' + st.at, () => {
      const goF = t2 => 1 - ramp(t2, tM - 1.0, tM - .35, E.io2) + ramp(t2, tAu + .15, tAu + .6, E.io2) - ramp(t2, tMa - .9, tMa - .3, E.io2);
      const y0 = yurur({ t0: st.at - 1.5, t1: st.end + 1, x0: 0, dir: 1, s: SM, tip: 'yuru', go: goF });
      const off = (CH[0] - 60 - 20 * SM) - y0(tM).x; return t2 => { const q = y0(t2); return { ...q, x: q.x + off }; };
    });
    const c2 = W(tMa).x + 20 * SM + 60, cx = [CH[0], c2, c2 + 470, c2 + 470 + 390];
    S1.camK(ctx, [[st.at, 620, 560, 1.06], [tM, 560, 556, 1.08], [tAu + .4, 640, 556, 1.06], [tMa + .3, 900, 560, 1.0], [tO - .05, 980, 562, 1.0], [tO + 1.1, cx[3] - 40, 760, 1.5], [st.end + .4, cx[3] - 30, 764, 1.54]], t);
    skyLight(ctx, 900);
    ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, [[-300, 640], [400, 620], [1100, 640], [1800, 624], [2300, 636]], false, .8); ctx.lineTo(2300, 900); ctx.lineTo(-300, 900); ctx.closePath(); ctx.fill();
    stoa(ctx, -300, 2300, FR - 60, 560, 78, 12);
    ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, FR - 40, 2800, 600);
    ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, FR - 40); ctx.lineTo(2400, FR - 40); ctx.stroke();
    const hooks = cx.map(x => chair(ctx, x));
    dipinto(ctx, PER, cx[3], FR - 23, 22, { col: 'rgba(74,48,32,.85)', w: .11, seed: 61 });
    // dördüncü kürsünün oturağında bir rulo (okulun işareti)
    ctx.save(); ctx.translate(cx[3] + 6, FR - 46 - 112 - 20); ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.roundRect(-52, -10, 104, 20, 9); ctx.fill(); ctx.stroke(); ctx.fillStyle = SK.papyrusD; ctx.beginPath(); ctx.ellipse(50, 0, 5, 9, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore();
    const ws = W(t);
    const r1 = ramp(t, tM - .3, tM + .25, E.io2) * (1 - ramp(t, tM + .45, tM + .9, E.io2));
    const r2 = ramp(t, tMa - .3, tMa + .25, E.io2) * (1 - ramp(t, tMa + .45, tMa + .9, E.io2));
    const pelY = FR + 12 - 3 - 44.2 * SM, rest = [ws.x + 5 * SM, pelY + 3 * SM];
    const tgt = r1 > 0 ? lerp2(rest, hooks[0], r1) : r2 > 0 ? lerp2(rest, [hooks[1][0], hooks[1][1]], r2) : rest;
    const placed1 = t > tM + .2, placed2 = t > tMa + .2;
    const f = walkerFig(ws, FR + 12, SM, 1, { sty: STY_ARI, lk: LK_MAR_V, seed: 81, idle: .4, p: { handN: 'fist', torso: .06 + .1 * Math.max(r1, r2), neck: .06 + .12 * Math.max(r1, r2), mouthFlat: true }, ik: { hN: tgt } });
    // pelerin (paludamentum): figürün arkasında, boyundan diz altına; yürürken hafif dalgalanır
    { const { J, M } = joints(ctx, f), nb = jointPt(ctx, M, J.neckB), sh = jointPt(ctx, M, J.shoulder), kn = jointPt(ctx, M, J.LF.knee), sw = Math.sin(ws.faz * TAU) * 6 * ws.go;
      ctx.save(); ctx.fillStyle = '#6A2A22'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.beginPath();
      ctx.moveTo(nb[0] + 6, nb[1] - 4); ctx.quadraticCurveTo(nb[0] - 40, nb[1] + 30, nb[0] - 58 - sw, kn[1] + 20); ctx.lineTo(nb[0] - 22 - sw * .5, kn[1] + 30); ctx.quadraticCurveTo(sh[0] - 10, sh[1] + 120, sh[0] + 18, sh[1] + 6); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
    const J0 = joints(ctx, f);
    figure(ctx, f);
    // keseler: elde kalanlar bilekten sarkar; asılanlar arkalıkta
    const wr = jointPt(ctx, J0.M, J0.J.AN.wr);
    const inHand = 2 - (placed1 ? 1 : 0) - (placed2 ? 1 : 0);
    for (let k = 0; k < inHand; k++) S1.purse(ctx, wr[0] + 8 + k * 22, wr[1] + 48 + k * 8, 22);
    if (placed1) S1.purse(ctx, hooks[0][0] + 4, hooks[0][1] + 46, 22);
    if (placed2) S1.purse(ctx, hooks[1][0] + 4, hooks[1][1] + 46, 22);
  }, { mb: 4 });
})();
