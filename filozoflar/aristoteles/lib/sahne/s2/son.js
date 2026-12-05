// SON seti, SAHİP-2: P035. Bu dosyayı yalnız bu sahip değiştirir.
// Kanca karesinin dönüşü: ikiye bölünmüş kare. Sol: beyaz zeminli lekythos, tabure üstünde kâse (Sokrates; kalan). Sağ: açık zeminde kırmızı figür, uzaklaşan tekne (Aristoteles; giden).
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js; kylix s2/lekythos.js). Her olay PE()/Wd() çapasına bağlı.
'use strict';
(() => {
  const K = () => S2K;
  // P035 · orta · D07 · ikiye bölünmüş kare
  //   D07@ikinci: sağdaki tekne uzaklaşır (küçülür, ufka gider). D07@Sokrates: soldaki kâse söner (rengi yarıya çekilir; silinmez).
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
    // Tur 4: teknede iki kişi oturur (tek başına ayakta figür + sönen kâse 'öldü mü' okundu): arkada kürekçi (adsız, geriye bakar, kürek çeker), önde Aristoteles gidilen yöne bakar
    const fl = by - 26 * bs + 23 * s * .97, row = Math.sin(t * 3);
    ctx.save(); ctx.beginPath(); ctx.rect(-1000, -1000, 4000, by - 14 * bs + 1000); ctx.clip(); // oturanların bacakları gövdenin içinde kalır (suya sarkmaz)
    figure(ctx, K().seated(bx - 60 * bs, fl, s * .95, -1, { sty: STY_ARI, lk: LK_AZT, seed: 36, idle: .4, ik: { hN: [bx - 60 * bs - (14 + 6 * row) * s, fl - 30 * s], hF: [bx - 60 * bs - (12 + 6 * row) * s, fl - 28 * s] } }, { torso: .25 + .12 * row, handN: 'fist', handF: 'fist' }));
    figure(ctx, K().seated(bx + 30 * bs, fl, s, 1, { sty: STY_ARI, lk: LK_ARI, seed: 35, idle: .4 }, { torso: .04, shN: .4, elN: 1.0, shF: .35, elF: 1.0, handN: 'flat', handF: 'flat' }));
    ctx.restore();
    K().boat(ctx, bx, by, bs, 1, { oars: true, oar: Math.sin(t * 3) * .3 }); // gövde oturanların bacaklarını örter
    ctx.restore();
    // sol yarı: lekythos (beyaz zemin), tabure üstünde kâse; 'Sokrates'te söner
    ctx.save(); ctx.beginPath(); ctx.rect(-1000, -400, MX - gap + 1000, 2000); ctx.clip();
    whiteGround(ctx, { x: 520, y: 460, r: 900 });
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 860); ctx.lineTo(MX, 860); ctx.stroke();
    ctx.fillStyle = '#E2D2B2'; ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 2.6; ctx.fillRect(340, 700, 340, 22); ctx.strokeRect(340, 700, 340, 22); // tabure (diphros)
    for (const lx of [362, 640]) { ctx.fillRect(lx, 722, 18, 138); ctx.strokeRect(lx, 722, 18, 138); }
    const fade = .45 * ramp(t, tS - .1, tS + 1.4, E.io2); // Tur 4: kâse silinmez, yalnız söner (renk yarıya çekilir)
    K().kylix(ctx, 510, 680, 320, { tilt: .45, fade });
    ctx.restore();
    // ayraç: dikey altın-okra çift çizgi ve meander şeridi
    ctx.fillStyle = '#EADBBE'; ctx.fillRect(MX - gap - 1, -400, gap * 2 + 2, 2000);
    ctx.fillStyle = 'rgba(176,120,40,.85)'; ctx.fillRect(MX - 5, -400, 10, 2000);
  });
})();
