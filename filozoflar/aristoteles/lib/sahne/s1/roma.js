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
    garment: 'short', khiton: { col: '#7A3A2E', edge: 1.1 }, hemT: .62, noBelt: true, noHemBand: true, jaw: true };
  const CH = [760, 1110, 1470, 1820]; // kürsüler (eşit olmayan aralık; Marcus önde solda)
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
    const t = st.t, tM = PE('P011', 0), tAu = Wd('B05', 'Aurelius'), tMa = Wd('B05', 'maaşlı'), tO = Wd('B05', 'okul', 1); // planlar.json B05@okul ilk önek eşleşmesi 'okullarına'ya (67,1) düşüyor; kastedilen 'bu okul' (ikinci geçiş)
    // tur 4: Marcus önde ve büyük (imparator okunsun): defne tacı, mor-kırmızı paludamentum; kese yok, atama belgesi (rulo) uzatır
    const sM = 6.4, gyM = FR + 90, cx = CH;
    const W = S1.once('P011m' + st.at, () => S1.pinned(xx => yurur({ t0: st.at - 1.5, t1: st.end + 1, x0: xx, dir: 1, s: sM, tip: 'yuru',
      go: t2 => 1 - ramp(t2, tM - .9, tM - .3, E.io2) }), tM, 560));
    S1.camK(ctx, [[st.at, 700, 600, 1.0], [tM, 720, 600, 1.03], [tMa + .3, 900, 590, 1.0], [tO - .7, 960, 590, 1.0], [tO + .8, cx[3] - 40, 760, 1.5], [st.end + .4, cx[3] - 30, 764, 1.54]], t);
    ctx.fillStyle = '#E9D2AA'; ctx.fillRect(-400, -400, 3600, 1400); skyLight(ctx, 900);
    stoa(ctx, -300, 2800, FR - 60, 560, 78, 15);
    ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, FR - 40, 3600, 700);
    ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, FR - 40); ctx.lineTo(3200, FR - 40); ctx.stroke();
    cx.forEach(x => chair(ctx, x));
    dipinto(ctx, PER, cx[3], FR - 23, 22, { col: 'rgba(74,48,32,.85)', w: .11, seed: 61 });
    ctx.save(); ctx.translate(cx[3] + 6, FR - 46 - 112 - 20); ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.roundRect(-52, -10, 104, 20, 9); ctx.fill(); ctx.stroke(); ctx.fillStyle = SK.papyrusD; ctx.beginPath(); ctx.ellipse(50, 0, 5, 9, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore();
    // Marcus: soldan gelir, 'markus'ta durur ve rulo (atama belgesi) kürsülere doğru uzatır (kol göğüs hizasında; rulo yumrukta dik);
    // 'Aurelius'ta başını kürsülere çevirir (ara eylem), 'maaşlı'da kolu indirir ve ruloyu göğsüne alır (iki elle, dik)
    const ws = W(t), pelY = gyM - 3 - 44.2 * sM;
    const ext = ramp(t, tM - .25, tM + .35, E.io2) * (1 - ramp(t, tMa - .2, tMa + .45, E.io2));
    const look = ramp(t, tAu, tAu + .5, E.io2);
    const chest = { shN: .25, elN: 2.6, handN: 'fist' }; // SAHİP-2 S2K.chest tutuşu
    const p = ext > .02 ? { handN: 'fist', torso: .04, neck: .04 - .05 * look, head: .02 - .05 * look } : { ...chest, neck: .04 - .05 * look, head: .02 - .05 * look };
    const f = walkerFig(ws, gyM, sM, 1, { sty: STY_ARI, lk: LK_MAR_V, seed: 81, idle: .4, p: { ...p, mouthFlat: true },
      ik: ext > .02 ? { hN: lerp2([ws.x + 8 * sM, pelY - 16 * sM], [ws.x + 25 * sM, pelY - 13 * sM], ext) } : {},
      hold: { N: ext > .02 ? rollHold : S1.rollUp } });
    // defne tacı (baş yereli): yapraklar saçın üstünde alından enseye, arkada halka/ışın yok
    f.extra = (G, J) => G.at(J.neckT, J.headA, () => { for (let k = 0; k < 7; k++) { const u = k / 6, x = lerp(4.2, -6.2, u), y = -10.8 - 2.4 * Math.sin(u * PI) - (u < .5 ? 0 : 0), a = lerp(-.9, -2.4, u);
      G.part(c => c.ellipse(x, y, 1.5, .62, a, 0, TAU), { fill: '#6E7A3A', cutW: .18 }); } });
    // pelerin (paludamentum): mor-kırmızı, figürün arkasında boyundan diz altına
    { const { J, M } = joints(ctx, f), nb = jointPt(ctx, M, J.neckB), sh = jointPt(ctx, M, J.shoulder), kn = jointPt(ctx, M, J.LF.knee), sw = Math.sin(ws.faz * TAU) * 6 * ws.go, k = sM / 5;
      ctx.save(); ctx.fillStyle = '#6A2238'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.beginPath();
      ctx.moveTo(nb[0] + 6 * k, nb[1] - 4 * k); ctx.quadraticCurveTo(nb[0] - 66 * k, nb[1] + 24 * k, nb[0] - 84 * k - sw, kn[1] + 26 * k); ctx.lineTo(nb[0] - 20 * k - sw * .5, kn[1] + 34 * k); ctx.quadraticCurveTo(sh[0] - 10 * k, sh[1] + 120 * k, sh[0] + 18 * k, sh[1] + 6 * k); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
    figure(ctx, f);
  }, { mb: 4 });
})();
