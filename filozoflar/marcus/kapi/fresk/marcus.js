// Marcus Aurelius üslup kapısı (K3): Seneca kapısının fresk düzeneği (Pompei paleti, seri figür motoru, sıva dokusu) Tuna cephesine taşındı.
// Ortak kısım (palet, sıva, fırça ilkelleri, duvar, gölge, sıva maskesi) Seneca'nın sen.js'inden aynen alındı; sahneler yeni (aşağıda).
// Planlar zaman çizelgesine bağlı (zaman.js: S/Se/Wd). Belirlenimci: rastgelelik yalnız rng(tohum), hash, noise.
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


// =====================================================================================================================
// MARCUS AURELIUS (K3). Seneca'nın fresk paleti ve seri figür motoru; Tuna cephesi. Görüntü kuralı:
//  - yazı yalnız defterde görünür (papirüs rulo), hep aynı kandil ışığında; satırlar Yunan büyük harfleri, küçük; Türkçesi seste;
//  - mektuplar hiçbir planda açılmaz (bağlı tomarlar, mühürlü demet);
//  - çadırda zemin AÇIK (krem-okra çadır bezi), gölgeler sıcak kahve (lacivert değil); kandil tek sıcak odak, başın arkasında değil.
// =====================================================================================================================
const TN = { c: '#E4D0A4', cL: '#EEDFBC', cD: '#CDB283', seam: '#A9875A', hem: '#B98E52', shade: 'rgba(110,70,35,.16)', earth: '#CDB58A', earthD: '#B39A6E' };
const LAMP = { core: '#FFF1C4', flame: '#F6C66E', glow: 'rgba(255,196,110,', acc: '#F4B54E' };  // vurgu A: kandil ışığı
const FIRE = { o: '#EE7A26', y: '#F8B24A', core: '#FFE09A', coal: '#3A2418', acc: '#F08A2E' };   // vurgu B: alev turuncusu
// Marcus: dolgun kıvırcık sakal, kıvırcık saç (bukle tümsekleri), koyu siluet; göz küçük ve sıcak (okra kazıma), ağız düz.
// Giysi: tunika + paludamentum (koyu kırmızı-kahve pelerin; parlak kırmızı değil: kan okunmasın)
const LK_MAR = { beard: 'full', efeb: true, hairPts: HAIR_EF, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .7, eyeLine: '#B8833F', curlJit: .55, // tur 2: göz tek okra çizgi; bukleler düzensiz
 
  garment: 'robe', himation: true, robeCol: '#3A2A22', himCol: '#4E2A22', noHemBand: true };

// ---- kandil (pişmiş toprak, emzikli); alev sola-yukarı kıpırdar; br: parlaklık 0..1, gust: rüzgâr eğmesi ----
function oilLamp(ctx, x, y, s, t, o = {}) {
  const br = o.br ?? 1, gust = o.gust || 0;
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // gövde: yassı, yuvarlak; emzik sağda; kulp solda (halka değil, kısa dil)
  ctx.fillStyle = '#7E4E30'; ctx.beginPath(); ctx.ellipse(0, 0, 34, 13, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#9A6440'; ctx.beginPath(); ctx.ellipse(0, -4, 30, 9, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#5A341E'; ctx.beginPath(); ctx.ellipse(-2, -5, 7, 3, 0, 0, TAU); ctx.fill();            // doldurma deliği
  ctx.fillStyle = '#8A5634'; ctx.beginPath(); ctx.moveTo(24, -8); ctx.quadraticCurveTo(44, -10, 52, -6); ctx.quadraticCurveTo(54, 2, 46, 3); ctx.quadraticCurveTo(34, 4, 24, 6); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-30, -6); ctx.quadraticCurveTo(-46, -12, -44, -2); ctx.quadraticCurveTo(-40, 4, -30, 2); ctx.fill();
  ctx.restore();
  const fx = x + 50 * s, fy = y - 8 * s, fh = (22 + Math.sin(t * 11) * 3 + Math.sin(t * 6.7) * 2.4) * s * lerp(.45, 1, br), lean = (Math.sin(t * 2.3) * .08 - gust * .5);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  glow(ctx, fx, fy - fh * .5, (o.R || 260) * s * lerp(.5, 1, br), LAMP.glow + (.30 * br).toFixed(3) + ')');
  glow(ctx, fx, fy - fh * .5, 60 * s, LAMP.glow + (.35 * br).toFixed(3) + ')');
  ctx.restore();
  const tip = [fx + Math.sin(lean) * fh, fy - Math.cos(lean) * fh];
  ctx.fillStyle = LAMP.flame; ctx.beginPath(); ctx.moveTo(fx - 4 * s, fy); ctx.quadraticCurveTo(fx - 6 * s, fy - fh * .55, tip[0], tip[1]); ctx.quadraticCurveTo(fx + 6 * s, fy - fh * .5, fx + 4 * s, fy); ctx.fill();
  ctx.fillStyle = LAMP.core; ctx.beginPath(); ctx.ellipse(fx + Math.sin(lean) * fh * .25, fy - fh * .28, 2.6 * s, 5.4 * s, lean, 0, TAU); ctx.fill();
  return [fx, fy - fh * .5];
}
// ---- çadır içi (orta): arka duvar bezi dikişli, eğimli dam, açık kapı kanadı (dışarıda Tuna akşamı: lacivert-krem); direk yok (haç) ----
function tentInterior(ctx, t, o = {}) {
  const FL = o.FL ?? 900, EAVE = o.eave ?? 470, gust = o.gust || 0;
  // dam (üst): eğimli bez, dikişler yukarıda kaçış noktasına yakınsar; duvar dikişleriyle hizalı DEĞİL (artı oluşmasın)
  brushRect(ctx, -400, -400, 2800, EAVE + 410, TN.cD, 501, { dens: .5 });
  ctx.strokeStyle = TN.seam; ctx.lineWidth = 3; ctx.lineCap = 'round';
  for (let x = -330; x < 2400; x += 250) { ctx.beginPath(); ctx.moveTo(x, EAVE); ctx.lineTo(lerp(x, 960, .55), -400); ctx.stroke(); }
  // saçak: kalın bez kenarı (düz değil, hafif sarkık kavisler)
  ctx.fillStyle = TN.hem; ctx.beginPath(); ctx.moveTo(-400, EAVE - 10);
  for (let x = -400; x <= 2400; x += 125) ctx.quadraticCurveTo(x + 62, EAVE + 22, x + 125, EAVE - 6);
  ctx.lineTo(2400, EAVE - 30); ctx.lineTo(-400, EAVE - 30); ctx.fill();
  // duvar: açık bez, dikey dikişler (dam dikişlerinden kaydırılmış), alt kenarda okra bant
  brushRect(ctx, -400, EAVE + 6, 2800, FL - EAVE, TN.c, 502, { dens: .45, vert: true });
  ctx.strokeStyle = 'rgba(169,135,90,.75)'; ctx.lineWidth = 2.5;
  for (let x = -270; x < 2400; x += 250) { ctx.beginPath(); ctx.moveTo(x + noise1(x, 3) * 4, EAVE + 24); ctx.quadraticCurveTo(x + 6, (EAVE + FL) / 2, x + noise1(x, 4) * 4, FL - 40); ctx.stroke(); }
  // bezin hafif dalgası: sıcak kahve gölge kıvrımları (lacivert değil)
  for (let x = -260; x < 2400; x += 125) { ctx.fillStyle = TN.shade; ctx.beginPath(); ctx.ellipse(x + 60 + Math.sin(t * .7 + x) * 4 * (1 + gust * 3), (EAVE + FL) / 2, 26, (FL - EAVE) * .5, 0, 0, TAU); ctx.fill(); }
  brushRect(ctx, -400, FL - 46, 2800, 46, TN.hem, 503, { dens: .5 });
  brushLine(ctx, [-400, FL - 46], [2400, FL - 46], FR.redD, 3, 504);
  // kapı: sağda açık kanat, dışarısı Tuna akşamı (lacivert-krem; siyah değil): gök, karşı kıyı orman şeridi, ırmak parıltısı
  if (o.door) {
    const dx0 = o.door[0], dx1 = o.door[1], top = EAVE - 10;
    ctx.save(); ctx.beginPath(); ctx.moveTo(dx0, FL); ctx.lineTo(dx0 + 40, top); ctx.lineTo(dx1 - 40, top); ctx.lineTo(dx1, FL); ctx.closePath(); ctx.clip();
    const g = ctx.createLinearGradient(0, top, 0, FL); g.addColorStop(0, '#8C88A0'); g.addColorStop(.45, '#BDB0A4'); g.addColorStop(1, '#A89C86'); ctx.fillStyle = g; ctx.fillRect(dx0, top, dx1 - dx0, FL - top);
    ctx.fillStyle = '#58604F'; ctx.beginPath(); ctx.moveTo(dx0, top + 150); for (let x = dx0; x <= dx1; x += 18) ctx.lineTo(x, top + 140 - Math.abs(noise1(x * .05, 7)) * 26); ctx.lineTo(dx1, top + 175); ctx.lineTo(dx0, top + 175); ctx.fill();
    ctx.fillStyle = '#929EAA'; ctx.fillRect(dx0, top + 175, dx1 - dx0, 90);
    ctx.strokeStyle = 'rgba(240,236,220,.7)'; ctx.lineWidth = 3; for (let i = 0; i < 6; i++) { const yy = top + 188 + i * 13, xx = dx0 + ((i * 97 + t * 40) % (dx1 - dx0 + 120)) - 60; ctx.beginPath(); ctx.moveTo(xx, yy); ctx.lineTo(xx + 50 + i * 6, yy); ctx.stroke(); }
    ctx.fillStyle = '#BFAE86'; ctx.fillRect(dx0, top + 265, dx1 - dx0, FL - top - 265);
    ctx.restore();
    // kanatlar: iki yana toplanmış bez, rüzgârda dalgalanır
    for (const sg of [-1, 1]) {
      const ex = sg < 0 ? dx0 : dx1, w0 = 70 + 18 * Math.sin(t * 1.3 + sg) + gust * 60;
      ctx.fillStyle = TN.cD; ctx.beginPath(); ctx.moveTo(ex - sg * 10, top - 4);
      for (let k = 0; k <= 8; k++) { const u = k / 8, yy = lerp(top, FL, u), xx = ex + sg * (w0 * Math.sin(u * PI * .9) * .9 + 6 * Math.sin(t * 2.1 + u * 5) * (1 + gust * 2)) * (sg < 0 ? -1 : 1) * -1; ctx.lineTo(xx, yy); }
      ctx.lineTo(ex - sg * 60, FL); ctx.lineTo(ex - sg * 60, top - 4); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = TN.seam; ctx.lineWidth = 2.5; ctx.beginPath(); for (let k = 0; k <= 8; k++) { const u = k / 8; const xx = ex + sg * (w0 * Math.sin(u * PI * .9) * .9 + 6 * Math.sin(t * 2.1 + u * 5) * (1 + gust * 2)) * -1 * (sg < 0 ? -1 : 1); k ? ctx.lineTo(xx, lerp(top, FL, u)) : ctx.moveTo(xx, top); } ctx.stroke();
    }
  }
  // zemin: sıkışmış toprak (açık okra), üstünde örgü hasır (yeşil-okra, düz; kırmızı değil)
  brushRect(ctx, -400, FL, 2800, 700, TN.earth, 505, { dens: .4 });
  { const r = rng(505); ctx.fillStyle = 'rgba(120,90,55,.16)'; for (let i = 0; i < 700; i++) ctx.fillRect(-300 + r() * 2600, FL + 6 + r() * 400, 4 + r() * 6, 3); }
  if (o.mat) { const [mx0, mx1] = o.mat; ctx.fillStyle = '#B9A26C'; ctx.beginPath(); ctx.moveTo(mx0, FL + 18); ctx.lineTo(mx1, FL + 18); ctx.lineTo(mx1 + 60, FL + 120); ctx.lineTo(mx0 - 60, FL + 120); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(120,96,50,.55)'; ctx.lineWidth = 2; for (let i = 1; i < 9; i++) { const yy = FL + 18 + i * 11.5; ctx.beginPath(); ctx.moveTo(lerp(mx0, mx0 - 60, i / 9), yy); ctx.lineTo(lerp(mx1, mx1 + 60, i / 9), yy); ctx.stroke(); }
    brushLine(ctx, [mx0 - 60, FL + 120], [mx1 + 60, FL + 120], FR.greenD, 4, 506); }
}
// kamp taburesi (yandan): düz oturak, iki kalın ayak, ayakların arasında tek alçak bağ; çapraz (X) ayak YOK
function stool(ctx, x, y, w, h) {
  ctx.fillStyle = '#4A3426'; ctx.fillRect(x - w / 2, y - h, w, 16);
  for (const lx of [x - w / 2 + 10, x + w / 2 - 26]) ctx.fillRect(lx, y - h + 14, 16, h - 14);
  ctx.fillRect(x - w / 2 + 18, y - 34, w - 36, 9);
  ctx.fillStyle = '#7F8C63'; ctx.fillRect(x - w / 2 - 6, y - h - 10, w + 12, 12); // yün minder (yeşil toprak)
}
// küçük yazı masası (yandan): kalın tabla, iki ayak; tablanın üstü hafif görünür
function deskSide(ctx, x0, x1, y, h) {
  ctx.fillStyle = '#5A4030'; ctx.fillRect(x0, y, x1 - x0, 20);
  ctx.fillStyle = '#8A6A4A'; ctx.beginPath(); ctx.moveTo(x0 - 4, y); ctx.lineTo(x1 + 4, y); ctx.lineTo(x1 - 16, y - 26); ctx.lineTo(x0 + 16, y - 26); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#4A3426'; for (const lx of [x0 + 14, x1 - 34]) { ctx.beginPath(); ctx.moveTo(lx, y + 18); ctx.lineTo(lx + 20, y + 18); ctx.lineTo(lx + 16, y + h); ctx.lineTo(lx + 4, y + h); ctx.closePath(); ctx.fill(); }
}
// masadaki papirüs (orta planda): sol ucu sarılı, açık kısım sağa; üstünde küçük satır izleri (okunmaz)
// masadaki papirüs (orta planda; tur 2): iki sarılı uç (derinliğe yatık silindir, önde açık uç yüzü) ve aradaki açık yaprak; üstünde küçük satır izleri
function scrollOnDesk(ctx, x0, x1, y, lines) {
  const dep = 24, sk = 14; // tabla derinliği ve perspektif kayması
  ctx.fillStyle = '#EBDCB0'; ctx.beginPath(); ctx.moveTo(x0, y - 2); ctx.lineTo(x1, y - 2); ctx.lineTo(x1 - sk, y - dep); ctx.lineTo(x0 - sk, y - dep); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = 'rgba(42,26,16,.6)'; ctx.lineWidth = 1.5;
  for (let i = 0; i < 4; i++) { const yy = y - 6 - i * 4.6, L = (x1 - x0 - 34) * (i === 0 ? lines : 1); if (L > 2) { ctx.beginPath(); ctx.moveTo(x0 + 14 - i * 3, yy); ctx.lineTo(x0 + 14 - i * 3 + L, yy); ctx.stroke(); } }
  for (const rx of [x0 - 4, x1 + 4]) {
    ctx.fillStyle = '#CDB27A'; ctx.beginPath(); ctx.moveTo(rx - 11, y - 4); ctx.lineTo(rx - 11 - sk, y - dep - 2); ctx.quadraticCurveTo(rx - sk, y - dep - 24, rx + 11 - sk, y - dep - 2); ctx.lineTo(rx + 11, y - 4); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#E2CC94'; ctx.beginPath(); ctx.ellipse(rx, y - 12, 11.5, 11, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(120,90,50,.45)'; ctx.beginPath(); ctx.ellipse(rx + 3, y - 10, 6, 8, .4, 0, TAU); ctx.fill(); // uç yüzünde tek yumuşak gölge (halka ya da merkez nokta yok: hedef okunmasın)
  }
}
// =================== Ç: çadır içi (orta). Marcus küçük masada yazar; kandil tek sıcak odak ===================
const C_FL = 900;
// figür: tabureye oturur, sağa (masaya, kandile) dönük. w: yazma (0 kalem yukarıda, 1 kalem kâğıtta), up: başını kaldırır
function marcusDesk(ctx, t, o) {
  const x = 700, sS = 7.2, w = o.write || 0, up = o.up || 0;
  stool(ctx, x + 10, C_FL, 170, 176);
  const fM = { x, y: C_FL - 196, s: sS, dir: 1, sty: STY_FR, lk: LK_MAR, seed: 17, idle: .55, extra: drape(LK_MAR.himCol),
    p: { torso: lerp(.3, .08, up), neck: lerp(.22, -.02, up), head: lerp(.26, -.06, up) + (o.nod || 0), handN: 'fist', handF: 'fist', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [x + 170, C_FL - 3, 0], fF: [x + 130, C_FL - 3, 0] } };
  // masa: diz önünde; tabla dirsek hizasında
  const D0 = x + 120, D1 = x + 500, DY = C_FL - 236;
  // el hedefleri: yazan el (yakın taraf) papirüsün üstünde küçük yazı hareketiyle; öteki el papirüsün ucunu tutar (masada, öne uzanmaz)
  const wob = w * (Math.sin(t * 9.0) * 4 + Math.sin(t * 3.1) * 6), pen = [lerp(x + 150, x + 205 + wob, w) - 40 * up, lerp(DY - 60, DY - 22 + Math.abs(Math.sin(t * 9)) * 3 * w, w) + 6 * up];
  // tur 1: iki kol masaya paralel uzanıyordu (uzanan kol / selam): masa yaklaştı, öteki el kucakta/masanın kenarında, dirsekler bükük
  // tur 2: öteki el masada, rulonun sol sarılı ucunu tutar (kucakta açık avuç yok)
  fM.ik.hN = pen; fM.ik.hF = [x + 140 - 10 * up, DY - 20];
  deskSide(ctx, D0, D1, DY, 236);
  scrollOnDesk(ctx, x + 145, x + 345, DY - 2, clamp(o.lines ?? .5));
  figure(ctx, fM);
  // kamış kalem: yumruktan masaya doğru eğik
  const tipY = pen[1] + lerp(10, 26, w);
  ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(pen[0] - 20, pen[1] - 34); ctx.lineTo(pen[0] + 10, tipY); ctx.stroke();
  // mürekkep hokkası
  ctx.fillStyle = '#3A2A20'; ctx.beginPath(); ctx.ellipse(D1 - 92, DY - 16, 16, 7, 0, 0, TAU); ctx.fill(); ctx.fillRect(D1 - 108, DY - 30, 32, 16); ctx.beginPath(); ctx.ellipse(D1 - 92, DY - 30, 16, 6, 0, 0, TAU); ctx.fillStyle = '#5A4434'; ctx.fill();
  return { D1, DY };
}
function cadir(ctx, t, o) {
  tentInterior(ctx, t, { FL: C_FL, eave: 360, door: [1380, 1780], gust: o.gust || 0, mat: [520, 1300] });
  // kandilin ışığı çadır bezine düşer (sıcak, yumuşak); kandil masanın sağ ucunda, başın önünde-altında (başın arkasında DEĞİL)
  const lampX = 1150, lampY = C_FL - 236 - 30;
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lampX + 60, lampY - 40, 760, `rgba(255,214,150,${(.18 + .32 * (o.br ?? 1)).toFixed(3)})`); ctx.restore();
  marcusDesk(ctx, t, o);
  oilLamp(ctx, lampX, lampY, 1.25, t, { br: o.br ?? 1, gust: o.gust || 0, R: 200 });
}
function sceneC1(ctx, t) {
  const P = ZAMAN.planId('C1'), u = clamp((t - P.t0) / (P.t1 - P.t0));
  const tK = Wd('A01', 'Kandil'), tY = Wd('A01', 'yazıyor'), tKe = Wd('A01', 'kendine');
  baseView(ctx); camAt(ctx, lerp(1000, 1010, E.sine(u)), lerp(560, 600, E.sine(u)), lerp(1.0, 1.1, E.sine(u)));
  cadir(ctx, t, { br: lerp(.25, 1, ramp(t, tK - .1, tK + .9, E.io2)), write: ramp(t, tY - .2, tY + .5, E.io2), nod: .06 * ramp(t, tKe - .2, tKe + .6, E.io2), lines: .35 + .25 * ramp(t, tY, P.t1, E.lin) });
  return {};
}
function sceneC2(ctx, t) {
  const P = ZAMAN.planId('C2'), u = clamp((t - P.t0) / (P.t1 - P.t0));
  const tM = Wd('A03', 'Marcus'), tI = Wd('A03', 'ihanet');
  baseView(ctx); camAt(ctx, lerp(1080, 1040, E.sine(u)), lerp(540, 520, E.sine(u)), lerp(1.12, 1.18, E.sine(u)));
  const gust = ramp(t, tI - .2, tI + .5, E.io2) * (1 - .6 * ramp(t, tI + .8, tI + 2.2, E.io2));
  cadir(ctx, t, { br: 1, write: 1 - ramp(t, P.t0, P.t0 + .6, E.io2), up: ramp(t, tM - .3, tM + .8, E.io2), gust, lines: 1 });
  return {};
}

// =================== Y: defter (yakın). Papirüs rulo, kamış kalem; VI.30'un Yunancası satır satır ===================
// Kaynak: kaynak/metin/kendime_dusunceler_yunanca_leopold.txt satır 00405 (Leopold 1908, kamu malı): "Ὅρα μὴ ἀποκαισαρωθῇς, μὴ βαφῇς"
// Büyük harfe çevrildi, aksan ve iota subscriptum (ῇ → ΗΙ) büyük harf yazımına göre açıldı.
const MY_LINES = ['ΟΡΑ ΜΗ', 'ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ', 'ΜΗ ΒΑΦΗΙΣ'];
const MY_PL = { ox: 360, oy: 430, sy: .6, rot: -5 };
const MY_M = new DOMMatrix().translate(MY_PL.ox, MY_PL.oy).scale(1, MY_PL.sy).rotate(MY_PL.rot);
const myPl = (x, y) => { const q = MY_M.transformPoint(new DOMPoint(x, y)); return [q.x, q.y]; };
const MY_LH = 30, MY_LS = .26, MY_DY = 54, MY_X0 = 640, MY_Y0 = 70;
function myTimes() {
  // 'sen'den 'Sakın'ın sonuna: ΟΡΑ ΜΗ · 'Sakın' sonundan 'Sezarlaşma' sonuna: ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ ('Sezarlaşma'da kalem durur) · 'boyaya'dan 'boyanma' sonuna: ΜΗ ΒΑΦΗΙΣ
  return [[Wd('A02', 'sen'), Wd('A02', 'Sakın', 1, true)], [Wd('A02', 'Sakın', 1, true) + .05, Wd('A02', 'Sezarlaşma', 1, true)], [Wd('A02', 'boyaya'), Wd('A02', 'boyanma', 1, true)]];
}
function myWrite(t) {
  const T = myTimes(), prog = T.map(([a, b]) => clamp((t - a) / (b - a)));
  const tipOn = (li, p) => { const L = MY_LINES[li], n = [...L].length; return [MY_X0 + dipX(L, MY_LH, p, MY_LS), MY_Y0 + li * MY_DY + MY_LH * .5 + Math.sin(p * n * PI * 2) * MY_LH * .22]; };
  let li = 0; for (let i = 0; i < T.length; i++) if (t >= T[i][0]) li = i;
  const p = prog[li]; let tip = tipOn(li, p), lift = 0;
  if (p >= 1 && li < T.length - 1) { const nx = tipOn(li + 1, 0), gap = T[li + 1][0] - T[li][1];
    // 'Sezarlaşma'dan sonra kalem durur: satır bitince yarım saniye kıpırdamaz, sonra kalkıp yeni satıra gider
    const hold = li === 1 ? Math.min(.45, gap * .5) : 0, u = ramp(t, T[li][1] + hold, T[li + 1][0], E.io2);
    tip = lerp2(tip, nx, u); lift = Math.sin(u * PI) * .8 + (li === 1 ? .25 * ramp(t, T[li][1], T[li][1] + hold, E.io2) * (1 - u) : 0); }
  if (t < T[0][0]) { const u = ramp(t, ZAMAN.planId('Y').t0, T[0][0], E.io2); tip = lerp2([MY_X0 + 260, -40], tipOn(0, 0), u); lift = 1 - u; }
  if (li === T.length - 1 && p >= 1) lift = .8 * ramp(t, T[li][1], T[li][1] + .7, E.io2);
  return { prog, tip, lift };
}
function dipX(s, h, p, ls) { const g = [...s].map(ch => DIP[ch] || DIP[' ']), n = g.length, q = p * n; let x = 0; for (let i = 0; i < n; i++) { const w = g[i][0] * h; if (q <= i) break; x += Math.min(1, q - i) * w + (q >= i + 1 ? ls * h : 0); } return x; }
// eski sütunlar: küçük, soluk, okunmaz Yunan harfleri (önceki günlerin notları)
const GRK = 'ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ';
// Önceki sütunlar: Leopold 1908 (kamu malı), kendime_dusunceler_yunanca_leopold.txt satır 00399 (VI.27), 00401 (VI.28), 00403 (VI.29); büyük harfe çevrildi, aksan ve noktalama atıldı, ῳ/ῃ/ᾳ → ΩΙ/ΗΙ/ΑΙ
const MY_OLD = [["ΠΩΣ ΩΜΟΝ ΕΣΤΙ ΜΗ", "ΕΠΙΤΡΕΠΕΙΝ ΤΟΙΣ", "ΑΝΘΡΩΠΟΙΣ ΟΡΜΑΝ", "ΕΠΙ ΤΑ ΦΑΙΝΟΜΕΝΑ", "ΑΥΤΟΙΣ ΟΙΚΕΙΑ ΚΑΙ", "ΣΥΜΦΕΡΟΝΤΑ ΚΑΙΤΟΙ", "ΤΡΟΠΟΝ ΤΙΝΑ ΟΥ", "ΣΥΓΧΩΡΕΙΣ ΑΥΤΟΙΣ", "ΤΟΥΤΟ ΠΟΙΕΙΝ ΟΤΑΝ", "ΑΓΑΝΑΚΤΗΙΣ ΟΤΙ", "ΑΜΑΡΤΑΝΟΥΣΙ", "ΦΕΡΟΝΤΑΙ ΓΑΡ", "ΠΑΝΤΩΣ ΩΣ ΕΠΙ", "ΟΙΚΕΙΑ ΚΑΙ", "ΣΥΜΦΕΡΟΝΤΑ ΑΥΤΟΙΣ", "ΑΛΛ ΟΥΚ ΕΧΕΙ", "ΟΥΤΩΣ ΟΥΚΟΥΝ"], ["ΘΑΝΑΤΟΣ ΑΝΑΠΑΥΛΑ", "ΑΙΣΘΗΤΙΚΗΣ", "ΑΝΤΙΤΥΠΙΑΣ ΚΑΙ", "ΟΡΜΗΤΙΚΗΣ", "ΝΕΥΡΟΣΠΑΣΤΙΑΣ ΚΑΙ", "ΔΙΑΝΟΗΤΙΚΗΣ", "ΔΙΕΞΟΔΟΥ ΚΑΙ ΤΗΣ", "ΠΡΟΣ ΤΗΝ ΣΑΡΚΑ", "ΛΕΙΤΟΥΡΓΙΑΣ", "ΑΙΣΧΡΟΝ ΕΣΤΙΝ ΕΝ", "ΩΙ ΒΙΩΙ ΤΟ ΣΩΜΑ", "ΣΟΙ ΜΗ ΑΠΑΥΔΑΙ ΕΝ", "ΤΟΥΤΩΙ ΤΗΝ ΨΥΧΗΝ", "ΠΡΟΑΠΑΥΔΑΝ"]];
function oldColumn(ctx, x0, y0, rows, h, seed) {
  const r = rng(seed);
  for (let i = 0; i < rows; i++) { let s = ''; const n = 13 + Math.floor(r() * 6); for (let k = 0; k < n; k++) s += r() < .14 ? ' ' : GRK[Math.floor(r() * GRK.length)];
    dipinto(ctx, s, x0, y0 + i * h * 1.75, h, { col: 'rgba(70,46,24,.42)', align: 'left', w: .1, ls: .22, seed: seed + i }); }
}
function papyrus(ctx, prog) {
  const M0 = ctx.getTransform(); ctx.save(); ctx.setTransform(M0.multiply(MY_M));
  // masa tablası (koyu ceviz) papirüsün altında
  ctx.fillStyle = '#B48E62'; ctx.fillRect(-500, -300, 2400, 1100); // tur 2: açık ahşap (koyu kahve değil)
  { const r = rng(4); ctx.strokeStyle = 'rgba(120,84,46,.22)'; ctx.lineWidth = 3; for (let i = 0; i < 26; i++) { const y = -280 + i * 42 + r() * 10; ctx.beginPath(); ctx.moveTo(-500, y); ctx.bezierCurveTo(200, y + 18, 800, y - 14, 1900, y + 6); ctx.stroke(); } }
  // gölge, açık yaprak (lifli), iki uçta sarılı rulo
  ctx.fillStyle = 'rgba(90,60,30,.25)'; ctx.fillRect(-60, 24, 1260, 420);
  ctx.fillStyle = '#EFE0B4'; ctx.fillRect(0, 0, 1100, 400);
  { const r = rng(12); ctx.lineWidth = 2; for (let i = 0; i < 70; i++) { const y = r() * 400; ctx.strokeStyle = `rgba(150,120,70,${.10 + r() * .1})`; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1100, y + (r() - .5) * 4); ctx.stroke(); }
    ctx.lineWidth = 1.2; for (let i = 0; i < 40; i++) { const x = r() * 1100; ctx.strokeStyle = `rgba(150,120,70,${.025 + r() * .03})`; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + (r() - .5) * 4, 400); ctx.stroke(); }
    // kollesis (yaprak birleşimi): tek açık dikey şerit; yatay çizgiyle kesişen koyu çizgi yok
    ctx.fillStyle = 'rgba(255,248,220,.25)'; ctx.fillRect(560, 0, 14, 400); }
  for (const [x, sg] of [[0, -1], [1100, 1]]) { const g = ctx.createLinearGradient(x + sg * 0, 0, x + sg * 70, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(Math.min(x, x + sg * 70), -14, 70, 428); }
  // önceki sütunlar (soluk, okunmaz), sonra bu günün satırları (koyu mürekkep, kalemle)
  MY_OLD.forEach((col, ci) => col.forEach((s, i) => dipinto(ctx, s, 50 + ci * 285, 44 + i * 19.5, 11, { col: 'rgba(70,46,24,.45)', align: 'left', w: .1, ls: .22, seed: 31 + ci * 17 + i }))); // tur 2: gerçek Yunanca (VI.27–29), küçük ve soluk
  MY_LINES.forEach((s, i) => { const p = prog[i]; if (p > 0) dipinto(ctx, s, MY_X0, MY_Y0 + i * MY_DY + MY_LH / 2, MY_LH, { col: '#2A1A10', align: 'left', p, w: .075, ls: MY_LS, seed: 5 + i }); });
  ctx.restore();
}
// yazan el (yakın): Seneca kapısındaki elin kamış kalemli sürümü (silme ucu yok; uç incelir). Ön kol kadraj dışına, toga kıvrımıyla
function reedHand(ctx, tip, a, k) {
  const TIP = [130, -9];
  ctx.save(); ctx.translate(tip[0], tip[1]); ctx.rotate(a); ctx.scale(k, k);
  const flipY = Math.cos(a) < 0 ? -1 : 1; ctx.scale(1, flipY); ctx.translate(-TIP[0], -TIP[1]);
  const fill = STY_FR.fill, ol = '#120C09', ln = STY_FR.cut;
  const shape = (pts, f = fill) => { ctx.beginPath(); spline(ctx, pts, true, .8); ctx.fillStyle = f; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = ol; ctx.stroke(); };
  shape([[6, -20], [-60, -26], [-1200, -40], [-1200, 46], [-60, 26], [6, 20]]);
  shape([[-150, -36], [-110, -44], [-70, -30], [-60, 6], [-90, 40], [-1200, 60], [-1200, -52], [-250, -50]], '#4E3426');
  ctx.strokeStyle = ln; ctx.lineWidth = 2; ctx.lineCap = 'round';
  for (const y0 of [-30, -8, 18]) { ctx.beginPath(); ctx.moveTo(-80, y0 * .7); ctx.quadraticCurveTo(-200, y0 + 6, -1200, y0 * 1.3); ctx.stroke(); }
  // kamış kalem: açık kahve, boğumlu, uca doğru incelir
  ctx.strokeStyle = '#7A5A34'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(-34, -46); ctx.lineTo(TIP[0] - 14, TIP[1] - 1); ctx.stroke();
  ctx.strokeStyle = '#4A3420'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(TIP[0] - 16, TIP[1] - 1); ctx.lineTo(TIP[0], TIP[1]); ctx.stroke();
  ctx.strokeStyle = 'rgba(60,40,20,.8)'; ctx.lineWidth = 2; for (const u of [.25, .6]) { const p = lerp2([-34, -46], [TIP[0] - 14, TIP[1] - 1], u); ctx.beginPath(); ctx.moveTo(p[0] - 1, p[1] - 4); ctx.lineTo(p[0] + 1, p[1] + 4); ctx.stroke(); }
  for (const [x, y, r] of [[66, 14, 11], [54, 24, 11], [38, 28, 10]]) { ctx.beginPath(); ctx.ellipse(x, y, r * 1.25, r, .3, 0, TAU); ctx.fillStyle = fill; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = ol; ctx.stroke(); }
  shape([[0, -22], [30, -28], [58, -22], [70, -8], [66, 8], [44, 20], [12, 22], [-4, 8]]);
  shape([[54, -24], [84, -26], [104, -20], [112, -12], [106, -6], [90, -10], [60, -8]]);
  shape([[34, -12], [64, -4], [92, -2], [100, 4], [90, 8], [62, 6], [36, 2]]);
  ctx.strokeStyle = ln; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(86, -24); ctx.quadraticCurveTo(90, -18, 88, -11); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(4, -10); ctx.quadraticCurveTo(10, 0, 4, 12); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(70, -2); ctx.quadraticCurveTo(74, 2, 72, 6); ctx.stroke();
  ctx.restore();
}
// tur 2: yazan el (yakın) yeniden: kapalı avuç (parmaklar ayrı çizilmez), başparmak kalemin üstünde; işaret parmağı uzanmaz.
// Bilek kısa, kol kumaşlı bir yenle (kıvrımlı, dalgalı kenar) sağ alttan kadraja girer. Yerel çerçeve: +x kalemin arka ucuna (sağ alt), uç orijinde.
function fistPen(ctx, tip, a, k) {
  ctx.save(); ctx.translate(tip[0], tip[1]); ctx.rotate(a); ctx.scale(k, k);
  const fill = STY_FR.fill, ol = '#120C09', ln = STY_FR.cut;
  const shape = (pts, f = fill, sm = .8) => { ctx.beginPath(); spline(ctx, pts, true, sm); ctx.fillStyle = f; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = ol; ctx.stroke(); };
  // bilek (kısa) ve kapalı avuç: tek siluet
  shape([[150, -16], [196, -16], [196, 40], [150, 44]]); // bilek (yenin içine girer)
  shape([[48, 10], [60, -14], [90, -28], [128, -26], [156, -12], [166, 12], [160, 38], [144, 54], [128, 50], [114, 60], [98, 56], [82, 60], [64, 50], [50, 32]], fill, .7); // kapalı avuç: alt kenarda kıvrık parmakların siluet tümsekleri
  // kamış kalem: uçtan avucun üstünden geçip arkaya
  ctx.strokeStyle = '#7A5A34'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(14, -1); ctx.lineTo(230, -34); ctx.stroke();
  ctx.strokeStyle = '#4A3420'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(16, -2); ctx.stroke();
  // başparmak: kalemin üstüne kapanan kısa yastık (kalemin önünde)
  shape([[66, -12], [88, -30], [118, -32], [130, -22], [110, -12], [86, -4]]);
  ctx.strokeStyle = ln; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(70, 28); ctx.quadraticCurveTo(100, 38, 140, 30); ctx.stroke(); // kıvrık parmakların tek kazıma çizgisi
  // yen: kalın yün, ağzı dalgalı; kıvrım çizgileri sıva rengi
  // yen: düz kenarlar (spline taşması 'sivri koni' yapıyordu), ağzı dalgalı kumaş kenarı
  ctx.beginPath(); ctx.moveTo(1100, -96); ctx.lineTo(206, -40); ctx.quadraticCurveTo(186, -40, 184, -26);
  for (let i = 1; i <= 12; i++) { const u = i / 12; ctx.lineTo(184 + Math.sin(u * PI * 3) * 7 + u * 6, -26 + u * 98); }
  ctx.quadraticCurveTo(192, 84, 210, 84); ctx.lineTo(1100, 170); ctx.closePath();
  ctx.fillStyle = '#4E3426'; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = ol; ctx.stroke();
  ctx.strokeStyle = ln; ctx.lineWidth = 2.4; ctx.lineCap = 'round';
  for (const [y0, y1] of [[-14, -50], [24, 30], [56, 110]]) { ctx.beginPath(); ctx.moveTo(214, y0); ctx.bezierCurveTo(360, y0 + 14, 600, y1 - 8, 1100, y1); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(196, -22); ctx.quadraticCurveTo(214, 18, 200, 60); ctx.stroke(); // yen ağzının iç kıvrımı
  ctx.restore();
}
function sceneY(ctx, t) {
  const P = ZAMAN.planId('Y'), u = clamp((t - P.t0) / (P.t1 - P.t0));
  const { prog, tip, lift } = myWrite(t);
  baseView(ctx);
  // kamera kalemi yavaşça izler (satır satır aşağı kayar)
  const tw = myPl(tip[0], tip[1]), c0 = myPl(MY_X0 + 260, MY_Y0 + 60);
  camAt(ctx, lerp(c0[0], tw[0], .35) - 60, lerp(c0[1], tw[1], .45) + 70, lerp(1.45, 1.55, E.sine(u)));
  papyrus(ctx, prog);
  // kandil: sağ üstte, aynı sıcak ışık (sahnenin tek odağı); papirüse yumuşak ışık
  const lp = myPl(1180, -60);
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] - 60, lp[1] + 120, 700, 'rgba(255,214,150,.7)'); ctx.restore();
  oilLamp(ctx, lp[0] - 40, lp[1] - 10, 1.4, t, { br: 1, R: 300 });
  const tipW = [tw[0], tw[1] - 16 * lift];
  fistPen(ctx, tipW, Math.atan2(.5, .86) + .04 * Math.sin(t * 1.3), .95);
  return {};
}

// =================== E: mangal ve mühürlü tomar demeti (ayrıntı). Mektuplar açılmaz ===================
// bağlı papirüs tomarı (yandan, yatık): uçlarda düz kapak + küçük delik (eş merkezli halka YOK: hedef okunmasın)
function rollSide(ctx, x, y, L, r, a, col = '#D9C08A') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(a);
  ctx.fillStyle = col; ctx.fillRect(-L / 2, -r, L, 2 * r);
  const g = ctx.createLinearGradient(0, -r, 0, r); g.addColorStop(0, 'rgba(255,245,215,.35)'); g.addColorStop(.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(70,40,15,.35)'); ctx.fillStyle = g; ctx.fillRect(-L / 2, -r, L, 2 * r);
  ctx.strokeStyle = 'rgba(80,55,25,.5)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(-L / 2 + 30, -r * .2); ctx.lineTo(L / 2 - 6, -r * .3); ctx.stroke(); // yaprağın dış kenarı (tek çizgi)
  ctx.fillStyle = mixCol(col, '#6A4A26', .35); ctx.beginPath(); ctx.ellipse(L / 2, 0, r * .32, r, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#5A3E1E'; ctx.beginPath(); ctx.ellipse(L / 2, 0, r * .08, r * .22, 0, 0, TAU); ctx.fill();
  ctx.restore();
}
// mühürlü demet: 3 tomar + 1 kapalı mum tablet (diptik), iki yerden kordonla bağlı; düğümde pişmiş toprak mühür (koyu, parlak değil)
function sealedBundle(ctx, x, y, k, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-.05);
  // kapalı tablet (altta, köşeli tahta)
  ctx.fillStyle = '#8A6640'; ctx.fillRect(-170, 14, 330, 34); ctx.fillStyle = '#6E4E2E'; ctx.fillRect(-170, 30, 330, 4); ctx.strokeStyle = '#4A3018'; ctx.lineWidth = 2; ctx.strokeRect(-170, 14, 330, 34);
  rollSide(ctx, -10, 2, 360, 20, .02, '#D6BC86');
  rollSide(ctx, 10, -30, 340, 18, -.03, '#DDC390');
  rollSide(ctx, -4, -60, 310, 16, .015, '#D2B47C');
  // kordon: iki sargı (koyu kırmızı-kahve iplik), ortada düğüm ve mühür
  ctx.strokeStyle = '#6A2E1E'; ctx.lineWidth = 5; ctx.lineCap = 'round';
  for (const cx of [-90, 80]) { ctx.beginPath(); ctx.moveTo(cx - 6, -80); ctx.bezierCurveTo(cx + 4, -40, cx - 4, 10, cx + 6, 50); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(80, 12); ctx.quadraticCurveTo(110, 34, 104, 62); ctx.stroke();
  ctx.fillStyle = '#7A3A24'; ctx.beginPath(); ctx.ellipse(104, 70, 17, 14, .2, 0, TAU); ctx.fill();
  ctx.fillStyle = '#9A5236'; ctx.beginPath(); ctx.ellipse(101, 67, 10, 8, .2, 0, TAU); ctx.fill(); // mühür baskısı: düz, içinde şekil yok
  // yanma: sol alt köşeden kömürleşme ve kıvrılma (kâğıt "kitap" değil: tomar ucu)
  if (o.char > 0) { ctx.globalAlpha = clamp(o.char); ctx.fillStyle = 'rgba(40,22,12,.85)'; ctx.beginPath(); ctx.ellipse(-150, 20, 60 * o.char + 10, 26 * o.char + 6, 0, 0, TAU); ctx.fill(); ctx.globalAlpha = 1; }
  ctx.restore();
}
// mangal (bronz üç ayaklı foculus): sığ çanak, kömürler, ızgara çubukları; ayaklar hayvan pençeli
function brazier(ctx, x, y, k, t, o = {}) {
  const heat = o.heat ?? .5;
  ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
  ctx.fillStyle = '#4A3A2A';
  for (const [lx, sg] of [[-190, -1], [0, 0], [190, 1]]) { ctx.beginPath(); ctx.moveTo(lx - 20, 40); ctx.bezierCurveTo(lx + sg * 50 - 22, 120, lx + sg * 10 - 16, 200, lx + sg * 14 - 14, 250); ctx.quadraticCurveTo(lx + sg * 20 - 22, 290, lx + sg * 34 - 26, 304); ctx.lineTo(lx + sg * 34 + 26, 304); ctx.quadraticCurveTo(lx + sg * 22 + 16, 280, lx + sg * 14 + 14, 250); ctx.bezierCurveTo(lx + sg * 20 + 14, 200, lx + sg * 60 + 22, 120, lx + 20, 40); ctx.closePath(); ctx.fill(); }
  ctx.fillStyle = '#5E4A34'; ctx.beginPath(); ctx.ellipse(0, 46, 230, 16, 0, 0, TAU); ctx.fill(); // ayakları bağlayan bilezik (çanağın altı)
  // çanak: dış yüz (bronz, sıcak parıltı), ağız elipsi
  const g = ctx.createLinearGradient(-300, 0, 300, 0); g.addColorStop(0, '#5E4428'); g.addColorStop(.45, '#9A7444'); g.addColorStop(1, '#4A3420');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-300, -10); ctx.bezierCurveTo(-290, 60, -160, 70, 0, 70); ctx.bezierCurveTo(160, 70, 290, 60, 300, -10); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#2E2016'; ctx.beginPath(); ctx.ellipse(0, -10, 300, 42, 0, 0, TAU); ctx.fill();
  // kömürler: koyu topaklar, aralarında turuncu kor (yanıp söner)
  const r = rng(91);
  for (let i = 0; i < 60; i++) { const a = r() * TAU, d = Math.sqrt(r()), cx = Math.cos(a) * d * 270, cy = -12 + Math.sin(a) * d * 34; const glowA = clamp(heat * (.4 + .6 * (.5 + .5 * Math.sin(t * (2 + r() * 3) + i))));
    ctx.fillStyle = mixCol(FIRE.coal, FIRE.o, glowA * (.3 + r() * .7)); ctx.beginPath(); ctx.ellipse(cx, cy, 16 + r() * 14, 7 + r() * 5, r(), 0, TAU); ctx.fill(); }
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 0, -14, 300, `rgba(255,120,40,${(.22 * heat).toFixed(3)})`); ctx.restore();
  ctx.strokeStyle = '#B08A52'; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(0, -10, 300, 42, 0, PI, TAU); ctx.stroke(); // ağız kenarı (arka yarı)
  // ızgara: yalnız yatay (sağa sola uzanan) üç çubuk; dikey çubuk yok (haç/ızgara artısı oluşmasın)
  ctx.strokeStyle = '#3A2C20'; ctx.lineWidth = 7; for (const yy of [-34, -14, 8]) { ctx.beginPath(); ctx.moveTo(-262, yy); ctx.lineTo(262, yy); ctx.stroke(); }
  ctx.restore();
}
// alev: tek renk (turuncu → sarı çekirdek), demetin sol ucundan; yukarı dalgalanır. n: büyüklük 0..1
function flame(ctx, x, y, h, t, n, seed = 1) {
  if (n <= 0) return;
  const H0 = h * n;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, x, y - H0 * .4, H0 * 1.3 + 40, `rgba(255,130,40,${(.35 * n).toFixed(3)})`); ctx.restore();
  for (const [col, k] of [[FIRE.o, 1], [FIRE.y, .66], [FIRE.core, .34]]) {
    ctx.fillStyle = col; ctx.beginPath(); const w = H0 * .34 * k + 6;
    ctx.moveTo(x - w, y);
    for (let i = 0; i <= 10; i++) { const u = i / 10, yy = y - H0 * k * u, xx = x - w * (1 - u) * (1 + .2 * Math.sin(t * 7 + u * 6 + seed)) + Math.sin(t * 5.3 + u * 4 + seed) * 10 * u * n; ctx.lineTo(xx, yy); }
    for (let i = 10; i >= 0; i--) { const u = i / 10, yy = y - H0 * k * u, xx = x + w * (1 - u) * (1 + .2 * Math.sin(t * 6.1 + u * 5 + seed)) + Math.sin(t * 5.3 + u * 4 + seed) * 10 * u * n; ctx.lineTo(xx, yy); }
    ctx.closePath(); ctx.fill();
  }
}
function smoke(ctx, x, y, t, a, seed = 1) {
  if (a <= 0) return;
  ctx.strokeStyle = `rgba(150,130,110,${(.35 * a).toFixed(3)})`; ctx.lineWidth = 9; ctx.lineCap = 'round';
  for (let k = 0; k < 3; k++) { ctx.beginPath(); for (let i = 0; i < 26; i++) { const yy = y - i * 18, xx = x + k * 40 + Math.sin(t * 1.4 - i * .33 + k + seed) * (4 + i * 1.6); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
}
function mangal(ctx, t, o) {
  // arka: çadır bezinin alt duvarı, yakından (açık); zemin toprak
  tentInterior(ctx, t, { FL: 820, eave: -60 });
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1000, 640, 900, `rgba(255,180,110,${(.35 + .35 * (o.heat ?? .5)).toFixed(3)})`); ctx.restore();
  brazier(ctx, 1000, 640, 1.25, t, { heat: o.heat });
  smoke(ctx, 860, 560, t, o.smoke || 0, 2);
  sealedBundle(ctx, 1010, 590, 1.1, { char: o.char || 0 });
  flame(ctx, 860, 600, 300, t, o.fire || 0, 3);
  if (o.fire > .3) flame(ctx, 940, 585, 200, t + .7, (o.fire - .3) / .7 * .8, 7);
}
function sceneE(ctx, t) {
  const P = ZAMAN.planId('E'), u = clamp((t - P.t0) / (P.t1 - P.t0));
  const tMk = Wd('A03', 'mektuplarını'), tOk = Wd('A03', 'okumadan'), tYo = Wd('A03', 'yok');
  baseView(ctx); camAt(ctx, lerp(1000, 1060, E.sine(u)), lerp(560, 600, E.sine(u)), lerp(1.0, 1.16, E.io2(u)));
  const fire = ramp(t, tYo - .1, tYo + 1.2, E.io2);
  mangal(ctx, t, { heat: .45 + .45 * ramp(t, tMk - .1, tMk + .4, E.io2) - .1 * ramp(t, tMk + .4, tMk + 1.2, E.io2), smoke: ramp(t, tOk - .2, tOk + 1, E.io2), fire, char: fire * .8 });
  return {};
}

// =================== R: Tuna kıyısında ordugâh (geniş). Duvarda çerçeveli fresk panosu; ırmak akar, sancak dalgalanır, duman ===================
const RP = { x0: 70, y0: 50, x1: 1850, y1: 1000 };
// tur 3: Roma vexillumu: direğin tepesinde KISA yatay çubuk, ondan sarkan kare kumaş çubuğu iki uçtan da örter (çubuk uçları görünmez);
// direk çubuğun üstüne çıkmaz (artı / haç oluşmasın). Kumaş kırmızı, okra kenar ve saçak; üstünde simge yok; hafif dalgalı.
function pennant(ctx, x, y, h, t, col = '#9A3426') {
  ctx.strokeStyle = '#3B2E22'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - h); ctx.stroke();
  const w = 64, top = y - h - 3, hh = 70, wv = u => Math.sin(t * 3 + u * 4) * 4;
  ctx.strokeStyle = '#3B2E22'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x - w * .42, y - h); ctx.lineTo(x + w * .42, y - h); ctx.stroke(); // kısa çubuk (kumaşın ardında kalır)
  const L = [], Rr = [];
  for (let i = 0; i <= 8; i++) { const v = i / 8; L.push([x - w / 2 + wv(v) * v, top + v * hh]); Rr.push([x + w / 2 + wv(v + .5) * v, top + v * hh]); }
  ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x - w / 2 - 2, top - 2); ctx.lineTo(x + w / 2 + 2, top - 2); Rr.forEach(p => ctx.lineTo(...p));
  for (let i = 8; i >= 0; i--) { const u = i / 8, bx = lerp(L[8][0], Rr[8][0], u), by = top + hh + Math.sin(t * 3 + u * 6) * 2; ctx.lineTo(bx, by); }
  L.slice().reverse().forEach(p => ctx.lineTo(...p)); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = FR.ochre; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - w / 2 + 4, top + 6); ctx.lineTo(x + w / 2 - 4, top + 6); ctx.stroke(); // üst okra kenar
  ctx.lineWidth = 2; for (let i = 0; i <= 10; i++) { const u = i / 10, bx = lerp(L[8][0], Rr[8][0], u), by = top + hh + Math.sin(t * 3 + u * 6) * 2; ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx + Math.sin(t * 4 + i) * 1.5, by + 10); ctx.stroke(); } // saçak
}
function rTent(ctx, x, y, w, h, shade) { // Roma çadırı (papilio): önden üçgen alın, yan yüzü; açık krem bez
  ctx.fillStyle = mixCol(TN.cD, '#8E7A5A', shade); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + w * .5, y - h); ctx.lineTo(x + w * 1.4, y - h * .92); ctx.lineTo(x + w * 1.55, y); ctx.closePath(); ctx.fill();
  ctx.fillStyle = mixCol(TN.cL, '#A8946E', shade); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + w * .5, y - h); ctx.lineTo(x + w, y); ctx.closePath(); ctx.fill();
  ctx.fillStyle = 'rgba(110,80,50,.45)'; ctx.beginPath(); ctx.moveTo(x + w * .38, y); ctx.lineTo(x + w * .5, y - h * .55); ctx.lineTo(x + w * .62, y); ctx.fill(); // kapı aralığı (dikey çizgi değil, üçgen gölge)
}
function campLandscape(ctx, t, o) {
  const { x0, y0, x1, y1 } = RP;
  ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
  // gök: açık soluk mavi-krem (akşam değil, gün; zemin açık)
  const g = ctx.createLinearGradient(0, y0, 0, 520); g.addColorStop(0, '#B9C6C6'); g.addColorStop(.6, '#E0D8BE'); g.addColorStop(1, '#EADBB4'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
  const r = rng(71); ctx.fillStyle = 'rgba(246,240,226,.55)';
  for (let i = 0; i < 8; i++) { const cx = ((r() * 2200 + t * (6 + r() * 5)) % 2200) - 140, cy = 120 + r() * 200; ctx.beginPath(); ctx.ellipse(cx, cy, 120 + r() * 120, 12 + r() * 9, 0, 0, TAU); ctx.fill(); }
  // karşı kıyı: uzak tepeler ve sık orman (Germania); koyu yeşil fırça benekleri
  ctx.fillStyle = '#A9AE94'; ctx.beginPath(); spline(ctx, [[0, 430], [300, 380], [640, 410], [980, 360], [1300, 400], [1640, 370], [1950, 400]], false, .8); ctx.lineTo(1950, 560); ctx.lineTo(0, 560); ctx.fill();
  ctx.fillStyle = '#6E7A58'; ctx.beginPath(); ctx.moveTo(0, 520); for (let x = 0; x <= 1960; x += 16) ctx.lineTo(x, 470 - Math.abs(noise1(x * .04, 5)) * 34 - Math.abs(noise1(x * .13, 6)) * 14); ctx.lineTo(1960, 540); ctx.lineTo(0, 540); ctx.fill();
  dabs(ctx, 980, 500, 1000, 32, '#5A6646', 140, 72, .8);
  // Tuna: geniş, soluk gri-mavi; akıntı çizgileri sağa kayar (ırmak akar)
  ctx.fillStyle = '#A9B9BA'; ctx.beginPath(); ctx.moveTo(0, 530); ctx.bezierCurveTo(600, 520, 1300, 545, 1960, 528); ctx.lineTo(1960, 700); ctx.bezierCurveTo(1300, 690, 600, 720, 0, 705); ctx.closePath(); ctx.fill();
  { const r2 = rng(33); ctx.lineCap = 'round'; for (let i = 0; i < 42; i++) { const yy = 540 + r2() * 150, L = 40 + r2() * 110, sp = 22 + (yy - 540) * .25, xx = ((r2() * 2300 + t * sp) % 2300) - 180;
    ctx.strokeStyle = r2() < .6 ? 'rgba(244,240,226,.75)' : 'rgba(110,130,135,.45)'; ctx.lineWidth = 2 + r2() * 3; ctx.beginPath(); ctx.moveTo(xx, yy); ctx.quadraticCurveTo(xx + L / 2, yy - 2, xx + L, yy); ctx.stroke(); } }
  // bu kıyı: okra yamaç, çayır
  ctx.fillStyle = '#CDB47E'; ctx.beginPath(); ctx.moveTo(0, 700); ctx.bezierCurveTo(600, 690, 1300, 712, 1960, 688); ctx.lineTo(1960, 1100); ctx.lineTo(0, 1100); ctx.fill();
  ctx.fillStyle = 'rgba(127,140,99,.35)'; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.ellipse(160 + i * 330, 760 + (i % 2) * 40, 240, 22, 0, 0, TAU); ctx.fill(); }
  // palisat: sivri uçlu kazıklar, YATAY KİRİŞ YOK; çadırların gerisinde, ırmağa paralel
  ctx.fillStyle = '#6A5038';
  for (let x = 120; x < 1820; x += 15) { const yb = 712 + Math.sin(x * .004) * 6, hh = 46 + noise1(x * .2, 9) * 5; ctx.beginPath(); ctx.moveTo(x - 6, yb); ctx.lineTo(x - 6, yb - hh); ctx.lineTo(x, yb - hh - 9); ctx.lineTo(x + 6, yb - hh); ctx.lineTo(x + 6, yb); ctx.closePath(); ctx.fill(); }
  // çadırlar: dağınık kümeler (düzgün sıra değil), farklı boy ve yön
  const tents = [[260, 800, 70, 52], [420, 830, 84, 60], [380, 905, 96, 70], [640, 790, 66, 48], [760, 860, 90, 64], [930, 800, 70, 50], [1120, 880, 100, 72], [1260, 790, 64, 46], [1420, 850, 86, 62], [1560, 805, 70, 50], [1640, 920, 104, 76], [560, 950, 110, 80]];
  tents.sort((a, b) => a[1] - b[1]).forEach(([x, y, w, h], i) => rTent(ctx, x, y, w, h, ((i * 37) % 10) / 40));
  // komutan çadırı (praetorium): daha büyük, ortada değil, sağda; önünde flama
  rTent(ctx, 1240, 980, 180, 120, 0); pennant(ctx, 1500, 985, 230, t);
  // ateş dumanı: üç ince sütun, rüzgârla yana eğilir (ordugâhta yaşam)
  ctx.lineCap = 'round';
  for (const [sx, sy, k] of [[560, 860, 1], [1020, 830, .8], [1380, 900, 1.1]]) { ctx.strokeStyle = 'rgba(236,230,214,.38)'; ctx.lineWidth = 16 * k; ctx.beginPath();
    for (let i = 0; i < 26; i++) { const yy = sy - i * 13 * k, xx = sx + i * 3.2 * k + Math.sin(t * 1.2 - i * .35) * (2 + i * .7); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
  // askerler: az ve dağınık, farklı yönlere; ikisi kıyı boyunca yürür (adım çözücü), biri nöbette, biri ırmağa bakar
  if (o.soldiers) o.soldiers(ctx);
  // ön plan: sol ve sağ köşede koyu yeşil çalı ve bir kavak
  dabs(ctx, 140, 1000, 220, 90, '#55603F', 60, 41); dabs(ctx, 1780, 1010, 220, 80, '#4F5A39', 60, 42); cypressF(ctx, 210, 1000, 300, '#46523A');
  ctx.restore();
  ctx.save(); ctx.fillStyle = FR.red; ctx.beginPath(); ctx.rect(-600, -600, 3200, 2400); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
  frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, FR.cream, 3, 301);
  frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, 305);
  frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, FR.ochre, 3, 309);
}
function dabs(ctx, x, y, rx, ry, col, n, seed, a = 1) {
  const r = rng(seed); ctx.fillStyle = col; ctx.globalAlpha *= a;
  for (let i = 0; i < n; i++) { const px = x + (r() - .5) * 2 * rx, py = y + (r() - .5) * 2 * ry; if (((px - x) / rx) ** 2 + ((py - y) / ry) ** 2 > 1) continue; ctx.beginPath(); ctx.ellipse(px, py, 6 + r() * 12, 4 + r() * 7, (r() - .5) * 1.2, 0, TAU); ctx.fill(); }
  ctx.globalAlpha /= a;
}
function cypressF(ctx, x, y, h, col = '#3E4A33') { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x, y - h); ctx.quadraticCurveTo(x + h * .15, y - h * .45, x + h * .07, y); ctx.lineTo(x - h * .07, y); ctx.quadraticCurveTo(x - h * .15, y - h * .45, x, y - h); ctx.fill(); }
const SHORE = groundOf(x => 770 + Math.sin(x * .003) * 8);
const LK_SOL = { headgear: 'helmet', garment: 'short', khiton: { col: '#3A2620', edge: 1.1 }, noBelt: true, cape: true };
function campSoldiers(t) {
  return c => {
    // iki yürüyen: biri sağa, biri sola (aynı yöne dizi yok); ayak kaymaz (x mesafesi = faz)
    walkScene(c, null, 300 + t * 38 % 900, .95, t, 1, { ground: SHORE, noCam: true, sty: STY_FR, stripe: 0, lk: LK_SOL, p: { handN: 'flat' } });
    walkScene(c, null, 1700 - (t * 30 % 700), .9, t + .4, -1, { ground: SHORE, noCam: true, sty: STY_FR, stripe: 0, lk: LK_SOL, p: { handN: 'flat' } });
    // nöbetçi: ayakta, mızrak dik (mızrak kolla birlikte "T" yapmaz: el gövdenin yanında)
    const s = 1.0, x = 880, y = 768 - 48 * s;
    const fN = { x, y, s, dir: -1, sty: STY_FR, lk: LK_SOL, seed: 5, idle: .6, p: { handN: 'fist', handF: 'flat', ankN: 0, ankF: 0 }, ik: { fN: [x - 4, 765, 0], fF: [x + 5, 765, 0] } };
    let hd = null; figure(c, { ...fN, onJoints: (J, M) => { hd = jointPt(c, M, J.AN.wr); } });
    if (hd) { c.strokeStyle = '#3B2E22'; c.lineWidth = 2; c.beginPath(); c.moveTo(hd[0], hd[1] + 18); c.lineTo(hd[0], hd[1] - 66); c.stroke(); }
    // ırmağa bakan: kıyıda, arkası dönük değil, sağa bakar
    const x2 = 1680, y2 = 760 - 48 * .9;
    figure(c, { x: x2, y: y2, s: .9, dir: 1, sty: STY_FR, lk: LK_SOL, seed: 9, idle: .8, p: { head: .1, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 }, ik: { fN: [x2 + 4, 758, 0], fF: [x2 - 5, 758, 0] } });
  };
}
function sceneR(ctx, t) {
  const P = ZAMAN.planId('R'), u = clamp((t - P.t0) / (P.t1 - P.t0)), tT = Wd('C05', 'Tuna');
  baseView(ctx); ctx.fillStyle = FR.red; ctx.fillRect(0, 0, W, H);
  // kamera: duvardaki panodan başlar, 'Tuna'da ırmağa doğru iter
  const push = ramp(t, tT - .3, tT + 3.5, E.io2);
  camAt(ctx, lerp(960, 1000, push), lerp(525, 640, push), lerp(.97, 1.3, push) + .03 * E.sine(u));
  campLandscape(ctx, t, { soldiers: campSoldiers(t) });
  return {};
}
function sceneR2(ctx, t) {
  const P = ZAMAN.planId('R2'), u = clamp((t - P.t0) / (P.t1 - P.t0));
  baseView(ctx); ctx.fillStyle = FR.red; ctx.fillRect(0, 0, W, H);
  camAt(ctx, lerp(760, 900, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.55, 1.62, E.sine(u)));
  campLandscape(ctx, t, { soldiers: campSoldiers(t) });
  return {};
}

const SCENES = { C1: sceneC1, Y: sceneY, C2: sceneC2, E: sceneE, R: sceneR, R2: sceneR2 };

// =================== kare düzeni ===================
function drawScene(ctx, t) {
  const p = ZAMAN.plan(t); if (!p) return {};
  ctx.save(); const r = (SCENES[p.id] || (() => ({})))(ctx, t) || {}; ctx.restore();
  return { id: p.id, ...r };
}
function post(ctx, fi, o = {}) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .55; ctx.drawImage(TEX.plaster, 0, 0, CW, CH);
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = .8; ctx.drawImage(TEX.vigL, 0, 0, CW, CH);
  const g = Math.floor(fi / 2), r = rng(g + 1), L = TEX.grain.length;
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = .045;
  const ox = -r() * 512, oy = -r() * 512, tile = TEX.grain[g % L];
  for (let y = oy; y < CH; y += 512) for (let x = ox; x < CW; x += 512) ctx.drawImage(tile, x, y);
  ctx.restore();
}
