// Sokrates üslup kapısı (K3): kırmızı figür (hikâye) + beyaz zeminli lekythos (ölümden sonrası, Platon).
// Planlar gerçek zaman çizelgesine bağlı (zaman.js: S/Se/Wd). Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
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
function headPt(ctx, J, M, q, hs = 1) { return jointPt(ctx, M, add(J.neckT, rot(scl(q, hs), J.headA))); }
// figür ayrı katmanda: tint {col, a} (gölge/soğuk ışık, yalnız figürün üstüne), light {x,y,r,c:'rgba(..,A)',a}
function shadedFigure(ctx, f, o = {}) {
  const T = ctx.getTransform(), lx = layer('fig');
  lx.setTransform(T); const J = figure(lx, f);
  lx.globalCompositeOperation = 'source-atop';
  if (o.tint) { lx.fillStyle = o.tint; lx.fillRect(-4000, -4000, 12000, 12000); }
  if (o.light && o.light.a > 0) { const L = o.light, g = lx.createRadialGradient(L.x, L.y, 0, L.x, L.y, L.r); g.addColorStop(0, L.c.replace('A', L.a.toFixed(3))); g.addColorStop(1, L.c.replace('A', '0')); lx.fillStyle = g; lx.fillRect(-4000, -4000, 12000, 12000); }
  lx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = o.a ?? 1; ctx.drawImage(LY.fig, 0, 0); ctx.restore();
  return J;
}

// ---- palet ----
const SK = {
  glaze: '#0B0A0C', glazeCool: 'rgba(38,52,74,.42)', clay: '#C9703F', clayL: '#DB8655', clayD: '#A24E2B', dil: '#7A3A22', ink: '#0E0907',
  cup: '#F2A453', cupL: '#FFD796', cupD: '#B8652C', // kâse: kırmızı figür dünyasında tek parlak, tek sıcak nesne (kapak vurgusu da bu renk)
  cream: '#EEE3CB', creamD: '#DCCBA8', sepia: '#4A3020', sepiaL: '#7A5A40', wash: '#C98E72', washB: '#9AA7AE',
};
// kırmızı figür, soğuk gece sırrı: zemin mavimsi kara, alttan/yandan ışık lekesi
function nightGlaze(ctx, o = {}) {
  ctx.fillStyle = SK.glaze; ctx.fillRect(-4000, -4000, 12000, 12000);
  const g = ctx.createRadialGradient(o.x ?? 960, o.y ?? 400, 0, o.x ?? 960, o.y ?? 400, o.r ?? 1300);
  g.addColorStop(0, o.cool || SK.glazeCool); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(-4000, -4000, 12000, 12000);
}
// beyaz zemin (lekythos): krem zemin, soluk ışık
function whiteGround(ctx, o = {}) {
  ctx.fillStyle = SK.cream; ctx.fillRect(-4000, -4000, 12000, 12000);
  const g = ctx.createRadialGradient(o.x ?? 960, o.y ?? 480, 0, o.x ?? 960, o.y ?? 480, o.r ?? 1200);
  g.addColorStop(0, 'rgba(255,250,236,.55)'); g.addColorStop(1, 'rgba(170,140,100,.28)');
  ctx.fillStyle = g; ctx.fillRect(-4000, -4000, 12000, 12000);
}
// beyaz zemin figür stili: ten zeminin kremi, çizgi seyreltik sepya, saç/sakal koyu sulandırılmış sır, giysi soluk renk lekesi
const STY_LEK = { fill: '#EADCC0', cut: '#5A3E2A', red: '#8E6A4E', white: '#FFF8EA', line: '#4A3020', hair: '#4A3020', contourPx: 2.0 };

// ---- kişiler ----
// oturan figürde kucağa sarılı himation (f.extra): leğen ve uyluk örtülür (oturan khitonlu figürde kalça/uyluk çıplak okunuyordu)
function lapDrape(G, J) {
  const lk = G.lkRef || {}, T = J.T, kn = J.LN.knee[0] > J.LF.knee[0] ? J.LN.knee : J.LF.knee, hip = J.hip, R = q => rot(q, T);
  const pts = [R([-9.6, -10.5]), R([7.6, -10.5]), R([8.2, -4]), [kn[0] + 3.6, kn[1] - 3.4], [kn[0] + 4.4, kn[1] + 2.4], [kn[0] + 1.2, kn[1] + 7.2], [lerp(hip[0], kn[0], .45), kn[1] + 4.8], [hip[0] - 7, hip[1] + 5.2], [hip[0] - 10.5, hip[1] - 2]];
  G.part(c => spline(c, pts, true, .85), { fill: G.drapeCol });
  for (let i = 0; i < 4; i++) { const u = (i + .6) / 4.6, a = lerp2(R([-7, -9]), R([6, -9.5]), u), b = lerp2([hip[0] - 6, hip[1] + 4.6], [kn[0] + 2.6, kn[1] + 5.6], u);
    G.cut(c => { c.moveTo(a[0], a[1]); c.quadraticCurveTo(lerp(a[0], b[0], .5) + 1.4, lerp(a[1], b[1], .5) - 1, b[0], b[1]); }, i % 2 ? .22 : .3); }
  G.paint(c => { c.moveTo(...R([-9.4, -10.2])); c.quadraticCurveTo(...R([0, -11.4]), ...R([7.4, -10.2])); }, G.sty.line, .9, false);
}
const drape = col => (G, J) => { G.drapeCol = col; lapDrape(G, J); };
// Sokrates: kel, dolu kıvırcık sakal (ak telli), basık burun; khiton + himation (çıplaklık yok)
const LK_SOK = { rf: true, beard: 'full', old: true, hairCol: '#4A3A32', hairPts: HAIR_BALD, bald: true, noCurls: true, snub: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#6E331B', noHemBand: true };
// Kriton: yaşıt (yaşlı, sakallı), ense saçı
const LK_KRI = { rf: true, beard: 'long', old: true, hairCol: '#3E312A', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#5E2C18', noHemBand: true };
// Platon: genç yetişkin, kısa sakal
const LK_PLA = { rf: true, beard: 'short', hair: 'nape', hairPts: HAIR_RF_N, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#6E331B', noHemBand: true };
const LK_PLA_W = { ...LK_PLA, robeCol: '#AEB6B2', himCol: SK.wash }; // lekythos: soluk mavi-gri khiton, soluk kırmızı himation (ten zeminin kremi; çıplak bacak okunmasın)

// =================== A: Atina, gün batımı (geniş) ===================
function hillPath(c, pts) { spline(c, pts, false, .8); }
function prison(ctx, x, y, s, t, door) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // avlu duvarı + iki oda kanadı (düz damlı, alçak); kil yüzey, sır kazıma derz
  ctx.fillStyle = SK.clayD; ctx.fillRect(-260, -70, 520, 70);
  ctx.fillStyle = SK.clay; ctx.fillRect(-200, -128, 170, 128); ctx.fillRect(40, -110, 190, 110);
  ctx.fillStyle = '#8E4826'; ctx.beginPath(); ctx.moveTo(-210, -128); ctx.lineTo(-115, -150); ctx.lineTo(-20, -128); ctx.fill();
  ctx.beginPath(); ctx.moveTo(30, -110); ctx.lineTo(135, -130); ctx.lineTo(240, -110); ctx.fill();
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.lineCap = 'butt';
  for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-260, -16 - k * 16); ctx.lineTo(260, -16 - k * 16); ctx.stroke(); }
  for (let k = 0; k < 5; k++) { ctx.beginPath(); ctx.moveTo(-200, -26 - k * 24); ctx.lineTo(-30, -26 - k * 24); ctx.stroke(); }
  // küçük, yüksek pencereler (karanlık)
  ctx.fillStyle = SK.ink; for (const wx of [-170, -120, 70, 120, 170]) ctx.fillRect(wx, wx < 0 ? -112 : -96, 14, 12);
  // kapı: görevli içeri girerken içeriden ışık; 'girdi'de kapanır (door: 0 kapalı, 1 açık)
  ctx.fillStyle = SK.ink; ctx.fillRect(-14, -58, 28, 58);
  if (door > .01) { ctx.fillStyle = `rgba(255,196,120,${.9 * door})`; ctx.fillRect(-12, -56, 24 * door, 56); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 0, -28, 70, `rgba(255,170,90,${.35 * door})`); ctx.globalCompositeOperation = 'source-over'; }
  ctx.restore();
}
function cypress(ctx, x, y, h, col = '#24120A') { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x, y - h); ctx.quadraticCurveTo(x + h * .16, y - h * .45, x + h * .07, y); ctx.lineTo(x - h * .07, y); ctx.quadraticCurveTo(x - h * .16, y - h * .45, x, y - h); ctx.fill(); }
function sceneA(ctx, t) {
  const P = ZAMAN.planId('A'), tS = Wd('E13', 'Güneş'), tB = Wd('E13', 'batmak'), tH = Wd('E13', 'Hapishanenin'), tG = Wd('E13', 'girdi.');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(960, 1080, E.sine(u)), lerp(540, 600, E.sine(u)), lerp(1.0, 1.07, E.sine(u)));
  // gökyüzü: kara sır; batıda (sağda) alçak, sönük sıcak ışık; üstte soğuk
  nightGlaze(ctx, { x: 900, y: 150, r: 1200, cool: 'rgba(40,54,78,.38)' });
  // güneş: tepelerin üstünde, 'batmak'tan sonra yavaşça alçalır (halka ve ışın yok)
  const sy = lerp(540, 566, ramp(t, tB, P.t1 + 2, E.lin)), sx = 1480;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, sx, sy, 520, 'rgba(170,80,34,.42)'); ctx.restore();
  ctx.fillStyle = '#D27D48'; ctx.beginPath(); ctx.arc(sx, sy, 40, 0, TAU); ctx.fill();
  // uzak tepeler (batı: Aigaleo), seyreltik sır
  ctx.fillStyle = '#3A1C10'; ctx.beginPath(); hillPath(ctx, [[1000, 640], [1180, 590], [1330, 560], [1480, 575], [1640, 548], [1800, 570], [2000, 600]]); ctx.lineTo(2100, 900); ctx.lineTo(1000, 900); ctx.fill();
  // Akropolis kayası (solda), üstünde tapınak (kil, sır kazıma)
  crag(ctx, [[180, 760], [300, 610], [420, 575], [760, 568], [880, 600], [980, 760]], { fill: '#5A2C16', seed: 21, wob: 6, strata: 3, lobes: 3, lw: 3 });
  temple(ctx, 600, 578, .62, 8, SK.clay, SK.ink);
  // ova ve şehir: alçak damlar (koyu), tepeler arası düzlük
  ctx.fillStyle = '#1C0F09'; ctx.fillRect(-400, 700, 2800, 600);
  const r = rng(5);
  for (let i = 0; i < 26; i++) { const hx = 60 + i * 72 + r() * 30, hw = 40 + r() * 34, hh = 18 + r() * 22; if (hx > 1080 && hx < 1560) continue; ctx.fillStyle = r() < .5 ? '#3A1D10' : '#4A2414'; ctx.fillRect(hx, 712 - hh, hw, hh + 10); }
  ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, 712); ctx.lineTo(2400, 712); ctx.stroke();
  for (const [cx, ch] of [[1020, 120], [1050, 96], [1600, 130], [1640, 104], [260, 110]]) cypress(ctx, cx, 716, ch);
  // hapishane (önde sağ), kapı ışığı 'Hapishanenin'de açılır, 'girdi'de kapanır
  const door = ramp(t, tH - .2, tH + .4, E.io2) * (1 - ramp(t, tG, tG + .5, E.io2));
  prison(ctx, 1320, 760, 1.0, t, door);
  // ön zemin (tur 2): çarşıdan hapishane kapısına inen yol; kapının önünde karanlıkta bekleyen birkaç kişi
  ctx.fillStyle = '#120A07'; ctx.fillRect(-400, 760, 2800, 600);
  ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, 762); ctx.lineTo(2400, 762); ctx.stroke();
  // yol: çarşıdan kıvrılarak kapıya iner (düz koni değil: ışık konisi okunmasın); kenarında seyrek taşlar
  const road = [[1300, 764], [1345, 764], [1300, 820], [1150, 900], [1060, 980], [1080, 1100], [560, 1100], [700, 980], [900, 880], [1180, 805]];
  ctx.fillStyle = '#1F120C'; ctx.beginPath(); spline(ctx, road, true, .7); ctx.fill();
  const rs = rng(19); ctx.fillStyle = 'rgba(201,112,63,.22)';
  for (let k = 0; k < 26; k++) { const v = rs(), sd = rs() < .5 ? 0 : 1, x = sd ? lerp(1320, 1080, v) + (v > .6 ? -60 * (v - .6) : 0) : lerp(1200, 640, v), y = lerp(790, 1080, v) + (rs() - .5) * 14; ctx.beginPath(); ctx.ellipse(x + (sd ? 12 : -12), y, 5 + rs() * 5, 2.5 + rs() * 2, 0, 0, TAU); ctx.fill(); }
  // bekleyenler: dik duran, sırasız (farklı boy, aralık ve yön); 'Hapishanenin'de kapıdaki ışığa döner
  const turn = ramp(t, tH, tH + .8, E.io2);
  const W8 = [[880, 985, 2.25, 1, .2, .15, .35], [1020, 952, 2.05, -1, .15, .05, .55], [1200, 858, 1.6, 1, .05, .12, .25], [1262, 884, 1.75, -1, .25, .05, .45], [690, 905, 1.5, 1, -.05, .2, .3]]; // [x, y, ölçek, yön, baş, kol, dirsek]
  W8.forEach(([x, y, sc, dir, hd, sh, el], i) => {
    const lk = { rf: true, beard: i % 2 ? 'short' : 'long', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#5E2C18', noHemBand: true };
    const tr = i === 3 ? turn : 0; // kapının önündeki biri kapıdaki ışığa döner
    const f = { x, y: y - 48 * sc, s: sc, dir: tr > .5 ? -dir : dir, sty: STY.red, lk, seed: 51 + i, idle: .8,
      p: { torso: .02 + .03 * (i % 2), neck: .05, head: hd, shN: sh, elN: el, shF: .1, elF: .25 + .2 * (i % 3), handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 } };
    shadedFigure(ctx, f, { tint: 'rgba(10,12,18,.56)' });
  });
  // kuşlar yok; ışık kıpırtısı: güneş ışığı tepelerin kenarında hafifçe nefes alır
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1480, 600, 260, `rgba(200,96,40,${.10 + .03 * Math.sin(t * .9)})`); ctx.restore();
}

// =================== B: hücre, şafak öncesi (orta) ===================
function klineBed(ctx, x0, x1, y, o = {}) { // y: şilte üstü
  const leg = o.leg || 120;
  ctx.fillStyle = SK.clayD; // ayaklar: tornalı, kil
  for (const lx of [x0 + 30, x1 - 40]) { ctx.beginPath(); ctx.moveTo(lx - 14, y + 26); ctx.lineTo(lx + 14, y + 26); ctx.lineTo(lx + 9, y + 26 + leg * .45); ctx.lineTo(lx + 15, y + 26 + leg * .55); ctx.lineTo(lx + 7, y + 26 + leg); ctx.lineTo(lx - 7, y + 26 + leg); ctx.lineTo(lx - 15, y + 26 + leg * .55); ctx.lineTo(lx - 9, y + 26 + leg * .45); ctx.closePath(); ctx.fill(); }
  ctx.fillStyle = SK.clay; ctx.fillRect(x0, y + 12, x1 - x0, 16); // çerçeve
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x0, y + 20); ctx.lineTo(x1, y + 20); ctx.stroke();
  // şilte: seyreltik sır, kenarı kil çizgi
  ctx.fillStyle = '#5A2A16'; ctx.beginPath(); ctx.roundRect(x0 - 6, y - 8, x1 - x0 + 12, 22, 10); ctx.fill();
  ctx.strokeStyle = 'rgba(201,112,63,.55)'; ctx.lineWidth = 1.8; ctx.stroke();
  // baş ucu (fulcrum) solda ve yastık
  ctx.fillStyle = SK.clay; ctx.beginPath(); ctx.moveTo(x0 - 4, y + 14); ctx.quadraticCurveTo(x0 - 18, y - 46, x0 + 18, y - 58); ctx.lineTo(x0 + 26, y - 50); ctx.quadraticCurveTo(x0 + 6, y - 36, x0 + 16, y + 6); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.6; ctx.stroke();
}
function stool(ctx, x, y, w = 110, h = 150) { // diphros: dört ayak, y zemin
  ctx.fillStyle = SK.clay; ctx.fillRect(x - w / 2, y - h, w, 14);
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(x - w / 2, y - h, w, 14);
  ctx.fillStyle = SK.clayD; for (const lx of [x - w / 2 + 10, x + w / 2 - 22]) ctx.fillRect(lx, y - h + 14, 12, h - 14);
  ctx.fillRect(x - w / 2 + 10, y - h * .4, w - 20, 6);
}
const B_FLOOR = 880;
function sceneB(ctx, t) {
  const P = ZAMAN.planId('B'), tU = Wd('D09', 'uyuyordu.'), tO = Wd('D09', 'oturup'), tBk = Wd('D09', 'bekledi.');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(1000, 1060, E.sine(u)), lerp(560, 600, E.sine(u)), lerp(1.0, 1.08, E.sine(u)));
  nightGlaze(ctx, { x: 1500, y: 200, r: 1100, cool: 'rgba(52,66,92,.34)' });
  // duvar derzleri (ince kil, seyrek) ve yüksek pencere: şafak öncesi soluk soğuk ışık
  ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2;
  for (let k = 0; k < 6; k++) { const y = 160 + k * 120; ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(2200, y); ctx.stroke(); for (let i = 0; i < 9; i++) { const x = (k % 2) * 140 + i * 280 - 100; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 120); ctx.stroke(); } }
  const dawn = .55 + .25 * ramp(t, P.t0, P.t1, E.lin);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1540, 250, 420, `rgba(70,90,120,${.30 * dawn})`); ctx.restore();
  ctx.fillStyle = `rgba(150,165,185,${.55 * dawn})`; ctx.fillRect(1490, 200, 100, 86);
  ctx.fillStyle = SK.glaze; for (const bx of [1513, 1537, 1561]) ctx.fillRect(bx, 200, 7, 86);
  ctx.strokeStyle = SK.clayD; ctx.lineWidth = 4; ctx.strokeRect(1490, 200, 100, 86);
  // zemin
  ctx.fillStyle = '#140B07'; ctx.fillRect(-400, B_FLOOR, 2800, 400);
  ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, B_FLOOR); ctx.lineTo(2400, B_FLOOR); ctx.stroke();
  // kandil (yerde, yatağın ayak ucunda): sıcak, küçük; alev kıpırdar
  const lx = 1720, ly = B_FLOOR - 4;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, lx + 20, ly - 20, 300, `rgba(255,170,90,${.20 + .03 * Math.sin(t * 9) + .02 * Math.sin(t * 5.3)})`); ctx.restore();
  oilLamp(ctx, lx, ly, 1.3, t);
  // yatak
  const BY = 690;
  klineBed(ctx, 880, 1660, BY, { leg: B_FLOOR - BY - 26 });
  // Sokrates (tur 2): uyur; dizler kırık, beden hafif kıvrık, örtü (himation) omzuna kadar; baş yastıkta, yüz yukarı-yana.
  // Örtü ve göğüs/omuz nefesle yavaşça iner kalkar. Kollar örtünün altında. (Düz uzanmış beden + başında eğilen adam kalıbından kaçınılır.)
  const s = 6.6, br = Math.sin((t - P.t0) * 1.25), PB = window.PB || {};
  const fS = { x: 0, y: 0, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 3, idle: .2, noFarArm: true,
    p: { torso: .2 + .015 * br, neck: PB.neck ?? .42, head: PB.head ?? .22, hipN: PB.hipN ?? .55, knN: PB.knN ?? 1.0, hipF: PB.hipF ?? .5, knF: PB.knF ?? .95, ankN: PB.ank ?? 0, ankF: PB.ank ?? 0, blink: 1, breath: br * 1.2,
      shN: -.05, elN: .1, handN: 'flat', mouthFlat: true } }; // kol gövde boyunca, örtünün altında
  const Wt = ctx.getTransform(), PX = PB.px ?? 1290, PY = BY - (PB.py ?? 58);
  const enter = () => { ctx.save(); ctx.translate(PX, PY); ctx.rotate(-PI / 2); };
  enter(); const { J: JS, M: MS } = joints(ctx, fS); const R0 = ctx.getTransform(); const hpR = headPt(ctx, JS, MS, [0, -6]); ctx.restore();
  const hw = Wt.inverse().multiply(R0).transformPoint(new DOMPoint(hpR[0], hpR[1]));
  // yastık başın altında
  ctx.fillStyle = '#6A3119'; ctx.beginPath(); ctx.ellipse(hw.x - 6, BY - 30, 78, 32, -.05, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(201,112,63,.7)'; ctx.lineWidth = 2; ctx.stroke();
  enter();
  figure(ctx, fS);
  // örtü: figür yerel biriminde (pelvis kökenli, +x ön = ekranda yukarı, +y ayak), dünyaya jointPt ile
  const L = q => jointPt(ctx, MS, q), kn = JS.LN.knee, kf = JS.LF.knee, an = JS.LN.ank, af = JS.LF.ank;
  const kT = kn[0] > kf[0] ? kn : kf, aT = an[1] > af[1] ? an : af, b = br * .55;
  // üst kenar bedeni izler (boyun → göğüs → kalça → diz → ayak ucu), alt kenar yatağın önüne sarkar (kıvrımlı etek): yatak örtüsü, sargı değil
  const top = [[2.6, -32.6], [10.6, -30.8 + b * .3], [14.6 + b, -25.0], [11.6 + b * .6, -13], [10.4, -3], [kT[0] + 5.0, kT[1] - 4], [kT[0] + 5.6, kT[1] + 2.4], [aT[0] + 8.0, aT[1] - 4.5], [aT[0] + 11.5, aT[1] + 1.5], [aT[0] + 9.0, aT[1] + 8.5]];
  const HEM = -15.2, y0 = -30.5, y1 = aT[1] + 11, nS = 9, hem = [];
  for (let k = 0; k <= nS; k++) { const yy = lerp(y1, y0, k / nS); hem.push([HEM + (k % 2 ? 1.1 : -.4) + (k === 0 || k === nS ? 3 : 0), yy]); }
  const cw = top.concat(hem).map(L);
  ctx.save(); ctx.beginPath(); spline(ctx, cw, true, .8); ctx.fillStyle = '#6E331B'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = SK.ink; ctx.stroke();
  ctx.clip();
  ctx.strokeStyle = 'rgba(201,112,63,.55)'; ctx.lineCap = 'round';
  // üstteki kıvrımlar (beden üstünden yatağa) ve sarkan kısımdaki dik kıvrımlar
  const folds = [[[10, -21], [-6, -17]], [[10, -8], [-6, -4]], [[kT[0] + 3, kT[1] - 5], [-5, kT[1] - 7]], [[kT[0] + 4, kT[1] + 2], [-4, kT[1] + 7]], [[aT[0] + 3, aT[1] - 4], [-5, aT[1] - 1]], [[aT[0] + 9, aT[1] + 4], [-2, aT[1] + 8]]];
  folds.forEach(([a, c], i) => { const A = L(a), C = L(c), m = L([(a[0] + c[0]) / 2 + 2.5, (a[1] + c[1]) / 2 + (i % 2 ? 2 : -1.5)]); ctx.lineWidth = i % 2 ? 2 : 2.8; ctx.beginPath(); ctx.moveTo(...A); ctx.quadraticCurveTo(...m, ...C); ctx.stroke(); });
  for (let k = 1; k < nS; k++) { const yy = lerp(y1, y0, k / nS) + 1.2; const A = L([-9.2, yy]), C = L([HEM + .6, yy + .8]); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(...C); ctx.stroke(); }
  // yatak kenarı çizgisi örtünün üstünde (örtü şiltenin önüne sarkar)
  ctx.strokeStyle = 'rgba(14,9,7,.45)'; ctx.lineWidth = 2; const s0 = L([-9, y0]), s1 = L([-9, y1]); ctx.beginPath(); ctx.moveTo(...s0); ctx.lineTo(...s1); ctx.stroke();
  ctx.restore();
  // örtünün omuz kenarı: ince kil çizgi (kenar bandı)
  const e0 = L([2.6, -32.0]), e1 = L([10.6, -30.2 + b * .3]), e3 = L([14.4 + b, -24.7]);
  ctx.strokeStyle = SK.clay; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(...e0); ctx.quadraticCurveTo(...e1, ...e3); ctx.stroke();
  ctx.restore();
  // Kriton (tur 2): tabureye oturmuş, dik; öne eğilmiyor. 'oturup'ta elleri dizinde birleşir, 'bekledi'de baş hafifçe arkadaşına döner
  stool(ctx, 650, B_FLOOR, 120, 160);
  const clasp = ramp(t, tO - .1, tO + .7, E.io2), look = ramp(t, tBk - .1, tBk + .8, E.io2), sK = 6.4;
  const fK = { x: 662, y: B_FLOOR - 172, s: sK, dir: 1, sty: STY.red, lk: LK_KRI, seed: 17, idle: .5, extra: drape(LK_KRI.himCol),
    p: { torso: .04, neck: .06 + .05 * look, head: .12 + .1 * look, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [826, B_FLOOR - 3, 0], fF: [790, B_FLOOR - 3, 0] } };
  { const { J, M } = joints(ctx, fK); const kN = jointPt(ctx, M, J.LN.knee), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .45));
    const c = [kN[0] - 10, kN[1] - 22];
    fK.ik.hN = lerp2([th[0] + 4, th[1] - 12], c, clasp); fK.ik.hF = lerp2([th[0] - 14, th[1] - 10], [c[0] - 12, c[1] + 2], clasp); }
  figure(ctx, fK);
}
// tek kol (omuz kadraj dışında): kil üst kol + kısa khiton kolluğu (seyreltik sır, koyu kenar, iki kıvrım), dirsek, ön kol, açık avuç.
// figure() ile aynı uzuv profilleri (PROF, HAND). Tur 2: önceki koyu üst kol 'şekilsiz kütle' okunuyordu.
function loneArm(ctx0, sh, wr, s, o = {}) {
  const T = ctx0.getTransform(), ctx = layer('arm'); ctx.setTransform(T);
  const r = ik2(sh, wr, BL.up * s, BL.fo * s, 1), el = r.j, lw = .32;
  const at = (a, b, fn) => { ctx.save(); ctx.translate(a[0], a[1]); ctx.rotate(Math.atan2(b[1] - a[1], b[0] - a[0]) - PI / 2); ctx.scale(s, s); fn(); ctx.restore(); };
  const limb = (prof, L, col) => () => { ctx.beginPath(); spline(ctx, limbPts(prof, L)); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = SK.ink; ctx.stroke(); };
  at(sh, el, limb(PROF.up, BL.up, SK.clay));
  ctx.save(); ctx.translate(el[0], el[1]); ctx.scale(s, s); ctx.beginPath(); ctx.arc(0, 0, 2.45, 0, TAU); ctx.fillStyle = SK.clay; ctx.fill(); ctx.restore();
  at(el, r.e, limb(PROF.fo, BL.fo, SK.clay));
  at(el, r.e, () => { ctx.beginPath(); ctx.moveTo(-2.2, -.6); ctx.quadraticCurveTo(-.2, 1.4, 1.6, .2); ctx.lineWidth = .3; ctx.strokeStyle = SK.ink; ctx.stroke(); });
  // kolluk: omuzdan üst kolun ortasına
  at(sh, el, () => { const SL = BL.up * .55, pr = PROF.up.filter(q => q[0] <= .55).concat([[.55, 3.3, 3.2]]), k = 1.12;
    const sp = pr.map(([u, a]) => [a * k, u * BL.up]).concat(pr.slice().reverse().map(([u, , b]) => [-b * k, u * BL.up]));
    ctx.beginPath(); poly(ctx, sp); ctx.fillStyle = '#7A3A22'; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = SK.ink; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(3.5, SL); ctx.lineTo(-3.4, SL); ctx.lineWidth = .7; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(1.4, 1.2); ctx.quadraticCurveTo(2.2, SL * .5, 1.2, SL - .6); ctx.moveTo(-1.4, 1.6); ctx.quadraticCurveTo(-.6, SL * .55, -1.8, SL - .4); ctx.lineWidth = .26; ctx.stroke(); });
  // avuç yukarı, parmaklar kâsenin ayağının altında
  ctx.save(); ctx.translate(r.e[0], r.e[1]); ctx.rotate(Math.atan2(r.e[1] - el[1], r.e[0] - el[0]) - PI / 2 + .25); ctx.scale(s, s);
  ctx.beginPath(); spline(ctx, THUMB); ctx.fillStyle = SK.clay; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = SK.ink; ctx.stroke();
  ctx.beginPath(); spline(ctx, HAND.flat); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(1.2, 3.2); ctx.lineTo(.2, 6.4); ctx.moveTo(.1, 3.0); ctx.lineTo(-.7, 6.2); ctx.lineWidth = .24; ctx.stroke(); ctx.restore();
  if (o.tint) { ctx.globalCompositeOperation = 'source-atop'; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = o.tint; ctx.fillRect(0, 0, CW, CH); ctx.globalCompositeOperation = 'source-over'; }
  ctx0.save(); ctx0.setTransform(1, 0, 0, 1, 0, 0); ctx0.drawImage(LY.arm, 0, 0); ctx0.restore();
}
// =================== C: el ve kâse (yakın) ===================
// kylix (Atina, MÖ 5. yy, C tipi): çok sığ ve geniş çanak, kısa kalın ayak, iki yatay kulp. Dış yüz donuk pişmiş toprak,
// iç yüz ve dudak bandı siyah sır. Metal parlaması, beyaz yansıma ve hale YOK (tur 2: altın parlak kâse 'kutsal kâse / spor kupası' okunuyordu).
// (x, y): sapın ortası (elin kavradığı yer); w: çanak genişliği. Çanak düz tutulur, dudağa gitmez.
const KYL = { body: '#E07E40', low: '#C96A33', glaze: '#120A07', line: '#1C0E08' };
function kylix(ctx, x, y, w, o = {}) {
  const k = w / 200, ln = 2.2 / k, ry = 5 + 13 * (o.tilt || 0); // o.tilt: hafif yukarıdan bakış (iç yüzün siyah sırrı görünür; küçük boyda 'kâse' okunur)
  ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  // kulplar: çanağın dudağının altından yatay çıkan, ucu hafif kalkık halka
  for (const sg of [-1, 1]) {
    const path = () => { ctx.beginPath(); ctx.moveTo(sg * 86, -30); ctx.bezierCurveTo(sg * 112, -28, sg * 134, -30, sg * 128, -42); ctx.bezierCurveTo(sg * 124, -48, sg * 104, -44, sg * 92, -38); };
    path(); ctx.strokeStyle = KYL.line; ctx.lineWidth = 11; ctx.stroke(); path(); ctx.strokeStyle = KYL.body; ctx.lineWidth = 7; ctx.stroke();
  }
  // ayak: kısa kalın sap (siyah sır halka) + yayvan disk (kil, üst yüzü sır çizgi)
  ctx.fillStyle = KYL.body; ctx.beginPath(); ctx.moveTo(-16, -14); ctx.lineTo(16, -14); ctx.lineTo(13, 2); ctx.quadraticCurveTo(40, 6, 46, 14); ctx.lineTo(46, 19); ctx.lineTo(-46, 19); ctx.lineTo(-46, 14); ctx.quadraticCurveTo(-40, 6, -13, 2); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = KYL.line; ctx.lineWidth = ln; ctx.stroke();
  ctx.fillStyle = KYL.glaze; ctx.fillRect(-15, -10, 30, 7);
  ctx.strokeStyle = KYL.glaze; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-40, 12); ctx.quadraticCurveTo(0, 8, 40, 12); ctx.stroke();
  // çanak dış yüzü: donuk kil, alt yarı bir ton koyu (biçim; parlama değil)
  const bowl = () => { ctx.beginPath(); ctx.moveTo(-102, -46); ctx.quadraticCurveTo(-96, -18, -16, -14); ctx.lineTo(16, -14); ctx.quadraticCurveTo(96, -18, 102, -46); ctx.closePath(); };
  bowl(); ctx.fillStyle = KYL.body; ctx.fill();
  ctx.save(); bowl(); ctx.clip(); ctx.fillStyle = KYL.low; ctx.beginPath(); ctx.ellipse(0, -10, 96, 16, 0, 0, TAU); ctx.fill(); ctx.restore();
  bowl(); ctx.strokeStyle = KYL.line; ctx.lineWidth = ln; ctx.stroke();
  // dudak bandı (siyah sır) ve iç yüz (siyah sır; sıvı görünmez)
  ctx.fillStyle = KYL.glaze; ctx.beginPath(); ctx.ellipse(0, -46, 102, ry, 0, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.ellipse(0, -46, 102, ry, 0, 0, PI); ctx.ellipse(0, -46 + 6, 101, ry, 0, PI, 0, true); ctx.closePath(); ctx.fill(); // dudak bandı (ön yarı)
  ctx.restore();
}
function sceneC(ctx, t) {
  const P = ZAMAN.planId('C'), tK = Wd('E18', 'kâseyi'), tA = Wd('E18', 'aldı.'), tT = Wd('E18', 'Titremedi,'), tD = Wd('E18', 'dik'), tBa = Wd('E18', 'baktı.');
  baseView(ctx);
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  camAt(ctx, lerp(1010, 1040, E.sine(u)), lerp(560, 545, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
  // soğuk, koyu zemin (rakip kapakların sıcak turuncusundan ayrışır)
  nightGlaze(ctx, { x: 1250, y: 520, r: 1100, cool: 'rgba(44,60,88,.5)' });
  // kâse noktası (sabit: el titremez)
  const cup = [1270, 640], cw = 430;
  // uzanan el: görevlinin eli sağdan kâseyi getirir, 'aldı'dan sonra bırakıp çekilir
  const give = ramp(t, P.t0, tK + .1, E.out3), leave = ramp(t, tA + .25, tA + 1.1, E.io2);
  const cupX = lerp(cup[0] + 260, cup[0], give), cupY = lerp(cup[1] + 30, cup[1], give);
  // Sokrates: oturur, sağa bakar; baş karenin sol üstünde (kadraj içinde), yüz koyu gölgede; el kâsenin sapına
  const s = 22;
  const grip = ramp(t, tK - .35, tA + .05, E.io2);
  const hand0 = [cup[0] - 300, cup[1] + 330], hand1 = [cupX - 18, cupY - 4]; // el başta kucakta, açık (yumruk/kalkık el okunmasın)
  const look = ramp(t, tD - .25, tD + .35, E.io2);
  const fS = { x: 520, y: 1220, s, dir: 1, sty: STY.red, lk: LK_SOK, seed: 5, idle: .35, noFarArm: true, faceW: 1.1, extra: drape(LK_SOK.himCol),
    p: { torso: .12, neck: .1 - .05 * look, head: .18 - .14 * look, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: grip > .8 ? 'fist' : 'open', eyeWide: .25 * look, scowl: .25 * look, mouthFlat: true } };
  fS.ik = { hN: lerp2(hand0, hand1, grip) };
  // kâse önce (el sapın önünde kalır)
  // görevlinin kolu: omzu kadraj dışında (sağ üst); yalnız koyu himation kolu, ön kol ve avuç kâsenin ayağının altında. 'aldı'dan sonra çekilir
  if (leave < 1) loneArm(ctx, [1990 + 200 * leave, 470], [cupX + 30 + 420 * E.in2(leave), cupY + cw / 200 * 22 + 160 * leave], 22, { tint: 'rgba(16,22,34,.46)' });
  kylix(ctx, cupX, cupY, cw, { tilt: .45 });
  // figür: soğuk gölge (kil sönük), sağdan kâseden yansıyan sıcak ışık yalnız elde ve sakal ucunda
  shadedFigure(ctx, fS, { tint: 'rgba(16,22,34,.46)' }); // tur 2: kâseden figüre düşen ışık yok
}

// =================== D: Platon yazar; 'hastaydı'da kırmızı figürden beyaz zemine (orta → ayrıntı) ===================
// rulo düzlemi: masa üstü öne eğik (vazo ressamının düz perspektifi); düzlem → dünya. Sütun dar (eski rulolar gibi), yazı bitişik (scriptio continua)
const D_PL = { ox: 704, oy: 588, sx: 1, sy: .5, sh: -.04 }; // tur 2: rulo Platon'un dizlerinde, izleyiciye eğik (masa/kürsü yok)
const dPl = (x, y) => [D_PL.ox + x + y * D_PL.sh, D_PL.oy + y * D_PL.sy];
const D_H = 18, D_LS = .2, D_X0 = 6, D_DY = 28;
// Phaidon 59b (kamu malı özgün metin, büyük harf, aksansız): odadakilerin listesi ... ve "Πλάτων δὲ οἶμαι ἠσθένει" (Platon hastaydı sanırım)
const D_PRE = 'ΚΑΙΑΝΤΙΣΘΕΝΗΣΗΝΔΕΚΑΙΚΤΗΣΙΠΠΟΣΟΠΑΙΑΝΙΕΥΣΚΑΙΜΕΝΕΞΕΝΟΣΚΑΙΑΛΛΟΙΤΙΝΕΣΤΩΝΕΠΙΧΩΡΙΩΝ';
const D_LINES = (() => { const L = []; for (let i = 0; i < D_PRE.length; i += 12) L.push(D_PRE.slice(i, i + 12)); L.push('ΠΛΑΤΩΝΔΕ', 'ΟΙΜΑΙΗΣΘΕΝΕΙ'); return L.map((s, k) => ({ s, y: 22 + k * D_DY })); })();
const D_NL = D_LINES.length, D_LW = D_NL - 3; // D_LW: plan başında yazılmakta olan satır; son iki satır anahtar cümle
function dipX(s, h, p, ls = D_LS) { const g = [...s].map(ch => DIP[ch] || DIP[' ']), n = g.length, q = p * n; let x = 0; for (let i = 0; i < n; i++) { const w = g[i][0] * h; if (q <= i) break; x += Math.min(1, q - i) * w + (q >= i + 1 ? ls * h : 0); } return x; }
function dTimes() {
  const F = 'F02';
  return { y0: ZAMAN.planId('D').t0, yaz: Wd(F, 'yazar.', 1, true), iki: Wd(F, 'İkisi'), mah: Wd(F, 'mahkemede:'), ora: Wd(F, 'oradaydım.', 1, true), uc: Wd(F, 'Üçüncüsü'),
    pl: Wd(F, 'Platon', 2), plE: Wd(F, 'Platon', 2, true), /* ikinci 'Platon': alıntıdaki */ has: Wd(F, 'hastaydı'), san: Wd(F, 'sanırım.'), sanE: Wd(F, 'sanırım.', 1, true) };
}
// satırların yazılma oranı ve kalem ucu (düzlem koordinatı)
function dWrite(t) {
  const T = dTimes();
  const LW = ramp(t, T.y0 - 1.0, T.yaz + .2, E.lin) * .999; // ilk kareden yazıyor (hareketli)
  const L4s = T.uc + .5;
  // anahtar cümle 20 harf: ΠΛΑΤΩΝ (6) "Platon" sözcüğü bitene kadar; kalan 14 harf "sanırım"ın sonuna kadar
  const nA = [...D_LINES[D_NL - 2].s].length, nB = [...D_LINES[D_NL - 1].s].length, N = nA + nB, k1 = 6 / N;
  const q = t < L4s ? 0 : t < T.plE ? k1 * ramp(t, L4s, T.plE, E.lin) : k1 + (1 - k1) * ramp(t, T.plE, T.sanE + .2, E.lin);
  const pA = clamp(q * N / nA), pB = clamp((q * N - nA) / nB);
  const prog = D_LINES.map((_, k) => k < D_LW ? 1 : k === D_LW ? LW : k === D_NL - 2 ? pA : pB);
  const tipOn = (li, p) => { const L = D_LINES[li], x = D_X0 + dipX(L.s, D_H, p), n = [...L.s].length; return [x, L.y - D_H * .5 + Math.sin(p * n * PI * 2) * D_H * .28]; };
  const ink = [150, 95]; // ara: kalem ruloyu bırakır, el rulonun üstünde durur (yüze gitmez)
  let tip, lift = 0;
  const a = tipOn(D_LW, LW), b = tipOn(D_NL - 2, 0), cA = tipOn(D_NL - 2, pA), cB = tipOn(D_NL - 1, pB);
  if (t < T.yaz + .2) tip = a;
  else if (t < T.mah) { const u = ramp(t, T.yaz + .2, T.mah, E.io2); tip = lerp2(a, [a[0] - 30, a[1] - 30], u); lift = u; }
  else if (t < T.ora) { const u = ramp(t, T.mah, T.mah + .7, E.io2), u2 = ramp(t, T.mah + .9, T.ora, E.io2); tip = lerp2(lerp2([a[0] - 30, a[1] - 30], ink, u), [b[0] + 30, b[1] - 40], u2); lift = 1 - .6 * u * (1 - u2); }
  else if (t < L4s) { const u = ramp(t, T.uc - .2, L4s, E.io2); tip = lerp2([b[0] + 30, b[1] - 40], b, u); lift = 1 - u; }
  else if (t < T.sanE + .25) { if (pA < 1) tip = cA; else { const k = smooth(clamp(pB * nB / 1.6)); tip = lerp2(cA, cB, k); lift = Math.sin(k * PI) * .6; } }
  else { const u = ramp(t, T.sanE + .25, T.sanE + 1.1, E.io2); tip = lerp2(cB, [170, 150], u); lift = .35 * u; } // kalem ruloyu bırakır, sağ üste kalkar: satır açıkta kalır
  return { prog, tip, lift, T };
}
// kucaktaki rulo (figure() içinde, yakın koldan önce; dünya koordinatı Wm ile): yaprak, iki sarılı uç, yazı, ruloyu tutan sol el
function dScroll(G, Wm, prog, W2, s) {
  const g = G.g; g.save(); g.setTransform(Wm);
  const RW = 222, RH = 252, P0 = dPl(-14, 0), P1 = dPl(RW, 0), P2 = dPl(RW, RH), P3 = dPl(-14, RH);
  const sheet = W2 ? '#F2E6CC' : SK.clayL, roll = W2 ? '#D9C49A' : SK.clay, tcl = W2 ? SK.sepia : SK.ink;
  G.part(c => poly(c, [P0, P1, P2, P3]), { fill: sheet, cutW: 2.2 / G.LWK });
  for (const [a, b, sg] of [[P0, P3, -1], [P1, P2, 1]]) {
    const o = sg * 13, n = [-(b[1] - a[1]), b[0] - a[0]], L = Math.hypot(...n), nx = n[0] / L * 13, ny = n[1] / L * 13;
    const q = [[a[0] + o - nx * 0, a[1] - 8], [a[0] + o + sg * 13, a[1] - 8], [b[0] + o + sg * 13, b[1] + 8], [b[0] + o, b[1] + 8]];
    const r = [[a[0] + o - 13, a[1] - 8], [a[0] + o + 13, a[1] - 8], [b[0] + o + 13, b[1] + 8], [b[0] + o - 13, b[1] + 8]];
    G.part(c => { c.moveTo(...r[0]); c.lineTo(...r[1]); c.lineTo(...r[2]); c.lineTo(...r[3]); c.closePath(); }, { fill: roll, cutW: 2.2 / G.LWK });
  }
  if (G.pass === 'fig') {
    g.setTransform(Wm.multiply(new DOMMatrix([D_PL.sx, 0, D_PL.sh, D_PL.sy, D_PL.ox, D_PL.oy])));
    D_LINES.forEach((L, i) => { if (prog[i] > 0) dipinto(g, L.s, D_X0, L.y - D_H / 2, D_H, { col: tcl, align: 'left', p: prog[i], w: .11, ls: D_LS, seed: 5 + i }); });
    g.setTransform(Wm);
  }
  // sol el sol uçtaki sarılı kısmı kavrar (parmaklar rulonun önünde)
  const hp = dPl(-27, 130);
  g.translate(hp[0], hp[1]); g.rotate(-.35); g.scale(s, s);
  G.part(c => spline(c, HAND.fist), { cutW: .5 });
  if (G.pass === 'fig') { g.save(); g.globalCompositeOperation = 'destination-out'; g.lineWidth = .3; g.beginPath(); g.moveTo(1.6, 2.4); g.lineTo(-.6, 2.6); g.moveTo(1.8, 3.6); g.lineTo(-.4, 3.8); g.stroke(); g.restore(); }
  g.restore();
}
const D_FL = 900;
function dScene(ctx, t, W2) { // W2: beyaz zemin sürümü
  const { prog, tip, lift } = dWrite(t);
  const FL = D_FL;
  if (W2) whiteGround(ctx, { x: 820, y: 480 }); else nightGlaze(ctx, { x: 820, y: 480, r: 1200, cool: 'rgba(46,60,86,.36)' });
  ctx.strokeStyle = W2 ? SK.sepiaL : SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
  // kalem ucu dünyada; el ucun solunda ve üstünde (kamış kalem ~ el boyu)
  const tw = dPl(tip[0], tip[1]);
  const hand = [tw[0] - 26, tw[1] - 54 - 22 * lift];
  const s = 8.4, pel = [600, FL - 192], Wm = ctx.getTransform();
  const prT = prog;
  const f = { x: pel[0], y: pel[1], s, dir: 1, sty: W2 ? STY_LEK : STY.red, lk: W2 ? LK_PLA_W : LK_PLA, seed: 23, idle: .45,
    preArm: (G, J) => { G.drapeCol = W2 ? LK_PLA_W.himCol : LK_PLA.himCol; lapDrape(G, J); dScroll(G, Wm, prT, W2, s); },
    p: { torso: .26 + .04 * Math.sin(t * .6), neck: .22, head: .55, handN: 'fist', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [800, FL - 3, 0], fF: [760, FL - 3, 0], hN: hand, hF: dPl(-20, 130) } };
  // tabure
  ctx.fillStyle = W2 ? '#D8C29C' : SK.clay; ctx.fillRect(500, FL - 186, 150, 15); ctx.fillStyle = W2 ? '#CDB48C' : SK.clayD; ctx.fillRect(514, FL - 171, 13, 171); ctx.fillRect(622, FL - 171, 13, 171);
  if (W2) { ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2; ctx.strokeRect(500, FL - 186, 150, 15); }
  figure(ctx, f);
  // kalem (kamış): elden uca
  ctx.strokeStyle = W2 ? SK.sepia : '#2A1A10'; ctx.lineWidth = 3.4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hand[0] - 4, hand[1] + 10); ctx.lineTo(tw[0], tw[1]); ctx.stroke();
  return tw;
}
// eşikli çözülme: beyaz zemin kalem ucundan dışa doğru, yatay 'kazıma' izleriyle açılır (iki kare saydamlıkla karışmaz)
let D_NZ = null;
function dNoise() {
  if (D_NZ) return D_NZ;
  const w = 480, h = 270, a = new Float32Array(w * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) a[y * w + x] = .7 * noise2(x * .008, y * .16, 3) + .3 * noise2(x * .03, y * .4, 8);
  return (D_NZ = { w, h, a, cv: makeCanvas(w, h) });
}
function sceneD(ctx, t) {
  const P = ZAMAN.planId('D'), T = dTimes();
  const u = clamp((t - P.t0) / (P.t1 - P.t0));
  const DC = () => [lerp(800, 770, E.sine(u)), lerp(585, 590, E.sine(u)), lerp(1.18, 1.55, E.sine(u))];
  const cam = () => { baseView(ctx); camAt(ctx, ...DC()); };
  const tr0 = T.has, tr1 = T.has + .8, m = ramp(t, tr0, tr1, E.lin);
  if (m <= 0) { cam(); dScene(ctx, t, false); return { white: 0 }; }
  if (m >= 1) { cam(); dScene(ctx, t, true); return { white: 1 }; }
  cam(); const tw = dScene(ctx, t, false);
  const sp = ctx.getTransform().transformPoint(new DOMPoint(tw[0], tw[1]));
  const wx = layer('white'); wx.setTransform(1, 0, 0, 1, 0, 0); { const c0 = ctx; baseView(wx); camAt(wx, ...DC()); dScene(wx, t, true); }
  // maske (çeyrek çözünürlük): uzaklık + gürültü < eşik → beyaz; kenar 1 piksel
  const N = dNoise(), mx = N.cv.getContext('2d'), im = mx.createImageData(N.w, N.h), d = im.data;
  const cx = sp.x / CW * N.w, cy = sp.y / CH * N.h, R = Math.hypot(N.w, N.h) * .82, thr = E.io2(m) * 1.45;
  for (let y = 0; y < N.h; y++) for (let x = 0; x < N.w; x++) { const v = Math.hypot((x - cx), (y - cy) * 1.25) / R + (N.a[y * N.w + x] - .5) * .55; const al = clamp((thr - v) / .012); d[(y * N.w + x) * 4 + 3] = al * 255; }
  mx.putImageData(im, 0, 0);
  wx.setTransform(1, 0, 0, 1, 0, 0); wx.globalCompositeOperation = 'destination-in'; wx.imageSmoothingEnabled = true; wx.drawImage(N.cv, 0, 0, CW, CH); wx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.white, 0, 0); ctx.restore();
  return { white: m };
}

// =================== E: David, Sokrates'in Ölümü (1787) — ilk kare kâse, sonra ayak ucundaki Platon (ayrıntı → orta) ===================
const IMG = {};
function loadImg(n) { return new Promise((res, rej) => { const i = new Image(); i.onload = () => { IMG[n] = i; res(i); }; i.onerror = rej; i.src = 'gorsel/' + n; }); }
const E_IMG = 'david1787_met31.45.jpg';
// tablo dünyada 1920 genişliğe oturur; noktalar tablo oranı (0..1)
const E_CUP = [.5185, .4572], E_PLA = [.276, .56];
function sceneE(ctx, t) {
  const P = ZAMAN.planId('E'), im = IMG[E_IMG]; if (!im) return;
  const Wt = 1920, Ht = Wt * im.height / im.width, w = q => [q[0] * Wt, q[1] * Ht];
  const tA = Wd('A02', 'anlatan'), tY = Wd('A02', 'yatağın'), tU = Wd('A02', 'ucunda');
  const c0 = [...w(E_CUP), 2.7], c1 = [...w([E_PLA[0] + .015, E_PLA[1] + .07]), 1.75];
  const drift = ramp(t, P.t0, tA, E.lin), pan = ramp(t, tA, tY, E.io3);
  const c = [lerp(c0[0] - 30 + 40 * drift, c1[0], pan), lerp(c0[1] + 30, c1[1], pan), lerp(c0[2] + .12 * drift, c1[2], pan) + .06 * ramp(t, tY, P.t1, E.sine)];
  baseView(ctx); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  camAt(ctx, c[0], c[1], c[2]);
  ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0, Wt, Ht);
  // küçük kırmızı ok: 'ucunda'da kendini çizer, Platon'un başına
  const a = ramp(t, tU - .1, tU + .45, E.out3);
  if (a > 0) {
    const hp = w([E_PLA[0] + .006, E_PLA[1] - .07]), from = [hp[0] + 120, hp[1] - 95], to = [hp[0] + 26, hp[1] - 20], tip = lerp2(from, to, a);
    ctx.save(); ctx.strokeStyle = '#D8392B'; ctx.fillStyle = '#D8392B'; ctx.lineWidth = 6 / c[2] * 1.6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(...from); ctx.lineTo(...tip); ctx.stroke();
    if (a > .6) { const d = sub(to, from), L = len(d), n = scl(d, 1 / L), k = 16 / c[2] * 1.6, o = [-n[1], n[0]];
      ctx.beginPath(); ctx.moveTo(...tip); ctx.lineTo(...add(tip, add(scl(n, -k * 1.6), scl(o, k)))); ctx.lineTo(...add(tip, add(scl(n, -k * 1.6), scl(o, -k)))); ctx.closePath(); ctx.fill(); }
    ctx.restore();
  }
}

// =================== kare düzeni ===================
const SCENES = { A: sceneA, B: sceneB, C: sceneC, D: sceneD, E: sceneE };
function drawScene(ctx, t) {
  const p = ZAMAN.plan(t); if (!p) return {};
  ctx.save(); const r = SCENES[p.id](ctx, t) || {}; ctx.restore();
  return { id: p.id, ...r };
}
function post(ctx, fi, o = {}) {
  if (o.id === 'E') return; // gerçek görsel: doku yok
  const wht = o.white || 0;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = lerp(.5, .32, wht); ctx.drawImage(TEX.clay, 0, 0, CW, CH);
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = lerp(.85, .35, wht); ctx.drawImage(TEX.vig, 0, 0, CW, CH);
  const g = Math.floor(fi / 2), r = rng(g + 1), L = TEX.grain.length;
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = .06;
  const ox = -r() * 512, oy = -r() * 512, tile = TEX.grain[g % L];
  for (let y = oy; y < CH; y += 512) for (let x = ox; x < CW; x += 512) ctx.drawImage(tile, x, y);
  ctx.restore();
}
