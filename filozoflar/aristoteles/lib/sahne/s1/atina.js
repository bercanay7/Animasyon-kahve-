// ATINA seti, SAHİP-1: P007, P012, P014. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Bu dosya ayrıca SAHİP-1'in ortak yardımcılarını tanımlar (window.S1): kamera anahtarları, koşu yolu,
// kuryenin eli (courierHand'in konumlanabilir kopyası), lekythos Sokrates görünüşü, kylix (sokrates/lib/sok.js'ten), kalkan, kese.
// Yardımcılar yükleme anında değil yalnız çizimde kullanılır (s1 dosyalarının sırası önemsiz).
'use strict';
(() => {
  const S1 = window.S1 = window.S1 || {};

  // ── kamera: anahtar kareler [[t, fx, fy, z], ...] (t film zamanı, sözcük çapasından); bölümler arası yumuşak ──
  S1.camK = (ctx, K, t, e = E.sine) => {
    baseT(ctx);
    let a = K[0], b = K[0], u = 0;
    if (t >= K[K.length - 1][0]) a = b = K[K.length - 1];
    else if (t > K[0][0]) for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; u = (t - a[0]) / (b[0] - a[0]); break; }
    const k = e(clamp(u));
    camAt(ctx, lerp(a[1], b[1], k), lerp(a[2], b[2], k), lerp(a[3], b[3], k));
  };
  // ── koşu yolu (araclar/hareket 'kos', yetişkin bacağı 23+23); walkerFig ile çizilir ──
  S1.run = o => HAREKET.yuruyusYolu(HAREKET.yuruyus({ tip: 'kos', uyluk: 23, baldir: 23, bilekY: 118.4 }), { t0: o.t0, t1: o.t1, x0: o.x0, yon: o.dir, olcek: o.s * 45 / 46, go: o.go });
  // yürüyüş/koşu yolunu belli bir anda belli bir x'e oturtan sarmalayıcı (yol x0 = 0 ile kurulur, fark eklenir)
  S1.pinned = (mk, tPin, xPin) => { const y = mk(0), off = xPin - y(tPin).x; return t => { const st = y(t); return { ...st, x: st.x + off }; }; };
  // önbellek: plan başına bir kez kurulur (yol örnekleri pahalı)
  const CACHE = {};
  S1.once = (key, f) => (CACHE[key] && CACHE[key].k === key ? CACHE[key].v : (CACHE[key] = { k: key, v: f() }).v);

  // ── kuryenin eli (lib/ari.js courierHand'in konumlanabilir kopyası): (x, y) dünya noktası, ang dönüş, k ölçek. o: {sl, sld (yen ve manşet)} ──
  // El serinin kil tonunda, koyu dış konturlu; kol kuryenin koyu lacivert-gri yeni (zorunlu kural 1: siyah uzuv yok).
  S1.hand = (ctx, x, y, ang, k = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(k, k);
    const SL = o.sl || '#3B4352', SLD = o.sld || '#262C38', CL = SK.clay, INK = SK.ink;
    const fs = (fill, lw = 3) => { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw / k; ctx.stroke(); };
    ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    ctx.beginPath(); spline(ctx, [[-1100, -150], [-700, -96], [-250, -50], [-150, -40], [-150, 92], [-260, 98], [-700, 86], [-1100, 40]], true, .5); fs(SL);
    ctx.strokeStyle = o.foldCol || 'rgba(160,175,195,.35)'; ctx.lineWidth = 2.5 / k;
    for (const [x0, y0, x1, y1] of [[-900, -100, -560, -40], [-760, 70, -420, 40], [-520, -60, -300, -20], [-430, 76, -250, 60]]) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + 10, x1, y1); ctx.stroke(); }
    ctx.beginPath(); spline(ctx, [[-170, -28], [-120, -26], [-70, -40], [-32, -46], [-30, 76], [-72, 92], [-120, 84], [-170, 80]], true, .6); fs(CL);
    ctx.beginPath(); ctx.roundRect(-196, -48, 56, 146, 14); fs(SLD);
    for (let i = 0; i < 4; i++) { const yy = -40 + i * 23, L = 46 - Math.abs(i - 1.2) * 3;
      ctx.beginPath(); ctx.moveTo(-40, yy - 11); ctx.quadraticCurveTo(-40 + L * .6, yy - 13, -40 + L, yy - 7); ctx.quadraticCurveTo(-40 + L + 7, yy + 1, -40 + L - 1, yy + 10); ctx.quadraticCurveTo(-40 + L * .5, yy + 13, -40, yy + 12); ctx.closePath(); fs(CL, 2.6); }
    ctx.strokeStyle = INK; ctx.lineWidth = 1.8 / k; for (let i = 0; i < 4; i++) { const yy = -40 + i * 23; ctx.beginPath(); ctx.moveTo(-10 - i * 2, yy - 4); ctx.lineTo(-7 - i * 2, yy + 4); ctx.stroke(); }
    ctx.restore();
  };
  // sarılı rulo ucu (dikey silindir; papyrusSheet'teki gibi): merkez (x, y), yükseklik h
  S1.roller = (ctx, x, y, h, o = {}) => {
    ctx.save(); ctx.translate(x, y); if (o.ang) ctx.rotate(o.ang);
    ctx.fillStyle = SK.papyrusD; ctx.strokeStyle = SK.sepia; ctx.lineWidth = o.lw || 3;
    const w = o.w || 50; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2 - 16, w, h + 32, w * .4); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.5)'; ctx.lineWidth = 1.6; for (const dx of [-.32, -.06, .18]) { ctx.beginPath(); ctx.moveTo(dx * w, -h / 2 - 10); ctx.lineTo(dx * w, h / 2 + 10); ctx.stroke(); }
    ctx.restore();
  };

  // ── lekythos Sokrates (beyaz zemin: STY_LEK; Sokrates bölümünün LK_SOK'u, soluk mavi-gri khiton, soluk kırmızı himation) ──
  // koltuk altında rulo (f.preArm; yakın kol üstünden geçer): göğüs-koltuk altı hizasında eğik, uç yukarı ve geriye.
  // Elde kalça hizasında öne uzanan yatay rulo fallik okunuyordu (Epiktetos K4 listesi; tur 3, durdurucu)
  S1.underRoll = (G, J) => {
    const R = q => rot(q, J.T), a = R([6.4, -15.6]), b = R([-10.4, -29.6]), d = [b[0] - a[0], b[1] - a[1]], L = Math.hypot(...d), u = [d[0] / L, d[1] / L], n = [-u[1] * 1.25, u[0] * 1.25];
    G.part(c => { c.moveTo(a[0] + n[0], a[1] + n[1]); c.lineTo(b[0] + n[0], b[1] + n[1]); c.lineTo(b[0] - n[0], b[1] - n[1]); c.lineTo(a[0] - n[0], a[1] - n[1]); c.closePath(); }, { fill: SK.papyrus, cutW: .3 });
    G.part(c => c.ellipse(b[0], b[1], 1.3, 1.3, 0, 0, TAU), { fill: SK.papyrusD, cutW: .25 });
    if (G.pass === 'fig') G.paint(c => { c.moveTo(a[0] + u[0] * 2, a[1] + u[1] * 2); c.lineTo(b[0] - u[0] * 1.5, b[1] - u[1] * 1.5); }, SK.papyrusD, .25, false);
  };
  // göğüste dik rulo (SAHİP-2 s2/atina.js K.rollUp kopyası): bilek yerelinde ön kol ekseni boyunca; K.chest pozuyla (shN .25, elN 2.6, fist) göğüs önünde dik durur
  S1.chest = { shN: .25, elN: 2.6, handN: 'fist' };
  S1.rollUp = G => { G.part(c => c.roundRect(-1.4, -12, 2.8, 15, 1.2), { fill: SK.papyrus, cutW: .3 }); G.paint(c => { c.moveTo(0, -11.6); c.lineTo(0, 2.6); }, SK.papyrusD, .2, false); };
  S1.LK_SOK_W = { rf: true, smooth: true, noBand: true, beard: 'full', old: true, hairCol: '#4A3A32', hairPts: HAIR_BALD, bald: true, noCurls: true, snub: true, garment: 'robe', himation: true, robeCol: '#AEB6B2', himCol: '#C98E72', noHemBand: true, noBelt: true };
  S1.LEK_INK = '#4A3020';
  // kylix (sokrates/lib/sok.js'ten kopya): çok sığ geniş çanak, kısa ayak, iki yatay kulp; donuk kil, iç yüz siyah sır. Metal parlaması ve hale yok.
  // o.tilt: hafif yukarıdan bakış (iç yüz görünür: kupa ya da tava değil, kâse okunur); o.warm 0..1: 'hafifçe parlar' (gövde rengi bir ton açılır; ışık halkası yok)
  S1.kylix = (ctx, x, y, w, o = {}) => {
    const KY = { body: o.warm ? mixCol('#E07E40', '#F0A262', o.warm) : '#E07E40', low: '#C96A33', glaze: '#120A07', line: '#1C0E08' };
    const k = w / 200, ln = 2.2 / k, ry = 5 + 13 * (o.tilt || 0);
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    for (const sg of [-1, 1]) {
      const path = () => { ctx.beginPath(); ctx.moveTo(sg * 86, -30); ctx.bezierCurveTo(sg * 112, -28, sg * 134, -30, sg * 128, -42); ctx.bezierCurveTo(sg * 124, -48, sg * 104, -44, sg * 92, -38); };
      path(); ctx.strokeStyle = KY.line; ctx.lineWidth = 11; ctx.stroke(); path(); ctx.strokeStyle = KY.body; ctx.lineWidth = 7; ctx.stroke();
    }
    ctx.fillStyle = KY.body; ctx.beginPath(); ctx.moveTo(-16, -14); ctx.lineTo(16, -14); ctx.lineTo(13, 2); ctx.quadraticCurveTo(40, 6, 46, 14); ctx.lineTo(46, 19); ctx.lineTo(-46, 19); ctx.lineTo(-46, 14); ctx.quadraticCurveTo(-40, 6, -13, 2); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = KY.line; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = KY.glaze; ctx.fillRect(-15, -10, 30, 7);
    ctx.strokeStyle = KY.glaze; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-40, 12); ctx.quadraticCurveTo(0, 8, 40, 12); ctx.stroke();
    const bowl = () => { ctx.beginPath(); ctx.moveTo(-102, -46); ctx.quadraticCurveTo(-96, -18, -16, -14); ctx.lineTo(16, -14); ctx.quadraticCurveTo(96, -18, 102, -46); ctx.closePath(); };
    bowl(); ctx.fillStyle = KY.body; ctx.fill();
    ctx.save(); bowl(); ctx.clip(); ctx.fillStyle = KY.low; ctx.beginPath(); ctx.ellipse(0, -10, 96, 16, 0, 0, TAU); ctx.fill(); ctx.restore();
    bowl(); ctx.strokeStyle = KY.line; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = KY.glaze; ctx.beginPath(); ctx.ellipse(0, -46, 102, ry, 0, 0, TAU); ctx.fill();
    ctx.restore();
  };
  // kese (Roma maaşı): ağzı bağlı küçük deri torba; (x, y) dip ortası
  S1.purse = (ctx, x, y, r, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.lineJoin = 'round';
    ctx.fillStyle = o.col || '#8A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4;
    ctx.beginPath(); spline(ctx, [[-r * .35, -r * 1.55], [r * .35, -r * 1.55], [r * .9, -r * .9], [r * 1.05, -r * .3], [r * .7, 0], [-r * .7, 0], [-r * 1.05, -r * .3], [-r * .9, -r * .9]], true, .8); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = '#3A2012'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-r * .45, -r * 1.25); ctx.quadraticCurveTo(0, -r * 1.05, r * .45, -r * 1.25); ctx.stroke();
    ctx.restore();
  };
  // kalkan (aspis): düz kil yüz, koyu kenar ve ince iç halka; amblem yok (simge okunmasın). (x, y) merkez, r yarıçap
  S1.shield = (ctx, x, y, r, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(o.sx ?? 1, 1);
    ctx.fillStyle = o.col || '#B86A3E'; ctx.strokeStyle = SK.ink; ctx.lineWidth = Math.max(1.6, r * .07);
    ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.55)'; ctx.lineWidth = Math.max(1, r * .05); ctx.beginPath(); ctx.arc(0, 0, r * .82, 0, TAU); ctx.stroke();
    ctx.restore();
  };
  // adsız Atinalılar (sırasız kalabalık): saç, sakal ve himation tonu ayrışır
  S1.LK_ATH = i => ({ rf: true, smooth: true, noBand: true, noInner: true, noCurls: true, garment: 'robe', himation: true, noHemBand: true, noBelt: true,
    beard: [null, 'short', 'long', 'short', null, 'long'][i % 6], beardPts: i % 6 === 1 ? BEARD_ARI : null, old: i % 6 === 2 || i % 6 === 5, hair: 'nape',
    hairPts: [HAIR_MOD, HAIR_RF_N, HAIR_RF_N, HAIR_MOD, HAIR_RF_N, HAIR_RF_N][i % 6], hairCol: i % 6 === 5 ? '#4A3E36' : undefined,
    robeCol: ['#9A5230', '#B26A40', '#A85A33', '#B0643A', '#9E5634', '#A86038'][i % 6], himCol: ['#7A3A1E', '#3E2016', '#5E2C18', '#6A3018', '#4A2414', '#704026'][i % 6], jaw: !(i % 6 === 2 || i % 6 === 5) });
  S1.LK_ULAK = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_MOD, noCurls: true, garment: 'short', khiton: { col: '#6A3018', edge: 1.1 }, noBelt: true, noHemBand: true, jaw: false }; // jaw yok: çene çizgisi profilde gülümseme okunuyordu (ölüm haberi)
  // ayakta duran figür (ayaklar gy'de, iki ayak yerde)
  S1.stand = (x, gy, s, dir, lk, p = {}, o = {}) => ({ x, y: gy - 3 - 44.2 * s, s, dir, sty: o.sty || STY_ARI, lk, seed: o.seed ?? 11, idle: o.idle ?? .6, noFarArm: o.noFarArm, hold: o.hold,
    p: { handN: 'flat', handF: 'flat', shN: .05, elN: .2, shF: -.05, elF: .2, mouthFlat: true, ...p },
    ik: { fN: [x + 4 * s * dir, gy - 3, 0], fF: [x - 4 * s * dir, gy - 3, 0], ...(o.ik || {}) } });

  // ══════════ P007 · orta · B01 · Agora: ulak koşarak gelir, kalabalık ona döner ══════════
  //   B01@ulak: ulak kadraja girer, kalabalığın başları döner (ara eylem; başla 'öldü' arası 5,4 sn idi)
  //   B01@öldü: ulak durur, kalabalık dalgalanır (öndekinden arkadakine gecikmeli geri çekilme)
  //   yazı: MÖ 323 (planlar.json 'yazi')
  const G7 = 930;
  plan('P007', (ctx, st) => {
    const t = st.t, tU = Wd('B01', 'ulak'), tO = PE('P007', 0), tH = Wd('B01', 'haber');
    S1.camK(ctx, [[st.at, 980, 560, 1.0], [tU, 940, 566, 1.03], [tO, 900, 572, 1.06], [st.end, 896, 574, 1.07]], t);
    skyLight(ctx, 720);
    acropolis(ctx, 1480, 640, .95);
    ctx.fillStyle = '#D8BA90'; ctx.fillRect(-400, 640, 2800, 120);
    stoa(ctx, -420, 860, 690, 330, 52, 7); // agoranın stoası (solda, arka düzlem)
    ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, 702, 2800, 600);
    ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, 702); ctx.lineTo(2400, 702); ctx.stroke();
    const rs = rng(77); ctx.fillStyle = 'rgba(122,58,34,.18)'; for (let k = 0; k < 60; k++) { ctx.beginPath(); ctx.ellipse(-200 + rs() * 2400, 720 + rs() * 330, 4 + rs() * 6, 2 + rs() * 2, 0, 0, TAU); ctx.fill(); }
    const s = 4.2;
    // kalabalık (sırasız): derinlik, aralık ve bakış farklı; biri arkada yürür. [lk, x, dy, k, dir, seed, ad]
    const W = S1.once('P007w' + st.at, () => ({
      walker: S1.pinned(x0 => yurur({ t0: st.at - 1, t1: st.end + 1, x0, dir: 1, s: s * .68, go: t2 => 1 - ramp(t2, tU + .1, tU + .7, E.io2) }), st.at, 520),
      ulak: S1.pinned(x0 => S1.run({ t0: st.at - 1, t1: st.end + 1, x0, dir: 1, s, go: t2 => 1 - ramp(t2, tO - .55, tO + .05, E.io2) }), tO + .3, 700),
    }));
    // iki kişi karşılıklı konuşur (biri sağa, biri sola bakar), biri önde ve büyük, biri arkada ve küçük, biri sırtı dönük: kuyruk/saf okunmasın
    const crowd = [
      { i: 0, x: 1040, dy: -30, k: .96, dir: 1, seed: 71, turn: .18, back: true },
      { i: 1, x: 1250, dy: -150, k: .74, dir: -1, seed: 72, turn: 0 },
      { i: 2, x: 1500, dy: 70, k: 1.13, dir: -1, seed: 73, turn: .08 },
      { i: 3, x: 1690, dy: -96, k: .82, dir: 1, seed: 74, turn: .36, back: true },
      { i: 5, x: 1890, dy: 0, k: 1.0, dir: -1, seed: 75, turn: .26 },
    ];
    const figs = [];
    // arkada yürüyen (soldan sağa; 'ulak'ta durup geriye bakar)
    { const y = W.walker(t), dyw = -190; figs.push({ dy: dyw, f: walkerFig(y, G7 + dyw, s * .68, 1, { sty: STY_ARI, lk: S1.LK_ATH(4), seed: 76, idle: .4, p: { headBack: t > tU + .35, headBackA: .12 } }) }); }
    for (const c of crowd) {
      const look = ramp(t, tU + .2 + c.turn, tU + .6 + c.turn, E.io2);
      const dly = Math.abs(c.x - 700) / 1100, rip = settle(t, tO + .05 + dly, .13, 2.2, 3.2) + .06 * ramp(t, tO + dly, tO + dly + .4, E.io2);
      const talk = t < tU ? Math.max(0, Math.sin(t * 6.3 + c.seed) * Math.sin(t * 1.9 + c.i)) * .3 : 0;
      const p = { torso: -rip * (c.dir === -1 ? 1 : .6), neck: c.dir === -1 ? -.05 + .08 * look : .02, head: .03, mouthOpen: talk, mouthFlat: !talk,
        headBack: !!c.back && look > .5, headBackA: .12, shN: .05 + .05 * look, elN: .25 + .35 * look * (c.i % 2), handN: 'flat' };
      figs.push({ dy: c.dy, f: S1.stand(c.x, G7 + c.dy, s * c.k, c.dir, S1.LK_ATH(c.i), p, { seed: c.seed, idle: .55 }) });
    }
    // ulak: koşar, 'öldü'de durur; kollar koşuda bükük, durunca iner
    { const y = W.ulak(t), u = ((y.faz % 1) + 1) % 1, g = clamp(y.go), sw = Math.cos(TAU * u) * .75 * g;
      const pant = (1 - g) * ramp(t, tO, tO + .3) * Math.max(0, Math.sin(t * 9)) * .4;
      figs.push({ dy: 40, f: walkerFig(y, G7 + 40, s * 1.02, 1, { sty: STY_ARI, lk: S1.LK_ULAK, seed: 79, idle: .3,
        p: { torso: .05 + .14 * g, neck: -.04 * g, shN: -sw, elN: lerp(.3, 1.45, g), shF: sw, elF: lerp(.3, 1.45, g), handN: g > .4 ? 'fist' : 'flat', handF: g > .4 ? 'fist' : 'flat', mouthOpen: pant, mouthFlat: pant < .02 } }) }); }
    figs.sort((a, b) => a.dy - b.dy).forEach(o => figure(ctx, o.f));
  }, { over: (ctx, st) => etiket(ctx, PL('P007').yazi, 120, 150, st.lt, 4.2, { align: 'left', px: 48 }), mb: 4 });

  // ══════════ P012 · geniş · B06 · Pnyx'te toplanan halk, kalkanlar dağıtılır ══════════
  //   plan başından: dağıtıcı yığından bir kalkanı öndeki adama verir ('öldü'de eline geçer)
  //   B06@savaşa: kalkanlar kalkar (yere dayalı kalkanlar göğüs hizasına; kol omuzdan yukarı kalkmaz, kalkan başın arkasına geçmez)
  const G12 = 860;
  plan('P012', (ctx, st) => {
    const t = st.t, tS = PE('P012', 0), tO = Wd('B06', 'öldü');
    S1.camK(ctx, [[st.at, 960, 520, .98], [tS, 990, 530, 1.03], [st.end + .3, 1000, 534, 1.05]], t);
    skyLight(ctx, 600);
    acropolis(ctx, 1500, 560, 1.15);
    ctx.fillStyle = '#DCC09A'; ctx.fillRect(-400, 560, 2800, 120);
    // Pnyx sırtı: kalabalığın durduğu yamaç (açık toprak, kaya katmanları)
    ctx.fillStyle = '#D6B488'; ctx.beginPath(); ctx.moveTo(-400, 640); ctx.quadraticCurveTo(500, 600, 1200, 650); ctx.quadraticCurveTo(1800, 690, 2400, 660); ctx.lineTo(2400, 1500); ctx.lineTo(-400, 1500); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, 640); ctx.quadraticCurveTo(500, 600, 1200, 650); ctx.quadraticCurveTo(1800, 690, 2400, 660); ctx.stroke();
    ctx.strokeStyle = 'rgba(122,58,34,.16)'; ctx.lineWidth = 2; for (const [y0, sd] of [[700, 1], [770, 2]]) { ctx.beginPath(); for (let x = -300; x <= 2300; x += 60) ctx.lineTo(x, y0 + 10 * noise1(x * .004, sd)); ctx.stroke(); }
    const rs = rng(12); ctx.fillStyle = 'rgba(122,58,34,.18)'; for (let k = 0; k < 70; k++) { ctx.beginPath(); ctx.ellipse(-200 + rs() * 2400, 680 + rs() * 380, 3 + rs() * 6, 1.6 + rs() * 2, 0, 0, TAU); ctx.fill(); }
    const s = 2.5, R = 17; // kalkan yarıçapı (figür birimi)
    const lift = (i) => ramp(t, tS - .15 + (i % 5) * .09, tS + .55 + (i % 5) * .09, E.io2);
    // [i (görünüş), x, dy, k, dir, kalkanlı mı, seed]
    const P = [
      [1, 300, -70, .9, 1, 1, 21], [3, 560, -40, .93, 1, 1, 22], [5, 1240, -60, .9, -1, 1, 24],
      [4, 1700, -48, .92, -1, 1, 26],
      [3, 180, 40, 1.04, 1, 1, 28], [0, 470, 70, 1.08, 1, 0, 29], [2, 1330, 30, 1.03, -1, 1, 30], [5, 1560, 72, 1.06, -1, 1, 31], [4, 1880, 44, 1.02, -1, 1, 32],
    ];
    const items = [];
    P.forEach(([lk, x, dy, k, dir, sh, seed], n) => {
      const sk = s * k, gy = G12 + dy, L = sh ? lift(n) : 0;
      const f = S1.stand(x, gy, sk, dir, S1.LK_ATH(lk), { neck: (n % 3 - 1) * .05, head: (n % 2) * .04, shN: .1 + .15 * L, elN: .3 + 1.1 * L, handN: 'fist' }, { seed, idle: .6 });
      items.push({ dy, draw: () => {
        figure(ctx, f);
        if (sh) { const cx = x + dir * lerp(9, 8, L) * sk, cy = lerp(gy - R * sk, gy - 20 * sk - 44.2 * sk * 0 - 0, L); // yere dayalı → göğüs hizası (merkez kalçanın 20 birim üstü, üst kenar omuz altı)
          const hipY = gy - 3 - 44.2 * sk; S1.shield(ctx, cx, lerp(gy - R * sk + 2, hipY - 14 * sk, L), R * sk, { sx: lerp(.42, .62, L) }); }
      } });
    });
    // dağıtıcı ve kalkan yığını (ortada); plan başından bir kalkanı öndeki adama uzatır ('öldü'de verir)
    const sx = 960, sgy = G12 + 10, give = ramp(t, st.at, tO, E.io2), back = ramp(t, tO + .2, tO + 1.0, E.io2);
    items.push({ dy: 10, draw: () => {
      for (let k = 0; k < 5; k++) S1.shield(ctx, sx + 70 - k * 12, sgy - 18 * s * .9 - k * 3, R * s * .9, { sx: .38, col: k % 2 ? '#B86A3E' : '#AE6238' });
      const hand = lerp2([sx + 20, sgy - 30 * s], [sx + 150, sgy - 22 * s], give * (1 - back));
      const fD = S1.stand(sx - 40, sgy, s * 1.02, 1, S1.LK_ATH(2), { torso: .28 - .12 * give, neck: .1, handN: 'fist' }, { seed: 33, ik: { hN: hand } });
      figure(ctx, fD);
      if (back < .5) S1.shield(ctx, hand[0] + 12, hand[1] + 6, R * s * .9, { sx: .4 });
    } });
    items.push({ dy: 14, draw: () => { // kalkanı alan adam (yığının sağında, dağıtıcıya bakar)
      const x = sx + 240, gy = G12 + 14, sk = s * 1.02, got = ramp(t, tO - .1, tO + .3, E.io2), L = lift(3);
      const hipY = gy - 3 - 44.2 * sk;
      figure(ctx, S1.stand(x, gy, sk, -1, S1.LK_ATH(1), { shN: .1 + .35 * got * (1 - L), elN: .3 + .9 * got, handN: 'fist' }, { seed: 34 }));
      if (back >= .5) S1.shield(ctx, x - 8 * sk, lerp(gy - R * sk * .9 - 10, hipY - 14 * sk, L), R * sk * .9, { sx: lerp(.42, .62, L) });
    } });
    items.sort((a, b) => a.dy - b.dy).forEach(o => o.draw());
  }, { mb: 4 });

  // ══════════ P014 · yakın · B08 · Rahip (uzun düz asa, örtülü baş) mahkeme önünde tablete suçlamayı kazır ══════════
  //   plan başından kalem ikinci satırı kazır; B08@suçluyor: kalem son çizgiyi çeker (ΑΣΕΒΕΙΑΣ'ın son harfi)
  //   Tablet yazısı DL V.8 (kaynak/diogenes_laertios_V_1-35_grc.txt satır 51: "Ἀριστοτέλην ἀσεβείας"), aksansız büyük harf.
  //   Asa düz, ucunda yalnız küçük topuz (haç ya da simge yok); arkasında yatay mimari çizgi asanın ucunu kesmez (haç okunmasın).
  // Rahip (koordinatör kararı, durdurucu simge düzeltmesi): kukuleta yok (kukuletalı baş + uzun asa 'ölüm meleği' okunabiliyordu). Başı açık, kır kısa saç ve kısa sakal,
  // alında krem şerit (strophion; kırmızı değil: yara/kan okunmasın), uzun ama açık renkli giysi (krem himation, açık kil khiton). Asa kısa ve düz, topuzsuz.
  const LK_RAH = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, old: true, hairCol: '#6A5C52', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true,
    garment: 'robe', himation: true, robeCol: '#D9B48A', himCol: '#EADBB8', noHemBand: true, noBelt: true };
  S1.LK_RAH = LK_RAH;
  // rahibin alın şeridi (strophion; f.extra olarak): krem şerit saçın içinde, alından enseye
  S1.rahipSerit = (G, J) => {
    G.at(J.neckT, J.headA, () => G.paint(c => { c.moveTo(4.8, -9.4); c.quadraticCurveTo(-.6, -11.0, -6.6, -8.2); }, '#EADBB8', .9, false));
    G.at(J.neckT, J.headA, () => G.paint(c => { c.moveTo(4.8, -9.4); c.quadraticCurveTo(-.6, -11.0, -6.6, -8.2); }, '#7A5A40', .18, false));
  };
  // rahip figürü: S1.rahipFig(x, y, s, dir, p, ik) → figure() tanımı (pelvis x, y; p ve ik isteğe bağlı). Asa ayrı: S1.rahipAsa(ctx, x, yTop, yBot)
  S1.rahipFig = (x, y, s, dir = 1, p = {}, ik = {}) => ({ x, y, s, dir, sty: STY_ARI, lk: LK_RAH, seed: 44, idle: .35, extra: S1.rahipSerit,
    p: { handN: 'fist', handF: 'fist', mouthFlat: true, ...p }, ik: { fN: [x + 4 * s * dir, y + 44 * s, 0], fF: [x - 4 * s * dir, y + 44 * s, 0], ...ik } });
  // kısa düz asa (baston boyu), topuzsuz: dikey çizgi yTop → yBot
  S1.rahipAsa = (ctx, x, yTop, yBot) => { ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 15; ctx.beginPath(); ctx.moveTo(x, yTop); ctx.lineTo(x, yBot); ctx.stroke(); ctx.strokeStyle = '#8A5A36'; ctx.lineWidth = 9; ctx.stroke(); ctx.restore(); };
  const T14 = { L1: 'ΑΡΙΣΤΟΤΕΛΗΝ', L2: 'ΑΣΕΒΕΙΑΣ', cx: 1335, cy: 770, w: 430, h: 220, ang: -.03, h1: 30 };
  plan('P014', (ctx, st) => {
    const t = st.t, tS = PE('P014', 0), tK = Wd('B08', 'kıdemli'), tT = Wd('B08', 'tanrılara');
    S1.camK(ctx, [[st.at, 1040, 580, 1.0], [tT, 1080, 590, 1.04], [st.end, 1110, 596, 1.07]], t);
    lightGround(ctx, { x: 1100, y: 420, r: 1400 });
    // mahkeme binası (arka): duvar + sütunlar; arşitrav y < 190, asanın ucu (y 262) onun altında kalır
    ctx.fillStyle = '#DCC6A0'; ctx.fillRect(-400, 150, 2800, 900);
    for (const x of [180, 640, 1600, 2060]) stoaColumn(ctx, x, 160, 1000, 120);
    ctx.fillStyle = ST.stone; ctx.fillRect(-400, 80, 2800, 80); ctx.strokeStyle = ST.line; ctx.lineWidth = 3; ctx.strokeRect(-400, 80, 2800, 80);
    ctx.fillStyle = 'rgba(122,82,52,.12)'; ctx.fillRect(-400, 940, 2800, 200);
    // yazı: ikinci satır harf harf kazınır (dipinto p); son harf 'suçluyor'un sonunda biter
    const pr = clamp((t - (st.at - .8)) / (tS + .3 - (st.at - .8)));
    const s = 13, hipX = 960, hipY = 1000, h = T14.h1, ls = .22, lx0 = -T14.w / 2 + 34;
    const gl = [...T14.L2].map(c => DIP[c][0]), nL = gl.length, q = pr * nL; let ex = 0;
    for (let i = 0; i < nL; i++) { if (q <= i) break; ex += Math.min(1, q - i) * gl[i] * h + (q - i >= 1 ? ls * h : 0); }
    const lift = pr >= 1 ? ramp(t, tS + .35, tS + .9, E.io2) : 0, wob = pr < 1 ? Math.sin(t * 23) * 3 : 0;
    const lp = [lx0 + ex, 34 + wob * .4], tip = [T14.cx + lp[0] * Math.cos(T14.ang) - lp[1] * Math.sin(T14.ang) + 60 * lift, T14.cy + lp[0] * Math.sin(T14.ang) + lp[1] * Math.cos(T14.ang) + 150 * lift]; // bitince el tabletin altına iner, yazı açıkta kalır
    // ayak (sehpa) ve tablet: ahşap çerçeve, koyu mum; harfler mumda açık kazıma
    ctx.save(); ctx.translate(T14.cx, T14.cy); ctx.rotate(T14.ang);
    ctx.fillStyle = '#7A4A2C'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    ctx.fillRect(-24, T14.h / 2, 48, 400); ctx.strokeRect(-24, T14.h / 2, 48, 400);
    ctx.fillStyle = '#9A6438'; ctx.fillRect(-T14.w / 2, -T14.h / 2, T14.w, T14.h); ctx.strokeRect(-T14.w / 2, -T14.h / 2, T14.w, T14.h);
    ctx.fillStyle = '#4A2E1C'; ctx.fillRect(-T14.w / 2 + 16, -T14.h / 2 + 14, T14.w - 32, T14.h - 28);
    dipinto(ctx, T14.L1, lx0, -36, h, { col: 'rgba(226,190,140,.9)', align: 'left', w: .1, seed: 14 });
    dipinto(ctx, T14.L2, lx0, 34, h, { col: 'rgba(226,190,140,.9)', align: 'left', w: .1, seed: 15, p: pr });
    ctx.restore();
    // rahip: profil, sağa (tablete) bakar; baş örtülü (himation başın üstünden), uzun sakal; yakın el kalemi tutar (dirsek bükük, el göğüs altında),
    // uzak el yanında sarkar ve asayı tutar (asa sırtın gerisinde dik; başın arkasından geçmez)
    const staffX = hipX - 12 * s, look = ramp(t, tK, tK + .6, E.io2) * (1 - ramp(t, tT, tT + .5, E.io2));
    const f = S1.rahipFig(hipX, hipY, s, 1, { torso: .1, neck: .18 + .05 * Math.sin(pr * PI * 3), head: .14 - .08 * look },
      { hN: [tip[0] - 46, tip[1] + 34], hF: [staffX + 4, hipY - 6 * s] });
    // kısa düz asa (baston boyu): uzak elin biraz üstünden yere; topuz yok, başın yanına çıkmaz
    S1.rahipAsa(ctx, staffX + 4, hipY - 9 * s, 1200);
    const J0 = joints(ctx, f);
    figure(ctx, f);
    // kalem: yumruktan tablete ince koyu çubuk
    const wr = jointPt(ctx, J0.M, J0.J.AN.wr);
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(wr[0] + 2, wr[1] + 8); ctx.lineTo(tip[0], tip[1]); ctx.stroke(); ctx.strokeStyle = '#6A4A30'; ctx.lineWidth = 4.5; ctx.stroke(); ctx.restore();
  }, { mb: 4 });
})();
