// Seneca K3 fresk kapısından (origin/filozof-seneca: filozoflar/seneca/kapi/fresk/sen.js, satır 21–170 ve 236–258) kopya: palet, sıva dokusu, fresk duvarı, mozaik zemin, sıva maskesi geçişi.
// Epiktetos A planında Roma sarayı için (merkez kararı: seri tek Roma dili). Değiştirilmedi; lapDrape/drape Epiktetos'ta epk.js'ten gelir.
'use strict';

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
// Seneca sen.js 259–270: kandil ayağı (yatay çubuk yok)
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
