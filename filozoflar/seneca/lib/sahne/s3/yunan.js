// YUNAN seti, SAHİP-3: P058, P059. Bu dosyayı yalnız bu sahip değiştirir.
// Kırmızı figür vazo resmi ayrı dünya değil: fresk duvarında küçük çerçeveli pinaks (Sokrates bölümüne bağ). Kâse düz, mat pişmiş toprak:
// ayaksız, parlamasız (kupa/kutsal kâse okunmasın); başın yanında kulp ya da halka yok.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR;
  const PX = { x: 840, y: 330, w: 240, h: 190 };
  const LK_SOK = { rf: true, beard: 'full', old: true, hairCol: '#4A3A32', hairPts: HAIR_BALD, bald: true, noCurls: true, snub: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#6E331B', noHemBand: true };
  // pinaks: siyah zemin, kil renginde ince çerçeve; taburede oturan yaşlı adam kâseyi göğsünün önünde iki eliyle tutar
  const pinax = (ctx, t, lit, warm) => {
    const { x, y, w, h } = PX;
    ctx.fillStyle = 'rgba(40,20,10,.3)'; ctx.fillRect(x + 8, y + 10, w, h);
    ctx.fillStyle = '#5A3E26'; ctx.fillRect(x - 14, y - 14, w + 28, h + 28);
    ctx.fillStyle = C.ink; ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = C.clay; ctx.lineWidth = 2; ctx.strokeRect(x + 8, y + 8, w - 16, h - 16);
    ctx.save(); ctx.beginPath(); ctx.rect(x + 9, y + 9, w - 18, h - 18); ctx.clip();
    ctx.fillStyle = C.clay; ctx.fillRect(x + 9, y + h - 24, w - 18, 4);
    // tabure (kil çizgi)
    ctx.strokeStyle = C.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x + 70, y + 122); ctx.lineTo(x + 120, y + 122); ctx.moveTo(x + 76, y + 122); ctx.lineTo(x + 70, y + h - 24); ctx.moveTo(x + 114, y + 122); ctx.lineTo(x + 120, y + h - 24); ctx.stroke();
    const s = 2.05, f = { x: x + 96, y: y + 118, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 581, idle: .3, p: O.flat({ torso: .08, neck: .1, head: .06, hipN: 1.5, knN: 1.45, hipF: 1.42, knF: 1.4 }) };
    const cup = [x + 150, y + 96];
    f.ik = { hN: [cup[0] - 6, cup[1] + 4], hF: [cup[0] - 14, cup[1] + 6] };
    figure(ctx, f);
    O.cup(ctx, cup[0], cup[1] + 4, 30, { view: .32, warm });
    ctx.restore();
    // aydınlanma: kapalıyken pinaks gölgede
    if (lit < 1) { ctx.fillStyle = `rgba(20,12,8,${(.45 * (1 - lit)).toFixed(3)})`; ctx.fillRect(x - 14, y - 14, w + 28, h + 28); }
  };
  const wall = (ctx, t, lit) => {
    SEN.frescoWall(ctx, 'S3Y', { dado: 860, base: 960, top: 110, phase: 240, mod: [['red', 470], ['vista', 130], ['ochre', 380], ['vista', 130]] });
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 960, 430, 700, `rgba(255,214,150,${(.3 + .4 * lit + .03 * Math.sin(t * 7)).toFixed(3)})`); ctx.restore();
  };
  // P058 · ayrıntı · F15 · Fresk duvarında küçük çerçeveli kırmızı figür vazo resmi: kâse ve oturan yaşlı adam
  //   Kamera duvardan pinaksa iter; F15@Atina: çerçeve aydınlanır (kandil yaklaşır gibi sıcak ışık; parlama/hale yok).
  plan('P058', (ctx, st) => {
    const t = st.t, tA = PE('P058', 0), lit = ramp(t, tA - .2, tA + 1.0, E.io2), k = E.io2(clamp(st.p * 1.15));
    baseT(ctx); camAt(ctx, lerp(940, 960, k), lerp(500, 425, k), lerp(1.15, 3.2, k));
    wall(ctx, t, lit); pinax(ctx, t, lit, 0);
  });
  // P059 · yakın · F16 · Vazo resminin içinde kâse
  //   F16@Sokrates: kâse hafifçe ısınır (rengi açılır; ışık halesi yok)
  plan('P059', (ctx, st) => {
    const t = st.t, tS = PE('P059', 0), w = ramp(t, tS, tS + 1.0, E.io2);
    baseT(ctx); camAt(ctx, lerp(1036, 1042, E.sine(st.p)), lerp(436, 438, E.sine(st.p)), lerp(7.6, 8.0, E.sine(st.p)));
    wall(ctx, t, 1); pinax(ctx, t, 1, w);
  });
})();
