// DEFTER seti, SAHİP-3: P072. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js). Kapı Y'nin papirüsü ve eli (MAR.MY_M, MAR.fistPen, MAR.oilLamp).
// III.14, Leopold 1908 (kamu malı), kendime_dusunceler_yunanca_leopold.txt satır 00140: "Μηκέτι πλανῶ· οὔτε γὰρ τὰ ὑπομνημάτιά σου μέλλεις ἀναγινώσκειν … σπεῦδε οὖν εἰς τέλος"
// Büyük harfe çevrildi, aksan atıldı; aradaki "… ἀπετίθεσο" (eski Romalı ve Yunanların işleri) anlatımda yok, satırda da yok.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  window.s3m_LINES314 = ['ΜΗΚΕΤΙ ΠΛΑΝΩ', 'ΟΥΤΕ ΓΑΡ ΤΑ ΥΠΟΜΝΗΜΑΤΙΑ', 'ΣΟΥ ΜΕΛΛΕΙΣ ΑΝΑΓΙΝΩΣΚΕΙΝ', 'ΣΠΕΥΔΕ ΟΥΝ ΕΙΣ ΤΕΛΟΣ'];
  const L = window.s3m_LINES314, LH = 26, LS = .26, DY = 58, X0 = 330, Y0 = 62;
  // satır zamanları: [başla, bitir]
  const times = () => [[Wd('G08', 'oyalanma'), Wd('G08', 'artık', 0, true)], [Wd('G08', 'bu'), Wd('G08', 'notlarını', 0, true)], [Wd('G08', 'notlarını', 0, true) + .05, Wd('G08', 'okumayacaksın', 0, true)], [Wd('G08', 'sona'), Wd('G08', 'acele') + .1]];
  // papirüs (yerel koordinat 0..1100 × 0..400); prog: satır oranları; roll: sağ uçtan sarılma 0..1
  window.s3m_papyrus314 = (ctx, prog, roll = 0, o = {}) => {
    const M0 = ctx.getTransform(); ctx.save(); ctx.setTransform(M0.multiply(MAR.MY_M));
    ctx.fillStyle = '#B48E62'; ctx.fillRect(-1600, -1400, 4600, 3400);
    { const r = rng(4); ctx.strokeStyle = 'rgba(120,84,46,.22)'; ctx.lineWidth = 3; for (let i = 0; i < 26; i++) { const y = -280 + i * 42 + r() * 10; ctx.beginPath(); ctx.moveTo(-500, y); ctx.bezierCurveTo(200, y + 18, 800, y - 14, 1900, y + 6); ctx.stroke(); } }
    const rx = lerp(1100, 70, E.io2(roll)), rr = lerp(36, 64, roll);
    ctx.fillStyle = 'rgba(90,60,30,.25)'; ctx.fillRect(-60, 24, rx + 60 + 100, 420);
    ctx.save(); ctx.beginPath(); ctx.rect(-80, -20, rx + 80, 460); ctx.clip();
    ctx.fillStyle = '#EFE0B4'; ctx.fillRect(0, 0, 1100, 400);
    { const r = rng(12); ctx.lineWidth = 2; for (let i = 0; i < 70; i++) { const y = r() * 400; ctx.strokeStyle = `rgba(150,120,70,${.10 + r() * .1})`; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1100, y + (r() - .5) * 4); ctx.stroke(); } }
    // önceki sütun (soluk, okunmaz)
    MAR.MY_OLD[1].forEach((s, i) => dipinto(ctx, s, 50, 44 + i * 19.5, 11, { col: 'rgba(70,46,24,.45)', align: 'left', w: .1, ls: .22, seed: 48 + i }));
    L.forEach((s, i) => { const p = prog[i]; if (p > 0) dipinto(ctx, s, X0, Y0 + i * DY + LH / 2, LH, { col: '#2A1A10', align: 'left', p, w: .075, ls: LS, seed: 15 + i }); });
    ctx.restore();
    // sol sarılı uç ve (sarılırken) sağdan gelen rulo
    { const g = ctx.createLinearGradient(0, 0, -70, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(-70, -14, 70, 428); }
    { const g = ctx.createLinearGradient(rx, 0, rx + rr * 2, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(rx, -14 - (rr - 36) * .4, rr * 2, 428 + (rr - 36) * .8); }
    ctx.restore();
  };
  const tipOf = (li, p) => { const s = L[li], n = [...s].length; return [X0 + MAR.dipX(s, LH, p, LS), Y0 + li * DY + LH * .5 + Math.sin(p * n * PI * 2) * LH * .22]; };
  // P072 · yakın · G08 · Defter: III.14 satırı yazılır (ΜΗΚΕΤΙ ΠΛΑΝΩ…)
  //   (ara) 'Marcus'ta kamera papirüse iner, kalem bekler. G08@Oyalanma: kalem iner, ilk satır. 'bu notlarını' ikinci ve üçüncü satır.
  //   G08@okumayacaksın: satır biter, kalem durur (kıpırdamaz). 'Sona doğru' son satır hızla. G08@acele: kalem kalkar, papirüs sağdan sarılır.
  plan('P072', (ctx, st) => {
    const t = st.t, T = times(), tA = PE('P072', 2), prog = T.map(([a, b]) => clamp((t - a) / (b - a)));
    let li = 0; for (let i = 0; i < T.length; i++) if (t >= T[i][0]) li = i;
    const p = prog[li]; let tip = tipOf(li, p), lift = 0;
    if (t < T[0][0]) { const u = ramp(t, st.at, T[0][0], E.io2); tip = lerp2([X0 + 300, -60], tipOf(0, 0), u); lift = 1 - u; }
    else if (p >= 1 && li < T.length - 1) { const u = ramp(t, T[li][1] + (li === 2 ? .35 : 0), T[li + 1][0], E.io2); tip = lerp2(tip, tipOf(li + 1, 0), u); lift = Math.sin(u * PI) * .8; }
    const roll = ramp(t, tA + .1, st.end - .2, E.lin), away = ramp(t, tA - .1, tA + .8, E.io2);
    if (li === T.length - 1 && p >= 1) lift = .8 * away;
    baseT(ctx);
    const tw = MAR.myPl(tip[0], tip[1]), c0 = MAR.myPl(X0 + 280, Y0 + 90);
    camAt(ctx, lerp(c0[0], tw[0], .3) - 40 - 260 * roll, lerp(c0[1], tw[1], .4) + 70, lerp(1.4, 1.5, E.sine(st.p)) - .15 * roll);
    window.s3m_papyrus314(ctx, prog, roll);
    const lp = MAR.myPl(1180, -60);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] - 60, lp[1] + 120, 700, 'rgba(255,214,150,.7)'); ctx.restore();
    MAR.oilLamp(ctx, lp[0] - 40, lp[1] - 10, 1.4, t, { br: 1, R: 300 });
    MAR.fistPen(ctx, [tw[0] + 600 * away, tw[1] - 16 * lift + 320 * away], Math.atan2(.5, .86) + .04 * Math.sin(t * 1.3), .95);
  }, { over: (ctx, st) => kunye(ctx, 'Kendime Düşünceler III.14', st.lt, st.d) });
})();
