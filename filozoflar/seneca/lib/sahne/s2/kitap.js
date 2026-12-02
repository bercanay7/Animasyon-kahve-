// KITAP seti, SAHİP-2: P030, P031, P032. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js). Her şey IIFE içinde.
// Mutlu Yaşam Üzerine: Seneca oturur, kucağında açık rulo (yazısı okunmaz: yalnız sütun çizgileri). Eleştirmen yüzsüz koyu gölge-profil,
// AYAKLARI YERDE (yürüyerek girer: walkScene, ayak kaymaz; altında temas gölgesi) — hayalet okunmasın.
'use strict';
(() => {
  const F = SEN.FR;
  const K_FL = 900, K_DADO = 700, K_BASE = 800;
  const MODK = [['ochre', 360], ['vista', 120], ['ochre', 360], ['red', 240]];
  const LK_CRIT = { hairPts: SEN.LK_DO2.hairPts, bfHair: '#000', noBand: true, noCurls: true, garment: 'robe', himation: true, robeCol: '#000', himCol: '#000', noHemBand: true };
  const CRIT_COL = '#33261F';
  // yüzsüz siluet: figür ayrı katmanda çizilir, tek renge boyanır (iç çizgi, göz, ağız yok)
  function silhouette(ctx, draw, col = CRIT_COL, a = 1) {
    const lx = layer('s2sil'); lx.setTransform(ctx.getTransform()); draw(lx);
    lx.globalCompositeOperation = 'source-in'; lx.setTransform(1, 0, 0, 1, 0, 0); lx.fillStyle = col; lx.fillRect(0, 0, CW, CH);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= a; ctx.drawImage(LY.s2sil, 0, 0); ctx.restore();
  }
  // açık rulo: iki kısa sopa (umbilicus) arasında papirüs; hafif eğik (dik rulo + yatay kol = haç okunmasın). Yazı okunmaz: sütun sütun kısa çizgiler.
  function scroll(ctx, cx, cy, w, ang, seed) {
    const hh = 70, R = [];
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
    ctx.fillStyle = '#E8DCBC'; ctx.beginPath(); ctx.moveTo(-w / 2, -hh / 2); ctx.quadraticCurveTo(0, -hh / 2 - 6, w / 2, -hh / 2); ctx.lineTo(w / 2, hh / 2); ctx.quadraticCurveTo(0, hh / 2 + 8, -w / 2, hh / 2); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(120,90,50,.45)'; ctx.lineWidth = 1.6; ctx.stroke();
    const r = rng(seed); ctx.strokeStyle = 'rgba(70,46,24,.55)'; ctx.lineWidth = 2;
    const cols = Math.max(1, Math.floor((w - 40) / 70));
    for (let c = 0; c < cols; c++) for (let i = 0; i < 6; i++) { const x0 = -w / 2 + 24 + c * 70, y = -hh / 2 + 12 + i * 9, L = 40 + r() * 14; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + L, y); ctx.stroke(); }
    for (const sx of [-1, 1]) {
      const x = sx * w / 2; ctx.fillStyle = '#C9B48A'; ctx.beginPath(); ctx.ellipse(x, 0, 11, hh / 2 + 4, 0, 0, TAU); ctx.fill();
      ctx.fillStyle = '#4A3426'; ctx.fillRect(x - 3, -hh / 2 - 14, 6, 10); ctx.fillRect(x - 3, hh / 2 + 4, 6, 10);
    }
    const M = ctx.getTransform(); ctx.restore();
    for (const sx of [-1, 1]) { const q = ctx.getTransform().inverse().multiply(M).transformPoint(new DOMPoint(sx * w / 2, 6)); R.push([q.x, q.y]); }
    return R; // [sol, sağ] sopa (dünya)
  }
  // yakın planda tutan el: tek parça ön kol (SEN.frForearm: dirsek kadraj dışında, eklem yuvarlağı yok) + yumruk
  function holdHand(ctx, wr, a, k) {
    SEN.frForearm(ctx, wr, a, k);
    ctx.save(); ctx.translate(wr[0], wr[1]); ctx.rotate(a + PI - PI / 2); ctx.scale(k, k);
    ctx.beginPath(); spline(ctx, HAND.fist); ctx.fillStyle = SEN.STY_FR.fill; ctx.fill(); ctx.lineWidth = .3; ctx.strokeStyle = '#120C09'; ctx.stroke();
    ctx.strokeStyle = SEN.STY_FR.cut; ctx.lineWidth = .2; ctx.beginPath(); ctx.moveTo(1.6, 2.4); ctx.lineTo(-.4, 2.6); ctx.moveTo(1.8, 3.6); ctx.lineTo(-.2, 3.8); ctx.stroke();
    ctx.restore();
  }
  function room(ctx, key) {
    SEN.frescoWall(ctx, key, { dado: K_DADO, base: K_BASE, top: 110, phase: -30, mod: MODK });
    SEN.mosaicFloor(ctx, K_BASE, 1100, 25);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 380, 560, 900, 'rgba(255,220,160,.55)'); ctx.restore();
  }
  // oturan Seneca (cathedra), kucakta rulo. dir: bakış yönü. o: {look 0..1 (baş kalkar), open (rulo açıklığı), lower, chest}
  function senecaReading(ctx, x, s, dir, t, o = {}) {
    { const cx = x + dir * 30 * s / 7; ctx.save(); ctx.translate(cx, 0); ctx.scale(dir, 1); SEN.cathedra(ctx, 0, K_FL, 1.15 * s / 7); ctx.restore(); } // arkalık figürün arkasında (dir'e göre aynalanır)
    const look = o.look || 0;
    const f = { x, y: K_FL - 186 * s / 7, s, dir, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .5, extra: SEN.drape(SEN.LK_SEN.himCol),
      p: { torso: .1 - .05 * look, neck: .3 - .34 * look, head: .26 - .3 * look, handN: 'fist', handF: 'fist', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [x + dir * 120 * s / 7, K_FL - 3, 0], fF: [x + dir * 90 * s / 7, K_FL - 3, 0] } };
    const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .75)), sh = jointPt(ctx, M, J.shoulder);
    const w = lerp(130, 230, o.open ?? 1) * s / 7, cx = th[0] - dir * 6 * s / 7, cy = th[1] - 52 * s / 7 - 30 * (o.lift || 0); // rulo kucakta, gövdeye yakın (kol uzanmaz)
    // rulo önce (eller üstüne biner)
    const R = scroll(ctx, cx, cy, w, -.08 * dir, 12);
    const near = dir > 0 ? R[1] : R[0], far = dir > 0 ? R[0] : R[1];
    f.ik.hN = o.chest > 0 ? lerp2(near, [sh[0] + dir * 44 * s / 7, sh[1] + 44 * s / 7], o.chest) : near; f.ik.hF = far;
    figure(ctx, f);
    if (o.chest > 0) { /* el kendi göğsünün önünde (konuşan figür kuralı) */ }
    return f;
  }
  function critic(ctx, x, s, dir, t, o = {}) {
    // temas gölgesi (ayaklar yerde) + duvara düşen gölge + yüzsüz siluet
    const sd = o.stand ?? 1;
    ctx.save(); ctx.fillStyle = 'rgba(60,40,26,.35)'; ctx.beginPath(); ctx.ellipse(x, K_FL + 2, 70 * s / 6, 10 * s / 6, 0, 0, TAU); ctx.fill(); ctx.restore();
    const ground = groundOf(() => K_FL);
    const p = { shN: .06, elN: .3, shF: .04, elF: .25, handN: 'flat', handF: 'flat', ...(o.p || {}) };
    silhouette(ctx, c => walkScene(c, null, x, s, t, dir, { ground, noCam: true, sty: SEN.STY_FR, lk: LK_CRIT, stand: sd, lean: .04 + (o.lean || 0), neck: o.neck || 0, head: o.head || 0, p: sd > .99 ? p : {} }));
  }

  // ───────────── P030 · orta · D05 · açık rulo; eleştirmenin gölgesi ─────────────
  //   D05@kitabında: Seneca ruloyu açar (ara) · D05@Mutlu: duvarda sağdan bir gölge uzanır (ara)
  //   D05@eleştirmeni: gölgenin sahibi yürüyerek girer, rulonun yanında durur (ayaklar yerde)
  plan('P030', (ctx, st) => {
    const t = st.t, tK = Wd('D05', 'kitabında'), tM = Wd('D05', 'mutlu'), tE = PE('P030', 0);
    baseT(ctx); camAt(ctx, lerp(950, 990, E.sine(st.p)), lerp(560, 570, E.sine(st.p)), lerp(1.02, 1.07, E.sine(st.p)));
    room(ctx, 'S2K');
    // eleştirmen: 'eleştirmeni'nde sağdan yürür (x süreklidir: ayak kaymaz), rulonun yanında durur
    const go = ramp(t, tE - .3, tE + 1.5, E.out2), x = lerp(2080, 1270, go), stand = ramp(t, tE + 1.1, tE + 1.6, E.io2);
    const sh = ramp(t, tM - .1, tM + 1.2, E.io2);
    // duvardaki gölge: önce kadraj dışındaki birinin gölgesi uzanır, sonra sahibine bağlanır
    { const s = 6.2, gx = lerp(lerp(2300, 1900, sh), x + 120, go), ground = groundOf(() => K_DADO + 60);
      const lx = layer('sh'); lx.setTransform(ctx.getTransform()); walkScene(lx, null, gx, s * 1.05, t, -1, { ground, noCam: true, sty: SEN.STY_FR, lk: LK_CRIT, stand: Math.max(stand, 1 - go), dist: -x });
      lx.globalCompositeOperation = 'source-in'; lx.setTransform(1, 0, 0, 1, 0, 0); lx.fillStyle = '#3A0F0A'; lx.fillRect(0, 0, CW, CH);
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .28 * Math.max(sh, go); ctx.filter = `blur(${(3 * RS).toFixed(1)}px)`; ctx.drawImage(LY.sh, 0, 0); ctx.restore(); }
    senecaReading(ctx, 640, 6.4, 1, t, { open: ramp(t, tK - .2, tK + .9, E.io2) * .55 + .45, look: .15 * ramp(t, tE + .6, tE + 1.4, E.io2) });
    if (go > 0) critic(ctx, x, 6.2, -1, t, { stand });
  });

  // ───────────── P031 · yakın · D06 · her soruda bir nesne ─────────────
  // Duvarda üç küçük natürmort panosu (Pompei "xenia"sı) sırayla boyanır; altta kucaktaki açık rulo; sağ kenarda eleştirmenin yüzsüz omuz-baş silueti.
  //   D06@yaşadığından: limon ağacı masa (servet eşyası) · D06@şarabın: eski amfora · D06@küpeleri: bir çift küpe (bir kadına takılı değil, tabakta)
  //   D06@değerinde: küpeler parlar (ara) · her 'neden'de siluet başını hafif öne eğer (konuşur; ara)
  const P31 = [{ x: 230, w: 400 }, { x: 760, w: 400 }, { x: 1290, w: 400 }];
  function panelFrame(ctx, x, y, w, h, a, seed) {
    // krem çerçeveli küçük pano; açılışı merkezden genişleyen elips maske (sıva boyanır gibi)
    SEN.brushRect(ctx, x - 14, y - 14, w + 28, h + 28, F.cream, seed, { strokes: false });
    ctx.save(); ctx.beginPath(); ctx.ellipse(x + w / 2, y + h / 2, w * .75 * a + 1, h * .75 * a + 1, 0, 0, TAU); ctx.clip();
    SEN.brushRect(ctx, x, y, w, h, F.ochreL, seed + 1, { dens: .5 });
    return () => ctx.restore();
  }
  function amphora(ctx, x, y, k) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    ctx.fillStyle = '#9A5A38'; ctx.beginPath(); ctx.moveTo(-16, -150); ctx.lineTo(16, -150); ctx.lineTo(18, -112); ctx.bezierCurveTo(70, -96, 62, 20, 8, 90); ctx.lineTo(0, 118); ctx.lineTo(-8, 90); ctx.bezierCurveTo(-62, 20, -70, -96, -18, -112); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#7A4428'; ctx.lineWidth = 9; ctx.lineCap = 'round'; for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 14, -138); ctx.quadraticCurveTo(sg * 46, -136, sg * 40, -100); ctx.stroke(); }
    ctx.fillStyle = 'rgba(230,220,200,.35)'; ctx.beginPath(); ctx.ellipse(-24, -40, 8, 40, .1, 0, TAU); ctx.fill(); // toz/eskilik: soluk bant
    ctx.fillStyle = '#D8CDB0'; ctx.fillRect(-14, -160, 28, 12); // mühür tıpası (yazısız)
    ctx.strokeStyle = '#5A3E26'; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(0, 96, 34, 9, 0, 0, TAU); ctx.stroke(); // ayaklık halkası (amfora havada durmasın)
    ctx.beginPath(); ctx.moveTo(-30, 98); ctx.lineTo(-40, 150); ctx.moveTo(30, 98); ctx.lineTo(40, 150); ctx.stroke();
    ctx.restore();
  }
  function citrusTable(ctx, x, y, k) {
    const R = 120 * k, ry = 40 * k, th = 22 * k;
    ctx.fillStyle = F.ivory; for (const [lx, sg] of [[x - R * .6, -1], [x + R * .6, 1], [x + 8 * k, .6]]) { ctx.beginPath(); ctx.moveTo(lx - 8 * k, y + th); ctx.bezierCurveTo(lx + sg * 24 * k, y + 50 * k, lx, y + 80 * k, lx + sg * 4 * k, y + 96 * k); ctx.lineTo(lx + sg * 22 * k, y + 104 * k); ctx.lineTo(lx - sg * 6 * k, y + 104 * k); ctx.bezierCurveTo(lx + sg * 6 * k, y + 70 * k, lx + sg * 12 * k, y + 40 * k, lx + 8 * k, y + th); ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(40,24,14,.5)'; ctx.lineWidth = 2; ctx.stroke(); }
    ctx.fillStyle = F.amberD; ctx.beginPath(); ctx.ellipse(x, y + th, R, ry, 0, 0, PI); ctx.lineTo(x - R, y); ctx.ellipse(x, y, R, ry, 0, PI, 0, true); ctx.fill();
    ctx.fillStyle = F.amber; ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.clip(); ctx.strokeStyle = 'rgba(110,50,10,.45)'; ctx.lineWidth = 2.4;
    for (let i = 0; i < 5; i++) { const yy = y - ry + (i + .5) * ry * 2 / 5; ctx.beginPath(); ctx.moveTo(x - R, yy); ctx.bezierCurveTo(x - R * .4, yy - 8 + i * 3, x + R * .2, yy + 10, x + R, yy - 5); ctx.stroke(); }
    ctx.restore();
  }
  function earrings(ctx, x, y, k, gl) {
    // küçük gümüş tabak (yanda, yassı ama içi görünür) üstünde bir çift küpe: kanca + iki inci sarkıt (Roma 'crotalia'); altın vurgu rengi kullanılmaz
    ctx.fillStyle = '#9C968A'; ctx.beginPath(); ctx.ellipse(x, y + 40 * k, 130 * k, 30 * k, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#C8C2B4'; ctx.beginPath(); ctx.ellipse(x, y + 36 * k, 112 * k, 22 * k, 0, 0, TAU); ctx.fill();
    for (const dx of [-48, 48]) {
      const ex = x + dx * k, ey = y - 40 * k;
      ctx.strokeStyle = '#B08A4A'; ctx.lineWidth = 4 * k; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(ex, ey, 14 * k, PI * .9, PI * 2.3); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(ex - 22 * k, ey + 14 * k); ctx.lineTo(ex + 22 * k, ey + 14 * k); ctx.stroke();
      for (const px of [-18, 0, 18]) { ctx.strokeStyle = '#8A6A3A'; ctx.lineWidth = 2 * k; ctx.beginPath(); ctx.moveTo(ex + px * k, ey + 14 * k); ctx.lineTo(ex + px * k, ey + 42 * k + Math.abs(px) * -.3 * k); ctx.stroke();
        ctx.fillStyle = '#F2ECDC'; ctx.beginPath(); ctx.ellipse(ex + px * k, ey + 50 * k + Math.abs(px) * -.3 * k, 8 * k, 10 * k, 0, 0, TAU); ctx.fill();
        ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.beginPath(); ctx.ellipse(ex + px * k - 3 * k, ey + 46 * k, 2.4 * k, 3 * k, 0, 0, TAU); ctx.fill();
        if (gl > 0) { const g = gl * (.5 + .5 * Math.sin(px * .3 + gl * 6)); ctx.strokeStyle = `rgba(255,255,245,${(.85 * g).toFixed(3)})`; ctx.lineWidth = 1.5 * k; const cx = ex + px * k - 3 * k, cy = ey + 46 * k, L = 9 * k * g; ctx.beginPath(); ctx.moveTo(cx - L, cy); ctx.lineTo(cx + L, cy); ctx.stroke(); } } // parıltı: kısa yatay ışık çizgisi (dört kollu yıldız/haç değil)
    }
  }
  plan('P031', (ctx, st) => {
    const t = st.t, tY = Wd('D06', 'yaşadığından'), tS = PE('P031', 0), tKu = PE('P031', 1), tD = Wd('D06', 'değerinde');
    const nods = [Wd('D06', 'neden'), Wd('D06', 'neden', 1), Wd('D06', 'neden', 2)];
    baseT(ctx); camAt(ctx, lerp(940, 980, E.sine(st.p)), lerp(530, 520, E.sine(st.p)), lerp(1.0, 1.05, E.sine(st.p)));
    SEN.frescoWall(ctx, 'S2K3', { dado: 980, base: 1100, top: 80, phase: -120, mod: [['red', 2800]] }); // düz kırmızı pano: natürmortlar tek odak
    const Y0 = 210, PH = 380;
    const objs = [[tY, (c, x) => citrusTable(c, x + 200, Y0 + 170, 1.15)], [tS, (c, x) => amphora(c, x + 200, Y0 + 190, .95)], [tKu, (c, x) => earrings(c, x + 200, Y0 + 190, 1.4, ramp(t, tD - .2, tD + .4, E.out2) * (1 - ramp(t, tD + .6, tD + 1.4, E.io2)))]];
    objs.forEach(([ta, draw], i) => { const a = ramp(t, ta - .15, ta + .7, E.out2); if (a <= 0) return; const P = P31[i], done = panelFrame(ctx, P.x, Y0, P.w, PH, a, 700 + i * 3);
      ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, P.x + P.w * .3, Y0 + 60, 360, 'rgba(255,240,210,.5)'); ctx.restore(); draw(ctx, P.x); done(); });
    // kucakta açık rulo (önde, büyük), altında toga kıvrımları
    SEN.brushRect(ctx, -200, 760, 2400, 500, '#4E3426', 721, { dens: .5 });
    ctx.strokeStyle = 'rgba(210,168,110,.35)'; ctx.lineWidth = 3; for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.moveTo(-100 + i * 300, 1100); ctx.quadraticCurveTo(i * 300 + 60, 900, i * 300 + 260, 760); ctx.stroke(); }
    const R = scroll(ctx, 820, 840 + Math.sin(t * .9) * 3, 1060, -.03, 31);
    // ruloyu tutan iki el (ön kollar alttan girer; dirsek kadraj dışında)
    holdHand(ctx, [R[0][0] + 6, R[0][1] + 10], Math.atan2(1, -.32), 8.5); holdHand(ctx, [R[1][0] - 6, R[1][1] + 10], Math.atan2(1, .36), 8.5);
    // eleştirmen: sağ kenarda omuz-baş (yüzsüz), her 'neden'de başını öne eğer
    const nod = nods.reduce((a, tn) => a + Math.sin(PI * clamp((t - tn + .05) / .7)) * .12, 0);
    silhouette(ctx, c => figure(c, { x: 1890, y: 900, s: 9.5, dir: -1, sty: SEN.STY_FR, lk: LK_CRIT, still: true, p: { torso: .1, neck: .12 + nod, head: .05 + nod * .5, shN: .1, elN: .3, shF: .05, elF: .2, handN: 'flat', handF: 'flat', hipN: 0, hipF: 0 } }));
  });

  // ───────────── P032 · ters açı · D07 · Seneca eleştirmene döner ─────────────
  // P030'un tersi: önde (sol, kadrajdan taşan) eleştirmenin yüzsüz sırtı; Seneca sağda, sola dönük, rulo kucağında.
  //   D07@bilge: başını rulodan kaldırır · D07@erdemden: ruloyu kucağına indirir (ara) · D07@kendimden: eli kendi göğsünün önüne (ara)
  plan('P032', (ctx, st) => {
    const t = st.t, tB = PE('P032', 0), tE = Wd('D07', 'erdemden'), tK = Wd('D07', 'kendimden');
    baseT(ctx); camAt(ctx, lerp(1080, 1050, E.sine(st.p)), lerp(560, 555, E.sine(st.p)), lerp(1.12, 1.17, E.sine(st.p)));
    room(ctx, 'S2K');
    senecaReading(ctx, 1290, 6.6, -1, t, { open: 1 - .4 * ramp(t, tE - .1, tE + .8, E.io2), look: ramp(t, tB - .15, tB + .6, E.outBack), lift: -ramp(t, tE - .1, tE + .8, E.io2), chest: ramp(t, tK - .15, tK + .5, E.io2) * (1 - ramp(t, tK + 1.6, tK + 2.2, E.io2)) });
    critic(ctx, 330, 9.4, 1, t, { stand: 1, neck: .04, head: .02 });
  }, { over: (ctx, st) => kunye(ctx, 'Seneca, De Vita Beata XVII–XVIII', st.lt, st.d) });
})();
