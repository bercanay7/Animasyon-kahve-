// KONUSMA seti, SAHİP-2: P036, P037, P038, P039. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım: window.s2cadir_K (cadir.js), Dio'nun rulosu window.s2dio_ruloSahne (dio.js).
// Tuna ordugâhı (MAR.campLandscape panosu). Marcus alçak kürsüde, iki eliyle açık ruloyu tutar: dirsekler bükük, eller göğüs altında; kol öne UZANMAZ (Roma selamı).
// Askerler dağınık (farklı uzaklık, boy ve duruş; saf yok), siluetler değmez.
'use strict';
(() => {
  const K = () => window.s2cadir_K;
  const s = 3.0, MX = 470, MGY = 935; // Marcus kürsüde
  // açık rulo: iki dikey sarılı uç (ellerde) ve aradaki kâğıdın arka yüzü (yazı görünmez); w rüzgâr dalgası
  function openScroll(ctx, a, b, s, w, t) {
    const h = 11 * s;
    ctx.fillStyle = '#E2D2A6'; ctx.beginPath(); ctx.moveTo(a[0], a[1] - h / 2);
    for (let i = 0; i <= 8; i++) { const u = i / 8; ctx.lineTo(lerp(a[0], b[0], u), lerp(a[1], b[1], u) - h / 2 + Math.sin(u * PI) * (-1.2 * s + w * Math.sin(t * 9 + u * 5) * 1.4 * s)); }
    for (let i = 8; i >= 0; i--) { const u = i / 8; ctx.lineTo(lerp(a[0], b[0], u), lerp(a[1], b[1], u) + h / 2 + Math.sin(u * PI) * (-.6 * s + w * Math.sin(t * 9 + u * 5 + .6) * 1.2 * s)); }
    ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(120,90,50,.6)'; ctx.lineWidth = .35 * s; ctx.stroke();
    for (const p of [a, b]) { ctx.fillStyle = '#C9AE76'; ctx.fillRect(p[0] - 1.1 * s, p[1] - h / 2 - 1.4 * s, 2.2 * s, h + 2.8 * s); ctx.fillStyle = '#7A5A34'; ctx.fillRect(p[0] - .5 * s, p[1] - h / 2 - 2.4 * s, 1 * s, h + 4.8 * s); }
  }
  // Marcus okuyor: o.up (baş rulodan kalkar), o.open (rulo açılır 0..1), o.wind, o.nod
  function marcusReads(ctx, t, o = {}) {
    const k = K(), op = o.open ?? 1;
    // kürsü (alçak tahta platform; basamak yok, çapraz yok)
    ctx.fillStyle = '#6A4C34'; ctx.fillRect(MX - 150, MGY, 300, 30); ctx.fillStyle = '#4E3624'; ctx.fillRect(MX - 150, MGY + 26, 300, 8);
    let A = null, B = null;
    k.stand(ctx, { x: MX, gy: MGY, s, dir: 1, lk: MAR.LK_MAR, seed: 17, extra: MAR.drape ? null : null, p: { handN: 'fist', handF: 'fist', neck: lerp(.3, .02, o.up || 0) + (o.nod || 0), head: lerp(.26, -.04, o.up || 0) + (o.nod || 0) * .6, ...(o.blink != null ? { blink: o.blink } : {}) },
      hands: sh => { A = [sh[0] + 9.5 * s, sh[1] + 19 * s]; B = [A[0] + lerp(1.5, 8, op) * s, A[1] - .6 * s]; return [A, B]; } });
    openScroll(ctx, A, B, s, o.wind || 0, t);
    return { A, B };
  }
  // dinleyen askerler (dağınık; çoğu Marcus'a, ikisi yana dönük); sh: kalkan indirme 0..1 (tek asker)
  const SOLS = [[980, 800, 1.45, -1, 81], [1160, 780, 1.35, 1, 82], [1330, 822, 1.55, -1, 83], [1560, 792, 1.4, -1, 85], [860, 882, 1.9, -1, 89], [1240, 902, 2.0, -1, 90], [1525, 872, 1.85, 1, 91], [1790, 885, 1.9, -1, 92], [1050, 975, 2.6, -1, 87], [1400, 990, 2.75, -1, 84], [1680, 985, 2.6, -1, 86]];
  function scutum(ctx, p, s, a) { ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(a); ctx.fillStyle = '#6A3A26'; ctx.beginPath(); ctx.moveTo(-6 * s, -24 * s); ctx.quadraticCurveTo(0, -26 * s, 6 * s, -24 * s); ctx.lineTo(6 * s, 24 * s); ctx.quadraticCurveTo(0, 26 * s, -6 * s, 24 * s); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = MAR.FR.ochreD; ctx.lineWidth = 1 * s; ctx.stroke(); ctx.fillStyle = '#8C6A3E'; ctx.beginPath(); ctx.ellipse(0, 0, 2.6 * s, 3.4 * s, 0, 0, TAU); ctx.fill(); ctx.restore(); }
  function soldiers(ctx, t, o = {}) {
    const k = K();
    SOLS.slice().sort((a, b) => a[1] - b[1]).forEach(([x, gy, ss, d, sd], i) => {
      const isS = sd === 84, low = isS ? (o.shield || 0) : 0;
      let hn = null;
      if (sd === 85 && o.arrive != null && o.arrive < 1) { const w = o.arrive; k.walk(ctx, lerp(1840, x, w), gy, ss, t, -1, k.LK_SOL, { dist: 280 * w, stand: ramp(w, .85, 1, E.lin), seed: sd }); return; }
      k.stand(ctx, { x, gy, s: ss, dir: d, lk: k.LK_SOL, seed: sd, idle: .8, p: { neck: .02 + (sd % 3) * .03, head: (sd % 2) * .04 },
        hands: isS ? (sh => { hn = lerp2([sh[0] + d * 7 * ss, sh[1] + 16 * ss], [sh[0] + d * 3 * ss, sh[1] + 28 * ss], low); return [hn, null]; }) : null });
      if (isS) scutum(ctx, [hn[0] + d * 3 * ss, lerp(hn[1] + 2 * ss, gy - 22 * ss, low)], ss, d * lerp(.0, .22, low));
      void i;
    });
  }
  const camp = (ctx, t, figs) => { ctx.fillStyle = MAR.FR.red; ctx.fillRect(-2000, -2000, 6000, 6000); MAR.campLandscape(ctx, t, { soldiers: figs }); };

  // P036 · geniş · D05 · Tuna ordugâhı: Marcus askerlerin önünde okur; sonra Dio'nun rulosu
  //   'toplayıp'ta son asker yerine yürür; D05@okuyor: rulo açılır; D05@Dio: sıva geçişi, Dio'nun rulosu; D05@kalemiyle: Dio yazar
  plan('P036', (ctx, st) => {
    const t = st.t, u = st.p, tO = PE('P036', 0), tD = PE('P036', 1), tK = PE('P036', 2), tT = Wd('D05', 'toplayıp');
    const m = ramp(t, tD - .4, tD + .5, E.lin);
    const A = c => { baseT(c); camAt(c, lerp(960, 1000, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.12, 1.18, E.sine(u)));
      camp(c, t, cc => { soldiers(cc, t, { arrive: ramp(t, tT - .3, tT + 2.2, E.lin) });
        marcusReads(cc, t, { open: ramp(t, tO - .2, tO + .7, E.io2), up: 1 - ramp(t, tO - .2, tO + .5, E.io2) }); }); };
    const B = c => { const pr = .15 + .85 * ramp(t, tK - .2, st.end, E.lin); window.s2dio_ruloSahne(c, t, clamp((t - tD) / (st.end - tD)), 'konusma', pr, { z: 1.45 }); };
    if (m <= 0) A(ctx); else if (m >= 1) B(ctx); else MAR.plasterWipe(ctx, A, B, m, .55, .5);
  }, { over: (ctx, st) => { const tD = PE('P036', 1); if (st.t > tD) kunye(ctx, 'Cassius Dio 72.23–26', st.t - tD, 99); }, mb: 4 });

  // P037 · orta · D06 · Marcus okur; arkada askerler
  //   'Bu'da göz rulo üstünde; D06@korktuğu: baş rulodan kalkar; 'dostunun'da baş hafifçe iner; D06@öldürmesi: rüzgâr ruloyu kıpırdatır
  plan('P037', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P037', 0), tO = PE('P037', 1), tD = Wd('D06', 'dostunun');
    baseT(ctx); camAt(ctx, lerp(700, 740, E.sine(u)), lerp(735, 728, E.sine(u)), lerp(2.0, 2.1, E.sine(u)));
    const up = ramp(t, tK - .2, tK + .7, E.io2), nod = .12 * ramp(t, tD - .2, tD + .7, E.io2), wind = ramp(t, tO - .2, tO + .4, E.io2) * (1 - .6 * ramp(t, tO + 1.2, tO + 2.5, E.io2));
    camp(ctx, t, c => { soldiers(c, t); marcusReads(c, t, { up, nod, wind }); });
  });

  // P038 · yakın · D07 · Marcus'un yüzü (profil), sakal
  //   'zaman'da kamera yaklaşır; D07@ödülü: göz kapağı iner (ağır kırpış); 'kaybedecek'te baş hafifçe iner
  plan('P038', (ctx, st) => {
    const t = st.t, u = st.p, tO = PE('P038', 0), tKb = Wd('D07', 'kaybedecek');
    baseT(ctx);
    const blink = ramp(t, tO - .1, tO + .35, E.io2) * (1 - ramp(t, tO + .9, tO + 1.3, E.io2));
    const nod = .1 * ramp(t, tKb - .2, tKb + .8, E.io2);
    // baş: kürsüdeki Marcus'un başı (sahne koordinatı ~ (MX+?, MGY-88s)); kamera başa yakın
    camAt(ctx, MX + 4 * s, MGY - 93 * s, lerp(4.6, 5.0, E.sine(u)));
    camp(ctx, t, c => marcusReads(c, t, { up: 1, nod, blink }));
  });

  // P039 · geniş · D07@kendisine · Askerler dinler; vexillum
  //   'haksızlık'ta bir asker başını kaldırır; D07@affetmeyi: bir asker kalkanını indirir, kamera geri çekilir
  plan('P039', (ctx, st) => {
    const t = st.t, u = st.p, tA = PE('P039', 0);
    const back = ramp(t, tA - .1, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(1420, 1100, back), lerp(860, 610, back), lerp(2.2, 1.4, back));
    camp(ctx, t, c => { soldiers(c, t, { shield: ramp(t, tA - .2, tA + .9, E.io2) }); marcusReads(c, t, { up: 1 }); });
  });
})();
