// TACITUS seti, SAHİP-3: P066, P067, P068. Bu dosyayı yalnız bu sahip değiştirir.
// Tacitus'un yazısı okunmaz (kısa çizgi satırları). Duvardaki panolar filmin görüntüleri; biri boş (kayıp metin).
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3_ortak[k] });
  const F = SEN.FR, STY = SEN.STY_FR;
  const LK_TAC = { ...SEN.LK_DO2, robeCol: '#36404A', himCol: '#2E3640' };
  const T_FL = 800;
  const room = (ctx, key) => { SEN.frescoWall(ctx, key, { dado: 700, base: T_FL, top: 110, phase: 90, mod: [['red', 380], ['ochre', 380], ['vista', 140]] }); O.floor(ctx, T_FL, 14);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1100, 560, 900, 'rgba(255,214,150,.45)'); ctx.restore(); };
  // masa ve rulo: open 0..1 (açık kısmın oranı; 1 açık, 0 sarılı)
  const desk = (ctx, t, open, lines) => {
    ctx.fillStyle = '#4A3426'; ctx.fillRect(1000, 640, 22, 160); ctx.fillRect(1400, 640, 22, 160); SEN.brushRect(ctx, 960, 620, 500, 26, '#5A4030', 661, { strokes: false });
    const xR = 1330, xL = lerp(xR - 10, 1040, open);
    ctx.fillStyle = '#D9C8A0'; ctx.beginPath(); ctx.moveTo(xL, 612); ctx.lineTo(xR, 612); ctx.lineTo(xR + 20, 600); ctx.lineTo(xL + 20, 600); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(50,34,20,.7)'; ctx.lineWidth = 1.6; const r = rng(66);
    for (let i = 0; i < 3; i++) { ctx.beginPath(); for (let x = xL + 10; x < Math.min(xL + 10 + 260 * lines, xR - 10); x += 10 + r() * 8) { ctx.moveTo(x + i * 6, 603 + i * 3); ctx.lineTo(x + i * 6 + 5 + r() * 6, 603 + i * 3); } ctx.stroke(); }
    for (const xx of [xL, xR]) { ctx.fillStyle = '#B89A6A'; ctx.beginPath(); ctx.ellipse(xx, 606, 12, 9, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#4A3420'; ctx.lineWidth = 2; ctx.stroke(); }
    O.lamp(ctx, 1400, 618, 1.1, t, 1);
    // rulo kutusu (capsa) masanın yanında: silindir, içinde dik rulolar
    ctx.fillStyle = '#6E4E34'; ctx.fillRect(1500, 680, 110, 120); ctx.fillStyle = '#8A6A48'; ctx.beginPath(); ctx.ellipse(1555, 680, 55, 14, 0, 0, TAU); ctx.fill();
    for (let k = 0; k < 4; k++) { ctx.fillStyle = '#D9C8A0'; ctx.fillRect(1515 + k * 22, 640 - (k % 2) * 10, 14, 44); }
  };
  const tacitus = (ctx, x, s, t, o) => {
    const f = { x, y: T_FL - 22 * s, s, dir: 1, sty: STY, lk: LK_TAC, seed: 663, idle: .4, extra: SEN.drape(LK_TAC.himCol), p: O.flat({ torso: .2 - .1 * o.up, neck: .25 - .3 * o.up, head: .15 - .1 * o.up, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }), ik: { fN: [x + 20 * s, T_FL - 3, 0], fF: [x + 16 * s, T_FL - 3, 0] } };
    SEN.brushRect(ctx, x - 9 * s, T_FL - 20 * s, 17 * s, 3 * s, '#4A3426', 664, { strokes: false }); ctx.fillStyle = '#3A281C'; ctx.fillRect(x - 7 * s, T_FL - 17 * s, 2.4 * s, 17 * s); ctx.fillRect(x + 5 * s, T_FL - 17 * s, 2.4 * s, 17 * s);
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder);
    f.ik.hN = o.pen; f.ik.hF = [sh[0] + 40, sh[1] + 70];
    figure(ctx, f);
    const h = o.pen; ctx.strokeStyle = '#3E3A36'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(h[0] - 4, h[1] - 2); ctx.lineTo(h[0] + 14, h[1] - 22); ctx.stroke();
  };

  // P066 · orta · H01 · Elli yıl sonra Tacitus masasında yazar; rulolar. Künye: Tacitus, Annales XV.63
  //   Ara (eylemsiz 6 sn): 'Tacitus'ta kalem satır boyunca yazar; 'son'da durur, başını kaldırır.
  //   H01@aktarmıyor: kalemini kaldırır, yazmaz. H01@okuyabiliyor: rulo kapanır (sarılır).
  plan('P066', (ctx, st) => {
    const t = st.t, tA = PE('P066', 0), tO = PE('P066', 1), tT = Wd('H01', 'tacitus'), tS = Wd('H01', 'son');
    baseT(ctx); camAt(ctx, lerp(1080, 1110, E.sine(st.p)), lerp(560, 555, E.sine(st.p)), lerp(1.3, 1.36, E.sine(st.p)));
    room(ctx, 'S3T');
    const wr = ramp(t, tT - .2, tS, E.lin), stop = ramp(t, tS - .1, tS + .6, E.io2), lift = ramp(t, tA - .1, tA + .6, E.io2), open = 1 - ramp(t, tO - .1, tO + 1.0, E.io2);
    const px = lerp(1070, 1200, wr) + Math.sin(t * 15) * 4 * (1 - stop) - 90 * lift, py = 604 + Math.cos(t * 11) * 2 * (1 - stop) - 30 * lift; // kalkan el gövdeye yaklaşır (dirsek bükük; öne uzanan düz kol yok)
    desk(ctx, t, open, .3 + .7 * wr);
    tacitus(ctx, 930, 6.2, t, { up: stop, pen: [px, py] });
  }, { over: (ctx, st) => kunye(ctx, 'Tacitus, Annales XV.63', st.lt, st.d) });

  // ── panolar duvarı (P067 geniş, P068 yakın): 1 kandil, 2 zorba için yazan el, 3 buhar, 4 BOŞ (kayıp metin), 5 sedir ──
  const PAN = [[110, 'lamba'], [470, 'el'], [830, 'buhar'], [1190, 'bos'], [1550, 'sedir']], PY = 260, PW = 320, PH = 180;
  const panels = (ctx, t, u, fall) => {
    for (const [x, k] of PAN) {
      if (k === 'el') { O.pairLeft(ctx, x, PY, PW, PH, t, u, { times: [[1e6, 1e6 + 1]], t0: 1e6 }); continue; }
      if (k === 'buhar') { O.pairRight(ctx, x, PY, PW, PH, t, .4); continue; }
      O.panel(ctx, x, PY, PW, PH, c => {
        if (k === 'bos') {
          SEN.brushRect(c, x - 10, PY - 10, PW + 20, PH + 20, F.cream, 671, { dens: .3 });
          // 'yok'ta sıva dökülür: kopan parçaların yerinde kaba alt sıva görünür
          const r = rng(67);
          for (let i = 0; i < 26; i++) { const fx = x + 20 + r() * (PW - 40), fy = PY + 20 + r() * (PH - 40), w = 14 + r() * 26, h = 10 + r() * 20, d = r() * .5, q = clamp((fall - d) * 2.4);
            if (q <= 0) continue; c.fillStyle = '#9E9482'; c.fillRect(fx, fy, w, h); }
          return;
        }
        SEN.brushRect(c, x - 10, PY - 10, PW + 20, PH + 20, '#CDBE9C', 672 + x, { dens: .4 });
        if (k === 'lamba') { c.fillStyle = '#7A5A40'; c.fillRect(x + 100, PY + 120, 120, 12); O.lamp(c, x + 150, PY + 120, 1.2, t, 1); }
        if (k === 'sedir') { c.save(); c.translate(x + 30, PY + 60); c.scale(.32, .32); SEN.couch(c, 0, 760, 280, { dx: 80, dy: -50, leg: 100, pillow: 700 }); c.restore(); }
      });
    }
    // düşen sıva parçaları (P067)
    if (fall > 0 && fall < 1.6) { const r = rng(67), x = 1190;
      for (let i = 0; i < 26; i++) { const fx = x + 20 + r() * (PW - 40), fy = PY + 20 + r() * (PH - 40), w = 14 + r() * 26, h = 10 + r() * 20, d = r() * .5, q = (fall - d) * 2.4;
        if (q <= 0) continue; const yy = fy + 260 * q * q, rot = q * (r() - .5) * 4; if (yy > T_FL + 40) continue;
        ctx.save(); ctx.translate(fx + w / 2, yy); ctx.rotate(rot); ctx.fillStyle = F.cream; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.strokeStyle = 'rgba(90,70,50,.6)'; ctx.lineWidth = 1.4; ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.restore(); } }
  };
  const wall2 = ctx => { SEN.frescoWall(ctx, 'S3T2', { dado: 700, base: T_FL, top: 110, phase: 0, mod: [['red', 360], ['ochre', 360]] }); O.floor(ctx, T_FL, 15);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 960, 400, 1000, 'rgba(255,214,150,.4)'); ctx.restore(); };

  // P067 · geniş · H02 · Duvardaki panolar; biri boş kalır (kayıp metin)
  //   H02@yok: boş panonun sıvası dökülür (parçalar düşer, altta kaba sıva). Kamera ilk saniyeden yavaş kayar.
  plan('P067', (ctx, st) => {
    const t = st.t, tY = PE('P067', 0);
    baseT(ctx); camAt(ctx, lerp(940, 1000, E.sine(st.p)), lerp(480, 470, E.sine(st.p)), lerp(1.0, 1.04, E.sine(st.p)));
    wall2(ctx); panels(ctx, t, st.p, ramp(t, tY - .1, tY + 1.6, E.lin) * 1.6);
  });
  // P068 · yakın · H03 · İki pano yan yana yaklaşır (zorba için yazan el · buhar)
  //   H03@görüntü: kamera iki panonun arasında durur.
  plan('P068', (ctx, st) => {
    const t = st.t, tG = PE('P068', 0), k = ramp(t, st.at, tG + .3, E.out3);
    baseT(ctx); camAt(ctx, lerp(560, 810, k), lerp(330, 350, k), lerp(1.8, 2.45, k));
    wall2(ctx); panels(ctx, t, .5, 1.6);
  });
})();
