// LEKYTHOS seti, SAHİP-1: P003. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js: LK_SOK_W, kylix).
'use strict';
(() => {
  // ══════════ P003 · orta · A02 · Beyaz zemin: yatakta örtülü yatan Sokrates ve yanında kâse (kapak A'nın sol yarısı) ══════════
  //   plan başından: kamera kâse ve baştan yavaşça yaklaşır
  //   A02@Sokrates: kâse hafifçe parlar (gövde rengi bir ton ısınır; ışık halkası yok)
  //   A02@saygısızlık: kamera kâseden kapıya kayar
  // Hassasiyet: örtü göğüste (yüz açık, gözler kapalı, ağız düz, nefes yok: uyku değil). Örtü kıvrımlı soluk kırmızı himation, koyu bordürlü ve noktalı kenarlı
  //   (kefen/sargı okunmasın: bedeni saran şerit yok, ön kenar yatağın önüne sarkar). Başın arkasında yastık yok (hale). Kâse kylix: iç yüzü görünür (kupa ya da tava değil).
  const L3 = { bed: [520, 1370], top: 700, floor: 830, door: [1520, 1730, 360], s: 6.6, cup: [395, 742] };
  const lekLine = (ctx, w = 2.6) => { ctx.strokeStyle = S1.LEK_INK; ctx.lineWidth = w; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; };
  function room(ctx) {
    whiteGround(ctx, { x: 900, y: 520, r: 1300 });
    meander(ctx, -400, 2400, 150, 34, 'rgba(74,48,32,.5)');
    lekLine(ctx, 2.6); ctx.beginPath(); ctx.moveTo(-400, L3.floor); ctx.lineTo(2400, L3.floor); ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.25)'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(-400, L3.floor + 14); ctx.lineTo(2400, L3.floor + 14); ctx.stroke();
    // kapı: dikdörtgen kasa, dikey tahtalı kapalı kanat (yatay kayıt yok: haç okunmasın)
    const [dx0, dx1, dy0] = L3.door;
    ctx.fillStyle = 'rgba(201,142,114,.18)'; ctx.fillRect(dx0, dy0, dx1 - dx0, L3.floor - dy0);
    lekLine(ctx, 3); ctx.strokeRect(dx0 - 18, dy0 - 22, dx1 - dx0 + 36, L3.floor - dy0 + 22); ctx.strokeRect(dx0, dy0, dx1 - dx0, L3.floor - dy0);
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.8; for (let k = 1; k < 5; k++) { const x = lerp(dx0, dx1, k / 5); ctx.beginPath(); ctx.moveTo(x, dy0 + 6); ctx.lineTo(x, L3.floor - 6); ctx.stroke(); }
    ctx.fillStyle = S1.LEK_INK; ctx.beginPath(); ctx.arc(dx0 + 26, (dy0 + L3.floor) / 2 + 20, 5, 0, TAU); ctx.fill();
    // yatak (kline): düz şilte, alçak düz baş ucu (kıvrık fulcrum yok), tornalı ayaklar
    const [bx0, bx1] = L3.bed, by = L3.top;
    ctx.fillStyle = '#E4D2B2'; ctx.beginPath(); ctx.roundRect(bx0, by, bx1 - bx0, 30, 10); ctx.fill(); lekLine(ctx, 2.6); ctx.stroke();
    ctx.fillStyle = 'rgba(201,142,114,.28)'; ctx.fillRect(bx0 + 6, by + 30, bx1 - bx0 - 12, 18); ctx.strokeRect(bx0 + 6, by + 30, bx1 - bx0 - 12, 18);
    for (const lx of [bx0 + 34, bx1 - 34]) { ctx.beginPath(); ctx.moveTo(lx - 12, by + 48); ctx.lineTo(lx + 12, by + 48); ctx.lineTo(lx + 8, by + 90); ctx.lineTo(lx + 13, by + 100); ctx.lineTo(lx + 6, L3.floor); ctx.lineTo(lx - 6, L3.floor); ctx.lineTo(lx - 13, by + 100); ctx.lineTo(lx - 8, by + 90); ctx.closePath(); ctx.fillStyle = '#E4D2B2'; ctx.fill(); ctx.stroke(); }
    // üç ayaklı küçük masa (trapeza) baş ucunda; kâse onun üstünde
    const [cx] = L3.cup, ty = L3.cup[1] + 16;
    ctx.fillStyle = '#E4D2B2'; ctx.beginPath(); ctx.roundRect(cx - 95, ty, 190, 14, 4); ctx.fill(); ctx.stroke();
    for (const lx of [cx - 78, cx + 2, cx + 78]) { ctx.beginPath(); ctx.moveTo(lx, ty + 14); ctx.quadraticCurveTo(lx + (lx - cx) * .12, (ty + L3.floor) / 2, lx + (lx - cx) * .08, L3.floor); ctx.stroke(); }
  }
  function lying(ctx, t) {
    const s = L3.s, PX = L3.bed[0] + 70 + 50 * s, PY = L3.top - 7.6 * s;
    const f = { x: 0, y: 0, s, dir: 1, sty: STY_LEK, lk: { ...S1.LK_SOK_W, earHidden: true }, seed: 3, still: true, noFarArm: true,
      p: { torso: .02, neck: .1, head: .08, hipN: .04, knN: .06, hipF: .08, knF: .1, ankN: .45, ankF: .4, shN: -.05, elN: .1, handN: 'flat', mouthFlat: true, blink: 1, breath: 0 } };
    ctx.save(); ctx.translate(PX, PY); ctx.rotate(-PI / 2);
    figure(ctx, f);
    ctx.scale(s, s); const lw = w => w / s;
    // örtü (figür yereli: +x yüzün baktığı yön = yukarı, +y ayaklar = sağ, −x yatak = aşağı): göğüsten ayak ucuna, ön kenarı yatağın önüne sarkar
    // üst kenar bedenin (giysinin) üstünden geçer; ön kenar yatağın önüne sarkar (kıvrımlar dikey, etek dalgalı: K3 kapısının Y örtüsü dersi).
    // Sol ucu göğüsten eğik iner, ayak ucu yatağa doğru eğimle düşer: kutu/sanduka köşesi yok; bedeni saran çapraz şerit yok (kefen/sargı okunmasın).
    const top = [[4.8, -25.2], [9.6, -23.4], [10.4, -18], [9.8, -10], [9.2, -2], [8.8, 6], [8.4, 16], [8.0, 26], [8.2, 35], [11.2, 41.2], [12.0, 45.4], [9.0, 50], [1.0, 55]];
    const HEM = -15.4, hem = [[-8.5, 57.5], [HEM + 1.2, 55]]; for (let k = 1; k <= 11; k++) { const y = lerp(52, -14, k / 11); hem.push([HEM + (k % 2 ? 1.3 : -.2) + .5 * Math.sin(k * 1.7), y]); }
    hem.push([-9.0, -21.2]);
    ctx.beginPath(); spline(ctx, top.concat(hem), true, .7);
    ctx.fillStyle = '#CF9A7E'; ctx.fill(); lekLine(ctx, lw(2.4)); ctx.stroke();
    ctx.save(); ctx.clip();
    ctx.strokeStyle = 'rgba(74,48,32,.42)'; ctx.lineWidth = lw(1.8); // kıvrımlar: yatağın kenarından aşağı sarkan dikey kıvrımlar (ekranda dikey), aralık düzensiz
    for (const y of [-11, -3.5, 5, 11, 19.5, 26, 34, 41, 48]) { ctx.beginPath(); ctx.moveTo(-6.5, y + .6); ctx.quadraticCurveTo(-10.5, y - .7, HEM + .6, y + .5); ctx.stroke(); }
    ctx.restore();
    // göğüsteki kat ve etek bordürü (koyu şerit): himation, kefen değil
    ctx.strokeStyle = 'rgba(74,48,32,.8)'; ctx.lineWidth = lw(3); ctx.beginPath(); ctx.moveTo(4.8, -25.2); ctx.quadraticCurveTo(9.8, -21, 10.2, -17.6); ctx.stroke();
    ctx.beginPath(); spline(ctx, hem.slice(1, -1).map(q => [q[0] + 1.2, q[1]]), false, .8); ctx.lineWidth = lw(4); ctx.stroke();
    ctx.restore();
  }
  plan('P003', (ctx, st) => {
    const t = st.t, tS = PE('P003', 0), tY = PE('P003', 1);
    S1.camK(ctx, [[st.at, 700, 660, 1.6], [tS, 730, 656, 1.64], [tY - .05, 790, 650, 1.64], [tY + 1.3, 1560, 610, 1.5], [st.end, 1580, 606, 1.53]], t);
    room(ctx);
    lying(ctx, t);
    const warm = ramp(t, tS - .1, tS + .7, E.io2) * (1 - .4 * ramp(t, tY, tY + 1.2, E.io2));
    S1.kylix(ctx, L3.cup[0], L3.cup[1], 150, { tilt: .75, warm: warm * .9 });
  }, { mb: 4 });
})();
