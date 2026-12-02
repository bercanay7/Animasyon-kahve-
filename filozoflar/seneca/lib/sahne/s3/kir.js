// KIR seti, SAHİP-3: P065. Bu dosyayı yalnız bu sahip değiştirir.
// Yaşlı Paulina: ten fildişi-gri (renk geri çekilir). Hale yok: başın çevresinde ağaç tacı, kuş ya da yuvarlak şekil yok (yalnız düz gök).
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR;
  // P065 · yakın · G03 · Paulina yaşlı, solgun; bahçede (bahçe freski önünde) oturur, yanında boş yer
  //   Ara (eylemsiz 5,6 sn): 'anısına'da başını yanındaki boş yere eğer; 'hayat'ta esinti yaprakları kıpırdatır.
  //   G03@solgundu: yüzünün rengi son kez söner; bahçenin rengi de geri çekilir.
  plan('P065', (ctx, st) => {
    const t = st.t, tS = PE('P065', 0), tA = Wd('G03', 'anısına'), tH = Wd('G03', 'hayat');
    const pale = lerp(.3, 1, ramp(t, tS - .2, tS + 2.0, E.io2)), look = ramp(t, tA - .1, tA + .9, E.io2), wind = ramp(t, tH - .2, tH + .8, E.io2);
    // ara çapalar (izleyici okuması: plan durağandı): 'yaşadı'da bir yaprak düşer; 'yüzü'nde el göğsüne kalkar; 'gece'de başı kalkar, uzağa bakar
    const tYa = Wd('G03', 'yaşadı'), tYu = Wd('G03', 'yüzü'), tG = Wd('G03', 'gece'), hand = ramp(t, tYu - .1, tYu + .8, E.io2) * (1 - ramp(t, tG + .6, tG + 1.4, E.io2)), lift = ramp(t, tG - .1, tG + .8, E.io2);
    baseT(ctx); camAt(ctx, lerp(820, 850, E.sine(st.p)), lerp(530, 520, E.sine(st.p)), lerp(1.25, 1.3, E.sine(st.p)));
    // bahçe freski (Livia'nın bahçesi gibi): düz gök, alçak kafes çit, kenarlarda ağaçlar ve çalılar
    const g = ctx.createLinearGradient(0, -100, 0, 760); g.addColorStop(0, '#A7BBB2'); g.addColorStop(1, '#CBD3C0'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 2600, 1100);
    const sway = k => Math.sin(t * 1.3 + k) * (2 + 10 * wind);
    for (const [x, y, rx, ry, sd] of [[60, 380, 230, 260, 651], [1620, 360, 260, 280, 652], [1350, 560, 200, 140, 653], [-80, 620, 220, 160, 654]]) {
      ctx.save(); ctx.translate(sway(sd), 0); SEN.dabs(ctx, x, y, rx, ry, '#55603F', 120, sd); SEN.dabs(ctx, x + 20, y - 20, rx * .8, ry * .8, '#7F8C63', 70, sd + 5); ctx.restore(); }
    ctx.strokeStyle = F.cream; ctx.lineWidth = 6; for (let x = -200; x < 2200; x += 70) { ctx.beginPath(); ctx.moveTo(x, 700); ctx.lineTo(x + 70, 640); ctx.moveTo(x + 70, 700); ctx.lineTo(x, 640); ctx.stroke(); }
    SEN.brushLine(ctx, [-200, 640], [2200, 640], F.cream, 7, 655); SEN.brushLine(ctx, [-200, 700], [2200, 700], F.cream, 7, 656);
    SEN.brushRect(ctx, -300, 700, 2600, 600, '#A9A27E', 657, { dens: .4 });
    // taş sıra (bench): Paulina solda oturur, sağı boş
    SEN.brushRect(ctx, 420, 800, 900, 40, F.creamD, 658, { strokes: false }); ctx.fillStyle = '#B8A888'; ctx.fillRect(470, 840, 60, 200); ctx.fillRect(1200, 840, 60, 200);
    const sty = { ...SEN.STY_FR_PALE, white: mixCol('#C99A7E', '#CFC6B6', pale), hair: '#6E665C', red: '#4A3326' };
    const s = 10.5, f = { x: 640, y: 800 - 2 * s, s, dir: 1, sty, lk: { ...SEN.LK_PAU, robeCol: '#4A4A40', himCol: '#5E5A50' }, seed: 659, idle: .3, extra: SEN.drape('#5E5A50'),
      p: O.flat({ torso: .2, neck: .16 + .2 * look - .3 * lift, head: .1 + .12 * look - .12 * lift, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)), ch = jointPt(ctx, M, add(J.shoulder, [4, 8])); f.ik = { hN: lerp2([th[0] + 10, th[1] - 12], [ch[0] + 6, ch[1] + 10], hand), hF: [th[0] - 12, th[1] - 6] }; }
    figure(ctx, f);
    // düşen yaprak (başın uzağından, önünden süzülür)
    { const q = ramp(t, tYa, tYa + 3.2, E.lin); if (q > 0 && q < 1) { const lx = 1180 - 260 * q + 40 * Math.sin(q * 9), ly = 330 + 520 * q; ctx.save(); ctx.translate(lx, ly); ctx.rotate(Math.sin(q * 11) * 1.2); ctx.fillStyle = '#6E7A50'; ctx.beginPath(); ctx.ellipse(0, 0, 14, 6, 0, 0, TAU); ctx.fill(); ctx.restore(); } }
    // renk geri çekilir: bütün kare solar (doygunluk düşer)
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${(.25 + .45 * (pale - .45) / .55).toFixed(3)})`; ctx.fillRect(0, 0, CW, CH); ctx.restore();
  });
})();
