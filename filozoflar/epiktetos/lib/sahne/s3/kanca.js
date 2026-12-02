// KANCA seti, SAHİP-3: P054, P072. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar window.S3 (kaynak.js) ve epk.js'ten (kDraw, grabArm, bracelet).
// Kelsos'un anlatısı: efendinin elleri ve altın halka; efendinin yüzü hiç görünmez; kırık ve kan yok.
'use strict';
(() => {
  // P054 · yakın · G01 · Bacak sahnesinin donmuş karesi (A01'in karesi)
  //   G01@bacak: kare bir sayfaya (pano) dönüşür: küçülür, kenarı belirir, P055'teki panonun yerine oturur
  plan('P054', (ctx, st) => {
    const S3 = window.S3, t = st.t, tB = PE('P054', 0), m = ramp(t, tB - .05, tB + .95, E.io3), u = E.sine(st.p);
    baseView(ctx);
    epkGlaze(ctx, { x: 1200, y: 420, r: 1400 }); wallBand(ctx, 130); epkFloor(ctx, 920);
    const r = [lerp(0, 700, m), lerp(0, 250, m), lerp(1920, 560, m), lerp(1080, 330, m)];
    // donmuş kare: figürler kıpırdamaz (still); kamera ilk saniyeden yavaşça yaklaşır, kandil alevi kıpırdar
    S3.panel(ctx, ...r, lerp(800, 780, m), lerp(740, 760, m), lerp(1.9, 2.0, m) + .05 * u * (1 - m), c => S3.kancaWorld(c, t, .35, { still: true, lamp: false }), { dim: .12 * m, frame: m > .02 });
    if (m > 0 && m < 1) { ctx.save(); ctx.strokeStyle = `rgba(14,9,7,${(.5 * Math.sin(m * PI)).toFixed(3)})`; ctx.lineWidth = 10; ctx.strokeRect(r[0] - 6, r[1] - 6, r[2] + 12, r[3] + 12); ctx.restore(); }
  }, { mb: 4 });

  // P072 · orta · H04 · Bacak sahnesi son kez: efendinin elleri, altın halka
  //   H04@zalim: halka parlar · ara: H04@seviyoruz eller sıkılaşır (bacak biraz daha zorlanır), kamera halkaya yaklaşır
  plan('P072', (ctx, st) => {
    const S3 = window.S3, t = st.t, tZ = PE('P072', 0), tS = Wd('H04', 'seviyoruz'), u = E.sine(st.p);
    const push = ramp(t, tS - .3, tZ + .6, E.io2), bend = .38 + .14 * ramp(t, tS - .2, tS + 1.6, E.io2);
    baseView(ctx); camAt(ctx, lerp(960, 900, push), lerp(560, 620, push), lerp(1.0, 1.18, push) + .03 * u);
    const R = S3.kancaWorld(ctx, t, bend, { sm: .45 });
    S3.ringGlow(ctx, R, ramp(t, tZ - .1, tZ + .35, E.out3) * (1 - .4 * ramp(t, tZ + .8, st.end, E.io2)), t);
  }, { mb: 4 });
})();
