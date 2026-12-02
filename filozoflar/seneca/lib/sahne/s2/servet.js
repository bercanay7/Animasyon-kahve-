// SERVET seti, SAHİP-2: P026, P027, P028. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js). Her şey IIFE içinde; dışarı ad çıkmaz.
// Yerel kopyalar (önekli değil, IIFE içinde): tableAt (kapi/fresk/kapak.js kapak B tur 3 masası).
'use strict';
(() => {
  const F = SEN.FR;
  const at2 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];

  // ───────────────────────── P026 · geniş · D01 · bahçe terasları ─────────────────────────
  // Pano (manzara) duvarda açılır; kamera yukarıdan (gökten) teraslara iner.
  //   D01@bahçeler: çeşmeler akmaya başlar · D01@kır: tepelerdeki kır evlerinin pencereleri parlar (ara eylem)
  //   D01@uzak: denizde ilk yelken (ara eylem) · D01@paralar: terasların ardında gemiler, öndeki korkulukta keseler
  const PAN = { x0: 70, y0: 50, x1: 1850, y1: 1000 };
  function fountain(ctx, x, y, w, t, flow, seed) {
    // havuz (elips, krem kenar) + ortada tek fıskiye; su damlaları parabol, akış 0..1
    ctx.fillStyle = F.creamD; ctx.beginPath(); ctx.ellipse(x, y, w, w * .26, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#8FA7AE'; ctx.beginPath(); ctx.ellipse(x, y - 2, w * .86, w * .2, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = F.creamD; ctx.fillRect(x - 5, y - 30, 10, 30);
    if (flow <= 0) return;
    const h = 70 * flow, r = rng(seed);
    ctx.fillStyle = 'rgba(236,244,246,.85)';
    for (let i = 0; i < 26; i++) {
      const ph = ((t * 1.3 + r()) % 1), sg = i % 2 ? 1 : -1, sp = .4 + r() * .6;
      const px = x + sg * ph * w * .7 * sp, py = y - 30 - h * (4 * ph * (1 - ph)) * (.8 + r() * .3);
      ctx.beginPath(); ctx.ellipse(px, py, 2.6, 3.4, 0, 0, TAU); ctx.fill();
    }
    ctx.strokeStyle = 'rgba(236,244,246,.7)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y - 30); ctx.lineTo(x, y - 30 - h); ctx.stroke();
    // halka değil: havuzda iki kısa yatay parıltı (hedef okunmasın)
    ctx.strokeStyle = `rgba(255,255,255,${(.35 * flow).toFixed(3)})`; ctx.lineWidth = 2;
    for (let k = 0; k < 2; k++) { const o = ((t * .6 + k * .5) % 1) * w * .5; ctx.beginPath(); ctx.moveTo(x - 20 - o, y - 2 + k * 5); ctx.lineTo(x - 2 - o * .5, y - 2 + k * 5); ctx.stroke(); }
  }
  function smallVilla(ctx, x, y, s, lit, seed) {
    SEN.brushRect(ctx, x - 60 * s, y - 50 * s, 120 * s, 50 * s, F.cream, seed, { strokes: false });
    ctx.fillStyle = '#9A5E3E'; ctx.beginPath(); ctx.moveTo(x - 68 * s, y - 50 * s); ctx.lineTo(x, y - 72 * s); ctx.lineTo(x + 68 * s, y - 50 * s); ctx.fill();
    for (let i = 0; i < 4; i++) { const a = clamp(lit * 4 - i); ctx.fillStyle = mixCol('#6A5A48', '#F4C46A', a); ctx.fillRect(x - 46 * s + i * 26 * s, y - 38 * s, 10 * s, 14 * s); }
    ctx.fillStyle = 'rgba(150,110,60,.5)'; for (let i = 0; i < 5; i++) ctx.fillRect(x - 54 * s + i * 23 * s, y - 16 * s, 12 * s, 16 * s);
  }
  function ship(ctx, x, y, s, t, seed) {
    const bob = Math.sin(t * 1.4 + seed) * 2 * s;
    ctx.save(); ctx.translate(x, y + bob);
    ctx.fillStyle = '#4A3426'; ctx.beginPath(); ctx.moveTo(-60 * s, 0); ctx.quadraticCurveTo(0, 18 * s, 64 * s, -2 * s); ctx.lineTo(74 * s, -14 * s); ctx.lineTo(-70 * s, -8 * s); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#3B2E22'; ctx.lineWidth = 3 * s; ctx.beginPath(); ctx.moveTo(0, -8 * s); ctx.lineTo(0, -74 * s); ctx.stroke();
    // kare yelken (rüzgârla şişer), direk ve seren tek parça değil: yelken üst kenarı kavisli (haç okunmasın)
    ctx.fillStyle = F.cream; ctx.beginPath(); ctx.moveTo(-34 * s, -70 * s); ctx.quadraticCurveTo(0, -76 * s, 34 * s, -70 * s); ctx.quadraticCurveTo(44 * s, -44 * s, 32 * s, -20 * s); ctx.lineTo(-32 * s, -20 * s); ctx.quadraticCurveTo(-22 * s, -44 * s, -34 * s, -70 * s); ctx.fill();
    ctx.strokeStyle = 'rgba(120,90,60,.5)'; ctx.lineWidth = 1.5 * s; ctx.stroke();
    ctx.restore();
  }
  // kese: bağlı deri torba (iki kulak + boğum), yanında birkaç sikke (halka yok, düz disk)
  function purse(ctx, x, y, s, col) {
    // gövde: yassı, geniş torba; boğaz iple büzülür, üstte kıvrımlı ağız (boynuz gibi sivri uç yok)
    ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x - 34 * s, y); ctx.bezierCurveTo(x - 44 * s, y - 30 * s, x - 22 * s, y - 40 * s, x - 9 * s, y - 42 * s); ctx.lineTo(x + 9 * s, y - 42 * s); ctx.bezierCurveTo(x + 22 * s, y - 40 * s, x + 44 * s, y - 30 * s, x + 34 * s, y); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(x - 9 * s, y - 42 * s); ctx.quadraticCurveTo(x - 22 * s, y - 54 * s, x - 14 * s, y - 58 * s); ctx.quadraticCurveTo(x, y - 52 * s, x + 14 * s, y - 58 * s); ctx.quadraticCurveTo(x + 22 * s, y - 54 * s, x + 9 * s, y - 42 * s); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 3.5 * s; ctx.beginPath(); ctx.moveTo(x - 11 * s, y - 43 * s); ctx.lineTo(x + 11 * s, y - 43 * s); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,220,170,.28)'; ctx.lineWidth = 2 * s; ctx.beginPath(); ctx.moveTo(x - 22 * s, y - 28 * s); ctx.quadraticCurveTo(x - 8 * s, y - 34 * s, x - 4 * s, y - 16 * s); ctx.stroke();
  }
  function coins(ctx, x, y, n, a) { ctx.save(); ctx.globalAlpha *= a; for (let i = 0; i < n; i++) { const cx = x + i * 15 - (i % 2) * 6, cy = y - (i % 3) * 3; ctx.fillStyle = '#B08A4A'; ctx.beginPath(); ctx.ellipse(cx, cy, 9, 3.6, 0, 0, TAU); ctx.fill(); ctx.fillStyle = '#7A5A2A'; ctx.fillRect(cx - 9, cy, 18, 2); } ctx.restore(); }
  function gardens(ctx, t, o) {
    const { x0, y0, x1, y1 } = PAN;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const g = ctx.createLinearGradient(0, y0, 0, 520); g.addColorStop(0, '#B9C6C2'); g.addColorStop(.6, '#E2D7B6'); g.addColorStop(1, '#EED7A6');
    ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1500, 380, 700, 'rgba(255,220,160,.7)'); ctx.restore();
    const r = rng(41); ctx.fillStyle = 'rgba(246,238,222,.55)';
    for (let i = 0; i < 7; i++) { const cx = ((r() * 2200 + t * (7 + r() * 5)) % 2200) - 140, cy = 110 + r() * 180; ctx.beginPath(); ctx.ellipse(cx, cy, 120 + r() * 100, 11 + r() * 8, 0, 0, TAU); ctx.fill(); }
    // deniz (uzakta), kıyı tepeleri
    ctx.fillStyle = '#9FB3B2'; ctx.fillRect(x0, 400, x1 - x0, 140);
    ctx.strokeStyle = 'rgba(240,240,230,.4)'; ctx.lineWidth = 2; for (let i = 0; i < 6; i++) { const yy = 412 + i * 20; ctx.beginPath(); for (let x = x0; x <= x1; x += 30) ctx.lineTo(x, yy + Math.sin((x + t * 20 + i * 70) * .02) * 2); ctx.stroke(); }
    // gemiler: 'uzak'ta ilki, 'paralar'da ikisi daha (soldan girer, yavaş kayar)
    for (const [k, tt, yy, sc] of [[0, o.tU, 470, .55], [1, o.tP - .3, 500, .7], [2, o.tP + .1, 455, .45]]) {
      const a = ramp(t, tt, tt + 1.2, E.out2); if (a <= 0) continue;
      const x = lerp(-120, 0, a) + 260 + k * 520 + (t - tt) * 16;
      ctx.save(); ctx.globalAlpha = a; ship(ctx, x, yy, sc, t, k); ctx.restore();
    }
    // uzak tepeler ve kır evleri ('kır'da pencereler)
    ctx.fillStyle = '#A9AE8E'; ctx.beginPath(); spline(ctx, [[x0, 520], [300, 470], [620, 500], [900, 455], [1250, 490], [1560, 450], [x1, 480]], false, .8); ctx.lineTo(x1, 700); ctx.lineTo(x0, 700); ctx.fill();
    for (const [x, y, s, i] of [[380, 506, .55, 0], [1020, 482, .5, 1], [1630, 474, .6, 2]]) smallVilla(ctx, x, y, s, ramp(t, o.tK + i * .25, o.tK + i * .25 + .9, E.lin), 300 + i);
    for (const [x, h] of [[300, 80], [330, 96], [1100, 70], [1560, 90], [1700, 84]]) SEN.cypressF(ctx, x, 510, h);
    // iki teras (geriden öne): istinat duvarı (krem) + revak: koyu dikdörtgen açıklıklar arasında ince sütunlar (yuvarlak tepeli dizi yok: mezar taşı okunmasın)
    const TER = [{ y: 560, h: 64, top: '#8E9A6A', n: 16 }, { y: 712, h: 96, top: '#7F8C63', n: 12 }];
    TER.forEach((tr, i) => {
      const gy = i ? TER[i - 1].y + TER[i - 1].h : 520; ctx.fillStyle = tr.top; ctx.fillRect(x0, gy, x1 - x0, tr.y - gy + 2);
      SEN.brushRect(ctx, x0 - 20, tr.y, x1 - x0 + 40, tr.h, F.cream, 500 + i, { dens: .3 });
      const aw = (x1 - x0) / tr.n;
      for (let k = 0; k < tr.n; k++) { const ax = x0 + aw * k + aw * .16; ctx.fillStyle = 'rgba(96,70,40,.55)'; ctx.fillRect(ax, tr.y + tr.h * .3, aw * .68, tr.h * .7); }
      SEN.brushLine(ctx, [x0, tr.y + 3], [x1, tr.y + 3], F.ochreD, 3, 520 + i);
      SEN.brushLine(ctx, [x0, tr.y + tr.h * .26], [x1, tr.y + tr.h * .26], F.ochreD, 2, 524 + i);
    });
    ctx.fillStyle = '#74805A'; ctx.fillRect(x0, 808, x1 - x0, 100);
    // teras bahçeleri: çitler (koyu yeşil yatay fırça), serviler, çamlar
    for (const [y, xs] of [[540, [200, 760, 1340]], [692, [150, 620, 1180, 1660]], [880, [360, 900, 1480]]]) for (const x of xs) SEN.dabs(ctx, x, y, 130, 14, '#55603F', 26, x + y, .9);
    for (const [x, y, h] of [[560, 560, 120], [1240, 560, 110], [260, 712, 160], [1740, 712, 170], [900, 712, 140]]) SEN.cypressF(ctx, x, y, h);
    SEN.umbrellaPine(ctx, 1480, 712, 230, 7); SEN.umbrellaPine(ctx, 300, 900, 300, 8);
    // çeşmeler: 'bahçeler'de akar (sırayla)
    for (const [x, y, w, i] of [[1000, 680, 80, 0], [700, 860, 110, 1], [1250, 860, 110, 2]]) fountain(ctx, x, y, w, t, ramp(t, o.tB + i * .35, o.tB + i * .35 + .8, E.out2), 60 + i);
    // ön korkuluk (balüstrat) ve keseler ('paralar')
    SEN.brushRect(ctx, x0 - 20, 960, x1 - x0 + 40, 60, F.creamD, 530, { dens: .3 });
    ctx.fillStyle = 'rgba(70,50,30,.35)'; ctx.fillRect(x0, 912, x1 - x0, 50); ctx.fillStyle = F.cream; for (let x = x0 + 20; x < x1; x += 46) { ctx.beginPath(); ctx.moveTo(x + 2, 962); ctx.quadraticCurveTo(x - 10, 940, x + 4, 914); ctx.lineTo(x + 14, 914); ctx.quadraticCurveTo(x + 28, 940, x + 16, 962); ctx.closePath(); ctx.fill(); }
    SEN.brushRect(ctx, x0 - 20, 896, x1 - x0 + 40, 18, F.cream, 531, { strokes: false });
    [[1180, '#6A4A30', 0], [1262, '#5A3E28', 1], [1350, '#74523A', 2]].forEach(([x, c, i]) => {
      const u = ramp(t, o.tP + i * .18, o.tP + i * .18 + .45, E.lin); if (u <= 0) return;
      const yy = 896 - 60 * (1 - u) * (1 - u) + Math.sin(clamp((u - .8) / .2) * PI) * -4; ctx.save(); ctx.globalAlpha = clamp(u * 3); purse(ctx, x, yy, .9, c); ctx.restore(); if (i === 1) coins(ctx, x + 46, 894, 4, clamp((u - .7) * 4));
    });
    ctx.restore();
    // pano çerçevesi: duvarın kırmızısı
    ctx.save(); ctx.fillStyle = F.red; ctx.beginPath(); ctx.rect(-600, -600, 3200, 2400); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
    SEN.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, F.cream, 3, 341);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, F.blackL, 5, 345);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, F.ochre, 3, 349);
  }
  plan('P026', (ctx, st) => {
    const o = { tB: PE('P026', 0), tP: PE('P026', 1), tK: Wd('D01', 'kır'), tU: Wd('D01', 'uzak') };
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    // kamera yukarıdan kayar: gökten teraslara; 'paralar'da biraz geri çekilir (gemiler ve keseler birlikte)
    const d = E.io2(clamp(st.p * 1.25)), back = ramp(st.t, o.tP - .4, o.tP + 1.0, E.io2);
    camAt(ctx, lerp(940, 960, d), lerp(360, 640, d) - 40 * back, lerp(1.45, 1.12, d) - .06 * back);
    gardens(ctx, st.t, o);
  });

  // ───────────────────────── P027 · orta · D02 · mahkemede yaşlı senatör ─────────────────────────
  // Bazilika: duvar, iki sütun, soldan pencere ışığı. Masa yok, tepeden ışık konisi yok, karşılıklı iki figür yok:
  // senatör solda ayakta, sağda iki basamaklı sıralarda beş dinleyici (sırasız, farklı baş açıları).
  //   D02@senatör: kaşları çatılır (ara) · D02@herkese: açık el göğüs önünde, soran jest (ara)
  //   D02@felsefeyle: parmağıyla uzağı gösterir (bükük kol, göğüs hizası) · D02@sestertius: iki dinleyici fısıldaşır
  const C_FL = 980, C_DADO = 760, C_BASE = 860;
  const LK_SENATOR = { old: true, hairPts: [[3.0, -11.2], [.6, -12.0], [-2.6, -12.2], [-5.6, -10.8], [-7.0, -8.0], [-7.0, -4.8], [-6.2, -2.6], [-5.2, -2.6], [-4.6, -4.8], [-4.0, -7.6], [-2.0, -10.0], [.6, -10.9]],
    bfHair: '#5A4A3E', noBand: true, noCurls: true, eyeS: .8, garment: 'robe', himation: true, robeCol: '#3A3028', himCol: '#8C7A5C', noHemBand: true, jaw: true };
  const LKB = { bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .8, garment: 'robe', himation: true, noHemBand: true };
  const LK_L = [
    { ...LKB, hairPts: SEN.HAIR_SEN, old: true, robeCol: '#33302A', himCol: '#7E7258' },
    { ...LKB, hairPts: SEN.LK_DO2.hairPts, robeCol: '#3A2C26', himCol: '#5E6A4A' },
    { ...LKB, hairPts: SEN.LK_DO2.hairPts, robeCol: '#3A3030', himCol: '#8A6A4A' },
    { ...LKB, hairPts: SEN.HAIR_SEN, robeCol: '#2E2A26', himCol: '#6A5A66' },
  ];
  function column(ctx, x, y0, y1, w, seed) {
    SEN.brushRect(ctx, x - w / 2, y0 + 40, w, y1 - y0 - 70, F.cream, seed, { dens: .4, vert: true });
    for (let k = 1; k < 5; k++) SEN.brushLine(ctx, [x - w / 2 + k * w / 5, y0 + 46], [x - w / 2 + k * w / 5, y1 - 34], 'rgba(176,129,47,.45)', 3, seed + k);
    SEN.brushRect(ctx, x - w * .75, y0, w * 1.5, 40, F.creamD, seed + 7, { strokes: false });  // başlık
    SEN.brushRect(ctx, x - w * .7, y1 - 30, w * 1.4, 30, F.creamD, seed + 8, { strokes: false }); // kaide
  }
  function bench(ctx, x0, x1, y, h, d) {
    ctx.fillStyle = '#5A4030'; ctx.fillRect(x0, y, x1 - x0, 16);
    ctx.fillStyle = '#4A3426'; ctx.fillRect(x0, y + 16, x1 - x0, h);
    ctx.fillStyle = '#6E5038'; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.lineTo(x1 + d, y - 22); ctx.lineTo(x0 + d, y - 22); ctx.closePath(); ctx.fill();
  }
  function seated(x, seatY, s, dir, lk, seed, o = {}) {
    const f = { x, y: seatY - 4 * s, s, dir, sty: SEN.STY_FR, lk, seed, idle: .6, extra: SEN.drape(lk.himCol),
      p: { torso: o.torso ?? .05, neck: o.neck ?? .06, head: o.head ?? .02, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...(o.p || {}) },
      ik: { fN: [x + dir * 20 * s, seatY + 22 * s + (o.fy || 0), 0], fF: [x + dir * 16 * s, seatY + 22 * s + (o.fy || 0), 0] } };
    return f;
  }
  plan('P027', (ctx, st) => {
    const t = st.t, tS = Wd('D02', 'senatör'), tH = Wd('D02', 'herkese'), tF = PE('P027', 0), tX = PE('P027', 1);
    baseT(ctx); camAt(ctx, lerp(940, 990, E.sine(st.p)), lerp(560, 575, E.sine(st.p)), lerp(1.0, 1.06, E.sine(st.p)));
    SEN.frescoWall(ctx, 'S2C', { dado: C_DADO, base: C_BASE, top: 120, phase: -40, mod: [['red', 520], ['vista', 140], ['ochre', 360], ['vista', 140]] });
    SEN.mosaicFloor(ctx, C_BASE, 1100, 15);
    // pencere ışığı soldan, alçaktan (tepeden koni değil)
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 160, 520, 1000, 'rgba(255,224,170,.6)'); ctx.restore();
    column(ctx, 120, 60, C_BASE + 20, 96, 610); column(ctx, 1840, 60, C_BASE + 20, 96, 620);
    // dinleyiciler: iki basamak (arka yüksek ve küçük); fısıltı 'sestertius'ta
    const wh = ramp(t, tX - .15, tX + .6, E.io2), wh2 = ramp(t, tX + .5, tX + 1.2, E.io2);
    bench(ctx, 1080, 1760, 800, 60, 40);
    const b1 = seated(1300, 790, 4.6, -1, LK_L[0], 31, { torso: .16, neck: .16, head: .04 });
    const b2 = seated(1560, 790, 4.4, 1, LK_L[1], 32, { neck: -.02 + .25 * wh2, head: .04 + .1 * wh2, torso: .05 + .12 * wh2 }); // dinleyen başka yöne dönük (sırasız)
    for (const f of [b1, b2]) { const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); f.ik.hN = [th[0] + f.dir * 8, th[1] - 10]; f.ik.hF = [th[0] - f.dir * 10, th[1] - 6]; }
    figure(ctx, b1); figure(ctx, b2);
    bench(ctx, 960, 1820, 930, 60, 60);
    const a1 = seated(1080, 920, 5.4, -1, LK_L[2], 33, { torso: .22, neck: .02, head: -.12 });
    const a2 = seated(1370, 920, 5.4, -1, LK_L[0], 34, { neck: .08 - .2 * wh, head: .06 - .1 * wh });
    const a3 = seated(1640, 920, 5.3, -1, LK_L[3], 35, { torso: .05 + .2 * wh, neck: .08 + .16 * wh, head: .06 + .04 * wh });
    for (const f of [a1, a2]) { const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, f === a1 ? .95 : .6)); f.ik.hN = [th[0] - 8, th[1] - 10]; f.ik.hF = [th[0] + 10, th[1] - 6]; } // a1 öne eğik, eli dizinde
    { const { J, M } = joints(ctx, a3), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)), sh = jointPt(ctx, M, J.shoulder);
      a3.ik.hF = [th[0] + 10, th[1] - 6]; a3.ik.hN = [th[0] - 8, th[1] - 10]; void sh; } // fısıltı: yalnız eğilme; el dizde (yüz önünde dik el 'dua' okunuyordu)
    figure(ctx, a1); figure(ctx, a2); figure(ctx, a3);
    // senatör: ayakta, sağa (dinleyenlere) dönük; yüzü öfkeli
    const s = 6.6, x = 640, ang = ramp(t, tS - .1, tS + .6, E.io2), ask = ramp(t, tH - .1, tH + .6, E.io2) * (1 - ramp(t, tF - .3, tF, E.io2)), pt = ramp(t, tF - .15, tF + .5, E.outBack);
    const fS = { x, y: C_FL - 48 * s + 4, s, dir: 1, sty: SEN.STY_FR, lk: LK_SENATOR, seed: 21, idle: .8,
      p: { torso: .04 + .04 * pt, neck: .04 + .06 * pt, head: -.02, handN: pt > .5 ? 'point' : 'flat', handF: 'fist', ankN: 0, ankF: 0, mouthFlat: true, scowl: .9 * ang, brow: .5 * ang },
      ik: { fN: [x + 30, C_FL - 3, 0], fF: [x - 22, C_FL - 3, 0] } };
    { const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip);
      const rest = [hip[0] + 24, hip[1] - 10], askP = [sh[0] + 70, sh[1] + 70], ptP = [sh[0] + 125, sh[1] + 56]; // gösteren kol: dirsek bükük, omuz hizasının altında (selam değil)
      fS.ik.hN = pt > 0 ? at2(lerp2(rest, askP, ask), ptP, pt) : lerp2(rest, askP, ask); fS.ik.hF = [hip[0] - 18, hip[1] - 4]; }
    SEN.castShadow(ctx, { ...fS, x: x - 90, y: fS.y - 40, ik: { ...fS.ik, fN: [fS.ik.fN[0] - 90, fS.ik.fN[1] - 40, 0], fF: [fS.ik.fF[0] - 90, fS.ik.fF[1] - 40, 0], hN: [fS.ik.hN[0] - 90, fS.ik.hN[1] - 40], hF: [fS.ik.hF[0] - 90, fS.ik.hF[1] - 40] } }, { a: .18, col: '#3A0F0A', blur: 6 });
    figure(ctx, fS);
  });

  // ───────────────────────── P028 · geniş · D03 · kapak B: masa dizisi ─────────────────────────
  // Sonu görünmeyen aynı yuvarlak limon ağacı masalar, kıvrık fildişi ayaklar (kapak B, K3 tur 3 masası). En öndeki masa kehribar; Seneca orada.
  //   D03@fildişi: fildişi ayaklarda ışık dalgası geçer (ara) · D03@beş: uzak sıralar sisten çıkar (ara)
  //   D03@masa: kamera dizinin içine kayar · D03@yazıp: Seneca kalemi kaldırır (ara) · D03@zorbanın: yazar
  function tableAt(ctx, x, y, k, top, leg, edge, grain, shine = 0, lamp = -1, t = 0) {
    const R = 150 * k, ry = 56 * k, th = 30 * k, L = 100 * k;
    const legAt = (lx, ly, sg, col) => { ctx.fillStyle = col; ctx.strokeStyle = 'rgba(40,24,14,.6)'; ctx.lineWidth = Math.max(1, 2 * k);
      ctx.beginPath(); ctx.moveTo(lx - 9 * k, ly); ctx.bezierCurveTo(lx + sg * 26 * k - 9 * k, ly + L * .3, lx + sg * 2 * k - 6 * k, ly + L * .7, lx + sg * 4 * k - 4 * k, ly + L * .88);
      ctx.quadraticCurveTo(lx + sg * 22 * k, ly + L * .9, lx + sg * 24 * k, ly + L); ctx.lineTo(lx - sg * 6 * k, ly + L);
      ctx.bezierCurveTo(lx + sg * 2 * k + 4 * k, ly + L * .75, lx + sg * 12 * k + 6 * k, ly + L * .35, lx + 9 * k, ly); ctx.closePath(); ctx.fill(); ctx.stroke();
      if (shine > 0) { ctx.strokeStyle = `rgba(255,246,220,${(.8 * shine).toFixed(3)})`; ctx.lineWidth = Math.max(1, 3 * k); ctx.beginPath(); ctx.moveTo(lx - 5 * k, ly + 6 * k); ctx.bezierCurveTo(lx + sg * 22 * k - 5 * k, ly + L * .3, lx + sg * 2 * k - 3 * k, ly + L * .65, lx + sg * 2 * k - 2 * k, ly + L * .84); ctx.stroke(); } };
    legAt(x + R * .08, y + th + ry * .55, .7, mixCol(leg, '#000', .25)); // arka ayak da pençeli (sivri uç bıçak okunmasın)
    legAt(x - R * .62, y + th + ry * .3, -1, leg); legAt(x + R * .62, y + th + ry * .3, 1, leg);
    ctx.fillStyle = edge; ctx.beginPath(); ctx.ellipse(x, y + th, R, ry, 0, 0, PI); ctx.lineTo(x - R, y); ctx.ellipse(x, y, R, ry, 0, PI, 0, true); ctx.closePath(); ctx.fill();
    ctx.fillStyle = top; ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.clip(); ctx.strokeStyle = grain; ctx.lineWidth = Math.max(1, 2.4 * k);
    for (let i = 0; i < 6; i++) { const yy = y - ry + (i + .5) * ry * 2 / 6; ctx.beginPath(); ctx.moveTo(x - R, yy); ctx.bezierCurveTo(x - R * .4, yy - 10 * k + i * 3 * k, x + R * .2, yy + 12 * k, x + R, yy - 6 * k); ctx.stroke(); }
    ctx.restore();
    ctx.strokeStyle = 'rgba(30,14,6,.5)'; ctx.lineWidth = Math.max(1, 2 * k); ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.stroke();
    if (lamp >= 0) { // her masada aynı pişmiş toprak kandil; lamp 0..1 yanar (alev + yumuşak ışık)
      const lx = x + R * .25, ly = y - 4 * k;
      ctx.fillStyle = '#7A4A2E'; ctx.beginPath(); ctx.ellipse(lx, ly, 26 * k, 10 * k, 0, 0, TAU); ctx.fill(); ctx.fillRect(lx + 18 * k, ly - 5 * k, 16 * k, 7 * k);
      if (lamp > 0) { const fh = (22 + 3 * Math.sin(t * 11 + x)) * k * lamp;
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, lx + 30 * k, ly - 12 * k, 120 * k, `rgba(255,190,110,${(.28 * lamp).toFixed(3)})`); ctx.restore();
        ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(lx + 26 * k, ly - 4 * k); ctx.quadraticCurveTo(lx + 32 * k, ly - 4 * k - fh * .6, lx + 30 * k, ly - 4 * k - fh); ctx.quadraticCurveTo(lx + 24 * k, ly - 4 * k - fh * .5, lx + 26 * k, ly - 4 * k); ctx.fill(); }
    }
  }
  const VX = 1150, VY = 150;
  const PP = (X, Z) => [VX + X / Z, VY + 900 / Z];
  function tableHall(ctx, t, o) {
    // salon: arkada koyu kırmızı (sonu görünmez), zemin açık mozaik (kırmızı leke yok); uzak sıralar sise karışır
    const g = ctx.createLinearGradient(0, -200, 0, 1300); g.addColorStop(0, '#4A1C14'); g.addColorStop(.22, '#7A3526'); g.addColorStop(.42, '#B98466'); g.addColorStop(.7, F.floorD); g.addColorStop(1, F.floor);
    ctx.fillStyle = g; ctx.fillRect(-600, -400, 3200, 2000);
    ctx.strokeStyle = 'rgba(60,36,22,.22)'; ctx.lineWidth = 2;
    for (let X = -8000; X <= 8000; X += 420) { const a = PP(X, .8), b = PP(X, 40); ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); }
    for (let Z = 1; Z < 30; Z *= 1.35) { const a = PP(-9000, Z), b = PP(9000, Z); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    const items = [];
    for (let zi = 0; zi < 18; zi++) for (let xi = -2; xi <= 4; xi++) items.push({ X: 300 + xi * 760 + (zi % 2) * 380, Z: 1.7 + zi * .85, zi });
    items.sort((a, b) => b.Z - a.Z);
    for (const it of items) {
      const [x, y] = PP(it.X, it.Z), k = 1.25 / it.Z, R = 150 * k;
      if (x < -500 || x > 2400 || y > 1300) continue;
      if (Math.abs(x - 900) < 330 && y > 640) continue; // öndeki masa ve Seneca'nın yeri
      // 'beş'te uzak sıralar sisten çıkar (sis geri çekilir)
      const fogL = lerp(5.5, 11, o.far), fog = clamp((it.Z - 1.6) / fogL);
      const sh = clamp(1 - Math.abs((x - lerp(-400, 2300, o.sweep)) / 260)) * (1 - fog) * (o.sweep > 0 && o.sweep < 1 ? 1 : 0);
      tableAt(ctx, x, y - 100 * k, k, mixCol('#8A7258', '#3A1A12', fog), mixCol('#E6DCC4', '#4A221A', Math.min(1, fog * 1.1)), mixCol('#5A4434', '#2E120C', fog), `rgba(50,30,20,${(.3 * (1 - fog)).toFixed(3)})`, sh, ramp(t, o.tL + it.zi * .28, o.tL + it.zi * .28 + .4, E.out2), t);
    }
  }
  plan('P028', (ctx, st) => {
    const t = st.t, tFi = Wd('D03', 'fildişi'), tB = Wd('D03', 'beş'), tM = PE('P028', 0), tZ = PE('P028', 1), tY = Wd('D03', 'yazıp');
    const o = { sweep: ramp(t, tFi - .1, tFi + 1.6, E.lin), far: ramp(t, tB - .2, tB + 1.4, E.io2), tL: Wd('D03', 'tarihçi') }; // 'tarihçi'den itibaren kandiller sıra sıra, önden arkaya yanar
    baseT(ctx);
    // geniş başlar (yüksekten), 'masa'da dizinin içine, öndeki masaya kayar
    const m = ramp(t, tM - .1, tM + 2.4, E.io2);
    const dl = E.sine(clamp((t - st.at) / (tM - st.at))); // plan başından 'masa'ya kadar sıraların arasında yavaş ilerleme (dolly)
    camAt(ctx, lerp(lerp(1060, 1010, dl), 930, m), lerp(lerp(520, 580, dl), 690, m), lerp(lerp(1.0, 1.16, dl), 1.42, m));
    tableHall(ctx, t, o);
    // öndeki masa: kehribar (tek vurgu), üstünde açık mumlu diptik
    const fx = 900, fy = 800, k = 1.12;
    tableAt(ctx, fx, fy, k, F.amber, F.ivory, F.amberD, 'rgba(110,50,10,.45)', o.sweep > 0 && o.sweep < 1 ? clamp(1 - Math.abs(fx - lerp(-400, 2300, o.sweep)) / 260) : 0);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, fx - 40, fy - 10, 260, 'rgba(255,214,150,.6)'); ctx.restore();
    ctx.save(); ctx.translate(fx - 10, fy - 6); ctx.transform(1, 0, -.3, .42, 0, 0);
    for (const x0 of [-150, 4]) { ctx.fillStyle = '#9C7A52'; ctx.fillRect(x0, -60, 146, 120); ctx.fillStyle = '#8E5E1E'; ctx.fillRect(x0 + 10, -50, 126, 100); }
    // kazınan satırlar: 'zorbanın'da sağ kanatta çizgi çizgi uzar (okunmaz ölçek: yalnız oluk)
    const wr = ramp(t, tZ - .05, tZ + 1.6, E.lin);
    ctx.strokeStyle = '#EDCB82'; ctx.lineWidth = 3;
    for (let i = 0; i < 4; i++) { const L0 = i < 2 ? 90 : 0, L1 = i === 2 ? 80 * clamp(wr * 2) : i === 3 ? 50 * clamp(wr * 2 - 1) : 0; const Lw = L0 + L1; if (Lw <= 0) continue; ctx.beginPath(); ctx.moveTo(20, -36 + i * 22); ctx.lineTo(20 + Lw, -36 + i * 22); ctx.stroke(); }
    for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-136, -36 + i * 22); ctx.lineTo(-136 + 96 - i * 14, -36 + i * 22); ctx.stroke(); }
    ctx.restore();
    // Seneca: taburede, sola (masaya) dönük; 'yazıp'ta kalemi kaldırır, 'zorbanın'da yazar (yumruk masaya vurmaz: kalem görünür)
    const sS = 6.4, X = 1130, FL = 1010, lift = ramp(t, tY - .1, tY + .5, E.io2);
    ctx.fillStyle = '#4A3426'; ctx.fillRect(X - 70, FL - 170, 150, 18); for (const lx of [X - 60, X + 60]) ctx.fillRect(lx, FL - 152, 12, 152); // tabure
    const wx = lerp(fx + 20, fx + 80, wr) + Math.sin(t * 14) * 5 * (wr > 0 && wr < 1 ? 1 : 0), wy = fy - 18 - 22 * lift * (1 - clamp(wr * 4)) + (wr > 0 ? Math.abs(Math.sin(t * 9)) * 3 : 0);
    const fS = { x: X, y: FL - 170 - 4 * sS, s: sS, dir: -1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .5, extra: SEN.drape(SEN.LK_SEN.himCol),
      p: { torso: .28, neck: .22, head: .26, handN: 'fist', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [X - 150, FL - 3, 0], fF: [X - 120, FL - 3, 0], hN: [wx, wy], hF: [fx + 120, fy - 10] } };
    figure(ctx, fS);
    ctx.strokeStyle = '#2A2420'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(wx + 6, wy - 34); ctx.lineTo(wx - 14, wy + 4); ctx.stroke();
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 61.10', st.lt, st.d) });
})();
