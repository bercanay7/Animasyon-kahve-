// Aristoteles üslup kapısı (K3). Seri kararı: açık zeminde kırmızı figür (beyaz zeminli lekythos geleneği; karanlık zemin yok).
// Figür dili: kırmızı figür kili + koyu dış kontur (STY_ARI.contourPx). Sokrates'e ait anlar (kâse, örtülü figür) lekythos çizgisiyle (bu kapıda yok).
// Planlar gerçek zaman çizelgesine bağlı (zaman.js: S/Se/Wd). Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
// Yürüyüş: araclar/hareket (lib/hareket.js kopyası): basan ayak yerde sabit, faz ve x aynı go(t) integralinden.
'use strict';
const Qs = new URLSearchParams(location.search);
const CW = DW, CH = DH;
function baseView(ctx) { ctx.setTransform(RS, 0, 0, RS, 0, 0); }
function camAt(ctx, fx, fy, z, sx = W / 2, sy = H / 2) { ctx.translate(sx, sy); ctx.scale(z, z); ctx.translate(-fx, -fy); }
const LY = {};
function layer(n) {
  if (!LY[n]) LY[n] = makeCanvas(CW, CH);
  const x = LY[n].getContext('2d');
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.filter = 'none';
  x.clearRect(0, 0, CW, CH);
  return x;
}
function jointPt(ctx, M, q) { const sp = M.transformPoint(new DOMPoint(q[0], q[1])); const r = ctx.getTransform().inverse().transformPoint(sp); return [r.x, r.y]; }
function joints(ctx, f) { let J = null, M = null; figure(ctx, { ...f, alpha: 0, jointsOnly: true, onJoints: (j, m) => { J = j; M = m; } }); return { J, M }; }
function shadedFigure(ctx, f, o = {}) {
  const T = ctx.getTransform(), lx = layer('fig');
  lx.setTransform(T); const J = figure(lx, f);
  lx.globalCompositeOperation = 'source-atop';
  if (o.tint) { lx.fillStyle = o.tint; lx.fillRect(-4000, -4000, 12000, 12000); }
  lx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = o.a ?? 1; ctx.drawImage(LY.fig, 0, 0); ctx.restore();
  return J;
}

// ---- palet: açık zemin (Epiktetos K3 tur 2'nin açık pişmiş toprak / krem zemini) ----
const SK = {
  ground: '#E2C7A0', groundL: '#EFDDBE', groundD: '#C9A078', floor: '#B4835A', clay: '#C9703F', clayL: '#DB8655', clayD: '#A24E2B', dil: '#7A3A22', ink: '#0E0907',
  sky: '#F1E4C8', skyH: '#E7CFA6', hill: '#CDA67C', hillD: '#B98D64', papyrus: '#EFE0BC', papyrusD: '#CDB88C', seal: '#B3241D', sealL: '#D9473A', sealD: '#6E120E',
  navy: '#101B33', ivory: '#F3EAD7', sepia: '#4A3020',
};
const STY_ARI = { ...STY.red, eye: '#3A1E10', contourPx: 2.2 };
const PAL_ARI = { skin: '#C9703F', line: '#0E0907', hair: '#3E322B', hairLine: '#A88E78', eye: '#4A2412' }; // ¾ baş, kırmızı figür (kır saç: koyu sır + açık kır çizgi)
function lightGround(ctx, o = {}) {
  ctx.fillStyle = SK.groundD; ctx.fillRect(-4000, -4000, 12000, 12000);
  const g = ctx.createRadialGradient(o.x ?? 960, o.y ?? 480, 0, o.x ?? 960, o.y ?? 480, o.r ?? 1300);
  g.addColorStop(0, SK.groundL); g.addColorStop(.55, SK.ground); g.addColorStop(1, SK.groundD);
  ctx.fillStyle = g; ctx.fillRect(-4000, -4000, 12000, 12000);
}

// ---- kişiler ----
// profil saçı: kısa, kulak açıkta, ensede bitmez (kel değil; Sokrates'in kel başından ayrışır)
const HAIR_ARI = [[5.0, -10.2], [5.7, -11.2], [5.1, -12.4], [3.4, -13.8], [.6, -14.5], [-2.7, -14.2], [-5.5, -12.4], [-6.9, -9.6], [-7.3, -6.4], [-7.0, -3.6], [-5.6, -2.8], [-4.4, -3.6], [-3.4, -5.4], [-2.6, -8.2], [-1.0, -9.6], [.8, -9.7], [2.6, -10.3]];
const BEARD_ARI = [[5.95, -3.55], [4.6, -3.75], [2.4, -4.15], [.1, -4.7], [-.6, -2.2], [.2, .2], [1.4, 1.0], [2.6, 1.7], [4.0, 2.05], [5.4, 1.9], [6.4, 1.0], [6.6, -.8], [6.15, -2.6]]; // kısa, düzgün sakal (Lysippos tipi)
const LK_ARI = { rf: true, smooth: true, noBand: true, beard: 'short', beardPts: BEARD_ARI, old: true, hairCol: '#3E322B', hairPts: HAIR_ARI, noCurls: true, noInner: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#5E2C18', noHemBand: true, noBelt: true };
// öğrenciler (adsız): genç, sakalsız ya da ince sakallı, düz kısa saç; khiton + himation
const lkOgr = i => ({ rf: true, smooth: true, noBand: true, noInner: true, beard: i === 1 ? 'short' : null, beardPts: i === 1 ? BEARD_ARI : null, hair: 'nape', hairPts: [HAIR_MOD, HAIR_RF_N, HAIR_MOD][i % 3], noCurls: true, garment: 'robe', himation: true,
  robeCol: ['#9A5230', '#B26A40', '#B0643A'][i % 3], himCol: ['#7A3A1E', '#3E2016', '#6A3018'][i % 3], // tur 2: himation tonları ayrışır (Aristoteles #5E2C18)
  noHemBand: true, noBelt: true, jaw: i !== 1 });
// kâtip (adsız) ve kapıdan çıkan (adsız): kısa khiton değil, uzun sade khiton; sakalsız
// kâtibin saçı (tur 2): kısa, alt kenarı kıvrımlı (dalgalı), kulağın üstünde biter; yuvarlak düz kenarlı 'miğfer' okunmasın
const HAIR_KAT = [[5.0, -10.2], [5.7, -11.2], [5.1, -12.4], [3.4, -13.8], [.6, -14.5], [-2.7, -14.2], [-5.5, -12.4], [-6.9, -9.6], [-7.1, -6.6], [-6.3, -5.6], [-5.9, -6.7], [-5.1, -5.9], [-4.6, -7.2], [-3.8, -6.9], [-3.2, -8.1], [-2.3, -7.9], [-1.6, -9.3], [-.6, -9.0], [.4, -10.0], [1.5, -9.8], [2.6, -10.5], [3.6, -10.2]];
const LK_KAT = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_KAT, noCurls: true, garment: 'robe', robeCol: '#9A5230', himation: true, himCol: '#7A3A22', noHemBand: true, noBelt: true, jaw: true };
const LK_AZT = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_KAT, noCurls: true, garment: 'short', khiton: { col: '#7A3A22', edge: 1.1 }, noBelt: true, noHemBand: true, jaw: true }; // tur 2: sakalsız genç, kısa kıvrım kenarlı saç, kısa iş khitonu (Aristoteles'e benzemesin)
const PAL_AZT = { skin: '#C9703F', line: '#0E0907', hair: '#2A1C14', hairLine: '#7A5A44', eye: '#4A2412' };
// elde torba (bilek yerelinde, aşağı sarkar): ağzı bağlı küçük çuval
const sackHold = G => { G.part(c => spline(c, [[-1.6, 5.4], [1.6, 5.4], [3.6, 8.4], [4.0, 12.6], [2.2, 15.0], [-2.4, 15.0], [-4.0, 12.4], [-3.4, 8.4]], true, .8), { fill: '#B08A5A', cutW: .3 }); G.paint(c => { c.moveTo(-1.8, 6.6); c.quadraticCurveTo(0, 7.4, 1.8, 6.6); }, '#0E0907', .3, false); };

// ---- yürüyüş (araclar/hareket) → motor figürü ----
// figür uzayı (hareket): ayak y=120, kalça x=40; motor: köken leğen, bacak 23+22. Ölçek o = s·45/46.
function yurur(o) { return HAREKET.yuruyusYolu(HAREKET.yuruyus({ tip: o.tip || 'surun' }), { t0: o.t0, t1: o.t1, x0: o.x0, yon: o.dir, olcek: o.s * 45 / 46, go: o.go }); }
function walkerFig(st, gy, s, dir, f) {
  const o = s * 45 / 46, P = st.poz, sc = q => [st.x + (q[0] - 40) * o * dir, gy + (q[1] - 120) * o];
  const hip = sc(P.kalca), u = ((st.faz % 1) + 1) % 1, gv = st.go;
  const foot = a => { const q = sc(a.bilek); return [q[0], q[1], -a.egim * PI / 180]; };
  const sw = Math.cos(TAU * (u - .08)) * .3 * gv;
  return { ...f, x: hip[0] - .3 * s * dir, y: hip[1] + .6 * s, s, dir,
    p: { torso: .05 + .015 * Math.sin(TAU * u * 2), neck: .02, head: 0, shN: -sw, elN: .25 + Math.max(0, sw) * .6, shF: sw, elF: .25 + Math.max(0, -sw) * .6, handN: 'flat', handF: 'flat', mouthFlat: true, ...(f.p || {}) },
    ik: { fN: foot(P.ayaklar[0]), fF: foot(P.ayaklar[1]), ...(f.ik || {}) } };
}
// küçük kapalı rulo (elde): hold kancası (bilek yerelinde)
const rollHold = G => { G.part(c => c.roundRect(-6.5, 3.2, 13, 2.6, 1.2), { fill: SK.papyrus, cutW: .3 }); G.paint(c => { c.moveTo(-6.5, 4.5); c.lineTo(6.5, 4.5); }, SK.papyrusD, .2, false); };

// ---- mimari: taş açık krem + seyreltik sepya çizgi (beyaz zemin dili); figürler kırmızı figür kili. Figür ile mimari aynı kil olunca figür sütuna karışıyordu ----
const ST = { stone: '#EBDDBF', stoneD: '#D9C49C', line: '#5A3E2A', flute: 'rgba(90,62,42,.32)', inner: '#CFAE84', roof: '#B86A40' };
function stoaColumn(ctx, x, y0, y1, w) { // Dor sütunu
  ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = Math.max(1.4, w * .05);
  ctx.beginPath(); ctx.moveTo(x - w * .5, y1); ctx.lineTo(x - w * .4, y0 + w * .3); ctx.lineTo(x + w * .4, y0 + w * .3); ctx.lineTo(x + w * .5, y1); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x - w * .62, y0 + w * .3); ctx.quadraticCurveTo(x, y0 + w * .55, x + w * .62, y0 + w * .3); ctx.lineTo(x + w * .62, y0 + w * .12); ctx.lineTo(x - w * .62, y0 + w * .12); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillRect(x - w * .68, y0 - w * .1, w * 1.36, w * .22); ctx.strokeRect(x - w * .68, y0 - w * .1, w * 1.36, w * .22);
  ctx.strokeStyle = ST.flute; ctx.lineWidth = Math.max(1, w * .03);
  for (const k of [-.24, -.08, .08, .24]) { ctx.beginPath(); ctx.moveTo(x + k * w, y1 - 4); ctx.lineTo(x + k * w * .82, y0 + w * .62); ctx.stroke(); }
  ctx.fillStyle = 'rgba(160,120,80,.16)'; ctx.fillRect(x + w * .18, y0 + w * .6, w * .26, y1 - y0 - w * .7); // gölge yanı (sağ)
}
// stoa (gezinti yolu): iç duvar gölgede, sütun dizisi, arşitrav, triglifli friz, kiremit dam, basamak
function stoa(ctx, x0, x1, y, h, w, n) {
  const top = y - h;
  ctx.fillStyle = ST.inner; ctx.fillRect(x0, top, x1 - x0, h);
  ctx.fillStyle = 'rgba(122,82,52,.16)'; for (let i = 0; i < n - 1; i++) { const cx = lerp(x0 + w, x1 - w, (i + .5) / (n - 1)); ctx.fillRect(cx - w * .45, top + h * .3, w * .9, h * .7); } // iç duvarda kapı aralıkları
  for (let i = 0; i < n; i++) stoaColumn(ctx, lerp(x0 + w, x1 - w, i / (n - 1)), top, y, w);
  ctx.strokeStyle = ST.line; ctx.lineWidth = Math.max(1.6, w * .05);
  ctx.fillStyle = ST.stone; ctx.fillRect(x0 - w * .5, top - w * .55, x1 - x0 + w, w * .55); ctx.strokeRect(x0 - w * .5, top - w * .55, x1 - x0 + w, w * .55);
  ctx.fillStyle = ST.stoneD; ctx.fillRect(x0 - w * .5, top - w * 1.0, x1 - x0 + w, w * .45); ctx.strokeRect(x0 - w * .5, top - w * 1.0, x1 - x0 + w, w * .45);
  ctx.strokeStyle = 'rgba(90,62,42,.6)'; ctx.lineWidth = Math.max(1, w * .03); for (let gx = x0; gx < x1; gx += w * .9) { ctx.beginPath(); ctx.moveTo(gx, top - w * .97); ctx.lineTo(gx, top - w * .58); ctx.moveTo(gx + w * .14, top - w * .97); ctx.lineTo(gx + w * .14, top - w * .58); ctx.stroke(); }
  ctx.fillStyle = ST.roof; ctx.beginPath(); ctx.moveTo(x0 - w * .8, top - w); ctx.lineTo(x0 - w * .2, top - w * 1.7); ctx.lineTo(x1 + w * .2, top - w * 1.7); ctx.lineTo(x1 + w * .8, top - w); ctx.closePath(); ctx.fill(); ctx.strokeStyle = ST.line; ctx.lineWidth = Math.max(1.6, w * .05); ctx.stroke();
  ctx.strokeStyle = 'rgba(90,62,42,.35)'; ctx.lineWidth = Math.max(1, w * .03); for (let gx = x0; gx < x1; gx += w * .55) { ctx.beginPath(); ctx.moveTo(gx, top - w * 1.02); ctx.lineTo(gx + w * .22, top - w * 1.66); ctx.stroke(); }
  ctx.fillStyle = ST.stoneD; ctx.fillRect(x0 - w * .6, y, x1 - x0 + w * 1.2, w * .28); ctx.strokeStyle = ST.line; ctx.lineWidth = Math.max(1.4, w * .04); ctx.strokeRect(x0 - w * .6, y, x1 - x0 + w * 1.2, w * .28);
}
// çınar (Lykeion korusu): kalın gövde, dalgalı yuvarlak taç (servi değil: mezarlık okunmasın)
function planeTree(ctx, x, y, h, seed, o = {}) {
  const r = rng(seed), lw = o.lw || 2.2;
  ctx.fillStyle = o.trunk || '#8A5A38'; ctx.strokeStyle = o.line || ST.line; ctx.lineWidth = lw;
  ctx.beginPath(); ctx.moveTo(x - h * .05, y); ctx.quadraticCurveTo(x - h * .03, y - h * .4, x - h * .1, y - h * .62); ctx.lineTo(x - h * .04, y - h * .64); ctx.quadraticCurveTo(x, y - h * .5, x + h * .05, y - h * .66); ctx.lineTo(x + h * .1, y - h * .63);
  ctx.quadraticCurveTo(x + h * .04, y - h * .42, x + h * .06, y); ctx.closePath(); ctx.fill(); ctx.stroke();
  const pts = [], N = 26;
  for (let i = 0; i < N; i++) { const a = i / N * TAU, rr = h * (.33 + .05 * Math.sin(a * 5 + seed) + .03 * r()); pts.push([x + Math.cos(a) * rr * 1.2, y - h * .8 + Math.sin(a) * rr * .78]); }
  ctx.fillStyle = o.crown || '#A9814F'; ctx.beginPath(); spline(ctx, pts, true, .8); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(90,62,42,.4)'; ctx.lineWidth = lw * .7;
  for (let i = 0; i < 16; i++) { const a = r() * TAU, rr = h * .24 * Math.sqrt(r()), cx = x + Math.cos(a) * rr * 1.2, cy = y - h * .8 + Math.sin(a) * rr * .7; ctx.beginPath(); ctx.arc(cx, cy, h * .045, PI * 1.1, PI * 1.9); ctx.stroke(); }
}
// Akropolis: kaya + Parthenon (uzak, soluk taş)
function acropolis(ctx, x, y, k) {
  crag(ctx, [[x - 330 * k, y + 16], [x - 250 * k, y - 20 * k], [x - 200 * k, y - 88 * k], [x - 140 * k, y - 100 * k], [x + 170 * k, y - 104 * k], [x + 230 * k, y - 90 * k], [x + 280 * k, y - 24 * k], [x + 360 * k, y + 16]], { fill: '#C9A47A', line: 'rgba(90,62,42,.7)', seed: 21, wob: 5 * k, strata: 2, lobes: 2, lw: 2, strataCol: 'rgba(90,62,42,.28)' });
  temple(ctx, x + 10 * k, y - 100 * k, .4 * k, 8, '#E6D5B2', 'rgba(90,62,42,.55)');
  ctx.save(); ctx.translate(x + 10 * k, y - 100 * k); ctx.scale(.4 * k, .4 * k); ctx.strokeStyle = 'rgba(90,62,42,.75)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-145, -152); ctx.lineTo(0, -196); ctx.lineTo(145, -152); ctx.closePath(); ctx.strokeRect(-139, -152, 278, 152); ctx.stroke(); ctx.restore();
}
function skyLight(ctx, y1 = 760) { const sg = ctx.createLinearGradient(0, -200, 0, y1); sg.addColorStop(0, '#F5EBD5'); sg.addColorStop(1, '#E9D2AA'); ctx.fillStyle = sg; ctx.fillRect(-400, -400, 2800, y1 + 400); }

// =================== K: ayrıntı (A01) — kuryenin eli, açılan vasiyet, kırmızı mühür; arkada bastırılmış büst. Kapak B'nin karesi ===================
// Kare biriminde (1920). Kapakta açıklık 1 (tam açık). Rulonun sarılı ucu dikey silindir, el onu yandan kavrar (dört parmak önde, başparmak arkada):
// "elde belge" okunsun; başparmak yukarı (beğeni), dikey yumruk (siyasi selam), açık avuç (dua / yemin) okunmasın.
const KP = { roll: [700, 806], w: 660, h: 194, tilt: -.07, seal: [1222, 815], sealR: 46, bust: [1590, 392], bustS: 23 };
function sheetPt(u, v) { const c = Math.cos(KP.tilt), s = Math.sin(KP.tilt); return [KP.roll[0] + u * c - v * s, KP.roll[1] + u * s + v * c]; }
function papyrusSheet(ctx, open) {
  const [x0, y0] = KP.roll, w = KP.w * open + 40, h = KP.h;
  ctx.save(); ctx.translate(x0, y0); ctx.rotate(KP.tilt);
  const top = [], bot = [];
  for (let i = 0; i <= 16; i++) { const u = i / 16, x = u * w; top.push([x, -h / 2 + Math.sin(u * 5.2) * 3.5]); bot.push([x, h / 2 + Math.sin(u * 4.4 + 1) * 4]); }
  ctx.beginPath(); ctx.moveTo(...top[0]); for (const q of top) ctx.lineTo(...q); for (const q of bot.slice().reverse()) ctx.lineTo(...q); ctx.closePath();
  const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#F8EDCF'); g.addColorStop(1, SK.papyrus);
  ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.stroke();
  ctx.strokeStyle = 'rgba(160,130,80,.16)'; ctx.lineWidth = 1.2; for (let k = 0; k < 8; k++) { const y = -h / 2 + 14 + k * (h - 28) / 7; ctx.beginPath(); ctx.moveTo(30, y); ctx.lineTo(w - 10, y + 2); ctx.stroke(); }
  // tur 3: kapak 'AZAT' diyor; rulo da azat satırı: DL V.14 (kaynak/diogenes_laertios_V_1-35_grc.txt, satır 79'dan kopyalandı, aksanlar düşürüldü):
  // εἶναι δὲ καὶ Ἀμβρακίδα ἐλευθέραν καὶ δοῦναι αὐτῇ, ὅταν ἡ παῖς ἐκδοθῇ, πεντακοσίας δραχμὰς. Bitişik yazı (scriptio continua), kesintisiz.
  const lines = ['ΕΙΝΑΙΔΕΚΑΙΑΜΒΡΑΚΙΔΑ', 'ΕΛΕΥΘΕΡΑΝΚΑΙΔΟΥΝΑΙ', 'ΑΥΤΗΟΤΑΝΗΠΑΙΣΕΚΔΟ', 'ΘΗΠΕΝΤΑΚΟΣΙΑΣΔΡΑΧΜΑΣ'];
  ctx.save(); ctx.beginPath(); ctx.rect(36, -h / 2, w - 50, h); ctx.clip();
  lines.forEach((s, i) => dipinto(ctx, s, 58, -h / 2 + 34 + i * 42, 23, { col: 'rgba(58,36,22,.8)', align: 'left', w: .1, seed: 3 + i }));
  ctx.restore();
  ctx.restore();
  // sarılı uç (sol): dikey silindir
  ctx.save(); ctx.translate(x0, y0); ctx.rotate(KP.tilt);
  ctx.fillStyle = SK.papyrusD; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.roundRect(-30, -h / 2 - 16, 50, h + 32, 20); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(74,48,32,.5)'; ctx.lineWidth = 1.6; for (const dx of [-16, -3, 9]) { ctx.beginPath(); ctx.moveTo(dx, -h / 2 - 10); ctx.lineTo(dx, h / 2 + 10); ctx.stroke(); }
  ctx.restore();
}
// kırmızı mühür: yuvarlak, kabartma (sırt ışığı + basılı iç halka + nokta halkası); damla/akıntı yok, amblem yok
function seal(ctx, x, y, r) {
  ctx.save(); ctx.translate(x, y);
  ctx.fillStyle = 'rgba(70,30,15,.22)'; ctx.beginPath(); ctx.ellipse(4, 6, r * 1.02, r * .96, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = SK.seal; ctx.beginPath(); for (let i = 0; i <= 28; i++) { const a = i / 28 * TAU, rr = r * (1 + .03 * Math.sin(a * 6 + 1.3)); ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } ctx.closePath(); ctx.fill();
  ctx.strokeStyle = SK.sealD; ctx.lineWidth = Math.max(2, r * .06); ctx.stroke();
  ctx.strokeStyle = SK.sealL; ctx.lineWidth = r * .12; ctx.beginPath(); ctx.arc(0, 0, r * .74, PI * .95, PI * 1.75); ctx.stroke();
  ctx.strokeStyle = SK.sealD; ctx.lineWidth = r * .07; ctx.beginPath(); ctx.arc(0, 0, r * .6, 0, TAU); ctx.stroke();
  ctx.fillStyle = SK.sealD; for (let i = 0; i < 10; i++) { const a = i / 10 * TAU; ctx.beginPath(); ctx.arc(Math.cos(a) * r * .4, Math.sin(a) * r * .4, r * .06, 0, TAU); ctx.fill(); }
  ctx.restore();
}
// kuryenin eli: kırmızı figür kili + koyu kontur, kuryenin koyu lacivert-gri yeni; soldan yatay gelen ön kol; avuç silindirin arkasında, dört parmak önünde yatay şeritler
function courierHand(ctx, k = 1) {
  const c = sheetPt(-5, 30); // silindirin alt yarısı
  ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(KP.tilt); ctx.scale(k, k);
  // tur 3 (engelleyici düzeltme): düz siyah çıplak kol kalktı ("KÖLE DEDİ." altında siyah uzuv ırk temelli köleliğe gönderme okunabilirdi).
  // El serinin kırmızı figür ten tonunda (kil, koyu dış kontur); kol kuryenin giysisi: koyu lacivert-gri yün yen ve manşet. Kol yine soldan, yatay girer.
  const SL = '#3B4352', SLD = '#262C38', CL = SK.clay, INK = SK.ink;
  const fs = (fill, lw = 3) => { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw / k; ctx.stroke(); };
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  // yen: sol kenardan bileğe, hafif genişleyen kumaş; kıvrım çizgileri
  ctx.beginPath(); spline(ctx, [[-1100, -150], [-700, -96], [-250, -50], [-150, -40], [-150, 92], [-260, 98], [-700, 86], [-1100, 40]], true, .5); fs(SL);
  ctx.strokeStyle = 'rgba(160,175,195,.35)'; ctx.lineWidth = 2.5 / k; for (const [x0, y0, x1, y1] of [[-900, -100, -560, -40], [-760, 70, -420, 40], [-520, -60, -300, -20], [-430, 76, -250, 60]]) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + 10, x1, y1); ctx.stroke(); }
  // bilek (kil) yenin altından çıkar, avuç silindirin solunda/arkasında
  ctx.beginPath(); spline(ctx, [[-170, -28], [-120, -26], [-70, -40], [-32, -46], [-30, 76], [-72, 92], [-120, 84], [-170, 80]], true, .6); fs(CL);
  // manşet: bileğin üstünde koyu kumaş bandı
  ctx.beginPath(); ctx.roundRect(-196, -48, 56, 146, 14); fs(SLD);
  // parmaklar: silindirin önünde dört kısa, kalın, yuvarlak uçlu boğum (kil, koyu kontur); uçlar silindirin sağ kenarında arkaya döner
  for (let i = 0; i < 4; i++) { const y = -40 + i * 23, L = 46 - Math.abs(i - 1.2) * 3;
    ctx.beginPath(); ctx.moveTo(-40, y - 11); ctx.quadraticCurveTo(-40 + L * .6, y - 13, -40 + L, y - 7); ctx.quadraticCurveTo(-40 + L + 7, y + 1, -40 + L - 1, y + 10); ctx.quadraticCurveTo(-40 + L * .5, y + 13, -40, y + 12); ctx.closePath(); fs(CL, 2.6); }
  ctx.strokeStyle = INK; ctx.lineWidth = 1.8 / k; for (let i = 0; i < 4; i++) { const y = -40 + i * 23; ctx.beginPath(); ctx.moveTo(-40 + 30 - i * 2, y - 4); ctx.lineTo(-40 + 33 - i * 2, y + 4); ctx.stroke(); } // boğum çizgisi
  ctx.restore();
}
// büst: Lysippos tipi ¾ (kendi çizimimiz); beyaz zeminli lekythos çizgisi, bastırılmış (zeminden bir ton açık, soluk sepya)
function bust34(ctx0, x, y, s, o = {}) {
  const ctx = layer('bust'); ctx.setTransform(ctx0.getTransform()); // ayrı katmanda tam örtücü çizilir, sonra saydamlıkla basılır (iç çizgiler birbirinin içinden görünmesin)
  ctx.save(); ctx.translate(x, y); ctx.scale(-s, s); // sola bakar (yazıya ve ele)
  const pal = { skin: '#E9D7B6', line: 'rgba(92,66,46,.8)', hair: '#BFA383', hairLine: 'rgba(92,66,46,.5)', eye: 'rgba(92,66,46,.9)' };
  const G = painter(ctx);
  G.part(c => spline(c, [[-11, 3.6], [-3, 2.6], [5, 2.8], [12, 5.2], [15, 11], [11, 16], [0, 17.5], [-11, 16.2], [-15, 10.6]], true, .8), { fill: pal.skin, outline: pal.line, olW: .28 });
  G.paint(c => { c.moveTo(12.5, 5.6); c.quadraticCurveTo(4, 7.5, -5, 15.5); c.moveTo(10, 4.6); c.quadraticCurveTo(2, 6, -8.5, 12.5); c.moveTo(14, 9.5); c.quadraticCurveTo(8, 10.5, 4, 16.5); }, pal.line, .2, false);
  head34(G, { pal, neck: true, outline: true, lw: .85 });
  ctx.restore();
  ctx0.save(); ctx0.setTransform(1, 0, 0, 1, 0, 0); ctx0.globalAlpha = o.a ?? 1; ctx0.drawImage(LY.bust, 0, 0); ctx0.restore();
}
function sceneK(ctx, t, cover) {
  const P = ZAMAN.planId('K'), tV = Wd('A01', 'vasiyet'), tP = Wd('A01', 'Politika');
  baseView(ctx);
  const u = cover ? 1 : clamp((t - P.t0) / (P.t1 - P.t0));
  if (!cover) camAt(ctx, lerp(1020, 1080, E.sine(u)), lerp(600, 640, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
  // zemin: açık pişmiş toprak; en açık yer yaprağın ve mühürün arkası (tek odak), kenarlara doğru koyulaşır
  ctx.fillStyle = '#B88B62'; ctx.fillRect(-400, -400, 2800, 1900);
  const g = ctx.createRadialGradient(1120, 760, 0, 1120, 760, 1250); g.addColorStop(0, '#EAD4AE'); g.addColorStop(.45, '#D9B88E'); g.addColorStop(1, '#B4875E');
  ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1900);
  // büst: 'Politika'da bir ton belirginleşir (kapakta bastırılmış)
  const bb = cover ? 0 : ramp(t, tP - .2, tP + 1.2, E.io2);
  bust34(ctx, KP.bust[0], KP.bust[1], KP.bustS, { a: .8 + .15 * bb });
  // yaprak A01'in başından 'vasiyet'e dek açılır; mühür açılınca görünür
  const open = cover ? 1 : lerp(.3, 1, ramp(t, .5, tV + .6, E.io2)); // ilk 5 sn'de kapak B'nin vaadi: rulo açılmaya başlar, 'vasiyet'te tam açık, mühür görünür
  papyrusSheet(ctx, open);
  const su = (KP.seal[0] - KP.roll[0]) / KP.w;
  if (open >= su) seal(ctx, ...sheetPt(su * KP.w, 18), KP.sealR);
  courierHand(ctx, 1.22);
  return { id: 'K' };
}

// =================== G: geniş — Lykeion'un gezinti yolu, uzakta Akropolis; açık gün ışığı ===================
const G_FL = 842;
function sceneG(ctx, t) {
  const P = ZAMAN.planId('G'), tL = Wd('B02', 'Lykeion.');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(1090, 1150, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.12, 1.2, E.sine(u)));
  skyLight(ctx, 760);
  const ridge = [[-300, 700], [200, 672], [700, 688], [1100, 660], [1500, 682], [1900, 656], [2300, 690]];
  ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, ridge, false, .8); ctx.lineTo(2300, 800); ctx.lineTo(-300, 800); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = 'rgba(90,62,42,.3)'; ctx.lineWidth = 2; ctx.beginPath(); spline(ctx, ridge, false, .8); ctx.stroke();
  acropolis(ctx, 560, 722, 1.2);
  // ova ve uzak koru
  ctx.fillStyle = '#D9BC92'; ctx.fillRect(-400, 724, 2800, 200);
  ctx.strokeStyle = 'rgba(90,62,42,.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-400, 724); ctx.lineTo(2400, 724); ctx.stroke();
  for (const [x, h, sd] of [[900, 150, 3], [1000, 120, 4]]) planeTree(ctx, x, 736, h, sd, { lw: 1.6, crown: '#B99468', trunk: '#9A7050' });
  // stoa: sağda orta uzaklıkta
  stoa(ctx, 1080, 2060, G_FL - 12, 290, 40, 10);
  // ön zemin: gezinti yolu (açık çakıl şerit) ve kenarı
  ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, G_FL - 2, 2800, 600);
  ctx.fillStyle = '#E2C8A0'; ctx.beginPath(); ctx.moveTo(-400, G_FL + 40); ctx.quadraticCurveTo(900, G_FL + 10, 2400, G_FL + 20); ctx.lineTo(2400, G_FL + 120); ctx.quadraticCurveTo(900, G_FL + 150, -400, G_FL + 190); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, G_FL - 2); ctx.lineTo(2400, G_FL - 2); ctx.stroke();
  const rs = rng(31); ctx.fillStyle = 'rgba(122,58,34,.2)'; for (let k = 0; k < 70; k++) { ctx.beginPath(); ctx.ellipse(-200 + rs() * 2400, G_FL + 30 + rs() * 320, 4 + rs() * 6, 2 + rs() * 2, 0, 0, TAU); ctx.fill(); }
  // stoanın önünde küçük topluluk: 'Lykeion'da yürümeye başlar (önde yaşlı adam, arkasında iki genç); siluetler değmez
  // tur 2 (saf okunmasın): derinlik (biri geride ve yukarıda, %92; biri önde). Tur 3: geride olan stoa basamağının üstünde, diğer ikisi önündeki zeminde (kimse havada değil), eşit olmayan aralık, bakışlar farklı (Aristoteles geriye, öğrencilere; biri ona bakar, biri yere)
  const s = 2.25, gy = G_FL - 12;
  [[lkOgr(1), 2, 1110, 0, .92, { head: .32, neck: .1 }], [LK_ARI, 0, 1450, 20, 1, { headBack: 1, headBackA: .1 }], [lkOgr(0), 1, 1300, 34, 1.04, { head: -.08 }]].forEach(([lk, i, x0, dy, k, pp]) => {
    const yk = yurur({ t0: P.t0 - 1 - i * .37, t1: P.t1 + 1, x0, dir: 1, s: s * k, go: t2 => ramp(t2, tL - .2 + i * .12, tL + .5 + i * .12, E.lin) });
    figure(ctx, walkerFig(yk(t), gy + dy, s * k, 1, { sty: STY_ARI, lk, seed: 40 + i, idle: .5, hold: i === 1 ? { N: rollHold } : null, p: pp }));
  });
  return { id: 'G' };
}

// =================== O: orta — Aristoteles önde, iki öğrenci; yürüyerek ders. 'Peripatos'ta yolun ucunda geri döner (ἀνακάμπτοντα) ===================
const O_FL = 975, O_S = 5.5;
function oPaths() {
  const P = ZAMAN.planId('O'), tPe = Wd('B03', 'Peripatos,'), hz = HAREKET.yuruyus({ tip: 'surun' }).hiz * O_S * 45 / 46;
  // tur 2 (saf okunmasın): biri önde ve büyük (y +18, %104), biri geride ve yukarıda (y −44, %92); aralıklar eşit değil (330 / 390 px); bakışlar farklı
  const D = [ { lk: LK_ARI, x: 790, ds: 0, seed: 41, ari: true, dy: 0, k: 1 }, { lk: lkOgr(0), x: 460, ds: .2, seed: 42, dy: 18, k: 1.04, look: { head: -.07 } }, { lk: lkOgr(1), x: 70, ds: .4, seed: 43, dy: -44, k: .92, look: { head: .34, neck: .12 } } ];
  return D.map((d, i) => {
    // dönüş yolunda öndeki (en soldaki) önce yürür, Aristoteles en son: aralık kapanmaz, siluetler değmez
    const tStop = tPe - .75 + d.ds, tTurn = tPe + .3 + d.ds * .7, tGo = tPe + 1.1 + (.4 - d.ds) * 1.0, tb = P.t0 - 2 - i * .41;
    const y1 = yurur({ t0: tb, t1: tTurn, x0: d.x - hz * d.k * (P.t0 - tb), dir: 1, s: O_S * d.k, go: t => 1 - ramp(t, tStop, tStop + .6, E.io2) });
    const y2 = yurur({ t0: tTurn, t1: P.t1 + 1, x0: y1(tTurn).x, dir: -1, s: O_S * d.k, go: t => ramp(t, tGo, tGo + .6, E.io2) });
    return { ...d, i, tStop, tTurn, tGo, y1, y2, tPe };
  });
}
let O_CACHE = null;
function sceneO(ctx, t) {
  const P = ZAMAN.planId('O'), tOg = Wd('B03', 'öğrencileriyle'), tAn = Wd('B04', 'anayasasını');
  if (!O_CACHE || O_CACHE.t0 !== P.t0) O_CACHE = { t0: P.t0, w: oPaths() };
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(960, 990, E.sine(u)), lerp(560, 570, E.sine(u)), lerp(1.0, 1.05, E.sine(u)));
  skyLight(ctx, 960);
  ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, [[-300, 700], [300, 676], [800, 690], [1300, 668], [1800, 684], [2300, 672]], false, .8); ctx.lineTo(2300, 900); ctx.lineTo(-300, 900); ctx.closePath(); ctx.fill();
  // tur 3: stoanın basamağı (stylobat) arka düzlem: üstü O_FL − 84; geride yürüyen öğrenci (dy −44) tam onun üstüne basar, havada kalmaz. Önde açık zemin O_FL − 60'tan başlar
  stoa(ctx, -300, 2300, O_FL - 84, 640, 84, 12);
  ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, O_FL - 60, 2800, 600);
  ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, O_FL - 60); ctx.lineTo(2400, O_FL - 60); ctx.stroke();
  ctx.fillStyle = 'rgba(122,58,34,.15)'; const rs = rng(17); for (let k = 0; k < 50; k++) { ctx.beginPath(); ctx.ellipse(-200 + rs() * 2400, O_FL + 10 + rs() * 200, 5 + rs() * 7, 2 + rs() * 2, 0, 0, TAU); ctx.fill(); }
  for (const w of O_CACHE.w.slice().sort((a, b) => a.dy - b.dy)) { // geride olan önce çizilir
    const leg2 = t >= w.tTurn, st = leg2 ? w.y2(t) : w.y1(t), dir = leg2 ? -1 : 1;
    // dönüşten hemen önce baş geriye bakar (headBack), sonra gövde döner; Aristoteles 'öğrencileriyle'de de bir an geriye, öğrencilere bakar
    const lookTurn = !leg2 && t > w.tStop + .35;
    const lookOg = w.ari && ((t > tOg - .1 && t < tOg + 1.4) || (t > tOg + 2.4 && t < tOg + 3.8)); // ders: Aristoteles iki kez öğrencilere döner
    const talk = w.ari ? Math.max(0, Math.sin(t * 7.3) * Math.sin(t * 2.1)) * .25 : 0;
    // ders: Aristoteles'in yakın eli konuşurken göğüs altında hafifçe açılıp kapanır (avuç aşağı; kalkık kol yok)
    const teach = w.ari ? (.5 + .5 * Math.sin(t * 1.7)) * clamp(st.go) : 0; // durup dönerken el iner (öndekine uzanmasın)
    // 'anayasasını'da Aristoteles'in yakın eli öne işaret eder (el omuz altında; kalkık kol / selam yok)
    const gest = w.ari ? ramp(t, tAn - .3, tAn + .4, E.io2) * (1 - ramp(t, tAn + 1.6, tAn + 2.2, E.io2)) : 0;
    const extra = w.ari ? { shN: .1 + .08 * teach + .2 * gest, elN: .85 + .15 * teach + .35 * gest, handN: 'flat' } : {}; // 'anayasasını'da el göğüs hizasına kalkar (açıklama jesti; işaret parmağı yok, kimseye uzanmaz)
    figure(ctx, walkerFig(st, O_FL - 40 + w.dy, O_S * w.k, dir, { sty: STY_ARI, lk: w.lk, seed: w.seed, idle: .4, hold: w.i === 1 ? { N: rollHold } : null,
      p: { ...(lookTurn ? {} : (w.look || {})), headBack: lookTurn || lookOg, headBackA: .1, mouthOpen: talk, ...extra } }));
  }
  return { id: 'O' };
}
window.SERIT_ODAK = t => { const P = ZAMAN.planId('O'); if (!O_CACHE || t < P.t0 || t >= P.t1) return [960, 640]; const w = O_CACHE.w[0], st = t >= w.tTurn ? w.y2(t) : w.y1(t); return [st.x, O_FL - 260]; };

// =================== Y: yakın — Khalkis, vasiyet (E06). Yaşlı Aristoteles ¾ yüz, yatakta yarı doğrulmuş; kâtip yazar ===================
// 'satılmasın'da rulo açılır; 'azat'ta arkadaki kapı aralanır ve bir figür eşikten çıkar (zincir, pranga, halka yok).
// Örtü yeşil değil (sanduka okunmasın); başın arkasında yastık yok (hale okunmasın): sırt yatağın baş ucuna katlanmış himationla dayalı.
const Y_DOOR = { x0: 990, x1: 1190, y0: 170, y1: 712 };
function door(ctx, open, t, tA, P) {
  const D = Y_DOOR, w = D.x1 - D.x0, h = D.y1 - D.y0;
  ctx.fillStyle = SK.clayD; ctx.fillRect(D.x0 - 24, D.y0 - 28, w + 48, h + 28); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.strokeRect(D.x0 - 24, D.y0 - 28, w + 48, h + 28);
  // açıklık: dışarısı gündüz sokak (karşı evin duvarı, toprak yol); parlak ışık değil, zeminle aynı krem
  ctx.save(); ctx.beginPath(); ctx.rect(D.x0, D.y0, w, h); ctx.clip();
  ctx.fillStyle = '#ECDCBC'; ctx.fillRect(D.x0, D.y0, w, h);
  ctx.fillStyle = '#CFAA80'; ctx.fillRect(D.x0, D.y0 + h * .2, w, h * .58); ctx.strokeStyle = 'rgba(74,48,32,.4)'; ctx.lineWidth = 1.6; for (let k = 1; k < 5; k++) { ctx.beginPath(); ctx.moveTo(D.x0, D.y0 + h * .2 + k * h * .116); ctx.lineTo(D.x1, D.y0 + h * .2 + k * h * .116); ctx.stroke(); }
  ctx.fillStyle = '#D9B98E'; ctx.fillRect(D.x0, D.y0 + h * .78, w, h * .22);
  // kapıdan çıkan (tur 2): sakalsız genç, elinde torba. Kapı 'azat'tan önce aralanır; 'azat'ın başında eşikte durur ve geriye, odaya ¾ bakar;
  // 0,65 sn sonra başı öne döner, eşikten dışarı adım atar, sağa yürür ve kasanın arkasında kaybolur (araclar/hareket; ayak yerde sabit)
  if (t > tA - .5) {
    const s = 4.4, gy = D.y1 - 4, tW = tA + .65, yol = yurur({ t0: tA - .5, t1: P.t1 + 1, x0: D.x0 + 60, dir: 1, s, tip: 'yuru', go: t2 => ramp(t2, tW, tW + .3, E.io2) });
    const back = t < tW;
    const f = walkerFig(yol(t), gy, s, 1, { sty: STY_ARI, lk: LK_AZT, seed: 61, idle: .3, hold: { N: sackHold }, p: { torso: .06, shN: -.05, elN: .1 } });
    if (back) f.head34 = (G, J) => G.at(J.neckT, J.headA, () => { G.g.scale(-1, 1); head34(G, { pal: PAL_AZT, young: true }); });
    figure(ctx, f);
  }
  ctx.restore();
  // kanat: menteşe solda, içeri açılır (görünen genişlik daralır)
  const pw = w * (1 - .8 * open);
  ctx.fillStyle = '#6E331B'; ctx.fillRect(D.x0, D.y0, pw, h); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(D.x0, D.y0, pw, h);
  ctx.strokeStyle = 'rgba(14,9,7,.45)'; ctx.lineWidth = 1.6; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(D.x0 + pw * k / 4, D.y0 + 6); ctx.lineTo(D.x0 + pw * k / 4, D.y1 - 6); ctx.stroke(); }
  ctx.fillStyle = SK.clay; ctx.fillRect(D.x0 - 28, D.y1, w + 56, 14); ctx.strokeStyle = SK.ink; ctx.strokeRect(D.x0 - 28, D.y1, w + 56, 14);
}
function sceneY(ctx, t) {
  const P = ZAMAN.planId('Y'), tSa = Wd('E06', 'satılmasın,'), tA = Wd('E06', 'azat'), tQ = Wd('E06', 'bana');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(850, 870, E.sine(u)), lerp(535, 525, E.sine(u)), lerp(1.12, 1.18, E.sine(u))); // yakın: baş ≈ 270 px, kâtip sağ kenarda
  lightGround(ctx, { x: 1100, y: 420, r: 1300 });
  meander(ctx, -400, 2400, 64, 40, 'rgba(122,58,34,.6)');
  ctx.fillStyle = 'rgba(160,110,70,.2)'; ctx.fillRect(-400, 740, 2800, 500);
  ctx.strokeStyle = 'rgba(122,58,34,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 740); ctx.lineTo(2400, 740); ctx.stroke();
  door(ctx, ramp(t, tA - .9, tA - .2, E.io2), t, tA, P); // kapı 'hak ettiklerince' sırasında aralanır; 'azat'ta figür eşikte
  // kâtip (sağda, yatağın ayak ucunun arkasında; tabureye oturmuş, sola bakar; dizindeki tablete yazar)
  const sK = 10.5, kx = 1540, fl = 1010, ky = fl - 23 * sK; // yüksek tabure: kucağı ve tableti örtünün üstünde görünür
  const wr = (t - P.t0) * 1.3, wob = Math.sin(t * 10) * 6;
  const fK = { x: kx, y: ky, s: sK, dir: -1, sty: STY_ARI, lk: LK_KAT, seed: 12, idle: .4,
    p: { torso: .2, neck: .2, head: .26, hipN: 1.55, knN: 1.65, hipF: 1.45, knF: 1.6, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true },
    ik: { fN: [kx - 22 * sK, fl - 3, 0], fF: [kx - 18 * sK, fl - 3, 0] } };
  const Wm = ctx.getTransform();
  { const { J, M } = joints(ctx, fK); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); const tc = lerp2(hip, kn, .62); tc[1] -= 24;
    fK.ik.hN = [tc[0] + 32 - 56 * (wr % 1) + wob, tc[1] - 28]; fK.ik.hF = [tc[0] + 44, tc[1] + 8];
    fK.preArm = (G, J2) => { G.drapeCol = LK_KAT.himCol; lapDrapeY(G, J2); tabletY(G, Wm, tc, .06, 92, 52, clamp((t - P.t0) / 8)); };
    fK.extra = (G) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fK.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3.2; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 4, h[1] - 17); g.lineTo(h[0] - 23, h[1] + 15); g.stroke(); g.restore(); }; }
  figure(ctx, fK);
  // yatak (kline): baş ucu (fulcrum) solda, sırtın arkasında (başın arkasında değil)
  const BY = 905;
  ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
  ctx.fillRect(90, BY + 22, 1440, 36); ctx.strokeRect(90, BY + 22, 1440, 36);
  for (const lx of [150, 1450]) { ctx.fillRect(lx - 16, BY + 58, 32, 140); ctx.strokeRect(lx - 16, BY + 58, 32, 140); }
  ctx.fillStyle = '#C49A72'; ctx.beginPath(); ctx.roundRect(80, BY - 18, 1460, 48, 18); ctx.fill(); ctx.stroke();
  // sırtın arkasına katlanmış himation (köşeli kat, omuz hizasının altında; başın arkasında hiçbir şey yok)
  ctx.fillStyle = '#5E2C18'; ctx.beginPath(); spline(ctx, [[170, BY - 10], [160, BY - 120], [230, BY - 190], [380, BY - 200], [470, BY - 150], [480, BY - 20]], true, .8); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 2; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(200 + k * 20, BY - 150 + k * 40); ctx.quadraticCurveTo(320, BY - 175 + k * 45, 455, BY - 140 + k * 40); ctx.stroke(); } // yatay kat kıvrımları (yatık yastık değil, sırtın arkasında dürülmüş şal)
  // Aristoteles: yarı doğrulmuş, sağa (kâtibe) döner; baş ¾; iki eliyle ruloyu göğsünün önünde tutar. Düz ağız; dikte ederken dudak hafifçe kıpırdar
  const s = 16, px = 560, py = BY - 34;
  const talk = t > tQ && t < Se('E06') ? Math.max(0, Math.sin(t * 8.1) * Math.sin(t * 2.7)) * .5 : 0;
  const opn = ramp(t, tSa - .1, tSa + .7, E.io2);
  const sc = [px + 200, py - 330], sw = lerp(56, 230, opn);
  const fA = { x: px, y: py, s, dir: 1, sty: STY_ARI, lk: LK_ARI, seed: 7, idle: .25,
    p: { torso: -.3, neck: .2, head: .08, hipN: 1.52, knN: .08, hipF: 1.5, knF: .1, ankN: -.2, ankF: -.2, handN: 'fist', handF: 'fist', mouthFlat: true, breath: Math.sin((t - P.t0) * 1.1) * .6 },
    ik: { hN: [sc[0] + sw / 2 - 46, sc[1] + 34], hF: [sc[0] - sw / 2 - 30, sc[1] + 30] } }; // hedef bilektir: avuç silindirin üstüne düşsün
  fA.head34 = (G, J) => G.at(J.neckT, J.headA, () => head34(G, { pal: PAL_ARI, blink: fA.p.blink, talk }));
  fA.extra = (G) => scrollY(G, Wm, sc, sw, true); // rulo yakın kolun önünde; yakın elin parmakları sağ silindirin üstüne kıvrılır
  figure(ctx, fA);
  // örtü: belden ayak ucuna; üst kenar bacakları izler (diz ve ayak ucu kabarığı), ön kenar yatağın önüne dalgalı etekle sarkar (kefen/sargı okunmasın:
  // kapalı uçlu, bedeni saran şerit kıvrımlar yok; kıvrımlar dikey, sarkan kumaş). Pişmiş toprak turuncusu; yeşil değil (sanduka okunmasın).
  ctx.fillStyle = '#B0643A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
  const top = [[400, BY - 40], [425, BY - 165], [560, BY - 190], [760, BY - 140], [960, BY - 150], [1140, BY - 108], [1320, BY - 118], [1395, BY - 80], [1420, BY - 20]];
  const hem = [[1440, BY + 104], [1300, BY + 92], [1150, BY + 112], [1000, BY + 94], [850, BY + 112], [700, BY + 95], [550, BY + 108], [420, BY + 92]];
  ctx.beginPath(); spline(ctx, top.concat(hem), true, .6); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(14,9,7,.38)'; ctx.lineWidth = 2; for (let k = 0; k < 7; k++) { const x = 560 + k * 130, y0 = BY - 150 + (k % 2) * 30 + k * 6; ctx.beginPath(); ctx.moveTo(x, y0); ctx.quadraticCurveTo(x + 14, (y0 + BY + 95) / 2, x - 4 + (k % 2) * 8, BY + 98); ctx.stroke(); }
  ctx.strokeStyle = 'rgba(14,9,7,.3)'; ctx.beginPath(); ctx.moveTo(470, BY + 8); ctx.quadraticCurveTo(900, BY + 26, 1410, BY + 10); ctx.stroke(); // yatağın kenarı örtünün altında
  return { id: 'Y' };
}
// oturan kâtibin kucağı (Sokrates kapısı lapDrape'i)
function lapDrapeY(G, J) {
  const T = J.T, kn = J.LN.knee[0] > J.LF.knee[0] ? J.LN.knee : J.LF.knee, hip = J.hip, R = q => rot(q, T);
  const pts = [R([-9.6, -10.5]), R([7.6, -10.5]), R([8.2, -4]), [kn[0] + 3.6, kn[1] - 3.4], [kn[0] + 4.4, kn[1] + 2.4], [kn[0] + 1.2, kn[1] + 7.2], [lerp(hip[0], kn[0], .45), kn[1] + 4.8], [hip[0] - 7, hip[1] + 5.2], [hip[0] - 10.5, hip[1] - 2]];
  G.part(c => spline(c, pts, true, .85), { fill: G.drapeCol });
  for (let i = 0; i < 4; i++) { const u = (i + .6) / 4.6, a = lerp2(R([-7, -9]), R([6, -9.5]), u), b = lerp2([hip[0] - 6, hip[1] + 4.6], [kn[0] + 2.6, kn[1] + 5.6], u);
    G.cut(c => { c.moveTo(a[0], a[1]); c.quadraticCurveTo(lerp(a[0], b[0], .5) + 1.4, lerp(a[1], b[1], .5) - 1, b[0], b[1]); }, i % 2 ? .22 : .3); }
}
function tabletY(G, Wm, c, ang, w, h, open) { // mumlu tablet (dünya koordinatı)
  const g = G.g; g.save(); g.setTransform(Wm); g.translate(c[0], c[1]); g.rotate(ang);
  G.part(x => x.rect(-w / 2, -h / 2, w, h), { fill: '#8A5A34', cutW: 2 / G.LWK });
  G.part(x => x.rect(-w / 2 + 5, -h / 2 + 4, w - 10, h - 8), { fill: '#4A2E1C', cut: false });
  if (G.pass === 'fig') { g.strokeStyle = 'rgba(214,170,120,.75)'; g.lineWidth = 1.4; const n = Math.max(1, Math.round(open * 5)); for (let i = 0; i < n; i++) { g.beginPath(); g.moveTo(-w / 2 + 10, -h / 2 + 10 + i * 7); g.lineTo(-w / 2 + 10 + (w - 22) * (i === n - 1 ? (open * 5) % 1 || 1 : 1), -h / 2 + 10 + i * 7); g.stroke(); } }
  g.restore();
}
// Aristoteles'in elindeki rulo (dünya koordinatı): iki sarılı uç, arada açılan yaprak; yaprak izleyiciye hafif eğik (okunsun diye vazo uylaşımı)
function scrollY(G, Wm, c, sw, fingers) {
  const g = G.g; g.save(); g.setTransform(Wm); g.translate(c[0], c[1]); g.rotate(-.06);
  const h = 118;
  G.part(x => x.rect(-sw / 2, -h / 2, sw, h), { fill: SK.papyrus, cutW: 2.2 / G.LWK });
  if (G.pass === 'fig') {
    g.save(); g.beginPath(); g.rect(-sw / 2 + 10, -h / 2, sw - 20, h); g.clip();
    ['ΜΗΠΩΛΕΙΝΔΕ', 'ΤΩΝΠΑΙΔΩΝ', 'ΜΗΔΕΝΑ'].forEach((s, i) => dipinto(g, s, -sw / 2 + 22, -h / 2 + 26 + i * 30, 16, { col: 'rgba(58,36,22,.8)', align: 'left', w: .1, seed: 7 + i }));
    g.restore();
    g.strokeStyle = SK.sepia; g.lineWidth = 2.2; g.strokeRect(-sw / 2, -h / 2, sw, h);
  }
  for (const sx of [-1, 1]) G.part(x => x.roundRect(sx * sw / 2 - 15, -h / 2 - 10, 30, h + 20, 13), { fill: SK.papyrusD, cutW: 2.2 / G.LWK });
  if (G.pass === 'fig') { g.strokeStyle = SK.sepia; g.lineWidth = 2; for (const sx of [-1, 1]) { g.beginPath(); g.roundRect(sx * sw / 2 - 15, -h / 2 - 10, 30, h + 20, 13); g.stroke(); } }
  if (fingers) for (const [sx, y0] of [[1, 6], [-1, 2]]) for (let i = 0; i < 4; i++) { const y = y0 + i * 15, x0 = sx * sw / 2; // iki elin parmakları silindirlerin önünde (kil, koyu kontur)
    G.part(x => { x.beginPath(); x.roundRect(x0 - 17, y - 7, 34, 14, 7); }, { fill: SK.clay, cutW: 2 / G.LWK });
    if (G.pass === 'fig') { g.strokeStyle = SK.ink; g.lineWidth = 1.8; g.beginPath(); g.roundRect(x0 - 17, y - 7, 34, 14, 7); g.stroke(); } }
  g.restore();
}

// =================== kare düzeni ===================
const SCENES = { K: sceneK, G: sceneG, O: sceneO, Y: sceneY };
function drawScene(ctx, t) {
  const p = ZAMAN.plan(t); if (!p) return {};
  ctx.save(); const r = SCENES[p.id](ctx, t) || {}; ctx.restore();
  return { id: p.id, ...r };
}
// son işlem: açık zemin dokusu (kil .26, çarpma), açık vinyet (kenarda sıcak toprak), gren
let VIG_L = null;
function post(ctx, fi, o = {}) {
  if (!VIG_L) { VIG_L = makeCanvas(CW, CH); const v = VIG_L.getContext('2d'), g = v.createRadialGradient(CW / 2, CH * .48, CH * .35, CW / 2, CH * .5, CW * .62); g.addColorStop(0, 'rgba(120,70,40,0)'); g.addColorStop(1, 'rgba(120,70,40,.32)'); v.fillStyle = g; v.fillRect(0, 0, CW, CH); }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .26; ctx.drawImage(TEX.clay, 0, 0, CW, CH);
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = o.cover ? .6 : 1; ctx.drawImage(VIG_L, 0, 0);
  const g = Math.floor(fi / 2), r = rng(g + 1), L = TEX.grain.length;
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = .05;
  const ox = -r() * 512, oy = -r() * 512, tile = TEX.grain[g % L];
  for (let y = oy; y < CH; y += 512) for (let x = ox; x < CW; x += 512) ctx.drawImage(tile, x, y);
  ctx.restore();
}
