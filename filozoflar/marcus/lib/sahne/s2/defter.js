// DEFTER seti, SAHİP-2: P053. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Defter: MAR.papyrus (kapı Y; önceki sütunlar VI.27–29) üstüne bugünün satırları.
// IX.42 Yunancası: kaynak/metin/kendime_dusunceler_yunanca_leopold.txt satır 00844 (Leopold 1908, kamu malı):
//   "ὅταν ὡς ἀπίστῳ ἢ ἀχαρίστῳ μέμφῃ, εἰς σεαυτὸν ἐπιστρέφου" → büyük harf, aksansız, ῳ/ῃ → ΩΙ/ΗΙ (MAR.MY_LINES ile aynı yazım).
'use strict';
(() => {
  const L = ['ΟΤΑΝ ΩΣ ΑΠΙΣΤΩΙ', 'Η ΑΧΑΡΙΣΤΩΙ ΜΕΜΦΗΙ', 'ΕΙΣ ΣΕΑΥΤΟΝ', 'ΕΠΙΣΤΡΕΦΟΥ'];
  const LH = 28, LS = .26, DY = 52, X0 = 620, Y0 = 70;
  const tipOn = (li, p) => { const s = L[li], n = [...s].length; return [X0 + MAR.dipX(s, LH, p, LS), Y0 + li * DY + LH * .5 + Math.sin(p * n * PI * 2) * LH * .22]; };
  // P053 · yakın · E13 · Defter: IX.42 satır satır yazılır
  //   'Defterinde'de el kadraja girer; E13@sayfa: kalem iner; 'birini' → 'dön' dört satır; E13@dön: kalem durur, kamera ele kayar; E13@sendin: el kalemi bırakır
  plan('P053', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P053', 0), tD = PE('P053', 1), tY = PE('P053', 2);
    const T = [[Wd('E13', 'birini'), Wd('E13', 'güvenilmez', 0, true)], [Wd('E13', 'ya'), Wd('E13', 'suçladığında', 0, true)], [Wd('E13', 'kendine'), Wd('E13', 'kendine', 0, true)], [Wd('E13', 'kendine', 0, true) + .05, tD + .35]];
    const prog = T.map(([a, b]) => clamp((t - a) / (b - a)));
    let li = 0; for (let i = 0; i < T.length; i++) if (t >= T[i][0]) li = i;
    let tip = tipOn(li, prog[li]), lift = 0;
    if (prog[li] >= 1 && li < T.length - 1) { const v = ramp(t, T[li][1], T[li + 1][0], E.io2); tip = lerp2(tip, tipOn(li + 1, 0), v); lift = Math.sin(v * PI) * .8; }
    if (t < T[0][0]) { const v = ramp(t, tS - .4, tS + .3, E.io2), w = ramp(t, st.at, st.at + 1.2, E.out2); tip = lerp2(lerp2([X0 + 420, -260], [X0 + 120, -20], w), tipOn(0, 0), v); lift = 1 - v; }
    if (li === T.length - 1 && prog[li] >= 1) lift = .35 * ramp(t, T[li][1], T[li][1] + .5, E.io2);
    baseT(ctx);
    const tw = MAR.myPl(tip[0], tip[1]), c0 = MAR.myPl(X0 + 240, Y0 + 70);
    const toHand = ramp(t, tD - .1, tD + 1.2, E.io2), a = Math.atan2(.5, .86), hw = [tw[0] + Math.cos(a) * 95, tw[1] + Math.sin(a) * 95];
    const cx = lerp(lerp(c0[0], tw[0], .35) - 60, hw[0], toHand), cy = lerp(lerp(c0[1], tw[1], .45) + 70, hw[1] - 20, toHand);
    camAt(ctx, cx, cy, lerp(1.45, 2.05, toHand) + .05 * E.sine(u));
    ctx.fillStyle = '#B48E62'; ctx.fillRect(-2000, -2000, 6000, 5000);
    MAR.papyrus(ctx, [0, 0, 0]);
    { const M0 = ctx.getTransform(); ctx.save(); ctx.setTransform(M0.multiply(MAR.MY_M));
      L.forEach((s, i) => { if (prog[i] > 0) dipinto(ctx, s, X0, Y0 + i * DY + LH / 2, LH, { col: '#2A1A10', align: 'left', p: prog[i], w: .075, ls: LS, seed: 60 + i }); });
      ctx.restore(); }
    const lp = MAR.myPl(1180, -60);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] - 60, lp[1] + 120, 700, 'rgba(255,214,150,.7)'); ctx.restore();
    MAR.oilLamp(ctx, lp[0] - 40, lp[1] - 10, 1.4, t, { br: 1, R: 300 });
    // 'sendin': el kalemi bırakır: kalem kâğıtta yatar, yumruk gevşer ve hafifçe geri çekilir
    const rel = ramp(t, tY - .15, tY + .6, E.io2);
    const tipW = [tw[0], tw[1] - 16 * lift];
    if (rel <= 0) MAR.fistPen(ctx, tipW, a + .04 * Math.sin(t * 1.3), .95);
    else {
      ctx.strokeStyle = '#7A5A34'; ctx.lineWidth = 7 * .95; ctx.lineCap = 'round'; const pa = a - .05;
      ctx.beginPath(); ctx.moveTo(tipW[0] + 14, tipW[1] + 6 * rel); ctx.lineTo(tipW[0] + Math.cos(pa) * 230 * .95, tipW[1] + Math.sin(pa) * 230 * .95 - 32 * (1 - rel) + 6 * rel); ctx.stroke();
      window.s2cadir_K.fist(ctx, [tipW[0] + 70 * rel, tipW[1] - 10 - 40 * rel], a + .08 * rel, .95);
    }
  }, { over: (ctx, st) => kunye(ctx, 'Kendime Düşünceler IX.42', st.lt, st.d) });
})();
