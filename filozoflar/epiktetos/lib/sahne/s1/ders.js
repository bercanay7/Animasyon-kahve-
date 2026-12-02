// DERS seti, SAHİP-1: P009, P010, P015, P017, P025, P026, P027. Bu dosyayı yalnız bu sahip değiştirir.
// Nikopolis ders odası (vazo, kapı B): yaşlı topal Epiktetos (gri sakal, değnek), öğrenciler dağınık ve dik (saf yok), Arrianos tablete yazar.
// Görüntü kuralı: Epiktetos'un bacağı her zaman himation altında (longDrape); P026'da zincir yalnız gölge.
// Bu dosya SAHİP-1'in ortak yardımcılarını da kurar: window.S1EPK (kanca, komplo, saray, yol aynı nesneyi kullanır; dosyalar bundan sonra yüklenir).
'use strict';
(() => {
  // =================== SAHİP-1 ortak yardımcıları ===================
  const S1 = window.S1EPK = {};
  // son işlem: kapının açık zemin dokusu (kil .28 + sıva .35, fresk: sıva .55) + açık vinyet. Gren film.js post'unda (.05).
  // TEX.plaster ve TEX.vigL main.js'te kurulmuyor (motor isteği): ilk çağrıda bir kez kurulur (belirlenimci, rng(11)).
  S1.post = (ctx, fr = 0) => {
    if (!TEX.plaster) buildPlaster();
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'multiply';
    if (fr < 1) { ctx.globalAlpha = .28 * (1 - fr); ctx.drawImage(TEX.clay, 0, 0, CW, CH); ctx.globalAlpha = .35 * (1 - fr); ctx.drawImage(TEX.plaster, 0, 0, CW, CH); }
    if (fr > 0) { ctx.globalAlpha = .55 * fr; ctx.drawImage(TEX.plaster, 0, 0, CW, CH); }
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = .75; ctx.drawImage(TEX.vigL, 0, 0, CW, CH);
    ctx.restore();
  };
  S1.O = (o = {}) => ({ over: () => {}, post: { tex: 0, vig: 0, grain: .05 }, ...o });
  S1.cam = (ctx, fx, fy, z) => { baseView(ctx); camAt(ctx, fx, fy, z); };
  S1.fig = (ctx, f, o = {}) => shadedFigure(ctx, f, o);
  // profil motorunda dönüş: yatay ölçek 1 → −1 (x ekseni etrafında); k = S1.turnK(t, t0, d)
  S1.turnK = (t, t0, d = .32) => Math.cos(PI * ramp(t, t0, t0 + d, E.io2));
  S1.flipAt = (ctx, x, k) => { ctx.translate(x, 0); ctx.scale(Math.sign(k) * Math.max(.06, Math.abs(k)), 1); ctx.translate(-x, 0); };
  S1.jp = (ctx, f) => { const { J, M } = joints(ctx, f); return { J, M, p: q => jointPt(ctx, M, q) }; };
  // vazo odası (açık zemin)
  S1.vaseRoom = (ctx, t, o = {}) => {
    epkGlaze(ctx, { x: o.gx ?? 760, y: o.gy ?? 520, r: o.gr ?? 1300 });
    wallBand(ctx, o.band ?? 120);
    if (o.win !== false) { ctx.fillStyle = 'rgba(214,170,120,.30)'; ctx.fillRect(o.wx ?? 1180, 230, 150, 120); ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(o.wx ?? 1180, 230, 150, 120); }
    epkFloor(ctx, o.fl ?? 900);
    if (o.lamp) clayLamp(ctx, o.lamp[0], o.lamp[1], o.lamp[2] || 1.6, t, { flick: o.flick || 0 });
  };
  // öğrenciler: kırmızı saç bandı yok (KILAVUZ)
  S1.genc = i => ({ ...lkGenc(i), noBand: true });
  // değnek: tek düz çubuk (yatay parça yok)
  S1.stick = (ctx, a, b, w = 9) => { ctx.save(); ctx.strokeStyle = '#5A2C16'; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); ctx.restore(); };
  // oturan figür (tabure): kalça y = fl − 27s; ayaklar öne
  S1.sitF = (x, fl, s, dir, lk, p, o = {}) => ({ x, y: fl - (o.hh ?? 27) * s, s, dir, sty: o.sty || STY_EPK, lk, seed: o.seed ?? 3, idle: o.idle ?? .5, extra: o.extra, still: o.still,
    p: { torso: .06, neck: .08, head: .1, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', ...p },
    ik: { fN: [x + dir * (o.fx ?? 26) * s, fl - 3, 0], fF: [x + dir * ((o.fx ?? 26) - .6) * s, fl - 3, 0], ...(o.ik || {}) } });
  // ayakta figür (duran): kalça y = fl − 46s, ayaklar yan yana
  S1.standF = (x, fl, s, dir, lk, p, o = {}) => ({ x, y: fl - (o.hh ?? 45.6) * s, s, dir, sty: o.sty || STY_EPK, lk, seed: o.seed ?? 5, idle: o.idle ?? .5, extra: o.extra, still: o.still, hold: o.hold,
    p: { handN: 'flat', handF: 'flat', ...p }, ik: { fN: [x + dir * 5 * s, fl - 3 * s, 0], fF: [x - dir * 4 * s, fl - 3 * s, 0], ...(o.ik || {}) } });
  // Epiktetos (oturan): uzun etek bacağı örter
  S1.epkSit = (x, fl, s, dir, p, o = {}) => S1.sitF(x, fl, s, dir, LK_EPK, p, { ...o, extra: o.extra || longDrape(LK_EPK.himCol) });
  // konuşma ağzı
  S1.talk = (t, a, b) => (t > a && t < b) ? Math.max(0, .18 + .14 * Math.sin(t * 7.3) * Math.sin(t * 2.1)) * .8 : 0;
  // Seneca freski figürleri (koyu siluet, saç ayrı kütle, küçük sıcak göz)
  S1.frLK = (v = 0, o = {}) => ({ hair: 'nape', hairPts: [HAIR_RF_N, HAIR_MOD, HAIR_RF_N][v % 3], eyeS: .82, bfHair: '#17100C', noBand: true, noCurls: true, garment: 'robe', himation: true,
    robeCol: ['#33302A', '#3A2E26', '#2E2A26', '#3B3129'][v % 4], himCol: ['#4A3A2C', '#5A3A2A', '#43362B', '#523C2C'][v % 4], noHemBand: true, beard: v % 3 === 2 ? 'short' : undefined, ...o });
  // dilekçe tomarları (aFresco'nun 'scrolls'u; yerel kopya)
  S1.scrolls = (n = 3) => (G, J) => { const w = J.AN.wr;
    for (let k = 0; k < n; k++) { const c = add(w, [-1.2 + k * 1.1, -3.4 + k * .7]), a = -1.15, L = 7.5, d = [Math.cos(a) * L, Math.sin(a) * L];
      G.part(g => { g.moveTo(c[0] - d[0] - .9, c[1] - d[1]); g.lineTo(c[0] + d[0] - .9, c[1] + d[1]); g.lineTo(c[0] + d[0] + .9, c[1] + d[1]); g.lineTo(c[0] - d[0] + .9, c[1] - d[1]); g.closePath(); }, { fill: FR.cream, outline: FR.ochreD, olW: .25 });
      G.paint(g => g.ellipse(c[0] + d[0], c[1] + d[1], .95, .45, a, 0, TAU), FR.ochreD); } };
  // fresk duvar + mozaik zemin
  S1.fresco = (ctx, key, o = {}) => { ctx.fillStyle = FR.floor; ctx.fillRect(-4000, -4000, 12000, 12000); frescoWall(ctx, key, { dado: o.dado ?? 800, base: o.base ?? 900, top: o.top ?? 150, phase: o.phase ?? 0, mod: o.mod, x0: o.x0, x1: o.x1, y0: o.y0 }); mosaicFloor(ctx, o.base ?? 900, (o.base ?? 900) + 500, o.seed ?? 21); };
  // gece tonu (açık kalır): mavi-gri çarpma
  S1.night = (ctx, a = .3) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(150,160,190,${a})`; ctx.fillRect(0, 0, CW, CH); ctx.restore(); };
  // altın halka figürün yakın ön kolunda (bilek üstü, takı): glow 0..1 parıltı
  S1.ring = (ctx, f, glowA = 0, o = {}) => {
    const { J, p } = S1.jp(ctx, f), side = o.far ? J.AF : J.AN, el = p(side.elb), wr = p(side.wr);
    bracelet(ctx, el, wr, f.s * (o.k ?? 1));
    if (glowA > 0) { const c = lerp2(el, wr, .62); ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, c[0], c[1], f.s * 9, `rgba(255,200,90,${(.55 * glowA).toFixed(3)})`); ctx.restore(); }
    return lerp2(el, wr, .62);
  };
  // kapı kanadı (fresk): koyu ahşap, dikey tahtalar (yatay kuşak yok: haç okunmasın), yuvarlak tokmak. open 0..1: kanat dar görünür
  S1.doorLeaf = (ctx, x, y, w, h, open, side = 1, col = '#4A2E1C') => {
    const ww = w * Math.max(.04, Math.cos(open * PI * .46));
    const x0 = side > 0 ? x : x - ww;
    ctx.fillStyle = col; ctx.fillRect(x0, y, ww, h); ctx.strokeStyle = '#1E1510'; ctx.lineWidth = 3; ctx.strokeRect(x0, y, ww, h);
    ctx.strokeStyle = 'rgba(20,12,8,.5)'; ctx.lineWidth = 2; for (let k = 1; k < 4; k++) { const xx = x0 + ww * k / 4; ctx.beginPath(); ctx.moveTo(xx, y + 8); ctx.lineTo(xx, y + h - 8); ctx.stroke(); }
    if (ww > w * .3) { ctx.fillStyle = FR.ochreD; ctx.beginPath(); ctx.arc(side > 0 ? x0 + ww - 22 : x0 + 22, y + h * .52, 7, 0, TAU); ctx.fill(); }
  };

  // =================== DERS odası ===================
  const FL = 900;
  // yazı tableti Arrianos'un dizinde (sceneB'nin düzeni)
  function arrianos(ctx, t, x, s, wr, look = 0) {
    const ay = FL - 23 * s, Wm = ctx.getTransform();
    stool(ctx, x + 8, FL, 120 * s / 6, 23 * s - 10);
    const fA = { x, y: ay, s, dir: -1, sty: STY_EPK, lk: S1.genc(0), seed: 11, idle: .4,
      p: { torso: .22 - .14 * look, neck: .2 - .12 * look, head: .3 - .3 * look, hipN: 1.55, knN: 1.65, hipF: 1.45, knF: 1.6, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true },
      ik: { fN: [x - 22 * s, FL - 3, 0], fF: [x - 18 * s, FL - 3, 0] } };
    const { J, M } = joints(ctx, fA); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
    const tc = lerp2(hip, kn, .62); tc[1] -= 22 * s / 6;
    const act = wr > 0 && wr < 1 ? 1 : 0, k = s / 6;
    fA.ik.hN = [tc[0] + (30 - 50 * (wr % 1)) * k + Math.sin(t * 9) * 6 * act, tc[1] - 26 * k + Math.sin(t * 13) * 3 * act];
    fA.ik.hF = [tc[0] + 38 * k, tc[1] + 6 * k];
    fA.preArm = (G, J2) => { G.drapeCol = S1.genc(0).himCol; lapDrape(G, J2); tablet(G, Wm, tc, .05, 74 * k, 42 * k, clamp(wr)); };
    fA.extra = (G) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fA.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3 * k; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 4 * k, h[1] - 14 * k); g.lineTo(h[0] - 20 * k, h[1] + 14 * k); g.stroke(); g.restore(); };
    figure(ctx, fA);
  }
  // sıra + iki oturan genç (biri sakallı); laugh: 0..1 gülme (omuz sarsılır), t0: gülmenin başlangıcı
  function bench(ctx, t, x0, s2, o = {}) {
    const bw = 420 * s2 / 5.6, bh = 160 * s2 / 5.6;
    ctx.fillStyle = SK.clay; ctx.fillRect(x0, FL - bh, bw, 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(x0, FL - bh, bw, 16);
    ctx.fillStyle = SK.clayD; ctx.fillRect(x0 + 18, FL - bh + 16, 14, bh - 16); ctx.fillRect(x0 + bw - 32, FL - bh + 16, 14, bh - 16);
    [[x0 + 110 * s2 / 5.6, 1, .02, .05], [x0 + 350 * s2 / 5.6, 2, .1, -.05]].forEach(([x, i, tor, hd], k) => {
      const L = o.laugh || 0, ph = t * (17 + k * 3) + k, sh = L * Math.sin(ph) * .05, bob = L * Math.abs(Math.sin(ph)) * 3;
      const f = { x, y: FL - bh - 6 - 4 * s2 + 22 * s2 / 5.6 - bob, s: s2, dir: -1, sty: STY_EPK, lk: S1.genc(i), seed: 20 + i, idle: .6, extra: drape(S1.genc(i).himCol),
        p: { torso: tor + sh + L * .06, neck: .06, head: hd - L * .12, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: L < .2, smile: L * .7, mouthOpen: L * .25 * (.6 + .4 * Math.sin(ph * 1.3)) },
        ik: { fN: [x - 20 * s2, FL - 3, 0], fF: [x - 15 * s2, FL - 3, 0] } };
      const { J, M } = joints(ctx, f); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
      f.ik.hN = i === 2 ? [kn[0] + 6, kn[1] - 40 * s2 / 5.6] : lerp2(hip, kn, .7).map((v, kk) => v - (kk ? 14 : 0)); f.ik.hF = lerp2(hip, kn, .5);
      figure(ctx, f);
    });
  }
  // iki parmak (işaret ve orta) kalkık: el yan, yumruk değil. wr: bilek (dünya), k: ölçek, a: el yönü (yukarı)
  function twoFingers(ctx, wr, k, dir, u) {
    if (u <= 0) return;
    ctx.save(); ctx.translate(wr[0], wr[1]); ctx.scale(k * dir, k);
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.6 / k; ctx.lineJoin = 'round';
    for (const [dx, L] of [[1.6, 6.2], [3.1, 5.4]]) { ctx.beginPath(); ctx.roundRect(dx - .65, -1.2 - L * u, 1.4, L * u + 1.6, .7); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  }

  // P009 · orta · B03 · Nikopolis ders odasının duvarında fresk gibi bir pano: Epaphroditos; yaşlı Epiktetos ona bakar
  //   B03@efendisi: pano belirir · B03@nasıl: Epiktetos öğrencilere döner (başı panodan öğrencilere iner, eli açılır)
  plan('P009', (ctx, st) => {
    const t = st.t, tE = PE('P009', 0), tN = PE('P009', 1);
    S1.cam(ctx, lerp(930, 960, E.sine(st.p)), 560, lerp(1.12, 1.17, E.sine(st.p)));
    S1.vaseRoom(ctx, t, { win: false, lamp: [860, FL - 6, 1.6] });
    // pano: duvarda fresk gibi; 'efendisi'nde ortadan dışa boyanır (kırmızı pano, okra çerçeve, içinde tomarlı siluet)
    const px = 1050, py = 250, pw = 420, ph = 330, rv = ramp(t, tE - .1, tE + .7, E.out2);
    if (rv > 0) {
      ctx.save(); ctx.beginPath(); const cx = px + pw / 2, cy = py + ph / 2; ctx.rect(cx - pw / 2 * rv - 4, cy - ph / 2 * Math.min(1, rv * 1.3) - 4, pw * rv + 8, ph * Math.min(1, rv * 1.3) + 8); ctx.clip();
      brushRect(ctx, px - 16, py - 16, pw + 32, ph + 32, FR.ochre, 71, { dens: .6 });
      brushRect(ctx, px, py, pw, ph, FR.red, 72, { dens: .8 }); frameLines(ctx, px, py, pw, ph, 14, FR.cream, 3, 73);
      const fe = S1.standF(px + pw / 2 + 10, py + ph - 20, 2.6, 1, LK_EPA, { shN: .55, elN: 1.75, handN: 'fist', mouthFlat: true, head: -.04 + .03 * Math.sin(t * .9) }, { sty: STY_FR, seed: 31, extra: S1.scrolls(), idle: .4 });
      figure(ctx, fe);
      ctx.restore();
    }
    // öğrenciler sağ önde (sıra), panonun altında
    bench(ctx, t, 1380, 5.6);
    // Epiktetos solda oturur: önce panoya bakar (baş yukarı), 'nasıl'da başı öğrencilere iner, eli açılır
    const dn = ramp(t, tN - .15, tN + .55, E.io2), sE = 6.6, ex = 560;
    stool(ctx, ex - 10, FL, 150, 27 * sE - 10);
    S1.stick(ctx, [390, FL - 4], [440, FL - 430]);
    const f = S1.epkSit(ex, FL, sE, 1, { neck: .08 - .16 * (1 - dn), head: .1 - .26 * (1 - dn), handN: dn > .5 ? 'open' : 'flat', mouthOpen: S1.talk(t, tN - .1, Se('B03')) });
    { const { J, p } = S1.jp(ctx, f), kn = p(J.LN.knee), sh = p(J.shoulder); f.ik.hN = lerp2([kn[0] - 30, kn[1] - 18], [sh[0] + 120, sh[1] + 70], dn); }
    figure(ctx, f);
    S1.post(ctx);
  }, S1.O());

  // P010 · geniş · B04 · Ders odası geniş: Epiktetos anlatır, öğrenciler dağınık
  //   (ara) B04@yıllar: Arrianos yazar · B04@iki: Epiktetos iki parmak kaldırır (el yan, kol bükük; yumruk değil)
  plan('P010', (ctx, st) => {
    const t = st.t, tI = PE('P010', 0), tY = Wd('B04', 'yıllar');
    S1.cam(ctx, lerp(960, 990, E.sine(st.p)), 540, lerp(.92, .96, E.sine(st.p)));
    S1.vaseRoom(ctx, t, { lamp: [700, FL - 6, 1.6] });
    const sE = 6.6, ex = 420;
    stool(ctx, ex - 10, FL, 150, 27 * sE - 10);
    S1.stick(ctx, [250, FL - 4], [300, FL - 430]);
    const up = ramp(t, tI - .25, tI + .3, E.out3);
    const f = S1.epkSit(ex, FL, sE, 1, { handN: 'fist', mouthOpen: S1.talk(t, st.at, Se('B04')) });
    { const { J, p } = S1.jp(ctx, f), kn = p(J.LN.knee), sh = p(J.shoulder); f.ik.hN = lerp2([kn[0] - 30, kn[1] - 18], [sh[0] + 150, sh[1] + 30], up); }
    figure(ctx, f);
    if (up > .05) { const { J, p } = S1.jp(ctx, f); twoFingers(ctx, p(J.AN.wr), sE, 1, up); }
    arrianos(ctx, t, 1020, 6.0, ramp(t, tY - .2, tY + 1.6, E.lin));
    bench(ctx, t, 1250, 5.6);
    walkScene(ctx, null, 1800, 5.4, t, -1, { noCam: true, ground: groundOf(() => FL), sty: STY_EPK, lk: S1.genc(3), stand: 1, lean: .04, p: { mouthFlat: true, head: .05 * Math.sin(t * .7) }, dist: 0 });
    S1.post(ctx);
  }, S1.O());

  // P015 · geniş · B09 · Ders odası: öğrenciler gülüyor (omuz sarsılır), Epiktetos el kaldırır
  //   B09@gülüyor: omuzlar sarsılır · (ara) B09@soruyor: Epiktetos eli kalkar (açık avuç) · B09@hayır: başını iki yana sallar
  plan('P015', (ctx, st) => {
    const t = st.t, tG = PE('P015', 0), tS = Wd('B09', 'soruyor'), tH = PE('P015', 1);
    S1.cam(ctx, lerp(1060, 1100, E.sine(st.p)), 560, lerp(.95, .99, E.sine(st.p)));
    S1.vaseRoom(ctx, t, { lamp: [760, FL - 6, 1.6], wx: 1500 });
    const L = ramp(t, tG - .1, tG + .3, E.out2) * (1 - ramp(t, tS + .2, tS + 1.2, E.io2) * .85);
    bench(ctx, t, 1250, 5.6, { laugh: L });
    arrianos(ctx, t, 1000, 6.0, 0, L * .6);
    // ayakta genç: o da güler
    const ph = t * 15, sh = L * Math.sin(ph) * .05;
    walkScene(ctx, null, 1820, 5.4, t, -1, { noCam: true, ground: groundOf(() => FL), sty: STY_EPK, lk: S1.genc(3), stand: 1, lean: .04 + sh, dist: 0, smile: L * .7, p: { mouthOpen: L * .22, head: -.1 * L, shN: .1, elN: .4 + .3 * L } });
    // Epiktetos: 'soruyor'da yakın eli kalkar (açık avuç, dirsek bükük); 'hayır'da baş iki yana (profil motoru: baş açısı ve küçük kayma)
    const sE = 6.6, ex = 470, up = ramp(t, tS - .2, tS + .5, E.io2) * (1 - ramp(t, tH + .9, tH + 1.4, E.io2) * .4);
    const shk = t > tH ? Math.sin((t - tH) * 15) * Math.exp(-(t - tH) * 1.6) : 0;
    stool(ctx, ex - 10, FL, 150, 27 * sE - 10);
    S1.stick(ctx, [300, FL - 4], [350, FL - 430]);
    const f = S1.epkSit(ex, FL, sE, 1, { handN: up > .5 ? 'open' : 'flat', head: .1 + shk * .1, neck: .08 - shk * .05, mouthOpen: S1.talk(t, tS - .1, Se('B09')) + .1 * (t > tH && t < tH + .5 ? 1 : 0) });
    { const { J, p } = S1.jp(ctx, f), kn = p(J.LN.knee), sh2 = p(J.shoulder); f.ik.hN = lerp2([kn[0] - 30, kn[1] - 18], [sh2[0] + 112, sh2[1] + 44], up); }
    ctx.save(); ctx.translate(shk * 4, 0); figure(ctx, f); ctx.restore();
    S1.post(ctx);
  }, S1.O());

  // P017 · orta · B11 · Epiktetos'un yüzü ve değneği; bacak himation arkasında, görünmez
  //   B11@alayla: kaş kalkar · (ara) B11@anlatıyor: ağız konuşur · B11@bacağından: kamera bacağa inecekken durur, yukarı döner
  plan('P017', (ctx, st) => {
    const t = st.t, tA = PE('P017', 0), tB = PE('P017', 1);
    const s = 11, ex = 760, fl = 1260;
    const dn = ramp(t, tB - .1, tB + .8, E.io2) * (1 - ramp(t, tB + 1.2, tB + 2.2, E.io2) * .9);
    S1.cam(ctx, lerp(1010, 1040, E.sine(st.p)) + dn * 40, lerp(640, 900, dn), lerp(1.22, 1.27, E.sine(st.p)));
    epkGlaze(ctx, { x: 1300, y: 500, r: 1300 }); wallBand(ctx, 60);
    epkFloor(ctx, fl);
    clayLamp(ctx, 1500, 860, 2.4, t);
    ctx.fillStyle = '#5A2C16'; ctx.fillRect(1240, 904, 560, 30); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(1240, 904, 560, 30); // raf (kandil yüzün önünde, başın arkasında değil)
    stool(ctx, ex - 10, fl, 230, 27 * s - 10);
    // değnek: Epiktetos'un önünde, uzak elinde
    const sk0 = [ex + 22 * s, fl - 4], sk1 = [ex + 15 * s, fl - 64 * s];
    const brow = ramp(t, tA - .1, tA + .4, E.out3) * (1 - ramp(t, tA + 2.6, tA + 3.4, E.io2) * .6);
    const f = S1.epkSit(ex, fl, s, 1, { browUp: brow * .9, smile: brow * .25, head: .08 - .05 * brow, mouthOpen: S1.talk(t, Wd('B11', 'anlatıyor') - .05, Se('B11')), handF: 'fist', handN: 'flat' }, { seed: 4 });
    f.ik.hF = [sk1[0] - 6, sk1[1] + 16 * s];
    { const { J, p } = S1.jp(ctx, f), kn = p(J.LN.knee); f.ik.hN = [kn[0] - 40, kn[1] - 30]; }
    S1.stick(ctx, sk0, sk1, 14);
    S1.fig(ctx, f, { light: { x: 1460, y: 820, r: 700, c: 'rgba(255,180,100,A)', a: .14 } });
    S1.post(ctx);
  }, S1.O());

  // ayakta yaşlı Epiktetos (değnekle ya da değneksiz): robe bacağı örter
  function epkStand(x, fl, s, dir, p, o = {}) { return S1.standF(x, fl, s, dir, LK_EPK, { torso: .1, neck: .1, head: .06, ...p }, { seed: 3, ...o }); }

  // P025 · orta · C08 · Ders odasına dönüş: Epiktetos ayağa kalkar (değnekle), bir öğrenciyi zorba gibi karşısına alır (oyun)
  //   (ara) C08@kuruyor: Epiktetos değnekle kalkar · C08@zorba: öğrenci kaşlarını çatıp öne çıkar (yumruk yok)
  plan('P025', (ctx, st) => {
    const t = st.t, tK = Wd('C08', 'kuruyor'), tZ = PE('P025', 0);
    S1.cam(ctx, lerp(900, 930, E.sine(st.p)), 520, lerp(1.25, 1.3, E.sine(st.p)));
    S1.vaseRoom(ctx, t, { lamp: [1000, FL - 6, 1.4], wx: 1000 });
    bench(ctx, t, 1560, 5.6);
    const s = 7.2, ex = 560, up = ramp(t, tK - .35, tK + .9, E.io2);
    stool(ctx, ex - 40, FL, 160, 27 * s - 10);
    // kalkış: oturan → ayakta (kalça yükselir, gövde öne eğilip doğrulur); etek yarıdan sonra robe'a bırakılır
    const fS = S1.epkSit(ex, FL, s, 1, {}), fT = epkStand(ex + 40, FL, s, 1, {});
    const hy = lerp(fS.y, fT.y, up), lean = Math.sin(up * PI) * .35;
    const knee = lerp(1.5, 0, up), hip = lerp(1.5, .02, up);
    const f = { ...fT, x: lerp(ex, ex + 40, up), y: hy, extra: up < .55 ? longDrape(LK_EPK.himCol) : null,
      p: { torso: .06 + lean + .04 * up, neck: .1, head: .06 - lean * .4, hipN: hip, knN: knee, hipF: hip * .97, knF: knee, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthOpen: S1.talk(t, tK + .2, Se('C08')) } };
    f.ik = up < .02 ? fS.ik : { fN: [lerp(fS.ik.fN[0], ex + 40 + 5 * s, up), FL - 3 * s * up - 3 * (1 - up), 0], fF: [lerp(fS.ik.fF[0], ex + 40 - 4 * s, up), FL - 3 * s * up - 3 * (1 - up), 0] };
    // değnek: yakın elde, ön ayağın önünde yere dayanır
    const sb = [ex + 30 * s, FL - 2], { J, p } = S1.jp(ctx, f), shp = p(J.shoulder);
    const hand = [lerp(ex + 24 * s, shp[0] + 15 * s, up * .7 + .3), lerp(FL - 32 * s, shp[1] + 22 * s, .5 + .5 * up)];
    f.ik.hN = hand;
    figure(ctx, f);
    S1.stick(ctx, sb, [hand[0] + 2 * s, hand[1] - 8 * s]);
    // 'zorba': genç (sakalsız) kaşlarını çatıp bir adım öne çıkar, kollar yanda (yumruk yok)
    const go = ramp(t, tZ - .15, tZ + .55, E.io2), sc = ramp(t, tZ - .2, tZ + .3, E.out3);
    walkScene(ctx, null, lerp(1280, 1180, go), 6.4, t, -1, { noCam: true, ground: groundOf(() => FL), sty: STY_EPK, lk: S1.genc(1), stand: go > 0 && go < 1 ? .2 : 1, lean: .02 + .06 * sc, dist: lerp(1280, 1180, go) * -1,
      brow: -.7 * sc, p: { scowl: sc, brow: -.7 * sc, mouthFlat: true, head: -.08 * sc, shN: .05, elN: .25, shF: -.05, elF: .3, handN: 'flat', handF: 'flat' } });
    S1.post(ctx);
  }, S1.O());

  // P026 · yakın · C09 · Epiktetos'un yüzü, sakin
  //   C09@zincire: kamera aşağı kayar: dizlerin üstünde (görünmeyen) zincirin GÖLGESİ · (ara) C09@bacağımı: gölge kayar
  //   C09@irademe: kamera yüze döner · C09@Zeus: gülümser
  plan('P026', (ctx, st) => {
    const t = st.t, tZ = PE('P026', 0), tI = PE('P026', 1), tZe = PE('P026', 2), tB = Wd('C09', 'bacağımı');
    const s = 20, ex = 640, fl = 1840;
    const dn = ramp(t, tZ - .2, tZ + 1.0, E.io2) * (1 - ramp(t, tI - .15, tI + .9, E.io2));
    S1.cam(ctx, lerp(860, 1060, dn) + 20 * E.sine(st.p), lerp(600, 1240, dn), lerp(1.25, 1.05, dn) + .04 * E.sine(st.p));
    epkGlaze(ctx, { x: 1300, y: 640, r: 1300, warm: 'rgba(150,88,50,.45)' });
    const f = S1.epkSit(ex, fl, s, 1, { smile: ramp(t, tZe - .1, tZe + .6, E.io2) * .5, mouthFlat: t < tZe - .1, mouthOpen: S1.talk(t, Wd('C09', 'Epiktetos'), tZe - .2) * .6, head: .12, neck: .1, handN: 'flat', handF: 'flat' }, { idle: .35, seed: 5 });
    { const { J, p } = S1.jp(ctx, f), kn = p(J.LN.knee), hip = p(J.hip); f.ik.hN = lerp2(hip, kn, .62).map((v, k) => v - (k ? 2.2 * s : 0)); f.ik.hF = lerp2(hip, kn, .45).map((v, k) => v - (k ? 1.5 * s : 0)); }
    // zincir gölgesi: yalnız figürün üstüne (source-atop), dizden incik boyunca çapraz düşen iri halkalar; bulanık; bileği sarmaz (pranga değil)
    const sh = ramp(t, tZ, tZ + .8, E.io2) * (1 - ramp(t, tI + .3, tI + 1.2, E.io2) * .7);
    const chain = lx => { if (sh <= 0) return;
      const { J, p } = S1.jp(lx, f), kn = p(J.LN.knee), an = p(J.LN.ank), hip = p(J.hip);
      const slide = 50 * ramp(t, tB - .1, tB + .5, E.out3) + 8 * Math.sin(t * 1.3);
      const a0 = [lerp(hip[0], kn[0], .55) + slide, kn[1] - 150], a1 = [an[0] + 60 + slide, an[1] - 40];
      lx.save(); lx.globalCompositeOperation = 'source-atop'; // yumuşak kenar: bulanıklık filtresi yerine üç kat geniş-dar çizgi (filtre kareyi 1,7 sn'ye çıkarıyordu)
      const ang = Math.atan2(a1[1] - a0[1], a1[0] - a0[0]), n = 9;
      for (let i = 0; i < n; i++) { const u = (i + .5) / n, c = [lerp(a0[0], a1[0], u), lerp(a0[1], a1[1], u) + Math.sin(u * PI) * 60];
        lx.save(); lx.translate(...c); lx.rotate(ang); lx.scale(1, i % 2 ? .3 : 1); lx.beginPath(); lx.ellipse(0, 0, 52, 26, 0, 0, TAU);
        for (const [w, al] of [[28, .12], [20, .16], [12, .22]]) { lx.lineWidth = w; lx.strokeStyle = `rgba(30,14,8,${(al * sh).toFixed(3)})`; lx.stroke(); } lx.restore(); }
      lx.restore(); };
    S1.fig(ctx, f, { tint: 'rgba(70,40,26,.08)', light: { x: 1400, y: 700, r: 900, c: 'rgba(255,170,96,A)', a: .16 }, post: chain });
    S1.post(ctx);
  }, S1.O());

  // duvar simgesi (yarım daire lünet): 'el' = yan görünüşte avucu yukarı açık el (hamsa/selam değil: yatay, parmaklar yana); 'kapı' = tek kanatlı kapalı kapı (yatay kuşak yok)
  function lunette(ctx, cx, by, r, kind, rv, hi) {
    if (rv <= 0) return;
    ctx.save(); ctx.beginPath(); ctx.rect(cx - r - 10, by - r * 2 * rv, 2 * r + 20, r * 2 * rv + 10); ctx.clip();
    ctx.beginPath(); ctx.moveTo(cx - r, by); ctx.arc(cx, by, r, PI, 0); ctx.closePath(); ctx.fillStyle = SK.groundL; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = SK.dil; ctx.stroke();
    if (hi > 0) { ctx.save(); ctx.beginPath(); ctx.moveTo(cx - r, by); ctx.arc(cx, by, r, PI, 0); ctx.closePath(); ctx.clip(); glow(ctx, cx, by - r * .4, r * 1.2, kind === 'el' ? `rgba(255,214,140,${(.5 * hi).toFixed(3)})` : `rgba(40,20,10,${(.35 * hi).toFixed(3)})`); ctx.restore(); }
    ctx.lineWidth = 3.2; ctx.strokeStyle = SK.ink; ctx.lineJoin = 'round';
    if (kind === 'el') { // avuç yukarı, yan görünüş: bilek solda, parmaklar sağa uzanır, başparmak yukarı
      ctx.save(); ctx.translate(cx - r * .55, by - r * .32); const k = r / 60; ctx.scale(k, k);
      ctx.fillStyle = SK.clay; ctx.beginPath(); ctx.moveTo(0, -8); ctx.lineTo(28, -10); ctx.quadraticCurveTo(40, -14, 52, -12); ctx.quadraticCurveTo(68, -12, 74, -7); ctx.quadraticCurveTo(76, -2, 70, 0); ctx.quadraticCurveTo(50, 6, 30, 8); ctx.lineTo(0, 8); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(30, -10); ctx.quadraticCurveTo(34, -22, 42, -26); ctx.quadraticCurveTo(46, -24, 44, -18); ctx.quadraticCurveTo(40, -14, 40, -12); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(52, -6); ctx.lineTo(70, -5); ctx.moveTo(50, -1); ctx.lineTo(66, 0); ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
    } else {
      const w = r * .6, h = r * .78, x0 = cx - w / 2, y0 = by - h;
      ctx.fillStyle = '#4A2E1C'; ctx.beginPath(); ctx.moveTo(x0, by); ctx.lineTo(x0, y0 + w / 2); ctx.arc(cx, y0 + w / 2, w / 2, PI, 0); ctx.lineTo(x0 + w, by); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.strokeStyle = 'rgba(20,12,8,.6)'; ctx.lineWidth = 2; for (let k = 1; k < 3; k++) { ctx.beginPath(); ctx.moveTo(x0 + w * k / 3, y0 + 10); ctx.lineTo(x0 + w * k / 3, by - 4); ctx.stroke(); }
      ctx.fillStyle = SK.gold; ctx.beginPath(); ctx.arc(x0 + w * .8, by - h * .45, 4, 0, TAU); ctx.fill();
    }
    ctx.restore();
  }
  // P027 · geniş · C10 · Öğrenciler ve Epiktetos; duvarda iki yarım daire: elinde olan / olmayan (yazısız simge: açık el ve kapalı kapı)
  //   C10@hapse: 'zorba' güler, oyun biter (yerine döner) · (ara) C10@bedenimi: Epiktetos eli açılır · (ara) C10@dersin: lünetler belirir
  //   (ara) C10@elinde: el lüneti ısınır · (ara) C10@olmayanı: kapı lüneti kararır · C10@ayırmak: iki el ayrı: biri açık, biri bırakır (taş düşer)
  plan('P027', (ctx, st) => {
    const t = st.t, tH = PE('P027', 0), tA = PE('P027', 1), tBe = Wd('C10', 'bedenimi'), tD = Wd('C10', 'dersin'), tEl = Wd('C10', 'elinde'), tOl = Wd('C10', 'olmayanı');
    S1.cam(ctx, lerp(980, 960, E.sine(st.p)), 520, lerp(.9, .97, E.sine(ramp(t, tD, st.end))));
    S1.vaseRoom(ctx, t, { lamp: [250, FL - 6, 1.6], win: false });
    lunette(ctx, 820, 330, 120, 'el', ramp(t, tD - .1, tD + .9, E.out2), ramp(t, tEl - .1, tEl + .5, E.io2));
    lunette(ctx, 1180, 330, 120, 'kapı', ramp(t, tD + .25, tD + 1.15, E.out2), ramp(t, tOl - .1, tOl + .5, E.io2));
    bench(ctx, t, 1400, 5.6);
    // 'zorba' genç: 'hapse'de güler, oyun biter: döner ve sıraya doğru yürür
    const L = ramp(t, tH - .1, tH + .3, E.out2) * (1 - ramp(t, tH + 1.6, tH + 2.4, E.io2));
    const go = ramp(t, tH + .9, tH + 2.6, E.lin), tk = t > tH + 2.8 ? -S1.turnK(t, tH + 2.8, .3) : S1.turnK(t, tH + .6, .3), gx = lerp(1000, 1180, E.io2(go));
    ctx.save(); S1.flipAt(ctx, gx, tk);
    walkScene(ctx, null, gx, 6.0, t, -1, { noCam: true, ground: groundOf(() => FL), sty: STY_EPK, lk: S1.genc(1), stand: go > 0 && go < 1 ? 0 : 1, lean: .03 + L * .05 * Math.sin(t * 16), dist: -gx * (tk < 0 ? -1 : 1), smile: L * .75,
      p: { mouthOpen: L * .25, head: -.1 * L, shN: .05, elN: .3, handN: 'flat', handF: 'flat' } });
    ctx.restore();
    // Epiktetos ayakta (değnek yanındaki tabureye dayalı): 'bedenimi'nde eli açılır; 'ayırmak'ta iki el ayrı tutulur
    const s = 6.4, ex = 520, op = ramp(t, tBe - .2, tBe + .5, E.io2), sp = ramp(t, tA - .25, tA + .5, E.io2);
    stool(ctx, ex - 150, FL, 130, 27 * 5.8 - 10);
    S1.stick(ctx, [ex - 190, FL - 4], [ex - 120, FL - 420]);
    const f = epkStand(ex, FL, s, 1, { handN: op > .5 ? 'open' : 'flat', handF: sp > .6 ? 'open' : 'fist', mouthOpen: S1.talk(t, st.at, Se('C10')) });
    { const { J, p } = S1.jp(ctx, f), sh = p(J.shoulder), hip = p(J.hip);
      f.ik.hN = lerp2(lerp2([hip[0] + 4 * s, hip[1] - 4 * s], [sh[0] + 22 * s, sh[1] + 6 * s], op), [sh[0] + 25 * s, sh[1] + 4 * s], sp);
      f.ik.hF = lerp2([hip[0] + 1 * s, hip[1] + 5 * s], [hip[0] - 9 * s, hip[1] + 1 * s], sp); }
    figure(ctx, f);
    // bırakılan taş (küçük çakıl): uzak elden düşer
    if (t > tA + .35) { const { J, p } = S1.jp(ctx, f), w = p(J.AF.wr), u = t - (tA + .35), y = Math.min(FL - 8, w[1] + 8 + 900 * u * u);
      ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(w[0] - 4, y, 9, 7, .3, 0, TAU); ctx.fill(); ctx.stroke(); }
    S1.post(ctx);
  }, S1.O());
})();
