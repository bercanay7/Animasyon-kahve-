// SON seti, SAHİP-2: P035. Bu dosyayı yalnız bu sahip değiştirir.
// Kanca karesinin dönüşü: ikiye bölünmüş kare. Sol: beyaz zeminli lekythos, tabure üstünde kâse (Sokrates; kalan). Sağ: açık zeminde kırmızı figür, uzaklaşan tekne (Aristoteles; giden).
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js; kylix s2/lekythos.js). Her olay PE()/Wd() çapasına bağlı.
'use strict';
(() => {
  const K = () => S2K;
  // P035 · orta · D07 · ikiye bölünmüş kare
  //   D07@ikinci: sağdaki tekne uzaklaşır (küçülür, ufka gider). D07@Sokrates: soldaki kâse söner (rengi çekilir, sepya çizgisi kalır).
  //   Ara eylem: plan başında iki yarı ayrık başlar, 'söz'de ortadaki ayraç yerine oturur; tekne baştan hafif iner kalkar.
  plan('P035', (ctx, st) => {
    const t = st.t, tI = PE('P035', 0), tS = PE('P035', 1), tZ = Wd('D07', 'söz');
    baseT(ctx); K().cam(ctx, st, [960, 540, 1.0], [960, 540, 1.04]);
    const MX = 960, gap = lerp(40, 0, ramp(t, tZ - .4, tZ + .4, E.io2));
    // sağ yarı: kırmızı figür dünyası (açık zemin), deniz ve tekne
    ctx.save(); ctx.beginPath(); ctx.rect(MX + gap, -400, 2000, 2000); ctx.clip();
    lightGround(ctx, { x: 1400, y: 420, r: 1100 }); skyLight(ctx, 600);
    const HZ = 600;
    ctx.fillStyle = '#D6B48E'; ctx.beginPath(); spline(ctx, [[MX, HZ], [1300, HZ - 26], [1700, HZ - 14], [2200, HZ - 30]], false, .8); ctx.lineTo(2200, HZ + 4); ctx.lineTo(MX, HZ + 4); ctx.closePath(); ctx.fill();
    K().sea(ctx, MX - 40, 2400, HZ, 1400, t, { n: 30, col: '#A7B0A4' });
    const away = ramp(t, tI - .2, st.end + .5, E.io2), bob = Math.sin(t * 1.4) * 5 * (1 - away);
    const bx = lerp(1300, 1700, away), by = lerp(860, HZ + 16, away) + bob, bs = lerp(1.25, .25, away);
    const s = 3.7 * bs / 1.25;
    figure(ctx, K().standing(bx - 70 * bs, by - 6 * bs, s, 1, { sty: STY_ARI, lk: LK_ARI, seed: 35, idle: .4 }, { shN: .05, elN: .2 }));
    K().boat(ctx, bx, by, bs, 1, { oars: true, oar: Math.sin(t * 3) * .3 });
    ctx.restore();
    // sol yarı: lekythos (beyaz zemin), tabure üstünde kâse; 'Sokrates'te söner
    ctx.save(); ctx.beginPath(); ctx.rect(-1000, -400, MX - gap + 1000, 2000); ctx.clip();
    whiteGround(ctx, { x: 520, y: 460, r: 900 });
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 860); ctx.lineTo(MX, 860); ctx.stroke();
    ctx.fillStyle = '#E2D2B2'; ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 2.6; ctx.fillRect(340, 700, 340, 22); ctx.strokeRect(340, 700, 340, 22); // tabure (diphros)
    for (const lx of [362, 640]) { ctx.fillRect(lx, 722, 18, 138); ctx.strokeRect(lx, 722, 18, 138); }
    const fade = ramp(t, tS - .1, tS + 1.4, E.io2);
    K().kylix(ctx, 510, 680, 320, { tilt: .45, fade });
    ctx.restore();
    // ayraç: dikey altın-okra çift çizgi ve meander şeridi
    ctx.fillStyle = '#EADBBE'; ctx.fillRect(MX - gap - 1, -400, gap * 2 + 2, 2000);
    ctx.fillStyle = 'rgba(176,120,40,.85)'; ctx.fillRect(MX - 5, -400, 10, 2000);
  });
})();
