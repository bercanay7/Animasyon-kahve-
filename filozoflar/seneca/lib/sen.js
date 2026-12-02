// Seneca: fresk dünyası ve kapı (K3, tur 1–3) sahneleri, film için yeniden kullanılabilir yardımcılar. ORTAK DOSYA: yalnız başkan değiştirir.
// Kaynak: kapi/fresk/sen.js (üslup kapısından geçen kod). Yardımcı gövdeleri kapıdakiyle AYNI; değişen yalnız sahne girişleri:
//   kapıdaki ZAMAN.planId(...) yerine u (plan ilerlemesi 0..1, film.js st.p) parametresi; baseView → baseT; Wd(…, 1, true) → Wd(…, 0, true)
//   (film.js Wd'de n sıfırdan sayar: 0 = ilk geçiş). Kapıdaki post/drawScene/SCENES alınmadı (film.js post'u ezmesin: Sokrates dersi).
// AD ÇAKIŞMASI YOK: her şey bu IIFE'nin içinde; dışarıya yalnız tek nesne çıkar: SEN. Set dosyaları SEN.classroom(…), SEN.FR … diye kullanır.
// Bağımlılık: lib/fresk/* (motor), lib/film.js (S, Se, Wd, A), lib/ilkel.js (camAt, layer, jointPt, joints, headPt, CW, CH).
// Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
'use strict';
const SEN = (() => {
// ---- palet (Pompei IV. üslup; toprak boyalar) ----
const FR = {
  red: '#B4402F', redL: '#C2503C', redD: '#8E2E22',            // zinober / kırmızı toprak pano
  ochre: '#D7A851', ochreL: '#E6C07A', ochreD: '#B0812F',      // sarı okra pano ve friz
  cream: '#EDE1C6', creamD: '#D9C8A4',                         // sıva beyazı: ince çerçeve, dar mimari aralıklar
  green: '#7F8C63', greenD: '#55603F', blue: '#8FA7AE',        // yeşil toprak (çelenk, manzara), soluk mavi (gök)
  black: '#1E1915', blackL: '#2C2520',                         // yalnız alt bant (dado) ve ince çizgiler
  floor: '#D8C7A3', floorD: '#BFA982',                         // zemin: açık mozaik (kırmızı değil: kan okunmasın)
  gold: '#E3AE3C', goldD: '#8C6418',                           // tek vurgu: defne (kapak A)
  amber: '#C9792C', amberD: '#8A4A18', amberL: '#E09A4A',      // tek vurgu: Seneca'nın masası (kapak B)
  ivory: '#EFE6D2',
};
// figür stili: koyu siluet (sıcak koyu toprak), iç çizgi sıva rengi fırça; kadın teni sıcak (Paulina'nın kuralı)
const STY_FR = { fill: '#2B1E18', cut: '#D2A86E', red: '#7A3324', white: '#D49A73', line: '#2B1E18', hair: '#2B1E18' };
// Paulina'nın solgunluğu (son perde): fildişi-gri ten
const STY_FR_PALE = { ...STY_FR, white: '#CFC6B6' };

// ---- doku: sıva (mat, benekli, fırça izli). Çarpma ile post'ta uygulanır ----
function buildPlaster() {
  const r = rng(11);
  const big = makeCanvas(W / 4, H / 4), bx = big.getContext('2d'), id = bx.createImageData(big.width, big.height);
  for (let y = 0; y < big.height; y++) for (let x = 0; x < big.width; x++) {
    let v = 0, a = .55, f = 1 / 70;
    for (let o = 0; o < 4; o++) { v += a * noise2(x * f, y * f, o + 21); a *= .5; f *= 2.2; }
    const k = (y * big.width + x) * 4, gg = 238 + (v - .5) * 40;
    id.data[k] = gg; id.data[k + 1] = gg * .99; id.data[k + 2] = gg * .975; id.data[k + 3] = 255;
  }
  bx.putImageData(id, 0, 0);
  const pl = makeCanvas(W, H), px = pl.getContext('2d');
  px.imageSmoothingQuality = 'high'; px.drawImage(big, 0, 0, W, H);
  // kuru fırça izleri: kısa, hafif kavisli, karışık yönlü (mala ve fırça)
  for (let i = 0; i < 700; i++) {
    const x = r() * W, y = r() * H, L = 30 + r() * 90, a = (r() - .5) * .9 + (r() < .5 ? 0 : PI / 2) * .15, al = .02 + r() * .03;
    px.strokeStyle = `rgba(${r() < .55 ? '255,252,244' : '110,80,60'},${al})`; px.lineWidth = 2 + r() * 7; px.lineCap = 'round';
    px.beginPath(); px.moveTo(x, y); px.quadraticCurveTo(x + Math.cos(a) * L * .5 + (r() - .5) * 10, y + Math.sin(a) * L * .5 + (r() - .5) * 10, x + Math.cos(a) * L, y + Math.sin(a) * L); px.stroke();
  }
  // ince kılcal çatlaklar (seyrek, çok hafif) ve benek
  for (let i = 0; i < 26; i++) { let x = r() * W, y = r() * H; px.strokeStyle = 'rgba(90,60,45,.10)'; px.lineWidth = .8; px.beginPath(); px.moveTo(x, y); for (let k = 0; k < 10; k++) { x += (r() - .5) * 40; y += r() * 18; px.lineTo(x, y); } px.stroke(); }
  const sp = px.getImageData(0, 0, W, H), d = sp.data;
  for (let i = 0; i < d.length; i += 4) { const n = (r() - .5) * 12; d[i] = clamp(d[i] + n, 0, 255); d[i + 1] = clamp(d[i + 1] + n, 0, 255); d[i + 2] = clamp(d[i + 2] + n, 0, 255); }
  px.putImageData(sp, 0, 0);
  TEX.plaster = pl;
  const vg = makeCanvas(W, H), vx = vg.getContext('2d');
  const gr = vx.createRadialGradient(W / 2, H * .48, H * .3, W / 2, H * .5, H * 1.1);
  gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.7, 'rgba(40,20,10,.10)'); gr.addColorStop(1, 'rgba(30,14,8,.38)');
  vx.fillStyle = gr; vx.fillRect(0, 0, W, H);
  TEX.vigL = vg;
}

// ---- fresk boyama ilkelleri ----
// kuru fresk kenarı: dikdörtgen kenarları gürültüyle hafif titrer, içinde yarı saydam fırça izleri (aynı rengin açığı/koyusu)
function brushRect(ctx, x, y, w, h, col, seed = 1, o = {}) {
  const j = o.jit ?? 2.2, st = 14, pts = [];
  for (let u = 0; u <= w; u += st) pts.push([x + u, y + noise1(u * .05, seed) * j]);
  for (let v = 0; v <= h; v += st) pts.push([x + w + noise1(v * .05, seed + 1) * j, y + v]);
  for (let u = w; u >= 0; u -= st) pts.push([x + u, y + h + noise1(u * .05, seed + 2) * j]);
  for (let v = h; v >= 0; v -= st) pts.push([x + noise1(v * .05, seed + 3) * j, y + v]);
  ctx.fillStyle = col; ctx.beginPath(); poly(ctx, pts); ctx.fill();
  if (o.strokes !== false) {
    const r = rng(seed * 31 + 7), n = Math.round(w * h / 14000 * (o.dens ?? 1));
    ctx.save(); ctx.beginPath(); poly(ctx, pts); ctx.clip(); ctx.lineCap = 'round';
    for (let i = 0; i < n; i++) {
      const sx = x + r() * w, sy = y + r() * h, L = 40 + r() * 140, a = (r() - .5) * .5 + (o.vert ? PI / 2 : 0);
      ctx.strokeStyle = r() < .5 ? 'rgba(255,240,220,.05)' : 'rgba(60,20,10,.06)'; ctx.lineWidth = 6 + r() * 16;
      ctx.beginPath(); ctx.moveTo(sx, sy); ctx.quadraticCurveTo(sx + Math.cos(a) * L / 2, sy + Math.sin(a) * L / 2 + (r() - .5) * 12, sx + Math.cos(a) * L, sy + Math.sin(a) * L); ctx.stroke();
    }
    ctx.restore();
  }
}
// boyalı ince çizgi (cetvelle değil, fırçayla): hafif titrek
function brushLine(ctx, a, b, col, w, seed = 3) {
  const n = Math.max(2, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 24));
  ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath();
  for (let i = 0; i <= n; i++) { const u = i / n, nx = noise1(u * 6, seed) * w * .35; const p = [lerp(a[0], b[0], u), lerp(a[1], b[1], u)]; const d = [b[1] - a[1], a[0] - b[0]], L = Math.hypot(...d) || 1; i ? ctx.lineTo(p[0] + d[0] / L * nx, p[1] + d[1] / L * nx) : ctx.moveTo(p[0], p[1]); }
  ctx.stroke();
}
function frameLines(ctx, x, y, w, h, inset, col, lw, seed) {
  const a = [x + inset, y + inset], b = [x + w - inset, y + inset], c = [x + w - inset, y + h - inset], d = [x + inset, y + h - inset];
  brushLine(ctx, a, b, col, lw, seed); brushLine(ctx, b, c, col, lw, seed + 1); brushLine(ctx, c, d, col, lw, seed + 2); brushLine(ctx, d, a, col, lw, seed + 3);
}
// dar mimari aralık (IV. üslup "vista"): krem zemin, ince sütunlar, kısa çatı perspektifi; çapraz/haç oluşturan tek yatay yok
function vista(ctx, x, y, w, h, seed) {
  brushRect(ctx, x, y, w, h, FR.cream, seed, { dens: .6 });
  const c = FR.ochreD, cx = x + w / 2;
  // küçük tapınakçık (aedicula): iki sütun, üstte arşitrav ve kapalı alınlık üçgeni (ok gibi okunmasın); ortada dikey çizgi yok
  const ty = y + h * .2, px0 = x + w * .2, px1 = x + w * .8;
  for (const sx of [px0, px1]) { brushLine(ctx, [sx, ty], [sx, y + h - 6], c, 4, seed + sx); brushLine(ctx, [sx - 6, y + h - 6], [sx + 6, y + h - 6], c, 3, seed + 3); }
  brushLine(ctx, [px0 - 9, ty], [px1 + 9, ty], c, 4, seed + 4);
  ctx.fillStyle = FR.redD; ctx.beginPath(); ctx.moveTo(px0 - 9, ty - 4); ctx.lineTo(cx, ty - h * .085); ctx.lineTo(px1 + 9, ty - 4); ctx.closePath(); ctx.fill();
  ctx.fillStyle = FR.cream; ctx.beginPath(); ctx.moveTo(px0 + 6, ty - 8); ctx.lineTo(cx, ty - h * .085 + 9); ctx.lineTo(px1 - 6, ty - 8); ctx.closePath(); ctx.fill();
  // asılı çelenk: yeşil kavis
  ctx.strokeStyle = FR.green; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x + w * .2, y + h * .23); ctx.quadraticCurveTo(cx, y + h * .33, x + w * .8, y + h * .23); ctx.stroke();
  ctx.fillStyle = FR.greenD; for (let k = 0; k < 7; k++) { const u = k / 6, px = lerp(x + w * .2, x + w * .8, u), py = y + h * .23 + Math.sin(u * PI) * h * .05; ctx.beginPath(); ctx.ellipse(px, py + 3, 3, 6, u * 2 - 1, 0, TAU); ctx.fill(); }
}
// yaprak dalı frizi (asma/sarmaşık): okra bant üstünde ince yeşil dalga, yapraklar
function vineFrieze(ctx, x0, x1, y, h, seed) {
  brushRect(ctx, x0, y, x1 - x0, h, FR.ochre, seed, { dens: .8 });
  brushLine(ctx, [x0, y + 4], [x1, y + 4], FR.cream, 3, seed + 1); brushLine(ctx, [x0, y + h - 4], [x1, y + h - 4], FR.redD, 3, seed + 2);
  ctx.strokeStyle = FR.greenD; ctx.lineWidth = 3; ctx.beginPath();
  for (let x = x0; x <= x1; x += 8) { const yy = y + h / 2 + Math.sin(x * .025) * h * .22; x === x0 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); }
  ctx.stroke(); ctx.fillStyle = FR.green;
  for (let x = x0 + 30; x < x1; x += 63) { const yy = y + h / 2 + Math.sin(x * .025) * h * .22, sg = Math.cos(x * .025) > 0 ? -1 : 1; ctx.beginPath(); ctx.ellipse(x, yy + sg * 9, 5, 10, .6 * sg, 0, TAU); ctx.fill(); }
}
// duvar: üst friz + ana bölge (kırmızı pano / dar krem vista / okra pano) + siyah alt bant (dado). Önbellekli (statik).
const WALLC = {};
function frescoWall(ctx, key, o) {
  if (!WALLC[key]) {
    const X0 = o.x0 ?? -300, X1 = o.x1 ?? 2300, Y0 = o.y0 ?? -200, top = o.top ?? 60, dado = o.dado, base = o.base;
    const cv = makeCanvas((X1 - X0) * RS, (base - Y0) * RS), c = cv.getContext('2d'); c.setTransform(RS, 0, 0, RS, -X0 * RS, -Y0 * RS);
    // üst bölge: açık krem (sıva), friz
    brushRect(c, X0, Y0, X1 - X0, top - Y0, FR.cream, 2, { dens: .5 });
    vineFrieze(c, X0, X1, top - 54, 54, 4);
    // ana bölge: modül (pano, vista)
    const mod = o.mod || [['red', 470], ['vista', 130], ['ochre', 300], ['vista', 130]];
    let x = X0 + (o.phase || 0), i = 0;
    while (x < X1) {
      const [type, w] = mod[i % mod.length];
      if (type === 'vista') vista(c, x, top, w, dado - top, 40 + i);
      else {
        const col = type === 'red' ? FR.red : type === 'ochre' ? FR.ochre : FR.green;
        brushRect(c, x, top, w, dado - top, col, 60 + i, { vert: false });
        frameLines(c, x, top, w, dado - top, 26, type === 'red' ? FR.cream : FR.redD, 3, 80 + i);
        frameLines(c, x, top, w, dado - top, 34, type === 'red' ? FR.redD : FR.ochreD, 2, 90 + i);
      }
      // panoları ayıran ince koyu çizgi (yalnız çizgi; siyah alan değil)
      brushLine(c, [x, top], [x, dado], FR.blackL, 3, 120 + i);
      x += w; i++;
    }
    // alt bant: siyah dado, üstünde ince okra çizgi ve seyrek bitki motifi
    brushRect(c, X0, dado, X1 - X0, base - dado, FR.black, 7, { dens: .6 });
    brushLine(c, [X0, dado + 6], [X1, dado + 6], FR.ochre, 4, 8);
    brushLine(c, [X0, dado + 16], [X1, dado + 16], FR.redD, 2, 9);
    const r = rng(13); c.strokeStyle = 'rgba(127,140,99,.65)'; c.lineWidth = 2.4;
    for (let px = X0 + 120; px < X1; px += 300 + r() * 80) { const by = base - 14, hh = (base - dado) * .55; c.beginPath(); c.moveTo(px, by); c.quadraticCurveTo(px - 6, by - hh * .6, px + 10, by - hh); c.moveTo(px, by); c.quadraticCurveTo(px + 14, by - hh * .5, px + 26, by - hh * .7); c.stroke(); }
    WALLC[key] = { cv, X0, Y0, w: X1 - X0, h: base - Y0 };
  }
  const C0 = WALLC[key]; ctx.drawImage(C0.cv, C0.X0, C0.Y0, C0.w, C0.h);
}
// zemin: açık mozaik (krem tesera, siyah ince bordür çizgisi); perspektifsiz yatay şerit
function mosaicFloor(ctx, y0, y1, seed = 5) {
  brushRect(ctx, -400, y0, 2800, y1 - y0 + 400, FR.floor, seed, { dens: .4 });
  const r = rng(seed); ctx.fillStyle = 'rgba(150,120,80,.18)';
  for (let i = 0; i < 900; i++) { const x = -300 + r() * 2600, y = y0 + 6 + r() * (y1 - y0 + 200); ctx.fillRect(x, y, 5, 5); }
  brushLine(ctx, [-400, y0 + 26], [2400, y0 + 26], FR.blackL, 3, seed + 1);
  brushLine(ctx, [-400, y0 + 38], [2400, y0 + 38], FR.blackL, 2, seed + 2);
}

// ---- kişiler ----
// oturan figürde kucağa sarılı örtü (Sokrates kapısının lapDrape'i; leğen ve uyluk örtülür)
function lapDrape(G, J) {
  const T = J.T, kn = J.LN.knee[0] > J.LF.knee[0] ? J.LN.knee : J.LF.knee, hip = J.hip, R = q => rot(q, T);
  const pts = [R([-9.6, -10.5]), R([7.6, -10.5]), R([8.2, -4]), [kn[0] + 3.6, kn[1] - 3.4], [kn[0] + 4.4, kn[1] + 2.4], [kn[0] + 1.2, kn[1] + 7.2], [lerp(hip[0], kn[0], .45), kn[1] + 4.8], [hip[0] - 7, hip[1] + 5.2], [hip[0] - 10.5, hip[1] - 2]];
  G.part(c => spline(c, pts, true, .85), { fill: G.drapeCol });
  for (let i = 0; i < 4; i++) { const u = (i + .6) / 4.6, a = lerp2(R([-7, -9]), R([6, -9.5]), u), b = lerp2([hip[0] - 6, hip[1] + 4.6], [kn[0] + 2.6, kn[1] + 5.6], u);
    G.cut(c => { c.moveTo(a[0], a[1]); c.quadraticCurveTo(lerp(a[0], b[0], .5) + 1.4, lerp(a[1], b[1], .5) - 1, b[0], b[1]); }, i % 2 ? .22 : .3); }
}
const drape = col => (G, J) => { G.drapeCol = col; lapDrape(G, J); };
// Seneca: yaşlı, SAKALSIZ (Neron çağı Roma'sı; Berlin'deki yazıtlı herm), kısa ve seyrek saç, iri çene; tunika + toga (koyu)
const HAIR_SEN = [[3.6, -10.6], [1.0, -12.4], [-2.6, -12.6], [-5.6, -11.0], [-7.0, -8.4], [-7.2, -5.2], [-6.4, -2.6], [-5.2, -2.6], [-4.6, -4.6], [-3.4, -7.0], [-1.2, -9.2], [1.6, -10.4]];
const LK_SEN = { old: true, hairPts: HAIR_SEN, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .82, garment: 'robe', himation: true, robeCol: '#3A2A22', himCol: '#4E3426', noHemBand: true };
// Neron, 11 yaşında: düz, alna dökülen kâküllü saç, sakalsız, kısa tunika; baş gövdeye göre büyük
const HAIR_NER = [[4.3, -9.9], [4.9, -11.2], [3.6, -13.1], [.8, -14.3], [-2.6, -14.1], [-5.4, -12.4], [-6.9, -9.6], [-7.1, -6.4], [-6.6, -3.6], [-5.4, -3.1], [-4.4, -4.8], [-3.4, -7.0], [-1.6, -8.6], [.6, -8.9], [1.8, -9.5], [3.2, -9.3]]; // Neron sikkeleri: düz, alna dökülen kâkül (merkez K4 notu)
const LK_NER_C = { efeb: false, hairPts: HAIR_NER, bfHair: '#17100C', noBand: true, noCurls: true, headS: 1.16, thin: .9, eyeS: .8, garment: 'short', khiton: { col: '#3C2B22', edge: 1.1 }, noBelt: true };
// Neron, yetişkin (yalnız gölge): aynı bukleler, toga
const LK_NER_A = { efeb: false, hairPts: HAIR_NER, noBand: true, noCurls: true, garment: 'robe', himation: true, robeCol: '#000', himCol: '#000', noHemBand: true, jaw: true };
// Paulina: uzun giysi (stola) ve palla; sıcak ten
const LK_PAU = { fem: true, garment: 'robe', himation: true, robeCol: '#3F4434', himCol: '#5A3A2A', noHemBand: true };
// iki dost: biri sakallı (filozof dostu), biri sakalsız
const LK_DO1 = { hair: 'nape', hairPts: HAIR_RF_N, eyeS: .82, bfHair: '#17100C', noBand: true, noCurls: true, garment: 'robe', himation: true, robeCol: '#33302A', himCol: '#42392C', noHemBand: true };
const LK_DO2 = { hairPts: HAIR_MOD, eyeS: .82, bfHair: '#17100C', noBand: true, noCurls: true, garment: 'robe', himation: true, robeCol: '#3A2C26', himCol: '#3E3A30', noHemBand: true };
// yüzbaşı: miğfer, kısa tunika, pelerin
const LK_CEN = { headgear: 'helmet', garment: 'short', khiton: { col: '#3A2620', edge: 1.1 }, noBelt: true, cape: true };

// gölge: figür tek renk siluet olarak ayrı katmanda çizilir, duvara çarpma (multiply) ile basılır
function castShadow(ctx, f, o = {}) {
  const T = ctx.getTransform(), lx = layer('sh'); lx.setTransform(T);
  const J = figure(lx, { ...f, still: true, sty: STY_FR, contour: false, cutW: .001 });
  // tur 2: ikinci giysi (toga) aynı pozla yarı saydam üst üste: tunika → toga geçişi sürekli (tek karede sıçrama yok)
  if (o.over && o.over.a > 0) { lx.save(); lx.globalAlpha = o.over.a; figure(lx, { ...f, lk: o.over.lk, still: true, sty: STY_FR, contour: false, cutW: .001 }); lx.restore(); }
  lx.globalCompositeOperation = 'source-in'; lx.setTransform(1, 0, 0, 1, 0, 0); lx.fillStyle = o.col || '#3A0F0A'; lx.fillRect(0, 0, CW, CH);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = o.a ?? .5;
  if (o.blur) ctx.filter = `blur(${o.blur * RS}px)`;
  ctx.drawImage(LY.sh, 0, 0); ctx.restore();
  return J;
}
// defne çelengi (sikke portresi gibi profilde): alından enseye başın yan yüzünde, yapraklar geriye yatar; enseden iki kurdele.
// Başın ARKASINDA halka ya da ışık YOK (hale okunmasın): yapraklar başın konturunun içinde/üstünde, parlama yok.
function laurel(ctx, J, M, hs, o = {}) {
  const p = o.p ?? 1, k = o.k ?? 1, P = q => headPt(ctx, J, M, q, hs);
  const band = u => { const x = lerp(5.0, -6.6, u), y = lerp(-10.6, -9.6, u) - Math.sin(u * PI) * 2.3; return [x, y]; };
  const n = 11, leafL = 2.5 * k, leafW = .9 * k;
  const pp = (q) => P(q);
  // kurdeleler (enseden aşağı, hafif dalgalı)
  if (p > .85) {
    const a = clamp((p - .85) / .15);
    ctx.strokeStyle = o.ribbon || FR.goldD; ctx.lineWidth = Math.max(1.5, hsPx(ctx, J, M, hs) * .45); ctx.lineCap = 'round';
    for (const [dx, L] of [[0, 5.5], [.9, 4.4]]) { const s0 = pp([-6.4 + dx * .2, -9.4]), s1 = pp([-7.6 - dx, -9.4 + L * .5 * a]), s2 = pp([-7.0 - dx * 1.4, -9.4 + L * a]); ctx.beginPath(); ctx.moveTo(...s0); ctx.quadraticCurveTo(...s1, ...s2); ctx.stroke(); }
  }
  for (let i = 0; i < n; i++) {
    const u = i / (n - 1); if (u > p * 1.05) break;
    const b = band(u), b2 = band(Math.min(1, u + .05)), ang = Math.atan2(b2[1] - b[1], b2[0] - b[0]);
    for (const sg of [-1, 1]) {
      const c0 = [b[0] - Math.cos(ang) * leafL * .45 + Math.cos(ang + sg * 1.25) * leafL * .4, b[1] - Math.sin(ang) * leafL * .45 + Math.sin(ang + sg * 1.25) * leafL * .4];
      // yaprak: sivri uçlu iki kavis, dünyaya headPt ile
      const tipA = ang + PI - sg * .55, base = b, tip = [base[0] + Math.cos(tipA) * leafL, base[1] + Math.sin(tipA) * leafL];
      const m1 = [lerp(base[0], tip[0], .5) + Math.cos(tipA + PI / 2) * leafW, lerp(base[1], tip[1], .5) + Math.sin(tipA + PI / 2) * leafW];
      const m2 = [lerp(base[0], tip[0], .5) - Math.cos(tipA + PI / 2) * leafW, lerp(base[1], tip[1], .5) - Math.sin(tipA + PI / 2) * leafW];
      const B = pp(base), Tq = pp(tip), A1 = pp(m1), A2 = pp(m2);
      ctx.beginPath(); ctx.moveTo(...B); ctx.quadraticCurveTo(...A1, ...Tq); ctx.quadraticCurveTo(...A2, ...B); ctx.closePath();
      ctx.fillStyle = o.col || FR.gold; ctx.fill(); ctx.strokeStyle = o.edge || FR.goldD; ctx.lineWidth = Math.max(1, hsPx(ctx, J, M, hs) * .14); ctx.stroke();
      void c0;
    }
  }
}
function hsPx(ctx, J, M, hs) { const a = headPt(ctx, J, M, [0, 0], hs), b = headPt(ctx, J, M, [1, 0], hs); return Math.hypot(b[0] - a[0], b[1] - a[1]); }

// sıva maskesi geçişi: B sahnesi, gürültülü eşikle merkezden dışa doğru "taze sıva sürülür gibi" açılır (saydam karışım yok)
let NZ = null;
function maskNoise() {
  if (NZ) return NZ;
  const w = 480, h = 270, a = new Float32Array(w * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) a[y * w + x] = .8 * noise2(x * .01, y * .02, 5) + .2 * noise2(x * .04, y * .1, 9); // düşük frekans: düzensiz ama tek parça kenar (sıçrama/leke ya da 'bozuk görüntü' değil)
  return (NZ = { w, h, a, cv: makeCanvas(w, h) });
}
function plasterWipe(ctx, drawA, drawB, m, cx = .5, cy = .5) {
  drawA(ctx);
  const wx = layer('wipe'); drawB(wx);
  const N = maskNoise(), mx = N.cv.getContext('2d'), im = mx.createImageData(N.w, N.h), d = im.data;
  const R = Math.hypot(N.w, N.h) * .62, thr = E.io2(m) * 1.5, X = cx * N.w, Y = cy * N.h;
  for (let y = 0; y < N.h; y++) for (let x = 0; x < N.w; x++) { const v = Math.hypot((x - X) * .85, (y - Y) * 1.4) / R + (N.a[y * N.w + x] - .5) * .22; d[(y * N.w + x) * 4 + 3] = clamp((thr - v) / .015) * 255; }
  mx.putImageData(im, 0, 0);
  wx.setTransform(1, 0, 0, 1, 0, 0); wx.globalCompositeOperation = 'destination-in'; wx.imageSmoothingEnabled = true; wx.drawImage(N.cv, 0, 0, CW, CH); wx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.wipe, 0, 0); ctx.restore();
}

// ---- eşyalar ----
// kandil ayağı (candelabrum): üç ayak, ince gövde, tepsi ve kandil; yatay çubuk YOK (haç okunmasın)
function lampStand(ctx, x, y, h, t, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.strokeStyle = FR.black; ctx.fillStyle = FR.black; ctx.lineWidth = 5; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-26, 0); ctx.quadraticCurveTo(-10, -10, 0, -26); ctx.quadraticCurveTo(10, -10, 26, 0); ctx.stroke();
  ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(0, -26); ctx.lineTo(0, -h); ctx.stroke();
  ctx.beginPath(); ctx.ellipse(0, -h, 22, 5, 0, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.ellipse(4, -h - 7, 16, 6, 0, 0, TAU); ctx.fill(); ctx.fillRect(16, -h - 10, 10, 5);
  const fh = 16 + Math.sin(t * 11) * 2.5 + Math.sin(t * 6.7) * 2;
  ctx.globalCompositeOperation = 'lighter'; glow(ctx, 22, -h - 22, 150, 'rgba(255,190,110,.22)'); ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(19, -h - 10); ctx.quadraticCurveTo(26, -h - 10 - fh * .6, 23, -h - 10 - fh); ctx.quadraticCurveTo(17, -h - 10 - fh * .5, 19, -h - 10); ctx.fill();
  ctx.restore();
}
// okul sandalyesi (cathedra): yüksek, kavisli arkalık; yandan
function cathedra(ctx, x, y, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = FR.blackL; ctx.strokeStyle = FR.ochre; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(-70, -150); ctx.lineTo(60, -150); ctx.lineTo(60, -136); ctx.lineTo(-62, -136); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-70, -150); ctx.quadraticCurveTo(-96, -260, -78, -330); ctx.lineTo(-64, -330); ctx.quadraticCurveTo(-78, -260, -56, -150); ctx.closePath(); ctx.fill(); ctx.stroke();
  for (const lx of [-58, 46]) { ctx.beginPath(); ctx.moveTo(lx, -136); ctx.quadraticCurveTo(lx + (lx < 0 ? -10 : 10), -70, lx + (lx < 0 ? -4 : 6), 0); ctx.lineTo(lx + (lx < 0 ? 8 : 18), 0); ctx.quadraticCurveTo(lx + (lx < 0 ? 4 : 18), -70, lx + 12, -136); ctx.closePath(); ctx.fill(); }
  ctx.restore();
}

// =================== DERSLIK: sınıf, MS 49 (kapı K). P001 (A01), P009 (A08), P072 (H07) ===================
// 'yaşında'da el omza; 'Neron'da çocuğun duvardaki gölgesi defne taçlı yetişkin olur (kolları YANDA: tur 3 selam bulgusu)
const K_FL = 905, K_DADO = 790;
// A01 pozu (kapı K): hand (el omza), look (çocuk başını kaldırır), grow (gölge büyür), wreath (defne)
function kPose(t) {
  const tY = Wd('A01', 'yaşında'), tC = Wd('A01', 'çocuk'), tN = Wd('A01', 'Neron'), tNe = Wd('A01', 'Neron', 0, true);
  return { hand: ramp(t, tY - .2, tY + .7, E.io2), look: ramp(t, tC - .1, tC + .6, E.io2), grow: ramp(t, tN - .15, tN + .75, E.io3), wreath: ramp(t, tN + .3, tNe + .2, E.lin), tN };
}
// classroom(ctx, t, u, k, o): u plan ilerlemesi (kamera), k poz {hand, look, grow, wreath} 0..1.
// o.figures === false: boş derslik (cathedra + gölge; figür çizilmez). o.cam: [fx0, fx1, fy0, fy1, z0, z1] (varsayılan kapı K)
function classroom(ctx, t, u, k, o = {}) {
  const cm = o.cam || [1000, 1050, 560, 520, 1.0, 1.07];
  baseT(ctx);
  camAt(ctx, lerp(cm[0], cm[1], E.sine(u)), lerp(cm[2], cm[3], E.sine(u)), lerp(cm[4], cm[5], E.sine(u)) + .03 * k.grow);
  frescoWall(ctx, 'K', { dado: K_DADO, base: K_FL, top: 150, phase: -120 });
  mosaicFloor(ctx, K_FL, 1100, 5);
  // sıcak ışık soldan, alçaktan (görünmeyen kandil): duvarda yumuşak açıklık
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 420, 700, 900, 'rgba(255,220,160,.55)'); ctx.restore();
  // figürler
  const sS = 7.0, sB = 5.1;
  const fB = { x: 935, y: K_FL - 48 * sB * 1.0 + 4, s: sB, dir: -1, sty: STY_FR, lk: LK_NER_C, seed: 41, idle: .5,
    p: { torso: -.02, neck: .02 - .06 * k.look, head: -.04 - .08 * k.look, shN: .12, elN: .35, shF: .05, elF: .3, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [918, K_FL - 3, 0], fF: [945, K_FL - 3, 0] } };
  // gölgeler (önce): çocuğunki 'Neron'da büyür, yetişkin + defne
  const g = k.grow, gx = lerp(1290, 1360, g), gs = lerp(sB * .95, 7.2, g);
  const fG = { x: gx, y: K_DADO + 30 - 48 * gs, s: gs, dir: -1, lk: g < .5 ? LK_NER_C : LK_NER_A,
    p: { torso: lerp(-.02, -.07, g), neck: lerp(.02, -.08, g), head: lerp(-.04, -.18, g), shN: lerp(.12, .04, g), elN: lerp(.35, .12, g), shF: .05, elF: .14, // tur 3: yetişkin gölgenin kolları yanlarda (öne uzanan düz kol + defne = Roma/faşist selamı okunuyordu)
      handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 },
    ik: { fN: [gx - 6 * gs * .3, K_DADO + 30 - 3, 0], fF: [gx + 6 * gs * .3, K_DADO + 30 - 3, 0] } };
  fG.lk = { ...LK_NER_C, headS: lerp(1.16, 1.0, g) };
  // tur 1: Seneca'nın oturan gölgesi bacaksız, havada asılı bir gövde gibi duruyordu (hayalet); çizilmez
  castShadow(ctx, fG, { a: lerp(.42, .55, g), col: '#3A0F0A', blur: lerp(2, 1, g), over: { lk: { ...LK_NER_A, headS: fG.lk.headS }, a: smooth(clamp((g - .2) / .7)) } });
  if (k.wreath > 0) { const { J, M } = joints(ctx, fG); laurel(ctx, J, M, fG.lk.headS || 1, { p: k.wreath, k: 1.15 }); }
  cathedra(ctx, 790, K_FL, 1.15);
  if (o.figures === false) return;
  // Seneca: cathedra'da oturur, sağa (çocuğa) bakar; el çocuğun omzuna (yukarı kalkık değil, omzun üstünde)
  const fS = { x: 760, y: K_FL - 186, s: sS, dir: 1, sty: STY_FR, lk: LK_SEN, seed: 7, idle: .5, extra: drape(LK_SEN.himCol),
    p: { torso: .06, neck: .08, head: .1 - .05 * k.hand, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [880, K_FL - 3, 0], fF: [850, K_FL - 3, 0] } };
  const jb = joints(ctx, fB), shB = jointPt(ctx, jb.M, add(jb.J.shoulder, [-1.8, .2])); // omzun üstü (boyun değil: 'boğan el' okunmasın)
  const { J: JS0, M: MS0 } = joints(ctx, fS), th = jointPt(ctx, MS0, lerp2(JS0.hip, JS0.LN.knee, .55));
  fS.ik.hN = lerp2([th[0] + 8, th[1] - 14], [shB[0], shB[1] + 4], k.hand);
  fS.ik.hF = [th[0] - 18, th[1] - 8];
  figure(ctx, fB);
  figure(ctx, fS);
}

// =================== M / T: kır evi, Roma'dan dört mil (geniş). Manzara bir duvar panosu olarak açılır ===================
// M: akşam; kamera panonun çerçevesinden içeri iter, 'zengin'de pencereler yanar. T (A03): 'Askerler'de meşaleler yoldan gelir, 'sarıyor'da evi sarar.
const LP = { x0: 70, y0: 50, x1: 1850, y1: 1000 };   // pano (manzara) dünyada
const VILLA = { x: 1180, y: 640 };                    // villa kapısı (yolun bittiği yer)
const roadY = x => { const u = clamp((x - 180) / (VILLA.x - 180)); return lerp(1060, VILLA.y + 34, E.out2(u)) + Math.sin(u * PI * 1.3) * 26; };
const ROAD = groundOf(roadY);
function dabs(ctx, x, y, rx, ry, col, n, seed, a = 1) {
  const r = rng(seed); ctx.fillStyle = col; ctx.globalAlpha *= a;
  for (let i = 0; i < n; i++) { const px = x + (r() - .5) * 2 * rx, py = y + (r() - .5) * 2 * ry; if (((px - x) / rx) ** 2 + ((py - y) / ry) ** 2 > 1) continue; ctx.beginPath(); ctx.ellipse(px, py, 6 + r() * 12, 4 + r() * 7, (r() - .5) * 1.2, 0, TAU); ctx.fill(); }
  ctx.globalAlpha /= a;
}
function umbrellaPine(ctx, x, y, h, seed, col = '#4A5638') {
  ctx.strokeStyle = '#3B2E22'; ctx.lineWidth = h * .045; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + h * .06, y - h * .5, x + h * .02, y - h * .78); ctx.stroke();
  ctx.fillStyle = col; ctx.beginPath(); ctx.ellipse(x + h * .02, y - h * .86, h * .42, h * .14, 0, 0, TAU); ctx.fill();
  dabs(ctx, x + h * .02, y - h * .9, h * .4, h * .12, '#5E6B46', 26, seed, .8);
}
function cypressF(ctx, x, y, h, col = '#3E4A33') { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x, y - h); ctx.quadraticCurveTo(x + h * .15, y - h * .45, x + h * .07, y); ctx.lineTo(x - h * .07, y); ctx.quadraticCurveTo(x - h * .15, y - h * .45, x, y - h); ctx.fill(); }
function villa(ctx, t, lit) {
  const X = VILLA.x, Y = VILLA.y;
  ctx.save();
  // arka kanat ve kule (iki katlı), sonra uzun revak; kiremit damlar (toprak rengi, kırmızı değil)
  brushRect(ctx, X - 260, Y - 150, 230, 120, FR.creamD, 201, { dens: .4 });
  brushRect(ctx, X + 40, Y - 190, 150, 160, FR.cream, 202, { dens: .4 });
  ctx.fillStyle = '#9A5E3E'; ctx.beginPath(); ctx.moveTo(X - 272, Y - 150); ctx.lineTo(X - 145, Y - 182); ctx.lineTo(X - 18, Y - 150); ctx.fill();
  ctx.beginPath(); ctx.moveTo(X + 30, Y - 190); ctx.lineTo(X + 115, Y - 222); ctx.lineTo(X + 200, Y - 190); ctx.fill();
  brushRect(ctx, X - 420, Y - 70, 760, 92, FR.cream, 203, { dens: .4 });
  ctx.fillStyle = '#8E5538'; ctx.beginPath(); ctx.moveTo(X - 436, Y - 70); ctx.lineTo(X - 400, Y - 92); ctx.lineTo(X + 320, Y - 92); ctx.lineTo(X + 356, Y - 70); ctx.fill();
  // revak: sütun aralıkları gölgeli (açık okra), sütunlar krem
  for (let i = 0; i < 14; i++) { const cx = X - 400 + i * 52; ctx.fillStyle = 'rgba(150,110,60,.55)'; ctx.fillRect(cx + 9, Y - 62, 34, 70); }
  // pencereler (arka kanat, kule): 'zengin'de sırayla yanar
  const wins = [[X - 230, Y - 130], [X - 180, Y - 130], [X - 130, Y - 130], [X - 80, Y - 130], [X + 70, Y - 170], [X + 120, Y - 170], [X + 70, Y - 115], [X + 120, Y - 115]];
  wins.forEach(([wx, wy], i) => { const a = clamp(lit * wins.length - i); ctx.fillStyle = mixCol('#5A4A3A', '#F4C46A', a); ctx.fillRect(wx, wy, 16, 22);
    if (a > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, wx + 8, wy + 11, 46, `rgba(255,190,90,${.22 * a})`); ctx.restore(); } });
  // bahçe duvarı ve kapı
  brushRect(ctx, X - 520, Y + 18, 1000, 20, FR.creamD, 204, { strokes: false });
  ctx.fillStyle = '#5A4632'; ctx.fillRect(X - 14, Y - 8, 30, 46);
  // baca dumanı (ince, dalgalı; rüzgârla kayar)
  ctx.strokeStyle = 'rgba(230,226,214,.55)'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath();
  for (let k = 0; k < 24; k++) { const yy = Y - 226 - k * 9, xx = X + 150 + k * 2.2 + Math.sin(t * 1.1 - k * .35) * (3 + k * .5); k ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); }
  ctx.stroke(); ctx.restore();
}
function torch(ctx, x, y, s, t, seed) {
  const fh = (12 + Math.sin(t * 13 + seed) * 2 + Math.sin(t * 8.1 + seed * 2) * 1.6) * s;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, x, y - fh * .5, 34 * s, 'rgba(255,150,60,.30)'); ctx.restore();
  ctx.fillStyle = '#F2B451'; ctx.beginPath(); ctx.moveTo(x - 4 * s, y); ctx.quadraticCurveTo(x - 5 * s, y - fh * .6, x + Math.sin(t * 9 + seed) * 2 * s, y - fh); ctx.quadraticCurveTo(x + 5 * s, y - fh * .5, x + 4 * s, y); ctx.fill();
  ctx.fillStyle = '#FFE2A0'; ctx.beginPath(); ctx.ellipse(x, y - fh * .25, 2.2 * s, 4 * s, 0, 0, TAU); ctx.fill();
}
function landscape(ctx, t, o) {
  const ev = o.ev; // 0 akşam (M), 1 alacakaranlık (T)
  const { x0, y0, x1, y1 } = LP;
  ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
  const g = ctx.createLinearGradient(0, y0, 0, 640);
  g.addColorStop(0, mixCol('#BCC7C0', '#9AA6A6', ev)); g.addColorStop(.55, mixCol('#E2D6B4', '#D9BE92', ev)); g.addColorStop(1, mixCol('#EFD49E', '#E4AE72', ev));
  ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
  // batan ışık: disk yok (hedef/bayrak okunmasın), yalnız sıcak yumuşak açıklık
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 360, 560, 700, `rgba(255,214,150,${.75 - .25 * ev})`); ctx.restore();
  // bulut fırçaları (yavaş kayar)
  const r = rng(77); ctx.fillStyle = 'rgba(246,238,222,.5)';
  for (let i = 0; i < 9; i++) { const cx = ((r() * 2200 + t * (8 + r() * 6)) % 2200) - 140, cy = 140 + r() * 260; ctx.beginPath(); ctx.ellipse(cx, cy, 110 + r() * 120, 12 + r() * 10, 0, 0, TAU); ctx.fill(); }
  // uzak tepeler (Alban), iki sıra
  ctx.fillStyle = mixCol('#B2B49A', '#9A9C86', ev); ctx.beginPath(); spline(ctx, [[0, 600], [250, 540], [520, 560], [800, 500], [1100, 540], [1400, 495], [1700, 530], [1950, 510]], false, .8); ctx.lineTo(1950, 800); ctx.lineTo(0, 800); ctx.fill();
  ctx.fillStyle = mixCol('#97A07C', '#7F876C', ev); ctx.beginPath(); spline(ctx, [[0, 660], [300, 620], [640, 640], [980, 600], [1300, 625], [1650, 600], [1950, 630]], false, .8); ctx.lineTo(1950, 900); ctx.lineTo(0, 900); ctx.fill();
  // ova: tarlalar (okra, yeşil fırça şeritleri)
  ctx.fillStyle = mixCol('#C9B27A', '#B09566', ev); ctx.fillRect(0, 660, 2000, 400);
  for (let i = 0; i < 7; i++) { ctx.fillStyle = i % 2 ? 'rgba(127,140,99,.35)' : 'rgba(215,168,81,.25)'; ctx.beginPath(); ctx.ellipse(200 + i * 260, 720 + (i % 3) * 30, 220, 26, -.05, 0, TAU); ctx.fill(); }
  // ağaçlar villanın çevresinde
  for (const [x, y, h] of [[860, 640, 150], [1520, 630, 170], [1640, 646, 130]]) umbrellaPine(ctx, x, y, h, x | 0);
  for (const [x, h] of [[920, 120], [960, 140], [1450, 130], [1480, 110], [1590, 150]]) cypressF(ctx, x, 648, h);
  villa(ctx, t, o.lit || 0);
  // yol: kıvrılarak kapıya çıkar (açık toprak)
  ctx.fillStyle = mixCol('#E6D3A8', '#D2B98C', ev); ctx.beginPath();
  for (let x = 120; x <= VILLA.x; x += 20) { const yy = roadY(x), wv = lerp(70, 10, (x - 120) / (VILLA.x - 120)); x === 120 ? ctx.moveTo(x, yy - wv) : ctx.lineTo(x, yy - wv); }
  for (let x = VILLA.x; x >= 120; x -= 20) { const yy = roadY(x), wv = lerp(70, 10, (x - 120) / (VILLA.x - 120)); ctx.lineTo(x, yy + wv); }
  ctx.fill();
  // ön plan çalılar (koyu yeşil dabs) ve sol ön çam
  dabs(ctx, 1700, 960, 260, 90, '#58633F', 70, 31); dabs(ctx, 120, 930, 200, 110, '#4F5A39', 60, 32);
  umbrellaPine(ctx, 260, 1000, 420, 9, '#46523A');
  // kuşlar (M): eve dönen birkaç kuş, küçük kanat vuruşu
  if (o.birds) { ctx.strokeStyle = '#3A3026'; ctx.lineWidth = 2.4; for (let i = 0; i < 5; i++) { const bx = 300 + i * 70 + t * 34 + (i % 2) * 30, by = 300 + i * 18 - t * 4 + Math.sin(t + i) * 6, f = Math.sin(t * 9 + i * 1.7) * 5; ctx.beginPath(); ctx.moveTo(bx - 9, by - f); ctx.quadraticCurveTo(bx - 3, by - 2, bx, by); ctx.quadraticCurveTo(bx + 3, by - 2, bx + 9, by - f); ctx.stroke(); } }
  if (o.soldiers) o.soldiers(ctx);
  ctx.restore();
  // pano çerçevesi: duvarın kırmızısı, ince krem ve koyu çizgiler (kuru fırça kenar)
  ctx.save(); ctx.fillStyle = FR.red; ctx.beginPath(); ctx.rect(-600, -600, 3200, 2400); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
  frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, FR.cream, 3, 301);
  frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, 305);
  frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, FR.ochre, 3, 309);
}
// M (P002): akşam; kamera panonun çerçevesinden içeri iter, 'zengin'de pencereler yanar
function villaEvening(ctx, t, u) {
  const tZ = Wd('A02', 'zengin');
  baseT(ctx); ctx.fillStyle = FR.red; ctx.fillRect(0, 0, W, H);
  camAt(ctx, lerp(960, 1080, E.sine(u)), lerp(525, 600, E.sine(u)), lerp(.97, 1.22, E.io2(u)));
  landscape(ctx, t, { ev: 0, lit: ramp(t, tZ - .1, tZ + 1.4, E.lin), birds: true });
}
// P001 → P002 zaman sıçraması (kapı M0): ilk WIPE_D sn sıva maskesi; saydam karışım yok. lt: çekim içi zaman
const WIPE_D = .55;
function villaFromClass(ctx, t, u, lt) {
  if (lt < WIPE_D) { plasterWipe(ctx, c => { c.save(); classroom(c, t, 1, kPose(t)); c.restore(); }, c => { c.save(); villaEvening(c, t, u); c.restore(); }, ramp(lt, 0, WIPE_D, E.lin), .5, .48); return; }
  villaEvening(ctx, t, u);
}
// T (P004, A03): alacakaranlık; 'Askerler'de meşaleler yoldan gelir (walkScene: ayak kaymaz), 'sarıyor'da ikisi yoldan ayrılıp evin iki yanına
function villaSoldiers(ctx, t, u) {
  const tA = Wd('A03', 'Askerler'), tSa = Wd('A03', 'sarıyor');
  baseT(ctx); ctx.fillStyle = FR.red; ctx.fillRect(0, 0, W, H);
  camAt(ctx, lerp(980, 1010, E.sine(u)), lerp(640, 660, E.sine(u)), lerp(1.22, 1.3, E.sine(u)));
  const SOL = [[0, 1.05, 0], [.9, .95, 1], [1.7, 1.0, 2], [2.6, .9, 3], [3.3, .95, 4], [4.1, .88, 5]];
  const soldiers = c => {
    for (const [lag, sc, i] of SOL) {
      const go = clamp((t - tA - lag * .35) / 6.5), x = lerp(-60 - lag * 70, VILLA.x - 140 - lag * 70, E.out2(go)) + (i % 2 && t > tSa ? (i < 3 ? -1 : 1) * 140 * ramp(t, tSa + i * .2, tSa + 2.5 + i * .2, E.io2) : 0);
      const persp = lerp(1.2, .62, clamp((x - 120) / (VILLA.x - 120))) * sc;
      if (x < -40) continue;
      let hand = null;
      walkScene(c, null, x, persp, t, 1, { ground: ROAD, noCam: true, sty: STY_FR, stripe: 0, lk: LK_CEN,
        p: { shN: .55, elN: 1.15, handN: 'fist' }, onJoints: (J, M) => { hand = jointPt(c, M, J.AN.wr); } });
      if (hand) { c.strokeStyle = '#3B2E22'; c.lineWidth = 3 * persp; c.beginPath(); c.moveTo(hand[0] - 2 * persp, hand[1] + 10 * persp); c.lineTo(hand[0] + 4 * persp, hand[1] - 18 * persp); c.stroke(); torch(c, hand[0] + 4 * persp, hand[1] - 18 * persp, persp * .9, t, i); }
    }
  };
  landscape(ctx, t, { ev: lerp(.65, 1, clamp(u)), lit: 1, soldiers });
}

// =================== D / U: akşam yemeği (orta). Uzun masa YOK, karşılıklı iki sedir, figürler profilden, asimetrik ===================
const D_FL = 700, D_DADO = 600;   // tur 2: duvar alçak, zemin geniş (3/4 yüksekten bakış)
// sedir (kline/lectus) 3/4 yüksekten: üst yüzü derinlik veren paralelkenar (dx, dy: arkaya kayma), ön yüz, tornalı ayaklar, iç uçta yastık
function couch(ctx, x0, x1, y, o = {}) {
  const dx = o.dx ?? 60, dy = o.dy ?? -46, leg = o.leg ?? 90, wood = '#4A3426', k = o.k ?? 1;
  ctx.fillStyle = wood;
  for (const lx of [x0 + 24, x1 - 30, x0 + 24 + dx, x1 - 30 + dx]) { const ly = y + 30 + (lx > x1 - 40 + 1 || lx > x0 + 30 + 1 && lx < x1 - 40 ? 0 : 0); const back = lx === x0 + 24 + dx || lx === x1 - 30 + dx; const yy = back ? y + 30 + dy : y + 30;
    ctx.beginPath(); ctx.moveTo(lx - 11 * k, yy); ctx.lineTo(lx + 11 * k, yy); ctx.lineTo(lx + 6 * k, yy + leg * .45); ctx.lineTo(lx + 12 * k, yy + leg * .55); ctx.lineTo(lx + 5 * k, yy + leg); ctx.lineTo(lx - 5 * k, yy + leg); ctx.lineTo(lx - 12 * k, yy + leg * .55); ctx.lineTo(lx - 6 * k, yy + leg * .45); ctx.closePath(); ctx.fill(); void ly; }
  // çerçeve ön yüz
  ctx.fillRect(x0, y + 12, x1 - x0, 20); brushLine(ctx, [x0, y + 22], [x1, y + 22], FR.ochre, 2, 7);
  // şilte üst yüzü (paralelkenar) ve ön kalınlığı
  ctx.fillStyle = '#CDBF9E'; ctx.beginPath(); ctx.moveTo(x0 - 6, y + 12); ctx.lineTo(x1 + 6, y + 12); ctx.lineTo(x1 + 6, y - 8); ctx.lineTo(x0 - 6, y - 8); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#E0D3B4'; ctx.beginPath(); ctx.moveTo(x0 - 6, y - 8); ctx.lineTo(x1 + 6, y - 8); ctx.lineTo(x1 + 6 + dx, y - 8 + dy); ctx.lineTo(x0 - 6 + dx, y - 8 + dy); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#7F8C63'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x0 - 6 + dx * .5, y - 8 + dy * .5); ctx.lineTo(x1 + 6 + dx * .5, y - 8 + dy * .5); ctx.stroke();
  // iç uçta yastık (dirsek dayanağı)
  if (o.pillow != null) { const px = o.pillow; ctx.fillStyle = '#6E7A55'; ctx.beginPath(); ctx.ellipse(px + dx * .4, y - 18 + dy * .4, 62, 26, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#4A5638'; ctx.lineWidth = 2; ctx.stroke(); }
}
// küçük yuvarlak masa (mensa), üç kıvrık ayak; üstünde yalnız kandil (ekmek/kadeh yok)
function roundTable(ctx, x, y, r, t) {
  ctx.fillStyle = '#4A3426';
  for (const dx of [-.6, 0, .6]) { const lx = x + dx * r; ctx.beginPath(); ctx.moveTo(lx - 5, y + 8); ctx.quadraticCurveTo(lx + dx * 30 - 8, y + 50, lx + dx * 14, y + 96); ctx.lineTo(lx + dx * 14 + 10, y + 96); ctx.quadraticCurveTo(lx + dx * 30 + 6, y + 50, lx + 5, y + 8); ctx.fill(); }
  ctx.fillStyle = '#5A4030'; ctx.beginPath(); ctx.ellipse(x, y + 7, r, r * .34, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#7A5A40'; ctx.beginPath(); ctx.ellipse(x, y, r, r * .34, 0, 0, TAU); ctx.fill();
  // kandil: pişmiş toprak, emzikli; alev kıpırdar
  ctx.fillStyle = '#8A5A3A'; ctx.beginPath(); ctx.ellipse(x - 6, y - 8, 24, 9, 0, 0, TAU); ctx.fill(); ctx.fillRect(x + 12, y - 12, 18, 7);
  const fh = 18 + Math.sin(t * 11) * 2.5 + Math.sin(t * 6.7) * 2;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, x + 30, y - 24, 170, 'rgba(255,190,110,.22)'); ctx.restore();
  ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(x + 27, y - 12); ctx.quadraticCurveTo(x + 34, y - 12 - fh * .6, x + 31, y - 12 - fh); ctx.quadraticCurveTo(x + 25, y - 12 - fh * .5, x + 27, y - 12); ctx.fill();
}
// yaslanan (uzanan) figür: sol dirseği yastıkta, gövde öne-yukarı, bacaklar geriye (sedir boyunca); dir yüz yönü
function recliner(f0, o = {}) {
  const lean = o.lean ?? .95;
  // tur 3: kısa tunika (uzun giysi yatay bacakta bez torba gibi okunuyordu); yakın diz kalkık, uzak bacak düz: iki bacak ayrı, ayaklar görünür
  const lk = { ...f0.lk, garment: 'short', khiton: { col: f0.lk.robeCol || '#3A2A22', edge: 1.1 }, himation: false };
  return { ...f0, lk, p: { torso: lean, neck: -.5 - (o.up || 0), head: -.25 + (o.nod || 0), hipN: -1.95, knN: -.8, hipF: -1.52, knF: .06, ankN: .7, ankF: .9,
    handN: o.handN || 'flat', handF: 'flat', mouthFlat: true, ...(o.p || {}) } };
}
// tur 3: örtü yalnız kalça ve uyluklarda (dizlerde biter, etek kıvrımlı); baldırlar ve ayaklar açık, iki bacak ayrı okunur (kefen değil)
function legCover(ctx, f, col) {
  const { J, M } = joints(ctx, f), L = q => jointPt(ctx, M, q);
  const hip = J.hip, kn = J.LN.knee, kf = J.LF.knee;
  const pts = [[hip[0] + 7, hip[1] - 11], lerp2(hip, kn, .5).map((v, i) => v + (i ? -5 : 0)), [kn[0] + 1, kn[1] - 4], [kn[0] - 1.5, kn[1] + 2.5], lerp2(kn, kf, .5).map((v, i) => v + (i ? 3.5 : -.5)), [kf[0] - 1, kf[1] + 4], lerp2(hip, kf, .5).map((v, i) => v + (i ? 5.5 : 0)), [hip[0] + 8, hip[1] + 7]].map(L);
  ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .7); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = 2.4; ctx.strokeStyle = '#120C09'; ctx.stroke(); ctx.clip();
  ctx.strokeStyle = STY_FR.cut; ctx.lineWidth = 1.5; ctx.lineCap = 'round';
  for (let i = 0; i < 6; i++) { const u = (i + .5) / 6, a = L([hip[0] + 4, lerp(hip[1] - 9, hip[1] + 5, u)]), b = L(lerp2(kn, kf, u).map((v, k) => v + (k ? 0 : 1.5))); const m = L(lerp2([hip[0] + 4, lerp(hip[1] - 9, hip[1] + 5, u)], lerp2(kn, kf, u), .5).map((v, k) => v + (k ? (i % 2 ? 1.2 : -1.2) : 0)));
    ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo(...m, ...b); ctx.stroke(); }
  ctx.restore();
}
function door(ctx, x, y0, y1, w, open) { // arka duvarda çift kanatlı kapı; open 0..1 (kanatlar daralır, içerisi gece mavisi-gri)
  ctx.fillStyle = '#2E3236'; ctx.fillRect(x, y0, w, y1 - y0);
  const lw = w / 2 * (1 - .82 * open); ctx.fillStyle = '#5A4030';
  ctx.fillRect(x, y0, lw, y1 - y0); ctx.fillRect(x + w - lw, y0, lw, y1 - y0);
  ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 2; for (const xx of [x + 8, x + w - lw + 8]) { if (lw > 20) ctx.strokeRect(xx, y0 + 20, lw - 16, (y1 - y0) * .4); }
  brushRect(ctx, x - 22, y0 - 26, w + 44, 26, FR.ochre, 401, { strokes: false });
  ctx.fillStyle = FR.ochreD; ctx.fillRect(x - 18, y0, 16, y1 - y0); ctx.fillRect(x + w + 2, y0, 16, y1 - y0);
}
// triclinium (tur 2): iki sedir açılı (L/V), iç uçlar masaya dönük; Seneca solda dirseğine yaslanır, Paulina aynı sedirin ayak ucunda oturur;
// iki dost sağdaki (geride, yüksekte) sedirde içe (sola) dönük yaslanır. Ortada küçük yuvarlak masa ve kandil. Uzun masa yok, merkez figür yok.
function dinner(ctx, t, o) {
  frescoWall(ctx, 'D2', { dado: D_DADO, base: D_FL, top: 90, phase: 40, mod: [['red', 430], ['vista', 120], ['red', 430], ['ochre', 260], ['vista', 120]] });
  brushRect(ctx, -400, D_FL, 2800, 600, FR.floor, 6, { dens: .4 });
  { const r = rng(6); ctx.fillStyle = 'rgba(150,120,80,.16)'; for (let i = 0; i < 900; i++) ctx.fillRect(-300 + r() * 2600, D_FL + 4 + r() * 420, 5, 5);
    // mozaik bordürü perspektifle (zeminde, duvardan uzaklaşan çizgiler)
    ctx.strokeStyle = 'rgba(44,37,32,.55)'; ctx.lineWidth = 3; for (const yy of [D_FL + 24, D_FL + 36]) { ctx.beginPath(); ctx.moveTo(-400, yy); ctx.lineTo(2400, yy); ctx.stroke(); } }
  door(ctx, 1560, 240, D_FL, 170, o.door || 0);
  if (o.centurion) o.centurion(ctx);
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1000, 800, 900, 'rgba(255,214,150,.45)'); ctx.restore();
  // sağ sedir (geride): iki dost, içe (sola) dönük
  const yB = 760, sB = 5.6, look = o.look || 0, gst = o.gesture || 0, drop = o.drop || 0;
  couch(ctx, 1200, 1780, yB, { dx: -70, dy: -40, leg: 80, pillow: 1240, k: .85 });
  const f1 = recliner({ x: 1300, y: yB - 14, s: sB, dir: -1, sty: STY_FR, lk: LK_DO1, seed: 61, idle: .6 }, { lean: .85, nod: .1 * drop });
  // tur 3: dost 2 sedirin dış ucunda oturur (ayakları yerde): iki beden arasında boşluk
  const f2 = { x: 1735, y: yB - 30, s: sB, dir: -1, sty: STY_FR, lk: LK_DO2, seed: 62, idle: .6, extra: drape(LK_DO2.himCol),
    p: { torso: .06, neck: .06 + .2 * drop, head: .04 + .12 * drop, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [1620, yB + 108, 0], fF: [1650, yB + 108, 0] } };
  { const { J, M } = joints(ctx, f2), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); f2.ik.hN = [th[0] - 10, th[1] - 12]; f2.ik.hF = [th[0] + 12, th[1] - 6]; }
  for (const f of [f1]) { const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder); f.ik = { hF: [sh[0] + 24 * f.dir, sh[1] + 70], hN: [sh[0] + 38 * f.dir, sh[1] + 74] }; } // tur 3: el gövdeye yakın (Seneca'nın başına uzanmaz)
  { const { J, M } = joints(ctx, f1), sh = jointPt(ctx, M, J.shoulder); f1.ik.hN = lerp2(f1.ik.hN, [sh[0] + 50 * f1.dir, sh[1] + 48], gst); } // tur 2: el kendi göğsünün önünde (Seneca'nın yüzüne uzanmaz) // 'dostuyla': konuşur, el göğüs hizasında
  if (o.turn) { f1.p.neck -= .25; f1.p.head -= .1; }
  figure(ctx, f2); figure(ctx, f1); legCover(ctx, f1, '#4A3C2C');
  roundTable(ctx, 1010, 905, 92, t);
  // sol sedir (önde): Seneca iç uçta (sağda) dirseğine yaslanır; Paulina ayak ucunda (solda) oturur, ona dönük
  const yA = 930, sA = 6.8;
  couch(ctx, 170, 930, yA, { dx: 80, dy: -50, leg: 100, pillow: 880 });
  const pau = o.pale ? STY_FR_PALE : STY_FR, pl = o.pLook || 0;
  const fP = { x: 236, y: yA - 22 - 18, s: sA * .92, dir: 1, sty: pau, lk: LK_PAU, seed: 71, idle: .5, extra: drape(LK_PAU.himCol),
    p: { torso: .06, neck: .08 - .1 * pl + .2 * drop, head: .12 - .1 * pl + .1 * drop, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [376, yA + 128, 0], fF: [346, yA + 128, 0] } };
  { const { J, M } = joints(ctx, fP), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); fP.ik.hN = [th[0] + 10, th[1] - 12]; fP.ik.hF = [th[0] - 12, th[1] - 6]; }
  const fS = recliner({ x: 790, y: yA - 22, s: sA, dir: 1, sty: STY_FR, lk: LK_SEN, seed: 72, idle: .5 }, { lean: .9, up: o.sUp || 0 }); // film: o.sUp Seneca başını dik tutar (F04@açık)
  { const sp = o.speak || 0, { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder); fS.ik = { hF: [sh[0] + 30, sh[1] + 84], hN: lerp2([sh[0] + 60, sh[1] + 80], [sh[0] + 120, sh[1] + 40], sp) }; }
  figure(ctx, fS); legCover(ctx, fS, LK_SEN.himCol);
  figure(ctx, fP);
}
// D (P003, A02@Kır): 'Paulina'da Paulina başını kaldırır, 'dostuyla'da dost 1 göğüs hizasında konuşur, 'akşam'da Seneca'nın eli kalkar (omuz altı)
function dinnerA02(ctx, t, u) {
  baseT(ctx); camAt(ctx, lerp(940, 990, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.0, 1.06, E.sine(u)));
  const tP = Wd('A02', 'Paulina'), tD = Wd('A02', 'dostuyla'), tA = Wd('A02', 'akşam');
  dinner(ctx, t, { pLook: ramp(t, tP - .1, tP + .6, E.io2), gesture: ramp(t, tD - .1, tD + .6, E.io2) * (1 - ramp(t, tD + 1.6, tD + 2.3, E.io2)), speak: ramp(t, tA, tA + .7, E.io2) });
}
// U (P047 F04, P048 F05): aynı oda, kapı açık, yüzbaşı kapıda. o: {door 0..1, give 0..1 (tableti uzatır), drop 0..1 (dostların başı düşer),
// turn (dost 1 kapıya döner), sUp (Seneca başını dik tutar), pale (Paulina solgun), cam: [fx0, fx1, fy0, fy1, z0, z1]}. Herkesin ağzı düz.
function dinnerOrder(ctx, t, u, o = {}) {
  const cm = o.cam || [1060, 1120, 570, 580, 1.0, 1.07];
  baseT(ctx); camAt(ctx, lerp(cm[0], cm[1], E.sine(u)), lerp(cm[2], cm[3], E.sine(u)), lerp(cm[4], cm[5], E.sine(u)));
  const op = o.door ?? 1, give = o.give || 0;
  const centurion = c => {
    if (op < .3) return;
    const sC = 4.5, x = 1645, fC = { x, y: D_FL - 48 * sC + 4, s: sC, dir: -1, sty: STY_FR, lk: LK_CEN, seed: 81, idle: .3, p: { torso: .0, neck: .02, head: 0, handN: 'fist', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [x - 14, D_FL - 3, 0], fF: [x + 12, D_FL - 3, 0] } };
    const { J, M } = joints(c, fC), sh = jointPt(c, M, J.shoulder), hip = jointPt(c, M, J.hip);
    fC.ik.hN = lerp2([hip[0] - 20, hip[1] - 30], [sh[0] - 150, sh[1] + 70], give); // ön kol öne, omuz hizasının altında (selam değil)
    figure(c, fC);
    if (o.tablet === false) return;
    // emir: katlanmış tahta tablet (kapalı diptik), elde yatay
    const h2 = fC.ik.hN; c.fillStyle = '#9C7A52'; c.strokeStyle = FR.black; c.lineWidth = 2; c.beginPath(); c.rect(h2[0] - 46, h2[1] - 30, 52, 34); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(h2[0] - 46, h2[1] - 13); c.lineTo(h2[0] + 6, h2[1] - 13); c.stroke();
  };
  dinner(ctx, t, { door: op, turn: o.turn ?? true, drop: o.drop || 0, sUp: o.sUp || 0, pale: o.pale, centurion });
}

// =================== Y: el, kalem, mumlu tablet (yakın). Göz Seneca'nın kendi kalemi ===================
// Latin büyük harfleri (dipinto fırça yazısına eklenir): mumda kazınmış (stylus) çizgiler
const LAT = { A: 'Α', B: 'Β', E: 'Ε', H: 'Η', I: 'Ι', K: 'Κ', M: 'Μ', N: 'Ν', O: 'Ο', P: 'Ρ', T: 'Τ', X: 'Χ', Z: 'Ζ' };
Object.assign(DIP, {
  C: [.62, [_circ(.4, .5, .4, .5, PI * .3, PI * 1.7, 16)]],
  D: [.68, [[[0, 0], [0, 1]], [[0, 0], [.3, 0], [.6, .18], [.68, .5], [.6, .82], [.3, 1], [0, 1]]]],
  L: [.48, [[[0, 0], [0, 1], [.48, 1]]]],
  Q: [.8, [_circ(.39, .5, .39, .5), [[.46, .72], [.84, 1.06]]]],
  R: [.64, [[[0, 1], [0, 0], [.42, 0], [.6, .13], [.6, .34], [.42, .47], [0, .47]], [[.28, .47], [.64, 1]]]],
  S: [.56, [[[.54, .12], [.4, 0], [.14, 0], [0, .14], [.04, .34], [.5, .6], [.56, .82], [.42, 1], [.14, 1], [0, .88]]]],
  V: [.7, [[[0, 0], [.35, 1], [.7, 0]]]],
});
const latin = s => [...s].map(ch => LAT[ch] || ch).join('');
// De clementia I.1.1 (kamu malı özgün metin: kaynak/metin/11_seneca_latince.txt:67): "Scribere de clementia, Nero Caesar, institui, ut quodam modo speculi vice fungerer"
const Y_LEFT = ['DE CLEMENTIA', 'AD NERONEM', 'CAESAREM'];
const Y_RIGHT = ['SCRIBERE DE', 'CLEMENTIA', 'NERO CAESAR', 'INSTITVI VT', 'QVODAM MODO', 'SPECVLI VICE'];
// tur 2: tablet kucakta (toga üstünde) yatar; yukarıdan, açılı bakış: düzlem = öteleme · dikey basma · döndürme
const Y_PL = { ox: 470, oy: 520, sy: .58, rot: -9 };
const Y_M = new DOMMatrix().translate(Y_PL.ox, Y_PL.oy).scale(1, Y_PL.sy).rotate(Y_PL.rot);
const yPl = (x, y) => { const q = Y_M.transformPoint(new DOMPoint(x, y)); return [q.x, q.y]; };
const Y_LH = 40, Y_LS = .3, Y_DY = 66, Y_X0 = 30;
function dipX(s, h, p, ls = Y_LS) { const g = [...s].map(ch => DIP[ch] || DIP[' ']), n = g.length, q = p * n; let x = 0; for (let i = 0; i < n; i++) { const w = g[i][0] * h; if (q <= i) break; x += Math.min(1, q - i) * w + (q >= i + 1 ? ls * h : 0); } return x; }
// film: o.left (sol kanat satırları; [] boş), o.shine (0..1, sağ kanat mumunun parlaması: 'ayna')
function waxTablet(ctx, prog, o = {}) {
  const M0 = ctx.getTransform(), PM = M0.multiply(Y_M);
  ctx.save(); ctx.setTransform(PM);
  // gölge, iki kanat (dikdörtgen köşeli tahta çerçeve, içi koyu mum), menteşe ipleri
  ctx.fillStyle = 'rgba(40,24,14,.35)'; ctx.fillRect(14, 24, 1040, 460);
  for (const [x0, lines, pr] of [[0, o.left || Y_LEFT, null], [520, Y_RIGHT, prog]]) {
    // kalın tahta kenar (yan yüz) + çerçeve; içi koyu bal rengi mum
    ctx.fillStyle = '#5A3E26'; ctx.fillRect(x0, 450, 500, 34);
    ctx.fillStyle = '#B08656'; ctx.fillRect(x0, 0, 500, 450);
    ctx.strokeStyle = '#5A3E26'; ctx.lineWidth = 3; ctx.strokeRect(x0, 0, 500, 450);
    ctx.fillStyle = '#8E5E1E'; ctx.fillRect(x0 + 26, 26, 448, 398);
    { const gg = ctx.createLinearGradient(x0, 0, x0 + 500, 450); gg.addColorStop(0, 'rgba(255,214,140,.16)'); gg.addColorStop(.55, 'rgba(255,214,140,0)'); gg.addColorStop(1, 'rgba(60,30,0,.18)'); ctx.fillStyle = gg; ctx.fillRect(x0 + 26, 26, 448, 398); } // mumun donuk parıltısı
    ctx.strokeStyle = 'rgba(60,30,0,.5)'; ctx.lineWidth = 3; ctx.strokeRect(x0 + 26, 26, 448, 398);
    const r = rng(x0 + 3); ctx.strokeStyle = 'rgba(70,40,8,.22)'; ctx.lineWidth = 2;
    for (let i = 0; i < 30; i++) { const y = 30 + r() * 390; ctx.beginPath(); ctx.moveTo(x0 + 28, y); ctx.lineTo(x0 + 470, y + (r() - .5) * 6); ctx.stroke(); } // eski silinmiş yazının izi (mum yeniden düzlenmiş)
    lines.forEach((s, i) => { const p = pr ? pr[i] : 1; if (p > 0) { dipinto(ctx, latin(s), x0 + Y_X0 + 1.2, 40 + i * Y_DY + Y_LH / 2 + 1.6, Y_LH, { col: '#4A2C08', align: 'left', p, w: .075, ls: Y_LS, seed: 3 + i + x0 }); dipinto(ctx, latin(s), x0 + Y_X0, 40 + i * Y_DY + Y_LH / 2, Y_LH, { col: '#EDCB82', align: 'left', p, w: .045, ls: Y_LS, seed: 3 + i + x0 }); } }); // kazınmış oluk: koyu gölge + açık kenar (tebeşir okunmasın)
  }
  if (o.shine > 0) { // mumun yüzeyi ayna gibi parlar: sağ kanadın içinde soldan sağa geçen yumuşak sıcak bant (disk ya da hale değil)
    const sx = lerp(420, 1100, o.shine), g = ctx.createLinearGradient(sx - 260, 0, sx + 260, 0);
    g.addColorStop(0, 'rgba(255,236,190,0)'); g.addColorStop(.5, `rgba(255,236,190,${(.42 * Math.sin(PI * clamp(o.shine))).toFixed(3)})`); g.addColorStop(1, 'rgba(255,236,190,0)');
    ctx.save(); ctx.beginPath(); ctx.rect(546, 26, 448, 398); ctx.clip(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = g; ctx.fillRect(546, 26, 448, 398); ctx.restore();
  }
  ctx.fillStyle = '#5A3E26'; for (const y of [110, 340]) { ctx.beginPath(); ctx.ellipse(510, y, 16, 10, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#3A2614'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(494, y); ctx.lineTo(526, y); ctx.stroke(); } // menteşe ipleri
  ctx.restore();
}
// kol (omuz kadraj dışında, sağ üstte): koyu siluet ten + tunika kolluğu; el yumruk, kalemi tutar
function frArm(ctx, sh, wr, s, o = {}) {
  const r = ik2(sh, wr, BL.up * s, BL.fo * s, 1), el = r.j, lw = .3;
  const at = (a, b, fn) => { ctx.save(); ctx.translate(a[0], a[1]); ctx.rotate(Math.atan2(b[1] - a[1], b[0] - a[0]) - PI / 2); ctx.scale(s, s); fn(); ctx.restore(); };
  const limb = (prof, L, col) => () => { ctx.beginPath(); spline(ctx, limbPts(prof, L)); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = STY_FR.line; ctx.stroke(); };
  at(sh, el, limb(PROF.up, BL.up, STY_FR.fill));
  ctx.save(); ctx.translate(el[0], el[1]); ctx.scale(s, s); ctx.beginPath(); ctx.arc(0, 0, 2.45, 0, TAU); ctx.fillStyle = STY_FR.fill; ctx.fill(); ctx.restore();
  at(el, r.e, limb(PROF.fo, BL.fo, STY_FR.fill));
  // iç çizgiler (sıva rengi fırça): dirsek kıvrımı, bilek
  at(el, r.e, () => { ctx.strokeStyle = STY_FR.cut; ctx.lineCap = 'round'; ctx.lineWidth = .22; ctx.beginPath(); ctx.moveTo(-1.6, .6); ctx.quadraticCurveTo(0, 1.6, 1.4, .6); ctx.moveTo(-1.6, BL.fo - 1.2); ctx.quadraticCurveTo(0, BL.fo - .6, 1.5, BL.fo - 1.2); ctx.stroke(); });
  // tunika kolluğu (omuzdan üst kolun yarısına)
  at(sh, el, () => { const SL = BL.up * .6, pr = PROF.up.filter(q => q[0] <= .6).concat([[.6, 3.3, 3.2]]), k = 1.14;
    const sp = pr.map(([u, a]) => [a * k, u * BL.up]).concat(pr.slice().reverse().map(([u, , b]) => [-b * k, u * BL.up]));
    ctx.beginPath(); poly(ctx, sp); ctx.fillStyle = '#4E3426'; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = STY_FR.line; ctx.stroke();
    ctx.strokeStyle = STY_FR.cut; ctx.lineWidth = .22; ctx.beginPath(); ctx.moveTo(1.4, 1.6); ctx.quadraticCurveTo(2.0, SL * .5, 1.0, SL - .8); ctx.moveTo(-1.2, 2.0); ctx.quadraticCurveTo(-.4, SL * .55, -1.6, SL - .6); ctx.stroke(); });
  // yumruk + başparmak; kalem yumruktan uca
  ctx.save(); ctx.translate(r.e[0], r.e[1]); ctx.rotate(Math.atan2(r.e[1] - el[1], r.e[0] - el[0]) - PI / 2 + (o.wr || 0)); ctx.scale(s, s);
  ctx.beginPath(); spline(ctx, HAND.fist); ctx.fillStyle = STY_FR.fill; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = STY_FR.line; ctx.stroke();
  ctx.strokeStyle = STY_FR.cut; ctx.lineWidth = .2; ctx.beginPath(); ctx.moveTo(1.6, 2.4); ctx.lineTo(-.4, 2.6); ctx.moveTo(1.8, 3.6); ctx.lineTo(-.2, 3.8); ctx.stroke();
  ctx.restore();
  return r.e;
}
// yakın plan ön kolu: bilekten geriye (sağ alta) tek parça uzanır, dirsek kadraj dışında; üstünde togadan sarkan kumaş (manken/eklem okunmasın)
function frForearm(ctx, wr, a, s) {
  ctx.save(); ctx.translate(wr[0], wr[1]); ctx.rotate(a - PI / 2); ctx.scale(s, s); // yerel +y: bilekten dirseğe (sağ alt)
  const L = 46, pts = [[-1.7, 0], [-2.0, 6], [-2.7, 14], [-3.0, L], [3.2, L], [3.0, 16], [2.2, 6], [1.8, 0]];
  ctx.beginPath(); spline(ctx, pts, true, .7); ctx.fillStyle = STY_FR.fill; ctx.fill(); ctx.lineWidth = .3; ctx.strokeStyle = '#120C09'; ctx.stroke();
  ctx.strokeStyle = STY_FR.cut; ctx.lineCap = 'round'; ctx.lineWidth = .2;
  ctx.beginPath(); ctx.moveTo(-1.2, 2.2); ctx.quadraticCurveTo(0, 2.9, 1.2, 2.2); ctx.stroke(); // bilek kıvrımı
  ctx.beginPath(); ctx.moveTo(-.4, 7); ctx.quadraticCurveTo(.6, 11, .2, 15); ctx.stroke();      // kas çizgisi
  // toga kıvrımı: kolun üstüne sarkan kumaş, kenarı dalgalı
  const cl = [[-3.6, 15], [-1.0, 13.6], [1.8, 14.4], [4.2, 13.2], [6.4, 18], [7.4, L], [-4.6, L], [-4.0, 24]];
  ctx.beginPath(); spline(ctx, cl, true, .7); ctx.fillStyle = '#4E3426'; ctx.fill(); ctx.lineWidth = .3; ctx.strokeStyle = '#120C09'; ctx.stroke();
  ctx.strokeStyle = STY_FR.cut; ctx.lineWidth = .2;
  for (const [x0, x1] of [[-1.6, -2.4], [1.4, .8], [4.0, 4.6]]) { ctx.beginPath(); ctx.moveTo(x0, 15.6); ctx.quadraticCurveTo((x0 + x1) / 2 + .8, 26, x1, L - 1); ctx.stroke(); }
  ctx.restore();
}
// yazan el (yakın): kalemi başparmak ve işaret parmağı arasında tutar; kalem ucu yukarı-sola (satıra), el satırın altında kalır.
// Yerel çerçeve: +x kalem yönü (uca), -y başparmak tarafı (ekranda üst). Ön kol bilekten geriye (sağ alta) tek parça.
function writingHand(ctx, tip, a, k) {
  const TIP = [130, -9]; // tur 2: kalemin parmaktan taşan ucu kısa (gösterme çubuğu okunmasın)
  ctx.save(); ctx.translate(tip[0], tip[1]); ctx.rotate(a); ctx.scale(k, k);
  const flipY = Math.cos(a) < 0 ? -1 : 1; ctx.scale(1, flipY); ctx.translate(-TIP[0], -TIP[1]);
  const fill = STY_FR.fill, ol = '#120C09', ln = STY_FR.cut;
  const shape = (pts, f = fill) => { ctx.beginPath(); spline(ctx, pts, true, .8); ctx.fillStyle = f; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = ol; ctx.stroke(); };
  // ön kol (bilekten -x yönüne, kadraj dışına) ve üstüne sarkan toga kıvrımı
  shape([[6, -20], [-60, -26], [-420, -40], [-420, 46], [-60, 26], [6, 20]]);
  shape([[-150, -36], [-110, -44], [-70, -30], [-60, 6], [-90, 40], [-420, 60], [-420, -52], [-250, -50]], '#4E3426');
  ctx.strokeStyle = ln; ctx.lineWidth = 2; ctx.lineCap = 'round';
  for (const y0 of [-30, -8, 18]) { ctx.beginPath(); ctx.moveTo(-80, y0 * .7); ctx.quadraticCurveTo(-200, y0 + 6, -420, y0 * 1.3); ctx.stroke(); }
  // kalem (önce: parmaklar üstüne biner); arka ucu düz (silme ucu)
  ctx.strokeStyle = '#3E3A36'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-30, -44); ctx.lineTo(TIP[0], TIP[1]); ctx.stroke();
  ctx.save(); ctx.translate(-30, -44); ctx.rotate(Math.atan2(TIP[1] + 44, TIP[0] + 30)); ctx.fillStyle = '#3E3A36'; ctx.fillRect(-20, -8, 20, 16); ctx.restore();
  // kıvrık parmaklar (alt), avuç, işaret parmağı kalem boyunca, başparmak üstte
  for (const [x, y, r] of [[66, 14, 11], [54, 24, 11], [38, 28, 10]]) { ctx.beginPath(); ctx.ellipse(x, y, r * 1.25, r, .3, 0, TAU); ctx.fillStyle = fill; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = ol; ctx.stroke(); }
  shape([[0, -22], [30, -28], [58, -22], [70, -8], [66, 8], [44, 20], [12, 22], [-4, 8]]);
  // işaret parmağı kalemin üstüne kıvrılır (uzanıp göstermez: 'çubukla gösteren öğretmen' okunmasın); başparmak kalemin altında, kısa
  shape([[54, -24], [84, -26], [104, -20], [112, -12], [106, -6], [90, -10], [60, -8]]);
  shape([[34, -12], [64, -4], [92, -2], [100, 4], [90, 8], [62, 6], [36, 2]]);
  ctx.strokeStyle = ln; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(86, -24); ctx.quadraticCurveTo(90, -18, 88, -11); ctx.stroke();       // işaret parmağı eklemi
  ctx.beginPath(); ctx.moveTo(4, -10); ctx.quadraticCurveTo(10, 0, 4, 12); ctx.stroke();          // bilek
  ctx.beginPath(); ctx.moveTo(70, -2); ctx.quadraticCurveTo(74, 2, 72, 6); ctx.stroke();     // başparmak eklemi
  ctx.restore();
}
// satır zamanları: C01–C02 (P019, P020; kapı Y). Her satır [başla, bitir] (film zamanı)
function yTimesC() {
  return [[Wd('C01', 'yazıyor'), Wd('C01', 'Merhamet') - .05], [Wd('C01', 'Merhamet'), Se('C01') + .1], [Wd('C02', 'Neron'), Wd('C02', 'Sezar', 0, true)],
    [Wd('C02', 'Sezar', 0, true) + .05, Wd('C02', 'sana', 0, true)], [Wd('C02', 'sana', 0, true) + .02, Wd('C02', 'ayna')], [Wd('C02', 'ayna'), Se('C02') + .15]];
}
// kalem ucunun sağ kanatta satır li, oran p'deki yeri (tablet düzlemi koordinatı)
function yTipOn(li, p) { const L = latin(Y_RIGHT[li]), x = 520 + Y_X0 + dipX(L, Y_LH, p), n = [...L].length; return [x, 40 + li * Y_DY + Y_LH * .5 + Math.sin(p * n * PI * 2) * Y_LH * .25]; }
// T: satır zamanları (Y_RIGHT'tan kısa olabilir: kalan satırlar boş), t0: kalemin yaklaşmaya başladığı an
function yWrite(t, T, t0) {
  const prog = Y_RIGHT.map((_, i) => T[i] ? clamp((t - T[i][0]) / (T[i][1] - T[i][0])) : 0);
  let li = 0; for (let i = 0; i < T.length; i++) if (t >= T[i][0]) li = i;
  const p = prog[li];
  let tip = yTipOn(li, p), lift = 0;
  // satır arası: kalem kalkar, bir sonraki satırın başına gider
  if (p >= 1 && li < T.length - 1) { const nx = yTipOn(li + 1, 0), u = ramp(t, T[li][1], T[li + 1][0], E.io2); tip = lerp2(tip, nx, u); lift = Math.sin(u * PI) * (T[li + 1][0] - T[li][1] > 1.5 ? 1 : .6); }
  if (t < T[0][0]) { const u = ramp(t, t0, T[0][0], E.io2); tip = lerp2([760, 120], yTipOn(0, 0), u); lift = 1 - u; }
  if (li === T.length - 1 && p >= 1) { const u = ramp(t, T[li][1], T[li][1] + .8, E.io2); lift = u * .7; }
  return { prog, tip, lift };
}
// tablet(ctx, t, u, o): kucakta mumlu diptik + yazan el (kapı Y). Göz Seneca'nın kendi kalemi; okunur yazı yalnız onun elinden.
// o.times: satır zamanları (varsayılan yTimesC), o.t0: kalemin yaklaşma başı (varsayılan ilk satırdan 1 sn önce)
// o.cam: 'yazi' (kapı: kalemi izler; C02 'İlk cümlesi'nde ilk satıra kayar) | 'ilk' (ilk satır) | 'kanat' (sağ kanadın ortası); o.z: [z0, z1]
// o.reach (0..1): yazmadan uzanan el (boş tablet; P005). o.slide (0..1): tablet kadrajdan çekilir. o.shade (0..1): satırın üstüne gölge düşer.
// o.left: sol kanat satırları ([] boş). o.shine (0..1): mum ayna gibi parlar. o.hand === false: el yok
function tablet(ctx, t, u, o = {}) {
  const T = o.times || yTimesC();
  let { prog, tip, lift } = yWrite(t, T, o.t0 ?? T[0][0] - 1);
  if (o.reach != null) { prog = Y_RIGHT.map(() => 0); tip = lerp2([1150, 640], yTipOn(1, .15), E.io2(clamp(o.reach))); lift = 1; }
  baseT(ctx);
  const z = o.z || [1.95, 2.05], first = yPl(520 + 170, 70), mid = yPl(520 + 230, 220);
  let fx, fy, zz = lerp(z[0], z[1], E.sine(u));
  if (o.cam === 'ilk') { fx = lerp(first[0] - 10, first[0] + 30, E.sine(u)); fy = first[1] + 60; }
  else if (o.cam === 'kanat') { fx = lerp(mid[0] - 30, mid[0] + 10, E.sine(u)); fy = mid[1] + 40; }
  else { // kapı Y: kamera kalemi yavaşça izler; 'İlk cümlesi'nde ilk satıra kayar
    const tI = Wd('C02', 'İlk'), tN = Wd('C02', 'Neron');
    const toFirst = ramp(t, tI - .2, tI + 1.2, E.io2) * (1 - ramp(t, tN - 1.0, tN - .1, E.io2));
    fx = lerp(lerp(mid[0] - 20, mid[0] + 30, E.sine(u)), first[0], toFirst); fy = lerp(lerp(mid[1] + 40, mid[1] + 60, E.sine(u)), first[1] + 60, toFirst); zz += .25 * toFirst;
  }
  camAt(ctx, fx, fy, zz);
  // kucak: beyaz yün toga, kalın kıvrımlar (duvar ya da masa yok: karatahta okunmasın)
  brushRect(ctx, -400, -400, 2800, 2000, '#D8CBAE', 511, { dens: .5 });
  { const r = rng(9); for (let i = 0; i < 18; i++) { const x = -500 + i * 170 + r() * 80, w = 50 + r() * 70; ctx.fillStyle = 'rgba(120,96,64,.22)'; ctx.beginPath(); ctx.moveTo(x - 700, -300); ctx.bezierCurveTo(x - 300, 100 + i * 9, x + 100, 700, x + 700, 1100 + (i % 3) * 90); ctx.lineTo(x + 700 + w, 1100 + (i % 3) * 90); ctx.bezierCurveTo(x + 100 + w, 700, x - 300 + w, 100 + i * 9, x - 700 + w * .6, -300); ctx.fill();
    ctx.strokeStyle = 'rgba(90,66,40,.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - 700, -300); ctx.bezierCurveTo(x - 300, 100 + i * 9, x + 100, 700, x + 700, 1100 + (i % 3) * 90); ctx.stroke(); } } // dizlerin üstünden çapraz kıvrımlar (perde/duvar çizgisi okunmasın)
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 900, 500, 800, 'rgba(255,220,160,.5)'); ctx.restore();
  ctx.save(); if (o.slide > 0) { const k = E.in2(clamp(o.slide)); ctx.translate(-1300 * k, -180 * k); } waxTablet(ctx, prog, { left: o.left, shine: o.shine || 0 }); ctx.restore();
  // kalem ucu (dünya) ve el: ön kol sağ alttan girer (dirsek kadraj dışında; kol tek parça okunur)
  if (o.hand !== false) { const tw = yPl(tip[0], tip[1]), tipW = [tw[0], tw[1] - 16 * lift]; writingHand(ctx, tipW, Math.atan2(-.5, -.86) + .05 * Math.sin(t * 1.3), 1.7); }
  if (o.shade > 0) { // satırın üstüne sağdan bir gölge düşer (yumuşak kenarlı; leke ya da kan okunmasın: koyu kahve, düşük saydamlık)
    const k = E.io2(clamp(o.shade)), c0 = yPl(720, 60), sx = lerp(c0[0] + 700, c0[0], k), sy = c0[1] + 60, R = 620;
    const g = ctx.createRadialGradient(sx, sy, 60, sx, sy, R); g.addColorStop(0, `rgba(34,18,10,${(.5 * k).toFixed(3)})`); g.addColorStop(1, 'rgba(34,18,10,0)');
    ctx.fillStyle = g; ctx.fillRect(sx - R, sy - R, 2 * R, 2 * R);
  }
}

// =================== dışa açılan tek nesne ===================
return {
  // palet, figür stilleri, kişiler
  FR, STY_FR, STY_FR_PALE, LK_SEN, LK_NER_C, LK_NER_A, LK_PAU, LK_DO1, LK_DO2, LK_CEN, HAIR_SEN,
  // doku (main.js READY'den önce çağırır: TEX.plaster, TEX.vigL; film.js post kullanır)
  buildPlaster,
  // fresk boyama
  brushRect, brushLine, frameLines, vista, vineFrieze, frescoWall, mosaicFloor, plasterWipe,
  // kişi yardımcıları
  lapDrape, drape, castShadow, laurel, recliner, legCover,
  // eşyalar
  lampStand, cathedra, couch, roundTable, door, torch, umbrellaPine, cypressF, dabs, villa,
  // yazı (Latin büyük harf; mumda kazınmış)
  latin, dipX, waxTablet, writingHand, frArm, frForearm, yPl, yTipOn, yWrite, yTimesC, Y_LEFT, Y_RIGHT,
  // kapı sahneleri (film girişleri; u = plan ilerlemesi 0..1)
  kPose, classroom, villaEvening, villaFromClass, villaSoldiers, landscape, dinner, dinnerA02, dinnerOrder, tablet,
  // sabitler
  K_FL, K_DADO, D_FL, D_DADO, LP, VILLA, ROAD, roadY, WIPE_D,
};
})();
