// DIO seti, SAHİP-3: P064. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
// Dio'nun yazısı okunmaz (künye düzeyinde harf izleri). Altın yalnız bu anda: mühür (sap + düz taban; halka/hedef biçimi yok) "altından"da parlar, "pas"ta pas rengine döner.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const SEAL = { x: 560, y: 900 };
  // masa (yukarıdan eğik bakış): ahşap tabla, Dio'nun rulosu (açık kısım), kandil sağ üstte
  const desk = (ctx, t, wr) => {
    MAR.brushRect(ctx, -400, -300, 2800, 1700, '#A9845A', 641, { dens: .5 });
    { const r = rng(64); ctx.strokeStyle = 'rgba(110,76,42,.25)'; ctx.lineWidth = 3; for (let i = 0; i < 30; i++) { const y = -250 + i * 46 + r() * 10; ctx.beginPath(); ctx.moveTo(-400, y); ctx.bezierCurveTo(300, y + 16, 1100, y - 14, 2400, y + 6); ctx.stroke(); } }
    // rulo: sol üstten çapraz, açık yaprak + iki sarılı uç
    ctx.save(); ctx.translate(380, 300); ctx.rotate(-.06);
    ctx.fillStyle = 'rgba(70,46,24,.25)'; ctx.fillRect(-20, 24, 900, 400);
    ctx.fillStyle = '#E9D8AC'; ctx.fillRect(0, 0, 860, 390);
    { const r = rng(65); ctx.lineWidth = 2; for (let i = 0; i < 50; i++) { const y = r() * 390; ctx.strokeStyle = `rgba(150,120,70,${.08 + r() * .08})`; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(860, y + (r() - .5) * 4); ctx.stroke(); } }
    for (const [x, sg] of [[0, -1], [860, 1]]) { const g = ctx.createLinearGradient(x, 0, x + sg * 60, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(Math.min(x, x + sg * 60), -12, 60, 414); }
    // satırlar: iki sütun okunaksız harf izi; son satır 'wr' ile yazılır
    for (let i = 0; i < 11; i++) O.glyphRow(ctx, 50, 40 + i * 30, 13, 16, 900 + i, 'rgba(50,32,18,.62)');
    for (let i = 0; i < 8; i++) O.glyphRow(ctx, 450, 40 + i * 30, 13, 16, 930 + i, 'rgba(50,32,18,.62)');
    const end = O.glyphRow(ctx, 450, 40 + 8 * 30, 13, 16, 960, 'rgba(42,26,16,.85)', wr);
    ctx.restore();
    // hokka
    ctx.fillStyle = '#3A2A20'; ctx.beginPath(); ctx.ellipse(1420, 380, 42, 18, 0, 0, TAU); ctx.fill(); ctx.fillStyle = '#1E140E'; ctx.beginPath(); ctx.ellipse(1420, 372, 26, 10, 0, 0, TAU); ctx.fill();
    O.warm(ctx, 1500, 260, 900, .45);
    MAR.oilLamp(ctx, 1600, 200, 1.6, t, { br: 1, R: 260 });
    // yazının ucu (sahne koordinatında): rulonun dönüşümü
    const a = -.06, ex = end, ey = 40 + 8 * 30;
    return [380 + ex * Math.cos(a) - ey * Math.sin(a), 300 + ex * Math.sin(a) + ey * Math.cos(a)];
  };
  // mühür (yandan): yuvarlak başlı sap + düz yuvarlak taban; rust 0..1 altından pasa; glint 0..1 parıltı
  const seal = (ctx, t, rust, glint) => {
    const { x, y } = SEAL;
    ctx.fillStyle = 'rgba(60,36,18,.35)'; ctx.beginPath(); ctx.ellipse(x + 20, y + 8, 120, 22, 0, 0, TAU); ctx.fill();
    const c0 = mixCol('#E3AE3C', '#8A4A28', rust), c1 = mixCol('#B07E22', '#5E3018', rust), c2 = mixCol('#F2CC6A', '#A05A30', rust);
    const g = ctx.createLinearGradient(x - 100, 0, x + 100, 0); g.addColorStop(0, c1); g.addColorStop(.4, c2); g.addColorStop(1, c1);
    ctx.fillStyle = g; ctx.strokeStyle = '#3A2410'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x - 100, y); ctx.lineTo(x - 100, y - 30); ctx.quadraticCurveTo(x, y - 46, x + 100, y - 30); ctx.lineTo(x + 100, y); ctx.quadraticCurveTo(x, y + 16, x - 100, y); ctx.closePath(); ctx.fill(); ctx.stroke(); // taban
    ctx.beginPath(); ctx.moveTo(x - 56, y - 36); ctx.quadraticCurveTo(x - 40, y - 64, x - 46, y - 92); ctx.lineTo(x + 46, y - 92); ctx.quadraticCurveTo(x + 40, y - 64, x + 56, y - 36); ctx.closePath(); ctx.fill(); ctx.stroke(); // kısa, kalın sap
    ctx.beginPath(); ctx.moveTo(x - 80, y - 92); ctx.quadraticCurveTo(x - 80, y - 128, x, y - 132); ctx.quadraticCurveTo(x + 80, y - 128, x + 80, y - 92); ctx.closePath(); ctx.fill(); ctx.stroke(); // yassı tutamak
    // pas lekeleri: pasın ilerleyişiyle yayılan koyu benekler
    if (rust > 0) { const r = rng(66); for (let i = 0; i < 70; i++) { const px = x + (r() - .5) * 190, py = y - r() * 135, d = r(); if (d > rust) continue; if (py < y - 130 || Math.abs(px - x) > (py < y - 92 ? 76 : py < y - 36 ? 46 : 98)) continue;
      ctx.fillStyle = `rgba(${r() < .5 ? '70,30,14' : '140,70,30'},${(.6 * clamp((rust - d) * 4)).toFixed(3)})`; ctx.beginPath(); ctx.ellipse(px, py, 4 + r() * 9, 3 + r() * 6, r() * 3, 0, TAU); ctx.fill(); } }
    // parıltı: topuz ve sapın kenarında kayan açık şerit (yıldız/ışın yok)
    if (glint > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, x - 14, y - 110, 130, `rgba(255,214,120,${(.35 * glint).toFixed(3)})`); ctx.restore();
      ctx.save(); ctx.strokeStyle = `rgba(255,246,210,${(.8 * glint).toFixed(3)})`; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - 60, y - 104); ctx.quadraticCurveTo(x - 40, y - 122, x - 6, y - 124); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x - 30, y - 80); ctx.lineTo(x - 36, y - 44); ctx.stroke(); ctx.restore(); }
  };
  // P064 · yakın · F11 · Dio'nun masası: altın renkli bir mühür pasa döner (tek renk dönüşü sözcükte)
  //   (ara) 'satırları'nda Dio'nun kalemi son satırı yazar; 'tarihimiz'de kalem durur ve kalkar; kamera mühüre kayar.
  //   F11@altından: altın parıltı. F11@pas: altın pas rengine döner (lekeler yayılır).
  plan('P064', (ctx, st) => {
    const t = st.t, tAl = PE('P064', 0), tP = PE('P064', 1), tSa = Wd('F11', 'satırları'), tTa = Wd('F11', 'tarihimiz');
    const wr = ramp(t, st.at, tTa, E.lin), lift = ramp(t, tTa - .1, tTa + .7, E.io2), k = ramp(t, tTa - .2, tAl + .4, E.io2);
    baseT(ctx); camAt(ctx, lerp(940, 640, k), lerp(470, 720, k), lerp(1.2, 1.75, k) + .03 * E.sine(st.p));
    const tip = desk(ctx, t, .25 + .75 * wr);
    seal(ctx, t, ramp(t, tP - .15, tP + 1.4, E.io2), ramp(t, tAl - .2, tAl + .3, E.io2) * (1 - ramp(t, tP - .3, tP + .3, E.io2)));
    // Dio'nun yazan eli (yaşlı el, kol sağ alttan; yazarken kıpırdar, 'tarihimiz'de kalkar)
    const wob = (1 - lift) * (Math.sin(t * 9) * 3 + Math.sin(t * 3.1) * 4);
    const away = ramp(t, tTa + .3, tAl, E.in2);
    MAR.fistPen(ctx, [tip[0] + 6 + wob + 700 * away, tip[1] - 4 - 70 * lift + 300 * away], Math.atan2(.5, .86) + .05 * Math.sin(t * 1.2) - .15 * lift, 1.05);
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 72.36.4', st.lt, st.d) });
})();
