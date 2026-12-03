// Epiktetos ortak ilkeller (başkan; kaynak kapi/vazo/epk.js, K3 tur 2). Set sahipleri buradan ödünç alır, değiştirmez.
// Epiktetos üslup kapısı (K3). Epiktetos'un dünyası (kanca, Nikopolis, ders) kırmızı figür vazo; Sokrates'ten daha açık sır zemin.
// Roma sarayı (A planı) Seneca K3'ün Pompei freskiyle (fresk.js); vazodan freske geçiş B01 'sarayı'nda, plan içinde, sıva maskesiyle (saydam karışım yok).
// Planlar gerçek zaman çizelgesine bağlı (zaman.js: S/Se/Wd). Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
'use strict';
const Qs = new URLSearchParams(location.search);
// (film: CW/CH ve LY ilkel.js'te)
function baseView(ctx) { ctx.setTransform(RS, 0, 0, RS, 0, 0); }
function camAt(ctx, fx, fy, z, sx = W / 2, sy = H / 2) { ctx.translate(sx, sy); ctx.scale(z, z); ctx.translate(-fx, -fy); }
function layer(n) {
  if (!LY[n]) LY[n] = makeCanvas(CW, CH);
  const x = LY[n].getContext('2d');
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.filter = 'none';
  x.clearRect(0, 0, CW, CH);
  return x;
}
function jointPt(ctx, M, q) { const sp = M.transformPoint(new DOMPoint(q[0], q[1])); const r = ctx.getTransform().inverse().transformPoint(sp); return [r.x, r.y]; }
function joints(ctx, f) { let J = null, M = null; figure(ctx, { ...f, alpha: 0, jointsOnly: true, onJoints: (j, m) => { J = j; M = m; } }); return { J, M }; }
function headPt(ctx, J, M, q, hs = 1) { return jointPt(ctx, M, add(J.neckT, rot(scl(q, hs), J.headA))); }
// figür ayrı katmanda: tint (gölge), light {x,y,r,c:'rgba(..,A)',a} yalnız figürün üstüne; o.dark: düz koyu siluet (gölge plaka)
function shadedFigure(ctx, f, o = {}) {
  const T = ctx.getTransform(), lx = layer(o.ly || 'fig');
  lx.setTransform(T); const J = figure(lx, f);
  if (o.post) o.post(lx);
  lx.globalCompositeOperation = 'source-atop';
  if (o.tint) { lx.fillStyle = o.tint; lx.fillRect(-4000, -4000, 12000, 12000); }
  if (o.light && o.light.a > 0) { const L = o.light, g = lx.createRadialGradient(L.x, L.y, 0, L.x, L.y, L.r); g.addColorStop(0, L.c.replace('A', L.a.toFixed(3))); g.addColorStop(1, L.c.replace('A', '0')); lx.fillStyle = g; lx.fillRect(-4000, -4000, 12000, 12000); }
  lx.globalCompositeOperation = 'source-over';
  if (o.noDraw) return J;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = o.a ?? 1; ctx.drawImage(LY[o.ly || 'fig'], 0, 0); ctx.restore();
  return J;
}

// ---- palet: açık sır (Sokrates'in kara sırrından bir ton açık, sıcak kahve-siyah) ----
const SK = {
  glaze: '#231B17', glazeL: '#3A2B22', ground: '#E2C7A0', groundL: '#EFDDBE', groundD: '#C9A078', floor: '#B4835A', clay: '#C9703F', clayL: '#DB8655', clayD: '#A24E2B', dil: '#7A3A22', ink: '#0E0907',
  gold: '#E2B04F', goldD: '#9A7024', ivory: '#F3EAD7', cream: '#EEE3CB', sepia: '#4A3020',
};
// kırmızı figür göz bebeği: küçük, koyu sıcak (karikatür kuralı: bembeyaz göz yok)
const STY_EPK = { ...STY.red, eye: '#2A140A', contourPx: 2.2 }; // tur 2: açık zeminde koyu dış kontur (sırın yerini tutar)
// tur 2 (merkez): vazo dünyasının zemini açık pişmiş toprak / krem (beyaz zeminli lekythos'a yakın). Ortada açık krem, kenara doğru terrakotta.
// o.x/o.y: zeminin en açık yeri (ışık tarafı; başın arkasına konmaz). o.warm verilirse kandil yanında hafif sıcak leke.
function epkGlaze(ctx, o = {}) {
  ctx.fillStyle = SK.groundD; ctx.fillRect(-4000, -4000, 12000, 12000);
  const g = ctx.createRadialGradient(o.x ?? 960, o.y ?? 480, 0, o.x ?? 960, o.y ?? 480, o.r ?? 1300);
  g.addColorStop(0, SK.groundL); g.addColorStop(.55, SK.ground); g.addColorStop(1, SK.groundD);
  ctx.fillStyle = g; ctx.fillRect(-4000, -4000, 12000, 12000);
}
// zemin (döşeme): koyu terrakotta şerit, üst kenarı sır çizgi
function epkFloor(ctx, y) { ctx.fillStyle = SK.floor; ctx.fillRect(-400, y, 2800, 600); ctx.strokeStyle = SK.dil; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(2400, y); ctx.stroke(); }
// oturan figürde kucağa sarılı himation (Sokrates kapısı)
function lapDrape(G, J) {
  const T = J.T, kn = J.LN.knee[0] > J.LF.knee[0] ? J.LN.knee : J.LF.knee, hip = J.hip, R = q => rot(q, T);
  const pts = [R([-9.6, -10.5]), R([7.6, -10.5]), R([8.2, -4]), [kn[0] + 3.6, kn[1] - 3.4], [kn[0] + 4.4, kn[1] + 2.4], [kn[0] + 1.2, kn[1] + 7.2], [lerp(hip[0], kn[0], .45), kn[1] + 4.8], [hip[0] - 7, hip[1] + 5.2], [hip[0] - 10.5, hip[1] - 2]];
  G.part(c => spline(c, pts, true, .85), { fill: G.drapeCol });
  for (let i = 0; i < 4; i++) { const u = (i + .6) / 4.6, a = lerp2(R([-7, -9]), R([6, -9.5]), u), b = lerp2([hip[0] - 6, hip[1] + 4.6], [kn[0] + 2.6, kn[1] + 5.6], u);
    G.cut(c => { c.moveTo(a[0], a[1]); c.quadraticCurveTo(lerp(a[0], b[0], .5) + 1.4, lerp(a[1], b[1], .5) - 1, b[0], b[1]); }, i % 2 ? .22 : .3); }
  G.paint(c => { c.moveTo(...R([-9.4, -10.2])); c.quadraticCurveTo(...R([0, -11.4]), ...R([7.4, -10.2])); }, G.sty.line, .9, false);
}
const drape = col => (G, J) => { G.drapeCol = col; lapDrape(G, J); };
// yakın planda omza atılı himation (yakın koldan sonra): üst kolun eklem çizgileri görünmez (manken okunmasın)
const shoulderCloak = col => (G, J) => { const R = q => rot(q, J.T);
  G.part(c => spline(c, [R([-8.2, -30.5]), R([2.4, -32.2]), R([9.6, -27.5]), R([11.2, -18]), R([9.6, -9]), R([1, -7.5]), R([-8.6, -10])], true, .8), { fill: col });
  for (let i = 0; i < 4; i++) G.cut(c => { const a = R([-5 + i * 3.6, -30.5]), b = R([-3 + i * 3.2, -9.5]); c.moveTo(...a); c.quadraticCurveTo(...R([-2.4 + i * 3.6, -20]), ...b); }, i % 2 ? .22 : .3);
  G.paint(c => { c.moveTo(...R([-8.2, -30.2])); c.quadraticCurveTo(...R([2.4, -32]), ...R([9.4, -27.2])); }, '#C9703F', .5, false); };
// uzun etek: oturan ihtiyarın bacakları baştan ayak bileğine kadar örtülü (bacak ayrıntısı görünmez); kucaktan yere dökülen himation
function longDrape(col) { return (G, J) => {
  G.drapeCol = col; lapDrape(G, J);
  const kn = J.LN.knee[0] > J.LF.knee[0] ? J.LN.knee : J.LF.knee, an = J.LN.ank[0] > J.LF.ank[0] ? J.LN.ank : J.LF.ank, hip = J.hip;
  const pts = [[kn[0] + 4.2, kn[1] - 1], [kn[0] + 5.0, kn[1] + 6], [an[0] + 5.6, an[1] - 1.4], [an[0] + 6.2, an[1] + 1.8], [an[0] - 4.5, an[1] + 2.2], [an[0] - 4.2, an[1] - 4], [kn[0] - 5.5, kn[1] + 5], [hip[0] - 3, hip[1] + 5]];
  G.part(c => spline(c, pts, true, .8), { fill: col });
  for (let i = 0; i < 4; i++) { const x0 = lerp(an[0] - 3, kn[0] + 3.5, (i + .5) / 4); G.cut(c => { c.moveTo(x0, kn[1] + 3); c.quadraticCurveTo(x0 + .8, lerp(kn[1], an[1], .5), x0 - .2, an[1] + 1); }, i % 2 ? .22 : .3); }
}; }

// ---- kişiler ----
// Kelsos'un kölesi (kanca, kapak A): genç yetişkin, sakalsız, düz ense saçı (kıvırcık top saç yok), kısa koyu khiton (çıplak gövde okunmasın)
const LK_KOLE = { rf: true, smooth: true, hairPts: HAIR_MOD, noBand: true, noInner: true, noCurls: true, garment: 'short', khiton: { col: '#7A3A22', edge: 1.1 }, noBelt: true, noHemBand: true, jaw: true };
// efendi (yüzü kadraj dışında / gölgede): himationlu, uzun giysi
const LK_EFE = { rf: true, noBand: true, beard: 'short', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#7A3A22', himCol: '#5E2C18', noHemBand: true };
// Epiktetos (Nikopolis, yaşlı): uzun sakal, seyrek ense saçı, sade khiton + himation
const LK_EPK = { rf: true, smooth: true, noBand: true, beard: 'long', old: true, hairCol: '#4A3A32', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#6E331B', noHemBand: true };
// gençler (öğrenciler): sakalsız ya da ince sakallı, düz saç
const lkGenc = i => ({ rf: true, smooth: true, noBand: i % 2 === 1, beard: i === 2 ? 'short' : null, hair: 'nape', hairPts: [HAIR_RF_N, HAIR_MOD, HAIR_RF_N, HAIR_MOD][i % 4], noCurls: true, modern: false, garment: 'robe', himation: true,
  robeCol: ['#A85A33', '#9A5230', '#A85A33', '#B0643A'][i % 4], himCol: ['#5E2C18', '#6E331B', '#4E2414', '#6A3018'][i % 4], noHemBand: true, jaw: i % 2 === 0 });
// Epaphroditos (fresk, siyah figür kipi): Seneca kapısının dost figürü gibi koyu siluet, saç ayrı kütle, küçük sıcak göz
const LK_EPA = { hair: 'nape', hairPts: HAIR_RF_N, eyeS: .82, bfHair: '#17100C', noBand: true, noCurls: true, garment: 'robe', himation: true, robeCol: '#33302A', himCol: '#4A3A2C', noHemBand: true };

// toprak kandil (Epiktetos'un kandili): pişmiş toprak, yuvarlak gövde, kısa burun, alev burnun ucunda. Halka ve ışın yok.
function clayLamp(ctx, x, y, s, t, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const fl = o.flick || 0, fh = (14 + Math.sin(t * 11) * 1.6 + Math.sin(t * 6.3) * 1.2) * (1 + fl * .35), lean = Math.sin(t * 9.1) * (1.2 + fl * 4);
  ctx.save(); glow(ctx, 30, -14 - fh * .5, 120, `rgba(255,160,70,${(.22 + .08 * fl).toFixed(3)})`); ctx.restore(); // açık zeminde sıcak leke (lighter beyaza yakar)
  ctx.fillStyle = SK.clay; ctx.beginPath(); ctx.ellipse(0, 0, 26, 11, 0, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.moveTo(18, -6); ctx.quadraticCurveTo(34, -6, 38, -2); ctx.quadraticCurveTo(34, 3, 18, 5); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-24, -2); ctx.quadraticCurveTo(-36, -8, -34, 2); ctx.quadraticCurveTo(-30, 6, -22, 4); ctx.lineWidth = 3.4; ctx.strokeStyle = SK.clay; ctx.stroke();
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.ellipse(0, 0, 26, 11, 0, 0, TAU); ctx.stroke();
  ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.ellipse(-2, -6, 7, 2.4, 0, 0, TAU); ctx.fill(); // dolum deliği
  ctx.fillStyle = SK.clayD; ctx.beginPath(); ctx.ellipse(0, 9, 14, 3, 0, 0, TAU); ctx.fill(); // taban
  ctx.fillStyle = '#FFCB7A'; ctx.beginPath(); ctx.moveTo(33, -3); ctx.quadraticCurveTo(38 + lean * .4, -3 - fh * .6, 35 + lean, -3 - fh); ctx.quadraticCurveTo(29 + lean * .3, -3 - fh * .45, 33, -3); ctx.fill();
  ctx.fillStyle = '#FFF0C8'; ctx.beginPath(); ctx.ellipse(34 + lean * .2, -5 - fh * .2, 1.6, 3.2, 0, 0, TAU); ctx.fill();
  ctx.restore();
}
// diphros (tabure): dört ayak, y zemin
function stool(ctx, x, y, w = 110, h = 150, col = SK.clay, colD = SK.clayD) {
  ctx.fillStyle = col; ctx.fillRect(x - w / 2, y - h, w, 14);
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(x - w / 2, y - h, w, 14);
  ctx.fillStyle = colD; for (const lx of [x - w / 2 + 10, x + w / 2 - 22]) ctx.fillRect(lx, y - h + 14, 12, h - 14);
  ctx.fillRect(x - w / 2 + 10, y - h * .4, w - 20, 6);
}
// vazo süsü: sır zeminde kil meander bandı (oda duvarı)
function wallBand(ctx, y, h = 34) { meander(ctx, -400, 2400, y, h, 'rgba(122,58,34,.55)'); }

// =================== D: kanca, Kelsos'un sahnesi (orta → ayrıntı (gölge) → yakın) ===================
// Köle tabureye oturur, sola bakar; yakın bacağı öne uzanır. Efendi solda ayakta, öne eğik; başı kadrajın üstünde ve gölgede.
// Efendinin iki eli bacakta (biri bileğin altında, biri dizin üstünde); bileğinde altın halka (kapak A'nın tek renkli nesnesi).
// Bacak 'büküyor'dan itibaren yavaşça zorlanır (diz geriye); kırık, kan yok. 'kırılıyor'da kesme: duvardaki gölge + sarsıntı.
const KD = { fl: 930, x: 1080, s: 11.5 };
function kTimes() {
  return { tut: Wd('A01', 'tutmuş,'), yav: Wd('A01', 'yavaş', 1), buk: Wd('A01', 'büküyor.'), gul: Wd('A02', 'gülümsüyor'), sak: Wd('A02', 'sakin'), kir: Wd('A02', 'Kıracaksın.'), kirE: Wd('A02', 'Kıracaksın.', 0, true),
    kr: Wd('A03', 'kırılıyor.'), kole: Wd('A03', 'Köle'), soy: Wd('A03', 'Söylemiştim,'), son: Wd('A03', 'kıracaksın.'), sonE: Se('A03') };
}
// t'de köle + efendi pozu (kapakta sabit)
function kPose(t, cover) {
  const T = kTimes();
  const bend = cover ? .72 : ramp(t, T.yav, T.kr, E.lin);                  // 0 → 1: bacağın zorlanması
  const kn = lerp(.5, -.14, bend);                                         // diz açısı: normal bükükten geriye (zorlanan) — kırık değil
  const sm = cover ? .6 : ramp(t, T.gul - .1, T.gul + .7, E.io2) * .6;    // sakin, kapalı ağızlı gülümseme
  const sp = cover ? 0 : (t > T.kir - .05 && t < T.kirE + .05 ? .28 * Math.abs(Math.sin((t - T.kir) * 9)) : 0); // 'Kıracaksın' derken ağız hafif aralanır
  return { bend, kn, sm, sp, T };
}
function kSlave(t, P, o = {}) {
  const s = KD.s, x = o.x ?? KD.x, py = KD.fl - 27 * s;
  return { x, y: py, s, dir: -1, sty: STY_EPK, lk: LK_KOLE, seed: 7, idle: .25, noFarArm: true, faceW: o.faceW || 1.15, still: o.still,
        p: { torso: .04, neck: .04, head: .02, hipN: 1.28, knN: P.kn, ankN: -.25 - .1 * P.bend, hipF: 1.45, knF: 1.5, ankF: 0, handN: 'flat', handF: 'flat', smile: P.sm, mouthOpen: P.sp, blink: o.blink, scowl: 0, brow: -.1 },
    ik: { fF: [x - 15 * s, KD.fl - 3, 0] } };
}
// efendinin bileğinde altın halka (ince, kenarı koyu çizgili; pranga okunmasın diye geniş bant değil, takı)
function bracelet(ctx, a, b, k) {
  const d = sub(b, a), L = len(d), n = scl(d, 1 / L), q = [-n[1], n[0]], c = add(a, scl(d, .62)), w = 2.75 * k;
  ctx.save(); ctx.lineCap = 'round';
  const A = add(c, scl(q, w)), B = add(c, scl(q, -w));
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.1 * k + 3; ctx.beginPath(); ctx.moveTo(...A); ctx.quadraticCurveTo(...add(c, scl(n, .9 * k)), ...B); ctx.stroke();
  ctx.strokeStyle = SK.gold; ctx.lineWidth = 1.1 * k; ctx.beginPath(); ctx.moveTo(...A); ctx.quadraticCurveTo(...add(c, scl(n, .9 * k)), ...B); ctx.stroke();
  ctx.restore();
}
// karanlıktan giren kol (efendi gölgede): omuz-dirsek-bilek tek kontur (eklem yuvarlağı ve dikiş yok: manken okunmasın),
// himation kolluğu dirseğe kadar, el bacağı kavrar (küçük, parmaklar bacağın üstüne kıvrılır). o.hs: el ölçeği (kol ölçeğine oran)
function grabArm(ctx0, sh, wr, s, o = {}) {
  const T = ctx0.getTransform(), ctx = layer('arm'); ctx.setTransform(T);
  const r = ik2(sh, wr, BL.up * s, BL.fo * s, o.bend ?? 1), el = r.j, ink = o.shadow ? '#3A2216' : SK.ink, cl = o.shadow ? '#3A2216' : SK.clay;
  const nrm = (a, b) => { const d = sub(b, a), L = len(d); return [-d[1] / L, d[0] / L]; };
  const n1 = nrm(sh, el), n2 = nrm(el, r.e), ne = scl(add(n1, n2), .5);
  const W = [4.3, 3.7, 2.9, 2.5, 1.75].map(v => v * s);
  const C = [sh, lerp2(sh, el, .5), el, lerp2(el, r.e, .5), r.e], N = [n1, n1, ne, n2, n2];
  const left = C.map((c, i) => add(c, scl(N[i], W[i]))), right = C.map((c, i) => add(c, scl(N[i], -W[i] * (i === 2 ? .92 : 1)))).reverse();
  ctx.beginPath(); spline(ctx, left.concat(right), true, .7); ctx.fillStyle = cl; ctx.fill(); ctx.lineWidth = 2.6; ctx.strokeStyle = ink; ctx.stroke();
  // kolluk: omuzdan dirseğin hemen üstüne, koyu himation
  const sl = [add(sh, scl(n1, W[0] * 1.2)), add(lerp2(sh, el, .8), scl(n1, W[1] * 1.15)), add(lerp2(sh, el, .86), scl(n1, -W[1] * 1.15)), add(sh, scl(n1, -W[0] * 1.2))];
  ctx.beginPath(); spline(ctx, sl, true, .5); ctx.fillStyle = o.shadow ? '#3A2216' : '#5E2C18'; ctx.fill(); ctx.stroke();
  if (!o.shadow) { ctx.strokeStyle = 'rgba(201,112,63,.45)'; ctx.lineWidth = 2; for (const k of [-.35, .3]) { const a = add(sh, scl(n1, W[0] * k)), b = add(lerp2(sh, el, .78), scl(n1, W[1] * k * .8)); ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo(...add(lerp2(a, b, .5), scl(n1, 6)), ...b); ctx.stroke(); } }
  // el: kavrayan (yumruk biçimi, parmak çizgileri bacağın üstünde), kol ölçeğinin o.hs'i
  const hs = s * (o.hs ?? .72);
  ctx.save(); ctx.translate(r.e[0], r.e[1]); ctx.rotate(Math.atan2(r.e[1] - el[1], r.e[0] - el[0]) - PI / 2 + (o.wr || 0)); ctx.scale(hs * (o.flip ? -1 : 1), hs);
  // kavrayan el (tur 2): yuvarlak avuç + başparmak çıkıntısı, bacağın üstüne kıvrılan iki parmak çizgisi (kutu okunmasın)
  const GRIP = [[-2.0, 0], [2.0, 0], [2.9, 1.8], [3.0, 4.0], [2.2, 5.6], [.4, 6.2], [-1.6, 5.8], [-2.8, 4.2], [-2.9, 2.0]];
  ctx.beginPath(); spline(ctx, GRIP); ctx.fillStyle = cl; ctx.fill(); ctx.lineWidth = 2.4 / hs; ctx.strokeStyle = ink; ctx.stroke();
  ctx.beginPath(); spline(ctx, [[-2.4, 1.2], [-4.2, 2.2], [-4.4, 3.6], [-3.2, 3.8], [-2.4, 3.0]]); ctx.fill(); ctx.stroke(); // başparmak
  if (!o.shadow) { ctx.beginPath(); ctx.moveTo(2.6, 2.6); ctx.quadraticCurveTo(.6, 2.2, -1.4, 2.9); ctx.moveTo(2.7, 4.2); ctx.quadraticCurveTo(.6, 3.9, -1.2, 4.6); ctx.lineWidth = 1.7 / hs; ctx.stroke(); }
  ctx.restore();
  if (o.tint) { ctx.globalCompositeOperation = 'source-atop'; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = o.tint; ctx.fillRect(0, 0, CW, CH); ctx.globalCompositeOperation = 'source-over'; }
  ctx0.save(); ctx0.setTransform(1, 0, 0, 1, 0, 0); ctx0.drawImage(LY.arm, 0, 0); ctx0.restore();
  return { el, wr: r.e };
}
// efendinin gövdesi karanlıkta: kolların kökünü yutan yumuşak gölge (zeminin sır rengi)
function darkness(ctx, x, y, r) { // tur 2 (açık zemin): soldan gelen kapı gölgesi; kolların kökü (kolluk) gölgede erir, yuvarlak leke değil
  const x0 = x + 130, x1 = x + 330, g = ctx.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, 'rgba(92,55,36,.97)'); g.addColorStop(1, 'rgba(120,76,50,0)'); // x: omuzların ortası
  ctx.fillStyle = g; ctx.fillRect(-400, -400, x1 + 400, 2000); }
// oturan kısa khitonlu figürde kalça arkası (çıplak okunmasın): khiton renginde küçük örtü, yakın koldan önce
const seatPatch = col => (G, J) => { const T = J.T, R = q => rot(q, T), hip = J.hip, kn = J.LN.knee, th = lerp2(hip, kn, .42);
  G.part(c => spline(c, [R([-8.9, -7]), R([-3, -6]), [th[0], th[1] + 4.6], [hip[0] - 4, hip[1] + 6.4], [hip[0] - 9.6, hip[1] + 2.6]], true, .8), { fill: col }); };
// D'nin ortak çizimi: köle (tabure) + efendinin iki kolu (omuzları kadraj dışında). arms: [[omuzN],[omuzF]] dünya
function kSetup(ctx, t, P, o = {}) {
  const fS = kSlave(t, P, o);
  fS.preArm = seatPatch('#7A3A22');
  const { J, M } = joints(ctx, fS);
  const ank = jointPt(ctx, M, J.LN.ank), knee = jointPt(ctx, M, J.LN.knee), shin = lerp2(knee, ank, .5);
  return { fS, J, M, ank, knee, shin };
}
function kDraw(ctx, t, P, o = {}) {
  const R = kSetup(ctx, t, P, o), sA = o.armS || 13.5;
  const sh = o.sh || [[R.ank[0] - 300, R.ank[1] - 230], [R.ank[0] - 250, R.ank[1] - 290]];
  stool(ctx, R.fS.x + 20, KD.fl, 150, 27 * KD.s - 10, o.shadow ? 'rgba(58,34,22,.88)' : SK.clay, o.shadow ? 'rgba(58,34,22,.88)' : SK.clayD);
  shadedFigure(ctx, R.fS, { tint: o.shadow ? 'rgba(58,34,22,1)' : o.tintS, light: o.lightS, a: o.shadow ? .88 : 1 });
  const tE = o.shadow ? null : 'rgba(70,40,26,.30)';
  // uzak kol: dizin altında incikte (bastırır); yakın kol: ayak bileğini kavrar + altın halka
  const a = grabArm(ctx, sh[1], [R.shin[0] - 6, R.shin[1] - 14], sA, { wr: -.5, tint: tE, shadow: o.shadow, bend: 1 });
  // halka incikteki elin ön kolunda, bileğin bir karış üstünde (kölenin ayak bileğine değmez: pranga okunmasın)
  if (!o.shadow) bracelet(ctx, a.el, a.wr, sA);
  grabArm(ctx, sh[0], [R.ank[0] + 14, R.ank[1] - 6], sA, { wr: -.4, tint: tE, shadow: o.shadow, bend: 1 });
  if (!o.shadow) { darkness(ctx, Math.max(sh[0][0], sh[1][0]), 0, 0); }
  return R;
}
const kCam = (u) => [lerp(900, 960, E.sine(u)), lerp(560, 520, E.sine(u)), lerp(1.0, 1.1, E.sine(u))];
function sceneD(ctx, t) {
  const Pl = ZAMAN.planId('D'), P = kPose(t), T = P.T;
  baseView(ctx);
  // çekim 1 (orta): baştan 'kırılıyor'a kadar; kamera yavaşça köleye yaklaşır
  if (t < T.kr) {
    const u = clamp((t - Pl.t0) / (T.kr - Pl.t0));
    camAt(ctx, ...kCam(u));
    epkGlaze(ctx, { x: 1300, y: 420, r: 1300 });
    wallBand(ctx, 150);
    epkFloor(ctx, KD.fl);
    clayLamp(ctx, 1760, KD.fl - 8, 2.2, t);
    kDraw(ctx, t, P, { light: null });
    return { id: 'D' };
  }
  // çekim 2 (ayrıntı, gölge): 'kırılıyor' → 'Köle'. Duvarda iki figürün gölgesi; dizin gölgesi bir kez daha geriye gider; kamera sarsılır.
  if (t < T.kole - .05) {
    const jolt = settle(t, T.kr + .08, 1, 3.2, 4.5);
    camAt(ctx, 880 + jolt * 14, 700 + jolt * 22, 1.5); // kolların kökü (kolluk) kadraj dışında
    epkGlaze(ctx, { x: 1350, y: 620, r: 1100 });
    ctx.fillStyle = 'rgba(201,112,63,.16)'; ctx.fillRect(-400, 140, 2800, 4); ctx.fillRect(-400, 176, 2800, 2);
    const P2 = { ...P, kn: P.kn - .2 * ramp(t, T.kr, T.kr + .18, E.out3), sm: P.sm, sp: 0 };
    // gölge: figürler katmanda, tamamı koyu; duvara biraz büyütülüp eğik düşer (kandil yerde, sağda)
    ctx.save(); ctx.translate(980, 760); ctx.transform(1.12, 0, -.18, 1.12, 0, 0); ctx.translate(-980, -760);
    kDraw(ctx, t, P2, { shadow: true, still: true });
    ctx.restore();
    return { id: 'D' };
  }
  // çekim 3 (yakın): kölenin yüzü, aynı sakin gülümseme; 'Söylemiştim'de dudak hafifçe kıpırdar
  const u = clamp((t - T.kole) / (Pl.t1 - T.kole));
  const talk = t > T.soy - .05 && t < T.sonE ? .22 * Math.abs(Math.sin((t - T.soy) * 8.5)) : 0;
  const P3 = { ...P, sp: talk, sm: .6 };
  const fS = kSlave(t, P3, { faceW: 1.0 });
  const { J, M } = joints(ctx, fS);
  const hp = headPt(ctx, J, M, [2, -6]);
  camAt(ctx, hp[0] + 30 - 18 * u, hp[1] + 40, lerp(2.7, 2.85, E.sine(u)));
  epkGlaze(ctx, { x: hp[0] - 300, y: hp[1] + 200, r: 900 });
  wallBand(ctx, 150);
  shadedFigure(ctx, fS, { light: { x: hp[0] - 120, y: hp[1] + 60, r: 260, c: 'rgba(255,190,120,A)', a: .12 } });
  return { id: 'D' };
}

// =================== A: Roma, Nero'nun sarayı (geniş). Vazo gecesi → 'sarayı'nda fresk koridoru ===================
// vazo dili: kil kent silueti, tepede saray; 'sarayı'nda sıva maskesi saray kapısından dışa açılır. Fresk: Seneca K3 (FR, frescoWall, mosaicFloor).
function aVase(ctx, t, u) {
  baseView(ctx); camAt(ctx, lerp(960, 1010, u), lerp(540, 520, u), lerp(1.0, 1.1, u));
  epkGlaze(ctx, { x: 1000, y: 380, r: 1400, warm: 'rgba(130,78,46,.42)' });
  // ay yok, yıldız yok (gece okunsun diye değil, sır zemin); tepe ve kent
  crag(ctx, [[200, 900], [480, 690], [760, 600], [1240, 590], [1520, 650], [1780, 900]], { fill: '#5A2C16', seed: 12, wob: 6, strata: 3, lobes: 3, lw: 3 });
  // saray (Palatinus): iki katlı kemerli cephe (Roma kemeri; Yunan tapınağı okunmasın), düz dam, ortada yüksek kapı
  ctx.save(); ctx.translate(1000, 600);
  ctx.fillStyle = SK.clay; ctx.fillRect(-360, -230, 720, 230); ctx.fillStyle = SK.clayL; ctx.fillRect(-380, -246, 760, 18); ctx.fillRect(-370, -122, 740, 10);
  const arch = (x, y, w, h) => { ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.lineTo(x - w / 2, y - h + w / 2); ctx.arc(x, y - h + w / 2, w / 2, PI, 0); ctx.lineTo(x + w / 2, y); ctx.closePath(); ctx.fill(); };
  ctx.fillStyle = SK.ink;
  for (let i = 0; i < 11; i++) { const x = -300 + i * 60; if (Math.abs(x) > 1 || true) { if (Math.abs(x) < 50) continue; arch(x, -6, 30, 86); arch(x, -134, 26, 72); } }
  arch(0, 0, 60, 120); arch(0, -134, 26, 72);
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(-360, -230, 720, 230);
  ctx.restore();
  const r = rng(7);
  for (let i = 0; i < 30; i++) { const hx = -40 + i * 68 + r() * 26, hw = 40 + r() * 30, hh = 24 + r() * 36; if (hx > 640 && hx < 1360) continue; ctx.fillStyle = r() < .5 ? '#3A1D10' : '#4A2414'; ctx.fillRect(hx, 860 - hh, hw, hh + 10); }
  epkFloor(ctx, 862);
  // saray kapısında kandil ışığı kıpırdar
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1000, 560, 110, `rgba(255,170,90,${.18 + .04 * Math.sin(t * 7)})`); ctx.restore();
}
function frColumn(ctx, x, y0, y1, w) { // Seneca s1/saray.js'teki krem yivli sütun
  brushRect(ctx, x - w / 2, y0 + 30, w, y1 - y0 - 50, FR.cream, x | 0, { dens: .3, strokes: false });
  for (let i = 1; i < 4; i++) brushLine(ctx, [x - w / 2 + i * w / 4, y0 + 36], [x - w / 2 + i * w / 4, y1 - 24], 'rgba(150,120,80,.55)', 2, (x | 0) + i);
  brushRect(ctx, x - w * .7, y0, w * 1.4, 32, FR.creamD, (x | 0) + 9, { strokes: false }); brushRect(ctx, x - w * .65, y1 - 22, w * 1.3, 22, FR.creamD, (x | 0) + 11, { strokes: false });
  brushLine(ctx, [x - w / 2, y0 + 30], [x - w / 2, y1 - 22], FR.ochreD, 2, 3); brushLine(ctx, [x + w / 2, y0 + 30], [x + w / 2, y1 - 22], FR.ochreD, 2, 4);
}
const A_FL = 965;
function aFresco(ctx, t, u) {
  const tAd = Wd('B01', 'adam'), tEp = Wd('B01', 'Epaphroditos.'), tDo = Wd('B01', 'dolaşıyor:');
  baseView(ctx); ctx.fillStyle = FR.floor; ctx.fillRect(0, 0, W, H);
  camAt(ctx, lerp(960, 1010, u), lerp(540, 520, u), lerp(1.0, 1.1, u));
  frescoWall(ctx, 'EPA', { dado: 800, base: 900, top: 150, phase: -60, mod: [['red', 500], ['vista', 140], ['ochre', 330], ['vista', 140]] });
  mosaicFloor(ctx, 900, 1300, 21);
  // Epaphroditos: 'adam'da sağdaki sütunun arkasından çıkar, koridorda sola yürür (adım çözücü: ayak kaymaz); kolunda dilekçe tomarları.
  // 'Epaphroditos'ta durur ve başını kaldırıp izleyiciye doğru (sağa) çevirir.
  const go = ramp(t, tAd - .3, tEp, E.lin), st = ramp(t, tEp - .5, tEp + .1, E.io2), x = lerp(1720, 1040, E.sine(go) * .92 + go * .08) ;
  const sE = 4.0, turn = ramp(t, tEp, tEp + .6, E.io2);
  const scrolls = (G, J) => { const w = J.AN.wr;
    for (let k = 0; k < 3; k++) { const c = add(w, [-1.2 + k * 1.1, -3.4 + k * .7]), a = -1.15, L = 7.5, d = [Math.cos(a) * L, Math.sin(a) * L];
      G.part(g => { g.moveTo(c[0] - d[0] - .9, c[1] - d[1]); g.lineTo(c[0] + d[0] - .9, c[1] + d[1]); g.lineTo(c[0] + d[0] + .9, c[1] + d[1]); g.lineTo(c[0] - d[0] + .9, c[1] - d[1]); g.closePath(); }, { fill: FR.cream, outline: FR.ochreD, olW: .25 });
      G.paint(g => g.ellipse(c[0] + d[0], c[1] + d[1], .95, .45, a, 0, TAU), FR.ochreD); } };
  if (t > tAd - .3) {
    walkScene(ctx, null, x, sE, t, -1, { noCam: true, ground: groundOf(() => A_FL), sty: STY_FR, lk: LK_EPA, stand: st, lean: .05 * (1 - st), extra: scrolls,
      head: -.12 * turn, neck: -.06 * turn, p: { shN: .55, elN: 1.75, handN: 'fist', mouthFlat: true }, margin: 40 });
  }
  // sütun dizisi önde (koridor): figür arkasından geçer
  for (const cx of [300, 860, 1420, 1980]) frColumn(ctx, cx, 120, A_FL + 30, 70);
  // kandil ayakları (Seneca'nın: yatay çubuk yok) — sütunların arasında, alev kıpırdar
  lampStand(ctx, 590, A_FL + 10, 300, t, 1); lampStand(ctx, 1700, A_FL + 10, 300, t + 1.3, 1);
}
function sceneA(ctx, t) {
  const P = ZAMAN.planId('A'), tS = Wd('B01', 'sarayı.'), u = E.sine(clamp((t - P.t0) / (P.t1 - P.t0)));
  const m = ramp(t, tS, tS + .6, E.lin);
  if (m <= 0) { aVase(ctx, t, u); return { id: 'A', fresk: 0 }; }
  if (m >= 1) { aFresco(ctx, t, u); return { id: 'A', fresk: 1 }; }
  // sıva maskesi: saray kapısından (görüntüde ~x .52, y .5) dışa doğru, düşük frekanslı tek parça kenar
  plasterWipe(ctx, c => aVase(c, t, u), c => aFresco(c, t, u), m, .52, .5);
  return { id: 'A', fresk: m };
}

// =================== B: Nikopolis ders odası (orta). F02–F04 ===================
// Epiktetos solda oturur (sağa bakar), bacakları himationla ayak bileğine kadar örtülü (bacak ayrıntısı yok), yanında değnek.
// Gençler sağda farklı yükseklikte (tabure, sıra, ayakta): saf okunmasın; siluetler birbirine değmez. Arrianos öne, tabureye oturmuş, dizinde mumlu tablet.
const B_FL = 900;
function tablet(G, Wm, c, ang, w, h, open) { // mumlu tablet (dünya koordinatı), dizin üstünde yatık
  const g = G.g; g.save(); g.setTransform(Wm); g.translate(c[0], c[1]); g.rotate(ang);
  G.part(x => x.rect(-w / 2, -h / 2, w, h), { fill: '#8A5A34', cutW: 2 / G.LWK });
  G.part(x => x.rect(-w / 2 + 4, -h / 2 + 3, w - 8, h - 6), { fill: '#4A2E1C', cut: false });
  if (G.pass === 'fig') { g.strokeStyle = 'rgba(201,150,100,.7)'; g.lineWidth = 1.2; for (let i = 0; i < Math.round(open * 4); i++) { g.beginPath(); g.moveTo(-w / 2 + 8, -h / 2 + 7 + i * 5); g.lineTo(-w / 2 + 8 + (w - 18) * (i === Math.round(open * 4) - 1 ? (open * 4) % 1 || 1 : 1), -h / 2 + 7 + i * 5); g.stroke(); } }
  g.restore();
}
function sceneB(ctx, t) {
  const P = ZAMAN.planId('B'), tG = Wd('F02', 'Gençler'), tK = Wd('F02', 'konuşuyor.'), tY = Wd('F03', 'yazıyor.'), tAr = Wd('F03', 'Arrianos;'), tYa = Wd('F04', 'yazdım."'), tSo = Wd('F04', 'söylediyse,');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  // kamera: geniş-orta; 'Arrianos'ta Arrianos'a doğru kayar
  const ar = ramp(t, tAr - .3, tAr + 1.6, E.io2);
  camAt(ctx, lerp(lerp(990, 1010, u), 900, ar), lerp(540, 560, ar), lerp(1.0, 1.12, ar) + .03 * u);
  epkGlaze(ctx, { x: 760, y: 520, r: 1300 });
  wallBand(ctx, 120);
  // pencere: gün ışığı, yüksek (haç olmasın: tek dikme yok, düz açıklık)
  ctx.fillStyle = 'rgba(214,170,120,.30)'; ctx.fillRect(1180, 230, 150, 120); ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(1180, 230, 150, 120);
  epkFloor(ctx, B_FL);
  // kandil yerde, Epiktetos'un önünde (başın arkasında değil)
  clayLamp(ctx, 700, B_FL - 6, 1.6, t);
  // Epiktetos: oturur; 'konuşuyor'da yakın eli dizden göğüs altına kalkar (açık avuç), ağız konuşma ritminde
  const sE = 6.6, ex = 420, ey = B_FL - 27 * sE;
  stool(ctx, ex - 10, B_FL, 150, 27 * sE - 10);
  // değnek: tabureye dayalı, tek düz çubuk (yatay parça yok)
  ctx.strokeStyle = '#5A2C16'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(250, B_FL - 4); ctx.lineTo(300, B_FL - 430); ctx.stroke();
  const gest = ramp(t, tK - .2, tK + .6, E.io2) * (1 - .5 * ramp(t, tAr, tAr + 1, E.io2)) + .6 * ramp(t, tSo - .2, tSo + .6, E.io2) * (1 - ramp(t, tYa, tYa + .8, E.io2));
  const talk = (t > tK - .3) ? .18 + .14 * Math.sin(t * 7.3) * Math.sin(t * 2.1) : 0;
  const fE = { x: ex, y: ey, s: sE, dir: 1, sty: STY_EPK, lk: LK_EPK, seed: 3, idle: .5, extra: longDrape(LK_EPK.himCol),
    p: { torso: .06, neck: .08, head: .1, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: gest > .5 ? 'open' : 'flat', handF: 'flat', mouthOpen: Math.max(0, talk) * .8 },
    ik: { fN: [ex + 26 * sE, B_FL - 3, 0], fF: [ex + 25.4 * sE, B_FL - 3, 0] } }; // uzak bacak yakın etekin arkasında (bacak ayrıntısı görünmez)
  { const { J, M } = joints(ctx, fE); const kn = jointPt(ctx, M, J.LN.knee), sh = jointPt(ctx, M, J.shoulder);
    fE.ik.hN = lerp2([kn[0] - 30, kn[1] - 18], [sh[0] + 120, sh[1] + 70], gest); }
  figure(ctx, fE);
  // Arrianos: tabureye oturmuş, sola bakar, dizinde tablet; 'yazıyor'da ve 'yazdım'da kalem yazar; 'Arrianos'ta başını kaldırır
  const sA = 6.0, axp = 1020, ayp = B_FL - 23 * sA;
  stool(ctx, axp + 8, B_FL, 120, 23 * sA - 10);
  const wrA = ramp(t, tY - 1.4, tY + .6, E.lin) * (1 - ramp(t, tAr - .2, tAr + .3, E.io2)) + ramp(t, Wd('F04', 'elimden') - .2, tYa + .6, E.lin);
  const look = ramp(t, tAr - .2, tAr + .5, E.io2) * (1 - ramp(t, tAr + 2.4, tAr + 3.2, E.io2));
  const fA = { x: axp, y: ayp, s: sA, dir: -1, sty: STY_EPK, lk: lkGenc(0), seed: 11, idle: .4,
    p: { torso: .22 - .14 * look, neck: .2 - .12 * look, head: .3 - .3 * look, hipN: 1.55, knN: 1.65, hipF: 1.45, knF: 1.6, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true },
    ik: { fN: [axp - 22 * sA, B_FL - 3, 0], fF: [axp - 18 * sA, B_FL - 3, 0] } };
  const Wm = ctx.getTransform();
  { const { J, M } = joints(ctx, fA); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
    const tc = lerp2(hip, kn, .62); tc[1] -= 22;
    const wob = Math.sin(t * 9) * 6 * (wrA > 0 && wrA < 1 ? 1 : 0);
    fA.ik.hN = [tc[0] + 30 - 50 * (wrA % 1) + wob, tc[1] - 26 + Math.sin(t * 13) * 3 * (wrA > 0 && wrA < 1 ? 1 : 0)];
    fA.ik.hF = [tc[0] + 38, tc[1] + 6];
    fA.preArm = (G, J2) => { G.drapeCol = lkGenc(0).himCol; lapDrape(G, J2); tablet(G, Wm, tc, .05, 74, 42, clamp(wrA)); };
    fA.extra = (G, J2) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fA.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 4, h[1] - 14); g.lineTo(h[0] - 20, h[1] + 14); g.stroke(); g.restore(); };
  }
  figure(ctx, fA);
  // sıra (bank) ve iki genç: biri dik oturur, biri öne eğik dirseği dizinde; yükseklik ve duruş farklı
  ctx.fillStyle = SK.clay; ctx.fillRect(1250, B_FL - 160, 420, 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(1250, B_FL - 160, 420, 16);
  ctx.fillStyle = SK.clayD; ctx.fillRect(1268, B_FL - 144, 14, 144); ctx.fillRect(1636, B_FL - 144, 14, 144);
  const s2 = 5.6;
  [[1360, 1, .02, .05, 'flat'], [1600, 2, .1, -.05, 'flat']] /* öne eğik oturan dizi saf okunmasın: ikisi de dik, baş farklı açıda */.forEach(([x, i, tor, hd, hn]) => {
    const f = { x, y: B_FL - 166 - 4 * s2 + 22, s: s2, dir: -1, sty: STY_EPK, lk: lkGenc(i), seed: 20 + i, idle: .6, extra: drape(lkGenc(i).himCol),
      p: { torso: tor, neck: .06, head: hd, handN: hn, handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [x - 20 * s2, B_FL - 3, 0], fF: [x - 15 * s2, B_FL - 3, 0] } };
    const { J, M } = joints(ctx, f); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
    f.ik.hN = i === 2 ? [kn[0] + 6, kn[1] - 40] : lerp2(hip, kn, .7).map((v, k) => v - (k ? 14 : 0)); f.ik.hF = lerp2(hip, kn, .5);
    figure(ctx, f);
  });
  // dördüncü genç: 'Gençler'de sağdan girer (adım çözücü), sıranın arkasında ayakta durur
  const go = ramp(t, tG - .2, tG + 2.4, E.lin), stn = ramp(t, tG + 2.0, tG + 2.6, E.io2), wx = lerp(2050, 1800, E.out2(go));
  walkScene(ctx, null, wx, 5.4, t, -1, { noCam: true, ground: groundOf(() => B_FL), sty: STY_EPK, lk: lkGenc(3), stand: stn, lean: .04, p: { mouthFlat: true }, extra: null });
}

// =================== C: yakın; Epiktetos'un yüzü ve toprak kandil. G12. Bacak görünmez ===================
function sceneC(ctx, t) {
  const P = ZAMAN.planId('C'), tBa = Wd('G12', 'Bacağım'), tKo = Wd('G12', 'Köle!'), tKi = Wd('G12', 'kızacaksın?"'), tEp = Wd('G12', 'Epiktetos');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(980, 1010, E.sine(u)), lerp(560, 545, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
  epkGlaze(ctx, { x: 1300, y: 640, r: 1100, warm: 'rgba(150,88,50,.45)' });
  // kandil: yüzün önünde, çene hizasının altında (başın arkasında ışık yok: hale okunmasın)
  const lamp = [1180, 700];
  const flick = ramp(t, tKo - .05, tKo + .25, E.out3) * (1 - ramp(t, tKo + .5, tKo + 1.6, E.io2)) + .3 * ramp(t, tBa - .1, tBa + .3, E.out3) * (1 - ramp(t, tBa + .4, tBa + 1.2, E.io2));
  // raf: kandil düz bir sıvı yüzeyde değil, alçak bir taş rafta
  ctx.fillStyle = '#5A2C16'; ctx.fillRect(900, lamp[1] + 44, 760, 34); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(900, lamp[1] + 44, 760, 34);
  // 'Köle!'de baş hafif kalkar, kaş iner; 'kızacaksın'da göz hafif kısılır; 'Epiktetos'ta (cevap) bakış kandilden ileriye
  const up = ramp(t, tKo - .15, tKo + .35, E.out3), ans = ramp(t, tEp - .2, tEp + .6, E.io2), ki = ramp(t, tKi - .1, tKi + .5, E.io2);
  const s = 24;
  const fS = { x: 520, y: 1480, s, dir: 1, sty: STY_EPK, lk: LK_EPK, seed: 5, idle: .3, noFarArm: true, faceW: 1.1, extra: shoulderCloak(LK_EPK.himCol),
    p: { torso: .12, neck: .14 - .06 * up, head: .2 - .05 * ans - .14 * up, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: 'flat', scowl: .25 * up, brow: -.1 * up, mouthFlat: true, blink: ki * .35 } };
  fS.ik = { hN: [lamp[0] - 420, lamp[1] + 420] };
  shadedFigure(ctx, fS, { tint: 'rgba(70,40,26,.12)', light: { x: lamp[0] - 30, y: lamp[1] - 90, r: 520, c: 'rgba(255,170,96,A)', a: .22 + .08 * flick } });
  clayLamp(ctx, lamp[0], lamp[1], 3.4, t, { flick });
}

// =================== kare düzeni ===================
const EPK_KAPI = { A: sceneA, B: sceneB, C: sceneC, D: sceneD };
function epkKapiDraw(ctx, t) { // yalnız kapı düzeni; filmde çağrılmaz
  const p = ZAMAN.plan(t); if (!p) return {};
  ctx.save(); const r = EPK_KAPI[p.id](ctx, t) || {}; ctx.restore();
  return { id: p.id, ...r };
}
function epkKapiPost(ctx, fi, o = {}) { // kapının son işlemi; film film.js post'unu kullanır (Sokrates dersi: post ezilmesin)
  // tur 2: vazo dünyası da açık zemin; kil dokusu hafif, vinyet açık (TEX.vigL)
  const fr = o.fresk || 0;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'multiply';
  if (fr < 1) { ctx.globalAlpha = .28 * (1 - fr); ctx.drawImage(TEX.clay, 0, 0, CW, CH); ctx.globalAlpha = .35 * (1 - fr); ctx.drawImage(TEX.plaster, 0, 0, CW, CH); }
  if (fr > 0) { ctx.globalAlpha = .55 * fr; ctx.drawImage(TEX.plaster, 0, 0, CW, CH); }
  ctx.globalCompositeOperation = 'source-over';
  ctx.globalAlpha = .75; ctx.drawImage(TEX.vigL, 0, 0, CW, CH);
  const g = Math.floor(fi / 2), r = rng(g + 1), L = TEX.grain.length;
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = .05;
  const ox = -r() * 512, oy = -r() * 512, tile = TEX.grain[g % L];
  for (let y = oy; y < CH; y += 512) for (let x = ox; x < CW; x += 512) ctx.drawImage(tile, x, y);
  ctx.restore();
}
