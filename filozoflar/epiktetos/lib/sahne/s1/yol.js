// YOL seti, SAHİP-1: P005. Bu dosyayı yalnız bu sahip değiştirir.
// Hierapolis / Pamukkale vazo dilinde: krem-beyaz traverten basamakları ve sığ havuzlar, tepede antik kent (tiyatro, sütunlar), Roma'ya giden yol.
// Bayrak, harita, güncel yapı yok. Yürüyen figür adım çözücüyle (walkScene; ayak kaymaz).
'use strict';
(() => {
  const S1 = window.S1EPK;
  // zemin profili: kent yaylası (y 600) → sağa doğru ovaya iner (Roma yolu); solda traverten basamakları yayladan aşağı akar
  const G = x => x < 2000 ? 600 : x < 2700 ? 600 + 130 * E.io2((x - 2000) / 700) : 730 + Math.sin(x * .003) * 6;
  const roadY = x => G(x) + 6;
  // traverten basamakları: sıra sıra krem-beyaz havuzlar; her havuzun dudağı aşağı sarkan sığ bir kavis, altında damla perdesi
  function terraces(ctx, t) {
    const rows = 7;
    for (let i = 0; i < rows; i++) {
      const y = 600 + i * 66, xr = 1200 - i * 70, xl = -500, r = rng(50 + i);
      // basamağın yüzü (sonraki sıranın havuzuna kadar)
      const lips = []; let x = xl; while (x < xr) { const w = 110 + r() * 110; lips.push([x, Math.min(xr, x + w)]); x += w; }
      ctx.beginPath(); ctx.moveTo(xl, y); for (const [a, b2] of lips) ctx.quadraticCurveTo((a + b2) / 2, y + 26, b2, y);
      ctx.lineTo(xr + 18, y + 10); ctx.lineTo(xr + 30, y + 90); ctx.lineTo(xl, y + 90); ctx.closePath(); ctx.fillStyle = SK.ivory; ctx.fill();
      // damla perdesi: kısa dalgalı dikey çizgiler
      ctx.strokeStyle = 'rgba(162,78,43,.25)'; ctx.lineWidth = 1.8;
      for (const [a, b2] of lips) for (let k = 1; k < 4; k++) { const xx = lerp(a, b2, k / 4), y0 = y + 18 * Math.sin(k / 4 * PI) + 4; ctx.beginPath(); ctx.moveTo(xx, y0); ctx.quadraticCurveTo(xx + 4, y0 + 18, xx - 1, y0 + 36 + (k % 2) * 10); ctx.stroke(); }
      // havuzun su yüzü: dudağın hemen üstünde açık şerit, su çizgileri kıpırdar
      ctx.fillStyle = '#F7F1E4'; ctx.beginPath(); ctx.moveTo(xl, y - 22); ctx.lineTo(xr - 10, y - 22); ctx.lineTo(xr, y); ctx.lineTo(xl, y); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(110,140,150,.4)'; ctx.lineWidth = 2;
      for (let k = 0; k < 7; k++) { const xx = xl + 80 + r() * (xr - xl - 200), L = 30 + r() * 60, dr = Math.sin(t * .9 + k + i) * 9; ctx.beginPath(); ctx.moveTo(xx + dr, y - 11); ctx.lineTo(xx + L + dr, y - 11); ctx.stroke(); }
      ctx.strokeStyle = SK.clayD; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(xl, y); for (const [a, b2] of lips) ctx.quadraticCurveTo((a + b2) / 2, y + 26, b2, y); ctx.lineTo(xr + 18, y + 10); ctx.stroke();
    }
  }
  // kent: yayla üstünde iki alınlıklı yapı, uzun sütun dizisi (stoa), önden tiyatro (aşağı açılan yarım elips sıralar); güncel yapı yok
  function city(ctx, t) {
    ctx.save(); ctx.translate(1560, 600); // tiyatro (önden): sıralar çanak biçiminde
    ctx.fillStyle = SK.clay; ctx.beginPath(); ctx.ellipse(0, -8, 170, 70, 0, 0, PI); ctx.closePath(); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2; ctx.stroke();
    ctx.strokeStyle = SK.dil; ctx.lineWidth = 1.8; for (let k = 1; k < 5; k++) { ctx.beginPath(); ctx.ellipse(0, -8, 170 - k * 30, 70 - k * 13, 0, 0, PI); ctx.stroke(); }
    ctx.restore();
    ctx.fillStyle = SK.clayL; ctx.fillRect(1730, 486, 300, 14); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(1730, 486, 300, 14);
    for (let k = 0; k < 9; k++) { const x = 1742 + k * 34; ctx.fillStyle = SK.clayL; ctx.fillRect(x, 500, 11, 100); ctx.strokeRect(x, 500, 11, 100); }
    for (const [x, w, h] of [[1270, 120, 74], [2060, 130, 84]]) { const yb = G(x + w / 2); ctx.fillStyle = SK.clay; ctx.fillRect(x, yb - h, w, h); ctx.strokeStyle = SK.ink; ctx.strokeRect(x, yb - h, w, h);
      ctx.beginPath(); ctx.moveTo(x - 8, yb - h); ctx.lineTo(x + w / 2, yb - h - 34); ctx.lineTo(x + w + 8, yb - h); ctx.closePath(); ctx.fillStyle = SK.clayD; ctx.fill(); ctx.stroke();
      for (let k = 1; k < 4; k++) { ctx.fillStyle = SK.glaze; ctx.fillRect(x + k * w / 4 - 5, yb - h + 20, 10, h - 20); } }
  }
  // P005 · geniş · A05 · Hierapolis/Pamukkale: traverten basamakları ve havuzlar, uzakta antik kent; sonra Roma'ya giden yol
  //   (ara) A05@Hierapolis'te: kamera travertenlerde yükselir · A05@Pamukkale: kamera travertenlerden kente kayar
  //   A05@Roma: yol uzaklaşır, küçük bir figür yürür · A05@filozof: figür durur
  plan('P005', (ctx, st) => {
    const t = st.t, tP = PE('P005', 0), tR = PE('P005', 1), tF = PE('P005', 2), tH = Wd('A05', 'Hierapolis');
    const c0 = [560, 820, 1.22], c1 = [700, 700, 1.15], c2 = [1600, 560, 1.1], c3 = [2460, 600, 1.12];
    let c = camMix(c0, c1, ramp(t, tH - .3, tH + 1.2)); c = camMix(c, c2, ramp(t, tP - .2, tP + 1.3)); c = camMix(c, c3, ramp(t, tR - .3, tR + 1.3));
    S1.cam(ctx, c[0], c[1], c[2] + .02 * E.sine(st.p));
    epkGlaze(ctx, { x: 1500, y: 300, r: 1800 });
    // uzak dağlar (açık, alçak)
    ctx.fillStyle = '#D8B48C'; ctx.beginPath(); ctx.moveTo(-600, 900); for (let x = -600; x <= 3800; x += 40) ctx.lineTo(x, 470 - 60 * noise1(x * .0016, 21) - 30 * noise1(x * .006, 22)); ctx.lineTo(3800, 900); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.5)'; ctx.lineWidth = 2; ctx.beginPath(); for (let x = -600; x <= 3800; x += 40) ctx.lineTo(x, 470 - 60 * noise1(x * .0016, 21) - 30 * noise1(x * .006, 22)); ctx.stroke();
    // zemin: profilin altı koyu kil, üst kenar sır çizgi; yol: profilin hemen altında açık şerit ve seyrek taşlar
    ctx.fillStyle = SK.groundD; ctx.beginPath(); ctx.moveTo(-600, 1400); for (let x = -600; x <= 3800; x += 30) ctx.lineTo(x, G(x)); ctx.lineTo(3800, 1400); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = SK.dil; ctx.lineWidth = 2.6; ctx.beginPath(); for (let x = 1100; x <= 3800; x += 30) ctx.lineTo(x, G(x)); ctx.stroke();
    ctx.strokeStyle = SK.floor; ctx.lineWidth = 16; ctx.beginPath(); for (let x = 1950; x <= 3800; x += 30) ctx.lineTo(x, G(x) + 10); ctx.stroke();
    ctx.fillStyle = SK.clayD; for (let x = 2100; x < 3800; x += 170) { ctx.beginPath(); ctx.ellipse(x, G(x) + 26, 9, 5, 0, 0, TAU); ctx.fill(); }
    city(ctx, t);
    terraces(ctx, t);
    // yürüyen figür (genç köle, kısa khiton): 'Roma'da yola çıkar, 'filozof'ta durur
    const go = ramp(t, tR - .4, tF, E.lin), stn = ramp(t, tF - .45, tF + .1, E.io2), x = lerp(2180, 2560, go * .94 + E.sine(go) * .06);
    const st0 = Math.max(1 - ramp(t, tR - .55, tR - .3, E.io2), stn);
    walkScene(ctx, null, x, 3.2, t, 1, { noCam: true, ground: groundOf(roadY), sty: STY_EPK, lk: LK_KOLE, stand: st0, lean: .05 * (1 - stn), p: { mouthFlat: true, head: -.04 * stn }, margin: 30 });
    S1.post(ctx);
  }, S1.O());
})();
