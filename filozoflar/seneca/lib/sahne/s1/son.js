// SON seti, SAHİP-1: P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
'use strict';
(() => {
  const FR = SEN.FR, STY_FR = SEN.STY_FR;
  // P022 · geniş · C04 · Fresk duvarında uzak bir pano: tahtta oturan sakallı bir filozofun gölgesi (Marcus ekimi)
  //   'filozof'ta panodaki gölge belirir · 'ancak'tan 'Marcus'a kamera panoya iter (yakınlaşma ×2) · C04@Marcus: pano bir an aydınlanır, söner
  //   Hale yok: ışık başın arkasında değil, panonun bütün yüzeyini eşit yıkar (dikdörtgen); başta taç yok.
  plan('P022', (ctx, st) => {
    const t = st.t, u = st.p, tF = Wd('C04', 'filozof'), tY = Wd('C04', 'yüz'), tM = PE('P022', 0);
    const appear = ramp(t, tF - .1, tF + 1.0, E.io2), push = ramp(t, Wd('C04', 'ancak') - .2, tM + .6, E.io2), lit = ramp(t, tM - .1, tM + .35, E.out2) * (1 - ramp(t, tM + 1.0, tM + 1.9, E.io2));
    baseT(ctx); camAt(ctx, lerp(960, 1000, E.sine(u)) + 340 * push, lerp(520, 500, E.sine(u)) - 160 * push, lerp(.86, .9, E.sine(u)) + 1.0 * push);
    SEN.frescoWall(ctx, 'S22', { dado: 820, base: 920, top: 120, phase: -60, mod: [['red', 440], ['vista', 120], ['ochre', 340], ['vista', 120]] });
    SEN.mosaicFloor(ctx, 920, 1400, 12);
    // pano (pinaks): koyu okra zemin, çerçeve
    const x = 1170, y = 220, w = 330, h = 250;
    SEN.brushRect(ctx, x - 16, y - 16, w + 32, h + 32, FR.redD, 2201, { strokes: false });
    SEN.brushRect(ctx, x, y, w, h, '#C9A86A', 2202, { dens: .6 });
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    SEN.brushRect(ctx, x, y + h * .82, w, h * .2, '#B08A50', 2203, { strokes: false });
    if (appear > 0) {
      ctx.globalAlpha = .7 * appear;
      const fl = y + h * .84, s = 2.6, sty = { ...STY_FR, fill: '#5A3A22', cut: '#C9A86A' };
      // taht (gölge): arkalık sağda, kol dayanaksız sade; filozof sola bakar, sakallı, kitap rulosu dizinde
      ctx.fillStyle = '#5A3A22'; ctx.fillRect(x + 168, fl - 58, 64, 8); ctx.fillRect(x + 222, fl - 140, 9, 140); ctx.fillRect(x + 172, fl - 52, 8, 52); ctx.fillRect(x + 140, fl - 6, 40, 6);
      figure(ctx, { x: x + 200, y: fl - 58 - 1.9 * s, s, dir: -1, sty, lk: { old: true, beard: 'short', hair: 'nape', noBand: true, garment: 'robe', himation: true, robeCol: '#5A3A22', himCol: '#5A3A22', noHemBand: true, eyeS: .82 }, still: true,
        p: { torso: .06, neck: .1, head: .08, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [x + 156, fl - 3, 0], fF: [x + 166, fl - 3, 0], hN: [x + 176, fl - 66], hF: [x + 186, fl - 62] } });
    }
    ctx.restore();
    if (lit > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = `rgba(255,226,170,${(.7 * lit).toFixed(3)})`; ctx.fillRect(x - 16, y - 16, w + 32, h + 32); ctx.restore(); }
    SEN.frameLines(ctx, x - 16, y - 16, w + 32, h + 32, 6, FR.cream, 3, 2210);
    // sıcak oda ışığı soldan (görünmeyen kandil)
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 380, 700, 900, 'rgba(255,220,160,.5)'); ctx.restore();
  });
})();
