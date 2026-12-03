// ATINA seti, SAHİP-2: P029. Bu dosyayı yalnız bu sahip değiştirir.
// Dosyanın başında SAHİP-2'nin ortak takımı (S2K): yalnız s2 dosyaları kullanır; çizim anında çağrıldığı için yükleme sırası önemli değil.
// Kurallar: lib/sahne/KILAVUZ.md. Sabit saniye yok: her olay PE()/Wd() çapasına bağlı; çekim sınırları st.at / st.end.
'use strict';
const S2K = (() => {
  const K = {};
  // kamera: plan boyunca a → b ([fx, fy, z]); e yumuşatma
  K.cam = (ctx, st, a, b, e = E.sine) => { const u = e(clamp(st.p)); camAt(ctx, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)); };
  // planın çekim sınırlarına bağlı önbellek (yürüyüş yolları her karede yeniden kurulmasın)
  const MEMO = new Map();
  K.memo = (key, fn) => { if (!MEMO.has(key)) MEMO.set(key, fn()); return MEMO.get(key); };
  K.yol = (key, o) => K.memo(key, () => yurur(o));
  K.ramp = (t, a, b, e = E.io2) => ramp(t, a, b, e);
  // ---- kişiler ----
  // Hermias (orta yaş): kısa sakal (Aristoteles'inkinden bir ton dolgun, öne hafif çıkık), ense hizasında kahve saç, krem himation (hükümdar; taç yok)
  K.LK_HER = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, beardJut: .45, hair: 'nape', hairPts: HAIR_RF_N, hairCol: '#5E4030', noCurls: true,
    garment: 'robe', himation: true, robeCol: '#B87048', himCol: '#E2D0AA', noHemBand: true, noBelt: true };
  K.PAL_HER = { skin: SK.clay, line: SK.ink, hair: '#8A6244', hairLine: '#C4A07A', eye: '#4A2412' }; // Tur 4: açık kahve (¾ başta Aristoteles'ten ayrışsın)
  // Hermias ¾ baş: ensede uzun açık kahve saç (yüzün arkasında), dolgun yüz (yatay %12), sakal kısa ve yuvarlak (alt kenar kısaltılır)
  K.h34her = (G, J) => G.at(J.neckT, J.headA, () => { G.g.scale(1.12, 1); const P = K.PAL_HER;
    G.part(c => spline(c, [[-1.0, -14.3], [-4.8, -13.4], [-7.0, -10.6], [-7.9, -6.2], [-7.7, -1.0], [-7.0, 2.4], [-6.0, 1.4], [-5.2, 2.8], [-4.4, 1.2], [-4.2, -3.0], [-3.4, -7.4], [-2.2, -11.4]], true, .8), { fill: P.hair, cut: false });
    for (let i = 0; i < 3; i++) G.paint(c => { const x = -6.6 + i * .9; c.moveTo(x, -8 + i); c.quadraticCurveTo(x - .6, -3, x + .2, 1.2); }, P.hairLine, .16, false); // ensede bukle telleri
    head34(G, { pal: P });
    G.part(c => spline(c, [[-1.6, .4], [1.4, 2.6], [4.2, 2.0], [5.8, .2], [6.6, 2.6], [3.0, 4.4], [-1.0, 3.6]], true, .8), { fill: P.skin, cut: false }); // sakalın sivri alt ucu kesilir: kısa, yuvarlak
  });
  // genç Aristoteles (Akademi ve Assos, 30–40 yaş): aynı kısa sakal ve kısa saç, ama koyu (kır değil)
  K.LK_GAR = { ...LK_ARI, old: false, hairCol: '#1C120C', himCol: '#4E2414' };
  K.PAL_GAR = { ...PAL_ARI, hair: '#1C120C', hairLine: '#5A4232' };
  // genç İskender (13–15 yaş): sakalsız, ense hizasında açık kahve bukleler, yuvarlak genç baş
  K.LK_ISK = { rf: true, smooth: true, noBand: true, noInner: true, hair: 'nape', hairPts: HAIR_RF_N, hairCol: '#6A4630', noCurls: true, garment: 'robe', robeCol: '#B8723E', himation: true, himCol: '#7A3A22',
    noHemBand: true, noBelt: true, jaw: true, headS: 1.06 };
  // genç kadın (Hermias'ın yakını): ten serinin kili (beyaz ten yok), saç bandı saçla aynı koyu (kırmızı bant kan çizgisi okunur)
  K.STY_FEM = { ...STY_ARI, white: SK.clay, red: '#2A1A12' };
  K.LK_PYT = { fem: true, rf: true, smooth: true, garment: 'robe', robeCol: '#B0643A', himation: true, himCol: '#7E4A2E', noHemBand: true, noBelt: true };
  // ulak (adsız): kısa iş khitonu, sakalsız
  K.LK_ULK = { ...LK_AZT, khiton: { col: '#8A4628', edge: 1.1 } };
  // ¾ baş kancası
  K.h34 = (pal, o = {}) => (G, J) => G.at(J.neckT, J.headA, () => { if (o.flip) G.g.scale(-1, 1); if (o.wide) G.g.scale(o.wide, 1); head34(G, { pal, ...o }); });
  // oturan figür pozu (kâtip pozu; ayaklar yere basar): x kalça, fl zemin, s ölçek, dir yön
  K.seated = (x, fl, s, dir, f, p = {}) => ({ x, y: fl - 23 * s, s, dir, ...f,
    p: { torso: .12, neck: .1, head: .05, hipN: 1.55, knN: 1.62, hipF: 1.45, knF: 1.55, ankN: 0, ankF: 0, mouthFlat: true, ...p },
    ik: { fN: [x + 21 * s * dir, fl - 3, 0], fF: [x + 17 * s * dir, fl - 3, 0], ...(f.ik || {}) } });
  // ayakta duran figür (bacaklar hafif açık, ayaklar yerde)
  K.standing = (x, fl, s, dir, f, p = {}) => ({ x, y: fl - 45.2 * s, s, dir, ...f, p: { mouthFlat: true, ...p },
    ik: { fN: [x + 3.4 * s * dir, fl - 3, 0], fF: [x - 3.2 * s * dir, fl - 3, 0], ...(f.ik || {}) } });
  // oturan figürde uzun etek örtüsü (kalçadan dize, dizden bileğe): oturan uzun giysili figürde uyluk ve baldır çıplak okunmasın (Sokrates lapDrape dersi, bileğe uzatıldı)
  K.skirt = col => (G, J) => {
    const T = J.T, R = q => rot(q, T), fr = J.LN.knee[0] > J.LF.knee[0] ? J.LN : J.LF, kn = fr.knee, an = fr.ank, hip = J.hip;
    const pts = [R([-9.2, -12]), R([7.6, -12]), R([8.1, -4]), [kn[0] + 1.6, kn[1] - 4.4], [kn[0] + 4.6, kn[1] - 1.2], [kn[0] + 4.9, kn[1] + 6], [an[0] + 4.8, an[1] - 1.6], [an[0] + 1.5, an[1] - .6],
      [an[0] - 5.4, an[1] - .9], [lerp(kn[0], an[0], .45) - 5.6, lerp(kn[1], an[1], .45)], [kn[0] - 4.6, kn[1] + 5], [hip[0] - 4, hip[1] + 5.6], [hip[0] - 9.8, hip[1] + 1]];
    G.part(c => spline(c, pts, true, .7), { fill: col });
    for (let i = 0; i < 3; i++) { const u = (i + .5) / 3, a = [lerp(kn[0] - 3.6, kn[0] + 4.2, u), kn[1] + 3], b = [lerp(an[0] - 4.6, an[0] + 4.2, u), an[1] - 2.2]; G.cut(c => { c.moveTo(...a); c.quadraticCurveTo(lerp(a[0], b[0], .5) + (i % 2 ? .6 : -.6), lerp(a[1], b[1], .5), ...b); }, .26); }
    for (let i = 0; i < 2; i++) { const u = (i + .6) / 2.4, a = lerp2(R([-7, -10]), R([6, -10.4]), u), b = lerp2([hip[0] - 5, hip[1] + 4.8], [kn[0] + 2.4, kn[1] - 3], u); G.cut(c => { c.moveTo(...a); c.quadraticCurveTo(lerp(a[0], b[0], .5) + 1, lerp(a[1], b[1], .5) - .8, ...b); }, .24); }
  };
  // Tur 3 (durdurucu: kalça hizasında öne uzanan yatay rulo fallik okunur): rulo göğüs hizasında, ön kol boyunca dik tutulur; uçlar yukarı ve aşağı, öne değil.
  // K.chest: yakın kolun pozu (ön kol göğse katlanır); K.rollUp: bilek yerelinde ön kol ekseni boyunca rulo
  K.chest = { shN: .25, elN: 2.6, handN: 'fist' };
  K.rollUp = G => { G.part(c => c.roundRect(-1.4, -12, 2.8, 15, 1.2), { fill: SK.papyrus, cutW: .3 }); G.paint(c => { c.moveTo(0, -11.6); c.lineTo(0, 2.6); }, SK.papyrusD, .2, false); };
  // omuz torbası (sopa yok): yakın omuzdan uzak kalçaya çapraz kayış, torba kalçanın arkasında; ip yumuşak
  K.bag = (G, J) => {
    const a = add(J.shoulder, rot([1.6, -1.2], J.T)), b = add(J.hip, rot([-7.6, -4.2], J.T)), m = lerp2(a, b, .5);
    G.paint(c => { c.moveTo(...a); c.quadraticCurveTo(m[0] + 1.2, m[1] + .8, ...b); }, '#6A4A2C', 1.25, false);
    G.paint(c => { c.moveTo(...a); c.quadraticCurveTo(m[0] + 1.2, m[1] + .8, ...b); }, SK.ink, .3, false);
    const c0 = add(b, [-1.2, -.6]);
    G.part(c => spline(c, [[c0[0] - 2.6, c0[1] - 1], [c0[0] + 2.2, c0[1] - 1.4], [c0[0] + 3.8, c0[1] + 3], [c0[0] + 2.8, c0[1] + 7.6], [c0[0] - 2.4, c0[1] + 8], [c0[0] - 4.4, c0[1] + 3.4]], true, .8), { fill: '#B08A5A', cutW: .3 });
    G.paint(c => { c.moveTo(c0[0] - 2.2, c0[1] + .6); c.quadraticCurveTo(c0[0], c0[1] + 1.4, c0[0] + 2.2, c0[1] + .4); }, SK.ink, .26, false);
  };
  // yazısız kapalı rulo (elde) ve açık rulo (dünya koordinatı; satırlar okunmayan fırça çizgisi)
  K.scrollFlat = (ctx, x, y, w, h, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0);
    ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = o.lw || 2.4;
    ctx.fillRect(-w / 2, -h / 2, w, h); ctx.strokeRect(-w / 2, -h / 2, w, h);
    if (o.lines !== false) { ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = Math.max(1.2, h * .025); const n = o.n || 5, r = rng(o.seed || 3);
      for (let i = 0; i < n; i++) { const yy = -h / 2 + h * (i + 1) / (n + 1); let xx = -w / 2 + w * .1; while (xx < w / 2 - w * .12) { const L = w * (.05 + r() * .1); ctx.beginPath(); ctx.moveTo(xx, yy); ctx.lineTo(Math.min(xx + L, w / 2 - w * .1), yy); ctx.stroke(); xx += L + w * .03; } } }
    ctx.fillStyle = SK.papyrusD; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.roundRect(sx * w / 2 - h * .11, -h / 2 - h * .08, h * .22, h * 1.16, h * .1); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  };
  // basit taş zemin şeridi ve zemin çizgisi
  K.floor = (ctx, y, col = '#D6B286', line = 'rgba(122,58,34,.45)') => { ctx.fillStyle = col; ctx.fillRect(-1000, y, 4000, 1400); ctx.strokeStyle = line; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-1000, y); ctx.lineTo(3000, y); ctx.stroke(); };
  // deniz (açık zemin dili): soluk gri-yeşil gövde + açık kil dalga çizgileri (kayar)
  K.sea = (ctx, x0, x1, y0, y1, t, o = {}) => {
    ctx.fillStyle = o.col || '#A9B6AE'; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    ctx.strokeStyle = 'rgba(90,62,42,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y0); ctx.stroke();
    const r = rng(o.seed || 5); ctx.strokeStyle = o.wave || 'rgba(244,234,214,.7)'; ctx.lineCap = 'round';
    for (let i = 0; i < (o.n || 26); i++) { const yy = y0 + 10 + Math.pow(r(), 1.3) * (y1 - y0 - 16), L = 30 + r() * 90 * (yy - y0 + 40) / (y1 - y0 + 40), xx = x0 + ((r() * (x1 - x0) + t * (12 + r() * 10)) % (x1 - x0));
      ctx.lineWidth = 1.6 + (yy - y0) / (y1 - y0) * 1.8; ctx.beginPath(); ctx.moveTo(xx, yy); ctx.quadraticCurveTo(xx + L / 2, yy - 4, xx + L, yy); ctx.stroke(); }
  };
  // kıyıya çekilmiş ya da yüzen küçük tekne (direk yok: direk + seren haç okunur). x pruva ortası, y su çizgisi, s ölçek, dir yön
  K.boat = (ctx, x, y, s, dir = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s * dir, s); ctx.rotate(o.roll || 0); ctx.lineJoin = 'round';
    const hull = () => { ctx.beginPath(); ctx.moveTo(-120, -26); ctx.quadraticCurveTo(-128, -44, -112, -52); ctx.quadraticCurveTo(-118, -36, -104, -28); ctx.lineTo(96, -28); ctx.quadraticCurveTo(118, -30, 132, -46); ctx.quadraticCurveTo(122, -10, 92, 8); ctx.lineTo(-92, 8); ctx.quadraticCurveTo(-112, -6, -120, -26); ctx.closePath(); };
    hull(); ctx.fillStyle = o.col || '#8E4A2A'; ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6 / s; ctx.stroke();
    ctx.strokeStyle = 'rgba(239,224,188,.55)'; ctx.lineWidth = 2 / s; ctx.beginPath(); ctx.moveTo(-100, -18); ctx.lineTo(100, -18); ctx.stroke();
    if (o.oars) { ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6 / s; for (const k of [-30, 30]) { const a = (o.oar || 0) + (k < 0 ? .1 : -.05); ctx.beginPath(); ctx.moveTo(k, -30); ctx.lineTo(k + Math.cos(.9 + a) * 90, -30 + Math.sin(.9 + a) * 90); ctx.stroke(); } }
    ctx.restore();
  };
  return K;
})();

(() => {
  // P029 · orta · D01 · Kapıya çakılmış suçlama tableti
  //   D01@yazılmış: tablet sallanır (çividen sarkar; ip yok). Ara eylem: D01@suçlama'da rüzgâr kapının önünden yaprak sürükler, tablet ilk kıpırdar.
  // Tablet yazısı DL V.5 'δίκην ἀσεβείας' (kaynak/diogenes_laertios_V_1-35_grc.txt; aksansız büyük harf, programla kesildi): ΔΙΚΗΝ / ΑΣΕΒΕΙΑΣ.
  // Kapı dikey tahtalar + çivi başları; yatay kayıt yok (tek yatay kuşak + dikey orta çizgi haç okunur).
  plan('P029', (ctx, st) => {
    const t = st.t, tS = Wd('D01', 'suçlama'), tY = PE('P029', 0);
    baseT(ctx); S2K.cam(ctx, st, [960, 520, 1.0], [985, 470, 1.12]);
    lightGround(ctx, { x: 900, y: 420, r: 1300 });
    // taş duvar (açık taş, sıra taşları)
    ctx.fillStyle = ST.stone; ctx.fillRect(-400, -200, 2800, 1100);
    ctx.strokeStyle = 'rgba(90,62,42,.28)'; ctx.lineWidth = 2;
    for (let r = 0; r < 9; r++) { const y = -120 + r * 110; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(2400, y); ctx.stroke(); for (let k = 0; k < 14; k++) { const x = -400 + k * 220 + (r % 2) * 110; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 110); ctx.stroke(); } }
    // kapı kasası ve kanat (dikey tahtalar)
    const D = { x0: 640, x1: 1290, y0: 70, y1: 930 };
    ctx.fillStyle = ST.stoneD; ctx.strokeStyle = ST.line; ctx.lineWidth = 3;
    ctx.fillRect(D.x0 - 60, D.y0 - 70, D.x1 - D.x0 + 120, D.y1 - D.y0 + 70); ctx.strokeRect(D.x0 - 60, D.y0 - 70, D.x1 - D.x0 + 120, D.y1 - D.y0 + 70);
    ctx.fillStyle = '#8A4E2C'; ctx.fillRect(D.x0, D.y0, D.x1 - D.x0, D.y1 - D.y0);
    ctx.strokeStyle = 'rgba(14,9,7,.55)'; ctx.lineWidth = 2.2; const nP = 9;
    for (let i = 1; i < nP; i++) { const x = lerp(D.x0, D.x1, i / nP) + Math.sin(i * 3.1) * 3; ctx.beginPath(); ctx.moveTo(x, D.y0 + 4); ctx.lineTo(x, D.y1 - 4); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(214,170,120,.25)'; ctx.lineWidth = 1.4; const rg = rng(29);
    for (let i = 0; i < 40; i++) { const x = D.x0 + rg() * (D.x1 - D.x0), y = D.y0 + rg() * (D.y1 - D.y0); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + (rg() - .5) * 6, y + 30 + rg() * 60); ctx.stroke(); }
    ctx.fillStyle = '#3A2416'; for (let i = 0; i < 4; i++) for (const yy of [D.y0 + 60, D.y1 - 70]) { const x = lerp(D.x0 + 40, D.x1 - 40, i / 3); ctx.beginPath(); ctx.arc(x, yy, 7, 0, TAU); ctx.fill(); } // çivi başları (halka yok)
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(D.x0, D.y0, D.x1 - D.x0, D.y1 - D.y0);
    // eşik
    ctx.fillStyle = ST.stoneD; ctx.fillRect(D.x0 - 90, D.y1, D.x1 - D.x0 + 180, 40); ctx.strokeStyle = ST.line; ctx.strokeRect(D.x0 - 90, D.y1, D.x1 - D.x0 + 180, 40);
    K_floor(ctx, D.y1 + 40);
    // tablet: tek çividen sarkar (çivi tabletin üst kenarındaki deliğe geçer; ip yok). Salınım: hep çok küçük nefes; 'suçlama'da ilk kıpırtı, 'yazılmış'ta asıl salınım (sönümlü)
    const pv = [965, 330], w = 330, h = 230;
    const ang = .012 * Math.sin(t * 1.3) + settle(t, tS, .035, .9, 1.4) + settle(t, tY, .14, .75, .9);
    // tabletin kapıdaki gölgesi (salınımla kayar)
    ctx.save(); ctx.translate(pv[0] + 14, pv[1] + 10); ctx.rotate(ang * 1.1); ctx.fillStyle = 'rgba(58,30,16,.28)'; ctx.fillRect(-w / 2, 22, w, h); ctx.restore();
    ctx.save(); ctx.translate(pv[0], pv[1]); ctx.rotate(ang);
    ctx.fillStyle = '#A86A3E'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-w / 2, 12, w, h, 8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#3E2818'; ctx.fillRect(-w / 2 + 18, 30, w - 36, h - 36);
    ctx.beginPath(); ctx.arc(0, 0, 9, 0, TAU); ctx.fillStyle = '#2A1A10'; ctx.fill(); // çivi başı (deliğin içinde)
    dipinto(ctx, 'ΔΙΚΗΝ', 0, 78, 42, { col: 'rgba(226,196,150,.92)', w: .12, seed: 7 });
    dipinto(ctx, 'ΑΣΕΒΕΙΑΣ', 0, 142, 42, { col: 'rgba(226,196,150,.92)', w: .12, seed: 8 });
    ctx.strokeStyle = 'rgba(226,196,150,.4)'; ctx.lineWidth = 2; for (let i = 0; i < 2; i++) { ctx.beginPath(); ctx.moveTo(-110, 192 + i * 14); ctx.lineTo(110 - i * 70, 192 + i * 14); ctx.stroke(); }
    ctx.restore();
    // rüzgâr: 'suçlama'da eşiğin önünden iki yaprak sürüklenir (ara eylem)
    for (let i = 0; i < 2; i++) { const u = (t - tS - i * .25) / 1.6; if (u < 0 || u > 1) continue; const x = lerp(380, 1500, u) + i * 60, y = 960 - Math.sin(u * PI) * (60 + i * 30);
      ctx.save(); ctx.translate(x, y); ctx.rotate(u * 7 + i); ctx.fillStyle = '#9A7040'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.ellipse(0, 0, 14, 5, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); }
  });
  function K_floor(ctx, y) { S2K.floor(ctx, y, '#D6B286'); }
})();
