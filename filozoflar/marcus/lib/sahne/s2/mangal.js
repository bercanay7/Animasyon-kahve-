// MANGAL seti, SAHİP-2: P045, P048, P049. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım: window.s2cadir_K (cadir.js): mühürlü demet (mühür ve kordon koyu toprak, kırmızı değil), kalemsiz yumruk.
// Kitap yakma okunmasın: yalnız üç bağlı tomar + bir kapalı tablet; kitap yok, sayfa yok, mektup hiç açılmaz. Alev tek renk (FIRE), yalnız bu sette.
'use strict';
(() => {
  const K = () => window.s2cadir_K;
  const FIRE = MAR.FIRE;
  // zemin: çadır bezinin alt duvarı + mangal (MAR.mangal'ın parçaları; demet bizim kopyamız)
  function base(ctx, t, heat) {
    MAR.tentInterior(ctx, t, { FL: 820, eave: -60 });
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1000, 640, 900, `rgba(255,180,110,${(.3 + .4 * heat).toFixed(3)})`); ctx.restore();
    MAR.brazier(ctx, 1000, 640, 1.25, t, { heat });
  }
  // kül: kararmış, yassı tomar kalıntısı (gri-kahve), a ile söner
  function ash(ctx, x, y, k, a, t) {
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.scale(k, k);
    const r = rng(77);
    for (let i = 0; i < 14; i++) { const xx = -150 + r() * 300, yy = -10 + r() * 30; ctx.fillStyle = r() < .5 ? '#5A5048' : '#3E342C'; ctx.beginPath(); ctx.ellipse(xx, yy, 18 + r() * 26, 5 + r() * 5, (r() - .5) * .4, 0, TAU); ctx.fill(); }
    ctx.fillStyle = `rgba(240,120,40,${(.5 + .5 * Math.sin(t * 3)) * .6})`; for (let i = 0; i < 6; i++) { const xx = -120 + r() * 240; ctx.fillRect(xx, 4 + r() * 10, 8, 2); }
    ctx.restore();
  }

  // P045 · ayrıntı · E06 · Mangal: el demetin üstünde durur, açmaz; demet korlara bırakılır, kararır (görüntü yakmaz)
  //   'Marcus'ta el demetin üstüne iner; E06@okumuyor: el durur (açmaz); E06@yok: demet korlara itilir; 'ettiriyor'da kararır, duman
  plan('P045', (ctx, st) => {
    const t = st.t, u = st.p, tO = PE('P045', 0), tY = PE('P045', 1), tE = Wd('E06', 'ettiriyor');
    baseT(ctx); camAt(ctx, lerp(1060, 1040, E.sine(u)), lerp(540, 560, E.sine(u)), lerp(1.45, 1.52, E.sine(u)));
    const push = ramp(t, tY - .2, tY + .9, E.io2), dark = ramp(t, tE - .2, st.end + .5, E.io2);
    base(ctx, t, .45 + .2 * push);
    const bx = lerp(1180, 1010, push), by = lerp(560, 600, push);
    K().sealedBundle(ctx, bx, by, .9, { char: dark * .9 });
    MAR.smoke(ctx, 940, 560, t, dark * .8, 4);
    // el: sağ üstten iner, yumruk demetin üstünde durur (avuç kapalı, parmak açılmaz); itince geri çekilir
    const down = ramp(t, st.at, tO, E.out2), away = ramp(t, tY + .5, tY + 1.6, E.io2);
    const p = [bx - 40 + 260 * away, lerp(250, by - 120, down) - 300 * away];
    K().fist(ctx, p, -1.0, 1.15);
  });

  // P048 · yakın · E08@İki · Ammianus: mühürlü demet açılmadan alevde (kapak B'nin karesi)
  //   'tarihçiye'de korlar canlanır, duman; E08@mühürleri: kamera mührün üstüne iter; E08@yakıldı: alev demeti sarar
  plan('P048', (ctx, st) => {
    const t = st.t, u = st.p, tM = PE('P048', 0), tY = PE('P048', 1), tT = Wd('E08', 'tarihçiye');
    baseT(ctx);
    const push = ramp(t, tM - .3, tM + 1.2, E.io2);
    camAt(ctx, lerp(1000, 1100, push), lerp(560, 640, push), lerp(1.25, 1.9, push) + .03 * E.sine(u));
    const heat = .4 + .3 * ramp(t, tT - .2, tT + 1, E.io2), fire = ramp(t, tY - .15, tY + 1.0, E.io2);
    base(ctx, t, heat + .3 * fire);
    MAR.smoke(ctx, 860, 560, t, .25 + .5 * ramp(t, tT, tT + 1.5, E.io2), 2);
    K().sealedBundle(ctx, 1010, 590, 1.1, { char: fire * .7 });
    MAR.flame(ctx, 860, 600, 300, t, fire, 3);
    if (fire > .3) MAR.flame(ctx, 960, 585, 220, t + .7, (fire - .3) / .7 * .8, 7);
  }, { over: (ctx, st) => kunye(ctx, 'Ammianus Marcellinus XXI.16.11', st.lt, st.d) });

  // P049 · ayrıntı · E09 · Kor ve kül; duman yükselir, boş mangal
  //   'Hangisi'de son alev; E09@bilmiyoruz: alev söner; 'okunmadan'da kor bir kez parlar; 'adları'nda kül pulu kalkar; E09@bilmiyor: son duman kıvrılır
  plan('P049', (ctx, st) => {
    const t = st.t, u = st.p, tB = PE('P049', 0), tS = PE('P049', 1), tO = Wd('E09', 'okunmadan'), tA = Wd('E09', 'adları');
    baseT(ctx); camAt(ctx, lerp(1000, 1020, E.sine(u)), lerp(600, 580, E.sine(u)), lerp(1.5, 1.42, E.sine(u)));
    const fire = 1 - ramp(t, st.at, tB + .6, E.io2), puls = Math.exp(-Math.pow((t - tO - .4) / .5, 2));
    base(ctx, t, .25 + .3 * fire + .35 * puls);
    ash(ctx, 1010, 600, 1, 1 - .5 * ramp(t, tA, st.end, E.lin), t);
    MAR.flame(ctx, 960, 595, 160, t, fire * .6, 5);
    // son duman: tek ince kıvrım, 'bilmiyor'da yükselip söner
    MAR.smoke(ctx, 950, 590, t, .6 * (1 - ramp(t, tS + .4, st.end + .4, E.io2)) + .2 * fire, 6);
    // kül pulu: 'adları'nda bir pul yukarı süzülür
    const fl = ramp(t, tA - .1, tA + 2.6, E.lin); if (fl > 0 && fl < 1) { ctx.save(); ctx.globalAlpha = 1 - fl; ctx.fillStyle = '#6A5E54'; ctx.translate(1040 + Math.sin(fl * 6) * 30, 590 - fl * 360); ctx.rotate(fl * 5); ctx.fillRect(-9, -3, 18, 6); ctx.restore(); }
  }, { tr: trOf('P049') });
})();
