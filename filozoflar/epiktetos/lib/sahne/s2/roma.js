// ROMA seti, SAHİP-2: P029, P030, P031, P035, P039, P040. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yardımcılar window.S2E'de (ders.js) ve burada (fresk manzarası, çiftlik evi, at, fresk koridoru).
// Roma'nın dışı gece de olsa fresk dilinde ve AÇIK tonda: Pompei manzara freskinin soluk gri-mavi göğü, yeşil toprak tepeler, krem yapılar; figürler koyu siluet (STY_FR).
// Ölümler yöntemsiz: kapı kapanır, ışık söner (hançer, boğaz, kan yok).
'use strict';
(() => {
  const S2E = window.S2E = window.S2E || {};
  const W_ = (id, w, n = 0) => Wd(id, w, n);
  const POSTF = S2E.POSTF = { tex: .22, vig: .4, grain: .05 };
  const NIGHT = { skyT: '#AEB9B8', skyB: '#DCD3BC', hillF: '#A7AE93', hillN: '#8E9A78', road: '#D6C29A', wall: '#E6DAC0', wallD: '#CDBB98', roof: '#9A4030' };
  // gece göğü (açık): üstte gri-mavi, ufukta krem; fırça izli. moon: [x, y, r] (başın arkasına konmaz), moonA görünürlük
  S2E.frSky = (ctx, t, o = {}) => {
    const g = ctx.createLinearGradient(0, -300, 0, o.hz ?? 760); g.addColorStop(0, NIGHT.skyT); g.addColorStop(1, NIGHT.skyB);
    ctx.fillStyle = g; ctx.fillRect(-1500, -1500, 5000, 4000);
    const r = rng(o.seed || 5); ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < 60; i++) { const x = -400 + r() * 2800, y = -200 + r() * 900, L = 80 + r() * 220; ctx.strokeStyle = r() < .5 ? 'rgba(255,250,240,.10)' : 'rgba(80,96,100,.08)'; ctx.lineWidth = 8 + r() * 18; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + L / 2, y + (r() - .5) * 14, x + L, y + (r() - .5) * 10); ctx.stroke(); }
    ctx.restore();
    if (o.moon) { const [mx, my, mr] = o.moon, a = o.moonA ?? 1; ctx.save(); ctx.globalAlpha = a; glow(ctx, mx, my, mr * 4, 'rgba(255,250,232,.35)'); ctx.fillStyle = '#F4EEDC'; ctx.beginPath(); ctx.arc(mx, my, mr, 0, TAU); ctx.fill(); ctx.restore(); }
  };
  // tepe: üst kenar spline noktaları, alt düz; fırça izi
  S2E.frHill = (ctx, pts, col, seed = 3, y1 = 1400) => {
    ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(pts[0][0], y1); for (const p of pts) ctx.lineTo(p[0], p[1]); ctx.lineTo(pts[pts.length - 1][0], y1); ctx.closePath(); ctx.fill();
    const r = rng(seed); ctx.save(); ctx.clip(); ctx.lineCap = 'round';
    for (let i = 0; i < 40; i++) { const x = pts[0][0] + r() * (pts[pts.length - 1][0] - pts[0][0]), y = Math.min(...pts.map(p => p[1])) + r() * 500, L = 60 + r() * 160; ctx.strokeStyle = r() < .5 ? 'rgba(255,248,230,.10)' : 'rgba(40,50,30,.10)'; ctx.lineWidth = 6 + r() * 14; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + L, y + (r() - .5) * 20); ctx.stroke(); }
    ctx.restore();
  };
  // fresk ağacı (selvi / çam): koyu yeşil toprak, fırça lekesi
  S2E.frTree = (ctx, x, gy, h, t, seed = 1, kind = 'cypress') => {
    const sw = Math.sin(t * .8 + seed) * 2;
    ctx.fillStyle = FR.greenD; ctx.strokeStyle = 'rgba(30,25,21,.35)'; ctx.lineWidth = 2;
    if (kind === 'cypress') { ctx.beginPath(); ctx.moveTo(x - h * .09, gy); ctx.quadraticCurveTo(x - h * .14, gy - h * .5, x + sw, gy - h); ctx.quadraticCurveTo(x + h * .14, gy - h * .5, x + h * .09, gy); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    else { ctx.fillRect(x - 4, gy - h * .5, 8, h * .5); ctx.beginPath(); ctx.ellipse(x + sw, gy - h * .62, h * .34, h * .16, 0, 0, TAU); ctx.fill(); ctx.stroke(); }
  };
  // çiftlik evi (villa rustica), sağdan görünüş: krem duvar, kiremit çatı, kapı (door 0 kapalı .. 1 açık), içeride kandil ışığı (lit 0..1)
  S2E.villa = (ctx, x, gy, s, t, o = {}) => {
    const w = 420 * s, h = 230 * s, lit = o.lit ?? 1, door = o.door ?? 1;
    ctx.save();
    brushRect(ctx, x - w / 2, gy - h, w, h, NIGHT.wall, 51, { dens: .5 });
    brushRect(ctx, x - w / 2 - 20 * s, gy - h - 16 * s, w + 40 * s, 22 * s, NIGHT.wallD, 52, { strokes: false });
    ctx.fillStyle = NIGHT.roof; ctx.beginPath(); ctx.moveTo(x - w / 2 - 34 * s, gy - h - 10 * s); ctx.lineTo(x - w * .1, gy - h - 110 * s); ctx.lineTo(x + w * .1, gy - h - 110 * s); ctx.lineTo(x + w / 2 + 34 * s, gy - h - 10 * s); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(30,25,21,.4)'; ctx.lineWidth = 2 * s; for (let k = 1; k < 9; k++) { const u = k / 9; ctx.beginPath(); ctx.moveTo(lerp(x - w / 2 - 34 * s, x + w / 2 + 34 * s, u), gy - h - 10 * s); ctx.lineTo(lerp(x - w * .1, x + w * .1, u), gy - h - 110 * s); ctx.stroke(); }
    // pencere (yüksek, dikmesiz): içerideki ışık
    const wx = x + w * .22, wy = gy - h * .72, ww = 52 * s, wh = 40 * s;
    ctx.fillStyle = mixCol('#5E5853', '#F0B45E', lit); ctx.fillRect(wx, wy, ww, wh); ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 3 * s; ctx.strokeRect(wx, wy, ww, wh);
    // kapı: kemersiz, iki kanatlı değil tek kanat; aralığın içi kandil ışığı
    const dx = x - w * .18, dw = 92 * s, dh = 150 * s;
    ctx.fillStyle = mixCol('#5E5853', '#F2B866', lit); ctx.fillRect(dx, gy - dh, dw, dh);
    if (lit > 0) { ctx.save(); ctx.globalAlpha = lit; glow(ctx, dx + dw / 2, gy - dh * .45, 260 * s, 'rgba(255,190,110,.30)'); ctx.restore(); }
    if (o.inDoor) { ctx.save(); ctx.beginPath(); ctx.rect(dx, gy - dh, dw, dh); ctx.clip(); o.inDoor(ctx, dx, gy - dh, dw, dh); ctx.restore(); }
    const lw = dw * (1 - .88 * clamp(door));
    ctx.fillStyle = '#6A4A32'; ctx.fillRect(dx, gy - dh, lw, dh); ctx.strokeStyle = 'rgba(30,25,21,.6)'; ctx.lineWidth = 2 * s;
    for (let k = 1; k < 4; k++) { const xx = dx + lw * k / 4; ctx.beginPath(); ctx.moveTo(xx, gy - dh + 4); ctx.lineTo(xx, gy - 4); ctx.stroke(); }
    ctx.strokeStyle = FR.blackL; ctx.lineWidth = 3 * s; ctx.strokeRect(dx, gy - dh, dw, dh);
    ctx.restore();
    return { door: [dx, gy - dh, dw, dh], win: [wx, wy, ww, wh] };
  };
  // at (fresk siluet), sağa/sola yürür: x gövde ortası, gy zemin, s ölçek; d yol (x*dir): toynaklar walk.js adım çözücüsüyle (yerde sabit)
  S2E.horse = (ctx, x, gy, s, t, dir = 1, o = {}) => {
    const col = o.col || '#2B1E18', d = o.dist ?? x * dir, S = 46 * s, go = o.go ?? 1;
    const legs = [[30, 0, 1], [-34, .5, -1], [26, .25, 1], [-38, .75, -1]]; // [kalça x, faz, ön(1)/arka(-1)] ilk ikisi uzak, son ikisi yakın
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const bob = Math.sin((d / S) * TAU * 2) * 1.2 * s * go;
    const W2 = q => [x + q[0] * s * dir, gy + q[1] * s + bob];
    const leg = ([hx, ph, fr], far) => {
      const g = gait(d, S, 5 * s * go, ph), hoof = [x + (hx * s) * dir + (g.x - d) * dir * go, gy - g.lift];
      const hip = W2([hx, -40]), r = ik2(hip, hoof, 19 * s, 21 * s, fr * dir);
      ctx.strokeStyle = far ? mixCol(col, '#6B6058', .25) : col;
      ctx.lineWidth = 7 * s; ctx.beginPath(); ctx.moveTo(...hip); ctx.lineTo(...r.j); ctx.stroke();
      ctx.lineWidth = 4 * s; ctx.beginPath(); ctx.moveTo(...r.j); ctx.lineTo(...r.e); ctx.stroke();
      ctx.lineWidth = 5.5 * s; ctx.beginPath(); ctx.moveTo(r.e[0], r.e[1] - 2 * s); ctx.lineTo(r.e[0] + 3 * s * dir, r.e[1]); ctx.stroke();
    };
    leg(legs[0], true); leg(legs[1], true);
    ctx.fillStyle = col; ctx.beginPath(); spline(ctx, [[-44, -66], [-10, -70], [24, -68], [40, -64], [48, -50], [44, -38], [20, -33], [-20, -33], [-42, -38], [-50, -52]].map(W2), true, .8); ctx.fill();
    const nod = Math.sin((d / S) * TAU * 2 + .6) * 2 * go;
    ctx.beginPath(); poly(ctx, [[34, -62], [44, -84], [54, -98 + nod], [64, -101 + nod], [78, -88 + nod], [76, -82 + nod], [62, -84 + nod], [54, -68], [46, -48]].map(W2)); ctx.fill();
    ctx.beginPath(); poly(ctx, [[57, -100 + nod], [59, -108 + nod], [62, -100 + nod]].map(W2)); ctx.fill(); // kulak
    ctx.strokeStyle = col; ctx.lineWidth = 5 * s; ctx.beginPath(); const sw = Math.sin(t * 2.1) * 3; spline(ctx, [[-48, -60], [-58, -50 + sw], [-60, -30 + sw]].map(W2), false); ctx.stroke(); // kuyruk
    ctx.strokeStyle = FR.cut || '#D2A86E'; ctx.lineWidth = 1.2 * s; ctx.beginPath(); spline(ctx, [[36, -66], [44, -82], [54, -96 + nod]].map(W2), false); ctx.stroke(); // yele kazıması
    ctx.fillStyle = '#D2A86E'; const ey = W2([66, -94 + nod]); ctx.beginPath(); ctx.arc(ey[0], ey[1], 1.4 * s, 0, TAU); ctx.fill();
    leg(legs[2], false); leg(legs[3], false);
    ctx.restore();
    return { head: W2([72, -88 + nod]) };
  };
  // fresk yürüyen figür (koyu siluet); o.ring: bilekte altın halka (Epaphroditos)
  const LK_R = i => ({ ...LK_EPA, robeCol: ['#33302A', '#3A2E26', '#2E2A26', '#3C3430'][i % 4], himCol: ['#4A3A2C', '#5A4434', '#463C30', '#4E3A2A'][i % 4], beard: i === 1 ? 'short' : null, hairPts: i === 2 ? HAIR_MOD : HAIR_RF_N });
  S2E.LK_R = LK_R;
  S2E.frWalk = (ctx, x, s, t, dir, o = {}) => {
    let JM = null;
    walkScene(ctx, null, x, s, t, dir, { noCam: true, ground: o.ground || groundOf(() => o.gy), sty: STY_FR, lk: o.lk || LK_EPA, stand: o.stand || 0, lean: o.lean ?? .06, stride: o.stride,
      p: { mouthFlat: true, handN: o.handN || 'open', ...(o.p || {}) }, ik: o.ik, extra: o.extra, alpha: o.alpha, margin: 30, onJoints: (J, M) => { JM = { J, M }; } });
    if (o.ring && JM) { const el = jointPt(ctx, JM.M, JM.J.AN.elb), wr = jointPt(ctx, JM.M, JM.J.AN.wr); ctx.save(); ctx.globalAlpha = o.ringA ?? 1; bracelet(ctx, el, wr, s * .95); ctx.restore();
      if (o.glint) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, lerp(el[0], wr[0], .62), lerp(el[1], wr[1], .62), 9 * s * o.glint, `rgba(255,214,120,${(.5 * o.glint).toFixed(3)})`); ctx.restore(); } }
    return JM;
  };
  S2E.ringOn = (ctx, f, k, o = {}) => { const { J, M } = joints(ctx, f); const el = jointPt(ctx, M, J.AN.elb), wr = jointPt(ctx, M, J.AN.wr); bracelet(ctx, el, wr, k);
    if (o.glint) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, lerp(el[0], wr[0], .62), lerp(el[1], wr[1], .62), 14 * k * o.glint, `rgba(255,214,120,${(.5 * o.glint).toFixed(3)})`); ctx.restore(); } return { el, wr }; };
  // fresk koridoru (saray): duvar + mozaik + önde sütunlar; door: [x, genişlik] arka duvarda kapı aralığı (open 0..1), lampOn 0..1
  const FLR = S2E.FLR = 965;
  S2E.corridor = (ctx, t, o = {}) => {
    ctx.fillStyle = FR.floor; ctx.fillRect(-1000, -1000, 4000, 3000);
    frescoWall(ctx, o.key || 'S2KOR', { dado: 800, base: 900, top: 150, phase: o.phase ?? -60, mod: [['red', 500], ['vista', 140], ['ochre', 330], ['vista', 140]] });
    mosaicFloor(ctx, 900, 1300, 21);
    if (o.door) { const [dx, dw] = o.door, top = 330, op = o.open ?? 1;
      ctx.fillStyle = FR.creamD; ctx.fillRect(dx - 24, top - 30, dw + 48, 900 - top + 30); ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 4; ctx.strokeRect(dx - 24, top - 30, dw + 48, 900 - top + 30);
      ctx.fillStyle = '#6E625A'; ctx.fillRect(dx, top, dw, 900 - top); // içerisi: koyu değil, gri-kahve gölge
      if (o.inDoor) { ctx.save(); ctx.beginPath(); ctx.rect(dx, top, dw, 900 - top); ctx.clip(); o.inDoor(ctx, dx, top, dw, 900 - top); ctx.restore(); }
      const lw = dw / 2 * (1 - clamp(op)); ctx.fillStyle = '#7A4A2E';
      for (const [x0, w] of [[dx, lw], [dx + dw - lw, lw]]) { if (w < 1) continue; ctx.fillRect(x0, top, w, 900 - top); ctx.strokeStyle = 'rgba(30,25,21,.55)'; ctx.lineWidth = 2; ctx.strokeRect(x0, top, w, 900 - top);
        ctx.fillStyle = 'rgba(227,174,60,.55)'; ctx.fillRect(x0 + w * .2, top + 120, w * .6, 6); ctx.fillRect(x0 + w * .2, 760, w * .6, 6); ctx.fillStyle = '#7A4A2E'; }
    }
    return FLR;
  };
  S2E.columns = (ctx, xs) => { for (const cx of xs) frColumn(ctx, cx, 120, FLR + 30, 70); };

  // ── P029 · geniş · D02 · Gece Roma'dan çıkan küçük grup (4–5 figür), atlarla; uzakta çiftlik evi ──
  // D02@çöküyor: sarayın pencereleri birer birer söner; D02@kaçıyor: grup yola çıkar (walk.js, ayak kaymaz; atın toynakları da adım çözücüyle); D02@Epaphroditos: gruptaki halkalı figürün bileği parlar
  plan('P029', (ctx, st) => {
    const t = st.t, tC = W_('D02', 'çöküyor'), tK = W_('D02', 'kaçıyor'), tE = W_('D02', 'epaphroditos'), tY = W_('D02', 'yanında');
    S2E.cam(ctx, st, [900, 560, 1.0], [1040, 570, 1.06]);
    S2E.frSky(ctx, t, { moon: [1560, 190, 34], seed: 29 });
    S2E.frHill(ctx, [[-400, 640], [200, 600], [700, 640], [1200, 610], [1700, 560], [2400, 620]], NIGHT.hillF, 7);
    // Roma: solda tepede saray ve yapılar; pencereler 'çöküyor'da birer birer söner
    S2E.frHill(ctx, [[-400, 560], [-100, 430], [300, 420], [560, 520], [760, 640], [900, 720], [1000, 1400]], '#B9B79E', 8);
    const r = rng(19);
    for (let i = 0; i < 9; i++) { const bx = -260 + i * 90 + r() * 20, bw = 70 + r() * 40, bh = 70 + r() * 90, by = 470 + Math.abs(i - 4) * 16; brushRect(ctx, bx, by - bh, bw, bh + 160, i % 2 ? NIGHT.wall : NIGHT.wallD, 60 + i, { strokes: false, jit: 1.2 });
      ctx.fillStyle = NIGHT.roof; ctx.fillRect(bx - 6, by - bh - 10, bw + 12, 12); }
    // saray: uzun kemerli cephe
    const px0 = -40, py0 = 300; brushRect(ctx, px0, py0, 420, 140, NIGHT.wall, 71, { dens: .4 }); ctx.fillStyle = NIGHT.roof; ctx.fillRect(px0 - 14, py0 - 14, 448, 16);
    for (let k = 0; k < 8; k++) { const ax = px0 + 30 + k * 50, off = tC + .12 * ((k * 5) % 8); const on = 1 - ramp(t, off, off + .25, E.lin);
      ctx.fillStyle = mixCol('#6E665E', '#F3B860', on); ctx.beginPath(); ctx.moveTo(ax, py0 + 120); ctx.lineTo(ax, py0 + 70); ctx.arc(ax + 12, py0 + 70, 12, PI, 0); ctx.lineTo(ax + 24, py0 + 120); ctx.closePath(); ctx.fill();
      if (on > .02) { ctx.save(); ctx.globalAlpha = on; glow(ctx, ax + 12, py0 + 96, 60, 'rgba(255,190,100,.22)'); ctx.restore(); } }
    // yol ve uzakta çiftlik evi
    ctx.fillStyle = NIGHT.road; ctx.beginPath(); ctx.moveTo(-400, 840); ctx.quadraticCurveTo(900, 800, 2400, 760); ctx.lineTo(2400, 880); ctx.quadraticCurveTo(900, 900, -400, 940); ctx.closePath(); ctx.fill();
    S2E.villa(ctx, 1980, 590, .45, t, { lit: 1, door: 0 });
    for (const [x, h, k] of [[1700, 150, 'cypress'], [1760, 120, 'cypress'], [1180, 130, 'pine'], [2240, 160, 'cypress'], [400, 140, 'cypress']]) S2E.frTree(ctx, x, x < 600 ? 640 : 610, h, t, x, k);
    S2E.frHill(ctx, [[-400, 1000], [400, 960], [1200, 990], [2400, 950]], NIGHT.hillN, 9);
    // grup: 'kaçıyor'da kent kapısından çıkar, sağa yürür; at yedekte
    const gy = x => 868 - (x + 400) / 2800 * 70, ground = groundOf(gy);
    const go = clamp((t - tK + .2) / 6.5), sp = 92;
    const base = 520 + (t > tK - .2 ? (t - tK + .2) * sp : 0);
    const people = [[0, 0, 2.6], [-130, 1, 2.5], [-270, 3, 2.7], [-640, 2, 2.6]];
    const ring = ramp(t, tE - .2, tE + .4, E.io2), glint = ring * (1 - ramp(t, tE + 1.4, tE + 2.4));
    for (const [dx, i, s] of people) { const x = base + dx; if (x < -200) continue;
      S2E.frWalk(ctx, x, s, t, 1, { ground, lk: LK_R(i), stand: t < tK - .2 ? 1 : 0, ring: i === 3, glint: i === 3 ? glint : 0, lean: .08 }); }
    // at: iki kişinin arasında, başından tutulur (dizgin ince çizgi)
    const hx = base - 440, hr = S2E.horse(ctx, hx, gy(hx) + 2, 2.3, t, 1, { go: t < tK - .2 ? 0 : 1 });
    ctx.strokeStyle = 'rgba(30,25,21,.7)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(...hr.head); ctx.quadraticCurveTo(hr.head[0] + 50, hr.head[1] + 40, base - 270 - 8, gy(base - 270) - 58); ctx.stroke();
  }, { post: POSTF, mb: 4 });

  // ── P030 · orta · D03 · Çiftlik evinin kapısı; içeride kandil; uzakta atlıların tozu ──
  // D03@atlıların: toz bulutu ufukta yaklaşır; D03@kıyıyor: kapı kapanır, pencere ve kapı ışığı söner (yöntem yok); D03@Epaphroditos: kapı aralanır, aralıkta halkalı el
  plan('P030', (ctx, st) => {
    const t = st.t, tA = W_('D03', 'atlıların'), tK = W_('D03', 'kıyıyor'), tE = W_('D03', 'epaphroditos'), tY = W_('D03', 'yardım');
    S2E.cam(ctx, st, [1000, 560, 1.0], [1030, 570, 1.07]);
    S2E.frSky(ctx, t, { moon: [300, 170, 30], seed: 31 });
    S2E.frHill(ctx, [[-400, 650], [300, 600], [900, 640], [1500, 620], [2400, 660]], NIGHT.hillF, 12);
    // toz: soldan sağa yaklaşan okra öbekler, içinde küçük koyu atlı lekeleri
    const dz = ramp(t, tA - .3, st.end, E.lin), dx = lerp(-260, 520, dz), dsc = lerp(.6, 1.25, dz);
    ctx.save(); const r = rng(41);
    for (let i = 0; i < 16; i++) { const px = dx + (r() - .5) * 360 * dsc + Math.sin(t * 1.3 + i) * 10, py = 620 - r() * 70 * dsc, pr = (26 + r() * 46) * dsc; ctx.fillStyle = `rgba(214,190,150,${(.55 * clamp(dz * 4)).toFixed(3)})`; ctx.beginPath(); ctx.arc(px, py, pr, 0, TAU); ctx.fill(); }
    for (let i = 0; i < 4; i++) { const hx = dx + 60 - i * 70 * dsc; S2E.horse(ctx, hx, 640, .55 * dsc, t, 1, { col: `rgba(43,30,24,${(.75 * clamp(dz * 3)).toFixed(3)})` }); }
    ctx.restore();
    S2E.frTree(ctx, 1560, 640, 260, t, 3); S2E.frTree(ctx, 1650, 640, 200, t, 4);
    // ev: kapı 'kıyıyor'da kapanır; ışık ondan sonra söner; 'Epaphroditos'ta kapı aralanır (ışıksız), aralıkta halkalı el
    const close = ramp(t, tK - .1, tK + .55, E.io2), dark = ramp(t, tK + .45, tK + 1.1, E.io2), ajar = ramp(t, tE - .3, tE + .5, E.io2);
    const door = lerp(1, .0, close) + .32 * ajar;
    const V = S2E.villa(ctx, 1000, 900, 1.45, t, { lit: (1 - dark) * (.85 + .1 * Math.sin(t * 7.3)), door });
    // halkalı el: kapının iç kenarını tutar (koyu siluet el + altın halka)
    if (ajar > 0) {
      const [dxx, dyy, dw, dh] = V.door, ex = dxx + dw * (1 - .88 * door) + 6, ey = dyy + dh * .5;
      ctx.save(); ctx.globalAlpha = ajar; ctx.fillStyle = STY_FR.fill; ctx.strokeStyle = 'rgba(30,25,21,.8)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(ex + 40, ey - 18); ctx.quadraticCurveTo(ex + 10, ey - 26, ex - 2, ey - 14); ctx.lineTo(ex - 6, ey + 18); ctx.quadraticCurveTo(ex + 6, ey + 26, ex + 40, ey + 20); ctx.closePath(); ctx.fill();
      for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.ellipse(ex - 6, ey - 10 + k * 8, 7, 3.4, 0, 0, TAU); ctx.fill(); }
      bracelet(ctx, [ex + 90, ey + 2], [ex + 10, ey], 7); ctx.restore();
    }
  }, { post: POSTF });

  // ── P031 · yakın · D04 · Epaphroditos'un siluet profili, ay ışığı. D04@bedelini: bulut ayı örter, yüz karanlığa döner (baş eğilir) ──
  // ay sağ üstte, yüzün önünde (başın arkasında değil: hale okunmasın)
  plan('P031', (ctx, st) => {
    const t = st.t, tB = W_('D04', 'bedelini'), tO = W_('D04', 'ödeyecek'), tYi = W_('D04', 'yıllar');
    S2E.cam(ctx, st, [960, 540, 1.0], [945, 548, 1.05]);
    const cl = ramp(t, tB - .4, tB + 1.0, E.io2), down = ramp(t, tB - .1, tB + .9, E.io2);
    S2E.frSky(ctx, t, { moon: [1640, 210, 46], moonA: 1 - .75 * cl, seed: 37 });
    // bulut: soldan kayar, ayı örter (fresk fırçası, gri)
    const cx = lerp(1100, 1660, cl); ctx.save(); ctx.fillStyle = 'rgba(150,158,156,.92)'; for (const [ox, oy, rx, ry] of [[0, 0, 210, 54], [-120, 26, 150, 40], [130, 22, 170, 44]]) { ctx.beginPath(); ctx.ellipse(cx + ox, 214 + oy, rx, ry, 0, 0, TAU); ctx.fill(); } ctx.restore();
    // karanlık: ay örtülünce bütün kare bir ton koyulaşır (açık tonda kalır)
    S2E.frHill(ctx, [[-400, 900], [600, 860], [1400, 880], [2400, 840]], NIGHT.hillN, 14);
    const s = 21, fx = 760;
    const f = { x: fx, y: 1520, s, dir: 1, sty: STY_FR, lk: { ...LK_EPA, eyeS: .9 }, seed: 8, idle: .4, noFarArm: true,
      p: { torso: .05, neck: .06 + .12 * down, head: .04 + .22 * down, handN: 'flat', mouthFlat: true, blink: down > .6 ? .5 : undefined } };
    f.ik = { hN: [fx + 120, 1300] };
    shadedFigure(ctx, f, { light: { x: 1500, y: 300, r: 900, c: 'rgba(240,236,220,A)', a: .22 * (1 - cl) } });
    if (cl > 0) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(70,74,80,${(.22 * cl).toFixed(3)})`; ctx.fillRect(0, 0, CW, CH); ctx.restore(); }
  }, { post: POSTF });

  // ── P035 · geniş · E02 · Domitianus siluet (defne tacı) senato önünde; filozoflar kapıdan çıkarılır ──
  // E02@Domitianus: siluet döner (arkası dönükken izleyiciye/sağa); @kararıyla: kararı (tomar) göğüs hizasında tutar; @filozofları: üç sakallı figür kapıya yürür; @kovuyor: kapı açılır, dağınık çıkarlar. Asker yok, şiddet yok.
  plan('P035', (ctx, st) => {
    const t = st.t, tD = W_('E02', 'domitianus'), tKa = W_('E02', 'kararıyla'), tF = W_('E02', 'filozofları'), tK = W_('E02', 'kovuyor'), tSe = W_('E02', 'senato');
    S2E.cam(ctx, st, [960, 540, .98], [990, 548, 1.03]);
    const dOpen = ramp(t, tK - .15, tK + .5, E.io2);
    S2E.corridor(ctx, t, { key: 'S2SEN', phase: -200, door: [1480, 250], open: dOpen, inDoor: (c, x, y, w, h) => { c.fillStyle = mixCol('#6E625A', '#E3DCC6', dOpen); c.fillRect(x, y, w, h); } });
    // kürsü (podyum) ve Domitianus: 'Domitianus'ta döner (arkası → sağa yüz), defne tacı
    ctx.fillStyle = FR.creamD; ctx.fillRect(150, 830, 380, 70); ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 3; ctx.strokeRect(150, 830, 380, 70);
    const tu = ramp(t, tD - .15, tD + .35, E.io2), sx = Math.cos(tu * PI), dirD = sx >= 0 ? -1 : 1;
    const hold = ramp(t, tKa - .2, tKa + .5, E.io2);
    ctx.save(); ctx.translate(340, 0); ctx.scale(Math.max(.08, Math.abs(sx)), 1); ctx.translate(-340, 0);
    const fD = S2E.stand({ x: 340, s: 5.2, dir: dirD, sty: { ...STY_FR, red: FR.gold }, lk: { ...LK_EPA, headgear: 'wreath', robeCol: '#3A2420', himCol: '#5A2A22', hairPts: HAIR_RF_N }, fl: 830, seed: 81, feet: [3, -4], p: { handN: 'flat', head: .02 } });
    const shD = S2E.pt(ctx, fD, 'shoulder'); fD.ik.hN = lerp2([shD[0] + 10 * dirD, shD[1] + 150], [shD[0] + 70 * dirD, shD[1] + 70], hold);
    figure(ctx, fD);
    if (hold > .1) { const h = fD.ik.hN; ctx.save(); ctx.globalAlpha = hold; ctx.fillStyle = FR.cream; ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(h[0] - 8, h[1] - 44, 16, 64, 6); ctx.fill(); ctx.stroke(); ctx.restore(); }
    ctx.restore();
    // senatörler: sırada oturur, yüzleri kürsüye (sola), farklı baş açıları
    ctx.fillStyle = FR.creamD; ctx.fillRect(620, 800, 520, 24); ctx.strokeStyle = FR.ochreD; ctx.strokeRect(620, 800, 520, 24); ctx.fillStyle = FR.ochreD; ctx.fillRect(640, 824, 18, 76); ctx.fillRect(1100, 824, 18, 76);
    [[700, 0, -.1], [870, 1, .1], [1030, 3, -.02]].forEach(([x, i, hd]) => { const lk = { ...LK_R(i), himCol: '#E6DCC6' };
      const f = S2E.seat({ x, s: 4.4, dir: -1, sty: STY_FR, lk, fl: 900, sh: 100 / 4.4 + 2, feet: [18, 14], seed: 90 + i, extra: drape('#DCD0B6'), p: { head: hd + .06 * ramp(t, tSe, tSe + .6), torso: i === 1 ? .12 : .02, neck: i === 3 ? .12 : .04 } });
      const { J, M } = joints(ctx, f); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); f.ik.hN = lerp2(hip, kn, .7); f.ik.hF = lerp2(hip, kn, .5); figure(ctx, f); });
    // filozoflar: sakallı üç figür; 'filozofları'nda kapıya yürür, 'kovuyor'da kapıdan geçip çıkar (kapı aralığında kırpılır), dağınık zaman ve hız
    [[1260, 0, 2, 4.6], [1340, .35, 1, 4.4], [1180, .7, 0, 4.7]].forEach(([x0, dl, i, s]) => {
      const go = clamp((t - tF - dl) / 3.2), x = x0 + go * 520, lk = { ...LK_R(i), beard: 'long', old: i === 0, hairCol: i === 0 ? '#5A524A' : undefined };
      ctx.save();
      if (x > 1480) { ctx.beginPath(); ctx.rect(-1000, -1000, 1480 + 250 * dOpen + 1000, 3000); ctx.clip(); }
      if (x < 1480 + 250 * dOpen + 120) S2E.frWalk(ctx, x, s, t, 1, { gy: FLR - 2, lk, stand: go <= 0 ? 1 : 0, lean: .06, p: { head: go <= 0 ? -.08 : 0 } });
      ctx.restore();
    });
    S2E.columns(ctx, [80, 1880]);
    lampStand(ctx, 590, FLR + 10, 300, t, 1);
  }, { post: POSTF });

  // ── P039 · geniş · E06 · Fresk dünyası: saray koridoru, bu kez boş. E06@efendisine: kapıda halkalı siluet görünür ──
  plan('P039', (ctx, st) => {
    const t = st.t, tE = W_('E06', 'efendisine'), tS = W_('E06', 'sıra');
    S2E.cam(ctx, st, [960, 540, 1.0], [985, 548, 1.06]);
    const fl = S2E.corridor(ctx, t, { key: 'S2KOR', door: [900, 220], open: 1 });
    // boş koridorda yalnız kandil alevleri ve 'sıra'da perde kıpırdar; 'efendisine'de kapı aralığında Epaphroditos adım atar ve durur (halka parlar)
    const go = ramp(t, tE - .5, tE + .9, E.lin), stn = ramp(t, tE + .6, tE + 1.2, E.io2), x = lerp(820, 1010, E.out2(go));
    if (t > tE - .5) { ctx.save(); ctx.beginPath(); ctx.rect(900, 0, 2000, 2000); ctx.clip();
      S2E.frWalk(ctx, x, 3.8, t, 1, { gy: fl - 2, lk: LK_EPA, stand: stn, ring: true, glint: ramp(t, tE + .8, tE + 1.3) * (1 - ramp(t, tE + 1.8, tE + 2.6)), lean: .04 + .06 * (1 - stn), p: { head: .06 * stn } });
      ctx.restore(); }
    S2E.columns(ctx, [300, 1620]);
    // 'sıra'da alevler rüzgârla kıpırdar (kandil ayağının zamanı ileri itilir: alev hızlanır)
    const wv = ramp(t, tS - .2, tS + .3) * (1 - ramp(t, tS + .9, tS + 1.8)); lampStand(ctx, 600, fl + 10, 300, t + 1.6 * wv * Math.sin(t * 3), 1); lampStand(ctx, 1320, fl + 10, 300, t + 1.3 + 1.6 * wv * Math.cos(t * 3), 1);
  }, { post: POSTF });

  // ── P040 · orta · E07 · Epaphroditos askerler arasında yürütülür (siluet), sonra kapı kapanır ──
  // @gerekçesiyle: iki asker (miğferli, silahsız) soldan gelir; @epaphroditosu: baş eğilir; @sürgüne: üçü sağa yürür, kapıdan geçer; @öldürtüyor: kapı kapanır, kandil söner (yöntem yok); @yirmi: boş koridor
  plan('P040', (ctx, st) => {
    const t = st.t, tG = W_('E07', 'gerekçesiyle'), tEp = W_('E07', 'epaphroditosu'), tS = W_('E07', 'sürgüne'), tO = W_('E07', 'öldürtüyor'), tY = W_('E07', 'yirmi');
    const pan = ramp(t, tS, tO + .4, E.io2);
    S2E.camK(ctx, S2E.mixC([1060, 560, 1.3], [1330, 560, 1.3], pan));
    const shut = ramp(t, tO + .25, tO + 1.0, E.io2), lampOff = ramp(t, tO + .8, tO + 1.2, E.lin);
    const fl = S2E.corridor(ctx, t, { key: 'S2KOR2', phase: -300, door: [1500, 230], open: 1 - shut });
    const dEdge = 1500 + 115 * (1 - shut); // kapıdan geçen figür bu x'te kırpılır
    const walkGo = t > tS ? (t - tS) : 0, sp = 300;
    const xs = [950, 1140, 1330]; // asker, Epaphroditos, asker (aralık geniş: eller birbirine değmez)
    const arrive = ramp(t, tG - .2, tG + 1.4, E.lin);
    const down = ramp(t, tEp - .1, tEp + .5, E.io2);
    const drawW = (x, s, lk, o) => { ctx.save(); ctx.beginPath(); ctx.rect(-2000, -1000, Math.max(0, dEdge + 2000), 3000); ctx.clip(); if (x < dEdge + 140) S2E.frWalk(ctx, x, s, t, 1, { gy: fl - 2, lk, ...o }); ctx.restore(); };
    const SOL = { ...LK_EPA, headgear: 'attic', garment: 'short', himation: false, robeCol: '#3A2E26', khiton: { col: '#3A2E26', edge: 1.0 }, beard: 'short' };
    // arka asker (sağdaki): Epaphroditos'un önünde yürür
    const xA = lerp(610, xs[2], E.out2(arrive)) + walkGo * sp, xB = lerp(420, xs[0], E.out2(arrive)) + walkGo * sp, xE = xs[1] + walkGo * sp;
    const stA = ramp(t, tG + 1.0, tG + 1.5, E.io2) * (1 - ramp(t, tS - .05, tS + .3, E.io2));
    const SOLP = { p: { shN: .05, shF: -.05, elN: .25, elF: .25, handN: 'flat', handF: 'flat' } }; // asker kolları kendi yanında
    if (t > tG - .3) drawW(xA, 4.6, SOL, { stand: stA, lean: .04, ...SOLP });
    drawW(xE, 4.6, LK_EPA, { stand: 1 - ramp(t, tS - .05, tS + .3, E.io2), ring: true, lean: .06 + .06 * down, p: { head: .14 * down, neck: .08 * down, shN: .12, elN: .75, shF: .12, elF: .75, handN: 'fist', handF: 'fist' } }); // eller önde, bel altında kenetli (kimse tutmaz)
    if (t > tG - .3) drawW(xB, 4.6, SOL, { stand: stA, lean: .04, ...SOLP });
    S2E.columns(ctx, [700, 2140]);
    // kandil kapının yanında: 'öldürtüyor'da söner (alev küçülür, ışık gider)
    if (lampOff < 1) { ctx.save(); ctx.globalAlpha = 1 - lampOff; lampStand(ctx, 1820, fl + 10, 300, t, 1); ctx.restore(); }
    if (lampOff > 0) { ctx.save(); ctx.globalAlpha = lampOff; ctx.strokeStyle = FR.black; ctx.fillStyle = FR.black; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.translate(1820, fl + 10);
      ctx.beginPath(); ctx.moveTo(-26, 0); ctx.quadraticCurveTo(-10, -10, 0, -26); ctx.quadraticCurveTo(10, -10, 26, 0); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, -26); ctx.lineTo(0, -300); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(0, -300, 22, 5, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(4, -307, 16, 6, 0, 0, TAU); ctx.fill(); ctx.fillRect(16, -310, 10, 5);
      ctx.strokeStyle = 'rgba(120,110,100,.5)'; ctx.lineWidth = 3; const u = clamp((t - tO - .6) / 1.6); ctx.beginPath(); ctx.moveTo(22, -312); ctx.quadraticCurveTo(30, -340 - 40 * u, 18 + 10 * Math.sin(u * 5), -360 - 80 * u); ctx.stroke(); ctx.restore(); }
    if (lampOff > 0) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(70,62,58,${(.16 * lampOff).toFixed(3)})`; ctx.fillRect(0, 0, CW, CH); ctx.restore(); }
  }, { post: POSTF, mb: 4 });
})();
