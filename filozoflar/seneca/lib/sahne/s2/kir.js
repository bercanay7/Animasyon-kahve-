// KIR seti, SAHİP-2: P033, P040, P041, P043. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js). Her şey IIFE içinde.
// Manzaralar duvarda çerçeveli pano olarak açılır (SEN.landscape gibi; çerçeve duvarın kırmızısı). Yürüyenler walkScene ile (x sürekli: ayak kaymaz).
'use strict';
(() => {
  const F = SEN.FR;
  const PN = { x0: 60, y0: 40, x1: 1860, y1: 1010 };
  function panel(ctx, draw) {
    const { x0, y0, x1, y1 } = PN;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip(); draw(ctx); ctx.restore();
    ctx.save(); ctx.fillStyle = F.red; ctx.beginPath(); ctx.rect(-800, -800, 3600, 2800); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
    SEN.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, F.cream, 3, 361);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, F.blackL, 5, 365);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, F.ochre, 3, 369);
  }
  function sky(ctx, ev, t, seed = 51) {
    const g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, mixCol('#BCC7C0', '#8E9AA4', ev)); g.addColorStop(.6, mixCol('#E2D6B4', '#D8BC94', ev)); g.addColorStop(1, mixCol('#EFD49E', '#E2A870', ev));
    ctx.fillStyle = g; ctx.fillRect(-200, -200, 2400, 1500);
    const r = rng(seed); ctx.fillStyle = 'rgba(246,238,222,.5)';
    for (let i = 0; i < 8; i++) { const cx = ((r() * 2200 + t * (7 + r() * 6)) % 2200) - 140, cy = 110 + r() * 240; ctx.beginPath(); ctx.ellipse(cx, cy, 110 + r() * 110, 11 + r() * 9, 0, 0, TAU); ctx.fill(); }
  }
  function hills(ctx, ev, pts1, pts2, base = 1200) {
    ctx.fillStyle = mixCol('#B2B49A', '#9A9C86', ev); ctx.beginPath(); spline(ctx, pts1, false, .8); ctx.lineTo(2000, base); ctx.lineTo(-100, base); ctx.fill();
    ctx.fillStyle = mixCol('#97A07C', '#7F876C', ev); ctx.beginPath(); spline(ctx, pts2, false, .8); ctx.lineTo(2000, base); ctx.lineTo(-100, base); ctx.fill();
  }
  const LKB = { bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .8, garment: 'robe', himation: true, noHemBand: true };

  // ───────────── P033 · geniş · D08 · erdem yolu (simgesel) ─────────────
  // Uzun, tepeye kıvrılan açık toprak yol. Çok önde, tepenin sırtında küçük koyu bir gölge yürür (ışık, hale, kanat yok: yalnız uzak siluet).
  // Seneca önde, yolun başında aksayarak yürür: adım hızı bir bacakta düşer, gövde o adımda çöker (x hızdan integral: ayak kaymaz).
  //   D08@yaşamadığım: Seneca yürümeye başlar (ara) · D08@hayatı: öndeki gölge sırtı aşar, yarısı tepenin ardında (ara)
  //   D08@gerisinden: kamera geri çekilir, aradaki mesafe görünür (ara) · D08@aksayarak: sendeler ama yürür
  const RD = x => 935 - .085 * (x - 200) - 26 * Math.sin((x - 200) / 520);
  const ROADF = groundOf(RD);
  const RFAR = x => 545 - .16 * (x - 1300);
  const ROADFAR = groundOf(RFAR);
  function limpX(t, t0, tGo, tA, x0, v0, S2) {
    // sayısal integral: hız adım evresine bağlı (aksak bacakta yavaş), 'aksayarak'ta bir an neredeyse durur
    let x = x0; const dt = 1 / 120;
    for (let u = t0; u < t; u += dt) {
      const go = ramp(u, tGo - .2, tGo + 1.0, E.io2), ph = (x / S2) * TAU, limp = Math.max(0, Math.sin(ph + .4));
      const st = 1 - .85 * Math.exp(-((u - tA - .25) ** 2) / .09);
      x += v0 * go * (1 - .62 * limp) * st * dt;
    }
    return x;
  }
  plan('P033', (ctx, st) => {
    const t = st.t, tY = Wd('D08', 'yaşamadığım'), tH = Wd('D08', 'hayatı'), tG = Wd('D08', 'gerisinden'), tA = PE('P033', 0);
    const back = ramp(t, tG - .2, tG + 2.2, E.io2);
    const s = 3.3, S2 = 34 * s, x = limpX(t, st.at, tY, tA, 330, 92, S2);
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(x + 260, 980, back), lerp(RD(x) - 230, 560, back), lerp(1.55, 1.02, back));
    panel(ctx, c => {
      sky(c, .25, t);
      // uzak tepe ve sırt (yolun bittiği yer): sırt çizgisi öndeki gölgeyi örter
      hills(c, .25, [[0, 600], [300, 560], [700, 580], [1000, 520], [1400, 470], [1650, 430], [1950, 470]], [[0, 700], [400, 660], [800, 680], [1200, 620], [1600, 600], [1950, 640]]);
      // uzak yol (tepeye tırmanır)
      c.fillStyle = '#E3CFA2'; c.beginPath(); c.moveTo(900, 690); c.quadraticCurveTo(1200, 600, 1300, 545); c.lineTo(1760, 472); c.lineTo(1772, 478); c.lineTo(1310, 560); c.quadraticCurveTo(1220, 620, 960, 700); c.fill();
      // öndeki uzak yürüyen: küçük, koyu siluet; 'hayatı'nda sırtın ardına iner
      { const fx = 1500 + (t - st.at) * 26, crest = ramp(t, tH - .2, tH + 2.4, E.io2);
        c.save(); c.beginPath(); c.rect(-100, -100, 2200, RFAR(fx) + 2 - 30 * crest + 100); c.clip();
        walkScene(c, null, fx, .95, t, 1, { ground: { y: x2 => RFAR(x2) + 30 * crest, a: ROADFAR.a, n: ROADFAR.n }, noCam: true, sty: SEN.STY_FR, lk: { ...LKB, hairPts: SEN.HAIR_SEN, robeCol: '#2B1E18', himCol: '#2B1E18' }, lean: .12 });
        c.restore(); }
      // sırt (önde): yeşil toprak, uzak yolun bittiği yer
      c.fillStyle = mixCol('#97A07C', '#8A9270', .3); c.beginPath(); c.moveTo(1500, 560); c.quadraticCurveTo(1700, 500, 1950, 520); c.lineTo(1950, 700); c.lineTo(1500, 700); c.fill();
      for (const [px, h] of [[640, 120], [690, 150], [1180, 90], [1820, 110]]) SEN.cypressF(c, px, 690, h);
      SEN.umbrellaPine(c, 300, 700, 200, 4);
      // ön ova ve yol
      c.fillStyle = '#C3AE7A'; c.fillRect(-100, 690, 2200, 600);
      for (let i = 0; i < 6; i++) { c.fillStyle = i % 2 ? 'rgba(127,140,99,.32)' : 'rgba(215,168,81,.22)'; c.beginPath(); c.ellipse(260 + i * 300, 760 + (i % 3) * 40, 240, 26, -.05, 0, TAU); c.fill(); }
      c.fillStyle = '#E6D3A8'; c.beginPath();
      for (let xx = -100; xx <= 1000; xx += 20) { const yy = RD(xx), w = lerp(46, 16, clamp((xx + 100) / 1100)); xx === -100 ? c.moveTo(xx, yy + w * .4) : c.lineTo(xx, yy + w * .4); }
      c.quadraticCurveTo(1000, 720, 960, 700); c.lineTo(900, 690); c.quadraticCurveTo(980, 712, 980, 735);
      for (let xx = 980; xx >= -100; xx -= 20) { const yy = RD(xx), w = lerp(46, 16, clamp((xx + 100) / 1100)); c.lineTo(xx, yy - w * 1.6); }
      c.fill();
      SEN.dabs(c, 1500, 960, 300, 70, '#58633F', 60, 33); SEN.dabs(c, 60, 990, 160, 80, '#4F5A39', 40, 34);
      // Seneca: aksayarak yürür (dir +1). Aksak adımda gövde ve baş öne çöker; 'aksayarak'ta sendeler
      const ph = (x / S2) * TAU, limp = Math.max(0, Math.sin(ph + .4)), stum = Math.exp(-((t - tA - .25) ** 2) / .09);
      c.save(); c.fillStyle = 'rgba(60,40,26,.25)'; c.beginPath(); c.ellipse(x, RD(x) + 2, 34, 5, 0, 0, TAU); c.fill(); c.restore();
      walkScene(c, null, x, s, t, 1, { ground: ROADF, noCam: true, sty: SEN.STY_FR, lk: SEN.LK_SEN, stand: 1 - ramp(t, tY - .2, tY + .6, E.io2), lean: .1 + .08 * limp + .14 * stum, neck: .06 + .06 * limp + .1 * stum, head: .04, stride: 30 });
    });
  });

  // ───────────── P040 · geniş · E07 · kır evinin kapısında kalabalık ─────────────
  // Akşam. Evin önü: krem duvar, çift kanatlı kapı, üstte pencere. Kapının önünde sırasız bekleyen yedi kişi (farklı yönler, boylar, aralıklar).
  //   E07@kapıda: kapı kapanır · E07@kente: iki kişi döner, sola yürüyüp gider (ara) · E07@hastaymış: bir kişi daha gider (ara)
  //   E07@kitaplarına: pencerede kandil yanar; içeride raf ve okuyan Seneca'nın gölgesi
  const CROWD = [ // derinlik (y ve ölçek) ve yön karışık: sıra/kuyruk okunmasın; kimse birbirine değmez
    { x: 470, y: 1004, s: 3.9, dir: 1, lk: { ...LKB, hairPts: SEN.HAIR_SEN, robeCol: '#33302A', himCol: '#7E7258' }, leave: 'kente', k: 0 },
    { x: 610, y: 922, s: 2.9, dir: -1, lk: { ...LKB, hairPts: SEN.LK_DO2.hairPts, robeCol: '#3A2C26', himCol: '#5E6A4A' }, leave: null },
    { x: 730, y: 968, s: 3.4, dir: 1, lk: { ...LKB, hairPts: SEN.LK_DO2.hairPts, robeCol: '#3A3030', himCol: '#8A6A4A' }, leave: 'kente', k: 1 },
    { x: 840, y: 912, s: 2.75, dir: 1, lk: { ...LKB, hairPts: SEN.HAIR_SEN, old: true, robeCol: '#2E2A26', himCol: '#6A5A66' }, leave: null },
    { x: 975, y: 996, s: 3.75, dir: -1, lk: { ...LKB, hairPts: SEN.HAIR_SEN, robeCol: '#3A2A22', himCol: '#9A8A6A' }, leave: 'hastaymış', k: 0 },
    { x: 1070, y: 936, s: 3.05, dir: 1, lk: { ...LKB, hairPts: SEN.LK_DO2.hairPts, robeCol: '#2E3028', himCol: '#6E6450' }, leave: null },
    { x: 1185, y: 958, s: 3.3, dir: 1, lk: { ...LKB, hairPts: SEN.HAIR_SEN, robeCol: '#3A3028', himCol: '#7A6A52' }, leave: null },
  ];
  plan('P040', (ctx, st) => {
    const t = st.t, tK = PE('P040', 0), tKi = PE('P040', 1), tL = { kente: Wd('E07', 'kente'), hastaymış: Wd('E07', 'hastaymış') };
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(980, 1010, E.sine(st.p)), lerp(600, 590, E.sine(st.p)), lerp(1.05, 1.1, E.sine(st.p)));
    panel(ctx, c => {
      sky(c, .7, t);
      hills(c, .7, [[0, 560], [400, 520], [800, 545], [1200, 500], [1600, 520], [1950, 500]], [[0, 640], [500, 610], [900, 630], [1400, 600], [1950, 620]]);
      SEN.umbrellaPine(c, 260, 900, 380, 6); SEN.cypressF(c, 1820, 900, 330); SEN.cypressF(c, 1740, 900, 260);
      // ev cephesi: krem duvar, kiremit saçak, kapı, pencere
      SEN.brushRect(c, 1140, 420, 760, 482, F.cream, 901, { dens: .4 });
      c.fillStyle = '#8E5538'; c.beginPath(); c.moveTo(1110, 420); c.lineTo(1150, 388); c.lineTo(1900, 388); c.lineTo(1930, 420); c.fill();
      // pencere: 'kitaplarına'da kandil; içeride raf (kitap rulolarının yuvarlak uçları) ve Seneca'nın başı (profil siluet)
      const lit = ramp(t, tKi - .1, tKi + .8, E.io2), wx = 1560, wy = 500, ww = 170, wh = 140;
      c.fillStyle = mixCol('#3A3430', '#E8B060', lit); c.fillRect(wx, wy, ww, wh);
      if (lit > 0) {
        c.save(); c.beginPath(); c.rect(wx, wy, ww, wh); c.clip(); c.globalAlpha = lit;
        c.fillStyle = '#7A4A26'; c.fillRect(wx + 96, wy + 10, 70, wh - 10);
        for (let i = 0; i < 4; i++) for (let k = 0; k < 3; k++) { c.fillStyle = '#E8D8B0'; c.beginPath(); c.arc(wx + 108 + k * 20, wy + 26 + i * 30, 7, 0, TAU); c.fill(); c.fillStyle = '#9A6A3A'; c.beginPath(); c.arc(wx + 108 + k * 20, wy + 26 + i * 30, 2.5, 0, TAU); c.fill(); } // rulo uçları: yalnız daire (halka tarama yok)
        figure(c, { x: wx + 54, y: wy + 150, s: 2.4, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .3, p: { torso: .1, neck: .3, head: .2, handN: 'flat', handF: 'flat', mouthFlat: true }, ik: { fN: [wx + 90, wy + 260, 0], fF: [wx + 80, wy + 260, 0], hN: [wx + 86, wy + 118], hF: [wx + 80, wy + 124] } });
        c.globalCompositeOperation = 'lighter'; glow(c, wx + 40, wy + 60, 120, 'rgba(255,190,100,.35)'); c.restore();
        c.save(); c.globalCompositeOperation = 'soft-light'; glow(c, wx + ww / 2, wy + wh + 30, 260 * lit, 'rgba(255,200,120,.6)'); c.restore();
      }
      c.strokeStyle = '#5A4632'; c.lineWidth = 8; c.strokeRect(wx, wy, ww, wh);
      // kapı: 'kapıda' kapanır (kanatlar ortada birleşir; içerideki sıcak ışık kesilir)
      const op = 1 - ramp(t, tK - .1, tK + .9, E.io2), dx0 = 1290, dw = 220, dy0 = 600, dy1 = 900;
      c.fillStyle = '#E3B46A'; c.fillRect(dx0, dy0, dw, dy1 - dy0);
      const lw = dw / 2 * (1 - .9 * op); c.fillStyle = '#5A4030'; c.fillRect(dx0, dy0, lw, dy1 - dy0); c.fillRect(dx0 + dw - lw, dy0, lw, dy1 - dy0);
      c.strokeStyle = F.ochreD; c.lineWidth = 3; if (lw > 24) for (const xx of [dx0 + 10, dx0 + dw - lw + 10]) c.strokeRect(xx, dy0 + 20, lw - 20, 120);
      SEN.brushRect(c, dx0 - 24, dy0 - 28, dw + 48, 28, F.ochre, 902, { strokes: false });
      if (op > 0) { c.save(); c.globalCompositeOperation = 'soft-light'; glow(c, dx0 + dw / 2, dy1 + 40, 380 * op, `rgba(255,214,150,${(.7 * op).toFixed(3)})`); c.restore(); }
      // zemin
      c.fillStyle = '#C9B48A'; c.fillRect(-100, 900, 2200, 400);
      SEN.brushLine(c, [1140, 902], [1900, 902], 'rgba(90,70,40,.5)', 3, 903);
      // kalabalık: önce arkadakiler (küçük y)
      const ground = y => groundOf(() => y);
      [...CROWD].sort((a, b) => a.y - b.y).forEach((p, i) => {
        if (p.leave) {
          const t0 = tL[p.leave] + p.k * .5, go = ramp(t, t0 - .1, t0 + .4, E.io2);
          // durur → döner (sola) → yürür: yürüyüş x sürekli (hız sabit), dönüşte duruş
          const turn = t > t0 ? -1 : p.dir, x = p.x - Math.max(0, t - t0 - .2) * 70 * p.s / 3.2;
          walkScene(c, null, x, p.s, t, turn, { ground: ground(p.y), noCam: true, sty: SEN.STY_FR, lk: p.lk, stand: 1 - go * (t > t0 + .2 ? 1 : 0), lean: .05, neck: .04, head: 0, p: t > t0 + .2 ? {} : { shN: .05, elN: .3, shF: .05, elF: .25, handN: 'flat', handF: 'flat', mouthFlat: true } });
          return;
        }
        const sway = Math.sin(t * .8 + i * 1.7) * .03;
        walkScene(c, null, p.x, p.s, t, p.dir, { ground: ground(p.y), noCam: true, sty: SEN.STY_FR, lk: p.lk, stand: 1, lean: .04 + sway, neck: .06 + (i % 3) * .04 + .1 * ramp(t, tK, tK + .8, E.io2) * (p.dir > 0 ? 1 : 0), head: .02,
          p: { shN: .05 + (i % 2) * .1, elN: .3, shF: .05, elF: .25 + (i % 3) * .1, handN: 'flat', handF: 'flat', mouthFlat: true } });
      });
    });
  });

  // ───────────── P041 · orta · E08 · araba yolda; Paulina tutmaya çalışır (Mektup 104) ─────────────
  // İki tekerlekli, tenteli araba (katır kadraj dışında, sağda; yalnız koşum kayışları). Seneca içeride oturur, sağa dönük.
  // Paulina arabanın arka köşesinde, sağa dönük; eli arabanın kenarında.
  //   E08@Paulina: Paulina'nın eli arabanın kenarına · E08@ateşlenince: Seneca örtüsüne sarınır, öne çöker (ara)
  //   E08@istiyor: arabacı kayışları gerer, araba sarsılır (ara) · E08@tutmaya: araba yürür; Paulina iki adım izler, eli kayar, durur
  const C_GY = 900;
  function carriage(ctx, x, y, t, rot) {
    // x: arka kenar; gövde sağa doğru. Tekerlek dönmesi rot (yol / yarıçap): kaymaz
    const R = 96, ax = x + 230, ay = y - R;
    ctx.save();
    // gövde (kutu), tente (yarım kemer kumaş), oturak
    ctx.fillStyle = '#6A4A30'; ctx.fillRect(x, ay - 120, 420, 110);
    ctx.fillStyle = '#5A3E26'; ctx.fillRect(x, ay - 22, 420, 16);
    SEN.brushLine(ctx, [x + 6, ay - 100], [x + 414, ay - 100], F.ochreD, 3, 911);
    // kapalı kabin (carpentum): düz yan duvar, üstte basık kumaş dam; Seneca yan pencereden görünür (kemer/halka yok: hale okunmasın)
    ctx.fillStyle = '#8A6A44'; ctx.fillRect(x + 10, ay - 330, 400, 214);
    ctx.fillStyle = '#C8B07A'; ctx.beginPath(); ctx.moveTo(x - 4, ay - 326); ctx.quadraticCurveTo(x + 210, ay - 372, x + 424, ay - 326); ctx.lineTo(x + 424, ay - 312); ctx.lineTo(x - 4, ay - 312); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(120,90,50,.55)'; ctx.lineWidth = 2; for (let i = 1; i < 8; i++) { ctx.beginPath(); ctx.moveTo(x + i * 52, ay - 350 + Math.abs(i - 4) * 5); ctx.lineTo(x + i * 52, ay - 314); ctx.stroke(); }
    ctx.fillStyle = '#3A2C22'; ctx.fillRect(x + 120, ay - 292, 250, 160); // pencere içi (gölge)
    // ok (sırık) ve kayışlar sağa, kadraj dışına (katır)
    ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(x + 410, ay - 40); ctx.lineTo(x + 900, ay - 70); ctx.stroke();
    ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x + 400, ay - 150); ctx.quadraticCurveTo(x + 650, ay - 120 + Math.sin(t * 3) * 4, x + 900, ay - 150); ctx.stroke();
    ctx.restore();
    return { ax, ay, R, rot };
  }
  function wheel(ctx, ax, ay, R, rot) {
    ctx.save(); ctx.translate(ax, ay); ctx.rotate(rot);
    ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    ctx.lineWidth = 5; for (let i = 0; i < 10; i++) { const a = i / 10 * TAU; ctx.beginPath(); ctx.moveTo(Math.cos(a) * 14, Math.sin(a) * 14); ctx.lineTo(Math.cos(a) * (R - 4), Math.sin(a) * (R - 4)); ctx.stroke(); } // on parmak (dört kollu yıldız/haç yok)
    ctx.fillStyle = '#4A3426'; ctx.beginPath(); ctx.arc(0, 0, 16, 0, TAU); ctx.fill();
    ctx.restore();
  }
  plan('P041', (ctx, st) => {
    const t = st.t, tP = PE('P041', 0), tA = Wd('E08', 'ateşlenince'), tI = Wd('E08', 'istiyor'), tT = PE('P041', 1);
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(930, 980, E.sine(st.p)), lerp(600, 590, E.sine(st.p)), lerp(1.12, 1.16, E.sine(st.p)));
    // araba: 'tutmaya'da yürür (ivmelenir); tekerlek dönmesi = yol / yarıçap
    const tm = Math.max(0, t - tT + .05), dist = 55 * tm * tm / 2 / (1 + tm * .0) + 0, jolt = Math.exp(-((t - tI - .2) ** 2) / .02) * 6;
    const cx = 760 + Math.min(dist, 140 * tm);
    panel(ctx, c => {
      sky(c, .35, t);
      hills(c, .35, [[0, 560], [400, 530], [800, 550], [1200, 500], [1600, 520], [1950, 505]], [[0, 640], [500, 615], [900, 630], [1400, 600], [1950, 620]]);
      // geride kent (Roma): sırt üstünde damlar ve bir kemer sırası (sade, kiremit)
      c.fillStyle = '#B79A78'; for (let i = 0; i < 9; i++) { const bx = 120 + i * 58, bh = 40 + (i * 37 % 50); c.fillRect(bx, 600 - bh, 50, bh); c.fillStyle = '#9A5E3E'; c.beginPath(); c.moveTo(bx - 4, 600 - bh); c.lineTo(bx + 25, 600 - bh - 16); c.lineTo(bx + 54, 600 - bh); c.fill(); c.fillStyle = '#B79A78'; }
      for (const [px, h] of [[700, 160], [740, 120], [1700, 180]]) SEN.cypressF(c, px, 700, h);
      c.fillStyle = '#C9B48A'; c.fillRect(-100, 700, 2200, 500);
      c.fillStyle = '#E6D3A8'; c.fillRect(-100, 820, 2200, 140);
      SEN.brushLine(c, [-100, 822], [2100, 822], 'rgba(120,90,50,.35)', 3, 912);
      // araba ve içinde Seneca
      const cr = carriage(c, cx, C_GY - jolt * .3, t, 0), rot = Math.min(dist, 140 * tm) / cr.R;
      const wrap = ramp(t, tA - .1, tA + .8, E.io2);
      const fS = { x: cx + 210, y: cr.ay - 120 - 50, s: 4.6, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .6, extra: SEN.drape(SEN.LK_SEN.himCol),
        p: { torso: .12 + .14 * wrap, neck: .1 + .1 * wrap, head: .06, handN: 'fist', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
        ik: { fN: [cx + 270, cr.ay - 10, 0], fF: [cx + 250, cr.ay - 10, 0] } };
      { const { J, M } = joints(c, fS), sh = jointPt(c, M, J.shoulder), th = jointPt(c, M, lerp2(J.hip, J.LN.knee, .6)); fS.ik.hN = lerp2([th[0] + 10, th[1] - 8], [sh[0] + 14, sh[1] + 30], wrap); fS.ik.hF = [th[0] - 10, th[1] - 6]; } // örtüyü göğsüne çeker (el alına gitmez)
      c.save(); c.beginPath(); c.rect(cx + 120, cr.ay - 292, 250, 172); c.clip(); figure(c, fS); c.restore(); // yalnız pencereden görünür
      c.strokeStyle = '#5A3E26'; c.lineWidth = 8; c.strokeRect(cx + 120, cr.ay - 292, 250, 160);
      c.fillStyle = '#6A4A30'; c.fillRect(cx, cr.ay - 120, 420, 26); // kutunun üst kenarı (bacakları örter)
      wheel(c, cr.ax, cr.ay, cr.R, rot);
      // Paulina: arka köşede; 'Paulina'da eli kenara; 'tutmaya'dan sonra iki adım izler, el kayar, durur
      const s = 4.7, follow = ramp(t, tT, tT + 1.6, E.out2), px = 600 + 120 * follow;
      const handOn = ramp(t, tP - .1, tP + .6, E.io2) * (1 - ramp(t, tT + 1.0, tT + 1.5, E.io2));
      const edge = [cx + 10, cr.ay - 96];
      let hand = null;
      const fP0 = { x: px, y: C_GY - 48 * s, s, dir: 1, lk: SEN.LK_PAU, p: { torso: .05 } }, jP = joints(c, fP0), shP = jointPt(c, jP.M, jP.J.shoulder), hipP = jointPt(c, jP.M, jP.J.hip);
      hand = lerp2([hipP[0] + 18, hipP[1] + 10], [Math.min(edge[0], shP[0] + 26 * s), Math.max(edge[1], shP[1] + 8 * s)], handOn); // dirsek bükük, omuz altında
      c.save(); c.fillStyle = 'rgba(60,40,26,.25)'; c.beginPath(); c.ellipse(px, C_GY + 2, 60, 8, 0, 0, TAU); c.fill(); c.restore();
      walkScene(c, null, px, s, t, 1, { ground: groundOf(() => C_GY), noCam: true, sty: SEN.STY_FR, lk: SEN.LK_PAU, stand: 1 - ramp(t, tT + .05, tT + .3, E.io2) * (1 - ramp(t, tT + 1.3, tT + 1.7, E.io2)), lean: .08 + .1 * follow * (1 - follow), neck: .06, head: .04,
        p: { handN: handOn > .3 ? 'press' : 'flat', handF: 'flat', mouthFlat: true, shF: .05, elF: .3 }, ik: { hN: hand } });
    });
  });

  // ───────────── P043 · yakın · E10 · dere suyu avuçta; yabani meyve ─────────────
  // Seneca derenin kıyısında bir taşa oturur (sağa dönük). Yanında taş üstünde pişmiş toprak kâse (geniş ağız, koyu iç yüz; ayaksız: kadeh/kutsal kâse değil),
  // sağda yabani incir dalı. Uzakta (pano içinde) kır evine giden yol: saraydan gelen haberci.
  //   E10@Anlatılana: Seneca dereye bakar (ara) · E10@izin: başını kaldırıp yola bakar (ara)
  //   E10@bırakılmıyor: uzakta haberci döner, geri yürür · E10@zehirletmeyi: Seneca kâseyi geri iter · E10@yabani: daldan bir incir koparır (ara)
  //   E10@dereden: avucunu dereye daldırır; E10@su: su avuçta parlar; E10@içiyor: avucu ağzına götürür (ara)
  const S_X = 600, S_GY = 1050, ST_Y = 960;
  const FARY = x => 575 - .05 * (x - 900);
  function bowl(ctx, x, y, k) {
    // pişmiş toprak kâse: biraz yukarıdan; elips ağız, koyu iç yüz, kenar kalınlığı, ayak yok
    ctx.fillStyle = 'rgba(40,24,14,.3)'; ctx.beginPath(); ctx.ellipse(x + 6 * k, y + 30 * k, 64 * k, 12 * k, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#8A5A3A'; ctx.beginPath(); ctx.moveTo(x - 60 * k, y); ctx.quadraticCurveTo(x - 50 * k, y + 34 * k, x, y + 36 * k); ctx.quadraticCurveTo(x + 50 * k, y + 34 * k, x + 60 * k, y); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#A06A44'; ctx.beginPath(); ctx.ellipse(x, y, 60 * k, 16 * k, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#4A2C1C'; ctx.beginPath(); ctx.ellipse(x, y + 2 * k, 52 * k, 12 * k, 0, 0, TAU); ctx.fill();
  }
  function fig(ctx, x, y, k) { ctx.fillStyle = '#5A3A4A'; ctx.beginPath(); ctx.moveTo(x, y - 14 * k); ctx.quadraticCurveTo(x + 13 * k, y - 2 * k, x + 9 * k, y + 9 * k); ctx.quadraticCurveTo(x, y + 14 * k, x - 9 * k, y + 9 * k); ctx.quadraticCurveTo(x - 13 * k, y - 2 * k, x, y - 14 * k); ctx.fill(); ctx.strokeStyle = '#4A5638'; ctx.lineWidth = 2.5 * k; ctx.beginPath(); ctx.moveTo(x, y - 14 * k); ctx.lineTo(x + 2 * k, y - 20 * k); ctx.stroke(); }
  plan('P043', (ctx, st) => {
    const t = st.t, tAn = Wd('E10', 'anlatılana'), tIz = Wd('E10', 'izin'), tB = PE('P043', 0), tZ = PE('P043', 1), tY = Wd('E10', 'yabani'), tD = PE('P043', 2), tSu = Wd('E10', 'su'), tIc = Wd('E10', 'içiyor');
    baseT(ctx); ctx.fillStyle = F.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(860, 890, E.sine(st.p)), lerp(660, 670, E.sine(st.p)), lerp(1.36, 1.42, E.sine(st.p)));
    panel(ctx, c => {
      sky(c, .3, t);
      hills(c, .3, [[0, 520], [400, 490], [800, 510], [1200, 470], [1600, 490], [1950, 470]], [[0, 590], [500, 565], [900, 585], [1400, 560], [1950, 580]]);
      // uzak kır evi (sol) ve yol (sağa, kente)
      SEN.brushRect(c, 300, 540, 150, 50, F.cream, 931, { strokes: false }); c.fillStyle = '#9A5E3E'; c.beginPath(); c.moveTo(290, 540); c.lineTo(375, 520); c.lineTo(460, 540); c.fill();
      c.fillStyle = '#E3CFA2'; c.beginPath(); c.moveTo(450, 592); for (let x = 450; x <= 1900; x += 40) c.lineTo(x, FARY(x) + 4); for (let x = 1900; x >= 450; x -= 40) c.lineTo(x, FARY(x) - 4); c.fill();
      // haberci: kapıya doğru (sola) yürür, 'bırakılmıyor'da durur, döner, geri (sağa) yürür; x sürekli
      { const s = 1.0, sp = 40, tt = tB + .2; let x, dir, stand = 0;
        if (t < tt) { x = 560 + (tt - t) * sp; dir = -1; stand = ramp(t, tt - .5, tt, E.io2); }
        else { x = 560 + Math.max(0, t - tt - .5) * sp; dir = 1; stand = 1 - ramp(t, tt + .3, tt + .7, E.io2); }
        walkScene(c, null, x, s, t, dir, { ground: groundOf(FARY), noCam: true, sty: SEN.STY_FR, lk: { ...LKB, hairPts: SEN.LK_DO2.hairPts, garment: 'short', khiton: { col: '#3A2A22', edge: 1.1 }, himation: false }, stand, lean: .06 }); }
      SEN.cypressF(c, 220, 600, 120); SEN.cypressF(c, 1680, 600, 140); SEN.umbrellaPine(c, 1500, 610, 160, 5);
      // kıyı (çimen), dere (önde, akan), taşlar
      c.fillStyle = '#8E9A6A'; c.fillRect(-100, 600, 2200, 600);
      SEN.dabs(c, 1100, 700, 600, 60, '#7F8C63', 60, 41);
      // dere: sağ üstten sol alta çapraz bant (önde), akış çizgileri banda paralel kayar
      const SP = [[880, 1120], [1120, 1120], [1760, 690], [1660, 690]];
      c.fillStyle = '#8FA7AE'; c.beginPath(); c.moveTo(SP[0][0], SP[0][1]); c.quadraticCurveTo(1150, 940, SP[3][0], SP[3][1]); c.lineTo(SP[2][0], SP[2][1]); c.quadraticCurveTo(1380, 900, SP[1][0], SP[1][1]); c.closePath(); c.fill();
      c.save(); c.clip(); c.strokeStyle = 'rgba(240,244,240,.55)'; c.lineWidth = 3;
      for (let i = 0; i < 9; i++) { const u0 = ((t * .18 + i / 9) % 1); const a0 = [lerp(1700, 960, u0) + (i % 3 - 1) * 30, lerp(700, 1100, u0)], a1 = [a0[0] - 70, a0[1] + 40]; c.beginPath(); c.moveTo(...a0); c.lineTo(...a1); c.stroke(); }
      c.restore();
      const SY = 1000;
      // oturma taşı
      c.fillStyle = '#8A8478'; c.beginPath(); spline(c, [[S_X - 170, ST_Y + 60], [S_X - 150, ST_Y - 70], [S_X - 40, ST_Y - 98], [S_X + 70, ST_Y - 80], [S_X + 110, ST_Y + 60]], false, .8); c.fill();
      // kâse taşı (önde sağ, alçak) ve kâse: 'zehirletmeyi'de geri itilir
      const pushB = ramp(t, tZ - .05, tZ + .6, E.out2);
      c.fillStyle = '#7E786C'; c.beginPath(); c.ellipse(S_X - 250, 975, 120, 28, 0, 0, TAU); c.fill(); c.fillRect(S_X - 370, 975, 240, 80);
      const bx = S_X - 220 - 100 * pushB; bowl(c, bx, 948, .85); // kâse Seneca'nın arkasında (solda); geri, ondan uzağa itilir
      // yabani incir dalı (sağ): üç incir; biri 'yabani'de koparılır
      c.strokeStyle = '#4A3A2A'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(1180, 1060); c.quadraticCurveTo(1010, 820, 900, 640); c.stroke();
      c.lineWidth = 5; c.beginPath(); c.moveTo(1060, 870); c.quadraticCurveTo(1000, 830, 990, 790); c.stroke();
      for (const [lx, ly, a] of [[930, 640, -.9], [1000, 700, .4], [1080, 860, -.3], [1130, 960, .5], [960, 760, 1.2]]) { c.fillStyle = '#5E6B46'; c.beginPath(); c.ellipse(lx, ly, 46, 24, a, 0, TAU); c.fill(); }
      const tPick = tY - .3, picked = t > tPick + .35;
      for (const [fx, fy, k] of [[930, 690, 0], [1010, 740, 1], [1060, 810, 2]]) if (!(k === 0 && picked)) fig(c, fx, fy, 1.4);
      // Seneca (oturur, sağa dönük): poz zamanı
      const look = ramp(t, tIz - .1, tIz + .7, E.io2) * (1 - ramp(t, tZ - .4, tZ, E.io2)), down = ramp(t, tAn - .1, tAn + .7, E.io2) * (1 - ramp(t, tIz - .3, tIz, E.io2));
      const pick = ramp(t, tPick, tPick + .4, E.io2) * (1 - ramp(t, tPick + .5, tPick + 1.0, E.io2));
      const dip = ramp(t, tD - .05, tD + .6, E.io2), drink = ramp(t, tIc - .25, tIc + .6, E.io2);
      const s = 7.4;
      const fS = { x: S_X, y: ST_Y - 90 - 4 * s, s, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .5, extra: SEN.drape(SEN.LK_SEN.himCol),
        p: { torso: .12 + .38 * dip * (1 - drink) + .1 * pick, neck: .1 + .12 * down - .2 * look + .1 * drink, head: .08 + .1 * down - .1 * look + .12 * drink, handN: dip > .3 ? 'open' : 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
        ik: { fN: [S_X + 180, S_GY + 30, 0], fF: [S_X + 150, S_GY + 30, 0] } };
      const { J, M } = joints(c, fS), th = jointPt(c, M, lerp2(J.hip, J.LN.knee, .7)), sh = jointPt(c, M, J.shoulder), mouth = headPt(c, J, M, [6.6, -1.4]);
      let hN = [th[0] + 14, th[1] - 10];
      const zp = ramp(t, tZ - .35, tZ, E.io2) * (1 - ramp(t, tZ + .7, tZ + 1.2, E.io2));
      hN = lerp2(hN, [bx + 70, 950], zp);                                    // kâseyi geri (sola) iter: uzak kol değil, yakın el geriye
      hN = lerp2(hN, [926, 700], pick);                                      // inciri koparır
      hN = lerp2(hN, [980, 1010], dip * (1 - drink));                // avuç dereye
      hN = lerp2(hN, [mouth[0] + 10, mouth[1] + 26], drink);                  // avuç ağza (çenenin altında, alına değil)
      fS.ik.hN = hN; fS.ik.hF = [th[0] - 14, th[1] - 6];
      figure(c, fS);
      // elde incir (koparınca, dereye kadar), sonra kucakta
      if (picked && t < tD) fig(c, hN[0] + 8, hN[1] - 4, 1.3);
      if (t >= tD) fig(c, th[0] - 10, th[1] - 16, 1.3);
      // avuçta su: 'su'da parlar, damlar
      if (dip > .5) { const w = ramp(t, tSu - .2, tSu + .3, E.io2); if (w > 0) { c.save(); c.fillStyle = `rgba(200,224,230,${(.85 * w).toFixed(3)})`; c.beginPath(); c.ellipse(hN[0] + 6, hN[1] - 4, 18, 7, 0, 0, TAU); c.fill();
        c.strokeStyle = `rgba(255,255,255,${(.8 * w).toFixed(3)})`; c.lineWidth = 2; c.beginPath(); c.moveTo(hN[0] - 2, hN[1] - 7); c.lineTo(hN[0] + 10, hN[1] - 8); c.stroke();
        for (let i = 0; i < 3; i++) { const u = ((t * 1.6 + i / 3) % 1); c.fillStyle = `rgba(200,224,230,${(.8 * w * (1 - u)).toFixed(3)})`; c.beginPath(); c.ellipse(hN[0] + 4 + i * 5, hN[1] + 6 + u * 60, 3, 4, 0, 0, TAU); c.fill(); } c.restore(); } }
    });
  });
})();
