// EV seti, SAHİP-1: P025. Bu dosyayı yalnız bu sahip değiştirir.
// Sokrates'in evi: Ksanthippe ve üç oğul (işaretli canlandırma). Hassasiyet: kucağında çocuk + başın çevresinde yuvarlak motif yok (Meryem ikonası okunmasın):
// en küçük oğul kucakta değil, annesinin elini tutarak yanında durur; başların arkasında ışık, halka, kemer yok.
'use strict';
(() => {
  // P025 · geniş · C06@Evde · Ev: Ksanthippe ve üç oğul (biri neredeyse yetişkin, ikisi çocuk); kapı aralık
  //   (ara) 'karısı': Ksanthippe başını kapıya çevirir · 'üç oğlu': ortanca oğul yerdeki aşık kemiklerini bırakıp bakar · 'vardı': büyük oğul kapıya bir adım atar
  //   C06@getirmedi: kesme: mahkemede Sokrates yalnız (kürsüde tek başına, çevresi boş)
  plan('P025', (ctx, st) => {
    const t = st.t, tK = Wd('C06', 'karısı'), tU = Wd('C06', 'üç'), tV = Wd('C06', 'vardı'), tG = S1.ev('P025', 0);
    if (t >= tG) { // kesme: mahkeme, Sokrates yalnız
      const u = clamp((t - tG) / Math.max(.1, st.end - tG));
      S1.cam(ctx, 960, 600, lerp(1.05, 1.12, E.sine(u)));
      S1.court(ctx, t, 1.12, { silence: -1e9, gap: [700, 1220], gapRow: 4 });
      const top = S1.bema(ctx, 960, 860, 1.0);
      S1.fig(ctx, S1.F(960, top, 2.8, 1, LK_SOK, { shN: .05, elN: .3, head: .02 }, { seed: 3 }), 'rgba(10,12,20,.42)');
      return;
    }
    const cz = lerp(1.0, 1.07, E.sine(st.p));
    S1.cam(ctx, lerp(940, 980, E.sine(st.p)), 560, cz);
    nightGlaze(ctx, { x: 700, y: 360, r: 1300, cool: 'rgba(52,60,82,.34)' });
    // oda: kil sıvalı duvar, sağda aralık kapı (avludan ışık), duvarda asılı küçük testi; yerde ocak taşı
    ctx.fillStyle = '#2A150C'; ctx.fillRect(-400, 120, 2800, 700);
    ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2; for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(-400, 220 + k * 130); ctx.lineTo(2400, 220 + k * 130); ctx.stroke(); }
    const door = .35 + .05 * Math.sin(t * .8);
    ctx.fillStyle = '#0B0605'; ctx.fillRect(1560, 330, 200, 490);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1600, 640, 360, 'rgba(200,120,60,.2)'); ctx.restore();
    ctx.fillStyle = 'rgba(232,160,100,.75)'; ctx.fillRect(1560, 330, 200 * door, 490);
    ctx.fillStyle = '#6E331B'; ctx.save(); ctx.translate(1560 + 200 * door, 330); ctx.fillRect(0, 0, 200 * (1 - door) * .9, 490); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(0, 0, 200 * (1 - door) * .9, 490); ctx.restore();
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 6; ctx.strokeRect(1552, 322, 216, 500);
    amphora(ctx, 300, 440, .55, '#8E4826', SK.ink);
    S1.floor(ctx, 820, { fill: '#160C08' });
    const T = 'rgba(10,12,20,.38)';
    // Ksanthippe: ayakta, küçük oğlu elinden tutar; 'karısı'nda başını kapıya çevirir
    const tk = ramp(t, tK - .1, tK + .6, E.io2);
    const fX = S1.F(760, 900, 4.6, 1, S1.woman(0, { robeCol: '#8E4826', himCol: '#4A2414' }), { head: -.05 + .12 * tk, neck: .05, shN: .1, elN: .3, shF: .05, elF: .25, handN: 'flat' }, { seed: 120 });
    S1.fig(ctx, fX, T);
    // en küçük oğul (annesinin yanında, elini tutar; kucakta değil)
    S1.fig(ctx, S1.F(850, 900, 2.5, -1, S1.youth(0, { headS: 1.25, himation: false }), { shN: .7, elN: .2, head: .1 + .1 * Math.sin(t * 1.3), shF: .1, elF: .3 }, { seed: 121 }), T);
    // ortanca oğul: yerde oturur, aşık kemikleriyle oynar; 'üç'te başını kaldırır
    const lu = ramp(t, tU - .1, tU + .5, E.io2), play = Math.sin(t * 5) * (1 - lu);
    S1.fig(ctx, S1.seat(500, 900, 2.6, 1, S1.youth(1, { headS: 1.2, himation: false }), { hipN: 1.5, knN: 2.6, hipF: 1.4, knF: 2.5, torso: .3 - .25 * lu, neck: .3 - .3 * lu, head: .3 - .35 * lu, shN: .9 + .1 * play, elN: .3 }, { seed: 122, noDrape: true }), T);
    for (let k = 0; k < 4; k++) { ctx.fillStyle = SK.clayL; ctx.beginPath(); ctx.ellipse(580 + k * 18, 893 - (k % 2) * 3, 5, 3.5, k, 0, TAU); ctx.fill(); }
    // büyük oğul (neredeyse yetişkin): kapının yanında; 'vardı'da kapıya bir adım
    const st1 = ramp(t, tV - .1, tV + .8, E.lin);
    S1.walk(ctx, 1260, 900, 4.1, 1, 34 * 4.1 * .5 * st1, S1.youth(2), { tint: T, stand: 1 - Math.sin(st1 * PI) * .9, seed: 123, p: { head: -.02 } });
  }, { over: () => {} });
})();
